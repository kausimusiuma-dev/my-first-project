// Episode 4 jungle set. Loaded after ep01 engine.js and ep02 engine2.js.
// New in this episode: parallax layers, light shafts, particles (pollen, rain, fireflies, leaves),
// living creatures, walk-cycle legs, breathing, handheld camera, animated cards, leaf wipes between parts.
(function(){
const sv=$('sv'),defs=sv.querySelector('defs');
let sd=7;const R=()=>(sd=(sd*9301+49297)%233280)/233280;
defs.insertAdjacentHTML('beforeend',`
 <linearGradient id="jSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9f7b0"/><stop offset=".4" stop-color="#9fd38a"/><stop offset="1" stop-color="#3f8a5e"/></linearGradient>
 <linearGradient id="jSkyM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a6"/><stop offset=".45" stop-color="#b9d98e"/><stop offset="1" stop-color="#4f8f5f"/></linearGradient>
 <linearGradient id="jSkyD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb36b"/><stop offset=".5" stop-color="#9a9a5a"/><stop offset="1" stop-color="#3a5e3e"/></linearGradient>
 <linearGradient id="jSkyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16324a"/><stop offset=".6" stop-color="#123a36"/><stop offset="1" stop-color="#0b2620"/></linearGradient>
 <linearGradient id="jSkyR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9c9c0"/><stop offset=".5" stop-color="#7fa38c"/><stop offset="1" stop-color="#3b6b52"/></linearGradient>
 <linearGradient id="rayG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbd0" stop-opacity=".85"/><stop offset="1" stop-color="#fffbd0" stop-opacity="0"/></linearGradient>
 <linearGradient id="waterG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0c8"/><stop offset=".35" stop-color="#4f9e9a"/><stop offset="1" stop-color="#2d6f73"/></linearGradient>
 <linearGradient id="muddyG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c7a46a"/><stop offset="1" stop-color="#7a5a32"/></linearGradient>
 <radialGradient id="ffG"><stop offset="0" stop-color="#fffbb0"/><stop offset=".3" stop-color="#f4ff6a" stop-opacity=".8"/><stop offset="1" stop-color="#c6ff3a" stop-opacity="0"/></radialGradient>
 <radialGradient id="fireG"><stop offset="0" stop-color="#ffe08a" stop-opacity=".9"/><stop offset=".5" stop-color="#ff9a3a" stop-opacity=".35"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
 <radialGradient id="eyeG"><stop offset="0" stop-color="#fff59d"/><stop offset=".5" stop-color="#ffd23f"/><stop offset="1" stop-color="#ffb300" stop-opacity="0"/></radialGradient>
 <filter id="dof" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="7"/></filter>
 <filter id="dof2" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3"/></filter>
 <g id="trunk"><path d="M-55 40 q-80 0 -130 34 q90-40 100-160 L-44 -1600 h88 L56 -90 q14 120 110 160 q-60-30-111-30z"/></g>
 <g id="bigleaf"><path d="M0 0 C-150 -50 -190 -300 0 -440 C190 -300 150 -50 0 0z"/><path d="M0 -10 V-400 M0 -120 l-90 -70 M0 -200 l-100 -80 M0 -280 l-70 -60 M0 -120 l90 -70 M0 -200 l100 -80 M0 -280 l70 -60" fill="none" stroke-width="5" opacity=".55"/></g>
 <g id="fern">${[-70,-40,-12,14,42,72].map(a=>`<path transform="rotate(${a})" d="M0 0 q-14 -110 0 -230 q14 120 0 230z"/>`).join('')}</g>
 <g id="frog" stroke="#111" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
  <ellipse cx="0" cy="6" rx="70" ry="10" fill="#000" opacity=".25" stroke="none"/>
  <path d="M-50 -10 q-30 10 -40 14 h30 M50 -10 q30 10 40 14 h-30" fill="none" stroke="#1565c0" stroke-width="12"/>
  <ellipse class="thr" cx="0" cy="-22" rx="30" ry="14" fill="#90caf9"/>
  <path d="M-58 -6 q-6 -60 58 -64 q64 4 58 64 q-58 14 -116 0z" fill="#1e88e5"/>
  <circle cx="-22" cy="-58" r="16" fill="#1e88e5"/><circle cx="22" cy="-58" r="16" fill="#1e88e5"/>
  <circle cx="-22" cy="-60" r="8" fill="#111" stroke="none"/><circle cx="22" cy="-60" r="8" fill="#111" stroke="none"/>
  <g fill="#111" stroke="none"><circle cx="-30" cy="-30" r="7"/><circle cx="10" cy="-40" r="6"/><circle cx="34" cy="-22" r="8"/><circle cx="-6" cy="-18" r="5"/></g>
 </g>
 <g id="bfly" stroke="#111" stroke-width="4" stroke-linejoin="round">
  <g class="bwL"><path d="M0 0 q-70 -80 -90 -20 q-10 40 90 20z M0 0 q-60 60 -40 70 q30 6 40 -70z" fill="#1e88e5"/><path d="M-30 -20 q-30 -20 -44 0" fill="none" stroke="#bfe6ff" stroke-width="6"/></g>
  <g class="bwR"><path d="M0 0 q70 -80 90 -20 q10 40 -90 20z M0 0 q60 60 40 70 q-30 6 -40 -70z" fill="#1e88e5"/><path d="M30 -20 q30 -20 44 0" fill="none" stroke="#bfe6ff" stroke-width="6"/></g>
  <ellipse rx="8" ry="30" fill="#222"/><path d="M-4 -28 q-10 -24 -20 -30 M4 -28 q10 -24 20 -30" fill="none" stroke-width="3"/>
 </g>
 <g id="parrot" stroke="#111" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-40 0 q-60 30 -130 26 q60 -10 90 -40z" fill="#1e88e5"/><path d="M-50 6 q-70 30 -120 60 q50 -50 80 -70z" fill="#ffd23f"/>
  <ellipse cx="0" cy="0" rx="56" ry="30" fill="#e53935"/><circle cx="56" cy="-16" r="26" fill="#e53935"/>
  <path d="M74 -24 q30 4 24 30 q-12 -12 -26 -10z" fill="#fff4e0"/><circle cx="58" cy="-22" r="5" fill="#111" stroke="none"/>
  <g class="pwg"><path d="M-10 -10 q-30 -80 -110 -90 q40 40 60 100z" fill="#e53935"/><path d="M-70 -84 q30 20 40 50" fill="none" stroke="#1e88e5" stroke-width="12"/></g>
 </g>
 <g id="boat" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-330 -60 h620 q-20 70 -90 80 h-420 q-80 -10 -110 -80z" fill="#8d5a2b"/><path d="M-320 -54 h600" stroke="#5d3a1a" stroke-width="10"/>
  <rect x="290" y="-110" width="50" height="70" rx="10" fill="#37474f"/><path d="M315 -40 v60" stroke-width="8"/>
  <g transform="translate(-160 -60)"><path d="M-36 0 q0 -70 36 -76 q36 6 36 76z" fill="#ffb300"/><circle cx="0" cy="-100" r="30" fill="#c68a5a"/><path d="M-50 -118 q50 -40 100 0 z" fill="#f4d58d"/><circle cx="-10" cy="-100" r="4" fill="#111" stroke="none"/><circle cx="12" cy="-100" r="4" fill="#111" stroke="none"/><path d="M-10 -86 q10 8 20 0" fill="none" stroke-width="4"/></g>
  <g transform="translate(170 -60)"><path d="M-36 0 q0 -70 36 -76 q36 6 36 76z" fill="#43a047"/><circle cx="0" cy="-100" r="30" fill="#a86b45"/><path d="M-50 -118 q50 -40 100 0 z" fill="#f4d58d"/><circle cx="-10" cy="-100" r="4" fill="#111" stroke="none"/><circle cx="12" cy="-100" r="4" fill="#111" stroke="none"/>
   <g class="oar"><path d="M30 -40 l70 -90" stroke-width="10"/><path d="M30 -40 l-30 40" stroke-width="10"/></g></g>
 </g>
 <g id="banana" stroke="#111" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-26 0 q-6 -250 10 -430 h34 q14 190 10 430z" fill="#7ca94a"/>
  <path d="M0 -420 q-260 -40 -380 120 q160 -120 380 -100z" fill="#4caf50"/><path d="M0 -420 q260 -60 400 90 q-170 -100 -400 -70z" fill="#43a047"/><path d="M0 -430 q-40 -200 40 -320 q20 140 -20 320z" fill="#66bb6a"/>
  <g transform="translate(18 -300)"><path d="M0 0 v40" stroke-width="10"/>${[0,1,2,3,4].map(i=>`<path transform="translate(0 ${40+i*24}) rotate(${-20+i*10})" d="M-46 0 q46 30 92 0 q-46 14 -92 0z" fill="#ffd23f"/>`).join('')}</g>
 </g>
 <g id="caiman" stroke="#111" stroke-width="5" stroke-linejoin="round">
  <path d="M-160 0 q20 -26 80 -24 q30 -30 60 -2 h200 q10 14 0 26z" fill="#4e6b3a"/>
  <circle cx="-60" cy="-30" r="14" fill="#c6a23a"/><circle cx="-20" cy="-30" r="14" fill="#c6a23a"/><path d="M-60 -36 v12 M-20 -36 v12" stroke-width="4"/>
  <path d="M40 -4 l14 -12 l14 12 l14 -12 l14 12 l14 -12 l14 12" fill="none" stroke-width="4"/>
 </g>
 <g id="npcHat"><path d="M40 70 q60 -40 120 0 q-10 -40 -60 -40 q-50 0 -60 40z" fill="#c9a24a" stroke="#111" stroke-width="6"/><path d="M20 74 h160" stroke="#111" stroke-width="10" stroke-linecap="round"/></g>
`);
// ---------- static layout ----------
const canopy=(y,amp,step,fill,stroke)=>{let d=`M-1600 -1400 V${y}`;for(let x=-1600;x<3600;x+=step){const r=step*(.55+((x*13)%7)/20);d+=` a${r} ${amp+((x*7)%5)*10} 0 0 0 ${step} 0`}return `<path d="${d} V-1400z" fill="${fill}" ${stroke||''}/>`};
const trunks=(n,x0,x1,fill,st,sc,y)=>[...Array(n)].map((_,i)=>{const x=x0+(x1-x0)*(i+.3*R())/n,s=sc*(.8+R()*.5);return `<use href="#trunk" transform="translate(${x.toFixed(0)} ${y}) scale(${s.toFixed(2)} 1)" fill="${fill}" ${st}/>`}).join('');
const vines=[...Array(9)].map((_,i)=>`<path class="vn" data-x="${-500+i*420+((i*97)%160)}" data-l="${380+(i*131)%420}" fill="none" stroke="#24563a" stroke-width="${9+(i%3)*3}" stroke-linecap="round"/>`).join('');
const ferns=[[-900,1],[-300,1.2],[420,1.1],[1640,1.25],[2300,1],[2900,1.2]].map(([x,s],i)=>`<g class="fn" data-x="${x}" data-s="${s}" data-i="${i}"><use href="#fern" fill="${i%2?'#3f8f4a':'#2f7a3e'}" stroke="#111" stroke-width="5"/></g>`).join('');
const litter=[...Array(70)].map(()=>`<ellipse cx="${(-1400+R()*4800).toFixed(0)}" cy="${(915+R()*170).toFixed(0)}" rx="${(10+R()*16).toFixed(0)}" ry="${(4+R()*4).toFixed(0)}" fill="${['#8a6a2a','#a0782f','#6d4f1f','#b58a3a'][Math.floor(R()*4)]}" transform="rotate(${(R()*60-30).toFixed(0)})" opacity=".85"/>`).join('');
const roots=[...Array(10)].map((_,i)=>{const x=-1300+i*480+R()*200;return `<path d="M${x.toFixed(0)} 930 q60 -30 140 -6 q60 18 120 -4" fill="none" stroke="#3b2814" stroke-width="12" stroke-linecap="round"/>`}).join('');
const ripples=[...Array(28)].map((_,i)=>`<path class="rp" data-x="${-1400+i*175}" data-y="${790+(i*37)%90}" fill="none" stroke="#e6fffb" stroke-width="5" stroke-linecap="round" opacity=".6"/>`).join('');
const mos=[...Array(16)].map((_,i)=>`<g class="mq" data-p="${(i*.618)%1}"><circle r="5" fill="#222"/><path d="M-8 -6 l8 4 l8 -4" fill="none" stroke="#555" stroke-width="2"/></g>`).join('');
const flames=[0,1,2].map(i=>`<path class="fl" data-i="${i}" d="M0 0 q-50 -60 -10 -150 q10 50 30 60 q10 -50 40 -80 q30 90 -10 170z" fill="${['#ff7a1a','#ffb300','#fff176'][i]}" stroke="${i?'none':'#111'}" stroke-width="5"/>`).join('');
const smoke=[...Array(12)].map((_,i)=>`<circle class="sm" data-p="${i/12}" fill="#f4f4f0" stroke="#111" stroke-width="3"/>`).join('');
const steam=[0,1,2].map(i=>`<path class="stj" data-i="${i}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>`).join('');
const drops=[0,1,2,3].map(i=>`<ellipse class="lcd" data-i="${i}" rx="7" ry="10" fill="#7fd0ff" stroke="#111" stroke-width="3"/>`).join('');
const eyes=[[700,520,1],[1350,470,.8],[1750,600,.9],[300,430,.7]].map(([x,y,s],i)=>`<g class="jey" data-i="${i}" transform="translate(${x} ${y}) scale(${s})"><ellipse cx="-30" r="24" ry="14" fill="url(#eyeG)"/><ellipse cx="30" r="24" ry="14" fill="url(#eyeG)"/><ellipse cx="-30" rx="4" ry="11" fill="#111"/><ellipse cx="30" rx="4" ry="11" fill="#111"/></g>`).join('');
const rays=[[300,200],[760,260],[1180,180],[1560,240]].map(([x,w],i)=>`<path class="ry" data-i="${i}" d="M${x} -300 l${w} 0 L${x+w*1.8+260} 1200 L${x+260} 1200z" fill="url(#rayG)"/>`).join('');
const front=[[-140,1220,38,1.15,'#123d25'],[2060,1200,-36,1.2,'#0f3520'],[-120,-90,150,.95,'#164a2c'],[2050,-80,-150,1.0,'#123d25']].map(([x,y,a,s,f],i)=>`<g class="frl" data-x="${x}" data-y="${y}" data-a="${a}" data-s="${s}" data-i="${i}"><use href="#bigleaf" fill="${f}" stroke="#06140c" stroke-width="7"/></g>`).join('');
const html=`
<g id="jungleShot" opacity="0">
 <rect id="jgSky" width="1920" height="1080" fill="url(#jSky)"/>
 <g id="jgFar"><g opacity=".55">${trunks(14,-900,2900,'#7fb98a','stroke="none"',.8,900)}</g>${canopy(-120,90,230,'#6fae74')}
  <g id="jgMist">${[0,1,2,3].map(i=>`<ellipse class="mi" data-i="${i}" cy="${560+i*70}" rx="900" ry="60" fill="#f2fff0" opacity=".22"/>`).join('')}</g></g>
 <g id="jgMid">${trunks(9,-1100,3200,'#2f6e48','stroke="#111" stroke-width="7"',1,930)}${canopy(30,110,300,'#2c6a40','stroke="#111" stroke-width="7"')}${vines}
  <g fill="#2f7a3e" stroke="#111" stroke-width="6">${[...Array(12)].map((_,i)=>`<circle cx="${-1200+i*400+(i*71)%120}" cy="${870-(i%3)*20}" r="${90+(i*29)%60}"/>`).join('')}</g></g>
 <g id="jgRays">${rays}</g>
 <g id="jgMain">
  <g id="jgRiver" opacity="0"><rect x="-1600" y="740" width="5200" height="40" fill="#3c7a3a" stroke="#111" stroke-width="6"/><rect id="jgWater" x="-1600" y="770" width="5200" height="160" fill="url(#waterG)" stroke="#111" stroke-width="6"/>${ripples}</g>
  <g id="jgBoat" opacity="0"><g class="bob"><use href="#boat"/><g id="jgBoatHero"></g></g></g>
  <g id="jgCaiman" opacity="0"><use href="#caiman"/><ellipse class="crp" rx="120" ry="14" fill="none" stroke="#e6fffb" stroke-width="4"/></g>
  <path id="jgGround" d="" fill="#5a3d22" stroke="#111" stroke-width="7"/>
  <path id="jgMoss" d="" fill="none" stroke="#6a9a3a" stroke-width="22" stroke-linecap="round"/>
  <ellipse id="jgTrail" cx="960" cy="985" rx="2600" ry="60" fill="#9a7448" opacity="0"/>
  ${roots}${litter}
  <g id="jgBanana" opacity="0"><use href="#banana"/></g>
  <g id="jgShelter" opacity="0"><g id="shPostsB" stroke="#111" stroke-width="6"><rect x="-250" y="-260" width="26" height="260" rx="8" fill="#a1824f"/><rect x="226" y="-260" width="26" height="260" rx="8" fill="#a1824f"/></g>
   <g id="shPlat" stroke="#111" stroke-width="6"><rect x="-290" y="-190" width="580" height="36" rx="10" fill="#c49a5a"/>${[0,1,2,3,4,5,6].map(i=>`<path d="M${-270+i*84} -190 v36" stroke-width="4"/>`).join('')}</g>
   <g id="shPostsF" stroke="#111" stroke-width="6"><rect x="-280" y="-200" width="30" height="200" rx="8" fill="#8d6e3f"/><rect x="250" y="-200" width="30" height="200" rx="8" fill="#8d6e3f"/><path d="M-266 -330 v140 M266 -330 v140" stroke="#8d6e3f" stroke-width="22"/></g>
   <g id="shRoof">${[...Array(7)].map((_,i)=>`<path d="M${-330+i*100} -380 q60 -40 120 0 l40 160 q-70 20 -140 0z" fill="${i%2?'#3f8f4a':'#4caf50'}" stroke="#111" stroke-width="5"/>`).join('')}<path d="M-340 -370 h680" stroke="#6d4c2a" stroke-width="18" stroke-linecap="round"/></g></g>
  <g id="jgLeafC" opacity="0"><path d="M-40 -20 l-60 -250" stroke="#6d4c2a" stroke-width="12"/><g transform="translate(-100 -270) rotate(-62)"><use href="#bigleaf" fill="#3f9a4a" stroke="#111" stroke-width="6"/></g>
   <g><rect x="-40" y="-120" width="80" height="120" rx="18" fill="#dff3ff" stroke="#111" stroke-width="6"/><rect id="lcW" x="-34" y="-6" width="68" height="0" rx="10" fill="#3aa0e0"/><rect x="-22" y="-140" width="44" height="26" rx="6" fill="#1e88e5" stroke="#111" stroke-width="5"/></g>${drops}</g>
  <g id="jgSocks" opacity="0"><path d="M-160 0 v-220 M160 0 v-220" stroke="#6d4c2a" stroke-width="14"/><path d="M-160 -210 q160 40 320 0" fill="none" stroke="#ddd" stroke-width="4"/>
   <g class="sk" data-i="0"><path d="M-70 -196 v80 q0 20 30 20 h20 v-20 h-14 v-80z" fill="#e53935" stroke="#111" stroke-width="5"/></g><g class="sk" data-i="1"><path d="M40 -196 v80 q0 20 30 20 h20 v-20 h-14 v-80z" fill="#e53935" stroke="#111" stroke-width="5"/></g></g>
  <g id="jgFire" opacity="0"><circle id="fGlow" r="320" fill="url(#fireG)"/><g id="fSmoke">${smoke}</g><g id="fFl">${flames}</g>
   <path d="M-90 10 l180 -40 M-90 -30 l180 40" stroke="#5d3a1a" stroke-width="26" stroke-linecap="round"/><path d="M-90 10 l180 -40 M-90 -30 l180 40" stroke="#111" stroke-width="4" fill="none"/>
   <g id="fPot"><path d="M-60 -170 v-90 M60 -170 v-90 M-80 -260 h160" stroke="#555" stroke-width="8"/><path d="M-60 -200 h120 v60 q0 40 -60 40 q-60 0 -60 -40z" fill="#555" stroke="#111" stroke-width="6"/><g>${steam}</g></g></g>
  <g id="jgFrog" opacity="0"><use href="#frog"/></g>
  <g id="jgSnake" opacity="0"><path id="snO" fill="none" stroke="#111" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/><path id="snC" fill="none" stroke="#7cb342" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>
   <path id="snP" fill="none" stroke="#33691e" stroke-width="12" stroke-dasharray="8 30" stroke-linecap="round"/><g id="snH"><ellipse rx="40" ry="28" fill="#7cb342" stroke="#111" stroke-width="6"/><circle cx="14" cy="-10" r="6" fill="#111"/><path class="tg" d="M38 4 l26 0 l8 -8 M64 4 l8 8" fill="none" stroke="#e53935" stroke-width="5"/></g></g>
  <g id="jgGuide" opacity="0"><use href="#npc" style="--c:#5b7f3a;--k:#c68a5a;--h:#2a1d12"/><use href="#npcHat"/></g>
  <g id="jgHero"><use href="#timur"/></g>
  <g id="jgMos" opacity="0">${mos}</g>
  <g id="jgBfly" opacity="0"><use href="#bfly"/></g>
  <g id="jgParrot" opacity="0"><use href="#parrot"/></g>
  <g id="jgFerns">${ferns}</g>
 </g>
 <g id="jgFront">${front}</g>
 <rect id="jgDark" width="1920" height="1080" fill="#061a2a" opacity="0" style="mix-blend-mode:multiply"/>
 <g id="jgEyes" opacity="0">${eyes}</g>
</g>`;
$('cardShot').insertAdjacentHTML('beforebegin',html);
SETS.push('jungleShot');
// blurred jungle behind close-ups (depth of field)
$('faceSky').insertAdjacentHTML('afterend',`<g id="faceJ" opacity="0"><g id="faceJin" filter="url(#dof)">${trunks(7,-200,2100,'#2f6e48','stroke="none"',1.1,1300)}${canopy(120,100,260,'#2c6a40')}
 ${[[200,1250,20,1.6],[1750,1200,-18,1.7],[960,1350,0,1.4]].map(([x,y,a,s])=>`<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})"><use href="#bigleaf" fill="#3f8f4a"/></g>`).join('')}</g>
 ${rays.replace(/class="ry"/g,'class="ryf"')}</g>`);
// screen-space particles, shared by all sets
const pollen=[...Array(46)].map(()=>`<circle class="pl" r="${(2+R()*4).toFixed(1)}" data-x="${(R()*1920).toFixed(0)}" data-y="${(R()*1080).toFixed(0)}" data-s="${(.4+R()).toFixed(2)}" fill="#fffbd0"/>`).join('');
const ffl=[...Array(28)].map(()=>`<circle class="ff" r="${(14+R()*12).toFixed(0)}" data-x="${(R()*1920).toFixed(0)}" data-y="${(300+R()*700).toFixed(0)}" data-p="${(R()*6.28).toFixed(2)}" fill="url(#ffG)"/>`).join('');
const rain=[...Array(130)].map(()=>`<line class="rn" data-x="${(R()*2200).toFixed(0)}" data-y="${(R()*1080).toFixed(0)}" data-s="${(.7+R()*.6).toFixed(2)}" stroke="#d8f1ff" stroke-width="${(2+R()*2).toFixed(1)}" stroke-linecap="round" opacity=".7"/>`).join('');
const leaves=[...Array(16)].map(()=>`<path class="lf" data-x="${(R()*1920).toFixed(0)}" data-y="${(R()*1200).toFixed(0)}" data-s="${(.5+R()*.8).toFixed(2)}" data-r="${(R()*6).toFixed(2)}" d="M0 0 q-22 -20 0 -46 q22 26 0 46z" fill="${['#4caf50','#7cb342','#2e7d32','#c0ca33'][Math.floor(R()*4)]}" stroke="#111" stroke-width="3"/>`).join('');
sv.insertAdjacentHTML('beforeend',`<g id="jfx"><g id="fxRain" opacity="0">${rain}</g><g id="fxPollen" opacity="0">${pollen}</g><g id="fxFf" opacity="0" style="mix-blend-mode:screen">${ffl}</g><g id="fxLeaves" opacity="0">${leaves}</g></g>
<g id="wipe" opacity="0">${[0,1,2].map(i=>`<g class="wp" data-i="${i}"><g transform="rotate(90) scale(${6-i*.6})"><use href="#bigleaf" fill="${['#123d25','#1f6b3a','#2e7d4f'][i]}" stroke="#06140c" stroke-width="3"/></g></g>`).join('')}</g>`);
// card art helpers can be animated by class
document.head.insertAdjacentHTML('beforeend',`<style>#cardArt .wob,#cardArt .flo,#cardArt .pul,#cardArt .pop,#cardArt .shk{transform-box:fill-box;transform-origin:50% 50%}#cardArt .wob.base{transform-origin:50% 100%}</style>`);
// split legs into left/right groups for a walk cycle
const lg=$('legs'),ch=[...lg.children],gL=document.createElementNS('http://www.w3.org/2000/svg','g'),gR=gL.cloneNode();
gL.id='legL';gR.id='legR';gL.append(ch[0],ch[3]);gR.append(ch[1],ch[2],ch[4]);lg.append(gR,gL);
WORLD.pts.amazon=[598,590];
})();
const J={vn:Q('.vn'),fn:Q('.fn'),rp:Q('.rp'),mq:Q('.mq'),fl:Q('.fl'),sm:Q('.sm'),stj:Q('.stj'),lcd:Q('.lcd'),jey:Q('.jey'),ry:Q('.ry'),ryf:Q('.ryf'),frl:Q('.frl'),mi:Q('.mi'),
 pl:Q('.pl'),ff:Q('.ff'),rn:Q('.rn'),lf:Q('.lf'),wp:Q('.wp'),sk:Q('.sk')};

