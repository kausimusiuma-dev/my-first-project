// Usage: node render-short.js '<json {h,tag,ranges:[[t0,t1],..]}>' out.mp4   -> 1080x1920 30fps silent
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{const cfg=JSON.parse(process.argv[2]);const out=process.argv[3];const fps=30;
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 const url='file://'+path.join(__dirname,'index.html')+'?capture&vert&h='+encodeURIComponent(cfg.h)+'&tag='+encodeURIComponent(cfg.tag||'');
 await p.goto(url);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','21','-preset','medium',out],{stdio:['pipe','inherit','inherit']});
 let n=0;for(const [a,z] of cfg.ranges){const N=Math.round((z-a)*fps);for(let i=0;i<N;i++){await p.evaluate(t=>renderAt(t),a+i/fps);
  const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(++n%300==0)console.log('frame',n)}}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out,n)})();
