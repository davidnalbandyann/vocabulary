<!-- status: done -->
# Reflections

## Screen-space reflections (SSR)

![A rainy alley with neon signs. Bad: No reflections: a wet street that looks dry. Good: SSR: the street mirrors what is on screen.](images/reflections/screen-space-reflections.png)

**Look at:** the bottom of the frame. On the right, the sign and windows appear in the wet stones.

**What it is:** Reflections made by reusing the picture already on screen.

**When to use it:** Use it for wet streets and polished floors. Pair it with something else for objects outside the frame.

**Typical value:**

- **Sourced:** Unity falls back to reflection probes and then the sky where screen data is missing ([Unity HDRP, Screen Space Reflection](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-reflection.md)).
- **Rule of thumb:** fade it out over the last 10% of the screen edge.

**Prompt phrase:**

```text
Add screen-space reflections to the wet cobbles, strongest in the puddles, fading at the
screen edges and falling back to a reflection probe.
```

**Neighboring words:** *Hi-Z tracing* (skipping empty space with smaller depth images), *ray hit* (where the reflection is found), *edge fade* (hiding the missing data)

<sub>[Example source](examples/reflections.py)</sub>

## Hybrid reflections

![Neon signs reflected in a puddle, seen from above. Bad: SSR alone: signs off screen vanish from puddles. Good: Hybrid: ray tracing fills in what SSR misses.](images/reflections/hybrid-reflections.png)

**Look at:** the puddles in the center. The signs hang above the frame, so the screen has no picture of them.

**What it is:** Using screen-space reflections where they work and ray tracing where they fail.

**When to use it:** Use it for puddles, mirrors, and glass when the reflected object is often off screen.

**Typical value:**

- **Sourced:** Unity calls this Mixed tracing: ray march the screen first, then trace rays for what's missing ([Unity HDRP, Ray-traced reflections](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Reflections.md)).
- **Rule of thumb:** expect SSR to miss most often on floors viewed from above and on anything facing the camera.

**Prompt phrase:**

```text
Use hybrid reflections in the alley: screen-space first, hardware ray tracing on a miss, so
neon signs above the frame still show in the puddles.
```

**Neighboring words:** *miss* (a ray that found nothing), *fallback chain* (the order of backup sources), *ray budget* (how many rays you can afford)

<sub>[Example source](examples/reflections.py)</sub>

## Reflection probe

![A chrome globe on a tavern table. Bad: No probe: the globe reflects open sky indoors. Good: Reflection probe: the globe reflects the tavern.](images/reflections/reflection-probe.png)

**Look at:** the big chrome globe. On the left it shows bright sky inside a closed room.

**What it is:** A 360° picture taken at one spot in the level, used as the reflection for nearby shiny things.

**When to use it:** Place one in every room and at every clear change of light.

**Typical value:**

- **Sourced:** a probe that updates once costs far less than one that always updates ([Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html)).
- **Rule of thumb:** place it at eye height in the middle of the room, away from walls.

**Prompt phrase:**

```text
Place a reflection probe at the center of the tavern, 1.6 m high, sized to the walls, so
mugs and chrome show warm timber and candle light, not sky.
```