/* ---------- rig/pose additions: walk legs, breathing, props ---------- */
const _rig4=rig;
rig=function(o){_rig4(o);$('legL').setAttribute('transform',`rotate(${o.legA||0} 157 365)`);$('legR').setAttribute('transform',`rotate(${-(o.legA||0)} 203 365)`)};
const STICK=a=>`<g transform="rotate(${-a*.4} 270 372)"><path d="M290 190 L256 520" stroke="#6d4c2a" stroke-width="16" stroke-linecap="round"/><path d="M290 190 L256 520" stroke="#111" stroke-width="3" fill="none"/></g>`;
const BOTTLE4=(a,l=.6)=>`<g transform="rotate(${-a} 270 372)"><rect x="254" y="300" width="34" height="80" rx="10" fill="#dff3ff"/><rect x="256" y="${300+76*(1-l)+2}" width="30" height="${Math.max(0,76*l-2)}" rx="8" fill="#3aa0e0" stroke="none"/><rect x="262" y="286" width="18" height="16" rx="4" fill="#1e88e5"/></g>`;
const _pose4=pose;
pose=function(name,t,u,e={}){let o;
 const W=(spd,amp)=>{o=_pose4('stand',t,u,e);const ph=u*spd;o.legA=Math.sin(ph)*amp;o.armL=Math.sin(ph)*amp*1.2;o.armR=-Math.sin(ph)*amp*1.2;o.headY=-Math.abs(Math.cos(ph))*6;o.bob=Math.abs(Math.cos(ph))*10};
 if(name==='walk')W(8,22);
 else if(name==='run'){W(13,36);o.tilt=8;o.bob*=1.8}
 else if(name==='tap'){o=_pose4('stand',t,u,{lookY:12,look:10,...e});const k=Math.abs(Math.sin(u*5));o.armR=34-k*28;o.prop=STICK(o.armR);o.legA=Math.sin(u*4)*8;o.bob=0}
 else if(name==='walkStick'){W(7,18);o.armR=20+Math.sin(u*7)*10;o.prop=STICK(o.armR)}
 else if(name==='drink4'){o=_pose4('stand',t,u,{lookY:-10,look:-6,...e});const a=mix(40,132,ease(u/.6));o.armR=a;o.prop=BOTTLE4(a,e.lvl??.6);o.tilt=-6*ease(u/.6)}
 else if(name==='bottle4'){o=_pose4('stand',t,u,{lookY:8,look:-8,...e});o.armR=58;o.prop=BOTTLE4(58,e.lvl??.6)}
 else if(name==='swat'){o=_pose4('stand',t,u,e);o.armL=120+Math.sin(u*17)*45;o.armR=-120-Math.sin(u*17+1.3)*45;o.headX=Math.sin(u*11)*5;o.legA=Math.sin(u*9)*6}
 else if(name==='smear'){o=_pose4('stand',t,u,{lookY:6,...e});o.armR=-130+Math.sin(u*6)*12;o.armL=130-Math.sin(u*6+1)*12}
 else if(name==='scared'){o=_pose4('stand',t,u,e);o.armL=-55;o.armR=55;o.squash=.06;o.headX=Math.sin(t*40)*2;o.legA=0}
 else if(name==='lookUp'){o=_pose4('stand',t,u,{lookY:-18,look:6,...e});o.tilt=-6}
 else o=_pose4(name,t,u,e);
 if(!o.sit&&o.squash===undefined)o.squash=Math.sin(t*2.4)*.012; // breathing
 return o;
};
const _place4=placeHero;
placeHero=function(id,h,t,u,ground){_place4(id,h,t,u,ground);const ro=pose(h.pose||'stand',t,u,h);if(ro.bob){const tr=$(id).getAttribute('transform').replace(/translate\(([-\d.e]+) ([-\d.e]+)\)/,(m,a,b)=>`translate(${a} ${+b-ro.bob*(h.s??.8)})`);$(id).setAttribute('transform',tr)}rig(ro)};

