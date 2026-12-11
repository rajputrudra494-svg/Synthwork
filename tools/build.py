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
N_WORK = len(C.WORK)


def e(s):
    return html.escape(str(s), quote=True)


def short(s):
    return s.get('short_name', s['name'])


def url(path):
    return SITE['url'] + path


def host(u):
    return u.split('//')[1].rstrip('/')


ARROW = '<svg class="i" aria-hidden="true"><use href="#arrow" /></svg>'
EXT = '<svg class="i" aria-hidden="true"><use href="#i-ext" /></svg>'
CHECK = '<svg class="i" aria-hidden="true"><use href="#i-check" /></svg>'
CHECKC = '<svg class="i" aria-hidden="true"><use href="#i-check-c" /></svg>'
CROSS = '<svg class="i" aria-hidden="true"><use href="#i-x" /></svg>'
NEWTAB = '<span class="sr-only"> (opens in a new tab)</span>'


# ==================================================================
# SVG sprite — logo mark + the few icons the pages use
# ==================================================================
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <!-- Synthworks mark: two half-discs (r 95) on one axis tilted 4.75°, offset by 87 -->
    <symbol id="mark" viewBox="205 142 203 283" fill="currentColor"><path d="M295 145A95 95 0 0 0 310.72 334.35Z" /><path d="M302.28 232.65A95 95 0 0 1 318 422Z" /></symbol>
    <!-- full lockup: the mark is the S of SYNTHWORKS -->
    <symbol id="logo" viewBox="205 140 965 287" fill="currentColor"><path d="M295 145A95 95 0 0 0 310.72 334.35Z" /><path d="M302.28 232.65A95 95 0 0 1 318 422Z" /><text x="412" y="342" font-size="110" textLength="753" lengthAdjust="spacingAndGlyphs">YNTHWORKS</text></symbol>
    <symbol id="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6" /></symbol>
    <symbol id="i-ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17 17 7M8 7h9v9" /></symbol>
    <symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5" /></symbol>
    <symbol id="i-x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 12h10" /></symbol>
    <symbol id="i-plus" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14" /></symbol>
    <symbol id="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 5 7 7-7 7" /></symbol>
    <symbol id="chev-l" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 5-7 7 7 7" /></symbol>
    <symbol id="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4" /><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4" /></symbol>
    <symbol id="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z" /></symbol>
    <!-- service icons: Flaticon UIcons, Solid Rounded (https://www.flaticon.com/uicons), free with attribution -->
    <symbol id="i-web" viewBox="0 0 24 24" fill="currentColor"><path d="m12,0C5.383,0,0,5.383,0,12s5.383,12,12,12,12-5.383,12-12S18.617,0,12,0Zm8.658,7h-3.23c-.792-1.887-1.89-3.489-2.833-4.658,2.581.694,4.752,2.397,6.063,4.658Zm-11.888,10h6.46c-1.02,2.076-2.415,3.723-3.23,4.588-.815-.865-2.21-2.512-3.23-4.588Zm6.46-10h-6.46c1.02-2.076,2.415-3.723,3.23-4.588.815.865,2.21,2.512,3.23,4.588Zm-.727,3.087l-.314,3.659c-.031.44-.337.779-.706.779-.244,0-.471-.151-.601-.4l-.831-1.6-.831,1.6c-.129.249-.356.4-.601.4-.368,0-.675-.339-.706-.779l-.314-3.659c-.026-.302.212-.562.515-.562.27,0,.494.208.516.477l.212,2.681.75-1.443c.193-.372.725-.372.918,0l.75,1.443.21-2.681c.021-.269.246-.477.516-.477h.002c.303,0,.541.26.515.562Zm-8.044,1.153l.75,1.443.21-2.681c.021-.269.246-.477.516-.477h.002c.303,0,.541.26.515.562l-.314,3.659c-.031.44-.337.779-.706.779-.244,0-.471-.151-.601-.4l-.831-1.6-.831,1.6c-.129.249-.356.4-.601.4-.368,0-.675-.339-.706-.779l-.314-3.659c-.026-.302.212-.562.515-.562.27,0,.494.208.516.477l.212,2.681.75-1.443c.193-.372.725-.372.918,0Zm10.71,2.885c-.129.249-.356.4-.601.4-.368,0-.675-.339-.706-.779l-.314-3.659c-.026-.302.212-.562.515-.562.27,0,.494.208.516.477l.212,2.681.75-1.443c.193-.372.725-.372.918,0l.75,1.443.21-2.681c.021-.269.246-.477.516-.477h.002c.303,0,.541.26.515.562l-.314,3.659c-.031.44-.337.779-.706.779-.244,0-.471-.151-.601-.4l-.831-1.6-.831,1.6ZM9.406,2.342c-.943,1.169-2.041,2.772-2.833,4.658h-3.23c1.311-2.261,3.483-3.964,6.063-4.658Zm-6.063,14.658h3.23c.792,1.887,1.89,3.489,2.833,4.658-2.581-.694-4.752-2.397-6.063-4.658Zm11.252,4.658c.943-1.169,2.041-2.772,2.833-4.658h3.23c-1.311,2.261-3.483,3.964-6.063,4.658Z" /></symbol>
    <symbol id="i-search" viewBox="0 0 511.786 511.786" fill="currentColor"><path d="M213.382,426.694c49.214,0.064,96.923-16.963,134.976-48.171l127.275,127.253c8.475,8.185,21.98,7.95,30.165-0.525c7.984-8.267,7.984-21.373,0-29.641L378.545,348.337c74.545-91.24,61.011-225.636-30.229-300.181S122.68-12.855,48.135,78.385S-12.876,304.02,78.364,378.566C116.472,409.701,164.172,426.704,213.382,426.694z" /></symbol>
    <symbol id="i-ads" viewBox="0 0 24 24" fill="currentColor"><path d="m22,11.95v6.05c0,.521-.399.954-.917.997-.028.002-.056.003-.083.003-.484,0-.904-.35-.985-.835-.389-2.333-3.62-3.165-6.514-3.165h-4.5V4h4.5c2.894,0,6.125-.831,6.514-3.165.086-.513.555-.88,1.069-.832.519.043.917.476.917.997v6.05c1.141.232,2,1.24,2,2.45s-.859,2.218-2,2.45Zm-15,3.05V4h-1.5C2.467,4,0,6.467,0,9.5s2.467,5.5,5.5,5.5h1.5Zm1.523,2h-3.023c-.878,0-1.721-.152-2.505-.431l2.171,5.792c.228.625.686,1.124,1.289,1.405.335.156.692.234,1.05.234.288,0,.577-.051.855-.152.625-.228,1.124-.686,1.405-1.289.281-.604.31-1.28.082-1.904l-1.325-3.656Z" /></symbol>
    <symbol id="i-design" viewBox="0 0 24 24" fill="currentColor"><path d="M20.057,16.8l.1.1a1.912,1.912,0,0,0,1.769.521,1.888,1.888,0,0,0,1.377-1.177A11.924,11.924,0,0,0,24.08,11.7,12.155,12.155,0,0,0,12.5.007,12,12,0,0,0,.083,12a12.014,12.014,0,0,0,12,12c.338,0,.67-.022,1-.05a1,1,0,0,0,.916-1l-.032-3.588A3.567,3.567,0,0,1,20.057,16.8ZM17.115,8.05A1.5,1.5,0,1,1,16.05,9.885,1.5,1.5,0,0,1,17.115,8.05Zm-9.23,8.9A1.5,1.5,0,1,1,8.95,15.115,1.5,1.5,0,0,1,7.885,16.95Zm0-6A1.5,1.5,0,1,1,8.95,9.115,1.5,1.5,0,0,1,7.885,10.95Zm5-3A1.5,1.5,0,1,1,13.95,6.115,1.5,1.5,0,0,1,12.885,7.95Z" /></symbol>
    <symbol id="i-brand" viewBox="0 0 24 24" fill="currentColor"><path d="m23.707,8.707l-2.293,2.293L13,2.586,15.293.293c.391-.391,1.023-.391,1.414,0l7,7c.391.391.391,1.023,0,1.414ZM11.19,3.604l-4.605,1.703c-1.488.551-2.637,1.791-3.073,3.317L.111,20.545c-.18.612-.134,1.254.109,1.821l7.848-7.848c-.044-.165-.068-.339-.068-.518,0-1.105.895-2,2-2s2,.895,2,2-.895,2-2,2c-.179,0-.353-.024-.518-.068l-7.848,7.848c.335.144.696.219,1.061.219.251,0,.504-.035.751-.108l11.884-3.377c1.521-.432,2.76-1.574,3.315-3.054l1.746-4.655L11.19,3.604Z" /></symbol>
    <symbol id="i-video" viewBox="0 0 24 24" fill="currentColor"><path d="m16.914,1h2.086c.621,0,1.215.114,1.764.322l-5.678,5.678h-4.172l6-6Zm7.086,6v-1c0-1.4-.579-2.668-1.51-3.576l-4.576,4.576h6.086ZM10.522,1l-6.084,6h3.648L14.086,1h-3.564ZM1.59,7L7.674,1h-2.674C2.243,1,0,3.243,0,6v1h1.59Zm22.41,2v9c0,2.757-2.243,5-5,5H5c-2.757,0-5-2.243-5-5v-9h24Zm-8.953,6.2l-4.634-2.48c-.622-.373-1.413.075-1.413.8v4.961c0,.725.791,1.173,1.413.8l4.634-2.48c.604-.362.604-1.238,0-1.6Z" /></symbol>
    <symbol id="i-ai" viewBox="0 0 24 24" fill="currentColor"><path d="M19.5,24a1,1,0,0,1-.929-.628l-.844-2.113-2.116-.891a1.007,1.007,0,0,1,.035-1.857l2.088-.791.837-2.092a1.008,1.008,0,0,1,1.858,0l.841,2.1,2.1.841a1.007,1.007,0,0,1,0,1.858l-2.1.841-.841,2.1A1,1,0,0,1,19.5,24ZM10,21a2,2,0,0,1-1.936-1.413L6.45,14.54,1.387,12.846a2.032,2.032,0,0,1,.052-3.871L6.462,7.441,8.154,2.387A1.956,1.956,0,0,1,10.108,1a2,2,0,0,1,1.917,1.439l1.532,5.015,5.03,1.61a2.042,2.042,0,0,1,0,3.872h0l-5.039,1.612-1.612,5.039A2,2,0,0,1,10,21ZM20.5,7a1,1,0,0,1-.97-.757l-.357-1.43L17.74,4.428a1,1,0,0,1,.034-1.94l1.4-.325L19.53.757a1,1,0,0,1,1.94,0l.354,1.418,1.418.355a1,1,0,0,1,0,1.94l-1.418.355L21.47,6.243A1,1,0,0,1,20.5,7Z" /></symbol>
    <symbol id="i-care" viewBox="0 0 24 24" fill="currentColor"><path d="m.527,1.839L1.846.52C2.414-.048,3.293-.164,3.989.238l3.832,2.211c.733.423,1.185,1.205,1.185,2.051v3.086s4.726,4.726,4.726,4.726c1.115-.525,2.482-.339,3.404.58l5.889,5.872c1.111,1.108,1.325,2.916.329,4.129-1.145,1.395-3.212,1.472-4.458.229l-6.01-5.993c-.926-.923-1.109-2.295-.574-3.409l-4.72-4.72h-3.086c-.846,0-1.629-.452-2.051-1.185L.245,3.982C-.156,3.286-.041,2.407.527,1.839Zm10.479,2.661v2.258l3.315,3.314c1.524-.212,3.104.283,4.227,1.403l2.208,2.202c1.887-1.319,3.164-3.478,3.249-5.881.028-.794-.065-1.569-.279-2.317-.131-.457-1.126-1.18-1.946-.36-.82.82-3.316,3.316-3.316,3.316-.787.787-2.074.764-2.853-.036-.799-.779-.824-2.067-.037-2.854,0,0,2.496-2.496,3.316-3.316.82-.82.097-1.815-.36-1.946-.748-.214-1.523-.308-2.317-.279-2.211.079-4.213,1.168-5.547,2.811.22.526.34,1.097.34,1.684Zm-.938,9.804l-2.293-2.293L.859,18.906c-1.162,1.163-1.155,3.059-.007,4.231,1.172,1.149,3.068,1.156,4.231-.006l5.615-5.599c-.568-.974-.792-2.113-.63-3.228Z" /></symbol>
    <symbol id="i-check-c" viewBox="0 0 24 24" fill="currentColor"><path d="m12,0C5.383,0,0,5.383,0,12s5.383,12,12,12,12-5.383,12-12S18.617,0,12,0Zm6.2,10.512l-4.426,4.345c-.783.768-1.791,1.151-2.8,1.151-.998,0-1.996-.376-2.776-1.129l-1.899-1.867c-.394-.387-.399-1.02-.012-1.414.386-.395,1.021-.4,1.414-.012l1.893,1.861c.776.75,2.001.746,2.781-.018l4.425-4.344c.393-.388,1.024-.381,1.414.013.387.394.381,1.027-.014,1.414Z" /></symbol>
    <filter id="lg-refract" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="0.011 0.016" numOctaves="2" seed="11" result="noise" />
      <feGaussianBlur in="noise" stdDeviation="2.5" result="soft" />
      <feDisplacementMap in="SourceGraphic" in2="soft" scale="34" xChannelSelector="R" yChannelSelector="G" result="warp" />
      <feGaussianBlur in="warp" stdDeviation="7" result="frost" />
      <feColorMatrix in="frost" type="saturate" values="1.6" />
    </filter>
  </svg>'''

FONTS = 'https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&display=swap'
# the wordmark's face, subset to the nine letters it sets
FONT_MARK = 'https://fonts.googleapis.com/css2?family=Inter:wght@600&text=YNTHWORKS&display=block'
FONT_LINKS = f'''  <link href="{FONTS}" rel="stylesheet">'''

HEAD_SCRIPT = '''<script>
    // js, motion and theme flags before first paint: nothing flashes before it animates in or changes colour
    (function (d) {
      d.classList.add('js');
      if (!matchMedia('(prefers-reduced-motion: reduce)').matches) d.classList.add('motion');
      var t; try { t = localStorage.getItem('sw-theme'); } catch (e) {}
      if (t !== 'light' && t !== 'dark') t = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
      d.setAttribute('data-scheme', t);
      // if main.js never runs, show everything anyway
      setTimeout(function () { if (!window.__sw) d.classList.remove('motion'); }, 2500);
    })(document.documentElement);
  </script>'''

PRIMARY_CTA = 'Book a free consultation'


# ==================================================================
# Shared chrome
# ==================================================================
def seo_tags(title, description, path, og_img=None, noindex=False):
    """Canonical, robots, Open Graph and Twitter tags: shared by every page, the home page included."""
    img = url('/assets/og-image.png') if og_img is None else url('/assets/work/' + og_img + '.webp')
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'
    gsc = f'\n  <meta name="google-site-verification" content="{e(SITE["gsc_verification"])}">' if SITE['gsc_verification'] else ''
    bing = f'\n  <meta name="msvalidate.01" content="{e(SITE["bing_verification"])}">' if SITE.get('bing_verification') else ''
    canon = '' if noindex else f'  <link rel="canonical" href="{url(path)}">\n'
    return f'''{canon}  <meta name="robots" content="{robots}">{gsc}{bing}
  <meta name="author" content="Synthworks">
  <meta property="og:site_name" content="Synthworks">
  <meta property="og:locale" content="en_IN">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{url(path)}">
  <meta property="og:image" content="{img}">
  <meta property="og:image:alt" content="Synthworks: websites and digital growth for businesses">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(description)}">
  <meta name="twitter:image" content="{img}">'''


ICON_LINKS = '''  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/assets/icons/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">'''


