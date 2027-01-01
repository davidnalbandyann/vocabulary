<!-- status: done -->
# Observability

<!-- pairs:start -->
## Structured logging

<table>
<tr><th width="50%">✕ Bad: A sentence that only people can read</th><th width="50%">✓ Good: Fields you can search and count</th></tr>
<tr><td valign="top">

```json
"Oh no, order failed for Ana after a while!!"
```

</td><td valign="top">

```json
{
  "time": "2026-05-04T09:12:31.412Z",
  "level": "error",
  "message": "order failed",
  "order_id": 881,
  "error": "card_declined",
  "duration_ms": 2140,
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

</td></tr>
</table>

**What it is:** Writing log entries as named fields instead of sentences.

**When to use it:** Use it in every service.

**Typical value:**

- **Rule of thumb:** one entry per request with everything you know, and never with passwords, tokens, or full card numbers.

**Prompt phrase:**

```text
Log one JSON event per request with trace_id, route, status, duration_ms, user_id, and the
error type. List the fields that must never be logged.
```

**Neighboring words:** *log level* (how important it is), *cardinality* (how many different values), *redaction* (blacking out secrets)

<sub>[Example source](examples/observability.pairs)</sub>

## Distributed trace

<table>
<tr><th width="50%">✕ Bad: Every service says: "It wasn't me"</th><th width="50%">✓ Good: One picture shows who was slow</th></tr>
<tr><td valign="top">

```text
web:     POST /orders took 2140 ms
orders:  all good here
stock:   all good here
payment: all good here
```

</td><td valign="top">

```text
POST /orders            |===================| 2140
  orders.save           |=|                    90
  stock.reserve           |=|                 110
  payment.charge            |==============| 1890
    dns.lookup              |============|   1620
```

</td></tr>
</table>

**What it is:** The path of one request through all services, with the time for each step.

**When to use it:** Use it as soon as a request touches more than one service.

**Typical value:**

- **Sourced:** a trace consists of spans with a parent, a start, and an end ([OpenTelemetry, OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/)). The `traceparent` header carries the ID between services ([W3C Trace Context](https://www.w3.org/TR/trace-context/)).

**Prompt phrase:**

```text
Add OpenTelemetry tracing to all three services, pass traceparent on through the queue, and
name spans after the operation and not after the ID.
```

**Neighboring words:** *span* (one step), *trace ID* (the number of the journey), *context propagation* (handing the ID on)

<sub>[Example source](examples/observability.pairs)</sub>

## Percentile

<table>
<tr><th width="50%">✕ Bad: The average hides the slow ones</th><th width="50%">✓ Good: One in a hundred waits over 6 s</th></tr>
<tr><td valign="top">

```text
Response time

average   240 ms

"Looks fine."
```

</td><td valign="top">

```text
Response time

p50       120 ms
p95       480 ms
p99     6,300 ms

"1 in 100 waits for more than 6 seconds."
```

</td></tr>
</table>

**What it is:** The value below which a certain share of measurements lies. p95 means 95% are faster.

**When to use it:** Use it for all response times instead of the average.

**Typical value:**

- **Sourced:** Google recommends percentiles, because averages can hide a long tail of slow requests ([Google SRE, Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)).
- **Rule of thumb:** p50 for the normal case, p95 and p99 for the unlucky ones. You can't average percentiles.

**Prompt phrase:**

```text
Report p50, p95, and p99 per route, calculated from histograms across all servers, and never
the average of the servers' percentiles.
```

**Neighboring words:** *long tail* (the few very slow ones), *median* (p50), *histogram* (counts per time range)

<sub>[Example source](examples/observability.pairs)</sub>

## Symptom-based alert

<table>
<tr><th width="50%">✕ Bad: Wakes someone because the CPU is at 90%</th><th width="50%">✓ Good: Wakes someone because nobody can pay</th></tr>
<tr><td valign="top">

```yaml
alert: HighCpu
when: cpu > 90%
text: CPU is high on web-3
```

</td><td valign="top">

```yaml
alert: PeopleCannotPay
when: failed payments > 5% for 5 minutes
text: About 1 in 12 payments fails
impact: 40 lost orders per minute
first_step: https://runbook.example/payments
```

</td></tr>
</table>

**What it is:** An alert about what users notice, not about one of many possible causes.

**When to use it:** Use it for everything that wakes people at night. Causes belong on the dashboard.

**Typical value:**

- **Sourced:** Google recommends that pages be urgent, important, actionable, and real ([Google SRE, Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)).

**Prompt phrase:**

```text
Rewrite these alerts: page only for symptoms users notice, each with an impact sentence, a
runbook link, and a clear first step. Everything else becomes a ticket.
```

**Neighboring words:** *page* (an alert that wakes you), *alert fatigue* (too many, so nobody reacts), *actionable* (there's something to do)

<sub>[Example source](examples/observability.pairs)</sub>

## Burn rate alert

<table>
<tr><th width="50%">✕ Bad: Rings at each small hiccup</th><th width="50%">✓ Good: Rings if the month's budget melts away</th></tr>
<tr><td valign="top">

```yaml
alert: AnyErrors
when: errors > 1%
for: 1m
```

</td><td valign="top">

```yaml
alert: BudgetBurnsFast     # SLO 99.9%, 30 days
when:
  - error_ratio[1h] > 14.4 * 0.001
  - error_ratio[5m] > 14.4 * 0.001
