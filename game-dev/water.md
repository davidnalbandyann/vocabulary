<!-- status: done -->
# Water

## Gerstner waves

![A sailboat on a swell, cut open from the side. Bad: Sine wave: water only moves up and down. Good: Gerstner wave: water circles, crests sharpen.](images/water/gerstner-waves.gif)

**Look at:** the wave tops and the yellow dots. On the right the dots circle, which pulls the tops into points.

**What it is:** Waves in which water moves in circles, giving sharp tops and wide valleys.

**When to use it:** Use them for stylized seas, lakes, and boats that must float exactly on the surface.

**Typical value:**

- **Sourced:** NVIDIA's GPU Gems explains adding several of them for games ([GPU Gems, chapter 1](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models)).
- **Rule of thumb:** use 4 to 8 waves with directions within about 45° of the wind. If crests form loops, lower the steepness.

**Prompt phrase:**

```text
Sum 6 Gerstner waves, 8 to 60 m long, within 40 degrees of the wind, total steepness 0.8, so crests are sharp but never fold over.
```

**Neighboring words:** *steepness* (how pointed a crest is), *swell* (long waves from far away), *buoyancy* (making objects float)

<sub>[Example source](examples/water.py)</sub>

## FFT ocean

![Open sea in a fresh breeze. Bad: Six waves: a pattern the eye spots at once. Good: FFT ocean: thousands of waves from wind data.](images/water/fft-ocean.png)

**Look at:** the mix of large and tiny waves. The left repeats the same few shapes.

**What it is:** An ocean built from thousands of waves at once, based on measured wave data.

**When to use it:** Use it for open sea. For ponds and rivers, simpler ripples look better.

**Typical value:**

- **Sourced:** the usual starting point is Jerry Tessendorf's notes, Simulating Ocean Water ([Tessendorf, course notes](https://people.computing.clemson.edu/~jtessen/reports/papers_files/coursenotes2004.pdf)).
- **Rule of thumb:** use a 256 or 512 grid, and layer 2 to 4 tiles of different sizes, for example 400, 60, and 9 m, to hide repeats.

**Prompt phrase:**

```text
Simulate the ocean with an FFT at 512 × 512 for a wind of 9 m per second, three layered tiles, with sideways motion for sharp crests.
```

**Neighboring words:** *wave spectrum* (how strong each wave size is), *cascade* (one tile size among several), *choppiness* (how sharp the crests get)

<sub>[Example source](examples/water.py)</sub>

## Whitecap foam

![The same storm sea, with and without foam. Bad: No foam: heavy seas look like melted plastic. Good: Foam where crests fold over themselves.](images/water/whitecaps.png)

**Look at:** the wave tops. Foam sits where the water folds, not everywhere.

**What it is:** Foam that appears where a wave top gets squeezed and breaks.

**When to use it:** Use it for wind above about 5 m per second. Calm water has none.

**Typical value:**

- **Sourced:** Unity adds this foam from the wind settings. With too little wind, none appears ([Unity HDRP, Introduction to foam](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/introduction-to-foam.md)).
- **Rule of thumb:** start foam where the surface folds most, and let it fade over 2 to 6 seconds.

**Prompt phrase:**

```text
Add whitecaps where the ocean's Jacobian drops near zero, fading over 4 seconds, broken by noise so it looks like streaks, not paint.
```

**Neighboring words:** *Jacobian* (a number for how squeezed the surface is), *foam persistence* (how long it stays), *spindrift* (spray blown off the tops)

<sub>[Example source](examples/water.py)</sub>

## Water Fresnel

![A calm bay at sunset. Bad: One reflection strength: water like tinted foil. Good: Fresnel: clear by your feet, mirror far away.](images/water/water-fresnel.png)

**Look at:** the stones by your feet and the glare in the distance.

**What it is:** Water that is see-through when you look down and mirror-like when you look across.

**When to use it:** Keep it on for all water. It's the biggest reason water looks like water.

