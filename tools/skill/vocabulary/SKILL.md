---
name: vocabulary
description: Precise professional terms with bad and good examples for design, motion design, motion websites, frontend, game dev, 3D, video content, backend, and product. Use it when the user asks to design, polish, animate, build, review, script, edit, or specify something, or says something vague such as "make it pop", "cleaner", "smoother", "more professional", or "faster".
---

# Vocabulary

The repo is at `~/vocabulary`. If it isn't there, ask the user where it is. It's also on GitHub as the private repo `davidnalbandyann/vocabulary`.

## How to use it

1. Find the area in the table below and read only that file. Each file is long, so search its `## ` headings first and then read the terms you need.
2. Choose the 2 to 5 terms that fit the problem. Don't list everything.
3. Apply each term with its typical value. Values marked **Sourced** have a link. A **Rule of thumb** may be adjusted.
4. Name the terms in your answer, each with a few plain words of explanation, so the user learns them.
5. If the user wants a prompt, start from the **Prompt phrase** of each term and fill in their specifics.

To see what a term looks like, open its picture in `<folder>/images/<area>/`. To search everything:

```bash
grep -rn --include='*.md' -i "^## .*shadow" ~/vocabulary --exclude-dir=node_modules
```

## Areas

For landing pages with scroll, cursor, 3D, or WebGL effects, start in `motion-websites/`. For general easing and timing, use `motion-design/`.

| Folder | Files |
| --- | --- |
| `design/` | `color.md`, `component-states.md`, `critique.md`, `hierarchy-and-spacing.md`, `imagery-and-icons.md`, `layout-and-grids.md`, `light-depth-texture.md`, `typography.md`, `ui-patterns.md`, `visual-styles.md` |
| `motion-design/` | `animation-principles.md`, `camera-and-depth.md`, `choreography-and-stagger.md`, `easing.md`, `effects.md`, `kinetic-type.md`, `remotion-terms.md`, `springs.md`, `timing.md`, `transitions.md` |
| `frontend/` | `components.md`, `css-layout.md`, `forms-and-errors.md`, `performance.md`, `rendering-strategies.md`, `responsive-design.md`, `semantic-html-and-accessibility.md`, `state-and-data-fetching.md`, `testing.md`, `web-animation.md` |
| `motion-websites/` | `scroll-storytelling.md`, `scroll-camera.md`, `product-stage.md`, `cursor-and-touch.md`, `galleries-and-sliders.md`, `heroes-and-type.md`, `webgl-and-backgrounds.md`, `transitions-and-delivery.md`, `physics-and-play.md`, `lenses-and-portals.md`, `generative-and-glitch.md`, `experimental-type.md` |
| `game-dev/` | `animation-and-characters.md`, `anti-aliasing-and-upscaling.md`, `atmosphere-and-sky.md`, `audio.md`, `foliage-and-nature.md`, `game-feel.md`, `geometry-and-detail.md`, `lighting.md`, `materials-and-surfaces.md`, `performance.md`, `post-processing-and-camera.md`, `ray-tracing.md`, `reflections.md`, `shadows-and-occlusion.md`, `vfx-and-physics.md`, `water.md`, `world-building.md` |
| `3d/` | `modeling-and-topology.md`, `hard-surface-and-product-form.md`, `sculpting.md`, `uvs-and-baking.md`, `materials-and-look-development.md`, `studio-lighting.md`, `camera-and-rendering.md`, `rigging-and-deformation.md`, `hair-scatter-and-motion-graphics.md`, `stylized-and-presentation.md`, `files-and-3d-printing.md` |
| `video-content/` | `color-grading.md`, `editing-and-pacing.md`, `hooks.md`, `lighting.md`, `platform-formats.md`, `retention.md`, `scripting.md`, `shots-and-framing.md`, `sound.md`, `story-structure.md` |
| `backend/` | `api-design.md`, `auth-and-security.md`, `caching.md`, `concurrency.md`, `data-modeling.md`, `databases.md`, `distributed-systems.md`, `observability.md`, `reliability-and-scaling.md`, `testing-and-deployment.md` |
| `product/` | `discovery.md`, `growth.md`, `metrics-and-experiments.md`, `pricing.md`, `prioritization.md`, `problem-framing.md`, `roadmaps.md`, `specs.md`, `stakeholder-communication.md`, `strategy.md` |
