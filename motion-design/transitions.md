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

**Neighboring words:** *shared element* (one item that exists on both screens), *fade through* (old fades out before new fades in), *spatial continuity*

<sub>[Example source](examples/transitions/container-transform.tsx)</sub>

## Graphic match

![A moon cuts to a cup of coffee. Bad: the cup is small and off to one side. Good: the cup lands exactly where the moon was, at the same size.](images/transitions/graphic-match.gif)

**Look at:** the exact moment of the cut. On the right your eye doesn't have to move.

**What it is:** A cut between two different shots whose main shapes line up in position and size, so one seems to become the other.

**When to use it:** Use it to link two ideas, places, or times without a fade, or to open a video with something surprising. It works best with simple shapes such as circles, doors, and horizons.

**Typical value:**

- **Sourced:** film scholar David Bordwell says he and Kristin Thompson coined the term, and that it isn't the same thing as a “match cut” ([Bordwell's blog](https://www.davidbordwell.net/blog/2011/05/25/graphic-content-ahead/)).
- **Rule of thumb:** match the shape's center and size to within about 2% of the frame width, and keep the camera moving the same way across the cut.

**Prompt phrase:**

```text
Hard cut from the moon to a top-down coffee cup as a graphic match: the cup's rim lands on the moon's exact center and radius. Continue the same slow push-in across the cut. No dissolve.
```

**Neighboring words:** *eye trace* (where the viewer is looking), *match on action* (cutting mid-movement), *smash cut* (a deliberately jarring cut)

<sub>[Example source](examples/transitions/graphic-match.tsx)</sub>
