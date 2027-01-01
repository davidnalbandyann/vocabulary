<!-- status: done -->
# Editing and pacing

<!-- pairs:start -->
## J-cut

![The editing timeline between a kitchen and a harbor. Bad: Sound and picture change together. Good: You hear the next scene before you see it.](images/editing-and-pacing/j-cut.png)

**Look at:** where the blue sound begins.

**What it is:** The sound of the next scene starts before its picture.

**When to use it:** Use it to pull people into a new scene and to make conversations flow.

**Typical value:**

- **Rule of thumb:** 0.3 to 1 s in conversations, 1 to 3 s between scenes.

**Prompt phrase:**

```text
Start the harbor sounds 1.5 s before the cut, while we still see the kitchen.
```

**Neighboring words:** *L-cut* (the old sound goes on), *split edit* (the name for both), *sound bridge* (the same idea between scenes)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Kuleshov effect

![Two shots after each other. Bad: Face, then a wall: we feel nothing. Good: Same face, then soup: he's hungry.](images/editing-and-pacing/kuleshov-effect.png)

**Look at:** the man's face. It's the same drawing in both.

**What it is:** People read a feeling into a face from the picture that comes after it.

**When to use it:** Use it to tell feelings through order instead of acting. Choose carefully what follows a face.

**Typical value:**

- **Rule of thumb:** face 2 s, object 2 s, face again 1 s.

**Prompt phrase:**

```text
Keep his expression neutral and cut to the steaming soup, so that the audience reads the
hunger into his face.
```

**Neighboring words:** *eyeline match* (look, then object), *reaction shot* (the face afterward), *juxtaposition* (meaning from two things side by side)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Cross-cutting

![Six shots of a woman who must catch a train. Bad: First all of her, then all of the train. Good: She, train, she, train: will she make it?.](images/editing-and-pacing/cross-cutting.png)

**Look at:** the order of the colors.

**What it is:** Switching between two places where things happen at the same time.

**When to use it:** Use it for races, rescues, and two people who will meet.

**Typical value:**

- **Rule of thumb:** shorten the shots from about 4 s to under 1 s before the two lines meet.

**Prompt phrase:**

```text
Cross-cut between her run and the train doors, each shot shorter than the last: 3 s, 2 s,
1.5 s, 1 s, 0.5 s.
```

**Neighboring words:** *parallel editing* (related stories, not always at the same time), *ticking clock* (the time limit), *convergence* (the lines meet)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## L-cut

<table>
<tr><th width="50%">✕ Bad: We only look at the person who talks</th><th width="50%">✓ Good: We hear her and see what it does to him</th></tr>
<tr><td valign="top">

**Picture:** ANNA talks, 4 s<br>
**Sound:** "I sold the boat, Dad."

**Picture:** DAD, silent, 2 s<br>
**Sound:** silence

</td><td valign="top">

**Picture:** ANNA, 1.5 s<br>
**Sound:** "I sold..."

**Picture:** DAD puts down his cup<br>
**Sound:** "...the boat, Dad."

</td></tr>
</table>

**What it is:** The sound of a shot goes on while the picture has already moved to the next one.

**When to use it:** Use it in interviews and conversations to show a reaction, or to cover a cut with other pictures.

**Typical value:**

- **Rule of thumb:** change the picture 0.3 to 1 s before the sentence ends, or stay on the listener for the whole line.

**Prompt phrase:**

```text
Keep her voice running over his reaction. Cut to his face on the word "sold", not after the
sentence.
```

**Neighboring words:** *J-cut* (sound comes first), *reaction shot* (the listener's face), *B-roll* (pictures that go with the words)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Jump cut

<table>
<tr><th width="50%">✕ Bad: Every pause stays in</th><th width="50%">✓ Good: The pauses are gone, the thought runs</th></tr>
<tr><td valign="top">

"So, um... the thing is... *(breathes in)* ...this knife is, like, four hundred years old. *(looks for it)* Yeah. And it's still sharp."

**11 seconds**

</td><td valign="top">

"This knife is four hundred years old. | And it's still sharp. | *(cuts a tomato, silence)*"

**5 seconds**, second part 15% closer

</td></tr>
</table>

**What it is:** A cut within the same shot that skips some time, so the person visibly jumps.

**When to use it:** Use it in talking videos for speed, or to show that time passes. Avoid it in calm, emotional scenes.

**Typical value:**

- **Rule of thumb:** cut pauses above about 0.3 s, and change the picture size by 10 to 20% at every second cut so it looks intended.

**Prompt phrase:**

```text
Remove filler words and pauses over 0.3 s with jump cuts, and punch in 15% on every second
cut. Keep the pause before the price.
```

**Neighboring words:** *punch-in* (a closer crop), *30-degree rule* (move the camera at least that much between shots), *dead air* (time without content)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Smash cut

<table>
<tr><th width="50%">✕ Bad: Soft fade: the joke dies</th><th width="50%">✓ Good: Hard cut into the exact opposite</th></tr>
<tr><td valign="top">

"I would never, ever sleep in a tent."

*(slow fade to black, soft music)*

Evening. She sits in a tent.

</td><td valign="top">

"I would never, ever sleep in a t—"

**SMASH CUT:** Night. Storm. A tent lies on her face. She stares at the camera.

</td></tr>
</table>

**What it is:** A sudden cut from one mood to its opposite, such as loud to silent.

**When to use it:** Use it for jokes, shocks, and waking from a dream.

**Typical value:**

- **Rule of thumb:** cut within the last word, without any fade, and jump in loudness by at least 10 dB.

**Prompt phrase:**

```text
Smash cut from "I'd never do karaoke" to her screaming into the microphone, in the middle of
her last word.
```

**Neighboring words:** *cut on the punchline* (the same for jokes), *contrast* (the reason why it works), *dissolve* (the soft opposite)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Cutaway

<table>
<tr><th width="50%">✕ Bad: A visible jump in the interview</th><th width="50%">✓ Good: His hands cover the cut</th></tr>
<tr><td valign="top">

**0:12** "My father built this oven."

*(head jumps to the left)*

**0:15** "It's never been cold since 1961."

</td><td valign="top">

**0:12** "My father built this oven."

**0:14, cutaway:** a hand runs over the black bricks

**0:17** "It's never been cold since 1961."

</td></tr>
</table>

**What it is:** A short shot of something else that covers a cut or shows what people talk about.

**When to use it:** Film at least five cutaways for every interview: hands, tools, the room, details, a look out of the window.

**Typical value:**

- **Rule of thumb:** 2 to 4 s each. Start it before the cut and end it after.

**Prompt phrase:**

```text
Cover each jump in the interview with a 3-second cutaway that shows what he's talking about
at that moment.
```

**Neighboring words:** *B-roll* (all the additional footage), *insert shot* (a detail from the scene itself), *coverage* (enough shots to choose from)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Average shot length

<table>
<tr><th width="50%">✕ Bad: "Make it faster"</th><th width="50%">✓ Good: Shot lengths for each part</th></tr>
<tr><td valign="top">

"The middle feels slow. Can you make it snappier and more dynamic?"

</td><td valign="top">

"The middle has an average shot length of 7.5 s, the opening 2.1 s. Bring the middle to 4 s: cut shots 14 to 19 by half. Leave shot 20 at 9 s, it needs the silence."

</td></tr>
</table>

**What it is:** The length of a video divided by its number of shots.

**When to use it:** Use it to talk about pace with numbers, and to compare your edit with a model.

**Typical value:**

- **Rule of thumb:** about 1.5 to 3 s for short social videos, 3 to 6 s for documentaries, and 10 s and more for calm films.

**Prompt phrase:**

```text
Aim for an average shot length of 2 s in the first 15 s, 4 s in the explanation, and one
shot of 9 s at the end.
```

**Neighboring words:** *pace* (how fast it feels), *rhythm* (the pattern of long and short), *long take* (one shot without a cut)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Montage

<table>
<tr><th width="50%">✕ Bad: Seven nice pictures without an order</th><th width="50%">✓ Good: Each shot shows one step further</th></tr>
<tr><td valign="top">

Training. Sunrise. Shoes. Sweat. Music. City. Smile.

</td><td valign="top">

1. First day: 12 seconds under water
2. Day 9: 40 seconds, she laughs
3. Day 20: 31 seconds, she hits the water
4. Day 48: 2:05, nobody is watching
5. Same jetty as on day 1. She breathes in.

</td></tr>
</table>

**What it is:** A row of short shots that squeezes a long time into a few seconds.

**When to use it:** Use it for learning, building, traveling, and growing.

**Typical value:**

- **Rule of thumb:** 6 to 12 shots of 1 to 2 s, with one thing that visibly changes, and one failure in the middle.

**Prompt phrase:**

```text
Write a 20-second montage in which the wall grows with every shot, one shot where it falls
down, and the same camera position at the start and end.
```

**Neighboring words:** *time compression* (long time made short), *running gag* (a joke that returns), *match cut* (joining two shots by shape)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>

## Hold

<table>
<tr><th width="50%">✕ Bad: Cut away at the strongest moment</th><th width="50%">✓ Good: The camera stays two seconds too long</th></tr>
<tr><td valign="top">

"I never called him back."

*(cut at once to drone footage, music)*

</td><td valign="top">

"I never called him back."

*(her face, 3 s. A tram passes outside. She looks at the phone and turns it over.)*

*(cut)*

</td></tr>
</table>

**What it is:** Keeping a shot longer than expected, so a feeling can arrive.

**When to use it:** Use it after bad news, a good joke, or an important answer. Once or twice per video.

**Typical value:**

- **Rule of thumb:** 2 to 4 s without words or music.

**Prompt phrase:**

```text
After "I never called him back", hold on her face for 3 seconds. No music, no cut.
```

**Neighboring words:** *beat* (a short pause), *breathing room* (time to understand), *button* (the small end of a scene)

<sub>[Example source](examples/editing-and-pacing.pairs)</sub>
<!-- pairs:end -->
