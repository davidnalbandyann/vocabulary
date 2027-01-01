<!-- status: done -->
# API design

<!-- pairs:start -->
## Resource-oriented URL

<table>
<tr><th width="50%">✕ Bad: The verb is in the address</th><th width="50%">✓ Good: The address names a thing, the method acts</th></tr>
<tr><td valign="top">

```http
POST /getBook?id=42
POST /doDeleteBook
POST /updateBookTitle
```

</td><td valign="top">

```http
GET    /books/42
DELETE /books/42
PATCH  /books/42
```

</td></tr>
</table>

**What it is:** An address that names a thing, while the HTTP method says what happens to it.

**When to use it:** Use it for most public APIs. Keep separate action endpoints for things that don't fit, such as "send again".

**Typical value:**

- **Sourced:** HTTP methods already carry the meaning: GET is safe, PUT and DELETE are idempotent ([IETF, RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)).
- **Rule of thumb:** plural nouns, at most two levels deep.

**Prompt phrase:**

```text
Design resource-oriented URLs: plural nouns, no verbs, two levels at most, and the HTTP method carries the action.
```

**Neighboring words:** *endpoint* (an address plus a method), *RPC style* (addresses named after functions), *sub-resource* (something that belongs to another)

<sub>[Example source](examples/api-design.pairs)</sub>

## Idempotency key

<table>
<tr><th width="50%">✕ Bad: A retry after a timeout charges twice</th><th width="50%">✓ Good: The server recognizes the second attempt</th></tr>
<tr><td valign="top">

```http
POST /payments
{"order": "A-17", "amount": 4200}

-- timeout, the app tries again --

POST /payments
{"order": "A-17", "amount": 4200}

201 Created   (charged twice)
```

</td><td valign="top">

```http
POST /payments
Idempotency-Key: 7f3c-91ab
{"order": "A-17", "amount": 4200}

-- timeout, the app tries again --

POST /payments
Idempotency-Key: 7f3c-91ab
{"order": "A-17", "amount": 4200}

201 Created   (the stored first answer)
```

</td></tr>
</table>

**What it is:** A unique value sent with a request, so repeating it has the same effect as sending it once.

**When to use it:** Require it on every POST that moves money, sends something, or creates an order.

**Typical value:**

- **Rule of thumb:** a random UUID per user action, stored with the answer for at least 24 hours.

**Prompt phrase:**

```text
Accept an Idempotency-Key on POST /payments. Store key, request hash, and response for 24 hours. Same key with a different body returns 422.
```

**Neighboring words:** *safe retry* (trying again without harm), *exactly-once effect* (what the user sees), *deduplication* (removing doubles)

<sub>[Example source](examples/api-design.pairs)</sub>

## Cursor pagination

<table>
<tr><th width="50%">✕ Bad: OFFSET reads and throws away 100,000 rows</th><th width="50%">✓ Good: Continues right after the last row</th></tr>
<tr><td valign="top">

```sql
SELECT id, title, created_at
FROM posts
ORDER BY created_at DESC
LIMIT 50 OFFSET 100000;
```

</td><td valign="top">

```sql
SELECT id, title, created_at
FROM posts
WHERE (created_at, id) < ('2026-03-01 09:12', 8841)
ORDER BY created_at DESC, id DESC
LIMIT 50;
```

</td></tr>
</table>

**What it is:** Fetching the next page from a marker of the last row instead of counting rows from the start.

**When to use it:** Use it for feeds, logs, and large tables. Page numbers are fine for small lists in which people jump.

**Typical value:**

