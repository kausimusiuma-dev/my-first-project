// Episode engine: sets, character rig, subtitles. Shots live in shots.js.
const $=id=>document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const lin=x=>clamp(x,0,1);
const ease=x=>{x=lin(x);return x*x*(3-2*x)};
const eOut=x=>{x=lin(x);return 1-Math.pow(1-x,3)};
const back=x=>{x=lin(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const mix=(a,b,k)=>a+(b-a)*k;
let seed=11;const rnd=()=>(seed=(seed*9301+49297)%233280)/233280;
const SETS=['seaBG','faceShot','insideShot','underShot','spShot','deckShot','cardShot','mapShot'];

/* ---------- static generation ---------- */
function buildStatic(){
 let s='';for(let i=0;i<170;i++){const x=-1800+rnd()*5600,y=-1400+rnd()*2050,R=1.5+rnd()*4;s+=`<circle class="st" cx="${x}" cy="${y}" r="${R}" fill="#fff" data-p="${rnd()*6.28}"/>`}$('stars').innerHTML=s;
 const mk=(id,n,big)=>{let h='';for(let i=0;i<n;i++)h+=`<circle class="sf" r="${(big?3:1.5)+rnd()*(big?6:3)}" data-x="${rnd()*1920}" data-y="${rnd()*1080}" data-s="${.5+rnd()}" opacity="${.5+rnd()*.5}"/>`;$(id).innerHTML=h};
 mk('snow',70,true);mk('snow2',60,true);mk('snow3',70,false);
 let r='';for(let i=0;i<18;i++){const a=i/18*Math.PI*2,b=a+Math.PI/36;r+=`<path d="M960 560 L${960+Math.cos(a)*1600} ${560+Math.sin(a)*1600} L${960+Math.cos(b)*1600} ${560+Math.sin(b)*1600}Z"/>`}$('cardRays').innerHTML=r;
 let c='';for(let i=0;i<10;i++)c+=`<path class="chip" d="M0 0 l12 -6 l6 10 l-12 6z" data-a="${rnd()*Math.PI-Math.PI}" data-v="${200+rnd()*300}"/>`;$('chips').innerHTML=c;
 let sl='';for(let i=0;i<14;i++)sl+=`<line class="sl" y1="${760+rnd()*240}" y2="0" data-x="${rnd()*2400}" data-l="${80+rnd()*160}"/>`;$('speedLines').innerHTML=sl;
 let g='';for(let i=0;i<40;i++)g+=`<ellipse class="gl" cx="${-1500+rnd()*5000}" cy="${760+rnd()*300}" rx="${20+rnd()*40}" ry="4" fill="#8fb4ff" data-p="${rnd()*6}"/>`;$('glints').innerHTML=g;
 let w='';for(let i=0;i<12;i++)w+=`<path class="wl" data-x="${rnd()*2400}" data-y="${100+rnd()*800}" data-l="${120+rnd()*200}"/>`;$('wind').innerHTML=w;
 let d='';for(let i=0;i<14;i++)d+=`<circle class="dr" r="${5+rnd()*5}" data-x="${-300+rnd()*600}" data-p="${rnd()}"/>`;$('drips').innerHTML=d;
 let b='';for(let i=0;i<7;i++)b+=`<g class="blk" opacity="0" transform="translate(${-300+ (i%4)*70} ${-6-Math.floor(i/4)*36})"><use href="#block"/></g>`;$('blocksG').innerHTML=b;
 let f='';for(let i=0;i<7;i++)f+=`<g class="fsh" data-y="${300+rnd()*600}" data-s="${.6+rnd()*.7}" data-v="${120+rnd()*160}" data-x="${rnd()*2200}"><use href="#fish"/></g>`;$('fishes').innerHTML=f;
 let bu='';for(let i=0;i<18;i++)bu+=`<circle class="bub" r="${4+rnd()*10}" data-x="${rnd()*1920}" data-p="${rnd()}"/>`;$('bubbles').innerHTML=bu;
 let st='';for(let i=0;i<3;i++)st+=`<path class="stm" data-i="${i}"/>`;$('steam').innerHTML=st;$('mugSteam').innerHTML=st;
 const M=window.MAP;$('gLand').setAttribute('d',M.land);$('gLandSh').setAttribute('d',M.land);$('gBord').setAttribute('d',M.borders);$('gGrat').setAttribute('d',M.grat);$('gC66').setAttribute('d',M.circle66);
 const P=M.pts;$('iceCapC').setAttribute('cx',P.pole[0]);$('iceCapC').setAttribute('cy',P.pole[1]);
 const L=[['ГРЕНЛАНДИЯ',P.greenland,52],['РОССИЯ',[1560,560],56],['КАНАДА',[330,150],50],['Шпицберген',[P.svalbard[0]+20,P.svalbard[1]+90],36],['Земля Франца-Иосифа',[P.franzjosef[0]+150,P.franzjosef[1]+70],32],['Северный полюс',[P.pole[0],P.pole[1]-56],38],['пролив Фрама',[P.fram[0]-180,P.fram[1]+10],36],['Новосибирские о-ва',[P.nsib[0]-40,P.nsib[1]+70],32],['Атлантика',[P.atlantic[0]+40,P.atlantic[1]-40],40]];
 $('labels').innerHTML=L.map(([t,[x,y],f])=>`<text x="${x}" y="${y}" font-size="${f}" ${/полюс|Фрама|Атлантика/.test(t)?'fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke"':''}>${t}</text>`).join('');
 $('framQ').setAttribute('transform',`translate(${P.fram[0]-30} ${P.fram[1]+120})`);
 const smooth=pts=>{let dp=`M${pts[0]}`;for(let i=0;i<pts.length-1;i++){const p0=pts[Math.max(0,i-1)],p1=pts[i],p2=pts[i+1],p3=pts[Math.min(pts.length-1,i+2)];
  dp+=` C${p1[0]+(p2[0]-p0[0])/6} ${p1[1]+(p2[1]-p0[1])/6} ${p2[0]-(p3[0]-p1[0])/6} ${p2[1]-(p3[1]-p1[1])/6} ${p2[0]} ${p2[1]}`}return dp};
 $('driftP').setAttribute('d',smooth(M.drift2));$('driftTrail').setAttribute('d',smooth(M.drift2));$('sp1P').setAttribute('d',smooth(M.sp1));
 const bb=M.beaufort;$('gyre').innerHTML=`<path d="M${bb[0]} Q${bb[1]} ${bb[2]} T${bb[3]} T${bb[4]}"/><path d="M1420 200 q120 60 60 180"/>`;
 $('shipsG').innerHTML=M.ships.map(([x,y])=>`<g transform="translate(${x} ${y}) scale(.09)"><use href="#ship"/></g>`).join('');
}
buildStatic();
const Q=s=>[...document.querySelectorAll(s)];
const stars=Q('.st'),chips=Q('.chip'),slines=Q('.sl'),glints=Q('.gl'),winds=Q('.wl'),drips=Q('.dr'),blocks=Q('.blk'),fishes=Q('.fsh'),bubs=Q('.bub');
const flakesBy=id=>Q('#'+id+' .sf');const FL={snow:flakesBy('snow'),snow2:flakesBy('snow2'),snow3:flakesBy('snow3')};
const driftLen=()=>$('driftP').getTotalLength();

/* ---------- character rig ---------- */
const MOUTH={smile:'M160 215 q20 18 40 0',grin:'M156 208 q24 4 48 0 q-2 30 -24 30 q-22 0 -24 -30z',worry:'M162 224 q18 -12 36 0',shock:'M166 214 q14 -14 28 0 q4 22 -14 24 q-18 -2 -14 -24z',flat:'M164 220 h32',yawn:'M164 210 q16 -10 32 0 q6 28 -16 30 q-22 -2 -16 -30z',sad:'M162 226 q18 -16 36 0',teeth:'M160 214 h40 v12 h-40z M170 214 v12 M180 214 v12 M190 214 v12',shout:'M160 206 q20 -6 40 0 q4 36 -20 38 q-24 -2 -20 -38z'};
const BROW={calm:['M134 158 q14-8 28 -2','M198 156 q14-6 28 2'],worry:['M134 150 q16 2 28 12','M198 162 q12-10 28-12'],shock:['M132 140 q16-12 30 -4','M198 136 q14-8 30 4'],happy:['M134 150 q14-10 28 -4','M198 146 q14-6 28 4'],angry:['M134 152 q16 4 28 14','M198 166 q12-6 28-14'],sad:['M134 160 q16 -10 28 -16','M198 144 q12 6 28 16']};
function rig(o){
 const bl=o.blink??1, closed=o.closed??0;
 const k=Math.max(0.06,bl*(1-closed));
 $('eyes').setAttribute('transform',`translate(0 ${180*(1-k)}) scale(1 ${k})`);
 $('lidL').setAttribute('opacity',k<.2?1:0);$('lidR').setAttribute('opacity',k<.2?1:0);
 $('pupils').setAttribute('transform',`translate(${o.look||0} ${o.lookY||0})`);
 $('head').setAttribute('transform',`translate(${o.headX||0} ${o.headY||0}) rotate(${o.tilt||0} 180 240)`);
 $('mouth').setAttribute('d',MOUTH[o.mouth||'smile']);
 const br=BROW[o.brow||'calm'];$('browL').setAttribute('d',br[0]);$('browR').setAttribute('d',br[1]);
 $('pom').setAttribute('transform',`rotate(${o.pom||0} 180 70)`);
 $('armL').setAttribute('transform',`rotate(${o.armL||0} 112 255)`);$('armR').setAttribute('transform',`rotate(${o.armR||0} 248 255)`);
 const sq=o.squash||0;
 $('torso').setAttribute('transform',`translate(0 ${o.sit?70:0}) translate(180 450) scale(${1+sq*.5} ${1-sq}) translate(-180 -450)`);
 $('legs').setAttribute('opacity',o.sit?0:1);$('legsSit').setAttribute('opacity',o.sit?1:0);
 $('plaid').setAttribute('opacity',o.plaid?1:0);$('straps').setAttribute('opacity',o.plaid?0:1);$('sweat').setAttribute('opacity',o.sweat?1:0);$('frost').setAttribute('opacity',o.frost?1:0);
 $('handProp').innerHTML=o.prop||'';
}
const BLINKS=[];for(let x=1.3;x<800;x+=2.6+((x*7.3)%1.7))BLINKS.push(x);
function blink(t){for(const b of BLINKS){if(b>t)break;const d=t-b;if(d<.16)return 1-Math.sin(d/.16*Math.PI)}return 1}
// poses: returns rig options
function pose(name,t,u,expr={}){
 const br=Math.sin(t*2)*1.5;
 const o={blink:blink(t),armL:br,armR:-br,pom:Math.sin(t*3)*5,...EXPR[expr.e||'calm'],...expr};
 switch(name){
  case 'wave': o.armR=-150+Math.sin(u*9)*18;o.armL=br;break;
  case 'wave2': o.armR=-150+Math.sin(u*9)*18;o.armL=150-Math.sin(u*9+1)*18;o.headY=-Math.abs(Math.sin(u*9))*6;break;
  case 'build': o.armR=-60+Math.sin(u*7)*40;o.armL=40+Math.sin(u*7+1)*20;break;
  case 'shiver': o.headX=Math.sin(t*60)*3;o.armL=60;o.armR=-60+0;o.armR=60*-1;o.armL=-50;o.armR=50;o.frost=1;break;
  case 'hug': o.armL=-50;o.armR=50;break;
  case 'sit': o.sit=1;o.armR=-30+Math.sin(u*1.5)*4;o.armL=20;break;
  case 'sitPull': o.sit=1;o.armR=-60-40*ease((u-1)/.4)+Math.sin(u*20)*3*(u>1&&u<1.5);o.armL=20;break;
  case 'arms': o.armL=150+Math.sin(u*8)*10;o.armR=-150-Math.sin(u*8)*10;break;
  case 'exercise': {const k=(Math.sin(u*6)+1)/2;o.armL=mix(10,165,k);o.armR=-mix(10,165,k);o.squash=(1-k)*.05;break}
  case 'crouch': o.squash=.12;o.armL=-40;o.armR=40;break;
  case 'point': o.armR=-110;break;
  case 'jump': {const k=Math.max(0,Math.sin(lin(u/.6)*Math.PI));o.jump=k;o.armL=120*k;o.armR=-120*k;break}
  case 'cheer': o.armL=150+Math.sin(u*10)*15;o.armR=-150-Math.sin(u*10+.5)*15;o.headY=-Math.abs(Math.sin(u*10))*8;break;
 }
 return o;
}
const EXPR={
 calm:{mouth:'smile',brow:'calm'}, happy:{mouth:'grin',brow:'happy'}, worry:{mouth:'worry',brow:'worry'}, shock:{mouth:'shock',brow:'shock'},
 flat:{mouth:'flat',brow:'calm'}, sad:{mouth:'sad',brow:'sad'}, cold:{mouth:'teeth',brow:'worry'}, angry:{mouth:'flat',brow:'angry'},
 shout:{mouth:'shout',brow:'angry'}, wow:{mouth:'shock',brow:'happy'}, determined:{mouth:'flat',brow:'angry'}, sleepy:{mouth:'flat',brow:'sad',closed:.6}
};

/* ---------- helpers ---------- */
function wave(base,amp,len,spd,t,ph,x0=-2000,x1=4000){let d=`M${x0} 2200 L${x0} ${base}`;for(let x=x0;x<=x1;x+=40)d+=` L${x} ${(base+Math.sin(x/len+t*spd+ph)*amp+Math.sin(x/(len*.43)+t*spd*1.7)*amp*.35).toFixed(1)}`;return d+` L${x1} 2200Z`}
function snowFx(arr,t,wind=60,a=1){arr.forEach(f=>{const s=+f.dataset.s;const x=((+f.dataset.x+t*wind*s)%2000+2000)%2000-40,y=((+f.dataset.y+t*90*s)%1160)-40;f.setAttribute('cx',(x+Math.sin(t*2*s+ +f.dataset.x)*12).toFixed(1));f.setAttribute('cy',y.toFixed(1))});}
function setCam(id,x,y,z,rot=0){$(id).setAttribute('transform',`translate(960 540) rotate(${rot}) scale(${z}) translate(${-x} ${-y})`)}
function camOf(c,p){if(!c)return[960,600,1];if(Array.isArray(c[0])){const k=c[2]==='lin'?lin(p):ease(p);return[0,1,2].map(i=>mix(c[0][i],c[1][i],k))}return c}
function show(name){SETS.forEach(g=>$(g).setAttribute('opacity',g===name?1:0))}
function label(txt,a){$('label').style.opacity=a;$('label').firstChild.textContent=txt}
function steamFx(paths,t,x0=0,y0=-110){paths.forEach(p=>{const i=+p.dataset.i,ph=(t*.6+i/3)%1;p.setAttribute('d',`M${x0-20+i*20} ${y0} q${-14+Math.sin(t*3+i)*10} ${-30} 0 ${-60} q14 -30 0 -60`);p.setAttribute('transform',`translate(0 ${-ph*40})`);p.setAttribute('opacity',(1-ph)*.8)})}

/* ---------- SEA SET ---------- */
const PAL={night:['skyNight','seaNight',1,0,.35],dusk:['skyDusk','seaDusk',.25,0,0],day:['skyDay','seaDay',0,1,0],polar:['skyPolar','seaNight',1,0,1],warm:['skyDay','seaWarm',0,1,0]};
function sea(t,u,p,o={}){
 show('seaBG');
 const pal=PAL[o.time||'night'];
 $('skyR').setAttribute('fill',`url(#${pal[0]})`);$('seaR').setAttribute('fill',`url(#${pal[1]})`);
 const starA=o.stars??pal[2];
 stars.forEach(s=>s.setAttribute('opacity',(starA*(.4+.6*Math.abs(Math.sin(t*1.3+ +s.dataset.p)))).toFixed(2)));
 $('moon').setAttribute('opacity',o.moon??(pal[0]==='skyNight'?1:0));
 const sun=o.sun; $('sun').setAttribute('opacity',sun?1:(pal[3]?1:0));
 const sp=sun?sun:[1500,200]; $('sun').setAttribute('transform',`translate(${sp[0]} ${sp[1]})`);
 const aur=o.aurora??pal[4]; $('aurora').setAttribute('opacity',aur);
 glints.forEach(g=>g.setAttribute('opacity',(.15+.35*Math.max(0,Math.sin(t*2+ +g.dataset.p))).toFixed(2)));
 const wc=o.time==='day'||o.time==='warm'?['#2b6fb0','#1f5a99']:o.time==='dusk'?['#3e2f66','#2e2254']:['#14306a','#0f2350'];
 $('wave1').setAttribute('fill',wc[0]);$('wave2').setAttribute('fill',wc[1]);
 $('wave1').setAttribute('d',wave(735,10,90,1.2,t,0));$('wave2').setAttribute('d',wave(822,15,70,1.6,t,2));
 $('aur1').setAttribute('d',`M-600 ${120+Math.sin(t*.6)*30} Q400 ${-60+Math.sin(t*.8)*50} 1000 ${140+Math.cos(t*.5)*40} T2600 ${60+Math.sin(t*.7)*40} L2600 260 Q1400 ${330+Math.sin(t)*30} -600 280Z`);
 $('aur2').setAttribute('d',`M-600 ${200+Math.cos(t*.7)*30} Q600 ${40+Math.sin(t*.9)*40} 1300 ${220+Math.sin(t*.6)*40} T2600 ${160+Math.cos(t*.8)*40} L2600 300 Q1200 ${360+Math.cos(t)*20} -600 330Z`);
 $('aur3').setAttribute('d',`M-600 ${40+Math.sin(t*.5)*30} Q700 ${-120+Math.cos(t*.7)*40} 1500 ${60+Math.sin(t*.6)*30} T2600 ${0+Math.cos(t*.9)*30} L2600 140 Q1200 ${200+Math.sin(t)*20} -600 160Z`);
 const rockA=o.rock??1.5, bob=Math.sin(t*1.1)*8, ang=Math.sin(t*.9)*rockA;
 $('floeG').setAttribute('transform',`translate(960 ${770+bob}) rotate(${ang})`);
 {const fs=o.floeScale??2.3;$('floeScale').setAttribute('transform',`scale(${fs} ${fs>1?1.15:Math.max(.6,fs)})`)}
 const c=camOf(o.cam,p); let sh=o.shake||0; setCam('cam',c[0]+Math.sin(t*70)*sh,c[1]+Math.cos(t*63)*sh,c[2],(o.rot||0)+Math.sin(t*40)*sh*.05);
 // hero
 if(o.hero===false){$('heroSea').setAttribute('opacity',0)}else{
  const h=o.hero||{};const s=h.s??.85, hx=h.x??-15, hy=(h.y??-2);
  const ro=pose(h.pose||'stand',t,u,h);
  const jy=ro.jump?-ro.jump*120:0, shx=h.pose==='shiver'?Math.sin(t*50)*3:0;
  $('heroSea').setAttribute('opacity',1);
  $('heroSea').setAttribute('transform',`translate(${hx-180*s*(h.flip?-1:1)+shx} ${hy-472*s+jy}) scale(${s*(h.flip?-1:1)} ${s})`);
  rig(ro);
 }
 // props reset
 const pr=o.props||{};
 $('iglooG').setAttribute('opacity',pr.igloo!==undefined?1:0);
 $('iglooClipR').setAttribute('y',-220+(1-(pr.igloo??1))*240);$('iglooClipR').setAttribute('height',240);
 $('iglooG').setAttribute('transform',`translate(${pr.iglooX??-360} -8)`);
 $('blocksG').setAttribute('opacity',pr.blocks?1:0);blocks.forEach((b,i)=>b.setAttribute('opacity',i<(pr.blocks||0)?1:0));
 $('holeG').setAttribute('opacity',pr.hole?1:0);
 $('oldIceG').setAttribute('opacity',pr.oldIce?1:0);
 $('potG').setAttribute('opacity',pr.pot?1:0); if(pr.pot)steamFx(Q('#steam .stm'),t,0,-100);
 if(pr.seal){$('sealG').setAttribute('opacity',1);const r=eOut(pr.seal.rise??1);$('sealG').setAttribute('transform',`translate(${pr.seal.x??140} ${60-r*70}) scale(${pr.seal.s??1})`)}else $('sealG').setAttribute('opacity',0);
 const bearAt=(id,b)=>{if(!b){$(id).setAttribute('opacity',0);return}const walk=b.walk??1;$(id).setAttribute('opacity',b.a??1);
  $(id).setAttribute('transform',`translate(${b.x} ${b.y}) scale(${(b.s??1)*(b.flip?-1:1)} ${b.s??1})`);
  Q(`#${id} #bLegF, #${id} #bLegB`);};
 bearAt('farBear',pr.farBear);bearAt('nearBear',pr.nearBear);
 const bl=Math.sin(t*6)*12*((pr.nearBear||pr.farBear)?1:0);$('bLegF').setAttribute('transform',`rotate(${bl})`);$('bLegB').setAttribute('transform',`rotate(${-bl})`);
 const shipAt=(id,sh2)=>{if(!sh2){$(id).setAttribute('opacity',0);return}$(id).setAttribute('opacity',sh2.a??1);$(id).setAttribute('transform',`translate(${sh2.x} ${sh2.y+Math.sin(t*1.2)*4}) scale(${sh2.s})`)};
 shipAt('farShip',pr.farShip);shipAt('nearShip',pr.nearShip);
 $('beacon').setAttribute('opacity',Math.sin(t*8)>0?1:.3);
 $('ridges').setAttribute('opacity',pr.ridges!==undefined?1:0);
 if(pr.ridges!==undefined){const k=eOut(pr.ridges);$('ridge1').setAttribute('transform',`translate(0 ${(1-k)*140})`);$('ridge2').setAttribute('transform',`translate(0 ${(1-k)*120})`)}
 $('crack').setAttribute('opacity',pr.crack!==undefined?1:0);
 if(pr.crack!==undefined){const cp=$('crackP'),L=cp.getTotalLength();cp.style.strokeDasharray=L;cp.style.strokeDashoffset=L*(1-eOut(pr.crack));$('crackB').setAttribute('opacity',pr.crack>=1?1:0)}
 $('crack2').setAttribute('opacity',pr.crack2!==undefined?1:0);
 if(pr.crack2!==undefined){const cp=$('crack2P'),L=cp.getTotalLength();cp.style.strokeDasharray=L;cp.style.strokeDashoffset=L*(1-eOut(pr.crack2))}
 $('chips').setAttribute('opacity',pr.chips!==undefined&&pr.chips>0&&pr.chips<1.2?1:0);
 if(pr.chips!==undefined)chips.forEach(cc=>{const a=+cc.dataset.a,v=+cc.dataset.v,tt=Math.max(0,pr.chips);cc.setAttribute('transform',`translate(${(pr.chipsX??-20)+Math.cos(a)*v*tt} ${Math.sin(a)*v*tt+500*tt*tt}) rotate(${tt*500})`)});
 $('drips').setAttribute('opacity',pr.drips?1:0);
 if(pr.drips){const fs=o.floeScale??1;drips.forEach(d=>{const ph=(t*.8+ +d.dataset.p)%1;d.setAttribute('cx',+d.dataset.x*fs);d.setAttribute('cy',(30+ph*60).toFixed(1));d.setAttribute('opacity',1-ph)})}
 if(pr.fish!==undefined){const k=pr.fish;$('jumpFish').setAttribute('opacity',k>0&&k<1?1:0);$('jumpFish').setAttribute('transform',`translate(${120+k*60} ${-Math.sin(k*Math.PI)*260}) rotate(${-60+k*120}) scale(.9)`)}else $('jumpFish').setAttribute('opacity',0);
 // fx
 $('speedLines').setAttribute('opacity',o.speed?.8:0);
 if(o.speed)slines.forEach(l=>{const x=((+l.dataset.x-u*900)%2400+2400)%2400-200;l.setAttribute('x1',x);l.setAttribute('x2',x+ +l.dataset.l);l.setAttribute('y2',l.getAttribute('y1'))});
 $('wind').setAttribute('opacity',o.wind?.55:0);
 if(o.wind)winds.forEach(w=>{const x=((+w.dataset.x+t*1400)%2600)-300,y=+w.dataset.y,l=+w.dataset.l;w.setAttribute('d',`M${x} ${y} q${l/2} ${-20} ${l} 0 q20 14 6 26`)});
 $('snow').setAttribute('opacity',o.snow===0?0:1); snowFx(FL.snow,t,o.wind?420:60);
 $('tint').setAttribute('opacity',o.tint||0);
}

/* ---------- other sets ---------- */
function face(t,u,p,o={}){show('faceShot');snowFx(FL.snow2,t,o.wind?380:30);
 $('faceSky').setAttribute('fill',`url(#${PAL[o.time||'night'][0]})`);
 const z=o.z??[1.02,1.07]; const sh=o.shake||0;
 $('faceCam').setAttribute('transform',`translate(${960+Math.sin(t*70)*sh} ${540+Math.cos(t*60)*sh}) scale(${mix(z[0],z[1],ease(p))}) translate(-960 -540)`);
 rig(pose(o.pose||'stand',t,u,o));
}
function inside(t,u,p,o={}){show('insideShot');
 $('insideGlow').setAttribute('opacity',(o.lamp===0?0:1)*(o.glow??1)*(.85+.15*Math.sin(t*9)*Math.sin(t*5)));$('insideLamp').setAttribute('opacity',o.lamp===0?0:1);
 $('insideHero').setAttribute('transform',`translate(${o.x??620} ${505+(o.sitY||0)}) scale(.95)`);
 rig(pose(o.pose||'stand',t,u,o));
 $('insideShot').setAttribute('transform',`translate(960 540) scale(${mix(1,1.06,ease(p))}) translate(-960 -540)`);
}
function under(t,u,p,o={}){show('underShot');
 fishes.forEach((f,i)=>{const s=+f.dataset.s,x=((+f.dataset.x+t*(+f.dataset.v)*(i%2?1:-1))%2400+2400)%2400-240,y=+f.dataset.y+Math.sin(t*2+i)*14;
  f.setAttribute('transform',`translate(${x} ${y}) scale(${s*(i%2?-1:1)} ${s})`)});
 bubs.forEach(b=>{const ph=(t*.25+ +b.dataset.p)%1;b.setAttribute('cx',+b.dataset.x+Math.sin(t*3+ph*10)*8);b.setAttribute('cy',1080-ph*900)});
 const bite=o.bite?ease((u-o.bite)/.3):0; $('hook').setAttribute('transform',`translate(0 ${-bite*80})`);$('line').setAttribute('d',`M1120 0 V${600-bite*80}`);
 $('underShot').setAttribute('transform',`translate(960 540) scale(${mix(1,1.08,ease(p))}) translate(-960 -540)`);
}
function sp1(t,u,p,o={}){show('spShot');
 $('spFlag').setAttribute('d',`M1064 424 q80 ${Math.sin(t*5)*14} 160 0 l-20 40 l20 40 q-80 ${Math.sin(t*5+1)*14} -160 0z`);
 $('vane').setAttribute('transform',`rotate(${t*200} 1300 520)`);
 $('spShip').setAttribute('opacity',o.ship?1:0);$('spShip').setAttribute('transform',`translate(${mix(2300,1650,eOut(p))} 770) scale(.6)`);
 $('spYear').setAttribute('opacity',o.year?ease(u/.3):0);
 const sc=o.small?mix(1,.55,ease(p)):1; $('spFloe').setAttribute('transform',`translate(960 720) scale(${sc} 1) translate(-960 -720)`);
 $('spInner').setAttribute('transform',`translate(960 540) scale(${mix(o.z0??1,o.z1??1.08,ease(p))}) translate(-960 -540)`);
}
function deck(t,u,p,o={}){show('deckShot');steamFx(Q('#mugSteam .stm'),t,0,-80);
 rig(pose(o.pose||'stand',t,u,{plaid:1,...o}));
 $('deckShot').setAttribute('transform',`translate(960 540) scale(${mix(1,1.06,ease(p))}) translate(-960 -540)`);
}
let cardKey=null;
function card(t,u,p,o={}){show('cardShot');
 $('cardBg').setAttribute('fill',o.bg||'#0b1433');
 $('cardRays').setAttribute('transform',`rotate(${t*6} 960 560)`);$('cardRays').setAttribute('opacity',o.rays===0?0:.16);
 const ck=(o.art||'')+(o.title||'')+(o.list||[]).join();if(cardKey!==ck){cardKey=ck;$('cardArt').innerHTML=o.art||'';$('cardT').innerHTML=o.title||'';
  $('listH').innerHTML=(o.list||[]).map(x=>`<div><b>✓</b>${x}</div>`).join('')}
 $('cardT').style.opacity=o.title?lin(u/.15):0;$('cardT').style.transform=`scale(${o.title?back(u/.35):1})`;
 const lk=o.list?(o.listN??o.list.length):0; $('listH').style.opacity=o.list?1:0;
 [...$('listH').children].forEach((el,i)=>{const k=o.listShow?(i<(o.listFrom||0)?1:eOut((u-.2-(i-(o.listFrom||0))*o.listShow)/.3)):1;el.style.opacity=i<lk?k:0;el.style.transform=`translateX(${(1-k)*-40}px)`;el.querySelector('b').style.opacity=k>=1||i<(o.listFrom||0)?1:0});
 const art=$('cardArt'); art.setAttribute('transform',`translate(960 ${(o.artY??600)}) scale(${(o.artS??1)*back(u/.4)}) translate(-960 -600)`);
 snowFx(FL.snow3,t,40); $('snow3').setAttribute('opacity',o.snow===0?0:1);
 if(o.anim)o.anim(t,u,p);
}
function mapv(t,u,p,o={}){show('mapShot');
 const c=camOf(o.cam||[MAP.pts.pole[0]-60,MAP.pts.pole[1]+80,1],p);setCam('mapCam',c[0],c[1],c[2],o.rot?o.rot*(1-eOut(p)):0);
 const L=driftLen();const pr=Array.isArray(o.prog)?mix(o.prog[0],o.prog[1],ease((u-.3)/Math.max(.5,(o.progDur||3)))):(o.prog??.18);
 const pt=$('driftP').getPointAtLength(L*pr);
 const drop=o.drop?eOut((u-.4)/.45):1, bounce=o.drop?Math.max(0,Math.sin(lin((u-.85)/.35)*Math.PI))*-12:0;
 $('pin').setAttribute('opacity',o.pin===0?0:1);
 $('pin').setAttribute('transform',`translate(${pt.x} ${pt.y-(1-drop)*400+bounce}) scale(${.9+.06*Math.sin(t*4)})`);
 $('pole').setAttribute('transform',`translate(${MAP.pts.pole}) scale(${1+.12*Math.sin(t*4)})`);
 $('driftP').setAttribute('opacity',(o.flow||0)*.95);$('driftP').style.strokeDashoffset=-t*60;
 $('gyre').setAttribute('opacity',(o.flow||0)*.7);$('gyre').style.strokeDashoffset=-t*50;
 $('driftTrail').setAttribute('opacity',o.trail?1:0);$('driftTrail').style.strokeDasharray=`${L*pr} ${L}`;
 const sp=$('sp1P'),SL=sp.getTotalLength();$('sp1P').setAttribute('opacity',o.sp1!==undefined?1:0);sp.style.strokeDasharray=`${SL*eOut(o.sp1??0)} ${SL}`;
 if(o.sp1!==undefined){const q=sp.getPointAtLength(SL*eOut(o.sp1));$('pin').setAttribute('transform',`translate(${q.x} ${q.y}) scale(.8)`);$('pin').querySelector('path').setAttribute('fill','#c62828')}else $('pin').querySelector('path').setAttribute('fill','#ff7a1a');
 $('shipsG').setAttribute('opacity',o.ships?ease(u/.5):0);
 $('framQ').setAttribute('opacity',o.q||0);
 $('odo').setAttribute('opacity',0);$('mapCam').setAttribute('opacity',1);$('mapShot').querySelector('rect').setAttribute('opacity',1);
 if(o.label)label(o.label,ease((u-(o.labelAt??.6))/.3));
}

/* ---------- subtitles ---------- */
let lastSub='';
function subs(t,s){
 const el=$('sub');
 if(!s){el.innerHTML='';lastSub='';return}
 const key=s[3]+s[0];if(key!==lastSub){el.className=s[2];el.innerHTML=s[3].split(' ').map(w=>{const hi=/\*/.test(w);return `<span class="w${hi?' hi':''}">${w.replace(/\*/g,'')}</span>`}).join(' ');lastSub=key}
 const words=[...el.querySelectorAll('.w')], n=words.length, dur=Math.min(s[1]-s[0]-.4, n*.28+.2);
 words.forEach((w,i)=>{const st=s[0]+i*(dur/n), u=(t-st)/.18;
  let sc=u<0?0:u<1?back(u):1, op=u<0?0:1, dx=0, dy=0, rot=0;
  if(s[2]==='shock'){sc=u<0?0:u<1?1+1.2*(1-u):1;dx=Math.sin(t*61+i)*4;dy=Math.cos(t*53+i)*4;rot=Math.sin(t*37+i)*3}
  if(s[2]==='whisper'){sc=1;op=lin(u*.6);dy=(1-lin(u))*8}
  if(s[2]==='happy'){dy=Math.sin(t*8+i*.8)*4}
  const end=(s[1]-t)/.2; if(end<1) op*=lin(end);
  w.style.opacity=op;w.style.transform=`translate(${dx}px,${dy}px) scale(${sc}) rotate(${rot}deg)`;});
}
