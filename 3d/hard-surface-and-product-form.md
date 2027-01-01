<!-- status: done -->
# Hard surface and product form

## Curvature continuity (G2)

![The corner of a chrome phone, under striped light. Bad: G1 corner: stripes jump from wide to thin. Good: G2 corner: stripes stay even all the way round.](images/hard-surface-and-product-form/curvature-continuity.png)

**Look at:** the width of the stripes at the corner. On the left they go from wide to very thin at once.

**What it is:** A join where not only the direction but also the amount of bend matches on both sides.

**When to use it:** Use it on shiny corners: phones, cars, kettles, and glass.

**Typical value:**

- **Sourced:** Rhino's zebra test names three levels: G0 means the edges touch, G1 means they also share a direction, G2 means they also share the curve ([McNeel, Zebra](https://docs.mcneel.com/rhino/8/help/en-us/commands/zebra.htm)).
- **Rule of thumb:** use G2 on every large corner that reflects light. G1 is fine for edges under about 3 mm.

**Prompt phrase:**

```text
Make the body corners curvature-continuous (G2). Check with zebra stripes: no stripe may
kink or suddenly change width at the corner.
```

**Neighboring words:** *G1* (smooth direction only), *class A surface* (a show surface with perfect reflections), *squircle* (a flat shape with a similar soft corner)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Shut line

![The case of wireless earbuds. Bad: The gap is wide on one side and steps over. Good: Shut line: one thin, even gap all the way.](images/hard-surface-and-product-form/shut-line.png)

**Look at:** the dark line between lid and base. On the right it is thin and the same width all along.

**What it is:** The gap between two parts that open or fit together.

**When to use it:** Use it on lids, doors, battery covers, and body panels.

**Typical value:**