/* ---------- screen-space particles ---------- */
function jfx(t,o={}){
 const pol=o.pollen??0,ff=o.ff??0,rn=o.rain??0,lf=o.leaves??0;
 $('fxPollen').setAttribute('opacity',pol);if(pol)J.pl.forEach(c=>{const s=+c.dataset.s;c.setAttribute('cx',((+c.dataset.x+t*22*s+Math.sin(t*.7*s+s*9)*40)%1980+1980)%1980-30);c.setAttribute('cy',((+c.dataset.y-t*14*s)%1100+1100)%1100-10);c.setAttribute('opacity',(.35+.6*Math.abs(Math.sin(t*1.7*s+s*20))).toFixed(2))});
 $('fxFf').setAttribute('opacity',ff);if(ff)J.ff.forEach(c=>{const p=+c.dataset.p;c.setAttribute('cx',+c.dataset.x+Math.sin(t*.6+p)*80);c.setAttribute('cy',+c.dataset.y+Math.cos(t*.45+p*1.3)*50);c.setAttribute('opacity',Math.max(0,Math.sin(t*1.8+p*3)).toFixed(2))});
 $('fxRain').setAttribute('opacity',rn);if(rn)J.rn.forEach(l=>{const s=+l.dataset.s,y=((+l.dataset.y+t*1700*s)%1180)-80,x=((+l.dataset.x-y*.25)%2200+2200)%2200-140;l.setAttribute('x1',x);l.setAttribute('y1',y);l.setAttribute('x2',x-10*s);l.setAttribute('y2',y+46*s)});
 $('fxLeaves').setAttribute('opacity',lf);if(lf)J.lf.forEach(l=>{const s=+l.dataset.s,r=+l.dataset.r,y=((+l.dataset.y+t*90*s)%1260)-80,x=+l.dataset.x+Math.sin(t*1.2*s+r)*90;l.setAttribute('transform',`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(Math.sin(t*2*s+r)*70).toFixed(1)}) scale(${1+s*.6})`)});
}
// leaf wipe across the frame, k 0..1
function wipeFx(k){$('wipe').setAttribute('opacity',k>0&&k<1?1:0);if(k<=0||k>=1)return;J.wp.forEach(g=>{const i=+g.dataset.i,kk=clamp(k*1.25-i*.12,0,1);g.setAttribute('transform',`translate(${mix(-3000,2600,ease(kk))} ${540+(i-1)*260})`)})}

