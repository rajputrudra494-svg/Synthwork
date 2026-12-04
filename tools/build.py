"""
SYNTHWORKS — static page generator.

    python tools/build.py

Reads tools/content.py and writes:
  services/index.html            all services + packages
  services/<slug>/index.html     one page per service
  work/index.html                case studies + every live site
  work/<slug>/index.html         one page per case study
  contact/index.html             the enquiry form
  404.html, sitemap.xml, robots.txt
and refreshes the generated blocks inside index.html
(everything between <!-- build:NAME --> and <!-- /build:NAME -->).

The output is plain HTML: commit it and Vercel serves it as-is.
No dependencies beyond the Python standard library.
"""

import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

SITE, CONTACT = C.SITE, C.CONTACT
V = SITE['asset_v']
SVC = {s['slug']: s for s in C.SERVICES}
CASE = {c['slug']: c for c in C.CASES}
PHONE1, PHONE1_LABEL = CONTACT['phones'][0]
WA_TEXT = 'Hi Synthworks, I would like to talk about a project.'
WA_URL = f"https://wa.me/{CONTACT['whatsapp']}?text={quote(WA_TEXT)}"
DARK_FILLS = {'slate', 'steel', 'teal', 'deep'}


def e(s):
    return html.escape(str(s), quote=True)


def short(s):
    return s.get('short_name', s['name'])


def url(path):
    return SITE['url'] + path


ARROW = '<svg class="i" aria-hidden="true"><use href="#arrow" /></svg>'
EXT = '<svg class="i" aria-hidden="true"><use href="#i-ext" /></svg>'
CHECK = '<svg class="i" aria-hidden="true"><use href="#i-check" /></svg>'


# ==================================================================
# SVG sprite — logo mark + icons, reused with <use href="#...">
# ==================================================================
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <symbol id="mark" viewBox="0 0 64 64" fill="none">
      <path class="mk-a" d="M44 20A12 12 0 1 0 32 32" stroke-width="10" />
      <path class="mk-b" d="M32 32A12 12 0 1 1 20 44" stroke-width="10" />
    </symbol>
    <symbol id="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9" /></symbol>
    <symbol id="i-ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4" /></symbol>
    <symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" /></symbol>
    <symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M7 7l10 10M17 7 7 17" /></symbol>
    <symbol id="i-plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14" /></symbol>
    <symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h3.5l1.8 4.5-2.3 1.4a11 11 0 0 0 6.1 6.1l1.4-2.3L20 15.5V19a1 1 0 0 1-1 1A15 15 0 0 1 4 5a1 1 0 0 1 1-1Z" /></symbol>
    <symbol id="i-wa" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 19.5 5.6 16A8 8 0 1 1 8.4 18.6Z" /><path d="M9.2 8.6c.2-.4.5-.4.8-.4h.5c.2 0 .4.1.5.4l.6 1.5c.1.2 0 .4-.1.6l-.5.6c.6 1.1 1.5 2 2.7 2.6l.6-.6c.2-.2.4-.2.6-.1l1.5.7c.3.1.4.3.4.5v.4c0 .4-.2.8-.6 1-.8.4-1.9.4-3.4-.3a8 8 0 0 1-3.8-3.9c-.6-1.4-.5-2.4 0-3Z" /></symbol>
    <symbol id="i-mail" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5" /><path d="m4 7 8 6 8-6" /></symbol>
    <symbol id="i-web" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4.5" width="18" height="15" rx="2.5" /><path d="M3 9h18M6.5 6.8h.01M9 6.8h.01M9.5 13l-2 2 2 2M14.5 13l2 2-2 2" /></symbol>
    <symbol id="i-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="10.5" cy="10.5" r="6.5" /><path d="m20 20-4.8-4.8M7.5 12l2-2.2 1.8 1.6L13.8 8.5" /></symbol>
    <symbol id="i-ads" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10v4a1 1 0 0 0 1 1h2l6 4V5L7 9H5a1 1 0 0 0-1 1Z" /><path d="M16.5 9a4 4 0 0 1 0 6M19 6.5a7.5 7.5 0 0 1 0 11" /></symbol>
    <symbol id="i-design" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.9 1.4-2l-.4-1a1.5 1.5 0 0 1 1.4-2H17a4 4 0 0 0 4-4c0-5-4-9-9-9Z" /><circle cx="7.5" cy="11" r="1" /><circle cx="10.5" cy="7" r="1" /><circle cx="15" cy="7.5" r="1" /></symbol>
    <symbol id="i-video" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5.5" width="13" height="13" rx="2.5" /><path d="m16 10 5-3v10l-5-3" /><path d="m8.5 9.5 3.5 2.5-3.5 2.5Z" /></symbol>
    <symbol id="i-ai" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="5.5" cy="6" r="2.5" /><circle cx="18.5" cy="12" r="2.5" /><circle cx="5.5" cy="18" r="2.5" /><path d="M8 6h3a3 3 0 0 1 3 3v0a3 3 0 0 0 3 3M8 18h3a3 3 0 0 0 3-3v0a3 3 0 0 1 3-3" /></symbol>
    <symbol id="i-care" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 4.5 6v5.5c0 4.4 3.1 8.2 7.5 9.5 4.4-1.3 7.5-5.1 7.5-9.5V6Z" /><path d="m8.8 12 2.2 2.2 4.2-4.4" /></symbol>
    <symbol id="i-brand" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5 14.4 9l5.6.6-4.2 3.8 1.2 5.6L12 16.2 7 19l1.2-5.6L4 9.6 9.6 9Z" /></symbol>
    <symbol id="i-grid" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3.5" y="3.5" width="7" height="7" rx="2" /><rect x="13.5" y="3.5" width="7" height="7" rx="3.5" /><rect x="3.5" y="13.5" width="7" height="7" rx="3.5" /><rect x="13.5" y="13.5" width="7" height="7" rx="2" /></symbol>
    <symbol id="i-image" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3" /><circle cx="9" cy="9.5" r="1.8" /><path d="m4 18 5.5-5.5 4 4 2.5-2.5L21 19" /></symbol>
    <symbol id="i-tag" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12.2V4.5a1 1 0 0 1 1-1h7.7l8.3 8.3a1.5 1.5 0 0 1 0 2.1l-6.1 6.1a1.5 1.5 0 0 1-2.1 0Z" /><circle cx="8" cy="8" r="1.4" /></symbol>
    <symbol id="i-smile" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9" /><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0M9 9.5h.01M15 9.5h.01" /></symbol>
    <symbol id="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4" /><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4" /></symbol>
    <symbol id="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" /></symbol>
  </svg>'''


# ==================================================================
# Shared chrome
# ==================================================================
def head(title, description, path, jsonld=(), og_img='maybac-cafe', noindex=False):
    gsc = f'\n  <meta name="google-site-verification" content="{e(SITE["gsc_verification"])}">' if SITE['gsc_verification'] else ''
    robots = '\n  <meta name="robots" content="noindex">' if noindex else ''
    ld = ''.join(f'\n  <script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f'''<!DOCTYPE html>
