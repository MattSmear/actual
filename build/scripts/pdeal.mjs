// The deal in Chrome at phone size, on Drift euclid and Drift sample: off, the page is as it was; on, each hit of the ring sounds on one tone (read off each tone's own level), by the hand and the order; saved, kept, drawn, and picked so on String
import { b } from './rmlib.mjs';
const O = 'http://localhost:8790/'; let bad = 0; const fail = m => { bad++; console.log('   FAILS:', m) };
for (const [dir, key] of [['drift-euclid', 'drifteuclid.v1'], ['drift-sample', 'driftsample.v1']]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 734 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block' });
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()) });
  const click = id => p.evaluate(id => document.getElementById(id).click(), id), chip = (g, i) => p.evaluate(([g, i]) => document.querySelectorAll('#' + g + ' button')[i].click(), [g, i]),
    slide = (id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })) }, [id, v]),
    st = () => p.evaluate(k => { dispatchEvent(new Event('pagehide')); return JSON.parse(localStorage.getItem(k)) }, key),
    xy = (c, r) => p.evaluate(([c, r]) => { const R = document.getElementById('pad').getBoundingClientRect(), { NC, NR, TOP, BOTPAD } = __dp.geo(), bot = R.height - BOTPAD; return [R.left + (c + .5) * R.width / NC, R.top + bot - (r + .5) * (bot - TOP) / NR] }, [c, r]),
    tap = async (c, r) => { const [x, y] = await xy(c, r); await p.mouse.move(x, y); await p.mouse.down(); await p.waitForTimeout(60); await p.mouse.up(); await p.waitForTimeout(250) },
    tones = () => p.evaluate(() => __dp.dots().filter(d => !d.k).map(d => ({ id: d.id, c: d.c, r: d.r, tu: d.tu, rate: __dp.amRate(d), f: +__dp.fOf(d).toFixed(1), dq: __dp.dq(d) }))),
    list = () => p.evaluate(() => [...document.querySelectorAll('#tl li')].map(x => x.children[0].textContent.replace(/\s+/g, ' ').trim()).join(' | ')),
    // each tone's own level many times a second; then, for each step of its cycle, its level at the step's top against its own greatest
    hear = secs => p.evaluate(secs => new Promise(res => { const ds = __dp.dots().filter(d => !d.k && d.an && __dp.amRate(d) > 0), out = [], buf = new Float32Array(1024), t0 = performance.now(); const iv = setInterval(() => { const row = [__dp.beat()]; for (const d of ds) { d.an.getFloatTimeDomainData(buf); let m = 0; for (let i = 0; i < 1024; i++)m = Math.max(m, Math.abs(buf[i])); row.push(m) } out.push(row); if (performance.now() - t0 > secs * 1000) { clearInterval(iv); res({ out, info: ds.map(d => ({ id: d.id, rate: __dp.amRate(d), flip: __dp.amFlip(d), dq: __dp.dq(d), tu: d.tu })), eu: __dp.eu() }) } }, 6) }), secs),
    read = got => got.info.map((d, i) => { const L = d.dq ? d.dq.L : got.eu.n, pk = new Float64Array(L), top = Math.max(...got.out.map(r => r[i + 1])); for (const r of got.out) { const x = d.rate * (r[0] - .012 * 1.875) + d.flip, j = Math.round(x); if (Math.abs(x - j) < .18) { const s = ((j % L) + L) % L; pk[s] = Math.max(pk[s], r[i + 1] / top) } } return { id: d.id, L, up: Array.from(pk, v => v > .62 ? 1 : 0), Q: d.dq ? d.dq.Q : null, p: d.dq ? d.dq.p : -1 } });
  await p.goto(O + dir + '/?probe'); await p.waitForTimeout(900); await click('power'); await p.waitForTimeout(1200);
  let T0 = await tones(); console.log(`===== ${dir} | the tones as they start: ${T0.map(d => d.c + ',' + d.r + ' (' + d.rate + ' a beat)').join(' ')}`);
  // three tones on one row, two steps a beat
  const row2 = await p.evaluate(() => { const d = __dp.dots().find(d => !d.k), r0 = d.r, c0 = d.c; let hit = -1; for (let r = 0; r < __dp.geo().NR; r++) { __dp.place(d, c0, r); if (__dp.amRate(d) === 2 && !__dp.amFlip(d)) { hit = r; break } } __dp.place(d, c0, r0); return hit });
  for (const c of [2, 5, 8]) if ((await tones()).length < 3 && !(await tones()).some(d => d.c === c && d.r === row2)) await tap(c, row2);
  await p.evaluate(r => { for (const d of __dp.dots().filter(d => !d.k)) __dp.place(d, d.c, r) }, row2); await p.waitForTimeout(500);
  T0 = await tones(); console.log(`   three on one row: ${T0.map(d => d.f + ' Hz, turn ' + d.tu).join(' | ')} | the deal is off: ${JSON.stringify(await p.evaluate(() => __dp.dl()))}, and no tone holds one: ${T0.every(d => !d.dq)}`); if (T0.length !== 3 || !T0.every(d => !d.dq && d.rate === 2)) fail('setup');
  await click('b-fuzz'); await p.waitForTimeout(200);
  const show = async (label, secs) => { const R = read(await hear(secs)); let okk = true; const L = R[0].L, n = (await p.evaluate(() => __dp.eu())).n, ring = await p.evaluate(() => document.getElementById('eu-pic').textContent);
    for (const t of R) if (!t.Q || t.up.join('') !== t.Q.join('')) okk = false; let one = 0, hits = 0; for (let s = 0; s < L; s++) { const who = R.reduce((a, t) => a + t.up[s], 0); if (ring[s % n] === '\u25cf') { hits++; if (who === 1) one++ } else if (who) okk = false }
    console.log(`   ${label}: cycle ${L} steps | ${R.sort((a, b) => a.p - b.p).map(t => 'hand ' + (t.p + 1) + ' ' + t.up.map(v => v ? 'x' : '.').join('')).join(' | ')} | heard as dealt: ${okk} | ring hits sounding on one tone only: ${one} of ${hits}`); if (!okk || one !== hits) fail(label); return R };
  await chip('dlc', 1); await p.waitForTimeout(700); console.log(`   Dealt round chosen: ${JSON.stringify(await p.evaluate(() => __dp.dl()))} | the list: ${await list()} | drawn: ${await p.evaluate(() => document.querySelectorAll('#dl-pic rect').length)} blocks in ${await p.evaluate(() => document.querySelectorAll('#dl-pic text').length)} rows | Hand shown: ${await p.evaluate(() => !document.getElementById('dl-h').closest('.dl-x').hidden)}`);
  await show('3 of 8, hand 2 steps, swells', 6);
  await slide('eu-k', 5); await p.waitForTimeout(600); await show('5 of 8, hand 2 steps', 10);
  await slide('dl-h', 1); await p.waitForTimeout(600); await show('5 of 8, hand 1 step', 10);
  await slide('dl-h', 4); await p.waitForTimeout(600); await show('5 of 8, hand 4 steps', 10);
  const o0 = await p.evaluate(() => __dp.dlOrd().join(',')); await click('dl-new'); await p.waitForTimeout(600); const o1 = await p.evaluate(() => __dp.dlOrd().join(',')); console.log(`   Deal again: the tones stood ${o0}, now ${o1}`); if (o0 === o1) fail('again'); await show('after Deal again', 10);
  await chip('esmc', 1); await p.waitForTimeout(700); { const R = read(await hear(10)); console.log(`   Strikes: ${R.sort((a, b) => a.p - b.p).map(t => 'hand ' + (t.p + 1) + ' ' + t.up.map(v => v ? 'x' : '.').join('') + ' dealt ' + t.Q.map(v => v ? 'x' : '.').join('')).join(' | ')}`); for (const t of R) for (let s = 0; s < t.L; s++)if (t.Q[s] && !t.up[s]) { fail('strike not heard'); break } }
  await chip('esmc', 0); await p.waitForTimeout(300);
  // saved, and kept over a reload
  const S = await st(); console.log(`   saved: ${JSON.stringify(S.dl)}`); await p.reload(); await p.waitForTimeout(900); await click('power'); await p.waitForTimeout(1200);
  const back = await p.evaluate(() => JSON.stringify(__dp.dl())), T1 = await tones(); console.log(`   after a reload: ${back} | each tone holds a deal: ${T1.map(d => d.dq ? 'hand ' + (d.dq.p + 1) + ' of ' + d.dq.T : 'none').join(', ')}`); if (JSON.stringify(S.dl) !== JSON.stringify(Object.values(JSON.parse(back))) || !T1.every(d => d.dq)) fail('kept');
  // a tone taken to the steady row leaves the deal; a tone on another row takes its hands on its own clock
  await p.evaluate(() => { const d = __dp.dots().filter(d => !d.k)[2]; __dp.place(d, d.c, 0) }); await p.waitForTimeout(500); let T2 = await tones(); console.log(`   one tone taken to the bottom row (${T2[2].rate} a beat): the deal is of ${T2.filter(d => d.dq).map(d => d.dq.T).join(' and ')}, the steady tone holds ${T2[2].dq ? 'one' : 'none'}`); if (T2[2].dq || !T2.slice(0, 2).every(d => d.dq && d.dq.T === 2)) fail('steady');
  await p.evaluate(r => { const d = __dp.dots().filter(d => !d.k)[2]; __dp.place(d, d.c, r + 1) }, row2); await p.waitForTimeout(500); T2 = await tones(); console.log(`   and put on the row above (${T2[2].rate} a beat): the deal is of ${T2.map(d => d.dq ? d.dq.T : 'none').join(', ')}, cycles of ${T2.map(d => d.dq ? d.dq.L : '-').join(', ')} steps`); if (!T2.every(d => d.dq && d.dq.T === 3)) fail('other row');
  await p.evaluate(r => { const d = __dp.dots().filter(d => !d.k)[2]; __dp.place(d, d.c, r) }, row2); await p.waitForTimeout(400);
  // String: each tone is picked on the hits it is dealt
  if (!await p.evaluate(() => document.getElementById('dl-h').getClientRects().length > 0)) { await click('b-fuzz'); await p.waitForTimeout(200) }
  await chip('waves', 5); await p.waitForTimeout(1200); const ask = () => p.evaluate(() => Promise.all(__dp.dots().filter(d => !d.k && d.ks).map(d => new Promise(res => { const ks = d.ks, h = e => { if (e.data && 'picks' in e.data) { ks.port.removeEventListener('message', h); res([__dp.dq(d), e.data.picks, __dp.beat()]) } }; ks.port.addEventListener('message', h); ks.port.start(); ks.port.postMessage({ ask: 1 }) }))));
  const a0 = await ask(); await p.waitForTimeout(8500); const a1 = await ask(), dealt = (x, i) => { let n = 0; for (let j = Math.ceil(2 * a0[i][2]); j <= Math.floor(2 * x[2]); j++)if (x[0].Q[((j % x[0].L) + x[0].L) % x[0].L]) n++; return n };
  console.log(`   String, 8.5 s: ${a1.map((x, i) => 'hand ' + (x[0].p + 1) + ' picked ' + (x[1] - a0[i][1]) + ' times, dealt ' + dealt(x, i) + ' hits').join(' | ')}`);
  for (const [i, x] of a1.entries()) if (Math.abs(x[1] - a0[i][1] - dealt(x, i)) > 1) fail('string picks');
  await chip('waves', 0); await p.waitForTimeout(300);
  // off again: the turns are back
  await chip('dlc', 0); await p.waitForTimeout(600); const T3 = await tones(); console.log(`   Every tone again: tones holding a deal ${T3.filter(d => d.dq).length} | the list: ${await list()}`); if (T3.some(d => d.dq)) fail('off');
  console.log('   errors: ' + (errs.length ? errs.slice(0, 3).join(' ; ') : 'none')); if (errs.length) bad++; await ctx.close() }
console.log(bad ? bad + ' FAIL' : 'all pass'); await b.close();
