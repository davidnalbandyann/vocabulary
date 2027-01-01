<!-- status: done -->
# Components

<!-- pairs:start -->
## Component anatomy

![An event card with its parts. Bad: One block: nobody can name the parts. Good: Named parts, each with a clear job.](images/components/component-anatomy.png)

**Look at:** the labels and the lines to the parts.

**What it is:** The list of named parts that a component is made of.

**When to use it:** Write it down before you build, so designers and developers use the same words.

**Typical value:**

- **Rule of thumb:** 3 to 7 parts. Mark which ones are required and which are optional.

**Prompt phrase:**

```text
Describe the card's anatomy first: media, eyebrow, title, meta, action. Say which are
optional, then build it with these names.
```

**Neighboring words:** *slot* (a place where content goes), *API* (the props of a component), *variant* (a ready-made version)

<sub>[Example source](examples/components.pairs)</sub>

## Variant

![The buttons of a pottery shop. Bad: Five buttons, each one of a kind. Good: Three variants with clear jobs.](images/components/component-variant.png)

**Look at:** how many looks there are and what each one means.

**What it is:** A named, ready-made version of a component, chosen by purpose.

**When to use it:** Use variants for meaning (primary, secondary, danger) and a separate size property for size.

**Typical value:**

- **Rule of thumb:** 3 to 4 variants and 2 to 3 sizes. If you need a fifth, ask what it means first.

**Prompt phrase:**

```text
Give Button variant="primary | secondary | danger" and size="sm | md". Name variants by
purpose, never by color.
```

**Neighboring words:** *modifier* (a small change to a base), *size prop* (separate from the look), *design token* (the values behind it)

<sub>[Example source](examples/components.pairs)</sub>

## Design token

<table>
<tr><th width="50%">✕ Bad: The same blue typed by hand 60 times</th><th width="50%">✓ Good: One named decision, used everywhere</th></tr>
<tr><td valign="top">

```css
.button {
  background: #2447d8;
  border-radius: 7px;
}
.link {
  color: #2548d9; /* almost the same */
}
```

</td><td valign="top">

```css
:root {
  --blue-600: #2447d8;          /* value */
  --action-bg: var(--blue-600); /* purpose */
  --radius-control: 8px;
}
.button {
  background: var(--action-bg);
  border-radius: var(--radius-control);
}
.link { color: var(--action-bg); }
```

</td></tr>
</table>

**Look at:** the names. They say what a color is for.

**What it is:** A design decision, such as a color or a distance, saved under a name.

**When to use it:** Use tokens for color, spacing, radius, type, shadow, and duration.

**Typical value:**

- **Rule of thumb:** two layers work well: raw values (blue-600) and purpose names (action-bg). Components use only purpose names.

**Prompt phrase:**

```text
Replace hard-coded values with tokens in two layers: primitives, and semantic tokens that
point to them. Components may only use semantic ones.
```

**Neighboring words:** *primitive token* (the raw value), *semantic token* (the purpose), *theme* (another set of values for the same names)

<sub>[Example source](examples/components.pairs)</sub>

## Composition

<table>
<tr><th width="50%">✕ Bad: A new prop for every wish</th><th width="50%">✓ Good: Small parts you can arrange</th></tr>
<tr><td valign="top">

```tsx
<Card
  title="Fog signal"
  showImage
  imagePosition="left"
  showFooter
  footerButtonText="Listen"
  hideDivider
/>
```

</td><td valign="top">

```tsx
<Card>
  <Card.Media src="/fog.avif" alt="" />
  <Card.Body>
    <h3>Fog signal</h3>
  </Card.Body>
  <Card.Actions>
    <Button>Listen</Button>
  </Card.Actions>
</Card>
```

</td></tr>
</table>

**Look at:** the number of props on Card.

**What it is:** Building a component from smaller parts that you put together, instead of switching parts on with props.

**When to use it:** Use it when a component collects many showThis and hideThat props.

**Typical value:**

- **Sourced:** React's docs recommend passing JSX as children instead of passing props through many layers ([React, Passing Data Deeply with Context](https://react.dev/learn/passing-data-deeply-with-context)).
- **Rule of thumb:** more than about 3 on/off props is a sign.

**Prompt phrase:**

```text
Refactor Card from boolean props into composed parts: Card, Card.Media, Card.Body, and
Card.Actions.
```

**Neighboring words:** *children* (what stands between the tags), *slot* (a named place), *prop drilling* (passing props through many layers)

<sub>[Example source](examples/components.pairs)</sub>

## Compound component

<table>
<tr><th width="50%">✕ Bad: Everything squeezed into arrays and indexes</th><th width="50%">✓ Good: Parts share their state silently</th></tr>
<tr><td valign="top">

