{
/* Set this to your form backend's URL (Formspree, Google Apps Script, etc.) when hosting on pahun.in.
   Each sign-up is sent as a JSON POST. Left empty (and js/config.js empty), sign-ups are not sent anywhere. */
const WAITLIST_ENDPOINT = '';
const SITE = 'https://pahun.in';

// GitHub Pages can't send X-Frame-Options, so refuse to run inside another site's frame (clickjacking).
if (window.top !== window.self) { document.documentElement.style.visibility = 'hidden'; try { window.top.location.replace(window.location.href); } catch (e) {} }

const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const CRAFTS = window.PAHUN_CRAFTS || [];
const STATUS = [
  ['Critically endangered', '#b83a24'],
  ['Endangered', 'color-mix(in srgb,#b83a24 72%,#f7f5f0)'],
  ['Declining', 'color-mix(in srgb,#b83a24 46%,#f7f5f0)'],
  ['Stable', 'color-mix(in srgb,#b83a24 22%,#f7f5f0)'],
  ['Widely practised', '#f7f5f0']
];
const statusOf = s => STATUS.find(([k]) => s.startsWith(k)) || STATUS[3];
const STATES = ['Andhra Pradesh','Arunachal Pradesh','Assam','Bihar','Chhattisgarh','Delhi','Goa','Gujarat','Haryana','Himachal Pradesh','Jammu and Kashmir','Jharkhand','Karnataka','Kerala','Ladakh','Madhya Pradesh','Maharashtra','Manipur','Meghalaya','Mizoram','Nagaland','Odisha','Puducherry','Punjab','Rajasthan','Sikkim','Tamil Nadu','Telangana','Tripura','Uttar Pradesh','Uttarakhand','West Bengal'];
const LOVE = ['Madhubani','Pattachitra','Blue pottery','Bidriware','Dhokra','Channapatna toys','Rogan','Metal craft','Textiles','Woodwork'];

/* current page in nav */
const here = (location.pathname.split('/').pop() || 'index.html');
$$('.nav a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });

/* Endless screen carousel: the screens drift slowly in a loop, like beads on a thread, so there is
   never an empty end. The card in the middle faces you; the rest turn away a little, as on a wheel.
   Arrows, arrow keys and dragging move it either way, and it always comes round again.
   It pauses while the pointer or keyboard focus is on it, and stays still for reduced motion. */
$$('.loop').forEach(loop => {
  const track = loop.querySelector('.track');
  const originals = [...track.children];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const speed = still ? 0 : +(loop.dataset.speed || 28); // pixels per second
  let setW = 0, x = 0, last = 0, held = false, glide = null, drag = null;
  const gap = () => parseFloat(getComputedStyle(track).columnGap) || 0;
  const step = () => originals[0].offsetWidth + gap();
  // Copies fill the strip so there is always a screen on both sides.
  const build = () => {
    $$('.copy', track).forEach(n => n.remove());
    setW = originals.length * step();
    const copies = Math.max(2, Math.ceil(loop.clientWidth / setW) + 2);
    for (let k = 0; k < copies; k++) originals.forEach(n => {
      const c = n.cloneNode(true); c.classList.add('copy'); c.setAttribute('aria-hidden', 'true'); c.inert = true;
      c.querySelectorAll('img').forEach(i => i.loading = 'eager');
      track.append(c);
    });
    // start one full set in, so moving left right away still shows screens
    if (!x) x = setW;
  };
  const wrap = () => { while (x >= 2 * setW) x -= setW; while (x < setW) x += setW; };
  const paint = () => {
    wrap();
    track.style.transform = `translate3d(${-x}px,0,0)`;
    if (still) return;
    const mid = loop.clientWidth / 2, s = step();
    for (const n of track.children) {
      const c = n.offsetLeft - x + n.offsetWidth / 2 - mid, t = Math.max(-2, Math.min(2, c / s));
      n.style.transform = `perspective(900px) translateY(${Math.abs(t) * 6}px) rotateY(${-t * 9}deg) scale(${1 - Math.abs(t) * 0.06})`;
      n.style.opacity = 1 - Math.abs(t) * 0.12;
    }
  };
  const frame = now => {
    const dt = Math.min(64, now - (last || now)); last = now;
    if (glide) {
      const k = Math.min(1, (now - glide.t0) / 520), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      x = glide.from + glide.by * e;
      if (k >= 1) glide = null;
    } else if (!held && !drag) x += speed * dt / 1000;
    paint();
    requestAnimationFrame(frame);
  };
  const move = d => { const s = step(); glide = { from: x, by: d * s, t0: performance.now() }; };
  // arrows
  const nav = document.querySelector(`[data-loop="${loop.id}"]`);
  if (nav) { nav.querySelector('.prev').addEventListener('click', () => move(-1)); nav.querySelector('.next').addEventListener('click', () => move(1)); }
  loop.tabIndex = 0;
  loop.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') { e.preventDefault(); move(-1); } if (e.key === 'ArrowRight') { e.preventDefault(); move(1); } });
  // pause while someone is looking closely
  loop.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') held = true; });
  loop.addEventListener('pointerleave', () => held = false);
  loop.addEventListener('focusin', () => held = true);
  loop.addEventListener('focusout', () => held = false);
  // drag or swipe either way
  loop.addEventListener('pointerdown', e => { drag = { x0: e.clientX, start: x, moved: false, id: e.pointerId }; glide = null; });
  addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = e.clientX - drag.x0;
    if (Math.abs(d) > 6 && !drag.moved) { drag.moved = true; loop.setPointerCapture(e.pointerId); loop.classList.add('dragging'); }
    if (drag.moved) x = drag.start - d;
  });
  const end = e => {
    if (!drag || e.pointerId !== drag.id) return;
    if (drag.moved) { const s = step(), r = Math.round((x - setW) / s) * s + setW; glide = { from: x, by: r - x, t0: performance.now() }; }
    loop.classList.remove('dragging'); drag = null;
  };
  addEventListener('pointerup', end); addEventListener('pointercancel', end);
  loop.addEventListener('click', e => { if (loop.classList.contains('dragging')) e.preventDefault(); }, true);
  loop.addEventListener('dragstart', e => e.preventDefault());
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { const f = (x - setW) / setW; build(); x = setW + f * setW; }, 150); });
  const go = () => { build(); paint(); requestAnimationFrame(frame); };
  const first = originals[0].querySelector('img');
  if (first && !first.complete) first.addEventListener('load', go, { once: true }); else go();
});

