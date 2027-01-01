# Progress

This file is generated. Run `npm run index` after editing any area file.

## How to resume

Work through the folders in the order below, one area at a time. For each area:

1. Read primary sources and record them in the folder's `sources.md`.
2. Write the terms in `<folder>/examples/<area>.pairs`. Each term starts with one of these headers:
   - `# Term | slug | height` for a still picture, with HTML in which `{{bad|good}}` marks the difference
   - `# Term | slug | height | milliseconds` for a GIF, with a script that draws the moment `t`
   - `# Term | slug | =sql` for two code samples split by `=====`. Use `=md` for writing and `=mermaid` for diagrams

   Then come the lines `bad:`, `good:`, `scene:`, `L:` (look at), `I:` (what it is), `W:` (when to use it), `S:` (sourced value), `R:` (rule of thumb), `P:` (prompt phrase), and `N:` (neighboring words). Motion websites adds `V:`, links to MotionSites designs written as `[[Z:design-slug|Name]]`. Copy [video-content/examples/lighting.pairs](video-content/examples/lighting.pairs) or [backend/examples/databases.pairs](backend/examples/databases.pairs).
3. Run `node tools/pairs.cjs <folder>/<area>`. It renders what changed and writes the area file. Don't edit the text between the `pairs` marks by hand.
4. Look at every image. For a GIF, use `tools/contact-sheet.sh` to see its frames. Fix any pair where the difference isn't obvious.
5. Set the area's first line to `<!-- status: done -->`, run `npm run index`, commit, and push.

For game dev, the text lives in `tools/game/terms/<area>.txt` and the example code in `game-dev/examples/<area>.py`. Render with `.venv/bin/python tools/render-game.py <term>`, then run `.venv/bin/python tools/game/terms.py tools/game/terms/<area>.txt`. Don't edit the game dev area files by hand, because that command rewrites them.

The 3D folder works the same way: the text is in `tools/game/terms/3d/<area>.txt`, the scenes are in `3d/examples/<area>.py`, and shared models are in `3d/examples/props.py`. A 3D term may share its name with a game dev term, but no other folders may repeat one. Add a new area to the list in `tools/build-index.cjs`.

Run `npm run check` before every commit. It finds duplicates, broken links, missing pictures, and missing parts of a term, and it parses every code sample and diagram.

