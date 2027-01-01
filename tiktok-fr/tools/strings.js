// Usage: node strings.js <episodeDir>  -> prints Cyrillic strings still on screen (not in FR dictionary), per shot
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+path.join(process.argv[2],'index.html')+'?capture');await p.waitForTimeout(400);
const r=await p.evaluate(()=>{const miss=new Set();for(const sh of SHOTS){for(const u of [.15,.5,1,1.6,2.5,3.5,5]){const s=(SC[sh.scene]||SC.card)(u,Math.min(1,u/4),sh.o);(s.match(/>([^<>]*[А-Яа-яЁё][^<>]*)</g)||[]).forEach(x=>miss.add(x.slice(1,-1).trim()))}}return [...miss]});
console.log(JSON.stringify(r,null,0));await b.close()})();
