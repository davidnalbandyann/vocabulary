import {defineExample, type Variant} from '../../../tools/motion/pair';

// One smooth random landscape. "bad" pushes particles straight down its slopes, so they pile up in the dips.
// "good" turns the same push by 90 degrees (the curl), so they circle the hills forever and never pile up.
const W = 476, H = 400, N = 420, STEPS = 84, DT = 40, TRAIL = 22;
let s = 3; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
const waves = Array.from({length: 22}, (_, i) => { const a = R() * 6.28, l = i < 12 ? 150 + R() * 170 : 62 + R() * 60; return {x: (Math.cos(a) * 6.28) / l, y: (Math.sin(a) * 6.28) / l, p: R() * 6.28, d: (R() - 0.5) * 0.03, a: l * (i < 12 ? 0.115 : 0.07)}; });
const slope = (x: number, y: number, k: number) => { let gx = 0, gy = 0; for (const w of waves) { const c = w.a * Math.cos(w.x * x + w.y * y + w.p + w.d * k); gx += c * w.x; gy += c * w.y; } return [gx, gy]; };
const seeds = Array.from({length: N}, () => [R() * (W + 120) - 60, R() * (H + 120) - 60]);
const run = (v: Variant) => seeds.map(([x, y]) => {
  const path = [[x, y]];
  for (let k = 0; k < STEPS + TRAIL; k++) { const [gx, gy] = slope(x, y, k); if (v === 'good') { x += gy * 1.15; y -= gx * 1.15; } else { x -= gx * 1.15; y -= gy * 1.15; } path.push([x, y]); }
  return path;
});
const paths = {bad: run('bad'), good: run('good')};
const colors = ['#f7d9b0', '#f08a5d', '#c84b6b', '#7d5ba6'];
export default defineExample({
  bad: 'Raw noise: smoke drains into a few dots',
  good: 'Curl noise: smoke swirls and never clumps',
  height: H, duration: STEPS * DT, fps: 25,
  Scene: ({variant, t}) => {
    const k = Math.min(STEPS - 1, Math.round(t / DT));
    return (
      <div style={{position: 'absolute', inset: 0, background: '#17121f'}}>
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{display: 'block'}}>
          {colors.map((c, j) => <path key={c} fill="none" stroke={c} strokeWidth="1.8" strokeLinecap="round" d={paths[variant].filter((_, i) => i % 4 === j).map((p) => 'M' + p.slice(k, k + TRAIL).map((q) => `${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join('L')).join('')} />)}
          {colors.map((c, j) => <path key={c} fill="none" stroke={c} strokeWidth="5.5" strokeLinecap="round" d={paths[variant].filter((_, i) => i % 4 === j).map((p) => `M${p[k + TRAIL - 1][0].toFixed(1)} ${p[k + TRAIL - 1][1].toFixed(1)}h.01`).join('')} />)}
        </svg>
        <div style={{position: 'absolute', left: 28, bottom: 24, background: '#17121f', padding: '12px 18px 14px', color: '#fbeedd'}}><div style={{font: '500 38px/40px "Newsreader Variable"', letterSpacing: '-0.02em'}}>Vetiver No. 9</div><div style={{fontSize: 15, marginTop: 4}}>Incense, 40 sticks, slow burning</div></div>
      </div>
    );
  },
});
