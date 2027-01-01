<!-- status: done -->
# Data modeling

<!-- pairs:start -->
## Check constraint

<table>
<tr><th width="50%">✕ Bad: Only the app knows the rules</th><th width="50%">✓ Good: The table refuses nonsense</th></tr>
<tr><td valign="top">

```sql
CREATE TABLE rental (
  id bigint PRIMARY KEY,
  starts date,
  ends date,
  cents int
);
```

</td><td valign="top">

```sql
CREATE TABLE rental (
  id bigint PRIMARY KEY,
  starts date NOT NULL,
  ends date NOT NULL,
  cents int NOT NULL CHECK (cents >= 0),
  CHECK (ends >= starts)
);
```

</td></tr>
</table>

**What it is:** A rule stored in the table that every row must fulfill.

**When to use it:** Use it for everything that must never be wrong, no matter which program writes.

**Typical value:**

- **Sourced:** constraints give you control over the data in your tables, and a violation raises an error ([PostgreSQL, Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)).

**Prompt phrase:**

```text
Add check constraints for every rule that can be tested in one row: positive amounts, end after start, allowed states.
```

**Neighboring words:** *invariant* (something that's always true), *NOT NULL* (must be filled), *data integrity* (data without contradictions)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Normalization

<table>
<tr><th width="50%">✕ Bad: The address stands in 300 orders</th><th width="50%">✓ Good: Every fact stands in one place</th></tr>
<tr><td valign="top">

```sql
CREATE TABLE orders (
  id bigint PRIMARY KEY,
  customer_name text,
  customer_city text,
  items text   -- 'rope x2, hook x5'
);
```

</td><td valign="top">

```sql
CREATE TABLE customer (
  id bigint PRIMARY KEY,
  name text NOT NULL,
  city text NOT NULL
);
CREATE TABLE orders (
  id bigint PRIMARY KEY,
  customer_id bigint NOT NULL REFERENCES customer
);
CREATE TABLE order_item (
  order_id bigint REFERENCES orders,
  sku text,
  quantity int NOT NULL CHECK (quantity > 0),
  PRIMARY KEY (order_id, sku)
);
```

</td></tr>
</table>

**What it is:** Arranging tables so that every fact is stored only once.

**When to use it:** Start with it in every transactional database. Copy data on purpose later, only if you've measured a problem.

**Typical value:**

- **Rule of thumb:** aim for the third normal form: every column depends on the key, the whole key, and nothing but the key.

**Prompt phrase:**

```text
Normalize this schema to third normal form, and list every place where the same fact is stored twice today.
```

**Neighboring words:** *update anomaly* (one copy changes, the others don't), *denormalization* (copying on purpose), *functional dependency* (one value determines another)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Point-in-time snapshot

<table>
<tr><th width="50%">✕ Bad: Old invoices change with the price list</th><th width="50%">✓ Good: The invoice keeps the price of that day</th></tr>
<tr><td valign="top">

```sql
SELECT i.quantity * p.cents AS total
FROM order_item i
JOIN product p ON p.id = i.product_id;
```

</td><td valign="top">

```sql
CREATE TABLE order_line (
  order_id bigint,
  product_id bigint,
  quantity int NOT NULL,
  unit_cents int NOT NULL,  -- price of that day
  PRIMARY KEY (order_id, product_id)
);
```

</td></tr>
</table>

**What it is:** Copying a value into a record because it must stay as it was at that time.

**When to use it:** Use it for prices, tax rates, addresses on invoices, and accepted terms.

**Typical value:**

- **Rule of thumb:** ask of every reference: "if this changes tomorrow, should the old record change too?"

**Prompt phrase:**

```text
Snapshot unit price, currency, and tax rate into the order line at the time of purchase. Keep the product reference only for links.
```

**Neighboring words:** *historical fact* (what was true then), *reference data* (what's true now), *denormalization* (this one is on purpose)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Surrogate key

<table>
<tr><th width="50%">✕ Bad: The email is the key, until she marries</th><th width="50%">✓ Good: A neutral key, and the email is only unique</th></tr>
<tr><td valign="top">

```sql
CREATE TABLE member (
  email text PRIMARY KEY,
  name text
);
```

</td><td valign="top">

```sql
CREATE TABLE member (
  id bigint GENERATED ALWAYS AS IDENTITY
    PRIMARY KEY,
  email text NOT NULL UNIQUE,
  name text NOT NULL
);
```

</td></tr>
</table>

**What it is:** A made-up identifier without meaning, used instead of a real-world value.

**When to use it:** Use it for people, products, and everything whose real names can change.

**Typical value:**

- **Rule of thumb:** bigint identity inside the database, or UUIDs if several systems create records.
- **Sourced:** PostgreSQL recommends identity columns in the SQL standard form `GENERATED ... AS IDENTITY` ([PostgreSQL, Identity Columns](https://www.postgresql.org/docs/current/ddl-identity-columns.html)).

**Prompt phrase:**

```text
Use a surrogate primary key everywhere, and protect the natural key with a unique constraint.
```

**Neighboring words:** *natural key* (a real value such as an ISBN), *primary key* (the official identifier), *unique constraint* (no doubles)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Time-ordered UUID

<table>
<tr><th width="50%">✕ Bad: Random: new rows land all over the index</th><th width="50%">✓ Good: Sorted by time: new rows go to the end</th></tr>
<tr><td valign="top">

```text
UUIDv4, three rows in a row:

f47ac10b-58cc-4372-a567-0e02b2c3d479
0b9c6c1e-7a5d-4f0e-9d53-6a3f1f2f8a11
9e107d9d-372b-4d3c-b1d0-4c6a8a1c0f52
```

</td><td valign="top">

```text
UUIDv7, three rows in a row:

01962f3a-5c10-7cc3-98c4-dc0c0c07398f
01962f3a-5c2e-7a41-b0f3-1d9be6a2c7e4
01962f3a-5c55-7e08-8a6d-52c3f0b1d9aa
```

</td></tr>
</table>

**What it is:** A unique ID that starts with the time, so newer IDs sort after older ones.

**When to use it:** Use it when several servers create IDs and the table is large.

**Typical value:**

- **Sourced:** version 7 begins with a Unix timestamp in milliseconds, and it's recommended over versions 1 and 6 if possible ([IETF, RFC 9562](https://www.rfc-editor.org/rfc/rfc9562.html)).
- **Rule of thumb:** it shows when a record was created, so don't use it where that's a secret.

**Prompt phrase:**

```text
Use UUIDv7 primary keys, stored as the uuid type and not as text. Use a separate random token for public links.
```

**Neighboring words:** *UUIDv4* (fully random), *index locality* (neighbors lie next to each other), *B-tree* (the usual index)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Soft delete

<table>
<tr><th width="50%">✕ Bad: Gone is gone, and all the links with it</th><th width="50%">✓ Good: Marked as deleted, and the email is free again</th></tr>
<tr><td valign="top">

```sql
DELETE FROM account WHERE id = 42;
```

</td><td valign="top">

```sql
ALTER TABLE account
  ADD COLUMN deleted_at timestamptz;

CREATE UNIQUE INDEX account_email_active
  ON account (email)
  WHERE deleted_at IS NULL;

UPDATE account SET deleted_at = now()
WHERE id = 42;
```

</td></tr>
</table>

**What it is:** Marking a row as deleted instead of removing it.

**When to use it:** Use it where people want to undo, or other records still point to the row. For personal data, you may have to delete it for real.

**Typical value:**

- **Sourced:** a partial index covers only the rows that fulfill a condition ([PostgreSQL, Partial Indexes](https://www.postgresql.org/docs/current/indexes-partial.html)).
- **Rule of thumb:** delete for real after 30 to 90 days.

**Prompt phrase:**

```text
Soft delete with deleted_at, a partial unique index on active rows, a view for active rows, and a job that purges after 30 days.
```

**Neighboring words:** *tombstone* (the mark of a deleted thing), *purge* (deleting for real), *partial index* (covers only some rows)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Event sourcing

<table>
<tr><th width="50%">✕ Bad: 40 in stock. Why? Nobody knows</th><th width="50%">✓ Good: Every change is kept, the sum is 40</th></tr>
<tr><td valign="top">

```json
{"sku": "rope-10m", "stock": 40}
```

</td><td valign="top">

```json
[
  {"type": "Received", "qty": 50, "by": "Ana"},
  {"type": "Sold",     "qty": 12, "order": 881},
  {"type": "Returned", "qty": 3,  "order": 874},
  {"type": "Damaged",  "qty": 1,  "by": "Leo"}
]
```

</td></tr>
</table>

**What it is:** Storing everything that happened, and calculating the current state from it.

**When to use it:** Use it for money, stock, and everything that must be explained later. For most other things it's too much work.

**Typical value:**

- **Rule of thumb:** events are in the past tense and never change. Save a snapshot every few hundred events.

**Prompt phrase:**

```text
Model stock as append-only events in the past tense, with who, when, and why. Build the current quantity as a projection that can be rebuilt.
```

**Neighboring words:** *projection* (a state calculated from events), *append-only* (only adding, never changing), *audit log* (only for reading later)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## State machine

<table>
<tr><th width="50%">✕ Bad: Any state can become any other</th><th width="50%">✓ Good: Only the allowed ways exist</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  paid <--> shipped
  shipped <--> canceled
  canceled <--> paid
  paid <--> refunded
  refunded <--> shipped
```

</td><td valign="top">

```mermaid
stateDiagram-v2
  [*] --> placed
  placed --> paid
  placed --> canceled
  paid --> shipped
  paid --> refunded
  shipped --> delivered
  delivered --> [*]
```

</td></tr>
</table>

**What it is:** A list of the states a thing can have and the allowed changes between them.

**When to use it:** Use it for orders, payments, tickets, and everything with a status.

**Typical value:**

- **Rule of thumb:** if you have three yes-or-no columns such as paid, shipped, and canceled, you need this.

**Prompt phrase:**

```text
Replace the boolean flags with one status and a table of allowed transitions. Reject everything else and log each transition.
```

**Neighboring words:** *transition* (the change), *terminal state* (the end), *illegal state* (a mix that mustn't exist)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Money as integer

<table>
<tr><th width="50%">✕ Bad: 0.1 + 0.2 isn't 0.3</th><th width="50%">✓ Good: Count cents, and name the currency</th></tr>
<tr><td valign="top">

```js
const total = 0.1 + 0.2;
// 0.30000000000000004

const price = { amount: 19.9 };
```

</td><td valign="top">

```js
const total = 10 + 20;
// 30 cents

const price = { amount: 1990, currency: "EUR" };
```

</td></tr>
</table>

**What it is:** Storing amounts in the smallest unit of the currency, or as exact decimals, never as floating-point numbers.

**When to use it:** Use it for all money, in the database, in the API, and in the code.

**Typical value:**

- **Sourced:** PostgreSQL recommends `numeric` for amounts that must be exact, and floating-point types are inexact ([PostgreSQL, Numeric Types](https://www.postgresql.org/docs/current/datatype-numeric.html)).
- **Rule of thumb:** the yen has no decimals and the Kuwaiti dinar has three, so always store the currency.

**Prompt phrase:**

```text
Store money as integer minor units plus an ISO 4217 currency code. Never use floats. Define one rounding rule and one place for it.
```

**Neighboring words:** *minor unit* (cents, for example), *rounding rule* (what happens to half a cent), *ISO 4217* (the three-letter currency codes)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Tenant isolation

<table>
<tr><th width="50%">✕ Bad: One forgotten WHERE shows all clinics</th><th width="50%">✓ Good: The database itself keeps them apart</th></tr>
<tr><td valign="top">

```sql
-- every query has to remember this
SELECT * FROM patient
WHERE clinic_id = 7;
```

</td><td valign="top">

```sql
ALTER TABLE patient ENABLE ROW LEVEL SECURITY;
ALTER TABLE patient FORCE ROW LEVEL SECURITY;

CREATE POLICY only_own_clinic ON patient
  USING (clinic_id =
    current_setting('app.clinic_id')::bigint);
```

</td></tr>
</table>

**What it is:** Making sure that one customer can never see another customer's data.

**When to use it:** Use it in every product where several companies share a database.

**Typical value:**

- **Sourced:** with row security on, normal access needs a policy, and without any policy nothing is visible. Table owners normally bypass it, unless FORCE is set ([PostgreSQL, Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)).

**Prompt phrase:**

```text
Add tenant_id to every table, as the first index column, and enforce it with row level security. Write a test in which tenant A asks for data of tenant B.
```

**Neighboring words:** *multi-tenancy* (many customers, one system), *row level security* (rules per row), *noisy neighbor* (one customer slows down the others)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Exclusion constraint

<table>
<tr><th width="50%">✕ Bad: First checked, then booked: both get room 4</th><th width="50%">✓ Good: Overlapping bookings are impossible</th></tr>
<tr><td valign="top">

```sql
SELECT count(*) FROM booking
WHERE room = 4
  AND starts < '11:00' AND ends > '10:00';
-- 0, so book it. So does the other user.
```

</td><td valign="top">

```sql
CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE TABLE booking (
  room int,
  during tstzrange,
  EXCLUDE USING gist (
    room WITH =,
    during WITH &&
  )
);
```

</td></tr>
</table>

**What it is:** A rule that two rows may not overlap, for example in time.

**When to use it:** Use it for rooms, shifts, rental cars, and prices with validity dates.

**Typical value:**

- **Sourced:** the constraint makes sure that if any two rows are compared, at least one of the comparisons is false ([PostgreSQL, Exclusion Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)).

**Prompt phrase:**

```text
Prevent double bookings in the database with an exclusion constraint on room and time range. Turn the error into a friendly message.
```

**Neighboring words:** *range type* (a start and end in one value), *race condition* (two at the same moment), *half-open interval* (includes the start, not the end)

<sub>[Example source](examples/data-modeling.pairs)</sub>

## Time zone storage

<table>
<tr><th width="50%">✕ Bad: 9:00. But whose 9:00?</th><th width="50%">✓ Good: A real moment, and the place separately</th></tr>
<tr><td valign="top">

```sql
CREATE TABLE concert (
  starts timestamp   -- 2026-07-04 21:00
);
```

</td><td valign="top">

```sql
CREATE TABLE concert (
  starts_local timestamp NOT NULL,
  zone text NOT NULL,   -- 'Europe/Lisbon'
  sold_out_at timestamptz
);
```

</td></tr>
</table>

**What it is:** Saving past events as an exact moment, and future appointments with the local time and the zone.

**When to use it:** Use it for everything with a clock, before you have users in two zones.

**Typical value:**

- **Sourced:** PostgreSQL converts `timestamptz` to UTC inside and shows it in the session's zone ([PostgreSQL, Date/Time Types](https://www.postgresql.org/docs/current/datatype-datetime.html)).

**Prompt phrase:**

```text
Store events as timestamptz. Store future appointments as local time plus IANA zone, because daylight saving rules can change.
```

**Neighboring words:** *UTC* (the reference time), *IANA zone* (such as Europe/Lisbon), *DST* (daylight saving time)

<sub>[Example source](examples/data-modeling.pairs)</sub>
<!-- pairs:end -->
