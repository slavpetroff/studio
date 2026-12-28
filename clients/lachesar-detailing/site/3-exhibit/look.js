// This look's own behaviour: sets that show one item at a time, and the arrows of the services row.
(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // [data-cycle] holds one or more [data-set] lists of equal length; the same index is shown in each.
  document.querySelectorAll('[data-cycle]').forEach((box) => {
    const sets = [...box.querySelectorAll('[data-set]')].map((set) => [...set.children]);
    if (!sets.length) return;
    const total = sets[0].length;
    const count = box.querySelector('[data-count]');
    const picks = [...box.querySelectorAll('[data-pick]')];
    let at = 0;

    const show = (next) => {
      at = (next + total) % total;
      sets.forEach((items) => items.forEach((item, i) => item.classList.toggle('is-on', i === at)));
      picks.forEach((pick, i) => pick.setAttribute('aria-pressed', String(i === at)));
      if (count) count.textContent = '/' + String(at + 1).padStart(2, '0');
      box.dataset.at = at;
    };

    box.querySelectorAll('[data-prev]').forEach((b) => b.addEventListener('click', () => show(at - 1)));
    box.querySelectorAll('[data-next]').forEach((b) => b.addEventListener('click', () => show(at + 1)));
    picks.forEach((pick, i) => pick.addEventListener('click', () => show(i)));
    show(0);
  });

  // The arrows move the services row by one card.
  const rail = document.getElementById('rail');
  if (rail) {
    const move = (dir) => {
      const card = rail.firstElementChild;
      const step = card ? card.getBoundingClientRect().width + parseFloat(getComputedStyle(rail).columnGap || 0) : rail.clientWidth;
      rail.scrollBy({ left: dir * step, behavior: calm ? 'auto' : 'smooth' });
    };
    document.querySelectorAll('[data-rail-prev]').forEach((b) => b.addEventListener('click', () => move(-1)));
    document.querySelectorAll('[data-rail-next]').forEach((b) => b.addEventListener('click', () => move(1)));
  }
})();
