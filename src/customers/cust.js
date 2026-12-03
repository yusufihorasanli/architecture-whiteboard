(()=>{
const D=JSON.parse(document.getElementById('cdata').textContent);
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const svg=$('#arch'), flows=$('#flows'), lbls=$('#lbls'), side=$('#side'), tip=$('#tip'), now=$('#now');
const NS='http://www.w3.org/2000/svg';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const S={c:0,mode:'session',stage:0,pillar:null,uc:null,step:0,timer:null,tech:false};
const cur=()=>D.customers[S.c];
const nodeEl=id=>svg.querySelector(`.nd[data-id="${id}"]`);
const layerName=l=>(D.layers.find(x=>x.id===l)||{}).name||'';
const ARROW='<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M9.3 3.7 8.6 4.4 11.7 7.5H2v1h9.7l-3.1 3.1.7.7L13.6 8z"/></svg>';
const BACK='<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M6.7 3.7l.7.7-3.1 3.1H14v1H4.3l3.1 3.1-.7.7L2.4 8z"/></svg>';
const PLAY='<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5v11l9-5.5z"/></svg>';
const PAUSE='<svg class="ic" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2h3v12H4zM9 2h3v12H9z"/></svg>';

function title(id){const c=cur();
  if(D.nodes[id])return D.nodes[id].t;
  if(c.ch[id])return c.ch[id].t; if(c.sy[id])return c.sy[id].t;
  if(id.startsWith('st')){const p=c.pillars[+id.slice(2)-1];return p?p.t:id} return id}
function srcLink(c,k){const s=c.src[k];return s?`<a href="${esc(s.u)}">${esc(s.t)}</a> <span class="dt">${esc(s.d)}</span>`:''}
const poss=n=>n.endsWith('s')?n+"\u2019":n+"\u2019s";
function setHash(h){try{history.replaceState(null,'','#'+h)}catch(e){}}

/* ---- text fitting and wrapping in SVG */
function setT(t,s){t.textContent=s;t.dataset.full=s}
function fit(t){const w=+t.dataset.w; if(!('full' in t.dataset))t.dataset.full=t.textContent; t.textContent=t.dataset.full; if(!w||!t.textContent)return;
  t.style.fontSize=''; let fs=parseFloat(getComputedStyle(t).fontSize);
  while(t.getComputedTextLength()>w&&fs>10){fs-=.5;t.style.fontSize=fs+'px'}
  if(t.getComputedTextLength()>w){let s=t.textContent;while(s.length>3&&t.getComputedTextLength()>w){s=s.slice(0,-1);t.textContent=s.trimEnd()+'…'}}}
function fitAll(){svg.querySelectorAll('.nd:not(.sticky) text[data-w]').forEach(fit)}
function wrapSticky(g,s){const a=g.querySelector('.nt'),b=g.querySelector('.nsub'),w=+a.dataset.w;
  a.style.fontSize=b.style.fontSize='';const words=s.split(' ');let l1='';
  a.textContent='';for(let i=0;i<words.length;i++){a.textContent=(l1+' '+words[i]).trim();if(a.getComputedTextLength()>w&&l1){a.textContent=l1;setT(b,words.slice(i).join(' '));a.dataset.full=l1;fit(b);return}l1=a.textContent}
  setT(b,'');a.dataset.full=l1}

/* ---- customer */
function setCustomer(k,opts={}){
  stopPlay(); S.c=k; S.pillar=null; S.uc=null; const c=cur(); ST=order(c);
  $$('.stile').forEach((b,i)=>b.setAttribute('aria-pressed',String(i===k)));
  $('#sind').textContent=`${c.industry} · ${c.name}`;
  $('#archh').textContent=c.theme;
  $('#ssum').innerHTML=esc(c.summary)+` <a href="index.html#reading-${c.reading}">Open the ${esc(c.readingName)} reading of the reference architecture</a>.`;
  $('#stats').innerHTML=c.stats.map(s=>`<div><dt>${esc(s.v)}</dt><dd>${esc(s.l)}${s.s&&c.src[s.s]?` · <a href="${esc(c.src[s.s].u)}">source</a>`:''}</dd></div>`).join('');
  $('#pills').innerHTML=c.pillars.map((p,i)=>`<button type="button" class="chip" data-p="${i}" aria-pressed="false">${esc(p.t)}</button>`).join('');
  $('#ucchips').innerHTML=c.ucs.map((u,i)=>`<button type="button" class="chip ucp" data-u="${i}" aria-pressed="false">${esc(u.name)}</button>`).join('');
  for(const [id,v] of Object.entries(c.ch)){const g=nodeEl(id);setT(g.querySelector('.nt'),v.t);setT(g.querySelector('.nsub'),v.s);g.setAttribute('aria-label',v.t)}
  for(const [id,v] of Object.entries(c.sy)){const g=nodeEl(id);setT(g.querySelector('.nt'),v.t);setT(g.querySelector('.nsub'),v.s);
    setT(g.querySelector('.ntag'),v.st==='stated'?'✓ publicly stated':'typical, to confirm');g.classList.toggle('typ',v.st!=='stated');g.setAttribute('aria-label',v.t)}
  for(const id of Object.keys(D.nodes)){const g=nodeEl(id),iu=c.inuse[id];g.classList.toggle('inuse',!!iu);
    setT(g.querySelector('.ntag'),iu?'\u2713 in use today'+(c.roles[id]?' \u00b7 '+c.roles[id]:''):(c.roles[id]||''))}
  svg.querySelectorAll('.band').forEach(b=>{const on=b.dataset.l===c.lead;b.classList.toggle('lead',on);
    const k=b.querySelector('.bk');if(!k.dataset.o)k.dataset.o=k.textContent;k.textContent=on?'MAIN PLATFORM':k.dataset.o});
  svg.querySelectorAll('.nd').forEach(g=>g.classList.toggle('inlead',!!c.lead&&g.dataset.l===c.lead));
  placeStickies(); fitAll(); renderSections();
  if(S.mode==='session')setStage(0,{keepHash:opts.keepHash});else{showAll();exploreDefault()}
  if(!opts.keepHash)setHash('c-'+c.id);
}
function stickyGeo(i){const c=cur();const g=c.pillars.length===4?D.geoSt4:D.geo;return g['st'+(i+1)]}
function placeStickies(){const c=cur();
  for(let i=0;i<5;i++){const g=nodeEl('st'+(i+1)),p=c.pillars[i];g.classList.toggle('gone',!p);if(!p)continue;
    const G=stickyGeo(i);const r=g.querySelector('.nb');r.setAttribute('x',G.x);r.setAttribute('width',G.w);
    for(const t of g.querySelectorAll('text')){t.setAttribute('x',G.x+12)}
    g.querySelector('.nt').dataset.w=g.querySelector('.nsub').dataset.w=G.w-24;
    g.querySelector('.snum').textContent=`PILLAR ${String(i+1).padStart(2,'0')}`;
    wrapSticky(g,p.t);g.setAttribute('aria-label','Strategy pillar: '+p.t)}}
function geo(id){if(id.startsWith('st'))return stickyGeo(+id.slice(2)-1);return D.geo[id]}

/* ---- visibility for the session */
function showLayers(ls,fresh){svg.querySelectorAll('[data-l]').forEach(e=>{const on=ls.includes(e.dataset.l);e.classList.toggle('hid',!on);e.classList.toggle('fresh',on&&e.dataset.l===fresh)})}
function showAll(){showLayers(D.layers.map(l=>l.id))}

/* ---- focus, routes and trace lines */
function paintFocus(ids){svg.classList.toggle('focus',!!ids);
  svg.querySelectorAll('.nd').forEach(g=>g.classList.toggle('on',!!ids&&ids.includes(g.dataset.id)))}
function clearRoute(){flows.innerHTML='';lbls.innerHTML='';svg.querySelectorAll('.nd').forEach(g=>g.classList.remove('cur','hasb','sel','on'));svg.classList.remove('focus')}
function seg(a,b){const A=geo(a),B=geo(b);const ax=A.x+A.w/2,bx=B.x+B.w/2;
  if(A.y===B.y){const y=A.y, lift=Math.min(46,16+Math.abs(bx-ax)*.06);return `M${ax},${y} C${ax},${y-lift} ${bx},${y-lift} ${bx},${y}`}
  if(B.y>A.y){const y1=A.y+A.h,y2=B.y,m=(y2-y1)/2;return `M${ax},${y1} C${ax},${y1+m} ${bx},${y2-m} ${bx},${y2}`}
  const y1=A.y,y2=B.y+B.h,m=(y1-y2)/2;return `M${ax},${y1} C${ax},${y1-m} ${bx},${y2+m} ${bx},${y2}`}
function el(tag,attrs){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);return e}
function drawTrace(i){clearRoute();const c=cur(),p=c.pillars[i];const sid='st'+(i+1);
  paintFocus([sid,...p.n]);
  const A=geo(sid);p.n.forEach((n,k)=>{const B=geo(n);const sx=A.x+A.w*(k+1)/(p.n.length+1),sy=A.y+A.h,bx=B.x+B.w/2,by=B.y,m=(by-sy)/2;
    const d=`M${sx},${sy} C${sx},${sy+m} ${bx},${by-m} ${bx},${by}`;
    const path=el('path',{d,class:'tl'});flows.appendChild(path);flows.appendChild(el('circle',{cx:bx,cy:by,r:3.5,class:'tld'}));
    if(!reduce){const L=path.getTotalLength();path.style.strokeDasharray=`${L}`;path.style.strokeDashoffset=`${L}`;
      path.getBoundingClientRect();path.style.transition=`stroke-dashoffset .8s ease ${k*.08}s`;requestAnimationFrame(()=>{path.style.strokeDashoffset='0'});
      path.addEventListener('transitionend',()=>{path.style.strokeDasharray='';path.style.transition=''},{once:true})}});
  placeLabels(p.n.map((n,k)=>{const B=geo(n),sx=A.x+A.w*(k+1)/(p.n.length+1),sy=A.y+A.h,bx=B.x+B.w/2,by=B.y,m=(by-sy)/2;
    return {d:`M${sx},${sy} C${sx},${sy+m} ${bx},${by-m} ${bx},${by}`,txt:(p.b||{})[n],tip:title(n),fr:[.86,.78,.92,.7,.62,.95,.54]}}),new Set([sid,...p.n]),'tr')}
function drawRoute(){clearRoute(); const u=cur().ucs[S.uc]; if(!u)return;
  paintFocus(u.steps.map(s=>s.n));
  const nums={}; u.steps.forEach((s,i)=>{if(i<=S.step)(nums[s.n]=nums[s.n]||[]).push(i+1)});
  for(let i=1;i<=S.step;i++){const a=u.steps[i-1].n,b=u.steps[i].n; if(a===b)continue;
    const d=seg(a,b), last=i===S.step;
    flows.appendChild(el('path',{d,class:'fl'+(last?'':' old')}));flows.appendChild(el('path',{d,class:'flh','data-i':i}));
    if(last&&!reduce){const c=el('circle',{r:5,class:'comet'});const m=el('animateMotion',{dur:'1.3s',repeatCount:'indefinite',path:d});c.appendChild(m);flows.appendChild(c)}}
  for(const [id,n] of Object.entries(nums)){const g=nodeEl(id);g.classList.add('hasb');
    const t=g.querySelector('.bdg text'),r=g.querySelector('.bdg rect');const s=n.join('·');t.textContent=s;
    const w=Math.max(22,10+s.length*7.4);r.setAttribute('x',-w);r.setAttribute('width',w);t.setAttribute('x',-w/2)}
  nodeEl(u.steps[S.step].n).classList.add('cur');
  drawLabels(u);
}
/* plain-language label for each link, placed on its line where it overlaps least */
function ov(a,b){const w=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),h=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);return w>0&&h>0?w*h:0}
function drawLabels(u){
  placeLabels(u.steps.slice(0,S.step+1).map((s,i)=>{const prev=i>0?u.steps[i-1].n:null;
    return {txt:s.b,num:i+1,cur:i===S.step,tip:s.s,i,d:prev&&prev!==s.n?seg(prev,s.n):null,n:s.n}}),new Set(u.steps.slice(0,S.step+1).map(s=>s.n)),'',true)}
