<!-- status: done -->
# Geometry and detail

## Level of detail (LOD)

![Stone urns along a path, triangle edges shown. Bad: Full mesh everywhere: far urns are solid wire. Good: LODs: fewer triangles as distance grows.](images/geometry-and-detail/level-of-detail.png)

**Look at:** the smallest urns. On the left their triangle edges pile up into a dark smear.

**What it is:** Swapping an object for simpler versions as it gets smaller on screen.

**When to use it:** Use it on every mesh that players can see from far away.

**Typical value:**

- **Sourced:** Godot builds these simpler meshes by itself when you import a 3D scene ([Godot, Mesh LOD](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html)).
- **Rule of thumb:** use 3 to 5 steps, each with about half the triangles or fewer, and switch by screen size, not distance.

**Prompt phrase:**

```text
Give the urn four LODs at about 100%, 20%, 5%, and 1% of its triangles. Switch when the
change is smaller than one pixel at 1080p.
```

**Neighboring words:** *popping* (a visible jump between versions), *LOD bias* (a setting that switches earlier or later), *imposter* (a flat picture as the last step)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Hierarchical LOD (HLOD)

![A far village, one color per draw call. Bad: Every wall, roof, and door is its own draw call. Good: HLOD: each block is merged into one far mesh.](images/geometry-and-detail/hlod.png)

**Look at:** the colors. One color is one draw call, and the far village needs only a few.

**What it is:** Replacing a whole group of far objects with one merged, simple mesh.

**When to use it:** Use it for towns, forests, and any open world seen from far away.

**Typical value:**

- **Sourced:** Godot's docs use this same case: many houses up close become one mesh far away ([Godot, Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html)).
- **Rule of thumb:** merge areas of about 100 to 250 m, and switch beyond 2 to 3 times that size.

**Prompt phrase:**

```text
Merge each village block into one HLOD mesh with one baked material, shown beyond 300 m.
Load the separate houses only inside that range.
```

**Neighboring words:** *draw call* (one order to the graphics card), *mesh merging* (joining many meshes), *cluster* (one group of objects)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Virtual geometry

![A scanned temple, each color is one triangle cluster. Bad: Fixed clusters: far stone packs too much detail. Good: Virtual geometry: clusters stay one screen size.](images/geometry-and-detail/virtual-geometry.png)

**Look at:** the size of the colored patches. On the right they look the same size near and far.

**What it is:** Splitting a mesh into small triangle clusters and streaming only the detail each part of the screen needs.

**When to use it:** Use it for scans, cliffs, and rich buildings on current consoles and PCs. Leave it off for phones and thin foliage.

**Typical value:**

- **Sourced:** Unreal's version is Nanite, which is made for very high triangle counts and switches detail by itself ([Epic, Nanite Virtualized Geometry](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine)).
- **Rule of thumb:** aim for about one triangle per pixel or fewer. More detail than that can't be seen.

**Prompt phrase:**

```text
Enable virtual geometry on all cliff and temple meshes, with no hand-made LODs. Keep glass,
cloth, and leaves on the normal path.
```

**Neighboring words:** *meshlet* (a cluster of about 64 to 128 triangles), *cluster culling* (skipping hidden clusters), *software rasterizer* (drawing tiny triangles in a compute shader)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Mesh simplification

![A sculpted boulder cut to about 1% of its triangles. Bad: Points merged on a grid: edges and faces collapse. Good: Error-based: triangles stay where edges matter.](images/geometry-and-detail/mesh-simplification.png)

**Look at:** the sharp ridges and the outline of the boulder.

**What it is:** Removing triangles while changing the shape as little as possible.

**When to use it:** Use it to make LODs, or to turn a sculpt or scan into a game mesh.

**Typical value:**

- **Sourced:** Godot uses the meshoptimizer library for this ([Godot, Mesh LOD](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html)).
- **Rule of thumb:** set an error limit rather than a triangle count. Protect edges, seams, and the outline.

**Prompt phrase:**

```text
Decimate the boulder to about 1% with quadric error, preserving hard ridges and the outline.
Bake the lost detail into a normal map.
```

**Neighboring words:** *quadric error* (a measure of how far a surface moved), *decimation* (another name for this), *retopology* (rebuilding a clean mesh by hand)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Bevel

