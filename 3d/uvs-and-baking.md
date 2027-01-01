<!-- status: done -->
# UVs and baking

## UV seam

![A bottle of olive oil with a printed label. Bad: The seam runs through the front of the label. Good: The seam is at the back, where nobody looks.](images/uvs-and-baking/uv-seam.png)

**Look at:** the middle of the label. On the left the two cut edges don't line up.

**What it is:** An edge where the surface is cut open so it can lie flat under a texture.

**When to use it:** Plan seams before you unwrap, and put them where nobody looks.

**Typical value:**

- **Sourced:** use as few seams as you need, in places that are hard to see, such as the back of a cylinder ([Blender Manual, Seams](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/seams.html)).
- **Rule of thumb:** good places are inner sides, backs, hard edges, and lines where two materials meet.

**Prompt phrase:**

```text
Put the label's UV seam at the back of the bottle. No seam may cross the logo or any text.
```

**Neighboring words:** *unwrap* (laying the surface flat), *UV island* (one flat piece), *cut* (another word for a seam)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## UV stretching

![A test checker on a porcelain vase. Bad: Projected from the front: tiles smear on the sides. Good: Unwrapped: every tile is square and the same size.](images/uvs-and-baking/uv-stretching.png)

**Look at:** the sides of the vase. On the left the tiles pull into long bars.

**What it is:** A texture that is pulled or squeezed because a face has a different shape in the flat layout.

**When to use it:** Check it with a numbered checker picture before you paint anything.

**Typical value:**

- **Sourced:** more seams inside an island can reduce stretching ([Blender Manual, Seams](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/unwrapping/seams.html)).
- **Rule of thumb:** squares in the checker should look square everywhere, and about the same size.

**Prompt phrase:**

```text
Unwrap the vase again so every checker tile looks square. Keep any stretching under about
10%.
```

**Neighboring words:** *checker map* (the test picture), *distortion* (the general word), *relax* (a tool that evens the layout)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## UV packing

![The texture of one sneaker. Both hold the same parts. Bad: Loose islands: 30% used, so every part is blurry. Good: Tight packing: 66% used, parts are 1.5x sharper.](images/uvs-and-baking/uv-packing.png)

**Look at:** the empty space. The right layout fills the square, so each part gets more pixels.

**What it is:** Arranging the flat pieces so they fill the texture with little wasted space.

**When to use it:** Do it last, after seams and sizes are final.

**Typical value:**

- **Sourced:** the packer keeps a set margin between pieces while it fills the space ([Blender Manual, UV Editing](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/editing.html)).
- **Rule of thumb:** fill at least 65% of the square, and 80% when the pieces are simple. Give the face or logo more space than the sole.

**Prompt phrase:**

```text
Repack the sneaker UVs to fill at least 70% of the 0 to 1 square, with 8 pixels between
islands at 2K.
```

**Neighboring words:** *UV island* (one flat piece), *texel density* (texture pixels per meter), *0 to 1 space* (the square that holds the texture)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Edge padding

![A cargo crate, seen with a small version of its texture. Bad: No padding: black lines bleed in at every edge. Good: Padding: each island spills its own color outward.](images/uvs-and-baking/edge-padding.png)

**Look at:** the edges of the crate. The black lines on the left come from the empty texture next to each piece.

**What it is:** Spreading each piece's color past its border, so no background color leaks in.

**When to use it:** Use it on every texture that will be seen small or blurred.

**Typical value:**

- **Sourced:** Blender adds a margin like this around each island when it bakes ([Blender Manual, Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html)).
- **Rule of thumb:** about 4 pixels at 512, 8 at 1K, and 16 at 2K.

**Prompt phrase:**

```text
Bake with 16 pixels of padding at 2K, and fill the background with the nearest island color
instead of black.
```

**Neighboring words:** *bleed* (the same idea in print), *dilation* (the image filter that does it), *mipmap* (a smaller copy of the texture)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## UDIM

![The wing of a model airplane, close to the camera. Bad: One 1K tile for the whole plane: blurry marks. Good: UDIM: the wing gets its own row of sharp tiles.](images/uvs-and-baking/udim.png)

**Look at:** the text and the rivets. Both wings are seen from the same distance.

**What it is:** Splitting one object's texture over several numbered tiles instead of one picture.

**When to use it:** Use it for film assets and close-ups where one texture can't be sharp enough.

**Typical value:**

