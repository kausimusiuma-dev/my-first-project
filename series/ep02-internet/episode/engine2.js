// Episode 2 sets (room, street, world map), extra poses and NPCs. Loaded after the shared ep01 engine.js.
(function(){
const defs=$('sv').querySelector('defs');
defs.insertAdjacentHTML('beforeend',`
 <linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e1bb"/><stop offset="1" stop-color="#e8c38e"/></linearGradient>
 <linearGradient id="cityG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a6f9e"/><stop offset="1" stop-color="#3d4f7a"/></linearGradient>
 <radialGradient id="lampG"><stop offset="0" stop-color="#ffe2a0" stop-opacity=".85"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>
 <radialGradient id="tvGlow"><stop offset="0" stop-color="#8fd3ff" stop-opacity=".5"/><stop offset="1" stop-color="#8fd3ff" stop-opacity="0"/></radialGradient>
 <g id="npc" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <ellipse cx="100" cy="402" rx="62" ry="10" fill="#000" opacity=".22" stroke="none"/>
  <rect x="70" y="296" width="26" height="100" rx="11" fill="#2d2f3a"/><rect x="104" y="296" width="26" height="100" rx="11" fill="#2d2f3a"/>
  <path d="M60 392 h38 v14 h-44 q0-14 6-14z M102 392 h38 q6 0 6 14 h-44z" fill="#3a2a1e"/>
  <path d="M58 204 q42-30 84 0 l8 102 q-50 16-100 0z" style="fill:var(--c)"/>
  <path d="M60 212 q-22 40-14 92" fill="none" stroke-width="24"/><path d="M60 212 q-22 40-14 92" fill="none" stroke-width="12" style="stroke:var(--c)"/>
  <path d="M140 212 q22 40 14 92" fill="none" stroke-width="24"/><path d="M140 212 q22 40 14 92" fill="none" stroke-width="12" style="stroke:var(--c)"/>
  <circle cx="100" cy="128" r="64" style="fill:var(--k)"/>
  <path d="M36 122 q4-74 64-76 q60 2 64 76 q-14-34-64-40 q-50 6-64 40z" style="fill:var(--h)"/>
  <ellipse cx="80" cy="136" rx="7" ry="10" fill="#111" stroke="none"/><ellipse cx="120" cy="136" rx="7" ry="10" fill="#111" stroke="none"/>
  <path d="M86 164 q14 10 28 0" fill="none" stroke-width="5"/>
  <g style="opacity:var(--ph)"><rect x="78" y="214" width="44" height="66" rx="8" fill="#1d1d24"/><rect x="84" y="221" width="32" height="50" rx="3" fill="#7fd0ff" stroke="none"/></g>
 </g>
 <g id="car" stroke="#111" stroke-width="6" stroke-linejoin="round">
  <path d="M0 60 q0-30 30-34 l40-36 q10-10 30-10 h120 q20 0 34 14 l30 32 q46 4 46 34 v30 h-330z" style="fill:var(--c)"/>
  <path d="M80 18 l26-26 h56 v26z M176 18 v-26 h20 q12 0 22 10 l16 16z" fill="#bfe3ff"/>
  <circle cx="70" cy="92" r="26" fill="#222"/><circle cx="250" cy="92" r="26" fill="#222"/><circle cx="70" cy="92" r="9" fill="#aaa"/><circle cx="250" cy="92" r="9" fill="#aaa"/>
 </g>`);

const win=[...Array(60)].map((_,i)=>{const bx=40+(i%12)*160+((i*37)%40),by=250+Math.floor(i/12)*60;return `<rect class="fw" x="${bx}" y="${by}" width="26" height="34" data-p="${(i*0.37)%1}"/>`}).join('');
const html=`
<g id="roomShot" opacity="0"><g id="roomCam">
 <rect x="-700" y="-400" width="3320" height="1300" fill="url(#wallG)"/>
 <g stroke="#d9b07a" stroke-width="6" opacity=".45">${[...Array(28)].map((_,i)=>`<line x1="${-600+i*130}" y1="-400" x2="${-600+i*130}" y2="870"/>`).join('')}</g>
 <rect x="-700" y="860" width="3320" height="600" fill="#b9814f"/>
 <g stroke="#8f5f37" stroke-width="5">${[...Array(16)].map((_,i)=>`<line x1="${-700+i*240}" y1="890" x2="${-760+i*240}" y2="1100"/>`).join('')}<line x1="-700" y1="960" x2="2620" y2="960"/></g>
 <rect x="-700" y="846" width="3320" height="26" fill="#fff6e6" stroke="#111" stroke-width="5"/>
 <g id="roomWin"><svg x="1330" y="170" width="440" height="420" viewBox="0 0 440 420"><rect id="winSky" width="440" height="420" fill="url(#skyDay)"/>
   <g id="winStars" fill="#fff">${[...Array(14)].map((_,i)=>`<circle cx="${(i*67)%430}" cy="${(i*41)%200+10}" r="${2+i%3}"/>`).join('')}</g>
   <path d="M0 420 V300 h50 v-60 h60 v80 h40 v-120 h70 v100 h50 v-50 h60 v90 h40 v-70 h70 V420z" fill="url(#cityG)"/></svg>
  <rect x="1330" y="170" width="440" height="420" fill="none" stroke="#111" stroke-width="12"/><path d="M1550 170 V590 M1330 380 H1770" stroke="#111" stroke-width="10"/>
  <rect x="1300" y="590" width="500" height="26" rx="8" fill="#fff6e6" stroke="#111" stroke-width="6"/></g>
 <g id="tv"><rect x="640" y="180" width="560" height="340" rx="18" fill="#1b1b22" stroke="#111" stroke-width="8"/>
  <svg x="662" y="202" width="516" height="296" viewBox="0 0 516 296"><rect id="tvScr" width="516" height="296" fill="#2a2d38"/><g id="tvC"></g></svg>
  <circle id="tvGl" cx="920" cy="350" r="420" fill="url(#tvGlow)" opacity="0"/></g>
 <rect x="130" y="380" width="420" height="22" rx="6" fill="#8b5a2b" stroke="#111" stroke-width="6"/>
 <g id="router" transform="translate(180 322)" stroke="#111" stroke-width="6"><line x1="20" y1="10" x2="0" y2="-60"/><line x1="120" y1="10" x2="140" y2="-60"/>
  <rect x="0" y="0" width="140" height="58" rx="12" fill="#f2f2f2"/><circle id="ledA" cx="36" cy="30" r="9" fill="#3c3"/><circle id="ledB" cx="70" cy="30" r="9" fill="#3c3"/><circle id="ledC" cx="104" cy="30" r="9" fill="#3c3"/></g>
 <g stroke="#111" stroke-width="5"><rect x="380" y="300" width="30" height="80" fill="#e53935"/><rect x="412" y="312" width="26" height="68" fill="#1e88e5"/><rect x="440" y="296" width="32" height="84" fill="#43a047"/><rect x="474" y="318" width="24" height="62" fill="#fdd835"/></g>
 <g id="sofa" stroke="#111" stroke-width="8"><rect x="560" y="600" width="800" height="200" rx="50" fill="#3f8f7a"/><rect x="590" y="720" width="740" height="120" rx="30" fill="#4aa58c"/>
  <rect x="520" y="660" width="110" height="200" rx="40" fill="#357a68"/><rect x="1290" y="660" width="110" height="200" rx="40" fill="#357a68"/></g>
 <g id="flamp" stroke="#111" stroke-width="7"><circle id="lampGlow" cx="1820" cy="380" r="420" fill="url(#lampG)" stroke="none" opacity="0"/><line x1="1820" y1="400" x2="1820" y2="860"/><path d="M1760 860 h120" stroke-width="12"/><path d="M1760 400 l30-110 h60 l30 110z" fill="#ffcf6b"/></g>
 <g id="ctable" stroke="#111" stroke-width="7"><rect x="160" y="740" width="420" height="30" rx="10" fill="#a0683d"/><line x1="200" y1="770" x2="200" y2="880"/><line x1="540" y1="770" x2="540" y2="880"/></g>
 <g id="pRadio" stroke="#111" stroke-width="6"><line x1="300" y1="640" x2="250" y2="560"/><rect x="200" y="640" width="200" height="100" rx="16" fill="#c0392b"/><circle cx="250" cy="690" r="30" fill="#333"/><rect x="300" y="666" width="80" height="22" rx="5" fill="#ffd23f"/><g id="rWaves" fill="none" stroke="#fff" stroke-width="6"><path d="M420 650 q20 40 0 80"/><path d="M445 635 q32 55 0 110"/></g></g>
 <g id="pBooks" stroke="#111" stroke-width="6"><rect x="430" y="706" width="130" height="34" rx="4" fill="#1e88e5"/><rect x="440" y="676" width="110" height="30" rx="4" fill="#fdd835"/><rect x="424" y="646" width="124" height="30" rx="4" fill="#43a047"/></g>
 <g id="pGame" stroke="#111" stroke-width="6"><path d="M190 736 l60 -40 h240 l60 40z" fill="#fff"/><path d="M250 696 l-20 40 M310 696 l-10 40 M370 696 v40 M430 696 l10 40 M490 696 l20 40 M220 716 h300" stroke-width="3"/><circle cx="300" cy="712" r="11" fill="#e53935"/><circle cx="420" cy="706" r="11" fill="#1e88e5"/><rect x="460" y="712" width="22" height="22" rx="4" fill="#fff"/></g>
 <g id="roomNpcs"></g>
 <g id="roomHero"><use href="#timur"/></g>
</g><rect id="roomDark" width="1920" height="1080" fill="#071030" opacity="0" style="mix-blend-mode:multiply"/></g>

<g id="streetShot" opacity="0"><g id="streetCam">
 <rect id="stSky" x="-900" y="-500" width="3720" height="1500" fill="url(#skyDay)"/>
 <g id="stStars" fill="#fff">${[...Array(30)].map((_,i)=>`<circle cx="${-800+(i*131)%3600}" cy="${-300+(i*53)%420}" r="${2+i%3}"/>`).join('')}</g>
 <circle id="stSun" cx="1650" cy="60" r="70" fill="#ffd23f" stroke="#111" stroke-width="6"/>
 <g fill="url(#cityG)" stroke="#111" stroke-width="5"><path d="M-900 870 V230 h220 v-80 h160 v120 h200 v-160 h180 v200 h240 v-120 h200 v90 h220 v-200 h180 v150 h240 v-60 h200 v130 h260 v-150 h180 v120 h240 V870z"/></g>
 <g id="farWin" fill="#ffe08a">${win}</g>
 <g stroke="#111" stroke-width="8">
  <rect x="120" y="330" width="560" height="540" fill="#e8a35c"/><rect x="170" y="370" width="460" height="96" rx="10" fill="#fff"/>
  <text x="400" y="440" font-family="Rubik Mono One" font-size="56" text-anchor="middle" fill="#c0392b" stroke="none">МАГАЗИН</text>
  <rect x="170" y="510" width="270" height="230" fill="#bfe3ff"/><rect x="480" y="520" width="160" height="350" fill="#7a4a2a"/>
  <rect x="-600" y="380" width="700" height="490" fill="#8fb3d9"/><rect x="-540" y="440" width="580" height="120" fill="#d8ecff"/><rect x="-540" y="620" width="580" height="120" fill="#d8ecff"/>
  <rect x="720" y="260" width="540" height="610" fill="#d5d9e2"/><path d="M700 300 L990 170 L1280 300z" fill="#b8bfcc"/>
  <text x="990" y="270" font-family="Rubik Mono One" font-size="54" text-anchor="middle" fill="#1e3a6e" stroke="none">БАНК</text>
  <rect x="760" y="330" width="40" height="540" fill="#eef0f5"/><rect x="860" y="330" width="40" height="540" fill="#eef0f5"/>
  <rect x="1000" y="560" width="190" height="300" rx="14" fill="#5d6470"/><rect id="atmScr" x="1022" y="586" width="146" height="100" rx="6" fill="#6cf"/>
  <rect x="1040" y="710" width="110" height="16" rx="6" fill="#222"/><rect x="1040" y="750" width="110" height="70" rx="6" fill="#8a919c"/>
  <rect x="1300" y="360" width="540" height="510" fill="#d46a6a"/><rect x="1340" y="400" width="300" height="90" rx="10" fill="#fff"/>
  <text x="1490" y="466" font-family="Rubik Mono One" font-size="56" text-anchor="middle" fill="#2a7a4b" stroke="none">КАФЕ</text>
  <rect x="1340" y="540" width="460" height="210" fill="#ffe7b3"/>
  <rect x="1880" y="300" width="700" height="570" fill="#9bc48f"/><rect x="1940" y="360" width="580" height="140" fill="#e4f5df"/>
 </g>
 <text id="atmTxt" x="1095" y="648" font-family="Nunito" font-weight="900" font-size="22" text-anchor="middle" fill="#0b2a55">ВСТАВЬТЕ КАРТУ</text>
 <g id="shopSign" stroke="#111" stroke-width="5"><rect x="186" y="560" width="238" height="120" rx="10" fill="#ffd23f" transform="rotate(-4 300 620)"/>
  <text x="305" y="612" font-family="Rubik Mono One" font-size="26" text-anchor="middle" fill="#c0392b" stroke="none" transform="rotate(-4 300 620)">ТОЛЬКО</text>
  <text x="305" y="652" font-family="Rubik Mono One" font-size="26" text-anchor="middle" fill="#c0392b" stroke="none" transform="rotate(-4 300 620)">НАЛИЧНЫЕ</text></g>
 <g id="wifiSign" transform="translate(1720 520)"><circle r="56" fill="#fff" stroke="#111" stroke-width="6"/><g fill="none" stroke="#1e88e5" stroke-width="9" stroke-linecap="round"><path d="M-34 -4 q34-30 68 0"/><path d="M-20 12 q20-17 40 0"/></g><circle cy="28" r="7" fill="#1e88e5"/>
  <path id="wifiX" d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="#e53935" stroke-width="14" stroke-linecap="round"/></g>
 <rect x="-900" y="870" width="3720" height="72" fill="#bdbdbd" stroke="#111" stroke-width="6"/>
 <rect x="-900" y="942" width="3720" height="400" fill="#4a4a52"/>
 <g id="dashes" fill="#fff">${[...Array(24)].map((_,i)=>`<rect x="${-900+i*180}" y="1006" width="90" height="12"/>`).join('')}</g>
 <g id="cars"><g id="car1" style="--c:#e53935"><use href="#car"/></g><g id="car2" style="--c:#fdd835"><use href="#car"/></g></g>
 <g id="stNpcs"></g>
 <g id="stHero"><use href="#timur"/></g>
</g><rect id="stDark" width="1920" height="1080" fill="#071030" opacity="0" style="mix-blend-mode:multiply"/></g>

<g id="worldShot" opacity="0"><rect width="1920" height="1080" fill="#061633"/><g id="worldCam">
 <path id="wSphere" fill="#0f3a73" stroke="#111" stroke-width="6"/><path id="wGrat" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2"/>
 <path id="wLand" fill="#3fa36b" stroke="#111" stroke-width="3" stroke-linejoin="round"/>
 <g id="wCables" fill="none" stroke-linecap="round"></g><g id="wPulses" fill="#fff"></g>
 <g id="wPin"><path d="M0 0 q-34-40-34-64 a34 34 0 1 1 68 0 q0 24-34 64z" fill="#ff7a1a" stroke="#111" stroke-width="6"/><circle cy="-64" r="12" fill="#fff" stroke="#111" stroke-width="4"/></g>
</g></g>`;
$('cardShot').insertAdjacentHTML('beforebegin',html);
SETS.push('roomShot','streetShot','worldShot');
const W=window.WORLD;$('wSphere').setAttribute('d',W.sphere);$('wGrat').setAttribute('d',W.grat);$('wLand').setAttribute('d',W.land);
$('wCables').innerHTML=W.cables.map(d=>`<path d="${d}" stroke="#111" stroke-width="11"/><path class="cab" d="${d}" stroke="#ffd23f" stroke-width="5"/>`).join('');
$('wPulses').innerHTML=W.cables.map(()=>`<circle class="pul" r="8"/><circle class="pul" r="8"/>`).join('');
})();
const FW=Q('.fw'),CABS=Q('.cab'),PULS=Q('.pul');

