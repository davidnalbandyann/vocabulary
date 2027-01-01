<!-- status: done -->
# Materials and look development

## Index of refraction

![A real diamond next to a fake one. Bad: IOR 1.1: almost air, no sparkle. Good: IOR 2.42: diamond bends light into flashes.](images/materials-and-look-development/index-of-refraction.png)

**Look at:** inside the stone. At 1.1 you look straight through it. At 2.42 the facets throw light back at you.

**What it is:** A number that says how strongly a clear material bends light.

**When to use it:** Set it for glass, water, gems, ice, and lenses. Use a real value, not a guess.

**Typical value:**

- **Sourced:** diamond is 2.417, window glass is 1.52, and water is 1.33 ([Wikipedia, List of refractive indices](https://en.wikipedia.org/wiki/List_of_refractive_indices)).
- **Rule of thumb:** when you don't know the value, 1.5 is a safe start for plastic, glass, and varnish.

**Prompt phrase:**

```text
Set the diamond's IOR to 2.42 with zero roughness, and allow at least 12 light bounces so
the facets can sparkle.
```

**Neighboring words:** *refraction* (the bending of light), *Fresnel* (more reflection at shallow angles), *caustics* (bright patterns that clear objects throw)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Subsurface radius

![A candle and a hand-sized wax pear. Bad: Radius near zero: wax looks like painted plaster. Good: Radius 8 mm, red longest: light glows inside.](images/materials-and-look-development/subsurface-radius.png)

**Look at:** the top of the candle and the edge of the pear. On the right, light spreads inside the wax.

**What it is:** How far light travels inside a material before it comes out again, set separately for red, green, and blue.

**When to use it:** Use it for skin, wax, milk, marble, leaves, and food.

**Typical value:**

- **Sourced:** Blender's manual names skin, milk, and wax as typical materials ([Blender Manual, Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)).
- **Rule of thumb:** on skin, red travels about three times as far as green. Use real object sizes, or the glow will be wrong.

**Prompt phrase:**

```text
Give the wax subsurface scattering with a radius of 8 mm in red, 3 mm in green, and 1.5 mm
in blue, and put a light behind it.
```

**Neighboring words:** *subsurface scattering* (the whole effect), *translucency* (light shows through thin parts), *random walk* (an accurate method)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Glass absorption

![A hand-blown green bottle. Bad: Color painted on the surface: even and thin. Good: Color by depth: thick base dark, thin wall pale.](images/materials-and-look-development/glass-absorption-depth.png)

**Look at:** the bottom of the bottle. Real glass is darkest where it is thickest.

**What it is:** Coloring glass by how far light travels through it, not by paint on its surface.

**When to use it:** Use it for bottles, drinks, gems, and deep water.

**Typical value:**

- **Sourced:** the absorption shader is meant for water and colored glass ([Blender Manual, Volume Absorption](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/volume_absorption.html)).
- **Rule of thumb:** keep the surface color pure white, and set the color and density inside the volume only.

**Prompt phrase:**

```text
Make the glass surface clear, and color it with volume absorption so the 15 mm base is deep
green and the thin neck is pale.
```

**Neighboring words:** *density* (how fast the color builds up), *Beer's law* (the rule behind it), *tint* (a flat color on the surface)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Dispersion

![A prism on a white table in a beam of sun. Bad: No dispersion: a plain white streak. Good: Dispersion: the beam splits into a rainbow.](images/materials-and-look-development/dispersion.png)

**Look at:** the light after the prism. One white beam becomes a rainbow.

**What it is:** Splitting white light into colors because each color bends by a different amount.

**When to use it:** Use it on gems, prisms, crystal, and thick lens edges. Keep it weak on ordinary glass.

**Typical value:**

- **Sourced:** it is measured with the Abbe number, and a lower number spreads the colors more ([OpenPBR specification](https://academysoftwarefoundation.github.io/OpenPBR/)).
- **Rule of thumb:** about 60 for common glass and 30 for heavy crystal.

**Prompt phrase:**

```text
Add dispersion to the crystal with an Abbe number of 30, so thin rainbow edges show in the
facets but not in the whole stone.
```

**Neighboring words:** *Abbe number* (how little the colors spread), *chromatic aberration* (the same effect as a lens fault), *spectral rendering* (simulating real wavelengths)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Car paint flakes

![The hood of a metallic blue car. Bad: One flat coat: it looks like toy plastic. Good: Flakes under clear coat: depth and sparkle.](images/materials-and-look-development/car-paint-flakes.png)

**Look at:** the shine on the hood. On the right there is a sharp reflection on top and grainy sparkle below it.

**What it is:** Tiny metal chips in the paint, each tilted a little differently, under a clear layer.

**When to use it:** Use it for cars, guitars, nail polish, bikes, and helmets.

**Typical value:**

- **Sourced:** flakes can be made by combining a coat layer with a second shine layer below it ([Autodesk Standard Surface](https://raw.githubusercontent.com/Autodesk/standard-surface/master/index.html)).
- **Rule of thumb:** flakes should be just visible up close and melt into a soft glow from 2 m away.

**Prompt phrase:**

```text
Build the car paint in three layers: a deep blue base, fine metal flakes with random tilt,
and a clear coat with 0.03 roughness.
```

**Neighboring words:** *clear coat* (the shiny top layer), *flip-flop* (color that changes with the angle), *orange peel* (tiny waves in the lacquer)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Thread weave

![A linen armchair cushion, close up. Bad: A flat photo of cloth: no threads, no fuzz. Good: Woven threads with height and a soft fuzzy rim.](images/materials-and-look-development/thread-weave.png)

**Look at:** the cushion's surface and outline. You can see single threads cross over and under.

**What it is:** Showing cloth as crossing threads with height, instead of one flat color.

**When to use it:** Use it on any fabric that fills more than about a third of the frame.

**Typical value:**

- **Sourced:** a fuzz layer describes light caught by tiny fibers on top of a material ([OpenPBR specification](https://academysoftwarefoundation.github.io/OpenPBR/)).
- **Rule of thumb:** linen has about 10 to 20 threads per centimeter. Vary their thickness slightly.

**Prompt phrase:**

```text
Build the linen from crossing threads with real height, 12 per centimeter, uneven thickness,
and a soft sheen at the edges.
```

**Neighboring words:** *warp and weft* (the two thread directions), *sheen* (soft glow at the edge), *flyaway fibers* (loose hairs)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Anisotropic brushing

![A brushed steel pan lid. Bad: Plain rough metal: a gray blob of light. Good: Anisotropic brushing: light fans out in two rays.](images/materials-and-look-development/brushed-metal.png)

**Look at:** the shine around the knob. On the right it stretches into two bright fans.

**What it is:** Shine that stretches in one direction, because the surface has fine parallel scratches.

**When to use it:** Use it on brushed steel, pan lids, watch dials, hair, satin, and vinyl records.

**Typical value:**

- **Rule of thumb:** an anisotropy of 0.7 to 0.9 for brushed metal. Turned parts need a circular direction.

**Prompt phrase:**

```text
Give the lid circular brushing around the knob, with an anisotropy of 0.9 and fine scratch
lines, so the light fans out from the center.
```

**Neighboring words:** *tangent* (the direction of the scratches), *isotropic* (the same in every direction), *radial brushing* (scratches in circles)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Noise octaves

![The same cratered moon, built from one noise. Bad: 1 octave: soft blobs, like a wet sponge. Good: 9 octaves: large, medium, and tiny detail.](images/materials-and-look-development/noise-octaves.png)

**Look at:** the moon's surface. Both use the same noise. The right one adds smaller and smaller copies.

**What it is:** Layers of the same random pattern, each finer and weaker than the one before.

**When to use it:** Use it for terrain, rust, clouds, and stone: anything that has detail at every size.

**Typical value:**

- **Sourced:** each extra layer adds finer detail. This sum is called fractal noise ([The Book of Shaders, Fractal Brownian Motion](https://thebookofshaders.com/13/)).
- **Rule of thumb:** 1 to 2 for soft stains, 5 to 8 for rock. Each layer is half the size and about half as strong.

**Prompt phrase:**

```text
Drive the moon's surface with fractal noise of 8 octaves, a lacunarity of 2, and a gain of
0.5.
```

**Neighboring words:** *lacunarity* (how much finer each layer is), *gain* (how much weaker each layer is), *frequency* (how tightly the pattern repeats)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Domain warping

![A slab of polished marble. Bad: Straight noise bands: wood, or a bad print. Good: Domain warping: veins fold and swirl.](images/materials-and-look-development/domain-warping.png)

**Look at:** the veins. On the left they run like straight planks. On the right they bend and fold.

**What it is:** Bending a pattern by feeding it a position that was shifted by another noise.

**When to use it:** Use it for marble, wood knots, smoke, agate, and planets with storms.

**Typical value:**

- **Sourced:** Ken Perlin's procedural marble already used the idea in 1984. Two warps in a row give richer folds ([Inigo Quilez, Domain Warping](https://iquilezles.org/articles/warp/)).
- **Rule of thumb:** start with a warp strength of about one pattern width, and reduce it until the veins stop breaking.

**Prompt phrase:**

```text
Warp the marble veins twice with low-frequency noise, so they fold and swirl. Keep three
strong veins and many thin ones.
```

**Neighboring words:** *turbulence* (noise with sharp creases), *distortion* (a one-knob version), *vector noise* (noise that gives a direction)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Roughness breakup

![A black lacquered piano lid. Bad: One roughness value: perfect and fake. Good: Breakup: fingerprints, smears, and fine dust.](images/materials-and-look-development/roughness-breakup.png)

**Look at:** the reflections of the candles. On the right you see fingerprints, smears, and haze.

**What it is:** Small changes in gloss across one surface that come from touch, dust, and cleaning.

**When to use it:** Add it to any glossy surface near the camera: phones, pianos, glasses, cars.

**Typical value:**

- **Rule of thumb:** vary roughness by about 0.05 to 0.2. Change the gloss only, not the color.

**Prompt phrase:**

```text
Break up the gloss on the piano lid: base roughness 0.06, a few fingerprints near the edge,
and two wiped smears. Leave the color pure black.
```

**Neighboring words:** *smudge map* (a picture of fingerprints), *surface imperfections* (the whole family), *gloss* (the opposite of roughness)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Albedo range

![A white mug and a lump of coal by a window. Bad: Albedo 1.0 and 0.0: the coal becomes a black hole. Good: Albedo 0.8 and 0.04: both keep their form.](images/materials-and-look-development/albedo-range.png)

**Look at:** the coal. Pure black has no shape left. The white mug is also brighter than any real cup.

**What it is:** Keeping base colors within the brightness that real materials have.

**When to use it:** Check it before you light a scene. Wrong base colors make every light look wrong.

**Typical value:**

- **Sourced:** measured values are 0.85 for snow and 0.02 for charcoal ([Physically Based](https://physicallybased.info/)).
- **Rule of thumb:** keep non-metals between about 0.03 and 0.85. White paint sits near 0.8.

**Prompt phrase:**

```text
Keep every albedo between 0.03 and 0.85. Set the mug to 0.8 and the coal to 0.04, and let
the light do the rest.
```

**Neighboring words:** *albedo* (the share of light a surface returns), *base color* (the same idea in most programs), *energy conservation* (no surface returns more light than it gets)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Material layering

![An old army toolbox. Bad: One green paint over everything. Good: Layers: steel, primer, paint, rust, dust.](images/materials-and-look-development/material-layering.png)

**Look at:** the corners and the lid. The paint is gone at the edges, and dust lies only on top.

**What it is:** Building a material in the order that it happened in real life: metal, primer, paint, damage, dirt.

**When to use it:** Use it on any used object. First write down its history.

**Typical value:**

- **Rule of thumb:** three to five layers are enough. Every layer needs its own mask and its own gloss.

**Prompt phrase:**

```text
Layer the toolbox: bare steel, rust-red primer, green paint chipped at the corners, rust in
the chips, and dust on upward faces only.
```

**Neighboring words:** *mask* (a map that shows where a layer appears), *edge wear* (paint lost at the corners), *smart material* (a ready stack of layers)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Displacement vs. bump

![A cobbled stone ball. Bad: Bump only: the outline stays a perfect circle. Good: Displacement: stones break the outline and shade.](images/materials-and-look-development/normal-vs-displacement.png)

**Look at:** the outline of the ball. Only the right one has real stones sticking out.

**What it is:** Moving the real surface, where a bump map only tilts the light on it.

**When to use it:** Use displacement for large relief that you see from the side, and bump for pores and scratches.

**Typical value:**

- **Sourced:** bump is the least accurate method, and it uses the least memory ([Blender Manual, Displacement](https://docs.blender.org/manual/en/latest/render/materials/components/displacement.html)).
- **Rule of thumb:** if the detail is taller than about 1% of the object, or touches the outline, displace it.

**Prompt phrase:**

```text
Use true displacement for the cobblestones, 5 cm high, and a bump map for the small grain on
each stone.
```

**Neighboring words:** *height map* (the picture that drives both), *silhouette* (the outline), *adaptive subdivision* (adds faces only where the camera needs them)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Surface imperfections

![A brass diving helmet in a harbor museum. Bad: Factory perfect: a shiny toy, just computed. Good: Dents, scratches, haze, and tarnish: a real one.](images/materials-and-look-development/surface-imperfections.png)

**Look at:** the dome and the collar. On the right, dents bend the reflections, and dark spots and scratches break the shine.

**What it is:** The small faults that every real object has: dents, scratches, dust, stains, and uneven gloss.

**When to use it:** Use them on every close-up, even on new things. A new object has fewer and smaller ones, not zero.

**Typical value:**

- **Sourced:** real machined surfaces differ from perfectly flat in three ways: direction of the marks, roughness, and waviness ([Wikipedia, Surface finish](https://en.wikipedia.org/wiki/Surface_finish)).
- **Rule of thumb:** work at three sizes: a few dents, some scratches, and fine haze everywhere. If you notice a fault before the object, cut it by half.

**Prompt phrase:**

```text
Add surface imperfections to the brass helmet: three shallow dents, hairline scratches in
random directions, dark tarnish around the bolts, and uneven gloss between 0.05 and 0.4.
```

**Neighboring words:** *roughness breakup* (changes in gloss only), *tarnish* (a dark film on metal), *waviness* (slow bends in a surface that should be flat)

<sub>[Example source](examples/materials_and_look_development.py)</sub>

## Weathering

![A shipping container after ten years at sea. Bad: Random rust: brown spots without a cause. Good: Rust runs down, sun fades the top, mud climbs.](images/materials-and-look-development/weathering.png)

**Look at:** where the rust is. On the right it starts under the top rail and runs down. On the left it could be anywhere.

**What it is:** The marks that sun, rain, salt, and years leave on an object, placed where they would really appear.

**When to use it:** Use it on anything that lives outdoors: ships, signs, trucks, walls, and robots.

**Typical value:**

- **Sourced:** model builders use the same word for paint work that makes a model look worn and shows bare metal under the paint ([Wikipedia, Gundam model](https://en.wikipedia.org/wiki/Gundam_model)).
- **Rule of thumb:** give every mark a cause. Water runs down, sun fades the top, mud climbs from the ground, and hands polish the handles.

**Prompt phrase:**

```text
Weather the red container like ten years at sea: rust streaks running down from the top
rail, paint faded by about 50% on the upper third, and dried mud on the lowest 20 cm.
```

**Neighboring words:** *streaking* (stains pulled down by rain), *sun fading* (color lost to light), *patina* (a surface that aged beautifully)

<sub>[Example source](examples/materials_and_look_development.py)</sub>
