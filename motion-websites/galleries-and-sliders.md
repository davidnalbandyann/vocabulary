<!-- status: done -->
# Galleries and sliders

<!-- pairs:start -->
## Coverflow

![Posters in an art print shop. Bad: A flat row: all equal, and the sides get cut. Good: The middle faces you, and the sides turn away.](images/galleries-and-sliders/coverflow.gif)

**Look at:** the poster in the center. On the right it's clearly the chosen one.

**What it is:** A row of pictures where the middle one faces you and its neighbors turn away to both sides.

**When to use it:** Use it for covers, posters, and bottles, when one item at a time should be the star.

**Typical value:**

- **Sourced:** the turn needs the CSS perspective property, which sets the distance to the flat plane ([MDN, perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective)).
- **Rule of thumb:** turn the sides by 45 to 60 degrees, scale them to 75 to 85%, and let them overlap by about half. Move in 400 to 600 ms.

**Prompt phrase:**

```text
Show the posters as a coverflow: the center at full size and facing front, neighbors turned
50 degrees and scaled to 80%, overlapping by half, perspective 900 px.
```

**Neighboring words:** *carousel* (the general word), *ring carousel* (items on a closed circle), *focus state* (the chosen item)

**See it on a real site:** [Petale](https://motionsites.ai/design/bag-carousel), [Mochi](https://motionsites.ai/design/vinyl-toy-slider) (one toy in front, friends at the sides)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Ring carousel

![Eight views on a travel site. Bad: The row runs out: a dead end on both sides. Good: A closed ring: it turns forever.](images/galleries-and-sliders/ring-carousel.gif)

**Look at:** the back of the ring. Pictures disappear there and come back on the other side.

**What it is:** Items placed around a circle in 3D, so the slider has no first and no last one.

**When to use it:** Use it for 6 to 12 items of equal value, such as looks, records, or places.

**Typical value:**

- **Rule of thumb:** the radius follows from the width: for 8 items of 150 px, about 190 px. Darken the back to 40 to 60%. One turn takes 20 to 40 seconds when nobody touches it.

**Prompt phrase:**

```text
Place eight pictures on a 3D ring with a radius of 190 px. It turns slowly by itself,
follows drags with damping, and darkens the items at the back to 45%.
```

**Neighboring words:** *cylinder gallery* (pictures bent around a tube), *infinite loop* (no end), *turntable* (one object that turns)

**See it on a real site:** [Portfolio Reel Ring](https://motionsites.ai/design/portfolio-reel-ring), [Varren Club](https://motionsites.ai/design/unzip-lookbook) (a turning ring of looks), [Redline Panther](https://motionsites.ai/design/redline-panther-racer) (a ring of jackets)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Lens edge

![A perfume house with cards that glide by themselves. Bad: Cards slide past, flat and plain. Good: They bend like glass as they near the edge.](images/galleries-and-sliders/lens-edge.gif)

**Look at:** the left and right edges. The cards swell there, while the middle stays straight.

**What it is:** Bending a moving row near the edges of the screen, as if you looked through thick curved glass.

**When to use it:** Use it on one wide gallery of a beauty, fashion, or film brand.

**Typical value:**

- **Rule of thumb:** keep the middle 50 to 60% straight. At the edges, stretch up to 130 to 150%. Keep text out of the bent zone.

**Prompt phrase:**

```text
Let the cards glide at 40 px per second. In the outer 22% of the screen, stretch them
vertically up to 145% and a little sideways, as if seen through a glass rim. Keep the
headline flat.
```

**Neighboring words:** *barrel distortion* (the lens error that bulges), *displacement* (moving pixels by a map), *curved slider* (the whole row on a curve)

**See it on a real site:** [Velune](https://motionsites.ai/design/lens-card-slider) (cards bend like glass at the edges), [Vante](https://motionsites.ai/design/vante-ribbon-hero) (a curved ribbon of videos)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Infinite canvas

![The archive of a photographer. Bad: Pages of thumbnails: 1, 2, 3, next. Good: One endless wall that you drag in any direction.](images/galleries-and-sliders/infinite-canvas.gif)

**Look at:** the edges. On the right there's always a next picture, in every direction.

**What it is:** A wall of pictures without an end that you can drag in all directions.

**When to use it:** Use it for archives and portfolios that invite wandering. Add a list or a search for people who look for one thing.

**Typical value:**

- **Sourced:** dragging needs a single-click alternative ([W3C, WCAG 2.2, Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
- **Rule of thumb:** repeat a block of 20 to 40 pictures. Shift each column by half a picture, and give the throw 0.6 to 1 second to run out.

**Prompt phrase:**

```text
Put 24 pictures on a wall that repeats in all directions. Visitors drag it, it glides on
after the throw, and arrow keys move it by one picture. Add a "List" button.
```

**Neighboring words:** *tiling* (repeating a block), *panning* (moving the view), *momentum* (the glide after a throw)

**See it on a real site:** [Miro-Vel](https://motionsites.ai/design/fashion-tunnel-grid), [Folio](https://motionsites.ai/design/book-library) (covers scattered around the title)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Bento morph

![The studio page of an instrument maker. Bad: Layouts switch hard: everything jumps. Good: The same tiles grow, shrink, and trade places.](images/galleries-and-sliders/bento-morph.gif)

**Look at:** follow one tile. On the right you can, and on the left you lose it.

**What it is:** A grid of tiles that moves from one layout to the next while every tile keeps its identity.

**When to use it:** Use it to show different sides of one studio or product in a single place, driven by scroll or time.

**Typical value:**

- **Sourced:** GSAP's Flip plugin records the old and the new layout and animates between them ([GSAP, Flip](https://gsap.com/docs/v3/Plugins/Flip/)).
- **Rule of thumb:** 4 to 7 tiles, and 3 to 6 layouts. Move for 600 to 800 ms, then rest for at least 1.5 seconds. Keep the gap the same throughout.

**Prompt phrase:**

```text
Morph six tiles through four bento layouts as the visitor scrolls. Every tile keeps its
content, the gap stays at 10 px, and each layout rests for half a screen.
```

**Neighboring words:** *bento grid* (tiles of mixed sizes), *layout animation* (moving between two layouts), *FLIP* (the technique behind it)

**See it on a real site:** [Sonu Studio](https://motionsites.ai/design/bento-morph-studio) (photo tiles morph through ten bento layouts)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Focus lineup

![Coats in an online lookbook. Bad: Five equal figures: who is this page about?. Good: The chosen one steps forward, others step back.](images/galleries-and-sliders/focus-lineup.gif)

**Look at:** the person in the middle. Size, color, and the name all move to the same one.

**What it is:** A row of people or products where the chosen one grows and gets sharp, and the others get smaller and paler.

**When to use it:** Use it for outfits, team pages, and product families, where the whole group should stay visible.

**Typical value:**

- **Rule of thumb:** 100% for the chosen one, 75% for its neighbors, 60% for the next ones, and 50 to 70% less color. Switch in 450 to 650 ms.

**Prompt phrase:**

```text
Show five models in a row. The chosen one stands at full size in the center with name and
price, neighbors shrink to 75% and fade to 45%, and clicking a neighbor walks it to the
center.
```

**Neighboring words:** *runway* (the fashion word), *scale falloff* (smaller with distance), *depth of field* (the same trick with blur)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing) (a runway lineup), [Vanto](https://motionsites.ai/design/fashion-lineup), [Tarrow](https://motionsites.ai/design/workwear-store)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Hover accordion

![The rooms of an old inn. Bad: Five thin strips: no picture is readable. Good: One strip opens, and the others make room.](images/galleries-and-sliders/hover-accordion.gif)

**Look at:** the strip under the pointer. It gets four times as wide, and the whole row keeps its width.

**What it is:** A row of narrow pictures where the one you point at opens wide and squeezes the others.

**When to use it:** Use it for three to six categories, rooms, or services. On phones, stack them and open one by tapping.

**Typical value:**

- **Rule of thumb:** open to 4 to 6 times the width of a closed strip, in 450 to 600 ms. One strip is always open, so the row never looks empty.

**Prompt phrase:**

```text
Show the five rooms as an accordion row: the open one takes 5 parts, closed ones 1 part.
Change flex-grow over 500 ms, and fade the name in after the strip has opened.
```

**Neighboring words:** *flex-grow* (the CSS value that shares space), *accordion* (the same idea with text), *master-detail* (a list with one open item)

**See it on a real site:** [Kilnhouse](https://motionsites.ai/design/ceramics-shop), [Learnly](https://motionsites.ai/design/learnly) (tall photo cards)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Swipe deck

![Choosing tonight's recipe on a phone. Bad: The next card appears out of nowhere. Good: The next cards wait underneath and move up.](images/galleries-and-sliders/swipe-deck.gif)

**Look at:** the cards below the top one. They show how many are left, and they step up one place.

**What it is:** A pile of cards that you swipe away one by one, with the next ones showing below.

**When to use it:** Use it for quick yes or no choices, onboarding, and short sets of quotes.

**Typical value:**

- **Sourced:** everything that works by dragging also needs a way with single clicks, such as two buttons ([W3C, WCAG 2.2, Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
- **Rule of thumb:** show 2 or 3 cards below, each 5% smaller and 12 px lower. Throw a card away after 30 to 40% of its width, or after a fast flick.

**Prompt phrase:**

```text
Show the recipes as a deck with two cards peeking out below. A swipe past 35% of the width
throws the card out with its own speed and a 14 degree turn, and the others step up in 250
ms.
```

**Neighboring words:** *fling* (a fast throw with the finger), *stacking cards* (a pile made by scrolling), *peek* (showing what comes next)

**See it on a real site:** [Mycelia](https://motionsites.ai/design/mushroom-species-slider), [Dropday](https://motionsites.ai/design/outfit-drop) (flip through a drop)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Progress segments

![News from a polar station. Bad: It changes without warning: you were reading. Good: The bar fills up: you know when it changes.](images/galleries-and-sliders/progress-segments.gif)

**Look at:** the small lines at the top. On the right the current one fills before the slide changes.

**What it is:** Small bars, one for each slide, where the current bar fills during the time that the slide stays.

**When to use it:** Use it on every slider that changes by itself, and on stories in an app.

**Typical value:**

- **Sourced:** content that moves or changes by itself for more than five seconds needs a way to pause it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- **Rule of thumb:** 4 to 6 seconds for each slide, and longer with more text. Pause on hover, on focus, and while a finger is down.

**Prompt phrase:**

```text
Above the slider, show one thin bar for each slide. The current bar fills in 5 s, clicks
jump to a slide, and hovering or pressing pauses it. Add a real pause button.
```

**Neighboring words:** *autoplay* (changing by itself), *pagination dots* (position without time), *story format* (the phone version)

**See it on a real site:** [Velune](https://motionsites.ai/design/lens-card-slider) (cards that glide by themselves), [Loopwell](https://motionsites.ai/design/bouquet-ribbon-slider) (bouquets change by themselves)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Scatter to grid

![A box of old travel photos. Bad: The scattered pictures stay: nice, but useless. Good: The loose pile sorts itself into a clean grid.](images/galleries-and-sliders/scatter-to-grid.gif)

**Look at:** how each picture finds its place. Nothing disappears and nothing new appears.

**What it is:** Loose, tilted pictures that fly into an ordered grid while you scroll.

**When to use it:** Use it to move from mood to function: first a feeling, then a gallery that can be used.

**Typical value:**

- **Rule of thumb:** tilt by up to 20 degrees at the start. Move for 700 to 1000 ms, start the pictures 30 to 50 ms apart, and let all of them land straight.

**Prompt phrase:**

```text
Start with nine photos scattered and tilted by up to 20 degrees. Over 100vh of scrolling
they fly into a 3 by 3 grid with 10 px gaps, one after another, and end exactly straight.
```

**Neighboring words:** *assemble* (parts that come together), *stagger* (starting one after another), *layout animation* (from one layout to another)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing), [Book Archive](https://motionsites.ai/design/book-archive) (books line up on a shelf), [Folio](https://motionsites.ai/design/book-library)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Sphere gallery

![The collection of a marble shop. Bad: 42 thumbnails in a list: gray noise. Good: 42 on a ball: a small world you can spin.](images/galleries-and-sliders/sphere-gallery.gif)

**Look at:** the edge of the ball. Items get smaller and darker as they turn away.

**What it is:** Many small pictures placed evenly on an invisible ball that the visitor can spin.

**When to use it:** Use it to show that a collection is large. Add filters that move the matching items to the front.

**Typical value:**

- **Sourced:** with InstancedMesh, three.js draws many copies of one shape with fewer draw calls ([three.js, InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)).
- **Rule of thumb:** 30 to 150 items. Spread them along a golden angle spiral, so they have even distances. Darken the back to 25 to 40%.

**Prompt phrase:**

```text
Spread 80 products evenly on a sphere with the golden angle. It turns once in 40 s, follows
drags with damping, and the back fades to 30%. A filter moves matching items to the front.
```

**Neighboring words:** *Fibonacci sphere* (the even way to spread points), *billboard* (a picture that always faces you), *orbit controls* (drag to spin)

**See it on a real site:** [Shadeorb](https://motionsites.ai/design/lens-grid) (sunglasses in a big spinning ball)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>

## Helix gallery

![The work of an animation studio. Bad: A long column: you see one project at a time. Good: A spiral: you see what was and what comes.](images/galleries-and-sliders/helix-gallery.gif)

**Look at:** the pictures above and below the front one. They curl away and still show where you are.

**What it is:** Pictures placed along a spiral, like the steps of a winding staircase, that turns as you scroll.

**When to use it:** Use it for 8 to 30 projects with an order, such as a timeline or a portfolio.

**Typical value:**

- **Rule of thumb:** 6 to 9 pictures for one turn. Each step goes down by 25 to 35% of a picture's height. One picture passes the front every 40 to 60vh.

**Prompt phrase:**

```text
Place the projects along a vertical spiral with 7 per turn. Scrolling turns and lifts the
spiral together, so one project after another arrives at the front, straight and bright.
```

**Neighboring words:** *spiral staircase* (the picture to think of), *ring carousel* (flat, without height), *cylinder mapping* (placing things around a tube)

**See it on a real site:** [Glass Spiral Portfolio](https://motionsites.ai/design/glass-spiral-portfolio), [Coffee Spiral](https://motionsites.ai/design/coffee-spiral-scroll)

<sub>[Example source](examples/galleries-and-sliders.pairs)</sub>
<!-- pairs:end -->
