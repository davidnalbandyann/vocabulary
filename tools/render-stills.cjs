// Renders <folder>/examples/<area>/<term>.html to <folder>/images/<area>/<term>.png at 2x.
// Usage: npm run render:stills [-- filter]
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright-core');
const root = path.join(__dirname, '..');
const filter = process.argv[2] || '';
const preinstalled = '/opt/pw-browsers/chromium';
const launch = process.env.BROWSER_PATH ? { executablePath: process.env.BROWSER_PATH }
  : fs.existsSync(preinstalled) ? { executablePath: preinstalled } : { channel: 'chrome' };
const files = ['design', 'frontend', 'motion-design', 'video-content'].flatMap(f => {
  const dir = path.join(root, f, 'examples');
  return fs.existsSync(dir) ? fs.readdirSync(dir, { recursive: true }).filter(x => x.endsWith('.html')).map(x => path.join(dir, x)) : [];
}).filter(f => f.includes(filter));
(async () => {
  const browser = await chromium.launch(launch);
  const page = await browser.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 });
  page.on('pageerror', e => { console.error(e); process.exitCode = 1; });
  for (const f of files) {
    const out = f.replace(`${path.sep}examples${path.sep}`, `${path.sep}images${path.sep}`).replace(/html$/, 'png');
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await page.goto('file://' + f);
    await page.evaluate(() => document.fonts.ready);
    // Content that overflows its panel is almost always a mistake; examples opt out with allow-clip.
    const clipped = await page.evaluate(() => document.querySelector('pair-sheet').hasAttribute('allow-clip') ? [] :
      [...document.querySelectorAll('.pair-panel, .pair-label')].filter(p => p.scrollHeight > p.clientHeight + 1 || p.scrollWidth > p.clientWidth + 1).map(p => p.className));
    if (clipped.length) { console.error(`CLIPPED ${f}: ${clipped}`); process.exitCode = 1; }
    await page.locator('pair-sheet').screenshot({ path: out });
    // Heavy textures: reduce to a 256-color palette (needs ImageMagick).
    if (fs.statSync(out).size > 8e5) execFileSync('convert', [out, '-dither', 'None', '-colors', '256', 'PNG8:' + out]);
    console.log(path.relative(root, out), Math.round(fs.statSync(out).size / 1024) + ' KB');
  }
  await browser.close();
})();
