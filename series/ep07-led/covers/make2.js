// Ep07 covers, new preview scheme: huge face, clear emotion, strong contrast, pattern break, readable in 1 second.
// Usage: node make2.js   (writes cover-A/B 1280x720 and cover-short1/2 1080x1920)
const {chromium}=require('playwright');const path=require('path');
const EP='file://'+path.resolve(__dirname,'../episode/index.html')+'?capture';
const big=(x,y,s,c,t,a='middle',sw)=>`<text x="${x}" y="${y}" font-family="Rubik" font-weight="900" font-size="${s}" fill="${c}" stroke="#000" stroke-width="${sw||s/6}" paint-order="stroke" stroke-linejoin="round" text-anchor="${a}">${t}</text>`;
// broken-screen glass crack (pattern break)
const glass=(x,y,r,k=1)=>{let s='';for(let i=0;i<14;i++){const a=i/14*6.283+.2,L=r*(.55+((i*37)%5)/8);const mx=x+Math.cos(a+.08)*L*.45,my=y+Math.sin(a+.08)*L*.45;
 s+=`<path d="M${x} ${y} L${mx} ${my} L${x+Math.cos(a)*L} ${y+Math.sin(a)*L}" stroke="#fff" stroke-width="${7*k}" fill="none" opacity=".95"/><path d="M${x} ${y} L${mx} ${my} L${x+Math.cos(a)*L} ${y+Math.sin(a)*L}" stroke="#0a2a5a" stroke-width="${2.5*k}" fill="none"/>`}
 for(const rr of [.18,.34,.55]) s+=`<polygon points="${Array.from({length:14},(_,i)=>{const a=i/14*6.283+.2,q=r*rr*(.85+((i*13)%4)/10);return (x+Math.cos(a)*q).toFixed(0)+','+(y+Math.sin(a)*q).toFixed(0)}).join(' ')}" fill="none" stroke="#fff" stroke-width="${4*k}" opacity=".85"/>`;
 return s+`<circle cx="${x}" cy="${y}" r="${16*k}" fill="#fff"/>`};
// giant ice crack through the whole frame
const iceCrack=(pts,w)=>`<path d="M${pts.map(p=>p.join(' ')).join(' L')}" stroke="#04122a" stroke-width="${w}" fill="none" stroke-linejoin="round"/><path d="M${pts.map(p=>p.join(' ')).join(' L')}" stroke="#bff0ff" stroke-width="${w*.25}" fill="none" stroke-linejoin="round" transform="translate(-4 -4)"/>`;
const drops=(cx,cy,R,n,seed=1)=>Array.from({length:n},(_,i)=>{const a=(i*2.39+seed)%6.283,r=R*(.7+((i*31)%7)/10),s=10+(i*17)%22;return `<ellipse cx="${cx+Math.cos(a)*r}" cy="${cy-Math.abs(Math.sin(a))*r*.8}" rx="${s*.7}" ry="${s}" fill="#dff6ff" stroke="#3aa0ff" stroke-width="3" transform="rotate(${a*57} ${cx+Math.cos(a)*r} ${cy-Math.abs(Math.sin(a))*r*.8})"/>`}).join('');
// Timur sunk in a hole: face huge, cut at the water line
const inHole=(cx,cy,scale,wl,W,rx,ry,u=1.2)=>`<ellipse cx="${cx}" cy="${wl+10}" rx="${rx+40}" ry="${ry+20}" fill="#e8f6ff"/><ellipse cx="${cx}" cy="${wl+14}" rx="${rx}" ry="${ry}" fill="url(#water)"/>
 <svg x="0" y="0" width="${W}" height="${wl+6}" overflow="hidden"><g transform="translate(${cx} ${cy}) scale(${scale})">${timurBust('scared','#7fe0ff',-1,1)}</g></svg>
 ${ripples(u,cx,wl+12,rx*.9,ry*.6,3,.9)}<ellipse cx="${cx}" cy="${wl+8}" rx="${rx*.62}" ry="${ry*.28}" fill="#062448" opacity=".55"/>`;
