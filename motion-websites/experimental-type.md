<!-- status: done -->
# Experimental type

<!-- pairs:start -->
## Type cylinder

![The sale page of a skate shop. Bad: A flat ribbon of words slides past. Good: The words wrap a drum: front big, back dark.](images/experimental-type/type-cylinder.gif)

**Look at:** the letters at the left and right edges. On the right they get narrow and turn away.

**What it is:** Words wrapped around an invisible drum that turns, so you see their front and their back.

**When to use it:** Use it for sales, tours, and footers, or as a ring around a product.

**Typical value:**

- **Sourced:** give every letter its own rotateY, then push it out with translateZ ([MDN, translateZ()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/transform-function/translateZ)).
- **Rule of thumb:** 2 to 4 rings, each turning the other way, one turn in 8 to 20 seconds. Show the back at 15 to 35% brightness, and tilt the drum by 5 to 15 degrees.

**Prompt phrase:**

```text
Wrap the words SALE in three stacked rings around an invisible drum, tilted by 10 degrees.
The rings turn in opposite directions, one turn in 12 s, and the back shows through at 25%
brightness.
```

**Neighboring words:** *marquee* (the flat, sliding version), *backface* (the rear of a turned element), *perspective* (how strong the depth looks)

**See it on a real site:** [Northline](https://motionsites.ai/design/sale-ring), [Sunbrew](https://motionsites.ai/design/kombucha-bottles)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Inflated type

![The first screen of a party balloon shop. Bad: Flat letters get bigger: only a zoom. Good: They fill with air, shine, and bump together.](images/experimental-type/inflated-type.gif)

**Look at:** the inner corners of the letters. On the right they swell until the gaps close.

**What it is:** Letters that look blown up like foil balloons, with round edges, highlights, and dents.

**When to use it:** Use it for one short, loud word of 3 to 6 letters: parties, sweets, toys, launches.

**Typical value:**

- **Sourced:** SVG can light a soft edge like a surface with feSpecularLighting ([MDN, feSpecularLighting](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feSpecularLighting)) and make letters thicker with feMorphology ([MDN, feMorphology](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feMorphology)).
- **Rule of thumb:** blow up in 600 to 900 ms, overshoot by 5 to 10%, then sway slowly. Place one small, hard highlight at the top left and a colored glow at the bottom.

**Prompt phrase:**

```text
Inflate the word PUFF like foil balloons: in 700 ms the letters swell until they touch,
overshoot by 8%, and settle. Glossy pink foil, a hard highlight at the top left, and a soft
orange glow from below.
```

**Neighboring words:** *balloon type* (the look itself), *specular highlight* (the bright spot), *squash and stretch* (giving way when it's pushed)

**See it on a real site:** [Imagine](https://motionsites.ai/design/hover-ink)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Elastic type

![The menu page of a pizza place. Bad: The word moves as one stiff block. Good: It stretches like gum, then snaps back.](images/experimental-type/elastic-type.gif)

**Look at:** the letters near the pointer. They stretch the most, and the word swings after the release.

**What it is:** Letters that you can pull like rubber: they stretch toward the pointer and spring back.

**When to use it:** Use it for a big word at the top or bottom of a page, and for playful brands.

**Typical value:**

- **Rule of thumb:** the pull reaches 100 to 200 px to each side. Let it swing 2 to 3 times within 600 to 900 ms, and keep the word readable at rest.

**Prompt phrase:**

```text
Make the word CHEESY elastic: dragging stretches the nearest letters up to 160 px toward the
pointer, and the pull fades out over 180 px to each side. On release it springs back with 3
swings in 800 ms.
```

**Neighboring words:** *spring* (motion with swing), *falloff* (how the pull fades with distance), *soft body* (a full 3D object that gives way)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Sliced type

![The collection page of a shoe label. Bad: The word slides away in one piece. Good: Strips slide apart and show the next word.](images/experimental-type/sliced-type.gif)

**Look at:** the thin cuts between the strips. Each strip starts a moment after the one above it.

**What it is:** A word cut into strips that slide apart, often to change into another word.

**When to use it:** Use it for headline changes, hover effects on menus, and film titles.

**Typical value:**

- **Sourced:** clip-path: inset() shows only one strip of each copy of the word ([MDN, clip-path](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/clip-path)).
- **Rule of thumb:** 4 to 8 strips, 400 to 700 ms each, with 30 to 60 ms between them. Hide the copies from screen readers.

**Prompt phrase:**

```text
Cut the headline into 6 strips. They slide out left and right in turn, 550 ms each with 45
ms between them, while the strips of the next word slide in from the other side.
```

**Neighboring words:** *split text* (cutting text into letters, words, or lines), *stagger* (the delay between parts), *offset* (how far each strip moves)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Reactive text wrap

![An article about a famous goal. Bad: The ball covers the words. Good: The words make room for it in every frame.](images/experimental-type/reactive-text-wrap.gif)

**Look at:** the line breaks. On the right each line stops at the ball and goes on behind it.

**What it is:** Text that flows around a moving object and breaks its lines anew all the time.

**When to use it:** Use it for stories, magazines, and toys on a page. Let it rest while people read for longer.

**Typical value:**

- **Sourced:** CSS can wrap text around a shape with shape-outside, but only for floating elements ([MDN, shape-outside](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/shape-outside)). To flow on both sides, measure the words in code.
- **Rule of thumb:** leave 12 to 20 px of air around the object, skip gaps narrower than 50 px, and use at most 150 to 250 words.

**Prompt phrase:**

```text
Let the article flow around the football on both sides while I drag it. Keep 14 px of air,
skip gaps under 50 px, and compute the lines anew in every frame without moving the heading.
```

**Neighboring words:** *shape-outside* (the CSS for it), *reflow* (calculating the layout again), *runaround* (the name in print)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Split-flap display

![The departures on the page of a night train. Bad: The text just swaps: you miss the change. Good: Flaps clatter through the letters to the next one.](images/experimental-type/split-flap-display.gif)

**Look at:** the middle line of each letter. On the right the upper half falls down over the lower half.

**What it is:** The old station board, where small flaps fall over one another until the right letter shows.

**When to use it:** Use it for departures, countdowns, prices, and lists of countries. It says travel at once.

**Typical value:**

- **Rule of thumb:** 40 to 70 ms for each flap, 4 to 10 flaps before the final letter, and 30 to 60 ms from one column to the next. Give screen readers only the final text.

**Prompt phrase:**

```text
Build a split-flap board with 8 columns. On a change every letter flips through 5 to 8 flaps
of 55 ms, the columns start 45 ms apart, and the last flap bounces a little.
```

**Neighboring words:** *Solari board* (named after a maker), *scramble reveal* (letters change without flaps), *flip clock* (the same thing for the time)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Melting type

![The summer page of an ice cream shop. Bad: The word fades out: it's just gone. Good: Drops swell, run down, and pull threads.](images/experimental-type/melting-type.gif)

**Look at:** the lower edges of the letters. Every drop has its own length and speed.

**What it is:** Letters that go soft and run down the page in drops, as if the heat were too much.

**When to use it:** Use it for ice cream, music, summer, and horror. It's also a strong ending for a headline.

**Typical value:**

- **Rule of thumb:** start after 500 to 1000 ms of calm, so people can read the word. Use 6 to 12 drops of different widths, and let them speed up slowly, over 1500 to 2500 ms.

**Prompt phrase:**

```text
Let the word SUNDAE melt: after 800 ms, 9 drops of different widths grow out of its lower
edges and run down in 2 s with an ease-in. The letters sink by 10% and go soft. Scrolling
back freezes them again.
```

**Neighboring words:** *goo filter* (the soft joining of shapes), *drip* (one running drop), *viscosity* (how thick a liquid is)

**See it on a real site:** [Strawberry Melt](https://motionsites.ai/design/rubelle-strawberry-melt), [Slhtte](https://motionsites.ai/design/liquid-ripple-agency)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Perspective crawl

![The opening of a tale about a stolen cheese. Bad: Credits roll straight up: flat as a list. Good: The text lies on a floor and flies off far away.](images/experimental-type/perspective-crawl.gif)

**Look at:** the size of the lines. On the right the nearest line is huge, and the farthest is tiny.

**What it is:** A long text tipped back in space that glides away from the reader toward the horizon.

**When to use it:** Use it for story openings, launches, and jokes. Offer a skip button, and keep it short.

**Typical value:**

- **Sourced:** text that starts by itself, moves for more than five seconds, and sits beside other content needs a way to pause it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- **Rule of thumb:** tilt by 50 to 60 degrees with a perspective of 300 to 500 px. Move one line every 1 to 1.5 seconds, and fade out the top quarter.

**Prompt phrase:**

```text
Tip the intro text back by 55 degrees with a perspective of 400 px, so that it flies toward
a starry horizon. One line passes every 1.2 s, the far quarter fades out, and a skip button
sits at the bottom right.
```

**Neighboring words:** *vanishing point* (where the lines meet), *tilt* (the angle of the text), *fade mask* (the soft disappearing at the top)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Envelope distortion

![The headline of a surf school. Bad: The word grows evenly: nothing happens. Good: The letters fill a moving, waving shape.](images/experimental-type/envelope-distortion.gif)

**Look at:** the top and bottom edges. On the right the letters stretch to fill a wave.

**What it is:** Bending a whole word into a shape, so every letter stretches to fill it.

**When to use it:** Use it for posters, 1970s looks, and logos, and let scroll speed or the pointer bend the shape.

**Typical value:**

- **Rule of thumb:** stretch a letter to 50 to 250% of its height at most. Use heavy, narrow letters, and only 1 or 2 waves across the word.

**Prompt phrase:**

```text
Bend the word BIG SURF into a wave envelope: one wave along its top edge, heights from 60 to
230%, running from left to right in 3.6 s. Keep the lower edge nearly flat.
```

**Neighboring words:** *warp* (the same thing in drawing programs), *envelope* (the outer shape), *variable font* (letters with a real height axis)

<sub>[Example source](examples/experimental-type.pairs)</sub>

## Rebus headline

![The first screen of a breakfast café. Bad: Only words: you read past them. Good: Small pictures take the place of letters.](images/experimental-type/rebus-headline.gif)

**Look at:** the three pictures. Each one has the same height as the letters around it.

**What it is:** A headline in which pictures replace letters or sit between words as part of the sentence.

**When to use it:** Use it for hero lines, posters, and agencies. It shows the product and the mood in a single line.

**Typical value:**

- **Rule of thumb:** 1 to 3 pictures, as tall as the capital letters or up to 30% taller. Bring each one in with a small spring, 120 to 200 ms apart, and give the heading the full text for screen readers.

**Prompt phrase:**

```text
In the headline "Good morning", replace three of the letters o with a fried egg, a donut,
and a sun. They pop in 150 ms apart with a small turn, wobble on hover, and the heading
keeps its full text in an aria-label.
```

**Neighboring words:** *inline image* (a picture that sits in a line of text), *rebus* (a puzzle made of pictures), *alternative text* (what a screen reader says)

**See it on a real site:** [Lindqvist](https://motionsites.ai/design/sticker-type), [Letterbloom](https://motionsites.ai/design/poppy-type)

<sub>[Example source](examples/experimental-type.pairs)</sub>
<!-- pairs:end -->
