// Renders index.html frame by frame into a 1920x1080 MP4, split across N parallel workers.
// Usage: node render.js [fps] [outfile] [workers]
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const path = require('path'), fs = require('fs');
(async () => {
  const fps = +(process.argv[2] || 30), out = process.argv[3] || path.join(__dirname, 'episode.mp4'), NW = +(process.argv[4] || 3);
  const browser = await chromium.launch();
  const probe = await browser.newPage(); await probe.goto('file://' + path.join(__dirname, 'index.html') + '?capture');
  const total = await probe.evaluate(() => window.TOTAL); await probe.close();
  const frames = Math.round(total * fps), per = Math.ceil(frames / NW), parts = [];
  console.log('total', total, 'frames', frames);
  await Promise.all(Array.from({ length: NW }, async (_, w) => {
    const a = w * per, b = Math.min(frames, a + per), seg = out + `.part${w}.mp4`; parts.push(seg);
    const page = await browser.newPage({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(__dirname, 'index.html') + '?capture');
    await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(300);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'veryfast', seg], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = a; f < b; f++) {
      await page.evaluate(t => window.renderAt(t), f / fps);
      const buf = await page.screenshot({ type: 'jpeg', quality: 90 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if ((f - a) % 300 === 0) console.log(`w${w} ${f - a}/${b - a}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }));
  await browser.close();
  parts.sort(); fs.writeFileSync(out + '.txt', parts.map(p => `file '${p}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', '-movflags', '+faststart', out]);
  parts.forEach(p => fs.unlinkSync(p)); fs.unlinkSync(out + '.txt');
  console.log('done:', out);
})();
