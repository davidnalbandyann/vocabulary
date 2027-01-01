// Regenerates README.md, each folder's README.md, and PROGRESS.md from the area files.
// An area's status lives in its first line: <!-- status: todo | samples | done -->
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..');
const folders = {
  design: ['Design', { 'layout-and-grids': 'Layout and grids', 'hierarchy-and-spacing': 'Hierarchy and spacing', typography: 'Typography', color: 'Color', 'light-depth-texture': 'Light, depth, and texture', 'imagery-and-icons': 'Imagery and icons', 'ui-patterns': 'UI patterns', 'component-states': 'Component states', 'visual-styles': 'Visual styles', critique: 'Critique' }],
  'motion-design': ['Motion design', { timing: 'Timing', easing: 'Easing', springs: 'Springs', 'animation-principles': 'Animation principles', 'choreography-and-stagger': 'Choreography and stagger', transitions: 'Transitions', 'kinetic-type': 'Kinetic type', 'camera-and-depth': 'Camera and depth', effects: 'Effects', 'remotion-terms': 'Remotion terms' }],
  'motion-websites': ['Motion websites', { 'scroll-storytelling': 'Scroll storytelling', 'scroll-camera': 'Scroll camera', 'product-stage': 'Product stage', 'cursor-and-touch': 'Cursor and touch', 'galleries-and-sliders': 'Galleries and sliders', 'heroes-and-type': 'Heroes and type', 'webgl-and-backgrounds': 'WebGL and backgrounds', 'transitions-and-delivery': 'Transitions and delivery', 'physics-and-play': 'Physics and play', 'lenses-and-portals': 'Lenses and portals', 'generative-and-glitch': 'Generative and glitch', 'experimental-type': 'Experimental type' }],
  'game-dev': ['Game dev', { lighting: 'Lighting', 'shadows-and-occlusion': 'Shadows and occlusion', reflections: 'Reflections', 'ray-tracing': 'Ray tracing', 'materials-and-surfaces': 'Materials and surfaces', 'geometry-and-detail': 'Geometry and detail', 'atmosphere-and-sky': 'Atmosphere and sky', water: 'Water', 'foliage-and-nature': 'Foliage and nature', 'post-processing-and-camera': 'Post-processing and camera', 'anti-aliasing-and-upscaling': 'Anti-aliasing and upscaling', 'animation-and-characters': 'Animation and characters', 'vfx-and-physics': 'VFX and physics', 'game-feel': 'Game feel', audio: 'Audio', 'world-building': 'World building', performance: 'Performance' }],
  '3d': ['3D', { 'modeling-and-topology': 'Modeling and topology', 'hard-surface-and-product-form': 'Hard surface and product form', sculpting: 'Sculpting', 'uvs-and-baking': 'UVs and baking', 'materials-and-look-development': 'Materials and look development', 'studio-lighting': 'Studio lighting', 'camera-and-rendering': 'Camera and rendering', 'rigging-and-deformation': 'Rigging and deformation', 'hair-scatter-and-motion-graphics': 'Hair, scattering, and 3D type', 'stylized-and-presentation': 'Stylized looks and presentation', 'files-and-3d-printing': 'Files and 3D printing' }],
  frontend: ['Frontend', { 'semantic-html-and-accessibility': 'Semantic HTML and accessibility', 'css-layout': 'CSS layout', 'responsive-design': 'Responsive design', components: 'Components', 'state-and-data-fetching': 'State and data fetching', 'rendering-strategies': 'Rendering strategies', performance: 'Performance', 'web-animation': 'Web animation', 'forms-and-errors': 'Forms and errors', testing: 'Testing' }],
  'video-content': ['Video content', { hooks: 'Hooks', 'story-structure': 'Story structure', scripting: 'Scripting', 'shots-and-framing': 'Shots and framing', lighting: 'Lighting', 'editing-and-pacing': 'Editing and pacing', sound: 'Sound', 'color-grading': 'Color grading', 'platform-formats': 'Platform formats', retention: 'Retention' }],
  backend: ['Backend', { 'api-design': 'API design', 'data-modeling': 'Data modeling', databases: 'Databases', caching: 'Caching', concurrency: 'Concurrency', 'distributed-systems': 'Distributed systems', 'auth-and-security': 'Auth and security', 'reliability-and-scaling': 'Reliability and scaling', observability: 'Observability', 'testing-and-deployment': 'Testing and deployment' }],
  product: ['Product', { discovery: 'Discovery', 'problem-framing': 'Problem framing', strategy: 'Strategy', prioritization: 'Prioritization', specs: 'Specs', 'metrics-and-experiments': 'Metrics and experiments', growth: 'Growth', pricing: 'Pricing', roadmaps: 'Roadmaps', 'stakeholder-communication': 'Stakeholder communication' }],
};
const slug = s => s.toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, '').trim().replace(/\s/g, '-');
const write = (f, s) => fs.writeFileSync(path.join(root, f), s);
let total = 0, index = '', progress = '';
for (const [dir, [title, areas]] of Object.entries(folders)) {
  let rows = '', check = '', count = 0;
  for (const [file, name] of Object.entries(areas)) {
    const p = path.join(root, dir, file + '.md');
    if (!fs.existsSync(p)) fs.writeFileSync(p, `<!-- status: todo -->\n# ${name}\n\nNo terms written yet.\n`);
    const s = fs.readFileSync(p, 'utf8');
    const status = (s.match(/^<!-- status: (\w+) -->/) || [])[1];
    if (!['todo', 'samples', 'done'].includes(status)) throw new Error(`Bad status line in ${p}`);
    const terms = [...s.replace(/^```[\s\S]*?^```/gm, '').matchAll(/^## (.+)$/gm)].map(m => m[1]);
    count += terms.length;
    rows += `| [${name}](${file}.md) | ${terms.length} | ${terms.map(t => `[${t}](${file}.md#${slug(t)})`).join(', ')} |\n`;
    check += `- [${status === 'done' ? 'x' : ' '}] [${name}](${dir}/${file}.md): ${terms.length} terms${status === 'samples' ? ' (samples only)' : ''}\n`;
  }
  total += count;
  if (!fs.existsSync(path.join(root, dir, 'sources.md'))) write(`${dir}/sources.md`, `# ${title} sources\n\nNone recorded yet.\n`);
  write(`${dir}/README.md`, `# ${title}\n\n${count} terms. Values and definitions are traced in [sources.md](sources.md). [Back to the main index](../README.md).\n\n| Area | Terms | Jump to |\n| --- | ---: | --- |\n${rows}`);
  index += `\n### [${title}](${dir}/README.md)\n\n${count} terms: ${Object.entries(areas).map(([f, n]) => `[${n}](${dir}/${f}.md)`).join(' · ')}\n`;
  progress += `\n## ${title} (${count} terms)\n\n${check}`;
}
write('README.md', fs.readFileSync(path.join(__dirname, 'readme-intro.md'), 'utf8').replace('{{INDEX}}', `${total} terms so far.\n${index}`));
write('PROGRESS.md', fs.readFileSync(path.join(__dirname, 'progress-intro.md'), 'utf8') + progress);
console.log(total + ' terms');