<html lang="en-IN">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url(path)}">{robots}{gsc}
  <meta name="theme-color" content="#f6f2ea">
  <meta property="og:site_name" content="Synthworks">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url(path)}">
  <meta property="og:image" content="{url('/assets/work/' + og_img + '.webp')}">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Instrument+Sans:wght@400..700&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css?v={V}">

  <script>
    document.documentElement.classList.add('js');
    try {{
      var t = localStorage.getItem('sw-theme');
      document.documentElement.dataset.theme = t || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    }} catch (e) {{ document.documentElement.dataset.theme = 'light'; }}
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('motion');
    // if main.js never arrives, show everything rather than leave content hidden
    setTimeout(function () {{ if (!window.swReady) document.documentElement.classList.remove('motion', 'loading'); }}, 3500);
  </script>{analytics()}{ld}
</head>
'''


def analytics():
    if not SITE['vercel_analytics']:
        return ''
    return ('\n  <script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script>'
            '\n  <script defer src="/_vercel/insights/script.js"></script>')


def topbar():
    return f'''  <header class="topbar">
    <a class="brand" href="/" aria-label="Synthworks — home">
      <svg class="mark" aria-hidden="true"><use href="#mark" /></svg>
      <span class="brand-word">Synthworks</span>
    </a>
    <a class="topbar-tel" href="tel:{PHONE1}" data-track="call_topbar"><svg class="i" aria-hidden="true"><use href="#i-phone" /></svg>
      <span>{PHONE1_LABEL}</span></a>
  </header>'''


def dock(home=False):
    pre = '' if home else '/'
    links = [('services', 'Services', 'i-grid'), ('work', 'Work', 'i-image'), ('packages', 'Packages', 'i-tag'), ('about', 'About', 'i-smile')]
    if not home:
        # subpages link to the real pages where they exist
        hrefs = {'services': '/services/', 'work': '/work/', 'packages': '/services/#packages', 'about': '/#about'}
    items = '\n'.join(
        f'    <a class="dock-link" href="{("#" + k) if home else hrefs[k]}"><svg class="i" aria-hidden="true"><use href="#{ic}" /></svg><span>{lab}</span></a>'
        for k, lab, ic in links)
    cta_href = '#contact' if home else '/contact/'
    return f'''  <nav class="dock" id="dock" aria-label="Primary">
    <a class="dock-brand" href="{'#top' if home else '/'}" aria-label="{'Back to top' if home else 'Synthworks home'}"><svg class="mark" aria-hidden="true"><use href="#mark" /></svg></a>
{items}
    <button class="dock-theme" id="themeToggle" type="button" aria-label="Switch to dark mode">
      <svg class="i i-sun" aria-hidden="true"><use href="#i-sun" /></svg>
      <svg class="i i-moon" aria-hidden="true"><use href="#i-moon" /></svg>
    </button>
    <a class="dock-cta" href="{cta_href}" data-track="cta_dock"><svg class="i" aria-hidden="true"><use href="#i-phone" /></svg><span>Book a free consultation</span></a>
  </nav>'''


def footer():
    svc_links = '\n'.join(f'          <a href="/services/{s["slug"]}/">{e(short(s))}</a>' for s in C.SERVICES)
    case_links = '\n'.join(f'          <a href="/work/{c["slug"]}/">{e(c["title"])}</a>' for c in C.CASES)
    phones = '\n'.join(f'          <a href="tel:{n}">{lab}</a>' for n, lab in CONTACT['phones'])
    letters = ''.join(f'<span>{ch}</span>' for ch in 'Synthworks')
    return f'''  <footer class="footer">
    <div class="wrap">
      <div class="footer-cols">
        <div class="footer-brand">
          <svg class="mark" aria-hidden="true"><use href="#mark" /></svg>
          <p>Synthworks helps businesses grow online with custom websites, SEO, brand creatives and tailored digital solutions — built from scratch.</p>
          <a class="btn btn-light" href="/contact/" data-track="cta_footer">Book a free consultation {ARROW}</a>
        </div>
        <div>
          <h2>Services</h2>
{svc_links}
          <a href="/services/#packages">Packages</a>
        </div>
        <div>
          <h2>Work</h2>
{case_links}
          <a href="/work/">All 13 live sites</a>
        </div>
        <div>
          <h2>Reach us</h2>
{phones}
          <a href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_footer">WhatsApp</a>
          <a href="mailto:{CONTACT['email']}">{CONTACT['email']}</a>
          <a href="/contact/">Enquiry form</a>
          <a href="{CONTACT['github']}" target="_blank" rel="noopener">GitHub</a>
        </div>
      </div>
      <p class="footer-word" aria-hidden="true" data-reveal>{letters}</p>
      <div class="footer-bottom">
        <span>&copy; 2026 Synthworks. All rights reserved.</span>
        <span>Developed by Rudra</span>
        <a href="#top">Back to top ↑</a>
      </div>
    </div>
  </footer>'''


def page(head_html, main_html, home=False):
    return f'''{head_html}
<body>

  {SPRITE}

  <a class="skip" href="#main">Skip to content</a>
  <div class="progress" aria-hidden="true"></div>

{topbar()}

{dock(home)}

  <main id="main">
{main_html}
  </main>

{footer()}

  <script src="/js/main.js?v={V}" defer></script>
</body>

