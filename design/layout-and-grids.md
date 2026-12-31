<!-- status: done -->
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

<!-- pairs:start -->
## Baseline grid

![A two-column magazine page with faint horizontal lines. Bad: Each column has its own rhythm. Good: Every line sits on one shared grid.](images/layout-and-grids/baseline-grid.png)

**Look at:** the last lines of both columns. On the right they stand on the same faint line.

**What it is:** Evenly spaced invisible lines that all text on a page sits on.

**When to use it:** Use it when text runs in columns side by side: magazines, reports, and long articles. Single-column apps rarely need it.

**Typical value:**

- **Rule of thumb:** set the step to the line height of the body text, often 4 or 8 px on screens. Bigger text uses a whole multiple of it.

**Prompt phrase:**

```text
Put all text on an 8 px baseline grid: body 16/24, captions 13/16, headings 32/40, and space between blocks in multiples of 8.
```

**Neighboring words:** *leading* (the distance between lines of text), *cross-alignment* (small text meeting body text every few lines), *vertical rhythm* (regular spacing down a page)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Hang line

![A museum program with three columns. Bad: Every column starts at its own height. Good: All columns hang from one line.](images/layout-and-grids/hang-line.png)

**Look at:** the tops of the three columns.

**What it is:** A fixed horizontal line from which text or pictures hang, page after page.

**When to use it:** Use it for programs, catalogs, slides, and cards in a row. The bottoms may end where they like.

**Typical value:**

- **Rule of thumb:** place it at a quarter or a third of the page height and keep it on every page.

**Prompt phrase:**

```text
Hang all three text columns from one line at a third of the page. Leave the bottoms uneven.
```

**Neighboring words:** *flow line* (a line that splits the page into bands), *ragged bottom* (columns that end at different heights), *sink* (empty space above the text)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Modular grid

![A festival poster built from tiles. Bad: Boxes placed by eye. Good: Every box fills whole modules.](images/layout-and-grids/modular-grid.png)

**Look at:** the gaps. On the right they're all the same width, and edges continue across the page.

**What it is:** A grid with both columns and rows, so the page becomes a set of equal cells.

**When to use it:** Use it for posters, dashboards, and catalogs with many kinds of content. Plain text pages need only columns.

**Typical value:**

- **Rule of thumb:** use 4 to 6 columns and rows, with one gap size for both directions.

**Prompt phrase:**

```text
Lay the poster out on a 4 by 4 modular grid with 10 px gaps. Every image and text block fills whole cells.
```

**Neighboring words:** *module* (one cell), *spatial zone* (several cells joined), *Swiss style* (the school that made this grid famous)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Subgrid

![Three pricing cards with names of different length. Bad: Each card spaces its own rows. Good: Rows line up across all three cards.](images/layout-and-grids/subgrid.png)

**Look at:** the prices and the buttons. On the right they stand in straight rows.

**What it is:** Cards that borrow the rows of the grid around them, so their parts line up with their neighbors.

**When to use it:** Use it for pricing cards, product cards, and any row where titles wrap differently.

**Typical value:**

- **Sourced:** in CSS, a grid item can take on its parent's tracks with the value subgrid ([MDN, Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid)).
- **Rule of thumb:** share 3 to 5 rows, such as title, text, price, and button.

**Prompt phrase:**

```text
Lay the plan cards on a shared grid with subgrid rows for name, description, price, and button, so all prices sit on one line.
```

**Neighboring words:** *grid track* (one row or column), *equal-height cards* (the same box size, but not the same rows), *row alignment* (the result you see)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Bleed

![A printed postcard after trimming, slightly off. Bad: Art stops at the cut line: a white sliver. Good: Art runs 3 mm past the cut line.](images/layout-and-grids/bleed.png)

**Look at:** the right and bottom edges. A cut that is slightly off shows paper on the left.

**What it is:** Extra picture beyond the edge of a page, so a slightly crooked cut never shows white paper.

**When to use it:** Use it for anything printed to the edge: cards, posters, packaging, and stickers.

**Typical value:**

- **Rule of thumb:** 3 mm on every side in Europe, 1/8 inch in the US. Keep text at least 3 to 5 mm inside the cut.

**Prompt phrase:**

```text
Export the postcard as a 148 × 105 mm PDF with 3 mm bleed on all sides, crop marks, and all text at least 5 mm from the edge.
```

**Neighboring words:** *trim line* (where the paper is cut), *safe zone* (the area text must stay in), *crop marks* (small lines that guide the cut)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Full-bleed

