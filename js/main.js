/* ==========================================================
   SYNTHWORKS — main.js
   Front-end only. No backend, no forms, no tracking, no libraries.
   Motion is CSS; this file only flips classes and sets a few
   custom properties, and every effect has a static fallback.
   ========================================================== */

/* ----------------------------------------------------------
   CONTACT DETAILS
   (the phone numbers and email also appear in index.html —
   search for "tel:" and "mailto:" if you ever change them)
   ---------------------------------------------------------- */
const CONTACT = {
  email: 'synthworks1303@gmail.com',
  phones: ['+91 94267 33661', '+91 98980 62917'],
};

/* ----------------------------------------------------------
   PORTFOLIO — add / remove projects here.
   img: file name (without .webp) inside assets/work/ (16:10 screenshot)
   ---------------------------------------------------------- */
const WORK = [
  { tag: 'Cafe', title: 'Engine Cafe', img: 'engine-cafe',
    desc: 'A pure-veg garden cafe on VIP Road, Vesu — cold coffee, sizzlers and a lawn full of fairy lights, open till late.',
    live: 'https://engine-cafe.vercel.app/' },
  { tag: 'Product', title: 'Cup2Eat', img: 'cup2eat',
    desc: 'Crisp, baked edible cups in chocolate, vanilla and elaichi. Drink the chai, then eat the cup.',
    live: 'https://cup2eat-self.vercel.app/' },
  { tag: 'Desserts', title: 'Dumb', img: 'dumb-cafe',
    desc: 'Desserts and coffee in Surat — your local cookie dealer and home of the viral molten cookie.',
    live: 'https://dumb-cafe.vercel.app/' },
  { tag: 'Cafe', title: 'Maybac', img: 'maybac-cafe',
    desc: 'A luxury cafe and patisserie at International Wealth Centre, Vesu. Home of the Sleeping Teddy.',
    live: 'https://maybac-cafe.vercel.app/' },
  { tag: 'Pizzeria', title: 'Oscar Pizza', img: 'oscar-pizza',
    desc: 'Pure-veg pizzeria and the 101-dish Rajbhog unlimited buffet at Aagam Vivianna Mall, Vesu.',
    live: 'https://oscar-pizza.vercel.app/' },
  { tag: 'Bakery', title: 'The Cakesmith', img: 'the-cakesmith',
    desc: 'Designer, fully eggless custom cakes, hand-built in a small studio on VIP Road, Vesu.',
    live: 'https://the-cakesmith-surat.vercel.app/' },
  { tag: 'Cafe', title: 'Sukoon', img: 'sukoon-cafe',
    desc: 'An all-day vegetarian cafe, studio and turf in Vesu. A site built to make you slow down.',
    live: 'https://sukoon-cafe-eight.vercel.app/' },
  { tag: 'Pizzeria', title: "P'S Delicacies", img: 'cafe-restaurant',
    desc: 'Italian-style veg pizza in Bardoli and Surat — pizzas that talk to your taste buds.',
    live: 'https://cafe-restaurant-umber.vercel.app/' },
  { tag: 'Restaurant', title: "Nini's Kitchen", img: 'ninis-kitchen',
    desc: 'Pure-vegetarian North Indian, Italian and Lebanese on the third floor of The One, Vesu.',
    live: 'https://ninis-kitchen.vercel.app/' },
  { tag: 'Landscape', title: 'GreenLands', img: 'greenlands',
    desc: 'Landscape design, gardening and horticulture services in Mumbai, growing since 1940.',
    live: 'https://greenlands-lac.vercel.app/' },
  { tag: 'Restaurant', title: "K's Antarvan", img: 'ks-antarvan',
    desc: 'A glasshouse restaurant on Vesu Canal Road — hot stone bowls, dim sum, sushi and tandoor under a glass roof.',
    live: 'https://ks-antarvan.vercel.app/' },
  { tag: 'Cafe', title: '3 Story', img: '3-story-cafe',
    desc: 'A family-run, open-air cafe resto on Bhimrad Road with stone-oven pizza and hand-brewed coffee.',
    live: 'https://3-story-cafe.vercel.app/' },
  { tag: 'Cafe', title: 'Café Beats Arena', img: 'cafe-beats-arena',
    desc: 'An open-air garden cafe in Piplod with rooftop seating, DJ nights, sizzlers and thick shakes.',
    live: 'https://cafe-beats-arena.vercel.app/' },
];

