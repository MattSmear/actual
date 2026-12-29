// the engine of Drift henke with no browser: levels, tuning, Free, what 8 bits leave behind, speed
import fs from 'fs';
const page = fs.readFileSync('/home/claude/drift-henke/index.html', 'utf8'), i0 = page.indexOf('class Rings{'), i1 = page.indexOf('\n}\n', i0) + 3;
const Rings = new Function(page.slice(i0, i1) + '\nreturn Rings')();
const K8T = new Function(page.match(/const K8T=\[\[.*?\]\];/s)[0] + 'return K8T')();
const K = {}; for (const [n, q, f, b] of K8T) { const u = Buffer.from(b, 'base64'), L = new Float32Array(u.length >> 1); let pk = 0; for (let i = 0; i < L.length; i++) { L[i] = u.readInt16LE(2 * i) / 32768; pk = Math.max(pk, Math.abs(L[i])) } K[n] = { L, R: L, g: 1 / pk, f: q === 0 ? f : 0 } }
const kit = { rate: 44100, rows: [['BD0050'], ['LC50', 'MC50', 'HC50'], ['CL', 'RS'], ['SD5050'], ['CH']].map(r => r.map(n => K[n])) };
const sr = 48000, fb = 1.875, bar = 4 / fb, B = 128, P2 = 21000;
const cell = (o = {}) => ({ tn: 1, dc: 0, dm: 0, dn: 1, ct: P2, st: 0, rp: 0, b12: false, fr: false, sn: false, lv: 1, ...o });
const Z = [16, 0, 0];
export function run(cells, secs, o = {}) { const h = new Rings(sr); h.set({ clock: { at: 0, tref: 0, fb } }); h.set({ kit }); h.set({ p: { on: true, kick: true, klev: .64, kf: 110, kfT: 55, kt: 0, blev: .8, slev: 0, dlev: 1, snl: 3.43, lo: 110, hi: 660, grit: 0, fs: [110, 137.5, 165], bs: [55, 68.75, 82.5], listen: 0, nest: true, nall: true, nhold: true, eject: 0, kit: 1, kk: o.kk ?? 0, sn: 2, kdraw: 2, bgen: 1, brest: 5, bdec: 2.5, acc: .2, cell: cells }, nrings: o.r || [Z, Z, Z, Z], nkrg: o.k || Z, nbrg: o.b || Z, bcyc: [1, 1, 2] });
  const M = Math.floor(secs * sr / B) * B, L = new Float32Array(M), R = new Float32Array(M), a = new Float32Array(B), b = new Float32Array(B), c = new Float32Array(B), d = new Float32Array(B); const t0 = performance.now(); let mv = 0; for (let i = 0; i < M; i += B) { h.render(a, b, B, i / sr, c, d); L.set(a, i); R.set(b, i); mv = Math.max(mv, h.v.length) } return { L, R, ms: performance.now() - t0, mv, h } }
