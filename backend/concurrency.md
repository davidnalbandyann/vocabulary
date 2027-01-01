<!-- status: done -->
# Concurrency

<!-- pairs:start -->
## Race condition

<table>
<tr><th width="50%">✕ Bad: Two buy the last ticket</th><th width="50%">✓ Good: The check and the change are one step</th></tr>
<tr><td valign="top">

```ts
const { left } = await db.one(
  "SELECT seats AS left FROM show WHERE id = $1",
  [id]);
if (left > 0) {
  await db.run(
    "UPDATE show SET seats = $2 WHERE id = $1",
    [id, left - 1]);
}
```

</td><td valign="top">

```ts
const sold = await db.run(
  `UPDATE show SET seats = seats - 1
   WHERE id = $1 AND seats > 0`, [id]);

if (sold.rowCount === 0) throw new SoldOut();
```

</td></tr>
</table>

**What it is:** A bug in which the result depends on who happens to be faster.

**When to use it:** Look for it wherever code reads something, decides, and then writes.

**Typical value:**

- **Rule of thumb:** move the condition into the write itself, and check how many rows changed.

**Prompt phrase:**

```text
Find check-then-act races in this code. Make each one atomic in a single statement, and
write a test with 50 parallel buyers.
```

**Neighboring words:** *atomic* (can't be split), *check-then-act* (the risky pattern), *interleaving* (the order in which steps mix)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Optimistic locking

<table>
<tr><th width="50%">✕ Bad: The second save wipes out the first</th><th width="50%">✓ Good: The second save notices and asks</th></tr>
<tr><td valign="top">

```sql
UPDATE recipe
SET title = 'Plum cake'
WHERE id = 5;
```

</td><td valign="top">

```sql
UPDATE recipe
SET title = 'Plum cake', version = version + 1
WHERE id = 5 AND version = 12;
-- 0 rows: someone was faster, load again
```

</td></tr>
</table>

**What it is:** Saving only if nobody else has changed the record since you read it.

**When to use it:** Use it for forms and documents, where conflicts are rare.

**Typical value:**

- **Rule of thumb:** one version column. On a conflict, show both versions or try again at most 3 times.

**Prompt phrase:**

```text
Add a version column, update only if it matches, and answer 409 with the current data if no
row was changed.
```

**Neighboring words:** *pessimistic locking* (locking before you start), *version column* (a counter of changes), *conflict* (two changed the same thing)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Pessimistic locking

<table>
<tr><th width="50%">✕ Bad: Both read 100 and both withdraw 80</th><th width="50%">✓ Good: The second one waits until the first is done</th></tr>
<tr><td valign="top">

```sql
BEGIN;
SELECT cents FROM purse WHERE id = 1;
-- app: 100 >= 80, fine
UPDATE purse SET cents = 20 WHERE id = 1;
COMMIT;
```

</td><td valign="top">

```sql
BEGIN;
SELECT cents FROM purse WHERE id = 1 FOR UPDATE;
-- app: 100 >= 80, fine
UPDATE purse SET cents = cents - 80 WHERE id = 1;
COMMIT;
```

</td></tr>
</table>

**What it is:** Locking a record first, so nobody else can change it until you've finished.

**When to use it:** Use it when conflicts are common and a retry is expensive.

**Typical value:**

- **Sourced:** FOR UPDATE locks the selected rows against changes by others until the transaction ends ([PostgreSQL, Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html)).
- **Rule of thumb:** lock late, release early, and never ask another service while you hold a lock.

**Prompt phrase:**

```text
Lock the account row with SELECT FOR UPDATE, check the balance, withdraw, and commit. Lock
timeout 2 s.
```

**Neighboring words:** *row lock* (only this row), *lock contention* (many wait for it), *critical section* (the protected part)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Deadlock

<table>
<tr><th width="50%">✕ Bad: Each holds what the other one needs</th><th width="50%">✓ Good: Everyone locks in the same order</th></tr>
<tr><td valign="top">

```mermaid
sequenceDiagram
  Transfer A->>Account 1: locks
  Transfer B->>Account 2: locks
  Transfer A->>Account 2: waits for B
  Transfer B->>Account 1: waits for A
  Note over Account 1,Account 2: nobody can move
```

</td><td valign="top">

```mermaid
sequenceDiagram
  Transfer A->>Account 1: locks
  Transfer B->>Account 1: waits
  Transfer A->>Account 2: locks
  Transfer A->>Account 1: done, releases
  Transfer B->>Account 1: locks
```

</td></tr>
</table>

**What it is:** Two tasks that wait for each other forever.

**When to use it:** Think of it whenever a transaction locks more than one thing.

**Typical value:**

- **Sourced:** the best defense is to acquire locks on several objects in a consistent order ([PostgreSQL, Deadlocks](https://www.postgresql.org/docs/current/explicit-locking.html)).

**Prompt phrase:**

```text
Sort the account IDs before locking, so that all transfers lock in the same order. Retry on
SQLSTATE 40P01.
```

**Neighboring words:** *lock ordering* (always the same order), *circular wait* (the ring of waiting tasks), *victim* (the transaction that's canceled)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Queue with SKIP LOCKED

<table>
<tr><th width="50%">✕ Bad: Five workers wait for the same job</th><th width="50%">✓ Good: Each worker takes the next free one</th></tr>
<tr><td valign="top">

```sql
SELECT * FROM job
WHERE done = false
ORDER BY id
LIMIT 1
FOR UPDATE;
```

</td><td valign="top">

```sql
SELECT * FROM job
WHERE done = false
ORDER BY id
LIMIT 1
FOR UPDATE SKIP LOCKED;
```

</td></tr>
</table>

**What it is:** Workers that skip jobs already taken by others.

**When to use it:** Use it for a job queue in the database you already have, before you add another system.

**Typical value:**

- **Sourced:** SKIP LOCKED gives an inconsistent view of the data, so it isn't for general use, but it suits queue-like tables with several consumers ([PostgreSQL, SELECT](https://www.postgresql.org/docs/current/sql-select.html)).
- **Rule of thumb:** fine for up to some thousand jobs per second.

**Prompt phrase:**

```text
Build a job queue in PostgreSQL with FOR UPDATE SKIP LOCKED, attempts, run_at, and a
last_error column. Move a job to failed after 5 attempts.
```

**Neighboring words:** *worker* (a program that does jobs), *visibility timeout* (when a job becomes free again), *poison message* (a job that always fails)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Bounded concurrency

<table>
<tr><th width="50%">✕ Bad: 5,000 requests at the same moment</th><th width="50%">✓ Good: Never more than 8 at once</th></tr>
<tr><td valign="top">

```ts
await Promise.all(
  photos.map(p => makeThumbnail(p)));
```

</td><td valign="top">

```ts
const rest = [...photos];

await Promise.all(Array.from({ length: 8 },
  async () => {
    for (let p; (p = rest.shift());)
      await makeThumbnail(p);
  }));
```

</td></tr>
</table>

**What it is:** Setting a limit on how many tasks run at the same time.

**When to use it:** Use it for every loop that calls a network, a disk, or a database.

**Typical value:**

- **Rule of thumb:** start with 5 to 10 per target and raise it while you measure.

**Prompt phrase:**

```text
Process the list with at most 8 in parallel, keep the order of results, and collect the
errors instead of stopping at the first.
```

**Neighboring words:** *semaphore* (a counter of free places), *worker pool* (a fixed number of workers), *fan-out* (one task becomes many)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Backpressure

<table>
<tr><th width="50%">✕ Bad: Reads faster than it can write, memory fills up</th><th width="50%">✓ Good: Reading waits until writing is done</th></tr>
<tr><td valign="top">

```ts
const all = await readFile("whales.csv");
res.end(convert(all));   // 20 GB in memory
```

</td><td valign="top">

```ts
await pipeline(
  createReadStream("whales.csv"),
  convertRows(),
  res,
);
```

</td></tr>
</table>

**What it is:** A slow receiver making a fast sender wait.

**When to use it:** Use it for streams, uploads, and queues.

**Typical value:**

- **Sourced:** `pipeline` from `node:stream/promises` connects streams and cleans up after errors ([Node.js, Stream](https://nodejs.org/api/stream.html)).
- **Rule of thumb:** every queue has a maximum length, and a decision about what happens when it's reached.

**Prompt phrase:**

```text
Stream the export with backpressure. Memory must stay under 100 MB for a 20 GB file. Show me
how you measured it.
```

**Neighboring words:** *bounded queue* (a queue with a limit), *load shedding* (refusing work), *buffer* (the space in between)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Blocking the event loop

<table>
<tr><th width="50%">✕ Bad: One large calculation, and everyone waits</th><th width="50%">✓ Good: The calculation moves to another thread</th></tr>
<tr><td valign="top">

```ts
app.post("/login", (req, res) => {
  const h = scryptSync(req.body.pw, salt, 64);
  res.json({ ok: same(h) });
});
```

</td><td valign="top">

```ts
app.post("/login", async (req, res) => {
  const h = await scryptP(req.body.pw, salt, 64);
  res.json({ ok: same(h) });
});
```

</td></tr>
</table>

**What it is:** Long work on the only thread of a server, during which nobody else gets an answer.

**When to use it:** Watch out for it in Node.js, with large JSON, password hashing, pictures, and bad regular expressions.

**Typical value:**

- **Sourced:** Node.js advises keeping the work for each client small, and names JSON and regular expressions as risks ([Node.js, Don't Block the Event Loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop)).
- **Rule of thumb:** no task over about 50 ms on the main thread.

**Prompt phrase:**

```text
Move the PDF creation into a worker thread, and alert if event loop delay goes above 100 ms
at the 99th percentile.
```

**Neighboring words:** *event loop* (takes one task after the other), *worker thread* (a second thread), *CPU-bound* (limited by calculating, not waiting)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Cancellation

<table>
<tr><th width="50%">✕ Bad: She left, and the server keeps calculating</th><th width="50%">✓ Good: The stop signal reaches every step</th></tr>
<tr><td valign="top">

```ts
app.get("/route", async (req, res) => {
  const map = await fetch(MAPS);
  res.json(await plan(await map.json()));
});
```

</td><td valign="top">

```ts
app.get("/route", async (req, res) => {
  const gone = new AbortController();
  res.on("close", () => gone.abort());
  const signal = AbortSignal.any(
    [gone.signal, AbortSignal.timeout(10_000)]);

  const map = await fetch(MAPS, { signal });
  res.json(await plan(await map.json(), signal));
});
```

</td></tr>
</table>

**What it is:** Passing on a stop signal to everything that was started for a request.

**When to use it:** Use it for slow queries, calls to other services, and generated text.

**Typical value:**

- **Sourced:** `AbortSignal.any()` combines several signals, and `AbortSignal.timeout()` makes one with a time limit ([MDN, AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal)).

**Prompt phrase:**

```text
Create one abort signal per request from the client's disconnect and a 10 s limit, and pass
it to every query and fetch.
```

**Neighboring words:** *abort signal* (the object that says stop), *deadline* (a time limit for everything), *orphaned work* (nobody waits for it)

<sub>[Example source](examples/concurrency.pairs)</sub>

## Lease

<table>
<tr><th width="50%">✕ Bad: The worker dies, the lock stays forever</th><th width="50%">✓ Good: The lock runs out, and old holders are refused</th></tr>
<tr><td valign="top">

```text
Worker A: takes the lock
Worker A: crashes
Worker B: waits...
Worker B: still waits on Friday
```

</td><td valign="top">

```text
Worker A: lease for 15 s, token 33
Worker A: freezes
Worker B: lease for 15 s, token 34, writes
Worker A: wakes up, writes with token 33
Storage:  refused, 34 was already here
```

</td></tr>
</table>

**What it is:** A lock that ends by itself after some time unless it's renewed.

**When to use it:** Use it for jobs that only one server may do.

**Typical value:**

- **Rule of thumb:** 10 to 30 s, renewed after a third of the time. Give out a rising number with every lease, and let the storage refuse old numbers.

**Prompt phrase:**

```text
Replace the lock with a 15 s lease, renew it every 5 s, and check a fencing token at every
write.
```

**Neighboring words:** *fencing token* (a rising number against late writers), *leader election* (choosing who's in charge), *heartbeat* ("I'm still alive")

<sub>[Example source](examples/concurrency.pairs)</sub>
<!-- pairs:end -->
