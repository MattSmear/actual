import { b, db, open } from './k8lib.mjs';
const NM = ['kick', 'skin', 'shaker', 'wood', 'snare'];
for (const q of ['', '?pagethread']) { const out = [];
  for (const i of [1, 2, 3, 4]) { const h = await open(q); if (i === 1) out.push(`page loaded in ${h.loadMs} ms`); await h.click('power'); await h.p.waitForTimeout(900); await h.only(i); await h.fader(i, .5); await h.p.waitForTimeout(600); const r = await h.rec(4.3); const s = await h.st();
    out.push(`${NM[i]} alone, ${s.DR[i][1]} of 16, sounds ${JSON.stringify(s.kit8[[0, 1, 4, 2, 3][i]])}: ${r.n} hits, ${db(r.rms)} dB, peak ${r.pk.toFixed(2)}, pitches ${r.hits.slice(0, 9).map(x => x.hz).join(' ')}; errors ${h.errs.join('; ') || 'none'}`); await h.ctx.close() }
  { const h = await open(q); await h.click('power'); await h.p.waitForTimeout(900); await h.only(0); const a = [];
    for (const k of [0, 1, 2]) { await h.click('b-kit'); await h.chip('kitkkc', k); await h.p.waitForTimeout(500); const r = await h.rec(4.3); a.push(`${(await h.chips('kitkkc')).split(' ').find(t => t.endsWith('*'))}: ${r.n} hits, ${db(r.rms)} dB, peak ${r.pk.toFixed(2)}`) } out.push('kick, 4 of 16: ' + a.join('; ') + `; errors ${h.errs.join('; ') || 'none'}`); await h.ctx.close() }
  console.log((q || 'audio thread') + '\n  ' + out.join('\n  ') + '\n') }
await b.close(); process.exit(0);
