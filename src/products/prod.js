(() => {
'use strict';
const D = JSON.parse(document.getElementById('pdata').textContent);
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const LAYER = Object.fromEntries(D.layers.map((l, i) => [l.id, Object.assign({i}, l)]));
const TAGTXT = {ext: 'Outside the product', new: 'New in this release', deprecated: 'Deprecated'};

let P = null, idx = {}, path = [], trace = null, step = 0, query = '';

/* ---------------------------------------------------------------- index */
function indexProduct(p) {
  idx = {};
  const walk = (c, layer, parents) => {
    idx[c.id] = {c, layer, parents};
    c.k.forEach(k => walk(k, layer, parents.concat(c.id)));
  };
  D.layers.forEach(l => p.layers[l.id].forEach(c => walk(c, l.id, [])));
}
const fullPath = id => idx[id] ? idx[id].parents.concat(id) : [];
const topOf = id => fullPath(id)[0];
const countAll = c => c.k.reduce((a, k) => a + 1 + countAll(k), 0);
const srcLinks = keys => keys.filter(k => P.src[k]).map(k => `<li><a href="${esc(P.src[k].u)}" target="_blank" rel="noopener">${esc(P.src[k].t)}</a></li>`).join('');
const matches = (c, q) => !q || (c.n + ' ' + c.s + ' ' + c.d + ' ' + (c.v || '')).toLowerCase().includes(q) || c.k.some(k => matches(k, q));
const selfMatch = (c, q) => q && (c.n + ' ' + c.s + ' ' + c.d + ' ' + (c.v || '')).toLowerCase().includes(q);
function badges(c) {
  let b = '';
  if (c.v) b += `<span class="vb">${esc(c.v)}</span>`;
  if (c.tag) b += `<span class="tg t-${c.tag}">${esc(TAGTXT[c.tag])}</span>`;
  return b;
}

/* ---------------------------------------------------------------- product */
function selectProduct(id, keepHash) {
  P = D.products.find(p => p.id === id) || D.products[0];
  indexProduct(P);
  path = []; trace = null; step = 0;
  document.querySelectorAll('.ptile').forEach(t => t.setAttribute('aria-pressed', String(t.dataset.p === P.id)));
  $('#pfam').textContent = P.family + (P.flagship ? ' · flagship' : '');
  $('#pname').textContent = P.name;
  $('#pver').innerHTML = `<span class="vb big">${esc(P.version)}</span> ${esc(P.versionNote)}`;
  $('#psum').textContent = P.summary;
  $('#pwb').innerHTML = P.wb.length ? 'On the whiteboard: ' + P.wb.map(n => `<a href="index.html#deep-${n}">${esc(D.wb[n] || n)}</a>`).join(', ') : '';
  $('#pwb').hidden = !P.wb.length;
  $('#pfacts').innerHTML = P.facts.map(([k, v, s]) => `<div><dt>${esc(v)}</dt><dd>${esc(k)}${P.src[s] ? ` <a href="${esc(P.src[s].u)}" target="_blank" rel="noopener" title="${esc(P.src[s].t)}">source</a>` : ''}</dd></div>`).join('')
    + `<div><dt>${P.count}</dt><dd>components, ${P.depth} levels deep</dd></div>`;
  $('#pnotes').innerHTML = P.notes.map(n => `<li>${esc(n)}</li>`).join('');
  $('#pnotes').hidden = !P.notes.length;
  $('#trchips').innerHTML = P.traces.length
    ? P.traces.map(t => `<button type="button" class="chip ucp" data-t="${t.id}" aria-pressed="false">${esc(t.n)}</button>`).join('')
    : '<span class="none">No request path drawn for this product yet</span>';
  renderStack(); renderDrill(); renderDeploy(); renderSources(); renderTrace();
  renderRef(); renderRes(); renderSec(); renderInts(); renderOps(); renderFig();
  if (!keepHash) setHash();
}

/* ---------------------------------------------------------------- stack */
function card(c, layer) {
  const n = countAll(c);
  return `<button type="button" class="cc l-${layer}${c.tag ? ' is-' + c.tag : ''}" data-id="${c.id}">
    <span class="cn">${esc(c.n)}</span>${c.v && c.s === c.v ? '' : `<span class="cs">${esc(c.s)}</span>`}
    <span class="cb">${badges(c)}${n ? `<span class="kn">${n} part${n > 1 ? 's' : ''} <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M11 8 6 13l-.7-.7L9.6 8 5.3 3.7 6 3z"/></svg></span>` : ''}</span>
    <span class="tn" aria-hidden="true"></span></button>`;
}
function renderStack() {
  $('#stack').innerHTML = D.layers.map(l => `<section class="lay l-${l.id}" data-l="${l.id}" aria-label="${esc(l.n)}">
    <header class="lh"><span class="li">${LAYER[l.id].i + 1}</span><div><h3>${esc(l.n)}</h3><p>${esc(l.d)}</p></div></header>
    <div class="lc">${P.layers[l.id].map(c => card(c, l.id)).join('')}</div></section>`).join('');
  paintStack();
}
function paintStack() {
  const sel = path[0], q = query;
  const tsteps = trace ? trace.steps.map(s => topOf(s[0])) : [];
  let hits = 0;
  document.querySelectorAll('#stack .cc').forEach(b => {
    const c = idx[b.dataset.id].c;
    const m = matches(c, q);
    if (q && m) hits++;
    b.classList.toggle('dim', (q && !m) || (trace && !tsteps.includes(c.id)));
    b.classList.toggle('hit', !!(q && m));
    b.classList.toggle('sel', c.id === sel);
    const nums = tsteps.map((t, i) => t === c.id ? i + 1 : 0).filter(Boolean);
    const tn = b.querySelector('.tn');
    tn.textContent = nums.join(' · ');
    b.classList.toggle('intrace', nums.length > 0);
    b.classList.toggle('now', !!(trace && tsteps[step] === c.id));
  });
  $('#q').setAttribute('aria-describedby', 'qn');
  let qn = $('#qn');
  if (!qn) { qn = document.createElement('span'); qn.id = 'qn'; qn.className = 'qn'; $('.srch').appendChild(qn); }
  qn.textContent = q ? `${hits} match${hits === 1 ? '' : 'es'}` : '';
}

/* ---------------------------------------------------------------- drill-down */
function renderDrill() {
  const el = $('#drill');
  if (!path.length) {
    const l0 = D.layers.map(l => `<li><span class="li sm l-${l.id}">${LAYER[l.id].i + 1}</span>${esc(l.n)}<span class="ct">${P.layers[l.id].length}</span></li>`).join('');
    el.innerHTML = `<div class="dempty"><p class="k">Drill-down</p><h3>Select any component</h3>
      <p>Each component opens here with what it does, its version and what it is made of. Select a part to go one level deeper; the path at the top takes you back.</p>
      <ul class="lsum">${l0}</ul></div>`;
    return;
  }
  const id = path[path.length - 1], {c, layer} = idx[id];
  const crumbs = [`<button type="button" class="cr" data-up="-1">${esc(P.short)}</button>`, `<span class="cr0">${esc(LAYER[layer].n)}</span>`]
    .concat(path.map((p, i) => i === path.length - 1 ? `<span class="crc" aria-current="true">${esc(idx[p].c.n)}</span>` : `<button type="button" class="cr" data-up="${i}">${esc(idx[p].c.n)}</button>`));
  const q = query;
  const kids = c.k.map(k => {
    const gk = k.k.map(g => `<span class="gk">${esc(g.n)}</span>`).join('');
    return `<button type="button" class="kc${selfMatch(k, q) || (q && matches(k, q)) ? ' hit' : ''}" data-id="${k.id}">
      <span class="cn">${esc(k.n)}</span><span class="cs">${esc(k.s)}</span>
      <span class="kd">${esc(k.d)}</span>
      <span class="cb">${badges(k)}${k.k.length ? `<span class="kn">${countAll(k)} parts ›</span>` : ''}</span>
      ${gk ? `<span class="gks">${gk}</span>` : ''}</button>`;
  }).join('');
  const lvl = path.length;
  el.innerHTML = `<nav class="crumbs" aria-label="Drill-down path">${crumbs.join('<span class="sep">/</span>')}</nav>
    <div class="dhead l-${layer}"><p class="k">Level ${lvl} · ${esc(LAYER[layer].n)}</p>
    <h3>${esc(c.n)}</h3><p class="cs">${esc(c.s)}</p><p class="bd">${badges(c)}</p></div>
    <p class="dd">${esc(c.d)}</p>
    ${c.k.length ? `<h4>Made of <span class="ct">${c.k.length}</span></h4><div class="kids">${kids}</div>` : '<p class="leaf">This is the deepest level drawn for this component.</p>'}
    ${c.src.length ? `<h4>Sources</h4><ul class="dsrc">${srcLinks(c.src)}</ul>` : ''}
    <div class="dnav">${lvl > 1 ? '<button type="button" class="bx ghost sm" data-up="' + (lvl - 2) + '">Up one level</button>' : ''}<button type="button" class="bx ghost sm" data-up="-1">Close</button></div>`;
}
function openPath(p, scroll) {
  path = p;
  paintStack(); renderDrill(); setHash();
  if (scroll && window.matchMedia('(max-width: 1055px)').matches) $('#drill').scrollIntoView({behavior: 'smooth', block: 'start'});
}

/* ---------------------------------------------------------------- traces */
function renderTrace() {
  const bar = $('#trbar');
  document.querySelectorAll('#trchips .chip').forEach(b => b.setAttribute('aria-pressed', String(!!trace && b.dataset.t === trace.id)));
  if (!trace) { bar.hidden = true; bar.innerHTML = ''; paintStack(); return; }
  const [cid, text] = trace.steps[step];
  bar.hidden = false;
  bar.innerHTML = `<div class="trt"><p class="k">${esc(trace.n)} · step ${step + 1} of ${trace.steps.length}</p><p class="tx">${esc(text)}</p></div>
    <ol class="trs">${trace.steps.map((s, i) => `<li><button type="button" data-s="${i}" class="${i === step ? 'on' : i < step ? 'done' : ''}" title="${esc(idx[s[0]].c.n)}">${i + 1}</button></li>`).join('')}</ol>
    <div class="trb"><button type="button" class="bx ghost sm" id="trp"${step ? '' : ' disabled'}>Previous</button><button type="button" class="bx primary sm" id="trn">${step < trace.steps.length - 1 ? 'Next step' : 'Finish'}</button><button type="button" class="bx ghost sm" id="trx">Close</button></div>`;
  path = fullPath(cid);
  paintStack(); renderDrill();
  const b = document.querySelector(`#stack .cc[data-id="${topOf(cid)}"]`);
  if (b) b.scrollIntoView({behavior: 'smooth', block: 'nearest'});
}

/* ---------------------------------------------------------------- deployment */
function renderDeploy() {
  const head = `<thead><tr><th scope="col">Deployment option</th><th scope="col">Status</th>${D.layers.map(l => `<th scope="col" class="lcol"><span class="li sm l-${l.id}">${LAYER[l.id].i + 1}</span>${esc(l.n)}</th>`).join('')}</tr></thead>`;
  const rows = P.deploy.map((d, i) => `<tr data-d="${i}" tabindex="0"><th scope="row"><span class="dn">${esc(d.n)}</span><span class="dk">${esc(kindName(d.kind))}</span></th>
    <td><span class="st st-${d.st}">${esc(D.status[d.st])}</span></td>
    ${D.layers.map(l => { const o = D.owners[d.own[l.id]]; return `<td class="oc" style="--oc:${o.c}" title="${esc(l.n)}: ${esc(o.n)}"><span>${esc(o.n)}</span></td>`; }).join('')}</tr>`).join('');
  $('#dm').innerHTML = head + `<tbody>${rows}</tbody>`;
  showDeploy(0);
}
const kindName = k => ({saas: 'IBM-managed service', managed: 'Managed', 'cust-cloud': 'Customer-managed in a cloud', onprem: 'On premises', z: 'IBM Z and LinuxONE', power: 'IBM Power'}[k] || k);
function showDeploy(i) {
  const d = P.deploy[i];
  document.querySelectorAll('#dm tbody tr').forEach(r => r.classList.toggle('on', r.dataset.d === String(i)));
  const groups = {};
  D.layers.forEach(l => (groups[d.own[l.id]] = groups[d.own[l.id]] || []).push(l.n));
  $('#ddet').innerHTML = `<p class="k">${esc(kindName(d.kind))}</p><h3>${esc(d.n)} <span class="st st-${d.st}">${esc(D.status[d.st])}</span></h3><p>${esc(d.d)}</p>
    <ul class="og">${Object.entries(groups).map(([o, ls]) => `<li><i style="--oc:${D.owners[o].c}"></i><b>${esc(D.owners[o].n)}</b>: ${esc(ls.join(', '))}</li>`).join('')}</ul>
    ${d.src.length ? `<ul class="dsrc">${srcLinks(d.src)}</ul>` : ''}`;
}

/* ---------------------------------------------------------------- sources */
function renderSources() {
  $('#srcl').innerHTML = Object.values(P.src).map(s => `<li><a href="${esc(s.u)}" target="_blank" rel="noopener">${esc(s.t)}</a></li>`).join('');
}


/* ---------------------------------------------------------------- reference architecture */
const LANEC = {users: '#8a3ffc', edge: '#1192e8', ctl: '#a56eff', run: '#0f62fe', state: '#24a148', plat: '#6f6f6f'};
const KINDC = {data: '#0f62fe', ctl: '#8a3ffc', repl: '#007d79', obs: '#8d8d8d'};
const KDASH = {data: '', ctl: '6 4', repl: '9 3 2 3', obs: '2 4'};
const svgEsc = esc;
function wrapText(t, max) {
  const w = String(t).split(' '), out = [''];
  w.forEach(x => { const cur = out[out.length - 1]; if ((cur + ' ' + x).trim().length > max && cur) out.push(x); else out[out.length - 1] = (cur + ' ' + x).trim(); });
  return out;
}
function renderRef() {
  const R = P.ref, lanes = D.lanes.filter(l => R.nodes.some(n => n.lane === l.id));
  const W = 1200, LW = 150, PADR = 12, COLW = (W - LW - PADR) / 6, NW = COLW - 16, NH = 66, LH = 124, TOP = 14;
  const li = Object.fromEntries(lanes.map((l, i) => [l.id, i]));
  const pos = {};
  R.nodes.forEach(n => { pos[n.id] = {x: LW + n.col * COLW + (COLW - NW) / 2, y: TOP + li[n.lane] * LH + (LH - NH) / 2, n}; });
  const H = TOP * 2 + lanes.length * LH;
  // ports: spread connections that leave or enter the same side of a box
  const side = (a, b) => li[a.n.lane] === li[b.n.lane] ? ['b', 'b'] : li[a.n.lane] < li[b.n.lane] ? ['b', 't'] : ['t', 'b'];
  const ports = {};
  const links = R.links.map((l, i) => { const A = pos[l.a], B = pos[l.b], [sa, sb] = side(A, B); return {l, i, A, B, sa, sb}; });
  links.forEach(k => { (ports[k.l.a + k.sa] = ports[k.l.a + k.sa] || []).push([k, 'a']); (ports[k.l.b + k.sb] = ports[k.l.b + k.sb] || []).push([k, 'b']); });
  Object.entries(ports).forEach(([key, arr]) => {
    const vert = /[tb]$/.test(key);
    arr.sort((p, q) => { const o = x => x[1] === 'a' ? x[0].B : x[0].A; return vert ? o(p).x - o(q).x : o(p).y - o(q).y; });
    arr.forEach(([k, end], j) => { const f = arr.length === 1 ? 0.5 : 0.2 + 0.6 * j / (arr.length - 1); k['f' + end] = f; });
  });
  const pt = (P0, s, f) => s === 't' ? [P0.x + NW * f, P0.y] : s === 'b' ? [P0.x + NW * f, P0.y + NH] : s === 'l' ? [P0.x, P0.y + NH * f] : [P0.x + NW, P0.y + NH * f];
  const dirv = s => ({t: [0, -1], b: [0, 1], l: [-1, 0], r: [1, 0]})[s];
  const boxes = Object.values(pos).map(p => [p.x - 4, p.y - 4, p.x + NW + 4, p.y + NH + 4]);
  const placed = [];
  const ov = (r, rs) => rs.reduce((a, q) => a + Math.max(0, Math.min(r[2], q[2]) - Math.max(r[0], q[0])) * Math.max(0, Math.min(r[3], q[3]) - Math.max(r[1], q[1])), 0);
  const bez = (p0, c1, c2, p1, t) => { const u = 1 - t; return [0, 1].map(i => u * u * u * p0[i] + 3 * u * u * t * c1[i] + 3 * u * t * t * c2[i] + t * t * t * p1[i]); };
  let paths = '', labels = '';
  links.forEach(k => {
    const p0 = pt(k.A, k.sa, k.fa), p1 = pt(k.B, k.sb, k.fb), d0 = dirv(k.sa), d1 = dirv(k.sb);
    const dist = k.sa === k.sb ? 30 + Math.min(16, Math.abs(p1[0] - p0[0]) / 40) : Math.max(36, Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * 0.42);
    const c1 = [p0[0] + d0[0] * dist, p0[1] + d0[1] * dist], c2 = [p1[0] + d1[0] * dist, p1[1] + d1[1] * dist];
    const d = `M${p0[0].toFixed(1)},${p0[1].toFixed(1)} C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p1[0].toFixed(1)},${p1[1].toFixed(1)}`;
    const kd = k.l.k, num = k.i + 1, txt = `${num}  ${k.l.t}`, tw = txt.length * 5.9 + 14;
    let best = null;
    search: for (const dy of [0, 12, -12, 22, -22]) for (const t of [.5, .42, .58, .34, .66, .26, .74, .18, .82, .12, .88]) {
      const c = bez(p0, c1, c2, p1, t), m = [c[0], c[1] + dy], r = [m[0] - tw / 2, m[1] - 10, m[0] + tw / 2, m[1] + 10];
      const sc = ov(r, placed) * 3 + ov(r, boxes) * 4 + Math.abs(t - .5) * 40 + Math.abs(dy) * 3;
      if (!best || sc < best.sc) best = {sc, m, r};
      if (sc < 12) break search;
    }
    const lp = best.m; placed.push(best.r);
    const ttl = `${num}. ${pos[k.l.a].n.n} to ${pos[k.l.b].n.n}: ${k.l.t} (${D.kinds[kd]})`;
    paths += `<g class="rl k-${kd}" data-i="${k.i}" data-a="${k.l.a}" data-b="${k.l.b}"><title>${svgEsc(ttl)}</title><path class="hl" d="${d}"/><path class="ln" d="${d}" stroke="${KINDC[kd]}" stroke-dasharray="${KDASH[kd]}" marker-end="url(#ar-${kd})"/></g>`;
    labels += `<g class="rlb k-${kd}" data-i="${k.i}" data-a="${k.l.a}" data-b="${k.l.b}" transform="translate(${lp[0].toFixed(1)},${lp[1].toFixed(1)})"><rect x="${(-tw / 2).toFixed(1)}" y="-9" width="${tw.toFixed(1)}" height="18" rx="9"/><text y="3.5" text-anchor="middle"><tspan class="nm">${num}</tspan> ${svgEsc(k.l.t)}</text><title>${svgEsc(ttl)}</title></g>`;
  });
  const laneBg = lanes.map((l, i) => `<g class="lane"><rect x="0" y="${TOP + i * LH}" width="${W}" height="${LH}" fill="${i % 2 ? '#f7f9fc' : '#fff'}"/><rect x="0" y="${TOP + i * LH}" width="4" height="${LH}" fill="${LANEC[l.id]}"/>
    ${wrapText(l.n, 20).map((t, j, a) => `<text class="lt" x="16" y="${TOP + i * LH + LH / 2 - (a.length - 1) * 8 + j * 16 + 4}">${svgEsc(t)}</text>`).join('')}</g>`).join('')
    + `<line x1="${LW - 8}" y1="${TOP}" x2="${LW - 8}" y2="${H - TOP}" stroke="#e0e0e0"/>`;
  const nodes = Object.values(pos).map(p => {
    const n = p.n, nl = wrapText(n.n, 20), sl = n.s ? wrapText(n.s, 27) : [];
    const ty = p.y + NH / 2 + 2 - ((nl.length + sl.length) - 1) * 7;
    return `<g class="rn${n.ref ? ' go' : ''}" data-n="${n.id}"${n.ref ? ` data-ref="${n.ref}" tabindex="0" role="button" aria-label="${svgEsc(n.n)}: open in the architecture stack"` : ''}>
      <rect class="nb" x="${p.x}" y="${p.y}" width="${NW}" height="${NH}" rx="2"/><rect x="${p.x}" y="${p.y}" width="${NW}" height="3" fill="${LANEC[n.lane]}"/>
      ${nl.map((t, j) => `<text class="nn" x="${p.x + NW / 2}" y="${ty + j * 14 + 4}" text-anchor="middle">${svgEsc(t)}</text>`).join('')}
      ${sl.map((t, j) => `<text class="ns" x="${p.x + NW / 2}" y="${ty + (nl.length + j) * 14 + 3}" text-anchor="middle">${svgEsc(t)}</text>`).join('')}
      ${n.ref ? `<path class="ng" d="M${p.x + NW - 13},${p.y + 9} l4,4 -4,4" />` : ''}</g>`;
  }).join('');
  const defs = Object.keys(KINDC).map(k => `<marker id="ar-${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${KINDC[k]}"/></marker>`).join('');
  $('#refsvg').innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Reference architecture of ${svgEsc(P.name)}"><defs>${defs}</defs>${laneBg}<g class="rls">${paths}</g>${nodes}<g class="rlbs">${labels}</g></svg>`;
  $('#planes').innerHTML = P.planes.map(([n, t], i) => `<div class="plane pl-${i}"><p class="k">${esc(n)}</p><p>${esc(t)}</p></div>`).join('');
  $('#flows').innerHTML = `<thead><tr><th>#</th><th>From</th><th>To</th><th>What travels</th><th>Kind</th></tr></thead><tbody>${R.links.map((l, i) => `<tr data-i="${i}"><td class="fn">${i + 1}</td><td>${esc(pos[l.a].n.n)}</td><td>${esc(pos[l.b].n.n)}</td><td>${esc(l.t)}</td><td><span class="kd k-${l.k}"><i></i>${esc(D.kinds[l.k])}</span></td></tr>`).join('')}</tbody>`;
  $('#decs').innerHTML = P.dec.map(([q, r, w], i) => `<div class="dec"><p class="dq"><span>ADR ${String(i + 1).padStart(2, '0')}</span>${esc(q)}</p><p class="dr">${esc(r)}</p><p class="dw">${esc(w)}</p></div>`).join('');
}
function focusRef(nid, li) {
  const svg = $('#refsvg svg'); if (!svg) return;
  const on = nid != null || li != null;
  svg.classList.toggle('focus', on);
  svg.querySelectorAll('.rl,.rlb').forEach(g => g.classList.toggle('on', li != null ? g.dataset.i === String(li) : nid != null && (g.dataset.a === nid || g.dataset.b === nid)));
  const conn = new Set();
  if (nid != null) { conn.add(nid); svg.querySelectorAll('.rl').forEach(g => { if (g.dataset.a === nid || g.dataset.b === nid) { conn.add(g.dataset.a); conn.add(g.dataset.b); } }); }
  if (li != null) { const l = P.ref.links[li]; conn.add(l.a); conn.add(l.b); }
  svg.querySelectorAll('.rn').forEach(g => g.classList.toggle('on', conn.has(g.dataset.n)));
  document.querySelectorAll('#flows tbody tr').forEach(r => r.classList.toggle('on', li != null ? r.dataset.i === String(li) : nid != null && [P.ref.links[+r.dataset.i].a, P.ref.links[+r.dataset.i].b].includes(nid)));
}
function openFromRef(ref) {
  showTab('tab-stack');
  openPath(fullPath(ref));
  const b = document.querySelector(`#stack .cc[data-id="${topOf(ref)}"]`);
  if (b) b.scrollIntoView({behavior: 'smooth', block: 'center'});
}

/* ---------------------------------------------------------------- overview illustration */
// Redraws IBM's own overview figure for a product (P.fig): zones side by side, people, nested
// frames and boxes, hardware underneath. Each part is numbered and explained in the list below.
const PERSON = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14.5"/><circle class="h" cx="16" cy="12.5" r="4.2"/><path class="h" d="M8.8 24.2c1.2-3.8 4-5.6 7.2-5.6s6 1.8 7.2 5.6"/></svg>';
let figList = [], figSel = null;
function renderFig() {
  const F = P.fig, tab = $('#tab-fig');
  tab.hidden = !F;
  if (!F) { if (tab.getAttribute('aria-selected') === 'true') showTab('tab-ref'); $('#fig').innerHTML = ''; return; }
  figList = []; figSel = null;
  const num = x => { if (x.tone === 'more') return ''; figList.push(x); x.no = figList.length; return `<span class="fno" aria-hidden="true">${x.no}</span>`; };
  const chips = x => x.chips.length ? `<span class="fchips">${x.chips.map(c => `<span>${esc(c)}</span>`).join('')}</span>` : '';
  const btn = (x, cls, inner) => `<div class="${cls}" style="--w:${x.w || 1}" data-f="${x.id}" role="button" tabindex="0" aria-label="${esc(x.n)}: what it does">${inner}</div>`;
  const actor = x => btn(x, 'fa', `${num(x)}<span class="fai">${PERSON}</span><b>${esc(x.n)}</b><span>${esc(x.s)}</span>`);
  const row = r => `<div class="frow">${r.map(item).join('')}</div>`;
  function item(x) {
    if (x.t === 'actor') return actor(x);
    if (x.t === 'group') {
      const n = num(x);
      return `<div class="fg t-${x.tone}" style="--w:${x.w || 1}" data-f="${x.id}"><div class="fgh" role="button" tabindex="0" aria-label="${esc(x.n)}: what it does">${n}${esc(x.n)}</div>${x.rows.map(row).join('')}</div>`;
    }
    if (x.tone === 'more') return `<div class="fb t-more" style="--w:${x.w}" aria-hidden="true">${esc(x.n)}</div>`;
    return btn(x, `fb t-${x.tone}`, `${num(x)}<span class="fbn">${esc(x.n)}</span>${chips(x)}`);
  }
  const zones = F.zones.map(z => `<section class="fz z-${z.tone}" style="--w:${z.w}" aria-label="${esc(z.n)}">
    <div class="fzb"></div><h4 class="fzh">${esc(z.n)}</h4>
    <div class="fzbody"><div class="fzmain">${z.actor ? `<div class="fzact">${actor(z.actor)}</div>` : ''}${z.rows.map(row).join('')}</div>${z.aside ? `<div class="fzaside">${actor(z.aside)}</div>` : ''}</div>
    ${z.base.length ? `<div class="fzbase${z.aside ? ' wa' : ''}">${z.base.map(item).join('')}</div>` : ''}</section>`).join('');
  $('#fig').innerHTML = `<p class="figt">${esc(F.title)}</p><div class="figin">${zones}</div>`;
  $('#figcap').textContent = F.caption;
  $('#figparts').innerHTML = figList.map(x => {
    const c = x.ref && idx[x.ref] ? idx[x.ref].c : null;
    return `<li class="fpc" data-f="${x.id}"><p class="fph"><span class="fno">${x.no}</span><span>${esc(x.n)}${x.s ? `<em>${esc(x.s)}</em>` : ''}</span></p>
      <p>${esc(x.d)}</p>${x.chips.length ? `<ul class="fpch">${x.chips.map(t => `<li>${esc(t)}</li>`).join('')}</ul>` : ''}
      <p class="fpf">${c ? `<button type="button" class="fgo" data-ref="${x.ref}">Open ${esc(c.n)} in the architecture stack <span aria-hidden="true">→</span></button>` : ''}
      ${x.src.some(k => P.src[k]) ? `<span class="fps">Sources ${x.src.filter(k => P.src[k]).map(k => `<a href="${esc(P.src[k].u)}" target="_blank" rel="noopener" title="${esc(P.src[k].t)}">${Object.keys(P.src).indexOf(k) + 1}</a>`).join(' ')}</span>` : ''}</p></li>`;
  }).join('');
}
function selectFig(id, scroll) {
  figSel = figSel === id ? null : id;
  document.querySelectorAll('#fig [data-f], #figparts [data-f]').forEach(e => e.classList.toggle('on', e.dataset.f === figSel));
  $('#fig').classList.toggle('focus', !!figSel);
  if (figSel && scroll) { const c = document.querySelector(`#figparts [data-f="${figSel}"]`); if (c) c.scrollIntoView({behavior: 'smooth', block: 'nearest'}); }
}

/* ---------------------------------------------------------------- resilience, security, interfaces, operations */
function renderRes() {
  $('#topo').innerHTML = P.topo.map(t => `<article class="topo"><header><p class="k">${esc(t.use)}</p><h4>${esc(t.n)}</h4>
    <dl class="rr"><div><dt>RTO</dt><dd>${esc(t.rto)}</dd></div><div><dt>RPO</dt><dd>${esc(t.rpo)}</dd></div></dl></header>
    <div class="sites">${t.sites.map((s, i) => `${i ? `<div class="slink"><span>${esc(t.link)}</span></div>` : ''}<div class="site"><p class="sn">${esc(s.n)}</p><ul>${s.items.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>`).join('')}</div>
    ${t.sites.length === 1 ? `<p class="slink1">${esc(t.link)}</p>` : ''}
    <p class="td">${esc(t.d)}</p>${t.src.length ? `<ul class="dsrc">${srcLinks(t.src)}</ul>` : ''}</article>`).join('');
  $('#ha').innerHTML = `<thead><tr><th>Component</th><th>High availability</th><th>Backup and restore</th><th>Disaster recovery</th></tr></thead><tbody>${P.ha.map(r => `<tr><th scope="row">${esc(r[0])}</th><td>${esc(r[1])}</td><td>${esc(r[2])}</td><td>${esc(r[3])}</td></tr>`).join('')}</tbody>`;
}
function renderSec() {
  const by = {};
  P.sec.forEach(([d, t, s]) => (by[d] = by[d] || []).push([t, s]));
  $('#sec').innerHTML = D.secd.filter(d => by[d]).map((d, i) => `<section class="secd sd-${D.secd.indexOf(d)}"><h4><span>${String(D.secd.indexOf(d) + 1).padStart(2, '0')}</span>${esc(d)}</h4><ul>${by[d].map(([t, s]) => `<li>${esc(t)}${s && P.src[s] ? ` <a href="${esc(P.src[s].u)}" target="_blank" rel="noopener" title="${esc(P.src[s].t)}">source</a>` : ''}</li>`).join('')}</ul></section>`).join('');
}
const DIRT = {in: 'Inbound', out: 'Outbound', both: 'Both ways'};
function renderInts() {
  $('#ints').innerHTML = `<thead><tr><th>Direction</th><th>Counterpart</th><th>Protocol and format</th><th>Authentication</th><th>Purpose</th></tr></thead><tbody>${P.ints.map(r => `<tr><td><span class="dir d-${r[0]}">${esc(DIRT[r[0]])}</span></td><th scope="row">${esc(r[1])}</th><td class="mono">${esc(r[2])}</td><td>${esc(r[3])}</td><td>${esc(r[4])}</td></tr>`).join('')}</tbody>`;
}
function renderOps() {
  $('#ops').innerHTML = P.ops.map(([t, x]) => `<div class="opc"><p class="k">${esc(t)}</p><p>${esc(x)}</p></div>`).join('');
}

/* ---------------------------------------------------------------- hash */
function setHash() {
  const h = '#' + [P.id].concat(path).join('/');
  if (location.hash !== h) history.replaceState(null, '', h);
}
function fromHash() {
  const parts = decodeURIComponent(location.hash.slice(1)).split('/').filter(Boolean);
  const p = D.products.find(x => x.id === parts[0]) || D.products.find(x => x.flagship) || D.products[0];
  selectProduct(p.id, true);
  const last = parts.slice(1).filter(id => idx[id]).pop();
  if (last) { showTab('tab-stack'); openPath(fullPath(last)); } else { showTab(P.fig ? 'tab-fig' : 'tab-ref'); setHash(); }
}

/* ---------------------------------------------------------------- events */
document.querySelectorAll('.ptiles').forEach(g => g.addEventListener('click', e => { const t = e.target.closest('.ptile'); if (t) { const wasRef = $('#tab-ref').getAttribute('aria-selected') === 'true'; selectProduct(t.dataset.p); if (P.fig && wasRef) showTab('tab-fig'); $('#product').scrollIntoView({behavior: 'smooth'}); } }));
$('#stack').addEventListener('click', e => {
  const b = e.target.closest('.cc'); if (!b) return;
  if (trace) { trace = null; renderTrace(); }
  openPath(path[0] === b.dataset.id && path.length === 1 ? [] : [b.dataset.id], true);
});
$('#drill').addEventListener('click', e => {
  const k = e.target.closest('.kc');
  if (k) { openPath(path.concat(k.dataset.id)); return; }
  const u = e.target.closest('[data-up]');
  if (u) { const n = +u.dataset.up; openPath(n < 0 ? [] : path.slice(0, n + 1)); }
});
$('#q').addEventListener('input', e => { query = e.target.value.trim().toLowerCase(); paintStack(); if (path.length) renderDrill(); });
$('#trchips').addEventListener('click', e => {
  const b = e.target.closest('.chip'); if (!b) return;
  const t = P.traces.find(x => x.id === b.dataset.t);
  trace = trace && trace.id === t.id ? null : t; step = 0;
  if (trace) showTab('tab-stack');
  if (!trace) path = [];
  renderTrace(); if (!trace) renderDrill();
});
$('#trbar').addEventListener('click', e => {
  if (e.target.closest('#trx') || (e.target.closest('#trn') && step === trace.steps.length - 1)) { trace = null; path = []; renderTrace(); renderDrill(); setHash(); return; }
  if (e.target.closest('#trn')) { step++; renderTrace(); return; }
  if (e.target.closest('#trp')) { step = Math.max(0, step - 1); renderTrace(); return; }
  const s = e.target.closest('[data-s]'); if (s) { step = +s.dataset.s; renderTrace(); }
});
$('#dm').addEventListener('click', e => { const r = e.target.closest('tr[data-d]'); if (r) showDeploy(+r.dataset.d); });
$('#dm').addEventListener('keydown', e => { const r = e.target.closest('tr[data-d]'); if (r && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); showDeploy(+r.dataset.d); } });
const tabs = [...document.querySelectorAll('#product [role=tab]')].map(b => [b.id, b.getAttribute('aria-controls')]);
function showTab(t) { tabs.forEach(([t2, v2]) => { $('#' + t2).setAttribute('aria-selected', String(t2 === t)); $('#' + v2).hidden = t2 !== t; }); }
tabs.forEach(([t]) => $('#' + t).addEventListener('click', () => showTab(t)));
$('#tabbar').addEventListener('keydown', e => {
  const vis = tabs.filter(([t]) => !$('#' + t).hidden), i = vis.findIndex(([t]) => t === e.target.id); if (i < 0) return;
  const j = e.key === 'ArrowRight' ? (i + 1) % vis.length : e.key === 'ArrowLeft' ? (i + vis.length - 1) % vis.length : -1;
  if (j >= 0) { e.preventDefault(); showTab(vis[j][0]); $('#' + vis[j][0]).focus(); }
});
const svgHost = $('#refsvg');
svgHost.addEventListener('mouseover', e => { const n = e.target.closest('.rn'), l = e.target.closest('.rl,.rlb'); if (n) focusRef(n.dataset.n); else if (l) focusRef(null, +l.dataset.i); });
svgHost.addEventListener('mouseleave', () => focusRef());
svgHost.addEventListener('click', e => { const n = e.target.closest('.rn.go'); if (n) openFromRef(n.dataset.ref); });
svgHost.addEventListener('keydown', e => { const n = e.target.closest('.rn.go'); if (n && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); openFromRef(n.dataset.ref); } });
svgHost.addEventListener('focusin', e => { const n = e.target.closest('.rn'); if (n) focusRef(n.dataset.n); });
$('#flows').addEventListener('mouseover', e => { const r = e.target.closest('tr[data-i]'); if (r) focusRef(null, +r.dataset.i); });
$('#flows').addEventListener('mouseleave', () => focusRef());
document.addEventListener('keydown', e => {
  if (e.target.matches('input, select, textarea')) return;
  if (e.key === 'Escape') { if (trace) { trace = null; renderTrace(); } openPath([]); }
  if (trace && e.key === 'ArrowRight' && step < trace.steps.length - 1) { step++; renderTrace(); }
  if (trace && e.key === 'ArrowLeft' && step > 0) { step--; renderTrace(); }
});
const figHost = $('#fig');
figHost.addEventListener('click', e => { const f = e.target.closest('[role=button]'); if (f) selectFig(f.closest('[data-f]').dataset.f, true); });
figHost.addEventListener('keydown', e => { const f = e.target.closest('[role=button]'); if (f && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); selectFig(f.closest('[data-f]').dataset.f, true); } });
$('#figparts').addEventListener('click', e => {
  const g = e.target.closest('.fgo'); if (g) { openFromRef(g.dataset.ref); return; }
  if (e.target.closest('a')) return;
  const c = e.target.closest('.fpc'); if (c) selectFig(c.dataset.f);
});
window.addEventListener('hashchange', fromHash);
fromHash();
})();
