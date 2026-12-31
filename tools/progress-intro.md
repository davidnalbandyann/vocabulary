# Progress

This file is generated. Run `npm run index` after editing any area file.

## How to resume

Work through the folders in the order below, one area at a time. For each area:

1. Read primary sources and record them in the folder's `sources.md`.
2. Write the terms in the area file, using the format in [design/typography.md](design/typography.md). For motion, copy [motion-design/easing.md](motion-design/easing.md).
3. Add an example per term in `examples/<area>/<term>.html` (stills) or `.tsx` (motion), then render it.
4. Look at every image. For a GIF, use `tools/contact-sheet.sh` to see its frames. Fix any pair where the difference isn't obvious.
5. Set the area's first line to `<!-- status: done -->`, run `npm run index`, commit, and push.

Rules: about 300 terms per folder, but never pad. If a term fits two folders, define it once and link to it. GIFs stay under 2 MB; if one is too big, slow the second pass less (`passes: [1, 0.5]`).

## Steps

- [x] 1. Structure and 10 sample terms
- [ ] Samples approved
- [ ] 2. GitHub repo created and pushed
- [ ] 3. All folders complete
- [ ] 4. Check script written, problems fixed, final counts reported
- [ ] 5. Skill at `~/.claude/skills/vocabulary/`
