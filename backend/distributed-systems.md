<!-- status: done -->
# Distributed systems

<!-- pairs:start -->
## At-least-once delivery

<table>
<tr><th width="50%">✕ Bad: The message comes twice, so does the package</th><th width="50%">✓ Good: Seen before? Then do nothing</th></tr>
<tr><td valign="top">

```ts
queue.on("order.paid", async (msg) => {
  await shipParcel(msg.orderId);
});
```

</td><td valign="top">

```ts
queue.on("order.paid", async (msg) => {
  await db.transaction(async (tx) => {
    const isNew = await tx.run(
      `INSERT INTO seen (id) VALUES ($1)
       ON CONFLICT DO NOTHING`, [msg.id]);
    if (isNew.rowCount === 0) return;
    await tx.createShipment(msg.orderId);
  });
});
```

</td></tr>
</table>

**What it is:** A queue that guarantees every message arrives, but perhaps more than once.

**When to use it:** Assume it for almost every queue and every webhook.

**Typical value:**

- **Rule of thumb:** save the message ID and the change in the same transaction, and keep the IDs for at least as long as the queue may repeat messages.

**Prompt phrase:**

```text
Assume at-least-once delivery. Make the consumer idempotent: store the message ID with a
unique constraint in the same transaction as the change.
```

**Neighboring words:** *idempotent consumer* (handles doubles), *acknowledgment* ("done, you can delete it"), *at-most-once* (may lose messages)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Transactional outbox

<table>
<tr><th width="50%">✕ Bad: Saved, then crashed: nobody hears about it</th><th width="50%">✓ Good: The message is saved together with the order</th></tr>
<tr><td valign="top">

```ts
await db.saveOrder(order);
// crash here: the stock never hears about it
await queue.publish("order.created", order);
```

</td><td valign="top">

```ts
await db.transaction(async (tx) => {
  await tx.saveOrder(order);
  await tx.insert("outbox", {
    type: "order.created",
    body: order,
  });
});
// a relay sends the rows from "outbox"
```

</td></tr>
</table>

**What it is:** Writing a message into a table in the same transaction as the data, and sending it from there.

**When to use it:** Use it whenever a database change and a message must not drift apart.

**Typical value:**

- **Rule of thumb:** a separate process sends open rows every second or reads the database log. Expect doubles.

**Prompt phrase:**

```text
Use a transactional outbox: write order and event in one transaction, a relay publishes
unsent rows in order, and consumers are idempotent.
```

**Neighboring words:** *dual write* (writing to two places without protection), *relay* (the process that sends), *change data capture* (reading the log of the database)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Saga

<table>
<tr><th width="50%">✕ Bad: Hotel failed, but the flight stays booked</th><th width="50%">✓ Good: Each step knows how to undo itself</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  A[Book flight ✓] --> B[Book hotel ✗] --> C[Error page]
  A -.-> D[Flight still booked and paid]
```

</td><td valign="top">

```mermaid
flowchart LR
  A[Book flight ✓] --> B[Book hotel ✗]
  B --> C[Cancel flight ✓]
  C --> D[Tell the traveler: nothing was charged]
```

</td></tr>
</table>

**What it is:** A chain of steps in several services, in which each step has an action that undoes it.

**When to use it:** Use it when one process touches several systems that can't share a transaction.

**Typical value:**

- **Rule of thumb:** put the step that's hardest to undo last.

**Prompt phrase:**

```text
Design the booking as a saga: flight, hotel, payment. Define the compensation for each step,
what happens if the compensation fails, and where the state is stored.
```

**Neighboring words:** *compensation* (the undoing step), *orchestrator* (one place directs the steps), *choreography* (services react to events)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Timeout budget

<table>
<tr><th width="50%">✕ Bad: The user has gone, the services still work</th><th width="50%">✓ Good: Each call gets only the time that's left</th></tr>
<tr><td valign="top">

```text
App      waits  2 s
Gateway  waits 30 s
Orders   waits 30 s
Stock    answers after 9 s, to nobody
```

</td><td valign="top">

```text
App      2000 ms in total
Gateway  used  50, hands on 1950
Orders   used 300, hands on 1650
Stock    1650 ms left, or it stops
```

</td></tr>
</table>

**What it is:** One time limit for a whole request, handed down to every service involved.

**When to use it:** Use it as soon as a request passes through more than two services.

**Typical value:**

- **Sourced:** Google's SRE book recommends passing deadlines on, so that servers don't waste work on requests that have already failed ([Google SRE, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)).
- **Rule of thumb:** inner limits are always shorter than outer ones.

**Prompt phrase:**

```text
Propagate a deadline: 2 s at the edge, every service subtracts what it has used and refuses
work if less than 50 ms is left.
```

**Neighboring words:** *deadline propagation* (handing the limit down), *cascading failure* (one failure brings down the next), *timeout* (the limit of one call)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Circuit breaker

<table>
<tr><th width="50%">✕ Bad: Every request waits for a dead service</th><th width="50%">✓ Good: After a few failures, stop asking for a while</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  A[1,000 requests] -->|each waits 30 s| B[Dead service]
  B --> C[Shop is down too]
```