/* ---------- props for Timur's hand ---------- */
const PHONE=(a,scr)=>`<g transform="rotate(${-a} 270 372)"><rect x="244" y="296" width="52" height="90" rx="10" fill="#1d1d24"/><rect x="250" y="304" width="40" height="70" rx="4" fill="${scr||'#7fd0ff'}" stroke="none"/></g>`;
const BOOK=a=>`<g transform="rotate(${-a} 270 372)"><path d="M210 300 l60 14 l60 -14 v80 l-60 14 l-60 -14z" fill="#fff"/><path d="M270 314 v80" /><path d="M210 300 v80 l60 14 l60-14 v-80" fill="none" stroke="#1e88e5" stroke-width="10"/></g>`;
const _pose=pose;
pose=function(name,t,u,e={}){
 if(name==='phone'){const o=_pose('stand',t,u,{lookY:10,look:-8,...e});o.armR=58;o.prop=e.prop??PHONE(58,e.scr);return o}
 if(name==='phoneUp'){const o=_pose('stand',t,u,{lookY:-14,look:8,...e});o.armR=-150+Math.sin(u*5)*14;o.prop=PHONE(-150+Math.sin(u*5)*14,e.scr||'#555');return o}
 if(name==='phoneSit'){const o=_pose('sit',t,u,{lookY:10,look:-8,...e});o.armR=58;o.prop=PHONE(58,e.scr);return o}
 if(name==='read'){const o=_pose('sit',t,u,{lookY:12,look:-6,e:'calm',...e});o.armR=62;o.armL=-20;o.prop=BOOK(62);return o}
 if(name==='walk'){const o=_pose('stand',t,u,e);o.armL=Math.sin(u*8)*28;o.armR=-Math.sin(u*8)*28;o.headY=-Math.abs(Math.sin(u*8))*7;return o}
 if(name==='think'){const o=_pose('stand',t,u,{look:12,lookY:-14,...e});o.armR=95;return o}
 if(name==='sleep'){const o=_pose('sit',t,u,{e:'sleepy',...e});o.closed=1;o.tilt=12;return o}
 return _pose(name,t,u,e);
};

