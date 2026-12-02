import json,sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from shell5 import page4
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'philosophyarguing.json')))
tree=[];units=[]
for fi,f in enumerate(P):
    g={'n':f['n'],'i':f.get('i',''),'items':[]}
    for ui,u in enumerate(f['u']):
        iid=f'{fi}.{ui}'; g['items'].append({'id':iid,'n':u['n'],'i':u.get('i','')})
        for ci in u['t']:
            c=f['t'][ci]
            units.append({'it':iid,'t':c['t'],'r':[{'f':k['f'],'m':k.get('m','')} for k in c['k']],'who':u['n']})
    tree.append(g)
site={'tree':tree,'units':units,'noun':['claim','claims'],'LINKS':[['Just the rage bait →','https://jere-mee-as.github.io/philosophyragebait/']],'by':'field',
 'INTRO':'Every famous claim in philosophy and politics, answered three ways: a serious objection, some bait, and rage bait. Pick one and the philosopher answers back.'}
theme=r'''
:root{--bg:#efe3c8;--fg:#1b140e;--fg2:#3a2e22;--dim:#6b5744;--line:#d4c09b;--line2:#e2d3b3;--acc:#c3261b;--hov:#e9dbbb;--sel:#e4d2ac;--hl:#ffd76a;--panel:#f4ead5;
--bar:#1b140e;--barfg:#f0e4c8;--bardim:#b3a284;--barline:#4a3c2e;--field:#2b211a;--sayacc:#ffd76a;
--display:Anton,Impact,sans-serif;--text:"Libre Caslon Text",Georgia,serif;--label:Oswald,"Arial Narrow",sans-serif;--right:380px;--L0:#1b140e;--L1:#9a5200;--L2:#c3261b}
#say{text-transform:uppercase;letter-spacing:.01em;font-size:26px}
.gh,.sub,.crumb .c,.d .lab,.hw h3,.hg .hgr h4{text-transform:uppercase;letter-spacing:.06em;font-weight:500}
.cols .rp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.row .p1{font-style:italic;font-size:17px;margin-bottom:8px}.row[aria-selected=true] .p1{color:var(--acc)}
.row .p1,.row .p2{max-width:none}
.rp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.row .rp>div{font-size:13.5px;line-height:1.45;border-top:2px solid var(--L0);padding-top:6px}
.row .rp>div:nth-child(2){border-color:var(--L1)}.row .rp>div:nth-child(3){border-color:var(--L2);font-weight:700}
.lv{font:500 12px var(--label);letter-spacing:.08em;text-transform:uppercase}
.lv0{color:var(--L0)}.lv1{color:var(--L1)}.lv2{color:var(--L2)}
.d h3{font:italic 400 19px/1.35 var(--text)}
.d .ref{font-size:13px;color:var(--dim);border-left:2px solid var(--line);padding-left:10px;margin:0 0 6px}
.d .ans{font-size:15.5px;line-height:1.5;margin:0}
.ex3{display:block;width:100%;text-align:left;padding:16px 18px 18px;background:var(--panel);border:1px solid var(--line)}.ex3:hover{border-color:var(--acc)}
.ex3 .who{display:block;font:500 12px var(--label);letter-spacing:.08em;text-transform:uppercase;color:var(--acc)}
.ex3 .cl{display:block;font:italic 22px/1.3 var(--text);margin:4px 0 14px}
.ex3 .rp>span{display:block;font-size:15px;line-height:1.45;border-top:2px solid var(--L0);padding-top:8px}.ex3 .rp>span:nth-child(2){border-color:var(--L1)}.ex3 .rp>span:nth-child(3){border-color:var(--L2);font-weight:700}
.ex3 .lv{display:block;margin-bottom:4px;font-weight:500}
.fr .q{font-weight:700}.fr .who{font:500 12px var(--label);letter-spacing:.06em;text-transform:uppercase;color:var(--acc);white-space:nowrap}
.cols .tb{text-align:left;font:inherit;color:inherit;cursor:pointer;padding:0;display:flex;gap:8px;align-items:baseline}
.cols .tb .solo{font:500 11px var(--mono);opacity:0;transition:opacity .15s;color:var(--dim);text-transform:none;letter-spacing:0}
.cols .tb:hover .solo{opacity:1}
body.solo .rp{grid-template-columns:1fr}
body.solo .row .rp>div{font-size:16.5px;line-height:1.5;border-top:0;padding-top:0;max-width:68ch}
body.tone0 .rp>:not(:nth-child(1)),body.tone1 .rp>:not(:nth-child(2)),body.tone2 .rp>:not(:nth-child(3)){display:none}
body.solo .cols .tb{display:none}
body.tone0 .tb[data-tone="0"],body.tone1 .tb[data-tone="1"],body.tone2 .tb[data-tone="2"]{display:flex}
body.solo .cols .tb .solo{opacity:1;color:var(--acc)}body.solo .cols .tb .solo{font-size:0}body.solo .cols .tb .solo::before{content:"✕ show all three";font-size:11.5px}
@media (max-width:860px){.rp{grid-template-columns:1fr;gap:8px}.cols{display:block}.cols .rp{display:flex;gap:18px;grid-template-columns:none}body.solo .cols .rp{display:flex}}
'''
js=r'''
const LV=['○ serious','◐ bait','● rage bait'];
SITE.BLOB=u=>[u.who,u.t,...u.r.map(r=>r.f+' '+r.m)].join(' ');
SITE.SAY=(it,u,q)=>q?`So you’re arguing about “${esc(q)}”…`:!it?'So you’re arguing about…':`So you’re arguing about <b>${esc(it.n)}</b>?`;
SITE.COLS=()=>`<div class="cols"><div class="rp">${LV.map((l,i)=>`<button class="lv lv${i} tb" data-tone="${i}" title="Read only this column (key ${i+1})">${l}<span class="solo">only</span></button>`).join('')}</div></div>`;
let TONE=-1;try{TONE=+(localStorage.getItem('pa-tone')??-1)}catch(e){}
const setTone=t=>{TONE=TONE===t?-1:t;[0,1,2].forEach(i=>document.body.classList.toggle('tone'+i,TONE===i));document.body.classList.toggle('solo',TONE>=0);try{localStorage.setItem('pa-tone',TONE)}catch(e){}};
{const t=TONE;TONE=-1;if(t>=0)setTone(t)}
document.addEventListener('click',e=>{const b=e.target.closest('[data-tone]');if(b){e.stopPropagation();setTone(+b.dataset.tone)}},true);
document.addEventListener('keydown',e=>{if(e.target.closest('input,textarea')||e.metaKey||e.ctrlKey||e.altKey)return;if(/^[123]$/.test(e.key))setTone(+e.key-1);else if(e.key==='0'&&TONE>=0)setTone(TONE)});
SITE.ROW=(u,Q)=>`<span class="p1">${hl(u.t,Q)}</span><div class="rp">${u.r.map(r=>`<div>${hl(r.f,Q)}${cpb(r.f)}</div>`).join('')}</div>`;
SITE.COPY=u=>u.r[2]?u.r[2].f:u.r[0].f;
SITE.DETAIL=(u,Q)=>`<p class="m">${esc(u.who)} answers back</p>`+u.r.map((r,i)=>r.m?lab(`<span class="lv lv${i}">${LV[i]}</span>`)+`<p class="ans" title="${esc(r.f)}">${hl(r.m,Q)}${cpb(r.m)}</p>`:'').join('');
SITE.EMPTY='Pick a claim to see how the philosopher answers back.';
SITE.FEATURE=()=>{const pool=SITE.units.filter(u=>u.r.length===3);const pick=[];for(let i=0;i<7&&pool.length;i++)pick.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0]);const ex=pick.shift();
 return `<h3>One claim, three ways</h3><button class="ex3" data-jump="${ex.ix}"><span class="who">${esc(ex.who)}</span><span class="cl">${esc(ex.t)}</span><span class="rp">${ex.r.map((r,i)=>`<span><span class="lv lv${i}">${LV[i]}</span>${esc(r.f)}</span>`).join('')}</span></button>
 <h3>More rage bait to start with</h3><div class="feat">${pick.map(u=>`<button class="fr" data-jump="${u.ix}"><span class="q">${esc(u.r[2].f)}</span><span class="who">${esc(u.who)}</span></button>`).join('')}</div>`};
'''
page4('philosophyarguing','So you’re arguing about…','family=Anton&family=Oswald:wght@500&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400',theme,site,js)