def head(title, description, path, jsonld=(), og_img=None, noindex=False):
    ld = ''.join(f'\n  <script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    return f'''<!DOCTYPE html>
<html lang="en-IN">

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
{seo_tags(title, description, path, og_img, noindex)}
  <meta name="theme-color" content="#EEF3FC" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0B1A33" media="(prefers-color-scheme: dark)">

{ICON_LINKS}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{FONT_LINKS}
  <link rel="stylesheet" href="/styles.css?v={V}">

  {HEAD_SCRIPT}{analytics()}{ld}
</head>
'''


def analytics():
    if not SITE['vercel_analytics']:
        return ''
    return ('\n  <script>window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };</script>'
            '\n  <script defer src="/_vercel/insights/script.js"></script>')


def header(home=False):
    if home:
        links = [('#services', 'Services'), ('#work', 'Work'), ('#about', 'About'), ('#contact', 'Contact')]
        cta = '#contact'
    else:
        links = [('/services/', 'Services'), ('/work/', 'Work'), ('/#about', 'About'), ('/contact/', 'Contact')]
        cta = '/contact/'
    nav = '\n'.join(f'          <a href="{h}">{l}</a>' for h, l in links)
    return f'''  <header class="site-header" id="siteHeader">
    <div class="nav-pill glass glass-liquid">
      <a class="brand" href="/" aria-label="Synthworks, home">
        <svg class="logo" aria-hidden="true"><use href="#logo" /></svg>
      </a>
      <nav class="nav" id="siteNav" aria-label="Primary">
        <div class="nav-links">
{nav}
        </div>
      </nav>
      <button class="theme-btn" id="themeBtn" type="button" aria-label="Switch to dark theme" title="Switch theme">
        <svg class="i i-moon" aria-hidden="true"><use href="#i-moon" /></svg><svg class="i i-sun" aria-hidden="true"><use href="#i-sun" /></svg>
      </button>
      <a class="btn btn-sm btn-primary header-cta" href="{cta}" data-track="cta_header">{PRIMARY_CTA}</a>
      <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="siteNav" aria-label="Open menu">
        <span></span><span></span>
      </button>
    </div>
  </header>'''


def footer():
    svc_links = '\n'.join(f'          <li><a href="/services/{s["slug"]}/">{e(short(s))}</a></li>' for s in C.SERVICES)
    case_links = '\n'.join(f'          <li><a href="/work/{c["slug"]}/">{e(c["title"])}</a></li>' for c in C.CASES)
    phones = '\n'.join(f'          <li><a href="tel:{n}">{lab}</a></li>' for n, lab in CONTACT['phones'])
    return f'''  <footer class="footer proof" data-theme="light">
    <div class="wrap">
      <div class="footer-cols">
        <div class="footer-brand">
          <p class="footer-tag">Impossible to ignore.</p>
          <p>Custom websites, brand creatives and digital solutions for businesses that want to grow online.</p>
          <a class="btn btn-primary" href="/contact/" data-track="cta_footer">{PRIMARY_CTA}</a>
        </div>
        <div>
          <h2>Services</h2>
          <ul>
{svc_links}
          <li><a href="/services/#packages">Packages</a></li>
          </ul>
        </div>
        <div>
          <h2>Work</h2>
          <ul>
{case_links}
          <li><a href="/work/">All {N_WORK} live sites</a></li>
          </ul>
        </div>
        <div>
          <h2>Contact</h2>
          <ul>
{phones}
          <li><a href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_footer">WhatsApp</a></li>
          <li><a href="mailto:{CONTACT['email']}">{CONTACT['email']}</a></li>
          <li><a href="{CONTACT['github']}" target="_blank" rel="noopener">GitHub</a></li>
          </ul>
        </div>
      </div>
      <svg class="footer-word" aria-hidden="true"><use href="#logo" /></svg>
      <div class="footer-bottom">
        <span>&copy; 2026 Synthworks</span>
        <span>Designed and built by Rudra</span>
        <span>Icons by <a href="https://www.flaticon.com/uicons" target="_blank" rel="noopener">Flaticon</a></span>
        <a href="#top">Back to top</a>
      </div>
    </div>
  </footer>'''


def page(head_html, main_html):
    return f'''{head_html}
<body id="top">

  {SPRITE}

  <a class="skip" href="#main">Skip to content</a>

{header()}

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
    """One organisation entity (with a stable @id) that every page can point to: what Google uses for the brand."""
    return {
        '@context': 'https://schema.org', '@type': 'ProfessionalService', '@id': url('/#organization'),
        'name': 'Synthworks', 'alternateName': ['Synth Works', 'Synthwork', 'Synthworks Studio', 'Synthworks Surat'],
        'slogan': SITE['brand_line'], 'url': SITE['url'] + '/',
        'logo': {'@type': 'ImageObject', 'url': url('/assets/icons/icon-512.png'), 'width': 512, 'height': 512},
        'image': url('/assets/og-image.png'),
        'description': 'Synthworks is a web design and digital studio in Surat, India. We build custom websites and help businesses grow online with SEO, Meta ads, branding, graphic design, video and AI automation.',
        'email': CONTACT['email'], 'telephone': PHONE1,
        'address': {'@type': 'PostalAddress', 'addressLocality': SITE['city'], 'addressRegion': SITE['region'], 'addressCountry': SITE['country']},
        'areaServed': [{'@type': 'City', 'name': 'Surat'}, {'@type': 'City', 'name': 'Mumbai'}, {'@type': 'Country', 'name': 'India'}],
        'founder': {'@type': 'Person', 'name': 'Rudra'},
        'knowsAbout': ['Web design', 'Website development', 'Search engine optimisation', 'Meta advertising', 'Branding', 'Graphic design', 'Video production', 'AI automation'],
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': PHONE1, 'email': CONTACT['email'], 'areaServed': 'IN'},
        'sameAs': [CONTACT['github']],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name'], 'url': url(f'/services/{s["slug"]}/')}} for s in C.SERVICES]},
    }


def ld_work_list():
    """The 13 live sites as an ItemList, each credited to the organisation."""
    return {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Websites built by Synthworks',
            'numberOfItems': len(C.WORK), 'itemListElement': [
                {'@type': 'ListItem', 'position': i, 'item': {
                    '@type': 'WebSite', 'name': w['title'], 'url': w['live'],
                    'image': url(f'/assets/work/{w["img"]}.webp'),
                    'creator': {'@id': url('/#organization')}}} for i, w in enumerate(C.WORK, 1)]}


def ld_site():
    return {'@context': 'https://schema.org', '@type': 'WebSite', '@id': url('/#website'), 'name': 'Synthworks',
            'alternateName': ['Synth Works', 'Synthwork', 'synthworks'], 'url': SITE['url'] + '/', 'inLanguage': 'en-IN',
            'publisher': {'@id': url('/#organization')}}


def sec_head(hid, title, lede='', extra=''):
    """A section heading: title on the left, a short lede (and an optional link) on the right."""
    side = ''
    if lede or extra:
        side = f'\n          <div class="sec-side">{f"<p>{lede}</p>" if lede else ""}{extra}</div>'
    return f'''        <div class="sec-head">
          <h2 id="{hid}">{title}</h2>{side}
        </div>'''


# ==================================================================
# Blocks (used on the home page and on subpages)
# ==================================================================
CHEV = '<svg class="i" aria-hidden="true"><use href="#chev" /></svg>'


def svc_visual(s):
    """The two big cards carry a picture of what the service makes."""
    if s['slug'] == 'website-development':
        imgs = ''.join(f'<img src="/assets/work/{c}.webp" alt="" width="1120" height="700" loading="lazy" decoding="async">'
                       for c in ('the-cakesmith', 'ks-antarvan', 'maybac-cafe'))
        return f'\n              <span class="svc-shots" aria-hidden="true">{imgs}</span>'
    if s['slug'] == 'ai-automation':
        nodes = [('New enquiry', 'Form, WhatsApp or email'), ('AI sorts it', 'and drafts a reply'), ('You approve', 'in one tap')]
        flow = '<span class="svc-flow-line"></span>'.join(f'<span class="svc-node"><b>{a}</b><small>{b}</small></span>' for a, b in nodes)
        return f'\n              <span class="svc-flow" aria-hidden="true">{flow}</span>'
    return ''


def services_cards():
    """Services as a bento of cards: icon, group, what it is, what you get. Two wide cards carry a picture."""
    out = []
    for i, s in enumerate(C.SERVICES, 1):
        g_label, _ = C.SERVICE_GROUPS[s['group']]
        size = {'website-development': ' svc-item--feature', 'ai-automation': ' svc-item--wide'}.get(s['slug'], '')
        n = 4 if 'feature' in size else 3
        items = ''.join(f'<li>{CHECKC}{e(d)}</li>' for d, _ in s['deliverables'][:n])
        out.append(f'''          <li class="svc-item{size}" data-group="{s['group']}">
            <a class="svc-card" href="/services/{s['slug']}/">
              <span class="svc-top"><span class="svc-ico"><svg class="i" aria-hidden="true"><use href="#{s['icon']}" /></svg></span><span class="svc-tag">{g_label}</span><span class="svc-no" aria-hidden="true">{i:02d}</span></span>
              <h3 class="svc-title">{e(short(s))}</h3>
              <span class="svc-desc">{e(s['short'])}</span>
              <ul class="svc-list">{items}</ul>{svc_visual(s)}
              <span class="svc-more">Explore<span class="sr-only"> {e(short(s))}</span>{ARROW}</span>
            </a>
          </li>''')
    return '\n'.join(out)


def services_block():
    legend = ''.join(f'<li data-group="{k}"><b>{l}</b><span>{e(d)}</span></li>' for k, (l, d) in C.SERVICE_GROUPS.items())
    return f'''        <ul class="svc-legend" aria-label="How the services fit together">{legend}</ul>
        <ul class="svc-bento">
{services_cards()}
        </ul>'''


def gallery():
    """The case studies as an index; each row opens its picture in the figure beside it."""
    return '\n'.join(f'''            <li class="wi" data-img="/assets/work/{c['img']}.webp" data-cap="{e(c['title'])}" data-live="{e(c['live'])}" data-host="{e(host(c['live']))}" data-alt="Home page of the {e(c['title'])} website">
              <a class="wi-link" href="/work/{c['slug']}/">
                <span class="wi-thumb crop" aria-hidden="true"><img src="/assets/work/{c['img']}.webp" alt="" width="1120" height="700" loading="lazy" decoding="async"></span>
                <span class="wi-name">{e(c['title'])}</span>
                <span class="wi-meta">{e(c['sector'])}, {e(c['location'])}</span>
              </a>
              <p class="wi-sum">{e(c['summary'])}</p>
            </li>''' for c in C.CASES)


def site_strip():
    """Every live site as a small browser tile, twice over so the wall can loop without a seam."""
    def tile(w, dup):
        hide = ' aria-hidden="true"' if dup else ''
        return (f'              <li class="site-tile"{hide}><span class="site-shot"><span class="site-bar"><i></i><i></i><i></i></span>'
                f'<img src="/assets/work/thumbs/{w['img']}.webp" alt="" width="360" height="225" loading="lazy" decoding="async"></span>'
                f'<span class="site-name">{e(w['title'])}</span></li>')
    return '\n'.join([tile(w, False) for w in C.WORK] + [tile(w, True) for w in C.WORK])


def case_card(c, heading='h3'):
    svcs = ', '.join(e(short(SVC[t])) for t in c['services'])
    return f'''          <article class="case">
            <a class="case-shot crop" href="/work/{c['slug']}/" tabindex="-1" aria-hidden="true">
              <img src="/assets/work/{c['img']}.webp" alt="" width="1120" height="700" loading="lazy" decoding="async">
            </a>
            <{heading}><a href="/work/{c['slug']}/">{e(c['title'])}</a></{heading}>
            <p class="case-meta">{e(c['sector'])}, {e(c['location'])}</p>
            <p class="case-sum">{e(c['summary'])}</p>
            <p class="case-svcs">{svcs}</p>
            <p class="case-links">
              <a class="link" href="/work/{c['slug']}/">Read the case study<span class="sr-only">: {e(c['title'])}</span></a>
              <a class="link link-muted" href="{e(c['live'])}" target="_blank" rel="noopener" data-track="live_site">{e(host(c['live']))} {EXT}{NEWTAB}</a>
            </p>
          </article>'''


def cases_grid(slugs=None):
    items = [CASE[s] for s in slugs] if slugs else C.CASES
    return '\n'.join(case_card(c) for c in items)


def work_filters():
    def count(g):
        return len(C.WORK) if g == 'all' else sum(1 for w in C.WORK if w['group'] == g)
    return '\n'.join(
        f'          <button class="wf" type="button" data-filter="{g}" aria-pressed="{str(g == "all").lower()}">{e(lab)} <span>{count(g)}</span></button>'
        for g, lab in C.WORK_FILTERS if count(g))


def work_list():
    rows = []
    for p in C.WORK:
        case = (f'<a class="wl-case" href="/work/{p["case"]}/">Case study<span class="sr-only">: {e(p["title"])}</span></a>' if p.get('case')
                else '')
        rows.append(f'''          <li class="wl-row" data-group="{p['group']}">
            <span class="wl-thumb" aria-hidden="true"><img src="/assets/work/{p['img']}.webp" alt="" loading="lazy" decoding="async" width="1120" height="700"></span>
            <span class="wl-main">
              <a class="wl-title" href="{e(p['live'])}" target="_blank" rel="noopener" data-track="live_site">{e(p['title'])} {EXT}<span class="sr-only"> (live site, opens in a new tab)</span></a>
              <span class="wl-desc">{e(p['desc'])}</span>
            </span>
            <span class="wl-tag">{e(p['tag'])}</span>
            <span class="wl-extra">{case}</span>
          </li>''')
    return '\n'.join(rows)


def work_index(hid='allWorkTitle', title=f'All {N_WORK} live sites', tag='h3'):
    return f'''        <div class="wl-head">
          <{tag} id="{hid}">{title}</{tag}>
          <div class="work-filters" id="workFilters" role="group" aria-label="Filter projects by type">
{work_filters()}
          </div>
        </div>
        <ol class="wl" id="workList">
{work_list()}
        </ol>
        <p class="sr-only" aria-live="polite" id="workStatus"></p>'''


def packages(home=True):
    out = []
    for p in C.PACKAGES:
        inc = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in p['includes'])
        exc = ''.join(f'<li>{CROSS}{e(x)}</li>' for x in p['excludes'])
        href = '#contact' if home else f'/contact/?service={p["pick"]}'
        out.append(f'''          <article class="pkg">
            <h3>{e(p['name'])}</h3>
            <p class="pkg-meta">Package {p['letter']}, {e(p['billing'].lower())}</p>
            <p class="pkg-best">{e(p['best_for'])}</p>
            <h4>Includes</h4>
            <ul class="ticks">{inc}</ul>
            <h4>Not included</h4>
            <ul class="crosses">{exc}</ul>
            <p class="pkg-price">Custom quote, fixed in writing before we start.</p>
            <a class="btn btn-quiet" href="{href}" data-pick="{p['pick']}" data-track="cta_package">Get a quote<span class="sr-only"> for {e(p['name'])}</span></a>
          </article>''')
    return '\n'.join(out)


