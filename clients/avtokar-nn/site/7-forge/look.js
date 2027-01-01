// This look's own behaviour: the Escape key closes the phone menu.
(() => {
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !document.body.classList.contains('menu-open')) return;
    document.body.classList.remove('menu-open');
    const toggle = document.querySelector('[data-menu-toggle]');
    if (toggle) { toggle.setAttribute('aria-expanded', 'false'); toggle.focus(); }
  });
})();
