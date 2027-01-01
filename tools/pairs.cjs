// Builds terms from <folder>/examples/<area>.pairs: renders the pictures and writes the text into <folder>/<area>.md.
// Usage: node tools/pairs.cjs design/typography [term filter] | node tools/pairs.cjs design/typography --text
// Block format:  # Term | slug | height | ms fps   (the fourth part makes it a looping GIF, see tools/motion/clip.tsx)   then lines  bad: good: scene:  L: I: W: S: R: P: N: V: (V = real sites that show it)  then <style>, HTML, <script>.
// Text format:   # Term | slug | =lang   then the same lines without scene:, then ---, the bad version, =====, the good version. lang is js, ts, tsx, html, css, sql, http, json, bash, mermaid, yaml, text, or md (plain writing).
// Rules scoped to .bad or .good are the only difference. {{bad|good}} in HTML swaps a piece of text.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const root = path.join(__dirname, '..'), [target, filter = ''] = process.argv.slice(2), [folder, area] = target.split('/');
const site = { M: ['MDN', p => `https://developer.mozilla.org/en-US/docs/${p}`], W: ['W3C, WCAG 2.2', p => `https://www.w3.org/WAI/WCAG22/Understanding/${p}.html`], A: ['W3C, ARIA patterns', p => `https://www.w3.org/WAI/ARIA/apg/patterns/${p}/`],
  C: ['W3C CSS', p => `https://drafts.csswg.org/${p}`], K: ['GOV.UK Design System', p => `https://design-system.service.gov.uk/${p}/`], B: ['IBM Carbon', p => `https://carbondesignsystem.com/${p}/`], U: ['US Web Design System', p => `https://designsystem.digital.gov/${p}/`],
  R: ['GitHub Primer', p => `https://primer.style/${p}`], P: ['Shopify Polaris', p => `https://polaris-react.shopify.com/${p}`], G: ['Godot', p => `https://docs.godotengine.org/en/stable/tutorials/${p}.html`], F: ['Google Filament', () => 'https://google.github.io/filament/Filament.md.html'], X: ['', p => p], D: ['', p => p],
  Q: ['IETF', p => `https://www.rfc-editor.org/rfc/${p}.html`], H: ['PostgreSQL', p => `https://www.postgresql.org/docs/current/${p}.html`], O: ['OWASP Cheat Sheets', p => `https://cheatsheetseries.owasp.org/cheatsheets/${p}.html`], J: ['GSAP', p => `https://gsap.com/docs/v3/Plugins/${p}/`], N: ['three.js', p => `https://threejs.org/docs/pages/${p}.html`], Z: ['', p => `https://motionsites.ai/design/${p}`], E: ['Google SRE', p => `https://sre.google/${p}/`], T: ['OpenTelemetry', p => `https://opentelemetry.io/docs/${p}/`] };
