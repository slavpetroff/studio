// This look's own behaviour: the Escape key closes the phone menu.
document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape' || !document.body.classList.contains('menu-open')) return;
  document.body.classList.remove('menu-open');
  document.querySelectorAll('[data-menu-toggle]').forEach((button) => {
    button.setAttribute('aria-expanded', 'false');
    button.focus();
  });
});
