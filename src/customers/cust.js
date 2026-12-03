(()=>{
const D=JSON.parse(document.getElementById('cdata').textContent);
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const svg=$('#arch'), flows=$('#flows'), side=$('#side'), tip=$('#tip');
const NS='http://www.w3.org/2000/svg';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const S={c:0,pillar:null,uc:null,step:0,timer:null,node:null};
const cur=()=>D.customers[S.c];
const nodeEl=id=>svg.querySelector(`.nd[data-id="${id}"]`);
const layerName=l=>(D.layers.find(x=>x.id===l)||{}).name||'';

function title(id){const c=cur();
  if(D.nodes[id])return D.nodes[id].t;
  if(c.ch[id])return c.ch[id].t; if(c.sy[id])return c.sy[id].t; return id}
function srcLink(c,k){const s=c.src[k];return s?`<a href="${esc(s.u)}">${esc(s.t)}</a> <span class="dt">${esc(s.d)}</span>`:''}

/* ---- fit text inside boxes */
function setT(t,s){t.textContent=s;t.dataset.full=s}
function fit(t){const w=+t.dataset.w; if(!('full' in t.dataset))t.dataset.full=t.textContent; t.textContent=t.dataset.full; if(!w||!t.textContent)return;
  t.style.fontSize=''; let fs=parseFloat(getComputedStyle(t).fontSize);
  while(t.getComputedTextLength()>w&&fs>9.5){fs-=.5;t.style.fontSize=fs+'px'}
  if(t.getComputedTextLength()>w){let s=t.textContent;while(s.length>3&&t.getComputedTextLength()>w){s=s.slice(0,-1);t.textContent=s.trimEnd()+'…'}}}
function fitAll(){svg.querySelectorAll('.nd text[data-w]').forEach(fit)}

/* ---- customer */
function setCustomer(k,opts={}){
  stopPlay(); S.c=k; S.pillar=null; S.uc=null; S.node=null; const c=cur();
  document.documentElement.style.setProperty('--ac',c.accent);
  $$('.cc').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===k)));
  $('#sind').textContent=`${c.industry} · ${c.name}`;
  $('#archh').textContent=c.theme;
  $('#ssum').innerHTML=esc(c.summary)+` <a href="index.html#reading-${c.reading}">Open the ${esc(c.readingName)} reading of the reference architecture</a>.`;
  $('#stats').innerHTML=c.stats.map(s=>`<div><dt>${esc(s.v)}</dt><dd>${esc(s.l)} · <a href="${esc(c.src[s.s].u)}">source</a></dd></div>`).join('');
  $('#pills').innerHTML=c.pillars.map((p,i)=>`<button type="button" class="pill" data-p="${i}" aria-pressed="false">${esc(p.t)}</button>`).join('');
  $('#ucchips').innerHTML=c.ucs.map((u,i)=>`<button type="button" class="pill ucp" data-u="${i}" aria-pressed="false">${esc(u.name)}</button>`).join('');
  // relabel channel and system rows, tags
  for(const [id,v] of Object.entries(c.ch)){const g=nodeEl(id);setT(g.querySelector('.nt'),v.t);setT(g.querySelector('.nsub'),v.s);g.setAttribute('aria-label',v.t)}
  for(const [id,v] of Object.entries(c.sy)){const g=nodeEl(id);setT(g.querySelector('.nt'),v.t);setT(g.querySelector('.nsub'),v.s);
    setT(g.querySelector('.ntag'),v.st==='stated'?'✓ publicly stated':'typical, to confirm');g.classList.toggle('typ',v.st!=='stated');g.setAttribute('aria-label',v.t)}
  for(const id of Object.keys(D.nodes)){setT(nodeEl(id).querySelector('.ntag'),c.roles[id]?'● '+c.roles[id]:'')}
  fitAll(); clearRoute(); paintFocus(); renderSections(); sideDefault();
  if(!opts.keepHash)setHash('c-'+c.id);
}
function setHash(h){try{history.replaceState(null,'','#'+h)}catch(e){}}

/* ---- focus and routes */
function paintFocus(ids){svg.classList.toggle('focus',!!ids);
  svg.querySelectorAll('.nd').forEach(g=>g.classList.toggle('on',!!ids&&ids.includes(g.dataset.id)))}
