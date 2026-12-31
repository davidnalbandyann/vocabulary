import {Easing} from 'remotion';
import {defineExample, mix, progress} from '../../../tools/motion/pair';

const ease = Easing.bezier(0.2, 0, 0, 1);
const START = 500, DUR = 450, W = 476, H = 340;
// Original artwork: a layered dusk landscape, recolored per card
const Art = ({c}: {c: string[]}) => (
  <svg width="100%" height="100%" viewBox="0 0 200 130" preserveAspectRatio="xMidYMid slice" style={{display: 'block'}}>
    <rect width="200" height="130" fill={c[0]} /><circle cx="140" cy="48" r="19" fill={c[1]} />
    <path d="M0 82L45 44l38 34 30-22 87 44v30H0z" fill={c[2]} /><path d="M0 104l60-24 50 20 50-14 40 16v28H0z" fill={c[3]} />
  </svg>
);
const cards = [
  {n: 'Fjord cabin', p: '$210', c: ['#a7c4d8', '#fff3d6', '#5d8099', '#25465c']},
  {n: 'Desert dome', p: '$185', c: ['#f3b78a', '#fff0c9', '#c9683f', '#7c2f22']},
  {n: 'Pine lodge', p: '$164', c: ['#bcd3bf', '#fdf6dc', '#5f8a6b', '#24483a']},
  {n: 'Lake house', p: '$232', c: ['#c9bfe0', '#ffe5e0', '#7e6fa8', '#3b3066']},
];
const cw = 206, ch = 134, pos = (i: number) => ({x: 22 + (i % 2) * (cw + 20), y: 52 + Math.floor(i / 2) * (ch + 10)});

export default defineExample({
  bad: 'Crossfade: the new page has no origin',
  good: 'The tapped card grows into the page',
  height: H, duration: 2000, passes: [1, 0.5],
  Scene: ({variant, t}) => {
    const p = progress(t, START, DUR, ease), fade = progress(t, START, DUR);
    const grow = variant === 'good', q = grow ? p : 1, a = pos(1);
    const text = grow ? progress(t, START + DUR * 0.2, DUR * 0.4) : 1;
    const tap = progress(t, START - 260, 260);
    return (
      <>
        <div style={{padding: '14px 22px', fontSize: 19, fontWeight: 650}}>Stays this weekend</div>
        {cards.map(({n, p: price, c}, i) => (
          <div key={n} style={{position: 'absolute', left: pos(i).x, top: pos(i).y, width: cw, height: ch, borderRadius: 10, overflow: 'hidden', background: '#f1f2f5'}}>
            <div style={{height: 96}}><Art c={c} /></div>
            <div style={{display: 'flex', justifyContent: 'space-between', padding: '9px 12px', fontSize: 14, fontWeight: 600}}><span>{n}</span><span>{price}</span></div>
          </div>
        ))}
        <div style={{position: 'absolute', left: mix(a.x, 0, q), top: mix(a.y, 0, q), width: mix(cw, W, q), height: mix(ch, H, q), borderRadius: mix(10, 0, q), overflow: 'hidden', background: '#fff', boxShadow: grow ? `0 8px 28px rgb(20 24 40/${mix(0.3, 0, p)})` : 'none', opacity: grow ? (t >= START ? 1 : 0) : fade}}>
          <div style={{height: mix(96, 196, q)}}><Art c={cards[1].c} /></div>
          {grow ? <div style={{position: 'absolute', top: mix(96, 196, q), left: 0, width: cw, boxSizing: 'border-box', display: 'flex', justifyContent: 'space-between', padding: '9px 12px', fontSize: 14, fontWeight: 600, opacity: 1 - progress(t, START, DUR * 0.25)}}><span>Desert dome</span><span>$185</span></div> : null}
          <div style={{position: 'absolute', top: mix(96, 196, q), left: 22, right: 22, paddingTop: 18, opacity: text}}>
            <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 22, fontWeight: 650}}><span>Desert dome</span><span>$185</span></div>
            <div style={{fontSize: 15, lineHeight: '22px', color: '#4a4f5c', marginTop: 6}}>A clear-roofed dome an hour from Tucson. Sleeps two, with a wood stove and an outdoor bath.</div>
          </div>
        </div>
        {tap > 0 && tap < 1 ? <div style={{position: 'absolute', left: a.x + cw / 2 - 26, top: a.y + 28, width: 52, height: 52, borderRadius: 26, background: 'rgb(255 255 255/.75)', border: '2px solid #16181d', boxSizing: 'border-box', transform: `scale(${mix(0.4, 1, tap)})`, opacity: 1 - tap * 0.5}} /> : null}
      </>
    );
  },
});
