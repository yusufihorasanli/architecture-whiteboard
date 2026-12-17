'use strict';
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const D=JSON.parse($('#dzdata').textContent);
const esc=x=>String(x==null?'':x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const CAT={};D.cat.forEach(c=>{CAT[c.id]=c});
const LNAME={};D.layers.forEach(l=>{LNAME[l[0]]=l[1]});
const LORDER=['ch','ai','au','mx','in','da','op','pl','sy'];
const LCOL={ch:'#6b7785',ai:'#6a3d9a',au:'#8a6a12',mx:'#2f7d3a',in:'#0b7a75',da:'#2a66b0',op:'#c45a12',pl:'#a32424',sy:'#8794a0',x:'#4a5a6c'};
const ROUTE='#17263a',CTL='#4b47a3',BAD='#a32424';
const CONN={};D.conn.forEach(e=>{CONN[e.a+'>'+e.b]=e});
const AVOID={};D.avoid.forEach(a=>{AVOID[a.a+'>'+a.b]=a});
const RUNTXT={any:'Not decided',cloud:'Managed cloud',self:'Self-managed',country:'In-country'};
const KEY='dzDesign',NW=196,NH=62;
/* flow tools: shapes for decisions, loops, merges and parallel paths */
const FLOW={
  f_start:{t:'Start or end',s:'where the flow begins or stops',d:'Start',sh:'pill',w:150,h:46,c:'#2f7d3a',f:'#e3f3e6'},
  f_step:{t:'Step',s:'an activity or task',d:'Step',sh:'round',w:170,h:56,c:'#33465a',f:'#ffffff'},
  f_dec:{t:'Decision',s:'a question with two or more answers',d:'Decision?',sh:'diamond',w:176,h:96,c:'#8a6a12',f:'#fbf1d0'},
  f_loop:{t:'Loop',s:'repeat for each item, or until done',d:'For each item',sh:'hex',w:184,h:60,c:'#2a66b0',f:'#eef3f8'},
  f_merge:{t:'Merge',s:'paths join again',d:'Merge',sh:'circle',w:40,h:40,c:'#33465a',f:'#ffffff'},
  f_par:{t:'Parallel split or join',s:'paths run at the same time',d:'Parallel',sh:'bar',w:176,h:14,c:'#17263a',f:'#17263a'},
  f_wait:{t:'Wait or timer',s:'a delay, a deadline or a schedule',d:'Wait',sh:'clock',w:52,h:52,c:'#4b47a3',f:'#f1f0f8'},
  f_data:{t:'Data store',s:'a database, a table or a topic',d:'Data store',sh:'cyl',w:150,h:70,c:'#0b7a75',f:'#e3f2f1'},
  f_doc:{t:'Document or form',s:'a file, a form or a report',d:'Document',sh:'doc',w:150,h:64,c:'#5d6b79',f:'#ffffff'},
  frame:{t:'Group',s:'a frame around related parts',d:'Group',sh:'frame',w:460,h:280,c:'#8794a0',f:'none'}};
const FLOWHELP={f_start:'Marks where the flow begins and where it stops.',f_step:'One activity: a task a person, a system or an agent does.',
  f_dec:'Ask a question here and draw one line per answer. The first line out is labelled Yes and the second No; change them in the line\'s label.',
  f_loop:'Repeats the steps after it for each item, or until a condition holds. Draw the steps it repeats, then a line from the last step back to the loop: it is drawn as a loop back.',
  f_merge:'Two or more paths join again here, for example after a decision.',f_par:'Paths that leave this bar run at the same time; a second bar where they meet waits for all of them.',
  f_wait:'The flow waits here: a delay, a deadline, a schedule or an event to arrive.',f_data:'Where the flow reads or writes data.',f_doc:'A document, form or report the flow produces or uses.',
  frame:'A frame around related parts. Moving the frame moves everything inside it.'};
/* detailed product architectures, from Product Architectures */
const PROD={};(D.prods||[]).forEach(p=>{PROD[p.id]=p});
const COMP={};(D.prods||[]).forEach(p=>{const ix=COMP[p.id]={};const walk=c=>{ix[c.id]=c;(c.k||[]).forEach(walk)};Object.values(p.comp).forEach(walk)});
const LANEC={users:'#6a3d9a',edge:'#0b7a75',ctl:'#7d79c4',run:'#2a66b0',state:'#2f7d3a',plat:'#5d6b79'};
const LANEN={};(D.lanes||[]).forEach(l=>{LANEN[l[0]]=l[1]});
const KCOL={data:ROUTE,ctl:CTL,bad:BAD,repl:'#0b7a75',obs:'#8794a0',flow:'#33465a',loop:'#2a66b0',drill:'#5d6b79'};
const KDASH={ctl:'6 4',bad:'2 4',repl:'9 3 2 3',obs:'2 4',loop:'7 4',drill:'3 3'};
const KNAME={data:'Data flow',ctl:'Control link',repl:'Replication or backup',obs:'Telemetry or events',flow:'Flow',loop:'Loop back',drill:'Detail'};
const AUTOKEY='dzAutoDetail';let autoDetail=true;try{autoDetail=localStorage.getItem(AUTOKEY)!=='off'}catch(e){}
const svg=$('#dzsvg'),cam=$('#dzcam');

/* ---------------------------------------------------------------- document */
const blank=()=>({v:1,gap:40,title:'',run:'any',note:'',nodes:[],edges:[],seq:1,lanes:false,from:''});
let doc=blank(),sel=null,selE=null,view={x:40,y:30,k:.8},tab='guide',connectMode=false,connFrom=null,drag=null;
let UNDO=[],REDO=[],last=JSON.stringify(doc),saveT=0;
const byId=id=>doc.nodes.find(n=>n.id===id);
const onCanvas=cid=>doc.nodes.find(n=>n.cid===cid);
const nid=()=>'n'+(doc.seq++),eid=()=>'e'+(doc.seq++);
const isIBM=n=>n&&CAT[n.cid]&&D.ibm.includes(CAT[n.cid].l);
function msg(t){$('#dzmsg').textContent=t}

function commit(){const s=JSON.stringify(doc);if(s!==last){UNDO.push(last);if(UNDO.length>150)UNDO.shift();REDO=[];last=s;save()}render();panel();palette()}
function restore(s){doc=JSON.parse(s);last=s;if(sel&&!byId(sel))sel=null;if(selE&&!doc.edges.some(e=>e.id===selE))selE=null;syncBar();save();render();panel();palette()}
function undo(){if(!UNDO.length)return;REDO.push(last);restore(UNDO.pop())}
function redo(){if(!REDO.length)return;UNDO.push(last);restore(REDO.pop())}
function replaceDoc(d,note){UNDO.push(last);REDO=[];doc=Object.assign(blank(),d);last=JSON.stringify(doc);sel=null;selE=null;syncBar();save();render();panel();palette();fit();if(note)msg(note)}
function save(){clearTimeout(saveT);saveT=setTimeout(()=>{try{localStorage.setItem(KEY,last);const d=new Date();msg('Saved in this browser at '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')+'.')}catch(e){msg('This browser did not let the page save. Export a design file to keep your work.')}},400)}
function syncBar(){$('#dztitle').value=doc.title||'';$('#dzrun').value=doc.run||'any'}
function ubtn(){$('#dzundo').disabled=!UNDO.length;$('#dzredo').disabled=!REDO.length;$('#dzdel').disabled=!(sel||selE)}

/* ---------------------------------------------------------------- knowledge */
function verdict(a,b){const A=byId(a),B=byId(b);if(!A||!B)return{k:'none'};const ca=A.cid,cb=B.cid;
  if(!CAT[ca]||!CAT[cb])return{k:'free'};
  const f=CONN[ca+'>'+cb],r=CONN[cb+'>'+ca],av=AVOID[ca+'>'+cb];
  if(f)return{k:f.k==='ctl'?'ctl':'ok',e:f,av:av||null};
  if(av)return{k:av.lvl==='avoid'?'bad':'caution',av,rev:r||null};
  if(r)return{k:'rev',e:r};
  return{k:'none',route:route(ca,cb)}}
function route(ca,cb){if(ca===cb)return null;const prev={[ca]:null},q=[ca];
  while(q.length){const x=q.shift();if(x===cb)break;D.conn.forEach(e=>{if(e.k==='data'&&e.a===x&&!(e.b in prev)){prev[e.b]=x;q.push(e.b)}})}
  if(!(cb in prev))return null;const p=[];let x=prev[cb];while(x&&x!==ca){p.unshift(x);x=prev[x]}return p.length&&p.length<=3?p:null}
function runs(cid){return (CAT[cid]&&CAT[cid].run)||{runs:'any'}}
function runIssue(n){const R=runs(n.cid);if(!R||R.runs==='any'||doc.run==='any')return null;
  if((doc.run==='self'||doc.run==='country')&&R.runs==='cloud')return{lvl:'warn',t:'Managed cloud only',d:(R.alt?'Self-managed route: '+R.alt+'. ':'')+'This block is offered as a managed service only, so it does not run where this design runs.'};
  if(doc.run==='cloud'&&R.runs==='self')return{lvl:'info',t:'Software you run',d:'Not offered as a managed service: in a cloud design you run it yourself, in your own cloud account.'};
  return null}
function depList(cid){return(D.deps[cid]||[]).map(d=>{const alts=d[0].split('|');return{alts,lvl:d[1],why:d[2],on:alts.map(onCanvas).find(Boolean)}})}

/* ---------------------------------------------------------------- adding */
function sizeFor(cid){return FLOW[cid]?[FLOW[cid].w,FLOW[cid].h]:cid==='note'?[180,92]:[NW,NH]}
function rowY(l){const i=LORDER.indexOf(l);return 40+(i<0?LORDER.length:i)*112}
function hits(x,y,w,h,skip){return doc.nodes.some(n=>n!==skip&&n.l!=='frame'&&x<n.x+n.w+14&&x+w+14>n.x&&y<n.y+n.h+14&&y+h+14>n.y)}
function freeAt(x,y,w,h){for(let i=0;i<60;i++){const dx=(i%6)*(w+24),dy=Math.floor(i/6)*(h+26);if(!hits(x+dx,y+dy,w,h))return[x+dx,y+dy]}return[x,y]}
function centre(){const r=svg.getBoundingClientRect();return[(r.width/2-view.x)/view.k,(r.height/2-view.y)/view.k]}
function mk(cid,o){o=o||{};const c=CAT[cid],[w,h]=sizeFor(cid);
  const F=FLOW[cid];const n={id:nid(),cid,t:o.t||(c?c.t:F?F.d:cid==='note'?'Note':'Your own part'),s:o.s!=null?o.s:(c?c.s:''),l:c?c.l:F?(cid==='frame'?'frame':'flow'):(cid==='note'?'note':'x'),x:0,y:0,w,h,later:false,note:''};
  let x,y;if(o.at){[x,y]=o.at}else if(doc.lanes&&c){y=rowY(c.l);const row=doc.nodes.filter(m=>Math.abs(m.y-y)<60);x=row.length?Math.max(...row.map(m=>m.x+m.w))+(doc.gap||40):180;y+=(112-NH)/2-8}
  else{const [cx,cy]=o.near||centre();x=cx-w/2;y=cy-h/2}
  [n.x,n.y]=!o.exact&&cid!=='frame'&&hits(x,y,w,h)?freeAt(x,y,w,h):[x,y];n.x=Math.round(n.x);n.y=Math.round(n.y);doc.nodes.push(n);return n}
function addBlock(cid,o){o=o||{};const ex=CAT[cid]&&cid!=='sys'&&cid!=='chan'&&onCanvas(cid);if(ex&&!o.dup){sel=ex.id;selE=null;reveal(ex);commit();msg(CAT[cid].t+' is already on the canvas.');return ex}
  const n=mk(cid,o);if(o.select!==false){sel=n.id;selE=null}hideEmpty();
  if(o.palette&&autoDetail&&CAT[cid]&&CAT[cid].prod.length){const F=expandProduct(CAT[cid].prod[0][0],{from:n});if(F)msg(`Added ${CAT[cid].t} with the detailed architecture of ${PROD[F.prod].n} below it. Turn this off above the list.`)}
  if(o.commit!==false){commit();reveal(n)}return n}
function connected(a,b){return doc.edges.find(e=>(e.a===a&&e.b===b)||(e.a===b&&e.b===a))}
function reaches(a,b){const seen=new Set([a]),q=[a];while(q.length){const x=q.shift();if(x===b)return true;doc.edges.forEach(e=>{if(e.a===x&&e.k!=='drill'&&!seen.has(e.b)){seen.add(e.b);q.push(e.b)}})}return false}
function flowKind(a,b){const A=byId(a),B=byId(b);if(!A||!B||(A.l!=='flow'&&B.l!=='flow'))return null;return reaches(b,a)||(B.cid==='f_loop'&&doc.edges.some(e=>e.a===B.id))?'loop':'flow'}
function decLabel(a){const A=byId(a);if(!A||A.cid!=='f_dec')return null;const n=doc.edges.filter(e=>e.a===a).length;return n===0?'Yes':n===1?'No':''}
/* ---------------------------------------------------------------- detailed product architectures */
function freeRect(x,y,w,h,skip){const clash=(X,Y)=>doc.nodes.some(n=>n!==skip&&!(skip&&n.grp===skip.id)&&X<n.x+n.w+30&&X+w+30>n.x&&Y<n.y+n.h+30&&Y+h+30>n.y);
  for(let i=0;i<80;i++){const Y=y+i*40;if(!clash(x,Y))return[x,Y]}return[x,y+80*40]}
function rootFrame(n){let x=n;while(x&&x.grp){const p=byId(x.grp);if(!p)break;x=p}return x}
function expandProduct(pid,o){o=o||{};const P=PROD[pid];if(!P)return null;
  const ex=doc.nodes.find(n=>n.l==='frame'&&n.prod===pid&&!n.part);if(ex){if(o.from&&!connected(o.from.id,ex.id))addEdge(o.from.id,ex.id,{k:'drill',l:'detailed architecture'});return ex}
  const lanes=D.lanes.map(l=>l[0]).filter(l=>P.nodes.some(n=>n.lane===l)),LW=150,CW=200,BW=178,BH=58,LH=110,HD=40,W=LW+6*CW+10,H=HD+lanes.length*LH+2;
  let at=o.at;if(!at&&o.from)at=[o.from.x-40,o.from.y+o.from.h+70];if(!at){const [cx,cy]=centre();at=[cx-W/2,cy-H/2]}
  const [x,y]=freeRect(Math.round(at[0]),Math.round(at[1]),W,H);
  const F={id:nid(),cid:'frame',l:'frame',prod:pid,t:P.n,s:(P.v?P.v+' · ':'')+'detailed architecture',x,y,w:W,h:H,lanes:lanes.map((l,i)=>[l,HD+i*LH,LH]),later:false,note:''};doc.nodes.push(F);
  const map={};P.nodes.forEach(r=>{const n={id:nid(),cid:'rc',l:'rc',lane:r.lane,prod:pid,ref:r.ref||'',grp:F.id,t:r.n,s:r.s,x:Math.round(x+LW+r.col*CW+(CW-BW)/2),y:y+HD+lanes.indexOf(r.lane)*LH+(LH-BH)/2,w:BW,h:BH,later:false,note:''};doc.nodes.push(n);map[r.id]=n});
  P.links.forEach(([a,b,t,k],i)=>{doc.edges.push({id:eid(),a:map[a].id,b:map[b].id,k,l:t,num:i+1,cv:true,later:false})});
  if(o.from)addEdge(o.from.id,F.id,{k:'drill',l:'detailed architecture'});
  hideEmpty();return F}
function addProduct(pid,at){const P=PROD[pid];if(!P)return;const had=doc.nodes.find(n=>n.l==='frame'&&n.prod===pid&&!n.part);const F=expandProduct(pid,{at});sel=F.id;selE=null;commit();
  if(had){reveal(F);msg(P.n+' is already on the canvas.')}else{showFrame(F);msg(`Laid out ${P.n}: ${P.nodes.length} parts and ${P.links.length} numbered connections. Double-click a part with parts of its own to break it down.`)}}
function showFrame(F){const r=svg.getBoundingClientRect();const k=Math.min(view.k,Math.max(.25,Math.min((r.width-60)/F.w,(r.height-80)/F.h)));setView({x:(r.width-F.w*k)/2-F.x*k,y:Math.max(20,(r.height-F.h*k)/2-20)-F.y*k,k})}
function breakDown(n){const kids=partsOf(n);if(!kids.length)return;const ex=doc.nodes.find(m=>m.part===n.id);if(ex){sel=ex.id;selE=null;render();panel();reveal(ex);return}
  const cols=Math.min(3,kids.length),PW=200,PH=58,G=18,HD=32,W=G+cols*(PW+G),H=HD+G+Math.ceil(kids.length/cols)*(PH+G),R=rootFrame(n);
  const [x,y]=freeRect(R.l==='frame'?R.x+R.w+60:n.x+n.w+60,Math.max(R.y,n.y-20),W,H);
  const F={id:nid(),cid:'frame',l:'frame',prod:n.prod,part:n.id,grp:R.l==='frame'?R.id:undefined,t:'Parts of '+n.t,s:PROD[n.prod].sh,x,y,w:W,h:H,later:false,note:''};doc.nodes.push(F);
  kids.forEach((c,i)=>{doc.nodes.push({id:nid(),cid:'rc',l:'rc',lane:n.lane,prod:n.prod,ref:c.id,grp:F.id,t:c.n,s:c.s,x:x+G+(i%cols)*(PW+G),y:y+HD+G+Math.floor(i/cols)*(PH+G),w:PW,h:PH,later:false,note:''})});
  doc.edges.push({id:eid(),a:n.id,b:F.id,k:'drill',l:'parts',later:false});sel=F.id;selE=null;commit();reveal(F);msg(`Broke ${n.t} down into ${kids.length} parts.`)}
function addEdge(a,b,o){o=o||{};if(a===b)return null;const ex=connected(a,b);if(ex)return ex;const v=verdict(a,b),fk=flowKind(a,b),dl=decLabel(a);
  const e={id:eid(),a,b,k:o.k||fk||(v.k==='ctl'?'ctl':'data'),l:o.l!=null?o.l:dl!=null?dl:(v.e&&v.e.uses.length?v.e.uses[0][3]:''),later:false};doc.edges.push(e);return e}
function tryConnect(a,b){if(!a||!b||a===b)return;const ex=connected(a,b);if(ex){selE=ex.id;sel=null;commit();msg('These two are already connected.');return}
  let v=verdict(a,b);if(v.k==='rev'){[a,b]=[b,a];v=verdict(a,b);msg('Drawn in the direction the data flows in the use cases.')}
  const e=addEdge(a,b);selE=e.id;sel=null;tab='guide';showTab('guide');commit();
  if(e.k==='loop')msg('Drawn as a loop back: the flow returns to an earlier step.');
  if(v.k==='bad')msg('This is a connection to avoid. The guide shows why and the route to use instead.')}
function useRoute(e,p){const A=byId(e.a),B=byId(e.b);doc.edges=doc.edges.filter(x=>x.id!==e.id);const chain=[A];
  p.forEach((c,i)=>{let n=c!=='sys'&&c!=='chan'?onCanvas(c):null;if(!n){const t=(i+1)/(p.length+1);n=mk(c,{near:[A.x+A.w/2+(B.x-A.x)*t,A.y+A.h/2+(B.y-A.y)*t+60]})}chain.push(n)});chain.push(B);
  for(let i=0;i<chain.length-1;i++)addEdge(chain[i].id,chain[i+1].id);selE=null;sel=null;commit();msg('Route added: '+chain.map(n=>n.t).join(' to ')+'.')}
function delSel(){if(selE){doc.edges=doc.edges.filter(e=>e.id!==selE);selE=null;commit();return}
  if(sel){const S=byId(sel),gone=new Set([sel]);if(S&&S.l==='frame'&&S.prod)owned(S).forEach(n=>gone.add(n.id));
    doc.nodes=doc.nodes.filter(n=>!gone.has(n.id));doc.edges=doc.edges.filter(e=>!gone.has(e.a)&&!gone.has(e.b));sel=null;commit();if(gone.size>1)msg('Removed the detailed architecture. Undo brings it back.')}}

/* ---------------------------------------------------------------- arrange */
function arrange(gap){gap=gap||doc.gap||40;doc.gap=gap;const rows={};const top=doc.nodes.filter(n=>n.l!=='frame'&&n.l!=='rc'&&!n.grp);
  const frames=doc.nodes.filter(n=>n.l==='frame'&&!n.grp).sort((a,b)=>a.y-b.y||a.x-b.x),carry=frames.map(F=>[F,members(F).filter(m=>!top.includes(m))]);top.forEach(n=>{const l=LORDER.includes(n.l)?n.l:'z';(rows[l]=rows[l]||[]).push(n)});
  const order=LORDER.filter(l=>rows[l]);let y=40;doc.rows={};
  order.forEach(l=>{const r=rows[l].sort((a,b)=>a.x-b.x);let x=180;doc.rows[l]=y;r.forEach(n=>{n.x=x;n.y=y+(112-NH)/2-8;x+=n.w+gap});y+=112});
  if(rows.z){let x=180;rows.z.forEach(n=>{n.x=x;n.y=y+10;x+=n.w+gap});y+=Math.max(...rows.z.map(n=>n.h))+20}
  y+=60;carry.forEach(([F,M])=>{const dx=180-F.x,dy=y-F.y;[F,...M].forEach(m=>{m.x+=dx;m.y+=dy});y+=F.h+60});
  doc.lanes=true}

/* ---------------------------------------------------------------- drawing */
function lines(t,max){const w=String(t||'').split(/\s+/),out=[];let a='';w.forEach(x=>{if((a+' '+x).trim().length>max&&a){out.push(a);a=x}else a=(a+' '+x).trim()});if(a)out.push(a);return out}
function partsOf(n){const c=n.l==='rc'&&COMP[n.prod]&&COMP[n.prod][n.ref];return c&&c.k?c.k:[]}
function pills(n){const out=[];if(n.l==='rc'){const k=partsOf(n);if(k.length&&!doc.nodes.some(m=>m.part===n.id))out.push([k.length+' parts','#1d4f80','#eef3f8']);return out}if(n.later)out.push(['later','#5d6b79','#f1f4f4']);const ri=runIssue(n);if(ri&&ri.lvl==='warn')out.push(['cloud only','#6e550e','#fbf1d0']);
  if(CAT[n.cid]&&CAT[n.cid].hero)out.push(['IBM hero','#8c0a53','#fbe7f2']);return out}
function nodeSVG(n,live){if(n.l==='frame')return '';if(n.l==='flow')return flowSVG(n,live);const c=n.l==='note'?'#f2b705':n.l==='rc'?(LANEC[n.lane]||LCOL.x):LCOL[n.l]||LCOL.x,gen=n.cid==='sys'||n.cid==='chan'||n.cid==='box';
  const cls=['dzn',n.l==='note'?'note':'',n.l==='rc'?'rc':'',gen?'gen':'',n.later?'later':'',live&&sel===n.id?'sel':'',live&&connFrom===n.id?'src':''].join(' ');
  const fill=n.l==='note'?'#fddc69':gen?'#fcfcfc':'#ffffff';
  let s=`<g class="${cls}" data-n="${n.id}" style="--c:${c}" tabindex="0" role="button" aria-label="${esc(n.t)}">`;
  s+=`<rect class="nb" x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" fill="${fill}" stroke="${n.l==='note'?'none':c}" stroke-width="1.5"${gen||n.later?' stroke-dasharray="6 4"':''}/>`;
  if(n.l!=='note')s+=`<rect class="ns" x="${n.x}" y="${n.y}" width="4" height="${n.h}" fill="${c}"/>`;
  const cw=Math.max(14,Math.floor((n.w-22)/7)),tl=lines(n.t,n.l==='note'?22:cw).slice(0,n.l==='note'?4:2),sl=n.l==='note'?[]:lines(n.s,Math.floor(cw*1.3)).slice(0,1);
  const lh=15,total=tl.length*lh+(sl.length?13:0),y0=n.y+n.h/2-total/2+11;
  s+=`<text class="nt" font-size="13.5" font-weight="600" fill="#17263a">${tl.map((l,i)=>`<tspan x="${n.x+14}" y="${(y0+i*lh).toFixed(1)}">${esc(l)}</tspan>`).join('')}</text>`;
  if(sl.length)s+=`<text class="nsub" x="${n.x+14}" y="${(y0+tl.length*lh+1).toFixed(1)}" font-size="11" fill="#4a5a6c">${esc(sl[0])}</text>`;
  let px=n.x+n.w-6;pills(n).forEach(p=>{const w=p[0].length*5.4+10;px-=w;s+=`<rect x="${px}" y="${n.y-8}" width="${w}" height="15" rx="7.5" fill="${p[2]}" stroke="${p[1]}" stroke-width=".6"/><text class="pill" x="${px+w/2}" y="${n.y+2.5}" text-anchor="middle" font-size="9.5" font-weight="600" fill="${p[1]}">${esc(p[0])}</text>`;px-=4});
  if(live)s+=`<circle class="hd" data-h="${n.id}" cx="${n.x+n.w}" cy="${n.y+n.h/2}" r="6"/>`;
  return s+'</g>'}
function wrapIn(t,max,n){return lines(t,max).slice(0,n)}
function textBlock(L,cx,cy,size,weight,fill){const lh=size+2.5,y0=cy-(L.length-1)*lh/2+size*.36;return `<text text-anchor="middle" font-size="${size}" font-weight="${weight}" fill="${fill}">${L.map((l,i)=>`<tspan x="${cx}" y="${(y0+i*lh).toFixed(1)}">${esc(l)}</tspan>`).join('')}</text>`}
function flowSVG(n,live){const F=FLOW[n.cid]||FLOW.f_step,x=n.x,y=n.y,w=n.w,h=n.h,cx=x+w/2,cy=y+h/2,st=`fill="${F.f}" stroke="${F.c}" stroke-width="1.6"${n.later?' stroke-dasharray="3 4"':''}`;
  const cls=['dzn','flow','sh-'+F.sh,n.later?'later':'',live&&sel===n.id?'sel':'',live&&connFrom===n.id?'src':''].join(' ');
  let s=`<g class="${cls}" data-n="${n.id}" style="--c:${F.c};--f:${F.f}" tabindex="0" role="button" aria-label="${esc(F.t+': '+n.t)}">`,inside=true,max=Math.floor((w-24)/6.8),nl=2;
  if(F.sh==='pill')s+=`<rect class="nb" x="${x}" y="${y}" width="${w}" height="${h}" rx="${h/2}" ${st}/>`;
  else if(F.sh==='round')s+=`<rect class="nb" x="${x}" y="${y}" width="${w}" height="${h}" rx="8" ${st}/>`;
  else if(F.sh==='diamond'){s+=`<polygon class="nb" points="${cx},${y} ${x+w},${cy} ${cx},${y+h} ${x},${cy}" ${st}/>`;max=Math.floor(w*.55/6.8);nl=3}
  else if(F.sh==='hex'){const k=16;s+=`<polygon class="nb" points="${x+k},${y} ${x+w-k},${y} ${x+w},${cy} ${x+w-k},${y+h} ${x+k},${y+h} ${x},${cy}" ${st}/><path d="M${x+k+4},${cy-5} a6 6 0 1 1 2 8" fill="none" stroke="${F.c}" stroke-width="1.5"/><path d="M${x+k+2},${cy-9} l2 4.5 4.5-1.5" fill="none" stroke="${F.c}" stroke-width="1.5"/>`;max=Math.floor((w-56)/6.8)}
  else if(F.sh==='circle'){s+=`<circle class="nb" cx="${cx}" cy="${cy}" r="${w/2}" ${st}/>`;inside=false}
  else if(F.sh==='clock'){s+=`<circle class="nb" cx="${cx}" cy="${cy}" r="${w/2}" ${st}/><circle cx="${cx}" cy="${cy}" r="${w/2-5}" fill="none" stroke="${F.c}" stroke-width="1"/><path d="M${cx},${cy-w/2+10} V${cy} l8 6" fill="none" stroke="${F.c}" stroke-width="1.8" stroke-linecap="round"/>`;inside=false}
  else if(F.sh==='bar'){s+=`<rect class="nb" x="${x}" y="${y}" width="${w}" height="${h}" rx="2" ${st}/>`;inside=false}
  else if(F.sh==='cyl'){const e=9;s+=`<path class="nb" d="M${x},${y+e} a${w/2} ${e} 0 0 1 ${w} 0 V${y+h-e} a${w/2} ${e} 0 0 1 -${w} 0 Z" ${st}/><path d="M${x},${y+e} a${w/2} ${e} 0 0 0 ${w} 0" fill="none" stroke="${F.c}" stroke-width="1.6"/>`}
  else if(F.sh==='doc'){s+=`<path class="nb" d="M${x},${y} H${x+w} V${y+h-8} q-${w/4},-12 -${w/2},0 t-${w/2},0 Z" ${st}/>`}
  if(inside)s+=textBlock(wrapIn(n.t,max,nl),cx,F.sh==='doc'?cy-4:F.sh==='cyl'?cy+4:cy,13,600,'#17263a');
  else s+=textBlock(wrapIn(n.t,22,2),cx,y+h+14,12,600,'#17263a');
  if(live)s+=`<circle class="hd" data-h="${n.id}" cx="${x+w}" cy="${cy}" r="6"/>`;
  return s+'</g>'}
function frameSVG(n,live){const P=n.prod&&PROD[n.prod],c=P?(n.part?'#4f7fc0':'#2a66b0'):'#8794a0',x=n.x,y=n.y,w=n.w,h=n.h,HD=n.part?32:40;
  let s=`<g class="dzf${P?' prod':''}${live&&sel===n.id?' sel':''}" data-n="${n.id}" style="--c:${c}">`;
  s+=`<rect class="fb" x="${x}" y="${y}" width="${w}" height="${h}" fill="${P?'#f8faf9':'#f1f4f4'}" fill-opacity="${P?1:.45}" stroke="${c}" stroke-width="${live&&sel===n.id?3:1.5}"${P?'':' stroke-dasharray="8 5"'}/>`;
  (n.lanes||[]).forEach(([l,ry,lh],i)=>{s+=`<rect class="fl" x="${x+1}" y="${y+ry}" width="${w-2}" height="${lh}" fill="${i%2?'#f1f4f4':'#f8faf9'}"/><rect class="fl" x="${x+1}" y="${y+ry}" width="4" height="${lh}" fill="${LANEC[l]}"/>`+
    lines(LANEN[l]||l,18).map((t,j,a)=>`<text class="fl" x="${x+16}" y="${(y+ry+lh/2-(a.length-1)*7+j*14+4).toFixed(1)}" font-size="11.5" font-weight="600" fill="#4a5a6c">${esc(t)}</text>`).join('')});
  s+=`<rect class="fh" x="${x}" y="${y}" width="${w}" height="${HD}" fill="${P?(n.part?'#eef3f8':'#dde7f2'):'#e3e8ea'}"/>`;
  s+=`<text class="fht" x="${x+14}" y="${y+HD/2+5}" font-size="${n.part?13:15}" font-weight="600" fill="#17263a">${esc(n.t)}<tspan font-size="11.5" font-weight="400" fill="#4a5a6c" dx="10">${esc(n.s||'')}</tspan></text>`;
  if(live)s+=`<rect class="fr" data-r="${n.id}" x="${x+w-14}" y="${y+h-14}" width="14" height="14"/>`;
  return s+'</g>'}
function framesSVG(live){return doc.nodes.filter(n=>n.l==='frame').sort((a,b)=>depth(a)-depth(b)||b.w*b.h-a.w*a.h).map(n=>frameSVG(n,live)).join('')}
function depth(n){let d=0,x=n;while(x&&x.grp&&d<9){x=byId(x.grp);d++}return d}
function owned(F){const out=[],seen=new Set([F.id]);let grew=true;while(grew){grew=false;doc.nodes.forEach(n=>{if(!seen.has(n.id)&&n.grp&&seen.has(n.grp)){seen.add(n.id);out.push(n);grew=true}})}return out}
function members(F){const out=owned(F),ids=new Set([F.id,...out.map(n=>n.id)]);
  doc.nodes.forEach(n=>{if(!ids.has(n.id)&&n.x>=F.x&&n.y>=F.y&&n.x+n.w<=F.x+F.w&&n.y+n.h<=F.y+F.h&&!(n.l==='frame'&&n.w*n.h>=F.w*F.h)){out.push(n);ids.add(n.id);if(n.l==='frame')owned(n).forEach(m=>{if(!ids.has(m.id)){out.push(m);ids.add(m.id)}})}});return out}
function clip(n,tx,ty){const cx=n.x+n.w/2,cy=n.y+n.h/2,dx=tx-cx,dy=ty-cy;if(!dx&&!dy)return[cx,cy];const sh=n.l==='flow'&&FLOW[n.cid]?FLOW[n.cid].sh:'rect';
  if(sh==='diamond'){const s=1/(Math.abs(dx)/(n.w/2)+Math.abs(dy)/(n.h/2));return[cx+dx*s,cy+dy*s]}
  if(sh==='circle'||sh==='clock'){const s=1/Math.hypot(dx/(n.w/2),dy/(n.h/2));return[cx+dx*s,cy+dy*s]}
  const sx=dx?(n.w/2)/Math.abs(dx):1e9,sy=dy?(n.h/2)/Math.abs(dy):1e9,s=Math.min(sx,sy);return[cx+dx*s,cy+dy*s]}
function edgeKind(e){const v=verdict(e.a,e.b);return v.k==='bad'?'bad':e.k}
/* geometry of every line: straight lines between blocks, curved lines with spread ports inside a detailed architecture, arcs for loops */
const bez=(p0,c1,c2,p1,t)=>{const u=1-t;return[0,1].map(i=>u*u*u*p0[i]+3*u*u*t*c1[i]+3*u*t*t*c2[i]+t*t*t*p1[i])};
function layout(){const G={},ports={},cv=[];
  doc.edges.forEach(e=>{const A=byId(e.a),B=byId(e.b);if(!A||!B)return;
    if(e.cv){const sd=B.y>=A.y+A.h-4?['b','t']:B.y+B.h<=A.y+4?['t','b']:Math.abs((B.x>A.x?B.x-A.x-A.w:A.x-B.x-B.w))<40?(B.x>A.x?['r','l']:['l','r']):['b','b'];
      const k={e,A,B,sa:sd[0],sb:sd[1]};cv.push(k);(ports[e.a+sd[0]]=ports[e.a+sd[0]]||[]).push([k,'a']);(ports[e.b+sd[1]]=ports[e.b+sd[1]]||[]).push([k,'b']);return}
    const [x1,y1]=clip(A,B.x+B.w/2,B.y+B.h/2),[x2,y2]=clip(B,A.x+A.w/2,A.y+A.h/2);
    if(e.k==='loop'){/* a loop back runs under the steps it repeats, clear of every block in between */
      const ax=A.x+A.w/2,bx=B.x+B.w/2,ay=A.y+A.h,by=B.y+B.h,lo=Math.min(ax,bx)-10,hi=Math.max(ax,bx)+10;let yy=Math.max(ay,by)+34,moved=true,g=0;
      while(moved&&g++<30){moved=false;doc.nodes.forEach(n=>{if(n!==A&&n!==B&&n.l!=='frame'&&n.x<hi&&n.x+n.w>lo&&n.y<yy+12&&n.y+n.h>yy-12){yy=n.y+n.h+28;moved=true}})}
      G[e.id]={d:`M${ax.toFixed(1)},${ay.toFixed(1)} V${yy.toFixed(1)} H${bx.toFixed(1)} V${by.toFixed(1)}`,lx:(ax+bx)/2,ly:yy};return}
    G[e.id]={d:`M${x1.toFixed(1)},${y1.toFixed(1)} L${x2.toFixed(1)},${y2.toFixed(1)}`,lx:(x1+x2)/2,ly:(y1+y2)/2}});
  Object.entries(ports).forEach(([key,arr])=>{const vert=/[tb]$/.test(key);arr.sort((p,q)=>{const o=z=>z[1]==='a'?z[0].B:z[0].A;return vert?o(p).x-o(q).x:o(p).y-o(q).y});
    arr.forEach(([k,end],j)=>{k['f'+end]=arr.length===1?.5:.2+.6*j/(arr.length-1)})});
  const pt=(N,s,f)=>s==='t'?[N.x+N.w*f,N.y]:s==='b'?[N.x+N.w*f,N.y+N.h]:s==='l'?[N.x,N.y+N.h*f]:[N.x+N.w,N.y+N.h*f],dv=s=>({t:[0,-1],b:[0,1],l:[-1,0],r:[1,0]})[s];
  const boxes=doc.nodes.filter(n=>n.l!=='frame').map(n=>[n.x-4,n.y-4,n.x+n.w+4,n.y+n.h+4]),placed=[];
  const ov=(r,rs)=>rs.reduce((a,q)=>a+Math.max(0,Math.min(r[2],q[2])-Math.max(r[0],q[0]))*Math.max(0,Math.min(r[3],q[3])-Math.max(r[1],q[1])),0);
  cv.forEach(k=>{const p0=pt(k.A,k.sa,k.fa),p1=pt(k.B,k.sb,k.fb),d0=dv(k.sa),d1=dv(k.sb);
    const dist=k.sa===k.sb?30+Math.min(16,Math.abs(p1[0]-p0[0])/40):Math.max(30,Math.hypot(p1[0]-p0[0],p1[1]-p0[1])*.42);
    const c1=[p0[0]+d0[0]*dist,p0[1]+d0[1]*dist],c2=[p1[0]+d1[0]*dist,p1[1]+d1[1]*dist];
    const tw=elabel(k.e).length*5.8+12;let best=null;
    search:for(const dy of [0,11,-11,20,-20])for(const t of [.5,.42,.58,.34,.66,.26,.74,.18,.82]){const c=bez(p0,c1,c2,p1,t),m=[c[0],c[1]+dy],r=[m[0]-tw/2,m[1]-9,m[0]+tw/2,m[1]+9];
      const sc=ov(r,placed)*3+ov(r,boxes)*4+Math.abs(t-.5)*40+Math.abs(dy)*3;if(!best||sc<best.sc)best={sc,m,r};if(sc<12)break search}
    placed.push(best.r);G[k.e.id]={d:`M${p0[0].toFixed(1)},${p0[1].toFixed(1)} C${c1[0].toFixed(1)},${c1[1].toFixed(1)} ${c2[0].toFixed(1)},${c2[1].toFixed(1)} ${p1[0].toFixed(1)},${p1[1].toFixed(1)}`,lx:best.m[0],ly:best.m[1]}});
  return G}
function elabel(e){return (e.num?e.num+'  ':'')+(e.l||'')}
function edgeSVG(e,live,G){const g=G[e.id];if(!g)return '';const k=edgeKind(e),col=KCOL[k]||ROUTE,da=KDASH[k]?` stroke-dasharray="${KDASH[k]}"`:'';
  let s=`<g class="dze ${k}${e.later?' later':''}${live&&selE===e.id?' sel':''}" data-e="${e.id}">`;
  if(live)s+=`<path class="hit" d="${g.d}"/>`;
  s+=`<path class="ln" d="${g.d}" stroke="${col}" stroke-width="${e.cv?1.6:2}" fill="none"${da}${e.later?' opacity=".45"':''} marker-end="url(#mk-${k})"/>`;
  const t=elabel(e);if(t){const w=t.length*(e.cv?5.5:5.7)+10,fs=e.cv?10.5:11;s+=`<rect class="elb" x="${(g.lx-w/2).toFixed(1)}" y="${(g.ly-9).toFixed(1)}" width="${w.toFixed(1)}" height="16" rx="${e.cv?8:0}" fill="#fff" opacity=".94"${e.cv?` stroke="${col}" stroke-width=".6"`:''}/><text class="el" x="${g.lx.toFixed(1)}" y="${(g.ly+3).toFixed(1)}" text-anchor="middle" font-size="${fs}" fill="#17263a">${e.num?`<tspan font-weight="600" fill="${col}">${e.num}</tspan> ${esc(e.l||'')}`:esc(t)}</text>`}
  return s+'</g>'}
function edgesSVG(live){const G=layout();return doc.edges.map(e=>edgeSVG(e,live,G)).join('')}
function markers(){return Object.entries(KCOL).map(([k,c])=>`<marker id="mk-${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${c}"/></marker>`).join('')}
function bandsSVG(){if(!doc.lanes||!doc.rows||!doc.nodes.length)return '';const x1=Math.max(...doc.nodes.map(n=>n.x+n.w))+40;let s='';
  Object.entries(doc.rows).forEach(([l,y])=>{if(!doc.nodes.some(n=>n.l===l))return;s+=`<rect class="dzbandr" x="0" y="${y-14}" width="${x1}" height="100" fill="#f1f4f4"/><rect x="0" y="${y-14}" width="4" height="100" fill="${LCOL[l]}"/><text class="dzbandt" x="16" y="${y+38}" font-size="12" font-weight="600" fill="#33465a">${esc((LNAME[l]||'').split(':')[0].replace('Customers, partners and staff','People and channels').replace('Customer systems of record','Their systems'))}</text>`});return s}
function render(){$('#dzdefs').innerHTML=markers();$('#dzbands').innerHTML=bandsSVG()+framesSVG(true);$('#dzedges').innerHTML=edgesSVG(true);
  $('#dznodes').innerHTML=doc.nodes.map(n=>nodeSVG(n,true)).join('');setView(view);ubtn();badge();$('#dzempty').hidden=doc.nodes.length>0||blankMode;$('#dzblank').hidden=doc.nodes.length>0||!blankMode}
let blankMode=false;
function hideEmpty(){$('#dzempty').hidden=true;$('#dzblank').hidden=true}
function startBlank(note){blankMode=true;if(doc.nodes.length)replaceDoc(blank(),note||'Blank canvas. The previous design is one Undo away.');else{doc=Object.assign(blank(),{title:doc.title});render();panel();msg(note||'Blank canvas.')}const t=$('#dztitle');if(t)t.focus()}
const KMIN=.1,KMAX=3;
function setView(v){view=v;cam.setAttribute('transform',`translate(${v.x} ${v.y}) scale(${v.k})`);const z=$('#dzzpct');if(z)z.textContent=Math.round(v.k*100)+'%'}
/* animated moves for the buttons and keys; wheel, pinch and drag stay direct */
let anim=0;function glide(to,ms){cancelAnimationFrame(anim);const from=Object.assign({},view),t0=performance.now();ms=ms||180;
  const step=t=>{const u=Math.min(1,(t-t0)/ms),e=1-Math.pow(1-u,3);setView({x:from.x+(to.x-from.x)*e,y:from.y+(to.y-from.y)*e,k:from.k+(to.k-from.k)*e});if(u<1)anim=requestAnimationFrame(step)};anim=requestAnimationFrame(step)}
function zoomTo(k,cx,cy,animate){k=Math.min(KMAX,Math.max(KMIN,k));const r=svg.getBoundingClientRect();if(cx==null){cx=r.width/2;cy=r.height/2}
  const to={x:cx-(cx-view.x)*k/view.k,y:cy-(cy-view.y)*k/view.k,k};if(animate)glide(to);else{cancelAnimationFrame(anim);setView(to)}}
function bbox(){if(!doc.nodes.length)return null;let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;doc.nodes.forEach(n=>{x0=Math.min(x0,n.x);y0=Math.min(y0,n.y-12);x1=Math.max(x1,n.x+n.w);y1=Math.max(y1,n.y+n.h)});
  if(doc.lanes&&doc.rows){x0=Math.min(x0,0);Object.values(doc.rows).forEach(y=>{y0=Math.min(y0,y-14)})}return{x:x0,y:y0,w:x1-x0,h:y1-y0}}
function fit(animate){const b=bbox(),r=svg.getBoundingClientRect();if(!b||!r.width){setView({x:40,y:30,k:.8});return}const k=Math.min(1.2,Math.max(KMIN,Math.min((r.width-60)/b.w,(r.height-90)/b.h)));
  const to={x:(r.width-b.w*k)/2-b.x*k,y:Math.max(20,(r.height-40-b.h*k)/2)-b.y*k,k};if(animate===true)glide(to,240);else setView(to)}
function reveal(n){const r=svg.getBoundingClientRect(),sx=(n.x+n.w/2)*view.k+view.x,sy=(n.y+n.h/2)*view.k+view.y;if(sx<40||sy<40||sx>r.width-40||sy>r.height-60)setView({x:r.width/2-(n.x+n.w/2)*view.k,y:r.height/2-(n.y+n.h/2)*view.k,k:view.k})}
function zoomAt(f,cx,cy,animate){zoomTo(view.k*f,cx,cy,animate)}
function world(e){const r=svg.getBoundingClientRect();return[(e.clientX-r.left-view.x)/view.k,(e.clientY-r.top-view.y)/view.k]}

/* ---------------------------------------------------------------- pointer */
const touches=new Map();let pinch=null;
svg.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'){touches.set(e.pointerId,[e.clientX,e.clientY]);if(touches.size===2){const [a,b]=[...touches.values()],r=svg.getBoundingClientRect();
    drag=null;$('#dzover').innerHTML='';pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1]),k:view.k,cx:(a[0]+b[0])/2-r.left,cy:(a[1]+b[1])/2-r.top,vx:view.x,vy:view.y};return}}
  if(e.button===1){e.preventDefault();drag={t:'pan',sx:e.clientX,sy:e.clientY,vx:view.x,vy:view.y};svg.classList.add('panning');svg.setPointerCapture(e.pointerId);return}
  if(e.button!==0)return;cancelAnimationFrame(anim);const h=e.target.closest('.hd'),g=e.target.closest('.dzn'),ed=e.target.closest('.dze'),fh=e.target.closest('.fh,.fht'),fr=e.target.closest('.fr');const [wx,wy]=world(e);
  if(h){drag={t:'link',from:h.dataset.h,sx:wx,sy:wy};svg.setPointerCapture(e.pointerId);return}
  if(fr){sel=fr.dataset.r;selE=null;drag={t:'size',id:sel,moved:false};svg.setPointerCapture(e.pointerId);render();panel();return}
  if(fh){const id=fh.closest('.dzf').dataset.n;if(connectMode){if(!connFrom){connFrom=id;render();msg('Now select where the line goes to.')}else{const a=connFrom;connFrom=null;tryConnect(a,id)}return}
    sel=id;selE=null;const F=byId(id);drag={t:'frame',id,dx:wx-F.x,dy:wy-F.y,m:members(F),moved:false};svg.setPointerCapture(e.pointerId);render();panel();return}
  if(g){const id=g.dataset.n;if(connectMode){if(!connFrom){connFrom=id;render();msg('Now select the block the data goes to.')}else{const a=connFrom;connFrom=null;tryConnect(a,id)}return}
    const now=Date.now(),dbl=lastDown.id===id&&now-lastDown.t<450;lastDown={id,t:now};const n=byId(id);if(dbl&&n&&n.l==='rc'&&partsOf(n).length){lastDown={id:null,t:0};breakDown(n);return}
    sel=id;selE=null;drag={t:'move',id,dx:wx-n.x,dy:wy-n.y,moved:false};svg.setPointerCapture(e.pointerId);render();panel();return}
  if(ed){selE=ed.dataset.e;sel=null;render();panel();return}
  if(connFrom){connFrom=null}
  sel=null;selE=null;drag={t:'pan',sx:e.clientX,sy:e.clientY,vx:view.x,vy:view.y};svg.classList.add('panning');svg.setPointerCapture(e.pointerId);render();panel()});
