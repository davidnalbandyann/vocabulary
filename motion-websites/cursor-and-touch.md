<!-- status: done -->
# Cursor and touch

<!-- pairs:start -->
## Cursor follower

![The menu of a design studio. Bad: The pointer itself lags: you miss the links. Good: The real pointer leads, and a ring trails behind.](images/cursor-and-touch/cursor-follower.gif)

**Look at:** the gap between the hand and the target. On the right the true pointer is always exact.

**What it is:** A shape that follows the mouse with a small delay and reacts to what lies under it.

**When to use it:** Use it on portfolios and campaign pages. Never hide or slow the real pointer.

**Typical value:**

- **Sourced:** show it only when the main input can hover, with @media (hover: hover), so touch screens skip it ([MDN, hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/hover)).
- **Rule of thumb:** follow with 12 to 18% of the distance per frame. 32 to 40 px at rest, and 70 to 90 px over a link.

**Prompt phrase:**

```text
Keep the system pointer and add a 36 px ring that follows at 0.15 per frame. Over links it
grows to 80 px and fills with 20% color. Turn it off on touch screens.
```

**Neighboring words:** *lerp* (moving part of the way each frame), *hover state* (the link's own reaction), *custom cursor* (replacing the pointer, which is riskier)

**See it on a real site:** [Exploded Sneaker Slider](https://motionsites.ai/design/exploded-sneaker-slider) (a round cursor that changes), [Ansae](https://motionsites.ai/design/ringed-planet-flight) (a comet cursor)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Magnetic button

![The booking button of a planetarium. Bad: The button waits until you hit it. Good: The button leans toward you, then springs home.](images/cursor-and-touch/magnetic-button.gif)

**Look at:** the button when the pointer comes near, and when it leaves.

**What it is:** A button that moves a little toward the pointer when it's close, as if pulled by a magnet.

**When to use it:** Use it on one main button per screen. In a group of buttons it makes aiming harder.

**Typical value:**

- **Rule of thumb:** start about 60 px outside the edge. Move by 25 to 35% of the distance, at most 16 px. The label moves slightly more than the button.

**Prompt phrase:**

```text
Make the "Book" button magnetic: within 60 px it moves 30% of the way to the pointer, its
label 45%, and it springs back when the pointer leaves.
```

**Neighboring words:** *attraction radius* (where the pull starts), *spring* (the way back), *Fitts's law* (near and large targets are faster to hit)

**See it on a real site:** [Slhtte](https://motionsites.ai/design/liquid-ripple-agency), [Driftcards](https://motionsites.ai/design/mouse-trail-cta) (pictures float around a chat button)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Cursor gaze

![The mascot of a language app. Bad: It stares straight ahead: a sticker. Good: Eyes first, then the head turns after you.](images/cursor-and-touch/cursor-gaze.gif)

**Look at:** the eyes and the head. On the right the eyes arrive first.

**What it is:** A character whose eyes and head follow the pointer, so the page seems to notice the visitor.

**When to use it:** Use it with mascots and portraits on first screens, sign-in forms, and error pages.

**Typical value:**

- **Rule of thumb:** the eyes react within 100 ms, and the head follows 150 to 250 ms later and turns less. Add a blink every 3 to 5 seconds.

**Prompt phrase:**

```text
Let the mascot follow the pointer: pupils up to 12 px, head up to 8 degrees and 200 ms
behind, one blink every 4 s. On phones it looks at the field that is being filled in.
```

**Neighboring words:** *eye tracking* (measuring where people look, a different thing), *overlapping action* (parts that arrive later), *look-at target* (the same idea for a camera)

**See it on a real site:** [Redline Panther](https://motionsites.ai/design/redline-panther-racer) (a panther follows the cursor), [Vespera](https://motionsites.ai/design/snake-cuff-scroll) (a snake watches you), [Solenne](https://motionsites.ai/design/eyewear-scroll-ride)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Spotlight reveal

![A natural history museum after closing time. Bad: Hover swaps the whole picture: no secret left. Good: A soft circle shows the bones where you look.](images/cursor-and-touch/spotlight-reveal.gif)

**Look at:** the circle around the pointer, and its soft edge.

**What it is:** A second picture that shows only inside a soft circle around the pointer.

**When to use it:** Use it for before and after, inside and outside, day and night, or hidden clues.

**Typical value:**

- **Sourced:** mix-blend-mode, clip-path, and masks can all do it. A mask keeps the edge soft ([MDN, mask-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-image)).
- **Rule of thumb:** 110 to 180 px across, with the outer 25 to 40% fading out. Let the circle follow with a short lag. On phones, move it by itself.

**Prompt phrase:**

```text
Lay the skeleton exactly under the whale. Show it through a 150 px circular mask with a 35%
soft edge that follows the pointer at 0.12 per frame.
```

**Neighboring words:** *mask* (what hides and shows), *feather* (the soft edge), *x-ray view* (seeing inside), *paint reveal* (the same, but it stays)

**See it on a real site:** [Casebook](https://motionsites.ai/design/casebook) (a magnifying glass shows hidden clues), [Skytear](https://motionsites.ai/design/sky-tear) (a torn hole follows the cursor)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Paint reveal

![The darkroom of a film photo lab. Bad: A "show" button: one click, and it's over. Good: You rub the picture out of the dark yourself.](images/cursor-and-touch/paint-reveal.gif)

**Look at:** the trail. What you've rubbed free stays visible.

**What it is:** Rubbing or moving over a cover to uncover the picture below, and the uncovered parts stay.

**When to use it:** Use it for one playful moment: a launch, a gift, or a photo that develops.

**Typical value:**

- **Sourced:** everything that works by dragging also needs a way with single clicks ([W3C, WCAG 2.2, Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
- **Rule of thumb:** a soft brush of 60 to 100 px. When about half is free, fade away the rest, so nobody has to scrub the corners.

**Prompt phrase:**

```text
Cover the photo with red darkroom paper. The pointer rubs it away with an 84 px soft brush,
and at 50% the rest fades out within 600 ms. Add a "Develop" button as well.
```

**Neighboring words:** *scratch card* (the everyday version), *spotlight reveal* (shows only under the pointer), *eraser mask* (how it works)

**See it on a real site:** [Rollwake](https://motionsites.ai/design/photo-pocket-pop) (prints that develop as you rub them), [Abyssal Ink Reveal](https://motionsites.ai/design/abyssal-ink-reveal) (the cursor paints ink)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Image trail

![The name of a photo agency on its first screen. Bad: One picture glued to the pointer. Good: Pictures drop along the path and fade.](images/cursor-and-touch/image-trail.gif)

**Look at:** the trail behind the pointer. Fast moves leave more pictures.

**What it is:** Small pictures that appear along the path of the pointer and disappear after a moment.

**When to use it:** Use it on a mostly empty first screen of a portfolio or an event, where playing is the point.

**Typical value:**

- **Rule of thumb:** drop one picture every 60 to 90 px, not every few milliseconds. Keep 6 to 8 alive, for 600 to 900 ms each.

**Prompt phrase:**

```text
Drop a 120 px picture every 70 px of pointer travel, tilted by up to 8 degrees. Each one
scales in over 200 ms, rests, and shrinks away after 800 ms.
```

**Neighboring words:** *echo trail* (copies of one object), *distance sampling* (measuring by way, not by time), *stagger* (small delays between items)

**See it on a real site:** [Driftcards](https://motionsites.ai/design/mouse-trail-cta), [Stridr](https://motionsites.ai/design/stridr) (a collage of pictures)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Hover tilt

![A trading card from a monster game. Bad: 35 degrees: the text folds away. Good: 9 degrees, and a soft light moves across.](images/cursor-and-touch/hover-tilt.gif)

**Look at:** whether you can still read the card, and the light on its surface.

**What it is:** A card that turns slightly in 3D toward the pointer, as if it were held in a hand.

**When to use it:** Use it for single cards, tickets, and covers. In a large grid it gets restless.

**Typical value:**

- **Sourced:** perspective sets how strong the 3D effect looks. The smaller the value, the stronger it is ([MDN, perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/perspective)).
- **Rule of thumb:** 6 to 12 degrees, perspective 800 to 1200 px, and a return within 400 ms. Move a soft highlight against the tilt.

**Prompt phrase:**

```text
Tilt the card by up to 9 degrees toward the pointer with a perspective of 900 px. Add a soft
highlight that moves the opposite way, and ease back in 400 ms.
```

**Neighboring words:** *3D card* (the usual name), *glare* (the moving highlight), *parallax layers* (parts of the card at different depths)

**See it on a real site:** [Velune](https://motionsites.ai/design/lens-card-slider), [Marran](https://motionsites.ai/design/voxel-portfolio)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Pixel hover

![The page of an arcade museum. Bad: A single round glow: soft and ordinary. Good: Grid squares light up and go out one by one.](images/cursor-and-touch/pixel-hover.gif)

**Look at:** the squares behind the pointer. Each one keeps its place and fades in its own time.

**What it is:** Small squares of a hidden grid that light up where the pointer passes and then go out.

**When to use it:** Use it on technical, retro, and game brands, behind big type or on empty areas.

**Typical value:**

- **Rule of thumb:** squares of 20 to 32 px. Light them at once, and fade them out in 400 to 900 ms with a different time for each one.

**Prompt phrase:**

```text
Lay a hidden 28 px grid over the first screen. Squares under the pointer light up at once
and fade out in a random time between 400 and 900 ms.
```

**Neighboring words:** *dithering* (patterns of dots for shades), *cellular* (built from cells), *pixel dissolve* (a whole picture breaking into squares)

**See it on a real site:** [Pixelpop](https://motionsites.ai/design/pixel-grid-hover) (small squares pop up under the mouse), [Linh](https://motionsites.ai/design/koi-pond) (pixel fish)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Liquid distortion

![The cover picture of an art agency. Bad: The whole picture wobbles, wherever you point. Good: Only the part you touch melts, then it heals.](images/cursor-and-touch/liquid-distortion.gif)

**Look at:** the picture under the pointer and the calm rest of it.

**What it is:** A picture that bends like liquid along the path of the pointer and then flows back.

**When to use it:** Use it on one large picture per page, for art, fashion, and music.

**Typical value:**

- **Sourced:** the browser can already do a simple version: feDisplacementMap moves the pixels of a picture by the values of a second one ([MDN, feDisplacementMap](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)).
- **Rule of thumb:** push pixels by 20 to 50 px at the center, over a radius of 80 to 120 px, and let it heal within 0.8 to 1.2 seconds.

**Prompt phrase:**

```text
Distort the cover with a shader: the pointer's speed pushes pixels up to 40 px inside a 100
px radius, and the picture flows back within 1 s.
```

**Neighboring words:** *displacement map* (the picture that holds the shift), *fluid simulation* (the exact version), *shader* (a small program for each pixel)

**See it on a real site:** [Slhtte](https://motionsites.ai/design/liquid-ripple-agency) (three photos melt under the cursor)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Inverting cursor

![The name of a type foundry. Bad: A black dot hides the letters. Good: The circle flips the colors: always readable.](images/cursor-and-touch/inverting-cursor.gif)

**Look at:** the letters inside the circle.

**What it is:** A cursor shape that turns the colors under it into their opposites.

**When to use it:** Use it on black and white pages with huge type.

**Typical value:**

- **Sourced:** with mix-blend-mode: difference, a white layer inverts what's below it, and a black layer does nothing ([MDN, blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/blend-mode)).
- **Rule of thumb:** 60 to 120 px across over big type, and about 16 px elsewhere. Mid grays turn into almost the same gray, so avoid them.

**Prompt phrase:**

```text
Give the cursor a white 96 px circle with mix-blend-mode: difference, so it turns black
letters on white into white letters on black. Shrink it to 16 px away from the title.
```

**Neighboring words:** *difference* (the blend mode), *knockout* (type cut out of a shape), *cursor follower* (how the circle moves)

**See it on a real site:** [Slhtte](https://motionsites.ai/design/liquid-ripple-agency) (the wordmark inverts over photos), [Kerbside](https://motionsites.ai/design/streetwear-drop-landing) (the headline inverts through the skater)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Cursor label

![A row of record covers in a music shop. Bad: A plain arrow: nobody knows it can be dragged. Good: The cursor says "Drag" and then does it.](images/cursor-and-touch/cursor-label.gif)

**Look at:** the pointer when it enters the covers.

**What it is:** A short word that appears at the cursor and names what you can do there.

**When to use it:** Use it for actions that people don't expect, such as drag, play, or look closer. Normal links don't need it.

**Typical value:**

- **Sourced:** dragging needs an alternative with single clicks, such as arrow buttons ([W3C, WCAG 2.2, Dragging Movements](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)).
- **Rule of thumb:** one word, in a circle of 64 to 84 px. Grow it in 200 ms, and shrink it while the visitor drags.

**Prompt phrase:**

```text
Over the record row, turn the cursor into a 76 px circle with the word "Drag" and two small
arrows. Shrink it to 52 px while dragging, and show arrow buttons on touch screens.
```

**Neighboring words:** *affordance* (a sign of what you can do), *grab cursor* (the small hand of the browser), *coach mark* (a tip shown once)

**See it on a real site:** [Voltmoto](https://motionsites.ai/design/moto-showroom) (drag to spin), [Nightcrate](https://motionsites.ai/design/record-shelf), [Vestra](https://motionsites.ai/design/jacket-try-on) (jackets you can drag in)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>

## Touch fallback

![A list of night hikes on a phone. Bad: Made for hover: on a phone it stays hidden. Good: The card in the center opens by itself.](images/cursor-and-touch/touch-fallback.gif)

**Look at:** the captions while the finger scrolls. On the left the names never show up.

**What it is:** The version of a hover effect that works on phones, where nothing can hover.

**When to use it:** Plan one for every hover effect, before you build the hover effect.

**Typical value:**

- **Sourced:** on many phones the main input can't hover, which @media (hover: none) detects ([MDN, hover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/hover)).
- **Rule of thumb:** tie the effect to scrolling instead: the card nearest to the center becomes active. Never hide names or prices behind hover.

**Prompt phrase:**

```text
With @media (hover: none), replace the hover effect: the card closest to the middle of the
screen opens, shows its name, and plays its clip. The others stay dimmed.
```

**Neighboring words:** *hover capability* (whether a device can hover), *center focus* (the item in the middle is active), *tap target* (the area a finger can hit)

**See it on a real site:** [Miro-Vel](https://motionsites.ai/design/fashion-tunnel-grid) (drifts forward by itself), [Velune](https://motionsites.ai/design/lens-card-slider) (cards glide by themselves)

<sub>[Example source](examples/cursor-and-touch.pairs)</sub>
<!-- pairs:end -->
