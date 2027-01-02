// Watch Atlas. Plain modules, no framework. Routes are plain hash names:
//   #browse  #identify  #quiz  #groups  #anatomy  #about  #w-<slug>  #g-<group>
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const plain = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’‘]/g, "'");
const app = $('#app');

// one flat colour per type of watch; everything on it is printed in the same dark ink
const TYPE = { dive: '#4a92ff', chronograph: '#ff5b3d', dress: '#ffabc4', 'pilot-field': '#adbb45', 'luxury-sport': '#5fd0e6', electronic: '#ffd21f', 'high-watchmaking': '#b893f3', everyday: '#c9d0d4' };
const ORDER = ['left', 'm75', 'm60', 'm45', 'm30', 'm15', 'front', 'p15', 'p30', 'p45', 'p60', 'p75', 'right'];
const VIEW_NAME = { left: 'Left side', right: 'Right side', front: 'Front', back: 'Back', top: 'From the top', bottom: 'From the bottom' };
const viewName = (k) => VIEW_NAME[k] || `Turned ${k.slice(1)}° to the ${k[0] === 'm' ? 'left' : 'right'}`;

let W = [], G = [], V = {}, ANAT = { chapters: [], terms: {} }, byId = {}, bySlug = {}, gBySlug = {};
// Normal build: every drawing is its own file under img/. Packed build (tools/build.py --pack): one file per watch under b/.
const BUNDLE = !!window.ATLAS_PACKED, fronts = {}, bundles = {};
// every file is asked for once; a request that failed is forgotten, so that a second try really tries again
const once = (cache, key, url, as) => (cache[key] ||= fetch(url).then((r) => { if (!r.ok) throw new Error(`${r.status} ${url}`); return r[as](); }).catch((e) => { delete cache[key]; throw e; }));
const details = {}, turns = {}, solids = {};
const bundle = (w) => once(bundles, w.id, `b/${w.id}.json`, 'json');
const front = (w) => (BUNDLE ? fronts[w.id] : `img/${w.slug}/front.svg`);
const detail = (w) => (BUNDLE ? bundle(w).then((b) => b.w) : once(details, w.id, `data/w/${w.slug}.json`, 'json'));
const photo = (w) => (BUNDLE ? bundle(w).then((b) => b.photo) : Promise.resolve(`img/${w.slug}/photo.jpg`));
const state = { seq: null, folds: new Set(), quiet: null, more: matchMedia('(min-width: 1000px)').matches, q: '', type: '', sort: 'rank', picks: {}, feats: new Set(), quiz: null, quizScope: 'top-100', quizMode: 'choice' };
const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage may be off */ } } };

const label = (key, v) => (v === undefined || v === null || v === '' ? '' : (V[key]?.[String(v)] || String(v)).split(' (')[0]);
const colours = (w) => `--bg:${TYPE[w.type]}`;
// Names: the width of the letters follows the length of the name. Short names are set wide, long ones narrow.
const wide = (t, room = 6.1) => { const words = t.split(/[\s-]+/), len = Math.max(...words.map((x) => x.length), t.length > 15 ? Math.ceil(t.length / 2) : t.length); return Math.round(Math.max(62, Math.min(125, 62 + ((room / len - 0.43) / 0.36) * 63))); };
// a long name on the watch page gets narrower letters first, then smaller ones, and only then a second line
function fit(el) {
  if (!el) return;
  el.style.cssText = 'white-space:nowrap';
  const max = parseFloat(getComputedStyle(el).fontSize), over = () => el.scrollWidth > el.clientWidth;
  for (let st = 92; over() && st > 62;) el.style.fontStretch = `${(st -= 3)}%`;
  for (let px = max; over() && px > max * 0.62;) el.style.fontSize = `${(px -= 2)}px`;
  if (over()) el.style.whiteSpace = '';
}
const SWATCH = { black: '#1b1d20', white: '#ffffff', silver: '#d9dddf', cream: '#efe3c2', grey: '#8b9196', blue: '#24497a', green: '#2f5a41', brown: '#6a4329', red: '#b3322a', orange: '#e57f2a', yellow: '#efc92f', gold: '#d8b05c', salmon: '#e7a68a', multicolour: 'linear-gradient(90deg,#b3322a 25%,#efc92f 25% 50%,#2f5a41 50% 75%,#24497a 75%)', open: 'repeating-linear-gradient(45deg,#8b9196 0 7px,#d8b05c 7px 14px)', screen: '#aab69a', steel: '#c3c8cb', 'yellow-gold': '#dcb155', 'rose-gold': '#dda084', 'two-tone': 'linear-gradient(90deg,#c3c8cb 34%,#dcb155 34% 66%,#c3c8cb 66%)', bronze: '#a5763a', coloured: 'linear-gradient(90deg,#4a92ff 50%,#ff5b3d 50%)' };
const OUTLINE = { round: '<circle cx="30" cy="30" r="21"/>', cushion: '<path d="M14 15Q30 8 46 15Q53 30 46 45Q30 52 14 45Q7 30 14 15Z"/>', tonneau: '<path d="M18 8H42Q52 30 42 52H18Q8 30 18 8Z"/>', square: '<path d="M11 11H49V49H11Z"/>', rectangle: '<path d="M16 7H44V53H16Z"/>', octagon: '<path d="M21 9H39L51 21V39L39 51H21L9 39V21Z"/>', oval: '<ellipse cx="30" cy="30" rx="25" ry="17"/>', asymmetric: '<path d="M10 14L44 8L52 34L30 52L8 42Z"/>', other: '<path d="M8 22Q8 10 20 10Q28 10 30 18Q32 10 42 10Q52 10 52 24Q52 50 30 50Q8 50 8 22Z"/>' };
const name = (w) => `${w.brand} ${w.model}`;
const short = (w) => w.model.replace(/ \(.*\)$/, '');       // without the note in brackets that keeps two versions apart in a list
const tile = (w, rank, off) => `<a class="tile" href="#w-${w.slug}" style="${colours(w)}">${rank ? `<span class="rk">${rank}</span>` : ''}<span class="pic"><img loading="lazy" src="${front(w)}" alt="">${off ? `<span class="soon">Other ${esc(off.toLowerCase())}</span>` : w.ph ? '<span class="soon">Drawing to come</span>' : ''}</span><span class="nm"><b style="font-stretch:${wide(w.model)}%">${esc(w.model)}</b><small>${esc(w.brand)}, ${esc(w.year)}</small></span></a>`;
const grid = (list, ranks) => (list.length ? `<div class="grid">${list.map((w, i) => tile(w, ranks?.[i])).join('')}</div>` : '<p class="empty">No watch matches. Remove a word or a filter.</p>');

function search(list, q) {
  const words = plain(q).split(/\s+/).filter(Boolean);
  if (!words.length) return list;
  const phrase = words.join(' ');
  const hit = list.filter((w) => words.every((t) => w.hay.includes(t)));
  const score = (w) => (plain(name(w)).includes(phrase) ? 0 : w.hay.includes(phrase) ? 1 : 2);
  return hit.map((w) => [score(w), w]).sort((a, b) => a[0] - b[0] || (a[1].rank || 999) - (b[1].rank || 999)).map((p) => p[1]);
}
const shuffle = (a) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
// four names: the right one, up to two of its lookalikes, then others of the same type
const choices = (w, ids) => { const pool = ids.filter((i) => i !== w.id && !byId[i].ph), near = shuffle(w.look.filter((i) => byId[i] && !byId[i].ph)).slice(0, 2), same = shuffle(pool.filter((i) => byId[i].type === w.type && !near.includes(i))), rest = shuffle(pool.filter((i) => !near.includes(i) && !same.includes(i))); return shuffle([w.id, ...[...near, ...same, ...rest].slice(0, 3)]); };
// watches answered wrong in the quiz stay here until they are answered right
const missed = () => (store.get('atlas-missed') || []).filter((i) => byId[i] && !byId[i].ph);
const mark = (id, ok) => store.set('atlas-missed', ok ? missed().filter((i) => i !== id) : [...new Set([...missed(), id])]);
const sorters = { rank: (a, b) => (a.rank || 999) - (b.rank || 999), year: (a, b) => a.y - b.y, maker: (a, b) => name(a).localeCompare(name(b)) };

