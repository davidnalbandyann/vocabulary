<!-- status: done -->
# Atmosphere and sky

## Rayleigh scattering

![The sky over a forest at sunset. Bad: Fixed blue sky: the hour of day never shows. Good: Rayleigh: long light paths lose blue, leave red.](images/atmosphere-and-sky/rayleigh-scattering.png)

**Look at:** the horizon. The right sky was computed from the sun's height, with no painted colors.

**What it is:** Air scattering blue light more than red, which makes day skies blue and sunsets orange.

**When to use it:** Ask for it when a sky must change believably with the time of day.

**Typical value:**

- **Sourced:** Unity's physical sky models air this way, and lets you set its density ([Unity HDRP, Physically Based Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/physically-based-sky-volume-override-reference.md)).
- **Rule of thumb:** thicker air means a deeper blue at noon and a redder sunset. Change density before you tint.

**Prompt phrase:**

```text
Compute the sky with Rayleigh scattering for a sun 2 degrees above the horizon: orange at
the horizon, green-gray above it, deep blue overhead.
```

**Neighboring words:** *zenith* (straight up), *optical depth* (how much air light crosses), *Belt of Venus* (the pink band opposite a sunset)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Mie scattering

![A hazy afternoon sky, looking toward the sun. Bad: No haze term: the sun is a dot in clean blue. Good: Mie: dust and droplets glow around the sun.](images/atmosphere-and-sky/mie-scattering.png)

**Look at:** the glow around the sun. Without haze the sun is a bare disc.

**What it is:** Haze, dust, and droplets scattering light mostly forward, which makes a glow around the sun.

**When to use it:** Use it for humid, dusty, or polluted air.

**Typical value:**

- **Sourced:** Unity calls these particles aerosols, and suggests them for pollution, height fog, or mist ([Unity HDRP, Physically Based Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/physically-based-sky-volume-override-reference.md)).
- **Rule of thumb:** use a forward strength (g) of about 0.76 for normal haze. Closer to 1 gives a smaller, brighter glow.

**Prompt phrase:**

```text
Add Mie haze with g = 0.76 so there's a wide, soft white glow around the afternoon sun and a
paler horizon.
```

**Neighboring words:** *aerosol* (tiny particles in air), *phase function* (which way light scatters), *turbidity* (one number for haziness)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Aerial perspective

![A mountain valley, 2 to 400 meters away. Bad: No air: far peaks are as dark as near trees. Good: Aerial perspective: distance fades to sky blue.](images/atmosphere-and-sky/aerial-perspective.png)

**Look at:** the peaks. They should look paler and bluer than the trees.

**What it is:** Distant things turning paler and bluer because of the air in between.

**When to use it:** Use it in every landscape to show depth and scale.

**Typical value:**

- **Sourced:** in Unity it comes with the physical sky, so distant objects and sky share the same air ([Unity HDRP, Atmospheric scattering](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Atmospheric-Scattering.md)).
- **Rule of thumb:** cut contrast by half about every 2 km on a clear day. Small game worlds need far more haze than real ones.

**Prompt phrase:**

```text
Add aerial perspective so the far peaks lose half their contrast and shift to pale blue,
while trees within 20 m keep full color.
```

**Neighboring words:** *extinction* (light lost on the way), *in-scatter* (light added on the way), *depth cue* (anything that shows distance)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Depth fog

![A traveler in a forest 90 meters deep. Bad: Fog from 0 m: the traveler fades too. Good: Fog from 8 m: clear hero, trees fade in layers.](images/atmosphere-and-sky/depth-fog.png)

**Look at:** the red cape and the trunks. On the right the traveler stays clear, and each row of trees is paler than the one before.

**What it is:** Fog that gets thicker with distance from the camera, between a start and an end distance that you choose.

**When to use it:** Use it to separate the subject from a busy background, to hide the far edge of a level, or to set a lonely mood.

**Typical value:**

- **Sourced:** Godot's depth fog has a begin, an end, and a curve. It calls this mode not physically accurate, but useful for artistic control ([Godot, Environment](https://docs.godotengine.org/en/stable/classes/class_environment.html)).
- **Rule of thumb:** start the fog just behind the subject and end it where the scene should disappear. Use the color of the sky at the horizon.

**Prompt phrase:**

