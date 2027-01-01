<!-- status: done -->
# Retention

<!-- pairs:start -->
## Retention curve

![How many viewers are still watching, for two videos. Bad: Falls off a cliff in the first 10 seconds. Good: Small step at the start, then almost flat.](images/retention/retention-curve.png)

**Look at:** the left part of the line.

**What it is:** A chart that shows how many viewers are still there at each moment.

**When to use it:** Look at it after every upload, and compare it with your own videos of the same length.

**Typical value:**

- **Sourced:** YouTube shows it as "key moments for audience retention", with the intro, top moments, spikes, and dips ([YouTube Help, Key moments for audience retention](https://support.google.com/youtube/answer/9314415)).
- **Rule of thumb:** a healthy start keeps about 65 to 75% at 0:30.

**Prompt phrase:**

```text
Here is the retention curve. Find the three steepest drops, tell me what's said and shown
there, and suggest one cut for each.
```

**Neighboring words:** *drop-off* (the place where people leave), *average view duration* (the mean time), *spike* (a place people watch again)

<sub>[Example source](examples/retention.pairs)</sub>

## Re-hook

<table>
<tr><th width="50%">✕ Bad: After the intro, a plain list</th><th width="50%">✓ Good: Every two minutes, a new reason to stay</th></tr>
<tr><td valign="top">

"That was the engine. Next, the gearbox."

</td><td valign="top">

"So the engine runs. But do you hear that knocking? That's not the engine."

</td></tr>
</table>

**What it is:** A new question or surprise at the moment when the first one has been answered.

**When to use it:** Put one at every place where a part ends, because people leave there.

**Typical value:**

- **Rule of thumb:** every 60 to 120 s in long videos, and at about 8 to 10 s in short ones.

**Prompt phrase:**

```text
Add a re-hook at the end of each chapter: one sentence that opens the next question before
the old one is fully closed.
```

**Neighboring words:** *open loop* (the unanswered question), *chapter change* (the risky moment), *tease* (showing a bit of what's coming)

<sub>[Example source](examples/retention.pairs)</sub>

## Open loop

<table>
<tr><th width="50%">✕ Bad: Every question is answered at once</th><th width="50%">✓ Good: One question stays open until the end</th></tr>
<tr><td valign="top">

"The box was empty, by the way. Let's look at how I opened it."

</td><td valign="top">

"I'll show you what was in the box. But first I have to tell you why I had to open it *under water*."

</td></tr>
</table>

**What it is:** A question that's raised early and answered late.

**When to use it:** Use one large loop for the whole video and small ones for its parts.

**Typical value:**

- **Rule of thumb:** no more than 2 or 3 open at the same time, and close them in reverse order.

**Prompt phrase:**

```text
Open one loop at 0:10 that closes at 90% of the length, and mention it once in the middle,
so nobody forgets it.
```

**Neighboring words:** *Zeigarnik effect* (unfinished things stay in memory), *cliffhanger* (open at the end), *payoff* (the answer)

<sub>[Example source](examples/retention.pairs)</sub>

## Dead air

<table>
<tr><th width="50%">✕ Bad: Nine seconds of loading bar</th><th width="50%">✓ Good: Cut to the result</th></tr>
<tr><td valign="top">

"Now I save it... it's loading... it always takes a bit... almost... my computer is old... there we go."

</td><td valign="top">

"Save." *(cut)* "There. And now look at the shadow."

</td></tr>
</table>

**What it is:** Time in which nothing new happens, no matter whether there's talking.

**When to use it:** Look for it while you watch with your hand on the mouse. Mark each place where you want to skip.

**Typical value:**

- **Rule of thumb:** if nothing new has been said or shown for about 5 s, cut it or add something. Silence with a purpose isn't dead air.

**Prompt phrase:**

```text
Mark every passage over 5 seconds without new information, a new picture, or a feeling, and
suggest the cut.
```

**Neighboring words:** *filler* (words without content), *jump cut* (the usual cure), *hold* (a pause on purpose)

<sub>[Example source](examples/retention.pairs)</sub>

## Value density

<table>
<tr><th width="50%">✕ Bad: One fact in 40 seconds</th><th width="50%">✓ Good: Four facts in 20 seconds</th></tr>
<tr><td valign="top">

"So knives. We all use knives. I love knives. And a question I get a lot is, how do you actually sharpen one? Great question."

</td><td valign="top">

"15 degrees: lay two coins under the back. Push edge first. Ten strokes per side. Test it on paper, never on your thumb."

</td></tr>
</table>

**What it is:** How much that's new or useful comes per minute.

**When to use it:** Raise it in tutorials and news. Lower it on purpose in calm, emotional parts.

**Typical value:**

- **Rule of thumb:** at least one new thing every 5 to 10 s in teaching videos.

**Prompt phrase:**

```text
Count the new facts per 30 seconds in this script. Shorten every part below 3 without losing
a fact.
```

**Neighboring words:** *padding* (stretching), *pace* (the speed you feel), *cognitive load* (how much people can take in)

<sub>[Example source](examples/retention.pairs)</sub>

## Visual change rate

![The timeline of 20 seconds from a talking video. Bad: 20 seconds, one picture. Good: Every few seconds something new to see.](images/retention/visual-change-rate.png)

**Look at:** how many different pictures there are.

**What it is:** How often the picture changes, through cuts, graphics, or a new picture size.

**When to use it:** Use it in talking videos. Change for a reason, not by the clock.

**Typical value:**

- **Rule of thumb:** every 3 to 6 s in teaching videos. Not every second, because that's tiring.

**Prompt phrase:**

```text
Plan a visual change every 4 to 5 seconds: closer crop, hands, graphic, B-roll. Each must
fit the sentence it covers.
```

**Neighboring words:** *B-roll* (additional footage), *punch-in* (a closer crop), *average shot length* (the number for it)

<sub>[Example source](examples/retention.pairs)</sub>

## Progress marker

<table>
<tr><th width="50%">✕ Bad: How long does this go on?</th><th width="50%">✓ Good: "Two down, one to go"</th></tr>
<tr><td valign="top">

"Okay, another thing you can do is check the chain."

</td><td valign="top">

**2 of 3** *(on screen)*

"Brakes, done. Chain, done. The last one is the reason why I fell off the bike."

</td></tr>
</table>

**What it is:** A sign that tells viewers how far they've come.

**When to use it:** Use it in lists, challenges, and long explanations.

**Typical value:**

- **Rule of thumb:** mention it at each step, and make the last step the most interesting one.

**Prompt phrase:**

```text
Add progress markers: "1 of 3" on screen at each step, and say before the last one why it's
the hardest.
```

**Neighboring words:** *chapters* (sections to jump to), *countdown list* (from the last place to the first), *completion* (the wish to finish)

<sub>[Example source](examples/retention.pairs)</sub>

## Payoff delay

<table>
<tr><th width="50%">✕ Bad: The result after 15 seconds</th><th width="50%">✓ Good: The result late, with good reasons on the way</th></tr>
<tr><td valign="top">

**0:15** "And here's the finished table! Now let me show you how I did it."

</td><td valign="top">

**1:10** Under the paint: oak<br>
**2:30** Under the oak: a name<br>
**4:00** The name is in the phone book<br>
**5:10** The finished table, and the woman whose father built it

</td></tr>
</table>

**What it is:** Delaying the answer while each step there is worth watching.

**When to use it:** Use it for experiments and restorations. Never just stretch.

**Typical value:**

- **Rule of thumb:** show the result at 80 to 90%, and give a smaller result every 60 to 90 s.

**Prompt phrase:**

```text
Move the final reveal to 85% and place three small results before it, each one changing what
we expect at the end.
```

**Neighboring words:** *reveal* (the moment of showing), *stretching* (delay without content), *partial payoff* (a smaller answer)

<sub>[Example source](examples/retention.pairs)</sub>

## Early exit cue

<table>
<tr><th width="50%">✕ Bad: Says "finally" and "to sum up"</th><th width="50%">✓ Good: Stops before people can leave</th></tr>
<tr><td valign="top">

"So, to sum up what we've learned today..." *(the music gets louder)*

38% leave here.

</td><td valign="top">

"...and that's why he never sold it." *(he starts the engine)*

*(end)*

</td></tr>
</table>

**What it is:** Words, music, or pictures that tell viewers the video is ending.

**When to use it:** Remove them from the last 20% of the video.

**Typical value:**

- **Rule of thumb:** avoid "in conclusion", "so, that's it", a fade in the music, and a wider picture. End within 5 s of the last new thought.

**Prompt phrase:**

```text
Find every exit cue in the last minute and remove it. End on the strongest line.
```

**Neighboring words:** *outro* (the ending), *end screen* (the links at the end), *button* (a short last line)

<sub>[Example source](examples/retention.pairs)</sub>

## Rewatch trigger

<table>
<tr><th width="50%">✕ Bad: Everything clear the first time</th><th width="50%">✓ Good: One detail you want to check</th></tr>
<tr><td valign="top">

"The thief was the gardener. Bye!"

</td><td valign="top">

"The thief was in the picture from the start. **Look at the mirror.**"

*(the video starts again)*

</td></tr>
</table>

**What it is:** Something that makes people watch a part or the whole video again.

**When to use it:** Use it in short videos, where each new viewing counts.

**Typical value:**

- **Rule of thumb:** a detail that was visible from the start, a very fast list, or an end that flows into the beginning.

**Prompt phrase:**

```text
Hide the solution in plain sight in the first second, and point to it in the last line, so
people go back.
```

**Neighboring words:** *Easter egg* (a hidden detail), *seamless loop* (the end leads to the start), *replay* (watching again)

<sub>[Example source](examples/retention.pairs)</sub>
<!-- pairs:end -->
