"""Checks the whole vocabulary: counts, duplicates, broken links, missing or unused images, terms without a pair, GIF sizes."""
import re, sys, pathlib, collections
R = pathlib.Path(__file__).parent.parent; D = ['design', 'motion-design', 'motion-websites', 'game-dev', '3d', 'frontend', 'video-content', 'backend', 'product']; bad = []; seen = collections.defaultdict(list); used = set(); n = {}
plain = lambda s: re.sub(r'^```.*?^```', '', s, flags=re.M | re.S)
slug = lambda s: re.sub(r'\s', '-', re.sub(r'[^\w\s-]', '', s.lower()).strip())
anchors = {f: {slug(re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', h)) for h in re.findall(r'^#+ (.+)$', plain(f.read_text()), re.M)} for f in R.rglob('*.md') if not {'node_modules', 'tools'} & set(f.relative_to(R).parts) and not any(p.startswith('.') for p in f.relative_to(R).parts)}
for f in anchors:
    s = plain(f.read_text())
    for a in re.findall(r'\]\(([^)\s]+)\)', s):
        if a.startswith(('http', 'mailto:')): continue
        p, _, h = a.partition('#'); t = (f.parent/p).resolve() if p else f
        if not t.exists(): bad.append(f'broken link in {f.relative_to(R)}: {a}')
        elif h and t in anchors and h not in anchors[t]: bad.append(f'broken anchor in {f.relative_to(R)}: {a}')
        if t.suffix in ('.png', '.gif'): used.add(t)
for d in D:
    n[d] = 0
    for f in sorted((R/d).glob('*.md')):
        if f.name in ('README.md', 'sources.md', 'coverage.md'): continue
        for b in re.split(r'^## ', re.sub(r'^```.*?^```', lambda m: m[0].replace('\n## ', '\n#. '), f.read_text(), flags=re.M | re.S), flags=re.M)[1:]:
            t = b.split('\n')[0]; n[d] += 1; w = f'{d}/{f.name}: {t}'; seen[re.sub(r' \(.*\)', '', t.lower())].append(w)
            for need in ('**Look at:**', '**What it is:**', '**When to use it:**', '**Typical value:**', '**Prompt phrase:**'):
                if need not in b and not (need == '**Look at:**' and d in ('backend', 'product', 'video-content')): bad.append(f'missing {need} in {w}')
            if '](images/' not in b and (d in D[:5] or '✕ Bad' not in b or '✓ Good' not in b): bad.append(f'no bad and good pair in {w}')
    for i in (R/d/'images').rglob('*.*') if (R/d/'images').exists() else []:
        if i.suffix in ('.png', '.gif') and i.resolve() not in used: bad.append(f'unused image {i.relative_to(R)}')
        if i.suffix == '.gif' and i.stat().st_size > 2_000_000: bad.append(f'GIF over 2 MB: {i.relative_to(R)}')
bad += ['defined twice: '+' and '.join(v) for v in seen.values() if len([x for x in v if not x.startswith('3d/')]) > 1 or len([x for x in v if x.startswith('3d/')]) > 1 or len(v) > 1 and not any(x.startswith('game-dev/') for x in v)]  # 3d may share a term with game-dev
print(*(f'{k}: {v}' for k, v in n.items()), f'total: {sum(n.values())}', *bad, f'{len(bad)} problems', sep='\n'); sys.exit(bool(bad))
