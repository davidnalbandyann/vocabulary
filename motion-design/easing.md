<!-- status: done -->
# Easing

## Ease-out

![A shopping bag panel slides in twice, at real speed and then quarter speed. Bad: it starts slowly and stops abruptly. Good: it starts fast and settles gently.](images/easing/ease-out.gif)

**Look at:** the last moment before the panel stops. The left one hits its edge at full speed; the right one glides into place.

**What it is:** Motion that starts fast and slows down as it arrives.

**When to use it:** Use it for anything entering the screen or answering a tap, because it responds at once. For things leaving the screen, use its opposite, ease-in.

**Typical value:**

- **Sourced:** the CSS keyword `ease-out` equals `cubic-bezier(0, 0, 0.58, 1)` ([CSS Easing Functions](https://www.w3.org/TR/css-easing-1/)).
- **Sourced:** the stronger curve in this example is `cubic-bezier(0, 0, 0.2, 1)`, from [Material's motion tokens](https://github.com/material-components/material-web/blob/main/tokens/versions/v0_192/_md-sys-motion.scss).
- **Rule of thumb:** 200 to 400 ms for panels and dialogs.

**Prompt phrase:**

```text
Slide the bag panel in from the right over 400ms with a strong ease-out, cubic-bezier(0, 0,
0.2, 1). It should move the moment I tap and settle softly.
```

**Neighboring words:** *attack* (how suddenly motion starts), *settle* (the quiet end of a move), *deceleration curve*

<sub>[Example source](examples/easing/ease-out.tsx)</sub>

<!-- pairs:start -->
## Ease-in

![A finished task card leaves the screen. Bad: Ease-out exit: hesitates at the edge. Good: Ease-in exit: speeds up and is gone.](images/easing/ease-in.gif)

**Look at:** the card near the right edge. The left one slows down there although it's leaving.

**What it is:** Motion that starts slowly and keeps getting faster.

**When to use it:** Use it for things leaving the screen and for things that fall.

**Typical value:**

- **Sourced:** Material uses its accelerate curves for things that leave the screen, such as cubic-bezier(0.3, 0, 1, 1) ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** 150 to 250 ms, shorter than the entrance.

**Prompt phrase:**

```text
When the task is done, slide the card out to the right in 220 ms with ease-in,
cubic-bezier(0.4, 0, 1, 1). No slowing down at the edge.
```

**Neighboring words:** *accelerate* (another name), *ease-out* (the opposite, for entrances), *exit* (leaving the screen)

<sub>[Example source](examples/easing.pairs)</sub>

## Ease-in-out

![A cable car travels between two stations. Bad: Linear: a machine, no weight. Good: Slow, fast, slow: it has weight.](images/easing/ease-in-out.gif)

**Look at:** the first and the last moment of the ride. The left car starts and stops without any effort.

**What it is:** Motion that starts gently, is fastest in the middle, and ends gently.

**When to use it:** Use it for things that move from one visible place to another, and for camera moves.

**Typical value:**

- **Sourced:** the CSS keyword is cubic-bezier(0.42, 0, 0.58, 1) ([MDN, easing-function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)).
- **Rule of thumb:** 300 to 500 ms in interfaces, 1 to 3 s for a camera.

**Prompt phrase:**

```text
Move the card from the list to the header in 400 ms with a strong ease-in-out,
cubic-bezier(0.45, 0, 0.15, 1).
```

**Neighboring words:** *S-curve* (its shape in the graph), *slow in and slow out* (the animator's words), *standard easing* (Material's word)

<sub>[Example source](examples/easing.pairs)</sub>

## Linear motion

![A record on a turntable, looping. Bad: Eased spin: it lurches every turn. Good: Constant speed: smooth forever.](images/easing/linear-motion.gif)

**Look at:** the label in the middle. On the left it slows and jumps once per turn.

**What it is:** Motion at one constant speed.

**When to use it:** Use it for endless movement: spinners, records, scrolling tickers, clouds. Avoid it for things that start and stop.

**Typical value:**

- **Rule of thumb:** loaders 0.8 to 1.2 s per turn. The last frame must lead into the first.

**Prompt phrase:**

```text
Rotate the record endlessly with linear easing, one turn every 1.8 s, with no pause at the
loop point.
```

**Neighboring words:** *constant velocity* (another name), *seamless loop* (no visible seam), *easing* (what's missing on purpose)

<sub>[Example source](examples/easing.pairs)</sub>

## Overshoot easing

![Reaction badges pop up on a photo. Bad: Stops dead at full size. Good: Goes 12% past, then settles.](images/easing/overshoot.gif)

**Look at:** the size of each badge just before it stops.

**What it is:** Moving a little past the goal and then coming back.

**When to use it:** Use it for playful, light things: badges, likes, stickers. Avoid it for fades, colors, large panels, and serious tools.

**Typical value:**

- **Sourced:** a cubic-bezier may leave the 0 to 1 range vertically, and that makes the overshoot ([MDN, easing-function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)).
- **Rule of thumb:** 5 to 12% for interfaces, 15 to 30% for cartoons. The return is slower than the hit.

**Prompt phrase:**

```text
Pop the badges in from scale 0 to 1 in 380 ms with overshoot, cubic-bezier(0.34, 1.56, 0.64,
1), 90 ms apart.
```

**Neighboring words:** *back easing* (the usual curve name), *spring* (overshoot from physics), *settle* (coming to rest)

<sub>[Example source](examples/easing.pairs)</sub>

## Bounce easing

![A rubber ball falls on a stage. Bad: The ball lands like a feather. Good: Each bounce lower, shorter, sharp at the floor.](images/easing/bounce-easing.gif)

**Look at:** the moments at the floor. The bounce turns around at full speed, never slowly.

**What it is:** An ending in which something hits a surface and springs up a few times, each time less.

**When to use it:** Use it for objects that really hit something. Almost never for menus and panels.

**Typical value:**

- **Rule of thumb:** each bounce reaches 25 to 50% of the last height, with 3 or 4 bounces. The time per bounce shrinks with the square root of the height.

**Prompt phrase:**

```text
Let the ball fall from 180 px with gravity easing and bounce 3 times, each at 36% of the
last height, with sharp contact and slow tops.
```

**Neighboring words:** *coefficient of restitution* (how much bounce is left), *gravity* (what shapes the arcs), *linear()* (the CSS way to write it)

<sub>[Example source](examples/easing.pairs)</sub>

## Stepped easing

![A sprite sheet of a running fox shown through a window. Bad: Smooth slide: sprite sheet smears by. Good: 8 steps: each picture holds still.](images/easing/stepped-easing.gif)

**Look at:** the window. On the left you see the sheet slide, on the right a fox runs.

**What it is:** Motion that jumps from value to value in a fixed number of steps.

**When to use it:** Use it for sprite sheets, typing effects, clocks, and a handmade look.

**Typical value:**

- **Sourced:** in CSS it's steps(n, position), where the position says at which end the jump happens ([MDN, steps()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps)).
- **Rule of thumb:** 8 to 12 steps per second for a hand-drawn look, one step per second for a clock hand.

**Prompt phrase:**

```text
Play the 8-frame sprite sheet with steps(8) over 0.8 s, looping, so each frame holds for 100
ms.
```

**Neighboring words:** *sprite sheet* (frames side by side in one picture), *frame hold* (staying on a picture), *on twos* (12 drawings per second)

<sub>[Example source](examples/easing.pairs)</sub>

## Hold keyframe

![Destinations change on a departure sign. Bad: Words never rest: hard to read. Good: Slide, hold 700 ms, slide.](images/easing/hold-keyframe.gif)

**Look at:** how long each word stands completely still.

**What it is:** A keyframe that keeps its value until the next one, so that things rest.

**When to use it:** Use it for words, numbers, and poses people must read.

**Typical value:**

- **Rule of thumb:** hold a word for at least 600 to 800 ms, and add about 200 ms per further word.

**Prompt phrase:**

```text
Change the destination every 1.1 s: 250 ms slide with ease-in-out, then hold completely
still for 850 ms.
```

**Neighboring words:** *beat* (a moment of rest), *hold frame* (staying on one picture), *moving hold* (almost still, but alive)

<sub>[Example source](examples/easing.pairs)</sub>

## Speed ramp

![A skateboarder jumps over a fire hydrant. Bad: One speed: nothing stands out. Good: Fast, slow at the peak, fast.](images/easing/speed-ramp.gif)

**Look at:** the moment at the top of the jump.

**What it is:** Changing the playback speed inside one shot, usually slowing down at the best moment.

**When to use it:** Use it for sport, product shots, and trailers.

**Typical value:**

- **Rule of thumb:** 200 to 400% speed on the way in, 20 to 40% at the peak, over 6 to 12 frames of easing between them.

**Prompt phrase:**

```text
Ramp the shot: 300% speed up to the jump, ease to 25% at the peak for 1 s, then snap back to
300%.
```

**Neighboring words:** *time remapping* (the tool's name), *slow motion* (without the change), *bullet time* (time stops, the camera moves)

<sub>[Example source](examples/easing.pairs)</sub>

## Decay

![A list of tapes flicked with a finger. Bad: Let go and it stops at once. Good: Glides on and slowly runs out.](images/easing/momentum-decay.gif)

**Look at:** what happens after the finger leaves.

**What it is:** Motion that keeps the speed it had and loses a fixed share of it every moment.

**When to use it:** Use it for scrolling, throwing, and spinning by hand.

**Typical value:**

- **Rule of thumb:** keep about 95% of the speed per 16 ms frame, and stop below 0.5 px per frame.

**Prompt phrase:**

```text
On release, keep the finger's speed and let it decay exponentially, 0.95 per frame, until it
stops. A touch stops it at once.
```

**Neighboring words:** *inertia* (another name), *friction* (what takes the speed away), *velocity handoff* (passing the speed from finger to motion)

<sub>[Example source](examples/easing.pairs)</sub>

## Exponential zoom

![Zooming into a map from the coast to one house. Bad: Linear zoom: rushes, then crawls. Good: Exponential zoom: steady dive.](images/easing/exponential-zoom.gif)

**Look at:** the speed at the start and at the end. The left one races, then almost stops.

**What it is:** Zooming by multiplying the size by the same factor every moment.

**When to use it:** Use it for every zoom over more than about 3 times, such as maps, canvases, and picture viewers.

**Typical value:**

- **Rule of thumb:** about 2 to 4 times per second feels calm. Ease the exponent, not the size.

**Prompt phrase:**

```text
Interpolate the zoom in log space: scale = start * (end / start) ^ t, with ease-in-out on t.
```

**Neighboring words:** *log-space interpolation* (another name), *Zeno zoom* (a zoom without an end), *scale* (the size factor)

<sub>[Example source](examples/easing.pairs)</sub>

## Spatial and effects easing

![A play button turns on. Bad: Overshoot on color: a flash of light. Good: Bounce the size, fade the color plainly.](images/easing/effects-easing.gif)

**Look at:** the color at the end of the change. The left one gets too bright and comes back.

**What it is:** Using springy curves only for position, size, and rotation, and calm curves for color and opacity.

**When to use it:** Use it whenever several properties change at once.

**Typical value:**

- **Sourced:** Material has separate springs for movement (damping 0.9, a tiny overshoot) and for color and opacity (damping 1, none) ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** movement 300 to 500 ms with a small overshoot, color 100 to 200 ms with ease-out.

**Prompt phrase:**

```text
Animate scale with a spring (stiffness 400, damping 18), but color and opacity with a 150 ms
ease-out and no overshoot.
```

**Neighboring words:** *overshoot* (going past the goal), *clamping* (cutting values at the limit), *property* (one thing that changes)

<sub>[Example source](examples/easing.pairs)</sub>

## Separate axis easing

![A star flies from a book into the collection. Bad: Same ease on x and y: a straight line. Good: Different eases: it flies in a curve.](images/easing/axis-easing.gif)

**Look at:** the dots the star leaves behind.

**What it is:** Giving the sideways and the up-and-down part of a move different curves, so the path bends.

**When to use it:** Use it for things that fly to a cart, a folder, or a counter.

**Typical value:**

- **Rule of thumb:** ease-out on one axis and ease-in on the other. The path stays short and free of loops.

**Prompt phrase:**

```text
Fly the star to the counter in 600 ms with ease-in on x and ease-out on y, so it rises first
and then swings over.
```

**Neighboring words:** *arc* (the animator's word), *motion path* (a drawn route), *arc motion* (Material's name for it)

<sub>[Example source](examples/easing.pairs)</sub>

## Velocity continuity

![A bird flies past three towers. Bad: Eases at every point: stop and go. Good: Eases only at the ends: one flow.](images/easing/velocity-continuity.gif)

**Look at:** the bird at the towers. The left one brakes at each of them.

**What it is:** Passing through the points in the middle of a path without losing speed.

**When to use it:** Use it for paths with more than two points: flights, tours, camera moves.

**Typical value:**

- **Rule of thumb:** ease only the first and the last point. Let the tool place the middle ones in time.

**Prompt phrase:**

```text
Move the bird along the whole path as one animation, with ease-in-out only at the start and
end. No easing at the middle points.
```

**Neighboring words:** *roving keyframes* (After Effects' tool for it), *motion path* (the route), *keyframe velocity* (the speed at a point)

<sub>[Example source](examples/easing.pairs)</sub>

## Asymmetric easing

![A photo opens to full size after a tap. Bad: Even S-curve: slow to react. Good: Quick start, long soft landing.](images/easing/asymmetric-easing.gif)

**Look at:** the first moments after the tap. The right one is already large while the left one still waits.

**What it is:** A curve whose fast part comes early, so most of the way is done in the first third.

**When to use it:** Use it for almost every answer to a tap.

**Typical value:**

- **Sourced:** Carbon also uses different curves for entering, leaving, and staying ([IBM Carbon, Motion](https://carbondesignsystem.com/elements/motion/overview/)).
- **Rule of thumb:** about 80% of the way in the first 35% of the time, such as cubic-bezier(0.2, 0, 0, 1).

**Prompt phrase:**

```text
Open the photo in 450 ms with cubic-bezier(0.2, 0, 0, 1): instant response, long soft
landing.
```

**Neighboring words:** *emphasized easing* (Material's name), *front-loaded* (most happens early), *S-curve* (the even version)

<sub>[Example source](examples/easing.pairs)</sub>

## Gravity easing

![A juggler throws three balls. Bad: Constant speed: like on a string. Good: Rises slower, hangs, falls faster.](images/easing/gravity-easing.gif)

**Look at:** the top of the path. The right balls almost stand still there.

**What it is:** Motion in which up is slowing down and down is speeding up, just as in a real throw.

**When to use it:** Use it for jumps, throws, drops, and particles.

**Typical value:**

- **Rule of thumb:** height changes with the square of time. A throw of 1 m takes about 0.9 s from hand to hand.

**Prompt phrase:**

```text
Animate the throw with ease-out quad on the way up and ease-in quad on the way down, and
constant sideways speed.
```

**Neighboring words:** *parabola* (the shape of the path), *hang time* (the pause at the top), *ballistic motion* (only gravity acts)

<sub>[Example source](examples/easing.pairs)</sub>
<!-- pairs:end -->
