// Ep08 covers, new preview scheme: huge face, clear emotion, strong contrast, pattern break, readable in 1 second.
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
const face=(x,y,sc)=>`<g transform="translate(${x} ${y}) scale(${sc})">${timurBust('scared','#7fe0ff',-1,1)}</g>`;
const bg=(w,h)=>`<defs><radialGradient id="cbg" cx=".35" cy=".45" r=".8"><stop offset="0" stop-color="#4a5a90"/><stop offset="1" stop-color="#0a0e1e"/></radialGradient></defs><rect width="${w}" height="${h}" fill="url(#cbg)"/>`;
// Minimal covers (PREVIEW_RULES): only shocked Timur buried in snow + short text.
const firC=(x,y,s,c,e)=>`<g transform="translate(${x} ${y}) scale(${s})"><rect x="-12" y="-30" width="24" height="40" fill="#2a1a0e"/><path d="M0 -330 L-70 -200 L-40 -200 L-105 -100 L-65 -100 L-130 0 L130 0 L65 -100 L105 -100 L40 -200 L70 -200Z" fill="${c}" stroke="${e}" stroke-width="6" stroke-linejoin="round"/></g>`;
const forestBack=(w,h,sl)=>{const k=h/720,cl=(x,y,r,c)=>`<g fill="${c}"><circle cx="${x-r}" cy="${y+r*.2}" r="${r*.75}"/><circle cx="${x}" cy="${y}" r="${r}"/><circle cx="${x+r*1.1}" cy="${y+r*.15}" r="${r*.8}"/><rect x="${x-r*1.7}" y="${y+r*.1}" width="${r*3.6}" height="${r*.8}" rx="${r*.4}"/></g>`;
 let s='';for(let i=0;i<5;i++) s+=cl(w*(i/4)+((i*53)%40)*k,(60+(i%2)*50)*k,(110+(i*37)%40)*k,i%2?'#1a1e30':'#262c44');
 const bx=w>h?w*.06:w*.86,by=h>w?260:20,sc=(w>h?1.6:2.4)*k/(h>w?2.67:1);
 return s+`<g transform="translate(${bx} ${by}) scale(${sc})"><path d="M40 0 L-30 120 L10 120 L-40 260 L70 90 L25 90 L70 0Z" fill="#fff6a0" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g>`};
const snowScene=(w,h,cx,cy,sc,sl)=>`${bg(w,h)}${forestBack(w,h,sl)}<svg x="0" y="0" width="${w}" height="${sl+30}" overflow="hidden">${face(cx,cy,sc)}</svg>
 <path d="M0 ${sl} Q${w*.15} ${sl-40} ${cx-sc*200} ${sl-30} Q${cx} ${sl-90} ${cx+sc*200} ${sl-30} Q${w*.85} ${sl-40} ${w} ${sl} V${h} H0Z" fill="#3a6a34" stroke="#12300e" stroke-width="8"/>
 ${[[-150,-40,46],[-70,-70,38],[40,-80,44],[140,-50,40],[-210,-10,30],[210,-15,34]].map(([dx,dy,r])=>`<circle cx="${cx+dx*sc}" cy="${sl+dy}" r="${r*sc}" fill="#5a9a3c" stroke="#12300e" stroke-width="5"/>`).join('')}`;
const COVERS={
 'cover-A-1280x720':[1280,720,()=>`${snowScene(1280,720,400,380,1.15,590)}${big(930,320,140,'#ffd23f','ГРОЗА!','middle',24)}${big(930,460,64,'#fff','ГДЕ ПРЯТАТЬСЯ?','middle',12)}`],
 'cover-B-1280x720':[1280,720,()=>`${snowScene(1280,720,400,380,1.15,590)}${big(930,320,96,'#fff','НЕ ПОД','middle',18)}${big(930,450,96,'#ff3b30','ДЕРЕВОМ!','middle',18)}`],
};
const V=[
 ['cover-short1-1080x1920',()=>`${snowScene(1080,1920,540,1000,2.0,1400)}${big(540,330,150,'#ffd23f','ГРОЗА?','middle',24)}${big(540,1720,90,'#fff','СЧИТАЙ СЕКУНДЫ!','middle',18)}`],
 ['cover-short2-1080x1920',()=>`${snowScene(1080,1920,540,1000,2.0,1400)}${big(540,330,84,'#fff','НЕГДЕ СПРЯТАТЬСЯ?','middle',16)}${big(540,1720,120,'#ffd23f','ПОЗА ГРОЗЫ','middle',22)}`],
];
(async()=>{const b=await chromium.launch();
 const shot=async(name,w,h,fn)=>{const p=await b.newPage({viewport:{width:w/2,height:h/2},deviceScaleFactor:2});await p.goto(EP);await p.evaluate(()=>document.fonts.ready);
  await p.addScriptTag({content:`const big=${big};const glass=${glass};const iceCrack=${iceCrack};const drops=${drops};const inHole=${inHole};const face=${face};const bg=${bg};const firC=${firC};const forestBack=${forestBack};const snowScene=${snowScene};`});
  await p.evaluate(([w,h,src])=>{const svg=eval('('+src+')')();const st=document.getElementById('stage');st.style.width=w/2+'px';st.style.height=h/2+'px';
   [...st.children].forEach(c=>{if(c.id!=='sv')c.style.display='none'});const sv=document.getElementById('sv');sv.setAttribute('viewBox',`0 0 ${w} ${h}`);sv.style.width=w/2+'px';sv.style.height=h/2+'px';sv.style.filter='';
   const cm=document.getElementById('cam');cm.setAttribute('transform','');cm.innerHTML=svg;},[w,h,fn.toString()]);
  await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,name+'.png')});await p.close();console.log(name)};
 for(const [n,[w,h,fn]] of Object.entries(COVERS)) await shot(n,w,h,fn);
 for(const [n,fn] of V) await shot(n,1080,1920,fn);
 await b.close()})();
