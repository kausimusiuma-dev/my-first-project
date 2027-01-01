// Episode 10 «Тимур попал в грозу»: field / storm scenes (SC.storm), grandpa, lightning.
const GROZA_DEFS=`<defs>
<linearGradient id="gSun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa8ff"/><stop offset="1" stop-color="#d8f0ff"/></linearGradient>
<linearGradient id="gStorm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1e30"/><stop offset=".6" stop-color="#3a4258"/><stop offset="1" stop-color="#6a7088"/></linearGradient>
<linearGradient id="gHalf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4aa8ff"/><stop offset=".45" stop-color="#8ab8e8"/><stop offset=".7" stop-color="#3a4258"/><stop offset="1" stop-color="#1a1e30"/></linearGradient>
<linearGradient id="hatGp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a4a"/><stop offset="1" stop-color="#4a3420"/></linearGradient>
<linearGradient id="jacketGp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7aa070"/><stop offset=".5" stop-color="#4a7040"/><stop offset="1" stop-color="#22381c"/></linearGradient>
</defs>`;
// Grandpa: brown cap, green jacket, grey moustache
const grandpaBust=(mood='happy',blink=1)=>recol(timurBust(mood,'#ffd0a0',-1,blink,'<path d="M-60 40 Q-30 20 0 34 Q30 20 60 40 Q40 58 0 48 Q-40 58 -60 40Z" fill="#d8d8d8" stroke="#7a7a7a" stroke-width="4"/>'),[['url(#hat)','url(#hatGp)'],['url(#cuff)','url(#hatGp)'],['url(#jacket)','url(#jacketGp)'],['#c4510e','#4a3420'],['#a33f08','#3a2410'],['#5a1f04','#20140a'],['url(#pom)','#6a4a2a'],['#0b1a4a','#1a2a14'],['#1a3fa8','#2a4a20']]);
const bolt=(x,y,h=420,w=14,seed=1)=>{let p=`M${x} ${y}`,cx=x,cy=y;for(let i=1;i<=7;i++){cx+=((i*seed*37)%60)-30;cy+=h/7;p+=` L${cx} ${cy}`}
 return `<path d="${p}" stroke="#fff6a0" stroke-width="${w*2.4}" fill="none" opacity=".35" stroke-linejoin="round"/><path d="${p}" stroke="#fff" stroke-width="${w}" fill="none" stroke-linejoin="round"/>`};
const flashAt=(u,ts)=>ts.some(t=>u>t&&u<t+.18);
const cloudG=(x,y,s,c='#2a2e40')=>`<g transform="translate(${x} ${y}) scale(${s})" fill="${c}"><circle cx="-110" cy="20" r="80"/><circle cx="0" cy="-20" r="110"/><circle cx="120" cy="10" r="90"/><circle cx="220" cy="40" r="60"/><rect x="-190" y="20" width="470" height="80" rx="40"/></g>`;
const rainG=(u,n=70,op=.6)=>Array.from({length:n},(_,i)=>{const q=(u*1.6+i/n*3)%1,x=(i*97)%1320-20;return `<path d="M${x-q*60} ${q*760-40} l-14 40" stroke="#a8c8ff" stroke-width="4" opacity="${op}"/>`}).join('');
const bikeG=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="none" stroke="#1a2a4a" stroke-width="10"><circle cx="-90" cy="0" r="60"/><circle cx="90" cy="0" r="60"/><path d="M-90 0 L-20 -80 L60 -80 L90 0 M-20 -80 L0 0 L60 -80 M60 -80 L70 -120 M50 -120 h40" stroke="#ff3b30"/><path d="M-30 -96 h40" stroke="#222" stroke-width="14"/></g>`;
const lonetree=(x,y,s=1,c='#3a7a3a')=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-22" y="-200" width="44" height="210" fill="#5a3a22" stroke="#2a1a0a" stroke-width="6"/><circle cx="0" cy="-260" r="120" fill="${c}" stroke="#123a12" stroke-width="7"/><circle cx="-90" cy="-200" r="80" fill="${c}" stroke="#123a12" stroke-width="7"/><circle cx="90" cy="-200" r="84" fill="${c}" stroke="#123a12" stroke-width="7"/></g>`;
const hut=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-90" y="-110" width="180" height="110" fill="#d8b070" stroke="#5a3a10" stroke-width="6"/><path d="M-120 -110 L0 -200 L120 -110Z" fill="#a83a2a" stroke="#4a1a0a" stroke-width="6"/><rect x="-24" y="-70" width="48" height="70" fill="#5a3a22"/><rect x="40" y="-80" width="36" height="34" fill="#ffd86a" stroke="#5a3a10" stroke-width="4"/></g>`;
const carG=(x,y,s=1,lights=0)=>`<g transform="translate(${x} ${y}) scale(${s})">${lights?`<path d="M-200 -30 L-560 -120 L-560 80Z" fill="#fff6c0" opacity=".35"/>`:''}<path d="M-200 -20 Q-200 -70 -150 -80 L-90 -150 H90 L150 -80 Q200 -70 200 -20 V20 H-200Z" fill="#2a6ad8" stroke="#0a1a4a" stroke-width="8"/><path d="M-70 -138 H-10 V-84 H-120Z M10 -138 H70 L120 -84 H10Z" fill="#bfe6ff" stroke="#0a1a4a" stroke-width="5"/><circle cx="-110" cy="20" r="42" fill="#222" stroke="#000" stroke-width="6"/><circle cx="110" cy="20" r="42" fill="#222" stroke="#000" stroke-width="6"/><circle cx="-110" cy="20" r="16" fill="#aaa"/><circle cx="110" cy="20" r="16" fill="#aaa"/><rect x="-206" y="-40" width="24" height="18" rx="4" fill="#fff6a0"/></g>`;
const field=(tone,u)=>{const sky={sun:'gSun',half:'gHalf',storm:'gStorm'}[tone];
 return `<rect width="${W}" height="${H}" fill="url(#${sky})"/>`+(tone==='sun'?`<circle cx="1080" cy="120" r="60" fill="#ffe66a"/>`:'')+
  `<path d="M0 420 Q200 370 420 400 Q700 350 980 395 Q1150 370 1280 400 V720 H0Z" fill="${tone==='storm'?'#3a5a34':'#6aa848'}"/><path d="M0 500 Q400 470 800 500 Q1050 520 1280 490 V720 H0Z" fill="${tone==='storm'?'#2e4a2a':'#5a9a3c'}"/>`+
  Array.from({length:30},(_,i)=>`<path d="M${(i*137)%1280} ${560+(i*53)%150} l-6 -22 M${(i*137)%1280} ${560+(i*53)%150} l6 -24" stroke="${tone==='storm'?'#1e3a1a':'#3a7a2a'}" stroke-width="5"/>`).join('')};
