// node r3d.js <html> <spec.json> preview <outdir> t1,t2,...  |  seg <out.mp4> <fps> <i0> <i1>
const { chromium } = require('playwright'); const fs=require('fs'),path=require('path'),{spawn}=require('child_process');
(async()=>{const [html,specPath,mode]=process.argv.slice(2);const SPEC=fs.readFileSync(specPath,'utf8');const sp=JSON.parse(SPEC);
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:sp.W,height:sp.H},deviceScaleFactor:1});await p.addInitScript(`window.SPEC=${SPEC};`);
 p.on('pageerror',e=>{console.error('PAGEERROR',e.message);process.exitCode=2;});
 p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text());});
 await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>window.READY,null,{timeout:60000});
 if(mode==='preview'){const out=process.argv[5],ts=process.argv[6].split(',').map(Number);fs.mkdirSync(out,{recursive:true});
  for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(out,`f_${t.toFixed(2).padStart(6,'0')}.jpg`),type:'jpeg',quality:85});}}
 else{const out=process.argv[5],fps=+process.argv[6],i0=+process.argv[7],i1=+process.argv[8];
  const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','2','-r',String(fps),out],{stdio:['pipe','inherit','inherit']});
  const done=new Promise(r=>ff.on('close',r));const t0=Date.now();
  for(let i=i0;i<i1;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));
   if((i-i0)%300===299)console.error(`${out} ${i-i0+1}/${i1-i0} ${((i-i0+1)/((Date.now()-t0)/1000)).toFixed(1)} fps`);}
  ff.stdin.end();const code=await done;if(code){console.error('ffmpeg exit',code);process.exitCode=3;}}
 await b.close();})();