```text
Add depth fog that begins at 8 m, right behind the traveler, and ends at 60 m. Color it like
the pale gray sky, so the trees fade in at least four layers.
```

**Neighboring words:** *height fog* (fog that changes with altitude), *linear fog* (an even ramp from start to end), *depth cue* (anything that shows distance)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Height fog

![The valley at dawn. Bad: Even fog: peaks and valley floor fade alike. Good: Height fog: thick by the lake, clear above it.](images/atmosphere-and-sky/height-fog.png)

**Look at:** the mountain tops. Fog lies in the valley and leaves them clear.

**What it is:** Fog that is thickest near the ground and thins out as you go up.

**When to use it:** Use it for mornings, swamps, and valleys, or to hide the far edge of a level.

**Typical value:**

- **Sourced:** Unity sets a base height and a maximum height. By the maximum, density has dropped by 63% ([Unity HDRP, Fog](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/fog-volume-override-reference.md)).
- **Rule of thumb:** start with a falloff of 3 to 10 m for ground mist and 100 m or more for mountains.

**Prompt phrase:**

```text
Add exponential height fog at lake level, falling off over about 3 m, so the cabin is half
hidden and the peaks stay clear.
```

**Neighboring words:** *exponential falloff* (halving at even steps), *base height* (where thinning starts), *inversion layer* (the real cause of valley fog)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Fog color matching

![The valley in light fog. Bad: Neutral gray fog: hills look cut out of the sky. Good: Fog takes the sky color: hills melt into it.](images/atmosphere-and-sky/fog-color-matching.png)

**Look at:** where the peaks meet the sky. On the right the edge almost disappears.

**What it is:** Taking the fog's color from the sky behind it.

**When to use it:** Do it whenever fog hides distant land. Any mismatch draws a hard outline.

**Typical value:**

- **Sourced:** Unity's fog can shade itself with a color sampled from the sky ([Unity HDRP, Fog](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/fog-volume-override-reference.md)).
- **Rule of thumb:** warmer toward the sun, cooler away from it.

**Prompt phrase:**

```text
Sample fog color from the sky at the same direction, warm on the sun side and blue on the
other, so distant hills melt into the horizon.
```

