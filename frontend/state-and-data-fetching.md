<!-- status: done -->
# State and data fetching

<!-- pairs:start -->
## Derived state

<table>
<tr><th width="50%">✕ Bad: A copy that can go out of step</th><th width="50%">✓ Good: Worked out fresh on every render</th></tr>
<tr><td valign="top">

```tsx
const [items, setItems] = useState([]);
const [total, setTotal] = useState(0);

useEffect(() => {
  setTotal(sum(items));
}, [items]);
```

</td><td valign="top">

```tsx
const [items, setItems] = useState([]);

const total = sum(items);
```

</td></tr>
</table>

**Look at:** how many things have to be kept in step.

**What it is:** A value that is calculated from other values instead of being stored.

**When to use it:** Use it for totals, filtered lists, counts, and "is valid".

**Typical value:**

- **Sourced:** React advises against storing state that can be computed from props or other state ([React, You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)).

**Prompt phrase:**

```text
Don't store the total. Calculate it from the items during rendering, and use useMemo only if
it's measurably slow.
```

**Neighboring words:** *single source of truth* (one place owns a fact), *memoization* (remembering a result), *redundant state* (the thing to remove)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Server state

<table>
<tr><th width="50%">✕ Bad: A hand-made copy of the database</th><th width="50%">✓ Good: A cache that knows how old it is</th></tr>
<tr><td valign="top">

```tsx
const [booking, setBooking] = useState(null);

useEffect(() => {
  fetch(`/api/bookings/${id}`)
    .then((r) => r.json())
    .then(setBooking);
}, [id]);
// No cache, no errors, no refresh
```

</td><td valign="top">

```tsx
const { data, error, isPending } = useQuery({
  queryKey: ["booking", id],
  queryFn: () => getBooking(id),
  staleTime: 60_000,
});
```

</td></tr>
</table>

**Look at:** what happens when two components need the same booking.

**What it is:** Data that belongs to the server, of which the browser only holds a copy that gets older.

**When to use it:** Keep it apart from interface state such as "menu open". Use a data library for it.

**Typical value:**

- **Rule of thumb:** if the same data is fetched in two places, you need a shared cache.

**Prompt phrase:**

```text
Move server data into a query cache keyed by resource and ID. Keep only real UI state in the
store.
```

**Neighboring words:** *client state* (belongs to the browser), *query key* (the name of a cache entry), *cache invalidation* (marking a copy as old)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Stale-while-revalidate

<table>
<tr><th width="50%">✕ Bad: Everyone waits for the fresh answer</th><th width="50%">✓ Good: Old answer now, fresh answer quietly after</th></tr>
<tr><td valign="top">

```mermaid
sequenceDiagram
  actor P as Person
  participant A as App
  participant S as Server
  P->>A: Opens the list
  A->>S: Get list
  Note over P,A: 800 ms of nothing
  S-->>A: New list
  A-->>P: Shows list
```

</td><td valign="top">

```mermaid
sequenceDiagram
  actor P as Person
  participant A as App
  participant S as Server
  P->>A: Opens the list
  A-->>P: Shows saved list at once
  A->>S: Get list
  S-->>A: New list
  A-->>P: Updates two rows
```

</td></tr>
</table>

**Look at:** when the person sees something.

**What it is:** Show the saved copy at once and fetch a new one in the background.

**When to use it:** Use it for lists, profiles, and news. Not for prices at checkout or seats that are almost gone.

**Typical value:**

- **Sourced:** HTTP has it as a Cache-Control value: stale-while-revalidate=seconds ([MDN, Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)).
- **Rule of thumb:** fresh for 30 to 60 s, then usable as an old copy for some minutes.

**Prompt phrase:**

```text
Use stale-while-revalidate: show the cached list at once, refetch in the background, and
update without moving the page.
```

**Neighboring words:** *stale* (older than its fresh time), *revalidate* (check again with the server), *background refetch* (loading nobody sees)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Optimistic update

![Liking a photo with a slow connection, 50 ms after the tap. Bad: Tap. Wait for the server. Then red.. Good: Red at once, undone if it fails.](images/state-and-data-fetching/optimistic-update.png)

**Look at:** the heart and the number.

**What it is:** Showing the result before the server has confirmed it.

**When to use it:** Use it for actions that almost always succeed: like, move, rename, tick off. Never for payments.

**Typical value:**

