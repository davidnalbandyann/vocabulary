<!-- status: samples -->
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