- **Sourced:** rows skipped by OFFSET still have to be computed, so a large OFFSET can be slow ([PostgreSQL, LIMIT and OFFSET](https://www.postgresql.org/docs/current/queries-limit.html)).
- **Rule of thumb:** 20 to 100 rows per page, with a cursor that clients don't have to understand.

**Prompt phrase:**

```text
Use cursor pagination sorted by (created_at, id) descending, 50 per page, with an opaque base64 cursor and a next_cursor in the response.
```

**Neighboring words:** *keyset pagination* (the database name for it), *opaque cursor* (clients must not read it), *tiebreaker* (the second sort column)

<sub>[Example source](examples/api-design.pairs)</sub>

## Problem details

<table>
<tr><th width="50%">✕ Bad: 200 OK, and the text says "error"</th><th width="50%">✓ Good: A standard error that code and people can read</th></tr>
<tr><td valign="top">

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"success": false, "msg": "Error 17"}
```

</td><td valign="top">

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json

{
  "type": "https://api.example.com/errors/date",
  "title": "The return date is too early",
  "status": 422,
  "detail": "Return 3 May is before pickup 5 May.",
  "instance": "/rentals/requests/9f2"
}
```

</td></tr>
</table>

**What it is:** A standard JSON format for errors, with a type, a title, and details.

**When to use it:** Use it for every error of an API, always in the same form.

**Typical value:**

- **Sourced:** the media type is `application/problem+json`, with type, status, title, detail, and instance ([IETF, RFC 9457, Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)).

**Prompt phrase:**

```text
Return all errors as RFC 9457 problem details, with a stable type, a helpful detail, and an errors list for invalid fields.
```

**Neighboring words:** *error envelope* (the shape of an error), *machine-readable* (code can decide), *status code* (the number of the answer)

<sub>[Example source](examples/api-design.pairs)</sub>

## Backward-compatible change

<table>
<tr><th width="50%">✕ Bad: A field gets a new name: old apps break</th><th width="50%">✓ Good: The new field is added, the old one stays</th></tr>
<tr><td valign="top">

```json
{
  "id": 42,
  "full_name": "Ama Owusu"
}
```

</td><td valign="top">

```json
{
  "id": 42,
  "name": "Ama Owusu",
  "full_name": "Ama Owusu"
}
```

</td></tr>
</table>

**What it is:** A change that existing clients survive without an update.

**When to use it:** Check every API change for it. Adding is usually safe. Removing, renaming, and making something required isn't.

**Typical value:**

- **Rule of thumb:** keep the old field for at least 6 to 12 months in public APIs, and measure who still uses it.

**Prompt phrase:**

```text
Make this change backward compatible: add the new field, keep filling the old one, mark it as deprecated, and log who still reads it.
```

**Neighboring words:** *breaking change* (old clients stop working), *additive change* (only adds), *tolerant reader* (a client that ignores unknown fields)

<sub>[Example source](examples/api-design.pairs)</sub>

## Sunset header

<table>
<tr><th width="50%">✕ Bad: One Monday the endpoint is gone</th><th width="50%">✓ Good: Every answer carries the end date</th></tr>
<tr><td valign="top">

```http
HTTP/1.1 404 Not Found
```

</td><td valign="top">

```http
HTTP/1.1 200 OK
Deprecation: @1782864000
Sunset: Thu, 31 Dec 2026 23:59:59 GMT
Link: </docs/v2-migration>; rel="sunset"
```

</td></tr>
</table>

**What it is:** A response header that tells clients on which date an endpoint will stop working.

**When to use it:** Use it together with an email and a migration guide.

**Typical value:**

- **Sourced:** `Sunset` holds an HTTP date ([IETF, RFC 8594](https://www.rfc-editor.org/rfc/rfc8594.html)), and `Deprecation` holds the time as a number with an @ ([IETF, RFC 9745](https://www.rfc-editor.org/rfc/rfc9745.html)).
- **Rule of thumb:** announce it at least 6 months ahead, and switch it off briefly as a test before the last day.

**Prompt phrase:**

```text
Deprecate v1 with Deprecation and Sunset headers, a link to the migration guide, and two announced one-hour shutdowns in the last month.
```

**Neighboring words:** *deprecation* (still works, but don't use it), *brownout* (a short test shutdown), *migration guide* (how to switch)

<sub>[Example source](examples/api-design.pairs)</sub>

## Conditional request

<table>
<tr><th width="50%">✕ Bad: The last one to save wins, silently</th><th width="50%">✓ Good: "Only if nobody has changed it"</th></tr>
<tr><td valign="top">

```http
PUT /menus/7
{"soup": "Borscht"}

200 OK   (Ines's change is gone)
```

</td><td valign="top">

```http
PUT /menus/7
If-Match: "v12"
{"soup": "Borscht"}

412 Precondition Failed
ETag: "v13"
```

</td></tr>
</table>

**What it is:** A request that's carried out only if the resource is still in a certain state.

**When to use it:** Use it against lost changes when two people edit the same thing, and to avoid sending unchanged data.

**Typical value:**

- **Sourced:** `If-Match` protects against lost updates, and the server answers 412 if the ETag doesn't match ([IETF, RFC 9110, Conditional Requests](https://www.rfc-editor.org/rfc/rfc9110.html)).

**Prompt phrase:**

```text
Return an ETag on GET and require If-Match on PUT. Answer 412 on a mismatch and 428 if the header is missing.
```

**Neighboring words:** *ETag* (the version mark of a resource), *lost update* (someone's change disappears), *304 Not Modified* (nothing new, no body)

<sub>[Example source](examples/api-design.pairs)</sub>

## Long-running operation

<table>
<tr><th width="50%">✕ Bad: The connection hangs for four minutes</th><th width="50%">✓ Good: "Accepted", and a place to ask</th></tr>
<tr><td valign="top">

```http
POST /exports

-- 240 s later --

504 Gateway Timeout
```

</td><td valign="top">

```http
POST /exports

202 Accepted
Location: /operations/51
Retry-After: 5

GET /operations/51
{"status": "running", "percent": 62}
```

</td></tr>
</table>

**What it is:** The server accepts a job at once and gives an address where its progress can be read.

**When to use it:** Use it for everything that can take longer than a few seconds, such as exports, videos, and imports.

**Typical value:**

- **Sourced:** 202 means that the request was accepted but isn't finished yet ([IETF, RFC 9110, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html)).
- **Rule of thumb:** switch to this pattern from about 5 to 10 s.

**Prompt phrase:**

```text
Make the export asynchronous: 202 with a Location for the operation, states queued, running, done, and failed, progress in percent, and Retry-After.
```

**Neighboring words:** *polling* (asking again and again), *webhook* (the server calls you), *job* (the work in the background)

<sub>[Example source](examples/api-design.pairs)</sub>

## Webhook signature

<table>
<tr><th width="50%">✕ Bad: Anyone can post "payment received"</th><th width="50%">✓ Good: Only messages with the right signature count</th></tr>
<tr><td valign="top">

```ts
app.post("/hooks/pay", (req, res) => {
  const event = JSON.parse(req.body);
  markAsPaid(event.orderId);
  res.sendStatus(200);
});
```

</td><td valign="top">

```ts
app.post("/hooks/pay", (req, res) => {
  const sent = req.headers["x-time"];
  const age = Date.now() / 1000 - Number(sent);
  const mine = createHmac("sha256", SECRET)
    .update(`${sent}.${req.body}`).digest();
  const theirs = Buffer.from(
    String(req.headers["x-signature"]), "hex");
  if (!(Math.abs(age) < 300)
    || mine.length !== theirs.length
    || !timingSafeEqual(mine, theirs))
    return res.sendStatus(401);
  queue.add(JSON.parse(req.body));
  res.sendStatus(202);
});
```

</td></tr>
</table>

**What it is:** A code calculated from the message and a shared secret that proves who sent it.

**When to use it:** Check it in every webhook receiver, before you read the content.

**Typical value:**

- **Sourced:** HMAC is defined in [IETF, RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html). Node offers `timingSafeEqual` for comparing ([Node.js, crypto.timingSafeEqual](https://nodejs.org/api/crypto.html)).
- **Rule of thumb:** reject messages older than 5 minutes, and answer with 2xx within a few seconds.

**Prompt phrase:**

```text
Verify webhooks with HMAC-SHA256 over timestamp and raw body, compare in constant time, reject after 5 minutes, and deduplicate by event ID.
```

**Neighboring words:** *HMAC* (a signature with a shared secret), *replay attack* (an old real message sent again), *constant time* (gives nothing away by its speed)

<sub>[Example source](examples/api-design.pairs)</sub>

## Rate limit response

<table>
<tr><th width="50%">✕ Bad: "Error", so the client tries even faster</th><th width="50%">✓ Good: Says how long to wait</th></tr>
<tr><td valign="top">

```http
HTTP/1.1 500 Internal Server Error
```

</td><td valign="top">

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 12
Content-Type: application/problem+json

{"title": "100 requests per minute reached",
 "status": 429}
```

</td></tr>
</table>

**What it is:** An answer that tells a client it has sent too many requests and when it may continue.

**When to use it:** Return it on every public API, and describe the limits in the docs.

**Typical value:**

- **Sourced:** 429 means "Too Many Requests" and may carry `Retry-After` ([IETF, RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html)).

**Prompt phrase:**

```text
Return 429 with Retry-After in seconds and a problem details body that names the limit and the plan.
```

**Neighboring words:** *quota* (an amount per month), *token bucket* (a way of counting), *backoff* (waiting longer each time)

<sub>[Example source](examples/api-design.pairs)</sub>

## Partial success

<table>
<tr><th width="50%">✕ Bad: 3 of 200 rows failed. Which ones?</th><th width="50%">✓ Good: A result for every row</th></tr>
<tr><td valign="top">

```json
{
  "ok": false,
  "message": "Some rows failed"
}
```

</td><td valign="top">

```json
{
  "imported": 197,
  "failed": 3,
  "errors": [
    {"row": 18, "field": "email", "code": "empty"},
    {"row": 77, "field": "email", "code": "taken"},
    {"row": 131, "field": "age", "code": "below 0"}
  ]
}
```

</td></tr>
</table>

**What it is:** An answer to a batch request that says for each item whether it worked.

**When to use it:** Use it for imports and bulk changes. Use all-or-nothing instead when the items depend on each other.

**Typical value:**

- **Rule of thumb:** limit a batch to 100 to 1,000 items.

**Prompt phrase:**

```text
Return one result per item with its index, status, and error, plus totals. Say in the docs whether the batch is atomic.
```

**Neighboring words:** *batch endpoint* (many items at once), *atomic* (all or nothing), *207 Multi-Status* (a status for mixed results)

<sub>[Example source](examples/api-design.pairs)</sub>

## Contract-first

<table>
<tr><th width="50%">✕ Bad: "Have a look at the code"</th><th width="50%">✓ Good: The contract exists before the code</th></tr>
<tr><td valign="top">

```yaml
# GET /tides
# returns tide stuff, ask Joon for the fields
```

</td><td valign="top">

```yaml
paths:
  /tides/{port}:
    get:
      parameters:
        - name: port
          in: path
          required: true
          schema: {type: string, example: brest}
      responses:
        "200":
          description: Tides for the next 24 hours
        "404":
          description: Unknown port
```

</td></tr>
</table>

**What it is:** Writing the API description first and building the server and client from it.

**When to use it:** Use it when several teams work on both sides at the same time.

**Typical value:**

- **Sourced:** OpenAPI is a standard, language-independent description of HTTP APIs ([OpenAPI Specification](https://spec.openapis.org/oas/latest.html)).

**Prompt phrase:**

```text
Write the OpenAPI contract first, with examples and every error. Generate types for the client and check the server against it in CI.
```

**Neighboring words:** *OpenAPI* (the format), *contract test* (checks both sides), *code generation* (code made from the description)

<sub>[Example source](examples/api-design.pairs)</sub>
<!-- pairs:end -->
