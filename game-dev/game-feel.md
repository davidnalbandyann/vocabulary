<!-- status: done -->
# Game feel

## Hit stop

![A sword hit on a slime. Bad: No pause: the sword passes through like air. Good: Hit stop: 0.15 s freeze sells the impact.](images/game-feel/hit-stop.gif)

**Look at:** the moment of contact. The right freezes with a flash of lines, so you feel the hit.

**What it is:** Freezing both fighters for a moment when a hit lands.

**When to use it:** Use it for swords, punches, and big impacts. Avoid it for rapid fire.

**Typical value:**

- **Rule of thumb:** light hits 0.03 to 0.06 seconds, heavy hits 0.1 to 0.15. Freeze the fighters, not particles or camera.

**Prompt phrase:**

```text
On a heavy hit, freeze attacker and target for 0.12 seconds, shake the target by 4 px, flash it white, then let it fly.
```

**Neighboring words:** *hit lag* (the fighting game name), *slow motion* (a longer, softer version), *impact frame* (one drawn frame of contact)

<sub>[Example source](examples/game_feel.py)</sub>

## Screen shake

![A cannon firing from a castle wall. Bad: Constant shaking: it hurts to look at. Good: Short kick that fades in a third of a second.](images/game-feel/screen-shake.gif)

**Look at:** the whole picture. The left never stops shaking, the right kicks once and calms down.

**What it is:** Moving the camera quickly and briefly to show force.

**When to use it:** Use it for explosions, heavy landings, and big hits. Give players a slider for it.

**Typical value:**