svg.addEventListener('pointermove',e=>{if(e.pointerType==='touch'&&touches.has(e.pointerId)){touches.set(e.pointerId,[e.clientX,e.clientY]);
    if(pinch&&touches.size===2){const [a,b]=[...touches.values()],r=svg.getBoundingClientRect(),k=Math.min(KMAX,Math.max(KMIN,pinch.k*Math.hypot(a[0]-b[0],a[1]-b[1])/pinch.d)),cx=(a[0]+b[0])/2-r.left,cy=(a[1]+b[1])/2-r.top;
      setView({x:cx-(pinch.cx-pinch.vx)*k/pinch.k,y:cy-(pinch.cy-pinch.vy)*k/pinch.k,k});return}}
  if(!drag)return;const [wx,wy]=world(e);
  if(drag.t==='pan'){setView({x:drag.vx+e.clientX-drag.sx,y:drag.vy+e.clientY-drag.sy,k:view.k});return}
  if(drag.t==='move'){const n=byId(drag.id);n.x=Math.round((wx-drag.dx)/4)*4;n.y=Math.round((wy-drag.dy)/4)*4;drag.moved=true;
    $('#dzedges').innerHTML=edgesSVG(true);const g=$(`.dzn[data-n="${n.id}"]`);if(g)g.outerHTML=nodeSVG(n,true);if(doc.lanes)$('#dzbands').innerHTML=bandsSVG()+framesSVG(true);return}
  if(drag.t==='frame'){const F=byId(drag.id),nx=Math.round((wx-drag.dx)/4)*4,ny=Math.round((wy-drag.dy)/4)*4,dx=nx-F.x,dy=ny-F.y;if(!dx&&!dy)return;[F,...drag.m].forEach(m=>{m.x+=dx;m.y+=dy});drag.moved=true;render();return}
  if(drag.t==='size'){const F=byId(drag.id);F.w=Math.max(160,Math.round((wx-F.x)/4)*4);F.h=Math.max(80,Math.round((wy-F.y)/4)*4);drag.moved=true;render();return}
  if(drag.t==='link'){const A=byId(drag.from);$('#dzover').innerHTML=`<line class="dzrubber" x1="${A.x+A.w}" y1="${A.y+A.h/2}" x2="${wx}" y2="${wy}"/>`}});
