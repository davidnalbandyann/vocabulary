<!-- status: done -->
# Effects

## Shutter angle

![A race car crosses a desert road. Bad: every frame is perfectly sharp and the car appears to jump. Good: each frame has directional blur and the car flows.](images/effects/shutter-angle.gif)

**Look at:** the eighth-speed replay. Every sharp frame on the left is a separate jump; the smears on the right nearly join up.

**What it is:** How long the camera collects light during each frame, which sets how much moving things smear.

**When to use it:** Ask for it when fast movement looks cheap, jittery, or like a video game. Go below 90° for harsh, nervous action. Leave it off for interface motion, where text must stay sharp.

**Typical value:**

- **Sourced:** Remotion's `CameraMotionBlur` defaults to 180° with 10 samples per frame ([Remotion](https://www.remotion.dev/docs/motion-blur/camera-motion-blur)).
- **Rule of thumb:** 180° looks like film, 45° to 90° looks harsh, and 360° looks dreamy. Exposure time is angle ÷ 360 ÷ frame rate, so 180° at 25 fps is 1/50 of a second.

**Prompt phrase:**

```text
Render the car pass at 25fps with a 180-degree shutter: true per-frame motion blur along the direction of travel, and rotational blur on the wheels. The background stays sharp because the camera is locked off.
```

