import {defineExample, mix, progress, springAt, type Variant} from '../../../tools/motion/pair';

// The finger speeds up and lets go at RELEASE. The same spring then takes over in both versions.
// "good" starts that spring at the finger's speed; "bad" starts it from a standstill.
const START = 300, RELEASE = 540, D = RELEASE - START, FRACTION = 0.42;
const drag = (t: number) => FRACTION * Math.pow(progress(t, START, D), 1.7);
const exitSpeed = (FRACTION * 1.7) / (D / 1000); // sheet travels per second at release
const spring = {stiffness: 90, damping: 0.86 * 2 * Math.sqrt(90)};
const at = (v: Variant, t: number) => {
  if (t <= RELEASE) return drag(t);
  const rest = 1 - FRACTION;
  return FRACTION + rest * springAt(t - RELEASE, {...spring, velocity: v === 'good' ? exitSpeed / rest : 0});
};
export default defineExample({
  bad: 'Spring starts from zero: it hitches on release',
  good: 'Spring inherits the speed of your finger',
  height: 380, duration: 1700, passes: [1, 0.5],
  graph: {from: START, to: START + 1000, max: 1.15, value: at, note: '0 to 1,000 ms'},
  Scene: ({variant, t}) => {
    const y = mix(286, 96, at(variant, t)), held = t < RELEASE;
    const touch = mix(286, 96, drag(Math.min(t, RELEASE))) + 12;
    return (
      <div style={{position: 'absolute', inset: 0, background: '#dfe8d8'}}>
        <svg width="476" height="380" viewBox="0 0 476 380" style={{position: 'absolute'}}>
          <path d="M-10 236C90 190 140 256 230 206S380 118 490 150v-60C380 60 320 150 214 146S80 134-10 176z" fill="#a9d3e6" />
          <path d="M60-10l62 400M300-10l-46 400M-10 60l500 26M-10 300l500-46M400-10l30 400" stroke="#fff" strokeWidth="11" /><path d="M-10 112L200 76 300 20" stroke="#f7cf74" strokeWidth="13" fill="none" />
          <rect x="150" y="28" width="70" height="38" rx="5" fill="#c5dbb4" /><rect x="322" y="180" width="62" height="58" rx="5" fill="#c5dbb4" />
          <path d="M238 122c-17 0-28 12-28 27 0 19 28 42 28 42s28-23 28-42c0-15-11-27-28-27z" fill="#c0282d" /><circle cx="238" cy="149" r="10" fill="#fff" />
        </svg>
        <div style={{position: 'absolute', left: 0, right: 0, top: y, height: 400, background: '#fff', borderRadius: '24px 24px 0 0', boxShadow: '0 -2px 6px rgb(20 40 30/.12)'}}>
          <div style={{width: 44, height: 5, borderRadius: 3, background: '#b9bdc8', margin: '10px auto 14px'}} />
          <div style={{padding: '0 24px'}}>
            <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}><b style={{fontSize: 23, fontWeight: 650}}>Café Tejo</b><span style={{fontSize: 15, color: '#4a4f5c'}}>Open until 19:00</span></div>
            <div style={{fontSize: 15, color: '#4a4f5c', margin: '5px 0 18px'}}>Coffee and pastries, 4 min walk</div>
            <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 10}}>{['#7b4a2d', '#d39a55', '#2f5d57'].map((c, i) => <svg key={c} viewBox="0 0 130 96" style={{borderRadius: 10, display: 'block', background: c}}><circle cx={65} cy={50} r={30} fill={['#f3e6d2', '#8c4f24', '#e9f1ea'][i]} /><circle cx={65} cy={50} r={21} fill={['#5a2f1a', '#e8b873', '#a5c77f'][i]} /></svg>)}</div>
            <div style={{marginTop: 16, height: 46, lineHeight: '46px', borderRadius: 10, background: '#12594f', color: '#fff', textAlign: 'center', fontSize: 16, fontWeight: 600}}>Directions</div>
          </div>
        </div>
        {t > START - 180 && t < RELEASE + 220 ? <div style={{position: 'absolute', left: 294, top: touch - 25 - (held ? 0 : (t - RELEASE) * 0.12), width: 50, height: 50, borderRadius: 25, boxSizing: 'border-box', background: 'rgb(22 24 29/.3)', border: '3px solid #16181d', opacity: held ? progress(t, START - 180, 120) : 1 - progress(t, RELEASE, 200), transform: `scale(${held ? 1 : 1 + progress(t, RELEASE, 200) * 0.6})`}} /> : null}
      </div>
    );
  },
});