function placeLabels(items,route,cls,badges){lbls.innerHTML='';const placed=[];
  const boxes=Object.entries(D.geo).filter(([id])=>nodeEl(id)&&!nodeEl(id).classList.contains('hid')).map(([id,g])=>({x:g.x,y:g.y,w:g.w,h:g.h,r:route.has(id)}));
  if(badges)route.forEach(n=>{const g=geo(n);boxes.push({x:g.x+6,y:g.y-12,w:40,h:24,k:8})});
  const W=svg.viewBox.baseVal.width,H=svg.viewBox.baseVal.height;
  for(const it of items){const txt=it.txt;if(!txt)continue;
    const w=Math.round(txt.length*6.3)+(it.num?34:20),h=20;let cands=[];
    if(it.d){const p=el('path',{d:it.d});const L=p.getTotalLength();
      (it.fr||[.5,.4,.6,.3,.7,.22,.78]).forEach((f,r)=>{for(const dy of [0,-14,14,-26,26]){const pt=p.getPointAtLength(L*f);cands.push({cx:pt.x,cy:pt.y+dy,pen:r*6+Math.abs(dy)})}})}
    else{const g=geo(it.n);for(const [cx,cy] of [[g.x+54+w/2,g.y-12],[g.x+g.w/2,g.y-12],[g.x+g.w/2,g.y+g.h+12],[g.x+g.w+w/2+6,g.y+g.h/2],[g.x-w/2-6,g.y+g.h/2]])cands.push({cx,cy,pen:0})}
    let best=null;
    for(const c of cands){const b={x:Math.max(4,Math.min(W-w-4,c.cx-w/2)),y:Math.max(2,Math.min(H-h-2,c.cy-h/2)),w,h};
      let sc=c.pen;for(const q of placed)sc+=ov(b,q)*50;for(const q of boxes)sc+=ov(b,q)*(q.k||(q.r?3:.4));
      if(!best||sc<best.sc)best={sc,b}}
    const b=best.b;placed.push(b);
    const g=el('g',{class:'lb'+(cls?' '+cls:'')+(it.cur?' cur':''),...(it.i!=null?{'data-i':it.i}:{})});
    g.appendChild(el('rect',{x:b.x,y:b.y,width:b.w,height:b.h,rx:10}));
    if(it.num){g.appendChild(el('circle',{cx:b.x+10,cy:b.y+10,r:8}));
      const n=el('text',{x:b.x+10,y:b.y+13.5,class:'lbn','text-anchor':'middle'});n.textContent=it.num;g.appendChild(n)}
    const t=el('text',{x:b.x+(it.num?24:10),y:b.y+14,class:'lbt'});t.textContent=txt;g.appendChild(t);
    const tt=el('title',{});tt.textContent=it.tip;g.appendChild(tt);
    lbls.appendChild(g)}}

