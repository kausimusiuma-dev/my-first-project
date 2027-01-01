// Episode 8 «Тимур под лавиной»: mountain scenes (SC.mount, SC.slide, SC.buried, SC.rescue), friend Артём and the rescuer.
const MOUNT_DEFS=`<defs>
<linearGradient id="mSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a74d0"/><stop offset=".65" stop-color="#9cc6f2"/><stop offset="1" stop-color="#e4f0fc"/></linearGradient>
<linearGradient id="mSnow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6fbff"/><stop offset="1" stop-color="#d4e6f6"/></linearGradient>
<linearGradient id="mRock" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a7a94"/><stop offset="1" stop-color="#3a4660"/></linearGradient>
<linearGradient id="hatG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ad06a"/><stop offset="1" stop-color="#1a7a3a"/></linearGradient>
<linearGradient id="cuffG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3ab04a"/><stop offset="1" stop-color="#14602a"/></linearGradient>
<linearGradient id="jacketR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a5a"/><stop offset=".5" stop-color="#d42a2a"/><stop offset="1" stop-color="#7a0e10"/></linearGradient>
<linearGradient id="jacketO" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffa040"/><stop offset=".5" stop-color="#ff6a10"/><stop offset="1" stop-color="#a83a00"/></linearGradient>
<linearGradient id="hatW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#b8c4d4"/></linearGradient>
<radialGradient id="dark8" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#1c3a66"/><stop offset=".6" stop-color="#0a1830"/><stop offset="1" stop-color="#02060e"/></radialGradient>
</defs>`;
// Артём: Timur's friend (green hat, red jacket); rescuer: white hat, orange jacket
const recol=(s,m)=>{for(const [a,b] of m) s=s.split(a).join(b);return s};
const artemBust=(mood='happy',blink=1)=>recol(timurBust(mood,'#9fd3ff',-1,blink),[['url(#hat)','url(#hatG)'],['url(#cuff)','url(#cuffG)'],['url(#jacket)','url(#jacketR)'],['#c4510e','#1a7a3a'],['#a33f08','#14602a'],['#5a1f04','#0a3a14'],['url(#pom)','#f4f4f8'],['#0b1a4a','#4a0808'],['#1a3fa8','#8a1414']]);
const rescuerBust=(mood='happy',blink=1)=>recol(timurBust(mood,'#9fd3ff',-1,blink,'<path d="M-50 40 Q0 20 50 40 Q30 56 0 50 Q-30 56 -50 40Z" fill="#5a3a24"/>'),[['url(#hat)','url(#hatW)'],['url(#cuff)','#d42a2a'],['url(#jacket)','url(#jacketO)'],['#c4510e','#8a96a8'],['#a33f08','#a01010'],['#5a1f04','#4a5468'],['url(#pom)','#d42a2a'],['#0b1a4a','#5a2000']])+`<g transform="translate(0 290)"><rect x="-120" y="-34" width="240" height="68" rx="12" fill="#fff" stroke="#5a2000" stroke-width="6"/><path d="M-90 0 h40 M-70 -20 v40" stroke="#d42a2a" stroke-width="14"/>${T(40,14,'МЧС',40,'#d42a2a','middle',0)}</g>`;
const smallB=(fn,u,x,y,s,mood,rot=0)=>`<g transform="translate(${x} ${y+Math.sin(u*2.2)*3}) scale(${s}) rotate(${rot})">${fn(mood,blinkAt(u))}</g>`;
const poleG=(x,y,h=200,a=-14)=>`<g transform="translate(${x} ${y}) rotate(${a})"><rect x="-6" y="${-h}" width="12" height="${h}" rx="5" fill="#2a2d38"/><circle cy="-${h}" r="10" fill="#ff3b30"/><ellipse cy="0" rx="26" ry="8" fill="none" stroke="#2a2d38" stroke-width="5"/></g>`;
// mountains backdrop
const peaks=(u,o={})=>`<rect width="${W}" height="${H}" fill="url(#mSky)"/>
 <circle cx="1080" cy="110" r="50" fill="#fff8e0"/><circle cx="1080" cy="110" r="130" fill="#fff8e0" opacity=".25" filter="url(#soft)"/>
 <path d="M-40 340 L160 140 L300 260 L470 70 L640 250 L780 120 L960 280 L1120 90 L1320 330Z" fill="#8aa6cc" opacity=".55"/>
 <path d="M-40 380 L200 180 L340 300 L560 110 L760 330 L900 200 L1100 360 L1320 230 L1320 420 L-40 420Z" fill="url(#mRock)"/>
 <path d="M200 180 L250 230 L215 240 L180 215 L150 222Z M560 110 L630 190 L590 200 L560 175 L520 196 L500 170Z M900 200 L950 250 L910 256 L880 240Z M1320 230 L1260 270 L1230 262Z" fill="#fff"/>
 ${o.noSlope?'':`<path d="M-40 420 Q300 330 640 360 Q980 390 1320 330 L1320 ${H} L-40 ${H}Z" fill="url(#mSnow)"/>`}`;
