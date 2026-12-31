<!-- status: samples -->
# Transitions

## Container transform

![A vacation rental card is tapped. Bad: a detail page fades in over the grid. Good: the tapped card itself grows until it becomes the detail page.](images/transitions/container-transform.gif)

**Look at:** the orange card after the tap. On the right you can follow it all the way to the full page.

**What it is:** A transition where the element you tapped changes size and shape until it becomes the next screen.

**When to use it:** Use it when a card, list row, or button opens into its own detail view. Reverse it on the way back so people know where they came from.

**Typical value:**

- **Sourced:** 300 ms to open and 250 ms to close are the defaults in [Material Components for Android](https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md#container-transform).
- **Rule of thumb:** go up to 450 ms when the element covers a large distance, as in this example.

**Prompt phrase:**

```text
When I tap a card, use a container transform: the card's bounds and photo expand into the detail page over 450ms with cubic-bezier(0.2, 0, 0, 1), and the detail text fades in partway through. Reverse it on back.
```

<sub>[Example source](examples/transitions/container-transform.tsx)</sub>
