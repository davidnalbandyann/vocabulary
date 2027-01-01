<!-- status: done -->
# Pricing

<!-- pairs:start -->
## Value metric

<table>
<tr><th width="50%">✕ Bad: Price per user: teams share one login</th><th width="50%">✓ Good: Price per thing that brings the benefit</th></tr>
<tr><td valign="top">

**€15 per user and month**

*(a restaurant with 30 waiters: €450. They share one password.)*

</td><td valign="top">

**€49 per restaurant and month**, up to 1,000 reservations

Then €0.05 each

*(the whole team may use it)*

</td></tr>
</table>

**What it is:** The unit you charge for, such as per user, per order, or per gigabyte.

**When to use it:** Decide it before the amount.

**Typical value:**

- **Rule of thumb:** it grows when the customer benefits more, is easy to understand, and can be predicted.

**Prompt phrase:**

```text
Suggest 5 value metrics. Rate each: does it grow with the benefit, is it predictable, can it
be cheated, and what does a small and a large customer pay?
```

**Neighboring words:** *seat-based* (per user), *usage-based* (by use), *predictability* (no surprises on the bill)

<sub>[Example source](examples/pricing.pairs)</sub>

## Willingness to pay

<table>
<tr><th width="50%">✕ Bad: "Would you pay €20?"</th><th width="50%">✓ Good: Four questions about limits</th></tr>
<tr><td valign="top">

"Would you pay €20 a month for it?"

"Sure!"

</td><td valign="top">

"At what price would it be..."

- ...**too expensive** to think about? *€45*
- ...**expensive**, but worth a thought? *€30*
- ...**a good deal**? *€18*
- ...**so cheap** that you'd doubt it? *€7*

"What does the problem cost you today?" *"One Sunday a month."*

</td></tr>
</table>

**What it is:** The highest price somebody would really pay.

**When to use it:** Ask about it before you build, not after.

**Typical value:**

- **Rule of thumb:** the four questions of the Van Westendorp method: too expensive, expensive but okay, a good deal, and so cheap that you doubt it.

**Prompt phrase:**

```text
Write a willingness-to-pay survey with the four price questions, for two segments, plus one
question on what they pay for the problem today.
```

**Neighboring words:** *Van Westendorp* (the four questions), *price anchor* (the number you compare with), *stated preference* (what people say, not what they do)

<sub>[Example source](examples/pricing.pairs)</sub>

## Anchoring

<table>
<tr><th width="50%">✕ Bad: €900 stands there all alone</th><th width="50%">✓ Good: First what it costs without it</th></tr>
<tr><td valign="top">

**Roof inspection by drone: €900**

</td><td valign="top">

Scaffolding for an inspection: **€6,200** and 4 days

By drone: **€900** and one morning

</td></tr>
</table>

**What it is:** The first number people see becomes the measure for all the others.

**When to use it:** Use it in offers and on price pages, and only with true numbers.

**Typical value:**

- **Rule of thumb:** a good anchor is the cost of the problem or of the alternative, not an invented old price.

**Prompt phrase:**

```text
Put our price next to an honest anchor: what the problem costs per year, calculated from the
customer's own numbers. No crossed-out fantasy price.
```

