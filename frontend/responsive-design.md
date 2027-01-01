<!-- status: done -->
# Responsive design

<!-- pairs:start -->
## Viewport meta tag

![A surf school's page on a phone. Bad: Without it: a tiny desktop page. Good: With it: made for the phone's width.](images/responsive-design/viewport-meta.png)

**Look at:** the size of the text.

**What it is:** One line of HTML that tells a phone to use its real width instead of pretending to be a desktop.

**When to use it:** Put it on every page. Never add maximum-scale or user-scalable=no, because people need to zoom.

**Typical value:**

- **Sourced:** browsers without it lay out the page about 980 px wide and shrink it ([MDN, viewport meta element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport)).

**Prompt phrase:**

```text
Add <meta name="viewport" content="width=device-width, initial-scale=1"> and nothing that limits zoom.
```

**Neighboring words:** *layout viewport* (the width the CSS sees), *initial scale* (the first zoom level), *pinch zoom* (enlarging with two fingers)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Container query

![The same album card in a wide and a narrow column. Bad: The card asks the screen: wide = two columns. Good: The card asks its own box.](images/responsive-design/container-query.png)

**Look at:** the narrow card on the right.

**What it is:** A style rule that reacts to the size of the parent box instead of the whole screen.

**When to use it:** Use it for components that appear in wide and narrow places.

**Typical value:**

- **Sourced:** the parent needs container-type: inline-size, and @container then asks for its width ([MDN, Container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)).
- **Rule of thumb:** switch a media card from stacked to side by side at about 250 to 400 px of its own width.

**Prompt phrase:**

```text
Make the card's wrapper a container and switch to a horizontal layout at @container (width > 260px), not at a screen width.
```

