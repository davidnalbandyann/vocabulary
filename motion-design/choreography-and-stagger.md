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