</td><td valign="top">

```mermaid
stateDiagram-v2
  Closed --> Open: 50% of calls fail
  Open --> HalfOpen: after 30 s
  HalfOpen --> Closed: test calls work
  HalfOpen --> Open: test call fails
```

</td></tr>
</table>

**What it is:** A switch that stops calls to a failing service and tries again later with a few test calls.

**When to use it:** Use it for calls to other services, if you have a useful answer without them.

**Typical value:**

- **Rule of thumb:** open at 50% failures over at least 20 calls, wait 30 s, then let 3 test calls through.

**Prompt phrase:**

```text
Wrap the recommendations in a circuit breaker: opens at 50% errors in 10 s, half-open after
30 s, and shows bestsellers while it's open.
```

**Neighboring words:** *open* (no calls go through), *half-open* (a few tests), *fallback* (the answer without the service)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Exponential backoff with jitter

<table>
<tr><th width="50%">✕ Bad: 1,000 clients come back in the same second</th><th width="50%">✓ Good: They wait longer and at different times</th></tr>
<tr><td valign="top">

```js
async function retry(call) {
  for (let i = 0; i < 10; i++) {
    try { return await call(); }
    catch { await sleep(1000); }
  }
}
```

</td><td valign="top">

```js
async function retry(call) {
  for (let i = 0; ; i++) {
    try { return await call(); }
    catch (e) {
      if (i >= 3 || !isTemporary(e)) throw e;
      const max = Math.min(20_000, 200 * 2 ** i);
      await sleep(Math.random() * max);
    }
  }
}
```

</td></tr>
</table>

**What it is:** Waiting longer after each failed attempt, plus a random part.

**When to use it:** Use it for all automatic retries, and only for requests that may be repeated.

**Typical value:**

- **Sourced:** Google recommends randomized exponential backoff and a limit on the number of retries ([Google SRE, Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/)).
- **Rule of thumb:** 3 to 5 attempts, starting at 100 to 200 ms, never longer than about 20 s, and random between 0 and the limit.

**Prompt phrase:**

```text
Retry only 429, 502, 503, 504, and network errors, at most 4 times, with full jitter and a
base of 200 ms. Respect Retry-After.
```

**Neighboring words:** *full jitter* (random from 0 to the limit), *retry storm* (retries make the failure worse), *retry budget* (at most 10% extra requests)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Eventual consistency

<table>
<tr><th width="50%">✕ Bad: "Saved!" and the old name is still there</th><th width="50%">✓ Good: The own change is visible at once</th></tr>
<tr><td valign="top">

Mira changes her name to "Mira Stone".

**Saved!**

Profile: Mira Steen

</td><td valign="top">

Mira changes her name to "Mira Stone".

**Saved!** In search, it may take a few seconds.

Profile: Mira Stone *(read from the main database for her)*

</td></tr>
</table>

**What it is:** Copies of data that may differ for a moment but become the same in the end.

**When to use it:** Accept it for likes, search, and feeds. Don't accept it for balances and permissions.

**Typical value:**

- **Rule of thumb:** say how late it may be, for example 5 s, and measure it.

**Prompt phrase:**

```text
The search index is eventually consistent with a target of under 5 s. Show people their own
changes at once, and write down which screens may be stale.
```

**Neighboring words:** *strong consistency* (everyone sees the newest), *stale read* (an old value), *convergence* (becoming the same)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## CAP trade-off

<table>
<tr><th width="50%">✕ Bad: "We want all three"</th><th width="50%">✓ Good: A decision for each feature</th></tr>
<tr><td valign="top">

"The system must always be available, always be up to date, and survive every network failure."

