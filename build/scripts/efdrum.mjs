// A fill's hits, drum by drum: does each drum that is given hits sound them, and how loud against its own? With no browser.
import fs from 'fs';
const page = fs.readFileSync(process.argv[2] || '/home/claude/drift-path/index.html', 'utf8'), i0 = page.indexOf('class Rings{'), Rings = new Function(page.slice(i0, page.indexOf('\n}\n', i0) + 3) + '\nreturn Rings')();
const K8T = new Function(page.match(/const K8T=\[\[.*?\]\];/s)[0] + 'return K8T')(), K = {}; for (const [n, q, f, b] of K8T) { const u = Buffer.from(b, 'base64'), L = new Float32Array(u.length >> 1); let pk = 0; for (let i = 0; i < L.length; i++) { L[i] = u.readInt16LE(2 * i) / 32768; pk = Math.max(pk, Math.abs(L[i])) } K[n] = { L, R: L, g: 1 / pk, f: q === 0 ? f : 0 } }
const kit = { rate: 44100, rows: [['BD0050'], ['MC50'], ['CL'], ['SD5050'], ['CH']].map(r => r.map(n => K[n])) }, sr = 48000, fb = 1.875, B = 128, st = sr / (4 * fb);
const cell = () => ({ tn: 1, dc: 0, dm: 0, dn: 1, ct: 21000, st: 0, rp: 0, b12: true, fr: false, sn: false, lv: 1 }), NAME = ['kick', 'skin', 'wood', 'snare', 'shaker', 'bass'];
function run(secs, o = {}) { const h = new Rings(sr), log = [], z0 = h.hit0; h.hit0 = function (i, vel, ...a) { log.push({ s: this.ns, q: i, vel: +(+vel).toFixed(3) }); return z0.call(this, i, vel, ...a) };
  h.set({ clock: { at: 0, tref: 0, fb } }); h.set({ kit }); h.set({ p: { on: true, kick: true, klev: .64, kf: 110, kfT: 55, kt: 0, blev: .8, slev: 0, dlev: 1, snl: 3.43, lo: 110, hi: 660, grit: 0, fs: [110, 137.5, 165], bs: [55, 68.75, 82.5], listen: 0, nest: true, nall: true, nhold: true, eject: 0, kit: 1, kk: 0, sn: 2, kdraw: 2, bgen: 1, brest: 5, bdec: 2.5, acc: .2, cell: [0, 1, 2, 3, 4, 5].map(cell) }, nrings: o.r, nkrg: o.k, nbrg: o.b, bcyc: [1, 1, 2] }); for (const f of o.f || []) h.set({ fill: JSON.parse(JSON.stringify(f)) });
  const M = Math.floor(secs * sr / B) * B, L = new Float32Array(M), a = new Float32Array(B), b = new Float32Array(B), c = new Float32Array(B), d = new Float32Array(B); for (let i = 0; i < M; i += B) { h.render(a, b, B, i / sr, c, d); for (let k = 0; k < B; k++)L[i + k] = a[k] + c[k] } return { L, log } }
// the rhythm in his picture: kick 4, skin 3, shaker 8, wood 5, snare 2 of 16. Rings are skin, shaker, wood, snare
const k = [16, 4, 0], bq = [16, 11, 0], r = [[16, 3, 0], [16, 8, 0], [16, 5, 0], [16, 2, 0]], ON = [1, 1, 1, 1, 1, 1];
const rms = (x, i0, i1) => { let s = 0; for (let i = i0 | 0; i < i1; i++)s += x[i] * x[i]; return 10 * Math.log10(s / (i1 - i0) + 1e-12) };
const base = run(9, { k, b: bq, r }), own = q => base.log.filter(e => e.q === q && e.s >= 16 && e.s < 32), i16 = 16 * st, i24 = 24 * st;
console.log('own hits in a bar, [step: level]:', [1, 2, 3, 4].map(q => NAME[q] + ' ' + own(q).map(e => `${e.s - 16}:${e.vel}`).join(' ')).join(' | '));
for (const q of [1, 2, 3, 4]) { const F = { from: 16, to: 24, rows: { [q]: [2, 2, 2, 2, 2, 2, 2, 3] }, on: ON, g: 0 }, m = run(9, { k, b: bq, r, f: [F] }), d = m.L.map((v, i) => v - base.L[i]);
  const hits = m.log.filter(e => e.q === q && e.s >= 16 && e.s < 24), mine = new Set(own(q).map(e => e.s));
  console.log(`${NAME[q]} given a hit on every step of a two-beat fill: it sounds on steps`, hits.map(e => `${e.s - 16}${mine.has(e.s) ? '(own)' : ''}:${e.vel}`).join(' '), '| what the fill adds is', (rms(d, i16, i24) - rms(base.L, i16, i24)).toFixed(1), 'dB against all the drums') }