**Neighboring words:** *media query* (asks the screen), *container units* (cqi: 1% of the box's width), *intrinsic layout* (layout without any query)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Fluid type

![A museum's headline on a phone and a laptop. Bad: One large size: broken on the phone. Good: clamp() grows with the screen.](images/responsive-design/fluid-type.png)

**Look at:** the headline on the phone.

**What it is:** Text that grows smoothly with the screen between a smallest and a largest size.

**When to use it:** Use it for large headlines. Body text needs almost no change.

**Typical value:**

- **Sourced:** clamp(min, preferred, max) picks the middle value unless it crosses a limit ([MDN, clamp()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/clamp)).
- **Rule of thumb:** body 16 to 18 px. Headlines up to 2.5 times larger on a desktop than on a phone. Always mix rem into the middle value so zoom works.

**Prompt phrase:**

```text
Set the headline to font-size: clamp(2.25rem, 1.2rem + 5vw, 4.5rem) with line-height 1.05.
```

**Neighboring words:** *viewport units* (vw: 1% of the screen's width), *type scale* (the steps between sizes), *breakpoint jump* (a sudden change instead)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Content breakpoint

![The columns of a local newspaper. Bad: Breakpoint at "tablet": four thin columns. Good: Breakpoint where the lines get too short.](images/responsive-design/content-breakpoint.png)

**Look at:** how many words fit in one line.

**What it is:** A point where the layout changes because the content needs it, not because a certain device exists.

**When to use it:** Make the window slowly narrower and add a breakpoint where something begins to look bad.

**Typical value:**

- **Rule of thumb:** change the number of columns when a line has fewer than about 45 characters, or 25 in a newspaper column. Most pages need 2 to 4 breakpoints.

**Prompt phrase:**

```text
Choose breakpoints from the content: go to two columns when a column gets narrower than 25 characters. Don't use device names.
```

**Neighboring words:** *device breakpoint* (based on phone sizes), *measure* (characters per line), *mobile first* (starting from the small layout)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Priority navigation

![The menu of a city library. Bad: The bar wraps into a second line. Good: The rest moves into "More".](images/responsive-design/priority-plus.png)

**Look at:** the navigation bar.

**What it is:** A menu that shows as many links as fit and puts the others behind "More".

**When to use it:** Use it for 5 to 10 links of clearly different importance. It shows more than a hamburger menu does.

**Typical value:**

- **Rule of thumb:** order links by use, and keep at least 2 or 3 visible on a phone.

**Prompt phrase:**

```text
Use a priority-plus menu: keep links in order of importance, move the ones that don't fit into a "More" menu, and never wrap.
```

**Neighboring words:** *hamburger menu* (hides everything), *overflow menu* (the "More" part), *tab bar* (fixed links at the bottom of an app)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Art direction

![A lonely castle visitor on a phone page. Bad: The wide photo, only made smaller. Good: A closer crop for the small screen.](images/responsive-design/art-direction.png)

**Look at:** the person in red.

**What it is:** Showing a different crop or picture on small screens, not just a smaller one.

**When to use it:** Use it when the subject gets too small on a phone.

**Typical value:**

- **Sourced:** the picture element chooses a source by media query ([MDN, picture](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture)).
- **Rule of thumb:** 16:9 or wider on desktop, 4:5 or 1:1 on phones, with the subject at least a third of the height.

**Prompt phrase:**

```text
Use <picture> with a 21:9 landscape crop above 700 px and a 4:5 crop around the person below that.
```

**Neighboring words:** *srcset* (the same picture in several sizes), *focal point* (what must stay visible), *resolution switching* (only sharpness changes)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Dynamic viewport height

![The first screen of a meditation app on a phone. Bad: 100vh: the button is under the browser bar. Good: 100dvh: fits the space you really see.](images/responsive-design/dvh.png)

**Look at:** the Start button at the bottom.

**What it is:** A height unit that follows the visible area while the phone's browser bars come and go.

**When to use it:** Use it for full-height screens on phones. Use svh if nothing may move while scrolling.

**Typical value:**

- **Sourced:** svh is the small, lvh the large, and dvh the current visible height ([MDN, length units](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length)).

**Prompt phrase:**

```text
Replace 100vh with min-height: 100dvh, with 100vh above it as a fallback for old browsers.
```

**Neighboring words:** *svh* (height with all bars shown), *lvh* (height with bars hidden), *browser chrome* (the bars of the browser)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Safe area inset

![The tab bar of a bird app on a phone. Bad: Tab labels under the home bar. Good: env(safe-area-inset-bottom) adds space.](images/responsive-design/safe-area-inset.png)

**Look at:** the lowest line of the screen.

**What it is:** The space that the phone itself needs for the notch, round corners, and the home bar.

**When to use it:** Add it to fixed bars at the top and bottom when the page fills the whole screen.

**Typical value:**

- **Sourced:** the values come from env(), and viewport-fit=cover switches on the full screen ([MDN, env()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/env)).

**Prompt phrase:**

```text
Add padding-bottom: max(12px, env(safe-area-inset-bottom)) to the tab bar, with viewport-fit=cover in the meta tag.
```

**Neighboring words:** *notch* (the cut-out at the top), *home indicator* (the bar at the bottom), *edge-to-edge* (content to every edge)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Reflow

![A bus notice at 400% zoom. Bad: Zoomed in: you scroll sideways to read. Good: Zoomed in: one column, all readable.](images/responsive-design/reflow.png)

**Look at:** the right edge of the text.

**What it is:** Content rearranges into one column when people zoom in, so nobody scrolls in two directions.

**When to use it:** Test every page at 400% zoom in a window 1,280 px wide.

**Typical value:**

- **Sourced:** content must work at a width of 320 CSS px without scrolling in two directions, except for things like maps and data tables ([W3C, WCAG 2.2, Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)).

**Prompt phrase:**

```text
Make the page work at 320 px width without horizontal scrolling. Replace fixed widths with max-width and let rows wrap.
```

**Neighboring words:** *zoom* (enlarging the whole page), *horizontal scroll* (moving sideways), *CSS pixel* (the unit that zoom changes)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Hover capability

<table>
<tr><th width="50%">✕ Bad: Touch screens get stuck hover effects</th><th width="50%">✓ Good: Hover only where a mouse exists</th></tr>
<tr><td valign="top">

```css
.card .actions {
  opacity: 0;
}

.card:hover .actions {
  opacity: 1;
}
/* On a phone nobody finds the actions */
```

</td><td valign="top">

```css
.card .actions {
  opacity: 1;
}

@media (hover: hover) and (pointer: fine) {
  .card .actions { opacity: 0; }
  .card:is(:hover, :focus-within) .actions {
    opacity: 1;
  }
}
```

</td></tr>
</table>

**Look at:** the line around the hover rule.

**What it is:** A media query that asks whether the main input can really point at something without touching it.

**When to use it:** Wrap hover-only effects in it, and never hide needed actions behind hover.

**Typical value:**

- **Sourced:** (hover: hover) and (pointer: fine) describe a mouse or trackpad ([MDN, hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/hover)).

**Prompt phrase:**

```text
Show the card actions always. Add the lift effect only inside @media (hover: hover) and (pointer: fine).
```

**Neighboring words:** *pointer: coarse* (fingers), *sticky hover* (the effect stays after a tap), *focus-visible* (the keyboard's version)

<sub>[Example source](examples/responsive-design.pairs)</sub>

## Responsive images

<table>
<tr><th width="50%">✕ Bad: A phone downloads the 2,400 px file</th><th width="50%">✓ Good: The browser picks the right size</th></tr>
<tr><td valign="top">

```html
<img
  src="harbor-2400.jpg"
  alt="Two red cranes in the fog">
```

</td><td valign="top">

```html
<img
  src="harbor-800.jpg"
  srcset="harbor-400.jpg 400w,
          harbor-800.jpg 800w,
          harbor-1600.jpg 1600w,
          harbor-2400.jpg 2400w"
  sizes="(width < 700px) 100vw, 50vw"
  width="1600" height="1000"
  alt="Two red cranes in the fog">
```

</td></tr>
</table>

**Look at:** the sizes line. It says how wide the picture will be shown.

**What it is:** Offering one picture in several widths, so each screen loads only what it needs.

**When to use it:** Use it for every photo wider than about 300 px.

**Typical value:**

- **Sourced:** srcset lists the files with their widths, and sizes says how much space the picture gets ([MDN, Responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)).
- **Rule of thumb:** 4 to 6 widths, for example 400, 800, 1,200, 1,600, and 2,400 px.

**Prompt phrase:**

```text
Add srcset with 400w, 800w, 1600w, and 2400w, the right sizes value, and width and height so that nothing jumps.
```

**Neighboring words:** *density descriptor* (1x, 2x for small icons), *art direction* (a different crop), *AVIF* (a format with small files)

<sub>[Example source](examples/responsive-design.pairs)</sub>
<!-- pairs:end -->
