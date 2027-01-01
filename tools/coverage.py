"""Builds game-dev/coverage.md: where each item of the original request list lives. Fails on a missing term."""
import re, pathlib
R = pathlib.Path(__file__).parent.parent; T = {}
for d in ('game-dev', 'design', 'motion-design', 'video-content'):
    for f in (R/d).glob('*.md'):
        if f.name in ('README.md', 'sources.md', 'coverage.md'): continue
        for t in re.findall(r'^## (.+)$', f.read_text(), re.M): T.setdefault(t, f'{"" if d == "game-dev" else "../"+d+"/"}{f.name}#'+re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', t.lower()).strip()))
L = (R/'tools/game/coverage.txt').read_text().strip().split('\n'); out = ['# Coverage of the original list', '', 'Every item from the requested game dev list, and the entry that explains it. Several items often share one entry, because they are names for the same idea or parts of it.', '']; n = p = 0; bad = []
for l in L:
    if l.startswith('#'): out += [f'\n## {l[2:]}', '', '| Item | Entry |', '| --- | --- |']; continue
    items, to = [x.strip() for x in l.split('=')]; k = len(items.split(',')); n += k
    if to.startswith('!'): p += k; cell = to[1:].strip()
    else:
        cell = []
        for t in to.split(';'):
            t = t.strip()
            if t in T: cell.append(f'[{t}]({T[t]})')
            else: bad.append(t)
        cell = ', '.join(cell)
    out += [f'| {i.strip()} | {cell} |' for i in items.split(',')]
if bad: raise SystemExit('No such term: '+', '.join(bad))
out.insert(3, f'{n-p} of {n} items are covered. The other {p} belong in folders that come next, and are marked below.')
(R/'game-dev/coverage.md').write_text('\n'.join(out)+'\n'); print(n, 'items,', p, 'planned')
