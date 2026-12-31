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

<sub>[Example source](examples/color/contrast-ratio.html)</sub>
