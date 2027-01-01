<!-- status: done -->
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

<!-- pairs:start -->
## Critically damped spring

![A payment sheet slides up on a tablet. Bad: Bouncy sheet over a serious form. Good: Fastest arrival without any bounce.](images/springs/critically-damped.gif)

**Look at:** the top edge of the sheet as it arrives.

**What it is:** A spring set so that it reaches its goal as fast as possible without swinging past it.

**When to use it:** Use it for panels, sheets, menus, and everything serious.

**Typical value:**

- **Sourced:** Material's default springs for color and opacity use a damping ratio of 1 ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** damping ratio 1. With mass 1 that means damping = 2 × √stiffness, such as 40 for a stiffness of 400.

**Prompt phrase:**

```text
Open the sheet with a critically damped spring: stiffness 300, damping 35, mass 1. No bounce.
```

**Neighboring words:** *damping ratio* (how much a spring swings), *overdamped* (slower than needed), *underdamped* (bouncy)

<sub>[Example source](examples/springs.pairs)</sub>

## Stiffness

![A row of keys pressed one after the other. Bad: Stiffness 50: the keys feel asleep. Good: Stiffness 700: quick and crisp.](images/springs/spring-stiffness.gif)

**Look at:** how long each key needs to come back up.

**What it is:** How strongly a spring pulls toward its goal.

**When to use it:** Raise it for small, near, often-used things. Lower it for large things that travel far.

**Typical value:**

- **Sourced:** Material uses 1400 for small parts such as switches, 700 for medium ones, and 300 for full screens ([Material Android, Motion](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md)).
- **Rule of thumb:** 4 times the stiffness makes the motion twice as fast.

**Prompt phrase:**

```text
Give the keys a spring with stiffness 600 and damping ratio 0.8, so they come back within about 150 ms.
```

