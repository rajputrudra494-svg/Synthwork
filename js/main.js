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
const TINTS = ['var(--c-tomato)', 'var(--c-lime)', 'var(--c-lilac)', 'var(--c-butter)', 'var(--c-pink)'];

/* ==========================================================
   WORK GRID — each card gets a colour from the palette
   ========================================================== */
function renderWork() {
  const list = $('#workList');
  if (!list) return;
  const cards = WORK.map((p, i) => `
    <article class="card wk" data-reveal style="--d:${i % 2};--tint:${TINTS[i % TINTS.length]}">
      <a class="wk-media" href="${esc(p.live)}" target="_blank" rel="noopener" aria-label="Open the ${esc(p.title)} website (new tab)">
        <img src="assets/work/${esc(p.img)}.webp" alt="${esc(p.title)} — website screenshot" loading="lazy" decoding="async" width="1120" height="700">
        <span class="wk-open" aria-hidden="true">${ARROW}</span>
      </a>
      <div class="wk-info">
        <h3 class="wk-title">${esc(p.title)}</h3>
        <span class="wk-tag">${esc(p.tag)}</span>
        <p class="wk-desc">${esc(p.desc)}</p>
        <a class="tlink" href="${esc(p.live)}" target="_blank" rel="noopener"><span>Visit live site</span> ${ARROW}</a>
      </div>
    </article>`);
  cards.push(`
    <a class="card wk wk-next" href="#contact" data-reveal style="--d:1">
      <small>Next up</small>
      <strong>Your site <em>goes here.</em></strong>
      <span class="btn">Get a call ${ARROW}</span>
    </a>`);
  list.innerHTML = cards.join('');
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
  let ticking = false;

  function update() {
    ticking = false;
    const vh = innerHeight;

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
  }

  const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll, { passive: true });
  update();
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
   LOADER — thirteen real sites dealt onto the table, fast.
   Runs only when the head script added html.loading (motion
   allowed, first visit this session). Ordered darkest to
   brightest so consecutive cuts never strobe light/dark.
   Skip button, Escape or a click ends it at once.
   ========================================================== */
const LOADER_ORDER = ['cafe-beats-arena', 'maybac-cafe', 'greenlands', 'ninis-kitchen', 'engine-cafe', 'oscar-pizza',
  'the-cakesmith', '3-story-cafe', 'ks-antarvan', 'sukoon-cafe', 'cup2eat', 'cafe-restaurant', 'dumb-cafe'];

function runLoader(onDone) {
  if (!root.classList.contains('loading')) { onDone(); return; }

  const stack = $('#loaderStack');
  const word = $('#loaderWord');
  const name = $('#loaderName');
  const count = $('#loaderCount');
  const skip = $('#loaderSkip');
  const loader = $('#loader');
  const items = LOADER_ORDER.map((img) => WORK.find((p) => p.img === img)).filter(Boolean);
  const timers = [];
  let finished = false;

  const BEAT = 125;   // ms between cards: about eight a second
  const HOLD = 380;   // pause on the last card before the curtain lifts
  const LIFT = 950;   // curtain travel, matches the CSS transition

  function finish() {
    if (finished) return;
    finished = true;
    timers.forEach(clearTimeout);
    try { sessionStorage.setItem('sw-intro', '1'); } catch (e) { /* ignore */ }
    count.textContent = '100';
    root.classList.add('loader-out');
    root.classList.remove('loading');
    onDone();
    setTimeout(() => {
      root.classList.remove('loader-out');
      stack.innerHTML = '';
    }, LIFT + 50);
  }

  skip.addEventListener('click', finish);
  loader.addEventListener('click', (e) => { if (e.target !== skip) finish(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') finish(); });

  // warm the cache; start dealing once the first few are decoded (or after 900ms, whichever is first)
  const decoded = items.map((p) => {
    const im = new Image();
    im.src = `assets/work/${p.img}.webp`;
    return im.decode ? im.decode().catch(() => {}) : Promise.resolve();
  });
  const ready = Promise.race([Promise.all(decoded.slice(0, 4)), new Promise((r) => setTimeout(r, 900))]);

  ready.then(() => {
    if (finished) return;
    items.forEach((p, i) => {
      timers.push(setTimeout(() => {
        const fromLeft = i % 2 === 0;
        const card = document.createElement('figure');
        card.className = 'loader-card';
        card.style.setProperty('--rot', `${(Math.random() * 12 - 6).toFixed(1)}deg`);
        card.style.setProperty('--fr', `${(fromLeft ? -1 : 1) * (14 + Math.random() * 14).toFixed(1)}deg`);
        card.style.setProperty('--fx', `${fromLeft ? -55 : 55}vw`);
        card.style.setProperty('--fy', `${Math.round(Math.random() * 40 - 10)}vh`);
        card.style.setProperty('--tint', TINTS[i % TINTS.length]);
        card.innerHTML = `<img src="assets/work/${esc(p.img)}.webp" alt="" width="1120" height="700">`;
        stack.appendChild(card);
        // keep the DOM small: only the top few cards stay
        while (stack.children.length > 4) stack.firstElementChild.remove();
        // repeated so it runs edge to edge and shows on both sides of the cards
        word.textContent = Array(5).fill(p.tag).join(' ');
        name.textContent = p.title;
        count.textContent = String(Math.round(((i + 1) / items.length) * 100)).padStart(2, '0');
      }, i * BEAT));
    });
    timers.push(setTimeout(finish, items.length * BEAT + HOLD));
  });

  // failsafe: never trap anyone behind the loader
  setTimeout(finish, 6000);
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
    if (meta) meta.setAttribute('content', dark ? '#121016' : '#fff4e0');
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
renderMarquee();
initTheme();
initContact();
initScroll();
runLoader(() => {
  initReveals();
  runCounters();
});
