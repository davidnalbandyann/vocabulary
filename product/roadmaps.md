<!-- status: done -->
# Roadmaps

<!-- pairs:start -->
## Outcome roadmap

<table>
<tr><th width="50%">✕ Bad: A list of features with months</th><th width="50%">✓ Good: What will be different for people</th></tr>
<tr><td valign="top">

**Q2:** filter, chat, new menu<br>
**Q3:** app 2.0, AI

</td><td valign="top">

**Q2: parents find a free doctor the same day**<br>
*today 31%, goal 60%*<br>
Idea: show canceled appointments at once

**Q3: nobody forgets a vaccination**<br>
*today 1 in 5*

</td></tr>
</table>

**What it is:** A plan that lists changes for customers instead of features.

**When to use it:** Use it for everyone outside the team, and wherever the solution isn't clear yet.

**Typical value:**

- **Rule of thumb:** each row: the change, the number, and the first idea. 3 to 5 rows.

**Prompt phrase:**

```text
Turn this feature roadmap into outcomes: what people can do afterward, which number shows
it, and which features are only ideas for it.
```

**Neighboring words:** *output* (what you build), *outcome* (what it changes), *bet* (an idea without a guarantee)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Now, next, later

<table>
<tr><th width="50%">✕ Bad: "14 November" for something nobody has thought about</th><th width="50%">✓ Good: The further away, the rougher</th></tr>
<tr><td valign="top">

| Project | Finished on |
| --- | --- |
| Login | 12 March |
| Search | 4 June |
| Online course | 14 November |

</td><td valign="top">

| Now | Next | Later |
| --- | --- | --- |
| Login by link, finished 12 March | People don't find old orders (1 in 4) | Something for schools |

</td></tr>
</table>

**What it is:** A plan in three columns that becomes less exact as it gets further away.

**When to use it:** Use it if exact dates would only be guesses.

**Typical value:**

- **Rule of thumb:** now: 1 to 6 weeks, with details. Next: the problem is clear, the solution isn't. Later: one line each.

**Prompt phrase:**

```text
Sort our plans into now, next, and later. Now gets a scope and a date, next a problem and a
number, and later only one sentence. Mark real fixed dates.
```

**Neighboring words:** *planning horizon* (how far ahead you can see), *confidence* (how sure it is), *commitment* (a real promise)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Dependency

<table>
<tr><th width="50%">✕ Bad: "We're waiting for the others"</th><th width="50%">✓ Good: Who needs what from whom, and by when</th></tr>
<tr><td valign="top">

```mermaid
flowchart LR
  A[Us] --> B[Launch in June]
```

</td><td valign="top">

```mermaid
flowchart LR
  T[Translation: Yuki, 10 May] --> A[App texts: us, 20 May]
  P[Payment contract: legal, 2 May ⚠] --> Z[Checkout: us, 25 May]
  A --> L[Launch: 3 June]
  Z --> L
```

</td></tr>
</table>

**What it is:** Something you need from others before you can go on.

**When to use it:** Look for it while planning, not in the week before the launch.

**Typical value:**

- **Rule of thumb:** each one has a name, a date, and a plan B. Each is a risk for the date.

**Prompt phrase:**

```text
List all dependencies of this project with owner, needed-by date, status, and plan B. Draw
them, and mark the longest chain.
```

**Neighboring words:** *critical path* (the longest chain), *blocker* (stops you now), *stub* (a substitute to go on with)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Milestone

<table>
<tr><th width="50%">✕ Bad: "70% finished"</th><th width="50%">✓ Good: "The first stranger has paid"</th></tr>
<tr><td valign="top">

March: 40%<br>
April: 70%<br>
May: 90%<br>
June: 90%<br>
July: 90%

</td><td valign="top">

- [x] **14 March:** we can book with ourselves
- [x] **2 April:** a real customer books, we watch
- [ ] **25 April:** a stranger pays without help
- [ ] **16 May:** 50 strangers in one week

</td></tr>
</table>

**What it is:** A point at which something can be seen or shown that wasn't possible before.

**When to use it:** Use 3 to 6 per project.

**Typical value:**

- **Rule of thumb:** test: can you show it to somebody from outside in 2 minutes?

**Prompt phrase:**

```text
Replace the percentages with 5 milestones that can be shown. For each: what you see, who
checks it, and the date.
```

**Neighboring words:** *demo* (showing it), *percent complete* (mostly a feeling), *deliverable* (the thing you hand over)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Estimate range

<table>
<tr><th width="50%">✕ Bad: "On 14 June"</th><th width="50%">✓ Good: Probably mid-June, surely by mid-July</th></tr>
<tr><td valign="top">

**When will it be finished?**

"On 14 June."

</td><td valign="top">

**When will it be finished?**

"Half sure: **14 June**. 90% sure: **10 July**.

The gap is the import of the old data. After two days of trying, I can tell you more."

</td></tr>
</table>

**What it is:** An estimate with two values instead of one.

**When to use it:** Use it for everything that hasn't been done in this way before.

**Typical value:**

- **Rule of thumb:** a 50% and a 90% value. The gap shows how much is still unknown.

**Prompt phrase:**

```text
Give a 50% and a 90% date. Name the 3 things that make the gap so wide, and how we could
make it smaller in a week.
```

