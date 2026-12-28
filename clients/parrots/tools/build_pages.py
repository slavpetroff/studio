#!/usr/bin/env python3
"""Writes every inner page of look 9 as plain HTML.

Data: brief/products.json (the live shop) and brief/texts.json (the owner's own words,
read from his live site). The short texts in this file are ours; they follow
brief/content.md. Design rules: brief/DESIGN.md. Run: python3 tools/build_pages.py
"""
import json
import re
from html import escape as e
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
LOOK = ROOT / "site" / "9-flock"
PHOTOS = ROOT / "site" / "shared" / "photos"
GOODS = json.loads((ROOT / "brief" / "products.json").read_text(encoding="utf-8"))
TEXTS = json.loads((ROOT / "brief" / "texts.json").read_text(encoding="utf-8"))
BY_SLUG = {g["slug"]: g for g in GOODS}

PHONE, PHONE_HREF, MAIL = "0890 369 201", "tel:+359890369201", "valnistivalnenia@gmail.com"
FB, IG = "https://www.facebook.com/Babyparrotsvv", "https://www.instagram.com/baby_parrots_vv"


def svg(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'


ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>')
PLUS = svg('<path d="M12 5v14M5 12h14"/>')
BAG = svg('<path d="M6 8h12l1 12H5L6 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>')
USER = svg('<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>')
TRUCK = svg('<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="17" cy="18" r="1.6"/>')
BACK = svg('<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5 4 9l4 4"/>')
CARD = svg('<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>')
PHONE_I = svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2Z"/>')
MAIL_I = svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>')
FEATHER = svg('<path d="M20 4c-7 0-12 4-12 10v3"/><path d="M20 4c0 7-4 12-10 12H8"/><path d="M4 20l8-8"/>')

SHELVES = [("hrani", "Храна"), ("dom", "Клетка и кацалки"), ("igra", "Игра")]
SHELF_NAME = dict(SHELVES)

# One entry per bird that has its own shop page. Texts in "tips" are sentences from the
# owner's care guide for that bird.
BIRDS = {
    "valnist": dict(
        slug="valnist-papagal", name="Вълнист папагал", short="Вълнист", the="вълнистия", one="вълнист",
        h1='Всичко за <mark>вълнистия</mark> <mark>папагал.</mark>', it="него", its="му",
        face="quiz-valnist.webp", pic="valnist-papagal-fifi.webp",
        pic_alt="Зелено-жълт вълнист папагал, кацнал на люлка с цветни дървени мъниста",
        cut="gen/stand-valnist.webp",
        lead="Малък по размер, но с голям характер.",
        facts=[("17–20 см", "дължина на тялото"), ("30–40 г", "тегло"), ("7–15 години", "при подходящи грижи")],
        tips=dict(
            hrani="Хранене само със семена често води до недостиг на определени витамини и минерали и до прекомерен прием на мазнини.",
            dom="При избора на клетка е добре да се предпочита по-голяма хоризонтална дължина, а не само височина. Кацалките да са естествени, с различен диаметър.",
            igra="Играчките трябва да насърчават движение, търсене на храна, изследване и безопасно дъвчене. Не бива клетката да се претрупва."),
        reads=["valnisto-papagalche-u-doma", "valnisti-papagali-otglezhdane-grizhi", "rachno-hranen-papagal"],
        review=True),
    "korela": dict(
        slug="korela", name="Корела", short="Корела", the="корелата", one="корела",
        h1='Всичко за <mark>корелата.</mark>', it="нея", its="ѝ",
        face="quiz-korela.webp", pic="korela-anna.webp",
        pic_alt="Корела с жълто гребенче", cut="gen/stand-korela.webp",
        lead="Нежен характер, изразително гребенче и мелодичен глас.",
        facts=[("30–33 см", "дължина с опашката"), ("80–120 г", "тегло"), ("15–20 години", "понякога повече")],
        tips=dict(
            hrani="При домашно отглеждане храненето трябва да бъде балансирано, тъй като еднообразните семенни диети могат да доведат до затлъстяване и хранителни дефицити.",
            dom="Разстоянието между решетките трябва да бъде подходящо за размера на птицата, обикновено около 1,3–1,6 см. Необходими са естествени кацалки с различен диаметър.",
            igra="Необходими са безопасни играчки, възможности за търсене на храна и редовно движение извън клетката."),
        reads=["rachno-hranen-papagal"], review=True),
    "pirura": dict(
        slug="pirura-molina", name="Пирура молина", short="Пирура", the="пирурата", one="пирура",
        h1='Всичко за <mark>пирурата.</mark>', it="нея", its="ѝ",
        face="quiz-pirura.webp", pic="pirura-molina-ananas.webp",
        pic_alt="Пирура молина ананас, кацнала на рамо", cut="gen/stand-pirura.webp",
        lead="Игрива, интелигентна и изпълнена с енергия.",
        facts=[("25–26 см", "дължина"), ("60–80 г", "тегло"), ("15–25 години", "понякога повече")],
        tips=dict(
            hrani="Основата на менюто трябва да бъде балансирана храна, подходяща за малки и средни папагали. Слънчогледовите семки и мазните ядки не трябва да доминират в менюто.",
            dom="За една птица е разумно да се търси клетка с размери поне около 80 × 60 × 90 см, като това не замества ежедневното свободно движение.",
            igra="Играчките трябва да се проверяват редовно за опасни части, разнищени влакна и повредени елементи."),
        reads=["rachno-hranen-papagal"], review=False),
    "nerazdelka": dict(
        slug="nerazdelka", name="Неразделка", short="Неразделка", the="неразделката", one="неразделка",
        h1='Всичко за <mark>неразделката.</mark>', it="нея", its="ѝ",
        face="quiz-nerazdelka.webp", pic="nerazdelki-na-klon.webp",
        pic_alt="Две неразделки с оранжеви глави, кацнали на клон", cut="gen/stand-nerazdelki.webp",
        lead="Ярки цветове, силен характер и забележителна социална природа.",
        facts=[("14–15 см", "дължина"), ("40–60 г", "тегло"), ("10–15 години", "понякога повече")],
        tips=dict(
            hrani="При домашно отглеждане е необходима разнообразна и балансирана диета. Мазните семена не трябва да бъдат основна част от храненето.",
            dom="За двойка е препоръчително жилище с хоризонтална дължина поне около 100 см. Разстоянието между решетките обикновено е около 1–1,2 см.",
            igra="Необходими са естествени кацалки, безопасни играчки за дъвчене, възможности за търсене на храна и редовно летене в обезопасено помещение."),
        reads=["rachno-hranen-papagal"], review=False),
}
# The care guides in the breeding centre: the four above and the owner's own selection line.
GUIDES = [
    ("valnist", "valnist-papagal", "Вълнист папагал", "valnisti-papagali-bial-i-sin.webp", "Бял вълнист папагал на ръка и син вълнист папагал на въже"),
    ("selekcia", "valnist-selekcia", "Вълнист папагал селекция „Вълнисти Вълнения“", "valnist-papagal-selekciya-zhalt-na-klon.webp", "Жълт селекционен вълнист папагал с разрошена глава, кацнал на клон"),
    ("korela", "korela", "Корела", "korela-lutino-na-shaha.webp", "Жълта корела лутино разглежда фигурите на шахматна дъска"),
    ("pirura", "pirura-molina", "Пирура молина", "pirura-molina-ananas.webp", "Пирура молина ананас, кацнала на рамо"),
    ("nerazdelka", "nerazdelka", "Неразделка", "nerazdelki-na-klon.webp", "Две неразделки с оранжеви глави, кацнали на клон"),
]
ARTICLES = [
    ("valnisto-papagalche-u-doma", 2, "Нов папагал", ["valnist"]),
    ("rachno-hranen-papagal", 3, "Ръчно хранене", ["valnist", "korela", "pirura", "nerazdelka"]),
    ("valnisti-papagali-otglezhdane-grizhi", 1, "Отглеждане", ["valnist"]),
]
RIGHTS = [
    ("dostavka", "dostavka", "Доставка", TRUCK, "Безплатна над 60 €. За клетки и обемни пратки: над 100 €."),
    ("vrashtane", "vazstanovyavane", "Връщане и възстановяване на суми", BACK, "14 дни право на отказ, без да посочваш причина."),
    ("obshti-usloviya", "obshti-usloviya", "Общи условия", CARD, "Поръчка, плащане, рекламации и законови права."),
    ("poveritelnost", "poveritelnost", "Поверителност", USER, "Какви данни пазим и за какво ги ползваме."),
]


# ---------------------------------------------------------------- small helpers
def dash(t):
    return t.replace(" - ", " – ")


def tx(t):
    return e(dash(t), quote=False)


_dims = {}


def dims(rel):
    if rel not in _dims:
        with Image.open(PHOTOS / rel) as im:
            _dims[rel] = im.size
    w, h = _dims[rel]
    return f'width="{w}" height="{h}"'


# Where the subject is in a photo, for frames that crop it. Without this a crest or a head is cut off.
FOCUS = {"korela-anna.webp": "50% 0%", "korela-lutino-na-shaha.webp": "78% 6%", "svetlio-s-valnisti-papagali-bambuk.webp": "45% 0%"}


def img(p, rel, alt="", cls="", lazy=True):
    c = f' class="{cls}"' if cls else ""
    lz = ' loading="lazy"' if lazy else ""
    fo = f' style="object-position:{FOCUS[rel]}"' if rel in FOCUS else ""
    return f'<img{c} src="{p}{rel}"{lz} {dims(rel)}{fo} alt="{e(alt)}">'


def money(x):
    return f"{x:.2f}".replace(".", ",")


def crumbs(*parts):
    out = []
    for i, (label, href) in enumerate(parts):
        out.append(f'<a href="{href}">{e(label)}</a>' if href else f"<span>{e(label)}</span>")
    return '<p class="crumbs">' + '<i aria-hidden="true">›</i>'.join(out) + "</p>"


def head(title, desc, r, p):
    return f"""<!DOCTYPE html>
<html lang="bg">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="icon" type="image/png" href="{p}gen/favicon.png">
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Nunito:ital,wght@0,600;0,700;0,800;0,900;1,700&family=Playfair+Display:wght@900&display=swap&subset=cyrillic" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
<link rel="stylesheet" href="{r}pages.css">
</head>
<body data-r="{r}">

<a class="skip" href="#main">Към съдържанието</a>
"""


MENU = [("shop", "Магазин", "magazin/"), ("birds", "Развъдник", "razvadnik/"), ("read", "Статии", "statii/"),
        ("us", "За нас", "za-nas/"), ("contact", "Контакти", "kontakti/")]


def top(r, p, cur=""):
    links = "".join(
        f'<a href="{r}{href}"{" aria-current=" + chr(34) + "page" + chr(34) if key == cur else ""}>{label}</a>'
        for key, label, href in MENU)
    return f"""
  <header class="top">
    <a class="brand" href="{r}index.html" aria-label="Вълнисти Вълнения, начало">
      <img class="brand-logo" src="{p}logo.png" width="631" height="240" alt="">
    </a>
    <nav class="menu" aria-label="Основно меню">
      {links}
      <a class="menu-m" href="{r}kolichka/">Количка</a>
      <a class="menu-m" href="{r}vhod/">Профил</a>
    </nav>
    <span class="top-end">
      <a class="cart" href="{r}kolichka/">{BAG}Количка<b class="cart-n" hidden></b></a>
      <a class="me" href="{r}vhod/" aria-label="Профил">{USER}</a>
      <a class="ask" href="{r}kontakti/">Имаш въпрос?</a>
    </span>
  </header>
"""


def foot(r, p):
    hubs = "".join(f'<a href="{r}za/{b["slug"]}/">За {b["the"]}</a>' for b in BIRDS.values())
    guides = "".join(f'<a href="{r}razvadnik/{slug}/">{e(name.split(" „")[0] if key != "selekcia" else "Вълнист селекция")}</a>'
                     for key, slug, name, _, _ in GUIDES)
    rights = "".join(f'<a href="{r}prava/{slug}/">{label}</a>' for slug, _, label, _, _ in RIGHTS)
    return f"""
<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand">
        <a class="brand" href="{r}index.html" aria-label="Вълнисти Вълнения, начало">
          <img class="brand-logo" src="{p}logo.png" width="631" height="240" alt="">
        </a>
        <p>Магазин и развъден център за папагали. С любов към птиците и хората, които ги обичат.</p>
        <div class="foot-social">
          <a href="{FB}">Facebook</a>
          <a href="{IG}">Instagram</a>
        </div>
      </div>
      <nav aria-label="Магазин по птица">
        <h3>Магазин по птица</h3>
        {hubs}
        <a href="{r}magazin/">Целият магазин</a>
      </nav>
      <nav aria-label="Развъдник">
        <h3>Развъдник</h3>
        <a href="{r}razvadnik/">Как растат птиците</a>
        {guides}
      </nav>
      <nav aria-label="Твоите права">
        <h3>Твоите права</h3>
        {rights}
        <a href="{r}klub/">Клуб и перца</a>
      </nav>
    </div>
    <div class="foot-low">
      <p>© „Вълнисти Вълнения“ ЕООД · ЕИК 208978283</p>
      <span>
        <a href="{r}statii/">Статии</a>
        <a href="{r}za-nas/">За нас</a>
        <a href="{r}kontakti/">Контакти</a>
        <a href="{r}prava/">Твоите права</a>
      </span>
    </div>
  </div>
</footer>
<a class="fab" href="{r}kolichka/" hidden>{BAG}<b class="cart-n"></b><span class="sr">Количка</span></a>
<p class="toast" role="status" aria-live="polite" hidden></p>
<script src="{r}shop.js"></script>
"""


def write(folder, title, desc, cur, hero, rest="", plain=False):
    """One page. hero goes inside the white card with the menu; rest follows it."""
    depth = 0 if not folder else folder.strip("/").count("/") + 1
    r = "../" * depth
    p = r + "../shared/photos/"
    hero_html = hero(r, p) if callable(hero) else hero
    rest_html = rest(r, p) if callable(rest) else rest
    cls = "pg step pg-plain" if plain else "pg step"
    html = head(title + " · Вълнисти Вълнения", desc, r, p) + f"""
<main id="main" class="in">
  <section class="{cls}">
    <div class="pg-card">{top(r, p, cur)}{hero_html}
    </div>
  </section>
{rest_html}
</main>
{foot(r, p)}
</body>
</html>
"""
    out = LOOK / folder
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")


def good(g, r, p, tag="li"):
    brand = f'<span class="good-brand">{e(g["brand"])}</span>' if g["brand"] else ""
    bulky = "1" if g["shelf"] == "dom" and "летк" in g["name"] else ""
    return (
        f'<{tag} class="good" data-shelf="{g["shelf"]}" data-birds="{" ".join(g["birds"])}" data-slug="{g["slug"]}" '
        f'data-name="{e(g["short"])}" data-meta="{e(g["meta"])}" data-price="{g["price"]}" data-bulky="{bulky}">'
        f'<span class="good-pic"><img src="{p}shop/{g["slug"]}.webp" loading="lazy" width="600" height="600" alt=""></span>'
        f'<div class="good-body">{brand}<h3><a href="{r}produkt/{g["slug"]}/">{e(g["short"])}</a></h3>'
        f'<span class="good-meta">{e(g["meta"])}</span>'
        f'<div class="good-foot"><span class="price">{g["price"]} € <small>с ДДС</small></span>'
        f'<button class="add" type="button" data-add aria-label="Сложи в количката: {e(g["short"])}">{PLUS}</button></div></div></{tag}>'
    )


def keep(r):
    return f"""
      <ul class="keep">
        <li><a href="{r}prava/dostavka/">{TRUCK}<span><b>Безплатна доставка над 60 €</b>За клетки и обемни пратки: над 100 €.</span></a></li>
        <li><a href="{r}prava/vrashtane/">{BACK}<span><b>14 дни право на връщане</b>Как става и кога връщаме сумата.</span></a></li>
        <li><a href="{r}prava/obshti-usloviya/">{CARD}<span><b>Плащаш както ти е удобно</b>Наложен платеж, банков превод или карта.</span></a></li>
      </ul>"""


def pick_links(r, p, current=""):
    out = ['<ul class="pick" aria-label="Избери птица">']
    for key, b in BIRDS.items():
        cur = ' aria-current="page"' if key == current else ""
        out.append(f'<li><a href="{r}za/{b["slug"]}/"{cur}><span class="pick-face"><img src="{p}gen/{b["face"]}" width="1024" height="1024" alt=""></span>{b["short"]}</a></li>')
    out.append("</ul>")
    return "\n        ".join(out)


def article_meta(slug):
    bl = TEXTS["articles"][slug]
    title = next(b[1] for b in bl if b[0] == "h1").strip()
    ps = [b[1] for b in bl if b[0] == "p"]
    m = re.match(r"(.+? г\.)\s*(\d+)", ps[1])
    return dict(title=dash(title).replace(" – ", ": "), lead=ps[0].strip(), date=m.group(1), mins=m.group(2))


def reads(r, p, slugs):
    out = ['<ul class="reads">']
    for slug, n, label, _ in ARTICLES:
        if slug in slugs:
            out.append(f'<li class="rv"><a href="{r}statii/{slug}/"><img src="{p}statia-{n}.jpg" loading="lazy" alt="" width="300" height="300">'
                       f'<span><small>{label}</small>{e(article_meta(slug)["title"])}</span>{ARROW}</a></li>')
    out.append("</ul>")
    return "\n".join(out)


def faq(pairs):
    return '<div class="faq">' + "".join(
        f"<details><summary>{tx(q)}</summary>{''.join(f'<p>{tx(a)}</p>' for a in ans)}</details>" for q, ans in pairs) + "</div>"


def render(blocks, p="", imgmap=None, labels=False, h2="h2", h3="h3"):
    """Blocks of the owner's text to HTML. Returns (html, contents)."""
    out, toc, i, n = [], [], 0, 0
    while i < len(blocks):
        k, t = blocks[i][0], blocks[i][1]
        if k == "h2":
            n += 1
            toc.append((f"r-{n}", dash(t)))
            out.append(f'<{h2} id="r-{n}">{tx(t)}</{h2}>')
        elif k == "h3":
            out.append(f"<{h3}>{tx(t)}</{h3}>")
        elif k == "p":
            m = re.match(r"^([^:.!?]{3,42}): (.+)$", t, flags=re.S) if labels else None
            out.append(f"<p><b>{tx(m.group(1))}:</b> {tx(m.group(2))}</p>" if m else f"<p>{tx(t)}</p>")
        elif k == "li":
            items = []
            while i < len(blocks) and blocks[i][0] == "li":
                items.append(f"<li>{tx(blocks[i][1])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif k == "q":
            pairs = []
            while i < len(blocks) and blocks[i][0] == "q":
                q, ans = blocks[i][1], []
                i += 1
                while i < len(blocks) and blocks[i][0] in ("p", "a"):
                    ans.append(blocks[i][1])
                    i += 1
                pairs.append((q, ans))
            out.append(faq(pairs))
            continue
        elif k in ("dt", "dd"):
            rows = []
            while i + 1 < len(blocks) and blocks[i][0] == "dt":
                rows.append(f"<div><dt>{tx(blocks[i][1])}</dt><dd>{tx(blocks[i + 1][1])}</dd></div>")
                i += 2
            out.append('<dl class="pd-facts">' + "".join(rows) + "</dl>")
            continue
        elif k in ("th", "td"):
            ths, tds = [], []
            while i < len(blocks) and blocks[i][0] in ("th", "td"):
                (ths if blocks[i][0] == "th" else tds).append(tx(blocks[i][1]))
                i += 1
            c = len(ths) or 2
            body = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in tds[j:j + c]) + "</tr>" for j in range(0, len(tds), c))
            out.append('<table class="tbl"><thead><tr>' + "".join(f"<th>{x}</th>" for x in ths) + f"</tr></thead><tbody>{body}</tbody></table>")
            continue
        elif k == "img" and imgmap and t in imgmap:
            out.append(f'<figure>{img(p, imgmap[t], blocks[i][2] if len(blocks[i]) > 2 else "")}</figure>')
        elif k == "quote":
            out.append(f"<blockquote>{tx(t)}</blockquote>")
        i += 1
    return "\n".join(out), toc