/* ---------------------------------------------------------- */
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const ARROW = '<svg class="i" aria-hidden="true"><use href="#arrow"/></svg>';

const root = document.documentElement;
const motion = root.classList.contains('motion');
const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;

/* ==========================================================
   WORK INDEX — filter chips + one numbered row per project.
   Rows open the live site. Thumbnails only show on touch
   screens / phones (CSS); a mouse gets the floating preview.
   ========================================================== */
const GROUP_OF = { Cafe: 'cafe', Restaurant: 'food', Pizzeria: 'food', Desserts: 'sweet', Bakery: 'sweet', Product: 'brand', Landscape: 'brand' };
const FILTERS = [['all', 'All'], ['cafe', 'Cafés'], ['food', 'Restaurants'], ['sweet', 'Bakery & desserts'], ['brand', 'Brands']];

function renderWork() {
  const list = $('#workList');
  const filters = $('#workFilters');
  if (!list) return;
  list.innerHTML = WORK.map((p, i) => `
    <li class="wl-row" data-group="${GROUP_OF[p.tag] || 'brand'}" data-reveal style="--d:${i % 3}">
      <a class="wl-link" href="${esc(p.live)}" target="_blank" rel="noopener" data-img="assets/work/${esc(p.img)}.webp" aria-label="${esc(p.title)}, ${esc(p.tag)} — open the live site (new tab)">
        <span class="wl-num" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span>
        <span class="wl-thumb" aria-hidden="true"><img src="assets/work/${esc(p.img)}.webp" alt="" loading="lazy" decoding="async" width="1120" height="700"></span>
        <span class="wl-main"><span class="wl-title">${esc(p.title)}</span><span class="wl-desc">${esc(p.desc)}</span></span>
        <span class="wl-tag">${esc(p.tag)}</span>
        <span class="wl-go" aria-hidden="true">${ARROW}</span>
      </a>
    </li>`).join('');
  if (filters) {
    const count = (g) => (g === 'all' ? WORK.length : WORK.filter((p) => (GROUP_OF[p.tag] || 'brand') === g).length);
    filters.innerHTML = FILTERS.filter(([g]) => count(g) > 0).map(([g, label]) =>
      `<button class="wf" type="button" data-filter="${g}" aria-pressed="${g === 'all'}">${label} <b>${count(g)}</b></button>`).join('');
  }
}

function initWorkFilters() {
  const filters = $('#workFilters');
  const status = $('#workStatus');
  if (!filters) return;
  let timer = 0;
  filters.addEventListener('click', (e) => {
    const btn = e.target.closest('.wf');
    if (!btn || btn.getAttribute('aria-pressed') === 'true') return;
    $$('.wf', filters).forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
    const g = btn.dataset.filter;
    const rows = $$('.wl-row');
    const keep = rows.filter((r) => g === 'all' || r.dataset.group === g);
    clearTimeout(timer);
    // fade the leavers, then swap and bring the rest in with a small stagger
    rows.forEach((r) => { if (!keep.includes(r)) r.classList.add('is-out'); });
    timer = setTimeout(() => {
      rows.forEach((r) => { r.hidden = !keep.includes(r); });
      keep.forEach((r, i) => {
        r.classList.add('is-in');
        r.style.transitionDelay = motion ? `${i * 35}ms` : '0ms';
        if (!r.classList.contains('is-out')) r.classList.add('is-out');
      });
      requestAnimationFrame(() => requestAnimationFrame(() => keep.forEach((r) => r.classList.remove('is-out'))));
      setTimeout(() => keep.forEach((r) => { r.style.transitionDelay = ''; }), 700);
    }, motion ? 240 : 0);
    if (status) status.textContent = `Showing ${keep.length} ${keep.length === 1 ? 'project' : 'projects'}.`;
  });
}