PACKAGES_LEDE = 'Four starting points. Each one is shaped to your business and quoted before any work begins.'


def packages_section(home=True):
    return f'''    <section class="sec" id="packages" aria-labelledby="packagesTitle">
      <div class="wrap">
{sec_head('packagesTitle', 'Packages', PACKAGES_LEDE)}
        <div class="pkgs panel glass">
{packages(home)}
        </div>
        <p class="pkg-note">{e(C.PACKAGES_NOTE)}</p>
      </div>
    </section>'''


def expectations():
    return '\n'.join(f'''          <div>
            <dt>{e(t)}</dt>
            <dd>{e(d)}</dd>
          </div>''' for t, d, _ in C.EXPECTATIONS)


def team():
    return '\n'.join(f'''          <div class="person">
            <h4>{e(p['name'])} <span>{e(p['role'])}</span></h4>
            <p>{e(p['bio'])}</p>
          </div>''' for p in C.TEAM)


def clients():
    return ', '.join(e(w['title']) for w in C.WORK[:-1]) + f' and {e(C.WORK[-1]["title"])}.'


def testimonials():
    if not C.TESTIMONIALS:
        return ''
    items = '\n'.join(f'''          <figure class="quote">
            <blockquote><p>{e(t['quote'])}</p></blockquote>
            <figcaption>{e(t['name'])}, {e(t['role'])}</figcaption>
          </figure>''' for t in C.TESTIMONIALS)
    return f'''        <div class="quotes">
          <h3>What clients say</h3>
{items}
        </div>'''