def toc_html(toc, label="На тази страница"):
    return (f'<nav class="toc" aria-label="{label}"><b>{label}</b><ol>'
            + "".join(f'<li><a href="#{i}">{tx(t)}</a></li>' for i, t in toc) + "</ol></nav>")


def bird_parts(key):
    bl = TEXTS["birds"][key]
    lead = next(b[1] for b in bl if b[0] == "p")
    a = next(i for i, b in enumerate(bl) if b[0] == "h2" and b[1].startswith("Основни характеристики"))
    z = next(i for i, b in enumerate(bl) if b[0] == "h2" and b[1].startswith("Свободни"))
    first = next(i for i, b in enumerate(bl) if b[0] == "h2")
    intro = [b for b in bl[first + 1:a] if b[0] == "p"]
    facts, i = [], a + 1
    while i + 1 < len(bl) and bl[i][0] == "dt":
        facts.append((bl[i][1], bl[i + 1][1]))
        i += 2
    body = [b for b in bl[i:z] if b[0] != "img"]
    qa, j = [], 0
    while j < len(body):
        if body[j][0] == "q":
            q, ans = body[j][1], []
            j += 1
            while j < len(body) and body[j][0] == "p":
                ans.append(body[j][1])
                j += 1
            qa.append((q, ans))
        else:
            j += 1
    return dict(lead=lead, intro=intro, facts=facts, body=body, faq=qa)