![A mobile travel page with a mountain lake. Bad: Boxed photo: a small window. Good: Full-bleed photo: you're standing there.](images/layout-and-grids/full-bleed.png)

**Look at:** the left and right edges of the photo.

**What it is:** A picture or color that reaches all the way to the edges of the screen or page.

**When to use it:** Use it for one strong picture per page, such as an opening. If everything is full-bleed, nothing stands out.

**Typical value:**

- **Rule of thumb:** use a picture at least twice as wide as the screen in pixels, and give text its own calm area.

**Prompt phrase:**

```text
Make the lake photo full-bleed to the top and both sides of the screen. Keep the text below on the normal 20 px margin.
```

**Neighboring words:** *edge to edge* (the same idea in apps), *breakout* (wider than the text, but not to the edge), *letterboxing* (bars around a picture)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Safe area

![The top and bottom of a phone screen with a music app. Bad: Controls sit under the notch and home bar. Good: Content stays inside the safe area.](images/layout-and-grids/safe-area.png)

**Look at:** the title behind the camera and the tab bar behind the home line.

**What it is:** The part of a screen that no camera hole, rounded corner, or system bar covers.

**When to use it:** Use it on phones, TVs, and watches. Backgrounds may run past it, but text and buttons may not.

**Typical value:**

- **Sourced:** in CSS, the values env(safe-area-inset-top) and its siblings give the distance to keep ([MDN, env()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/env)).
- **Rule of thumb:** expect about 47 to 62 px at the top and 34 px at the bottom on iPhones without a home button.

**Prompt phrase:**

```text
Let the background fill the whole screen, but keep the title and tab bar inside the safe area insets, plus 8 px.
```

**Neighboring words:** *notch* (the camera cutout), *home indicator* (the line at the bottom), *overscan* (the old TV version of this problem)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Grid break

![An online magazine cover for a design issue. Bad: Everything obeys the grid: tidy and flat. Good: One element breaks out: that's the one you see.](images/layout-and-grids/grid-break.png)

**Look at:** the radio. On the right it crosses the edge of its box and the title.

**What it is:** Letting one element leave the grid on purpose, so it stands out.

**When to use it:** Use it once per screen, for the most important thing. It works only if everything else stays in line.

**Typical value:**

- **Rule of thumb:** break by a clear amount, at least 15% of the element's size. A few pixels look like a mistake.

**Prompt phrase:**

```text
Keep all text on the 12-column grid. Let only the radio break out: 25% larger, crossing the right edge of the green panel and overlapping the title.
```

**Neighboring words:** *overlap* (one thing lying over another), *anchor* (the element that holds the page), *scale contrast* (very large beside very small)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Active negative space

![A jewelry advertisement. Bad: Every gap is filled. Good: Empty space points at the goblet.](images/layout-and-grids/active-negative-space.png)

**Look at:** where your eye lands first, and how fast.

**What it is:** Empty area that is shaped on purpose to lead the eye.

**When to use it:** Use it for luxury, art, covers, and single messages. Data-heavy tools need less.

**Typical value:**

- **Rule of thumb:** leave 50 to 70% of an advertisement empty, and keep the space in one large piece.

**Prompt phrase:**

```text
Leave the left 60% of the ad empty and calm. Put the goblet low on the right, with one small line of text level with its rim.
```

**Neighboring words:** *white space* (any empty area), *passive space* (gaps left over by chance), *breathing room* (space around one element)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Asymmetric balance

![A gallery invitation with a big circle and a small square. Bad: All weight on the left: the page tips over. Good: Small and dark balances large and light.](images/layout-and-grids/asymmetric-balance.png)

**Look at:** the empty right side of the first page. One small dark shape is enough to fill it.

**What it is:** Making two unequal sides feel equally heavy without mirroring them.

**When to use it:** Use it when a centered layout feels stiff. Formal things, such as wedding cards, can stay symmetric.

**Typical value:**

- **Rule of thumb:** dark, saturated, and detailed areas weigh more. A small dark shape far from the middle balances a large pale one near it.

**Prompt phrase:**

```text
Balance the large pale circle on the left with a small black square near the right edge, and set the text below it.
```

**Neighboring words:** *visual weight* (how strongly something pulls the eye), *symmetry* (both sides mirrored), *fulcrum* (the point the page seems to balance on)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Tangent

![A travel badge with sun, mountain, and boat. Bad: Edges just touch: the eye gets stuck. Good: Clear overlap, clear gaps.](images/layout-and-grids/tangent.png)

**Look at:** where the sun meets the peak and where the sail meets the frame.

**What it is:** Two shapes that only just touch, so it's unclear which one is in front.

**When to use it:** Look for it in logos, illustrations, and pictures cropped near a person or object. Always overlap clearly or leave a gap.

**Typical value:**

- **Rule of thumb:** overlap by at least 10% of the smaller shape, or keep a gap at least as wide as the thickest line.

**Prompt phrase:**

```text
Remove all tangents: let the sun sink a third behind the peak, and keep the sail at least 14 px from the frame.
```

**Neighboring words:** *overlap* (shows depth), *kissing edges* (another name), *negative space* (the gap that separates shapes)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Common region

![A list of three deliveries. Bad: Loose lines: which status belongs to which?. Good: One frame per order: grouped at a glance.](images/layout-and-grids/common-region.png)

**Look at:** the status lines. On the right each clearly belongs to one order.

**What it is:** People see things inside the same frame or background as one group.

**When to use it:** Use it when spacing alone isn't enough, such as in lists with buttons. Too many boxes in boxes get noisy.

**Typical value:**

- **Rule of thumb:** one level of boxes is best. Use a soft background or a thin line, rarely both.

**Prompt phrase:**

```text
Put each order in its own card with a light background, 16 px padding, and 10 px between cards. No boxes inside boxes.
```

**Neighboring words:** *proximity* (near things form a group), *similarity* (same-looking things form a group), *Gestalt principles* (the family these rules belong to)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Peek

![A mobile cooking app with a row of recipes. Bad: Cards end at the edge: looks complete. Good: A cut-off card says there's more.](images/layout-and-grids/peek.png)

**Look at:** the right edge of the row. On the right side you can see the next card begin.

**What it is:** Showing a slice of the next item, so people know they can swipe.

**When to use it:** Use it for every row that scrolls sideways, and at the bottom of long pages.

**Typical value:**

- **Rule of thumb:** show 10 to 30% of the next card. Avoid widths at which cards fit exactly.

**Prompt phrase:**

```text
Size the cards so 2.3 fit on screen. The third is cut by the edge, with no fade and no arrows on phones.
```

**Neighboring words:** *carousel* (a row you swipe through), *false floor* (a page that wrongly looks finished), *scroll snapping* (stopping at a card's edge)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## False floor

![The first screen of a bike shop site. Bad: Looks finished: nobody scrolls. Good: The next section shows: people scroll.](images/layout-and-grids/false-floor.png)

**Look at:** the bottom edge of the window.

**What it is:** A first screen that looks like the end of the page although more follows.

**When to use it:** Check it on every landing page, at the window sizes people really use.

**Typical value:**

- **Rule of thumb:** let the next section show by 60 to 120 px at common window heights, such as 700 to 900 px.

**Prompt phrase:**

```text
Limit the hero to 85% of the window height, so the top of the next section, with its heading and photos, is always visible.
```

**Neighboring words:** *the fold* (the bottom edge of the first view), *scroll cue* (a hint that there's more), *hero* (the large opening area)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## F-pattern scanning

![A list of six travel alerts. Bad: Key words hide at the end of each line. Good: Key words lead: one glance down is enough.](images/layout-and-grids/f-pattern.png)

**Look at:** the first two words of each line. Read only those, top to bottom.

**What it is:** On text-heavy pages people read the top, then skim down the left edge.

**When to use it:** Use it for lists, results, menus, and settings. Put the word that differs first.

**Typical value:**

- **Sourced:** Nielsen Norman Group described the pattern in its eye-tracking research in 2006 ([NN/g, F-shaped pattern](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content-discovered/)).
- **Rule of thumb:** make the first two words of every line carry the meaning.

**Prompt phrase:**

```text
Rewrite the alerts so each starts with the place or line number, in bold, followed by what happened. Keep the left edge straight.
```

**Neighboring words:** *front-loading* (important words first), *scan line* (the path the eye takes), *left alignment* (what makes skimming possible)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Bento grid

![A phone maker's feature overview. Bad: Equal tiles: nothing leads. Good: Size shows what matters most.](images/layout-and-grids/bento-grid.png)

**Look at:** which feature you'd name first. On the right it's clearly the battery.

**What it is:** A block of tiles in different sizes that fit together like a lunch box.

**When to use it:** Use it to show 4 to 8 features of one product at a glance. Don't use it for steps that need an order.

**Typical value:**

- **Rule of thumb:** one tile takes 30 to 45% of the area. Keep one gap and one corner radius for all, and one idea per tile.

**Prompt phrase:**

```text
Build a bento grid with 5 tiles: battery is 2 × 2, camera is 2 × 1, and the rest are 1 × 1. Gap 10 px, radius 20 px, one fact per tile.
```

**Neighboring words:** *tile* (one box), *hero tile* (the largest one), *dashboard* (similar look, but for live data)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Masonry layout

![A photo board with pictures of different heights. Bad: Rows sized by the tallest: holes everywhere. Good: Columns packed: each photo keeps its shape.](images/layout-and-grids/masonry.png)

**Look at:** the empty holes under the short pictures.

**What it is:** Columns in which items stack tightly at their own heights, like stones in a wall.

**When to use it:** Use it for photos and pins when order hardly matters. For anything people compare or sort, use rows.

**Typical value:**

- **Sourced:** CSS now calls this grid lanes (display: grid-lanes). It places each item in the lane with the most room, and is still experimental ([MDN, Grid lanes layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Grid_lanes)).
- **Rule of thumb:** use 2 columns on phones and 3 to 5 on desktops, with gaps of 8 to 16 px. Reserve heights so nothing jumps.

**Prompt phrase:**

```text
Show the board as masonry with 3 columns and 8 px gaps. Keep each photo's real proportions, and reserve its height before it loads.
```

**Neighboring words:** *justified rows* (equal row height, varied widths), *ragged bottom* (the uneven end), *reading order* (what masonry makes unclear)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Trapped white space

![A newsletter page with a photo, a quote, and text. Bad: A hole in the middle of the page. Good: The space moved to the outside.](images/layout-and-grids/trapped-white-space.png)

**Look at:** the empty box in the middle of the left page.

**What it is:** A hole of empty space shut in between elements, with nowhere to flow.

**When to use it:** Look for it in newsletters, posters, and dashboards. Push content together so space collects at the outer edges.

**Typical value:**

- **Rule of thumb:** empty space should touch at least one edge of the page.

**Prompt phrase:**

```text
Pull the quote and photo together so no empty area is closed in. Let all spare space collect at the top right corner.
```

**Neighboring words:** *passive space* (space left by accident), *clustering* (pulling related things together), *negative space* (space used on purpose)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Passe-partout

![A framed photo on a gallery wall. Bad: Picture touches the frame. Good: A wide quiet border sets it apart.](images/layout-and-grids/passe-partout.png)

**Look at:** the pale border between the picture and its frame.

**What it is:** The wide plain border between a picture and its frame. In screen design it means generous padding around an image.

**When to use it:** Use it for art, portfolios, and product photos you want people to look at slowly.

**Typical value:**

- **Rule of thumb:** make it 15 to 25% of the picture's width. A slightly larger bottom edge looks more stable.

**Prompt phrase:**

```text
Show each artwork with a passe-partout: an off-white border of 20% on three sides and 24% at the bottom, inside a thin dark frame.
```

**Neighboring words:** *mat* (the American word), *bottom weighting* (more space below than above), *padding* (space inside a box)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Gutter loss

![An open magazine with a photo across both pages. Bad: The person disappears into the fold. Good: Photo shifted: the fold crosses plain wall.](images/layout-and-grids/gutter-loss.png)

**Look at:** the person in red. On the left they stand exactly in the fold.

**What it is:** The strip of a two-page picture that disappears into the fold of a book.

**When to use it:** Check it for every picture that crosses two pages. Never put faces, text, or key details there.

**Typical value:**

- **Rule of thumb:** expect 5 to 10 mm lost per page in glued books. Pull the halves apart by that much, or shift the picture.

**Prompt phrase:**

```text
Lay the photo across the spread, but move it so the fold crosses plain wall. Keep faces and text 15 mm from the spine.
```

**Neighboring words:** *spread* (two facing pages), *spine* (the back edge of a book), *creep* (inner pages sticking out in a folded booklet)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Master-detail

![A mail app on a tablet. Bad: Every message opens a new page. Good: List and message side by side.](images/layout-and-grids/master-detail.png)

**Look at:** the list. On the right it stays visible while you read.

**What it is:** A list on one side and the chosen item on the other.

**When to use it:** Use it on wide screens for mail, files, and settings. On phones show one at a time.

**Typical value:**

- **Rule of thumb:** list 280 to 360 px wide, the rest for the item. Switch to one column below about 700 px.

**Prompt phrase:**

```text
Use a master-detail layout: a 320 px list on the left with the chosen row highlighted, and the message on the right. Stack them on phones.
```

**Neighboring words:** *list-detail* (another name), *split view* (Apple's name), *drill-down* (going one level deeper each time)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Density

![An order table used all day by a warehouse team. Bad: Airy rows: 4 of 11 orders visible. Good: Compact rows: all 11 visible, still readable.](images/layout-and-grids/density.png)

**Look at:** how many orders fit without scrolling.

**What it is:** How much information fits into a given area.

**When to use it:** Choose high density for tools used all day, and low density for pages people visit once.

**Typical value:**

- **Sourced:** IBM Carbon offers data table rows from extra small to extra large ([IBM Carbon, Data table](https://carbondesignsystem.com/components/data-table/usage/)).
- **Rule of thumb:** table rows: 32 px compact, 40 to 48 px normal, 56 px or more relaxed. Keep touch targets at 44 px.

**Prompt phrase:**

```text
Use a compact table with 32 px rows, 13 px text, and thin row lines. Let people switch to 48 px rows.
```

**Neighboring words:** *row height* (what usually sets density), *touch target* (the smallest area for a finger), *data-ink* (the part of a chart that shows data)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Page furniture

![One page of a field guide. Bad: A page with no address. Good: Running head, page number, section mark.](images/layout-and-grids/page-furniture.png)

**Look at:** the top and bottom edges. On the right you know the book, the chapter, and the page.

**What it is:** The small repeating parts of a page that tell you where you are.

**When to use it:** Use it for books, reports, long documents, and slide decks.

**Typical value:**

- **Rule of thumb:** set it 2 to 3 px smaller than the text, in one quiet style, at the same spot on every page.

**Prompt phrase:**

```text
Add page furniture: book title at the top left, chapter at the top right, page number at the bottom outside, and a colored tab for the section.
```

**Neighboring words:** *folio* (the page number), *running head* (the title at the top), *thumb tab* (a color mark on the edge)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Progressive margin

![Two facing pages of a poetry book. Bad: Equal margins: the text block seems to sink. Good: Inner, top, outer, foot grow: 2, 3, 4, 6.](images/layout-and-grids/progressive-margin.png)

**Look at:** the white space around the text. On the right both blocks read as one pair, held up from below.

**What it is:** Book margins that grow step by step from the inside to the top, the outside, and the foot.

**When to use it:** Use it for books and printed reports with facing pages. On screens keep left and right equal.

**Typical value:**

- **Rule of thumb:** common steps are 2:3:4:6. The two inner margins together look like one, so keep them narrow.

**Prompt phrase:**

```text
Set the facing pages with margins in the ratio 2 inner, 3 top, 4 outer, and 6 foot, mirrored left and right.
```

**Neighboring words:** *Van de Graaf canon* (a drawing method for similar margins), *type area* (the block of text), *mirrored margins* (left and right pages reflect each other)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Overlap

![A book announcement with cover, photo, and quote. Bad: Side by side: three separate things. Good: Overlapping: one scene with depth.](images/layout-and-grids/overlap.png)

**Look at:** the edges. On the right the cover lies on the photo and the quote on the cover.

**What it is:** Letting elements cover each other a little to show depth and that they belong together.

**When to use it:** Use it for openings, quotes, and product groups. Never cover text or faces.

**Typical value:**

- **Rule of thumb:** overlap 10 to 30% of the smaller element, and keep at least one shadow or strong color change at the edge.

**Prompt phrase:**

```text
Overlap the book cover onto the photo by 25%, and the quote card onto the cover's lower corner by 15%. Give both a soft shadow.
```

**Neighboring words:** *layering* (stacking in order), *occlusion* (covering as a sign of depth), *z-index* (the order in CSS)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>

## Diagonal composition

![A poster for a cycling race. Bad: Everything level: calm, even sleepy. Good: One 12° axis: the page moves.](images/layout-and-grids/diagonal-composition.png)

**Look at:** the direction of the lines. On the right everything shares one slope.

**What it is:** Placing elements along a slanted line to make a still page feel like it moves.

**When to use it:** Use it for sport, music, and action. Avoid it for banks, hospitals, and long text.

**Typical value:**

- **Rule of thumb:** use one angle for everything, 8 to 15°. Rising from bottom left to top right feels like progress.

**Prompt phrase:**

```text
Build the poster on one 12 degree axis rising to the right. Title, stripes, and photo all follow it. Small details stay level.
```

**Neighboring words:** *dynamic tension* (a feeling of movement), *axis* (the line things follow), *Dutch angle* (a tilted camera)

<sub>[Example source](examples/layout-and-grids.pairs)</sub>
<!-- pairs:end -->
