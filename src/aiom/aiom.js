/* AI Operating Model page: draws the map (the customer's agent estate in the centre, IBM around it),
   the details drawer, pillar filter, gap highlights, platform connections and request walks. */
(function(){
'use strict';
const D=JSON.parse(document.getElementById('odata').textContent);
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const NS='http://www.w3.org/2000/svg';
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const svg=$('#omap');
const PCOL=Object.fromEntries(D.pillars.map(p=>[p[0],p[2]]));
const PNAME=Object.fromEntries(D.pillars.map(p=>[p[0],p[1]]));
const ACOL=Object.fromEntries(D.areas.map(a=>[a[0],a[3]]));
const ANAME=Object.fromEntries(D.areas.map(a=>[a[0],a[1]]));
const EST=Object.fromEntries(D.est.map(e=>[e.id,e]));
const NAME=id=>(D.n[id]||D.cust[id]||EST[id]||{}).t||id;
const S={pill:'',hl:new Set(),sel:null,plat:null,walk:null,step:0,ind:D.inds[0][0],timer:null};

/* ---------------------------------------------------------------- layout */
const W=1480,H=1180;
const R={ // area rectangles
  users:[20,16,1440,60],
  build:[20,96,290,204],trust:[330,96,820,204],models:[1170,96,290,204],
  data:[20,320,290,500],cp:[330,320,820,500],action:[1170,320,290,500],
  dsrc:[20,840,290,200],ops:[330,840,820,200],sor:[1170,840,290,200],
  found:[20,1060,1440,112]};
const pos={};
const byArea=a=>Object.keys(D.n).filter(k=>D.n[k].a===a);
function row(ids,[x,y,w,h],top=38,pad=12){const n=ids.length,bw=(w-pad*(n+1))/n;ids.forEach((id,i)=>pos[id]=[x+pad+i*(bw+pad),y+top,bw,h-top-pad]);}
function col(ids,[x,y,w,h],top=44,pad=10){const n=ids.length,bh=(h-top-pad*n)/n;ids.forEach((id,i)=>pos[id]=[x+pad,y+top+i*(bh+pad),w-2*pad,bh]);}
row(byArea('trust'),R.trust,46);
col(byArea('build'),R.build);
col(['mdl',...byArea('models')],R.models);
col(byArea('data'),R.data);
col(byArea('action'),R.action);
row(byArea('ops'),R.ops,46);
row([...byArea('found'),'cloud'],R.found,44,10);
pos.users=[R.users[0]+180,R.users[1]+10,R.users[2]-200,R.users[3]-20];
pos.dsrc=[R.dsrc[0]+10,R.dsrc[1]+44,R.dsrc[2]-20,R.dsrc[3]-54];
pos.sor=[R.sor[0]+10,R.sor[1]+44,R.sor[2]-20,R.sor[3]-54];
// control plane: four capabilities along the top, four along the bottom, the estate between
const cpn=byArea('cp'),[cx,cy,cw,ch]=R.cp;
const half=Math.ceil(cpn.length/2);
row(cpn.slice(0,half),[cx+8,cy+40,cw-16,70],0,10);
row(cpn.slice(half),[cx+8,cy+ch-80,cw-16,70],0,10);
const EB=[cx+28,cy+124,cw-56,ch-218]; // estate box
{const ids=D.est.map(e=>e.id),cols=3,rows=Math.ceil(ids.length/cols),pad=12,top=38;
 const bw=(EB[2]-pad*(cols+1))/cols,bh=(EB[3]-top-pad*(rows+1))/rows;
 ids.forEach((id,i)=>{const r=Math.floor(i/cols),c=i%cols;pos[id]=[EB[0]+pad+c*(bw+pad),EB[1]+top+pad+r*(bh+pad),bw,bh];});}

/* ---------------------------------------------------------------- drawing helpers */
function el(tag,attrs,parent){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e;}
function wrap(t,max){const out=[];let cur='';for(const w of String(t).split(' ')){if((cur+' '+w).trim().length>max&&cur){out.push(cur);cur=w}else cur=(cur+' '+w).trim()}if(cur)out.push(cur);return out;}
function text(p,x,y,lines,cls,lh){lines.forEach((l,i)=>{const t=el('text',{x,y:y+i*lh,class:cls},p);t.textContent=l;});return lines.length;}

const defs=el('defs',{},svg);
[['d','#d02670'],['c','#6929c4'],['t','#eb6200'],['p','#6929c4']].forEach(([k,c])=>{const m=el('marker',{id:'oa-'+k,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:7,markerHeight:7,orient:'auto-start-reverse'},defs);el('path',{d:'M0 0L10 5L0 10z',fill:c},m);});
const gA=el('g',{class:'gareas'},svg),gN=el('g',{class:'gnodes'},svg),gE=el('g',{class:'gedges'},svg),gO=el('g',{class:'gover'},svg);

// areas
const AREA_OF={users:'users',dsrc:'dsrc',sor:'sor'};
function area(key,title,sub,color,cust){const [x,y,w,h]=R[key];const g=el('g',{class:'oarea'+(cust?' cust':'')},gA);
  el('rect',{x,y,width:w,height:h,rx:4,class:'oab',style:`--c:${color}`},g);
  if(!cust)el('rect',{x,y,width:w,height:4,fill:color},g);
  const t=el('text',{x:x+12,y:y+20,class:'oat'},g);t.textContent=title.toUpperCase();
  if(sub){const s=el('text',{x:x+12,y:y+35,class:'oas'},g);s.textContent=sub;}}
area('users','Yours','',"#8d8d8d",true);
{const t=el('text',{x:32,y:52,class:'oat'},gA);t.textContent='PEOPLE AND CHANNELS';}
D.areas.forEach(([k,t,s,c])=>{if(R[k])area(k,t.split(':')[0],R[k][2]>=400?s:'',c);});
area('dsrc','Yours: data','',"#8d8d8d",true);area('sor','Yours: systems of record','',"#8d8d8d",true);

// control plane frame
{const g=el('g',{class:'ocp',tabindex:0,role:'button','aria-label':'watsonx Orchestrate agentic control plane: details','data-cp':'1'},gA);
 el('rect',{x:cx,y:cy,width:cw,height:ch,rx:8,class:'ocpb'},g);
 const t=el('text',{x:cx+16,y:cy+24,class:'ocpt'},g);t.textContent=D.cp.t;
 const s=el('text',{x:cx+cw-16,y:cy+24,class:'ocps','text-anchor':'end'},g);s.textContent='agents stay on their own platforms';
 g.addEventListener('click',e=>{if(e.target.closest('.on'))return;openCP()});g.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target===g)openCP()});}