/* share buttons: <div class="share" data-share="text" data-url="..."> */
$$('[data-share]').forEach(box => {
  const url = box.dataset.url || SITE, text = box.dataset.share + ' ' + url;
  const wa = box.querySelector('.wa'), fb = box.querySelector('.fb'), cp = box.querySelector('.cp');
  if (wa) wa.href = 'https://wa.me/?text=' + encodeURIComponent(text);
  if (fb) fb.href = 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(url);
  if (cp) cp.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(url); cp.textContent = 'Link copied'; }
    catch (e) { cp.textContent = url.replace('https://', ''); }
  });
});

/* Craft map of India, drawn like the app's: every state coloured by the kind of craft it is best
   known for, a number on each state for how many crafts it has, and one small box with three or
   four of its crafts when you choose it. */
const MAP = window.PAHUN_STATES;
const slug = s => s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
$$('[data-count]').forEach(el => {
  const k = el.dataset.count;
  el.textContent = k === 'gi' ? (MAP ? MAP.total : '') : k === 'states' ? (MAP ? Object.keys(MAP.crafts).length : '') : k === 'all' ? CRAFTS.length : CRAFTS.filter(x => statusOf(x.status)[0] === k).length;
});
function stateMap(box, panel) {
  if (!MAP || !box) return null;
  const tint = '#e7e2d6';
  const fill = n => MAP.crafts[n] ? (MAP.colors[MAP.crafts[n].kind] || '#b83a24') : tint;
  const small = s => Math.max(s.box[2] - s.box[0], s.box[3] - s.box[1]) < 60;
  const shapes = MAP.states.map(s => `<g class="state${MAP.crafts[s.n] ? '' : ' none'}" data-n="${esc(s.n)}" tabindex="0" role="button" aria-label="${esc(s.n)}${MAP.crafts[s.n] ? ', ' + MAP.crafts[s.n].n + ' crafts' : ''}" style="transform-origin:${s.cx}px ${s.cy}px"><path d="${s.d}" fill="${fill(s.n)}"/></g>`).join('');
  const nums = MAP.states.filter(s => MAP.crafts[s.n]).map(s => {
    const r = small(s) ? 15 : 24;
    return `<g class="num" data-n="${esc(s.n)}" aria-hidden="true"><circle cx="${s.cx}" cy="${s.cy}" r="${r}"/><text x="${s.cx}" y="${s.cy + r * .36}" font-size="${r * 1.05}">${MAP.crafts[s.n].n}</text></g>`;
  }).join('');
  box.innerHTML = `<svg viewBox="-10 -10 ${MAP.w + 20} ${MAP.h + 20}" role="group" aria-label="Map of India. Choose a state to see its crafts.">${shapes}<g class="nums">${nums}</g></svg><div class="maptip" hidden></div>`;
  const svg = box.querySelector('svg'), tip = box.querySelector('.maptip'), layer = svg.querySelector('.nums');
  const g = n => svg.querySelector(`.state[data-n="${CSS.escape(n)}"]`);
  let sel = null;
  // On a phone the box sits under the map: bring it into view when a state is chosen.
  const reveal = () => { if (!sel || !panel) return; const r = panel.getBoundingClientRect(); if (r.bottom > innerHeight || r.top < 0) panel.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'nearest' }); };
  const tipAt = (n, el) => {
    const r = el.getBoundingClientRect(), b = box.getBoundingClientRect(), c = MAP.crafts[n];
    tip.textContent = n + (c ? ` · ${c.n} craft${c.n === 1 ? '' : 's'}` : ' · coming soon');
    tip.hidden = false; tip.style.left = (r.left - b.left + r.width / 2) + 'px'; tip.style.top = (r.top - b.top + r.height * .3) + 'px';
  };
  const choose = n => {
    sel = n === sel ? null : n;
    svg.classList.toggle('has-sel', !!sel);
    $$('.state', svg).forEach(x => x.classList.toggle('on', x.dataset.n === sel));
    $$('.num', svg).forEach(x => x.classList.toggle('on', x.dataset.n === sel));
    // the chosen state is drawn last, so it lifts above its neighbours, under the numbers
    if (sel) svg.insertBefore(g(sel), layer);
    tip.hidden = true;
    showState(panel, sel, () => choose(sel));
    if (history.replaceState) history.replaceState(null, '', sel ? '#' + slug(sel) : location.pathname);
  };
  $$('.state', svg).forEach(el => {
    const n = el.dataset.n;
    el.addEventListener('mouseenter', () => tipAt(n, el));
    el.addEventListener('mouseleave', () => tip.hidden = true);
    el.addEventListener('focus', () => tipAt(n, el));
    el.addEventListener('blur', () => tip.hidden = true);
    el.addEventListener('click', () => { choose(n); reveal(); });
    el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(n); } });
  });
  $$('.num', svg).forEach(el => el.addEventListener('click', () => { choose(el.dataset.n); reveal(); }));
  const legend = box.parentElement.querySelector('.kinds');
  if (legend) {
    const used = [...new Set(Object.values(MAP.crafts).map(c => c.kind))];
    legend.innerHTML = used.map(k => `<span><i style="background:${MAP.colors[k]}"></i>${esc(k)}</span>`).join('') + `<span><i style="background:${tint}"></i>Coming soon</span>`;
  }
  showState(panel, null);
  const h = location.hash.slice(1), hit = MAP.states.find(s => slug(s.n) === h);
  if (hit) choose(hit.n);
  return { choose: n => { if (n !== sel) choose(n); } };
}
function showState(panel, n, close) {
  if (!panel) return;
  if (!n) {
    panel.innerHTML = `<div class="stbox empty"><p class="tag">CHOOSE A STATE</p><h3>Each number is how many crafts that state has in the Pahun guide.</h3><p class="small">Tap a state on the map to see a few of its best-known crafts.</p></div>`;
    return;
  }
  const c = MAP.crafts[n];
  const tile = t => `<a class="ctile" href="/app/craft/${encodeURIComponent(t.id)}">${t.img ? `<img src="${t.img}" alt="${esc(t.name)}" width="120" height="120" loading="lazy"${t.credit ? ` title="${esc(t.credit)}"` : ''}>` : `<span class="noimg" style="background:${MAP.colors[t.kind] || '#b83a24'}">${esc(t.name.charAt(0))}</span>`}<span class="ct"><b>${esc(t.name)}</b><small>${esc(t.kind)}</small></span></a>`;
  const credits = c ? c.top.filter(t => t.credit) : [];
  panel.innerHTML = `<div class="stbox" role="region" aria-live="polite" aria-label="${esc(n)}">
    <div class="sthead"><div><h3>${esc(n)}</h3><p class="small">${c ? `${c.n} craft${c.n === 1 ? '' : 's'} in the Pahun guide` : 'Crafts coming soon'}</p></div><button type="button" class="x" aria-label="Close">×</button></div>
    ${c ? `<div class="ctiles">${c.top.map(tile).join('')}</div>
    <div class="stfoot"><a class="btn line" href="/app/map">${c.n > c.top.length ? `See all ${c.n} in the app` : 'Open the map in the app'}</a></div>
    ${credits.length ? `<p class="credit">Photos from Wikimedia Commons: ${credits.map(t => t.src ? `<a href="${esc(t.src)}" target="_blank" rel="noopener">${esc(t.credit.replace('Photo: ', ''))}</a>` : esc(t.credit.replace('Photo: ', ''))).join('; ')}.</p>` : ''}`
    : `<p class="mut" style="margin-top:10px">We are still adding crafts from ${esc(n)}. Know a maker from here?</p><div class="stfoot"><a class="btn line" href="join.html#artisan">Tell them about Pahun</a></div>`}
  </div>`;
  panel.querySelector('.x').addEventListener('click', () => close && close());
}
const homeMap = stateMap(document.getElementById('minimap'), document.getElementById('minibox'));
const bigMap = stateMap(document.getElementById('bigmap'), document.getElementById('bigbox'));

