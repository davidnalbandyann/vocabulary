<!-- status: done -->
# Shadows and occlusion

## Shadow map

![A traveler in a stable yard. Bad: Shadow map at 128 texels: jagged stair steps. Good: Shadow map at 1,024 texels: clean outline.](images/shadows-and-occlusion/shadow-map.png)

**Look at:** the zoomed square. The steps on the left are single pixels of the shadow map.

**What it is:** A depth picture taken from the light, used to check whether a point can see that light.

**When to use it:** Use it for the sun and important lamps. It is the standard way to draw shadows in games.

**Typical value:**

- **Rule of thumb:** aim for one shadow-map pixel per screen pixel near the player. A 2,048 map stretched over 100 m gives only 5 cm steps.
- **Sourced:** a directional light in Unity draws one shadow map per cascade, with four cascades by default ([Unity HDRP, Shadows in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Shadows-in-HDRP.md)).

**Prompt phrase:**

```text
Give the sun a 2,048 shadow map covering only the first 40 m, so the traveler's outline has no visible stair steps at 1080p.
```

**Neighboring words:** *texel* (one pixel of a texture), *shadow atlas* (many shadow maps packed in one texture), *shadow distance* (where shadows stop)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Shadow bias

![The same yard, two bias settings. Bad: Bias too low: shadow acne stripes every surface. Good: Tuned bias: surfaces stop shadowing themselves.](images/shadows-and-occlusion/shadow-bias.png)

**Look at:** the stripes on the ground and barrels. That pattern is called shadow acne.

**What it is:** A small push that stops a surface from wrongly shadowing itself.

**When to use it:** Tune it whenever you see stripes or dots on lit surfaces.

**Typical value:**

- **Sourced:** if bias is too low, self-shadowing appears; if it's too high, shadows separate from their objects ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** raise bias until the stripes vanish, then stop. A sharper shadow map needs less bias.

**Prompt phrase:**

```text
Fix the shadow acne on the cobbles: raise normal bias first, in small steps, and stop as soon as the stripes disappear.
```

**Neighboring words:** *shadow acne* (striped self-shadowing), *slope-scaled bias* (more push on surfaces turned away), *normal bias* (push along the surface direction)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Peter-panning

![The same yard, two ways to cure shadow acne. Bad: Huge depth bias: shadows detach, objects float. Good: Small normal bias: shadows stay attached.](images/shadows-and-occlusion/peter-panning.png)

**Look at:** the traveler's feet and the barrel bases. On the left the shadow starts too far away.

**What it is:** A shadow that has come loose from its object, so the object seems to float. It's named after Peter Pan.

**When to use it:** Look for it after fixing shadow acne, because the usual cause is too much bias.

**Typical value:**

- **Sourced:** Godot recommends raising normal bias before plain bias, since it causes less peter-panning ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** check it at the thinnest object in the scene, such as a fence post or a foot.

**Prompt phrase:**

```text
Remove the peter-panning under the characters: lower the depth bias, use a small normal bias instead, and make sure shadows touch the soles of the feet.
```

**Neighboring words:** *grounding* (making objects look planted), *light leak* (light sneaking under a wall), *contact shadow* (a short extra shadow at the base)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## PCF soft shadows

![The yard with a low-resolution shadow map. Bad: One lookup: hard, blocky shadow edge. Good: PCF: 37 lookups averaged into a soft edge.](images/shadows-and-occlusion/pcf-soft-shadows.png)

**Look at:** the zoomed square. The shadow map is equally coarse on both sides.

**What it is:** Percentage-closer filtering: checking several nearby shadow-map pixels and averaging the yes or no answers.

**When to use it:** Use it to hide the blocky edge of a low-resolution shadow map.

**Typical value:**

- **Rule of thumb:** 3 × 3 checks suit phones, 5 × 5 to 7 × 7 suit consoles and PCs. This example averages 37.
- **Sourced:** Godot sets this quality separately for the sun and for lamps in the project settings ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).

**Prompt phrase:**

```text
Filter the sun shadow with a 5 × 5 PCF kernel so edges are soft and even, about 3 cm wide, with no visible blocks.
```