const file = path.join(root, folder, 'examples', area + '.pairs'), md = path.join(root, folder, area + '.md'), used = {};
const terms = fs.readFileSync(file, 'utf8').split(/^# (?=.+\|)/m).slice(1).map(b => {
  const lines = b.split('\n'), [name, slug, height, time] = lines.shift().split('|').map(x => x.trim()), t = { name, slug, height: +height || 380, v: [] }; if (/^=/.test(height)) t.lang = height.slice(1); if (time) [t.ms, t.fps = 25] = time.split(' ').map(Number);
  while (lines.length && (t.lang || !lines[0].startsWith('<'))) {
    const l = lines.shift(); if (t.lang && l === '---') break; if (!l.trim()) continue; const m = l.match(/^(bad|good|scene|flags|[LIWSRPNV]): (.*)$/); if (!m) throw new Error(`${slug}: bad line "${l}"`);
    if ('SR'.includes(m[1])) t.v.push([m[1], m[2]]); else t[m[1]] = m[2];
  }
  t.html = lines.join('\n').trim(); if (t.lang) { t.code = t.html.split(/\n=====\n/).map(x => x.replace(/^\n+|\s+$/g, '')); if (t.code.length !== 2) throw new Error(`${slug}: needs one ===== line`); const w = Math.max(...t.code.join('\n').split('\n').map(x => x.length)); if (w > 52 && !/md|mermaid/.test(t.lang)) throw new Error(`${slug}: code is ${w} wide, 52 fits on GitHub`); t.scene = 'x'; t.L ||= ''; }
  const miss = ['bad', 'good', 'scene', ...(t.lang && !/^(design|motion-design|frontend)$/.test(folder) ? [] : ['L']), 'I', 'W', 'P', 'N'].filter(k => !t[k]); if (miss.length || !t.v.length || !t.html) throw new Error(`${slug}: missing ${miss} ${t.v.length ? '' : 'value'}`);
  return t;
});
const link = (s, term) => s.replace(/\[\[(\w):([^|\]]+)\|([^\]]+)\]\]/g, (_, k, p, n) => { const full = site[k][0] ? `${site[k][0]}, ${n}` : n, u = site[k][1](p); const key = `[${full}](${u}) | ${k === 'X' ? 'Excerpt' : 'Read'}`; (used[key] ||= new Set()).add(term); return `[${full}](${u})`; });
const parts = t => {
  const css = (t.html.match(/<style>([\s\S]*?)<\/style>/) || [, ''])[1], js = (t.html.match(/<script>([\s\S]*?)<\/script>/) || [, ''])[1], body = t.html.replace(/<style>[\s\S]*?<\/style>|<script>[\s\S]*?<\/script>/g, '').trim(), pick = i => body.replace(/\{\{([\s\S]*?)\|([\s\S]*?)\}\}/g, (_, a, b) => i ? b : a);
  return { css, js, pick };
};
const page = t => {
  const { css, js, pick } = parts(t);
  const cell = (v, i) => `<div><div class="pair-label is-${v}"><b>${v === 'bad' ? '✕ Bad' : '✓ Good'}</b><span>${t[v]}</span></div><div class="pair-panel ${v}" style="height:${t.height}px">${pick(i)}</div></div>`;
  return `<!doctype html><html lang="en"><meta charset="utf-8"><base href="file://${root}/${folder}/examples/"><link rel="stylesheet" href="file://${root}/tools/pair.css"><link rel="stylesheet" href="file://${root}/tools/kit.css"><style>${css}</style><pair-sheet>${cell('bad', 0)}${cell('good', 1)}</pair-sheet><script src="file://${root}/tools/actors.js"></script><script>const each=f=>document.querySelectorAll('.pair-panel').forEach((p,i)=>f(p,!!i));${js}</script></html>`.replace(/photos\//g, `file://${root}/design/examples/photos/`);
};
async function render(list) {
  const { chromium } = require('playwright-core'), pre = '/opt/pw-browsers/chromium', cache = path.join(root, '.cache/pairs'); fs.mkdirSync(cache, { recursive: true });
  const browser = await chromium.launch(Object.assign({ args: ['--allow-file-access-from-files'] }, process.env.BROWSER_PATH ? { executablePath: process.env.BROWSER_PATH } : fs.existsSync(pre) ? { executablePath: pre } : { channel: 'chrome' })), q = [...list];
  await Promise.all([0, 1, 2, 3].map(async () => {
    const pg = await browser.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 }); let cur; pg.on('pageerror', e => { console.error(cur, e.message); process.exitCode = 1; });
    while (q.length) {
      const t = q.shift(), f = path.join(cache, `${area}-${t.slug}.html`), out = path.join(root, folder, 'images', area, t.slug + '.png'); cur = t.slug; const html = page(t); if (filter === '' && fs.existsSync(out) && fs.existsSync(f + '.ok') && fs.readFileSync(f + '.ok', 'utf8') === html) continue; // unchanged since its last clean render
      fs.writeFileSync(f, html); fs.mkdirSync(path.dirname(out), { recursive: true });
      await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready);
      // Trim empty space under the content: both panels get the height the taller one needs.
      if (!/nofit/.test(t.flags || '')) await pg.evaluate(() => { const P = [...document.querySelectorAll('.pair-panel')], H = P[0].clientHeight; let m = 0; P.forEach(p => { const top = p.getBoundingClientRect().top; p.querySelectorAll('*').forEach(e => { if (/^(STYLE|SCRIPT|DEFS|CLIPPATH|BR)$/i.test(e.tagName)) return; const c = getComputedStyle(e), r = e.getBoundingClientRect(), leaf = !e.children.length || [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()), box = c.backgroundColor !== 'rgba(0, 0, 0, 0)' || c.backgroundImage !== 'none' || c.boxShadow !== 'none' || parseFloat(c.borderBottomWidth); if (c.visibility === 'hidden' || !r.width) return; const big = r.height > H * .93 && r.width > p.clientWidth * .93; if ((big && !leaf) || (!leaf && !box && e.tagName !== 'IMG')) return; let b = r.bottom; if (big && !e.childNodes.length) return; if (big || (leaf && !box && e.childNodes.length)) { const g = document.createRange(); g.selectNodeContents(e); b = g.getBoundingClientRect().bottom; } m = Math.max(m, b - top); }); }); const h = Math.ceil(m + 28); if (m && h < H - 14) { P.forEach(p => p.style.height = h + 'px'); const n = Math.max(...P.map(p => p.scrollHeight)); if (n > h && n < H) P.forEach(p => p.style.height = n + 2 + 'px'); } });
      const bad = await pg.evaluate(clip => { const o = []; document.querySelectorAll('.pair-label').forEach(p => p.scrollWidth > p.clientWidth + 1 && o.push('caption too long')); if (!clip) document.querySelectorAll('.pair-panel').forEach((p, i) => (p.scrollHeight > p.clientHeight + 1 || p.scrollWidth > p.clientWidth + 1) && o.push(`${i ? 'good' : 'bad'} overflows ${p.scrollWidth}x${p.scrollHeight}`)); document.querySelectorAll('img').forEach(i => i.naturalWidth || o.push('image missing ' + i.src)); const [a, b] = document.querySelectorAll('.pair-panel'); if (a.innerHTML === b.innerHTML && !document.querySelector('canvas') && ![...document.styleSheets].some(s => !s.href && [...s.cssRules].some(r => /\.(bad|good)/.test(r.cssText)))) o.push('no difference'); return o; }, /clip/.test(t.flags || ''));
      if (bad.length) { console.error(`${t.slug}: ${bad.join(', ')}`); process.exitCode = 1; } else fs.writeFileSync(f + '.ok', html);
      await pg.locator('pair-sheet').screenshot({ path: out });
      if (fs.statSync(out).size > 3e5) execFileSync('convert', [out, '-dither', 'None', '-colors', '256', 'PNG8:' + out]);
    }
  }));
  await browser.close();
}
(async () => {
  if (filter !== '--text') {
    const want = terms.filter(t => !t.lang && filter.split(',').some(f => t.slug.includes(f))), clips = want.filter(t => t.ms), stills = want.filter(t => !t.ms);
    if (stills.length) await render(stills);
    if (clips.length) await require('./clips.cjs')(clips.map(t => { const { css, js, pick } = parts(t); return { slug: t.slug, css, js, bodies: [pick(0), pick(1)], bad: t.bad, good: t.good, height: t.height, ms: t.ms, fps: t.fps }; }), { area, outDir: path.join(root, folder, 'images', area), force: filter !== '' });
  }
  const wrap = (t, c) => t.lang === 'md' ? hard(c) : `\`\`\`${t.lang}\n${c}\n\`\`\``;
  // Long prompts would scroll sideways on GitHub, and single line breaks would collapse
  const fold = x => x.split(' ').reduce((l, w) => (l.at(-1) + ' ' + w).length > 92 ? [...l, w] : [...l.slice(0, -1), (l.at(-1) + ' ' + w).trim()], ['']).filter(Boolean).join('\n');
  const block = l => !l || /^([|>#]|- |\d+\. |---)/.test(l), hard = x => x.split('\n').map((l, i, a) => block(l) || block(a[i + 1]) ? l : l + '<br>').join('\n');
  const shown = t => t.lang ? `<table>\n<tr><th width="50%">✕ Bad: ${t.bad}</th><th width="50%">✓ Good: ${t.good}</th></tr>\n<tr><td valign="top">\n\n${wrap(t, t.code[0])}\n\n</td><td valign="top">\n\n${wrap(t, t.code[1])}\n\n</td></tr>\n</table>` : `![${t.scene}. Bad: ${t.bad.replace(/<[^>]+>/g, '')}. Good: ${t.good.replace(/<[^>]+>/g, '')}.](images/${area}/${t.slug}.${t.ms ? 'gif' : 'png'})`;
  const text = terms.map(t => `## ${t.name}\n\n${shown(t)}\n\n${t.L ? `**Look at:** ${link(t.L, t.name)}\n\n` : ''}**What it is:** ${link(t.I, t.name)}\n\n**When to use it:** ${link(t.W, t.name)}\n\n**Typical value:**\n\n${t.v.map(([k, v]) => `- **${k === 'S' ? 'Sourced' : 'Rule of thumb'}:** ${link(v, t.name)}`).join('\n')}\n\n**Prompt phrase:**\n\n\`\`\`text\n${fold(t.P)}\n\`\`\`\n\n**Neighboring words:** ${link(t.N, t.name)}\n\n${t.V ? `**See it on a real site:** ${link(t.V, t.name)}\n\n` : ''}<sub>[Example source](examples/${area}.pairs)</sub>\n`).join('\n');
  const A = '<!-- pairs:start -->', Z = '<!-- pairs:end -->'; let s = fs.readFileSync(md, 'utf8').replace(/No terms written yet\.\n/, '').replace(/^<!-- status: \w+ -->/, '<!-- status: done -->');
  s = s.includes(A) ? s.slice(0, s.indexOf(A)) + s.slice(s.indexOf(Z) + Z.length).replace(/^\n/, '') : s; fs.writeFileSync(md, `${s.trimEnd()}\n\n${A}\n${text}${Z}\n`);
  // sources.md: rows from pairs files live in their own marked block per area, so hand-written rows stay untouched.
  const sf = path.join(root, folder, 'sources.md'), a = `<!-- ${area}:start -->`, z = `<!-- ${area}:end -->`; let src = fs.readFileSync(sf, 'utf8').replace(/None recorded yet\.\n/, '');
  if (src.includes(a)) src = src.slice(0, src.indexOf(a)).trimEnd() + '\n' + src.slice(src.indexOf(z) + z.length);
  const title = s.match(/^# (.+)$/m)[1], rows = Object.entries(used).sort().map(([k, v]) => { const [l, r] = k.split(' | '); return `| ${l} | ${[...v].join(', ')} | ${r} |`; });
  if (rows.length) src = `${src.trimEnd()}\n\n${a}\n\n## ${title}\n\n| Source | Used for | Checked |\n| --- | --- | --- |\n${rows.join('\n')}\n\n${z}\n`; fs.writeFileSync(sf, src);
  console.log(area, terms.length, 'terms from pairs');
})();