means: 2% of the month is gone in one hour
```

</td></tr>
</table>

**What it is:** An alert about how fast the allowed failures are being used up.

**When to use it:** Use it once you have a target in numbers (an SLO).

**Typical value:**

- **Sourced:** Google suggests paging at a burn rate of 14.4 over 1 hour, which is 2% of a 30-day budget, with a short 5-minute window so that it ends quickly ([Google SRE, Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)).

**Prompt phrase:**

```text
Create multiwindow burn rate alerts for a 99.9% SLO: page at 14.4× over 1 h and 5 min, page
at 6× over 6 h and 30 min, ticket at 1× over 3 days.
```

**Neighboring words:** *error budget* (the allowed failures), *multiwindow* (a long and a short period), *reset time* (how long it rings afterward)

<sub>[Example source](examples/observability.pairs)</sub>

## Cardinality

<table>
<tr><th width="50%">✕ Bad: One time series per customer: 2 million</th><th width="50%">✓ Good: 60 time series, and the customer is in the log</th></tr>
<tr><td valign="top">

```ts
requests.add(1, {
  path: req.path,          // /books/42, /books/43
  user_id: req.user.id,    // 2 million people
});
```

</td><td valign="top">

```ts
requests.add(1, {
  route: req.route.path,   // /books/:id
  method: req.method,
  status: `${Math.floor(res.statusCode / 100)}xx`,
});
log.info("request", { user_id: req.user.id });
```

</td></tr>
</table>

**What it is:** The number of different label combinations in a metric.

**When to use it:** Check it before adding any label. IDs, emails, and full addresses belong in logs and traces.

**Typical value:**

- **Sourced:** Prometheus warns against labels with high cardinality, such as user IDs or email addresses ([Prometheus, Naming](https://prometheus.io/docs/practices/naming/)).
- **Rule of thumb:** under about 10 to 100 values per label.

**Prompt phrase:**

```text
Limit labels to route template, method, and status class. Give me the number of time series
that results. Put user_id into the log event.
```

**Neighboring words:** *label* (a property of a metric), *time series* (one line in the chart), *route template* (/books/:id instead of /books/42)

<sub>[Example source](examples/observability.pairs)</sub>

## Four golden signals

<table>
<tr><th width="50%">✕ Bad: 64 charts, and no answer</th><th width="50%">✓ Good: Four rows that say how it's going</th></tr>
<tr><td valign="top">

**Dashboard "Server new (2) FINAL"**

Disk inodes · Threads · GC count · Load 1 · Load 5 · Load 15 · Swap · Open files · ... *(56 more)*

</td><td valign="top">

**Checkout, last hour**

| | now | normal |
| --- | --- | --- |
| Latency p95 | **1,900 ms** | 420 ms |
| Traffic | 310/s | 300/s |
| Errors | 0.1% | 0.1% |
| Saturation: connections | **98%** | 40% |

</td></tr>
</table>

**What it is:** Latency, traffic, errors, and saturation: the four things to measure first.

**When to use it:** Start every service dashboard with them.

**Typical value:**

- **Sourced:** they come from Google's SRE book ([Google SRE, The Four Golden Signals](https://sre.google/sre-book/monitoring-distributed-systems/)).
- **Rule of thumb:** one dashboard, one screen, no scrolling.

**Prompt phrase:**

```text
Build one dashboard per service with the four golden signals on top, the SLO as a line, and
deployments as vertical marks.
```

**Neighboring words:** *saturation* (how full it is), *RED* (rate, errors, duration), *USE* (utilization, saturation, errors, for machines)

<sub>[Example source](examples/observability.pairs)</sub>

## Runbook

<table>
<tr><th width="50%">✕ Bad: "Ask Jens"</th><th width="50%">✓ Good: Steps that work at 3 a.m.</th></tr>
<tr><td valign="top">

**Payments broken**

Usually it's the cache. Jens knows more.

*(Jens left in 2023.)*

</td><td valign="top">

**Payments fail**

**People notice:** "Payment not possible"

1. Provider down? → status page link
2. Yes → `flag set pay-provider backup`
3. No → last deployment under 1 h old? `deploy rollback pay`
4. No change after 15 min → call the payments on-call

</td></tr>
</table>

**What it is:** Short instructions for one particular alert.

**When to use it:** Write one for each alert that can wake someone. Update it after each use.

**Typical value:**

- **Rule of thumb:** one page: what does the user notice, how do I check it, how do I stop it, and whom do I call?

**Prompt phrase:**

```text
Write a runbook for this alert: impact, 3 checks with exact commands, the fastest safe way
to stop the damage, and when to escalate.
```

**Neighboring words:** *mitigation* (stopping the damage), *escalation* (getting more help), *on call* (whose turn it is)

<sub>[Example source](examples/observability.pairs)</sub>

## Blameless postmortem

<table>
<tr><th width="50%">✕ Bad: "Human error: Tim must be more careful"</th><th width="50%">✓ Good: Why could one command do this?</th></tr>
<tr><td valign="top">

**Cause:** Tim deleted the wrong database.

**Action:** Tim will be more careful.

</td><td valign="top">

**Impact:** 41 min, 2,300 orders lost

**Causes:** Test and production look the same. The command doesn't ask. The alert came after 19 min.

**Actions**
- Red prompt in production (Ola, 12 May)
- Deleting needs a second person (Kim, 20 May)

</td></tr>
</table>

**What it is:** A report after a failure that looks for causes in the system and not for a guilty person.

**When to use it:** Write it after every outage users noticed, within a week.

**Typical value:**

- **Sourced:** Google's postmortems assume that everyone had good intentions and did the right thing with the information they had ([Google SRE, Postmortem Culture](https://sre.google/sre-book/postmortem-culture/)).

**Prompt phrase:**

```text
Write a blameless postmortem: impact in numbers, timeline, contributing causes, what went
well, and at most 5 actions, each with an owner and a date.
```

**Neighboring words:** *contributing factor* (one of several causes), *action item* (what will change), *timeline* (what happened when)

<sub>[Example source](examples/observability.pairs)</sub>

## Correlation ID

<table>
<tr><th width="50%">✕ Bad: Which of the 9,000 lines belongs to Ana?</th><th width="50%">✓ Good: One number leads through all services</th></tr>
<tr><td valign="top">

```ts
log.error("payment failed");

