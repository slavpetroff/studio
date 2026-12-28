// One script for every look of this client: the language switch, the phone menu,
// the entry of parts on scroll, and the demo form.
// Hooks a look keeps:
//   [data-en]            an element whose Bulgarian text is in the page; its English text is the attribute
//   [data-en-ph]         the English placeholder of a field
//   [data-en-alt]        the English alt of a picture
//   [data-en-label]      the English aria-label
//   [data-lang-toggle]   the button that switches the language (it shows the other language)
//   [data-menu-toggle]   the button that opens and closes the phone menu (body.menu-open)
//   .reveal              a part that gets .is-in when it enters the screen
//   form[data-demo]      a form that sends nothing; [data-demo-note] inside it is shown on submit

const root = document.documentElement;
const SWAPS = [
  ['data-en', 'data-bg', (el) => el.innerHTML, (el, v) => { el.innerHTML = v; }],
  ['data-en-ph', 'data-bg-ph', (el) => el.getAttribute('placeholder'), (el, v) => el.setAttribute('placeholder', v)],
  ['data-en-alt', 'data-bg-alt', (el) => el.getAttribute('alt'), (el, v) => el.setAttribute('alt', v)],
  ['data-en-label', 'data-bg-label', (el) => el.getAttribute('aria-label'), (el, v) => el.setAttribute('aria-label', v)],
];

function setLang(lang) {
  for (const [en, bg, read, write] of SWAPS) {
    document.querySelectorAll(`[${en}]`).forEach((el) => {
      if (!el.hasAttribute(bg)) el.setAttribute(bg, read(el) ?? '');
      write(el, el.getAttribute(lang === 'en' ? en : bg));
    });
  }
  root.lang = lang;
  document.querySelectorAll('[data-lang-toggle]').forEach((b) => {
    b.textContent = lang === 'en' ? 'БГ' : 'EN';
    b.setAttribute('aria-label', lang === 'en' ? 'Български' : 'English');
  });
  try { localStorage.setItem('ld-lang', lang); } catch {}
}

let saved = null;
try { saved = localStorage.getItem('ld-lang'); } catch {}
const asked = new URLSearchParams(location.search).get('lang');
setLang(asked === 'en' || asked === 'bg' ? asked : saved === 'en' ? 'en' : 'bg');

document.querySelectorAll('[data-lang-toggle]').forEach((b) =>
  b.addEventListener('click', () => setLang(root.lang === 'en' ? 'bg' : 'en')));

document.querySelectorAll('[data-menu-toggle]').forEach((b) => {
  b.setAttribute('aria-expanded', 'false');
  b.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    b.setAttribute('aria-expanded', String(open));
  });
});
document.querySelectorAll('nav a').forEach((a) =>
  a.addEventListener('click', () => {
    document.body.classList.remove('menu-open');
    document.querySelectorAll('[data-menu-toggle]').forEach((b) => b.setAttribute('aria-expanded', 'false'));
  }));

const parts = document.querySelectorAll('.reveal');
if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
  parts.forEach((p) => p.classList.add('is-in'));
} else {
  const seen = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add('is-in'); seen.unobserve(e.target); }
  }, { rootMargin: '0px 0px -8% 0px' });
  parts.forEach((p) => seen.observe(p));
}

document.querySelectorAll('form[data-demo]').forEach((form) =>
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const note = form.querySelector('[data-demo-note]');
    if (note) { note.hidden = false; note.focus?.(); }
  }));
