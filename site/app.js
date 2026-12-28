// Watch Atlas. Plain modules, no framework. Routes are plain hash names:
//   #browse  #identify  #quiz  #groups  #anatomy  #about  #w-<slug>  #g-<group>  #compare-<id>-<id>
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
const TRAITS = [['case_shape', 'Case shape'], ['case_colour', 'Case colour'], ['dial_colour', 'Dial colour'], ['display', 'Shows the time with'], ['ring', 'Ring around the glass'], ['markers', 'Hour markers'], ['small_dials', 'Small dials'], ['band', 'Band']];
const DIFF = [...TRAITS, ['hands', 'Hour hand'], ['band_colour', 'Band colour'], ['movement', 'Movement type'], ['material', 'Case material']];

let W = [], G = [], V = {}, ANAT = { chapters: [], terms: {} }, byId = {}, bySlug = {}, gBySlug = {};
// Normal build: every drawing is its own file under img/. Packed build (tools/build.py --pack): one file per watch under b/.
const BUNDLE = !!window.ATLAS_PACKED, fronts = {}, bundles = {};
const bundle = (w) => (bundles[w.id] ||= fetch(`b/${w.id}.json`).then((r) => r.json()));
const front = (w) => (BUNDLE ? fronts[w.id] : `img/${w.slug}/front.svg`);
const detail = (w) => (BUNDLE ? bundle(w).then((b) => b.w) : fetch(`data/w/${w.slug}.json`).then((r) => r.json()));
const photo = (w) => (BUNDLE ? bundles[w.id].then((b) => b.photo) : Promise.resolve(`img/${w.slug}/photo.jpg`));
const state = { seq: null, more: matchMedia('(min-width: 1000px)').matches, q: '', type: '', sort: 'rank', picks: {}, feats: new Set(), quiz: null, quizScope: 'top-100', quizMode: 'choice' };
const store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage may be off */ } } };

