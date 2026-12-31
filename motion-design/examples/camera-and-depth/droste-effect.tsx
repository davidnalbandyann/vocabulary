import {defineExample, type Variant} from '../../../tools/motion/pair';

// The painting on the wall has the same shape as the frame, at K of its size.
// Zooming by exactly 1/K lands on a picture identical to the first one, so the loop has no seam.
const W = 476, H = 380, K = 0.26, X = 252, Y = 56, LOOP = 3600;
const Room = ({v, depth}: {v: Variant; depth: number}) => (
  <g>
    <rect width={W} height={H} fill="#24504e" /><path d="M0 0h476v18H0z" fill="#183a39" /><rect y="286" width={W} height="94" fill="#b06b3c" /><path d="M0 312h476M0 344h476" stroke="#8f5029" strokeWidth="3" /><rect y="276" width={W} height="12" fill="#efe0c0" />
    <ellipse cx="238" cy="344" rx="214" ry="26" fill="#d9a441" /><ellipse cx="238" cy="344" rx="180" ry="18" fill="#c0482f" />
    <rect x="42" y="50" width="112" height="146" fill="#f6d58a" stroke="#efe0c0" strokeWidth="9" /><circle cx="120" cy="92" r="17" fill="#fff6dc" /><path d="M42 160l34-30 30 22 24-14 24 22v36H42z" fill="#d9774a" /><path d="M98 50v146M42 122h112" stroke="#efe0c0" strokeWidth="6" />
    <rect x={X - 10} y={Y - 10} width={W * K + 20} height={H * K + 20} fill="#d9a441" /><rect x={X - 3} y={Y - 3} width={W * K + 6} height={H * K + 6} fill="#5a3418" />
    <g transform={`translate(${X} ${Y}) scale(${K})`}>
      {v === 'good' ? (depth > 0 ? <Room v={v} depth={depth - 1} /> : <rect width={W} height={H} fill="#24504e" />)
        : <><rect width={W} height={H} fill="#8fb7c9" /><circle cx="350" cy="96" r="42" fill="#fff4d2" /><path d="M0 250l120-110 100 90 90-60 166 110v100H0z" fill="#5c8a57" /><path d="M0 320q120-50 240 0t236 0v60H0z" fill="#2f6f9e" /></>}
    </g>
    <path d="M206 244c0-24 14-34 34-34h128c20 0 34 10 34 34v72H206z" fill="#c0482f" /><path d="M190 258c0-12 26-12 28 0v30h172v-30c2-12 28-12 28 0v66H190z" fill="#a33a26" /><path d="M202 324v16M406 324v16" stroke="#3b1d12" strokeWidth="9" />
    <path d="M322 288c-4-22 4-34 18-36l-2-16 10 8h10l10-8-2 20c10 6 12 18 8 32z" fill="#1c1a20" /><path d="M370 286q24 4 20-18" stroke="#1c1a20" strokeWidth="7" fill="none" strokeLinecap="round" /><circle cx="348" cy="252" r="2" fill="#f6d58a" /><circle cx="358" cy="252" r="2" fill="#f6d58a" />
    <path d="M440 330V170" stroke="#3b1d12" strokeWidth="6" /><path d="M418 172l10-44h24l10 44z" fill="#f6d58a" /><ellipse cx="440" cy="332" rx="20" ry="5" fill="#3b1d12" />
    <path d="M58 330l-8-48h56l-8 48z" fill="#efe0c0" /><path d="M76 284c-6-40-40-40-46-60 30-2 44 20 48 40 0-34 14-60 44-64 2 34-22 44-38 84z" fill="#7fae6a" />
  </g>
);
export default defineExample({
  bad: 'Ordinary painting: the zoom hits a dead end',
  good: 'Droste effect: the room contains itself',
  height: H, duration: LOOP, fps: 25,
  Scene: ({variant, t}) => {
    const k = Math.pow(1 / K, t / LOOP), fx = X / (1 - K), fy = Y / (1 - K); // the one point that never moves
    return <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{display: 'block'}}><g transform={`translate(${fx} ${fy}) scale(${k}) translate(${-fx} ${-fy})`}><Room v={variant} depth={4} /></g></svg>;
  },
});