- **Sourced:** Car Design News defines it as the gap between two panels, especially ones that open ([Car Design News, glossary](https://www.cardesignnews.com/designers/a-is-fora-comprehensive-glossary-of-automotive-design-terms/506932)).
- **Rule of thumb:** about 0.2 to 0.5 mm on small electronics and 3 to 5 mm on cars. Evenness matters more than size.

**Prompt phrase:**

```text
Give the lid a shut line of 0.3 mm, the same width all around, with both edges rounded by
0.2 mm. The two halves must sit flush.
```

**Neighboring words:** *flush* (both surfaces at one height), *parting line* (the seam left by a mold), *panel gap* (the same idea on cars)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Greebles

![The hull of a cargo spaceship. Bad: Detail everywhere: gray noise, no scale. Good: Greebles grouped, next to calm plating.](images/hard-surface-and-product-form/greebles.png)

**Look at:** the empty areas. On the right they make the busy patches look like machines.

**What it is:** Small, mostly fake mechanical parts added to a surface to suggest function and size.

**When to use it:** Use them on spaceships, robots, and industrial sets, near places where something would really happen.

**Typical value:**

- **Sourced:** they can create an illusion of scale ([Wikipedia, Greeble](https://en.wikipedia.org/wiki/Greeble)).
- **Rule of thumb:** leave about 70% of the surface calm. Group the rest into two or three clusters of different sizes.

**Prompt phrase:**

```text
Add greebles in two clusters only: one around the engine hatch and a smaller one by the
sensor. Keep 70% of the hull as plain plating.
```

**Neighboring words:** *nurnies* (another name for them), *rest area* (calm space for the eye), *kitbashing* (reusing parts from other models)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Recess

![The control panel of a synthesizer. Bad: Parts sit on top like stickers. Good: Recess: pockets hold the screen and the pads.](images/hard-surface-and-product-form/recess.png)

**Look at:** the screen and the pads. On the right they sit inside pockets with a dark edge.

**What it is:** A pocket cut into a surface so a part can sit inside it.

**When to use it:** Use it for screens, buttons, labels, and handles that should look built in.

**Typical value:**

- **Sourced:** the inset tool makes the border you need before you push a face inward ([Blender Manual, Inset Faces](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/face/inset_faces.html)).
- **Rule of thumb:** about 0.5 to 2 mm deep, with a gap of about 0.3 mm around the part.

**Prompt phrase:**

```text
Recess the screen 1 mm into the panel and set each pad in its own pocket, with a 0.3 mm gap
around it.
```

**Neighboring words:** *pocket* (the machinist's word), *bezel* (the frame around a screen), *proud* (sticking out above the surface)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Edge hierarchy

![A bookshelf speaker. Bad: Every edge has the same tiny radius. Good: Edge hierarchy: large on the body, small on parts.](images/hard-surface-and-product-form/edge-hierarchy.png)

**Look at:** the corners. On the right the body is soft while the metal parts stay crisp.

**What it is:** Giving edges two or three clearly different radii, by the size and role of each part.

**When to use it:** Use it on any product with a body and smaller parts.

**Typical value:**

- **Rule of thumb:** use three sizes, each about three to five times the last: for example 20, 5, and 1 mm.

**Prompt phrase:**

```text
Use three edge radii only: 20 mm on the cabinet, 4 mm on the feet, and 1 mm on the metal
rings.
```

**Neighboring words:** *bevel* (a softened edge), *radius* (the size of the rounding), *form language* (the shapes a product family shares)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Taper

![A lounge chair. Bad: Straight legs and slabs: blocky and heavy. Good: Taper: legs and edges get thinner at the ends.](images/hard-surface-and-product-form/taper.png)

**Look at:** the legs. On the right they get thinner toward the floor, and the chair looks light.

**What it is:** A gradual change in width from one end to the other.

**When to use it:** Use it on legs, handles, blades, and bodies that look too heavy.

**Typical value:**

- **Sourced:** many classical columns also get thinner toward the top, in a gentle curve called entasis ([Wikipedia, Entasis](https://en.wikipedia.org/wiki/Entasis)).
- **Rule of thumb:** make the thin end about 50% to 70% of the thick end.

**Prompt phrase:**

```text
Taper the chair legs from 45 mm at the seat to 22 mm at the floor, and splay them outward by
6 degrees.
```

**Neighboring words:** *splay* (legs that lean out), *draft angle* (a small taper that helps a part leave its mold), *entasis* (a slight swelling curve)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Shadow gap

![A concrete plinth holding a bronze cast. Bad: Block meets floor: it looks stuck down. Good: Shadow gap: a dark line makes it float.](images/hard-surface-and-product-form/shadow-gap.png)

**Look at:** the bottom of the block and the base of the sculpture. A dark line lifts each one.

**What it is:** A narrow recess between two parts that reads as a dark line.

**When to use it:** Use it under plinths, counters, and boxes, or where two materials meet.

**Typical value:**

- **Sourced:** it also hides small movement between materials, such as plaster and timber ([Designing Buildings, Shadow gap](https://www.designingbuildings.co.uk/wiki/Shadow_gap)).
- **Rule of thumb:** about 10 to 20 mm in a room, and 1 to 2 mm on a small product. Paint the inside dark.

**Prompt phrase:**

```text
Lift the plinth off the floor with a 15 mm shadow gap, set back 100 mm on each side, and
make the inside matte black.
```

**Neighboring words:** *reveal* (the visible depth of a recess), *floating* (looking as if nothing holds it), *toe kick* (the same idea under kitchen units)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Fillet

![Where the handle joins a stoneware mug. Bad: Parts collide: a hard line at the join. Good: Fillet: a small curve blends handle into wall.](images/hard-surface-and-product-form/fillet.png)

**Look at:** the two places where the handle meets the mug. On the right the glaze runs through without a seam.

**What it is:** A rounded transition in an inner corner where two surfaces meet.

**When to use it:** Use it where parts of one cast, molded, or clay body join.

**Typical value:**

- **Sourced:** on real parts, a fillet spreads stress over a wider area and makes the part stronger ([Wikipedia, Fillet](https://en.wikipedia.org/wiki/Fillet_(mechanics))).
- **Rule of thumb:** use about half to one times the thickness of the thinner part.

**Prompt phrase:**

```text
Blend the handle into the mug with 8 mm fillets at both joins, as if it was made from one
piece of clay.
```

**Neighboring words:** *chamfer* (a flat cut on an edge), *round* (the same curve on an outer edge), *blend* (the name some programs use)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Knurling

![The focus ring and dial of a lens. Bad: Bare metal: nothing says where to grip. Good: Knurling: a cut pattern you can feel.](images/hard-surface-and-product-form/knurling.png)

**Look at:** the focus ring and the silver band. On the right your fingers know where to turn.

**What it is:** A pattern of fine ridges cut or rolled into metal for grip.

**When to use it:** Use it on dials, rings, screws, and tool handles that people turn or hold.

**Typical value:**

- **Sourced:** the lines can be straight, angled, or crossed ([Wikipedia, Knurling](https://en.wikipedia.org/wiki/Knurling)).
- **Rule of thumb:** about 0.5 to 1.5 mm between ridges. Use straight ridges for turning and diamonds for holding.

**Prompt phrase:**

```text
Add straight knurling to the focus ring, with 1 mm between ridges, and a fine diamond knurl
to the aperture ring.
```

**Neighboring words:** *pitch* (the distance between ridges), *fluting* (wider grooves), *tactile cue* (a shape that tells the hand what to do)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Loft

![The neck of a perfume bottle. Bad: Square body, round neck, a shelf in between. Good: Loft: the square turns into the circle.](images/hard-surface-and-product-form/loft.png)

**Look at:** the shoulders of the bottle. On the right the square changes into the circle little by little.

**What it is:** A smooth surface stretched over a series of outlines, even if the outlines have different shapes.

**When to use it:** Use it for bottle necks, handles, hulls, and ducts.

**Typical value:**

- **Sourced:** Rhino's Loft fits a surface through the chosen curves, in the order you pick them ([McNeel, Loft](https://docs.mcneel.com/rhino/8/help/en-us/commands/loft.htm)).
- **Rule of thumb:** start with three to five outlines. More outlines often make the surface wavy.

**Prompt phrase:**

```text
Loft the shoulder from the rounded square body (60 mm) to the round neck (18 mm) over a
height of 30 mm.
```

**Neighboring words:** *cross-section* (one of the outlines), *sweep* (one outline moved along a path), *transition* (the part where a shape changes)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Crowned surface

![The same glossy refrigerator door in a room. Bad: Dead flat: one mirror, it looks like a cutout. Good: Crowned: the face bulges slightly, light rolls.](images/hard-surface-and-product-form/crowned-surface.png)

**Look at:** the light stripes on the door. On the right they bend, so the metal looks full.

**What it is:** A nearly flat panel that bulges out a little.

**When to use it:** Use it on large flat faces: doors, hoods, lids, and screens' back covers.

**Typical value:**

- **Sourced:** for engineers a crown adds stiffness. For designers it controls highlights ([Car Design News, glossary](https://www.cardesignnews.com/designers/a-is-fora-comprehensive-glossary-of-automotive-design-terms/506932)).
- **Rule of thumb:** a bulge of about 0.5% to 2% of the width is enough. Big flat faces look hollow without it.

**Prompt phrase:**

```text
Crown the refrigerator door by 8 mm at the center so reflections bend softly and the panel
doesn't look dented.
```

**Neighboring words:** *highlight* (the bright reflection that shows the form), *oil canning* (a thin flat panel that looks wavy), *compound curve* (bending in two directions)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Character line

![The side of an electric car. Bad: A bare flank: the door looks like a balloon. Good: Character line: one crisp crease, then it fades.](images/hard-surface-and-product-form/character-line.png)

**Look at:** the crease on the side of the car. It catches light above and shade below, then fades out.

**What it is:** A crease along a body panel that adds tension and guides the eye.

**When to use it:** Use it on large sides that look empty or swollen.

**Typical value:**

- **Sourced:** designers use such lines for definition and interest, and to direct the viewer's eye ([Car Design News, glossary](https://www.cardesignnews.com/designers/a-is-fora-comprehensive-glossary-of-automotive-design-terms/506932)).
- **Rule of thumb:** one strong line is enough. Let it start sharp, rise by 2 to 4 degrees, and fade before the end.

**Prompt phrase:**

```text
Add one character line from the front wheel arch, rising 3 degrees toward the rear. Keep it
crisp at the door and fade it out before the tail light.
```

**Neighboring words:** *shoulder line* (the line under the windows), *feature line* (a stronger fold), *swage line* (a pressed ridge)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Polished chamfer

![An aluminum smartwatch case. Bad: A plain edge: glass and metal just stop. Good: Polished chamfer: a thin mirror line frames it.](images/hard-surface-and-product-form/polished-chamfer.png)

**Look at:** the thin bright line around the screen. Only the right watch has it.

**What it is:** A narrow angled cut on an edge, polished so it shines against a matte body.

**When to use it:** Use it where a premium object needs one precise highlight, such as a watch, phone, or knob.

**Typical value:**

- **Sourced:** a chamfer is a flat bevel, while a fillet is round ([Wikipedia, Fillet](https://en.wikipedia.org/wiki/Fillet_(mechanics))).
- **Rule of thumb:** about 0.3 to 0.8 mm wide, at 45 degrees. Use it on one edge only.

**Prompt phrase:**

```text
Cut a 0.5 mm polished chamfer at 45 degrees around the watch glass. Keep the rest of the
case bead-blasted and matte.
```

**Neighboring words:** *bead-blasted* (an even matte metal finish), *diamond-cut* (cut to a mirror with a diamond tool), *edge highlight* (the line of light itself)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Material break

![A cordless drill. Bad: One plastic everywhere: a toy. Good: Material breaks: grip, body, and metal differ.](images/hard-surface-and-product-form/material-break.png)

**Look at:** the grip, the trigger, and the chuck. On the right each one has the material its job needs.

**What it is:** The line where one material or finish stops and another begins.

**When to use it:** Use it on tools, appliances, and gadgets that look like one lump of plastic.

**Typical value:**

- **Sourced:** this work belongs to color, material, and finish (CMF), a field of industrial design ([Wikipedia, CMF design](https://en.wikipedia.org/wiki/CMF_design)).
- **Rule of thumb:** use two or three materials, and change them only at a real seam. Keep one of them on over half the surface.

**Prompt phrase:**

```text
Split the drill into three materials: matte yellow plastic for the body, black textured
rubber for the grip, and brushed steel for the chuck. Put each break on a real seam.
```

**Neighboring words:** *CMF* (color, material, finish), *overmold* (soft rubber molded onto hard plastic), *accent part* (one small part in a strong color)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Micro-bevel

![A hi-fi amplifier cut from aluminum. Bad: 8 mm rounding everywhere: soft, like soap. Good: 1 mm micro-bevels: crisp, with a bright hairline.](images/hard-surface-and-product-form/micro-bevel.png)

**Look at:** the edges of the front plate and the knobs. On the right they stay sharp, with one thin bright line.

**What it is:** A tiny rounding, often under 1 mm, that keeps an edge crisp but lets it catch light.

**When to use it:** Use it on machined metal, electronics, furniture, and glass, where a wide bevel would look like a toy.

**Typical value:**

- **Sourced:** a slight rounding helps an edge catch the highlights that you would also see in real life ([Blender Manual, Bevel Node](https://docs.blender.org/manual/en/latest/render/shader_nodes/input/bevel.html)).
- **Rule of thumb:** 0.3 to 1 mm on machined metal and electronics, and 1 to 2 mm on wood. In the final picture, the bright line should be one to two pixels wide.

**Prompt phrase:**

```text
Give every edge of the aluminum amplifier a 1 mm micro-bevel with 3 segments. Keep the faces
flat, so each edge draws one thin highlight.
```

**Neighboring words:** *bevel* (any cut or rounded edge), *hairline highlight* (the thin bright line), *bevel shader* (rounding faked in the material)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>

## Panel seam

![A small rescue ship in a hangar. Bad: One smooth hull: a plastic toy of any size. Good: Panel seams: built from plates, so it looks big.](images/hard-surface-and-product-form/panel-seams.png)

**Look at:** the body and the wings. On the right, thin lines split them into plates, and some plates are slightly darker.

**What it is:** A thin groove where two plates of a body meet, which shows how the object was built.

**When to use it:** Use it on ships, planes, robots, and machines to show size. Small plates make an object look large.

**Typical value:**

- **Sourced:** model builders ink these grooves so they stand out, and call it panel lining ([Wikipedia, Gundam model](https://en.wikipedia.org/wiki/Gundam_model)).
- **Rule of thumb:** keep one seam width on the whole object. Follow the shape, mix large and small plates, and change the tone of each plate by only 3 to 8%.

**Prompt phrase:**

```text
Divide the hull into plates with 5 mm panel seams that follow its curve. Make some plates 5%
darker, and leave the nose almost free of seams.
```

**Neighboring words:** *shut line* (the gap around a part that opens), *panel lining* (darkening the grooves), *plating* (the pattern of plates)

<sub>[Example source](examples/hard_surface_and_product_form.py)</sub>
