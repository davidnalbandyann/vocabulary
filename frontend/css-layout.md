<!-- status: done -->
# CSS layout

<!-- pairs:start -->
## Min-width auto

![A file row with a very long file name. Bad: The long name pushes the button out. Good: min-width: 0 lets the name shrink.](images/css-layout/min-width-auto.png)

**Look at:** the Share button on the right.

**What it is:** The hidden rule that a flex item refuses to get narrower than its longest unbreakable content.

**When to use it:** Set min-width: 0 on the flexible child whenever text should be cut off or wrap inside a flex row. In a grid, use minmax(0, 1fr).

**Typical value:**

- **Sourced:** the automatic minimum size of a flex item is its min-content size, unless it's a scroll container ([MDN, min-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/min-width)).

**Prompt phrase:**

```text
Give the text column flex: 1 and min-width: 0, then cut the name with text-overflow: ellipsis. The button must never move.
```

**Neighboring words:** *flex blowout* (the bug's nickname), *min-content* (the narrowest possible width), *ellipsis* (the three dots)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Intrinsic grid

![Plant cards in a narrow side area. Bad: Three fixed columns: squeezed cards. Good: As many 190 px columns as fit.](images/css-layout/auto-fit-grid.png)

**Look at:** the width of each card.

**What it is:** A grid that works out its own number of columns from the smallest useful card width.

**When to use it:** Use it for galleries and card lists, so you need no breakpoint at all.

**Typical value:**

- **Sourced:** auto-fit fits in as many tracks as possible and collapses the empty ones ([MDN, repeat()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/repeat)).
- **Rule of thumb:** 180 to 280 px as the smallest card width.

**Prompt phrase:**

```text
Use grid-template-columns: repeat(auto-fit, minmax(min(190px, 100%), 1fr)) with a 16 px gap and no media queries.
```

**Neighboring words:** *auto-fill* (keeps empty columns), *minmax()* (smallest and largest size), *RAM* (repeat, auto, minmax: the pattern's nickname)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Stacking context

![A menu hangs out of a bakery's page header. Bad: z-index: 9999, and still behind. Good: Header lifted: the menu is on top.](images/css-layout/stacking-context.png)

**Look at:** the lower half of the open menu.

**What it is:** A closed group of layers. A child can never rise above something outside its group, whatever its z-index.

**When to use it:** Check it when a z-index "doesn't work". Look for a parent with opacity, transform, filter, or its own z-index.

**Typical value:**

- **Sourced:** opacity below 1, transform, filter, and isolation: isolate all create one ([MDN, Stacking context](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context)).
- **Rule of thumb:** use 4 or 5 named levels, such as base, sticky, overlay, dialog, and toast. Never invent large numbers.

**Prompt phrase:**

```text
Find the ancestor that creates the stacking context and raise that one. Show me the property that caused it.
```

**Neighboring words:** *isolation: isolate* (makes a group on purpose), *top layer* (above everything, for dialogs and popovers), *z-index* (order inside a group)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Margin collapsing

![A quote box in a travel diary. Bad: Top margin falls out of the box. Good: display: flow-root keeps it inside.](images/css-layout/margin-collapse.png)

**Look at:** the space above the heading, inside the yellow box.

**What it is:** Two vertical margins that touch become one, and a child's margin can slip out of its parent.

**When to use it:** Know it when a box has no space at the top although you gave its heading a margin.

**Typical value:**

- **Sourced:** margins of a parent and its first child collapse if no border, padding, or new formatting context separates them ([MDN, Margin collapsing](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Box_model/Margin_collapsing)).
- **Rule of thumb:** use gap or padding for inner space, and margins only between blocks of text.

**Prompt phrase:**

```text
Replace margins on first and last children with padding on the box, or make the box a flow-root.
```

**Neighboring words:** *block formatting context* (a box that keeps its margins and floats), *flow-root* (makes one), *gap* (spacing that never collapses)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Gap

![Topic tags in a podcast app. Bad: Margins: uneven second row, crooked edge. Good: gap: equal space only between items.](images/css-layout/gap-property.png)

**Look at:** the left edge of the second row and the space between rows.

**What it is:** A property that puts space between the items of a flex box or grid, and never on the outside.

**When to use it:** Use it for every row, list, and grid of components.

**Typical value:**

- **Sourced:** gap sets the gutters between rows and columns ([MDN, gap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/gap)).
- **Rule of thumb:** 8 px for tags, 12 to 16 px for controls, 24 px for cards.

**Prompt phrase:**

```text
Space the tags with display: flex; flex-wrap: wrap; gap: 10px, and remove all margins from the tags.
```

**Neighboring words:** *gutter* (the space itself), *row-gap* (only between rows), *lobotomized owl* (the old margin trick, * + *)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Object-fit

![Product pictures in an antique shop. Bad: Photo stretched to the box. Good: object-fit: cover crops instead.](images/css-layout/object-fit.png)

**Look at:** the shape of the bottle and the wheel.

**What it is:** Decides how a picture fills a box with a different shape.

**When to use it:** Use cover for photos in cards, contain for logos and products. Set object-position when the subject isn't in the middle.

**Typical value:**

- **Sourced:** the default is fill, which stretches the picture ([MDN, object-fit](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit)).

**Prompt phrase:**

```text
Set width: 100%, aspect-ratio: 4 / 3, and object-fit: cover on card images, with object-position: 50% 30%.
```

**Neighboring words:** *object-position* (which part stays visible), *letterboxing* (empty bars from contain), *focal crop* (crop around the subject)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Logical properties

![A list item in an Arabic weather app. Bad: margin-left: wrong side in Arabic. Good: margin-inline-start follows the language.](images/css-layout/logical-properties.png)

**Look at:** on which side of the text the colored bar stands.

**What it is:** CSS properties that say "start" and "end" of the reading direction instead of left and right.

**When to use it:** Use them in everything that may be translated into Arabic, Hebrew, or Persian.

**Typical value:**

- **Sourced:** inline-start is left in English and right in Arabic ([MDN, Logical properties and values](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values)).
- **Rule of thumb:** replace left and right in spacing, borders, and alignment. Keep them only for things that are truly physical, such as shadows.

**Prompt phrase:**

```text
Use margin-inline, padding-inline-start, border-inline-start, inset-inline-end, and text-align: start. Test with dir="rtl".
```

**Neighboring words:** *RTL* (right-to-left writing), *writing mode* (the direction of lines), *mirroring* (flipping layout and arrows)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Auto margin

![The navigation of a cinema. Bad: Everything in one crowd on the left. Good: margin-left: auto pushes the last two away.](images/css-layout/auto-margin.png)

**Look at:** the space before "Sign in".

**What it is:** A margin that swallows all free space in a flex row.

**When to use it:** Use it to split one row into two groups without an extra wrapper.

**Typical value:**

- **Sourced:** free space goes to auto margins before justify-content gets any ([MDN, Aligning items in a flex container](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Aligning_items)).

**Prompt phrase:**

```text
Keep one flex row and give the first item of the right group margin-inline-start: auto.
```

**Neighboring words:** *justify-content* (spreads the free space between all items), *spacer* (an empty element for the same job), *free space* (what's left in the row)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Line clamp

![Recipe cards with short and long descriptions. Bad: Texts of any length: ragged cards. Good: Two lines each, then dots.](images/css-layout/line-clamp.png)

**Look at:** the lower edge of the three cards and the position of the time.

**What it is:** Cutting text after a fixed number of lines and adding three dots.

**When to use it:** Use it for previews that lead to the full text. Never for prices, errors, or legal text.

**Typical value:**

- **Sourced:** -webkit-line-clamp is supported by all major browsers, together with display: -webkit-box ([MDN, line-clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp)).
- **Rule of thumb:** 2 lines for titles and 2 to 3 lines for descriptions.

**Prompt phrase:**

```text
Clamp descriptions to 2 lines and titles to 1, and let people reach the full text with one click.
```

**Neighboring words:** *ellipsis* (the three dots), *truncation* (cutting text), *subgrid* (lines up rows across cards without cutting)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Grid stacking

![A large title over a mountain photo. Bad: position: absolute: text leaves the picture. Good: Same grid cell: the box grows with it.](images/css-layout/grid-stacking.png)

**Look at:** the last line of the text and the lower edge of the photo.

**What it is:** Putting several elements into the same grid cell, so they lie on top of each other but still need space.

**When to use it:** Use it for text over pictures and for views that replace each other. It's safer than absolute positioning when text gets longer.

**Typical value:**

- **Sourced:** grid items may be placed in overlapping cells ([MDN, Line-based placement](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Line-based_placement)).

**Prompt phrase:**

```text
Put photo and text in grid-area: 1 / 1 of one grid, align the text with align-self: end, and let the height follow the content.
```

**Neighboring words:** *grid-area* (the place in the grid), *z-index* (who's on top), *absolute positioning* (takes an element out of the layout)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Scrollbar gutter

![Two pages of a settings window, one long and one short. Bad: Long list: the scrollbar shoves the text. Good: Space reserved from the beginning.](images/css-layout/scrollbar-gutter.png)

**Look at:** the right edge of the switches in the two lists.

**What it is:** Empty space kept free for the scrollbar, so the layout doesn't move when it appears.

**When to use it:** Use it for areas whose content grows, and for pages that open dialogs which stop scrolling.

**Typical value:**

- **Sourced:** scrollbar-gutter: stable reserves the space even when nothing overflows ([MDN, scrollbar-gutter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scrollbar-gutter)).

**Prompt phrase:**

```text
Set scrollbar-gutter: stable on the scrolling panel, so content doesn't jump by 15 px between short and long lists.
```

**Neighboring words:** *layout shift* (content that jumps), *overlay scrollbar* (lies on top and takes no space), *classic scrollbar* (takes space)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Anchor positioning

![A "more" menu at the lower edge of a chat. Bad: Fixed side: the menu is cut off. Good: No space below? It opens above.](images/css-layout/anchor-positioning.png)

**Look at:** the menu entries at the bottom edge.

**What it is:** CSS that ties a floating box to another element and moves it to the other side when space runs out.

**When to use it:** Use it for menus, tooltips, and date pickers, instead of measuring positions in JavaScript.

**Typical value:**

- **Sourced:** position-try-fallbacks lists the places to try, such as flip-block ([MDN, position-try-fallbacks](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-try-fallbacks)).
- **Rule of thumb:** keep 8 px away from the edges of the screen. Check browser support first, and keep a library as a fallback.

**Prompt phrase:**

```text
Anchor the menu to its button with position-area: bottom span-right, 8 px away, and position-try-fallbacks: flip-block.
```

**Neighboring words:** *popover* (the matching HTML attribute), *collision detection* (the library word for it), *flip* (changing the side)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Shrink-to-fit

![A short message in a parking app. Bad: The note is as wide as the page. Good: width: fit-content: as wide as its text.](images/css-layout/fit-content.png)

**Look at:** the right edge of the green box.

**What it is:** A box that is only as wide as its content, up to the space it has.

**When to use it:** Use it for tags, notes, and chat bubbles.

**Typical value:**

- **Sourced:** fit-content uses the available space but never more than max-content ([MDN, fit-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/fit-content)).

**Prompt phrase:**

```text
Give chat bubbles width: fit-content and max-width: 75%, so short ones stay small and long ones wrap.
```

**Neighboring words:** *max-content* (width without any line break), *min-content* (width of the longest word), *intrinsic size* (a size that comes from the content)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Sticky containment

<table>
<tr><th width="50%">✕ Bad: The header never sticks</th><th width="50%">✓ Good: The scrolling parent is the right one</th></tr>
<tr><td valign="top">

```css
.page {
  /* Hides one small overflow, and turns
     the wrapper into a scroll container */
  overflow-x: hidden;
}

.table-head {
  position: sticky;
  top: 0;
}
```

</td><td valign="top">

```css
.page {
  /* Cuts the overflow without
     creating a scroll container */
  overflow-x: clip;
}

.table-head {
  position: sticky;
  top: 0;
}
```

</td></tr>
</table>

**Look at:** the overflow line on the wrapper.

**What it is:** A sticky element sticks only inside its nearest scrolling ancestor, even if that one was made by accident.

**When to use it:** Check it when position: sticky "does nothing". The usual culprit is overflow: hidden on a wrapper.

**Typical value:**

- **Sourced:** a sticky element sticks to its nearest ancestor with a scrolling mechanism, which overflow hidden, scroll, auto, or overlay creates ([MDN, position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)).

**Prompt phrase:**

```text
The sticky table header doesn't stick. Find the ancestor with overflow and replace hidden with clip.
```

**Neighboring words:** *scroll container* (the box that scrolls), *overflow: clip* (cuts without making one), *containing block* (the box it's measured against)

<sub>[Example source](examples/css-layout.pairs)</sub>

## Cascade layers

<table>
<tr><th width="50%">✕ Bad: A fight of ever stronger selectors</th><th width="50%">✓ Good: Order decides, selectors stay simple</th></tr>
<tr><td valign="top">

```css
/* vendor.css */
#app .card .btn.primary {
  background: blue;
}

/* ours: has to shout louder */
body #app .card .btn.primary {
  background: #0a7d4f !important;
}
```

</td><td valign="top">

```css
@layer vendor, components;

@import "vendor.css" layer(vendor);

@layer components {
  .btn {
    background: #0a7d4f;
  }
}
```

</td></tr>
</table>

**Look at:** the button rule at the end. It's short and still wins.

**What it is:** Named groups of CSS rules where a later group beats an earlier one, no matter how specific the selectors are.

**When to use it:** Use them when a library, a design system, and your own styles meet.

**Typical value:**

- **Sourced:** specificity isn't compared between layers, and styles outside any layer beat layered ones ([MDN, @layer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer)).
- **Rule of thumb:** 4 or 5 layers are enough: reset, vendor, base, components, utilities.

**Prompt phrase:**

```text
Put the vendor CSS into @layer vendor and our components into a later layer, then remove every !important.
```

**Neighboring words:** *specificity* (how strong a selector is), *!important* (the emergency exit), *:where()* (a selector with no strength)

<sub>[Example source](examples/css-layout.pairs)</sub>
<!-- pairs:end -->