/* ---------- JUNGLE SET ---------- */
const JSKY={day:'jSky',morning:'jSkyM',dusk:'jSkyD',night:'jSkyN',rain:'jSkyR'};
function jungle(t,u,p,o={}){show('jungleShot');
 const tm=o.time||'day',night=tm==='night';
 $('jgSky').setAttribute('fill',`url(#${JSKY[tm]})`);
 // handheld camera + parallax layers
 const c=camOf(o.cam||[960,600,1],p),sh=o.shake||0,hh=o.still?0:1;
 const x=c[0]+hh*(Math.sin(t*.7)*9+Math.sin(t*1.9)*3)+Math.sin(t*70)*sh,y=c[1]+hh*(Math.cos(t*.9)*6+Math.sin(t*2.3)*2)+Math.cos(t*63)*sh,z=c[2]*(1+hh*.006*Math.sin(t*.5));
 const L=(id,f)=>$(id).setAttribute('transform',`translate(960 540) scale(${1+(z-1)*f}) translate(${-(960+(x-960)*f)} ${-(540+(y-540)*f)})`);
 L('jgFar',.25);L('jgMid',.55);L('jgRays',.45);L('jgMain',1);$('jgFront').setAttribute('transform',`translate(960 540) scale(${1+(z-1)*.25}) translate(-960 -540) translate(${-(x-960)*.12} ${-(y-600)*.08})`);
 // light
 const rayA=o.rays??(tm==='day'?1:tm==='morning'?1.2:tm==='dusk'?.5:0);
 $('jgRays').setAttribute('opacity',rayA);J.ry.forEach(r=>{const i=+r.dataset.i;r.setAttribute('opacity',(.35+.3*Math.sin(t*.8+i*1.7)).toFixed(2))});
 $('jgDark').setAttribute('opacity',o.dark??(night?.6:tm==='dusk'?.22:tm==='rain'?.2:0));
 J.mi.forEach(m=>{const i=+m.dataset.i;m.setAttribute('cx',960+Math.sin(t*.15+i*2)*500+((t*25*(i%2?1:-1))%400))});
 J.vn.forEach((v,i)=>{const vx=+v.dataset.x,l=+v.dataset.l,s=Math.sin(t*1.1+i)*24;v.setAttribute('d',`M${vx} -400 Q${vx+s} ${(-400+l)/2} ${vx+s*.6} ${l-300}`)});
 // ground
 if(!jungle.g){let d='M-1600 1500 V900';for(let gx=-1600;gx<=3600;gx+=100)d+=` L${gx} ${(892+Math.sin(gx/170)*9+Math.sin(gx/53)*4).toFixed(1)}`;$('jgGround').setAttribute('d',d+' V1500z');$('jgMoss').setAttribute('d',d.replace('M-1600 1500 V900','M-1600 900'));jungle.g=1}
 $('jgTrail').setAttribute('opacity',o.trail?.9:0);
 J.fn.forEach(f=>{const i=+f.dataset.i;f.setAttribute('transform',`translate(${f.dataset.x} 1010) scale(${f.dataset.s}) rotate(${(Math.sin(t*1.4+i*1.3)*4+(o.rain?Math.sin(t*9+i)*3:0)).toFixed(2)})`)});
 const fr=o.front??(c[2]<1.7?1:0);$('jgFront').setAttribute('opacity',fr);
 J.frl.forEach(g=>{const i=+g.dataset.i;g.setAttribute('transform',`translate(${g.dataset.x} ${g.dataset.y}) rotate(${+g.dataset.a+Math.sin(t*.9+i*1.7)*3}) scale(${g.dataset.s})`)});
 // props
 const pr=o.props||{};
 const at=(id,v,fn)=>{if(!v){$(id).setAttribute('opacity',0);return 0}$(id).setAttribute('opacity',v.a??1);$(id).setAttribute('transform',fn(v));return 1};
 if(at('jgRiver',pr.river,v=>v.kind==='stream'?'translate(0 905) scale(1 .5) translate(0 -905)':''))J.rp.forEach((r,i)=>{const rx=((+r.dataset.x+t*(pr.river.flow??120))%5200+5200)%5200-1600,ry=+r.dataset.y+Math.sin(t*2+i)*3;r.setAttribute('d',`M${rx.toFixed(0)} ${ry.toFixed(0)} q30 -8 60 0`)});
 $('jgWater').setAttribute('fill',pr.river&&pr.river.muddy?'url(#muddyG)':'url(#waterG)');
 at('jgBoat',pr.boat,v=>`translate(${(v.x??1400)+(v.vx||0)*u} ${(v.y??862)}) scale(${(v.s??.9)*(v.flip?-1:1)} ${v.s??.9})`);
 if(pr.boat){Q('#jgBoat .bob').forEach(b=>b.setAttribute('transform',`translate(0 ${Math.sin(t*2.2)*5}) rotate(${Math.sin(t*1.7)*1.5})`));Q('#boat .oar').forEach(a=>a.setAttribute('transform',`rotate(${Math.sin(t*3)*12} 30 -40)`))}
 if(at('jgCaiman',pr.caiman,v=>`translate(${(v.x??1200)+(v.vx||0)*u} ${(v.y??830)+Math.sin(t*1.5)*3}) scale(${v.s??1})`))Q('#jgCaiman .crp').forEach(c2=>{const k=(t*.8)%1;c2.setAttribute('rx',100+k*90);c2.setAttribute('opacity',(1-k)*.7)});
 at('jgBanana',pr.banana,v=>`translate(${v.x??1400} ${v.y??905}) scale(${v.s??1}) rotate(${Math.sin(t*1.2)*1.5})`);
 if(at('jgShelter',pr.shelter,v=>`translate(${v.x??1300} ${v.y??905}) scale(${v.s??1})`)){const b=pr.shelter.build??1;
  ['shPostsB','shPostsF'].forEach(id=>$(id).setAttribute('transform',`translate(0 0) scale(1 ${eOut(b*1.8).toFixed(3)})`));$('shPlat').setAttribute('opacity',b>.55?1:0);$('shPlat').setAttribute('transform',`translate(0 ${(1-eOut((b-.55)/.3))*-60})`);
  const rf=pr.shelter.roof??(b>=1?1:0);$('shRoof').setAttribute('opacity',rf>0?1:0);$('shRoof').setAttribute('transform',`translate(0 ${(1-eOut(rf))*-200})`)}
 if(at('jgLeafC',pr.leafc,v=>`translate(${v.x??1250} ${v.y??905}) scale(${v.s??1})`)){const w=pr.leafc.water??0;$('lcW').setAttribute('height',w*100);$('lcW').setAttribute('y',-6-w*100);
  J.lcd.forEach(d=>{const i=+d.dataset.i,ph=(t*1.6+i/4)%1;d.setAttribute('cx',-4);d.setAttribute('cy',-150+ph*140);d.setAttribute('opacity',pr.leafc.drops?(1-ph*.3):0)})}
 if(at('jgSocks',pr.socks,v=>`translate(${v.x??700} ${v.y??905}) scale(${v.s??1})`))J.sk.forEach(s=>{const i=+s.dataset.i;s.setAttribute('transform',`rotate(${Math.sin(t*2+i)*6} ${i?60:-50} -196)`)});
 if(at('jgFire',pr.fire,v=>`translate(${v.x??900} ${v.y??905}) scale(${v.s??1})`)){const F=pr.fire;
  J.fl.forEach(f=>{const i=+f.dataset.i,k=1-i*.22;f.setAttribute('transform',`translate(${-20+i*8} 0) scale(${(k*(1+.12*Math.sin(t*13+i*2))).toFixed(3)} ${(k*(1+.2*Math.sin(t*17+i))).toFixed(3)})`)});
  $('fGlow').setAttribute('opacity',(.75+.2*Math.sin(t*11)*Math.sin(t*7)).toFixed(2));$('fGlow').setAttribute('r',night?520:320);
  $('fSmoke').setAttribute('opacity',F.smoke??0);J.sm.forEach(c2=>{const ph=(t*.35+ +c2.dataset.p)%1;c2.setAttribute('cx',Math.sin(ph*6+t)*30+ph*160);c2.setAttribute('cy',-160-ph*1100);c2.setAttribute('r',40+ph*150);c2.setAttribute('opacity',((1-ph)*.95).toFixed(2))});
  $('fPot').setAttribute('opacity',F.pot?1:0);if(F.pot)J.stj.forEach(s=>{const i=+s.dataset.i,ph=(t*.7+i/3)%1;s.setAttribute('d',`M${-30+i*30} -210 q${-14+Math.sin(t*3+i)*10} -30 0 -60 q14 -30 0 -60`);s.setAttribute('transform',`translate(0 ${-ph*60})`);s.setAttribute('opacity',((1-ph)*.85).toFixed(2))})}
 if(at('jgFrog',pr.frog,v=>{const hop=v.hop?Math.max(0,Math.sin(lin((u-v.hop)/.5)*Math.PI))*80:0;return `translate(${(v.x??1100)+(v.hop?eOut((u-v.hop)/.5)*120:0)} ${(v.y??915)-hop}) scale(${v.s??1})`}))
  Q('#frog .thr').forEach(th=>th.setAttribute('ry',(10+8*Math.abs(Math.sin(t*4))).toFixed(1)));
 if(pr.snake){const S=pr.snake,n=26,len=S.len??520,sx=(S.x??1300)+(S.vx||0)*u,sy=S.y??955,amp=S.amp??22;$('jgSnake').setAttribute('opacity',S.a??1);
  let d='';for(let i=0;i<=n;i++){const px=sx+(i/n)*len*(S.flip?-1:1),py=sy+Math.sin(i*.55-t*7)*amp*(.3+.7*i/n);d+=(i?' L':'M')+px.toFixed(1)+' '+py.toFixed(1)}
  ['snO','snC','snP'].forEach(id=>$(id).setAttribute('d',d));const hx=sx-(S.flip?-1:1)*30,hy=sy+Math.sin(-t*7)*amp*.3+(S.rise?-S.rise:0);
  $('snH').setAttribute('transform',`translate(${hx} ${hy}) scale(${S.flip?1:-1} 1)`);Q('#snH .tg').forEach(g=>g.setAttribute('opacity',Math.sin(t*9)>0?1:0))}else $('jgSnake').setAttribute('opacity',0);
 if(pr.guide){at('jgGuide',pr.guide,v=>{const gx=(v.x??700)+(v.vx||0)*u,b=v.vx?Math.abs(Math.sin(u*8))*8:0;return `translate(${gx-100*(v.flip?-1:1)*.95} ${905-402*.95-b}) scale(${.95*(v.flip?-1:1)} .95)`})}else $('jgGuide').setAttribute('opacity',0);
 if(pr.mos){const M=pr.mos;$('jgMos').setAttribute('opacity',M.a??1);J.mq.forEach((m,i)=>{const ph=+m.dataset.p*6.28,r=(M.r??120)*(.5+.5*Math.sin(t*1.3+ph*2));
  m.setAttribute('transform',`translate(${(M.x??960)+Math.cos(t*(3+i%3)+ph)*r+Math.sin(t*37+i)*6} ${(M.y??560)+Math.sin(t*(2.5+i%4*.4)+ph)*r*.7+Math.cos(t*41+i)*6}) scale(${M.s??1})`)})}else $('jgMos').setAttribute('opacity',0);
 if(pr.bfly){const B=pr.bfly;$('jgBfly').setAttribute('opacity',B.a??1);const bx=(B.x??900)+(B.vx||0)*u+Math.sin(t*2.2)*40,by=(B.y??500)+(B.vy||0)*u+Math.sin(t*3.1)*30;
  $('jgBfly').setAttribute('transform',`translate(${bx} ${by}) rotate(${Math.sin(t*2)*15}) scale(${B.s??1})`);const k=(.25+.75*Math.abs(Math.cos(t*16))).toFixed(3);
  Q('#bfly .bwL').forEach(w=>w.setAttribute('transform',`scale(${k} 1)`));Q('#bfly .bwR').forEach(w=>w.setAttribute('transform',`scale(${k} 1)`))}else $('jgBfly').setAttribute('opacity',0);
 if(pr.parrot){const P=pr.parrot;$('jgParrot').setAttribute('opacity',1);$('jgParrot').setAttribute('transform',`translate(${(P.x??-200)+(P.vx??900)*u} ${(P.y??300)+(P.vy||0)*u+Math.sin(t*5)*14}) scale(${(P.s??.8)*(P.flip?-1:1)} ${P.s??.8})`);
  Q('#parrot .pwg').forEach(w=>w.setAttribute('transform',`rotate(${Math.sin(t*14)*38} -10 -10)`))}else $('jgParrot').setAttribute('opacity',0);
 // night eyes
 $('jgEyes').setAttribute('opacity',o.eyes?1:0);if(o.eyes)J.jey.forEach(e=>{const i=+e.dataset.i,b=Math.sin(t*1.3+i*2.1);e.setAttribute('opacity',b>-.6?(i<(o.eyes===true?4:o.eyes)?1:0):0)});
 // hero
 if(o.hero===false){$('jgHero').setAttribute('opacity',0)}else placeHero('jgHero',o.hero||{},t,u,905);
 if(o.label)label(o.label,ease((u-(o.labelAt??.5))/.3));
 jfx(t,{pollen:night||tm==='rain'?0:.9,ff:night?1:0,rain:o.rain?1:tm==='rain'?1:0,leaves:o.leaves??0,...(o.fx||{})});
}
function faceJ(t,u,p,o={}){face2(t,u,p,{sky:`url(#${JSKY[o.time||'day']})`,...o});$('faceJ').setAttribute('opacity',1);
 $('faceJin').setAttribute('transform',`translate(${Math.sin(t*.4)*30} ${Math.cos(t*.3)*10}) scale(${1+.03*p})`);
 J.ryf.forEach((r,i)=>r.setAttribute('opacity',o.time==='night'||o.time==='rain'?0:(.25+.2*Math.sin(t*.8+i*1.7)).toFixed(2)));
 jfx(t,{pollen:o.time==='night'?0:.8,ff:o.time==='night'?1:0,rain:o.time==='rain'?1:0,...(o.fx||{})});
 if(o.time==='night'||o.time==='rain'){$('faceJin').setAttribute('opacity',o.time==='night'?.35:.7)}else $('faceJin').setAttribute('opacity',1);
}
// cards with built-in motion: .wob sway, .flo float, .pul pulse, .pop pop-in, .shk shake, .cnt count up
function card4(t,u,p,o={}){card2(t,u,p,o);
 Q('#cardArt .wob').forEach((e,i)=>e.style.transform=`rotate(${(Math.sin(t*2.2+i)*(+e.dataset.a||5)).toFixed(2)}deg)`);
 Q('#cardArt .flo').forEach((e,i)=>e.style.transform=`translateY(${(Math.sin(t*2+i*1.3)*(+e.dataset.a||14)).toFixed(1)}px)`);
 Q('#cardArt .pul').forEach((e,i)=>e.style.transform=`scale(${(1+.06*Math.sin(t*5+i)).toFixed(3)})`);
 Q('#cardArt .pop').forEach((e,i)=>{const d=+e.dataset.d||i*.15;e.style.transform=`scale(${back((u-d)/.35).toFixed(3)})`;e.style.opacity=u>d?1:0});
 Q('#cardArt .shk').forEach((e,i)=>{const k=+e.dataset.d||0;e.style.transform=u>k?`translate(${(Math.sin(t*60)*5*Math.exp(-(u-k)*3)).toFixed(1)}px,0) rotate(${(Math.sin(t*47)*4*Math.exp(-(u-k)*3)).toFixed(2)}deg)`:''});
 Q('#cardArt .cnt').forEach(e=>{const to=+e.dataset.to,k=eOut((u-(+e.dataset.d||.1))/.9);e.textContent=(e.dataset.pre||'')+Math.round(to*k)+(e.dataset.suf||'')});
 jfx(t,{leaves:o.leaves??.9,pollen:o.pollen??0,rain:o.rain||0});
}
