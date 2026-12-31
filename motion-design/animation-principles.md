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