**Typical value:**

- **Sourced:** water has an index of refraction of 1.33, which gives about 2% reflection looking straight down ([Google Filament, Reflectance section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** if a lake looks like tinted glass, the far reflection is too weak. If you can't see the bottom at the shore, the near one is too strong.

**Prompt phrase:**

```text
Use Fresnel with a 2% base on the bay: pebbles visible near the camera, fading to a full mirror of the sunset toward the horizon.
```

**Neighboring words:** *grazing angle* (looking along a surface), *F0* (the head-on reflection), *see-through depth* (how far down you can see)

<sub>[Example source](examples/water.py)</sub>

## Depth-based water color

![A sandy cove from a low cliff. Bad: One flat tint: the sea floor has no depth. Good: Depth color: clear at the edge, teal, then deep.](images/water/depth-based-water-color.png)

**Look at:** the color from the sand out to the deep water.

**What it is:** Tinting water by how much of it you look through.

**When to use it:** Use it for beaches, rivers, and pools, so players can see where it's safe to walk.

**Typical value:**

- **Sourced:** Unity sets this with an absorption distance: about how far you can see through the water ([Unity HDRP, Water settings](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/settings-and-properties-related-to-the-water-system.md)).
- **Rule of thumb:** water takes out red first, within a few meters, then green, then blue.

**Prompt phrase:**

```text
Color the cove by depth: clear over sand up to 30 cm, turquoise at 1 to 2 m, dark teal beyond 4 m. Absorb red fastest.
```

**Neighboring words:** *absorption distance* (how far light gets), *turbidity* (cloudiness), *scattering color* (the glow of the water itself)

<sub>[Example source](examples/water.py)</sub>

## Water refraction

![A tiled bath with rippling water. Bad: No bending: the tiles look dry under blue film. Good: Refraction: every ripple bends the tile lines.](images/water/water-refraction.png)

**Look at:** the straight tile lines. Ripples should bend them.

**What it is:** The bottom appearing bent and shifted, because light changes direction at the surface.

**When to use it:** Use it for clear, shallow water. Muddy water doesn't need it.

**Typical value:**

- **Sourced:** in Unity, a maximum distance limits how strongly the view bends ([Unity HDRP, Water materials](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-materials-in-the-water-system.md)).
- **Rule of thumb:** use an index of refraction of 1.33, and fade the shift to zero at the waterline so dry objects don't smear.

**Prompt phrase:**

```text
Refract the pool floor through the ripples with an index of 1.33, so tile lines wobble, with no smearing of anything above the water.
```

**Neighboring words:** *index of refraction* (how much light bends), *depth check* (stops dry objects bleeding in), *apparent depth* (water looking shallower than it is)

<sub>[Example source](examples/water.py)</sub>

## Shoreline foam

![The waterline on a calm beach. Bad: No foam: water cuts the sand like a knife. Good: Shoreline foam: broken white bands at the edge.](images/water/shoreline-foam.png)

**Look at:** the line where water meets sand and rocks.

**What it is:** A broken white band where shallow water touches land.

**When to use it:** Use it on every shore and around rocks and piers.

**Typical value:**

- **Rule of thumb:** draw it where water is under 10 to 20 cm deep, plus one or two thinner lines farther out. Break them with noise.
- **Sourced:** engines find the shore by comparing water depth with the scene behind it. Unity can also place foam with decals ([Unity HDRP, Introduction to foam](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/introduction-to-foam.md)).

**Prompt phrase:**

```text
Add shoreline foam where depth is under 15 cm, broken by noise, plus one thin second line 1 m out. Wrap it around the rocks too.
```

**Neighboring words:** *depth fade* (softening where surfaces meet), *foam mask* (where foam may appear), *lacing* (thin, net-like foam)

<sub>[Example source](examples/water.py)</sub>

## Swash

![Small waves on a beach. Bad: Frozen edge: only the texture slides. Good: Swash: water runs up the sand and drains back.](images/water/shoreline-waves.gif)

**Look at:** the wet sand. It stays dark after the water pulls back.

**What it is:** Water running up a beach and sliding back.

**When to use it:** Use it wherever the player stands near the sea.

**Typical value:**

- **Rule of thumb:** use a 4 to 8 second cycle. Run up fast, drain slowly, and let the sand dry over 5 to 10 seconds.
- **Sourced:** the example loops in 3 seconds to stay small. Real waves are slower.

**Prompt phrase:**

```text
Animate the swash: water runs 60 cm up the sand, pauses, and drains back over 6 seconds, leaving dark wet sand that dries slowly.
```

**Neighboring words:** *backwash* (the return flow), *wet line* (the edge of dark sand), *set* (a group of larger waves)

<sub>[Example source](examples/water.py)</sub>

## Underwater fog

![A sunken temple, seen while diving. Bad: Blue tint only: like air through colored glass. Good: Underwater fog: red fades first, far turns dark.](images/water/underwater-fog.png)

**Look at:** the far wall and the red cloak. Both lose their color.

**What it is:** Strong, colored fog that makes far things fade and removes red light first.

**When to use it:** Use it whenever the camera goes under water.

**Typical value:**

- **Sourced:** Unity can add the underwater view to its volumetric fog, which also gives light shafts ([Unity HDRP, Underwater view](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-underwater-view.md)).
- **Rule of thumb:** limit sight to 20 to 40 m in clear sea and 2 to 5 m in a lake. Darken it with depth.

**Prompt phrase:**

```text
Underwater view of the temple: 25 m visibility, red gone by 5 m, darker downward, light shafts from above, and moving caustics on the floor.
```

**Neighboring words:** *visibility* (how far a diver sees), *light shaft* (a visible beam), *caustics* (bright moving lines on the bottom)

<sub>[Example source](examples/water.py)</sub>

## Flow map

![A stream passing three rocks. Bad: Scrolling texture: water slides through the rocks. Good: Flow map: the current parts around each rock.](images/water/flow-map.gif)

**Look at:** the water next to each rock. It should go around, not through.

**What it is:** A texture that tells water which way to move at each point.

**When to use it:** Use it for rivers, waterfalls, lava, and moving clouds.

**Typical value:**

- **Sourced:** Unity uses similar current maps for its water. In those the direction can change but the speed can't ([Unity HDRP, Create a current](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-create-a-current-in-the-water-system.md)).
- **Rule of thumb:** store direction in red and green, and blend two copies half a cycle apart to hide the reset.

**Prompt phrase:**

```text
Paint a flow map for the stream: currents split around the three rocks, slow down behind them, and leave a foam trail. Blend two phases to hide the loop.
```

**Neighboring words:** *vector field* (a direction at every point), *phase blending* (two overlapping copies), *wake* (the trail behind an object)

<sub>[Example source](examples/water.py)</sub>

## Ripples

![Rain on a dark pond with a floating leaf. Bad: Still texture: rain has no effect on the water. Good: Ripples: each drop sends rings that cross.](images/water/ripples.gif)

**Look at:** the rings and how they bend the reflection.

**What it is:** Small rings that spread from raindrops, footsteps, or falling objects.

**When to use it:** Use them for rain, wading, and fishing.

**Typical value:**

- **Rule of thumb:** let rings grow at 0.3 to 1 m per second and fade within 1 to 2 seconds.
- **Sourced:** Unity calls the small, close wind waves ripples too, and they hardly move the surface ([Unity HDRP, Water system simulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-water-system-simulation.md)).

**Prompt phrase:**

```text
Add rain ripples: about 25 rings at a time, each growing 60 cm and fading within 1 second, bending the tree reflections where they cross.
```

**Neighboring words:** *ripple normal* (rings stored as surface tilt), *interference* (rings crossing), *wake* (the V behind a boat)

<sub>[Example source](examples/water.py)</sub>
