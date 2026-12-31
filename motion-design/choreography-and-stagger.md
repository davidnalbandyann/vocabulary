<!-- status: samples -->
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