</html>
'''


def crumbs(items):
    """items: [(label, href or None)] — the last one is the current page."""
    lis = ''.join(
        f'<li><a href="{h}">{e(l)}</a></li>' if h else f'<li aria-current="page">{e(l)}</li>' for l, h in items)
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'


def ld_breadcrumbs(items):
    return {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': l, 'item': url(h)} for i, (l, h) in enumerate(items)],
    }


def ld_faq(faq):
    return {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq],
    }


def ld_org():
    return {
        '@context': 'https://schema.org', '@type': 'ProfessionalService',
        'name': 'Synthworks', 'url': SITE['url'] + '/', 'logo': url('/favicon.svg'), 'image': url('/assets/work/maybac-cafe.webp'),
        'description': 'Synthworks helps businesses grow online through custom website development, SEO, brand creatives and tailored digital solutions.',
        'email': CONTACT['email'], 'telephone': PHONE1, 'areaServed': {'@type': 'Country', 'name': 'India'},
        'sameAs': [CONTACT['github']],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name'], 'url': url(f'/services/{s["slug"]}/')}} for s in C.SERVICES]},
    }


# ==================================================================
# Blocks (used on the home page and on subpages)
# ==================================================================
SPANS = [6, 3, 3, 4, 4, 4, 6, 6]


def services_grid():
    out = []
    for i, s in enumerate(C.SERVICES):
        extra = ''
        if s['slug'] == 'website-development':
            extra = '''
            <div class="mini-browser" aria-hidden="true">
              <div class="mb-bar"><i></i><i></i><i></i></div>
              <div class="mb-body"><span class="mb-h"></span><span class="mb-l"></span><span class="mb-l s"></span><span class="mb-row"><b></b><b></b><b></b></span></div>
            </div>'''
        out.append(f'''        <li class="svc-cell" style="--span:{SPANS[i % len(SPANS)]}; --d:{i % 3}" data-reveal>
          <a class="card svc f-{s['fill']}{' svc-web' if extra else ''}" href="/services/{s['slug']}/">
            <span class="svc-top"><svg class="svc-ico" aria-hidden="true"><use href="#{s['icon']}" /></svg><span class="num">{i + 1:02d}</span></span>
            <span class="svc-text">
              <h3>{e(short(s))}</h3>
              <span class="svc-desc">{e(s['short'])}</span>
              <span class="svc-for"><b>Best for</b> {e(s['for_short'])}</span>
              <span class="svc-more">Explore {e(short(s))} {ARROW}</span>
            </span>{extra}
          </a>
        </li>''')
    return '\n'.join(out)


def case_card(c, i=0):
    tags = ''.join(f'<li><a href="/services/{t}/">{e(short(SVC[t]))}</a></li>' for t in c['services'])
    fill = 'frost' if i % 2 == 0 else 'ice'
    return f'''        <article class="card case-card f-{fill}" data-reveal style="--d:{i % 2}">
          <a class="case-shot" href="/work/{c['slug']}/" tabindex="-1" aria-hidden="true">
            <span class="browser-bar"><i></i><i></i><i></i><span>{e(c['live'].split('//')[1].rstrip('/'))}</span></span>
            <img src="/assets/work/{c['img']}.webp" alt="" width="1120" height="700" loading="lazy" decoding="async">
          </a>
          <div class="case-body">
            <p class="case-meta">{e(c['sector'])} · {e(c['location'])}</p>
            <h3><a href="/work/{c['slug']}/">{e(c['title'])}</a></h3>
            <p class="case-sum">{e(c['summary'])}</p>
            <ul class="tags" aria-label="Services provided">{tags}</ul>
            <div class="case-links">
              <a class="btn btn-ink" href="/work/{c['slug']}/">Read the case study {ARROW}</a>
              <a class="link-ext" href="{e(c['live'])}" target="_blank" rel="noopener" data-track="live_site">Visit live site {EXT}<span class="sr-only"> (opens in a new tab)</span></a>
            </div>
          </div>
        </article>'''


def cases_grid(slugs=None):
    items = [CASE[s] for s in slugs] if slugs else C.CASES
    return '\n'.join(case_card(c, i) for i, c in enumerate(items))


def work_filters():
    def count(g):
        return len(C.WORK) if g == 'all' else sum(1 for w in C.WORK if w['group'] == g)
    return '\n'.join(
        f'          <button class="wf" type="button" data-filter="{g}" aria-pressed="{str(g == "all").lower()}">{e(lab)} <b>{count(g)}</b></button>'
        for g, lab in C.WORK_FILTERS if count(g))


def work_list():
    rows = []
    for i, p in enumerate(C.WORK):
        case = (f'<a class="wl-case" href="/work/{p["case"]}/">Case study<span class="sr-only">: {e(p["title"])}</span></a>' if p.get('case')
                else '<span class="wl-case wl-case-empty" aria-hidden="true"></span>')
        rows.append(f'''          <li class="wl-row" data-group="{p['group']}" data-reveal style="--d:{i % 3}">
            <a class="wl-link" href="{e(p['live'])}" target="_blank" rel="noopener" data-img="/assets/work/{p['img']}.webp" data-track="live_site">
              <span class="wl-num" aria-hidden="true">{i + 1:02d}</span>
              <span class="wl-thumb" aria-hidden="true"><img src="/assets/work/{p['img']}.webp" alt="" loading="lazy" decoding="async" width="1120" height="700"></span>
              <span class="wl-main"><span class="wl-title">{e(p['title'])}</span><span class="wl-desc">{e(p['desc'])}</span></span>
              <span class="wl-tag">{e(p['tag'])}</span>
              <span class="wl-go" aria-hidden="true">{ARROW}</span>
              <span class="sr-only"> — open the live site (new tab)</span>
            </a>{case}
          </li>''')
    return '\n'.join(rows)


def marquee(items):
    mark = '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><path class="mk-a" d="M44 20A12 12 0 1 0 32 32" stroke-width="10"/><path class="mk-b" d="M32 32A12 12 0 1 1 20 44" stroke-width="10"/></svg>'
    group = ''.join(f'<span class="marquee-item">{e(t)} {mark}</span>' for t in items)
    return f'<div class="marquee-group">{group}</div><div class="marquee-group" aria-hidden="true">{group}</div>'


def packages(home=True):
    out = []
    for i, p in enumerate(C.PACKAGES):
        dark = p['fill'] in DARK_FILLS
        inc = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in p['includes'])
        exc = ''.join(f'<li><svg class="i" aria-hidden="true"><use href="#i-x" /></svg>{e(x)}</li>' for x in p['excludes'])
        href = '#contact' if home else f'/contact/?service={p["pick"]}'
        out.append(f'''        <article class="card pkg f-{p['fill']}" data-reveal style="--d:{i}">
          <div class="pkg-top"><span class="pkg-letter" aria-hidden="true">{p['letter']}</span><span class="pkg-bill">{e(p['billing'])}</span></div>
          <h3><span class="sr-only">Package {p['letter']}: </span>{e(p['name'])}</h3>
          <p class="pkg-best">{e(p['best_for'])}</p>
          <h4>Includes</h4>
          <ul class="ticks">{inc}</ul>
          <h4>Not included</h4>
          <ul class="crosses">{exc}</ul>
          <p class="pkg-price"><b>Custom quote</b> Fixed and written before we start</p>
          <a class="btn {'btn-light' if dark else 'btn-ink'}" href="{href}" data-pick="{p['pick']}" data-track="cta_package">Get a quote for {e(p['name'])} {ARROW}</a>
        </article>''')
    return '\n'.join(out)


def packages_section(home=True):
    return f'''    <section class="packages" id="packages" aria-labelledby="packagesTitle">
      <div class="wrap">
        <div class="sec-head sec-head-row">
          <div>
            <p class="eyebrow" data-reveal>Packages</p>
            <h2 class="h-xl" id="packagesTitle" data-reveal>Clear packages, <em>no guesswork</em></h2>
          </div>
          <p class="sec-lede" data-reveal>Four starting points that make it easy to choose. Every one is tailored to your business and quoted before we begin.</p>
        </div>
        <div class="pkgs">
