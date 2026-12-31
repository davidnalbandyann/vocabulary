<!-- status: samples -->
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
