# Synthworks

Portfolio site for Synthworks — websites, design, video and AI automation.

Live: https://synthwork.vercel.app/

A static, front-end-only site: plain HTML, CSS and JavaScript with no build step and no backend.

## The idea

**Maximalist, but disciplined.** Colour-blocked chapters (tomato, lilac, cobalt, butter, ink), giant mixed type
(heavy condensed grotesk + a serif italic), hard outlines with offset shadows, stickers and tape. The loudness lives
in colour, scale and layering; the motion stays calm — one ease-out curve, one travel distance, each element
reveals once. No WebGL, no custom cursor, no scroll hijacking.

- **Loader** — the 13 client sites are dealt onto a stack about eight a second, with the client name, their tag
  and a 0–100 counter, then the curtain lifts into the hero. It plays once per visit (`?intro` replays it), has a
  Skip button (Esc or a click also skip), never runs with reduced motion, and is ordered darkest → brightest so
  the fast cuts never strobe.
- **Dock** — the nav lives in a pill at the bottom of the screen: chapters (the current one turns lime), the
  light/dark toggle and "Get a call". Icons only on phones.
- **Light / dark** — follows the device the first time, then remembers the choice. The switch grows as a circle
  from the button where View Transitions are supported, and is instant elsewhere.
- **Hero** — the headline rises line by line, three real client sites land like taped prints on a tomato sun, with a
  spinning "13 live sites" sticker, a starburst and a badge whose logo draws itself in.
- **Tapes** — two crossing marquee bands (client names / what we make); slow, pause on hover, still with reduced motion.
- **Problem** — the statement's words ink in as you read.
- **Services** — a bento of six tinted cards; the web card's mini-browser builds itself on hover.
- **Work** — the 13 live sites as outlined cards with coloured tags, plus a "your site goes here" tile.
- **Process** — a lime rail fills as you scroll and each step lights up as the rail reaches it.
- **About**, then **Contact** in ink: tap-to-call cards, copy-email, the call-back email and India time, and a
  footer wordmark with every letter in its own colour.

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
  `assets/work/` as `name.webp` and set `img: 'name'`. The work grid and the client tape update themselves.
  **Also add the image name to `LOADER_ORDER`** in `js/main.js`, or the project won't appear in the loader. Keep that
  list ordered darkest to brightest so the fast cuts don't strobe: slot a dark screenshot near the start and a bright
  one near the end.
- **Change phone numbers or email:** search `index.html` for `tel:` and `mailto:`, and update `CONTACT` in `js/main.js`.
- **Colours and fonts:** the palette (`--c-tomato`, `--c-lime`…) and the light theme are at the top of `styles.css`;
  the dark theme overrides the same tokens in the `[data-theme="dark"]` block just below.
- **Motion:** `--ease`, `--rise`, `--stagger` and `--dur-slow` in `styles.css`. The loader's pace is `BEAT`, `HOLD`
  and `LIFT` in `runLoader()` in `js/main.js`.
- **The services tape** (the second marquee band) is a short list in `renderMarquee()` in `js/main.js`.
- **After changing CSS or JS**, bump the `?v=` number on the `styles.css` and `js/main.js` links in `index.html`.

## Performance and accessibility

- Everything animates `transform`/`opacity` only; one passive scroll listener does cheap class toggles in a single rAF.
- Content is never hidden without JS: reveal states only apply when the head script adds `html.motion`.
- `prefers-reduced-motion` removes travel, the marquee, the word fill and the intro; everything is shown in place.
- Hover effects only run on `(hover: hover) and (pointer: fine)`; touch gets the same content without them.
- The theme is set in a head script before first paint, so there's no light-to-dark flash on load.
- The loader has a 6-second failsafe, preloads only ~650 KB of screenshots, and never hides the page from no-JS visitors.
- Skip link, visible focus, a labelled theme button (`aria-pressed`), `aria-current` on the active dock link, and
  `prefers-reduced-transparency` support.

## Run locally

```bash
python -m http.server 5178
```

Then open http://localhost:5178 (add `?intro` to replay the loader). If that port is busy, use any other port,
for example `python -m http.server 5180`.
