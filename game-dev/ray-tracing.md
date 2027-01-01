<!-- status: done -->
# Ray tracing

## Path tracing

![A gallery with spotlights over each painting. Bad: Direct light only, as in a basic raster pass. Good: Path tracing: bounces and floor glow included.](images/ray-tracing/path-tracing.png)

**Look at:** the ceiling and the floor between the paintings. All light there has bounced.

**What it is:** Following many random light paths through a scene, so shadows, bounces, and reflections all come from one method.

**When to use it:** Use it for final images, photo modes, and as a reference to check faster methods against. Real-time use needs a strong graphics card.

**Typical value:**

- **Sourced:** Unity's docs note that noise fades as more paths are averaged ([Unity HDRP, Understand path tracing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/path-tracing-understand.md)).
- **Rule of thumb:** use 1 to 4 paths per pixel for real time with a denoiser, and 256 to 4,096 for a still.

**Prompt phrase:**

```text
Render the gallery with full path tracing at 1,024 samples per pixel and 8 bounces, then use
it as the reference image for tuning the real-time version.
```

**Neighboring words:** *bounce* (one step of a path), *unbiased* (converges to the true result), *ground truth* (the reference image)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Denoising

![A lantern-lit tavern at 6 rays per pixel. Bad: Raw result: grain hides the whole room. Good: Denoised: same 6 rays, readable picture.](images/ray-tracing/denoising.png)

**Look at:** the wall and table. Both images come from the same six rays per pixel.

**What it is:** Rebuilding a clean picture from a grainy one, using clues such as surface direction and color.

**When to use it:** Use it with any ray-traced effect in real time.

**Typical value:**

- **Sourced:** Unity pairs its ray-traced shadows with a filter that works across space and time ([Unity HDRP, Ray-traced shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Shadows.md)).
- **Rule of thumb:** denoise lighting separately from texture, so the filter doesn't smear texture detail.

**Prompt phrase:**

```text
Denoise the lantern light at 6 samples per pixel, guided by normals, depth, and base color.
Keep wood grain and bottle edges sharp.
```

