<!-- status: done -->
# Color grading

<!-- pairs:start -->
## Correction before grading

![A lake in the mountains for a travel film. Bad: A mood on top of a yellow cast. Good: First neutral, then the mood.](images/color-grading/correction-vs-grade.png)

**Look at:** the mountains. Do they still look like stone?

**What it is:** First repairing exposure and color, and only then adding a style.

**When to use it:** Always work in this order, in separate steps, so you can change the style later.

**Typical value:**

- **Rule of thumb:** node or layer 1 for exposure, 2 for white balance, 3 for matching, 4 for the look.

**Prompt phrase:**

```text
Correct first: neutral grays, skin on the line, blacks at 2 to 5%. Then add a cool, calm look at 60% strength.
```

**Neighboring words:** *color correction* (repairing), *look* (the style), *node* (one step in the color tool)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Lifted blacks

![A lantern scene from a period film. Bad: Crushed: the night eats the details. Good: Blacks a little raised: soft and deep.](images/color-grading/lifted-blacks.png)

**Look at:** the dark wall and the folds of the robe.

**What it is:** Making the darkest parts slightly brighter than pure black.

**When to use it:** Use it for memories, quiet films, and a printed look. Too much looks like fog.

**Typical value:**

- **Rule of thumb:** lift black to about 3 to 8%, and keep one tiny spot darker.

**Prompt phrase:**

```text
Lift the blacks to about 5% and tint them slightly blue. Keep contrast in the midtones.
```

**Neighboring words:** *crushed blacks* (details lost in black), *toe* (the lower end of the curve), *matte look* (the popular name)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Skin tone line

