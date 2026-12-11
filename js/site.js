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

/* reels */
$$('[data-reel]').forEach(nav => {
  const reel = document.getElementById(nav.dataset.reel);
  const step = d => reel.scrollBy({ left: d * (reel.firstElementChild.offsetWidth + 18), behavior: 'smooth' });
  nav.querySelector('.prev').addEventListener('click', () => step(-1));
  nav.querySelector('.next').addEventListener('click', () => step(1));
  reel.tabIndex = 0;
  reel.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') step(-1); if (e.key === 'ArrowRight') step(1); });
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

/* map of India with craft pins */
const M = window.PAHUN_MAP;
const proj = (lat, lon) => [(lon - M.lon0) * M.K * M.S, (M.lat1 - lat) * M.S];
function drawMap(box, onPick) {
  if (!M || !box) return null;
  const pins = CRAFTS.map((c, i) => {
    const [x, y] = proj(c.lat, c.lon), col = statusOf(c.status)[1];
    return `<g class="pin" data-i="${i}" tabindex="0" role="button" aria-label="${esc(c.name)}, ${esc(c.state)}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6" fill="${col}"/></g>`;
  }).join('');
  box.innerHTML = `<svg viewBox="-6 -6 ${M.w + 12} ${M.h + 12}" role="img" aria-label="Map of India with ${CRAFTS.length} crafts pinned"><path class="land" d="${M.d}"/>${pins}</svg><div class="maptip" hidden></div>`;
  const tip = box.querySelector('.maptip'), svg = box.querySelector('svg');
  const show = g => {
    const c = CRAFTS[g.dataset.i], r = g.getBoundingClientRect(), b = box.getBoundingClientRect();
    tip.textContent = c.name + ' · ' + c.state; tip.hidden = false;
    tip.style.left = (r.left - b.left + r.width / 2) + 'px'; tip.style.top = (r.top - b.top) + 'px';
  };
  $$('.pin', svg).forEach(g => {
    g.addEventListener('mouseenter', () => show(g));
    g.addEventListener('focus', () => show(g));
    g.addEventListener('mouseleave', () => tip.hidden = true);
    g.addEventListener('blur', () => tip.hidden = true);
    const pick = () => onPick && onPick(+g.dataset.i);
    g.addEventListener('click', pick);
    g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(); } });
  });
  return svg;
}
const legend = el => { if (el) el.innerHTML = STATUS.map(([k, c]) => `<span><i style="background:${c};box-shadow:inset 0 0 0 1.5px #b83a24"></i>${k}</span>`).join(''); };
const statusBar = el => {
  if (!el) return;
  el.innerHTML = STATUS.map(([k, c]) => {
    const n = CRAFTS.filter(x => statusOf(x.status)[0] === k).length;
    return n ? `<span title="${k}: ${n}" style="width:${n / CRAFTS.length * 100}%;background:${c};box-shadow:inset 0 0 0 1px #b83a24"></span>` : '';
  }).join('');
};
$$('[data-count]').forEach(el => {
  const k = el.dataset.count;
  el.textContent = k === 'all' ? CRAFTS.length : CRAFTS.filter(x => statusOf(x.status)[0] === k).length;
});
legend(document.getElementById('legend'));
statusBar(document.getElementById('statusbar'));

/* home: small map that links to the guide */
const mini = document.getElementById('minimap');
if (mini) drawMap(mini, i => { location.href = 'crafts.html#' + slug(CRAFTS[i].name); });
function slug(s) { return s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }

