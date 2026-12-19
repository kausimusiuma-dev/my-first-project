// Episode 3 desert set: dunes, sun, heat haze, mirage, oasis, camel, quad, shade, solar still, SOS, helicopter.
// Loaded after the shared ep01 engine.js and ep02 engine2.js.
(function(){
const defs=$('sv').querySelector('defs');
defs.insertAdjacentHTML('beforeend',`
 <linearGradient id="skyHot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb347"/><stop offset=".55" stop-color="#ffd98a"/><stop offset="1" stop-color="#fff3cf"/></linearGradient>
 <linearGradient id="skyDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4d8c"/><stop offset=".55" stop-color="#e98a7a"/><stop offset="1" stop-color="#ffd59a"/></linearGradient>
 <linearGradient id="miraG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd3ff" stop-opacity="0"/><stop offset=".4" stop-color="#7cc6ff" stop-opacity=".9"/><stop offset="1" stop-color="#bfe8ff" stop-opacity="0"/></linearGradient>
 <radialGradient id="sunG"><stop offset="0" stop-color="#fff7c2"/><stop offset=".5" stop-color="#ffe066" stop-opacity=".6"/><stop offset="1" stop-color="#ffb300" stop-opacity="0"/></radialGradient>
 <radialGradient id="beamG"><stop offset="0" stop-color="#fffbe0" stop-opacity=".9"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></radialGradient>
 <g id="palm" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-14 0 q-10-160 30-300 l20 4 q-34 140-20 296z" fill="#8b5a2b"/>
  <path d="M-4 -60 h26 M0 -120 h26 M6 -180 h24 M12 -240 h22" stroke-width="4"/>
  <g fill="#3fa36b"><path d="M26 -300 q-90-40-170 30 q90-10 170-30z"/><path d="M26 -300 q90-50 170 20 q-90-6-170-20z"/>
   <path d="M26 -300 q-40-90-140-90 q70 40 140 90z"/><path d="M26 -300 q50-90 150-70 q-80 20-150 70z"/><path d="M26 -300 q-20 60-110 110 q60-60 110-110z"/><path d="M26 -300 q40 60 120 100 q-60-50-120-100z"/></g>
  <circle cx="18" cy="-292" r="12" fill="#6d3f1d"/><circle cx="36" cy="-288" r="11" fill="#6d3f1d"/>
 </g>
 <g id="camel" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <ellipse cx="0" cy="4" rx="190" ry="14" fill="#000" opacity=".2" stroke="none"/>
  <g class="cl" data-k="0"><rect x="-126" y="-210" width="30" height="212" rx="12" fill="#b98546"/></g>
  <g class="cl" data-k="1"><rect x="88" y="-210" width="30" height="212" rx="12" fill="#b98546"/></g>
  <path d="M120 -250 q40-40 70-120 l46 10 q-24 90-70 150z" fill="#d9a35f"/>
  <ellipse cx="0" cy="-240" rx="170" ry="72" fill="#d9a35f"/>
  <path d="M-90 -290 q60-150 150 -6 z" fill="#d9a35f"/>
  <path d="M-170 -250 q-40 20-30 90" fill="none" stroke-width="8"/>
  <g class="cl" data-k="2"><rect x="-96" y="-210" width="30" height="212" rx="12" fill="#d9a35f"/></g>
  <g class="cl" data-k="3"><rect x="118" y="-210" width="30" height="212" rx="12" fill="#d9a35f"/></g>
  <g class="chd"><path d="M184 -392 q30-24 74-6 q18 14 6 32 q-30 12-80 -4z" fill="#d9a35f"/><circle cx="232" cy="-384" r="6" fill="#111" stroke="none"/><path d="M200 -398 l-6-20 l16 10" fill="#d9a35f"/><path d="M252 -362 q8 4 12 0" fill="none" stroke-width="4"/></g>
  <path d="M-70 -300 q60-20 120 0" fill="none" stroke="#c0392b" stroke-width="14" opacity=".9"/>
 </g>
 <g id="quad" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <ellipse cx="0" cy="2" rx="170" ry="12" fill="#000" opacity=".2" stroke="none"/>
  <path d="M-160 -90 h70 l30-40 h120 l40 40 h60 l10 30 h-340z" fill="#e53935"/>
  <path d="M-60 -130 q20-30 70-30 h30 l10 30z" fill="#222"/>
  <path d="M70 -130 l30-60 M90 -196 h40" fill="none" stroke-width="10"/>
  <rect x="-170" y="-100" width="80" height="16" rx="6" fill="#555"/><rect x="100" y="-100" width="80" height="16" rx="6" fill="#555"/>
  <circle cx="-110" cy="-46" r="46" fill="#333"/><circle cx="-110" cy="-46" r="18" fill="#999"/>
  <circle cx="120" cy="-46" r="46" fill="#333"/><circle cx="120" cy="-46" r="18" fill="#999"/>
 </g>
 <g id="heli" stroke="#111" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-40 -30 q0-70 110-70 q110 0 120 70 q0 50-110 50 h-80 q-40 0-40-50z" fill="#ff7a1a"/>
  <path d="M110 -78 q60 4 74 46 h-80z" fill="#bfe3ff"/>
  <path d="M-36 -40 h-200 l-20 -40 h20 l30 22 h170z" fill="#fff"/>
  <path d="M-30 -52 h70 M-10 -10 h60" stroke="#fff" stroke-width="10"/>
  <circle cx="-246" cy="-66" r="22" fill="none" stroke-width="6"/>
  <path d="M40 -100 v-24" fill="none"/><g class="rot"><path d="M-160 -126 h400" stroke-width="12"/></g>
  <path d="M10 20 v24 M140 20 v24 M-20 44 h200" fill="none" stroke-width="8"/>
 </g>
 <g id="scorp" stroke="#111" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="#3b2a1a">
  <ellipse cx="0" cy="-14" rx="34" ry="16"/><path d="M30 -16 q40-6 50-40 q4-24-14-30 q-12 4-6 16 q10 10 0 22" fill="none" stroke-width="10"/>
  <path d="M-30 -20 q-30-20-44-6 q10 6 0 14 M-30 -8 q-30 10-44 0" fill="none" stroke-width="7"/>
  <path d="M-16 -2 l-10 16 M0 0 v16 M16 -2 l10 16" fill="none"/>
 </g>`);
const rnd2=(()=>{let s=33;return()=>(s=(s*9301+49297)%233280)/233280})();
const sandDots=[...Array(90)].map(()=>`<circle class="sd" r="${2+rnd2()*4}" data-x="${rnd2()*2400}" data-y="${rnd2()*1080}" data-s="${.5+rnd2()}"/>`).join('');
const stars=[...Array(60)].map((_,i)=>`<circle cx="${-600+(i*173)%3200}" cy="${-300+(i*71)%640}" r="${1.5+(i%3)}" data-p="${(i*.7)%6.28}"/>`).join('');
const ripples=[...Array(26)].map((_,i)=>`<path d="M${-700+(i%9)*420+(i*37)%90} ${900+Math.floor(i/9)*70} q60 -14 120 0" fill="none" stroke="#c98d42" stroke-width="5" opacity=".6"/>`).join('');
const haze=[...Array(9)].map((_,i)=>`<path class="hz" data-y="${640+i*36}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`).join('');
const stones=(txt)=>`<text x="0" y="0" font-family="Rubik Mono One" font-size="260" text-anchor="middle" fill="none" stroke="#4a2c12" stroke-width="30" stroke-dasharray="1 40" stroke-linecap="round">${txt}</text>`;
const steps=[...Array(14)].map((_,i)=>`<ellipse class="fp" cx="${i*110}" cy="${(i%2)*22}" rx="20" ry="8" fill="#c98d42"/>`).join('');
const html=`
<g id="desertShot" opacity="0"><g id="dsCam">
 <rect id="dsSky" x="-1400" y="-900" width="4720" height="2000" fill="url(#skyHot)"/>
 <g id="dsStars" fill="#fff">${stars}</g>
 <g id="dsSun"><circle r="330" fill="url(#sunG)"/><g id="dsRays">${[...Array(14)].map((_,i)=>`<path d="M0 -210 L22 -160 L-22 -160z" transform="rotate(${i*360/14})" fill="#ffcf33" stroke="#111" stroke-width="5"/>`).join('')}</g><circle r="130" fill="#ffd23f" stroke="#111" stroke-width="7"/><circle cx="-40" cy="-36" r="28" fill="#fff3a6"/></g>
 <g id="dsMoon"><circle r="70" fill="#fff6d6" stroke="#111" stroke-width="6"/><circle cx="26" cy="-12" r="14" fill="#e8dcb4"/><circle cx="-20" cy="22" r="10" fill="#e8dcb4"/></g>
 <path d="M-1400 700 q300-170 640-60 q340 110 620-60 q300-160 700 10 q330 140 700-40 q300-140 700 40 q240 80 500 0 V1400 H-1400z" fill="#f0c98a" stroke="#111" stroke-width="5" opacity=".95"/>
 <g id="dsCaravan" opacity="0">${[0,1,2,3].map(i=>`<g transform="translate(${i*90} ${(i%2)*4}) scale(.16)"><use href="#camel"/></g>`).join('')}</g>
 <g id="dsMirage" opacity="0"><rect x="-1400" y="676" width="4720" height="70" fill="url(#miraG)"/>
  <g transform="translate(1500 712) scale(.35 -.22)" opacity=".55"><use href="#palm"/></g><g transform="translate(1600 712) scale(.28 -.18)" opacity=".5"><use href="#palm"/></g>
  <g id="dsMirWav" fill="none" stroke="#fff" stroke-width="4" opacity=".8">${[0,1,2,3].map(i=>`<path class="mw" data-i="${i}"/>`).join('')}</g></g>
 <path d="M-1400 820 q500-120 1000-30 q500 90 900-50 q400-120 1000 20 q400 90 900-20 V1400 H-1400z" fill="#e8b061" stroke="#111" stroke-width="6"/>
 <g id="dsOasis" opacity="0">
  <ellipse cx="0" cy="0" rx="330" ry="56" fill="#3aa0e0" stroke="#111" stroke-width="7"/><ellipse cx="-60" cy="-10" rx="120" ry="14" fill="#9fdcff"/>
  <path d="M-360 6 q40-40 90-20 M300 -4 q40-30 80 0" fill="none" stroke="#2e7d4f" stroke-width="16"/>
  <g transform="translate(-280 -10) scale(.9)"><use href="#palm"/></g><g transform="translate(250 -16) scale(1.05) scale(-1 1)"><use href="#palm"/></g><g transform="translate(-120 -40) scale(.7)"><use href="#palm"/></g></g>
 <rect x="-1400" y="880" width="4720" height="600" fill="#f2c26b"/>
 <path d="M-1400 880 q600-40 1200 0 t1200 0 t1200 0 t1200 0" fill="none" stroke="#111" stroke-width="6"/>
 ${ripples}
 <g id="dsSteps" opacity="0" transform="translate(-200 960)">${steps}</g>
 <g id="dsRock" opacity="0"><ellipse id="dsRockSh" cx="60" cy="0" rx="300" ry="34" fill="#9b6a32" opacity=".6"/>
  <path d="M-220 0 q-10-160 90-220 q120-60 200 10 q90 70 60 210z" fill="#b07a45" stroke="#111" stroke-width="7"/><path d="M-120 -170 q40-20 80 0 M40 -120 q30 10 40 50" fill="none" stroke="#7a4f26" stroke-width="6"/></g>
 <g id="dsQuad" opacity="0"><use href="#quad"/></g>
 <g id="dsTarp" opacity="0"><ellipse cx="-40" cy="12" rx="260" ry="30" fill="#9b6a32" opacity=".55"/>
  <path d="M-300 6 v-230" stroke="#6d4c41" stroke-width="14"/><path d="M-310 -226 L120 -190 L160 -110 L-260 -150z" fill="#3c8dde" stroke="#111" stroke-width="7"/><path d="M-310 -226 l-40 230 M160 -110 l50 116" stroke="#111" stroke-width="3"/></g>
 <g id="dsStill" opacity="0"><ellipse rx="190" ry="46" fill="#9b6a32" stroke="#111" stroke-width="6"/><ellipse rx="150" ry="30" fill="#5d3a1a"/>
  <rect x="-24" y="-6" width="48" height="40" rx="6" fill="#fff" stroke="#111" stroke-width="5"/><rect id="dsCup" x="-20" y="28" width="40" height="0" fill="#3aa0e0"/>
  <ellipse rx="170" ry="40" fill="#dff3ff" opacity=".55" stroke="#111" stroke-width="4"/><ellipse cx="0" cy="-2" rx="20" ry="12" fill="#777" stroke="#111" stroke-width="4"/>
  <g id="dsDrops" fill="#3aa0e0">${[...Array(6)].map((_,i)=>`<circle class="dd" r="6" data-x="${-120+i*48}"/>`).join('')}</g>
  ${[[-180,-10],[180,-6],[-100,40],[110,38],[0,46],[-150,26],[150,24]].map(([x,y])=>`<ellipse cx="${x}" cy="${y}" rx="20" ry="12" fill="#8a7a6a" stroke="#111" stroke-width="4"/>`).join('')}</g>
 <g id="dsSos" opacity="0"><clipPath id="sosClip"><rect id="sosR" x="-600" y="-300" width="0" height="400"/></clipPath><g clip-path="url(#sosClip)" transform="scale(.95 .62)">${stones('SOS')}</g></g>
 <g id="dsScorp" opacity="0"><use href="#scorp"/></g>
 <g id="dsCamel" opacity="0"><use href="#camel"/></g>
 <g id="dsBeam" opacity="0"><path d="M0 0 L-90 -900 L90 -900z" fill="url(#beamG)" opacity=".8"/></g>
 <g id="dsHero"><use href="#timur"/></g>
 <g id="dsGlint" opacity="0"><path d="M0 -60 L10 -10 L60 0 L10 10 L0 60 L-10 10 L-60 0 L-10 -10z" fill="#fff" stroke="#ffd23f" stroke-width="5"/></g>
 <line id="dsRay" x1="0" y1="0" x2="0" y2="0" stroke="#fffbe0" stroke-width="10" stroke-dasharray="40 30" opacity="0"/>
 <g id="dsHeli" opacity="0"><use href="#heli"/></g>
 <g id="dsHaze" opacity="0">${haze}</g>
</g>
<rect id="dsDark" width="1920" height="1080" fill="#071030" opacity="0" style="mix-blend-mode:multiply"/>
<rect id="dsHeat" width="1920" height="1080" fill="#ff7a1a" opacity="0" style="mix-blend-mode:multiply"/>
<g id="dsStorm" opacity="0" fill="#c98d42">${sandDots}</g>
</g>`;
$('cardShot').insertAdjacentHTML('beforebegin',html);
SETS.push('desertShot');
// headscarf inside the head group so it follows head motion; face stays open (evenodd hole)
$('head').insertAdjacentHTML('beforeend',`<g id="scarf" opacity="0" stroke="#111" stroke-width="6" stroke-linejoin="round"><path fill-rule="evenodd" fill="#f4ead2" d="M60 300 C34 150 78 34 180 30 C282 34 326 150 300 300 Q180 336 60 300 Z M104 158 C112 104 248 104 256 158 C258 212 230 250 180 252 C130 250 102 212 104 158 Z"/><path d="M98 110 q82-40 164 0" fill="none" stroke="#c9b48a" stroke-width="12"/></g>`);
WORLD.pts.sahara=[948,392];
})();
const SDOTS=Q('.sd'),HZ=Q('.hz'),MW=Q('.mw'),CLEGS=Q('#camel .cl'),DDROPS=Q('.dd');

