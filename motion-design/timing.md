<!-- status: done -->
# Timing

<!-- pairs:start -->
## Duration by distance

![Three darts fly to three boards at different distances. Bad: Same 300 ms for short and long way. Good: Longer way, a bit more time.](images/timing/duration-by-distance.gif)

**Look at:** the speed of the third dart. On the left it's a blur.

**What it is:** Giving longer moves more time, but not in full proportion.

**When to use it:** Use it for lists, maps, and panels where the same kind of move has different lengths.

**Typical value:**

- **Rule of thumb:** 4 times the distance needs about 1.5 to 2 times the duration. Stay between 150 and 500 ms.

**Prompt phrase:**

```text
Scale the duration with the square root of the distance: 150 ms at 50 px, 300 ms at 200 px,
capped at 500 ms.
```

**Neighboring words:** *velocity* (distance per time), *duration token* (a named length of time), *constant velocity* (full proportion, usually too slow)

<sub>[Example source](examples/timing.pairs)</sub>

## Exit faster than enter

![A weather warning appears and is closed. Bad: 800 ms in, 800 ms out. Good: 300 ms in, 150 ms out.](images/timing/exit-faster.gif)

**Look at:** how long you wait after pressing the ×.

**What it is:** Letting things leave in less time than they needed to arrive.

**When to use it:** Use it for dialogs, menus, and messages. What people close has done its job.

**Typical value:**

- **Sourced:** Material's Android motion uses 300 ms for the incoming and 250 ms for the outgoing part of its transitions ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** exits take 50 to 75% of the entrance time.

**Prompt phrase:**

```text
Open the warning in 300 ms with ease-out, and close it in 150 ms with ease-in.
```

**Neighboring words:** *ease-in* (the curve for exits), *asymmetric timing* (another name), *dismissal* (closing by the user)

<sub>[Example source](examples/timing.pairs)</sub>

## Response time limit

![Typing a code on a door keypad. Bad: The key answers after 600 ms. Good: The key answers within 100 ms.](images/timing/response-time.gif)

**Look at:** the time between the finger and the light.

**What it is:** The longest wait after which an answer no longer feels immediate.

**When to use it:** Use it for every tap, key, and drag. Show something at once, even if the result comes later.

**Typical value:**

