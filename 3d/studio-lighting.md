<!-- status: done -->
# Studio lighting

## Softbox size

![A glazed vase. The light has the same power. Bad: Small lamp: a hard dot and a knife-edge shadow. Good: Large softbox up close: long glow, soft shadow.](images/studio-lighting/softbox-size.png)

**Look at:** the shine on the vase and the edge of its shadow.

**What it is:** How large the light looks from the object. That decides how soft the shadows and the shine are.

**When to use it:** Set this before you touch brightness.

**Typical value:**

- **Sourced:** the larger a softbox is compared with the subject, the softer its light ([Wikipedia, Softbox](https://en.wikipedia.org/wiki/Softbox)).
- **Rule of thumb:** for soft light, make it at least as large as the object, and place it about one to two widths away.

**Prompt phrase:**

```text
Light the vase with one 2 m softbox from the upper left, 2 m away. I want one long soft
highlight and a shadow with no hard edge.
```

**Neighboring words:** *hard light* (a small or far source), *diffusion* (cloth that spreads light), *specular highlight* (the reflection of the light)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Strip light

![A black wine bottle on a dark table. Bad: One round lamp: the shape gets lost in the black. Good: Two strip lights: long clean lines show the curve.](images/studio-lighting/strip-light.png)

**Look at:** the sides of the bottle. Two thin lines show its full outline.

**What it is:** A long, narrow softbox that draws a clean line of light along an object.

**When to use it:** Use it on bottles, phones, cars, bodies, and anything dark and glossy.

**Typical value:**

- **Rule of thumb:** about 30 by 120 cm for a bottle. The line should run unbroken from shoulder to base.

**Prompt phrase:**

```text
Put a strip light on each side of the bottle, slightly behind it. Each should draw one
unbroken white line along the edge.
```

**Neighboring words:** *edge highlight* (light along a contour), *grid* (a honeycomb that narrows the light), *softbox* (the wider version)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Dark field lighting

![A crystal glass against black. Bad: Front light: the glass almost disappears. Good: Dark field: light from behind draws bright edges.](images/studio-lighting/dark-field-lighting.png)

**Look at:** the edges of the glass. They glow white against the black.

**What it is:** Lighting glass from behind and the sides on a black background, so its edges turn bright.

**When to use it:** Use it for crystal, whisky, and perfume in a moody scene.

**Typical value:**

- **Rule of thumb:** keep the background directly behind the glass black, and put the lights just outside the frame.

**Prompt phrase:**

```text
Shoot the wine glass in dark field: black background, two softboxes behind it to the left
and right, and no front light.
```

**Neighboring words:** *rim light* (light from behind), *bright field* (the opposite setup), *low key* (a mostly dark picture)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Bright field lighting

![Two glasses for a shop catalog. Bad: White room: pale edges melt into the backdrop. Good: Black cards at the sides: dark, clear outlines.](images/studio-lighting/bright-field-lighting.png)

**Look at:** the edges of the glass. They turn dark and clear against the white.

**What it is:** Lighting glass with a white background while black cards at the sides give it dark edges.

**When to use it:** Use it for catalog photos of glasses, bottles, and lenses on white.

**Typical value:**

- **Rule of thumb:** put the black cards just outside the frame. Closer cards draw thicker lines.

**Prompt phrase:**

```text
Shoot the glass in bright field: a glowing white backdrop, and black cards left and right,
so the outline reads as a thin dark line.
```

**Neighboring words:** *dark field* (the opposite setup), *black card* (also called a flag), *high key* (a mostly bright picture)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Light linking

![A black headphone on a dark set. Bad: A brighter key also burns the backdrop. Good: Light linked to the product: the set stays dark.](images/studio-lighting/light-linking.png)

**Look at:** the wall. Both headphones get the same light, but only the left wall gets it too.

**What it is:** Choosing which objects a light may touch.

**When to use it:** Use it to lift a product without lighting the set, or to add a rim to one person only.

**Typical value:**

- **Sourced:** Blender lists it as a way to give one object a light that breaks the laws of physics ([Blender Manual, Light Linking](https://docs.blender.org/manual/en/latest/render/lights/light_linking.html)).
- **Rule of thumb:** use it for one or two lights at most. If shadows stop making sense, move the light instead.

**Prompt phrase:**

```text
Link the key light to the headphones only, so the red wall stays two stops darker.
```

**Neighboring words:** *shadow linking* (choosing what casts a shadow), *flag* (the real-life way to block light), *light group* (lights you can mix after the render)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Light falloff

![Three cups in a row. The lamp moves, the exposure is fixed on the first. Bad: Lamp close: the third cup sinks into the dark. Good: Lamp three times farther: all three are even.](images/studio-lighting/light-falloff.png)

**Look at:** the third cup. The first cup is equally bright in both pictures.

**What it is:** How quickly light gets weaker with distance.

**When to use it:** Use a close light for drama and a far light to light a group evenly.

**Typical value:**

- **Sourced:** this drop follows the inverse-square law, which photographers and stage lighters use ([Wikipedia, Inverse-square law](https://en.wikipedia.org/wiki/Inverse-square_law)).
- **Rule of thumb:** twice the distance leaves one quarter of the light. Move the lamp back to even out a row.

**Prompt phrase:**

```text
Move the lamp to three times the distance and raise its power nine times, so all three cups
get almost the same light.
```

**Neighboring words:** *inverse-square law* (the rule), *stop* (doubling or halving the light), *exposure* (how bright the picture is)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Gobo

![A plain wall behind a clay pot. Bad: Even light: a flat wall with no story. Good: Gobo: leaf shadows suggest a window and a garden.](images/studio-lighting/gobo.png)

**Look at:** the wall. The leaves are never in the frame, but you know that they are there.

**What it is:** A cut-out shape in front of a light that throws a pattern of shadow.

**When to use it:** Use it for window bars, leaves, blinds, and logos on plain walls.

**Typical value:**

- **Sourced:** designers use stock patterns such as stars or leaves, and custom ones such as logos ([Wikipedia, Gobo](https://en.wikipedia.org/wiki/Gobo_(lighting))).
- **Rule of thumb:** closer to the wall gives sharper edges. Cover about a third to half of the wall.

**Prompt phrase:**

```text
Put a palm-leaf gobo in front of a hard, warm light from the upper left. Leaf shadows should
cross the wall but not hide the pot.
```

**Neighboring words:** *cucoloris* (a cut-out with random holes), *light cookie* (the same idea in games), *dappled light* (light through trees)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Gradient light

![A matte black phone back with a glossy camera bar. Bad: Even panel: reflections are flat white blocks. Good: Panel that fades: reflections roll off softly.](images/studio-lighting/gradient-light.png)

**Look at:** the reflections on the phone. On the right they fade from white to black.

**What it is:** A light panel that fades from bright to dark, so reflections on glossy things fade too.

**When to use it:** Use it on phones, watches, cars, and anything flat and shiny.

**Typical value:**

- **Rule of thumb:** fade from full white to black over the full width of the panel.

**Prompt phrase:**

```text
Use a light panel with a smooth fade from white to black. Each glossy face should show one
soft gradient, with no hard-edged white block.
```

**Neighboring words:** *roll-off* (how a highlight fades), *scrim* (a sheet that spreads light), *light painting* (moving a light during the shot)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Kicker

![A black coffee grinder on a black set. Bad: Key light only: the dark side melts into the set. Good: Kicker from behind: a thin edge cuts it out.](images/studio-lighting/kicker.png)

**Look at:** the right edge. One thin line separates the grinder from the black.

**What it is:** A light from behind and the side that grazes the edge of a subject.

**When to use it:** Use it when a dark object sinks into a dark background.

**Typical value:**

- **Sourced:** back lighting gives the subject a rim of light that separates it from the background ([Wikipedia, Three-point lighting](https://en.wikipedia.org/wiki/Three-point_lighting)).
- **Rule of thumb:** place it about 120 to 150 degrees around from the camera. Keep the line thin.

**Prompt phrase:**

```text
Add a kicker behind the grinder on the right, and make a thin bright line on that edge only.
Don't let it spill onto the front.
```

**Neighboring words:** *rim light* (light all around the edge), *hair light* (the same idea for people), *separation* (subject apart from background)

<sub>[Example source](examples/studio_lighting.py)</sub>

## HDRI rotation

![A scooter helmet lit by the same sky picture. Bad: Sun behind it: the front is dull and dark. Good: Sky turned: the sun comes from the front left.](images/studio-lighting/hdri-rotation.png)

**Look at:** the front of the helmet. It is the same sky in both pictures, only turned.

**What it is:** Turning a surrounding photo of a place until its sun or window lights the object well.

**When to use it:** Do it right after you load any environment picture.

**Typical value:**

- **Rule of thumb:** turn it in steps of 30 degrees. Start with the brightest spot about 45 degrees to one side of the camera.

**Prompt phrase:**

```text
Rotate the HDRI so the sun sits 45 degrees to the left of the camera. I want one bright
side, one shaded side, and a clear horizon line in the visor.
```

**Neighboring words:** *HDRI* (a photo that stores real brightness), *environment light* (light from all around), *key direction* (where the main light comes from)

<sub>[Example source](examples/studio_lighting.py)</sub>

## Practical light

![A reading corner at night. Bad: The lamp is only a prop: light comes from nowhere. Good: The lamp is the source: a warm pool, then dark.](images/studio-lighting/practical-light.png)

**Look at:** the floor lamp. On the right it explains all the light in the room.

**What it is:** A light source you can see in the picture, such as a lamp, a candle, or a screen.

**When to use it:** Use it in rooms, night scenes, and any place that should feel lived in.

**Typical value:**

- **Rule of thumb:** let the visible lamp look only a little brighter than its surroundings, and help it with a hidden light.

**Prompt phrase:**

```text
Make the floor lamp the real source: a warm pool on the chair and wall, quick falloff, and a
weak blue fill from the window.
```

**Neighboring words:** *motivated light* (light that seems to come from a visible source), *color temperature* (how warm or cool light is), *pool of light* (one lit area in the dark)

<sub>[Example source](examples/studio_lighting.py)</sub>
