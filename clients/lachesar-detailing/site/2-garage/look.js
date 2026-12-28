// What only this look does: the before and after handle, the two-photo arrows,
// and dragging the row of service cards with a mouse.

const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

document.querySelectorAll('.ba').forEach((box) => {
  const range = box.querySelector('.ba__range');
  if (!range) return;
  const set = () => box.style.setProperty('--pos', `${range.value}%`);
  range.addEventListener('input', set);
  set();
});

document.querySelectorAll('.pairs').forEach((box) => {
  const strip = box.querySelector('.pairs__strip');
  const move = (dir) => {
    const end = strip.scrollWidth - strip.clientWidth;
    let to = strip.scrollLeft + dir * strip.clientWidth;
    if (to > end + 2) to = 0;
    if (to < -2) to = end;
    strip.scrollTo({ left: to, behavior: calm ? 'auto' : 'smooth' });
  };
  box.querySelector('.pairs__btn--prev')?.addEventListener('click', () => move(-1));
  box.querySelector('.pairs__btn--next')?.addEventListener('click', () => move(1));
});

document.querySelectorAll('.row').forEach((row) => {
  let from = null;
  let moved = false;
  row.addEventListener('pointerdown', (e) => {
    if (e.pointerType !== 'mouse' || e.button !== 0) return;
    from = { x: e.clientX, left: row.scrollLeft };
    moved = false;
  });
  addEventListener('pointermove', (e) => {
    if (!from) return;
    const dx = e.clientX - from.x;
    if (Math.abs(dx) > 5) { moved = true; row.classList.add('is-held'); }
    if (moved) row.scrollLeft = from.left - dx;
  });
  addEventListener('pointerup', () => {
    from = null;
    row.classList.remove('is-held');
  });
  row.addEventListener('click', (e) => {
    if (moved) { e.preventDefault(); moved = false; }
  }, true);
});