SC.storm=(u,p,o)=>{let s=GROZA_DEFS;const tone=o.sun?(o.clouds?'half':'sun'):'storm';s+=field(tone,u);
 if(o.clouds&&o.sun) s+=cloudG(mix(1150,1050,u/6),160,1.1)+cloudG(mix(1350,1250,u/6),110,.9,'#1e2232');
 else if(tone==='storm') s+=cloudG(200,40,1.2)+cloudG(800,20,1.4,'#1e2232')+cloudG(1250,60,1)+cloudG(500,90,.9,'#232838');
 const fl=o.flash?(o.clouds?[.8]:[.15,1.4,3.2]):(o.tree?[.9]:o.rain||o.crouch?[1.6,4]:[]);
 const on=flashAt(u,fl);
 if(o.house) s+=hut(1100,470,.7);
 if(o.tree){s+=lonetree(820,520,1.1);if(u>.9)s+=bolt(840,0,280,16,3)+`<g opacity="${Math.max(0,1-(u-.9)*.8).toFixed(2)}"><circle cx="820" cy="270" r="140" fill="#fff6a0" opacity=".5"/></g>`}
 if(o.bike) s+=bikeG(mix(-100,900,(u*.12)%1),600,.7);
 const tx=o.crouch?640:o.car?380:o.tree?380:o.house?440:640, ty=o.crouch?560:o.bike?470:480, mood=o.sun&&!o.clouds?'happy':(o.clouds&&!o.flash?'think':o.car&&o.inside?'happy':'scared');
 if(o.car&&o.inside){s+=carG(640,560,1.4)+`<g transform="translate(560 470)">${smallB(timurBust,u,0,0,.24,'happy')}</g><g transform="translate(720 470)">${smallB(grandpaBust,u,0,0,.24,'happy')}</g>`+pop(u,.4,T(640,150,'БЕЗОПАСНО!',100,'#2ad46a'),640,120)}
 else if(o.car){s+=carG(mix(1500,900,ease(u/2.5)),580,1,1)+smallB(timurBust,u,tx,ty,.4,'wow')}
 else if(o.crouch){s+=`<g transform="translate(${tx} ${ty})">`+smallB(timurBust,u,0,0,.42,'scared')+`<circle cx="-110" cy="-10" r="34" fill="#f2c39e" stroke="#7a4a2a" stroke-width="6"/><circle cx="110" cy="-10" r="34" fill="#f2c39e" stroke="#7a4a2a" stroke-width="6"/><ellipse cx="0" cy="130" rx="150" ry="30" fill="#1a2a14" opacity=".5"/></g>`+(o.rain?'':pop(u,.5,T(640,150,'ПОЗА ГРОЗЫ',96,'#ffd23f'),640,120))}
 else if(!o.bike) s+=`<g transform="${on?shake(u,6):''}">${smallB(timurBust,u,tx,ty,o.tree||o.house?.4:.5,mood)}</g>`;
 else s+=smallB(timurBust,u,mix(-100,900,(u*.12)%1),460,.36,'happy');
 if(fl.length&&!o.tree){const t=fl.find(t=>u>t&&u<t+.18);if(t!==undefined) s+=bolt(o.flash&&!o.clouds?900:1100,0,440,14,Math.round(t*10)+2)}
 if(o.rain||(tone==='storm'&&!o.inside&&!o.clouds)) s+=rainG(u,o.rain?90:40,o.rain?.7:.4);
 if(on) s+=`<rect width="${W}" height="${H}" fill="#fff" opacity=".55"/>`;
 if(o.clouds&&o.flash&&u>.8) s+=pop(u,1.8,T(640,160,'БА-БАХ!',110,'#ffd23f','middle',14),640,130);
 return s};