// ---------- browse ----------
function browse() {
  const types = Object.keys(V.type).filter((t) => W.some((w) => w.type === t)), drawnOnes = W.filter((w) => !w.ph), soon = W.length - drawnOnes.length;
  app.innerHTML = `<div class="stack"><section class="day bleed" id="day" aria-label="Quick quiz"></section>
  <div class="intro"><p class="lead">${W.length} well-known watches, ${soon ? `${drawnOnes.length} of them drawn so far` : 'all drawn'}. Turn them, look at the back and learn to tell them apart by shape.</p><p><a class="btn" href="#identify">Identify a watch in front of you</a></p></div>
  <div><div class="find bleed"><input id="q" type="search" autocomplete="off" aria-label="Search the watches" placeholder="Search: blue dial, octagon" value="${esc(state.q)}"><select id="sort" aria-label="Sort by"><option value="rank">Icons first</option><option value="year">By year</option><option value="maker">By maker</option></select></div>
  <div class="types bleed" role="group" aria-label="Type of watch"><button class="chip" data-type="" aria-pressed="${!state.type}">All <small>${W.length}</small></button>${types.map((t) => `<button class="chip" data-type="${t}" aria-pressed="${state.type === t}"><i style="background:${TYPE[t]}"></i>${esc(V.type[t])} <small>${W.filter((w) => w.type === t).length}</small></button>`).join('')}</div>
  <div id="res" style="gap:0"></div></div><p class="status" role="status" id="st"></p></div>`;
  $('#sort').value = state.sort;
  const draw = () => {
    let list = W.filter((w) => !state.type || w.type === state.type);
    list = state.q.trim() ? search(list, state.q) : [...list].sort(sorters[state.sort]);
    $('#res').innerHTML = grid(list);
    $('#st').textContent = list.length === W.length ? `All ${W.length} watches.` : `${list.length} ${list.length === 1 ? 'watch' : 'watches'} found.`;
  };
  $('#q').addEventListener('input', (e) => { state.q = e.target.value; draw(); });
  $('#sort').addEventListener('change', (e) => { state.sort = e.target.value; draw(); });
  $$('[data-type]').forEach((b) => b.addEventListener('click', () => { state.type = state.type === b.dataset.type ? '' : b.dataset.type; $$('[data-type]').forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.type === state.type))); draw(); }));
  draw(); day();
}
// a watch to recognise before you do anything else: another one on every visit
function day(next) {
  const list = W.filter((w) => !w.ph);
  if (!list.length) return;
  if (next || !state.day) { const last = store.get('atlas-day')?.id, w = shuffle(list.filter((x) => x.id !== last))[0] || list[0]; state.day = { id: w.id, opts: choices(w, list.map((x) => x.id)), got: null }; store.set('atlas-day', { id: w.id }); }
  const w = byId[state.day.id];
  const d = state.day, el = $('#day'), done = d.got !== null;
  el.style.setProperty('--bg', done ? TYPE[w.type] : '');
  el.innerHTML = `<div class="pic"><img src="${front(w)}" alt="${done ? esc(name(w)) : 'Drawing of the watch to recognise'}"></div><div class="ask">${done
    ? `<h1>${esc(w.model)}</h1><p role="status"><b>${d.got === w.id ? 'Right.' : `It is not the ${esc(byId[d.got] ? name(byId[d.got]) : 'one you picked')}.`}</b> ${esc(w.brand)}, since ${esc(w.year)}. ${esc(w.tagline)}.</p><p style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" style="color:#fff" href="#w-${w.slug}">Open its page</a><button class="btn ghost" id="dnext" style="color:var(--ink);border-color:var(--ink);background:none">Next watch</button></p><p><a href="#quiz">Play the full quiz</a></p>`
    : `<h1>Which watch is this?</h1><div class="opts">${d.opts.map((i) => `<button class="opt" data-id="${i}" style="background:#fff;color:var(--ink);border-color:var(--ink)">${esc(name(byId[i]))}</button>`).join('')}</div>`}</div>`;
  $$('.opt', el).forEach((b) => b.addEventListener('click', () => { d.got = +b.dataset.id; mark(w.id, d.got === w.id); day(); $('#dnext')?.focus({ preventScroll: true }); }));
  $('#dnext')?.addEventListener('click', () => { day(true); $('#day .opt')?.focus({ preventScroll: true }); });
}

// ---------- the turning drawing ----------
const turnSvg = (w) => (BUNDLE ? bundle(w).then((b) => b.turn) : once(turns, w.id, `img/${w.slug}/turn.svg`, 'text'));
// The stage starts with the small front drawing. The file with all the views is thirty times larger: it takes that place, in the
// same spot, when it is there. A view that was asked for before then shows as soon as it can. onView runs on every new view.
function turner(stage, box, w, onView) {
  const range = $('input', box), hint = $('.hint', stage); let svg = null, busy = false, cur = 'front', x0 = null, i0 = 6;
  const paint = () => { $$('.v', svg).forEach((g) => g.classList.toggle('on', g.dataset.v === cur)); svg.setAttribute('aria-label', `Simplified drawing of the ${name(w)}. ${viewName(cur)}`); };
  const load = async () => {
    if (svg || busy) return;
    busy = true;
    try {
      const t = document.createElement('template'); t.innerHTML = await turnSvg(w);
      if (!stage.isConnected) return;
      svg = $('svg', t.content); svg.setAttribute('role', 'img'); paint(); $('.fr img', stage).replaceWith(svg);
      if (hint.dataset.wait) hint.remove();
    } catch (e) { if (hint.dataset.wait) hint.textContent = 'Could not load this view. Try again'; }
    busy = false;
  };
  const show = (k, user) => {
    cur = k;
    const i = ORDER.indexOf(k); if (i >= 0) range.value = i;
    range.setAttribute('aria-valuetext', viewName(k)); $$('[data-view]', box).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.view === k)));
    if (svg) { paint(); if (user) hint.remove(); } else if (user) { hint.dataset.wait = 1; hint.textContent = 'Loading this view…'; load(); }
    onView(k);
  };
  range.addEventListener('input', () => show(ORDER[+range.value], true));
  $$('[data-view]', box).forEach((b) => b.addEventListener('click', () => show(b.dataset.view, true)));
  stage.addEventListener('pointerdown', (e) => { x0 = e.clientX; i0 = ORDER.includes(cur) ? ORDER.indexOf(cur) : 6; stage.setPointerCapture(e.pointerId); stage.classList.add('drag'); });
  stage.addEventListener('pointermove', (e) => { if (x0 === null || Math.abs(e.clientX - x0) < 9) return; const i = Math.max(0, Math.min(12, i0 - Math.round((e.clientX - x0) / 22))); if (ORDER[i] !== cur) show(ORDER[i], true); });
  const end = () => { x0 = null; stage.classList.remove('drag'); };
  stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
  show('front');
  return { show, load };
}
// The same stage for a watch that has a 3D file: it turns in every direction. It starts with the front drawing too, and a browser that
// cannot show the 3D file gets the normal turning drawing. Both give back the same two functions.
const solid = (w) => (solids[w.id] ||= fetch(`img/${w.slug}/model.glb`).then((r) => { if (!r.ok) throw new Error(r.status); return r.blob(); }).catch((e) => { delete solids[w.id]; throw e; }));
const LOOK = { front: [0, 0], back: [180, 0], left: [-90, 0], right: [90, 0], top: [0, -90], bottom: [0, 90] };
let live = null;
const MAX = 4, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const ZOOM = '<div class="zoom" role="group" aria-label="Zoom"><button data-zoom="in" aria-label="Zoom in">+</button><button data-zoom="out" aria-label="Zoom out">−</button></div>';
function turner3d(stage, box, w, onView) {
  const range = $('input', box), hint = $('.hint', stage), off = new AbortController(), on = (el, type, fn) => el.addEventListener(type, fn, { signal: off.signal, passive: false });
  let at = [0, 0], zoom = 1, mid = [0, 0], view = 'front', drawn = null, busy = false, plan = null, run = 0, from = null, pair = null;
  const fingers = new Map();
  const words = () => { const [y, p] = at, side = Math.round(Math.abs(y) > 90 ? 180 - Math.abs(y) : Math.abs(y)); return VIEW_NAME[view] || [Math.abs(y) > 90 ? 'Back' : 'Front', side && `turned ${side}° to the ${y > 0 ? 'right' : 'left'}`, Math.round(p) && `tilted ${Math.round(Math.abs(p))}° ${p < 0 ? 'down' : 'up'}`].filter(Boolean).join(', '); };
  const label = () => { range.value = Math.max(-90, Math.min(90, at[0])); range.setAttribute('aria-valuetext', words()); $$('[data-view]', box).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.view === view))); drawn?.canvas.setAttribute('aria-label', `Simplified 3D drawing of the ${name(w)}. ${words()}`); };
  const put = (y, p) => { at = [((y + 540) % 360) - 180 || 0, Math.max(-90, Math.min(90, p))]; paint(); };
  const paint = () => drawn?.draw(...at, zoom, ...mid);
  const stop = () => { cancelAnimationFrame(run); run = 0; };
  const used = () => { if (drawn) hint.remove(); else { hint.dataset.wait = 1; hint.textContent = 'Loading this view…'; load(); } };
  const show = (k, user) => {
    const [y, p] = LOOK[k], a = at, turn = ((y - a[0] + 540) % 360) - 180; stop(); view = k;
    const z = zoom, m = mid; lens(1, [0, 0]);      // a named view always shows the whole watch
    glide(420, (e) => { zoom = z + (1 - z) * e; mid = [m[0] * (1 - e), m[1] * (1 - e)]; put(a[0] + turn * e, a[1] + (p - a[1]) * e); });
    const now = at; at = [y, p]; label(); at = now; if (user) used(); onView(k);
  };
  // runs step(0..1) over some time, or at once when nothing is drawn yet or the visitor wants less motion
  function glide(ms, step) {
    if (!drawn || matchMedia('(prefers-reduced-motion: reduce)').matches) { step(1); return; }
    const t0 = performance.now(), next = (t) => { const q = clamp((t - t0) / ms, 0, 1); step(q * q * (3 - 2 * q)); run = q < 1 ? requestAnimationFrame(next) : 0; }; run = requestAnimationFrame(next);
  }
  // zoom: how large, and which spot of the drawing stands in the middle, no further than the edge of the drawing
  const unit = () => stage.clientHeight / 248;
  const keep = (z, m) => [[100, stage.clientWidth], [124, stage.clientHeight]].map(([half, px], i) => { const room = Math.max(0, half - px / 2 / unit() / z); return clamp(m[i], -room, room); });
  function lens(z, m) {
    zoom = clamp(z, 1, MAX); mid = keep(zoom, m); stage.classList.toggle('zoomed', zoom > 1);
    $$('[data-zoom]', stage).forEach((b) => b.setAttribute('aria-disabled', String(b.dataset.zoom === 'in' ? zoom >= MAX : zoom <= 1)));
  }
  const spot = (x, y) => { const r = stage.getBoundingClientRect(); return [(x - r.left - r.width / 2) / unit(), (y - r.top - r.height / 2) / unit()]; };
  const close = (z, s) => { const was = zoom, m = mid, n = clamp(z, 1, MAX); hint.remove(); onView(view); lens(n, [m[0] + s[0] * (1 / was - 1 / n), m[1] + s[1] * (1 / was - 1 / n)]); paint(); };      // what lies under s stays under s
  const slide = (x, y) => { const m = mid; lens(zoom, [m[0] + x / unit() / zoom, m[1] + y / unit() / zoom]); paint(); return m[0] !== mid[0] || m[1] !== mid[1]; };
  const closer = (z, s) => { stop(); const was = zoom; glide(200, (e) => close(was + (z - was) * e, s)); };
  const free = (y, p) => { stop(); view = ''; put(y, p); label(); used(); onView(''); };
  const load = async () => {
    if (drawn || busy || plan) return;
    busy = true;
    try {
      const [{ open3d }, file] = await Promise.all([import('./three-d.js'), solid(w)]), o = await open3d(file);
      if (!stage.isConnected) { o.free(); return; }
      o.canvas.setAttribute('role', 'img'); drawn = o; $('.fr img', stage).remove(); stage.prepend(o.canvas); stage.insertAdjacentHTML('beforeend', ZOOM); lens(1, [0, 0]); paint(); label(); live = o;
      $$('[data-zoom]', stage).forEach((b) => on(b, 'click', () => closer(zoom * (b.dataset.zoom === 'in' ? 1.6 : 1 / 1.6), [0, 0])));
      o.canvas.addEventListener('gone', () => stage.isConnected && instead()); if (hint.dataset.wait) hint.remove();
    } catch (e) { if (stage.isConnected) instead(); }
    busy = false;
  };
  function instead() {
    off.abort(); stop(); const k = LOOK[view] ? view : 'front';
    if (drawn) { const im = new Image(); im.src = front(w); im.draggable = false; im.alt = ''; drawn.canvas.remove(); $('.zoom', stage)?.remove(); stage.classList.remove('zoomed', 'drag'); $('.fr', stage).prepend(im); } if (!hint.isConnected) { delete hint.dataset.wait; hint.textContent = 'Drag to turn'; stage.append(hint); }
    Object.assign(range, { min: 0, max: 12, value: 6 }); plan = turner(stage, box, w, onView); if (k !== 'front') plan.show(k, true); plan.load();
  }
  Object.assign(range, { min: -90, max: 90, value: 0 });
  on(range, 'input', () => { view = +range.value === 0 ? 'front' : ''; const v = view; free(+range.value, 0); view = v; label(); });
  $$('[data-view]', box).forEach((b) => on(b, 'click', () => show(b.dataset.view, true)));
  // one finger or the mouse turns the watch; two fingers zoom and move it
  const pinch = () => { const [a, b] = [...fingers.values()]; return { far: Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2 }; };
  const grip = () => { from = pair = null; const f = [...fingers.values()]; if (f.length === 1) from = { x: f[0][0], y: f[0][1], at, moved: false }; else if (f.length > 1) pair = pinch(); };
  on(stage, 'pointerdown', (e) => { if (e.button || e.target.closest('.zoom')) return; fingers.set(e.pointerId, [e.clientX, e.clientY]); grip(); stage.setPointerCapture(e.pointerId); stage.classList.add('drag'); });
  on(stage, 'pointermove', (e) => {
    if (!fingers.has(e.pointerId)) return;
    fingers.set(e.pointerId, [e.clientX, e.clientY]);
    if (pair) { const was = pair; pair = pinch(); if (!drawn) return; stop(); slide(was.x - pair.x, was.y - pair.y); close(zoom * pair.far / was.far, spot(pair.x, pair.y)); return; }
    const x = e.clientX - from.x, y = e.clientY - from.y; if (!from.moved && Math.hypot(x, y) < 5) return;
    from.moved = true; free(from.at[0] - (Math.abs(from.at[1]) > 89 ? 0 : x * 0.5 / zoom), from.at[1] - y * 0.5 / zoom);
  });
  const end = (e) => { if (!fingers.delete(e.pointerId)) return; grip(); if (!fingers.size) stage.classList.remove('drag'); };
  on(stage, 'pointerup', end); on(stage, 'pointercancel', end);
  on(stage, 'touchmove', (e) => { if (e.touches.length > 1 && e.cancelable) e.preventDefault(); });
  on(stage, 'dblclick', (e) => { if (drawn && !e.target.closest('.zoom')) closer(zoom > 1 ? 1 : 2.5, spot(e.clientX, e.clientY)); });
  // a pinch on a trackpad comes in as a wheel with Ctrl; Safari has its own events for it. Two fingers move a watch that is zoomed in, and scroll the page at its edge
  on(stage, 'wheel', (e) => {
    if (!drawn) return;
    const px = e.deltaMode ? 16 : 1;
    if (e.ctrlKey || e.metaKey) { e.preventDefault(); stop(); close(zoom * Math.exp(-clamp(e.deltaY * px, -30, 30) * 0.01), spot(e.clientX, e.clientY)); } else if (zoom > 1) { stop(); if (slide(e.deltaX * px, e.deltaY * px)) e.preventDefault(); }
  });
  let first = 1;
  on(stage, 'gesturestart', (e) => { if (fingers.size) return; e.preventDefault(); first = zoom; });
  on(stage, 'gesturechange', (e) => { if (fingers.size || !drawn) return; e.preventDefault(); stop(); close(first * e.scale, spot(e.clientX, e.clientY)); });
  label();
  return { show: (k, user) => (plan ? plan.show(k, user) : show(k, user)), load: () => (plan ? plan.load() : load()) };
}
const CONTROLS = `<input type="range" min="0" max="12" step="1" value="6" aria-label="Turn the watch from its left side to its right side"><div class="scale" aria-hidden="true"><span>Left side</span><span>Front</span><span>Right side</span></div><div class="views" role="group" aria-label="View">${['front', 'back', 'top', 'bottom'].map((k) => `<button data-view="${k}" aria-pressed="false">${k[0].toUpperCase() + k.slice(1)}</button>`).join('')}</div>`;

// ---------- watch page ----------
const BASIS = { photo: 'drawn from photos', research: 'drawn from a related watch or a description', estimate: 'an estimate' };
const SIZE = { width_mm: ['Width', ' mm'], thickness_mm: ['Thickness', ' mm'], lug_to_lug_mm: ['Lug to lug', ' mm'], weight_g: ['Weight', ' g'], glass: ['Glass', ''], water_resistance_m: ['Water resistance', ' m'] };
const SOLD = { new: 'New', used: 'Pre-owned only', both: 'Pre-owned and new', auction: 'At auction' };
const MONTH = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const out = (url, text, more = '') => `<a href="${esc(url)}" target="_blank" rel="noopener"${more}>${esc(text)}</a>`;
const sentence = (t) => t[0].toUpperCase() + t.slice(1) + (/[.!?]$/.test(t) ? '' : '.');
function price(w) {
  const p = w.price, num = (n) => n.toLocaleString('en-GB'), mil = (n) => String(+(n / 1e6).toFixed(2)), [y, m] = p.date.split('-');
  const range = p.high === undefined ? num(p.low ?? 0) : p.low >= 1e6 ? `${mil(p.low)}${p.high > p.low ? `–${mil(p.high)}` : ''} million` : num(p.low) + (p.high > p.low ? `–${num(p.high)}` : '');
  const soft = [p.high === undefined && 'from', p.estimate && 'about'].filter(Boolean).join(' ');
  return `<div class="price" role="group" aria-label="Price"><p>${p.state === 'none' ? '<b>Not for sale</b>' : `<b>${soft ? `<small>${soft}</small> ` : ''}€${range}</b> <span>${SOLD[p.state]}</span>`}</p>
  <details><summary>Checked in ${MONTH[m - 1]} ${y}</summary><p>${esc(sentence(p.covers))}${p.estimate ? ' This is an estimate.' : ''} ${p.link ? out(p.link, 'Read more') : p.state === 'none' ? '' : out(`https://www.chrono24.com/search/index.htm?dosearch=true&query=${encodeURIComponent(name(w))}`, 'See live prices')}</p></details></div>`;
}
// fetch a watch before it is opened: its text and front drawing, and with all also the large file that lets it turn
const ahead = (w, all) => { if (!w) return; detail(w).catch(() => {}); if (!BUNDLE) new Image().src = front(w); if (all && !w.ph && !navigator.connection?.saveData) (w.d3 ? solid(w) : turnSvg(w)).catch(() => {}); };
// for screen readers, and only when it takes a while
let said = '';
const say = (t) => { if (t && t === said) t += '\u00A0'; if (t) said = t; $('#busy').textContent = t; };
// the poster stands at once, from what the list of watches already knows; the text and the turning views fill in
function watch(slug) {
  const idx = bySlug[slug];
  if (!idx) return missing();
  live?.free(); live = null;
  // the row of watches you came from (a search, a group, the candidates), else the Top 100 order
  const seq = state.seq && state.seq.includes(idx.id) ? state.seq : [...W].sort(sorters.rank).map((x) => x.id);
  const at = seq.indexOf(idx.id), prev = byId[seq[at - 1]], next = byId[seq[at + 1]];
  const maker = G.find((g) => g.kind === 'brand' && g.ids.includes(idx.id)), [ref, refUrl, probably] = idx.real;
  app.innerHTML = `<article class="wpage" style="${colours(idx)}"><div class="poster${idx.ph ? ' ph' : ''}">
    <nav class="pager" aria-label="Previous and next watch">${prev ? `<a rel="prev" href="#w-${prev.slug}"><span aria-hidden="true">←</span> <span class="pn">${esc(short(prev))}</span></a>` : '<span></span>'}<span class="status">${at + 1} of ${seq.length}</span>${next ? `<a rel="next" href="#w-${next.slug}"><span class="pn">${esc(short(next))}</span> <span aria-hidden="true">→</span></a>` : '<span></span>'}</nav>
    <header class="wh"><h1>${esc(short(idx))}</h1><p>${maker ? `<a href="#g-${maker.slug}">${esc(idx.brand)}</a>` : esc(idx.brand)}${idx.brand.endsWith('.') ? '' : '.'} ${esc(idx.tagline)}</p><p>Since ${/s$/.test(idx.year) ? 'the ' : ''}${esc(idx.year)} · ${probably ? 'probably ' : ''}${out(refUrl, `${ref} ↗`, ` aria-label="${esc(ref)}, see the real watch, opens in a new tab"`)}</p></header>
    <section class="viewer" aria-label="${idx.ph ? 'Placeholder' : 'Drawing you can turn'}">
      <div class="stage" id="stage"><div class="fr"><img src="${front(idx)}" fetchpriority="high" draggable="false" alt="${idx.ph ? '' : `Simplified drawing of the ${esc(name(idx))}. Front`}"></div>${idx.ph ? '' : '<span class="hint">Drag to turn</span>'}</div>
      ${idx.ph ? '<p class="soon-note"><b>The drawing is still to come.</b> This rough stand-in only shows the shape of the case and the main colours.</p>' : `<div class="ctl" id="ctl"><div class="say" id="say" aria-live="polite" hidden></div>${CONTROLS}</div>`}
    </section></div>
  <div class="info" aria-busy="true"><section class="prose"><h2>What makes it special</h2><div class="bars" aria-hidden="true"></div></section></div></article>`;
  document.title = `${name(idx)} · Watch Atlas`;
  fit($('.wh h1'));
  const page = $('.wpage'), turn = idx.ph ? null : (idx.d3 ? turner3d : turner)($('#stage'), $('#ctl'), idx, () => state.quiet?.());
  if (idx.credit) photo(idx).then((u) => { const im = new Image(); im.src = u; return im.decode().then(() => { const hd = $('.wh', page); hd.style.setProperty('--ph', `url("${u}")`); hd.classList.add('hasph'); }); }).catch(() => {});
  // somebody who steps quickly through the watches does not need the large file of each one
  if (turn) setTimeout(() => page.isConnected && turn.load(), turns[idx.id] ? 0 : 120);
  const text = () => {
    const slow = setTimeout(() => page.isConnected && say('Loading the text'), 600);
    detail(idx).then((w) => { if (page.isConnected) { story(w, idx, $('.info', page), turn); setTimeout(() => page.isConnected && (ahead(next, true), ahead(prev)), 300); } }, () => {
      if (!page.isConnected) return;
      $('.info', page).innerHTML = '<section class="prose"><h2>What makes it special</h2><p role="alert">The text could not be loaded. Check your connection.</p><p><button class="btn" id="retry">Try again</button></p></section>';
      $('#retry').addEventListener('click', (e) => { e.target.disabled = true; text(); });
    }).finally(() => { clearTimeout(slow); if (page.isConnected) { say(''); $('.info', page).removeAttribute('aria-busy'); } });
  };
  text();
}
// everything beside or under the poster
function story(w, idx, box, turn) {
  const looks = w.lookalikes.map((l) => byId[l.id]).filter(Boolean), few = looks.length > 5 ? 4 : looks.length;
  const groups = G.filter((g) => g.ids.includes(w.id) && ['Lists', 'Collections', 'Type', 'Families'].includes(g.section));
  const src = (n) => (typeof n === 'number' && w.sources[n - 1] ? ` ${out(w.sources[n - 1].url, `[${n}]`, ` aria-label="Source ${n}"`)}` : n === 'est' ? ' (estimate)' : '');
  const sizes = Object.entries(SIZE).filter(([k]) => w.specs[k]?.v !== undefined && w.specs[k].v !== null).map(([k, [n, unit]]) => `<dt>${n}</dt><dd>${esc(w.specs[k].v)}${unit}${src(w.specs[k].src)}${w.specs[k].note ? ` <span class="note">${esc(w.specs[k].note)}</span>` : ''}</dd>`).join('');
  const part = (p, i) => `<li>${p.at && !idx.ph ? `<button data-i="${i}" aria-label="Show part ${i + 1}, ${esc(p.name)}, on the drawing">${i + 1}</button>` : `<span class="n" aria-hidden="true">${i + 1}</span>`}<p><b>${esc(p.name)}.</b> ${esc(p.text)}</p></li>`;
  const parts = w.parts.map((p, i) => ({ ...p, html: part(p, i) }));
  const fold = (id, title, body) => `<details data-fold="${id}" ${state.folds.has(id) ? 'open' : ''}><summary>${title}</summary><div class="prose">${body}</div></details>`;
  box.innerHTML = `<section class="prose"><h2>What makes it special</h2><p>${esc(w.story)}</p><p class="small">${esc(idx.ph ? w.note.replace(/^The drawing shows/, 'The drawing is still to come. It will show') : w.note)}</p>${price(w)}</section>
    <section class="prose"><h2>Similar</h2><div class="looks">${looks.map((o, i) => `<a class="look" href="#w-${o.slug}" style="${colours(o)}" ${i < few ? '' : 'hidden'}><img loading="lazy" src="${front(o)}" alt=""><span><b>${esc(short(o))}</b><small>${esc(o.brand)}</small></span></a>`).join('')}</div>${few < looks.length ? `<button class="chip" id="more">Show all ${looks.length}</button>` : ''}</section>
    <section class="folds">
    ${fold('parts', 'Every part', `<h3>Look for these first</h3><ul class="first">${w.identify.map((x) => `<li>${esc(x)}</li>`).join('')}</ul><h3>The whole watch</h3><p>${esc(w.summary)}</p><h3>Part by part</h3>${V.parts.map(([title, rows]) => `<h4>${title}</h4><ol class="parts">${parts.filter((p) => rows.includes(p.of || p.name)).map((p) => p.html).join('')}</ol>`).join('')}${sizes ? `<h3>Sizes and materials</h3><dl class="kv">${sizes}</dl>` : ''}`)}
    ${fold('sides', 'Back and sides', `<p>${esc(w.views.back)}</p><p>${esc(w.views.side)}</p>${idx.ph ? '' : `<p class="small">On the drawing the back is ${BASIS[w.views.basis.back] || 'drawn'} and the sides are ${BASIS[w.views.basis.side] || 'drawn'}.</p>`}`)}
    ${fold('sources', 'Sources and doubts', `${w.uncertain?.length ? `<h3>Still uncertain</h3><ul class="first">${w.uncertain.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>` : ''}<h3>Sources</h3><ol class="src">${w.sources.map((s) => `<li>${out(s.url, s.title)}</li>`).join('')}</ol>${w.photo ? `<p class="small">Photo behind the name: ${out(w.photo.url, w.photo.by)}, ${esc(w.photo.licence)}.</p>` : ''}`)}
    </section>
    <section class="prose"><h2>Found in</h2><div class="glist">${groups.map((g) => `<a class="chip" href="#g-${g.slug}">${esc(g.name)}</a>`).join('')}</div></section>`;
  $$('[data-fold]').forEach((d) => d.addEventListener('toggle', () => state.folds[d.open ? 'add' : 'delete'](d.dataset.fold)));
  $('#more')?.addEventListener('click', (e) => { $$('.look').forEach((a) => { a.hidden = false; }); e.target.remove(); $$('.look')[few].focus(); });
  if (!turn) return;
  // a number in the parts list shows itself on the drawing, with its text beside the controls
  const stage = $('#stage'), say = $('#say');
  function quiet() { say.hidden = true; $('.num', stage)?.remove(); }
  $$('ol.parts button').forEach((b) => b.addEventListener('click', () => {
    const p = parts[+b.dataset.i], num = document.createElement('span'), phone = !matchMedia('(min-width: 900px)').matches;
    turn.show('front');
    $('.hint', stage)?.remove(); num.className = 'num'; num.textContent = b.textContent; num.style.left = `${p.at[0] / 2}%`; num.style.top = `${(p.at[1] - 16) / 2.48}%`; $('.fr', stage).append(num);
    say.innerHTML = `<p><b>${esc(p.name)}.</b> ${esc(p.text)}</p>${phone ? '<button>Back to the list</button>' : ''}`; say.hidden = false;
    if (phone) { $('button', say).addEventListener('click', () => { quiet(); b.scrollIntoView({ block: 'center' }); b.focus({ preventScroll: true }); }); stage.scrollIntoView({ block: 'center' }); }
  }));
  state.quiet = quiet;
}

// ---------- identify ----------
// Questions in the order that helps most: first what everyone can see from a distance and what every example of the watch shares,
// then what narrows the list best. Colour comes last of these, because one watch is sold in many colours. Hands and band need a closer look.
const CLOCK = {
  baton: '<path d="M27 8H33V52H27Z"/>', pencil: '<path d="M27 16L30 7L33 16V52H27Z"/>', sword: '<path d="M28 52L25 18L30 7L35 18L32 52Z"/>', dauphine: '<path d="M30 6L37 45L30 53L23 45Z"/>', leaf: '<path d="M30 6Q40 30 31 53H29Q20 30 30 6Z"/>',
  arrow: '<path d="M28.500 52V24H20L30 7L40 24H31.500V52Z"/>', breguet: '<path fill-rule="evenodd" d="M29 53V27A7 7 0 0 1 28.500 13.200L30 6L31.500 13.200A7 7 0 0 1 31 27V53ZM30 16.500A3.700 3.700 0 1 0 30 23.900A3.700 3.700 0 1 0 30 16.500Z"/>',
  mercedes: '<path fill-rule="evenodd" d="M28 53V30A9 9 0 0 1 27.500 12.500L30 5L32.500 12.500A9 9 0 0 1 32 30V53ZM29 14.800A6.200 6.200 0 0 0 24 23.500L29 20.600ZM31 14.800V20.600L36 23.500A6.200 6.200 0 0 0 31 14.800ZM30 22.300L25 25.200A6.200 6.200 0 0 0 35 25.200Z"/>',
  syringe: '<path d="M26.500 53V20H29V6H31V20H33.500V53Z"/>', alpha: '<path d="M30 6L36 40L31.500 47V53H28.500V47L24 40Z"/>', tapered: '<path d="M28.700 7H31.300L34 52H26Z"/>', snowflake: '<path d="M27.500 53V30L20 21L30 11L40 21L32.500 30V53Z"/><path d="M28.500 6H31.500V14H28.500Z"/>',
  cathedral: '<path fill-rule="evenodd" d="M28 53L22 27L30 6L38 27L32 53ZM29 14L25.500 24H29ZM31 14V24H34.500ZM25.300 27L26.800 34H29V27ZM31 27V34H33.200L34.700 27Z"/>', other: '<path d="M22 24Q22 14 30 14Q38 14 38 21Q38 27 30 31V38H26V29Q34 25 34 21.500Q34 18 30 18Q26 18 26 24Z"/><path d="M26 43H31V48H26Z"/>' };
const ASK = [
  { k: 'case_shape', n: 'What shape is the case?', look: 'shapes' },
  { k: 'dials', n: 'What is on the dial?', opts: { 0: 'No small dials', 1: 'One small dial', 2: 'Two small dials', 3: 'Three small dials', 4: 'Four or more', screen: 'A digital screen' }, of: (t) => (t.display === 'digital' ? 'screen' : String(t.small_dials)) },
  { k: 'markers', n: 'What marks the hours?', opts: { arabic: 'Numbers', roman: 'Roman numerals', bars: 'Bars', dots: 'Dots', mixed: 'A mix', none: 'Nothing' } },
  { k: 'date', n: 'Does it show the date?', opts: { none: 'No date', date: 'Date', day: 'Day and date', more: 'Month or moon too' }, of: (t) => { const f = t.features || [], has = (...x) => x.some((y) => f.includes(y)); return has('calendar', 'perpetual-calendar', 'moon-phase') ? 'more' : has('day') ? 'day' : has('date', 'big-date', 'pointer-date') ? 'date' : 'none'; } },
  { k: 'ring', n: 'What is the ring around the glass like?', opts: { plain: 'Plain, or no ring', 'dive-scale': 'Minutes, for diving', screws: 'Visible screws', 'speed-scale': 'Speed scale', '24-hour-scale': '24 hours', 'other-scale': 'Another scale', fluted: 'Fine ridges', notched: 'Notches or grooves', stones: 'Set with stones' }, of: (t) => (t.ring === 'none' ? 'plain' : t.ring) },
  { k: 'dial_colour', n: 'What colour is the dial?', look: 'swatches', note: 'Most watches come in several colours. The atlas knows the colour that is drawn.' },
  { k: 'case_colour', n: 'What colour is the case?', look: 'swatches', more: 1 },
  { k: 'hands', n: 'What does the hour hand look like?', look: 'shapes', more: 1, opts: { baton: 'Straight bar', dauphine: 'Long triangle', pencil: 'Pencil', sword: 'Sword', leaf: 'Leaf', arrow: 'Arrow tip', breguet: 'Ring near the tip', mercedes: 'Three-part circle', syringe: 'Needle tip', alpha: 'Slim base, wide middle', tapered: 'Narrower at the tip', snowflake: 'Square near the tip', cathedral: 'Window panes', other: 'Another shape' } },
  { k: 'crown', n: 'Anything on the side?', more: 1, feats: ['pushers', 'crown-guards', 'crown-at-4', 'crown-left', 'crown-at-12'], note: 'Pick all that you see.' },
  { k: 'extra', n: 'Anything unusual?', more: 1, feats: ['see-through-back', 'power-gauge', 'open-dial', 'second-time-zone', 'alarm', 'date-magnifier', 'moon-phase', 'tourbillon', 'pointer-date', 'big-date', 'world-time', 'inner-ring', 'hinged-cover', 'reversible', 'wandering-hours', 'calculator'], note: 'Pick all that you see.' },
  { k: 'band', n: 'What is the band made of?', more: 1, note: 'Bands are easy to swap, so be careful with this one.' },
];
function identify() {
  const value = (w, q) => (q.of ? q.of(w.traits || {}) : String(w.traits?.[q.k])), asks = ASK.filter((q) => !q.feats), QK = Object.fromEntries(ASK.map((q) => [q.k, q]));
  // answers that do not fit: a question can have several answers, one of them is enough; every picked feature has to be there
  const off = (w, picks, feats) => [...asks.filter((q) => picks[q.k]?.length && !picks[q.k].includes(value(w, q))).map((q) => q.k), ...[...feats].filter((f) => !(w.traits?.features || []).includes(f))];
  const fits = (picks, feats) => W.filter((w) => !off(w, picks, feats).length);
  const text = (q, v) => q.opts?.[v] || label(q.k, v), OFF = { case_shape: 'shape', dials: 'small dials', markers: 'hour markers', date: 'date', ring: 'ring', dial_colour: 'dial colour', case_colour: 'case colour', hands: 'hour hand', band: 'band' };
  app.innerHTML = `<div class="stack"><div><h1>What do you see?</h1><p class="lead">Answer what you can and skip the rest. In doubt between two answers? Pick both.</p></div>
  <div class="idbar bleed"><p class="status" role="status" id="st"></p><a class="btn" href="#browse" id="jump">Show them</a><button class="btn ghost" id="reset">Start again</button></div><div class="idgrid"><div class="traits" id="tr"></div><div id="res" tabindex="-1"></div></div></div>`;
  $('#jump').addEventListener('click', (e) => { e.preventDefault(); $('#res').scrollIntoView({ block: 'start' }); $('#res').focus({ preventScroll: true }); });
  const draw = () => {
    const { picks, feats } = state, list = fits(picks, feats).sort(sorters.rank);
    const chip = (attr, on, c, body) => `<button class="chip" ${attr} aria-pressed="${on}" ${!on && !c ? 'disabled' : ''}>${body} <small>${c}</small>`;
    const ask = (q) => {
      let body;
      if (q.feats) body = q.feats.filter((f) => W.some((w) => (w.traits?.features || []).includes(f))).map((f) => chip(`data-f="${f}"`, feats.has(f), fits(picks, new Set([...feats, f])).length, esc(label('features', f))) + '</button>');
      else {
        const all = Object.keys(q.opts || V[q.k]).filter((v) => W.some((w) => value(w, q) === v)), order = q.k === 'dials' ? ['0', '1', '2', '3', '4', 'screen'] : all;
        body = order.map((v) => { const c = fits({ ...picks, [q.k]: [v] }, feats).length, on = !!picks[q.k]?.includes(v), art = q.k === 'case_shape' ? OUTLINE[v] : CLOCK[v];
          return q.look === 'shapes' ? chip(`data-k="${q.k}" data-v="${v}"`, on, c, `<svg viewBox="0 0 60 60" ${q.k === 'case_shape' ? 'fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"' : 'fill="currentColor"'} aria-hidden="true">${art || ''}</svg><span>${esc(text(q, v))}`) + '</span></button>'
            : q.look === 'swatches' ? chip(`data-k="${q.k}" data-v="${v}"`, on, c, `<i style="background:${SWATCH[v] || '#8b9196'}"></i><span>${esc(text(q, v))}`) + '</span></button>'
            : chip(`data-k="${q.k}" data-v="${v}"`, on, c, esc(text(q, v))) + '</button>'; });
      }
      return `<fieldset><legend>${q.n}</legend>${q.note ? `<p class="qnote">${q.note}</p>` : ''}<div class="chips ${q.look || ''}">${body.join('')}</div></fieldset>`;
    };
    const answered = Object.values(picks).filter((p) => p.length).length + feats.size, extra = Object.entries(picks).filter(([k, p]) => p.length && QK[k].more).length + feats.size;
    $('#tr').innerHTML = ASK.filter((q) => !q.more).map(ask).join('') + `<details class="more" ${state.more ? 'open' : ''}><summary>Look closer${extra ? ` (${extra} answered)` : ''}</summary><div class="traits">${ASK.filter((q) => q.more).map(ask).join('')}</div></details>`;
    $('#tr details').addEventListener('toggle', (e) => { state.more = e.target.open; });
    $('#st').textContent = `${list.length} ${list.length === 1 ? 'fits' : 'fit'}`;
    // one wrong guess or another colour must not hide the right watch
    const near = answered >= 2 && list.length <= 12 ? W.map((w) => [w, off(w, picks, feats)]).filter(([, o]) => o.length === 1).sort((a, b) => sorters.rank(a[0], b[0])).slice(0, 12) : [];
    $('#res').innerHTML = `<h2>${list.length === 1 ? 'One watch fits' : 'These fit'}</h2>` + grid(list) + (near.length ? `<h2 class="nearh">One answer off</h2><p class="qnote">The black label says which answer does not fit.</p><div class="grid">${near.map(([w, [o]]) => tile(w, 0, OFF[o] || label('features', o))).join('')}</div>` : '');
    $$('#tr .chip').forEach((b) => b.addEventListener('click', () => {
      const { k, v, f } = b.dataset;
      if (f) { feats.has(f) ? feats.delete(f) : feats.add(f); } else { const p = picks[k] || []; picks[k] = p.includes(v) ? p.filter((x) => x !== v) : [...p, v]; if (!picks[k].length) delete picks[k]; }
      const key = f ? `[data-f="${f}"]` : `[data-k="${k}"][data-v="${v}"]`; draw(); $(`#tr .chip${key}`)?.focus({ preventScroll: true });
    }));
  };
  $('#reset').addEventListener('click', () => { state.picks = {}; state.feats = new Set(); draw(); });
  draw();
}