// estate box
{const g=el('g',{class:'oest'},gA);el('rect',{x:EB[0],y:EB[1],width:EB[2],height:EB[3],rx:6,class:'oestb'},g);
 const t=el('text',{x:EB[0]+14,y:EB[1]+24,class:'oestt'},g);t.textContent='YOUR AGENT ESTATE · keeps its platforms, models and strengths';}
// labels on the frame edges: what flows between the control plane and each area
[[cx+cw/2,cy-10,'policy, identity, evidence ↑',0],[cx-10,cy+ch/2,'← context over MCP',-90],[cx+cw+10,cy+ch/2,'governed actions →',90],[cx+cw/2,cy+ch+10,'telemetry and cost ↓',0]].forEach(([x,y,l,rot])=>{
  const g=el('g',{class:'oedge',transform:`rotate(${rot} ${x} ${y})`},gE);const w=l.length*6.4+18;
  el('rect',{x:x-w/2,y:y-10,width:w,height:20,rx:10},g);const t=el('text',{x,y:y+4,'text-anchor':'middle'},g);t.textContent=l;});

// nodes
function node(id){const [x,y,w,h]=pos[id];const ibm=D.n[id],est=EST[id],cust=D.cust[id];
  const kind=ibm?(ibm.a==='cp'?'cpn':'ibm'):est?'est':'cust';
  const g=el('g',{class:'on '+kind+(ibm&&ibm.feat?' feat':''),'data-id':id,tabindex:0,role:'button','aria-label':NAME(id)+': details'},gN);
  const col=ibm?PCOL[ibm.p]:'#8d8d8d';
  el('rect',{x,y,width:w,height:h,rx:kind==='cpn'?16:3,class:'onb',style:`--c:${col}`},g);
  if(kind==='ibm')el('rect',{x,y,width:4,height:h,fill:col,class:'ons'},g);
  const it=ibm||est||cust;const big=h>=70&&w>=140;
  const cpw=kind==='cpn';const fs=cpw?12.5:13;const cw=Math.max(10,Math.floor((w-(kind==='ibm'?20:16))/(fs*0.56)));
  let tl=wrap(it.t,cw);const maxT=cpw?2:h<60?2:3;if(tl.length>maxT){tl=tl.slice(0,maxT);tl[maxT-1]=tl[maxT-1].replace(/\W*\w*$/,'')+'…';}
  const tx=x+(kind==='ibm'?12:cpw?w/2:10);
  const anchor=cpw?{'text-anchor':'middle'}:{};
  const lh=fs+3;
  const sl=wrap(it.s,Math.floor((w-(kind==='ibm'?20:16))/6.1));
  const avail=Math.floor((h-20-tl.length*lh)/14);
  const subN=Math.max(0,Math.min(sl.length,avail));
  const total=tl.length*lh+subN*14;
  let ty=cpw?y+h/2-total/2+fs-2:y+(h<56?h/2-total/2+fs-2:16+fs-2);
  if(!cpw&&h>=56&&total<h-24)ty=y+Math.max(16,(h-total)/2)+fs-4;
  if(w>600&&h<50){const t=el('text',{x:tx,y:y+h/2+5,class:'ont'},g);t.textContent=it.t;const t2=el('tspan',{class:'ons2',dx:12},t);t2.textContent=it.s;}
  else tl.forEach((l,i)=>{const t=el('text',{x:tx,y:ty+i*lh,class:'ont',...anchor},g);t.textContent=l;});
  if(!(w>600&&h<50))sl.slice(0,subN).forEach((l,i)=>{const t=el('text',{x:tx,y:ty+tl.length*lh+i*14,class:'ons2',...anchor},g);t.textContent=(i===subN-1&&subN<sl.length)?l.replace(/\W*\w*$/,'')+'…':l;});
  if(ibm&&ibm.feat){const r=el('g',{class:'ofeat'},g);el('rect',{x:x+w-44,y:y-8,width:40,height:16,rx:8},r);const t=el('text',{x:x+w-24,y:y+4,'text-anchor':'middle'},r);t.textContent='KEY';}
  if(kind==='ibm'&&w>100&&!ibm.feat){const b=el('circle',{cx:x+w-10,cy:y+10,r:4,fill:col,class:'opd'},g);el('title',{},b).textContent='IBM pillar: '+PNAME[ibm.p];}
  if(kind==='ibm'||kind==='cpn'){if(ibm.st&&/preview/i.test(ibm.st)&&!/generally available|GA;/i.test(ibm.st)){const p=el('text',{x:x+w-(kind==='ibm'?20:10),y:y+h-7,class:'oprev','text-anchor':'end'},g);p.textContent=/private preview/i.test(ibm.st)?'private preview':/tech preview/i.test(ibm.st)?'tech preview':'preview';}}
  el('g',{class:'obadge'},g);
  g.addEventListener('click',()=>pick(id));
  g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(id)}});
}
Object.keys(pos).forEach(node);