![A swimmer's interview, with the vectorscope next to it. Bad: Magenta skin, far from the line. Good: Skin lies on the line.](images/color-grading/skin-tone-line.png)

**Look at:** the face, and the bright cloud in the round scope.

**What it is:** A line on the vectorscope where skin of every color lies if it's natural.

**When to use it:** Check it in every shot with faces, especially after adding a strong look.

**Typical value:**

- **Rule of thumb:** the line points to about 11 o'clock, between red and yellow. Darker and lighter skin differ in brightness, hardly in direction.

**Prompt phrase:**

```text
Keep all skin tones on the skin tone line of the vectorscope, even with the teal look on top.
```

**Neighboring words:** *vectorscope* (shows hue and saturation), *hue* (the color's name), *qualifier* (selects only the skin)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Shot matching

![Three shots of the same scene at a lake. Bad: Same minute, three different times of day. Good: Three shots, one afternoon.](images/color-grading/shot-matching.png)

**Look at:** the color of the grass from picture to picture.

**What it is:** Making shots from one scene alike in brightness and color.

**When to use it:** Do it before any look, for every scene with more than one camera or angle.

**Typical value:**

- **Rule of thumb:** choose one shot as the reference. Match exposure first, then white balance, then saturation.

**Prompt phrase:**

```text
Match shots 2 and 3 to shot 1: same exposure on the grass, same white balance, same saturation.
```

**Neighboring words:** *hero shot* (the reference), *still store* (saved frames for comparing), *continuity* (everything fits together)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Teal and orange

![A mechanic in a night garage. Bad: Everything orange, skin included. Good: Cool shadows push the warm skin forward.](images/color-grading/teal-orange.png)

**Look at:** how the face separates from the background.

**What it is:** Blue-green shadows against warm skin, two opposite colors.

**When to use it:** Use it for action, cars, and night cities. Keep it weak, because it's been used very often.

**Typical value:**

- **Rule of thumb:** tint only the shadows, 10 to 20%, and protect the skin with a mask.

**Prompt phrase:**

```text
Push the shadows 15% toward teal and protect the skin. No orange filter over the whole picture.
```

**Neighboring words:** *complementary colors* (opposite on the color wheel), *split toning* (two colors for dark and bright), *color contrast* (difference through color)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Bleach bypass

![An old wagon wheel. Bad: Cheerful colors for a war film. Good: Little color, hard contrast, silver light.](images/color-grading/bleach-bypass.png)

**Look at:** the green of the grass and the brightest spots.

**What it is:** A look from film labs: a silver layer stays in the film, so colors fade and contrast rises.

**When to use it:** Use it for war, winter, and harsh stories.

**Typical value:**

- **Rule of thumb:** saturation down by 40 to 60%, contrast up by 20 to 40%, highlights slightly cool.

**Prompt phrase:**

```text
Give it a bleach bypass look: saturation minus 50%, strong contrast, bright silver highlights, visible grain.
```

**Neighboring words:** *desaturation* (less color), *silver retention* (the chemical reason), *film emulation* (imitating real film)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Day for night

![A hut at a lake, filmed in the afternoon. Bad: Daylight, just darker. Good: Blue, little color, a lamp is on.](images/color-grading/day-for-night.png)

**Look at:** the window of the hut and the color of the whole picture.

**What it is:** Making a shot filmed by day look like night.

**When to use it:** Use it for landscapes that are too large to light at night.

**Typical value:**

- **Rule of thumb:** exposure down 2 stops, saturation down by half, shift to blue, replace the sky, and add a few warm lights.

**Prompt phrase:**

```text
Turn it into day for night: 2 stops darker, desaturated, blue, no visible sun, warm light in the window.
```

**Neighboring words:** *American night* (the old name), *moonlight* (the light it imitates), *sky replacement* (a new sky)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Power window

![An old radio in a short documentary. Bad: The whole picture brighter: flat. Good: Only the radio gets more light.](images/color-grading/power-window.png)

**Look at:** the corners compared with the radio.

**What it is:** A soft-edged shape that changes color or brightness only inside or outside of it.

**When to use it:** Use it to lead the eye, rescue a dark face, or calm a bright window.

**Typical value:**

- **Rule of thumb:** a very soft edge, about a third to half a stop. If people see the window, it's too strong.

**Prompt phrase:**

```text
Add a soft oval window on the radio, half a stop brighter, and bring the surroundings down by half a stop.
```

**Neighboring words:** *mask* (another word), *tracking* (the shape follows the movement), *dodge and burn* (the darkroom version)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Saturation restraint

![Houses of a village seen from above. Bad: All colors shout at once. Good: One color may be loud.](images/color-grading/saturation-restraint.png)

**Look at:** which house you notice first.

**What it is:** Keeping most colors calm, so that one strong color leads the eye.

**When to use it:** Use it for travel, food, and fashion, and whenever a picture feels cheap.

**Typical value:**

- **Rule of thumb:** lower overall saturation by 10 to 25%, and raise only the hue that matters.

**Prompt phrase:**

```text
Lower the overall saturation by 20% and keep only the orange houses strong. No neon greens.
```

**Neighboring words:** *vibrance* (raises only pale colors), *HSL* (hue, saturation, brightness), *color accent* (the one loud color)

<sub>[Example source](examples/color-grading.pairs)</sub>

## Log footage

![A lake shot from a cinema camera. Bad: Log without a conversion: gray soup. Good: Converted to the right color space.](images/color-grading/log-footage.png)

**Look at:** the darkest and brightest parts.

**What it is:** A flat, gray recording that keeps more detail in dark and bright parts and has to be converted.

**When to use it:** Use it if you'll grade the video. For a quick upload, film in a standard profile.

**Typical value:**

- **Rule of thumb:** expose a little brighter than usual, about 1 stop, and always record in 10 bit.

**Prompt phrase:**

```text
Convert the log footage to Rec. 709 with the camera maker's transform first, then grade. Don't just raise the contrast.
```

**Neighboring words:** *Rec. 709* (the standard for normal screens), *dynamic range* (from darkest to brightest), *10 bit* (fine color steps)

<sub>[Example source](examples/color-grading.pairs)</sub>
<!-- pairs:end -->
