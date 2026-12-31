<!-- status: done -->
# Visual styles

## Error diffusion

![A black-and-white printed ticket showing Saturn. Bad: flat black and white shapes with no shading. Good: patterns of dots show the round planet, the sky glow, and the hills.](images/visual-styles/error-diffusion.png)

**Look at:** the planet and the hills. Both sides use only pure black and pure paper, but the right side still shows gray.

**What it is:** A way to show shades with very few colors, where each dot passes its rounding error to the dots next to it.

**When to use it:** Use it for 1-bit art, thermal receipts, e-paper, risograph looks, and small color palettes. Skip it for logos and text, which need clean edges.

**Typical value:**

- **Sourced:** the Floyd–Steinberg version passes on 7/16 of the error to the right, then 3/16, 5/16, and 1/16 to the three dots below ([Purdue halftoning notes](https://engineering.purdue.edu/~bouman/ece637/notes/pdf/Halftoning.pdf)).
- **Rule of thumb:** work at a low resolution and enlarge by whole numbers with no smoothing, so each dot stays a crisp square.

**Prompt phrase:**

```text
Render the photo as 1-bit art with Floyd–Steinberg error diffusion at 256 px wide, black on warm paper, then enlarge with nearest-neighbor scaling so every dot stays crisp.
```

**Neighboring words:** *ordered dithering* (a repeating crosshatch pattern), *halftone* (dots that change size), *posterization* (flat bands of tone)

<sub>[Example source](examples/visual-styles/error-diffusion.html)</sub>

<!-- pairs:start -->
## Swiss style

![A concert poster for a chamber orchestra. Bad: Centered, decorated, three fonts. Good: Grid, one sans, huge scale, one red.](images/visual-styles/swiss-style.png)

**Look at:** the straight left edges and the empty space.

**What it is:** A poster style from the 1950s built on a strict grid, one sans serif typeface, flush left text, and a lot of space.

**When to use it:** Use it for culture, museums, transport, and reports that should look exact and timeless.

**Typical value:**

- **Rule of thumb:** one typeface, 2 or 3 sizes, 1 strong color, flush left.

**Prompt phrase:**

```text
Design a Swiss style poster: 4-column grid, one grotesque typeface in two sizes, flush left, black and red on white, 60% empty.
```

**Neighboring words:** *International Typographic Style* (its other name), *grotesque* (an early sans serif), *grid* (the structure behind it)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Neobrutalism

![A tool for making stickers. Bad: Half-hearted: thin lines, soft shadow. Good: Thick lines, hard shadow, loud color.](images/visual-styles/neobrutalism.png)

**Look at:** the shadows. On the right they have no blur at all.

**What it is:** A web style with thick black lines, flat loud colors, and hard shadows.

**When to use it:** Use it for young, playful, or creative products. Avoid it for hospitals, banks, and long reading.

**Typical value:**

- **Rule of thumb:** 2 to 4 px black borders, hard shadows of 4 to 8 px with no blur, 3 or 4 flat colors.

**Prompt phrase:**

```text
Use a neobrutalist style: 3 px black borders, 6 px hard black shadows without blur, yellow, pink, and mint fills, bold grotesque type.
```

**Neighboring words:** *brutalism* (raw concrete buildings, and raw web pages), *flat design* (no depth), *hard shadow* (a shadow without blur)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Glassmorphism

![A music app over colorful shapes. Bad: White boxes hide the colorful scene. Good: Panes of glass let color through.](images/visual-styles/glassmorphism.png)

**Look at:** the colors shining through the panels.

**What it is:** A style of see-through blurred panels with light edges over colorful backgrounds.

**When to use it:** Use it for a few floating parts, such as players and menus. Keep long text off it.

**Typical value:**

- **Rule of thumb:** blur 20 px, white at 15 to 30%, 1 px light border, over a colorful background. Check text contrast.

**Prompt phrase:**

```text
Use glass panels: backdrop blur 24 px, white at 18%, a 1 px white border at 40%, over large soft color shapes.
```

**Neighboring words:** *frosted glass* (the effect itself), *neumorphism* (another soft style), *aurora background* (soft color clouds)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Skeuomorphism

![A tuner app that looks like a real device. Bad: Flat icon and slider: any app. Good: Wood, brass, and a real needle.](images/visual-styles/skeuomorphism.png)

**Look at:** how the right one tells you what it does before you read anything.

**What it is:** Making a digital thing look like the real object it replaces.

**When to use it:** Use it for instruments, toys, and tools people know from real life. It dates quickly.

**Typical value:**

- **Rule of thumb:** copy the parts that explain the use, such as knobs and needles. Skip stitching that explains nothing.

**Prompt phrase:**

```text
Design the tuner as a skeuomorphic brass meter: paper dial, thin needle, glass reflection, and a wooden case.
```

**Neighboring words:** *affordance* (a look that shows the use), *flat design* (the reaction against it), *metaphor* (a familiar thing used to explain a new one)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Neumorphism

![A smart home remote. Bad: Only soft shadows: what is a button?. Good: Soft shape plus color and icon contrast.](images/visual-styles/neumorphism.png)

**Look at:** whether you can find what is on and what can be pressed.

**What it is:** A style in which controls look pushed out of the background by one light and one dark shadow.

**When to use it:** Use it for a few large controls. Always add color or contrast for states.

**Typical value:**

- **Sourced:** parts of a control people need to see must have a contrast of at least 3:1 ([W3C, WCAG 2.2, Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)).
- **Rule of thumb:** shadows at ±8 px with 16 px blur, one lighter and one darker than the background.

**Prompt phrase:**

```text
Use soft neumorphic keys, but fill the active one with solid blue, use dark icons, and add text labels.
```

**Neighboring words:** *soft UI* (another name), *embossing* (raising a shape), *affordance* (seeing that it can be pressed)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Bauhaus

![A poster for a theater workshop. Bad: Shapes sprinkled as decoration. Good: Few shapes build one figure.](images/visual-styles/bauhaus.png)

**Look at:** how three basic shapes make a face and a body.

**What it is:** The style of a German design school from 1919 to 1933: circles, squares, and triangles, basic colors, and use before decoration.

**When to use it:** Use it for art, education, architecture, and posters.

**Typical value:**

- **Rule of thumb:** 3 basic shapes, red, yellow, blue, and black on a cream background, and one geometric sans serif.

**Prompt phrase:**

```text
Make a Bauhaus poster: a figure built only from circles, a square, and triangles in red, yellow, blue, and black on cream, text turned 90° at the edge.
```

**Neighboring words:** *constructivism* (its Russian relative), *De Stijl* (its Dutch relative), *geometric sans* (letters built from circles and lines)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Art Deco

![A hotel bar menu cover. Bad: Gold swirls: just "fancy". Good: Fans, steps, and strict symmetry.](images/visual-styles/art-deco.png)

**Look at:** the rays and stepped lines that meet in the middle.

**What it is:** The glamorous style of the 1920s and 1930s with fans, steps, sunbursts, and gold on dark.

**When to use it:** Use it for bars, hotels, cinemas, jewelry, and party invitations.

**Typical value:**

- **Rule of thumb:** strict symmetry, thin repeated lines, one metal color on black, green, or deep blue, and tall narrow capitals.

**Prompt phrase:**

```text
Design an Art Deco cover: mirrored gold sunburst and stepped frame on deep green, tall thin capitals, equal line weights.
```

**Neighboring words:** *Art Nouveau* (the curvy style before it), *streamline moderne* (its smooth later form), *sunburst* (rays from one point)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Art Nouveau

![A label for a flower soap. Bad: Straight frame around a flower. Good: The stem grows into the frame.](images/visual-styles/art-nouveau.png)

**Look at:** the frame. On the right it grows out of the plant.

**What it is:** The style of around 1900 in which frames, letters, and pictures grow like plants.

**When to use it:** Use it for soap, tea, wine, perfume, and book covers.

**Typical value:**

- **Rule of thumb:** long S-curves that swell and thin out, muted greens and golds, dark outlines, no straight lines.

**Prompt phrase:**

```text
Design an Art Nouveau label: a lily whose stem curves into an asymmetrical frame, whiplash lines, olive, gold, and cream, with a dark outline.
```

**Neighboring words:** *whiplash line* (its typical S-curve), *Jugendstil* (the German name), *Arts and Crafts* (its earlier relative)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Memphis

![A party invitation from the 1980s. Bad: Polite pastels in a row. Good: Clashing shapes, squiggles, and stripes.](images/visual-styles/memphis-style.png)

**Look at:** how many patterns meet, and how freely they're turned.

**What it is:** A loud 1980s style of clashing colors, squiggles, stripes, and simple shapes that break good taste on purpose.

**When to use it:** Use it for parties, kids, music, and fun brands. Keep the text itself calm.

**Typical value:**

- **Rule of thumb:** 4 or 5 bright colors plus black and white patterns, shapes turned at random angles, a lot of overlap.

**Prompt phrase:**

```text
Design a Memphis style invitation: black squiggles, dotted and striped shapes in pink, yellow, turquoise, and orange, tilted, with one calm text block.
```

**Neighboring words:** *postmodernism* (its wider movement), *terrazzo* (a speckled pattern), *kitsch* (happy bad taste)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Flat design

![Four app icons. Bad: Gradients, gloss, and bevels everywhere. Good: Plain color areas, clear shapes.](images/visual-styles/flat-design.png)

**Look at:** how fast you recognize each icon at this size.

**What it is:** A style without shadows, gloss, or texture, using only plain color and shape.

**When to use it:** Use it for icons, signs, and small sizes. Add another hint, such as color, for things that can be pressed.

**Typical value:**

- **Rule of thumb:** 2 to 4 flat colors per icon and no gradients. Shapes must read at 24 px.

**Prompt phrase:**

```text
Redraw the four icons flat: one background color, one white shape, one accent, no shadow or gloss.
```

**Neighboring words:** *skeuomorphism* (the opposite), *flat 2.0* (flat with a little shadow), *pictogram* (a sign made of simple shapes)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Y2K aesthetic

![A promo for a music player. Bad: Modern flat card with a pink accent. Good: Chrome, bubbles, and icy blue.](images/visual-styles/y2k.png)

**Look at:** the shiny chrome letters and the glassy blobs.

**What it is:** The shiny, hopeful look of around 2000: chrome, bubbles, see-through plastic, and icy blues.

**When to use it:** Use it for music, fashion, and nostalgia. Keep small text plain.

**Typical value:**

- **Rule of thumb:** silver gradients with a sharp dark line in the middle, round shapes, blue, silver, and pink.

**Prompt phrase:**

```text
Create a Y2K promo: liquid chrome title with a hard horizon line, glossy blue bubbles, star sparkles, and icy gradients.
```

**Neighboring words:** *Frutiger Aero* (its later style with grass and glass), *vaporwave* (1990s irony), *chrome text* (its signature)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Risograph look

![A zine cover with a plant. Bad: Clean digital colors. Good: Two inks, grain, and a slight shift.](images/visual-styles/risograph.png)

**Look at:** the grain inside the colors, and the thin gap where the inks don't meet.

**What it is:** The look of a cheap ink duplicator: few bright inks, grain, and colors slightly out of place.

**When to use it:** Use it for zines, events, and illustrations that should feel handmade.

**Typical value:**

- **Rule of thumb:** 2 or 3 inks, such as fluorescent pink and blue, with 1 to 3 px of shift and visible grain.

**Prompt phrase:**

```text
Give the cover a risograph look: fluorescent pink and medium blue only, multiply overlaps, 2 px misregistration, grainy fills on off-white paper.
```

**Neighboring words:** *misregistration* (inks out of place), *overprint* (inks mixing), *zine* (a small self-made magazine)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Pixel art

![A small ghost game character with a score. Bad: Mixed pixel sizes and blurry edges. Good: One pixel size, hard edges.](images/visual-styles/pixel-art.png)

**Look at:** the size of the squares. On the right they're all the same.

**What it is:** Pictures built from visible squares placed one by one, on one fixed grid.

**When to use it:** Use it for games, badges, and a retro mood.

**Typical value:**

- **Rule of thumb:** draw at 16 × 16 or 32 × 32, scale only by whole numbers, and turn off smoothing.

**Prompt phrase:**

```text
Draw the ghost as 16 × 16 pixel art with 5 colors, scaled exactly 12× with nearest neighbor. Text uses the same pixel size.
```

**Neighboring words:** *nearest neighbor* (scaling without blur), *mixel* (mixed pixel sizes, a mistake), *palette* (the fixed set of colors)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Terminal aesthetic

![A server status page. Bad: Green handwriting on black: a costume. Good: Fixed grid, one font, frames of lines.](images/visual-styles/terminal-aesthetic.png)

**Look at:** the columns. On the right every character stands exactly under another.

**What it is:** A look borrowed from text-only computer screens: one fixed-width font on a strict grid of characters.

**When to use it:** Use it for developer tools, status pages, and games about hackers.

**Typical value:**

- **Rule of thumb:** one monospaced font and one size, 80 characters wide, 2 or 3 colors, and frames drawn with line characters.

**Prompt phrase:**

```text
Use a terminal look: JetBrains Mono 14/20, everything on the character grid, box-drawing frames, amber for warnings only.
```

**Neighboring words:** *monospaced* (all characters equally wide), *TUI* (an app that runs in a terminal), *box-drawing characters* (signs such as ─ and ┐)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Editorial style

![A story about a lighthouse keeper. Bad: Web boxes: photo, title, text, button. Good: Magazine page: scale, columns, details.](images/visual-styles/editorial-style.png)

**Look at:** the huge title, the small caption, and the letter that starts the text.

**What it is:** Making a web page look like a well-set magazine page.

**When to use it:** Use it for stories, portfolios, fashion, and food.

**Typical value:**

- **Rule of thumb:** a very large serif title, 2 or 3 columns, captions, thin lines, and pictures of different sizes.

**Prompt phrase:**

```text
Lay out the story in an editorial style: 84 px high-contrast serif title crossing the photo, a narrow text column with a drop cap, a caption, and thin rules.
```

**Neighboring words:** *longform* (long reading pieces), *spread* (two facing pages), *art direction* (a design made for one story)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Maximalism

![A label for a chili chocolate. Bad: Random stuff: clutter without a plan. Good: Rich layers, one palette, one frame.](images/visual-styles/maximalism.png)

**Look at:** whether the many things share colors and symmetry.

**What it is:** A rich, layered style that fills the space with pattern and detail, but follows strict rules underneath.

**When to use it:** Use it for food, fashion, games, and gifts. It needs one calm spot for the name.

**Typical value:**

- **Rule of thumb:** limit it to 4 or 5 colors, mirror the layout, and keep 15 to 20% calm.

**Prompt phrase:**

```text
Design a maximalist label: mirrored chilies, leaves, and suns in red, pink, gold, and green, filling every corner, with one calm oval for the name.
```

**Neighboring words:** *horror vacui* (the wish to fill every space), *ornament* (decoration), *minimalism* (the opposite)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Vaporwave

![An album cover. Bad: Purple gradient with a sun: generic. Good: Grid floor, striped sun, palm shadows.](images/visual-styles/vaporwave.png)

**Look at:** the striped sun and the grid that runs to the horizon.

**What it is:** An ironic look back at the 1980s and 1990s: pink and turquoise, grid floors, old computers, and classical statues.

**When to use it:** Use it for music, streams, and jokes about nostalgia. It's well known, so add something of your own.

**Typical value:**

- **Rule of thumb:** pink, violet, and turquoise, a perspective grid, a sun cut by stripes, and wide-spaced text.

**Prompt phrase:**

```text
Create a vaporwave cover: sun with horizontal cuts, turquoise perspective grid, violet sky, palm silhouettes, and a wide-spaced title.
```

**Neighboring words:** *synthwave* (its darker, faster relative), *outrun* (the version with cars), *Y2K* (the shiny style of 2000)

<sub>[Example source](examples/visual-styles.pairs)</sub>

## Collage

![A festival poster made from old pictures. Bad: Rectangles side by side. Good: Cut shapes, torn edges, wrong sizes.](images/visual-styles/collage.png)

**Look at:** the cut edges and how things stand in front of each other.

**What it is:** Building a picture from cut-out parts of other pictures and papers.

**When to use it:** Use it for culture, music, magazines, and social posts. Use only pictures you may use.

**Typical value:**

- **Rule of thumb:** 3 to 6 parts, one much too large, visible paper edges, and small hard shadows.

**Prompt phrase:**

```text
Make a paper collage: an oversized cut-out wheel as the sun over a cut mountain, torn colored paper, white cut edges, small hard shadows.
```

**Neighboring words:** *photomontage* (collage with photos), *cut-out* (a thing without its background), *surrealism* (the art movement that loved it)

<sub>[Example source](examples/visual-styles.pairs)</sub>
<!-- pairs:end -->
