// Renders YouTube covers for ep05 from the episode's own scene code. Usage: node make.js
const {chromium}=require('playwright');const path=require('path');
const EP='file://'+path.resolve(__dirname,'../episode/index.html')+'?capture';
const txt=(lines)=>`<g font-family="Rubik" font-weight="900" stroke="#000" paint-order="stroke" stroke-linejoin="round">${lines.map(([x,y,s,c,t,a])=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" stroke-width="${s/6}" text-anchor="${a||'start'}">${t}</text>`).join('')}</g>`;
const COVERS={
 'cover-A-1280x720':[1280,720,`roomScene`, `SC.room(1.2,0,{phase:'dark',mood:'scared'})`, [[40,150,140,'#fff','−45°'],[40,250,80,'#7fd0ff','ОТОПЛЕНИЕ'],[40,335,80,'#ffb02e','ОТКЛЮЧИЛИ']]],
 'cover-B-1280x720':[1280,720,'', `SC.window(2,0,{temp:-45,frost:1})+'<rect width="1280" height="720" fill="#000" opacity=".25"/>'+timur(900,430,1.05,'scared',1.2,{bob:0,after:'<path d="M-270 470 Q-280 230 -160 170 Q-60 205 0 255 Q60 205 160 170 Q280 230 270 470Z" fill="url(#blanket)" stroke="#2a0a0a" stroke-width="8"/>'})+breath(1.1,740,470,-1,.5)`, [[40,170,150,'#ffd23f','24 ЧАСА'],[40,280,90,'#fff','БЕЗ ТЕПЛА'],[40,380,90,'#7fd0ff','ПРИ −45°']]],
};
(async()=>{const b=await chromium.launch();
 for(const [name,[w,h,_,expr,lines]] of Object.entries(COVERS)){
  const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:w/960});await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t])=>{const c=document.getElementById('cam');c.setAttribute('transform','');c.innerHTML=eval(expr)+t;['sub','chap','fade','wipe'].forEach(i=>document.getElementById(i).style.display='none');document.getElementById('sv').style.filter=''},[expr,txt(lines)]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 // vertical shorts covers
 const V=[['cover-short1-1080x1920',`SC.kitchen(1.2,0,{stove:1,cross:1,mood:'scared'})`,['НЕ ГРЕЙСЯ','ГАЗОВОЙ','ПЛИТОЙ!'],['#fff','#ff3b30','#ff3b30']],
          ['cover-short2-1080x1920',`SC.tent(2,0,{build:1,inside:1,cat:1})`,['ПАЛАТКА','ИЗ ОДЕЯЛ','СПАСЁТ!'],['#ffd23f','#fff','#2ad46a']]];
 for(const [name,expr,t,c] of V){const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});await p.goto(EP+'&vert&h=&tag=');await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t,c])=>{const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=eval(expr);['sub','fade','vhead','vtag','wipe'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.display='none'});
   const d=document.createElement('div');d.style.cssText='position:absolute;left:0;right:0;top:640px;text-align:center;font-family:Rubik;font-weight:900;font-size:62px;line-height:1.1;text-shadow:0 5px 0 #000,4px 0 0 #000,-4px 0 0 #000,0 -4px 0 #000';
   d.innerHTML=t.map((x,i)=>`<div style="color:${c[i]}">${x}</div>`).join('');document.getElementById('stage').appendChild(d);
   const top=document.createElement('div');top.style.cssText='position:absolute;left:0;right:0;top:70px;text-align:center;font-family:Rubik;font-weight:900;font-size:46px;color:#7fd0ff;text-shadow:0 4px 0 #000,3px 0 0 #000,-3px 0 0 #000';top.textContent='−45° ЗА ОКНОМ';document.getElementById('stage').appendChild(top)},[expr,t,c]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 await b.close()})();
