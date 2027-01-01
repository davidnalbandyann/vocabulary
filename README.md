# Vocabulary

Precise terms that senior practitioners use, so a prompt can say "ease-out, 300 ms, 50 ms stagger" instead of "make it pop".

## How to use it

1. Open the area that matches what feels wrong.
2. Scan the bad and good pairs until you recognize your problem.
3. Copy the prompt phrase and change the specifics to match your work.

Each value is marked **Sourced**, with a link, or **Rule of thumb**, which means common practice with no single authority behind it.

## Index

1357 terms so far.

### [Design](design/README.md)

230 terms: [Layout and grids](design/layout-and-grids.md) · [Hierarchy and spacing](design/hierarchy-and-spacing.md) · [Typography](design/typography.md) · [Color](design/color.md) · [Light, depth, and texture](design/light-depth-texture.md) · [Imagery and icons](design/imagery-and-icons.md) · [UI patterns](design/ui-patterns.md) · [Component states](design/component-states.md) · [Visual styles](design/visual-styles.md) · [Critique](design/critique.md)

### [Motion design](motion-design/README.md)

121 terms: [Timing](motion-design/timing.md) · [Easing](motion-design/easing.md) · [Springs](motion-design/springs.md) · [Animation principles](motion-design/animation-principles.md) · [Choreography and stagger](motion-design/choreography-and-stagger.md) · [Transitions](motion-design/transitions.md) · [Kinetic type](motion-design/kinetic-type.md) · [Camera and depth](motion-design/camera-and-depth.md) · [Effects](motion-design/effects.md) · [Remotion terms](motion-design/remotion-terms.md)

### [Motion websites](motion-websites/README.md)

127 terms: [Scroll storytelling](motion-websites/scroll-storytelling.md) · [Scroll camera](motion-websites/scroll-camera.md) · [Product stage](motion-websites/product-stage.md) · [Cursor and touch](motion-websites/cursor-and-touch.md) · [Galleries and sliders](motion-websites/galleries-and-sliders.md) · [Heroes and type](motion-websites/heroes-and-type.md) · [WebGL and backgrounds](motion-websites/webgl-and-backgrounds.md) · [Transitions and delivery](motion-websites/transitions-and-delivery.md) · [Physics and play](motion-websites/physics-and-play.md) · [Lenses and portals](motion-websites/lenses-and-portals.md) · [Generative and glitch](motion-websites/generative-and-glitch.md) · [Experimental type](motion-websites/experimental-type.md)

### [Game dev](game-dev/README.md)

321 terms: [Lighting](game-dev/lighting.md) · [Shadows and occlusion](game-dev/shadows-and-occlusion.md) · [Reflections](game-dev/reflections.md) · [Ray tracing](game-dev/ray-tracing.md) · [Materials and surfaces](game-dev/materials-and-surfaces.md) · [Geometry and detail](game-dev/geometry-and-detail.md) · [Atmosphere and sky](game-dev/atmosphere-and-sky.md) · [Water](game-dev/water.md) · [Foliage and nature](game-dev/foliage-and-nature.md) · [Post-processing and camera](game-dev/post-processing-and-camera.md) · [Anti-aliasing and upscaling](game-dev/anti-aliasing-and-upscaling.md) · [Animation and characters](game-dev/animation-and-characters.md) · [VFX and physics](game-dev/vfx-and-physics.md) · [Game feel](game-dev/game-feel.md) · [Audio](game-dev/audio.md) · [World building](game-dev/world-building.md) · [Performance](game-dev/performance.md)

### [3D](3d/README.md)

132 terms: [Modeling and topology](3d/modeling-and-topology.md) · [Hard surface and product form](3d/hard-surface-and-product-form.md) · [Sculpting](3d/sculpting.md) · [UVs and baking](3d/uvs-and-baking.md) · [Materials and look development](3d/materials-and-look-development.md) · [Studio lighting](3d/studio-lighting.md) · [Camera and rendering](3d/camera-and-rendering.md) · [Rigging and deformation](3d/rigging-and-deformation.md) · [Hair, scattering, and 3D type](3d/hair-scatter-and-motion-graphics.md) · [Stylized looks and presentation](3d/stylized-and-presentation.md) · [Files and 3D printing](3d/files-and-3d-printing.md)

