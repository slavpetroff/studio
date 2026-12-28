# Design system of look 9 (the chosen look)

CLASS: REFERENCE · Last updated: 2026-12-15

The rules that every page of `site/9-flock/` follows. The values live in
`site/9-flock/style.css` (`:root` and the shared parts) and `site/9-flock/pages.css`
(the inner pages). This file says what each value is for. If a value changes, change the
CSS first, then this file.

## The idea in one line

A clean, friendly shop led by the bird: you pick your bird and see only what is for it.
Warm and hand-made, like a note from the breeder. Never a cold catalogue.

## Colour

Taken from the bird and from the owner's logo: green of the body, yellow of the head,
old gold of the logo.

| Token | Value | Use |
|---|---|---|
| `--paper` | `#f6f9ec` | Page background. |
| `--white` | `#fff` | Cards, fields, the menu bar. |
| `--tint` | `#e2f0c8` | A section that holds products or cards. Footer. |
| `--green` | `#74bb33` | The leaf behind a photo. The "Имаш въпрос?" button. Meters. |
| `--green-deep` | `#2f7716` | Hand-written words. Small icons. Hover of the dark button. |
| `--sun` | `#f8d840` | The marker under one phrase. Selected state. The one yellow card per page. |
| `--butter` | `#fcf3c9` | A calm band for facts about the company (registered object, company data). |
| `--gold` / `--gold-ink` | `#b88a2a` / `#7a580b` | Small labels in capitals. Never body text. |
| `--ink` | `#16301b` | Text. The 3px border. The main button. |
| `--soft` | `#3c5440` | Second-level text. |
| `--line` | ink at 16% | The 2px border of small cards and fields. |

Rules:
- Light only. No dark sections.
- Yellow is the accent. One yellow card (`.land`) per page, at the end. Yellow also marks
  what is selected (bird, option, filter).
- Text on yellow is always `--ink`. Green text on yellow fails contrast.

## Bands

A page is a hero card, then bands: sheets that lie on each other.

- Every band after the hero has a round top and lies 1 × `--r` over the band before it. So a
  round corner always shows the band before, never the page behind. No band has a round bottom.
- Two neighbours never have the same colour. Order of use: tint, white, butter, paper.
- The footer is tint. So the last band of a page is never tint: it is paper with the yellow
  card, or white, or butter.
- The rule lives in `pages.css` ("Round four"): `main.in > *` and `main.in + .foot`.

## Type

| Role | Font | Notes |
|---|---|---|
| All text | Nunito 600 to 900 | Headings 900, line-height 1.04, letter-spacing -0.02em. |
| The human voice | Caveat 700 (`--hand`) | Short lines only: "От нашето ръководство", a name under a review, the last line of a card. Colour `--green-deep`. |
| The logo word | Playfair Display 900 | Not used in pages; the logo is a picture. |

- `h1` on inner pages: `clamp(38px, 9.4vw, 60px)`, on wide screens up to 96px. Long titles
  (articles, guides, rules) take `.h1-s`.
- One phrase of each main heading sits in `<mark>`: the yellow marker. One per heading
  (two only if the phrase must wrap).
- Body 17px / 1.6. Long text (`.prose`) 18px / 1.65, max 42em wide.
- Small labels: 12 to 13px, 900, capitals, letter-spacing .1 to .14em, `--gold-ink`.
- Text is never smaller than 12px. Line-height is never under 1.3 for text that wraps.

## Shape

- Big containers: radius `--r` (36px). Sections that hold cards have round top corners.
- Hero card (`.pg-card`): white to tint gradient, 3px ink border. The menu sits inside it.
- Important cards (summary, advice, contact form): 3px ink border.
- Small cards (product, field, option, row): 2px `--line` border; on hover the border
  turns ink.
- The "note" corner: `border-radius: 22px 22px 22px 4px`. For a piece of advice or a quote.
- The leaf: `46% 30px 46% 30px / 40% 30px 40% 30px`. Every main photo has this shape, a
  3px ink border, and a green leaf of the same shape behind it.
