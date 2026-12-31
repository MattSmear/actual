// Drift euclid with no browser: (1) the ring's turn as a sum of cosines and sines, against the turn worked out directly; (2) the bass's wobble ring in the engine
import fs from 'fs';
const src = fs.readFileSync(new URL('./euclid.js', import.meta.url), 'utf8');
// 1. the swells' ring
{ const made = []; const ctx = { createPeriodicWave: (re, im, o) => { made.push({ re, im, o }); return made[made.length - 1] } };
  const api = new Function('ctx', 'clamp', 'dots', 'lfoStart', '$', 'setT', src + '\nreturn{set:(k,n)=>{EU={k,n}},euPat,euWave,euMu}')(ctx, (v, a, b) => Math.min(b, Math.max(a, v)), [], () => { }, () => null, () => { });
  const direct = (P, n, th) => { const x = ((th % 1) + 1) % 1 * n, j = Math.round(x) % n; return P[j] ? .5 + .5 * Math.cos(2 * Math.PI * (x - Math.round(x))) : 0 }, pic = P => Array.from(P, v => v ? 'x' : '.').join('');
  let worst = 0; const rows = [];
  for (const [k, n] of [[1, 1], [3, 8], [5, 8], [2, 5], [3, 7], [4, 4], [7, 16], [5, 16], [1, 16], [16, 16], [5, 12], [2, 3]]) { api.set(k, n); const P = api.euPat(k, n); let e = 0, mean = 0;
    for (const th0 of [0, .123, .5 / n, .77]) { const w = api.euWave(th0), M = w.re.length - 1; for (let i = 0; i < 1500; i++) { const t = i / 1500; let y = api.euMu(); for (let m = 1; m <= M; m++)y += w.re[m] * Math.cos(2 * Math.PI * m * t) + w.im[m] * Math.sin(2 * Math.PI * m * t); e = Math.max(e, Math.abs(y - direct(P, n, t + th0))); if (!th0) mean += direct(P, n, t) / 1500 } }
    worst = Math.max(worst, e); rows.push(`${k} of ${n} ${pic(P)} off by ${e.toExponential(1)}, average height ${mean.toFixed(4)} against ${api.euMu().toFixed(4)}`) }
  console.log('1. the ring\'s turn rebuilt from its cosines and sines, begun at four points, against the turn itself (heights run 0 to 1):\n   ' + rows.join('\n   '));
  api.set(4, 4); const w = api.euWave(0); console.log('   4 of 4 is the plain swell four times a turn: only term 4 is there:', Array.from(w.re).map((v, m) => Math.abs(v) > 1e-6 ? m + ':' + v.toFixed(3) : '').filter(x => x).join(' '), '| the wave is made without rescaling:', made[made.length - 1].o.disableNormalization === true, '| worst of all', worst.toExponential(1)) }
// 2. the wobble's ring
const load = path => { const page = fs.readFileSync(path, 'utf8'), i0 = page.indexOf('class Rings{'); return new Function(page.slice(i0, page.indexOf('\n}\n', i0) + 3) + '\nreturn Rings')() };
const NEW = load('/home/claude/drift-euclid/index.html'), OLD = load('/home/claude/drift-path/index.html'), sr = 48000, fb = 1.875, B = 128, st = sr / (4 * fb);
const cell = () => ({ tn: 1, dc: 0, dm: 0, dn: 1, ct: 21000, st: 0, rp: 0, b12: true, fr: false, sn: false, lv: 1 });
function run(E, secs, bw, o = {}) { const h = new E(sr); h.set({ clock: { at: 0, tref: 0, fb } });
  h.set({ p: { on: true, kick: false, klev: 0, kf: 110, kfT: 55, kt: 0, blev: .8, slev: 0, dlev: 0, snl: 1, lo: 110, hi: 660, grit: 0, fs: [110], bs: [55, 68.75, 82.5], listen: 0, nest: true, nall: true, nhold: true, eject: 0, kit: 0, kk: 0, sn: 2, kdraw: 2, bgen: 1, brest: 0, bdec: 2.5, acc: .2, cell: [0, 1, 2, 3, 4, 5].map(cell), bwob: bw }, nrings: [[16, 0, 0], [16, 0, 0], [16, 0, 0], [16, 0, 0]], nkrg: [16, 0, 0], nbrg: o.b || [16, 4, 0], bcyc: [1] });
  const M = Math.floor(secs * sr / B) * B, L = new Float32Array(M), a = new Float32Array(B), b = new Float32Array(B), c = new Float32Array(B), d = new Float32Array(B); for (let i = 0; i < M; i += B) { h.render(a, b, B, i / sr, c, d); for (let k = 0; k < B; k++)L[i + k] = a[k] + c[k] } return L }
