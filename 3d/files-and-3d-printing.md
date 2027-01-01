<!-- status: done -->
# Files and 3D printing

## Real-world scale

![An armchair placed in a living room with AR. Bad: Wrong units: the chair is as tall as a toy. Good: Meters: the seat is at knee height.](images/files-and-3d-printing/real-world-scale.png)

**Look at:** the chair next to the person. On the left the program read the file in the wrong unit.

**What it is:** Modeling everything in its true size, in meters or millimeters.

**When to use it:** Set it before the first shape. Light, blur, physics, and AR all depend on it.

**Typical value:**

- **Sourced:** in glTF files the unit for all lengths is the meter ([Khronos, glTF 2.0 Specification](https://raw.githubusercontent.com/KhronosGroup/glTF/main/specification/2.0/Specification.adoc)).
- **Rule of thumb:** a chair seat is about 45 cm high, a door is 2 m, and a table is 75 cm.

**Prompt phrase:**

```text
Build the chair at real-world scale: seat height 45 cm, total height 80 cm. Export in meters
so it stands correctly in AR.
```

**Neighboring words:** *unit scale* (what one unit means), *reference person* (a figure used to judge size), *AR* (a 3D object shown in your room)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Apply scale

![A rounded street sign, stretched from a cube. Bad: Scale left at 4 x 1: round edges become ovals. Good: Scale applied first: every edge has one radius.](images/files-and-3d-printing/apply-scale.png)

**Look at:** the rounded edges of the sign. On the left they are stretched into ovals.

**What it is:** Turning an object's stretch into its real shape, so tools work evenly again.

**When to use it:** Do it before bevels, physics, rigging, and export.

**Typical value:**

- **Sourced:** applying resets the scale values to 1.0, and it is recommended before rigging and animation ([Blender Manual, Apply](https://docs.blender.org/manual/en/latest/scene_layout/object/editing/apply.html)).
- **Rule of thumb:** if the scale is not 1, 1, 1, apply it.

**Prompt phrase:**

```text
Apply scale on the sign before adding the bevel, so that every corner gets the same 5 cm
radius.
```

**Neighboring words:** *transform* (position, rotation, and scale), *non-uniform scale* (different on each axis), *freeze transformations* (the name in Maya)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Up axis

![A robot exported from one program into another. Bad: Z-up file read as Y-up: it lies on its back. Good: Axis converted on export: it stands.](images/files-and-3d-printing/up-axis.png)

**Look at:** the robot and the blue line. It is the same file, read with another idea of "up".

**What it is:** The axis that a program treats as up: Y in some, Z in others.

**When to use it:** Check it at every export and import.

**Typical value:**

- **Sourced:** glTF uses +Y as up, and the front of a model faces +Z ([Khronos, glTF 2.0 Specification](https://raw.githubusercontent.com/KhronosGroup/glTF/main/specification/2.0/Specification.adoc)).
- **Rule of thumb:** Blender and Unreal use Z up. Unity, Maya, and glTF use Y up.

**Prompt phrase:**

```text
Export with Y up and the face toward +Z, and apply the rotation so the object shows 0, 0, 0
after import.
```

**Neighboring words:** *coordinate system* (the three axes), *handedness* (which way the third axis points), *forward axis* (the direction of the front)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Geometry quantization

![A ceramic cat for a web shop. Both files have the same points. Bad: 8 bits: points snap to a grid, the glaze ripples. Good: 14 bits: smooth, and the file is still small.](images/files-and-3d-printing/geometry-quantization.png)

**Look at:** the curved cheeks and the nose. On the left the points snapped to a coarse grid.

**What it is:** Rounding the position of each point to save file size.

**When to use it:** Use it for 3D on the web, and look closely at smooth, shiny parts afterwards.

**Typical value:**

- **Sourced:** a glTF extension stores compressed geometry with Google's Draco library ([Khronos, KHR_draco_mesh_compression](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_draco_mesh_compression/README.md)).
- **Rule of thumb:** 11 to 14 bits for positions, and 8 to 10 for normals. Below 10 bits, smooth surfaces show steps.

**Prompt phrase:**

```text
Compress the model with Draco at 14 bits for positions, and compare the face with the
original before publishing.
```

**Neighboring words:** *Draco* (a compression library), *glTF* (a 3D file format for the web), *bit depth* (how many steps a value can take)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Layer height

![A printed ogre bust, 2.5 cm tall. Bad: 0.8 mm layers: steps all over the skull. Good: 0.2 mm layers: the face is easy to read.](images/files-and-3d-printing/layer-height.png)

**Look at:** the top of the bald head. On the left the layers look like a map with height lines.

**What it is:** The thickness of each printed layer.

**When to use it:** Choose it for each print: thin for faces and domes, thick for brackets and boxes.

**Typical value:**

- **Rule of thumb:** 0.08 to 0.12 mm for figures and 0.2 mm for most parts, with a 0.4 mm nozzle.

**Prompt phrase:**

```text
Print the bust at a layer height of 0.1 mm, and use thinner layers on the top of the head
only.
```

**Neighboring words:** *nozzle* (the hole that plastic comes out of), *stair-stepping* (visible layers on slopes), *adaptive layers* (height that changes along the print)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Overhang angle

![The letter T, printed standing up. Bad: 90 degree overhang: strands sag into the air. Good: 45 degree slope: each layer rests on the last.](images/files-and-3d-printing/overhang-angle.png)

**Look at:** the underside of the arms. On the left the plastic had nothing below it, so it sagged into strings.

**What it is:** How far a printed wall leans out over empty air.

**When to use it:** Check it before you print anything with arms, arches, or ledges.

**Typical value:**

- **Sourced:** up to about 45 degrees usually prints without supports ([Hubs, Supports in 3D printing](https://www.hubs.com/knowledge-base/supports-3d-printing-technology-overview/)).
- **Rule of thumb:** turn a flat ledge into a 45-degree slope, and it needs no support.

**Prompt phrase:**

```text
Change the arms of the letter T so they slope at 45 degrees underneath, and print it with no
support material.
```

**Neighboring words:** *support* (extra plastic that holds a print up), *bridge* (plastic pulled straight between two points), *chamfer* (a slanted cut)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Print orientation

![A printed hook holds a heavy bag. Bad: Printed standing: it snaps between two layers. Good: Printed lying down: layers run along the curve.](images/files-and-3d-printing/print-orientation.png)

**Look at:** the break in the hook. It follows the layers, which are the weakest direction.

**What it is:** Which side of the model lies on the printer's plate.

**When to use it:** Choose it by strength first, then by looks, then by the amount of support.

**Typical value:**

- **Sourced:** a guide from a printer maker lists orientation on the print bed as part of good design ([Prusa, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)).
- **Rule of thumb:** lay parts so that the pulling force runs along the layers, never across them.

**Prompt phrase:**

```text
Print the hook lying on its side, so that the layers follow its curve and the load never
pulls them apart.
```

**Neighboring words:** *layer adhesion* (how well layers stick together), *print bed* (the plate), *anisotropic* (strong in one direction, weak in another)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Clearance

![A printed jar with a slip-on lid. Bad: 0 mm gap: the lid stops at the rim. Good: 0.3 mm gap: the lid slides down and closes.](images/files-and-3d-printing/clearance.png)

**Look at:** the lid. On the left it is exactly as wide as the jar, so it does not go on.

**What it is:** The small gap left between two parts that must fit together.

**When to use it:** Plan it for lids, hinges, pegs, gears, and phone cases.

**Typical value:**

- **Sourced:** two parts with no tolerance will probably not fit together ([Prusa, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)).
- **Rule of thumb:** 0.2 mm per side for a snug fit and 0.4 mm for moving parts. Print a small test piece first.

**Prompt phrase:**

```text
Leave 0.3 mm of clearance on each side between lid and jar, and give me a small ring to test
the fit.
```

**Neighboring words:** *tolerance* (how far a size may be off), *press fit* (held by friction), *kerf* (the width that a cut removes)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>

## Infill

![A printed egg, cut open. Bad: Solid: heavy and slow to print. Good: Gyroid at 15%: light, and the shell is carried.](images/files-and-3d-printing/infill.png)

**Look at:** inside the egg. On the left it is solid plastic. On the right a light lattice carries the shell.

**What it is:** The pattern that fills the inside of a printed part.

**When to use it:** Set it for every print. It decides weight, time, and strength.

**Typical value:**

- **Rule of thumb:** 10% to 20% for figures and 30% to 50% for working parts. Extra walls add more strength than extra infill.

**Prompt phrase:**

```text
Print it with 3 walls and 15% gyroid infill instead of solid plastic.
```

**Neighboring words:** *gyroid* (a wavy lattice that is strong in all directions), *shell* (the outer walls), *lattice* (an open structure)

<sub>[Example source](examples/files_and_3d_printing.py)</sub>