/* ---- whiteboard session */
let ST=D.session;
function order(c){if(!c.lead)return D.session;const a=D.session.filter(x=>x.l!==c.lead),i=a.findIndex(x=>x.l==='sy');a.splice(i+1,0,D.session.find(x=>x.l===c.lead));return a}
const NOTE=s=>s.replace(/\{name\}/g,cur().name).replace(/\{stated\}/g,Object.values(cur().sy).filter(v=>v.st==='stated').length);
function renderProgress(){const ic=(st)=>st==='done'?'<svg class="pi" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7"/><path d="M4.8 8.2l2.1 2.1 4.3-4.4"/></svg>':
  st==='cur'?'<svg class="pi" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7"/><circle class="dotc" cx="8" cy="8" r="3.5"/></svg>':'<svg class="pi" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7"/></svg>';
  $('#progress').innerHTML=ST.map((s,i)=>{const st=i<S.stage?'done':i===S.stage?'cur':'todo';
    return `<li class="${st}"><button type="button" data-stage="${i}" ${st==='cur'?'aria-current="step"':''}>${ic(st)}<span class="pl">${esc(s.t)}</span></button></li>`}).join('');
  const a=$('#progress .cur');if(a){const p=$('#progress');p.scrollLeft=Math.max(0,a.offsetLeft-p.clientWidth/2+a.clientWidth/2)}}
function setStage(i,opts={}){stopPlay();S.stage=Math.max(0,Math.min(ST.length-1,i));const s=ST[S.stage];S.pillar=null;S.uc=null;clearRoute();
  const drawn=ST.slice(0,S.stage+1).map(x=>x.l).filter(l=>D.layers.some(y=>y.id===l));
  const all=s.l==='trace'||s.l==='walk';
  showLayers(all?D.layers.map(l=>l.id):drawn,all?null:s.l);
  renderProgress();
  const c=cur();let extra='';
  if(D.layers.some(y=>y.id===s.l)&&D.ibm.includes(s.l)){const r=Object.entries(c.roles).filter(([id])=>D.nodes[id]&&D.nodes[id].l===s.l).map(([id,v])=>`${D.nodes[id].t}: ${v}`);
    if(r.length)extra=`<p class="say"><b>For ${esc(c.name)}:</b> ${esc(r.join('; '))}.</p>`;
    if(s.l===c.lead){const iu=Object.keys(c.inuse).map(id=>D.nodes[id].t);extra=`<p class="say"><b>Main platform for ${esc(c.name)}.</b> ${iu.length?`In use today: ${esc(iu.join(', '))}. The rest of this layer is a proposed next step built on it.`:''}</p>`+extra}}
  const last=S.stage===ST.length-1;
  now.className='now';
  now.innerHTML=`<div><p class="k">Stage ${S.stage+1} of ${ST.length} · ${esc(c.name)} whiteboard session</p><h3>${esc(s.t)}</h3>
    <p class="draw"><b>Draw:</b> ${esc(s.draw)}</p><p class="say"><b>Say:</b> ${esc(NOTE(s.say))}</p>${extra}</div>
    <div class="btns"><button type="button" class="bx secondary" id="sback" ${S.stage===0?'disabled':''}>Back</button>
    ${last?`<button type="button" class="bx primary" id="sexp">Explore freely${ARROW}</button>`:`<button type="button" class="bx primary" id="snext">Next stage${ARROW}</button>`}</div>`;
  if(s.l==='st')sidePillarsList();
  else if(s.l==='sy')sideSystems();
  else if(s.l==='trace'){selectPillar(0,{session:true})}
  else if(s.l==='walk'){side.innerHTML='';selectUc(0,{session:true,autoplay:!opts.noPlay})}
  else side.innerHTML='';
  if(!opts.keepHash&&S.mode==='session')setHash(`c-${c.id}`);
}
function sidePillarsList(){const c=cur();
  side.innerHTML=`<p class="k">The notes on the board</p><h3>${esc(poss(c.name))} strategy</h3>
  <div class="cols"><div>${c.pillars.slice(0,Math.ceil(c.pillars.length/2)).map(pillarBlock).join('')}</div><div>${c.pillars.slice(Math.ceil(c.pillars.length/2)).map(pillarBlock).join('')}</div></div>`}
