// Parses every code sample and Mermaid diagram in the .pairs files. Usage: node tools/check-code.cjs [folder]
// Uses esbuild for js, ts, tsx, and css, and the mermaid package for diagrams.
const MER = (() => { try { return require('path').join(require.resolve('mermaid').split('/dist/')[0], 'dist/mermaid.min.js'); } catch { return ''; } })();
const fs = require('fs'), path = require('path'), { transformSync } = require('esbuild'), root = path.join(__dirname, '..'), only = process.argv[2];
const kinds = { js: 'jsx', ts: 'ts', tsx: 'tsx', css: 'css' }, bad = [], dia = []; let n = 0;
for (const d of fs.readdirSync(root)) {
  if (only && d !== only) continue; const dir = path.join(root, d, 'examples'); if (d.startsWith('.') || !fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.pairs'))) for (const b of fs.readFileSync(path.join(dir, f), 'utf8').split(/^# (?=.+\|)/m).slice(1)) {
    const lang = (b.split('\n')[0].match(/\| =(\w+)/) || [])[1]; if (!lang) continue;
    const parts = b.split(/\n---\n/).slice(1).join('\n---\n').split(/\n=====\n/), id = `${d}/${f}: ${b.split('|')[0].trim()}`;
    parts.forEach((c, i) => {
      const w = `${id} (${i ? 'good' : 'bad'})`; n++;
      if (kinds[lang]) try { transformSync(c, { loader: kinds[lang], jsx: 'preserve', logLevel: 'silent', logLimit: 5 }); } catch (e) { bad.push(`${w}: ${e.errors[0].text} in "${e.errors[0].location?.lineText.trim()}"`); }
      if (lang === 'json') try { JSON.parse(c); } catch (e) { bad.push(`${w}: ${e.message}`); }
      if (lang === 'mermaid') dia.push([w, c.trim()]);
    });
  }
}
(async () => {
  if (dia.length && MER) {
    const { chromium } = require('playwright-core'), pre = '/opt/pw-browsers/chromium', br = await chromium.launch(process.env.BROWSER_PATH ? { executablePath: process.env.BROWSER_PATH } : fs.existsSync(pre) ? { executablePath: pre } : { channel: 'chrome' }), pg = await br.newPage();
    await pg.setContent('<div></div>'); await pg.addScriptTag({ path: MER });
    for (const [w, c] of dia) { const e = await pg.evaluate(async c => { try { await mermaid.render('m' + Math.random().toString(36).slice(2), c); } catch (e) { return e.message.split('\n').slice(0, 3).join(' '); } }, c); if (e) bad.push(`${w}: ${e}`); }
    await br.close();
  }
  console.log(...bad.map(b => b + '\n'), `${n} samples, ${dia.length} diagrams${MER ? '' : ' (not checked)'}, ${bad.length} problems`); process.exitCode = bad.length ? 1 : 0;
})();