/* ---------- NPCs ---------- */
const NPCC=['#e53935','#8e24aa','#43a047','#fb8c00','#1e88e5','#6d4c41','#00897b','#d81b60'];
function crowd(id,list,t,u){const g=$(id);const key=JSON.stringify(list.map(n=>[n.c,n.h,n.k,n.ph,n.b]));
 if(g.dataset.k!==key){g.dataset.k=key;g.innerHTML=list.map((n,i)=>`<g><g style="--c:${n.c||NPCC[i%8]};--h:${n.h||['#3b2a1a','#111','#c98a3a','#7a3b1a'][i%4]};--k:${n.k||['#f2c29a','#d9a07a','#a86b45','#f5d0b0'][i%4]};--ph:${n.ph?1:0}"><use href="#npc"/></g>
  ${n.b?`<g transform="translate(150 -10)"><path d="M0 0 q0-46 70-46 q70 0 70 46 q0 46-70 46 q-20 0-34-6 l-30 18 l8-28 q-14-12-14-30z" fill="#fff" stroke="#111" stroke-width="6"/><text x="70" y="14" font-family="Rubik Mono One" font-size="34" text-anchor="middle" fill="#111">${n.b}</text></g>`:''}</g>`).join('')}
 [...g.children].forEach((el,i)=>{const n=list[i];const s=n.s||.85,x=n.x+(n.vx||0)*u,walk=n.vx||n.walk;
  const bob=walk?-Math.abs(Math.sin(u*9+i))*9:Math.sin(t*2+i)*2,f=n.flip?-1:1;
  el.setAttribute('transform',`translate(${x-100*s*f} ${(n.y??905)-402*s+bob}) scale(${s*f} ${s})`);
  const bb=el.children[1];if(bb)bb.setAttribute('transform',`translate(${f<0?-140:150} ${-10+Math.sin(t*3+i)*4})`)});
}
function placeHero(id,h,t,u,ground){const s=h.s??.8,hx=(h.x??960)+(h.vx||0)*u,hy=h.y??ground;const ro=pose(h.pose||'stand',t,u,h);
 const jy=ro.jump?-ro.jump*120:0,f=h.flip?-1:1;$(id).setAttribute('opacity',h.hide?0:1);
 $(id).setAttribute('transform',`translate(${hx-180*s*f} ${hy-472*s+jy+(ro.sit?-40*s:0)}) scale(${s*f} ${s})`);rig(ro);}