def last_card(r, p, b, guide_slug):
    return f"""
  <section class="last">
    <div class="wrap">
      <div class="land rv">
        <div class="land-text">
          <p class="land-kicker">А ако още нямаш {b["one"]}?</p>
          <p class="land-line">В момента няма свободни птици от този вид. Пиши ни и ще ти кажем кога очакваме следващите, както и какво да подготвиш дотогава.</p>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}kontakti/?tema=ptica">Попитай кога ще има {ARROW}</a>
            <a class="pill" href="{r}razvadnik/">Как ги отглеждаме</a>
          </div>
          <p class="land-love">при нас птицата не е просто продукт</p>
        </div>
        {img(p, b["cut"], "", "last-bird")}
      </div>
    </div>
  </section>"""


def closing(r, p, kicker, line, links, bird, love=""):
    love = f'<p class="land-love">{love}</p>' if love else ""
    return f"""
  <section class="last">
    <div class="wrap">
      <div class="land rv">
        <div class="land-text">
          <p class="land-kicker">{kicker}</p>
          <p class="land-line">{line}</p>
          <div class="land-links">{links}</div>
          {love}
        </div>
        {img(p, bird, "", "last-bird")}
      </div>
    </div>
  </section>"""


REVIEW = """
      <figure class="learn-say rv">
        <blockquote class="quote">
          <p>„Имам няколко ръчно хранени папагалчета от тях, както вълнисти, така и корели. Всички те са в отлично здраве, изключително социални и продължават да търсят човека, независимо, че са част от едно по-голямо ято. Не веднъж съм получавала и ценни съвети за отглеждането им, което всъщност е много важно.“</p>
          <footer><b>Nikolina Radivoeva</b><span>отзив във Facebook</span></footer>
        </blockquote>
      </figure>"""


# ---------------------------------------------------------------- all for one bird
def hub(key):
    b = BIRDS[key]
    mine = [g for g in GOODS if key in g["birds"]]
    parts = bird_parts(key)
    titles = {"hrani": ("Храна", "Какво да има <mark>в купичката.</mark>"),
              "dom": ("Дом", "Клетка, кацалки <mark>и купички.</mark>"),
              "igra": ("Игра", "За да има <mark>какво да прави.</mark>")}

    def hero(r, p):
        facts = "".join(f"<li><b>{v}</b><span>{l}</span></li>" for v, l in b["facts"])
        return f"""
      <div class="hub-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Магазин", r + "magazin/"), (b["name"], None))}
          <h1>{b["h1"]}</h1>
          <p class="pg-lead">{b["lead"]} Тук е само това, което е за {b["it"]}: храната, домът и играта {b["its"]}.</p>
          <ul class="facts">{facts}</ul>
          {pick_links(r, p, key)}
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, b["pic"], b["pic_alt"], lazy=False)}
        </div>
      </div>"""

    def rest(r, p):
        blocks = []
        for sk, (label, title) in titles.items():
            items = [g for g in mine if g["shelf"] == sk]
            shown = items[:4]
            more = (f'<p class="shelf-more rv"><a class="more" href="{r}magazin/?ptica={key}&amp;raft={sk}">Виж всичките {len(items)} за {b["the"]} {ARROW}</a></p>'
                    if len(items) > len(shown) else "")
            note = ""
            if not items:
                note = f'<p class="shelf-note rv">На този рафт още няма продукти за {b["it"]}. <a class="more" href="{r}kontakti/?tema=produkt">Питай ни какво ползваме ние</a></p>'
            tile = ""
            if 0 < len(shown) < 4:
                tile = (f'<li class="good-ask"><p><b>Каталогът расте.</b>Пълният рафт се подрежда в момента. Питай ни какво ползваме ние за {b["the"]}.</p>'
                        f'<a class="more" href="{r}kontakti/?tema=produkt">Питам за продукт {ARROW}</a>'
                        f'<img src="{p}gen/{b["face"]}" loading="lazy" width="1024" height="1024" alt=""></li>')
            goods = f'<ul class="goods rv">{"".join(good(g, r, p) for g in shown)}{tile}</ul>' if shown else ""
            blocks.append(f"""
      <section class="shelf" aria-labelledby="shelf-{sk}">
        <div class="shelf-head">
          <div class="rv">
            <span class="shelf-n">{label}</span>
            <h2 id="shelf-{sk}">{title}</h2>
          </div>
          <p class="tip rv"><b>От нашето ръководство</b>{b["tips"][sk]}</p>
        </div>
        {goods}
        {more}{note}
      </section>""")
        more_reads = f'<p class="shelf-more rv"><a class="more" href="{r}statii/">Всички статии {ARROW}</a></p>' if len(b["reads"]) < 3 else ""
        return f"""
  <div class="shelves">
    <div class="wrap">{"".join(blocks)}
      {keep(r)}
    </div>
  </div>

  <section class="learn">
    <div class="wrap">
      <div class="learn-grid">
        <div>
          <h2 class="rv">Знанието е <mark>първата грижа.</mark></h2>
          {reads(r, p, b["reads"])}
          {more_reads}
        </div>
        <div>
          <h3 class="faq-h rv">Питат ни най-често</h3>
          <div class="rv">{faq(parts["faq"][:4])}</div>
          <p class="shelf-more rv"><a class="more" href="{r}razvadnik/{b["slug"]}/">Цялото ръководство за {b["the"]} {ARROW}</a></p>
        </div>
      </div>
      {REVIEW if b["review"] else ""}
    </div>
  </section>
{last_card(r, p, b, b["slug"])}"""

    write(f"za/{b['slug']}", f"Всичко за {b['the']}" + (" папагал" if key == "valnist" else ""),
          f"Храна, клетка, кацалки и играчки, подбрани само за {b['name'].lower()}. Със съветите на хора, които отглеждат птици всеки ден.",
          "shop", hero, rest)