const rms = (x, a = 0, b = x.length) => { let s = 0; for (let i = a; i < b; i++)s += x[i] * x[i]; return Math.sqrt(s / (b - a)) }, db = x => (20 * Math.log10(x + 1e-12)).toFixed(1), fin = r => r.L.every(Number.isFinite) && r.R.every(Number.isFinite);
const hp = (x, fc) => { const c = 1 - Math.exp(-2 * Math.PI * fc / sr); let a = 0, b = 0; return x.map(v => { a += c * (v - a); let y = v - a; b += c * (y - b); return y - b }) };
const six = f => [0, 1, 2, 3, 4, 5].map(f), names = ['kick', 'skin', 'wood', 'snare', 'shaker', 'bass'];
const rowOnly = i => i === 0 ? { k: [16, 4, 0] } : i === 5 ? { b: [16, 4, 0] } : { r: [1, 4, 2, 3].map(q => q === i ? [16, 4, 0] : Z) };
if (process.argv[1].endsWith('ehenke.mjs')) {
  const OPEN = [{ ct: 2087 }, { ct: 5184, dn: 2, dm: .0749, rp: .3 }, { ct: 9200, dn: 2, rp: .6 }, { ct: 6910, dn: 2, dm: .1057 }, { ct: 9200, dn: 2, fr: true, rp: .35 }, { ct: 1643, b12: true }];
  console.log('row: level through no cell | as the page opens | what 8 (bass 12) bits add, under the sound, whole band and above 5 kHz');
  for (let i = 0; i < 6; i++) { const o = rowOnly(i), A = run(null, 2 * bar, o), Bn = run(six(q => cell(OPEN[q])), 2 * bar, o);
    const E8 = run(six(q => cell({ ...OPEN[q], rp: 0, fr: false })), 2 * bar, o), ex = run(six(q => cell({ ...OPEN[q], rp: 0, fr: false, b12: false })), 2 * bar, o);
    // the same with a perfect converter
    const h0 = Rings.prototype.q8, h1 = Rings.prototype.q12; Rings.prototype.q8 = x => x; Rings.prototype.q12 = x => x; const I = run(six(q => cell({ ...OPEN[q], rp: 0, fr: false })), 2 * bar, o); Rings.prototype.q8 = h0; Rings.prototype.q12 = h1;
    const d = E8.L.map((v, k) => v - I.L[k]); console.log(names[i].padEnd(7), db(rms(A.L)), '|', db(rms(Bn.L)), db(rms(Bn.R)), '|', db(rms(d) / rms(I.L)), db(rms(hp(d, 5000)) / rms(I.L)), '| finite', fin(A) && fin(Bn), '| voices', Bn.mv) }
  const f0 = x => { // pitch by autocorrelation
    let best = 0, bl = 0; const n = 6000, s = 4800; for (let l = 40; l < 2000; l++) { let c = 0, e = 0; for (let k = 0; k < n; k++) { c += x[s + k] * x[s + k + l]; e += x[s + k + l] ** 2 } c /= Math.sqrt(e + 1e-9); if (c > best * 1.02) { best = c; bl = l } } return sr / bl };
  for (const i of [0, 1, 2, 3, 4, 5]) console.log('sine,', names[i], [1 / 2, 1, 5 / 4, 3 / 2].map(t => f0(run(six(() => cell({ sn: true, tn: t, ct: 15000 })), .4, rowOnly(i)).L).toFixed(1)).join(' '));
  { const r = run(six(q => cell({ fr: q === 4 })), 2 * bar, rowOnly(4)), g = run(six(() => cell()), 2 * bar, rowOnly(4)), st = bar / 4 * sr, seg = (x, k) => x.L.slice(Math.round(k * st), Math.round(k * st) + 2400), cor = (a, b) => { let c = 0, x = 0, y = 0; for (let k = 0; k < a.length; k++) { c += a[k] * b[k]; x += a[k] ** 2; y += b[k] ** 2 } return (c / Math.sqrt(x * y + 1e-20)).toFixed(3) }; console.log('hats alike, hit 2 with hit 3: Free', cor(seg(r, 1), seg(r, 2)), 'reset', cor(seg(g, 1), seg(g, 2)), '| level', db(rms(r.L)), db(rms(g.L))) }
  for (const [n, c] of [['decay 50 ms', { dc: .05 }], ['damp 10 ms', { dm: .01 }], ['down 16', { dn: 16 }], ['cut 300', { ct: 300 }], ['tune 4', { tn: 4 }], ['tune 1/4', { tn: .25 }], ['start half', { st: .5 }], ['level 0', { lv: 0 }]]) { const r = run(six(() => cell(c)), 2 * bar, { k: [16, 4, 0], b: [16, 4, 0], r: [[16, 3, 0], [16, 8, 0], [16, 5, 0], [16, 2, 4]], kk: 2 }); console.log(n.padEnd(12), 'level', db(rms(r.L)), 'peak', r.L.reduce((m, x) => Math.max(m, Math.abs(x)), 0).toFixed(2), 'finite', fin(r)) }
  { const r = run(six(q => cell({ ct: 9000, fr: q === 4, dn: 1 })), 20, { k: [16, 16, 0], b: [16, 16, 0], r: [[16, 16, 0], [16, 16, 0], [16, 16, 0], [16, 16, 0]], kk: 2 }); console.log('every step of every drum, 20 s of sound in', Math.round(r.ms), 'ms, most voices', r.mv);
    const o = run(null, 20, { k: [16, 16, 0], b: [16, 16, 0], r: [[16, 16, 0], [16, 16, 0], [16, 16, 0], [16, 16, 0]], kk: 2 }); console.log('the same with no cells', Math.round(o.ms), 'ms') }
}