</td><td valign="top">

| Feature | If the network splits |
| --- | --- |
| Seat booking | refuse: two people on one seat is worse |
| Seat map | show it, with "as of 12:04" |
| Reviews | accept and merge later |

</td></tr>
</table>

**What it is:** If the network between servers breaks, you can answer with possibly old data or refuse to answer.

**When to use it:** Decide it for each feature, not for the whole system.

**Typical value:**

- **Rule of thumb:** ask: "What's worse here, a wrong answer or none?"

**Prompt phrase:**

```text
For each feature, decide what happens during a network split: refuse or answer with old
data. Give the reason in one sentence.
```

**Neighboring words:** *partition* (the servers can't reach each other), *availability* (every request gets an answer), *linearizable* (looks like a single copy)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Quorum

<table>
<tr><th width="50%">✕ Bad: Two halves, two bosses</th><th width="50%">✓ Good: Only the side with the majority goes on</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  subgraph Left
    A[Server 1: leader]
  end
  subgraph Right
    B[Server 2: leader too]
  end
  A x--x B
```

</td><td valign="top">

```mermaid
flowchart LR
  subgraph Left
    A[Server 1: 1 of 3, stops]
  end
  subgraph Right
    B[Server 2: leader, 2 of 3]
    C[Server 3]
    B --- C
  end
  A x--x B
```

</td></tr>
</table>

**What it is:** The minimum number of servers that must agree before something counts.

**When to use it:** Use it for choosing a leader and for data that mustn't split.

**Typical value:**

- **Rule of thumb:** a majority: 2 of 3 or 3 of 5. An even number brings no extra safety.

**Prompt phrase:**

```text
Run 5 nodes in 3 zones with a majority quorum. Explain what happens if one zone fails and if
two fail.
```

**Neighboring words:** *split brain* (two leaders at once), *consensus* (agreeing in spite of failures), *Raft* (a well-known method for it)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Consistent hashing

<table>
<tr><th width="50%">✕ Bad: One more server: 75% of the keys move</th><th width="50%">✓ Good: One more server: only its share moves</th></tr>
<tr><td valign="top">

```text
server = hash(key) % number_of_servers

key   hash  3 servers  4 servers
owl     17      2          1      moved
fox     22      1          2      moved
elk     31      1          3      moved
bee     36      0          0
```

</td><td valign="top">

```text
ring: A at 10, B at 20, C at 40, new: D at 25

key   hash  3 servers  4 servers
owl     17      B          B
fox     22      C          D      moved
elk     31      C          C
bee     36      C          C
```

</td></tr>
</table>

**What it is:** A way of assigning keys to servers so that few keys move when a server is added or removed.

**When to use it:** Use it for caches and databases that are spread over several servers.

**Typical value:**

- **Rule of thumb:** 100 to 200 virtual points per server, for an even spread.

**Prompt phrase:**

```text
Assign keys with consistent hashing and 150 virtual nodes per server. Show how many keys
move when a fourth server is added.
```

**Neighboring words:** *virtual node* (one of many points of a server), *rebalancing* (moving data), *hot key* (one key that everybody wants)

<sub>[Example source](examples/distributed-systems.pairs)</sub>

## Dead letter queue

<table>
<tr><th width="50%">✕ Bad: One broken message blocks everyone</th><th width="50%">✓ Good: After 5 attempts, it's put aside</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  Q[Order 881: date is broken] --> W[Worker] -->|fails, again and again| Q
  N[412 good orders wait behind it] -.-> Q
```

</td><td valign="top">

```mermaid
flowchart LR
  Q[Orders] --> W[Worker] --> D[Done: 412]
  W -->|after 5 attempts| L[Dead letters: order 881]
  L --> A[Alert, fix, replay]
```

</td></tr>
</table>

**What it is:** A separate place for messages that failed too often.

**When to use it:** Set one up for every queue, with an alert and a way to send messages back.

**Typical value:**

- **Rule of thumb:** 3 to 5 attempts, then aside. The alert goes off at the first message.

**Prompt phrase:**

```text
Add a dead letter queue after 5 attempts, keep the error and the original message, alert at
count over 0, and build a replay command.
```

**Neighboring words:** *poison message* (always fails), *replay* (sending it again), *triage* (looking through and deciding)

<sub>[Example source](examples/distributed-systems.pairs)</sub>
<!-- pairs:end -->
