// Renders each example .tsx to a looping GIF beside its Markdown file, and fails if one reaches 2 MB.
// Usage: npm run render:motion [-- filter filter ...]
const fs = require('fs'), os = require('os'), path = require('path');
const { execFileSync } = require('child_process');
const { bundle } = require('@remotion/bundler');
const { getCompositions, renderFrames } = require('@remotion/renderer');
const root = path.join(__dirname, '..');
const filters = process.argv.slice(2).map(f => f.replace(/\//g, '--'));
const PARALLEL = 2; // examples at once; each uses half the cores
const shell = '/opt/pw-browsers/chromium_headless_shell';
const browserExecutable = process.env.BROWSER_PATH || (fs.existsSync(shell) ? shell : null);
(async () => {
  const serveUrl = await bundle({ entryPoint: path.join(__dirname, 'motion/index.tsx') });
  const comps = (await getCompositions(serveUrl, { browserExecutable, chromeMode: 'headless-shell' })).filter(c => !filters.length || filters.some(f => c.id.includes(f)));
  const render = async composition => {
    const [folder, ...rest] = composition.id.split('--');
    const out = path.join(root, folder, 'images', ...rest) + '.gif';
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'vocab-'));
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await renderFrames({ composition, serveUrl, browserExecutable, outputDir: dir, imageFormat: 'png', inputProps: {}, onStart() {}, onFrameUpdate() {}, concurrency: Math.max(1, Math.floor(os.cpus().length / PARALLEL)), logLevel: 'error' });
    const input = ['-y', '-v', 'error', '-framerate', String(composition.fps), '-pattern_type', 'glob', '-i', path.join(dir, '*.png')];
    execFileSync('ffmpeg', [...input, '-filter_complex', '[0]split[a][b];[a]palettegen=stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', '-loop', '0', out]);
    fs.rmSync(dir, { recursive: true });
    const kb = Math.round(fs.statSync(out).size / 1024);
    console.log(path.relative(root, out), `${composition.durationInFrames} frames`, kb + ' KB');
    if (fs.statSync(out).size >= 2e6) { console.error('TOO LARGE: ' + out); process.exitCode = 1; }
  };
  await Promise.all(Array.from({ length: PARALLEL }, async () => { while (comps.length) await render(comps.shift()); }));
})().catch(e => { console.error(e); process.exit(1); });
