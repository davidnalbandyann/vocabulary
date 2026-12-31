<!-- status: done -->
# Typography

## Tabular figures

![Two identical payout tables. Bad: amounts have ragged widths and digits don't line up. Good: every digit sits in a column.](images/typography/tabular-figures.png)

**Look at:** the decimal points and commas. On the right they form straight vertical lines.

**What it is:** Numerals that all have the same width, so digits line up in columns from row to row.

**When to use it:** Use them for prices, tables, timers, and any number that updates in place, because they also stop the text from jittering. Keep the default figures in running text.

**Typical value:**

- **Sourced:** `font-variant-numeric: tabular-nums`, which turns on the OpenType feature `tnum` ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric)). The font must include the feature.

**Prompt phrase:**

```text
Set every number in the table in tabular figures (font-variant-numeric: tabular-nums) and right-align the column so the decimals line up.
```

**Neighboring words:** *old-style figures* (digits that dip below the line), *lining figures* (digits at capital height), *decimal alignment*

<sub>[Example source](examples/typography/tabular-figures.html)</sub>

## Hanging punctuation

![Two identical pull quotes. Bad: the opening quote mark pushes the first word to the right. Good: the mark sits in the margin and all lines start on one edge.](images/typography/hanging-punctuation.png)

**Look at:** the Y in “You” against the letters below it. On the right they share one clean vertical edge.

**What it is:** Letting quote marks, bullets, and similar small marks sit outside the text edge, so the letters themselves line up.

**When to use it:** Use it on pull quotes, testimonials, and large headlines, where the dent is easy to see. Small body text rarely needs it.

**Typical value:**

- **Sourced:** `hanging-punctuation: first` hangs an opening quote mark ([MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/hanging-punctuation)). Browser support is limited, so check it first.
- **Rule of thumb:** elsewhere, use a negative `text-indent` equal to the mark's width, about 0.4em to 0.5em. This font needs 0.44em.

**Prompt phrase:**

```text
Hang the opening quotation mark outside the left margin so the first letters of every line share one optical edge. Use a negative text-indent of about 0.44em, tuned to the font.
```

**Neighboring words:** *optical margin* (an edge aligned by eye, not by box), *rag* (the shape of the uneven right edge), *widow* (a lone last word)

<sub>[Example source](examples/typography/hanging-punctuation.html)</sub>

## Ink trap

![The letters M and K printed on cardboard, with ink outside the intended outline shown in red. Bad: red ink fills the inner corners. Good: the inner corners stay mostly open.](images/typography/ink-trap.png)

**Look at:** the red in the inner corners. Red is ink that spread past the thin outline of the intended letter. The outer edges spread the same amount on both sides.

**What it is:** A notch cut into the corner of a letter, so spreading ink fills the notch instead of clogging the corner.

**When to use it:** Use it for tiny text, cheap paper, cardboard, and stamps. At very large sizes, designers also leave the notches visible as a style.

**Typical value:**

