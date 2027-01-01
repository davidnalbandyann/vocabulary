<!-- status: done -->
# Performance

<!-- pairs:start -->
## Largest Contentful Paint (LCP)

![The start page of a ballooning company, 2 seconds after opening. Bad: After 2 seconds: still no main picture. Good: After 2 seconds: picture and headline.](images/performance/lcp.png)

**Look at:** the large picture.

**What it is:** The time until the largest picture or block of text in the first screen is visible.

**When to use it:** Watch it on landing pages, articles, and product pages.

**Typical value:**

- **Sourced:** good is 2.5 s or less, for at least 75% of visits ([web.dev, LCP](https://web.dev/articles/lcp)).

**Prompt phrase:**

```text
Get LCP under 2.5 s on mobile: put the hero image in the HTML, compress it to AVIF, add
fetchpriority="high", and never lazy-load it.
```

**Neighboring words:** *TTFB* (the server's first byte), *hero image* (the large one at the top), *field data* (measured with real people)

<sub>[Example source](examples/performance.pairs)</sub>

## Cumulative Layout Shift (CLS)

![Someone wants to tap "Read on" in a magazine. Bad: An ad pushes the button away. Good: The space was reserved.](images/performance/cls.gif)

**Look at:** the button under the finger.

**What it is:** How much visible things jump around while a page is loading.

**When to use it:** Watch it on pages with pictures, ads, banners, and web fonts.

**Typical value:**

- **Sourced:** good is a score of 0.1 or less ([web.dev, CLS](https://web.dev/articles/cls)).

**Prompt phrase:**

```text
Bring CLS under 0.1: set width and height on all media, and reserve space for the ad and the
cookie notice.
```

**Neighboring words:** *aspect-ratio* (reserves the height), *font metrics override* (stops text from jumping), *layout stability* (the general goal)

<sub>[Example source](examples/performance.pairs)</sub>

## Interaction to Next Paint (INP)

![The filter of a cheese shop. Bad: 700 ms after the tap: still nothing. Good: Answers within 50 ms.](images/performance/inp.gif)

**Look at:** the time between the tap ring and the change.

**What it is:** How long it takes until the screen changes after a tap, click, or key press.

**When to use it:** Watch it on pages with much JavaScript, large lists, and filters.

**Typical value:**

- **Sourced:** good is 200 ms or less ([web.dev, INP](https://web.dev/articles/inp)).

**Prompt phrase:**

```text
Bring INP under 200 ms: show the pressed state first, then do the heavy filtering in a
transition or a worker.
```

**Neighboring words:** *main thread* (does everything in the browser), *long task* (blocks it for over 50 ms), *input delay* (waiting before the code starts)

<sub>[Example source](examples/performance.pairs)</sub>

## Code splitting

<table>
<tr><th width="50%">✕ Bad: Everyone downloads the map and the editor</th><th width="50%">✓ Good: Loaded at the moment it's needed</th></tr>
<tr><td valign="top">

```tsx
import { MapView } from "./map-view"; // 240 KB

function Trip({ tab }) {
  return tab === "map"
    ? <MapView />
    : <Itinerary />;
}
```

</td><td valign="top">

```tsx
const MapView = lazy(() => import("./map-view"));

function Trip({ tab }) {
  return tab === "map" ? (
    <Suspense fallback={<MapSkeleton />}>
      <MapView />
    </Suspense>
  ) : (
    <Itinerary />
  );
}
```

</td></tr>
</table>

**Look at:** when the map's code is fetched.

**What it is:** Cutting JavaScript into pieces that load only when a page or feature needs them.

**When to use it:** Use it per route, and for heavy parts such as maps, editors, charts, and video players.

**Typical value:**

- **Sourced:** React's lazy loads a component's code when it's first rendered ([React, lazy](https://react.dev/reference/react/lazy)).
- **Rule of thumb:** split parts above about 30 KB compressed. Too many small pieces make loading slower.

**Prompt phrase:**

```text
Load the map with a dynamic import when people open the Map tab, and start the import
already on hover.
```

**Neighboring words:** *chunk* (one piece of code), *dynamic import* (the code that loads it), *prefetch* (loading before it's needed)

<sub>[Example source](examples/performance.pairs)</sub>

## Lazy loading

<table>
<tr><th width="50%">✕ Bad: First picture late, 60 others at once</th><th width="50%">✓ Good: First picture first, the rest on the way</th></tr>
<tr><td valign="top">

```html
<img src="hero.avif" loading="lazy" alt="…">
<img src="photo-01.avif" alt="…">
<img src="photo-02.avif" alt="…">
<!-- 58 more -->
```

</td><td valign="top">

```html
<img src="hero.avif" fetchpriority="high"
     width="1600" height="900" alt="…">
<img src="photo-01.avif" loading="lazy"
     width="800" height="600" alt="…">
<img src="photo-02.avif" loading="lazy"
     width="800" height="600" alt="…">
```

</td></tr>
</table>

**Look at:** which picture has loading="lazy".

**What it is:** Loading pictures and videos only when they're about to come into view.

**When to use it:** Use it for everything below the first screen. Never for the main picture at the top.

**Typical value:**

- **Sourced:** loading="lazy" waits until the picture is near the visible area ([MDN, img](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img)).

**Prompt phrase:**

```text
Add loading="lazy" and decoding="async" to all images below the fold. Give the hero
fetchpriority="high" instead.
```

**Neighboring words:** *below the fold* (not visible at first), *eager* (at once), *intersection observer* (notices when something comes into view)

<sub>[Example source](examples/performance.pairs)</sub>

## Render-blocking resource

<table>
<tr><th width="50%">✕ Bad: Three files must arrive before anything shows</th><th width="50%">✓ Good: Only the needed styles stop the page</th></tr>
<tr><td valign="top">

```html
<head>
  <script src="/chat-widget.js"></script>
  <script src="/app.js"></script>
  <link rel="stylesheet" href="/all.css">
</head>
```

</td><td valign="top">

```html
<head>
  <link rel="stylesheet" href="/base.css">
  <script src="/app.js" defer></script>
  <script src="/chat-widget.js" async></script>
</head>
```

</td></tr>
</table>

**Look at:** the head of the page.

**What it is:** A file that the browser must load before it can draw anything.

**When to use it:** Look for it when the screen stays white although the HTML is there.

**Typical value:**

- **Sourced:** scripts with defer run after the page has been parsed, in order ([MDN, script](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script)).
- **Rule of thumb:** blocking CSS below about 50 KB compressed, and no blocking scripts.

**Prompt phrase:**

```text
Add defer to all scripts in the head, load the chat widget after the page is idle, and keep
the blocking CSS under 50 KB.
```

**Neighboring words:** *critical CSS* (styles for the first screen), *defer* (runs later, in order), *async* (runs as soon as it's loaded)

<sub>[Example source](examples/performance.pairs)</sub>

## Font swap

![A poem's page while its web font is loading. Bad: Font still loading: no text at all. Good: Readable at once in a similar font.](images/performance/font-display.png)

**Look at:** whether you can read already.

**What it is:** What the browser shows until a web font has arrived.

**When to use it:** Use swap for headlines, and optional for body text when jumps would annoy.

**Typical value:**

- **Sourced:** swap shows the fallback font immediately and changes when the font is ready ([MDN, font-display](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-display)).
- **Rule of thumb:** at most 2 font files for the first screen, as WOFF2, preloaded from your own server.

**Prompt phrase:**

```text
Use font-display: swap, preload the one WOFF2 file of the headline, and match the fallback
with size-adjust.
```

**Neighboring words:** *FOIT* (invisible text while loading), *FOUT* (the visible change of fonts), *size-adjust* (makes the fallback equally wide)

<sub>[Example source](examples/performance.pairs)</sub>

## Long task

<table>
<tr><th width="50%">✕ Bad: 900 ms of work in one piece</th><th width="50%">✓ Good: Small pieces with pauses for taps</th></tr>
<tr><td valign="top">

```js
function importRows(rows) {
  for (const row of rows) {
    parse(row);
    save(row);
  }
}
```

</td><td valign="top">

```js
async function importRows(rows) {
  let last = performance.now();
  for (const row of rows) {
    parse(row);
    save(row);
    if (performance.now() - last > 50) {
      await scheduler.yield();
      last = performance.now();
    }
  }
}
```

</td></tr>
</table>

**Look at:** the await line inside the loop.

**What it is:** Work that keeps the browser busy for more than 50 ms, so it can't react.

**When to use it:** Look for it when typing or tapping feels stuck.

**Typical value:**

- **Sourced:** a long task is one over 50 ms ([MDN, PerformanceLongTaskTiming](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceLongTaskTiming)).
- **Rule of thumb:** give the browser a break about every 50 ms, or move the work into a web worker.

**Prompt phrase:**

```text
Split the import into batches, yield to the main thread with scheduler.yield() between them,
and show progress.
```

**Neighboring words:** *yielding* (giving way), *web worker* (a second thread), *main thread* (the one that draws and reacts)

<sub>[Example source](examples/performance.pairs)</sub>

## List virtualization

![A list of all ferry passengers with the rows that really exist. Bad: 20,000 rows exist, 6 are visible. Good: Only the visible rows exist.](images/performance/virtualization.png)

**Look at:** the blue rows. Each one costs time and memory.

**What it is:** Drawing only the list rows that are visible, plus a few above and below.

**When to use it:** Use it for lists with more than a few hundred rows.

**Typical value:**

- **Rule of thumb:** keep 5 to 10 extra rows on each side. Note that Ctrl+F finds only what's drawn.

**Prompt phrase:**

```text
Virtualize the table with fixed 44 px rows and an overscan of 8, and keep row count and
position readable for screen readers.
```

**Neighboring words:** *windowing* (another name), *overscan* (the extra rows), *content-visibility* (a CSS alternative)

<sub>[Example source](examples/performance.pairs)</sub>

## Layout thrashing

<table>
<tr><th width="50%">✕ Bad: Read, write, read, write: 200 layouts</th><th width="50%">✓ Good: Read everything, then write: 1 layout</th></tr>
<tr><td valign="top">

```js
for (const card of cards) {
  const h = card.offsetHeight;
  card.style.height = h * 1.2 + "px";
}
```

</td><td valign="top">

```js
const heights =
  cards.map((c) => c.offsetHeight);

cards.forEach((c, i) => {
  c.style.height = heights[i] * 1.2 + "px";
});
```

</td></tr>
</table>

**Look at:** the order of measuring and changing.

**What it is:** Forcing the browser to calculate the layout again and again by mixing measuring and changing.

**When to use it:** Look for it in loops that use offsetHeight or getBoundingClientRect.

**Typical value:**

- **Sourced:** geometry values such as offsetHeight force layout when something has changed before ([web.dev, Avoid layout thrashing](https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing)).

**Prompt phrase:**

```text
Batch all reads first and all writes after them, inside one requestAnimationFrame.
```

**Neighboring words:** *forced reflow* (a layout at the wrong moment), *batching* (doing things together), *reflow* (calculating positions)

<sub>[Example source](examples/performance.pairs)</sub>

## Content hashing

<table>
<tr><th width="50%">✕ Bad: Same name: old code for a whole day</th><th width="50%">✓ Good: New content, new name, cached for a year</th></tr>
<tr><td valign="top">

```http
GET /app.js

Cache-Control: max-age=86400
```

</td><td valign="top">

```http
GET /index.html
Cache-Control: no-cache

GET /app.9f2c41.js
Cache-Control: max-age=31536000, immutable
```

</td></tr>
</table>

**Look at:** the file name and the max-age value.

**What it is:** Putting a fingerprint of the content into the file name, so each version has its own address.

**When to use it:** Use it for scripts, styles, fonts, and pictures from the build.

**Typical value:**

- **Sourced:** immutable says that the file will never change while it's fresh ([MDN, Cache-Control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control)).
- **Rule of thumb:** one year (31,536,000 s) for hashed files, and no-cache for the HTML that points to them.

**Prompt phrase:**

```text
Serve hashed assets with max-age=31536000, immutable, and the HTML with no-cache.
```

**Neighboring words:** *cache busting* (making browsers load the new file), *immutable* (never changes), *fingerprint* (another name for the hash)

<sub>[Example source](examples/performance.pairs)</sub>

## Performance budget

<table>
<tr><th width="50%">✕ Bad: "It should be fast"</th><th width="50%">✓ Good: Limits that stop a merge</th></tr>
<tr><td valign="top">

```json
{
  "goal": "fast",
  "priority": "high"
}
```

</td><td valign="top">

```json
{
  "firstLoadJsKb": 170,
  "heroImageKb": 120,
  "lcpMs": 2500,
  "cls": 0.1,
  "device": "mid-range phone, 4G",
  "onFail": "block merge"
}
```

</td></tr>
</table>

**Look at:** the numbers.

**What it is:** Fixed limits for size and speed that nobody may exceed without a discussion.

**When to use it:** Set one at the start of a project and check it automatically on each pull request.

**Typical value:**

- **Rule of thumb:** under 170 KB compressed JavaScript for the first page, LCP under 2.5 s on a mid-range phone.

**Prompt phrase:**

```text
Add a budget check to CI: fail if the first-load JS grows above 170 KB compressed or LCP
above 2.5 s.
```

**Neighboring words:** *regression* (getting worse), *bundle analyzer* (shows what's inside), *lab data* (measured on a test machine)

<sub>[Example source](examples/performance.pairs)</sub>
<!-- pairs:end -->
