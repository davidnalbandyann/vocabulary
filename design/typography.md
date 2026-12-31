<!-- status: samples -->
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
