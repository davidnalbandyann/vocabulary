<!-- status: done -->
# Imagery and icons

## Optical centering

![Two podcast players with a large play button. Bad: the triangle is centered by its box and looks pushed to the left. Good: it is shifted right and looks balanced.](images/imagery-and-icons/optical-centering.png)

**Look at:** the yellow space either side of the triangle. The left version measures as centered but looks wrong.

**What it is:** Centering a shape by where its visual weight sits instead of by its outer box.

**When to use it:** Use it for lopsided shapes inside circles and squares: play icons, arrows, chevrons, and some logos and letters.

**Typical value:**

- **Rule of thumb:** shift a play triangle toward its point by about ⅙ of its width. That puts its center of mass, which sits ⅓ in from the flat side, on the center of the button. Then adjust by eye.

**Prompt phrase:**

```text
Center the play triangle optically, not by its bounding box: shift it right by one sixth of
its width so its centroid sits on the center of the circle.
```

**Neighboring words:** *centroid* (a shape's center of mass), *bounding box* (its outer rectangle), *overshoot* (round letters drawn slightly larger so they look equal)

<sub>[Example source](examples/imagery-and-icons/optical-centering.html)</sub>

<!-- pairs:start -->
## Focal crop

![The same castle photo cropped to a tall phone format. Bad: Centered crop cuts the person off. Good: Crop follows the person.](images/imagery-and-icons/focal-crop.png)

**Look at:** the person in red.

**What it is:** Choosing which part of a picture stays visible when it's cut to another shape.

**When to use it:** Set it for every photo that appears in several formats.

**Typical value:**

- **Sourced:** in CSS the kept point is set with object-position ([MDN, object-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-position)).
- **Rule of thumb:** store one focal point per picture as x and y in percent.

**Prompt phrase:**

```text
Crop the photo to 9:16 around the focal point at 72% x, 60% y, and keep the whole person
visible.
```

**Neighboring words:** *art direction* (a different crop for each screen), *aspect ratio* (width to height), *headroom* (space above a head)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Aspect ratio lock

![A row of product photos. Bad: Photos stretched to fit. Good: Cut to 4:3, nothing stretched.](images/imagery-and-icons/aspect-ratio.png)

**Look at:** the wheel. A circle must stay a circle.

**What it is:** The fixed relation of width to height of a picture.

**When to use it:** Use one ratio per row or grid, and cut pictures instead of stretching them.

**Typical value:**

- **Rule of thumb:** 1:1 for products, 4:3 or 3:2 for photos, 16:9 for video, 4:5 for social posts, and 9:16 for stories.

**Prompt phrase:**

```text
Show all product photos at 4:3 with object-fit: cover. Never stretch. Reserve the space
before loading.
```

**Neighboring words:** *cover* (fills the box, cuts the rest), *contain* (shows all, leaves bars), *distortion* (what stretching does)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Icon keyline

![Four icons on their construction grid. Bad: Same 48 px box, uneven sizes. Good: Each shape sized to look equal.](images/imagery-and-icons/icon-keylines.png)

**Look at:** the square. In a full-size box it looks larger than the circle and the triangle.

**What it is:** Guide shapes that make circles, squares, and tall or wide icons look equally large.

**When to use it:** Use them for every icon set.

**Typical value:**

- **Rule of thumb:** on a 24 px grid: circle 20 px, square 18 px, tall 16 × 20 px, wide 20 × 16 px, with 2 px kept free at the edge.

**Prompt phrase:**

```text
Draw the icon set on a 24 px grid with keyline shapes: circle 20, square 18, portrait 16 ×
20, landscape 20 × 16.
```

**Neighboring words:** *live area* (the part icons may use), *optical size* (how large something looks), *overshoot* (the same idea in letters)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Icon stroke consistency

![A row of five icons in a boat app. Bad: Thick, thin, filled, round, sharp. Good: One line width, one corner style.](images/imagery-and-icons/icon-stroke.png)

**Look at:** the thickness of the lines and the shape of their ends.

**What it is:** Drawing all icons of a set with the same line width, corners, and line ends.

**When to use it:** Check it whenever icons from different sources meet.

**Typical value:**

- **Rule of thumb:** 1.5 to 2 px lines at 24 px, round ends, and the same corner radius. Match the weight of the text beside them.

**Prompt phrase:**

```text
Redraw all icons with 2 px lines at 24 px, round caps and joins, 2 px corner radius, and no
fills.
```

**Neighboring words:** *icon set* (icons made as a family), *stroke weight* (line thickness), *pixel fitting* (lines that sit on whole pixels)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Pixel fitting

![A small calendar icon, enlarged 12 times. Bad: Lines between pixels: gray and blurry. Good: Lines on whole pixels: crisp.](images/imagery-and-icons/pixel-fitting.png)

**Look at:** the edges. On the left every line is smeared over two pixels.

**What it is:** Placing the lines of small icons exactly on the pixel grid.

**When to use it:** Use it for icons at 16 to 24 px, above all on screens with normal resolution.

**Typical value:**

- **Rule of thumb:** whole pixels for 2 px lines, half pixels for 1 px lines. Export each small size separately.

**Prompt phrase:**

```text
Pixel-fit the 16 px icon: straight lines on whole pixels, 1 px strokes centered at .5
positions, no scaling from 24 px.
```

**Neighboring words:** *anti-aliasing* (gray pixels that soften edges), *hinting* (the same work inside fonts), *icon grid* (the grid used)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Icon metaphor

![The tab bar of a library app. Bad: Clever pictures nobody understands. Good: Everyday pictures plus words.](images/imagery-and-icons/icon-metaphor.png)

**Look at:** cover the words. Which row can you still read?

**What it is:** The real object an icon uses to stand for a function.

**When to use it:** Test icons without text on 5 people. If fewer than 4 understand, add a word, or use only the word.

**Typical value:**

- **Rule of thumb:** safe ones: magnifier, house, gear, trash can, heart, envelope. Everything else needs a label.

**Prompt phrase:**

```text
Use only well-known metaphors: book, magnifier, bookmark, and person, each with a one-word
label under it.
```

**Neighboring words:** *pictogram* (a sign of an object), *label* (the word that helps), *affordance* (what a thing seems to offer)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Subject isolation

![A product photo of a radio. Bad: The radio drowns in the room. Good: Plain background: only the radio.](images/imagery-and-icons/subject-isolation.png)

**Look at:** how fast you know what's for sale.

**What it is:** Separating the main thing from its surroundings, so nothing competes with it.

**When to use it:** Use it for product pages, ads, and covers.

**Typical value:**

- **Rule of thumb:** one plain color that differs in lightness from the product, plus a soft shadow under it.

**Prompt phrase:**

```text
Place the green radio alone on a plain warm cream background with a soft floor shadow,
filling 60% of the frame.
```

**Neighboring words:** *cut-out* (a thing without its background), *depth of field* (blurring the background instead), *hero shot* (the main picture of a product)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Copy space

![A banner with a goblet photo. Bad: The subject sits where the text must go. Good: Text side planned into the photo.](images/imagery-and-icons/copy-space.png)

**Look at:** the text and the goblet.

**What it is:** Calm empty area in a picture, planned for text.

**When to use it:** Ask for it in every photo or AI picture that will carry a title.

**Typical value:**

- **Rule of thumb:** 40 to 60% of the picture, on the side where the text starts, low in detail and even in brightness.

**Prompt phrase:**

```text
Generate the photo with the goblet in the right third and the left 60% as soft dark blur
without detail, for white text.
```

**Neighboring words:** *negative space* (empty area in general), *scrim* (a rescue if there is none), *rule of thirds* (a way to place the subject)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Image treatment

![Three guides on a tour page. Bad: Each picture from another world. Good: Same light, same tint, same crop.](images/imagery-and-icons/image-treatment.png)

**Look at:** the overall color and brightness of the three pictures.

**What it is:** One recipe for color, contrast, and crop used on every picture of a page.

**When to use it:** Use it for team pages, shops, and blogs with pictures from many sources.

**Typical value:**

- **Rule of thumb:** fix the ratio, the warmth, the contrast, and the background. Write it down as a preset.

**Prompt phrase:**

```text
Apply one treatment to all photos: 1:1 crop, warm tint, contrast +10, saturation −20, the
same soft shadow in the darks.
```

**Neighboring words:** *preset* (a saved recipe), *duotone* (a strong treatment), *color grading* (the film version)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Spot illustration

![A message that the bike rental is closed in winter. Bad: A huge scene for one small message. Good: A small picture that explains one idea.](images/imagery-and-icons/spot-illustration.png)

**Look at:** how much space the picture takes for its one idea.

**What it is:** A small picture without a frame that supports one idea in the text.

**When to use it:** Use it for empty pages, help texts, and settings.

**Typical value:**

- **Rule of thumb:** 80 to 200 px, 2 to 4 colors from the brand, and one object with at most two details.

**Prompt phrase:**

```text
Draw a 140 px spot illustration of a bike under snow in 3 brand colors, with no background
and no people.
```

**Neighboring words:** *hero illustration* (a large picture), *pictogram* (simpler still), *line art* (drawn only with lines)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Exploded view

![A wristwatch in a manual. Bad: Closed box: what's inside?. Good: Parts lifted apart along one axis.](images/imagery-and-icons/exploded-view.png)

**Look at:** the order of the parts and the thin line that connects them.

**What it is:** A drawing in which the parts of an object float apart in the order they fit together.

**When to use it:** Use it for product pages, manuals, and repair guides.

**Typical value:**

- **Rule of thumb:** one straight axis, equal gaps, a thin dashed line, and at most 7 parts with short labels.

**Prompt phrase:**

```text
Draw an exploded view of the watch along one vertical axis: strap, case, movement, dial,
hands, glass, with equal gaps and labels at the right.
```

**Neighboring words:** *cutaway* (a part of the shell removed), *cross-section* (sliced through), *callout* (a label with a line)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Data-ink ratio

![A chart of ferry passengers per route. Bad: 3D bars, grid, shadows, legend. Good: Only bars, names, and numbers.](images/imagery-and-icons/data-ink-ratio.png)

**Look at:** how much ink could be removed without losing anything.

**What it is:** The share of a chart's ink that shows data instead of decoration.

**When to use it:** Use it for charts in reports and dashboards. A poster may be more playful.

**Typical value:**

- **Sourced:** Edward Tufte introduced the idea in The Visual Display of Quantitative Information ([EU Data Visualisation Guide, Chart junk and data ink](https://data.europa.eu/apps/data-visualisation-guide/chart-junk-and-data-ink-origins)).
- **Rule of thumb:** remove grid, frame, 3D, and legend in turn, and stop when something gets harder to read.

**Prompt phrase:**

```text
Redraw the chart with only sorted bars, names at the left, and values at the bar ends. No
grid, no axis, no legend. Highlight one bar.
```

**Neighboring words:** *chartjunk* (decoration in charts), *direct labeling* (names on the data), *sparkline* (a tiny chart in text)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Direct labeling

![A line chart of water temperature at three beaches. Bad: Legend: eyes jump back and forth. Good: Each line carries its own name.](images/imagery-and-icons/direct-labeling.png)

**Look at:** how often you look away from the lines.

**What it is:** Writing names directly on the parts of a chart instead of in a separate legend.

**When to use it:** Use it for lines, bars, and maps with up to about 7 items.

**Typical value:**

- **Rule of thumb:** put the name at the end of the line, in the line's color, 12 to 14 px.

**Prompt phrase:**

```text
Remove the legend. Write each beach's name at the right end of its line, in the same color,
without boxes.
```

**Neighboring words:** *legend* (the separate key), *annotation* (a note on one point), *data-ink ratio* (why fewer extras help)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Small multiples

![Ticket sales of six theaters. Bad: Six lines in one chart: spaghetti. Good: Six small charts, same scale.](images/imagery-and-icons/small-multiples.png)

**Look at:** how easily you can follow one theater.

**What it is:** The same small chart repeated for each item, all with the same scale.

**When to use it:** Use it when more than about 4 lines would cross each other.

**Typical value:**

- **Rule of thumb:** the same axes for all, sorted by size, with the others as pale gray lines behind.

**Prompt phrase:**

```text
Split the chart into 6 small multiples in a 3 × 2 grid, same axes, one highlighted line
each, the others in light gray behind.
```

**Neighboring words:** *facet* (one small chart), *sparkline* (a chart the size of a word), *trellis* (another name)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Truncated axis

![A bar chart of on-time trains. Bad: Axis from 94 to 98: a "huge" jump. Good: Axis from 0: the true size.](images/imagery-and-icons/truncated-axis.png)

**Look at:** the numbers on the bars, then their heights.

**What it is:** A bar chart that doesn't start at zero and so exaggerates differences.

**When to use it:** Start bars at zero, always. For small changes use a line or dots with a clearly marked axis.

**Typical value:**

- **Rule of thumb:** bars start at 0. Lines may start higher if the axis says so.

**Prompt phrase:**

```text
Start the bar axis at 0. If the change matters, write it as text: "+3 points since 2024".
```

**Neighboring words:** *zero baseline* (the honest start), *lie factor* (Tufte's measure of exaggeration), *annotation* (saying the change in words)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Raster and vector

![A logo on a colored header. Bad: Logo as a small JPG: blurry, white box. Good: Logo as SVG: sharp at every size.](images/imagery-and-icons/raster-vs-vector.png)

**Look at:** the edges of the letters and the box around them.

**What it is:** Two ways to store pictures: as a fixed grid of dots or as shapes that can be drawn at any size.

**When to use it:** Use vector files, such as SVG, for logos, icons, and charts, and raster files for photos.

**Typical value:**

- **Rule of thumb:** photos as AVIF or WebP at 1× and 2×. Logos as SVG, usually under 10 KB.

**Prompt phrase:**

```text
Export the logo as SVG with a transparent background and paths instead of text. Never use a
JPG for logos.
```

**Neighboring words:** *SVG* (the web's vector format), *artifact* (dirt from compression), *resolution* (dots per area)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Map hierarchy

![A map with a walking route. Bad: Every road and label equally loud. Good: Base map fades, the route leads.](images/imagery-and-icons/figure-hierarchy-map.png)

**Look at:** how fast you can follow the route from start to end.

**What it is:** Ranking the parts of a map or diagram, so the message stands in front and the rest stays pale.

**When to use it:** Use it for maps, floor plans, and technical drawings.

**Typical value:**

- **Rule of thumb:** 3 levels: message in strong color, helpful places in gray, everything else at 10 to 20% contrast.

**Prompt phrase:**

```text
Fade the base map to light gray. Show only the route in orange, 6 px wide, start and end as
dots, and 3 landmarks with labels.
```

**Neighboring words:** *visual hierarchy* (the general idea), *generalization* (leaving out detail on maps), *annotation* (notes on the map)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>

## Callout line

![A labeled drawing of a lighthouse. Bad: Lines cross and touch the drawing. Good: Lines level, labels in one column.](images/imagery-and-icons/callout-lines.png)

**Look at:** the lines between the names and the parts.

**What it is:** Thin lines that connect labels to the parts of a picture.

**When to use it:** Use them for diagrams, product photos, and anatomy.

**Typical value:**

- **Rule of thumb:** 1 px lines, level or at one fixed angle, never crossing, ending with a dot inside the part.

**Prompt phrase:**

```text
Label the drawing with callout lines: 1 px, all horizontal, a 5 px dot at the part, and
labels left-aligned in one column at the right.
```

**Neighboring words:** *leader line* (another name), *annotation* (the note itself), *direct labeling* (a name placed on the part)

<sub>[Example source](examples/imagery-and-icons.pairs)</sub>
<!-- pairs:end -->