**Neighboring words:** *reference price* (what you compare with), *framing* (how it's presented), *strike-through price* (only if it was real)

<sub>[Example source](examples/pricing.pairs)</sub>

## Good, better, best

<table>
<tr><th width="50%">✕ Bad: 24 check marks, and nobody sees the difference</th><th width="50%">✓ Good: Three sizes for three kinds of people</th></tr>
<tr><td valign="top">

| Basic | Plus | Pro |
| --- | --- | --- |
| 5 GB | 10 GB | 15 GB |
| Email | Email+ | Email++ |
| 3 colors | 6 colors | 9 colors |

</td><td valign="top">

| **Alone** | **Studio** | **School** |
| --- | --- | --- |
| I teach myself | we're several teachers | we have an office |
| €12 | €39 | €149 |
| 1 calendar | shared rooms | invoices to parents |

</td></tr>
</table>

**What it is:** Two to four packages made for different customers.

**When to use it:** Use it when your customers differ a lot in size or needs.

**Typical value:**

- **Rule of thumb:** 3 packages, each with one sentence for whom it is. The step to the next one is a natural moment.

**Prompt phrase:**

```text
Design 3 packages, each for one real customer. Name the one limit that makes people move up,
and what we leave out of the smallest one.
```

**Neighboring words:** *feature gating* (only in the larger package), *decoy* (a package that makes another look good), *upgrade trigger* (the reason to move up)

<sub>[Example source](examples/pricing.pairs)</sub>

## Price fence

<table>
<tr><th width="50%">✕ Bad: A discount for whoever asks loudest</th><th width="50%">✓ Good: A lower price with a condition everyone can see</th></tr>
<tr><td valign="top">

"For you, €70 instead of €100. But don't tell anyone."

</td><td valign="top">

**€100**

**€70** if you come Monday to Thursday before 4 p.m.

**€60** with a student card

</td></tr>
</table>

**What it is:** A rule that decides who gets a lower price.

**When to use it:** Use it for students, yearly payment, and off-peak hours.

**Typical value:**

- **Rule of thumb:** understandable, checkable, and fair: you could write it on the wall.

**Prompt phrase:**

```text
Define 3 price fences with the reason, how we check them, and how someone might cheat. No
secret discounts.
```

**Neighboring words:** *price discrimination* (different prices for different groups), *yearly discount* (often about 2 months free), *leakage* (people who get it wrongly)

<sub>[Example source](examples/pricing.pairs)</sub>

## Unit economics

<table>
<tr><th width="50%">✕ Bad: Loses money on each box, makes up for it in volume</th><th width="50%">✓ Good: Each customer pays back after 5 months</th></tr>
<tr><td valign="top">

Box: €25<br>
Vegetables, packing, delivery: €28

"We need more customers."

</td><td valign="top">

Box: **€29**, costs €21 → **€8** left

4 boxes per month → **€32**

Winning a customer costs **€160** → paid back after **5 months**

*Half of them stay longer than 14 months.*

</td></tr>
</table>

**What it is:** What one customer brings in and costs.

**When to use it:** Calculate it before you spend money on growth.

**Typical value:**

- **Rule of thumb:** common marks: a customer brings in at least 3 times what winning them costs, and pays it back within 12 months.

**Prompt phrase:**

```text
Calculate the unit economics: price, all variable costs, margin, CAC, payback in months, and
lifetime value with our real churn. Show which assumption matters most.
```

**Neighboring words:** *contribution margin* (what's left per sale), *LTV* (what a customer brings over time), *payback* (until it's earned back)

<sub>[Example source](examples/pricing.pairs)</sub>

## Freemium limit

<table>
<tr><th width="50%">✕ Bad: Free is either useless or enough forever</th><th width="50%">✓ Good: Free forever for one, paid when it's serious</th></tr>
<tr><td valign="top">

**Free:** 3 notes

*(nobody can find out whether it's good)*

</td><td valign="top">

**Free:** as many notes as you like, for yourself

**€4:** as soon as you write with others

*The moment: "Invite Grandma to the recipe book."*

</td></tr>
</table>

**What it is:** The line between the free and the paid part of a product.

**When to use it:** Use it if free users cost little and bring others along.

**Typical value:**

- **Rule of thumb:** often only 2 to 5% pay. The limit should arrive when the benefit is clear.

**Prompt phrase:**

```text
Suggest 4 free limits. For each: who never pays, when people reach it, how that feels, and
what a free user costs us per month.
```

**Neighboring words:** *free trial* (everything, but for a limited time), *reverse trial* (first everything, then the free version), *conversion* (from free to paid)

<sub>[Example source](examples/pricing.pairs)</sub>

## Price increase

<table>
<tr><th width="50%">✕ Bad: Hidden in "updated terms"</th><th width="50%">✓ Good: How much, from when, why, and what you can do</th></tr>
<tr><td valign="top">

**We're updating our terms**

To offer you an even better experience, we're adapting our price structure. More in paragraph 14.

</td><td valign="top">

**From 1 September: €14 instead of €11**

The last change was in 2021. Since then, text messages cost us twice as much.

- Pay yearly by 31 August: still €11
- Without texts: €9
- [Cancel], and take your data with you

</td></tr>
</table>

**What it is:** Raising a price for existing customers, openly and with time to react.

**When to use it:** Write it at least 30 to 60 days ahead. Check contracts and local law first.

**Typical value:**

- **Rule of thumb:** the new price stands in the first sentence. Keep old customers cheaper for some time if you can.

**Prompt phrase:**

```text
Write the price increase email: old and new price in the first sentence, date, honest
reason, 3 options, and a link to cancel. Under 120 words.
```

**Neighboring words:** *grandfathering* (old customers keep the old price), *notice period* (the time before), *churn risk* (who might leave)

<sub>[Example source](examples/pricing.pairs)</sub>

## Discount discipline

<table>
<tr><th width="50%">✕ Bad: "20% and you sign today?"</th><th width="50%">✓ Good: Less money, less scope</th></tr>
<tr><td valign="top">

"Too expensive."

"Okay, 20% less."

"And 30%?"

</td><td valign="top">

"Too expensive."

"Compared with what?"

"We only have €8,000."

"Then we'll start with two locations instead of three. Or you pay the year in advance."

</td></tr>
</table>

**What it is:** Giving a lower price only in exchange for something.

**When to use it:** Use it in every negotiation.

**Typical value:**

- **Rule of thumb:** something in return: a longer contract, paying in advance, a smaller scope, or a public reference.

**Prompt phrase:**

```text
Write 4 answers to "That's too expensive". None lowers the price without something in
return, and one asks what it's being compared with.
```

**Neighboring words:** *concession* (giving in), *give-get* (giving only for something), *list price* (the official price)

<sub>[Example source](examples/pricing.pairs)</sub>

## Bill shock

<table>
<tr><th width="50%">✕ Bad: €2,340. A complete surprise</th><th width="50%">✓ Good: A warning at 50, 80, and 100%</th></tr>
<tr><td valign="top">

**Your bill: €2,340**

*(last month: €90)*

</td><td valign="top">

**You've used 80% of your €100 limit**

At this speed, you'll reach it on **19 May**.

**Reason:** the job "thumbnails" has been running every minute since Tuesday.

[Stop job] [Raise limit]

</td></tr>
</table>

**What it is:** An unexpectedly high bill after a usage-based price.

**When to use it:** Prevent it in every product that charges by use.

**Typical value:**

- **Rule of thumb:** warnings at 50, 80, and 100%, plus a limit that customers can set themselves.

**Prompt phrase:**

```text
Design the usage notices: email at 50, 80, and 100%, a forecast for the end of the month, a
hard limit on request, and what happens when it's reached.
```

**Neighboring words:** *spending cap* (a hard limit), *forecast* (what it'll probably be), *overage* (use beyond the package)

<sub>[Example source](examples/pricing.pairs)</sub>
<!-- pairs:end -->
