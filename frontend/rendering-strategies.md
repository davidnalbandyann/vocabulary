<!-- status: done -->
# Rendering strategies

<!-- pairs:start -->
## Hydration

<table>
<tr><th width="50%">✕ Bad: Visible but dead: the first taps are lost</th><th width="50%">✓ Good: The important part wakes up first</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  A[HTML is visible, 0.6 s] --> B[Loads 900 KB of code]
  B --> C[Hydrates the whole page]
  C --> D[First tap works, 4.2 s]
  A -. taps are lost .-> D
  style D fill:#f8d0cc,stroke:#b42318,color:#111
```

</td><td valign="top">

```mermaid
flowchart TD
  A[HTML is visible, 0.6 s] --> B[Loads 60 KB for the search box]
  B --> C[First tap works, 1.1 s]
  C --> D[The rest hydrates when it scrolls into view]
  style C fill:#cdeed8,stroke:#1a7f4b,color:#111
```

</td></tr>
</table>

**Look at:** how long the page is visible but doesn't react.

**What it is:** The browser's code connects itself to HTML that the server has already drawn, so buttons begin to work.

**When to use it:** Know it when a page looks finished and ignores your taps.

**Typical value:**

- **Sourced:** React's hydrateRoot attaches to HTML made on the server and expects exactly the same content ([React, hydrateRoot](https://react.dev/reference/react-dom/client/hydrateRoot)).

**Prompt phrase:**

```text
Shorten the time between first paint and working buttons: send less JavaScript and hydrate the search box first.
```

**Neighboring words:** *hydration mismatch* (the two versions differ), *selective hydration* (important parts first), *uncanny valley* (looks ready, isn't)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Hydration mismatch

<table>
<tr><th width="50%">✕ Bad: Server says 9:00, browser says 11:00</th><th width="50%">✓ Good: Same first picture, then the local time</th></tr>
<tr><td valign="top">

```tsx
function Departure({ at }) {
  // Server: UTC. Browser: local time.
  return (
    <time>
      {new Date(at).toLocaleTimeString()}
    </time>
  );
}
```

</td><td valign="top">

```tsx
function Departure({ at, zone }) {
  const text = new Intl.DateTimeFormat("en-GB", {
    timeStyle: "short",
    timeZone: zone, // the station's own zone
  }).format(new Date(at));
  return <time dateTime={at}>{text}</time>;
}
```

</td></tr>
</table>

**Look at:** what the server and the browser draw first.

**What it is:** The server's HTML and the browser's first drawing differ.

**When to use it:** Suspect dates, time zones, random numbers, screen width, and localStorage.

**Typical value:**

- **Sourced:** React asks you to treat mismatches as bugs and fix them ([React, hydrateRoot](https://react.dev/reference/react-dom/client/hydrateRoot)).

**Prompt phrase:**

```text
Find the hydration mismatch. Render the same value on both sides and switch to the local one after mounting.
```

**Neighboring words:** *isomorphic code* (runs on both sides), *suppressHydrationWarning* (the exception for one element), *layout flash* (a visible jump)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Server-side rendering

![The same news page, 1 second after opening it. Bad: Only in the browser: an empty page first. Good: From the server: you can read at once.](images/rendering-strategies/ssr.png)

**Look at:** what you can read after one second.

**What it is:** The server builds the finished HTML for each request.

**When to use it:** Use it for pages that must show fresh or personal content quickly, and that search engines should read.

**Typical value:**

- **Rule of thumb:** aim for the first byte in under 800 ms. Cache what's the same for everyone.

**Prompt phrase:**

```text
Render this page on the server with its data, so the headline is in the HTML and not behind a spinner.
```

**Neighboring words:** *CSR* (the browser builds everything), *TTFB* (time until the first byte), *static generation* (built ahead of time)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Static generation

<table>
<tr><th width="50%">✕ Bad: The same page cooked for every guest</th><th width="50%">✓ Good: Cooked once, served to everyone</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  V1[Visitor 1] --> S[Server]
  V2[Visitor 2] --> S
  V3[Visitor 10,000] --> S
  S --> D[(Database: 10,000 queries)]
  style D fill:#f8d0cc,stroke:#b42318,color:#111
```

</td><td valign="top">

```mermaid
flowchart TD
  B[Build, once] --> D[(Database: 1 query)]
  B --> C[CDN with finished files]
  V1[Visitor 1] --> C
  V2[Visitor 2] --> C
  V3[Visitor 10,000] --> C
  style C fill:#cdeed8,stroke:#1a7f4b,color:#111
```

</td></tr>
</table>

**Look at:** how often the database is asked.

**What it is:** Building the HTML once before anyone asks, and serving it as a file.

**When to use it:** Use it for docs, blogs, and marketing pages that are the same for everyone.

**Typical value:**

- **Rule of thumb:** good if the content changes less than about once per hour.

**Prompt phrase:**

```text
Generate these pages at build time and serve them from the CDN. Rebuild only the page that changed.
```

**Neighboring words:** *incremental regeneration* (rebuilding single pages), *CDN* (servers close to the reader), *build time* (before anyone visits)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Streaming HTML

![A hotel page after one second, where prices take three. Bad: Waits for the slowest part. Good: Sends the page, the slow part follows.](images/rendering-strategies/streaming-ssr.png)

**Look at:** what's visible while the prices are still loading.

**What it is:** The server sends the page in pieces, as soon as each piece is ready.

**When to use it:** Use it when one part of a page is much slower than the rest.

