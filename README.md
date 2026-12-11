# Synthworks

Portfolio site for Synthworks — websites, design, video and AI automation.

Live: https://synthworks.ddns.net/ (canonical; also served at https://synthwork.vercel.app/)

A static, front-end-only site: plain HTML, CSS and JavaScript with no build step and no backend.

## The idea

**Apple-style calm in one family of blues.** Big centred semibold headlines, generous space, pill buttons, a thin
frosted bar, and the real client screenshots doing the talking. Light and dark themes, switchable, remembered per visitor.

- **Colour — four blues, and nothing else:** Ice Blue `#8AB4FF`, Deep Navy `#0B1A33`, Mist White `#EEF3FC`, Signal Blue
  `#2457D6`. Every other tone is a `color-mix()` of these (tokens in `tokens.css`). Light theme: navy on mist, Signal Blue
  for actions. Dark theme: mist on navy, Ice Blue for actions. The logo keeps its original files' colours (`#1D1D1F` on
  light grounds, `#FFFFFF` on dark) and is never recoloured.
- **Theme** — the head script sets `data-scheme` before first paint (saved choice in `localStorage['sw-theme']`, else
  the system setting), so there is no flash; the moon/sun button in the bar switches it.
- **Type** — SF Pro on Apple devices, Inter (variable, optical sizes) everywhere else. Semibold display with tight
  tracking, 17px body.
- **The bar** — full width, 56px, frosted (`backdrop-filter` blur and saturation) with a hairline under it; solid with
  `prefers-reduced-transparency`. On small screens the links open as a sheet from the menu button.
- **Motion** — hero copy rises into focus on load; below the fold, blocks reveal as they enter and section headlines
  wipe up. The hero display settles flat as you scroll (a lid opening), "Impossible to ignore." fills with light, the
  process rail draws itself, gallery cards ease to full size at centre. Cross-page view transitions. All of it is off
  with `prefers-reduced-motion`, and nothing is hidden without JavaScript.
- **Home page order (from the audit)** — hero (one headline, one sentence, two actions), services, selected work,
  why Synthworks, how it works, testimonials (hidden until real ones exist), final call to action with the form,
  footer. Packages and FAQ live on `/services/` and `/contact/`.

## Pages

Built to the website audit (clarity, proof, conversion, SEO):

| URL | What it is |
| --- | --- |
| `/` | Home: hero, 8 services, 4 case studies, why Synthworks, process, enquiry form |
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
  then submit `https://synthworks.ddns.net/sitemap.xml`. If the site moves to its own domain, change `SITE['url']` and rebuild:
  every canonical, Open Graph tag, sitemap entry and structured-data URL follows it.
- **Analytics:** turn on Web Analytics in the Vercel dashboard and set `SITE['vercel_analytics'] = True`. CTA clicks
  (`data-track`), form starts, invalid attempts and submissions are sent as events (and to `window.dataLayer` if you
  add Google Tag Manager).
- **Colours, type and glass:** tokens are at the top of `styles.css`. Sections pick a theme with `t-light`, `t-paper` or `t-dark`.
- **After changing CSS or JS**, bump `SITE['asset_v']` in `tools/content.py` and rebuild (it updates every `?v=`).
- **Enquiry form:** instead of a budget, visitors choose *One-time project*, *Monthly plan* or *Not sure yet* (`ENGAGEMENTS` in
  `tools/content.py`). A package's "Get a quote" button pre-selects the matching answer.
- **Services** are grouped Build / Grow / Create (`SERVICE_GROUPS`, and `'group'` on each service) and shown as a bento of cards.
- **Icons and the share image:** `python tools/make_icons.py` (needs Pillow) writes `assets/icons/*.png` and
  `assets/og-image.png`. Run it only when the mark or tagline changes.

## Files

| File | What it is |
| --- | --- |
| `index.html` | Home page (hand-written, with generated blocks) |
| `services/`, `work/`, `contact/`, `404.html` | Generated pages |
| `styles.css` | All styling. Colour and type tokens are at the top |
| `js/main.js` | Motion layer, header, glass light, gallery, work filters, enquiry form, copy email, tracking hooks (no libraries) |
| `tools/` | Content and the page generator |
| `vercel.json` | Trailing-slash URLs and cache headers |
| `assets/work/` | Portfolio screenshots (16:10, `.webp`) |
| `portfolio.html`, `contact.html` | Redirects so old links keep working |

## Performance and accessibility

- Scroll reveals are added by JavaScript, so nothing starts hidden without it (and a 2.5s safety net shows everything
  if the script fails). The project list, FAQ (`<details>`) and form are plain HTML; the form falls back to `mailto:`.
- `prefers-reduced-motion` turns off all animation, scroll scrubbing and smooth scrolling.
- Text and button colours meet WCAG AA contrast on both light and dark bands.
- Skip link, visible focus, a labelled menu button (`aria-expanded`), labelled form fields with inline errors.

## Run locally

```bash
python -m http.server 5178
```

Then open http://localhost:5178. If that port is busy, use any other port,
for example `python -m http.server 5180`.