# ---------------------------------------------------------------- shop
def shop():
    def hero(r, p):
        picks = ['<ul class="pick" aria-label="За коя птица">',
                 '<li class="pick-all"><button type="button" data-bird="" aria-pressed="true"><span class="pick-face">Всички</span>Всички птици</button></li>']
        for key, b in BIRDS.items():
            picks.append(f'<li><button type="button" data-bird="{key}" data-name="{e(b["name"].lower())}" data-the="{b["the"]}" data-hub="{r}za/{b["slug"]}/" '
                         f'data-pic="{p}{b["pic"]}" aria-pressed="false"><span class="pick-face"><img src="{p}gen/{b["face"]}" width="1024" height="1024" alt=""></span>{b["short"]}</button></li>')
        picks.append("</ul>")
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Магазин", None))}
      <h1>За коя птица <mark>пазаруваш?</mark></h1>
      <p class="pg-lead">Избери я и ще видиш само това, което е за нея. Без да се чудиш дали размерът, храната или играчката са подходящи.</p>
      {"".join(picks)}"""

    def rest(r, p):
        chips = '<button class="fchip" type="button" data-shelf="" aria-pressed="true">Всичко</button>' + "".join(
            f'<button class="fchip" type="button" data-shelf="{k}" aria-pressed="false">{n}</button>' for k, n in SHELVES)
        return f"""
  <section class="shop" aria-label="Продукти">
    <div class="wrap">
      <a class="to-hub" id="to-hub" href="{r}za/valnist-papagal/" hidden>
        <img src="{p}valnist-papagal-fifi.webp" alt="" width="120" height="120">
        <span><b>Всичко за вълнистия</b>Рафтовете, статиите и съветите на едно място.</span>{ARROW}
      </a>
      <div class="shop-bar">
        <h2 class="shop-now" id="shop-now" aria-live="polite">Всичко в магазина<small>{len(GOODS)} продукта</small></h2>
        <div class="fchips" role="group" aria-label="Рафт">{chips}</div>
      </div>
      <ul class="goods" id="goods">
        {"".join(good(g, r, p) for g in GOODS)}
      </ul>
      <p class="shop-empty" id="shop-empty" hidden>На този рафт още няма продукти за тази птица. <a class="more" href="{r}kontakti/?tema=produkt">Питай ни какво ползваме ние</a></p>
      <p class="shelf-note">Пълният каталог се подрежда в момента.</p>
      {keep(r)}
    </div>
  </section>
""" + closing(r, p, "Не си сигурен какво ѝ трябва?",
              "Кажи ни каква птица имаш и къде живее. Ще ти кажем какво ползваме ние за същата птица.",
              f'<a class="btn btn-ink" href="{r}kontakti/?tema=produkt">Питам за продукт {ARROW}</a><a class="pill" href="{r}statii/">Статиите ни</a>',
              "gen/stand-nerazdelki.webp", "по-добре един въпрос, отколкото грешна клетка")

    write("magazin", "Магазин за папагали", "Избери птицата си и виж само храните, клетките, кацалките и играчките, които са за нея.", "shop", hero, rest)


# ---------------------------------------------------------------- product
def product(g):
    t = TEXTS["products"][g["slug"]]
    tabs = {x["name"]: x for x in t["tabs"]}
    title = dash(t["h1"])
    line = " · ".join(x for x in (g["brand"], g["meta"]) if x)
    desc_blocks = tabs.get("Описание", {}).get("blocks", [])
    use = tabs.get("Начин на употреба", {}).get("blocks", [])
    use_text = [b for b in use if b[0] not in ("q", "a")]
    use_faq = [b for b in use if b[0] in ("q", "a")]
    comp = tabs.get("Състав", {}).get("blocks", [])

    def hero(r, p):
        fors = "".join(f'<li><a href="{r}za/{BIRDS[k]["slug"]}/"><img src="{p}gen/{BIRDS[k]["face"]}" alt="" width="1024" height="1024">{BIRDS[k]["name"]}</a></li>'
                       for k in BIRDS if k in g["birds"])
        points = "".join(f"<li>{tx(x)}</li>" for x in t["points"][:6])
        short = g["short"] if len(g["short"]) < 46 else g["short"][:44].rsplit(" ", 1)[0] + "…"
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Магазин", r + "magazin/"), (SHELF_NAME[g["shelf"]], f"{r}magazin/?raft={g['shelf']}"), (short, None))}
      <div class="pd good-data" data-slug="{g["slug"]}" data-name="{e(g["short"])}" data-meta="{e(g["meta"])}" data-price="{g["price"]}" data-bulky="{"1" if g["shelf"] == "dom" and "летк" in g["name"] else ""}">
        <div class="pd-pic"><img src="{p}shop/{g["slug"]}.webp" width="600" height="600" alt="{e(title)}"></div>
        <div>
          <h1>{tx(title)}</h1>
          <p class="pd-brand">{e(line)}</p>
          <ul class="pd-points">{points}</ul>
          <div class="pd-buy">
            <span class="price">{g["price"]} € <small>с ДДС</small></span>
            <button class="btn btn-ink" type="button" data-add>В количката {ARROW}</button>
          </div>
          <div class="pd-for">
            <h2>За кои птици е</h2>
            <ul>{fors}</ul>
          </div>
        </div>
      </div>
      {keep(r)}"""

    fb = BIRDS[next((k for k in BIRDS if k in g["birds"]), "valnist")]

    def rest(r, p):
        secs = []
        if desc_blocks:
            first = desc_blocks[0]
            body = desc_blocks[1:] if first[0] == "h3" else desc_blocks
            lead = f"<h2>{tx(first[1])}</h2>" if first[0] == "h3" else "<h2>Описание</h2>"
            secs.append(f'<div class="pd-sec prose rv">{lead}{render(body)[0]}</div>')
        if use_text:
            secs.append(f'<div class="pd-sec prose rv"><h2>Как се ползва</h2>{render(use_text, labels=True)[0]}</div>')
        if use_faq:
            secs.append(f'<div class="pd-sec rv"><h2>Питат ни най-често</h2>{render(use_faq)[0]}</div>')
        if comp:
            aside = f'<aside class="pd-sec pd-side prose rv" aria-label="Състав"><h2>Състав</h2>{render(comp, labels=True)[0]}</aside>'
        else:
            names = ", ".join(BIRDS[k]["name"].lower() for k in BIRDS if k in g["birds"])
            rows = [("Марка", g["brand"]), ("Тегло", g["meta"]), ("Рафт", SHELF_NAME[g["shelf"]]), ("За", names)]
            aside = ('<aside class="pd-sec pd-side rv" aria-label="Накратко"><h2>Накратко</h2><dl class="pd-facts">'
                     + "".join(f"<div><dt>{k}</dt><dd>{e(v)}</dd></div>" for k, v in rows if v) + "</dl></aside>")
        same = [x for x in GOODS if x["slug"] != g["slug"] and set(x["birds"]) & set(g["birds"])]
        other = [x for x in same if x["shelf"] != g["shelf"]]
        near = [x for x in same if x["shelf"] == g["shelf"]]
        k = sum(ord(c) for c in g["slug"])
        pickd = ([other[(k + i * 7) % len(other)] for i in range(2)] if other else []) + ([near[(k + i * 5) % len(near)] for i in range(2)] if near else [])
        seen, withs = set(), []
        for x in pickd + other + near:
            if x["slug"] not in seen and len(withs) < 4:
                seen.add(x["slug"])
                withs.append(x)
        return f"""
  <section class="pd-more">
    <div class="wrap pd-cols">
      <div>{"".join(secs)}</div>
      {aside}
    </div>
  </section>

  <section class="pd-with">
    <div class="wrap">
      <h2 class="rv">Върви добре <mark>с него</mark></h2>
      <ul class="goods rv">
        {"".join(good(x, r, p) for x in withs)}
      </ul>
    </div>
  </section>
""" + closing(r, p, "Чудиш се дали е за твоята птица?",
              "Питай ни, преди да поръчаш. Отговаряме лично и казваме честно, ако нещо не е за нея.",
              f'<a class="btn btn-ink" href="{r}kontakti/?tema=produkt">Питам за този продукт {ARROW}</a><a class="pill" href="{r}za/{fb["slug"]}/">Всичко за {fb["the"]}</a>',
              fb["cut"])

    write(f"produkt/{g['slug']}", title, (t["points"][0] if t["points"] else g["name"]), "shop", hero, rest)


