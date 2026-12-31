import {defineExample} from '../../../tools/motion/pair';

// Footage at 25 fps: each frame lasts 40 ms. A 180° shutter stays open for half of it, 20 ms.
const FRAME = 40, OPEN = {bad: 0, good: 20}, SAMPLES = 18, W = 476;
const Wheel = ({x, r}: {x: number; r: number}) => (
  <g transform={`translate(${x} 232) rotate(${r})`}><circle r="25" fill="#15161b" /><circle r="15" fill="#d9dce4" />{[0, 72, 144, 216, 288].map((a) => <rect key={a} x="-2.5" y="-15" width="5" height="15" fill="#4b5060" transform={`rotate(${a})`} />)}</g>
);
const World = ({t, o}: {t: number; o: number}) => {
  const x = -230 + (t - 150) * 1.15; // px per ms
  return (
    <svg width={W} height="300" viewBox="0 0 476 300" style={{position: 'absolute', inset: 0, opacity: o}}>
      <rect width="476" height="300" fill="#f3b27a" /><circle cx="372" cy="70" r="30" fill="#fff0c9" />
      <path d="M0 150l70-46 60 34 84-62 96 70 60-30 106 52v60H0z" fill="#c9694a" /><path d="M0 184l110-28 130 22 120-24 116 30v40H0z" fill="#8e3b41" />
      <rect y="206" width="476" height="94" fill="#3a3340" />{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={18 + i * 100} y="276" width="52" height="5" fill="#f4dcb8" />)}
      <g transform={`translate(${x} 0)`}>
        <path d="M4 226c-4-24 8-38 34-41l28-5c20-23 40-33 72-33 30 0 45 10 63 32l36 7c17 4 23 16 21 40z" fill="#1669c9" />
        <path d="M80 180c13-14 27-20 46-20v20zM133 160c20 0 34 6 45 20h-45z" fill="#cfe6f7" /><path d="M4 206h254" stroke="#fff" strokeWidth="7" />
        <circle cx="126" cy="203" r="15" fill="#fff" /><text x="126" y="210" fontSize="20" fontWeight="800" textAnchor="middle" fill="#1669c9">7</text>
        <Wheel x={56} r={x * 2.2} /><Wheel x={208} r={x * 2.2} />
      </g>
    </svg>
  );
};
export default defineExample({
  bad: '0° shutter: sharp frames that stutter',
  good: '180° shutter: frames carry blur',
  height: 300, duration: 1000, passes: [1, 1, 0.125],
  Scene: ({variant, t}) => {
    const f = Math.floor((t + 0.01) / FRAME) * FRAME, n = SAMPLES;
    // Stacking layer i at opacity 1/(i+1) averages all samples. At 0° every sample is the same instant.
    return <>{Array.from({length: n}, (_, i) => <World key={i} t={f + (OPEN[variant] * i) / n} o={1 / (i + 1)} />)}</>;
  },
});