- **Sourced:** tiles are numbered from 1001 ([Blender Manual, UDIMs](https://docs.blender.org/manual/en/latest/modeling/meshes/uv/workflows/udims.html)).
- **Rule of thumb:** give the parts near the camera their own tiles. Many game engines need extra setup, so check first.

**Prompt phrase:**

```text
Lay out the airplane on UDIM tiles 1001 to 1004: two for the wings, one for the body, one
for the small parts. Use 4K for each tile.
```

**Neighboring words:** *tile* (one numbered square), *texture set* (all maps for one material), *resolution budget* (how many pixels you can spend)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Mirrored UVs

![Both sides of a racing helmet share or split the texture. Bad: Mirrored UVs: the number reads backward. Good: Unique UVs: the text reads correctly.](images/uvs-and-baking/mirrored-uvs.png)

**Look at:** the right helmet in each picture. On the bad side its number and name are flipped.

**What it is:** Letting both halves of a model use the same piece of texture.

**When to use it:** It saves space on plain, symmetric parts. Avoid it on text, logos, and scars.

**Typical value:**

- **Rule of thumb:** mirror shoes, gloves, and engines. Keep signs, faces in close-up, and team numbers unique.

**Prompt phrase:**

```text
Give both sides of the helmet their own UV space so the number 27 reads correctly left and
right. The lining may stay mirrored.
```

**Neighboring words:** *overlapping UVs* (pieces stacked on the same pixels), *unique UVs* (no sharing), *second UV set* (an extra layout for lightmaps)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## High to low bake

![A game ogre with about 2,100 triangles. Bad: The low-poly mesh alone: soft and blurry. Good: The sculpt baked into a normal map.](images/uvs-and-baking/high-to-low-bake.png)

**Look at:** the forehead and the eyes. Both heads have the same few triangles.

**What it is:** Copying the surface detail of a dense sculpt into a texture for a simple mesh.

**When to use it:** Use it for game characters, props, and real-time web models.

**Typical value:**

- **Sourced:** in Blender this is called Selected to Active: rays travel from the simple mesh to the detailed one ([Blender Manual, Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html)).
- **Rule of thumb:** bake at twice the final size, then scale down.

**Prompt phrase:**

```text
Bake the 2-million-triangle sculpt to the low-poly head as a 2K normal map. The outline must
come from the mesh, and the wrinkles from the map.
```

**Neighboring words:** *normal map* (a picture of surface directions), *high-poly* (the detailed source), *low-poly* (the simple target)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Bake cage

![A steel hatch, baked from a detailed model onto a block. Bad: Cage too tight: the tops of the bolts are cut away. Good: Cage wraps all the detail: every bolt is caught.](images/uvs-and-baking/bake-cage.png)

**Look at:** the bolts and the wheel. On the left the wheel is gone and the bolts are cut, because the rays started below their tops.

**What it is:** A slightly larger copy of the simple mesh that tells the bake where its rays start.

**When to use it:** Adjust it when a bake has holes, cut-off parts, or hits from a neighbor.

**Typical value:**

- **Sourced:** without a cage, rays follow the mesh normals, which causes glitches at edges ([Blender Manual, Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html)).
- **Rule of thumb:** make it just large enough to cover the tallest detail, and no larger.

**Prompt phrase:**

```text
Push the bake cage out until it covers every bolt, about 20% beyond the plate. Show me any
spot where it cuts through the detailed mesh.
```

**Neighboring words:** *ray distance* (how far a ray may travel), *extrusion* (how far the cage is pushed out), *missed rays* (spots with no result)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Bake skew

![The same hatch. Only the normals of the block changed. Bad: Averaged normals: the round bolts lean outward. Good: Flat face normals: every bolt stays upright.](images/uvs-and-baking/bake-skew.png)

**Look at:** the bolts near the corners. On the left they lean outward as if pulled.

**What it is:** Detail that slants in the bake because the rays leave the simple mesh at an angle.

**When to use it:** Look for it near hard corners and on thin panels with bolts or vents.

**Typical value:**

- **Sourced:** with a cage, hard edges don't break the bake, because the cage is smooth there ([Blender Manual, Render Baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html)).
- **Rule of thumb:** fix it with an extra edge loop near the corner, or by splitting hard edges into separate islands.

**Prompt phrase:**

```text
Fix the skewed bolts: split the hard edges of the block, give each side its own UV island,
and bake again.
```

**Neighboring words:** *averaged normals* (one shared direction per corner), *hard edge* (a split direction), *tangent space* (directions measured from the surface)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Normal map handedness

![The same normal map read by two engines. Bad: Green channel flipped: bolts look like holes. Good: Green channel matches: bolts stand out.](images/uvs-and-baking/normal-map-handedness.png)

**Look at:** the bolts. The same picture looks pushed in on the left and raised on the right.

**What it is:** The choice between two normal map styles that differ only in the direction of the green channel.

**When to use it:** Check it when dents look like bumps, or when you move a model between programs.

**Typical value:**

- **Sourced:** in the OpenGL style, which Blender expects, green points up. The DirectX style points it down ([Blender Manual, Normal Map Node](https://docs.blender.org/manual/en/latest/render/shader_nodes/displacement/normal_map.html)).
- **Rule of thumb:** Blender, Unity, and glTF use the style called OpenGL. Unreal uses the one called DirectX.

**Prompt phrase:**

```text
Export the normal map in OpenGL style (green up). If the target is Unreal, flip the green
channel.
```

**Neighboring words:** *OpenGL normal* (green points up), *DirectX normal* (green points down), *channel* (one color layer of a picture)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Exploded bake

![A treasure chest. Its shadows were baked while it was closed. Bad: Baked closed: black stains show when it opens. Good: Parts moved apart for the bake: clean inside.](images/uvs-and-baking/exploded-bake.png)

**Look at:** the inside of the lid and the rim. On the left they are black, because the chest was baked shut.

**What it is:** Moving the parts of a model away from each other before a bake, so they don't shade each other.

**When to use it:** Use it on anything that opens, turns, or comes apart.

**Typical value:**

- **Rule of thumb:** move each part by more than its own size. Many bakers can also match parts by name.

**Prompt phrase:**

```text
Explode the chest before baking: move the lid, lock, and hinges apart so no shadow is baked
between them. Then put them back.
```

**Neighboring words:** *bake by name* (matching parts by their names), *ambient occlusion* (soft shade where surfaces meet), *baked lighting* (shade stored in a texture)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Grain direction

![A wooden picture frame. Bad: The grain runs across two of the four sides. Good: Each side is turned in UV space: grain runs along it.](images/uvs-and-baking/grain-direction.png)

**Look at:** the two side pieces. On the left the wood lines run across them, which no carpenter would do.

**What it is:** Turning each piece in the flat layout so a material's lines follow the real part.

**When to use it:** Use it for wood, brushed metal, fabric, and carbon fiber.

**Typical value:**

- **Rule of thumb:** wood grain runs along the longest side of each piece. In clothes it runs along the sleeve or leg.

**Prompt phrase:**

```text
Rotate the UV islands so the wood grain runs along the length of every frame piece and meets
at the 45-degree corners.
```

**Neighboring words:** *UV rotation* (turning an island), *anisotropy* (shine that depends on direction), *miter joint* (a corner cut at 45 degrees)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Straightened UVs

![A toy race track and one straight road texture. Bad: Curved island: the lane marks ignore the bend. Good: Straightened island: the marks follow the bend.](images/uvs-and-baking/straightened-uvs.png)

**Look at:** the yellow lane marks and the striped curbs. On the left they run straight on while the road bends.

**What it is:** Making a curved piece perfectly straight in the flat layout, in line with the pixel grid.

**When to use it:** Use it on roads, rivers, ropes, belts, and hoses.

**Typical value:**

- **Rule of thumb:** a little stretching is a fair price for clean lines, as long as it stays under about 10%.

**Prompt phrase:**

```text
Straighten the track's UV island into one horizontal strip, so the lane marks and curbs
follow every bend and repeat cleanly.
```

**Neighboring words:** *rectify* (the tool name in some programs), *aliasing* (stair steps on slanted lines), *trim sheet* (a shared strip texture)

<sub>[Example source](examples/uvs_and_baking.py)</sub>

## Bake bit depth

![A mirror tray with a very gentle dent, stored in a normal map. Bad: 8-bit map: the reflected lights turn into stairs. Good: 16-bit map: the reflected lights flow.](images/uvs-and-baking/bake-bit-depth.png)

**Look at:** the edges of the reflected lights. On the left they break into small stairs.

**What it is:** The number of brightness levels stored for each channel of a baked map.

**When to use it:** Raise it for normal and height maps on smooth, shiny surfaces.

**Typical value:**

- **Rule of thumb:** bake in 16-bit, which has 65,536 levels per channel. 8-bit has only 256. If the final file must be 8-bit, add a little noise before you convert it.

**Prompt phrase:**

```text
Bake the tray's normal map in 16-bit, save it as PNG or EXR, and dither it if you have to
convert to 8-bit.
```

**Neighboring words:** *banding* (visible steps in a gradient), *dithering* (hiding steps with noise), *quantization* (rounding to fixed levels)

<sub>[Example source](examples/uvs_and_baking.py)</sub>