- **Sourced:** Google Fonts describes ink traps as negative space added on purpose, literally to trap ink ([Google Fonts Knowledge](https://github.com/google/fonts/blob/main/cc-by-sa/knowledge/glossary/terms/ink_trap/content.md)).
- **Sourced:** Bell Centennial, a famous example by Matthew Carter, was made for phone books in 1975–78 ([MoMA](https://www.moma.org/collection/works/139307)).
- **Rule of thumb:** the sharper the corner, the deeper the notch.

**Prompt phrase:**

```text
Set the headline in a grotesque with deep, visible ink traps where the strokes meet, at 160 px or larger, so the notches become the main detail of the type.
```

**Neighboring words:** *ink spread* or *dot gain* (ink growing past its edge), *crotch* (the inner corner where strokes meet), *optical size* (a version of a font drawn for one size)

<sub>[Example source](examples/typography/ink-trap.html)</sub>

<!-- pairs:start -->
## Kerning

![A restaurant sign with the name TAVOLA. Bad: Holes inside TA, AV, and VO. Good: Pairs pulled together: even color.](images/typography/kerning.png)

**Look at:** the spaces between T and A, A and V, and V and O.

**What it is:** Adjusting the space between two specific letters so all gaps look equal.

**When to use it:** Do it by hand for logos and very large titles. For normal text, let the font's own kerning work.

**Typical value:**

- **Sourced:** browsers can use the kerning stored in a font through font-kerning ([MDN, font-kerning](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-kerning)).
- **Rule of thumb:** above about 60 px, check every pair. Turn the word upside down to see the gaps instead of the letters.

**Prompt phrase:**

```text
Kern the wordmark by hand at large size. Tighten TA, AV, and VO until the white areas between letters look equal.
```

**Neighboring words:** *tracking* (spacing of a whole line), *kerning pair* (two letters with their own spacing), *sidebearing* (the built-in space beside a letter)

<sub>[Example source](examples/typography.pairs)</sub>

## Optical size

![A perfume label with a large name and tiny text. Bad: One drawing scaled: thin lines vanish when small. Good: Small text gets its own sturdier drawing.](images/typography/optical-size.png)

**Look at:** the small text. On the right the thin strokes are thicker and the letters wider.

**What it is:** Separate drawings of the same typeface for small and for large sizes.

**When to use it:** Use it whenever a font has it, above all for elegant fonts with thin lines.

**Typical value:**

- **Sourced:** with a variable font that has the opsz axis, browsers choose the right drawing by default ([MDN, font-optical-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-optical-sizing)).
- **Rule of thumb:** small text under about 14 px needs low contrast and open spacing. Titles above 40 px can have fine lines.

**Prompt phrase:**

```text
Turn on optical sizing. Use the display cut for the 72 px name and the text cut for the 13 px small print.
```

**Neighboring words:** *display cut* (drawn for titles), *text cut* (drawn for reading), *opsz axis* (the setting in a variable font)

<sub>[Example source](examples/typography.pairs)</sub>

## Leading

![A long paragraph from an essay. Bad: 1.15: lines stick together. Good: 1.5: the eye finds the next line.](images/typography/leading.png)

**Look at:** the white stripe between two lines.

**What it is:** The distance from one line of text to the next.

**When to use it:** Set it for every text style. Longer lines and larger x-heights need more of it.

**Typical value:**

- **Sourced:** WCAG's strictest level asks for at least 1.5 within paragraphs ([W3C, WCAG 2.2, Visual presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)).
- **Rule of thumb:** 1.4 to 1.6 for reading text, 1.2 to 1.3 for short text in apps, 0.95 to 1.1 for large titles.

**Prompt phrase:**

```text
Set body text to 17 px with 1.5 line height, and shrink the line height as size grows: 1.25 at 28 px and 1.05 at 64 px.
```

**Neighboring words:** *line height* (the CSS word), *solid* (no extra space at all), *measure* (the length of a line)

<sub>[Example source](examples/typography.pairs)</sub>

## Measure

![Two news articles in a wide and a narrow column. Bad: 80 characters: you lose your place. Good: 45 characters: easy to return.](images/typography/measure.png)

**Look at:** the trip back from the end of one line to the start of the next.

**What it is:** The length of a line of text, counted in characters.

**When to use it:** Set a limit for all reading text, above all on wide screens.

**Typical value:**

- **Sourced:** WCAG's strictest level sets a maximum of 80 characters, or 40 for Chinese, Japanese, and Korean ([W3C, WCAG 2.2, Visual presentation](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html)).
- **Rule of thumb:** 45 to 75 characters for reading, about 66 as an ideal, and 30 to 40 in narrow columns.

**Prompt phrase:**

```text
Limit body text to 65ch. On wide screens keep the column narrow and use the spare space for notes and pictures.
```

**Neighboring words:** *line length* (the plain word), *ch unit* (the width of a zero in CSS), *leading* (needs to grow with long lines)

<sub>[Example source](examples/typography.pairs)</sub>

## Rag

![A quotation set flush left. Bad: Deep holes and steps in the right edge. Good: A gentle, even edge.](images/typography/rag.png)

**Look at:** the outline of the right edge.

**What it is:** The uneven edge of text that isn't stretched to fill the line.

**When to use it:** Check it in titles, quotes, and intros. Long text can't be tuned by hand, so let the browser help.

**Typical value:**

- **Sourced:** CSS has text-wrap: pretty for better breaks in body text and balance for short text ([MDN, text-wrap-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style)).
- **Rule of thumb:** neighboring lines should differ by 5 to 15% of the width, with no steps, wedges, or lone short words.

**Prompt phrase:**

```text
Set the quote flush left with a soft rag. Break lines by meaning, and never leave "a", "to", or "of" at the end of a line.
```

**Neighboring words:** *ragged right* (straight on the left, uneven on the right), *widow* (a lone word on the last line), *hyphenation* (splitting words)

<sub>[Example source](examples/typography.pairs)</sub>

## Rivers

![A narrow newspaper column. Bad: Justified, no hyphens: white rivers run down. Good: Hyphens on: spaces stay even.](images/typography/rivers.png)

**Look at:** the white gaps between words. Squint, and they join into streams on the left.

**What it is:** White gaps that line up from line to line and run down through a block of text.

**When to use it:** Watch for them in justified text in narrow columns, such as newspapers and phones.

**Typical value:**

- **Rule of thumb:** justify only with hyphenation on and at least 45 characters per line. Otherwise set the text flush left.

**Prompt phrase:**

```text
Justify the columns with automatic hyphenation, at most 2 hyphens in a row, and a 45 character measure. If gaps still appear, use flush left.
```

**Neighboring words:** *justification* (stretching lines to full width), *word spacing* (what gets stretched), *hyphen ladder* (hyphens stacked at the line ends)

<sub>[Example source](examples/typography.pairs)</sub>

## Widow

![A blog title and its introduction. Bad: One word alone on the last line. Good: Balanced lines.](images/typography/widow.png)

**Look at:** the last line of the title and of the text.

**What it is:** A single short word, or part of one, left alone on the last line.

**When to use it:** Fix it in titles, buttons, captions, and cards. In long flexible text let it go.

**Typical value:**

- **Sourced:** text-wrap: balance evens out line lengths in short text. Browsers limit it to a few lines ([MDN, text-wrap-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-style)).
- **Rule of thumb:** the last line should hold at least two words or a quarter of the width.

**Prompt phrase:**

```text
Use text-wrap: balance on all headings and text-wrap: pretty on paragraphs, so no title ends with a single word.
```

**Neighboring words:** *orphan* (a first line left alone at the bottom of a page), *runt* (another word for the lone last word), *non-breaking space* (glues two words together)

<sub>[Example source](examples/typography.pairs)</sub>

## Tracking

![A concert ticket with small capitals and a large title. Bad: Default spacing on capitals: cramped. Good: +8% on capitals, −3% on the big title.](images/typography/tracking.png)

**Look at:** the small capitals, then the large title. They need opposite corrections.

**What it is:** Changing the space between all letters of a line by the same amount.

**When to use it:** Open up small capitals and tiny text. Tighten large titles. Leave normal reading text alone.

**Typical value:**

- **Rule of thumb:** +5 to +12% for small capitals, 0 for body text, −1 to −3% above about 40 px.

**Prompt phrase:**

```text
Track the small capital labels at +0.08em and the 80 px title at -0.03em. Leave body text at 0.
```

**Neighboring words:** *letter-spacing* (the CSS word), *kerning* (between two letters only), *tight but not touching* (a style of very close titles)

<sub>[Example source](examples/typography.pairs)</sub>

## Old-style figures

![A sentence from a history book. Bad: Tall figures shout inside a sentence. Good: Old-style figures blend into the text.](images/typography/old-style-figures.png)

**Look at:** the years and numbers. On the right they rise and fall like lowercase letters.

**What it is:** Numerals with parts that go above and below the line, like lowercase letters.

**When to use it:** Use them for years and amounts in reading text. In tables and next to capitals use lining figures.

**Typical value:**

- **Sourced:** CSS turns them on with font-variant-numeric: oldstyle-nums ([MDN, font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric)).

**Prompt phrase:**

```text
Use old-style proportional figures in the article text, lining figures in headings, and tabular lining figures in tables.
```

**Neighboring words:** *lining figures* (all as tall as capitals), *tabular figures* (all equally wide), *text figures* (another name)

<sub>[Example source](examples/typography.pairs)</sub>

## True fractions

![A handwritten-style bread recipe card. Bad: 1/2 reads like a date or a code. Good: Real fractions: one compact sign.](images/typography/true-fractions.png)

**Look at:** the amounts at the start of each line.

**What it is:** Fractions drawn as one sign, with small raised and lowered figures and a slanted bar.

**When to use it:** Use them in recipes, sizes, and measurements. In formulas use a proper math layout.

**Typical value:**

- **Sourced:** CSS turns them on with font-variant-numeric: diagonal-fractions ([MDN, font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-numeric)).

**Prompt phrase:**

```text
Set all recipe amounts as true diagonal fractions, with a thin space between whole number and fraction, such as 1 ½.
```

**Neighboring words:** *numerator* (the upper number), *denominator* (the lower number), *vulgar fraction* (Unicode's name for ½ and similar signs)

<sub>[Example source](examples/typography.pairs)</sub>

## Typographer’s quotes

![A film poster quote with an apostrophe and a year. Bad: Straight typewriter marks. Good: Curly quotes and apostrophes.](images/typography/typographers-quotes.png)

**Look at:** the marks before We’re, inside it, and before 68.

**What it is:** Quote marks and apostrophes shaped as curves that open and close.

**When to use it:** Use them in all published text. Keep straight marks in code, and for feet and inches use prime marks.

**Typical value:**

- **Rule of thumb:** open with “ and close with ”. The apostrophe is always ’, also at the start of ’68.

**Prompt phrase:**

```text
Replace all straight quotes with typographer's quotes, and use ’ for apostrophes, including before shortened years.
```

**Neighboring words:** *smart quotes* (automatic replacement), *prime* (the sign for feet and minutes), *guillemets* (« and », used in French)

<sub>[Example source](examples/typography.pairs)</sub>

## En dash and em dash

![A train timetable note. Bad: One hyphen for every job. Good: Hyphen joins, en dash spans, minus subtracts.](images/typography/en-dash-and-em-dash.png)

**Look at:** the marks in 9:15–11:40, Paris–Lyon, and −14.

**What it is:** Horizontal marks of different lengths with different jobs: hyphen, en dash, em dash, and minus.

**When to use it:** Use the en dash for ranges and connections, the hyphen for joined words, and the real minus for numbers.

**Typical value:**

- **Rule of thumb:** hyphen in high-speed, en dash in 9–11, em dash for a break in a sentence, minus in −4. Too many em dashes tire the reader.

**Prompt phrase:**

```text
Use en dashes for all time and number ranges, a true minus sign for temperatures, and hyphens only inside words.
```

**Neighboring words:** *hyphen* (joins words), *minus sign* (as wide as a plus), *figure dash* (as wide as a number)

<sub>[Example source](examples/typography.pairs)</sub>

## Drop cap

![The first page of a novel. Bad: Floats between lines: top and foot miss. Good: Top meets line 1, foot sits on line 3.](images/typography/drop-cap.png)

**Look at:** the foot of the big letter and the baseline of the third line.

**What it is:** A large first letter that reaches down over several lines.

**When to use it:** Use it once, at the start of a chapter or long article.

**Typical value:**

- **Sourced:** CSS has initial-letter, which sizes the letter by lines ([MDN, initial-letter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/initial-letter)).
- **Rule of thumb:** 3 lines deep. Its top meets the top of the first line, and its foot sits on the baseline of the last.

**Prompt phrase:**

```text
Add a 3-line drop cap to the first paragraph. Align its top with the cap height of line 1 and its foot with the baseline of line 3.
```

**Neighboring words:** *raised initial* (stands up instead of dropping down), *versal* (another word for the big letter), *lead-in* (first words set in capitals)

<sub>[Example source](examples/typography.pairs)</sub>

## Modular type scale

![An event page with four levels of text. Bad: 15, 17, 18, 21: sizes too close to tell apart. Good: 14, 18.7, 24.9, 44: each step ×1.33.](images/typography/modular-type-scale.png)

**Look at:** how sure you are about what's a title and what's text.

**What it is:** A set of text sizes in which each is the previous one times a fixed number.

**When to use it:** Use it to choose sizes for a whole product. Round the results to whole or half pixels.

**Typical value:**

- **Rule of thumb:** ratio 1.2 for dense apps, 1.25 for websites, 1.333 or more for posters. Use 5 to 7 sizes in total.

**Prompt phrase:**

```text
Build the type scale from 16 px with a ratio of 1.25: 13, 16, 20, 25, 31, 39. Use no other sizes.
```

**Neighboring words:** *ratio* (the number you multiply by), *major third* (the musical name for 1.25), *fluid type* (sizes that grow with the screen)

<sub>[Example source](examples/typography.pairs)</sub>

## Weight contrast

![A bank balance card. Bad: 450 beside 550: looks like an accident. Good: 350 beside 800: clearly on purpose.](images/typography/weight-contrast.png)

**Look at:** the amount and its label.

**What it is:** Using clearly different thicknesses of letters to show what matters.

**When to use it:** Use it when size can't change, such as in tables, menus, and cards.

**Typical value:**

- **Rule of thumb:** jump at least two steps, such as 400 to 700. Two weights per screen are usually enough.

**Prompt phrase:**

```text
Use only two weights: 400 for text and 700 for amounts and titles. Never place 500 beside 600.
```

**Neighboring words:** *font weight* (thickness from 100 to 900), *emphasis* (making something stand out), *scale contrast* (the same idea with size)

<sub>[Example source](examples/typography.pairs)</sub>

## X-height matching

![A help text with code words inside. Bad: Same 20 px, but the code looks huge. Good: Code at 87%: lowercase letters match.](images/typography/x-height-matching.png)

**Look at:** the height of the small letters in text and code.

**What it is:** Resizing one of two mixed fonts so their lowercase letters are equally tall.

**When to use it:** Use it whenever two fonts share a line: code in text, brand names, and mixed scripts.

**Typical value:**

- **Sourced:** CSS can do it with font-size-adjust, which sizes a font by its lowercase height ([MDN, font-size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-size-adjust)).
- **Rule of thumb:** code fonts usually need 85 to 92% of the text size.

**Prompt phrase:**

```text
Match x-heights: set inline code to 0.87em beside the serif text, so lowercase letters are equally tall.
```

**Neighboring words:** *x-height* (the height of a lowercase x), *cap height* (the height of capitals), *fallback font* (what shows until the real one loads)

<sub>[Example source](examples/typography.pairs)</sub>

## Faux italic

![A menu with French dish names. Bad: Upright letters pushed over by the browser. Good: The real italic: its own drawings.](images/typography/faux-italic.png)

**Look at:** the letters a, e, and f. In the real italic they have different shapes.

**What it is:** A fake italic made by slanting the normal letters.

**When to use it:** Avoid it by loading the real italic file. The same goes for fake bold.

**Typical value:**

- **Sourced:** browsers make up missing styles unless you set font-synthesis: none ([MDN, font-synthesis](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis)).

**Prompt phrase:**

```text
Load the true italic and bold font files, and set font-synthesis: none, so missing styles show up in testing.
```

**Neighboring words:** *oblique* (a slanted upright style, sometimes intended), *faux bold* (letters thickened by the browser), *font family* (all styles of one typeface)

<sub>[Example source](examples/typography.pairs)</sub>

## Grade

![Two station announcements, the second one selected. Bad: Weight 400 to 700: the text wraps anew. Good: Grade 0 to 150: bolder, nothing moves.](images/typography/grade.png)

**Look at:** the line breaks in the blue box compared with the white box.

**What it is:** Making strokes slightly thicker or thinner without changing the width of the letters.

**When to use it:** Use it for selected and hovered text, dark mode, and different papers. Changing weight would move the text.

**Typical value:**

- **Sourced:** Roboto Flex has a GRAD axis for this ([Google Fonts, Roboto Flex](https://github.com/googlefonts/roboto-flex)).
- **Rule of thumb:** raise the grade by 100 to 150 for a selected state. Light text on dark looks thicker, so lower it by 25 to 50 there.

**Prompt phrase:**

```text
Use a variable font with a GRAD axis. Mark the selected row with grade 150 instead of a heavier weight, so no line changes its length.
```

**Neighboring words:** *weight* (changes width too), *irradiation* (light shapes looking larger on dark), *duplexed font* (all weights equally wide)

<sub>[Example source](examples/typography.pairs)</sub>

## Width axis

![A boxing poster with one long name. Bad: Squeezed with scale: thin, broken stems. Good: A drawn condensed style: even strokes.](images/typography/width-axis.png)

**Look at:** the thickness of vertical and horizontal strokes. On the left the vertical ones got thin.

**What it is:** Choosing a narrower or wider drawing of a typeface instead of stretching it.

**When to use it:** Use it to fit long names, tables, and signs in tight space.

**Typical value:**

- **Sourced:** CSS sets it with font-stretch, newly named font-width, in percent ([MDN, font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-width)).
- **Rule of thumb:** 75 to 85% fits about a fifth more text and stays readable. Never scale letters in one direction only.

**Prompt phrase:**

```text
Set the long name in the condensed width at 62%, weight 850. Never squeeze text with transforms.
```

**Neighboring words:** *condensed* (narrow style), *extended* (wide style), *distortion* (what scaling does to letters)

<sub>[Example source](examples/typography.pairs)</sub>

## Reversed type

![A caption printed in white on a dark photo. Bad: Thin serif, white on photo: it breaks up. Good: Heavier, larger, tracked: it survives.](images/typography/reversed-type.png)

**Look at:** the thin parts of the letters.

**What it is:** Light text on a dark background.

**When to use it:** Use it for short text such as captions and covers. Long reading on black tires many people.

**Typical value:**

- **Rule of thumb:** choose one step heavier, 5 to 10% larger, and 1 to 2% more tracking than for dark text on light.

**Prompt phrase:**

```text
For white text on the photo use a sturdy sans at weight 550, 17 px, tracking +0.01em, and darken the photo behind it.
```

**Neighboring words:** *knockout* (letters left empty in the ink), *halation* (light spreading around bright letters), *dark mode* (a whole interface in reverse)

<sub>[Example source](examples/typography.pairs)</sub>

## Glyph disambiguation

![A device pairing screen with a code. Bad: Il1 and O0 look the same. Good: Each character has its own shape.](images/typography/glyph-disambiguation.png)

**Look at:** the characters I, l, 1, O, and 0.

**What it is:** Choosing letterforms that can't be confused with each other.

**When to use it:** Use it for codes, passwords, serial numbers, medicine, and flight data.

**Typical value:**

- **Rule of thumb:** test the string Il1 O0 B8 rn m in the real size. For codes read aloud, leave out I, l, O, and 0 entirely.

**Prompt phrase:**

```text
Show the pairing code in a monospaced font with a slashed zero and a tailed l, in groups of four, and never generate I, O, 1, or 0.
```

**Neighboring words:** *slashed zero* (a zero with a line through it), *monospaced* (all characters equally wide), *legibility* (telling letters apart)

<sub>[Example source](examples/typography.pairs)</sub>

## Paragraph indent

![Three paragraphs of a novel. Bad: Indent and gap: said twice. Good: Indent only: the text flows as one.](images/typography/paragraph-indent.png)

**Look at:** the space between paragraphs, and the first line of the first one.

**What it is:** Moving the first line of a paragraph in to show that a new one begins.

**When to use it:** Use it for stories and long essays. For web pages and manuals use a gap instead. Never use both.

**Typical value:**

- **Rule of thumb:** indent by 1 to 1.5 em. Don't indent the first paragraph after a title.

**Prompt phrase:**

```text
Mark paragraphs with a 1.25em first-line indent and no gap. Leave the first paragraph after each heading without an indent.
```

**Neighboring words:** *em* (a length equal to the font size), *outdent* (first line pulled out to the left), *pilcrow* (the ¶ sign)

<sub>[Example source](examples/typography.pairs)</sub>

## Text box trim

![A button and a badge, very large. Bad: Built-in space above the letters: too low. Good: Trimmed to capitals and baseline: centered.](images/typography/text-box-trim.png)

**Look at:** the space above and below the letters.

**What it is:** Cutting off the empty space a font keeps above and below its letters.

**When to use it:** Use it for buttons, badges, and large titles beside pictures.

**Typical value:**

- **Sourced:** CSS has text-box-trim, which chooses the edges to trim ([MDN, text-box-trim](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-box-trim)).
- **Rule of thumb:** trim to cap height at the top and baseline at the bottom. Then equal padding looks equal.

**Prompt phrase:**

```text
Apply text-box: trim-both cap alphabetic to button labels and headings, so 20 px of padding is really 20 px on all sides.
```

**Neighboring words:** *leading trim* (the earlier name), *half-leading* (the space CSS adds above and below), *cap height* (the height of capitals)

<sub>[Example source](examples/typography.pairs)</sub>

## Hanging bullets

![A packing list below a title. Bad: Bullets push the text in. Good: Bullets hang outside, one clean edge.](images/typography/hanging-bullets.png)

**Look at:** the left edge from the title down to the last item.

**What it is:** Placing bullets or numbers in the margin, so the text itself keeps one straight edge.

**When to use it:** Use it on wide pages and posters with room at the side. On phones a small indent is safer.

**Typical value:**

- **Rule of thumb:** hang the bullet by 1 to 1.25 em. Wrapped lines start under the text, never under the bullet.

**Prompt phrase:**

```text
Hang the list bullets in the left margin, so title, paragraphs, and list items all start on one vertical line.
```

**Neighboring words:** *hanging punctuation* (the same for quote marks), *hanging indent* (all lines but the first moved in), *optical margin* (edges that look straight)

<sub>[Example source](examples/typography.pairs)</sub>

## Type pairing by contrast

![A museum exhibition page. Bad: Two similar sans fonts: which is it?. Good: Sharp serif with plain sans: clear roles.](images/typography/type-pairing.png)

**Look at:** whether you can tell the fonts apart at once.

**What it is:** Combining two typefaces that differ clearly, so each has its own job.

**When to use it:** Use one font for titles and one for text. A single family with many styles is also fine.

**Typical value:**

- **Rule of thumb:** use 2 families at most. They should differ in shape but share a similar x-height or mood.

**Prompt phrase:**

```text
Pair a high-contrast serif for titles with a neutral sans for text and labels. Never combine two similar sans fonts.
```

**Neighboring words:** *superfamily* (a serif and a sans made as a set), *role* (the job of a style), *voice* (the character a font brings)

<sub>[Example source](examples/typography.pairs)</sub>

## Typographic color

![Two paragraphs in a magazine. Bad: Dark clumps and pale holes. Good: One even gray.](images/typography/typographic-color.png)

**Look at:** squint until you can't read it. The right becomes one flat gray.

**What it is:** How evenly gray a block of text looks from a distance.

**When to use it:** Judge it for all long text. Bold words, capitals, and links in every line spoil it.

**Typical value:**

- **Rule of thumb:** use italics for emphasis inside text, and at most one bold phrase per paragraph.

**Prompt phrase:**

```text
Keep the text an even gray: no bold inside paragraphs, italics for titles, and capitals set slightly smaller and spaced.
```

**Neighboring words:** *texture* (the pattern a text makes), *stroke contrast* (thick against thin), *squint test* (half closing the eyes to judge)

<sub>[Example source](examples/typography.pairs)</sub>

## Overshoot

![A geometric logo with flat and round letters. Bad: Round letters cut to the line: look small. Good: Curves pass the line by 2%: look equal.](images/typography/overshoot.png)

**Look at:** the top and bottom of the O beside the H and Z.

**What it is:** Drawing round and pointed shapes slightly larger than flat ones, so they look the same size.

**When to use it:** Use it in logos, icons, and custom letters. Fonts already have it.

**Typical value:**

- **Rule of thumb:** 1 to 3% of the height for round shapes, and a little more for sharp points.

**Prompt phrase:**

```text
Let the round letters pass the cap line and baseline by 2%, so they look as tall as the H and Z.
```

**Neighboring words:** *optical correction* (fixing what the eye sees wrong), *cap line* (the top of capitals), *optical centering* (the same idea for position)

<sub>[Example source](examples/typography.pairs)</sub>

## Script-aware spacing

![A bilingual airport sign. Bad: Tracking tears Arabic letters apart. Good: Letters join, tracking stays on Latin.](images/typography/script-aware-spacing.png)

**Look at:** the Arabic word. Its letters must connect.

**What it is:** Applying spacing, capitals, and italics only to the writing systems that can take them.

**When to use it:** Check it in every product that is translated. Arabic and Persian letters join, and many scripts have no capitals or italics.

**Typical value:**

- **Rule of thumb:** set letter-spacing to 0, no uppercase, no slant, and 10 to 20% larger size for Arabic.

**Prompt phrase:**

```text
For Arabic text remove letter-spacing and uppercase, increase size by 15% and line height to 1.7, and mirror the layout.
```

**Neighboring words:** *cursive joining* (letters that connect), *right-to-left* (the reading direction of Arabic and Hebrew), *kashida* (the Arabic way to stretch a word)

<sub>[Example source](examples/typography.pairs)</sub>

## Mixed-script spacing

![A Japanese news headline with Latin names and numbers. Bad: Latin letters stick to Japanese. Good: A thin gap on each side.](images/typography/mixed-script-spacing.png)

**Look at:** the edges of iPhone, 2027, and AI.

**What it is:** A small space between Chinese, Japanese, or Korean characters and Latin letters or numbers.

**When to use it:** Use it in all Chinese, Japanese, and Korean text that contains Latin words.

**Typical value:**

- **Sourced:** CSS has text-autospace, so nobody needs to type extra spaces ([MDN, text-autospace](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-autospace)).
- **Rule of thumb:** about one eighth to one quarter of a character's width.

**Prompt phrase:**

```text
Set text-autospace: normal for Japanese and Chinese text, and remove hand-typed spaces around Latin words.
```

**Neighboring words:** *CJK* (Chinese, Japanese, Korean), *full-width* (as wide as a square character), *kinsoku* (Japanese rules for line breaks)

<sub>[Example source](examples/typography.pairs)</sub>

## Leader dots

![A wine bar's menu. Bad: The eye jumps the gap and lands wrong. Good: Dots carry the eye across.](images/typography/leader-dots.png)

**Look at:** the way from a dish to its price.

**What it is:** A row of dots that connects an item on the left with its number on the right.

**When to use it:** Use them for menus, contents pages, and price lists with wide gaps. In apps, moving the price closer often works better.

**Typical value:**

- **Rule of thumb:** use light, evenly spaced dots that line up from row to row, with a small gap at both ends.

**Prompt phrase:**

```text
Connect dishes and prices with leader dots in light gray, aligned in columns, with 8 px of space at each end.
```

**Neighboring words:** *tab leader* (the word in text programs), *zebra stripes* (another way to guide the eye), *flush right* (lined up on the right)

<sub>[Example source](examples/typography.pairs)</sub>

## Blackletter lowercase rule

![A brewery label in Gothic lettering. Bad: All capitals in blackletter: unreadable. Good: Capitals only at the start of words.](images/typography/blackletter-lowercase.png)

**Look at:** how quickly you can read the name.

**What it is:** Setting ornate scripts, such as blackletter, in small letters, because their capitals were drawn to stand alone.

**When to use it:** Follow it for blackletter, formal scripts, and any typeface with decorated capitals.

**Typical value:**

- **Rule of thumb:** use such fonts for 1 to 4 words, above 40 px, and never add letter-spacing.

**Prompt phrase:**

```text
Set the brewery name in blackletter with capitals only at the start of each word, no letter-spacing, and all other text in a plain serif.
```

**Neighboring words:** *blackletter* (the dense medieval style), *swash* (a decorative stroke), *versal* (a decorated capital)

<sub>[Example source](examples/typography.pairs)</sub>

## Ligature

![A bakery sign in a serif typeface. Bad: The f bumps into the dot of the i. Good: fi and ffi drawn as one shape.](images/typography/ligature.png)

**Look at:** where f meets i.

**What it is:** Two or three letters drawn as one joined shape because they would collide.

**When to use it:** Leave them on for serif reading text. Turn them off in tracked text and codes.

**Typical value:**

- **Sourced:** CSS controls them with font-variant-ligatures ([MDN, font-variant-ligatures](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-ligatures)).

**Prompt phrase:**

```text
Turn on common ligatures for serif text and titles, and turn them off wherever letter-spacing is not zero.
```

**Neighboring words:** *glyph* (one drawn shape), *discretionary ligature* (a decorative one, such as ct), *ampersand* (an old ligature of e and t)

<sub>[Example source](examples/typography.pairs)</sub>

## Real superscript

![A science note with units and footnotes. Bad: Shrunken figures: thin and pushing lines. Good: Small figures drawn as sturdy as the text.](images/typography/real-superscript.png)

**Look at:** the thickness of the raised numbers, and the space between the lines.

**What it is:** Small raised or lowered characters drawn to match the weight of the text.

**When to use it:** Use them for footnotes, units, and formulas.

**Typical value:**

- **Sourced:** CSS offers them through font-variant-position when the font has them ([MDN, font-variant-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variant-position)).
- **Rule of thumb:** without them, use 65 to 70% size, one step heavier, and line-height: 0, so lines don't move.

**Prompt phrase:**

```text
Use the font's real superscripts for footnotes and units. As a fallback use 0.68em, weight 600, and line-height 0.
```

**Neighboring words:** *subscript* (lowered, as in H₂O), *baseline shift* (moving a character up or down), *numero* (the № sign)

<sub>[Example source](examples/typography.pairs)</sub>

## Small caps

![The opening line of a biography. Bad: Shrunken capitals: thin and pale. Good: Small capitals with matching strokes.](images/typography/small-caps.png)

**Look at:** the thickness of the capital letters compared with the text.

**What it is:** Capital letters drawn at the height of lowercase letters.

**When to use it:** Use them for the first words of a chapter, for initials such as NASA in long text, and for names in plays.

**Typical value:**

- **Sourced:** browsers fake them by shrinking capitals when the font has none, unless you forbid it ([MDN, font-synthesis-small-caps](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)).
- **Rule of thumb:** track them by 3 to 6%.

**Prompt phrase:**

```text
Set the first four words of each chapter in true small caps, tracked +0.05em. If the font has none, use normal text instead.
```

**Neighboring words:** *all-small-caps* (capitals turned into small caps too), *cap height* (the height of normal capitals), *lead-in* (a special style for the first words)

<sub>[Example source](examples/typography.pairs)</sub>
<!-- pairs:end -->