const firs8=(xs,y,s=1)=>xs.map(x=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 -150 L-50 -40 L-30 -40 L-70 30 L70 30 L30 -40 L50 -40Z" fill="#1a4a3a" stroke="#0a2a1a" stroke-width="5"/><path d="M0 -150 L-26 -90 L26 -90Z M-40 0 L40 0 L28 -24 L-28 -24Z" fill="#f4f8ff" opacity=".85"/><rect x="-8" y="30" width="16" height="22" fill="#4a2a1a"/></g>`).join('');
const avSign=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-8" y="-40" width="16" height="200" fill="#4a3a2a"/><rect x="-130" y="-170" width="260" height="140" rx="14" fill="#ffd23f" stroke="#111" stroke-width="8"/><path d="M-100 -60 L-70 -150 L-40 -60Z" fill="#ff3b30" stroke="#111" stroke-width="5"/>${T(40,-112,'ЛАВИНО-',34,'#111','middle',0)}${T(40,-70,'ОПАСНО',34,'#c00','middle',0)}</g>`;
const cloud=(u,x,y,r,n=14,a=1,seed=1)=>Array.from({length:n},(_,k)=>{const ang=k*2.39+seed,rr=r*(.4+(k%5)/6),ph=Math.sin(u*3+k)*.08;return `<circle cx="${x+Math.cos(ang)*rr}" cy="${y+Math.sin(ang)*rr*.6}" r="${r*(.35+(k%4)/8)*(1+ph)}" fill="#fff" opacity="${a}"/>`}).join('')+`<circle cx="${x}" cy="${y}" r="${r*1.1}" fill="#fff" opacity="${.5*a}" filter="url(#soft2)"/>`;
const skier=(x,y,s,col)=>`<g transform="translate(${x} ${y}) scale(${s})"><circle cy="-60" r="14" fill="#f2c39e"/><path d="M-14 -72 Q0 -90 14 -72Z" fill="${col}"/><rect x="-14" y="-46" width="28" height="44" rx="8" fill="${col}"/><path d="M-10 0 L-16 30 M10 0 L16 30" stroke="#223" stroke-width="8"/><path d="M-50 34 L40 26 M-40 40 L50 32" stroke="#334" stroke-width="5"/></g>`;
SC.mount=(u,p,o)=>{let s=MOUNT_DEFS+peaks(u);
 const crack=o.crack,slide=o.slide;
 if(o.piste){ // groomed run, lift, flags
  s+=`<path d="M380 380 Q520 360 640 380 L900 720 L180 720Z" fill="#e2eefa"/>${Array.from({length:8},(_,i)=>`<path d="M${400+i*40} ${390+i*4} L${220+i*90} 720" stroke="#c8dcf0" stroke-width="4"/>`).join('')}
  ${[0,1,2,3,4,5].map(i=>{const y=400+i*55,x1=390-i*35,x2=650+i*45;return `<path d="M${x1} ${y} v-46" stroke="#333" stroke-width="4"/><path d="M${x1} ${y-46} l26 10 l-26 10Z" fill="${i%2?'#2459d6':'#ff3b30'}"/><path d="M${x2} ${y} v-46" stroke="#333" stroke-width="4"/><path d="M${x2} ${y-46} l26 10 l-26 10Z" fill="${i%2?'#2459d6':'#ff3b30'}"/>`}).join('')}
  <path d="M0 200 L1280 330" stroke="#333" stroke-width="4"/>${[0,1,2,3].map(i=>{const k=((u*.06+i/4)%1),x=k*1280,y=200+k*130;return `<g transform="translate(${x} ${y})"><path d="M0 0 v30" stroke="#333" stroke-width="4"/><rect x="-26" y="30" width="52" height="20" rx="6" fill="#2459d6"/></g>`}).join('')}
  ${skier(mix(480,560,(u*.15)%1),mix(430,640,(u*.15)%1),.8,'#2a6a3a')}${skier(mix(620,520,(u*.12+.4)%1),mix(420,600,(u*.12+.4)%1),.7,'#7a3f86')}${firs8([100,1150,1240],520,.8)}
  ${smallB(timurBust,u,880,520,.4,'happy')}${smallB(artemBust,u,1060,540,.36,'happy')}${poleG(970,620)}`;
  return s+snowfall(u,20,W,H,.3,4,.4);
 }
 if(o.sign||crack||slide){ // boundary: sign, untouched powder to the right
  s+=`<path d="M720 360 Q1000 330 1320 300 L1320 ${H} L640 ${H}Z" fill="#fbfdff"/>${firs8([120,260],520,.8)}`;
  if(!slide) s+=avSign(760,500,.9);
  let tx=520,ty=500,mood='happy',sc=.42;
  if(o.walk){const k=ease(u/3.2);tx=mix(520,1000,k);ty=mix(500,450,k);mood='happy'}
  if(o.sign&&!o.walk){mood='think'}
  if(crack||slide){tx=1060;ty=450;mood=crack&&u<.5?'happy':'scared'}
  // tracks
  s+=Array.from({length:8},(_,i)=>`<path d="M${tx-40-i*50} ${ty+60+i*7} l30 -2" stroke="#b8cce4" stroke-width="6" stroke-linecap="round"/>`).join('');
  if(crack){const k=ease((u-.3)/.6);s+=`<path d="M${mix(1000,640,k)} 390 ${Array.from({length:12},(_,i)=>{const x=mix(1000,640,k)+i*mix(0,60,k);return `L${x} ${390+(i%2?20:-8)}`}).join(' ')}" stroke="#2a4a7a" stroke-width="10" fill="none"/>`+(u>.3?T(640,180,'ВУМП!',120,'#7fd0ff','middle',14).replace('<text','<text opacity="'+(lin((u-.3)/.1)).toFixed(2)+'"'):'')}
  const covered=slide?ease((u-1.9)/1.2)*.7:0;
  s+=`<g transform="${crack&&u>.3&&u<1?shake(u,6):''}">${smallB(timurBust,u,tx,ty,sc,mood)}${poleG(tx+90,ty+120)}</g>`;
  if(slide){const fy=mix(80,560,ease(u/2.4)),fx=mix(1250,1000,ease(u/2.4));
   s+=`<g transform="${shake(u,5)}">${Array.from({length:7},(_,i)=>cloud(u,fx-260+i*110,fy-200-((i*53)%5)*40,140+(i%3)*40,10,1,i)).join('')}<path d="M700 0 L1320 0 L1320 ${fy-120} Q1000 ${fy-40} 700 ${fy-160}Z" fill="#fff"/></g>`+
    `<rect width="${W}" height="${H}" fill="#fff" opacity="${(covered*.85).toFixed(2)}"/>`+pop(u,.2,T(420,200,'ЛАВИНА!',130,'#ff3b30','middle',16),420,160);
  }
  return s+snowfall(u,30,W,H,.4,5,.5);
 }
 // default: big Timur in the mountains
 s+=firs8([140,1160],560,1)+smallB(timurBust,u,640,500,.62,'happy')+poleG(800,700,260)+`<g transform="translate(480 640)">${R(-60,-80,120,150,'#2a6a3a','#0a2a1a',6,24)}</g>`;
 return s+snowfall(u,30,W,H,.4,5,.5);
};
// inside the flowing avalanche
SC.slide=(u,p,o)=>{const stop=o.phase==='stop',sp=stop?Math.max(0,1-u/2):1;
 let s=MOUNT_DEFS+`<rect width="${W}" height="${H}" fill="#cfe2f4"/>`;
 s+=Array.from({length:40},(_,i)=>{const y=((i*53)%H+u*600*sp*(1+(i%3)))%(H+80)-40,x=((i*97)%W+u*300*sp)%(W+200)-100;return `<path d="M${x} ${y} l${-120*sp-10} ${-60*sp-4}" stroke="#fff" stroke-width="${6+(i%4)*4}" stroke-linecap="round" opacity=".8"/>`}).join('');
 s+=Array.from({length:14},(_,i)=>{const y=((i*79)%H+u*420*sp)%(H+100)-50,x=((i*131)%W+u*200*sp)%W;return `<rect x="${x}" y="${y}" width="${30+i%3*20}" height="${26+i%4*10}" rx="10" fill="#f6fbff" stroke="#a8c4e0" stroke-width="4" transform="rotate(${i*37+u*90*sp} ${x} ${y})"/>`}).join('');
 if(!stop){const rot=Math.sin(u*2.4)*18;
  s+=`<g transform="translate(${640+Math.sin(u*1.7)*40} ${360+Math.cos(u*2)*20}) rotate(${rot})">${[-1,1].map(k=>`<g transform="translate(${k*200} ${60+Math.sin(u*6+k)*50}) rotate(${k>0?180:0}) rotate(${Math.sin(u*6+k)*30})"><g transform="scale(.8)">${hand(u)}</g></g>`).join('')}<g transform="scale(.66)">${timurBust('scared','#9fd3ff',-1,blinkAt(u))}</g></g>`+pop(u,.5,T(640,120,'ГРЕБИ РУКАМИ!',80,'#ffd23f','middle',12),640,100);
  return s+cloud(u,180,700,200,10,.8,2)+cloud(u,1180,620,160,10,.7,5);
 }
 const sy=mix(720,470,ease(u/2));
 s+=`<svg x="0" y="0" width="${W}" height="${sy}" overflow="hidden"><g transform="translate(640 400) scale(.66)">${timurBust('scared','#9fd3ff',-1,blinkAt(u))}</g></svg>
 <g transform="translate(900 ${sy-60}) rotate(-90)"><g transform="scale(.55)">${hand(u)}</g></g>
 <path d="M0 ${sy} ${Array.from({length:14},(_,i)=>`Q${i*100+50} ${sy-30-(i%3)*12} ${(i+1)*100} ${sy}`).join(' ')} L${W} ${H} L0 ${H}Z" fill="#f6fbff" stroke="#a8c4e0" stroke-width="6"/>`;
 return s+pop(u,.4,T(640,120,'САМЫЙ ВАЖНЫЙ МОМЕНТ!',70,'#ff3b30','middle',11),640,100);
};
// under the snow
SC.buried=(u,p,o)=>{const calm=o.phase==='calm';
 let s=MOUNT_DEFS+`<rect width="${W}" height="${H}" fill="url(#dark8)"/>${Array.from({length:60},(_,i)=>`<circle cx="${(i*137)%W}" cy="${(i*71)%H}" r="${10+(i%5)*8}" fill="#2a4a7a" opacity="${.15+(i%4)*.06}"/>`).join('')}`;
 s+=`<ellipse cx="640" cy="400" rx="${calm?330:300}" ry="${calm?300:270}" fill="#3a6aa8" opacity="${calm?.35:.22}" filter="url(#soft2)"/>`;
 s+=`<g transform="translate(640 ${400+Math.sin(u*1.2)*4}) scale(.7)">${timurBust(calm?'think':'scared','#5a8ad8',-1,blinkAt(u))}</g>`;
 s+=`<rect width="${W}" height="${H}" fill="#000" opacity="${calm?.25:.38}"/>`;
 if(!calm) s+=[0,1].map(k=>{const ph=(u*1.6+k/2)%1;return `<circle cx="640" cy="400" r="${200+ph*260}" fill="none" stroke="#ff4a4a" stroke-width="6" opacity="${(.5*(1-ph)).toFixed(2)}"/>`}).join('');
 if(calm) s+=breath(u*.4,700,470,1,.3)+pop(u,.4,`<g transform="translate(1040 160)">${R(-170,-50,340,100,'#0a1830','#7fd0ff',6,24)}${T(0,18,'ДЫШИ МЕДЛЕННО',34,'#fff','middle',5)}</g>`,1040,160)+(u>1.5?T(640,90,'пи… пи…',50,'#7fd0ff','middle',6).replace('<text','<text opacity="'+(.5+.5*Math.sin(u*6)).toFixed(2)+'"'):'');
 return s;
};
// friend searches with a beacon, digs, helicopter
const beaconG=(u,d)=>`<g>${R(-70,-110,140,220,'#ffd23f','#111',7,26)}${R(-50,-80,100,80,'#0a2a1a','#111',4,10)}${T(0,-26,d.toFixed(1)+' м',30,'#2ad46a','middle',0)}<path d="M-20 30 L0 10 L20 30" stroke="#111" stroke-width="8" fill="none"/><circle cy="70" r="16" fill="#ff3b30"/></g>`;
const debris=(u)=>`<path d="M-40 360 Q300 300 640 340 Q980 380 1320 320 L1320 ${H} L-40 ${H}Z" fill="#eef5fc"/>${Array.from({length:22},(_,i)=>{const x=(i*157)%1300,y=380+(i*61)%300;return `<path d="M${x} ${y} q30 -40 70 -10 q40 -30 70 10 q-60 30 -140 0Z" fill="#fff" stroke="#b8cce4" stroke-width="4"/>`}).join('')}`;
const heli=(u,x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-120 0 Q-120 -60 -40 -60 H60 Q120 -60 130 0 Q120 40 40 40 H-60 Q-120 40 -120 0Z" fill="#ff6a10" stroke="#5a2000" stroke-width="7"/><path d="M130 -10 H300 L330 -50 L340 -10 L320 10 H130" fill="#ff6a10" stroke="#5a2000" stroke-width="7"/><path d="M-90 -10 Q-90 -44 -40 -44 H10 V20 H-60 Q-90 20 -90 -10Z" fill="#9fd3ff" stroke="#5a2000" stroke-width="5"/><path d="M-60 60 H90 M-40 40 V60 M60 40 V60" stroke="#333" stroke-width="7"/><rect x="-8" y="-80" width="16" height="22" fill="#333"/><ellipse cy="-82" rx="${220*Math.abs(Math.cos(u*30))+30}" ry="8" fill="#333" opacity=".7"/>${T(60,12,'МЧС',30,'#fff','middle',0)}</g>`;
SC.rescue=(u,p,o)=>{const ph=o.phase;let s=MOUNT_DEFS+peaks(u,{noSlope:1})+debris(u);
 if(ph==='beacon'){const k=ease(u/4),d=mix(14,1.5,k),x=mix(260,760,k);
  const per=mix(1,.25,k),beep=(u%per)<.12;
  s+=`<ellipse cx="900" cy="560" rx="90" ry="24" fill="#d4e6f6"/>`+smallB(artemBust,u,x,470,.42,'think')+at(x+150,500,beaconG(u,d),.7)+(beep?T(x+150,360,'ПИ!',50,'#2ad46a','middle',7):'')+(beep?`<circle cx="${x+150}" cy="500" r="120" fill="none" stroke="#2ad46a" stroke-width="6" opacity=".6"/>`:'');
  return s+snowfall(u,20,W,H,.4,5,.4);
 }
 if(ph==='dig'){const k=ease(u/3.5),hole=mix(40,170,k);
  s+=`<ellipse cx="760" cy="560" rx="${hole*1.6}" ry="${hole*.5}" fill="#9ab8d4"/>`;
  if(k>.6) s+=`<svg x="0" y="0" width="${W}" height="560" overflow="hidden"><g transform="translate(760 ${mix(700,520,ease((k-.6)/.4))}) scale(.42)">${timurBust(k>.95?'happy':'think','#9fd3ff',-1,blinkAt(u))}</g></svg>`;
  s+=smallB(artemBust,u,420,470,.44,'think')+`<g transform="translate(560 ${520+Math.sin(u*6)*30}) rotate(${-30+Math.sin(u*6)*25})"><rect x="-8" y="-160" width="16" height="170" fill="#2a2d38"/><path d="M-50 10 H50 L40 90 Q0 110 -40 90Z" fill="#c8ccd6" stroke="#333" stroke-width="6"/></g>`+
   Array.from({length:8},(_,i)=>{const q=(u*1.5+i/8)%1;return `<circle cx="${560+q*200-100}" cy="${500-Math.sin(q*3.14)*160}" r="${10+i%3*6}" fill="#fff" opacity="${1-q}"/>`}).join('')+
   `<g transform="translate(1100 140)">${R(-110,-50,220,100,'#0a1830','#ffd23f',6,24)}${T(0,20,Math.floor(mix(6,9,k))+' МИН',44,'#ffd23f','middle',5)}</g>`+(k>.95?pop(u,3.3,T(640,180,'ЖИВ!',140,'#2ad46a','middle',16),640,140):'');
  return s+snowfall(u,20,W,H,.4,5,.4);
 }
 // safe: helicopter + rescuer + boys in blankets
 s+=heli(u,mix(1500,900,ease(u/2.5)),mix(60,180,ease(u/2.5)),.8)+smallB(rescuerBust,u,920,520,.42,'happy')+
  `<g transform="translate(470 520) scale(.42)">${timurBust('think','#9fd3ff',-1,blinkAt(u))}<path d="M-270 470 Q-280 230 -160 170 Q-60 205 0 255 Q60 205 160 170 Q280 230 270 470Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/></g>`+smallB(artemBust,u,690,540,.38,'happy');
 return s+snowfall(u,40,W,H,.7,5,.5)+`<g opacity=".5">${Array.from({length:12},(_,i)=>{const q=(u*2+i/12)%1;return `<path d="M${200+i*90} ${600-q*40} l${-80*q} 0" stroke="#fff" stroke-width="5"/>`}).join('')}</g>`;
};
