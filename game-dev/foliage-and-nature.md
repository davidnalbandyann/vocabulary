<!-- status: done -->
# Foliage and nature

## Vertex wind

![A tree and tall grass in a steady breeze. Bad: Whole tree tilts like a sign on a hinge. Good: Trunk leans, branches sway, leaves flutter.](images/foliage-and-nature/vertex-wind.gif)

**Look at:** the tops and the bases. On the right the base stays still and gusts roll across the field.

**What it is:** Moving plants by shifting their points in the shader, more at the top and not at all at the root.

**When to use it:** Use it for grass, bushes, and far trees. It costs little because nothing is simulated.

**Typical value:**

- **Rule of thumb:** bend grows with height squared. Add a slow gust about 10 to 20 m wide, plus a small fast flutter.

**Prompt phrase:**

```text
Sway the grass in the vertex shader: bend grows with height squared, 15 m gusts moving at 4
m per second, and a random offset per plant.
```

**Neighboring words:** *gust map* (moving noise that shows where the wind blows), *phase offset* (a delay per plant), *flutter* (tiny fast shaking)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Pivot Painter

![A palm in the wind, seen from the front. Bad: One pivot: the crown slides as a single piece. Good: Pivot painter: every frond hinges on its own.](images/foliage-and-nature/pivot-painter.gif)

**Look at:** the branches. On the right each one turns around the point where it joins the trunk.

**What it is:** Storing each branch's joint position in the model, so a shader can turn every branch around its own joint.

**When to use it:** Use it for trees seen up close in wind. Far trees can use simple bending.

**Typical value:**

- **Rule of thumb:** use three levels: the trunk turns 1 to 2°, branches 5 to 8°, and leaves up to 20°.

**Prompt phrase:**

```text
Bake each branch's pivot and direction into a texture. Rotate trunk, branches, and leaves in
the shader, each level adding to its parent.
```

**Neighboring words:** *pivot* (the point something turns around), *hierarchy* (parts that follow their parent), *bake* (calculate once and store)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Grass clumping

![A meadow made of 2,600 blades. Bad: Even random blades: a green carpet. Good: Clumps: tufts share height, color, and lean.](images/foliage-and-nature/grass-clumping.png)

**Look at:** the outline of the grass. On the right blades form tufts instead of an even carpet.

**What it is:** Letting nearby blades share a height, direction, and color, so grass grows in tufts.

**When to use it:** Use it for any meadow. Skip it for a mown lawn.

**Typical value:**

- **Rule of thumb:** make clumps 0.5 to 1.5 m wide, and let blades follow their clump by about 50 to 70%.

**Prompt phrase:**

```text
Group grass blades into 1 m clumps with Voronoi noise. Blades share 60% of their clump's
height, lean, and color.
```

**Neighboring words:** *Voronoi* (cells around scattered points), *blade variation* (random height and width), *tuft* (a small bunch)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Grass interaction

![A fox trotting through tall grass. Bad: Blades poke straight through the fox. Good: Blades push aside, then rise behind it.](images/foliage-and-nature/grass-interaction.gif)

**Look at:** the grass at the walker's feet and the trail behind.

**What it is:** Grass that bends away from characters and slowly stands up again.

**When to use it:** Use it where the player walks through tall grass. Hidden enemies can use it to give themselves away.

**Typical value:**

- **Rule of thumb:** bend within about 0.5 m of the body, and let grass rise over 1 to 3 seconds.

**Prompt phrase:**

```text
Draw characters into a small top-down texture that follows the player. Grass bends away from
it within 0.5 m and recovers over 2 seconds.
```

**Neighboring words:** *interaction map* (a texture of who stands where), *trail* (the pressed path), *recovery time* (how long it takes to stand up)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Octahedral impostor

![Far pines, seen as the camera flies overhead. Bad: One flat card: from above it is a thin sliver. Good: Octahedral impostor: a stored view per angle.](images/foliage-and-nature/octahedral-impostor.png)

**Look at:** the far tree as the view turns. The flat card on the left shows the same side from everywhere.

**What it is:** A flat card that picks the right picture of an object from photos taken all around it.

**When to use it:** Use it for far trees and rocks. Up close the flatness shows, so switch to the real model.

**Typical value:**

- **Rule of thumb:** store 8 × 8 to 12 × 12 views in one 2048 px texture, with normals and depth for lighting.

**Prompt phrase:**

```text
Replace trees past 80 m with octahedral impostors: 12 × 12 views with color, normals, and
depth, blending the three nearest views.
```

**Neighboring words:** *billboard* (a card that always faces you), *atlas* (many pictures in one texture), *parallax* (near parts shift more than far parts)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Foliage translucency

![Leaves with the sun behind them. Bad: Opaque leaves: dark cutouts against the sun. Good: Translucency: sun glows yellow-green through.](images/foliage-and-nature/foliage-translucency.png)

**Look at:** the leaves between you and the sun. On the right they glow yellow-green.

**What it is:** Sunlight that passes through thin leaves and lights the side facing you.

**When to use it:** Use it for leaves, grass, petals, and thin cloth lit from behind.

