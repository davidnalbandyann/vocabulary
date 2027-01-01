<!-- status: done -->
# WebGL and backgrounds

<!-- pairs:start -->
## Particle morph

![Sea creatures on the page of a breathing app. Bad: One shape fades out, and the next fades in. Good: The same dots fly over and build the next shape.](images/webgl-and-backgrounds/particle-morph.gif)

**Look at:** single dots between two shapes. On the right they travel, and on the left they're replaced.

**What it is:** A cloud of points that leaves one shape and gathers again as another.

**When to use it:** Use it to link three or four ideas in one scroll story, such as the chapters of a product.

**Typical value:**

- **Sourced:** in three.js, a point cloud is a Points object whose positions you can change for each point ([three.js, Points](https://threejs.org/docs/pages/Points.html)).
- **Rule of thumb:** 15,000 to 60,000 points on computers, and about a third on phones. Travel for 1 to 1.5 seconds, with a little curve and different start times.

**Prompt phrase:**

```text
Build the jellyfish from 30,000 points. On scroll, move every point to its place in the
shell over 1.2 s, with curl noise on the way and random delays up to 300 ms.
```

**Neighboring words:** *point cloud* (a shape made of dots), *morph target* (the shape to become), *curl noise* (smooth swirls on the way)

**See it on a real site:** [Ondel](https://motionsites.ai/design/breathwork-particle-landing) (jellyfish, shell, and coral made of particles), [Abyssal Ink Reveal](https://motionsites.ai/design/abyssal-ink-reveal)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Particle repulsion

![The name of an aquarium, made of 3,000 dots. Bad: The dots stay where they are. Good: They flee from the pointer and swim back.](images/webgl-and-backgrounds/particle-repulsion.gif)

**Look at:** the hole around the pointer, and how it closes behind it.

**What it is:** Points that move away from the pointer and return to their place when it's gone.

**When to use it:** Use it on a logo or a word made of particles on a first screen.

**Typical value:**

- **Rule of thumb:** push within a radius of 70 to 110 px, strongest in the middle. Return with a soft spring in 600 to 900 ms, without overshooting much.

**Prompt phrase:**

```text
Build the word from 3,000 points. Within 90 px of the pointer, push them outward by up to 50
px, and let each one spring back in about 800 ms.
```

**Neighboring words:** *force field* (the area that pushes), *attractor* (the opposite, it pulls), *spring* (the way home)

**See it on a real site:** [Ondel](https://motionsites.ai/design/breathwork-particle-landing) (particles drift away from the cursor), [Blood Lab](https://motionsites.ai/design/blood-lab) (red blood cells react to your mouse)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Particle disintegration

![The end of a perfume film. Bad: The bottle fades: it's simply gone. Good: It blows away as dust, from one side to the other.](images/webgl-and-backgrounds/particle-disintegration.gif)

**Look at:** the edge that moves through the bottle. Each grain keeps the color of its place.

**What it is:** An object that breaks into colored grains, which the wind carries away.

**When to use it:** Use it for a strong goodbye or a change: the last scene, a deleted item, the next product.

**Typical value:**

- **Rule of thumb:** run the edge through the object in 0.8 to 1.2 seconds, and let each grain live for 0.8 to 1.5 seconds. Let all grains drift the same way, with some noise.

**Prompt phrase:**

```text
Dissolve the bottle from the right to the left. Each pixel block becomes a grain with its
own color, flies up and to the right with curl noise, and shrinks away within 1.2 s.
```

**Neighboring words:** *dissolve edge* (the line where it breaks), *emitter* (what creates the grains), *pixel sampling* (reading colors from the picture)

**See it on a real site:** [Trail Shoe](https://motionsites.ai/design/trail-shoe) (a shoe breaks apart into dust), [Rimholt](https://motionsites.ai/design/glass-spiral-portfolio) (pictures burst into thousands of grains)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Mesh gradient

![The first screen of a sleep music service. Bad: A rainbow slides past: loud and hard to read on. Good: Four related colors drift into each other.](images/webgl-and-backgrounds/mesh-gradient.gif)

**Look at:** how the colors meet. On the right they're relatives and melt together. The fine steps come from the GIF, which holds only 256 colors.

**What it is:** A background of several soft color fields that flow into one another and move slowly.

**When to use it:** Use it behind calm products such as music, finance, and wellness, and where a photo would say too much.

**Typical value:**

- **Rule of thumb:** 3 to 5 colors, with at least two that are close neighbors. One cycle takes 12 to 30 seconds. Add 2 to 4% of grain against visible bands.

**Prompt phrase:**

```text
Use a WebGL mesh gradient in four colors: deep plum, rose, apricot, and night blue. It
drifts in a 20 s loop with 3% grain. Keep the area behind the headline dark and even.
```

**Neighboring words:** *color stops* (the points that hold a color), *banding* (visible steps in a gradient), *noise warp* (bending the fields with noise)

**See it on a real site:** [Slate](https://motionsites.ai/design/slate-hero), [Lumenvox](https://motionsites.ai/design/immersive-studio), [Heirloom](https://motionsites.ai/design/0) (a glowing light curve)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Displacement transition

![Day and night at a mountain lake. Bad: A plain cross-fade: both are gray in the middle. Good: The pictures flow through each other like smoke.](images/webgl-and-backgrounds/displacement-transition.gif)

**Look at:** the middle of the change. On the right every place shows one picture or the other, never a gray mix.

**What it is:** A change between two pictures in which a noise pattern decides where and how the pixels move.

**When to use it:** Use it between large pictures: sliders, hover states, and chapters.

**Typical value:**

- **Sourced:** SVG can do a simple form: feTurbulence makes the noise, and feDisplacementMap moves the pixels with it ([MDN, feDisplacementMap](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDisplacementMap)).
- **Rule of thumb:** 800 to 1200 ms with a strong ease-in-out. Push by 10 to 30% of the width, and keep the edge between the pictures soft over 5 to 10%.

**Prompt phrase:**

```text
Change from day to night with a shader: a large, soft noise texture sets which pixels switch
first, pushes them up to 20% of the width, and the change takes 1 s.
```

**Neighboring words:** *noise threshold* (the noise value where the picture flips), *cross-fade* (the plain way), *shader* (a program for each pixel)

**See it on a real site:** [Renaissance Film](https://motionsites.ai/design/renaissance-film), [Slhtte](https://motionsites.ai/design/liquid-ripple-agency), [Skytear](https://motionsites.ai/design/sky-tear) (a torn edge between two skies)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## ASCII rendering

![A bottle on the page of a coding school. Bad: Random characters: a gray noise. Good: Dense letters for dark, thin ones for light.](images/webgl-and-backgrounds/ascii-rendering.gif)

**Look at:** the shape of the bottle. On the right the characters themselves draw its light and shadow.

**What it is:** A moving picture drawn with text characters, chosen by how dark each spot is.

**When to use it:** Use it for developer tools, games, and technical brands.

**Typical value:**

- **Rule of thumb:** order 8 to 12 characters from light to dense, such as ". : - = + * # % @". Use cells about twice as high as wide, 8 to 12 px, in one or two colors.

**Prompt phrase:**

```text
Render the 3D bottle as ASCII: 9 characters from "." to "@" chosen by brightness, a 7 by 12
px grid in a monospaced font, amber on black, at 24 frames per second.
```

**Neighboring words:** *character ramp* (the order from light to dense), *dithering* (the same idea with dots), *monospaced* (every letter has the same width)

**See it on a real site:** [Phosphor](https://motionsites.ai/design/crt-dive) (an old glowing screen), [Sentinel](https://motionsites.ai/design/sentinel) (pixel-style letters), [Marran](https://motionsites.ai/design/voxel-portfolio)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Dotted globe

![The network of a parcel company. Bad: Every line and border: a school atlas. Good: Dots for land, and bright arcs for the routes.](images/webgl-and-backgrounds/dotted-globe.gif)

**Look at:** what you see first. On the right it's the routes, and the globe is only the stage.

**What it is:** A turning globe whose land is drawn with small dots, often with glowing arcs between places.

**When to use it:** Use it for networks, shipping, payments, and live numbers from many countries.

**Typical value:**

- **Sourced:** with InstancedMesh, three.js draws thousands of equal dots with very few draw calls ([three.js, InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)).
- **Rule of thumb:** 10,000 to 20,000 dots, one turn in 40 to 90 seconds, and 5 to 9 arcs at a time. Each arc draws itself in 1 to 2 seconds.

**Prompt phrase:**

```text
Draw the land as 12,000 dots on a dark globe that turns once in 60 s. Show 6 orange arcs
between real delivery cities. Each one draws itself in 1.5 s and fades away.
```

**Neighboring words:** *great-circle arc* (the shortest way around a ball), *point sampling* (choosing where dots go), *fresnel glow* (a bright rim at the edge)

**See it on a real site:** [Kvline](https://motionsites.ai/design/freight-globe) (a dotted globe with routes), [Reef Heron](https://motionsites.ai/design/seaplane-cabin-flight) (routes on a dotted globe), [Tricity](https://motionsites.ai/design/worldwide-hubs)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>

## Flow field

![The background of a wind energy company. Bad: Every line goes its own way: scratches. Good: Neighbors follow the same stream: wind you can see.](images/webgl-and-backgrounds/flow-field.gif)

**Look at:** lines that lie side by side. On the right they bend together.

**What it is:** An invisible map of directions that thousands of small lines or points follow.

**When to use it:** Use it for wind, water, data, hair, and energy, when a moving background should mean something.

**Typical value:**

- **Rule of thumb:** a large, soft noise pattern, with one swirl for every 200 to 400 px. 800 to 3,000 lines of 30 to 80 px, faint, in two or three colors.

**Prompt phrase:**

```text
Let 2,000 thin lines follow a slow noise field with large swirls. They're mint and white at
30% opacity, 60 px long, and the field itself changes over 15 s.
```

**Neighboring words:** *vector field* (a direction at every point), *Perlin noise* (the soft random pattern), *curl noise* (noise that swirls without gathering)

**See it on a real site:** [Ambrel](https://motionsites.ai/design/energy-fibres) (streams of golden light), [Flyway](https://motionsites.ai/design/bird-migration) (thousands of birds swirl through clouds)

<sub>[Example source](examples/webgl-and-backgrounds.pairs)</sub>
<!-- pairs:end -->