/* ---------------------------------------------------------------- geometry for links */
function ctr(id){const [x,y,w,h]=pos[id];return [x+w/2,y+h/2];}
function edgePt(id,tx,ty){const [x,y,w,h]=pos[id];const c=[x+w/2,y+h/2];const dx=tx-c[0],dy=ty-c[1];if(!dx&&!dy)return c;
  const sx=dx?(w/2)/Math.abs(dx):Infinity,sy=dy?(h/2)/Math.abs(dy):Infinity;const s=Math.min(sx,sy);return [c[0]+dx*s,c[1]+dy*s];}
function link(a,b,kind,cls,bend=0.12){const ca=ctr(a),cb=ctr(b);const p1=edgePt(a,cb[0],cb[1]),p2=edgePt(b,ca[0],ca[1]);
  const mx=(p1[0]+p2[0])/2,my=(p1[1]+p2[1])/2,dx=p2[0]-p1[0],dy=p2[1]-p1[1];const qx=mx-dy*bend,qy=my+dx*bend;
  return el('path',{d:`M${p1[0]} ${p1[1]}Q${qx} ${qy} ${p2[0]} ${p2[1]}`,class:'olk k-'+kind+' '+(cls||''),'marker-end':`url(#oa-${kind})`},gO);}

/* ---------------------------------------------------------------- state */
function apply(){
  $$('#omap .on').forEach(g=>{const id=g.dataset.id,n=D.n[id];
    g.classList.toggle('dim',!!S.pill&&(!n||n.p!==S.pill)&&!S.walk);
    g.classList.toggle('hl',S.hl.has(id));g.classList.toggle('sel',S.sel===id);});
  $$('#pfilter .chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.pf===S.pill)));
  $$('.otile').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.pill===S.pill)));
  svg.classList.toggle('walking',!!S.walk);svg.classList.toggle('hasHl',S.hl.size>0&&!S.walk);
}
function clearOver(){gO.innerHTML='';$$('#omap .obadge').forEach(b=>b.innerHTML='');$$('#omap .on').forEach(g=>g.classList.remove('cur','vis'));}
function reset(keepDrawer){stopPlay();S.hl.clear();S.sel=null;S.plat=null;S.walk=null;clearOver();$('#wnow').hidden=true;$$('#wlist .chip').forEach(c=>c.setAttribute('aria-pressed','false'));if(!keepDrawer)closeDrawer();apply();}

