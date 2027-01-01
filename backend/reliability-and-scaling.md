<!-- status: done -->
# Reliability and scaling

<!-- pairs:start -->
## Service level objective

<table>
<tr><th width="50%">✕ Bad: "Always available"</th><th width="50%">✓ Good: 99.9% in 28 days, measured at the customer</th></tr>
<tr><td valign="top">

```yaml
service: checkout
goal: always available and fast
```

</td><td valign="top">

```yaml
service: checkout
slo:
  good: answered without 5xx, in under 800 ms
  counted: all POST /orders, seen at the edge
  target: 99.9%
  window: 28 days
  if_missed: no launches until it's back
```

</td></tr>
</table>

**What it is:** A target in numbers for how well a service must work.

**When to use it:** Set 1 to 3 for each important journey, such as "search" or "pay".

**Typical value:**

- **Sourced:** Google advises choosing a few indicators that matter to users and not aiming for 100% ([Google SRE, Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)).
- **Rule of thumb:** 99.9% in 28 days allows about 40 minutes of failure.

**Prompt phrase:**

```text
Write an SLO for checkout: which requests count, what counts as good, the target, the
window, and what we do when it's missed.
```

**Neighboring words:** *SLI* (what's measured), *SLA* (a contract with a penalty), *nines* (99.9% is "three nines")

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Error budget

<table>
<tr><th width="50%">✕ Bad: Argument: launch or stability?</th><th width="50%">✓ Good: 31 of 40 minutes used: launch on Monday, not today</th></tr>
<tr><td valign="top">

**Dev:** "We have to launch today."

**Ops:** "It's too risky."

*(one hour later, the louder one wins)*

</td><td valign="top">

**Checkout, 28 days**

Budget 40 min, used 31 min, 9 left

Our rule from 75% on: only launches with an off switch.

→ Flag added. Launch on Monday at 5%.

</td></tr>
</table>

**What it is:** The amount of failure that a target allows, used as a budget for risk.

**When to use it:** Use it to decide between new features and repairs without arguing.

**Typical value:**

- **Sourced:** an SLO of 99.9% leaves an error budget of 0.1% ([Google SRE, Embracing Risk](https://sre.google/sre-book/embracing-risk/)).
- **Rule of thumb:** at 50% used, take less risk. At 100%, only repairs.

**Prompt phrase:**

```text
Write an error budget policy: what we stop at 50%, 75%, and 100% used, who decides, and how
we get out again.
```

**Neighboring words:** *burn rate* (how fast it's being used), *budget policy* (what happens then), *toil* (manual work that returns)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Load shedding

<table>
<tr><th width="50%">✕ Bad: Takes everyone and serves nobody</th><th width="50%">✓ Good: Says no early, so the rest get through</th></tr>
<tr><td valign="top">

```ts
app.use(async (req, res, next) => {
  next();   // 900 at once, each one takes 40 s
});
```

</td><td valign="top">

```ts
let inFlight = 0;

app.use((req, res, next) => {
  const limit = req.path === "/pay" ? 300 : 200;
  if (inFlight >= limit)
    return res.set("Retry-After", "2")
      .sendStatus(503);
  inFlight++;
  res.on("close", () => inFlight--);
  next();
});
```

</td></tr>
</table>

**What it is:** Refusing some requests during overload, so that the others still get answers.

**When to use it:** Use it at every service that can be overrun.

**Typical value:**

- **Sourced:** Google recommends serving degraded results or refusing requests early when overloaded ([Google SRE, Handling Overload](https://sre.google/sre-book/handling-overload/)).
- **Rule of thumb:** refuse unimportant things first: suggestions before search, and search before payment.

**Prompt phrase:**

```text
Shed load at 200 requests in flight: 503 with Retry-After for suggestions first, and never
for payments. Measure how many were refused.
```

**Neighboring words:** *graceful degradation* (doing less instead of nothing), *priority* (what matters most), *goodput* (useful answers per second)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Graceful degradation

<table>
<tr><th width="50%">✕ Bad: No star ratings, so no product page</th><th width="50%">✓ Good: The page comes, just without stars</th></tr>
<tr><td valign="top">

```ts
const [product, stars] = await Promise.all([
  getProduct(id),
  getStars(id),
]);
res.json({ product, stars });
```

</td><td valign="top">

```ts
const [product, stars] = await Promise.all([
  getProduct(id),
  withTimeout(getStars(id), 300)
    .catch(() => null),
]);
res.json({ product, stars });
```

</td></tr>
</table>

**What it is:** Leaving out a less important part when it fails, instead of failing completely.

**When to use it:** Decide for each part of a page: can it be missing?

**Typical value:**

- **Rule of thumb:** 200 to 300 ms for optional parts, then go on without them.

**Prompt phrase:**

```text
Mark each dependency as required or optional. Give optional ones 300 ms and a fallback, and
show a quiet note instead of an error.
```

**Neighboring words:** *fallback* (the substitute), *critical dependency* (nothing works without it), *bulkhead* (separate resources so one failure stays small)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Statelessness

<table>
<tr><th width="50%">✕ Bad: The cart lives in server 3</th><th width="50%">✓ Good: Every server can answer everyone</th></tr>
<tr><td valign="top">

```ts
const carts = new Map<string, Cart>();

app.post("/cart", (req, res) => {
  carts.set(req.user.id, req.body);
  res.sendStatus(204);
});
```

</td><td valign="top">

```ts
app.post("/cart", async (req, res) => {
  await store.set(`cart:${req.user.id}`,
    JSON.stringify(req.body), "EX", 86400);
  res.sendStatus(204);
});
```

</td></tr>
</table>

**What it is:** Servers that keep nothing between requests, so any of them can take the next one.

**When to use it:** Use it for all web servers that you want to multiply or replace.

**Typical value:**

- **Rule of thumb:** test: switch off any server in the middle of the day. Nobody should notice.

**Prompt phrase:**

```text
Make the service stateless: move sessions and uploads into shared storage, then run 3 copies
and kill one during the load test.
```

**Neighboring words:** *horizontal scaling* (more servers), *vertical scaling* (a larger server), *sticky session* (always the same server, a crutch)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Graceful shutdown

<table>
<tr><th width="50%">✕ Bad: Every deployment cuts off 30 people</th><th width="50%">✓ Good: Finishes the open requests, then ends</th></tr>
<tr><td valign="top">

```ts
process.on("SIGTERM", () => process.exit(0));
```

</td><td valign="top">

```ts
process.on("SIGTERM", async () => {
  ready = false;          // no new visitors
  await sleep(5000);
  setTimeout(() => process.exit(1), 20_000).unref();
  server.close(async () => {
    await pool.end();     // last ones are done
    process.exit(0);
  });
});
```

</td></tr>
</table>

**What it is:** Ending a program so that running work is completed first.

**When to use it:** Use it in every service that's restarted while people use it.

**Typical value:**

- **Sourced:** Kubernetes sends TERM first and by default waits 30 s before it kills the process ([Kubernetes, Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/)).

**Prompt phrase:**

```text
On SIGTERM: fail the readiness check, wait 5 s, stop accepting connections, finish open
requests for up to 20 s, close the pool, and exit 0.
```

**Neighboring words:** *draining* (letting requests run out), *SIGTERM* (the polite signal), *SIGKILL* (the one that can't be refused)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Liveness and readiness

<table>
<tr><th width="50%">✕ Bad: The database is slow, so all servers restart</th><th width="50%">✓ Good: "I'm alive" and "I can work" are two questions</th></tr>
<tr><td valign="top">

```ts
app.get("/health", async (req, res) => {
  await db.query("SELECT 1");
  res.sendStatus(200);
});
```

</td><td valign="top">

```ts
app.get("/livez", (req, res) => {
  res.sendStatus(200);
});

app.get("/readyz", (req, res) => {
  res.sendStatus(warmedUp && !stopping ? 200 : 503);
});
```

</td></tr>
</table>

**What it is:** Two checks: whether a program must be restarted, and whether it may get requests now.

**When to use it:** Use both behind every load balancer.

**Typical value:**

- **Sourced:** a failed liveness probe restarts the container, and a failed readiness probe takes it out of the traffic ([Kubernetes, Probes](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)).
- **Rule of thumb:** liveness must never ask about the database.

**Prompt phrase:**

```text
Add /livez that only proves that the process answers, and /readyz that checks startup and
shutdown. Explain why the database isn't in liveness.
```

**Neighboring words:** *health check* (the general word), *startup probe* (for slow starts), *restart loop* (starts and dies again and again)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Capacity planning

<table>
<tr><th width="50%">✕ Bad: "We'll just scale"</th><th width="50%">✓ Good: The limit, the peak, and the reserve</th></tr>
<tr><td valign="top">

"It's in the cloud. It scales by itself."

</td><td valign="top">

Expected peak: **1,800 requests/s**<br>
One server, measured: **220 requests/s**

With 30% reserve: 1,800 × 1.3 = 2,340 → 11 servers<br>
In 3 zones, one may fail: 6 per zone = **18 servers**

Breaks first: the database, at 2,600/s

</td></tr>
</table>

**What it is:** Calculating whether the system can carry the expected load, including failures.

**When to use it:** Use it before campaigns, launches, and every new season.

**Typical value:**

- **Rule of thumb:** enough reserve that the peak still fits if one location fails, and at most about 60 to 70% use at the normal peak.

**Prompt phrase:**

```text
Plan capacity for Black Friday: expected peak, measured limit per server, one zone down, 30%
reserve. Show the calculation and the first thing that breaks.
```

**Neighboring words:** *headroom* (the reserve), *N+1* (one more than needed), *bottleneck* (what reaches its limit first)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Load test

<table>
<tr><th width="50%">✕ Bad: Clicked around, seems fast</th><th width="50%">✓ Good: Like real users, until something gives</th></tr>
<tr><td valign="top">

```js
for (let i = 0; i < 1000; i++) {
  await fetch("https://test.example/");
}
```

</td><td valign="top">

```js
export const options = {
  scenarios: {
    evening: {
      executor: "ramping-arrival-rate",
      startRate: 50, timeUnit: "1s",
      preAllocatedVUs: 800,
      stages: [
        { target: 2000, duration: "10m" },
        { target: 2000, duration: "20m" },
      ],
    },
  },
  thresholds: {
    http_req_duration: ["p(95)<400"],
    http_req_failed: ["rate<0.001"],
  },
};
```

</td></tr>
</table>

**What it is:** Creating artificial traffic to find out how much a system can take.

**When to use it:** Use it before launches and after large changes.

**Typical value:**

- **Rule of thumb:** the real mix of pages, 1.5 to 2 times the expected peak, for at least 20 minutes.

**Prompt phrase:**

```text
Write a k6 test with our real traffic mix, ramp up to 2× peak in 10 minutes, hold for 20,
and fail if p95 is over 400 ms or errors are over 0.1%.
```

**Neighboring words:** *soak test* (many hours), *spike test* (sudden rush), *open model* (new users come no matter how slow it is)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Autoscaling signal

<table>
<tr><th width="50%">✕ Bad: Scales by CPU, but the workers only wait</th><th width="50%">✓ Good: Scales by how long the jobs wait</th></tr>
<tr><td valign="top">

```yaml
workers:
  min: 2
  max: 40
  signal: cpu
  target: 80%
```

</td><td valign="top">

```yaml
workers:
  min: 2
  max: 40
  signal: age_of_oldest_job
  target: 30s
  scale_up_after: 1m
  scale_down_after: 10m
```

</td></tr>
</table>

**What it is:** The measured value that decides when servers are added or removed.

**When to use it:** Choose the value that rises first when users have to wait.

**Typical value:**

- **Rule of thumb:** queue age for workers, requests in flight for web servers, and CPU only if the work is calculating. Add fast, remove slowly.

**Prompt phrase:**

```text
Scale the workers by the age of the oldest job: target 30 s, minimum 2, maximum 40, up
within 1 minute, and down after 10 quiet minutes.
```

**Neighboring words:** *scale-out* (adding), *cooldown* (waiting before the next step), *flapping* (up and down all the time)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>

## Single point of failure

<table>
<tr><th width="50%">✕ Bad: Three servers, one power cable</th><th width="50%">✓ Good: Each part exists twice</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  L[One load balancer] --> A[Server 1] --> D[(One database)]
  L --> B[Server 2] --> D
  L --> C[Server 3] --> D
```

</td><td valign="top">

```mermaid
flowchart LR
  L1[Balancer, zone A] --> A[Server 1] --> D[(Primary, zone A)]
  L2[Balancer, zone B] --> B[Server 2] --> D
  D -.->|copies| S[(Standby, zone B)]
```

</td></tr>
</table>

**What it is:** One part whose failure stops everything.

**When to use it:** Look for it in every diagram: cover each box with your thumb and ask what still works.

**Typical value:**

- **Rule of thumb:** don't forget people, DNS, certificates, and payment providers.

**Prompt phrase:**

```text
List every single point of failure in this diagram, including people and outside services.
Name the cheapest fix for each and what we accept.
```

**Neighboring words:** *redundancy* (having it twice), *failover* (switching to the second one), *availability zone* (a separate data center)

<sub>[Example source](examples/reliability-and-scaling.pairs)</sub>
<!-- pairs:end -->
