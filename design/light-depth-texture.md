<!-- status: done -->
# Light, depth, and texture

## Elevation

![A file list with an open menu. Bad: the menu blends into the rows behind it. Good: layered shadows lift the menu above the list.](images/light-depth-texture/elevation.png)

**Look at:** the edge of the menu. On the left its items read as part of the file rows; on the right it sits on its own layer.

**What it is:** How high a surface appears to float above the page, usually shown with shadow.

**When to use it:** Use it for things that overlap other content: menus, popovers, dialogs, and dragged items. Leave content that sits on the page flat.

**Typical value:**

- **Sourced:** Material uses six levels, 0 to 5. Resting elements stay at 0 to 3, and 4 and 5 are kept for states such as hover and dragging ([Material Web, Elevation](https://github.com/material-components/material-web/blob/main/docs/components/elevation.md)).
- **Sourced:** Material's web shadows stack three layers, at 20%, 14%, and 12% opacity ([Material Components Web](https://github.com/material-components/material-components-web/blob/master/packages/mdc-elevation/_elevation-theme.scss)).
- **Rule of thumb:** as a surface rises, make its shadow larger, softer, and farther down.

**Prompt phrase:**

```text
Raise the dropdown above the list with a layered shadow: a 1px hairline ring, a tight 2px contact shadow, and a soft 20px drop at 16% opacity. Keep the list itself flat.
```

**Neighboring words:** *contact shadow* (the tight dark line where things touch), *ambient occlusion* (soft darkening in tight gaps), *scrim* (a dark layer behind a dialog)

<sub>[Example source](examples/light-depth-texture/elevation.html)</sub>

## Raking light

![The same embossed cloth book cover. Bad: lit from the front, it looks like a flat print. Good: lit from a low side angle, the weave and pressed lettering stand out.](images/light-depth-texture/raking-light.png)

**Look at:** the cloth around the lettering. The weave is there on both sides, but only the low light shows it.

**What it is:** Light that skims across a surface from a very low angle, so every bump catches light and casts a shadow.

**When to use it:** Use it to sell a material: paper, linen, leather, stone, embossing, or food crust. Avoid it on skin, where it exaggerates every pore.

**Typical value:**

- **Sourced:** conservators examine paintings this way at about 5° to 20° ([Museu Nacional d'Art de Catalunya](https://www.museunacional.cat/en/glossary_a/raking%20light%20%28examination%20with%29)). This example uses 14°.
- **Sourced:** in SVG, set the angle with `elevation` on `feDistantLight` ([MDN](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/elevation)).

**Prompt phrase:**

```text
Light the debossed linen cover with a single hard raking light from the upper left, about 14 degrees above the surface, so the weave and the pressed lettering cast fine shadows. No frontal fill.
```

**Neighboring words:** *deboss* (pressed in) and *emboss* (raised), *specular* (a mirror-like highlight), *terminator* (the line where light turns to shadow)

<sub>[Example source](examples/light-depth-texture/raking-light.html)</sub>

## Caustics

![A hotel pool seen from above. Bad: evenly tinted water. Good: ripples focus sunlight into a bright net on the pool floor.](images/light-depth-texture/caustics.png)

**Look at:** the pool floor. The ripples and tiles are the same on both sides. Only the right side works out where the bent light lands.

**What it is:** Bright patterns that appear where a curved clear or shiny surface focuses light onto something else.

**When to use it:** Use it for anything with water, glass, crystal, or polished metal. It tells the eye that the material really bends light. Keep it away from small text, because it is high contrast.

**Typical value:**

- **Sourced:** caustics come from light that is reflected or refracted by a curved surface and then gathers on another one ([Chaos](https://www.chaos.com/blog/what-are-caustics-and-how-to-render-them-the-right-way)).
- **Rule of thumb:** make the lines thin and very bright, and the areas between them darker than the unlit floor. The light in the lines was taken from those areas.

**Prompt phrase:**

```text
Sunlight through shallow rippled water, casting sharp refractive caustics on the tiled pool floor: a thin, bright, irregular net with darker cells between the lines. Hard sun, no haze.
```

**Neighboring words:** *refraction* (light bending as it enters a material), *dispersion* (white light splitting into colors), *subsurface scattering* (light glowing inside wax, skin, or milk)

<sub>[Example source](examples/light-depth-texture/caustics.html)</sub>

<!-- pairs:start -->
## Layered shadow

![A concert ticket floating on a pale background. Bad: One dark blurry shadow: looks dirty. Good: Four soft layers: like real light.](images/light-depth-texture/layered-shadow.png)

**Look at:** the edge of the shadow. On the right it's dark at the card and fades far out.

**What it is:** A shadow made of several soft layers of growing size instead of one.

**When to use it:** Use it for cards, dialogs, and pictures of products on light backgrounds.

**Typical value:**

- **Rule of thumb:** 3 to 5 layers. Double the distance and blur each time, and keep each layer at 5 to 10% opacity.

**Prompt phrase:**

```text
Use a layered shadow: 1/2, 4/8, 12/24, and 32/64 px (offset/blur), each at 7% opacity, tinted dark blue.
```

**Neighboring words:** *ambient shadow* (soft, from all around), *key shadow* (from one lamp), *elevation* (how high something seems to float)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Tinted shadow

![A yellow sign-up card. Bad: Black shadow: gray smudge on yellow. Good: Shadow in dark orange: clean and glowing.](images/light-depth-texture/tinted-shadow.png)

**Look at:** the color of the shadow.

**What it is:** A shadow colored with a dark version of the background instead of black.

**When to use it:** Use it on every colored background.

**Typical value:**

- **Rule of thumb:** take the background's hue, drop lightness to 25 to 35%, and use 25 to 40% opacity.

**Prompt phrase:**

```text
Color the shadow with a dark shade of the background, #a35200 at 40%, and never use black on color.
```

**Neighboring words:** *multiply* (the blend mode that does this), *color bleed* (light picking up color from a surface), *tinted neutrals* (the same idea for grays)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Consistent light source

![Four round control knobs on a panel. Bad: Light from four directions: fake. Good: Light always from the top left.](images/light-depth-texture/consistent-light-source.png)

**Look at:** the bright side and the shadow of every knob.

**What it is:** Letting all shadows and highlights on a page come from one lamp.

**When to use it:** Use it for icons, illustrations, and any interface with depth.

**Typical value:**

- **Rule of thumb:** light from the top or top left, at 30 to 45°. All shadows fall to the opposite side.

**Prompt phrase:**

```text
Light everything from the top left at 45°: highlights at the top left edge, shadows to the bottom right, no exceptions.
```

**Neighboring words:** *key light* (the main lamp), *drop shadow* (shadow on the surface behind), *highlight* (the bright spot)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Contact shadow

![A vase standing on a table in a shop picture. Bad: No contact: the vase floats. Good: Thin dark line where it touches.](images/light-depth-texture/contact-shadow.png)

**Look at:** the line where the vase meets the table.

**What it is:** The small, dark, sharp shadow exactly where an object touches a surface.

**When to use it:** Use it for every cut-out product photo and 3D object that should stand on something.

**Typical value:**

- **Rule of thumb:** 2 to 6 px high, 50 to 70% dark, plus a wide soft shadow around it.

**Prompt phrase:**

```text
Ground the vase with two shadows: a 4 px dark contact shadow under the foot and a wide soft one falling to the right.
```

**Neighboring words:** *ambient occlusion* (darkening in corners), *cast shadow* (the long shadow away from the light), *grounding* (making a thing stand)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Specular highlight

![Three cherries. Bad: No bright spot: dull and dry. Good: Small sharp highlight: wet and shiny.](images/light-depth-texture/specular-highlight.png)

**Look at:** the white spots on the cherries.

**What it is:** The small bright reflection of a lamp or window on a shiny surface.

**When to use it:** Use it for glass, metal, wet things, eyes, and glossy icons.

**Typical value:**

- **Rule of thumb:** the smoother the surface, the smaller and sharper the spot. It is white or the color of the lamp.

**Prompt phrase:**

```text
Add one small sharp window-shaped highlight at the upper left of each cherry, plus a soft reflected light at the lower right.
```

**Neighboring words:** *gloss* (how sharp reflections are), *diffuse* (soft light with no reflection), *catchlight* (the highlight in an eye)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Bevel highlight

![Dark buttons on a dark music player. Bad: Flat fill: a sticker. Good: 1 px light top edge: a real key.](images/light-depth-texture/bevel-highlight.png)

**Look at:** the thin bright line along the top of each button.

**What it is:** A thin light line on the upper edge of an element, as if light caught it.

**When to use it:** Use it on dark interfaces, where shadows can hardly be seen.

**Typical value:**

- **Rule of thumb:** 1 px, white at 10 to 20%, only on the edges that face the light.

**Prompt phrase:**

```text
Give raised dark buttons an inset 1 px top highlight of white at 16%, and a 1 px black line below.
```

**Neighboring words:** *inner shadow* (shadow inside the edge), *bevel* (a slanted edge), *elevation* (raised surfaces)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Inner shadow

![A login form on a tablet. Bad: Field and button look the same. Good: Fields are pressed in, the button stands out.](images/light-depth-texture/inner-shadow.png)

**Look at:** the top edge inside the fields.

**What it is:** A shadow drawn inside an element, so it looks cut into the surface.

**When to use it:** Use it for input fields, slots, tracks, and pressed buttons.

**Typical value:**

- **Rule of thumb:** offset 1 to 3 px down, blur 2 to 5 px, 10 to 18% dark.

**Prompt phrase:**

```text
Make inputs look recessed with an inner shadow, 0 2px 4px at 15% black. Buttons get an outer shadow instead.
```

**Neighboring words:** *recessed* (pushed in), *raised* (standing out), *affordance* (a look that tells what you can do)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Haze layers

![A mountain wallpaper made of paper layers. Bad: All hills equally dark: a flat wall. Good: Farther hills are paler: kilometers deep.](images/light-depth-texture/haze-layers.png)

**Look at:** how far away the last hill seems.

**What it is:** Making layers paler and bluer the farther back they are, to show depth in flat graphics.

**When to use it:** Use it for backgrounds, covers, and maps.

**Typical value:**

- **Rule of thumb:** move each layer 12 to 20% closer to the color of the sky. Use 4 to 6 layers.

**Prompt phrase:**

```text
Draw 5 hill layers. The nearest is #12263f, and each one behind is mixed 18% more with the sky color.
```

**Neighboring words:** *aerial perspective* (the same effect in nature), *parallax* (layers moving at different speeds), *overlap* (another sign of depth)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Frosted glass

![A weather card lying on a photo. Bad: Clear glass: text over busy photo. Good: Blur 20 px and tint: text is calm.](images/light-depth-texture/frosted-glass.png)

**Look at:** what you see behind the text.

**What it is:** A see-through panel that blurs what's behind it.

**When to use it:** Use it for bars, menus, and cards over photos or scrolling content.

**Typical value:**

- **Sourced:** CSS does it with backdrop-filter: blur() ([MDN, backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)).
- **Rule of thumb:** blur 16 to 30 px, white tint of 50 to 75%, and a 1 px light border. Check contrast over the brightest and darkest photos.

**Prompt phrase:**

```text
Use a frosted panel: backdrop blur 20 px, white at 55%, and a 1 px border of white at 60%, with dark text.
```

**Neighboring words:** *acrylic* (Microsoft's name), *vibrancy* (Apple's name), *scrim* (a dark layer without blur)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Paper grain

![An invitation card. Bad: Perfectly smooth: a file. Good: Fine grain and fibers: a printed page.](images/light-depth-texture/paper-grain.png)

**Look at:** the surface of the paper.

**What it is:** A fine irregular texture that makes a flat color look like paper.

**When to use it:** Use it for invitations, book covers, food, and craft brands. Keep it off small text.

**Typical value:**

- **Rule of thumb:** noise at 4 to 8% opacity, with grains of 1 to 2 px. If you notice it first, it's too strong.

**Prompt phrase:**

```text
Add paper grain over the background: monochrome noise at 6%, plus a few faint fibers, blended with multiply.
```

**Neighboring words:** *film grain* (the version for photos), *noise* (random dots), *letterpress* (print pressed into paper)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Letterpress

![A business card for a clockmaker. Bad: Ink lies on top of the card. Good: Letters pressed into thick paper.](images/light-depth-texture/letterpress.png)

**Look at:** the edges of the letters: dark at the top, light at the bottom.

**What it is:** The look of letters pressed into thick paper, with a shadow at one edge and light at the other.

**When to use it:** Use it for stationery, luxury, and craft. In apps it reads as old-fashioned.

**Typical value:**

- **Rule of thumb:** a dark inner line at the top of 1 px and a light line below of 1 px. The paper must have texture.

**Prompt phrase:**

```text
Render the name as letterpress: pressed 1 mm deep into thick cotton paper, light from the top left, no gloss.
```

**Neighboring words:** *deboss* (pressed in), *emboss* (pushed out), *blind deboss* (pressed without ink)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Halftone

![A concert poster with a portrait-like picture of a figure. Bad: Smooth shades: an ordinary photo. Good: Dots of different sizes make the tones.](images/light-depth-texture/halftone.png)

**Look at:** the dots. Large ones make dark areas, small ones light areas.

**What it is:** Showing shades with dots of different sizes in a single ink.

**When to use it:** Use it for posters, comics, and a printed feel.

**Typical value:**

- **Rule of thumb:** dots of 4 to 8 px on screens, in a grid turned by 45°.

**Prompt phrase:**

```text
Turn the photo into a halftone: black dots on yellow paper, grid 6 px, angle 45°, with contrast raised by 30%.
```

**Neighboring words:** *screen angle* (how the dot grid is turned), *moiré* (unwanted patterns), *stipple* (hand-placed dots)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Overprint

![A two-color poster of fish. Bad: Colors just cover each other. Good: Inks mix where they overlap.](images/light-depth-texture/overprint.png)

**Look at:** the places where the shapes cross. A third color appears for free.

**What it is:** Printing one see-through ink on top of another, so they mix where they overlap.

**When to use it:** Use it for posters, covers, and playful logos with 2 or 3 colors.

**Typical value:**

- **Sourced:** on screens, the blend mode multiply gives the same look ([MDN, mix-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mix-blend-mode)).
- **Rule of thumb:** choose two inks whose mix is dark enough for text, such as pink and teal.

**Prompt phrase:**

```text
Draw the fish in pink and teal, both set to multiply, so their overlap becomes a dark blue third color.
```

**Neighboring words:** *multiply* (the blend mode), *spot color* (a premixed ink), *misregistration* (inks slightly out of place)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Ordered dithering

![A moonlit sea in an old handheld game style. Bad: Four colors, hard bands. Good: Four colors, dots fake the rest.](images/light-depth-texture/ordered-dithering.png)

**Look at:** the sky and the glow around the moon.

**What it is:** Mixing dots of a few colors in a pattern, so the eye sees colors that aren't there.

**When to use it:** Use it for a retro look, tiny files, and screens with few colors.

**Typical value:**

- **Rule of thumb:** use a 4 × 4 or 8 × 8 pattern, with pixels large enough to see.

**Prompt phrase:**

```text
Reduce the picture to 4 greens with 4 × 4 Bayer dithering at 3× pixel size.
```

**Neighboring words:** *Bayer matrix* (the usual regular pattern), *error diffusion* (an irregular method), *posterization* (no dots at all)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Iridescence

![A membership card with a shiny surface. Bad: Rainbow stripes: a flag. Good: Hue shifts with the curve: a shell.](images/light-depth-texture/iridescence.png)

**Look at:** how the colors bend and fade into each other.

**What it is:** Colors that change with the viewing angle, as on soap bubbles, shells, and oil.

**When to use it:** Use it as a small accent on cards, badges, and backgrounds.

**Typical value:**

- **Rule of thumb:** keep it pale: lightness 80 to 92%, and 3 or 4 hues in soft patches.

**Prompt phrase:**

```text
Give the card an iridescent film: soft patches of pale pink, mint, and lilac that follow a curved light, with a thin white shine.
```

**Neighboring words:** *holographic* (strong rainbow foil), *pearlescent* (a soft shimmer), *thin-film interference* (the physics behind it)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Translucency

![A leaf held against the sun. Bad: Solid leaf: like painted metal. Good: Light passes through: alive.](images/light-depth-texture/translucency.png)

**Look at:** the brightness inside the leaf and its veins.

**What it is:** Letting some light pass through a material, so it glows from inside.

**When to use it:** Use it for leaves, wax, skin, paper lamps, and ice.

**Typical value:**

- **Rule of thumb:** thin parts are brighter and more saturated, thick parts darker.

**Prompt phrase:**

```text
Light the leaf from behind. Thin areas glow yellow-green, and the veins and stem stay darker.
```

**Neighboring words:** *subsurface scattering* (light spreading inside), *transparency* (seeing clearly through), *backlight* (the lamp position)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Glow

![A neon sign of a bar. Bad: One blurry halo: a smudge. Good: White core, tight glow, wide glow.](images/light-depth-texture/glow.png)

**Look at:** the tube itself. In real neon the middle is almost white.

**What it is:** Light that spreads around a bright object in several rings.

**When to use it:** Use it for neon, screens, magic, and power lights on dark backgrounds.

**Typical value:**

- **Rule of thumb:** 3 layers: a near-white core, a tight bright glow of 4 to 8 px, and a wide faint one of 30 to 60 px.

**Prompt phrase:**

```text
Draw neon text with a near-white pink core, a 6 px bright pink glow, and a 40 px faint glow that lights the brick wall behind.
```

**Neighboring words:** *bloom* (the camera version), *halation* (glow on film), *emissive* (a surface that gives light)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Texture contrast

![A shiny ball in front of a wall. Bad: Everything smooth plastic. Good: Rough wall, smooth ball.](images/light-depth-texture/texture-contrast.png)

**Look at:** how smooth the ball looks beside the wall.

**What it is:** Placing rough next to smooth, so both feel stronger.

**When to use it:** Use it in product photos, packaging, and room pictures.

**Typical value:**

- **Rule of thumb:** one smooth thing against one rough background. Never make everything textured.

**Prompt phrase:**

```text
Photograph the polished pearl in front of a rough brick wall, lit from the side, so its smoothness stands out.
```

**Neighboring words:** *materiality* (how much you feel the material), *raking light* (light that shows roughness), *finish* (matte, satin, or gloss)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Text behind the subject

![A mountain magazine cover. Bad: Text pasted on top of the photo. Good: Text stands behind the peaks.](images/light-depth-texture/text-behind-subject.png)

**Look at:** the bottoms of the letters.

**What it is:** Placing text between the background and the foreground of a picture, so it becomes part of the scene.

**When to use it:** Use it for covers, lock screens, and title frames.

**Typical value:**

- **Rule of thumb:** hide at most 15 to 25% of the letters. The word must stay readable.

**Prompt phrase:**

```text
Put the word ORRIN behind the mountain peaks and in front of the sky, with the peaks covering its lowest 20%.
```

**Neighboring words:** *overlap* (one thing in front of another), *mask* (what cuts the text), *foreground* (the nearest layer)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Isometric projection

![Three crates with a flag on a floor tile. Bad: Mixed angles: boxes from two worlds. Good: One 30° grid: all edges parallel.](images/light-depth-texture/isometric-projection.png)

**Look at:** the slanted edges. On the right they all run in the same three directions.

**What it is:** Drawing 3D things without perspective, with all edges in three fixed directions.

**When to use it:** Use it for diagrams, maps, icons, and games where far things shouldn't shrink.

**Typical value:**

- **Rule of thumb:** horizontal edges at 30° left and right, vertical edges straight up, equal scale on all three.

**Prompt phrase:**

```text
Draw all buildings in true isometric projection: 30° axes, no vanishing point, light from the left, three shades per color.
```

**Neighboring words:** *axonometric* (the family of such drawings), *2:1 pixel isometry* (the pixel art version), *vanishing point* (what this doesn't have)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>

## Fold shading

![A folded paper fan used as a logo. Bad: Folds without shade: a flat zigzag. Good: Dark valleys, bright ridges.](images/light-depth-texture/fold-shading.png)

**Look at:** the inner folds.

**What it is:** Darkening the places where surfaces meet and less light arrives.

**When to use it:** Use it for folded paper, stacked cards, 3D icons, and product drawings.

**Typical value:**

- **Rule of thumb:** 10 to 25% darker in the fold, fading out within 10 to 20% of the width.

**Prompt phrase:**

```text
Shade each fold: a gradient 22% darker in the valley to 8% lighter on the ridge, with light from the left.
```

**Neighboring words:** *contact shadow* (the darkest thin line), *ambient light* (light from everywhere), *gradient* (the smooth change)

<sub>[Example source](examples/light-depth-texture.pairs)</sub>
<!-- pairs:end -->