def faq(items):
    return '\n'.join(f'''          <details class="faq-item">
            <summary>{e(q)}<svg class="i" aria-hidden="true"><use href="#i-plus" /></svg></summary>
            <p>{e(a)}</p>
          </details>''' for q, a in items)


def faq_section(items, title='Common questions', sid='faq'):
    return f'''    <section class="sec" id="{sid}" aria-labelledby="{sid}Title">
      <div class="wrap faq-grid">
        <div class="faq-head">
          <h2 id="{sid}Title">{title}</h2>
          <p>Something else? Ask in the enquiry form or on <a class="link" href="{e(WA_URL)}" target="_blank" rel="noopener">WhatsApp</a>.</p>
        </div>
        <div class="faq">
{faq(items)}
        </div>
      </div>
    </section>'''


def eng_attr(p):
    return f' data-engagement="{e(p["engagement"])}"' if p.get('engagement') else ''


def form(preselect=''):
    opts = ['<option value="">Choose a service</option>', '<optgroup label="Services">']
    opts += [f'<option value="{s["slug"]}"{" selected" if s["slug"] == preselect else ""}>{e(s["name"])}</option>' for s in C.SERVICES]
    opts += ['</optgroup>', '<optgroup label="Packages">']
    opts += [f'<option value="{p["pick"]}"{" selected" if p["pick"] == preselect else ""}{eng_attr(p)}>Package {p["letter"]}: {e(p["name"])}</option>' for p in C.PACKAGES]
    opts += ['</optgroup>', '<option value="not-sure">Not sure yet, help me choose</option>']
    last = len(C.ENGAGEMENTS) - 1
    engage = ''.join(f'''
                  <label class="choice"><input type="radio" name="engagement" value="{e(v)}"{' checked' if i == last else ''}><span><b>{e(l)}</b><small>{e(d)}</small></span></label>'''
                     for i, (v, l, d) in enumerate(C.ENGAGEMENTS))
    return f'''          <form class="enquiry" id="enquiry" action="mailto:{CONTACT['email']}" method="post" enctype="text/plain" novalidate
            data-endpoint="{e(C.FORM['endpoint'])}" data-key="{e(C.FORM['access_key'])}" data-email="{CONTACT['email']}" data-wa="{CONTACT['whatsapp']}">
            <div class="enq-head">
              <h3>Your project</h3>
              <p>Takes about a minute. Fields marked <span aria-hidden="true">*</span><span class="sr-only">with an asterisk</span> are required, and we need an email or a phone number to reply.</p>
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
                <label for="f-email">Email</label>
                <input id="f-email" name="email" type="email" autocomplete="email" spellcheck="false" aria-describedby="f-email-err">
                <p class="field-err" id="f-email-err"></p>
              </div>
              <div class="field">
                <label for="f-phone">Phone or WhatsApp</label>
                <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" aria-describedby="f-phone-err">
                <p class="field-err" id="f-phone-err"></p>
              </div>
              <div class="field field-full">
                <label for="f-service">Service <span class="req" aria-hidden="true">*</span></label>
                <select id="f-service" name="service" required aria-describedby="f-service-err">{''.join(opts)}</select>
                <p class="field-err" id="f-service-err"></p>
              </div>
              <fieldset class="field field-full">
                <legend>One-time or monthly?</legend>
                <div class="choices">{engage}
                </div>
              </fieldset>
              <fieldset class="field field-full">
                <legend>Best way to reach you</legend>
                <div class="radios">
                  <label><input type="radio" name="reach" value="Phone call" checked>Call</label>
                  <label><input type="radio" name="reach" value="WhatsApp">WhatsApp</label>
                  <label><input type="radio" name="reach" value="Email">Email</label>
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
              <button class="btn btn-primary" type="submit">Send enquiry</button>
              <p class="enq-privacy">We only use your details to reply to this enquiry.</p>
            </div>
            <p class="enq-error" role="alert" hidden></p>
          </form>
          <div class="enquiry enquiry-done" id="enquiryDone" hidden tabindex="-1" role="status"></div>'''