/* crafts page */
const list = document.getElementById('craftList');
if (list) {
  const f = { status: 'All', region: 'All', type: 'All', q: '' };
  let svg;
  const groups = {
    status: ['All', ...STATUS.map(s => s[0])],
    region: ['All', 'North', 'East and Northeast', 'West and Central', 'South'],
    type: ['All', ...new Set(CRAFTS.map(c => c.type))]
  };
  for (const [g, opts] of Object.entries(groups)) {
    const box = document.getElementById('f-' + g);
    box.innerHTML = opts.map(o => `<button type="button" class="chip" aria-pressed="${o === 'All'}" data-v="${esc(o)}">${o === 'All' ? 'All ' + (g === 'type' ? 'kinds' : g === 'region' ? 'regions' : 'statuses') : esc(o)}</button>`).join('');
    box.addEventListener('click', e => {
      const b = e.target.closest('.chip'); if (!b) return;
      f[g] = b.dataset.v; $$('.chip', box).forEach(x => x.setAttribute('aria-pressed', x === b)); render();
    });
  }
  document.getElementById('q').addEventListener('input', e => { f.q = e.target.value.trim().toLowerCase(); render(); });
  const match = c => (f.status === 'All' || statusOf(c.status)[0] === f.status) && (f.region === 'All' || c.region === f.region) && (f.type === 'All' || c.type === f.type) &&
    (!f.q || (c.name + ' ' + c.place + ' ' + c.state + ' ' + c.type).toLowerCase().includes(f.q));
  const order = c => STATUS.findIndex(s => s[0] === statusOf(c.status)[0]);
  const card = c => {
    const [k, col] = statusOf(c.status), id = slug(c.name), none = /no (reliable |statewide )?count|^No count/i.test(c.count);
    return `<article class="craft" id="${id}" data-i="${CRAFTS.indexOf(c)}">
      <div class="top"><div><h3>${esc(c.name)}</h3><p class="where">${esc(c.place)}, ${esc(c.state)}</p></div><span class="st"><i style="background:${col};box-shadow:inset 0 0 0 1.5px #b83a24"></i>${esc(c.status)}</span></div>
      <dl><dt>Kind</dt><dd>${esc(c.type)}</dd><dt>GI tag</dt><dd>${esc(c.gi || 'Not listed')}</dd><dt>Artisans</dt><dd>${esc(c.count)}</dd></dl>
      <p>${esc(c.history)}</p>
      ${c.sources.length ? `<p class="src">Sources: ${c.sources.map(s => `<a href="${esc(s.u)}" target="_blank" rel="noopener">${esc(s.l)}</a>`).join('')}</p>` : ''}
      <p class="add">${none || k.includes('ndangered') ? `<a href="join.html#artisan">Know someone who makes ${esc(c.name)}? Tell them about Pahun</a>` : `<a href="join.html#artisan">Practise this craft? Join the artisan waitlist</a>`}</p>
    </article>`;
  };
  const pick = i => {
    const el = document.getElementById(slug(CRAFTS[i].name));
    if (!el) { f.status = f.region = f.type = 'All'; f.q = ''; document.getElementById('q').value = ''; $$('.filters .chip').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === 'All')); render(); }
    const t = document.getElementById(slug(CRAFTS[i].name));
    $$('.craft.on').forEach(x => x.classList.remove('on')); t.classList.add('on');
    $$('.pin', svg).forEach(p => p.classList.toggle('on', +p.dataset.i === i));
    t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  };
  function render() {
    const show = CRAFTS.filter(match).sort((a, b) => order(a) - order(b) || a.name.localeCompare(b.name));
    list.innerHTML = show.length ? show.map(card).join('') : '<p class="empty">No crafts match. Try another filter.</p>';
    document.getElementById('shown').textContent = show.length === CRAFTS.length ? `All ${CRAFTS.length} crafts, most at risk first` : `${show.length} of ${CRAFTS.length} crafts`;
    if (svg) $$('.pin', svg).forEach(p => p.style.opacity = show.includes(CRAFTS[p.dataset.i]) ? 1 : .18);
  }
  svg = drawMap(document.getElementById('bigmap'), pick);
  render();
  const h = location.hash.slice(1), hit = CRAFTS.findIndex(c => slug(c.name) === h);
  if (hit >= 0) setTimeout(() => pick(hit), 60);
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
