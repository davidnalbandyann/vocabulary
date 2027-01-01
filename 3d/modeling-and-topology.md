<!-- status: done -->
# Modeling and topology

## Edge loop

![The same eye socket, modeled twice. Bad: A plain grid: edges cut across the eyelid. Good: Edge loops: rings that follow the eyelid.](images/modeling-and-topology/edge-loop.png)

**Look at:** the dark lines near the eye. On the right they ring the opening, so the lid is a clean curve.

**What it is:** A chain of edges that runs through four-sided faces and usually closes into a ring.

**When to use it:** Put loops around eyes, mouths, and joints, and along any border that must stay clean or bend.

**Typical value:**

- **Sourced:** a loop needs quads to continue. It stops at a pole, a triangle, or an open edge ([Blender Manual, Structure](https://docs.blender.org/manual/en/latest/modeling/meshes/structure.html)).
- **Rule of thumb:** three loops around an eye or a joint is a good start. Add more only where the surface still breaks.

**Prompt phrase:**

```text
Model the eyelids with at least three closed edge loops around the eye opening. No edge may
cut across the lid.
```

**Neighboring words:** *edge ring* (the edges between two loops), *face loop* (a strip of quads), *loop cut* (the tool that adds a loop)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Edge flow

![The same front wing of a sports car. Bad: Straight grid: jagged wheel arch and lumps. Good: Edge flow follows the arch: a clean curve.](images/modeling-and-topology/edge-flow.png)

**Look at:** the lines around the wheel arch. On the right they bend with it.

**What it is:** The direction that edges take across a surface.

**When to use it:** Plan it before you add detail, above all on car bodies, faces, and anything that bends.

**Typical value:**

- **Sourced:** Blender's manual ties good loops to natural deformation in organic models and animation ([Blender Manual, Structure](https://docs.blender.org/manual/en/latest/modeling/meshes/structure.html)).
- **Rule of thumb:** let edges run along the shape's own lines: around holes, along ridges, and across joints.

**Prompt phrase:**

```text
Rebuild the front wing so the edge flow follows the wheel arch and the shoulder line. Leave
no stair steps at the arch.
```

**Neighboring words:** *topology* (how points, edges, and faces connect), *form line* (a line the shape itself suggests), *deformation* (bending in animation)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Quad topology

![The same monkey head, smoothed by two subdivision steps. Bad: Messy triangles: the smooth surface is lumpy. Good: Clean quads: highlights flow without a wobble.](images/modeling-and-topology/quad-topology.png)

**Look at:** the highlights on the forehead and ear. On the left they wobble, and the small cage shows why.

**What it is:** Building a surface from four-sided faces, so it can be smoothed and edited in clean strips.

**When to use it:** Use it for anything that will be subdivided, animated, or edited later.

**Typical value:**

- **Sourced:** Pixar's notes say a good cage is mostly quads, with few points that don't join four edges ([Pixar, OpenSubdiv Modeling Tips](https://github.com/PixarAnimationStudios/OpenSubdiv/blob/release/documentation/mod_notes.rst)).
- **Rule of thumb:** aim for quads everywhere that shows. Hide the few triangles in flat or covered places.

**Prompt phrase:**

```text
Deliver the mesh in quads only. Triangles are allowed only on hidden, flat areas that never
bend.
```

**Neighboring words:** *triangulate* (splitting faces into triangles for export), *subdivision cage* (the coarse mesh that gets smoothed), *extraordinary vertex* (a point without four edges)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## N-gon

![A round window cut into a curved steel hull. Bad: Two huge n-gons: dents and smears in the steel. Good: Only quads around the hole: an even curve.](images/modeling-and-topology/n-gon.png)

**Look at:** the metal around the hole. On the left the reflections fold and smear.

**What it is:** A face with more than four sides.

**When to use it:** Keep n-gons on flat areas only. Replace them with quads on curved, shiny, or moving surfaces.

**Typical value:**

- **Sourced:** Blender defines it as any face with more than four points ([Blender Manual, Glossary](https://docs.blender.org/manual/en/latest/glossary/index.html)).
- **Rule of thumb:** after every cut, check curved areas with a shiny test material before you add more detail.

**Prompt phrase:**

```text
Remove the n-gons around the window cutout. Rebuild that area in quads with two rings of
edges around the hole.
```

**Neighboring words:** *tri* (a three-sided face), *shading artifact* (a dent that is only in the light), *topology cleanup* (rebuilding faces after a cut)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Pole

![The flat top of a polished brass button. Bad: 12 edges meet at one pole: a pinched star. Good: Quads across the top: an even mirror.](images/modeling-and-topology/pole.png)

**Look at:** the middle of the button. The left reflection comes to a sharp peak where twelve edges meet.

**What it is:** A point where three, five, or more edges meet instead of four.

**When to use it:** You can't avoid all poles. Move them to flat, still, or hidden areas.

**Typical value:**

- **Sourced:** Pixar warns that a point surrounded by triangles can turn wavy when it is smoothed ([Pixar, OpenSubdiv Modeling Tips](https://github.com/PixarAnimationStudios/OpenSubdiv/blob/release/documentation/mod_notes.rst)).
- **Rule of thumb:** three or five edges is normal. Six or more on a shiny curve usually shows.

**Prompt phrase:**

```text
Replace the 12-edge pole on top of the button with a grid of quads. Keep poles of three or
five edges off the highlight.
```

**Neighboring words:** *E-pole* (five edges), *N-pole* (three edges), *grid fill* (a tool that closes a round hole with quads)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Support loop

![A camera body, smoothed by the same subdivision. Bad: No support loops: the box melts into an egg. Good: Support loops near each edge hold the shape.](images/modeling-and-topology/support-loop.png)

**Look at:** the camera's corners. Both sides get the same smoothing, but only the right keeps its boxes.

**What it is:** An extra edge loop placed close to an edge, so smoothing can't round it off.

**When to use it:** Use it on every hard edge of a model that will be subdivided.

**Typical value:**

- **Sourced:** Blender's manual shows a cube that gets boxier as loops are added near its edges ([Blender Manual, Subdivision Surface](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/subdivision_surface.html)).
- **Rule of thumb:** the closer the loop, the sharper the edge. Start at about 2% to 5% of the face width.

**Prompt phrase:**

```text
Add support loops on both sides of each hard edge, about 3% of the face width away, so the
body stays boxy at subdivision level 3.
```

**Neighboring words:** *holding edge* (the same idea), *bevel* (rounding an edge with real faces), *control cage* (the mesh before smoothing)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Crease weight

![A dagger from a low cage with the same subdivision. Bad: Crease 0 everywhere: blade like a soap bar. Good: Crease 1 on the cutting edge and the ridge.](images/modeling-and-topology/crease-weight.png)

**Look at:** the blade. The left one is round like soap. The right one has a ridge and a cutting edge.

**What it is:** A number stored on an edge that tells subdivision how sharp to keep it.

**When to use it:** Use it when extra support loops would make the cage heavy or stretch its surface.

**Typical value:**

- **Sourced:** in OpenSubdiv, sharpness 0 is smooth and 10 is fully sharp. Values between give a semi-sharp edge ([Pixar, Subdivision Surfaces](https://github.com/PixarAnimationStudios/OpenSubdiv/blob/release/documentation/subdivision_surfaces.rst)).
- **Rule of thumb:** a real edge is never perfectly sharp. Lower the crease a little, or finish with a tiny bevel.

**Prompt phrase:**

```text
Set a full crease on the blade's cutting edge and center ridge. Keep the rest of the cage at
0.
```

**Neighboring words:** *semi-sharp crease* (sharp but slightly rounded), *support loop* (the geometry way to do this), *edge weight* (the same slot in some programs)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Subdivision surface

![A rubber duck from one coarse cage. Bad: The raw cage: every face is visible. Good: Subdivision surface, level 3: one smooth skin.](images/modeling-and-topology/subdivision-surface.png)

**Look at:** the skin of the duck. Both start from the same coarse cage.

**What it is:** A method that splits each face again and again until a coarse cage becomes a smooth surface.

**When to use it:** Use it for smooth objects that you want to edit through a few points.

**Typical value:**

- **Sourced:** level 1 splits a quad into 4, level 2 into 16, and so on ([Pixar, Subdivision Surfaces](https://github.com/PixarAnimationStudios/OpenSubdiv/blob/release/documentation/subdivision_surfaces.rst)).
- **Rule of thumb:** use level 1 while you work and 2 or 3 for the final render. Go higher only for large close-ups.

**Prompt phrase:**

```text
Model the duck as a light quad cage, then render it with a Catmull-Clark subdivision surface
at level 3.
```

**Neighboring words:** *Catmull-Clark* (the usual smoothing rule), *limit surface* (the perfectly smooth result), *tessellation* (splitting faces while rendering)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Boolean

![A dice block from one cube. Bad: Dots laid on top: flat stickers, square corners. Good: Boolean: round pits cut out, corners cut off.](images/modeling-and-topology/boolean.png)

**Look at:** the dots and the corners. On the right they are real cuts that catch light.

**What it is:** Cutting, joining, or intersecting one solid with another.

**When to use it:** Use it for holes, pockets, vents, and other hard cuts that would be slow to model by hand.

**Typical value:**

- **Sourced:** only closed (manifold) meshes are guaranteed to give a proper result ([Blender Manual, Boolean Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/booleans.html)).
- **Rule of thumb:** clean up after each cut. Add a small bevel, and check curved areas for n-gons.

**Prompt phrase:**

```text
Cut the dice pips with a boolean difference, as shallow round pits. Then bevel each rim
slightly.
```

**Neighboring words:** *cutter* (the shape that removes material), *union*, *difference*, and *intersect* (the three operations)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Retopology

![A scanned ogre bust, to be animated. Bad: Raw scan: triangle soup nobody can animate. Good: Retopology: few, even quads along the forms.](images/modeling-and-topology/retopology.png)

**Look at:** the lines. The left mesh is a dense, random net. The right one is an even grid you can edit.

**What it is:** Building a new, clean mesh on top of a messy or very dense one.

**When to use it:** Do it after sculpting or scanning, before UVs, rigging, or export.

**Typical value:**

- **Sourced:** Blender's manual says no perfect automatic tool exists, and that animation needs manual work ([Blender Manual, Retopology](https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html)).
- **Rule of thumb:** keep only the faces that change the outline or bend. Bake the small detail into a normal map.

**Prompt phrase:**

```text
Retopologize the ogre scan to about 10,000 quads. Put loops around the eyes, mouth, and
neck, and bake the skin detail into a 4K normal map.
```

**Neighboring words:** *high-poly* (the detailed source), *low-poly* (the clean result), *remesh* (an automatic version)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Manifold mesh

![A teapot for 3D printing. Red marks open edges. Bad: Holes and open rims: no clear inside. Good: Watertight: every edge joins two faces.](images/modeling-and-topology/manifold-mesh.png)

**Look at:** the red lines. Each one marks an edge with a face on only one side.

**What it is:** A closed surface with a clear inside and outside, like something that could hold water.

**When to use it:** You need it for 3D printing, booleans, fluid simulation, and glass.

**Typical value:**

- **Sourced:** a hole, a loose edge, or an edge shared by three faces makes a mesh non-manifold ([Blender Manual, Glossary](https://docs.blender.org/manual/en/latest/glossary/index.html)).
- **Rule of thumb:** run the non-manifold check before every export or print. The target is zero.

**Prompt phrase:**

```text
Make the teapot watertight. Close the lid opening, the spout, and the side hole, and confirm
that no non-manifold edges remain.
```

**Neighboring words:** *watertight* (the everyday word), *boundary edge* (an edge with one face), *internal face* (a face trapped inside)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Face orientation

![A toy robot. The engine hides faces seen from behind. Bad: Flipped faces: panels vanish, insides show. Good: All faces point outward: the body is solid.](images/modeling-and-topology/face-orientation.png)

**Look at:** the robot's body. On the left, whole panels are missing because they face inward.

**What it is:** The side of a face that counts as the outside.

**When to use it:** Check it after mirroring, joining, or importing, and always before export to a game engine or the web.

**Typical value:**

- **Sourced:** in glTF, a material that isn't double-sided hides faces seen from behind ([Khronos, glTF 2.0 Specification](https://raw.githubusercontent.com/KhronosGroup/glTF/main/specification/2.0/Specification.adoc)).
- **Rule of thumb:** turn on the face-orientation overlay. Every outer face should show the front color.

**Prompt phrase:**

```text
Recalculate the normals so every face points outward, then export with double-sided
rendering turned off.
```

**Neighboring words:** *normal* (the arrow that points out of a face), *back-face culling* (hiding faces seen from behind), *flipped normal* (one that points in)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Wall thickness

![A glass cup of tea. Bad: Zero thickness: it bends light like a block. Good: Real wall thickness: rim, base, and edges.](images/modeling-and-topology/wall-thickness.png)

**Look at:** the rim and the base. Only the right cup has glass you could touch.

**What it is:** The distance between the inner and outer surface of a hollow object.

**When to use it:** Give it to glass, cups, shells, clothes, and anything you will 3D print.

**Typical value:**

- **Sourced:** Blender's Solidify modifier adds this depth to any surface ([Blender Manual, Solidify Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html)).
- **Rule of thumb:** about 2 to 4 mm for a drinking glass. For plastic 3D prints, stay above about 1 mm.

**Prompt phrase:**

```text
Give the glass cup real walls 3 mm thick, a base 8 mm thick, and a rounded rim, all modeled
at real size.
```

**Neighboring words:** *shell* (the hollow skin), *solidify* (the tool that adds it), *single-sided surface* (a sheet with no thickness)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Sweep

![A bent copper pipe on a wall. Bad: Straight pieces: thin elbows and dark gaps. Good: Sweep: one profile carried along one curve.](images/modeling-and-topology/sweep.png)

**Look at:** the corners of the pipe. On the right the tube keeps the same width through each bend.

**What it is:** Moving one flat outline along a curve to make a solid.

**When to use it:** Use it for pipes, cables, handrails, frames, and trim.

**Typical value:**

- **Sourced:** Blender calls this a curve bevel, and it can use a round profile or a shape you draw ([Blender Manual, Curve Geometry](https://docs.blender.org/manual/en/latest/modeling/curves/properties/geometry.html)).
- **Rule of thumb:** keep the bend radius at least twice the pipe radius, or the inside of the bend folds.

**Prompt phrase:**

```text
Build the copper pipe as one sweep: a round profile, 20 mm wide, along a single curve with
50 mm bends.
```

**Neighboring words:** *profile* (the outline that moves), *path* (the curve it follows), *bend radius* (how tight the corner is)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Even edge spacing

![A bending rubber tentacle with the same 30 rings. Bad: Crowded and sparse rings: kinks at the bends. Good: Even spacing: the bend stays round.](images/modeling-and-topology/even-edge-spacing.png)

**Look at:** the two bends. The rings are equal in number, but only the right ones are spread evenly.

**What it is:** Keeping edges at similar distances, so each part of a shape gets a fair share of detail.

**When to use it:** Use it on tentacles, tails, ropes, cloth, and any surface that bends along its length.

**Typical value:**

- **Sourced:** remesh tools rebuild a mesh with even, uniform faces for this reason ([Blender Manual, Retopology](https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html)).
- **Rule of thumb:** keep neighboring faces within about twice each other's size. Add rings only where the bend is tighter.

**Prompt phrase:**

```text
Space the tentacle's 30 rings evenly along its curve, and keep the faces close to square.
```

**Neighboring words:** *face density* (faces per area), *aspect ratio* (long side divided by short side), *relax* (a tool that evens out spacing)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Shrinkwrap

![A leather strap on a cactus-shaped pot. Bad: The strap cuts in and floats away. Good: Shrinkwrap: it hugs the surface, 3 mm off.](images/modeling-and-topology/shrinkwrap.png)

**Look at:** the strap. On the left it cuts through the ribs. On the right it follows them.

**What it is:** Pulling one mesh onto the surface of another.

**When to use it:** Use it for straps, seams, decals, armor, and for retopology over a sculpt.

**Typical value:**

- **Sourced:** an offset value keeps the wrapped mesh a fixed distance off the target ([Blender Manual, Shrinkwrap Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/shrinkwrap.html)).
- **Rule of thumb:** offset it by about half the strap's thickness, and give it enough points to follow every bump.

**Prompt phrase:**

```text
Shrinkwrap the leather strap to the pot with a 3 mm offset. It must touch everywhere and cut
through nowhere.
```

**Neighboring words:** *projection* (pushing points in one direction), *conform* (making one shape follow another), *clipping* (one object cutting through another)

<sub>[Example source](examples/modeling_and_topology.py)</sub>

## Lattice deform

![The same paint tube, bent for an ad. Bad: Rotated pieces: the body breaks at each joint. Good: Lattice: one cage bends everything together.](images/modeling-and-topology/lattice-deform.png)

**Look at:** the colored bands. On the left they split apart. On the right they bend as one body.

**What it is:** Bending an object by moving the few points of a simple cage around it.

**When to use it:** Use it to bend, squash, or taper a finished model without editing its mesh.

**Typical value:**

- **Sourced:** one lattice can move many objects at once, and even particles ([Blender Manual, Lattice Modifier](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/lattice.html)).
- **Rule of thumb:** 3 or 4 points per side is enough for a smooth bend. The object needs its own edge loops where it bends.

**Prompt phrase:**

```text
Bend the whole paint tube by about 65 degrees with one lattice, so the cap, neck, and bands
move together.
```

**Neighboring words:** *free-form deformation* (the research name), *bend deformer* (a ready-made version), *cage* (the points you move)

<sub>[Example source](examples/modeling_and_topology.py)</sub>
