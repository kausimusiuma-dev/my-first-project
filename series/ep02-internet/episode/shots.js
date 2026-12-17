// Episode 2 «Тимур попал в мир без интернета». Shot: d (auto if omitted), s=[style,text] or [[a,b,style,text]..], v = voice-only text, P = part name, f = draw.
const RX='stroke="#111" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const X=(x,y,r,cls='bx')=>`<path class="${cls}" d="M${x-r} ${y-r} L${x+r} ${y+r} M${x+r} ${y-r} L${x-r} ${y+r}" fill="none" stroke="#e53935" stroke-width="30" stroke-linecap="round"/>`;
const T=(x,y,txt,sz=60,fill='#fff',id='')=>`<text ${id?`id="${id}"`:''} x="${x}" y="${y}" font-family="Rubik Mono One" font-size="${sz}" text-anchor="middle" fill="${fill}" stroke="#111" stroke-width="${sz/7}" paint-order="stroke">${txt}</text>`;
const cal=(txt,sz=120,top='#e53935')=>`<g ${RX}><rect x="660" y="280" width="600" height="580" rx="40" fill="#fff"/><rect x="660" y="280" width="600" height="150" rx="40" fill="${top}"/><circle cx="780" cy="280" r="20" fill="#333"/><circle cx="1140" cy="280" r="20" fill="#333"/></g>${T(960,700,txt,sz,'#111')}`;
const phoneBig=inner=>`<g ${RX}><rect x="770" y="210" width="380" height="680" rx="56" fill="#1d1d24"/><rect x="796" y="262" width="328" height="572" rx="14" fill="#eef3fb"/><rect x="910" y="230" width="100" height="14" rx="7" fill="#333"/></g><svg x="796" y="262" width="328" height="572" viewBox="0 0 328 572">${inner}</svg>`;
const bars=`<g stroke="#111" stroke-width="5">${[0,1,2,3].map(i=>`<rect x="${100+i*36}" y="${200-i*30}" width="24" height="${40+i*30}" rx="4" fill="#bbb"/>`).join('')}</g>`;
const A={
 timurWave:`<g id="tHero" transform="translate(1380 520) scale(1.05)"><use href="#timur"/></g>`,
 icons3:[[620,'#e53935','<path d="M-40 -60 L70 0 L-40 60z" fill="#fff"/>'],[960,'#43a047','<path d="M-70 -50 h140 q20 0 20 20 v70 q0 20-20 20 h-80 l-40 34 v-34 h-20 q-20 0-20-20 v-70 q0-20 20-20z" fill="#fff"/>'],[1300,'#1e88e5','<path d="M0 70 q-56-64-56-100 a56 56 0 1 1 112 0 q0 36-56 100z" fill="#fff"/><circle cy="-30" r="20" fill="#1e88e5"/>']]
  .map(([x,c,ic],i)=>`<g class="ic" transform="translate(${x} 560)"><circle r="150" fill="${c}" ${RX}/>${ic}</g>`).join('')+X(620,560,110)+X(960,560,110)+X(1300,560,110),
 counter:`<circle cx="960" cy="520" r="230" fill="#1e88e5" ${RX}/><path d="M800 420 q60-60 120-10 q40 40 10 90 q-50 40-90 10 q-40-40-40-90z M1000 600 q60-40 110 10 q30 50-20 90 q-60 20-80-30z M1010 360 q40-20 70 20 q-20 30-60 20z" fill="#43a047" stroke="#111" stroke-width="6"/>${T(960,880,'5,5 МЛРД',96,'#ffd23f','cnt')}`,
 people23:[600,960,1320].map((x,i)=>`<g transform="translate(${x-150} 330) scale(1.5)" style="--c:${i<2?['#e53935','#1e88e5'][i]:'#8a8f99'};--h:${i<2?'#3b2a1a':'#666'};--k:${i<2?'#f2c29a':'#b8bcc4'};--ph:${i<2?1:0}"><use href="#npc"/></g>`).join('')+T(960,330,'2 из 3',90,'#ffd23f'),
 seabed:`<rect x="-200" y="200" width="2400" height="900" fill="#0b3a6e"/><path d="M-200 820 q300-60 600 0 t600 0 t600 0 t600 0 V1100 H-200z" fill="#d9b26b" ${RX}/>
  <path id="sbC" d="M-200 812 q300-60 600 0 t600 0 t600 0 t600 0" fill="none" stroke="#111" stroke-width="30"/><path d="M-200 812 q300-60 600 0 t600 0 t600 0 t600 0" fill="none" stroke="#ffd23f" stroke-width="12"/>
  ${[0,1,2,3,4].map(i=>`<circle class="sp" r="14" fill="#fff" stroke="#ffd23f" stroke-width="6"/>`).join('')}
  ${[[500,420],[1300,520],[900,330]].map(([x,y],i)=>`<g class="sfish" data-x="${x}" data-y="${y}"><use href="#fish"/></g>`).join('')}`,
 sunStorm:`<g class="sunR" transform="translate(540 560)">${[...Array(12)].map((_,i)=>`<path d="M0 -250 L24 -210 L-24 -210z" transform="rotate(${i*30})" fill="#ffb300" stroke="#111" stroke-width="6"/>`).join('')}</g>
  <circle cx="540" cy="560" r="200" fill="#ff8f00" ${RX}/><circle cx="500" cy="520" r="40" fill="#ffb74d" stroke="none"/><circle cx="600" cy="620" r="26" fill="#ffb74d" stroke="none"/>
  ${[0,1,2,3].map(i=>`<path class="fl" d="M0 -120 q60 120 0 240" fill="none" stroke="#ffd23f" stroke-width="18" stroke-linecap="round"/>`).join('')}
  <circle cx="1480" cy="580" r="110" fill="#1e88e5" ${RX}/><path d="M1420 530 q40-30 80 0 q20 40-20 60 q-50 10-60-60z M1490 620 q30-10 50 20 q-20 30-50 10z" fill="#43a047" stroke="#111" stroke-width="5"/>`,
 telegraph:`<g ${RX}><rect x="700" y="300" width="36" height="600" fill="#8b5a2b"/><rect x="640" y="330" width="160" height="26" fill="#8b5a2b"/><rect x="1300" y="300" width="36" height="600" fill="#8b5a2b"/><rect x="1240" y="330" width="160" height="26" fill="#8b5a2b"/>
  <path d="M660 340 q300 80 620 0 M780 340 q300 80 620 0" fill="none" stroke-width="7"/></g>
  <g ${RX}><rect x="860" y="760" width="320" height="90" rx="12" fill="#6d4c41"/><path d="M900 760 l140 -50 l100 30" fill="none" stroke-width="12"/><circle cx="1040" cy="706" r="22" fill="#111"/></g>
  ${[[820,370],[980,395],[1140,380],[1300,350],[900,730]].map(([x,y])=>`<path class="spk" transform="translate(${x} ${y})" d="M0 -46 L12 -12 L46 0 L12 12 L0 46 L-12 12 L-46 0 L-12 -12z" fill="#ffd23f" stroke="#111" stroke-width="5"/>`).join('')}${T(1500,260,'1859',110,'#ffd23f')}`,
 apps6h:phoneBig(`<rect width="328" height="572" fill="#e3e8f0"/>${[[60,'#1877f2','<text x="54" y="76" font-family="Nunito" font-weight="900" font-size="80" text-anchor="middle" fill="#fff">f</text>'],[200,'#d62976','<rect x="24" y="24" width="60" height="60" rx="18" fill="none" stroke="#fff" stroke-width="9"/><circle cx="54" cy="54" r="15" fill="none" stroke="#fff" stroke-width="9"/>'],[340,'#25d366','<path d="M30 40 q8-16 20-6 l8 14 q4 8-4 14 q6 14 20 20 q6-8 14-4 l14 8 q10 12-6 20 q-40 10-66-66z" fill="#fff"/>']].map(([y,c,ic])=>`<g transform="translate(110 ${y-20})"><rect width="108" height="108" rx="26" fill="${c}" stroke="#111" stroke-width="5"/>${ic}<path class="bx" d="M0 0 L108 108 M108 0 L0 108" stroke="#e53935" stroke-width="14" stroke-linecap="round"/></g>`).join('')}`)
  +`<g transform="translate(1440 560)"><circle r="130" fill="#fff" ${RX}/><path d="M0 -90 V0 L60 40" fill="none" stroke="#111" stroke-width="14" stroke-linecap="round"/></g>${T(1440,790,'6 ЧАСОВ',56,'#ffd23f')}`,
 day1:cal('ДЕНЬ 1',96),
 month1:cal('1 МЕС',110),
 months6:cal('6 МЕС',110),
 noSig:phoneBig(`<rect width="328" height="572" fill="#dfe5ee"/><g transform="translate(0 80)">${bars}</g>${X(164,240,70)}<text x="164" y="420" font-family="Rubik Mono One" font-size="34" text-anchor="middle" fill="#111">НЕТ СЕТИ</text>`),
 mapLoad:phoneBig(`<rect width="328" height="572" fill="#cfd5dd"/><g stroke="#b7bec9" stroke-width="10">${[0,1,2,3,4].map(i=>`<line x1="0" y1="${i*130}" x2="328" y2="${i*130+60}"/><line x1="${i*90}" y1="0" x2="${i*90-40}" y2="572"/>`).join('')}</g><g id="spin" transform="translate(164 286)"><circle r="60" fill="none" stroke="#fff" stroke-width="18"/><path d="M0 -60 a60 60 0 0 1 60 60" fill="none" stroke="#1e88e5" stroke-width="18" stroke-linecap="round"/></g>`)
  +`<g transform="translate(1420 560)" ${RX}><path d="M-120 40 h240 l-20 -70 h-200z" fill="#fdd835"/><circle cx="-70" cy="50" r="30" fill="#333"/><circle cx="70" cy="50" r="30" fill="#333"/><rect x="-40" y="-60" width="80" height="34" rx="8" fill="#fff"/></g>${X(1420,560,140)}`,
 sat:`<circle cx="960" cy="1900" r="1100" fill="#1e88e5" ${RX}/><path d="M500 900 q200-60 360-20 q120 30 300-10" fill="none" stroke="#43a047" stroke-width="40"/>
  <g id="satG" transform="translate(960 330)" ${RX}><rect x="-60" y="-50" width="120" height="100" rx="14" fill="#cfd8dc"/><rect x="-300" y="-36" width="200" height="72" fill="#1565c0"/><rect x="100" y="-36" width="200" height="72" fill="#1565c0"/><path d="M-260 -36 v72 M-220 -36 v72 M-180 -36 v72 M-140 -36 v72 M140 -36 v72 M180 -36 v72 M220 -36 v72 M260 -36 v72" stroke-width="4"/><line x1="0" y1="50" x2="0" y2="90"/><circle cx="0" cy="96" r="12" fill="#fff"/></g>
  ${[0,1,2].map(i=>`<path class="beam" d="M960 440 L${760+i*200} 800" fill="none" stroke="#ffd23f" stroke-width="10" stroke-dasharray="24 22"/>`).join('')}
  <g transform="translate(960 800)"><circle r="28" fill="#1e88e5" stroke="#fff" stroke-width="10"/><circle id="gpsP" r="40" fill="none" stroke="#1e88e5" stroke-width="8"/></g>`,
 download:phoneBig(`<rect width="328" height="572" fill="#eef3fb"/><path id="dlA" d="M164 120 v150 M110 220 l54 54 l54 -54" fill="none" stroke="#1e88e5" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><rect x="44" y="360" width="240" height="34" rx="17" fill="#cfd5dd" stroke="#111" stroke-width="5"/><rect id="dlBar" x="44" y="360" width="10" height="34" rx="17" fill="#43a047" stroke="#111" stroke-width="5"/><text x="164" y="460" font-family="Rubik Mono One" font-size="30" text-anchor="middle" fill="#111">КАРТА</text>`)
  +`<g transform="translate(1440 600) rotate(6)" ${RX}><path d="M-170 -200 l110 30 l120 -30 l110 30 v400 l-110 -30 l-120 30 l-110 -30z" fill="#fff6d6"/><path d="M-60 -170 v400 M60 -200 v400" stroke-width="5"/><path d="M-140 40 q80-120 140-20 t120 -60" fill="none" stroke="#e53935" stroke-width="10" stroke-dasharray="20 14"/></g>`,
 terminal:`<g transform="translate(960 560)" ${RX}><rect x="-170" y="-260" width="340" height="520" rx="40" fill="#37474f"/><rect x="-130" y="-220" width="260" height="170" rx="12" fill="#cfe8ff"/>
  ${[0,1,2].map(r=>[0,1,2].map(c=>`<rect x="${-110+c*80}" y="${0+r*70}" width="60" height="50" rx="10" fill="#90a4ae"/>`).join('')).join('')}</g>
  <g id="bankCard" ${RX}><rect x="1180" y="300" width="300" height="190" rx="20" fill="#ffd23f"/><rect x="1180" y="350" width="300" height="34" fill="#111" stroke="none"/><rect x="1210" y="410" width="60" height="44" rx="6" fill="#c9a227"/></g>${X(960,420,70)}`,
 cash:`${[0,1,2,3].map(i=>`<g class="note"><g transform="translate(${760+i*30} ${460-i*40}) rotate(${-8+i*5})" ${RX}><rect width="420" height="210" rx="16" fill="#7cb87c"/><rect x="24" y="24" width="372" height="162" rx="10" fill="none" stroke="#3f7d3f" stroke-width="6"/><circle cx="210" cy="105" r="52" fill="#a6d6a6" stroke="#3f7d3f" stroke-width="6"/></g></g>`).join('')}
  ${[0,1,2].map(i=>`<g transform="translate(${720+i*90} ${800-i*6})" ${RX}><ellipse rx="60" ry="22" fill="#ffd23f"/></g>`).join('')}`,
 sms:phoneBig(`<rect width="328" height="572" fill="#eef3fb"/><path d="M30 120 h220 q20 0 20 20 v60 q0 20-20 20 h-170 l-30 24 v-24 h-20 q-20 0-20-20 v-60 q0-20 20-20z" fill="#43a047" stroke="#111" stroke-width="5"/><text x="140" y="186" font-family="Rubik Mono One" font-size="34" text-anchor="middle" fill="#fff">Я В ПОРЯДКЕ</text><path d="M80 300 h220 q20 0 20 20 v60 q0 20-20 20 h-220 q-20 0-20-20 v-60 q0-20 20-20z" fill="#fff" stroke="#111" stroke-width="5"/><text x="190" y="366" font-family="Rubik Mono One" font-size="34" text-anchor="middle" fill="#111">ПРИНЯТО</text>`),
 tower:`<g ${RX} fill="none"><path d="M960 260 L820 900 M960 260 L1100 900 M860 700 H1060 M890 540 H1030 M920 400 H1000 M860 700 L1030 540 M1060 700 L890 540 M890 540 L1000 400 M1030 540 L920 400"/></g><circle cx="960" cy="250" r="26" fill="#e53935" ${RX}/>
  ${[...Array(10)].map((_,i)=>`<path class="ov" d="M960 250 L${300+i*150} ${150+((i*97)%5)*70}" stroke="#e53935" stroke-width="6" stroke-dasharray="16 12"/>`).join('')}${T(1450,860,'ЗАНЯТО',70,'#e53935')}`,
 notebook:`<g transform="translate(960 570) rotate(-4)" ${RX}><rect x="-300" y="-300" width="600" height="600" rx="24" fill="#fff8e1"/>${[0,1,2,3,4,5].map(i=>`<line x1="-260" y1="${-200+i*80}" x2="260" y2="${-200+i*80}" stroke="#90caf9" stroke-width="4"/>`).join('')}<path d="M-300 -300 v600" stroke="#e53935" stroke-width="10"/></g>
  ${[['МАМА','8 777 ••• •• 12',-150],['ПАПА','8 701 ••• •• 45',-70],['ДРУГ','8 705 ••• •• 78',10]].map(([n,num,dy],i)=>`<g class="nl" transform="translate(0 ${dy}) rotate(-4 960 570)"><text x="700" y="600" font-family="Nunito" font-weight="900" font-size="46" fill="#1e3a6e">${n}:</text><text x="880" y="600" font-family="Nunito" font-weight="800" font-size="46" fill="#333">${num}</text></g>`).join('')}`,
 radioTower:`<g ${RX} fill="none"><path d="M960 300 L840 900 M960 300 L1080 900 M870 720 H1050 M900 560 H1020 M930 420 H990"/></g><circle cx="960" cy="290" r="26" fill="#ffd23f" ${RX}/>
  ${[1,2,3].map(i=>`<path class="rw" d="M${960-i*110} ${290-i*40} q${i*110} ${-i*90} ${i*220} 0" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>`).join('')}
  <g transform="translate(1440 760)" ${RX}><rect x="-120" y="-70" width="240" height="140" rx="20" fill="#c0392b"/><circle cx="-50" r="40" fill="#333"/><rect x="20" y="-24" width="80" height="26" rx="6" fill="#ffd23f"/></g>
  <g transform="translate(480 760)" ${RX}><rect x="-140" y="-100" width="280" height="180" rx="16" fill="#263238"/><rect x="-118" y="-80" width="236" height="140" rx="8" fill="#64b5f6"/></g>`,
 sources:[[560,'<rect x="-110" y="-70" width="220" height="140" rx="18" fill="#c0392b"/><circle cx="-45" r="38" fill="#333"/><rect x="15" y="-22" width="70" height="24" rx="6" fill="#ffd23f"/>'],[960,'<rect x="-130" y="-90" width="260" height="170" rx="14" fill="#263238"/><rect x="-108" y="-70" width="216" height="130" rx="8" fill="#64b5f6"/>'],[1360,'<rect x="-110" y="-120" width="220" height="240" fill="#fff"/><path d="M-80 -80 h160 M-80 -40 h160 M-80 0 h100 M-80 40 h160 M-80 80 h120" stroke-width="8"/>']]
  .map(([x,ic],i)=>`<g class="src" transform="translate(${x} 560)" ${RX}>${ic}<g class="ck" transform="translate(90 120)"><circle r="44" fill="#43a047"/><path d="M-20 0 l14 16 l28 -32" fill="none" stroke="#fff" stroke-width="12"/></g></g>`).join(''),
 laptopX:`<g transform="translate(700 560)" ${RX}><rect x="-200" y="-150" width="400" height="260" rx="18" fill="#37474f"/><rect x="-170" y="-122" width="340" height="200" rx="8" fill="#90caf9"/><path d="M-260 110 h520 l-30 50 h-460z" fill="#90a4ae"/></g>${X(700,520,90)}
  <g transform="translate(1260 580)" ${RX}><path d="M-150 -60 l150 -70 l150 70 v170 l-150 70 l-150 -70z" fill="#c8a165"/><path d="M-150 -60 l150 70 l150 -70 M0 10 v170" fill="none"/></g>${X(1260,580,90)}`,
 supply:`<g transform="translate(470 640)" ${RX}><rect x="-170" y="-130" width="220" height="150" fill="#fff"/><path d="M50 -80 h90 l50 60 v40 h-140z" fill="#e53935"/><circle cx="-110" cy="30" r="36" fill="#333"/><circle cx="130" cy="30" r="36" fill="#333"/></g>
  <g transform="translate(960 640)" ${RX}><path d="M-160 40 v-160 l160 -90 l160 90 v160z" fill="#b0bec5"/><rect x="-60" y="-50" width="120" height="90" fill="#78909c"/></g>
  <g transform="translate(1450 640)" ${RX}><rect x="-150" y="-150" width="300" height="190" fill="#e8a35c"/><rect x="-120" y="-200" width="240" height="60" rx="8" fill="#fff"/></g>
  <path d="M650 560 h120 M1150 560 h120" stroke="#fff" stroke-width="16" stroke-dasharray="26 18"/>
  <g transform="translate(960 300)" ${RX}><path d="M-120 40 q-60 0-60-50 q0-50 60-50 q20-60 90-50 q60-40 110 20 q70 0 70 60 q0 70-70 70z" fill="#e3f2fd"/></g>${X(960,300,80)}`,
 shelves:`<g ${RX}><rect x="560" y="260" width="800" height="640" rx="12" fill="#8d6e63"/>${[0,1,2].map(i=>`<rect x="580" y="${450+i*200}" width="760" height="22" fill="#5d4037"/>`).join('')}</g>
  ${[0,1,2].map(r=>[...Array(8)].map((_,c)=>`<rect class="prod" x="${600+c*92}" y="${330+r*200}" width="70" height="120" rx="8" fill="${['#e53935','#fdd835','#43a047','#1e88e5','#fb8c00','#8e24aa'][(r*3+c)%6]}" stroke="#111" stroke-width="5"/>`).join('')).join('')}`,
 papers:`${[0,1,2,3,4,5].map(i=>`<rect x="${740+i*6}" y="${640-i*26}" width="440" height="40" rx="4" fill="#fff" stroke="#111" stroke-width="5"/>`).join('')}
  <rect x="760" y="300" width="400" height="200" fill="#fff" stroke="#111" stroke-width="6"/><path d="M800 350 h300 M800 400 h260 M800 450 h200" stroke="#999" stroke-width="8"/>
  <g id="stamp" ${RX}><rect x="1020" y="220" width="200" height="90" rx="10" fill="#e53935"/><rect x="1090" y="120" width="60" height="100" rx="10" fill="#6d4c41"/></g><g id="stampMark" opacity="0">${T(1110,490,'ОДОБРЕНО',44,'#e53935')}</g>`,
 jobs:[[560,'<circle cx="-70" cy="40" r="56" fill="none" stroke-width="12"/><circle cx="80" cy="40" r="56" fill="none" stroke-width="12"/><path d="M-70 40 l50 -90 h90 l30 90 M-20 -50 l-10 -30 h-30 M60 -50 l10 -30" fill="none" stroke-width="10"/>'],[960,'<rect x="-120" y="-80" width="240" height="160" rx="14" fill="#fff"/><path d="M-120 -80 l120 90 l120 -90" fill="none"/>'],[1360,'<path d="M-90 80 l120 -120 q-20-60 30-80 l20 40 l40 -10 l10 -40 q60 10 40 80 l-120 120 q-30 30-70 0 q-30-30 0-60z" fill="#b0bec5"/>']]
  .map(([x,ic])=>`<g class="job" transform="translate(${x} 560)" ${RX}><circle r="170" fill="#ffd23f"/>${ic}</g>`).join(''),
 letter:`<path d="M300 800 q300-400 660-300 t660 -260" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="20 24" opacity=".6"/>
  <g id="env" ${RX}><rect x="-150" y="-100" width="300" height="200" rx="16" fill="#fff"/><path d="M-150 -100 l150 110 l150 -110" fill="none"/><circle cx="90" cy="50" r="28" fill="#e53935"/></g>`,
 wait:`<g transform="translate(620 560)" ${RX}><rect x="-170" y="-110" width="340" height="220" rx="16" fill="#fff"/><path d="M-170 -110 l170 120 l170 -120" fill="none"/></g>${cal('','0').replace(/x="660"/g,'x="1100"').replace(/cx="780"/,'cx="1220"').replace(/cx="1140"/,'cx="1580"')}${T(1400,700,'7 ДНЕЙ',84,'#111','wd')}`,
 plane:`<g id="planeG" ${RX}><path d="M-260 0 q0-40 60-40 h360 q80 0 110 40 q-30 40-110 40 h-360 q-60 0-60-40z" fill="#eceff1"/><path d="M-40 -30 l-80 -150 h70 l120 150z M-40 30 l-80 150 h70 l120 -150z" fill="#90a4ae"/><path d="M-240 -10 l-40 -90 h50 l50 70z" fill="#e53935"/>
  ${[0,1,2,3].map(i=>`<circle cx="${-150+i*70}" cy="-6" r="14" fill="#64b5f6" stroke-width="5"/>`).join('')}</g>
  ${[1,2,3].map(i=>`<path class="rw" d="M${960-i*90} ${790+i*30} q${i*90} ${-i*70} ${i*180} 0" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>`).join('')}<g transform="translate(960 880)" ${RX}><path d="M-30 60 L0 -40 L30 60" fill="none"/></g>`,
 brain:`<g transform="translate(860 560)" ${RX}><path d="M-200 40 q-60-120 40-200 q60-90 160-40 q100-60 170 30 q90 60 30 170 q20 120-110 130 q-80 60-160 0 q-140 20-130-90z" fill="#f8bbd0"/><path d="M-90 -110 q40 40 0 90 q-40 50 10 100 M60 -140 q-30 60 20 100 q50 40 0 110" fill="none" stroke="#d81b60" stroke-width="8"/></g>
  <g id="bell" transform="translate(1360 420)" ${RX}><path d="M-90 60 q20-20 20-80 q0-70 70-80 q70 10 70 80 q0 60 20 80z" fill="#ffd23f"/><circle cy="80" r="22" fill="#ffd23f"/><circle cx="70" cy="-90" r="40" fill="#e53935"/><text x="70" y="-74" font-family="Rubik Mono One" font-size="44" text-anchor="middle" fill="#fff" stroke="none">!</text></g>`,
 kit2:[[340,'наличные','<rect x="-110" y="-60" width="220" height="120" rx="12" fill="#7cb87c"/><circle r="34" fill="#a6d6a6" stroke="#3f7d3f" stroke-width="6"/>'],[650,'радио','<rect x="-110" y="-60" width="220" height="130" rx="18" fill="#c0392b"/><circle cx="-45" cy="5" r="36" fill="#333"/><rect x="15" y="-20" width="70" height="24" rx="6" fill="#ffd23f"/><line x1="60" y1="-60" x2="100" y2="-120"/>'],[960,'карта','<path d="M-120 -90 l80 20 l80 -20 l80 20 v170 l-80 -20 l-80 20 l-80 -20z" fill="#fff6d6"/><path d="M-90 30 q60-80 120-10 t80-30" fill="none" stroke="#e53935" stroke-width="8"/>'],[1270,'номера','<rect x="-90" y="-110" width="180" height="220" rx="12" fill="#fff8e1"/><path d="M-60 -60 h120 M-60 -10 h120 M-60 40 h90" stroke="#1e3a6e" stroke-width="8"/><path d="M-90 -110 v220" stroke="#e53935" stroke-width="8"/>'],[1580,'фонарик','<g transform="translate(50 0)"><rect x="-40" y="-30" width="140" height="70" rx="12" fill="#455a64"/><path d="M-40 -50 l-70 -20 v140 l70 -20z" fill="#ffd23f"/><path d="M-120 -40 l-100 -40 v160 l100 -40" fill="#fff59d" stroke="none" opacity=".7"/></g>']]
  .map(([x,n,ic])=>`<g class="k2" data-x="${x}" transform="translate(${x} 560)"><g ${RX}><circle r="140" fill="#fff" opacity=".12" stroke="none"/>${ic}</g><text y="230" font-family="Rubik Mono One" font-size="36" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">${n}</text></g>`).join(''),
 media:phoneBig(`<rect width="328" height="572" fill="#eef3fb"/>${[['♪','#8e24aa',90],['▶','#e53935',240],['📖','#1e88e5',390]].map(([ic,c,y])=>`<rect x="34" y="${y-60}" width="260" height="110" rx="20" fill="${c}" stroke="#111" stroke-width="5"/><text x="100" y="${y+18}" font-family="Nunito" font-weight="900" font-size="66" text-anchor="middle" fill="#fff">${ic}</text><path d="M200 ${y-6} l20 22 l40 -44" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/>`).join('')}`),
 notif:phoneBig(`<rect width="328" height="572" fill="#0b1433"/>${[0,1,2,3,4,5,6].map(i=>`<rect class="nt" x="20" y="${30+i*76}" width="288" height="62" rx="14" fill="#fff" stroke="#111" stroke-width="4"/><circle class="nt" cx="52" cy="${61+i*76}" r="18" fill="${['#e53935','#1877f2','#25d366','#d62976','#fdd835','#8e24aa','#43a047'][i]}"/>`).join('')}`)
  +`<g transform="translate(1180 300)"><circle r="110" fill="#e53935" ${RX}/></g>${T(1180,330,'0',64,'#fff','ncnt')}`,
 weekday:`<g ${RX}><rect x="420" y="330" width="1080" height="420" rx="30" fill="#fff"/><rect x="420" y="330" width="1080" height="110" rx="30" fill="#1e3a6e"/></g>
  ${['ПН','ВТ','СР','ЧТ','ПТ','СБ','ВС'].map((d,i)=>`<text x="${500+i*153}" y="405" font-family="Rubik Mono One" font-size="40" text-anchor="middle" fill="#fff">${d}</text><rect ${i===6?'id="sunDay"':''} x="${438+i*153}" y="470" width="124" height="240" rx="16" fill="${i===6?'#43a047':'#e3e8f0'}" stroke="#111" stroke-width="5"/>`).join('')}
  <g id="offIc" transform="translate(1418 590)"><g fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"><path d="M-40 -10 q40-36 80 0"/><path d="M-22 12 q22-20 44 0"/></g><path d="M-44 -44 L44 44" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>${T(960,270,'ДЕНЬ БЕЗ СЕТИ',64,'#7dff9a')}`,
 desert:`<circle cx="1500" cy="300" r="130" fill="#ffb300" ${RX}/><path d="M-200 760 q400-160 800-40 q400 120 800-80 q300-120 800 40 V1100 H-200z" fill="#f2c26b" ${RX}/><path d="M-200 900 q500-120 1000 0 t1200 -40 V1100 H-200z" fill="#e0a84e" ${RX}/>
  <g transform="translate(1600 760)" ${RX}><rect x="-30" y="-200" width="60" height="220" rx="30" fill="#43a047"/><path d="M-30 -100 h-50 v-70" fill="none" stroke="#43a047" stroke-width="40"/><path d="M30 -60 h50 v-80" fill="none" stroke="#43a047" stroke-width="40"/></g>
  <g id="dHero" transform="translate(700 380) scale(.95)"><use href="#timur"/></g>`,
 comments:`<g stroke="#111" stroke-width="8"><path d="M600 360 h560 q40 0 40 40 v220 q0 40-40 40 h-380 l-100 80 v-80 h-80 q-40 0-40-40 v-220 q0-40 40-40z" fill="#fff"/>
  <path d="M660 450 h420 M660 520 h300" stroke="#bbb" stroke-width="20" stroke-linecap="round"/></g>${T(1330,330,'?',160,'#ffd23f')}`,
 end:`<g id="endHero" transform="translate(620 330) scale(1.3)"><use href="#timur"/></g>
  <g id="subBtn"><rect x="1060" y="520" width="620" height="140" rx="70" fill="#e53935" stroke="#111" stroke-width="8"/><text x="1370" y="612" font-family="Rubik Mono One" font-size="50" text-anchor="middle" fill="#fff">ПОДПИСАТЬСЯ</text></g>`,
};
const anims={
 icons:(t,u)=>{Q('.ic').forEach((g,i)=>{const k=back((u-.15-i*.35)/.35);g.setAttribute('transform',`translate(${[620,960,1300][i]} 560) scale(${k})`)});anims.xs(1.3)(t,u)},
 xs:(d=.6)=>(t,u)=>Q('.bx').forEach((x,i)=>{x.style.strokeDasharray=420;x.style.strokeDashoffset=420*(1-eOut((u-d-i*.25)/.3))}),
 count:(t,u)=>{const v=5.5*eOut(u/2);$('cnt').textContent=v.toFixed(1).replace('.',',')+' МЛРД'},
 seabed:(t,u)=>{const c=$('sbC'),L=c.getTotalLength();Q('.sp').forEach((s,i)=>{const pt=c.getPointAtLength(((t*.18+i/5)%1)*L);s.setAttribute('cx',pt.x);s.setAttribute('cy',pt.y-2)});Q('.sfish').forEach((f,i)=>f.setAttribute('transform',`translate(${(+f.dataset.x+t*60*(i%2?-1:1)+2400)%2400-200} ${+f.dataset.y+Math.sin(t*2+i)*14}) scale(${i%2?-2.4:2.4} 2.4)`))},
 storm:(t,u)=>{Q('.sunR').forEach(g=>g.setAttribute('transform',`translate(540 560) rotate(${t*20}) scale(${1+.05*Math.sin(t*6)})`));Q('.fl').forEach((f,i)=>{const ph=(u*.6+i/4)%1;f.setAttribute('transform',`translate(${760+ph*560} 570) scale(${.6+ph*.8})`);f.setAttribute('opacity',ph<.9?1:0)})},
 sparks:(k=1)=>(t,u)=>Q('.spk').forEach((s,i)=>{const on=Math.sin(t*(14+i*3)+i)>.2-k*.5;s.setAttribute('opacity',on?1:0);s.setAttribute('transform',s.getAttribute('transform').replace(/ scale\([^)]*\)/,'')+` scale(${.7+.5*Math.abs(Math.sin(t*20+i))*k})`)}),
 spin:(t)=>$('spin').setAttribute('transform',`translate(164 286) rotate(${t*360})`),
 sat:(t,u)=>{$('satG').setAttribute('transform',`translate(960 330) rotate(${Math.sin(t)*4})`);Q('.beam').forEach(b=>b.style.strokeDashoffset=-t*80);$('gpsP').setAttribute('r',30+((t*40)%50));$('gpsP').setAttribute('opacity',1-((t*40)%50)/50)},
 dl:(t,u)=>{$('dlBar').setAttribute('width',10+230*eOut(u/2.2));$('dlA').setAttribute('transform',`translate(0 ${Math.sin(t*6)*10})`)},
 card:(t,u)=>{$('bankCard').setAttribute('transform',`translate(${-140*ease(u/.8)} ${60*ease(u/.8)}) rotate(${-12*ease(u/.8)} 1330 400)`);Q('.bx').forEach(x=>{x.style.strokeDasharray=420;x.style.strokeDashoffset=420*(1-eOut((u-1)/.3))})},
 notes:(t,u)=>Q('.note').forEach((n,i)=>{const k=eOut((u-.1-i*.18)/.4);n.setAttribute('opacity',lin((u-.1-i*.18)/.1));n.setAttribute('transform',`translate(0 ${(1-k)*-200})`)}),
 tower:(t,u)=>Q('.ov').forEach((l,i)=>{l.style.strokeDashoffset=-t*90;l.setAttribute('opacity',lin((u-i*.12)/.2))}),
 lines:(t,u)=>Q('.nl').forEach((g,i)=>g.setAttribute('opacity',lin((u-.3-i*.5)/.3))),
 waves:(t)=>Q('.rw').forEach((w,i)=>w.setAttribute('opacity',.25+.75*Math.max(0,Math.sin(t*5-i*1.2)))),
 checks:(t,u)=>Q('.src').forEach((g,i)=>{g.querySelector('.ck').setAttribute('transform',`translate(90 120) scale(${back((u-.4-i*.4)/.3)})`)}),
 shelves:(t,u)=>Q('.prod').forEach((pr,i)=>{const k=lin((u-.2-((i*7)%24)*.08)/.25);pr.setAttribute('opacity',1-k);pr.style.transform=`translateY(${-k*40}px)`}),
 stamp:(t,u)=>{const k=u<.8?0:u<1?ease((u-.8)/.2):1-ease((u-1.1)/.3)*.5;$('stamp').setAttribute('transform',`translate(0 ${k*200})`);$('stampMark').setAttribute('opacity',u>1?1:0)},
 jobs:(t,u)=>Q('.job').forEach((g,i)=>g.setAttribute('transform',`translate(${[560,960,1360][i]} 560) scale(${back((u-.2-i*.3)/.35)})`)),
 letter:(t,u)=>{const k=ease(u/3);const x=mix(300,1620,k),y=800-Math.sin(k*Math.PI)*380-k*120;$('env').setAttribute('transform',`translate(${x} ${y}) rotate(${Math.sin(t*4)*8})`)},
 wait:(t,u)=>{$('wd').textContent=Math.min(7,1+Math.floor(u*2))+(Math.min(7,1+Math.floor(u*2))>4?' ДНЕЙ':' ДНЯ')},
 plane:(t,u)=>{$('planeG').setAttribute('transform',`translate(${mix(560,1360,ease(u/3))} ${420+Math.sin(t*2)*16}) rotate(-4)`);Q('.rw').forEach((w,i)=>w.setAttribute('opacity',.25+.75*Math.max(0,Math.sin(t*5-i*1.2))))},
 bell:(t,u)=>$('bell').setAttribute('transform',`translate(1360 420) rotate(${Math.sin(t*30)*12*Math.max(0,Math.sin(t*2))})`),
 kit:(K)=>(t,u)=>Q('.k2').forEach((g,i)=>{const on=K<0?lin((u-.2-i*.3)/.2):(i===K?1:.35);const s=K<0?back((u-.2-i*.3)/.35):(i===K?1.25+.04*Math.sin(t*6):.85);g.setAttribute('opacity',on);g.setAttribute('transform',`translate(${g.dataset.x} 560) scale(${s})`)}),
 notif:(t,u)=>{const n=Math.round(9999*Math.pow(lin(u/2.2),2.2));$('ncnt').textContent=n>999?(n/1000).toFixed(1).replace('.',',')+'к':n;Q('.nt').forEach((r,i)=>r.setAttribute('opacity',lin((u-i*.15)/.1)))},
 week:(t,u)=>{$('sunDay').setAttribute('transform',`translate(1480 590) scale(${1+.06*Math.sin(t*5)}) translate(-1480 -590)`)},
};
const HOME={x:960,s:.85};
const SHOTS=[
/* ===== HOOK & INTRO ===== */
{P:'Вступление',s:[[0.1,1.8,'norm','Ты берёшь *телефон*…'],[1.8,3.6,'shock','А ИНТЕРНЕТА *НЕТ*!']],f:(t,u,p)=>{const H=window.VOICE?VOICE.hook-.05:1.8,k=u-H;
 room(t,u,p,{cam:[960,600,1.9+.25*ease(p)],shake:k>0?Math.exp(-k*3)*16:0,router:k>0?'off':'on',tv:k>0?'nosig':'off',hero:{...HOME,pose:'phone',e:k>0?'shock':'happy',scr:k>0?'#555':'#7fd0ff',squash:k>0&&k<.25?-.08*Math.sin(k/.25*Math.PI):0}});
 $('flash').style.opacity=k>0?Math.max(0,.6-k*3):0}},
{s:['big','И не будет *целый год*.'],f:(t,u,p)=>face2(t,u,p,{pose:'phone',e:'shock',scr:'#555',z:[1.0,1.12],shake:u<.4?6:0})},
{v:'Тимур попал в мир, где на целый год исчез интернет!',d:3.8,s:null,f:(t,u,p)=>{card2(t,u,p,{art:A.timurWave,bg:'#2a0b3a'});rig(pose('wave',t,u,{e:'happy',look:-10}));
 const a=back(u/.35);$('title1').style.opacity=lin(u/.15);$('title1').style.transform=`scale(${a}) rotate(${(1-lin(u/.35))*-8}deg)`;
 $('title2').style.opacity=ease((u-.5)/.4);$('title2').style.transform=`translateY(${(1-eOut((u-.5)/.5))*30}px)`;}},
{s:['norm','Ни видео. Ни *чатов*. Ни карт.'],f:(t,u,p)=>card2(t,u,p,{art:A.icons3,bg:'#0b1433',anim:anims.icons})},
{s:['whisper','Что станет с миром? И как *выжить* тебе?'],f:(t,u,p)=>street(t,u,p,{time:'dusk',cam:[[960,640,1.3],[1000,640,1.45]],npcs:[{x:1180,ph:1},{x:1320,ph:1,flip:1},{x:1460,b:'?'}],hero:{x:760,pose:'phoneUp',e:'worry'}})},
{s:['norm','Интернетом пользуются *5,5 миллиардов* человек.'],f:(t,u,p)=>card2(t,u,p,{art:A.counter,bg:'#0b2447',anim:anims.count})},
{s:['norm','Это *две трети* всех людей на Земле.'],f:(t,u,p)=>card2(t,u,p,{art:A.people23,bg:'#123a6e'})},
{s:['norm','А держится всё на *кабелях* на дне океана.'],f:(t,u,p)=>world(t,u,p,{cam:[[960,560,1.25],[960,560,1.0]],cables:lin(u/2.6),label:'Подводные кабели (схема)',labelAt:.4})},
{s:['big','Их больше *пятисот*!'],f:(t,u,p)=>world(t,u,p,{cam:[[960,540,1.0],[1050,480,1.35]],cables:1,flow:1})},
{s:['norm','Почти все данные между странами бегут *по ним*.'],f:(t,u,p)=>card2(t,u,p,{art:A.seabed,bg:'#06244a',rays:0,anim:anims.seabed})},
{s:['norm','Что может *отключить* всё сразу?'],f:(t,u,p)=>face2(t,u,p,{pose:'think',e:'worry'})},
{s:['norm','Например, сильная *буря на Солнце*.'],f:(t,u,p)=>card2(t,u,p,{art:A.sunStorm,bg:'#1a0b2e',anim:anims.storm})},
{s:['norm','В 1859 году такая буря ударила по *телеграфу*.'],f:(t,u,p)=>card2(t,u,p,{art:A.telegraph,bg:'#2b1a0b',anim:anims.sparks(.2)})},
{s:['shock','Провода *ИСКРИЛИ*!'],f:(t,u,p)=>card2(t,u,p,{art:A.telegraph,bg:'#4a1020',anim:anims.sparks(1)})},
{s:['norm','А в 2021-м Фейсбук, Инстаграм и Ватсап *упали* на шесть часов.'],f:(t,u,p)=>card2(t,u,p,{art:A.apps6h,bg:'#0b1433',anim:anims.xs(.8)})},
{s:['whisper','Всего шесть часов — а мир был *в шоке*.'],f:(t,u,p)=>street(t,u,p,{cam:[[1100,640,1.35],[1100,640,1.5]],npcs:[{x:880,ph:1,b:'?!'},{x:1030,ph:1},{x:1180,ph:1,flip:1,b:'…'},{x:1330,ph:1}],hero:false})},

/* ===== DAY ONE ===== */
{P:'Первый день',s:['big','*День первый.*'],f:(t,u,p)=>card2(t,u,p,{art:A.day1,bg:'#0b2447'})},
{s:['norm','По привычке ты открываешь *телефон*…'],f:(t,u,p)=>face2(t,u,p,{pose:'phone',e:'calm',z:[1.0,1.06]})},
{s:['big','Пусто. *Нет сети*.'],f:(t,u,p)=>card2(t,u,p,{art:A.noSig,bg:'#4a1020',anim:anims.xs(.4)})},
{s:['norm','Карта *не грузится*. Такси не вызвать.'],f:(t,u,p)=>card2(t,u,p,{art:A.mapLoad,bg:'#0b1433',anim:(t,u)=>{anims.spin(t);anims.xs(1.2)(t,u)}})},
{s:['happy','Но есть хорошая новость: *навигатор* работает!'],f:(t,u,p)=>card2(t,u,p,{art:A.sat,bg:'#061633',anim:anims.sat})},
{s:['norm','Спутникам интернет *не нужен*.'],f:(t,u,p)=>card2(t,u,p,{art:A.sat,bg:'#0b2447',anim:anims.sat,artS:1.08})},
{s:['norm','Только карту нужно было *скачать заранее*.'],f:(t,u,p)=>card2(t,u,p,{art:A.download,bg:'#123a6e',anim:anims.dl})},
{s:['norm','Ты идёшь в *магазин*…'],f:(t,u,p)=>street(t,u,p,{cam:[[700,620,1.15],[560,620,1.3]],hero:{x:1100,vx:-170,flip:1,pose:'walk',e:'calm'}})},
{s:['shock','КАРТОЙ ОПЛАТИТЬ *НЕЛЬЗЯ*!'],f:(t,u,p)=>card2(t,u,p,{art:A.terminal,bg:'#4a1020',anim:anims.card})},
{s:['norm','Терминалы тоже работают *через сеть*.'],f:(t,u,p)=>street(t,u,p,{cam:[[400,640,1.6],[380,620,1.8]],cash:1,cars:0,hero:{x:620,flip:1,pose:'stand',e:'worry'}})},
{s:['norm','Все бегут к *банкоматам*…'],f:(t,u,p)=>street(t,u,p,{cam:[[1000,620,1.15],[1060,620,1.25]],npcs:[{x:300,vx:220},{x:150,vx:250},{x:470,vx:200,flip:0},{x:1650,vx:-160,flip:1}],hero:{x:620,vx:150,pose:'walk',e:'worry'}})},
{s:['shock','…НО И ОНИ *НЕ РАБОТАЮТ*!'],f:(t,u,p)=>street(t,u,p,{cam:[1095,660,2.4],atm:'dead',shake:u<.4?8:0,cars:0,npcs:[{x:880,b:'!'},{x:1290,flip:1}],hero:false})},
{s:['big','Правило №1: держи дома *наличные*.'],f:(t,u,p)=>card2(t,u,p,{art:A.cash,bg:'#123a6e',title:'ПРАВИЛО №1',anim:anims.notes})},
{s:['norm','Звонки и СМС *иногда* ещё проходят…'],f:(t,u,p)=>card2(t,u,p,{art:A.sms,bg:'#0b2447'})},
{s:['norm','…но сеть *перегружена*: все звонят сразу.'],f:(t,u,p)=>card2(t,u,p,{art:A.tower,bg:'#1a0b2e',anim:anims.tower})},
{s:['norm','А ты помнишь *наизусть* хоть один номер?'],f:(t,u,p)=>face2(t,u,p,{pose:'think',e:'worry',look:14,lookY:-16})},
{s:['whisper','Вот и Тимур — *нет*.'],f:(t,u,p)=>face2(t,u,p,{e:'sad',sweat:1,z:[1.1,1.0]})},
{s:['big','Правило №2: запиши важные номера *на бумагу*.'],f:(t,u,p)=>card2(t,u,p,{art:A.notebook,bg:'#123a6e',title:'ПРАВИЛО №2',anim:anims.lines})},

/* ===== NEWS ===== */
{P:'Новости',s:['norm','Как узнать, что *происходит*?'],f:(t,u,p)=>room(t,u,p,{cam:[[960,560,1.2],[920,500,1.4]],tv:'static',hero:{...HOME,pose:'think',e:'worry'}})},
{s:['happy','*Телевизор* и *радио* работают!'],f:(t,u,p)=>room(t,u,p,{cam:[[920,420,1.6],[920,420,1.75]],tv:'news',hero:{...HOME,pose:'cheer',e:'happy'}})},
{s:['norm','Им интернет не нужен: сигнал летит *по воздуху*.'],f:(t,u,p)=>card2(t,u,p,{art:A.radioTower,bg:'#0b2447',anim:anims.waves})},
{s:['norm','Радио на батарейках станет *главным* источником новостей.'],f:(t,u,p)=>room(t,u,p,{cam:[[700,640,1.5],[640,640,1.65]],props:['radio'],hero:{x:720,y:830,s:.85,pose:'sit',e:'calm',look:-14}})},
{s:['whisper','Но будь осторожен: появятся *слухи*.'],f:(t,u,p)=>street(t,u,p,{time:'dusk',cam:[[900,640,1.4],[900,640,1.55]],npcs:[{x:620,b:'…'},{x:760,flip:1},{x:1040,b:'?!'},{x:1180,flip:1}],hero:{x:900,pose:'stand',e:'worry',look:-14}})},
{s:['big','Проверяй новости из *разных* источников.'],f:(t,u,p)=>card2(t,u,p,{art:A.sources,bg:'#123a6e',anim:anims.checks})},

/* ===== WORK & SHOPS ===== */
{P:'Работа и магазины',s:['norm','А что будет с *работой*?'],f:(t,u,p)=>face2(t,u,p,{pose:'think',e:'worry',z:[1.04,1.0]})},
{s:['norm','Удалёнка и онлайн-заказы *остановятся*.'],f:(t,u,p)=>card2(t,u,p,{art:A.laptopX,bg:'#0b1433',anim:anims.xs(.6)})},
{s:['norm','Магазины заказывают товары *через интернет*…'],f:(t,u,p)=>card2(t,u,p,{art:A.supply,bg:'#0b2447',anim:anims.xs(1.4)})},
{s:['shock','…и полки могут *ОПУСТЕТЬ*!'],f:(t,u,p)=>card2(t,u,p,{art:A.shelves,bg:'#4a1020',anim:anims.shelves})},
{s:['norm','Люди снова начнут работать *на бумаге*.'],f:(t,u,p)=>card2(t,u,p,{art:A.papers,bg:'#123a6e',anim:anims.stamp})},
{s:['happy','Зато будут нужны курьеры, почтальоны и *мастера*!'],f:(t,u,p)=>card2(t,u,p,{art:A.jobs,bg:'#0b2447',anim:anims.jobs})},
{s:['norm','Письма снова пойдут *по почте*.'],f:(t,u,p)=>card2(t,u,p,{art:A.letter,bg:'#123a6e',anim:anims.letter})},
{s:['whisper','Ответ ждёшь не минуту… а *неделю*.'],f:(t,u,p)=>card2(t,u,p,{art:A.wait,bg:'#0b1433',anim:anims.wait})},
{s:['norm','Самолёты *летают*: пилотам хватает радио.'],f:(t,u,p)=>card2(t,u,p,{art:A.plane,bg:'#1565c0',anim:anims.plane})},
{s:['norm','Но билет придётся покупать *в кассе*.'],f:(t,u,p)=>street(t,u,p,{cam:[[1400,640,1.3],[1460,640,1.4]],npcs:[{x:1700},{x:1580},{x:1460}],hero:{x:1330,pose:'stand',e:'flat',look:-10}})},

/* ===== MONTH ===== */
{P:'Месяц без сети',s:['big','Проходит *месяц*.'],f:(t,u,p)=>card2(t,u,p,{art:A.month1,bg:'#0b2447'})},
{s:['whisper','Самое трудное — это *скука*.'],f:(t,u,p)=>room(t,u,p,{cam:[[960,640,1.35],[960,660,1.5]],hero:{x:960,y:830,s:.85,pose:'phoneSit',e:'sad',scr:'#555'}})},
{s:['norm','Рука тянется к телефону *сто раз* в день.'],f:(t,u,p)=>{room(t,u,p,{cam:[960,620,1.7],hero:{x:960,y:830,s:.85,pose:(u%1)<.5?'phoneSit':'sit',e:'flat',scr:'#555'}});label('×'+Math.min(100,Math.floor(u*28)),1)}},
{s:['norm','Это *привычка*: мозг ждёт новых уведомлений.'],f:(t,u,p)=>card2(t,u,p,{art:A.brain,bg:'#2a0b3a',anim:anims.bell})},
{s:['happy','Но через пару недель становится *легче*!'],f:(t,u,p)=>face2(t,u,p,{e:'happy',z:[1.0,1.08]})},
{s:['norm','Тимур достаёт *книги*…'],f:(t,u,p)=>room(t,u,p,{cam:[[960,640,1.4],[960,660,1.55]],props:['books'],hero:{x:960,y:830,s:.85,pose:'read'}})},
{s:['norm','…*настольные игры*…'],f:(t,u,p)=>room(t,u,p,{cam:[[420,640,1.35],[460,640,1.45]],props:['game'],npcs:[{x:150,s:.7,c:'#8e24aa'},{x:640,s:.7,flip:1,c:'#43a047'}],hero:{x:420,y:960,s:.75,pose:'cheer',e:'happy'}})},
{s:['happy','…и зовёт друзей *во двор*!'],f:(t,u,p)=>street(t,u,p,{cam:[[960,620,1.1],[960,620,1.2]],cars:0,npcs:[{x:620,b:'ха'},{x:780},{x:1140,flip:1},{x:1300,flip:1,b:'!'}],hero:{x:960,pose:'cheer',e:'happy'}})},
{s:['norm','Без телефона перед сном многие засыпают *быстрее*.'],f:(t,u,p)=>room(t,u,p,{night:1,cam:[[960,660,1.5],[960,680,1.65]],hero:{x:960,y:830,s:.85,pose:'sleep'}})},
{s:['happy','Люди снова *разговаривают* друг с другом.'],f:(t,u,p)=>street(t,u,p,{time:'dusk',cam:[[960,620,1.2],[960,620,1.3]],cars:0,npcs:[{x:560,b:'…'},{x:700,flip:1},{x:1220,b:'ха'},{x:1360,flip:1,b:'!'}],hero:{x:960,pose:'stand',e:'happy'}})},

/* ===== KIT ===== */
{P:'Набор',s:['big','Что собрать на случай, если *сеть пропадёт*?'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',title:'НАБОР БЕЗ СЕТИ',anim:anims.kit(-1)})},
{s:['norm','*Наличные* — немного, но разными купюрами.'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',anim:anims.kit(0)})},
{s:['norm','Радио на *батарейках*.'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',anim:anims.kit(1)})},
{s:['norm','Бумажную *карту* своего города.'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',anim:anims.kit(2)})},
{s:['norm','Блокнот с *номерами* родных.'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',anim:anims.kit(3)})},
{s:['norm','Фонарик, пауэрбанк и *книги*.'],f:(t,u,p)=>card2(t,u,p,{art:A.kit2,bg:'#0b2447',anim:anims.kit(4)})},
{s:['whisper','И скачанные заранее *фильмы и музыку*.'],f:(t,u,p)=>card2(t,u,p,{art:A.media,bg:'#2a0b3a'})},

/* ===== HALF YEAR & RETURN ===== */
{P:'Возвращение',s:['big','Проходит *полгода*.'],f:(t,u,p)=>card2(t,u,p,{art:A.months6,bg:'#0b2447'})},
{s:['norm','Тимур знает каждую улицу *без карты*.'],f:(t,u,p)=>street(t,u,p,{cam:[[700,620,1.1],[1200,620,1.15],'lin'],hero:{x:400,vx:330,pose:'walk',e:'happy'}})},
{s:['norm','Пишет письма, слушает радио, *читает* по вечерам.'],f:(t,u,p)=>room(t,u,p,{night:1,lamp:1,cam:[[960,640,1.3],[960,640,1.4]],props:['radio','books'],hero:{x:960,y:830,s:.85,pose:'read'}})},
{s:['happy','И у него *куча* новых друзей!'],f:(t,u,p)=>street(t,u,p,{cam:[[960,620,1.1],[960,620,1.2]],cars:0,npcs:[{x:520},{x:680},{x:820},{x:1100,flip:1},{x:1240,flip:1},{x:1400,flip:1}],hero:{x:960,pose:'wave2',e:'happy'}})},
{s:[[0.1,1.8,'norm','А потом…'],[1.8,4.2,'shock','ИНТЕРНЕТ *ВОЗВРАЩАЕТСЯ*!']],f:(t,u,p)=>{const k=u-(window.VOICE?VOICE.k[71]-.05:1.8);room(t,u,p,{cam:[[960,560,1.3],[960,520,1.6]],shake:k>0?Math.exp(-k*3)*14:0,router:k>0?'on':'off',tv:k>0?'news':'off',hero:{...HOME,pose:k>0?'phone':'stand',e:k>0?'shock':'calm'}});$('flash').style.opacity=k>0?Math.max(0,.6-k*3):0}},
{s:['shock','ДЗЫНЬ! *9999* уведомлений!'],f:(t,u,p)=>card2(t,u,p,{art:A.notif,bg:'#4a1020',anim:anims.notif})},
{s:['norm','Все снова *утыкаются* в экраны.'],f:(t,u,p)=>street(t,u,p,{cam:[[960,640,1.2],[960,640,1.3]],npcs:[{x:520,ph:1},{x:680,ph:1},{x:820,ph:1},{x:1100,ph:1,flip:1},{x:1240,ph:1,flip:1},{x:1400,ph:1,flip:1}],hero:{x:960,pose:'stand',e:'flat',look:-14}})},
{s:['norm','А Тимур смотрит на телефон…'],f:(t,u,p)=>face2(t,u,p,{pose:'phone',e:'flat',z:[1.0,1.1]})},
{s:['happy','…и *выключает* его. На целый вечер!'],f:(t,u,p)=>face2(t,u,p,{pose:u<.8?'phone':'stand',scr:u<.6?'#7fd0ff':'#222',e:u<.8?'determined':'happy',z:[1.1,1.0]})},
{s:['big','Теперь у него *день без интернета* — раз в неделю.'],f:(t,u,p)=>card2(t,u,p,{art:A.weekday,bg:'#0b2447',anim:anims.week})},

/* ===== OUTRO ===== */
{P:'Итог',s:['big','Итак, чтобы пережить год без интернета:'],f:(t,u,p)=>card2(t,u,p,{bg:'#0b2447',title:'ЧЕК-ЛИСТ',list:['Наличные дома','Номера на бумаге','Радио на батарейках','Бумажная карта','Книги и игры','Живые друзья'],listN:0})},
{s:['norm','Наличные дома. Номера *на бумаге*.'],f:(t,u,p)=>card2(t,u,p,{bg:'#0b2447',list:['Наличные дома','Номера на бумаге','Радио на батарейках','Бумажная карта','Книги и игры','Живые друзья'],listN:2,listShow:1.2})},
{s:['norm','Радио на батарейках. Бумажная *карта*.'],f:(t,u,p)=>card2(t,u,p,{bg:'#0b2447',list:['Наличные дома','Номера на бумаге','Радио на батарейках','Бумажная карта','Книги и игры','Живые друзья'],listN:4,listFrom:2,listShow:1.2})},
{s:['happy','Книги, игры — и *живые друзья*!'],f:(t,u,p)=>card2(t,u,p,{bg:'#0b2447',list:['Наличные дома','Номера на бумаге','Радио на батарейках','Бумажная карта','Книги и игры','Живые друзья'],listN:6,listFrom:4,listShow:1.2})},
{s:['big','А ты бы прожил без интернета хотя бы *неделю*?'],f:(t,u,p)=>face2(t,u,p,{e:'happy',brow:'angry',z:[1.0,1.08]})},
{s:['norm','Напиши в комментариях, по чему *скучал бы* больше всего.'],f:(t,u,p)=>card2(t,u,p,{art:A.comments,bg:'#123a6e'})},
{s:['big','В следующей серии Тимур попадёт *в пустыню* без воды!'],f:(t,u,p)=>{card2(t,u,p,{art:A.desert,bg:'#ff9a3c',rays:0,title:'СЛЕДУЮЩАЯ СЕРИЯ'});rig(pose('stand',t,u,{e:'worry',sweat:1}))}},
{d:4.6,s:['happy','*Подписывайся*, чтобы не пропустить!'],f:(t,u,p)=>{card2(t,u,p,{art:A.end,bg:'#0b1433'});rig(pose('wave',t,u,{e:'happy'}));$('subBtn').setAttribute('transform',`translate(1370 590) scale(${1+.05*Math.sin(t*6)}) translate(-1370 -590)`)}},
];