const label = (key, v) => (v === undefined || v === null || v === '' ? '' : (V[key]?.[String(v)] || String(v)).split(' (')[0]);
const colours = (w) => `--bg:${TYPE[w.type]}`;
// Names: the width of the letters follows the length of the name. Short names are set wide, long ones narrow.
const wide = (t, room = 6.1) => { const words = t.split(/[\s-]+/), len = Math.max(...words.map((x) => x.length), t.length > 15 ? Math.ceil(t.length / 2) : t.length); return Math.round(Math.max(62, Math.min(125, 62 + ((room / len - 0.43) / 0.36) * 63))); };
// the poster is often taller than the window: then it sticks by its lower edge, so the slider stays in view
const stick = () => { const p = $('.poster'); if (p) p.style.setProperty('--stick', `${Math.min(63, innerHeight - p.offsetHeight)}px`); };
function fit(el) {
  if (!el) return;
  const max = parseFloat(getComputedStyle(el).getPropertyValue('--maxpx')) || (el.style.fontSize = '', parseFloat(getComputedStyle(el).fontSize)), room = el.clientWidth;
  const set = (s, st, nw) => { el.style.fontSize = `${s}px`; el.style.fontStretch = `${st}%`; el.style.whiteSpace = nw ? 'nowrap' : ''; };
  const need = (st) => { set(max, st, true); const g = document.createRange(); g.selectNodeContents(el); return g.getBoundingClientRect().width; };
  const w = need(125), n = need(62);
  if (w <= room) set(max, 125, true);
  else if (n <= room) set(max, Math.floor(62 + 63 * (room - n) / (w - n)) - 3, true);
  else if (n * 0.74 <= room) set(Math.floor((max * room) / n), 62, true);
  else for (let s = max; s > 30; s -= 4) { set(s, 66, false); if (el.scrollWidth <= room && el.offsetHeight <= s * 0.84 * 2 + 6) break; if (s < max * 0.6 && el.scrollWidth <= room && el.offsetHeight <= s * 0.84 * 3 + 6) break; }
}
const SWATCH = { black: '#1b1d20', white: '#ffffff', silver: '#d9dddf', cream: '#efe3c2', grey: '#8b9196', blue: '#24497a', green: '#2f5a41', brown: '#6a4329', red: '#b3322a', orange: '#e57f2a', yellow: '#efc92f', gold: '#d8b05c', salmon: '#e7a68a', multicolour: 'linear-gradient(90deg,#b3322a 25%,#efc92f 25% 50%,#2f5a41 50% 75%,#24497a 75%)', open: 'repeating-linear-gradient(45deg,#8b9196 0 7px,#d8b05c 7px 14px)', screen: '#aab69a', steel: '#c3c8cb', 'yellow-gold': '#dcb155', 'rose-gold': '#dda084', 'two-tone': 'linear-gradient(90deg,#c3c8cb 34%,#dcb155 34% 66%,#c3c8cb 66%)', bronze: '#a5763a', coloured: 'linear-gradient(90deg,#4a92ff 50%,#ff5b3d 50%)' };
const OUTLINE = { round: '<circle cx="30" cy="30" r="21"/>', cushion: '<path d="M14 15Q30 8 46 15Q53 30 46 45Q30 52 14 45Q7 30 14 15Z"/>', tonneau: '<path d="M18 8H42Q52 30 42 52H18Q8 30 18 8Z"/>', square: '<path d="M11 11H49V49H11Z"/>', rectangle: '<path d="M16 7H44V53H16Z"/>', octagon: '<path d="M21 9H39L51 21V39L39 51H21L9 39V21Z"/>', oval: '<ellipse cx="30" cy="30" rx="25" ry="17"/>', asymmetric: '<path d="M10 14L44 8L52 34L30 52L8 42Z"/>', other: '<path d="M8 22Q8 10 20 10Q28 10 30 18Q32 10 42 10Q52 10 52 24Q52 50 30 50Q8 50 8 22Z"/>' };
const name = (w) => `${w.brand} ${w.model}`;
const drawn = (w) => (w.drawn ? w.drawn.what + (w.drawn.when ? `, ${w.drawn.when}` : '') : '');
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
const svgCache = {};
const turnSvg = (w) => (w.ph ? Promise.resolve('') : BUNDLE ? bundle(w).then((b) => b.turn) : (svgCache[w.slug] ||= fetch(`img/${w.slug}/turn.svg`).then((r) => (r.ok ? r.text() : '')).catch(() => '')));
function mountStage(stage, svgText, w) {
  stage.innerHTML = `<div class="fr">${svgText || `<img src="${front(w)}" alt="">`}</div><span class="tag"></span>` + (svgText ? '<span class="hint" aria-hidden="true">Drag to turn</span>' : '');
  const svg = $('svg', stage);
  if (svg) { svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', `Simplified drawing of the ${name(w)}`); }
  return { show(k) { if (svg) $$('.v', svg).forEach((g) => g.classList.toggle('on', g.dataset.v === k)); $('.tag', stage).textContent = w.ph ? 'Placeholder' : viewName(k); }, can: !!svg };
}
// one control set can drive several stages (used by Compare)
function controls(box, stages, onView) {
  box.innerHTML = `<input type="range" min="0" max="12" step="1" value="6" aria-label="Turn the watch from its left side to its right side"><div class="scale" aria-hidden="true"><span>Left side</span><span>Front</span><span>Right side</span></div>
  <div class="chips" role="group" aria-label="View">${['front', 'back', 'top', 'bottom'].map((k) => `<button class="chip" data-view="${k}" aria-pressed="false">${k[0].toUpperCase() + k.slice(1)}</button>`).join('')}</div>`;
  const range = $('input', box); let cur = 'front';
  const show = (k, user) => { if (user) stages.forEach((s) => $('.hint', s.el)?.remove()); cur = k; stages.forEach((s) => s.api.show(k)); const i = ORDER.indexOf(k); if (i >= 0) range.value = i; range.setAttribute('aria-valuetext', viewName(k)); $$('[data-view]', box).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.view === k))); onView?.(k); };
  range.addEventListener('input', () => show(ORDER[+range.value], true));
  $$('[data-view]', box).forEach((b) => b.addEventListener('click', () => show(b.dataset.view, true)));
  stages.forEach(({ el }) => {
    let x0 = null, i0 = 6;
    el.addEventListener('pointerdown', (e) => { if (e.target.closest('.dot')) return; x0 = e.clientX; i0 = ORDER.includes(cur) ? ORDER.indexOf(cur) : 6; el.setPointerCapture(e.pointerId); el.classList.add('drag'); });
    el.addEventListener('pointermove', (e) => { if (x0 === null) return; const i = Math.max(0, Math.min(12, i0 - Math.round((e.clientX - x0) / 22))); if (ORDER[i] !== cur) show(ORDER[i], true); });
    const end = () => { x0 = null; el.classList.remove('drag'); };
    el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end);
  });
  show('front');
  return { show, get cur() { return cur; } };
}

