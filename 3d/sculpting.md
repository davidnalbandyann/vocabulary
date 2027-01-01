<!-- status: done -->
# Sculpting

## Form hierarchy

![An ogre bust in clay. Bad: Wrinkles and pores on a shapeless potato. Good: Big masses first, then features, then skin.](images/sculpting/form-hierarchy.png)

**Look at:** the head as a whole. Squint: the left one is still a potato, and the right one is still an ogre.

**What it is:** Sculpting in order: the biggest masses first, then the features, then the fine skin.

**When to use it:** Use it on every sculpt. It is the first thing to check when a detailed model still looks wrong.

**Typical value:**

- **Sourced:** one sculptor's guide gives the same order: simple primary forms, medium secondary forms, and small tertiary forms last ([The Rookies, anatomy study](https://discover.therookies.co/2024/01/21/a-rookies-guide-to-sculpting-an-anatomy-study/)).
- **Rule of thumb:** spend about 60% of the time on the big masses. Shrink the view to thumb size to judge them.

**Prompt phrase:**

```text
Rework the big masses before any detail: skull, jaw, and neck must read at thumbnail size.
Then add features, and add pores last.
```

**Neighboring words:** *primary forms* (the largest shapes), *blockout* (a rough first version), *silhouette* (the outline against the background)

<sub>[Example source](examples/sculpting.py)</sub>

## Secondary forms

![The ogre in green skin, before any fine detail. Bad: Only the big masses: a bald pillow. Good: Secondary forms: brow, nose, cheeks, jaw, ears.](images/sculpting/secondary-forms.png)

**Look at:** the face. The same skull gets a brow, cheekbones, a nose, and ears.

**What it is:** The medium shapes that sit on the big masses and make a subject recognizable.

**When to use it:** Add them once the outline is right, and before you touch any skin detail.

**Typical value:**