```tsx
<Tabs
  labels={["Score", "Lyrics"]}
  contents={[<Score />, <Lyrics />]}
  activeIndex={i}
  onChangeIndex={setI}
/>
```

</td><td valign="top">

```tsx
<Tabs defaultValue="score">
  <Tabs.List>
    <Tabs.Tab value="score">Score</Tabs.Tab>
    <Tabs.Tab value="lyrics">Lyrics</Tabs.Tab>
  </Tabs.List>
  <Tabs.Panel value="score"><Score /></Tabs.Panel>
  <Tabs.Panel value="lyrics"><Lyrics /></Tabs.Panel>
</Tabs>
```

</td></tr>
</table>

**Look at:** how the tabs and their content are written.

**What it is:** A group of components that belong together and share hidden state.

**When to use it:** Use it for tabs, menus, accordions, and selects.

**Typical value:**

- **Rule of thumb:** the parent holds the state, the parts read it from context, and a part used outside the parent throws a clear error.

**Prompt phrase:**

```text
Build Tabs as a compound component: Tabs, Tabs.List, Tabs.Tab, and Tabs.Panel, sharing the
active value through context.
```

**Neighboring words:** *context* (shared data for a subtree), *headless component* (behavior without a look), *render prop* (a function as content)

<sub>[Example source](examples/components.pairs)</sub>

## Controlled component

<table>
<tr><th width="50%">✕ Bad: Two owners: field and parent disagree</th><th width="50%">✓ Good: The parent owns the value</th></tr>
<tr><td valign="top">

```tsx
function Volume({ initial }) {
  // A copy that the parent can't change
  const [value, setValue] = useState(initial);
  return (
    <Slider
      value={value}
      onChange={setValue}
    />
  );
}
```

</td><td valign="top">

```tsx
function Volume({ value, onValueChange }) {
  return (
    <Slider
      value={value}
      onChange={onValueChange}
    />
  );
}
```

</td></tr>
</table>

**Look at:** where the value is stored.

**What it is:** A component whose value comes from its parent, which hears about every change.

**When to use it:** Use it when another part of the page needs the value at once. Use an uncontrolled one for simple forms.

**Typical value:**

