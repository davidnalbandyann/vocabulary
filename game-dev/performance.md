<!-- status: done -->
# Performance

## Frame budget

![One frame of a 60 fps game, 16.7 ms. Bad: Nobody set limits: 23.4 ms, so it misses. Good: Each part has a limit: 14.6 ms, with room left.](images/performance/frame-budget.png)

**Look at:** the white marks. On the right each part stays inside its limit.

**What it is:** The time one frame may take, shared out between the parts of the game.

**When to use it:** Set it at the start of the project and check it every week.

**Typical value:**

- **Rule of thumb:** 60 fps gives 16.7 ms, 30 fps 33.3, 120 fps 8.3. Plan to use only about 85 to 90%.

**Prompt phrase:**

```text
Target 60 fps on Steam Deck with 14.5 ms of GPU time: shadows 3.2, objects 4.4, lighting 3.2, effects 2.4, post 1.3. Warn in the build when a part goes over.
```

**Neighboring words:** *headroom* (time left over), *target hardware* (the weakest machine you support), *over budget* (too slow)

<sub>[Example source](examples/performance.py)</sub>

## CPU-bound and GPU-bound

![A city scene runs at 38 fps. Bad: Guess: lower the resolution. Still 38 fps. Good: Measure: the CPU is late, so fix the CPU.](images/performance/cpu-bound-gpu-bound.png)

**Look at:** the longer bar in each box. Only shortening that one helps.

**What it is:** Which part finishes last, the processor or the graphics card, and so sets your speed.

**When to use it:** Find out first, before you optimize anything.

**Typical value:**

- **Sourced:** Godot's advice is to find the bottleneck, the slowest part, and work on that ([Godot, CPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html)).
- **Rule of thumb:** halve the resolution. If the frame rate stays the same, the CPU is the limit.

**Prompt phrase:**

```text
Measure CPU and GPU time separately in the market scene and tell me which one is the limit before you suggest any fix.
```

