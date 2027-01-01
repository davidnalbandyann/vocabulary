<!-- status: done -->
# Remotion terms

<!-- pairs:start -->
## useCurrentFrame

![Rendering a clock hand, picture by picture. Bad: Runs on the clock: frames come out wrong. Good: Each picture follows from its number.](images/remotion-terms/use-current-frame.gif)

**Look at:** the hand. Its position should fit the frame number.

**What it is:** The Remotion hook that tells a component which frame it has to draw.

**When to use it:** Use it for every movement. CSS transitions, timers, and Math.random() don't fit, because frames are rendered in any order.

**Typical value:**

- **Sourced:** animations must be driven by useCurrentFrame(), otherwise they flicker during rendering ([Remotion, Flickering](https://www.remotion.dev/docs/flickering)).
- **Rule of thumb:** seconds = frame / fps. Never write durations as bare frame numbers.

**Prompt phrase:**

```text
Drive every animation from useCurrentFrame() and fps. No CSS transitions, no setTimeout, no
Math.random().
```

**Neighboring words:** *deterministic* (same input, same picture), *random()* (Remotion's repeatable random numbers), *fps* (frames per second)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## interpolate and clamp

![A battery is charged. Bad: No clamp: the bar leaves its track. Good: extrapolateRight: "clamp" stops it.](images/remotion-terms/interpolate-clamp.gif)

**Look at:** what happens after 100%.

**What it is:** interpolate() turns a frame number into a value. Clamping keeps that value inside its range.

**When to use it:** Use it for opacity, size, and position whenever the movement should stop.

**Typical value:**

- **Sourced:** outside the input range the value simply goes on (extend), unless you set extrapolateLeft and extrapolateRight to clamp ([Remotion, interpolate()](https://www.remotion.dev/docs/interpolate)).
- **Rule of thumb:** clamp both sides as a habit. Leave extend only for endless movement.

**Prompt phrase:**

```text
Use interpolate(frame, [0, 30], [0, 100], { extrapolateLeft: "clamp", extrapolateRight:
"clamp" }).
```

**Neighboring words:** *extrapolation* (values outside the range), *easing* (the option for the curve), *input range* (from which frame to which)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## Sequence

![Three titles of a cooking video. Bad: Three titles start at frame 0 together. Good: Each Sequence starts at its own time.](images/remotion-terms/sequence.gif)

**Look at:** the timeline at the bottom.

**What it is:** A Remotion component that shifts its content in time, so inside it the frame count starts at 0 again.

**When to use it:** Use it for scenes, titles, and sounds with their own start.

**Typical value:**

- **Sourced:** useCurrentFrame() inside a Sequence gives the frame relative to its start ([Remotion, Sequence](https://www.remotion.dev/docs/sequence)).
- **Rule of thumb:** write from and durationInFrames as seconds × fps. Use Series for scenes that follow each other.

**Prompt phrase:**

```text
Put each title in a <Sequence from={i * 1 * fps} durationInFrames={1 * fps}>, with its
animation starting at local frame 0.
```

**Neighboring words:** *Series* (one scene after the other), *offset* (shift in time), *premounting* (loading a scene before it's shown)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## Series and overlap

![Two shots of a travel film. Bad: Scenes follow with a black gap. Good: The second scene starts under the first.](images/remotion-terms/transition-series.gif)

**Look at:** the timeline and the moment of the change.

**What it is:** Letting two scenes run at the same time for some frames, so a transition can join them.

**When to use it:** Use it for every fade, slide, or wipe between scenes.

**Typical value:**

- **Sourced:** TransitionSeries does this in Remotion, and the total gets shorter by the length of the transition ([Remotion, TransitionSeries](https://www.remotion.dev/docs/transitions/transitionseries)).
- **Rule of thumb:** overlap by 10 to 20 frames at 30 fps.

**Prompt phrase:**

```text
Use <TransitionSeries> with two 60-frame scenes and a 15-frame fade, so the total is 105
frames, not 120.
```

**Neighboring words:** *cross-fade* (the simplest transition), *handles* (extra footage for the overlap), *total duration* (sum minus overlaps)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## Seeded random

![A night sky above a tent. Bad: Math.random(): stars jump every frame. Good: random(seed): each star keeps its place.](images/remotion-terms/seeded-random.gif)

**Look at:** the stars.

**What it is:** Random numbers that come out the same each time for the same key.

**When to use it:** Use it for scattered things, noise, and wobble in every rendered video.

**Typical value:**

- **Sourced:** Remotion offers random(seed), because Math.random() gives different values in each render tab ([Remotion, Using randomness](https://www.remotion.dev/docs/using-randomness)).
- **Rule of thumb:** build the key from the item's number, never from the frame, unless it should flicker.

**Prompt phrase:**

```text
Place the stars with random(`x-${i}`) and random(`y-${i}`), so they stay the same in every
frame.
```

**Neighboring words:** *deterministic rendering* (same input, same picture), *noise* (smooth randomness), *seed* (the starting key)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## Loop point

![A water wheel in an endless clip. Bad: Last picture ≠ first: it jumps. Good: Ends exactly where it began.](images/remotion-terms/seamless-loop.gif)

**Look at:** the wheel at the moment the clip starts again.

**What it is:** The place where a clip starts again. It's invisible if the end leads into the beginning.

**When to use it:** Use it for GIFs, backgrounds, and short videos that repeat.

**Typical value:**

- **Rule of thumb:** use whole turns only: angle = 360° × n × frame / total. The frame after the last one must equal frame 0.

**Prompt phrase:**

```text
Make the loop seamless: rotate by exactly 90 degrees for the 4-fold wheel, linear, and don't
render the duplicate last frame.
```

**Neighboring words:** *cycle* (one round), *ping-pong loop* (forward and back), *periodic function* (a curve that repeats, such as sine)

<sub>[Example source](examples/remotion-terms.pairs)</sub>

## Delay render

![The first frames of a rendered film title. Bad: Photo and font missing in some frames. Good: Waits until everything is loaded.](images/remotion-terms/delay-render.gif)

**Look at:** the first pictures on the left.

**What it is:** Telling the renderer to wait until fonts, pictures, or data have arrived.

**When to use it:** Use it for fetched data and custom fonts. Remotion's own Img and Video components already wait.

**Typical value:**

- **Sourced:** delayRender() returns a handle, and continueRender(handle) lets the screenshot go on ([Remotion, delayRender()](https://www.remotion.dev/docs/delay-render)).
- **Rule of thumb:** always give it a label, and call continueRender in both the success and the error case.

**Prompt phrase:**

```text
Wrap the data loading in delayRender("weather data") and continueRender, and use <Img>
instead of <img>.
```

**Neighboring words:** *flickering* (what happens without it), *asset* (a file the video needs), *timeout* (how long it waits)

<sub>[Example source](examples/remotion-terms.pairs)</sub>
<!-- pairs:end -->
