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