**Neighboring words:** *kernel* (the set of nearby samples), *penumbra* (the soft edge of a shadow), *VSM* (a shadow map you can blur directly)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## PCSS

![A fence and a traveler on cobbles. Bad: Same blur everywhere: contact points look mushy. Good: PCSS: sharp at the feet, softer farther away.](images/shadows-and-occlusion/pcss.png)

**Look at:** the traveler's shadow, from the feet to the head. On the right it starts crisp and softens with distance.

**What it is:** Percentage-closer soft shadows: shadows that are sharp where objects touch and blurrier farther away.

**When to use it:** Use it for low sun, tall objects, and large lamps. Skip it on slow hardware.

**Typical value:**

- **Sourced:** in Godot, giving the sun an angular size above 0 turns this on ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** the real sun is about 0.53° wide, which gives about 1 cm of blur for each meter of distance.

**Prompt phrase:**

```text
Use contact-hardening sun shadows with a 0.5 degree light size: crisp at the feet and fence bases, clearly softer at the far end of each shadow.
```

**Neighboring words:** *contact hardening* (the same effect by name), *blocker search* (finding what casts the shadow), *penumbra* (the soft edge)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Contact shadows

![A barrel and a wheel on cobblestones. Bad: Shadow map alone: small gaps at every base. Good: Contact shadows: a short ray grounds each object.](images/shadows-and-occlusion/contact-shadows.png)

**Look at:** the line where barrels and crates meet the ground. Without it, light seems to pass under them.

**What it is:** Very short shadows traced through the screen's depth picture, to catch gaps the shadow map misses.

**When to use it:** Use them for feet, small props, and facial features such as noses and hair.

**Typical value:**

- **Sourced:** Unity uses short screen-space ray marching for this, for details that regular shadow maps fail to capture ([Unity HDRP, Contact Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Contact-Shadows.md)).
- **Rule of thumb:** keep the length between 5 and 30 cm. Longer rays start drawing false shadows.

**Prompt phrase:**

```text
Add contact shadows with a 15 cm length on the sun, so each barrel, crate, and boot has a tight dark line where it meets the cobbles.
```

**Neighboring words:** *ray marching* (walking along a ray in small steps), *screen-space shadow* (the general family), *occlusion gap* (the bright sliver you want to remove)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Cascaded shadow maps (CSM)

![A long temple hall in morning sun. Bad: One 512 map over 40 m: blurry near shadows. Good: Four cascades of 512: sharp near, coarse far.](images/shadows-and-occlusion/cascaded-shadow-maps.png)

**Look at:** the nearest column shadow. Both versions use 512-pixel maps.

**What it is:** Several shadow maps for one sun: a small sharp one near the camera and larger, coarser ones farther out.

**When to use it:** Use it for outdoor sun. Lamps and small rooms don't need it.

**Typical value:**

- **Sourced:** Godot and Unity both default to 4 splits for the sun ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** end the first cascade at 5 to 10 m, then make each one 2 to 3 times as long as the last.

**Prompt phrase:**

```text
Use 4 shadow cascades out to 150 m with splits near 7, 20, and 55 m, so shadows within arm's reach stay crisp and distant ones stay stable.
```

**Neighboring words:** *split* (the distance where one map hands over), *PSSM* (parallel-split shadow maps, the same idea), *shadow fade* (the smooth end of shadows)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Cascade blending

![The seam where a sharp shadow map meets a coarse one. Bad: Hard switch: a visible line crosses the floor. Good: Cascade blending: the change is spread out.](images/shadows-and-occlusion/cascade-blending.png)

**Look at:** the small arrow and the change in edge sharpness near it. On the right the change is gradual.

**What it is:** Mixing two neighboring shadow maps near their border so the change in sharpness doesn't show.

**When to use it:** Use it when you can see a line on the ground that moves with the camera.

**Typical value:**

- **Sourced:** Godot has a Blend Splits option for this, at the cost of some detail or speed ([Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html)).
- **Rule of thumb:** blend over the last 10% to 20% of each cascade.

**Prompt phrase:**

