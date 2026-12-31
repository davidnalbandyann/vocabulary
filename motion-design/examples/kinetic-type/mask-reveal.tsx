import {Easing} from 'remotion';
import {defineExample, mix, progress} from '../../../tools/motion/pair';

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const START = 250, DUR = 800, STEP = 110;
const lines = ['Night trains', 'are coming', 'back.'];

export default defineExample({
  bad: 'Lines slide in over the text below',
  good: 'Each line rises out of an invisible edge',
  height: 320, duration: 2200, passes: [1, 0.25],
  Scene: ({variant, t}) => (
    <div style={{position: 'absolute', inset: 0, background: '#1b1f3b', color: '#f6f0e2', padding: '26px 30px', boxSizing: 'border-box'}}>
      <div style={{fontSize: 14, fontWeight: 550, color: '#f2b35d', marginBottom: 12}}>Travel, issue 12</div>
      {lines.map((l, i) => (
        // The only difference: the line box clips, or it does not.
        // The mask is 10px taller than the line so descenders (g, y) are not cut off.
        <div key={l} style={{height: 72, marginBottom: -10, overflow: variant === 'good' ? 'hidden' : 'visible', position: 'relative', zIndex: 1}}>
          <div style={{fontSize: 56, lineHeight: '62px', fontWeight: 750, letterSpacing: '-0.035em', transform: `translateY(${mix(118, 0, progress(t, START + i * STEP, DUR, ease))}%)`}}>{l}</div>
        </div>
      ))}
      <div style={{fontSize: 15, lineHeight: '22px', color: '#c9cce0', marginTop: 14}}>Paris to Berlin in one sleep, from £59. How sleeper routes won over a new generation.</div>
    </div>
  ),
});
