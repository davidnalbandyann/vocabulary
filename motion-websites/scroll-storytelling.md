<!-- status: done -->
# Scroll storytelling

<!-- pairs:start -->
## Scroll scrubbing

![A perfume page where the bottle turns. Bad: Plays by itself: your scroll changes nothing. Good: Scroll turns it, stop holds it, back rewinds.](images/scroll-storytelling/scroll-scrubbing.gif)

**Look at:** the bottle while the scrollbar rests. On the left it keeps turning, and on the right it waits for you.

**What it is:** Tying the position of an animation or a film to the scroll position, so the scrollbar works like a play head.

**When to use it:** Use it for product turns, step-by-step stories, and short films that the visitor should control.

**Typical value:**

- **Sourced:** in ScrollTrigger, scrub: true ties the animation to the scrollbar, and scrub: 1 lets it catch up over one second ([GSAP, ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)).
- **Rule of thumb:** 0.5 to 1 second of catch-up feels smooth. Give one full turn about two screens of scrolling.

**Prompt phrase:**

```text
Scrub the 24-frame bottle turn with the scroll position over 200vh, with 0.6 s of catch-up.
When the scroll stops, the bottle stops. When it goes back, the bottle turns back.
```

**Neighboring words:** *play head* (the marker of the present moment in a film), *triggered animation* (starts at a point, then runs by itself), *image sequence* (the frames behind many scrubbed films)

