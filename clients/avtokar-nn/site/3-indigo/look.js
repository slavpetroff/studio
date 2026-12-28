// This look's own behaviour: the top bar gets a shadow after the first scroll, Escape closes the phone menu.
(() => {
  const bar = document.querySelector('.bar');
  const mark = () => bar && bar.classList.toggle('is-down', window.scrollY > 8);
  mark();
  window.addEventListener('scroll', mark, { passive: true });

  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !document.body.classList.contains('menu-open')) return;
    document.body.classList.remove('menu-open');
    document.querySelectorAll('[data-menu-toggle]').forEach((b) => { b.setAttribute('aria-expanded', 'false'); b.focus(); });
  });
})();