<!-- build:packages -->
{packages(home)}
<!-- /build:packages -->
        </div>
        <p class="pkg-note" data-reveal>{e(C.PACKAGES_NOTE)}</p>
      </div>
    </section>'''


def expectations():
    return '\n'.join(f'''          <div class="card exp f-{f}" data-reveal style="--d:{i}">
            <dt><span class="num">{i + 1:02d}</span>{e(t)}</dt>
            <dd>{e(d)}</dd>
          </div>''' for i, (t, d, f) in enumerate(C.EXPECTATIONS))


def team():
    return '\n'.join(f'''          <article class="card person f-frost" data-reveal>
            <span class="person-avatar" aria-hidden="true">{e(p['initial'])}</span>
            <div><h3>{e(p['name'])}</h3><p class="person-role">{e(p['role'])}</p><p>{e(p['bio'])}</p></div>
          </article>''' for p in C.TEAM)


def clients():
    return ''.join(f'<li>{e(w["title"])}</li>' for w in C.WORK)


def testimonials():
    if not C.TESTIMONIALS:
        return ''
    cards = '\n'.join(f'''          <figure class="card quote f-frost" data-reveal>
            <blockquote><p>“{e(t['quote'])}”</p></blockquote>
            <figcaption><b>{e(t['name'])}</b><span>{e(t['role'])}</span></figcaption>
          </figure>''' for t in C.TESTIMONIALS)
    return f'''        <div class="quotes">
          <h3 class="sub-h" data-reveal>In our clients’ words</h3>
          <div class="quotes-grid">
{cards}
          </div>
        </div>'''


def faq(items):
    return '\n'.join(f'''          <details class="faq-item">
            <summary><span>{e(q)}</span><svg class="i" aria-hidden="true"><use href="#i-plus" /></svg></summary>
            <div class="faq-a"><p>{e(a)}</p></div>
          </details>''' for q, a in items)


def faq_section(items, title='Questions, <em>answered</em>', sid='faq'):
    return f'''    <section class="faq-sec" id="{sid}" aria-labelledby="{sid}Title">
      <div class="wrap faq-grid">
        <div class="faq-head">
          <p class="eyebrow" data-reveal>FAQ</p>
          <h2 class="h-xl" id="{sid}Title" data-reveal>{title}</h2>
          <p class="sec-lede" data-reveal>Something else on your mind? Ask it in the enquiry form or on WhatsApp.</p>
        </div>
        <div class="faq" data-reveal>
{faq(items)}
        </div>
      </div>
    </section>'''


def form(preselect=''):
    opts = ['<option value="">Choose a service</option>', '<optgroup label="Services">']
    opts += [f'<option value="{s["slug"]}"{" selected" if s["slug"] == preselect else ""}>{e(s["name"])}</option>' for s in C.SERVICES]
    opts += ['</optgroup>', '<optgroup label="Packages">']
    opts += [f'<option value="{p["pick"]}"{" selected" if p["pick"] == preselect else ""}>Package {p["letter"]} — {e(p["name"])}</option>' for p in C.PACKAGES]
    opts += ['</optgroup>', '<option value="not-sure">Not sure yet — help me choose</option>']
    budgets = ''.join(f'<option value="{v}">{e(l)}</option>' for v, l in C.BUDGETS)
    return f'''          <form class="card enquiry f-frost" id="enquiry" action="mailto:{CONTACT['email']}" method="post" enctype="text/plain" novalidate
            data-endpoint="{e(C.FORM['endpoint'])}" data-key="{e(C.FORM['access_key'])}" data-email="{CONTACT['email']}" data-wa="{CONTACT['whatsapp']}">
            <div class="enq-head">
              <h3>Your project details</h3>
              <p>Takes about a minute. Fields marked <span aria-hidden="true">*</span><span class="sr-only">with an asterisk</span> are required.</p>
            </div>
            <div class="enq-grid">
              <div class="field">
                <label for="f-name">Your name <span class="req" aria-hidden="true">*</span></label>
                <input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="f-name-err">
                <p class="field-err" id="f-name-err"></p>
              </div>
              <div class="field">
                <label for="f-company">Company name</label>
                <input id="f-company" name="company" type="text" autocomplete="organization">
              </div>
              <div class="field">
                <label for="f-contact">Email or phone <span class="req" aria-hidden="true">*</span></label>
                <input id="f-contact" name="contact" type="text" required aria-describedby="f-contact-err">
                <p class="field-err" id="f-contact-err"></p>
              </div>
              <div class="field">
                <label for="f-service">Required service <span class="req" aria-hidden="true">*</span></label>
                <select id="f-service" name="service" required aria-describedby="f-service-err">{''.join(opts)}</select>
                <p class="field-err" id="f-service-err"></p>
              </div>
              <div class="field">
                <label for="f-budget">Estimated budget</label>
                <select id="f-budget" name="budget">{budgets}</select>
              </div>
              <fieldset class="field">
                <legend>Best way to reach you</legend>
                <div class="radios">
                  <label><input type="radio" name="reach" value="Phone call" checked><span>Call</span></label>
                  <label><input type="radio" name="reach" value="WhatsApp"><span>WhatsApp</span></label>
                  <label><input type="radio" name="reach" value="Email"><span>Email</span></label>
                </div>
              </fieldset>
              <div class="field field-full">
                <label for="f-req">Project requirements <span class="req" aria-hidden="true">*</span></label>
                <textarea id="f-req" name="requirements" rows="5" required aria-describedby="f-req-hint f-req-err"
                  placeholder="What do you need, and by when? Links to websites you like help too."></textarea>
                <p class="field-hint" id="f-req-hint">A few sentences is plenty.</p>
                <p class="field-err" id="f-req-err"></p>
              </div>
              <div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
            </div>
            <div class="enq-foot">
              <button class="btn btn-ink btn-lg" type="submit">Send my enquiry {ARROW}</button>
              <p class="enq-privacy">We only use your details to reply to this enquiry. No newsletters, no sharing.</p>
            </div>
            <p class="enq-error" role="alert" hidden></p>
          </form>
          <div class="card enquiry-done f-frost" id="enquiryDone" hidden tabindex="-1" role="status"></div>'''


def contact_side():
    tels = '\n'.join(f'''            <a class="card tel f-{'ice' if i == 0 else 'sky'}" href="tel:{n}" data-track="call_contact">
              <span class="tel-ico"><svg class="i" aria-hidden="true"><use href="#i-phone" /></svg></span>
              <span class="tel-num">{lab}</span>
              <span class="tel-note">{'Tap to call. We pick up.' if i == 0 else 'Line busy? Try this one.'}</span>
              <svg class="tel-arrow" aria-hidden="true"><use href="#arrow" /></svg>
            </a>''' for i, (n, lab) in enumerate(CONTACT['phones']))
    return f'''{tels}
            <a class="card tel f-steel" href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_contact">
              <span class="tel-ico"><svg class="i" aria-hidden="true"><use href="#i-wa" /></svg></span>
              <span class="tel-num">WhatsApp</span>
              <span class="tel-note">Message us — quick questions welcome.<span class="sr-only"> (opens WhatsApp)</span></span>
              <svg class="tel-arrow" aria-hidden="true"><use href="#arrow" /></svg>
            </a>
            <div class="mail">
              <a class="mail-addr" href="mailto:{CONTACT['email']}" data-track="email_contact">{CONTACT['email'].replace('@', '<wbr>@')}</a>
              <button class="chip" id="copyEmail" type="button" data-copy="{CONTACT['email']}"><span class="chip-label">Copy address</span></button>
              <p class="sr-only" role="status" id="copyStatus"></p>
            </div>'''


def cta_band(service=''):
    q = f'?service={service}' if service else ''
    return f'''    <section class="contact cta-band" aria-labelledby="ctaTitle">
      <div class="wrap cta-grid">
        <div>
          <p class="pill pill-dark" data-reveal><span class="dot" aria-hidden="true"></span><span>Free, no-obligation consultation</span></p>
          <h2 class="h-xl" id="ctaTitle" data-reveal>Tell us about <em>your project.</em></h2>
          <p class="contact-lede" data-reveal>Share a few details and we will call you back to talk it through — what you need, how long it takes and what it costs.</p>
        </div>
        <div class="cta-actions" data-reveal>
          <a class="btn btn-light btn-lg" href="/contact/{q}" data-track="cta_band">Book a free consultation {ARROW}</a>
          <div class="cta-alt">
            <a class="chip" href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_band"><svg class="i" aria-hidden="true"><use href="#i-wa" /></svg>WhatsApp us</a>
            <a class="chip" href="tel:{PHONE1}" data-track="call_band"><svg class="i" aria-hidden="true"><use href="#i-phone" /></svg>{PHONE1_LABEL}</a>
          </div>
        </div>
      </div>
    </section>'''


def page_hero(crumb_items, eyebrow, h1, lede, actions, aside='', cls=''):
    return f'''    <section class="page-hero {cls}" id="top">
      <div class="wrap">
        {crumbs(crumb_items)}
        <div class="page-hero-grid">
          <div class="page-hero-copy">
            <p class="eyebrow intro" style="--d:0">{eyebrow}</p>
            <h1 class="h-page intro" style="--d:1">{h1}</h1>
            <p class="hero-lede intro" style="--d:2">{e(lede)}</p>
            <div class="hero-actions intro" style="--d:3">{actions}</div>
          </div>{aside}
        </div>
      </div>
    </section>'''


# ==================================================================
# Pages
# ==================================================================
def service_page(s):
    path = f'/services/{s["slug"]}/'
    crumb = [('Home', '/'), ('Services', '/services/'), (short(s), None)]
    tl = s['timeline']
    aside = f'''
          <aside class="card glance f-frost intro" style="--d:3" aria-label="At a glance">
            <svg class="glance-ico" aria-hidden="true"><use href="#{s['icon']}" /></svg>
            <dl>
              <div><dt>Best for</dt><dd>{e(s['for_short'])}</dd></div>
              <div><dt>Typical timeline</dt><dd>{e(s['glance_time'])}</dd></div>
              <div><dt>Pricing</dt><dd>Custom quote, fixed before we start</dd></div>
            </dl>
          </aside>'''
    actions = (f'<a class="btn btn-ink btn-lg" href="/contact/?service={s["slug"]}" data-track="cta_service_hero">Book a free consultation {ARROW}</a>'
               f'<a class="btn btn-line btn-lg" href="#examples">See examples</a>')
    for_list = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in s['for'])
    deliv = '\n'.join(f'''          <li class="card deliv f-{'frost' if i % 3 == 0 else 'ice' if i % 3 == 1 else 'sky'}" data-reveal style="--d:{i % 3}">
            <span class="num">{i + 1:02d}</span>
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </li>''' for i, (t, d) in enumerate(s['deliverables']))
    steps = '\n'.join(f'''          <li class="tl-step" data-reveal style="--d:{i}">
            <span class="tl-when">{e(w)}</span>
            <span class="tl-dot" aria-hidden="true"></span>
            <span class="tl-what">{e(t)}</span>
          </li>''' for i, (t, w) in enumerate(s['timeline']))
    related = '\n'.join(f'''          <li><a class="card rel f-{SVC[r]['fill']}" href="/services/{r}/"><svg class="svc-ico" aria-hidden="true"><use href="#{SVC[r]['icon']}" /></svg><span><b>{e(short(SVC[r]))}</b><span>{e(SVC[r]['short'])}</span></span>{ARROW}</a></li>'''
                        for r in s['related'])
    pkgs = [p for p in C.PACKAGES if p['service'] == s['slug']]
    pkg_link = (f'<a class="btn btn-line" href="/services/#packages">See the {e(pkgs[0]["name"])} package {ARROW}</a>' if pkgs
                else f'<a class="btn btn-line" href="/services/#packages">See all packages {ARROW}</a>')
    note = f'<p class="sec-lede" data-reveal>{e(s["cases_note"])}</p>' if s.get('cases_note') else '<p class="sec-lede" data-reveal>Live websites we designed and built. Open any of them on your phone.</p>'
    main = f'''{page_hero(crumb, f'Service · {e(short(s))}', e(s['h1']), s['lede'], actions, aside)}

    <section class="problem sp" aria-labelledby="problemTitle">
      <div class="wrap problem-grid">
        <p class="eyebrow" data-reveal>The problem</p>
        <div>
          <h2 class="h-lg" id="problemTitle" data-reveal>{e(s['problem_title'])}</h2>
          {''.join(f'<p class="sp-text" data-reveal>{e(p)}</p>' for p in s['problem'])}
        </div>
      </div>
    </section>

    <section class="services sp" aria-labelledby="delivTitle">
      <div class="wrap">
        <div class="sp-split">
          <div class="sec-head">
            <p class="eyebrow" data-reveal>Who it’s for</p>
            <h2 class="h-xl" id="forTitle" data-reveal>Built <em>for you</em> if…</h2>
          </div>
          <ul class="for-list" data-reveal>{for_list}</ul>
        </div>
        <div class="sec-head">
          <p class="eyebrow" data-reveal>Deliverables</p>
          <h2 class="h-xl" id="delivTitle" data-reveal>What you <em>get</em></h2>
        </div>
        <ul class="delivs">
{deliv}
        </ul>
      </div>
    </section>

    <section class="work sp" id="examples" aria-labelledby="exTitle">
      <div class="wrap">
        <div class="sec-head sec-head-row">
          <div>
            <p class="eyebrow" data-reveal>Relevant work</p>
            <h2 class="h-xl" id="exTitle" data-reveal>Examples <em>we’ve built</em></h2>
          </div>
          {note}
        </div>
        <div class="cases">
{cases_grid(s['cases'][:4])}
        </div>
        <p class="more-link" data-reveal><a class="btn btn-line" href="/work/">See all 13 live websites {ARROW}</a></p>
      </div>
    </section>

    <section class="process sp" aria-labelledby="tlTitle">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow" data-reveal>Timeline</p>
          <h2 class="h-xl" id="tlTitle" data-reveal>How long it <em>takes</em></h2>
        </div>
        <ol class="tl">
{steps}
        </ol>
        <p class="tl-note" data-reveal>{e(s['timeline_note'])}</p>
      </div>
    </section>

    <section class="about sp" aria-labelledby="priceTitle">
      <div class="wrap price-grid">
        <div>
          <p class="eyebrow" data-reveal>Pricing</p>
          <h2 class="h-xl" id="priceTitle" data-reveal>A clear quote, <em>before we start</em></h2>
        </div>
        <div class="card price-card f-frost" data-reveal>
          <p class="price-tag"><b>Custom quote</b> Fixed, written, no surprises</p>
          <p>{e(s['pricing'])}</p>
          <div class="price-actions">
            <a class="btn btn-ink" href="/contact/?service={s['slug']}" data-track="cta_service_price">Get a quote {ARROW}</a>
            {pkg_link}
          </div>
        </div>
      </div>
    </section>