**Neighboring words:** *cubemap* (a 360° picture stored as six squares), *influence volume* (the area a probe affects), *reflection capture* (Unreal's name)

<sub>[Example source](examples/reflections.py)</sub>

## Parallax-corrected cubemap

![A museum hall with a polished floor. Bad: Plain cubemap: reflections slide off their objects. Good: Box projection: reflections line up with walls.](images/reflections/parallax-corrected-cubemap.png)

**Look at:** the reflections of the side paintings in the floor. They should sit right below the real ones.

**What it is:** Bending a room's 360° reflection to fit the shape of the room, so reflections land in the right place.

**When to use it:** Use it in box-shaped rooms and corridors with shiny floors.

**Typical value:**

- **Sourced:** Unity does this with a Proxy Volume: the shape that the reflection is projected onto ([Unity HDRP, Reflection Proxy Volume](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Reflection-Proxy-Volume.md)).
- **Rule of thumb:** fit the box to the walls within about 10 cm. In odd-shaped rooms, use several boxes.

**Prompt phrase:**

```text
Turn on box projection for the gallery probe and fit it to the walls, floor, and ceiling, so
each painting's reflection sits directly under it.
```

**Neighboring words:** *box projection* (Unity's and Godot's name), *proxy volume* (the simple room shape), *infinite cubemap* (one treated as endlessly far away)

<sub>[Example source](examples/reflections.py)</sub>

## Planar reflection

![A gallery with a mirror-polished floor. Bad: Low-resolution probe: a vague smear of color. Good: Planar reflection: the hall drawn again, flipped.](images/reflections/planar-reflection.png)

**Look at:** the floor near the doorway wall. On the right you can count the paintings in it.

**What it is:** Drawing the scene a second time from a mirrored camera, for one flat surface.

**When to use it:** Use it for a key mirror, a calm lake, or a polished stage. Use it once per view, not everywhere.

**Typical value:**

- **Sourced:** Unity provides Planar Reflection Probes for this ([Unity HDRP, Planar Reflection Probe](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Planar-Reflection-Probe.md)).
- **Rule of thumb:** render it at half resolution, and leave out small props.

**Prompt phrase:**

```text
Give the gallery floor one planar reflection at half resolution, so the paintings show
upside down, sharp, and correctly aligned.
```

**Neighboring words:** *oblique clipping* (cutting away what's below the mirror), *render target* (the texture drawn into), *second pass* (drawing the scene again)

<sub>[Example source](examples/reflections.py)</sub>

## Glossy reflections

![A waxed gallery floor. Bad: Mirror-sharp everywhere: it reads as water. Good: Roughness blurs reflections as they stretch away.](images/reflections/glossy-reflections.png)

**Look at:** the paintings' reflections. On the right they are clear near the wall and dissolve toward you.

**What it is:** Reflections that get blurrier with surface roughness and with distance from the object.

**When to use it:** Use them for waxed wood, stone, and brushed metal. Perfect mirrors are rare in real floors.

**Typical value:**

- **Rule of thumb:** use a roughness of 0 to 0.05 for still water, 0.1 to 0.3 for a polished floor, and 0.4 or more for satin.
- **Sourced:** Filament stores ever blurrier copies of a reflection, one per roughness level ([Google Filament, Image based lights section](https://google.github.io/filament/Filament.md.html)).

**Prompt phrase:**

```text
Set the gallery floor roughness to 0.22 so reflections stretch vertically and soften with
distance from the wall. It must read as waxed stone, not water.
```

**Neighboring words:** *contact hardening* (sharp where things touch), *roughness* (how scattered the reflection is), *stochastic SSR* (screen reflections with random rays)

<sub>[Example source](examples/reflections.py)</sub>

## Fresnel

![A black billiard ball in a mountain valley. Bad: Same reflection everywhere: chrome, not plastic. Good: Fresnel: dark in the middle, mirror at the edge.](images/reflections/fresnel.png)

**Look at:** the middle of the ball against its edge. Plastic mirrors the valley only near the outline.

**What it is:** The rule that surfaces reflect more when you look along them than when you look straight at them.

**When to use it:** Keep it on for every realistic material. Water, floors, glass, and car paint depend on it.

**Typical value:**

- **Sourced:** common non-metals reflect about 4% head on ([Google Filament, Reflectance section](https://google.github.io/filament/Filament.md.html)). All materials approach 100% at a grazing angle.
- **Rule of thumb:** if a dark floor looks like plastic, the head-on reflection is too strong.

**Prompt phrase:**

```text
Use physically correct Fresnel on the billiard ball: about 4% reflection where it faces the
camera, rising smoothly to a near mirror at the outline.
```

**Neighboring words:** *F0* (reflection when seen head on), *grazing angle* (looking along the surface), *Schlick* (the common shortcut formula)

<sub>[Example source](examples/reflections.py)</sub>

## Specular anti-aliasing

![A hammered bronze shield. Bad: Raw highlights: single pixels sparkle and flicker. Good: Specular AA: tiny bumps blend into soft sheen.](images/reflections/specular-anti-aliasing.png)

**Look at:** the zoomed square. Those lone bright dots would flicker in every frame.

**What it is:** Softening shiny highlights on tiny bumps so they don't sparkle.

**When to use it:** Use it when wet rock, hammered metal, or distant armor glitters as the camera moves.

**Typical value:**

- **Sourced:** Unity's Geometric Specular AA lowers smoothness where a surface curves sharply, to remove these artifacts ([Unity HDRP, Geometric Specular Anti-aliasing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Geometric-Specular-Anti-Aliasing.md)).
- **Rule of thumb:** when normal-map detail gets smaller than a pixel, turn it into extra roughness.

**Prompt phrase:**

```text
Apply specular anti-aliasing to the hammered shield: raise roughness where bumps shrink
below one pixel, so it shimmers softly and never sparkles.
```

**Neighboring words:** *Toksvig* (a method that turns bumps into roughness), *firefly* (a stray bright pixel), *LEAN mapping* (filtering bumps properly)

<sub>[Example source](examples/reflections.py)</sub>
