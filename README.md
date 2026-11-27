# Synthworks

Portfolio site for Synthworks — websites, design, video and AI automation.

Live: https://synthwork.vercel.app/

A static, front-end-only site: plain HTML, CSS and JavaScript with no build step and no backend.

## The idea

**Deep-water blue, boldly laid out.** One blue family built from the reference colours (`#011425`, `#1F4959`,
`#5C7C89`, `#242424`, `#FFFFFF`) and extended into shades and tints — abyss, deep, teal, steel, slate, sky, ice,
frost, mist — with a light touch of gradient between neighbouring steps. No other hues. The whole range is on
show: each chapter sits on its own step (mist hero, deep statement, frost services, sky process, ice about, abyss
contact), and cards and tiles use solid fills from across the scale (`.f-frost` … `.f-deep`), each setting its own
readable text colour. Colour-blocked chapters, giant mixed type
(heavy condensed grotesk + a serif italic), hard outlines with offset shadows, stickers and tape. The loudness lives
in colour, scale and layering; the motion stays calm — one ease-out curve, one travel distance, each element
reveals once. No WebGL, no custom cursor, no scroll hijacking.

- **Loader** — simple and short: the logo mark draws itself, the name rises and a thin line fills while the fonts
  and the first hero image load (at least 1.3 s, never more than ~2.6 s), then the sheet lifts into the hero. It plays
  once per visit (`?intro` replays it), a click or Esc ends it, and it never runs with reduced motion.
- **Dock** — the nav lives in a pill at the bottom of the screen: chapters (a mist pill slides under the current one), the
  light/dark toggle and "Get a call". Icons only on phones.
- **Light / dark** — follows the device the first time, then remembers the choice. The switch grows as a circle
  from the button where View Transitions are supported, and is instant elsewhere.
- **Hero** — the headline rises line by line, three real client sites land like taped prints on a slate sun beside a teal arch, with a
  spinning "13 live sites" sticker, a starburst and a badge whose logo draws itself in.
- **Motion layer** — section headings rise word by word; project rows slide in and re-sort with a fade when filtered; the hero prints
  and contact rings drift with gentle parallax; cards tilt a few degrees toward the pointer and buttons lean toward it
  (mouse only); a blue progress line runs across the top; the footer wordmark waves on hover.
- **Tapes** — two crossing marquee bands (client names / what we make); slow, pause on hover, still with reduced motion.
- **Problem** — the statement's words ink in as you read.
- **Services** — a bento of six tinted cards; the web card's mini-browser builds itself on hover.
- **Work** — a curated project index, not a wall of screenshots: filter chips (All, Cafés, Restaurants, Bakery &
  desserts, Brands), then one numbered row per site with name, one-line description and tag; each row opens the live
  site. With a mouse, hovering a row washes it blue and a small preview of the site floats beside the cursor; on touch
  screens each row carries a small thumbnail instead. A "your site goes here" call to action closes the section.
- **Process** — an ice-to-steel rail fills as you scroll and each step lights up as the rail reaches it.
- **About**, then **Contact** in ink: tap-to-call cards, copy-email, the call-back email and India time, and a
  footer wordmark with every letter in its own shade of blue.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole site (single page, sections linked from the nav) |
| `styles.css` | All styling. Colour, type and motion tokens are at the top |
| `js/main.js` | Portfolio data, loader, theme toggle, reveals, scroll states (dock, word fill, process rail) and contact helpers (no libraries) |
| `.claude/launch.json` | Local preview servers (not tracked by git) |
| `assets/work/` | Portfolio screenshots (16:10, `.webp`) |
| `assets/logo-mark.svg`, `assets/logo-mark-dark.svg`, `favicon.svg` | Logo |
| `portfolio.html`, `contact.html` | Redirects so old links keep working |

There are no third-party scripts. The fonts are Bricolage Grotesque (display), Instrument Serif (the italic accent)
and Instrument Sans (body), all from Google Fonts.

## Editing

- **Add or remove a project:** edit the `WORK` list at the top of `js/main.js`. Put a 16:10 screenshot in
  `assets/work/` as `name.webp` and set `img: 'name'`. The project index, its filter counts and the client tape update
  themselves. A brand-new `tag` also needs a filter group in `GROUP_OF` in `js/main.js` (otherwise it lands in "Brands").
- **Change phone numbers or email:** search `index.html` for `tel:` and `mailto:`, and update `CONTACT` in `js/main.js`.
- **Card colours:** add one of `f-frost`, `f-ice`, `f-sky`, `f-slate`, `f-steel`, `f-teal`, `f-deep` to a card or tile.
- **Colours and fonts:** the blue scale (`--c-abyss` … `--c-mist`), the gradients (`--g-ocean`, `--g-arch`…) and the light theme are at the top of `styles.css`;
  the dark theme overrides the same tokens in the `[data-theme="dark"]` block just below.
- **Motion:** `--ease`, `--rise`, `--stagger` and `--dur-slow` in `styles.css`. The loader's timing is `MIN`, `MAX`
  and `LIFT` in `runLoader()` in `js/main.js`.
- **The services tape** (the second marquee band) is a short list in `renderMarquee()` in `js/main.js`.
- **After changing CSS or JS**, bump the `?v=` number on the `styles.css` and `js/main.js` links in `index.html`.

## Performance and accessibility

- Everything animates `transform`/`opacity` only; one passive scroll listener does cheap class toggles in a single rAF.
- Content is never hidden without JS: reveal states only apply when the head script adds `html.motion`.
- `prefers-reduced-motion` removes travel, the marquee, the word fill and the intro; everything is shown in place.
- Hover effects only run on `(hover: hover) and (pointer: fine)`; touch gets the same content without them.
- The theme is set in a head script before first paint, so there's no light-to-dark flash on load.
- The loader waits for real work (fonts, first hero image), has a hard cap, and never hides the page from no-JS visitors.
- Skip link, visible focus, a labelled theme button (`aria-pressed`), `aria-current` on the active dock link, and
  `prefers-reduced-transparency` support.

## Run locally

```bash
python -m http.server 5178
```

Then open http://localhost:5178 (add `?intro` to replay the loader). If that port is busy, use any other port,
for example `python -m http.server 5180`.
