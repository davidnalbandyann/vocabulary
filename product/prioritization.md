<!-- status: done -->
# Prioritization

<!-- pairs:start -->
## RICE score

<table>
<tr><th width="50%">✕ Bad: The loudest one wins</th><th width="50%">✓ Good: Four numbers that you can argue about</th></tr>
<tr><td valign="top">

"The biggest customer wants dark mode, so dark mode."

</td><td valign="top">

| Idea | Reach | Impact | Conf. | Effort | RICE |
| --- | --- | --- | --- | --- | --- |
| Save draft | 4,000 | 2 | 80% | 1 | **6,400** |
| Dark mode | 6,000 | 0.5 | 80% | 2 | **1,200** |
| Chat | 900 | 3 | 30% | 5 | **162** |

</td></tr>
</table>

**What it is:** A score from reach, impact, and confidence, divided by effort.

**When to use it:** Use it to compare many ideas roughly. It doesn't replace thinking.

**Typical value:**

- **Sourced:** (Reach × Impact × Confidence) ÷ Effort. Impact is 3, 2, 1, 0.5, or 0.25 ([Intercom, RICE](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/)).
- **Rule of thumb:** if two scores are less than about 30% apart, they're equal.

**Prompt phrase:**

```text
Score these 12 ideas with RICE per quarter. Show the source for each reach number, and mark
where a small change turns the order around.
```

**Neighboring words:** *reach* (how many people per period), *confidence* (how sure you are), *person-month* (the unit of effort)

<sub>[Example source](examples/prioritization.pairs)</sub>

## MoSCoW

<table>
<tr><th width="50%">✕ Bad: 31 points, all of them "must"</th><th width="50%">✓ Good: Without these four there's no launch</th></tr>
<tr><td valign="top">

**Must:** login, search, export, dark mode, chat, badges, sounds, statistics, ...

</td><td valign="top">

**Must:** book, pay, cancel, receipt<br>
**Should:** reminder by text<br>
**Could:** calendar export<br>
**Won't this time:** vouchers, waiting list

*Test for "must": would we postpone the launch for it?*

</td></tr>
</table>

**What it is:** Sorting into must, should, could, and won't this time.

**When to use it:** Use it for a fixed date with too much on the list.

**Typical value:**

- **Rule of thumb:** "must" only if the launch would be pointless, illegal, or dangerous without it. At most about 60% of the time for "must".

**Prompt phrase:**

```text
Sort this list with MoSCoW. For every "must", write what would happen on launch day without
it. If nothing bad happens, move it down.
```

**Neighboring words:** *won't have* (not this time), *minimum* (the smallest useful version), *buffer* (time in reserve)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Opportunity cost

<table>
<tr><th width="50%">✕ Bad: "It only takes two weeks"</th><th width="50%">✓ Good: "...and for that, this won't happen"</th></tr>
<tr><td valign="top">

**Sales:** "It only takes two weeks."

**We:** "Okay, we'll squeeze it in."

</td><td valign="top">

**Sales:** "It only takes two weeks."

**We:** "Yes. Then the repair of the invoices moves to June. That's 300 complaints more. Shall we swap?"

</td></tr>
</table>

**What it is:** What you can't do because you're doing something else.

**When to use it:** Name it with every yes.

**Typical value:**

- **Rule of thumb:** every new item must name the item it replaces.

**Prompt phrase:**

```text
For each request, name what we'd move for it, who'd notice, and how long. No item may be
added without one going away.
```

**Neighboring words:** *trade-off* (one thing for another), *capacity* (how much fits), *displacement* (what gets pushed out)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Kano model

<table>
<tr><th width="50%">✕ Bad: More and more extras, but the lock sticks</th><th width="50%">✓ Good: First the expected, then the delightful</th></tr>
<tr><td valign="top">

**New in the hotel app:** choose your pillow scent!

