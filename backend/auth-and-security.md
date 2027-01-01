<!-- status: done -->
# Auth and security

<!-- pairs:start -->
## Parameterized query

<table>
<tr><th width="50%">✕ Bad: The input becomes part of the command</th><th width="50%">✓ Good: The input stays just a value</th></tr>
<tr><td valign="top">

```ts
const name = "x' OR '1'='1";

db.query(
  `SELECT * FROM member WHERE name = '${name}'`);
// returns everyone
```

</td><td valign="top">

```ts
const name = "x' OR '1'='1";

db.query(
  "SELECT * FROM member WHERE name = $1", [name]);
// returns nobody
```

</td></tr>
</table>

**What it is:** Sending the SQL text and the values separately to the database.

**When to use it:** Always. Table and column names can't be parameters, so choose them from a fixed list.

**Typical value:**

- **Sourced:** OWASP names prepared statements with parameterized queries as the first defense ([OWASP Cheat Sheets, SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Use parameterized queries everywhere. Sort columns come from an allowlist. Add a lint rule
that forbids string building in SQL.
```

**Neighboring words:** *SQL injection* (input that becomes a command), *prepared statement* (the fixed command), *allowlist* (only what's listed is allowed)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Broken object-level authorization

<table>
<tr><th width="50%">✕ Bad: Change the number, read someone else's letter</th><th width="50%">✓ Good: Checks whose letter it is</th></tr>
<tr><td valign="top">

```ts
app.get("/letters/:id", login, async (req, res) => {
  res.json(await db.one(
    "SELECT * FROM letter WHERE id = $1",
    [req.params.id]));
});
```

</td><td valign="top">

```ts
app.get("/letters/:id", login, async (req, res) => {
  const letter = await db.maybe(
    `SELECT * FROM letter
     WHERE id = $1 AND owner_id = $2`,
    [req.params.id, req.user.id]);
  if (!letter) return res.sendStatus(404);
  res.json(letter);
});
```

</td></tr>
</table>

**What it is:** A missing check whether this user may see this particular record.

**When to use it:** Check it at every endpoint with an ID in the address.

**Typical value:**

- **Sourced:** it's number 1 on OWASP's list of API risks ([OWASP API1:2023](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)).
- **Rule of thumb:** put the owner into the query itself. Answer 404, so nobody learns that the record exists.

**Prompt phrase:**

```text
For each endpoint with an ID, check ownership in the query. Write a test in which user A
asks for a record of user B and gets 404.
```

**Neighboring words:** *IDOR* (the older name), *authentication* (who you are), *authorization* (what you may do)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Password hashing

<table>
<tr><th width="50%">✕ Bad: SHA-256: billions of guesses per second</th><th width="50%">✓ Good: Argon2id: slow on purpose, salted</th></tr>
<tr><td valign="top">

```ts
const hash = createHash("sha256")
  .update(password).digest("hex");
```

</td><td valign="top">

```ts
const hash = await argon2.hash(password, {
  type: argon2.argon2id,
  memoryCost: 19456,   // KiB = 19 MiB
  timeCost: 2,
  parallelism: 1,
});
```

</td></tr>
</table>

**What it is:** Storing passwords as the result of a deliberately slow, one-way calculation.

**When to use it:** Use it for all passwords, unless a login service does it for you.

**Typical value:**

- **Sourced:** OWASP recommends Argon2id with at least 19 MiB of memory, 2 iterations, and 1 degree of parallelism ([OWASP Cheat Sheets, Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Hash passwords with Argon2id, 19 MiB, 2 iterations, parallelism 1. Rehash at login if the
settings have changed.
```

**Neighboring words:** *salt* (a random extra per password), *pepper* (a secret stored elsewhere), *work factor* (how slow it is)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Secure session cookie

<table>
<tr><th width="50%">✕ Bad: Scripts can read the login</th><th width="50%">✓ Good: Only the browser can touch it</th></tr>
<tr><td valign="top">

```http
Set-Cookie: session=8f3a
```

</td><td valign="top">

```http
Set-Cookie: __Host-session=8f3a; Path=/;
  Max-Age=43200; HttpOnly; Secure; SameSite=Lax
```

</td></tr>
</table>

**What it is:** A login cookie with settings that protect it from scripts and foreign sites.

**When to use it:** Use it for web logins. Don't keep login tokens in localStorage.

**Typical value:**

- **Sourced:** `HttpOnly` blocks access from JavaScript, `Secure` demands HTTPS, and `SameSite` limits sending from other sites. The `__Host-` prefix demands Secure, Path=/, and no Domain ([MDN, Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)).

**Prompt phrase:**

```text
Set the session cookie with the __Host- prefix, HttpOnly, Secure, SameSite=Lax, and 12
hours. Create a new session ID after login.
```

**Neighboring words:** *XSS* (foreign scripts in your page), *session fixation* (an attacker sets the ID), *cookie prefix* (enforces rules by name)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Cross-site request forgery

<table>
<tr><th width="50%">✕ Bad: A foreign site changes your email address</th><th width="50%">✓ Good: Only your own pages may send it</th></tr>
<tr><td valign="top">

```ts
app.post("/email", login, async (req, res) => {
  await setEmail(req.user.id, req.body.email);
  res.sendStatus(204);
});
```

</td><td valign="top">

```ts
app.use((req, res, next) => {
  if (["GET", "HEAD"].includes(req.method))
    return next();
  const site = req.headers["sec-fetch-site"];
  const ok = site ? site === "same-origin"
    : req.headers.origin === "https://my.example";
  return ok ? next() : res.sendStatus(403);
});
```

</td></tr>
</table>

**What it is:** A foreign site makes your browser send a request with your login.

**When to use it:** Protect every request that changes something, if you use cookies for the login.

**Typical value:**

- **Sourced:** OWASP recommends tokens or checking Fetch Metadata headers, plus SameSite cookies as an extra layer ([OWASP Cheat Sheets, CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Block CSRF: reject unsafe methods if Sec-Fetch-Site is cross-site, fall back to checking
Origin, set SameSite=Lax, and never change anything on GET.
```

**Neighboring words:** *CSRF token* (a secret in the form), *Origin header* (where a request comes from), *Fetch Metadata* (the browser says how a request started)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Server-side request forgery

<table>
<tr><th width="50%">✕ Bad: The server fetches any address you give it</th><th width="50%">✓ Good: Only known hosts, and no redirects</th></tr>
<tr><td valign="top">

```ts
app.post("/import", async (req, res) => {
  const r = await fetch(req.body.url);
  res.send(await r.text());
});
// url: http://169.254.169.254/latest/...
```

</td><td valign="top">

```ts
const HOSTS = new Set(["photos.example.com"]);

app.post("/import", async (req, res) => {
  const url = new URL(req.body.url);
  if (url.protocol !== "https:"
    || !HOSTS.has(url.hostname))
    return res.sendStatus(422);
  const r = await fetch(url, {
    redirect: "error",
    signal: AbortSignal.timeout(5000) });
  res.type("text/plain").send(await r.text());
});
```

</td></tr>
</table>

**What it is:** Tricking a server into calling addresses that only it can reach.

**When to use it:** Check it wherever people can enter a URL: previews, imports, webhooks.

**Typical value:**

- **Sourced:** OWASP recommends an allowlist if the targets are known, and switching off redirects ([OWASP Cheat Sheets, SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Protect the image import against SSRF: HTTPS only, allowlisted hosts, no redirects, private
IP ranges blocked at the network, 5 s limit, 10 MB limit.
```

**Neighboring words:** *metadata endpoint* (the cloud address with secrets), *egress proxy* (a guard for outgoing traffic), *DNS rebinding* (a name that changes its address)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Least privilege

<table>
<tr><th width="50%">✕ Bad: The report tool could delete everything</th><th width="50%">✓ Good: It can read two tables, nothing else</th></tr>
<tr><td valign="top">

```sql
GRANT ALL PRIVILEGES
  ON ALL TABLES IN SCHEMA public
  TO report;
```

</td><td valign="top">

```sql
GRANT SELECT ON orders, product TO report;

ALTER ROLE report
  SET statement_timeout = '30s';
```

</td></tr>
</table>

**What it is:** Giving each person and program only the rights it really needs.

**When to use it:** Use it for database users, API keys, cloud roles, and people.

**Typical value:**

- **Rule of thumb:** start with nothing and add. Review the list every 3 months.

**Prompt phrase:**

```text
Create one role per service with only the tables and commands it needs. List every right
you've given, with the reason.
```

**Neighboring words:** *role* (a named set of rights), *blast radius* (how much can break), *scope* (what a key may do)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Secret rotation

<table>
<tr><th width="50%">✕ Bad: The key has been in the code since 2021</th><th width="50%">✓ Good: Two keys are valid, so changing one is easy</th></tr>
<tr><td valign="top">

```ts
const KEY = "hunter2-prod";

const ok = verify(body, signature, KEY);
```

</td><td valign="top">

```ts
const keys = [
  process.env.HOOK_KEY_CURRENT,
  process.env.HOOK_KEY_PREVIOUS,
].filter((k): k is string => Boolean(k));

const ok = keys.some(
  k => verify(body, signature, k));
```

</td></tr>
</table>

**What it is:** Replacing passwords and keys regularly and without downtime.

**When to use it:** Use it for all secrets, and at once if one has leaked.

**Typical value:**

- **Sourced:** OWASP recommends storing secrets centrally, rotating them, and giving them short lifetimes ([OWASP Cheat Sheets, Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)).
- **Rule of thumb:** every 90 days or automatically. Practice the emergency: a key must be replaced within one hour.

**Prompt phrase:**

```text
Load secrets from the secret manager at start. Accept the current and the previous key,
rotate every 90 days, and scan the repository for secrets in CI.
```

**Neighboring words:** *overlap period* (old and new both work), *revocation* (making it invalid), *secret scanning* (finding keys in code)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Short-lived access token

<table>
<tr><th width="50%">✕ Bad: Valid for a year, for everything</th><th width="50%">✓ Good: Valid for 10 minutes, for one job</th></tr>
<tr><td valign="top">

```json
{
  "sub": "user-42",
  "admin": true,
  "exp": 1830297600
}
```

</td><td valign="top">

```json
{
  "iss": "https://login.example.com",
  "aud": "https://tides.example.com",
  "sub": "user-42",
  "scope": "tides:read",
  "iat": 1798761600,
  "exp": 1798762200
}
```

</td></tr>
</table>

**What it is:** A key that expires after minutes, together with a longer one that can fetch a new one.

**When to use it:** Use it between apps and APIs.

**Typical value:**

- **Sourced:** `exp`, `aud`, `iss`, and `sub` are registered JWT claims ([IETF, RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html)), and refresh tokens for public clients must be rotated or bound to the sender ([IETF, RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html)).
- **Rule of thumb:** 5 to 15 minutes for access, days to weeks for the refresh token.

**Prompt phrase:**

```text
Issue access tokens for 10 minutes with iss, aud, sub, and a narrow scope. Rotate refresh
tokens, and revoke the whole family if one is used twice.
```

**Neighboring words:** *refresh token* (fetches new ones), *audience* (who it's meant for), *token family* (all tokens from one login)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Input validation at the boundary

<table>
<tr><th width="50%">✕ Bad: Trusts everything that comes in</th><th width="50%">✓ Good: Only known fields with known shapes</th></tr>
<tr><td valign="top">

```ts
app.patch("/me", login, async (req, res) => {
  await db.update("member", req.user.id, req.body);
  res.sendStatus(204);
});
// body: {"role": "admin"}
```

</td><td valign="top">

```ts
const Me = z.strictObject({
  name: z.string().trim().min(1).max(80),
  birthYear: z.number().int().min(1900).optional(),
});

app.patch("/me", login, async (req, res) => {
  const me = Me.safeParse(req.body);
  if (!me.success) return res.sendStatus(422);
  await db.update("member", req.user.id, me.data);
  res.sendStatus(204);
});
```

</td></tr>
</table>

**What it is:** Checking all outside data once, at the entrance, and turning it into a known type.

**When to use it:** Use it for requests, webhooks, files, and answers from other services.

**Typical value:**

- **Sourced:** OWASP recommends allowlist validation, checking both form and meaning ([OWASP Cheat Sheets, Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Define a strict schema for each endpoint: unknown fields are rejected, text has a maximum
length, and numbers have a range. Types come from the schema.
```

**Neighboring words:** *mass assignment* (foreign fields slip into the database), *schema* (the description of the form), *parse, don't validate* (turn it into a safe type)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## User enumeration

<table>
<tr><th width="50%">✕ Bad: Tells strangers who has an account</th><th width="50%">✓ Good: The same answer for everybody</th></tr>
<tr><td valign="top">

```http
POST /forgot  {"email": "ana@example.com"}
200 {"message": "Link sent"}

POST /forgot  {"email": "ben@example.com"}
404 {"message": "No account with this email"}
```

</td><td valign="top">

```http
POST /forgot  {"email": "ana@example.com"}
202 {"message": "If there's an account,
                 a link is on its way"}

POST /forgot  {"email": "ben@example.com"}
202 {"message": "If there's an account,
                 a link is on its way"}
```

</td></tr>
</table>

**What it is:** Different answers that reveal whether an account exists.

**When to use it:** Check it at login, registration, and "forgot password".

**Typical value:**

- **Sourced:** OWASP asks for the same generic message and a similar response time in all cases ([OWASP Cheat Sheets, Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)).

**Prompt phrase:**

```text
Return the same text, status, and timing whether or not the account exists. Hash a dummy
password for unknown users.
```

**Neighboring words:** *timing attack* (learning from how long it takes), *credential stuffing* (trying stolen passwords), *generic message* (says nothing extra)

<sub>[Example source](examples/auth-and-security.pairs)</sub>

## Threat model

<table>
<tr><th width="50%">✕ Bad: "Security: yes, HTTPS"</th><th width="50%">✓ Good: Who could do what, and what stops them?</th></tr>
<tr><td valign="top">

**Security**

We use HTTPS and strong passwords.

</td><td valign="top">

**Feature:** share a folder by link

| What could happen | Defense |
| --- | --- |
| Link is guessed | 128 random bits |
| Link gets forwarded | expires after 7 days, can be revoked |
| Someone uploads malware | read-only links |
| We can't say who opened it | access log, 90 days |

**Accepted:** anyone with a valid link can read.

</td></tr>
</table>

**What it is:** A short list of what could go wrong on purpose, and what you do against it.

**When to use it:** Write it before building anything with money, files, permissions, or personal data.

**Typical value:**

- **Sourced:** OWASP's process asks what you're building, what can go wrong, what you'll do about it, and whether you did a good job ([OWASP Cheat Sheets, Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)).
- **Rule of thumb:** one hour and one page per feature.

**Prompt phrase:**

```text
Write a one-page threat model for file sharing: assets, entry points, five threats with
STRIDE, the defense for each, and what we knowingly accept.
```

**Neighboring words:** *STRIDE* (six kinds of threats), *trust boundary* (where foreign data comes in), *attack surface* (everything that can be reached)

<sub>[Example source](examples/auth-and-security.pairs)</sub>
<!-- pairs:end -->
