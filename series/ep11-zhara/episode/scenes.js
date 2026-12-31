// Episode 6 «Свет пропал на неделю»: all scenes are pure SVG (1280x720), drawn as functions of time.
// Each scene: SC.name(u, p, o) -> svg string. u = seconds into shot, p = 0..1 progress, o = options from script.
const W=1280,H=720;
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)), lin=x=>clamp(x,0,1), ease=x=>{x=lin(x);return x*x*(3-2*x)};
const eOut=x=>{x=lin(x);return 1-Math.pow(1-x,3)}, back=x=>{x=lin(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const mix=(a,b,k)=>a+(b-a)*k;
const pop=(u,at,el,cx=0,cy=0)=>{const k=back((u-at)/.35);return k<=0?'':`<g transform="translate(${cx} ${cy}) scale(${k}) translate(${-cx} ${-cy})" opacity="${lin((u-at)/.15)}">${el}</g>`};
const fade=(u,at,el,d=.4)=>{const k=lin((u-at)/d);return k<=0?'':`<g opacity="${k}">${el}</g>`};
const T=(x,y,txt,size,fill='#fff',anchor='middle',sw=null)=>`<text x="${x}" y="${y}" font-family="Rubik" font-weight="900" font-size="${size}" fill="${fill}" text-anchor="${anchor}" stroke="#000" stroke-width="${sw??size/7}" paint-order="stroke" stroke-linejoin="round">${txt}</text>`;
const snowfall=(t,n,w,h,sp=1,seed=1,op=1)=>Array.from({length:n},(_,i)=>{const s=30+((i*seed)%7)*14;const x=((i*137+seed*31)%w)+Math.sin(t*.8+i)*14,y=(((i*71+seed*13)%h)+t*s*sp)%h;return `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${1.2+(i%4)*.9}" fill="#fff" opacity="${((.35+(i%5)/9)*op).toFixed(2)}"/>`}).join('');
const breath=(t,x,y,dir=-1,a=.38)=>Array.from({length:3},(_,k)=>{const ph=((t*.55+k/3)%1);return `<circle cx="${x+dir*ph*120}" cy="${y-ph*70}" r="${14+ph*40}" fill="#fff" opacity="${(a*(1-ph)).toFixed(3)}" filter="url(#soft)"/>`}).join('');
const steamW=(t,x,y,n=2,h=50,a=.5)=>Array.from({length:n},(_,k)=>{const ph=(t*.45+k/n)%1;return `<path d="M${x-6+k*10} ${y-ph*h} q10 -14 0 -28" stroke="#fff" stroke-width="5" fill="none" opacity="${(a*(1-ph)).toFixed(2)}" stroke-linecap="round"/>`}).join('');
const blinkAt=u=>{const c=(u+.7)%3.4;return c<.12?Math.abs(c-.06)/.06:1};
const timur=(x,y,s,mood,u,o={})=>`<g transform="translate(${x} ${y+(o.bob??Math.sin(u*2.2)*4)}) scale(${s}) rotate(${o.rot||0})">${timurBust(mood,o.rim||'#9fd3ff',o.ws??-1,blinkAt(u),o.extra||'')}${o.after||''}</g>`;
const shake=(u,a)=>`translate(${(Math.sin(u*61)*a).toFixed(1)} ${(Math.cos(u*53)*a).toFixed(1)})`;
const stampX=(u,at,x,y,s=1)=>{const k=lin((u-at)/.18);if(k<=0)return'';const sc=1+(1-k)*1.6;return `<g transform="translate(${x} ${y}) scale(${s*sc}) rotate(-8)" opacity="${k}"><circle r="92" fill="none" stroke="#ff2a2a" stroke-width="16"/><path d="M-56 -56 L56 56 M56 -56 L-56 56" stroke="#ff2a2a" stroke-width="22" stroke-linecap="round"/></g>`};
const stampOK=(u,at,x,y,s=1)=>{const k=lin((u-at)/.18);if(k<=0)return'';const sc=1+(1-k)*1.6;return `<g transform="translate(${x} ${y}) scale(${s*sc}) rotate(-6)" opacity="${k}"><circle r="92" fill="#1faa4b" stroke="#0b5a24" stroke-width="10"/><path d="M-46 4 L-12 38 L50 -34" stroke="#fff" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`};
const grannyBust=(u,mood='happy')=>{const bl=blinkAt(u+1.3);return `<g>
 <path d="M-200 420 Q-210 220 -120 170 Q0 140 120 170 Q210 220 200 420Z" fill="#7a3f86" stroke="#2a0f30" stroke-width="8"/>
 <path d="M-200 420 Q-210 220 -120 170 Q0 140 120 170 Q210 220 200 420Z" filter="url(#knit)" fill="#000"/>
 <path d="M-130 178 Q0 300 130 178 L110 230 Q0 330 -110 230Z" fill="#c9506a" stroke="#4a1020" stroke-width="6"/>
 <g fill="#f2c8d4" opacity=".7">${[-90,-50,-10,30,70].map((x,i)=>`<circle cx="${x+10}" cy="${215+(i%2)*28}" r="8"/>`).join('')}</g>
 <ellipse cx="0" cy="150" rx="66" ry="20" fill="#b07858"/>
 <ellipse cx="0" cy="6" rx="138" ry="150" fill="url(#skin)" stroke="#3a1c10" stroke-width="8"/>
 <path d="M-140 -10 Q-150 -150 0 -160 Q150 -150 140 -10 Q120 -90 0 -100 Q-120 -90 -140 -10Z" fill="#d8d8e2" stroke="#6a6a7a" stroke-width="7"/>
 <circle cx="0" cy="-170" r="52" fill="#e4e4ec" stroke="#6a6a7a" stroke-width="7"/><path d="M-30 -190 Q0 -210 30 -190" stroke="#a8a8b8" stroke-width="6" fill="none"/>
 <ellipse cx="-62" cy="54" rx="26" ry="14" fill="#ff8f8f" opacity=".55"/><ellipse cx="62" cy="54" rx="26" ry="14" fill="#ff8f8f" opacity=".55"/>
 <g stroke="#3a1c10" stroke-width="5" fill="#fff"><ellipse cx="-50" cy="4" rx="22" ry="${22*bl}"/><ellipse cx="50" cy="4" rx="22" ry="${22*bl}"/></g>
 ${bl>.4?'<circle cx="-46" cy="6" r="10" fill="#3a2a1a"/><circle cx="54" cy="6" r="10" fill="#3a2a1a"/><circle cx="-42" cy="2" r="4" fill="#fff"/><circle cx="58" cy="2" r="4" fill="#fff"/>':''}
 <g fill="none" stroke="#8a6a2a" stroke-width="6"><circle cx="-50" cy="4" r="36"/><circle cx="50" cy="4" r="36"/><path d="M-14 0 Q0 -8 14 0"/></g>
 <path d="M-86 -40 Q-60 -52 -30 -44 M86 -40 Q60 -52 30 -44" stroke="#9a9aa8" stroke-width="8" fill="none" stroke-linecap="round"/>
 <path d="M-6 30 Q6 46 -8 52" stroke="#b56a4a" stroke-width="6" fill="none"/>
 ${mood==='happy'?'<path d="M-40 82 Q0 118 40 82" stroke="#6e1f16" stroke-width="9" fill="none" stroke-linecap="round"/>':'<ellipse cx="0" cy="88" rx="18" ry="14" fill="#6e1f16"/>'}
 <path d="M-100 60 Q-96 80 -84 92 M100 60 Q96 80 84 92" stroke="#d4a084" stroke-width="5" fill="none"/>
 </g>`};
const cat=(u,s=1)=>`<g transform="scale(${s})"><ellipse cx="0" cy="${Math.sin(u*1.6)*2}" rx="110" ry="58" fill="#8a8a96" stroke="#2a2a34" stroke-width="7"/>
 <path d="M-40 -20 Q0 -40 40 -20" stroke="#5a5a68" stroke-width="10" fill="none"/><path d="M-10 -40 Q10 -50 30 -40" stroke="#5a5a68" stroke-width="10" fill="none"/>
 <path d="M90 20 Q150 30 120 -20" stroke="#8a8a96" stroke-width="24" fill="none" stroke-linecap="round"/>
 <g transform="translate(-90 -10)"><circle r="44" fill="#9a9aa6" stroke="#2a2a34" stroke-width="7"/><path d="M-36 -24 L-30 -66 L-6 -38Z M36 -24 L30 -66 L6 -38Z" fill="#9a9aa6" stroke="#2a2a34" stroke-width="6" stroke-linejoin="round"/>
 <path d="M-22 0 q8 6 16 0 M6 0 q8 6 16 0" stroke="#2a2a34" stroke-width="5" fill="none"/><path d="M-4 14 l4 4 l4 -4" stroke="#c46a7a" stroke-width="5" fill="none"/>
 <path d="M-50 14 l-30 -4 M-50 22 l-30 6 M50 14 l30 -4 M50 22 l30 6" stroke="#2a2a34" stroke-width="3"/></g>
 <text x="40" y="${-70-((u*30)%40)}" font-family="Rubik" font-weight="900" font-size="26" fill="#cfe0ff" opacity="${.8-((u*30)%40)/50}">z</text></g>`;
const thermo=(x,y,val,minV=-50,maxV=40,h=300,label=true)=>{const k=(val-minV)/(maxV-minV),fy=h-k*h,col=val<=0?'#3aa0ff':val<30?'#ff9a2a':'#ff3b30';return `<g transform="translate(${x} ${y})"><rect x="-26" y="-20" width="52" height="${h+40}" rx="26" fill="#f4f8ff" stroke="#1a2a4a" stroke-width="7"/>
 <rect x="-10" y="${fy}" width="20" height="${h-fy+10}" fill="${col}"/><circle cx="0" cy="${h+34}" r="38" fill="${col}" stroke="#1a2a4a" stroke-width="7"/>
 ${Array.from({length:10},(_,i)=>`<path d="M14 ${i*h/9} l14 0" stroke="#1a2a4a" stroke-width="4"/>`).join('')}
 ${label?T(56,fy+16,(val>0?'+':val<0?'−':'')+Math.abs(Math.round(val))+'°',58,col,'start',9):''}</g>`};
const phoneG=(inner,s=1)=>`<g transform="scale(${s})"><rect x="-130" y="-250" width="260" height="500" rx="40" fill="#1a1d26" stroke="#000" stroke-width="8"/><rect x="-112" y="-220" width="224" height="440" rx="18" fill="#0e1830"/><rect x="-30" y="-238" width="60" height="10" rx="5" fill="#333"/>${inner}</g>`;
const battery=(pct)=>{const col=pct>50?'#2ad46a':pct>20?'#ffc23a':'#ff3b30';return `<g><rect x="-80" y="-60" width="160" height="90" rx="14" fill="none" stroke="#fff" stroke-width="9"/><rect x="80" y="-30" width="14" height="30" rx="4" fill="#fff"/><rect x="-68" y="-48" width="${136*pct/100}" height="66" rx="6" fill="${col}"/>${T(0,110,Math.round(pct)+'%',64,col,'middle',8)}</g>`};
const bubble=(x,y,w,txt,col='#2a4a8a',right=false)=>`<g transform="translate(${x} ${y})"><rect x="${right?-w:0}" y="-30" width="${w}" height="52" rx="18" fill="${col}"/><text x="${right?-w+16:16}" y="4" font-family="Nunito" font-weight="900" font-size="22" fill="#fff">${txt}</text></g>`;
const kettle=(u)=>`<g><path d="M-60 0 Q-70 -110 0 -116 Q70 -110 60 0Z" fill="#e8eef6" stroke="#3a4a5a" stroke-width="7"/><path d="M-40 -116 Q0 -170 40 -116" stroke="#3a4a5a" stroke-width="10" fill="none"/>
 <path d="M60 -60 L110 -96 L104 -70 L64 -30Z" fill="#e8eef6" stroke="#3a4a5a" stroke-width="6"/><rect x="-66" y="-6" width="132" height="20" rx="6" fill="#3a4a5a"/><circle cx="-30" cy="-50" r="7" fill="#ff5a3a"/>${steamW(u,108,-104,3,80,.7)}</g>`;
const mug=(u,col='#e8e0d0')=>`<g><rect x="-26" y="0" width="52" height="46" rx="8" fill="${col}" stroke="#5a4a3a" stroke-width="4"/><path d="M26 10 q18 0 18 14 q0 14 -18 14" stroke="#5a4a3a" stroke-width="6" fill="none"/>${steamW(u,0,-4,2,50,.6)}</g>`;
const flame=(u,s=1,blue=false)=>{const f=1+Math.sin(u*13)*.08+Math.sin(u*7.3)*.06;return `<g transform="scale(${s} ${s*f})"><path d="M0 -48 Q${20+Math.sin(u*9)*4} -14 0 4 Q${-20+Math.sin(u*9)*4} -14 0 -48Z" fill="${blue?'#4aa8ff':'#ffc94a'}"/><path d="M0 -30 Q9 -10 0 0 Q-9 -10 0 -30Z" fill="${blue?'#d8f0ff':'#fff6c8'}"/></g>`};
const candle=(u)=>`<g><circle cx="0" cy="-20" r="${120*(1+Math.sin(u*13)*.05)}" fill="url(#candleL)"/><rect x="-18" y="0" width="36" height="90" rx="6" fill="#f4ead2" stroke="#6b4a2a" stroke-width="4"/>${flame(u)}</g>`;
const coCloud=(u,a=1)=>Array.from({length:7},(_,i)=>{const ph=(u*.25+i/7)%1;return `<circle cx="${Math.sin(i*2.1+u)*90}" cy="${-ph*220}" r="${30+ph*50}" fill="#7a7a86" opacity="${(.45*a*Math.sin(ph*Math.PI)).toFixed(2)}" filter="url(#soft)"/>`}).join('');
const hand=(u,warm=false)=>`<g><rect x="0" y="-38" width="260" height="76" rx="30" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="7"/><path d="M10 -34 Q-60 -44 -96 -20 Q-110 0 -96 18 Q-60 40 10 34Z" fill="#f6c39e" stroke="#3a1c10" stroke-width="7"/>
 <path d="M-90 -8 L-40 -8 M-92 8 L-40 8" stroke="#c98a6a" stroke-width="5"/>${warm?'':`<g stroke="#9fd3ff" stroke-width="5" opacity="${.5+.5*Math.sin(u*20)}"><path d="M-120 -40 l-14 -10 M-126 0 l-18 0 M-120 40 l-14 10"/></g>`}</g>`;
const radiatorG=(w,h,frost,warm,u)=>`<g>${Array.from({length:Math.round(w/52)},(_,i)=>`<rect x="${i*52}" y="0" width="44" height="${h}" rx="18" fill="url(#metal)" stroke="#4a5568" stroke-width="3"/>`).join('')}
 <rect x="-6" y="${h*.12}" width="${w}" height="16" fill="#8a96a8"/><rect x="-6" y="${h*.82}" width="${w}" height="16" fill="#8a96a8"/>
 ${warm?`<rect x="-6" y="0" width="${w}" height="${h}" rx="18" fill="#ff7a2a" opacity="${.18+.06*Math.sin(u*3)}"/>`+Array.from({length:6},(_,k)=>{const ph=(u*.5+k/6)%1;return `<path d="M${20+k*w/6} ${-ph*160} q20 -20 0 -40 q-20 -20 0 -40" stroke="#ffb46a" stroke-width="6" fill="none" opacity="${(.6*(1-ph)).toFixed(2)}"/>`}).join(''):''}
 ${frost>0?`<g opacity="${frost}">${Array.from({length:Math.round(w/52)},(_,i)=>`<path d="M${4+i*52} 0 h36 v${10+(i%3)*8} q-18 8 -36 0Z" fill="#eef8ff"/><g stroke="#eef8ff" stroke-width="3">${[0,1,2].map(j=>`<path d="M${10+i*52+j*12} ${h*.3+j*40} l6 -8 l6 8 m-6 -8 v14"/>`).join('')}</g>`).join('')}</g>`:''}</g>`;

// shared room background (window with night city, curtains, floor). phase: dark|cozy|cool|morning
function roomBg(u,o){
 const ph=o.phase||'cool', morn=ph==='morning', lit=ph==='cozy'||morn, warm=lit||(ph==='dark'&&!o.cold);
 return `<rect width="${W}" height="${H}" fill="url(#wall)"/><rect width="${W}" height="${H}" fill="url(#paper)"/>
<g transform="translate(560 50)"><svg width="560" height="440" overflow="hidden"><rect width="560" height="440" fill="url(#${morn?'dawnS':'nightS'})"/>
 ${morn?'<circle cx="420" cy="330" r="60" fill="#ffd27a"/><circle cx="420" cy="330" r="140" fill="#ffb05a" opacity=".3" filter="url(#soft)"/>':'<circle cx="430" cy="80" r="34" fill="#e8f0ff"/><circle cx="430" cy="80" r="70" fill="#cfe0ff" opacity=".18" filter="url(#soft)"/>'}
 ${lit?CITY:CITYD}<g>${snowfall(u,80,560,440,1,3)}</g></svg>
 <image href="frost.png" width="560" height="440" opacity="${o.frost??(warm?.35:.95)}"/>
 <rect x="-18" y="-18" width="596" height="476" fill="none" stroke="#d9d2c4" stroke-width="30"/>
 <rect x="272" y="0" width="16" height="440" fill="#d9d2c4"/><rect x="0" y="190" width="560" height="14" fill="#d9d2c4"/>
 <rect x="-40" y="452" width="640" height="26" rx="6" fill="#cfc6b6"/><rect x="-40" y="474" width="640" height="10" fill="#000" opacity=".3"/>
 ${warm?'':`<g fill="#eaf6ff">${[30,90,170,250,330,410,500].map((x,i)=>`<path d="M${x} 478 l6 ${18+i%3*10} l6 ${-18-i%3*10}Z"/>`).join('')}</g>`}
</g>
<rect x="560" y="50" width="560" height="440" fill="url(#${morn?'sunL':'coldL'})"/>
${o.curtainClosed?`<g transform="translate(0 ${-(1-eOut(o.cc??1))*480})"><path d="M540 30 L1140 30 L1150 500 Q840 520 530 500Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/><g stroke="#e9c27a" stroke-width="6" opacity=".45" fill="none"><path d="M560 160 H1120 M560 300 H1120 M560 430 H1120"/></g></g>`:''}
<path d="M500 20 Q540 260 510 520 L590 520 Q560 260 600 20Z" fill="url(#curtain)"/><path d="M1180 20 Q1140 260 1170 520 L1090 520 Q1120 260 1080 20Z" fill="url(#curtain)"/>
<rect x="480" y="12" width="720" height="14" rx="7" fill="#6a5a48"/>
<rect y="560" width="${W}" height="160" fill="url(#floor)"/>${FLOORL}
<g transform="translate(640 500)">${radiatorG(440,80,warm?0:1,lit,u)}<text x="370" y="44" font-family="Rubik" font-weight="900" font-size="22" fill="${lit?'#c4300a':warm?'#8a6a4a':'#2a6ad0'}">${lit?'+60°':warm?'+18°':'0°'}</text></g>
<g transform="translate(60 150)"><rect width="300" height="14" fill="#4a3020"/>${BOOKS}<rect y="140" width="300" height="14" fill="#4a3020"/><path d="M60 140 L80 80 L140 80 L160 140Z" fill="${ph==='cozy'?'#ffd27a':'#3a3448'}"/><circle cx="110" cy="72" r="14" fill="#5a5a6a"/>${ph==='cozy'?'<circle cx="110" cy="120" r="160" fill="url(#candleL)" opacity=".8"/>':''}</g>
<path d="M120 560 L460 560 L440 590 L140 590Z" fill="#5a3a24"/><rect x="150" y="590" width="20" height="130" fill="#3a2414"/><rect x="410" y="590" width="20" height="130" fill="#3a2414"/>
${ph==='dark'||ph==='cool'?`<g transform="translate(230 520) scale(.5)">${jarLamp(u)}</g>`:''}
<g transform="translate(350 520)">${mug(u)}</g>`;
}
const CITY=Array.from({length:10},(_,i)=>{const x=i*58-10,h=120+((i*37)%7)*26;return `<rect x="${x}" y="${440-h}" width="54" height="${h}" fill="#081634"/>`+Array.from({length:8},(_,j)=>`<rect x="${x+8+(j%2)*24}" y="${440-h+12+Math.floor(j/2)*28}" width="12" height="14" fill="${(i*3+j)%5?'#0d1d40':'#ffd27a'}"/>`).join('')}).join('');
const CITYD=CITY.replace(/#ffd27a/g,'#0d1d40');
const jarLamp=u=>`<g><circle cx="0" cy="-60" r="${200*(1+Math.sin(u*3)*.02)}" fill="#fff6c8" opacity=".22" filter="url(#soft)"/><rect x="-55" y="-170" width="110" height="170" rx="30" fill="#cfe8ff" opacity=".85" stroke="#4a6a8a" stroke-width="7"/><rect x="-24" y="-210" width="48" height="42" rx="8" fill="#2a8aff" stroke="#0a2a5a" stroke-width="6"/><ellipse cx="0" cy="-80" rx="46" ry="70" fill="#fffbe0" opacity=".9" filter="url(#soft)"/><rect x="-40" y="0" width="80" height="34" rx="8" fill="#2a2d38" stroke="#000" stroke-width="6"/></g>`;
const FLOORL=Array.from({length:7},(_,i)=>`<path d="M0 ${580+i*22} L${W} ${580+i*22}" stroke="#000" stroke-opacity=".25" stroke-width="2"/>`).join('');
const BOOKS=Array.from({length:9},(_,i)=>`<rect x="${10+i*30}" y="${-60-(i%3)*12}" width="24" height="${60+(i%3)*12}" fill="${['#8a3a2a','#2a5a8a','#c49a2a','#3a6a3a','#6a3a6a'][i%5]}"/>`).join('');

const SC={};
SC.room=(u,p,o)=>{const ph=o.phase||'cool',cold=ph==='cool'||(ph==='dark'&&o.cold),mood=o.mood||'scared';
 return roomBg(u,o)+`<path d="M500 720 Q520 600 620 590 L1030 590 Q1120 600 1120 720Z" fill="#3a2a44"/><ellipse cx="800" cy="700" rx="360" ry="40" fill="#000" opacity=".45" filter="url(#soft)"/>
 ${timur(800,400,.82,mood,u,{bob:Math.sin(u*2.2)*4+(cold?Math.sin(u*40)*1.5:0),after:cold?`<path d="M-270 470 Q-280 230 -160 170 Q-60 205 0 255 Q60 205 160 170 Q280 230 270 470Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/><g stroke="#e9c27a" stroke-width="6" opacity=".45" fill="none">${[290,340,390].map(y=>`<path d="M-240 ${y} L-70 ${y} M70 ${y} L240 ${y}"/>`).join('')}</g><path d="M-62 290 Q0 ${246+Math.sin(u*10)*3} 62 290" fill="#f6c39e" stroke="#3a1c10" stroke-width="7"/>`:ph==='cozy'?`<g transform="translate(0 250)"><path d="M-70 40 Q-60 -10 -20 0 M70 40 Q60 -10 20 0" stroke="#f6c39e" stroke-width="40" stroke-linecap="round"/><g transform="translate(0 -40) scale(1.6)">${mug(u,'#ff8a5a')}</g></g>`:''})}
 ${cold?breath(u,700,440,-1,ph==='dark'?.38:.28):''}
 ${ph==='morning'?`<rect width="${W}" height="${H}" fill="#ffb060" opacity=".08"/>`:''}${ph==='cozy'?`<rect width="${W}" height="${H}" fill="#ff9a3c" opacity=".07"/>`:''}${cold?`<rect width="${W}" height="${H}" fill="#2a5aff" opacity="${ph==='dark'?.05:.1}"/>`:''}${ph==='dark'?`<rect width="${W}" height="${H}" fill="#02040c" opacity=".38"/><circle cx="230" cy="440" r="260" fill="url(#candleL)" opacity=".55"/>`:''}`};

SC.street=(u,p,o)=>{const dawn=o.dawn,burst=o.burst,dark=o.dark||o.sparks&&u>1.1;
 const blds=[[0,260,'#0c1a3a'],[230,200,'#0f2148'],[430,300,'#0a1834'],[700,230,'#0e1f44'],[930,280,'#0b1938'],[1120,210,'#0f2148']];
 return `<rect width="${W}" height="${H}" fill="url(#${dawn?'dawnS':'nightS'})"/>
 ${dawn?'<circle cx="1000" cy="470" r="70" fill="#ffd27a" opacity=".9"/>':'<circle cx="1080" cy="110" r="38" fill="#e8f0ff"/>'}
 ${blds.map(([x,h,c],i)=>`<rect x="${x}" y="${520-h}" width="${i==5?170:200}" height="${h}" fill="${c}"/>`+Array.from({length:Math.floor(h/40)*4},(_,j)=>`<rect x="${x+18+(j%4)*44}" y="${520-h+18+Math.floor(j/4)*40}" width="22" height="22" fill="${dark||(i*7+j*3)%6?'#13244e':'#ffd27a'}" opacity=".9"/>`).join('')).join('')}
 ${poles(u,o,dark)}
 <rect y="520" width="${W}" height="200" fill="#dfe8f4"/><rect y="520" width="${W}" height="200" fill="#5a7ab0" opacity=".35"/>
 <path d="M0 600 Q640 570 ${W} 600 L${W} 660 Q640 630 0 660Z" fill="#9aa8bc"/>
 ${!o.steam?'':[150,600].map((x,i)=>{const amt=(o.steam||1)*(burst?1.6:1);return Array.from({length:7},(_,k)=>{const ph2=(u*.35+k/7)%1;return `<circle cx="${x+300*i+Math.sin(k*3+u)*30}" cy="${610-ph2*380*amt}" r="${30+ph2*90*amt}" fill="#e8eef8" opacity="${(.5*(1-ph2)).toFixed(2)}" filter="url(#soft)"/>`}).join('')}).join('')}
 ${burst?`<g transform="translate(450 615) ${shake(u,6*(1-lin(u/1.5)))}"><path d="M-60 0 L-20 -10 L0 8 L30 -6 L70 4" stroke="#222" stroke-width="8" fill="none"/>${Array.from({length:12},(_,k)=>{const ph2=(u*1.6+k/12)%1;return `<circle cx="${Math.sin(k*1.7)*160*ph2}" cy="${-ph2*300+ph2*ph2*200}" r="${8+ph2*14}" fill="#cfe6ff" opacity="${(1-ph2).toFixed(2)}"/>`}).join('')}</g>${T(450,250,'БАХ!',110,'#ffd23f','middle',14).replace('<text','<text opacity="'+lin(1-(u-1)/.5)+'"')}`:''}
 ${o.trucks?`<g transform="translate(${mix(1500,760,eOut(u/1.6))} 540)"><rect x="0" y="-130" width="300" height="130" rx="12" fill="#ff7a1a" stroke="#4a2008" stroke-width="7"/><rect x="200" y="-110" width="80" height="60" rx="8" fill="#9fd3ff" stroke="#4a2008" stroke-width="5"/><rect x="0" y="-80" width="200" height="22" fill="#fff"/><text x="100" y="-62" font-family="Rubik" font-weight="900" font-size="20" fill="#d0201a" text-anchor="middle">АВАРИЙНАЯ</text>
  <rect x="120" y="-160" width="70" height="30" rx="8" fill="${Math.sin(u*14)>0?'#2a8aff':'#ff2a2a'}"/><circle cx="155" cy="-145" r="${70}" fill="${Math.sin(u*14)>0?'#2a8aff':'#ff2a2a'}" opacity=".25" filter="url(#soft)"/>
  <circle cx="60" cy="0" r="30" fill="#222" stroke="#000" stroke-width="5"/><circle cx="240" cy="0" r="30" fill="#222" stroke="#000" stroke-width="5"/></g>
  ${[300,380,520].map(x=>`<path d="M${x} 640 l18 -56 l18 56Z" fill="#ff6a1a" stroke="#4a2008" stroke-width="4"/><rect x="${x+8}" y="604" width="20" height="8" fill="#fff"/>`).join('')}`:''}
 ${o.shop?shopG(u):''}${o.storm?stormSnow(u):snowfall(u,120,W,H,1.2,5)}<rect width="${W}" height="${H}" fill="#2a5aff" opacity=".06"/>${dark?`<rect width="${W}" height="${H}" fill="#02040c" opacity=".3"/>`:''}${o.sparks?`<rect width="${W}" height="${H}" fill="#cfe6ff" opacity="${(Math.max(0,1-Math.abs(u-1)/.12)*.8).toFixed(2)}"/>`+T(640,200,'ТРЕСК!',120,'#ffd23f','middle',14).replace('<text','<text opacity="'+lin((u-.95)/.1)*lin(1-(u-2)/.4)+'"'):''}`};
const stormSnow=u=>Array.from({length:220},(_,i)=>{const x=((i*137)%1500+u*520*(1+(i%3)*.3))%1500-200,y=((i*71)%720+u*260*(1+(i%4)*.2))%720;return `<path d="M${x.toFixed(0)} ${y.toFixed(0)} l${10+i%3*6} ${5+i%2*3}" stroke="#fff" stroke-width="${2+i%3}" opacity="${(.35+(i%5)/10).toFixed(2)}" stroke-linecap="round"/>`}).join('');
const poles=(u,o,dark)=>{const sw=o.storm?Math.sin(u*2.2)*14:0,brk=o.sparks&&u>1;const pole=x=>`<rect x="${x-8}" y="260" width="16" height="300" fill="#2a1e16"/><rect x="${x-50}" y="262" width="100" height="12" fill="#2a1e16"/>`;
 const wire=(a,b,y,k)=>brk&&a===640?`<path d="M640 ${y} Q700 ${y+120} 690 ${y+230}" stroke="#111" stroke-width="5" fill="none"/><path d="M1180 ${y} Q1100 ${y+150} 1130 ${y+240}" stroke="#111" stroke-width="5" fill="none"/>`:`<path d="M${a} ${y} Q${(a+b)/2+sw} ${y+60+k*10+(o.storm?30:0)} ${b} ${y}" stroke="#111" stroke-width="5" fill="none"/>${o.storm?`<path d="M${a} ${y} Q${(a+b)/2+sw} ${y+60+k*10+30} ${b} ${y}" stroke="#dff4ff" stroke-width="9" fill="none" stroke-dasharray="14 10" opacity=".8"/>`:''}`;
 const sp=brk?Array.from({length:14},(_,k)=>{const ph=((u-1)*1.8+k/14)%1;return `<circle cx="${690+Math.sin(k*2.3)*ph*120}" cy="${500+ph*-90+ph*ph*160}" r="${3+ph*4}" fill="${k%2?'#ffd23f':'#fff'}" opacity="${(1-ph).toFixed(2)}"/>`}).join('')+`<circle cx="690" cy="500" r="${40+Math.sin(u*40)*14}" fill="#bfe6ff" opacity=".5" filter="url(#soft)"/>`:'';
 const tl=`<g transform="translate(470 330)"><rect x="-6" y="0" width="12" height="190" fill="#333"/><rect x="-30" y="-110" width="60" height="150" rx="10" fill="#1a1a1a" stroke="#444" stroke-width="5"/>${['#ff3b30','#ffc23a','#2ad46a'].map((c,i)=>`<circle cx="0" cy="${-80+i*46}" r="17" fill="${dark?'#2a2a2a':i==2?c:'#2a2a2a'}"/>${!dark&&i==2?`<circle cx="0" cy="12" r="40" fill="${c}" opacity=".3" filter="url(#soft)"/>`:''}`).join('')}</g>`;
 return [100,640,1180].map(pole).join('')+[0,1].map(k=>wire(100,640,272+k*0,k)+wire(640,1180,272,k)).join('')+tl+sp};
const shopG=u=>`<g transform="translate(760 330)"><rect x="0" y="0" width="420" height="200" fill="#3a2a24" stroke="#1a0a04" stroke-width="8"/><rect x="20" y="-50" width="380" height="56" rx="8" fill="#1a1d26" stroke="#000" stroke-width="6"/><text x="210" y="-10" font-family="Rubik" font-weight="900" font-size="36" fill="#5a6070" text-anchor="middle">ПРОДУКТЫ</text><rect x="30" y="30" width="160" height="110" fill="#0a1022"/><rect x="230" y="30" width="150" height="170" fill="#0a1022"/><rect x="244" y="60" width="122" height="50" fill="#fffbe0"/><text x="305" y="82" font-family="Rubik" font-weight="900" font-size="15" fill="#c62828" text-anchor="middle">ТОЛЬКО</text><text x="305" y="102" font-family="Rubik" font-weight="900" font-size="15" fill="#c62828" text-anchor="middle">НАЛИЧНЫЕ</text></g>${Array.from({length:6},(_,i)=>{const x=700-i*90,b=Math.sin(u*2+i)*3;return `<g transform="translate(${x} ${430+b})"><circle cy="0" r="28" fill="#1a2440"/><path d="M-40 120 Q-44 30 0 26 Q44 30 40 120Z" fill="#1a2440"/></g>`}).join('')}`;

SC.window=(u,p,o)=>{const tmp=o.temp??-45,fr=o.frost?mix(.7,1,ease(u/3)):.85;
 return `<rect width="${W}" height="${H}" fill="url(#wall)"/><rect width="${W}" height="${H}" fill="url(#paper)"/>
 <g transform="translate(240 40)"><svg width="800" height="560" overflow="hidden"><rect width="800" height="560" fill="url(#nightS)"/><g transform="scale(1.43 1.27)">${CITY}</g>${snowfall(u,120,800,560,1,7)}</svg>
  <image href="frost.png" width="800" height="560" opacity="${fr}" preserveAspectRatio="none"/>${o.frost?`<image href="frost.png" width="800" height="560" opacity="${.6*ease(u/4)}" preserveAspectRatio="none" transform="translate(800 0) scale(-1 1)"/>`:''}
  <rect x="-24" y="-24" width="848" height="608" fill="none" stroke="#d9d2c4" stroke-width="40"/><rect x="392" y="0" width="18" height="560" fill="#d9d2c4"/>
  <g transform="translate(600 120) scale(.8)">${thermo(0,0,tmp)}</g>
  ${o.towel?`<g transform="translate(${mix(-300,0,eOut(u/1.2))} 0)"><rect x="-20" y="560" width="840" height="46" rx="22" fill="#4ab0a0" stroke="#1a4a44" stroke-width="7"/><path d="M40 572 h740 M40 594 h740" stroke="#8ae0d0" stroke-width="5"/></g>${pop(u,1.3,stampOK(u,1.3,700,450,.6),700,450)}`:''}
  ${o.blanket?`<g transform="translate(0 ${-(1-eOut((u-.4)/1.4))*640})"><path d="M-30 -30 L830 -30 L840 600 Q400 630 -40 600Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="9"/><g stroke="#e9c27a" stroke-width="7" opacity=".45" fill="none"><path d="M0 150 H800 M0 330 H800 M0 500 H800 M200 -30 V600 M600 -30 V600"/></g></g>${stampOK(u,2,700,460,.6)}`:''}
 </g>
 <rect x="200" y="606" width="880" height="30" rx="6" fill="#cfc6b6"/>
 `};

SC.radiator=(u,p,o)=>{const warm=o.warm,fr=warm?0:clamp(o.frost+u*.12,0,1);
 return `<rect width="${W}" height="${H}" fill="url(#wall)"/><rect width="${W}" height="${H}" fill="url(#paper)"/><rect y="610" width="${W}" height="110" fill="url(#floor)"/>
 <g transform="translate(180 220)"><rect x="40" y="-60" width="16" height="60" fill="#8a96a8"/>${radiatorG(880,360,fr,warm,u)}</g>
 ${o.hand?`<g transform="translate(${mix(1400,880,eOut(u/1))} ${360+(warm?0:Math.sin(u*30)*2)})">${hand(u,warm)}</g>`:''}
 ${warm?T(640,140,'ТЕПЛО ВЕРНУЛОСЬ!',72,'#ffb02e'):T(640,140,'БАТАРЕЯ ОСТЫВАЕТ…',64,'#7fd0ff')}
 <g transform="translate(140 400) scale(.6)">${thermo(0,0,warm?mix(20,60,ease(u/2)):mix(55,8,ease(u/4)),0,80)}</g>`};

SC.plan=(u,p,o)=>{const cl=o.close?eOut((u-.3)/1.2):0;
 const room=(x,y,w,h,name,col,glow=false)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${col}" stroke="#e8eef8" stroke-width="12"/>${glow?`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#ffb060" opacity="${.35+.1*Math.sin(u*3)}"/>`:''}${T(x+w/2,y+48,name,30,'#fff','middle',6)}`;
 const door=(x,y,ang)=>`<g transform="translate(${x} ${y}) rotate(${ang})"><rect x="0" y="-6" width="80" height="12" fill="#c49a6a" stroke="#4a3020" stroke-width="3"/></g>`;
 return `<rect width="${W}" height="${H}" fill="#0e1a34"/><g opacity=".15" stroke="#5a7ab0">${Array.from({length:30},(_,i)=>`<path d="M${i*44} 0 V${H} M0 ${i*44} H${W}"/>`).join('')}</g>
 <g transform="translate(240 90)">
  ${room(0,0,460,300,'ГОСТИНАЯ','#2a3a5c')}${room(460,0,340,300,'СПАЛЬНЯ','#4a3a3a',true)}${room(0,300,300,220,'КУХНЯ','#2a3a5c')}${room(300,300,200,220,'ВАННАЯ','#2a3a5c')}${room(500,300,300,220,'КОРИДОР','#24304a')}
  <rect x="80" y="-10" width="300" height="20" fill="#9fd3ff"/><rect x="560" y="-10" width="160" height="20" fill="#9fd3ff"/><rect x="-10" y="360" width="20" height="120" fill="#9fd3ff"/>
  ${door(460,230,-90+90*cl)}${door(500,300+0,-0)}${door(120,300,-90+90*cl)}${door(300,420,-90+90*cl)}
  ${cl<.9?Array.from({length:3},(_,k)=>{const ph=(u*.6+k/3)%1;return `<path d="M${600-ph*260} ${250+k*20} l-30 -12 m30 12 l-30 12" stroke="#ff9a3c" stroke-width="7" fill="none" opacity="${(1-cl)*(1-ph)}"/>`}).join(''):''}
  ${Array.from({length:4},(_,k)=>{const ph=(u*.5+k/4)%1;return `<path d="M${150+k*80} ${-20-ph*50} l0 30" stroke="#7fd0ff" stroke-width="6" opacity="${.7*(1-ph)}"/>`}).join('')}
  <g transform="translate(630 210) scale(.24)">${timurBust('happy','#9fd3ff',1,blinkAt(u))}</g>
 </g>
 ${o.close?T(640,66,'ЗАКРОЙ ВСЕ ДВЕРИ',52,'#ffd23f'):T(640,66,'МАЛЕНЬКАЯ КОМНАТА + МЕНЬШЕ ОКОН',46,'#ffd23f')}`};

SC.layers=(u,p,o)=>{const n=o.n||0,items=[['ФУТБОЛКА','#e8e8f0'],['СВИТЕР','#c4502a'],['КУРТКА','#2459d6'],['ШАПКА · ШАРФ · НОСКИ','#ff8a2a']];
 const ic=(i,c)=>i==0?`<path d="M-50 -40 L-20 -50 Q0 -36 20 -50 L50 -40 L64 -10 L40 -4 L40 50 L-40 50 L-40 -4 L-64 -10Z" fill="${c}" stroke="#222" stroke-width="5"/>`:i==1?`<path d="M-54 -40 L-20 -50 Q0 -30 20 -50 L54 -40 L70 40 L46 44 L40 0 L40 54 L-40 54 L-40 0 L-46 44 L-70 40Z" fill="${c}" stroke="#222" stroke-width="5"/><path d="M-36 20 H36 M-36 34 H36" stroke="#8a2a10" stroke-width="5"/>`:i==2?`<path d="M-56 -44 L-16 -54 L0 -40 L16 -54 L56 -44 L74 50 L-74 50Z" fill="${c}" stroke="#222" stroke-width="5"/><path d="M0 -40 V50" stroke="#0b1a4a" stroke-width="6"/>`:`<path d="M-60 0 Q-60 -50 -20 -54 Q20 -50 20 0Z" fill="#ff8a2a" stroke="#222" stroke-width="5"/><circle cx="-20" cy="-60" r="12" fill="#ffc23a" stroke="#222" stroke-width="4"/><path d="M30 -20 Q60 -30 74 0 L64 40 L54 40 L56 6 Q44 -6 30 0Z" fill="#c62828" stroke="#222" stroke-width="4"/><path d="M-50 20 h30 v30 h-36Z" fill="#6a8aff" stroke="#222" stroke-width="4"/>`;
 const scarf=n>=4?`<path d="M-120 150 Q0 220 120 150 L130 190 Q0 260 -130 190Z" fill="#c62828" stroke="#4a0a0a" stroke-width="7"/><rect x="40" y="190" width="50" height="140" rx="10" fill="#c62828" stroke="#4a0a0a" stroke-width="7"/>`:'';
 return `<rect width="${W}" height="${H}" fill="url(#cardBg)"/>${snowfall(u,50,W,H,.6,2,.5)}
 ${timur(330,300,.95,n>=3?'happy':'scared',u,{extra:'',after:scarf})}
 ${items.map(([nm,c],i)=>{const on=i<n,cur=i==n-1;const el=`<g transform="translate(720 ${150+i*120})"><rect x="-70" y="-52" width="580" height="104" rx="24" fill="${cur?'#24407a':'#16264a'}" stroke="${cur?'#ffd23f':'#3a5a9a'}" stroke-width="6"/><g transform="translate(0 0) scale(.8)">${ic(i,c)}</g><text x="76" y="13" font-family="Rubik" font-weight="900" font-size="${i==3?28:34}" fill="#fff">${i+1}. ${nm}</text></g>`;return on?(cur?pop(u,.2,el,720,150+i*120):el):`<g opacity=".25"><g transform="translate(720 ${150+i*120})"><rect x="-70" y="-52" width="520" height="104" rx="24" fill="#16264a"/><text x="80" y="14" font-family="Rubik" font-weight="900" font-size="34" fill="#7a8aaa">${i+1}. ?</text></g></g>`}).join('')}
 ${n==0?T(900,330,'ОДЕЖДА',80,'#ffd23f')+T(900,420,'СЛОЯМИ',80,'#ffd23f'):''}`};

SC.kitchen=(u,p,o)=>{
 return `<rect width="${W}" height="${H}" fill="#2a3448"/><g opacity=".35" stroke="#5a6a88" stroke-width="3">${Array.from({length:16},(_,i)=>`<path d="M${i*80} 0 V430 M0 ${i*54} H${W}"/>`).join('')}</g>
 <rect y="430" width="${W}" height="290" fill="#4a3424"/><rect y="420" width="${W}" height="24" fill="#6a5a4a"/>
 <g transform="translate(200 260)"><rect x="0" y="0" width="360" height="170" rx="10" fill="#d8dde6" stroke="#3a4250" stroke-width="7"/><rect x="20" y="190" width="320" height="200" rx="8" fill="#c8ced8" stroke="#3a4250" stroke-width="7"/><rect x="60" y="220" width="240" height="120" rx="8" fill="#1a1d26"/>
  ${[[80,40],[180,40],[280,40]].map(([x,y])=>`<ellipse cx="${x}" cy="${y+10}" rx="44" ry="12" fill="#3a4250"/>${o.stove?`<g transform="translate(${x} ${y+6})">${[-24,-8,8,24].map(dx=>`<g transform="translate(${dx} 0)">${flame(u+dx,.5,true)}</g>`).join('')}</g>`:''}`).join('')}
  ${o.stove?`<g transform="translate(180 -20)">${coCloud(u,o.cross?1:.5)}</g>`:''}</g>
 ${o.dark?`<g transform="translate(700 330) scale(.62)">${ICON.fridge(u)}</g>`:''}${o.kettle?`<g transform="translate(640 420)">${kettle(u)}</g>`:''}
 ${timur(1000,330,.75,o.mood||'think',u,{after:o.mug?`<g transform="translate(0 250) scale(1.6)">${mug(u,'#ff8a5a')}</g><path d="M-80 300 Q-40 240 -30 250 M80 300 Q40 240 30 250" stroke="#f6c39e" stroke-width="40" stroke-linecap="round"/>`:''})}
 ${o.cross?stampX(u,.25,380,300,1.3)+T(380,520,'НЕЛЬЗЯ!',90,'#ff3b30','middle',12).replace('<text','<text opacity="'+lin((u-.4)/.2)+'"'):''}
 ${!o.stove&&o.kettle?T(640,110,'ГОРЯЧЕЕ — ИЗНУТРИ',64,'#ffb02e'):''}${o.dark?`<rect width="${W}" height="${H}" fill="#02040c" opacity=".42"/><path d="M960 300 L560 180 L560 520Z" fill="#fff6c8" opacity=".14"/>`:''}`};

SC.bottle=(u,p,o)=>{const st=o.step||0;
 const bottle=(fill)=>`<g><rect x="-50" y="-160" width="100" height="220" rx="30" fill="#bfe0ff" opacity=".55" stroke="#2a4a7a" stroke-width="7"/><rect x="-46" y="${60-200*fill}" width="92" height="${200*fill}" rx="26" fill="#ff8a4a" opacity=".7"/><rect x="-24" y="-200" width="48" height="44" rx="8" fill="${st>=2?'#c62828':'none'}" stroke="#2a4a7a" stroke-width="7"/></g>`;
 const fill=st==1?ease(u/3)*.85:st>=2?.85:0;
 return `<rect width="${W}" height="${H}" fill="url(#cardBg)"/>${snowfall(u,40,W,H,.5,4,.4)}
 ${T(640,100,st==0?'ГРЕЛКА СВОИМИ РУКАМИ':['','1. ГОРЯЧАЯ ВОДА (НЕ КИПЯТОК)','2. ЗАКРУТИ И ОБЕРНИ','3. К НОГАМ ИЛИ К ЖИВОТУ'][st],st==0?70:56,'#ffd23f')}
 ${st<3?`<g transform="translate(640 430)">${bottle(fill)}${st>=1?steamW(u,0,-210,3,70,.6):''}${st==2?`<g transform="translate(0 ${mix(-200,0,eOut((u-.8)/1))})" opacity="${lin((u-.8)/.3)}"><path d="M-70 -120 Q-90 0 -70 70 L70 70 Q90 0 70 -120Z" fill="#4ab0a0" opacity=".9" stroke="#1a4a44" stroke-width="7"/><path d="M-70 -60 H70 M-70 0 H70" stroke="#8ae0d0" stroke-width="6"/></g>`:''}</g>
  ${st==1?`<g transform="translate(${880} ${200}) rotate(${-mix(0,40,ease(u/.8))})">${kettle(u)}</g><path d="M820 ${140} Q700 150 650 ${240}" stroke="#ffb07a" stroke-width="10" fill="none" opacity="${lin((u-.8)/.2)}" stroke-dasharray="20 10" stroke-dashoffset="${-u*80}"/>`:''}
  ${st==0?`<g transform="translate(330 440) scale(.6)">${kettle(u)}</g><g transform="translate(950 470) scale(1.4)">${mug(u)}</g>`:''}`
 :`<g transform="translate(640 420)"><rect x="-420" y="-40" width="840" height="200" rx="30" fill="#e8e0f0" stroke="#4a3a5a" stroke-width="7"/><path d="M-430 -10 Q0 -120 430 -10 L430 120 L-430 120Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/>
   <g transform="translate(-300 -140) scale(.6)">${timurBust('happy','#9fd3ff',1,blinkAt(u))}</g><circle cx="260" cy="20" r="${120+10*Math.sin(u*3)}" fill="url(#candleL)"/><g transform="translate(260 30) rotate(90) scale(.5)">${bottle(.85)}</g></g>`}`};

SC.tent=(u,p,o)=>{const b=o.build>=1?(o.inside?1:eOut(u/1.8)):o.build,night=o.night,dy=-(1-b)*420;
 return roomBg(u,{phase:'cool'})+`<rect width="${W}" height="${H}" fill="#050a1a" opacity="${night?.55:.15}"/>
 <g transform="translate(640 600)"><rect x="-440" y="-60" width="880" height="120" rx="20" fill="#e8e0f0" stroke="#4a3a5a" stroke-width="7"/><rect x="-460" y="-200" width="40" height="260" fill="#5a3a24"/><rect x="420" y="-200" width="40" height="260" fill="#5a3a24"/>
  <g stroke="#3a2414" stroke-width="16"><path d="M-330 -60 V-300 M330 -60 V-300"/></g><path d="M-360 -310 L360 -310" stroke="#8a6a4a" stroke-width="14" stroke-linecap="round"/>
  <g transform="translate(0 ${dy})" opacity="${lin(b*4)}"><path d="M-430 -50 L-340 -330 L340 -330 L430 -50Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="9"/>
   <g stroke="#e9c27a" stroke-width="6" opacity=".45" fill="none"><path d="M-400 -150 H400 M-370 -250 H370"/></g>
   <path d="M-150 -55 Q-120 -230 0 -250 Q120 -230 150 -55Z" fill="${o.inside?'#ffb060':'#5a1c1c'}" stroke="#2a0a0a" stroke-width="8"/>
   ${o.inside?`<circle cx="0" cy="-130" r="170" fill="url(#candleL)"/><g transform="translate(-20 -120) scale(.42)">${timurBust(night?'sleepy':'happy','#9fd3ff',1,night?.1:blinkAt(u))}</g>`:''}
   ${o.cat?`<g transform="translate(80 -80)">${pop(u,.2,cat(u,.42))}</g>`:''}
   ${night&&o.inside?`<text x="120" y="${-260-(u*20)%40}" font-family="Rubik" font-weight="900" font-size="44" fill="#cfe0ff" opacity="${1-((u*20)%40)/40}">Z</text>`:''}</g>
 </g>${T(640,118,o.inside?'ТЁПЛЫЙ ДОМИК':'ПАЛАТКА НА КРОВАТИ',64,'#ffd23f')}`};

SC.bath=(u,p,o)=>{
 return `<rect width="${W}" height="${H}" fill="#3a5a6a"/><g opacity=".3" stroke="#8ab0c0" stroke-width="3">${Array.from({length:20},(_,i)=>`<path d="M${i*70} 0 V${H} M0 ${i*70} H${W}"/>`).join('')}</g>
 <g transform="translate(0 ${o.burst?Math.sin(u*50)*3*(1-lin(u/2)):0})"><path d="M80 120 H1200 M80 170 H1200" stroke="#9aa8b8" stroke-width="22"/><path d="M80 120 H1200 M80 170 H1200" stroke="#eef8ff" stroke-width="22" opacity="${o.frost||(o.burst?.8:0)}" stroke-dasharray="8 30"/>
 ${o.burst?`<g transform="translate(700 120)">${Array.from({length:16},(_,k)=>{const ph=(u*1.8+k/16)%1;return `<circle cx="${(k%2?1:-1)*ph*200}" cy="${ph*300*Math.sin(k)+ph*ph*200}" r="${6+ph*10}" fill="#bfe6ff" opacity="${1-ph}"/>`}).join('')}<path d="M-20 -14 L0 8 L18 -10" stroke="#222" stroke-width="6" fill="none"/></g>`:''}</g>
 <path d="M360 170 V300 H520" stroke="#9aa8b8" stroke-width="22" fill="none"/>
 <g transform="translate(560 300)"><rect x="-140" y="80" width="280" height="40" rx="14" fill="#fff" stroke="#4a5a6a" stroke-width="6"/><path d="M-130 120 Q0 300 130 120Z" fill="#f4f8ff" stroke="#4a5a6a" stroke-width="6"/>
  <path d="M-20 0 H40 Q60 0 60 30 V60" stroke="#c0c8d4" stroke-width="22" fill="none" stroke-linecap="round"/><rect x="-40" y="-20" width="40" height="40" rx="8" fill="#3a7ad0"/>
  ${o.drip?Array.from({length:3},(_,k)=>{const ph=(u*1.2+k/3)%1;return `<path d="M60 ${80+ph*120} q-8 14 0 18 q8 -4 0 -18Z" fill="#7fd0ff" opacity="${1-ph*.6}"/>`}).join('')+T(860,330,'КАП… КАП…',56,'#7fd0ff','start'):''}</g>
 ${o.bottles?`<g transform="translate(900 560)"><rect x="-200" y="-110" width="440" height="170" rx="70" fill="#fff" stroke="#4a5a6a" stroke-width="7"/><rect x="-180" y="-80" width="400" height="90" rx="40" fill="#7fc0ff" opacity=".7"/></g>${[0,1,2,3,4].map(i=>pop(u,.2+i*.15,`<g transform="translate(${140+i*80} 600)"><rect x="-26" y="-110" width="52" height="130" rx="16" fill="#bfe0ff" stroke="#2a4a7a" stroke-width="5"/><rect x="-14" y="-130" width="28" height="22" fill="#2a8aff"/><rect x="-22" y="-70" width="44" height="86" rx="12" fill="#5ab0ff" opacity=".6"/></g>`,140+i*80,600)).join('')}`:''}
 ${o.frost&&!o.drip?T(960,330,'ТРУБЫ',64,'#bfe6ff')+T(960,400,'ЗАМЕРЗАЮТ',64,'#bfe6ff'):''}${o.burst?T(960,330,'ТРУБА',72,'#ff3b30')+T(960,410,'ЛОПНУЛА!',72,'#ff3b30'):''}`};

SC.phone=(u,p,o)=>{const b=o.cold?mix(80,o.bat,ease(u/2.5)):o.bat;
 const msgs=o.msg?[['Света нет?? 😱',.3,false],['Во всём доме!',1,true],['Надолго?!',1.7,false]]:[];
 return `<rect width="${W}" height="${H}" fill="url(#cardBg)"/>${snowfall(u,60,W,H,.7,8,.6)}
 <g transform="translate(${o.pocket?mix(640,900,ease(u/1.5)):640} ${o.pocket?mix(360,560,ease(u/1.5)):360}) rotate(${o.pocket?mix(0,12,ease(u/1.5)):0})">${phoneG(o.msg?msgs.map(([m,at,r],i)=>pop(u,at,bubble(r?100:-100,-150+i*80,i==0?210:200,m.length>18?m.slice(0,17)+'…':m,r?'#1faa4b':'#2a4a8a',r))).join(''):battery(b)+(o.cold?`<image href="frost.png" x="-130" y="-250" width="260" height="500" opacity="${ease(u/2)*.8}" preserveAspectRatio="none"/>`:''),1)}</g>
 ${o.pocket?`<g transform="translate(900 640)"><path d="M-200 -80 H200 V200 H-200Z" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="8"/><path d="M-150 -80 Q0 -40 150 -80" stroke="#0b1a4a" stroke-width="8" fill="none"/></g><circle cx="900" cy="560" r="160" fill="url(#candleL)" opacity="${ease(u/2)}"/>`:''}
 ${o.cold?`<g transform="translate(300 360)">${T(0,0,'ХОЛОД',80,'#7fd0ff')}${T(0,90,'= БАТАРЕЯ ↓',56,'#ff3b30')}</g>`:''}
 ${o.pocket?T(320,300,'ВО ВНУТРЕННИЙ',56,'#ffd23f')+T(320,370,'КАРМАН',56,'#ffd23f'):''}
 ${o.msg?T(640,90,'ЧАТ ДОМА',60,'#ffd23f'):''}`};

SC.stairs=(u,p,o)=>{const op=o.door?eOut((u-.2)/1):0;if(o.lift)return liftG(u,o);
 return `<rect width="${W}" height="${H}" fill="#3a4a3a"/><rect y="0" width="${W}" height="300" fill="#4a5a4a"/><rect y="290" width="${W}" height="14" fill="#2a3a2a"/>
 <rect y="600" width="${W}" height="120" fill="#5a4a3a"/>${[0,1,2].map(i=>`<rect x="${i*60}" y="${600-i*40}" width="${300-i*60}" height="${40}" fill="#6a5a4a" stroke="#3a2a1a" stroke-width="4"/>`).join('')}
 <rect x="1000" y="380" width="40" height="80" fill="#2a3a2a"/><circle cx="1020" cy="400" r="12" fill="#ffd27a" opacity=".6"/>
 <g transform="translate(560 160)"><rect x="-20" y="-20" width="300" height="460" fill="#2a1a10"/>
  ${o.door&&o.granny?`<rect x="0" y="0" width="260" height="440" fill="#ffb060" opacity=".6"/><g transform="translate(130 200) scale(.6)">${pop(u,.5,grannyBust(u,'happy'))}</g>`:''}
  <g transform="scale(${1-op*.8} 1)"><rect x="0" y="0" width="260" height="440" fill="#7a4a2a" stroke="#3a1a0a" stroke-width="7"/><rect x="30" y="30" width="200" height="160" fill="#6a3a1a"/><rect x="30" y="230" width="200" height="180" fill="#6a3a1a"/><circle cx="220" cy="240" r="12" fill="#d8b04a"/><text x="130" y="110" font-family="Rubik" font-weight="900" font-size="54" fill="#d8b04a" text-anchor="middle">12</text></g></g>
 ${timur(260,330,.62,o.thermos?'happy':'think',u,{after:o.thermos?`<g transform="translate(220 230)"><rect x="-34" y="-120" width="68" height="180" rx="18" fill="#c62828" stroke="#4a0a0a" stroke-width="7"/><rect x="-30" y="-150" width="60" height="36" rx="8" fill="#888" stroke="#333" stroke-width="5"/>${steamW(u,0,-160,2,60,.6)}</g>`:''})}
 ${o.knock&&!o.door?[0,1].map(k=>{const ph=(u*1.5+k*.5)%1;return T(470+k*40,300-ph*40-k*60,'ТУК!',48,'#ffd23f').replace('<text','<text opacity="'+(1-ph)+'"')}).join(''):''}
 ${o.dark?`<rect width="${W}" height="${H}" fill="#02040c" opacity=".5"/><path d="M330 300 L700 160 L700 560Z" fill="#fff6c8" opacity=".16"/>`:''}${o.door&&!o.thermos?T(640,90,'БАБУШКА ВАЛЯ',60,'#ffd23f'):''}`};
const liftG=(u,o)=>`<rect width="${W}" height="${H}" fill="#3a4a3a"/><rect y="600" width="${W}" height="120" fill="#5a4a3a"/><g transform="translate(520 120)"><rect x="-30" y="-30" width="380" height="510" fill="#5a6270"/><rect x="0" y="0" width="158" height="480" fill="url(#metal)" stroke="#3a4250" stroke-width="6"/><rect x="162" y="0" width="158" height="480" fill="url(#metal)" stroke="#3a4250" stroke-width="6"/><rect x="360" y="180" width="50" height="110" rx="8" fill="#2a2d38"/><circle cx="385" cy="215" r="12" fill="#555"/><circle cx="385" cy="255" r="12" fill="#555"/><rect x="20" y="170" width="280" height="110" fill="#fffbe0" transform="rotate(-3 160 225)"/><text x="160" y="215" font-family="Rubik" font-weight="900" font-size="34" fill="#c62828" text-anchor="middle" transform="rotate(-3 160 225)">ЛИФТ</text><text x="160" y="258" font-family="Rubik" font-weight="900" font-size="30" fill="#c62828" text-anchor="middle" transform="rotate(-3 160 225)">НЕ РАБОТАЕТ</text></g>${timur(250,330,.62,'think',u)}<rect width="${W}" height="${H}" fill="#02040c" opacity=".45"/><path d="M330 300 L760 200 L760 520Z" fill="#fff6c8" opacity=".18"/>`;

SC.granny=(u,p,o)=>{
 return `<rect width="${W}" height="${H}" fill="#3a2a2a"/><rect width="${W}" height="${H}" fill="url(#paper)" opacity=".6"/><circle cx="640" cy="300" r="520" fill="url(#candleL)" opacity=".8"/>
 <rect x="900" y="80" width="260" height="200" fill="#2a3a5c" stroke="#d9d2c4" stroke-width="16"/><rect x="1022" y="80" width="14" height="200" fill="#d9d2c4"/>
 ${timur(330,300,.72,'happy',u,{ws:1})}${`<g transform="translate(930 ${310+Math.sin(u*1.8)*3}) scale(.72)">${grannyBust(u,'happy')}</g>`}
 <path d="M0 560 H${W} V720 H0Z" fill="#8a5a3a"/><path d="M0 560 H${W}" stroke="#5a3a24" stroke-width="10"/>
 <g transform="translate(520 520)">${mug(u,'#ffffff')}</g><g transform="translate(760 520)">${mug(u,'#ffd27a')}</g>
 ${o.pie?`<g transform="translate(640 590)">${pop(u,.3,`<ellipse cx="0" cy="0" rx="150" ry="36" fill="#f4f4f8" stroke="#6a6a7a" stroke-width="6"/>${[-80,-30,20,70,-55,45].map((x,i)=>`<ellipse cx="${x}" cy="${-14-(i>3?24:0)}" rx="36" ry="20" fill="#d88a3a" stroke="#7a3a0a" stroke-width="5"/>`).join('')}${steamW(u,0,-40,3,50,.6)}`)}</g>${T(640,100,'ПИРОЖКИ!',72,'#ffb02e')}`:T(640,100,'ВМЕСТЕ ТЕПЛЕЕ',64,'#ffd23f')}`};

SC.nightst=(u,p,o)=>`<rect width="${W}" height="${H}" fill="url(#nightS)"/>${Array.from({length:60},(_,i)=>`<circle cx="${(i*197)%W}" cy="${(i*83)%300}" r="${1+i%3}" fill="#fff" opacity="${.3+.5*Math.abs(Math.sin(u*2+i))}"/>`).join('')}
 <circle cx="1060" cy="120" r="50" fill="#f4f8ff"/><circle cx="1060" cy="120" r="120" fill="#cfe0ff" opacity=".2" filter="url(#soft)"/>
 <g transform="translate(${mix(0,-60,p)} 0)"><rect x="300" y="160" width="560" height="560" fill="#0e1c40"/>${Array.from({length:40},(_,j)=>`<rect x="${330+(j%5)*104}" y="${190+Math.floor(j/5)*62}" width="50" height="36" fill="${j==17?'#ffb060':(j*7)%9==0?'#ffd27a':'#16285a'}"/>`).join('')}
 <circle cx="${330+2*104+25}" cy="${190+3*62+18}" r="60" fill="#ffb060" opacity=".3" filter="url(#soft)"/></g>
 <rect y="620" width="${W}" height="100" fill="#dfe8f4"/><rect y="620" width="${W}" height="100" fill="#2a4a8a" opacity=".5"/>
 <g transform="translate(140 180) scale(.9)">${thermo(0,0,mix(-45,-48,ease(u/2)))}</g>${snowfall(u,100,W,H,1,9)}`;

SC.list=(u,p,o)=>{const n=o.n||1,L=['ОДНА КОМНАТА, ДВЕРИ ЗАКРЫТЫ','ОКНО — ПОД ОДЕЯЛО','ОДЕЖДА СЛОЯМИ, ШАПКА','БЕЗ ГАЗА И МАНГАЛА ДЛЯ ОБОГРЕВА','ГОРЯЧАЯ ЕДА, БЕЗ АЛКОГОЛЯ','ГРЕЛКА + ПАЛАТКА','КРАН КАПАЕТ, ВОДА, ТЕЛЕФОН','ПРОВЕРЬ СОСЕДЕЙ'];
 return `<rect width="${W}" height="${H}" fill="url(#cardBg)"/>${snowfall(u,40,W,H,.5,6,.4)}${T(640,80,'ЕСЛИ ОТКЛЮЧИЛИ ОТОПЛЕНИЕ',54,'#ffd23f')}
 ${L.map((t,i)=>{if(i>=n-1+(n==1?0:1)&&i>0)return'';const y=140+i*56,el=`<g transform="translate(250 ${y})"><rect x="0" y="-2" width="44" height="44" rx="10" fill="#fff" stroke="#111" stroke-width="4"/><path d="M8 20 L18 32 L36 8" stroke="#1faa4b" stroke-width="7" fill="none"/><text x="64" y="34" font-family="Rubik" font-weight="900" font-size="34" fill="#fff" stroke="#000" stroke-width="5" paint-order="stroke">${t}</text></g>`;return (i==n-1&&n>1)||(n==1&&i==0&&false)?pop(u,.1,el,270,y+20):el}).join('').replace(/^/, '')}
 ${n==1?'':''}<g transform="translate(1130 580) scale(.42)">${timurBust('happy','#9fd3ff',-1,blinkAt(u))}</g>`};