/* ---------- ROOM ---------- */
let tvKey='';
const TV={off:'',static:'NOISE',
 news:`<rect width="516" height="296" fill="#1565c0"/><circle cx="258" cy="120" r="46" fill="#f2c29a" stroke="#111" stroke-width="5"/><path d="M180 240 q78-80 156 0z" fill="#263238" stroke="#111" stroke-width="5"/><rect y="236" width="516" height="60" fill="#c62828"/><text x="258" y="278" font-family="Rubik Mono One" font-size="26" text-anchor="middle" fill="#fff">СРОЧНО: СЕТИ НЕТ</text><rect x="16" y="16" width="110" height="36" rx="6" fill="#c62828"/><text x="71" y="42" font-family="Rubik Mono One" font-size="20" text-anchor="middle" fill="#fff">LIVE</text>`,
 nosig:`<rect width="516" height="296" fill="#0b1433"/><text x="258" y="166" font-family="Rubik Mono One" font-size="40" text-anchor="middle" fill="#fff">НЕТ СЕТИ</text>`};
function room(t,u,p,o={}){show('roomShot');
 const c=camOf(o.cam||[960,560,1],p),sh=o.shake||0;setCam('roomCam',c[0]+Math.sin(t*70)*sh,c[1]+Math.cos(t*63)*sh,c[2]);
 const n=!!o.night;$('winSky').setAttribute('fill',`url(#${n?'skyNight':'skyDay'})`);$('winStars').setAttribute('opacity',n?1:0);
 $('roomDark').setAttribute('opacity',n?(o.lamp?.42:.62):0);$('lampGlow').setAttribute('opacity',o.lamp?(.8+.12*Math.sin(t*7)):0);
 const r=o.router||'on',bl=k=>Math.sin(t*14+k*2)>0;[['ledA',0],['ledB',1],['ledC',2]].forEach(([id,k])=>$(id).setAttribute('fill',r==='off'?(k===0&&Math.sin(t*4)>0?'#e53935':'#5a1010'):(bl(k)?'#3f3':'#1a6a1a')));
 const tv=o.tv||'off';if(tv!==tvKey){tvKey=tv;$('tvC').innerHTML=tv==='static'?'':TV[tv]}
 if(tv==='static'){let s='';for(let i=0;i<70;i++){const y=Math.floor(Math.random()*296),g=Math.floor(Math.random()*200)+40;s+=`<rect x="0" y="${y}" width="516" height="${2+Math.random()*5}" fill="rgb(${g},${g},${g})"/>`}$('tvC').innerHTML=s}
 $('tvGl').setAttribute('opacity',tv==='off'?0:(.6+.2*Math.sin(t*11)));
 ['pRadio','pBooks','pGame'].forEach((id,i)=>$(id).setAttribute('opacity',(o.props||[]).includes(['radio','books','game'][i])?1:0));
 $('rWaves').setAttribute('opacity',.4+.6*Math.max(0,Math.sin(t*6)));
 crowd('roomNpcs',o.npcs||[],t,u);
 if(o.hero===false)$('roomHero').setAttribute('opacity',0);else placeHero('roomHero',o.hero||{},t,u,900);
}
/* ---------- STREET ---------- */
function street(t,u,p,o={}){show('streetShot');
 const c=camOf(o.cam||[960,560,1],p),sh=o.shake||0;setCam('streetCam',c[0]+Math.sin(t*70)*sh,c[1]+Math.cos(t*63)*sh,c[2]);
 const tm=o.time||'day',sky={day:'skyDay',dusk:'skyDusk',night:'skyNight'}[tm];$('stSky').setAttribute('fill',`url(#${sky})`);
 $('stStars').setAttribute('opacity',tm==='night'?1:0);$('stSun').setAttribute('opacity',tm==='day'?1:0);
 $('stDark').setAttribute('opacity',tm==='night'?.5:tm==='dusk'?.18:0);
 FW.forEach(w=>w.setAttribute('opacity',tm==='day'?0:(+w.dataset.p>(o.lights??.45)?0:1)));
 const atm=o.atm||'ok';$('atmScr').setAttribute('fill',atm==='ok'?'#6cf':(Math.sin(t*8)>0?'#e53935':'#7a1010'));$('atmTxt').textContent=atm==='ok'?'ВСТАВЬТЕ КАРТУ':'НЕ РАБОТАЕТ';$('atmTxt').setAttribute('fill',atm==='ok'?'#0b2a55':'#fff');
 $('shopSign').setAttribute('opacity',o.cash?1:0);$('wifiX').setAttribute('opacity',o.wifiX===0?0:1);
 $('dashes').setAttribute('transform',`translate(${-(t*30)%180} 0)`);
 const cars=o.cars??1;$('cars').setAttribute('opacity',cars?1:0);
 $('car1').setAttribute('transform',`translate(${((t*260)%3600)-1200} 930)`);$('car2').setAttribute('transform',`translate(${2400-((t*200+1500)%3600)} 990) scale(-1 1)`);
 crowd('stNpcs',o.npcs||[],t,u);
 if(o.hero===false)$('stHero').setAttribute('opacity',0);else placeHero('stHero',o.hero||{},t,u,905);
}
/* ---------- WORLD MAP ---------- */
function world(t,u,p,o={}){show('worldShot');
 const c=camOf(o.cam||[960,560,1],p);setCam('worldCam',c[0],c[1],c[2]);
 const k=o.cables??1;CABS.forEach((cb,i)=>{const L=cb.getTotalLength(),kk=lin((k*1.6-i*.06));cb.style.strokeDasharray=`${L*eOut(kk)} ${L}`;cb.previousSibling.style.strokeDasharray=`${L*eOut(kk)} ${L}`});
 PULS.forEach((pu,j)=>{const cb=CABS[j>>1],L=cb.getTotalLength(),ph=((t*.22+(j%2)*.5+(j*.13))%1);const pt=cb.getPointAtLength(L*ph);pu.setAttribute('cx',pt.x);pu.setAttribute('cy',pt.y);pu.setAttribute('opacity',(o.flow||0)*(k>=1?1:0))});
 $('wCables').setAttribute('opacity',o.dead?(.25+.1*Math.sin(t*9)):1);
 const pin=o.pin;$('wPin').setAttribute('opacity',pin?1:0);if(pin){const q=WORLD.pts[pin];$('wPin').setAttribute('transform',`translate(${q[0]} ${q[1]}) scale(${1+.06*Math.sin(t*5)})`)}
 if(o.label)label(o.label,ease((u-(o.labelAt??.5))/.3));
}
/* ---------- face / card wrappers for city episodes ---------- */
function face2(t,u,p,o={}){face(t,u,p,{time:'day',...o});$('faceSky').setAttribute('fill',o.sky||'url(#wallG)');$('snow2').setAttribute('opacity',0)}
function card2(t,u,p,o={}){card(t,u,p,{snow:0,...o})}
