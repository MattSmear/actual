import { b, db, open, BASE } from './k8lib.mjs';
const NM = ['kick', 'skin', 'shaker', 'wood', 'snare'];
for (const [name, base] of [['made-up drums (the copy before)', 'http://localhost:8790/old/synth/'], ['808', BASE]]) { const out = [];
  for (const i of [1, 2, 3, 4]) { const h = await open('', null, { width: 390, height: 734 }, base); await h.click('power'); await h.p.waitForTimeout(900); await h.only(i); await h.fader(i, .25); await h.p.waitForTimeout(600); const r = await h.rec(4.3); const pkm = r.hits.length ? r.hits.map(x => x.pk).sort((a, b) => a - b)[Math.floor(r.hits.length / 2)] : 0; out.push(`${NM[i]} ${db(r.rms)} dB, peak ${r.pk.toFixed(2)}, a usual hit ${pkm.toFixed(2)}`); await h.ctx.close() }
  console.log(`${name}, each drum alone at 4 of 16: ${out.join('; ')}`) }
await b.close(); process.exit(0);
