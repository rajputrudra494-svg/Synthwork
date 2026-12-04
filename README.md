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

## Pages

Built to the website audit (clarity, proof, conversion, SEO):

| URL | What it is |
| --- | --- |
| `/` | Home: clear headline + "Impossible to ignore" brand line, 8 services, 4 case studies, all 13 sites, packages, process + what to expect, team, FAQ, enquiry form |
| `/services/` | All services, packages, what to expect, FAQ |
| `/services/<slug>/` | One page per service: the problem, who it's for, deliverables, related work, timeline, pricing guidance, FAQ, enquiry button |
| `/work/` | Case studies + every live site with filters |
| `/work/<slug>/` | One case study per featured project: requirement, solution, what we built, services, live link |
| `/contact/` | The enquiry form (`?service=seo` pre-selects a service) |
| `404.html`, `sitemap.xml`, `robots.txt` | Generated |

One primary call to action everywhere: **Book a free consultation**.

## How it's built

Still plain HTML, CSS and JS served as-is by Vercel — but the content lives in one place and a small Python script
writes the pages:

- `tools/content.py` — services, packages, case studies, the 13-site index, FAQ, team, testimonials, form settings.
- `tools/build.py` — writes every page above and refreshes the generated blocks inside `index.html`
  (everything between `<!-- build:NAME -->` and `<!-- /build:NAME -->`; don't edit inside those by hand).

After editing content, run:

```bash
python tools/build.py
```

and commit the output. No dependencies beyond Python 3.

## Editing

- **Services, packages, case studies, FAQ, team:** edit `tools/content.py`, then run the build.
- **Testimonials:** add genuine client quotes (with permission) to `TESTIMONIALS` in `tools/content.py`. The section stays hidden while the list is empty. Attach one to a case study with `'case': '<slug>'`.
- **Add a project:** add it to `WORK` in `tools/content.py` and put a 16:10 screenshot in `assets/work/` as `name.webp`.
  To make it a case study, add an entry to `CASES` and set `'case': '<slug>'` on the `WORK` item.
- **Enquiry form delivery:** by default the form validates, shows a confirmation and hands the written-out enquiry to
  WhatsApp or email in one tap (no backend needed). To receive submissions straight to your inbox, create a free
  access key at web3forms.com (or a Formspree form) and fill in `FORM` in `tools/content.py`, then rebuild.
- **Phone, WhatsApp, email:** `CONTACT` in `tools/content.py` (also `tel:` in the hand-written parts of `index.html`).
- **Google Search Console:** paste the HTML-tag verification code into `SITE['gsc_verification']`, rebuild, deploy, verify,
  then submit `https://synthwork.vercel.app/sitemap.xml`. If the site moves to its own domain, change `SITE['url']`.
- **Analytics:** turn on Web Analytics in the Vercel dashboard and set `SITE['vercel_analytics'] = True`. CTA clicks
  (`data-track`), form starts, invalid attempts and submissions are sent as events (and to `window.dataLayer` if you
  add Google Tag Manager).
- **Colours and fonts:** the blue scale and themes are at the top of `styles.css`.
- **After changing CSS or JS**, bump `SITE['asset_v']` in `tools/content.py` and rebuild (it updates every `?v=`).

## Files

| File | What it is |
| --- | --- |
| `index.html` | Home page (hand-written, with generated blocks) |
| `services/`, `work/`, `contact/`, `404.html` | Generated pages |
| `styles.css` | All styling. Colour, type and motion tokens are at the top |
| `js/main.js` | Loader, theme, reveals, scroll states, work filters, enquiry form, tracking hooks (no libraries) |
| `tools/` | Content and the page generator |
| `vercel.json` | Trailing-slash URLs and cache headers |
| `assets/work/` | Portfolio screenshots (16:10, `.webp`) |
| `portfolio.html`, `contact.html` | Redirects so old links keep working |

## Performance and accessibility

- Everything animates `transform`/`opacity` only; one passive scroll listener does cheap class toggles in a single rAF.
- Content is never hidden without JS: reveal states only apply when the head script adds `html.motion`, and if
  `main.js` fails to load the head script removes it again after 3.5 s. The project list, FAQ (`<details>`) and form
  are plain HTML.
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
