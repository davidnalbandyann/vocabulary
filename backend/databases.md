<!-- status: done -->
# Databases

<!-- pairs:start -->
## Composite index

<table>
<tr><th width="50%">✕ Bad: The index starts with the wrong column</th><th width="50%">✓ Good: First what's equal, then what's sorted</th></tr>
<tr><td valign="top">

```sql
CREATE INDEX ON message (sent_at, chat_id);

SELECT * FROM message
WHERE chat_id = 9
ORDER BY sent_at DESC LIMIT 30;
```

</td><td valign="top">

```sql
CREATE INDEX ON message (chat_id, sent_at DESC);

SELECT * FROM message
WHERE chat_id = 9
ORDER BY sent_at DESC LIMIT 30;
```

</td></tr>
</table>

**What it is:** An index over several columns, in which the order of the columns matters.

**When to use it:** Use it for queries that filter by one thing and sort by another.

**Typical value:**

- **Sourced:** a multicolumn B-tree index is most efficient when there are constraints on its leading columns ([PostgreSQL, Multicolumn Indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html)).
- **Rule of thumb:** equality columns first, then the range or sort column.

**Prompt phrase:**

```text
Create a composite index for this query: equality columns first, then the sort column in the same direction. Show EXPLAIN before and after.
```

**Neighboring words:** *leftmost prefix* (the first columns of the index), *selectivity* (how few rows match), *covering index* (holds everything that's needed)

<sub>[Example source](examples/databases.pairs)</sub>

## N+1 query

<table>
<tr><th width="50%">✕ Bad: 1 query for the list, then 50 more</th><th width="50%">✓ Good: 2 queries, however long the list is</th></tr>
<tr><td valign="top">

```ts
const books = await db.query(
  "SELECT * FROM book LIMIT 50");

for (const b of books) {
  b.author = await db.query(
    "SELECT * FROM author WHERE id = $1",
    [b.author_id]);
}
```

</td><td valign="top">

```ts
const books = await db.query(
  "SELECT * FROM book LIMIT 50");

const authors = await db.query(
  "SELECT * FROM author WHERE id = ANY($1)",
  [books.map(b => b.author_id)]);

const byId = new Map(authors.map(a => [a.id, a]));
for (const b of books)
  b.author = byId.get(b.author_id);
```

</td></tr>
</table>

**What it is:** One query for a list, followed by one more query for each item in it.

**When to use it:** Look for it wherever a loop touches the database. Object-relational mappers hide it well.

**Typical value:**

- **Rule of thumb:** the number of queries must not grow with the number of rows.

**Prompt phrase:**

```text
Find the N+1 query, load the authors in one batch, and add a test that fails if the request needs more than 3 queries.
```

**Neighboring words:** *eager loading* (loading related data at once), *batching* (collecting questions), *DataLoader* (a tool that batches)

<sub>[Example source](examples/databases.pairs)</sub>

## Query plan

<table>
<tr><th width="50%">✕ Bad: "The database is slow today"</th><th width="50%">✓ Good: The plan names the slow step</th></tr>
<tr><td valign="top">

```text
Query takes 1.9 s. Added a bigger server.
Query takes 1.7 s.
```

</td><td valign="top">

```text
Seq Scan on message
  (actual time=0.03..1874 rows=30 loops=1)
  Filter: (chat_id = 9)
  Rows Removed by Filter: 9999970
Execution Time: 1874.512 ms

-- reads 10 million rows to keep 30:
-- an index on chat_id is missing
```

</td></tr>
</table>

**What it is:** The steps a database takes for a query, with the cost and time of each.

**When to use it:** Read it before you add any index.

**Typical value:**

- **Sourced:** EXPLAIN ANALYZE really runs the query and shows true row counts and times ([PostgreSQL, Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)).
- **Rule of thumb:** look for a large gap between estimated and real rows, and for many rows removed by a filter.

**Prompt phrase:**

```text
Run EXPLAIN (ANALYZE, BUFFERS) for this query. Name the most expensive step, why it's expensive, and one change.
```

**Neighboring words:** *sequential scan* (reads the whole table), *estimate* (how many rows are expected), *statistics* (what the planner knows)

<sub>[Example source](examples/databases.pairs)</sub>

## Transaction

<table>
<tr><th width="50%">✕ Bad: Crash in between: the money has vanished</th><th width="50%">✓ Good: Both steps or none</th></tr>
<tr><td valign="top">

```sql
UPDATE purse SET cents = cents - 500 WHERE id = 1;
-- the server crashes here
UPDATE purse SET cents = cents + 500 WHERE id = 2;
```

</td><td valign="top">

```sql
BEGIN;
UPDATE purse SET cents = cents - 500 WHERE id = 1;
UPDATE purse SET cents = cents + 500 WHERE id = 2;
COMMIT;
```

</td></tr>
</table>

**What it is:** A group of changes that succeed together or not at all.

**When to use it:** Use it when several rows must agree. Keep it short, and never wait for another service inside it.

**Typical value:**

- **Sourced:** the steps in between aren't visible to other transactions, and if something fails, none of them affects the database ([PostgreSQL, Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)).
- **Rule of thumb:** under about 100 ms.

**Prompt phrase:**

```text
Put both updates into one transaction, move the email out of it, and roll back if the balance would fall below zero.
```

**Neighboring words:** *atomicity* (all or nothing), *commit* (makes it final), *rollback* (takes it back)

<sub>[Example source](examples/databases.pairs)</sub>

## Isolation level

<table>
<tr><th width="50%">✕ Bad: Both doctors go home at the same time</th><th width="50%">✓ Good: The second one gets an error and tries again</th></tr>
<tr><td valign="top">

```sql
BEGIN;
SELECT count(*) FROM on_call;   -- 2, so I may go
DELETE FROM on_call WHERE doctor = 'Ada';
COMMIT;
-- Bo does the same in parallel: nobody is left
```

</td><td valign="top">

```sql
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT count(*) FROM on_call;   -- 2, so I may go
DELETE FROM on_call WHERE doctor = 'Ada';
COMMIT;
-- Bo gets error 40001, tries again, sees 1
```

</td></tr>
</table>

**What it is:** How much parallel transactions may notice of each other.

**When to use it:** Choose it on purpose where a decision depends on other rows.

**Typical value:**

- **Sourced:** Read Committed is PostgreSQL's default. Serializable behaves as if the transactions ran one after the other, and applications must be ready to retry ([PostgreSQL, Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)).

**Prompt phrase:**

```text
Run the on-call change as SERIALIZABLE and retry up to 3 times on SQLSTATE 40001.
```

**Neighboring words:** *write skew* (two correct changes that are wrong together), *dirty read* (seeing unfinished changes), *serialization failure* (please try again)

<sub>[Example source](examples/databases.pairs)</sub>

## Online migration

<table>
<tr><th width="50%">✕ Bad: Locks the table while the index is built</th><th width="50%">✓ Good: People keep writing while it's built</th></tr>
<tr><td valign="top">

```sql
CREATE INDEX message_author ON message (author_id);

ALTER TABLE message
  ADD FOREIGN KEY (author_id) REFERENCES author;
```

</td><td valign="top">

```sql
SET lock_timeout = '2s';
CREATE INDEX CONCURRENTLY message_author
  ON message (author_id);
ALTER TABLE message
  ADD CONSTRAINT message_author_fk
  FOREIGN KEY (author_id) REFERENCES author
  NOT VALID;
ALTER TABLE message
  VALIDATE CONSTRAINT message_author_fk;
```

</td></tr>
</table>

**What it is:** Changing a table while the application goes on working.

**When to use it:** Use it for every change to a large or busy table.

**Typical value:**

- **Sourced:** a normal index build blocks writes to the table, and CONCURRENTLY doesn't, but it takes longer and can't run inside a transaction ([PostgreSQL, CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html)).
- **Rule of thumb:** set a lock_timeout of 1 to 5 s, so a waiting change doesn't hold up everyone else.

**Prompt phrase:**

```text
Write the migration without blocking writes: lock_timeout of 2 s, CREATE INDEX CONCURRENTLY, and the constraint as NOT VALID, validated later.
```

**Neighboring words:** *lock queue* (others wait behind the waiting one), *backfill* (filling old rows), *expand and contract* (adding first, removing later)

<sub>[Example source](examples/databases.pairs)</sub>

## Connection pool

<table>
<tr><th width="50%">✕ Bad: A new connection for every request</th><th width="50%">✓ Good: Ten connections that take turns</th></tr>
<tr><td valign="top">

```ts
app.get("/tides", async (req, res) => {
  const client = new Client(config);
  await client.connect();
  const r = await client.query(SQL);
  res.json(r.rows);
});
```

</td><td valign="top">

```ts
const pool = new Pool({
  ...config,
  max: 10,
  connectionTimeoutMillis: 2000,
});

app.get("/tides", async (req, res) => {
  const r = await pool.query(SQL);
  res.json(r.rows);
});
```

</td></tr>
</table>

**What it is:** A small set of open database connections shared by all requests.

**When to use it:** Use it in every server. With serverless functions, put a pooler in between.

**Typical value:**

- **Rule of thumb:** start with about 2 × CPU cores of the database server. More connections often make it slower, not faster.

**Prompt phrase:**

```text
Use one pool per process with max 10, a 2 s wait limit for a connection, and count the waiting requests as a metric.
```

**Neighboring words:** *pool exhaustion* (all are taken), *pooler* (a separate program, such as PgBouncer), *idle timeout* (closing unused ones)

<sub>[Example source](examples/databases.pairs)</sub>

## Upsert

<table>
<tr><th width="50%">✕ Bad: Look first, then insert: two at once crash</th><th width="50%">✓ Good: One statement that does both</th></tr>
<tr><td valign="top">

```sql
SELECT 1 FROM visit WHERE page = '/bees';
-- nothing found
INSERT INTO visit (page, hits) VALUES ('/bees', 1);
-- error, if someone was faster
```

</td><td valign="top">

```sql
INSERT INTO visit (page, hits)
VALUES ('/bees', 1)
ON CONFLICT (page)
DO UPDATE SET hits = visit.hits + 1;
```

</td></tr>
</table>

**What it is:** One command that inserts a row, or updates it if it already exists.

**When to use it:** Use it for counters, settings, synchronization, and everything that may arrive twice.

**Typical value:**

- **Sourced:** ON CONFLICT DO UPDATE guarantees an atomic insert or update, even under heavy load ([PostgreSQL, INSERT](https://www.postgresql.org/docs/current/sql-insert.html)).

**Prompt phrase:**

```text
Replace the check-then-insert with INSERT ... ON CONFLICT DO UPDATE, based on a unique constraint.
```

**Neighboring words:** *atomic* (can't be split), *check-then-act* (the risky pattern), *merge* (a more general command)

<sub>[Example source](examples/databases.pairs)</sub>

## Read replica

<table>
<tr><th width="50%">✕ Bad: Reports and orders fight for one server</th><th width="50%">✓ Good: Reports read from a copy</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  A[Shop] -->|orders| P[(Primary)]
  R[Yearly report] -->|12 min query| P
```

</td><td valign="top">

```mermaid
flowchart LR
  A[Shop] -->|orders| P[(Primary)]
  P -.->|copies, slightly late| C[(Replica)]
  R[Yearly report] -->|12 min query| C
```

</td></tr>
</table>

**What it is:** A copy of the database that only answers reading queries.

**When to use it:** Use it for reports, search, and read-heavy products.

**Typical value:**

- **Sourced:** PostgreSQL's streaming replication is asynchronous by default, so there's a small delay ([PostgreSQL, Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html)).
- **Rule of thumb:** read your own fresh changes from the main server, or wait until the copy has caught up.

**Prompt phrase:**

```text
Send reports to the replica. After a write, read from the primary for 5 s for this user. Alert at a lag over 10 s.
```

**Neighboring words:** *replication lag* (how far the copy is behind), *primary* (the server that writes), *read-your-writes* (seeing your own change at once)

<sub>[Example source](examples/databases.pairs)</sub>

## Partitioning

<table>
<tr><th width="50%">✕ Bad: Deleting old rows takes all night</th><th width="50%">✓ Good: Old months are dropped in a moment</th></tr>
<tr><td valign="top">

```sql
CREATE TABLE reading (
  sensor int, at timestamptz, celsius real
);
DELETE FROM reading WHERE at < '2025-01-01';
-- 400 million rows, 6 hours
```

</td><td valign="top">

```sql
CREATE TABLE reading (
  sensor int, at timestamptz, celsius real
) PARTITION BY RANGE (at);

CREATE TABLE reading_2025_01
  PARTITION OF reading
  FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');

DROP TABLE reading_2025_01;   -- a moment
```

</td></tr>
</table>

**What it is:** Splitting one large table into parts, for example by month.

**When to use it:** Use it for logs, measurements, and events that are deleted by age.

**Typical value:**

- **Sourced:** as a rule of thumb, it's worthwhile once the table is larger than the server's memory ([PostgreSQL, Table Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html)).

**Prompt phrase:**

```text
Partition the readings by month, create partitions 3 months ahead, and drop those older than 13 months.
```

**Neighboring words:** *partition pruning* (skipping parts that don't matter), *retention* (how long data is kept), *sharding* (spreading over several servers)

<sub>[Example source](examples/databases.pairs)</sub>

## Point-in-time recovery

<table>
<tr><th width="50%">✕ Bad: Last night's copy: today is lost</th><th width="50%">✓ Good: Back to one second before the mistake</th></tr>
<tr><td valign="top">

```text
02:00  nightly dump
14:07  someone runs DELETE without WHERE
14:30  restore the dump

lost: 12 hours of orders
```

</td><td valign="top">

```text
02:00  base backup, then a log of every change
14:07:31  someone runs DELETE without WHERE
14:30  restore to 14:07:30

lost: 1 second of orders
```

</td></tr>
</table>

**What it is:** Restoring a database to any chosen moment.

**When to use it:** Use it for every database that matters, and practice restoring.

**Typical value:**

- **Sourced:** PostgreSQL combines a base backup with the archived write-ahead log for this ([PostgreSQL, Continuous Archiving and PITR](https://www.postgresql.org/docs/current/continuous-archiving.html)).
- **Rule of thumb:** test a full restore at least every 3 months, and write down how long it took.

**Prompt phrase:**

```text
Set up base backups every day and continuous WAL archiving for 14 days. Write a restore runbook and a monthly automatic restore test.
```

**Neighboring words:** *RPO* (how much data you may lose), *RTO* (how long it may take), *write-ahead log* (the diary of all changes)

<sub>[Example source](examples/databases.pairs)</sub>
<!-- pairs:end -->
