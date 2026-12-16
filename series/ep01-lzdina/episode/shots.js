// Shot list for episode 1. Each shot: d = seconds (<=5, auto from words if omitted), s = [style, text], f = draw(t, u, p).
const PP=MAP.pts;
const A={ // card art (drawn around 960,600)
 thermo:`<g stroke="#111" stroke-width="8"><rect x="920" y="300" width="80" height="420" rx="40" fill="#fff"/><circle cx="960" cy="760" r="80" fill="#e53935"/>
  <rect id="thermoLvl" x="938" y="400" width="44" height="340" fill="#e53935" stroke="none"/>
  <g stroke-width="6">${[0,1,2,3,4,5].map(i=>`<line x1="1000" y1="${340+i*60}" x2="1030" y2="${340+i*60}"/>`).join('')}</g></g>
  <text id="thermoTxt" x="1100" y="560" font-family="Rubik Mono One" font-size="110" fill="#8fd3ff" stroke="#111" stroke-width="6" paint-order="stroke">0°</text>`,
 bubbles:`<g stroke="#111" stroke-width="8"><path d="M640 760 v-260 l80 -60 h480 v260 l-80 60z" fill="#f4f9ff"/><path d="M1120 760 v-260 l80 -60 v260z" fill="#c9ddf2"/>
  <g fill="#bfe1ff" stroke-width="4">${[[720,560,30],[820,640,22],[900,560,34],[1000,660,26],[1060,560,20],[760,690,18],[960,700,16]].map(([x,y,r])=>`<circle class="air" cx="${x}" cy="${y}" r="${r}"/>`).join('')}</g></g>
  <text x="1260" y="560" font-family="Nunito" font-weight="900" font-size="60" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">воздух</text>`,
 salt:`<g stroke="#111" stroke-width="8"><path d="M820 380 h280 l-30 400 h-220z" fill="#bfe6ff"/><path d="M836 470 h248 l-24 306 h-200z" fill="#4fa3e8"/>
  ${[[880,560],[940,620],[1000,540],[1040,660],[900,700]].map(([x,y])=>`<rect x="${x}" y="${y}" width="16" height="16" fill="#fff" stroke-width="3"/>`).join('')}
  <path id="bigX" d="M700 360 L1220 840 M1220 360 L700 840" stroke="#e53935" stroke-width="40" stroke-linecap="round"/></g>`,
 years:`<g stroke="#111" stroke-width="7" font-family="Nunito" font-weight="900" font-size="44" text-anchor="middle">
  ${[[560,'#eef6ff','1 год',9],[960,'#bfe3ff','2 года',4],[1360,'#6fc0ff','3 года',0]].map(([x,c,t,n])=>`<g class="yr"><rect x="${x-130}" y="440" width="260" height="240" rx="24" fill="${c}"/>
  ${Array.from({length:n},(_, i)=>`<rect x="${x-100+(i%3)*70}" y="${470+Math.floor(i/3)*60}" width="18" height="18" fill="#fff" stroke-width="3"/>`).join('')}
  <text x="${x}" y="760" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">${t}</text></g>`).join('')}
  <path d="M720 560 h60 M1120 560 h60" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/></g>`,
 shopX:`<g stroke="#111" stroke-width="8"><rect x="700" y="460" width="520" height="320" fill="#ffe7b0"/><path d="M660 460 l60-120 h480 l60 120z" fill="#e53935"/>
  <path d="M660 460 q50 40 100 0 q50 40 100 0 q50 40 100 0 q50 40 100 0 q50 40 100 0 q50 40 100 0" fill="#fff"/><rect x="900" y="600" width="120" height="180" fill="#7a4a2a"/>
  <path d="M640 330 L1280 840 M1280 330 L640 840" stroke="#e53935" stroke-width="40" stroke-linecap="round"/></g>`,
 sealFat:`<g transform="translate(560 640) scale(1.4)"><use href="#seal"/></g>
  <path d="M760 600 h140" stroke="#ffd23f" stroke-width="16" stroke-linecap="round"/><path d="M880 570 l40 30 l-40 30z" fill="#ffd23f"/>
  <g transform="translate(1080 640) scale(2)"><use href="#fish"/></g>
  <g transform="translate(1340 690) scale(2.2)"><use href="#lamp"/></g>
  <text x="1080" y="840" font-family="Nunito" font-weight="900" font-size="48" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">еда</text>
  <text x="1340" y="840" font-family="Nunito" font-weight="900" font-size="48" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">свет и тепло</text>`,
 bear:`<g transform="translate(960 720) scale(1.6)"><use href="#bear"/></g>`,
 months:`<g font-family="Nunito" font-weight="900" text-anchor="middle">${['НОЯ','ДЕК','ЯНВ','ФЕВ'].map((m,i)=>`<g class="mo" transform="translate(${420+i*360} 600)"><rect x="-140" y="-170" width="280" height="320" rx="22" fill="#1a2547" stroke="#111" stroke-width="8"/>
  <rect x="-140" y="-170" width="280" height="80" rx="22" fill="#e53935" stroke="#111" stroke-width="8"/><text y="-112" font-size="46" fill="#fff">${m}</text>
  <circle cy="40" r="60" fill="#0a0f24" stroke="#555" stroke-width="5"/><text y="60" font-size="60" fill="#6b7aa5">☾</text></g>`).join('')}</g>`,
 particles:`<circle cx="360" cy="600" r="200" fill="#ffd23f" stroke="#111" stroke-width="8"/><circle cx="360" cy="600" r="260" fill="url(#warm)"/>
  <path d="M1500 1100 a520 520 0 0 1 0 -1040" fill="#2f7de1" stroke="#111" stroke-width="8"/><path d="M1460 1100 a560 560 0 0 1 0 -1120" fill="none" stroke="#33ffb0" stroke-width="30" opacity=".6" filter="url(#soft)"/>
  <g id="parts" fill="#ffe27a"></g>`,
 calendar:`<g stroke="#111" stroke-width="8"><rect x="660" y="300" width="600" height="560" rx="40" fill="#fff"/><rect x="660" y="300" width="600" height="150" rx="40" fill="#e53935"/>
  <circle cx="780" cy="300" r="20" fill="#333"/><circle cx="1140" cy="300" r="20" fill="#333"/></g>
  <text id="calTxt" x="960" y="720" font-family="Rubik Mono One" font-size="150" text-anchor="middle" fill="#111">6</text>
  <text x="960" y="410" font-family="Nunito" font-weight="900" font-size="64" text-anchor="middle" fill="#fff">МЕСЯЦЕВ</text>`,
 hourglass:`<g stroke="#111" stroke-width="8"><rect x="760" y="280" width="400" height="40" rx="12" fill="#8d6e3f"/><rect x="760" y="880" width="400" height="40" rx="12" fill="#8d6e3f"/>
  <path d="M800 320 q0 180 160 280 q-160 100-160 280 h320 q0-180-160-280 q160-100 160-280z" fill="#e8f6ff"/>
  <path id="sandTop" d="M840 360 h240 q-20 140-120 220 q-100-80-120-220z" fill="#9fe0ff"/><path id="sandBot" d="M960 700 l140 160 h-280z" fill="#9fe0ff"/></g>
  <text x="1300" y="640" font-family="Rubik Mono One" font-size="90" fill="#ffd23f" stroke="#111" stroke-width="6" paint-order="stroke">быстро!</text>`,
 montage:`${[['igloo',360,700,.9],['bear',760,700,.5],['fish',1160,620,1.6],['lamp',1540,690,2.2]].map(([id,x,y,s],i)=>`<g class="mt" transform="translate(${x} ${y}) scale(${s})"><use href="#${id}"/></g>`).join('')}`,
 comments:`<g stroke="#111" stroke-width="8"><path d="M600 360 h560 q40 0 40 40 v220 q0 40-40 40 h-380 l-100 80 v-80 h-80 q-40 0-40-40 v-220 q0-40 40-40z" fill="#fff"/>
  <path d="M1080 560 h360 q40 0 40 40 v160 q0 40-40 40 h-60 v70 l-90-70 h-210 q-40 0-40-40 v-160 q0-40 40-40z" fill="#ffd23f"/></g>
  <text x="880" y="520" font-family="Nunito" font-weight="900" font-size="64" text-anchor="middle">1. … 2. … 3. …</text><text x="1260" y="700" font-size="90" text-anchor="middle">🎒</text>`,
 wifiX:`<g fill="none" stroke="#fff" stroke-width="40" stroke-linecap="round"><path d="M660 560 q300-260 600 0"/><path d="M760 660 q200-170 400 0"/><path d="M860 760 q100-80 200 0"/></g><circle cx="960" cy="840" r="34" fill="#fff"/>
  <path d="M640 340 L1280 900" stroke="#e53935" stroke-width="44" stroke-linecap="round"/>`,
 end:`<g id="endHero" transform="translate(620 330) scale(1.3)"><use href="#timur"/></g>
  <g id="subBtn"><rect x="1060" y="520" width="620" height="140" rx="70" fill="#e53935" stroke="#111" stroke-width="8"/><text x="1370" y="612" font-family="Rubik Mono One" font-size="50" text-anchor="middle" fill="#fff">ПОДПИСАТЬСЯ</text></g>`,
 timurWave:`<g id="tHero" transform="translate(1380 520) scale(1.05)"><use href="#timur"/></g>`,
 windRule:`<g fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"><path class="wr" d="M500 520 h560 q80 0 80-70 q0-60-60-60"/><path class="wr" d="M560 640 h700 q90 0 90 80 q0 70-70 70"/><path class="wr" d="M500 760 h420"/></g>
  <g transform="translate(1440 820) scale(.9)"><use href="#igloo"/></g>`,
 foodRule:`<g transform="translate(560 820) scale(.9)"><use href="#igloo"/></g>
  <path d="M760 760 h560" stroke="#ffd23f" stroke-width="12" stroke-dasharray="30 20" stroke-linecap="round"/><path d="M1300 730 l40 30 l-40 30z" fill="#ffd23f"/>
  <g transform="translate(1480 760) scale(1.3)"><use href="#fish"/></g><text x="1040" y="720" font-family="Nunito" font-weight="900" font-size="54" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">подальше!</text>`,
 kit:`${[[360,'нож','<g stroke="#111" stroke-width="7"><rect x="-90" y="-20" width="110" height="44" rx="14" fill="#c62828"/><path d="M20 -16 h120 q-20 36 -120 36z" fill="#d8dde3"/><circle cx="-60" cy="2" r="6" fill="#fff"/></g>'],
  [660,'бутылка','<g stroke="#111" stroke-width="7"><rect x="-20" y="-150" width="40" height="30" rx="6" fill="#2f7de1"/><path d="M-50 -110 q0-14 30-14 h40 q30 0 30 14 v200 q0 20-20 20 h-60 q-20 0-20-20z" fill="#bfe6ff"/></g>'],
  [960,'булавка','<g fill="none" stroke="#111" stroke-width="16" stroke-linecap="round"><path d="M-80 40 h150 a30 30 0 0 0 0 -60 h-150"/></g><g fill="none" stroke="#cfd6dd" stroke-width="8" stroke-linecap="round"><path d="M-80 40 h150 a30 30 0 0 0 0 -60 h-150"/></g><rect x="-110" y="-34" width="40" height="84" rx="8" fill="#cfd6dd" stroke="#111" stroke-width="6"/>'],
  [1260,'нитки','<g stroke="#111" stroke-width="7"><rect x="-60" y="-90" width="120" height="24" rx="6" fill="#8d6e3f"/><rect x="-60" y="66" width="120" height="24" rx="6" fill="#8d6e3f"/><rect x="-44" y="-66" width="88" height="132" fill="#e53935"/><path d="M-44 -40 h88 M-44 -10 h88 M-44 20 h88 M-44 50 h88" stroke="#b71c1c" stroke-width="4"/></g>'],
  [1560,'шоколадка','<g stroke="#111" stroke-width="7"><rect x="-100" y="-60" width="200" height="120" rx="10" fill="#6d3b1f"/><path d="M20 -60 h80 v120 h-80 l20 -30 l-20 -30 l20 -30z" fill="#d8dde3"/><path d="M-60 -60 v120 M-20 -60 v120 M-100 0 h120" stroke="#4a2612" stroke-width="5"/></g>']].map(([x,l,g])=>`<g class="kt" data-x="${x}" opacity="0">${g}<text y="190" font-family="Nunito" font-weight="900" font-size="40" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">${l}</text></g>`).join('')}`,
 bottle:`<g stroke="#111" stroke-width="9"><rect x="910" y="290" width="100" height="70" rx="12" fill="#2f7de1"/><path d="M850 380 q0-30 60-30 h100 q60 0 60 30 v400 q0 40-40 40 h-140 q-40 0-40-40z" fill="#e8f6ff"/>
  ${[[900,760],[960,740],[1020,765],[930,700],[990,690],[950,640]].map(([x,y])=>`<path class="chip2" d="M${x-24} ${y} l20 -26 l30 8 l-6 30z" fill="#9fe0ff" stroke-width="5"/>`).join('')}</g>`,
 snowX:`<g stroke="#111" stroke-width="8"><circle cx="960" cy="600" r="200" fill="#f4f9ff"/><path d="M960 430 v340 M813 515 l294 170 M813 685 l294 -170" stroke="#9fbbd8" stroke-width="14" stroke-linecap="round"/>
  <path id="bigX2" d="M700 360 L1220 840 M1220 360 L700 840" stroke="#e53935" stroke-width="40" stroke-linecap="round"/></g>`,
 pinHook:`<g fill="none" stroke-linecap="round" stroke-linejoin="round">
  <g id="pinA"><path d="M620 640 h560 a60 60 0 0 0 0 -120 h-560" stroke="#111" stroke-width="22"/><path d="M620 640 h560 a60 60 0 0 0 0 -120 h-560" stroke="#cfd6dd" stroke-width="12"/><rect x="560" y="500" width="80" height="160" rx="14" fill="#cfd6dd" stroke="#111" stroke-width="8"/></g>
  <g id="hookB" opacity="0"><path d="M960 300 v360 q0 120 -110 120 q-100 0 -100 -110 l50 40" stroke="#111" stroke-width="26"/><path d="M960 300 v360 q0 120 -110 120 q-100 0 -100 -110 l50 40" stroke="#cfd6dd" stroke-width="14"/><circle cx="960" cy="290" r="26" fill="none" stroke="#111" stroke-width="12"/></g></g>`,
 threads:`<g fill="none" stroke-linecap="round">${[0,1,2].map(i=>`<path class="thr" stroke="${['#e53935','#ffd23f','#5fd3ff'][i]}" stroke-width="12"/>`).join('')}</g>
  <path d="M1360 540 v160 q0 40 -40 40" fill="none" stroke="#cfd6dd" stroke-width="12" stroke-linecap="round"/>`,
 bait:`<path d="M960 260 v300 q0 110 -100 110 q-90 0 -90 -100 l44 34" fill="none" stroke="#cfd6dd" stroke-width="14" stroke-linecap="round"/>
  <g stroke="#111" stroke-width="6"><path d="M820 600 l110 -40 l40 70 l-100 60z" fill="#d8dde3"/><path id="foilShine" d="M850 610 l60 -22 l10 18 l-56 24z" fill="#fff"/></g>
  <g transform="translate(1340 620) scale(1.5)"><use href="#fish"/></g>`,
 clearIce:`<g stroke="#111" stroke-width="9" stroke-linejoin="round"><path d="M760 760 l-40 -220 l160 -140 l240 40 l120 180 l-60 160 z" fill="#d6f2ff" opacity=".9"/>
  <path d="M880 400 l40 360 M1120 440 l-40 320 M720 540 l480 20" stroke="#9fd6f0" stroke-width="5" fill="none"/></g><path id="glint" d="M900 470 l14 34 l34 14 l-34 14 l-14 34 l-14 -34 l-34 -14 l34 -14z" fill="#fff"/>`,
 lens:`<ellipse cx="960" cy="560" rx="90" ry="230" fill="#d6f2ff" stroke="#111" stroke-width="9"/><path d="M930 380 q-30 180 0 360" stroke="#fff" stroke-width="10" fill="none"/>
  <g id="lensL"><path d="M600 640 q0-160 160-180 h90 v200 h-90 q-60 20-80 60z" fill="#f6c49a" stroke="#111" stroke-width="8"/></g>
  <g id="lensR"><path d="M1320 640 q0-160 -160-180 h-90 v200 h90 q60 20 80 60z" fill="#f6c49a" stroke="#111" stroke-width="8"/></g>`,
 beam:`<circle cx="260" cy="300" r="120" fill="#ffd23f" stroke="#111" stroke-width="8"/><circle cx="260" cy="300" r="200" fill="url(#warm)"/>
  <g id="beamG" opacity="0"><path d="M380 260 L900 420 L900 720 L380 340z" fill="#fff6c0" opacity=".45"/><path d="M1000 420 L1400 760 L1000 720z" fill="#fff6c0" opacity=".85"/></g>
  <ellipse cx="950" cy="570" rx="60" ry="170" fill="#d6f2ff" stroke="#111" stroke-width="8"/>
  <g stroke="#111" stroke-width="6"><path d="M1330 780 q70 -50 140 0 q-70 30 -140 0z" fill="#e8d6a8"/><path d="M1350 772 q40 -20 90 -4 M1360 786 q40 10 80 -2" stroke="#e53935" stroke-width="4" fill="none"/></g>
  <circle cx="1400" cy="762" r="12" fill="#ff7a1a"/>
  <g fill="#bbb">${[0,1,2,3].map(i=>`<circle class="smk" cx="1400" cy="740" r="${18+i*6}" opacity="0"/>`).join('')}</g>`,
 fire:`<circle cx="960" cy="660" r="360" fill="url(#warm)"/>
  <g id="flm" stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M960 360 q140 160 120 300 q-20 100 -120 100 q-100 0 -120 -100 q-20 -110 60 -180 q0 80 40 100 q-20 -120 20 -220z" fill="#ff7a1a"/><path d="M960 520 q70 80 60 160 q-10 60 -60 60 q-50 0 -60 -60 q-6 -60 40 -100 q0 40 20 50 q-10 -60 0 -110z" fill="#ffd23f" stroke-width="5"/></g>
  <g transform="translate(960 800) scale(2)"><use href="#lamp"/></g>`,
 ridgeRule:`<g fill="url(#oldIce)" stroke="#111" stroke-width="8" stroke-linejoin="round"><path d="M560 820 l80-260 l60 100 l80-200 l100 360z"/><path d="M960 820 l60-180 l70 70 l60-140 l90 250z"/></g>
  <circle cx="1460" cy="600" r="140" fill="#e53935" stroke="#111" stroke-width="8"/><text x="1460" y="650" font-family="Rubik Mono One" font-size="140" text-anchor="middle" fill="#fff">!</text>`,
};
const T=(title,o={})=>({title,...o}); // card helper
const sea_=(o)=>(t,u,p)=>sea(t,u,p,o);

