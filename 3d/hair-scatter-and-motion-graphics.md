<!-- status: done -->
# Hair, scattering, and 3D type

## Hair clumping

![A kitten, about 90,000 hairs. Bad: Every hair stands alone: a dandelion. Good: Clumps: hairs lean together into small tufts.](images/hair-scatter-and-motion-graphics/hair-clumping.png)

**Look at:** the back and the cheeks. On the right you can see small tufts with dark gaps between them.

**What it is:** Pulling neighboring hairs together so they form tufts.

**When to use it:** Use it on fur, wet hair, eyebrows, feathers, and paint brushes.

**Typical value:**

- **Sourced:** Blender has a node that clumps existing hairs around guide hairs ([Blender Manual, Clump Hair Curves](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/hair/guides/clump_hair_curves.html)).
- **Rule of thumb:** use 50 to 150 hairs per tuft in short fur. Join them more strongly at the tips than at the roots.

**Prompt phrase:**

```text
Clump the kitten's fur into small tufts of about 80 hairs, tight at the tips and loose at
the roots. Keep the face shorter and smoother.
```

**Neighboring words:** *guide hair* (a hair that leads others), *tuft* (one bunch), *combing* (setting the direction of the fur)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Fur density

![A bear cub plush. Bad: Sparse hair: the skin shows through. Good: Dense undercoat: the skin disappears.](images/hair-scatter-and-motion-graphics/fur-density.png)

**Look at:** the skin under the fur. On the left you see pink between the hairs.

**What it is:** How many hairs grow on each patch of skin.

**When to use it:** Raise it until no skin shows. Then color the skin like the fur, to be safe.

**Typical value:**

- **Rule of thumb:** about 10 to 20 short hairs per square millimeter for thick fur. Use thinner hairs before you add more of them.

**Prompt phrase:**

```text
Make the bear's fur dense enough to hide the skin: a short, thick undercoat and about 10%
longer guard hairs on top.
```

**Neighboring words:** *undercoat* (short, dense hair below), *guard hair* (longer hair on top), *scalp mesh* (the surface that hair grows from)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Flyaway hairs

![A bun of brown hair from behind. Bad: A perfect outline: it looks like a wig. Good: Flyaways: a few loose hairs catch the light.](images/hair-scatter-and-motion-graphics/flyaway-hairs.png)

**Look at:** the outline of the head. On the right thin hairs leave it and catch the light.

**What it is:** Single loose hairs that leave the main shape.

**When to use it:** Add them to every human hairstyle as the last step.

**Typical value:**

- **Rule of thumb:** about 1% to 3% of all hairs. Make them thinner than the rest, and put a light behind them.

**Prompt phrase:**

```text
Add flyaway hairs around the bun and the crown, about 2% of all strands, each with its own
curl, lit from behind.
```

**Neighboring words:** *strand* (one hair), *breakup* (loose areas in a smooth shape), *peach fuzz* (tiny hairs on skin)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Scatter collision

![Sprinkles on a donut. Bad: Random scatter: sprinkles cut through each other. Good: Minimum distance and random turns: none collide.](images/hair-scatter-and-motion-graphics/scatter-collision.png)

**Look at:** the sprinkles. On the left they pile up and cut through each other.

**What it is:** Keeping a minimum distance between scattered objects, so none of them overlap.

**When to use it:** Use it for sprinkles, stones, trees, rivets, and water drops.

**Typical value:**

- **Sourced:** Blender's Poisson Disk mode has a minimum distance setting for this ([Blender Manual, Distribute Points on Faces](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/point/distribute_points_on_faces.html)).
- **Rule of thumb:** set the distance to at least the longest side of the object.

**Prompt phrase:**

```text
Scatter 190 sprinkles on the icing with a minimum distance of one sprinkle length, each
turned at random and lying flat on the surface.
```

**Neighboring words:** *Poisson disk* (random points with a minimum distance), *instance* (a lightweight copy), *align to normal* (laying objects on a surface)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Instance variation

![A box of 48 chocolates. Bad: One copy 48 times: a stamped grid. Good: Small random turns, sizes, and tones: handmade.](images/hair-scatter-and-motion-graphics/instance-variation.png)

**Look at:** the rows of chocolates. On the left every one is the same copy.

**What it is:** Small random changes in size, turn, and color for each copy of an object.

**When to use it:** Use it on anything that repeats: bricks, crowds, food, books, windows.

**Typical value:**

- **Rule of thumb:** change size by about 10%, turn by up to 30 degrees, and use three to five models or tones.

**Prompt phrase:**

