import {Easing} from 'remotion';
import {defineExample, mix, progress, type Variant} from '../../../tools/motion/pair';

// CSS `ease-in`, and a stronger ease-out from Material's tokens (legacy-decelerate). Both take 400 ms.
const curve = {bad: Easing.bezier(0.42, 0, 1, 1), good: Easing.bezier(0, 0, 0.2, 1)};
const START = 300, DUR = 400;
const at = (v: Variant, t: number) => progress(t, START, DUR, curve[v]);

const Shoe = ({c}: {c: string}) => (
  <svg width="62" height="40" viewBox="0 0 62 40"><path d="M4 9c5 5 13 5 17-3l19 14c5 3 18 3 18 11v3H4z" fill={c} /><path d="M3 34h56v4H3z" fill="#16181d" /><path d="M24 11l-4 4M29 15l-4 4M34 19l-4 4" stroke="#fff" strokeWidth="2" /></svg>
);
const items = [['Ridge Runner', '$128', '#c2410c'], ['Coast Low', '$96', '#2447d8'], ['Field Mid', '$142', '#0f766e'], ['Track Zero', '$110', '#7a3bbf']];

export default defineExample({
  bad: 'Ease-in: creeps, then slams shut',
  good: 'Ease-out: fast start, soft landing',
  height: 300, duration: 1500, passes: [1, 0.25],
  graph: {from: START, to: START + DUR, max: 1.1, value: at, note: '0 to 400 ms'},
  Scene: ({variant, t}) => {
    const p = at(variant, t);
    return (
      <>
        <div style={{padding: '18px 22px'}}>
          <div style={{fontSize: 19, fontWeight: 650, marginBottom: 12}}>New arrivals</div>
          <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12}}>
            {items.map(([n, price, c]) => (
              <div key={n} style={{background: '#f1f2f5', borderRadius: 8, padding: '14px 14px 10px', fontSize: 14, fontWeight: 550}}>
                <Shoe c={c} /><div style={{display: 'flex', justifyContent: 'space-between', marginTop: 8}}><span>{n}</span><span>{price}</span></div>
              </div>
            ))}
          </div>
        </div>
        <div style={{position: 'absolute', inset: 0, background: '#16181d', opacity: 0.3 * progress(t, START, DUR)}} />
        <div style={{position: 'absolute', top: 0, right: 0, bottom: 0, width: 270, background: '#fff', padding: 20, boxSizing: 'border-box', transform: `translateX(${mix(270, 0, p)}px)`}}>
          <div style={{fontSize: 18, fontWeight: 650}}>Your bag</div>
          <div style={{display: 'flex', gap: 14, alignItems: 'center', margin: '22px 0', fontSize: 14, fontWeight: 550}}>
            <Shoe c="#c2410c" /><div>Ridge Runner<div style={{color: '#5b6170', fontWeight: 450, marginTop: 3}}>Size 9, $128</div></div>
          </div>
          <div style={{borderTop: '1px solid #e4e6eb', paddingTop: 14, display: 'flex', justifyContent: 'space-between', fontSize: 15, fontWeight: 600}}><span>Subtotal</span><span>$128</span></div>
          <div style={{marginTop: 26, height: 44, lineHeight: '44px', borderRadius: 8, background: '#16181d', color: '#fff', textAlign: 'center', fontSize: 15, fontWeight: 600}}>Check out</div>
        </div>
      </>
    );
  },
});