{faq_section(s['faq'], f'{e(short(s))}, <em>answered</em>')}

    <section class="related sp" aria-labelledby="relTitle">
      <div class="wrap">
        <h2 class="sub-h" id="relTitle" data-reveal>Often paired with</h2>
        <ul class="rels" data-reveal>
{related}
        </ul>
      </div>
    </section>

{cta_band(s['slug'])}'''
    ld = [
        {'@context': 'https://schema.org', '@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['description'],
         'url': url(path), 'areaServed': {'@type': 'Country', 'name': 'India'},
         'provider': {'@type': 'ProfessionalService', 'name': 'Synthworks', 'url': SITE['url'] + '/'}},
        ld_breadcrumbs([('Home', '/'), ('Services', '/services/'), (short(s), path)]),
        ld_faq(s['faq']),
    ]
    return page(head(s['title'], s['description'], path, ld), main)


def case_page(c, idx):
    path = f'/work/{c["slug"]}/'
    crumb = [('Home', '/'), ('Work', '/work/'), (c['title'], None)]
    svc_tags = ''.join(f'<li><a href="/services/{t}/">{e(short(SVC[t]))}</a></li>' for t in c['services'])
    actions = (f'<a class="btn btn-ink btn-lg" href="/contact/?service=website-development" data-track="cta_case_hero">Book a free consultation {ARROW}</a>'
               f'<a class="btn btn-line btn-lg" href="{e(c["live"])}" target="_blank" rel="noopener" data-track="live_site">Visit the live site {EXT}<span class="sr-only"> (opens in a new tab)</span></a>')
    aside = f'''
          <aside class="card glance f-frost intro" style="--d:3" aria-label="Project facts">
            <dl>
              <div><dt>Client</dt><dd>{e(c['title'])}</dd></div>
              <div><dt>Sector</dt><dd>{e(c['sector'])}</dd></div>
              <div><dt>Location</dt><dd>{e(c['location'])}</dd></div>
              <div><dt>Services</dt><dd><ul class="tags">{svc_tags}</ul></dd></div>
            </dl>
          </aside>'''
    built = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in c['built'])
    quotes = [t for t in C.TESTIMONIALS if t.get('case') == c['slug']]
    if quotes:
        t = quotes[0]
        proof = f'''<figure class="card quote f-frost" data-reveal><blockquote><p>“{e(t['quote'])}”</p></blockquote><figcaption><b>{e(t['name'])}</b><span>{e(t['role'])}</span></figcaption></figure>'''
    else:
        proof = f'''<div class="card proof f-frost" data-reveal>
            <p>We only publish numbers and client feedback that our clients have verified. The best evidence is the website itself — open it on your phone and try it.</p>
            <a class="btn btn-ink" href="{e(c['live'])}" target="_blank" rel="noopener" data-track="live_site">Open {e(c['live'].split('//')[1].rstrip('/'))} {EXT}<span class="sr-only"> (opens in a new tab)</span></a>
          </div>'''
    others = [x for x in C.CASES if x['slug'] != c['slug']][:2]
    h1 = f'{e(c["title"])} <em>— {e(c["sector"].lower())} website</em>'
    main = f'''{page_hero(crumb, f'Case study · {e(c["location"])}', h1, c['summary'], actions, aside, 'case-hero')}

    <section class="case-show" aria-label="Website screenshot">
      <div class="wrap">
        <figure class="browser" data-reveal>
          <div class="browser-bar"><i></i><i></i><i></i><span>{e(c['live'].split('//')[1].rstrip('/'))}</span></div>
          <img src="/assets/work/{c['img']}.webp" alt="Home page of the {e(c['title'])} website designed and built by Synthworks" width="1120" height="700" fetchpriority="high">
        </figure>
      </div>
    </section>

    <section class="services sp" aria-labelledby="briefTitle">
      <div class="wrap case-cols">
        <div data-reveal>
          <p class="eyebrow">The requirement</p>
          <h2 class="h-lg" id="briefTitle">What the business needed</h2>
          <p class="sp-text">{e(c['requirement'])}</p>
        </div>
        <div data-reveal style="--d:1">
          <p class="eyebrow">The solution</p>
          <h2 class="h-lg">What we delivered</h2>
          <p class="sp-text">{e(c['solution'])}</p>
        </div>
      </div>
    </section>

    <section class="case-built sp" aria-labelledby="builtTitle">
      <div class="wrap case-cols">
        <div>
          <p class="eyebrow" data-reveal>On the site</p>
          <h2 class="h-xl" id="builtTitle" data-reveal>What we <em>built</em></h2>
          <ul class="for-list" data-reveal>{built}</ul>
        </div>
        <div>
          <p class="eyebrow" data-reveal>Results</p>
          <h2 class="h-xl" data-reveal>See it <em>working</em></h2>
          {proof}
          <h3 class="sub-h" data-reveal>Services provided</h3>
          <ul class="tags tags-lg" data-reveal>{svc_tags}</ul>
        </div>
      </div>
    </section>

    <section class="work sp" aria-labelledby="moreTitle">
      <div class="wrap">
        <div class="sec-head sec-head-row">
          <div>
            <p class="eyebrow" data-reveal>More work</p>
            <h2 class="h-xl" id="moreTitle" data-reveal>Next <em>case study</em></h2>
          </div>
          <p class="sec-lede" data-reveal>Or browse all 13 live websites we have built.</p>
        </div>
        <div class="cases">
{chr(10).join(case_card(x, i) for i, x in enumerate(others))}
        </div>
        <p class="more-link" data-reveal><a class="btn btn-line" href="/work/">See all work {ARROW}</a></p>
      </div>
    </section>

