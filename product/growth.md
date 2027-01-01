<!-- status: done -->
# Growth

<!-- pairs:start -->
## Activation

<table>
<tr><th width="50%">✕ Bad: Counts who signed up</th><th width="50%">✓ Good: Counts who felt the benefit</th></tr>
<tr><td valign="top">

**Activated:** account created

81% activation!

</td><td valign="top">

**Activated:** has heard back **the first own recording in a foreign language** within 24 hours

34%. Of these, 6 in 10 are still there after two months. Of the rest, 1 in 20.

</td></tr>
</table>

**What it is:** The moment when a new user experiences the value for the first time.

**When to use it:** Define it for every product, and make everything before it shorter.

**Typical value:**

- **Rule of thumb:** a concrete action within a concrete time, which fits with staying later.

**Prompt phrase:**

```text
Suggest 3 definitions of activation (action, number, and time window), check each against
retention after 8 weeks, and recommend one.
```

**Neighboring words:** *aha moment* (the feeling), *setup moment* (everything's ready), *onboarding* (the way there)

<sub>[Example source](examples/growth.pairs)</sub>

## Time to value

<table>
<tr><th width="50%">✕ Bad: 9 steps before the first result</th><th width="50%">✓ Good: The result first, the account later</th></tr>
<tr><td valign="top">

Email → confirm → password → name → company → team size → tour → import → **first invoice**

*(14 min)*

</td><td valign="top">

Type a name and an amount → **first invoice as PDF** → "Should I save it?" → email

*(50 s)*

</td></tr>
</table>

**What it is:** How long it takes until a new person gets something out of the product.

**When to use it:** Measure it in minutes, and ask of every step whether it could come later.

**Typical value:**

- **Rule of thumb:** under 2 minutes for apps and under a day for company software.

**Prompt phrase:**

```text
List every step until the first value with its time. Remove, postpone, or prefill each one.
Show the new order with the target time.
```

**Neighboring words:** *friction* (everything that slows down), *progressive profiling* (asking little by little), *empty state* (the first screen without data)

<sub>[Example source](examples/growth.pairs)</sub>

## Retention plateau

<table>
<tr><th width="50%">✕ Bad: The curve goes to zero</th><th width="50%">✓ Good: The curve becomes flat</th></tr>
<tr><td valign="top">

Week 1: 60%<br>
Week 4: 20%<br>
Week 8: 6%<br>
Week 12: 1%

"We need more advertising."

</td><td valign="top">

Week 1: 45%<br>
Week 4: 28%<br>
Week 8: 25%<br>
Week 12: 25%

"A quarter stays. Who are they? Tree nurseries. More of those."

</td></tr>
</table>

**What it is:** The share of users at which the curve of those who stay stops falling.

**When to use it:** Check it before you spend money on advertising.

**Typical value:**

- **Sourced:** Brian Balfour describes a curve that flattens out as a sign of product-market fit ([The Never Ending Road To Product Market Fit](https://brianbalfour.com/essays/product-market-fit)).
- **Rule of thumb:** what matters first is that it gets flat. How high depends on the kind of product.

**Prompt phrase:**

```text
Plot retention curves for the last 6 cohorts. Tell me whether they flatten, at which level,
and for which segment first.
```

**Neighboring words:** *leaky bucket* (new ones come, old ones leave), *product-market fit* (the product fits the market), *natural frequency* (how often people need it)

<sub>[Example source](examples/growth.pairs)</sub>

## Product-market fit survey

<table>
<tr><th width="50%">✕ Bad: "Do you like our product?"</th><th width="50%">✓ Good: "How would you feel without it?"</th></tr>
<tr><td valign="top">

"Do you like our app?"

Yes: 92%

</td><td valign="top">

"How would you feel if you couldn't use it anymore?"

Very disappointed: **22%**<br>
Somewhat disappointed: 51%<br>
Not disappointed: 27%

*Among choir directors: **58%***

</td></tr>
</table>

**What it is:** A survey question that measures whether people would really miss a product.

**When to use it:** Ask people who've used it at least twice in the last 2 weeks.

**Typical value:**

- **Sourced:** Sean Ellis found that about 40% "very disappointed" is the mark that separates companies with strong traction from others ([First Round Review, Superhuman](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)).
- **Rule of thumb:** from about 40 answers on, you can see a direction.

**Prompt phrase:**

```text
Write the survey: how would you feel without it, who benefits most, what's the main benefit,
and what should be better. Evaluate the "very disappointed" group separately.
```

**Neighboring words:** *must-have* (people would miss it), *segment* (a group with the same needs), *benefit statement* (the value in their words)

<sub>[Example source](examples/growth.pairs)</sub>

## Growth loop

<table>
<tr><th width="50%">✕ Bad: Each new user costs money again</th><th width="50%">✓ Good: Each user brings the next one along</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  M[€100 of ads] --> U[20 users] --> E[End]
```

</td><td valign="top">

```mermaid
flowchart LR
  U[Someone plans a hike] --> S[Sends the plan to 5 friends]
  S --> V[3 open it without an account]
  V --> N[1 plans the next hike]
  N --> U
```

</td></tr>
</table>

**What it is:** A circle in which using the product brings in new users.

**When to use it:** Look for it in everything people share, send, or publish.

**Typical value:**

- **Rule of thumb:** measure: of 100 new users, how many more come from them, and after how many days?

**Prompt phrase:**

```text
Design 3 growth loops that come from normal use and not from begging. For each, give the
steps, a rate per step, and the days per round.
```

**Neighboring words:** *viral coefficient* (new ones per user), *cycle time* (how long one round takes), *referral* (a recommendation)

<sub>[Example source](examples/growth.pairs)</sub>

## Referral timing

<table>
<tr><th width="50%">✕ Bad: "Recommend us!" at the first start</th><th width="50%">✓ Good: Asks right after the success</th></tr>
<tr><td valign="top">

*(first start, before anything else)*

**Invite 5 friends and get 10% off!**

</td><td valign="top">

*(the lost cat has been found)*

**Mimi is home. 🐈**

312 neighbors were looking. Would you like to tell the 313th? *[Share link]* *[Not now]*

</td></tr>
</table>

**What it is:** Asking for a recommendation at the moment when someone is happiest.

**When to use it:** Use it after a visible success, never after a problem.

**Typical value:**

- **Rule of thumb:** once per success, and not again for at least 3 months after a "no".

**Prompt phrase:**

```text
Find the 3 moments with the highest satisfaction in our product. Write a short, honest
request for each, with an easy "no".
```

**Neighboring words:** *double-sided reward* (both get something), *peak moment* (the best moment), *nudge* (a small push)

<sub>[Example source](examples/growth.pairs)</sub>

## Win-back

<table>
<tr><th width="50%">✕ Bad: "We miss you!"</th><th width="50%">✓ Good: Names the reason and what's changed</th></tr>
<tr><td valign="top">

**We miss you! 😢**

Come back and get 20% off!

</td><td valign="top">

**The app now works without a network**

You left in May because nothing loaded in the mine.

Since Tuesday, everything is stored on the phone. Your 84 reports are still there.

</td></tr>
</table>

**What it is:** Bringing back people who've left.

**When to use it:** Use it if the reason for leaving has gone.

**Typical value:**

- **Rule of thumb:** once, 1 to 3 months later, with the reason from their cancellation. No discount if price wasn't the problem.

**Prompt phrase:**

```text
Write win-back emails for the 3 most common cancellation reasons. Each names what's really
different now. Leave out reasons we haven't fixed.
```

**Neighboring words:** *churn reason* (why they left), *dormant* (hasn't come for a long time), *resurrection* (returning by themselves)

<sub>[Example source](examples/growth.pairs)</sub>

## Empty network

<table>
<tr><th width="50%">✕ Bad: A market without sellers opens its doors</th><th width="50%">✓ Good: First one street, and it's full</th></tr>
<tr><td valign="top">

**Launch in 40 cities!**

"3 babysitters near you" *(the next one is 60 km away)*

</td><td valign="top">

**Launch: one school, 120 families**

First 15 babysitters in person. Opened only when each evening had 4 free.

*Then the next school.*

</td></tr>
</table>

**What it is:** The problem that a marketplace or network has no value as long as nobody is there.

**When to use it:** Solve it before the launch of every marketplace, community, or chat.

**Typical value:**

- **Rule of thumb:** fill the harder side first, and only one place or topic.

**Prompt phrase:**

```text
Plan the cold start: which side is harder, how do we make it useful for them without the
other one, and what does "full" mean in numbers for the first neighborhood?
```

**Neighboring words:** *chicken and egg* (nobody comes first), *atomic network* (the smallest one that works), *single-player mode* (useful for one alone)

<sub>[Example source](examples/growth.pairs)</sub>

## Channel fit

<table>
<tr><th width="50%">✕ Bad: A bit of everything, because everyone does it</th><th width="50%">✓ Good: Where people already look for it</th></tr>
<tr><td valign="top">

Instagram, TikTok, LinkedIn, podcast, newsletter, trade fair, radio

</td><td valign="top">

**Problem:** the heating fails at 10 p.m.

**Where are people?** In front of the heating.

**→** A sticker on the boiler with a phone number. €0.40 each, put on by the chimney sweep.

</td></tr>
</table>

**What it is:** How well a way of reaching people fits the product, price, and customers.

**When to use it:** Use it before spending money on advertising.

**Typical value:**

- **Rule of thumb:** 1 to 2 channels make most of the growth. Test 3 in small, then put everything into one.

**Prompt phrase:**

```text
Suggest 3 channels for our product. For each: where are people when they have the problem,
what does a customer cost at most, and what's a 2-week test for under €500?
```

**Neighboring words:** *CAC* (what a new customer costs), *intent* (someone is already looking), *saturation* (no more new people there)

<sub>[Example source](examples/growth.pairs)</sub>

## Dark pattern

<table>
<tr><th width="50%">✕ Bad: Canceling only by phone, 9 to 11 a.m.</th><th width="50%">✓ Good: As easy to leave as to come</th></tr>
<tr><td valign="top">

**[Keep my benefits]**

*no thanks, i'd rather pay more for everything*

</td><td valign="top">

**Cancel your subscription?**

It runs until 30 June. After that, you won't be charged, and you can export your data for 90 days.

**[Cancel subscription]** **[Keep it]**

</td></tr>
</table>

**What it is:** A design that tricks or pushes people into something they don't want.

**When to use it:** Check for it at signup, cancellation, cookies, and prices.

**Typical value:**

- **Rule of thumb:** test: would you show this screen to your customers and explain why it looks like that?

**Prompt phrase:**

```text
Check this flow for dark patterns: hidden costs, guilt, trick questions, false urgency, hard
to cancel. Rewrite each honestly.
```

**Neighboring words:** *confirmshaming* (making "no" embarrassing), *roach motel* (easy in, hard out), *false urgency* (an invented time limit)

<sub>[Example source](examples/growth.pairs)</sub>
<!-- pairs:end -->
