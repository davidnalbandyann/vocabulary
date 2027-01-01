"""Builds a game-dev or 3d area page from compact notes, so page format and captions never drift from the images.

Usage: .venv/bin/python tools/game/terms.py notes.txt (notes inside terms/3d/ go to the 3d folder)
First line: @area-slug Title. Each term: "# Term | slug", then lines L: look, I: what it is, W: when, S: sourced value,
R: rule of thumb, P: prompt, N: neighbors. Sources: [[G:path|name]] Godot, [[U:page|name]] Unity HDRP, [[F|name]] Filament, [[B:path|name]] Blender Manual,
[[X:url|name]] any page known only from a search excerpt, [[D:url|name]] any page read in full.
"""
import re, sys, os, glob, ast
import textwrap; fold = lambda p: textwrap.fill(p or '', 92, break_long_words=False, break_on_hyphens=False)
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
FD = '3d' if os.path.basename(os.path.dirname(os.path.abspath(sys.argv[1]))) == '3d' else 'game-dev'
def captions(area):
    out = {}; f = f"{R}/{FD}/examples/{area.replace('-', '_')}.py"
    for n in ast.walk(ast.parse(open(f).read())):
        if isinstance(n, ast.Call) and getattr(n.func, 'id', '') in ('still', 'anim', 'pair', 'cpair', 'pair3d', 'anim3d') and len(n.args) >= 4 and all(isinstance(a, ast.Constant) for a in n.args[:4]): out[n.args[0].value] = ('gif' if n.func.id in ('anim', 'anim3d') else 'png', *[a.value for a in n.args[1:4]])
    return out
used = {}
def link(m):
    k, name = m.group(1), m.group(2); t, _, p = k.partition(':')
    if t == 'G': u = f'https://docs.godotengine.org/en/stable/tutorials/{p}.html'; full = 'Godot, '+name
    elif t == 'U': u = f'https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/{p}.md'; full = 'Unity HDRP, '+name
    elif t == 'B': u = f'https://docs.blender.org/manual/en/latest/{p}.html'; full = 'Blender Manual, '+name
    elif t == 'F': u = 'https://google.github.io/filament/Filament.md.html'; full = 'Google Filament, '+name
    else: u = p; full = name
    used.setdefault((full if t != 'F' else 'Google, Physically Based Rendering in Filament', u, 'Excerpt' if t == 'X' else 'Read'), []).append(cur); return f'[{full}]({u})'
src = open(sys.argv[1]).read(); head, *terms = re.split(r'^# ', src, flags=re.M); area, title = re.match(r'@(\S+) (.+)', head).groups(); cap = captions(area); o = f'<!-- status: done -->\n# {title}\n'; seen = set()
for b in terms:
    first, *ls = b.strip().split('\n'); cur, slug = [x.strip() for x in first.split('|')]; f = {}; vals = []; prompt = ''
    for l in ls:
        if not l.strip(): continue
        k, v = l[0], re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', link, l[2:].strip())
        if k in 'SR': vals.append(f"- **{'Sourced' if k == 'S' else 'Rule of thumb'}:** {v}")
        else: f[k] = v
    if slug not in cap: print('NO EXAMPLE', slug); continue
    missing = [k for k in 'LIWPN' if k not in f]
    if missing or not vals: print('MISSING FIELDS', cur, missing)
    ext, scene, bad, good = cap[slug]; seen.add(slug); assert os.path.exists(f'{R}/{FD}/images/{area}/{slug}.{ext}') or print('NO IMAGE YET', slug) is None
    j = '\n'.join(vals); o += f"\n## {cur}\n\n![{scene}. Bad: {bad}. Good: {good}.](images/{area}/{slug}.{ext})\n\n**Look at:** {f.get('L')}\n\n**What it is:** {f.get('I')}\n\n**When to use it:** {f.get('W')}\n\n**Typical value:**\n\n{j}\n\n**Prompt phrase:**\n\n```text\n{fold(f.get('P'))}\n```\n\n**Neighboring words:** {f.get('N')}\n\n<sub>[Example source](examples/{area.replace('-', '_')}.py)</sub>\n"
for s in cap.keys()-seen: print('NO TEXT', s)
open(f'{R}/{FD}/{area}.md', 'w').write(o)
p = f'{R}/{FD}/sources.md'; rows = {}
if os.path.exists(p):
    for l in open(p):
        m = re.match(r'\| \[(.+?)\]\((\S+)\) \| (.+) \| (\w+) \|$', l)
        if m: rows[(m[1], m[2], m[4])] = [x for x in m[3].split('; ') if not x.startswith(title+': ')]
for k, v in used.items(): rows.setdefault(k, []).append(f"{title}: {', '.join(dict.fromkeys(v))}")
rows = {k: v for k, v in rows.items() if v}
open(p, 'w').write(f"# {'3D' if FD == '3d' else 'Game dev'} sources\n\n**Read** means the page or its source file was opened. **Excerpt** means only a search excerpt was seen, so it still needs a full read.\n\nEvery picture was made for this repo with Blender, Python, and SVG. Many run the real algorithm, such as an actual shadow map. None is a screenshot from another program or site.\n\n| Source | Used for | Checked |\n| --- | --- | --- |\n" + ''.join(f'| [{a}]({b}) | {"; ".join(v)} | {c} |\n' for (a, b, c), v in sorted(rows.items())))
print(area, len(seen), 'terms')
