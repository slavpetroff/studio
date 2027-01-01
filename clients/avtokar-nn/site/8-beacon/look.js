// This look's own behaviour: the city buttons mark a city on the map,
// and a repair job or a machine button writes its name into the form.
(() => {
  const box = document.querySelector('[data-cities]');
  if (box) {
    const tabs = [...box.querySelectorAll('button[data-city]')];
    const marks = [...box.querySelectorAll('.map [data-city]')];
    const pick = (key) => {
      tabs.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.city === key)));
      marks.forEach((m) => m.classList.toggle('is-on', m.dataset.city === key || m.dataset.city === 'nn'));
    };
    tabs.forEach((b) => b.addEventListener('click', () => pick(b.dataset.city)));
  }

  const field = document.querySelector('form[data-demo] [name="message"]');
  if (field) {
    document.querySelectorAll('[data-ask]').forEach((a) => a.addEventListener('click', () => {
      field.value = document.documentElement.lang === 'en' ? a.dataset.askEn : a.dataset.ask;
      if (a.classList.contains('tab')) {
        a.closest('ul').querySelectorAll('.tab').forEach((t) => t.classList.toggle('is-on', t === a));
      }
    }));
  }
})();