// ---------- quiz ----------
function quiz() {
  const lost = missed();
  if (lost.length) gBySlug.missed = { slug: 'missed', name: 'The ones you missed', section: 'Lists', ids: lost }; else { delete gBySlug.missed; if (state.quizScope === 'missed' && !state.quiz) state.quizScope = 'top-100'; }
  const drawnIds = (g) => g.ids.filter((i) => !byId[i].ph);        // a placeholder cannot be recognised, so it is never a question or an answer
  const scopes = G.filter((g) => (['Lists', 'Type', 'Collections', 'Decade'].includes(g.section) || g.slug === state.quizScope) && drawnIds(g).length >= 4);
  if (gBySlug.missed) scopes.unshift(gBySlug.missed);
  if (!gBySlug[state.quizScope]) state.quizScope = scopes[0].slug;
  const start = () => { const ids = drawnIds(gBySlug[state.quizScope]); state.quiz = { deck: shuffle(ids), i: 0, right: 0, done: 0, answered: null }; };
  if (!state.quiz) start();
  const options = (w) => choices(w, state.quizScope === 'missed' ? W.map((x) => x.id) : gBySlug[state.quizScope].ids);
  const draw = () => {
    const z = state.quiz, best = store.get('atlas-best') || {};
    if (z.i >= z.deck.length) {
      const key = state.quizScope + '-' + state.quizMode; if (!best[key] || z.right > best[key]) { best[key] = z.right; store.set('atlas-best', best); }
      $('#qz').innerHTML = `<div class="prose" style="padding:0 var(--gut)"><h2>Round finished</h2><p class="score">${z.right} of ${z.done} ${state.quizMode === 'choice' ? 'right' : 'known'}</p><p>Best so far in this group: ${best[key]}. ${missed().length ? `${missed().length === 1 ? 'One watch is' : `${missed().length} watches are`} kept under "The ones you missed" until you get ${missed().length === 1 ? 'it' : 'them'} right.` : 'Nothing left that you missed.'}</p><p><button class="btn" id="again">Play again</button></p></div>`;
      $('#again').addEventListener('click', () => { start(); draw(); }); return;
    }
    const w = byId[z.deck[z.i]]; z.opts ||= options(w);
    const head = `<p class="status" role="status">Card ${z.i + 1} of ${z.deck.length}. ${z.right} of ${z.done} ${state.quizMode === 'choice' ? 'right' : 'known'} so far.</p>`;
    const after = `<p><b>${esc(name(w))}</b>, since ${esc(w.year)}. ${esc(w.tagline)}. <a href="#w-${w.slug}">Open its page</a></p>`;
    const body = state.quizMode === 'choice'
      ? `<h2>Which watch is this?</h2><div class="opts">${z.opts.map((i) => `<button class="opt${z.answered ? (i === w.id ? ' right' : i === z.answered ? ' wrong' : '') : ''}" data-id="${i}" ${z.answered ? 'disabled' : ''}>${esc(name(byId[i]))}</button>`).join('')}</div>${z.answered ? `<p role="status"><b>${z.answered === w.id ? 'Right.' : 'Not this one.'}</b></p>${after}<p><button class="btn" id="next">Next watch</button></p>` : ''}`
      : `<h2>Name this watch</h2>${z.answered ? `${after}<div class="bar"><button class="btn" id="knew">I knew it</button><button class="btn ghost" id="didnt">I did not</button></div>` : '<p><button class="btn" id="flip">Show the answer</button></p>'}`;
    $('#qz').innerHTML = `<span class="prog" aria-hidden="true"><i style="width:${(100 * z.i) / z.deck.length}%"></i></span><div class="quiz"><div class="card" style="${z.answered ? colours(w) : ''}"><img src="${front(w)}" alt="Drawing of the watch to name"></div><div class="prose">${head}${body}</div></div>`;
    const next = (ok) => { mark(w.id, ok); z.done++; if (ok) z.right++; z.i++; z.answered = null; z.opts = null; draw(); $('#qz .opt, #qz #flip, #qz #again')?.focus(); };
    $$('#qz .opt').forEach((b) => b.addEventListener('click', () => { z.answered = +b.dataset.id; z.ok = z.answered === w.id; draw(); $('#next')?.focus(); }));
    $('#next')?.addEventListener('click', () => next(z.ok));
    $('#flip')?.addEventListener('click', () => { z.answered = -1; draw(); $('#knew')?.focus(); });
    $('#knew')?.addEventListener('click', () => next(true)); $('#didnt')?.addEventListener('click', () => next(false));
  };
  app.innerHTML = `<div class="stack quizpage"><div><h1>Test yourself</h1><p class="lead">Every card is a drawing without a name. Wrong answers are often its lookalikes.</p></div>
  <div class="bar"><label class="field">Watches from<select id="scope">${scopes.map((g) => `<option value="${g.slug}">${esc(g.name)} (${drawnIds(g).length})</option>`).join('')}</select></label>
  <div class="chips" role="group" aria-label="Kind of quiz"><button class="chip" data-mode="choice">Four choices</button><button class="chip" data-mode="cards">Flashcards</button></div></div><div class="qz" id="qz"></div></div>`;
  $('#scope').value = state.quizScope;
  const modes = () => $$('[data-mode]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.mode === state.quizMode)));
  $('#scope').addEventListener('change', (e) => { state.quizScope = e.target.value; start(); draw(); });
  $$('[data-mode]').forEach((b) => b.addEventListener('click', () => { state.quizMode = b.dataset.mode; modes(); start(); draw(); }));
  modes(); draw();
}

// ---------- groups, parts, about ----------
function groups() {
  const secs = [...new Set(G.map((g) => g.section))].filter((s) => s !== 'Brands'), big = ['Lists', 'Collections'], open = ['Type', 'Families'];
  const card = (g) => `<a class="gcard" href="#g-${g.slug}"><span class="gpics">${g.ids.slice(0, 3).map((i) => `<span style="${colours(byId[i])}"><img loading="lazy" src="${front(byId[i])}" alt=""></span>`).join('')}</span><b>${esc(g.name)}</b><small>${g.ids.length} ${g.ids.length === 1 ? 'watch' : 'watches'}</small></a>`;
  const chips = (s) => `<div class="glist">${G.filter((g) => g.section === s).map((g) => `<a class="chip gl" href="#g-${g.slug}">${esc(g.name)} <small>${g.ids.length}</small></a>`).join('')}</div>`;
  app.innerHTML = `<div class="stack"><div><h1>Groups</h1><p class="lead">Watches that belong together: by story, by family or by one thing you can see.</p></div>${secs.map((s) => big.includes(s) ? `<section class="gsec"><h2>${esc(s)}</h2><div class="gcards">${G.filter((g) => g.section === s).map(card).join('')}</div></section>` : open.includes(s) ? `<section class="gsec"><h2>${esc(s)}</h2>${chips(s)}</section>` : `<details class="more gsec"><summary>${esc(s)} <small>${G.filter((g) => g.section === s).length} groups</small></summary>${chips(s)}</details>`).join('')}</div>`;
}
// every brand from A to Z
function brands() {
  const L = G.filter((g) => g.kind === 'brand'), letters = [...new Set(L.map((g) => g.letter))];
  const row = (g) => `<a class="brow" href="#g-${g.slug}"><span class="bn"><b style="font-stretch:${wide(g.name, innerWidth < 720 ? 6.4 : 11)}%">${esc(g.name)}</b><small>${[g.country, g.founded && `since ${g.founded}`, `${g.ids.length} ${g.ids.length === 1 ? 'watch' : 'watches'}`].filter(Boolean).map(esc).join(', ')}</small></span><span class="bp">${g.ids.slice(0, 3).map((i) => `<span style="${colours(byId[i])}"><img loading="lazy" src="${front(byId[i])}" alt=""></span>`).join('')}</span></a>`;
  app.innerHTML = `<div class="stack"><div><h1>Brands</h1><p class="lead">${L.length} brands from A to Z, with their watches in this atlas.</p></div>
  <div><div class="letters bleed" role="group" aria-label="Jump to a letter">${letters.map((l) => `<button data-l="${l}">${l}</button>`).join('')}</div>
  ${letters.map((l) => `<section class="bsec bleed" id="b-${l}" tabindex="-1"><h2>${l}</h2><div>${L.filter((g) => g.letter === l).map(row).join('')}</div></section>`).join('')}</div></div>`;
  $$('.letters button').forEach((b) => b.addEventListener('click', () => { const s = $(`#b-${b.dataset.l}`); s.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); s.focus({ preventScroll: true }); }));
}
function group(slug) {
  const g = gBySlug[slug];
  if (!g) return missing();
  const list = g.ids.map((i) => byId[i]), ordered = g.kind === 'list';
  app.innerHTML = `<div class="stack"><div><p class="crumb">${g.kind === 'brand' ? '<a href="#brands">Brands</a>' : `<a href="#groups">Groups</a> / ${esc(g.section)}`}</p><h1>${esc(g.name)}</h1>${g.kind === 'brand' ? `<p class="lead">${g.country ? `${esc(g.country)}. ` : ''}${list.length === 1 ? `One watch here, a model that began in ${g.years[0]}.` : g.years[0] === g.years[1] ? `Both models began in ${g.years[0]}.` : `Models that began between ${g.years[0]} and ${g.years[1]}.`}</p>` : g.text ? `<p class="lead">${esc(g.text)}</p>` : ''}</div>
  ${g.info ? '<div class="cols" id="brand" style="min-height:300px"></div>' : ''}<div class="bar"><p class="status">${list.length} ${list.length === 1 ? 'watch' : 'watches'}${ordered ? ', in order' : ''}.</p>${list.length >= 4 ? '<button class="btn ghost" id="gq">Quiz me on these</button>' : ''}</div>${grid(ordered ? list : [...list].sort(sorters.rank), ordered ? list.map((_, i) => i + 1) : null)}${g.info ? '<div class="cols" id="bsrc"></div>' : ''}</div>`;
  $('#gq')?.addEventListener('click', () => { state.quizScope = slug; state.quiz = null; gBySlug[slug].quizzable = true; location.hash = 'quiz'; });
  document.title = `${g.name} · Watch Atlas`;
  if (g.info) fetch(`data/b/${slug.replace('maker-', '')}.json`).then((x) => x.json()).then((b) => {
    const el = $('#brand');
    if (!el) return;
    el.innerHTML = `<section class="prose"><h2>How to recognise one</h2><ul>${b.known.map((t) => `<li>${esc(t)}</li>`).join('')}</ul></section>
    <section class="prose"><h2>The story</h2><p>${esc(b.story)}</p><dl class="kv">${[['Founded', [b.founded, b.founded_note].filter(Boolean).join('. ').replace('..', '.')], ['Founder', b.founder], ['Began in', b.place], ['Today', b.now]].filter((x) => x[1]).map(([k, v]) => `<dt>${k}</dt><dd>${esc(v)}</dd>`).join('')}</dl></section>`;
    $('#bsrc').innerHTML = `${b.uncertain?.length ? `<section class="prose"><h2>Still uncertain</h2><ul>${b.uncertain.map((t) => `<li>${esc(t)}</li>`).join('')}</ul></section>` : ''}<section class="prose"><h2>Sources</h2><ol class="src">${b.sources.map((s) => `<li><a href="${esc(s.url)}">${esc(s.title)}</a></li>`).join('')}</ol></section>`;
  }).catch(() => {});
}
// ---------- anatomy ----------
function anatomy() {
  const T = ANAT.terms;
  const examples = (slug) => { const g = gBySlug[slug]; if (!g) return ''; return `<p class="ex">${g.ids.slice(0, 4).map((i) => `<a href="#w-${byId[i].slug}"><img loading="lazy" src="${front(byId[i])}" alt="${esc(name(byId[i]))}"></a>`).join('')}<a href="#g-${slug}">${g.ids.length === 1 ? 'The one watch' : `All ${g.ids.length} watches`} with this</a></p>`; };
  const term = (t, n) => `<li data-t="${t.id}">${n ? `<button aria-label="Show ${esc(t.name)} on the drawing">${n}</button>` : '<span class="n" aria-hidden="true"></span>'}<div><p><b>${esc(t.name)}</b>${t.also ? ` <small>also called ${esc(t.also)}</small>` : ''}</p><p>${esc(t.text)}</p>${examples(t.group)}</div></li>`;
  const figure = (f, k) => `<div class="anat" data-fig="${k}"><div class="figcol"><div class="fig" style="--ar:${(f.w / f.h).toFixed(4)}"><img src="${f.file}" alt="${esc(f.alt)}">${f.dots.map((d, i) => `<button class="dot" data-t="${d[0]}" style="left:${d[1]}%;top:${d[2]}%" aria-label="${esc(T[d[0]].name)}">${i + 1}</button>`).join('')}</div>${f.cap ? `<p class="note">${esc(f.cap)}</p>` : ''}<p><button class="btn ghost" data-quiz>Quiz me on these parts</button></p></div><div class="tcol"><ol class="parts tl">${f.dots.map((d, i) => term(T[d[0]], i + 1)).join('')}</ol><div class="qz" hidden aria-live="polite"></div></div></div>`;
  let k = 0; const figs = [];
  app.innerHTML = `<div class="stack"><div><h1>Anatomy of a watch</h1><p class="lead">Everything you can see on a watch, from the front, the side and the back. Press a dot or a name. No single watch has all of these parts.</p></div>
  <div class="chips" role="group" aria-label="Chapters">${ANAT.chapters.map((c) => `<button class="chip" data-go="${c.id}">${esc(c.title)}</button>`).join('')}</div>
  ${ANAT.chapters.map((c) => `<section class="chap" id="an-${c.id}" tabindex="-1"><h2>${esc(c.title)}</h2><p class="lead">${esc(c.text)}</p>${(c.figs || []).map((f) => { figs.push(f); return figure(f, k++); }).join('')}${c.rings ? `<div class="rings">${c.rings.map((x) => `<div class="term"><img src="${x.file}" alt="" loading="lazy"><h3>${esc(x.name)}</h3>${x.also ? `<small>Also called ${esc(x.also)}</small>` : ''}<p>${esc(x.text)}</p>${examples(x.group)}</div>`).join('')}</div>` : ''}${c.extra ? `<ol class="parts tl">${c.extra.map((id) => term(T[id], 0)).join('')}</ol>` : ''}</section>`).join('')}</div>`;
  $$('[data-go]').forEach((b) => b.addEventListener('click', () => { const el = $(`#an-${b.dataset.go}`); el.scrollIntoView({ block: 'start' }); el.focus({ preventScroll: true }); }));
  $$('.anat').forEach((box) => {
    const f = figs[+box.dataset.fig], list = $('.tl', box), qz = $('.qz', box), qb = $('[data-quiz]', box); let quiz = null;
    const select = (id) => { $$('.dot', box).forEach((d) => d.setAttribute('aria-pressed', String(d.dataset.t === id))); $$('li', list).forEach((li) => li.classList.toggle('sel', li.dataset.t === id)); };
    const ask = () => {
      if (quiz.i >= quiz.order.length) { qz.innerHTML = `<div class="callout"><h3>Done</h3><p class="score">${quiz.right} of ${quiz.order.length} at the first try</p><div class="bar"><button class="btn" data-again>Again</button><button class="btn ghost" data-stop>Back to the names</button></div></div>`; return; }
      qz.innerHTML = `<div class="callout"><p class="status">Part ${quiz.i + 1} of ${quiz.order.length}</p><h3>Press the dot for: ${esc(T[quiz.order[quiz.i]].name)}</h3><p>${quiz.msg || 'Look at the drawing and press the matching dot.'}</p><div class="bar"><button class="btn ghost" data-stop>Stop the quiz</button></div></div>`;
    };
    const start = () => { quiz = { order: shuffle([...new Set(f.dots.map((d) => d[0]))]), i: 0, right: 0, missed: false, msg: '' }; box.classList.add('quiz'); list.hidden = true; qz.hidden = false; qb.hidden = true; select(''); ask(); };
    const stop = () => { quiz = null; box.classList.remove('quiz'); list.hidden = false; qz.hidden = true; qb.hidden = false; $$('.dot', box).forEach((d) => d.classList.remove('ok')); };
    qb.addEventListener('click', start);
    qz.addEventListener('click', (e) => { if (e.target.closest('[data-stop]')) stop(); else if (e.target.closest('[data-again]')) { $$('.dot', box).forEach((d) => d.classList.remove('ok')); start(); } });
    $$('.dot', box).forEach((d) => d.addEventListener('click', () => {
      if (!quiz) { select(d.dataset.t); $(`li[data-t="${d.dataset.t}"]`, list)?.scrollIntoView({ block: 'nearest' }); return; }
      if (quiz.i >= quiz.order.length) return;
      if (d.dataset.t === quiz.order[quiz.i]) { if (!quiz.missed) quiz.right++; d.classList.add('ok'); quiz.i++; quiz.missed = false; quiz.msg = 'Right. Next one.'; } else { quiz.missed = true; quiz.msg = `That is the ${esc(T[d.dataset.t].name.toLowerCase())}. Try again.`; }
      ask();
    }));
    $$('li button', list).forEach((b) => b.addEventListener('click', () => { select(b.closest('li').dataset.t); $('.fig', box).scrollIntoView({ block: 'nearest' }); }));
  });
  document.title = 'Anatomy of a watch · Watch Atlas';
}
function about() {
  const cr = W.filter((w) => w.credit);
  app.innerHTML = `<div class="stack"><div><h1>About this atlas</h1><p class="lead">A reference for learning to recognise watches by their shape, not by the name on the dial.</p></div><div class="cols">
  <section class="prose"><h2>What you can do here</h2><p>Look a watch up, turn it and see its back. Pick the shapes and colours you see on a wrist and find out which watch it is. Then test yourself in the quiz.</p></section>
  <section class="prose"><h2>The drawings</h2><p>They are simplified, but shapes, sizes and colours follow the real watch. Brand names and logos are left off, so you learn to see the watch itself. A plain bar shows where a name stands on the real dial.</p><p>Depth is hard to read from photos, so take the side views as close, not exact. A watch in large square blocks is still waiting for its drawing.</p></section>
  <section class="prose"><h2>The facts</h2><p>Sizes carry the number of their source, listed on each page under Sources and doubts. Prices are rough guides with a date. The Top 100 is a personal ranking, not an official one.</p><p>The texts and drawings were made with the help of AI and checked against the listed sources. Mistakes are still possible.</p></section>
  <section class="prose"><h2>Names and rights</h2><p>Watch Atlas is independent and not connected to any watch maker. Maker and model names are used only to say which watch is meant and belong to their owners.</p></section></div>
  <section class="prose"><h2>Photo credits</h2><div class="credits">${cr.map((w) => `<p>${esc(name(w))}: <a href="${esc(w.credit[2])}">${esc(w.credit[0])}</a>, ${esc(w.credit[1])}</p>`).join('')}</div></section></div>`;
}
function missing() { app.innerHTML = '<div class="stack"><h1>Not found</h1><p class="lead">That page does not exist. <a href="#browse">See all watches</a>.</p></div>'; }