function pillarBlock(p){const c=cur();return `<p class="mini">${esc(p.t)}</p><p>${esc(p.said)}</p><p class="srcp">${p.src.map(s=>srcLink(c,s)).join('<br>')}</p>`}
function sideSystems(){const c=cur();
  side.innerHTML=`<p class="k">What they run today</p><h3>Systems of record</h3><div class="cols"><div>${Object.values(c.sy).slice(0,3).map(sysBlock).join('')}</div><div>${Object.values(c.sy).slice(3).map(sysBlock).join('')}</div></div>`}
function sysBlock(v){const c=cur();return `<p class="mini">${esc(v.t)}</p><p>${esc(v.s)} ${v.st==='stated'?'<span class="tag green">Publicly stated</span>':'<span class="tag gray">Typical, to confirm</span>'}</p>${v.src?`<p class="srcp">${srcLink(c,v.src)}</p>`:''}`}

/* ---- explore mode panels */
function exploreDefault(){const c=cur();clearRoute();
  now.className='now';
  now.innerHTML=`<div><p class="k">Explore · ${esc(c.name)}</p><h3>Select a sticky note, a use case or any block</h3>
  <p>A sticky note traces a strategy pillar to the blocks it depends on. A use case plays as a numbered route. The bottom row is ${esc(poss(c.name))} own systems; they are typical for this kind of operator and need confirming.</p></div>
  <div class="btns"><button type="button" class="bx primary" data-play="0">Play a use case${PLAY}</button></div>`;
  side.innerHTML=''}
function sidePillar(i){const c=cur(),p=c.pillars[i];
  const ucs=c.ucs.map((u,k)=>[u,k]).filter(([u])=>u.pillars.includes(p.id));
  const inSession=S.mode==='session';
  if(!inSession){now.className='now';now.innerHTML=`<div><p class="k">Strategy pillar ${i+1} of ${c.pillars.length}</p><h3>${esc(p.t)}</h3><p>${esc(p.asks)}</p></div>
  ${ucs.length?`<div class="btns"><button type="button" class="bx primary" data-play="${ucs[0][1]}">Play: ${esc(ucs[0][0].name)}${PLAY}</button></div>`:''}`}
  side.innerHTML=`${inSession?`<div class="acts" style="margin-bottom:16px">${c.pillars.map((q,k)=>`<button type="button" class="chip" data-pil="${k}" aria-pressed="${k===i}">${esc(q.t)}</button>`).join('')}</div>`:''}
  <div class="cols"><div><p class="k">Pillar ${i+1} of ${c.pillars.length}</p><h3>${esc(p.t)}</h3><p class="mini"><span class="tag gray">Strategy theme</span> What ${esc(c.name)} wants</p><p>${esc(p.said)}</p>
  <p class="srcp">${p.src.map(s=>srcLink(c,s)).join('<br>')}</p></div>
  <div><p class="mini"><span class="tag purple">Judgement</span> What it asks of the architecture</p><p>${esc(p.asks)}</p>
  <p class="mini">Building blocks it depends on</p><p>${p.n.map(n=>`<span class="tag blue">${esc(title(n))}</span>`).join('')}</p>
  ${ucs.length?`<p class="mini">Use cases for this pillar</p><div class="acts">${ucs.map(([u,k])=>`<button type="button" class="bx tertiary sm" data-play="${k}">${esc(u.name)}</button>`).join('')}</div>`:'<p class="mini">No use case yet for this pillar; see the roadmap.</p>'}</div></div>`}
function sideUc(){const c=cur(),u=c.ucs[S.uc];const n=u.steps.length,s=u.steps[S.step];
  const pn=u.pillars.map(id=>c.pillars.find(p=>p.id===id).t);
  const inSession=S.mode==='session';
  now.className='now walk';
  now.innerHTML=`<div><p class="k">${inSession?`Stage ${S.stage+1} of ${ST.length} · `:''}${esc(u.name)} · step ${S.step+1} of ${n} · ${esc(title(s.n))}</p><h3>${esc(s.t)}</h3><p class="story">${esc(s.s)}</p><details class="tech" ${S.tech?'open':''}><summary>Technical detail</summary><p>${esc(s.x)}</p>${linkDl(s,S.step>0?u.steps[S.step-1].n:null)}</details></div>
  <div class="btns"><button type="button" class="bx tertiary sm" data-deep="${s.n}">Deep dive: ${esc(title(s.n))}</button><button type="button" class="bx secondary sm" id="prev" ${S.step===0?'disabled':''}>Previous</button>
  <button type="button" class="bx danger sm" id="playb" aria-pressed="${!!S.timer}">${S.timer?'Pause'+PAUSE:(S.step===n-1?'Replay':'Play')+PLAY}</button>
  <button type="button" class="bx secondary sm" id="next" ${S.step===n-1?'disabled':''}>Next</button>
  ${inSession?`<button type="button" class="bx primary sm" id="sexp">Explore freely${ARROW}</button>`:''}</div>`;
  side.innerHTML=`${inSession?`<div class="acts" style="margin-bottom:16px">${c.ucs.map((x,k)=>`<button type="button" class="chip ucp" data-play="${k}" aria-pressed="${k===S.uc}">${esc(x.name)}</button>`).join('')}</div>`:''}
  <div class="cols"><div><p class="k">Use case · ${esc(pn.join(' · '))}</p><h3>${esc(u.name)}</h3><p class="mini">The story</p><p class="intro">${esc(u.intro)}</p><p class="mini">The question it answers</p><p class="q">${esc(u.q)}</p>
  <p class="mini">Outcome</p><p>${esc(u.outcome)}</p><p class="mini">Measure it with</p><ul class="kp">${u.kpis.map(k=>`<li>${esc(k)}</li>`).join('')}</ul>
  <p class="mini">Sample event (illustrative, made-up identifiers)</p><pre>${esc(JSON.stringify(u.sample,null,1))}</pre></div>
  <div><p class="mini">Route. Select a step to jump to it; the arrow keys also work.</p>
  <ol class="steps">${u.steps.map((s,i)=>`<li data-s="${i}" class="${i<S.step?'done':''}${i===S.step?' act':''}" ${i===S.step?'aria-current="step"':''}><span class="n">${i+1}</span><b>${esc(s.t)}</b><span class="on">${esc(title(s.n))}</span><span class="st">${esc(s.s)}</span><span class="x"><b>Technical:</b> ${esc(s.x)}</span><span class="lkd"><b>Source:</b> ${esc(s.f)}<br><b>Data:</b> ${esc(s.d)}<br><b>Via:</b> ${esc(s.v)}</span></li>`).join('')}</ol></div></div>`}
