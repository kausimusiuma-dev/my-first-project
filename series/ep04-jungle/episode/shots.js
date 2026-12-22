// Episode 4 «Тимур попал в джунгли». Shot: d (auto if omitted), s=[style,text] or [[a,b,style,text]..], v = voice-only text, P = part name, f = draw.
const RX='stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const X=(x,y,r,cls='bx')=>`<path class="${cls}" d="M${x-r} ${y-r} L${x+r} ${y+r} M${x+r} ${y-r} L${x-r} ${y+r}" fill="none" stroke="#e53935" stroke-width="30" stroke-linecap="round"/>`;
const T=(x,y,txt,sz=60,fill='#fff',cls='')=>`<text ${cls?`class="${cls}"`:''} x="${x}" y="${y}" font-family="Rubik Mono One" font-size="${sz}" text-anchor="middle" fill="${fill}" stroke="#111" stroke-width="${sz/7}" paint-order="stroke">${txt}</text>`;
const TC=(x,y,to,suf='',sz=200,fill='#ffd23f',d=.1)=>`<text class="cnt" data-to="${to}" data-suf="${suf}" data-d="${d}" x="${x}" y="${y}" font-family="Rubik Mono One" font-size="${sz}" text-anchor="middle" fill="${fill}" stroke="#111" stroke-width="${sz/7}" paint-order="stroke">0</text>`;
const drop=(x,y,s=1,fill='#3aa0e0')=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -110 q80 100 80 150 a80 80 0 0 1 -160 0 q0 -50 80 -150z" fill="${fill}" ${RX}/>`;
const grass=`<path d="M-200 900 q300-40 600 0 t600 0 t600 0 t600 0 V1200 H-200z" fill="#2e7d32" ${RX}/>`;
const microbe=(x,y,c,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><g class="wob" data-a="14"><ellipse rx="60" ry="34" fill="${c}" ${RX}/><circle cx="-18" cy="-6" r="7" fill="#111"/><circle cx="14" cy="-6" r="7" fill="#111"/><path d="M-60 0 q-30 -20 -50 0 M60 0 q30 20 50 0 M-20 30 q-6 24 -20 30 M20 30 q6 24 20 30" fill="none" ${RX} stroke-width="6"/></g></g>`;
const berry=(x,y,c)=>`<circle cx="${x}" cy="${y}" r="44" fill="${c}" ${RX}/><circle cx="${x-14}" cy="${y-14}" r="10" fill="#fff" opacity=".7"/>`;
const A={
 timurWave:`<g id="tHero" transform="translate(1380 520) scale(1.05)"><use href="#timur"/></g>`,
 tall:`${grass}<g class="pop" data-d=".05"><g transform="translate(680 900)"><path d="M-46 0 L-30 -620 h60 L46 0z M-46 0 q-60 0 -90 20 M46 0 q60 0 90 20" fill="#8d6e3f" ${RX}/><g class="wob base" data-a="2"><path d="M-300 -600 a140 120 0 0 1 140 -170 a160 140 0 0 1 320 0 a140 120 0 0 1 140 170 q-300 70 -600 0z" fill="#43a047" ${RX}/></g></g></g>
  <g class="pop" data-d=".3"><g transform="translate(1160 900)"><rect x="-130" y="-790" width="260" height="790" fill="#90a4ae" ${RX}/>${[...Array(20)].map((_,i)=>`<rect x="-100" y="${-770+i*38}" width="60" height="22" fill="#fff59d" stroke="#111" stroke-width="3"/><rect x="40" y="${-770+i*38}" width="60" height="22" fill="#fff59d" stroke="#111" stroke-width="3"/>`).join('')}</g></g>
  ${TC(1560,560,20,'',230,'#ffd23f',.35)}${T(1560,700,'ЭТАЖЕЙ',70,'#fff')}`,
 sweat:`<g id="tHero" transform="translate(520 560) scale(1.05)"><use href="#timur"/></g>${[0,1,2].map(i=>`<g class="flo" data-a="${20+i*8}">${drop(1180+i*230,430+(i%2)*80,.9+i*.15,'#7fd0ff')}</g>`).join('')}
  <g class="flo" data-a="10"><path d="M1410 640 v140 m-50 -50 l50 50 l50 -50" fill="none" stroke="#e53935" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/></g>${T(1410,280,'ВОДА УХОДИТ',64,'#ffd23f')}`,
 microbes:`<g transform="translate(860 560)"><circle r="300" fill="#d8f1ff" ${RX} stroke-width="14"/><path d="M200 220 l200 200" stroke="#6d4c2a" stroke-width="60" stroke-linecap="round"/><path d="M200 220 l200 200" stroke="#111" stroke-width="8" fill="none"/></g>
  ${microbe(760,470,'#ef5350')}${microbe(960,560,'#ab47bc',1.2)}${microbe(780,680,'#66bb6a',.9)}${T(1500,420,'СЫРАЯ',80,'#fff')}${T(1500,540,'ВОДА',80,'#fff')}${X(1500,760,120)}`,
 mosq:`<g transform="translate(860 560) scale(2.2)"><g class="wob" data-a="6"><ellipse cx="-40" cy="-70" rx="90" ry="34" fill="#e3f2fd" opacity=".85" ${RX} stroke-width="4" transform="rotate(-25 -40 -70)"/><ellipse cx="40" cy="-70" rx="90" ry="34" fill="#e3f2fd" opacity=".85" ${RX} stroke-width="4" transform="rotate(25 40 -70)"/>
  <path d="M-30 0 l-80 70 M-10 10 l-50 90 M10 10 l50 90 M30 0 l80 70 M-20 -10 l-100 20 M20 -10 l100 20" fill="none" stroke="#111" stroke-width="5"/><ellipse cx="0" cy="0" rx="26" ry="70" fill="#5d4037" ${RX} stroke-width="5" transform="rotate(90)"/>
  <circle cx="-86" cy="0" r="26" fill="#5d4037" ${RX} stroke-width="5"/><path d="M-110 4 l-80 30" stroke="#111" stroke-width="6"/><circle cx="-94" cy="-8" r="7" fill="#e53935"/></g></g>${T(1480,500,'МАЛЯРИЯ',96,'#ff7043','shk')}${T(1480,640,'И ДРУГИЕ',56,'#fff')}${T(1480,730,'БОЛЕЗНИ',56,'#fff')}`,
 frog:`<rect x="-200" y="760" width="2400" height="500" fill="#2e7d32"/><g transform="translate(760 820) scale(4)"><g class="pul"><use href="#frog"/></g></g>${T(1450,480,'ЯРКИЙ =',80,'#fff')}${T(1450,640,'ЯД!',150,'#ffd23f','shk')}${T(1450,800,'НЕ ТРОГАЙ',60,'#fff')}`,
 berries:`<g class="pop" data-d=".05"><g transform="translate(0 0)">${berry(620,520,'#e53935')}${berry(700,580,'#c62828')}${berry(600,620,'#8e24aa')}${berry(690,460,'#e53935')}<path d="M650 400 q40 -60 100 -50" fill="none" ${RX}/></g></g>
  <g class="pop" data-d=".2"><g transform="translate(1160 700)"><rect x="-40" y="-120" width="80" height="140" rx="20" fill="#fff8e1" ${RX}/><path d="M-170 -110 q170 -200 340 0z" fill="#e53935" ${RX}/><circle cx="-60" cy="-150" r="18" fill="#fff"/><circle cx="40" cy="-170" r="14" fill="#fff"/><circle cx="90" cy="-130" r="12" fill="#fff"/></g></g>
  ${X(650,540,200)}${X(1160,620,200)}${T(960,230,'НЕЗНАКОМОЕ — НЕЛЬЗЯ',56,'#ffd23f')}`,
 ground:`${[0,1,2].map(i=>`<g class="pop" data-d="${.1+i*.25}"><g transform="translate(${480+i*480} 540)"><circle r="170" fill="${['#6d4c2a','#2e7d32','#1565c0'][i]}" ${RX}/>${[
   `${[-70,0,70].map(x=>`<g transform="translate(${x} 0)"><ellipse rx="16" ry="12" fill="#111"/><ellipse cx="22" rx="20" ry="14" fill="#111"/><circle cx="-22" r="11" fill="#111"/><path d="M0 0 l-10 26 M0 0 l10 26 M14 0 l0 28" stroke="#111" stroke-width="5"/></g>`).join('')}`,
   `<path d="M-120 40 q40 -80 80 0 t80 0 t80 0" fill="none" stroke="#111" stroke-width="40" stroke-linecap="round"/><path d="M-120 40 q40 -80 80 0 t80 0 t80 0" fill="none" stroke="#9ccc65" stroke-width="26" stroke-linecap="round"/><circle cx="130" cy="34" r="22" fill="#9ccc65" stroke="#111" stroke-width="6"/>`,
   `<path d="M-130 20 q30 -30 65 0 t65 0 t65 0 t65 0 M-130 80 q30 -30 65 0 t65 0 t65 0 t65 0" fill="none" stroke="#bbdefb" stroke-width="18" stroke-linecap="round"/>`][i]}</g></g>`).join('')}
  ${T(480,820,'МУРАВЬИ',52,'#fff')}${T(960,820,'ЗМЕИ',52,'#fff')}${T(1440,820,'ВОДА',52,'#fff')}`,
 feet:`<g transform="translate(700 560)"><g class="wob" data-a="5"><path d="M-70 -230 h120 v180 q0 24 26 24 h80 q50 0 50 56 v40 h-276z" fill="#7a4a2a" ${RX}/><path d="M-70 -200 h120" stroke="#5d3a1a" stroke-width="14"/></g></g>${[0,1,2].map(i=>`<g class="flo" data-a="18">${drop(560+i*140,820,.4,'#7fd0ff')}</g>`).join('')}
  ${T(1380,300,'МОКРЫЕ НОГИ',62,'#fff')}${T(1380,420,'= МОЗОЛИ',62,'#ff7043')}${T(1380,540,'И ГРИБОК',62,'#ff7043')}${T(1380,730,'СУШИ!',120,'#ffd23f','pul')}`,
 down:`<rect x="-200" y="0" width="2400" height="1200" fill="#2e7d32"/><path d="M200 -40 C500 260 300 520 760 640 S1400 760 1700 1120" fill="none" stroke="#111" stroke-width="150"/><path d="M200 -40 C500 260 300 520 760 640 S1400 760 1700 1120" fill="none" stroke="#4fc3f7" stroke-width="130"/>
  <path class="ray" d="M200 -40 C500 260 300 520 760 640 S1400 760 1700 1120" fill="none" stroke="#fff" stroke-width="14" stroke-dasharray="40 60" stroke-linecap="round"/>
  <g class="pop" data-d=".4"><g transform="translate(1540 760)"><rect x="-90" y="-80" width="180" height="120" fill="#ffcc80" ${RX}/><path d="M-120 -70 l120 -100 l120 100z" fill="#c62828" ${RX}/><rect x="-24" y="-20" width="48" height="60" fill="#6d4c2a" ${RX}/></g></g>
  ${T(1240,260,'ВНИЗ',110,'#ffd23f')}${T(1240,390,'ПО ТЕЧЕНИЮ',70,'#fff')}${T(1540,560,'ЛЮДИ',56,'#fff')}`,
 days11:`<g ${RX}><rect x="660" y="260" width="600" height="600" rx="40" fill="#fff"/><rect x="660" y="260" width="600" height="150" rx="40" fill="#43a047"/><circle cx="780" cy="260" r="20" fill="#333"/><circle cx="1140" cy="260" r="20" fill="#333"/></g>${TC(960,700,11,'',260,'#111')}${T(960,820,'ДНЕЙ',60,'#111')}${T(960,200,'1971',80,'#ffd23f')}`,
 piranha:`<rect x="-200" y="520" width="2400" height="700" fill="#2d6f73"/><path d="M-200 520 q300 -30 600 0 t600 0 t600 0 t600 0" fill="none" stroke="#111" stroke-width="8"/>
  <g transform="translate(700 760)"><g class="wob" data-a="8"><path d="M-160 0 q80 -140 230 -40 l90 -70 v220 l-90 -70 q-150 100 -230 -40z" fill="#90a4ae" ${RX}/><path d="M-160 0 q60 70 150 40 v-40z" fill="#e53935" ${RX}/><path d="M-150 6 l14 14 l12 -14 l14 14 l12 -14 l14 14" fill="none" stroke="#fff" stroke-width="6"/><circle cx="-80" cy="-40" r="14" fill="#111"/></g></g>
  <g transform="translate(1350 560) scale(1.6)"><g class="flo" data-a="8"><use href="#caiman"/></g></g>${T(960,250,'КАЙМАНЫ',90,'#ffd23f')}${T(960,370,'И ПИРАНЬИ',70,'#fff')}`,
 comments:`<g stroke="#111" stroke-width="8"><path d="M600 360 h560 q40 0 40 40 v220 q0 40-40 40 h-380 l-100 80 v-80 h-80 q-40 0-40-40 v-220 q0-40 40-40z" fill="#fff"/>
  <path d="M660 450 h420 M660 520 h300" stroke="#bbb" stroke-width="20" stroke-linecap="round"/></g><g class="pul">${T(1330,330,'?',160,'#ffd23f')}</g>`,
 mountains:`<rect x="-200" y="0" width="2400" height="1200" fill="#5b7fb8"/><path d="M-200 1000 L300 420 L600 760 L960 240 L1360 780 L1640 480 L2100 1000z" fill="#e3eaf5" ${RX}/>
  <path d="M960 240 L860 400 L920 380 L960 430 L1010 380 L1070 410z M300 420 L230 520 L300 500 L350 520z M1640 480 L1580 560 L1640 545 L1690 570z" fill="#fff" ${RX} stroke-width="5"/><rect x="-200" y="980" width="2400" height="300" fill="#fff" ${RX}/><g class="pul">${T(960,700,'?',260,'#ffd23f')}</g>`,
 end:`<g id="endHero" transform="translate(620 330) scale(1.3)"><use href="#timur"/></g>
  <g id="subBtn"><rect x="1060" y="520" width="620" height="140" rx="70" fill="#e53935" stroke="#111" stroke-width="8"/><text x="1370" y="612" font-family="Rubik Mono One" font-size="50" text-anchor="middle" fill="#fff">ПОДПИСАТЬСЯ</text></g>`,
};
const anims={
 xs:(t,u,at=.5)=>Q('.bx').forEach(x=>{const L=x.getTotalLength();x.style.strokeDasharray=L;x.style.strokeDashoffset=L*(1-eOut((u-at)/.3))}),
 ray:(t,u)=>Q('.ray').forEach(r=>{r.style.strokeDashoffset=-t*160}),
};
const LIST=['Остановись, не паникуй','Пей дождь или кипячёную','Защищайся от комаров','Не трогай ярких зверей','Спи над землёй','Иди вниз по течению'];
const G='#1f5a35'; // card green
const SHOTS=[
/* ===== HOOK ===== */
{P:'Вступление',s:[[0.1,1.8,'norm','Тимур открывает *глаза*…'],[1.8,3.6,'shock','А вокруг — сплошные *джунгли*!']],f:(t,u,p)=>{const H=window.VOICE?VOICE.hook-.05:1.8,k=u-H,kk=k>0?eOut(k/1.2):0;
 jungle(t,u,p,{cam:[960,mix(660,590,kk),mix(2.4,1.0,kk)],shake:k>0?Math.exp(-k*3)*14:0,leaves:k>0?1:0,props:{parrot:{x:-500-H*1300,vx:1300,y:330,s:.7}},hero:{x:960,pose:k>0?'scared':'sit',e:k>0?'shock':'sleepy',closed:k>0?0:(u<.7?1:0),sweat:1}});
 $('flash').style.opacity=k>0?Math.max(0,.5-k*3):0}},
{s:['big','Жарко, влажно, и *тысячи* звуков вокруг.'],f:(t,u,p)=>jungle(t,u,p,{cam:[[960,640,1.3],[960,540,.82]],props:{bfly:{x:700,vx:300,y:520},mos:{x:1450,y:600,r:90,s:.8,a:.8}},hero:{x:960,pose:'scared',e:'worry',look:Math.sin(u*2)*14,sweat:1}})},
{v:'Тимур попал в джунгли!',d:3.4,s:null,f:(t,u,p)=>{card4(t,u,p,{art:A.timurWave,bg:G});rig(pose('wave',t,u,{e:'happy',look:-10}));
 const a=back(u/.35);$('title1').style.opacity=lin(u/.15);$('title1').style.transform=`scale(${a}) rotate(${(1-lin(u/.35))*-8}deg)`;
 $('title2').style.opacity=ease((u-.5)/.4);$('title2').style.transform=`translateY(${(1-eOut((u-.5)/.5))*30}px)`;}},
/* ===== HOW ===== */
{P:'Как он сюда попал',s:['norm','Утром он шёл в поход с *гидом* по тропе.'],f:(t,u,p)=>{const hx=mix(560,1160,p);jungle(t,u,p,{trail:1,cam:[hx+200,600,1.05],props:{guide:{x:hx+340,vx:.001}},hero:{x:hx,pose:'walk',e:'happy'}})}},
{s:['happy','И вдруг — огромная синяя *бабочка*!'],f:(t,u,p)=>jungle(t,u,p,{trail:1,cam:[[900,560,1.5],[860,520,1.7]],props:{guide:{x:1500,vx:400},bfly:{x:760,y:430,s:1.3}},hero:{x:1000,pose:'lookUp',e:'wow'}})},
{s:['norm','Тимур побежал за ней… а когда обернулся — *тропы нет*.'],f:(t,u,p)=>{const r=p<.6,hx=mix(1250,560,ease(p/.6));jungle(t,u,p,{cam:[hx-80,600,mix(1.1,1.3,p)],props:{bfly:{x:hx-260-p*500,y:440,a:1-lin((p-.5)/.2)}},hero:{x:hx,pose:r?'run':'scared',flip:1,e:r?'happy':'worry',look:r?0:Math.sin(u*3)*16}})}},
{s:['whisper','Гид не слышит. Телефон — *нет сети*.'],f:(t,u,p)=>faceJ(t,u,p,{pose:'phone',scr:'#555',e:'worry',z:[1.0,1.12]})},
/* ===== WHERE ===== */
{P:'Где он',s:['norm','Это *Амазония* — самые большие джунгли на планете.'],f:(t,u,p)=>world(t,u,p,{cam:[[960,540,1.0],[600,560,2.3]],cables:0,pin:'amazon',label:'Амазония',labelAt:.5})},
{s:['big','Деревья тут — высотой *с 20-этажный дом*!'],f:(t,u,p)=>card4(t,u,p,{art:A.tall,bg:'#5b9bd5',rays:0,leaves:.6})},
{s:['norm','Внизу полумрак, и очень легко *ходить по кругу*.'],f:(t,u,p)=>{const hx=mix(1350,650,p);jungle(t,u,p,{time:'dusk',rays:.35,cam:[hx-120,600,1.0],hero:{x:hx,pose:'walk',flip:1,e:'worry'}})}},
{s:['shock','Правило первое: *СТОП!* Не беги куда глаза глядят.'],f:(t,u,p)=>jungle(t,u,p,{cam:[[960,640,1.7],[960,620,1.45]],shake:u<.4?10:0,hero:{x:960,pose:u<.35?'run':'stand',e:'determined'}})},
/* ===== WATER ===== */
{P:'Вода',s:['norm','В жаре и влажности тело быстро теряет *воду*.'],f:(t,u,p)=>{card4(t,u,p,{art:A.sweat,bg:'#14507a'});rig(pose('stand',t,u,{e:'worry',sweat:1,look:10}))}},
{s:['norm','Вот ручей! Но пить из него *сразу нельзя*.'],f:(t,u,p)=>jungle(t,u,p,{cam:[[960,640,1.0],[1000,700,1.3]],props:{river:{kind:'stream',flow:90}},hero:{x:mix(650,960,ease(p/.5)),pose:p<.5?'walk':'stand',e:p<.5?'happy':'worry'}})},
{s:['big','В сырой воде — *микробы и паразиты*.'],f:(t,u,p)=>card4(t,u,p,{art:A.microbes,bg:'#0b3a3a',anim:(t,u)=>anims.xs(t,u,.6)})},
{s:['happy','Лучшая вода тут — *дождь*! Он идёт почти каждый день.'],f:(t,u,p)=>jungle(t,u,p,{time:'rain',cam:[[960,600,1.2],[960,600,1.0]],hero:{x:960,pose:'cheer',e:'happy',lookY:-14}})},
{s:['norm','Тимур подставляет *большой лист* — вода сама течёт в бутылку.'],f:(t,u,p)=>jungle(t,u,p,{time:'rain',cam:[[1150,700,1.5],[1230,760,2.1]],props:{leafc:{x:1250,drops:1,water:mix(.1,.7,ease(p))}},hero:{x:980,pose:'point',e:'happy'}})},
{s:['norm','А воду из ручья можно *прокипятить* на костре.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[[960,700,1.4],[940,760,1.8]],props:{river:{kind:'stream',flow:80},fire:{x:940,pot:1}},hero:{x:680,pose:'sit',e:'happy'}})},
{s:['whisper','Пей понемногу, но *часто*.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[960,640,2.2],props:{fire:{x:1250}},hero:{x:960,pose:'drink4',e:'calm',lvl:.7}})},
/* ===== DANGERS ===== */
{P:'Опасные жители',s:['norm','Главная опасность джунглей — не ягуар, а… *комары*!'],f:(t,u,p)=>jungle(t,u,p,{cam:[[960,640,1.2],[960,640,1.6]],props:{mos:{x:960,y:640,s:1.5,r:mix(260,120,ease(p)),a:lin(u/1.2)}},hero:{x:960,pose:u<2?'stand':'swat',e:u<2?'worry':'shock'}})},
{s:['big','Они переносят *малярию* и другие болезни.'],f:(t,u,p)=>card4(t,u,p,{art:A.mosq,bg:'#3b1e3f'})},
{s:['norm','Закрой руки и ноги, а на кожу — немного *грязи*: так меньше укусов.'],f:(t,u,p)=>jungle(t,u,p,{cam:[960,640,1.6],props:{mos:{x:1180,y:560,r:120,s:1.4,a:.6}},hero:{x:960,pose:'smear',e:'determined'}})},
{s:['shock','Стоп! Яркая *лягушка*!'],f:(t,u,p)=>jungle(t,u,p,{cam:[[1050,820,1.6],[1130,860,2.4]],shake:u<.4?8:0,props:{frog:{x:1180,y:915,s:.9}},hero:{x:900,pose:'scared',e:'shock'}})},
{s:['big','Чем ярче окраска — тем она *ядовитее*. Не трогай!'],f:(t,u,p)=>card4(t,u,p,{art:A.frog,bg:'#0b2a4a'})},
{s:['norm','В листьях прячутся змеи. Тимур берёт *палку*…'],f:(t,u,p)=>jungle(t,u,p,{cam:[[960,640,1.3],[960,620,1.5]],hero:{x:960,pose:'tap',e:'determined'}})},
{s:['norm','…и стучит ею по земле *перед собой*. Змея уползёт сама.'],f:(t,u,p)=>jungle(t,u,p,{cam:[[1100,780,1.6],[1250,800,1.5]],props:{snake:{x:1150,vx:520,y:960,flip:1,len:420}},hero:{x:930,pose:'tap',e:'calm'}})},
{s:['whisper','И не суй руки туда, *куда не видишь*.'],f:(t,u,p)=>faceJ(t,u,p,{e:'worry',look:-14,z:[1.05,1.15]})},
{s:['norm','А ягуар? Он людей обычно *избегает*.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[[900,600,1.1],[800,560,1.3]],eyes:u<2.2?1:0,hero:{x:1250,pose:'stand',flip:1,e:'worry',look:-10}})},
/* ===== FOOD ===== */
{P:'Еда',s:['norm','Есть хочется… но незнакомые ягоды и грибы — *нельзя*!'],f:(t,u,p)=>card4(t,u,p,{art:A.berries,bg:'#3a1d0b',anim:(t,u)=>anims.xs(t,u,.55)})},
{s:['happy','А вот *бананы* узнать легко!'],f:(t,u,p)=>jungle(t,u,p,{cam:[[1100,620,1.2],[1150,560,1.35]],props:{banana:{x:1330,s:1.25}},hero:{x:930,pose:'point',e:'happy'}})},
/* ===== NIGHT ===== */
{P:'Ночлег',s:['norm','Темнеет тут *быстро* — в шесть вечера уже ночь.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',dark:mix(.1,.55,ease(p)),cam:[[960,600,1.2],[960,560,.95]],hero:{x:960,pose:'lookUp',e:'worry'}})},
{s:['shock','Спать на земле — *плохая идея*!'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[[960,760,1.6],[960,740,1.8]],shake:u<.4?8:0,props:{snake:{x:1500,vx:-200,y:975,len:360}},hero:{x:930,pose:'sit',e:u<.5?'sleepy':'shock'}})},
{s:['big','Там муравьи, змеи и *вода* после ливня.'],f:(t,u,p)=>card4(t,u,p,{art:A.ground,bg:'#2a1a0e'})},
{s:['norm','Тимур строит *помост* из веток — повыше над землёй.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[[1150,640,1.1],[1250,620,1.2]],props:{shelter:{x:1400,build:lin(u/2.4),roof:0}},hero:{x:980,pose:'build',e:'determined'}})},
{s:['norm','А сверху — крыша из *пальмовых листьев*.'],f:(t,u,p)=>jungle(t,u,p,{time:'dusk',cam:[[1350,560,1.3],[1350,600,1.1]],props:{shelter:{x:1400,build:1,roof:lin((u-.3)/1.4)}},hero:{x:980,pose:u>1.8?'cheer':'build',e:'happy'}})},
{s:['whisper','Ночью джунгли *шумят*… и в темноте горят глаза.'],f:(t,u,p)=>jungle(t,u,p,{time:'night',cam:[[1200,620,1.15],[1100,600,.95]],eyes:Math.min(4,1+Math.floor(u*1.6)),props:{shelter:{x:1400}},hero:{x:1360,y:715,pose:'sit',e:'worry',look:-12}})},
{s:['norm','Костёр *отпугивает* зверей и сушит *носки*.'],f:(t,u,p)=>jungle(t,u,p,{time:'night',cam:[[960,660,1.3],[900,700,1.5]],props:{shelter:{x:1450},fire:{x:950},socks:{x:640}},hero:{x:1180,pose:'sit',e:'happy'}})},
{s:['big','Мокрые ноги — это мозоли и *грибок*. Суши их каждую ночь!'],f:(t,u,p)=>card4(t,u,p,{art:A.feet,bg:'#1b2b4a'})},
/* ===== WHERE TO GO ===== */
{P:'Куда идти',s:['norm','Утром Тимур ищет *ручей*.'],f:(t,u,p)=>{const hx=mix(500,1050,p);jungle(t,u,p,{time:'morning',cam:[hx+150,630,1.15],props:{river:{kind:'stream'},parrot:{x:-300,vx:1100,y:260,s:.6}},hero:{x:hx,pose:'walkStick',e:'calm'}})}},
{s:['big','Главное правило: иди *вниз по течению*!'],f:(t,u,p)=>card4(t,u,p,{art:A.down,bg:'#1f5a35',anim:anims.ray,leaves:.5})},
{s:['norm','Ручей ведёт в реку, а у рек живут *люди*.'],f:(t,u,p)=>{const hx=mix(700,1300,p);jungle(t,u,p,{time:'morning',cam:[hx+180,610,1.0],props:{river:{flow:160}},hero:{x:hx,pose:'walkStick',e:'determined'}})}},
{s:['norm','В 1971 году девушка Юлиана так вышла из леса через *11 дней*.'],f:(t,u,p)=>card4(t,u,p,{art:A.days11,bg:G})},
{s:['shock','Река! Но в воду *не лезь*!'],f:(t,u,p)=>jungle(t,u,p,{cam:[[1000,700,1.2],[1100,740,1.5]],shake:u<.4?8:0,props:{river:{flow:160,muddy:1},caiman:{x:1500,vx:-80,y:835,s:1.4,a:lin((u-.6)/.5)}},hero:{x:820,pose:'scared',e:'shock'}})},
{s:['big','Там водятся *кайманы* и пираньи.'],f:(t,u,p)=>card4(t,u,p,{art:A.piranha,bg:'#123a3a',leaves:0})},
{s:['norm','Иди *вдоль берега*.'],f:(t,u,p)=>{const hx=mix(650,1150,p);jungle(t,u,p,{cam:[hx+160,640,1.1],props:{river:{flow:160,muddy:1},parrot:{x:2200,vx:-1100,y:300,s:.55,flip:1}},hero:{x:hx,pose:'walkStick',e:'determined'}})}},
/* ===== RESCUE ===== */
{P:'Спасение',s:['norm','Тимур выходит на *открытый берег*.'],f:(t,u,p)=>{const hx=mix(450,820,ease(p));jungle(t,u,p,{time:'morning',rays:1.4,front:0,cam:[[650,600,1.2],[960,560,.95]],props:{river:{flow:120}},hero:{x:hx,pose:p<.9?'walk':'stand',e:'happy'}})}},
{s:['norm','Кладёт в костёр *зелёные листья* — и поднимается густой *дым*.'],f:(t,u,p)=>jungle(t,u,p,{time:'morning',front:0,cam:[[960,700,1.4],[960,560,1.0]],props:{river:{flow:120},fire:{x:1060,smoke:lin(u/1.6)}},hero:{x:820,pose:'build',e:'determined'}})},
{s:['big','Белый дым видно *издалека*!'],f:(t,u,p)=>jungle(t,u,p,{time:'morning',front:0,cam:[[960,520,.9],[1000,300,.6]],props:{river:{flow:120},fire:{x:1060,smoke:1}},hero:{x:820,pose:'point',e:'determined',lookY:-14}})},
{s:['shock','Звук мотора! *Лодка*!'],f:(t,u,p)=>jungle(t,u,p,{time:'morning',front:0,cam:[[1000,600,1.0],[1200,640,1.05]],shake:u<.4?6:0,props:{river:{flow:120},fire:{x:1060,smoke:1},boat:{x:mix(2600,1750,eOut(p))}},hero:{x:820,pose:'arms',e:'wow'}})},
{s:['happy','Рыбаки замечают дым и *машут* Тимуру!'],f:(t,u,p)=>jungle(t,u,p,{time:'morning',front:0,cam:[[1300,640,1.25],[1200,640,1.1]],props:{river:{flow:120},fire:{x:1060,smoke:.7},boat:{x:1700}},hero:{x:820,pose:'wave2',e:'happy'}})},
{s:['happy','Тимур *спасён*! Ура!'],f:(t,u,p)=>{const bx=1500-u*160;jungle(t,u,p,{time:'morning',front:0,cam:[[1400,620,1.2],[1200,600,1.05]],props:{river:{flow:120},fire:{x:1060,smoke:.4},boat:{x:bx}},hero:{x:bx+10,y:812,s:.6,pose:'cheer',e:'happy'}})}},
/* ===== OUTRO ===== */
{P:'Итог',s:['big','Итак, чтобы выжить в джунглях:'],f:(t,u,p)=>card4(t,u,p,{bg:G,title:'ЧЕК-ЛИСТ',list:LIST,listN:0})},
{s:['norm','Остановись и не паникуй. Пей только *дождь или кипячёную*.'],f:(t,u,p)=>card4(t,u,p,{bg:G,list:LIST,listN:2,listShow:1.2})},
{s:['norm','Защищайся от комаров. Не трогай *ярких зверей*.'],f:(t,u,p)=>card4(t,u,p,{bg:G,list:LIST,listN:4,listFrom:2,listShow:1.2})},
{s:['happy','Спи над землёй — и иди *вниз по течению*!'],f:(t,u,p)=>card4(t,u,p,{bg:G,list:LIST,listN:6,listFrom:4,listShow:1.2})},
{s:['big','А ты бы смог провести в джунглях *хотя бы ночь*?'],f:(t,u,p)=>faceJ(t,u,p,{e:'happy',brow:'angry',z:[1.0,1.08]})},
{s:['norm','Напиши в комментариях, что бы ты *взял с собой*.'],f:(t,u,p)=>card4(t,u,p,{art:A.comments,bg:'#123a6e'})},
{s:['big','В следующей серии Тимур попадёт… *в горы*!'],f:(t,u,p)=>card4(t,u,p,{art:A.mountains,bg:'#5b7fb8',rays:0,title:'СЛЕДУЮЩАЯ СЕРИЯ',leaves:0})},
{d:4.6,s:['happy','*Подписывайся*, чтобы не пропустить!'],f:(t,u,p)=>{card4(t,u,p,{art:A.end,bg:'#0b1433'});rig(pose('wave',t,u,{e:'happy'}));$('subBtn').setAttribute('transform',`translate(1370 590) scale(${1+.05*Math.sin(t*6)}) translate(-1370 -590)`)}},
];