// ---------- moving between watches: swipe sideways (not on the drawing, which turns), or the arrow keys ----------
const step = (rel) => { const a = $(`.pager a[rel="${rel}"]`); if (a) location.hash = a.getAttribute('href').slice(1); };
let sw = null;
app.addEventListener('touchstart', (e) => { sw = null; if (e.touches.length !== 1 || !$('.pager', app) || e.target.closest('.stage, input, select, .scroll, .dot')) return; sw = { x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() }; }, { passive: true });
app.addEventListener('touchend', (e) => { if (!sw) return; const t = e.changedTouches[0], dx = t.clientX - sw.x, dy = t.clientY - sw.y; if (Math.abs(dx) > 70 && Math.abs(dx) > 2.2 * Math.abs(dy) && Date.now() - sw.t < 700) step(dx < 0 ? 'next' : 'prev'); sw = null; }, { passive: true });
addEventListener('keydown', (e) => { if (e.key === 'Escape') state.quiet?.(); if (e.altKey || e.ctrlKey || e.metaKey || !$('.pager', app) || e.target.closest('input, select, textarea, button, a')) return; if (e.key === 'ArrowRight') step('next'); if (e.key === 'ArrowLeft') step('prev'); });
// a watch opened from a grid remembers that grid, so next and previous follow what you were looking at
app.addEventListener('click', (e) => { const t = e.target.closest('.grid a.tile'); if (t) state.seq = $$('a.tile', t.parentElement).map((a) => bySlug[a.getAttribute('href').slice(3)]?.id).filter(Boolean); });