/* crafts page: search every craft, and a short list of crafts at risk */
const q = document.getElementById('q');
if (q && MAP) {
  const out = document.getElementById('qres');
  const every = Object.entries(MAP.crafts).flatMap(([st, c]) => c.all.map(([id, name]) => ({ st, id, name })));
  q.addEventListener('input', () => {
    const v = q.value.trim().toLowerCase();
    if (!v) { out.innerHTML = ''; return; }
    const hits = every.filter(x => (x.name + ' ' + x.st).toLowerCase().includes(v)).slice(0, 6);
    out.innerHTML = hits.length ? hits.map(x => `<li><a href="/app/craft/${encodeURIComponent(x.id)}">${esc(x.name)}</a><button type="button" class="chip" data-st="${esc(x.st)}">${esc(x.st)}</button></li>`).join('') : '<li class="mut">No craft matches yet.</li>';
  });
  out.addEventListener('click', e => { const b = e.target.closest('[data-st]'); if (b && bigMap) { bigMap.choose(b.dataset.st); document.getElementById('bigmap').scrollIntoView({ behavior: 'smooth', block: 'start' }); } });
}
const risk = document.getElementById('risk');
if (risk) {
  const show = CRAFTS.filter(c => statusOf(c.status)[0].includes('ndangered')).sort((a, b) => a.status.localeCompare(b.status) || a.name.localeCompare(b.name));
  risk.innerHTML = show.map(c => `<details class="rk"><summary><span><b>${esc(c.name)}</b><small>${esc(c.place)}, ${esc(c.state)}</small></span><span class="st"><i style="background:${statusOf(c.status)[1]};box-shadow:inset 0 0 0 1.5px #b83a24"></i>${esc(statusOf(c.status)[0])}</span></summary>
    <p>${esc(c.history)}</p><p class="small" style="margin-top:8px">Artisans: ${esc(c.count)}</p>
    <p class="add"><a href="join.html#artisan">Know someone who makes ${esc(c.name)}? Tell them about Pahun</a></p></details>`).join('');
}

