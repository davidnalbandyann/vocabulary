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

<sub>[Example source](examples/springs/damping-ratio.tsx)</sub>