function endDrag(e){if(!drag)return;const d=drag;drag=null;svg.classList.remove('panning');$('#dzover').innerHTML='';
  if((d.t==='move'||d.t==='frame'||d.t==='size')&&d.moved)commit();
  if(d.t==='link'){const el=document.elementFromPoint(e.clientX,e.clientY),g=el&&(el.closest('.dzn')||(el.closest('.fh,.fht,.fb')&&el.closest('.dzf')));if(g&&g.dataset.n!==d.from)tryConnect(d.from,g.dataset.n)}}
let lastDown={id:null,t:0};
const untouch=e=>{if(touches.delete(e.pointerId)&&touches.size<2)pinch=null};
svg.addEventListener('pointerup',e=>{untouch(e);endDrag(e)});svg.addEventListener('pointercancel',e=>{untouch(e);endDrag(e)});
/* wheel: zooms smoothly at the pointer, in proportion to how far the wheel or trackpad moves (a trackpad pinch zooms faster); Shift + wheel pans */
svg.addEventListener('wheel',e=>{e.preventDefault();cancelAnimationFrame(anim);const r=svg.getBoundingClientRect(),cx=e.clientX-r.left,cy=e.clientY-r.top;
  const dy=e.deltaMode===1?e.deltaY*33:e.deltaMode===2?e.deltaY*r.height:e.deltaY,dx=e.deltaMode===1?e.deltaX*33:e.deltaX;
  if(e.shiftKey){setView({x:view.x-(dx||dy),y:view.y-(dx?dy:0),k:view.k});return}
  if(e.ctrlKey||e.metaKey)zoomTo(view.k*Math.exp(-Math.max(-60,Math.min(60,dy))*.012),cx,cy);
  else zoomTo(view.k*Math.exp(-Math.max(-150,Math.min(150,dy))*.0016),cx,cy)},{passive:false});