```text
Blend shadow cascades over the last 15% of each split so no hard line crosses the floor as the camera walks forward.
```

**Neighboring words:** *dithered transition* (mixing by a dot pattern, which is cheaper), *seam* (a visible join), *cascade debug view* (each cascade tinted a color)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Virtual shadow map

![The yard from the sun, split into 32 × 32 pages. Bad: Regular map: all 1,024 pages are drawn. Good: Virtual map: only pages the camera sees.](images/shadows-and-occlusion/virtual-shadow-map.png)

**Look at:** the lit squares. Only the parts of the map that the camera can see are drawn.

**What it is:** One huge shadow map split into small pages, where only visible pages are stored.

**When to use it:** Use it in large detailed worlds with very dense geometry. It costs more than cascades in simple scenes.

**Typical value:**

- **Sourced:** Unreal's virtual shadow maps are 16,384 × 16,384 pixels, split into 128 × 128 pages ([Epic, Virtual Shadow Maps](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine)).
- **Rule of thumb:** keep most objects still. Pages are reused until something in them moves.

**Prompt phrase:**

```text
Use virtual shadow maps for the sun with page caching on. Limit wind animation on distant trees so their pages stay cached.
```

**Neighboring words:** *page* (one small tile of the map), *clipmap* (nested squares of falling detail), *cache invalidation* (having to redraw a page)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Ray-traced shadows

![A wagon wheel in low sun. Bad: Shadow map: thin spokes break into fragments. Good: Ray-traced: every spoke casts a full shadow.](images/shadows-and-occlusion/ray-traced-shadows.png)

**Look at:** the wheel's spokes on the ground. On the left they are thinner than one shadow-map pixel, so they break up.

**What it is:** Shadows found by sending a ray from each visible point toward the light.

**When to use it:** Use them for hero shots, fine detail, and large soft lights, if the hardware supports ray tracing.

**Typical value:**

- **Sourced:** in Unity they replace shadow maps for solid objects ([Unity HDRP, Ray-traced shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Shadows.md)).
- **Rule of thumb:** one ray per pixel per light, then a denoiser. Limit it to the sun and one or two key lamps.

**Prompt phrase:**

```text
Ray trace the sun's shadow at 1 ray per pixel with a denoiser, so thin spokes and rope cast complete shadows. Keep shadow maps for small lamps.
```

**Neighboring words:** *shadow ray* (a ray that only checks for blocking), *denoiser* (a filter that removes grain), *hybrid rendering* (mixing raster and rays)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Distance field shadows

![A 2D cave lit by a lantern. Bad: Hard cutoff: shadows look like cut paper. Good: Distance field: edges soften with distance.](images/shadows-and-occlusion/distance-field-shadows.png)

**Look at:** the shadow edges beyond the ledges. They widen as they get farther from the lantern.

**What it is:** Soft shadows found by walking through a map that stores how far the nearest surface is.

**When to use it:** Use them for 2D lighting, distant buildings, and soft shadows from still objects.

**Typical value:**

- **Sourced:** Unreal builds a distance field for each mesh and uses it for soft shadows ([Epic, Distance Field Soft Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-soft-shadows-in-unreal-engine)).
- **Rule of thumb:** softness is the closest miss divided by the distance walked, times a constant between 8 and 32. Lower is softer.

**Prompt phrase:**

```text
Light the cave with one lantern using 2D distance field shadows, sharp at each ledge and softening with distance. No hard black wedges.
```

**Neighboring words:** *signed distance field* (distance to the nearest edge, negative inside), *sphere tracing* (stepping by that distance), *umbra* (the fully dark part)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Capsule shadow

![A traveler standing in open shade. Bad: No shadow in soft light: the figure floats. Good: Capsule shadow: a soft blob anchors the feet.](images/shadows-and-occlusion/capsule-shadow.png)

**Look at:** the ground under the traveler. There is no sun, so only a soft blob ties them to the floor.

**What it is:** A soft shadow made by treating a character as a few simple pill shapes.

**When to use it:** Use it for moving characters in shade or soft indoor light, where normal shadows vanish.

**Typical value:**

