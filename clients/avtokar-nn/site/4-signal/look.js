// This look's own behaviour: the white bar gets a shadow once the page is scrolled.
(() => {
  // ?shot=1 keeps the first screen at its drawn height for a picture of the whole page
  if (new URLSearchParams(location.search).has('shot')) document.documentElement.classList.add('shot');
  const bar = document.querySelector('.bar');
  if (!bar) return;
  const mark = () => bar.classList.toggle('is-down', window.scrollY > 8);
  mark();
  window.addEventListener('scroll', mark, { passive: true });
})();