- **Sourced:** an input with a value prop is controlled and needs onChange to update it ([React, <input>](https://react.dev/reference/react-dom/components/input)).

**Prompt phrase:**

```text
Make the slider controlled with value and onValueChange, and support defaultValue for
uncontrolled use.
```

**Neighboring words:** *uncontrolled component* (keeps its own value), *single source of truth* (one owner), *lifting state up* (moving it to the parent)

<sub>[Example source](examples/components.pairs)</sub>

## Headless component

<table>
<tr><th width="50%">✕ Bad: Fighting the library's styles</th><th width="50%">✓ Good: Behavior from the library, look from you</th></tr>
<tr><td valign="top">

```tsx
<FancyMenu theme="light" />

/* menu.css: fighting the library
   .fancy-menu > div > ul.fancy-list li {
     padding: 8px !important;
     color: #222 !important;
   } */
```

</td><td valign="top">

```tsx
<Menu.Root>
  <Menu.Trigger className="btn">
    Share
  </Menu.Trigger>
  <Menu.Popup className="panel">
    <Menu.Item className="row">
      Copy link
    </Menu.Item>
  </Menu.Popup>
</Menu.Root>
```

</td></tr>
</table>

**Look at:** where the styles come from.

**What it is:** A component that brings behavior, keyboard use, and accessibility, but no look at all.

**When to use it:** Use it for comboboxes, menus, dialogs, and date pickers, when the design is your own.

**Typical value:**

- **Rule of thumb:** don't build these yourself. A good combobox needs dozens of keyboard and screen reader rules.

**Prompt phrase:**

```text
Use headless primitives for the menu and style them with our tokens. Don't write our own
focus handling.
```

**Neighboring words:** *primitive* (the smallest part of such a library), *unstyled* (another word), *design system* (your look on top)

<sub>[Example source](examples/components.pairs)</sub>

## Impossible states

<table>
<tr><th width="50%">✕ Bad: Loading, failed, and done at once</th><th width="50%">✓ Good: Exactly one state at a time</th></tr>
<tr><td valign="top">

```ts
type Upload = {
  isUploading: boolean;
  isDone: boolean;
  error?: string;
  url?: string;
};
// { isDone: true, error: "No space" } ?
```

</td><td valign="top">

```ts
type Upload =
  | { status: "idle" }
  | { status: "uploading"; percent: number }
  | { status: "done"; url: string }
  | { status: "failed"; error: string };

// "done" always has a url,
// "failed" always has an error
```

</td></tr>
</table>

**Look at:** how many combinations the type allows.

**What it is:** Describing state so that senseless combinations can't be written down.

**When to use it:** Use it for requests, checkouts, players, and everything with steps.

**Typical value:**

- **Sourced:** TypeScript narrows a union by a shared property with literal types ([TypeScript, Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)).
- **Rule of thumb:** three booleans allow 8 combinations. Usually only 3 or 4 make sense.

**Prompt phrase:**

```text
Replace isLoading, isError, and data with one discriminated union on status, and handle
every case in a switch.
```

**Neighboring words:** *discriminated union* (the TypeScript name), *state machine* (states and allowed steps), *exhaustive check* (the compiler finds missing cases)

<sub>[Example source](examples/components.pairs)</sub>

## Content stress test

![A profile card with an awkward real name. Bad: Built for "Anna Lee" only. Good: Survives long names and big numbers.](images/components/stress-content.png)

**Look at:** the name and the number at the right.

**What it is:** Checking a component with the longest, shortest, and strangest content it may get.

**When to use it:** Do it for every component before calling it finished.

**Typical value:**

- **Rule of thumb:** test no content, 1 character, 3 times the normal length, a word without spaces, and numbers with 7 digits.

**Prompt phrase:**

```text
Add stories with empty, very long, and right-to-left content, an 11-letter word without a
break, and the number 1,284,503.
```

**Neighboring words:** *edge case* (rare but possible), *happy path* (everything goes well), *Storybook* (a tool that shows each state)

<sub>[Example source](examples/components.pairs)</sub>

## Polymorphic component

<table>
<tr><th width="50%">✕ Bad: A link inside a button: broken HTML</th><th width="50%">✓ Good: Button look, real link underneath</th></tr>
<tr><td valign="top">

```tsx
<Button>
  <a href="/tickets">Buy tickets</a>
</Button>

// <button><a href="...">…</a></button>
```

</td><td valign="top">

```tsx
<Button asChild>
  <a href="/tickets">Buy tickets</a>
</Button>

// <a class="btn" href="...">…</a>
```

</td></tr>
</table>

**Look at:** the HTML that comes out.

**What it is:** A component that can become another HTML element while it keeps its look.

**When to use it:** Use it when a link must look like a button, or a heading needs another level.

**Typical value:**

- **Sourced:** HTML doesn't allow interactive content, such as links, inside a button ([MDN, button](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button)).

**Prompt phrase:**

```text
Let Button take an asChild or render prop, so it can be a real <a> with button styles.
```

**Neighboring words:** *as prop* (the classic name), *asChild* (styles passed to the child), *nesting error* (elements that can't be inside each other)

<sub>[Example source](examples/components.pairs)</sub>

## Error boundary

![A beekeeper's dashboard. Bad: One broken chart, white page. Good: Only the chart says sorry.](images/components/error-boundary.png)

**Look at:** what is left of the page.

**What it is:** A component that catches errors from the parts inside it and shows something else instead.

**When to use it:** Put one around each independent part: each widget, each route, each embed.

**Typical value:**

- **Sourced:** without one, React removes the whole UI when rendering throws an error ([React, Component](https://react.dev/reference/react/Component)).

**Prompt phrase:**

```text
Wrap each dashboard widget in an error boundary with a short message and a "Try again"
button, and report the error.
```

**Neighboring words:** *fallback UI* (what people see instead), *graceful degradation* (losing a part, not everything), *retry* (trying again)

<sub>[Example source](examples/components.pairs)</sub>

## Stable key

<table>
<tr><th width="50%">✕ Bad: key={index}: notes swap owners</th><th width="50%">✓ Good: key={id}: each row keeps its state</th></tr>
<tr><td valign="top">

```tsx
{guests.map((g, index) => (
  <GuestRow key={index} guest={g} />
))}

// Delete guest 0, and the half-typed
// note of guest 0 moves to guest 1
```

</td><td valign="top">

```tsx
{guests.map((g) => (
  <GuestRow key={g.id} guest={g} />
))}
```

</td></tr>
</table>

**Look at:** the key. What happens if you delete the first row?

**What it is:** A name that tells the framework which list item is which between two renders.

**When to use it:** Use the item's own ID for every list that can be sorted, filtered, or edited.

**Typical value:**

- **Sourced:** React advises against index keys when items can be inserted, deleted, or reordered ([React, Rendering Lists](https://react.dev/learn/rendering-lists)).

**Prompt phrase:**

```text
Use the record's ID as the key. Never use the array index or Math.random().
```

**Neighboring words:** *reconciliation* (comparing old and new), *key reset* (a new key starts a component fresh), *list diffing* (finding moved items)

<sub>[Example source](examples/components.pairs)</sub>
<!-- pairs:end -->