/* ---------------------------------------------------------------- drawer */
const drawer=$('#odrawer'),db=$('#odb');
function openDrawer(html){db.innerHTML=html;drawer.hidden=false;document.body.classList.add('dopen');drawer.scrollTop=0;db.querySelectorAll('[data-n]').forEach(b=>b.addEventListener('click',()=>pick(b.dataset.n)));
  db.querySelectorAll('[data-walk]').forEach(b=>b.addEventListener('click',()=>{const [ind,id]=b.dataset.walk.split('|');setInd(ind);startWalk(id)}));}
function closeDrawer(){drawer.hidden=true;document.body.classList.remove('dopen');}
$('#oclose').addEventListener('click',()=>{closeDrawer();S.sel=null;apply()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!drawer.hidden){closeDrawer();S.sel=null;apply()}});
const srcList=ks=>ks.length?`<h4>Sources</h4><ul class="dsrc">${ks.map(k=>`<li><a href="${esc(D.src[k][1])}" target="_blank" rel="noopener">${esc(D.src[k][0])}</a></li>`).join('')}</ul>`:'';
const nchip=id=>`<button type="button" class="ochip" data-n="${id}">${esc(NAME(id))}</button>`;
function walksWith(id){const out=[];for(const [ind,ws] of Object.entries(D.walks))for(const w of ws)if(w.steps.some(s=>s[0]===id))out.push([ind,w]);return out;}
const INDN=Object.fromEntries(D.inds);
function walkLinks(id){const ws=walksWith(id);return ws.length?`<h4>In these request walks</h4><p class="dws">${ws.map(([ind,w])=>`<button type="button" class="bx ghost sm" data-walk="${ind}|${w.id}">${esc(INDN[ind])}: ${esc(w.t)}</button>`).join('')}</p>`:'';}
function nodeHTML(id){const n=D.n[id];
  const plats=D.est.filter(e=>e.ibm.some(x=>x[0]===id));const gaps=D.gaps.filter(g=>g.fix.some(f=>f[0]===id));
  return `<p class="eyebrow">${esc(n.a==='cp'?'Control plane: watsonx Orchestrate':ANAME[n.a])}</p><h2>${esc(n.t)}</h2>
  <p class="dtags"><span class="tag" style="background:${PCOL[n.p]}22;color:#161616;border-left:3px solid ${PCOL[n.p]}">IBM pillar: ${esc(PNAME[n.p])}</span><span class="tag ${/generally available|GA;/i.test(n.st)?'green':/preview|planned|announced/i.test(n.st)?'warm':'green'}">${esc(n.st)}</span></p>
  <h4>The gap it fills</h4><p class="dgap">${esc(n.gap)}</p>
  <h4>What it does for your agents</h4><ul>${n.does.map(d=>`<li>${esc(d)}</li>`).join('')}</ul>
  <h4>Interfaces</h4><p>${n.ifc.map(i=>`<span class="tag gray">${esc(i)}</span>`).join('')}</p>
  ${plats.length?`<h4>How it connects to your platforms</h4><ul class="dpl">${plats.map(e=>`<li>${nchip(e.id)} ${esc(e.ibm.find(x=>x[0]===id)[1])}</li>`).join('')}</ul>`:''}
  ${gaps.length?`<h4>Gaps it helps fill</h4><ul>${gaps.map(g=>`<li><a href="#gaps" data-g="${g.id}">${esc(g.t)}</a></li>`).join('')}</ul>`:''}
  ${walkLinks(id)}
  ${n.prod?`<p class="dpa"><a class="bx secondary sm" href="products.html#${n.prod}">Product architecture: ${esc(D.prods[n.prod])}</a></p>`:''}
  ${srcList(n.src)}`;}