// ---------- watch page ----------
const BASIS = { photo: 'drawn from photos', research: 'drawn from a related watch or a description', estimate: 'an estimate' };
const SPEC = { width_mm: ['Width', ' mm'], thickness_mm: ['Thickness', ' mm'], lug_to_lug_mm: ['Lug to lug', ' mm'], water_resistance_m: ['Water resistance', ' m'], movement: ['Movement', ''], reference: ['Reference', ''], made: ['Made', ''], glass: ['Glass', ''], weight_g: ['Weight', ' g'] };
async function watch(slug) {
  const idx = bySlug[slug];
  if (!idx) return missing();
  app.innerHTML = '<p class="load">Loading…</p>';
  const [w, svg] = await Promise.all([detail(idx), turnSvg(idx)]);
  if (location.hash.slice(1) !== `w-${slug}`) return;
  const t = w.traits || {}, parts = w.parts.map((p, i) => ({ ...p, n: i + 1 }));
  const gloss = (p) => { const n = p.name.toLowerCase(); let best = null, len = 0; Object.values(ANAT.terms).forEach((g) => g.match.forEach((m) => { if (n.includes(m) && m.length > len) { best = g; len = m.length; } })); return best; };
  const looks = (w.lookalikes || []).filter((l) => byId[l.id]);
  const specs = Object.entries(w.specs || {}).filter(([k, v]) => SPEC[k] && v && v.v !== undefined && v.v !== null);
  const src = (n) => (typeof n === 'number' && w.sources[n - 1] ? ` <a href="${esc(w.sources[n - 1].url)}" aria-label="Source ${n}">[${n}]</a>` : n === 'est' ? ' (estimate)' : '');
  const groups = G.filter((g) => g.ids.includes(w.id) && ['Lists', 'Collections', 'Brands', 'Type', 'Families'].includes(g.section));
  const traitRows = DIFF.map(([k, n]) => [n, label(k, t[k])]).filter((r) => r[1]);
  const feats = (t.features || []).map((f) => label('features', f)).join(', ');
  // the row of watches you came from (a search, a group, the candidates), else the Top 100 order
  const seq = state.seq && state.seq.includes(w.id) ? state.seq : [...W].sort(sorters.rank).map((x) => x.id);
  const at = seq.indexOf(w.id), prev = byId[seq[at - 1]], next = byId[seq[at + 1]];
  const pager = (cls) => `<nav class="pager ${cls}" aria-label="Previous and next watch">${prev ? `<a rel="prev" href="#w-${prev.slug}"><span aria-hidden="true">←</span> <span class="pn">${esc(prev.model)}</span></a>` : '<span></span>'}<span class="status">${at + 1} of ${seq.length}</span>${next ? `<a rel="next" href="#w-${next.slug}"><span class="pn">${esc(next.model)}</span> <span aria-hidden="true">→</span></a>` : '<span></span>'}</nav>`;
  app.innerHTML = `<article class="wpage" style="${colours(w)}"><div class="wtop"><div class="poster">
  ${pager('first')}
  <header class="wh"><p class="crumb"><a href="#browse">All watches</a> / <a href="#g-type-${w.type}">${esc(V.type[w.type])}</a>${idx.rank ? ` / No. ${idx.rank} in the Top 100` : ''}</p><h1>${esc(w.model)}</h1><p class="sub">${(() => { const g = G.find((x) => x.kind === 'brand' && x.ids.includes(w.id)); return g ? `<a href="#g-${g.slug}">${esc(w.brand)}</a>` : esc(w.brand); })()}. ${esc(w.tagline)}</p><p class="since"><span><b>Model since</b> ${esc(w.year)}</span>${w.drawn ? `<span><b>${idx.ph ? 'Described here' : 'Drawn here'}</b> ${esc(w.drawn.what)}${w.drawn.when ? `, ${esc(w.drawn.when)}` : ''}</span>` : ''}</p></header>
    <section class="viewer${idx.ph ? ' ph' : ''}" aria-label="${idx.ph ? 'Placeholder' : 'Drawing you can turn'}">
      <div class="stage" id="stage"></div>
      ${idx.ph ? '<p class="note"><b>The drawing is still to come.</b> This rough stand-in only shows the shape of the case and the main colours. The text on this page describes the real watch.</p>' : ''}
      <div class="vbar" id="ctl"></div>
      <div class="chips"><button class="chip" id="pt" aria-pressed="false">Show the parts</button></div>
      <div id="call" aria-live="polite"></div>
      <p class="note turnnote">Drag the drawing or use the slider to turn it. Swipe anywhere else for the next watch. The back is ${BASIS[w.views.basis.back] || 'drawn'}; the sides are ${BASIS[w.views.basis.side] || 'drawn'}. Depth is read by eye, so treat it as close, not exact.</p>
    </section></div>
    <div class="info">
      <section class="prose"><h2>How to recognise it</h2><p>${esc(w.summary)}</p><ul>${w.identify.map((x) => `<li>${esc(x)}</li>`).join('')}</ul>${w.version ? `<p class="note">${idx.ph ? 'Described' : 'Drawn'}: ${esc(w.version)}${/[.!?]$/.test(w.version) ? '' : '.'}</p>` : ''}</section>
      ${looks.length ? `<section class="prose"><h2>Easily confused with</h2><div class="looks">${looks.map((l) => { const o = byId[l.id]; return `<div class="look"><a style="${colours(o)}" href="#w-${o.slug}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="${front(o)}" alt=""></a><div><p class="ln"><a href="#w-${o.slug}"><b>${esc(name(o))}</b></a><a href="#compare-${w.id}-${o.id}">Compare side by side</a></p><p>${esc(l.differs)}</p></div></div>`; }).join('')}</div>${w.also_similar?.length ? `<p class="note">Also similar, not in the atlas yet: ${w.also_similar.map(esc).join(', ')}.</p>` : ''}</section>` : ''}
      <section class="prose"><h2>At a glance</h2><dl class="kv">${Object.entries({ Ring: w.facts.ring, Markers: w.facts.markers, Hands: w.facts.hands, 'Small dials': w.facts.small_dials, Date: w.facts.date, 'Crown and buttons': w.facts.crown_buttons }).filter(([, v]) => v && v !== 'None').map(([k, v]) => `<dt>${k}</dt><dd>${esc(v)}</dd>`).join('')}</dl></section>
    </div>
  </div>
  <div class="wrest"><section class="prose"><h2>Every part</h2>${idx.ph ? '' : '<p class="note">Press a number to find that part on the drawing.</p>'}<ol class="parts">${parts.map((p) => `<li data-i="${p.n}">${p.at ? `<button aria-label="Show part ${p.n}, ${esc(p.name)}, on the drawing">${p.n}</button>` : `<span class="n" aria-hidden="true">${p.n}</span>`}<p><b>${esc(p.name)}.</b> ${esc(p.text)}</p></li>`).join('')}</ol></section>
  <div class="cols">
    ${w.story ? `<section class="prose"><h2>Why it matters</h2><p>${esc(w.story)}</p></section>` : ''}
    <section class="prose"><h2>Back and sides</h2><p>${esc(w.views.back)}</p><p>${esc(w.views.side)}</p></section>
    ${specs.length ? `<section class="prose"><h2>Sizes and facts</h2><dl class="kv">${specs.map(([k, v]) => `<dt>${SPEC[k][0]}</dt><dd>${esc(v.v)}${SPEC[k][1]}${src(v.src)}${v.note ? ` <span class="note">${esc(v.note)}</span>` : ''}</dd>`).join('')}</dl></section>` : ''}
    ${traitRows.length ? `<section class="prose"><h2>What you see</h2><dl class="kv">${traitRows.map(([n, v]) => `<dt>${n}</dt><dd>${esc(v)}</dd>`).join('')}${feats ? `<dt>Features</dt><dd>${esc(feats)}</dd>` : ''}${t.country ? `<dt>Country</dt><dd>${esc(t.country)}</dd>` : ''}</dl></section>` : ''}
    <section class="prose"><h2>Price guide</h2><p><b>${esc(w.price.range)}</b> ${esc(w.price.covers)}${w.price.estimate ? ' (estimate)' : ''}. A rough guide from ${esc(w.price.date)}.</p><p><a href="${esc(w.price.link || 'https://www.chrono24.com/search/index.htm?dosearch=true&query=' + encodeURIComponent(name(w)))}">${w.price.link ? 'Read more' : 'See live prices'}</a></p></section>
    ${w.photo ? `<section class="prose"><h2>Photo</h2><figure class="photo"><img loading="lazy" id="ph" alt="Photo of the ${esc(name(w))}"><figcaption>${w.photo.shows ? `Shows: ${esc(w.photo.shows)}. ` : ''}Photo: <a href="${esc(w.photo.url)}">${esc(w.photo.by)}</a>, ${esc(w.photo.licence)}.</figcaption></figure></section>` : ''}
    <section class="prose"><h2>Found in</h2><div class="glist">${groups.map((g) => `<a class="chip gl" href="#g-${g.slug}">${esc(g.name)}</a>`).join('')}</div></section>
    ${w.uncertain?.length ? `<section class="prose"><h2>Still uncertain</h2><ul>${w.uncertain.map((t) => `<li>${esc(t)}</li>`).join('')}</ul></section>` : ''}
    <section class="prose"><h2>Sources</h2><ol class="src">${w.sources.map((s) => `<li><a href="${esc(s.url)}">${esc(s.title)}</a></li>`).join('')}</ol></section>
  </div></div>${pager('end')}</article>`;
  (fit($('.wh h1')), stick());
  if (next) detail(next).catch(() => {});
  if (w.photo) photo(idx).then((u) => { const im = $('#ph'); if (im) im.src = u; const hd = $('.wh'); if (hd) { hd.style.setProperty('--ph', `url("${u}")`); hd.classList.add('hasph'); } });
  const stage = $('#stage'), api = mountStage(stage, svg, idx);
  let partsOn = false, sel = 0;
  const dots = () => { $$('.dot', stage).forEach((d) => d.remove()); if (!partsOn || ctl.cur !== 'front') return; parts.filter((p) => p.at).forEach((p) => { const b = document.createElement('button'); b.className = 'dot'; b.textContent = p.n; b.style.left = `${p.at[0] / 2}%`; b.style.top = `${(p.at[1] - 16) / 2.48}%`; b.setAttribute('aria-label', `Part ${p.n}: ${p.name}`); b.setAttribute('aria-pressed', String(sel === p.n)); b.addEventListener('click', () => pick(p.n)); $('.fr', stage).append(b); }); };
  const ctl = controls($('#ctl'), [{ el: stage, api }], () => dots());
  const pick = (n) => { sel = n; const p = parts[n - 1], g = gloss(p); if (!partsOn) { partsOn = true; $('#pt').setAttribute('aria-pressed', 'true'); $('#pt').textContent = 'Hide the parts'; } if (ctl.cur !== 'front') ctl.show('front'); else dots(); $$('ol.parts li').forEach((li) => li.classList.toggle('sel', +li.dataset.i === n)); $('#call').innerHTML = `<div class="callout"><h3>${p.n}. ${esc(p.name)}</h3><p>${esc(p.text)}</p>${g ? `<p class="g">In general: ${esc(g.text)} <a href="#anatomy">See the anatomy page</a></p>` : ''}</div>`; };
  $('#pt').addEventListener('click', () => { partsOn = !partsOn; $('#pt').setAttribute('aria-pressed', String(partsOn)); $('#pt').textContent = partsOn ? 'Hide the parts' : 'Show the parts'; if (partsOn && ctl.cur !== 'front') ctl.show('front'); else dots(); if (!partsOn) { $('#call').innerHTML = ''; sel = 0; $$('ol.parts li').forEach((li) => li.classList.remove('sel')); } });
  $$('ol.parts button').forEach((b) => b.addEventListener('click', () => { pick(+b.closest('li').dataset.i); stage.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }));
  document.title = `${name(w)} · Watch Atlas`;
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

// ---------- compare ----------
async function compare(a, b) {
  const A = byId[a], B = byId[b];
  if (!A || !B) return missing();
  app.innerHTML = '<p class="load">Loading…</p>';
  const [da, db, sa, sb] = await Promise.all([detail(A), detail(B), turnSvg(A), turnSvg(B)]);
  if (location.hash.slice(1) !== `compare-${a}-${b}`) return;
  const tells = [...(da.lookalikes || []).filter((l) => l.id === b), ...(db.lookalikes || []).filter((l) => l.id === a)].map((l) => l.differs);
  const rows = [['Model since', A.year, B.year], ['Version', drawn(da), drawn(db)], ['Type', V.type[A.type], V.type[B.type]], ...DIFF.map(([k, n]) => [n, label(k, A.traits?.[k]), label(k, B.traits?.[k])]), ['Features', (A.traits?.features || []).map((f) => label('features', f)).join(', '), (B.traits?.features || []).map((f) => label('features', f)).join(', ')], ['Width', da.specs?.width_mm?.v ? da.specs.width_mm.v + ' mm' : '', db.specs?.width_mm?.v ? db.specs.width_mm.v + ' mm' : '']].filter((r) => r[1] || r[2]);
  const pick = (id, side) => `<label class="field">${side} watch<select data-side="${side}">${[...W].sort(sorters.maker).map((w) => `<option value="${w.id}" ${w.id === id ? 'selected' : ''}>${esc(name(w))}</option>`).join('')}</select></label>`;
  app.innerHTML = `<div class="stack"><div><h1>Side by side</h1><p class="lead">${A.ph || B.ph ? 'A placeholder does not turn, its drawing is still to come.' : 'Both drawings turn together.'} Rows marked ≠ differ.</p></div>
  <div class="bar">${pick(a, 'Left')}${pick(b, 'Right')}</div>
  <div class="cmp"><div class="prose" style="${colours(A)}"><h2><a href="#w-${A.slug}">${esc(name(A))}</a></h2><div class="stage" id="sa"></div></div><div class="prose" style="${colours(B)}"><h2><a href="#w-${B.slug}">${esc(name(B))}</a></h2><div class="stage" id="sb"></div></div></div>
  <div class="vbar cmpctl" id="ctl"></div>
  ${tells.length ? `<section class="prose"><h2>How to tell them apart</h2><ul>${tells.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></section>` : ''}
  <section class="prose"><h2>Trait by trait</h2><div class="scroll"><table class="diff"><thead><tr><th scope="col">Trait</th><th scope="col">${esc(A.model)}</th><th scope="col">${esc(B.model)}</th></tr></thead><tbody>${rows.map((r) => `<tr class="${r[1] !== r[2] ? 'd' : ''}"><th scope="row">${r[0]}</th><td>${esc(r[1]) || 'not known'}</td><td>${esc(r[2]) || 'not known'}</td></tr>`).join('')}</tbody></table></div></section></div>`;
  controls($('#ctl'), [{ el: $('#sa'), api: mountStage($('#sa'), sa, A) }, { el: $('#sb'), api: mountStage($('#sb'), sb, B) }]);
  $$('select[data-side]').forEach((s) => s.addEventListener('change', () => { const l = $('select[data-side="Left"]').value, r = $('select[data-side="Right"]').value; location.hash = `compare-${l}-${r}`; }));
  document.title = `${A.model} or ${B.model} · Watch Atlas`;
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
  <section class="prose"><h2>What you can do here</h2><p>Look a watch up, turn it and see its back. Pick the shapes and colours you see on a wrist and find out which watch it is. Put two lookalikes side by side, or test yourself in the quiz.</p></section>
  <section class="prose"><h2>The drawings</h2><p>They are simplified, but shapes, sizes and colours follow the real watch. Brand names and logos are left off, so you learn to see the watch itself. A plain bar shows where a name stands on the real dial.</p><p>Depth is hard to read from photos, so take the side views as close, not exact. A watch in large square blocks is still waiting for its drawing.</p></section>
  <section class="prose"><h2>The facts</h2><p>Sizes carry the number of their source, listed at the bottom of each page. Prices are rough guides with a date. The Top 100 is a personal ranking, not an official one.</p><p>The texts and drawings were made with the help of AI and checked against the listed sources. Mistakes are still possible.</p></section>
  <section class="prose"><h2>Names and rights</h2><p>Watch Atlas is independent and not connected to any watch maker. Maker and model names are used only to say which watch is meant and belong to their owners.</p></section></div>
  <section class="prose"><h2>Photo credits</h2><div class="credits">${cr.map((w) => `<p>${esc(name(w))}: <a href="${esc(w.credit[2])}">${esc(w.credit[0])}</a>, ${esc(w.credit[1])}</p>`).join('')}</div></section></div>`;
}
function missing() { app.innerHTML = '<div class="stack"><h1>Not found</h1><p class="lead">That page does not exist. <a href="#browse">See all watches</a>.</p></div>'; }

// ---------- moving between watches: swipe sideways (not on the drawing, which turns), or the arrow keys ----------
const step = (rel) => { const a = $(`.pager.first a[rel="${rel}"]`); if (a) location.hash = a.getAttribute('href').slice(1); };
let sw = null;
app.addEventListener('touchstart', (e) => { sw = null; if (e.touches.length !== 1 || !$('.pager', app) || e.target.closest('.stage, input, select, .scroll, .dot')) return; sw = { x: e.touches[0].clientX, y: e.touches[0].clientY, t: Date.now() }; }, { passive: true });
app.addEventListener('touchend', (e) => { if (!sw) return; const t = e.changedTouches[0], dx = t.clientX - sw.x, dy = t.clientY - sw.y; if (Math.abs(dx) > 70 && Math.abs(dx) > 2.2 * Math.abs(dy) && Date.now() - sw.t < 700) step(dx < 0 ? 'next' : 'prev'); sw = null; }, { passive: true });
addEventListener('keydown', (e) => { if (e.altKey || e.ctrlKey || e.metaKey || !$('.pager', app) || e.target.closest('input, select, textarea, button, a')) return; if (e.key === 'ArrowRight') step('next'); if (e.key === 'ArrowLeft') step('prev'); });
// a watch opened from a grid remembers that grid, so next and previous follow what you were looking at
app.addEventListener('click', (e) => { const t = e.target.closest('.grid a.tile'); if (t) state.seq = $$('a.tile', t.parentElement).map((a) => bySlug[a.getAttribute('href').slice(3)]?.id).filter(Boolean); });

// ---------- routing ----------
let first = true;
function route() {
  const r = location.hash.slice(1) || 'browse';
  document.title = 'Watch Atlas';
  const nav = r.startsWith('w-') || r.startsWith('compare-') ? 'browse' : r.startsWith('g-maker-') ? 'brands' : r.startsWith('g-') ? 'groups' : r === 'parts' ? 'anatomy' : r;
  $$('[data-nav]').forEach((a) => (a.dataset.nav === nav ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
  const cmp = r.match(/^compare-(\d+)-(\d+)$/);
  if (r === 'browse') browse(); else if (r === 'identify') identify(); else if (r === 'quiz') quiz(); else if (r === 'groups') groups(); else if (r === 'brands') brands();
  else if (r === 'anatomy' || r === 'parts') anatomy(); else if (r === 'about') about(); else if (r.startsWith('w-')) watch(r.slice(2));
  else if (r.startsWith('g-')) group(r.slice(2)); else if (cmp) compare(+cmp[1], +cmp[2]); else missing();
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
  document.fonts?.ready.then(() => (fit($('.wh h1')), stick()));
  let rs; addEventListener('resize', () => { clearTimeout(rs); rs = setTimeout(() => (fit($('.wh h1')), stick()), 120); });
}
boot();