# ---------------------------------------------------------------- cart, order, account
def cart():
    def hero(r, p):
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Магазин", r + "magazin/"), ("Количка", None))}
      <h1>Твоята <mark>количка.</mark></h1>
      <div class="cartp" id="cart" data-shop="{r}magazin/" data-next="{r}porachka/" data-club="{r}klub/">
        <div class="cart-empty" id="cart-empty">
          {img(p, "gen/valnist-koshnica.webp", "", "cart-bird")}
          <div>
            <p class="cart-empty-t">Още е празна.</p>
            <p>Избери птицата си и ще видиш само това, което е за нея.</p>
            {pick_links(r, p)}
            <p class="demo"><button type="button" id="cart-demo">Покажи с примерни продукти</button></p>
          </div>
        </div>
        <div class="cart-full" id="cart-full" hidden>
          <ul class="lines" id="cart-lines"></ul>
          <aside class="sum" aria-label="Обобщение">
            <div class="free" id="cart-free"></div>
            <dl>
              <div><dt>Продукти</dt><dd id="sum-goods"></dd></div>
              <div><dt>Доставка</dt><dd id="sum-ship"></dd></div>
              <div class="sum-total"><dt>Общо</dt><dd id="sum-total"></dd></div>
            </dl>
            <p class="sum-club">{FEATHER}<span id="sum-club"></span></p>
            <a class="btn btn-ink" href="{r}porachka/">Към поръчката {ARROW}</a>
            <p class="sum-note">Цените са с ДДС. Точната цена на доставката виждаш, щом избереш къде да пристигне.</p>
          </aside>
        </div>
      </div>
      {keep(r)}"""

    write("kolichka", "Количка", "Продуктите, които си избрал, и колко остава до безплатна доставка.", "shop", hero, plain=True)


def field(label, name, typ="text", auto="", req=True, half=False, ph=""):
    star = ' <i aria-hidden="true">*</i>' if req else ""
    return (f'<label class="field{" half" if half else ""}"><span>{label}{star}</span>'
            f'<input type="{typ}" name="{name}"{" autocomplete=" + chr(34) + auto + chr(34) if auto else ""}{" required" if req else ""}{" placeholder=" + chr(34) + ph + chr(34) if ph else ""}></label>')


def option(name, value, title, note, checked=False):
    return (f'<label class="opt"><input type="radio" name="{name}" value="{value}"{" checked" if checked else ""}>'
            f'<span><b>{title}</b>{note}</span></label>')


def checkout():
    def hero(r, p):
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Количка", r + "kolichka/"), ("Поръчка", None))}
      <h1>Три стъпки <mark>и е твоя.</mark></h1>
      <form class="order" id="order" data-done="{r}porachka/gotovo/" novalidate>
        <div class="order-steps">
          <fieldset class="ostep">
            <legend><i>1</i>За кого е</legend>
            <div class="fields">
              {field("Име и фамилия", "ime", auto="name")}
              {field("Телефон", "telefon", "tel", "tel", half=True)}
              {field("E-mail", "imeyl", "email", "email", half=True)}
            </div>
            <p class="hint">След поръчката ти звъним на този телефон, за да я потвърдим.</p>
          </fieldset>
          <fieldset class="ostep">
            <legend><i>2</i>Къде да пристигне</legend>
            <div class="opts">
              {option("dostavka", "ofis", "Офис на Pigeon Express", "Тук можеш да прегледаш пратката, преди да платиш.", True)}
              {option("dostavka", "avtomat", "Автомат на Pigeon Express", "Взимаш я, когато ти е удобно.")}
              {option("dostavka", "adres", "До твоя адрес", "С куриер на Pigeon Express.")}
              {option("dostavka", "boxnow", "Автомат на BOX NOW", "Само с карта онлайн. Пратки до 20 кг. Безплатно до 31 януари 2027 г.")}
            </div>
            <div class="fields">
              {field("Населено място", "grad", auto="address-level2", half=True)}
              {field("Офис, автомат или адрес", "adres", auto="street-address", half=True)}
            </div>
            <p class="hint">Потвърдените поръчки предаваме на куриера до 2 работни дни. Птиците не пътуват с куриер.</p>
          </fieldset>
          <fieldset class="ostep">
            <legend><i>3</i>Как плащаш</legend>
            <div class="opts">
              {option("plashtane", "nalozhen", "Наложен платеж", "Плащаш на куриера, в офиса или на автомата.", True)}
              {option("plashtane", "karta", "С карта онлайн", "През myPOS. Изпращаме след потвърждение на плащането.")}
              {option("plashtane", "prevod", "Банков превод", "Данните за превода идват с потвърждението.")}
            </div>
            <label class="field"><span>Бележка към поръчката</span><textarea name="belezhka" rows="3"></textarea></label>
          </fieldset>
        </div>
        <aside class="sum" aria-label="Твоята поръчка">
          <h2>Твоята поръчка</h2>
          <ul class="sum-lines" id="sum-lines"></ul>
          <dl>
            <div><dt>Продукти</dt><dd id="sum-goods"></dd></div>
            <div><dt>Доставка</dt><dd id="sum-ship"></dd></div>
            <div class="sum-total"><dt>Общо</dt><dd id="sum-total"></dd></div>
          </dl>
          <label class="tick"><input type="checkbox" name="uslovia" required><span>Приемам <a href="{r}prava/obshti-usloviya/">общите условия</a> и знам, че имам <a href="{r}prava/vrashtane/">14 дни право на отказ</a>.</span></label>
          <button class="btn btn-ink" type="submit">Потвърждавам поръчката {ARROW}</button>
          <p class="sum-note">Данните ползваме само за тази поръчка. Подробностите са в <a href="{r}prava/poveritelnost/">политиката за поверителност</a>.</p>
        </aside>
      </form>"""

    write("porachka", "Поръчка", "Данни, доставка и плащане на една страница.", "shop", hero, plain=True)

    def done(r, p):
        return f"""
      <div class="done">
        {img(p, "gen/valnist-kolet.webp", "", "done-bird", lazy=False)}
        <div>
          <h1>Поръчката <mark>е при нас.</mark></h1>
          <p class="pg-lead">Скоро ти звъним, за да я потвърдим. После я предаваме на куриера до 2 работни дни.</p>
          <ol class="next">
            <li><b>Обаждаме се</b>Потвърждаваме продуктите и адреса.</li>
            <li><b>Изпращаме</b>Получаваш съобщение с номер, по който следиш пратката.</li>
            <li><b>Проверяваш я</b>Ако нещо не е наред, казваш на куриера и ни звъниш същия ден.</li>
          </ol>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}statii/">Нещо за четене дотогава {ARROW}</a>
            <a class="pill" href="{r}magazin/">Обратно в магазина</a>
          </div>
        </div>
      </div>"""

    write("porachka/gotovo", "Поръчката е приета", "Какво следва след поръчката.", "shop", done, plain=True)


def login():
    def hero(r, p):
        return f"""
      <div class="sign">
        <div class="sign-form">
          <h1>Добре дошъл <mark>отново.</mark></h1>
          <p class="pg-lead">Влез, за да видиш поръчките и перцата си.</p>
          <form class="fields" data-go="{r}profil/">
            {field("E-mail", "imeyl", "email", "email")}
            {field("Парола", "parola", "password", "current-password")}
            <button class="btn btn-ink" type="submit">Вход {ARROW}</button>
          </form>
          <p class="sign-alt">Нямаш профил? <a class="more" href="{r}registraciya/">Създай го за минута</a></p>
        </div>
        <div class="sign-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, "valnist-papagal-na-raka.webp", "Вълнист папагал, кацнал на ръка", lazy=False)}
        </div>
      </div>"""

    write("vhod", "Вход", "Вход в профила: поръчки, адреси и перца от клуба.", "me", hero, plain=True)

    def reg(r, p):
        return f"""
      <div class="sign">
        <div class="sign-form">
          <h1>Профил <mark>за минута.</mark></h1>
          <p class="pg-lead">За да следиш поръчките си и да не пишеш адреса всеки път.</p>
          <form class="fields" data-go="{r}profil/">
            {field("Име и фамилия", "ime", auto="name")}
            {field("E-mail", "imeyl", "email", "email")}
            {field("Парола", "parola", "password", "new-password")}
            <label class="tick"><input type="checkbox" name="klub"><span>Искам и бюлетина на клуба. Спирам го от профила си, когато реша.</span></label>
            <button class="btn btn-ink" type="submit">Създавам профил {ARROW}</button>
          </form>
          <p class="sum-note">С профила приемаш <a href="{r}prava/obshti-usloviya/">общите условия</a> и се запознаваш с <a href="{r}prava/poveritelnost/">политиката за поверителност</a>.</p>
          <p class="sign-alt">Вече имаш профил? <a class="more" href="{r}vhod/">Вход</a></p>
        </div>
        <div class="perk-card">
          {img(p, "gen/perca.webp", "", "perk-art", lazy=False)}
          <h2>С профила <mark>получаваш</mark></h2>
          <ul class="perks">
            <li>{FEATHER}<span><b>10 перца подарък</b>Още с регистрацията.</span></li>
            <li>{BAG}<span><b>1 перце за всяко евро</b>100 перца са 1 € отстъпка.</span></li>
            <li>{TRUCK}<span><b>Адресът е запомнен</b>Следващата поръчка става с два клика.</span></li>
          </ul>
        </div>
      </div>"""

    write("registraciya", "Създай профил", "Профил за поръчките, адресите и перцата от клуба.", "me", reg, plain=True)


