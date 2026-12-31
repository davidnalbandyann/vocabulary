<!-- status: samples -->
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