def contact_side():
    phones = '\n'.join(f'''              <div>
                <dt>{'Call' if i == 0 else 'Or call'}</dt>
                <dd><a href="tel:{n}" data-track="call_contact">{lab}</a></dd>
              </div>''' for i, (n, lab) in enumerate(CONTACT['phones']))
    return f'''            <dl class="reach">
{phones}
              <div>
                <dt>WhatsApp</dt>
                <dd><a href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_contact">Message us<span class="sr-only"> on WhatsApp (opens WhatsApp)</span></a></dd>
              </div>
              <div>
                <dt>Email</dt>
                <dd><a href="mailto:{CONTACT['email']}" data-track="email_contact">{CONTACT['email'].replace('@', '<wbr>@')}</a>
                  <button class="link-btn" id="copyEmail" type="button" data-copy="{CONTACT['email']}">Copy</button></dd>
              </div>
            </dl>
            <p class="sr-only" role="status" id="copyStatus"></p>'''


def cta_band(service=''):
    q = f'?service={service}' if service else ''
    return f'''    <section class="sec band-ink cta-band" data-theme="dark" aria-labelledby="ctaTitle">
      <div class="wrap cta-grid">
        <div>
          <h2 id="ctaTitle">Tell us about your project</h2>
          <p>The first consultation is free. Share a few details and we will call you back to talk through what you need, how long it takes and what it costs.</p>
        </div>
        <div class="cta-actions">
          <a class="btn btn-primary" href="/contact/{q}" data-track="cta_band">{PRIMARY_CTA}</a>
          <p>Or <a class="link" href="{e(WA_URL)}" target="_blank" rel="noopener" data-track="whatsapp_band">WhatsApp us</a>, or call <a class="link" href="tel:{PHONE1}" data-track="call_band">{PHONE1_LABEL}</a>.</p>
        </div>
      </div>
    </section>'''


