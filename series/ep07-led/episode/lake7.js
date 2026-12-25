// Episode 7 «Тимур провалился под лёд»: lake scenes (SC.lake, SC.hole) and fisherman Михалыч.
const LAKE_DEFS=`<defs>
<linearGradient id="daySky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a8ad8"/><stop offset=".7" stop-color="#a8c8ee"/><stop offset="1" stop-color="#e4eefa"/></linearGradient>
<linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8dcf0"/><stop offset=".5" stop-color="#e2eefa"/><stop offset="1" stop-color="#f6fbff"/></linearGradient>
<radialGradient id="water" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#0a3a6a"/><stop offset=".7" stop-color="#062448"/><stop offset="1" stop-color="#021226"/></radialGradient>
<linearGradient id="coat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a5a3a"/><stop offset="1" stop-color="#4a3220"/></linearGradient>
</defs>`;
// distant shore with fir trees
const firs=(y,n,seed,col='#1a3a3a',sc=1)=>Array.from({length:n},(_,i)=>{const x=((i*97+seed*53)%1400)-60,h=(60+((i*31+seed)%5)*18)*sc;return `<path d="M${x} ${y} L${x+h*.32} ${y} L${x} ${y-h}Z M${x} ${y} L${x-h*.32} ${y} L${x} ${y-h}Z" fill="${col}"/><path d="M${x-h*.16} ${y-h*.45} L${x} ${y-h} L${x+h*.16} ${y-h*.45}" fill="#f4f8ff" opacity=".8"/>`}).join('');
const reedsG=(u,x,y,n=14,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})">${Array.from({length:n},(_,i)=>{const dx=(i-n/2)*16,h=110+(i*37%5)*22,sw=Math.sin(u*1.4+i)*6;return `<path d="M${dx} 0 Q${dx+sw/2} ${-h/2} ${dx+sw} ${-h}" stroke="#a88a4a" stroke-width="6" fill="none"/><ellipse cx="${dx+sw}" cy="${-h-8}" rx="7" ry="20" fill="#6a4a24"/>`}).join('')}<ellipse cx="0" cy="6" rx="${n*12}" ry="16" fill="#6a8aa8" opacity=".45"/></g>`;
const fisherSmall=(u,x,y,s=1,drill=false)=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="6" rx="60" ry="12" fill="#000" opacity=".15"/>
 <rect x="-30" y="-40" width="60" height="42" rx="8" fill="#3a4a5a"/><path d="M-30 -70 Q-34 -110 0 -112 Q34 -110 30 -70 L30 -36 L-30 -36Z" fill="${drill?'#2a5a3a':'#5a3a2a'}"/>
 <circle cx="0" cy="-128" r="18" fill="#f2c39e"/><path d="M-22 -136 Q0 -162 22 -136Z" fill="#4a3a2a"/>
 ${drill?`<path d="M26 -80 L60 ${-40+Math.sin(u*8)*2} L60 4" stroke="#8a8a96" stroke-width="5" fill="none"/>`:`<path d="M24 -80 L90 -130" stroke="#3a2a1a" stroke-width="4"/><path d="M90 -130 Q96 -80 96 -10" stroke="#ddd" stroke-width="1.5" fill="none"/><ellipse cx="96" cy="0" rx="16" ry="5" fill="#0a2a4a"/>`}</g>`;
const tracks=(pts,a=1)=>pts.map(([x,y],i)=>`<ellipse cx="${x+(i%2?8:-8)}" cy="${y}" rx="${7+y/120}" ry="${3+y/300}" fill="#8aa6c4" opacity="${.7*a}"/>`).join('');
// Михалыч: old fisherman bust (grey beard, ushanka)
const mihalych=(u,mood='calm')=>{const bl=blinkAt(u+.6);return `<g>
 <path d="M-210 420 Q-220 220 -120 170 Q0 140 120 170 Q220 220 210 420Z" fill="url(#coat)" stroke="#2a1a0a" stroke-width="8"/>
 <path d="M-120 176 Q0 240 120 176 L100 260 Q0 300 -100 260Z" fill="#c8b89a" stroke="#4a3a2a" stroke-width="6"/>
 <ellipse cx="0" cy="6" rx="140" ry="150" fill="url(#skin)" stroke="#3a1c10" stroke-width="8"/>
 <path d="M-120 40 Q-130 200 0 210 Q130 200 120 40 Q90 110 0 100 Q-90 110 -120 40Z" fill="#d8d8e0" stroke="#7a7a88" stroke-width="7"/>
 <path d="M-60 88 Q0 70 60 88 Q30 104 0 98 Q-30 104 -60 88Z" fill="#c8c8d4" stroke="#7a7a88" stroke-width="5"/>
 ${mood==='shout'?'<ellipse cx="0" cy="124" rx="26" ry="20" fill="#5a1a10"/>':'<path d="M-24 120 Q0 132 24 120" stroke="#5a1a10" stroke-width="7" fill="none" stroke-linecap="round"/>'}
 <path d="M-150 -30 Q-160 -170 0 -178 Q160 -170 150 -30 L150 10 Q120 -60 0 -66 Q-120 -60 -150 10Z" fill="#6a4a2a" stroke="#2a1a0a" stroke-width="8"/>
 <path d="M-160 -10 Q-190 80 -150 130 Q-120 90 -126 -10Z M160 -10 Q190 80 150 130 Q120 90 126 -10Z" fill="#8a6a4a" stroke="#2a1a0a" stroke-width="7"/>
 <rect x="-150" y="-80" width="300" height="34" rx="14" fill="#8a6a4a" stroke="#2a1a0a" stroke-width="7"/>
 <g stroke="#3a1c10" stroke-width="5" fill="#fff"><ellipse cx="-50" cy="0" rx="20" ry="${18*bl}"/><ellipse cx="50" cy="0" rx="20" ry="${18*bl}"/></g>
 ${bl>.4?'<circle cx="-46" cy="2" r="9" fill="#2a3a5a"/><circle cx="54" cy="2" r="9" fill="#2a3a5a"/>':''}
 <path d="M-84 -34 Q-56 -50 -24 -38 M84 -34 Q56 -50 24 -38" stroke="#b8b8c4" stroke-width="10" fill="none" stroke-linecap="round"/>
 <ellipse cx="0" cy="46" rx="22" ry="18" fill="#e89a7a" stroke="#3a1c10" stroke-width="5"/>
 <ellipse cx="-80" cy="46" rx="22" ry="12" fill="#ff8f8f" opacity=".5"/><ellipse cx="80" cy="46" rx="22" ry="12" fill="#ff8f8f" opacity=".5"/></g>`};
const ropeG=(u,x0,y0,x1,y1,k=1)=>{const mx=mix(x0,x1,k),my=mix(y0,y1,k)-Math.sin(k*Math.PI)*120;return `<path d="M${x0} ${y0} Q${(x0+mx)/2} ${Math.min(y0,my)-80*(1-k)} ${mx} ${my}" stroke="#e8c86a" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M${x0} ${y0} Q${(x0+mx)/2} ${Math.min(y0,my)-80*(1-k)} ${mx} ${my}" stroke="#a8862a" stroke-width="3" fill="none" stroke-dasharray="6 8"/><circle cx="${mx}" cy="${my}" r="16" fill="none" stroke="#e8c86a" stroke-width="8"/>`};
const crackG=(u,x,y,k,sc=1)=>{if(k<=0)return'';const L=Array.from({length:9},(_,i)=>{const a=i/9*6.28+.3,r=(80+(i*53%5)*40)*k*sc;return `<path d="M${x} ${y} L${x+Math.cos(a)*r*.5+Math.sin(i)*14} ${y+Math.sin(a)*r*.18} L${x+Math.cos(a)*r} ${y+Math.sin(a)*r*.32}" stroke="#3a6a9a" stroke-width="${5*sc}" fill="none" stroke-linecap="round"/>`}).join('');return L+`<ellipse cx="${x}" cy="${y}" rx="${170*k*sc}" ry="${56*k*sc}" fill="none" stroke="#3a6a9a" stroke-width="${4*sc}" stroke-dasharray="20 14" opacity=".7"/>`};
const splash=(u,x,y,a=1,n=12)=>Array.from({length:n},(_,k)=>{const ph=(u*1.4+k/n)%1;return `<circle cx="${x+Math.sin(k*2.3)*ph*150}" cy="${y-ph*160+ph*ph*190}" r="${5+ph*8}" fill="#cfe6ff" opacity="${((1-ph)*a).toFixed(2)}"/>`}).join('');
const ripples=(u,x,y,rx,ry,n=3,a=.6)=>Array.from({length:n},(_,k)=>{const ph=(u*.5+k/n)%1;return `<ellipse cx="${x}" cy="${y}" rx="${rx*(.4+ph*.6)}" ry="${ry*(.4+ph*.6)}" fill="none" stroke="#7fb6e8" stroke-width="4" opacity="${(a*(1-ph)).toFixed(2)}"/>`}).join('');