{cta_band('website-development')}'''
    ld = [ld_breadcrumbs([('Home', '/'), ('Work', '/work/'), (c['title'], path)]),
          {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': f'{c["title"]} website', 'url': url(path),
           'about': c['summary'], 'creator': {'@type': 'Organization', 'name': 'Synthworks'}, 'image': url(f'/assets/work/{c["img"]}.webp')}]
    title = f'{c["title"]} Website Case Study — {c["sector"]}, {c["location"]} | Synthworks'
    desc = f'{c["summary"]} See the requirement, the solution and what we built for {c["title"]} in {c["location"]}.'
    return page(head(title, desc, path, ld, c['img']), main)


def services_hub():
    path = '/services/'
    actions = (f'<a class="btn btn-ink btn-lg" href="/contact/" data-track="cta_services_hero">Book a free consultation {ARROW}</a>'
               f'<a class="btn btn-line btn-lg" href="#packages">See packages</a>')
    main = f'''{page_hero([('Home', '/'), ('Services', None)], 'Services', 'Digital services for <em>growing businesses</em>',
                 'Eight services from one studio — websites, SEO, ads, design, branding, video, automation and maintenance — so every piece fits together.', actions)}

    <section class="services sp" aria-labelledby="allTitle">
      <div class="wrap">
        <h2 class="sr-only" id="allTitle">All services</h2>
        <ul class="bento">
{services_grid()}
        </ul>
      </div>
    </section>

