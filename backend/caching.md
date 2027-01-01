<!-- status: done -->
# Caching

<!-- pairs:start -->
## Cache-aside

<table>
<tr><th width="50%">✕ Bad: Every visit asks the slow database</th><th width="50%">✓ Good: Look in the cache first, fill it if empty</th></tr>
<tr><td valign="top">

```ts
async function getTide(port: string) {
  return db.loadTide(port);   // 180 ms
}
```

</td><td valign="top">

```ts
async function getTide(port: string) {
  const key = `tide:v1:${port}`;
  const hit = await cache.get(key);   // 1 ms
  if (hit) return JSON.parse(hit);

  const tide = await db.loadTide(port);
  await cache.set(key,
    JSON.stringify(tide), "EX", 60);
  return tide;
}
```

</td></tr>
</table>

**What it is:** The application looks in the cache first and, if nothing is there, reads from the source and stores the result.

**When to use it:** Use it for data that's read far more often than it changes.

**Typical value:**

- **Rule of thumb:** worth it from a hit rate of about 80%. Always set a lifetime.

**Prompt phrase:**

```text
Add cache-aside for the product page with a 60 s lifetime. If the cache is down, read from the database and don't fail.
```

**Neighboring words:** *cache hit* (found), *cache miss* (not found), *hit rate* (the share of hits)

<sub>[Example source](examples/caching.pairs)</sub>

## Cache stampede

<table>
<tr><th width="50%">✕ Bad: The entry expires: 900 requests hit the database</th><th width="50%">✓ Good: One fetches it, 899 wait for the same answer</th></tr>
<tr><td valign="top">

```ts
async function getMenu() {
  const hit = await cache.get("menu");
  if (hit) return hit;
  return fillMenu();   // 4 s, for every request
}
```

</td><td valign="top">

```ts
let running: Promise<Menu> | undefined;

async function getMenu() {
  const hit = await cache.get("menu");
  if (hit) return hit;
  running ??= fillMenu().finally(() => {
    running = undefined;
  });
  return running;   // all wait for the same one
}
```

</td></tr>
</table>

**What it is:** Many requests recalculating the same expired entry at the same moment.

**When to use it:** Protect every expensive and popular entry against it.

**Typical value:**

- **Rule of thumb:** one calculation per key at a time. Refresh popular entries shortly before they expire.

**Prompt phrase:**

```text
Prevent cache stampedes: coalesce parallel misses per key, and refresh hot keys in the background at 80% of their lifetime.
```

**Neighboring words:** *thundering herd* (everyone runs at once), *request coalescing* (many questions, one answer), *single flight* (the same idea in Go)

<sub>[Example source](examples/caching.pairs)</sub>

## TTL jitter

<table>
<tr><th width="50%">✕ Bad: 10,000 entries expire in the same second</th><th width="50%">✓ Good: They expire spread over a minute</th></tr>
<tr><td valign="top">

```ts
await cache.set(key, value, "EX", 300);
```

</td><td valign="top">

```ts
const ttl = 300 + Math.floor(Math.random() * 60);
await cache.set(key, value, "EX", ttl);
```

</td></tr>
</table>

**What it is:** Adding a small random time to each lifetime.

**When to use it:** Use it whenever many entries are created at once, such as after a deployment.

**Typical value:**

- **Rule of thumb:** ± 10 to 20% of the lifetime.

**Prompt phrase:**

```text
Add 20% random jitter to all cache lifetimes, so keys warmed up together don't expire together.
```

**Neighboring words:** *TTL* (time to live, the lifetime), *expiry* (the end of it), *load spike* (the sudden rush)

<sub>[Example source](examples/caching.pairs)</sub>

## Cache key design

<table>
<tr><th width="50%">✕ Bad: Ana sees Ben's shopping cart</th><th width="50%">✓ Good: The key names everything the answer depends on</th></tr>
<tr><td valign="top">

```ts
await cache.get("cart");
await cache.get(`price:${sku}`);
```

</td><td valign="top">

```ts
await cache.get(`cart:v3:${userId}`);
await cache.get(`price:v3:${sku}:${currency}`);
```

