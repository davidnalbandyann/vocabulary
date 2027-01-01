<!-- status: done -->
# Animation principles

## Successive breaking of joints

![A cat on a rooftop swishes its tail. Bad: the whole tail curls and uncurls as one stiff curve. Good: the bend travels from the base to the tip like a wave.](images/animation-principles/successive-breaking-of-joints.gif)

**Look at:** the tip of the tail. On the right it is still finishing one swing as the base starts the next.

**What it is:** Bending a limb one joint after another, from the base outward, so the movement travels through it like a wave.

**When to use it:** Use it on tails, arms, hair, cloth, robot arms, and cables. In interfaces, use it for any connected chain of parts. Keep everything in sync only when you want it to feel mechanical.

**Typical value:**

- **Sourced:** the idea is credited to animator Art Babbitt, who taught it at Richard Williams's studio ([Animation Apprentice](https://animationapprentice.blogspot.com/2019/04/what-is-successive-breaking-of-joints.html)).
- **Rule of thumb:** delay each joint by 1 to 3 frames at 24 fps, about 40 to 125 ms. This tail uses 62 ms.

**Prompt phrase:**

```text
Animate the tail with successive breaking of joints: the base leads, and each joint repeats the same bend about 60ms after the one before, so a wave travels to the tip. The tip should drag, then whip through.
```

**Neighboring words:** *drag* (a part trailing behind), *follow-through* (movement that carries on after the stop), *overlapping action* (parts moving at different times)

<sub>[Example source](examples/animation-principles/successive-breaking-of-joints.tsx)</sub>

## Line boil

![A bear in a red sweater holding tea. Bad: the drawing is completely frozen. Good: the outlines wobble slightly, as if redrawn by hand.](images/animation-principles/line-boil.gif)

**Look at:** the outline of the sweater and the window. The bear does the same thing on both sides, which is one blink.

**What it is:** The slight wobble you get when a still drawing is traced several times and the tracings are played in a loop.

**When to use it:** Use it to keep a hand-drawn scene alive while nothing moves. Skip it next to long text, where constant wobble is tiring, and turn it off for people who ask for reduced motion.

**Typical value:**

