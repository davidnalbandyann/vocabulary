<!-- status: done -->
# Metrics and experiments

<!-- pairs:start -->
## Hypothesis

<table>
<tr><th width="50%">✕ Bad: "Let's see what happens"</th><th width="50%">✓ Good: Because, we believe, and we'll see it in</th></tr>
<tr><td valign="top">

"We'll test a green button. Maybe it works better."

</td><td valign="top">

**Because** 6 of 8 people looked for the shipping costs,

**we believe** that "€4.90 shipping" next to the price **leads to** more completed orders from new customers.

**We'll see it in:** orders per visitor, at least +3%

</td></tr>
</table>

**What it is:** A statement that can be proven wrong by a test.

**When to use it:** Write it before every experiment.

**Typical value:**

- **Rule of thumb:** form: "Because [observation], we believe that [change] leads to [effect] for [group]. We'll see it in [number]."

**Prompt phrase:**

```text
Write a hypothesis with the observation, the change, the group, the number, and the smallest
effect that's worth it for us.
```

**Neighboring words:** *falsifiable* (can be proven wrong), *mechanism* (why it should work), *minimum detectable effect* (the smallest effect you can see)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Guardrail metric

<table>
<tr><th width="50%">✕ Bad: More clicks, and nobody checks the price for it</th><th width="50%">✓ Good: Up with this, but not at the cost of that</th></tr>
<tr><td valign="top">

**Result:** 22% more newsletter signups!

*(and three times as many spam complaints)*

</td><td valign="top">

| | before | test | limit |
| --- | --- | --- | --- |
| Signups | 4.0% | **4.9%** | |
| Spam complaints | 0.1% | **0.3%** | 0.15% |
| Unsubscribed in week 1 | 6% | **19%** | 8% |

**→ Stopped.**

</td></tr>
</table>

**What it is:** A number that mustn't get worse while you improve another one.

**When to use it:** Use 2 to 4 in every experiment.

**Typical value:**

- **Rule of thumb:** usually speed, errors, complaints, returns, and cancellations.

**Prompt phrase:**

```text
Name 3 guardrails for this experiment, each with today's value and the limit at which we
stop, even if the main number rises.
```

**Neighboring words:** *primary metric* (decides), *trade-off* (one thing for another), *counter-metric* (another word for it)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Peeking

<table>
<tr><th width="50%">✕ Bad: Checks daily and stops at the first win</th><th width="50%">✓ Good: The size was set beforehand</th></tr>
<tr><td valign="top">

Day 1: −2%<br>
Day 2: +1%<br>
Day 3: **+9%, significant!** Stop, we won!

</td><td valign="top">

**Set beforehand:** 39,500 people per version, about 3 weeks

Day 3: *(only errors and complaints checked)*

**Day 21:** +1.2%, not clear. We keep the old version.

</td></tr>
</table>

**What it is:** Looking at a running test again and again and stopping as soon as it looks good.

**When to use it:** Avoid it in every normal A/B test. If you have to look daily, use a method made for it.

**Typical value:**

- **Sourced:** usual significance calculations assume that the sample size was fixed in advance, and the more you peek, the more they're off ([Evan Miller, How Not to Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)).
- **Rule of thumb:** run whole weeks, at least 2.

**Prompt phrase:**

```text
Calculate the sample size for a 4% baseline, +10% relative effect, 80% power, and 5%
significance. Tell me the end date, and don't evaluate before it, except for guardrails.
```

**Neighboring words:** *false positive* (looks like an effect, but is chance), *sequential test* (allows looking), *sample size* (how many people you need)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Cohort

<table>
<tr><th width="50%">✕ Bad: "We have 10,000 active users"</th><th width="50%">✓ Good: Each month's newcomers, followed separately</th></tr>
<tr><td valign="top">

Active: 8,000 → 9,000 → **10,000**

"It's going great!"

</td><td valign="top">

| Started | Month 1 | Month 2 | Month 3 |
| --- | --- | --- | --- |
| January | 52% | 31% | 18% |
| February | 49% | 27% | 15% |
| March | 44% | 22% | |

*More people come, but fewer and fewer stay.*

</td></tr>
</table>

**What it is:** A group of people who started at the same time, observed over time.

**When to use it:** Use it to see whether the product really gets better or whether new people only hide the losses.

**Typical value:**

- **Rule of thumb:** read downward: do later groups stay longer?

**Prompt phrase:**

```text
Build a cohort table by signup month with the share still active after 1, 2, 3, and 6
months. Tell me whether later cohorts are better, and from when on.
```

**Neighboring words:** *retention* (who stays), *churn* (who leaves), *survivorship bias* (seeing only those who stayed)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Leading indicator

<table>
<tr><th width="50%">✕ Bad: Looks at the cancellations at the end of the year</th><th width="50%">✓ Good: Sees in week 1 who'll leave</th></tr>
<tr><td valign="top">

**December:** 30% have canceled. Oh.

</td><td valign="top">

**Day 7:** whoever has entered 3 tools in the first week stays in 81% of cases.

Whoever has entered none, in 12%.

**→** This week: 140 people without a tool. We'll call.

</td></tr>
</table>

**What it is:** An early number that announces a later result.

**When to use it:** Use it when the real goal only shows after months.

**Typical value:**

- **Rule of thumb:** check it with old data: did it really predict the result?

**Prompt phrase:**

```text
Find 5 early behaviors in the first 7 days that predict staying after 6 months. Show how
strong each one is, and warn me that this isn't proof of a cause.
```

