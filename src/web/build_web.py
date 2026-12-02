"""The arguing web: every philosophy as a node, linked by who fights whom (red) and who builds on whom (grey).
Click a node for its claims; click a claim to watch the argument play out as a thread:
claim → serious objection → answer → bait → answer → rage bait → answer.
Writes ../../web.html (or $OUTFILE). Links are hand-authored in links.txt.
"""
import json, os, re, sys, html
here = os.path.dirname(os.path.abspath(__file__))
v5 = os.path.join(here, '..', 'v5'); sys.path.insert(0, v5)
from shell5 import FAMILY

P = json.load(open(os.path.join(v5, 'philosophyarguing.json')))
nodes, idx = [], {}
for fi, f in enumerate(P):
    for ui, u in enumerate(f['u']):
        claims = []
        for ti in u['t']:
            t = f['t'][ti]
            claims.append([t['t'], [[k.get('f', ''), k.get('m', '')] for k in t['k']]])
        idx[u['n']] = len(nodes)
        nodes.append({'n': u['n'], 'i': u.get('i', ''), 'f': fi, 'id': f'{fi}.{ui}', 'c': claims})
fields = [[f['n'], f.get('i', '')] for f in P]
links = []
for l in open(os.path.join(here, 'links.txt'), encoding='utf-8'):
    l = l.strip()
    if not l or l.startswith('#'): continue
    m = re.match(r'(.+?) (x|>) (.+)$', l)
    links.append([idx[m.group(1)], idx[m.group(3)], 1 if m.group(2) == 'x' else 0])