function clearRoute(){flows.innerHTML='';svg.querySelectorAll('.nd').forEach(g=>{g.classList.remove('cur','hasb','sel')})}
function geo(id){return D.geo[id]}
function seg(a,b){const A=geo(a),B=geo(b);const ax=A.x+A.w/2,bx=B.x+B.w/2;
  if(A.y===B.y){const y=A.y, lift=Math.min(46,16+Math.abs(bx-ax)*.06);return `M${ax},${y} C${ax},${y-lift} ${bx},${y-lift} ${bx},${y}`}
  if(B.y>A.y){const y1=A.y+A.h,y2=B.y,m=(y2-y1)/2;return `M${ax},${y1} C${ax},${y1+m} ${bx},${y2-m} ${bx},${y2}`}
  const y1=A.y,y2=B.y+B.h,m=(y1-y2)/2;return `M${ax},${y1} C${ax},${y1-m} ${bx},${y2+m} ${bx},${y2}`}
function drawRoute(){clearRoute(); const u=cur().ucs[S.uc]; if(!u)return;
  const ids=u.steps.map(s=>s.n); paintFocus(ids);
  const nums={}; u.steps.forEach((s,i)=>{if(i<=S.step)(nums[s.n]=nums[s.n]||[]).push(i+1)});
  for(let i=1;i<=S.step;i++){const a=u.steps[i-1].n,b=u.steps[i].n; if(a===b)continue;
    const d=seg(a,b), last=i===S.step;
    const g=document.createElementNS(NS,'path');g.setAttribute('d',d);g.setAttribute('class','flg'+(last?'':' old'));flows.appendChild(g);
    const p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('class','fl'+(last?'':' old'));flows.appendChild(p);
    if(last&&!reduce){const c=document.createElementNS(NS,'circle');c.setAttribute('r','4.5');c.setAttribute('class','comet');
      const m=document.createElementNS(NS,'animateMotion');m.setAttribute('dur','1.3s');m.setAttribute('repeatCount','indefinite');m.setAttribute('path',d);
      c.appendChild(m);flows.appendChild(c)}}
  for(const [id,n] of Object.entries(nums)){const g=nodeEl(id);g.classList.add('hasb');
    const t=g.querySelector('.bdg text'),r=g.querySelector('.bdg rect');const s=n.join('·');t.textContent=s;
    const w=Math.max(22,10+s.length*7.4);r.setAttribute('x',-w);r.setAttribute('width',w);t.setAttribute('x',-w/2)}
  const ce=nodeEl(u.steps[S.step].n);ce.classList.add('cur');
}

/* ---- caption bar and detail panel */
const now=$('#now');
function sideDefault(){const c=cur();
  now.innerHTML=`<div><p class="k">How to read this</p><h3>${esc(c.name)}: pick a pillar, a use case or any block</h3>
  <p>Pillars light up the building blocks they depend on. Use cases play as a numbered route. The bottom row is ${esc(c.name)}'s own systems; a tick means a public source names them.</p></div>
  <div class="ctl"><button type="button" class="btn pri" data-play="0">Play a use case</button></div>`;
  side.innerHTML=''}
function sidePillar(i){const c=cur(),p=c.pillars[i];
  const ucs=c.ucs.map((u,k)=>[u,k]).filter(([u])=>u.pillars.includes(p.id));
  now.innerHTML=`<div><p class="k">Strategy pillar ${i+1} of ${c.pillars.length}</p><h3>${esc(p.t)}</h3><p>${esc(p.asks)}</p></div>
  ${ucs.length?`<div class="ctl"><button type="button" class="btn pri" data-play="${ucs[0][1]}">Play: ${esc(ucs[0][0].name)}</button></div>`:''}`;
  side.innerHTML=`<div class="cols"><div><p class="mini"><span class="fact">■</span> What ${esc(c.name)} has said</p><p>${esc(p.said)}</p>
  <p class="mini">${p.src.map(s=>srcLink(c,s)).join('<br>')}</p></div>
  <div><p class="mini"><span class="judg">■</span> What it asks of the architecture (our judgement)</p><p>${esc(p.asks)}</p>
  <p class="mini">Building blocks highlighted: ${p.n.map(title).map(esc).join(', ')}</p>
  ${ucs.length?`<p class="mini">Use cases for this pillar</p><div class="ctl">${ucs.map(([u,k])=>`<button type="button" class="btn" data-play="${k}">${esc(u.name)}</button>`).join('')}</div>`:'<p class="mini">No use case yet for this pillar; see the roadmap.</p>'}</div></div>`}