The motion websites folder takes its terms from techniques seen on [MotionSites](https://motionsites.ai). Link to a design only after reading its page, and never copy its pictures, films, or prompts. Blender renders the shared scenes with `motion-websites/examples/assets.py`.

## The bar

Write for someone who wants to sound like a world-class specialist. Prefer the word a type director, colorist, cinematographer, or character animator would use over the one every tutorial uses. Lead with terms like *raking light*, *hue interpolation*, *graphic match*, and *velocity handoff*. Include a basic term only when people need it to use the others.

- The term must be real and sourced. Never coin one.
- Explain it so a beginner understands it on the first read.
- Make the scene worth looking at: a poster, a rooftop cat, a hotel hallway. Avoid another generic card.
- End with three neighboring words, each explained in a few words.

Rules: about 300 terms per folder, but never pad. If a term fits two folders, define it once and link to it. GIFs stay under 2 MB; if one is too big, slow the second pass less (`passes: [1, 0.5]`).

## Steps

- [x] 1. Structure and sample terms (10 foundations, then 10 specialist terms)
- [x] Samples approved, then a game dev folder added from the requested list
- [x] 2. GitHub repo created and pushed
- [ ] 3. All folders have finished areas. Game dev reached 300 terms, 3D covers eleven areas, motion websites twelve, and the others can still grow
- [x] 4. Check script written, problems fixed, final counts reported
- [x] 5. Skill in `tools/skill/vocabulary/`, to be copied to `~/.claude/skills/`

## Design (230 terms)

- [x] [Layout and grids](design/layout-and-grids.md): 28 terms
- [x] [Hierarchy and spacing](design/hierarchy-and-spacing.md): 26 terms
- [x] [Typography](design/typography.md): 37 terms
- [x] [Color](design/color.md): 26 terms
- [x] [Light, depth, and texture](design/light-depth-texture.md): 24 terms
- [x] [Imagery and icons](design/imagery-and-icons.md): 19 terms
- [x] [UI patterns](design/ui-patterns.md): 20 terms
- [x] [Component states](design/component-states.md): 19 terms
- [x] [Visual styles](design/visual-styles.md): 19 terms
- [x] [Critique](design/critique.md): 12 terms

## Motion design (121 terms)

- [x] [Timing](motion-design/timing.md): 11 terms
- [x] [Easing](motion-design/easing.md): 16 terms
- [x] [Springs](motion-design/springs.md): 12 terms
- [x] [Animation principles](motion-design/animation-principles.md): 14 terms
- [x] [Choreography and stagger](motion-design/choreography-and-stagger.md): 13 terms
- [x] [Transitions](motion-design/transitions.md): 12 terms
- [x] [Kinetic type](motion-design/kinetic-type.md): 13 terms
- [x] [Camera and depth](motion-design/camera-and-depth.md): 12 terms
- [x] [Effects](motion-design/effects.md): 11 terms
- [x] [Remotion terms](motion-design/remotion-terms.md): 7 terms

## Motion websites (127 terms)

- [x] [Scroll storytelling](motion-websites/scroll-storytelling.md): 14 terms
- [x] [Scroll camera](motion-websites/scroll-camera.md): 9 terms
- [x] [Product stage](motion-websites/product-stage.md): 8 terms
- [x] [Cursor and touch](motion-websites/cursor-and-touch.md): 12 terms
- [x] [Galleries and sliders](motion-websites/galleries-and-sliders.md): 12 terms
- [x] [Heroes and type](motion-websites/heroes-and-type.md): 8 terms
- [x] [WebGL and backgrounds](motion-websites/webgl-and-backgrounds.md): 8 terms
- [x] [Transitions and delivery](motion-websites/transitions-and-delivery.md): 10 terms
- [x] [Physics and play](motion-websites/physics-and-play.md): 12 terms
- [x] [Lenses and portals](motion-websites/lenses-and-portals.md): 12 terms
- [x] [Generative and glitch](motion-websites/generative-and-glitch.md): 12 terms
- [x] [Experimental type](motion-websites/experimental-type.md): 10 terms

## Game dev (321 terms)

- [x] [Lighting](game-dev/lighting.md): 29 terms
- [x] [Shadows and occlusion](game-dev/shadows-and-occlusion.md): 19 terms
- [x] [Reflections](game-dev/reflections.md): 8 terms
- [x] [Ray tracing](game-dev/ray-tracing.md): 12 terms
- [x] [Materials and surfaces](game-dev/materials-and-surfaces.md): 28 terms
- [x] [Geometry and detail](game-dev/geometry-and-detail.md): 21 terms
- [x] [Atmosphere and sky](game-dev/atmosphere-and-sky.md): 20 terms
- [x] [Water](game-dev/water.md): 11 terms
- [x] [Foliage and nature](game-dev/foliage-and-nature.md): 16 terms
- [x] [Post-processing and camera](game-dev/post-processing-and-camera.md): 24 terms
- [x] [Anti-aliasing and upscaling](game-dev/anti-aliasing-and-upscaling.md): 14 terms
- [x] [Animation and characters](game-dev/animation-and-characters.md): 24 terms
- [x] [VFX and physics](game-dev/vfx-and-physics.md): 19 terms
- [x] [Game feel](game-dev/game-feel.md): 18 terms
- [x] [Audio](game-dev/audio.md): 18 terms
- [x] [World building](game-dev/world-building.md): 22 terms
- [x] [Performance](game-dev/performance.md): 18 terms

## 3D (132 terms)

- [x] [Modeling and topology](3d/modeling-and-topology.md): 17 terms
- [x] [Hard surface and product form](3d/hard-surface-and-product-form.md): 16 terms
- [x] [Sculpting](3d/sculpting.md): 14 terms
- [x] [UVs and baking](3d/uvs-and-baking.md): 14 terms
- [x] [Materials and look development](3d/materials-and-look-development.md): 15 terms
- [x] [Studio lighting](3d/studio-lighting.md): 11 terms
- [x] [Camera and rendering](3d/camera-and-rendering.md): 12 terms
- [x] [Rigging and deformation](3d/rigging-and-deformation.md): 8 terms
- [x] [Hair, scattering, and 3D type](3d/hair-scatter-and-motion-graphics.md): 9 terms
- [x] [Stylized looks and presentation](3d/stylized-and-presentation.md): 7 terms
- [x] [Files and 3D printing](3d/files-and-3d-printing.md): 9 terms

## Frontend (115 terms)

- [x] [Semantic HTML and accessibility](frontend/semantic-html-and-accessibility.md): 14 terms
- [x] [CSS layout](frontend/css-layout.md): 15 terms
- [x] [Responsive design](frontend/responsive-design.md): 11 terms
- [x] [Components](frontend/components.md): 12 terms
- [x] [State and data fetching](frontend/state-and-data-fetching.md): 11 terms
- [x] [Rendering strategies](frontend/rendering-strategies.md): 9 terms
- [x] [Performance](frontend/performance.md): 12 terms
- [x] [Web animation](frontend/web-animation.md): 10 terms
- [x] [Forms and errors](frontend/forms-and-errors.md): 11 terms
- [x] [Testing](frontend/testing.md): 10 terms

## Video content (101 terms)

- [x] [Hooks](video-content/hooks.md): 10 terms
- [x] [Story structure](video-content/story-structure.md): 10 terms
- [x] [Scripting](video-content/scripting.md): 10 terms
- [x] [Shots and framing](video-content/shots-and-framing.md): 12 terms
- [x] [Lighting](video-content/lighting.md): 10 terms
- [x] [Editing and pacing](video-content/editing-and-pacing.md): 10 terms
- [x] [Sound](video-content/sound.md): 10 terms
- [x] [Color grading](video-content/color-grading.md): 10 terms
- [x] [Platform formats](video-content/platform-formats.md): 9 terms
- [x] [Retention](video-content/retention.md): 10 terms

## Backend (110 terms)

- [x] [API design](backend/api-design.md): 12 terms
- [x] [Data modeling](backend/data-modeling.md): 12 terms
- [x] [Databases](backend/databases.md): 11 terms
- [x] [Caching](backend/caching.md): 10 terms
- [x] [Concurrency](backend/concurrency.md): 10 terms
- [x] [Distributed systems](backend/distributed-systems.md): 11 terms
- [x] [Auth and security](backend/auth-and-security.md): 12 terms
- [x] [Reliability and scaling](backend/reliability-and-scaling.md): 11 terms
- [x] [Observability](backend/observability.md): 11 terms
- [x] [Testing and deployment](backend/testing-and-deployment.md): 10 terms

## Product (100 terms)

- [x] [Discovery](product/discovery.md): 10 terms
- [x] [Problem framing](product/problem-framing.md): 10 terms
- [x] [Strategy](product/strategy.md): 10 terms
- [x] [Prioritization](product/prioritization.md): 10 terms
- [x] [Specs](product/specs.md): 10 terms
- [x] [Metrics and experiments](product/metrics-and-experiments.md): 10 terms
- [x] [Growth](product/growth.md): 10 terms
- [x] [Pricing](product/pricing.md): 10 terms
- [x] [Roadmaps](product/roadmaps.md): 10 terms
- [x] [Stakeholder communication](product/stakeholder-communication.md): 10 terms