**Neighboring words:** *strobing* (visible jumps between sharp frames), *smear frame* (a hand-drawn stretch that fakes blur), *locked off* (a camera that doesn't move)

<sub>[Example source](examples/effects/shutter-angle.tsx)</sub>

## Curl noise

![Glowing smoke trails behind an incense label. Bad: the trails run into a few points and disappear. Good: the trails keep swirling and stay spread out.](images/effects/curl-noise.gif)

**Look at:** how much of the frame is still filled at the end of the loop. On the left the smoke has drained away.

**What it is:** A flow made by turning random noise sideways, so particles swirl around like fluid and never pile up.

**When to use it:** Use it for smoke, ink, dust, aurora, and flowing line art when a full fluid simulation is too slow.

**Typical value:**

- **Sourced:** the method takes the curl of a noise field, which gives a flow with no points where particles collect or spread from ([Bridson and others, 2007](https://history.siggraph.org/?p=115355)).
- **Rule of thumb:** mix one large slow noise with one smaller, weaker one. A single size looks like wallpaper.

**Prompt phrase:**

```text
Drive 400 particles with 2D curl noise: large swirls about 240 px wide plus weaker 90 px detail, drifting slowly over time. Draw each with a tapering trail. It should read as incense smoke, with no clumps.
```

**Neighboring words:** *flow field* (a grid of directions to follow), *advection* (being carried by a flow), *domain warping* (bending noise with more noise)

<sub>[Example source](examples/effects/curl-noise.tsx)</sub>

<!-- pairs:start -->
## Particle burst

![The last task of the day is done. Bad: All dots fly equally far: a wheel. Good: Mixed speeds, drag, and gravity.](images/effects/particle-burst.gif)

**Look at:** the paths of the pieces.

**What it is:** Many small pieces fly out from one point and slow down.

**When to use it:** Use it for one rare, happy moment, such as a finished goal. Every day it becomes annoying.

**Typical value:**

- **Rule of thumb:** 20 to 60 pieces, 600 to 1,200 ms, speeds varied by at least 50%, with drag and gravity.

**Prompt phrase:**

```text
Burst 40 confetti pieces from the button with random speed, spin, and size, strong air drag, then gravity, gone in 1.2 s.
```

**Neighboring words:** *emitter* (where particles start), *drag* (slowing by air), *lifetime* (how long a piece lives)

<sub>[Example source](examples/effects.pairs)</sub>

## Trim path

![A bike tour on a map. Bad: The line fades in as a whole. Good: The line draws itself from A to B.](images/effects/trim-path.gif)

**Look at:** the end of the line.

**What it is:** Drawing a line bit by bit along its own course.

**When to use it:** Use it for routes, signatures, underlines, and line icons.

**Typical value:**

- **Sourced:** in SVG it's done with stroke-dasharray and stroke-dashoffset ([MDN, stroke-dashoffset](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-dashoffset)).
- **Rule of thumb:** 600 to 1,500 ms with ease-in-out. A moving dot at the end helps the eye.

**Prompt phrase:**

```text
Draw the route from start to finish in 1.4 s by animating the stroke, with a dot running at its tip.
```

**Neighboring words:** *stroke animation* (another name), *line drawing* (the effect), *mask reveal* (for filled shapes)

<sub>[Example source](examples/effects.pairs)</sub>

## Echo trail

![A koi turns quickly. Bad: A fast fish: did it move?. Good: Fading copies show the path.](images/effects/echo-trail.gif)

**Look at:** the pale copies behind the fish.

**What it is:** Older pictures of a moving thing stay visible for a moment and fade.

**When to use it:** Use it for speed, magic, dreams, and dance.

**Typical value:**

- **Rule of thumb:** 4 to 8 copies, 2 to 3 frames apart, each at about 60 to 70% of the opacity of the one before.

**Prompt phrase:**

```text
Leave 7 fading echoes behind the fish, one every 2 frames, each 35% weaker and slightly bluer.
```

**Neighboring words:** *afterimage* (what the eye does itself), *onion skin* (the drawing tool's version), *motion trail* (a drawn line)

<sub>[Example source](examples/effects.pairs)</sub>

## Goo effect

![Drops of a lava lamp. Bad: Two drops slide over each other. Good: They melt together and tear apart.](images/effects/metaballs.gif)

**Look at:** the narrow neck between the drops.

**What it is:** Round shapes that flow into each other when they come close.

**When to use it:** Use it for liquids, playful menus, and soft logos.

**Typical value:**

- **Rule of thumb:** blur by about 40% of the radius, then make the edges hard again. Neighbors join at about 1.3 radii.

**Prompt phrase:**

```text
Render the drops as metaballs, so they stretch a neck, merge, and split with smooth edges.
```

**Neighboring words:** *metaballs* (the technical name), *blur and threshold* (the simple trick), *surface tension* (what it imitates)

<sub>[Example source](examples/effects.pairs)</sub>

## Glitch

![The title of a pirate radio station. Bad: Constant shaking: just hard to read. Good: Two short breaks, then clean again.](images/effects/glitch.gif)

**Look at:** how long the title stays clean.

**What it is:** Short, hard picture errors, such as shifted stripes and separated colors.

**When to use it:** Use it for technology, horror, and quick scene changes.

**Typical value:**

- **Sourced:** stay below three flashes per second ([W3C, WCAG 2.2, Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)).
- **Rule of thumb:** bursts of 80 to 200 ms with at least 600 ms of rest, 3 to 8 stripes, and no soft easing.

**Prompt phrase:**

```text
Glitch the title for 120 ms twice in 2 s: 5 horizontal slices shifted by up to 24 px, red and cyan apart by 6 px.
```

**Neighboring words:** *datamosh* (compression errors on purpose), *RGB split* (separated colors), *scan line* (one row of the screen)

<sub>[Example source](examples/effects.pairs)</sub>

## Ripple distortion

![A stone falls into a mountain lake. Bad: A white ring lies on the picture. Good: The ring bends the picture itself.](images/effects/ripple-distortion.gif)

**Look at:** the mountains inside the ring.

**What it is:** Shifting the pixels of a picture in the shape of a wave.

**When to use it:** Use it for water, shock waves, heat, and portals.

**Typical value:**

- **Rule of thumb:** shift by 5 to 20 px, 1 to 3 wave crests, and lower it to zero at the edge.

**Prompt phrase:**

```text
Send one ring out from the center that displaces the photo by up to 14 px, fading out after 1.2 s.
```

**Neighboring words:** *displacement map* (a picture that controls the shift), *refraction* (bending of light), *shock wave* (the fast version)

<sub>[Example source](examples/effects.pairs)</sub>

## Light sweep

![A gold medal in a game. Bad: The whole badge blinks. Good: A narrow band of light runs across.](images/effects/light-sweep.gif)

**Look at:** the bright stripe on the metal.

**What it is:** A thin band of light that runs over a surface once.

**When to use it:** Use it for prizes, metal, new things, and loading placeholders.

**Typical value:**

- **Rule of thumb:** 400 to 800 ms, tilted by 15 to 30 degrees, with a pause of at least 2 s before the next one.

**Prompt phrase:**

```text
Run one light sweep across the medal in 600 ms, tilted 20 degrees, 40 px wide, only inside the gold area. Repeat every 4 s.
```

**Neighboring words:** *shimmer* (the calm version for loading), *specular highlight* (a fixed light spot), *shine* (another name)

<sub>[Example source](examples/effects.pairs)</sub>

## Cloth wave

![A flag above a harbor. Bad: A flag printed on a board. Good: Cloth: the wave moves, the pole side rests.](images/effects/liquid-displacement.gif)

**Look at:** the left edge at the pole and the free right edge.

**What it is:** Bending a picture with a running wave that is held fast at one side.

**When to use it:** Use it for flags, curtains, sails, and paper.

**Typical value:**

- **Rule of thumb:** 1 to 2 waves across the width, growing from 0 at the pole to 8 to 14% of the height at the end. Darken the falling slopes.

**Prompt phrase:**

```text
Wave the flag with 1.5 sine waves running to the right, amplitude growing from the pole, with soft shading on the slopes.
```

**Neighboring words:** *cloth simulation* (the physical way), *vertex animation* (in 3D), *sine wave* (the curve behind it)

<sub>[Example source](examples/effects.pairs)</sub>

## Paint drip

![Paint runs over a wall poster. Bad: Bars slide down side by side. Good: Drops start late, run fast, and thin out.](images/effects/drip.gif)

**Look at:** the round heads of the drops and their different speeds.

**What it is:** Liquid that runs down a surface in uneven streams.

**When to use it:** Use it for paint, honey, horror, and street art looks.

**Typical value:**

- **Rule of thumb:** 6 to 14 streams, start times spread over 1 s, a head 1.5 times as wide as the tail, and each one slowing down.

**Prompt phrase:**

```text
Let 9 drips run down from the top edge with random start, length, and width. Each has a round, heavier head and slows down.
```

**Neighboring words:** *viscosity* (how thick a liquid is), *goo effect* (drops that melt together), *mask reveal* (paint as a transition)

<sub>[Example source](examples/effects.pairs)</sub>
<!-- pairs:end -->
