<!-- status: done -->
# Testing and deployment

<!-- pairs:start -->
## Canary release

<table>
<tr><th width="50%">✕ Bad: Everyone gets the new version at once</th><th width="50%">✓ Good: 1%, look, 10%, look, then everyone</th></tr>
<tr><td valign="top">

```yaml
deploy:
  strategy: all-at-once
  then: watch the phone
```

</td><td valign="top">

```yaml
deploy:
  steps: [1%, 10%, 50%, 100%]
  wait: 15m
  compare_with_old:
    errors: not more than +0.1%
    p95: not more than +10%
  if_worse: roll back automatically
```

</td></tr>
</table>

**What it is:** Giving a new version to a few users first and comparing it with the old one.

**When to use it:** Use it for every service with enough traffic to compare.

**Typical value:**

- **Sourced:** Google describes a canary as a partial and time-limited deployment with an evaluation ([Google SRE, Canarying Releases](https://sre.google/workbook/canarying-releases/)).
- **Rule of thumb:** 1%, 10%, 50%, and 100%, with 10 to 30 minutes each.

**Prompt phrase:**

```text
Roll out at 1, 10, 50, and 100% with 15 minutes each. Compare errors and p95 with the old version, and roll back automatically if they're worse.
```

**Neighboring words:** *blue-green* (two complete environments), *progressive delivery* (the general idea), *bake time* (the waiting time)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Expand and contract

<table>
<tr><th width="50%">✕ Bad: Renames the column: old servers crash</th><th width="50%">✓ Good: Add, copy, switch, and only then remove</th></tr>
<tr><td valign="top">

**Monday, 14:00**

`ALTER TABLE member RENAME name TO full_name;`

Then deploy the new code.

*(4 minutes of errors)*

</td><td valign="top">

1. Add the new column `full_name`
2. Code writes both, reads the old one
3. Copy the old rows in batches of 1,000
4. Code reads the new one
5. Code writes only the new one
6. A week later: remove `name`

</td></tr>
</table>

**What it is:** Changing a database or an API in several small steps, each of which works with the old and the new code.

**When to use it:** Use it for every rename, split, and type change without downtime.

**Typical value:**

- **Rule of thumb:** each step is its own deployment, and you can go back after each.

**Prompt phrase:**

```text
Plan this rename as expand and contract: every step as its own deployment, with the SQL, the code change, and the way back.
```

**Neighboring words:** *parallel change* (another name), *backfill* (filling old rows), *dual write* (writing both for a while)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Feature flag

<table>
<tr><th width="50%">✕ Bad: Deploying and launching are the same moment</th><th width="50%">✓ Good: The code is there, the switch decides</th></tr>
<tr><td valign="top">

```ts
export async function search(q: string) {
  return newSearch(q);
}
```

</td><td valign="top">

```ts
// owner: search team, remove by 2026-07-01
export async function search(q: string, u: User) {
  return flags.isOn("new-search", u.id)
    ? newSearch(q)
    : oldSearch(q);
}
```

</td></tr>
</table>

**What it is:** A switch that turns a feature on or off without a new deployment.

**When to use it:** Use it for risky changes, gradual launches, and emergencies.

**Typical value:**

- **Rule of thumb:** every flag has an owner and an end date. Remove it 2 to 4 weeks after the full launch.

**Prompt phrase:**

```text
Put the new search behind a flag, off by default, with stable assignment per user, an owner, an expiry date, and a test for both states.
```

**Neighboring words:** *kill switch* (turns it off in an emergency), *dark launch* (runs without being visible), *flag debt* (old flags nobody removes)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Test double

<table>
<tr><th width="50%">✕ Bad: Tests only its own fakes</th><th width="50%">✓ Good: Fakes only what's outside</th></tr>
<tr><td valign="top">

```ts
test("order", async () => {
  const db = { save: vi.fn() };
  await placeOrder(db, { sku: "rope" });
  expect(db.save).toHaveBeenCalledOnce();
});
```

</td><td valign="top">

```ts
test("an order lowers the stock", async () => {
  const db = await startRealDatabase();
  const mail = new FakeMailbox();
  await db.addStock("rope", 5);

  await placeOrder(db, mail,
    { sku: "rope", qty: 2 });

  expect(await db.stock("rope")).toBe(3);
  expect(mail.sent[0].subject)
    .toMatch(/thank you/i);
});
```

</td></tr>
</table>

**What it is:** A substitute for a real part in a test.

**When to use it:** Use it for email, payments, time, and chance. Use the real thing for your own code and, if possible, for the database.

**Typical value:**

- **Rule of thumb:** if a test breaks although the behavior is the same, there are too many fakes.

**Prompt phrase:**

```text
Replace only the email sender and the clock. Use the real database in a container. Assert the result, not the calls.
```

**Neighboring words:** *stub* (gives fixed answers), *mock* (checks the calls), *fake* (a simple working version)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Contract test

<table>
<tr><th width="50%">✕ Bad: Both sides are green, together they fail</th><th width="50%">✓ Good: The provider proves that it keeps the promise</th></tr>
<tr><td valign="top">

```ts
// web team
const stock = async () => ({ amount: 3 });

// stock team renamed it: { quantity: 3 }
// all tests green
```

</td><td valign="top">

```ts
// written by the web team,
// run by the stock team in every build
test("web needs amount as a number", async () => {
  const r = await stockApi.get("/stock/rope");
  expect(r.status).toBe(200);
  expect(r.body).toMatchObject({
    amount: expect.any(Number),
  });
});
```

</td></tr>
</table>

**What it is:** A test that checks whether a service still returns what its users rely on.

**When to use it:** Use it between teams that deploy separately.

**Typical value:**

- **Sourced:** in consumer-driven contract testing, the consumer's tests write the contract and the provider verifies it ([Pact, Introduction](https://docs.pact.io/)).

**Prompt phrase:**

```text
Add consumer-driven contract tests between web and stock. The provider's CI must fail if it removes a field that a consumer uses.
```

**Neighboring words:** *consumer* (the one who asks), *provider* (the one who answers), *integration test* (really runs both)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Property-based test

<table>
<tr><th width="50%">✕ Bad: Three examples that came to mind</th><th width="50%">✓ Good: A rule, tried with 1,000 random inputs</th></tr>
<tr><td valign="top">

```ts
test("split", () => {
  expect(split(900, 3)).toEqual([300, 300, 300]);
  expect(split(100, 2)).toEqual([50, 50]);
});
```

</td><td valign="top">

```ts
test("no cent gets lost", () => {
  fc.assert(fc.property(
    fc.nat(1_000_000),
    fc.integer({ min: 1, max: 50 }),
    (cents, people) => {
      const parts = split(cents, people);
      const sum = parts.reduce((a, b) => a + b, 0);
      expect(sum).toBe(cents);
    }));
});
```

</td></tr>
</table>

**What it is:** A test that describes a rule and lets the computer search for inputs that break it.

**When to use it:** Use it for conversions, sorting, money, dates, and parsers.

**Typical value:**

- **Sourced:** fast-check generates the inputs and shrinks failing ones to a small example ([fast-check, Introduction](https://fast-check.dev/docs/introduction/)).
- **Rule of thumb:** good rules: there and back again gives the same, the sum stays equal, and the order doesn't matter.

**Prompt phrase:**

```text
Write property-based tests for splitting a bill: the parts always add up to the total, no two parts differ by more than 1 cent, and none is negative.
```

**Neighboring words:** *shrinking* (finding the smallest failing example), *invariant* (the rule), *fuzzing* (throwing random data at it)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Mutation test

<table>
<tr><th width="50%">✕ Bad: 100% covered, and nobody checks anything</th><th width="50%">✓ Good: Errors are planted. Do the tests notice?</th></tr>
<tr><td valign="top">

```text
Coverage: 100%

test("discount", () => { discount(100, 20) })
                         // no expect at all
```

</td><td valign="top">

```text
discount.ts

- if (age >= 65)
+ if (age >  65)      SURVIVED

-> no test for somebody who is exactly 65
```

</td></tr>
</table>

**What it is:** Making small errors in the code on purpose to see whether the tests find them.

**When to use it:** Use it for the most important code, such as prices and permissions.

**Typical value:**

- **Sourced:** Stryker calls errors that no test notices "survived" ([Stryker Mutator](https://stryker-mutator.io/docs/)).
- **Rule of thumb:** aim for about 80% found in core code, not in everything.

**Prompt phrase:**

```text
Run mutation tests on the pricing module, list the surviving mutants, and write one test for each that matters.
```

**Neighboring words:** *mutant* (code with a planted error), *survived* (not noticed), *code coverage* (only says which lines ran)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Immutable artifact

<table>
<tr><th width="50%">✕ Bad: Built three times, three different results</th><th width="50%">✓ Good: Built once, and the same file goes everywhere</th></tr>
<tr><td valign="top">

```yaml
staging:
  - npm install
  - npm run build
production:
  - npm install      # other versions by now
  - npm run build
```

</td><td valign="top">

```yaml
build:
  - npm ci
  - npm run build
  - push image  -> shop@sha256:7d1f...
staging:
  - run shop@sha256:7d1f...
production:
  - run shop@sha256:7d1f...
```

</td></tr>
</table>

**What it is:** One finished package that moves unchanged from test to production.

**When to use it:** Use it for every deployment.

**Typical value:**

- **Sourced:** the Twelve-Factor App strictly separates build, release, and run ([Build, release, run](https://12factor.net/build-release-run)).
- **Rule of thumb:** name it by its content hash, not by "latest". Settings come from outside.

**Prompt phrase:**

```text
Build the image once per commit, promote it by digest from staging to production, and inject the config at runtime. No rebuild per environment.
```

**Neighboring words:** *artifact* (the finished package), *digest* (the hash of an image), *promotion* (moving it to the next stage)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Rollback plan

<table>
<tr><th width="50%">✕ Bad: "If something breaks, we'll see"</th><th width="50%">✓ Good: When, how, who, and how long it takes</th></tr>
<tr><td valign="top">

**Launch on Thursday**

If there are problems, we'll write in the chat.

</td><td valign="top">

**Launch on Thursday, 10:00**

**Back if:** errors over 1% for 5 min, or p95 over 900 ms

**How:** `flag off new-checkout` (10 s, tested on Tuesday)

**Data:** new orders stay readable for the old version

**Who decides:** whoever is on call, without asking

</td></tr>
</table>

**What it is:** A decision made before the launch about when and how you go back.

**When to use it:** Write it for every deployment that isn't completely harmless.

**Typical value:**

- **Rule of thumb:** going back should take under 5 minutes, and you should have practiced it.

**Prompt phrase:**

```text
Write the rollback plan: the numbers that trigger it, the exact command, what happens with data written in the meantime, and who decides.
```

**Neighboring words:** *roll forward* (repairing with a new version), *trigger* (the number that decides), *point of no return* (after that there's no way back)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>

## Trunk-based development

<table>
<tr><th width="50%">✕ Bad: Seven weeks apart, then the big merge</th><th width="50%">✓ Good: Small changes meet every day</th></tr>
<tr><td valign="top">

```mermaid
gitGraph
  commit
  branch big-feature
  commit
  commit
  checkout main
  commit
  commit
  checkout big-feature
  commit
  commit
  checkout main
  commit
  merge big-feature tag: "3 days of conflicts"
```

</td><td valign="top">

```mermaid
gitGraph
  commit
  branch part-1
  commit
  checkout main
  merge part-1
  branch part-2
  commit
  checkout main
  merge part-2
  branch part-3
  commit
  checkout main
  merge part-3 tag: "flag on"
```

</td></tr>
</table>

**What it is:** Everyone merges small changes into one main branch at least daily.

**When to use it:** Use it with automatic tests and feature flags.

**Typical value:**

- **Sourced:** DORA describes it as three or fewer active branches, merging at least once a day, without code freezes ([DORA, Trunk-based development](https://dora.dev/capabilities/trunk-based-development/)).
- **Rule of thumb:** changes under about 200 lines and branches younger than a day.

**Prompt phrase:**

```text
Split this feature into changes under 200 lines. Each can go to main on its own, hidden behind a flag until the last one.
```

**Neighboring words:** *long-lived branch* (weeks apart from the main one), *merge conflict* (two changes in the same place), *small batch* (less risk per step)

<sub>[Example source](examples/testing-and-deployment.pairs)</sub>
<!-- pairs:end -->

## Defined in another folder

- **Flaky test**, a test that sometimes fails for no reason: see [Flaky test](../frontend/testing.md#flaky-test).
