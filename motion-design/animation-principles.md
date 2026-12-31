<!-- status: samples -->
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
