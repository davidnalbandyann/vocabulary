<!-- status: done -->
# Kinetic type

## Mask reveal

![A three-line headline animates in. Bad: the lines slide up over the paragraph below. Good: each line rises into view from behind an invisible edge.](images/kinetic-type/mask-reveal.gif)

**Look at:** the paragraph under the headline. On the left the moving words cross over it; on the right they appear only inside their own line.

**What it is:** Text that slides into view from behind an invisible edge, so you only see the part that has crossed it.

**When to use it:** Use it for a headline or title card that deserves attention. Split by line for calm, by word for energy. Don't use it on body text.

**Typical value:**

- **Sourced:** clip each line in its own wrapper with `overflow: clip`; GSAP's SplitText does this with `mask: "lines"` ([GSAP's SplitText notes](https://github.com/greensock/gsap-skills/blob/main/skills/gsap-plugins/SKILL.md)).
- **Rule of thumb:** 600 to 900 ms per line with a strong ease-out, 80 to 120 ms between lines. Leave room under the line so letters like g and y aren't cut off.

**Prompt phrase:**

```text
Reveal the headline line by line with a mask: each line starts fully below its own clipped line box and slides up over 800ms with a strong ease-out, 110ms apart. Don't fade it, and don't clip the descenders.
```

**Neighboring words:** *descender* (the tail of g or y), *clipping mask* (a shape that hides what's outside it), *tracking* (spacing across a word)

<sub>[Example source](examples/kinetic-type/mask-reveal.tsx)</sub>

## Slit-scan

![A poster reading All Nite Long turns around. Bad: the whole poster turns at once like a flat card. Good: each strip turns a little later than the one above, so the words twist like a ribbon.](images/kinetic-type/slit-scan.gif)

**Look at:** the bottom line of type. On the right it is still finishing the turn that the top line has already left behind.

**What it is:** An effect where each thin strip of the picture shows a slightly different moment in time.

**When to use it:** Use it for title cards, music visuals, and short loops where the type is the image. Skip it for text people must read quickly.

**Typical value:**

- **Sourced:** Douglas Trumbull used a slit-scan machine for the Star Gate sequence in *2001: A Space Odyssey* ([BFI](https://www.bfi.org.uk/news/douglas-trumbull-1942-2022)).
- **Rule of thumb:** spread the delay so the last strip runs a quarter to a half of a loop behind the first. This example uses 38%, in 4px strips.

**Prompt phrase:**

```text
Apply a vertical slit-scan to the spinning headline: cut it into 4px rows and delay each row 10 ms more than the row above, so the type twists like a ribbon. Seamless 3 s loop.
```

**Neighboring words:** *time displacement* (the same idea, driven by a grayscale map), *rolling shutter* (the accidental version in phone cameras), *datamosh* (smearing from broken video frames)

<sub>[Example source](examples/kinetic-type/slit-scan.tsx)</sub>

<!-- pairs:start -->
## Per-letter animation

![The title of a circus poster. Bad: The word slides in as one block. Good: Letter after letter drops into place.](images/kinetic-type/per-letter.gif)

**Look at:** the letters in the first half second.

**What it is:** Animating each letter of a word separately, with a small delay between them.

**When to use it:** Use it for short titles of 1 to 3 words. Never for sentences, because reading gets hard.

**Typical value:**

- **Rule of thumb:** 20 to 40 ms from letter to letter, with a total under 600 ms.

**Prompt phrase:**

```text
Drop the letters in one by one, 35 ms apart, each with a small overshoot and a random tilt of up to 12 degrees.
```

**Neighboring words:** *per-word animation* (for longer lines), *stagger* (the delay), *split text* (cutting text into parts)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Tracking animation

![The title of a film about the deep sea. Bad: The title just stands there. Good: Letters drift apart, very slowly.](images/kinetic-type/tracking-animation.gif)

**Look at:** the gaps between the letters.

**What it is:** Slowly changing the space between letters while the title is on screen.

**When to use it:** Use it for calm, large, or uneasy titles in capitals. Move it slowly enough that people feel it rather than see it.

**Typical value:**

- **Rule of thumb:** from 0.2 to 0.3 em over 3 to 5 s, with constant speed. Keep the center fixed.

**Prompt phrase:**

```text
Let the title's letter spacing grow from 0.18 em to 0.3 em over 4 s, linear, centered, with a 600 ms fade-in.
```

**Neighboring words:** *letter-spacing* (the value), *moving hold* (almost still but alive), *slow push-in* (the camera version)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Typewriter effect

![A letter from a lighthouse keeper. Bad: Each letter after exactly 54 ms. Good: Uneven, with pauses at commas.](images/kinetic-type/typewriter.gif)

**Look at:** the pause after the comma and the full stop.

**What it is:** Letters appear one after another, as if someone were typing.

**When to use it:** Use it for letters, terminals, and characters that think. Keep it short.

**Typical value:**

- **Rule of thumb:** 40 to 90 ms per letter, varied by about 40%, 250 ms after a comma and 500 ms after a full stop.

**Prompt phrase:**

```text
Type the line at about 60 ms per letter with random variation, pause 250 ms at commas, and blink the cursor while waiting.
```

**Neighboring words:** *stepped reveal* (the simple version), *caret* (the blinking line), *text speed* (the game setting)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Baseline rise

![The opening line of a magazine film. Bad: The lines float in from empty space. Good: Lines rise from behind their baseline.](images/kinetic-type/baseline-rise.gif)

**Look at:** the lower edge of each line. The letters are cut off there.

**What it is:** Lines of text that rise from an invisible edge at their own baseline.

**When to use it:** Use it for titles and quotes that should look elegant.

**Typical value:**

- **Rule of thumb:** 600 to 900 ms per line with a strong ease-out, and 80 to 120 ms from line to line.

**Prompt phrase:**

```text
Reveal each line from below behind a mask at its baseline, 800 ms, cubic-bezier(0.16, 1, 0.3, 1), 100 ms apart.
```

**Neighboring words:** *mask reveal* (the general technique), *line by line* (the unit), *clipping* (what hides the letters)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Scale punch

![A trailer for a football match. Bad: Three words at one size. Good: The key word jumps out on its beat.](images/kinetic-type/scale-punch.gif)

**Look at:** the size of the third word at the moment it appears.

**What it is:** A short jump in size on the word that matters.

**When to use it:** Use it once per sentence, on the beat or on the spoken word.

**Typical value:**

- **Rule of thumb:** from 130 to 100% within 4 to 6 frames, with the word 1.5 to 3 times larger than its neighbors.

**Prompt phrase:**

```text
Punch the word NOISE in at 160%, settling to 100% in 5 frames, on the beat, with a 4 px shake.
```

**Neighboring words:** *impact* (the hit), *emphasis* (what it's for), *slam* (the louder version)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Text on a path

![A neon sign for a noodle bar. Bad: Straight line across the bowl. Good: The words run around the rim.](images/kinetic-type/text-on-path.gif)

**Look at:** how the words follow the bowl.

**What it is:** Setting letters along a curve and moving them on it.

**When to use it:** Use it for badges, logos, seals, and endless running lines.

**Typical value:**

- **Sourced:** in SVG it's the textPath element ([MDN, textPath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath)).
- **Rule of thumb:** add 5 to 10% letter spacing on the outside of a curve, and avoid tight curves for long words.

**Prompt phrase:**

```text
Run the text around the circle at one turn per 10 s, letters standing on the outside, with a small star between the repeats.
```

**Neighboring words:** *circular type* (text in a ring), *marquee* (text running in a line), *motion path* (the same for objects)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Rolling digits

![A counter of saved trees. Bad: Whole number replaced: what changed?. Good: Only the changed digits roll.](images/kinetic-type/text-count.gif)

**Look at:** the digits that stay still.

**What it is:** Showing a changing number by moving only the digits that differ.

**When to use it:** Use it for prices, scores, and counters.

**Typical value:**

- **Rule of thumb:** 250 to 400 ms per change, tabular figures, and up for more, down for less.

**Prompt phrase:**

```text
Roll only the changed digits upward in 300 ms, with tabular figures, so nothing shifts sideways.
```

**Neighboring words:** *odometer* (the rolling numbers in a car), *tabular figures* (digits of equal width), *count-up* (from zero to the value)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Variable font animation

![The word "breathe" in a meditation app. Bad: Scaled up: letters bump into each other. Good: Weight flows through the word.](images/kinetic-type/variable-font-animation.gif)

**Look at:** the thickness of the letters and the width of the whole word.

**What it is:** Animating the axes of a variable font, such as weight or width.

**When to use it:** Use it for logos, sound, and calm loops.

**Typical value:**

- **Sourced:** CSS can animate font-variation-settings between two lists with the same axes ([MDN, font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variation-settings)).
- **Rule of thumb:** move one axis at a time, over 1.5 to 4 s for calm loops.

**Prompt phrase:**

```text
Let a wave of weight, from 200 to 900, run through the letters every 2.4 s while each letter's place stays fixed.
```

**Neighboring words:** *variable font* (one file, many styles), *axis* (one adjustable property), *grade* (weight without a change in width)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Scramble reveal

![A code name in a spy game. Bad: All letters flicker for the whole time. Good: Fixed from left to right, readable early.](images/kinetic-type/scramble-reveal.gif)

**Look at:** how soon you can read the first letters.

**What it is:** Letters change at random until each one stops at the right sign.

**When to use it:** Use it for technology, secrets, and data. Only for short words.

**Typical value:**

- **Rule of thumb:** 30 to 60 ms per change, 400 to 800 ms in total, each letter fixed 40 ms after the one before.

**Prompt phrase:**

```text
Decode the name from left to right: random letters at 25 per second, one fixed every 70 ms, in a monospaced font.
```

**Neighboring words:** *decode effect* (another name), *glitch* (broken signal), *monospace* (keeps the width stable)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Karaoke highlight

![The words of a sea shanty. Bad: The whole line at once. Good: Each word lights up as it's sung.](images/kinetic-type/karaoke-highlight.gif)

**Look at:** which word is being sung.

**What it is:** Marking each word at the moment it's spoken or sung.

**When to use it:** Use it for short videos, songs, and learning to read.

**Typical value:**

- **Rule of thumb:** highlight 0 to 80 ms before the word is heard, 3 to 6 words on screen, and only one highlight color.

**Prompt phrase:**

```text
Highlight the captions word by word from the timestamps, 60 ms early, in yellow, with a jump of 6% in size.
```

**Neighboring words:** *word-level timestamps* (the data for it), *burned-in captions* (part of the picture), *subtitle* (without the marking)

<sub>[Example source](examples/kinetic-type.pairs)</sub>

## Marquee

![The running line above a record shop. Bad: Runs out, jumps back to the start. Good: Two copies: no seam, no gap.](images/kinetic-type/marquee.gif)

**Look at:** the moment when the text begins again.

**What it is:** A line of text that runs past without an end.

**When to use it:** Use it as decoration or for news that is also available elsewhere. Give it a way to pause.

**Typical value:**

- **Sourced:** motion that starts by itself and lasts more than 5 s needs a way to pause, stop, or hide it ([W3C, WCAG 2.2, Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)).
- **Rule of thumb:** 40 to 100 px per second for reading. Move by exactly the width of one copy, linear.

**Prompt phrase:**

```text
Loop the line by placing two copies side by side and moving them by one copy's width in 18 s, linear. Pause on hover and focus.
```

**Neighboring words:** *ticker* (for news), *seamless loop* (no visible seam), *infinite scroll* (something else: loading more)

<sub>[Example source](examples/kinetic-type.pairs)</sub>
<!-- pairs:end -->
