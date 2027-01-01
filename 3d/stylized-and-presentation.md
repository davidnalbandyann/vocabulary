<!-- status: done -->
# Stylized looks and presentation

## Toon ramp

![A cartoon fox for a children's app. Bad: Smooth shading: it looks like a plastic figure. Good: Toon ramp: two flat tones with a hard edge.](images/stylized-and-presentation/toon-ramp.png)

**Look at:** the edge between light and shade. On the right it is one clean line.

**What it is:** Replacing smooth shading with two or three flat tones.

**When to use it:** Use it for cartoons, app mascots, and games with an anime look.

**Typical value:**

- **Sourced:** a color ramp with the Constant setting jumps from one color to the next with no blend ([Blender Manual, Color Ramp](https://docs.blender.org/manual/en/latest/interface/controls/templates/color_ramp.html)).
- **Rule of thumb:** two tones for most parts, and a third only for shine. Make the shade cooler, not just darker.

**Prompt phrase:**

```text
Shade the fox with a two-step toon ramp: full orange in the light, a cooler brown-orange in
the shade, and a hard edge.
```

**Neighboring words:** *cel shading* (the name from hand-drawn film), *ramp* (a strip of colors that replaces shading), *shadow color* (the tone of the shaded side)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Inverted hull

![The same fox in flat colors. Bad: No outline: paws, tail, and body run together. Good: Inverted hull: a dark line around every part.](images/stylized-and-presentation/inverted-hull.png)

**Look at:** the paws and the tail. The dark line separates orange from orange.

**What it is:** An outline made from a slightly larger copy of the model, turned inside out and painted dark.

**When to use it:** Use it for toon characters, selected objects, and sticker looks.

**Typical value:**

- **Rule of thumb:** make the line about 1% to 2% of the character's height, and thinner around the face.

**Prompt phrase:**

```text
Add an inverted-hull outline in dark purple, 2.5 cm thick on the body and thinner around the
eyes. Every part needs its own line.
```

**Neighboring words:** *outline pass* (lines drawn after the render), *Freestyle* (a line renderer), *line weight* (how thick a line is)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Clay render

![Review the shape of a chair. Bad: Full materials: wood and fabric hide the form. Good: Clay render: one gray, only the shape speaks.](images/stylized-and-presentation/clay-render.png)

**Look at:** the seat and the legs. In gray you notice the curve first, not the stripes.

**What it is:** A render in which everything has one plain matte gray.

**When to use it:** Use it to review shape and light before you spend time on materials, or to show work in a portfolio.

**Typical value:**

- **Rule of thumb:** use a gray of about 60% to 75% brightness, a matte surface, and one soft key light.

**Prompt phrase:**

```text
Give me a clay render of the chair: one warm gray for everything, a matte surface, one large
softbox, and the same camera as the final shot.
```

**Neighboring words:** *wireframe render* (shows the mesh lines), *blockout* (a rough first model), *ambient occlusion pass* (soft shade in the corners)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Matcap

![A sculptor checks a monster while working. Bad: Flat viewport color: the folds can't be seen. Good: Matcap: a painted ball lights every fold at once.](images/stylized-and-presentation/matcap.png)

**Look at:** the wrinkles. Both pictures have no lamp in the scene at all.

**What it is:** A picture of a lit ball that gives each surface direction its color.

**When to use it:** Use it while sculpting, for quick previews, and for stylized web 3D that must run fast.

**Typical value:**

- **Sourced:** in Blender's viewport, a MatCap is a material capture that lights the objects ([Blender Manual, Viewport Shading](https://docs.blender.org/manual/en/latest/editors/3dview/display/shading.html)).
- **Rule of thumb:** pick a red wax or gray clay picture with one soft highlight. Don't use it when lights must move.

**Prompt phrase:**

```text
Use a red wax matcap in the sculpting view, so every fold shows without any light setup.
```

**Neighboring words:** *lit sphere* (the older name), *viewport shading* (how the work view looks), *unlit* (no light calculation at all)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Cutaway view

![How a coffee machine works. Bad: Closed: you see a box and have to believe the text. Good: Cutaway: one corner is gone, and all is visible.](images/stylized-and-presentation/cutaway.png)

**Look at:** the open corner. The orange cut surface tells you that the machine was sliced.

**What it is:** Removing a part of the outside to show what is inside.

**When to use it:** Use it for machines, buildings, bodies, and product pages.

**Typical value:**

- **Rule of thumb:** cut away about a quarter, color the cut surface in one bright flat tone, and keep the inside parts whole.

**Prompt phrase:**

```text
Cut away the front corner of the coffee machine. Show boiler, pump, pipes, and water tank,
and paint every cut face in bright orange.
```

**Neighboring words:** *cross-section* (a flat slice through everything), *ghosting* (a see-through shell), *section plane* (the tool that makes the cut)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Material variants

![One kettle, offered in four finishes. Bad: Four renders with new angles: you can't compare. Good: Same camera, same light: only the finish changes.](images/stylized-and-presentation/color-material-variants.png)

**Look at:** the position of the four kettles. On the right only the finish changes.

**What it is:** Showing the same object in several finishes, with everything else locked.

**When to use it:** Use it for shops, color choices, and client reviews.

**Typical value:**

- **Sourced:** for 3D shop models, glTF has an extension that stores several material variants in one file ([Khronos, KHR_materials_variants](https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_materials_variants/README.md)).
- **Rule of thumb:** lock camera, light, and pose. Three to six variants fit in one view.

**Prompt phrase:**

```text
Render the kettle in four finishes: cream gloss, matte black, copper, green gloss. Same
camera, same light, same angle, equal gaps.
```

**Neighboring words:** *colorway* (one color version), *configurator* (a page that lets you switch), *look development* (finding the right finish)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>

## Turntable

![Show a camera model to a client. Bad: The model flips around: you never see its shape. Good: Turntable: one slow, even turn at a fixed height.](images/stylized-and-presentation/turntable.gif)

**Look at:** the camera model. On the left you can't study any side. On the right you see every side for the same time.

**What it is:** A looping shot in which the object makes one full turn at constant speed.

**When to use it:** Use it to present a model, in portfolios, and on product pages.

**Typical value:**

- **Rule of thumb:** 4 to 10 seconds for one turn, the camera slightly above the object, and no easing, so that it loops cleanly.

**Prompt phrase:**

```text
Make a turntable: one full turn in 6 seconds at constant speed, camera fixed 15 degrees
above, and a first frame that matches the last.
```

**Neighboring words:** *orbit* (the camera moves instead), *hero shot* (the single best angle), *seamless loop* (the end runs into the start)

<sub>[Example source](examples/stylized_and_presentation.py)</sub>
