<!-- status: done -->
# Sound

<!-- pairs:start -->
## Microphone distance

![A man records a podcast. Bad: Camera mic: you hear the room. Good: Mic a hand's width away: you hear him.](images/sound/mic-distance.png)

**Look at:** how much of the wave is voice and how much is gray room.

**What it is:** How far the microphone is from the mouth decides how close and clear a voice sounds.

**When to use it:** Fix this before you buy anything. A cheap microphone nearby beats an expensive one far away.

**Typical value:**

- **Rule of thumb:** 15 to 25 cm for a boom or desk microphone, and 15 to 20 cm below the chin for a clip-on one. Halving the distance makes the voice about 6 dB louder than the room.

**Prompt phrase:**

```text
Record close: microphone 15 to 20 cm from the mouth, slightly to the side, in a room with a
carpet and curtains.
```

**Neighboring words:** *lavalier* (a small clip-on microphone), *boom* (a microphone on a pole), *proximity effect* (more bass up close)

<sub>[Example source](examples/sound.pairs)</sub>

## Clipping

![The sound wave of a shouted word in an audio editor. Bad: Too loud: the tops are cut off. Good: 6 dB of space above the loudest point.](images/sound/audio-clipping.png)

**Look at:** the tops of the wave at the red line.

**What it is:** Sound that's recorded louder than the device can store, so its peaks are cut off and crackle.

**When to use it:** Check the loudest place before you record. Clipping can hardly be repaired.

**Typical value:**

- **Sourced:** digital sound ends at 0 dBFS. Recording in 32-bit float avoids the limit ([Sound Devices, 32-bit float files explained](https://www.sounddevices.com/32-bit-float-files-explained/)).
- **Rule of thumb:** let speech peak between −12 and −6 dBFS.

**Prompt phrase:**

```text
Set the recording level so that the loudest shout reaches −6 dBFS, and record a safety track
10 dB lower.
```

**Neighboring words:** *headroom* (the space above the peaks), *limiter* (stops peaks before the limit), *distortion* (the crackling)

<sub>[Example source](examples/sound.pairs)</sub>

## Diegetic sound

<table>
<tr><th width="50%">✕ Bad: The music comes from nowhere</th><th width="50%">✓ Good: It comes from her kitchen radio</th></tr>
<tr><td valign="top">

She is cooking. Sad piano music plays over the picture.

</td><td valign="top">

She is cooking. A tinny radio plays a tango. She turns it off. **Silence.** Then she hums the next line.

</td></tr>
</table>

**What it is:** Sound that exists in the world of the scene, so the people in it can hear it too.

**When to use it:** Use it to make a place believable, and as a trick: let the radio music grow into the film music.

**Typical value:**

- **Rule of thumb:** make it smaller and thinner, as if it came out of that device, until it takes over.

**Prompt phrase:**

```text
Start the song diegetically from the car radio, thin and quiet, then open it up to full film
music when they leave the tunnel.
```

**Neighboring words:** *non-diegetic* (only the audience hears it), *worldizing* (making sound fit a room), *source music* (music from the scene)

<sub>[Example source](examples/sound.pairs)</sub>

## Room tone

<table>
<tr><th width="50%">✕ Bad: Holes of dead silence between sentences</th><th width="50%">✓ Good: The quiet of the room fills them</th></tr>
<tr><td valign="top">

"I came here in May." *(0.4 s of digital silence)* "My brother came later." *(digital silence)*

The ear notices every cut.

</td><td valign="top">

"I came here in May." *(the refrigerator hums)* "My brother came later." *(it still hums)*

The cuts disappear.

</td></tr>
</table>

**What it is:** The sound of a room in which nobody speaks.

**When to use it:** Record it at every location. In the edit it covers cuts and pauses.

**Typical value:**

- **Rule of thumb:** 30 to 60 s, with all people and devices exactly as during the recording.

**Prompt phrase:**

```text
After the interview, record 60 seconds of room tone with everyone still in place. Use it
under every cut.
```

**Neighboring words:** *ambience* (the audible surroundings), *wild track* (sound recorded without picture), *noise floor* (the quietest level)

<sub>[Example source](examples/sound.pairs)</sub>

## Foley

<table>
<tr><th width="50%">✕ Bad: Footsteps from a library: always the same</th><th width="50%">✓ Good: Steps made for exactly this scene</th></tr>
<tr><td valign="top">

She walks across the ice. *Footstep_04.wav* plays eight times.

</td><td valign="top">

She walks across the ice. Eight different steps of **cornstarch in a leather bag**, the sixth one softer because she hesitates.

</td></tr>
</table>

**What it is:** Everyday sounds performed while watching the picture, such as steps, cloth, and cups.

**When to use it:** Use it for close shots, animation, and every scene whose sound was unusable.

**Typical value:**

- **Rule of thumb:** three layers are usually enough: steps, clothing, and things in the hands.

**Prompt phrase:**

```text
Plan foley for this shot: bare feet on wet tiles, a heavy towel, a cup set down too hard.
Match each one to the frame.
```

**Neighboring words:** *sound effect* (any added sound), *sync* (fits the picture exactly), *sweetener* (a layer that makes it bigger)

<sub>[Example source](examples/sound.pairs)</sub>

## Music drop-out

<table>
<tr><th width="50%">✕ Bad: The music runs through everything</th><th width="50%">✓ Good: It stops, and everyone listens</th></tr>
<tr><td valign="top">

*(happy ukulele)* "The test came back positive." *(happy ukulele goes on)*

</td><td valign="top">

*(happy ukulele)* "And then the test came back." *(music stops)*

*(2 s: a clock, a bus)*

"Positive."

</td></tr>
</table>

**What it is:** Taking the music away suddenly, just before or during the most important moment.

**When to use it:** Use it before a punchline, a confession, or a result. Once per video.

**Typical value:**

- **Rule of thumb:** cut it off 0.5 to 1 s before the sentence, and wait at least 2 s before it returns.

**Prompt phrase:**

```text
Drop the music completely one beat before she says the number. Keep 2 seconds of silence.
Bring it back on the laugh.
```

**Neighboring words:** *silence* (the strongest contrast), *stinger* (a short musical accent), *needle drop* (a famous song starts at the right moment)

<sub>[Example source](examples/sound.pairs)</sub>

## Sound bridge

<table>
<tr><th width="50%">✕ Bad: Scene 1 ends, scene 2 starts</th><th width="50%">✓ Good: The kettle becomes the train</th></tr>
<tr><td valign="top">

Kitchen. The kettle whistles. *(fade out)*

*(fade in)* A train station.

</td><td valign="top">

Kitchen. The kettle whistles, louder and louder...

**CUT** ...and it's the whistle of the 6:12 to Lviv.

</td></tr>
</table>

**What it is:** A sound that runs across a scene change or turns into a similar one.

**When to use it:** Use it to join two places or times.

**Typical value:**

- **Rule of thumb:** let the sounds share pitch or rhythm, and overlap them for 0.5 to 2 s.

**Prompt phrase:**

```text
Bridge the scenes with sound: the whistle of the kettle turns into the whistle of the train,
cut in the middle of the tone.
```

**Neighboring words:** *J-cut* (the next sound comes early), *match cut* (the same with pictures), *segue* (a smooth passage)

<sub>[Example source](examples/sound.pairs)</sub>

## Plosive

<table>
<tr><th width="50%">✕ Bad: "P" hits the microphone like a fist</th><th width="50%">✓ Good: The air goes past it</th></tr>
<tr><td valign="top">

Microphone directly in front of the lips:

"**P**eter **P**iper" → *boom-eter boom-iper*

</td><td valign="top">

Microphone at the corner of the mouth, pointing at it from the side:

"Peter Piper" → clear, no boom

</td></tr>
</table>

**What it is:** A burst of air from P, B, and T that makes the microphone boom.

**When to use it:** Listen for it in every test recording.

**Typical value:**

- **Rule of thumb:** turn the microphone 30 to 45 degrees away from the mouth, and put a pop filter 5 to 10 cm in front. Cutting everything below about 80 Hz removes the rest.

**Prompt phrase:**

```text
Place the mic 30 degrees off the mouth axis with a pop filter, and add a high-pass filter at
80 Hz.
```

**Neighboring words:** *sibilance* (sharp S sounds), *pop filter* (the cloth screen), *high-pass filter* (removes low sounds)

<sub>[Example source](examples/sound.pairs)</sub>

## Dialogue first

<table>
<tr><th width="50%">✕ Bad: Music as loud as the voice</th><th width="50%">✓ Good: Numbers for each layer</th></tr>
<tr><td valign="top">

"Make the music a bit quieter, please. Or the voice louder?"

</td><td valign="top">

"Voice stays. Music from −14 to −30 dB while she talks, back to −18 dB in the pauses, 300 ms down, 800 ms up."

</td></tr>
</table>

**What it is:** Balancing a mix so that every word is clear, with everything else below it.

**When to use it:** Mix on small loudspeakers too. Most people listen on a phone.

**Typical value:**

- **Rule of thumb:** voice at about −12 dB peak, effects at −18 to −12 dB, and music 15 to 20 dB below the voice.

**Prompt phrase:**

```text
Mix for a phone speaker: voice always on top, music 18 dB below it, and a gentle dip at 2 to
4 kHz in the music.
```

**Neighboring words:** *ducking* (music goes down when someone talks), *loudness* (how loud it feels), *masking* (one sound hides another)

<sub>[Example source](examples/sound.pairs)</sub>

## ADR

<table>
<tr><th width="50%">✕ Bad: An airplane over the best line</th><th width="50%">✓ Good: Spoken again in the studio, in sync</th></tr>
<tr><td valign="top">

"I have never told anyone ✈✈✈✈✈✈ the lighthouse."

</td><td valign="top">

"I have never told anyone *(recorded again, same microphone, gulls underneath)* who really lit the lighthouse."

</td></tr>
</table>

**What it is:** Recording lines again later while the person watches themselves on the screen.

**When to use it:** Use it only if the original can't be saved. The original usually has more life.

**Typical value:**

- **Rule of thumb:** same microphone, same distance, three takes per line, with room tone underneath.

**Prompt phrase:**

```text
Replace line 14 with ADR: match her breath and speed, use the same lavalier, and put the
harbor room tone under it.
```

**Neighboring words:** *dubbing* (another language), *lip sync* (fits the mouth), *production sound* (recorded on the day)

<sub>[Example source](examples/sound.pairs)</sub>
<!-- pairs:end -->