DATA = json.dumps({'N': nodes, 'F': fields, 'L': links}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
JERE = open(os.path.join(v5, 'jere.txt')).read().strip()
base = os.environ.get('FAMBASE'); q = os.environ.get('FAMQ', '')
FAM = ''.join(f'<a href="{(base + fid + "/" + q) if base else fid + ".html"}"><b>{html.escape(fn)}</b><span>{html.escape(fnote)}</span></a>' for fid, fn, fnote in FAMILY)
LIST = (base + 'philosophyarguing/' + q) if base else 'index.html'

PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>So you’re arguing about…</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Oswald:wght@400;500&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap">
<style>
:root{--bg:#efe3c6;--ink:#1e1611;--soft:#4a3b2e;--dim:#857158;--line:#d6c6a3;--panel:#f7efdc;--top:#1f1611;--red:#b3261e;--L0:#5a4a3a;--L1:#b0700c;--L2:#b3261e;--disp:Anton,Impact,"Arial Narrow",sans-serif;--lab:Oswald,"Arial Narrow",sans-serif;--txt:"Libre Caslon Text",Georgia,serif;color-scheme:light}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;height:100%}
body{background:var(--bg);color:var(--ink);font:15.5px/1.5 var(--txt);display:grid;grid-template-rows:auto minmax(0,1fr);overflow:hidden}
button,input{font:inherit;color:inherit;background:none;border:0;padding:0}
button{cursor:pointer}
a{color:inherit}
header{display:flex;align-items:center;gap:14px;height:58px;padding:0 16px;background:var(--top);color:#f3e7cc;padding-top:env(safe-area-inset-top,0px);position:relative;z-index:30}
header h1{margin:0;flex:1;font:400 23px/1 var(--disp);letter-spacing:.01em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
header h1 em{font-style:normal;color:#f2c25b}
.find{position:relative;width:min(300px,34vw)}
.find input{width:100%;background:#2d2119;border:1px solid #4a3a2c;border-radius:999px;padding:7px 14px 7px 32px;color:#f3e7cc;font:14px var(--txt);outline:none}
.find input:focus{border-color:#f2c25b}
.find svg{position:absolute;left:11px;top:9px;width:14px;height:14px;stroke:#b9a582}
.sug{position:absolute;top:40px;left:0;right:0;background:#fff;color:var(--ink);border-radius:10px;box-shadow:0 14px 40px rgba(0,0,0,.3);padding:6px;display:none;max-height:340px;overflow:auto}
.sug.on{display:block}.sug button{display:flex;justify-content:space-between;gap:10px;width:100%;text-align:left;padding:7px 10px;border-radius:6px;font-size:15px}
.sug button span{font:500 11.5px var(--lab);letter-spacing:.06em;text-transform:uppercase;color:var(--dim)}
.sug button:hover,.sug button.k{background:#f3ecdc}
header .tabs{display:flex;gap:2px;font:500 13px var(--lab);letter-spacing:.06em;text-transform:uppercase;background:#2d2119;border-radius:999px;padding:3px}
header .tabs a{padding:5px 12px;border-radius:999px;text-decoration:none;color:#cbb994}header .tabs a[aria-current]{background:#f3e7cc;color:var(--top)}
.fam{position:relative}.fam>button{width:34px;height:34px;display:grid;place-items:center;border-radius:5px}.fam>button:hover{background:#3a2b20}
.fam .menu{display:none;position:absolute;top:42px;left:0;background:#fff;color:var(--ink);border-radius:8px;box-shadow:0 12px 36px rgba(0,0,0,.3);padding:6px;width:290px;font:14px var(--txt)}
.fam.open .menu{display:block}.fam .menu a{display:block;padding:7px 10px;border-radius:5px;text-decoration:none}.fam .menu a:hover{background:#f3ecdc}.fam .menu b{display:block}.fam .menu span{font-size:12.5px;color:var(--dim)}
#web{position:relative;overflow:hidden;cursor:grab;touch-action:none;background:radial-gradient(ellipse at 50% 45%,#f4ead4 0%,var(--bg) 72%)}
#web.drag{cursor:grabbing}
#web svg{position:absolute;inset:0;width:100%;height:100%;display:block}
#vp{transform-origin:0 0}
.ter{pointer-events:none;opacity:.09;transition:opacity .5s}
.lk{fill:none;stroke-linecap:round;transition:opacity .5s}
.lk.b{stroke:#a08b66;stroke-width:var(--lw1,1);stroke-dasharray:var(--dash,none);display:none}
.lk.x{stroke:var(--red);stroke-width:var(--lw2,1.6);stroke-opacity:.55}
.nd{transition:opacity .5s}
.nd circle{stroke:var(--bg);stroke-width:var(--nsw,2);cursor:pointer;transition:r .3s}
.nd:hover circle{stroke:var(--ink)}
.nd text{display:none;font:500 var(--fs,11px) var(--lab);letter-spacing:.03em;fill:var(--ink);paint-order:stroke;stroke:var(--bg);stroke-width:var(--sw,3.5px);pointer-events:none;text-transform:uppercase}
.nd.big text,svg.zin .nd text{display:block}svg.tiny .nd.big:not(.top) text{display:none}
.fl{font:400 var(--ffs,26px) var(--disp);letter-spacing:.06em;text-transform:uppercase;fill-opacity:.7;pointer-events:none;transition:opacity .5s}
/* bloom state */
svg.bl .ter{opacity:.025}svg.bl .fl{opacity:0}
svg.bl .lk{opacity:.03}svg.bl .lk.rv{opacity:.5}
svg.bl .nd{opacity:.07}svg.bl .nd:not(.rv) text{display:none!important}svg.bl .nd.rv{opacity:.55}svg.bl .nd.rv text{display:block}svg.bl .nd.me{opacity:1}
svg.bl .nd.me text{display:none}
.tdr{fill:none;stroke-linecap:round;stroke-width:var(--tw,2);stroke:var(--c);opacity:.75;stroke-dasharray:1;stroke-dashoffset:1;animation:grow .7s cubic-bezier(.3,.7,.3,1) forwards;animation-delay:var(--d,0ms)}
@keyframes grow{to{stroke-dashoffset:0}}
.bb{position:relative;display:block;width:100%;text-align:left;border-radius:16px;padding:12px 15px 13px;background:#fffaf0;border:1.5px solid var(--line);box-shadow:0 10px 24px -14px rgba(60,40,10,.45);font:15px/1.42 var(--txt);color:var(--ink);transform-origin:var(--ox,50%) var(--oy,50%);animation:pop .55s cubic-bezier(.2,1.35,.4,1) both;animation-delay:var(--d,0ms);transition:opacity .35s,border-color .2s,transform .2s}
@keyframes pop{0%{transform:scale(.2);opacity:0}100%{transform:none;opacity:1}}
.bb:hover{border-color:var(--ink)}
.bb .k{display:block;font:500 11px var(--lab);letter-spacing:.08em;text-transform:uppercase;color:var(--c,var(--dim));margin-bottom:3px}
.bb.core{background:var(--top);color:#f3e7cc;border-color:var(--top);text-align:center;font:400 30px/1.02 var(--disp);letter-spacing:.01em;text-transform:uppercase;padding:14px 18px}
.bb.core .k{color:#cbb994;font-size:11px}
.bb.cl{font:italic 17px/1.3 var(--txt)}
.bb.cl.on{border-color:var(--ink);background:#fff}
.bb.cl .n{display:block;font:500 10.5px var(--lab);font-style:normal;letter-spacing:.08em;text-transform:uppercase;color:var(--dim);margin-top:6px}
.bb.rp{border-color:color-mix(in srgb,var(--c) 45%,var(--line));box-shadow:inset 3px 0 0 var(--c),0 10px 24px -14px rgba(60,40,10,.45)}
.bb.rp.t2{font-weight:700}
.bb.rp .more{display:block;margin-top:7px;font:500 10.5px var(--lab);letter-spacing:.07em;text-transform:uppercase;color:var(--dim)}
.bb.an{background:var(--top);color:#f3e7cc;border-color:var(--top)}
.bb.an .k{color:#cbb994}
.g.dim .bb{opacity:.38}.g.dim .tdr{opacity:.25}
.crumb{position:absolute;left:16px;top:14px;display:flex;flex-wrap:wrap;align-items:center;gap:6px;max-width:calc(100% - 32px);font:500 12.5px var(--lab);letter-spacing:.06em;text-transform:uppercase;z-index:4}
.crumb button{background:var(--panel);border:1px solid var(--line);border-radius:999px;padding:4px 11px;color:var(--soft);max-width:340px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.crumb button:hover{border-color:var(--ink);color:var(--ink)}
.crumb i{color:var(--dim);font-style:normal}
.hello{position:absolute;left:18px;top:16px;max-width:360px;background:color-mix(in srgb,var(--panel) 94%,transparent);border:1px solid var(--line);border-radius:14px;padding:16px 18px;z-index:4;transition:opacity .3s}
.hello h2{margin:0 0 6px;font:400 26px/1.05 var(--disp);text-transform:uppercase;letter-spacing:.01em}
.hello p{margin:0 0 12px;font-size:14.5px;line-height:1.5;color:var(--soft)}
.hello button{font:500 12.5px var(--lab);letter-spacing:.07em;text-transform:uppercase;padding:8px 14px;border-radius:999px;background:var(--ink);color:var(--bg)}
.hello.off{opacity:0;pointer-events:none}
.zm{position:absolute;right:14px;bottom:14px;display:flex;flex-direction:column;gap:4px;z-index:4}
.zm button{width:36px;height:36px;border-radius:8px;background:var(--panel);border:1px solid var(--line);font:500 18px var(--lab)}.zm button:hover{border-color:var(--ink)}
.tip{position:absolute;pointer-events:none;background:var(--top);color:#f3e7cc;font:13px var(--txt);padding:7px 11px;border-radius:8px;max-width:280px;transform:translate(-50%,calc(-100% - 14px));opacity:0;transition:opacity .12s;z-index:5}
.tip b{font:400 15px var(--disp);letter-spacing:.03em;text-transform:uppercase}
.cred{position:absolute;left:18px;bottom:14px;font-size:12.5px;color:var(--dim);z-index:4}.cred img{width:16px;height:16px;border-radius:50%;vertical-align:-3px;margin-right:6px}
@media (prefers-reduced-motion:reduce){.bb,.tdr{animation-duration:1ms!important}}
@media (max-width:700px){.crumb .fx{display:none}}
@media (max-width:900px){header .tabs{display:none}header h1{font-size:18px}.find{width:42vw}.hello{right:18px;max-width:none}}
</style></head><body>
<header><div class="fam"><button aria-label="More sites"><svg width="18" height="14" viewBox="0 0 18 14" fill="none" stroke="#f3e7cc" stroke-width="1.8"><path d="M1 1h16M1 7h16M1 13h16"/></svg></button><div class="menu">__FAM__</div></div>
<h1 id="say">So you’re arguing about…</h1>
<div class="find"><svg viewBox="0 0 16 16" fill="none" stroke-width="1.8"><circle cx="7" cy="7" r="5"/><path d="m11 11 4 4"/></svg><input id="q" placeholder="Find a philosopher or idea" autocomplete="off" aria-label="Find"><div class="sug" id="sug"></div></div>
<nav class="tabs"><a href="#" aria-current="true">Web</a><a href="__LIST__">List</a></nav></header>
<div id="web"><svg id="svg"><g id="vp"><g id="base"></g><g id="bloom"></g></g></svg><div class="tip" id="tip"></div>
<div class="hello" id="hello"><h2>Every fight in philosophy</h2><p>${N} philosophies, grouped by field. Red lines are rivalries. Click any dot and it grows: its claims, then the comebacks, then its answers.</p><button data-rand>Throw me into one</button></div>
<div class="crumb" id="crumb" hidden></div>
<div class="zm"><button data-z="1.3" aria-label="Zoom in">+</button><button data-z="0.77" aria-label="Zoom out">−</button><button data-z="0" aria-label="Fit">⤢</button></div>
<p class="cred"><img src="__JERE__" alt="">made by Jere</p></div>
<script>
{
const D=__DATA__;const N=D.N,L=D.L,F=D.F;
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fold=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const HUE=['#8a5a2b','#5b4b8a','#2f6f6a','#3f5f8f','#2f7a4a','#5b6470','#a8322a','#b37210','#8a3a6a','#4d7d2a','#2a221c','#7a3e2a','#9a6b12','#c0392b'];
const col=f=>HUE[f%HUE.length];
const nb=N.map(()=>({x:[],b:[],by:[]}));L.forEach(([a,b,t])=>{if(t){nb[a].x.push(b);nb[b].x.push(a)}else{nb[a].b.push(b);nb[b].by.push(a)}});
const deg=N.map((n,i)=>nb[i].x.length*2+nb[i].b.length+nb[i].by.length);
const R=i=>6+Math.sqrt(N[i].c.length)*2.6;
$('#hello p').textContent=$('#hello p').textContent.replace('${N}',N.length);
// ---- layout (seeded, same every visit)
let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
const W=2400,H=1600,cx=W/2,cy=H/2;
const anc=F.map((f,i)=>{const a=i/F.length*Math.PI*2-Math.PI/2;return [cx+Math.cos(a)*720,cy+Math.sin(a)*500]});
const P=N.map(n=>({x:anc[n.f][0]+(rnd()-.5)*120,y:anc[n.f][1]+(rnd()-.5)*120,vx:0,vy:0}));
for(let it=0;it<420;it++){const k=1-it/420;
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){let dx=P[j].x-P[i].x,dy=P[j].y-P[i].y,d2=dx*dx+dy*dy+.01;if(d2>90000)continue;const d=Math.sqrt(d2),m=R(i)+R(j)+40;const f=(d<m?(m-d)*.5:0)+1400/d2;dx/=d;dy/=d;P[i].vx-=dx*f;P[i].vy-=dy*f;P[j].vx+=dx*f;P[j].vy+=dy*f}
 L.forEach(([a,b,t])=>{const dx=P[b].x-P[a].x,dy=P[b].y-P[a].y,d=Math.hypot(dx,dy)||1,len=t?260:80,f=(d-len)*(t?.004:.012);P[a].vx+=dx/d*f;P[a].vy+=dy/d*f;P[b].vx-=dx/d*f;P[b].vy-=dy/d*f});
 N.forEach((n,i)=>{P[i].vx+=(anc[n.f][0]-P[i].x)*.04;P[i].vy+=(anc[n.f][1]-P[i].y)*.04;P[i].x+=P[i].vx*.5*k+P[i].vx*.1;P[i].y+=P[i].vy*.5*k+P[i].vy*.1;P[i].vx*=.55;P[i].vy*=.55})}
const FM=F.map((f,fi)=>N.map((n,i)=>i).filter(i=>N[i].f===fi));
const FC=FM.map(m=>{const x=m.reduce((a,i)=>a+P[i].x,0)/m.length,y=m.reduce((a,i)=>a+P[i].y,0)/m.length;const ds=m.map(i=>Math.hypot(P[i].x-x,P[i].y-y)).sort((a,b)=>a-b);return {x,y,r:ds[Math.floor(ds.length*.7)]+44,top:Math.min(...m.map(i=>P[i].y))-34}});
const vp=$('#vp'),base=$('#base'),bloom=$('#bloom');
const curve=(A,B,s)=>{const mx=(A.x+B.x)/2+(B.y-A.y)*s,my=(A.y+B.y)/2-(B.x-A.x)*s;return `M${A.x.toFixed(1)},${A.y.toFixed(1)} Q${mx.toFixed(1)},${my.toFixed(1)} ${B.x.toFixed(1)},${B.y.toFixed(1)}`};
base.innerHTML=FC.map((c,i)=>`<circle class="ter" cx="${c.x}" cy="${c.y}" r="${c.r}" fill="${col(i)}"/>`).join('')+
 F.map((f,i)=>`<text class="fl" x="${FC[i].x}" y="${FC[i].top}" text-anchor="middle" fill="${col(i)}">${esc(f[0])}</text>`).join('')+
 L.map(([a,b,t],k)=>`<path class="lk ${t?'x':'b'}" data-k="${k}" d="${curve(P[a],P[b],.12)}"/>`).join('')+
 N.map((n,i)=>`<g class="nd${deg[i]>=6?' big':''}${deg[i]>=10?' top':''}" data-n="${i}"><circle cx="${P[i].x.toFixed(1)}" cy="${P[i].y.toFixed(1)}" r="${R(i).toFixed(1)}" fill="${col(n.f)}"/><text x="${P[i].x.toFixed(1)}" y="${(P[i].y+R(i)).toFixed(1)}" dy="1.15em" text-anchor="middle">${esc(n.n)}</text></g>`).join('');
// ---- camera
const svg=$('#svg');let T={k:1,x:0,y:0};
const bb={x0:Math.min(...FC.map(c=>c.x-c.r)),x1:Math.max(...FC.map(c=>c.x+c.r)),y0:Math.min(...FC.map(c=>c.top-30)),y1:Math.max(...FC.map(c=>c.y+c.r))+40};
function apply(anim){if(anim){vp.style.transition='transform .7s cubic-bezier(.2,.8,.2,1)';clearTimeout(apply.t);apply.t=setTimeout(()=>vp.style.transition='',720)}vp.style.transform=`translate(${T.x}px,${T.y}px) scale(${T.k})`;
 svg.classList.toggle('zin',T.k>.8);svg.classList.toggle('tiny',T.k<.42);const s=vp.style;s.setProperty('--fs',(11.5/T.k).toFixed(2)+'px');s.setProperty('--ffs',(17/Math.sqrt(T.k)).toFixed(2)+'px');s.setProperty('--sw',(3.5/T.k).toFixed(2)+'px');
 s.setProperty('--lw1',(1/T.k).toFixed(2));s.setProperty('--lw2',(1.6/Math.sqrt(T.k)).toFixed(2));s.setProperty('--nsw',(2/T.k).toFixed(2));s.setProperty('--tw',(2/Math.sqrt(T.k)).toFixed(2))}
function fitBox(x0,y0,x1,y1,anim,max){const w=svg.clientWidth,h=svg.clientHeight;let k=Math.min(w/(x1-x0),h/(y1-y0))*.92;if(max)k=Math.min(k,max);T={k,x:w/2-(x0+x1)/2*k,y:h/2-(y0+y1)/2*k};apply(anim)}
const fit=a=>fitBox(bb.x0,bb.y0,bb.x1,bb.y1,a);
function zoomAt(f,px,py,anim){const k=Math.max(.25,Math.min(5,T.k*f));T.x=px-(px-T.x)*k/T.k;T.y=py-(py-T.y)*k/T.k;T.k=k;apply(anim)}
let fitted=0;new ResizeObserver(()=>{if(!fitted&&svg.clientWidth){fitted=1;if(S.i<0)fit();else frame()}}).observe(svg);
svg.addEventListener('wheel',e=>{e.preventDefault();const r=svg.getBoundingClientRect();zoomAt(Math.exp(-e.deltaY*.0015),e.clientX-r.left,e.clientY-r.top)},{passive:false});
let drag=null,moved=0;const ptrs=new Map();
svg.addEventListener('pointerdown',e=>{ptrs.set(e.pointerId,[e.clientX,e.clientY]);drag={x:e.clientX,y:e.clientY,tx:T.x,ty:T.y};moved=0;$('#web').classList.add('drag');svg.setPointerCapture(e.pointerId)});
svg.addEventListener('pointermove',e=>{if(ptrs.size===2&&ptrs.has(e.pointerId)){const o=[...ptrs.entries()].find(([k])=>k!==e.pointerId)[1],p=ptrs.get(e.pointerId);const d0=Math.hypot(p[0]-o[0],p[1]-o[1]),d1=Math.hypot(e.clientX-o[0],e.clientY-o[1]);const r=svg.getBoundingClientRect();if(d0>0)zoomAt(d1/d0,(o[0]+e.clientX)/2-r.left,(o[1]+e.clientY)/2-r.top);ptrs.set(e.pointerId,[e.clientX,e.clientY]);moved=9;return}
 if(drag&&ptrs.size===1){const dx=e.clientX-drag.x,dy=e.clientY-drag.y;moved=Math.max(moved,Math.abs(dx)+Math.abs(dy));if(moved>4){T.x=drag.tx+dx;T.y=drag.ty+dy;apply()}}else hover(e)});
const end=e=>{ptrs.delete(e.pointerId);if(drag&&moved<5)tap(document.elementFromPoint(e.clientX,e.clientY));drag=null;$('#web').classList.remove('drag')};
svg.addEventListener('pointerup',end);svg.addEventListener('pointercancel',end);svg.addEventListener('pointerleave',()=>tip.style.opacity=0);
document.querySelectorAll('[data-z]').forEach(b=>b.onclick=()=>{const z=+b.dataset.z;if(!z)return S.i>=0?frame():fit(true);zoomAt(z,svg.clientWidth/2,svg.clientHeight/2,true)});
const tip=$('#tip');
function hover(e){const el=document.elementFromPoint(e.clientX,e.clientY);const g=el&&el.closest&&el.closest('.nd');if(!g||(S.i>=0&&+g.dataset.n===S.i)){tip.style.opacity=0;return}const i=+g.dataset.n,r=$('#web').getBoundingClientRect();
 tip.innerHTML=`<b>${esc(N[i].n)}</b><br>${N[i].c.length} claims · ${nb[i].x.length} rival${nb[i].x.length===1?'':'s'}`;tip.style.left=(e.clientX-r.left)+'px';tip.style.top=(e.clientY-r.top)+'px';tip.style.opacity=1}
// ---- the organism
// state: i = bloomed philosophy, c = open claim, a = set of open replies
const S={i:-1,c:-1,a:new Set()};
const LV=['Serious','Bait','Rage bait'],LC=['var(--L0)','var(--L1)','var(--L2)'];
const pol=(i,r,a)=>({x:P[i].x+Math.cos(a)*r,y:P[i].y+Math.sin(a)*r});
function bubble(x,y,w,cls,html,data,d,from,c){const ox=from?((from.x-(x-w/2))/w*100).toFixed(0)+'%':'50%',oy=from?((from.y-y)>0?'100%':'0%'):'50%';
 return `<foreignObject class="fo" x="${(x-w/2).toFixed(1)}" y="${y.toFixed(1)}" width="${w}" height="10" data-cy="${y.toFixed(1)}"><div xmlns="http://www.w3.org/1999/xhtml"><button class="bb ${cls}" ${data} style="--d:${d}ms;--ox:${ox};--oy:${oy};${c?'--c:'+c:''}">${html}</button></div></foreignObject>`}
const tendril=(A,B,c,d,bend)=>`<path class="tdr" pathLength="1" style="--c:${c};--d:${d}ms" d="${curve(A,B,bend)}"/>`;
function claimAngles(n){return [...Array(n)].map((_,k)=>-Math.PI/2+k*2*Math.PI/n)}
const R1=n=>Math.max(270,n*54),R2=n=>R1(n)+310,R3=n=>R1(n)+610;
const CW=230,RW=250,AW=270;
function render(anim){const i=S.i;if(i<0){bloom.innerHTML='';return}const n=N[i],C=n.c,ang=claimAngles(C.length);let h='';
 const core=P[i];let T1='';
 // claims
 C.forEach((c,ci)=>{const a=ang[ci],p=pol(i,R1(C.length),a);const dim=S.c>=0&&S.c!==ci;
  let tl=tendril(core,p,col(n.f),anim?ci*60:0,.18),g=bubble(p.x,p.y,CW,'cl'+(S.c===ci?' on':''),`${esc(c[0])}<span class="n">${c[1].length} comebacks →</span>`,`data-c="${ci}"`,anim?120+ci*60:0,core);
  if(S.c===ci){c[1].forEach((r,ri)=>{const a2=a+(ri-(c[1].length-1)/2)*0.5,q=pol(i,R2(C.length),a2);
    tl+=tendril(p,q,LC[ri],anim==='c'?ri*90:0,.2);g+=bubble(q.x,q.y,RW,'rp t'+ri,`<span class="k">${LV[ri]||'Reply'}</span>${esc(r[0])}${r[1]&&!S.a.has(ri)?`<span class="more">${esc(n.n)} answers →</span>`:''}`,`data-r="${ri}"`,anim==='c'?160+ri*90:0,p,LC[ri]);
    if(S.a.has(ri)&&r[1]){const z=pol(i,R3(C.length),a+(ri-(c[1].length-1)/2)*0.42);tl+=tendril(q,z,'var(--ink)',0,.2);g+=bubble(z.x,z.y,AW,'an',`<span class="k">${esc(n.n)} answers</span>${esc(r[1])}`,`data-r="${ri}"`,anim==='a'&&S.last===ri?150:0,q)}})}
  T1+=`<g class="g${dim?' dim':''}">${tl}</g>`;h+=`<g class="g${dim?' dim':''}">${g}</g>`});
 h+=bubble(core.x,core.y,210,'core',`<span class="k">${esc(F[n.f][0])} · ${C.length} claims</span>${esc(n.n)}`,`data-core`,0);
 bloom.innerHTML=T1+h;
 // size every bubble to its text and centre it on its point
 bloom.querySelectorAll('.fo').forEach(fo=>{const b=fo.firstElementChild;const hh=b.scrollHeight||b.offsetHeight;fo.setAttribute('height',hh+30);fo.setAttribute('y',(+fo.dataset.cy-hh/2).toFixed(1))});
 crumbs()}
function frame(){const i=S.i;if(i<0)return fit(true);const C=N[i].c;let pts;
 if(S.c<0){const r=R1(C.length)+150;pts=[[P[i].x-r,P[i].y-r],[P[i].x+r,P[i].y+r]]}
 else{const a=claimAngles(C.length)[S.c],far=S.a.size?R3(C.length):R2(C.length);const list=[pol(i,R1(C.length),a),pol(i,far,a-.55),pol(i,far,a+.55),pol(i,far,a)];if(!S.a.size)list.push(P[i]);pts=list.map(p=>[p.x,p.y])}
 const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);
 if(svg.clientWidth<700){const f=S.a.size?pol(i,R3(C.length),claimAngles(C.length)[S.c]):S.c>=0?pol(i,(R1(C.length)+R2(C.length))/2,claimAngles(C.length)[S.c]):P[i];const w=svg.clientWidth,h=svg.clientHeight;T.k=.78;T.x=w/2-f.x*T.k;T.y=h/2-f.y*T.k;return apply(true)}
 fitBox(Math.min(...xs)-160,Math.min(...ys)-140,Math.max(...xs)+160,Math.max(...ys)+140,true,1.25)}
function mark(){svg.classList.toggle('bl',S.i>=0);base.querySelectorAll('.rv,.me').forEach(e=>e.classList.remove('rv','me'));if(S.i<0)return;
 const g=base.querySelector(`.nd[data-n="${S.i}"]`);g.classList.add('me');nb[S.i].x.forEach(j=>base.querySelector(`.nd[data-n="${j}"]`).classList.add('rv'));
 base.querySelectorAll('.lk.x').forEach(p=>{const [a,b]=L[+p.dataset.k];if(a===S.i||b===S.i)p.classList.add('rv')})}
function say(){const i=S.i;$('#say').innerHTML=i<0?'So you’re arguing about…':`So you’re arguing about <em>${esc(N[i].n)}</em>?`;document.title=$('#say').textContent;
 try{history.replaceState(null,'',i<0?location.pathname+location.search:'#'+N[i].id+(S.c>=0?'~'+S.c:''))}catch(e){}}
function crumbs(){const c=$('#crumb');$('#hello').classList.toggle('off',S.i>=0);if(S.i<0){c.hidden=true;return}c.hidden=false;const n=N[S.i];
 c.innerHTML=`<button data-home>← All of philosophy</button><i>/</i><button data-up="1">${esc(n.n)}</button>`+(S.c>=0?`<i>/</i><button data-up="2">${esc(n.c[S.c][0])}</button>`:'')+(nb[S.i].x.length&&S.c<0?`<i class="fx" style="margin-left:8px">fights</i>${nb[S.i].x.map(j=>`<button class="fx" data-go="${j}">${esc(N[j].n)}</button>`).join('')}`:'')}
function grow(i){S.i=i;S.c=-1;S.a=new Set();mark();render(true);say();frame();tip.style.opacity=0}
function openClaim(ci){if(S.c===ci){S.c=-1;S.a=new Set();render(false);say();return frame()}S.c=ci;S.a=new Set();render('c');say();frame()}
function openReply(ri){S.a.has(ri)?S.a.delete(ri):S.a.add(ri);S.last=ri;render('a');frame()}
function up(){if(S.a.size){S.a=new Set();render(false);frame()}else if(S.c>=0){S.c=-1;render(false);say();frame()}else{S.i=-1;mark();render();say();crumbs();fit(true)}}
function tap(el){if(!el)return;const b=el.closest&&el.closest('.bb');
 if(b){if(b.dataset.c!=null)return openClaim(+b.dataset.c);if(b.dataset.r!=null)return openReply(+b.dataset.r);if(b.hasAttribute('data-core')){S.c=-1;S.a=new Set();render(false);say();return frame()}}
 const g=el.closest&&el.closest('.nd');if(g){const i=+g.dataset.n;if(i!==S.i)return grow(i)}
 if(!b&&!g&&S.i>=0&&el.closest&&el.closest('svg'))up()}
// ---- find
const q=$('#q'),sug=$('#sug');let sk=0,SL=[];
q.addEventListener('input',()=>{const v=fold(q.value.trim());if(!v){sug.classList.remove('on');return}
 SL=N.map((n,i)=>i).filter(i=>fold(N[i].n).includes(v)||N[i].c.some(c=>fold(c[0]).includes(v))).sort((a,b)=>(fold(N[b].n).startsWith(v))-(fold(N[a].n).startsWith(v))).slice(0,8);sk=0;
 sug.innerHTML=SL.length?SL.map((i,k)=>`<button data-go="${i}" class="${k?'':'k'}">${esc(N[i].n)}<span>${esc(F[N[i].f][0])}</span></button>`).join(''):'<p style="margin:6px 10px;color:var(--dim)">No match</p>';sug.classList.add('on')});
q.addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();sk=(sk+(e.key==='ArrowDown'?1:SL.length-1))%SL.length;sug.querySelectorAll('button').forEach((b,k)=>b.classList.toggle('k',k===sk))}else if(e.key==='Enter'&&SL.length){grow(SL[sk]);q.value='';sug.classList.remove('on');q.blur()}else if(e.key==='Escape'){q.value='';sug.classList.remove('on');q.blur()}});
document.addEventListener('click',e=>{const t=e.target;
 const fam=t.closest('.fam>button');if(fam){fam.parentNode.classList.toggle('open');return}if(!t.closest('.fam'))$('.fam').classList.remove('open');
 if(!t.closest('.find'))sug.classList.remove('on');
 const g=t.closest('[data-go]');if(g){grow(+g.dataset.go);q.value='';sug.classList.remove('on');return}
 if(t.closest('[data-home]')){S.i=-1;S.c=-1;S.a=new Set();mark();render();say();crumbs();fit(true);return}
 const u=t.closest('[data-up]');if(u){if(u.dataset.up==='1'){S.c=-1;S.a=new Set();render(false);say();frame()}else{S.a=new Set();render(false);frame()}return}
 if(t.closest('[data-rand]')){const i=Math.floor(Math.random()*N.length);grow(i);setTimeout(()=>openClaim(Math.floor(Math.random()*N[i].c.length)),650)}});
document.addEventListener('keydown',e=>{if(e.target===q)return;if(e.key==='/'){e.preventDefault();q.focus()}else if(e.key==='Escape'||e.key==='Backspace'){if(S.i>=0){e.preventDefault();up()}}});
const h0=location.hash.slice(1);
requestAnimationFrame(()=>{fit();const m=h0.match(/^(\d+\.\d+)(?:~(\d+))?$/);if(m){const i=N.findIndex(n=>n.id===m[1]);if(i>=0){grow(i);if(m[2]!=null&&N[i].c[+m[2]])setTimeout(()=>openClaim(+m[2]),500)}}else crumbs()});
}
</script></body></html>'''
out = os.environ.get('OUTFILE', os.path.join(here, '..', '..', 'web.html'))
open(out, 'w').write(PAGE.replace('__DATA__', DATA).replace('__FAM__', FAM).replace('__JERE__', JERE).replace('__LIST__', LIST))
print('wrote', out, os.path.getsize(out))