- Buttons and chips are pills (99px). Touch targets are at least 44px.
- Cards in one group have one height: the height of the tallest (`grid-auto-rows: 1fr`).
  A group with a free place gets a tile that says why it is free (`.good-ask`, `.kind-ask`).
- No hard offset shadows. One soft shadow only, on a product card when it lifts.

## Parts

| Part | Class | Job |
|---|---|---|
| Menu bar | `.top`, `.menu`, `.cart`, `.me`, `.ask` | Five items. The page you are on has the yellow line. Cart with a count. |
| Hero card | `.pg`, `.pg-card`, `.crumbs`, `.pg-lead` | Says the one job of the page. |
| Photo with leaf | `.hub-pic`, `.leaf` | The feeling. Always the owner's own photo. |
| Bird picker | `.pick`, `.pick-face` | The main move of the shop: bird first. |
| Shelf | `.shelf`, `.tip`, `.goods`, `.good` | One sentence of advice, then only what fits this bird. |
| Promise strip | `.keep` | Delivery, 14-day return, payment. On every page where money moves. |
| Long text | `.read`, `.toc`, `.prose` | Guides, articles, rules. Contents on the left, text on the right. |
| Questions | `.faq` (`details`) | The owner's own answers. |
| Quote | `.quote` | A real review, with the name and where it came from. |
| Yellow card | `.land`, `.last-bird` | The last thing on the page: the next step. A cut-out bird stands on it. |
| Form | `.fields`, `.field`, `.opt`, `.tick` | Label above the field. Focus: ink border and yellow ring. |
| Summary | `.sum`, `.meter` | Totals, progress to free delivery, feathers of the club. |
| Floating cart | `.fab`, `.toast` | Phone only. Shows when the cart has something. |
| Side by side | `.sideby`, `.sideby-head`, `.sideby-body` | Heading on the left, the work on the right. |
| Standing bird | `.perched`, `.last-bird` | A cut-out bird stands on the edge of the next band or of the yellow card. It fills a place that would be empty. |

## Pictures

- Photos of real birds and people are the owner's own. A frame that crops (the leaf) needs
  the subject inside it: set the focus in `FOCUS` in `tools/build_pages.py`.
- Cut-out birds on a transparent background are generated: `site/shared/photos/gen/`. The
  prompts are in `originals/shared/prompts.json`; the tool is `tools/gen_with_refs.py`. A new
  one: whole bird, sharp, feet at the lower edge, no shadow, no text.
- A cut-out bird always stands on something: the edge of a band, of a card, a parcel, a book.
  It never floats.

## Motion

- Easing `--ease` (`cubic-bezier(.2, .7, .2, 1)`). 0.3s for hover, 0.8s for reveal.
- Parts rise 26px and fade in when they enter the screen (`.rv`). Once.
- Hover: a card lifts 4 to 5px; an arrow moves 5px right; a bird's head in the picker tilts.
- `prefers-reduced-motion`: all of it is off.

## Words

- Bulgarian. Short. To one person ("ти"). No orders, no hype, no price as a hook.
- The owner's long texts (guides, articles, rules, product texts) stay as he wrote them,
  in the polite form. Our own short lines around them use "ти".
- A waiting time or "no birds now" is said plainly.
- Every heading says what the part is for. No label that only decorates.

## Page pattern

1. Hero card: where you are, one heading, one sentence, one action.
2. The work of the page (shelves, text, form).
3. Proof or help (questions, a review, the promise strip).
4. The yellow card: one next step.

A page has one job (`brief/content.md`, "Pages of look 9"). If a part does not help that
job, it is not on the page.

## Do not

- No dark theme, no gradients on text, no glass, no dotted backgrounds.
- No stock or generated photo where the owner's photo exists.
- No coloured stripe on one side of a card.
- No numbers before headings, unless the steps have a real order (the order form).
- No second accent colour.
