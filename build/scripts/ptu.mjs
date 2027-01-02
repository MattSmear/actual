// Drift euclid and Drift euclid yoked in Chrome at phone size: each tone's turn is its own, kept when a tone is taken away, given on to a new tone, saved, and kept by a scene
import { b } from './rmlib.mjs';
const O = 'http://localhost:8790/';
for (const [dir, key] of [['drift-euclid', 'drifteuclid.v1'], ['drift-euclid-yoked', 'drifteuclidyoked.v1']]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 734 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block' });
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()) });
  const st = () => p.evaluate(k => { dispatchEvent(new Event('pagehide')); return JSON.parse(localStorage.getItem(k)) }, key),
    tus = () => p.evaluate(() => __dp.dots().filter(d => !d.k).map(d => d.c + ',' + d.r + ':' + d.tu).join(' ')),
    xy = (c, r) => p.evaluate(([c, r]) => { const R = document.getElementById('pad').getBoundingClientRect(), { NC, NR, TOP, BOTPAD } = __dp.geo(), bot = R.height - BOTPAD; return [R.left + (c + .5) * R.width / NC, R.top + bot - (r + .5) * (bot - TOP) / NR] }, [c, r]),
    tap = async (c, r) => { const [x, y] = await xy(c, r); await p.mouse.move(x, y); await p.mouse.down(); await p.waitForTimeout(60); await p.mouse.up(); await p.waitForTimeout(200) };
  await p.goto(O + dir + '/?probe'); await p.waitForTimeout(900); await p.evaluate(() => document.getElementById('power').click()); await p.waitForTimeout(1200);
  console.log('=====', dir, '| the tones as they start (column,row:turn):', await tus());
  { const [x, y] = await xy(8, 2); await p.mouse.move(x, y); await p.mouse.down(); await p.waitForTimeout(800); await p.mouse.up(); await p.waitForTimeout(250) } console.log('the second tone held away:', await tus());
  await tap(2, 5); console.log('a tone put down:', await tus());
  const S = await st(); console.log('saved turns:', JSON.stringify(S.dots.map(d => d.tu)));
  await p.reload(); await p.waitForTimeout(900); console.log('after a reload, before sound is on:', await tus()); await p.evaluate(() => document.getElementById('power').click()); await p.waitForTimeout(900); console.log('and with sound on:', await tus());
  // a save from before turns were kept: the tones take 1, 2, 3 in their order
  await p.evaluate(k => { const s = JSON.parse(localStorage.getItem(k)); for (const d of s.dots) delete d.tu; for (const q of s.PL || []) if (q && q.dots) for (const d of q.dots) delete d.tu; window.__old = JSON.stringify(s) }, key);
  const old = await p.evaluate(() => window.__old);
  await p.evaluate(([k, v]) => { window.onpagehide = null; localStorage.setItem(k, v) }, [key, old]); await p.evaluate(([k, v]) => { addEventListener('pagehide', () => localStorage.setItem(k, v), true) }, [key, old]);
  await p.reload(); await p.waitForTimeout(900); await p.evaluate(() => document.getElementById('power').click()); await p.waitForTimeout(900); console.log('a save with no turns in it:', await tus(), '| the list:', (await p.evaluate(() => [...document.querySelectorAll('#tl li')].map(x => x.children[0].textContent.replace(/\s+/g, ' ').trim()))).join(' | '));
  console.log('errors', JSON.stringify(errs)); await ctx.close();
}
await b.close();
