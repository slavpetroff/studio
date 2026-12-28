// This look's own behaviour: the first three screens lie in one pinned stage and the scroll
// moves between them (ground colour, the three pictures of the machine, the two boxes).
// With reduced motion, a narrow or a low window, the three screens simply stack.
(() => {
  const stage = document.querySelector('[data-stage]');
  if (!stage) return;
  const root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const wide = matchMedia('(min-width: 821px) and (min-height: 620px)');
  const TEAL = [111, 195, 207];
  const NAVY = [51, 71, 107];
  const clamp = (v) => Math.min(1, Math.max(0, v));
  const ease = (v) => v * v * (3 - 2 * v);
  let on = false;
  let waiting = false;

  const draw = () => {
    waiting = false;
    if (!on) return;
    const range = stage.offsetHeight - window.innerHeight;
    const p = clamp(-stage.getBoundingClientRect().top / range) * 2;   // 0 … 2
    const t1 = ease(clamp((p - 0.1) / 0.78));
    const t2 = ease(clamp((p - 1.1) / 0.72));
    const mix = clamp(t1 * 1.7 - 0.25);
    const set = stage.style;
    set.setProperty('--t1', t1.toFixed(4));
    set.setProperty('--t2', t2.toFixed(4));
    set.setProperty('--b1', ease(clamp((p - 1.74) / 0.14)).toFixed(4));
    set.setProperty('--b2', ease(clamp((p - 1.84) / 0.14)).toFixed(4));
    set.setProperty('--ground', `rgb(${TEAL.map((c, i) => Math.round(c + (NAVY[i] - c) * mix)).join(' ')})`);
    stage.dataset.at = t1 < 0.5 ? '1' : t2 < 0.5 ? '2' : '3';
  };
  const ask = () => { if (!waiting) { waiting = true; requestAnimationFrame(draw); } };

  const choose = () => {
    on = wide.matches && !calm.matches;
    root.classList.toggle('stage-on', on);
    if (on) draw(); else delete stage.dataset.at;
  };
  choose();
  wide.addEventListener('change', choose);
  calm.addEventListener('change', choose);
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
})();

// The arrows move the row of used machines by one card.
(() => {
  const row = document.getElementById('lot');
  if (!row) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const move = (dir) => {
    const card = row.firstElementChild;
    const step = card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(row).columnGap || 0) : row.clientWidth;
    row.scrollBy({ left: dir * step * 2, behavior: calm ? 'auto' : 'smooth' });
  };
  document.querySelectorAll('[data-lot-prev]').forEach((b) => b.addEventListener('click', () => move(-1)));
  document.querySelectorAll('[data-lot-next]').forEach((b) => b.addEventListener('click', () => move(1)));
})();
