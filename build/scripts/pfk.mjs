// The six numbers of the fill's making, in Chrome at phone size, on all five pages: the sliders are at the foot of the Beat window, read their start values, change the fill the engine is sent, are saved and come back, and As they began puts them back
import { b } from './rmlib.mjs';
const O = 'http://localhost:8790/'; let bad = 0;
for (const [pg, key] of [['drift-henke', 'drifthenke.v1'], ['drift-path', 'driftpath.v1'], ['drift-euclid', 'drifteuclid.v1'], ['drift-euclid-yoked', 'drifteuclidyoked.v1'], ['drift-sample', 'driftsample.v1']]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 734 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block' });
  await ctx.addInitScript(() => { window.__fl = []; const pm = MessagePort.prototype.postMessage; MessagePort.prototype.postMessage = function (m, ...a) { try { if (m && m.fill) window.__fl.push({ rs: m.fill.rs, rm: m.fill.rm, ld: m.fill.ld, g: m.fill.g ? m.fill.g.k + '/' + m.fill.g.a : 0, n: Object.values(m.fill.rows).reduce((s, r) => s + r.filter(x => x).length, 0) }) } catch (e) { } return pm.call(this, m, ...a) } });
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()) });
  const click = id => p.evaluate(id => document.getElementById(id).click(), id), chip = (g, i) => p.evaluate(([g, i]) => document.querySelectorAll('#' + g + ' button')[i].click(), [g, i]),
    set = (id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })) }, [id, v]),
    outs = () => p.evaluate(() => ['ts', 'hd', 'gh', 'rs', 'rm', 'ld'].map(k => k + ' ' + document.getElementById('fl-' + k).value + ' "' + document.getElementById('fl-' + k + '-o').textContent + '"').join(' | ')),
    st = () => p.evaluate(k => { dispatchEvent(new Event('pagehide')); const s = JSON.parse(localStorage.getItem(k)), f = s.FL || {}; return [f.ts, f.hd, f.gh, f.rs, f.rm, f.ld].join(',') }, key), last = () => p.evaluate(() => JSON.stringify(window.__fl[window.__fl.length - 1] || null));
  const open = async () => { if (!await p.evaluate(() => document.getElementById('fl-ts').getClientRects().length > 0)) { await click('b-beat'); await p.waitForTimeout(250) } };
  await p.goto(O + pg + '/'); await p.waitForTimeout(900); await click('power'); await p.waitForTimeout(1200); await open();
  const where = await p.evaluate(() => { const w = document.getElementById('w-beat'), kids = [...w.children], i = kids.findIndex(e => e.querySelector && e.querySelector('#fl-ts')), last = kids.length - 1, d = document.getElementById('fl-def'), wr = w.getBoundingClientRect(); w.scrollTop = w.scrollHeight; const r = document.getElementById('fl-ld').getBoundingClientRect(); return `block ${i} of ${last}, ${kids.slice(i).map(e => e.tagName + (e.id ? '#' + e.id : '')).join(' ')}; scrolled to the foot, Landing is ${r.top >= wr.top && r.bottom <= wr.bottom ? 'in view' : 'NOT in view'}; window ${Math.round(w.scrollWidth - w.clientWidth)} px wider than it shows` });
  console.log(`${pg}\n   where: ${where}\n   begins: ${await outs()}\n   saved: ${await st()}`);
  // a fill with gravity on the hits, thrown as it begins, then with the three engine numbers changed
  await chip('flgkc', 1); await p.waitForTimeout(100); await click('fl-go'); await p.waitForTimeout(2600); const f0 = await last();
  await set('fl-ts', 1000); await set('fl-hd', 1); await set('fl-gh', 0); await set('fl-rs', 300); await set('fl-rm', 0); await set('fl-ld', 1500); await p.waitForTimeout(100);
  await click('fl-go'); await p.waitForTimeout(2600); const f1 = await last(), s1 = await st();
  console.log(`   a fill sent as the numbers begin: ${f0}\n   with them changed (${await outs()}): ${f1}\n   saved: ${s1}`);
  if (!/"rs":0.65,"rm":0.03,"ld":1.2/.test(f0) || !/"rs":0.3,"rm":0,"ld":1.5/.test(f1) || s1 !== '1,1,0,0.3,0,1.5') { bad++; console.log('   FAILS: sent or saved') }
  await p.reload(); await p.waitForTimeout(900); await open(); const back = await outs(); console.log(`   after a reload: ${back}`); if (!/ts 1000 .*hd 1 .*gh 0 .*rs 300 .*rm 0 .*ld 1500/.test(back)) { bad++; console.log('   FAILS: not kept') }
  await click('fl-def'); await p.waitForTimeout(100); const def = await outs(), s2 = await st(); console.log(`   As they began: ${def} | saved ${s2}`); if (s2 !== '0.45,4,0.35,0.65,30,1.2') { bad++; console.log('   FAILS: reset') }
  console.log('   errors: ' + (errs.length ? errs.slice(0, 3).join(' ; ') : 'none')); if (errs.length) bad++; await ctx.close() }
console.log(bad ? bad + ' FAIL' : 'all pass'); await b.close();