const maxd = (x, y, i0, i1) => { let d = 0; for (let i = i0 | 0; i < (i1 | 0); i++)d = Math.max(d, Math.abs(x[i] - y[i])); return d }, whole = (x, y) => maxd(x, y, 0, Math.min(x.length, y.length));
// how open the wobble is in a stretch: the share of the sound that is not the plain low note (what lies above 160 Hz)
const bright = (x, i0, i1) => { let lp = 0, e = 0; const k = 1 - Math.exp(-2 * Math.PI * 160 / sr); for (let i = Math.max(0, (i0 | 0) - 2000); i < (i1 | 0); i++) { lp += k * (x[i] - lp); if (i >= i0) { const hp = x[i] - lp; e += hp * hp } } return Math.sqrt(e / (i1 - i0)) };
{ const W = (rt, e, h = 2) => ({ k: 0, rt, d: .9, h, ...(e ? { e } : {}) });
  for (const rt of [4, 2, 0, -1]) console.log(`2. wobble ${rt > 0 ? rt + ' a beat' : rt ? 'Each note' : 'Mixed'}: with no ring this engine against Drift path's differs by`, whole(run(NEW, 9, W(rt)), run(OLD, 9, W(rt))).toExponential(1), '| with every wobble open (a ring of all ones) against no ring:', whole(run(NEW, 9, W(rt, [1, 1, 1, 1])), run(NEW, 9, W(rt))).toExponential(1));
  // 4 a beat, held notes, ring 3 of 8: which sixteenths open
  const e = [1, 0, 0, 1, 0, 0, 1, 0], plain = run(NEW, 9, W(4)), ring = run(NEW, 9, W(4, e)), open = [], lev = []; for (let s = 16; s < 48; s++) { const b0 = bright(ring, s * st, (s + 1) * st), b1 = bright(plain, s * st, (s + 1) * st); open.push(b0 > .5 * b1 ? 'x' : '.'); lev.push((b0 / b1).toFixed(2)) }
  console.log('   4 a beat, ring x..x..x. : sixteenths that open, bars 2 and 3:', open.join('').replace(/(.{8})/g, '$1 ').trim(), '| openness against no ring, first eight:', lev.slice(0, 8).join(' '));
  const e2 = [1, 0, 1, 1, 0], r2 = run(NEW, 9, W(2, e2)), p2 = run(NEW, 9, W(2)), o2 = []; for (let s = 0; s < 20; s++) { const i0 = (8 + s) * 2 * st, i1 = i0 + 2 * st; o2.push(bright(r2, i0, i1) > .5 * bright(p2, i0, i1) ? 'x' : '.') } console.log('   2 a beat, ring x.xx. : eighths that open, from beat 4 (the ring was at step', 8 % 5, 'there):', o2.join(''));
  // Each note, plucked, a note on every beat (4 of 16), ring 2 of 3: which notes open
  const rn = run(NEW, 14, { k: 0, rt: -1, d: .9, h: 0, e: [1, 0, 1] }), pn = run(NEW, 14, { k: 0, rt: -1, d: .9, h: 0 }), on = []; for (let n = 1; n < 24; n++) { const i0 = n * 4 * st, i1 = i0 + 4 * st; on.push(bright(rn, i0, i1) > .5 * bright(pn, i0, i1) ? 'x' : '.') } console.log('   Each note, ring x.x : notes that open:', on.join(''), '| finite', rn.every(Number.isFinite)) }