**Neighboring words:** *confidence* (how sure you are), *cone of uncertainty* (it gets narrower over time), *reference class* (how long similar things took)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Capacity

<table>
<tr><th width="50%">✕ Bad: 5 people × 10 days = 50 days</th><th width="50%">✓ Good: 50 minus vacation, support, and meetings</th></tr>
<tr><td valign="top">

5 people × 10 days = **50 days**

Planned: 48 days. Fits!

</td><td valign="top">

| | Days |
| --- | --- |
| 5 people × 10 | 50 |
| Vacation | −6 |
| Support duty | −5 |
| Meetings | −8 |
| Surprises | −5 |
| **Left** | **26** |

</td></tr>
</table>

**What it is:** The time a team really has for planned work.

**When to use it:** Calculate it before you promise anything.

**Typical value:**

- **Rule of thumb:** often 50 to 65% of the days on paper.

**Prompt phrase:**

```text
Calculate our real capacity for the next 6 weeks: vacation, on-call, meetings, support, and
a buffer. Compare it with the plan, and say what doesn't fit.
```

**Neighboring words:** *focus factor* (the share that remains), *buffer* (time for surprises), *overcommitment* (promising too much)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Scope cut

<table>
<tr><th width="50%">✕ Bad: Same scope, longer evenings</th><th width="50%">✓ Good: Same date, smaller, and still useful</th></tr>
<tr><td valign="top">

"We're two weeks behind. We'll have to work weekends."

</td><td valign="top">

"We're two weeks behind. The date stays. We leave out:

- **PDF design:** one template instead of five (4 days)
- **Undo:** "Write to us" for the first month (5 days)

Support knows about it."

</td></tr>
</table>

**What it is:** Removing parts so that the rest is finished on time.

**When to use it:** Do it as soon as you see it, not in the last week.

**Typical value:**

- **Rule of thumb:** cut whole functions instead of a bit of quality everywhere.

**Prompt phrase:**

```text
We're 2 weeks behind. Suggest 3 cuts: what goes, what people do instead, how much time it
saves, and whom we have to tell.
```

**Neighboring words:** *iron triangle* (time, scope, and cost), *descoping* (the same), *fast follow* (comes shortly afterward)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Launch tier

<table>
<tr><th width="50%">✕ Bad: A press release for a new icon</th><th width="50%">✓ Good: Three sizes of launch</th></tr>
<tr><td valign="top">

**🎉 HUGE NEWS 🎉**

You can now change the order of the columns!

</td><td valign="top">

| Level | Example | What we do |
| --- | --- | --- |
| **Large** | the app works offline | film, press, training, 6 weeks |
| **Medium** | shared lists | email, help page, 2 weeks |
| **Small** | order of the columns | one line in the changelog |

</td></tr>
</table>

**What it is:** A level that says how much noise and preparation a launch needs.

**When to use it:** Decide it at the start of each project.

**Typical value:**

- **Rule of thumb:** large: 1 to 3 per year. Medium: about monthly. Small: whenever it's ready.

**Prompt phrase:**

```text
Assign these 11 launches to three tiers. For each tier, list the channels, the preparation
time, and who has to know before.
```

**Neighboring words:** *changelog* (the list of changes), *go-to-market* (how it reaches people), *soft launch* (quietly, for a few)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Sequencing

<table>
<tr><th width="50%">✕ Bad: The easiest first</th><th width="50%">✓ Good: The most uncertain first</th></tr>
<tr><td valign="top">

1. Logo
2. Settings page
3. Dark mode
4. Does the sensor even work under water?

</td><td valign="top">

1. **Does the sensor work under water?** Otherwise all of it is pointless
2. **Does the signal reach the boat?**
3. One diver, one screen
4. Settings
5. Logo

</td></tr>
</table>

**What it is:** The order in which you do things, and the reason for it.

**When to use it:** Explain it in every plan that has more than three steps.

**Typical value:**

- **Rule of thumb:** first what could stop everything, then what others need, and the sure things last.

**Prompt phrase:**

```text
Put these 8 steps in order by risk, dependency, and early benefit. Write one sentence per
step on why it comes now.
```

**Neighboring words:** *de-risking* (removing the unknown early), *critical path* (the longest chain), *early value* (useful right away)

<sub>[Example source](examples/roadmaps.pairs)</sub>

## Commitment and target

<table>
<tr><th width="50%">✕ Bad: Everything is a "goal", and nobody knows what counts</th><th width="50%">✓ Good: Promised, aimed at, or dreamed of</th></tr>
<tr><td valign="top">

**Goals for Q3**

Tax export, new app, 10,000 users

</td><td valign="top">

**Promised:** tax export by 31 August *(1,200 firms need it)*

**Aimed at:** new app for everyone in September *(about 60%)*

**A dream:** 10,000 users

</td></tr>
</table>

**What it is:** The difference between a date that others rely on and one you hope for.

**When to use it:** Mark it in every plan, before others build on it.

**Typical value:**

- **Rule of thumb:** promise only what's 90% sure. Few promises, always kept.

**Prompt phrase:**

```text
Label each item in this roadmap as commitment, target, or idea. For commitments, name who
depends on them. Move everything without 90% confidence down.
```

**Neighboring words:** *commitment* (someone relies on it), *target* (we're trying), *aspiration* (would be great)

<sub>[Example source](examples/roadmaps.pairs)</sub>
<!-- pairs:end -->