svg.addEventListener('auxclick',e=>{if(e.button===1)e.preventDefault()});
svg.addEventListener('keydown',e=>{const g=e.target.closest&&e.target.closest('.dzn');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();sel=g.dataset.n;selE=null;render();panel();const f=$(`.dzn[data-n="${sel}"]`);if(f)f.focus()}});
$('#dzcv').addEventListener('dragover',e=>e.preventDefault());
$('#dzcv').addEventListener('drop',e=>{e.preventDefault();const cid=e.dataTransfer.getData('text/plain');if(!cid)return;const [x,y]=world(e);
  if(cid.startsWith('prod:')){addProduct(cid.slice(5),[x-80,y-20]);return}const [w,h]=sizeFor(cid);addBlock(cid,{at:[x-w/2,y-h/2],palette:true,exact:cid==='frame'})});
document.addEventListener('keydown',e=>{const tag=(e.target.tagName||'').toLowerCase();if(tag==='input'||tag==='textarea'||tag==='select')return;
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'){e.preventDefault();e.shiftKey?redo():undo()}
  else if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='y'){e.preventDefault();redo()}
  else if((e.key==='Delete'||e.key==='Backspace')&&(sel||selE)){e.preventDefault();delSel()}
  else if((e.key==='+'||e.key==='=')&&!e.ctrlKey&&!e.metaKey){e.preventDefault();zoomAt(1.25,null,null,true)}
  else if((e.key==='-'||e.key==='_')&&!e.ctrlKey&&!e.metaKey){e.preventDefault();zoomAt(1/1.25,null,null,true)}
  else if(e.key==='0'&&!e.ctrlKey&&!e.metaKey){e.preventDefault();fit(true)}
  else if(e.key==='1'&&!e.ctrlKey&&!e.metaKey){e.preventDefault();zoomTo(1,null,null,true)}
  else if((e.key==='f'||e.key==='F')&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();toggleFull()}
  else if(e.key==='Escape'&&FSEL.classList.contains('dzfull')){FSEL.classList.remove('dzfull');syncFull()}
  else if(e.key==='Escape'){if(!$('#dzdlg').hidden)closeDlg();else{connFrom=null;if(connectMode)toggleConnect();render()}}});

