import {defineExample} from '../../../tools/motion/pair';

// The poster is cut into 4px strips. Each strip shows the same spinning word,
// but in the good version every strip is LAG ms further behind the one above it.
const W = 476, H = 440, STRIP = 4, TURN = 3000, LAG = {bad: 0, good: 10.4};
const Word = ({a}: {a: number}) => {
  const c = Math.cos(a), back = c < 0;
  return (
    <div style={{position: 'absolute', inset: 0, display: 'grid', placeItems: 'center', background: '#f04e23'}}>
      <div style={{transform: `scaleX(${Math.abs(c).toFixed(4)})`, color: back ? '#18120f' : '#fff4e2', fontFamily: '"Bricolage Grotesque Variable"', fontWeight: 800, fontSize: 178, lineHeight: '134px', letterSpacing: '-0.05em', textAlign: 'center', whiteSpace: 'pre'}}>{back ? 'ALL\nDAY\nLONG' : 'ALL\nNITE\nLONG'}</div>
    </div>
  );
};
export default defineExample({
  bad: 'Every strip shows the same instant',
  good: 'Slit-scan: lower strips lag further behind',
  height: H, duration: TURN, fps: 25,
  Scene: ({variant, t}) => (
    <div style={{position: 'absolute', inset: 0, background: '#f04e23'}}>
      {Array.from({length: H / STRIP}, (_, i) => (
        <div key={i} style={{position: 'absolute', left: 0, top: i * STRIP, width: W, height: STRIP, overflow: 'hidden'}}>
          <div style={{position: 'absolute', left: 0, top: -i * STRIP, width: W, height: H}}><Word a={((t - i * LAG[variant]) / TURN) * 2 * Math.PI} /></div>
        </div>
      ))}
    </div>
  ),
});
