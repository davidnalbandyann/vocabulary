<!-- status: done -->
# Discovery

<!-- pairs:start -->
## Job to be done

<table>
<tr><th width="50%">✕ Bad: "Our users are 25 to 34 and like coffee"</th><th width="50%">✓ Good: What they're trying to get done</th></tr>
<tr><td valign="top">

Our customer is **Lisa, 31**, lives in the city, likes yoga, and wants an app for lunch.

</td><td valign="top">

**When** I have 20 minutes between two meetings, **I want to** eat something warm without deciding much, **so I can** make it to three o'clock.

*Hired today: the same cheese sandwich as yesterday.*

</td></tr>
</table>

**What it is:** The progress a person wants to make in a certain situation, and for which they "hire" a product.

**When to use it:** Use it before you think about features, and to find the real competitors.

**Typical value:**

- **Sourced:** when people buy a product, they "hire" it to do a job, and "fire" it if it does the job badly ([HBR, Know Your Customers' "Jobs to Be Done"](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done)).
- **Rule of thumb:** form: "When..., I want to..., so I can...". It must not mention your product.

**Prompt phrase:**

```text
Write 5 jobs to be done from these interviews in the form "When..., I want to..., so I
can...". Add what people hire for it today.
```

**Neighboring words:** *workaround* (what they do today), *non-consumption* (they do nothing), *persona* (an invented example user)

<sub>[Example source](examples/discovery.pairs)</sub>

## Past-behavior question

<table>
<tr><th width="50%">✕ Bad: "Would you use an app for that?"</th><th width="50%">✓ Good: "Tell me about the last time"</th></tr>
<tr><td valign="top">

"Would you pay for an app that reminds you to water the plants?"

"Yes, sure, sounds great!"

</td><td valign="top">

"Tell me about the last plant that died."

"The fern. I was away for two weeks. My neighbor forgot."

"What have you tried since then?"

"Nothing. I buy cacti now."

</td></tr>
</table>

**What it is:** Asking about what people really did instead of what they might do.

**When to use it:** Use it in every customer interview.

**Typical value:**

- **Rule of thumb:** at least 80% of the time the other person talks. No question with "would you".

**Prompt phrase:**

```text
Rewrite my interview guide: only questions about the last real case, no hypothetical ones,
and a follow-up about cost and effort for each.
```

**Neighboring words:** *leading question* (pushes toward an answer), *compliment* (sounds good, proves nothing), *follow-up* (asking deeper)

<sub>[Example source](examples/discovery.pairs)</sub>

## Opportunity solution tree

<table>
<tr><th width="50%">✕ Bad: A list of features without a reason</th><th width="50%">✓ Good: Goal, needs, ideas, tests: each has a parent</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  A[Dark mode]
  B[Chat]
  C[Points and badges]
  D[AI something]
```

</td><td valign="top">

```mermaid
flowchart TD
  O[Goal: more people return in week 2] --> N1[I forget where I stopped]
  O --> N2[I don't know if it's working]
  N1 --> S1[Show the last place]
  N1 --> S2[Sunday email]
  N1 --> S3[Widget]
  S1 --> T[Test: 5 people, paper sketch]
```

</td></tr>
</table>

**What it is:** A tree that connects a goal with customer needs, possible solutions, and experiments.

**When to use it:** Use it when you have many ideas and can't say why this one.

**Typical value:**

- **Sourced:** it comes from Teresa Torres and helps teams chart a path to a desired outcome ([Product Talk](https://www.producttalk.org/opportunity-solution-tree/)).
- **Rule of thumb:** at least 3 ideas for the chosen need before you build anything.

**Prompt phrase:**

```text
Build an opportunity solution tree: one outcome, 4 needs from the interviews with quotes, 3
ideas for the most important need, and one test each.
```

**Neighboring words:** *outcome* (the change you want), *opportunity* (a need or pain), *assumption test* (a small check)

<sub>[Example source](examples/discovery.pairs)</sub>

## Riskiest assumption

<table>
<tr><th width="50%">✕ Bad: Builds for 4 months, then asks</th><th width="50%">✓ Good: First tests what would kill the idea</th></tr>
<tr><td valign="top">

**Plan**

1. Build the app (4 months)
2. Find bakeries that take part

</td><td valign="top">

**What must be true:** bakeries will let strangers pick up bread at 6 a.m.

**What we know:** nothing.

**Test by Friday:** ask 10 bakeries for a signed yes, for one week, without an app.

</td></tr>
</table>

**What it is:** The thing that must be true for the idea to work and about which you know the least.

**When to use it:** Look for it before every larger project.

**Typical value:**

- **Sourced:** Marty Cagan names four kinds of risk: value, usability, feasibility, and business viability ([SVPG, The Four Big Risks](https://www.svpg.com/four-big-risks/)).
- **Rule of thumb:** the test should take at most a tenth of the time of the project.

**Prompt phrase:**

```text
List 10 assumptions behind this idea across the four risks. Rank them by impact and by how
little we know. Suggest a test under one week for the top one.
```

**Neighboring words:** *value risk* (does anyone want it), *viability risk* (does it fit the business), *evidence* (what you really know)

<sub>[Example source](examples/discovery.pairs)</sub>

## Saturation

<table>
<tr><th width="50%">✕ Bad: "We need 50 interviews"</th><th width="50%">✓ Good: Stops when nothing new comes up</th></tr>
<tr><td valign="top">

Interview 1 to 50, then a report.

*(interviews 9 to 50 say the same)*

</td><td valign="top">

| Interview | New topics |
| --- | --- |
| 1 | 7 |
| 2 | 4 |
| 3 | 3 |
| 4 | 1 |
| 5, 6 | 0 |

→ Stop. Next group: night shift workers.

</td></tr>
</table>

**What it is:** The point at which more interviews hardly bring anything new.

**When to use it:** Use it to decide how many interviews are enough.

**Typical value:**

- **Rule of thumb:** often after 5 to 8 talks per similar group. Two in a row without a new topic is a good sign.
- **Sourced:** for usability tests, Nielsen Norman Group says 5 people find about 85% of the problems ([NN/g, Why You Only Need to Test with 5 Users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)).

**Prompt phrase:**

```text
After each interview, list which topics are new. Tell me when two in a row bring none, and
which group is still missing.
```

**Neighboring words:** *segment* (a group of similar people), *qualitative* (why and how), *quantitative* (how many)

<sub>[Example source](examples/discovery.pairs)</sub>

## Fake door test

<table>
<tr><th width="50%">✕ Bad: Builds the function and hopes for demand</th><th width="50%">✓ Good: Shows the button and counts the clicks</th></tr>
<tr><td valign="top">

Three months of work on "Export to calendar".

Used by 11 people.

</td><td valign="top">

Button **"Export to calendar"**, shown to 5% for a week.

After the click: *"We're thinking about building this. Should we email you when it's ready?"*

**We build it if:** over 4% click and a third leave an email.

</td></tr>
</table>

**What it is:** Offering something that doesn't exist yet, to measure how many people want it.

**When to use it:** Use it for features with an unclear demand. Never for anything people urgently need, and never take money.

**Typical value:**

- **Rule of thumb:** tell people the truth right after the click, and set the bar before you start.

**Prompt phrase:**

```text
Plan a fake door test: where the button stands, the honest message after the click, how long
it runs, and the click rate at which we build it.
```

**Neighboring words:** *smoke test* (the same for a whole product), *demand signal* (a sign of interest), *painted door* (another name)

<sub>[Example source](examples/discovery.pairs)</sub>

## Concierge test

<table>
<tr><th width="50%">✕ Bad: Builds the algorithm first</th><th width="50%">✓ Good: Does it by hand for ten people</th></tr>
<tr><td valign="top">

6 months: an AI that suggests menus for the week.

</td><td valign="top">

3 weeks: Nora writes 8 families a menu each Sunday evening and sends it by text.

**Learned:** nobody wants new recipes. They want to know what to do with the *rest of the rice*.

</td></tr>
</table>

**What it is:** Delivering a service by hand first, in order to learn what people really need.

**When to use it:** Use it for recommendations, planning, matching, and AI ideas.

**Typical value:**

- **Rule of thumb:** 5 to 10 people, 2 to 4 weeks, and the same price you'd like to charge later.

**Prompt phrase:**

```text
Design a concierge test for 8 customers over 3 weeks: what we do by hand, what we write down
each time, and what we need to see to automate it.
```

**Neighboring words:** *Wizard of Oz* (people think it's a machine), *manual first* (the idea behind it), *do things that don't scale* (a well-known phrase for it)

<sub>[Example source](examples/discovery.pairs)</sub>

## Switch interview

<table>
<tr><th width="50%">✕ Bad: "What do you like about us?"</th><th width="50%">✓ Good: "What happened on the day you signed up?"</th></tr>
<tr><td valign="top">

"How satisfied are you from 1 to 10?"

"8."

</td><td valign="top">

**First thought:** March, when two invoices got lost

**Push:** "My wife found one in the car."

**Worry:** "What if the tax office doesn't accept it?"

**What tipped it:** the accountant said "I use that too."

</td></tr>
</table>

**What it is:** An interview about the moment someone left an old solution for a new one.

**When to use it:** Use it with people who bought or canceled in the last 3 months.

**Typical value:**

- **Rule of thumb:** four forces: what pushes them away, what pulls them, what worries them, and the habit that holds them.

**Prompt phrase:**

```text
Write a switch interview guide: timeline from the first thought to the purchase, and sort
the answers into push, pull, anxiety, and habit.
```

**Neighboring words:** *push* (trouble with the old), *pull* (charm of the new), *anxiety* (fear of the new), *habit* (the comfort of the old)

<sub>[Example source](examples/discovery.pairs)</sub>

## Negative evidence

<table>
<tr><th width="50%">✕ Bad: Collects everything that fits</th><th width="50%">✓ Good: Looks for what would prove it wrong</th></tr>
<tr><td valign="top">

**Result:** people love it!

"Super idea!", "I need this!"

</td><td valign="top">

**For:** 4 of 9 have built their own spreadsheet.

**Against:** 5 of 9 don't see a problem. All five work alone. Two of them called it "one more thing to take care of."

**→** Only for teams of 3 or more.

</td></tr>
</table>

**What it is:** Actively looking for facts that speak against your own idea.

**When to use it:** Use it before every decision that's expensive to undo.

**Typical value:**

- **Rule of thumb:** in each summary, at least one paragraph "What speaks against it".

**Prompt phrase:**

```text
Go through the interviews again and only look for statements that contradict our idea. Quote
them word for word.
```

**Neighboring words:** *confirmation bias* (seeing only what fits), *cherry-picking* (choosing convenient quotes), *falsifiable* (can be proven wrong)

<sub>[Example source](examples/discovery.pairs)</sub>

## Insight

<table>
<tr><th width="50%">✕ Bad: A number that everybody can read</th><th width="50%">✓ Good: Explains why, and what follows from it</th></tr>
<tr><td valign="top">

"62% don't finish the registration."

</td><td valign="top">

**Seen:** people stop at the field "Company size".

**Why:** freelancers think the product isn't for them.

**So:** remove the field, or offer "Just me" as the first answer.

*"I'm not a company. I'm just Paul."*

</td></tr>
</table>

**What it is:** A finding that explains a behavior and changes what you do next.

**When to use it:** Use it for the summary of research. A maximum of 3 to 5 per study.

**Typical value:**

- **Rule of thumb:** form: what we saw + why it's like that + what it means for us.

**Prompt phrase:**

```text
Turn these observations into at most 4 insights: observation, the reason behind it, the
consequence, and a quote as proof.
```

**Neighboring words:** *observation* (what you saw), *finding* (several observations together), *recommendation* (what to do)

<sub>[Example source](examples/discovery.pairs)</sub>
<!-- pairs:end -->
