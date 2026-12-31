<!-- status: samples -->
# Springs

## Damping ratio

![A payment confirmation card pops in on a spring. Bad: it keeps growing and shrinking for over a second. Good: it overshoots once and settles.](images/springs/damping-ratio.gif)

**Look at:** how many times the card passes its final size. The curve below each panel counts them for you.

**What it is:** How quickly a spring stops bouncing: near 0 it wobbles for a long time, and at 1 it settles with no bounce at all.

**When to use it:** Set it whenever you ask for a spring, because “springy” alone could mean any amount of bounce. Go lower for playful moments and use 1 for everyday UI.

**Typical value:**

- **Sourced:** Jetpack Compose names four presets: 0.2 high bounce, 0.5 medium, 0.75 low, and 1 none, which is its default ([Compose source](https://github.com/androidx/androidx/blob/androidx-main/compose/animation/animation-core/src/commonMain/kotlin/androidx/compose/animation/core/VectorizedAnimationSpec.kt)).
- **Sourced:** Remotion takes `damping` instead of a ratio, with defaults of damping 10, stiffness 100, and mass 1 ([Remotion, spring()](https://www.remotion.dev/docs/spring)). Convert with ratio = damping ÷ (2 × √(stiffness × mass)), so its default ratio is 0.5.

**Prompt phrase:**

```text
Pop the confirmation card in on a spring with a damping ratio of 0.6, so it overshoots once, slightly, and then settles. No repeated wobble.
```

**Neighboring words:** *stiffness* (how hard a spring pulls), *critically damped* (as fast as possible with no bounce), *overshoot*

<sub>[Example source](examples/springs/damping-ratio.tsx)</sub>

## Velocity handoff

![A finger flicks a sheet upward in a maps app. Bad: the sheet almost stops when the finger lifts, then speeds up again. Good: it carries on at the finger's speed.](images/springs/velocity-handoff.gif)

**Look at:** the instant the finger lifts. The curve below shows a kink on the left and none on the right.

**What it is:** Starting an animation at the exact speed the finger had when it let go, so the motion never breaks.

**When to use it:** Use it for anything people drag, flick, or swipe: sheets, cards, carousels, and maps. It also applies when a tap interrupts an animation that's still running.

**Typical value:**

- **Sourced:** Compose carries on from the current value and velocity when a new animation interrupts an old one, and recommends setting `initialVelocity` right after a fling ([Compose source](https://github.com/androidx/androidx/blob/androidx-main/compose/animation/animation-core/src/commonMain/kotlin/androidx/compose/animation/core/Animatable.kt)).
- **Rule of thumb:** use a damping ratio of 0.8 to 1 so the carried speed doesn't turn into wobble.

**Prompt phrase:**

```text
On release, hand the gesture's velocity to the spring as its initial velocity, damping ratio 0.86. No hitch when the finger lifts, and let me grab the sheet again mid-flight.
```

**Neighboring words:** *interruptible* (can be grabbed mid-motion), *rubber-banding* (resistance past an edge), *projection* (guessing where a flick will land)

<sub>[Example source](examples/springs/velocity-handoff.tsx)</sub>