function sideUc(){const c=cur(),u=c.ucs[S.uc];const n=u.steps.length,s=u.steps[S.step];
  const pn=u.pillars.map(id=>c.pillars.find(p=>p.id===id).t);
  now.innerHTML=`<div><p class="k">${esc(u.name)} · step ${S.step+1} of ${n} · ${esc(title(s.n))}</p><h3>${esc(s.t)}</h3><p>${esc(s.x)}</p>
  <div class="prog" aria-hidden="true">${u.steps.map((_,i)=>`<i class="${i<S.step?'d':i===S.step?'a':''}"></i>`).join('')}</div></div>
  <div class="ctl"><button type="button" class="btn" id="prev" ${S.step===0?'disabled':''}>Previous</button>
  <button type="button" class="btn pri" id="playb" aria-pressed="${!!S.timer}">${S.timer?'Pause':(S.step===n-1?'Replay':'Play')}</button>
  <button type="button" class="btn" id="next" ${S.step===n-1?'disabled':''}>Next</button></div>`;
  side.innerHTML=`<div class="cols"><div><p class="k">Use case · ${esc(pn.join(' · '))}</p><h3>${esc(u.name)}</h3><p class="q">${esc(u.q)}</p>
  <p class="mini">Outcome</p><p>${esc(u.outcome)}</p><p class="mini">Measure it with</p><ul class="kp">${u.kpis.map(k=>`<li>${esc(k)}</li>`).join('')}</ul>
  <p class="mini">Sample event (illustrative, made-up identifiers)</p><pre>${esc(JSON.stringify(u.sample,null,1))}</pre></div>
  <div><p class="mini">Route. Select a step to jump to it; the arrow keys also work.</p>
  <ol class="steps">${u.steps.map((s,i)=>`<li data-s="${i}" class="${i<S.step?'done':''}${i===S.step?' act':''}" ${i===S.step?'aria-current="step"':''}><span class="n">${i+1}</span><b>${esc(s.t)}</b><span class="on">${esc(title(s.n))}</span><span class="x">${esc(s.x)}</span></li>`).join('')}</ol></div></div>`}
function sideNode(id){const c=cur();let h='',t='',k='',d='';
  if(D.nodes[id]){const n=D.nodes[id];k=layerName(n.l);t=n.t;d=c.roles[id]?`For ${c.name}: ${c.roles[id]}. ${n.d}`:n.d;
    h=`<p class="mini">${esc(n.s)}</p><p>${esc(n.d)}</p>`+(c.roles[id]?`<p class="mini">For ${esc(c.name)}</p><p><b>${esc(c.roles[id])}</b></p>`:'')+
      `<p class="mini">Source: <a href="${esc(n.src[1])}">${esc(n.src[0])}</a></p>`}
  else if(c.sy[id]){const v=c.sy[id];k=`${c.name} system of record`;t=v.t;
    d=v.st==='stated'?'Named in a public source. It stays the system of record; IBM reads its events and returns decisions through its interfaces.':'Typical for this kind of operator, not confirmed by a public source. Confirm before discovery.';
    h=`<p class="mini">${esc(v.s)}</p><div class="tagrow">${v.st==='stated'?'<span class="tg st">Publicly stated</span>':'<span class="tg ty">Typical for this operator, to confirm</span>'}</div>
    ${v.src?`<p class="mini">${srcLink(c,v.src)}</p>`:''}`}
  else if(c.ch[id]){const v=c.ch[id];k='Customers, partners and staff';t=v.t;d=`${v.s}. People and organisations who start or receive the work in the use cases.`}
  now.innerHTML=`<div><p class="k">${esc(k)}</p><h3>${esc(t)}</h3><p>${esc(d)}</p></div>`;
  const pil=c.pillars.map((p,i)=>[p,i]).filter(([p])=>p.n.includes(id));
  const ucs=c.ucs.map((u,k)=>[u,k]).filter(([u])=>u.steps.some(s=>s.n===id));
  let r='';
  if(pil.length)r+=`<p class="mini">Strategy pillars that depend on it</p><div class="ctl">${pil.map(([p,i])=>`<button type="button" class="btn" data-pil="${i}">${esc(p.t)}</button>`).join('')}</div>`;
  if(ucs.length)r+=`<p class="mini">Use cases that pass through it</p><div class="ctl">${ucs.map(([u,k])=>`<button type="button" class="btn" data-play="${k}">${esc(u.name)}</button>`).join('')}</div>`;
  if(!r)r='<p class="mini">Not used by this customer\'s pillars or use cases yet. Try another customer.</p>';
  side.innerHTML=`<div class="cols"><div>${h}</div><div>${r}</div></div>`}

