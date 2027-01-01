<!-- status: done -->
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
Add a first-use empty state to the invoices table: a small icon, a positive title, one
sentence on what will appear here, and one primary button that creates the first invoice.
```

**Neighboring words:** *skeleton screen* (gray shapes while loading), *zero results*, *call to action*

<sub>[Example source](examples/ui-patterns/empty-state.html)</sub>

<!-- pairs:start -->
## Toast

![A drawing app after saving. Bad: A dialog stops you for good news. Good: A small note that leaves by itself.](images/ui-patterns/toast.png)

**Look at:** whether you can go on drawing.

**What it is:** A short message that appears at the edge of the screen and disappears again.

**When to use it:** Use it for small results that need no answer. Never use it for errors people must act on.

**Typical value:**

- **Sourced:** Carbon describes toasts as non-modal, time-based messages that disappear after a few seconds ([IBM Carbon, Notification](https://carbondesignsystem.com/components/notification/usage/)).
- **Rule of thumb:** show it for 4 to 8 s, longer with more text or a button, with one line and at most one action.

**Prompt phrase:**

```text
Confirm saving with a toast at the bottom center for 5 s, one line, with an Undo action.
Announce it with role="status".
```

**Neighboring words:** *snackbar* (Google's name), *banner* (a message that stays), *status message* (the accessibility word)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Modal dialog

![Renaming a playlist. Bad: Floats in the page: what's active?. Good: Page dimmed, one task in front.](images/ui-patterns/modal-dialog.png)

**Look at:** the page behind the box.

**What it is:** A box on top of the page that must be answered or closed before anything else can be used.

**When to use it:** Use it for one short task or an important question. Don't use it for long forms or advertising.

**Typical value:**

- **Sourced:** keyboard focus moves into the dialog and stays there until it closes, and Escape closes it ([W3C, ARIA patterns, Dialog (Modal) pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)).
- **Rule of thumb:** 400 to 560 px wide, page dimmed by 40 to 60%, at most 2 buttons.

**Prompt phrase:**

```text
Open a 440 px modal with a 50% black backdrop, focus the name field, close on Escape and
backdrop click, and return focus to the button.
```

**Neighboring words:** *backdrop* (the dark layer), *non-modal* (the page stays usable), *lightbox* (a modal for pictures)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Bottom sheet

![Sharing a photo on a phone. Bad: A tiny menu at the far top corner. Good: A panel from below, under the thumb.](images/ui-patterns/bottom-sheet.png)

**Look at:** the distance between the thumb and the choices.

**What it is:** A panel that slides up from the bottom edge of a phone screen.

**When to use it:** Use it for short lists of actions, filters, and details of a thing on a map.

**Typical value:**

- **Rule of thumb:** leave part of the page visible, show a small handle, round the top corners by 16 to 28 px, and use rows of 48 to 56 px.

**Prompt phrase:**

```text
Show the share actions in a bottom sheet: 24 px top radius, grab handle, 52 px rows, closes
by swiping down, tapping outside, or Back.
```

**Neighboring words:** *action sheet* (a sheet with only actions), *drawer* (a panel from the side), *detent* (a height where the sheet stops)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Command palette

![A writing app. Bad: Search five menus for one command. Good: Press ⌘K, type "pdf", done.](images/ui-patterns/command-palette.png)

**Look at:** the number of steps to reach “Export as PDF”.

**What it is:** A search box over the page that finds and runs any command or page by typing.

**When to use it:** Use it for tools people use every day. It adds to menus and doesn't replace them.

**Typical value:**

- **Rule of thumb:** open with ⌘K or Ctrl+K, show results in under 100 ms, list recent commands first, and show each shortcut.

**Prompt phrase:**

```text
Add a command palette on ⌘K: fuzzy search over commands and pages, recent first, arrow keys
and Enter, with shortcuts at the right.
```

**Neighboring words:** *fuzzy search* (finds words with missing letters), *shortcut* (a key combination), *launcher* (the same idea for a whole computer)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Segmented control

![A tide chart with a time range. Bad: A hidden list for three options. Good: All three visible, one tap.](images/ui-patterns/segmented-control.png)

**Look at:** how many options you see without tapping.

**What it is:** A row of 2 to 5 joined buttons of which exactly one is active.

**When to use it:** Use it to switch the view or range of the same content. For more options use a select list or tabs.

**Typical value:**

- **Rule of thumb:** 2 to 5 options, 1 or 2 words each, equal widths, 36 to 44 px high.

**Prompt phrase:**

```text
Replace the range dropdown with a segmented control: Day, Week, Month, with equal widths and
a white sliding thumb.
```

**Neighboring words:** *tabs* (switch between different content), *radio group* (the same choice in a form), *content switcher* (Carbon's name)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Stepper

![Registering a boat. Bad: How long is this going to take?. Good: Step 2 of 4, with names.](images/ui-patterns/stepper.png)

**Look at:** whether you know what's behind you and ahead.

**What it is:** A row of numbered steps that shows where you are in a longer task.

**When to use it:** Use it for tasks with 3 to 6 fixed steps. Let people go back without losing anything.

**Typical value:**

- **Rule of thumb:** name each step in 1 or 2 words. On phones shorten it to “Step 2 of 4: Engine”.

**Prompt phrase:**

```text
Add a stepper with 4 named steps. Finished steps show a check and can be opened again, the
current one is filled, and later ones are outlined.
```

**Neighboring words:** *progress indicator* (Carbon's name), *wizard* (a task split into pages), *number input* (sometimes also called stepper)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Breadcrumb

![A spare parts shop. Bad: Only a Back link: back to what?. Good: The whole path, each part a link.](images/ui-patterns/breadcrumb.png)

**Look at:** the line above the title.

**What it is:** A line of links that shows where a page sits in the structure.

**When to use it:** Use it for sites with 3 or more levels, such as shops and docs.

**Typical value:**

- **Sourced:** it's a list of links to the parent pages, in order ([W3C, ARIA patterns, Breadcrumb pattern](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/)).
- **Rule of thumb:** 13 to 14 px, above the title. On phones show only the parent, with a back arrow.

**Prompt phrase:**

```text
Add a breadcrumb above the title: Home / Engine / Cooling / Water pumps, all but the last as
links.
```

**Neighboring words:** *back link* (one step back), *hierarchy* (levels of pages), *wayfinding* (knowing where you are)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Typeahead

![Searching for a port. Bad: Type it perfectly or find nothing. Good: Suggestions after two letters, match in bold.](images/ui-patterns/typeahead.png)

**Look at:** the list under the field.

**What it is:** A field that suggests matching entries while you type.

**When to use it:** Use it for places, names, products, and lists of more than about 15 options.

**Typical value:**

- **Sourced:** the accessible version is called a combobox, with arrow keys to move through the list ([W3C, ARIA patterns, Combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)).
- **Rule of thumb:** start after 1 or 2 letters, wait 150 to 250 ms, show 5 to 8 results, and forgive typing mistakes.

**Prompt phrase:**

```text
Add typeahead to the port field: from 2 letters, 200 ms debounce, 6 results, bold match,
country at the right, tolerant of accents.
```

**Neighboring words:** *autocomplete* (another name), *combobox* (field plus list), *debounce* (waiting for a pause in typing)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Faceted search

![A used-boat market. Bad: One long list, no way in. Good: Filters with counts, chosen ones on top.](images/ui-patterns/faceted-search.png)

**Look at:** the numbers beside the filters and the chips at the top.

**What it is:** Narrowing a list by several properties at once, each with the number of results.

**When to use it:** Use it for shops, archives, and any list of over about 50 items.

**Typical value:**

- **Rule of thumb:** show 4 to 7 properties, sort values by count, never offer a value with 0 results, and show chosen filters as removable chips.

**Prompt phrase:**

```text
Add faceted filters for type, length, and price with live counts. Show active filters as
chips with × and a Clear all link.
```

**Neighboring words:** *filter* (one condition), *sort* (only changes the order), *chip* (a small removable tag)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Load more with count

![The end of a photo list. Bad: Endless list: footer never reached. Good: 24 shown, a button, and a count.](images/ui-patterns/load-more.png)

**Look at:** whether you know how much is left.

**What it is:** Loading more items on request, with a count of how many you've seen.

**When to use it:** Use it for shops and search results, where people compare and come back. Endless loading fits only feeds.

**Typical value:**

- **Rule of thumb:** 20 to 40 items per step. Going back must return to the same place.

**Prompt phrase:**

```text
Show 24 items, then a "Show 24 more" button with "24 of 186". Keep the scroll position when
coming back.
```

**Neighboring words:** *infinite scroll* (loads by itself), *pagination* (numbered pages), *scroll restoration* (coming back to the same place)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Tooltip

![The toolbar of a drawing app. Bad: Strange icons without names. Good: Name and shortcut on hover and focus.](images/ui-patterns/tooltip.png)

**Look at:** the third icon.

**What it is:** A small label that appears when you point at or focus a control.

**When to use it:** Use it to name icon buttons. Never put needed information or links in it, because touch screens can't show it.

**Typical value:**

- **Sourced:** content shown on hover must be dismissible, hoverable, and stay until the person leaves ([W3C, WCAG 2.2, Content on Hover or Focus](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)).
- **Rule of thumb:** delay of 300 to 700 ms, then none for the neighbors, 1 to 5 words, 12 to 13 px.

**Prompt phrase:**

```text
Add tooltips to all icon buttons: name plus shortcut, 500 ms delay, shown on hover and
keyboard focus, closed with Escape.
```

**Neighboring words:** *popover* (a larger box with content), *toggletip* (opens with a click), *accessible name* (what a screen reader says)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Inline edit

![The name of a boat in its profile. Bad: A separate page to change one word. Good: Click the text and type.](images/ui-patterns/inline-edit.png)

**Look at:** where the change happens.

**What it is:** Changing a value right where it's shown.

**When to use it:** Use it for titles, notes, and table cells. For several fields that belong together use a form.

**Typical value:**

- **Rule of thumb:** show a pencil or a frame on hover, save with Enter or when leaving, cancel with Escape.

**Prompt phrase:**

```text
Make the boat name editable in place: click turns it into a field of the same size, Enter
saves, Escape cancels, with a short "Saved" note.
```

**Neighboring words:** *edit in place* (another name), *autosave* (saving by itself), *read-only* (can't be changed)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Coach mark

![A map app used for the first time. Bad: Seven-page tour before you start. Good: One hint, exactly when it helps.](images/ui-patterns/coach-mark.png)

**Look at:** how much must be read before the first use.

**What it is:** A small hint that points at one control at the moment it becomes useful.

**When to use it:** Use it for one hidden or new feature at a time. Fix the design first if everything needs a hint.

**Typical value:**

- **Rule of thumb:** one at a time, at most 15 words, shown once, easy to close.

**Prompt phrase:**

```text
Don't show a tour. Show one coach mark at the ruler tool the first time someone zooms in:
"Drag to measure a distance", with Got it.
```

**Neighboring words:** *onboarding* (the first use as a whole), *empty state* (another place to teach), *progressive disclosure* (showing things when needed)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Sticky header

![The middle of a long table. Bad: Scrolled down: which column is which?. Good: Column names stay in view.](images/ui-patterns/sticky-header.png)

**Look at:** the top row.

**What it is:** A row or bar that stays visible at the top while the rest scrolls.

**When to use it:** Use it for table headings, filters, and section names. Keep it low on small screens.

**Typical value:**

- **Sourced:** focused elements must not be completely hidden behind it ([W3C, WCAG 2.2, Focus Not Obscured](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html)).
- **Rule of thumb:** 40 to 64 px high, at most 15% of the screen, with a thin shadow once content scrolls below.

**Prompt phrase:**

```text
Keep the table header sticky at the top with a thin shadow, and set scroll-padding-top, so
focused rows aren't hidden.
```

**Neighboring words:** *sticky* (stays while its section is visible), *fixed* (always stays), *scroll padding* (space kept for the header)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Split button

![The end of a document editor. Bad: Three equal buttons for one job. Good: The usual choice, plus a small arrow.](images/ui-patterns/split-button.png)

**Look at:** how fast you find the usual way to send.

**What it is:** A button with one main action and a small part that opens similar actions.

**When to use it:** Use it when about 80% of people want the same version of an action.

**Typical value:**

- **Rule of thumb:** 2 to 5 further choices. Both parts need a touch area of at least 24 px, better 44 px.

**Prompt phrase:**

```text
Merge the three send buttons into a split button: "Send now" as the main part, with an arrow
for "Send tomorrow at 8" and "Pick a time".
```

**Neighboring words:** *menu button* (opens only a menu), *overflow menu* (the ⋯ menu), *default action* (what most people want)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Bulk action bar

![A list of receipts. Bad: Delete one by one, 3 times. Good: Choose several, act once.](images/ui-patterns/bulk-action-bar.png)

**Look at:** the bar at the bottom.

**What it is:** A bar that appears once several items are chosen and offers actions for all of them.

**When to use it:** Use it for lists in which people often change many things at once.

**Typical value:**

- **Rule of thumb:** show the number chosen, 2 to 4 actions, and a way to clear the choice.

**Prompt phrase:**

```text
When rows are checked, show a bar at the bottom: "3 selected", Export, Delete, and a × to
clear. Support Shift+click for ranges.
```

**Neighboring words:** *multi-select* (choosing several), *batch* (Carbon's word), *partial failure* (what to show if some fail)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Input mask

![A card number field. Bad: One box: spaces? dashes? how many digits?. Good: Shape shown, spaces added for you.](images/ui-patterns/input-mask.png)

**Look at:** whether the field tells you the format.

**What it is:** A field that shows the format and puts in spaces while you type.

**When to use it:** Use it only for fixed formats, such as card numbers. Names, addresses, and phone numbers vary too much.

**Typical value:**

- **Rule of thumb:** accept pasted text in every format, and remove spaces before saving.

**Prompt phrase:**

```text
Format the card number in groups of 4 while typing, show the missing digits in gray, open
the number keyboard, and accept pasting.
```

**Neighboring words:** *placeholder* (gray example text), *input mode* (which keyboard opens), *format hint* (a line of text above the field)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Testimonial anatomy

![A customer quote on a product page. Bad: "Great product!" by Anna K.. Good: Full name, job, and a number.](images/ui-patterns/testimonial-anatomy.png)

**Look at:** how much you believe each quote.

**What it is:** A customer quote built from a real result, a full name, a role, and a face.

**When to use it:** Use it beside the claim it supports, not on a separate page. Use only real quotes with permission.

**Typical value:**

- **Rule of thumb:** 15 to 35 words, one number, and one detail only a real customer would know.

**Prompt phrase:**

```text
Write testimonials with one measurable result, full name, job, and place. Put each next to
the feature it proves.
```

**Neighboring words:** *social proof* (trust through others), *case study* (the long version), *logo wall* (weaker proof)

<sub>[Example source](examples/ui-patterns.pairs)</sub>

## Comparison table

![Three ferry tickets. Bad: Three walls of text to compare. Good: One question per row, marks aligned.](images/ui-patterns/comparison-table.png)

**Look at:** how fast you can answer “Which one lets me take a bike?”

**What it is:** A table with options as columns and one property per row.

**When to use it:** Use it for 2 to 4 options that people really compare.

**Typical value:**

- **Rule of thumb:** 5 to 9 rows, the most important first, words where a check mark isn't enough, and the same unit in a row.

**Prompt phrase:**

```text
Compare the three tickets in a table: 5 rows sorted by importance, check marks with words,
and the recommended column lightly tinted.
```

**Neighboring words:** *feature matrix* (another name), *anchor* (the option others are compared with), *parity row* (a row in which all are the same, which you can drop)

<sub>[Example source](examples/ui-patterns.pairs)</sub>
<!-- pairs:end -->