SC.lake=(u,p,o)=>{const dawn=o.dawn,crack=o.crack,ck=crack?eOut((u-.4)/.5):0,fall=crack?eOut((u-1.1)/.4):0;
 const sky=dawn?'dawnS':'daySky';
 let s=LAKE_DEFS+`<rect width="${W}" height="${H}" fill="url(#${sky})"/>
 ${dawn?'<circle cx="1050" cy="300" r="70" fill="#ffd27a"/><circle cx="1050" cy="300" r="170" fill="#ffb05a" opacity=".3" filter="url(#soft)"/>':'<circle cx="1080" cy="110" r="50" fill="#fff8e0"/><circle cx="1080" cy="110" r="120" fill="#fff8e0" opacity=".25" filter="url(#soft)"/>'}
 <path d="M0 300 Q320 250 640 290 Q960 250 ${W} 290 L${W} 340 L0 340Z" fill="#2a4a5a" opacity=".6"/>${firs(332,22,3,'#1a3a3a',.9)}
 <rect y="330" width="${W}" height="${H-330}" fill="url(#ice)"/>
 ${Array.from({length:6},(_,i)=>`<path d="M${-100+i*260} ${380+i*50} q140 -14 280 0" stroke="#fff" stroke-width="5" opacity=".6"/>`).join('')}
 <path d="M0 330 Q160 360 280 340 Q420 316 560 350" fill="none" stroke="#9ab8d4" stroke-width="4" opacity=".5"/>`;
 if(o.shore){ // on the shore: snow bank, trees, Timur wet + Михалыч
  return s+`<path d="M0 470 Q300 400 700 450 Q1000 490 ${W} 430 L${W} ${H} L0 ${H}Z" fill="#f4f8ff" stroke="#c8dcf0" stroke-width="6"/>${firs(470,6,9,'#1a4a3a',1.8)}
  <g transform="translate(470 420) scale(.62) ${shake(u,2)}">${timurBust('scared','#9fd3ff',-1,blinkAt(u))}<g fill="#7fd0ff">${Array.from({length:6},(_,k)=>{const ph=(u*.9+k/6)%1;return `<path d="M${-160+k*64} ${200+ph*220} q-10 16 0 22 q10 -6 0 -22Z" opacity="${1-ph}"/>`}).join('')}</g></g>
  ${breath(u,420,330,-1,.4)}<g transform="translate(900 440) scale(.6)">${mihalych(u)}</g>
  <g transform="translate(1100 640)"><ellipse rx="70" ry="16" fill="#000" opacity=".2"/><path d="M-60 0 L-40 -60 L60 -60 L70 0Z" fill="#3a6a9a" stroke="#0a2a4a" stroke-width="5"/></g>${snowfall(u,40,W,H,.5,4,.6)}`}
 // fishermen far away
 s+=fisherSmall(u,250,430,.7,false)+fisherSmall(u,420,410,.6,true)+fisherSmall(u,150,470,.8,false)+`<g transform="translate(330 470)"><path d="M-40 0 L0 -70 L40 0Z" fill="#c62828" stroke="#4a0a0a" stroke-width="4"/></g>`;
 if(o.reeds||crack) s+=reedsG(u,1060,430,16,1.1)+reedsG(u,1200,470,10,.9);
 // Timur position
 let tx=760,ty=470,sc=.42,mood='happy',rot=0;
 if(o.walk){tx=mix(520,880,ease(u/3.5));ty=mix(500,450,ease(u/3.5));sc=.4;}
 if(o.reeds&&!crack){tx=mix(820,930,ease(u/3));ty=445;sc=.38;mood='think'}
 if(crack){tx=930;ty=445;sc=.38;mood=u>.6?'scared':'happy'}
 const trk=Array.from({length:10},(_,i)=>[tx-60-i*46,ty+30+i*8]);
 s+=tracks(trk);
 if(crack){
  s+=`<g transform="${u<1.4?shake(u,8*lin((u-.4)/.2)):''}">`+crackG(u,tx,ty+40,ck,1)+
   (fall>0?`<ellipse cx="${tx}" cy="${ty+40}" rx="${150*fall}" ry="${48*fall}" fill="url(#water)" stroke="#e2eefa" stroke-width="8"/>`+splash(u,tx,ty+30,lin(1-(u-1.1)/1.4)):'')+
   `<g transform="translate(${tx} ${ty+fall*120}) scale(${sc})"><svg x="-300" y="-500" width="600" height="${mix(1000,620,fall)}" overflow="hidden"><g transform="translate(300 500)">${timurBust(mood,'#9fd3ff',-1,blinkAt(u))}</g></svg></g></g>`+
   T(640,180,'ТРЕСК!',130,'#ffd23f','middle',16).replace('<text','<text opacity="'+(lin((u-.45)/.1)*lin(1-(u-1.8)/.4)).toFixed(2)+'"');
  return s+`<rect width="${W}" height="${H}" fill="#cfe6ff" opacity="${(Math.max(0,1-Math.abs(u-.5)/.12)*.6).toFixed(2)}"/>`;
 }
 if(o.crawl){ // Timur crawls on belly back along his tracks
  const k=ease(u/4),cx=mix(880,560,k),cy=mix(470,500,k);
  s+=`<ellipse cx="930" cy="530" rx="140" ry="44" fill="url(#water)" stroke="#e2eefa" stroke-width="8"/>`+ripples(u,930,530,130,40)+crackG(u,930,530,1,.8)+tracks(Array.from({length:8},(_,i)=>[cx-50-i*48,cy+10+i*6]))+
   `<path d="M930 520 L${cx+40} ${cy+6}" stroke="#7fb6e8" stroke-width="40" opacity=".35" stroke-linecap="round"/>`+
   `<g transform="translate(${cx} ${cy}) rotate(-12) scale(.34)"><ellipse cx="160" cy="200" rx="260" ry="70" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="8"/><g transform="translate(-60 80)">${timurBust('think','#9fd3ff',-1,blinkAt(u))}</g>
   <g transform="translate(-200 ${190+Math.sin(u*5)*14})">${hand(u,true)}</g></g>`;
  if(o.fisher){const rk=eOut((u-.8)/1);s+=`<g transform="translate(220 500) scale(.5)">${mihalych(u,'shout')}</g>`+(rk>0?ropeG(u,300,520,cx-30,cy-20,rk):'')}
  return s+snowfall(u,40,W,H,.5,4,.5);
 }
 s+=`<g transform="translate(${tx} ${ty+Math.sin(u*4)*3}) scale(${sc})">${timurBust(mood,'#9fd3ff',-1,blinkAt(u))}<g transform="translate(150 60) rotate(-30)"><rect x="-8" y="-180" width="16" height="200" fill="#5a3a1a"/><path d="M0 -180 Q40 -60 50 60" stroke="#ddd" stroke-width="3" fill="none"/></g></g>`;
 if(o.dawn&&!o.walk&&!o.reeds) s+=`<rect width="${W}" height="${H}" fill="#ffb060" opacity=".06"/>`;
 return s+snowfall(u,40,W,H,.5,4,.5);
};

