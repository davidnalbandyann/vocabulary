// The shared frame for every motion pair. One Scene is rendered twice, with only `variant` changed.
import React from 'react';
import {useCurrentFrame} from 'remotion';

export const FPS = 50; // the fastest rate GIF viewers play reliably (2 cs per frame)
export type Variant = 'bad' | 'good';
export type SceneProps = {variant: Variant; t: number}; // t = milliseconds of scene time

export type Example = {
  bad: string; good: string;          // captions above each panel
  height: number;                     // panel height, px
  duration: number;                   // scene length in ms, holds included
  passes?: number[];                  // playback speeds, e.g. [1, 0.25] = real time, then quarter speed
  fps?: number;                       // default 50; use 25 when the whole picture moves, to save size
  Scene: React.FC<SceneProps>;
  // Optional read-out below each panel: progress over time
  graph?: {from: number; to: number; max: number; value: (v: Variant, t: number) => number; note: string};
};
export const defineExample = (e: Example) => e;

export const fpsOf = (e: Example) => e.fps ?? FPS;
const passes = (e: Example) => e.passes ?? [1];
export const frames = (e: Example) => passes(e).reduce((n, s) => n + Math.round((e.duration / s / 1000) * fpsOf(e)), 0);
export const GRAPH = 92;
export const sheetHeight = (e: Example) => 50 + e.height + (e.graph ? GRAPH + 8 : 0) + 16;

const Graph: React.FC<{g: NonNullable<Example['graph']>; v: Variant; t: number}> = ({g, v, t}) => {
  const W = 476, x0 = 14, x1 = 330, yb = 76, yt = 14;
  const X = (m: number) => x0 + ((m - g.from) / (g.to - g.from)) * (x1 - x0);
  const Y = (p: number) => yb - (p / g.max) * (yb - yt);
  const now = Math.min(Math.max(t, g.from), g.to);
  const pts = (end: number) => {
    const out: string[] = [];
    for (let i = 0; i <= 160; i++) {
      const m = g.from + ((g.to - g.from) * i) / 160;
      if (m > end) break;
      out.push(`${X(m).toFixed(1)},${Y(g.value(v, m)).toFixed(1)}`);
    }
    return out.join(' ');
  };
  const color = v === 'bad' ? '#c0282d' : '#12753f';
  return (
    <svg width={W} height={GRAPH} style={{marginTop: 8, background: '#fff', borderRadius: 10, outline: '1px solid #d3d5dc', display: 'block'}}>
      <line x1={x0} x2={x1} y1={Y(1)} y2={Y(1)} stroke="#b9bdc8" strokeDasharray="4 4" />
      <line x1={x0} x2={x1} y1={yb} y2={yb} stroke="#b9bdc8" />
      <polyline points={pts(g.to)} fill="none" stroke="#d9dbe2" strokeWidth={3} />
      <polyline points={pts(now)} fill="none" stroke={color} strokeWidth={3} strokeLinecap="round" />
      <circle cx={X(now)} cy={Y(g.value(v, now))} r={6} fill={color} />
      <text x={346} y={Y(1) + 5} fontSize={14} fill="#3c404a">Final position</text>
      <text x={346} y={yb + 1} fontSize={14} fill="#3c404a">{g.note}</text>
    </svg>
  );
};

export const PairSheet: React.FC<{e: Example}> = ({e}) => {
  let f = useCurrentFrame();
  let speed = 1;
  for (const s of passes(e)) {
    speed = s;
    const n = Math.round((e.duration / s / 1000) * fpsOf(e));
    if (f < n) break;
    f -= n;
  }
  const t = (f / fpsOf(e)) * 1000 * speed;
  const label = speed === 1 ? 'Real speed' : `${speed === 0.25 ? '¼' : speed === 0.5 ? '½' : speed === 0.125 ? '⅛' : speed} speed`;
  return (
    <div style={{width: 1000, height: sheetHeight(e), background: '#e9eaee', padding: '12px 16px', display: 'grid', gridTemplateColumns: '476px 476px', gap: 16, fontFamily: '"Inter Variable"', color: '#16181d', boxSizing: 'border-box', alignContent: 'start'}}>
      {(['bad', 'good'] as const).map((v) => (
        <div key={v}>
          <div style={{display: 'flex', alignItems: 'center', gap: 9, height: 26, marginBottom: 10, fontSize: 15, fontWeight: 500, color: '#3c404a', whiteSpace: 'nowrap'}}>
            <b style={{lineHeight: '26px', padding: '0 10px', borderRadius: 6, color: '#fff', fontSize: 14, fontWeight: 650, background: v === 'bad' ? '#c0282d' : '#12753f'}}>{v === 'bad' ? '✕ Bad' : '✓ Good'}</b>
            <span>{e[v]}</span>
            {passes(e).length > 1 && v === 'good' ? <span style={{marginLeft: 'auto', fontSize: 14, fontWeight: 600, padding: '3px 9px', borderRadius: 6, background: speed === 1 ? '#d3d5dc' : '#16181d', color: speed === 1 ? '#16181d' : '#fff'}}>{label}</span> : null}
          </div>
          <div style={{position: 'relative', height: e.height, overflow: 'hidden', borderRadius: 10, background: '#fff', outline: '1px solid #d3d5dc'}}>
            <e.Scene variant={v} t={t} />
          </div>
          {e.graph ? <Graph g={e.graph} v={v} t={t} /> : null}
        </div>
      ))}
    </div>
  );
};

// ---- helpers used by scenes ----
export const progress = (t: number, start: number, dur: number, ease: (x: number) => number = (x) => x) =>
  ease(Math.min(1, Math.max(0, (t - start) / dur)));
export const mix = (a: number, b: number, p: number) => a + (b - a) * p;

/**
 * Exact solution for a damped spring traveling from 0 to 1. t in ms.
 * velocity is the starting speed in units per second (1 unit = the whole distance).
 */
export const springAt = (t: number, {stiffness, damping, mass = 1, velocity = 0}: {stiffness: number; damping: number; mass?: number; velocity?: number}) => {
  if (t <= 0) return 0;
  const s = t / 1000, w = Math.sqrt(stiffness / mass), z = damping / (2 * Math.sqrt(stiffness * mass));
  if (z >= 1) return 1 - Math.exp(-w * s) * (1 + (w - velocity) * s); // treated as critically damped
  const wd = w * Math.sqrt(1 - z * z);
  return 1 - Math.exp(-z * w * s) * (Math.cos(wd * s) + ((z * w - velocity) / wd) * Math.sin(wd * s));
};
