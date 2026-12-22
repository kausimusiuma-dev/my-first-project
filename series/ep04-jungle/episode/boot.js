// Builds the timeline from SHOTS and drives rendering.
let acc=0;
SHOTS.forEach((sh,i)=>{
 if(window.VOICE){sh.d=VOICE.d[i];if(sh.s)sh.s=VOICE.subs[i];}
 if(!sh.d&&sh.s&&Array.isArray(sh.s[0]))sh.d=sh.s[sh.s.length-1][1];
 if(!sh.d){const words=sh.s?sh.s[1].split(' ').length:6;sh.d=clamp(1.3+words*.36,3,5)}
 sh.t0=acc;acc+=sh.d;sh.t1=acc;
 if(sh.s&&!Array.isArray(sh.s[0]))sh.subs=[[sh.t0+.15,sh.t1-.1,sh.s[0],sh.s[1]]];
 else if(sh.s)sh.subs=sh.s.map(([a,b,st,tx])=>[sh.t0+a,sh.t0+b,st,tx]);
 else sh.subs=[];
});
const TOTAL=acc+.8; window.TOTAL=TOTAL;
window.SHOT_TIMES=SHOTS.map((s,i)=>[i,+s.t0.toFixed(2),s.s?(Array.isArray(s.s[0])?s.s[0][3]:s.s[1]):'—']);
const PARTS=SHOTS.map((s,i)=>i>2&&s.P?s.t0:null).filter(x=>x!==null);window.PARTS=PARTS;
function render(t){
 const i=SHOTS.findIndex(s=>t>=s.t0&&t<s.t1); const sh=SHOTS[i<0?SHOTS.length-1:i];
 const u=t-sh.t0, p=lin(u/sh.d);
 $('flash').style.opacity=0; $('fade').style.opacity=Math.max(0,1-t/.35,ease((t-(TOTAL-.8))/.7));
 label('',0); $('title1').style.opacity=0;$('title2').style.opacity=0;$('cardT').style.opacity=0;$('listH').style.opacity=0;$('odo').setAttribute('opacity',0);
 const svs=$('sv').style;svs.transform='';svs.filter='';
 ['fxRain','fxPollen','fxFf','fxLeaves','faceJ'].forEach(id=>$(id).setAttribute('opacity',0));
 sh.f(t,u,p);
 // punch-in at each cut: quick zoom settle + motion blur
 if(i>0&&!sh.noPunch){const k=1-eOut(u/.25);if(k>.01){svs.transformOrigin='50% 50%';svs.transform=`scale(${(1+.055*k).toFixed(4)})`;if(k>.3)svs.filter=`blur(${(k*4).toFixed(2)}px)`}}
 // leaf wipe hides the cut into every new part
 let wk=-1;for(const t0 of PARTS){const k=(t-(t0-.32))/.7;if(k>0&&k<1){wk=k;break}}wipeFx(wk);
 subs(t,sh.subs.find(s=>t>=s[0]&&t<s[1]));
}
window.renderAt=render;
if(!location.search.includes('capture')){const t0=performance.now();(function loop(){render(((performance.now()-t0)/1000)%TOTAL);requestAnimationFrame(loop)})()}
else render(0);