function sideNode(id){const c=cur();let h='',t='',k='',d='';
  if(D.nodes[id]){const n=D.nodes[id];k=layerName(n.l);t=n.t;d=c.roles[id]?`For ${c.name}: ${c.roles[id]}. ${n.d}`:n.d;
    const iu=c.inuse[id];
    h=`<p class="k">${esc(k)}</p><h3>${esc(n.t)}</h3><p class="mini">${esc(n.s)}</p><p>${D.heroes.includes(id)?'<span class="tag blue">IBM hero product</span>':''}${iu?`<span class="tag green">In use at ${esc(c.name)} today</span>`:''}</p>${iu?`<p class="srcp">${esc(iu)}</p>`:''}<p>${esc(n.d)}</p>`+(c.roles[id]?`<p class="mini">For ${esc(c.name)}</p><p><span class="tag purple">${esc(c.roles[id])}</span></p>`:'')+
      `<p class="mini">Source</p><p><a href="${esc(n.src[1])}">${esc(n.src[0])}</a></p>`}
  else if(c.sy[id]){const v=c.sy[id];k=`${c.name} system of record`;t=v.t;
    d=v.st==='stated'?'Named in a public source. It stays the system of record; IBM reads its events and returns decisions through its interfaces.':'Typical for this kind of operator. Confirm it in discovery.';
    h=`<p class="k">${esc(k)}</p><h3>${esc(v.t)}</h3><p class="mini">${esc(v.s)}</p><p>${v.st==='stated'?'<span class="tag green">Publicly stated</span>':'<span class="tag gray">Typical for this operator, to confirm</span>'}</p>${v.src?`<p class="srcp">${srcLink(c,v.src)}</p>`:''}`}
  else if(c.ch[id]){const v=c.ch[id];k='Customers, partners and staff';t=v.t;d=`${v.s}. People and organisations who start or receive the work in the use cases.`;h=`<p class="k">${esc(k)}</p><h3>${esc(t)}</h3><p>${esc(d)}</p>`}
  now.className='now';now.innerHTML=`<div><p class="k">${esc(k)}</p><h3>${esc(t)}</h3><p>${esc(d)}</p></div>`;
  const pil=c.pillars.map((p,i)=>[p,i]).filter(([p])=>p.n.includes(id));
  const ucs=c.ucs.map((u,k)=>[u,k]).filter(([u])=>u.steps.some(s=>s.n===id));
  let r='';
  if(pil.length)r+=`<p class="mini">Strategy pillars that depend on it</p><div class="acts">${pil.map(([p,i])=>`<button type="button" class="bx tertiary sm" data-pil="${i}">${esc(p.t)}</button>`).join('')}</div>`;
  if(ucs.length)r+=`<p class="mini">Use cases that pass through it</p><div class="acts">${ucs.map(([u,k])=>`<button type="button" class="bx tertiary sm" data-play="${k}">${esc(u.name)}</button>`).join('')}</div>`;
  if(!r)r='<p class="mini">Not used by this customer\u2019s pillars or use cases yet. Try another customer.</p>';
  side.innerHTML=`<div class="cols"><div>${h}<div class="acts"><button type="button" class="bx primary sm" data-deep="${id}">Open the deep dive</button></div></div><div>${r}</div></div>`}

/* ---- link details and component deep dive */
function linkDl(s,prev){return `<dl class="lnk"><div><dt>Data source${prev?` · from ${esc(title(prev))}`:''}</dt><dd>${esc(s.f)}</dd></div><div><dt>Data needed</dt><dd>${esc(s.d)}</dd></div><div><dt>How it arrives</dt><dd>${esc(s.v)}</dd></div></dl>`}
function conns(id){const c=cur(),inc=[],out=[];
  c.ucs.forEach((u,k)=>u.steps.forEach((s,i)=>{if(s.n!==id)return;
    inc.push({u,k,i,from:i>0?u.steps[i-1].n:null,s});
    const nx=u.steps[i+1];if(nx&&nx.n!==id)out.push({u,k,i:i+1,to:nx.n,s:nx})}));return {inc,out}}
function wrapLines(t,n){const w=t.split(' '),L=[];let l='';for(const x of w){if((l+' '+x).trim().length>n&&l){L.push(l);l=x}else l=(l+' '+x).trim()}if(l)L.push(l);return L.slice(0,3)}
function drill(id){const dd=D.deep[id],c=cur();let ins,parts,outs,name=title(id);
  const {inc,out}=conns(id);
  if(dd){ins=dd.ins;parts=dd.parts;outs=dd.outs}
  else{ins=[...new Set(inc.filter(x=>x.from).map(x=>title(x.from)))].slice(0,4);outs=[...new Set(out.map(x=>title(x.to)))].slice(0,4);
    const v=c.sy[id]||c.ch[id];parts=[[name,v?v.s:'']];if(!ins.length)ins=['(starts the flow)'];if(!outs.length)outs=['(ends the flow)']}
  const W=960,colW=210,midX=250,midW=460,bh=56,gap=12,ph=58,pg=10,cols=parts.length>3?2:1,pw=(midW-30-(cols-1)*pg)/cols;
  const rows=Math.ceil(parts.length/cols),midH=48+rows*(ph+pg)+10;
  const sideH=n=>n*bh+(n-1)*gap,H=Math.max(midH,sideH(ins.length),sideH(outs.length))+40;
  const my=(H-midH)/2,box=(x,y,w,h,t,sub,cl)=>{const L=wrapLines(t,Math.floor(w/7.4));let tx=L.map((l,j)=>`<text x="${x+12}" y="${y+20+j*15}" class="dt1">${esc(l)}</text>`).join('');
    if(sub){const S2=wrapLines(sub,Math.floor(w/6.6));tx+=S2.slice(0,2).map((l,j)=>`<text x="${x+12}" y="${y+20+L.length*15+j*13}" class="dt2">${esc(l)}</text>`).join('')}
    return `<rect x="${x}" y="${y}" width="${w}" height="${h}" class="${cl}"/>${tx}`};
  let g='',defs='<defs><marker id="dda" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#525252"/></marker></defs>';
  const col=(arr,x)=>{const y0=(H-sideH(arr.length))/2;return arr.map((t,i)=>({x,y:y0+i*(bh+gap),t}))};
  const L=col(ins,10),R=col(outs,W-10-colW);
  g+=`<rect x="${midX}" y="${my}" width="${midW}" height="${midH}" class="dmid"/><text x="${midX+14}" y="${my+26}" class="dth">${esc(name)}</text>`;
  parts.forEach((p,i)=>{const cx=midX+15+(i%cols)*(pw+pg),cy=my+44+Math.floor(i/cols)*(ph+pg);g+=box(cx,cy,pw,ph,p[0],p[1],'dpart')});
  L.forEach(b=>{g+=box(b.x,b.y,colW,bh,b.t,'','dio');g+=`<path d="M${b.x+colW} ${b.y+bh/2} C ${b.x+colW+20} ${b.y+bh/2}, ${midX-20} ${H/2}, ${midX} ${H/2}" class="dln" marker-end="url(#dda)"/>`});
  R.forEach(b=>{g+=box(b.x,b.y,colW,bh,b.t,'','dio');g+=`<path d="M${midX+midW} ${H/2} C ${midX+midW+20} ${H/2}, ${b.x-20} ${b.y+bh/2}, ${b.x} ${b.y+bh/2}" class="dln" marker-end="url(#dda)"/>`});
  return `<svg class="drill" viewBox="0 0 ${W} ${H}" role="img" aria-label="Drill-down architecture of ${esc(name)}">${defs}<text x="10" y="16" class="dcap">In</text><text x="${W-10-colW}" y="16" class="dcap">Out</text>${g}</svg>`}