**Neighboring words:** *SVGF* (a well-known filter over space and time), *NRD* (NVIDIA's denoiser library), *guide buffer* (extra image that steers the filter)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Temporal accumulation

![A temple lit by 40 lamps, 1 random lamp per pixel. Bad: One frame at a time: grain in every picture. Good: Accumulation: 32 past frames averaged.](images/ray-tracing/temporal-accumulation.png)

**Look at:** the grain over two seconds. The scene doesn't move, so every new frame should help.

**What it is:** Averaging the current frame with earlier ones to remove noise.

**When to use it:** Use it for ray-traced light, soft shadows, and AO. Reset it where the view changes suddenly.

**Typical value:**

- **Rule of thumb:** keep 16 to 32 frames of history. More is cleaner, but light changes arrive later.
- **Sourced:** Unity can also accumulate full frames for very clean stills and video ([Unity HDRP, Multiframe rendering and accumulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Accumulation.md)).

**Prompt phrase:**

```text
Accumulate up to 32 frames of lighting. Reuse history by motion, and drop it wherever depth
or surface direction no longer match.
```

**Neighboring words:** *history buffer* (the stored past), *ghosting* (old image trailing behind), *history rejection* (throwing away bad past data)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Importance sampling

![A still life lit by a sky photo with a tiny bright sun. Bad: Random directions: most rays miss the sun. Good: Importance sampling: more rays go to the sun.](images/ray-tracing/importance-sampling.png)

**Look at:** the tabletop. Both images use 16 rays per pixel.

**What it is:** Sending more rays where the light is likely to come from.

**When to use it:** Use it everywhere rays are random, above all with a bright sun in a sky picture.

**Typical value:**

- **Rule of thumb:** ask where most light comes from: bright lights, or the shiny direction. Aim there first.
- **Sourced:** Blender's world settings call this Multiple Importance for the sky ([Blender manual, World Settings](https://docs.blender.org/manual/en/4.1/render/cycles/world_settings.html)).

**Prompt phrase:**

```text
Importance sample the HDRI by brightness so the small sun gets most of the rays. The table
must be free of grain at 16 samples per pixel.
```

**Neighboring words:** *probability density* (how likely each direction is), *variance* (the math word for noise), *cosine sampling* (favoring rays straight out from a surface)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Multiple importance sampling (MIS)

![Four steel plates under four lights of different size. Bad: Light sampling only: big lights turn to noise. Good: MIS, same ray count: clean on every plate.](images/ray-tracing/multiple-importance-sampling.png)

**Look at:** the large blue light on the top, shiniest plate. Both sides use the same number of rays.

**What it is:** Combining two ways of choosing rays and trusting whichever suits each spot better.

**When to use it:** Use it when a scene mixes sharp and rough materials with small and large lights.

**Typical value:**

- **Sourced:** it comes from Eric Veach and Leonidas Guibas in 1995. This is our own version of their plate test ([Stanford, Optimally Combining Sampling Techniques](https://graphics.stanford.edu/papers/combine/)).
- **Rule of thumb:** combine light sampling with material sampling. Those two cover most scenes.

**Prompt phrase:**

```text
Use multiple importance sampling between light and material sampling, so both the tiny lamp
on the rough plate and the big lamp on the mirror plate come out clean.
```

**Neighboring words:** *next event estimation* (aiming a ray at a light each bounce), *balance heuristic* (the rule for weighting), *light sampling* (choosing points on lights)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Blue noise sampling

![A soft shadow drawn with 1 ray per pixel. Bad: White noise: random clumps look blotchy. Good: Blue noise: same ray count, even fine grain.](images/ray-tracing/blue-noise-sampling.png)

**Look at:** the zoomed square of the soft shadow. Same number of rays, different scatter.

**What it is:** Spreading random samples evenly so the leftover grain is fine and regular.

**When to use it:** Use it for soft shadows, fog, AO, and dithering at very low ray counts.

**Typical value:**

- **Rule of thumb:** a 128 × 128 repeating blue noise texture is enough. Shift it each frame.
- **Sourced:** NVIDIA publishes ready-made versions that are also even over time ([NVIDIA, Spatiotemporal Blue Noise](https://developer.nvidia.com/blog/rendering-in-real-time-with-spatiotemporal-blue-noise-textures-part-1/)).

**Prompt phrase:**

```text
Drive the soft shadow rays with a tiled 128 px blue noise texture, offset every frame, so 1
ray per pixel looks like fine film grain, not blotches.
```

**Neighboring words:** *white noise* (fully random), *low-discrepancy sequence* (evenly spread numbers), *dithering* (hiding steps with a pattern)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Firefly clamping

![A glass decanter in lamplight. Bad: Unclamped: a few extreme rays leave white dots. Good: Clamped: dots gone, tiny loss of sparkle.](images/ray-tracing/firefly-clamping.png)

**Look at:** the lone white dots on the wood and glass.

**What it is:** Limiting how bright a single random ray can be, so it can't leave a white dot.

**When to use it:** Use it with glass, chrome, and small bright lamps. Raise the limit if the picture gets dull.

**Typical value:**

- **Sourced:** Unity's path tracer has a Maximum Intensity for this and warns that it can darken the image ([Unity HDRP, Path tracing reference](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-path-tracing.md)).
- **Rule of thumb:** clamp only bounced light, and start at about 10 times the brightness of white.

**Prompt phrase:**

```text
Clamp indirect samples to remove the fireflies around the decanter, but leave direct
highlights alone so the glass still sparkles.
```

**Neighboring words:** *outlier* (a sample far from the rest), *caustics* (focused light, a common cause), *energy loss* (light removed by the clamp)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Ray offset

![Planets rendered far from the world origin. Bad: No offset: rays hit the surface they left. Good: Ray offset: start slightly above the surface.](images/ray-tracing/ray-offset.png)

**Look at:** the speckled bands on the planets. The rays are hitting the surface they started from.

**What it is:** Starting a ray a tiny distance above the surface, so rounding errors don't make it hit itself.

**When to use it:** Use it for every secondary ray, and scale it in large worlds.

**Typical value:**

- **Rule of thumb:** scale the offset with distance from the world origin. A fixed 1 mm works near it and fails far away.
- **Sourced:** this example uses 32-bit numbers 6,000 units from the origin, where the smallest step is about 0.0005 units.

**Prompt phrase:**

```text
Fix the ray-tracing acne on distant planets: offset ray origins along the surface normal,
scaled to floating-point precision, and render relative to the camera.
```

**Neighboring words:** *self-intersection* (a ray hitting its own surface), *epsilon* (a tiny safety value), *camera-relative rendering* (keeping numbers small)

<sub>[Example source](examples/ray_tracing.py)</sub>

## BVH

![One ray crossing a field of 600 triangles. Bad: No BVH: the ray tests all 600 triangles. Good: BVH: boxes rule out nearly everything first.](images/ray-tracing/bvh.png)

**Look at:** the number of tests. Dashed boxes were rejected, along with everything inside them.

**What it is:** Bounding volume hierarchy: nested boxes that let a ray skip most of a scene.

**When to use it:** Everything ray-traced uses one. It matters to you when objects are huge, overlapping, or stretched, because their boxes waste time.

**Typical value:**

- **Rule of thumb:** tests grow roughly with the logarithm of the triangle count, so ten times the triangles is not ten times the cost.
- **Sourced:** graphics hardware builds and walks these trees through the DirectX and Vulkan ray-tracing interfaces ([Microsoft, DirectX Raytracing spec](https://microsoft.github.io/DirectX-Specs/d3d/Raytracing.html)).

**Prompt phrase:**

```text
Speed up the ray tracing: split long diagonal meshes, avoid large overlapping objects, and
leave small debris out of the BVH.
```

**Neighboring words:** *traversal* (walking the tree), *bounding box* (the simple box around a shape), *SAH* (a rule for building good trees)

<sub>[Example source](examples/ray_tracing.py)</sub>

## TLAS and BLAS

![Code that updates 500 moving barrels for ray tracing. Bad: Rebuilds every mesh tree on every frame. Good: Refits one top tree; mesh trees are reused.](images/ray-tracing/tlas-and-blas.png)

**Look at:** the highlighted lines. The good version builds the barrel once and moves only its placement.

**What it is:** The two levels of a ray-tracing tree: one tree per mesh (BLAS) and one tree of placed objects (TLAS).

**When to use it:** Think in these terms when many copies move. Rigid objects need only a new placement.

**Typical value:**

- **Sourced:** the spec calls them bottom-level and top-level acceleration structures ([Microsoft, DirectX Raytracing spec](https://microsoft.github.io/DirectX-Specs/d3d/Raytracing.html)).
- **Rule of thumb:** rebuild the top level every frame. Refit a mesh tree only when the mesh bends, and rebuild it now and then.

**Prompt phrase:**

```text
Build one BLAS for the barrel mesh and place 500 instances in the TLAS. Per frame, update
only the instance transforms.
```

**Neighboring words:** *instance* (a placed copy), *refit* (updating boxes without rebuilding), *compaction* (shrinking a tree in memory)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Ray query (inline ray tracing)

![HLSL that asks one question: is this point in shadow?. Bad: Full pipeline: runs shaders just to say yes or no. Good: Ray query: stops at the first hit, in place.](images/ray-tracing/ray-query.png)

**Look at:** the flags. The good version ends at the first thing in the way.

**What it is:** Tracing a ray directly inside a normal shader, with no separate hit programs.

**When to use it:** Use it for yes-or-no questions such as shadows and AO. Use the full pipeline when hits need many different materials.

**Typical value:**

- **Sourced:** DirectX adds this with RayQuery and TraceRayInline in shader model 6.5 ([Microsoft, DirectX Raytracing spec](https://microsoft.github.io/DirectX-Specs/d3d/Raytracing.html)).
- **Rule of thumb:** for shadow rays, always set the accept-first-hit flag.

**Prompt phrase:**

```text
Write the sun shadow as an inline ray query with ACCEPT_FIRST_HIT_AND_END_SEARCH and
CULL_NON_OPAQUE. Return 1 if nothing was hit.
```

**Neighboring words:** *any-hit shader* (runs on possible hits, such as leaves), *closest-hit shader* (runs on the nearest hit), *payload* (data carried by a ray)

<sub>[Example source](examples/ray_tracing.py)</sub>

## Ray-traced refraction

![A glass decanter in front of a striped cloth. Bad: Alpha blending: glass is just a pale film. Good: Ray-traced: glass bends and flips the stripes.](images/ray-tracing/ray-traced-refraction.png)

**Look at:** the red stripes inside the glass. Real glass bends them and turns them around.

**What it is:** Glass or water that truly bends the view behind it.

**When to use it:** Use it for bottles, lenses, crystals, and close water. For flat windows, plain transparency is fine.

**Typical value:**

- **Sourced:** how much light bends depends on the index of refraction ([Unity HDRP, Refraction](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/understand-refraction.md)).
- **Rule of thumb:** use 1.33 for water, 1.5 for glass, and 2.4 for diamond.

**Prompt phrase:**

```text
Ray trace the decanter as solid glass, index of refraction 1.5, at least 8 bounces, so the
striped cloth appears bent and flipped through it.
```

**Neighboring words:** *index of refraction* (how strongly a material bends light), *total internal reflection* (light trapped inside), *alpha blending* (simple see-through mixing)

<sub>[Example source](examples/ray_tracing.py)</sub>