![A field radio, same shapes and materials. Bad: Perfect corners: razor sharp and fake. Good: Bevels: rounded edges catch a line of light.](images/geometry-and-detail/bevel.png)

**Look at:** the box corners. On the right each one catches a thin bright line.

**What it is:** Rounding or cutting a sharp corner so it can catch light.

**When to use it:** Use it on every hard-surface prop. Nothing real has a perfectly sharp corner.

**Typical value:**

- **Rule of thumb:** use 2 to 5 mm on tools and furniture, and 1 to 3 cm on stone and large machines. Go wider if the object is seen from far away.
- **Sourced:** Blender's Cycles renderer can round edges in the shading alone, without changing the model. You can bake that into a normal map ([Blender, Bevel node](https://docs.blender.org/manual/en/4.0/render/shader_nodes/input/bevel.html)).

**Prompt phrase:**

```text
Bevel all hard edges of the radio by 4 mm with 2 segments and weighted normals, so every
corner shows a thin highlight from the key light.
```

**Neighboring words:** *chamfer* (a flat cut corner), *support loop* (extra edges that hold a shape), *edge highlight* (the bright line you get)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Weighted normals

![A beveled steel crate with one bevel segment. Bad: Averaged normals: flat faces look puffy. Good: Weighted normals: big faces read as flat.](images/geometry-and-detail/weighted-normals.png)

**Look at:** the flat sides. On the left they shade like a pillow.

**What it is:** Shading that lets the largest faces decide which way a surface points.

**When to use it:** Use it with bevels on hard-surface models, instead of baking a normal map.

**Typical value:**