let lastFocus=null;
function deepDive(id){const c=cur(),n=D.nodes[id],dd=D.deep[id],dlg=$('#dd');lastFocus=document.activeElement;
  const {inc,out}=conns(id);const k=n?layerName(n.l):(c.sy[id]?'Customer system of record':'Customers, partners and staff');
  const sub=n?n.s:(c.sy[id]||c.ch[id]||{}).s||'';const iu=c.inuse[id];
  const tags=(D.heroes.includes(id)?'<span class="tag blue">IBM hero product</span>':'')+(iu?`<span class="tag green">In use at ${esc(c.name)} today</span>`:'')+(c.roles[id]?`<span class="tag purple">For ${esc(c.name)}: ${esc(c.roles[id])}</span>`:'')+(c.sy[id]?'<span class="tag gray">Typical, to confirm</span>':'');
  const row=(x,dir)=>`<tr><td><button type="button" class="lnkb" data-goto="${x.k}:${x.i}">${esc(x.u.name)}</button><span class="stn">Step ${x.i+1}: ${esc(x.s.t)}</span></td><td>${dir==='in'?(x.from?esc(title(x.from)):'<i>starts here</i>'):esc(title(x.to))}</td><td>${esc(x.s.f)}</td><td>${esc(x.s.d)}</td><td>${esc(x.s.v)}</td></tr>`;
  const tbl=(arr,dir,h)=>arr.length?`<h4>${h}</h4><div class="ddtw"><table class="ddt"><thead><tr><th>Use case and step</th><th>${dir==='in'?'From':'To'}</th><th>Data source</th><th>Data needed</th><th>Interface</th></tr></thead><tbody>${arr.map(x=>row(x,dir)).join('')}</tbody></table></div>`:'';
  dlg.querySelector('.mbody').innerHTML=`<p class="k">${esc(k)} · technical deep dive</p><h2 id="ddh">${esc(title(id))}</h2><p class="mini">${esc(sub)}</p><p>${tags}</p>
   ${n?`<p>${esc(n.d)}</p>`:''}${iu?`<p class="srcp">${esc(iu)}</p>`:''}
   <h4>Drill-down architecture</h4>${drill(id)}
   ${dd?`<dl class="ddl"><div><dt>Deployment</dt><dd>${esc(dd.run)}</dd></div><div><dt>Interfaces and protocols</dt><dd>${esc(dd.api)}</dd></div><div><dt>Security and governance</dt><dd>${esc(dd.sec)}</dd></div><div><dt>Sizing and operating notes</dt><dd>${esc(dd.ops)}</dd></div></dl>`:''}
   ${dd&&dd.news?`<h4>New in 2026</h4><ul class="news">${dd.news.map(([t,st,sk])=>`<li><span class="tag ${/preview/i.test(st)?'warm':'green'}">${esc(st)}</span> ${esc(t)}${D.psrc[sk]?` · <a href="${esc(D.psrc[sk].u)}">source</a>`:''}</li>`).join('')}</ul>`:''}
   ${tbl(inc,'in',`Data coming in, in ${poss(c.name)} use cases`)}${tbl(out,'out',`Where it sends data next`)}
   ${!inc.length&&!out.length?`<p class="mini">No use case of ${esc(c.name)} passes through this block yet. Try another customer.</p>`:''}
   ${n?`<p class="mini">Product source</p><p><a href="${esc(n.src[1])}">${esc(n.src[0])}</a></p>`:''}`;
  dlg.hidden=false;document.body.classList.add('mopen');dlg.querySelector('.mclose').focus();setHash('deep-'+id)}
function closeDeep(){const dlg=$('#dd');if(dlg.hidden)return;dlg.hidden=true;document.body.classList.remove('mopen');if(lastFocus&&lastFocus.focus)lastFocus.focus()}
$('#dd').addEventListener('click',e=>{if(e.target.id==='dd'||e.target.closest('.mclose')){closeDeep();return}
  const b=e.target.closest('[data-goto]');if(b){const [k,i]=b.dataset.goto.split(':').map(Number);closeDeep();if(S.mode!=='explore')setMode('explore');selectUc(k,{autoplay:false});go(i);toBoard()}});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeDeep()},true);
document.addEventListener('click',e=>{const b=e.target.closest('[data-deep]');if(b){stopPlay();deepDive(b.dataset.deep)}});