- **Sourced:** one published tutorial cycles four traced frames ([PremiumBeat](https://www.premiumbeat.com/blog/how-to-create-line-boil-animations)).
- **Rule of thumb:** show each tracing for 80 to 170 ms. This example uses 125 ms, or 8 drawings per second.

**Prompt phrase:**

```text
Add line boil to the held illustration: cycle 4 slightly different tracings at 8 drawings per second, with outlines shifting 2 to 4 px. The pose stays still; only the linework breathes.
```

**Neighboring words:** *on threes* (one drawing for every three film frames), *moving hold* (a pose that drifts slightly), *wiggle* (smooth random movement of the whole object)

<sub>[Example source](examples/animation-principles/line-boil.tsx)</sub>

<!-- pairs:start -->
## Squash and stretch

![A jelly slime hops across a kitchen shelf. Bad: A hard ball that keeps its shape. Good: Flat on impact, long in flight.](images/animation-principles/squash-and-stretch.gif)

**Look at:** the slime's shape at the floor and in the middle of the jump.

**What it is:** Flattening a body when it hits something and lengthening it when it moves fast, with the same volume.

**When to use it:** Use it for soft, living, and playful things. Leave it out for glass and steel.

**Typical value:**

- **Rule of thumb:** 10 to 20% for small touches, 30 to 50% for cartoons. If it gets 1.25 times taller, make it 0.8 times as wide.

**Prompt phrase:**

```text
Squash the slime to 130% width and 70% height on landing, stretch it to 85% × 118% in flight, and keep the volume.
```

**Neighboring words:** *volume preservation* (same size overall), *smear* (the extreme version), *overshoot* (going past the goal)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Anticipation

![A cat jumps onto a shelf. Bad: He jumps out of nowhere. Good: Crouches first, so you expect the jump.](images/animation-principles/anticipation.gif)

**Look at:** the short moment before the jump.

**What it is:** A small move in the opposite direction before the main move.

**When to use it:** Use it before jumps, throws, hits, and fast exits. In interfaces keep it tiny.

**Typical value:**

- **Rule of thumb:** 100 to 200 ms and 10 to 20% of the main move in cartoons. The faster the action, the longer the preparation.

**Prompt phrase:**

```text
Before the jump, let the cat crouch down for 220 ms and lean back 8 degrees, then launch in 3 frames.
```

**Neighboring words:** *wind-up* (the game word), *telegraph* (a warning to the player), *back easing* (the curve for it)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Follow-through

![A skater brakes hard. Bad: The scarf stops with the body. Good: The scarf swings on after the stop.](images/animation-principles/follow-through.gif)

**Look at:** the scarf after the skater stops.

**What it is:** Loose parts keep moving after the main body has stopped.

**When to use it:** Use it for hair, cloth, tails, and in interfaces for badges and lines on a moving card.

**Typical value:**

- **Rule of thumb:** loose parts settle 200 to 500 ms after the body, with 1 or 2 swings.

**Prompt phrase:**

```text
When the body stops, let the scarf swing forward 40 degrees and settle over 500 ms with two smaller swings.
```

**Neighboring words:** *overlapping action* (parts start and stop at different times), *drag* (parts lag behind), *secondary motion* (the game word)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Arc

![A robot arm waves a flag from left to right. Bad: The hand travels in a straight line. Good: The hand swings in a curve.](images/animation-principles/arcs.gif)

**Look at:** the dotted path of the hand.

**What it is:** The curved path that most natural movement follows, because limbs turn around joints.

**When to use it:** Use it for arms, heads, throws, and for cards that fly across the screen.

**Typical value:**

- **Rule of thumb:** bend the path by 10 to 25% of its length. Machines may move in straight lines on purpose.

**Prompt phrase:**

```text
Move the hand along an arc that rises 60 px in the middle, never in a straight line between the two poses.
```

**Neighboring words:** *motion path* (the route of a move), *spacing* (how far apart the steps are), *axis easing* (an easy way to bend a path)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Secondary action

![A man walks home with a balloon. Bad: He only walks. Good: He walks, and his mood shows.](images/animation-principles/secondary-action.gif)

**Look at:** the head, the free arm, and the notes.

**What it is:** A second, smaller action that supports the main one and tells more about it.

**When to use it:** Use it to show mood or character. If it draws more attention than the main action, remove it.

**Typical value:**

- **Rule of thumb:** one per character, smaller and slower than the main action.

**Prompt phrase:**

```text
While he walks, let him whistle and swing his keys around one finger. Keep the walk the clearest motion.
```

**Neighboring words:** *follow-through* (parts moved by physics, not by will), *character acting* (showing thoughts through motion), *staging* (making the main thing clear)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Timing and weight

![A paper bag and an iron safe drop from a crane. Bad: Both boxes fall alike: same weight. Good: Fast heavy hit, slow drifting fall.](images/animation-principles/timing-and-weight.gif)

**Look at:** when each of them lands and what the floor does.

**What it is:** Using speed and pauses to show how heavy something is.

**When to use it:** Use it to make anything feel light or heavy, from game props to cards.

**Typical value:**

- **Rule of thumb:** heavy: fast fall, short bounce under 5%, shaking floor. Light: 2 to 3 times longer, swinging sideways, no shaking.

**Prompt phrase:**

```text
Let the safe drop in 8 frames, crack the floor, and shake the camera 6 px for 150 ms. Let the paper bag sway down over 1.4 s.
```

**Neighboring words:** *spacing* (distance between frames), *impact* (the hit), *hit stop* (freezing the picture for a moment)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Staging

![A magician pulls a rabbit out of a hat. Bad: Five things move: where to look?. Good: The rest holds still for one action.](images/animation-principles/staging.gif)

**Look at:** where your eyes go in the first second.

**What it is:** Arranging a scene so one idea is clear at a time.

**When to use it:** Use it for every scene and every screen change. Move one important thing, then the next.

**Typical value:**

- **Rule of thumb:** one main action at a time. Pause or slow the rest by at least 70% while it happens.

**Prompt phrase:**

```text
While the rabbit appears, freeze the birds, curtains, and lights, and dim the stage by 30%, so only the hat moves.
```

**Neighboring words:** *focal point* (where the eye goes), *choreography* (the order of moves), *silhouette* (clear shape against the background)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Exaggeration

![An owl sees the price of a coffee. Bad: Correct and boring surprise. Good: Eyes jump out: you feel it.](images/animation-principles/exaggeration.gif)

**Look at:** the owl's eyes and feathers.

**What it is:** Pushing a pose or a motion past reality, so the feeling is clear at once.

**When to use it:** Use it in characters, stickers, and big moments. In interfaces push only by a few percent.

**Typical value:**

- **Rule of thumb:** push the key pose until it looks wrong, then go back by about a third.

**Prompt phrase:**

```text
Exaggerate the owl's surprise: eyes 180% for 4 frames, feathers up, body stretched 25%, then settle at 120%.
```

**Neighboring words:** *key pose* (the most telling moment), *squash and stretch* (a tool for it), *caricature* (the drawn version)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Overlapping action

![A dog shakes itself dry. Bad: Everything starts and stops together. Good: Head, ears, body, and tail take turns.](images/animation-principles/overlapping-action.gif)

**Look at:** the ears and the tail compared with the head.

**What it is:** Different parts of a body start and stop at different moments.

**When to use it:** Use it for bodies, machines with many parts, and groups of interface elements.

**Typical value:**

- **Rule of thumb:** shift the parts by 40 to 100 ms each, starting with the part that leads the motion.

**Prompt phrase:**

```text
Let the shake start at the nose and travel back: head, then ears 60 ms later, body 90 ms later, tail 180 ms later.
```

**Neighboring words:** *offset* (the shift in time), *stagger* (the same for lists), *successive breaking of joints* (the same for a limb)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Pose to pose

![A conductor directs an orchestra. Bad: Evenly mixed: no clear pose. Good: Strong poses held, quick changes.](images/animation-principles/pose-to-pose.gif)

**Look at:** how long each arm position can be seen.

**What it is:** Planning the few most important poses first and then the movement between them.

**When to use it:** Use it for characters, logos, and explainer scenes. Its opposite, straight ahead, suits fire and water.

**Typical value:**

- **Rule of thumb:** hold each main pose 6 to 12 frames, change within 3 to 5 frames.

**Prompt phrase:**

```text
Animate pose to pose with 4 strong key poses. Hold each for 400 ms and move between them in 160 ms.
```

**Neighboring words:** *key pose* (the main moments), *in-betweens* (the frames between), *straight ahead* (drawing frame after frame)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Moving hold

![A dragon waits in a quest screen. Bad: Frozen: looks like a crash. Good: Breathes, blinks, sways a little.](images/animation-principles/moving-hold.gif)

**Look at:** the dragon's chest, eyes, and tail.

**What it is:** Keeping something almost still but alive, with tiny ongoing movement.

**When to use it:** Use it for waiting characters, posters, and pauses in explainers.

**Typical value:**

- **Rule of thumb:** 1 to 3% size change over 2 to 4 s, one blink every 3 to 6 s, and different rhythms for each part.

**Prompt phrase:**

```text
While waiting, let the dragon breathe (chest +3% over 3 s), blink once, and curl the tail tip slowly.
```

**Neighboring words:** *idle animation* (the game word), *hold* (without any motion), *breathing loop* (the simplest kind)

<sub>[Example source](examples/animation-principles.pairs)</sub>

## Smear frame

![A paddle hits a ping-pong ball. Bad: The paddle jumps from A to B. Good: One stretched frame joins A and B.](images/animation-principles/smear-frame.gif)

**Look at:** the paddle during the hit. Pause the picture to see it.

**What it is:** A drawing stretched along the path to show very fast motion.

**When to use it:** Use it for hits, turns, and fast moves of only 1 to 3 frames.

**Typical value:**

- **Rule of thumb:** 1 or 2 frames long, stretched over 60 to 100% of the distance.

**Prompt phrase:**

```text
Use one smear frame for the hit: stretch the paddle along its arc, about 80% of the way, then show it clean again.
```

**Neighboring words:** *motion blur* (the camera's version), *multiples* (several copies in one frame), *shutter angle* (how much blur)

<sub>[Example source](examples/animation-principles.pairs)</sub>
<!-- pairs:end -->
