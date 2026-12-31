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

## Van de Graaf canon

![An open book with construction lines in red. Bad: the text block is centered on each page. Good: the same block sits higher and closer to the spine, with its corners on the lines.](images/layout-and-grids/van-de-graaf-canon.png)

**Look at:** the corners of the text blocks. On the right they land on the red diagonals, and the two pages read as one shape.

**What it is:** A way to place the text block on a book page by drawing diagonals, which gives a small inner margin and a large bottom one.

**When to use it:** Use it for books, long essays, printed programs, and any two-page spread meant to feel calm and classic. Skip it for dense reference pages, because it leaves over half the paper empty.

**Typical value:**

- **Sourced:** on a page with 2:3 proportions, the inner, top, outer, and bottom margins come out as 2:3:4:6 ([TUGboat](https://TUG.org/TUGboat/tb24-1/gonzalez.pdf)).
- **Rule of thumb:** for a quick version, set the inner and top margins to 1/9 of the page width and height, and the outer and bottom margins to 2/9.

**Prompt phrase:**

```text
Lay out the book spread on the Van de Graaf canon: 2:3 pages, inner and top margins at 1/9, outer and bottom margins at 2/9, so the two text blocks lean toward the spine and sit high.
```

**Neighboring words:** *text block* (the area that holds the text), *gutter* (the inner margin at the spine), *recto* and *verso* (right and left pages)

<sub>[Example source](examples/layout-and-grids/van-de-graaf-canon.html)</sub>
