// Registers every motion-design/examples/**/*.tsx and video-content/examples/**/*.tsx file as a composition.
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import '@fontsource-variable/inter/opsz.css';
import '@fontsource-variable/newsreader/opsz.css';
import '@fontsource-variable/bricolage-grotesque/opsz.css';
import {PairSheet, fpsOf, frames, sheetHeight, type Example} from './pair';

const load = (folder: string, ctx: any) =>
  ctx.keys().map((k: string) => ({id: `${folder}/${k.slice(2, -4)}`, e: ctx(k).default as Example}));
// @ts-expect-error webpack provides require.context
const all = [...load('motion-design', require.context('../../motion-design/examples', true, /^\.\/.*\.tsx$/)),
  // @ts-expect-error webpack provides require.context
  ...load('video-content', require.context('../../video-content/examples', true, /^\.\/.*\.tsx$/))];

registerRoot(() => (
  <>
    {all.map(({id, e}) => (
      <Composition key={id} id={id.replace(/\//g, '--')} component={() => <PairSheet e={e} />}
        width={1000} height={sheetHeight(e)} fps={fpsOf(e)} durationInFrames={frames(e)} />
    ))}
  </>
));