/* scarf + bottle/mirror props via rig and pose overrides */
const _rig=rig;
rig=function(o){_rig(o);$('scarf').setAttribute('opacity',o.scarf?1:0)};
const BOTTLE=(a,l=1)=>`<g transform="rotate(${-a} 270 372)"><rect x="254" y="300" width="34" height="80" rx="10" fill="#dff3ff"/><rect x="256" y="${300+76*(1-l)+2}" width="30" height="${Math.max(0,76*l-2)}" rx="8" fill="#3aa0e0" stroke="none"/><rect x="262" y="286" width="18" height="16" rx="4" fill="#1e88e5"/></g>`;
const MIRROR=a=>`<g transform="rotate(${-a} 270 372)"><rect x="244" y="300" width="56" height="70" rx="8" fill="#cfe8ff"/><path d="M252 310 l20 -2 l-18 24z" fill="#fff" stroke="none"/></g>`;
const LIGHT=a=>`<g transform="rotate(${-a} 270 372)"><rect x="250" y="300" width="40" height="78" rx="9" fill="#1d1d24"/><circle cx="270" cy="312" r="9" fill="#fffbe0"/></g>`;
const __pose=pose;
pose=function(name,t,u,e={}){
 if(name==='drink'){const o=__pose('stand',t,u,{lookY:-10,look:-6,...e});const a=mix(40,132,ease(u/.6));o.armR=a;o.prop=BOTTLE(a,e.lvl??.5);o.tilt=-6*ease(u/.6);return o}
 if(name==='bottle'){const o=__pose('stand',t,u,{lookY:8,look:-8,...e});o.armR=58;o.prop=BOTTLE(58,e.lvl??.5);return o}
 if(name==='signal'){const o=__pose('stand',t,u,{lookY:-14,look:10,...e});const a=-150+Math.sin(u*3)*10;o.armR=a;o.prop=MIRROR(a);return o}
 if(name==='torch'){const o=__pose('stand',t,u,{lookY:-14,look:6,...e});const a=-160+Math.sin(u*2)*8;o.armR=a;o.prop=LIGHT(a);return o}
 if(name==='dig'){const o=__pose('crouch',t,u,e);o.armR=60+Math.sin(u*9)*40;o.armL=-60-Math.sin(u*9+1)*40;o.squash=.1;return o}
 if(name==='shake'){const o=__pose('stand',t,u,{lookY:10,...e});o.armR=40+Math.sin(u*22)*14;return o}
 return __pose(name,t,u,e);
};