/* ---------------------------------------------------------------- palette */
function flowIcon(cid){const F=FLOW[cid],a=`fill="${F.f==='none'?'none':F.f}" stroke="${F.c}" stroke-width="1.5"`;const sh={
  pill:`<rect x="3" y="7" width="30" height="14" rx="7" ${a}/>`,round:`<rect x="4" y="6" width="28" height="16" rx="3" ${a}/>`,diamond:`<polygon points="18,2 33,14 18,26 3,14" ${a}/>`,
  hex:`<polygon points="8,6 28,6 33,14 28,22 8,22 3,14" ${a}/>`,circle:`<circle cx="18" cy="14" r="8" ${a}/>`,bar:`<rect x="4" y="11" width="28" height="6" rx="1" fill="${F.c}"/>`,
  clock:`<circle cx="18" cy="14" r="10" ${a}/><path d="M18 8v6l4 3" fill="none" stroke="${F.c}" stroke-width="1.5"/>`,cyl:`<path d="M7 7a11 3 0 0 1 22 0v14a11 3 0 0 1-22 0z" ${a}/><path d="M7 7a11 3 0 0 0 22 0" fill="none" stroke="${F.c}" stroke-width="1.5"/>`,
  doc:`<path d="M6 5h24v15q-6-4-12 0t-12 0z" ${a}/>`,frame:`<rect x="3" y="4" width="30" height="20" fill="none" stroke="${F.c}" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="3" y="4" width="30" height="5" fill="${F.c}" opacity=".35"/>`}[F.sh];
  return `<svg viewBox="0 0 36 28" aria-hidden="true">${sh}</svg>`}
function palette(){const q=($('#dzq').value||'').trim().toLowerCase();let h='';
  const fl=Object.keys(FLOW).filter(k=>!q||(FLOW[k].t+' '+FLOW[k].s+' flow').toLowerCase().includes(q));
  if(fl.length)h+=`<p class="dzgh" style="--c:#33465a"><i></i>Flow tools</p><div class="dzflg">${fl.map(k=>`<button type="button" class="dzfl" draggable="true" data-cid="${k}" title="${esc(FLOW[k].t+': '+FLOW[k].s)}">${flowIcon(k)}<span>${esc(FLOW[k].t.replace(' split or join','').replace(' or timer','').replace(' or form','').replace(' or end','/end'))}</span></button>`).join('')}</div>`;
  if(!q)h+=`<label class="dzauto"><input type="checkbox" id="dzauto"${autoDetail?' checked':''}><span>Lay out the detailed architecture when I add a product block</span></label>`;
  const match=c=>!q||(c.t+' '+c.s+' '+c.d).toLowerCase().includes(q);
  const groups=[['Their world',['chan','sys'],'ch'],...D.ibm.map(l=>[LNAME[l],D.cat.filter(c=>c.l===l).map(c=>c.id),l])];
  groups.forEach(([name,ids,l])=>{const items=ids.map(i=>CAT[i]).filter(match);if(!items.length)return;
    h+=`<p class="dzgh" style="--c:${LCOL[l]}"><i></i>${esc(name.split(':')[0])}</p>`;
    h+=items.map(c=>`<button type="button" class="dzpi${onCanvas(c.id)&&c.id!=='sys'&&c.id!=='chan'?' on':''}${c.hero?' hh':''}" draggable="true" data-cid="${c.id}" style="--c:${LCOL[c.l]}" title="${esc(c.d)}"><span class="sw"></span><span><b>${esc(c.t)}</b><small>${esc(c.s)}</small></span></button>`).join('')});
  const sh=[['box','Your own part','any system or service not listed'],['note','Note','a sticky note for the room']].filter(x=>!q||x.join(' ').toLowerCase().includes(q));
  if(sh.length)h+=`<p class="dzgh" style="--c:#4a5a6c"><i></i>Shapes</p>`+sh.map(x=>`<button type="button" class="dzpi" draggable="true" data-cid="${x[0]}" style="--c:${x[0]==='note'?'#f2b705':'#4a5a6c'}"><span class="sw"></span><span><b>${x[1]}</b><small>${x[2]}</small></span></button>`).join('');
  const ps=(D.prods||[]).filter(p=>!q||(p.n+' '+p.sh+' '+p.f+' '+p.sum).toLowerCase().includes(q));
  if(ps.length){h+=`<p class="dzgh" style="--c:#2a66b0"><i></i>Detailed product architectures</p><p class="dzph">Each lays out its reference architecture from Product Architectures: every box and numbered connection, in lanes.</p>`;
    D.fams.forEach(f=>{const g=ps.filter(p=>p.f===f);if(!g.length)return;h+=`<p class="dzfam">${esc(f)}</p>`+g.map(p=>`<button type="button" class="dzpi dzpp${doc.nodes.some(n=>n.l==='frame'&&n.prod===p.id&&!n.part)?' on':''}" draggable="true" data-cid="prod:${p.id}" style="--c:#2a66b0" title="${esc(p.sum)}"><span class="sw"></span><span><b>${esc(p.sh)}</b><small>${esc(p.v||'')} · ${p.nodes.length} parts, ${p.links.length} connections</small></span></button>`).join('')})}
  $('#dzlist').innerHTML=h||'<p class="dzgh">No block matches</p>'}
$('#dzlist').addEventListener('click',e=>{const b=e.target.closest('.dzpi,.dzfl');if(!b)return;const cid=b.dataset.cid;if(cid.startsWith('prod:'))addProduct(cid.slice(5));else addBlock(cid,{palette:true})});
$('#dzlist').addEventListener('change',e=>{if(e.target.id==='dzauto'){autoDetail=e.target.checked;try{localStorage.setItem(AUTOKEY,autoDetail?'on':'off')}catch(x){}msg(autoDetail?'Adding a product block now lays out its detailed architecture.':'Adding a product block adds the block only. Its guide can still show the detailed architecture.')}});
$('#dzlist').addEventListener('dragstart',e=>{const b=e.target.closest('.dzpi,.dzfl');if(b){e.dataTransfer.setData('text/plain',b.dataset.cid);e.dataTransfer.effectAllowed='copy'}});
$('#dzq').addEventListener('input',palette);

/* ---------------------------------------------------------------- guide */
function showTab(t){tab=t;['guide','review'].forEach(x=>{$('#tab-'+x).setAttribute('aria-selected',String(x===t));$('#pan-'+x).hidden=x!==t});panel()}
function panel(){ubtn();if(tab==='guide')$('#pan-guide').innerHTML=guide();else $('#pan-review').innerHTML=reviewHTML()}
const seg=(act,v,opts)=>`<div class="dzseg" role="group">${opts.map(([k,t])=>`<button type="button" data-act="${act}" data-v="${k}" aria-pressed="${v===k}">${t}</button>`).join('')}</div>`;
function runHTML(n){const R=runs(n.cid);if(!R||R.runs==='any')return '';const cl=R.runs!=='self',sm=R.runs!=='cloud',ri=runIssue(n);
  return `<h4>Where it runs</h4><div class="dzrun"><span class="tag ${cl?'green':'gray'}">${cl?'✓':'✗'} Managed cloud</span><span class="tag ${sm?'green':'gray'}">${sm?'✓':'✗'} Self-managed</span></div>
  <details><summary>Deployment options</summary><p>${esc(R.text)}</p>${R.src.map(s=>`<p class="k"><a href="${esc(s[1])}" target="_blank" rel="noopener">${esc(s[0])}</a></p>`).join('')}</details>
  ${ri?`<div class="dzverdict ${ri.lvl==='warn'?'bad':'caution'}"><b>${esc(ri.t)} · this design runs ${esc(RUNTXT[doc.run].toLowerCase())}</b>${esc(ri.d)}</div>`:''}`}
function neigh(cid){const out=[];D.conn.forEach(e=>{if(e.a===cid)out.push({o:e.b,dir:'to',e});else if(e.b===cid)out.push({o:e.a,dir:'from',e})});return out.sort((x,y)=>y.e.uses.length-x.e.uses.length)}
function guideFlow(n){const F=FLOW[n.cid];const outs=doc.edges.filter(e=>e.a===n.id),ins=doc.edges.filter(e=>e.b===n.id);
  return `<p class="k">Flow tool · ${esc(F.t)}</p><h3>${esc(n.t)}</h3><p>${esc(FLOWHELP[n.cid])}</p>
  <label class="k" for="gt">${n.cid==='f_dec'?'Question':n.cid==='f_loop'?'What it repeats over, or until when':'Title'}</label><input type="text" id="gt" data-f="t" value="${esc(n.t)}">
  ${seg('later',n.later?'later':'now',[['now','In this design'],['later','Planned for later']])}
  ${outs.length||ins.length?`<h4>Lines</h4><ul>${ins.map(e=>`<li class="dzrow"><span class="t">From <b>${esc(byId(e.a).t)}</b><small>${esc(KNAME[e.k]||e.k)}${e.l?' · '+esc(e.l):''}</small></span><button type="button" class="bx ghost sm" data-act="pickedge" data-e="${e.id}">Select</button></li>`).join('')}${outs.map(e=>`<li class="dzrow"><span class="t">To <b>${esc(byId(e.b).t)}</b><small>${esc(KNAME[e.k]||e.k)}${e.l?' · '+esc(e.l):''}</small></span><button type="button" class="bx ghost sm" data-act="pickedge" data-e="${e.id}">Select</button></li>`).join('')}</ul>`:`<p class="k">Drag from the round handle on its right edge to draw a line out of it.</p>`}
  <h4>Notes</h4><textarea rows="3" data-f="note" placeholder="Rules, owners, open questions">${esc(n.note)}</textarea>
  <div class="dzlinks"><button type="button" class="bx ghost sm" data-act="del">Remove from the design</button></div>`}
function guideFrame(n){const P=n.prod&&PROD[n.prod];
  if(!P)return `<p class="k">Flow tool · Group</p><h3>${esc(n.t)}</h3><p>${esc(FLOWHELP.frame)} Drag its title bar to move it and the corner to resize it.</p>
    <label class="k" for="gt">Title</label><input type="text" id="gt" data-f="t" value="${esc(n.t)}"><label class="k" for="gs">Subtitle</label><input type="text" id="gs" data-f="s" value="${esc(n.s)}">
    <h4>Notes</h4><textarea rows="3" data-f="note" placeholder="What belongs together and why">${esc(n.note)}</textarea><div class="dzlinks"><button type="button" class="bx ghost sm" data-act="del">Remove the frame</button></div>`;
  if(n.part){const src=byId(n.part),M=owned(n);return `<p class="k">${esc(P.n)} · parts</p><h3>${esc(n.t)}</h3><p>${M.length} parts from the architecture stack on Product Architectures. Double-click a part that has parts of its own to go one level deeper.</p>
    <div class="dzlinks">${src?`<button type="button" class="bx tertiary sm" data-act="pick" data-n="${src.id}">Select ${esc(src.t)}</button>`:''}<a class="bx tertiary sm" href="products.html#${esc(P.id)}${src&&src.ref?'/'+esc(src.ref):''}">Open on Product Architectures</a><button type="button" class="bx ghost sm" data-act="del">Remove these parts</button></div>`}
  const wb=P.wb.filter(b=>CAT[b]);
  return `<p class="k">Detailed architecture · ${esc(P.f)}</p><h3>${esc(P.n)}</h3><p class="k">${esc(P.v||'')}</p><p>${esc(P.sum)}</p>
  <p class="k">${P.nodes.length} parts in ${n.lanes.length} lanes, ${P.links.length} numbered connections. Double-click a part marked “parts” to break it down.</p>
  <div class="dzlinks"><a class="lk" href="products.html#${esc(P.id)}">Product Architectures</a><button type="button" class="bx ghost sm" data-act="del">Remove the details</button></div>
  <details><summary>Planes</summary><ul>${P.planes.map(([a,b])=>`<li class="dzrow"><span class="t"><b>${esc(a)}</b><small>${esc(b)}</small></span></li>`).join('')}</ul></details>
  <details><summary>Key design decisions (${P.dec.length})</summary><ul>${P.dec.map(d=>`<li class="dzrow"><span class="t"><b>${esc(d[0])}</b><small>${esc(d[1])}${d[2]?' '+esc(d[2]):''}</small></span></li>`).join('')}</ul></details>
  ${wb.length?`<h4>On the whiteboard</h4><ul>${wb.map(b=>{const on=onCanvas(b);return `<li class="dzrow"><span class="dzlvl ${on?'ok':''}"></span><span class="t"><b>${esc(CAT[b].t)}</b><small>${esc(CAT[b].s)}</small></span>${on?'':`<button type="button" class="bx tertiary sm" data-act="addwb" data-cid="${b}">Add</button>`}</li>`}).join('')}</ul>`:''}
  <h4>Notes</h4><textarea rows="3" data-f="note" placeholder="Sizing, topology, open questions">${esc(n.note)}</textarea>`}
function guideRc(n){const P=PROD[n.prod],c=COMP[n.prod]&&COMP[n.prod][n.ref],k=partsOf(n),done=doc.nodes.find(m=>m.part===n.id);
  const L=doc.edges.filter(e=>e.cv&&(e.a===n.id||e.b===n.id));
  return `<p class="k">${esc(P?P.n:'')} · ${esc(LANEN[n.lane]||'')}</p><h3>${esc(n.t)}</h3><p class="k">${esc(n.s)}</p>
  ${c?`<p>${esc(c.d)}</p>${c.v?`<span class="tag blue">${esc(c.v)}</span>`:''}`:''}
  ${k.length?`<h4>Its parts</h4><ul>${k.map(x=>`<li class="dzrow" title="${esc(x.d||'')}"><span class="t"><b>${esc(x.n)}</b> <small>${esc(x.s)}</small></span></li>`).join('')}</ul>
    <div class="dzlinks"><button type="button" class="bx ${done?'tertiary':'primary'} sm" data-act="break">${done?'Show its parts':'Break down on the canvas'}</button></div>`:''}
  ${L.length?`<h4>Connections in the reference architecture</h4><ul>${L.map(e=>{const o=byId(e.a===n.id?e.b:e.a);return `<li class="dzrow"><span class="t"><b>${e.num?e.num+'. ':''}${e.a===n.id?'To':'From'} ${esc(o?o.t:'')}</b><small>${esc(e.l)} · ${esc(KNAME[e.k]||e.k)}</small></span><button type="button" class="bx ghost sm" data-act="pickedge" data-e="${e.id}">Select</button></li>`}).join('')}</ul>`:''}
  <div class="dzlinks">${P?`<a class="bx tertiary sm" href="products.html#${esc(P.id)}${n.ref?'/'+esc(n.ref):''}">Open on Product Architectures</a>`:''}<button type="button" class="bx ghost sm" data-act="del">Remove this part</button></div>
  <h4>Notes</h4><textarea rows="3" data-f="note" placeholder="Sizing, ownership, open questions">${esc(n.note)}</textarea>`}
