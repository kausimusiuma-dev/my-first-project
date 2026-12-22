const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.resolve(__dirname,'../episode/index.html')+'?capture');
const r=await p.evaluate(()=>SHOTS.map((s,i)=>({i,P:s.P||null,v:s.v||null,subs:s.s?(Array.isArray(s.s[0])?s.s.map(x=>[x[0],x[1],x[2],x[3]]):[[null,null,s.s[0],s.s[1]]]):[]})));
require('fs').writeFileSync(__dirname+'/shots.json',JSON.stringify(r));console.log(r.length);await b.close()})();