**Typical value:**

- **Sourced:** React shows the fallback of a Suspense boundary until its content is ready ([React, Suspense](https://react.dev/reference/react/Suspense)).

**Prompt phrase:**

```text
Stream the page: send header, photos, and text at once, and put the price list in a Suspense boundary with a skeleton of the same height.
```

**Neighboring words:** *Suspense boundary* (the line around a slow part), *fallback* (shown while waiting), *chunk* (one piece of the page)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Islands architecture

![A recipe page with its interactive parts. Bad: The whole page is JavaScript: 410 KB. Good: Only the two living parts: 38 KB.](images/rendering-strategies/islands.png)

**Look at:** the orange areas. Only they need code.

**What it is:** A static page with a few interactive islands that load their own code.

**When to use it:** Use it for content pages with little interaction: blogs, docs, shops' product pages.

**Typical value:**

- **Rule of thumb:** if less than about a third of the page reacts to people, islands pay off.

**Prompt phrase:**

```text
Ship static HTML and hydrate only the portion slider and the timer, when they scroll into view.
```

**Neighboring words:** *partial hydration* (the idea behind it), *client directive* (says when an island wakes up), *zero JS by default* (no code unless asked)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Server component

<table>
<tr><th width="50%">✕ Bad: 70 KB of Markdown code for every reader</th><th width="50%">✓ Good: The server does it, only HTML arrives</th></tr>
<tr><td valign="top">

```tsx
"use client";
import { marked } from "marked";

export function Article({ id }) {
  const { data } = useArticle(id);
  const html = marked(data?.text ?? "");
  return (
    <div dangerouslySetInnerHTML={{
      __html: html,
    }} />
  );
}
```

</td><td valign="top">

```tsx
import { marked } from "marked";
import { LikeButton } from "./like-button";

export async function Article({ id }) {
  const a = await db.articles.find(id);
  return (
    <article>
      <SafeHtml html={marked(a.text)} />
      <LikeButton id={id} />
    </article>
  );
}
```

</td></tr>
</table>

**Look at:** the "use client" line and what it drags along.

**What it is:** A component that runs only on the server and sends none of its code to the browser.

**When to use it:** Use it for parts that read data or format text and don't react to people.

**Typical value:**

- **Sourced:** server components can read from a data source directly, without an API in between ([React, Server Components](https://react.dev/reference/rsc/server-components)).

**Prompt phrase:**

```text
Keep this a server component. Move "use client" down to the smallest part that needs clicks or state.
```

**Neighboring words:** *client boundary* (where browser code begins), *serializable props* (data that can be sent), *bundle size* (how much code is loaded)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Incremental regeneration

<table>
<tr><th width="50%">✕ Bad: One typo: 4,000 pages are built again</th><th width="50%">✓ Good: One typo: one page is built again</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  T[Typo fixed] --> B[Build all 4,000 pages]
  B --> W[26 minutes later: online]
  style W fill:#f8d0cc,stroke:#b42318,color:#111
```

</td><td valign="top">

```mermaid
flowchart TD
  T[Typo fixed] --> H[Webhook: product 812 changed]
  H --> B[Build 1 page]
  B --> W[2 seconds later: online]
  style W fill:#cdeed8,stroke:#1a7f4b,color:#111
```

</td></tr>
</table>

**Look at:** how many pages are built.

**What it is:** Static pages that are rebuilt one by one, after some time or when their content changes.

**When to use it:** Use it for large shops, wikis, and news sites with many pages.

**Typical value:**

- **Rule of thumb:** rebuild on change where you can, and use a time limit, such as 1 hour, as a safety net.

**Prompt phrase:**

```text
Regenerate a product page when its data changes, through a webhook with the product's tag, and at most hourly otherwise.
```

**Neighboring words:** *on-demand revalidation* (rebuild after a change), *cache tag* (a name for related pages), *full rebuild* (everything again)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>

## Edge rendering

<table>
<tr><th width="50%">✕ Bad: Code near the reader, data far away</th><th width="50%">✓ Good: Code next to its data, results cached near</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  P[Reader in Sydney] --> E[Edge code in Sydney]
  E -- 4 queries, 250 ms each --> D[(Database in Frankfurt)]
  D --> R[1,000 ms]
  style R fill:#f8d0cc,stroke:#b42318,color:#111
```

</td><td valign="top">

```mermaid
flowchart TD
  P[Reader in Sydney] --> E[Edge cache in Sydney]
  E -- 1 trip, only if not cached --> S[Server in Frankfurt]
  S -- 4 queries, 1 ms each --> D[(Database in Frankfurt)]
  S --> R[about 260 ms, then cached]
  style R fill:#cdeed8,stroke:#1a7f4b,color:#111
```

</td></tr>
</table>

**Look at:** how often a request crosses the ocean.

**What it is:** Running code on servers close to the visitor.

**When to use it:** Use it for redirects, language choice, and light personalization. Not for pages that ask a faraway database many times.

**Typical value:**

- **Rule of thumb:** one trip between Sydney and Frankfurt takes about a quarter of a second. Four in a row are a full second.

**Prompt phrase:**

```text
Run rendering in the same region as the database, and cache the result at the edge. Use edge code only for redirects and A/B tests.
```

**Neighboring words:** *region* (where a server stands), *round trip* (there and back), *cold start* (the delay when code wakes up)

<sub>[Example source](examples/rendering-strategies.pairs)</sub>
<!-- pairs:end -->