/* the floating preview beside the cursor (mouse only) */
function initWorkPreview() {
  const list = $('#workList');
  if (!list || !finePointer) return;
  const pv = document.createElement('div');
  pv.className = 'wl-preview';
  pv.setAttribute('aria-hidden', 'true');
  pv.innerHTML = '<img alt="" width="1120" height="700" decoding="async">';
  document.body.appendChild(pv);
  const img = pv.firstElementChild;
  let x = 0, y = 0, tx = 0, ty = 0, raf = 0, on = false, placed = false;

  const loop = () => {
    const k = motion ? 0.2 : 1;
    x += (tx - x) * k; y += (ty - y) * k;
    pv.style.translate = `${x.toFixed(1)}px ${y.toFixed(1)}px`;
    raf = (on || Math.abs(tx - x) > 0.5 || Math.abs(ty - y) > 0.5) ? requestAnimationFrame(loop) : 0;
  };
  const aim = (e) => {
    const w = pv.offsetWidth, h = pv.offsetHeight;
    tx = e.clientX + 32 + w > innerWidth - 12 ? e.clientX - w - 32 : e.clientX + 32;
    ty = clamp(e.clientY - h / 2, 12, innerHeight - h - 90);
    if (!placed) { x = tx; y = ty; placed = true; }
    if (!raf) raf = requestAnimationFrame(loop);
  };

  list.addEventListener('pointerover', (e) => {
    const link = e.target.closest('.wl-link');
    if (!link) return;
    if (img.getAttribute('src') !== link.dataset.img) img.src = link.dataset.img;
    pv.style.rotate = `${(Math.random() * 6 - 3).toFixed(1)}deg`;
    on = true;
    pv.classList.add('is-on');
  });
  list.addEventListener('pointermove', aim, { passive: true });
  list.addEventListener('pointerleave', () => { on = false; placed = false; pv.classList.remove('is-on'); });
  addEventListener('scroll', () => { if (on) { on = false; placed = false; pv.classList.remove('is-on'); } }, { passive: true });
}

/* ==========================================================
   TAPES — two crossing marquees, each two identical groups
   so the loop is seamless
   ========================================================== */
function renderMarquee() {
  const mark = '<svg viewBox="0 0 64 64" fill="none"><path class="mk-a" d="M44 20A12 12 0 1 0 32 32" stroke-width="10"/><path class="mk-b" d="M32 32A12 12 0 1 1 20 44" stroke-width="10"/></svg>';
  const fill = (track, items) => {
    if (!track) return;
    const group = `<div class="marquee-group">${items.map((t) => `<span class="marquee-item">${esc(t)} ${mark}</span>`).join('')}</div>`;
    track.innerHTML = group + group;
  };
  fill($('#marquee'), WORK.map((p) => p.title));
  fill($('#marquee2'), ['Web Development', 'Graphic Design', 'Video Production', 'AI Automation', 'Website Maintenance', 'Branding']);
}

/* ==========================================================
   SPLIT HEADINGS — wrap each word of the section headings in a
   mask so they rise word by word. The serif <em> phrase stays
   one piece. Spaces are kept as text, so screen readers read
   the heading normally. Skipped when motion is reduced.
   ========================================================== */
function splitHeadings() {
  if (!motion) return;
  $$('.h-xl[data-reveal], .h-xxl[data-reveal]').forEach((h) => {
    let n = 0;
    const wrap = (node) => {
      const m = document.createElement('span');
      m.className = 'wm';
      const w = document.createElement('span');
      w.className = 'wi';
      w.style.setProperty('--wi', String(n++));
      w.appendChild(node);
      m.appendChild(w);
      return m;
    };
    [...h.childNodes].forEach((node) => {
      if (node.nodeType === Node.TEXT_NODE) {
        const frag = document.createDocumentFragment();
        node.textContent.split(/(\s+)/).forEach((part) => {
          if (!part) return;
          frag.appendChild(/^\s+$/.test(part) ? document.createTextNode(' ') : wrap(document.createTextNode(part)));
        });
        h.replaceChild(frag, node);
      } else {
        h.replaceChild(wrap(node.cloneNode(true)), node);
      }
    });
    h.classList.add('split');
  });
}