function platHTML(id){const e=EST[id];
  return `<p class="eyebrow">Your agent estate · not IBM</p><h2>${esc(e.t)}</h2><p class="dsub">${esc(e.s)}</p>
  <h4>What it does well</h4><p>${esc(e.n)}</p><h4>Where it stops in a mixed estate</h4><p>${esc(e.lim)}</p>
  <h4>What IBM adds around it</h4><ul class="dpl">${e.ibm.map(([n,h])=>`<li>${nchip(n)} ${esc(h)}</li>`).join('')}</ul>
  ${walkLinks(id)}
  <p class="dnote">Lines on the map show these connections. A connection is IBM-stated only where its source names this platform; otherwise it is an open-protocol pattern to confirm in discovery. Each IBM box lists its sources.</p>`;}
function custHTML(id){const c=D.cust[id];
  const notes={users:'Every request starts with a person or a system: staff, customers, partners, authorities, developers. IBM Verify, or the identity provider already in place, carries who they are into the request.',
    mdl:'The customer chooses its models per task, from any provider. Calls go through the Orchestrate AI Gateway; sensitive work can use models served on Red Hat OpenShift AI on the customer’s own GPUs. This page names no model family on purpose.',
    sor:'ERP, operations, passenger or ticketing, MRO, CRM and partner systems stay the systems of record. Agents change them only through approved actions: managed APIs and flows, behind a gateway, with approvals where needed.',
    dsrc:'Databases, events, documents and lakehouses stay where they are. Pipelines and the context layer bring them to agents with meaning, quality and permissions applied.',
    cloud:'The clouds and SaaS the customer already uses. Red Hat OpenShift and the IBM capabilities run on them as well as on premises.'};
  return `<p class="eyebrow">Yours · not IBM</p><h2>${esc(c.t)}</h2><p class="dsub">${esc(c.s)}</p><p>${esc(notes[id]||'')}</p>${walkLinks(id)}`;}
function openCP(){reset(true);S.hl=new Set(Object.keys(D.n).filter(k=>D.n[k].a==='cp'));apply();
  openDrawer(`<p class="eyebrow">IBM pillar: Agents</p><h2>${esc(D.cp.t)}</h2><p class="dsub">${esc(D.cp.s)}</p>
  <p>The control plane does not replace the customer's agent platforms. It registers their agents (over A2A, MCP or an OpenAI-compatible endpoint), gives each an Agent ID, routes requests between them, and applies one set of policies, guardrails, evaluations and traces to all of them.</p>
  <h4>Its capabilities on the map</h4><p class="ochips">${Object.keys(D.n).filter(k=>D.n[k].a==='cp').map(nchip).join('')}</p>
  <p class="dpa"><a class="bx secondary sm" href="products.html#${D.cp.prod}">Product architecture: ${esc(D.prods[D.cp.prod])}</a></p>${srcList(D.cp.src)}`);}
function pick(id){if(S.walk){const i=S.walk.steps.findIndex(s=>s[0]===id);if(i>=0){go(i);}}
  else{S.hl.clear();S.plat=null;clearOver();}
  S.sel=id;
  if(EST[id]&&!S.walk){S.plat=id;EST[id].ibm.forEach(([n])=>{S.hl.add(n);link(id,n,'p','plk',0.08)});S.hl.add(id);}
  apply();openDrawer(D.n[id]?nodeHTML(id):EST[id]?platHTML(id):custHTML(id));
  db.querySelectorAll('[data-g]').forEach(a=>a.addEventListener('click',()=>{closeDrawer();gShow(D.gaps.findIndex(g=>g.id===a.dataset.g))}));}

/* ---------------------------------------------------------------- filters, gaps, chips */
$$('#pfilter .chip').forEach(c=>c.addEventListener('click',()=>{S.pill=c.dataset.pf;apply()}));
$$('.otile').forEach(c=>c.addEventListener('click',()=>{S.pill=S.pill===c.dataset.pill?'':c.dataset.pill;apply();$('#map').scrollIntoView({behavior:'smooth'})}));
$('#oclear').addEventListener('click',()=>{S.pill='';reset()});
function showGap(gid){const g=D.gaps.find(x=>x.id===gid);reset(true);S.hl=new Set(g.fix.map(f=>f[0]));apply();
  openDrawer(`<p class="eyebrow">Gap ${D.gaps.indexOf(g)+1} of ${D.gaps.length}</p><h2>${esc(g.t)}</h2><p>${esc(g.risk)}</p><h4>IBM closes it with</h4><ul class="dpl">${g.fix.map(([n,h])=>`<li>${nchip(n)} ${esc(h)}</li>`).join('')}</ul>`);
  $('#map').scrollIntoView({behavior:'smooth'});}
