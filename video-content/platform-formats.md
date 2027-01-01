<!-- status: done -->
# Platform formats

<!-- pairs:start -->
## Vertical framing

![A potter's short video on a phone. Bad: A wide shot squeezed in, black bars. Good: Framed for the tall screen.](images/platform-formats/vertical-framing.png)

**Look at:** how much of the screen the potter fills.

**What it is:** Composing for 9:16, where height is large and width is scarce.

**When to use it:** Use it for Shorts, Reels, and TikTok. Stack things above each other instead of side by side.

**Typical value:**

- **Rule of thumb:** 1080 × 1920 px, one person, and the eyes in the upper third.

**Prompt phrase:**

```text
Frame it natively in 9:16: one person, hands in the lower half, face in the upper third. No
letterbox.
```

**Neighboring words:** *9:16* (width to height), *letterbox* (black bars), *pillarbox* (bars at the sides)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Interface safe zone

![A title in a short vertical video with the app's interface. Bad: The app's buttons cover the title. Good: Text stays in the free middle.](images/platform-formats/ui-safe-zone.png)

**Look at:** the words next to the icons and above the caption.

**What it is:** The part of a vertical video that the app's own buttons and texts don't cover.

**When to use it:** Check it for every title, subtitle, and logo.

**Typical value:**

- **Rule of thumb:** on 1080 × 1920 px, keep about 250 px free at the top, 400 px at the bottom, and 150 px at the right. Apps change this often, so test it.

**Prompt phrase:**

```text
Keep all text inside the safe zone: 250 px from the top, 400 px from the bottom, 150 px from
the right edge.
```

**Neighboring words:** *overlay* (the buttons on top), *title safe* (the TV version), *thumb zone* (where fingers cover the screen)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Burned-in captions

![A beekeeper explains something while the phone is muted. Bad: Sound off: he moves his lips. Good: Sound off: you know what he says.](images/platform-formats/burned-in-captions.png)

**Look at:** whether you understand him without sound.

**What it is:** Words that are part of the picture, so everyone sees them without switching anything on.

**When to use it:** Use them in short videos. For long videos, upload a real caption file, because people can switch and translate it.

**Typical value:**

- **Sourced:** recorded video with sound needs captions ([W3C, WCAG 2.2, Captions (Prerecorded)](https://www.w3.org/WAI/WCAG22/Understanding/captions-prerecorded.html)).
- **Rule of thumb:** 1 or 2 lines, 3 to 6 words at a time, and strong contrast.

**Prompt phrase:**

```text
Add burned-in captions, 2 lines at most, bold, white with a dark outline, in the lower
middle of the safe zone. Upload an SRT file as well.
```

**Neighboring words:** *closed captions* (can be switched on), *SRT* (a caption file), *subtitles* (only speech, without sounds)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Thumbnail readability

![A video thumbnail as large as it appears in a list. Bad: Eleven words nobody can read at this size. Good: One face, one thing, one price.](images/platform-formats/thumbnail-readability.png)

**Look at:** what you understand in one second.

**What it is:** Whether a thumbnail still works at the small size in which people see it.

**When to use it:** Check every thumbnail at 168 px width before you upload it.

**Typical value:**

- **Sourced:** YouTube recommends 3840 × 2160 px for custom thumbnails and asks for a width of at least 640 px ([YouTube Help, Add video thumbnails](https://support.google.com/youtube/answer/72431)).
- **Rule of thumb:** 0 to 4 words, one subject that fills at least a third, and nothing at the lower right, where the length stands.

**Prompt phrase:**

```text
Design a thumbnail with one large face, one object, and up to 3 words. Show it to me at 168
px width.
```

**Neighboring words:** *click-through rate* (how many people click), *focal point* (where the eye lands), *title and thumbnail pair* (they shouldn't repeat each other)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Reframing

![A wide interview turned into a vertical clip. Bad: Middle cut out: both are half gone. Good: The crop follows the person who talks.](images/platform-formats/reframing.png)

**Look at:** who is inside the bright frame.

**What it is:** Moving the crop to another part of the picture when a wide video becomes a vertical one.

**When to use it:** Use it when you cut clips from podcasts and interviews.

**Typical value:**

- **Rule of thumb:** one crop per speaker, with hard cuts between them. No slow pans from one to the other.

**Prompt phrase:**

```text
Reframe the interview to 9:16: crop to the active speaker, cut on speaker changes, eyes in
the upper third.
```

**Neighboring words:** *active speaker detection* (software finds who talks), *pan and scan* (the TV version), *open gate* (filming with the whole sensor for later crops)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Caption line break

![Subtitles in a nature film. Bad: Cut in the middle of a thought. Good: Each line is a piece of meaning.](images/platform-formats/caption-line-break.png)

**Look at:** the last word of the first line.

**What it is:** Breaking captions where a speaker would pause.

**When to use it:** Use it in all captions and subtitles.

**Typical value:**

- **Sourced:** the BBC asks for line breaks at natural points, for example not between an article and its noun ([BBC, Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)).
- **Rule of thumb:** at most 2 lines with about 37 to 42 characters each.

**Prompt phrase:**

```text
Break captions at clauses, 2 lines at most, 37 characters per line. Never split a name or
"the" from its noun.
```

**Neighboring words:** *reading speed* (words per minute), *orphan word* (one word alone), *speaker change* (starts a new caption)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Chapters

<table>
<tr><th width="50%">✕ Bad: 42 minutes, no signs</th><th width="50%">✓ Good: Jump straight to your question</th></tr>
<tr><td valign="top">

**Repairing a cuckoo clock, full video**

Enjoy! Don't forget to subscribe.

</td><td valign="top">

**Repairing a cuckoo clock**

0:00 Why it stopped at midnight<br>
2:10 Tools you need<br>
6:45 Taking out the movement<br>
15:20 Cleaning the bellows<br>
27:05 The bird won't come out<br>
38:30 Setting the strike

</td></tr>
</table>

**What it is:** Named sections in a long video that people can jump to.

**When to use it:** Use them for tutorials, podcasts, and talks over about 8 minutes.

**Typical value:**

- **Sourced:** on YouTube the list must start at 0:00, with at least three timestamps in order, and each chapter at least 10 seconds long ([YouTube Help, Video chapters](https://support.google.com/youtube/answer/9884579)).
- **Rule of thumb:** 5 to 10 chapters with names that answer a question.

**Prompt phrase:**

```text
Write chapters from this transcript: start at 0:00, 5 to 8 chapters, each name under 40
characters and useful on its own.
```

**Neighboring words:** *timestamp* (the time in the text), *key moments* (chapters in search results), *table of contents* (the same for texts)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## End screen

<table>
<tr><th width="50%">✕ Bad: Long goodbye: people leave early</th><th width="50%">✓ Good: The last sentence leads into the next video</th></tr>
<tr><td valign="top">

"So yeah, that's basically it for today. Thanks for watching, like, comment, subscribe, hit the bell, and see you next time. Bye!"

</td><td valign="top">

"The clock runs again. But it's eleven minutes slow, and the reason hangs in the cellar. **That's this video here.**"

*(the next video appears on the right and stays for 12 seconds)*

</td></tr>
</table>

**What it is:** The last seconds of a video, where links to other videos can appear.

**When to use it:** Use it for series and how-to channels.

**Typical value:**

- **Sourced:** on YouTube it can fill the last 5 to 20 seconds, and the video must be at least 25 seconds long ([YouTube Help, Add end screens](https://support.google.com/youtube/answer/6388789)).
- **Rule of thumb:** never say "that's it for today". Name one next video and why it fits.

**Prompt phrase:**

```text
Write a 12-second ending that finishes the thought, then points to exactly one next video
with a reason to watch.
```

**Neighboring words:** *session time* (how long people stay on the platform), *call to action* (what you ask them to do), *outro* (the ending)

<sub>[Example source](examples/platform-formats.pairs)</sub>

## Native post

<table>
<tr><th width="50%">✕ Bad: One file, one text, four platforms</th><th width="50%">✓ Good: One idea, told for each place</th></tr>
<tr><td valign="top">

**Everywhere:** the same 16:9 video, 8:12

"New video! Link in bio."

</td><td valign="top">

**YouTube:** 8:12, 16:9, with chapters

**Shorts:** 0:35, 9:16, starts when the spring snaps

**LinkedIn:** 1:30, captions, what the repair teaches about estimates

**Newsletter:** one photo and three sentences

</td></tr>
</table>

**What it is:** Reworking the same story for the habits of each platform.

**When to use it:** Use it whenever a video goes to more than one place.

**Typical value:**

- **Rule of thumb:** change at least the first 2 seconds, the format, the length, and the text.

**Prompt phrase:**

```text
Adapt this 8-minute video: a 35-second vertical version that starts with the break, a
90-second version with captions for LinkedIn, and one still with 2 sentences.
```

**Neighboring words:** *cross-posting* (the same file everywhere), *watermark* (another app's logo, which looks recycled), *cutdown* (a shorter version)

<sub>[Example source](examples/platform-formats.pairs)</sub>
<!-- pairs:end -->