/* ---- interactions */
function selectPillar(i){stopPlay();S.uc=null;S.node=null;clearRoute();
  if(S.pillar===i){S.pillar=null;paintFocus();sideDefault()}else{S.pillar=i;paintFocus(cur().pillars[i].n);sidePillar(i)}
  $$('#pills .pill').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.p===S.pillar)));
  $$('#ucchips .pill').forEach(b=>b.setAttribute('aria-pressed','false'))}
function selectUc(k,autoplay=true){stopPlay();S.pillar=null;S.node=null;S.uc=k;S.step=0;
  $$('#pills .pill').forEach(b=>b.setAttribute('aria-pressed','false'));
  $$('#ucchips .pill').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.u===k)));
  setHash('uc-'+cur().ucs[k].id); drawRoute(); sideUc(); if(autoplay&&!reduce)startPlay()}
function go(i){const u=cur().ucs[S.uc];S.step=Math.max(0,Math.min(u.steps.length-1,i));drawRoute();sideUc()}
function startPlay(){const n=cur().ucs[S.uc].steps.length;if(S.step===n-1)S.step=0;
  stopPlay();S.timer=setInterval(()=>{if(S.step>=n-1){stopPlay();sideUc();return}go(S.step+1)},2600);drawRoute();sideUc()}
function stopPlay(){if(S.timer){clearInterval(S.timer);S.timer=null}}

$('#cust').addEventListener('click',e=>{const b=e.target.closest('.cc');if(b)setCustomer(+b.dataset.c)});
$('#pills').addEventListener('click',e=>{const b=e.target.closest('.pill');if(b)selectPillar(+b.dataset.p)});
$('#ucchips').addEventListener('click',e=>{const b=e.target.closest('.pill');if(b)selectUc(+b.dataset.u)});
function panelClick(e){
  const p=e.target.closest('[data-play]');if(p){selectUc(+p.dataset.play);return}
  const q=e.target.closest('[data-pil]');if(q){S.pillar=null;selectPillar(+q.dataset.pil);return}
  if(e.target.closest('#prev')){stopPlay();go(S.step-1)}
  else if(e.target.closest('#next')){stopPlay();go(S.step+1)}
  else if(e.target.closest('#playb')){if(S.timer){stopPlay();sideUc()}else startPlay()}
  else{const li=e.target.closest('.steps li');if(li){stopPlay();go(+li.dataset.s)}}}
side.addEventListener('click',panelClick);now.addEventListener('click',panelClick);
function nodeClick(g){const id=g.dataset.id;stopPlay();
  if(S.uc!==null){const u=cur().ucs[S.uc];const i=u.steps.findIndex(s=>s.n===id);if(i>=0){go(i);return}}
  S.uc=null;S.pillar=null;clearRoute();paintFocus();
  $$('.pill').forEach(b=>b.setAttribute('aria-pressed','false'));
  g.classList.add('sel');sideNode(id)}
svg.addEventListener('click',e=>{const g=e.target.closest('.nd');if(g)nodeClick(g)});
svg.addEventListener('keydown',e=>{const g=e.target.closest('.nd');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();nodeClick(g)}});
svg.addEventListener('pointerover',e=>{const g=e.target.closest('.nd');if(!g){tip.hidden=true;return}const id=g.dataset.id,c=cur();
  const t=title(id),r=c.roles[id]||(c.sy[id]?(c.sy[id].st==='stated'?'Publicly stated system':'Typical system, to confirm'):(c.ch[id]?c.ch[id].s:(D.nodes[id]||{}).s));
  tip.innerHTML=`<b>${esc(t)}</b>${esc(r||'')}`;tip.hidden=false});
svg.addEventListener('pointermove',e=>{if(tip.hidden)return;const x=Math.min(innerWidth-310,e.clientX+14);tip.style.left=x+'px';tip.style.top=(e.clientY+16)+'px'});
svg.addEventListener('pointerleave',()=>tip.hidden=true);
document.addEventListener('keydown',e=>{if(S.uc===null||/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName))return;
  if(e.key==='ArrowRight'){stopPlay();go(S.step+1)}else if(e.key==='ArrowLeft'){stopPlay();go(S.step-1)}});