SC.hole=(u,p,o)=>{const ph=o.phase||'shock',shock=ph==='shock';
 const out=ph==='crawl'?ease(u/3):ph==='kick'?.25+.08*Math.sin(u*3):ph==='arms'?.12:0;
 const bob=Math.sin(u*(shock?7:2))*(shock?10:5);
 let s=LAKE_DEFS+`<rect width="${W}" height="${H}" fill="url(#daySky)"/>${firs(250,20,5,'#1a3a3a',1.1)}<rect y="240" width="${W}" height="${H-240}" fill="url(#ice)"/>
 ${tracks(Array.from({length:7},(_,i)=>[640+(ph==='turn'?0:0)+Math.sin(i)*20,250+i*8]),.8)}`;
 // hole
 s+=`<ellipse cx="640" cy="560" rx="420" ry="130" fill="#9ab8d4"/><ellipse cx="640" cy="566" rx="390" ry="112" fill="url(#water)"/>${ripples(u,640,566,380,100,4,.5)}
 ${Array.from({length:9},(_,i)=>{const a=i/9*6.28,x=640+Math.cos(a)*370,y=566+Math.sin(a)*104;return `<path d="M${x} ${y} l${20+i%3*14} ${-12-i%2*10} l${14} ${18}Z" fill="#f4f8ff" stroke="#9ab8d4" stroke-width="4" transform="rotate(${Math.sin(u*2+i)*3} ${x} ${y})"/>`}).join('')}`;
 // Timur in water: bust clipped at the water line
 const ty=410-out*120+bob;
 const mood=shock?'scared':ph==='calm'?'think':ph==='crawl'?'happy':'think';
 const rot=ph==='turn'?Math.sin(lin(u/1.2)*Math.PI)*14:ph==='crawl'?-8*out:0;
 const bodyClip=`<svg x="0" y="0" width="${W}" height="${560+out*120}" overflow="hidden"><g transform="translate(640 ${ty}) scale(.82) rotate(${rot})">${timurBust(mood,'#9fd3ff',-1,blinkAt(u))}</g></svg>`;
 s+=bodyClip+`<ellipse cx="640" cy="${562}" rx="260" ry="36" fill="#0a3a6a" opacity=".55"/>`+ripples(u,640,560,240,34,3,.8);
 if(shock) s+=splash(u,640,470,1,16)+breath(u,520,280,-1,.5)+breath(u+.4,760,280,1,.5)+T(640,120,'БРРР!',90,'#cfe6ff','middle',12).replace('<text','<text opacity="'+(lin(u/.3)*lin(1-(u-2)/.4)).toFixed(2)+'"');
 if(ph==='calm') s+=breath(u*.5,560,300,-1,.45)+pop(u,.6,`<g transform="translate(1040 200)"><rect x="-150" y="-50" width="300" height="100" rx="24" fill="#1c3470" stroke="#7fd0ff" stroke-width="6"/>${T(0,18,'ВДОХ… ВЫДОХ…',34,'#fff','middle',5)}</g>`,1040,200);
 if(ph==='turn') s+=pop(u,.5,`<g transform="translate(640 240)"><path d="M-120 60 Q0 -60 120 60" stroke="#ffd23f" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M90 30 L130 70 L80 84Z" fill="#ffd23f" stroke="#000" stroke-width="4"/></g>`,640,240)+pop(u,.9,T(640,140,'ТУДА, ОТКУДА ПРИШЁЛ',56,'#ffd23f','middle',9),640,120);
 if(ph==='arms'||ph==='kick'||ph==='crawl'){const ay=540-out*40;
  s+=`<g transform="translate(${306-out*30} ${ay})"><g transform="scale(.9)">${hand(u,true)}</g></g><g transform="translate(${974+out*30} ${ay})"><g transform="scale(-.9 .9)">${hand(u,true)}</g></g>`;
  if(ph==='arms') s+=pop(u,.6,T(640,140,'РУКИ — НА ЛЁД',64,'#ffd23f','middle',10),640,120);
 }
 if(ph==='kick') s+=splash(u,560,600,.9,10)+splash(u+.5,720,600,.9,10)+pop(u,.4,T(640,140,'НОГИ РАБОТАЮТ',64,'#ffd23f','middle',10),640,120)+`<g opacity=".8">${[0,1].map(k=>`<path d="M${600+k*80} 640 q${10*Math.sin(u*12+k*3)} 30 0 60" stroke="#7fb6e8" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('')}</g>`;
 if(ph==='crawl') s+=pop(u,.3,T(640,140,'ЖИВОТОМ, НЕ КОЛЕНЯМИ',58,'#ffd23f','middle',9),640,120);
 return s+snowfall(u,30,W,H,.4,6,.45)+(shock?`<rect width="${W}" height="${H}" fill="#2a5aff" opacity=".08"/>`:'');
};
