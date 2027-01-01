<!-- status: done -->
# Lenses and portals

<!-- pairs:start -->
## Liquid glass

![Player controls over a slideshow of travel photos. Bad: Blur and gray: a flat sticker. Good: The rim bends the picture, like a real drop.](images/lenses-and-portals/liquid-glass.gif)

**Look at:** the edge of the glass. On the right, lines curve as they pass under it.

**What it is:** A see-through control that bends and brightens what's behind it, as thick polished glass does.

**When to use it:** Use it for a few floating controls over photos or film. It's too restless for text and for long lists.

**Typical value:**

- **Sourced:** backdrop-filter changes what lies behind an element, for example with a blur ([MDN, backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)). The bending needs a displacement filter or a shader on top.
- **Rule of thumb:** bend only the outer 15 to 25 px, blur by 2 to 6 px at most, and add a thin bright rim at the top left. Check the icons against light and dark pictures.

**Prompt phrase:**

```text
Make the player bar out of liquid glass: clear in the middle, the outer 20 px bend the
background by up to 30 px, a 1 px bright rim, and a soft shadow. Icons stay pure white with
a dark halo.
```

**Neighboring words:** *glassmorphism* (the flat, blurred version), *refraction* (the bending of light), *specular rim* (the bright edge)

**See it on a real site:** [Glaze](https://motionsites.ai/design/liquid-glass-agency), [Glasscube](https://motionsites.ai/design/design-world) (a glass cube bends the words)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Fluted glass

![A bar behind a glass wall, on a hotel page. Bad: A plain blur: the scene turns to soup. Good: Glass ribs cut it into sharp, shifting strips.](images/lenses-and-portals/fluted-glass.gif)

**Look at:** one bottle or lamp as the room moves past. On the right it jumps from rib to rib.

**What it is:** Glass with vertical ribs, where every rib shows its own small, squeezed slice of what's behind it.

**When to use it:** Use it to hide and hint at the same time: login pages, teasers, and backgrounds behind a headline.

**Typical value:**

- **Rule of thumb:** ribs of 16 to 40 px, each one showing 1.5 to 3 times its own width. Darken one side of each rib by 10 to 20%, and move the picture slowly.

**Prompt phrase:**

```text
Put the film behind fluted glass: 28 px vertical ribs, each showing twice its width of the
picture, with a soft dark edge on the right of every rib. The film drifts sideways at 15 px
per second.
```

**Neighboring words:** *reeded glass* (another name for it), *lenticular* (ribs that show different pictures from different angles), *frosted glass* (an even blur)

**See it on a real site:** [Ascend](https://motionsites.ai/design/ascend) (a ribbed glass arch)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Holographic foil

![A rare card from a game about deep sea animals. Bad: The same colors from every side: printed paper. Good: Rainbows run across it as the card tilts.](images/lenses-and-portals/holographic-foil.gif)

**Look at:** the color bands. They follow the angle of the card, and the animal stays readable.

**What it is:** A shiny layer whose rainbow colors shift with the viewing angle, as on a rare trading card.

**When to use it:** Use it for rewards, tickets, membership cards, and launches. One shiny thing for each screen.

**Typical value:**

- **Sourced:** blend modes such as color-dodge let a rainbow layer brighten only the light parts below it ([MDN, mix-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mix-blend-mode)).
- **Rule of thumb:** tilt by 10 to 18 degrees at most. Move the bands 2 to 3 times as far as the pointer, at 30 to 60% strength, and mask the foil so the main figure stays calm.

**Prompt phrase:**

```text
Give the card a holographic foil. Diagonal rainbow bands in color-dodge move against the
pointer, with fine sparkle dots and a soft glare spot. The card tilts up to 15 degrees, and
the animal itself has no foil.
```

**Neighboring words:** *iridescence* (color that depends on the angle), *glare* (the soft white light spot), *foil mask* (where the shine is allowed)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Portal scene

![A door in the desert, on the page of a fantasy book. Bad: A picture in a door frame: flat as a poster. Good: The door is a real opening into another world.](images/lenses-and-portals/portal-scene.gif)

**Look at:** the edges of the door as you move sideways. On the right more of the sea appears behind the frame.

**What it is:** An opening in a 3D scene through which you look into a completely different scene with its own depth.

**When to use it:** Use it for before and after, for entering a product world, and as a link that shows where it leads.

**Typical value:**

- **Sourced:** the three.js helper library Drei has a MeshPortalMaterial. Its blend value goes from 0, the outside scene, to 1, the scene behind the door ([Drei, MeshPortalMaterial](https://drei.docs.pmnd.rs/portals/mesh-portal-material)).
- **Rule of thumb:** move the camera 10 to 20 degrees sideways so the depth shows. To enter, fly in for 900 to 1400 ms and switch worlds when the frame leaves the screen.

**Prompt phrase:**

```text
Put a door into the desert that opens into an underwater world with its own light and depth.
Moving the pointer shifts the view through the door. A click flies through it in 1.2 s, and
the sea becomes the page.
```

**Neighboring words:** *stencil* (a mask that decides where something is drawn), *render target* (a picture drawn in the background), *parallax* (the depth you feel while moving)

**See it on a real site:** [Gateway](https://motionsites.ai/design/global-gateway) (a glowing doorway in a meadow), [Portale](https://motionsites.ai/design/relocation-card), [Meadowdoor](https://motionsites.ai/design/open-agent)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Gravitational lensing

![The first screen of a planetarium. Bad: A black circle in front of the stars. Good: It bends the light: the stars wrap around it.](images/lenses-and-portals/gravitational-lensing.gif)

**Look at:** the letters and stars near the edge. On the right they stretch into a ring.

**What it is:** Light bending around something very heavy, so the background curves around a black hole.

**When to use it:** Use it for space, mystery, and "everything leads here" moments. The effect works on text, too.

**Typical value:**

- **Sourced:** a massive object warps space, so the light behind it bends, distorts, and gets magnified ([NASA, Gravitational lenses](https://science.nasa.gov/mission/hubble/science/science-behind-the-discoveries/hubble-gravitational-lenses/)).
- **Rule of thumb:** push pixels by the squared ring radius divided by their distance. Make the ring 1.5 to 2 times as wide as the black disk, and move it slowly, 20 to 40 px per second.

**Prompt phrase:**

```text
Let a black hole drift across the headline. A shader bends everything behind it by r² / d
into a bright ring, twice as wide as the dark disk. It follows the pointer with a 600 ms
delay.
```

**Neighboring words:** *Einstein ring* (the full ring of bent light), *event horizon* (the dark edge), *accretion disk* (the glowing matter around it)

**See it on a real site:** [Synthora](https://motionsites.ai/design/synthora-hero), [Eclipsio](https://motionsites.ai/design/eclipsio) (glowing rings around a dark disk)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Kaleidoscope

![Glass and fruit, for a festival website. Bad: The picture turns: still just a picture. Good: Mirrored wedges turn it into a living pattern.](images/lenses-and-portals/kaleidoscope.gif)

**Look at:** the center. On the right every part has a mirrored twin.

**What it is:** A picture cut into wedges that mirror each other around one point.

**When to use it:** Use it for music, festivals, fashion, and loading moments. Any photo with strong colors works.

**Typical value:**

- **Rule of thumb:** 6 to 12 wedges. Turn the pattern slowly, one turn in 20 to 40 seconds, and move the picture inside it at a different speed. Don't let it flash.

**Prompt phrase:**

```text
Fold the film into a kaleidoscope with 10 mirrored wedges around the center. The pattern
turns once in 30 s, and the picture inside drifts slowly, so new shapes keep growing from
the middle.
```

**Neighboring words:** *radial symmetry* (equal parts around a center), *mirror fold* (the math that makes it), *mandala* (a drawn pattern of this kind)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Depth map parallax

![One single photo of a painted hall. Bad: The whole photo slides: it's a flat print. Good: Near parts move more: you can look around.](images/lenses-and-portals/depth-map-parallax.gif)

**Look at:** the floor and walls close to you, compared with the far end of the hall.

**What it is:** Giving a flat photo depth by moving its near pixels more than its far ones, led by a gray depth picture.

**When to use it:** Use it for hero photos, album covers, and portraits when there's no 3D model.

**Typical value:**

- **Sourced:** three.js can read such a gray picture as a displacementMap, which moves the points of a surface ([three.js, MeshStandardMaterial](https://threejs.org/docs/pages/MeshStandardMaterial.html)).
- **Rule of thumb:** move the nearest parts by 2 to 4% of the width and the farthest by nearly nothing. Blur the depth picture slightly, or edges will tear.

**Prompt phrase:**

```text
Make a depth map of the hero photo and shift its pixels with the pointer: near parts up to
24 px, the far end 0 px, smoothed over 200 ms. Zoom in by 6% so no border shows.
```

**Neighboring words:** *depth map* (white is near, black is far), *2.5D* (flat layers with depth), *displacement* (moving pixels by a map)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Tiny planet

![The mountain view of a hut in the Alps. Bad: A wide panorama: only a slice fits. Good: The whole view curls up into a small planet.](images/lenses-and-portals/tiny-planet.gif)

**Look at:** the horizon. On the right it's a closed circle, with the sky all around.

**What it is:** A full panorama bent so that the ground becomes a little ball in the middle and the sky surrounds it.

**When to use it:** Use it for places: hotels, festivals, cities, hikes. It can unfold into the normal view on scroll.

**Typical value:**

- **Sourced:** the math is a stereographic projection: points of a sphere are projected from its pole onto a flat plane ([MathWorld, Stereographic projection](https://mathworld.wolfram.com/StereographicProjection.html)).
- **Rule of thumb:** start from a 360 by 180 degree panorama, at least 6000 px wide, and give the planet 40 to 55% of the screen's height. Turn it once in 30 to 60 seconds.

**Prompt phrase:**

```text
Show the 360 degree photo as a tiny planet that turns once in 40 s. On scroll it unfolds
into the normal view at eye level within 120vh, without a cut.
```

**Neighboring words:** *equirectangular* (the flat 2 to 1 panorama format), *field of view* (how much you see at once), *little planet* (another name for it)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## CRT shader

![The menu of an old space game, on a studio page. Bad: Green text on black: too clean to believe. Good: Curved glass, scan lines, and a soft glow.](images/lenses-and-portals/crt-shader.gif)

**Look at:** a straight line near the corner, and the thin dark lines between the rows.

**What it is:** Imitating an old tube screen, with its curve, lines, glow, and slightly separated colors.

**When to use it:** Use it for games, music, and retro technology, as a frame for a small part of the page.

**Typical value:**

- **Sourced:** more than three flashes in one second can trigger seizures, so keep the flicker very weak ([W3C, WCAG 2.2, Three Flashes or Below Threshold](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)).
- **Rule of thumb:** lines every 3 to 4 px at 20 to 35% strength, a curve of 3 to 8% at the corners, and flicker below 3%. Set body text outside the effect.

**Prompt phrase:**

```text
Run the screen through a CRT shader: a 6% curve, scan lines every 3 px at 30%, red and blue
pulled 1.5 px apart, a soft green glow, and dark corners. One bright band rolls down every 4
s.
```

**Neighboring words:** *scan lines* (the dark lines between rows), *phosphor glow* (light that lingers), *barrel distortion* (the outward curve)

**See it on a real site:** [Phosphor](https://motionsites.ai/design/crt-dive) (you dive into an old glowing computer), [Extra Turn Club](https://motionsites.ai/design/extra-turn-club) (someone climbs out of an arcade screen)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## World bending

![A delivery van's route on a parcel service page. Bad: A flat road to a flat horizon. Good: The world rolls toward you over the edge.](images/lenses-and-portals/world-bending.gif)

**Look at:** the horizon. On the right houses rise from behind it, as on a tiny planet.

**What it is:** Curving a flat 3D world downward with distance, so everything appears over a near, round horizon.

**When to use it:** Use it for endless roads, games, and scroll journeys. It also hides where new objects appear.

**Typical value:**

- **Rule of thumb:** lower each point by its squared distance times a small factor, so the horizon sits at 40 to 55% of the height. Bend only the picture, not the collision world.

**Prompt phrase:**

```text
Bend the whole street scene in the vertex shader: lower each point by distance² × 0.001.
Houses roll up over the horizon as you scroll, and nothing ever pops in.
```

**Neighboring words:** *vertex shader* (the program that moves points), *pop-in* (things that appear suddenly), *draw distance* (how far you can see)

**See it on a real site:** [Construction Firm](https://motionsites.ai/design/construction-firm) (a tipper truck drives through the story), [Knitwear](https://motionsites.ai/design/knitwear) (a ball of yarn rolls through a wool world)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Gaussian splatting

![An old temple, walked through in the browser. Bad: A cloud of points: holes everywhere. Good: Soft blobs melt together into a real place.](images/lenses-and-portals/gaussian-splatting.gif)

**Look at:** the gaps between the dots. On the right there are none, and the light stays soft.

**What it is:** A real place, filmed with a camera and rebuilt from many thousands of soft, colored, stretched blobs.

**When to use it:** Use it for real rooms, food, and products that are hard to model. Use a 3D model when parts must move or change.

**Typical value:**

- **Sourced:** the original research shows new views at 1080p in real time ([Inria, 3D Gaussian Splatting](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)).
- **Rule of thumb:** film slowly around the subject, 50 to 200 sharp pictures. For the web, aim for fewer than 1 million blobs and a file under 20 MB, and keep the camera near the filmed path.

**Prompt phrase:**

```text
Show the temple as a compressed Gaussian splat with fewer than 800,000 blobs. Scrolling
moves the camera 4 m along the filmed path, and a still picture stands in until it has
loaded.
```

**Neighboring words:** *splat* (one soft blob), *photogrammetry* (building a solid mesh from photos), *point cloud* (only dots, without size)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>

## Anamorphosis

![The entrance page of a museum of illusions. Bad: A flat word that turns: nothing to discover. Good: Floating bits become a word from one angle only.](images/lenses-and-portals/anamorphosis.gif)

**Look at:** the moment when the bits line up. A second later the word is gone again.

**What it is:** Scattered pieces that form a picture only when you look from one exact point.

**When to use it:** Use it for a reveal with a wow moment: a name, a logo, a hidden message.

**Typical value:**

- **Sourced:** painters have used it for centuries. In Holbein's "The Ambassadors" a stretched shape becomes a skull when seen from the side ([National Gallery, The Ambassadors](https://www.nationalgallery.org.uk/paintings/hans-holbein-the-younger-the-ambassadors)).
- **Rule of thumb:** start 40 to 70 degrees away from the right point, slow down as you arrive, and hold the picture for at least 1 second. Keep the real word in the HTML for screen readers.

**Prompt phrase:**

```text
Scatter 180 tiles in space so that they form the word HERE from one camera position only.
Scrolling swings the camera 60 degrees into place, holds for 1 s, and then drifts on.
```

**Neighboring words:** *forced perspective* (size tricks with distance), *sweet spot* (the one right viewpoint), *optical illusion* (a picture that fools you)

<sub>[Example source](examples/lenses-and-portals.pairs)</sub>
<!-- pairs:end -->