$$('main .ochip, section .ochip').forEach(b=>b.addEventListener('click',()=>pick(b.dataset.n)));

/* ---------------------------------------------------------------- walks */
const KIND={data:'Data or request',ctl:'Control',tel:'Telemetry and cost'};
const KK={data:'d',ctl:'c',tel:'t'};
function setInd(ind){S.ind=ind;$$('#owalk .tab').forEach(t=>t.setAttribute('aria-selected',String(t.dataset.ind===ind)));
  $('#wlist').innerHTML=D.walks[ind].map(w=>`<button type="button" class="chip ucp" data-w="${w.id}" aria-pressed="false">${esc(w.t)}</button>`).join('');
  $$('#wlist .chip').forEach(c=>c.addEventListener('click',()=>{S.walk&&S.walk.id===c.dataset.w?reset():startWalk(c.dataset.w)}));}
$$('#owalk .tab').forEach(t=>t.addEventListener('click',()=>{reset();setInd(t.dataset.ind)}));
function startWalk(id){const w=D.walks[S.ind].find(x=>x.id===id);reset();S.walk=w;S.step=0;
  $$('#wlist .chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.w===id)));$('#wnow').hidden=false;
  openDrawer(`<p class="eyebrow">${esc(INDN[S.ind])} · request walk</p><h2>${esc(w.t)}</h2><p>${esc(w.intro)}</p><ol class="dsteps">${w.steps.map((s,i)=>`<li><button type="button" data-step="${i}"><b>${esc(s[1])}</b><small>${esc(NAME(s[0]))} · ${KIND[s[4]]}</small></button></li>`).join('')}</ol>
  <p class="dnote">Illustrative flow for a generic operator: systems are typical and need confirming in discovery.</p>`);
  db.querySelectorAll('[data-step]').forEach(b=>b.addEventListener('click',()=>go(+b.dataset.step)));
  go(0);$('#wnow').scrollIntoView({behavior:'smooth',block:'start'});}
function go(i){const w=S.walk;if(!w)return;S.step=Math.max(0,Math.min(i,w.steps.length-1));clearOver();
  const seen=new Map();
  w.steps.forEach((s,k)=>{if(k>S.step)return;const g=$(`#omap .on[data-id="${s[0]}"]`);g.classList.add(k===S.step?'cur':'vis');
    const b=g.querySelector('.obadge');const [x,y]=pos[s[0]];const n=(seen.get(s[0])||[]);n.push(k+1);seen.set(s[0],n);
    b.innerHTML='';const lab=n.join(','),bw=Math.max(22,lab.length*7+12);el('rect',{x:x-6,y:y-9,width:bw,height:20,rx:10,class:k===S.step?'bcur':''},b);const t=el('text',{x:x-6+bw/2,y:y+5,'text-anchor':'middle'},b);t.textContent=lab;
    if(k>0&&w.steps[k-1][0]!==s[0])link(w.steps[k-1][0],s[0],KK[s[4]],k===S.step?'act':'past');});
  const s=w.steps[S.step];
  $('#wk').textContent=`Step ${S.step+1} of ${w.steps.length} · ${NAME(s[0])} · ${KIND[s[4]]}`;$('#wt').textContent=s[1];$('#ws').textContent=s[2];
  $('#wd').innerHTML='<b>Technical detail:</b> '+esc(s[3]);
  $('#wprev').disabled=S.step===0;$('#wnext').textContent=S.step===w.steps.length-1?'Start again':'Next';
  db.querySelectorAll('[data-step]').forEach(b=>b.classList.toggle('on',+b.dataset.step===S.step));
  apply();}
$('#wprev').addEventListener('click',()=>go(S.step-1));
$('#wnext').addEventListener('click',()=>go(S.step===S.walk.steps.length-1?0:S.step+1));
$('#wstop').addEventListener('click',()=>reset());
function stopPlay(){if(S.timer){clearInterval(S.timer);S.timer=null}$('#wplay').setAttribute('aria-pressed','false');$('#wplay').textContent='Play';}
$('#wplay').addEventListener('click',()=>{if(S.timer){stopPlay();return}$('#wplay').setAttribute('aria-pressed','true');$('#wplay').textContent='Pause';
  S.timer=setInterval(()=>{if(!S.walk||S.step>=S.walk.steps.length-1){stopPlay();return}go(S.step+1)},3400);});
document.addEventListener('keydown',e=>{if(!S.walk||G.pres||e.target.closest('input,textarea,select'))return;
  if(e.key==='ArrowRight'){e.preventDefault();go(S.step+1)}else if(e.key==='ArrowLeft'){e.preventDefault();go(S.step-1)}});

/* ---------------------------------------------------------------- full screen */
const sec=$('#map'),ofs=$('#ofs');
function fsLabel(){const on=document.fullscreenElement===sec||sec.classList.contains('fs');ofs.setAttribute('aria-pressed',String(on));ofs.querySelector('span').textContent=on?'Exit full screen':'Full screen';}
ofs.addEventListener('click',()=>{if(document.fullscreenElement===sec){document.exitFullscreen();return}if(sec.classList.contains('fs')){sec.classList.remove('fs');fsLabel();return}
  if(sec.requestFullscreen)sec.requestFullscreen().catch(()=>{sec.classList.add('fs');fsLabel()});else{sec.classList.add('fs');fsLabel()}});
document.addEventListener('fullscreenchange',fsLabel);


/* ---------------------------------------------------------------- the gaps: board, viewer and presenter */
const TH=Object.fromEntries(D.themes.map(t=>[t[0],t]));
const G={i:0,pres:false};
const num=i=>String(i+1).padStart(2,'0');
$('#gboard').innerHTML=D.themes.map(([k,t,l,c])=>`<div class="gtheme" style="--tc:${c}"><p class="gtt">${esc(t)}</p><p class="gtl">${esc(l)}</p><ol>${D.gaps.map((g,i)=>g.th===k?`<li><button type="button" class="gbtn" data-gi="${i}" aria-pressed="false"><span>${num(i)}</span>${esc(g.t)}</button></li>`:'').join('')}</ol></div>`).join('');
$$('#gboard .gbtn').forEach(b=>b.addEventListener('click',()=>gShow(+b.dataset.gi)));
function miniMap(ids){const c=svg.cloneNode(true);c.removeAttribute('id');c.setAttribute('class','omap gmini hasHl');c.setAttribute('aria-hidden','true');
  c.querySelector('.gover').innerHTML='';c.querySelectorAll('.obadge').forEach(b=>b.innerHTML='');
  c.querySelectorAll('.on').forEach(g=>{g.removeAttribute('tabindex');g.classList.remove('sel','cur','vis','dim');g.classList.toggle('hl',ids.includes(g.dataset.id));
    const k=ids.indexOf(g.dataset.id);if(k>=0){const [x,y]=pos[g.dataset.id];const b=g.querySelector('.obadge');el('circle',{cx:x+2,cy:y+2,r:13,class:'gmb'},b);const t=el('text',{x:x+2,y:y+7,'text-anchor':'middle',class:'gmt'},b);t.textContent=k+1;}});
  return c;}
function gHTML(i,big){const g=D.gaps[i],th=TH[g.th];
  return `<div class="gv-top" style="--tc:${th[3]}"><p class="gv-k"><span class="gv-n">${num(i)}<small> / ${D.gaps.length}</small></span><span class="gv-th">${esc(th[1])}</span></p>
  <h3 class="gv-t">${esc(g.t)}</h3><blockquote class="gv-ask"><span>Ask the customer</span>${esc(g.ask)}</blockquote></div>
  <div class="gv-cols"><div class="gv-l">
   <div class="gv-blk gv-risk"><h4>Without an operating model</h4><p>${esc(g.risk)}</p></div>
   <div class="gv-blk gv-ex"><h4>What it looks like</h4><p>${esc(g.ex)}</p></div>
   <div class="gv-out"><h4>With IBM</h4><p>${esc(g.out)}</p><p class="gv-kpi"><b>Measure:</b> ${esc(g.kpi)}</p></div>
  </div><div class="gv-r"><h4>How IBM closes it</h4><ol class="gv-fix">${g.fix.map(([n,h],k)=>`<li style="--d:${k}"><span class="gv-fn">${k+1}</span><div><button type="button" class="gv-p" data-n="${n}" style="--pc:${PCOL[D.n[n].p]}">${esc(D.n[n].t)}</button><p>${esc(h)}</p></div></li>`).join('')}</ol>
   <div class="gv-map"></div>${big?'':`<p class="gv-act"><button type="button" class="bx ghost sm" data-showgap="${g.id}">Show on the full map</button></p>`}</div></div>`;}
function bindG(root,big){root.querySelectorAll('.gv-p').forEach(b=>b.addEventListener('click',()=>{if(big)gClose();pick(b.dataset.n)}));
  root.querySelectorAll('[data-showgap]').forEach(b=>b.addEventListener('click',()=>showGap(b.dataset.showgap)));
  root.querySelector('.gv-map').appendChild(miniMap(D.gaps[G.i].fix.map(f=>f[0])));}
function gShow(i){G.i=(i+D.gaps.length)%D.gaps.length;const v=$('#gview');
  v.innerHTML=gHTML(G.i,false)+`<div class="gv-nav"><button type="button" class="bx secondary sm" id="gvprev">Previous gap</button><button type="button" class="bx primary sm" id="gvnext">Next gap</button></div>`;
  v.style.setProperty('--tc',TH[D.gaps[G.i].th][3]);bindG(v,false);
  $('#gvprev').addEventListener('click',()=>gShow(G.i-1));$('#gvnext').addEventListener('click',()=>gShow(G.i+1));
  $$('#gboard .gbtn').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.gi===G.i)));
  if(G.pres)gStage();}
