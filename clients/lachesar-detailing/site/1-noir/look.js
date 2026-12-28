// What only this look does: the services accordion, the step tabs,
// the before and after handle, the client notes arrows, Escape for the menu.
(function () {
  function all(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }
  function two(n) { return (n < 10 ? '0' : '') + n; }

  // Moves focus along a row of buttons with the arrow keys, Home and End.
  function arrows(buttons, onMove) {
    buttons.forEach(function (b, n) {
      b.addEventListener('keydown', function (e) {
        var to = -1;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') to = (n + 1) % buttons.length;
        else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') to = (n - 1 + buttons.length) % buttons.length;
        else if (e.key === 'Home') to = 0;
        else if (e.key === 'End') to = buttons.length - 1;
        if (to < 0) return;
        e.preventDefault();
        buttons[to].focus();
        if (onMove) onMove(to);
      });
    });
  }

  // Services: one column (or row, on a phone) is open.
  all('[data-cols]').forEach(function (box) {
    var cols = all('.col', box);
    var tabs = cols.map(function (c) { return c.querySelector('.col-tab'); });
    function open(i) {
      cols.forEach(function (c, n) {
        c.classList.toggle('is-open', n === i);
        tabs[n].setAttribute('aria-expanded', n === i ? 'true' : 'false');
      });
    }
    tabs.forEach(function (tab, n) {
      tab.addEventListener('click', function () { open(n); });
    });
    arrows(tabs);
  });

  // Process: the tabs switch the stage block and move the marker.
  all('[data-steps]').forEach(function (box) {
    var list = box.querySelector('.tabs');
    var tabs = all('.tab', box);
    var panels = all('.stage', box);
    var zig = box.querySelector('.zig');
    if (!list || !tabs.length) return;
    function show(i) {
      tabs.forEach(function (tab, n) {
        var on = n === i;
        tab.setAttribute('aria-selected', on ? 'true' : 'false');
        tab.tabIndex = on ? 0 : -1;
        panels[n].hidden = !on;
      });
      if (zig) zig.style.setProperty('--i', i);
    }
    list.setAttribute('role', 'tablist');
    tabs.forEach(function (tab, n) {
      tab.setAttribute('role', 'tab');
      panels[n].setAttribute('role', 'tabpanel');
      panels[n].setAttribute('aria-labelledby', tab.id);
      tab.addEventListener('click', function () { show(n); });
    });
    arrows(tabs, show);
    list.hidden = false;
    show(0);
  });

  // Proof: the handle follows the pointer and the arrow keys; a case swaps the picture.
  all('[data-proof]').forEach(function (box) {
    var ba = box.querySelector('.ba');
    var range = ba.querySelector('input');
    var pics = all('img', ba);
    var cases = all('.case', box);
    var held = false;
    function set(v) {
      v = Math.max(0, Math.min(100, v));
      range.value = v;
      ba.style.setProperty('--pos', v + '%');
    }
    function at(e) {
      var r = ba.getBoundingClientRect();
      set((e.clientX - r.left) / r.width * 100);
    }
    range.addEventListener('input', function () { set(Number(range.value)); });
    ba.addEventListener('pointerdown', function (e) {
      held = true;
      if (ba.setPointerCapture) ba.setPointerCapture(e.pointerId);
      at(e);
    });
    ba.addEventListener('pointermove', function (e) { if (held) at(e); });
    ['pointerup', 'pointercancel'].forEach(function (name) {
      ba.addEventListener(name, function () { held = false; });
    });
    cases.forEach(function (btn) {
      btn.addEventListener('click', function () {
        cases.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        pics.forEach(function (p) { p.src = btn.getAttribute('data-src'); });
        set(50);
      });
    });
  });

  // Client notes: the arrows change the quote, the count and the progress line.
  all('[data-quotes]').forEach(function (box) {
    var items = all('.q', box);
    var count = box.querySelector('[data-count]');
    var bar = box.querySelector('.q-bar');
    var prev = box.querySelector('[data-prev]');
    var next = box.querySelector('[data-next]');
    var i = 0;
    if (!items.length) return;
    function show(n) {
      i = (n + items.length) % items.length;
      items.forEach(function (q, k) { q.hidden = k !== i; });
      if (count) count.textContent = two(i + 1) + ' / ' + two(items.length);
      if (bar) bar.style.setProperty('--i', i);
    }
    if (prev) prev.addEventListener('click', function () { show(i - 1); });
    if (next) next.addEventListener('click', function () { show(i + 1); });
    show(0);
  });

  // Escape closes the full-screen menu.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !document.body.classList.contains('menu-open')) return;
    var toggle = document.querySelector('[data-menu-toggle]');
    if (toggle) { toggle.click(); toggle.focus(); }
  });
})();