/* waitlist forms */
$$('.wl').forEach(wl => {
  const fP = wl.querySelector('.fP'), fA = wl.querySelector('.fA'), fH = wl.querySelector('.fH');
  const tabs = $$('.seg button', wl);
  let role = wl.dataset.role || 'patron';
  $$('.crafts-love', wl).forEach(b => b.innerHTML = LOVE.map(c => `<label><input type="checkbox" name="crafts" value="${esc(c)}">${esc(c)}</label>`).join(''));
  $$('datalist.cl', wl).forEach(d => d.innerHTML = CRAFTS.map(c => `<option value="${esc(c.name)}">`).join(''));
  $$('datalist.sl', wl).forEach(d => d.innerHTML = STATES.map(c => `<option value="${esc(c)}">`).join(''));
  const setRole = r => {
    role = r;
    tabs.forEach(b => b.setAttribute('aria-selected', b.dataset.role === r));
    if (fP) fP.hidden = r !== 'patron';
    if (fA) fA.hidden = r !== 'artisan';
  };
  tabs.forEach(b => b.addEventListener('click', () => setRole(b.dataset.role)));
  const seg = wl.querySelector('.seg');
  if (seg) seg.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') { const n = role === 'patron' ? 'artisan' : 'patron'; setRole(n); tabs.find(b => b.dataset.role === n).focus(); }
  });
  if (tabs.length) {
    const fromHash = () => { if (location.hash === '#artisan' || location.hash === '#patron') setRole(location.hash.slice(1)); };
    addEventListener('hashchange', fromHash); setRole(role); fromHash();
  }
  const check = (f, d, r) => {
    if (!d.name.trim()) return 'Please add your name.';
    if (r !== 'artisan' && !/^\S+@\S+\.\S+$/.test(d.email)) return 'Please add a valid email.';
    if (r === 'artisan') {
      if (d.phone.replace(/\D/g, '').length < 8) return 'Please add a phone number we can reach.';
      if (!d.craft.trim() || !d.place.trim() || !d.state.trim()) return 'Please fill in your craft, village or town, and state.';
      if (d.email && !/^\S+@\S+\.\S+$/.test(d.email)) return 'That email does not look right.';
    }
    if (r === 'host' && !d.city.trim()) return 'Please tell us your city.';
    if (!f.consent.checked) return 'Please tick the box so we can contact you.';
    return '';
  };
  // Names, phone numbers and emails are never kept in the browser (older versions did: clear them).
  try { localStorage.removeItem('pahun-waitlist'); } catch (e) {}
  const done = wl.querySelector('.done'), view = wl.querySelector('.formview');
  const submit = async e => {
    e.preventDefault();
    const f = e.currentTarget, r = f.dataset.role, err = f.querySelector('.err'), btn = f.querySelector('.go');
    const fd = new FormData(f), d = {};
    for (const [k, v] of fd) if (k !== 'crafts' && k !== 'consent') d[k] = String(v);
    if (r === 'patron') d.crafts = fd.getAll('crafts').join(', ');
    const m = check(f, d, r);
    err.textContent = m;
    if (m) return;
    d.role = r; d.page = here; d.signedUp = new Date().toString();
    btn.disabled = true;
    try {
      if (PahunForms.live()) {
        // Artisans go to the partner approvals queue; patrons and hosts to the inbox.
        if (r === 'artisan') {
          await PahunForms.send('apply', { type: 'artisan', name: d.name, phone: (d.cc || '+91') + d.phone, email: d.email, city: d.place, state: d.state,
            details: { craft: d.craft, language: d.language, village: d.place }, source: 'website', captcha: PahunForms.token(f) });
        } else {
          await PahunForms.send('collect', { kind: 'contact', topic: 'Waitlist', name: d.name, email: d.email, phone: d.phone,
            message: `Waitlist (${r}): ${Object.entries(d).filter(([k]) => !['name', 'email', 'phone', 'signedUp', 'page', 'cf-turnstile-response'].includes(k)).map(([k, v]) => `${k}: ${v}`).join('; ')}`, captcha: PahunForms.token(f) });
        }
      } else if (WAITLIST_ENDPOINT) {
        const res = await fetch(WAITLIST_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(d) });
        if (!res.ok) throw new Error();
      }
      done.querySelector('h2').textContent = `Thank you, ${d.name.trim().split(/\s+/)[0]}`;
      done.querySelector('p').textContent = r === 'artisan'
        ? 'You are on the artisan waitlist. Our team will call or WhatsApp you to learn about your craft and plan a verification visit.'
        : r === 'host' ? 'We have your request. We will write to you when artisans plan visits to your city.'
        : 'You are on the patron waitlist. We will email you when Pahun opens. Know an artisan who should be on Pahun? Share this page with them.';
      view.hidden = true; done.hidden = false;
      f.reset();
    } catch (x) {
      err.textContent = x && x.userMessage ? x.userMessage : 'Sorry, that did not go through. Please try again in a moment.';
      PahunForms.reset(f);
    } finally { btn.disabled = false; }
  };
  [fP, fA, fH].forEach(f => f && f.addEventListener('submit', submit));
  wl.querySelector('.again').addEventListener('click', () => { done.hidden = true; view.hidden = false; });
});
}