- **Sourced:** on a body, they are the peaks and valleys that show muscles and bones ([The Rookies, anatomy study](https://discover.therookies.co/2024/01/21/a-rookies-guide-to-sculpting-an-anatomy-study/)).
- **Rule of thumb:** each one is about one tenth to one third of the size of the head.

**Prompt phrase:**

```text
Add the secondary forms only: a heavy brow, high cheekbones, a broad nose, full lips, and a
strong jaw corner. No wrinkles yet.
```

**Neighboring words:** *landmark* (a bone that shows under the skin), *plane* (one flat-looking area), *blend* (how one shape melts into the next)

<sub>[Example source](examples/sculpting.py)</sub>

## Tertiary detail

![The same head, lit from the side. Bad: Smooth as plastic, like a toy. Good: Tertiary detail: wrinkles, pores, warts.](images/sculpting/tertiary-detail.png)

**Look at:** the forehead and the skin under the eyes. Side light shows every fold.

**What it is:** The finest level of sculpting: wrinkles, pores, scars, and cloth threads.

**When to use it:** Add it last, and mostly where the camera will look.

**Typical value:**

- **Sourced:** these are final touches, added to finish the work ([The Rookies, anatomy study](https://discover.therookies.co/2024/01/21/a-rookies-guide-to-sculpting-an-anatomy-study/)).
- **Rule of thumb:** keep it under about 2% of the head's size. Judge it with a light from the side.

**Prompt phrase:**

```text
Add tertiary detail to the close-up areas only: forehead wrinkles, pores on the nose and
cheeks, and two or three warts.
```

**Neighboring words:** *alpha* (a gray picture used as a stamp), *displacement map* (stored height detail), *grazing light* (light from a low side angle)

<sub>[Example source](examples/sculpting.py)</sub>

## Plane change

![The ogre in gray clay under one hard light. Bad: Soft everywhere: front and side blur together. Good: Clear planes: front, side, and under turn sharply.](images/sculpting/plane-change.png)

**Look at:** the edge where the front of the face turns into the side. On the right, light and shade split there.

**What it is:** The place where a surface turns to face a new direction.

**When to use it:** Use it to fix heads, rocks, or cloth that look soft and swollen.

**Typical value:**

- **Rule of thumb:** reduce the head to about 100 flat planes as a test. If the light still describes it, the structure is right.

**Prompt phrase:**

```text
Sharpen the plane changes: a clear front, side, and under plane on the brow, nose, cheek,
and jaw. Check them with one hard light.
```

**Neighboring words:** *planes of the head* (a teaching model with flat areas), *terminator* (the line where light ends), *mushy* (planes that blur together)

<sub>[Example source](examples/sculpting.py)</sub>

## Asymmetry

![An old ogre, looked at from the front. Bad: Perfect mirror: a mask, not a person. Good: Asymmetry: bent nose, one low brow, a scar.](images/sculpting/asymmetry.png)

**Look at:** the brows, the nose, the mouth, and the ears. Only the right face has lived.

**What it is:** Small differences between the left and right half of a living or worn thing.

**When to use it:** Add it after the symmetric stage, on faces, creatures, clothes, and old objects.

**Typical value:**

- **Sourced:** sculpting tools can mirror every stroke, so work starts symmetric by default ([Blender Manual, Symmetry](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/tool_settings/symmetry.html)).
- **Rule of thumb:** move features by about 1% to 3% of the head's width. Use one larger break, such as a scar.

**Prompt phrase:**

```text
Turn symmetry off. Bend the nose slightly, lower the left brow, lift one corner of the
mouth, and notch one ear.
```

**Neighboring words:** *symmetry* (working on both halves at once), *pose* (turning or tilting the body), *wear* (marks left by use)

<sub>[Example source](examples/sculpting.py)</sub>

## Gesture

![A dragon statue: same head, same scales. Bad: A straight post: stiff, no energy. Good: Gesture: one S-curve runs from base to snout.](images/sculpting/gesture.png)

**Look at:** the line from the base to the snout. The left dragon is a post. The right one is about to strike.

**What it is:** The main flowing line of movement through a whole pose.

**When to use it:** Set it first, before anatomy, on creatures, figures, trees, and even cloth.

**Typical value:**

- **Sourced:** gesture drawing means laying in the action, form, and pose before anything else ([Wikipedia, Gesture drawing](https://en.wikipedia.org/wiki/Gesture_drawing)).
- **Rule of thumb:** you should be able to draw it as one C or S curve.

**Prompt phrase:**

```text
Repose the dragon along one S-curve from the base to the snout. Tilt the head against the
neck, so no part stands straight.
```

**Neighboring words:** *line of action* (the animator's name), *contrapposto* (weight on one leg), *rhythm* (curves that answer each other)

<sub>[Example source](examples/sculpting.py)</sub>

## Crease pinch

![The forehead and eyes of the ogre, close up. Bad: Wrinkles like melted wax: wide and round. Good: Pinched creases: thin dark lines, full folds.](images/sculpting/crease-pinch.png)

**Look at:** the forehead lines. On the left they are wide gutters. On the right they are thin and dark.

**What it is:** Pulling the surface tight on both sides of a fold, so the fold becomes a thin line.

**When to use it:** Use it for wrinkles, lips, eyelids, seams, and leather folds.

**Typical value:**

- **Sourced:** Blender's Crease brush cuts a line and pulls the points together in one stroke ([Blender Manual, Crease](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/brushes/crease.html)).
- **Rule of thumb:** the line should be thin, while the skin next to it swells gently.

**Prompt phrase:**

```text
Pinch the forehead wrinkles into thin lines with soft, full skin between them. No wrinkle
should look like a groove cut with a tool.
```

**Neighboring words:** *pinch brush* (pulls points together), *inflate* (swells the surface), *fold* (where skin doubles over)

<sub>[Example source](examples/sculpting.py)</sub>

## Detail scale

![The same giant next to a hiker. Bad: Huge pores: it reads as a small rubber mask. Good: Fine pores and folds: it reads as a giant.](images/sculpting/detail-scale.png)

**Look at:** the pores next to the tiny hiker. Large pores make the giant look like a small rubber mask.

**What it is:** Matching the size of surface detail to the real size of the subject.

**When to use it:** Use it on giants, miniatures, planets, and food close-ups.

**Typical value:**

- **Rule of thumb:** the larger the subject, the smaller its detail looks on screen. Measure it against a known object.

**Prompt phrase:**

```text
This ogre is 12 m tall. Make pores and wrinkles so fine that they almost vanish at this
distance, and place a person beside it for scale.
```

**Neighboring words:** *scale cue* (something of known size), *frequency* (how tightly detail is packed), *texel density* (texture pixels per meter)

<sub>[Example source](examples/sculpting.py)</sub>

## Surface breakup

![Skin texture across the ogre face. Bad: One noise everywhere: orange peel. Good: Breakup: rough forehead, smooth lids, oily nose.](images/sculpting/surface-breakup.png)

**Look at:** the forehead, eyelids, and nose. On the left all have the same bumps.

**What it is:** Changing the texture from area to area instead of spreading one pattern over everything.

**When to use it:** Use it on skin, bark, stone, and worn metal.

**Typical value:**

- **Rule of thumb:** use at least three zones: rough, smooth, and shiny. Leave some areas almost empty.

**Prompt phrase:**

```text
Vary the skin by zone: coarse on the forehead and jaw, fine pores on the nose and cheeks,
smooth eyelids, and shiny skin on the nose.
```

**Neighboring words:** *noise* (a random pattern), *masking* (protecting an area), *rest area* (a calm part for the eye)

<sub>[Example source](examples/sculpting.py)</sub>

## Sculpt resolution

![The same strokes on two meshes. Bad: Voxel size too big: eyelids and lips turn to steps. Good: Voxel size under a third of the smallest form.](images/sculpting/sculpt-resolution.png)

**Look at:** the eyelids and lips. On the left the mesh has too few points to hold them.

**What it is:** How many points a sculpt has to carry detail.

**When to use it:** Check it whenever a brush leaves steps, or when lines refuse to get thin.

**Typical value:**

- **Sourced:** a voxel remesh rebuilds the sculpt with even faces, and the voxel size sets the resolution ([Blender Manual, Adaptive Resolution](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/introduction/adaptive.html)).
- **Rule of thumb:** the voxel should be about a third of the smallest form you want. Halving it gives about four times the faces.

**Prompt phrase:**

```text
Remesh the head with a voxel size of 3 mm for the features. Then go to 1 mm for the
wrinkles.
```

**Neighboring words:** *voxel* (a tiny cube of space), *dynamic topology* (adds points only where you sculpt), *multiresolution* (several levels stored in one mesh)

<sub>[Example source](examples/sculpting.py)</sub>

## Cavity mask

![A bronze ogre bust. Bad: One flat metal: the detail disappears. Good: Cavity mask: green in the folds, bare on top.](images/sculpting/cavity-mask.png)

**Look at:** the folds and the raised skin. Green patina sits low, and bright metal shows on top.

**What it is:** A black and white map that separates the low parts of a surface from the high parts.

**When to use it:** Use it for patina on bronze, dirt in cracks, and worn paint on raised edges.

**Typical value:**

- **Sourced:** Blender can build a mask straight from the cavities of a sculpt ([Blender Manual, Mask](https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/editing/mask.html)).
- **Rule of thumb:** keep it subtle on skin (about 20% to 30%) and strong on old metal (up to 80%).

**Prompt phrase:**

```text
Use a cavity mask on the bronze: green patina in the folds, bare polished metal on the nose,
brow, and cheekbones.
```

**Neighboring words:** *curvature map* (a similar baked map), *ambient occlusion* (soft shade in tight places), *patina* (the thin layer that forms on old metal)

<sub>[Example source](examples/sculpting.py)</sub>

## Tension folds

![A curtain hung from two hooks. Bad: Even waves: nothing explains the folds. Good: Folds start at the hooks, where cloth is pulled.](images/sculpting/tension-folds.png)

**Look at:** where the folds begin. On the right they start at the hooks and fall from there.

**What it is:** Folds that run out from the points where cloth is held or pulled.

**When to use it:** Use them on curtains, capes, sleeves, and bags. First ask what holds the cloth.

**Typical value:**

- **Rule of thumb:** mark the support points first. Every large fold should start or end at one of them.

**Prompt phrase:**

```text
Hang the curtain from two hooks. Folds must start at the hooks and sag in the middle, with
soft pipes near the bottom.
```

**Neighboring words:** *pipe fold* (a tube-shaped fold that hangs straight), *diaper fold* (sagging cloth between two supports), *compression fold* (cloth pushed together)

<sub>[Example source](examples/sculpting.py)</sub>

## Planar cuts

![A granite boulder. Bad: Bubbly noise: it looks like popcorn or dough. Good: Planar cuts: flat breaks that meet in hard edges.](images/sculpting/planar-cuts.png)

**Look at:** the faces of the rock. On the right, light lands on flat breaks with hard edges.

**What it is:** Slicing a shape with flat cuts, so it breaks like stone.

**When to use it:** Use it for rocks, cliffs, ice, chipped wood, and broken concrete.

**Typical value:**

- **Rule of thumb:** use a few large cuts, then some medium ones, then small chips only along the edges.

**Prompt phrase:**

```text
Rebuild the boulder from planar cuts: about five large faces, ten medium ones, and small
chips on the edges only. No bubbly noise.
```

**Neighboring words:** *chipping* (small broken bits on an edge), *strata* (layers in stone), *trim brush* (the tool that cuts flat)

<sub>[Example source](examples/sculpting.py)</sub>

## Undercut

![A stone relief of a leaf. Bad: The leaf is a bump: no edge, no shadow. Good: Undercut: the edge lifts off and casts a shadow.](images/sculpting/undercut.png)

**Look at:** the edge of the leaf. On the right it lifts away from the slab and drops a dark shadow.

**What it is:** Carving behind a shape, so its edge stands free of the background.

**When to use it:** Use it on reliefs, leaves, hair, and folds that look pasted on.

**Typical value:**

- **Sourced:** high relief can have undercut areas, and low relief usually has none ([Wikipedia, Relief](https://en.wikipedia.org/wiki/Relief)).
- **Rule of thumb:** undercut only the edges that should attract the eye. Molds and 3D printers need extra care there.

**Prompt phrase:**

```text
Undercut the rim of the leaf so it stands about 10 mm off the slab and casts a clear shadow.
Keep the stem attached.
```

**Neighboring words:** *bas-relief* (shallow carving), *high relief* (more than half the depth shows), *overhang* (a part with nothing under it)

<sub>[Example source](examples/sculpting.py)</sub>
