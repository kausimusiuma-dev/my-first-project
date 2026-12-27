// POV test on another topic: "Lost in the forest", told by Timur himself ("я"). Only his hands/sleeves in frame, no head or face.
// Usage: node les.js -> les-silent.mp4 (15 s) + frames les-*.png
const {chromium}=require('playwright');const path=require('path');const {spawn}=require('child_process');
const EP='file://'+path.resolve(__dirname,'../ep08-lavina/episode/index.html')+'?capture';
const SRC=String.raw`
const mit=(x,y,rot=0,s=1,th=1,col='#ff7a1a',dk='#e05a00',cuff='#ffd23f',sl='url(#jacket)')=>'<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+s+')">'+
 '<rect x="-46" y="40" width="92" height="300" rx="30" fill="'+sl+'" stroke="#0b1a4a" stroke-width="7"/>'+
 '<rect x="-52" y="20" width="104" height="40" rx="14" fill="'+cuff+'" stroke="#7a5a00" stroke-width="6"/>'+
 '<path d="M-48 24 Q-58 -60 -30 -100 Q0 -126 30 -100 Q56 -60 48 24Z" fill="'+col+'" stroke="#5a2000" stroke-width="7"/>'+
 '<path d="'+(th>0?'M44 -10 Q86 -24 82 -56 Q76 -78 52 -60':'M-44 -10 Q-86 -24 -82 -56 Q-76 -78 -52 -60')+'" fill="'+col+'" stroke="#5a2000" stroke-width="7"/>'+
 [-30,-10,10,30].map(d=>'<path d="M'+d+' -80 V10" stroke="'+dk+'" stroke-width="4" stroke-dasharray="8 8"/>').join('')+'</g>';
const cap=(t,txt,col='#fff')=>'<g opacity="'+Math.min(1,t*4)+'"><rect x="150" y="610" width="980" height="76" rx="38" fill="#000" opacity=".6"/>'+T(640,662,txt,38,col,'middle',0)+'</g>';
const badge='<g><rect x="24" y="24" width="270" height="56" rx="28" fill="#ff7a1a" stroke="#000" stroke-width="5"/>'+T(159,62,'🎒 Я — ТИМУР',28,'#fff','middle',0)+'</g>';
const tree=(x,y,s,c='#1f5a3a',n=0)=>'<g transform="translate('+x+' '+y+') scale('+s+')"><rect x="-14" y="-40" width="28" height="140" fill="#4a2e1a"/><path d="M0 -320 L-90 -150 L-55 -150 L-120 -20 L120 -20 L55 -150 L90 -150Z" fill="'+c+'" stroke="#0a2a1a" stroke-width="6"/></g>';
const forest=(off,dark=0)=>{let s='<rect width="1280" height="720" fill="'+(dark?'#0b1a24':'#9fd0b0')+'"/>';
 for(let row=0;row<3;row++){const sc=.6+row*.35,y=300+row*120,c=dark?['#0e2a22','#0c241c','#0a1e18'][row]:['#5f9a74','#3f7a58','#1f5a3a'][row];
  for(let i=-2;i<12;i++){const x=((i*170+row*90+off*(1+row*.6))%1700+1700)%1700-200;s+=tree(x,y,sc,c)}}
 return s+'<rect y="'+(dark?560:560)+'" width="1280" height="160" fill="'+(dark?'#0a140e':'#6a8a3a')+'"/>';};
const basket='<g><path d="M-120 0 Q0 -200 120 0" stroke="#7a4a1a" stroke-width="16" fill="none"/><path d="M-150 0 H150 L120 120 H-120Z" fill="#c8883a" stroke="#5a3010" stroke-width="7"/>'+
 [[-70,-10],[0,-22],[70,-8]].map(([x,y])=>'<g transform="translate('+x+' '+y+')"><rect x="-12" y="0" width="24" height="40" fill="#f4e6c8"/><ellipse cy="0" rx="44" ry="26" fill="#c0392b" stroke="#5a0a0a" stroke-width="5"/><circle cx="-14" cy="-6" r="6" fill="#fff"/><circle cx="12" cy="-10" r="5" fill="#fff"/></g>').join('')+'</g>';
const F=(t)=>{let s='';
 if(t<3){const u=t,bob=Math.sin(u*6)*8;
  s=forest(-u*60)+'<path d="M560 720 Q620 600 640 560 Q660 600 720 720Z" fill="#a07a4a"/>'+'<g transform="translate(640 '+(480+bob)+') scale(1.2)">'+basket+'</g>'+mit(520,560+bob,25,1.1,1)+mit(760,560+bob,-25,1.1,-1)+
   cap(u,'Я — Тимур. Пошёл в лес за грибами…');
 } else if(t<6.5){const u=t-3,pan=Math.sin(u*2.2)*260;
  s=forest(pan)+[[300,200],[900,160],[640,120]].map(([x,y],i)=>u>.5+i*.6?pop(u,.5+i*.6,T(x,y,'?',130,'#ffd23f','middle',12),x,y-40):'').join('')+
   mit(330+pan*.1,700,15,1.2,1)+mit(950+pan*.1,700,-15,1.2,-1)+cap(u,u<1.8?'Огляделся… а тропинки нет.':'Деревья со всех сторон. Я заблудился!','#ffd23f');
 } else if(t<9.5){const u=t-6.5,k=ease(Math.min(1,u/1.2));
  s=forest(0)+'<rect x="520" y="0" width="240" height="720" fill="#5a3a22" stroke="#2a1a0a" stroke-width="8"/>'+[80,220,400,560].map(y=>'<path d="M560 '+y+' q40 20 80 0 q40 -20 80 0" stroke="#3a2412" stroke-width="7" fill="none"/>').join('')+
   mit(mix(200,470,k),520,mix(20,70,k),1.3,1)+mit(mix(1080,810,k),520,mix(-20,-70,k),1.3,-1)+
   pop(u,1.2,T(640,170,'СТОП!',120,'#ff3b30','middle',14),640,130)+cap(u,'Главное — остановиться. Обнимаю дерево и жду.');
 } else if(t<12.5){const u=t-9.5,d=Math.min(1,u/1.2);
  s=forest(0,1)+'<g opacity="'+(1-d*.0)+'"></g>'+
   [0,1,2].map(i=>{const q=(u*1.2+i/3)%1;return '<path d="M'+(700+q*300)+' '+(470-q*200)+' a'+(60+q*120)+' '+(60+q*120)+' 0 0 1 0 '+(120+q*240)+'" stroke="#ffd23f" stroke-width="8" fill="none" opacity="'+(1-q)+'"/>'}).join('')+
   '<g transform="translate(640 520) rotate(-20)"><rect x="-80" y="-24" width="160" height="48" rx="18" fill="#ff3b30" stroke="#5a0a0a" stroke-width="6"/><circle cx="-50" r="10" fill="#111"/></g>'+mit(560,640,40,1.3,1)+
   pop(u,.3,T(950,220,'ФЬЮ-ФЬЮ!',90,'#ffd23f','middle',12),950,190)+cap(u,'Темнеет. Свищу в свисток: его слышно дальше крика.');
 } else {const u=t-12.5,k=ease(Math.min(1,u/1.2));
  s=forest(0,1)+'<path d="M'+mix(1300,1100,k)+' 120 L640 720 L520 720 Z" fill="#fff6c0" opacity=".35"/><circle cx="'+mix(1300,1100,k)+'" cy="120" r="40" fill="#fff6c0"/>'+
   mit(mix(1300,900,k),mix(300,420,k),-120,1.3,1,'#2a2d38','#111','#ff7a1a','#ff7a1a')+mit(520,560,40,1.3,1)+
   pop(u,.6,T(640,200,'МЕНЯ НАШЛИ!',110,'#2ad46a','middle',14),640,160)+cap(u,'Спасатели пришли на свисток. Я спасён!','#2ad46a');
 }
 return s+badge;};`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:4/3});
 const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
 await p.addScriptTag({content:SRC+';window.F=F;'});
 await p.evaluate(()=>{const st=document.getElementById('stage');[...st.children].forEach(c=>{if(c.id!=='sv')c.style.display='none'});document.getElementById('sv').style.filter='';document.getElementById('cam').setAttribute('transform','')});
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',path.join(__dirname,'les-silent.mp4')]);
 for(let f=0;f<450;f++){const t=f/30;await p.evaluate(t=>{document.getElementById('cam').innerHTML=window.F(t)},t);
  const buf=await p.screenshot({type:'jpeg',quality:90});ff.stdin.write(buf);
  if([60,165,270,345,430].includes(f))await p.screenshot({path:path.join(__dirname,'les-'+f+'.png')});}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',errs.join('|'));await b.close()})();