{packages_section(home=False)}

    <section class="process sp" aria-labelledby="expTitle">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow" data-reveal>How we work</p>
          <h2 class="h-xl" id="expTitle" data-reveal>What to <em>expect</em></h2>
        </div>
        <dl class="exps">
{expectations()}
        </dl>
      </div>
    </section>

{faq_section(C.FAQ)}

{cta_band()}'''
    ld = [ld_breadcrumbs([('Home', '/'), ('Services', path)]), ld_faq(C.FAQ)]
    return page(head('Services: Websites, SEO, Meta Ads, Design & Automation | Synthworks',
                     'Website development, SEO, Meta ads, graphic design, branding, video, AI automation and website maintenance — plus clear packages, quoted before we start.',
                     path, ld), main)


def work_hub():
    path = '/work/'
    actions = (f'<a class="btn btn-ink btn-lg" href="/contact/" data-track="cta_work_hero">Book a free consultation {ARROW}</a>'
               f'<a class="btn btn-line btn-lg" href="#all">All 13 sites</a>')
    main = f'''{page_hero([('Home', '/'), ('Work', None)], 'Our work', 'Proof, <em>not promises</em>',
                 'Thirteen live websites for cafés, restaurants, bakeries and brands. Start with the case studies, then open any site and try it yourself.', actions)}

    <section class="services sp" aria-labelledby="csTitle">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow" data-reveal>Case studies</p>
          <h2 class="h-xl" id="csTitle" data-reveal>Featured <em>projects</em></h2>
        </div>
        <div class="cases">
{cases_grid()}
        </div>
      </div>
    </section>

    <section class="work sp" id="all" aria-labelledby="allWorkTitle">
      <div class="wrap">
        <div class="sec-head sec-head-row">
          <div>
            <p class="eyebrow" data-reveal>Every site</p>
            <h2 class="h-xl" id="allWorkTitle" data-reveal>All 13 <em>live sites</em></h2>
          </div>
          <p class="sec-lede" data-reveal>Every one is live. Filter by type, then open one in a new tab.</p>
        </div>
        <div class="work-filters" id="workFilters" role="group" aria-label="Filter projects by type">
{work_filters()}
        </div>
        <ol class="wl" id="workList">
{work_list()}
        </ol>
        <p class="sr-only" aria-live="polite" id="workStatus"></p>
      </div>
    </section>

