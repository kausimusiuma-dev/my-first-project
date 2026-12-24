// Renders YouTube covers for ep06 from the episode's own scene code. Usage: node make.js
const {chromium}=require('playwright');const path=require('path');
const EP='file://'+path.resolve(__dirname,'../episode/index.html')+'?capture';
const txt=(lines)=>`<g font-family="Rubik" font-weight="900" stroke="#000" paint-order="stroke" stroke-linejoin="round">${lines.map(([x,y,s,c,t,a])=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" stroke-width="${s/6}" text-anchor="${a||'start'}">${t}</text>`).join('')}</g>`;
const COVERS={
 'cover-A-1280x720':[1280,720,'', `SC.room(1.2,0,{phase:'dark',mood:'scared'})+'<rect width="1280" height="720" fill="#000" opacity=".15"/>'`, [[40,170,150,'#ffd23f','7 ДНЕЙ'],[40,270,86,'#fff','БЕЗ СВЕТА'],[40,350,60,'#7fd0ff','ЧТО ДЕЛАТЬ?']]],
 'cover-B-1280x720':[1280,720,'', `SC.street(2.6,0,{storm:1,sparks:1})+'<rect width="1280" height="720" fill="#000" opacity=".2"/>'+timur(980,440,1.0,'scared',1.2,{bob:0})+'<path d="M1000 600 L1280 470 L1280 720 L1050 720Z" fill="#fff6c8" opacity=".25"/>'`, [[40,160,120,'#fff','СВЕТ'],[40,280,120,'#ffd23f','ПРОПАЛ'],[40,380,80,'#7fd0ff','НА НЕДЕЛЮ']]],
};
(async()=>{const b=await chromium.launch();
 for(const [name,[w,h,_,expr,lines]] of Object.entries(COVERS)){
  const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:w/960});await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t])=>{const c=document.getElementById('cam');c.setAttribute('transform','');c.innerHTML=eval(expr)+t;['sub','chap','fade','wipe'].forEach(i=>document.getElementById(i).style.display='none');document.getElementById('sv').style.filter=''},[expr,txt(lines)]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 // vertical shorts covers
 const V=[['cover-short1-1080x1920',`SC.card(1.6,0,{k:'co2'})`,['ГЕНЕРАТОР','В КВАРТИРЕ','= СМЕРТЬ!'],['#fff','#ffd23f','#ff3b30']],
          ['cover-short2-1080x1920',`SC.card(2,0,{k:'jar'})`,['ЛАМПА','ИЗ ФОНАРИКА','ЗА 5 СЕКУНД'],['#ffd23f','#fff','#2ad46a']]];
 for(const [name,expr,t,c] of V){const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});await p.goto(EP+'&vert&h=&tag=');await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t,c])=>{const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=eval(expr);['sub','fade','vhead','vtag','wipe'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.display='none'});
   const d=document.createElement('div');d.style.cssText='position:absolute;left:0;right:0;top:640px;text-align:center;font-family:Rubik;font-weight:900;font-size:62px;line-height:1.1;text-shadow:0 5px 0 #000,4px 0 0 #000,-4px 0 0 #000,0 -4px 0 #000';
   d.innerHTML=t.map((x,i)=>`<div style="color:${c[i]}">${x}</div>`).join('');document.getElementById('stage').appendChild(d);
   const top=document.createElement('div');top.style.cssText='position:absolute;left:0;right:0;top:70px;text-align:center;font-family:Rubik;font-weight:900;font-size:46px;color:#7fd0ff;text-shadow:0 4px 0 #000,3px 0 0 #000,-3px 0 0 #000';top.textContent='НЕДЕЛЯ БЕЗ СВЕТА';document.getElementById('stage').appendChild(top)},[expr,t,c]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 await b.close()})();
