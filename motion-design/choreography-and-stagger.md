<!-- status: done -->
# Choreography and stagger

## Stagger

![A six-row travel schedule appears. Bad: all rows fade in at once. Good: rows arrive one after another from the top.](images/choreography-and-stagger/stagger.gif)

**Look at:** the order the rows arrive in. The right side leads your eye from the top down.

**What it is:** Starting the same animation on a group of items one after another, with a small fixed delay between them.

**When to use it:** Use it when a list, grid, or set of lines enters together. Skip it for lists people open all the time, where the wait gets annoying.

**Typical value:**

- **Sourced:** 20 ms between table rows, with the whole sequence finished within 500 ms ([Carbon, Choreography](https://github.com/carbon-design-system/carbon-website/blob/main/src/pages/elements/motion/choreography.mdx)).
- **Rule of thumb:** 30 to 80 ms between items for a visible cascade of 10 items or fewer. This example uses 50 ms.

**Prompt phrase:**

```text
Stagger the schedule rows from top to bottom: each fades in and rises 28px over 250ms, starting 50ms after the one before. Finish the whole sequence within 500ms.
```

**Neighboring words:** *cascade* (a visible ripple of items), *lead* and *follow* (which part moves first), *overlap*

<sub>[Example source](examples/choreography-and-stagger/stagger.tsx)</sub>

## Flocking

![Birds over a pier at sunset. Bad: every bird wanders alone and the sky looks like static. Good: the same birds gather and turn together as one body.](images/choreography-and-stagger/flocking.gif)

**Look at:** the direction the birds face. On the right, neighbors point the same way, so the group has a shape and a front.

**What it is:** Group movement that comes from each item following simple rules about its nearest neighbors, with no leader.

**When to use it:** Use it for birds, fish, crowds, particles, and swarms of icons. For fewer than about 20 items, set the paths by hand.

**Typical value:**

- **Sourced:** the three rules are separation (do not crowd), alignment (match direction), and cohesion (stay close). They come from Craig Reynolds' 1987 model ([paper](https://www.cs.toronto.edu/~dt/siggraph97-course/cwr87)); these short names are the ones used in later summaries ([Wikipedia](https://en.wikipedia.org/wiki/Boids)).
- **Rule of thumb:** make separation the strongest rule at close range. Without it the flock shrinks into a ball.

**Prompt phrase:**

```text
Animate 200 birds as a flock using boids rules: strong separation at close range, medium alignment, weak cohesion, and a slow roaming target. They should bank and stretch as one body, never as a tight ball.
```

**Neighboring words:** *boids* (Reynolds' name for the simulated birds), *murmuration* (a starling flock), *steering* (turning gradually toward a goal)

<sub>[Example source](examples/choreography-and-stagger/flocking.tsx)</sub>

<!-- pairs:start -->
## Origin-based stagger

![Tiles of a mosaic flip after a tap. Bad: Always starts at the top left. Good: Spreads out from where you tapped.](images/choreography-and-stagger/stagger-from-origin.gif)

**Look at:** the first tiles that move. On the right they're next to the finger.

**What it is:** Delaying each item by its distance from the point of touch.

**When to use it:** Use it for grids, maps, and keyboards, so the motion answers the finger.

**Typical value:**

- **Rule of thumb:** 0.4 to 1 ms delay per px of distance, with at most 400 ms in total.

**Prompt phrase:**

```text
Flip the tiles outward from the tapped tile, with a delay of 0.8 ms per pixel of distance.
```

**Neighboring words:** *ripple* (a ring that spreads), *radial stagger* (another name), *wave* (the shape you see)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Stagger cap

![A long passenger list appears. Bad: 24 rows × 80 ms: wait 2 seconds. Good: Whole list in 300 ms, however long.](images/choreography-and-stagger/stagger-cap.gif)

**Look at:** the lower rows.

**What it is:** Limiting the total time of a stagger instead of giving every item the same delay.

**When to use it:** Use it for lists whose length you don't know.

**Typical value:**

- **Sourced:** Carbon staggers table rows by about 20 ms and keeps the total within 500 ms ([IBM Carbon, Motion choreography](https://carbondesignsystem.com/elements/motion/choreography/)).
- **Rule of thumb:** total delay up to 300 ms. Delay per item = 300 ms divided by the number of items, at most 50 ms. Animate only what's visible.

**Prompt phrase:**

```text
Stagger the rows, but cap the total at 300 ms: delay = min(50, 300 / count) ms. Skip rows below the fold.
```

**Neighboring words:** *stagger* (the delay from item to item), *fold* (the lower edge of the screen), *duration budget* (the time you may use)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Leading element

![A concert page appears. Bad: All four blocks compete. Good: The title leads, the rest follows.](images/choreography-and-stagger/leading-element.gif)

**Look at:** what moves first and farthest.

**What it is:** The one element that moves first and most, so the eye knows where to start.

**When to use it:** Use it for page openings, slides, and dialogs.

**Typical value:**

- **Rule of thumb:** it starts 100 to 200 ms before the others and travels 2 to 3 times as far.

**Prompt phrase:**

```text
Let the title lead: it slides up 60 px first. The other parts follow 150 ms later with only 16 px.
```

**Neighboring words:** *hierarchy* (the order of importance), *supporting motion* (what the rest does), *staging* (one idea at a time)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Common fate

![A picnic card is dragged. Bad: Badge and price move on their own. Good: Things that belong together move together.](images/choreography-and-stagger/common-fate.gif)

**Look at:** the badge and the price while the card moves.

**What it is:** Things moving in the same direction at the same speed are seen as one group.

**When to use it:** Use it to show what belongs together, and break it to separate things.

**Typical value:**

- **Rule of thumb:** the same curve, start, and length for everything in a group. A difference of over 50 ms already breaks it.

**Prompt phrase:**

```text
Move the card with its badge, price, and shadow as one unit: same transform, same easing, no delay between them.
```

**Neighboring words:** *Gestalt principles* (how we see groups), *grouping* (making a unit), *parallax* (different speeds on purpose)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Counter-motion

![A fox runs through a forest. Bad: Fox runs, the forest stands still. Good: Forest rushes the other way: speed.](images/choreography-and-stagger/counter-motion.gif)

**Look at:** the trees.

**What it is:** Moving two layers in opposite directions, so both seem faster.

**When to use it:** Use it for chases, title sequences, and page changes with energy.

**Typical value:**

- **Rule of thumb:** move the background at 20 to 60% of the speed of the main part, in the opposite direction.

**Prompt phrase:**

```text
While the fox runs to the right, move the trees to the left at 60% of its speed, and the front bushes at 150%.
```

**Neighboring words:** *parallax* (layers with different speeds), *tracking shot* (the camera runs along), *relative motion* (speed against something)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Hand-off

![A ball rolls into a row of dominoes that ring a bell. Bad: Ball stops, then the bell rings by itself. Good: The hit passes the energy on.](images/choreography-and-stagger/motion-handoff.gif)

**Look at:** the moment of each contact.

**What it is:** Letting one movement cause the next, with no gap between them.

**When to use it:** Use it for explainers, logo reveals, and steps that follow from each other.

**Typical value:**

- **Rule of thumb:** start the next part on the exact frame of contact, at the speed the last part had.

**Prompt phrase:**

```text
Chain the motions by cause: the ball hits, the dominoes fall one by one, the last one rings the bell. No pauses.
```

**Neighboring words:** *chain reaction* (cause after cause), *match on action* (the editor's version), *velocity handoff* (passing on the speed)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Shared axis

![Turning from page 2 to page 3 of a recipe. Bad: New page falls in from above. Good: Old out left, new in from the right.](images/choreography-and-stagger/shared-axis.gif)

**Look at:** whether the movement tells you that you went forward.

**What it is:** Moving the old and the new content along the same line, in the same direction.

**When to use it:** Use it for steps, tabs, and calendar months. Go back in the opposite direction.

**Typical value:**

- **Sourced:** Material names it as a pattern for parts with a spatial or navigational relationship ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** 30 px of movement plus a fade in 300 ms is enough. The whole width isn't needed.

**Prompt phrase:**

```text
Move forward with a shared x axis: the old step slides 30 px left and fades out, the new one comes from 30 px right.
```

**Neighboring words:** *fade through* (for unrelated pages), *spatial model* (where things live), *directional transition* (another name)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Fade through

![Switching between two museum rooms. Bad: Cross-fade: two texts on top of each other. Good: Old out first, then the new one in.](images/choreography-and-stagger/fade-through.gif)

**Look at:** the middle of the change.

**What it is:** Fading the old content out completely before the new content fades in.

**When to use it:** Use it for unrelated content in the same place, such as tabs in a bottom bar.

**Typical value:**

- **Sourced:** Material describes it for elements without a strong relationship to each other ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** 90 ms out, 210 ms in, and the new part grows from 92 to 100%.

**Prompt phrase:**

```text
Switch tabs with a fade through: old content out in 90 ms, new content in over 210 ms while growing from 92%.
```

**Neighboring words:** *cross-fade* (both at the same time), *shared axis* (for related pages), *dip to black* (the film version)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Wave offset

![Eight jellyfish in a row. Bad: All go up together: an elevator. Good: Each one a bit later: a wave.](images/choreography-and-stagger/wave-offset.gif)

**Look at:** the line through the tops of the jellyfish.

**What it is:** Giving each item of a row the same loop with a shifted start, so a wave runs through them.

**When to use it:** Use it for loaders, crowds, flags, and equalizers.

**Typical value:**

- **Rule of thumb:** shift by the loop time divided by the number of items, or by 60 to 120 ms.

**Prompt phrase:**

```text
Animate the 8 jellyfish with the same 2 s up-and-down loop, each shifted by 1/8 of the loop.
```

**Neighboring words:** *phase offset* (the exact name), *stagger* (the same idea, once), *sine wave* (the shape of the loop)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Two-stage reveal

![A ticket opens from a small button. Bad: Frame and text arrive in one lump. Good: First the frame, then the content.](images/choreography-and-stagger/build-then-fill.gif)

**Look at:** the text while the frame is still growing.

**What it is:** Changing the size of the container first and showing its content only when the size is almost final.

**When to use it:** Use it for cards, dialogs, and accordions that grow. Text in a growing box wraps again and again.

**Typical value:**

- **Rule of thumb:** content starts at 60 to 70% of the growth and fades in over 100 to 150 ms.

**Prompt phrase:**

```text
Grow the ticket first (300 ms), and fade in its text during the last third. Never squash or rewrap the text.
```

**Neighboring words:** *container transform* (one thing becomes another), *sequencing* (one after the other), *reflow* (text wrapping anew)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>

## Choreographed exit

![One of six record covers is chosen. Bad: Others vanish, the chosen one jumps. Good: Others make room, the chosen one stays.](images/choreography-and-stagger/choreographed-exit.gif)

**Look at:** what happens to the covers that weren't chosen.

**What it is:** Letting the things that aren't needed leave in a way that points to the chosen one.

**When to use it:** Use it when a choice in a list opens a detail page.

**Typical value:**

- **Rule of thumb:** others move away from the chosen item or fade in 150 to 200 ms, nearest first.

**Prompt phrase:**

```text
When a cover is chosen, push the others outward and fade them in 200 ms. The chosen one then moves to the center.
```

**Neighboring words:** *shared element* (the one that stays), *exit* (leaving), *focus* (where the eye should stay)

<sub>[Example source](examples/choreography-and-stagger.pairs)</sub>
<!-- pairs:end -->