def account():
    orders = [("№ 1042", "2 декември 2026", "Доставена", ["lafeber-tropical-fruit-nutri-berries-za-koreli-i-malki-papagali"]),
              ("№ 1017", "9 ноември 2026", "Доставена", [GOODS[5]["slug"], GOODS[20]["slug"]])]

    def hero(r, p):
        rows = []
        for num, date, state, slugs in orders:
            total = sum(float(BY_SLUG[s]["price"].replace(",", ".")) for s in slugs)
            pics = "".join(f'<img src="{p}shop/{s}.webp" width="600" height="600" alt="{e(BY_SLUG[s]["short"])}" loading="lazy">' for s in slugs)
            rows.append(f'<li><span class="ord-pics">{pics}</span><span class="ord-what"><b>{num}</b>{date}</span>'
                        f'<span class="ord-state">{state}</span><span class="price">{money(total)} €</span>'
                        f'<a class="more" href="{r}kolichka/">Поръчай пак</a></li>')
        return f"""
      <p class="sample">Примерен профил. Данните са измислени, за да се види как изглежда.</p>
      <div class="acct-top">
        <div>
          <h1>Здравей, <mark>Мария.</mark></h1>
          <p class="pg-lead">Тук са поръчките, перцата и птицата ти.</p>
        </div>
        <nav class="acct-nav" aria-label="Профил">
          <a href="#porachki" aria-current="true">Поръчки</a><a href="#pertsa">Перца</a><a href="#ptica">Моята птица</a><a href="#danni">Данни</a><a href="{r}vhod/">Изход</a>
        </nav>
      </div>
      <div class="acct">
        <section class="acard acard-wide" id="porachki" aria-labelledby="a-ord">
          <h2 id="a-ord">Поръчки</h2>
          <ul class="orders">{"".join(rows)}</ul>
        </section>
        <section class="acard acard-sun" id="pertsa" aria-labelledby="a-club">
          <h2 id="a-club">Перца</h2>
          <p class="big">240 <small>перца = 2,40 € отстъпка</small></p>
          <div class="meter" role="img" aria-label="Използвани 300 от 500 перца до Ниво 2"><i style="width:60%"></i></div>
          <p>Ниво 1. Използвани 300 от 500 перца до Ниво 2.</p>
          <a class="more" href="{r}klub/">Как работят перцата {ARROW}</a>
        </section>
        <section class="acard" id="ptica" aria-labelledby="a-bird">
          <h2 id="a-bird">Моята птица</h2>
          <a class="mybird" href="{r}za/valnist-papagal/"><span class="pick-face"><img src="{p}gen/quiz-valnist.webp" width="1024" height="1024" alt=""></span>
            <span><b>Вълнист папагал</b>Всичко за него на едно място {ARROW}</span></a>
          <a class="more" href="{r}magazin/">Смени или добави птица</a>
        </section>
        <section class="acard" id="danni" aria-labelledby="a-data">
          <h2 id="a-data">Данни и адрес</h2>
          <dl class="pd-facts">
            <div><dt>Име</dt><dd>Мария Петрова</dd></div>
            <div><dt>Доставка</dt><dd>Офис на Pigeon Express, София</dd></div>
            <div><dt>Бюлетин</dt><dd>Включен</dd></div>
          </dl>
          <a class="more" href="#danni">Промени</a>
        </section>
      </div>"""

    write("profil", "Профил", "Поръчки, перца и данни.", "me", hero, plain=True)


# ---------------------------------------------------------------- breeding centre
def breeding():
    par = [b[1] for b in TEXTS["pages"]["papagali"]]
    reg_i = par.index("Регистриран животновъден обект")
    reg = par[reg_i + 1:reg_i + 5]

    def hero(r, p):
        return f"""
      <div class="hub-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Развъдник", None))}
          <h1>Грижа като у дома, <mark>със стандарт.</mark></h1>
          <p class="pg-lead">Птиците ни растат между дома и голямата ферма: с вниманието на дом и с правилата на стопанство. Целта е здрава, ръчно хранена птица, която става добър домашен любимец.</p>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}kontakti/?tema=ptica">Попитай за птица {ARROW}</a>
            <a class="pill pill-line" href="#vidove">Видовете</a>
          </div>
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, "svetlio-v-razvadnika.webp", "Светльо в развъдника с вълнисти папагали на ръцете, рамото и главата", lazy=False)}
        </div>
      </div>"""

    def rest(r, p):
        cards = []
        for key, slug, name, pic, alt in GUIDES:
            parts = bird_parts(key)
            f = dict(parts["facts"])
            size = next((v for k, v in f.items() if k.startswith("Дължина")), "")
            life = f.get("Продължителност на живота", "")
            shop_key = "valnist" if key == "selekcia" else key
            cards.append(f"""
        <li class="kind rv">
          <a class="kind-pic" href="{r}razvadnik/{slug}/" tabindex="-1" aria-hidden="true">{img(p, pic, "")}</a>
          <div class="kind-body">
            <h3><a href="{r}razvadnik/{slug}/">{e(name)}</a></h3>
            <p>{tx(parts["lead"])}</p>
            <p class="kind-facts">{tx(size)} · {tx(life)}</p>
            <p class="kind-state">В момента няма свободни</p>
            <div class="kind-links"><a class="more" href="{r}razvadnik/{slug}/">Ръководството {ARROW}</a>
              <a class="more" href="{r}za/{BIRDS[shop_key]["slug"]}/">Всичко за {BIRDS[shop_key]["it"]} в магазина</a></div>
          </div>
        </li>""")
        cards.append(f"""
        <li class="kind kind-ask rv">
          <div class="kind-body">
            <h3>Търсиш друг вид?</h3>
            <p>Видовете при нас са повече от тези пет. Питай ни за птицата, която търсиш.</p>
            <div class="kind-links"><a class="btn btn-ink" href="{r}kontakti/?tema=ptica">Питам за птица {ARROW}</a></div>
          </div>
          {img(p, "gen/bust-lutino.webp", "", "kind-peek")}
        </li>""")
        return f"""
  <section class="std">
    <div class="wrap sideby">
      <h2 class="sideby-head rv">Четири неща, <mark>от които не отстъпваме.</mark></h2>
      <ul class="std-list sideby-body">
        <li class="rv"><b>Ръчно хранене</b><p>Малките свикват с човека от първите си дни.</p>
          <a class="more" href="{r}statii/rachno-hranen-papagal/">Ръчно хранен папагал {ARROW}</a></li>
        <li class="rv"><b>Подбор на двойките</b><p>Развъждаме селективно. Родителите се избират внимателно.</p></li>
        <li class="rv"><b>Ваксинация</b><p>Птиците ни се ваксинират.</p></li>
        <li class="rv"><b>Пробиотици</b><p>Те са част от храненето им.</p></li>
      </ul>
      {img(p, "gen/pilenca.webp", "", "perched std-birds")}
    </div>
  </section>

  <section class="kinds" id="vidove">
    <div class="wrap">
      <h2 class="rv">Видовете, <mark>с които работим.</mark></h2>
      <ul class="kind-list">{"".join(cards)}
      </ul>
    </div>
  </section>

  <section class="reg">
    <div class="wrap sideby">
      <h2 class="sideby-head rv">Регистриран <mark>животновъден обект.</mark></h2>
      <div class="prose sideby-body rv">{"".join(f"<p>{tx(x)}</p>" for x in reg)}</div>
      {img(p, "gen/stand-dvoika.webp", "", "perched reg-birds")}
    </div>
  </section>

  <section class="last">
    <div class="wrap">
      <div class="land rv">
        <div class="land-text">
          <p class="land-kicker">Птиците идват на сезони.</p>
          <p class="land-line">Понякога се чака до шест месеца. Кажи ни коя птица искаш. Ще ти кажем кога я очакваме и какво да подготвиш дотогава.</p>
          <ul class="plain">
            <li>Птиците се предават лично. Не пътуват с куриер.</li>
            <li>Цената на папагалчетата е при запитване.</li>
          </ul>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}kontakti/?tema=ptica">Попитай кога ще има {ARROW}</a>
            <a class="pill" href="{r}magazin/">Подготви дома дотогава</a>
          </div>
          <p class="land-love">при нас птицата не е просто продукт</p>
        </div>
        {img(p, "gen/stand-korela.webp", "", "last-bird")}
      </div>
    </div>
  </section>"""

    write("razvadnik", "Развъдник", "Как растат птиците във „Вълнисти Вълнения“: ръчно хранене, подбор, ветеринарен контрол. Видове и кога ги очакваме.", "birds", hero, rest)


