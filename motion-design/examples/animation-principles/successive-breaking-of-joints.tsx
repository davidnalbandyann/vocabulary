import {defineExample, type Variant} from '../../../tools/motion/pair';

// Every joint bends by the same amount in both versions. Only the delay between joints changes.
const N = 16, SEG = 11.5, PERIOD = 1800, LAG = {bad: 0, good: 62}; // ms per joint
const tail = (v: Variant, t: number) => {
  let x = 262, y = 252, a = -8;
  const pts = [[x, y]];
  for (let i = 0; i < N; i++) {
    a += 1.5 + 9.5 * Math.sin(((t - i * LAG[v]) / PERIOD) * 2 * Math.PI) * (0.55 + i / N);
    x += SEG * Math.cos((a * Math.PI) / 180);
    y += SEG * Math.sin((a * Math.PI) / 180);
    pts.push([x, y]);
  }
  return pts;
};
export default defineExample({
  bad: 'Every joint bends at once: a stiff wiper',
  good: 'Each joint bends 62 ms after the one before',
  height: 372, duration: PERIOD * 2,
  Scene: ({variant, t}) => {
    const p = tail(variant, t);
    return (
      <svg width="476" height="372" viewBox="0 0 476 372" style={{display: 'block'}}>
        <rect width="476" height="372" fill="#172347" />
        <circle cx="352" cy="86" r="42" fill="#fbe7b2" />
        {[[52, 48], [118, 92], [206, 36], [258, 112], [430, 52], [64, 150], [420, 170]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2" fill="#c7d0ee" />)}
        <path d="M0 214h54v-34h46v52h40v-22h62v40h70v-58h44v36h58v-26h48v20h54v90H0z" fill="#22335f" />
        {[[66, 196], [82, 196], [158, 224], [284, 206], [300, 206], [392, 208], [440, 212]].map(([x, y]) => <rect key={x} x={x} y={y} width="7" height="10" fill="#f6c667" />)}
        <rect y="286" width="476" height="86" fill="#8a4b32" /><rect y="286" width="476" height="9" fill="#b2694a" />
        {/* cat, seen from behind */}
        <path d="M128 290c-12-66 10-112 46-124-14-14-20-32-17-52 1-9 2-22 4-29 8 4 17 11 23 18 9-3 21-3 30 0 6-7 15-14 23-18 2 7 3 20 4 29 3 20-3 38-17 52 40 14 60 62 46 124z" fill="#0b0f1f" />
        <polyline points={p.map((q) => q.join(',')).join(' ')} fill="none" stroke="#0b0f1f" strokeWidth="25" strokeLinecap="round" strokeLinejoin="round" />
        <polyline points={p.map((q) => q.join(',')).join(' ')} fill="none" stroke="#f7a072" strokeWidth="2.5" />
        {p.filter((_, i) => i % 4 === 0).map(([x, y], i) => <circle key={i} cx={x} cy={y} r="5" fill="#f7a072" />)}
      </svg>
    );
  },
});