function guideNode(n){const c=CAT[n.cid];let h='';
  if(n.l==='flow')return guideFlow(n);if(n.l==='frame')return guideFrame(n);if(n.l==='rc')return guideRc(n);
  if(!c){return `<p class="k">${n.l==='note'?'Note':'Your own part'}</p><label class="k" for="gt">Title</label><input type="text" id="gt" data-f="t" value="${esc(n.t)}">
    ${n.l==='note'?'':`<label class="k" for="gs">Subtitle</label><input type="text" id="gs" data-f="s" value="${esc(n.s)}">`}
    <h4>Notes</h4><textarea rows="4" data-f="note" placeholder="Why it is here, who owns it">${esc(n.note)}</textarea>
    <div class="dzlinks"><button type="button" class="bx ghost sm" data-act="del">Remove from the design</button></div>`}
  const gen=n.cid==='sys'||n.cid==='chan';
  h+=`<p class="k">${esc(LNAME[c.l]||'')}${c.hero?' · IBM hero product':''}</p><h3>${esc(n.t)}</h3><p class="k">${esc(n.s)}</p>`;
  if(gen)h+=`<label class="k" for="gt">Name</label><input type="text" id="gt" data-f="t" value="${esc(n.t)}"><label class="k" for="gs">What it is</label><input type="text" id="gs" data-f="s" value="${esc(n.s)}">`;
  h+=`<p>${esc(c.d)}</p>${seg('later',n.later?'later':'now',[['now','In this design'],['later','Planned for later']])}`;
  if(!gen)h+=`<div class="dzlinks"><a class="lk" href="index.html#deep-${c.id}">Deep dive</a>${c.prod.map(([p,nm])=>`<a class="lk" href="products.html#${p}">${esc(nm)} architecture</a>`).join('')}<a class="lk" href="${esc(c.src[1])}" target="_blank" rel="noopener" title="${esc(c.src[0])}">Source</a></div>`;
  if(c.prod.length){h+=`<h4>Detailed architecture</h4><ul>`+c.prod.map(([pid,nm])=>{const F=doc.nodes.find(m=>m.l==='frame'&&m.prod===pid&&!m.part),P=PROD[pid];
      return `<li class="dzrow"><span class="dzlvl ${F?'ok':'info'}"></span><span class="t"><b>${esc(nm)}</b><small>${P?P.nodes.length+' parts, '+P.links.length+' connections':''}</small></span><button type="button" class="bx ${F?'ghost':'tertiary'} sm" data-act="expand" data-p="${pid}">${F?'Show':'Lay out'}</button></li>`}).join('')+'</ul>'}
  h+=runHTML(n);
  const L=depList(c.id);if(L.length){h+='<h4>What it relies on</h4><ul>'+L.map(d=>`<li class="dzrow"><span class="dzlvl ${d.on?'ok':d.lvl}"></span><span class="t"><b>${esc(d.alts.map(a=>CAT[a].t).join(' or '))}</b> <span class="tag ${d.lvl==='need'?'red':'warm'}">${d.lvl==='need'?'needed':'usually added'}</span><small>${esc(d.why)}</small></span>${d.on?'':`<button type="button" class="bx tertiary sm" data-act="adddep" data-cid="${d.alts[0]}">Add</button>`}</li>`).join('')+'</ul>'}
  const N=neigh(c.id).filter(x=>x.o!==c.id);
  if(N.length){const row=x=>{const on=x.o!=='sys'&&x.o!=='chan'?onCanvas(x.o):null,done=on&&connected(n.id,on.id);
    return `<li class="dzrow"><span class="dzlvl ${done?'ok':x.e.k==='ctl'?'info':''}"></span><span class="t"><b>${x.dir==='to'?'To':'From'} ${esc(CAT[x.o].t)}</b> ${x.e.k==='ctl'?'<span class="tag purple">control</span>':''}<small>${esc(x.e.uses[0][3])} · ${x.e.uses.length} use case${x.e.uses.length>1?'s':''}</small></span>${done?'':`<button type="button" class="bx tertiary sm" data-act="addnb" data-cid="${x.o}" data-dir="${x.dir}">${on?'Connect':'Add'}</button>`}</li>`};
    h+=`<h4>Connections the use cases make</h4><ul>${N.slice(0,5).map(row).join('')}</ul>`+(N.length>5?`<details><summary>${Math.min(N.length,14)-5} more</summary><ul>${N.slice(5,14).map(row).join('')}</ul></details>`:'')}
  h+=`<h4>Notes</h4><textarea rows="2" data-f="note" placeholder="Decisions, owners, open questions">${esc(n.note)}</textarea>`;
  return h}
function usesHTML(e){return e.uses.slice(0,6).map(u=>`<div class="dzuse"><span class="who">${esc(u[2])}</span><br><a href="index.html#uc-${esc(u[0])}"><b>${esc(u[1])}</b></a><br><span class="lab">${esc(u[3])}</span><br>${esc(u[4])}</div>`).join('')+(e.uses.length>6?`<p class="k">and ${e.uses.length-6} more use cases</p>`:'')}
function guideEdge(e){const A=byId(e.a),B=byId(e.b),v=verdict(e.a,e.b);let h=`<p class="k">Connection</p><h3>${esc(A.t)} <span aria-hidden="true">&rarr;</span><span class="sr"> to </span> ${esc(B.t)}</h3>`;
  if(v.k==='ok'||v.k==='ctl')h+=`<div class="dzverdict ${v.k}"><b>${v.k==='ctl'?'A control link the use cases draw':'A data flow the use cases rely on'}</b>Used in ${v.e.uses.length} use case${v.e.uses.length>1?'s':''} on the whiteboard.</div>`;
  if(v.av)h+=`<div class="dzverdict ${v.av.lvl==='avoid'&&!v.e?'bad':'caution'}"><b>${v.av.lvl==='avoid'&&!v.e?'A connection to avoid':'Check this connection'}</b>${esc(v.av.why)}</div>`+(v.av.route.length?`<p class="dzroute">Instead: ${esc([A.t,...v.av.route.map(r=>CAT[r].t),B.t].join(' → '))}</p><button type="button" class="bx primary sm" data-act="route" data-r="${v.av.route.join(',')}">Use this route instead</button>`:'')+(v.av.inst?`<p class="dzroute">Instead: ${esc(v.av.inst[2])} → ${esc(CAT[v.av.inst[1]].t)}</p><button type="button" class="bx primary sm" data-act="inst">Draw that instead</button>`:'');
  if(v.k==='rev')h+=`<div class="dzverdict caution"><b>The use cases run this the other way</b>In the use cases the data flows from ${esc(B.t)} to ${esc(A.t)}.</div><button type="button" class="bx primary sm" data-act="rev">Reverse the direction</button>`;
  if(v.k==='none')h+=`<div class="dzverdict"><b>Not in any use case on the whiteboard</b>${v.route?'The use cases reach it through '+esc(v.route.map(r=>CAT[r].t).join(', then '))+'.':'Say in the label what it carries, and confirm it in discovery.'}</div>`+(v.route?`<button type="button" class="bx tertiary sm" data-act="route" data-r="${v.route.join(',')}">Use that route</button>`:'');
  if(v.k==='free')h+=`<div class="dzverdict"><b>Your own connection</b>Say in the label what it carries.</div>`;
  if(e.k==='loop')h+=`<div class="dzverdict ctl"><b>Loop back</b>The flow returns to ${esc(B.t)} and repeats the steps after it.</div>`;
  if(e.cv&&e.num)h+=`<div class="dzverdict ok"><b>Connection ${e.num} of ${esc(PROD[A.prod]?PROD[A.prod].n:'the product')}</b>${esc(KNAME[e.k]||e.k)}, from its reference architecture on Product Architectures.</div>`;
  h+=`<h4>Label</h4><input type="text" data-ef="l" value="${esc(e.l)}" maxlength="40" placeholder="What it carries">`;
  if(A.cid==='f_dec')h+=`<div class="dzlinks" style="margin-top:8px">${['Yes','No','Otherwise'].map(x=>`<button type="button" class="bx ghost sm" data-act="lbl" data-v="${x}">${x}</button>`).join('')}</div>`;
  h+=`<h4>Kind</h4>${seg('ekind',e.k,[['data','Data flow'],['ctl','Control link'],['repl','Replication'],['obs','Telemetry']])}${seg('ekind',e.k,[['flow','Flow'],['loop','Loop back'],['drill','Detail']])}${seg('elater',e.later?'later':'now',[['now','In this design'],['later','Planned for later']])}`;
  h+=`<div class="dzlinks"><button type="button" class="bx ghost sm" data-act="rev">Reverse</button><button type="button" class="bx ghost sm" data-act="del">Delete</button></div>`;
  const ue=v.e||(v.rev);if(ue&&ue.uses){h+=`<h4>What it carries in the use cases</h4>${usesHTML(ue)}`}
  return h}
function guide(){if(selE){const e=doc.edges.find(x=>x.id===selE);if(e)return guideEdge(e)}if(sel){const n=byId(sel);if(n)return guideNode(n)}
  const nb=doc.nodes.filter(n=>CAT[n.cid]&&D.ibm.includes(CAT[n.cid].l)).length,F=review(),w=F.filter(f=>f.l==='warn').length;
  return `<p class="k">Design overview</p><h3>${esc(doc.title||'Untitled design')}</h3><p>${doc.nodes.length} parts, ${nb} IBM building blocks, ${doc.edges.length} connections. Runs: ${esc(RUNTXT[doc.run])}.${F.length?` The review has ${w?w+' warning'+(w>1?'s':'')+' and ':''}${F.length-w} suggestion${F.length-w===1?'':'s'}.`:''}</p>
  ${F.length?`<button type="button" class="bx tertiary sm" data-act="goreview">Open the review</button>`:''}
  <p class="k" style="margin-top:12px">Select a block or a line to see why it is there.</p>
  <details><summary>How it works</summary><ul class="dzhow">
  <li class="dzrow"><span class="t">Click or drag blocks, flow tools and products from the list. A product block brings its detailed architecture; double-click a part to break it down.</span></li>
  <li class="dzrow"><span class="t">Drag from a block's round handle to another block, or use <b>Connect</b>. Lines are checked against the ${D.conn.length} connections the use cases make; a line back to an earlier step is a loop.</span></li>
  <li class="dzrow"><span class="t">Zoom with the wheel or a pinch, drag the canvas to pan, <b>0</b> fits, <b>F</b> is full screen.</span></li></ul></details>
  <h4>Design notes</h4><textarea rows="3" data-f="dnote" placeholder="Scope, constraints, who was in the room">${esc(doc.note)}</textarea>`}
$('#pan-guide').addEventListener('click',e=>{const b=e.target.closest('[data-act]');if(!b)return;const a=b.dataset.act;
  const n=sel&&byId(sel),ed=selE&&doc.edges.find(x=>x.id===selE);
  if(a==='later'&&n){n.later=b.dataset.v==='later';commit()}
  else if(a==='del')delSel();
  else if(a==='adddep'&&n){const m=addBlock(b.dataset.cid,{select:false,commit:false,near:[n.x+n.w+160,n.y+n.h/2]});const v=verdict(n.id,m.id),r=verdict(m.id,n.id);if(v.e)addEdge(n.id,m.id);else if(r.e)addEdge(m.id,n.id);commit()}
  else if(a==='addnb'&&n){const cid=b.dataset.cid;let m=cid!=='sys'&&cid!=='chan'?onCanvas(cid):null;if(!m)m=mk(cid,{near:[n.x+n.w/2+(b.dataset.dir==='to'?230:-230),n.y+n.h/2+40]});
    if(b.dataset.dir==='to')addEdge(n.id,m.id);else addEdge(m.id,n.id);commit()}
  else if(a==='route'&&ed)useRoute(ed,b.dataset.r.split(','));
  else if(a==='inst'&&ed){const v=verdict(ed.a,ed.b),I=v.av.inst,B=byId(ed.b),A=byId(ed.a);doc.edges=doc.edges.filter(x=>x.id!==ed.id);selE=null;
    const pick=(cid,near,nm)=>(cid==='sys'||cid==='chan')?(doc.nodes.find(n=>n.cid===cid&&n.t===nm)||mk(cid,{t:nm,s:I[3],near})):(onCanvas(cid)||mk(cid,{near}));
    const x=pick(I[0],[A.x+A.w/2,A.y+A.h/2+140],I[2]),y=pick(I[1],[B.x+B.w/2,B.y+B.h/2],I[2]);addEdge(x.id,y.id);commit();msg('Drawn: '+x.t+' to '+y.t+'.')}
  else if(a==='rev'&&ed){[ed.a,ed.b]=[ed.b,ed.a];commit()}
  else if(a==='ekind'&&ed){ed.k=b.dataset.v;commit()}
  else if(a==='elater'&&ed){ed.later=b.dataset.v==='later';commit()}
  else if(a==='goreview')showTab('review');
  else if(a==='lbl'&&ed){ed.l=b.dataset.v;commit()}
  else if(a==='pickedge'){selE=b.dataset.e;sel=null;render();panel()}
  else if(a==='pick'){sel=b.dataset.n;selE=null;const m=byId(sel);render();panel();if(m)reveal(m)}
  else if(a==='break'&&n)breakDown(n);
  else if(a==='expand'&&n){const F=expandProduct(b.dataset.p,{from:n});sel=F.id;selE=null;commit();showFrame(F)}
  else if(a==='addwb'&&n){const m=addBlock(b.dataset.cid,{select:false,commit:false,at:[n.x,n.y-NH-60]});if(!connected(m.id,n.id))addEdge(m.id,n.id,{k:'drill',l:'detailed architecture'});commit()}});
