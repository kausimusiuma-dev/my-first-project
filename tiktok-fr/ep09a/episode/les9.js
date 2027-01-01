// Episode 9 «Тимур заблудился в лесу»: forest scenes (SC.forest, SC.lost), grandma, rescuer, rescue dog.
const LES_DEFS=`<defs>
<linearGradient id="fDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0ff"/><stop offset="1" stop-color="#e6f6e0"/></linearGradient>
<linearGradient id="fDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a8a7a"/><stop offset="1" stop-color="#9ab89a"/></linearGradient>
<linearGradient id="fDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2a6a"/><stop offset=".6" stop-color="#b05a6a"/><stop offset="1" stop-color="#ffb070"/></linearGradient>
<linearGradient id="fNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#02060e"/><stop offset="1" stop-color="#0e2238"/></linearGradient>
<linearGradient id="fDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a7ac0"/><stop offset=".6" stop-color="#f0b0a0"/><stop offset="1" stop-color="#ffe0a0"/></linearGradient>
<linearGradient id="jacketP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e080c0"/><stop offset=".5" stop-color="#b04090"/><stop offset="1" stop-color="#601848"/></linearGradient>
<linearGradient id="hatV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a070e0"/><stop offset="1" stop-color="#5a2a9a"/></linearGradient>
<radialGradient id="torch" cx="0" cy=".5" r="1"><stop offset="0" stop-color="#fff6c0" stop-opacity=".7"/><stop offset="1" stop-color="#fff6c0" stop-opacity="0"/></radialGradient>
</defs>`;
// Grandma: violet beret, pink jacket, round glasses
const grandmaBust=(mood='happy',blink=1)=>recol(timurBust(mood,'#ffd0a0',-1,blink,'<g fill="none" stroke="#3a2a1a" stroke-width="7"><circle cx="-62" cy="-30" r="38"/><circle cx="62" cy="-30" r="38"/><path d="M-24 -30 h48"/></g>'),[['url(#hat)','url(#hatV)'],['url(#cuff)','url(#hatV)'],['url(#jacket)','url(#jacketP)'],['#c4510e','#5a2a9a'],['#a33f08','#3a1a6a'],['#5a1f04','#2a1050'],['url(#pom)','#e0d0f0'],['#0b1a4a','#4a1030'],['#1a3fa8','#7a1a5a']]);
// rescue dog (sitting/sniffing)
const dog=(x,y,s=1,sniff=0)=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="0" rx="110" ry="60" fill="#c8883a" stroke="#4a2a0a" stroke-width="7"/>
 <g transform="translate(${100} ${-40+sniff*50}) rotate(${sniff*30})"><ellipse rx="56" ry="46" fill="#c8883a" stroke="#4a2a0a" stroke-width="7"/><ellipse cx="50" cy="12" rx="30" ry="22" fill="#e8b070" stroke="#4a2a0a" stroke-width="6"/><circle cx="76" cy="6" r="10" fill="#111"/><circle cx="14" cy="-12" r="8" fill="#111"/><path d="M-30 -30 Q-60 10 -30 40" fill="#7a4a1a" stroke="#4a2a0a" stroke-width="6"/></g>
 <rect x="-90" y="40" width="26" height="60" rx="10" fill="#c8883a" stroke="#4a2a0a" stroke-width="6"/><rect x="60" y="40" width="26" height="60" rx="10" fill="#c8883a" stroke="#4a2a0a" stroke-width="6"/>
 <path d="M-110 -10 Q-170 -60 -150 -90" stroke="#c8883a" stroke-width="18" fill="none" stroke-linecap="round"/>
 <rect x="-60" y="-50" width="120" height="40" rx="8" fill="#ff6a10" stroke="#5a2000" stroke-width="5"/>${T(0,-22,'СПАС',26,'#fff','middle',0)}</g>`;
const fir=(x,y,s,c,snow=0)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-14" y="-40" width="28" height="140" fill="#4a2e1a"/><path d="M0 -320 L-90 -150 L-55 -150 L-120 -20 L120 -20 L55 -150 L90 -150Z" fill="${c}" stroke="#0a2a1a" stroke-width="6"/></g>`;
const birch=(x,y,s,leaf)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-16" y="-300" width="32" height="400" fill="#f4f4ee" stroke="#3a3a3a" stroke-width="5"/>${[-240,-170,-90,-20,50].map(yy=>`<path d="M-16 ${yy} h14 M4 ${yy+30} h12" stroke="#222" stroke-width="7"/>`).join('')}<circle cx="0" cy="-320" r="110" fill="${leaf}" stroke="#7a4a0a" stroke-width="6"/><circle cx="-80" cy="-250" r="70" fill="${leaf}" stroke="#7a4a0a" stroke-width="6"/><circle cx="80" cy="-260" r="74" fill="${leaf}" stroke="#7a4a0a" stroke-width="6"/></g>`;
const mush=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-12" y="-10" width="24" height="40" rx="8" fill="#f4e6c8" stroke="#6a4a2a" stroke-width="5"/><path d="M-46 -6 Q0 -60 46 -6Z" fill="#8a4a1a" stroke="#3a1a0a" stroke-width="5"/></g>`;
const basketG=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-70 0 Q0 -110 70 0" stroke="#7a4a1a" stroke-width="12" fill="none"/><path d="M-90 0 H90 L72 80 H-72Z" fill="#c8883a" stroke="#5a3010" stroke-width="6"/>${mush(-30,-6,.7)}${mush(25,-10,.8)}</g>`;
// layered forest; tone: day|deep|dusk|night|dawn; off = horizontal pan
const woods=(tone,off=0,u=0)=>{const sky={day:'fDay',deep:'fDeep',dusk:'fDusk',night:'fNight',dawn:'fDawn'}[tone];
 const C={day:[['#7fb08a','#e0b040'],['#4f8a5e','#e09030'],['#2a6a40','#d07020']],deep:[['#3f6a5a','#a08030'],['#2a5040','#906020'],['#163a2a','#804a10']],dusk:[['#3a3a5a','#6a4a4a'],['#2a2a44','#5a3a3a'],['#1a1a30','#4a2a2a']],night:[['#0e1a2a','#1a1a20'],['#0a1420','#141418'],['#060c16','#0e0e12']],dawn:[['#7a8aa0','#c0a070'],['#4a6a70','#b08050'],['#2a4a48','#a06a30']]}[tone];
 let s=`<rect width="${W}" height="${H}" fill="url(#${sky})"/>`;
 if(tone==='night') s+=Array.from({length:40},(_,i)=>`<circle cx="${(i*197)%1280}" cy="${(i*71)%260}" r="${1.5+(i%3)}" fill="#fff" opacity="${.4+.5*Math.abs(Math.sin(u*2+i))}"/>`).join('')+`<circle cx="1050" cy="110" r="46" fill="#f6f0d0"/>`;
 for(let row=0;row<3;row++){const sc=.55+row*.33,y=330+row*115;
  for(let i=-2;i<11;i++){const x=((i*190+row*95+off*(.5+row*.5))%1900+1900)%1900-250;s+=(i+row)%3===0?birch(x,y,sc*.9,C[row][1]):fir(x,y,sc,C[row][0])}}
 const g={day:'#6a8a3a',deep:'#3a5a2a',dusk:'#3a3a2a',night:'#0a120c',dawn:'#5a6a3a'}[tone];
 return s+`<path d="M0 560 Q640 530 1280 560 V720 H0Z" fill="${g}"/>`+(tone==='day'||tone==='deep'?Array.from({length:18},(_,i)=>`<ellipse cx="${(i*151)%1280}" cy="${590+(i*37)%110}" rx="22" ry="8" fill="${['#e0a030','#c06020','#d0b040'][i%3]}" opacity=".85"/>`).join(''):'');};