def page_hero(crumb_items, h1, lede, actions='', aside='', cls=''):
    act = f'\n            <div class="actions">{actions}</div>' if actions else ''
    return f'''    <section class="page-hero proof {cls}" data-theme="light">
      <div class="wrap">
        {crumbs(crumb_items)}
        <div class="page-hero-grid">
          <div>
            <h1>{h1}</h1>
            <p class="lede">{e(lede)}</p>{act}
          </div>{aside}
        </div>
      </div>
    </section>'''


def glance(label, rows):
    items = ''.join(f'<div><dt>{e(k)}</dt><dd>{v}</dd></div>' for k, v in rows)
    return f'''
          <aside class="glance sheet glass" aria-label="{e(label)}">
            <dl>{items}</dl>
          </aside>'''


# ==================================================================
# Pages
# ==================================================================
def service_page(s):
    path = f'/services/{s["slug"]}/'
    crumb = [('Home', '/'), ('Services', '/services/'), (short(s), None)]
    aside = glance('At a glance', [('Best for', e(s['for_short'])), ('Typical timeline', e(s['glance_time'])),
                                   ('Pricing', 'Custom quote, fixed before we start')])
    actions = (f'<a class="btn btn-primary" href="/contact/?service={s["slug"]}" data-track="cta_service_hero">{PRIMARY_CTA}</a>'
               f'<a class="btn btn-quiet" href="#examples">See examples</a>')
    for_list = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in s['for'])
    deliv = '\n'.join(f'''          <li>
            <h3>{e(t)}</h3>
            <p>{e(d)}</p>
          </li>''' for t, d in s['deliverables'])
    steps = '\n'.join(f'''          <li><span class="tl-when">{e(w)}</span><span class="tl-what">{e(t)}</span></li>''' for t, w in s['timeline'])
    related = '\n'.join(f'''          <li><a href="/services/{r}/"><b>{e(short(SVC[r]))}</b><span>{e(SVC[r]['short'])}</span></a></li>'''
                        for r in s['related'])
    pkgs = [p for p in C.PACKAGES if p['service'] == s['slug']]
    pkg_link = (f'<a class="btn btn-quiet" href="/services/#packages">See the {e(pkgs[0]["name"])} package</a>' if pkgs
                else '<a class="btn btn-quiet" href="/services/#packages">See all packages</a>')
    note = e(s.get('cases_note') or 'Live websites we designed and built. Open any of them on your phone.')
    main = f'''{page_hero(crumb, e(s['h1']), s['lede'], actions, aside)}

    <section class="sec" aria-labelledby="problemTitle">
      <div class="wrap split">
        <h2 id="problemTitle">{e(s['problem_title'])}</h2>
        <div class="prose">
          {''.join(f'<p>{e(p)}</p>' for p in s['problem'])}
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="forTitle">
      <div class="wrap split">
        <h2 id="forTitle">Who it’s for</h2>
        <ul class="ticks ticks-lg">{for_list}</ul>
      </div>
    </section>

    <section class="sec" aria-labelledby="delivTitle">
      <div class="wrap">
{sec_head('delivTitle', 'What you get')}
        <ul class="delivs">
{deliv}
        </ul>
      </div>
    </section>

    <section class="sec" id="examples" aria-labelledby="exTitle">
      <div class="wrap">
{sec_head('exTitle', 'Examples', note, f'<a class="link" href="/work/">All {N_WORK} live sites</a>')}
        <div class="cases">
{cases_grid(s['cases'][:4])}
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="tlTitle">
      <div class="wrap split">
        <h2 id="tlTitle">How long it takes</h2>
        <div>
          <ol class="tl">
{steps}
          </ol>
          <p class="note">{e(s['timeline_note'])}</p>
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="priceTitle">
      <div class="wrap split">
        <h2 id="priceTitle">Pricing</h2>
        <div class="prose">
          <p>{e(s['pricing'])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="/contact/?service={s['slug']}" data-track="cta_service_price">Get a quote</a>
            {pkg_link}
          </div>
        </div>
      </div>
    </section>

{faq_section(s['faq'], f'Questions about {e(short(s))}')}

    <section class="sec" aria-labelledby="relTitle">
      <div class="wrap split">
        <h2 id="relTitle">Often paired with</h2>
        <ul class="rels">
{related}
        </ul>
      </div>
    </section>

{cta_band(s['slug'])}'''
    ld = [
        {'@context': 'https://schema.org', '@type': 'Service', 'name': s['name'], 'serviceType': s['name'], 'description': s['description'],
         'url': url(path), 'areaServed': {'@type': 'Country', 'name': 'India'},
         'provider': {'@type': 'ProfessionalService', '@id': url('/#organization'), 'name': 'Synthworks', 'url': SITE['url'] + '/'}},
        ld_breadcrumbs([('Home', '/'), ('Services', '/services/'), (short(s), path)]),
        ld_faq(s['faq']),
    ]
    return page(head(s['title'], s['description'], path, ld), main)


