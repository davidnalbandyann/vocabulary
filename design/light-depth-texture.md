<!-- status: samples -->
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
