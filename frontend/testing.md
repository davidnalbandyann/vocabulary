<!-- status: done -->
# Testing

<!-- pairs:start -->
## Query by role

<table>
<tr><th width="50%">✕ Bad: Finds a class name nobody sees</th><th width="50%">✓ Good: Finds the button as a person would</th></tr>
<tr><td valign="top">

```ts
await page
  .locator(".btn-primary.css-x81f:nth-child(2)")
  .click();
```

</td><td valign="top">

```ts
await page
  .getByRole("button", { name: "Book now" })
  .click();
```

</td></tr>
</table>

**Look at:** how the button is found.

**What it is:** Finding elements in a test by what they are and what they're called.

**When to use it:** Use it as the first choice. Use test IDs only when there's nothing visible to search for.

**Typical value:**

- **Sourced:** Testing Library puts getByRole at the top of its list of queries ([Testing Library, About Queries](https://testing-library.com/docs/queries/about)).

**Prompt phrase:**

```text
Use getByRole with the accessible name in all tests. Replace CSS selectors and test IDs.
```

**Neighboring words:** *accessible name* (what a screen reader says), *test ID* (a hidden label for tests), *brittle test* (breaks without a real bug)

<sub>[Example source](examples/testing.pairs)</sub>

## Test behavior, not implementation

<table>
<tr><th width="50%">✕ Bad: Checks the inner state</th><th width="50%">✓ Good: Checks what the person sees</th></tr>
<tr><td valign="top">

```tsx
const { result } = renderHook(() => useCart());
act(() => result.current.add(tea));

expect(result.current.items).toHaveLength(1);
expect(result.current.isDirty).toBe(true);
```

</td><td valign="top">

```tsx
render(<Shop />);
await user.click(
  screen.getByRole("button", { name: "Add tea" })
);

expect(
  screen.getByText("1 item in your basket")
).toBeVisible();
```

</td></tr>
</table>

**Look at:** the expect line.

**What it is:** Testing what a component does for people, not how it's built inside.

**When to use it:** Always. A good test survives a rewrite that changes nothing for people.

**Typical value:**

- **Sourced:** Testing Library's guiding principle: tests should resemble the way software is used ([Testing Library, Guiding Principles](https://testing-library.com/docs/guiding-principles)).

**Prompt phrase:**

```text
Rewrite the tests to check visible results. They must still pass if I replace useState with
a reducer.
```

**Neighboring words:** *implementation detail* (how it works inside), *refactoring* (changing the inside only), *black-box test* (knows only inputs and results)

<sub>[Example source](examples/testing.pairs)</sub>

## Flaky test

<table>
<tr><th width="50%">✕ Bad: Waits 2 seconds and hopes</th><th width="50%">✓ Good: Waits exactly until it's there</th></tr>
<tr><td valign="top">

```ts
await page.getByText("Send").click();
await page.waitForTimeout(2000);
const text =
  await page.locator(".toast").textContent();
expect(text).toBe("Sent");
```

</td><td valign="top">

```ts
await page
  .getByRole("button", { name: "Send" })
  .click();

await expect(
  page.getByRole("status")
).toHaveText("Sent");
```

</td></tr>
</table>

**Look at:** the waiting line.

**What it is:** A test that sometimes passes and sometimes fails without any change.

**When to use it:** Repair or remove it on the same day. People stop believing in tests that lie.

**Typical value:**

- **Sourced:** Playwright's assertions retry by themselves until they pass or time out ([Playwright, Assertions](https://playwright.dev/docs/test-assertions)).

**Prompt phrase:**

```text
Remove all fixed waits. Use assertions that retry, and wait for a visible result.
```

**Neighboring words:** *auto-waiting* (the tool waits for you), *race condition* (timing decides), *quarantine* (setting a flaky test aside)

<sub>[Example source](examples/testing.pairs)</sub>

## Network mocking

<table>
<tr><th width="50%">✕ Bad: Replaces your own fetch function</th><th width="50%">✓ Good: Answers at the network's edge</th></tr>
<tr><td valign="top">

```ts
vi.mock("./api", () => ({
  getTrips: () => [{ id: 1, name: "Oslo" }],
}));

// A typo in the real URL goes unnoticed
```

</td><td valign="top">

```ts
server.use(
  http.get("/api/trips", () =>
    HttpResponse.json([
      { id: 1, name: "Oslo" },
    ])
  )
);

// URL, headers, and parsing are tested too
```

</td></tr>
</table>

**Look at:** what is replaced: your code or only the server.

**What it is:** Giving prepared answers to network requests, while all of your own code runs for real.

**When to use it:** Use it for errors, slow answers, and empty lists that are hard to get from a real server.

**Typical value:**

- **Rule of thumb:** keep the prepared answers in line with the real API by using its schema or types.

**Prompt phrase:**

```text
Mock at the network level with request handlers. Add cases for 500, an empty list, and a
3-second delay.
```

**Neighboring words:** *mock* (a replacement that checks calls), *stub* (a replacement with fixed answers), *fixture* (prepared data)

<sub>[Example source](examples/testing.pairs)</sub>

## Visual regression test

![The ticket of a small theater after a style change. Bad: All tests green. Nobody looked.. Good: The comparison marks each changed spot.](images/testing/visual-regression.png)

**Look at:** the pink areas.

**What it is:** Comparing screenshots before and after a change, pixel by pixel.

**When to use it:** Use it for shared components and for changes to global styles.

**Typical value:**

- **Rule of thumb:** fix the font, time, and data, switch off animations, and allow only a tiny difference.

**Prompt phrase:**

```text
Add screenshot tests for every Button and Card state in both themes, with animations off and
fixed data.
```

**Neighboring words:** *baseline* (the approved picture), *pixel diff* (the marked differences), *masking* (covering parts that always change)

<sub>[Example source](examples/testing.pairs)</sub>

## Snapshot overuse

<table>
<tr><th width="50%">✕ Bad: 400 lines that everyone just updates</th><th width="50%">✓ Good: Two facts that matter</th></tr>
<tr><td valign="top">

```tsx
const { container } = render(<Invoice {...data} />);

expect(container).toMatchSnapshot();
// 400 lines of HTML in another file
```

</td><td valign="top">

```tsx
render(<Invoice {...data} />);

expect(
  screen.getByText("Total: €118.00")
).toBeVisible();
expect(
  screen.getByRole("link", { name: "Pay" })
).toHaveAttribute("href", "/pay/2041");
```

</td></tr>
</table>

**Look at:** how much you have to read when it fails.

**What it is:** Saving a component's whole output and failing at every change, whether it matters or not.

**When to use it:** Keep snapshots for small, stable text, such as error messages. Check facts for everything else.

**Typical value:**

- **Rule of thumb:** if a snapshot is longer than about 20 lines, nobody reads it.

**Prompt phrase:**

```text
Replace the large snapshots with assertions on the two or three things that would hurt
people if they broke.
```

**Neighboring words:** *inline snapshot* (stands in the test itself), *assertion* (one checked fact), *false positive* (an alarm without a fire)

<sub>[Example source](examples/testing.pairs)</sub>

## End-to-end critical path

<table>
<tr><th width="50%">✕ Bad: 300 browser tests: 50 minutes, often red</th><th width="50%">✓ Good: A few whole journeys, many small tests</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  E[End-to-end: 300] --> C[Component: 20]
  C --> U[Unit: 15]
  style E fill:#f8d0cc,stroke:#b42318,color:#111
```

</td><td valign="top">

```mermaid
flowchart TD
  E[End-to-end: 9 journeys] --> C[Component: 180]
  C --> U[Unit: 400]
  style E fill:#cdeed8,stroke:#1a7f4b,color:#111
```

</td></tr>
</table>

**Look at:** the number of tests at each level.

**What it is:** Testing the few journeys that the business lives on, in a real browser from start to finish.

**When to use it:** Use it for signing up, signing in, buying, and canceling.

**Typical value:**

- **Rule of thumb:** 5 to 15 journeys that finish in under 10 minutes.

**Prompt phrase:**

```text
Write end-to-end tests only for sign-up, checkout, and cancel. Cover all other cases with
component tests.
```

**Neighboring words:** *test pyramid* (many small, few large), *smoke test* (does it start at all?), *happy path* (everything goes well)

<sub>[Example source](examples/testing.pairs)</sub>

## Automated accessibility check

<table>
<tr><th width="50%">✕ Bad: "We'll check accessibility before launch"</th><th width="50%">✓ Good: Every test run finds missing names</th></tr>
<tr><td valign="top">

```ts
test("checkout", async ({ page }) => {
  await page.goto("/checkout");
  await expect(page).toHaveTitle(/Checkout/);
});
```

</td><td valign="top">

```ts
test("checkout", async ({ page }) => {
  await page.goto("/checkout");
  const scan = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa"])
    .analyze();
  expect(scan.violations).toEqual([]);
});
```

</td></tr>
</table>

**Look at:** the last two lines.

**What it is:** Letting a tool look for accessibility errors that a machine can recognize.

**When to use it:** Run it on every page and every open dialog. Then still test with a keyboard and a screen reader.

**Typical value:**

- **Sourced:** Playwright's docs remind you that automated tests find only some common problems ([Playwright, Accessibility testing](https://playwright.dev/docs/accessibility-testing)).

**Prompt phrase:**

```text
Add an axe scan to each page test, including open menus and error states, and fail on any
violation.
```

**Neighboring words:** *axe-core* (the usual engine), *violation* (a broken rule), *manual audit* (people testing by hand)

<sub>[Example source](examples/testing.pairs)</sub>

## Test isolation

<table>
<tr><th width="50%">✕ Bad: Test 2 needs what test 1 left behind</th><th width="50%">✓ Good: Each test brings its own world</th></tr>
<tr><td valign="top">

```ts
let user;

test("signs up", async () => {
  user = await signUp("ada@example.com");
});

test("renames", async () => {
  await rename(user, "Ada L.");
});
```

</td><td valign="top">

```ts
test("renames", async ({ api, page }) => {
  const user = await api.createUser();
  await page.goto(`/users/${user.id}/edit`);

  await page.getByLabel("Name").fill("Ada L.");
  await page
    .getByRole("button", { name: "Save" })
    .click();

  await expect(page.getByText("Ada L."))
    .toBeVisible();
});
```

</td></tr>
</table>

**Look at:** where the user in the second test comes from.

**What it is:** Each test can run alone, in any order, and at the same time as the others.

**When to use it:** Always. It makes tests faster and failures easier to find.

**Typical value:**

- **Sourced:** Playwright gives every test a fresh browser context ([Playwright, Isolation](https://playwright.dev/docs/browser-contexts)).

**Prompt phrase:**

```text
Make each test create its own data through the API, and remove all order dependencies. Run
them in random order.
```

**Neighboring words:** *fixture* (a prepared starting point), *parallel run* (many at once), *teardown* (cleaning up)

<sub>[Example source](examples/testing.pairs)</sub>

## Fake timers

<table>
<tr><th width="50%">✕ Bad: The test really sleeps 30 seconds</th><th width="50%">✓ Good: 30 seconds pass in a millisecond</th></tr>
<tr><td valign="top">

```tsx
test("logs out when idle", async () => {
  render(<App />);
  await new Promise((r) =>
    setTimeout(r, 30_000)
  );
  expect(screen.getByText("Signed out"))
    .toBeVisible();
});
```

</td><td valign="top">

```tsx
test("logs out when idle", async () => {
  vi.useFakeTimers();
  render(<App />);

  act(() => vi.advanceTimersByTime(30_000));

  expect(screen.getByText("Signed out"))
    .toBeVisible();
  vi.useRealTimers();
});
```

</td></tr>
</table>

**Look at:** how the time passes.

**What it is:** Replacing the clock in a test, so you decide when time moves.

**When to use it:** Use it for countdowns, automatic logout, debouncing, and dates.

**Typical value:**

- **Rule of thumb:** always set a fixed date as well, or tests will fail on 29 February.

**Prompt phrase:**

```text
Use fake timers for the logout test, set the date to a fixed day, and restore the real clock
after each test.
```

**Neighboring words:** *system time* (the computer's clock), *deterministic* (same result each time), *debounce* (waiting for a pause)

<sub>[Example source](examples/testing.pairs)</sub>
<!-- pairs:end -->
