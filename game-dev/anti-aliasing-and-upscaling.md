<!-- status: done -->
# Anti-aliasing and upscaling

## Supersampling

![A harbor with ropes and masts. Bad: 1 sample per pixel: ropes break into dashes. Good: 16 samples per pixel: ropes stay whole.](images/anti-aliasing-and-upscaling/supersampling.png)

**Look at:** thin wires and edges in the zoom. The right is smooth everywhere.

**What it is:** Drawing the picture larger than the screen and shrinking it.

**When to use it:** Use it for screenshots, trailers, and as the reference to compare other methods with.

**Typical value:**

- **Sourced:** Godot does it when the 3D scale is above 1.0 ([Godot, 3D antialiasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html)).
- **Rule of thumb:** 2× in each direction means 4 times the pixels, so about 4 times the drawing work.

**Prompt phrase:**

```text
Render trailers at 4× supersampling (2× width and height) and scale down with a good filter.
```

**Neighboring words:** *SSAA* (the short name), *downsampling* (shrinking a picture), *ground truth* (the correct result you compare with)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## FXAA

![The same harbor on a low-end laptop. Bad: No filter: stair steps on every edge. Good: FXAA: one cheap pass softens the steps.](images/anti-aliasing-and-upscaling/fxaa.png)

**Look at:** edges and text. Both get softer.

**What it is:** A fast filter that finds jagged edges in the finished picture and blurs them.

**When to use it:** Use it on weak hardware or when nothing else fits. It can't restore missing thin lines.

**Typical value:**

- **Sourced:** Godot says it runs faster than any other kind ([Godot, 3D antialiasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html)). Unity says it slightly blurs the picture ([Unity HDRP, Anti-aliasing in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Anti-Aliasing.md)).
- **Rule of thumb:** it costs well under 1 ms on most GPUs. Run it after tone mapping and before the interface.

**Prompt phrase:**

```text
Offer FXAA as the low setting. Run it after tone mapping and draw text afterwards, so it
stays sharp.
```

**Neighboring words:** *edge detection* (finding strong changes), *post-process AA* (methods that only see the finished picture), *jaggies* (stair steps on edges)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## SMAA

![A shop sign next to sloped roofs. Bad: FXAA: smooths edges, but smears the sign too. Good: SMAA: follows edge shapes, letters stay crisp.](images/anti-aliasing-and-upscaling/smaa.png)

**Look at:** slanted edges. They are smooth, and the texture stays sharp.

**What it is:** A filter that recognizes edge shapes and blends only along them.

**When to use it:** Use it when FXAA is too blurry and temporal methods smear too much.

**Typical value:**

- **Sourced:** Unity says it is much sharper than FXAA and suits flat, cartoon-like art ([Unity HDRP, Anti-aliasing in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Anti-Aliasing.md)).
- **Rule of thumb:** costs a little more than FXAA. It doesn't fix flicker on thin or shiny things.

**Prompt phrase:**

```text
Use SMAA at high quality for the clean, non-temporal option, with specular anti-aliasing in
the materials for shiny surfaces.
```

**Neighboring words:** *morphological* (based on shapes), *blend weights* (how much each neighbor counts), *shimmer* (flicker while moving)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## MSAA

![Three hammered gold coins. Bad: No MSAA: coin outlines are stair steps. Good: MSAA 4x: outlines smooth, sparkle inside stays.](images/anti-aliasing-and-upscaling/msaa.png)

**Look at:** the model edges and the texture inside. Only the edges change.

**What it is:** Taking several samples at object edges, but coloring each object only once per pixel.

**When to use it:** Use it for forward rendering, VR, and clean shapes. It doesn't help inside textures or on shiny spots.

**Typical value:**

- **Sourced:** Godot recommends 2× or 4×, since 8× is usually too costly ([Godot, 3D antialiasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html)).
- **Rule of thumb:** use 4× as the normal setting and 2× on weaker machines.

**Prompt phrase:**

```text
Use 4× MSAA in the forward renderer, with alpha to coverage for leaves and specular
anti-aliasing for metal.
```

**Neighboring words:** *resolve* (joining the samples into one pixel), *coverage* (how much of a pixel a shape fills), *deferred* (a renderer where MSAA is costly)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Temporal anti-aliasing (TAA)

![The harbor, camera standing still. Bad: One frame: ropes break up and flicker. Good: TAA: 16 slightly shifted frames, averaged.](images/anti-aliasing-and-upscaling/temporal-anti-aliasing.png)

**Look at:** thin lines in the zoom. On the right they are complete and calm.

**What it is:** Smoothing edges by mixing each frame with the ones before it.

**When to use it:** Use it for detailed 3D scenes. Watch for trails behind moving things.

**Typical value:**

- **Sourced:** Godot warns about ghosting on moving objects ([Godot, 3D antialiasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html)).
- **Rule of thumb:** mix in 5 to 10% of the new frame each time, which averages about 10 to 20 frames.

**Prompt phrase:**

```text
Use TAA with 8 jitter positions, a 10% new-frame weight, neighborhood clamping, and light
sharpening afterwards.
```

