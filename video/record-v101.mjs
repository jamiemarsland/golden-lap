// Footage of the game at v101 for the five rewritten film panels: the three levels, the game on a phone alone, dusk, the gantry
// and the replay. These need the page's own text (tiles, TV graphics), so the whole page is filmed, without sound.
// Needs the local preview server on port 8765. Writes raw/v101/<name>.mp4.   node record-v101.mjs [name ...]
import { chromium } from '/Users/jamesmarsland/.npm/_npx/e41f203b7505f1fb/node_modules/playwright-core/index.mjs';
import fs from 'fs'; import { execFileSync } from 'child_process';
const OUT = decodeURIComponent(new URL('./raw/v101/', import.meta.url).pathname), only = process.argv.slice(2);
const b = await chromium.launch({ channel: 'chrome', args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const wait = (p, ms) => p.waitForTimeout(ms);
async function clip(name, vp, url, run, vf) {
  if (only.length && !only.includes(name)) return;
  const ctx = await b.newContext({ viewport: vp, recordVideo: { dir: OUT + 'tmp', size: vp } });
  await ctx.addInitScript(() => { try { localStorage.setItem('goldenlap.name', 'JAMIE M'); } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  const t0 = Date.now(); await p.goto('http://localhost:8765/' + url, { waitUntil: 'load' }); await p.waitForFunction(() => window.G); await wait(p, 2500);
  const cut = await run(p, () => (Date.now() - t0) / 1000);      // run returns [start, length] in seconds of the recording to keep
  const v = p.video(); await ctx.close(); const src = await v.path();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', String(cut[0]), '-t', String(cut[1]), '-i', src, '-vf', vf || 'fps=30', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-g', '30', '-pix_fmt', 'yuv420p', OUT + name + '.mp4']);
  fs.rmSync(OUT + 'tmp', { recursive: true, force: true }); console.log(name, cut[1] + 's', JSON.stringify(errs.slice(0, 3)));
}
const HD = { width: 1920, height: 1080 };
const drive = env => { document.getElementById('start').style.display = 'none'; G.applyEnv(env); G.toGrid(); G.auto = true; };
// the three levels on the start screen, lit in turn
await clip('levels', HD, '', async (p, now) => { await p.click('#usekeys'); await wait(p, 800); const s = now();
  for (const id of ['#modeB', '#modeP', '#modeF', '#modeB', '#modeP', '#modeF']) { await p.click(id); await wait(p, 1500); } return [s, 9]; });
// dusk: the sunset, the lamps and the red lights; then rainy dusk
await clip('dusk', HD, '', async (p, now) => { await p.click('#usekeys'); await p.evaluate(drive, 'dusk'); await wait(p, 4500); const s = now(); await wait(p, 24000); return [s, 24]; });
await clip('raindusk', HD, '', async (p, now) => { await p.click('#usekeys'); await p.evaluate(drive, 'raindusk'); await wait(p, 5500); const s = now(); await wait(p, 16000); return [s, 16]; });
// the start/finish gantry, from the grid
await clip('gantry', HD, '', async (p, now) => { await p.click('#usekeys'); await p.evaluate(drive, 'dry'); await wait(p, 1500); const s = now(); await wait(p, 9000); return [s, 9]; });
// the game on a phone alone, filmed at phone size and set on a dark ground
await clip('phone', { width: 960, height: 444 }, '?mob=1', async (p, now) => { await p.evaluate(drive, 'dry'); await wait(p, 4500); const s = now(); await wait(p, 16000); return [s, 16]; },
  'fps=30,scale=1560:-2:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x0b0705');
// the replay from the driver's seat: a lap driven by the autopilot, sampled as the game samples a driven lap, then played back
await clip('replay', HD, '', async (p, now) => { await p.click('#usekeys');
  await p.evaluate(() => { document.getElementById('start').style.display = 'none'; G.applyEnv('dry'); G.toGrid(); G.auto = true; const S = [], c = G.car, cl = v => Math.max(0, Math.min(1, v)); let k = 0, sp = [];
    while (G.mode !== 'done' && k < 12000) { G.frame(1 / 60); k++; if (G.lap.t != null && k % 3 === 0 && G.mode !== 'done') S.push([+G.lap.t.toFixed(3), c.x, c.z, c.h, c.yS, G.progress(), c.lat, c.steer, cl(c.thr), cl(c.brk), c.vx, c.slip || 0]); }
    S.push([G.lap.last, c.x, c.z, c.h, c.yS, G.N]); G.lastRec = S; const T = G.lap.last; G.lastLap = { cum: [T * 0.3, T * 0.62, T], cls: ['', '', ''], tag: 'keys · champion' }; G.startReplay(); });
  await wait(p, 3000); const s = now(); await wait(p, 26000); return [s, 26]; });
await b.close();
