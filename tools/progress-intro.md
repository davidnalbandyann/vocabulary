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