**Neighboring words:** *history buffer* (the stored result so far), *ghosting* (trails), *reprojection* (finding where a pixel was last frame)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Sub-pixel jitter

![One pixel on the edge of a red roof, 8 frames. Bad: Always the center: 8 frames, same wrong answer. Good: Jittered: 6 of 8 samples hit, so 75% red.](images/anti-aliasing-and-upscaling/sub-pixel-jitter.png)

**Look at:** the sample points. On the right they spread over the whole pixel.

**What it is:** Moving the camera by less than one pixel each frame, so every frame sees slightly different points.

**When to use it:** Use it with TAA and temporal upscaling. Remove it from the motion vectors, or everything shakes.

**Typical value:**

- **Sourced:** AMD lists correct jitter among the needs of its upscaler ([FSR 3 documentation](https://gpuopen.com/manuals/fidelityfx_sdk/techniques/super-resolution-interpolation/)).
- **Rule of thumb:** use a Halton (2, 3) sequence of 8 to 16 points. Upscaling needs more: 8 times the scale squared.

**Prompt phrase:**

```text
Jitter the projection by a Halton (2,3) sequence, 8 points at native size and 32 at 2×
upscaling, and leave it out of motion vectors.
```

**Neighboring words:** *Halton sequence* (points that spread evenly), *projection matrix* (where the shift is added), *phase count* (how many positions)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Motion vectors

![A boat sailing right, frame 30. Bad: No motion vectors: the boat smears as it moves. Good: Motion vectors: history follows the boat.](images/anti-aliasing-and-upscaling/motion-vectors.png)

**Look at:** the colors behind the moving character. They show direction and speed.

**What it is:** A picture that stores how far each pixel moved since the last frame.

**When to use it:** Use them for TAA, upscaling, frame generation, and motion blur.

**Typical value:**

- **Sourced:** Unity compares each object's position in this frame and the last one ([Unity HDRP, Motion vectors](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Motion-Vectors.md)).
- **Rule of thumb:** include animated characters, wind-blown plants, and scrolling textures. Missing vectors cause trails.

**Prompt phrase:**

```text
Write per-pixel motion vectors for everything that moves, including skinned characters and
wind-bent grass, using last frame's bones and wind time.
```

**Neighboring words:** *optical flow* (guessing motion from pictures), *velocity buffer* (another name), *previous-frame matrix* (where the object was)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## History clamping

![The town just behind a passing boat. Bad: Old history kept: a ghost boat trails behind. Good: History limited to nearby colors: no ghost.](images/anti-aliasing-and-upscaling/history-clamping.png)

**Look at:** the area behind the moving object. The trail is gone on the right.

**What it is:** Limiting old colors to what the pixel's neighbors show now, which removes trails.

**When to use it:** Use it in every temporal method. Too strict brings flicker back.

**Typical value:**

- **Rule of thumb:** use the mean and about 1 to 1.25 standard deviations of the 3 × 3 neighbors, in YCoCg color.

**Prompt phrase:**

```text
Clip the TAA history to the 3 × 3 neighborhood's mean plus or minus 1.25 standard deviations
in YCoCg.
```

**Neighboring words:** *disocclusion* (an area that was hidden last frame), *variance clipping* (the version with standard deviations), *YCoCg* (brightness and color kept apart)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Temporal upscaling

![The harbor drawn at a quarter of the pixels. Bad: Stretched from 540p: soft and jagged. Good: Temporal upscaling: detail from past frames.](images/anti-aliasing-and-upscaling/temporal-upscaling.png)

**Look at:** fine lines and texture. Both start from the same small picture.

**What it is:** Building a large, sharp picture from smaller frames over time.

**When to use it:** Use it to win speed at 1440p and 4K. DLSS, FSR, XeSS, and TSR are all of this kind.

**Typical value:**

- **Sourced:** FSR's modes are 1.5× (Quality), 1.7× (Balanced), 2× (Performance), and 3× (Ultra Performance) per side ([FSR upscaler documentation](https://gpuopen.com/manuals/fsr_sdk/techniques/super-resolution-upscaler/)).
- **Rule of thumb:** use 1.5× at 1080p and 1440p, and 2× at 4K.

**Prompt phrase:**

```text
Render at 1440p and upscale to 4K in the 1.5× quality mode, with jitter, motion vectors, a
reactive mask, and mip bias set.
```

**Neighboring words:** *internal resolution* (the size you draw at), *DLSS* (NVIDIA's version), *TSR* (the version in Unreal Engine)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Dynamic resolution

![A 20 second fight, 60 fps target. Bad: Fixed 4K: frames miss the 16.7 ms limit. Good: Resolution drops in the fight, time stays flat.](images/anti-aliasing-and-upscaling/dynamic-resolution.png)

**Look at:** the frame times. The right gets a little softer instead of slower.

**What it is:** Lowering the drawing size for a moment when the scene gets heavy.

**When to use it:** Use it to hold a steady frame rate on fixed hardware. It helps only when the GPU is the slow part.

**Typical value:**

- **Sourced:** Unity advises keeping the screen percentage above 50% ([Unity HDRP, Dynamic resolution](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Dynamic-Resolution.md)).
- **Rule of thumb:** move between 70 and 100% in small steps, and lower it faster than you raise it.

**Prompt phrase:**

```text
Keep 60 fps with dynamic resolution between 70% and 100%, aiming for 15 ms of GPU time,
dropping fast and rising slowly.
```

**Neighboring words:** *screen percentage* (the current size), *GPU time* (how long drawing takes), *headroom* (spare time in a frame)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Frame generation

![Button press to picture, on a time line. Bad: From 30 fps: smooth, but reacts after 100 ms. Good: From 60 fps: smooth, and reacts after 50 ms.](images/anti-aliasing-and-upscaling/frame-generation.png)

**Look at:** the steps between pictures. The right has one extra picture between each pair.

**What it is:** Making extra in-between frames from two real ones, using motion.

**When to use it:** Use it when the game already runs well and the screen is 120 Hz or faster. It doesn't make controls react sooner.

**Typical value:**

- **Sourced:** AMD's version works from its upscaler's data and optical flow ([AMD FSR 3](https://gpuopen.com/fidelityfx-superresolution-3/)).
- **Rule of thumb:** start from at least 60 real fps. Combine it with a low-latency mode.

**Prompt phrase:**

```text
Offer frame generation as an option above 60 real fps, draw the interface at full rate on
top, and turn on the low-latency mode with it.
```

**Neighboring words:** *interpolation* (making pictures in between), *latency* (delay after input), *optical flow* (motion guessed from pictures)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Mip bias

![A brick street, upscaled from 1080p to 4K. Bad: Default bias: textures picked for 1080p, soft. Good: Bias -1: textures picked for 4K, crisp.](images/anti-aliasing-and-upscaling/mip-bias.png)

**Look at:** the texture in the zoom. The left is blurry, the right clear.

**What it is:** Telling textures to use a sharper copy than normal, to match the final size and not the drawing size.

**When to use it:** Use it with upscaling. Without upscaling a negative bias makes textures shimmer.

**Typical value:**

- **Sourced:** AMD lists the correct mip bias as a required step ([FSR 3 documentation](https://gpuopen.com/manuals/fidelityfx_sdk/techniques/super-resolution-interpolation/)).
- **Rule of thumb:** use log2(drawing width ÷ screen width), often minus 1. For 1440p to 4K, that is about -0.6 to -1.6.

**Prompt phrase:**

```text
Set the texture mip bias to log2(render width / output width) - 1 when upscaling, and leave
it out for noise and lookup textures.
```

**Neighboring words:** *mipmap* (smaller copies of a texture), *anisotropic filtering* (sharper textures at an angle), *shimmer* (flicker from too much detail)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Native-resolution UI

![A health bar over an upscaled game. Bad: UI upscaled with the game: blurry letters. Good: UI drawn last, at full screen resolution.](images/anti-aliasing-and-upscaling/native-resolution-ui.png)

**Look at:** the small text. It is only crisp on the right.

**What it is:** Drawing the interface at full screen size after the scene has been upscaled.

**When to use it:** Use it whenever the scene is drawn smaller than the screen.

**Typical value:**

- **Sourced:** Unity has a page of advice for interfaces in its renderer ([Unity HDRP, UI in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/best-practices-for-ui-in-hdrp.md)).
- **Rule of thumb:** upscale, then tone map, then draw the interface with no jitter and no film grain.

**Prompt phrase:**

```text
Upscale the 3D scene first, then draw all text, icons, and markers at native 4K, without
jitter, grain, or motion blur.
```

**Neighboring words:** *compositing* (laying pictures on top of each other), *overlay* (a layer above the scene), *paper white* (the brightness of white in HDR)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>

## Reactive mask

![Sparks from a grinder, after upscaling. Bad: No mask: thin sparks average away. Good: Reactive mask: sparks use the newest frame.](images/anti-aliasing-and-upscaling/reactive-mask.png)

**Look at:** the sparks and smoke. The left smears them away.

**What it is:** A picture that marks see-through or glowing pixels, so the upscaler trusts old frames less there.

**When to use it:** Use it for particles, glass, holograms, and moving textures, which have no motion vectors.

**Typical value:**

- **Sourced:** AMD's upscaler takes a reactive mask as an input ([FSR 3 documentation](https://gpuopen.com/manuals/fidelityfx_sdk/techniques/super-resolution-interpolation/)).
- **Rule of thumb:** write the particle's alpha, limited to about 0.9.

**Prompt phrase:**

```text
Write particles, sparks, and glass into the reactive mask using their alpha, at most 0.9, so
they don't smear in the upscaler.
```

**Neighboring words:** *alpha* (how solid a pixel is), *composition mask* (a second mask for reflections), *transparent pass* (where see-through things are drawn)

<sub>[Example source](examples/anti_aliasing_and_upscaling.py)</sub>