- **Sourced:** a well-known method stores a "trauma" value and shakes by its power, so small hits barely move ([Squirrel Eiserloh, GDC 2016](https://gdcvault.com/play/1023146/)).
- **Rule of thumb:** use 0.2 to 0.4 seconds with smooth noise, under 2% of screen width, plus a little rotation.

**Prompt phrase:**

```text
Shake with trauma squared: a cannon adds 0.6, it fades in 0.4 seconds, moves at most 12 px and 1 degree, using smooth noise.
```

**Neighboring words:** *trauma* (the stored strength), *Perlin noise* (smooth random movement), *kick* (one push in one direction)

<sub>[Example source](examples/game_feel.py)</sub>

## Camera smoothing

![A hero who runs, stops, and turns. Bad: Camera locked: the whole world jerks. Good: Camera trails softly, then settles.](images/game-feel/camera-smoothing.gif)

**Look at:** the background when the hero stops and turns.

**What it is:** A camera that follows with a small delay instead of being fixed to the player.

**When to use it:** Use it for nearly all following cameras. Too much delay hides what is ahead.

**Typical value:**

- **Sourced:** Itay Keren's guide has a whole part on smoothing cameras in side-scrollers ([Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)).
- **Rule of thumb:** catch up about 90% within 0.2 to 0.4 seconds, using a formula that doesn't depend on frame rate.

**Prompt phrase:**

```text
Smooth the camera with x += (target - x) * (1 - exp(-7 * dt)), and let the player move 40 px before the camera starts.
```

**Neighboring words:** *dead zone* (an area where the camera doesn't move), *critically damped spring* (follows without overshooting), *lerp* (moving part of the way each step)

<sub>[Example source](examples/game_feel.py)</sub>

## Camera look-ahead

![A hero running toward a pit. Bad: Centered: the spikes show up too late. Good: Look-ahead: more space in front of the hero.](images/game-feel/camera-look-ahead.gif)

**Look at:** when the spikes come into view.

**What it is:** Moving the camera in the direction of travel, so the player sees more of what is coming.

**When to use it:** Use it for fast side-scrollers, racing, and shooters.

**Typical value:**

- **Rule of thumb:** shift by 15 to 25% of the screen and take 0.5 to 1 second to change sides.

**Prompt phrase:**

```text
Shift the camera 20% of the screen ahead of the hero while running, over 0.7 seconds, and wait 0.3 seconds before changing direction.
```

**Neighboring words:** *lead* (another name), *framing* (where the hero sits in the picture), *aim offset camera* (shifting toward the aim point)

<sub>[Example source](examples/game_feel.py)</sub>

## Coyote time

![Pressing jump just after leaving a ledge. Bad: Late by 0.05 s: the jump is ignored. Good: Coyote time: a jump in the first 0.1 s counts.](images/game-feel/coyote-time.gif)

**Look at:** the jump after the edge. The key is pressed just too late on both sides.

**What it is:** A short moment after leaving a ledge in which you can still jump.

**When to use it:** Use it in every game with jumping. Players feel it as fairness and don't notice it.

**Typical value:**

- **Sourced:** Celeste's designer lists it first among the game's forgiving rules ([Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/)).
- **Rule of thumb:** use 0.07 to 0.12 seconds, or 4 to 7 frames at 60 fps.

**Prompt phrase:**

```text
Allow a jump up to 0.1 seconds after leaving the ground, but not after a jump has already been made.
```

**Neighboring words:** *grace period* (any short extra chance), *ledge forgiveness* (another name), *jump buffering* (the same help before landing)

<sub>[Example source](examples/game_feel.py)</sub>

## Jump buffering

![Pressing jump just before landing. Bad: Early by 0.1 s: the press is lost. Good: Buffered: the jump fires on touchdown.](images/game-feel/jump-buffering.gif)

**Look at:** the landing. The key is pressed a moment too early on both sides.

**What it is:** Remembering a button pressed slightly too early and using it as soon as possible.

**When to use it:** Use it for jumps, attacks, and dodges.

**Typical value:**

- **Sourced:** in Celeste, holding jump shortly before landing makes you jump on the exact frame you land ([Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/)).
- **Rule of thumb:** 0.1 to 0.15 seconds for jumps, up to 0.3 for attack chains.

**Prompt phrase:**

```text
Buffer the jump button for 0.12 seconds and attack inputs for 0.25 seconds. Use the newest one and clear it after use.
```

**Neighboring words:** *input queue* (several remembered presses), *input window* (when a press counts), *combo* (a chain of attacks)

<sub>[Example source](examples/game_feel.py)</sub>

## Variable jump height

![A quick tap and a long press. Bad: Tap and hold give the same tall jump. Good: Tap: a hop. Hold: a full leap.](images/game-feel/variable-jump-height.png)

**Look at:** the tap and the long press. On the right they give two different jumps.

**What it is:** A jump that is low after a tap and high when you hold the button.

**When to use it:** Use it in platform games. Skip it when all jumps must be equal, as in puzzle games.

**Typical value:**

- **Rule of thumb:** when the button is released on the way up, cut the upward speed to 40 to 50%.

**Prompt phrase:**

```text
When jump is released while rising, cut upward speed to 45%. A tap gives 1 block of height and a full press gives 3.5.
```

**Neighboring words:** *jump cut* (ending the rise early), *minimum jump* (the lowest possible), *apex* (the highest point)

<sub>[Example source](examples/game_feel.py)</sub>

## Fall gravity

![Height of one jump over time. Bad: Same gravity up and down: a floaty moon jump. Good: Falls 1.8x faster: quick, heavy landing.](images/game-feel/fall-gravity.png)

**Look at:** the second half of the arc. On the right it is steeper.

**What it is:** Stronger gravity on the way down than on the way up.

**When to use it:** Use it to make jumps feel quick and precise. Leave it out for floating or space games.

**Typical value:**

- **Sourced:** a GDC 2016 talk by Kyle Pittman builds jumps from height and distance, with separate gravity for rising and falling ([Building a Better Jump](https://gdcvault.com/play/1023148/)).
- **Rule of thumb:** use 1.5 to 2 times the gravity when falling, half gravity at the top, and a maximum fall speed.

**Prompt phrase:**

```text
Reach 3.5 blocks in 0.42 seconds, fall with 1.8 times the gravity, use half gravity near the top, and cap fall speed at 18 blocks per second.
```

**Neighboring words:** *hang time* (the slow moment at the top), *terminal velocity* (the fastest fall), *floaty* (falls too slowly)

<sub>[Example source](examples/game_feel.py)</sub>

## Corner correction

![Jumping beside a block, 4 pixels off. Bad: Head clips the corner: the jump dies. Good: Nudged 4 px sideways: the jump continues.](images/game-feel/corner-correction.png)

**Look at:** the head and the block's corner. The right is moved a little to the side.

**What it is:** Pushing the player slightly sideways when only the edge of the head hits a block.

**When to use it:** Use it for jumps and dashes in platform games.

**Typical value:**

- **Sourced:** Celeste moves you around a corner when your head just clips it ([Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/)).
- **Rule of thumb:** correct up to about 25 to 30% of the character's width.

**Prompt phrase:**

```text
If the head hits a corner by 4 px or less while rising, move the player sideways past it and keep the upward speed.
```

**Neighboring words:** *hitbox* (the area that counts as the character), *ledge pop* (lifting a dash onto a ledge), *forgiving collision* (rules that favor the player)

<sub>[Example source](examples/game_feel.py)</sub>

## Animation canceling

![Dodging while an attack is still playing. Bad: Locked in: dodge waits for the full swing. Good: Cancel window: dodge starts right after the hit.](images/game-feel/animation-canceling.png)

**Look at:** when the dodge begins. The right starts it during the recovery.

**What it is:** Letting a new action cut off the end of the current animation.

**When to use it:** Use it for dodges, blocks, and combos. Heavy weapons can keep a longer lock.

**Typical value:**

- **Rule of thumb:** allow it right after the hit frames. Never cancel the wind-up for free, or attacks lose their risk.

**Prompt phrase:**

```text
Let dodge and block cancel any attack after its hit frames. Moving can cancel only the last 30% of the recovery.
```

**Neighboring words:** *wind-up* (before the hit), *active frames* (when the hit counts), *recovery* (after the hit)

<sub>[Example source](examples/game_feel.py)</sub>

## Juice

![A hero picks up a coin. Bad: The coin disappears and a number changes. Good: Pop, sparkle, rising +10, and a counter bump.](images/game-feel/juice.gif)

**Look at:** the coin. The right pops, sparkles, and bumps the counter.

**What it is:** Many small reactions of sound, movement, and light to one simple action.

**When to use it:** Use it for actions the player repeats often. Keep the strongest reactions for rare moments.

**Typical value:**

- **Sourced:** the idea is best known from the talk Juice It or Lose It ([Jonasson and Purho, GDC Europe 2012](https://gdcvault.com/play/1016487/)).
- **Rule of thumb:** give a small action 2 or 3 reactions within 0.1 seconds, and a big one 5 or 6.

**Prompt phrase:**

```text
On coin pickup: scale pop, 8 sparkles, a rising +10, a counter bump of 35%, and a sound that rises in pitch with each coin in a row.
```

**Neighboring words:** *feedback* (any answer to an action), *polish* (a vague word for this, so name the reactions), *reward* (what the player gains)

<sub>[Example source](examples/game_feel.py)</sub>

## Haptics

![Controller vibration during a sword fight. Bad: One buzz for all: the hand stops noticing. Good: Each event has its own strength and length.](images/game-feel/haptics.png)

**Look at:** the four waves. On the right each event has its own shape.

**What it is:** Vibration designed as carefully as sound.

**When to use it:** Use it to support hits, engines, and warnings. Always let players turn it off.

**Typical value:**

- **Rule of thumb:** taps 10 to 30 ms, hits 80 to 150 ms with a fast fade, and nothing that runs all the time.

**Prompt phrase:**

```text
Design rumble per event: footstep 15 ms at 15%, parry two sharp taps, heavy hit 140 ms fading, low health a soft heartbeat.
```

**Neighboring words:** *rumble* (the simple old kind), *low and high frequency motors* (strong and fine shaking), *adaptive trigger* (a trigger that pushes back)

<sub>[Example source](examples/game_feel.py)</sub>

## Input latency

![From button press to picture, 60 fps. Bad: Queue of 3 frames: the jump shows after 117 ms. Good: No queue, late input: the jump shows after 50 ms.](images/game-feel/input-latency.png)

**Look at:** the total time from press to picture.

**What it is:** The delay between pressing a button and seeing the result.

**When to use it:** Measure it in action, rhythm, and shooting games.

**Typical value:**

- **Sourced:** Godot notes that it can be reduced but not removed ([Godot, Jitter, stutter and input lag](https://docs.godotengine.org/en/stable/tutorials/rendering/jitter_stutter.html)).
- **Rule of thumb:** aim for under 100 ms in total, and under 50 ms for shooters. Read input as late in the frame as possible.

**Prompt phrase:**

```text
Get button-to-picture time under 60 ms: read input just before the game logic, keep one frame in the queue, and start animations on frame 1.
```

**Neighboring words:** *render queue* (frames waiting to be drawn), *V-sync* (waiting for the screen), *polling rate* (how often the controller is read)

<sub>[Example source](examples/game_feel.py)</sub>

## Knockback

![A slime takes three hits. Bad: It stands still: no sign that hits land. Good: Each hit pushes it back, the third the most.](images/game-feel/knockback.gif)

**Look at:** the slime after each hit.

**What it is:** Pushing a target away when it is hit.

**When to use it:** Use it to show power and to give fighters room. Bosses should resist it.

**Typical value:**

- **Rule of thumb:** light hits 0.3 to 0.5 body widths, the last hit of a combo 1.5 to 3. Fast at first, then slowing.

**Prompt phrase:**

```text
Hits 1 and 2 push 0.4 m, and hit 3 launches the target 1.5 m with a small arc. Speed fades out over 0.25 seconds.
```

**Neighboring words:** *hit stun* (when the target can't act), *launcher* (a hit that throws upward), *super armor* (not being pushed)

<sub>[Example source](examples/game_feel.py)</sub>

## Aim assist

![Aiming a bow with a thumbstick. Bad: Raw stick: the arrow misses by a hair. Good: Assist: a small cone pulls the shot onto target.](images/game-feel/aim-assist.png)

**Look at:** the arrow and the target. Both sides aim at the same spot.

**What it is:** Quiet help that bends aim or shots toward a target near the crosshair.

**When to use it:** Use it for controllers and touch. Leave it out for a mouse and in competition with mixed input.

**Typical value:**

- **Rule of thumb:** help inside a cone of 2 to 5°, slow the stick by 30 to 50% over targets, and fade out with distance.

**Prompt phrase:**

```text
On controllers, slow the stick by 40% over enemies and bend shots up to 3 degrees. Off for mouse, with a strength slider.
```

**Neighboring words:** *aim friction* (slowing over a target), *magnetism* (pulling the aim), *bullet magnetism* (bending the shot)

<sub>[Example source](examples/game_feel.py)</sub>

## Attack telegraph

![A giant about to strike. Bad: No warning: the club just lands. Good: Raise, flash, and marked ground, then the hit.](images/game-feel/attack-telegraph.gif)

**Look at:** the giant before the strike. The right raises the club, flashes, and marks the ground.

**What it is:** A clear sign that shows an attack is coming and where it will land.

**When to use it:** Use it for every enemy attack that can hurt a lot.

**Typical value:**

- **Rule of thumb:** 0.4 to 0.6 seconds for normal attacks, 0.8 to 1.2 for heavy ones. Player reaction takes about 0.25 seconds.

**Prompt phrase:**

```text
The club slam has a 0.8 second wind-up, a red mark on the ground, and a flash with a sound 0.25 seconds before the hit.
```

**Neighboring words:** *wind-up* (the raising movement), *tell* (any hint), *danger zone* (the marked area)

<sub>[Example source](examples/game_feel.py)</sub>

## Acceleration curve

![Speed of a hero after pushing the stick. Bad: Takes 0.8 s to reach full speed: on ice. Good: Full speed in 0.1 s, stops in 0.07 s.](images/game-feel/acceleration-curve.png)

**Look at:** the start and the end of the green line. Both are steep.

**What it is:** How quickly a character reaches full speed and stops again.

**When to use it:** Set it for every character. Quick curves feel exact, slow ones feel heavy or slippery.

**Typical value:**

- **Rule of thumb:** precise platform games 0.05 to 0.1 seconds up and down, vehicles 1 second or more, ice 3 to 5 times slower.

**Prompt phrase:**

```text
Reach full speed in 0.1 seconds and stop in 0.07. When turning around, brake at double strength. In the air use 60% control.
```

**Neighboring words:** *turn boost* (stronger braking when reversing), *air control* (steering while jumping), *slippery* (stops too slowly)

<sub>[Example source](examples/game_feel.py)</sub>

## Stick dead zone

![A worn thumbstick, nobody touching it. Bad: No dead zone: the hero drifts on its own. Good: Dead zone 0.15: small noise is ignored.](images/game-feel/stick-dead-zone.png)

**Look at:** the yellow dots. They sit inside the green circle and are ignored.

**What it is:** A small area around the center of a thumbstick that counts as zero.

**When to use it:** Use it for every analog stick, since old sticks rarely rest at the exact center.

**Typical value:**

- **Sourced:** Godot recommends a circular dead zone over separate ones for each axis ([Godot, Controllers](https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html)).
- **Rule of thumb:** 0.1 to 0.2 inside, and count 0.95 as full. Rescale the rest, so movement starts softly from zero.

**Prompt phrase:**

```text
Use a circular dead zone of 0.15, rescale 0.15 to 0.95 into 0 to 1, and let players change it in the settings.
```

**Neighboring words:** *drift* (movement without touch), *response curve* (how the stick turns into speed), *outer dead zone* (the area near the rim)

<sub>[Example source](examples/game_feel.py)</sub>
