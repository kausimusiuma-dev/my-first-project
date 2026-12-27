// Variant 2 samples (no head in frame): mittens, skis, backpack, Timur's hat as the channel symbol.
// Usage: node var2.js  -> var2-*.png
const {chromium}=require('playwright');const path=require('path');
const EP='file://'+path.resolve(__dirname,'../episode/index.html')+'?capture';
const SRC=String.raw`
const big=(x,y,s,c,t,sw)=>'<text x="'+x+'" y="'+y+'" font-family="Rubik" font-weight="900" font-size="'+s+'" fill="'+c+'" stroke="#000" stroke-width="'+(sw||s/6)+'" paint-order="stroke" stroke-linejoin="round" text-anchor="middle">'+t+'</text>';
// orange knit mitten + yellow cuff + blue sleeve; points "up" (along -y)
const mitten=(x,y,rot=0,s=1,thumb=1)=>'<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+s+')">'+
 '<rect x="-46" y="40" width="92" height="160" rx="30" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="7"/>'+
 '<rect x="-52" y="20" width="104" height="40" rx="14" fill="#ffd23f" stroke="#7a5a00" stroke-width="6"/>'+
 '<path d="M-48 24 Q-58 -60 -30 -100 Q0 -126 30 -100 Q56 -60 48 24Z" fill="#ff7a1a" stroke="#5a2000" stroke-width="7"/>'+
 '<path d="'+(thumb>0?'M44 -10 Q86 -24 82 -56 Q76 -78 52 -60':'M-44 -10 Q-86 -24 -82 -56 Q-76 -78 -52 -60')+'" fill="#ff7a1a" stroke="#5a2000" stroke-width="7"/>'+
 [-30,-10,10,30].map(dx=>'<path d="M'+dx+' -80 V10" stroke="#e05a00" stroke-width="4" stroke-dasharray="8 8"/>').join('')+'</g>';
// Timur's hat alone: the channel symbol
const hat=(x,y,s=1,rot=0)=>'<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+s+')">'+
 '<path d="M-150 40 Q-160 -150 0 -160 Q160 -150 150 40Z" fill="#ff7a1a" stroke="#5a2000" stroke-width="9"/>'+
 [-100,-60,-20,20,60,100].map(dx=>'<path d="M'+dx+' -130 Q'+(dx*1.1)+' -40 '+(dx*1.05)+' 30" stroke="#e05a00" stroke-width="6" fill="none"/>').join('')+
 '<rect x="-170" y="10" width="340" height="70" rx="26" fill="#ff8a2a" stroke="#5a2000" stroke-width="9"/>'+
 [-130,-90,-50,-10,30,70,110,150].map(dx=>'<path d="M'+dx+' 20 V70" stroke="#e05a00" stroke-width="5"/>').join('')+
 '<circle cy="-180" r="52" fill="#ffd23f" stroke="#7a5a00" stroke-width="8"/><circle cx="-16" cy="-196" r="14" fill="#fff6c0"/></g>';
const skis='<path d="M470 720 L590 430 Q600 400 618 420 L560 720Z" fill="#ff3b30" stroke="#5a0a0a" stroke-width="7"/><path d="M810 720 L690 430 Q680 400 662 420 L720 720Z" fill="#ff3b30" stroke="#5a0a0a" stroke-width="7"/>';
const snowPuffs=(cx,cy,sc,n=7)=>Array.from({length:n},(_,i)=>'<circle cx="'+(cx+(i-(n-1)/2)*70*sc)+'" cy="'+(cy-((i*37)%3)*14*sc)+'" r="'+((40+(i*13)%20)*sc)+'" fill="#fff" stroke="#9fc6ea" stroke-width="5"/>').join('');
const bgC=(w,h)=>'<defs><radialGradient id="cbg" cx=".5" cy=".4" r=".85"><stop offset="0" stop-color="#2a7ae8"/><stop offset="1" stop-color="#061634"/></radialGradient></defs><rect width="'+w+'" height="'+h+'" fill="url(#cbg)"/>';
const S={
 // 1. POV on the slope: we see through Timur's eyes
 pov:()=>peaks(1)+firs8([90,200,1180],560,.9)+avSign(980,470,.85)+skis+poleG(300,720,330,18)+poleG(980,720,330,-18)+mitten(250,640,-12,1.25,1)+mitten(1030,640,12,1.25,-1),
 // 2. after the avalanche: only the mitten sticks out, the hat lies nearby
 buried:()=>peaks(1,{noSlope:1})+'<path d="M-40 400 Q640 330 1320 400 V720 H-40Z" fill="#f4f9ff" stroke="#9fc6ea" stroke-width="8"/>'+
   '<svg x="0" y="0" width="1280" height="470" overflow="hidden">'+mitten(620,330,-8,1.1,1)+'</svg>'+snowPuffs(620,480,1.1,5)+hat(940,560,.42,24)+
   big(640,120,90,'#ffd23f','ЕГО МОГУТ УВИДЕТЬ!',14),
 // 3. close-up from below the shoulders: jacket, backpack straps, mittens holding the beacon
 beacon:()=>'<rect width="1280" height="720" fill="url(#cardBg)"/>'+
   '<path d="M300 0 H980 Q1040 360 1000 720 H280 Q240 360 300 0Z" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="9"/>'+
   '<path d="M640 0 V720" stroke="#0b1a4a" stroke-width="7"/><path d="M640 0 V720" stroke="#c8ccd6" stroke-width="3" stroke-dasharray="10 8"/>'+
   '<rect x="380" y="0" width="56" height="720" fill="#2a2d38"/><rect x="844" y="0" width="56" height="720" fill="#2a2d38"/>'+
   '<g transform="translate(640 380) scale(1.5)">'+beaconG(1,3.2)+'</g>'+mitten(470,520,58,1.1,1)+mitten(810,520,-58,1.1,-1)+
   [0,1,2].map(k=>'<circle cx="640" cy="380" r="'+(200+k*70)+'" fill="none" stroke="#2ad46a" stroke-width="6" opacity="'+(.7-k*.2)+'"/>').join(''),
 // 4. cover: hat tumbling in the avalanche + mitten out of the snow + text
 coverA:()=>bgC(1280,720)+'<path d="M0 560 Q640 470 1280 560 V720 H0Z" fill="#f4f9ff" stroke="#9fc6ea" stroke-width="8"/>'+
   '<svg x="0" y="0" width="1280" height="575" overflow="hidden">'+mitten(330,450,-10,1.3,1)+'</svg>'+snowPuffs(330,590,1.2,5)+
   hat(330,200,.7,-18)+[[520,140],[560,320],[150,120],[110,360],[600,480]].map(([x,y])=>'<path d="M'+x+' '+y+' l30 -20 M'+x+' '+y+' l34 6" stroke="#fff" stroke-width="10" stroke-linecap="round"/>').join('')+
   big(960,320,118,'#fff','ЛАВИНА!',20)+big(950,460,80,'#ffd23f','ЧТО ДЕЛАТЬ?',14),
 coverB:()=>bgC(1280,720)+'<path d="M0 560 Q640 470 1280 560 V720 H0Z" fill="#f4f9ff" stroke="#9fc6ea" stroke-width="8"/>'+
   '<svg x="0" y="0" width="1280" height="575" overflow="hidden">'+mitten(330,450,-10,1.3,1)+'</svg>'+snowPuffs(330,590,1.2,5)+
   hat(330,200,.7,-18)+big(950,320,190,'#ffd23f','15',30)+big(950,460,110,'#fff','МИНУТ',18),
};`;
(async()=>{const b=await chromium.launch();
 for(const [name,w,h] of [['pov',1280,720],['buried',1280,720],['beacon',1280,720],['coverA',1280,720],['coverB',1280,720]]){
  const p=await b.newPage({viewport:{width:w/2,height:h/2},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(EP);await p.evaluate(()=>document.fonts.ready);await p.addScriptTag({content:SRC+';window.S=S;'});
  await p.evaluate(([w,h,name])=>{const st=document.getElementById('stage');st.style.width=w/2+'px';st.style.height=h/2+'px';
   [...st.children].forEach(c=>{if(c.id!=='sv')c.style.display='none'});const sv=document.getElementById('sv');sv.setAttribute('viewBox',`0 0 ${w} ${h}`);sv.style.width=w/2+'px';sv.style.height=h/2+'px';sv.style.filter='';
   const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=window.S[name]();},[w,h,name]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,'var2-'+name+'.png')});console.log(name,errs.join('|'));await p.close()}
 await b.close()})();
