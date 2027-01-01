// Renders motion terms ({slug, css, bodies, js, bad, good, height, ms, fps}) to looping GIFs with Remotion. Used by pairs.cjs.
const fs = require('fs'), os = require('os'), path = require('path');
const { execFile, execFileSync } = require('child_process'), run = require('util').promisify(execFile);
// Remotion prints a container memory notice on every start; it isn't about this project.
const warn = console.warn, log = console.log, noise = x => /memory|Docker/i.test(String(x)); console.warn = (...a) => noise(a[0]) || warn(...a); console.log = (...a) => noise(a[0]) || log(...a);
const root = path.join(__dirname, '..');
module.exports = async (list, { area, outDir, force }) => {
  const cache = path.join(root, '.cache/clips'); fs.mkdirSync(cache, { recursive: true });
  const todo = list.filter(c => force || !fs.existsSync(path.join(outDir, c.slug + '.gif')) || !fs.existsSync(path.join(cache, `${area}-${c.slug}`)) || fs.readFileSync(path.join(cache, `${area}-${c.slug}`), 'utf8') !== JSON.stringify(c));
  if (!todo.length) return;
  const { bundle } = require('@remotion/bundler'), { selectComposition, renderFrames, openBrowser } = require('@remotion/renderer');
  const shell = '/opt/pw-browsers/chromium_headless_shell', browserExecutable = process.env.BROWSER_PATH || (fs.existsSync(shell) ? shell : null);
  const serveUrl = await bundle({ entryPoint: path.join(__dirname, 'motion/clips.tsx'), publicDir: path.join(root, 'design/examples') });
  fs.mkdirSync(outDir, { recursive: true });
  await Promise.all([0, 1].map(async () => {
    const puppeteerInstance = await openBrowser('chrome', { browserExecutable, chromeMode: 'headless-shell' }), o = { serveUrl, browserExecutable, puppeteerInstance, chromeMode: 'headless-shell', logLevel: 'error' };
    while (todo.length) {
      const c = todo.shift(), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'clip-')), out = path.join(outDir, c.slug + '.gif');
      try {
        const composition = await selectComposition({ ...o, id: 'clip', inputProps: c });
        await renderFrames({ ...o, composition, inputProps: c, outputDir: dir, imageFormat: 'png', onStart() {}, onFrameUpdate() {}, concurrency: 2 });
        const files = fs.readdirSync(dir).sort().map(f => path.join(dir, f)), h = c.height; let differs = false, moves = false;
        for (const f of [0.3, 0.5, 0.75, 0.15, 0.4, 0.43, 0.6, 0.9].map(x => files[Math.floor(x * files.length)])) {
          const crop = x => execFileSync('convert', [f, '-crop', `476x${h}+${x}+50`, '+repage', '-scale', '25%', 'gray:-']), a = crop(16), b = crop(508);
          if (a.some((v, i) => Math.abs(v - b[i]) > 24)) differs = true;
          const z = execFileSync('convert', [files[0], '-crop', `984x${h}+16+50`, '+repage', '-scale', '25%', 'gray:-']), y = execFileSync('convert', [f, '-crop', `984x${h}+16+50`, '+repage', '-scale', '25%', 'gray:-']); if (z.some((v, i) => Math.abs(v - y[i]) > 24)) moves = true;
        }
        const gif = colors => run('ffmpeg', ['-y', '-v', 'error', '-framerate', String(c.fps), '-pattern_type', 'glob', '-i', path.join(dir, '*.png'), '-filter_complex', `[0]split[a][b];[a]palettegen=stats_mode=full:max_colors=${colors}[p];[b][p]paletteuse=dither=none:diff_mode=rectangle`, '-loop', '0', out]);
        for (const n of [256, 96, 40]) { await gif(n); if (fs.statSync(out).size < 1.95e6) break; } // fewer colors only when a GIF would be too large
        const kb = Math.round(fs.statSync(out).size / 1024), bad = [!differs && 'no difference', !moves && 'nothing moves', kb >= 1950 && `too large: ${kb} KB`].filter(Boolean);
        if (bad.length) { console.error(`${c.slug}: ${bad.join(', ')}`); process.exitCode = 1; } else fs.writeFileSync(path.join(cache, `${area}-${c.slug}`), JSON.stringify(c));
      } catch (e) { console.error(`${c.slug}: ${e.message.split('\n')[0]}`); process.exitCode = 1; }
      fs.rmSync(dir, { recursive: true });
    }
    await puppeteerInstance.close({ silent: true });
  }));
};
