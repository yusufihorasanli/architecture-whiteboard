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
  $('#psel').value = P.id;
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
  if (!keepHash) setHash();
}

/* ---------------------------------------------------------------- stack */
function card(c, layer) {
  const n = countAll(c);
  return `<button type="button" class="cc l-${layer}${c.tag ? ' is-' + c.tag : ''}" data-id="${c.id}">
    <span class="cn">${esc(c.n)}</span><span class="cs">${esc(c.s)}</span>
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
  if (last) openPath(fullPath(last)); else setHash();
}

/* ---------------------------------------------------------------- events */
$('#ptiles').addEventListener('click', e => { const t = e.target.closest('.ptile'); if (t) { selectProduct(t.dataset.p); $('#product').scrollIntoView({behavior: 'smooth'}); } });
$('#psel').addEventListener('change', e => selectProduct(e.target.value));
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
const tabs = [['tab-stack', 'v-stack'], ['tab-deploy', 'v-deploy'], ['tab-src', 'v-src']];
tabs.forEach(([t, v]) => $('#' + t).addEventListener('click', () => tabs.forEach(([t2, v2]) => { $('#' + t2).setAttribute('aria-selected', String(t2 === t)); $('#' + v2).hidden = v2 !== v; })));
document.addEventListener('keydown', e => {
  if (e.target.matches('input, select, textarea')) return;
  if (e.key === 'Escape') { if (trace) { trace = null; renderTrace(); } openPath([]); }
  if (trace && e.key === 'ArrowRight' && step < trace.steps.length - 1) { step++; renderTrace(); }
  if (trace && e.key === 'ArrowLeft' && step > 0) { step--; renderTrace(); }
});
window.addEventListener('hashchange', fromHash);
fromHash();
})();