def case_page(c):
    path = f'/work/{c["slug"]}/'
    crumb = [('Home', '/'), ('Work', '/work/'), (c['title'], None)]
    svc_links = ', '.join(f'<a class="link" href="/services/{t}/">{e(short(SVC[t]))}</a>' for t in c['services'])
    actions = (f'<a class="btn btn-primary" href="{e(c["live"])}" target="_blank" rel="noopener" data-track="live_site">Visit the live site {EXT}{NEWTAB}</a>'
               f'<a class="btn btn-quiet" href="/contact/?service=website-development" data-track="cta_case_hero">{PRIMARY_CTA}</a>')
    aside = glance('Project facts', [('Client', e(c['title'])), ('Sector', e(c['sector'])), ('Location', e(c['location'])),
                                     ('Services', svc_links)])
    built = ''.join(f'<li>{CHECK}{e(x)}</li>' for x in c['built'])
    quotes = [t for t in C.TESTIMONIALS if t.get('case') == c['slug']]
    if quotes:
        t = quotes[0]
        proof = f'''<figure class="quote"><blockquote><p>{e(t['quote'])}</p></blockquote><figcaption>{e(t['name'])}, {e(t['role'])}</figcaption></figure>'''
    else:
        proof = f'''<p>We only publish numbers and client feedback that our clients have verified. The best evidence is the website itself: open it on your phone and try it.</p>
          <p><a class="link" href="{e(c['live'])}" target="_blank" rel="noopener" data-track="live_site">{e(host(c['live']))} {EXT}{NEWTAB}</a></p>'''
    others = [x for x in C.CASES if x['slug'] != c['slug']][:2]
    main = f'''{page_hero(crumb, f'{e(c["title"])}: a {e(c["sector"].lower())} website', c['summary'], actions, aside)}

    <section class="case-show" aria-label="Website screenshot">
      <div class="wrap">
        <figure class="shot crop">
          <img src="/assets/work/{c['img']}.webp" alt="Home page of the {e(c['title'])} website designed and built by Synthworks" width="1120" height="700" fetchpriority="high">
          <figcaption>The {e(c['title'])} home page, {e(host(c['live']))}</figcaption>
        </figure>
      </div>
    </section>

    <section class="sec" aria-labelledby="briefTitle">
      <div class="wrap two-col">
        <div class="prose">
          <h2 id="briefTitle">What the business needed</h2>
          <p>{e(c['requirement'])}</p>
        </div>
        <div class="prose">
          <h2>What we delivered</h2>
          <p>{e(c['solution'])}</p>
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="builtTitle">
      <div class="wrap two-col">
        <div>
          <h2 id="builtTitle">What is on the site</h2>
          <ul class="ticks ticks-lg">{built}</ul>
        </div>
        <div class="prose">
          <h2>Results</h2>
          {proof}
          <h3>Services provided</h3>
          <p>{svc_links}</p>
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="moreTitle">
      <div class="wrap">
{sec_head('moreTitle', 'More case studies', '', f'<a class="link" href="/work/">All {N_WORK} live sites</a>')}
        <div class="cases">
{chr(10).join(case_card(x) for x in others)}
        </div>
      </div>
    </section>

{cta_band('website-development')}'''
    ld = [ld_breadcrumbs([('Home', '/'), ('Work', '/work/'), (c['title'], path)]),
          {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': f'{c["title"]} website', 'url': url(path),
           'about': c['summary'], 'creator': {'@type': 'Organization', '@id': url('/#organization'), 'name': 'Synthworks'},'image': url(f'/assets/work/{c["img"]}.webp')}]
    city = c['location'].split(',')[-1].strip()
    title = f'{c["title"]} Website Case Study, {city} | Synthworks'
    desc = c['summary']
    tail = f' A Synthworks case study, {city}.'
    if len(desc + tail) <= 160:
        desc += tail
    return page(head(title, desc, path, ld, c['img']), main)


def services_hub():
    path = '/services/'
    actions = (f'<a class="btn btn-primary" href="/contact/" data-track="cta_services_hero">{PRIMARY_CTA}</a>'
               '<a class="btn btn-quiet" href="#packages">See packages</a>')
    main = f'''{page_hero([('Home', '/'), ('Services', None)], 'Digital services for growing businesses',
                 'Websites, SEO, ads, design, branding, video, automation and maintenance from one studio, so every piece fits together.', actions)}

    <section class="sec" aria-labelledby="allTitle">
      <div class="wrap">
        <h2 class="sr-only" id="allTitle">All services</h2>
{services_block()}
      </div>
    </section>

{packages_section(home=False)}

    <section class="sec" aria-labelledby="expTitle">
      <div class="wrap split">
        <h2 id="expTitle">What to expect</h2>
        <dl class="exps">
{expectations()}
        </dl>
      </div>
    </section>

{faq_section(C.FAQ)}

{cta_band()}'''
    ld = [ld_breadcrumbs([('Home', '/'), ('Services', path)]), ld_faq(C.FAQ)]
    return page(head('Services: Websites, SEO, Ads, Design & Automation | Synthworks',
                     'Website development, SEO, Meta ads, graphic design, branding, video, AI automation and website maintenance, plus clear packages quoted before we start.',
                     path, ld), main)