// the first sign that somebody goes to a watch (the pointer rests on its link, a finger or key press) already fetches it
const linked = (e) => { const a = e.target.closest?.('a[href^="#w-"]'); return a && bySlug[a.getAttribute('href').slice(3)]; };
let rest;
app.addEventListener('pointerover', (e) => { clearTimeout(rest); const w = linked(e); if (w) rest = setTimeout(ahead, 80, w); });
app.addEventListener('pointerdown', (e) => ahead(linked(e), true));
app.addEventListener('focusin', (e) => ahead(linked(e)));

// ---------- routing ----------
let first = true;
function route() {
  const r = location.hash.slice(1) || 'browse';
  document.title = 'Watch Atlas'; state.quiet = null;
  const nav = r.startsWith('w-') ? 'browse' : r.startsWith('g-maker-') ? 'brands' : r.startsWith('g-') ? 'groups' : r === 'parts' ? 'anatomy' : r;
  $$('[data-nav]').forEach((a) => (a.dataset.nav === nav ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
  if (r === 'browse') browse(); else if (r === 'identify') identify(); else if (r === 'quiz') quiz(); else if (r === 'groups') groups(); else if (r === 'brands') brands();
  else if (r === 'anatomy' || r === 'parts') anatomy(); else if (r === 'about') about(); else if (r.startsWith('w-')) watch(r.slice(2));
  else if (r.startsWith('g-')) group(r.slice(2)); else missing();
  if (!first) { scrollTo(0, 0); app.focus({ preventScroll: true }); }
  first = false;
}
async function boot() {
  try {
    [W, G, V, ANAT] = await Promise.all(['data/watches.json', 'data/groups.json', 'data/vocab.json', 'anatomy.json'].map((u) => fetch(u).then((r) => r.json())));
  } catch (e) { app.innerHTML = '<p class="load">The watch data could not be loaded. Reload the page to try again.</p>'; return; }
  if (BUNDLE) { const f = await fetch('fronts.json').then((r) => r.json()); Object.entries(f).forEach(([id, svg]) => { fronts[id] = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' })); }); }
  W.forEach((w) => { byId[w.id] = w; bySlug[w.slug] = w; w.hay = plain(w.hay); });
  G.forEach((g) => { gBySlug[g.slug] = g; });
  addEventListener('hashchange', route); route();
  document.fonts?.ready.then(() => fit($('.wh h1')));
  let rs; addEventListener('resize', () => { clearTimeout(rs); rs = setTimeout(() => fit($('.wh h1')), 120); });
}
boot();