/* ==========================================================
   REVEALS — once, when 15% of the element is on screen
   ========================================================== */
function initReveals() {
  const els = $$('[data-reveal]');
  if (!('IntersectionObserver' in window)) { els.forEach((el) => el.classList.add('is-in')); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('is-in');
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.15 });
  els.forEach((el) => io.observe(el));
}

/* ==========================================================
   SCROLL — one passive listener, one rAF, only cheap work:
   the "words ink in" statement, the process rail, the dock
   ========================================================== */
function splitWords(el) {
  const words = el.textContent.trim().split(/\s+/);
  el.textContent = '';
  return words.map((w, i) => {
    const s = document.createElement('span');
    s.className = 'w';
    s.textContent = w;
    el.appendChild(s);
    if (i < words.length - 1) el.appendChild(document.createTextNode(' '));
    return s;
  });
}

function initScroll() {
  const statement = $('#statement');
  const words = motion && statement ? splitWords(statement) : [];
  const steps = $('#steps');
  const stepEls = $$('.step');
  const fill = $('#stepsFill');
  const dockLinks = $$('.dock-link');
  const sections = dockLinks.map((a) => $(a.getAttribute('href')));
  const progress = $('.progress');
  const heroStack = $('.hero-stack');
  const contactEl = $('#contact');
  const dock = $('#dock');
  let pill = null;
  if (dock) {
    pill = document.createElement('span');
    pill.className = 'dock-pill';
    pill.setAttribute('aria-hidden', 'true');
    dock.prepend(pill);
  }
  let lastActive = -2;
  let ticking = false;

  // slide the pill under the active dock link
  function movePill(i) {
    if (!pill) return;
    if (i < 0) { pill.classList.remove('is-on'); return; }
    const a = dockLinks[i];
    pill.style.setProperty('--px', `${a.offsetLeft}px`);
    pill.style.setProperty('--pw', `${a.offsetWidth}px`);
    pill.classList.add('is-on');
  }

  function update() {
    ticking = false;
    const vh = innerHeight;
    const y = scrollY;

    // reading progress across the top
    if (progress) {
      const max = document.documentElement.scrollHeight - vh;
      progress.style.setProperty('--sp', (max > 0 ? clamp(y / max) : 0).toFixed(4));
    }

    // gentle parallax: the hero prints drift up slower than the page; the contact rings counter-drift
    if (motion) {
      if (heroStack && y < vh * 1.5) heroStack.style.setProperty('--py', `${(y * -0.1).toFixed(1)}px`);
      if (contactEl) {
        const r = contactEl.getBoundingClientRect();
        if (r.top < vh && r.bottom > 0) contactEl.style.setProperty('--cy', `${(r.top * 0.12).toFixed(1)}px`);
      }
    }

    // statement: words ink in as the paragraph moves up the screen
    if (words.length) {
      const r = statement.getBoundingClientRect();
      const p = clamp((vh * 0.85 - r.top) / (r.height + vh * 0.5));
      const lit = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < lit));
    }

    // process rail fills toward the middle of the screen; steps light as it reaches them
    if (steps && fill) {
      const r = steps.getBoundingClientRect();
      fill.style.setProperty('--p', clamp((vh * 0.55 - r.top) / r.height).toFixed(3));
      stepEls.forEach((s) => s.classList.toggle('is-lit', s.getBoundingClientRect().top + 46 < vh * 0.55));
    }

    // dock: highlight the section you're in (none once you reach contact)
    let current = -1;
    sections.forEach((sec, i) => { if (sec && sec.getBoundingClientRect().top < vh * 0.45) current = i; });
    const contact = $('#contact');
    if (contact && contact.getBoundingClientRect().top < vh * 0.45) current = -1;
    dockLinks.forEach((a, i) => {
      const on = i === current;
      a.classList.toggle('is-active', on);
      if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    if (current !== lastActive) { lastActive = current; movePill(current); }
  }

  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', () => { lastActive = -2; onScroll(); }, { passive: true });
  // the dock's link widths settle once fonts load
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { lastActive = -2; onScroll(); });
  update();
}