/* ---------- Forms that reach the Pahun team (Supabase Edge Functions) ---------- */
// Settings in js/config.js. With a Turnstile site key, every form shows the "I'm not a robot" check.
var PahunForms = (function () {
  const cfg = window.PAHUN || {};
  const live = () => !!(cfg.supabaseUrl && cfg.supabaseAnonKey);
  let ts = null;
  function loadTurnstile() {
    if (!cfg.turnstileSiteKey || ts) return ts;
    ts = new Promise((ok) => {
      window.onPahunTurnstile = ok;
      const s = document.createElement('script');
      s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=onPahunTurnstile';
      s.async = true; s.defer = true;
      document.head.appendChild(s);
    });
    return ts;
  }
  function mountHuman(form) {
    if (!cfg.turnstileSiteKey) return;
    let box = form.querySelector('.human');
    if (!box) { box = document.createElement('div'); box.className = 'human'; form.querySelector('.go').before(box); }
    loadTurnstile().then(() => { if (!box.dataset.w) box.dataset.w = window.turnstile.render(box, { sitekey: cfg.turnstileSiteKey }); });
  }
  const token = (form) => { const i = form.querySelector('[name="cf-turnstile-response"]'); return i ? i.value : ''; };
  const reset = (form) => { const box = form.querySelector('.human'); if (box && box.dataset.w && window.turnstile) window.turnstile.reset(box.dataset.w); };
  async function send(fn, body) {
    const res = await fetch(`${cfg.supabaseUrl}/functions/v1/${fn}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', apikey: cfg.supabaseAnonKey, Authorization: `Bearer ${cfg.supabaseAnonKey}` },
      body: JSON.stringify(body),
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok) { const e = new Error('send failed'); e.userMessage = out.error; throw e; }
    return out;
  }
  // Forms on the partner and delete-account pages.
  function wire(sel, build, okText) {
    document.querySelectorAll(sel).forEach((f) => {
      const wl = f.closest('.wl'), err = f.querySelector('.err'), btn = f.querySelector('.go');
      if (live()) mountHuman(f);
      wl.querySelector('.again')?.addEventListener('click', () => { wl.querySelector('.done').hidden = true; wl.querySelector('.formview').hidden = false; });
      f.addEventListener('submit', async (e) => {
        e.preventDefault();
        const d = Object.fromEntries(new FormData(f));
        const m = build.check(d);
        err.textContent = m || '';
        if (m) return;
        btn.disabled = true;
        try {
          if (!live()) throw Object.assign(new Error('preview'), { userMessage: 'Forms open when Pahun launches. Please email hello@pahun.in for now.' });
          await send(build.fn, { ...build.body(d), captcha: token(f) });
          wl.querySelector('.formview').hidden = true; wl.querySelector('.done').hidden = false; f.reset();
        } catch (x) {
          err.textContent = (x && x.userMessage) || 'Sorry, that did not go through. Please try again in a moment.';
          reset(f);
        } finally { btn.disabled = false; }
      });
    });
  }
  document.addEventListener('DOMContentLoaded', () => {
    if (live()) document.querySelectorAll('form.fP, form.fA, form.fH').forEach(mountHuman);
    const digits = (s) => String(s || '').replace(/\D/g, '');
    wire('form.fX', {
      fn: 'apply',
      check: (d) => !d.name ? 'Add your name' : digits(d.phone).length < 10 ? 'Add a 10-digit phone number' : !d.city || !d.state ? 'Add your city and state' : !d.consent ? 'Tick the box so we can contact you' : '',
      body: (d) => ({ type: d.type, name: d.name, org: d.org, phone: (d.cc || '+91') + digits(d.phone), email: d.email, city: d.city, state: d.state, about: d.about, source: 'website' }),
    });
    wire('form.fD', {
      fn: 'collect',
      check: (d) => !d.name ? 'Add your name' : !d.phone && !d.email ? 'Add the phone or email on your account' : '',
      body: (d) => ({ kind: 'contact', topic: 'Privacy', name: d.name, phone: d.phone, email: d.email, message: 'Please delete my Pahun account and data.' }),
    });
  });
  return { live, send, token, reset };
})();

/* Reduced motion: the looping intro film stays on its first frame. */
if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.querySelectorAll('video[autoplay]').forEach((v) => { v.removeAttribute('autoplay'); v.pause(); });
}
