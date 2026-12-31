<!-- status: samples -->
# UI patterns

## Empty state

![An invoices page with no invoices. Bad: only the words No data. Good: an icon, a title, a short explanation, and a New invoice button.](images/ui-patterns/empty-state.png)

**Look at:** the space under the table header. The left side leaves you stuck; the right side tells you what to do.

**What it is:** What a screen shows when there is nothing to display yet, whether from first use, an empty search, or an error.

**When to use it:** Design one for every list, table, inbox, and search result. Say whether it covers first use, no results, or an error, because each needs a different message.

**Typical value:**

- **Sourced:** a short title, one line on the next step, and a primary action; the image is optional. Phrase the title positively where you can ([Carbon, Empty states](https://github.com/carbon-design-system/carbon-website/blob/main/src/pages/patterns/empty-states-pattern/index.mdx)).

**Prompt phrase:**

```text
Add a first-use empty state to the invoices table: a small icon, a positive title, one sentence on what will appear here, and one primary button that creates the first invoice.
```

**Neighboring words:** *skeleton screen* (gray shapes while loading), *zero results*, *call to action*

<sub>[Example source](examples/ui-patterns/empty-state.html)</sub>
