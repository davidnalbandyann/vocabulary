import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Clip, type ClipProps} from './clip';
const empty: ClipProps = {css: '', bodies: ['', ''], js: '', bad: '', good: '', height: 300, ms: 1000, fps: 25};
registerRoot(() => <Composition id="clip" component={Clip} defaultProps={empty} width={1000} height={300} fps={25} durationInFrames={25}
  calculateMetadata={({props: p}) => ({height: p.height + 66, fps: p.fps, durationInFrames: Math.round((p.ms / 1000) * p.fps)})} />);