**Typical value:**

- **Sourced:** Unity's diffusion profile has a transmission setting with a tint and a thickness ([Unity HDRP, Diffusion profile](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/diffusion-profile-reference.md)).
- **Rule of thumb:** use about 30 to 50% of the front light, with a warmer and more yellow color than the leaf.

**Prompt phrase:**

```text
Give leaves two-sided shading with 40% transmitted light, tinted yellow-green, reduced by a
thickness map along the veins.
```

**Neighboring words:** *transmission* (light passing through), *thickness map* (where a leaf is thick), *backlighting* (light from behind the subject)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Alpha to coverage

![Leaves against a bright sky, zoomed in. Bad: Alpha test: every edge pixel is on or off. Good: Alpha to coverage: 4 samples soften the edge.](images/foliage-and-nature/alpha-to-coverage.png)

**Look at:** the edges of the leaves in the zoomed boxes.

**What it is:** A way to give cut-out textures smooth edges by using the extra samples of MSAA.

**When to use it:** Use it for leaves, fences, and hair cards when MSAA is on. It does nothing without MSAA.

**Typical value:**

- **Sourced:** Unity turns it on by itself for cut-out materials when MSAA is on ([Unity HDRP, Alpha clipping](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Alpha-Clipping.md)).
- **Rule of thumb:** use 4× MSAA, and sharpen the alpha so the soft edge is about 1 pixel wide.

**Prompt phrase:**

```text
Use alpha to coverage with 4× MSAA for all foliage, and sharpen the alpha to a one-pixel
edge.
```

**Neighboring words:** *alpha test* (keep or drop each pixel), *MSAA* (several edge samples per pixel), *cutout* (a shape cut by a texture)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Dithered LOD transition

![A cart that switches to its far version. Bad: Hard switch: the cart pops in one frame. Good: Dithered: pixels swap over a quarter second.](images/foliage-and-nature/dithered-lod-transition.gif)

**Look at:** the tree at the moment it changes. The left one pops, the right one dissolves.

**What it is:** Changing between detailed and simple models by fading them through a fine dot pattern.

**When to use it:** Use it for trees, rocks, and buildings whose swap is visible.

**Typical value:**

- **Sourced:** Godot can also fade between levels, but with real transparency, which it says costs speed. A dot pattern avoids that ([Godot, Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html)).
- **Rule of thumb:** fade over 0.3 to 0.5 seconds, or over about 10% of the switch distance.

**Prompt phrase:**

```text
Cross-fade tree LODs with a blue-noise dither over 0.4 seconds, and let temporal
anti-aliasing smooth the dots.
```

**Neighboring words:** *popping* (a visible jump between models), *hysteresis* (a gap that stops flickering back and forth), *dither* (a dot pattern that fakes a mix)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Poisson disk scattering

![The same 95 trees on a map. Bad: Pure random: trees overlap and leave holes. Good: Poisson disk: random, but never too close.](images/foliage-and-nature/poisson-disk-scattering.png)

**Look at:** the spacing. The left has clumps and holes. The right looks natural.

**What it is:** Placing things at random, but never closer together than a set distance.

**When to use it:** Use it for trees, rocks, and flowers. It keeps trunks from growing into each other.

**Typical value:**

- **Rule of thumb:** set the smallest distance to about 1 to 1.5 times the tree crown's radius.

**Prompt phrase:**

```text
Scatter trees with Poisson disk sampling, at least 4 m apart, with the distance growing to 9
m near the edge of the forest.
```

**Neighboring words:** *white noise* (fully random points), *jittered grid* (a grid with small random moves), *density map* (a picture that says where more grows)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Biome rules

![An island valley seen from above. Bad: Trees anywhere: on cliffs, snow, and beach. Good: Rules: forest on mild slopes, none on snow.](images/foliage-and-nature/biome-rules.png)

**Look at:** where each plant grows. On the right, reeds follow the water and pines follow the height.

**What it is:** Rules that choose plants from height, slope, water, and sun, as nature does.

**When to use it:** Use them for landscapes too big to plant by hand.

**Typical value:**

- **Rule of thumb:** start with 4 inputs: height, slope, distance to water, and sun side. No trees on slopes above about 40°.

**Prompt phrase:**

```text
Place plants by rule: reeds within 3 m of water, broadleaf trees below 400 m, pines above,
and only grass on slopes over 35 degrees.
```

**Neighboring words:** *slope mask* (where the ground is steep), *ecotone* (the mixed zone between two biomes), *tree line* (the height where trees stop)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Ground cover

![The foot of an old oak. Bad: Tree on bare grass: stands like a chess piece. Good: Ground cover: roots, leaves, ferns, mushrooms.](images/foliage-and-nature/ground-cover.png)

**Look at:** the floor of the forest. The left is bare, the right has ferns, leaves, and twigs.

**What it is:** Low plants and litter that hide the bare ground between big objects.

**When to use it:** Use it wherever the camera is near the ground. Thin it out on paths, so they stay easy to read.

**Typical value:**

- **Rule of thumb:** use three layers: grass or moss, then leaves and twigs, then ferns. Draw them only within about 30 to 50 m.

