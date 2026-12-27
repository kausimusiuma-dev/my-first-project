// POV test: the viewer IS the character ("ты"). No head or face in frame: only your own mittens, skis, the world.
// Usage: node pov.js  -> pov-silent.mp4 (12 s, 1280x720 @30) + frames pov-*.png
const {chromium}=require('playwright');const path=require('path');const {spawn}=require('child_process');
const EP='file://'+path.resolve(__dirname,'../../episode/index.html')+'?capture';
const SRC=String.raw`
const mit=(x,y,rot=0,s=1,th=1,col='#ff7a1a',dk='#e05a00',cuff='#ffd23f')=>'<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+s+')">'+
 '<rect x="-46" y="40" width="92" height="260" rx="30" fill="url(#jacket)" stroke="#0b1a4a" stroke-width="7"/>'+
 '<rect x="-52" y="20" width="104" height="40" rx="14" fill="'+cuff+'" stroke="#7a5a00" stroke-width="6"/>'+
 '<path d="M-48 24 Q-58 -60 -30 -100 Q0 -126 30 -100 Q56 -60 48 24Z" fill="'+col+'" stroke="#5a2000" stroke-width="7"/>'+
 '<path d="'+(th>0?'M44 -10 Q86 -24 82 -56 Q76 -78 52 -60':'M-44 -10 Q-86 -24 -82 -56 Q-76 -78 -52 -60')+'" fill="'+col+'" stroke="#5a2000" stroke-width="7"/>'+
 [-30,-10,10,30].map(d=>'<path d="M'+d+' -80 V10" stroke="'+dk+'" stroke-width="4" stroke-dasharray="8 8"/>').join('')+'</g>';
const cap=(t,txt,col='#fff')=>'<g opacity="'+Math.min(1,t*4)+'"><rect x="190" y="600" width="900" height="80" rx="40" fill="#000" opacity=".55"/>'+T(640,655,txt,40,col,'middle',0)+'</g>';
const badge='<g><rect x="24" y="24" width="250" height="56" rx="28" fill="#ff7a1a" stroke="#000" stroke-width="5"/>'+T(149,62,'👀 ТЫ — ГЕРОЙ',28,'#fff','middle',0)+'</g>';
const skis=(o)=>'<g transform="translate(0 '+o+')"><path d="M470 760 L590 430 Q600 400 618 420 L560 760Z" fill="#ff3b30" stroke="#5a0a0a" stroke-width="7"/><path d="M810 760 L690 430 Q680 400 662 420 L720 760Z" fill="#ff3b30" stroke="#5a0a0a" stroke-width="7"/></g>';
const F=(t)=>{let s='',cam='';
 if(t<3){const u=t,bob=Math.sin(u*6)*8;
  s=peaks(u)+firs8([90,200,1180],560,.9)+avSign(980,470,.85)+skis(bob*.5)+poleG(300,740+bob,330,18)+poleG(980,740-bob,330,-18)+mit(250,660+bob,-12,1.25,1)+mit(1030,660-bob,12,1.25,-1)+cap(u,'Ты на склоне. Рядом табличка: «Лавиноопасно».');
 } else if(t<6){const u=t-3,k=ease(Math.min(1,u/2.4)),sh=u>.6?Math.sin(u*70)*10*Math.min(1,(u-.6)*2):0;
  cam='translate('+sh+' '+(sh*.6)+')';
  s=peaks(u)+firs8([90,200,1180],560,.9)+avSign(980,470,.85)+
   (u>.3?'<path d="M180 470 '+Array.from({length:14},(_,i)=>'L'+(180+i*70*Math.min(1,(u-.3)*2))+' '+(470+(i%2?16:-8))).join(' ')+'" stroke="#2a4a7a" stroke-width="10" fill="none"/>':'')+
   (u>.3&&u<1.6?pop(u,.35,T(640,250,'ВУМП!',150,'#7fd0ff','middle',16),640,210):'')+
   cloud(u,640,mix(-260,520,k),mix(160,760,k),26,1,3)+
   skis(0)+poleG(300,740,330,18)+poleG(980,740,330,-18)+mit(mix(250,300,k),mix(660,420,k),mix(-12,-40,k),1.25,1)+mit(mix(1030,980,k),mix(660,420,k),mix(12,40,k),1.25,-1)+
   (u>1.6?T(640,140,'ЛАВИНА!',130,'#ff3b30','middle',16):'')+cap(u,u<1.6?'Под ногами ухает… и весь склон едет вниз!':'Крикни и уходи вбок!','#ffd23f');
 } else if(t<9){const u=t-6,k=ease(Math.min(1,u/1.5));
  s='<rect width="1280" height="720" fill="#e8f2ff"/>'+snowfall(u,80,W,H,3,4,.9)+
   '<g opacity="'+(.85*k)+'"><path d="M0 0 H1280 V720 H0Z M640 360 m-'+mix(900,420,k)+' 0 a'+mix(900,420,k)+' '+mix(700,300,k)+' 0 1 0 '+(2*mix(900,420,k))+' 0 a'+mix(900,420,k)+' '+mix(700,300,k)+' 0 1 0 -'+(2*mix(900,420,k))+' 0Z" fill="#9fb4cc" fill-rule="evenodd"/></g>'+
   mit(640,mix(980,560,ease(Math.min(1,u/1))),0,2.2,1)+mit(1060,mix(900,200,ease(Math.min(1,(u-.6)/1))),-14,1.2,-1)+
   pop(u,1.4,'<ellipse cx="640" cy="470" rx="240" ry="70" fill="none" stroke="#2ad46a" stroke-width="10" stroke-dasharray="22 14"/>',640,470)+
   cap(u,u<1.4?'Лавина останавливается. Одну руку — к лицу!':'Воздушный карман. Другая рука — вверх.','#ffd23f');
 } else {const u=t-9,lt=ease(Math.min(1,Math.max(0,(u-1.6)/1)));
  s='<rect width="1280" height="720" fill="#0a1426"/>'+
   [0,1,2].map(i=>{const q=(u*1.4+i/3)%1;return '<circle cx="640" cy="300" r="'+(60+q*260)+'" fill="none" stroke="#2ad46a" stroke-width="5" opacity="'+(.5*(1-q)*(1-lt))+'"/>'}).join('')+
   (u<1.6?T(640,290,'пи… пи… пи-пи-пи',56,'#2ad46a','middle',0):'')+
   '<ellipse cx="640" cy="200" rx="'+mix(0,520,lt)+'" ry="'+mix(0,220,lt)+'" fill="#dff0ff"/>'+
   (lt>.2?mit(640,mix(-200,230,lt),180,1.4,-1,'#2ad46a','#168a3e','#fff'):'')+
   mit(640,600,0,2.0,1)+
   cap(u,u<1.6?'Темно. Дыши медленно. Друг уже ищет тебя…':'Тебя нашли! Девятая минута. Ты жив!',u<1.6?'#fff':'#2ad46a');
 }
 return '<g transform="'+cam+'">'+s+'</g>'+badge;};`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:4/3});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
 await p.addScriptTag({content:SRC+';window.F=F;'});
 await p.evaluate(()=>{const st=document.getElementById('stage');[...st.children].forEach(c=>{if(c.id!=='sv')c.style.display='none'});document.getElementById('sv').style.filter='';document.getElementById('cam').setAttribute('transform','')});
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',path.join(__dirname,'pov-silent.mp4')]);
 for(let f=0;f<360;f++){const t=f/30;await p.evaluate(t=>{document.getElementById('cam').innerHTML=window.F(t)},t);
  const buf=await p.screenshot({type:'jpeg',quality:90});ff.stdin.write(buf);
  if([60,150,240,320].includes(f))await p.screenshot({path:path.join(__dirname,'pov-'+f+'.png')});}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',errs.join('|'));await b.close()})();