**See it on a real site:** [Isolvie](https://motionsites.ai/design/iris-perfume-turn) (a bottle turns with each scroll), [Coffee Spiral](https://motionsites.ai/design/coffee-spiral-scroll) (scrolling pours the espresso)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Pinned section

![A hotel page that shows one house at three times of day. Bad: The picture leaves before the story ends. Good: The picture stays, and the story moves past it.](images/scroll-storytelling/pinned-section.gif)

**Look at:** the picture. On the right it holds its place while three captions pass by.

**What it is:** A section that stays fixed on the screen while you scroll, so its content can change in one place.

**When to use it:** Use it when one picture or product needs several steps of explanation.

**Typical value:**

- **Sourced:** position: sticky keeps an element in view while its container scrolls ([MDN, position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)). ScrollTrigger adds space under a pinned element, so the next section waits its turn ([GSAP, ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)).
- **Rule of thumb:** give each step 80 to 100vh of scrolling, and use three to five steps. Longer pins feel stuck.

**Prompt phrase:**

```text
Pin the house on the left for 300vh. Three captions scroll past on the right, and each one
changes the light: morning, dusk, and night.
```

**Neighboring words:** *sticky element* (the CSS way), *unpin* (the moment it scrolls on), *scrollytelling* (stories told by scrolling)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing) (a pinned product track), [Hushwave](https://motionsites.ai/design/headphone-scroll) (headphones that stay while the page moves)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll smoothing

![A portfolio of travel pictures, scrolled with a mouse wheel. Bad: Each wheel click jumps 110 pixels. Good: The page glides to where the wheel sent it.](images/scroll-storytelling/scroll-smoothing.gif)

**Look at:** how the pictures travel. On the left they jump in steps, and on the right they slide and settle.

**What it is:** Letting the page follow the wheel with a small delay, so single wheel clicks turn into one glide.

**When to use it:** Use it on pages with scrubbed animation, since raw wheel steps make the animation stutter. Skip it on pages made for reading.

**Typical value:**

- **Sourced:** Lenis moves a tenth of the remaining distance per step by default: lerp 0.1 ([Lenis, README](https://raw.githubusercontent.com/darkroomengineering/lenis/main/README.md)).
- **Rule of thumb:** lerp 0.08 to 0.12. Below 0.05 the page feels drunk. Turn it off for people who ask for less motion.

**Prompt phrase:**

```text
Add smooth scrolling with lerp 0.1, and keep the real scrollbar, keyboard, and anchor links
working.
```

**Neighboring words:** *lerp* (moving part of the way each step), *inertia* (motion that runs on), *scroll hijacking* (smoothing that takes control away)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing), [Neural Studio](https://motionsites.ai/design/neural-studio-scroll)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll distance

![A burger that builds itself while you scroll. Bad: 7 steps in one flick: you see only the end. Good: One layer for each half screen: you watch it build.](images/scroll-storytelling/scroll-distance.gif)

**Look at:** the layers. On the left all of them land at once, and on the right each one gets its own moment.

**What it is:** How many pixels of scrolling an animation takes from start to end.

**When to use it:** Set it for every scrubbed scene, since it decides the speed that the visitor feels.

**Typical value:**

- **Sourced:** in ScrollTrigger, end: "+=500" ends the scene 500 pixels of scrolling after it starts ([GSAP, ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)).
- **Rule of thumb:** 50 to 100vh for each idea. A whole scene takes 200 to 500vh. On phones, use about 30% less.

**Prompt phrase:**

```text
Build the burger over 350vh: six layers, about 50vh each, with the last 50vh as a rest so
the finished burger can be read.
```

**Neighboring words:** *scrub length* (another name), *pacing* (how fast ideas arrive), *dwell* (scroll where nothing moves)

**See it on a real site:** [Fudge Brownie](https://motionsites.ai/design/waffle-layer-scroll) (built from press to topping), [Orchard Pie](https://motionsites.ai/design/orchard-pie-scroll) (from branch to oven), [Emberbun](https://motionsites.ai/design/burger-stack)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll dwell

![The story of a deep dive, told in three lines. Bad: Always moving: no line is ever still. Good: Each line arrives, rests, and leaves.](images/scroll-storytelling/scroll-dwell.gif)

**Look at:** the headline. Try to read it on the left while it slides past.

**What it is:** A stretch of scrolling where nothing moves, so the visitor can read.

**When to use it:** Put one after every big move of a scroll story, above all after text arrives.

**Typical value:**

- **Rule of thumb:** rest for 30 to 40% of each scene. A five-word line needs about one screen of scrolling at rest.

**Prompt phrase:**

```text
Split the dive into three scenes. In each one the line moves in during the first 30% of the
scroll, rests for 40%, and leaves in the last 30%.
```

**Neighboring words:** *hold* (the same idea in animation), *scroll distance* (the whole length), *beat* (a pause that gives weight)

**See it on a real site:** [Halvane](https://motionsites.ai/design/diamond-journey) (a story told in lines), [Wildline](https://motionsites.ai/design/wildlife-series)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll hijacking

![A hiking magazine on a phone. Bad: One small flick, and the page runs off alone. Good: The page moves as far as your finger did.](images/scroll-storytelling/scroll-hijacking.gif)

**Look at:** the finger and the page. On the left the page keeps moving after the finger has stopped.

**What it is:** A page that replaces normal scrolling with its own speed, direction, or stops, so visitors lose control.

**When to use it:** Know the word so you can forbid it. Scrubbing and pinning are fine as long as the scrollbar still obeys.

**Typical value:**

- **Sourced:** NN/g's tests found that changed scrolling threatens control, attention, and task success, and was worse on phones ([NN/g, Scrolljacking 101](https://www.nngroup.com/articles/scrolljacking-101/)).
- **Rule of thumb:** one wheel click or swipe should never move more than one screen, and the visitor can always stop halfway.

**Prompt phrase:**

```text
Keep native scrolling. Don't intercept wheel or touch events, don't lock the page during
animations, and let the visitor stop at any point.
```

**Neighboring words:** *scrolljacking* (the usual name), *full-page scroll* (one flick for one screen), *native scroll* (the browser's own)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Horizontal scroll section

![Four rooms of a museum, side by side. Bad: Full-width slides: it looks like the end. Good: The next card peeks in, and a bar counts along.](images/scroll-storytelling/horizontal-scroll.gif)

**Look at:** the right edge. On the right you can always see that more is coming.

**What it is:** A pinned section whose content moves sideways while the visitor scrolls down.

**When to use it:** Use it for a short row that belongs together: rooms, steps, years, or products. It isn't for long lists.

**Typical value:**

- **Rule of thumb:** 3 to 6 cards, each 60 to 75% of the screen wide. Scroll as many pixels down as the row moves sideways, so the speed feels natural.

**Prompt phrase:**

```text
Pin the gallery and move four cards sideways as the page scrolls. Make each card 68% wide so
the next one peeks in, and add a thin progress bar below.
```

**Neighboring words:** *peek* (showing the edge of the next item), *pinned section* (what holds it still), *carousel* (moved by swipes and arrows)

**See it on a real site:** [Saltlight](https://motionsites.ai/design/tide-collection) (a long hall), [Kerbside](https://motionsites.ai/design/streetwear-drop-landing) (a runway lineup)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Stacking cards

![Three offers of a night train company. Bad: New cards just cover the old ones. Good: Old cards shrink and dim into a stack.](images/scroll-storytelling/stacking-cards.gif)

**Look at:** the top edges. On the right you see the cards you've read, waiting behind the new one.

**What it is:** Cards that stick to the top one after another, so each new card slides over the last and builds a pile.

**When to use it:** Use it for three to five offers, steps, or case studies that deserve a full screen each.

**Typical value:**

- **Sourced:** sticky elements scroll along until they reach a set distance from the edge, and then hold ([MDN, position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)).
- **Rule of thumb:** each older card shrinks by 4 to 6%, sits 12 to 16 px higher, and gets 15 to 25% darker.

**Prompt phrase:**

```text
Stack the three cards with position: sticky. As the next one arrives, scale the card below
to 95%, move it up 14 px, and darken it by 20%.
```

**Neighboring words:** *sticky stack* (another name), *elevation* (who lies on top), *scale falloff* (smaller with each step back)

**See it on a real site:** [Winter Squares](https://motionsites.ai/design/winter-squares) (pastel panels that stack), [Planwise](https://motionsites.ai/design/growth-analytics)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll snapping

![Two full-screen lamps in a design shop. Bad: It stops anywhere, cut between two screens. Good: The last bit settles on a whole screen.](images/scroll-storytelling/scroll-snapping.gif)

**Look at:** where the page comes to rest. On the left you see half of each lamp.

**What it is:** Letting the page settle on the nearest section when the visitor stops scrolling.

**When to use it:** Use it for full-screen scenes, galleries, and product stories. Don't use it on sections that are taller than the screen.

**Typical value:**

- **Sourced:** CSS offers two strengths: proximity snaps only when you stop near a point, and mandatory always does ([MDN, scroll-snap-type](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/scroll-snap-type)).
- **Rule of thumb:** prefer proximity. A scripted snap should start about 100 ms after the last movement and take 300 to 500 ms.

**Prompt phrase:**

```text
Use scroll-snap-type: y proximity on the showroom so it settles on whole screens, but never
fights a visitor who is still scrolling.
```

**Neighboring words:** *mandatory* (always snaps), *proximity* (snaps when close), *snap point* (the place it settles)

**See it on a real site:** [Pendant Lamp](https://motionsites.ai/design/pendant-lamp) (one scroll for one section), [Dimel](https://motionsites.ai/design/dimel-table-lamps) (scroll to change the lamp)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll cue

![The first screen of a mountain hotel. Bad: A closed picture: is this the whole page?. Good: A moving line and a peek say "there's more".](images/scroll-storytelling/scroll-cue.gif)

**Look at:** the bottom edge. Only the right side shows that the page goes on.

**What it is:** A small sign on the first screen that tells people to scroll.

**When to use it:** Use it when the first screen is filled by one picture or film, since nothing else shows that more follows.

**Typical value:**

- **Sourced:** movement that starts by itself and runs longer than five seconds next to other content needs a way to pause it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)). Let the cue rest after a few loops.
- **Rule of thumb:** let 5 to 8% of the next section show. Keep the cue small, loop it every 1.5 to 2 seconds, and fade it out after the first 50 px of scrolling.

**Prompt phrase:**

```text
Let the next section peek 24 px into the first screen, and add a 44 px vertical line that
draws itself downward every 2 s. Hide it as soon as the visitor scrolls.
```

**Neighboring words:** *peek* (the strongest cue), *false bottom* (a layout that looks finished), *above the fold* (what you see first)

**See it on a real site:** [Deepfrost](https://motionsites.ai/design/cabin-tour), [Ibex](https://motionsites.ai/design/alpine-home)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Chapter rail

![A long read about the life of a glacier. Bad: Long story, no map: how much is left?. Good: The rail shows the chapter and what comes next.](images/scroll-storytelling/chapter-rail.gif)

**Look at:** the left edge on the right side. The dot moves, and the chapter name changes.

**What it is:** A small fixed list of chapters that marks where the visitor is and lets them jump.

**When to use it:** Use it for scroll stories with four or more chapters, above all when sections are pinned.

**Typical value:**

- **Rule of thumb:** 4 to 7 marks. Show only the current name, and give each mark a click area of at least 24 px.

**Prompt phrase:**

```text
Add a fixed chapter rail on the left: five short lines, the current one longer and with its
name. Clicking a line jumps to that chapter.
```

**Neighboring words:** *scroll spy* (marking the current section), *progress bar* (length without names), *anchor link* (a link into the page)

**See it on a real site:** [Halvane](https://motionsites.ai/design/diamond-journey), [Flyway](https://motionsites.ai/design/bird-migration)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll-lit text

![A watchmaker's promise. Bad: The whole block is there: eyes skip it. Good: Words light up at your reading speed.](images/scroll-storytelling/scroll-lit-text.gif)

**Look at:** the words. On the right your eye follows the edge between dark and bright.

**What it is:** A paragraph whose words change from dim to bright one after another as you scroll.

**When to use it:** Use it for one short statement that everyone should read, such as a promise or an intro. Never use it for long text.

**Typical value:**

- **Sourced:** splitting text into words can add an aria-label with the whole sentence, so screen readers still read it in one piece ([GSAP, SplitText](https://gsap.com/docs/v3/Plugins/SplitText/)).
- **Rule of thumb:** 15 to 35 words, over 100 to 150vh. Dim words keep 20 to 30% opacity, so the length is visible from the start.

**Prompt phrase:**

```text
Set the promise in 40 px type. Light the words from 22% to 100% opacity with the scroll, two
or three words at a time, finished before the block leaves the center.
```

**Neighboring words:** *word-by-word reveal* (the plain name), *karaoke highlight* (tied to sound), *split text* (cutting text into words)

**See it on a real site:** [Sapheira](https://motionsites.ai/design/ring-journey), [Phosphor](https://motionsites.ai/design/crt-dive) (a line typed by scrolling)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Trigger line

![The harvest chart of an orange farm. Bad: Starts at the bottom edge: over before you look. Good: Starts at 70% height: it grows in front of you.](images/scroll-storytelling/trigger-line.gif)

**Look at:** the bars when they reach the middle of the screen. The dashed line marks the start.

**What it is:** The height on the screen where an element has to arrive before its animation begins.

**When to use it:** Set it for every animation that plays when something scrolls into view.

**Typical value:**

- **Sourced:** in an Intersection Observer, rootMargin moves that line, and threshold says how much of the element must be visible ([MDN, Intersection Observer](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)).
- **Rule of thumb:** start when the top of the element is at 70 to 80% of the screen height. Play it once, and don't repeat it on the way back.

**Prompt phrase:**

```text
Start the bar chart when its top edge reaches 70% of the screen height. Grow the bars in 700
ms, 80 ms apart, and play it only once.
```

**Neighboring words:** *in-view animation* (plays when seen), *threshold* (how much must be visible), *entry range* (the scroll stretch where it comes in)

**See it on a real site:** [Vineyard Ops](https://motionsites.ai/design/vineyard-ops), [Planwise](https://motionsites.ai/design/growth-analytics)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>

## Scroll velocity skew

![A skate shop's wall of boards. Bad: Tiles move like a stiff board. Good: Tiles lean with the speed, then straighten up.](images/scroll-storytelling/scroll-velocity-skew.gif)

**Look at:** the tiles while the page moves fast. They lean, and they stand straight again as soon as it stops.

**What it is:** Bending or leaning elements according to how fast the visitor scrolls.

**When to use it:** Use it on image walls and big type for brands with energy. Keep body text still.

**Typical value:**

- **Sourced:** ScrollTrigger reports the scroll speed in pixels per second with getVelocity() ([GSAP, ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)).
- **Rule of thumb:** 4 to 8 degrees at most, limited so a fast flick doesn't break it. Return in 300 to 600 ms.

**Prompt phrase:**

```text
Skew the board wall by the scroll velocity, limited to 8 degrees, and ease it back to 0
within 500 ms after scrolling stops.
```

**Neighboring words:** *velocity-driven motion* (the family), *squash and stretch* (the same idea in cartoons), *clamp* (a fixed upper limit)

**See it on a real site:** [Kerbside](https://motionsites.ai/design/streetwear-drop-landing), [Stridr](https://motionsites.ai/design/stridr)

<sub>[Example source](examples/scroll-storytelling.pairs)</sub>
<!-- pairs:end -->