**Prompt phrase:**

```text
Cover the forest floor in three layers: moss, fallen leaves, and ferns under the trees. Fade
it out at 40 m and keep the path clear.
```

**Neighboring words:** *understory* (plants between the ground and the trees), *leaf litter* (fallen leaves), *detail mesh* (a tiny model drawn many times)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Debris scattering

![Rocks below a desert cliff. Bad: Same-size rocks, evenly spread: a rock garden. Good: Clusters: a few big, many small, near the cliff.](images/foliage-and-nature/debris-scattering.png)

**Look at:** the stones. On the right big rocks have smaller ones around them.

**What it is:** Placing small stones and rubble where they would really fall and collect.

**When to use it:** Use it below cliffs, beside walls, and along paths and rivers.

**Typical value:**

- **Rule of thumb:** for each large rock use about 5 medium and 20 small ones, closer to it and on the downhill side.

**Prompt phrase:**

```text
Scatter debris around each boulder: 5 medium and 20 small stones, denser downhill, each sunk
10 to 30% into the ground.
```

**Neighboring words:** *talus* (stones piled under a cliff), *size distribution* (how many of each size), *sinking* (pushing objects slightly into the ground)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Terrain blending

![A boulder half buried in moss. Bad: Hard line where the rock mesh cuts the ground. Good: Blend: ground color and moss climb the rock.](images/foliage-and-nature/terrain-blending.png)

**Look at:** the line where the rock meets the ground. It disappears on the right.

**What it is:** Mixing the ground's color and normals into the bottom of objects, so they seem to grow out of it.

**When to use it:** Use it for rocks, walls, and roots. Engines often do it by drawing the terrain into a texture first.

**Typical value:**

- **Rule of thumb:** blend over the lowest 20 to 50 cm, and break the edge with noise.

**Prompt phrase:**

```text
Blend the terrain's color and normals into the lowest 40 cm of each rock, with a noisy edge,
using a runtime virtual texture.
```

**Neighboring words:** *runtime virtual texture* (a texture of the ground made while playing), *contact line* (where two objects meet), *skirt* (extra geometry that hides a seam)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Landscape layers

![A mountain valley from above. Bad: One grass layer over peaks and shore. Good: Layers by height and slope: sand, rock, snow.](images/foliage-and-nature/landscape-layers.png)

**Look at:** the borders between grass, rock, and dirt.

**What it is:** Painting the ground from several materials that blend by height and slope.

**When to use it:** Use them for any outdoor ground. Each extra layer in one place costs more to draw.

**Typical value:**

- **Rule of thumb:** use 4 to 8 layers per map, and at most 3 or 4 that overlap in one spot.

**Prompt phrase:**

```text
Build the terrain from 5 layers: grass, dirt, gravel, rock, and snow. Rock appears on slopes
over 40 degrees, with height-based blending.
```

**Neighboring words:** *splat map* (a texture that says how much of each layer), *slope blend* (choose by steepness), *macro variation* (large color changes that hide tiling)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Alpha test coverage

![The same tree at 5, 40, and 120 meters. Bad: Plain mipmaps: far leaves vanish, tree goes bald. Good: Preserved coverage: the crown stays full.](images/foliage-and-nature/alpha-test-coverage.png)

**Look at:** the far trees. The left ones go bald, the right ones keep their leaves.

**What it is:** Adjusting smaller copies of a leaf texture, so the same share of it stays solid.

**When to use it:** Use it for all leaf, grass, and fence textures. Without it, trees get thinner with distance.

**Typical value:**

- **Rule of thumb:** measure the solid share at full size, then scale each smaller copy's alpha until it matches within 1%.

**Prompt phrase:**

```text
Preserve alpha test coverage in the mipmaps for a cutoff of 0.5, so far trees stay as dense
as near ones.
```

**Neighboring words:** *mipmap* (smaller copies of a texture), *cutoff* (the alpha value where pixels disappear), *hashed alpha* (a noisy cutoff that keeps density)

<sub>[Example source](examples/foliage_and_nature.py)</sub>

## Foliage normals

![A round bush in evening sun. Bad: Leaf card normals: random light and dark flakes. Good: Sphere normals: one soft, round volume.](images/foliage-and-nature/foliage-normals.png)

**Look at:** the light on the crown. The left flickers leaf by leaf, the right has one bright side.

**What it is:** Pointing leaf normals outward from the crown, so a tree is lit like one soft, round shape.

**When to use it:** Use it for tree crowns and bushes. Keep some leaf detail, or the tree looks like a ball.

**Typical value:**

- **Rule of thumb:** copy normals from a sphere or a smooth hull, mixed about 70 to 80% with 20 to 30% of the leaf's own.

**Prompt phrase:**

```text
Transfer normals from a smooth hull to the leaf cards, 75% hull and 25% leaf, so each crown
has one clear light side and one shadow side.
```

**Neighboring words:** *normal transfer* (copying normals from another model), *hull* (a simple shape around the crown), *leaf card* (a flat piece with leaf pictures)

<sub>[Example source](examples/foliage_and_nature.py)</sub>