- **Sourced:** Unreal offers capsule shadows for characters under indirect light ([Epic, Capsule Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/capsule-shadows-in-unreal-engine)).
- **Rule of thumb:** use 5 to 10 capsules per person: feet, legs, body, and head.

**Prompt phrase:**

```text
Add indirect capsule shadows to all characters so they darken the floor within about 40 cm of their feet, even in full shade.
```

**Neighboring words:** *blob shadow* (a simple dark circle), *indirect shadow* (blocked bounced light), *proxy shape* (a simple stand-in)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Texel snapping

![A shadow edge while the camera drifts slowly. Bad: Unsnapped map: the shadow edge crawls. Good: Texel snapping: the shadow edge holds still.](images/shadows-and-occlusion/texel-snapping.gif)

**Look at:** any shadow edge. The camera drifts, but the sun and objects don't move.

**What it is:** Moving a shadow map only in whole-pixel steps, so its edges don't crawl.

**When to use it:** Use it whenever a shadow map follows the camera.

**Typical value:**

- **Rule of thumb:** round the map's position to a whole shadow pixel in light space, and keep its size fixed.
- **Sourced:** Microsoft's guide to cascaded shadow maps recommends moving the light in texel-sized steps ([Microsoft, Common Techniques to Improve Shadow Depth Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps)).

**Prompt phrase:**

```text
Stabilize the sun shadow: use a fixed-size bounding sphere per cascade and snap its origin to whole shadow texels, so edges never shimmer while walking.
```