### [Frontend](frontend/README.md)

115 terms: [Semantic HTML and accessibility](frontend/semantic-html-and-accessibility.md) · [CSS layout](frontend/css-layout.md) · [Responsive design](frontend/responsive-design.md) · [Components](frontend/components.md) · [State and data fetching](frontend/state-and-data-fetching.md) · [Rendering strategies](frontend/rendering-strategies.md) · [Performance](frontend/performance.md) · [Web animation](frontend/web-animation.md) · [Forms and errors](frontend/forms-and-errors.md) · [Testing](frontend/testing.md)

### [Video content](video-content/README.md)

101 terms: [Hooks](video-content/hooks.md) · [Story structure](video-content/story-structure.md) · [Scripting](video-content/scripting.md) · [Shots and framing](video-content/shots-and-framing.md) · [Lighting](video-content/lighting.md) · [Editing and pacing](video-content/editing-and-pacing.md) · [Sound](video-content/sound.md) · [Color grading](video-content/color-grading.md) · [Platform formats](video-content/platform-formats.md) · [Retention](video-content/retention.md)

### [Backend](backend/README.md)

110 terms: [API design](backend/api-design.md) · [Data modeling](backend/data-modeling.md) · [Databases](backend/databases.md) · [Caching](backend/caching.md) · [Concurrency](backend/concurrency.md) · [Distributed systems](backend/distributed-systems.md) · [Auth and security](backend/auth-and-security.md) · [Reliability and scaling](backend/reliability-and-scaling.md) · [Observability](backend/observability.md) · [Testing and deployment](backend/testing-and-deployment.md)

### [Product](product/README.md)

100 terms: [Discovery](product/discovery.md) · [Problem framing](product/problem-framing.md) · [Strategy](product/strategy.md) · [Prioritization](product/prioritization.md) · [Specs](product/specs.md) · [Metrics and experiments](product/metrics-and-experiments.md) · [Growth](product/growth.md) · [Pricing](product/pricing.md) · [Roadmaps](product/roadmaps.md) · [Stakeholder communication](product/stakeholder-communication.md)

## Use it with Claude

This repo includes a small skill, so Claude opens the right file when you ask for this kind of work. Clone the repo to `~/vocabulary`, then install the skill:

```bash
mkdir -p ~/.claude/skills && cp -r ~/vocabulary/tools/skill/vocabulary ~/.claude/skills/
```

## Rebuilding the images

Design and motion design use Node. Game dev and 3D use Python, with Blender for the scenes (see below).

Still pairs are HTML files and motion pairs are [Remotion](https://www.remotion.dev) scenes. Both draw one piece of content twice, so the term is the only thing that can differ.

```bash
npm install
```

Most examples live in `.pairs` files, one per area. This command renders the changed ones and rewrites the area's text:

```bash
node tools/pairs.cjs video-content/lighting
```

The first examples of design and motion design have a file each:

```bash
npm run render:stills -- typography
```

```bash
npm run render:motion -- easing
```

Motion websites works the same way. Its terms come from techniques seen on [MotionSites](https://motionsites.ai), and each one links to designs there that use it. The examples are our own: no picture, film, or prompt was copied. Their 3D scenes come from `motion-websites/examples/assets.py`, which runs in Blender.

You need Chrome and `ffmpeg`. Set `BROWSER_PATH` if Chrome isn't found. Remotion is free for individuals and small teams; check its license before using it at a larger company.

Game dev and 3D pictures are made with real algorithms in Python, and with 3D scenes rendered in Blender. The first run takes a while because it renders every scene.

```bash
uv venv --python 3.13 .venv && uv pip install --python .venv/bin/python -r tools/game/requirements.txt
```

```bash
.venv/bin/python tools/render-game.py hit-stop
```
