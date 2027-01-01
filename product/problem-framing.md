<!-- status: done -->
# Problem framing

<!-- pairs:start -->
## Problem statement

<table>
<tr><th width="50%">✕ Bad: The solution dressed up as a problem</th><th width="50%">✓ Good: Who, when, what goes wrong, what it costs</th></tr>
<tr><td valign="top">

"The problem is that we don't have a dashboard."

</td><td valign="top">

Team leads in care homes find out **at 6 a.m.** that someone is sick. They then call **9 people on average**. In April, 14 of 60 shifts were understaffed.

*(shift logs of 3 homes, April)*

</td></tr>
</table>

**What it is:** A few sentences that describe a problem without mentioning a solution.

**When to use it:** Write it before the spec. If nobody can name the cost, it's perhaps no problem.

**Typical value:**

- **Rule of thumb:** 3 sentences, one number, one real example, no feature names.

**Prompt phrase:**

```text
Write a problem statement: who has it, in which situation, how often, what it costs them,
and how we know. No solution.
```

**Neighboring words:** *symptom* (what you see), *root cause* (what's behind it), *solution bias* (being in love with an idea)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## User need

<table>
<tr><th width="50%">✕ Bad: "As a user, I want a filter"</th><th width="50%">✓ Good: What they need to do, and why</th></tr>
<tr><td valign="top">

As a user, I want a filter with a dropdown, so that I can filter.

</td><td valign="top">

**I need to** see within seconds which apartments allow dogs, **so that** I don't fall in love with the wrong one again.

</td></tr>
</table>

**What it is:** What a person has to be able to do, in their own words and without naming the solution.

**When to use it:** Use it as the starting point for every feature.

**Typical value:**

- **Sourced:** the UK government writes needs as "I need to... so that..." ([GOV.UK, Learning about users and their needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)).
- **Rule of thumb:** test: could it also be fulfilled in a completely different way, such as by phone?

**Prompt phrase:**

```text
Rewrite these feature wishes as user needs: "I need to..., so that...". Remove every word
that names an interface element.
```

**Neighboring words:** *requirement* (what the system must do), *solution-neutral* (names no solution), *so that* (the most important part)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Root cause

<table>
<tr><th width="50%">✕ Bad: Treats the symptom</th><th width="50%">✓ Good: Asks why until something can be changed</th></tr>
<tr><td valign="top">

**Complaint:** "My parcel is late."

**Measure:** 5-euro voucher.

</td><td valign="top">

**Why late?** It was sent to the wrong hall.<br>
**Why?** The label said "Hall 2".<br>
**Why?** The system fills in the last hall used.<br>
**Why?** An empty field blocked the printer in 2019.

**→** Repair the printer, clear the field.

</td></tr>
</table>

**What it is:** The deepest cause that you can actually do something about.

**When to use it:** Use it for recurring complaints and failures.

**Typical value:**

- **Rule of thumb:** ask "why?" about 3 to 5 times, and back up each answer with a fact. There's often more than one cause.

**Prompt phrase:**

```text
Ask five whys for this complaint. Mark which answers are proven and which are guesses, and
show where the chain could branch.
```

**Neighboring words:** *five whys* (the method), *symptom* (what hurts), *contributing factor* (one of several causes)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Reframing question

<table>
<tr><th width="50%">✕ Bad: "How do we make the elevator faster?"</th><th width="50%">✓ Good: "How do we make waiting less annoying?"</th></tr>
<tr><td valign="top">

**Question:** How do we get a faster elevator?

**Idea:** new motor, €90,000

</td><td valign="top">

**Question:** How do we make 40 seconds feel short?

**Ideas:** a mirror, a view, today's menu of the canteen, a bench

</td></tr>
</table>

**What it is:** Asking a different question about the same situation, so other solutions become possible.

**When to use it:** Use it when all ideas look alike or are too expensive.

**Typical value:**

- **Rule of thumb:** write at least 5 versions: smaller, larger, for someone else, the opposite, and without technology.

**Prompt phrase:**

```text
Give me 8 reframings of this problem. For each one, name an idea that only becomes possible
through it.
```

**Neighboring words:** *frame* (how you look at the problem), *constraint* (a limit), *first principles* (what's really certain)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## How might we

<table>
<tr><th width="50%">✕ Bad: So wide that everything fits</th><th width="50%">✓ Good: Narrow enough to have ideas, open enough for several</th></tr>
<tr><td valign="top">

"How might we improve school?"

"How might we build an app with reminders?"

</td><td valign="top">

"How might we help parents who get home at 7 p.m. know **what matters tomorrow**, without another app?"

</td></tr>
</table>

**What it is:** A question that turns a problem into an invitation for ideas.

**When to use it:** Use it at the start of a workshop.

**Typical value:**

- **Rule of thumb:** it names a person and a tension, and it contains no solution.

**Prompt phrase:**

```text
Write 6 how-might-we questions for this problem. Mark which are too wide and which already
contain a solution, and repair them.
```

**Neighboring words:** *ideation* (collecting ideas), *divergent thinking* (going wide), *convergent thinking* (choosing)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Non-goal

<table>
<tr><th width="50%">✕ Bad: "Everything else comes later"</th><th width="50%">✓ Good: Three things we deliberately leave out</th></tr>
<tr><td valign="top">

**Non-goals**

- The app shouldn't crash
- We don't want it to be slow

</td><td valign="top">

**Non-goals for the first version**

- **Several currencies:** 97% pay in euros
- **Editing on the phone:** people only read there
- **Import from Excel:** we do that by hand for the first 20

</td></tr>
</table>

**What it is:** Something reasonable that you knowingly don't do.

**When to use it:** Put it into every plan, because most arguments arise here.

**Typical value:**

- **Sourced:** Google's design docs list goals and non-goals. A non-goal is something that could reasonably be a goal ([Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/)).
- **Rule of thumb:** 3 to 5, each with a reason.

**Prompt phrase:**

```text
Write 4 non-goals: things that somebody in the team expects, which we leave out, each with a
reason and when we'd look at it again.
```

**Neighboring words:** *out of scope* (not part of it), *scope creep* (it grows and grows), *anti-goal* (something that mustn't happen)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Success criterion

<table>
<tr><th width="50%">✕ Bad: "Customers are happier"</th><th width="50%">✓ Good: A number, a date, and a place to read it</th></tr>
<tr><td valign="top">

"The new search should be better and be used more."

</td><td valign="top">

Searches without a click: from **38%** to **under 25%**, 6 weeks after launch, in the search report.

**If it's over 32%:** we turn it off and watch 5 people search.

</td></tr>
</table>

**What it is:** A sentence, written beforehand, that says how you'll know it worked.

**When to use it:** Write it before you build. Afterward everybody finds something that worked.

**Typical value:**

- **Rule of thumb:** from what to what, until when, measured where, and what you'll do if it fails.

**Prompt phrase:**

```text
Write one success criterion: today's value, target, date, source, and what we do if we miss
it by half.
```

**Neighboring words:** *baseline* (today's value), *target* (where you want to go), *kill criterion* (when you stop)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Assumption and fact

<table>
<tr><th width="50%">✕ Bad: Guesses written like facts</th><th width="50%">✓ Good: Each sentence says how we know it</th></tr>
<tr><td valign="top">

Customers want to pay monthly, and our competitors are losing customers because of their yearly plans.

</td><td valign="top">

**Know:** 31 of 50 canceled trials mention the yearly price.<br>
**Believe:** monthly payment would solve it. (3 interviews)<br>
**Don't know:** how many would leave after one month.

</td></tr>
</table>

**What it is:** Separating what you know from what you believe.

**When to use it:** Use it in every document that justifies a decision.

**Typical value:**

- **Rule of thumb:** three labels: **know** (measured), **believe** (signs), and **don't know**.

**Prompt phrase:**

```text
Mark every claim in this document as known, believed, or unknown. Add the source to known
ones, and the cheapest test to the others.
```

**Neighboring words:** *evidence* (proof), *confidence level* (how sure you are), *hypothesis* (a guess you can test)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Cost of delay

<table>
<tr><th width="50%">✕ Bad: "As soon as possible"</th><th width="50%">✓ Good: What each week of waiting costs</th></tr>
<tr><td valign="top">

| Project | Priority |
| --- | --- |
| New invoice | high |
| Login | high |
| Tax rule | high |

</td><td valign="top">

| Project | Each week costs |
| --- | --- |
| New invoice | €2,100 in support |
| Login | about €300 |
| Tax rule | €0 until 1 Jan, then fines |

</td></tr>
</table>

**What it is:** How much value is lost for each week something comes later.

**When to use it:** Use it to decide between projects and to check deadlines.

**Typical value:**

- **Rule of thumb:** a rough estimate is enough. Distinguish: steady loss, a fixed date, and "doesn't matter for now".

**Prompt phrase:**

```text
Estimate the cost of delay per week for these 5 projects, with the calculation, and say
which have a real fixed date.
```

**Neighboring words:** *opportunity cost* (what you don't do instead), *fixed date* (a date with a cliff), *urgency* (how fast it gets expensive)

<sub>[Example source](examples/problem-framing.pairs)</sub>

## Appetite

<table>
<tr><th width="50%">✕ Bad: "How long will it take?"</th><th width="50%">✓ Good: "How much is it worth to us?"</th></tr>
<tr><td valign="top">

"We want a calendar."

"That'll be 5 months."

"Okay..."

</td><td valign="top">

"A calendar is worth **six weeks** to us, not more."

"Then no dragging and no colors. Two months at a glance with dots on the busy days."

</td></tr>
</table>

**What it is:** The time you're willing to spend, set before the solution is designed.

**When to use it:** Use it for features that could grow without an end.

**Typical value:**

- **Sourced:** in Shape Up, the time is fixed and the scope varies ([Shape Up, Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03)).
- **Rule of thumb:** two sizes are enough: 1 to 2 weeks or 6 weeks.

**Prompt phrase:**

```text
We have an appetite of 2 weeks. Show me the best version of this idea that fits, and what
you left out.
```

**Neighboring words:** *estimate* (how long something takes), *fixed time, variable scope* (the principle), *timebox* (a fixed amount of time)

<sub>[Example source](examples/problem-framing.pairs)</sub>
<!-- pairs:end -->