**Neighboring words:** *shimmer* (edges that crackle in motion), *stable cascades* (the setting's usual name), *light space* (coordinates seen from the light)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Cloud shadows

![A mountain valley under drifting clouds. Bad: No cloud shadows: the light never changes. Good: Cloud shadows: patches of shade cross the land.](images/shadows-and-occlusion/cloud-shadows.gif)

**Look at:** the meadow and slopes. The clouds themselves are out of view.

**What it is:** Large soft shade patches that drift over the land, as if clouds pass overhead.

**When to use it:** Use them in open landscapes to add scale, motion, and changing focus.

**Typical value:**

- **Sourced:** Unity's cloud layer can cast shadows on the ground ([Unity HDRP, Cloud layer](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-simple-clouds-cloud-layer.md)).
- **Rule of thumb:** make patches 100 to 500 m wide, moving 5 to 15 m per second, and dim the sun by 50% to 85%.

**Prompt phrase:**

```text
Add slow cloud shadows across the valley: soft patches about 200 m wide, drifting left to right at 10 m per second, cutting the sun by 70% but not the sky light.
```

**Neighboring words:** *scrolling noise* (the cheap way to make them), *dappling* (small broken patches), *key moment* (sun breaking through on the goal)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Ambient occlusion (AO)

![Crates and barrels in open shade. Bad: No occlusion: everything looks pasted together. Good: Ambient occlusion: creases and gaps go darker.](images/shadows-and-occlusion/ambient-occlusion.png)

**Look at:** the gaps between the barrels and under the crates.

**What it is:** Darkening in creases and corners, where less surrounding light can reach.

**When to use it:** Use it in every realistic scene, and most of all in shade, where nothing else gives shape.

**Typical value:**

- **Sourced:** Unity's version works in screen space each frame and only reduces indirect light ([Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Ambient-Occlusion.md)).
- **Rule of thumb:** use a radius of 0.5 to 2 m for rooms and strength under 1. If you notice the AO, it's too strong.

**Prompt phrase:**

```text
Add ambient occlusion with a 0.8 m radius, visible only in contact areas and corners. No dark outlines around objects.
```

**Neighboring words:** *occluder* (what blocks the light), *baked AO* (saved in a texture), *RTAO* (found with rays)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## GTAO

![Screen-space occlusion in the same yard. Bad: Crude SSAO: dark halos ring every object. Good: GTAO: only real creases darken.](images/shadows-and-occlusion/gtao.png)

**Look at:** the wall around the traveler and the wheel. A halo on a wall far behind an object is always wrong.

**What it is:** Ground-truth ambient occlusion: a screen-space method that estimates how much open sky each point sees.

**When to use it:** Choose it over basic SSAO when you see dark outlines around characters.

**Typical value:**

- **Sourced:** it comes from a 2016 paper by Jimenez and others, built to match a ray-traced reference at game speed ([Activision Research, GTAO](https://www.activision.com/cdn/research/Practical_Real_Time_Strategies_for_Accurate_Indirect_Occlusion_NEW%20VERSION_COLOR.pdf)).
- **Rule of thumb:** if halos remain, lower the radius and the thickness setting before the strength.

**Prompt phrase:**

```text
Replace the SSAO with GTAO, radius 0.6 m, with thickness checks so characters don't darken the wall far behind them.
```

**Neighboring words:** *HBAO+* (NVIDIA's horizon-based version), *halo* (false dark outline), *horizon angle* (how high nearby surfaces rise)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Ambient-only occlusion

![The yard in full sun. Bad: AO on everything: sunlit stone looks dirty. Good: AO on sky light only: the sun stays clean.](images/shadows-and-occlusion/ambient-only-occlusion.png)

**Look at:** the sunny cobbles and barrel tops. Sunlight doesn't care about creases, so they should stay bright.

**What it is:** Applying AO to soft surrounding light and never to direct sun or lamps.

**When to use it:** Check this rule whenever a sunny scene looks sooty.

**Typical value:**

- **Sourced:** in Unity, screen-space AO doesn't affect direct light ([Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Ambient-Occlusion.md)).
- **Rule of thumb:** multiply AO into sky light, probes, and bounce light only. Let shadow maps handle the sun.

**Prompt phrase:**

```text
Apply AO only to indirect light. Sunlit cobbles should keep full brightness, with darkening visible only in the shade.
```

**Neighboring words:** *double darkening* (shadow and AO stacked), *direct lighting strength* (the setting that breaks this rule), *baked AO map* (often misused in base color)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Specular occlusion

![A gold cup and a chrome ball in a dark wooden box. Bad: No specular occlusion: metal glows in the dark. Good: Specular occlusion: the box blocks reflections.](images/shadows-and-occlusion/specular-occlusion.png)

**Look at:** the back of the cup and the ball. On the left they reflect bright sky straight through the wooden box.

**What it is:** Dimming reflections in places the reflected light couldn't reach.

**When to use it:** Use it for metal in recesses: armor joints, engine bays, pipes, and drawers.

**Typical value:**

- **Sourced:** Unity derives it from the ambient occlusion texture and reduces reflections in corners ([Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/ambient-occlusion-introduction.md)).
- **Rule of thumb:** if metal glows inside a dark space, add specular occlusion before you lower the reflections.

**Prompt phrase:**

```text
Enable specular occlusion so the gold cup inside the dark box reflects brown wood, not blue sky. No glowing rims in shadowed metal.
```

**Neighboring words:** *reflection leaking* (the bug it fixes), *bent normal* (the average open direction), *horizon fade* (removing reflections from below the surface)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>

## Micro-shadowing

![A cobblestone street from above in low sun. Bad: Normal map only: stones shaded, but no shadows. Good: Micro-shadows: each stone shades its neighbor.](images/shadows-and-occlusion/micro-shadowing.png)

**Look at:** the gaps between stones. On the right, each stone throws a tiny shadow away from the sun.

**What it is:** Small shadows cast by surface detail that exists only in a texture.

**When to use it:** Use it for ground, bark, brick, and cloth seen in low sun.

**Typical value:**

- **Sourced:** Unity does this for detail stored in normal and AO maps. Its sample image uses an opacity of 0.85 ([Unity HDRP, Micro Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Micro-Shadows.md)).
- **Rule of thumb:** it matters most when the sun is under 30° above the surface.

**Prompt phrase:**

```text
Turn on micro-shadows for the cobblestones at about 0.85 strength, so low sun from the left gives every stone a small shadow on its right.
```

**Neighboring words:** *height map* (the texture that stores bumps), *cavity map* (a mask for tiny gaps), *self-shadowing* (a surface shading itself)

<sub>[Example source](examples/shadows_and_occlusion.py)</sub>
