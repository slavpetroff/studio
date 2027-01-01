// The tabs above the machine cards filter them by make or by price.
const tabs = document.querySelectorAll('.tab[data-filter]');
const units = document.querySelectorAll('.unit[data-make]');
const none = document.querySelector('.fleet-none');

const fits = {
  all: () => true,
  to1m: (u) => +u.dataset.price > 0 && +u.dataset.price < 1000000,
  from1m: (u) => +u.dataset.price >= 1000000,
};

tabs.forEach((tab) => tab.addEventListener('click', () => {
  const key = tab.dataset.filter;
  const test = fits[key] || ((u) => u.dataset.make === key);
  let shown = 0;
  units.forEach((u) => {
    const ok = test(u);
    u.hidden = !ok;
    if (ok) { shown += 1; u.classList.add('is-in'); }
  });
  tabs.forEach((t) => t.setAttribute('aria-pressed', String(t === tab)));
  if (none) none.hidden = shown > 0;
}));