def work_hub():
    path = '/work/'
    actions = (f'<a class="btn btn-primary" href="/contact/" data-track="cta_work_hero">{PRIMARY_CTA}</a>'
               f'<a class="btn btn-quiet" href="#all">All {N_WORK} sites</a>')
    main = f'''{page_hero([('Home', '/'), ('Work', None)], 'Our work',
                 f'{N_WORK} live websites for cafés, restaurants, bakeries and brands. Start with the case studies, then open any site and try it yourself.', actions)}

    <section class="sec" aria-labelledby="csTitle">
      <div class="wrap">
{sec_head('csTitle', 'Case studies')}
        <div class="cases">
{cases_grid()}
        </div>
      </div>
    </section>

    <section class="sec" id="all" aria-labelledby="allWorkTitle">
      <div class="wrap">
{work_index(tag='h2')}
      </div>
    </section>

{cta_band('website-development')}'''
    return page(head('Our Work: 13 Live Websites & Case Studies | Synthworks',
                     'Case studies and 13 live websites Synthworks built for cafés, restaurants, bakeries and brands in Surat and Mumbai.',
                     path, [ld_breadcrumbs([('Home', '/'), ('Work', path)]), ld_work_list()]), main)


def contact_page():
    path = '/contact/'
    main = f'''{page_hero([('Home', '/'), ('Contact', None)], 'Tell us about your project',
                 'The first consultation is free. Share a few details below and we will get back to you the way you prefer: call, WhatsApp or email.')}

    <section class="sec sec-tight" id="contact" aria-label="Enquiry form and contact details">
      <div class="wrap contact-grid">
        <div class="sheet glass">
{form()}
        </div>
        <div class="contact-side panel glass">
          <h2>Prefer to talk?</h2>
{contact_side()}
        </div>
      </div>
    </section>

{faq_section(C.FAQ[:4] + C.FAQ[5:6])}'''
    return page(head('Contact Synthworks: Book a Free Consultation',
                     'Tell us about your project: website, SEO, Meta ads, design, branding, video or automation. Free consultation by call, WhatsApp or email.',
                     path, [ld_breadcrumbs([('Home', '/'), ('Contact', path)])]), main)


def not_found():
    actions = ('<a class="btn btn-primary" href="/">Go to the home page</a>'
               f'<a class="btn btn-quiet" href="/contact/">{PRIMARY_CTA}</a>')
    main = page_hero([('Home', '/'), ('Page not found', None)], 'This page isn’t here',
                     'The link may be old or mistyped. Try one of these instead.', actions)
    main += f'''

    <section class="sec" aria-labelledby="svcTitle">
      <div class="wrap">
        <h2 class="sr-only" id="svcTitle">Our services</h2>
        <ul class="svc-bento">
{services_cards()}
        </ul>
      </div>
    </section>'''
    return page(head('Page not found | Synthworks', 'This page could not be found.', '/404.html', noindex=True), main)


# ==================================================================
# Home page: refresh generated blocks between markers
# ==================================================================
def fill(doc, name, body):
    pat = re.compile(rf'(<!-- build:{name} -->)(.*?)(<!-- /build:{name} -->)', re.S)
    if not pat.search(doc):
        raise SystemExit(f'index.html is missing the build:{name} markers')
    return pat.sub(lambda m: f'{m.group(1)}\n{body}\n{m.group(3)}', doc)


HOME_TITLE = 'Synthworks | Web Design, SEO & Branding Studio in Surat'
HOME_DESC = ('Synthworks is a web design studio in Surat, India: custom websites, SEO, Meta ads, branding and '
             'AI automation. 13 live sites built. Free consultation.')


def build_home():
    p = ROOT / 'index.html'
    doc = p.read_text(encoding='utf-8')
    # no FAQPage schema here: the home page no longer shows the FAQ (it lives on /services/ and /contact/)
    ld = ''.join(f'\n  <script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (ld_org(), ld_site()))
    doc = fill(doc, 'seo', seo_tags(HOME_TITLE, HOME_DESC, '/') + '\n' + ICON_LINKS)
    doc = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(HOME_TITLE)}</title>', doc, count=1, flags=re.S)
    doc = re.sub(r'(<meta name="description"\s+content=")[^"]*(">)', lambda m: m.group(1) + e(HOME_DESC) + m.group(2), doc, count=1)
    doc = fill(doc, 'meta', (analytics() + ld).strip('\n'))
    doc = fill(doc, 'fonts', FONT_LINKS)
    doc = fill(doc, 'sprite', '  ' + SPRITE)
    doc = fill(doc, 'header', header(home=True))
    doc = fill(doc, 'services', services_block())
    doc = fill(doc, 'gallery', gallery())
    doc = fill(doc, 'sites', site_strip())
    doc = fill(doc, 'testimonials', testimonials())
    doc = fill(doc, 'packages', packages_section(home=True))
    doc = fill(doc, 'form', form())
    doc = fill(doc, 'contact-side', contact_side())
    doc = fill(doc, 'footer', footer())
    doc = re.sub(r'styles\.css\?v=\d+', f'styles.css?v={V}', doc)
    doc = re.sub(r'main\.js\?v=\d+', f'main.js?v={V}', doc)
    doc = doc.replace('{N_WORK}', str(N_WORK))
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
    for c in C.CASES:
        out.append(write(f'work/{c["slug"]}/index.html', case_page(c)))
    out.append(write('contact/index.html', contact_page()))
    out.append(write('404.html', not_found()))

    paths = ['/', '/services/'] + [f'/services/{s["slug"]}/' for s in C.SERVICES] + ['/work/'] + [f'/work/{c["slug"]}/' for c in C.CASES] + ['/contact/']
    imgs = {'/': ['/assets/og-image.png'] + [f'/assets/work/{c["img"]}.webp' for c in C.CASES],
            '/work/': [f'/assets/work/{w["img"]}.webp' for w in C.WORK]}
    imgs.update({f'/work/{c["slug"]}/': [f'/assets/work/{c["img"]}.webp'] for c in C.CASES})

    def sm_url(p):
        im = ''.join(f'<image:image><image:loc>{url(i)}</image:loc></image:image>' for i in imgs.get(p, []))
        return f'  <url><loc>{url(p)}</loc><lastmod>{SITE["updated"]}</lastmod>{im}</url>'
    sm = '\n'.join(sm_url(p) for p in paths)
    out.append(write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
                     '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
                     f'{sm}\n</urlset>\n'))
    out.append(write('site.webmanifest', json.dumps({
        'name': 'Synthworks', 'short_name': 'Synthworks', 'description': HOME_DESC, 'start_url': '/', 'display': 'standalone',
        'background_color': '#0B1A33', 'theme_color': '#0B1A33',
        'icons': [{'src': '/assets/icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                  {'src': '/assets/icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
                  {'src': '/assets/icons/icon-maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
    }, indent=2) + '\n'))
    out.append(write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {url("/sitemap.xml")}\n'))
    print('Built:\n  ' + '\n  '.join(out))


if __name__ == '__main__':
    main()