/* ---- sections below the stage */
function renderSections(){const c=cur();const ac=c.accent;
  document.querySelectorAll('#strategy,#usecases,#alignment,#roadmap,#coexist').forEach(s=>s.style.setProperty('--acx',ac));
  $('#pgrid').innerHTML=c.pillars.map((p,i)=>`<article class="pc"><span class="pn">${String(i+1).padStart(2,'0')}</span><h3>${esc(p.t)}</h3>
    <div class="said"><span class="lab fact">What ${esc(c.name)} has said</span><p>${esc(p.said)}</p><p class="srcs">${p.src.map(s=>srcLink(c,s)).join('<br>')}</p></div>
    <div class="asks"><span class="lab judg">What it asks of the architecture</span><p>${esc(p.asks)}</p></div>
    <div class="go"><button type="button" class="lbtn" data-showp="${i}">Show on architecture</button></div></article>`).join('');
  $('#ucgrid').innerHTML=c.ucs.map((u,k)=>{const route=[];u.steps.forEach(s=>{if(route[route.length-1]!==s.n)route.push(s.n)});
    return `<article class="uc"><p class="who">${esc(u.pillars.map(id=>c.pillars.find(p=>p.id===id).t).join(' · '))}</p><h3>${esc(u.name)}</h3><p class="q">${esc(u.q)}</p>
    <ol class="route" aria-label="Route">${route.map(n=>`<li class="${D.nodes[n]?'':'ext'}">${esc(title(n))}</li>`).join('')}</ol>
    <p class="out">${esc(u.outcome)}</p><p class="kpis"><b>Measure:</b> ${esc(u.kpis.join('; '))}</p>
    <div><button type="button" class="lbtn pri" data-showu="${k}">Play the route</button></div></article>`}).join('');
  // alignment matrix
  const L=D.ibm;let max=0;const cells=c.pillars.map(p=>{const ucn=c.ucs.filter(u=>u.pillars.includes(p.id)).flatMap(u=>u.steps.map(s=>s.n));
    return L.map(l=>{const ids=[...new Set([...p.n,...ucn])].filter(id=>D.nodes[id]&&D.nodes[id].l===l);
      const w=ids.reduce((a,id)=>a+(p.n.includes(id)?2:0)+ucn.filter(x=>x===id).length,0);max=Math.max(max,w);return {ids,w,core:p.n}})});
  $('#mx').innerHTML=`<thead><tr><th scope="col">Pillar</th>${L.map(l=>`<th scope="col" class="l-${l}">${esc(layerName(l))}</th>`).join('')}</tr></thead><tbody>`+
    c.pillars.map((p,i)=>`<tr><th scope="row">${esc(p.t)}</th>${cells[i].map((x,j)=>x.ids.length?`<td class="l-${L[j]}" style="--v:${(x.w/max).toFixed(2)}">${x.ids.map(id=>`<span>${x.core.includes(id)?'<b>':''}${esc(D.nodes[id].t)}${x.core.includes(id)?'</b>':''}</span>`).join('')}</td>`:`<td class="empty l-${L[j]}"><span class="sr">none</span></td>`).join('')}</tr>`).join('')+'</tbody>';
  $('#rm').innerHTML=c.roadmap.map(r=>`<div class="rmc"><h3>${esc(r.h)}</h3><ul>${r.items.map(i=>`<li>${esc(i)}</li>`).join('')}</ul></div>`).join('');
  $('#cx').innerHTML=c.coexist.map(x=>`<article class="cxc"><h3>${esc(x.who)}</h3><p>${esc(x.what)}</p><p class="s">${x.src.map(s=>srcLink(c,s)).join('<br>')}</p><p><b>Where IBM fits:</b> ${esc(x.fit)}</p></article>`).join('');
}
function toStage(){const el=$('#architecture');el.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})}
document.addEventListener('click',e=>{const a=e.target.closest('[data-showp]');if(a){S.pillar=null;selectPillar(+a.dataset.showp);toStage();return}
  const b=e.target.closest('[data-showu]');if(b){selectUc(+b.dataset.showu);toStage()}});

/* ---- start */
function fromHash(){const h=decodeURIComponent(location.hash.slice(1));
  if(h.startsWith('uc-')){const id=h.slice(3);for(let k=0;k<D.customers.length;k++){const i=D.customers[k].ucs.findIndex(u=>u.id===id);
    if(i>=0){setCustomer(k,{keepHash:true});selectUc(i,false);return true}}}
  if(h.startsWith('c-')){const k=D.customers.findIndex(c=>c.id===h.slice(2));if(k>=0){setCustomer(k,{keepHash:true});return true}}
  return false}
if(!fromHash())setCustomer(0,{keepHash:true});
window.addEventListener('hashchange',fromHash);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fitAll);
})();
