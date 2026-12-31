import {defineExample, type Variant} from '../../../tools/motion/pair';

// Craig Reynolds' three rules: separation, alignment, cohesion.
// Both versions share the same birds, start positions, speed limit, and roaming target. "bad" ignores the rules.
const W = 476, H = 330, N = 210, STEPS = 86, DT = 40;
const simulate = (v: Variant) => {
  let s = 11; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const b = Array.from({length: N}, () => { const a = R() * 6.28; return {x: 20 + R() * 436, y: 14 + R() * 220, vx: Math.cos(a) * 3, vy: Math.sin(a) * 3, w: R() * 6.28}; });
  const out: number[][] = [];
  for (let k = 0; k < STEPS; k++) {
    const gx = 238 + 150 * Math.sin(k * 0.05 + 0.6), gy = 118 + 66 * Math.sin(k * 0.083);
    const acc = b.map((p, i) => {
      if (v === 'bad') { p.w += Math.sin(i * 7.3 + k * 0.21) * 0.32; return [Math.cos(p.w) * 0.4 + (238 - p.x) * 0.0012, Math.sin(p.w) * 0.4 + (118 - p.y) * 0.003]; }
      let n = 0, ax = 0, ay = 0, cx = 0, cy = 0, sx = 0, sy = 0;
      for (const q of b) {
        const dx = q.x - p.x, dy = q.y - p.y, d2 = dx * dx + dy * dy;
        if (q === p || d2 > 2600) continue;
        n++; ax += q.vx; ay += q.vy; cx += dx; cy += dy;
        if (d2 < 260) { sx -= dx / (d2 + 2); sy -= dy / (d2 + 2); }
      }
      const g = [(gx - p.x) * 0.0016, (gy - p.y) * 0.005];
      return n ? [g[0] + (ax / n - p.vx) * 0.16 + (cx / n) * 0.004 + sx * 2.4, g[1] + (ay / n - p.vy) * 0.16 + (cy / n) * 0.004 + sy * 2.4] : g;
    });
    b.forEach((p, i) => {
      p.vx += acc[i][0]; p.vy += acc[i][1];
      const m = Math.hypot(p.vx, p.vy), c = Math.min(6, Math.max(3, m)) / m;
      p.vx *= c; p.vy *= c; p.x += p.vx; p.y += p.vy;
    });
    out.push(b.flatMap((p) => [p.x, p.y, p.vx, p.vy]));
  }
  return out;
};
const sim = {bad: simulate('bad'), good: simulate('good')};
export default defineExample({
  bad: 'Every bird steers alone: noise',
  good: 'Flocking: each bird follows its neighbors',
  height: H, duration: STEPS * DT, fps: 25,
  Scene: ({variant, t}) => {
    const f = sim[variant][Math.min(STEPS - 1, Math.round(t / DT))];
    let d = '';
    for (let i = 0; i < f.length; i += 4) {
      const [x, y, vx, vy] = f.slice(i, i + 4), m = Math.hypot(vx, vy), c = vx / m, s = vy / m, w = 1.4 + 2.2 * Math.abs(Math.sin(t / 90 + i));
      d += `M${(x - c * 4 - s * w).toFixed(1)} ${(y - s * 4 + c * w).toFixed(1)}L${(x + c * 3).toFixed(1)} ${(y + s * 3).toFixed(1)}L${(x - c * 4 + s * w).toFixed(1)} ${(y - s * 4 - c * w).toFixed(1)}`;
    }
    return (
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{display: 'block'}}>
        <rect width={W} height={H} fill="#f6a66a" /><rect width={W} height="86" fill="#e98a62" /><rect width={W} height="40" fill="#d9745f" /><circle cx="342" cy="226" r="34" fill="#ffe9bf" />
        <path d={d} fill="none" stroke="#2a1420" strokeWidth="1.9" strokeLinejoin="round" />
        <rect y="258" width={W} height="72" fill="#7c4256" /><path d="M300 272h84M314 284h58M326 296h36" stroke="#ffcf9a" strokeWidth="4" />
        <path d="M0 262h210v7H0zM18 262v60h7v-60zM62 262v60h7v-60zM106 262v60h7v-60zM150 262v60h7v-60zM194 262v60h7v-60zM60 262v-34l36-20 36 20v34zM88 208v-16h16v16z" fill="#2a1420" /><path d="M78 236h12v14H78zM102 236h12v14h-12z" fill="#ffcf9a" />
      </svg>
    );
  },
});
