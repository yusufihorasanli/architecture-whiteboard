/* IBM & Ecosystem: enterprise maps as a plain page that scrolls, with every word readable at its own size.
   Level 1: the business applications in short, then the technology stack area by area, each component with
   its vendor product and what it is used for.
   Level 2: one domain, its systems as cards, where its data comes from and goes to, and where IBM fits.
   Level 3: the details panel for a system or an IBM fit. Hash: #m=<map>[/<domain>[/<system or fit key>]]. */
(() => {
'use strict';
const D = JSON.parse(document.getElementById('edata').textContent);
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

const BIZ = ['channels', 'commercial', 'operations', 'assets', 'customer', 'corporate'];
const ROWS = [
  {t: 'Business applications', d: 'Kept short, for context: open an area for its details', ids: BIZ, cls: 'six biz'},
  {t: 'Connect', d: 'Integration, APIs, messaging and events', ids: ['integration', 'events'], cls: 'two'},
  {t: 'Data and AI', d: 'Where data is stored, moved and used', ids: ['data', 'analytics'], cls: 'two'},
  {t: 'Build and host', d: 'Clouds, data centres, networks and engineering', ids: ['cloud', 'devops'], cls: 'two'},
  {t: 'Operate and protect', d: 'Monitoring, service, cost and security', ids: ['itops', 'security'], cls: 'two'},
];
const PLAY = {complement: 'Works alongside', replace: 'Could replace', extend: 'Extends what they run', new: 'New capability'};
const PLAYWITH = {complement: 'Works alongside', replace: 'Would replace or consolidate', extend: 'Builds on', new: 'Connects to'};
const KIND = {ibm: 'IBM', vendor: 'Other vendor', inhouse: 'In-house'};
const VAGUE = /^(not named|not known|not public|unknown|vendor \(to confirm\))$/i;
const S = {map: null, dom: null, sel: null, off: new Set(), q: ''};
let M, SYS, DOM, FITS;

function setMap(id) {
  M = D.maps.find(m => m.id === id) || D.maps[0];
  SYS = {}; DOM = {}; FITS = {};
  M.domains.forEach(d => { DOM[d.id] = d; d.systems.forEach(s => { SYS[s.id] = Object.assign(s, {dom: d.id}); }); });
  M.ibm_fit.forEach(f => { f.key = 'fit:' + f.product + ':' + f.domain; FITS[f.key] = f; });
  S.map = M.id;
}
const node = k => SYS[k] || FITS[k];
const pname = p => (D.prods[p] || {}).short || p;
const vend = n => VAGUE.test(String(n.vendor).trim()) ? 'Vendor not public' : n.vendor;
// the headline is the vendor product where one is named; underneath, what it does or who makes it
function lines(n) {
  if (n.product) return [n.product, n.product.toLowerCase().includes(n.name.toLowerCase()) ? '' : n.name];
  const v = String(n.vendor).trim(), first = v.split(/[ (/,;]/)[0].toLowerCase();
  if (VAGUE.test(v)) return [n.name, 'Vendor not public'];
  if (first.length > 2 && n.name.toLowerCase().includes(first) && !/[(;,]/.test(v) && v.split(' ').length < 3) return [n.name, ''];
  return [n.name, v];
}
function hidden(k) {
  const n = node(k); if (!n) return false;
  if (n.key) { if (S.off.has('fit')) return true; }
  else if (S.off.has(n.kind) || (n.status === 'inferred' && S.off.has('inferred'))) return true;
  if (S.q) {
    const t = n.key ? D.prods[n.product].name + ' ' + n.where : [n.name, n.vendor, n.product || '', n.role, n.used || ''].join(' ');
    if (!t.toLowerCase().includes(S.q.toLowerCase())) return true;
  }
  return false;
}
const related = k => {
  const r = new Set([k]);
  M.flows.forEach(f => { if (f.from === k) r.add(f.to); if (f.to === k) r.add(f.from); });
  M.ibm_fit.forEach(f => { if (f.key === k) f.connects.forEach(c => r.add(c)); if (f.connects.includes(k)) r.add(f.key); });
  return r;
};

// ------------------------------------------------------------------ level 1: the enterprise
function row(k) {
  const n = node(k), dim = hidden(k) ? ' dim' : '';
  if (n.key) {
    const eng = n.stage === 'engagement';
    return `<li><button type="button" class="srow fit${eng ? ' eng' : ''}${dim}" data-k="${esc(k)}"><span class="nm">${esc(D.prods[n.product].name)}</span><span class="sub">${eng ? 'IBM engagement under way' : PLAY[n.play] || 'Where IBM fits'}</span><span class="tgs"><span class="tg fitg">${eng ? 'Active engagement' : 'Suggested'}</span></span></button></li>`;
  }
  const [a, b] = lines(n), inf = n.status === 'inferred';
  if (BIZ.includes(n.dom)) {
    return `<li><button type="button" class="srow biz k-${n.kind}${inf ? ' inf' : ''}${dim}" data-k="${esc(k)}"><span class="nm">${esc(a)}</span>`
      + (n.kind === 'ibm' ? '<span class="tgs"><span class="tg ibmg">IBM</span></span>' : '') + '</button></li>';
  }
  return `<li><button type="button" class="srow tech k-${n.kind}${inf ? ' inf' : ''}${dim}" data-k="${esc(k)}">`
    + `<span class="nm">${esc(a)}</span>${b ? `<span class="sub">${esc(b)}</span>` : ''}`
    + (n.used ? `<span class="use"><b>Used for</b> ${esc(n.used)}</span>` : '')
    + `<span class="tgs">${n.kind === 'ibm' ? '<span class="tg ibmg">IBM</span>' : n.kind === 'inhouse' ? '<span class="tg ihg">In-house</span>' : ''}${n.acct ? '<span class="tg acg">Account team</span>' : ''}${n.jobs ? '<span class="tg jbg">Job postings</span>' : ''}${inf ? '<span class="tg infg">To confirm</span>' : ''}</span></button></li>`;
}
function domCard(id) {
  const d = DOM[id], fits = M.ibm_fit.filter(f => f.domain === id);
  const ibm = d.systems.filter(s => s.kind === 'ibm').length, c = d.systems.filter(s => s.status === 'confirmed').length;
  const j = d.systems.filter(s => s.jobs).length;
  return `<section class="dom" data-d="${id}" aria-label="${esc(d.name)}"><header><button type="button" class="dh" data-open="${id}"><span class="dn">${esc(d.name)}</span>`
    + `<span class="dm">${d.systems.length} ${BIZ.includes(id) ? 'systems' : 'components'}${j ? ` · ${j} in job postings` : ` · ${c} confirmed`} <span class="dgo">· Open ›</span></span></button>`
    + `<span class="pills">${ibm ? `<span class="pill ibmp">IBM ${ibm}</span>` : ''}${fits.length ? `<span class="pill fitp">+${fits.length}</span>` : ''}</span></header>`
    + `<ul class="sys">${d.systems.map(s => row(s.id)).join('')}${fits.map(f => row(f.key)).join('')}</ul></section>`;
}
function drawTop() {
  return ROWS.map(r => `<div class="tier ${r.cls}"><div class="tl"><b>${esc(r.t)}</b><span>${esc(r.d)}</span></div><div class="tdoms">${r.ids.map(domCard).join('')}</div></div>`).join('');
}

// ------------------------------------------------------------------ level 2: one domain
function card(s) {
  const [a, b] = lines(s), inf = s.status === 'inferred', fl = M.flows.filter(f => f.from === s.id || f.to === s.id).length;
  return `<li><button type="button" class="scard k-${s.kind}${inf ? ' inf' : ''}${hidden(s.id) ? ' dim' : ''}" data-k="${esc(s.id)}">`
    + `<span class="tgs">${s.kind === 'ibm' ? '<span class="tg ibmg">IBM</span>' : `<span class="tg ${s.kind === 'inhouse' ? 'ihg' : ''}">${KIND[s.kind]}</span>`}<span class="tg ${inf ? 'infg' : 'cfg'}">${inf ? 'Inferred, to confirm' : 'Confirmed'}</span>${s.acct ? '<span class="tg acg">Account team</span>' : ''}${s.jobs ? '<span class="tg jbg">Job postings</span>' : ''}</span>`
    + `<span class="nm">${esc(a)}</span>${b ? `<span class="sub">${esc(b)}</span>` : ''}<span class="role">${esc(s.role)}</span>`
    + (s.used ? `<span class="use"><b>Used for</b> ${esc(s.used)}</span>` : '')
    + `<span class="more">${fl ? fl + ' data flow' + (fl > 1 ? 's' : '') + ' · ' : ''}Details ›</span></button></li>`;
}
function flowList(fs, side) {
  if (!fs.length) return '<p class="none">None recorded.</p>';
  return `<ul class="flist">${fs.map(f => {
    const o = SYS[side === 'in' ? f.from : f.to], me = SYS[side === 'in' ? f.to : f.from];
    return `<li><button type="button" class="flink" data-k="${esc(o.id)}"><span class="fo">${esc(lines(o)[0])}</span><span class="fd">${esc(DOM[o.dom].name)}</span></button>`
      + `<span class="fl">${esc(f.label)} <span class="fme">${side === 'in' ? 'into' : 'from'} ${esc(lines(me)[0])}</span>${f.status === 'inferred' ? ' <span class="tg infg">Inferred</span>' : ''}</span></li>`;
  }).join('')}</ul>`;
}
function drawDomain(id) {
  const d = DOM[id], mine = new Set(d.systems.map(s => s.id)), fits = M.ibm_fit.filter(f => f.domain === id);
  const fin = M.flows.filter(f => mine.has(f.to) && !mine.has(f.from)), fout = M.flows.filter(f => mine.has(f.from) && !mine.has(f.to));
  const inside = M.flows.filter(f => mine.has(f.from) && mine.has(f.to));
  return `<div class="dview"><div class="dvh"><button type="button" class="back" data-top="1">‹ Whole enterprise</button><h3>${esc(d.name)}</h3>`
    + `<p>${d.systems.length} ${BIZ.includes(id) ? 'systems' : 'components'}, ${d.systems.filter(s => s.status === 'confirmed').length} confirmed from a public source, ${d.systems.filter(s => s.jobs).length} seen in job postings. Select one for its details.</p></div>`
    + `<ul class="cards">${d.systems.map(card).join('')}</ul>`
    + (fits.length ? `<h4 class="vh">Where IBM fits in this domain</h4><ul class="cards fits">${fits.map(f => `<li><button type="button" class="scard fitc${hidden(f.key) ? ' dim' : ''}" data-k="${esc(f.key)}"><span class="tgs"><span class="tg fitg">${f.stage === 'engagement' ? 'Active engagement' : 'Suggested'}</span><span class="tg">${esc(D.prods[f.product].family)}</span></span><span class="tg pl-${f.play}">${esc(PLAY[f.play] || '')}</span><span class="nm">${esc(D.prods[f.product].name)}</span><span class="role">${esc(f.where)}</span>${f.why ? `<span class="use"><b>Why</b> ${esc(f.why)}</span>` : ''}${f.connects.length ? `<span class="with">${esc(PLAYWITH[f.play] || 'Works with')}: ${f.connects.map(c => esc(lines(SYS[c])[0])).join(', ')}</span>` : ''}<span class="more">Details ›</span></button></li>`).join('')}</ul>` : '')
    + `<div class="flows"><div><h4 class="vh">Data comes from</h4>${flowList(fin, 'in')}</div><div><h4 class="vh">Data goes to</h4>${flowList(fout, 'out')}</div></div>`
    + (inside.length ? `<h4 class="vh">Inside this domain</h4><ul class="flist one">${inside.map(f => `<li><span class="fo">${esc(lines(SYS[f.from])[0])} → ${esc(lines(SYS[f.to])[0])}</span><span class="fl">${esc(f.label)}${f.status === 'inferred' ? ' <span class="tg infg">Inferred</span>' : ''}</span></li>`).join('')}</ul>` : '')
    + '</div>';
}

// ------------------------------------------------------------------ level 3: the details panel
function linkSys(k) {
  const n = node(k); if (!n) return '';
  return `<button type="button" class="elink" data-go="${esc(k)}">${esc(n.key ? D.prods[n.product].name : lines(n)[0])}</button>`;
}
function openDrawer(k) {
  const n = node(k); if (!n) return closeDrawer();
  S.sel = k;
  let h;
  if (n.key) {
    const pr = D.prods[n.product];
    h = `<p class="eyebrow">Where IBM fits · ${esc(DOM[n.domain].name)}</p><h2>${esc(pr.name)}</h2>`
      + `<p class="etags"><span class="etag fit">${n.stage === 'engagement' ? 'Active engagement, under way' : 'Suggested, for discussion'}</span><span class="etag pl-${n.play}">${esc(PLAY[n.play] || '')}</span><span class="etag">${esc(pr.family)}</span></p>`
      + `<h4>What it would add here</h4><p>${esc(n.where)}</p>`
      + (n.why ? `<h4>Why</h4><p>${esc(n.why)}</p>` : '')
      + (n.connects.length ? `<h4>${esc(PLAYWITH[n.play] || 'Works with')}</h4><div class="elinks">${n.connects.map(linkSys).join('')}</div>` : '')
      + (n.src && n.src.length ? `<h4>IBM sources</h4><ul class="esrc">${n.src.map(u => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(u.replace(/^https:\/\//, '').replace(/[?#].*$/, '').slice(0, 90))}</a></li>`).join('')}</ul>` : '')
      + `<h4>The product</h4><p>${esc(pr.summary)}</p><p><a href="products.html#${esc(n.product)}">Open the ${esc(pr.short)} product architecture ›</a></p>`;
  } else {
    const fl = M.flows.filter(f => f.from === k || f.to === k), fits = M.ibm_fit.filter(f => f.connects.includes(k)), inf = n.status === 'inferred';
    h = `<p class="eyebrow">${esc(DOM[n.dom].name)}</p><h2>${esc(lines(n)[0])}</h2>`
      + `<p class="etags"><span class="etag k-${n.kind}">${n.kind === 'ibm' ? 'IBM product' : KIND[n.kind]}</span>${n.acct ? '<span class="etag acct">Confirmed by the account team</span>' : `<span class="etag ${inf ? 'inf' : 'conf'}">${inf ? 'Inferred, to confirm in discovery' : 'Confirmed from a public source'}</span>`}${n.jobs ? '<span class="etag jobs">Seen in its job postings</span>' : ''}</p>`
      + `<dl class="edl"><dt>What it is</dt><dd>${esc(n.name)}</dd>${n.product ? `<dt>Product</dt><dd>${esc(n.product)}</dd>` : ''}<dt>Vendor</dt><dd>${esc(vend(n))}</dd></dl>`
      + `<h4>What it does here</h4><p>${esc(n.role)}</p>`
      + (n.used ? `<h4>Where it is used</h4><p>${esc(n.used)}</p>` : '')
      + (n.detail && n.detail.length ? `<ul>${n.detail.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : '')
      + (n.prod ? `<p><a href="products.html#${esc(n.prod)}">Open the ${esc(pname(n.prod))} product architecture ›</a></p>` : '')
      + (fl.length ? `<h4>Data flows</h4><ul class="eflist">${fl.map(f => {
          const out = f.from === k, o = out ? f.to : f.from;
          return `<li><span class="dir">${out ? 'To' : 'From'}</span> ${linkSys(o)}<span class="fl">${esc(f.label)}${f.status === 'inferred' ? ' · inferred' : ''}</span></li>`;
        }).join('')}</ul>` : '')
      + (fits.length ? `<h4>Where IBM fits next to it</h4><ul class="eflist">${fits.map(f => `<li>${linkSys(f.key)}<span class="fl">${esc(PLAY[f.play] || '')}: ${esc(f.where)}</span></li>`).join('')}</ul>` : '');
  }
  $('edb').innerHTML = h;
  $('edrawer').hidden = false; document.body.classList.add('dopen');
  mark(); crumbs(); hash();
}
function closeDrawer() {
  $('edrawer').hidden = true; document.body.classList.remove('dopen');
  S.sel = null; mark(); crumbs(); hash();
}
function mark() {
  document.querySelectorAll('#emap [data-k], #eposter [data-k]').forEach(el => el.classList.toggle('sel', el.dataset.k === S.sel));
}

// ------------------------------------------------------------------ page
function render() {
  $('emap').innerHTML = S.dom ? drawDomain(S.dom) : drawTop();
  mark(); crumbs(); stats();
}
function crumbs() {
  $('crumb').innerHTML = `<button type="button" data-top="1" ${S.dom ? '' : 'aria-current="page"'}>${esc(M.label)}: whole enterprise</button>`
    + (S.dom ? `<span>›</span><button type="button" aria-current="page">${esc(DOM[S.dom].name)}</button>` : '')
    + (S.sel && node(S.sel) ? `<span>›</span><span class="cur">${esc(node(S.sel).key ? D.prods[node(S.sel).product].name : lines(node(S.sel))[0])}</span>` : '');
}
function stats() {
  const all = M.domains.flatMap(d => d.systems), ibm = all.filter(s => s.kind === 'ibm');
  $('mind').textContent = `${M.industry} · anonymised profile`;
  $('maph').textContent = M.label;
  $('msum').textContent = M.summary;
  $('mstats').innerHTML = `<div><dt>${all.length}</dt><dd>systems, ${all.filter(s => s.status === 'confirmed').length} confirmed</dd></div>`
    + `<div class="sib"><dt>${ibm.length}</dt><dd>IBM in use, ${ibm.filter(s => s.status === 'confirmed').length} confirmed</dd></div>`
    + `<div class="sfit"><dt>${M.ibm_fit.length}</dt><dd>places IBM fits</dd></div>`;
}
function openDomain(id) { S.dom = id; closeDrawer(); render(); hash(); $('map').scrollIntoView({block: 'start'}); }
function goTop() { const was = S.dom; S.dom = null; render(); hash(); const el = was && document.querySelector(`.dom[data-d="${was}"]`); if (el) el.scrollIntoView({block: 'center'}); }
function selectMap(id) {
  setMap(id); S.dom = null; S.q = ''; $('efind').value = '';
  document.querySelectorAll('.etile').forEach(t => t.setAttribute('aria-pressed', String(t.dataset.m === M.id)));
  closeDrawer(); render(); hash();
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

// ------------------------------------------------------------------ full screen: the whole map on one screen
// Every domain becomes a column; the text size is chosen so that everything fits without scrolling or zoom.
// Detail steps down only when it must: product, what it is and what it is used for; then product and what
// it is; then the product alone.
const TECHROW = ['integration', 'events', 'data', 'analytics', 'cloud', 'devops', 'itops', 'security'];
function chip(k) {
  const n = node(k), dim = hidden(k) ? ' dim' : '';
  if (n.key) {
    const eng = n.stage === 'engagement';
    return `<li class="pc fit${eng ? ' eng' : ''}${dim}" data-k="${esc(k)}" title="${esc(n.where)}"><b>${esc(D.prods[n.product].name)}</b><span class="l2">${eng ? 'Active engagement' : PLAY[n.play] || 'Where IBM fits'}</span></li>`;
  }
  const [a, b] = lines(n), inf = n.status === 'inferred';
  const marks = (n.acct ? '<i class="m ac" title="Account team">A</i>' : '') + (n.jobs ? '<i class="m jb" title="Job postings">J</i>' : '');
  return `<li class="pc k-${n.kind}${inf ? ' inf' : ''}${dim}" data-k="${esc(k)}" title="${esc([a, b, n.used || n.role].filter(Boolean).join(' · '))}">`
    + `<b>${esc(a)}</b>${marks}${b ? `<span class="l2">${esc(b)}</span>` : ''}${n.used ? `<span class="l3">${esc(n.used)}</span>` : ''}</li>`;
}
function pcol(id) {
  const d = DOM[id], fits = M.ibm_fit.filter(f => f.domain === id);
  return `<section class="pcol" data-d="${id}"><h3>${esc(d.name)}</h3><ul>${d.systems.map(s => chip(s.id)).join('')}${fits.map(f => chip(f.key)).join('')}</ul></section>`;
}
function drawPoster() {
  const all = M.domains.flatMap(d => d.systems);
  $('eposter').innerHTML = `<div class="ph"><div><b>${esc(M.label)}</b><span>${esc(M.industry)} · ${all.length} systems · ${all.filter(s => s.kind === 'ibm').length} IBM in use · ${M.ibm_fit.length} IBM fits</span></div>`
    + `<ul class="pleg">${[['ibm', 'k-ibm', 'IBM in use'], ['fit', 'k-fit', 'Where IBM fits'], ['vendor', '', 'Other vendors'], ['inhouse', 'k-inhouse', 'In-house'], ['inferred', 'k-inf', 'To confirm']].map(([f, c, t]) => `<li><button type="button" data-pf="${f}" aria-pressed="${!S.off.has(f)}"><i class="${c}"></i>${t}</button></li>`).join('')}<li class="pk"><i class="m ac">A</i>Account team</li><li class="pk"><i class="m jb">J</i>Job postings</li></ul>`
    + `<button type="button" class="pclose" id="pclose">Exit full screen (Esc)</button></div>`
    + `<div class="pbody"><div class="pband biz"><p class="pt">Business applications</p><div class="pgrid g6">${BIZ.map(pcol).join('')}</div></div>`
    + `<div class="pband"><p class="pt">Technology stack</p><div class="pgrid g8">${TECHROW.map(pcol).join('')}</div></div></div>`;
  fitPoster();
}
function fitPoster() {
  const P = $('eposter'), body = P.querySelector('.pbody'); if (!body || P.hidden) return;
  const fits = () => body.scrollHeight <= body.clientHeight + 1 && [...body.querySelectorAll('.pcol')].every(c => c.scrollWidth <= c.clientWidth + 1);
  const plan = [[3, 15, 11], [2, 14, 10], [1, 13, 6]];
  for (const [lv, hi, lo] of plan) {
    P.dataset.lv = lv;
    for (let f = hi; f >= lo; f -= 0.25) { P.style.setProperty('--pf', f + 'px'); if (fits()) return; }
  }
}
function openPoster() {
  const P = $('eposter');
  P.hidden = false; document.body.classList.add('pon');
  drawPoster();
  if (P.requestFullscreen && !document.fullscreenElement) P.requestFullscreen().then(() => setTimeout(fitPoster, 60)).catch(() => {});
}
function closePoster() {
  const P = $('eposter'); if (P.hidden) return;
  document.body.appendChild($('edrawer')); closeDrawer();
  P.hidden = true; document.body.classList.remove('pon');
  if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
}
$('efs').addEventListener('click', openPoster);
$('eposter').addEventListener('click', e => {
  if (e.target.closest('#pclose')) { closePoster(); return; }
  const b = e.target.closest('[data-pf]');
  if (b) {
    const f = b.dataset.pf; S.off.has(f) ? S.off.delete(f) : S.off.add(f);
    document.querySelectorAll(`#eleg [data-f="${f}"]`).forEach(x => x.setAttribute('aria-pressed', String(!S.off.has(f))));
    render(); drawPoster(); return;
  }
  const c = e.target.closest('.pc');
  if (c) { if (S.dom) { S.dom = null; render(); } $('eposter').appendChild($('edrawer')); openDrawer(c.dataset.k); }
});
$('eposter').addEventListener('mouseover', e => {
  const c = e.target.closest('.pc'), key = c ? c.dataset.k : '', P = $('eposter');
  if (key === (P.dataset.hk || '')) return;
  P.dataset.hk = key;
  const r = key ? related(key) : null;
  P.classList.toggle('focus', !!r && r.size > 1);
  P.querySelectorAll('.pc').forEach(el => el.classList.toggle('rel', !!r && r.has(el.dataset.k)));
});
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) closePoster(); else fitPoster(); });
window.addEventListener('resize', () => fitPoster());

// ------------------------------------------------------------------ input
const emap = $('emap');
emap.addEventListener('click', e => {
  const t = e.target.closest('[data-top]'); if (t) { closeDrawer(); goTop(); return; }
  const o = e.target.closest('[data-open]'); if (o) { openDomain(o.dataset.open); return; }
  const k = e.target.closest('[data-k]'); if (k) go(k.dataset.k);
});
// pointing at a system lights up the systems it exchanges data with
emap.addEventListener('mouseover', e => {
  if (S.dom) return;
  const k = e.target.closest('.srow'), key = k ? k.dataset.k : '';
  if (key === (emap.dataset.hk || '')) return;
  emap.dataset.hk = key;
  const r = key ? related(key) : null;
  emap.classList.toggle('focus', !!r && r.size > 1);
  emap.querySelectorAll('.srow').forEach(el => el.classList.toggle('rel', !!r && r.has(el.dataset.k)));
});
emap.addEventListener('mouseleave', () => { emap.dataset.hk = ''; emap.classList.remove('focus'); emap.querySelectorAll('.rel').forEach(el => el.classList.remove('rel')); });
$('crumb').addEventListener('click', e => { if (e.target.closest('[data-top]')) { closeDrawer(); goTop(); } });
$('eclose').addEventListener('click', closeDrawer);
$('edb').addEventListener('click', e => { const b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
document.querySelectorAll('.etile').forEach(t => t.addEventListener('click', () => { selectMap(t.dataset.m); $('map').scrollIntoView({behavior: 'smooth', block: 'start'}); }));
$('eleg').addEventListener('click', e => {
  const b = e.target.closest('[data-f]'); if (!b) return;
  const f = b.dataset.f; S.off.has(f) ? S.off.delete(f) : S.off.add(f);
  b.setAttribute('aria-pressed', String(!S.off.has(f))); render();
});
$('efind').addEventListener('input', e => { S.q = e.target.value.trim(); render(); });
document.addEventListener('keydown', e => {
  if (e.target.closest && e.target.closest('input,textarea')) { if (e.key === 'Escape') e.target.blur(); return; }
  if ((e.key === 'f' || e.key === 'F') && !e.ctrlKey && !e.metaKey) { $('eposter').hidden ? openPoster() : closePoster(); return; }
  if (e.key !== 'Escape') return;
  if (!$('edrawer').hidden) closeDrawer(); else if (!$('eposter').hidden) closePoster(); else if (S.dom) goTop();
});
window.addEventListener('hashchange', fromHash);
fromHash();
})();
