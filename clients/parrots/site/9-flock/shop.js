/* Look 9: the cart in the browser, the shop filter and the forms.
   No server yet. The cart lives in localStorage under "vv-cart". */
(function () {
  var KEY = 'vv-cart';
  var R = document.body.getAttribute('data-r') || '';
  var PHOTOS = R + '../shared/photos/shop/';
  var FREE = 60, FREE_BULKY = 100;

  function read() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } }
  function save(c) { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} paint(); }
  function num(s) { return parseFloat(String(s).replace(',', '.')) || 0; }
  function eur(n) { return n.toFixed(2).replace('.', ',') + ' €'; }
  function esc(s) { var d = document.createElement('i'); d.textContent = s; return d.innerHTML; }
  function total(c) { return c.reduce(function (s, x) { return s + x.price * x.qty; }, 0); }
  function count(c) { return c.reduce(function (s, x) { return s + x.qty; }, 0); }

  function add(el) {
    var c = read(), slug = el.dataset.slug, hit = c.filter(function (x) { return x.slug === slug; })[0];
    if (hit) hit.qty++;
    else c.push({ slug: slug, name: el.dataset.name, meta: el.dataset.meta, price: num(el.dataset.price), bulky: !!el.dataset.bulky, qty: 1 });
    save(c);
    toast('В количката: ' + el.dataset.name);
  }

  var toastEl = document.querySelector('.toast'), toastT;
  function toast(text) {
    if (!toastEl) return;
    toastEl.textContent = text; toastEl.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.hidden = true; }, 2600);
  }

  function ship(c) {
    var limit = c.some(function (x) { return x.bulky; }) ? FREE_BULKY : FREE, t = total(c);
    return { limit: limit, free: t >= limit, left: Math.max(0, limit - t), part: Math.min(1, t / limit) };
  }

  function sums(c) {
    var s = ship(c), t = total(c);
    var g = document.getElementById('sum-goods'), sh = document.getElementById('sum-ship'), tt = document.getElementById('sum-total');
    if (g) g.textContent = eur(t);
    if (sh) sh.textContent = s.free ? 'Безплатна' : 'По тарифа на куриера';
    if (tt) tt.textContent = eur(t);
    var club = document.getElementById('sum-club');
    if (club) club.textContent = 'С тази поръчка събираш ' + Math.floor(t) + ' перца в клуба.';
    var free = document.getElementById('cart-free');
    if (free) {
      free.innerHTML = '<p>' + (s.free ? 'Доставката е безплатна.' : 'Още <b>' + eur(s.left) + '</b> до безплатна доставка.') + '</p>' +
        '<span class="meter"><i style="width:' + Math.round(s.part * 100) + '%"></i></span>' +
        (s.limit === FREE_BULKY ? '<small>За поръчка с клетка прагът е 100 €.</small>' : '');
    }
  }

  function paint() {
    var c = read(), n = count(c);
    [].forEach.call(document.querySelectorAll('.cart-n'), function (b) { b.textContent = n; b.hidden = !n; });
    var fab = document.querySelector('.fab'); if (fab) fab.hidden = !n || !!document.getElementById('cart') || !!document.getElementById('order');

    var root = document.getElementById('cart');
    if (root) {
      document.getElementById('cart-empty').hidden = n > 0;
      document.getElementById('cart-full').hidden = !n;
      document.getElementById('cart-lines').innerHTML = c.map(function (x, i) {
        return '<li class="line"><a class="line-pic" href="' + R + 'produkt/' + x.slug + '/"><img src="' + PHOTOS + x.slug + '.webp" alt="" width="600" height="600"></a>' +
          '<div class="line-what"><a href="' + R + 'produkt/' + x.slug + '/">' + esc(x.name) + '</a><span>' + esc(x.meta || '') + '</span></div>' +
          '<div class="qty" role="group" aria-label="Брой"><button type="button" data-step="-1" data-i="' + i + '" aria-label="По-малко">−</button><b>' + x.qty + '</b>' +
          '<button type="button" data-step="1" data-i="' + i + '" aria-label="Още един">+</button></div>' +
          '<span class="price">' + eur(x.price * x.qty) + '</span>' +
          '<button class="line-x" type="button" data-drop="' + i + '" aria-label="Махни ' + esc(x.name) + '">×</button></li>';
      }).join('');
    }
    var lines = document.getElementById('sum-lines');
    if (lines) {
      lines.innerHTML = c.length ? c.map(function (x) {
        return '<li><img src="' + PHOTOS + x.slug + '.webp" alt="" width="600" height="600"><span>' + esc(x.name) + '<small>' + x.qty + ' бр.</small></span><b>' + eur(x.price * x.qty) + '</b></li>';
      }).join('') : '<li class="sum-none">Количката е празна. <a href="' + R + 'magazin/">Към магазина</a></li>';
    }
    sums(c);
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target.closest('[data-add], [data-step], [data-drop], #cart-demo');
    if (!t) return;
    var c = read();
    if (t.hasAttribute('data-add')) { ev.preventDefault(); add(t.closest('[data-slug]')); return; }
    if (t.hasAttribute('data-step')) {
      var x = c[+t.dataset.i]; x.qty += +t.dataset.step; if (x.qty < 1) c.splice(+t.dataset.i, 1); save(c); return;
    }
    if (t.hasAttribute('data-drop')) { c.splice(+t.dataset.drop, 1); save(c); return; }
    if (t.id === 'cart-demo') {
      save([
        { slug: 'lafeber-tropical-fruit-nutri-berries-za-koreli-i-malki-papagali', name: 'Tropical Fruit Nutri-Berries', meta: '284 гр', price: 14.26, bulky: false, qty: 1 },
        { slug: 'kupichka-hrana-voda-papagali-inoks-vintovo-zakrepvane-150ml', name: 'Купичка за храна и вода от инокс, 150 мл', meta: '80 гр', price: 2.47, bulky: false, qty: 2 }
      ]);
    }
  });

  // the order form and the sign-in forms go to the next page; nothing is sent anywhere yet
  [].forEach.call(document.querySelectorAll('form[data-done], form[data-go]'), function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      if (f.id === 'order') { try { localStorage.removeItem(KEY); } catch (e) {} location.href = f.dataset.done; return; }
      if (f.dataset.go) { location.href = f.dataset.go; return; }
      f.reset(); toast(f.dataset.done);
    });
  });

  // BOX NOW takes card only
  var order = document.getElementById('order');
  if (order) order.addEventListener('change', function () {
    var box = order.querySelector('[name=dostavka]:checked').value === 'boxnow';
    [].forEach.call(order.querySelectorAll('[name=plashtane]'), function (r) {
      var off = box && r.value !== 'karta'; r.disabled = off; r.closest('.opt').classList.toggle('off', off);
      if (box && r.value === 'karta') r.checked = true;
    });
  });

  // the contact form opens on the topic the link asked for
  var q = new URLSearchParams(location.search);
  var tema = document.querySelector('select[name=tema]');
  if (tema && q.get('tema')) tema.value = q.get('tema');

  // shop: by bird first, by shelf second
  var list = document.getElementById('goods');
  if (list) {
    var goods = [].slice.call(list.querySelectorAll('.good'));
    var birdBtns = [].slice.call(document.querySelectorAll('.pick button'));
    var shelfBtns = [].slice.call(document.querySelectorAll('.fchip'));
    var now = document.getElementById('shop-now'), empty = document.getElementById('shop-empty'), hub = document.getElementById('to-hub');
    var bird = q.get('ptica') || '', shelf = q.get('raft') || '';
    var show = function () {
      var n = 0, on = null;
      goods.forEach(function (g) {
        var ok = (!bird || (' ' + g.dataset.birds + ' ').indexOf(' ' + bird + ' ') > -1) && (!shelf || g.dataset.shelf === shelf);
        g.hidden = !ok; if (ok) n++;
      });
      birdBtns.forEach(function (b) { var is = b.dataset.bird === bird; b.setAttribute('aria-pressed', is); if (is && bird) on = b; });
      shelfBtns.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.shelf === shelf); });
      now.firstChild.nodeValue = on ? 'За ' + on.dataset.name : 'Всичко в магазина';
      now.querySelector('small').textContent = n + (n === 1 ? ' продукт' : ' продукта');
      empty.hidden = n > 0;
      hub.hidden = !on;
      if (on) { hub.href = on.dataset.hub; hub.querySelector('img').src = on.dataset.pic; hub.querySelector('b').textContent = 'Всичко за ' + on.dataset.the; }
    };
    birdBtns.forEach(function (b) { b.addEventListener('click', function () { bird = b.dataset.bird; show(); }); });
    shelfBtns.forEach(function (b) { b.addEventListener('click', function () { shelf = b.dataset.shelf; show(); }); });
    show();
  }

  // reveal on scroll, the same way as the home page
  var root = document.documentElement;
  if (!root.classList.contains('js')) {
    root.classList.add('js');
    try {
      var seen = [].slice.call(document.querySelectorAll('.rv, .step'));
      if (!('IntersectionObserver' in window)) seen.forEach(function (el) { el.classList.add('in'); });
      else {
        var io = new IntersectionObserver(function (es) {
          es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
        }, { threshold: 0.06 });
        var vh = window.innerHeight;
        seen.forEach(function (el) {
          var b = el.getBoundingClientRect();
          if (b.top < vh * 0.94 && b.bottom > 0) el.classList.add('in'); else io.observe(el);
        });
      }
    } catch (err) { root.classList.remove('js'); }
  }

  paint();
})();
