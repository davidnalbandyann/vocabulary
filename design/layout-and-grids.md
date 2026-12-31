<!-- status: samples -->
# Layout and grids

## Concentric corners

![The same rounded widget. Bad: inner tiles have small corners, so the dark frame gets fat and uneven at each corner. Good: inner corners follow the outer curve.](images/layout-and-grids/concentric-corners.png)

**Look at:** the dark band at each outer corner. On the right it keeps the same thickness all the way around.

**What it is:** Nested rounded shapes whose corners share one center, so the gap between them stays even around the curve.

**When to use it:** Use it whenever a rounded shape sits inside another: images in cards, buttons in bars, tiles in widgets. If the padding is larger than the outer radius, a small inner radius is fine.

**Typical value:**

- **Sourced:** inner radius = outer radius − the gap between them ([Apple, ConcentricRectangle](https://developer.apple.com/documentation/swiftui/concentricrectangle)). CSS uses the same rule for the inside edge of a border ([CSS Backgrounds 3](https://www.w3.org/TR/css-backgrounds-3/#corner-shaping)).

**Prompt phrase:**

```text
Make every nested corner concentric: inner radius equals outer radius minus padding. The shell is 64px with 16px padding, so the tile corners that touch the shell are 48px. Corners facing other tiles stay at 14px.
```

**Neighboring words:** *squircle* (a softer, continuous corner), *gutter* (the gap between tiles), *inset* (the padding inside an edge)

<sub>[Example source](examples/layout-and-grids/concentric-corners.html)</sub>