/* ---- full screen */
const board=$('#architecture-board'),fsb=$('#fsb');
function fsOn(){return document.fullscreenElement===board||board.classList.contains('fs')}
function fsLabel(){const on=fsOn();fsb.setAttribute('aria-pressed',String(on));fsb.querySelector('span').textContent=on?'Exit full screen':'Full screen'}
fsb.addEventListener('click',()=>{if(fsOn()){if(document.fullscreenElement)document.exitFullscreen();board.classList.remove('fs');document.body.classList.remove('fsopen');fsLabel();return}
  if(board.requestFullscreen){board.requestFullscreen().then(fsLabel).catch(()=>{board.classList.add('fs');document.body.classList.add('fsopen');fsLabel()})}
  else{board.classList.add('fs');document.body.classList.add('fsopen');fsLabel()}});
document.addEventListener('fullscreenchange',fsLabel);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&board.classList.contains('fs')&&$('#dd').hidden){board.classList.remove('fs');document.body.classList.remove('fsopen');fsLabel()}});

/* ---- interactions */
function setMode(m){S.mode=m;stopPlay();
  $('#tab-s').setAttribute('aria-selected',String(m==='session'));$('#tab-e').setAttribute('aria-selected',String(m==='explore'));
  $('#progress').hidden=m!=='session';$('#exrow').hidden=m!=='explore';
  if(m==='session')setStage(S.stage);else{S.pillar=null;S.uc=null;showAll();exploreDefault();syncChips()}}
function syncChips(){$$('#pills .chip').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.p===S.pillar)));
  $$('#ucchips .chip').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.u===S.uc)))}
function selectPillar(i,o={}){stopPlay();S.uc=null;
  if(!o.session&&S.mode==='explore'&&S.pillar===i){S.pillar=null;syncChips();exploreDefault();return}
  S.pillar=i;drawTrace(i);sidePillar(i);syncChips()}
function selectUc(k,o={}){stopPlay();S.pillar=null;S.uc=k;S.step=0;syncChips();
  if(S.mode==='explore')setHash('uc-'+cur().ucs[k].id);
  drawRoute();sideUc();if(o.autoplay!==false&&!reduce)startPlay()}
function go(i){const u=cur().ucs[S.uc];S.step=Math.max(0,Math.min(u.steps.length-1,i));drawRoute();sideUc()}
function startPlay(){const n=cur().ucs[S.uc].steps.length;if(S.step===n-1)S.step=0;
  stopPlay();S.timer=setInterval(()=>{if(S.step>=n-1){stopPlay();sideUc();return}go(S.step+1)},2600);drawRoute();sideUc()}
function stopPlay(){if(S.timer){clearInterval(S.timer);S.timer=null}}

$('#cust').addEventListener('click',e=>{const b=e.target.closest('.stile');if(b){setCustomer(+b.dataset.c);$('#architecture').scrollIntoView({behavior:reduce?'auto':'smooth'})}});
$('#tab-s').addEventListener('click',()=>setMode('session'));
$('#tab-e').addEventListener('click',()=>setMode('explore'));
$('.tabs').addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const t=S.mode==='session'?'explore':'session';setMode(t);$(t==='session'?'#tab-s':'#tab-e').focus()}});
$('#progress').addEventListener('click',e=>{const b=e.target.closest('[data-stage]');if(b)setStage(+b.dataset.stage)});
$('#pills').addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)selectPillar(+b.dataset.p)});
$('#ucchips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)selectUc(+b.dataset.u)});
function panelClick(e){
  const p=e.target.closest('[data-play]');if(p){if(S.mode==='session'&&ST[S.stage].l!=='walk'){setStage(ST.length-1,{noPlay:true})}selectUc(+p.dataset.play,{session:S.mode==='session'});return}
  const q=e.target.closest('[data-pil]');if(q){if(S.mode==='session'&&ST[S.stage].l!=='trace'){setStage(ST.findIndex(s=>s.l==='trace'))}selectPillar(+q.dataset.pil,{session:S.mode==='session'});return}
  if(e.target.closest('#snext'))setStage(S.stage+1);
  else if(e.target.closest('#sback')||e.target.closest('#sback2'))setStage(S.stage-1);
  else if(e.target.closest('#sexp'))setMode('explore');
  else if(e.target.closest('#prev')){stopPlay();go(S.step-1)}
  else if(e.target.closest('#next')){stopPlay();go(S.step+1)}
  else if(e.target.closest('#playb')){if(S.timer){stopPlay();sideUc()}else startPlay()}
  else{const li=e.target.closest('.steps li');if(li){stopPlay();go(+li.dataset.s)}}}
side.addEventListener('click',panelClick);now.addEventListener('click',panelClick);
now.addEventListener('toggle',e=>{if(e.target.classList&&e.target.classList.contains('tech'))S.tech=e.target.open},true);
function nodeClick(g){const id=g.dataset.id;stopPlay();
  if(id.startsWith('st')){const i=+id.slice(2)-1;if(S.mode==='session'&&ST[S.stage].l!=='trace'&&ST[S.stage].l!=='st'){setStage(ST.findIndex(s=>s.l==='trace'))}
    if(S.mode==='session'&&ST[S.stage].l==='st')setStage(ST.findIndex(s=>s.l==='trace'));
    selectPillar(i,{session:S.mode==='session'});return}
  if(S.uc!==null){const u=cur().ucs[S.uc];const i=u.steps.findIndex(s=>s.n===id);if(i>=0){go(i);return}}
  if(S.mode==='session'&&(ST[S.stage].l==='walk'||ST[S.stage].l==='trace')){setMode('explore')}
  S.uc=null;S.pillar=null;clearRoute();syncChips();
  g.classList.add('sel');sideNode(id);deepDive(id)}
svg.addEventListener('click',e=>{const lb=e.target.closest('.lb[data-i]');if(lb){stopPlay();go(+lb.dataset.i);return}const h=e.target.closest('.flh');if(h){stopPlay();go(+h.dataset.i);return}const g=e.target.closest('.nd');if(g&&!g.classList.contains('hid'))nodeClick(g)});
svg.addEventListener('keydown',e=>{const g=e.target.closest('.nd');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();nodeClick(g)}});
svg.addEventListener('pointerover',e=>{const h=e.target.closest('.flh');if(h){const u=cur().ucs[S.uc];const i=+h.dataset.i,s=u.steps[i];
    tip.innerHTML=`<b>${esc(title(u.steps[i-1].n))} \u2192 ${esc(title(s.n))}</b><span class="tst">${esc(s.s)}</span><span class="tte">Data: ${esc(s.d)}<br>Via: ${esc(s.v)}</span>`;tip.hidden=false;return}
  const g=e.target.closest('.nd');if(!g||g.classList.contains('hid')){tip.hidden=true;return}const id=g.dataset.id,c=cur();
  const t=title(id),r=id.startsWith('st')?'Select to trace this pillar':(c.roles[id]||(c.sy[id]?(c.sy[id].st==='stated'?'Publicly stated system':'Typical system, to confirm'):(c.ch[id]?c.ch[id].s:(D.nodes[id]||{}).s)));
  tip.innerHTML=`<b>${esc(t)}</b>${esc(r||'')}`;tip.hidden=false});
