// Episode 3 «Тимур попал в пустыню без воды». Shot: d (auto if omitted), s=[style,text] or [[a,b,style,text]..], v = voice-only text, P = part name, f = draw.
const RX='stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const X=(x,y,r,cls='bx')=>`<path class="${cls}" d="M${x-r} ${y-r} L${x+r} ${y+r} M${x+r} ${y-r} L${x-r} ${y+r}" fill="none" stroke="#e53935" stroke-width="30" stroke-linecap="round"/>`;
const T=(x,y,txt,sz=60,fill='#fff',id='')=>`<text ${id?`id="${id}"`:''} x="${x}" y="${y}" font-family="Rubik Mono One" font-size="${sz}" text-anchor="middle" fill="${fill}" stroke="#111" stroke-width="${sz/7}" paint-order="stroke">${txt}</text>`;
const cal=(txt,sz=120,top='#e53935')=>`<g ${RX}><rect x="660" y="280" width="600" height="580" rx="40" fill="#fff"/><rect x="660" y="280" width="600" height="150" rx="40" fill="${top}"/><circle cx="780" cy="280" r="20" fill="#333"/><circle cx="1140" cy="280" r="20" fill="#333"/></g>${T(960,700,txt,sz,'#111')}`;
const drop=(x,y,s=1,fill='#3aa0e0')=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 -110 q80 100 80 150 a80 80 0 0 1 -160 0 q0 -50 80 -150z" fill="${fill}" ${RX}/>`;
const thermo=(lvl,txt,col='#e53935')=>`<g ${RX}><rect x="900" y="230" width="120" height="600" rx="60" fill="#fff"/><circle cx="960" cy="860" r="90" fill="${col}"/></g>
 <rect x="930" y="${290+(1-lvl)*520}" width="60" height="${lvl*520+40}" rx="30" fill="${col}"/>${[0,1,2,3,4,5].map(i=>`<path d="M1020 ${300+i*90} h40" stroke="#111" stroke-width="7"/>`).join('')}${T(1380,600,txt,130,col==='#e53935'?'#ffd23f':'#9fdcff')}`;