</td></tr>
</table>

**What it is:** Choosing the name of an entry so that it contains everything that changes the answer.

**When to use it:** Check every cached answer: does it depend on the user, language, currency, or version?

**Typical value:**

- **Rule of thumb:** pattern `thing:version:id:variant`. If in doubt about personal data, don't cache it in shared caches.

**Prompt phrase:**

```text
List everything this response depends on, put it all into the cache key, and add a schema version, so a deployment never reads old shapes.
```

**Neighboring words:** *cache poisoning* (wrong content in a shared cache), *variant* (one version of the answer), *namespace* (a prefix against collisions)

<sub>[Example source](examples/caching.pairs)</sub>

## Cache-Control directives

<table>
<tr><th width="50%">✕ Bad: no-cache doesn't mean "don't store"</th><th width="50%">✓ Good: Each answer gets the rule it needs</th></tr>
<tr><td valign="top">

```http
GET /app.9f3c1.js
Cache-Control: no-cache

GET /account
Cache-Control: max-age=3600
```

</td><td valign="top">

```http
GET /app.9f3c1.js
Cache-Control: max-age=31536000, immutable

GET /account
Cache-Control: private, no-store
```

</td></tr>
</table>

**What it is:** Words in a response header that say who may store it and for how long.

**When to use it:** Set it on every response. Without it, browsers guess.

**Typical value:**

- **Sourced:** `no-store` forbids storing. `no-cache` allows it but demands a check before reuse. `private` keeps it out of shared caches ([MDN, Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)).
- **Rule of thumb:** one year and immutable for files with a hash in the name, and no-cache for HTML.

**Prompt phrase:**

```text
Set Cache-Control per type: hashed files one year and immutable, HTML no-cache, account pages private and no-store.
```

**Neighboring words:** *fresh* (may be used without asking), *stale* (too old), *shared cache* (a CDN or proxy for many people)

<sub>[Example source](examples/caching.pairs)</sub>

## Event-based invalidation

<table>
<tr><th width="50%">✕ Bad: The new price shows after an hour</th><th width="50%">✓ Good: Saving the price clears the entry</th></tr>
<tr><td valign="top">

```ts
await db.setPrice(sku, 1990);
// cache keeps the old price for 1 hour
```

</td><td valign="top">

```ts
await db.setPrice(sku, 1990);   // committed
await cache.del(`price:v3:${sku}:EUR`);
```

</td></tr>
</table>

**What it is:** Removing a cache entry as soon as the data behind it changes.

**When to use it:** Use it when old data would do harm. Keep a lifetime anyway, in case an event is lost.

**Typical value:**

- **Rule of thumb:** delete the entry instead of writing the new value, and do it after the commit.

**Prompt phrase:**

```text
Invalidate by event after the commit, delete rather than overwrite, and keep a 10-minute lifetime as a safety net.
```

**Neighboring words:** *purge* (removing at the CDN), *tag* (removes many entries together), *stale read* (reading an old value)

<sub>[Example source](examples/caching.pairs)</sub>

## Negative caching

<table>
<tr><th width="50%">✕ Bad: A million questions about what doesn't exist</th><th width="50%">✓ Good: "Not there" is remembered too</th></tr>
<tr><td valign="top">

```ts
async function getUser(key: string, name: string) {
  const hit = await cache.get(key);
  if (hit) return JSON.parse(hit);
  const user = await db.findUser(name);
  if (user) await cache.set(
    key, JSON.stringify(user), "EX", 300);
  return user;
}
```

</td><td valign="top">

```ts
async function getUser(key: string, name: string) {
  const hit = await cache.get(key);
  if (hit === "NONE") return null;
  if (hit) return JSON.parse(hit);
  const user = await db.findUser(name);
  await cache.set(key,
    user ? JSON.stringify(user) : "NONE",
    "EX", user ? 300 : 30);
  return user;
}
```

</td></tr>
</table>

**What it is:** Storing the fact that something doesn't exist.

**When to use it:** Use it for lookups by ID, usernames, and DNS, especially against bots that guess addresses.

**Typical value:**