/* ==========================================================
   POINTER — mouse/trackpad only, and only with motion on:
   cards tilt a few degrees toward the pointer; buttons lean
   toward it (magnetic). Touch gets neither.
   ========================================================== */
function initPointer() {
  if (!motion || !finePointer) return;

  const TILT = 4; // degrees
  document.addEventListener('pointermove', (e) => {
    const card = e.target.closest && e.target.closest('.svc, .why-card, .tel, .work-cta');
    if (card) {
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      card.classList.add('is-tilting');
      card.style.setProperty('--ry', `${(x * TILT * 2).toFixed(2)}deg`);
      card.style.setProperty('--rx', `${(-y * TILT * 2).toFixed(2)}deg`);
    }
    const mag = e.target.closest && e.target.closest('.btn, .dock-cta, .topbar-tel');
    if (mag) {
      const r = mag.getBoundingClientRect();
      const dx = (e.clientX - (r.left + r.width / 2)) * 0.22;
      const dy = (e.clientY - (r.top + r.height / 2)) * 0.3;
      mag.style.translate = `${clamp(dx, -8, 8).toFixed(1)}px ${clamp(dy, -6, 6).toFixed(1)}px`;
    }
  }, { passive: true });

  // settle back when the pointer leaves
  $$('.svc, .why-card, .tel, .work-cta').forEach((card) => card.addEventListener('pointerleave', () => {
    card.classList.remove('is-tilting');
    card.style.setProperty('--rx', '0deg');
    card.style.setProperty('--ry', '0deg');
  }));
  $$('.btn, .dock-cta, .topbar-tel').forEach((el) => el.addEventListener('pointerleave', () => { el.style.translate = ''; }));
}

/* ==========================================================
   COUNTERS — the hero numbers count up once, quickly
   ========================================================== */
function runCounters() {
  if (!motion) return;
  $$('.count').forEach((el) => {
    const to = Number(el.dataset.to) || 0;
    if (!to) return;
    const start = performance.now() + 600;
    el.textContent = '0';
    (function tick(now) {
      const t = clamp((now - start) / 1100);
      el.textContent = String(Math.round(to * (1 - Math.pow(1 - t, 4))));
      if (t < 1) requestAnimationFrame(tick);
    })(performance.now());
  });
}

/* ==========================================================
   LOADER — a short branded intro: the mark draws itself with
   ripples, the name rises letter by letter, one line flips
   through what the studio makes, and a meter fills while the
   fonts and first hero image load; then the sheet lifts.
   Runs only when the head script added html.loading (motion
   allowed, first visit this session). A click or Escape ends
   it; it never waits more than ~3s.
   ========================================================== */
function runLoader(onDone) {
  if (!root.classList.contains('loading')) { onDone(); return; }

  const loader = $('#loader');
  const bar = $('#loaderBar');
  const pct = $('#loaderPct');
  const MIN = 2300;  // long enough for the line to flip through all five words
  const MAX = 3000;  // never hold anyone longer than this
  const LIFT = 1000; // matches the CSS transition
  const t0 = performance.now();
  let finished = false;
  let target = 0.85; // creep toward this while waiting, then jump to 1
  let shown = 0;

  (function tick(now) {
    if (finished) return;
    shown += (target - shown) * 0.045;
    bar.style.transform = `scaleX(${shown.toFixed(3)})`;
    pct.textContent = String(Math.round(shown * 100));
    requestAnimationFrame(tick);
  })(t0);

  function finish() {
    if (finished) return;
    finished = true;
    bar.style.transform = 'scaleX(1)';
    pct.textContent = '100';
    try { sessionStorage.setItem('sw-intro', '1'); } catch (e) { /* ignore */ }
    root.classList.add('loader-out');
    root.classList.remove('loading');
    onDone();
    setTimeout(() => root.classList.remove('loader-out'), LIFT + 50);
  }

  loader.addEventListener('click', finish);
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') finish(); });

  // ready = fonts + the first hero image, but at least MIN and at most MAX
  const heroImg = $('.print img');
  const imgReady = heroImg && !heroImg.complete
    ? new Promise((r) => { heroImg.addEventListener('load', r, { once: true }); heroImg.addEventListener('error', r, { once: true }); })
    : Promise.resolve();
  const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  Promise.race([Promise.all([imgReady, fontsReady]), new Promise((r) => setTimeout(r, MAX))]).then(() => {
    const wait = Math.max(0, MIN - (performance.now() - t0));
    setTimeout(() => { target = 1; setTimeout(finish, 280); }, wait);
  });
  setTimeout(finish, MAX + 400); // failsafe
}