- **Rule of thumb:** use one bevel segment plus weighted normals. It looks close to a much denser mesh.
- **Sourced:** Blender has a modifier for this that weighs faces by area or corner angle ([Blender manual, Weighted Normal](https://docs.blender.org/manual/en/4.3/modeling/modifiers/normals/weighted_normal.html)).

**Prompt phrase:**

```text
Apply face-area weighted normals after beveling the crate, so large panels shade perfectly
flat and only the bevels curve.
```

**Neighboring words:** *vertex normal* (the direction stored at a point), *face area* (what does the weighting), *shading artifact* (an unwanted smear)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Smoothing groups

![A machined brass gear. Bad: Everything smoothed: smears around hard edges. Good: Hard edges split: crisp teeth, smooth rim.](images/geometry-and-detail/smoothing-groups.png)

**Look at:** the flat front of the gear and the corners of the teeth.

**What it is:** Marking which edges shade smoothly and which stay sharp.

**When to use it:** Use it on any mesh that mixes flat faces and curves.

**Typical value:**

- **Rule of thumb:** split edges sharper than about 30° to 40°, and always split where a texture seam runs along a hard edge.
- **Sourced:** this gear splits at 32°. Nothing else changes.

**Prompt phrase:**

```text
Set hard edges on the gear where the angle is over 32 degrees: flat front face, crisp tooth
corners, smooth inner bore.
```

**Neighboring words:** *hard edge* (a sharp shading break), *auto smooth* (splitting by angle), *split normal* (two directions at one point)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Silhouette detail

![A cart wheel against the sky, 240 triangles each. Bad: Triangles spent on face detail: rim is a hexagon. Good: Triangles spent on the outline: the rim is round.](images/geometry-and-detail/silhouette-detail.png)

**Look at:** the rim against the sky. The outline is what players read first.

**What it is:** Spending triangles on the outline of an object before its surface.

**When to use it:** Use it when you have a tight triangle budget, on wheels, barrels, faces, and heroes.

**Typical value:**

- **Rule of thumb:** use 24 to 32 sides for a wheel that fills a quarter of the screen, and 8 to 12 for a distant one.
- **Sourced:** both wheels here use a similar triangle budget. The left spends it on rivets.

**Prompt phrase:**

```text
Spend the wheel's triangles on a round 28-sided rim. Move rivets and wood grain into the
normal map.
```

**Neighboring words:** *outline* (the shape against the background), *triangle budget* (how many you may use), *faceting* (visible straight sides)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Kitbashing

![A desert scout ship. Bad: Made from scratch: plain, empty shapes. Good: Kitbashed: reused parts add real-looking detail.](images/geometry-and-detail/kitbashing.png)

**Look at:** the hull. The added parts are pipes, engines, a dish, a wheel, and a barrel used elsewhere.

**What it is:** Building something new from parts of existing models.

**When to use it:** Use it for ships, machines, and city blocks, and for quick concept work.

**Typical value:**

- **Rule of thumb:** mix large, medium, and small parts at about 60, 30, and 10 percent. Leave some areas plain so the eye can rest.
- **Sourced:** the word comes from model makers who combined parts from store-bought kits, as on the first Star Wars ships ([Wikipedia, Kitbashing](https://en.wikipedia.org/wiki/Kitbashing)).

**Prompt phrase:**

```text
Kitbash the scout ship from engine, pipe, vent, and dish parts. Cluster detail around the
engines and keep the front hull plain. Unify it with one worn paint material.
```

**Neighboring words:** *greeble* (small surface detail that adds scale), *parts library* (the pieces you draw from), *resting area* (a plain zone)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Modular kit

![A castle wall built from three reusable pieces. Bad: Odd sizes placed by eye: gaps and overlaps. Good: Modular kit: every piece snaps to a 2 m grid.](images/geometry-and-detail/modular-kit.png)

**Look at:** the joins and the top line of the wall.

**What it is:** A set of pieces with matching sizes that snap together in many ways.

**When to use it:** Use it for buildings, dungeons, roads, and space stations.

**Typical value:**

- **Sourced:** Godot's GridMap places such pieces on a 3D grid ([Godot, Using GridMaps](https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html)).
- **Rule of thumb:** pick one grid size, often 2, 3, or 4 m, and put each pivot in the same corner. Doors about 2.2 m high.

**Prompt phrase:**

```text
Build a castle kit on a 2 m grid: wall, corner, gate, and tower. All pivots at the bottom
left corner, all edges tile, no gaps when snapped.
```

**Neighboring words:** *grid snapping* (placing in fixed steps), *footprint* (the ground area of a piece), *tileset* (the 2D version)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Pivot point

![A tavern door opened by 70 degrees. Bad: Pivot in the middle: the door spins in place. Good: Pivot at the hinge: it swings like a door.](images/geometry-and-detail/pivot-point.png)

**Look at:** the hinge side of the door.

**What it is:** The point an object turns and scales around.

**When to use it:** Set it before animating or exporting anything: doors, wheels, levers, and modular pieces.

**Typical value:**

- **Rule of thumb:** hinge for doors, center for wheels, ground contact for characters and trees.
- **Sourced:** this door is the same mesh, turned by the same 70°, around two different points.

**Prompt phrase:**

```text
Move the door's pivot to the hinge edge at floor level, so a 70 degree rotation opens it
without leaving the frame.
```

**Neighboring words:** *origin* (the same thing in Blender), *anchor point* (the 2D word), *local space* (directions measured from the object)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Collision proxy

![A castle gate and the shape used for physics. Bad: One box: the doorway is blocked for the player. Good: Simple proxy: three boxes match how you move.](images/geometry-and-detail/collision-proxy.png)

**Look at:** the doorway. The box on the left blocks it.

**What it is:** A simple invisible shape that physics uses instead of the detailed mesh.

**When to use it:** Use one for every solid object. Physics doesn't need to see bricks.

**Typical value:**

- **Sourced:** Godot recommends simple shapes such as boxes and capsules for moving objects, since they are the most reliable ([Godot, Collision shapes](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html)).
- **Rule of thumb:** use 1 to 5 simple shapes for most props, and leave openings 20 cm wider than the player.

**Prompt phrase:**

```text
Build the gate's collision from three boxes, leaving a clear 1.4 m doorway. Don't use the
render mesh for collision.
```

**Neighboring words:** *convex hull* (a tight wrap with no dents), *trigger volume* (a shape that only detects), *trimesh* (exact but slow collision)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Frustum culling

![A town from above: orange objects are drawn. Bad: Everything is drawn, even behind the camera. Good: Frustum culling: only what the camera could see.](images/geometry-and-detail/frustum-culling.png)

**Look at:** the objects outside the light wedge. The wedge is what the camera sees.

**What it is:** Skipping objects outside the camera's view.

**When to use it:** Engines do it by default. Help it by splitting very large meshes.

**Typical value:**

- **Sourced:** Godot does this on its own for every object ([Godot, Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html)).
- **Rule of thumb:** split meshes longer than about 50 m, because one visible corner draws the whole thing.

**Prompt phrase:**

```text
Split the 400 m castle wall into 25 m pieces so frustum culling can skip the parts behind
the camera.
```

**Neighboring words:** *view frustum* (the cut-off pyramid the camera sees), *bounding box* (the simple box that gets tested), *culling* (skipping work)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Occlusion culling

![The same town with a castle wall in the way. Bad: Hidden houses are drawn, then covered up. Good: Occlusion culling: skip what the wall hides.](images/geometry-and-detail/occlusion-culling.png)

**Look at:** the shaded area behind the wall. Nothing there needs drawing.

**What it is:** Skipping objects that are fully hidden behind others.

**When to use it:** Use it for interiors, streets, and canyons. Open plains gain little.

**Typical value:**

- **Sourced:** Godot tests objects against a small picture of the blockers, drawn on the CPU. It works best with many small rooms ([Godot, Occlusion culling](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html)).
- **Rule of thumb:** use big simple boxes inside walls as blockers. They must never be larger than what you see.

**Prompt phrase:**

```text
Add occluder boxes inside the castle walls and keep, so houses behind them are not drawn
when the player stands at the gate.
```

**Neighboring words:** *Hi-Z* (testing against a shrunken depth picture), *occluder* (the thing that hides), *portal* (a doorway that links two rooms)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Distance culling

![The same town: dots are small props. Bad: Tiny far props are still drawn. Good: Distance culling: small things vanish sooner.](images/geometry-and-detail/distance-culling.png)

**Look at:** the dots inside the wedge. Small props drop out first, and houses stay longest.

**What it is:** Not drawing small objects once they are too far away to matter.

**When to use it:** Use it for grass, pebbles, cups, and decals.

**Typical value:**

- **Sourced:** Godot's visibility ranges can also fade an object out by distance ([Godot, Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html)).
- **Rule of thumb:** cull an object when it's under about 1% of the screen height, and fade it over the last 10% of that distance.

**Prompt phrase:**

```text
Cull by size: cups and pebbles at 20 m, crates at 60 m, carts at 120 m, with a dithered fade
so nothing pops.
```

**Neighboring words:** *screen size* (how large it looks), *cull distance volume* (Unreal's area setting), *draw distance* (how far anything is shown)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## GPU instancing

![Code that draws 5,000 trees. Bad: One draw call per tree: 5,000 calls. Good: Instancing: one call, 5,000 copies.](images/geometry-and-detail/instancing.png)

**Look at:** the loop against the single draw line.

**What it is:** Drawing many copies of one mesh with a single command.

**When to use it:** Use it for trees, grass, rocks, crowds, and bullets.

**Typical value:**

- **Sourced:** Godot's MultiMesh can draw up to millions of copies at once, but it's shown or hidden as a whole ([Godot, Optimization using MultiMeshes](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html)).
- **Rule of thumb:** split big fields into chunks of about 32 to 64 m so hidden chunks can be skipped.

**Prompt phrase:**

```text
Draw the 5,000 pines with GPU instancing: one mesh, one material, per-instance transform and
tint, in 64 m chunks.
```

**Neighboring words:** *batching* (joining draws), *instance buffer* (the list of placements), *per-instance data* (color or size for each copy), *hierarchical instanced mesh* (copies grouped so far or hidden groups can be skipped)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Indirect draw

![Code that draws only the visible rocks. Bad: GPU results wait for the CPU: a stall. Good: Indirect draw: the GPU fills in the count itself.](images/geometry-and-detail/indirect-draw.png)

**Look at:** the wait on the left. The right never asks the CPU how many rocks are visible.

**What it is:** Letting the graphics card write its own draw commands.

**When to use it:** Use it when the graphics card does the culling, for large open scenes.

**Typical value:**

- **Sourced:** DirectX, Vulkan, and WebGPU all have such a command. In WebGPU it's drawIndexedIndirect ([MDN, drawIndexedIndirect](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/drawIndexedIndirect)).
- **Rule of thumb:** consider it above about 10,000 objects. Below that, instancing is simpler.

**Prompt phrase:**

```text
Move rock culling to a compute shader that writes a visible list and instance count, then
draw with drawIndexedIndirect. No CPU readback.
```

**Neighboring words:** *GPU-driven rendering* (the full approach), *readback* (copying results to the CPU), *compute shader* (general work on the graphics card)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Mipmapping

![A tiled plaza running to the horizon. Bad: No mipmaps: far tiles break into noise. Good: Mipmaps: far tiles settle into an even tone.](images/geometry-and-detail/mipmapping.png)

**Look at:** the zoomed square near the horizon. The noise on the left would flicker as you move.

**What it is:** Storing smaller copies of a texture and using them at a distance.

**When to use it:** Keep it on for all 3D textures. Turn it off for pixel art and interface images.

**Typical value:**

- **Rule of thumb:** a full set costs one third more memory.
- **Sourced:** each copy is half the width and height of the one before, down to 1 × 1.

**Prompt phrase:**

```text
Generate mipmaps for the plaza tiles with trilinear filtering, so far tiles settle to a calm
average color with no shimmer.
```

**Neighboring words:** *moiré* (false patterns from fine detail), *trilinear filtering* (blending two copies), *mip bias* (pushing toward sharper or blurrier)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Anisotropic filtering

![The same plaza seen at a low angle. Bad: Mipmaps alone: the middle distance goes blurry. Good: Anisotropic 16×: tiles stay sharp farther out.](images/geometry-and-detail/anisotropic-filtering.png)

**Look at:** the zoomed square. The tile lines survive much farther away.

**What it is:** Texture filtering that takes extra samples along the direction a surface tilts away.

**When to use it:** Use it on floors, roads, and walls seen along their length.

**Typical value:**

- **Rule of thumb:** 8× or 16× on PC and console, 2× to 4× on phones. The cost is low on current hardware.
- **Sourced:** this example reads 16 samples along the slope, each from a sharper copy of the texture.

**Prompt phrase:**

```text
Set anisotropic filtering to 16× on ground and road textures so lane lines stay sharp to the
horizon.
```

**Neighboring words:** *grazing angle* (a very flat view), *bilinear filtering* (blending 4 pixels), *texture blur* (what this fixes)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Texture streaming

![Two paintings, one near and one far. Bad: Fixed 64 px for both: the near one is a blur. Good: Streaming: near gets 1,024 px, far gets 64 px.](images/geometry-and-detail/texture-streaming.png)

**Look at:** the label under each painting. The near one gets the memory.

**What it is:** Loading only the texture sizes you need for the current view.

**When to use it:** Use it when all textures together don't fit in graphics memory.

**Typical value:**

- **Rule of thumb:** a 4× larger width costs 16× the memory, so far objects at small sizes save the most.
- **Sourced:** Unity can load mipmaps as they're needed and drop them again within a memory budget ([Unity manual, Mipmap Streaming](https://docs.unity3d.com/Manual/TextureStreaming.html)).

**Prompt phrase:**

```text
Stream textures with a 1.5 GB pool. Load by on-screen size, preload the next room, and never
show a painting the player faces below 1,024 px.
```

**Neighboring words:** *texture pool* (the memory set aside), *pop-in* (sharp detail arriving late), *virtual texturing* (streaming small tiles, not whole textures)

<sub>[Example source](examples/geometry_and_detail.py)</sub>

## Quad overdraw

![A small far disc, enlarged: colors show repeated shading. Bad: Thin fan: many pixels are shaded 2 or 3 times. Good: Compact triangles: less repeated work.](images/geometry-and-detail/quad-overdraw.png)

**Look at:** the orange and red squares. Each is shaded more than once.

**What it is:** Wasted shading along triangle edges, because graphics cards shade pixels in blocks of four.

**When to use it:** Look for it when distant or very detailed meshes run slowly.

**Typical value:**

- **Sourced:** this example counts every 2 × 2 block touched by each of the 22 triangles.
- **Rule of thumb:** keep triangles larger than about 10 pixels, and avoid long thin ones.

**Prompt phrase:**

```text
Reduce quad overdraw: remove sliver triangles, cap discs with compact triangles rather than
fans, and use LODs so none falls below 10 pixels.
```

**Neighboring words:** *quad* (a 2 × 2 pixel block), *sliver triangle* (a long thin one), *helper pixel* (one shaded but thrown away)

<sub>[Example source](examples/geometry_and_detail.py)</sub>
