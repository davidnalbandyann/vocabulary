import {defineExample, mix, type Variant} from '../../../tools/motion/pair';

const W = 476, H = 340, CUT = 1500;
// The moon is identical in both. Only where the cup is framed changes.
const moon = {x: 262, y: 150, r: 92};
const cup = {bad: {x: 118, y: 236, r: 60}, good: moon};
const Moon = () => (
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
    <rect width={W} height={H} fill="#0c1430" />{Array.from({length: 34}, (_, i) => <circle key={i} cx={(i * 137) % W} cy={(i * 83) % 236} r={1 + (i % 3) * 0.5} fill="#aab6df" />)}
    <circle cx={moon.x} cy={moon.y} r={moon.r + 16} fill="#1b2650" /><circle cx={moon.x} cy={moon.y} r={moon.r} fill="#f1e6cb" />
    {[[-34, -30, 19], [28, -46, 11], [36, 14, 23], [-22, 36, 14], [-58, 14, 8], [8, -6, 8], [8, 62, 9]].map(([x, y, r]) => <circle key={x} cx={moon.x + x} cy={moon.y + y} r={r} fill="#d9caa6" />)}
    <path d="M0 286l60-34 52 22 70-40 82 44 74-28 66 30 72-20v80H0z" fill="#050914" />
  </svg>
);
const Cup = ({v}: {v: Variant}) => {
  const c = cup[v], k = c.r / 92;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
      <rect width={W} height={H} fill="#b9713f" />{[0, 1, 2, 3, 4].map((i) => <g key={i}><rect y={i * 70 + 66} width={W} height="4" fill="#8f5029" /><path d={`M0 ${i * 70 + 30}q120-14 240 0t240 0`} stroke="#a7622f" strokeWidth="3" fill="none" /></g>)}
      <g transform={`translate(${c.x} ${c.y}) scale(${k})`}>
        <circle r="136" cx="6" cy="10" fill="#7c4322" /><circle r="134" fill="#e9eef0" /><circle r="118" fill="#d8e0e3" />
        <rect x="84" y="-15" width="56" height="30" rx="15" fill="#fff" transform="rotate(28)" /><circle r="92" fill="#fff" /><circle r="82" fill="#6b3a1e" />
        <path d="M0 62C-52 28-62-8-40-28c16-14 34-6 40 8 6-14 24-22 40-8 22 20 12 56-40 90z" fill="#f4dfbf" /><path d="M0 40C-30 18-36-2-24-12c10-8 20-2 24 6 4-8 14-14 24-6 12 10 6 30-24 52z" fill="#a8693c" />
      </g>
    </svg>
  );
};
export default defineExample({
  bad: 'Plain cut: your eye has to hunt for the cup',
  good: 'Graphic match: the moon becomes the cup',
  height: H, duration: 3000,
  Scene: ({variant, t}) => {
    const local = t < CUT ? t : t - CUT, s = mix(1, 1.06, local / CUT); // the same slow push on both shots
    return <div style={{transform: `scale(${s})`, transformOrigin: `${moon.x}px ${moon.y}px`}}>{t < CUT ? <Moon /> : <Cup v={variant} />}</div>;
  },
});
