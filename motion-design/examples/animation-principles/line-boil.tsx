import {defineExample} from '../../../tools/motion/pair';

// The drawing never moves. "good" swaps between 4 slightly different tracings, 8 times a second.
const HOLD = 125, DRAWINGS = 4;
export default defineExample({
  bad: 'One frozen drawing: the scene looks paused',
  good: 'Line boil: 4 tracings cycle, so it breathes',
  height: 392, duration: 2000, fps: 25,
  Scene: ({variant, t}) => {
    const n = variant === 'good' ? Math.floor((t + 0.01) / HOLD) % DRAWINGS : 0;
    const blink = t > 1370 && t < 1500; // the same blink in both
    return (
      <svg width="476" height="392" viewBox="0 0 476 392" style={{display: 'block', background: '#f3e3c3'}}>
        <defs><filter id={`boil-${variant}`} x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed={10 + n * 7} /><feDisplacementMap in="SourceGraphic" scale="13" xChannelSelector="R" yChannelSelector="G" /></filter></defs>
        <g filter={`url(#boil-${variant})`} stroke="#22191a" strokeWidth="5" strokeLinecap="round" strokeLinejoin="round">
          <path d="M322 36h112v130H322z" fill="#8fb7c9" /><path d="M378 36v130M322 100h112" fill="none" /><circle cx="406" cy="68" r="13" fill="#fff4d2" strokeWidth="4" />
          <path d="M96 376c-18-112 12-172 102-176 94-4 126 62 112 176z" fill="#c4472f" /><path d="M104 300q100 26 206 0M100 336q104 26 212 0" fill="none" stroke="#f3e3c3" strokeWidth="9" />
          <circle cx="138" cy="72" r="25" fill="#8a5a3a" /><circle cx="258" cy="72" r="25" fill="#8a5a3a" /><circle cx="138" cy="74" r="10" fill="#e2b48a" strokeWidth="3" /><circle cx="258" cy="74" r="10" fill="#e2b48a" strokeWidth="3" />
          <path d="M198 54c62 0 90 38 90 86 0 50-40 76-90 76s-90-26-90-76c0-48 28-86 90-86z" fill="#8a5a3a" />
          <ellipse cx="198" cy="166" rx="42" ry="33" fill="#e2b48a" /><path d="M180 150q18-10 36 0-6 18-18 18t-18-18z" fill="#22191a" /><path d="M198 168v10M182 182q16 12 32 0" fill="none" />
          {blink ? <path d="M150 128h20M226 128h20" fill="none" /> : <><circle cx="160" cy="126" r="5" fill="#22191a" /><circle cx="236" cy="126" r="5" fill="#22191a" /></>}
          <path d="M262 262h72v62q0 16-16 16h-40q-16 0-16-16z" fill="#f7f1e3" /><path d="M334 276q26 0 24 22t-26 22" fill="none" /><path d="M306 262v28M300 292h14v16h-14z" fill="#d9a441" strokeWidth="4" />
          <path d="M284 262c-34 2-64 18-58 44 4 18 28 18 48 8" fill="#c4472f" /><path d="M250 288q14-16 30-8 8 6 0 16-12 14-26 12-12-6-4-20z" fill="#8a5a3a" />
          <path d="M282 240q-12-14 0-28t0-28M310 240q-12-14 0-28t0-28" fill="none" strokeWidth="4" />
          <path d="M8 376h460" fill="none" /><path d="M384 376l-10-58h66l-10 58z" fill="#d9774a" /><path d="M406 318c-4-40-34-44-40-62 26 0 40 20 42 40 0-36 18-54 42-58 0 34-20 46-36 80z" fill="#5c8a57" />
        </g>
      </svg>
    );
  },
});