/* presenter: a dark full-screen stage, one gap per frame */
const stage=$('#gstage');
function gStage(){const b=$('#gsbody');b.innerHTML=gHTML(G.i,true);b.style.setProperty('--tc',TH[D.gaps[G.i].th][3]);bindG(b,true);b.classList.remove('anim');void b.offsetWidth;b.classList.add('anim');
  $('#gsdots').innerHTML=D.themes.map(([k,t,,c])=>`<span class="gsd" style="--tc:${c}"><em>${esc(t)}</em>${D.gaps.map((g,i)=>g.th===k?`<button type="button" data-gi="${i}" aria-label="Gap ${i+1}: ${esc(g.t)}" class="${i===G.i?'on':i<G.i?'past':''}"></button>`:'').join('')}</span>`).join('');
  $$('#gsdots button').forEach(x=>x.addEventListener('click',()=>gShow(+x.dataset.gi)));
  $('#gsprev').disabled=G.i===0;$('#gsnext').textContent=G.i===D.gaps.length-1?'Finish':'Next';}
function gOpen(i){G.pres=true;stage.hidden=false;document.body.classList.add('gsopen');gShow(i==null?G.i:i);if(stage.requestFullscreen)stage.requestFullscreen().catch(()=>{});$('#gsnext').focus();}
function gClose(){if(!G.pres)return;G.pres=false;stage.hidden=true;document.body.classList.remove('gsopen');if(document.fullscreenElement===stage)document.exitFullscreen().catch(()=>{});$('#gview').scrollIntoView({block:'nearest'});}
$('#gpres').addEventListener('click',()=>gOpen(0));
$('#gsprev').addEventListener('click',()=>gShow(G.i-1));
$('#gsnext').addEventListener('click',()=>{if(G.i===D.gaps.length-1)gClose();else gShow(G.i+1)});
$('#gsclose').addEventListener('click',gClose);
document.addEventListener('fullscreenchange',()=>{if(G.pres&&!document.fullscreenElement)gClose()});
document.addEventListener('keydown',e=>{if(!G.pres)return;
  if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){e.preventDefault();if(G.i<D.gaps.length-1)gShow(G.i+1)}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();gShow(G.i-1<0?0:G.i-1)}
  else if(e.key==='Escape'){e.preventDefault();gClose()}
  else if(e.key==='Home'){gShow(0)}else if(e.key==='End'){gShow(D.gaps.length-1)}});

/* spotlight */
$$('.spmap').forEach(b=>b.addEventListener('click',()=>{pick(b.dataset.n);$('#map').scrollIntoView({behavior:'smooth'})}));
$$('.spg').forEach(b=>b.addEventListener('click',()=>{gShow(+b.dataset.gi);$('#gview').scrollIntoView({behavior:'smooth',block:'start'})}));

/* ---------------------------------------------------------------- start */
gShow(0);
setInd(S.ind);apply();
const h=decodeURIComponent(location.hash.slice(1));
if(h.startsWith('w=')){const id=h.slice(2);for(const [ind,ws] of Object.entries(D.walks))if(ws.some(w=>w.id===id)){setInd(ind);startWalk(id)}}
else if(h.startsWith('n=')&&(D.n[h.slice(2)]||EST[h.slice(2)]))pick(h.slice(2));
else if(h.startsWith('gap=')&&D.gaps.some(g=>g.id===h.slice(4))){gShow(D.gaps.findIndex(g=>g.id===h.slice(4)));$('#gaps').scrollIntoView()}
})();
