<!-- status: done -->
# Audio

## Spatial audio

![A wolf growls to your right, seen from above. Bad: Mono: equal in both ears, it could be anywhere. Good: 3D sound: louder and earlier in the right ear.](images/audio/spatial-audio.png)

**Look at:** the two bars. On the right the ear closer to the wolf gets more sound.

**What it is:** Sound placed at a point in the world, so you hear its direction and distance.

**When to use it:** Use it for anything with a position. Keep music and the narrator plain stereo.

**Typical value:**

- **Sourced:** Steam Audio places a source by applying head-based filters to it ([Steam Audio, Unity guide](https://valvesoftware.github.io/steam-audio/doc/unity/guide.html)).
- **Rule of thumb:** use mono files for 3D sources. Widen the sound when the source is near, so it doesn't jump between ears.

**Prompt phrase:**

```text
Place the wolf's growl as a mono 3D source, with full volume up to 2 m, direction filters,
and a wider spread within 3 m.
```

**Neighboring words:** *panning* (moving sound left and right), *listener* (the ears, usually at the camera), *spread* (how wide a source sounds)

<sub>[Example source](examples/audio.py)</sub>

## HRTF

![A sound behind you, on headphones. Bad: Volume panning: front and back sound the same. Good: HRTF: ear shape filters tell front from back.](images/audio/hrtf.png)

**Look at:** the curves for front and behind. On the right they differ, so the ear can tell.

**What it is:** Filters that copy how your head and ears change a sound from each direction.

**When to use it:** Use it for headphones and VR. Turn it off for loudspeakers.

**Typical value:**

- **Sourced:** Steam Audio can load custom HRTFs from SOFA files ([Steam Audio, Unity guide](https://valvesoftware.github.io/steam-audio/doc/unity/guide.html)).
- **Rule of thumb:** use it for the 8 to 16 most important sounds. The rest can be panned.

**Prompt phrase:**

```text
Use HRTF for footsteps, voices, and shots when headphones are on. Use plain panning for
loudspeakers, with a setting to choose.
```

**Neighboring words:** *binaural* (sound made for two ears), *SOFA* (a file format for HRTFs), *externalization* (hearing sound outside your head)

<sub>[Example source](examples/audio.py)</sub>

## Sound occlusion

![A band playing in the next room. Bad: Wall ignored: as clear as in the same room. Good: Occluded: quieter, and the high notes are gone.](images/audio/sound-occlusion.png)

**Look at:** the right end of the bars. Behind the wall the high notes are gone.

**What it is:** Making a sound quieter and duller when something solid fully blocks it.

**When to use it:** Use it for walls, closed doors, and floors.

**Typical value:**

- **Sourced:** Steam Audio also models a partly hidden source and sound passing through the wall ([Steamworks, Steam Audio](https://partner.steamgames.com/doc/features/steam_audio)).
- **Rule of thumb:** a wooden door: -6 dB and a low-pass at about 2 kHz. A stone wall: -15 to -20 dB at about 500 Hz. Fade over 0.2 seconds.

**Prompt phrase:**

```text
Occlude the band behind the stone wall: -16 dB and a 600 Hz low-pass. When the door opens,
fade to clear over 0.3 seconds.
```

**Neighboring words:** *low-pass filter* (lets only low notes through), *transmission* (sound going through a wall), *portal* (an opening sound travels through)

<sub>[Example source](examples/audio.py)</sub>

## Sound obstruction

![A guard talks behind a pillar in your room. Bad: Treated as a full wall: everything is muffled. Good: Obstructed: direct path dull, echoes still clear.](images/audio/sound-obstruction.png)

**Look at:** the green lines. The echo still reaches you around the pillar.

**What it is:** Dulling only the direct sound when an object stands between you and it in the same room.

**When to use it:** Use it for pillars, crates, and vehicles. For a separate room use occlusion.

**Typical value:**

- **Rule of thumb:** direct path -3 to -6 dB with a gentle low-pass. Leave the room's echo unchanged.

**Prompt phrase:**

```text
When a pillar blocks the guard's voice, lower only the direct sound by 5 dB with a 3 kHz
low-pass, and leave the reverb as it is.
```

**Neighboring words:** *occlusion* (direct sound and echo are both blocked), *diffraction* (sound bending around corners), *dry and wet* (direct sound and echo)

<sub>[Example source](examples/audio.py)</sub>

## Distance attenuation

![A waterfall heard from 1 to 50 meters away. Bad: Straight line: loud too long, then it cuts off. Good: Halves with each doubling, then a gentle fade.](images/audio/distance-attenuation.png)

**Look at:** the two curves. The right drops fast near the source and slowly far away.

**What it is:** How a sound gets quieter as you move away from it.

**When to use it:** Set it for every 3D sound. Give important sounds a longer reach than real life.

**Typical value:**

- **Sourced:** in decibels, every 6 dB doubles or halves the amplitude ([Godot, Audio buses](https://docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html)).
- **Rule of thumb:** -6 dB for each doubling of distance, from a full-volume radius of 1 to 3 m, fading to zero at the far limit.

**Prompt phrase:**

```text
Give the waterfall full volume within 4 m, -6 dB per doubling, a fade to silence between 40
and 60 m, and less treble far away.
```

**Neighboring words:** *inverse square law* (the physics behind it), *rolloff* (the shape of the curve), *air absorption* (high notes fading over distance)

<sub>[Example source](examples/audio.py)</sub>

## Reverb zone

![One hand clap in three places. Bad: Same echo in a closet, a yard, and a cave. Good: Each place has its own length and strength.](images/audio/reverb-zone.png)

**Look at:** the tails after the clap. On the right each place has its own.

**What it is:** An area that gives its own echo to every sound inside it.

**When to use it:** Use it for each kind of place: hall, cave, forest, small room.

**Typical value:**

- **Sourced:** Godot can send sounds inside an area to that area's reverb bus ([Godot, Audio streams](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html)).
- **Rule of thumb:** closet 0.2 seconds, living room 0.4 to 0.6, large hall 2 to 3, cathedral 5 or more. Blend over 1 to 2 m at doors.

**Prompt phrase:**

```text
Create reverb zones: hut 0.4 s, yard 0.3 s and very faint, cave 3 s with 40 ms before the
first echo. Cross-fade over 1 second.
```

**Neighboring words:** *RT60* (the time until an echo drops by 60 dB), *pre-delay* (the gap before it starts), *send* (how much sound goes into the reverb)

<sub>[Example source](examples/audio.py)</sub>

## Convolution reverb

![A bell in a cathedral. Bad: Simple echoes: a few equal copies, metallic. Good: Convolution: a recording of the real room.](images/audio/convolution-reverb.png)

**Look at:** the echo of one clap. The right is dense, like a real building.

**What it is:** Reverb made from a recording of how a real place answers a short sound.

**When to use it:** Use it for a few main places. It costs more than a calculated reverb.

**Typical value:**

- **Sourced:** Steam Audio offers convolution, parametric, and hybrid reverb ([Steam Audio, Reverb](https://valvesoftware.github.io/steam-audio/doc/unity/reverb.html)).
- **Rule of thumb:** shorten recordings to 1 to 3 seconds, and calculate the late tail for longer ones.

**Prompt phrase:**

```text
Use a convolution reverb with a cathedral impulse response, cut at 2.5 seconds, with a cheap
calculated tail after that.
```

**Neighboring words:** *impulse response* (the recording of the room), *parametric reverb* (made by formulas), *early reflections* (the first clear echoes)

<sub>[Example source](examples/audio.py)</sub>

## Ambisonics

![You turn your head left in a recorded forest. Bad: Stereo bed: the stream turns with your head. Good: Ambisonics: the stream stays where it is.](images/audio/ambisonics.png)

**Look at:** the stream after turning. On the right it stays in its real place.

**What it is:** Sound recorded from all directions at once, which can turn with your view.

**When to use it:** Use it for background sounds in VR and first-person games.

**Typical value:**

- **Sourced:** Steam Audio can rotate these clips to match where the listener looks ([Steam Audio, Ambisonic Source](https://valvesoftware.github.io/steam-audio/doc/unity/ambisonic-source.html)).
- **Rule of thumb:** first order (4 channels) is enough for wind and forest. Third order (16 channels) gives clearer directions.

**Prompt phrase:**

```text
Play a first-order ambisonic forest bed that stays fixed to the world as the player turns,
and add single birds as 3D sources.
```

**Neighboring words:** *sound field* (all sound around one point), *order* (how exact the directions are), *bed* (a quiet constant background)

<sub>[Example source](examples/audio.py)</sub>

## Procedural audio

![Engine sound while the car speeds up. Bad: One loop: the same hum at every speed. Good: Built live: pitch and load follow the engine.](images/audio/procedural-audio.png)

**Look at:** the lines of the engine sound. On the right they rise and fall with the speed.

**What it is:** Sound calculated while the game runs instead of played from a file.

**When to use it:** Use it for engines, wind, rain, and machines that change all the time. Record voices and unique sounds.

**Typical value:**

- **Rule of thumb:** give it 2 to 4 inputs from the game, such as engine speed and load, updated every frame and smoothed over 20 to 50 ms.

**Prompt phrase:**

```text
Build the engine sound live from 10 harmonics of the firing rate. Engine speed sets the
pitch, load sets the roughness, and changes are smoothed over 30 ms.
```

**Neighboring words:** *synthesis* (making sound from formulas), *granular synthesis* (building sound from tiny slices), *harmonic* (a multiple of the base pitch)

<sub>[Example source](examples/audio.py)</sub>

## Adaptive music

![Music while sneaking, then fighting. Bad: One track for all: calm music during the fight. Good: Layers join as danger rises, then drop out.](images/audio/adaptive-music.png)

**Look at:** the layers. On the right they enter with danger and leave after it.

**What it is:** Music that changes with what happens in the game.

**When to use it:** Use it where calm and danger mix. Fixed scenes can use fixed music.

**Typical value:**

- **Rule of thumb:** use 3 to 5 layers recorded at one tempo. Fade in over 1 to 2 seconds and out over 4 to 8, so it doesn't jump back and forth.

**Prompt phrase:**

```text
Score exploration and combat with 4 synced layers: strings always, bass at 30% danger, drums
at 50%, brass at 80%. Hold each for at least 8 seconds.
```

**Neighboring words:** *vertical layering* (adding tracks on top), *horizontal sequencing* (changing sections), *stinger* (a short musical accent)

<sub>[Example source](examples/audio.py)</sub>

## Beat-synced transition

![Switching from exploring to boss music. Bad: Cut at once: the beat stumbles mid-bar. Good: Waits for the next bar, with a drum fill.](images/audio/beat-synced-transition.png)

**Look at:** the beat markers. On the right the new music starts on a strong line.

**What it is:** Waiting for a musical point, such as the next bar, before changing the music.

**When to use it:** Use it for every change of music. Only sudden shocks should cut at once.

**Typical value:**

- **Rule of thumb:** wait for the next bar (about 2 seconds at 120 beats per minute), or the next beat when it is urgent. Cover the wait with a sound effect.

**Prompt phrase:**

```text
When the boss appears, play a cymbal at once, change to the boss theme on the next bar, and
fill the gap with a 1-beat drum fill.
```

**Neighboring words:** *bar* (a group of beats, often 4), *tempo* (beats per minute), *exit cue* (the point where music may end)

<sub>[Example source](examples/audio.py)</sub>

## Ducking

![A captain shouts orders during a battle. Bad: All at full volume: the words are buried. Good: Music and guns dip 9 dB while the captain speaks.](images/audio/ducking.png)

**Look at:** the music and guns under the voice. The right leaves room for the words.

**What it is:** Lowering some sounds for a moment so a more important one can be heard.

**When to use it:** Use it for speech over music, and for a loud blast over everything else.

**Typical value:**

- **Sourced:** Godot does it with a sidechained compressor, and calls it very common in games ([Godot, Audio effects](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html)).
- **Rule of thumb:** lower music by 6 to 9 dB within 0.1 seconds and bring it back over 0.5 to 1 second.

**Prompt phrase:**

```text
Duck music by 8 dB and effects by 5 dB during speech, in 0.08 seconds and out over 0.7.
Never duck enemy warning sounds.
```

**Neighboring words:** *sidechain* (one sound controlling another's volume), *mix snapshot* (a saved set of volumes), *priority* (what must always be heard)

<sub>[Example source](examples/audio.py)</sub>

## Footstep surface detection

![Walking from grass over planks to gravel. Bad: One step sound for every floor. Good: Each floor picks its own step sounds.](images/audio/footstep-surface-detection.png)

**Look at:** the three step sounds. On the right they fit the floor.

**What it is:** Checking what is under the foot and playing the matching step sound.

**When to use it:** Use it for players and enemies. In stealth games it also tells how loud a step is.

**Typical value:**

- **Rule of thumb:** use 6 to 8 surfaces with 5 to 10 recordings each, started by the animation when the foot lands.

**Prompt phrase:**

```text
On each foot contact event, trace down, read the surface, and play one of 8 matching steps.
Volume follows speed.
```

**Neighboring words:** *animation event* (a marker that triggers something), *foley* (recorded everyday sounds), *physical material* (the label on a surface)

<sub>[Example source](examples/audio.py)</sub>

## Sound variation

![Eight steps on a stone floor. Bad: The same file 8 times: sounds like a machine. Good: 5 recordings, small pitch and volume changes.](images/audio/sound-variation.png)

**Look at:** the shapes and labels. On the right no two neighbors are the same.

**What it is:** Changing a repeated sound a little each time, so it doesn't sound like a machine.

**When to use it:** Use it for steps, shots, hits, and interface clicks.

**Typical value:**

- **Sourced:** Godot's randomizer picks a file and shifts its pitch and volume ([Godot, Audio streams](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html)).
- **Rule of thumb:** use 5 or more recordings, pitch ±3 to 6%, volume ±1 to 2 dB, and never the same file twice in a row.

**Prompt phrase:**

```text
Use 6 recordings per surface, random pitch within 5%, volume within 2 dB, and no direct
repeats.
```

**Neighboring words:** *machine-gun effect* (the unnatural repetition), *round robin* (playing files in turn), *pitch shift* (making it higher or lower)

<sub>[Example source](examples/audio.py)</sub>

## Doppler effect

![A motorcycle passes at 100 km per hour. Bad: Fixed pitch: it only gets louder and quieter. Good: Doppler: high while coming, low while leaving.](images/audio/doppler-effect.png)

**Look at:** the pitch line as the motorcycle passes.

**What it is:** A sound that is higher while it comes toward you and lower while it moves away.

**When to use it:** Use it for cars, arrows, and aircraft. Leave it off for music and speech.

**Typical value:**

- **Rule of thumb:** a car at 100 km/h goes up about 9% and down about 7%. Limit extreme values, and smooth the speed used.

**Prompt phrase:**

```text
Apply Doppler to vehicles and arrows at 100% strength, limited to 0.7 to 1.4 times pitch,
using speeds smoothed over 0.1 seconds.
```

**Neighboring words:** *speed of sound* (about 343 m per second), *flyby* (the sound of something passing), *relative speed* (how fast you approach each other)

<sub>[Example source](examples/audio.py)</sub>

## Ambient soundscape

![One minute in a harbor town. Bad: One 10 s loop: the same gull every 10 seconds. Good: A quiet bed plus single sounds at random times.](images/audio/ambient-soundscape.png)

**Look at:** the rows. The left repeats every 10 seconds, the right never does.

**What it is:** A quiet constant background with single sounds that appear now and then.

**When to use it:** Use it in every place. Change it with time of day, weather, and danger.

**Typical value:**

- **Rule of thumb:** one bed of 60 to 120 seconds at low volume, plus 4 to 8 kinds of single sounds every 5 to 30 seconds.

**Prompt phrase:**

```text
Harbor: a 90 second wave bed at -30 dB, gulls every 8 to 20 seconds, ropes every 5 to 15,
and a bell every 60 to 120, placed around the player.
```

**Neighboring words:** *one-shot* (a sound played once), *room tone* (the quiet sound of a place), *loop* (a sound that repeats)

<sub>[Example source](examples/audio.py)</sub>

## Voice limiting

![40 arrows land within one second. Bad: All 40 play: a distorted wall of noise. Good: Nearest 6 play: clear, separate hits.](images/audio/voice-limiting.png)

**Look at:** the green circles. Only the nearest arrows make a sound.

**What it is:** Setting how many sounds may play at once, and which ones win.

**When to use it:** Use it for crowds, arrows, and explosions.

**Typical value:**

- **Rule of thumb:** 32 to 64 sounds in total on phones and 64 to 128 on computers. For one kind of sound, 4 to 8.

**Prompt phrase:**

```text
Allow at most 6 arrow impacts at once. Keep the nearest and loudest, fade the others out in
30 ms, and never drop speech.
```

**Neighboring words:** *voice stealing* (a new sound replaces an old one), *virtual voice* (a sound that keeps time silently), *clipping* (distortion when it is too loud)

<sub>[Example source](examples/audio.py)</sub>

## Loudness target

![Four sounds in one game. Bad: No target: players reach for the volume knob. Good: Mixed to a target: steady talk, blasts stand out.](images/audio/loudness-target.png)

**Look at:** the green band. On the right all talk sits at one level, and the blast rises above it.

**What it is:** One agreed overall volume for the game, so players don't have to reach for the remote.

**When to use it:** Set it early, and measure over 30 minutes of normal play.

**Typical value:**

- **Sourced:** Audiokinetic gives PlayStation's advice as -24 LUFS, plus or minus 2, over at least 30 minutes ([Mastering a Game with Wwise](https://audiokinetic.com/en/mastering-a-game-with-wwise-part1)).
- **Rule of thumb:** for phones and handhelds use -16 to -18 LUFS. Keep peaks below -1 dBTP.

**Prompt phrase:**

```text
Mix to -24 LUFS over 30 minutes of play with peaks below -1 dBTP. Offer a night mode with a
smaller range.
```

**Neighboring words:** *LUFS* (a unit for loudness as people hear it), *true peak* (the real highest point), *dynamic range* (quiet compared with loud)

<sub>[Example source](examples/audio.py)</sub>