/* ---------- DESERT ---------- */
const DSKY={day:'skyDay',hot:'skyHot',dusk:'skyDusk',night:'skyNight',dawn:'skyDawn'};
function desert(t,u,p,o={}){show('desertShot');
 const tm=o.time||'hot';
 const c=camOf(o.cam||[960,560,1],p),sh=o.shake||0;setCam('dsCam',c[0]+Math.sin(t*70)*sh,c[1]+Math.cos(t*63)*sh,c[2]);
 $('dsSky').setAttribute('fill',`url(#${DSKY[tm]})`);
 const night=tm==='night';
 Q('#dsStars circle').forEach(s=>s.setAttribute('opacity',night?(.4+.6*Math.abs(Math.sin(t*1.3+ +s.dataset.p))).toFixed(2):0));
 const sp=o.sun||(tm==='dusk'?[1500,640]:tm==='dawn'?[300,660]:[1480,150]);
 $('dsSun').setAttribute('opacity',night?0:1);$('dsSun').setAttribute('transform',`translate(${sp[0]} ${sp[1]}) scale(${o.sunS??1})`);
 $('dsRays').setAttribute('transform',`rotate(${t*12}) scale(${1+.06*Math.sin(t*5)})`);$('dsRays').setAttribute('opacity',tm==='hot'||tm==='day'?1:0);
 $('dsMoon').setAttribute('opacity',night?1:0);$('dsMoon').setAttribute('transform','translate(1500 170)');
 $('dsDark').setAttribute('opacity',night?.55:tm==='dusk'?.12:tm==='dawn'?.15:0);
 $('dsHeat').setAttribute('opacity',(o.heat||0)*(.25+.05*Math.sin(t*3)));
 // haze shimmer
 $('dsHaze').setAttribute('opacity',o.haze?.35:0);
 if(o.haze)HZ.forEach((h,i)=>{const y=+h.dataset.y;let d=`M-1400 ${y}`;for(let x=-1400;x<=3300;x+=60)d+=` L${x} ${(y+Math.sin(x/70+t*6+i)*6).toFixed(1)}`;h.setAttribute('d',d)});
 // mirage
 const mi=o.mirage||0;$('dsMirage').setAttribute('opacity',mi*(.75+.25*Math.sin(t*7)));
 if(mi)MW.forEach(w=>{const i=+w.dataset.i,y=690+i*14;let d=`M800 ${y}`;for(let x=800;x<=2300;x+=50)d+=` L${x} ${(y+Math.sin(x/40+t*8+i)*4).toFixed(1)}`;w.setAttribute('d',d)});
 const pr=o.props||{};
 const at=(id,v,fn)=>{if(!v){$(id).setAttribute('opacity',0);return}$(id).setAttribute('opacity',v.a??1);$(id).setAttribute('transform',fn(v))};
 at('dsCaravan',pr.caravan,v=>`translate(${(v.x??200)+(v.vx||0)*u} ${v.y??700})`);
 at('dsOasis',pr.oasis,v=>`translate(${v.x??960} ${v.y??840}) scale(${v.s??1})`);
 at('dsRock',pr.rock,v=>`translate(${v.x??1300} ${v.y??905}) scale(${v.s??1})`);
 at('dsQuad',pr.quad,v=>`translate(${(v.x??1350)+(v.vx||0)*u} ${v.y??905}) scale(${(v.s??1)*(v.flip?-1:1)} ${v.s??1}) rotate(${v.tilt||0})`);
 at('dsTarp',pr.tarp,v=>`translate(${v.x??1350} ${v.y??905}) scale(${v.s??1})`);
 at('dsStill',pr.still,v=>`translate(${v.x??700} ${v.y??960}) scale(${v.s??1})`);
 if(pr.still){$('dsCup').setAttribute('height',(pr.still.water||0)*30);$('dsCup').setAttribute('y',34-(pr.still.water||0)*30);
  DDROPS.forEach(d=>{const ph=(t*.7+ +d.dataset.x/300+5)%1;d.setAttribute('cx',+d.dataset.x*(1-ph));d.setAttribute('cy',-30+ph*24);d.setAttribute('opacity',pr.still.drops?(1-ph):0)})}
 at('dsSos',pr.sos!==undefined?{}:null,()=>`translate(${o.sosX??820} ${o.sosY??990})`);
 if(pr.sos!==undefined)$('sosR').setAttribute('width',1200*lin(pr.sos));
 at('dsSteps',pr.steps,v=>`translate(${v.x??-200} ${v.y??960})`);
 if(pr.steps)Q('.fp').forEach((f,i)=>f.setAttribute('opacity',i<(pr.steps.n??14)?.8:0));
 at('dsScorp',pr.scorp,v=>`translate(${(v.x??900)+(v.vx||0)*u} ${v.y??960}) scale(${v.s??1.4})`);
 if(pr.camel){const v=pr.camel,x=(v.x??600)+(v.vx||0)*u;$('dsCamel').setAttribute('opacity',v.a??1);
  $('dsCamel').setAttribute('transform',`translate(${x} ${(v.y??905)}) scale(${(v.s??.9)*(v.flip?-1:1)} ${v.s??.9})`);
  const w=v.vx?1:0;CLEGS.forEach(l=>{const k=+l.dataset.k;l.setAttribute('transform',`rotate(${w*Math.sin(u*6+(k%2)*Math.PI)*14} ${k===0?-111:k===1?103:k===2?-81:133} -200)`)});
  Q('#camel .chd').forEach(h=>h.setAttribute('transform',`rotate(${Math.sin(t*2)*4} 190 -380)`))}
 else $('dsCamel').setAttribute('opacity',0);
 if(pr.heli){const v=pr.heli;const x=(v.x??1500)+(v.vx||0)*u,y=(v.y??260)+Math.sin(t*2)*8+(v.vy||0)*u;$('dsHeli').setAttribute('opacity',1);
  $('dsHeli').setAttribute('transform',`translate(${x} ${y}) scale(${(v.s??.7)*(v.flip?-1:1)} ${v.s??.7}) rotate(${v.tilt??-4})`);
  Q('#heli .rot').forEach(r=>r.setAttribute('transform',`translate(40 0) scale(${Math.cos(t*40)} 1) translate(-40 0)`))}
 else $('dsHeli').setAttribute('opacity',0);
 if(pr.glint){const g=pr.glint;$('dsGlint').setAttribute('opacity',Math.sin(t*14)>-.2?1:.3);$('dsGlint').setAttribute('transform',`translate(${g.x} ${g.y}) rotate(${t*90}) scale(${.8+.3*Math.sin(t*14)})`);
  if(g.to){$('dsRay').setAttribute('opacity',.8);['x1','y1','x2','y2'].forEach((k,i)=>$('dsRay').setAttribute(k,[g.x,g.y,g.to[0],g.to[1]][i]));$('dsRay').style.strokeDashoffset=-t*200}else $('dsRay').setAttribute('opacity',0)}
 else{$('dsGlint').setAttribute('opacity',0);$('dsRay').setAttribute('opacity',0)}
 if(pr.beam){$('dsBeam').setAttribute('opacity',.7+.2*Math.sin(t*9));$('dsBeam').setAttribute('transform',`translate(${pr.beam.x} ${pr.beam.y}) rotate(${pr.beam.r??Math.sin(t*1.5)*12})`)}else $('dsBeam').setAttribute('opacity',0);
 // sandstorm
 const st=o.storm||0;$('dsStorm').setAttribute('opacity',st);
 if(st)SDOTS.forEach(d=>{const s=+d.dataset.s;d.setAttribute('cx',(((+d.dataset.x+t*1500*s)%2400)-240).toFixed(0));d.setAttribute('cy',(+d.dataset.y+Math.sin(t*4+s*9)*20).toFixed(0))});
 if(o.hero===false)$('dsHero').setAttribute('opacity',0);else placeHero('dsHero',o.hero||{},t,u,905);
 if(o.label)label(o.label,ease((u-(o.labelAt??.5))/.3));
}
function faceD(t,u,p,o={}){face2(t,u,p,{sky:'url(#skyHot)',scarf:1,...o})}
