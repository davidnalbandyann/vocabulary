<!-- status: done -->
# Web animation

<!-- pairs:start -->
## Compositor-only animation

![A menu slides in while the page is busy. Bad: Animating left: it stutters. Good: Animating transform: always smooth.](images/web-animation/compositor-only.gif)

**Look at:** how evenly the panel moves.

**What it is:** Moving and fading with transform and opacity, which the browser can do without calculating the layout again.

**When to use it:** Use it for everything that moves. Avoid animating width, height, top, left, and margin.

**Typical value:**

- **Sourced:** transform and opacity are the cheapest properties to animate, because they can skip layout and paint ([web.dev, High-performance CSS animations](https://web.dev/articles/animations-guide)).

**Prompt phrase:**

```text
Animate only transform and opacity. Replace left and width with translate and scale.
```

**Neighboring words:** *compositor* (the part that puts layers together), *layout* (calculating positions), *jank* (visible stutter)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Scroll-driven animation

![Reading a long article about moths. Bad: The bar jumps after each section. Good: The bar is tied to the scrollbar.](images/web-animation/scroll-driven.gif)

**Look at:** the orange line at the top while the text moves.

**What it is:** An animation that moves with the scroll position instead of time.

**When to use it:** Use it for reading progress, shrinking headers, and pictures that appear while scrolling.

**Typical value:**

- **Sourced:** animation-timeline: scroll() ties keyframes to a scroll container ([MDN, animation-timeline](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline)).
- **Rule of thumb:** keep it subtle, and switch it off for people who ask for less motion.

**Prompt phrase:**

```text
Build the progress bar with animation-timeline: scroll(root) and scaleX from 0 to 1, without
any scroll listener.
```

**Neighboring words:** *scroll() timeline* (the whole page), *view() timeline* (one element passing by), *scrollytelling* (a story told while scrolling)

<sub>[Example source](examples/web-animation.pairs)</sub>

## FLIP

![The ranking in a snail race. Bad: New order at once: who moved where?. Good: Each card glides from its old place.](images/web-animation/flip-technique.gif)

**Look at:** the snail that takes the lead.

**What it is:** A trick for smooth layout changes: measure first and last place, jump to the end, and play the way there with transform.

**When to use it:** Use it for sorted lists, filters, and cards that change places.

**Typical value:**

- **Rule of thumb:** First, Last, Invert, Play. 200 to 400 ms with ease-out or a spring without bounce.

**Prompt phrase:**

```text
Animate the reordering with FLIP: measure before and after, apply the inverse transform, and
play to zero in 350 ms.
```

**Neighboring words:** *layout animation* (the general idea), *view transition* (the browser does the work), *getBoundingClientRect* (measures the place)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Auto height animation

![Questions about a night in an igloo. Bad: The answer pops open, text jumps. Good: The space opens, then it's readable.](images/web-animation/auto-height.gif)

**Look at:** the second question while the first one opens.

**What it is:** Opening an area smoothly although its height isn't known in advance.

**When to use it:** Use it for accordions, "read more", and error messages that appear.

**Typical value:**

- **Sourced:** interpolate-size: allow-keywords lets height animate to auto ([MDN, interpolate-size](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size)). Check browser support.
- **Rule of thumb:** 200 to 300 ms. The grid-template-rows trick from 0fr to 1fr works as a fallback.

**Prompt phrase:**

```text
Animate the accordion from grid-template-rows: 0fr to 1fr in 250 ms, with overflow hidden on
the inner box.
```

**Neighboring words:** *max-height hack* (the old way, with wrong timing), *calc-size()* (calculations with auto), *disclosure* (the pattern's name)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Starting style

![A message in an aquarium's ticket shop. Bad: Appears without warning. Good: Fades in while it rises from below.](images/web-animation/starting-style.gif)

**Look at:** the first moment of the message.

**What it is:** CSS that says what an element looks like just before its first drawing, so it can animate in.

**When to use it:** Use it for dialogs, popovers, and messages that come from display: none.

**Typical value:**

- **Sourced:** @starting-style defines the values to start from ([MDN, @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style)).
- **Rule of thumb:** 150 to 250 ms in, 100 to 150 ms out.

**Prompt phrase:**

```text
Add @starting-style with opacity 0 and translateY(12px), and transition display with
allow-discrete for the exit.
```

**Neighboring words:** *transition-behavior: allow-discrete* (lets display take part), *entry animation* (coming in), *popover attribute* (a layer without JavaScript)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Transform origin

![A menu of an ice cream stand. Bad: Grows from its own middle. Good: Grows out of the button.](images/web-animation/transform-origin.gif)

**Look at:** the corner where the menu starts to grow.

**What it is:** The point from which an element grows, shrinks, or turns.

**When to use it:** Set it for menus, tooltips, and bubbles, so people see where they came from.

**Typical value:**

- **Sourced:** the default is the center, 50% 50% ([MDN, transform-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-origin)).
- **Rule of thumb:** start at 90 to 95% of the size, not at 0.

**Prompt phrase:**

```text
Set transform-origin to the corner next to the button and scale from 0.92 to 1 in 160 ms.
```

**Neighboring words:** *pivot point* (the game word), *anchor* (the element it belongs to), *origin-based stagger* (order from one point)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Animated custom property

![The border of a "live" card. Bad: The browser can't blend it: it jumps. Good: @property: the color runs around.](images/web-animation/at-property.gif)

**Look at:** the bright part of the border.

**What it is:** Telling the browser the type of a CSS variable, so it can calculate the steps in between.

**When to use it:** Use it for gradients, angles, and numbers that CSS couldn't animate before.

**Typical value:**

- **Sourced:** @property needs syntax and inherits, and an initial value for typed syntaxes ([MDN, @property](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@property)).
- **Rule of thumb:** these animations need repainting, so use them on small areas.

**Prompt phrase:**

```text
Register --angle with @property as <angle> and animate it from 0 to 360deg inside a
conic-gradient border.
```

**Neighboring words:** *Houdini* (the family of these features), *conic gradient* (colors around a point), *discrete animation* (jumps halfway)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Will-change

<table>
<tr><th width="50%">✕ Bad: Every element gets its own layer</th><th width="50%">✓ Good: Only just before it moves</th></tr>
<tr><td valign="top">

```css
* {
  will-change: transform, opacity;
}
```

</td><td valign="top">

```css
/* Pointer is near: prepare */
.deck:hover .card.is-next {
  will-change: transform;
}

.card {
  transition: transform 250ms;
}
```

</td></tr>
</table>

**Look at:** which elements get it and for how long.

**What it is:** A hint that tells the browser what is about to change, so it can prepare.

**When to use it:** Use it as a last step when an animation still stutters at its start.

**Typical value:**

- **Sourced:** MDN calls it a last resort for existing performance problems, and warns against using it on too many elements ([MDN, will-change](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)).
- **Rule of thumb:** fewer than about 10 elements at the same time. Each layer costs memory.

**Prompt phrase:**

```text
Remove will-change from the base styles. Add it only on :hover of the parent for the card
that will move.
```

**Neighboring words:** *compositor layer* (a separately drawn piece), *translateZ(0)* (the old trick), *GPU memory* (what layers use up)

<sub>[Example source](examples/web-animation.pairs)</sub>

## View transition

<table>
<tr><th width="50%">✕ Bad: The old page is swapped out hard</th><th width="50%">✓ Good: The cover flies to its new place</th></tr>
<tr><td valign="top">

```js
function openAlbum(id) {
  renderAlbum(id);
}
```

</td><td valign="top">

```js
function openAlbum(id, cover) {
  if (!document.startViewTransition) {
    return renderAlbum(id);
  }
  cover.style.viewTransitionName = "cover";
  document.startViewTransition(() => {
    renderAlbum(id);
  });
}

/* .album-hero {
     view-transition-name: cover;
   } */
```

</td></tr>
</table>

**Look at:** the two lines around the page change.

**What it is:** The browser takes a picture of before and after and animates between them.

**When to use it:** Use it for page changes and for elements that exist on both pages.

**Typical value:**

- **Sourced:** elements with the same view-transition-name are animated as a pair ([MDN, View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)).
- **Rule of thumb:** 200 to 300 ms. Each name may exist only once per page.

**Prompt phrase:**

```text
Wrap the DOM update in document.startViewTransition and give the cover the same
view-transition-name on both pages.
```

**Neighboring words:** *shared element transition* (one thing on two pages), *container transform* (a card becomes a page), *snapshot* (the picture that's taken)

<sub>[Example source](examples/web-animation.pairs)</sub>

## Fill mode

<table>
<tr><th width="50%">✕ Bad: Visible, gone, then it fades in</th><th width="50%">✓ Good: Invisible from the first moment</th></tr>
<tr><td valign="top">

```css
.card {
  animation: rise 400ms ease-out;
  animation-delay: 300ms;
  /* visible for 300 ms, then jumps
     to opacity 0 and fades in */
}
```

</td><td valign="top">

```css
.card {
  animation: rise 400ms ease-out;
  animation-delay: 300ms;
  animation-fill-mode: backwards;
}

@keyframes rise {
  from {
    opacity: 0;
    translate: 0 12px;
  }
}
```

</td></tr>
</table>

**Look at:** what you see during the delay.

**What it is:** Decides how an element looks before an animation begins and after it ends.

**When to use it:** Use backwards with a delay, so nothing flashes before the start.

**Typical value:**

- **Sourced:** backwards applies the first keyframe during the delay, forwards keeps the last one ([MDN, animation-fill-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)).
- **Rule of thumb:** avoid forwards for lasting states. Put the end state into the normal style instead.

**Prompt phrase:**

```text
Add animation-fill-mode: backwards to all delayed entrances, so the cards don't flash.
```

**Neighboring words:** *keyframes* (the steps of an animation), *animation-delay* (waiting before the start), *flash of content* (visible for a blink)

<sub>[Example source](examples/web-animation.pairs)</sub>
<!-- pairs:end -->