*(the door doesn't open with the phone)*

</td><td valign="top">

| | |
| --- | --- |
| **Expected** | the door opens, every time |
| **The more the better** | fast check-in |
| **Delight** | "Your room has sun from 4 p.m." |
| **Nobody cares** | pillow scent |

</td></tr>
</table>

**What it is:** A way to sort features into expected, the more the better, and delightful.

**When to use it:** Use it to find out whether something would be missed or would please.

**Typical value:**

- **Rule of thumb:** ask twice: "How is it if it's there?" and "How is it if it's missing?" What delights today is expected in a few years.

**Prompt phrase:**

```text
Sort our features by Kano: must-be, performance, delighter, and indifferent. Give a quote
for each, and name the must-bes that don't work yet.
```

**Neighboring words:** *must-be* (expected, nobody praises it), *delighter* (nobody expected it), *indifferent* (nobody cares)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Sunk cost

<table>
<tr><th width="50%">✕ Bad: "We've already put 8 months into it"</th><th width="50%">✓ Good: "Would we start it again today?"</th></tr>
<tr><td valign="top">

"We've put 8 months and €200,000 into it. We can't stop now."

</td><td valign="top">

"The 8 months are gone either way.

**Finish it:** 3 more months, about 200 users.<br>
**Stop:** these 3 months for the invoices, 9,000 users.

Would we start it today? No."

</td></tr>
</table>

**What it is:** Effort that's gone, no matter what you decide now.

**When to use it:** Say it aloud when a project is being defended with the past.

**Typical value:**

- **Rule of thumb:** the question: "If somebody gave it to us for free today, would we finish it?"

**Prompt phrase:**

```text
Compare stopping and continuing only by future costs and future benefits. Leave out
everything that has already been spent.
```

**Neighboring words:** *kill criterion* (when you stop), *escalation of commitment* (going on because you started), *pivot* (changing direction)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Kill criterion

<table>
<tr><th width="50%">✕ Bad: "We'll give it a little more time"</th><th width="50%">✓ Good: Written on the first day</th></tr>
<tr><td valign="top">

**June:** "It's just starting."<br>
**September:** "After the summer break."<br>
**December:** "Next year for sure."

</td><td valign="top">

**Written on 2 March:**

We stop if on 1 June fewer than **40 clinics** use it weekly.

Miriam decides. Data and contracts are wound up by 30 June.

*1 June: 11 clinics. Done.*

</td></tr>
</table>

**What it is:** A condition, set beforehand, under which you stop.

**When to use it:** Use it for every experiment and every new product.

**Typical value:**

- **Rule of thumb:** a number, a date, and a person who says it. Two or three are enough.

**Prompt phrase:**

```text
Write 3 kill criteria for this project, before we start: number, date, where it's measured,
and who ends it.
```

**Neighboring words:** *tripwire* (a mark that forces a decision), *sunk cost* (what's already gone), *exit plan* (how you stop properly)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Impact and effort

<table>
<tr><th width="50%">✕ Bad: Everything is "high impact, low effort"</th><th width="50%">✓ Good: Placed by comparing, not by wishing</th></tr>
<tr><td valign="top">

**High impact, low effort**

Chat · Export · New design · Search · AI · App · Shop

</td><td valign="top">

| | little work | much work |
| --- | --- | --- |
| **much benefit** | Save draft | New search |
| **little benefit** | Icon | Chat |

*Everything was compared with "Save draft".*

</td></tr>
</table>

**What it is:** A square with benefit on one side and work on the other.

**When to use it:** Use it for a first sorting in the group, with sticky notes.

**Typical value:**

- **Rule of thumb:** compare in pairs: "more or less than this one?" Exactly the same number must land in each half.

**Prompt phrase:**

```text
Place these 14 ideas by comparing them in pairs. Each half holds 7. Say which 2 you'd start
with and which ones you're least sure about.
```

**Neighboring words:** *quick win* (much benefit, little work), *relative estimation* (comparing instead of guessing), *forced ranking* (no equal places)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Stack rank

<table>
<tr><th width="50%">✕ Bad: Nine projects with priority 1</th><th width="50%">✓ Good: One first place, one second place</th></tr>
<tr><td valign="top">

**P1:** Search, login, invoices, app, export, mail, shop, prices, chat

</td><td valign="top">

1. Invoices
2. Login
3. Search
--- *this is as far as we get until June* ---
4. Export
5. App

</td></tr>
</table>

**What it is:** A list in which every position exists only once.

**When to use it:** Use it as soon as two things are "most important".

**Typical value:**

- **Rule of thumb:** draw a line where the capacity ends. Nothing below it will be promised.

**Prompt phrase:**

```text
Put these projects in one single order without equal places, draw the capacity line, and
write one sentence on why number 3 beats number 4.
```

**Neighboring words:** *priority inflation* (everything becomes 1), *cut line* (below it, nothing happens), *work in progress limit* (only so many at once)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Weighted pain

<table>
<tr><th width="50%">✕ Bad: Counts how many people asked for it</th><th width="50%">✓ Good: How often, how bad, and for whom</th></tr>
<tr><td valign="top">

**Wish list**

Dark mode: 212 votes<br>
Lost entries: 9 votes

</td><td valign="top">

| Problem | How often | How bad |
| --- | --- | --- |
| Entries get lost | 1 in 40 saves | an hour of work |
| Too bright | daily | annoying |

*Most of those who lost something never wrote to us again. They left.*

</td></tr>
</table>

**What it is:** Judging a problem by how often it happens, how much it hurts, and whether there's a way around it.

**When to use it:** Use it for support requests and wish lists.

**Typical value:**

- **Rule of thumb:** wishes come from the loud ones. Check how many of the quiet ones have the same problem.

**Prompt phrase:**

```text
Rate these complaints by frequency, severity, and workaround. Compare the people who
complain with all users.
```

**Neighboring words:** *severity* (how bad), *frequency* (how often), *workaround* (a detour that works)

<sub>[Example source](examples/prioritization.pairs)</sub>

## Reserve for upkeep

<table>
<tr><th width="50%">✕ Bad: "We'll clean up when there's time"</th><th width="50%">✓ Good: A fifth of every week, always</th></tr>
<tr><td valign="top">

**Plan:** 100% new features

**Reality:** half of the week is spent repairing

</td><td valign="top">

**Plan:** 70% new · 20% upkeep · 10% surprises

This month in upkeep: the import. It costs 11 hours per week today.

</td></tr>
</table>

**What it is:** A fixed share of the time for repairs, updates, and cleaning up.

**When to use it:** Use it in every team with a product that's older than a year.

**Typical value:**

- **Rule of thumb:** 15 to 25%. Raise it when new things take longer and longer.

**Prompt phrase:**

```text
Plan 20% for upkeep every cycle. List the 5 items that slow us down the most, with the hours
they cost per month.
```

**Neighboring words:** *technical debt* (shortcuts that cost later), *interest* (the extra time they take), *keeping the lights on* (the work that has to be done)

<sub>[Example source](examples/prioritization.pairs)</sub>
<!-- pairs:end -->