**Neighboring words:** *lagging indicator* (shows it late), *correlation* (happens together), *causation* (one leads to the other)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Ratio and denominator

<table>
<tr><th width="50%">✕ Bad: "Complaints have doubled!"</th><th width="50%">✓ Good: Doubled, with three times as many orders</th></tr>
<tr><td valign="top">

**Complaints: +100%!**

</td><td valign="top">

| | April | May |
| --- | --- | --- |
| Complaints | 40 | 80 |
| Orders | 10,000 | 30,000 |
| **per 1,000** | **4.0** | **2.7** |

</td></tr>
</table>

**What it is:** The number you divide by. It decides what a rate means.

**When to use it:** Ask about it at every percentage.

**Typical value:**

- **Rule of thumb:** always give both: the rate and the absolute numbers.

**Prompt phrase:**

```text
For each percentage in this report, name the numerator, the denominator, and who's been left
out. Mark rates with fewer than 100 cases.
```

**Neighboring words:** *base rate* (the normal frequency), *sample* (the people you measured), *absolute number* (the count itself)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## HEART

<table>
<tr><th width="50%">✕ Bad: One number for everything</th><th width="50%">✓ Good: A question, a signal, and a number for each side</th></tr>
<tr><td valign="top">

**Metric for the new search:** page views

</td><td valign="top">

| | Goal | Number |
| --- | --- | --- |
| Task success | people find the part | searches with a click in 30 s |
| Happiness | they trust the results | "Was it there?" yes or no |
| Retention | they search again | share in week 4 |

</td></tr>
</table>

**What it is:** Five sides of user experience: happiness, engagement, adoption, retention, and task success.

**When to use it:** Use it to choose numbers for a feature. Take only the 2 or 3 sides that matter.

**Typical value:**

- **Sourced:** it comes from Google, together with the process of moving from goals to signals to metrics ([Measuring the User Experience on a Large Scale](https://research.google/pubs/pub36299/)).
- **Rule of thumb:** start from the goal and never from the data you happen to have.

**Prompt phrase:**

```text
Choose 3 HEART categories for this feature. For each: the goal, the signal we'd see, and the
exact metric with its denominator.
```

**Neighboring words:** *signal* (the behavior that shows it), *task success* (did it work?), *engagement* (how much it's used)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Practical significance

<table>
<tr><th width="50%">✕ Bad: "Statistically significant!"</th><th width="50%">✓ Good: Significant, but not worth it</th></tr>
<tr><td valign="top">

**p = 0.03. Significant! Launch!**

</td><td valign="top">

**+0.2%** more orders (range: +0.02 to +0.38%)

That's about **€300 per month**.

Looking after the second version costs about 2 days per month.

**→** We don't launch it.

</td></tr>
</table>

**What it is:** Whether an effect is large enough to matter in real life.

**When to use it:** Ask after every test: "Would we build this for that?"

**Typical value:**

- **Rule of thumb:** set the smallest useful effect beforehand, and show the range instead of only the average.

**Prompt phrase:**

```text
Report the effect with a 95% interval in absolute numbers per month, compare it with the
cost of keeping it, and give a recommendation.
```

**Neighboring words:** *confidence interval* (the range that fits the data), *effect size* (how big), *p-value* (how surprising it'd be by chance alone)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Novelty effect

<table>
<tr><th width="50%">✕ Bad: Week 1: +30%. Celebration!</th><th width="50%">✓ Good: Week 6: +4%. That's the real value</th></tr>
<tr><td valign="top">

**Result after 7 days**

Daily badges: **+30% visits!**

</td><td valign="top">

| Week | Effect |
| --- | --- |
| 1 | +30% |
| 2 | +17% |
| 4 | +6% |
| 6 | **+4%** |

New users from the start: **+4%**

</td></tr>
</table>

**What it is:** A change that works only because it's new.

**When to use it:** Expect it with everything eye-catching: badges, banners, new places.

**Typical value:**

- **Rule of thumb:** look at the effect per week, and check new users separately, because nothing is new for them.

**Prompt phrase:**

```text
Plot the effect by days since first exposure, compare new and existing users, and estimate
the long-term value.
```

**Neighboring words:** *primacy effect* (old users first dislike the change), *holdout group* (a few people never get it), *decay* (getting weaker)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>

## Simpson's paradox

<table>
<tr><th width="50%">✕ Bad: The new version loses</th><th width="50%">✓ Good: It wins on the phone and on the computer</th></tr>
<tr><td valign="top">

| | Bought |
| --- | --- |
| Old | **4.4%** |
| New | 3.1% |

</td><td valign="top">

| | Old | New |
| --- | --- | --- |
| Phone | 2% of 2,000 | **2.5%** of 9,000 |
| Computer | 5% of 8,000 | **8.5%** of 1,000 |

*The new version got mostly phones. The split was broken.*

</td></tr>
</table>

**What it is:** A result that turns around as soon as you look at the groups separately.

**When to use it:** Check it whenever the groups are mixed differently in the two versions.

**Typical value:**

- **Rule of thumb:** always look at least at device, new or returning, and country.

**Prompt phrase:**

```text
Split this result by device, user type, and country. Check whether the mix differs between
the versions, and explain contradictions.
```

**Neighboring words:** *segment* (a part of the users), *confounder* (a hidden third cause), *sample ratio mismatch* (the split isn't as planned)

<sub>[Example source](examples/metrics-and-experiments.pairs)</sub>
<!-- pairs:end -->
