// Detailed cold-apartment scene, animated by t (seconds). 1280x720.
window.roomScene=(t,o={})=>{
 const W=1280,H=720,fl=1+Math.sin(t*13)*.05+Math.sin(t*7.3)*.04, z=o.zoom||1, cx=o.cx||640, cy=o.cy||400;
 const snow=Array.from({length:90},(_,i)=>{const sp=30+(i%7)*12,x=((i*137)%560+Math.sin(t*.8+i)*14),y=((i*71)+t*sp)%520;return `<circle cx="${x}" cy="${y}" r="${1.2+(i%4)*.8}" fill="#fff" opacity="${.35+(i%5)/9}"/>`}).join('');
 const breath=Array.from({length:3},(_,k)=>{const ph=((t*.55+k/3)%1);return `<circle cx="${700-ph*120}" cy="${440-ph*70}" r="${14+ph*40}" fill="#fff" opacity="${.38*(1-ph)}" filter="url(#soft)"/>`}).join('');
 return `
<defs>${TIMUR_DEFS}
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a3a"/><stop offset="1" stop-color="#1a1822"/></linearGradient>
<pattern id="paper" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="none"/><path d="M30 8 q8 10 0 20 q-8 -10 0 -20Z M0 38 q8 10 0 20 M60 38 q-8 10 0 20" fill="#3a3850" opacity=".55"/></pattern>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2618"/><stop offset="1" stop-color="#1c120b"/></linearGradient>
<linearGradient id="nightS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040c22"/><stop offset=".65" stop-color="#16326e"/><stop offset="1" stop-color="#3b6cb4"/></linearGradient>
<filter id="frostF" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="4" seed="11"/><feColorMatrix values="0 0 0 0 .9  0 0 0 0 .96  0 0 0 0 1  0 0 0 2.4 -1.25"/></filter>
<radialGradient id="frostEdge" cx=".5" cy=".55" r=".62"><stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></radialGradient>
<mask id="frostM"><rect width="560" height="440" fill="url(#frostEdge)"/></mask>
<linearGradient id="curtain" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2430"/><stop offset=".3" stop-color="#7a3440"/><stop offset=".6" stop-color="#4a1c26"/><stop offset="1" stop-color="#6a2a36"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a96a8"/><stop offset=".5" stop-color="#dfe7f2"/><stop offset="1" stop-color="#6a7688"/></linearGradient>
<radialGradient id="candleL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf73" stop-opacity="${.75*fl}"/><stop offset=".4" stop-color="#ff8a2a" stop-opacity="${.3*fl}"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient>
<radialGradient id="coldL" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#7fb6ff" stop-opacity=".35"/><stop offset="1" stop-color="#7fb6ff" stop-opacity="0"/></radialGradient>
<radialGradient id="vig2" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
</defs>
<g transform="translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})">
<rect width="${W}" height="${H}" fill="url(#wall)"/><rect width="${W}" height="${H}" fill="url(#paper)"/>
<!-- window -->
<g transform="translate(560 50)">
 <rect width="560" height="440" fill="url(#nightS)"/>
 <circle cx="430" cy="80" r="34" fill="#e8f0ff"/><circle cx="430" cy="80" r="70" fill="#cfe0ff" opacity=".18" filter="url(#soft)"/>
 ${Array.from({length:10},(_,i)=>{const x=i*58-10,h=120+((i*37)%7)*26;return `<rect x="${x}" y="${440-h}" width="54" height="${h}" fill="#081634"/>`+Array.from({length:8},(_,j)=>`<rect x="${x+8+(j%2)*24}" y="${440-h+12+Math.floor(j/2)*28}" width="12" height="14" fill="${(i*3+j)%5?'#0d1d40':'#ffd27a'}"/>`).join('')}).join('')}
 <g>${snow}</g>
 <rect width="560" height="440" filter="url(#frostF)" mask="url(#frostM)"/>
 <rect x="-18" y="-18" width="596" height="476" fill="none" stroke="#d9d2c4" stroke-width="30"/>
 <rect x="272" y="0" width="16" height="440" fill="#d9d2c4"/><rect x="0" y="190" width="560" height="14" fill="#d9d2c4"/>
 <rect x="-40" y="452" width="640" height="26" rx="6" fill="#cfc6b6"/><rect x="-40" y="474" width="640" height="10" fill="#000" opacity=".3"/>
 <g fill="#eaf6ff">${[30,90,170,250,330,410,500].map((x,i)=>`<path d="M${x} 478 l6 ${18+i%3*10} l6 ${-18-i%3*10}Z"/>`).join('')}</g>
</g>
<rect x="560" y="50" width="560" height="440" fill="url(#coldL)"/>
<!-- curtains -->
<path d="M500 20 Q540 260 510 520 L590 520 Q560 260 600 20Z" fill="url(#curtain)"/><path d="M1180 20 Q1140 260 1170 520 L1090 520 Q1120 260 1080 20Z" fill="url(#curtain)"/>
<rect x="480" y="12" width="720" height="14" rx="7" fill="#6a5a48"/>
<!-- floor -->
<rect y="560" width="${W}" height="160" fill="url(#floor)"/>
${Array.from({length:7},(_,i)=>`<path d="M0 ${580+i*22} L${W} ${580+i*22}" stroke="#000" stroke-opacity=".25" stroke-width="2"/>`).join('')}
<!-- radiator with frost -->
<g transform="translate(640 500)"><rect width="440" height="80" rx="8" fill="url(#metal)" opacity=".85"/>${Array.from({length:11},(_,i)=>`<rect x="${8+i*39}" y="-6" width="30" height="92" rx="12" fill="url(#metal)" stroke="#4a5568" stroke-width="2"/>`).join('')}
 <rect x="0" y="-4" width="440" height="10" fill="#eef8ff" opacity=".8"/><text x="380" y="40" font-family="Rubik" font-weight="900" font-size="22" fill="#2a6ad0">0°</text></g>
<!-- shelf with books and dead lamp -->
<g transform="translate(60 150)"><rect width="300" height="14" fill="#4a3020"/>${Array.from({length:9},(_,i)=>`<rect x="${10+i*30}" y="${-60-(i%3)*12}" width="24" height="${60+(i%3)*12}" fill="${['#8a3a2a','#2a5a8a','#c49a2a','#3a6a3a','#6a3a6a'][i%5]}"/>`).join('')}
 <rect y="140" width="300" height="14" fill="#4a3020"/><path d="M60 140 L80 80 L140 80 L160 140Z" fill="#3a3448"/><circle cx="110" cy="72" r="14" fill="#5a5a6a"/></g>
<!-- table + candle + mug -->
<path d="M120 560 L460 560 L440 590 L140 590Z" fill="#5a3a24"/><rect x="150" y="590" width="20" height="130" fill="#3a2414"/><rect x="410" y="590" width="20" height="130" fill="#3a2414"/>
<circle cx="230" cy="470" r="${300*fl}" fill="url(#candleL)"/>
<g transform="translate(230 470)"><rect x="-18" y="0" width="36" height="90" rx="6" fill="#f4ead2" stroke="#6b4a2a" stroke-width="4"/>
 <path d="M0 -48 Q${20+Math.sin(t*9)*4} -14 0 4 Q${-20+Math.sin(t*9)*4} -14 0 -48Z" fill="#ffc94a" transform="scale(1 ${fl})"/><path d="M0 -30 Q9 -10 0 0 Q-9 -10 0 -30Z" fill="#fff6c8"/></g>
<g transform="translate(350 520)"><rect x="-26" y="0" width="52" height="42" rx="8" fill="#e8e0d0" stroke="#5a4a3a" stroke-width="4"/><path d="M26 10 q18 0 18 14 q0 14 -18 14" stroke="#5a4a3a" stroke-width="6" fill="none"/>
 ${[0,1].map(k=>{const ph=(t*.4+k*.5)%1;return `<path d="M${-6+k*10} ${-6-ph*50} q10 -14 0 -28" stroke="#fff" stroke-width="5" fill="none" opacity="${.5*(1-ph)}" stroke-linecap="round"/>`}).join('')}</g>
<!-- Timur under blanket on the sofa -->
<path d="M500 720 Q520 600 620 590 L1030 590 Q1120 600 1120 720Z" fill="#3a2a44"/>
<ellipse cx="800" cy="700" rx="360" ry="40" fill="#000" opacity=".45" filter="url(#soft)"/>
<g transform="translate(800 ${400+Math.sin(t*2.2)*4}) scale(.82)">${timurBust(o.mood||'scared','#9fd3ff',-1)}
 <path d="M-270 470 Q-280 230 -160 170 Q-60 205 0 255 Q60 205 160 170 Q280 230 270 470Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/>
 <g stroke="#e9c27a" stroke-width="6" opacity=".45" fill="none">${[290,340,390].map(y=>`<path d="M-240 ${y} L-70 ${y} M70 ${y} L240 ${y}"/>`).join('')}</g>
 <ellipse cx="-110" cy="260" rx="90" ry="40" fill="#000" opacity=".25" filter="url(#soft)"/>
 <path d="M-62 290 Q0 ${246+Math.sin(t*10)*3} 62 290" fill="#f6c39e" stroke="#3a1c10" stroke-width="7"/>
</g>
${breath}
</g>
<rect width="${W}" height="${H}" fill="url(#vig2)"/>
<rect width="${W}" height="${H}" filter="url(#grain)" fill="#000"/>`};
