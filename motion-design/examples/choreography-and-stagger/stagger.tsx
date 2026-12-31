import {Easing} from 'remotion';
import {defineExample, mix, progress} from '../../../tools/motion/pair';

const out = Easing.bezier(0, 0, 0.2, 1);
const START = 250, DUR = 250, STEP = {bad: 0, good: 50}; // 5 × 50 + 250 = 500 ms in total
const rows = [
  ['08:10', 'Lisbon to Porto', 'Platform 4', '#2447d8'], ['09:25', 'Coffee with Rui', 'Rua das Flores', '#b45309'],
  ['11:00', 'Livraria Lello', 'Tickets for 2', '#7a3bbf'], ['13:15', 'Lunch, Matosinhos', 'Booked for 4', '#0f766e'],
  ['16:40', 'Port cellar tour', 'Gaia riverside', '#b4232a'], ['19:05', 'Porto to Lisbon', 'Platform 2', '#2447d8'],
];
export default defineExample({
  bad: 'All six rows enter as one block',
  good: 'Each row starts 50 ms after the last',
  height: 356, duration: 1450, passes: [1, 0.25],
  Scene: ({variant, t}) => (
    <div style={{padding: '16px 22px'}}>
      <div style={{fontSize: 19, fontWeight: 650, marginBottom: 10}}>Saturday</div>
      {rows.map(([time, what, where, c], i) => {
        const p = progress(t, START + i * STEP[variant], DUR, out);
        return (
          <div key={time} style={{display: 'flex', alignItems: 'center', height: 42, marginBottom: 7, borderRadius: 8, background: '#f1f2f5', fontSize: 15, opacity: p, transform: `translateY(${mix(28, 0, p)}px)`}}>
            <div style={{width: 5, height: 42, borderRadius: '8px 0 0 8px', background: c}} />
            <span style={{width: 62, marginLeft: 13, color: '#4a4f5c', fontVariantNumeric: 'tabular-nums'}}>{time}</span>
            <b style={{fontWeight: 600}}>{what}</b>
            <span style={{marginLeft: 'auto', marginRight: 14, color: '#4a4f5c', fontSize: 14}}>{where}</span>
          </div>
        );
      })}
    </div>
  ),
});