- **Sourced:** about 0.1 s feels instant, 1 s keeps the flow of thought, and 10 s is the limit for attention ([NN/g, Response Times](https://www.nngroup.com/articles/response-times-3-important-limits/)).
- **Rule of thumb:** first visible reaction within 100 ms, for dragging within one frame.

**Prompt phrase:**

```text
Light up the key within one frame of the touch, even while the door is still checking the
code.
```

**Neighboring words:** *latency* (the delay), *optimistic UI* (showing the result early), *perceived performance* (how fast it feels)

<sub>[Example source](examples/timing.pairs)</sub>

## Reading time

![A caption appears on a museum screen. Bad: 0.7 s for ten words. Good: Stays until you've read it.](images/timing/reading-time.gif)

**Look at:** try to read the whole sentence on each side.

**What it is:** The time a text must stay still so that people can read it calmly.

**When to use it:** Use it for titles, captions, messages, and slides.

**Typical value:**

- **Rule of thumb:** 1 s plus about 0.25 to 0.3 s per word. Read it aloud once at normal speed, and that's the minimum.

**Prompt phrase:**

```text
Keep each caption on screen for 1 s + 0.28 s per word, fully still, before the next one
fades in.
```

**Neighboring words:** *dwell time* (time on screen), *hold* (standing still), *title safe* (where text may stand)

<sub>[Example source](examples/timing.pairs)</sub>

## On twos

![A paper-cut witch flies past the moon. Bad: 25 drawings per second: slippery. Good: 12 drawings per second: handmade.](images/timing/on-twos.gif)

**Look at:** the edges of the cloak.

**What it is:** Showing each drawing for two frames, so 12 drawings make one second at 24 fps.

**When to use it:** Use it for a hand-drawn or stop-motion look. Move the camera and the background smoothly.

**Typical value:**

- **Rule of thumb:** twos for normal action, ones for very fast moves, threes or fours for calm or stylized scenes.

**Prompt phrase:**

```text
Animate the witch on twos (12 drawings per second at 24 fps), but keep the camera pan on
ones.
```

**Neighboring words:** *on ones* (a new drawing every frame), *stepped keys* (how software does it), *frame rate* (frames per second)

<sub>[Example source](examples/timing.pairs)</sub>

## Rhythm

![Three posters drop onto a wall. Bad: Tick, tick, tick: like a metronome. Good: Short, short, long: like music.](images/timing/motion-rhythm.gif)

**Look at:** the pauses between the hits.

**What it is:** The pattern of long and short pauses between movements.

**When to use it:** Use it for title sequences, product films, and lists of facts.

**Typical value:**

- **Rule of thumb:** combine at least two lengths, such as 200, 200, and 700 ms. Put the longest pause before the most important hit.

**Prompt phrase:**

```text
Time the three hits in the rhythm short, short, long: at 0.2 s, 0.45 s, and 1.4 s.
```

**Neighboring words:** *beat* (one hit), *syncopation* (a hit off the beat), *cutting to music* (edits on the beat)

<sub>[Example source](examples/timing.pairs)</sub>

## Overlapping start

![A sandwich is put together. Bad: One after another: takes 2.4 seconds. Good: Next one starts at 35%: done in half.](images/timing/timing-overlap.gif)

**Look at:** when the last slice lands.

**What it is:** Starting the next movement before the last one has ended.

**When to use it:** Use it for every sequence. Without it, sequences feel like a slide show.

**Typical value:**

- **Rule of thumb:** start the next part when the last one has done 30 to 60% of its way.

**Prompt phrase:**

```text
Overlap the layers: each one lasts 400 ms and starts 150 ms after the one before.
```

**Neighboring words:** *stagger* (equal delays for similar things), *choreography* (the whole order), *cascade* (a row of overlapping starts)

<sub>[Example source](examples/timing.pairs)</sub>

## Delay before loading

![Search results load quickly three times. Bad: Loader flashes for 260 ms: flicker. Good: Fast result: no loader at all.](images/timing/loader-delay.gif)

**Look at:** the moment after each new word.

**What it is:** Waiting a little before showing a loading sign, because fast answers don't need one.

**When to use it:** Use it for searches, tabs, and buttons that usually answer quickly.

**Typical value:**

- **Rule of thumb:** show the loader only after 300 to 500 ms, and then for at least 500 ms.

**Prompt phrase:**

```text
Delay the spinner by 400 ms. Once shown, keep it for at least 500 ms, so it never flickers.
```

**Neighboring words:** *flicker* (a very short change), *minimum display time* (the second half of the rule), *skeleton screen* (another way to wait)

<sub>[Example source](examples/timing.pairs)</sub>

## Frame-rate independence

![The same race on a 120 Hz and a 30 Hz screen. Bad: Moves per frame: slow phone, slow snail. Good: Moves per second: both arrive together.](images/timing/frame-rate-independence.gif)

**Look at:** the lower snail in each picture.

**What it is:** Calculating motion from the time that has passed, not from the number of frames.

**When to use it:** Use it for every animation written in code.

**Typical value:**

- **Sourced:** requestAnimationFrame hands your function a time stamp for exactly this, and it runs as often as the screen refreshes ([MDN, requestAnimationFrame()](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)).
- **Rule of thumb:** position = start + speed × time. Limit one step to about 50 ms, so a pause doesn't cause a jump.

**Prompt phrase:**

```text
Drive the animation by elapsed time, not by frame count, so it looks the same at 30, 60, and
120 Hz.
```

**Neighboring words:** *delta time* (the time since the last frame), *refresh rate* (pictures per second of a screen), *dropped frame* (one that came too late)

<sub>[Example source](examples/timing.pairs)</sub>

## Reduced motion

![A new room opens in a game menu, with "reduce motion" switched on. Bad: Zoom and spin for everyone. Good: With the setting on: a simple fade.](images/timing/reduced-motion.gif)

**Look at:** how the picture arrives.

**What it is:** A calmer version for people who asked their device for less motion.

**When to use it:** Provide it for every large movement, zoom, spin, and parallax. Motion can make people sick.

**Typical value:**

- **Sourced:** the media query prefers-reduced-motion tells you about the setting ([MDN, prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)). WCAG's strictest level asks that motion started by an interaction can be turned off ([W3C, WCAG 2.2, Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)).
- **Rule of thumb:** replace movement by a fade of 150 to 250 ms. Keep color and opacity changes.

**Prompt phrase:**

```text
Under prefers-reduced-motion: reduce, replace all slides, zooms, and parallax with a 200 ms
cross-fade.
```

**Neighboring words:** *vestibular disorder* (why it matters), *cross-fade* (the calm replacement), *essential motion* (motion that carries the meaning)

<sub>[Example source](examples/timing.pairs)</sub>

## Flash limit

![An alarm in a control room app. Bad: 6 flashes per second (shown dimmed). Good: One soft pulse per second.](images/timing/three-flashes.gif)

**Look at:** how often the red area changes. Look away from the left one if flashing bothers you.

**What it is:** The highest number of flashes per second that is considered safe for people with photosensitive epilepsy.

**When to use it:** Check it for alarms, party effects, glitches, and fast cuts.

**Typical value:**

- **Sourced:** nothing may flash more than three times in any one second, unless the flash is small or weak enough ([W3C, WCAG 2.2, Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)).
- **Rule of thumb:** pulse once per second or slower, with a soft change of brightness.

**Prompt phrase:**

```text
Replace the strobe with one soft pulse per second between two similar reds. Never more than
3 flashes per second.
```

**Neighboring words:** *photosensitivity* (reacting to flashes), *strobe* (fast flashing light), *pulse* (a soft change)

<sub>[Example source](examples/timing.pairs)</sub>
<!-- pairs:end -->
