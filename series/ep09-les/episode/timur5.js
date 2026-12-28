// Painterly-style Timur bust + winter scene, shared by avatar and cover
window.TIMUR_DEFS=`
<radialGradient id="skin" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#ffe2c8"/><stop offset=".6" stop-color="#f6c39e"/><stop offset="1" stop-color="#d99172"/></radialGradient>
<linearGradient id="hat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffa23a"/><stop offset=".55" stop-color="#f06a12"/><stop offset="1" stop-color="#b8430a"/></linearGradient>
<linearGradient id="cuff" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a2a"/><stop offset="1" stop-color="#c4510e"/></linearGradient>
<radialGradient id="pom" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".7" stop-color="#ffc23a"/><stop offset="1" stop-color="#d98d0c"/></radialGradient>
<linearGradient id="jacket" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4f8fff"/><stop offset=".5" stop-color="#2459d6"/><stop offset="1" stop-color="#122f86"/></linearGradient>
<linearGradient id="blanket" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b5473a"/><stop offset="1" stop-color="#5e1c1c"/></linearGradient>
<radialGradient id="warm" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd27a" stop-opacity=".95"/><stop offset=".35" stop-color="#ff9a3c" stop-opacity=".45"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="eye" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#5a3a24"/><stop offset="1" stop-color="#1b0f08"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="soft2"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="grainX" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="knit" x="0" y="0" width="100%" height="100%"><feTurbulence type="turbulence" baseFrequency=".04 .35" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>`;
// Bust centered at (0,0) head center, head radius ~150. mood: 'scared'|'wow'|'happy'
window.timurBust=(mood='scared',rim='#9fd3ff',warmSide=1,blink=1,extra='')=>{
 const bl=Math.max(.08,blink);
 const brow=mood==='scared'?`<path d="M-88 -42 Q-62 -62 -34 -52" /><path d="M88 -42 Q62 -62 34 -52"/>`:mood==='wow'?`<path d="M-90 -60 Q-62 -80 -34 -66"/><path d="M90 -60 Q62 -80 34 -66"/>`:mood==='think'?`<path d="M-88 -60 Q-62 -74 -34 -62"/><path d="M88 -50 Q62 -58 34 -54"/>`:mood==='sleepy'?`<path d="M-88 -40 Q-62 -46 -34 -40"/><path d="M88 -40 Q62 -46 34 -40"/>`:`<path d="M-88 -56 Q-62 -70 -34 -60"/><path d="M88 -56 Q62 -70 34 -60"/>`;
 const mouth=mood==='think'?`<path d="M-26 74 Q0 66 30 78" stroke="#6e1f16" stroke-width="9" fill="none" stroke-linecap="round"/>`:mood==='sleepy'?`<ellipse cx="0" cy="76" rx="14" ry="10" fill="#6e1f16"/>`:mood==='happy'?`<path d="M-42 62 Q0 108 42 62 Q0 78 -42 62Z" fill="#7a2418"/><path d="M-26 74 Q0 86 26 74 L22 80 Q0 90 -22 80Z" fill="#fff"/>`
  :`<ellipse cx="0" cy="74" rx="${mood==='wow'?24:30}" ry="${mood==='wow'?30:20}" fill="#6e1f16"/><ellipse cx="0" cy="84" rx="16" ry="8" fill="#e0584e"/>`;
 return `<g>
 <!-- body -->
 <path d="M-210 420 Q-220 220 -120 170 Q0 140 120 170 Q220 220 210 420Z" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="8"/>
 <path d="M-210 420 Q-220 220 -120 170 Q0 140 120 170 Q220 220 210 420Z" filter="url(#knit)" fill="#000"/>
 <path d="M0 158 L0 420" stroke="#0b1a4a" stroke-width="7"/><path d="M-12 200 L-12 420 M12 200 L12 420" stroke="#e7ecff" stroke-width="5" stroke-dasharray="14 10"/>
 <path d="M-150 210 Q-190 300 -170 420" stroke="#8a5a2a" stroke-width="34" fill="none"/><path d="M150 210 Q190 300 170 420" stroke="#8a5a2a" stroke-width="34" fill="none"/>
 <path d="M-120 170 Q0 215 120 170 Q90 150 0 150 Q-90 150 -120 170Z" fill="#1a3fa8"/>
 <!-- neck shadow -->
 <ellipse cx="0" cy="150" rx="70" ry="22" fill="#a8613f"/>
 <!-- head -->
 <ellipse cx="0" cy="0" rx="150" ry="158" fill="url(#skin)" stroke="#3a1c10" stroke-width="8"/>
 <ellipse cx="-150" cy="12" rx="22" ry="34" fill="#f2b18c" stroke="#3a1c10" stroke-width="7"/><ellipse cx="150" cy="12" rx="22" ry="34" fill="#f2b18c" stroke="#3a1c10" stroke-width="7"/>
 <!-- rim light (cold) & warm light -->
 <path d="M${warmSide>0?-146:146} 10 Q${warmSide>0?-150:150} -90 ${warmSide>0?-90:90} -130" stroke="${rim}" stroke-width="10" fill="none" opacity=".75" stroke-linecap="round"/>
 <ellipse cx="${warmSide*70}" cy="40" rx="90" ry="110" fill="#ffb060" opacity=".22" filter="url(#soft)"/>
 <ellipse cx="-70" cy="44" rx="28" ry="16" fill="#ff8f8f" opacity=".55"/><ellipse cx="70" cy="44" rx="28" ry="16" fill="#ff8f8f" opacity=".55"/>
 <!-- eyes -->
 <ellipse cx="-58" cy="-8" rx="${mood==='wow'?30:26}" ry="${(mood==='wow'?36:32)*(mood==='sleepy'?.35:1)*bl}" fill="#fff" stroke="#3a1c10" stroke-width="5"/>
 <ellipse cx="58" cy="-8" rx="${mood==='wow'?30:26}" ry="${(mood==='wow'?36:32)*(mood==='sleepy'?.35:1)*bl}" fill="#fff" stroke="#3a1c10" stroke-width="5"/>
 ${bl>.4&&mood!=='sleepy'?`<g transform="translate(${mood==='think'?8:0} ${mood==='think'?-10:0})"><circle cx="-52" cy="-4" r="16" fill="url(#eye)"/><circle cx="64" cy="-4" r="16" fill="url(#eye)"/>
 <circle cx="-46" cy="-12" r="6" fill="#fff"/><circle cx="70" cy="-12" r="6" fill="#fff"/><circle cx="-56" cy="2" r="3" fill="#fff" opacity=".8"/><circle cx="60" cy="2" r="3" fill="#fff" opacity=".8"/></g>`:''}
 <g stroke="#3a1c10" stroke-width="10" fill="none" stroke-linecap="round">${brow}</g>
 <path d="M-8 22 Q4 40 -10 46" stroke="#b56a4a" stroke-width="6" fill="none" stroke-linecap="round"/>
 ${mouth}
 ${extra}
 ${mood==='scared'?'<path d="M118 -40 Q130 -10 118 4 Q106 -10 118 -40Z" fill="#bfe6ff" stroke="#3a7fb8" stroke-width="3"/>':''}
 <!-- hat -->
 <path d="M-150 -58 Q-160 -210 0 -222 Q160 -210 150 -58Z" fill="url(#hat)" stroke="#5a1f04" stroke-width="8"/>
 <path d="M-150 -58 Q-160 -210 0 -222 Q160 -210 150 -58Z" filter="url(#knit)" fill="#000"/>
 <g stroke="#c4510e" stroke-width="5" opacity=".7">${[-100,-60,-20,20,60,100].map(x=>`<path d="M${x} -70 Q${x*1.05} -150 ${x*.8} -205" fill="none"/>`).join('')}</g>
 <rect x="-166" y="-96" width="332" height="58" rx="28" fill="url(#cuff)" stroke="#5a1f04" stroke-width="8"/>
 <g stroke="#a33f08" stroke-width="6" opacity=".6">${Array.from({length:15},(_,i)=>`<path d="M${-150+i*21} -90 L${-150+i*21} -44"/>`).join('')}</g>
 <circle cx="0" cy="-238" r="46" fill="url(#pom)" stroke="#7a4a04" stroke-width="7"/>
 <path d="M-120 -170 Q-80 -205 -20 -212" stroke="#ffd59a" stroke-width="10" fill="none" opacity=".6" stroke-linecap="round"/>
 <!-- frost on hat -->
 <g fill="#eaf6ff" opacity=".9">${[[-130,-60],[-90,-40],[-40,-48],[30,-44],[90,-42],[140,-62],[-20,-270],[30,-250]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="${5+((x*7+y)%5+5)%5}"/>`).join('')}</g>
 </g>`};
// Frosty window with -45 thermometer and cold blue city outside
window.winterBg=(W,H)=>`
<defs><linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06122e"/><stop offset=".6" stop-color="#14306a"/><stop offset="1" stop-color="#2a5aa0"/></linearGradient>
<linearGradient id="room" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1a1410"/><stop offset=".5" stop-color="#3a2416"/><stop offset="1" stop-color="#140f0c"/></linearGradient>
<radialGradient id="frostR" cx=".5" cy=".5" r=".6"><stop offset=".55" stop-color="#dff2ff" stop-opacity="0"/><stop offset="1" stop-color="#e9f7ff" stop-opacity=".9"/></radialGradient></defs>
<rect width="${W}" height="${H}" fill="url(#room)"/>
<g transform="translate(${W*.52} ${H*.06})">
 <rect width="${W*.44}" height="${H*.72}" fill="url(#night)"/>
 ${Array.from({length:9},(_,i)=>{const x=i*W*.05,h=H*(.18+((i*37)%7)*.04);return `<rect x="${x}" y="${H*.72-h}" width="${W*.045}" height="${h}" fill="#0a1736"/>`+Array.from({length:6},(_,j)=>`<rect x="${x+8+(j%2)*22}" y="${H*.72-h+14+Math.floor(j/2)*30}" width="12" height="14" fill="${(i+j)%4?'#0e1f44':'#ffcf6a'}" opacity=".9"/>`).join('')}).join('')}
 <rect width="${W*.44}" height="${H*.72}" fill="url(#frostR)"/>
 <g stroke="#f2faff" stroke-width="3" opacity=".75" fill="none">${Array.from({length:22},(_,i)=>{const a=i*.29,cx=(i%2?W*.44:0),cy=(i*53)%(H*.72);return `<path d="M${cx} ${cy} l${Math.cos(a)*60*(i%2?-1:1)} ${Math.sin(a)*40} l${18*(i%2?-1:1)} -14 m-10 6 l${14*(i%2?-1:1)} 16"/>`}).join('')}</g>
 <rect x="-14" y="-14" width="${W*.44+28}" height="${H*.72+28}" fill="none" stroke="#e8e2d6" stroke-width="28"/>
 <rect x="${W*.22-8}" y="0" width="16" height="${H*.72}" fill="#e8e2d6"/><rect x="0" y="${H*.32}" width="${W*.44}" height="14" fill="#e8e2d6"/>
</g>
<g fill="#fff" opacity=".85">${Array.from({length:70},(_,i)=>`<circle cx="${(i*137)%W}" cy="${(i*71)%H}" r="${1.5+(i%4)}" opacity="${.3+(i%5)/8}"/>`).join('')}</g>`;