res.status(500).send("Something went wrong");
```

</td><td valign="top">

```ts
const id = req.headers["x-request-id"]
  ?? crypto.randomUUID();

log.error("payment failed", { request_id: id });

res.status(500).send(
  `Payment failed. Tell support this code: ${id}`);
```

</td></tr>
</table>

**What it is:** One ID that's written into every log line of the same request.

**When to use it:** Use it in every service, and show it to people in error messages.

**Typical value:**

- **Rule of thumb:** take over the trace ID if you have tracing. Otherwise create a UUID at the entrance.

**Prompt phrase:**

```text
Create or accept a request ID at the edge, put it into every log line and outgoing call, and
show it on the error page so support can search for it.
```

**Neighboring words:** *request ID* (the same for one service), *trace ID* (the standard version), *async local storage* (keeps it during the request)

<sub>[Example source](examples/observability.pairs)</sub>

## Synthetic check

<table>
<tr><th width="50%">✕ Bad: At night nobody visits, nobody notices</th><th width="50%">✓ Good: A robot buys a book every minute</th></tr>
<tr><td valign="top">

```ts
test("home page answers", async ({ page }) => {
  await page.goto("https://shop.example");
});
```

</td><td valign="top">

```ts
test("buy a book", async ({ page }) => {
  await page.goto("https://shop.example/books/1");
  await page.getByRole("button",
    { name: "Add to cart" }).click();
  await page.getByRole("link",
    { name: "Checkout" }).click();
  await payWithTestCard(page);
  await expect(page.getByRole("heading",
    { name: "Thank you" })).toBeVisible();
});
```

</td></tr>
</table>

**What it is:** An automatic test visitor who regularly does something important in the real system.

**When to use it:** Use it for logins and payments, and for times with little traffic.

**Typical value:**

- **Rule of thumb:** every 1 to 5 minutes from at least 2 places. Ring only if 2 in a row fail.

**Prompt phrase:**

```text
Run a synthetic checkout every minute from 3 regions with a test card, exclude it from
statistics, and alert after 2 failures in a row.
```

**Neighboring words:** *real user monitoring* (measures real visitors), *uptime check* (only asks if the page answers), *canary* (the bird that warns you)

<sub>[Example source](examples/observability.pairs)</sub>
<!-- pairs:end -->