**Neighboring words:** *tension* (another name), *response* (Apple's way to set the speed), *mass* (weight, which slows things down)

<sub>[Example source](examples/springs.pairs)</sub>

## Mass

![A feather and an anvil hang on two springs. Bad: Feather and anvil move the same. Good: The heavy one starts late and swings long.](images/springs/spring-mass.gif)

**Look at:** the right-hand weight, the anvil.

**What it is:** The weight of the thing on the spring. More of it means a slower start and longer swinging.

**When to use it:** Use it to make large things feel heavy next to light ones.

**Typical value:**

- **Rule of thumb:** keep mass at 1 for interfaces and change stiffness instead. Use 2 to 5 for heavy things in illustrations.

**Prompt phrase:**

```text
Give the feather mass 0.4 and the anvil mass 6 with the same spring, stiffness 200, damping 12.
```

**Neighboring words:** *inertia* (what mass causes), *weight* (the animator's word), *stiffness* (the other way to change speed)

<sub>[Example source](examples/springs.pairs)</sub>

## Interruptible animation

![A side menu tapped open and closed again right away. Bad: Second tap ignored: it must finish first. Good: Turns around at once, keeping its speed.](images/springs/interruptible-animation.gif)

**Look at:** what the panel does at the second tap.

**What it is:** A motion that can be stopped or turned around at any moment.

**When to use it:** Use it for everything people open, close, or drag. Blocking motion makes an app feel slow.

**Typical value:**

- **Sourced:** fluid interfaces are described as responsive, interruptible, and redirectable, after Apple's WWDC 2018 talk ([Nathan Gitter, Building Fluid Interfaces](https://medium.com/@nathangitter/building-fluid-interfaces-ios-swift-9732bb934bf5)).
- **Rule of thumb:** react within one frame, start from the current position and speed, never from the end.

**Prompt phrase:**

```text
Make the menu interruptible: a tap during the motion reverses it from its present position and speed, using a spring.
```

**Neighboring words:** *redirectable* (another word), *velocity handoff* (keeping the speed), *input blocking* (the mistake)

<sub>[Example source](examples/springs.pairs)</sub>

## Rubber banding

![A photo list pulled down past its beginning. Bad: Hits a wall: is it frozen?. Good: Gives a little, pulls back harder.](images/springs/rubber-banding.gif)

**Look at:** the space above the first photo while the finger keeps pulling.

**What it is:** Letting content move a bit past its end with growing resistance.

**When to use it:** Use it at the ends of lists, maps, and sliders.

**Typical value:**

- **Rule of thumb:** move about half as far as the finger at first, and never more than about 25% of the screen height. Then spring back in 300 to 400 ms without a bounce.

**Prompt phrase:**

```text
At the list's edge, let it follow the finger with growing resistance up to 80 px, then spring back, critically damped.
```

**Neighboring words:** *overscroll* (scrolling past the end), *elastic edge* (another name), *hard stop* (the version without it)

<sub>[Example source](examples/springs.pairs)</sub>

## Snap point

![A row of poster cards flicked sideways. Bad: Stops between two cards. Good: Glides to the nearest card.](images/springs/snap-points.gif)

**Look at:** where the row comes to rest.

**What it is:** A place where a moving thing likes to stop.

**When to use it:** Use it for carousels, pickers, sheets with several heights, and sliders with steps.

**Typical value:**

- **Sourced:** CSS can do it for scrolling with scroll-snap-type and scroll-snap-align ([MDN, Scroll snap](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_snap)).
- **Rule of thumb:** choose the target from the speed at release, not only from the position. Move at most one card per flick for large cards.

**Prompt phrase:**

```text
Snap the carousel to card centers. Pick the target from the projected end position, and land with a spring, damping ratio 0.9.
```

**Neighboring words:** *detent* (a snap point for sheets), *momentum projection* (guessing the end), *scroll snap* (the CSS feature)

<sub>[Example source](examples/springs.pairs)</sub>

## Momentum projection

![A card is flicked away with a short, fast swipe. Bad: A quick flick falls back. Good: A quick flick counts.](images/springs/momentum-projection.gif)

**Look at:** what happens right after the finger lets go.

**What it is:** Guessing where a thrown thing would end up, and deciding from that place.

**When to use it:** Use it for swiping cards away, closing sheets, and turning pages.

**Typical value:**

- **Rule of thumb:** projected end = position + speed × about 0.2 to 0.5 s. Dismiss if that is past half of the width.

**Prompt phrase:**

```text
On release, project the end position from the velocity (px/s × 0.3 s). If it's past 50% of the width, throw the card out, otherwise spring back.
```

**Neighboring words:** *fling* (a quick throw), *threshold* (the deciding line), *velocity handoff* (keeping the speed)

<sub>[Example source](examples/springs.pairs)</sub>

## Secondary spring

![A kite swings in the wind with a long tail. Bad: The kite's tail is a stiff stick. Good: Each link chases the one before it.](images/springs/spring-follow.gif)

**Look at:** the tail.

**What it is:** A chain in which every part follows the part before it with its own small spring.

**When to use it:** Use it for tails, hair, ropes, cursor trails, and rows of cards.

**Typical value:**

- **Rule of thumb:** 6 to 14 links, each 20 to 60 ms behind the last. More damping toward the end keeps it calm.

**Prompt phrase:**

```text
Attach 10 tail ribbons, each following the previous one with a spring (stiffness 180, damping 14).
```

**Neighboring words:** *follow-through* (parts that keep moving), *lag* (the delay), *verlet rope* (the game version)

<sub>[Example source](examples/springs.pairs)</sub>

## Settle time

![The needle of a pressure gauge jumps to a new value. Bad: Still trembling a second later. Good: Arrives, one small swing, quiet.](images/springs/settle-time.gif)

**Look at:** how soon you can read the number under the needle.

**What it is:** The time from the start until a motion is close enough to its goal to look finished.

**When to use it:** Check it for every spring, because springs have no fixed length.

**Typical value:**

- **Rule of thumb:** call it settled within 1% of the way. Aim for under 500 ms for interface parts.

**Prompt phrase:**

```text
Tune the needle's spring so it settles within 1% in 450 ms: stiffness 220, damping ratio 0.65. No long trembling.
```

**Neighboring words:** *rest threshold* (when the engine stops), *ringing* (long trembling), *duration* (fixed length, for curves)

<sub>[Example source](examples/springs.pairs)</sub>

## Press squeeze

![A big "like" button gets pressed. Bad: Only the color changes. Good: Gives under the finger, springs back.](images/springs/press-spring.gif)

**Look at:** the size of the button while the finger is down.

**What it is:** A small shrink while pressed, with a spring back on release.

**When to use it:** Use it for buttons, cards, and tiles, above all on touch screens, where there's no hover.

**Typical value:**

- **Rule of thumb:** scale to 0.94 to 0.97 within 80 to 100 ms. Small buttons shrink more, large cards only to 0.98.

**Prompt phrase:**

```text
On press, scale the button to 0.95 in 90 ms. On release, spring back with stiffness 500, damping 15.
```

**Neighboring words:** *tactile feedback* (feeling a push), *pressed state* (how it looks), *haptics* (real vibration)

<sub>[Example source](examples/springs.pairs)</sub>
<!-- pairs:end -->