const sand=`<path d="M-200 860 q400-80 800-10 q400 70 800-20 q300-60 800 20 V1200 H-200z" fill="#f2c26b" ${RX}/>`;
const A={
 timurWave:`<g id="tHero" transform="translate(1380 520) scale(1.05)"><use href="#timur"/></g>`,
 bottle:`${sand}<g transform="translate(960 560) rotate(-8)" ${RX}><rect x="-110" y="-240" width="220" height="460" rx="60" fill="#dff3ff"/><rect x="-100" y="10" width="200" height="200" rx="50" fill="#3aa0e0" stroke="none"/><rect x="-60" y="-300" width="120" height="80" rx="20" fill="#1e88e5"/><path d="M-110 10 h220" stroke-width="6"/></g>${T(1450,420,'0,5 Л',110,'#ffd23f')}`,
 hot70:`${thermo(.92,'+70°')}${sand}<g transform="translate(560 760)" ${RX}><path d="M-60 60 q-40-60 0-120 q10 40 40 40 q0-60 30-100 q60 60 40 140 q-10 40-50 40z" fill="#ff7a1a"/></g>${T(560,980,'ОЖОГ!',70,'#fff')}`,
 usa:`${T(960,240,'≈ 9 МЛН КМ²',100,'#ffd23f')}<g ${RX}><path d="M560 420 h360 l40 60 h300 l60 -40 h120 v220 l-80 80 l-60 120 h-140 l-80 -60 h-260 l-120 -80 l-80 -140z" fill="#43a047"/></g><path d="M520 380 h880 v520 h-880z" fill="none" stroke="#ffd23f" stroke-width="12" stroke-dasharray="30 20"/>${T(960,1000,'КАК США',70,'#fff')}`,
 aerial:`<rect x="-200" y="0" width="2400" height="1200" fill="#f2c26b"/>${[...Array(18)].map((_,i)=>`<path d="M${(i*263)%1900} ${80+(i*151)%900} q50 -14 100 0" fill="none" stroke="#c98d42" stroke-width="6"/>`).join('')}
  <g transform="translate(700 560)" ${RX}><rect x="-150" y="-90" width="300" height="180" rx="30" fill="#e53935"/><circle cx="-110" cy="-110" r="44" fill="#333"/><circle cx="110" cy="-110" r="44" fill="#333"/><circle cx="-110" cy="110" r="44" fill="#333"/><circle cx="110" cy="110" r="44" fill="#333"/><rect x="-50" y="-60" width="100" height="120" rx="20" fill="#222"/></g>
  <circle class="pulse" cx="700" cy="560" r="260" fill="none" stroke="#fff" stroke-width="10"/><circle cx="1300" cy="600" r="16" fill="#2f7de1" stroke="#111" stroke-width="5"/>${T(700,900,'ВИДНО',60,'#fff')}${T(1300,720,'?',70,'#fff')}`,
 tuareg:`${sand}<g transform="translate(960 300)" ${RX}><path d="M-120 140 q-40 300 -60 560 h360 q-20-260-60-560z" fill="#1e3a8a"/><path d="M-150 100 q150-80 300 0 l-30 80 q-120-40-240 0z" fill="#1e3a8a"/>
  <circle cx="0" cy="0" r="100" fill="#1e3a8a"/><rect x="-70" y="-20" width="140" height="50" rx="20" fill="#a86b45"/><ellipse cx="-30" cy="4" rx="9" ry="12" fill="#111" stroke="none"/><ellipse cx="30" cy="4" rx="9" ry="12" fill="#111" stroke="none"/></g>`,
 question:`${drop(960,560,2.6)}${T(960,640,'?',200,'#fff')}`,
 days:`${cal('2–3 ДНЯ',96)}${drop(1450,560,1.2,'#9fdcff')}${X(1450,560,110)}`,
 sweat:`<g transform="translate(700 600)" ${RX}><circle cx="0" cy="-220" r="110" fill="#f6c49a"/><path d="M-130 -90 q130-60 260 0 l20 360 h-300z" fill="#2f7de1"/></g>${[0,1,2,3,4].map(i=>`<g class="swd">${drop(560+i*70,400,.35,'#8fd3ff')}</g>`).join('')}${T(1350,560,'ДО 1 Л',110,'#ffd23f')}${T(1350,700,'В ЧАС',90,'#fff')}`,
 food:`<g transform="translate(960 560)" ${RX}><path d="M-260 60 q0-200 260-200 q260 0 260 200z" fill="#e8b061"/><rect x="-280" y="40" width="560" height="50" rx="20" fill="#43a047"/><rect x="-270" y="90" width="540" height="50" rx="20" fill="#e53935"/><path d="M-260 140 h520 q0 80-80 80 h-360 q-80 0-80-80z" fill="#e8b061"/></g>${X(960,560,240)}`,
 salt:`<g transform="translate(960 600)" ${RX}><path d="M-160 -220 h320 l-40 420 h-240z" fill="#fff59d"/><path d="M-160 -220 h320" stroke-width="10"/></g>${T(960,330,'СОЛЬ',90,'#fff')}${X(960,600,250)}`,
 cold:`${thermo(.25,'−30°','#1e88e5')}<g transform="translate(520 380)"><circle r="120" fill="#fff6d6" ${RX}/><circle cx="50" cy="-30" r="110" fill="#0b2447"/></g>`,
 mirage:`<rect x="-200" y="0" width="2400" height="760" fill="#ffd98a"/><path d="M-200 760 H2200 V1200 H-200z" fill="#f2c26b" stroke="#111" stroke-width="8"/>
  <rect x="980" y="700" width="900" height="70" fill="#7cc6ff" opacity=".8"/><g transform="translate(400 300)"><circle r="110" fill="#ffd23f" ${RX}/></g>
  <path class="ray" d="M480 380 Q1400 980 1500 720" fill="none" stroke="#fff" stroke-width="14" stroke-dasharray="30 20" stroke-linecap="round"/>
  <g transform="translate(1560 760) scale(.55)"><use href="#timur"/></g>${T(1400,640,'ГОРЯЧИЙ ВОЗДУХ',44,'#ff7a1a')}${T(1100,200,'«ОЗЕРО» = НЕБО',70,'#fff')}`,
 hump:`${sand}<g transform="translate(860 900) scale(1.5)"><use href="#camel"/></g><g transform="translate(860 400)"><circle r="100" fill="none" stroke="#ffd23f" stroke-width="14" stroke-dasharray="26 16"/></g>${T(1450,300,'ЖИР,',100,'#ffd23f')}${T(1450,430,'НЕ ВОДА',80,'#fff')}`,
 week:`${cal('7+ ДНЕЙ',100,'#d9a35f')}<g transform="translate(1500 760) scale(.6)"><use href="#camel"/></g>`,
 comments:`<g stroke="#111" stroke-width="8"><path d="M600 360 h560 q40 0 40 40 v220 q0 40-40 40 h-380 l-100 80 v-80 h-80 q-40 0-40-40 v-220 q0-40 40-40z" fill="#fff"/>
  <path d="M660 450 h420 M660 520 h300" stroke="#bbb" stroke-width="20" stroke-linecap="round"/></g>${T(1330,330,'?',160,'#ffd23f')}`,
 jungle:`<rect x="-200" y="0" width="2400" height="1200" fill="#1f6b3a"/>${[...Array(9)].map((_,i)=>`<g transform="translate(${-100+i*260} ${1150-(i%3)*40}) scale(${1.4+(i%2)*.4})"><use href="#palm"/></g>`).join('')}
  ${[...Array(14)].map((_,i)=>`<path d="M${(i*157)%2000} 0 q${20-(i%3)*20} 200 ${-10+(i%2)*30} ${300+(i*53)%300}" fill="none" stroke="#2e7d4f" stroke-width="14"/>`).join('')}${T(960,640,'?',260,'#ffd23f')}`,
 end:`<g id="endHero" transform="translate(620 330) scale(1.3)"><use href="#timur"/></g>
  <g id="subBtn"><rect x="1060" y="520" width="620" height="140" rx="70" fill="#e53935" stroke="#111" stroke-width="8"/><text x="1370" y="612" font-family="Rubik Mono One" font-size="50" text-anchor="middle" fill="#fff">ПОДПИСАТЬСЯ</text></g>`,
};
const anims={
 pulse:(t,u)=>Q('.pulse').forEach(c=>c.setAttribute('r',180+((t*160)%200))),
 sweat:(t,u)=>Q('.swd').forEach((g,i)=>g.setAttribute('transform',`translate(0 ${((t*260+i*90)%420)})`)),
 xs:(t,u,at=.5)=>Q('.bx').forEach(x=>{const L=x.getTotalLength();x.style.strokeDasharray=L;x.style.strokeDashoffset=L*(1-eOut((u-at)/.3))}),
 ray:(t,u)=>Q('.ray').forEach(r=>{r.style.strokeDashoffset=-t*120}),
};
const LIST=['Оставайся у транспорта','Днём — в тень','Закрой голову и кожу','Береги пот, пей понемногу','Не верь миражам','Подавай сигналы'];
const QX=1300; // quad position
const camp=(o={})=>({quad:{x:QX},...o});
const SHOTS=[
/* ===== HOOK ===== */
{P:'Вступление',s:[[0.1,1.8,'norm','Тимур открывает *глаза*…'],[1.8,3.6,'shock','А вокруг — ОДИН *ПЕСОК*!']],f:(t,u,p)=>{const H=window.VOICE?VOICE.hook-.05:1.8,k=u-H,kk=k>0?eOut(k/1.2):0;
 desert(t,u,p,{time:'hot',haze:1,cam:[960,mix(640,560,kk),mix(2.2,1.05,kk)],shake:k>0?Math.exp(-k*3)*14:0,hero:{x:960,pose:k>0?'stand':'sit',e:k>0?'shock':'sleepy',closed:k>0?0:(u<.7?1:0),sweat:1}});
 $('flash').style.opacity=k>0?Math.max(0,.5-k*3):0}},
{s:['big','Ни воды. Ни людей. Только *пустыня*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,heat:.6,cam:[[960,640,1.2],[960,520,.62]],hero:{x:960,pose:'stand',e:'worry',sweat:1,look:-12}})},
{v:'Тимур попал в пустыню без воды!',d:3.4,s:null,f:(t,u,p)=>{card2(t,u,p,{art:A.timurWave,bg:'#b4531a'});rig(pose('wave',t,u,{e:'happy',look:-10,scarf:0}));
 const a=back(u/.35);$('title1').style.opacity=lin(u/.15);$('title1').style.transform=`scale(${a}) rotate(${(1-lin(u/.35))*-8}deg)`;
 $('title2').style.opacity=ease((u-.5)/.4);$('title2').style.transform=`translateY(${(1-eOut((u-.5)/.5))*30}px)`;}},
/* ===== HOW ===== */
{P:'Как он сюда попал',s:['norm','Утром он поехал на экскурсию на *квадроцикле*.'],f:(t,u,p)=>desert(t,u,p,{time:'day',cam:[[900,600,1.1],[1200,600,1.1]],props:{quad:{x:500,vx:260}},hero:{x:540,vx:260,y:852,pose:'sit',e:'happy',look:14}})},
{s:['shock','Отстал от группы… и квадроцикл *заглох*!'],f:(t,u,p)=>{const k=eOut(u/.8);desert(t,u,p,{time:'hot',haze:1,cam:[1300,600,1.25],shake:u<.5?8:0,props:{quad:{x:1200+k*100,tilt:u<.5?Math.sin(u*40)*1.5:0}},hero:{x:1240+k*100,y:852,pose:'sit',e:u<.6?'worry':'shock'}})}},
{s:['whisper','Телефон? *Нет сети*.'],f:(t,u,p)=>faceD(t,u,p,{pose:'phone',scr:'#555',e:'worry',scarf:0,z:[1.0,1.12]})},
{s:['big','А воды — всего *пол-литра*.'],f:(t,u,p)=>card2(t,u,p,{art:A.bottle,bg:'#b4531a'})},
/* ===== HEAT ===== */
{P:'Жара',s:['norm','Сахара — самая большая *жаркая пустыня* на Земле.'],f:(t,u,p)=>world(t,u,p,{cam:[[960,540,1.0],[960,420,2.2]],cables:0,pin:'sahara',label:'Сахара',labelAt:.5})},
{s:['big','Она размером *почти с США*!'],f:(t,u,p)=>card2(t,u,p,{art:A.usa,bg:'#0b2447'})},
{s:['shock','Днём песок раскаляется до *+70*!'],f:(t,u,p)=>card2(t,u,p,{art:A.hot70,bg:'#7a1f0a'})},
{s:['norm','Даже в кроссовках жар *чувствуется*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,heat:1,cam:[[960,820,2.3],[960,780,2.0]],hero:{x:960,pose:'jump',e:'shock',sweat:1}})},
{s:['big','А тени — *почти нет*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,heat:.8,cam:[[960,560,.8],[960,560,.7]],sunS:1.3,props:camp(),hero:{x:900,pose:'stand',e:'worry',sweat:1}})},
/* ===== RULE 1 ===== */
{P:'Не уходи',s:['norm','Первая мысль — пойти *пешком*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,cam:[[1000,600,1.0],[760,600,1.0]],props:camp({steps:{x:QX-1500,n:Math.floor(lin(u/2)*12)}}),hero:{x:1100,vx:-160,pose:'walk',flip:1,e:'determined',sweat:1}})},
{s:['shock','СТОП! Это *главная ошибка*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[760,600,1.6],shake:u<.4?10:0,props:camp({steps:{x:QX-1500,n:6}}),hero:{x:760,pose:'stand',e:'shock',flip:1}})},
{s:['big','Правило номер один: оставайся у *транспорта*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[[1000,600,1.0],[1100,620,1.2]],props:camp(),hero:{x:960,pose:'point',e:'determined'}})},
{s:['norm','С воздуха квадроцикл видно *гораздо лучше*, чем человека.'],f:(t,u,p)=>card2(t,u,p,{art:A.aerial,bg:'#f2c26b',rays:0,anim:anims.pulse})},
{s:['happy','А группа уже ищет его по *маршруту*!'],f:(t,u,p)=>faceD(t,u,p,{e:'happy',scarf:0,z:[1.0,1.08]})},
/* ===== SHADE ===== */
{P:'Тень',s:['norm','Правило два: днём — *в тень*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,cam:[1100,600,1.15],props:camp({tarp:{x:QX,a:lin(u/1.5)}}),hero:{x:900,pose:'build',e:'determined',sweat:1}})},
{s:['happy','Тимур делает *навес* из накидки.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[[1150,620,1.1],[1200,660,1.35]],props:camp({tarp:{x:QX}}),hero:{x:1160,pose:'sit',e:'happy',y:930}})},
{s:['norm','В тени тело теряет *меньше пота*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1200,700,1.6],props:camp({tarp:{x:QX}}),hero:{x:1160,pose:'sit',e:'calm',y:930}})},
{s:['big','И не снимай одежду! Наоборот — *закройся*.'],f:(t,u,p)=>faceD(t,u,p,{e:'determined',scarf:u>.6?1:0,z:[1.12,1.0]})},
{s:['norm','Светлая ткань спасает от солнца и *бережёт влагу*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,cam:[[960,620,1.6],[960,600,1.3]],props:camp(),hero:{x:960,pose:'stand',e:'calm',scarf:1}})},
{s:['norm','Так одеваются кочевники Сахары — *туареги*.'],f:(t,u,p)=>card2(t,u,p,{art:A.tuareg,bg:'#b4531a'})},
/* ===== WATER ===== */
{P:'Вода',s:['big','Сколько можно прожить *без воды*?'],f:(t,u,p)=>card2(t,u,p,{art:A.question,bg:'#0b2447'})},
{s:['shock','В такой жаре — всего *два-три дня*!'],f:(t,u,p)=>card2(t,u,p,{art:A.days,bg:'#7a1f0a',anim:(t,u)=>anims.xs(t,u,.6)})},
{s:['norm','Под солнцем человек теряет до *литра пота в час*.'],f:(t,u,p)=>card2(t,u,p,{art:A.sweat,bg:'#123a6e',anim:anims.sweat})},
{s:['big','Правило три: береги *пот*, а не воду.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1200,660,1.5],props:camp({tarp:{x:QX}}),hero:{x:1160,pose:'bottle',e:'determined',scarf:1,lvl:.5}})},
{s:['norm','Пей понемногу, но *не терпи* до обморока.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1180,620,1.9],props:camp({tarp:{x:QX}}),hero:{x:1160,pose:'bottle',e:'happy',scarf:1,lvl:mix(.5,.35,ease(p))}})},
{s:['whisper','Говори меньше. Дыши *носом*.'],f:(t,u,p)=>faceD(t,u,p,{e:'flat',z:[1.05,1.15]})},
{s:['norm','И не ешь без воды: еда *забирает влагу*.'],f:(t,u,p)=>card2(t,u,p,{art:A.food,bg:'#3a1d0b',anim:(t,u)=>anims.xs(t,u,.5)})},
{s:['shock','А пить мочу — *нельзя*! В ней соль.'],f:(t,u,p)=>card2(t,u,p,{art:A.salt,bg:'#7a1f0a',anim:(t,u)=>anims.xs(t,u,.4)})},
/* ===== SOLAR STILL ===== */
{P:'Опреснитель',s:['norm','Вечером, когда жара спадает, Тимур *копает ямку*.'],f:(t,u,p)=>desert(t,u,p,{time:'dusk',cam:[900,700,1.4],props:camp({still:{x:700,a:lin(u/1.2)}}),hero:{x:930,pose:'dig',e:'determined',scarf:1}})},
{s:['norm','Ставит стаканчик, накрывает *плёнкой*, сверху — камешек.'],f:(t,u,p)=>desert(t,u,p,{time:'dusk',cam:[[700,900,2.4],[700,900,2.0]],props:camp({still:{x:700}}),hero:false})},
{s:['happy','Солнце греет песок, и влага *оседает каплями*…'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[700,920,2.6],props:camp({still:{x:700,drops:1,water:.2}}),hero:false})},
{s:['big','…и стекает *в стакан*!'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[700,960,3.2],props:camp({still:{x:700,drops:1,water:mix(.2,.9,ease(p))}}),hero:false})},
{s:['norm','Это мало — примерно *стакан в день*. Но лучше, чем ничего.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[820,760,1.4],props:camp({still:{x:700,water:.9}}),hero:{x:980,pose:'stand',e:'happy',scarf:1}})},
/* ===== NIGHT ===== */
{P:'Ночь',s:['shock','А ночью в пустыне — *холодно*!'],f:(t,u,p)=>desert(t,u,p,{time:'night',cam:[1000,640,1.3],props:camp(),hero:{x:960,pose:'shiver',e:'cold',scarf:1}})},
{s:['big','Температура падает на *20–30 градусов*.'],f:(t,u,p)=>card2(t,u,p,{art:A.cold,bg:'#0b1433'})},
{s:['norm','Зато ночью виден любой *огонёк*.'],f:(t,u,p)=>desert(t,u,p,{time:'night',cam:[[1000,600,1.2],[1000,520,.9]],props:camp({beam:{x:1012,y:620}}),hero:{x:960,pose:'torch',e:'determined',scarf:1}})},
{s:['happy','Фонарик телефона — это *сигнал*!'],f:(t,u,p)=>desert(t,u,p,{time:'night',cam:[1000,560,1.0],props:camp({beam:{x:1012,y:620}}),hero:{x:960,pose:'torch',e:'happy',scarf:1}})},
{s:['whisper','А утром… проверь *обувь*.'],f:(t,u,p)=>desert(t,u,p,{time:'dawn',cam:[1000,860,2.6],props:camp({scorp:{x:1120,y:960,s:1.2}}),hero:{x:960,pose:'stand',e:'worry',scarf:1}})},
{s:['shock','В ней любят прятаться *скорпионы*!'],f:(t,u,p)=>desert(t,u,p,{time:'dawn',cam:[1060,880,3.0],shake:u<.4?8:0,props:camp({scorp:{x:1120,vx:160,y:960,s:1.2}}),hero:{x:960,pose:'shake',e:'shock',scarf:1}})},
/* ===== MIRAGE ===== */
{P:'Мираж',s:['norm','День второй. Снова *жара*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,heat:.7,cam:[[960,560,.9],[1000,600,1.1]],props:camp({tarp:{x:QX}}),hero:{x:900,pose:'stand',e:'worry',scarf:1,sweat:1}})},
{s:['shock','И вдруг вдали — *озеро и пальмы*!'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,mirage:ease(u/.8),cam:[[1000,640,1.1],[1500,700,1.9]],props:camp(),hero:{x:860,pose:'point',e:'wow',scarf:1}})},
{s:['big','Бежать туда?! *НЕТ!*'],f:(t,u,p)=>faceD(t,u,p,{e:u<.5?'wow':'determined',shake:u>.5&&u<.9?6:0,z:[1.0,1.15]})},
{s:['norm','Это *мираж*. Горячий воздух у земли изгибает свет…'],f:(t,u,p)=>card2(t,u,p,{art:A.mirage,bg:'#ffd98a',rays:0,anim:anims.ray})},
{s:['norm','…и ты видишь отражение *неба*, похожее на воду.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,mirage:1,cam:[1500,700,2.2],props:camp(),hero:false})},
{s:['happy','Тимур остаётся на месте. *Умница!*'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1150,650,1.3],props:camp({tarp:{x:QX}}),hero:{x:1160,y:930,pose:'sit',e:'happy',scarf:1}})},
/* ===== CAMELS ===== */
{P:'Верблюды',s:['norm','Вдалеке проходит *караван* верблюдов.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',haze:1,cam:[[960,640,1.6],[1100,640,1.6]],props:camp({caravan:{x:400,vx:60,y:700}}),hero:{x:860,pose:'think',e:'calm',scarf:1}})},
{s:['big','Знаешь, что в горбу у верблюда? Не вода, а *жир*!'],f:(t,u,p)=>card2(t,u,p,{art:A.hump,bg:'#b4531a'})},
{s:['norm','Верблюд может не пить *больше недели*.'],f:(t,u,p)=>card2(t,u,p,{art:A.week,bg:'#0b2447'})},
{s:['whisper','Но караван слишком далеко…'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[960,560,.75],props:camp({caravan:{x:1500,vx:60,y:690,a:1-ease(p)}}),hero:{x:860,pose:'stand',e:'sad',scarf:1}})},
/* ===== RESCUE ===== */
{P:'Спасение',s:['norm','Тимур выкладывает из камней огромное *SOS*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[[960,700,1.0],[960,640,.85]],props:camp({sos:lin(u/2.6)}),hero:{x:330,pose:'build',e:'determined',scarf:1}})},
{s:['norm','А потом достаёт *зеркальце*.'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[600,600,1.5],props:camp({sos:1}),hero:{x:360,pose:'signal',e:'determined',scarf:1}})},
{s:['big','Солнечный зайчик видно за *десятки километров*!'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[[960,560,1.0],[1100,420,.8]],props:camp({sos:1,heli:{x:2300,y:120,s:.25,flip:1},glint:{x:435,y:500,to:[2200,90]}}),hero:{x:360,pose:'signal',e:'determined',scarf:1}})},
{s:['shock','Вертолёт! Его *заметили*!'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1000,520,.9],shake:u<.4?6:0,props:camp({sos:1,heli:{x:2100,vx:-520,y:150,vy:60,s:.55,flip:1}}),hero:{x:360,pose:'arms',e:'wow',scarf:1}})},
{s:['happy','Тимура спасли! *Ура!*'],f:(t,u,p)=>desert(t,u,p,{time:'hot',cam:[1000,560,1.0],props:camp({sos:1,heli:{x:1380,y:470,s:1.0,flip:1,tilt:0}}),hero:{x:360,pose:'cheer',e:'happy',scarf:1}})},
/* ===== OUTRO ===== */
{P:'Итог',s:['big','Итак, чтобы выжить в пустыне:'],f:(t,u,p)=>card2(t,u,p,{bg:'#7a3410',title:'ЧЕК-ЛИСТ',list:LIST,listN:0})},
{s:['norm','Оставайся у транспорта. Днём — *в тень*.'],f:(t,u,p)=>card2(t,u,p,{bg:'#7a3410',list:LIST,listN:2,listShow:1.2})},
{s:['norm','Закрой голову и кожу. Береги *пот*.'],f:(t,u,p)=>card2(t,u,p,{bg:'#7a3410',list:LIST,listN:4,listFrom:2,listShow:1.2})},
{s:['happy','Не верь миражам — и подавай *сигналы*!'],f:(t,u,p)=>card2(t,u,p,{bg:'#7a3410',list:LIST,listN:6,listFrom:4,listShow:1.2})},
{s:['big','А ты бы продержался в пустыне *хотя бы день*?'],f:(t,u,p)=>faceD(t,u,p,{e:'happy',brow:'angry',scarf:1,z:[1.0,1.08]})},
{s:['norm','Напиши в комментариях, что бы ты *взял с собой*.'],f:(t,u,p)=>card2(t,u,p,{art:A.comments,bg:'#123a6e'})},
{s:['big','В следующей серии Тимур попадёт… *в джунгли*!'],f:(t,u,p)=>{card2(t,u,p,{art:A.jungle,bg:'#1f6b3a',rays:0,title:'СЛЕДУЮЩАЯ СЕРИЯ'})}},
{d:4.6,s:['happy','*Подписывайся*, чтобы не пропустить!'],f:(t,u,p)=>{card2(t,u,p,{art:A.end,bg:'#0b1433'});rig(pose('wave',t,u,{e:'happy'}));$('subBtn').setAttribute('transform',`translate(1370 590) scale(${1+.05*Math.sin(t*6)}) translate(-1370 -590)`)}},
];