**Neighboring words:** *bottleneck* (the slowest part), *frame time* (milliseconds per frame), *main thread* (the core that runs the game's logic)

<sub>[Example source](examples/performance.py)</sub>

## GPU profiling

![The frame costs 24 ms: why?. Bad: Total only: you guess what to change. Good: Time per pass: hair shadows cost 9.8 ms.](images/performance/gpu-profiling.png)

**Look at:** the red row. One group of objects costs almost half the frame.

**What it is:** Measuring how long each drawing step takes on the graphics card.

**When to use it:** Use it before and after every change, on the real target device.

**Typical value:**

- **Sourced:** Godot suggests external GPU profilers next to its own ([Godot, General optimization](https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html)).
- **Rule of thumb:** measure the same view 3 times in a finished build. Start with any pass above 20% of the frame.

**Prompt phrase:**

```text
Capture the frame in RenderDoc or PIX, list every pass over 0.5 ms with its cost, and suggest one fix for the largest.
```

**Neighboring words:** *pass* (one drawing step), *capture* (a saved frame to study), *marker* (a name that shows up in the tool)

<sub>[Example source](examples/performance.py)</sub>

## Draw call batching

![Forty crates in a yard. Bad: One draw call per crate: 40 orders to the GPU. Good: Same material grouped: 2 orders, same picture.](images/performance/draw-call-batching.png)

**Look at:** the number of orders. The picture stays the same.

**What it is:** Joining many small drawing orders into a few large ones.

**When to use it:** Use it when the CPU is the limit and many objects share a material.

**Typical value:**

- **Sourced:** Godot explains that batching also cuts costly state changes ([Godot, GPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html)).
- **Rule of thumb:** share materials, use one texture atlas, and use instancing for more than about 20 equal objects.

**Prompt phrase:**

```text
Reduce the market from 4,000 to under 800 draw calls: share materials between props, and use instancing for crates, barrels, and grass.
```

**Neighboring words:** *draw call* (one order to draw), *instancing* (many copies in one order), *state change* (switching material or texture)

<sub>[Example source](examples/performance.py)</sub>

## Overdraw

![Smoke over a street, heat map of repeated work. Bad: Big empty cards: pixels are painted 15 times. Good: Tight, fewer cards: 3 times at most.](images/performance/overdraw.png)

**Look at:** the white area. Those pixels are painted again and again.

**What it is:** Painting the same pixel several times in one frame.

**When to use it:** Look for it in smoke, leaves, and the interface, above all on phones.

**Typical value:**

- **Sourced:** Godot advises using as few see-through objects as possible ([Godot, Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html)).
- **Rule of thumb:** aim for 2 to 3 times on average, and at most 6 to 8 in thick smoke.

**Prompt phrase:**

```text
Cut smoke overdraw to 4 times at most: fewer and tighter cards, half resolution, and no empty corners in the texture.
```

**Neighboring words:** *fill rate* (how many pixels can be painted), *see-through sorting* (drawing far things first), *tight mesh* (a card cut close to its shape)

<sub>[Example source](examples/performance.py)</sub>

## Depth prepass

![Three houses, one in front of another. Bad: Drawn back to front: hidden walls are shaded. Good: Depth first: only visible pixels are shaded.](images/performance/depth-prepass.png)

**Look at:** the houses in the back. On the right only their visible parts are colored.

**What it is:** Drawing only distances first, so hidden surfaces are never colored.

**When to use it:** Use it when materials are costly and many objects overlap.

**Typical value:**

- **Sourced:** Godot does this by default in its Forward+ and Mobile renderers ([Godot, Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html)).
- **Rule of thumb:** it helps when objects cover each other more than about twice. Leave out tiny objects.

**Prompt phrase:**

```text
Add a depth prepass for large solid objects, then shade with an equal-depth test, so every pixel is colored once.
```

**Neighboring words:** *early-Z* (the card skipping hidden pixels), *Z-buffer* (a picture of distances), *occlusion* (one thing hiding another)

<sub>[Example source](examples/performance.py)</sub>

## Async compute

![What the GPU does during shadow drawing. Bad: One queue: lighting math waits for shadows. Good: Second queue: both run at once, 3.5 ms saved.](images/performance/async-compute.png)

**Look at:** the second row. On the right it is used during the shadows.

**What it is:** Running calculations on the graphics card at the same time as drawing.

**When to use it:** Use it beside shadow and depth drawing, which leave the calculation units free.

**Typical value:**

- **Rule of thumb:** expect to save 5 to 15% of the frame. Too much of it slows the drawing it runs beside, so measure.

**Prompt phrase:**

```text
Move ambient occlusion and fog to the async compute queue during shadow drawing, and show me the time of both queues before and after.
```

**Neighboring words:** *queue* (a line of work for the GPU), *barrier* (a point where one waits for another), *utilization* (how busy the units are)

<sub>[Example source](examples/performance.py)</sub>

## Shader precompilation

![First minute of a new game. Bad: Shaders built on first use: a freeze each time. Good: Built while loading: smooth from the start.](images/performance/shader-precompilation.png)

**Look at:** the red spikes. On the right they are gone.

**What it is:** Building all the small graphics programs before play, not at first use.

**When to use it:** Use it on PC and phones. Consoles can ship them finished.

**Typical value:**

- **Sourced:** Unreal Engine works out which ones may be needed at load time, and calls it PSO precaching ([Epic, PSO precaching](https://dev.epicgames.com/documentation/en-us/unreal-engine/pso-precaching-for-unreal-engine)). Godot uses ubershaders and pipeline precompilation ([Godot, Pipeline compilations](https://docs.godotengine.org/en/stable/tutorials/performance/pipeline_compilations.html)).
- **Rule of thumb:** show progress when it takes longer than about 10 seconds, and keep the result until the driver changes.

**Prompt phrase:**

```text
Compile all pipelines during loading with a progress bar, save the cache, and use a general shader if one is still missing, so nothing stops the game.
```

**Neighboring words:** *PSO* (a complete drawing setup), *ubershader* (one large shader that covers all cases), *hitch* (a short freeze)

<sub>[Example source](examples/performance.py)</sub>

## Frame pacing

![Both games show 30 frames per second. Bad: Uneven: 17 ms, then 50 ms. It stutters. Good: Even: one new picture every 33 ms.](images/performance/frame-pacing.png)

**Look at:** the width of the boxes. The right shows each picture equally long.

**What it is:** Showing frames at even intervals, not just enough of them.

**When to use it:** Check it when a game feels rough although the frame rate looks fine.

**Typical value:**

- **Sourced:** Godot explains the difference between jitter and stutter ([Godot, Jitter, stutter and input lag](https://docs.godotengine.org/en/stable/tutorials/rendering/jitter_stutter.html)).
- **Rule of thumb:** a steady 30 is better than 35 to 55 going up and down. Aim for changes under 2 ms.

**Prompt phrase:**

```text
Lock to 30 fps with even 33.3 ms frames on 60 Hz screens. Show a graph of time between frames, not the average.
```

**Neighboring words:** *stutter* (a visible stop), *V-sync* (waiting for the screen), *variable refresh rate* (a screen that waits for the game)

<sub>[Example source](examples/performance.py)</sub>

## 1% low

![Two builds, both average 60 fps. Bad: Average only: the freezes stay hidden. Good: 1% low shown: 14 fps, so the hitches are found.](images/performance/one-percent-low.png)

**Look at:** the spikes in the graph. The average hides them.

**What it is:** The frame rate during the slowest 1% of frames.

**When to use it:** Report it together with the average.

**Typical value:**

- **Rule of thumb:** it should stay above 60 to 70% of the average. Look for single freezes over 50 ms too.

**Prompt phrase:**

```text
Report the average, 1% low, and longest frame for a 60 second run through the market, and list what happened in each freeze.
```

**Neighboring words:** *percentile* (a value that a share of results stay under), *spike* (one slow frame), *frame time graph* (every frame as a bar)

<sub>[Example source](examples/performance.py)</sub>

## Variable rate shading

![How much work each part of a race gets. Bad: Every pixel shaded, even in the blurred road. Good: Full detail in the middle, less in the blur.](images/performance/variable-rate-shading.png)

**Look at:** the colors. Red areas get full detail, green ones far less.

**What it is:** Coloring some areas of the picture more coarsely, where you won't notice.

**When to use it:** Use it for VR edges, motion blur, dark areas, and fog.

**Typical value:**

- **Sourced:** Godot can control it with a density map ([Godot, Variable rate shading](https://docs.godotengine.org/en/stable/tutorials/3d/variable_rate_shading.html)).
- **Rule of thumb:** full detail in the middle and on edges, 2 × 2 near the border, 4 × 4 only in strong blur. Edges of shapes stay sharp.

**Prompt phrase:**

```text
Use full-rate shading in the central 50%, 2 × 2 around it, and 4 × 4 at the borders while driving fast. Keep the car and text at full rate.
```

**Neighboring words:** *foveated rendering* (detail where the eye looks), *shading rate* (pixels per color sample), *density map* (a picture of the rates)

<sub>[Example source](examples/performance.py)</sub>

## Object pooling

![Memory during a machine gun burst. Bad: New bullet each shot: cleanup freezes the game. Good: 200 bullets made once and used again.](images/performance/object-pooling.png)

**Look at:** the saw teeth. Each drop is a cleanup that freezes the game.

**What it is:** Making objects once and using them again, instead of creating and deleting them.

**When to use it:** Use it for bullets, effects, sounds, and enemies that come and go often.

**Typical value:**

- **Sourced:** Unity's manual says pooling reduces garbage collection and CPU load ([Unity, Pooling and reusing objects](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/performance-memory/managed-memory/optimizing-code-managed-memory/reusable-code)).
- **Rule of thumb:** size the pool for the busiest moment plus 20%. Reset every value when an object goes back.

**Prompt phrase:**

```text
Pool 200 bullets and 60 impact effects, reset them on return, and create no new memory during fights.
```

**Neighboring words:** *garbage collection* (automatic cleanup of memory), *allocation* (asking for new memory), *warm-up* (filling the pool while loading)

<sub>[Example source](examples/performance.py)</sub>

## Data-oriented design

![Moving 10,000 enemies each frame. Bad: Objects: positions hidden among unused data. Good: Arrays: positions packed side by side.](images/performance/data-oriented-design.png)

**Look at:** the green cells. On the right every loaded cell is used.

**What it is:** Arranging data the way the processor reads it: the same kind of value side by side.

**When to use it:** Use it for thousands of similar things, such as enemies, bullets, or particles. Not for menus.

**Typical value:**

- **Sourced:** Godot explains that speed can depend strongly on whether data is already in the CPU's cache ([Godot, CPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html)).
- **Rule of thumb:** a cache line is 64 bytes on most processors. Expect it to be several times faster for large simple loops.

**Prompt phrase:**

```text
Store positions, speeds, and health of 10,000 enemies in separate arrays, and update them in one straight loop without pointers.
```

**Neighboring words:** *cache line* (the block a CPU loads at once), *struct of arrays* (one list per value), *ECS* (a way to build games on this idea)

<sub>[Example source](examples/performance.py)</sub>

## Job system

![One frame on an 8-core processor. Bad: All on one core: 22 ms, seven cores sleep. Good: Split into small jobs: 7 ms on all cores.](images/performance/job-system.png)

**Look at:** the eight rows. The right uses all of them.

**What it is:** Splitting work into small tasks that all processor cores share.

**When to use it:** Use it for animation, culling, physics, and many characters.

**Typical value:**

- **Sourced:** Godot has a page on splitting work over threads ([Godot, Using multiple threads](https://docs.godotengine.org/en/stable/tutorials/performance/using_multiple_threads.html)).
- **Rule of thumb:** tasks of 0.05 to 0.5 ms. Smaller ones cost more to hand out than they save.

**Prompt phrase:**

```text
Split animation and culling into jobs of 64 characters each, with no shared writing, and let the main thread help while it waits.
```

**Neighboring words:** *thread* (one line of work), *race condition* (two tasks changing the same data), *worker* (a thread that takes tasks)

<sub>[Example source](examples/performance.py)</sub>

## Time slicing

![60 enemies look for a path at once. Bad: All in one frame: a 90 ms freeze. Good: 6 per frame: done in 10 frames, no freeze.](images/performance/time-slicing.png)

**Look at:** the red bar. On the right it is spread out over ten small ones.

**What it is:** Spreading heavy work over several frames.

**When to use it:** Use it for path search, AI decisions, and loading. Not for what must happen at once.

**Typical value:**

- **Rule of thumb:** give it 0.5 to 2 ms per frame. Nearby characters come first, and far ones may wait 0.2 to 0.5 seconds.

**Prompt phrase:**

```text
Limit path searches to 1 ms per frame in a queue. Enemies within 15 m come first, and the others keep their old path until it is their turn.
```

**Neighboring words:** *amortize* (spread a cost over time), *staggered update* (each group has its own frame), *priority queue* (the most important first)

<sub>[Example source](examples/performance.py)</sub>

## Render graph

![Passes and the memory they need. Bad: By hand: 5 big textures live all frame. Good: Render graph: life known, 2 textures are reused.](images/performance/render-graph.png)

**Look at:** the memory rows. On the right two textures use the space of finished ones.

**What it is:** Describing all drawing steps and what they need, so the engine plans memory and order itself.

**When to use it:** Use it for renderers with about 10 or more steps.

**Typical value:**

- **Sourced:** made well known by DICE's Frostbite talk at GDC 2017, which lists large savings in GPU memory ([FrameGraph](https://gdcvault.com/play/1024612/FrameGraph-Extensible-Rendering-Architecture-in)). Google's Filament uses one too ([Filament, FrameGraph](https://google.github.io/filament/notes/framegraph.html)).
- **Rule of thumb:** declare what each step reads and writes. Steps whose result nobody reads are then left out by themselves.

**Prompt phrase:**

```text
Build a render graph: each pass declares its inputs and outputs, short-lived textures share memory, and unused passes are removed.
```

**Neighboring words:** *transient resource* (a texture needed only briefly), *aliasing* (two textures using the same memory), *pass culling* (leaving out unused steps)

<sub>[Example source](examples/performance.py)</sub>

## Bindless resources

![Drawing 1,000 objects with different textures. Bad: Stops to plug in textures before every draw. Good: All textures in one table, picked by number.](images/performance/bindless-resources.png)

**Look at:** the marked lines. The right has no texture changes between objects.

**What it is:** Putting all textures in one big table, so shaders pick them by number.

**When to use it:** Use it with GPU-driven drawing and ray tracing. Older phones may not support it.

**Typical value:**

- **Rule of thumb:** one table with thousands of entries. Mark the index as non-uniform when it changes within one draw.

**Prompt phrase:**

```text
Put all material textures in one bindless table, store a material number per object, and draw the scene with a few indirect calls.
```

**Neighboring words:** *descriptor* (a small note that tells where a texture is), *material ID* (the number of a material), *indirect draw* (drawing orders made by the GPU)

<sub>[Example source](examples/performance.py)</sub>

## Streaming pool

![Texture memory while driving through a city. Bad: No limit: memory runs out and it crashes. Good: Pool of 3 GB: old textures leave first.](images/performance/streaming-pool.png)

**Look at:** the line. On the right it stops at the limit.

**What it is:** A fixed amount of memory for textures, in which old ones make room for new ones.

**When to use it:** Use it in all large games. Set it by the graphics card's memory.

**Typical value:**

- **Sourced:** with a budget set, Godot lowers texture detail until everything fits ([Godot, Texture streaming](https://docs.godotengine.org/en/stable/tutorials/rendering/texture_streaming.html)).
- **Rule of thumb:** use 40 to 60% of video memory for it, and keep a low version of every texture loaded.

**Prompt phrase:**

```text
Limit the texture pool to 3 GB on 8 GB cards. Drop the ones unused longest, always keep a 64 px version, and warn at 90%.
```

**Neighboring words:** *VRAM* (memory of the graphics card), *eviction* (removing old data), *residency* (what is loaded right now)

<sub>[Example source](examples/performance.py)</sub>
