# Progress

This file is generated. Run `npm run index` after editing any area file.

## How to resume

Work through the folders in the order below, one area at a time. For each area:

1. Read primary sources and record them in the folder's `sources.md`.
2. Write the terms in the area file, using the format in [design/typography.md](design/typography.md). For motion, copy [motion-design/easing.md](motion-design/easing.md).
3. Add an example per term in `examples/<area>/<term>.html` (stills) or `.tsx` (motion), then render it.
4. Look at every image. For a GIF, use `tools/contact-sheet.sh` to see its frames. Fix any pair where the difference isn't obvious.
5. Set the area's first line to `<!-- status: done -->`, run `npm run index`, commit, and push.

For game dev, the text lives in `tools/game/terms/<area>.txt` and the example code in `game-dev/examples/<area>.py`. Render with `.venv/bin/python tools/render-game.py <term>`, then run `.venv/bin/python tools/game/terms.py tools/game/terms/<area>.txt`. Don't edit the game dev area files by hand, because that command rewrites them.

Run `npm run check` before every commit. It finds duplicates, broken links, missing pictures, and missing parts of a term.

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
- [ ] 2. GitHub repo created and pushed
- [ ] 3. All folders complete
- [ ] 4. Check script written, problems fixed, final counts reported
- [ ] 5. Skill at `~/.claude/skills/vocabulary/`

## Design (15 terms)

- [ ] [Layout and grids](design/layout-and-grids.md): 2 terms (samples only)
- [ ] [Hierarchy and spacing](design/hierarchy-and-spacing.md): 1 terms (samples only)
- [ ] [Typography](design/typography.md): 3 terms (samples only)
- [ ] [Color](design/color.md): 3 terms (samples only)
- [ ] [Light, depth, and texture](design/light-depth-texture.md): 3 terms (samples only)
- [ ] [Imagery and icons](design/imagery-and-icons.md): 1 terms (samples only)
- [ ] [UI patterns](design/ui-patterns.md): 1 terms (samples only)
- [ ] [Component states](design/component-states.md): 0 terms
- [ ] [Visual styles](design/visual-styles.md): 1 terms (samples only)
- [ ] [Critique](design/critique.md): 0 terms

## Motion design (15 terms)

- [ ] [Timing](motion-design/timing.md): 0 terms
- [ ] [Easing](motion-design/easing.md): 1 terms (samples only)
- [ ] [Springs](motion-design/springs.md): 2 terms (samples only)
- [ ] [Animation principles](motion-design/animation-principles.md): 2 terms (samples only)
- [ ] [Choreography and stagger](motion-design/choreography-and-stagger.md): 2 terms (samples only)
- [ ] [Transitions](motion-design/transitions.md): 2 terms (samples only)
- [ ] [Kinetic type](motion-design/kinetic-type.md): 2 terms (samples only)
- [ ] [Camera and depth](motion-design/camera-and-depth.md): 2 terms (samples only)
- [ ] [Effects](motion-design/effects.md): 2 terms (samples only)
- [ ] [Remotion terms](motion-design/remotion-terms.md): 0 terms

## Game dev (319 terms)

- [x] [Lighting](game-dev/lighting.md): 29 terms
- [x] [Shadows and occlusion](game-dev/shadows-and-occlusion.md): 19 terms
- [x] [Reflections](game-dev/reflections.md): 8 terms
- [x] [Ray tracing](game-dev/ray-tracing.md): 12 terms
- [x] [Materials and surfaces](game-dev/materials-and-surfaces.md): 28 terms
- [x] [Geometry and detail](game-dev/geometry-and-detail.md): 21 terms
- [x] [Atmosphere and sky](game-dev/atmosphere-and-sky.md): 19 terms
- [x] [Water](game-dev/water.md): 11 terms
- [x] [Foliage and nature](game-dev/foliage-and-nature.md): 16 terms
- [x] [Post-processing and camera](game-dev/post-processing-and-camera.md): 23 terms
- [x] [Anti-aliasing and upscaling](game-dev/anti-aliasing-and-upscaling.md): 14 terms
- [x] [Animation and characters](game-dev/animation-and-characters.md): 24 terms
- [x] [VFX and physics](game-dev/vfx-and-physics.md): 19 terms
- [x] [Game feel](game-dev/game-feel.md): 18 terms
- [x] [Audio](game-dev/audio.md): 18 terms
- [x] [World building](game-dev/world-building.md): 22 terms
- [x] [Performance](game-dev/performance.md): 18 terms

## Frontend (0 terms)

- [ ] [Semantic HTML and accessibility](frontend/semantic-html-and-accessibility.md): 0 terms
- [ ] [CSS layout](frontend/css-layout.md): 0 terms
- [ ] [Responsive design](frontend/responsive-design.md): 0 terms
- [ ] [Components](frontend/components.md): 0 terms
- [ ] [State and data fetching](frontend/state-and-data-fetching.md): 0 terms
- [ ] [Rendering strategies](frontend/rendering-strategies.md): 0 terms
- [ ] [Performance](frontend/performance.md): 0 terms
- [ ] [Web animation](frontend/web-animation.md): 0 terms
- [ ] [Forms and errors](frontend/forms-and-errors.md): 0 terms
- [ ] [Testing](frontend/testing.md): 0 terms

## Video content (0 terms)

- [ ] [Hooks](video-content/hooks.md): 0 terms
- [ ] [Story structure](video-content/story-structure.md): 0 terms
- [ ] [Scripting](video-content/scripting.md): 0 terms
- [ ] [Shots and framing](video-content/shots-and-framing.md): 0 terms
- [ ] [Lighting](video-content/lighting.md): 0 terms
- [ ] [Editing and pacing](video-content/editing-and-pacing.md): 0 terms
- [ ] [Sound](video-content/sound.md): 0 terms
- [ ] [Color grading](video-content/color-grading.md): 0 terms
- [ ] [Platform formats](video-content/platform-formats.md): 0 terms
- [ ] [Retention](video-content/retention.md): 0 terms

## Backend (0 terms)

- [ ] [API design](backend/api-design.md): 0 terms
- [ ] [Data modeling](backend/data-modeling.md): 0 terms
- [ ] [Databases](backend/databases.md): 0 terms
- [ ] [Caching](backend/caching.md): 0 terms
- [ ] [Concurrency](backend/concurrency.md): 0 terms
- [ ] [Distributed systems](backend/distributed-systems.md): 0 terms
- [ ] [Auth and security](backend/auth-and-security.md): 0 terms
- [ ] [Reliability and scaling](backend/reliability-and-scaling.md): 0 terms
- [ ] [Observability](backend/observability.md): 0 terms
- [ ] [Testing and deployment](backend/testing-and-deployment.md): 0 terms

## Product (0 terms)

- [ ] [Discovery](product/discovery.md): 0 terms
- [ ] [Problem framing](product/problem-framing.md): 0 terms
- [ ] [Strategy](product/strategy.md): 0 terms
- [ ] [Prioritization](product/prioritization.md): 0 terms
- [ ] [Specs](product/specs.md): 0 terms
- [ ] [Metrics and experiments](product/metrics-and-experiments.md): 0 terms
- [ ] [Growth](product/growth.md): 0 terms
- [ ] [Pricing](product/pricing.md): 0 terms
- [ ] [Roadmaps](product/roadmaps.md): 0 terms
- [ ] [Stakeholder communication](product/stakeholder-communication.md): 0 terms
