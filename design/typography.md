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

<sub>[Example source](examples/typography/tabular-figures.html)</sub>