{cta_band('website-development')}'''
    return page(head('Our Work: 13 Live Websites & Case Studies | Synthworks',
                     'Case studies and 13 live websites Synthworks built for cafés, restaurants, bakeries and brands in Surat and Mumbai.',
                     path, [ld_breadcrumbs([('Home', '/'), ('Work', path)])]), main)


def contact_page():
    path = '/contact/'
    main = f'''    <section class="page-hero page-hero-slim" id="top">
      <div class="wrap">
        {crumbs([('Home', '/'), ('Contact', None)])}
        <p class="eyebrow intro" style="--d:0">Free consultation</p>
        <h1 class="h-page intro" style="--d:1">Tell us about <em>your project</em></h1>
        <p class="hero-lede intro" style="--d:2">Book a free, no-obligation consultation. Share a few details below and we will get back to you the way you prefer — call, WhatsApp or email.</p>
      </div>
    </section>

    <section class="contact contact-page" id="contact" aria-label="Enquiry form and contact details">
      <div class="wrap contact-grid">
        <div class="contact-form">
{form()}
        </div>
        <div class="contact-side">
          <h2 class="sub-h">Prefer to talk now?</h2>
{contact_side()}
        </div>
      </div>
    </section>

{faq_section(C.FAQ[:4] + C.FAQ[5:6], 'Before you <em>ask</em>')}'''
    return page(head('Contact Synthworks — Book a Free Consultation',
                     'Tell us about your project: website, SEO, Meta ads, design, branding, video or automation. Free consultation by call, WhatsApp or email.',
                     path, [ld_breadcrumbs([('Home', '/'), ('Contact', path)])]), main)


def not_found():
    actions = (f'<a class="btn btn-ink btn-lg" href="/">Go to the home page {ARROW}</a>'
               f'<a class="btn btn-line btn-lg" href="/contact/">Book a free consultation</a>')
    main = page_hero([('Home', '/'), ('Page not found', None)], '404', 'This page is <em>not here</em>',
                     'The link may be old or mistyped. Try one of these instead.', actions)
    links = ''.join(f'<li><a class="chip" href="/services/{s["slug"]}/">{e(short(s))}</a></li>' for s in C.SERVICES)
    main += f'''
    <section class="services sp"><div class="wrap"><h2 class="sub-h">Our services</h2><ul class="chip-list">{links}</ul></div></section>'''
    return page(head('Page not found | Synthworks', 'This page could not be found.', '/404.html', noindex=True), main)


# ==================================================================
# Home page: refresh generated blocks between markers
# ==================================================================
def fill(doc, name, body):
    pat = re.compile(rf'(<!-- build:{name} -->)(.*?)(<!-- /build:{name} -->)', re.S)
    if not pat.search(doc):
        raise SystemExit(f'index.html is missing the build:{name} markers')
    return pat.sub(lambda m: f'{m.group(1)}\n{body}\n{m.group(3)}', doc)


def build_home():
    p = ROOT / 'index.html'
    doc = p.read_text(encoding='utf-8')
    ld = ''.join(f'\n  <script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (
        ld_org(), {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Synthworks', 'url': SITE['url'] + '/'}, ld_faq(C.FAQ)))
    gsc = f'\n  <meta name="google-site-verification" content="{e(SITE["gsc_verification"])}">' if SITE['gsc_verification'] else ''
    doc = fill(doc, 'meta', (gsc + analytics() + ld).strip('\n'))
    doc = fill(doc, 'sprite', '  ' + SPRITE)
    doc = fill(doc, 'topbar', topbar())
    doc = fill(doc, 'dock', dock(home=True))
    doc = fill(doc, 'services', services_grid())
    doc = fill(doc, 'cases', cases_grid())
    doc = fill(doc, 'filters', work_filters())
    doc = fill(doc, 'worklist', work_list())
    doc = fill(doc, 'tape-a', '        ' + marquee([w['title'] for w in C.WORK]))
    doc = fill(doc, 'tape-b', '        ' + marquee([short(s) for s in C.SERVICES]))
    doc = fill(doc, 'packages', packages(home=True))
    doc = fill(doc, 'expectations', expectations())
    doc = fill(doc, 'team', team())
    doc = fill(doc, 'clients', '          ' + clients())
    doc = fill(doc, 'testimonials', testimonials())
    doc = fill(doc, 'faq', faq(C.FAQ))
    doc = fill(doc, 'form', form())
    doc = fill(doc, 'contact-side', contact_side())
    doc = fill(doc, 'footer', footer())
    doc = re.sub(r'styles\.css\?v=\d+', f'styles.css?v={V}', doc)
    doc = re.sub(r'main\.js\?v=\d+', f'main.js?v={V}', doc)
    p.write_text(doc, encoding='utf-8', newline='\n')


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8', newline='\n')
    return rel


def main():
    out = []
    build_home()
    out.append('index.html (blocks)')
    out.append(write('services/index.html', services_hub()))
    for s in C.SERVICES:
        out.append(write(f'services/{s["slug"]}/index.html', service_page(s)))
    out.append(write('work/index.html', work_hub()))
    for i, c in enumerate(C.CASES):
        out.append(write(f'work/{c["slug"]}/index.html', case_page(c, i)))
    out.append(write('contact/index.html', contact_page()))
    out.append(write('404.html', not_found()))

    paths = ['/', '/services/'] + [f'/services/{s["slug"]}/' for s in C.SERVICES] + ['/work/'] + [f'/work/{c["slug"]}/' for c in C.CASES] + ['/contact/']
    sm = '\n'.join(f'  <url><loc>{url(p)}</loc></url>' for p in paths)
    out.append(write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n'))
    out.append(write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {url("/sitemap.xml")}\n'))
    print('Built:\n  ' + '\n  '.join(out))


if __name__ == '__main__':
    main()