**Neighboring words:** *sky color mode* (Unity's name), *horizon line* (where land meets sky), *draw distance* (what fog often hides)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Volumetric fog

![A neon alley on a foggy night. Bad: Flat fog: one gray veil, lamps do not affect it. Good: Volumetric fog: each sign lights the air near it.](images/atmosphere-and-sky/volumetric-fog.png)

**Look at:** the air around each sign. On the right it glows in that sign's color.

**What it is:** Fog that is lit by the lamps inside it.

**When to use it:** Use it for neon streets, headlights, caves, and stage light.

**Typical value:**

- **Sourced:** Godot computes it in a 3D grid lined up with the camera, whose cells are called froxels ([Godot, Volumetric fog](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html)).
- **Rule of thumb:** start with a density of 0.01 to 0.05 per meter. If you can't see 20 m ahead, halve it.

**Prompt phrase:**

```text
Fill the alley with volumetric fog, density 0.05, lit by every sign, so RAMEN glows red and
HOTEL glows cyan into the air around them.
```

**Neighboring words:** *froxel* (a camera-shaped 3D cell), *participating media* (anything light travels through), *fog volume* (a local patch of fog)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## God rays

![Morning sun in a stone chapel. Bad: Even haze: the air has no shape. Good: God rays: windows cut the light into beams.](images/atmosphere-and-sky/god-rays.png)

**Look at:** the slanted beams from the windows. The average amount of haze is equal.

**What it is:** Visible beams where sunlight crosses dusty or misty air between shadows.

**When to use it:** Use them for churches, forests, and dramatic entrances. They need something that blocks light.

**Typical value:**

- **Sourced:** Unity draws them by letting shadows shape the volumetric fog ([Unity HDRP, Volumetric lighting](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-volumetric-lighting.md)).
- **Rule of thumb:** keep beams only slightly brighter than the wall behind. If you notice them first, cut them by half.

**Prompt phrase:**

```text
Let the morning sun cut through the chapel windows as soft god rays: shadowed volumetric
fog, low density, beams falling at 36 degrees onto the benches.
```

**Neighboring words:** *light shaft* (Unreal's name), *crepuscular rays* (the weather word), *volumetric light* (any light you can see in the air)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Ray march jitter

![The same beams with only 8 steps per ray. Bad: Even steps: beams break into hard slices. Good: Jittered start and blur: 8 steps look smooth.](images/atmosphere-and-sky/ray-march-jitter.png)

**Look at:** the edges of the beams. Both sides use only 8 steps.

**What it is:** Starting each pixel's ray at a slightly different depth, so big steps don't line up into slices.

**When to use it:** Use it in fog, clouds, and god rays when you see hard bands.

**Typical value:**

- **Sourced:** Godot also blends its fog over several frames, with a jitter that changes each frame ([Godot, Volumetric fog](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html)).
- **Rule of thumb:** shift by a blue noise value between 0 and 1 step, then blur or average over 8 to 16 frames.

**Prompt phrase:**

```text
March the fog with 8 steps, offset each pixel's start by tiled blue noise, and smooth it
over time so no slices show.
```

**Neighboring words:** *banding* (visible steps), *ray marching* (walking along a ray), *temporal reprojection* (reusing past frames)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Volumetric clouds

![Afternoon clouds over a forest. Bad: Painted layer: flat stains, no light or depth. Good: Volumetric: lit tops, dark bases, real depth.](images/atmosphere-and-sky/volumetric-clouds.png)

**Look at:** the cloud tops and bases. Real clouds are bright on the sun side and gray below.

**What it is:** Clouds made of 3D noise that sunlight passes through, not a picture on the sky.

**When to use it:** Use them in open worlds, flight games, and changing weather. For a fixed sky, a painted one is cheaper.

**Typical value:**

- **Sourced:** Unity's can cast shadows and receive fog ([Unity HDRP, Volumetric clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-realistic-clouds-volumetric-clouds.md)).
- **Rule of thumb:** march at half or quarter resolution, with 32 to 64 steps and 4 to 6 light steps, and spread the work over frames.

**Prompt phrase:**

```text
Render volumetric cumulus between 1.4 and 3.2 km, coverage 0.55, sun from the upper left:
bright tops, flat gray bases, soft shadows on the forest.
```

**Neighboring words:** *coverage* (how much sky is filled), *light march* (steps toward the sun), *sky dome* (the plain painted alternative)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Cloud erosion

![One cloud bank, shaped two ways. Bad: Large noise only: smooth, melted blobs. Good: Detail erosion: edges break into fine billows.](images/atmosphere-and-sky/cloud-erosion.png)

**Look at:** the cloud edges. The large shapes stay in place.

**What it is:** Cutting fine noise out of the edges of large cloud shapes.

**When to use it:** Use it when clouds look like smoke or cotton balls.

**Typical value:**

- **Sourced:** Unity has an Erosion Factor for how much is cut and an Erosion Scale for the size of the noise ([Unity HDRP, Volumetric Clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/volumetric-clouds-volume-override-reference.md)).
- **Rule of thumb:** make the detail noise 5 to 10 times finer than the base shape, and cut only the thin edges.

**Prompt phrase:**

```text
Erode the cloud edges with noise about 8 times finer than the base shape, so outlines break
into crisp billows while the cores stay solid.
```

**Neighboring words:** *base shape* (the large noise), *billow* (a round puff), *wisp* (a thin torn strand)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Silver lining

![Storm clouds in front of a low sun. Bad: Light scatters evenly: gray, lifeless edges. Good: Forward scattering: thin edges near the sun blaze.](images/atmosphere-and-sky/silver-lining.png)

**Look at:** the thin cloud near the sun. That edge should be the brightest thing in the sky.

**What it is:** The bright rim a cloud gets when the sun is behind it.

**When to use it:** Use it for low sun, storms, and calm endings.

**Typical value:**

- **Rule of thumb:** mix a strong forward lobe, g around 0.8, with a weak backward one, around −0.2.
- **Sourced:** the forward lobe is the Henyey-Greenstein formula, which Unity also uses for fog, with an anisotropy setting ([Unity HDRP, Fog](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/fog-volume-override-reference.md)).

**Prompt phrase:**

```text
Backlight the storm clouds with a low sun and strong forward scattering, g = 0.8, so thin
edges near the sun blaze and thick centers stay dark.
```

**Neighboring words:** *Henyey-Greenstein* (a formula for scattering direction), *backlight* (light from behind), *anisotropy* (uneven scattering by direction)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Star field

![A clear night over a pine forest. Bad: Same-size random dots: looks like spilled salt. Good: Few bright, many faint, and a Milky Way band.](images/atmosphere-and-sky/star-field.png)

**Look at:** the range of brightness. Real skies have a few bright stars and thousands of faint ones.

**What it is:** A night sky with believable star brightness, color, and grouping.

**When to use it:** Use it for any night scene or space view.

**Typical value:**

- **Rule of thumb:** for each step down in brightness (one magnitude), use about 2.5 to 3 times as many stars.
- **Sourced:** magnitude is a scale where 5 steps means 100 times brighter ([Wikipedia, Apparent magnitude](https://en.wikipedia.org/wiki/Apparent_magnitude)).

**Prompt phrase:**

```text
Generate 9,000 stars with a power-law brightness: a handful bright, most barely visible,
slight blue to orange tints, denser along a dusty Milky Way band.
```

**Neighboring words:** *magnitude* (the star brightness scale), *Milky Way band* (the hazy strip of far stars), *light pollution* (city glow that hides stars)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Moonlight

![The valley and its cabin at night. Bad: Day image darkened: just an underexposed photo. Good: Moonlight: cool, low color, warm window, stars.](images/atmosphere-and-sky/moonlight.png)

**Look at:** the grass and the cabin window. Night is low in color, not only low in light.

**What it is:** A night look built from dim, cool light, low color, and a few warm sources.

**When to use it:** Use it when players must see at night and still believe it's night.

**Typical value:**

- **Rule of thumb:** drop color by 60% to 70%, shift it to blue, and keep the darkest playable areas above about 5% brightness.
- **Sourced:** a full moon gives about 0.1 to 0.3 lux, against about 100,000 lux from direct sun ([Wikipedia, Lux](https://en.wikipedia.org/wiki/Lux)).

**Prompt phrase:**

```text
Light the valley by moonlight: cool blue key from the upper right, color down 65%, readable
shapes in the shadows, and one warm orange window.
```

**Neighboring words:** *day for night* (filming night in daylight), *Purkinje effect* (eyes seeing blue better in the dark), *warm-cool contrast* (orange against blue)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Wind system

![A farm on a windy day. Bad: Every element moves on its own: no wind is felt. Good: One wind: gust, flag, smoke, and grass agree.](images/atmosphere-and-sky/wind-system.gif)

**Look at:** smoke, flag, trees, and grass. On the right one gust moves through all of them.

**What it is:** One shared wind direction and strength that every moving thing reads.

**When to use it:** Use it from the start of a project. It's hard to add later.

**Typical value:**

- **Sourced:** Unity keeps one global direction and speed that clouds and water share ([Unity HDRP, Visual Environment](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/visual-environment-volume-override-reference.md)).
- **Rule of thumb:** layer a steady wind, slow gusts every 3 to 8 seconds, and fast flutter on tips.

**Prompt phrase:**

```text
Drive grass, flags, smoke, trees, and rain from one global wind vector. Let gusts travel
across the field from left to right, so grass bends before the far tree does.
```

**Neighboring words:** *gust* (a short stronger push), *wind direction vector* (the shared value), *phase offset* (a delay by position)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Layered rain

![A neon alley in the rain. Bad: One layer of thick lines: scratches on glass. Good: Three depths, thin streaks, splashes, sign glow.](images/atmosphere-and-sky/layered-rain.gif)

**Look at:** streak length and thickness, then the splashes on the ground.

**What it is:** Rain built from near, middle, and far layers, plus splashes where it lands.

**When to use it:** Use it for any rain the player stands in.

**Typical value:**

- **Rule of thumb:** far streaks short and many, near streaks long and few. Tilt them 5° to 15° by the wind, and keep opacity under 45%.
- **Sourced:** Sébastien Lagarde's rain series covers streaks, splashes, and light picked up by drops ([Water drop 2a, Dynamic rain and its effects](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/)).

**Prompt phrase:**

```text
Add rain in three depth layers, thin and tilted 5 degrees, colored by nearby neon, with
small splash rings on the wet ground. No thick white lines.
```

**Neighboring words:** *streak* (a drop blurred by motion), *splash* (the hit on the ground), *rain curtain* (a dense far sheet)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Layered snowfall

![Snow falling on a cabin in the pines. Bad: Same size, straight down: falling dots. Good: Near flakes big and fast, far ones small, drifting.](images/atmosphere-and-sky/layered-snowfall.gif)

**Look at:** the range of flake sizes and the sideways drift.

**What it is:** Snow in several depths, where near flakes look bigger and faster.

**When to use it:** Use it for calm snow. For a blizzard, tilt it hard and shorten the view.

**Typical value:**

- **Rule of thumb:** real flakes fall at about 1 to 2 m per second. Add a slow side-to-side sway of 2 to 5 seconds.
- **Sourced:** this example uses 330 far, 110 middle, and 20 near flakes, moving at 1, 2, and 3 times the base speed.

**Prompt phrase:**

```text
Snow in three layers: many tiny slow flakes far away, some medium, a few large soft ones
close to the lens, all swaying and drifting right.
```

**Neighboring words:** *parallax* (near things moving faster), *sway* (side-to-side motion), *whiteout* (snow so thick you see nothing)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Dust motes

![A sunbeam in an old tavern. Bad: Empty beam: the air feels like a vacuum. Good: Dust motes: slow specks light up in the beam.](images/atmosphere-and-sky/dust-motes.gif)

**Look at:** the beam from the window. The specks light up only inside it.

**What it is:** Tiny slow specks that become visible in a beam of light.

**When to use it:** Use them in attics, libraries, barns, and tombs to make still air feel real.

**Typical value:**

- **Rule of thumb:** use 100 to 300 specks, 1 to 3 pixels wide, moving under 5 cm per second. Fade them out outside the beam.
- **Sourced:** this example shows 230 specks, masked by the shape of the beam.

**Prompt phrase:**

```text
Add about 200 dust motes inside the window beam, slow and drifting, brighter where the beam
hits them and invisible in shadow.
```

**Neighboring words:** *particle mask* (where specks may show), *twinkle* (a slow change of brightness), *Brownian motion* (random tiny drifting)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Heat shimmer

![A desert highway at noon. Bad: Still air: a cool, crisp morning. Good: Heat shimmer: the horizon wobbles and mirrors.](images/atmosphere-and-sky/heat-shimmer.gif)

**Look at:** the far end of the road. The car wobbles and the road seems wet.

**What it is:** Hot air bending light, so distant things wobble and roads look like water.

**When to use it:** Use it for deserts, engines, forges, and explosions.

**Typical value:**

- **Rule of thumb:** shift the picture by only 1 to 3 pixels, strongest near the hot surface, and scroll the pattern upward.
- **Sourced:** Unity calls the general effect distortion, and its materials can bend what's behind them ([Unity HDRP, Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/lit-material-inspector-reference.md)).

**Prompt phrase:**

```text
Add heat shimmer above the asphalt: 2 px rising distortion limited to the horizon band, plus
a faint mirage reflecting the sky on the far road.
```

**Neighboring words:** *distortion* (bending the picture behind), *mirage* (sky mirrored by hot air), *screen-space effect* (one applied to the finished picture)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>

## Weather transition

![A storm rolling in, as settings over 60 seconds. Bad: Everything flips at once: weather like a switch. Good: Staged: clouds, then wind, then rain, then puddles.](images/atmosphere-and-sky/weather-transition.png)

**Look at:** when each curve starts to rise.

**What it is:** Changing weather in a believable order instead of all at once.

**When to use it:** Use it for any game with changing weather. Let sound lead the picture.

**Typical value:**

- **Rule of thumb:** clouds first, wind 5 to 10 seconds later, rain after 15 to 20, puddles over the next minute. Drying takes several times longer.
- **Sourced:** the seconds here are for games. Real fronts take minutes to hours.

**Prompt phrase:**

```text
Blend from clear to storm over 60 seconds: clouds 0 to 18 s, wind 6 to 24 s, rain 18 to 34
s, puddles 26 to 58 s. Reverse it slower.
```

**Neighboring words:** *weather state* (one named set of values), *blend time* (how long a change takes), *wetness lag* (ground reacting late)

<sub>[Example source](examples/atmosphere_and_sky.py)</sub>
