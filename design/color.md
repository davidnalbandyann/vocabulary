<!-- status: done -->
# Color

## Contrast ratio

![Two identical pricing cards. Bad: secondary text is pale gray and hard to read. Good: the same text is dark gray and readable.](images/color/contrast-ratio.png)

**Look at:** the billing note under the button. On the left you could miss that your card gets charged.

**What it is:** How far apart two colors are in lightness, from 1:1 (identical) to 21:1 (black on white).

**When to use it:** Check it for all text, especially gray secondary text, placeholders, and text over photos.

**Typical value:**

- **Sourced:** at least 4.5:1 for text, or 3:1 for large text, for WCAG level AA ([WCAG 2.2, 1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum)). Large means 24px, or about 18.5px when bold ([W3C guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).

**Prompt phrase:**

```text
Darken the secondary text until it has at least a 4.5:1 contrast ratio against its background. Keep the hue, and don't change the headings.
```

**Neighboring words:** *relative luminance* (the brightness WCAG measures), *tint* (mixed with white), *muted text*

<sub>[Example source](examples/color/contrast-ratio.html)</sub>

## Hue interpolation

![The same festival poster with a blue to yellow gradient. Bad: the middle is muddy gray. Good: the middle runs through violet, magenta, and orange.](images/color/hue-interpolation.png)

**Look at:** the middle of the poster. Both gradients have exactly the same two end colors.

**What it is:** The route a gradient takes between two colors: straight across, through gray, or around the color wheel, through vivid hues.

**When to use it:** Set it whenever a gradient joins two very different hues and its middle looks dirty. For a quieter blend with no extra hues, use Oklab instead.

**Typical value:**

- **Sourced:** the CSS spec recommends OkLCh when you want to avoid graying out, Oklab for even steps, and calls sRGB mixes “overly dark or greyish” ([CSS Color 4](https://www.w3.org/TR/css-color-4/#interpolation-space)).
- **Sourced:** choose the direction with `shorter`, `longer`, `increasing`, or `decreasing hue` ([CSS Color 4](https://www.w3.org/TR/css-color-4/#hue-interpolation)).

**Prompt phrase:**

```text
Interpolate the gradient in OkLCh with increasing hue, from #1D2BFF to #FFD400, so it travels through violet, magenta, and orange. There should be no gray dead zone in the middle.
```

**Neighboring words:** *chroma* (how vivid a color is), *gray dead zone* (the dull middle of a bad gradient), *banding* (visible steps in a gradient)

<sub>[Example source](examples/color/hue-interpolation.html)</sub>

## Bezold effect

![The same patterned rug twice. Bad: black lines make every color look darker. Good: cream lines make the same colors look lighter.](images/color/bezold-effect.png)

**Look at:** any one red diamond. The red is the same color code on both sides. Only the lines between the shapes changed.

**What it is:** An illusion where changing one color in a fine pattern makes all the other colors seem to change too.

**When to use it:** Use it to shift the mood of a pattern, map, chart, or tiled illustration by editing one color. Black is not always wrong. It is wrong here because the rug should feel light.

**Typical value:**

- **Sourced:** Wilhelm von Bezold noticed it while looking for ways to change a rug design by replacing a single color ([Wikipedia](https://en.wikipedia.org/wiki/Bezold_effect)).
- **Rule of thumb:** it needs small, mixed areas of color. In large blocks the opposite happens, and neighbors push each other apart.

**Prompt phrase:**

```text
Use the Bezold effect: keep all five fills exactly as they are and change only the linework from black to warm cream #FFF3DF, so the whole pattern reads lighter.
```

**Neighboring words:** *simultaneous contrast* (large neighboring colors push each other apart), *assimilation* (small neighboring colors blend toward each other), *optical mixing* (tiny dots that blend in the eye)

<sub>[Example source](examples/color/bezold-effect.html)</sub>

<!-- pairs:start -->
## 60-30-10

![A living room corner drawn as flat shapes. Bad: Three colors in equal parts: they fight. Good: 60% sand, 30% blue, 10% orange.](images/color/sixty-thirty-ten.png)

**Look at:** how much area each color takes.

**What it is:** Dividing a palette into a main color, a supporting color, and a small accent.

**When to use it:** Use it for rooms, posters, slides, and interfaces. In apps the 60% is usually neutral.

**Typical value:**

- **Rule of thumb:** 60, 30, and 10 percent of the area. The accent marks only what matters.

**Prompt phrase:**

```text
Use sand for 60% of the area, deep blue for 30%, and orange for at most 10%, only on the lamp and one cushion.
```

**Neighboring words:** *accent color* (the small strong one), *dominant color* (the largest one), *palette* (all colors used)

<sub>[Example source](examples/color.pairs)</sub>

## Accent color

![A course page. Bad: Accent on everything: means nothing. Good: Accent only on the next step.](images/color/accent-color.png)

**Look at:** where the pink is. On the right it answers "what do I do next?"

**What it is:** One strong color saved for the most important thing.

**When to use it:** Use it for the main action, the current item, and links, and never for decoration.

**Typical value:**

- **Rule of thumb:** at most 10% of the area, with a contrast of 3:1 or more to its surroundings.

**Prompt phrase:**

```text
Use pink #d6246e only for the main button and the current lesson. Everything else stays gray, black, and white.
```

**Neighboring words:** *brand color* (may or may not be the accent), *semantic color* (a color with fixed meaning), *isolation effect* (why it works)

<sub>[Example source](examples/color.pairs)</sub>

## Semantic color

![Three status messages. Bad: Red for success, green for danger. Good: Colors match what people expect.](images/color/semantic-color.png)

**Look at:** read only the colors, not the words.

**What it is:** Colors with a fixed meaning, such as red for errors and green for success.

**When to use it:** Use it for states and alerts. Always add an icon or word, because about 1 in 12 men can't tell red from green well.

**Typical value:**

- **Sourced:** color must not be the only way to show information ([W3C, WCAG 2.2, Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)).
- **Rule of thumb:** red for errors, amber for warnings, green for success, blue for information. Never use them as decoration.

**Prompt phrase:**

```text
Define semantic colors: danger, warning, success, and info, each with a background, border, and text shade, always with an icon.
```

**Neighboring words:** *status* (the state of something), *color blindness* (why icons are needed), *token* (a named value such as color-danger)

<sub>[Example source](examples/color.pairs)</sub>

## Simultaneous contrast

![Two gray birds, one on orange and one on blue. Bad: Same gray twice, but they look different. Good: Gray adjusted: now they look the same.](images/color/simultaneous-contrast.png)

**Look at:** the two birds. On the left both are exactly #8d8d8d, but one looks bluish and one looks warm.

**What it is:** A color seems to shift toward the opposite of the color around it.

**When to use it:** Check it for icons and text on colored backgrounds and for product colors.

**Typical value:**

- **Rule of thumb:** correct by eye with small shifts of hue and lightness, 2 to 5 steps. Trust your eyes, not the color picker.

**Prompt phrase:**

```text
Adjust the gray icon separately for each background, so it looks equally neutral on orange and on blue.
```

**Neighboring words:** *Bezold effect* (one color changes the look of a pattern), *successive contrast* (afterimages), *color constancy* (seeing the same color in different light)

<sub>[Example source](examples/color.pairs)</sub>

## Chromostereopsis

![A club night poster. Bad: Red on blue: the letters seem to swim. Good: One color made pale: letters stand still.](images/color/chromostereopsis.png)

**Look at:** the edges of the letters. Pure red and pure blue seem to lie at different depths.

**What it is:** An unsteady depth effect that appears when pure red and pure blue touch.

**When to use it:** Avoid it for text and lines. Use it on purpose only for art and posters.

**Typical value:**

- **Rule of thumb:** never put saturated red, blue, or green directly on each other. Make one of them very light, very dark, or gray.

**Prompt phrase:**

```text
Don't put red text on blue. Use the pale pink #ffd9de on the blue instead, or separate the colors with white.
```

**Neighboring words:** *color vibration* (edges that shimmer), *saturation* (how pure a color is), *equiluminance* (colors equally bright)

<sub>[Example source](examples/color.pairs)</sub>

## Tinted neutrals

![A coffee roaster's shop page. Bad: Pure grays: cold and lifeless. Good: Grays with a drop of the brand's brown.](images/color/tinted-neutrals.png)

**Look at:** the background and borders, next to the brown photo.

**What it is:** Grays mixed with a little of the main color, so everything looks related.

**When to use it:** Use it for backgrounds, borders, and text around a strong brand color.

**Typical value:**

- **Rule of thumb:** use the brand's hue with very low chroma: 0.005 to 0.02 in OKLCH.

**Prompt phrase:**

```text
Build the gray scale from the brand hue 55 with chroma 0.012 in OKLCH, in 10 steps from 98% to 18% lightness.
```

**Neighboring words:** *warm gray* (gray leaning to orange), *cool gray* (gray leaning to blue), *chroma* (the strength of a color)

<sub>[Example source](examples/color.pairs)</sub>

## Off-black

![An evening program with a colored cover. Bad: Pure black: a hole in the page. Good: Deep ink: rich and soft.](images/color/off-black.png)

**Look at:** the dark background. On the right it has depth and warmth.

**What it is:** A very dark color used in place of pure black.

**When to use it:** Use it for text, dark themes, and shadows. Keep pure black for OLED power saving and print.

**Typical value:**

- **Rule of thumb:** lightness 12 to 20% in OKLCH with a small tint of the main color.

**Prompt phrase:**

```text
Replace #000 with the ink color #1a1030 for backgrounds, and use #2a2140 for raised areas.
```

**Neighboring words:** *rich black* (print black mixed from several inks), *halation* (bright text glowing on black), *tinted neutrals* (the same idea for grays)

<sub>[Example source](examples/color.pairs)</sub>

## Perceptual uniformity

![A row of eight colored calendar tags. Bad: HSL, same lightness: yellow blinds, blue sinks. Good: OKLCH, same lightness: equal strength.](images/color/perceptual-uniformity.png)

**Look at:** squint. On the left some tags glow and some sink. On the right all look equally strong.

**What it is:** A color model in which equal numbers look equally light and equally strong to the eye.

**When to use it:** Use it to build palettes, charts, and tags in many hues.

**Typical value:**

- **Sourced:** OKLCH describes a color by lightness, chroma, and hue, and is meant to be closer to what we see ([MDN, oklch()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/oklch)).
- **Rule of thumb:** keep lightness and chroma fixed and change only the hue, in steps of 360 divided by the number of colors.

**Prompt phrase:**

```text
Generate 8 tag colors in OKLCH with lightness 0.72, chroma 0.13, and hues spaced evenly by 45 degrees.
```

**Neighboring words:** *OKLCH* (the model CSS offers), *HSL* (older and uneven), *gamut* (the colors a screen can show)

<sub>[Example source](examples/color.pairs)</sub>

## Tonal palette

![A color ramp and a small card built from it. Bad: Random blues picked one by one. Good: One blue in ten even steps.](images/color/tonal-palette.png)

**Look at:** the row of blues. On the right each step is equally large.

**What it is:** One color in about ten steps from very light to very dark.

**When to use it:** Build one per brand and status color, so every part of the interface has a fitting shade.

**Typical value:**

- **Sourced:** Carbon uses ten steps per color, numbered 10 to 100 ([IBM Carbon, Color](https://carbondesignsystem.com/elements/color/overview/)).
- **Rule of thumb:** 10 or 11 steps. Text on step 10 to 20 uses step 70 or darker.

**Prompt phrase:**

```text
Create a 10-step tonal palette for blue 260 in OKLCH, from 97% to 20% lightness, with the highest chroma in the middle.
```

**Neighboring words:** *ramp* (another word for the row), *shade* (a darker step), *tint* (a lighter step)

<sub>[Example source](examples/color.pairs)</sub>

## Color temperature contrast

![A cabin by a lake at dusk. Bad: All blue: flat and cold. Good: One warm window in a cold world.](images/color/temperature-contrast.png)

**Look at:** the small orange window.

**What it is:** Setting warm colors against cool ones, so the smaller part glows.

**When to use it:** Use it for evening scenes, covers, and any screen with one inviting spot.

**Typical value:**

- **Rule of thumb:** 80 to 90% of one temperature and 10 to 20% of the other.

**Prompt phrase:**

```text
Keep the whole scene in cool blue, and make the cabin window the only warm light, orange #ffa640.
```

**Neighboring words:** *complementary colors* (opposites on the wheel), *accent* (the small strong part), *white balance* (the overall warmth of a photo)

<sub>[Example source](examples/color.pairs)</sub>

## Limited palette

![An illustrated island poster. Bad: Twelve colors: a toy box. Good: Four colors: a mood.](images/color/limited-palette.png)

**Look at:** count the colors.

**What it is:** Using only a few colors on purpose.

**When to use it:** Use it for illustrations, brands, and posters. It makes different pictures feel like one family.

**Typical value:**

- **Rule of thumb:** 3 to 5 colors, with clear steps from light to dark.

**Prompt phrase:**

```text
Draw the island with only four colors: ink #1b2a49, coral #ef6f53, sand #f6dfb5, and teal #3f8f8b. Shade by using another palette color.
```

**Neighboring words:** *spot color* (one special printing ink), *monochrome* (one color in many shades), *duotone* (two colors)

<sub>[Example source](examples/color.pairs)</sub>

## Duotone

![Three photos on a lecture poster. Bad: Three photos, three moods. Good: Two inks: now they're one series.](images/color/duotone.png)

**Look at:** whether the pictures look like they belong together.

**What it is:** Printing or coloring a photo with only two colors, one for the darks and one for the lights.

**When to use it:** Use it to unite photos of different quality and to set text on top.

**Typical value:**

- **Rule of thumb:** one dark, one light color with at least 7:1 between them. Raise the photo's contrast first.

**Prompt phrase:**

```text
Map all photos to a duotone: shadows #2b0b5e, highlights #ffcf5c. Increase contrast by 20% before.
```

**Neighboring words:** *gradient map* (the tool that does it), *monochrome* (one color), *halftone* (tones made of dots)

<sub>[Example source](examples/color.pairs)</sub>

## Scrim

![A travel cover with white text on a mountain photo. Bad: White text lost in bright rocks. Good: A soft dark gradient carries the text.](images/color/scrim.png)

**Look at:** the title and its background.

**What it is:** A see-through dark layer between a photo and the text on it, called a scrim.

**When to use it:** Use it whenever text sits on a photo you can't control, such as uploads.

**Typical value:**

- **Sourced:** large text needs at least 3:1 against what's behind it, small text 4.5:1 ([W3C, WCAG 2.2, Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).
- **Rule of thumb:** a gradient from 0 to 65% black over the lower 60%, with an eased curve so no edge shows.

**Prompt phrase:**

```text
Add a scrim under the text: a gradient from transparent at 40% height to 70% black at the bottom, using 5 eased stops.
```

**Neighboring words:** *overlay* (a flat layer over everything), *vignette* (dark corners), *protection gradient* (another name)

<sub>[Example source](examples/color.pairs)</sub>

## Gamut clipping

![A poppy with very bright red petals. Bad: Colors cut off: petals become one flat patch. Good: Colors compressed: folds survive.](images/color/gamut-clipping.png)

**Look at:** the inside of the petals.

**What it is:** Losing detail when colors are stronger than the screen or printer can show.

**When to use it:** Check it for bright flowers, neon, sunsets, and prints.

**Typical value:**

- **Sourced:** CSS can use wide colors through display-p3, and screens that can't show them get the nearest color ([W3C CSS, CSS Color 4](https://drafts.csswg.org/css-color-4)).
- **Rule of thumb:** reduce the chroma of the strongest colors by 10 to 20% and keep differences between them.

**Prompt phrase:**

```text
Convert the picture with perceptual gamut mapping and lower the red's chroma by 15%, so the folds in the petals stay visible.
```

**Neighboring words:** *Display P3* (a wider set of colors on newer screens), *soft proof* (a preview of the print), *saturation* (color strength)

<sub>[Example source](examples/color.pairs)</sub>

## Muddy midpoint

![Two gradient banners. Bad: Yellow to blue turns gray in the middle. Good: One extra stop keeps it bright.](images/color/muddy-midpoint.png)

**Look at:** the middle of the gradient.

**What it is:** The dull gray zone that appears when a gradient mixes two opposite colors.

**When to use it:** Check every gradient between colors far apart on the color wheel.

**Typical value:**

- **Rule of thumb:** add a middle stop with a bright color between them, or mix in OKLCH, which goes around the wheel.

**Prompt phrase:**

```text
Blend yellow to blue through a bright green-teal stop at 50%, so the middle never turns gray.
```

**Neighboring words:** *hue interpolation* (the way a gradient travels), *color stop* (a fixed color in a gradient), *banding* (visible steps)

<sub>[Example source](examples/color.pairs)</sub>

## Color banding

![A dark gradient behind a music title. Bad: Visible stripes in the sky. Good: Fine noise hides the steps.](images/color/color-banding.png)

**Look at:** the background. On the left it has rings like a tree.

**What it is:** Visible steps in what should be a smooth change of color.

**When to use it:** Watch for it in dark gradients, glows, and compressed video.

**Typical value:**

- **Rule of thumb:** add 1 to 3% noise over the gradient. More color steps (10-bit) also help.

**Prompt phrase:**

```text
Add a 2% monochrome noise layer over the dark gradient to hide banding.
```

**Neighboring words:** *dithering* (mixing dots to fake more colors), *posterization* (strong, intended steps), *film grain* (noise for the look)

<sub>[Example source](examples/color.pairs)</sub>

## Dark mode desaturation

![A dark calendar app. Bad: Same strong colors on black: they glare. Good: Lighter, softer versions for dark.](images/color/dark-mode-desaturation.png)

**Look at:** the colored blocks. On the left they seem to glow and the text on them flickers.

**What it is:** Using lighter and less saturated colors on dark backgrounds.

**When to use it:** Use it for every accent and status color in a dark theme.

**Typical value:**

- **Rule of thumb:** lower the chroma by 20 to 40% and raise the lightness. Text on them turns dark.

**Prompt phrase:**

```text
For dark mode, map accents to their lighter tones: lightness 0.8 and chroma 0.1 in OKLCH, with dark text on top.
```

**Neighboring words:** *tonal palette* (where the lighter version comes from), *halation* (glowing edges), *elevation in dark mode* (lighter means closer)

<sub>[Example source](examples/color.pairs)</sub>

## Color-blind safe pairs

![A tide chart with two lines, simulated for color blindness. Bad: Red and green, as red-green blind people see. Good: Blue and orange stay different.](images/color/color-blind-safe.png)

**Look at:** whether you can tell the two lines apart without the legend.

**What it is:** Choosing colors that stay different for people who see colors differently.

**When to use it:** Use it for charts, maps, games, and status colors.

**Typical value:**

- **Sourced:** about 1 in 12 men and 1 in 200 women have a color vision deficiency ([Colour Blind Awareness](https://www.colourblindawareness.org/colour-blindness/)).
- **Rule of thumb:** blue with orange is safe. Also change lightness, line style, or shape.

**Prompt phrase:**

```text
Use blue #0072b2 and orange #e69f00 for the two lines, make one dashed, and label both directly at the line.
```

**Neighboring words:** *deuteranopia* (the most common strong form), *redundant encoding* (showing the same thing in two ways), *use of color* (the WCAG rule)

<sub>[Example source](examples/color.pairs)</sub>

## Arbitrary color

![A lighthouse illustration. Bad: Natural colors: correct and ordinary. Good: Pink sea, green sky: unforgettable.](images/color/arbitrary-color.png)

**Look at:** how fast each picture stays in your memory.

**What it is:** Giving things colors they don't have in nature, to set a mood.

**When to use it:** Use it for covers, music, and brands that want to stand out. Keep light and dark in the right places, so it still reads.

**Typical value:**

- **Rule of thumb:** change hues freely, but keep the lightness of each area.

**Prompt phrase:**

```text
Paint the lighthouse scene in arbitrary color: green sky, hot pink sea, and yellow tower. Keep the original light and dark values.
```

**Neighboring words:** *Fauvism* (the painters who made this famous), *local color* (a thing's normal color), *value structure* (the pattern of light and dark)

<sub>[Example source](examples/color.pairs)</sub>

## Tint layering

![Three colored cards with secondary text. Bad: Fixed gray text on every color. Good: Text is a dark shade of its background.](images/color/tint-layering.png)

**Look at:** the small text on each card.

**What it is:** Using a darker or lighter shade of the background's own color for text on it, instead of gray.

**When to use it:** Use it for secondary text on colored cards, banners, and buttons.

**Typical value:**

- **Rule of thumb:** keep the hue, change lightness by at least 45 points, and check for 4.5:1.

**Prompt phrase:**

```text
On colored cards don't use gray text. Use the same hue at 30% lightness for secondary text.
```

**Neighboring words:** *opacity text* (see-through white or black, often dull), *tonal palette* (the source of the shades), *contrast ratio* (must still pass)

<sub>[Example source](examples/color.pairs)</sub>

## Analogous scheme

![A gelato shop sign. Bad: Hues from all over the wheel. Good: Neighbors: pink, red, orange.](images/color/analogous-scheme.png)

**Look at:** how calm or loud the scoops look together.

**What it is:** A palette of colors that sit next to each other on the color wheel.

**When to use it:** Use it for a calm, warm, or natural mood. Add one opposite color if you need an accent.

**Typical value:**

- **Rule of thumb:** stay within 60 to 90 degrees of the wheel, and vary lightness.

**Prompt phrase:**

```text
Use an analogous scheme from hue 350 to 50: raspberry, coral, apricot, and cream. No blue or green.
```

**Neighboring words:** *complementary* (opposites), *triadic* (three evenly spaced), *hue* (the position on the wheel)

<sub>[Example source](examples/color.pairs)</sub>

## Contrast of extension

![A theater ticket in yellow and violet. Bad: Half yellow, half violet: yellow wins. Good: A little yellow balances much violet.](images/color/contrast-of-extension.png)

**Look at:** the size of the yellow area.

**What it is:** Balancing colors by area: a bright color needs less space than a dark one.

**When to use it:** Use it when two strong colors fight.

**Typical value:**

- **Sourced:** Goethe's light values, used by Johannes Itten, give areas of 1:3 for yellow to violet, 1:2 for orange to blue, and 1:1 for red to green ([OLLI color theory handout](https://www.olli-dc.org/uploads/PDFs/2024_Spring/599_Miklitsch/599colortheoryweek3handout.pdf)).

**Prompt phrase:**

```text
Balance the two colors by area: about a quarter yellow and three quarters violet.
```

**Neighboring words:** *60-30-10* (a simpler area rule), *visual weight* (why bright colors count more), *complementary colors* (opposites)

<sub>[Example source](examples/color.pairs)</sub>

## Grayscale check

![A colored banner above its own grayscale copy. Bad: In gray, button and text vanish. Good: In gray, everything still works.](images/color/grayscale-check.png)

**Look at:** the lower, gray half.

**What it is:** Removing all color to check whether light and dark alone carry the design.

**When to use it:** Do it for every palette, chart, and poster. It also shows how a black-and-white print will look.

**Typical value:**

- **Rule of thumb:** neighbors should differ by at least 25 points of lightness.

**Prompt phrase:**

```text
Check the banner in grayscale. The button must be at least 30 lightness points away from the background.
```

**Neighboring words:** *value* (how light or dark something is), *equiluminance* (different colors, same lightness), *contrast ratio* (the measurable version)

<sub>[Example source](examples/color.pairs)</sub>
<!-- pairs:end -->
