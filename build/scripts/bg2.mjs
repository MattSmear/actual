import { b, db, open } from './k8lib.mjs';
for (const q of ['', '?pagethread']) { const h = await open(q); await h.click('power'); await h.p.waitForTimeout(800); for (const id of ['tones-lvl', 'k-lvl', 'd-lvl']) await h.slide(id, 0); if (await h.p.evaluate(() => document.getElementById('rev').checked)) await h.click('rev'); await h.p.waitForTimeout(1500); const out = [];
  let r = await h.rec(3); out.push(`bass playing ${db(r.rms)} dB`);
  await h.slide('b-lvl', 0); await h.p.waitForTimeout(400); r = await h.rec(2); out.push(`0.4 s after Bass is turned right down ${db(r.rms)} dB`);
  await h.slide('b-lvl', 500); await h.p.waitForTimeout(1500); await h.fader(5, 0); await h.p.waitForTimeout(1200); r = await h.rec(1); const a = r.rms; await h.p.waitForTimeout(2500); r = await h.rec(1); out.push(`bass fader pulled to no hits: after about 1.2 s ${db(a)} dB, after about 5.5 s ${db(r.rms)} dB`);
  console.log((q || 'audio thread') + ': ' + out.join('; ') + `; errors: ${h.errs.join('; ') || 'none'}`); await h.ctx.close() }
await b.close(); process.exit(0);