def guide(key, slug, name, pic, alt):
    parts = bird_parts(key)
    shop_key = "valnist" if key == "selekcia" else key
    b = BIRDS[shop_key]
    body, toc = render(parts["body"])

    def hero(r, p):
        facts = "".join(f"<div><dt>{tx(k)}</dt><dd>{tx(v)}</dd></div>" for k, v in parts["facts"])
        return f"""
      <div class="hub-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Развъдник", r + "razvadnik/"), (name.split(" „")[0] if key != "selekcia" else "Вълнист селекция", None))}
          <h1 class="h1-s">{tx(name)}</h1>
          <p class="pg-lead">{tx(parts["lead"])}</p>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}za/{b["slug"]}/">Всичко за {b["it"]} в магазина {ARROW}</a>
            <a class="pill pill-line" href="{r}kontakti/?tema=ptica">Попитай кога ще има</a>
          </div>
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, pic, alt, lazy=False)}
        </div>
      </div>
      <dl class="specs">{facts}</dl>"""

    def rest(r, p):
        intro = "".join(f"<p>{tx(x[1])}</p>" for x in parts["intro"])
        return f"""
  <section class="read">
    <div class="wrap read-grid">
      {toc_html(toc, "В ръководството")}
      <article class="prose">
        <div class="prose-lead">{intro}</div>
        {body}
      </article>
    </div>
  </section>
{last_card(r, p, b, slug)}"""

    write(f"razvadnik/{slug}", name, parts["lead"], "birds", hero, rest)


# ---------------------------------------------------------------- articles
def articles():
    def hero(r, p):
        return f"""
      <div class="hero-perch">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Статии", None))}
          <h1>За да разбираш папагала си <mark>малко по-добре.</mark></h1>
          <p class="pg-lead">Пишем това, което казваме на всеки, който ни пита. Всяка статия свършва с нещата, които наистина ти трябват.</p>
        </div>
        {img(p, "gen/klon-dvoika.webp", "", "perch", lazy=False)}
      </div>"""

    def rest(r, p):
        cards = []
        for slug, n, label, birds in ARTICLES:
            m = article_meta(slug)
            cards.append(f"""
        <li class="post rv">
          <a class="post-pic" href="{r}statii/{slug}/" tabindex="-1" aria-hidden="true"><img src="{p}statia-{n}.jpg" loading="lazy" width="300" height="300" alt=""></a>
          <div>
            <p class="post-meta"><b>{label}</b>{m["date"]} · {m["mins"]} мин. четене</p>
            <h2><a href="{r}statii/{slug}/">{e(m["title"])}</a></h2>
            <p>{tx(m["lead"])}</p>
            <a class="more" href="{r}statii/{slug}/">Прочети {ARROW}</a>
          </div>
        </li>""")
        return f"""
  <section class="posts">
    <div class="wrap">
      <ul class="post-list">{"".join(cards)}
      </ul>
    </div>
  </section>
""" + closing(r, p, "Имаш въпрос, за който още не сме писали?",
              "Питай ни. Отговаряме лично, както на всеки, който ни пише.",
              f'<a class="btn btn-ink" href="{r}kontakti/?tema=grizha">Задавам въпрос {ARROW}</a><a class="pill" href="{r}magazin/">Магазин по птица</a>',
              "gen/korela-kniga.webp")

    write("statii", "Статии", "Статии за отглеждане, хранене и опитомяване на папагали от хора, които ги отглеждат всеки ден.", "read", hero, rest)

    for slug, n, label, birds in ARTICLES:
        bl = TEXTS["articles"][slug]
        m = article_meta(slug)
        shots = [(b[1], re.search(r"snimka-(\d)-statia", b[1])) for b in bl if b[0] == "img"]
        imgmap = {src: "statii/statia-%d-%s.webp" % (n, m2.group(1)) for src, m2 in shots if m2}
        start = next(i for i, b in enumerate(bl) if b[0] == "img") + 1
        body, toc = render(bl[start:], imgmap=imgmap)

        def hero(r, p, m=m, n=n, label=label):
            return f"""
      <div class="hub-top art-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Статии", r + "statii/"), (label, None))}
          <h1 class="h1-s">{e(m["title"])}</h1>
          <p class="pg-lead">{tx(m["lead"])}</p>
          <p class="post-meta">{m["date"]} · {m["mins"]} мин. четене</p>
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          <img src="{p}statia-{n}.jpg" width="300" height="300" alt="">
        </div>
      </div>"""

        def rest(r, p, body=body, toc=toc, birds=birds):
            body2 = body.replace('src="statii/', f'src="{p}statii/')
            if len(birds) == 1:
                b = BIRDS[birds[0]]
                mine = [g for g in GOODS if birds[0] in g["birds"]]
                one = [next((g for g in mine if g["shelf"] == s), None) for s, _ in SHELVES]
                extra = [g for g in mine if g["shelf"] == "igra"][1:2]
                goods = "".join(good(g, r, p) for g in [x for x in one if x] + extra)
                shelf = f"""
      <h2 class="rv">От статията <mark>към рафта.</mark></h2>
      <p class="pg-lead rv">Това е за {b["the"]}: подбрано от нас, по същите правила, за които чете.</p>
      <ul class="goods rv">{goods}</ul>
      <p class="shelf-more rv"><a class="more" href="{r}za/{b["slug"]}/">Всичко за {b["the"]} {ARROW}</a></p>"""
            else:
                shelf = f"""
      <h2 class="rv">От статията <mark>към рафта.</mark></h2>
      <p class="pg-lead rv">Избери птицата си и виж само това, което е за нея.</p>
      {pick_links(r, p)}"""
            return f"""
  <section class="read">
    <div class="wrap read-grid">
      {toc_html(toc, "В статията")}
      <article class="prose">{body2}</article>
    </div>
  </section>
  <section class="shelves after-read">
    <div class="wrap">{shelf}
    </div>
  </section>
""" + closing(r, p, "Остана ли нещо неясно?",
              "Питай ни. Отговаряме лично, както на всеки, който ни пише.",
              f'<a class="btn btn-ink" href="{r}kontakti/?tema=grizha">Задавам въпрос {ARROW}</a><a class="pill" href="{r}statii/">Още статии</a>',
              BIRDS[birds[0]]["cut"] if len(birds) == 1 else "gen/korela-kniga.webp")

        write(f"statii/{slug}", m["title"], m["lead"], "read", hero, rest)


# ---------------------------------------------------------------- about, contact, rights, club
def about():
    ps = [b[1] for b in TEXTS["pages"]["za-nas"] if b[0] == "p"]
    story = [x for x in ps if len(x) > 120][:7]
    gallery = [("korela-na-pianoto.webp", "Корела, кацнала на пиано"), ("valnist-papagal-sarce.webp", "Вълнист папагал"),
               ("pirura-molina-iris.webp", "Пирура молина"), ("korela-chete-kniga.webp", "Корела, кацнала на отворена книга"),
               ("dva-valnisti-papagala.webp", "Два вълнисти папагала"), ("korela-na-kitarata.webp", "Корела на китара"),
               ("valnist-papagal-sin.webp", "Син вълнист папагал"), ("korela-na-masata.webp", "Корела на масата")]

    def hero(r, p):
        return f"""
      <div class="hub-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("За нас", None))}
          <h1>Когато любовта към птиците стане <mark>начин на живот.</mark></h1>
          <p class="pg-lead">{tx(story[0].split(". ")[0])}. Започна с любовта към птиците.</p>
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, "svetlio-s-valnisti-papagali-bambuk.webp", "Светльо от „Вълнисти Вълнения“ с вълнисти папагали на ръката, рамото и очилата", lazy=False)}
        </div>
      </div>"""

    def rest(r, p):
        pics = "".join(f"<li>{img(p, f, a)}</li>" for f, a in gallery)
        return f"""
  <section class="read story">
    <div class="wrap story-grid">
      <article class="prose prose-big">
        {"".join(f"<p>{tx(x)}</p>" for x in story[1:])}
        <p class="sign-line">Реални хора. Реални грижи. Истински истории.</p>
      </article>
      <figure class="story-pic rv">{img(p, "svetlio-v-razvadnika.webp", "Светльо в развъдника с вълнисти папагали на ръцете, рамото и главата")}</figure>
    </div>
  </section>

  <section class="shots">
    <div class="wrap">
      <h2 class="rv">Животът на папагалите <mark>при нас</mark> и в новите им семейства.</h2>
      <ul class="shot-list rv">{pics}</ul>
    </div>
  </section>

  <section class="last">
    <div class="wrap">
      <div class="land rv">
        <div class="land-text">
          <p class="land-kicker">Накъде вървим.</p>
          <p class="land-line">Днес работим с малки и средни папагали. Следват и други декоративни птици. Един ден: голям развъдник с отделна част за всеки вид.</p>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}razvadnik/">Как растат птиците ни {ARROW}</a>
            <a class="pill" href="{r}kontakti/">Пиши ни</a>
          </div>
        </div>
        {img(p, "gen/korela-kniga.webp", "", "last-bird")}
      </div>
    </div>
  </section>"""

    write("za-nas", "За нас", "Как започнаха „Вълнисти Вълнения“ и в какво вярваме.", "us", hero, rest)