const SHOTS=[
/* ===== HOOK & INTRO (from approved pilot) ===== */
{d:3.6,s:[[0.15,1.7,'norm','Ты один посреди *океана*…'],[1.7,3.6,'shock','И ЛЁД ТРЕСКАЕТСЯ!']],f:(t,u,p)=>{const H=window.VOICE?VOICE.hook-.05:1.55,k=u-H;
 sea(t,u,p,{cam:[960,640,2.1+.25*ease(p)],shake:k>0?Math.exp(-k*3)*18:0,hero:{e:k>0?'shock':'worry',mouth:k>0?'shock':'flat',pose:k>0?'hug':'stand',squash:k>0&&k<.25?-.08*Math.sin(k/.25*Math.PI):0,pom:k>0?Math.sin(k*20)*20*Math.exp(-k*3):0,armL:k>0?-55:0,armR:k>0?55:0},
  props:{crack:(u-H+.65)/.65,chips:k}});$('flash').style.opacity=k>0?Math.max(0,.6-k*3):0;}},
{d:3.8,s:['big','Целый год. Одна льдина. *Никого* вокруг.'],f:(t,u,p)=>sea(t,u,p,{cam:[960,720,3.2-2.85*eOut(p*1.2)],rock:2,hero:{e:'worry'}})},
{d:3.6,s:null,f:(t,u,p)=>{card(t,u,p,{art:A.timurWave,snow:1});rig(pose('wave',t,u,{e:'calm',look:-10}));
 const a=back(u/.35);$('title1').style.opacity=lin(u/.15);$('title1').style.transform=`scale(${a}) rotate(${(1-lin(u/.35))*-8}deg)`;
 $('title2').style.opacity=ease((u-.5)/.4);$('title2').style.transform=`translateY(${(1-eOut((u-.5)/.5))*30}px)`;}},
{d:4.4,s:['norm','Представь: ты просыпаешься — а вокруг только *лёд* и тёмная вода.'],f:(t,u,p)=>face(t,u,p,{closed:1-ease((u-1)/.5),mouth:u<1?'flat':(u<1.9?'yawn':'worry'),brow:u<2?'calm':'worry',look:u>2.4?Math.sin((u-2.4)*2.6)*14:0,tilt:u<1?Math.sin(u*2)*2:0})},
{d:4.6,s:['whisper','Ни берега. Ни корабля. Ни *звука*.'],f:sea_({cam:[[-500,560,1.15],[2400,560,1.15]],hero:{e:'flat'}})},
{d:4.4,s:['norm','Сможешь ли ты *выжить*? И куда тебя *унесёт*?'],f:(t,u,p)=>{sea(t,u,p,{cam:[[960,600,1.55],[960,600,1.8]],rock:2.6,rot:Math.sin(t*.9)*1.2,hero:{e:'worry',look:Math.sin(u*1.8)*14,tilt:Math.sin(u*1.8)*5}});label('?',ease(u/.4))}},
{d:4.6,s:['norm','Ты — в *Северном Ледовитом* океане…'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0]+300,PP.pole[1]+60,.42],[PP.pole[0],PP.pole[1]+60,1.02],'lin'],rot:-25,pin:0,label:'Северный Ледовитый океан',labelAt:1.2})},
{d:4.4,s:['norm','…недалеко от *Северного полюса*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0],PP.pole[1],1.02],[mix(PP.pole[0],PP.start[0],.4),mix(PP.pole[1],PP.start[1],.4),1.52]],drop:1,prog:.18,label:'Ты здесь',labelAt:.9})},
{d:5,s:['norm','Лёд не стоит на месте: его гонят *ветер* и *течения*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0]-60,PP.pole[1]+80,.95],[PP.pole[0]-60,PP.pole[1]+80,1.03]],prog:.18,flow:ease(u/.6),label:'Трансарктический дрейф льда'})},
{d:4.6,s:['big','Около *5 километров* в день.'],f:(t,u,p)=>{sea(t,u,p,{cam:[960,640,1.35],rock:1,speed:1,hero:{e:'flat',look:-12,pom:Math.sin(t*3)*8+10}});
 $('mapShot').setAttribute('opacity',1);$('mapCam').setAttribute('opacity',0);$('mapShot').querySelector('rect').setAttribute('opacity',0);$('odo').setAttribute('opacity',ease(u/.3));$('odoT').textContent=Math.round(5*eOut((u-.3)/2.4))+' км'}},
{d:5,s:['whisper','Ты этого не чувствуешь… но ты уже *в пути*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0]-20,PP.pole[1]+100,1.15],[PP.pole[0]-80,PP.pole[1]+180,1.3]],prog:[.15,.42],progDur:4,flow:1,trail:1,q:ease((u-3.6)/.4),label:'Куда тебя несёт?',labelAt:3.8})},
{s:['happy','Хорошая новость: у тебя есть *рюкзак*!'],f:(t,u,p)=>face(t,u,p,{e:'wow',look:-14,lookY:6,z:[1.0,1.06]})},
{d:5,s:['norm','Складной нож, бутылка, булавка, моток ниток и *шоколадка*.'],f:(t,u,p)=>card(t,u,p,{art:A.kit,title:'ЧТО В РЮКЗАКЕ',bg:'#0b2447',anim:(t,u)=>Q('.kt').forEach((g,i)=>{const k=back((u-.3-i*.75)/.35);g.setAttribute('opacity',lin((u-.3-i*.75)/.1));g.setAttribute('transform',`translate(${g.dataset.x} 600) scale(${k*1.5})`)})})},
{s:['whisper','Немного. Но с этим можно *выжить*.'],f:sea_({cam:[[960,640,1.3],[960,640,1.4]],hero:{e:'determined',look:-10}})},

/* ===== PART 2: FIRST DAY ===== */
{s:['norm','Первое, что ты замечаешь, — *холод*.'],f:(t,u,p)=>face(t,u,p,{e:'cold',pose:'shiver',frost:1,headX:Math.sin(t*50)*3,wind:1})},
{s:['shock','ДО МИНУС *40*!'],f:(t,u,p)=>card(t,u,p,{art:A.thermo,bg:'#0b2447',anim:(t,u)=>{const v=Math.round(-40*eOut(u/2.6));$('thermoTxt').textContent=v+'°';$('thermoLvl').setAttribute('y',400+300*eOut(u/2.6));$('thermoLvl').setAttribute('height',340-300*eOut(u/2.6))}})},
{s:['norm','А *ветер* делает этот холод ещё злее.'],f:sea_({time:'dusk',cam:[[900,620,1.3],[960,620,1.45]],wind:1,rock:2,hero:{pose:'shiver',e:'cold',frost:1}})},
{s:['big','Правило №1: *спрячься* от ветра.'],f:(t,u,p)=>card(t,u,p,{art:A.windRule,title:'ПРАВИЛО №1',bg:'#123a6e',anim:(t)=>Q('.wr').forEach((w,i)=>w.setAttribute('transform',`translate(${Math.sin(t*3+i)*20} 0)`))})},
{s:['norm','Из плотного снега можно вырезать *блоки*…'],f:sea_({time:'dusk',cam:[[700,640,1.5],[760,640,1.6]],hero:{x:40,pose:'build',e:'determined'},props:{blocks:1+Math.floor(0)}})},
{s:['norm','…и сложить из них *укрытие*.'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',cam:[[800,620,1.25],[800,620,1.3]],hero:{x:60,pose:'build',e:'determined'},props:{igloo:mix(.15,1,ease(u/3.6)),blocks:Math.max(0,4-Math.floor(u))}})},
{s:['happy','Внутри может быть на *30 градусов* теплее!'],f:(t,u,p)=>inside(t,u,p,{lamp:0,e:'happy',pose:'cheer'})},
{s:['norm','Снег — отличный утеплитель: в нём много *воздуха*.'],f:(t,u,p)=>card(t,u,p,{art:A.bubbles,bg:'#123a6e',anim:(t)=>Q('.air').forEach((c,i)=>c.setAttribute('transform',`translate(0 ${Math.sin(t*2+i)*6})`))})},
{s:['norm','Вторая проблема — *вода*.'],f:(t,u,p)=>face(t,u,p,{e:'worry',look:14,lookY:10,sweat:1})},
{s:['norm','Вокруг — *миллионы тонн* воды…'],f:sea_({time:'day',cam:[[960,700,1.6],[960,760,.9]],hero:{e:'worry',look:10,lookY:10}})},
{s:['shock','…НО ОНА *СОЛЁНАЯ*!'],f:(t,u,p)=>card(t,u,p,{art:A.salt,bg:'#4a1020',anim:(t,u)=>{const x=$('bigX');const L=1450;x.style.strokeDasharray=L;x.style.strokeDashoffset=L*(1-eOut((u-.5)/.5))}})},
{s:['whisper','От солёной воды *жажда* только сильнее.'],f:(t,u,p)=>face(t,u,p,{time:'day',e:'sad',sweat:1,z:[1.1,1.0]})},
{s:['norm','Но есть *хитрость*: старый лёд.'],f:sea_({time:'day',cam:[[1050,600,1.3],[1110,600,1.5]],hero:{x:-120,pose:'point',e:'wow',look:14},props:{oldIce:1}})},
{s:['norm','За несколько лет *соль* из него уходит.'],f:(t,u,p)=>card(t,u,p,{art:A.years,bg:'#0b2447',anim:(t,u)=>Q('.yr').forEach((g,i)=>g.setAttribute('opacity',ease((u-.3-i*.6)/.3)))})},
{s:['norm','Насыпь крошки старого льда в *бутылку*…'],f:(t,u,p)=>card(t,u,p,{art:A.bottle,bg:'#0b2447',anim:(t,u)=>Q('.chip2').forEach((c,i)=>{const k=eOut((u-.3-i*.25)/.5);c.setAttribute('transform',`translate(0 ${(1-k)*-260})`);c.setAttribute('opacity',lin((u-.3-i*.25)/.1))})})},
{s:['norm','…и спрячь под куртку: тепло тела его *растопит*.'],f:sea_({time:'day',cam:[[960,620,1.7],[960,620,1.85]],hero:{pose:'hug',e:'determined'}})},
{s:['big','Только не ешь *снег*: он забирает тепло тела.'],f:(t,u,p)=>card(t,u,p,{art:A.snowX,bg:'#4a1020',anim:(t,u)=>{const x=$('bigX2');x.style.strokeDasharray=1450;x.style.strokeDashoffset=1450*(1-eOut((u-.5)/.5))}})},

/* ===== PART 3: FOOD ===== */
{s:['norm','На третий день приходит *голод*.'],f:(t,u,p)=>face(t,u,p,{e:'sad',headY:Math.sin(t*30)*2*(u>1&&u<1.6),z:[1.0,1.08]})},
{s:['big','Магазинов здесь *нет*.'],f:(t,u,p)=>card(t,u,p,{art:A.shopX,bg:'#3a1d0b'})},
{s:['norm','Но где взять *крючок*?'],f:(t,u,p)=>face(t,u,p,{time:'dusk',e:'worry',look:12,tilt:4})},
{s:['norm','Разогни английскую *булавку* и загни кончик.'],f:(t,u,p)=>card(t,u,p,{art:A.pinHook,bg:'#123a6e',anim:(t,u)=>{const k=ease((u-1)/.8);$('pinA').setAttribute('opacity',1-k);$('hookB').setAttribute('opacity',k)}})},
{s:['norm','Леска — нитки, скрученные в *прочный* шнур.'],f:(t,u,p)=>card(t,u,p,{art:A.threads,bg:'#123a6e',anim:(t,u)=>{const k=ease((u-.4)/1.6);Q('.thr').forEach((l,i)=>l.setAttribute('d',`M560 ${480+i*60*(1-k)+60*k} C860 ${480+i*60*(1-k)+60*k+Math.sin(t*3+i)*20*(1-k)} 1060 ${540+Math.sin(i*2)*30*k} 1360 540`))}})},
{s:['norm','Наживка — блестящая *фольга* от шоколадки.'],f:(t,u,p)=>card(t,u,p,{art:A.bait,bg:'#123a6e',anim:(t)=>$('foilShine').setAttribute('opacity',Math.max(0,Math.sin(t*4)))})},
{s:['norm','Опусти леску в *трещину* у края льдины.'],f:sea_({time:'dusk',cam:[[930,640,1.4],[930,640,1.5]],hero:{x:-40,pose:'sit',e:'determined',prop:'<path d="M270 372 Q300 420 330 476" fill="none" stroke="#ddd" stroke-width="3"/>'},props:{hole:1}})},
{s:['norm','Подо льдом живёт *полярная треска*.'],f:(t,u,p)=>under(t,u,p,{bite:2.6})},
{s:['happy','Хватит терпения — и *улов* твой!'],f:sea_({time:'dusk',cam:[[960,620,1.4],[960,600,1.5]],hero:{x:-40,pose:'sitPull',e:'happy',prop:'<line x1="270" y1="372" x2="420" y2="250" stroke-width="6"/>'},props:{hole:1,fish:0}}).bind?null:null},
{s:['norm','Ещё здесь живут *тюлени*.'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',cam:[[1000,640,1.5],[1000,640,1.6]],hero:{x:-160,e:'wow',look:16},props:{seal:{x:220,rise:(u-.6)/.6}}})},
{s:['norm','Жир тюленя — это и *еда*, и *свет* для лампы.'],f:(t,u,p)=>card(t,u,p,{art:A.sealFat,bg:'#123a6e'})},
{s:['norm','Но как разжечь огонь без *спичек*?'],f:(t,u,p)=>face(t,u,p,{time:'dusk',e:'worry',look:-12,tilt:-4})},
{s:['norm','Найди *прозрачный* кусок льда.'],f:(t,u,p)=>card(t,u,p,{art:A.clearIce,bg:'#123a6e',anim:(t)=>$('glint').setAttribute('opacity',Math.max(0,Math.sin(t*3)))})},
{s:['norm','Обточи его ножом и отполируй ладонями в *линзу*.'],f:(t,u,p)=>card(t,u,p,{art:A.lens,bg:'#123a6e',anim:(t,u)=>{$('lensL').setAttribute('transform',`translate(${Math.sin(u*6)*14} 0)`);$('lensR').setAttribute('transform',`translate(${-Math.sin(u*6)*14} 0)`)}})},
{d:5,s:['norm','Поймай солнце и направь луч на *сухие нитки*.'],f:(t,u,p)=>card(t,u,p,{art:A.beam,bg:'#2a4a86',rays:0,anim:(t,u)=>{$('beamG').setAttribute('opacity',ease((u-.6)/.5));Q('.smk').forEach((s,i)=>{const ph=(t*.7+i/4)%1;s.setAttribute('transform',`translate(${Math.sin(t*2+i)*10} ${-ph*160})`);s.setAttribute('opacity',(u>2.2?1:0)*(1-ph)*.8)})}})},
{d:3.4,s:['happy','Дымок… искра… *ОГОНЬ*!'],f:(t,u,p)=>card(t,u,p,{art:A.fire,bg:'#3a1d0b',anim:(t,u)=>{const k=eOut((u-.6)/.6);$('flm').setAttribute('transform',`translate(960 760) scale(${k*(1+.08*Math.sin(t*17))} ${k*(1+.12*Math.sin(t*23))}) translate(-960 -760)`)}})},
{s:['norm','Фитиль из ниток в тюленьем жире — и у тебя *лампа*.'],f:(t,u,p)=>inside(t,u,p,{e:'happy',pose:'sit'})},
{s:['whisper','Запасай огонь, пока есть солнце: в полярную ночь линза *не сработает*.'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',cam:[[960,640,1.3],[960,640,1.4]],hero:{e:'determined',look:14},props:{pot:1,igloo:1}})},
{s:['whisper','Но охотишься здесь *не только ты*…'],f:sea_({time:'night',cam:[[960,640,1.0],[1500,620,1.3]],hero:{e:'flat',look:14},props:{farBear:{x:2300,y:700,s:.35}}})},
{d:3.4,s:['shock','БЕЛЫЙ *МЕДВЕДЬ*!'],f:(t,u,p)=>{sea(t,u,p,{time:'night',cam:[[1450,640,2.4],[1450,640,2.6]],shake:u<.6?10:0,hero:false,props:{nearBear:{x:420,y:30,s:.9,flip:1}}});$('flash').style.opacity=Math.max(0,.5-u*2)}},
{s:['norm','Самый крупный *хищник* на суше. И он отлично *плавает*.'],f:(t,u,p)=>card(t,u,p,{art:A.bear,bg:'#4a1020'})},
{s:['whisper','Медведь чует добычу *издалека*.'],f:(t,u,p)=>sea(t,u,p,{time:'night',cam:[[960,640,1.2],[960,640,1.3]],hero:{x:-200,pose:'crouch',e:'shock',look:16},props:{ridges:1,nearBear:{x:mix(900,300,ease(p)),y:-10,s:.45,flip:1}}})},
{s:['big','Правило №2: храни еду *подальше* от дома.'],f:(t,u,p)=>card(t,u,p,{art:A.foodRule,title:'ПРАВИЛО №2',bg:'#123a6e'})},
{s:['shock','И НИКОГДА НЕ *БЕГИ*!'],f:(t,u,p)=>face(t,u,p,{e:'shout',shake:6,z:[1.15,1.15]})},
{s:['norm','Шуми и кажись *больше*, чем ты есть.'],f:(t,u,p)=>sea(t,u,p,{time:'night',cam:[[960,620,1.15],[960,620,1.2]],hero:{x:-160,pose:'arms',e:'shout',s:.85+.08*ease(u/.4)},props:{nearBear:{x:mix(260,900,ease((u-1)/3)),y:-10,s:.5}}})},

/* ===== PART 4: POLAR NIGHT ===== */
{s:['norm','Приходит *осень*…'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',sun:[1500,mix(560,820,ease(p))],cam:[[960,600,1],[960,600,1.05]],hero:{e:'flat',look:14}})},
{s:['whisper','…а за ней — *полярная ночь*.'],f:(t,u,p)=>sea(t,u,p,{time:'polar',aurora:0,moon:0,cam:[[960,640,1.1],[960,640,1.2]],tint:.25,hero:{e:'worry'}})},
{s:['big','Солнце не встаёт *месяцами*.'],f:(t,u,p)=>card(t,u,p,{art:A.months,bg:'#050a1c',snow:0,anim:(t,u)=>Q('.mo').forEach((m,i)=>m.setAttribute('opacity',ease((u-.2-i*.35)/.3)))})},
{s:['happy','Зато в небе загорается *северное сияние*!'],f:sea_({time:'polar',aurora:1,cam:[[960,640,1.2],[960,420,1.0]],hero:{e:'wow',lookY:-14,look:-6}})},
{s:['norm','Это частицы с *Солнца* светятся высоко в небе.'],f:(t,u,p)=>card(t,u,p,{art:A.particles,bg:'#050a1c',snow:0,rays:0,anim:(t)=>{let h='';for(let i=0;i<24;i++){const ph=(t*.35+i/24)%1;h+=`<circle cx="${560+ph*760}" cy="${600+Math.sin(i*2.3)*(160*(1-ph))-ph*120}" r="${9-ph*4}" opacity="${1-ph*.3}"/>`}$('parts').innerHTML=h}})},
{s:['whisper','Долгая темнота *давит* на голову.'],f:(t,u,p)=>inside(t,u,p,{e:'sad',pose:'sit',glow:.45,sitY:0})},
{s:['whisper','Хочется спать. Становится *грустно*.'],f:(t,u,p)=>face(t,u,p,{time:'polar',e:'sleepy',closed:.55+.3*Math.sin(u*1.5),z:[1.05,1.12]})},
{d:5,s:['norm','Помогает *режим*: вставать в одно время, двигаться, находить дела.'],f:(t,u,p)=>card(t,u,p,{bg:'#123a6e',list:['Подъём в одно время','Зарядка','Дела на каждый день'],listShow:1.1})},
{s:['happy','Двигайся — и станет *легче*!'],f:sea_({time:'polar',aurora:.6,cam:[[960,640,1.5],[960,640,1.6]],hero:{pose:'exercise',e:'happy'},props:{igloo:1}})},
{d:3.4,s:['shock','НОЧЬЮ ЛЁД *ТРЕСКАЕТСЯ*!'],f:(t,u,p)=>{const k=u-.8;sea(t,u,p,{time:'polar',aurora:.3,cam:[[960,700,1.6],[960,700,1.7]],shake:k>0?Math.exp(-k*3)*16:0,hero:{x:100,pose:k>0?'jump':'stand',e:k>0?'shock':'sleepy'},props:{igloo:1,crack2:k/.6,chips:k,chipsX:100}});$('flash').style.opacity=k>0?Math.max(0,.5-k*2.5):0}},
{s:['norm','Трещина прошла *прямо* рядом с домом!'],f:sea_({time:'polar',aurora:.3,cam:[[900,700,1.2],[900,700,1.3]],hero:{x:200,e:'shock',pose:'hug'},props:{igloo:1,crack2:1}})},
{s:['norm','Когда льдины сталкиваются, растут ледяные горы — *торосы*.'],f:(t,u,p)=>sea(t,u,p,{time:'night',cam:[[960,640,1.0],[960,640,1.1]],shake:u<2.5?3:0,hero:{x:-40,e:'wow'},props:{ridges:(u-.3)/2.2}})},
{s:['big','Держись от торосов *подальше*.'],f:(t,u,p)=>card(t,u,p,{art:A.ridgeRule,bg:'#4a1020'})},

/* ===== PART 5: YEARS ===== */
{s:['big','Проходит *полгода*.'],f:(t,u,p)=>card(t,u,p,{art:A.calendar,bg:'#0b2447'})},
{s:['norm','Ты умеешь ловить рыбу, добывать огонь и прятаться от ветра.'],f:sea_({time:'day',cam:[[880,620,1.1],[900,620,1.2]],hero:{x:40,e:'happy',pose:'stand'},props:{igloo:1,pot:1,iglooX:-200}})},
{s:['happy','Ты больше не *новичок*!'],f:(t,u,p)=>face(t,u,p,{time:'day',e:'happy',pose:'stand',z:[1.0,1.05]})},
{s:['norm','Но льдина всё это время *плывёт*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0],PP.pole[1]+60,1.0],[PP.pole[0]-40,PP.pole[1]+160,1.1]],prog:[.3,.5],progDur:3.4,flow:1,trail:1})},
{s:['norm','Почти весь лёд из центра Арктики…'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0],PP.pole[1],.8],[PP.pole[0],PP.pole[1]+80,.9]],prog:.5,flow:1,trail:1})},
{s:['norm','…рано или поздно выносит в *пролив Фрама*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.fram[0],PP.fram[1]-120,1.2],[PP.fram[0],PP.fram[1]-40,1.6]],prog:[.5,.66],progDur:3,flow:1,trail:1,label:'пролив Фрама'})},
{s:['norm','Между *Гренландией* и *Шпицбергеном*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[mix(PP.greenland[0],PP.svalbard[0],.5),PP.fram[1],1.1],[mix(PP.greenland[0],PP.svalbard[0],.5),PP.fram[1],1.25]],prog:.66,flow:1,trail:1})},
{s:['wow','А ведь люди *уже* жили на дрейфующих льдинах!'].map((x,i)=>i===0?'big':x),f:(t,u,p)=>sp1(t,u,p,{})},
{s:['big','1937 год. Станция *«Северный полюс-1»*.'],f:(t,u,p)=>sp1(t,u,p,{year:1,z0:1.15,z1:1.25})},
{s:['norm','Четыре полярника провели на льду *девять месяцев*.'],f:(t,u,p)=>sp1(t,u,p,{z0:1.4,z1:1.5})},
{s:['norm','И проплыли больше *двух тысяч* километров.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0]-80,PP.pole[1]+220,.95],[PP.pole[0]-120,PP.pole[1]+300,1.05]],pin:1,sp1:(u-.3)/3,label:'Дрейф «Северного полюса-1»',labelAt:.4})},
{s:['norm','Их сняли, когда льдина стала совсем *маленькой*.'],f:(t,u,p)=>sp1(t,u,p,{ship:1,small:1})},
{s:['whisper','Тебя ждёт *та же* проблема…'],f:(t,u,p)=>face(t,u,p,{e:'worry',look:-12,z:[1.0,1.1]})},

/* ===== PART 6: FINALE ===== */
{s:['norm','Льдину выносит на юг, в тёплые воды *Атлантики*.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.fram[0],PP.fram[1]+40,1.1],[PP.atlantic[0]+100,PP.atlantic[1]-200,1.2]],prog:[.66,.99],progDur:3.6,flow:1,trail:1})},
{s:['whisper','И она начинает *таять*.'],f:sea_({time:'warm',cam:[[960,700,1.6],[960,760,1.8]],hero:{e:'worry',lookY:12},props:{drips:1}})},
{s:['norm','Сначала она размером с *комнату*…'],f:sea_({time:'warm',floeScale:.62,cam:[[960,640,1.25],[960,660,1.35]],hero:{e:'worry'},props:{drips:1}})},
{s:['shock','…потом — с *КОВЁР*!'],f:(t,u,p)=>sea(t,u,p,{time:'warm',floeScale:mix(.62,.34,eOut(u/.5)),cam:[[960,660,1.4],[960,660,1.5]],shake:u<.6?6:0,hero:{e:'shock',pose:'hug'},props:{drips:1}})},
{s:['whisper','Год на одной льдине — это *предел*.'],f:(t,u,p)=>face(t,u,p,{time:'warm',e:'sad',z:[1.08,1.0]})},
{s:['norm','В тёплой воде льдина тает *очень быстро*.'],f:(t,u,p)=>card(t,u,p,{art:A.hourglass,bg:'#0b2447',anim:(t,u)=>{const k=ease(u/4);$('sandTop').setAttribute('transform',`translate(960 580) scale(${1-k*.8}) translate(-960 -580)`);$('sandBot').setAttribute('transform',`translate(960 860) scale(${.3+k*.7}) translate(-960 -860)`)}})},
{s:['happy','Но есть и *хорошая новость*!'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',floeScale:.34,cam:[[1300,620,1.1],[1500,600,1.4]],hero:{e:'wow',look:16},props:{farShip:{x:2200,y:690,s:.25}}})},
{s:['norm','В проливе Фрама ходят *научные* и *рыболовные* суда.'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.fram[0],PP.fram[1],1.4],[PP.fram[0],PP.fram[1],1.6]],prog:.85,ships:1,trail:1})},
{s:['big','Подай *сигнал*: светом, огнём, яркой одеждой!'],f:sea_({time:'dusk',floeScale:.34,cam:[[960,620,1.3],[960,620,1.4]],hero:{pose:'wave2',e:'shout',prop:'<g transform="translate(270 372) rotate(-30)"><rect x="-10" y="-60" width="20" height="60" fill="#8d6e3f"/><path d="M0 -60 q-24 -30 0 -70 q24 40 0 70z" fill="#ffb300"/></g>'},props:{farShip:{x:2000,y:700,s:.3}}})},
{s:['happy','Тебя *заметили*!'],f:(t,u,p)=>sea(t,u,p,{time:'dusk',floeScale:.34,cam:[[1100,620,1.0],[1200,600,1.1]],hero:{pose:'cheer',e:'happy'},props:{nearShip:{x:mix(2300,1650,eOut(p)),y:700,s:.8}}})},
{s:['happy','Ты *спасён*.'],f:(t,u,p)=>deck(t,u,p,{e:'happy',pose:'hug',armL:-40,armR:40})},
{s:['norm','Ты проплыл *тысячи* километров…'],f:(t,u,p)=>mapv(t,u,p,{cam:[[PP.pole[0],PP.pole[1]+120,.62],[PP.pole[0],PP.pole[1]+160,.72]],prog:.99,trail:1,flow:.4})},
{s:['norm','…пережил полярную ночь, встретил медведя и добыл воду изо льда.'],f:(t,u,p)=>card(t,u,p,{art:A.montage,bg:'#123a6e',anim:(t,u)=>Q('.mt').forEach((m,i)=>m.setAttribute('opacity',ease((u-.3-i*.6)/.3)))})},

/* ===== PART 7: SUMMARY ===== */
{s:['big','Итак, чтобы выжить на льдине, нужно:'],f:(t,u,p)=>card(t,u,p,{bg:'#0b2447',title:'ЧЕК-ЛИСТ ВЫЖИВАНИЯ',list:['Укрытие от ветра','Вода из старого льда','Еда из моря','Осторожность с медведями','Огонь без спичек','Терпение'],listN:0})},
{s:['norm','Укрытие от ветра. Вода из *старого льда*.'],f:(t,u,p)=>card(t,u,p,{bg:'#0b2447',list:['Укрытие от ветра','Вода из старого льда','Еда из моря','Осторожность с медведями','Огонь без спичек','Терпение'],listN:2,listShow:1.4})},
{s:['norm','Еда из моря. Осторожность с *медведями*.'],f:(t,u,p)=>card(t,u,p,{bg:'#0b2447',list:['Укрытие от ветра','Вода из старого льда','Еда из моря','Осторожность с медведями','Огонь без спичек','Терпение'],listN:4,listFrom:2,listShow:1.4})},
{s:['happy','Огонь без спичек. И *терпение*!'],f:(t,u,p)=>card(t,u,p,{bg:'#0b2447',list:['Укрытие от ветра','Вода из старого льда','Еда из моря','Осторожность с медведями','Огонь без спичек','Терпение'],listN:6,listFrom:4,listShow:.9,listShow:1})},
{s:['big','А ты бы выдержал хотя бы *месяц*?'],f:(t,u,p)=>face(t,u,p,{time:'dusk',e:'happy',brow:'angry',look:0,z:[1.0,1.08]})},
{s:['norm','Напиши в комментариях *3 вещи*, которые взял бы с собой.'],f:(t,u,p)=>card(t,u,p,{art:A.comments,bg:'#123a6e'})},
{s:['big','В следующей серии: что, если на год исчезнет *интернет*?'],f:(t,u,p)=>card(t,u,p,{art:A.wifiX,bg:'#2a0b3a',title:'СЛЕДУЮЩАЯ СЕРИЯ'})},
{d:4.6,s:['happy','*Подписывайся*, чтобы не пропустить!'],f:(t,u,p)=>{card(t,u,p,{art:A.end,bg:'#0b1433'});rig(pose('wave',t,u,{e:'happy'}));$('subBtn').setAttribute('transform',`translate(1370 590) scale(${1+.05*Math.sin(t*6)}) translate(-1370 -590)`)}},
];
// fix: fishing catch shot (fish jumps out of the hole)
SHOTS.forEach(s=>{if(s.s&&s.s[1]==='Хватит терпения — и *улов* твой!')s.f=(t,u,p)=>sea(t,u,p,{time:'dusk',cam:[[960,620,1.4],[960,600,1.5]],hero:{x:-40,pose:'sitPull',e:u>1.2?'happy':'determined',prop:'<path d="M270 372 Q300 420 330 476" fill="none" stroke="#ddd" stroke-width="3"/>'},props:{hole:1,fish:(u-1)/1.2}})});
