<!-- status: done -->
# Materials and surfaces

## Metallic-roughness workflow

![A rusty steel ball. Bad: Metallic 0.5 everywhere: looks like gray plastic. Good: Mask: steel is metal 1.0, rust is metal 0.0.](images/materials-and-surfaces/metallic-roughness.png)

**Look at:** the rust patches. Rust isn't metal, so it shouldn't shine like metal.

**What it is:** Describing a surface with three inputs: base color, how metallic it is, and how rough it is.

**When to use it:** Use it for almost every realistic game material. It works the same in Unity, Unreal, Godot, and glTF.

**Typical value:**

- **Sourced:** metallic should be close to 0 or 1, and in-between values are for transitions such as rust edges ([Google Filament, Parameterization section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** if a material looks like gray plastic, check for a metallic value near 0.5.

**Prompt phrase:**

```text
Make the rusty steel with a black-and-white metallic mask: clean steel metallic 1.0 and
roughness 0.22, rust metallic 0.0 and roughness 0.9, with a hard, ragged edge between them.
```

**Neighboring words:** *PBR* (physically based rendering), *base color* (surface color without lighting), *ORM texture* (occlusion, roughness, and metallic packed together)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Normal map

![A dragon-scale ball. Bad: Color only: scales look printed on. Good: Normal map: each scale catches the light.](images/materials-and-surfaces/normal-map.png)

**Look at:** the edges of the scales. The ball's shape is identical.

**What it is:** A texture that changes which way a surface seems to face, so flat geometry looks bumpy.

**When to use it:** Use it for detail too small to model: scales, bricks, seams, and pores. It can't change an object's outline.

**Typical value:**

- **Sourced:** normal maps come in two styles, and Godot expects the OpenGL one, where green points up ([Godot, Standard Material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html)).
- **Rule of thumb:** if bumps look like dents, flip the green channel.

**Prompt phrase:**

```text
Add a strong normal map to the dragon scales so each scale has a raised, rounded edge that
catches the key light. Keep the base mesh smooth.
```

**Neighboring words:** *tangent space* (directions measured from the surface), *baking* (copying detail from a dense model), *bump map* (the older height-only version)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Detail normal map

![A close view of worn leather. Bad: Large folds only: smooth like rubber up close. Good: Detail normal: fine grain added on top.](images/materials-and-surfaces/detail-normal-map.png)

**Look at:** the surface between the folds. Real leather has fine grain up close.

**What it is:** A second, small repeating bump texture added over the main one.

**When to use it:** Use it where the camera gets close: skin, fabric, leather, and dashboards.

**Typical value:**

- **Sourced:** Unity uses a detail mask, so you can remove skin pores from the lips, for example ([Unity HDRP, Mask and detail maps](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Mask-Map-and-Detail-Map.md)).
- **Rule of thumb:** repeat it 10 to 40 times across the object, and fade it out beyond 3 to 5 m.

**Prompt phrase:**

```text
Add a detail normal of fine leather grain, tiled about 30 times over the large folds, masked
out on worn, polished areas.
```

**Neighboring words:** *macro and micro* (large and small detail), *tiling* (how often a texture repeats), *mask* (a texture that says where)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Roughness map

![A polished steel ball that people have touched. Bad: One roughness value: flawless and fake. Good: Roughness map: smudges and wear in the shine.](images/materials-and-surfaces/roughness-map.png)

**Look at:** the highlights. On the right, smears and worn spots interrupt the shine.

**What it is:** A texture that says how blurry the reflection is at each point.

**When to use it:** Use it on everything. Changes in shine tell a surface's history better than changes in color.

**Typical value:**

- **Rule of thumb:** polished metal 0.05 to 0.2, painted walls 0.5 to 0.7, dry stone 0.8 to 1. Vary each by at least 0.1.
- **Sourced:** Frostbite limits roughness to 0.045 or more, because smaller values make flickering highlights ([Google Filament, Roughness remapping and clamping](https://google.github.io/filament/Filament.md.html)).

**Prompt phrase:**

```text
Give the steel a varied roughness map: 0.1 where polished, up to 0.4 in smudges and handling
marks. No change to the base color.
```

**Neighboring words:** *gloss* (the opposite scale), *smudge map* (fingerprints and smears), *micro-surface* (the bumps too small to see)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Dielectric specular

![A red plastic ball. Bad: Red highlight: plastic turns into painted metal. Good: White highlight: plastic reflects light untinted.](images/materials-and-surfaces/dielectric-specular.png)

**Look at:** the color of the highlight. White means plastic; colored means metal.

**What it is:** The rule that non-metals reflect light without tinting it.

**When to use it:** Use it to check plastic, wood, skin, and paint. Only metals have colored highlights.

**Typical value:**

- **Sourced:** most non-metals reflect about 4%. Metals use their base color, 170 to 255 on the sRGB scale ([Google Filament, Reflectance section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** leave the specular setting at its default. Change roughness instead.

**Prompt phrase:**

```text
Red glossy plastic: metallic 0, roughness 0.2, a clean white highlight. The highlight must
not pick up any red.
```

**Neighboring words:** *conductor* (a metal), *insulator* (a non-metal), *specular tint* (artistic coloring of highlights)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## GGX

![A black billiard ball under one lamp. Bad: Blinn-Phong: a round dot with a hard edge. Good: GGX: a bright core with a long, soft glow.](images/materials-and-surfaces/ggx.png)

**Look at:** the area around the bright spot. On the right the glow fades out slowly, as on a real billiard ball.

**What it is:** The standard formula for how a highlight's brightness falls off, with a hot center and a long soft tail.

**When to use it:** It's the default in modern engines. Ask for it by name when a custom shader looks dated.

**Typical value:**

- **Sourced:** Filament uses it because its long tail matches real surfaces well ([Google Filament, Normal distribution function section](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** square the roughness slider value before you use it in the formula, so the slider feels even.

**Prompt phrase:**

```text
Replace the Blinn-Phong highlight with GGX, using roughness squared, so the billiard ball
gets a tight core and a long soft falloff.
```

**Neighboring words:** *microfacet* (a tiny mirror on the surface), *NDF* (how those mirrors are angled), *BRDF* (the full reflection formula)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Energy compensation

![A very rough gold ball. Bad: Single bounce: rough gold loses light, goes dull. Good: Energy compensation: rough gold stays bright.](images/materials-and-surfaces/energy-compensation.png)

**Look at:** the brightness and richness of the gold. Only the bounce math changed.

**What it is:** Giving back the light that simple formulas lose on very rough surfaces.

**When to use it:** Use it for rough metals, which otherwise look too dark.

**Typical value:**

- **Sourced:** the standard model counts one bounce between tiny bumps, so rough metal loses the most ([Google Filament, Energy loss in specular reflectance](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** test it with a white metal ball at full roughness in even white light. It should nearly disappear.

**Prompt phrase:**

```text
Enable multiple-scattering energy compensation so gold at roughness 1.0 stays as bright and
saturated as gold at 0.3.
```

**Neighboring words:** *furnace test* (the even white light check), *multi-scatter* (light bouncing between tiny bumps), *energy conservation* (never reflecting more than arrives)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Clear coat

![A ball in metallic car paint. Bad: No coat: a dull satin finish. Good: Clear coat: sharp gloss over soft metal flakes.](images/materials-and-surfaces/clear-coat.png)

**Look at:** the sharp white highlight sitting on top of the soft blue one.

**What it is:** A thin, clear, glossy layer over another material.

**When to use it:** Use it for car paint, varnished wood, carbon fiber, and wet nail polish.

**Typical value:**

- **Sourced:** Filament treats it as a second, clear reflection layer on top of the base ([Google Filament, Clear coat model](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** use coat strength 1, coat roughness 0 to 0.1, and base roughness 0.3 to 0.5.

**Prompt phrase:**

```text
Metallic blue car paint: base roughness 0.42 with fine flakes, under a clear coat at
strength 1.0 and roughness 0.02, so there are two layers of highlights.
```

**Neighboring words:** *base layer* (the paint under the coat), *orange peel* (slight waviness in paint), *flakes* (metal specks in paint)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Anisotropy

![A lathe-turned steel ball. Bad: Isotropic: round highlights, like cast metal. Good: Anisotropic: highlights stretch across the grooves.](images/materials-and-surfaces/anisotropy.png)

**Look at:** the highlight's shape. Fine grooves stretch it across their direction.

**What it is:** A highlight that stretches one way because the surface has fine lines.

**When to use it:** Use it for brushed steel, vinyl records, pan bottoms, satin, and hair.

**Typical value:**

- **Sourced:** some materials, such as brushed metal, can only be matched with an anisotropic model ([Google Filament, Anisotropic model](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** use 0.6 to 0.9 for brushed metal. The highlight runs across the grooves, not along them.

**Prompt phrase:**

```text
Lathe-turned steel with 0.9 anisotropy, grooves running around the ball, so the highlight
becomes a tall vertical streak.
```

**Neighboring words:** *tangent direction* (the way the grooves run), *isotropic* (the same in all directions), *flow map* (a texture that sets that direction)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Sheen

![A ball covered in dark velvet. Bad: No sheen: velvet looks like matte paint. Good: Sheen: tiny fibers glow along the edges.](images/materials-and-surfaces/sheen.png)

**Look at:** the outer edge of the ball. Velvet gets brighter where you look along it.

**What it is:** A soft glow at the edges of cloth, caused by tiny fibers.

**When to use it:** Use it for velvet, felt, wool, peach skin, and dust.

**Typical value:**

- **Sourced:** plain models make cloth look stiff, more like a tarp ([Google Filament, Cloth model](https://google.github.io/filament/Filament.md.html)).
- **Rule of thumb:** tint the sheen lighter than the cloth, and keep the cloth's roughness at 0.8 or more.

**Prompt phrase:**

```text
Dark plum velvet with pink sheen: almost black where it faces the camera, with a soft bright
edge and no sharp highlight.
```

**Neighboring words:** *fuzz* (the same idea in Unreal), *nap* (the direction fibers lie), *retroreflection* (light sent back where it came from)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Thin-film iridescence

![A beetle-shell ball. Bad: One flat green: the shell looks painted. Good: Thin film: color shifts with the viewing angle.](images/materials-and-surfaces/thin-film-iridescence.png)

**Look at:** how the color moves from the center to the edge.

**What it is:** Rainbow color from a layer so thin that light waves interfere with each other.

**When to use it:** Use it for soap bubbles, beetle shells, oil on water, pearl, and heat-tinted steel.

**Typical value:**

- **Rule of thumb:** use a film 200 to 600 nanometers thick. Thicker films repeat into pale pink and green.
- **Sourced:** Unity's Lit material has an Iridescence type with a thickness setting ([Unity HDRP, Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/lit-material-inspector-reference.md)).

**Prompt phrase:**

```text
Beetle shell: dark metallic base, roughness 0.16, thin-film layer about 430 nm thick,
shifting from green at the center to violet at the edge.
```

**Neighboring words:** *interference* (waves adding up or canceling), *structural color* (color from shape, not pigment), *pearlescent* (a milky version)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Subsurface scattering (SSS)

![A jade ball with a lamp behind it. Bad: Opaque: jade looks like painted stone. Good: Subsurface: light glows through the thin rim.](images/materials-and-surfaces/subsurface-scattering.png)

**Look at:** the edge facing the lamp. Jade lets light in and glows.

**What it is:** Light that enters a material, spreads inside, and comes out somewhere else.

**When to use it:** Use it for skin, wax, jade, milk, marble, and leaves.

**Typical value:**

- **Sourced:** Unity stores the settings in a Diffusion Profile, with a maximum radius in millimeters ([Unity HDRP, Diffusion Profile](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/diffusion-profile-reference.md)).
- **Rule of thumb:** skin spreads red light farthest, a few millimeters. If a face looks like a candle, halve the radius.

**Prompt phrase:**

```text
Polished jade with subsurface scattering: a strong lamp behind the ball makes the thin rim
glow soft green while the center stays deep and solid.
```

**Neighboring words:** *translucency* (light passing through thin parts), *scatter radius* (how far light spreads), *diffusion profile* (the falloff per color)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Absorption

![Green glass blocks from thin to thick. Bad: Surface tint: every thickness has one color. Good: Absorption: thicker glass is deeper and darker.](images/materials-and-surfaces/absorption.png)

**Look at:** the blocks from thin to thick. Real colored glass gets darker as it gets thicker.

**What it is:** Light losing color as it travels through a clear material.

**When to use it:** Use it for bottles, water, gems, and drinks. Skip it for thin window glass.

**Typical value:**

- **Rule of thumb:** set the color you want at one known thickness, such as 10 cm, and let depth do the rest.
- **Sourced:** refraction settings in Unity pair a transmission color with an absorption distance ([Unity HDRP, Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/lit-material-inspector-reference.md)).

**Prompt phrase:**

```text
Solid green glass with depth absorption: nearly clear at 1 cm, bottle green at 10 cm, almost
black-green at 30 cm. No tint on the surface itself.
```

**Neighboring words:** *Beer-Lambert law* (the formula for this fading), *transmission* (light passing through), *extinction* (absorbed plus scattered light)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Displacement

![A stone ball with deep cracks. Bad: Normal map: shading changes, outline stays round. Good: Displacement: the outline itself is broken.](images/materials-and-surfaces/displacement.png)

**Look at:** the outline against the background. A normal map can't change it.

**What it is:** Really moving the surface in and out, using a height texture.

**When to use it:** Use it for rocks, tree bark, snow, and terrain close to the camera.

**Typical value:**

- **Sourced:** engines split triangles finer near the camera and fade the effect with distance ([Unity HDRP, Tessellation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Tessellation.md)).
- **Rule of thumb:** use it where the outline shows. On flat walls seen from the front, a normal map is enough.

**Prompt phrase:**

```text
Displace the stone ball by up to 14 cm along its cracks, with enough triangles that the
outline is visibly broken. Add a normal map for the fine grain.
```

**Neighboring words:** *tessellation* (splitting triangles at run time), *height map* (the texture that drives it), *micro-displacement* (triangles near one pixel in size)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Parallax occlusion mapping (POM)

![A cobbled street seen at a low angle. Bad: Flat texture: the stones look printed. Good: Parallax occlusion: near stones hide the gaps.](images/materials-and-surfaces/parallax-occlusion-mapping.png)

**Look at:** the nearest stones. On the right they rise and hide the gaps behind them.

**What it is:** A shader trick that walks through a height texture so a flat surface shows real-looking depth.

**When to use it:** Use it for cobbles, brick, and gravel that players see at an angle.

**Typical value:**

- **Sourced:** Godot's Height setting does this. It needs no extra geometry, and works best with a normal map ([Godot, Standard Material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html)).
- **Rule of thumb:** use 8 steps when looking straight down and up to 32 or more at low angles, with depth under 5 cm.

**Prompt phrase:**

```text
Use parallax occlusion mapping on the cobbles, 4 cm deep, 32 steps at grazing angles, with
self-shadowing. Fade to a plain normal map beyond 10 m.
```

**Neighboring words:** *ray-marched height* (the method inside it), *swimming* (a wobble when there are too few steps), *silhouette clipping* (cutting the edge to match)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Triplanar mapping

![A tall sea rock with a banded stone texture. Bad: Mapped from above: stretched streaks on the sides. Good: Triplanar: three projections, no stretching.](images/materials-and-surfaces/triplanar-mapping.png)

**Look at:** the steep sides of the rock. On the left the texture is pulled into long streaks.

**What it is:** Projecting a texture from the front, side, and top, then blending the three.

**When to use it:** Use it for cliffs, caves, and generated shapes that have no unwrapped texture layout.

**Typical value:**

- **Sourced:** Godot supports it on both texture layouts and blends by surface direction ([Godot, Standard Material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html)).
- **Rule of thumb:** use a sharp blend, power 4 to 8, so the three views don't smear together. It costs about three times the texture reads.

**Prompt phrase:**

```text
Texture the sea rock with world-space triplanar mapping, blend sharpness 6, so the stone
keeps the same scale on the top and the vertical faces.
```

**Neighboring words:** *UV unwrap* (flattening a surface for texturing), *world-space texture* (fixed to the world, not the object), *stretching* (the fault it removes)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Height-based blending

![Sand drifting over cobblestones. Bad: Plain blend: sand fades in like a ghost. Good: Height blend: sand fills the gaps first.](images/materials-and-surfaces/height-blend.png)

**Look at:** the middle of the picture. Sand should sit in the gaps before it covers the stones.

**What it is:** Mixing two materials by comparing their heights instead of simply fading.

**When to use it:** Use it for sand on paving, snow on rock, mud on roads, and moss in brick.

**Typical value:**

- **Sourced:** Unity's Layered Lit material can blend up to four layers and has a height-based option ([Unity HDRP, Layered Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/layered-lit-material.md)).
- **Rule of thumb:** keep the transition band narrow, about 10% of the height range.

**Prompt phrase:**

```text
Blend sand into the cobbles by height: sand fills the joints first, then covers low stones,
with only the tallest stones showing at the right edge.
```

**Neighboring words:** *vertex painting* (brushing the mask onto a mesh), *splat map* (a texture of blend weights), *linear blend* (the plain fade), *vertex color blending* (painting the mix onto the model's points), *layered material* (whole materials stacked with masks)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Tileable texture

![A forest floor texture repeated in a grid. Bad: Edges do not match: a grid of seams appears. Good: Tileable: edges wrap, so no seams.](images/materials-and-surfaces/tileable-texture.png)

**Look at:** the grid of straight lines on the left.

**What it is:** A texture whose edges match, so copies join without a visible line.

**When to use it:** Use it for floors, walls, terrain, and cloth.

**Typical value:**

- **Rule of thumb:** shift the image by half its width and height, then fix any line you see in the middle.
- **Sourced:** Godot can generate seamless noise textures directly ([Godot, NoiseTexture2D](https://docs.godotengine.org/en/stable/classes/class_noisetexture2d.html)).

**Prompt phrase:**

```text
Make a seamless 2 m forest floor texture. All four edges must wrap, with even brightness
from corner to corner and no single standout object.
```

**Neighboring words:** *seam* (the visible join), *offset filter* (the shift trick), *unique detail* (an object that gives the repeat away)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Stochastic texturing

![A wide forest floor built from one small texture. Bad: Plain repeat: the same mushroom every 2 meters. Good: Texture bombing: random offsets hide the repeat.](images/materials-and-surfaces/stochastic-texturing.png)

**Look at:** the red mushrooms. On the left they march across the forest in a grid.

**What it is:** Randomly shifting and turning parts of a texture so its repeat disappears.

**When to use it:** Use it for large natural ground: grass, sand, rock, and leaves. It breaks patterns such as brick.

**Typical value:**

- **Sourced:** a well-known version is by Heitz and Neyret, 2018, which blends three hexagon-based samples ([By-Example Noise, paper on HAL](https://hal.archives-ouvertes.fr/LJK/hal-01824773v1)).
- **Rule of thumb:** use it when one texture repeats more than about 5 times in view.

**Prompt phrase:**

```text
Break up the repeating forest floor with hex-grid texture bombing: random rotation and
offset per cell, with soft blends, so no mushroom pattern can be seen.
```

**Neighboring words:** *texture bombing* (scattering random copies), *hex tiling* (the hexagon version), *macro variation* (large, faint color changes)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Texture atlas padding

![Game map tiles taken from one texture atlas. Bad: No padding: neighbor colors bleed in as lines. Good: Padding: tile edges are extended, no lines.](images/materials-and-surfaces/atlas-padding.png)

**Look at:** the thin pink and dark lines between map tiles.

**What it is:** Extra copied pixels around each picture in a shared texture, so neighbors don't bleed in.

**When to use it:** Use it for tile maps, sprite sheets, and any packed texture seen from a distance.

**Typical value:**

- **Sourced:** Godot's tile sets add a 1-pixel edge around each tile for this reason ([Godot, Using TileSets](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilesets.html)).
- **Rule of thumb:** 2 px for sharp pixel art, and 8 to 16 px when the texture has smaller versions for distance.

**Prompt phrase:**

```text
Repack the tile atlas with 8 px of edge extrusion around every tile, so no colored lines
appear between tiles at any zoom.
```

**Neighboring words:** *bleeding* (neighbor colors leaking in), *extrude* (repeating the edge pixels), *mipmap* (a smaller copy used far away)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Trim sheet

![Building a wooden cabinet. Bad: Six unique textures, each used once: 24 MB. Good: Trim sheet: one shared strip texture: 4 MB.](images/materials-and-surfaces/trim-sheet.png)

**Look at:** the lines from the strips to the cabinet. Every part comes from the same texture.

**What it is:** One texture made of reusable strips, such as planks, edges, and moldings.

**When to use it:** Use it for modular buildings, furniture, ships, and sci-fi panels.

**Typical value:**

- **Rule of thumb:** include 4 to 8 strips of different widths, and reuse the sheet on at least 10 objects.
- **Sourced:** the memory figures here assume a 2,048 × 2,048 texture at 1 byte per pixel, which is about 4 MB.

**Prompt phrase:**

```text
Build the cabinet from one 2,048 px trim sheet: wide plank, narrow plank, molding, brass
edge, and dark panel. No unique textures.
```

**Neighboring words:** *modular kit* (reusable building parts), *UV strip* (the slice a face uses), *hotspotting* (matching faces to strips automatically)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Texel density

![A yard where every object has its own texture. Bad: Mixed sizes: blurry barrels beside sharp stone. Good: Matched: all objects share one texel density.](images/materials-and-surfaces/texel-density.png)

**Look at:** the barrels against the wall. On the left one is a blur and the other is needle-sharp.

**What it is:** How many texture pixels cover one meter of an object.

**When to use it:** Set one number for the whole project, then check each object against it.

**Typical value:**

- **Rule of thumb:** about 512 px per meter for third person, 1,024 for first person, and 256 or less for distant scenery.
- **Sourced:** this example compares 9, 60, and 200 color steps per meter with an even 90.

**Prompt phrase:**

```text
Match texel density across the yard at 512 px per meter. Allow double on the sign the player
reads, and half on the roof.
```

**Neighboring words:** *checker map* (a test pattern for spotting mismatch), *UV scale* (how large the texture sits), *hero asset* (an object seen up close)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Edge wear

![A painted metal supply crate. Bad: Even paint: the crate looks brand new. Good: Edge wear: corners rubbed down to bare metal.](images/materials-and-surfaces/edge-wear.png)

**Look at:** the corners. Paint always goes first where things get knocked.

**What it is:** Rubbing paint or finish off the outer edges, where an object would really get touched.

**When to use it:** Use it on tools, crates, armor, and vehicles that see use. Don't put it on every edge equally.

**Typical value:**

- **Rule of thumb:** wear the edges people grab, kick, or drag. Leave protected edges alone, and break the line with noise.
- **Sourced:** Substance 3D Painter's edge wear uses a curvature map to find the edges ([Adobe, Metal Edge Wear](https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/effects/generators/metal-edge-wear)).

**Prompt phrase:**

```text
Wear the green paint to bare steel on the outer corners and handle, 3 to 8 mm wide, broken
by noise. Leave the flat panels almost clean.
```

**Neighboring words:** *curvature map* (a mask of edges and creases), *chipping* (small flakes of missing paint), *smart material* (a preset that adds wear by itself)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Grime mask

![The same crate after a year in the field. Bad: No dirt: creases are as clean as faces. Good: Grime mask: dirt collects in the corners.](images/materials-and-surfaces/grime-mask.png)

**Look at:** the inner corners and the base. Dirt stays where hands and rain don't reach.

**What it is:** A mask that puts dirt in creases and low places.

**When to use it:** Use it with edge wear: edges get cleaner while creases get dirtier.

**Typical value:**

- **Rule of thumb:** make dirt rougher and darker than the surface, and strongest within 10 cm of the ground.
- **Sourced:** an ambient occlusion map makes a good starting mask, since it's dark in the same places ([Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/ambient-occlusion-introduction.md)).

**Prompt phrase:**

```text
Add brown grime in the crate's inner corners and along the base, driven by an AO mask with
noise, roughness 0.9, fading out within 15 cm.
```

**Neighboring words:** *cavity* (a small crease), *streaking* (dirt pulled down by rain), *weathering* (all aging effects together), *procedural material* (a material built from rules and noise)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Decals

![A brick wall in a back street. Bad: Bare tiling brick: no history, no scale. Good: Decals: posters, cracks, stains, and paint.](images/materials-and-surfaces/decals.png)

**Look at:** the wall as a whole. The brick texture is the same.

**What it is:** Pictures projected onto a surface, such as posters, cracks, stains, and bullet holes.

**When to use it:** Use them to break up repeating walls and to tell what happened there.

**Typical value:**

- **Sourced:** Godot can move decals every frame cheaply, and they can change color, bumps, and shine ([Godot, Using decals](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html)).
- **Rule of thumb:** use one large stain, two or three medium pieces, and a few small cracks per wall, not an even scatter.

**Prompt phrase:**

```text
Add decals to the alley wall: two torn posters at eye height, cyan graffiti lower right,
dark water stains from the roofline, and one crack from the corner.
```

**Neighboring words:** *deferred decal* (applied before lighting), *mesh decal* (a thin floating polygon), *decal atlas* (many decals in one texture)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Wetness

![A cobbled street after rain. Bad: Only shinier: stones look varnished, not wet. Good: Wet: darker stone, gloss, and puddles in gaps.](images/materials-and-surfaces/wetness.png)

**Look at:** the color of the stones as well as the shine. Wet stone is darker.

**What it is:** Making a surface look rained on: darker color, less roughness, and water in the low places.

**When to use it:** Use it for rain, shores, and sewers. Leave metal and glass undarkened, since they don't soak up water.

**Typical value:**

- **Rule of thumb:** darken porous stone and soil by 30% to 60%, drop roughness to 0.1 to 0.3, and flatten the bumps under puddles.
- **Sourced:** Sébastien Lagarde's series on wet surfaces explains why rough materials darken ([Water drop 3a, Physically based wet surfaces](https://seblagarde.wordpress.com/2013/03/19/water-drop-3a-physically-based-wet-surfaces/)).

**Prompt phrase:**

```text
Wet the cobbles: darken stones by half, roughness 0.2, puddles filling the lowest joints
with flat mirror water. Tall stones stay above the water.
```

**Neighboring words:** *porosity* (how much water a material soaks up), *puddle mask* (where water collects), *ripple normal* (moving bumps from raindrops)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Snow accumulation

![A stable yard after snowfall. Bad: White tint on everything, even under the eaves. Good: Snow by slope: only upward, open faces get it.](images/materials-and-surfaces/snow-accumulation.png)

**Look at:** vertical faces against tops. Snow lands on things; it doesn't paint them.

**What it is:** Adding snow only where a surface faces up and is open to the sky.

**When to use it:** Use it to turn one level into its winter version, or to build up snow during play.

**Typical value:**

- **Rule of thumb:** start adding snow where the surface tilts less than about 45°, and remove it under roofs and overhangs.
- **Sourced:** Unity's docs show snow as a use for blending layers by direction ([Unity HDRP, Layered Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/layered-lit-material.md)).

**Prompt phrase:**

```text
Cover upward faces with snow using world-up masking: full on barrel tops and ground, none on
walls or under the eaves, with a noisy edge.
```

**Neighboring words:** *slope mask* (selection by steepness), *sky visibility* (whether snow could fall there), *drift* (snow piled by wind)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>

## Moss mask

![An abandoned temple. Bad: Clean stone: it could have been built yesterday. Good: Moss mask: green on tops, ledges, and damp edges.](images/materials-and-surfaces/moss-mask.png)

**Look at:** the column bases, ledges, and joints. Growth starts where it's damp.

**What it is:** A mask that places moss by height, shade, and upward direction.

**When to use it:** Use it for ruins, forests, and old stone. Its position tells players which way is damp and shaded.

**Typical value:**

- **Rule of thumb:** combine three rules, low, shaded, and facing up, then break the edge with noise. Keep it under a third of the surface.
- **Sourced:** Substance 3D Painter builds dirt from curvature and AO. The same maps work here ([Adobe, Dirt generator](https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/effects/generators/dirt)).

**Prompt phrase:**

```text
Grow moss on the temple: thick within 50 cm of the ground, thin on ledges, almost none on
sunlit vertical stone, with patchy, noisy edges.
```

**Neighboring words:** *biome mask* (rules for what grows where), *age layer* (one step of aging), *lichen* (flat, pale crusty growth)

<sub>[Example source](examples/materials_and_surfaces.py)</sub>