```text
Vary the 48 chocolates: 4 flavors, size within 10%, a turn within 30 degrees, and a small
tilt. Keep them inside the grid.
```

**Neighboring words:** *random seed* (the number that fixes the random result), *jitter* (small random offsets), *instancing* (drawing many copies cheaply)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Extrusion depth

![3D letters for a solo album. Bad: Depth as long as the letter: it becomes a tunnel. Good: Depth at 30% of the height: solid and readable.](images/hair-scatter-and-motion-graphics/extrusion-depth.png)

**Look at:** the sides of the letters. On the left they are longer than the letters are tall.

**What it is:** How far flat letters or shapes are pulled back into 3D.

**When to use it:** Set it for every 3D title, logo, and icon.

**Typical value:**

- **Rule of thumb:** 10% to 35% of the letter height. Use less for thin fonts and small sizes.

**Prompt phrase:**

```text
Extrude the word to 30% of its height, turn it 25 degrees, and make the sides slightly
darker than the front.
```

**Neighboring words:** *extrude* (to pull a shape into depth), *block shadow* (the flat version), *cap* (the front or back face)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Type bevel

![Gold numbers for an anniversary card. Bad: No bevel: the edges are dead and the gold is flat. Good: Rounded bevel: every edge draws a bright line.](images/hair-scatter-and-motion-graphics/type-bevel.png)

**Look at:** the edges of the numbers. On the right a bright line runs around each one.

**What it is:** A rounded or cut edge on 3D letters that catches the light.

**When to use it:** Use it on metal, glass, and glossy type. Without it, reflections have no edge to land on.

**Typical value:**

- **Sourced:** in Blender the text settings have separate values for extrusion and bevel ([Blender Manual, Text Properties](https://docs.blender.org/manual/en/latest/modeling/texts/properties.html)).
- **Rule of thumb:** 3% to 8% of the letter height. Check that the holes in letters such as A and 8 stay open.

**Prompt phrase:**

```text
Bevel the gold 50 with a round edge of 5% of its height and 4 segments, and light it with
two tall softboxes.
```

**Neighboring words:** *chamfer* (a flat cut edge), *highlight* (the bright line), *counter* (the hole inside a letter)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Balloon type

![The word WOW as foil balloons. Bad: Plain bevel: cast metal, not a balloon. Good: Pillow shape with puckered seams: real foil.](images/hair-scatter-and-motion-graphics/balloon-inflation.png)

**Look at:** the seams around the letters. On the right small folds run inward from the edge.

**What it is:** Letters puffed up like foil balloons: thick in the middle and flat at a wrinkled seam.

**When to use it:** Use it for parties, launches, and playful titles.

**Typical value:**

- **Rule of thumb:** the thickest point is about half as deep as the stroke is wide. Wrinkles belong at the seam only.

**Prompt phrase:**

```text
Inflate WOW like foil balloons: full pillow shapes, a flat seam, short wrinkles along the
seam, and a glossy pink metal.
```

**Neighboring words:** *inflate* (to push a surface out), *pucker* (small folds at a seam), *cloth pressure* (the simulation that does this)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>

## Procedural clutter

![A wizard's bookshelf, filled by a script. Bad: Random points: things float and cut each other. Good: Rules: stand, lean, stack, and stay on the shelf.](images/hair-scatter-and-motion-graphics/procedural-clutter.png)

**Look at:** the books. Both shelves hold the same objects. On the right each one stands, leans, or lies on something.

**What it is:** Many small objects placed by rules instead of by hand, so that a place looks used.

**When to use it:** Use it for shelves, desks, kitchens, workshops, and streets, where placing each thing by hand takes too long.

**Typical value:**

- **Sourced:** Blender can keep a minimum distance between scattered points, and can drop solid objects with a rigid body simulation ([Blender Manual, Distribute Points on Faces](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/point/distribute_points_on_faces.html), [Blender Manual, Rigid Body](https://docs.blender.org/manual/en/latest/physics/rigid_body/introduction.html)).
- **Rule of thumb:** four rules do most of the work: objects rest on a surface, never cut each other, form small groups, and leave some space empty. Then move the five most visible ones by hand.

**Prompt phrase:**

```text
Fill the wizard's bookshelf with procedural clutter: runs of 3 to 6 books with the last one
leaning, flat stacks of 2 to 4 with a skull on some of them, and one candle. Nothing floats
or intersects. Leave 15% of each shelf empty.
```

**Neighboring words:** *set dressing* (the same job done by eye), *seed* (a number that gives the same layout again), *physics drop* (letting objects fall into place)

<sub>[Example source](examples/hair_scatter_and_motion_graphics.py)</sub>