$('#pan-guide').addEventListener('input',e=>{const f=e.target.dataset.f,ef=e.target.dataset.ef;
  if(f==='dnote'){doc.note=e.target.value;quiet();return}
  const n=sel&&byId(sel);if(f&&n){n[f]=e.target.value;quiet();if(f!=='note'){const g=$(`.dzn[data-n="${n.id}"]`);if(g)g.outerHTML=nodeSVG(n,true)}return}
  const ed=selE&&doc.edges.find(x=>x.id===selE);if(ef&&ed){ed[ef]=e.target.value;quiet();$('#dzedges').innerHTML=edgesSVG(true)}});
let qT=0;function quiet(){clearTimeout(qT);qT=setTimeout(()=>{const s=JSON.stringify(doc);if(s!==last){UNDO.push(last);REDO=[];last=s;save();ubtn()}},600)}

/* ---------------------------------------------------------------- review */
function review(){const F=[],has=cid=>!!onCanvas(cid),ibm=doc.nodes.filter(isIBM),T=c=>CAT[c].t;
  if(!doc.nodes.length)return F;
  // what each block relies on
  doc.nodes.forEach(n=>{depList(n.cid).forEach(d=>{if(d.on)return;if(d.lvl==='need')F.push({l:'warn',t:`${n.t} needs ${d.alts.map(T).join(' or ')}`,d:d.why,sel:n.id,add:d.alts[0]})})});
  // connections to avoid
  doc.edges.forEach(e=>{const v=verdict(e.a,e.b);if(v.k==='bad')F.push({l:'warn',t:`Avoid ${byId(e.a).t} to ${byId(e.b).t}`,d:v.av.why,selE:e.id})});
  // where it runs
  doc.nodes.forEach(n=>{const ri=runIssue(n);if(ri)F.push({l:ri.lvl==='warn'?'warn':'info',t:`${n.t}: ${ri.t.toLowerCase()}`,d:ri.d,sel:n.id})});
  if((doc.run==='self'||doc.run==='country')&&ibm.length&&!has('pl_ocp'))F.push({l:'warn',t:'Nothing to run it on',d:'A self-managed or in-country design runs the IBM software on Red Hat OpenShift, the same way on premises, at the edge and in a cloud region.',add:'pl_ocp'});
  if(doc.run==='country'&&ibm.length&&!has('pl_sov'))F.push({l:'info',t:'In-country control',d:'IBM Sovereign Core adds a customer-operated control plane, in-boundary identity and encryption, and continuous compliance evidence.',add:'pl_sov'});
  if(doc.run==='any'&&ibm.length>=4)F.push({l:'info',t:'Where will it run?',d:'Pick managed cloud, self-managed or in-country above the canvas. It decides which blocks need a self-managed route.'});
  // supporting services
  if(ibm.length>=5&&!['op_apptio','op_cloud','op_kube'].some(has))F.push({l:'info',t:'No cost visibility',d:'Apptio, Cloudability and Kubecost give every workload an owner and a cost, in the cloud, on Kubernetes or on premises.',add:'op_kube'});
  if(ibm.some(n=>['da_wxd','mx_manage','da_cc','da_mdm'].includes(n.cid))&&doc.run!=='cloud'&&!has('pl_fusion'))F.push({l:'info',t:'Backup and recovery',d:'IBM Fusion backs up the data services and Maximo history and recovers them in another site.',add:'pl_fusion'});
  if(doc.nodes.some(n=>n.cid==='chan')&&ibm.length&&!has('pl_id'))F.push({l:'info',t:'Who signs in?',d:'IBM Verify signs in customers, partners and staff, with consent, and agents act with the signed-in person\'s rights.',add:'pl_id'});
  if(ibm.length>=3&&!doc.nodes.some(n=>n.cid==='chan'))F.push({l:'info',t:'Who is it for?',d:'Every use case starts or ends with customers, partners, authorities or staff. Add them, so the design is for people, not for the platform.',add:'chan'});
  // unconnected
  const lone=ibm.filter(n=>!doc.edges.some(e=>e.a===n.id||e.b===n.id));if(lone.length&&doc.nodes.length>1)F.push({l:'info',t:`${lone.length} block${lone.length>1?'s':''} not connected`,d:lone.map(n=>n.t).join(', ')+'. Every block on the board should carry data or support a block that does.',sel:lone[0].id});
  // connections no use case makes
  const unk=doc.edges.filter(e=>verdict(e.a,e.b).k==='none');if(unk.length)F.push({l:'info',t:`${unk.length} connection${unk.length>1?'s':''} not in any use case`,d:'Say in the label what each carries, and confirm it in discovery.',selE:unk[0].id});
  // hero products
  const miss=D.heroes.filter(h=>!has(h));if(ibm.length>=5&&miss.length)F.push({l:'info',t:`${miss.length} hero product${miss.length>1?'s':''} not used yet`,d:miss.map(T).join(', ')+'. Each appears in every customer architecture on the whiteboard.',heroes:true});
  return F}
function badge(){const F=review(),w=F.filter(f=>f.l==='warn').length,b=$('#dzbadge');b.textContent=w?String(w):F.length?String(F.length):'';b.classList.toggle('info',!w)}
function reviewHTML(){const F=review();if(!doc.nodes.length)return '<p class="k">Design review</p><h3>Nothing to review yet</h3><p>Add blocks and the review checks them as you go: what each relies on, connections to avoid, where it runs, and the supporting services every customer architecture has.</p>';
  const w=F.filter(f=>f.l==='warn').length;
  return `<p class="k">Design review</p><h3>${F.length?`${w} warning${w===1?'':'s'}, ${F.length-w} suggestion${F.length-w===1?'':'s'}`:'Nothing to fix'}</h3>
  ${F.length?'':'<p>Every block has what it relies on, no connection is one to avoid, and every block runs where the design runs.</p>'}
  <ul>${F.map((f,i)=>`<li class="dzrow"><span class="dzlvl ${f.l}"></span><span class="t"><b>${esc(f.t)}</b><small>${esc(f.d)}</small></span>${f.add?`<button type="button" class="bx tertiary sm" data-ri="${i}" data-r="add">Add</button>`:f.heroes?`<button type="button" class="bx tertiary sm" data-ri="${i}" data-r="heroes">Add all</button>`:f.sel||f.selE?`<button type="button" class="bx ghost sm" data-ri="${i}" data-r="show">Show</button>`:''}</li>`).join('')}</ul>`}
$('#pan-review').addEventListener('click',e=>{const b=e.target.closest('[data-ri]');if(!b)return;const f=review()[+b.dataset.ri];if(!f)return;
  if(b.dataset.r==='add'){const n=addBlock(f.add,{select:false,commit:false});const s=f.sel&&byId(f.sel);if(s){const v=verdict(s.id,n.id),r=verdict(n.id,s.id);if(v.e)addEdge(s.id,n.id);else if(r.e)addEdge(n.id,s.id)}commit()}
  else if(b.dataset.r==='heroes'){D.heroes.forEach(h=>{if(!onCanvas(h))mk(h,{})});if(doc.lanes)arrange();commit();fit()}
  else{if(f.selE){selE=f.selE;sel=null}else{sel=f.sel;selE=null}const n=sel&&byId(sel);if(n)reveal(n);render();showTab('guide')}});

/* ---------------------------------------------------------------- start from a customer */
function openDlg(html){$('#dzdlgb').innerHTML=html;$('#dzdlg').hidden=false;const f=$('#dzdlg button');if(f)f.focus()}
function closeDlg(){$('#dzdlg').hidden=true}
$('#dzdlg').addEventListener('click',e=>{if(e.target===$('#dzdlg')||e.target.closest('.mclose'))closeDlg()});
function chooseCustomer(){openDlg(`<p class="k">Start from a customer</p><h2>Which customer?</h2><p>Each one loads with their own channels and systems, connected the way the whiteboard draws them. You can change everything afterwards.</p><div class="dzst-g">${$('.dzst-g').innerHTML}</div>`)}
function chooseStart(cid){const c=D.starts.find(x=>x.id===cid);if(!c)return;
  openDlg(`<p class="k">${esc(c.industry)} · ${esc(c.name)}</p><h2>${esc(c.theme)}</h2><p>Load their whole architecture, or one use case end to end.</p>
  <ul class="dzucl"><li><button type="button" class="full" data-full="${c.id}"><b>Their full architecture</b>Every block their strategy pillars and use cases rely on, with every connection the use cases make.</button></li>
  ${c.ucs.map(u=>`<li><button type="button" data-uc="${u.id}"><b>${esc(u.name)}</b>${esc(u.q)}</button></li>`).join('')}</ul>`)}
$('#dzdlgb').addEventListener('click',e=>{const s=e.target.closest('.dzst-c'),f=e.target.closest('[data-full]'),u=e.target.closest('[data-uc]');
  if(s)chooseStart(s.dataset.c);else if(f){closeDlg();loadFull(f.dataset.full)}else if(u){closeDlg();loadUc(u.dataset.uc)}});
$('.dzempty .dzst-g').addEventListener('click',e=>{const s=e.target.closest('.dzst-c');if(s)chooseStart(s.dataset.c)});
function genName(c,n){if(n.startsWith('sy'))return c.sy[n];if(n.startsWith('ch'))return c.ch[n];return null}
function build(c,ucs,blocks,title){const d=blank();d.title=title;d.from=c.id;const save=doc;doc=d;const map={};
  const node=n=>{if(map[n])return map[n];const g=n.startsWith('sy')?'sys':n.startsWith('ch')?'chan':n;const nm=genName(c,n);const m=mk(g,nm?{t:nm[0],s:nm[1],at:[0,0]}:{at:[0,0]});map[n]=m;return m};
  blocks.forEach(node);
  ucs.forEach(u=>{u.steps.forEach(s=>node(s.n));u.steps.forEach((s,i)=>{u.p[i].forEach(f=>{const a=node(u.steps[f].n),b=node(s.n);if(a!==b&&!connected(a.id,b.id))addEdge(a.id,b.id,{k:'data',l:ucs.length===1?u.lab[i]:''})})});
    Object.values(u.ctl).forEach(L=>L.forEach(([a,b,lab])=>{const A=node(a),B=node(b);if(!connected(A.id,B.id))addEdge(A.id,B.id,{k:'ctl',l:ucs.length===1?lab:''})}))});
  doc.nodes.forEach((n,i)=>{n.x=i*10;n.y=0});arrange(ucs.length===1?150:40);const out=doc;doc=save;return out}
function loadFull(cid){const c=D.starts.find(x=>x.id===cid);if(!c)return;const blocks=[...new Set([...Object.keys(c.ch),...c.pillars.flatMap(p=>p.n),...Object.keys(c.sy)])];
  replaceDoc(build(c,c.ucs,blocks,c.name+': full architecture'),`Loaded ${c.name}'s full architecture. Select any block or line to see why it is there.`)}
function loadUc(id){for(const c of D.starts){const u=c.ucs.find(x=>x.id===id);if(u){replaceDoc(build(c,[u],[],u.name),`Loaded the use case "${u.name}" from ${c.name}.`);return}}}

/* ---------------------------------------------------------------- toolbar */
function toggleConnect(){connectMode=!connectMode;connFrom=null;$('#dzconn').setAttribute('aria-pressed',String(connectMode));svg.classList.toggle('connecting',connectMode);msg(connectMode?'Connect: select the block the data comes from, then the block it goes to. Esc to stop.':'');render()}
$('#dzconn').addEventListener('click',toggleConnect);
$('#dznew').addEventListener('click',()=>{if(doc.nodes.length&&!confirmNew())return;startBlank()});
$('#dzblankgo').addEventListener('click',()=>startBlank());
function confirmNew(){return true}
$('#dzfrom').addEventListener('click',chooseCustomer);
$('#dzundo').addEventListener('click',undo);$('#dzredo').addEventListener('click',redo);$('#dzdel').addEventListener('click',delSel);
$('#dzarr').addEventListener('click',()=>{if(!doc.nodes.length)return;arrange();commit();fit()});
$('#dzzi').addEventListener('click',()=>zoomAt(1.25,null,null,true));$('#dzzo').addEventListener('click',()=>zoomAt(1/1.25,null,null,true));$('#dzfit').addEventListener('click',()=>fit(true));
$('#dzzpct').addEventListener('click',()=>zoomTo(1,null,null,true));
/* full screen: the toolbar, list, canvas and panel fill the screen; a fixed layout stands in where the browser has no Fullscreen API */
const FSEL=$('#designer');function isFull(){return document.fullscreenElement===FSEL||FSEL.classList.contains('dzfull')}
function syncFull(){const f=isFull();document.body.classList.toggle('dzfs',f);$('#dzfs').setAttribute('aria-pressed',String(f));$('#dzfs').title=f?'Exit full screen (F or Esc)':'Full screen (F)';$('#dzfs .lbl').textContent=f?'Exit full screen':'Full screen';requestAnimationFrame(()=>fit())}
function toggleFull(){if(isFull()){if(document.fullscreenElement)document.exitFullscreen();else{FSEL.classList.remove('dzfull');syncFull()}}
  else if(FSEL.requestFullscreen)FSEL.requestFullscreen().catch(()=>{FSEL.classList.add('dzfull');syncFull()});else{FSEL.classList.add('dzfull');syncFull()}}
