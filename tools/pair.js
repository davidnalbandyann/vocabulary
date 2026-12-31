// Clones ONE <template> into both panels, so content is identical by construction.
// Only rules scoped to .bad or .good can make them differ.
const sheet = document.querySelector('pair-sheet');
const tpl = sheet.querySelector('template');
for (const v of ['bad', 'good']) {
  const cell = document.createElement('div');
  cell.innerHTML = `<div class="pair-label is-${v}"><b>${v === 'bad' ? '✕ Bad' : '✓ Good'}</b><span></span></div><div class="pair-panel ${v}"></div>`;
  cell.querySelector('span').textContent = sheet.getAttribute(v);
  const panel = cell.querySelector('.pair-panel');
  panel.style.height = sheet.getAttribute('height') + 'px';
  panel.append(tpl.content.cloneNode(true));
  sheet.append(cell);
}
