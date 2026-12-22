const {chromium}=require('playwright');const {execSync}=require('child_process');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file://'+__dirname+'/scene.html?cover');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:__dirname+'/cover.png'});
await p.goto('file://'+__dirname+'/scene.html');await p.evaluate(()=>document.fonts.ready);
const D=process.argv[2];fs.mkdirSync(D,{recursive:true});
for(let i=0;i<240;i++){await p.evaluate(t=>renderAt(t),i/30);await p.screenshot({path:`${D}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});}
await b.close();
execSync(`ffmpeg -y -v error -framerate 30 -i ${D}/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 ${__dirname}/motion-test.mp4`);})();
