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