const COVERS={
 // A: huge shocked face in the hole, the ice (and the screen) cracked, short text
 'cover-A-1280x720':[1280,720,()=>`<rect width="1280" height="720" fill="#061634"/>
  <rect y="300" width="1280" height="420" fill="#cfeaff"/>${iceCrack([[0,470],[180,520],[260,610],[420,640]],22)}${iceCrack([[900,720],[960,640],[1100,600],[1280,520]],22)}${iceCrack([[1280,330],[1120,360],[980,330]],16)}
  ${inHole(450,375,1.25,610,1280,400,115)}${drops(450,450,300,16)}${breath(1,280,190,-1,.7)}
  <g transform="rotate(-8 1010 250)">${big(1000,280,150,'#ffd23f','ПОД','middle',24)}${big(1000,440,150,'#ff2a2a','ЛЁД!','middle',24)}</g>
  ${glass(1180,80,260,1)}`],
 // B: face, «1-10-1» sign oversized like a road sign stuck in the ice
 'cover-B-1280x720':[1280,720,()=>`<rect width="1280" height="720" fill="#cfeaff"/><rect width="1280" height="300" fill="#2a6ad8"/>
  ${iceCrack([[0,420],[200,380],[330,470],[640,440]],26)}
  ${inHole(360,385,1.2,615,1280,340,105)}${drops(360,460,280,12,3)}
  <g transform="translate(940 360) rotate(7)"><rect x="-300" y="-230" width="600" height="400" rx="40" fill="#ffd23f" stroke="#000" stroke-width="16"/>${big(0,-30,150,'#000','1-10-1','middle',0)}${big(0,110,70,'#c00000','ПРАВИЛО','middle',0)}<rect x="-14" y="170" width="28" height="240" fill="#333"/></g>
  ${glass(80,640,220,.9)}`],
};
const V=[
 ['cover-short1-1080x1920',()=>`<rect width="1080" height="1920" fill="#061634"/><rect y="900" width="1080" height="1020" fill="#cfeaff"/>
  ${iceCrack([[0,1300],[200,1380],[260,1560],[460,1640]],26)}${iceCrack([[1080,1220],[880,1300],[820,1480]],22)}
  ${inHole(540,860,1.6,1280,1080,470,140)}${drops(540,980,400,18)}
  ${big(540,240,118,'#ffd23f','ПРОВАЛИЛСЯ?','middle',20)}${big(540,1720,150,'#ff2a2a','4 ШАГА','middle',24)}${glass(930,470,260,1)}`],
 ['cover-short2-1080x1920',()=>`<rect width="1080" height="1920" fill="#061634"/>
  <g transform="translate(540 760) rotate(-6)"><rect x="-430" y="-330" width="860" height="560" rx="30" fill="#7a7f8c" stroke="#04122a" stroke-width="16"/><path d="M-430 -330 L-330 -420 L530 -420 L430 -330Z" fill="#9aa0ac" stroke="#04122a" stroke-width="12"/>
   ${iceCrack([[-430,-120],[-150,-60],[-60,120],[180,60],[430,200]],30)}${iceCrack([[-60,120],[-30,230]],22)}</g>
  <g transform="translate(540 760)"><circle r="300" fill="none" stroke="#ff2a2a" stroke-width="56"/><path d="M-212 -212 L212 212" stroke="#ff2a2a" stroke-width="56"/></g>
  <g transform="translate(540 1560) scale(1.2)">${timurBust('scared','#7fe0ff',-1,1)}</g>
  ${big(540,240,120,'#fff','ЭТОТ ЛЁД','middle',20)}${big(540,1190,130,'#ffd23f','ОПАСЕН!','middle',22)}${glass(140,1700,260,1)}`],
];
(async()=>{const b=await chromium.launch();
 const shot=async(name,w,h,fn)=>{const p=await b.newPage({viewport:{width:w/2,height:h/2},deviceScaleFactor:2});await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
  await p.addScriptTag({content:`const big=${big};const glass=${glass};const iceCrack=${iceCrack};const drops=${drops};const inHole=${inHole};`});
  await p.evaluate(([w,h,src])=>{const svg=eval('('+src+')')();const st=document.getElementById('stage');st.style.width=w/2+'px';st.style.height=h/2+'px';
   [...st.children].forEach(c=>{if(c.id!=='sv')c.style.display='none'});const sv=document.getElementById('sv');sv.setAttribute('viewBox',`0 0 ${w} ${h}`);sv.style.width=w/2+'px';sv.style.height=h/2+'px';sv.style.filter='';
   const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=svg;},[w,h,fn.toString()]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});await p.close();console.log(name)};
 for(const [n,[w,h,fn]] of Object.entries(COVERS)) await shot(n,w,h,fn);
 for(const [n,fn] of V) await shot(n,1080,1920,fn);
 await b.close()})();