const qmarks=(u,pts)=>pts.map(([x,y],i)=>pop(u,.3+i*.4,T(x,y+Math.sin(u*3+i)*8,'?',110,'#ffd23f','middle',12),x,y-40)).join('');
const torch=(x,y,a,len=700)=>`<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0 L${len} -140 L${len} 140Z" fill="url(#torch)"/><rect x="-30" y="-14" width="40" height="28" rx="6" fill="#2a2d38"/></g>`;
const waves=(u,x,y,col='#ffd23f',n=3)=>Array.from({length:n},(_,k)=>{const q=(u*1.3+k/n)%1;return `<path d="M${x+q*260} ${y-60-q*90} a${60+q*120} ${60+q*120} 0 0 1 0 ${120+q*180}" stroke="${col}" stroke-width="9" fill="none" opacity="${(1-q).toFixed(2)}"/>`}).join('');
const whistleG=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s}) rotate(-12)"><rect x="-70" y="-26" width="120" height="52" rx="20" fill="#ff3b30" stroke="#5a0a0a" stroke-width="6"/><circle cx="40" cy="0" r="34" fill="#ff3b30" stroke="#5a0a0a" stroke-width="6"/><circle cx="-40" cy="-4" r="8" fill="#111"/><path d="M60 -20 q40 -40 70 -10" stroke="#ffd23f" stroke-width="6" fill="none"/></g>`;
const hatAlone=(x,y,s=1,rot=0)=>`<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})"><path d="M-150 40 Q-160 -150 0 -160 Q160 -150 150 40Z" fill="#ff7a1a" stroke="#5a2000" stroke-width="9"/>${[-100,-60,-20,20,60,100].map(d=>`<path d="M${d} -130 Q${d*1.1} -40 ${d*1.05} 30" stroke="#e05a00" stroke-width="6" fill="none"/>`).join('')}<rect x="-170" y="10" width="340" height="70" rx="26" fill="#ff8a2a" stroke="#5a2000" stroke-width="9"/><circle cy="-180" r="52" fill="#ffd23f" stroke="#7a5a00" stroke-width="8"/></g>`;
const branchBed=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${Array.from({length:9},(_,i)=>`<g transform="translate(${-200+i*50} ${(i%2)*10}) rotate(${-20+i*5})"><path d="M0 0 L160 -10" stroke="#4a2e1a" stroke-width="8"/>${Array.from({length:7},(_,k)=>`<path d="M${k*22} -4 l14 -22 M${k*22} -4 l14 18" stroke="#1f5a3a" stroke-width="8" stroke-linecap="round"/>`).join('')}</g>`).join('')}</g>`;
SC.forest=(u,p,o)=>{let s=LES_DEFS;
 if(o.lost){const pan=Math.sin(u*1.6)*300;s+=woods('deep',pan,u)+`<g transform="${u<2?shake(u,2):''}">${smallB(timurBust,u,640,500,.5,'scared')}</g>`+qmarks(u,[[300,190],[980,170],[640,110]]);return s}
 if(o.run){const k=(u*.45)%1;s+=woods('deep',-u*500,u)+`<g transform="translate(0 ${Math.abs(Math.sin(u*10))*-20})">${smallB(timurBust,u,mix(300,980,k),500,.42,'scared',Math.sin(u*10)*6)}</g>`+stampX(u,1.2,1050,250,.7)+pop(u,1.3,T(1050,420,'НЕ БЕГИ!',60,'#ff3b30'),1050,400);return s}
 if(o.hat){s+=woods('dusk',0,u)+`<path d="M200 260 Q640 220 1100 280" stroke="#4a2e1a" stroke-width="26" fill="none" stroke-linecap="round"/>`+`<g transform="translate(640 ${300+Math.sin(u*2)*6})"><path d="M0 -40 V0" stroke="#4a2e1a" stroke-width="8"/>${hatAlone(0,120,.8,Math.sin(u*2)*6)}</g>`+`<circle cx="640" cy="400" r="${220+20*Math.sin(u*4)}" fill="#ffd23f" opacity=".12"/>`+pop(u,.6,T(640,120,'ВИДНО ИЗДАЛЕКА!',70,'#ffd23f'),640,100);return s}
 if(o.bed){s+=woods('night',0,u)+branchBed(640,590,1.4)+smallB(timurBust,u,640,470,.42,'think')+breath(u,690,470,1,.4);return s}
 if(o.night){s+=woods('night',0,u)+[[260,250],[1000,300]].map(([x,y],i)=>{const bl=Math.sin(u*2+i*2)>.9?.1:1;return `<g transform="translate(${x} ${y})"><ellipse cx="-16" rx="12" ry="${12*bl}" fill="#ffd23f"/><ellipse cx="16" rx="12" ry="${12*bl}" fill="#ffd23f"/></g>`}).join('')+branchBed(640,600,1.2)+smallB(timurBust,u,640,490,.4,'scared')+pop(u,1,T(260,200,'УХ-УХ',44,'#9fd3ff'),260,190);return s}
 if(o.search){const tone=o.dog?'dawn':'night';s+=woods(tone,-u*40,u);
  if(o.dog){s+=dog(mix(200,560,ease(u/3)),520,.8,Math.abs(Math.sin(u*4)))+smallB(rescuerBust,u,mix(-60,300,ease(u/3)),480,.38,'think')+Array.from({length:6},(_,i)=>`<ellipse cx="${640+i*90}" cy="${640-i*6}" rx="14" ry="8" fill="#3a2a1a" opacity=".5"/>`).join('')}
  else s+=[[160,'#ff6a10'],[640,'#ff6a10'],[1120,'#ff6a10']].map(([x],i)=>torch(x,420,-30+i*30+Math.sin(u*1.5+i)*10,600)).join('')+[160,640,1120].map((x,i)=>smallB(i===1?grandmaBust:rescuerBust,u,x,560,.3,'think')).join('')+pop(u,.6,T(640,160,'ТИМУ-У-УР!',80,'#ffd23f'),640,140);
  return s}
 if(o.found){s+=woods('dawn',0,u)+branchBed(500,620,.9)+smallB(rescuerBust,u,880,500,.42,'happy')+smallB(timurBust,u,500,500,.46,'happy')+dog(1120,610,.6,0)+pop(u,.4,T(640,140,'НАШЛИ!',120,'#2ad46a','middle',14),640,110);return s}
 if(o.dusk){s+=woods('dusk',-u*20,u)+smallB(timurBust,u,640,500,.48,'scared');return s}
 if(o.basket){const deep=o.deep;s+=woods(deep?'deep':'day',-u*(deep?60:20),u)+[[240,610],[420,640],[860,620],[1040,650]].map(([x,y])=>mush(x,y,.9)).join('');
  if(!deep) s+=smallB(grandmaBust,u,260,500,.34,'happy')+basketG(380,640,.6);
  s+=smallB(timurBust,u,deep?640:860,500,.42,'happy')+basketG(deep?760:980,640,.6);return s}
 if(o.deep){s+=woods('deep',-u*80,u)+smallB(timurBust,u,mix(400,800,ease(u/4)),500,.42,'happy')+basketG(mix(520,920,ease(u/4)),640,.6);return s}
 return s+woods('day',-u*15,u)+smallB(timurBust,u,640,480,.6,'happy')+basketG(860,640,.8);
};
SC.lost=(u,p,o)=>{let s=LES_DEFS;
 if(o.phase==='hug'){s+=woods('deep',0,u)+`<rect x="560" y="0" width="160" height="720" fill="#5a3a22" stroke="#2a1a0a" stroke-width="8"/>`+[80,260,440].map(y=>`<path d="M580 ${y} q30 20 60 0 q30 -20 60 0" stroke="#3a2412" stroke-width="7" fill="none"/>`).join('')+smallB(timurBust,u,420,470,.44,'think')+`<g transform="translate(560 560) rotate(0)"><g transform="scale(.55)">${hand(u)}</g></g>`+pop(u,.8,T(1000,240,'ОБНИМИ',80,'#ffd23f'),1000,220)+pop(u,1,T(1000,330,'ДЕРЕВО',80,'#ffd23f'),1000,310);return s}
 if(o.phase==='phone'){s+=woods('deep',0,u)+smallB(timurBust,u,420,480,.5,'think')+`<g transform="translate(880 400)">${phoneG(`${T(0,-60,'112',110,'#ff3b30','middle',10)}<g transform="translate(0 70)"><rect x="-60" y="-24" width="110" height="48" rx="8" fill="none" stroke="#fff" stroke-width="6"/><rect x="-54" y="-18" width="${22}" height="36" fill="#ff3b30"/><rect x="50" y="-10" width="10" height="20" fill="#fff"/></g>${T(0,160,'20%',44,'#ff3b30','middle',0)}`,.9)}</g>`+waves(u,1000,330,'#2ad46a',2);return s}
 if(o.phase==='whistle'){const tone=o.dawn?'dawn':'dusk';s+=woods(tone,0,u)+smallB(timurBust,u,460,480,.5,'wow')+whistleG(600,480,.8)+waves(u,700,480);
  s+=[0,1,2].map(i=>pop(u,.3+i*.5,T(720+i*170,150+i*90,'ФЬЮ!',64,'#ffd23f'),720+i*170,130+i*90)).join('');return s}
 return s+woods('day',0,u);
};
