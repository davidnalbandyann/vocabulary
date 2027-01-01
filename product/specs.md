<!-- status: done -->
# Specs

<!-- pairs:start -->
## Acceptance criteria

<table>
<tr><th width="50%">✕ Bad: "The upload should work well"</th><th width="50%">✓ Good: Each line can be answered with yes or no</th></tr>
<tr><td valign="top">

- The upload should be fast
- Errors are handled well
- It looks good on the phone

</td><td valign="top">

**Given** a photo of 12 MB, **when** I choose it, **then** I see a preview within 1 s and a progress bar.

**Given** a file of 60 MB, **when** I choose it, **then** it says "Up to 50 MB. Yours has 60 MB", and my text stays.

</td></tr>
</table>

**What it is:** Conditions that say when a piece of work is finished.

**When to use it:** Write them for every task, before the work begins.

**Typical value:**

- **Sourced:** Given, When, and Then are the steps of the Gherkin language ([Gherkin Reference](https://cucumber.io/docs/gherkin/reference/)).
- **Rule of thumb:** 3 to 7 per task, with at least one for when something goes wrong.

**Prompt phrase:**

```text
Write acceptance criteria as Given, When, Then: the normal case, an error, an empty state, a
limit, and a missing permission. Use concrete values.
```

**Neighboring words:** *definition of done* (applies to all tasks), *edge case* (a rare situation), *testable* (can be checked)

<sub>[Example source](examples/specs.pairs)</sub>

## Edge case list

<table>
<tr><th width="50%">✕ Bad: Only the sunny path</th><th width="50%">✓ Good: Zero, one, too many, twice, and at the same time</th></tr>
<tr><td valign="top">

You choose guests and send the invitation.

</td><td valign="top">

| Situation | What happens |
| --- | --- |
| No guests | button is off, with a reason |
| Same guest twice | counts once |
| Guest is the host | "You're already there" |
| Mail bounces | red dot and "Check address" |
| 400 guests | sent in batches, with progress |

</td></tr>
</table>

**What it is:** A list of unusual situations together with what should happen in them.

**When to use it:** Write it before development starts. There, a question costs a minute.

**Typical value:**

- **Rule of thumb:** go through: nothing, one, very many, very long, twice, offline, no permission, at the same time, wrong time zone.

**Prompt phrase:**

```text
List 12 edge cases for this feature with the expected behavior. Mark which are likely in the
first week.
```

**Neighboring words:** *happy path* (everything goes well), *boundary value* (exactly at the limit), *race* (two at once)

<sub>[Example source](examples/specs.pairs)</sub>

## Requirement levels

<table>
<tr><th width="50%">✕ Bad: "should", "could", "ideally"</th><th width="50%">✓ Good: MUST, SHOULD, MAY: each has one meaning</th></tr>
<tr><td valign="top">

The app should ideally save automatically, and it would be great if that also worked offline.

</td><td valign="top">

- Each change **MUST** be saved within 2 s.
- Without a network, changes **MUST** stay on the device.
- The app **SHOULD** show the last time it saved. *(Not on watches: too small.)*
- People **MAY** save by hand.

</td></tr>
</table>

**What it is:** Fixed words that say how binding a requirement is.

**When to use it:** Use them in specs that several teams work from.

**Typical value:**

- **Sourced:** MUST is an absolute requirement. SHOULD may be ignored for good reasons. MAY is truly optional ([IETF, RFC 2119](https://www.rfc-editor.org/rfc/rfc2119.html)).
- **Rule of thumb:** if more than about two thirds are MUST, look again.

**Prompt phrase:**

```text
Rewrite the requirements with MUST, SHOULD, and MAY as in RFC 2119. Add to each SHOULD when
it may be ignored.
```

**Neighboring words:** *normative* (binding), *ambiguity* (can be read in two ways), *exception* (the allowed case)

<sub>[Example source](examples/specs.pairs)</sub>

## Working backwards

<table>
<tr><th width="50%">✕ Bad: Starts with the list of functions</th><th width="50%">✓ Good: Starts with the news that customers will read</th></tr>
<tr><td valign="top">

**Feature: absence module**

- Calendar
- Approval process
- Export as CSV

</td><td valign="top">

**Ask for vacation in one sentence**

*Lyon, 3 June.* Write "Friday off", and by lunch you have an answer. The app checks who else is away.

"I used to fill in a form and then look for my boss." *(Zoé, nurse)*

**Hard question:** what if two people want the same Friday?

</td></tr>
</table>

**What it is:** Writing the announcement first, and only then planning the product.

**When to use it:** Use it for new products and large features.

**Typical value:**

- **Sourced:** at Amazon, the document is a press release with frequently asked questions, called PR/FAQ ([About Amazon](https://www.aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes)).
- **Rule of thumb:** one page. If it's boring, the product probably is too.

**Prompt phrase:**

```text
Write a one-page press release from the launch day: headline, problem, solution, customer
quote, first step. Then the 5 hardest questions with honest answers.
```

**Neighboring words:** *PR/FAQ* (press release plus questions), *customer quote* (invented at first, but it must be plausible), *launch tier* (how big the launch is)

<sub>[Example source](examples/specs.pairs)</sub>

## User story

<table>
<tr><th width="50%">✕ Bad: A task in disguise</th><th width="50%">✓ Good: Small, useful by itself, and testable</th></tr>
<tr><td valign="top">

As a developer, I want a table "reminders", so that I can store reminders.

</td><td valign="top">

As someone who **forgets medicine**, I want a text at **one fixed time a day**, so that I don't miss a dose.

*(Several times and snooze come in the next story.)*

</td></tr>
</table>

**What it is:** A small piece of work, described from the view of the person who benefits from it.

**When to use it:** Use it to cut large features into pieces that bring something on their own.

**Typical value:**

- **Rule of thumb:** fits into 1 to 3 days. INVEST is a good check: independent, negotiable, valuable, estimable, small, and testable.

**Prompt phrase:**

```text
Split this feature into user stories that are each useful and under 3 days. The first must
already work from start to finish, even if it's ugly.
```

**Neighboring words:** *vertical slice* (thin, but complete), *epic* (a large story), *INVEST* (the checklist)

<sub>[Example source](examples/specs.pairs)</sub>

## Vertical slice

<table>
<tr><th width="50%">✕ Bad: First all of the database, then all of the screens</th><th width="50%">✓ Good: A thin strip through everything</th></tr>
<tr><td valign="top">

```mermaid
flowchart TD
  W1[Weeks 1 to 4: database] --> W2[Weeks 5 to 8: server] --> W3[Weeks 9 to 12: screens] --> W4[Week 13: first try]
```

</td><td valign="top">

```mermaid
flowchart TD
  W1[Week 1: book one fixed time] --> W2[Week 2: choose a time]
  W2 --> W3[Week 3: cancel]
  W3 --> W4[Week 4: pay]
```

</td></tr>
</table>

**What it is:** A small piece that goes through all layers and already works for a user.

**When to use it:** Use it for the first version and for each step after it.

**Typical value:**

- **Rule of thumb:** the first slice should be usable after about 1 week.

**Prompt phrase:**

```text
Plan 4 vertical slices. After each, someone must be able to do something real with it. Name
what's missing on purpose each time.
```

**Neighboring words:** *walking skeleton* (the thinnest version that runs), *horizontal layer* (only one part, useless alone), *integration risk* (parts that don't fit)

<sub>[Example source](examples/specs.pairs)</sub>

## Decision record

<table>
<tr><th width="50%">✕ Bad: "We decided that in some meeting"</th><th width="50%">✓ Good: What, why, what else, and what follows</th></tr>
<tr><td valign="top">

"Why don't we have usernames?"

"No idea. It was always like that."

</td><td valign="top">

**012: login only with an email link** *(4 May)*

**Because:** 41% of support was about passwords

**Rejected:** usernames (forgotten), phone (costs per text)

**The price:** without email access, nobody gets in

**Look again if:** over 3% of links don't arrive

</td></tr>
</table>

**What it is:** A short note on an important decision and its reasons.

**When to use it:** Write it for every decision somebody will ask about in six months.

**Typical value:**

- **Sourced:** a collection of templates and explanations is at [adr.github.io](https://adr.github.io/).
- **Rule of thumb:** under one page. Never change it later. Write a new one that replaces it.

**Prompt phrase:**

```text
Write a decision record from this discussion: context, decision, two rejected options with
the reason, consequences including the bad ones, and when we'd look at it again.
```

**Neighboring words:** *ADR* (architecture decision record), *context* (what was true then), *superseded* (replaced by a newer one)

<sub>[Example source](examples/specs.pairs)</sub>

## Open question log

<table>
<tr><th width="50%">✕ Bad: The gap is filled with a guess</th><th width="50%">✓ Good: Question, owner, date, and what's blocked</th></tr>
<tr><td valign="top">

"Invoices are sent (TBD), probably monthly?"

</td><td valign="top">

| Question | Who | By | Until then |
| --- | --- | --- | --- |
| Invoice on the 1st or on the signup day? | Femi | 9 May | on the 1st |
| Do schools pay VAT? | Ines, tax office | 16 May | **blocks the price page** |

</td></tr>
</table>

**What it is:** A visible list of what nobody knows yet.

**When to use it:** Put it at the top of every spec.

**Typical value:**

- **Rule of thumb:** each question has one person, one date, and the assumption that applies until then.

**Prompt phrase:**

```text
Find everything in this spec that's undefined or contradictory. Turn it into questions with
an owner, a date, and a default assumption.
```

**Neighboring words:** *TBD* (to be decided, useless without a name), *default assumption* (what applies until then), *blocker* (stops the work)

<sub>[Example source](examples/specs.pairs)</sub>

## Rabbit hole

<table>
<tr><th width="50%">✕ Bad: Disappears into the details in week 3</th><th width="50%">✓ Good: Marked on the map before you start</th></tr>
<tr><td valign="top">

"Recurring events? Sure, that's just a check mark."

*(three weeks later: "every last Friday except holidays")*

</td><td valign="top">

**Rabbit hole:** recurring events

**Our decision:** only "every week", up to 12 times. Each copy is a normal event.

**What we lose:** changing all of them at once

</td></tr>
</table>

**What it is:** A detail that looks small and can swallow weeks.

**When to use it:** Look for it before you commit to a date.

**Typical value:**

- **Sourced:** Shape Up recommends looking for rabbit holes and declaring things out of bounds before the work starts ([Shape Up, Risks and Rabbit Holes](https://basecamp.com/shapeup/1.4-chapter-05)).
- **Rule of thumb:** typical: time zones, permissions, undo, importing old data, real-time, and print.

**Prompt phrase:**

```text
Name 5 rabbit holes in this plan. For each, give the simplest decision that avoids it, and
what we lose by that.
```

**Neighboring words:** *no-go* (deliberately excluded), *scope hammering* (cutting until it fits), *unknown* (nobody knows yet)

<sub>[Example source](examples/specs.pairs)</sub>

## Good enough for release

<table>
<tr><th width="50%">✕ Bad: "When it's finished"</th><th width="50%">✓ Good: A list that someone can tick off</th></tr>
<tr><td valign="top">

"I think we can launch. Or what do you think?"

</td><td valign="top">

**Blocks the launch**
- [x] Booking works in 4 browsers *(Ari)*
- [x] Usable by keyboard *(Noor)*
- [ ] Support has answers to 10 questions *(Jo)*

**Within 2 weeks**
- [ ] Calendar export

**Known:** long names are cut off on old phones

</td></tr>
</table>

**What it is:** The conditions under which something may go out.

**When to use it:** Write them at the beginning, when nobody is tired yet.

**Typical value:**

- **Rule of thumb:** include: function, speed, accessibility, support, legal, and the way back.

**Prompt phrase:**

```text
Write release criteria with a measurable value and a name each. Separate "blocks the launch"
from "follows within 2 weeks".
```

**Neighboring words:** *go or no-go* (the decision), *quality bar* (the minimum), *known issue* (known and accepted)

<sub>[Example source](examples/specs.pairs)</sub>
<!-- pairs:end -->
