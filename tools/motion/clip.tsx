// Runs one motion term from a .pairs file. The same HTML is mounted twice; the script runs once per panel per frame.
// Everything must follow from t alone, because Remotion renders frames in any order.
import React, {useLayoutEffect, useRef, useState} from 'react';
import {Easing, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {springAt} from './pair';
import '../pair.css';
import '../kit.css';

export type ClipProps = {css: string; bodies: string[]; js: string; bad: string; good: string; height: number; ms: number; fps: number};
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = {
  lin: (x: number) => x, in: Easing.bezier(0.42, 0, 1, 1), out: Easing.bezier(0, 0, 0.2, 1), io: Easing.bezier(0.45, 0, 0.15, 1), soft: Easing.bezier(0.16, 1, 0.3, 1),
  sine: (x: number) => 0.5 - Math.cos(Math.PI * x) / 2, quadIn: (x: number) => x * x, quadOut: (x: number) => 1 - (1 - x) ** 2, bez: Easing.bezier,
};
const NS = 'http://www.w3.org/2000/svg';
const helpers = (p: HTMLElement) => {
  const $ = (s: string) => p.querySelector(s) as any, $$ = (s: string) => [...p.querySelectorAll(s)] as any[];
  return {
    $, $$, E: ease, S: springAt, clamp,
    P: (t: number, start: number, dur: number, e: (x: number) => number = ease.lin) => e(clamp((t - start) / dur)), // progress 0 to 1
    M: (a: number, b: number, x: number) => a + (b - a) * x, // mix
    T: (el: any, transform: string, opacity?: number) => { if (typeof el === 'string') el = $(el); el.style.transform = transform; if (opacity !== undefined) el.style.opacity = opacity; },
    A: (el: any, o: Record<string, any>) => { if (typeof el === 'string') el = $(el); for (const k in o) el.setAttribute(k, o[k]); },
    R: (n: number) => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); }, // repeatable random
    // Draws fn over 0..1 into an <svg class="plot">, with a dot at the present moment x.
    plot: (fn: (x: number) => number, x: number, max = 1.05, min = 0) => {
      const el = $('.plot'), w = el.clientWidth, h = el.clientHeight, X = (a: number) => 10 + a * (w - 20), Y = (v: number) => h - 10 - ((v - min) / (max - min)) * (h - 20);
      const pts = (to: number) => Array.from({length: 81}, (_, i) => i / 80).filter(a => a <= to + 1e-6).map(a => `${X(a).toFixed(1)},${Y(fn(a)).toFixed(1)}`).join(' ');
      el.innerHTML = `<path d="M10 ${Y(0)}H${w - 10}" stroke="#8884" stroke-dasharray="4 4"/><path d="M10 ${Y(1)}H${w - 10}" stroke="#8884" stroke-dasharray="4 4"/><polyline points="${pts(1)}" fill="none" stroke="#8886" stroke-width="2.5"/><polyline points="${pts(x)}" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round"/><circle cx="${X(x)}" cy="${Y(fn(x))}" r="6" fill="currentColor"/>`;
    },
    // Website helpers. FR shows frame i of a contact sheet (w x h per frame); CU puts a mouse pointer at x, y; SB shows a scrollbar at 0..1.
    FR: (el: any, i: number, cols: number, w: number, h: number) => { if (typeof el === 'string') el = $(el); i = Math.round(i); el.style.backgroundPosition = `${-(i % cols) * w}px ${-Math.floor(i / cols) * h}px`; },
    CU: (x: number, y: number, down = false) => { let c = $('.cu'); if (!c) { c = document.createElement('div'); c.className = 'cu'; c.innerHTML = '<svg width="26" height="30" viewBox="0 0 26 30"><path d="M3 2v22l6-5 4 9 4-2-4-9h8z" fill="#111" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>'; p.appendChild(c); } c.style.transform = `translate(${x - 3}px,${y - 2}px) scale(${down ? .82 : 1})`; },
    SB: (u: number, size = .22) => { let c = $('.sbar'); if (!c) { c = document.createElement('div'); c.className = 'sbar'; c.innerHTML = '<i></i>'; p.appendChild(c); } const h = p.clientHeight - 8; c.firstChild.style.cssText = `height:${h * size}px;transform:translateY(${4 + clamp(u) * h * (1 - size)}px)`; },
    PP: (t: number, d: number, hold = .08) => { const x = clamp((1 - Math.abs(1 - 2 * ((t / d) % 1)) - hold) / (1 - 2 * hold)); return 0.5 - Math.cos(Math.PI * x) / 2; }, // there and back again, with a short rest at both ends
    NS,
  };
};
const cache: Record<string, Function> = {};
const Panel: React.FC<{html: string; js: string; good: boolean; height: number; t: number}> = ({html, js, good, height, t}) => {
  const ref = useRef<HTMLDivElement>(null), [ready, setReady] = useState(false), [wait] = useState(() => delayRender('fonts and pictures'));
  useLayoutEffect(() => {
    const p = ref.current!; p.innerHTML = html.replace(/photos\//g, staticFile('photos/'));
    void p.offsetHeight;
    const css = [...document.querySelectorAll('style')].map(s => s.textContent).join('') + p.innerHTML, urls = [...new Set([...css.matchAll(/url\(["']?([^"')]+photos\/[^"')]+)/g)].map(m => m[1]))];
    Promise.all([...urls.map(u => { const i = new Image(); i.src = u; return i; }), ...p.querySelectorAll('img')].map(i => i.decode().catch(() => { throw new Error('image missing ' + i.src); })))
      .then(() => new Promise(r => setTimeout(r, 60))).then(() => document.fonts.ready).then(() => { setReady(true); requestAnimationFrame(() => continueRender(wait)); });
  }, []);
  useLayoutEffect(() => {
    const p = ref.current!, h = helpers(p), k = Object.keys(h);
    (cache[js] ||= new Function('p', 'G', 't', ...k, js))(p, good, t, ...k.map(x => (h as any)[x]));
  }, [t, ready]);
  return <div className={`pair-panel ${good ? 'good' : 'bad'}`} style={{height}} ref={ref} />;
};
export const Clip: React.FC<ClipProps> = c => {
  const t = (useCurrentFrame() / useVideoConfig().fps) * 1000;
  return (
    <div style={{width: 1000}}>
      <style>{c.css.replace(/photos\//g, staticFile('photos/'))}</style>
      <pair-sheet>
        {(['bad', 'good'] as const).map((v, i) => (
          <div key={v}><div className={`pair-label is-${v}`}><b>{i ? '✓ Good' : '✕ Bad'}</b><span>{c[v]}</span></div><Panel html={c.bodies[i]} js={c.js} good={!!i} height={c.height} t={t} /></div>
        ))}
      </pair-sheet>
    </div>
  );
};
declare module 'react' { namespace JSX { interface IntrinsicElements { 'pair-sheet': any } } }
