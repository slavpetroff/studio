// This look's own behaviour: the cut-out of the machine lies over the two words of the
// first screen, so it is shown only when it and the photo under it are both loaded.
(() => {
  const hero = document.querySelector('.hero');
  if (!hero) return;
  const photo = hero.querySelector('.hero-photo');
  const fronts = [...hero.querySelectorAll('.hero-front')];
  if (!photo || !fronts.length) return;
  fronts.forEach((f) => { f.style.visibility = 'hidden'; });
  const ready = (img) => (img.complete && img.naturalWidth ? Promise.resolve() : new Promise((done) => {
    img.addEventListener('load', done, { once: true });
    img.addEventListener('error', done, { once: true });
  }));
  Promise.all([photo, ...fronts].map(ready)).then(() => fronts.forEach((f) => { f.style.visibility = ''; }));
})();
