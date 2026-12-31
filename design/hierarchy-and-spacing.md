<!-- status: done -->
# Hierarchy and spacing

## Proximity

![Two identical checkout forms. Bad: equal gaps everywhere. Good: labels sit close to their inputs and the two sections are far apart.](images/hierarchy-and-spacing/proximity.png)

**Look at:** the word “Phone”. On the left it floats midway between two boxes; on the right it clearly belongs to the one below.

**What it is:** Placing related things close together and unrelated things farther apart, so the spacing alone shows what belongs with what.

**When to use it:** Use it whenever labels, captions, or headings could be read as belonging to the wrong thing. Try it before adding lines or boxes.

**Typical value:**

- **Sourced:** items near each other are seen as related, and the link weakens as space grows ([Carbon, Spacing](https://github.com/carbon-design-system/carbon-website/blob/main/src/pages/elements/spacing/overview.mdx)).
- **Rule of thumb:** make the gap between groups at least twice the gap inside them.

**Prompt phrase:**

```text
Group this form by proximity: 6px from label to input, 16px between fields, and 44px between sections. Don't add dividers.
```

**Neighboring words:** *common region* (grouping with a shared background), *vertical rhythm* (repeating spacing steps), *density* (how much fits on screen)

<sub>[Example source](examples/hierarchy-and-spacing/proximity.html)</sub>

<!-- pairs:start -->
## Scale contrast

![A weather screen. Bad: Four similar sizes: nothing speaks first. Good: One giant, the rest small: instant order.](images/hierarchy-and-spacing/scale-contrast.png)

**Look at:** what you read first. On the right there's only one answer.

**What it is:** Using very large next to very small to show what matters most.

**When to use it:** Use it for one number or one title per screen.

**Typical value:**

- **Rule of thumb:** make the largest text at least 3 times the size of the body text, and 5 to 10 times on posters.

**Prompt phrase:**

```text
Make the temperature 150 px and everything else 15 to 17 px. Use no sizes in between.
```

**Neighboring words:** *focal point* (where the eye lands first), *type scale* (the set of allowed sizes), *drama* (what designers call strong scale contrast)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Focal point

![A game launcher screen with a hero picture and buttons. Bad: Six loud things compete. Good: One lantern-lit figure wins.](images/hierarchy-and-spacing/focal-point.png)

**Look at:** count the things that shout. The good side has one.

**What it is:** The one spot the eye goes to first.

**When to use it:** Choose one for every screen, slide, and poster before you place anything else.

**Typical value:**

- **Rule of thumb:** one per view. Give it at least two advantages, such as size and contrast.

**Prompt phrase:**

```text
Make the figure the only focal point: brightest and largest. Reduce badges and side buttons to plain text.
```

**Neighboring words:** *entry point* (another name), *competing elements* (several things equally loud), *squint test* (a way to find the focal point)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Visual weight

![The bottom of a settings form. Bad: Cancel weighs as much as Save. Good: Weight matches importance.](images/hierarchy-and-spacing/visual-weight.png)

**Look at:** which button pulls your eye.

**What it is:** How strongly an element attracts attention through size, darkness, color, and detail.

**When to use it:** Match it to how important or how frequent an action is.

**Typical value:**

- **Rule of thumb:** filled is heaviest, then outlined, then plain text. Use one filled button per area.

**Prompt phrase:**

```text
Give Save the only filled button, Cancel an outline, and Reset plain text. No other color accents in this row.
```

**Neighboring words:** *emphasis* (making something heavier), *balance* (weights spread evenly), *primary action* (the main thing to do)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## De-emphasis

![A flight card. Bad: Labels as loud as the data. Good: Labels step back, data steps forward.](images/hierarchy-and-spacing/de-emphasis.png)

**Look at:** the words Gate, Seat, and Boards. They're needed, but not first.

**What it is:** Making less important things quieter instead of making important things louder.

**When to use it:** Use it when everything on a screen already shouts.

**Typical value:**

- **Rule of thumb:** lower only one or two of: size, weight, color. Keep small text at a contrast of 4.5:1 or more.

**Prompt phrase:**

```text
Don't make the values bigger. Set their labels in 13 px regular gray (#5b6170) instead.
```

**Neighboring words:** *emphasis* (the opposite), *secondary text* (quieter text), *label-value pair* (a name with its data)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Spacing scale

![A podcast episode card. Bad: Gaps of 7, 13, 22, 9, 31 px: jittery. Good: Only 8, 16, 24, 32 px: calm.](images/hierarchy-and-spacing/spacing-scale.png)

**Look at:** the distances between lines, picture, and buttons.

**What it is:** A short list of allowed distances that every gap is chosen from.

**When to use it:** Use it for a whole product, so no one invents new gaps.

**Typical value:**

- **Sourced:** Carbon's spacing scale is built from small fixed steps of 2, 4, and 8 px multiples ([IBM Carbon, Spacing](https://carbondesignsystem.com/elements/spacing/overview/)).
- **Rule of thumb:** 4, 8, 12, 16, 24, 32, 48, 64 px covers almost everything.

**Prompt phrase:**

```text
Use only these gaps: 4, 8, 16, 24, 32, 48. Use 8 inside a group, 24 between groups, and 48 between sections.
```

**Neighboring words:** *design token* (a named value), *8-point grid* (sizes in steps of 8), *rhythm* (gaps that repeat)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Internal and external spacing

![A list of three questions with answers. Bad: Gaps inside as wide as gaps between. Good: 6 px inside, 28 px between.](images/hierarchy-and-spacing/internal-external-spacing.png)

**Look at:** whether an answer sits closer to its own question or to the next one.

**What it is:** Keeping the space inside a group smaller than the space around it.

**When to use it:** Check it wherever a title belongs to what follows: lists, forms, and articles.

**Typical value:**

- **Rule of thumb:** outside should be at least twice the inside.

**Prompt phrase:**

```text
Put 6 px between each question and its answer, and 28 px between one pair and the next.
```

**Neighboring words:** *proximity* (why this works), *heading space* (more above a heading than below), *group* (things that belong together)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Optical alignment

![A large title above small text. Bad: Edges align by numbers, not by eye. Good: Letters pulled 3 and 6 px left: one straight edge.](images/hierarchy-and-spacing/optical-alignment.png)

**Look at:** the left edge of the big O and D compared with the text below. The red line shows the true edge.

**What it is:** Moving shapes slightly so they look aligned, even if the numbers say otherwise.

**When to use it:** Check it for large titles over small text, round shapes, quotes, and play icons.

**Typical value:**

- **Rule of thumb:** pull titles above 60 px left by 2 to 6% of their size.

**Prompt phrase:**

```text
Optically align the 122 px title with the text below by shifting each line 3 to 6 px to the left. Check with a vertical guide.
```

**Neighboring words:** *side bearing* (the empty space built into a letter), *overshoot* (round shapes made larger), *optical centering* (the same for the middle)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Heading space

![Two sections of a care guide. Bad: Heading floats between two sections. Good: Heading hugs the text it introduces.](images/hierarchy-and-spacing/heading-space.png)

**Look at:** the distance above and below “Watering”.

**What it is:** Giving a heading more space above than below, so it clearly belongs to the text after it.

**When to use it:** Use it for every heading, in every long text.

**Typical value:**

- **Rule of thumb:** space above should be 2 to 3 times the space below.

**Prompt phrase:**

```text
Give h2 headings 40 px above and 10 px below.
```

**Neighboring words:** *proximity* (the reason), *section* (a heading with its text), *vertical rhythm* (regular spacing)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Nested padding

![A trip card with nested boxes. Bad: Padding shrinks and grows at random. Good: 24, 16, 8: less space at each level.](images/hierarchy-and-spacing/nested-padding.png)

**Look at:** the space inside each box as you go deeper.

**What it is:** Reducing the space inside boxes step by step, the deeper they sit.

**When to use it:** Use it for cards in panels, chips in cards, and menus in dialogs.

**Typical value:**

- **Rule of thumb:** each level gets about two thirds of the padding outside it: 24, 16, 8.

**Prompt phrase:**

```text
Padding: panel 24, card 16, chip 8. An inner box never has more padding than its parent.
```

**Neighboring words:** *concentric corners* (the same idea for radii), *density* (how tightly things are packed), *container* (a box holding others)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Hairline divider

![A list of songs. Bad: Heavy lines louder than the text. Good: Thin, pale lines: felt, not seen.](images/hierarchy-and-spacing/hairline-divider.png)

**Look at:** what you see first: the lines or the titles.

**What it is:** A very thin, pale line that separates items without drawing attention.

**When to use it:** Use it in dense lists and tables. Where spacing is enough, use no line at all.

**Typical value:**

- **Rule of thumb:** 1 px at 8 to 14% black, starting where the text starts.

**Prompt phrase:**

```text
Separate rows with 1 px lines at 10% black, indented to the text edge, with no line after the last row.
```

**Neighboring words:** *rule* (the print word for a line), *inset divider* (a line that starts at the text), *zebra stripes* (tinted rows instead)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Squint test

![A blurred checkout page. Bad: Blurred: an even gray soup. Good: Blurred: the button and total still show.](images/hierarchy-and-spacing/squint-test.png)

**Look at:** what is still visible through the blur.

**What it is:** Blurring a design, or half closing your eyes, to see what stands out without reading.

**When to use it:** Do it before every review. If the main thing disappears, the hierarchy is too weak.

**Typical value:**

- **Rule of thumb:** blur by about 1% of the width, such as 5 px on a phone screen.

**Prompt phrase:**

```text
Check the page with a 6 px blur. Only the total and the Pay button may stand out. If anything else does, make it quieter.
```

**Neighboring words:** *focal point* (what should survive), *typographic color* (how gray text looks), *five-second test* (asking people what they remember)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Inverted pyramid

![A water outage notice. Bad: The answer hides at the bottom. Good: Answer first, details after.](images/hierarchy-and-spacing/inverted-pyramid.png)

**Look at:** the first line of each notice.

**What it is:** Putting the most important fact first, then details, then background.

**When to use it:** Use it for messages, news, emails, and any screen people leave early.

**Typical value:**

- **Rule of thumb:** the first 10 words should answer what happened and what to do.

**Prompt phrase:**

```text
Order the notice like an inverted pyramid: what to do, when, why, and background last, in the smallest text.
```

**Neighboring words:** *front-loading* (the same idea within a line), *BLUF* (bottom line up front, from the army), *lede* (the first sentence of a news story)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Similarity

![A list of tags on a hiking route. Bad: Every tag its own style: noise. Good: Same kind, same look.](images/hierarchy-and-spacing/similarity.png)

**Look at:** which tags are warnings. On the right you know at once.

**What it is:** Things that look alike are read as the same kind of thing.

**When to use it:** Use it for tags, icons, and buttons: same job, same look; different job, different look.

**Typical value:**

- **Rule of thumb:** use at most 2 or 3 styles in one group, and give each one meaning.

**Prompt phrase:**

```text
Style all facts as gray tags and only the two warnings as orange tags. Use no other colors.
```

**Neighboring words:** *Gestalt principles* (rules of how we group what we see), *consistency* (same thing, same look), *variant* (a planned version of a component)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Reading gravity

![A sign-up banner. Bad: The button sits against the reading path. Good: The path ends at the button.](images/hierarchy-and-spacing/reading-gravity.png)

**Look at:** where your eye is when you finish reading, and where the button is.

**What it is:** The pull that moves readers from the top left to the bottom right, in left-to-right languages.

**When to use it:** Use it to place the final action where the eye arrives. Mirror it for Arabic and Hebrew.

**Typical value:**

- **Sourced:** the idea is drawn as the Gutenberg diagram, whose bottom right corner is called the terminal area ([Ilustromania, Gutenberg diagram](https://www.ilustromania.com/ro/art-principles/gutenberg-diagram)).
- **Rule of thumb:** title at the top left, action at the bottom right or directly after the last line.

**Prompt phrase:**

```text
Lay out the banner along the reading path: title at the top left, one line of text, and the button at the bottom right.
```

**Neighboring words:** *F-pattern* (how people skim text-heavy pages), *terminal area* (the bottom right corner), *Z-pattern* (the path for simple pages)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Isolation effect

![Four coffee subscriptions. Bad: Four equal plans: hard to choose. Good: One differs: that's the one you'll recall.](images/hierarchy-and-spacing/isolation-effect.png)

**Look at:** which card you'd remember tomorrow.

**What it is:** The one item that differs from its neighbors is noticed and remembered best.

**When to use it:** Use it for a recommended plan or a new item. It stops working as soon as two items stand out.

**Typical value:**

- **Sourced:** also called the Von Restorff effect, after the psychologist Hedwig von Restorff, who described it in 1933 ([Wikipedia, Von Restorff effect](https://en.wikipedia.org/wiki/Von_Restorff_effect)).
- **Rule of thumb:** change one or two traits, such as color and size, on exactly one item.

**Prompt phrase:**

```text
Make only the 500 g plan different: dark fill and 8% larger. The other three stay identical outlines.
```

**Neighboring words:** *focal point* (the first thing seen), *anchor price* (a high price that makes others look small), *highlight* (a mark on one item)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Miller columns

![A file browser with nested folders. Bad: One folder at a time: where am I?. Good: Each level opens to the right.](images/hierarchy-and-spacing/miller-columns.png)

**Look at:** how you got to the file. On the right the whole path is visible.

**What it is:** Side-by-side lists in which each choice opens the next level in a new column.

**When to use it:** Use it for deep structures on wide screens, such as files and categories.

**Typical value:**

- **Rule of thumb:** columns 180 to 260 px wide. Show at least 3 levels, and highlight the chosen item in each.

**Prompt phrase:**

```text
Show the folders as Miller columns, 200 px each, with the chosen item highlighted in every column and a preview in the last.
```

**Neighboring words:** *breadcrumb* (the path as text), *tree view* (levels shown by indents), *drill-down* (one level at a time)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Progressive disclosure

![A print dialog. Bad: Every option at once. Good: The basics, plus one door to the rest.](images/hierarchy-and-spacing/progressive-disclosure.png)

**Look at:** how many choices you must look at before you can print.

**What it is:** Showing the few things most people need first, and the rest only when asked.

**When to use it:** Use it for settings, filters, and forms with rare options. Never hide what most people need, or costs.

**Typical value:**

- **Rule of thumb:** show the 3 to 5 options that cover about 80% of uses, and use at most 2 levels.

**Prompt phrase:**

```text
Show only printer, pages, and copies. Put the other 9 options behind "More options", which opens in place.
```

**Neighboring words:** *accordion* (sections that open and close), *default* (the value set for you), *Hick's law* (more choices take longer)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Hick’s law

![A phone menu for reporting a problem. Bad: 12 equal choices: slow. Good: 3 sorted choices: fast.](images/hierarchy-and-spacing/hicks-law.png)

**Look at:** how long you need to find “My train is late”.

**What it is:** The more choices people see, the longer they take to decide.

**When to use it:** Use it for menus and first steps. It matters most when people don't know the options yet.

**Typical value:**

- **Sourced:** based on experiments by William Edmund Hick and Ray Hyman in 1952 and 1953 ([Wikipedia, Hick's law](https://en.wikipedia.org/wiki/Hick%27s_law)).
- **Rule of thumb:** group more than 7 choices, and put the most common one first.

**Prompt phrase:**

```text
Reduce the first step to 3 groups: "During my trip", "Tickets and money", and "Something else". Show details after the choice.
```

**Neighboring words:** *choice overload* (too many options stop people), *chunking* (grouping into small units), *Fitts's law* (large, near targets are faster)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Chunking

![A bank transfer screen. Bad: One long string: hard to copy. Good: Groups of four: easy.](images/hierarchy-and-spacing/chunking.png)

**Look at:** the account number and the reference.

**What it is:** Splitting long information into small groups that are easier to read and remember.

**When to use it:** Use it for numbers, codes, long forms, and long texts.

**Typical value:**

- **Rule of thumb:** groups of 3 or 4 characters, and 3 to 5 items per group in lists. Copying must still give the plain number.

**Prompt phrase:**

```text
Show the account number in groups of 4 with 0.3em gaps made by CSS, not by real spaces, so copying stays clean.
```

**Neighboring words:** *working memory* (what we can hold for a few seconds), *section* (chunking for pages), *mask* (fixed format of an input field)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Fitts’s law

![A running app with a stop button. Bad: Tiny target, far from the thumb. Good: Large target, right where the thumb is.](images/hierarchy-and-spacing/fitts-law.png)

**Look at:** the size of the stop button and its distance from your thumb.

**What it is:** A target is faster to hit when it's larger and closer.

**When to use it:** Use it for main actions, controls used while moving, and tools used thousands of times.

**Typical value:**

- **Sourced:** described by the psychologist Paul Fitts in 1954 ([Wikipedia, Fitts's law](https://en.wikipedia.org/wiki/Fitts%27s_law)).
- **Rule of thumb:** main actions on phones 48 to 64 px high and in the lower half. Keep dangerous actions smaller and farther away.

**Prompt phrase:**

```text
Make Stop a 92 px round button at the bottom center of the screen. Move settings to the top.
```

**Neighboring words:** *touch target* (the area that reacts), *thumb zone* (what one thumb reaches), *edge targets* (screen edges are easy to hit with a mouse)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Thumb zone

![A phone held in one hand, with the reachable area shown in green. Bad: Tabs at the top: a stretch. Good: Tabs at the bottom: under the thumb.](images/hierarchy-and-spacing/thumb-zone.png)

**Look at:** whether the tabs lie inside the green arc.

**What it is:** The part of a phone screen a thumb can reach without shifting grip.

**When to use it:** Put frequent actions there. Put rare or risky ones outside it.

**Typical value:**

- **Rule of thumb:** the lower third is easy, the top corners are hard, above all on phones taller than 150 mm.

**Prompt phrase:**

```text
Move the main tabs and the Add button to the bottom third. Leave only the title and settings at the top.
```

**Neighboring words:** *one-handed use* (what this is for), *bottom sheet* (a panel from below), *Fitts's law* (near targets are faster)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Closure

![A logo of a fox head made from a few shapes. Bad: Every outline drawn: busy and plain. Good: The eye completes the missing lines.](images/hierarchy-and-spacing/closure.png)

**Look at:** the outline of the fox's face. On the right nobody drew it, but you see it.

**What it is:** The mind fills in missing parts and sees a whole shape.

**When to use it:** Use it for logos, icons, and illustrations that should stay simple but clever.

**Typical value:**

- **Rule of thumb:** leave out about a third of the outline. If people need longer than a second, add some back.

**Prompt phrase:**

```text
Draw the fox head with only ears, eyes, and muzzle as solid shapes. Leave out the face outline, so the eye completes it.
```

**Neighboring words:** *figure-ground* (shape against background), *negative space* (empty area that forms a shape), *Kanizsa triangle* (the famous example)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Figure-ground

![A logo for a forest distillery. Bad: Trees and bottle as separate drawings. Good: The gap between the trees is a bottle.](images/hierarchy-and-spacing/figure-ground.png)

**Look at:** the light shape between the dark trees.

**What it is:** How the eye decides what is object and what is background, and how a design can use both.

**When to use it:** Use it for logos, covers, and posters with one clever idea.

**Typical value:**

- **Rule of thumb:** both shapes must be recognizable at 32 px. Use only two colors.

**Prompt phrase:**

```text
Design a two-color mark in which the empty space between two pine trees forms the outline of a bottle.
```

**Neighboring words:** *negative space* (the background as a shape), *closure* (completing shapes), *Rubin's vase* (the famous vase or faces)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Visual rhythm

![A photo page of a travel journal. Bad: Every tile the same: monotone. Good: Big, small, small: a beat.](images/hierarchy-and-spacing/visual-rhythm.png)

**Look at:** the pattern of large and small pictures.

**What it is:** Repeating sizes and gaps in a pattern, with small changes that keep interest.

**When to use it:** Use it for long pages, galleries, and slide decks.

**Typical value:**

- **Rule of thumb:** repeat one pattern 2 or 3 times, then break it once.

**Prompt phrase:**

```text
Lay out the photos in a beat of one large, two small, and flip the pattern in the next row.
```

**Neighboring words:** *repetition* (the same thing again), *vertical rhythm* (regular line spacing), *syncopation* (a break in the pattern)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>

## Tonal hierarchy

![A message list. Bad: All text the same black. Good: Three grays: title, text, details.](images/hierarchy-and-spacing/tonal-hierarchy.png)

**Look at:** how your eye goes from name to message to time.

**What it is:** Using two or three darkness steps of one color to rank text.

**When to use it:** Use it in lists, cards, and tables, where size changes would cost space.

**Typical value:**

- **Sourced:** normal text needs a contrast of at least 4.5:1, also the gray ones ([W3C, WCAG 2.2, Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).
- **Rule of thumb:** about 90%, 65%, and 50% of black on white. Three steps are enough.

**Prompt phrase:**

```text
Use three text colors: #14161b for names, #4a5060 for messages, and #6b7280 for times. Nothing lighter.
```

**Neighboring words:** *text tokens* (named text colors), *de-emphasis* (making things quieter), *opacity* (how transparent a color is)

<sub>[Example source](examples/hierarchy-and-spacing.pairs)</sub>
<!-- pairs:end -->
