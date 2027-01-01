<!-- status: done -->
# Critique

<!-- pairs:start -->
## Alignment break

![A conference badge page. Bad: Seven left edges. Good: Two left edges.](images/critique/alignment-break.png)

**Look at:** count the vertical lines where things begin.

**What it is:** A place where an element misses the edge that others share.

**When to use it:** Look for it first in every review, because it's the fastest flaw to fix. Lay a ruler on every left edge.

**Typical value:**

- **Rule of thumb:** at most 2 or 3 vertical start lines per screen. Something is either exactly on a line or clearly away from it.

**Prompt phrase:**

```text
List every distinct left edge on this page. Then reduce them to two: 24 px and 120 px.
```

**Neighboring words:** *edge* (a line things share), *grid break* (leaving the line on purpose), *optical alignment* (fixing by eye)

<sub>[Example source](examples/critique.pairs)</sub>

## Orphaned control

![Two lists on a trip page. Bad: Which list does "Add" belong to?. Good: The button sits inside its list.](images/critique/orphaned-control.png)

**Look at:** the distance between the button and its list.

**What it is:** A control placed so far from what it changes that people can't tell what it does.

**When to use it:** Look for it in toolbars, floating buttons, and links at the bottom of pages.

**Typical value:**

- **Rule of thumb:** within about 24 px of the thing it changes, or inside the same frame.

**Prompt phrase:**

```text
Move every Add button into the header of the list it changes, and name it: "Add stop", "Add
guest".
```

**Neighboring words:** *proximity* (near things belong together), *mapping* (control and effect match), *common region* (one frame for both)

<sub>[Example source](examples/critique.pairs)</sub>

## Near-duplicate styles

![Settings tiles from three designers. Bad: Four grays, four radii, three blues. Good: One gray, one radius, one blue.](images/critique/near-duplicate-styles.png)

**Look at:** the corners, the blues, and the grays.

**What it is:** Values that are almost the same but not quite, which makes a design look careless.

**When to use it:** Search for it before a release: list all colors, sizes, radii, and shadows in use.

**Typical value:**

- **Rule of thumb:** two values closer than about 10% should become one.

**Prompt phrase:**

```text
Audit this page: list every distinct color, radius, font size, and shadow, and merge all
that differ by less than 10%.
```

**Neighboring words:** *design debt* (small flaws that add up), *token* (one named value), *drift* (copies that slowly change)

<sub>[Example source](examples/critique.pairs)</sub>

## Signifier

![A lending library page. Bad: Plain text: can I press this?. Good: Shape, color, and underline say yes.](images/critique/signifier.png)

**Look at:** point at everything that can be pressed.

**What it is:** A visible sign that tells people where they can act.

**When to use it:** Check it for links in text, cards, icons, and things that can be swiped.

**Typical value:**

