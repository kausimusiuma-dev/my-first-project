// Renders YouTube covers for ep07 from the episode's own scene code. Usage: node make.js
const {chromium}=require('playwright');const path=require('path');
const EP='file://'+path.resolve(__dirname,'../episode/index.html')+'?capture';
const txt=(lines)=>`<g font-family="Rubik" font-weight="900" stroke="#000" paint-order="stroke" stroke-linejoin="round">${lines.map(([x,y,s,c,t,a])=>`<text x="${x}" y="${y}" font-size="${s}" fill="${c}" stroke-width="${s/6}" text-anchor="${a||'start'}">${t}</text>`).join('')}</g>`;
const COVERS={
 'cover-A-1280x720':[1280,720,'', `'<g transform="translate(0 50)">'+SC.hole(.9,0,{phase:'shock'})+'</g><rect width="1280" height="60" fill="#5a8ad8"/><rect width="1280" height="230" fill="#000" opacity=".25"/>'`, [[640,130,118,'#fff','ПРОВАЛИЛСЯ','middle'],[640,215,84,'#7fd0ff','ПОД ЛЁД!','middle'],[640,690,80,'#ffd23f','ЧТО ДЕЛАТЬ?','middle']]],
 'cover-B-1280x720':[1280,720,'', `SC.lake(2.4,0,{reeds:1,crack:1})+'<rect width="1280" height="720" fill="#000" opacity=".12"/>'`, [[40,180,150,'#ffd23f','1-10-1'],[40,280,76,'#fff','ПРАВИЛО,'],[40,360,76,'#fff','КОТОРОЕ'],[40,440,76,'#7fd0ff','СПАСЁТ']]],
};
(async()=>{const b=await chromium.launch();
 for(const [name,[w,h,_,expr,lines]] of Object.entries(COVERS)){
  const p=await b.newPage({viewport:{width:960,height:540},deviceScaleFactor:w/960});await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t])=>{const c=document.getElementById('cam');c.setAttribute('transform','');c.innerHTML=eval(expr)+t;['sub','chap','fade','wipe'].forEach(i=>document.getElementById(i).style.display='none');document.getElementById('sv').style.filter=''},[expr,txt(lines)]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 // vertical shorts covers
 const V=[['cover-short1-1080x1920',`SC.hole(1.5,0,{phase:'arms'})`,['ПРОВАЛИЛСЯ','ПОД ЛЁД?','4 ШАГА'],['#fff','#7fd0ff','#ffd23f']],
          ['cover-short2-1080x1920',`SC.card(1.5,0,{k:'grey'})`,['КАКОЙ ЛЁД','ТЕБЯ','НЕ ВЫДЕРЖИТ?'],['#fff','#ffd23f','#ff3b30']]];
 for(const [name,expr,t,c] of V){const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});await p.goto(EP+'&vert&h=&tag=');await p.evaluate(()=>document.fonts.ready);
  await p.evaluate(([expr,t,c])=>{const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=eval(expr);['sub','fade','vhead','vtag','wipe'].forEach(i=>{const e=document.getElementById(i);if(e)e.style.display='none'});
   const d=document.createElement('div');d.style.cssText='position:absolute;left:0;right:0;top:640px;text-align:center;font-family:Rubik;font-weight:900;font-size:62px;line-height:1.1;text-shadow:0 5px 0 #000,4px 0 0 #000,-4px 0 0 #000,0 -4px 0 #000';
   d.innerHTML=t.map((x,i)=>`<div style="color:${c[i]}">${x}</div>`).join('');document.getElementById('stage').appendChild(d);
   const top=document.createElement('div');top.style.cssText='position:absolute;left:0;right:0;top:70px;text-align:center;font-family:Rubik;font-weight:900;font-size:46px;color:#7fd0ff;text-shadow:0 4px 0 #000,3px 0 0 #000,-3px 0 0 #000';top.textContent='ТИМУР ПОД ЛЬДОМ';document.getElementById('stage').appendChild(top)},[expr,t,c]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});console.log(name)}
 await b.close()})();