/* ==========================================================
   THEME — light / dark toggle in the dock. Remembers the
   choice; the new theme grows as a circle from the button.
   ========================================================== */
function initTheme() {
  const btn = $('#themeToggle');
  const meta = $('meta[name="theme-color"]');
  if (!btn) return;

  function apply(theme) {
    root.dataset.theme = theme;
    const dark = theme === 'dark';
    btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    btn.setAttribute('aria-pressed', String(dark));
    if (meta) meta.setAttribute('content', dark ? '#06121d' : '#f2f6f7');
  }
  apply(root.dataset.theme === 'dark' ? 'dark' : 'light');

  btn.addEventListener('click', (e) => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('sw-theme', next); } catch (_) { /* ignore */ }
    if (!motion || !document.startViewTransition) { apply(next); return; }

    // from the pointer, or from the button's centre for keyboard presses
    const b = btn.getBoundingClientRect();
    const x = e.detail ? e.clientX : b.left + b.width / 2;
    const y = e.detail ? e.clientY : b.top + b.height / 2;
    const r = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    const vt = document.startViewTransition(() => apply(next));
    vt.ready.then(() => {
      root.animate(
        { clipPath: [`circle(0px at ${x}px ${y}px)`, `circle(${r}px at ${x}px ${y}px)`] },
        { duration: 650, easing: 'cubic-bezier(.65, 0, .35, 1)', pseudoElement: '::view-transition-new(root)' },
      );
    }).catch(() => {});
  });

  // follow the device setting until the visitor picks one
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
    let saved = null;
    try { saved = localStorage.getItem('sw-theme'); } catch (_) { /* ignore */ }
    if (!saved) apply(e.matches ? 'dark' : 'light');
  });
}

/* ==========================================================
   CONTACT — call-back email, copy address, India time
   ========================================================== */
function initContact() {
  const subject = 'Call me back — new project';
  const body = ['Hi Synthworks,', '', 'Please call me about a project.', '', 'Name: ', 'Phone number: ', 'Best time to call: ', 'What I need: ', ''].join('\n');
  const callBack = $('#callBack');
  if (callBack) callBack.href = `mailto:${CONTACT.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

  const copyBtn = $('#copyEmail');
  const status = $('#copyStatus');
  if (copyBtn) {
    const label = $('.chip-label', copyBtn) || copyBtn;
    copyBtn.addEventListener('click', async () => {
      const text = copyBtn.dataset.copy;
      try {
        await navigator.clipboard.writeText(text);
      } catch (e) {
        const ta = document.createElement('textarea');
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); } catch (_) { /* ignore */ }
        ta.remove();
      }
      label.textContent = 'Copied ✓';
      if (status) status.textContent = 'Email address copied.';
      setTimeout(() => { label.textContent = 'Copy address'; if (status) status.textContent = ''; }, 1800);
    });
  }

  // the studio's local time, so "we pick up" means something
  const clocks = $$('.ist');
  if (clocks.length) {
    const fmt = new Intl.DateTimeFormat('en-IN', { timeZone: 'Asia/Kolkata', hour: 'numeric', minute: '2-digit', hour12: true });
    const tick = () => { const t = fmt.format(new Date()).toLowerCase(); clocks.forEach((c) => { c.textContent = t; }); };
    tick();
    setInterval(tick, 20000);
  }
}

/* ---------------------------------------------------------- */
renderWork();
initWorkFilters();
initWorkPreview();
renderMarquee();
initTheme();
initContact();
splitHeadings();
initScroll();
initPointer();
runLoader(() => {
  initReveals();
  runCounters();
});