- **Sourced:** Don Norman asks designers to provide signifiers instead of talking about affordances ([Don Norman, Signifiers, not affordances](https://jnd.org/signifiers-not-affordances/)).
- **Rule of thumb:** links get color plus underline, buttons a filled or outlined shape, and hidden rows a cut-off item.

**Prompt phrase:**

```text
Mark every clickable thing with at least one visible sign without hover: underline, button
shape, or arrow. Remove those signs from everything else.
```

**Neighboring words:** *affordance* (what a thing lets you do), *false affordance* (looks clickable but isn't), *feedback* (what happens after)

<sub>[Example source](examples/critique.pairs)</sub>

## Confirmshaming

![A newsletter box. Bad: "No thanks, I hate saving money". Good: A plain, equal "No thanks".](images/critique/confirmshaming.png)

**Look at:** the words of the second choice.

**What it is:** Wording the “no” so that people feel guilty for choosing it.

**When to use it:** Name it in reviews and remove it. It wins clicks and loses trust.

**Typical value:**

- **Sourced:** it's listed among deceptive patterns collected by Harry Brignull ([Deceptive Patterns, Confirmshaming](https://www.deceptive.design/types/confirmshaming)).
- **Rule of thumb:** yes and no use the same neutral tone, and no is as easy to find as yes.

**Prompt phrase:**

```text
Rewrite the decline button without guilt: "No thanks". Same size as the accept button,
outline style.
```

**Neighboring words:** *deceptive pattern* (tricks against the user), *nudge* (an honest push), *consent* (a free choice)

<sub>[Example source](examples/critique.pairs)</sub>

## Subtraction

![A profile card. Bad: Borders, badges, icons, shadows, colors. Good: Removed until something was missed.](images/critique/subtraction.png)

**Look at:** what's gone, and whether you miss it.

**What it is:** Removing elements one by one until the design gets worse, then putting the last one back.

**When to use it:** Do it near the end of every design.

**Typical value:**

- **Rule of thumb:** try to remove 30% of the lines, colors, and words.

**Prompt phrase:**

```text
Remove one element at a time from this card: borders, icons, badges, extra text. Stop when a
needed fact disappears. List what you removed.
```

**Neighboring words:** *visual noise* (extras that distract), *data-ink ratio* (the same idea for charts), *minimalism* (a style that lives from this)

<sub>[Example source](examples/critique.pairs)</sub>

## Tone mismatch

![A letter about a hospital bill. Bad: Party style for a hospital bill. Good: Calm type, quiet color.](images/critique/tone-mismatch.png)

**Look at:** what the letter makes you feel before you read it.

**What it is:** A look or wording that doesn't fit the situation the reader is in.

**When to use it:** Check every message for the worst moment in which someone may read it.

**Typical value:**

- **Rule of thumb:** name the reader's feeling in one word, such as worried, and test whether type, color, and words respect it.

**Prompt phrase:**

```text
The reader is worried and tired. Use a quiet serif, dark blue on white, no exclamation
marks, the amount first, and one phone number.
```

**Neighboring words:** *tone* (how something is said), *voice* (the steady character of a brand), *register* (formal or casual)

<sub>[Example source](examples/critique.pairs)</sub>

## Happy path bias

![A row of statistic tiles with real numbers. Bad: Designed only for perfect data. Good: Works with 0, 1, and 1,000 too.](images/critique/happy-path-bias.png)

**Look at:** the tiles with very large and with missing numbers.

**What it is:** Designing only for the case in which everything is there and fits.

**When to use it:** Ask in every review: what if it's empty, one, very many, very long, late, or wrong?

**Typical value:**

- **Rule of thumb:** check at least 6 cases: empty, one, many, long text, error, and loading.

**Prompt phrase:**

```text
Show this screen in 6 states: empty, one item, 1,000 items, longest name, error, and
loading.
```

**Neighboring words:** *edge case* (a rare situation), *empty state* (nothing there yet), *stress test* (trying extreme content)

<sub>[Example source](examples/critique.pairs)</sub>

## Premature polish

![Two drafts of a ticket page. Bad: Perfect shadows on a confusing order. Good: Rough sketch, right order.](images/critique/premature-polish.png)

**Look at:** which draft would help a traveler sooner.

**What it is:** Working on fine details before the structure is right.

**When to use it:** Point it out in early reviews: first content and order, then layout, then color and detail.

**Typical value:**

- **Rule of thumb:** give feedback in this order: goal, content, order, layout, style, detail.

**Prompt phrase:**

```text
Show me 3 rough gray versions that differ in content order only. No colors, shadows, or
final text yet.
```

**Neighboring words:** *fidelity* (how finished a draft looks), *wireframe* (a rough plan), *bikeshedding* (long talks about small things)

<sub>[Example source](examples/critique.pairs)</sub>

## Darling

![A clock widget. Bad: The beautiful clock hides the time. Good: The time first, the idea stays small.](images/critique/darling.png)

**Look at:** how long you need to read the time.

**What it is:** A detail the designer loves but that hurts the purpose.

**When to use it:** Ask “Would anyone miss it?” about the part you're most proud of.

**Typical value:**

- **Rule of thumb:** test with 5 people. If 2 of them stumble over it, cut it or make it smaller.

**Prompt phrase:**

```text
Name the most decorative element on this screen, say what it costs the reader, and show the
design without it.
```

**Neighboring words:** *premature polish* (detail too early), *form follows function* (use before looks), *subtraction* (removing to improve)

<sub>[Example source](examples/critique.pairs)</sub>

## Reading level

![The rule for canceling a ticket. Bad: 38-word sentence, legal words. Good: Short sentences, everyday words.](images/critique/reading-level.png)

**Look at:** how often you must read it to answer: do I get my money back?

**What it is:** How many years of school a text requires.

**When to use it:** Check it for everything people must understand quickly: rules, errors, health, and money.

**Typical value:**

- **Sourced:** WCAG's strictest level asks for a simpler version if a text needs more than lower secondary education ([W3C, WCAG 2.2, Reading Level](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html)).
- **Rule of thumb:** 15 to 20 words per sentence, one idea each, and a reading level of about grade 8.

**Prompt phrase:**

```text
Rewrite this rule at a grade 7 reading level: sentences under 15 words, "you" and "we", no
legal terms, the answer first.
```

**Neighboring words:** *plain language* (writing for quick understanding), *front-loading* (answer first), *jargon* (words only insiders know)

<sub>[Example source](examples/critique.pairs)</sub>

## Banner blindness

![A swimming pool website. Bad: Key news dressed as an ad: skipped. Good: Same news, part of the content.](images/critique/banner-blindness.png)

**Look at:** whether you noticed that the pool is closed.

**What it is:** People ignore everything that looks like advertising, even if it's important.

**When to use it:** Watch for it when something bright and boxed gets no clicks.

**Typical value:**

- **Sourced:** in eye-tracking studies people read the text and barely looked at the ads, and they ignore ads anywhere on the page ([NN/g, Banner Blindness: Old and New Findings](https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/)).
- **Rule of thumb:** important news goes into the main column, in the page's normal style, above the thing it affects.

**Prompt phrase:**

```text
Move the closing notice out of the colored banner. Make it the first line above the opening
hours, in body text with a warning icon.
```

**Neighboring words:** *selective attention* (seeing only what we look for), *inline alert* (a message in the content), *ad-like styling* (what triggers it)

<sub>[Example source](examples/critique.pairs)</sub>
<!-- pairs:end -->