$('#dzfs').addEventListener('click',toggleFull);document.addEventListener('fullscreenchange',syncFull);
/* the right panel can be hidden for more canvas */
function setSide(open){$('.dzwork').classList.toggle('noside',!open);$('#dzside').setAttribute('aria-pressed',String(open));try{localStorage.setItem('dzSide',open?'on':'off')}catch(e){}}
$('#dzside').addEventListener('click',()=>{setSide($('.dzwork').classList.contains('noside'));requestAnimationFrame(()=>fit(true))});
try{if(localStorage.getItem('dzSide')==='off')setSide(false)}catch(e){}
$('#dztitle').addEventListener('input',e=>{doc.title=e.target.value;quiet()});
$('#dzrun').addEventListener('change',e=>{doc.run=e.target.value;commit()});
$('#tab-guide').addEventListener('click',()=>showTab('guide'));$('#tab-review').addEventListener('click',()=>showTab('review'));
$('#dzopen').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;f.text().then(t=>{try{const d=JSON.parse(t);if(!Array.isArray(d.nodes))throw 0;replaceDoc(d,'Opened '+f.name+'.')}catch(x){msg('That file is not a design file from this page.')}});e.target.value=''});

/* ---------------------------------------------------------------- share and export */
const b64=s=>btoa(String.fromCharCode(...new TextEncoder().encode(s))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const unb64=s=>new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0)));
$('#dzshare').addEventListener('click',()=>{const url=location.href.split('#')[0]+'#d='+b64(JSON.stringify(doc));
  const done=()=>msg('Link copied. It carries the whole design; nothing is uploaded.');
  if(navigator.clipboard)navigator.clipboard.writeText(url).then(done,()=>{history.replaceState(null,'',url);msg('The link is in the address bar. Copy it from there.')});else{history.replaceState(null,'',url);msg('The link is in the address bar. Copy it from there.')}});
$('#dzx').addEventListener('click',()=>{const m=$('#dzxm'),o=m.hidden;m.hidden=!o;$('#dzx').setAttribute('aria-expanded',String(o))});
document.addEventListener('click',e=>{if(!e.target.closest('.dzexp')){$('#dzxm').hidden=true;$('#dzx').setAttribute('aria-expanded','false')}});
$('#dzxm').addEventListener('click',e=>{const b=e.target.closest('[data-x]');if(!b)return;$('#dzxm').hidden=true;exportAs(b.dataset.x)});
const fname=ext=>(doc.title||'design').replace(/[^\w\- ]+/g,'').trim().replace(/\s+/g,'-').toLowerCase().slice(0,60)+'.'+ext;
function download(name,data,type){const a=document.createElement('a');a.href=URL.createObjectURL(data instanceof Blob?data:new Blob([data],{type}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
function pictureSVG(){const b=bbox()||{x:0,y:0,w:400,h:200},p=30,W=Math.ceil(b.w+2*p),H=Math.ceil(b.h+2*p+30);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${b.x-p} ${b.y-p-30} ${W} ${H}" width="${W}" height="${H}" font-family="IBM Plex Sans, Helvetica Neue, Arial, sans-serif"><defs>${markers()}</defs><rect x="${b.x-p}" y="${b.y-p-30}" width="${W}" height="${H}" fill="#fff"/>`+
  `<text x="${b.x}" y="${b.y-p+4}" font-size="16" font-weight="600" fill="#17263a">${esc(doc.title||'Untitled design')}</text>`+bandsSVG()+framesSVG(false)+edgesSVG(false)+doc.nodes.map(n=>nodeSVG(n,false)).join('')+'</svg>'}
const DIOSH={pill:'rounded=1;arcSize=50;',round:'rounded=1;arcSize=12;',diamond:'rhombus;',hex:'shape=hexagon;perimeter=hexagonPerimeter2;size=0.09;',circle:'ellipse;',clock:'ellipse;',bar:'rounded=0;',cyl:'shape=cylinder3;boundedLbl=1;size=8;',doc:'shape=document;boundedLbl=1;size=0.2;'};
function drawio(){const X=s=>esc(s).replace(/\n/g,'&#xa;');let id=2,map={};const cells=[];
  doc.nodes.filter(n=>n.l==='frame').sort((a,b)=>depth(a)-depth(b)).forEach(n=>{map[n.id]='v'+(id++);const P=n.prod&&PROD[n.prod];
    cells.push(`<mxCell id="${map[n.id]}" value="${X('<b>'+esc(n.t)+'</b> '+esc(n.s||''))}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=${P?'#f8faf9':'none'};strokeColor=${P?'#2a66b0':'#8794a0'};${P?'':'dashed=1;'}verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;" vertex="1" parent="1"><mxGeometry x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" as="geometry"/></mxCell>`);
    (n.lanes||[]).forEach(([l,ry,lh],i)=>cells.push(`<mxCell id="v${id++}" value="${X(LANEN[l]||l)}" style="rounded=0;whiteSpace=wrap;html=1;fillColor=${i%2?'#f1f4f4':'#f8faf9'};strokeColor=none;align=left;spacingLeft=14;fontSize=11;fontStyle=1;fontColor=#4a5a6c;" vertex="1" parent="1"><mxGeometry x="${n.x+1}" y="${n.y+ry}" width="${n.w-2}" height="${lh}" as="geometry"/></mxCell>`))});
  doc.nodes.filter(n=>n.l!=='frame').forEach(n=>{map[n.id]='v'+(id++);const Fl=n.l==='flow'&&FLOW[n.cid];
    if(Fl){const out=Fl.sh==='circle'||Fl.sh==='clock'||Fl.sh==='bar';cells.push(`<mxCell id="${map[n.id]}" value="${X(n.t)}" style="${DIOSH[Fl.sh]}whiteSpace=wrap;html=1;fillColor=${Fl.f};strokeColor=${Fl.c};strokeWidth=2;fontStyle=1;${out?'labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;':''}" vertex="1" parent="1"><mxGeometry x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" as="geometry"/></mxCell>`);return}
    const c=n.l==='note'?'#f2b705':n.l==='rc'?(LANEC[n.lane]||LCOL.x):LCOL[n.l]||LCOL.x,gen=n.cid==='sys'||n.cid==='chan'||n.cid==='box';
    const st=n.l==='note'?'shape=note;whiteSpace=wrap;html=1;fillColor=#fddc69;strokeColor=none;align=left;spacingLeft=8;':`rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=${c};strokeWidth=2;align=left;spacingLeft=10;${gen||n.later?'dashed=1;':''}`;
    cells.push(`<mxCell id="${map[n.id]}" value="${X('<b>'+esc(n.t)+'</b>'+(n.s?'<br><font color="#4a5a6c" style="font-size:10px">'+esc(n.s)+'</font>':''))}" style="${st}" vertex="1" parent="1"><mxGeometry x="${n.x}" y="${n.y}" width="${n.w}" height="${n.h}" as="geometry"/></mxCell>`)});
  doc.edges.forEach(e=>{const k=edgeKind(e),c=KCOL[k]||ROUTE;cells.push(`<mxCell id="v${id++}" value="${X(elabel(e))}" style="endArrow=block;html=1;strokeColor=${c};strokeWidth=2;${KDASH[k]?'dashed=1;':''}${e.cv||k==='loop'?'curved=1;':''}fontSize=10;labelBackgroundColor=#ffffff;" edge="1" parent="1" source="${map[e.a]}" target="${map[e.b]}"><mxGeometry relative="1" as="geometry"/></mxCell>`)});
  return `<mxfile host="Design your own"><diagram name="${X(doc.title||'Design')}"><mxGraphModel grid="1" gridSize="10"><root><mxCell id="0"/><mxCell id="1" parent="0"/>${cells.join('')}</root></mxGraphModel></diagram></mxfile>`}
function record(){const L=[],F=review(),T=n=>n.t+(n.later?' (later)':'');
  L.push('# '+(doc.title||'Untitled design'),'',`Decision record from Design your own, ${new Date().toISOString().slice(0,10)}. Runs: ${RUNTXT[doc.run]}.`,'');
  if(doc.note)L.push('## Notes','',doc.note,'');
  L.push('## Building blocks','');
  [...LORDER,'x','flow','note'].forEach(l=>{const ns=doc.nodes.filter(n=>(n.l===l)||(l==='flow'&&n.l==='frame'&&!n.prod)||(l==='x'&&!LORDER.includes(n.l)&&!['note','flow','rc','frame'].includes(n.l)));if(!ns.length)return;
    L.push('### '+(l==='x'?'Other parts':l==='flow'?'Flow':l==='note'?'Notes on the board':(LNAME[l]||l)),'');
    ns.forEach(n=>{const c=CAT[n.cid],R=c&&c.run&&c.run.runs!=='any'?c.run:null;L.push(`- **${T(n)}**${n.s?': '+n.s:''}${R?` (runs: ${R.runs==='both'?'managed cloud or self-managed':R.runs==='cloud'?'managed cloud only':'self-managed'})`:''}${n.note?'. '+n.note:''}`)});L.push('')});
  const PF=doc.nodes.filter(n=>n.l==='frame'&&n.prod&&!n.part);if(PF.length){L.push('## Detailed product architectures','');
    PF.forEach(F=>{const P=PROD[F.prod],M=owned(F).filter(n=>n.l==='rc'),ids=new Set(M.map(n=>n.id));L.push(`### ${P.n}${P.v?' ('+P.v+')':''}`,'',P.sum,'');
      (F.lanes||[]).forEach(([l])=>{const ns=M.filter(n=>n.lane===l&&n.grp===F.id);if(ns.length)L.push(`- ${LANEN[l]}: ${ns.map(n=>n.t).join(', ')}`)});
      M.filter(n=>n.grp!==F.id).length&&L.push(`- Broken down further: ${M.filter(n=>n.grp!==F.id).map(n=>n.t).join(', ')}`);
      L.push('','Connections:','');doc.edges.filter(e=>e.cv&&ids.has(e.a)).forEach(e=>L.push(`${e.num||'-'}. ${byId(e.a).t} → ${byId(e.b).t}: ${e.l} (${(KNAME[e.k]||e.k).toLowerCase()})`));
      L.push('',`Source: Product Architectures, ${P.n}.`,'')})}
  L.push('## Connections','');
  doc.edges.filter(e=>!e.cv).forEach(e=>{const A=byId(e.a),B=byId(e.b),v=verdict(e.a,e.b);const why=v.k==='ok'||v.k==='ctl'?`used in ${v.e.uses.length} use case${v.e.uses.length>1?'s':''}`:v.k==='bad'?'to avoid':v.k==='caution'?'to check':v.k==='rev'?'reversed from the use cases':v.k==='free'?'your own':'not in a use case';
    L.push(`- ${A.t} → ${B.t}${e.l?': '+e.l:''} (${(KNAME[e.k]||e.k).toLowerCase()}, ${why}${e.later?', later':''})`)});
  L.push('','## Review','');if(!F.length)L.push('Nothing to fix.');F.forEach(f=>L.push(`- ${f.l==='warn'?'Warning':'Suggestion'}: **${f.t}**. ${f.d}`));
  const src=[];doc.nodes.forEach(n=>{const c=CAT[n.cid];if(c&&c.src.length&&!src.some(s=>s[1]===c.src[1]))src.push(c.src)});
  if(src.length){L.push('','## Sources','');src.forEach(s=>L.push(`- [${s[0]}](${s[1]})`))}
  L.push('','Not an official IBM publication. Architecture judgement for discussion; confirm product capabilities on IBM documentation.');return L.join('\n')}
function exportAs(k){if(!doc.nodes.length){msg('Add something to the design first.');return}
  if(k==='json')download(fname('json'),JSON.stringify(doc,null,1),'application/json');
  else if(k==='md')download(fname('md'),record(),'text/markdown');
  else if(k==='drawio')download(fname('drawio'),drawio(),'application/xml');
  else if(k==='svg')download(fname('svg'),pictureSVG(),'image/svg+xml');
  else if(k==='png'){const s=pictureSVG(),img=new Image(),m=s.match(/width="(\d+)" height="(\d+)"/);img.onload=()=>{const c=document.createElement('canvas');c.width=+m[1]*2;c.height=+m[2]*2;const x=c.getContext('2d');x.scale(2,2);x.drawImage(img,0,0);c.toBlob(b=>download(fname('png'),b))};
    img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s)}
  msg('Exported.')}

/* ---------------------------------------------------------------- start */
function fromHash(){const h=location.hash.slice(1);
  if(h.startsWith('d=')){try{const d=JSON.parse(unb64(h.slice(2)));if(Array.isArray(d.nodes)){replaceDoc(d,'Opened the design from the link.');history.replaceState(null,'',location.pathname);return true}}catch(e){msg('That link does not hold a design.')}}
  if(h.startsWith('uc=')){loadUc(decodeURIComponent(h.slice(3)));history.replaceState(null,'',location.pathname);return true}
  if(h==='blank'||h==='new'){startBlank();history.replaceState(null,'',location.pathname);return true}
  if(h.startsWith('c=')){loadFull(decodeURIComponent(h.slice(2)));history.replaceState(null,'',location.pathname);return true}
  return false}
palette();
if(!fromHash()){try{const s=localStorage.getItem(KEY);if(s){const d=JSON.parse(s);if(Array.isArray(d.nodes)){doc=Object.assign(blank(),d);last=JSON.stringify(doc);syncBar();if(doc.nodes.length)msg('Your last design, kept in this browser.')}}}catch(e){}
  render();panel();palette();requestAnimationFrame(fit)}
window.addEventListener('hashchange',fromHash);
window.addEventListener('resize',()=>{if(!doc.nodes.length)return});
})();
