// Builds the timeline from SHOTS (script) + VOICE (timing) and renders frame t.
const $=id=>document.getElementById(id);
$('defs').innerHTML=TIMUR_DEFS+`
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a3a"/><stop offset="1" stop-color="#1a1822"/></linearGradient>
<pattern id="paper" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M30 8 q8 10 0 20 q-8 -10 0 -20Z M0 38 q8 10 0 20 M60 38 q-8 10 0 20" fill="#3a3850" opacity=".55"/></pattern>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2618"/><stop offset="1" stop-color="#1c120b"/></linearGradient>
<linearGradient id="nightS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040c22"/><stop offset=".65" stop-color="#16326e"/><stop offset="1" stop-color="#3b6cb4"/></linearGradient>
<linearGradient id="dawnS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3a7a"/><stop offset=".55" stop-color="#c46a8a"/><stop offset="1" stop-color="#ffc27a"/></linearGradient>
<linearGradient id="curtain" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a2430"/><stop offset=".3" stop-color="#7a3440"/><stop offset=".6" stop-color="#4a1c26"/><stop offset="1" stop-color="#6a2a36"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a96a8"/><stop offset=".5" stop-color="#dfe7f2"/><stop offset="1" stop-color="#6a7688"/></linearGradient>
<radialGradient id="candleL" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf73" stop-opacity=".75"/><stop offset=".4" stop-color="#ff8a2a" stop-opacity=".3"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient>
<radialGradient id="coldL" cx=".5" cy=".3" r=".7"><stop offset="0" stop-color="#7fb6ff" stop-opacity=".35"/><stop offset="1" stop-color="#7fb6ff" stop-opacity="0"/></radialGradient>
<radialGradient id="sunL" cx=".6" cy=".8" r=".8"><stop offset="0" stop-color="#ffc27a" stop-opacity=".45"/><stop offset="1" stop-color="#ffc27a" stop-opacity="0"/></radialGradient>
<radialGradient id="cardBg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#1c3470"/><stop offset=".6" stop-color="#0e1a3e"/><stop offset="1" stop-color="#060a1c"/></radialGradient>`;
$('defs').innerHTML+=LAKE_DEFS.replace(/<\/?defs>/g,'')+MOUNT_DEFS.replace(/<\/?defs>/g,'')+LES_DEFS.replace(/<\/?defs>/g,'')+GROZA_DEFS.replace(/<\/?defs>/g,'')+ZHARA_DEFS.replace(/<\/?defs>/g,'');
if(window.VOICE&&VOICE.d.length!==SHOTS.length){console.warn('VOICE mismatch');window.VOICE=null}
let acc=0;
SHOTS.forEach((sh,i)=>{
 sh.o=Function('return '+sh.o)();
 sh.d=window.VOICE?VOICE.d[i]:3.5;
 sh.subs=window.VOICE?VOICE.subs[i]:[[0.2,3.3,sh.s[0][2],sh.s[0][3]]];
 sh.t0=acc;acc+=sh.d;sh.t1=acc;
 sh.subs=sh.subs.map(([a,b,st,tx])=>[sh.t0+a,sh.t0+b,st,tx]);
});
const TOTAL=acc+.8;window.TOTAL=TOTAL;
window.SHOT_TIMES=SHOTS.map(s=>+s.t0.toFixed(3));
const PARTS=SHOTS.filter((s,i)=>i>0&&s.P).map(s=>s.t0);
let lastSub='';
function subs(t,s){
 const el=$('sub');
 if(!s){el.innerHTML='';lastSub='';return}
 const key=s[3]+s[0];if(key!==lastSub){el.className=s[2];el.innerHTML=s[3].split(' ').map(w=>{const hi=/\*/.test(w);return `<span class="w${hi?' hi':''}">${w.replace(/\*/g,'')}</span>`}).join(' ');lastSub=key}
 const words=[...el.querySelectorAll('.w')], n=words.length, dur=Math.min(s[1]-s[0]-.4, n*.28+.2);
 words.forEach((w,i)=>{const st=s[0]+i*(dur/n), u=(t-st)/.18;
  let sc=u<0?0:u<1?back(u):1, op=u<0?0:1, dx=0, dy=0, rot=0;
  if(s[2]==='shock'){sc=u<0?0:u<1?1+1.2*(1-u):1;dx=Math.sin(t*61+i)*3;dy=Math.cos(t*53+i)*3;rot=Math.sin(t*37+i)*2}
  if(s[2]==='whisper'){sc=1;op=lin(u*.6);dy=(1-lin(u))*8}
  if(s[2]==='happy'){dy=Math.sin(t*8+i*.8)*4}
  const end=(s[1]-t)/.2; if(end<1) op*=lin(end);
  w.style.opacity=op;w.style.transform=`translate(${dx}px,${dy}px) scale(${sc}) rotate(${rot}deg)`;});
}
function render(t){
 let i=SHOTS.findIndex(s=>t>=s.t0&&t<s.t1); if(i<0)i=SHOTS.length-1; const sh=SHOTS[i];
 const u=t-sh.t0,p=lin(u/sh.d),o=sh.o;
 // camera: slow push (or given zoom range), alternating drift, punch-in at cut
 const z0=o.zoom?o.zoom[0]:1.0, z1=o.zoom?o.zoom[1]:1.07, dir=i%2?1:-1;
 let z=mix(z0,z1,ease(p)), cx=640+dir*mix(-30,30,p), cy=380;
 const k=i>0?1-eOut(u/.3):0; z*=1+.06*k;
 const svg=(SC[sh.scene]||SC.card)(u,p,o);
 $('cam').setAttribute('transform',`translate(${cx} ${cy}) scale(${z.toFixed(4)}) translate(${-cx} ${-cy})`);
 $('cam').innerHTML=svg;
 $('sv').style.filter=k>.35?`blur(${(k*3).toFixed(2)}px)`:'';
 // chapter banner
 let chap=null;for(let j=i;j>=0;j--)if(SHOTS[j].P){chap=SHOTS[j];break}
 const ca=chap&&chap!==SHOTS[0]?Math.min(lin((t-chap.t0-.3)/.3),lin((chap.t0+2.8-t)/.4)):0;
 $('chap').style.opacity=ca;if(chap){const [a,b]=chap.P.split(':');$('chap').innerHTML=b?`<b>${a}</b> ·${b.toUpperCase()}`:`<b>${a.toUpperCase()}</b>`}
 // frost wipe at chapter starts
 let w=0;for(const t0 of PARTS){const d=Math.abs(t-t0);if(d<.35)w=Math.max(w,1-d/.35)}
 $('wipe').style.opacity=(w*.85).toFixed(3);
 $('fade').style.opacity=Math.max(0,1-t/.35,ease((t-(TOTAL-.8))/.7));
 subs(t,sh.subs.find(s=>t>=s[0]&&t<s[1]));
}
window.renderAt=render;
if(!location.search.includes('capture')){const t0=performance.now()-(+new URLSearchParams(location.search).get('t')||0)*1000;(function loop(){render(((performance.now()-t0)/1000)%TOTAL);requestAnimationFrame(loop)})()}
else render(0);
