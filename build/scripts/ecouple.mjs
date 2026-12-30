// Drift path, with no browser: the wobble taken from the swells. The bass is held on one note with the wobble's rate on Swells, and the loudness of what comes out is searched for each rate.
import fs from 'fs';
const load = path => { const page = fs.readFileSync(path, 'utf8'), i0 = page.indexOf('class Rings{'); return new Function(page.slice(i0, page.indexOf('\n}\n', i0) + 3) + '\nreturn Rings')() };
const Rings = load('/home/claude/drift-path/index.html'), Henke = load('/home/claude/drift-henke/index.html');
const sr = 48000, fb = 1.875, B = 128, Z = [16, 0, 0], cell = () => ({ tn: 1, dc: 0, dm: 0, dn: 1, ct: 21000, st: 0, rp: 0, b12: true, fr: false, sn: false, lv: 1 });
function run(E, secs, sw, rt, k = 0, extra = {}) { const h = new E(sr); h.set({ clock: { at: 0, tref: 0, fb } }); if (sw) h.set({ sw });
  h.set({ p: Object.assign({ on: true, kick: false, klev: 0, kf: 110, kfT: 55, kt: 0, blev: .8, slev: 0, dlev: 1, snl: 1, lo: 110, hi: 660, grit: 0, fs: [110], bs: [55, 68.75, 82.5], listen: 0, nest: true, nall: true, nhold: true, eject: 0, kit: 0, kk: 0, sn: 2, kdraw: 2, bgen: 1, brest: 0, bdec: 2.5, acc: .2, cell: [0, 1, 2, 3, 4, 5].map(cell), bwob: { k, rt, d: 1, h: 2 } }, extra), nrings: [Z, Z, Z, Z], nkrg: Z, nbrg: [16, 4, 0], bcyc: [1] });
  const M = Math.floor(secs * sr / B) * B, L = new Float32Array(M), a = new Float32Array(B), b = new Float32Array(B), c = new Float32Array(B), d = new Float32Array(B); for (let i = 0; i < M; i += B) { h.render(a, b, B, i / sr, c, d); for (let j = 0; j < B; j++)L[i + j] = a[j] + c[j] } return L }
const env = L => { const W = 480, n = Math.floor(L.length / W), e = new Float64Array(n); for (let i = 0; i < n; i++) { let s = 0; for (let j = 0; j < W; j++)s += L[i * W + j] ** 2; e[i] = Math.sqrt(s / W) } return e };   // 10 ms frames
const at = (e, f) => { let re = 0, im = 0, m = 0; for (const v of e) m += v; m /= e.length; for (let i = 0; i < e.length; i++) { const t = i * .01; re += (e[i] - m) * Math.cos(2 * Math.PI * f * t); im += (e[i] - m) * Math.sin(2 * Math.PI * f * t) } return 2 * Math.hypot(re, im) / e.length / m };
const show = (name, L, fs2) => { const e = env(L.subarray(sr)); let mn = 1e9, mx = 0; for (const v of e) { mn = Math.min(mn, v); mx = Math.max(mx, v) } console.log(name.padEnd(58), '| loudness moves', (20 * Math.log10(mx / Math.max(mn, 1e-6))).toFixed(1), 'dB |', fs2.map(([n, f]) => `${n} ${f.toFixed(3)} Hz: ${(100 * at(e, f)).toFixed(0)}%`).join(', '), '| finite', L.every(Number.isFinite)) };
const f1 = fb * 1, f2 = fb * 1.5, f3 = fb * 2, look = [['1 a beat', f1], ['3/2 a beat', f2], ['2 a beat', f3], ['difference 1/2', f2 - f1], ['difference 1', f3 - f1], ['the beat\'s notes (4 a bar)', fb]];
for (const k of [0, 1]) { console.log(k ? '--- Growl' : '--- Sub');
  show('two tones, swelling 1 and 3/2 a beat', run(Rings, 17, [[f1, 0, 0], [f2, 0, 0]], -2, k), look);
  show('two tones, 1 and 2 a beat', run(Rings, 17, [[f1, 0, 0], [f3, 0, 0]], -2, k), look);
  show('three tones, 1, 3/2 and 2 a beat', run(Rings, 17, [[f1, 0, 0], [f2, 0, 0], [f3, 0, 0]], -2, k), look);
  show('one tone, 3/2 a beat', run(Rings, 17, [[f2, 0, 0]], -2, k), look);
  show('a steady tone and one at 1 a beat', run(Rings, 17, [[0, 0, 0], [f1, 0, 0]], -2, k), look);
  show('two tones on the same row (always together)', run(Rings, 17, [[f1, 0, 0], [f1, 0, 0]], -2, k), look);
  show('two tones on the same row, opposite ways (never together)', run(Rings, 17, [[f1, 0, 0], [f1, .5, 0]], -2, k), look);
  show('no tones: each note its own wobble', run(Rings, 17, null, -2, k), look) }
// the other rates are as they were, and so is the page it was made from
for (const rt of [-1, 2, 0]) { const a = run(Rings, 6, [[f1, 0, 0], [f2, 0, 0]], rt), b = run(Henke, 6, null, rt); let d = 0; for (let i = 0; i < a.length; i++)d = Math.max(d, Math.abs(a[i] - b[i])); console.log('rate', rt, ': Drift path against Drift henke, 6 s, differs by', d.toExponential(1)) }
{ const t0 = performance.now(); run(Rings, 20, [[f1, 0, 0], [f2, 0, 0], [f3, 0, 0], [fb / 2, 0, 0], [fb / 4, 0, 0], [3 * fb, 0, 0]], -2, 1); console.log('20 s with six tones on Swells took', Math.round(performance.now() - t0), 'ms') }