- **Sourced:** React offers useOptimistic for it ([React, useOptimistic](https://react.dev/reference/react/useOptimistic)).
- **Rule of thumb:** keep the old value, so you can go back and say why if the request fails.

**Prompt phrase:**

```text
Update the like optimistically, keep a snapshot, roll back on error with a toast, and
refetch afterward.
```

**Neighboring words:** *rollback* (returning to the old value), *reconcile* (taking over the server's answer), *latency* (the wait)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Request waterfall

![Three requests of a concert page. Bad: One after the other: 1,200 ms. Good: All at once: 400 ms.](images/state-and-data-fetching/request-waterfall.png)

**Look at:** where the green line stands.

**What it is:** Requests that wait for each other although they don't need to.

**When to use it:** Look for it in the network panel: bars that form a staircase.

**Typical value:**

- **Rule of thumb:** start everything that doesn't depend on something else at the same time.

**Prompt phrase:**

```text
Load event, band, and seats in parallel with Promise.all in the route loader, not inside
nested components.
```

**Neighboring words:** *parallel fetching* (all at once), *preloading* (starting early), *render-as-you-fetch* (showing parts as they arrive)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Out-of-order responses

<table>
<tr><th width="50%">✕ Bad: The slow old answer wins</th><th width="50%">✓ Good: Old requests are canceled</th></tr>
<tr><td valign="top">

```tsx
useEffect(() => {
  fetch(`/search?q=${query}`)
    .then((r) => r.json())
    .then(setResults);
}, [query]);

// "ber" answers after "berlin"
// and shows the wrong list
```

</td><td valign="top">

```tsx
useEffect(() => {
  const ctrl = new AbortController();
  fetch(`/search?q=${query}`, {
    signal: ctrl.signal,
  })
    .then((r) => r.json())
    .then(setResults)
    .catch((e) => {
      if (e.name !== "AbortError") setError(e);
    });
  return () => ctrl.abort();
}, [query]);
```

</td></tr>
</table>

**Look at:** the return line of the effect.

**What it is:** An older request answers after a newer one and overwrites the right result.

**When to use it:** Guard against it in search fields, tabs, and everything where people switch quickly.

**Typical value:**

- **Sourced:** AbortController cancels a running fetch ([MDN, AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)).

**Prompt phrase:**

```text
Cancel the previous search with an AbortController whenever the query changes, and ignore
AbortError.
```

**Neighboring words:** *race condition* (the result depends on timing), *debounce* (fewer requests), *cleanup function* (runs before the next effect)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## URL as state

<table>
<tr><th width="50%">✕ Bad: Filters vanish on reload</th><th width="50%">✓ Good: The address holds the whole view</th></tr>
<tr><td valign="top">

```ts
const [city, setCity] = useState("Oslo");
const [sort, setSort] = useState("price");

// https://rooms.example/search
```

</td><td valign="top">

```ts
const [params, setParams] = useSearchParams();
const city = params.get("city") ?? "Oslo";
const sort = params.get("sort") ?? "price";

// https://rooms.example/search
//   ?city=Bergen&sort=rating
```

</td></tr>
</table>

**Look at:** what someone sees if you send them the address.

**What it is:** Keeping filters, sorting, and the open tab in the address of the page.

**When to use it:** Use it for everything that people want to share, bookmark, or reach with the Back button.

**Typical value:**

- **Rule of thumb:** use replace while people adjust a filter, and push for a real step. Never put private data into an address.

**Prompt phrase:**

```text
Store filters, sort, and page in the query string, read them on load, and make Back undo the
last filter.
```

**Neighboring words:** *query string* (the part after the ?), *deep link* (an address that opens an exact view), *history entry* (one step for Back)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Normalized state

<table>
<tr><th width="50%">✕ Bad: The same person saved three times</th><th width="50%">✓ Good: Each person once, everything else points to them</th></tr>
<tr><td valign="top">

```ts
const state = {
  messages: [
    { text: "Hi", author: { id: 7, name: "Mia" } },
    { text: "Ok", author: { id: 7, name: "Mia" } },
  ],
};
```

</td><td valign="top">

```ts
const state = {
  users: {
    7: { id: 7, name: "Mia" },
  },
  messages: {
    1: { id: 1, text: "Hi", authorId: 7 },
    2: { id: 2, text: "Ok", authorId: 7 },
  },
  messageIds: [1, 2],
};
```

</td></tr>
</table>

**Look at:** how many places change when Mia gets a new name.

**What it is:** Storing each thing once under its ID, like in a database.

**When to use it:** Use it when the same thing shows up in many lists and can be edited.

**Typical value:**

- **Sourced:** Redux's docs recommend a table for each type of data, with items stored by ID ([Redux, Normalizing State Shape](https://redux.js.org/usage/structuring-reducers/normalizing-state-shape)).

**Prompt phrase:**

```text
Normalize messages and users into tables by ID, and keep only IDs in lists.
```

**Neighboring words:** *entity* (one thing with an ID), *denormalized* (copies on purpose), *selector* (a function that puts data together)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## State colocation

<table>
<tr><th width="50%">✕ Bad: A global store for one open menu</th><th width="50%">✓ Good: State lives where it's used</th></tr>
<tr><td valign="top">

```tsx
// store.ts
export const useStore = create((set) => ({
  isShareMenuOpen: false,
  setShareMenuOpen: (v) =>
    set({ isShareMenuOpen: v }),
}));
```

</td><td valign="top">

```tsx
function ShareMenu() {
  const [open, setOpen] = useState(false);
  return (
    <Popover open={open} onOpenChange={setOpen}>
      <ShareOptions />
    </Popover>
  );
}
```

</td></tr>
</table>

**Look at:** how many files know about the menu.

**What it is:** Keeping state as close as possible to the component that uses it.

**When to use it:** Start local. Move state up only when a second component really needs it.

**Typical value:**

- **Rule of thumb:** global state is for the few things everyone needs: the signed-in person, language, and theme.

**Prompt phrase:**

```text
Move this state into the component that uses it, and delete it from the global store.
```

**Neighboring words:** *lifting state up* (moving it to a shared parent), *global store* (reachable everywhere), *re-render scope* (how much is drawn again)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Immutable update

<table>
<tr><th width="50%">✕ Bad: Changed in place: the screen doesn't notice</th><th width="50%">✓ Good: A new array: the change is seen</th></tr>
<tr><td valign="top">

```tsx
function finish(id) {
  const t = tasks.find((t) => t.id === id);
  t.done = true;
  setTasks(tasks);
}
```

</td><td valign="top">

```tsx
function finish(id) {
  setTasks((old) =>
    old.map((t) =>
      t.id === id ? { ...t, done: true } : t
    )
  );
}
```

</td></tr>
</table>

**Look at:** whether the old array was touched.

**What it is:** Making a changed copy instead of changing the old object.

**When to use it:** Use it for everything in React state, and wherever changes are found by comparing references.

**Typical value:**

- **Sourced:** React says to treat state as read-only ([React, Updating Objects in State](https://react.dev/learn/updating-objects-in-state)).

**Prompt phrase:**

```text
Never mutate state. Use map, filter, and spread, or Immer for deep changes.
```

**Neighboring words:** *reference equality* (is it the same object?), *structural sharing* (unchanged parts are reused), *mutation* (changing in place)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>

## Cursor pagination in lists

<table>
<tr><th width="50%">✕ Bad: Page numbers: entries appear twice</th><th width="50%">✓ Good: "Give me what comes after this one"</th></tr>
<tr><td valign="top">

```tsx
const load = (page) =>
  api.get(`/feed?page=${page}&size=20`);

// Someone posts while you read page 1:
// its last entry slides to page 2
```

</td><td valign="top">

```tsx
const load = (after) =>
  api.get(`/feed?after=${after}&limit=20`);

const last = entries.at(-1);
await load(last.cursor);
```

</td></tr>
</table>

**Look at:** what is sent to get the next part.

**What it is:** Loading the next part of a list from the last item you have, instead of from a page number.

**When to use it:** Use it for feeds and chats, where new entries arrive while people read.

**Typical value:**

- **Rule of thumb:** 20 to 50 items per request, and start loading when about one screen is left.

**Prompt phrase:**

```text
Load the feed with cursor pagination: pass the last item's cursor, 20 per request, and
remove duplicates by ID.
```

**Neighboring words:** *offset pagination* (page numbers), *cursor* (a bookmark in the list), *infinite scroll* (loads while you scroll)

<sub>[Example source](examples/state-and-data-fetching.pairs)</sub>
<!-- pairs:end -->
