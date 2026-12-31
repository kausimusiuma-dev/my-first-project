// Episode 11 «Тимур попал в жару без воды»: hot field scenes (SC.heat).
const ZHARA_DEFS=`<defs>
<linearGradient id="gHot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a3a"/><stop offset=".55" stop-color="#ffc870"/><stop offset="1" stop-color="#fff0c0"/></linearGradient>
<radialGradient id="gSunHot" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe0"/><stop offset=".6" stop-color="#ffe66a"/><stop offset="1" stop-color="#ffb030"/></radialGradient>
</defs>`;
const sunG=(x,y,s,u)=>`<g transform="translate(${x} ${y}) scale(${s})"><g transform="rotate(${u*12})">${Array.from({length:12},(_,i)=>`<path d="M0 -${110+(i%2)*14} L12 -80 L-12 -80Z" fill="#ffe066" transform="rotate(${i*30})"/>`).join('')}</g><circle r="80" fill="url(#gSunHot)"/></g>`;
const sweat=(u,x,y,s=1)=>[0,1].map(k=>{const q=(u*.9+k*.5)%1;return `<path d="M${x+k*60*s} ${y+q*50*s} q-12 18 0 26 q12 -8 0 -26Z" fill="#7fd0ff" stroke="#1a5a9a" stroke-width="3" opacity="${(1-q).toFixed(2)}"/>`}).join('');
const haze=u=>Array.from({length:6},(_,i)=>{const y=380+i*22,o=(u*40+i*30)%80;return `<path d="M${-80+o} ${y} q40 -10 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="#fff6d0" stroke-width="3" fill="none" opacity=".35"/>`}).join('');
const bottleG=(x,y,s=1,lvl=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-34" y="-120" width="68" height="190" rx="22" fill="#e8f6ff" stroke="#1a5a9a" stroke-width="6"/>${lvl>0?`<rect x="-28" y="${64-180*lvl}" width="56" height="${180*lvl}" rx="16" fill="#4aa8ff" opacity=".8"/>`:''}<rect x="-18" y="-150" width="36" height="32" rx="6" fill="#2a6ad8" stroke="#0a1a4a" stroke-width="5"/></g>`;
const hotField=u=>`<rect width="${W}" height="${H}" fill="url(#gHot)"/>`+sunG(1090,120,1,u)+
 `<path d="M0 420 Q220 380 460 405 Q720 370 990 400 Q1150 385 1280 405 V720 H0Z" fill="#d8b860"/><path d="M0 510 Q400 480 800 505 Q1050 520 1280 495 V720 H0Z" fill="#c8a248"/><path d="M560 720 L700 420 H740 L980 720Z" fill="#e8d0a0" opacity=".7"/>`+
 Array.from({length:26},(_,i)=>`<path d="M${(i*149)%1280} ${560+(i*53)%150} l-6 -20 M${(i*149)%1280} ${560+(i*53)%150} l6 -22" stroke="#8a6a20" stroke-width="5"/>`).join('')+haze(u);
const spinStars=(u,x,y)=>Array.from({length:4},(_,i)=>{const a=u*3+i*Math.PI/2;return `<g transform="translate(${x+Math.cos(a)*90} ${y+Math.sin(a)*24})"><path d="M0 -18 L5 -5 L18 0 L5 5 L0 18 L-5 5 L-18 0 L-5 -5Z" fill="#ffd23f" stroke="#7a4a00" stroke-width="3"/></g>`}).join('');
SC.heat=(u,p,o)=>{let s=ZHARA_DEFS+hotField(u);
 if(o.shade){s+=`<ellipse cx="400" cy="600" rx="260" ry="50" fill="#5a4a20" opacity=".45"/>`+lonetree(330,600,1,'#5a8a3a')}
 if(o.car&&o.inside){s+=`<rect width="${W}" height="${H}" fill="#9fd3ff" opacity=".25"/>`+carG(640,560,1.4)+`<g transform="translate(560 470)">${smallB(timurBust,u,0,0,.24,'happy')}</g><g transform="translate(720 470)">${smallB(grandpaBust,u,0,0,.24,'happy')}</g>`+pop(u,.4,T(640,150,'ПРОХЛАДНО!',100,'#7fd0ff','middle',14),640,120);return s}
 if(o.car){s+=carG(mix(1500,960,ease(u/2.5)),600,1)+smallB(timurBust,u,420,480,.4,'wow');return s}
 if(o.bike){const x=mix(-100,900,(u*.12)%1);s+=bikeG(x,620,.7)+smallB(timurBust,u,x,470,.36,'happy')+sweat(u,x+60,330,.8);return s}
 if(o.shade){s+=smallB(timurBust,u,440,500,.42,o.phone||o.wait?'think':'scared')+sweat(u,500,330,.9);
  if(o.phone) s+=phoneBox(T(0,10,'📞',90,'#fff','middle',0),700,420,.4);
  if(!o.wait&&!o.phone) s+=pop(u,.5,T(880,200,'В ТЕНЬ!',96,'#2ad46a','middle',14),880,170);
  return s}
 const mood=o.dizzy||o.empty?'scared':'think';
 s+=`<g transform="${o.dizzy?`rotate(${Math.sin(u*2.4)*4} 640 480)`:''}">${smallB(timurBust,u,640,480,.5,mood)}</g>`+sweat(u,720,300);
 if(o.dizzy) s+=spinStars(u,640,250)+`<rect width="${W}" height="${H}" fill="#ff6a00" opacity="${(.12+.1*Math.sin(u*3)).toFixed(2)}"/>`;
 if(o.empty){const sh=Math.sin(u*14)*10;s+=`<g transform="rotate(${180+sh} 900 380)">${bottleG(900,380,.8,0)}</g>`+(Math.sin(u*2)>0?`<path d="M900 520 q-8 14 0 20 q8 -6 0 -20Z" fill="#7fd0ff"/>`:'')+pop(u,.8,T(900,230,'ПУСТО!',70,'#ff3b30','middle',10),900,210)}
 return s};