svg.addEventListener('pointermove',e=>{if(tip.hidden)return;const x=Math.min(innerWidth-300,e.clientX+14);tip.style.left=x+'px';tip.style.top=(e.clientY+16)+'px'});
svg.addEventListener('pointerleave',()=>tip.hidden=true);
document.addEventListener('keydown',e=>{if(/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)||document.activeElement.closest('.tabs'))return;
  if(S.uc!==null){if(e.key==='ArrowRight'){stopPlay();go(S.step+1)}else if(e.key==='ArrowLeft'){stopPlay();go(S.step-1)}}
  else if(S.mode==='session'){const r=$('#architecture').getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0){if(e.key==='ArrowRight')setStage(S.stage+1);else if(e.key==='ArrowLeft')setStage(S.stage-1)}}});

/* ---- sections below the board */
function renderSections(){const c=cur();
  $$('.stile').forEach((b,i)=>b.style.setProperty('--cc',D.customers[i].accent));
  $('#pgrid').innerHTML=c.pillars.map((p,i)=>`<article class="pc"><span class="pn">${String(i+1).padStart(2,'0')}</span><h3>${esc(p.t)}</h3>
    <div class="said"><span class="lab"><span class="tag gray">Strategy theme</span> What ${esc(c.name)} wants</span><p>${esc(p.said)}</p><p class="srcs">${p.src.map(s=>srcLink(c,s)).join('<br>')}</p></div>
    <div class="asks"><span class="lab"><span class="tag purple">Judgement</span> What it asks of the architecture</span><p>${esc(p.asks)}</p></div>
    <div class="go"><button type="button" class="bx ghost" data-showp="${i}">Trace on the board${ARROW}</button></div></article>`).join('');
  $('#ucgrid').innerHTML=c.ucs.map((u,k)=>{const route=[];u.steps.forEach(s=>{if(route[route.length-1]!==s.n)route.push(s.n)});
    return `<article class="uc"><p class="who">${esc(u.pillars.map(id=>c.pillars.find(p=>p.id===id).t).join(' · '))}</p><h3>${esc(u.name)}</h3><p class="q">${esc(u.q)}</p>
    <ol class="route" aria-label="Route">${route.map(n=>`<li><span class="tag ${D.nodes[n]?'blue':'gray'}">${esc(title(n))}</span></li>`).join('')}</ol>
    <p class="out">${esc(u.outcome)}</p><p class="kpis"><b>Measure:</b> ${esc(u.kpis.join('; '))}</p>
    <button type="button" class="bx primary" data-showu="${k}">Play the route${PLAY}</button></article>`}).join('');
  const L=D.ibm;let max=0;const cells=c.pillars.map(p=>{const ucn=c.ucs.filter(u=>u.pillars.includes(p.id)).flatMap(u=>u.steps.map(s=>s.n));
    return L.map(l=>{const ids=[...new Set([...p.n,...ucn])].filter(id=>D.nodes[id]&&D.nodes[id].l===l);
      const w=ids.reduce((a,id)=>a+(p.n.includes(id)?2:0)+ucn.filter(x=>x===id).length,0);max=Math.max(max,w);return {ids,w,core:p.n}})});
  $('#mx').innerHTML=`<thead><tr><th scope="col">Pillar</th>${L.map(l=>`<th scope="col" class="l-${l}">${esc(layerName(l))}</th>`).join('')}</tr></thead><tbody>`+
    c.pillars.map((p,i)=>`<tr><th scope="row">${esc(p.t)}</th>${cells[i].map((x,j)=>x.ids.length?`<td class="l-${L[j]}" style="--v:${(x.w/max).toFixed(2)}">${x.ids.map(id=>`<span>${x.core.includes(id)?'<b>':''}${esc(D.nodes[id].t)}${x.core.includes(id)?'</b>':''}</span>`).join('')}</td>`:`<td class="empty l-${L[j]}"><span class="sr">none</span></td>`).join('')}</tr>`).join('')+'</tbody>';
  $('#rm').innerHTML=c.roadmap.map(r=>`<div class="rmc"><h3>${esc(r.h)}</h3><ul>${r.items.map(i=>`<li>${esc(i)}</li>`).join('')}</ul></div>`).join('');
  $('#cx').innerHTML=c.coexist.map(x=>`<article class="cxc"><h3>${esc(x.who)}</h3><p>${esc(x.what)}</p><p class="s">${x.src.map(s=>srcLink(c,s)).join('<br>')}</p><p><b>Where IBM fits:</b> ${esc(x.fit)}</p></article>`).join('');
}
function toBoard(){$('#architecture-board').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})}
document.addEventListener('click',e=>{const a=e.target.closest('[data-showp]');if(a){if(S.mode!=='explore')setMode('explore');S.pillar=null;selectPillar(+a.dataset.showp);toBoard();return}
  const b=e.target.closest('[data-showu]');if(b){if(S.mode!=='explore')setMode('explore');selectUc(+b.dataset.showu);toBoard()}});

/* ---- start */
function fromHash(){const h=decodeURIComponent(location.hash.slice(1));
  if(h.startsWith('uc-')){const id=h.slice(3);for(let k=0;k<D.customers.length;k++){const i=D.customers[k].ucs.findIndex(u=>u.id===id);
    if(i>=0){S.mode='explore';setCustomer(k,{keepHash:true});setMode('explore');selectUc(i,{autoplay:false});return true}}}
  if(h.startsWith('deep-')&&D.nodes[h.slice(5)]){setCustomer(0,{keepHash:true});deepDive(h.slice(5));return true}
  if(h.startsWith('c-')){const k=D.customers.findIndex(c=>c.id===h.slice(2));if(k>=0){setCustomer(k,{keepHash:true});return true}}
  return false}
if(!fromHash())setCustomer(0,{keepHash:true});
window.addEventListener('hashchange',fromHash);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{fitAll();placeStickies()});
})();