- **Sourced:** DNS does this too, with a time limit set by the zone ([IETF, RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html)).
- **Rule of thumb:** much shorter than for real entries, about 10 to 60 s.

**Prompt phrase:**

```text
Cache "not found" for 30 s with its own marker value, and clear it when the item is created.
```

**Neighboring words:** *cache penetration* (requests that always miss), *sentinel value* (a special marker), *Bloom filter* (says "surely not there")

<sub>[Example source](examples/caching.pairs)</sub>

## Write-through and write-behind

<table>
<tr><th width="50%">✕ Bad: Write-behind for payments: a crash eats them</th><th width="50%">✓ Good: Write-through: done only when it's stored</th></tr>
<tr><td valign="top">

```mermaid
sequenceDiagram
  App->>Cache: payment
  Cache-->>App: done
  Note over Cache: power failure
  Cache--xDatabase: never arrives
```

</td><td valign="top">

```mermaid
sequenceDiagram
  App->>Cache: payment
  Cache->>Database: payment
  Database-->>Cache: stored
  Cache-->>App: done
```

</td></tr>
</table>

**What it is:** Write-through saves to cache and database before it answers. Write-behind answers at once and saves later.

**When to use it:** Use write-through for everything important. Use write-behind for counters and measurements that may get lost.

**Typical value:**

- **Rule of thumb:** write-behind every 1 to 10 s or every few hundred changes.

**Prompt phrase:**

```text
Use write-behind only for view counts, flushed every 5 s. Everything with money is written through.
```

**Neighboring words:** *durability* (survives a crash), *flush* (writing out what's collected), *write coalescing* (many changes become one)

<sub>[Example source](examples/caching.pairs)</sub>

## Eviction policy

<table>
<tr><th width="50%">✕ Bad: Full cache: new entries are refused</th><th width="50%">✓ Good: Full cache: what nobody uses goes first</th></tr>
<tr><td valign="top">

```text
maxmemory 2gb
maxmemory-policy noeviction

-> OOM command not allowed when used memory
   > 'maxmemory'
```

</td><td valign="top">

```text
maxmemory 2gb
maxmemory-policy allkeys-lru

-> the key nobody has read since Tuesday
   makes room
```

</td></tr>
</table>

**What it is:** The rule for which entries leave when the cache is full.

**When to use it:** Set it on purpose, and set a memory limit too.

**Typical value:**

- **Sourced:** Redis doesn't evict with `noeviction` and returns errors for writes. `allkeys-lru` removes the least recently used keys ([Redis, Key eviction](https://redis.io/docs/latest/develop/reference/eviction/)).
- **Rule of thumb:** LRU as a start, and LFU if a few entries stay popular for a long time.

**Prompt phrase:**

```text
Limit the cache to 2 GB with allkeys-lfu. Alert when evictions rise and the hit rate falls.
```

**Neighboring words:** *LRU* (least recently used goes first), *LFU* (least often used goes first), *working set* (what's really needed)

<sub>[Example source](examples/caching.pairs)</sub>

## Content-addressed file

<table>
<tr><th width="50%">✕ Bad: After the update, people see the old style</th><th width="50%">✓ Good: New content, new name, cached forever</th></tr>
<tr><td valign="top">

```html
<link rel="stylesheet" href="/style.css">
<script src="/app.js?new=2"></script>
```

</td><td valign="top">

```html
<link rel="stylesheet" href="/style.b81f02.css">
<script src="/app.9f3c1e.js"></script>
```

</td></tr>
</table>

**What it is:** A file name that contains a hash of its content.

**When to use it:** Use it for scripts, styles, fonts, and images that your build creates.

**Typical value:**

- **Rule of thumb:** 8 to 20 characters of the hash. Never change a file under the same name.

**Prompt phrase:**

```text
Put a content hash into every static file name, cache them for a year as immutable, and keep the files of the last 3 versions.
```

**Neighboring words:** *cache busting* (forcing a new version), *immutable* (never changes), *fingerprint* (another word for the hash)

<sub>[Example source](examples/caching.pairs)</sub>
<!-- pairs:end -->