def contact():
    def hero(r, p):
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Контакти", None))}
      <div class="talk">
        <div>
          <h1>Имаш въпрос? <mark>Тук сме.</mark></h1>
          <p class="pg-lead">Коя птица ти подхожда, с какво да я храниш, каква клетка ѝ трябва. Питай ни спокойно. Отговаряме лично.</p>
          <ul class="ways">
            <li><a href="{PHONE_HREF}">{PHONE_I}<span><b>{PHONE}</b>Най-бързо е по телефона.</span></a></li>
            <li><a href="mailto:{MAIL}">{MAIL_I}<span><b>{MAIL}</b>За по-дълги въпроси и снимки.</span></a></li>
            <li><a href="{FB}">{USER}<span><b>Facebook и Instagram</b>Там са и новите ни птици.</span></a></li>
          </ul>
          <p class="hint">Имаш зоомагазин или купуваш на едро? Избери темата „За зоомагазини“.</p>
        </div>
        <form class="fields talk-form" id="talk" data-done="Благодарим. Ще ти отговорим скоро.">
          {field("Име", "ime", auto="name", half=True)}
          {field("Телефон", "telefon", "tel", "tel", req=False, half=True)}
          {field("E-mail", "imeyl", "email", "email", half=True)}
          <label class="field half"><span>Тема</span><select name="tema">
            <option value="ptica">Запитване за птица</option><option value="produkt">Запитване за продукт</option>
            <option value="grizha">Съвет за грижа</option><option value="vrashtane">Връщане на продукт</option>
            <option value="magazini">За зоомагазини</option><option value="drugo">Друго</option></select></label>
          <label class="field"><span>Съобщение <i aria-hidden="true">*</i></span><textarea name="saobshtenie" rows="5" required placeholder="Коя птица те интересува и какъв е домът, в който ще живее?"></textarea></label>
          <p class="sum-note">Данните от формата ползваме само за да ти отговорим. Подробностите са в <a href="{r}prava/poveritelnost/">политиката за поверителност</a>.</p>
          <button class="btn btn-ink" type="submit">Изпращам {ARROW}</button>
        </form>
      </div>"""

    def rest(r, p):
        return f"""
  <section class="firm">
    <div class="wrap sideby">
      <div class="sideby-head rv">
        <h2>Данни <mark>за търговеца.</mark></h2>
        <p class="pg-lead">Фирмата, която стои зад магазина и развъдника.</p>
      </div>
      <dl class="firm-cards sideby-body rv">
        <div><dt>Фирма</dt><dd>„Вълнисти Вълнения“ ЕООД</dd></div>
        <div><dt>ЕИК · ДДС №</dt><dd>208978283 · BG208978283</dd></div>
        <div><dt>Адрес</dt><dd>с. Драгичево 2351, ул. „Васил Априлов“ № 13, обл. Перник</dd></div>
        <div><dt>Птиците</dt><dd>Предават се лично. Не пътуват с куриер.</dd></div>
      </dl>
      {img(p, "gen/valnist-plik.webp", "", "perched firm-bird")}
    </div>
  </section>"""

    write("kontakti", "Контакти", "Телефон, e-mail и форма за въпроси към „Вълнисти Вълнения“.", "contact", hero, rest)


def policy(blocks):
    body = [b for b in blocks if b[0] not in ("img", "h1")]
    sub = body[0][1] if body and body[0][0] == "p" else ""
    return sub, body[1:] if sub else body


def rights():
    def hero(r, p):
        cards = "".join(f'<li><a href="{r}prava/{slug}/">{icon}<span><b>{label}</b>{note}</span>{ARROW}</a></li>' for slug, _, label, icon, note in RIGHTS)
        return f"""
      {crumbs(("Начало", r + "index.html"), ("Твоите права", None))}
      <h1>Твоите права, <mark>казани ясно.</mark></h1>
      <p class="pg-lead">Преди да поръчаш, е добре да знаеш как пристига пратката, как се връща продукт и кога получаваш парите си обратно.</p>
      <ul class="rights">{cards}</ul>
      <ul class="plain plain-2">
        <li><b>14 дни</b> да се откажеш, без да посочваш причина.</li>
        <li><b>До 14 дни</b> връщаме цялата сума, с първата доставка.</li>
        <li><b>Не се връщат</b> отворени храни, витамини и лакомства.</li>
        <li><b>Дефектен или сгрешен продукт</b> заменяме за наша сметка.</li>
      </ul>
      <div class="land-links">
        <a class="btn btn-ink" href="{r}kontakti/?tema=vrashtane">Заявка за връщане {ARROW}</a>
        <a class="pill pill-line" href="{PHONE_HREF}">{PHONE}</a>
      </div>"""

    write("prava", "Твоите права", "Доставка, 14-дневно право на връщане, възстановяване на суми и общи условия.", "", hero, plain=True)

    for slug, key, label, icon, note in RIGHTS:
        sub, body = policy(TEXTS["pages"][key])
        html, toc = render(body)

        def hero(r, p, label=label, sub=sub):
            return f"""
      {crumbs(("Начало", r + "index.html"), ("Твоите права", r + "prava/"), (label, None))}
      <h1 class="h1-s">{e(label)}</h1>
      <p class="pg-lead">{tx(sub)}</p>"""

        def rest(r, p, html=html, toc=toc):
            return f"""
  <section class="read">
    <div class="wrap read-grid">
      {toc_html(toc)}
      <article class="prose">{html}</article>
    </div>
  </section>"""

        write(f"prava/{slug}", label, sub or note, "", hero, rest)


def club():
    bl = [b for b in TEXTS["pages"]["programa-za-loyalnost"] if b[0] not in ("img", "h1")]
    first = next(i for i, b in enumerate(bl) if b[0] == "h2")
    body, toc = render(bl[first:])

    def hero(r, p):
        return f"""
      <div class="hub-top">
        <div>
          {crumbs(("Начало", r + "index.html"), ("Клуб", None))}
          <h1>Пазаруваш. <mark>Събираш перца.</mark></h1>
          <p class="pg-lead">Клубът е безплатен. С всяка покупка събираш перца и ги превръщаш в отстъпка за следващата.</p>
          <ul class="facts">
            <li><b>1 € = 1 перце</b><span>при всяка покупка</span></li>
            <li><b>100 перца = 1 €</b><span>отстъпка в количката</span></li>
            <li><b>10 перца</b><span>подарък при регистрация</span></li>
          </ul>
          <div class="land-links">
            <a class="btn btn-ink" href="{r}registraciya/">Влизам в клуба {ARROW}</a>
            <a class="pill pill-line" href="{r}profil/">Моите перца</a>
          </div>
        </div>
        <div class="hub-pic">
          <div class="leaf" aria-hidden="true"></div>
          {img(p, "valnisti-papagali-bial-i-sin.webp", "Бял вълнист папагал на ръка и син вълнист папагал на въже", lazy=False)}
        </div>
      </div>"""

    def rest(r, p):
        return f"""
  <section class="read">
    <div class="wrap read-grid">
      {toc_html(toc)}
      <article class="prose">{body}</article>
    </div>
  </section>"""

    write("klub", "Клуб „Вълнисти Вълнения“", "Програма за лоялност: перца, нива и отстъпки.", "me", hero, rest)


if __name__ == "__main__":
    for k in BIRDS:
        hub(k)
    shop()
    for g in GOODS:
        product(g)
    cart()
    checkout()
    login()
    account()
    breeding()
    for row in GUIDES:
        guide(*row)
    articles()
    about()
    contact()
    rights()
    club()
    print("ok", sum(1 for _ in LOOK.rglob("index.html")), "pages")
