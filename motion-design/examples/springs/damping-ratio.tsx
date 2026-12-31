import {defineExample, mix, progress, springAt, type Variant} from '../../../tools/motion/pair';

// Same stiffness and mass. damping = ratio × 2 × √(stiffness × mass)
const stiffness = 320, START = 250;
const ratio = {bad: 0.15, good: 0.6};
const at = (v: Variant, t: number) => springAt(t - START, {stiffness, damping: ratio[v] * 2 * Math.sqrt(stiffness)});

export default defineExample({
  bad: 'Damping ratio 0.15: wobbles for over a second',
  good: 'Damping ratio 0.6: one small overshoot',
  height: 300, duration: 2400,
  graph: {from: START, to: START + 1700, max: 1.75, value: at, note: '0 to 1,700 ms'},
  Scene: ({variant, t}) => {
    const p = at(variant, t);
    return (
      <div style={{position: 'absolute', inset: 0, background: '#dfe6df'}}>
        <div style={{padding: '18px 22px', fontSize: 14, color: '#3f4a42'}}>
          <div style={{fontSize: 19, fontWeight: 650, color: '#16181d', marginBottom: 12}}>Transfer</div>
          <div style={{display: 'flex', justifyContent: 'space-between', padding: '12px 0', borderTop: '1px solid #c3cdc4'}}><span>From</span><b style={{fontWeight: 600}}>Everyday ••4821</b></div>
          <div style={{display: 'flex', justifyContent: 'space-between', padding: '12px 0', borderTop: '1px solid #c3cdc4'}}><span>To</span><b style={{fontWeight: 600}}>Priya Raman</b></div>
          <div style={{display: 'flex', justifyContent: 'space-between', padding: '12px 0', borderTop: '1px solid #c3cdc4'}}><span>Amount</span><b style={{fontWeight: 600}}>£240.00</b></div>
        </div>
        <div style={{position: 'absolute', left: 78, top: 66, width: 320, padding: '24px 0 22px', textAlign: 'center', background: '#fff', borderRadius: 16, boxShadow: '0 2px 4px rgb(20 40 24/.10),0 16px 32px rgb(20 40 24/.18)', transform: `translateY(${mix(56, 0, p)}px) scale(${mix(0.65, 1, p)})`, opacity: progress(t, START, 90)}}>
          <svg width="56" height="56" viewBox="0 0 56 56" fill="none"><circle cx="28" cy="28" r="28" fill="#12753f" /><path d="M17 29l8 8 15-17" stroke="#fff" strokeWidth="4.5" strokeLinecap="round" strokeLinejoin="round" /></svg>
          <div style={{fontSize: 22, fontWeight: 650, margin: '12px 0 4px'}}>£240.00 sent</div>
          <div style={{fontSize: 15, color: '#4f5a52'}}>Priya will see it in a few minutes</div>
        </div>
      </div>
    );
  },
});
