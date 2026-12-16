/* IBM & Ecosystem: enterprise maps on a pannable canvas.
   Level 1: the enterprise, every domain with its systems as chips. Level 2: one domain, its systems as
   cards with the systems they exchange data with on either side and the IBM fits below. Level 3: the
   details drawer for a system or an IBM fit. Hash: #m=<map>[/<domain>[/<system or fit:product>]]. */
(() => {
'use strict';
const D = JSON.parse(document.getElementById('edata').textContent);
const NS = 'http://www.w3.org/2000/svg';
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const svg = $('esvg'), world = $('eworld');

// tiers of the enterprise map, top to bottom; a row's domains share its height
const ROWS = [
  {t: 'Engage', ids: ['channels'], w: [1]},
  {t: 'Run the business', ids: ['customer', 'commercial', 'operations', 'assets', 'corporate'], w: [1, 1, 1, 1, 1]},
  {t: 'Connect', ids: ['integration'], w: [1]},
  {t: 'Know', ids: ['data_ai'], w: [1]},
  {t: 'Run and protect', ids: ['platform', 'security'], w: [3, 2]},
];
const KIND = {ibm: 'IBM in use', vendor: 'Other vendor', inhouse: 'In-house'};
const X0 = 150, W = 1640, GAP = 20, PAD = 14, HEAD = 70, CH = 30, CH2 = 44, CG = 8;

const S = {hud: false, lens: true, map: null, dom: null, sel: null, flowsAll: false, off: new Set(), q: '', vb: null, fit: null, hover: null};
let M, SYS, DOM, FITS;

// ------------------------------------------------------------------ helpers
function wrap(t, n, max) {
  const out = []; let line = '';
  for (const w of String(t).split(/\s+/)) {
    if (!line) line = w;
    else if ((line + ' ' + w).length <= n) line += ' ' + w;
    else { out.push(line); line = w; }
  }
  if (line) out.push(line);
  if (out.length > max) { out.length = max; out[max - 1] = out[max - 1].replace(/\s*\S*$/, '') + '…'; }
  return out.map(l => l.length > n + 2 ? l.slice(0, n) + '…' : l);
}
const tspans = (lines, x, y0, lh) => lines.map((l, i) => `<tspan x="${x}" y="${y0 + i * lh}">${esc(l)}</tspan>`).join('');
const pname = p => (D.prods[p] || {}).short || p;
// every system shows its vendor and product: a named product leads with what it does underneath,
// otherwise the name leads with the vendor underneath (left out only when the name already says it)
const VAGUE = /^(not named|not known|not public|unknown|vendor \(to confirm\))$/i;
function subLine(n) {
  if (n.product) return {t: n.name};
  const v = String(n.vendor).trim();
  if (VAGUE.test(v)) return {t: 'Vendor not public', vague: true};
  const first = v.split(/[ (/,;]/)[0].toLowerCase();
  if (first.length > 2 && n.name.toLowerCase().includes(first) && !/[(;,]/.test(v) && v.split(' ').length < 3) return null;
  return {t: v};
}
function chipSize(n, nch) {
  const fit = !!n.key, head = fit ? '+ ' + pname(n.product) : (n.product || n.name);
  const lines = wrap(head, !fit && n.kind === 'ibm' ? nch - 6 : nch, 2), v = fit ? null : subLine(n);
  return {lines, vend: v ? wrap(v.t, Math.floor(nch * 1.1), 1)[0] : '', vague: v && v.vague, h: 12 + lines.length * 15 + (v ? 14 : 0) + 4};
}
function setMap(id) {
  M = D.maps.find(m => m.id === id) || D.maps[0];
  SYS = {}; DOM = {}; FITS = {};
  M.domains.forEach(d => { DOM[d.id] = d; d.systems.forEach(s => { SYS[s.id] = Object.assign(s, {dom: d.id}); }); });
  M.ibm_fit.forEach(f => { FITS['fit:' + f.product + ':' + f.domain] = f; f.key = 'fit:' + f.product + ':' + f.domain; });
  S.map = M.id;
}
const node = k => SYS[k] || FITS[k];
function faded(k) {
  const n = node(k); if (!n) return false;
  if (n.key) return S.off.has('fit');
  if (S.off.has(n.kind)) return true;
  if (n.status === 'inferred' && S.off.has('inferred')) return true;
  if (S.q) { const q = S.q.toLowerCase(); if (!(n.name + ' ' + n.vendor + ' ' + (n.product || '') + ' ' + n.role).toLowerCase().includes(q)) return true; }
  return false;
}
const flowsOf = k => M.flows.filter(f => f.from === k || f.to === k);

// ------------------------------------------------------------------ level 1: the enterprise
function layoutTop() {
  const P = {}, chips = {}, rows = [];
  let y = 0;
  for (const r of ROWS) {
    const tw = r.w.reduce((a, b) => a + b, 0), inner = W - GAP * (r.ids.length - 1);
    let x = X0, rh = 0;
    const boxes = r.ids.map((id, i) => {
      const w = inner * r.w[i] / tw, d = DOM[id];
      const items = d.systems.map(s => s.id).concat(M.ibm_fit.filter(f => f.domain === id).map(f => f.key));
      const per = Math.max(1, Math.floor((w - 2 * PAD + CG) / (300 + CG)));
      const cw = (w - 2 * PAD - CG * (per - 1)) / per, nch = Math.floor((cw - 22) / 6.9);
      let cy = HEAD, col = 0, rowH = 0;
      const pos = items.map(k => {
        const z = chipSize(node(k), nch), h = z.h;
        const p = Object.assign({k, x: x + PAD + col * (cw + CG), y: y + cy, w: cw}, z);
        rowH = Math.max(rowH, h); col++;
        if (col === per) { col = 0; cy += rowH + CG; rowH = 0; }
        return p;
      });
      const hh = cy + rowH + (col ? PAD : PAD - CG);
      rh = Math.max(rh, hh);
      const b = {id, x, y, w}; x += w + GAP;
      pos.forEach(p => { chips[p.k] = p; });
      return b;
    });
    boxes.forEach(b => { b.h = rh; P[b.id] = b; });
    rows.push({t: r.t, y, h: rh});
    y += rh + GAP;
  }
  return {P, chips, rows, w: X0 + W, h: y - GAP};
}

function chipSVG(p) {
  const n = node(p.k), fit = !!n.key, inf = !fit && n.status === 'inferred';
  const touch = !fit && n.kind !== 'ibm' && M.ibm_fit.some(f => f.connects.includes(p.k));
  const cls = ['echip', fit ? 'fit' : 'k-' + n.kind, inf ? 'inf' : '', touch ? 'touch' : '', faded(p.k) ? 'dim' : '', S.sel === p.k ? 'sel' : ''].join(' ');
  const ty = p.y + 19;
  const tip = fit ? `Where IBM fits: ${D.prods[n.product].name}` : `${n.product ? n.product + ' · ' + n.name : n.name + ' · ' + n.vendor} · ${inf ? 'inferred' : 'confirmed'}`;
  return `<g class="${cls}" data-k="${esc(p.k)}" tabindex="0" role="button" aria-label="${esc(tip)}"><title>${esc(tip)}</title>`
    + `<rect class="cb" x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" rx="2"/>`
    + (fit ? '' : `<rect class="kb" x="${p.x}" y="${p.y}" width="4" height="${p.h}"/>`)
    + `<text class="ct" x="${p.x + 12}" y="${ty}">${tspans(p.lines, p.x + 12, ty, 15)}</text>`
    + (p.vend ? `<text class="cvd ${p.vague ? 'vg' : ''}" x="${p.x + 12}" y="${ty + p.lines.length * 15}">${esc(p.vend)}</text>` : '')
    + (!fit && n.kind === 'ibm' ? `<rect class="ib" x="${p.x + p.w - 38}" y="${p.y + 7}" width="30" height="16" rx="8"/><text class="ibt" x="${p.x + p.w - 23}" y="${p.y + 18.5}" text-anchor="middle">IBM</text>` : '')
    + '</g>';
}

// IBM's footprint in a domain: a pill with the counts and a meter (IBM in use, IBM fits, everything else)
function pillText(d) {
  const ibm = d.systems.filter(s => s.kind === 'ibm').length, fit = M.ibm_fit.filter(f => f.domain === d.id).length;
  return {ibm, fit, t: ibm ? `IBM ${ibm}${fit ? ' · +' + fit : ''}` : (fit ? `+${fit} IBM` : '')};
}
const pillW = d => { const t = pillText(d).t; return t ? t.length * 6.6 + 18 : 0; };
function footprint(b, d) {
  const {ibm, fit, t} = pillText(d);
  const all = d.systems.length + fit, mw = b.w - 2 * PAD, y = b.y + 52;
  const pw = pillW(d);
  const w1 = mw * ibm / all, w2 = mw * fit / all;
  return (t ? `<rect class="fp ${ibm ? '' : 'only'}" x="${b.x + b.w - PAD - pw}" y="${b.y + 12}" width="${pw}" height="20" rx="10"/><text class="fpt ${ibm ? '' : 'only'}" x="${b.x + b.w - PAD - pw / 2}" y="${b.y + 26}" text-anchor="middle">${t}</text>` : '')
    + `<rect class="mt" x="${b.x + PAD}" y="${y}" width="${mw}" height="5" rx="2.5"/>`
    + (w1 ? `<rect class="m1" x="${b.x + PAD}" y="${y}" width="${w1}" height="5" rx="2.5"/>` : '')
    + (w2 ? `<rect class="m2" x="${b.x + PAD + w1}" y="${y}" width="${w2}" height="5" rx="2.5"/>` : '');
}
const GLOW = '<defs><filter id="eglow" x="-20%" y="-60%" width="140%" height="220%"><feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="#4589ff" flood-opacity=".75"/></filter><linearGradient id="eibm" x1="0" x2="1"><stop offset="0" stop-color="#0043ce"/><stop offset="1" stop-color="#0f62fe"/></linearGradient></defs>';
let L1;
function drawTop() {
  const L = L1 = layoutTop();
  let h = GLOW;
  const TC = ['#8a3ffc', '#0f62fe', '#1192e8', '#009d9a', '#6f6f6f'];
  L.rows.forEach((r, i) => {
    h += `<rect class="tierb ${i % 2 ? 'odd' : ''}" x="-12" y="${r.y - 10}" width="${L.w + 24}" height="${r.h + 20}"/>`
      + `<rect x="0" y="${r.y + 6}" width="3" height="18" fill="${TC[i]}"/><text class="tier" x="12" y="${r.y + 20}">${esc(r.t.toUpperCase())}</text>`;
  });
  for (const id of Object.keys(L.P)) {
    const b = L.P[id], d = DOM[id], n = d.systems.length, c = d.systems.filter(s => s.status === 'confirmed').length;
    h += `<g class="edom" data-d="${id}" tabindex="0" role="button" aria-label="${esc(d.name)}: open the domain">`
      + `<rect class="db" x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}"/><rect class="dh" x="${b.x}" y="${b.y}" width="${b.w}" height="${HEAD - 6}"/><rect class="ds" x="${b.x}" y="${b.y}" width="${b.w}" height="3"/>`
      + `<text class="dt" x="${b.x + PAD}" y="${b.y + 26}">${esc(wrap(d.name, Math.floor((b.w - 2 * PAD - pillW(d) - 8) / 8.2), 1)[0])}</text>`
      + `<text class="dm" x="${b.x + PAD}" y="${b.y + 43}">${n} systems · ${c} confirmed</text>`
      + `<text class="dgo" x="${b.x + b.w - PAD}" y="${b.y + 43}" text-anchor="end">Open ›</text>`
      + footprint(b, d) + '</g>';
  }
  h += '<g id="eflow"></g>';
  for (const k of Object.keys(L.chips)) h += chipSVG(L.chips[k]);
  world.innerHTML = h;
  drawFlows();
  return {x: -20, y: -20, w: L.w + 40, h: L.h + 40};
}

function curve(a, b) {
  const ax = a.x + a.w / 2, ay = a.y + a.h / 2, bx = b.x + b.w / 2, by = b.y + b.h / 2;
  const dx = bx - ax, dy = by - ay;
  if (Math.abs(dx) < 2 && Math.abs(dy) > a.h / 2 + b.h / 2 + 30) {
    const sx = a.x + a.w, ex = b.x + b.w, k = 24 + Math.min(90, Math.abs(dy) * .12);
    return {d: `M${sx},${ay} C${sx + k},${ay} ${ex + k},${by} ${ex},${by}`, mx: sx + k * .75, my: (ay + by) / 2};
  }
  if (Math.abs(dy) > Math.abs(dx) * 0.6) {
    const sy = ay + Math.sign(dy) * a.h / 2, ey = by - Math.sign(dy) * b.h / 2, m = (sy + ey) / 2;
    return {d: `M${ax},${sy} C${ax},${m} ${bx},${m} ${bx},${ey}`, mx: (ax + bx) / 2, my: m};
  }
  const sx = ax + Math.sign(dx) * a.w / 2, ex = bx - Math.sign(dx) * b.w / 2, m = (sx + ex) / 2;
  return {d: `M${sx},${ay} C${m},${ay} ${m},${by} ${ex},${by}`, mx: m, my: (ay + by) / 2};
}
function flowSVG(a, b, f, on, label) {
  const c = curve(a, b), cls = `efl ${f.status === 'inferred' ? 'inf' : ''} ${on ? 'on' : ''} ${f.fit ? 'fitl' : ''} ${f.fab ? 'fab' : ''}`;
  let h = `<path class="${cls}" d="${c.d}" marker-end="url(#ea${on ? 'on' : ''})"/>`;
  if (label) h += `<text class="efll" x="${c.mx}" y="${c.my - 5}" text-anchor="middle">${esc(label)}</text>`;
  return h;
}
function drawFlows() {
  const g = $('eflow'); if (!g) return;
  const pos = S.dom ? L2.pos : L1.chips, mine = S.dom ? new Set(DOM[S.dom].systems.map(x => x.id)) : null;
  const focus = S.hover && pos[S.hover] ? S.hover : (S.sel && pos[S.sel] ? S.sel : null);
  let h = defs();
  for (const f of M.flows) {
    const a = pos[f.from], b = pos[f.to];
    if (!a || !b || (mine && !mine.has(f.from) && !mine.has(f.to))) continue;
    const on = !!focus && (f.from === focus || f.to === focus);
    if (!on && (focus || (!S.dom && !S.flowsAll))) continue;
    h += flowSVG(a, b, f, on, on && S.dom ? f.label : '');
  }
  for (const fit of M.ibm_fit) {
    if (!pos[fit.key] || (!S.dom && fit.key !== focus && !(S.lens && !focus && !S.off.has('fit')))) continue;
    for (const c of fit.connects) {
      const on = !!focus && (fit.key === focus || c === focus);
      if (pos[c] && (on || !focus)) h += flowSVG(pos[fit.key], pos[c], {fit: 1, fab: !S.dom && !on}, on, '');
    }
  }
  g.innerHTML = h;
  world.classList.toggle('focus', !!focus);
  const rel = new Set(focus ? [focus] : []);
  if (focus) {
    M.flows.forEach(f => { if (f.from === focus) rel.add(f.to); if (f.to === focus) rel.add(f.from); });
    M.ibm_fit.forEach(f => { if (f.key === focus) f.connects.forEach(c => rel.add(c)); if (f.connects.includes(focus)) rel.add(f.key); });
  }
  world.querySelectorAll('[data-k]').forEach(el => el.classList.toggle('rel', rel.has(el.dataset.k)));
}
const defs = () => '<defs><marker id="ea" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 8,4 0,8z" fill="#8d8d8d"/></marker><marker id="eaon" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 8,4 0,8z" fill="#0f62fe"/></marker></defs>';

// ------------------------------------------------------------------ level 2: one domain
let L2;
function drawDomain(id) {
  const d = DOM[id], mine = new Set(d.systems.map(s => s.id));
  const CW = 360, CHH = 132, CX = 470, cols = 2;
  const pos = {};
  d.systems.forEach((s, i) => { pos[s.id] = {k: s.id, x: CX + (i % cols) * (CW + 24), y: 70 + Math.floor(i / cols) * (CHH + 20), w: CW, h: CHH}; });
  const coreH = 70 + Math.ceil(d.systems.length / cols) * (CHH + 20);
  // the systems this domain exchanges data with: sources on the left, destinations on the right
  const left = [], right = [];
  for (const f of M.flows) {
    if (mine.has(f.to) && !mine.has(f.from) && !left.includes(f.from) && !right.includes(f.from)) left.push(f.from);
    if (mine.has(f.from) && !mine.has(f.to) && !left.includes(f.to) && !right.includes(f.to)) right.push(f.to);
  }
  const fits = M.ibm_fit.filter(f => f.domain === id);
  for (const f of fits) for (const c of f.connects) if (!mine.has(c) && !left.includes(c) && !right.includes(c)) (left.length <= right.length ? left : right).push(c);
  const side = (arr, x) => {
    const byDom = {}; arr.forEach(k => { (byDom[SYS[k].dom] = byDom[SYS[k].dom] || []).push(k); });
    let y = 70, h = '';
    for (const dd of M.domains) {
      const ks = byDom[dd.id]; if (!ks) continue;
      h += `<text class="sdt" x="${x}" y="${y + 10}">${esc(dd.name.toUpperCase())}</text>`; y += 20;
      for (const k of ks) { const z = chipSize(SYS[k], 40); pos[k] = Object.assign({k, x, y, w: 300, ext: dd.id}, z); y += z.h + 8; }
      y += 14;
    }
    return {h, y};
  };
  const lh = side(left, 60), rh = side(right, CX + cols * (CW + 24) + 86);
  let y = Math.max(coreH, lh.y, rh.y) + 10;
  const fy = y + 34;
  fits.forEach((f, i) => { pos[f.key] = {k: f.key, x: CX + (i % cols) * (CW + 24), y: fy + Math.floor(i / cols) * 142, w: CW, h: 124}; });
  const totalH = fits.length ? fy + Math.ceil(fits.length / cols) * 142 : y;
  const totalW = CX + cols * (CW + 24) + 86 + 300 + 60;
  L2 = {pos};

  let h = GLOW + defs();
  h += `<rect class="dzone" x="${CX - 24}" y="0" width="${cols * (CW + 24) + 24}" height="${coreH}"/><rect class="ds" x="${CX - 24}" y="0" width="${cols * (CW + 24) + 24}" height="3"/>`;
  h += `<text class="dzt" x="${CX}" y="34">${esc(d.name)}</text><text class="dzm" x="${CX}" y="54">${d.systems.length} systems · ${d.systems.filter(s => s.status === 'confirmed').length} confirmed · select one for details</text>`;
  if (left.length) h += `<text class="sideh" x="60" y="34">DATA COMES FROM</text>`;
  if (right.length) h += `<text class="sideh" x="${CX + cols * (CW + 24) + 86}" y="34">DATA GOES TO</text>`;
  h += lh.h + rh.h;
  if (fits.length) h += `<text class="fith" x="${CX}" y="${y + 18}">WHERE IBM FITS IN THIS DOMAIN</text>`;
  h += '<g id="eflow" class="l2f"></g>';
  // cards
  for (const s of d.systems) {
    const p = pos[s.id], inf = s.status === 'inferred';
    const nm = wrap(s.product || s.name, s.kind === 'ibm' ? 30 : 34, 2), role = wrap(s.role, 52, nm.length > 1 ? 2 : 3);
    h += `<g class="ecard k-${s.kind} ${inf ? 'inf' : ''} ${faded(s.id) ? 'dim' : ''} ${S.sel === s.id ? 'sel' : ''}" data-k="${esc(s.id)}" tabindex="0" role="button" aria-label="${esc(s.name)}: details">`
      + `<rect class="cb" x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" rx="2"/><rect class="kb" x="${p.x}" y="${p.y}" width="${p.w}" height="4"/>`
      + `<text class="cn" x="${p.x + 14}" y="${p.y + 26}">${tspans(nm, p.x + 14, p.y + 26, 17)}</text>`
      + `<text class="cv" x="${p.x + 14}" y="${p.y + 30 + nm.length * 17}">${esc(wrap(s.product ? s.name + ' · ' + s.vendor : (VAGUE.test(s.vendor.trim()) ? 'Vendor not public' : s.vendor), 46, 1)[0])}</text>`
      + `<text class="cr" x="${p.x + 14}" y="${p.y + 50 + nm.length * 17}">${tspans(role, p.x + 14, p.y + 50 + nm.length * 17, 15)}</text>`
      + `<text class="ck" x="${p.x + p.w - 12}" y="${p.y + p.h - 12}" text-anchor="end">${inf ? 'INFERRED' : 'CONFIRMED'}</text>`
      + (s.kind === 'ibm' ? `<rect class="ib" x="${p.x + p.w - 50}" y="${p.y + 14}" width="38" height="18" rx="9"/><text class="ibt" x="${p.x + p.w - 31}" y="${p.y + 27}" text-anchor="middle">IBM</text>` : '')
      + '</g>';
  }
  for (const k of [...left, ...right]) h += chipSVG(pos[k]);
  for (const f of fits) {
    const p = pos[f.key], pr = D.prods[f.product], wl = wrap(f.where, 54, 4);
    h += `<g class="ecard fitc ${faded(f.key) ? 'dim' : ''} ${S.sel === f.key ? 'sel' : ''}" data-k="${esc(f.key)}" tabindex="0" role="button" aria-label="Where IBM fits: ${esc(pr.name)}">`
      + `<rect class="cb" x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" rx="2"/>`
      + `<text class="cn" x="${p.x + 14}" y="${p.y + 24}">+ ${esc(wrap(pr.name, 40, 1)[0])}</text>`
      + `<text class="cr" x="${p.x + 14}" y="${p.y + 46}">${tspans(wl, p.x + 14, p.y + 46, 15)}</text></g>`;
  }
  world.innerHTML = h;
  drawFlows();
  return {x: 20, y: -10, w: totalW - 20, h: totalH + 20};
}

// ------------------------------------------------------------------ drawer: level 3
function linkSys(k) {
  const n = node(k); if (!n) return '';
  return `<button type="button" class="elink" data-go="${esc(k)}">${esc(n.key ? '+ ' + D.prods[n.product].name : n.name)}</button>`;
}
function openDrawer(k) {
  const n = node(k); if (!n) return closeDrawer();
  S.sel = k;
  let h;
  if (n.key) {
    const pr = D.prods[n.product];
    h = `<p class="eyebrow">Where IBM fits · ${esc(DOM[n.domain].name)}</p><h2>${esc(pr.name)}</h2>`
      + `<p class="etags"><span class="etag fit">Proposal for discussion</span><span class="etag">${esc(pr.family)}</span></p>`
      + `<h4>What it would add here</h4><p>${esc(n.where)}</p>`
      + (n.connects.length ? `<h4>Works with</h4><div class="elinks">${n.connects.map(linkSys).join('')}</div>` : '')
      + `<h4>The product</h4><p>${esc(pr.summary)}</p><p><a href="products.html#${esc(n.product)}">Open the ${esc(pr.short)} product architecture ›</a></p>`;
  } else {
    const fl = flowsOf(k), fits = M.ibm_fit.filter(f => f.connects.includes(k));
    const inf = n.status === 'inferred';
    h = `<p class="eyebrow">${esc(DOM[n.dom].name)}</p><h2>${esc(n.name)}</h2>`
      + `<p class="etags"><span class="etag k-${n.kind}">${KIND[n.kind]}</span><span class="etag ${inf ? 'inf' : 'conf'}">${inf ? 'Inferred, to confirm in discovery' : 'Confirmed from a public source'}</span></p>`
      + `<dl class="edl">${n.product ? `<dt>Product</dt><dd>${esc(n.product)}</dd>` : ''}<dt>Vendor</dt><dd>${esc(VAGUE.test(n.vendor.trim()) ? 'Not public' : n.vendor)}</dd></dl>`
      + `<h4>What it does here</h4><p>${esc(n.role)}</p>`
      + (n.detail && n.detail.length ? `<ul>${n.detail.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : '')
      + (n.prod ? `<p><a href="products.html#${esc(n.prod)}">Open the ${esc(pname(n.prod))} product architecture ›</a></p>` : '')
      + (fl.length ? `<h4>Data flows</h4><ul class="eflist">${fl.map(f => {
          const out = f.from === k, o = out ? f.to : f.from;
          return `<li><span class="dir">${out ? 'To' : 'From'}</span> ${linkSys(o)}<span class="fl">${esc(f.label)}${f.status === 'inferred' ? ' · inferred' : ''}</span></li>`;
        }).join('')}</ul>` : '')
      + (fits.length ? `<h4>Where IBM fits next to it</h4><ul class="eflist">${fits.map(f => `<li>${linkSys(f.key)}<span class="fl">${esc(f.where)}</span></li>`).join('')}</ul>` : '');
  }
  $('edb').innerHTML = h;
  $('edrawer').hidden = false; document.body.classList.add('dopen');
  mark(); hash();
}
function closeDrawer() {
  $('edrawer').hidden = true; document.body.classList.remove('dopen');
  S.sel = null; mark(); hash();
}
function mark() {
  world.querySelectorAll('[data-k]').forEach(el => el.classList.toggle('sel', el.dataset.k === S.sel));
  drawFlows();
}

// ------------------------------------------------------------------ camera
function aspect() { const r = svg.getBoundingClientRect(); return r.width / Math.max(1, r.height); }
function fitBox(b) {
  const a = aspect(); let {x, y, w, h} = b;
  if (w / h > a) { const nh = w / a; y -= (nh - h) / 2; h = nh; } else { const nw = h * a; x -= (nw - w) / 2; w = nw; }
  return {x, y, w, h};
}
function setVB(v) { S.vb = v; svg.setAttribute('viewBox', `${v.x} ${v.y} ${v.w} ${v.h}`); $('zlev').textContent = Math.round(S.fit.w / v.w * 100) + '%'; }
let anim = 0;
function animateTo(t, ms = 320) {
  cancelAnimationFrame(anim);
  const f = Object.assign({}, S.vb), t0 = performance.now();
  const step = now => {
    const p = Math.min(1, (now - t0) / ms), e = p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
    setVB({x: f.x + (t.x - f.x) * e, y: f.y + (t.y - f.y) * e, w: f.w + (t.w - f.w) * e, h: f.h + (t.h - f.h) * e});
    if (p < 1) anim = requestAnimationFrame(step);
  };
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) setVB(t); else anim = requestAnimationFrame(step);
}
function zoomAt(f, cx, cy) {
  const v = S.vb, nw = Math.min(S.fit.w * 2.2, Math.max(S.fit.w / 6, v.w / f)), k = nw / v.w;
  setVB({x: cx - (cx - v.x) * k, y: cy - (cy - v.y) * k, w: nw, h: v.h * k});
}
function toWorld(ex, ey) {
  const r = svg.getBoundingClientRect(), v = S.vb, s = Math.max(v.w / r.width, v.h / r.height);
  const ox = (r.width * s - v.w) / 2, oy = (r.height * s - v.h) / 2;
  return {x: v.x + (ex - r.left) * s - ox, y: v.y + (ey - r.top) * s - oy};
}

// ------------------------------------------------------------------ render and navigation
function lens(on) {
  S.lens = on; $('ecanvas').classList.toggle('lens', on);
  document.querySelectorAll('#elens button').forEach(b => b.setAttribute('aria-pressed', String((b.dataset.l === 'ibm') === on)));
  render(true);
}
function render(keepCam) {
  const box = S.dom ? drawDomain(S.dom) : drawTop();
  S.fit = fitBox(box);
  if (!keepCam) cancelAnimationFrame(anim);
  if (!keepCam || !S.vb) setVB(S.fit);
  crumbs(); stats();
}
function crumbs() {
  const c = $('crumb');
  c.innerHTML = `<button type="button" data-lvl="top" ${S.dom ? '' : 'aria-current="page"'}>${esc(M.label)}: whole enterprise</button>`
    + (S.dom ? `<span>›</span><button type="button" aria-current="page">${esc(DOM[S.dom].name)}</button>` : '')
    + (S.sel && node(S.sel) ? `<span>›</span><span class="cur">${esc(node(S.sel).key ? '+ ' + pname(node(S.sel).product) : node(S.sel).name)}</span>` : '');
  $('ehint').textContent = S.dom ? 'Drag to pan · wheel or pinch to zoom · select a system for details · Esc goes back to the whole enterprise' : 'Drag to pan · wheel or pinch to zoom · select a domain to drill in, a system for details · Esc goes back';
}
function hud() {
  const all = M.domains.flatMap(d => d.systems), ibm = all.filter(s => s.kind === 'ibm');
  const touched = new Set(M.ibm_fit.flatMap(f => f.connects).concat(ibm.map(s => s.id)));
  const fits = [...new Map(M.ibm_fit.map(f => [f.product, f])).values()];
  $('ehud').innerHTML = `<button type="button" class="hh" aria-expanded="${S.hud ? 'true' : 'false'}"><b>IBM footprint</b><span>${ibm.length} in use · ${M.ibm_fit.length} fits · touches ${touched.size} of ${all.length} systems</span><i aria-hidden="true">${S.hud ? '–' : '+'}</i></button>`
    + (S.hud ? `<div class="hb"><p class="hk">In use today</p><div class="hl">${ibm.map(s => `<button type="button" class="hp in ${s.status}" data-go="${esc(s.id)}">${esc(s.name)}${s.status === 'inferred' ? '<small>to confirm</small>' : ''}</button>`).join('') || '<span class="hn">No IBM product confirmed yet</span>'}</div>`
      + `<p class="hk">Where IBM fits</p><div class="hl">${fits.map(f => `<button type="button" class="hp fit" data-go="${esc(f.key)}">+ ${esc(pname(f.product))}</button>`).join('')}</div></div>` : '');
}
function stats() {
  hud();
  const all = M.domains.flatMap(d => d.systems);
  const c = all.filter(s => s.status === 'confirmed').length;
  $('mind').textContent = `${M.industry} · anonymised profile`;
  $('maph').textContent = M.label;
  $('msum').textContent = M.summary;
  $('mstats').innerHTML = `<div><dt>${all.length}</dt><dd>systems, ${c} confirmed</dd></div><div><dt>${all.filter(s => s.kind === 'ibm').length}</dt><dd>IBM in use, ${all.filter(s => s.kind === 'ibm' && s.status === 'confirmed').length} confirmed</dd></div><div><dt>${M.ibm_fit.length}</dt><dd>places IBM fits</dd></div>`;
}
function openDomain(id) {
  if (!S.dom && L1 && L1.P[id]) {
    const b = L1.P[id];
    animateTo(fitBox({x: b.x - 20, y: b.y - 20, w: b.w + 40, h: b.h + 40}), 260);
    setTimeout(() => { S.dom = id; render(); hash(); }, 270);
  } else { S.dom = id; render(); hash(); }
}
function goTop() {
  const was = S.dom; S.dom = null; render();
  if (was && L1.P[was]) { const b = L1.P[was], t = S.fit; setVB(fitBox({x: b.x - 20, y: b.y - 20, w: b.w + 40, h: b.h + 40})); animateTo(t, 280); }
  hash();
}
function selectMap(id) {
  setMap(id); S.dom = null; S.q = ''; $('efind').value = ''; closeDrawer();
  document.querySelectorAll('.etile').forEach(t => t.setAttribute('aria-pressed', String(t.dataset.m === M.id)));
  render(); hash();
}
function go(k) {
  const n = node(k); if (!n) return;
  const d = n.key ? n.domain : n.dom;
  if (S.dom && S.dom !== d) { S.dom = d; render(); }
  openDrawer(k);
}
let lockHash = false;
function hash() {
  if (lockHash) return;
  const h = '#m=' + [M.id, S.dom, S.sel].filter(Boolean).join('/');
  if (location.hash !== h) history.replaceState(null, '', h);
}
function fromHash() {
  const m = /^#m=([^/]+)(?:\/([^/]+))?(?:\/(.+))?/.exec(decodeURIComponent(location.hash));
  lockHash = true;
  setMap(m ? m[1] : D.maps[0].id);
  document.querySelectorAll('.etile').forEach(t => t.setAttribute('aria-pressed', String(t.dataset.m === M.id)));
  S.dom = m && m[2] && DOM[m[2]] ? m[2] : null;
  render();
  if (m && m[3] && node(m[3])) openDrawer(m[3]); else if (!$('edrawer').hidden) closeDrawer();
  lockHash = false; hash();
}

// ------------------------------------------------------------------ input
let drag = null, moved = false;
const ptrs = new Map();
svg.addEventListener('pointerdown', e => {
  ptrs.set(e.pointerId, e);
  moved = false;
  drag = {x: e.clientX, y: e.clientY, vb: Object.assign({}, S.vb)};
  if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; drag.pinch = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); }
});
svg.addEventListener('pointermove', e => {
  if (!drag) {
    const t = e.target.closest && e.target.closest('[data-k]');
    const k = t ? t.dataset.k : null;
    if (k !== S.hover) { S.hover = k; drawFlows(); }
    return;
  }
  ptrs.set(e.pointerId, e);
  if (ptrs.size === 2 && drag.pinch) {
    const [a, b] = [...ptrs.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
    const c = toWorld((a.clientX + b.clientX) / 2, (a.clientY + b.clientY) / 2);
    zoomAt(d / drag.pinch, c.x, c.y); drag.pinch = d; moved = true; return;
  }
  const r = svg.getBoundingClientRect(), s = Math.max(S.vb.w / r.width, S.vb.h / r.height);
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if (!moved && Math.hypot(dx, dy) < 5) return;
  if (!moved) { svg.setPointerCapture(e.pointerId); svg.classList.add('grab'); }
  moved = true;
  setVB({x: drag.vb.x - dx * s, y: drag.vb.y - dy * s, w: S.vb.w, h: S.vb.h});
});
const up = e => { ptrs.delete(e.pointerId); if (!ptrs.size) { drag = null; svg.classList.remove('grab'); } };
svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', up);
svg.addEventListener('pointerleave', () => { if (S.hover) { S.hover = null; drawFlows(); } });
svg.addEventListener('wheel', e => {
  e.preventDefault();
  if (e.shiftKey) { const r = svg.getBoundingClientRect(), s = S.vb.w / r.width; setVB(Object.assign({}, S.vb, {x: S.vb.x + (e.deltaY || e.deltaX) * s})); return; }
  const c = toWorld(e.clientX, e.clientY);
  zoomAt(Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.0018)), c.x, c.y);
}, {passive: false});
function activate(t) {
  const el = t.closest('[data-k],[data-d]'); if (!el) return false;
  if (el.dataset.k) { const n = node(el.dataset.k); if (S.dom && n && !n.key && n.dom !== S.dom) { openDomain(n.dom); setTimeout(() => openDrawer(el.dataset.k), 300); } else openDrawer(el.dataset.k); }
  else openDomain(el.dataset.d);
  return true;
}
svg.addEventListener('click', e => { if (moved) { moved = false; return; } activate(e.target); });
svg.addEventListener('keydown', e => { if ((e.key === 'Enter' || e.key === ' ') && activate(e.target)) e.preventDefault(); });
$('crumb').addEventListener('click', e => { const b = e.target.closest('[data-lvl]'); if (b) { closeDrawer(); goTop(); } });
$('eclose').addEventListener('click', closeDrawer);
$('edb').addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
document.querySelectorAll('.etile').forEach(t => t.addEventListener('click', () => { selectMap(t.dataset.m); $('map').scrollIntoView({behavior: 'smooth', block: 'start'}); }));
$('eflows').addEventListener('click', e => { S.flowsAll = !S.flowsAll; e.currentTarget.setAttribute('aria-pressed', String(S.flowsAll)); drawFlows(); });
$('eleg').addEventListener('click', e => {
  const b = e.target.closest('[data-f]'); if (!b) return;
  const f = b.dataset.f; S.off.has(f) ? S.off.delete(f) : S.off.add(f);
  b.setAttribute('aria-pressed', String(!S.off.has(f))); render(true);
});
$('ehud').addEventListener('click', e => {
  const g = e.target.closest('[data-go]'); if (g) { go(g.dataset.go); return; }
  if (e.target.closest('.hh')) { S.hud = !S.hud; hud(); }
});
$('elens').addEventListener('click', e => { const b = e.target.closest('[data-l]'); if (b) lens(b.dataset.l === 'ibm'); });
$('ecanvas').classList.toggle('lens', S.lens);
$('efind').addEventListener('input', e => { S.q = e.target.value.trim(); render(true); });
$('zin').addEventListener('click', () => zoomAt(1.3, S.vb.x + S.vb.w / 2, S.vb.y + S.vb.h / 2));
$('zout').addEventListener('click', () => zoomAt(1 / 1.3, S.vb.x + S.vb.w / 2, S.vb.y + S.vb.h / 2));
$('zlev').addEventListener('click', () => animateTo(S.fit));
function fs() {
  const el = $('map'), on = !(document.fullscreenElement || el.classList.contains('fs'));
  if (on) { if (el.requestFullscreen) el.requestFullscreen().catch(() => el.classList.add('fs')); else el.classList.add('fs'); }
  else { if (document.fullscreenElement) document.exitFullscreen(); el.classList.remove('fs'); }
}
$('efs').addEventListener('click', fs);
document.addEventListener('fullscreenchange', () => { $('efs').setAttribute('aria-pressed', String(!!document.fullscreenElement)); setTimeout(() => render(), 60); });
document.addEventListener('keydown', e => {
  if (e.target.closest && e.target.closest('input,textarea')) { if (e.key === 'Escape') e.target.blur(); return; }
  if (e.key === 'Escape') {
    if (!$('edrawer').hidden) closeDrawer();
    else if (S.dom) goTop();
    else if ($('map').classList.contains('fs')) $('map').classList.remove('fs');
    return;
  }
  if (e.ctrlKey || e.metaKey || e.altKey) return;
  const r = $('map').getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return;
  if (e.key === '+' || e.key === '=') zoomAt(1.3, S.vb.x + S.vb.w / 2, S.vb.y + S.vb.h / 2);
  else if (e.key === '-') zoomAt(1 / 1.3, S.vb.x + S.vb.w / 2, S.vb.y + S.vb.h / 2);
  else if (e.key === '0') animateTo(S.fit);
  else if (e.key === 'f' || e.key === 'F') fs();
});
let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => render(), 120); });
window.addEventListener('hashchange', fromHash);
fromHash();
})();
