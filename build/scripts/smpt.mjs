// The sample as the tones' wave, offline: smpScan and smpCycle from smp.js against made-up voices whose overtones are known
import fs from 'fs';
const src = fs.readFileSync(new URL('./smp.js', import.meta.url), 'utf8'), pure = src.slice(src.indexOf('/*smp-pure*/'), src.indexOf('/*smp-pure-end*/'));
const { smpScan, smpCycle } = new Function(pure + ';return{smpScan,smpCycle}')();
let seed = 7; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
// a vowel: overtones of f0 whose strengths follow three resonances, each with a set phase; a soft start and end
const amps = (f0, F, top = 8000) => { const a = [0]; for (let h = 1; h * f0 < top; h++) { let v = 0; for (const [fc, bw, g] of F) v += g / Math.sqrt(1 + ((h * f0 - fc) / bw) ** 2); a.push(v / Math.sqrt(h)) } return a };
const vowel = (sr, secs, f0, F, glide = 0) => { const n = Math.round(sr * secs), x = new Float32Array(n), A = amps(f0, F), ph = A.map(() => 2 * Math.PI * rnd()); let th = 0;
  for (let i = 0; i < n; i++) { const f = f0 * (1 + glide * (i / n - .5)); th += 2 * Math.PI * f / sr; let s = 0; for (let h = 1; h < A.length; h++)s += A[h] * Math.sin(h * th + ph[h]); const env = Math.min(1, i / (.02 * sr), (n - 1 - i) / (.04 * sr)); x[i] = s * env } let pk = 0; for (const v of x) pk = Math.max(pk, Math.abs(v)); for (let i = 0; i < n; i++)x[i] *= .7 / pk; return { x, A } };
const AH = [[700, 90, 1], [1200, 110, .6], [2600, 160, .3]], EE = [[300, 70, 1], [2300, 130, .5], [3000, 170, .3]], OH = [[450, 80, 1], [800, 100, .7], [2500, 160, .15]];
const cat = (...p) => { const n = p.reduce((s, a) => s + a.length, 0), o = new Float32Array(n); let k = 0; for (const a of p) { o.set(a, k); k += a.length } return o }, sil = (sr, s) => new Float32Array(Math.round(sr * s)), noise = (sr, s, g = .3) => { const o = new Float32Array(Math.round(sr * s)); let lp = 0; for (let i = 0; i < o.length; i++) { const w = rnd() * 2 - 1; lp += .3 * (w - lp); o[i] = g * (w - lp) } return o };
const mags = c => { const m = [0]; for (let h = 1; h <= c.H; h++)m.push(Math.hypot(c.re[h], c.im[h])); return m }, rms = c => Math.sqrt(mags(c).reduce((s, v) => s + v * v / 2, 0));
const worst = (got, want, H) => { const g1 = Math.max(...got.slice(1, H + 1)), w1 = Math.max(...want.slice(1, H + 1)); let e = 0; for (let h = 1; h <= H; h++)e = Math.max(e, Math.abs(got[h] / g1 - want[h] / w1)); return e };
let bad = 0; const ok = (c, msg) => { if (!c) { bad++; console.log('   FAILS:', msg) } };

console.log('1. one held vowel: is its cycle found, and are the overtones of the cut cycle the ones it was made with?');
for (const [sr, f0, F, nm] of [[48000, 117.3, AH, 'ah'], [44100, 142.7, EE, 'ee'], [48000, 233.1, AH, 'ah, sung high'], [44100, 86.4, OH, 'oh, low'], [48000, 101.9, [[204, 40, 1], [900, 100, .3], [2500, 150, .1]], 'second overtone far the strongest']]) {
  const { x, A } = vowel(sr, 1, f0, F), T = smpScan(x, x, sr), mid = T.fr[T.fr.length >> 1], c = smpCycle(x, x, sr, mid, T.voiced), H = Math.min(c.H, A.length - 1), e = worst(mags(c), A, H);
  const offs = T.fr.map(f => Math.abs(smpCycle(x, x, sr, f, true).P / (sr / f0) - 1)), wo = Math.max(...offs);
  console.log(`   ${nm}, ${f0} Hz at ${sr}: ${T.fr.length} places, pitch found ${T.voiced} | cycle ${c.P.toFixed(2)} values against ${(sr / f0).toFixed(2)} (worst place off by ${(100 * wo).toFixed(2)}%) | ${c.K} cycles laid over, ${c.H} overtones kept | overtones off by at most ${(100 * e).toFixed(1)}% of the strongest | strength ${rms(c).toFixed(3)}, lowest overtone starts from zero: ${Math.abs(c.re[1]) < 1e-6 * Math.abs(c.im[1]) + 1e-9 && c.im[1] > 0}`);
  ok(T.voiced && wo < .004 && e < .04 && Math.abs(rms(c) - .26) < .08, nm) }

console.log('2. a voice whose pitch slides by a tenth through the vowel');
{ const sr = 48000, { x, A } = vowel(sr, 1.2, 130, AH, .1), T = smpScan(x, x, sr), c = smpCycle(x, x, sr, T.fr[T.fr.length >> 1], true), e = worst(mags(c), A, Math.min(c.H, 40));
  console.log(`   ${T.fr.length} places | first 40 overtones off by at most ${(100 * e).toFixed(1)}% of the strongest | cycle from ${smpCycle(x, x, sr, T.fr[0], true).P.toFixed(1)} to ${smpCycle(x, x, sr, T.fr[T.fr.length - 1], true).P.toFixed(1)} values`); ok(e < .08, 'sliding pitch') }

console.log('2b. a rougher voice: each cycle a little longer or shorter than the last by chance (1%), with breath under it 25 dB down');
{ const sr = 48000, f0 = 124, A = amps(f0, AH), ph = A.map(() => 2 * Math.PI * rnd()), n = sr, x = new Float32Array(n); let th = 0, f = f0, last = 0;
  for (let i = 0; i < n; i++) { th += 2 * Math.PI * f / sr; if (Math.floor(th / (2 * Math.PI)) !== last) { last = Math.floor(th / (2 * Math.PI)); f = f0 * (1 + .01 * (rnd() * 2 - 1)) } let s = 0; for (let h = 1; h < A.length; h++)s += A[h] * Math.sin(h * th + ph[h]); x[i] = s }
  let pk = 0, e = 0; for (const v of x) { pk = Math.max(pk, Math.abs(v)); e += v * v } const r0 = Math.sqrt(e / n), nz = noise(sr, 1, 1); let en = 0; for (const v of nz) en += v * v; const gn = r0 / Math.sqrt(en / n) * Math.pow(10, -25 / 20); for (let i = 0; i < n; i++)x[i] = (x[i] + gn * nz[i]) * .7 / pk;
  const T = smpScan(x, x, sr), errs = T.fr.map(fr => worst(mags(smpCycle(x, x, sr, fr, true)), A, 40)).sort((a, b) => a - b);
  console.log(`   ${T.fr.length} places, pitch found ${T.voiced} | first 40 overtones off by at most, over the places: middle one ${(100 * errs[errs.length >> 1]).toFixed(1)}%, worst ${(100 * errs[errs.length - 1]).toFixed(1)}% of the strongest`); ok(T.voiced && errs[errs.length >> 1] < .06, 'rough voice') }

console.log('3. three syllables with gaps and a hiss between two of them: the places are in the vowels only');
{ const sr = 48000, a = vowel(sr, .5, 118, AH).x, b = vowel(sr, .45, 142, EE).x, c = vowel(sr, .6, 101, OH).x, x = cat(sil(sr, .2), a, sil(sr, .15), b, noise(sr, .25), sil(sr, .1), c, sil(sr, .2)), T = smpScan(x, x, sr);
  const seg = [[.2, .7, 'ah'], [.85, 1.3, 'ee'], [1.3, 1.55, 'hiss'], [1.65, 2.25, 'oh']], cnt = {}; let out = 0; for (const f of T.fr) { const t = f.p / sr, s = seg.find(q => t >= q[0] - .03 && t < q[1]); if (s) cnt[s[2]] = (cnt[s[2]] || 0) + 1; else out++ }
  console.log(`   ${T.fr.length} places: ${JSON.stringify(cnt)}, elsewhere ${out} | pitch of the first and last place: ${(sr / smpCycle(x, x, sr, T.fr[0], true).P).toFixed(1)} and ${(sr / smpCycle(x, x, sr, T.fr[T.fr.length - 1], true).P).toFixed(1)} Hz`); ok(!cnt.hiss && !out && cnt.ah > 5 && cnt.ee > 5 && cnt.oh > 5, 'places') }

console.log('4. a sound with no pitch anywhere (bursts of noise): the loudest places, a set cycle, and still a finite wave');
{ const sr = 44100, x = cat(noise(sr, .08, .8), sil(sr, .3), noise(sr, .05, .5), sil(sr, .4), noise(sr, .1, .7), sil(sr, .2)), T = smpScan(x, x, sr), c = T.fr.length ? smpCycle(x, x, sr, T.fr[0], T.voiced) : null;
  console.log(`   pitch found ${T.voiced} | ${T.fr.length} places | cycle ${c ? c.P : '-'} values | strength ${c ? rms(c).toFixed(3) : '-'} | every value finite: ${c ? [...c.re, ...c.im].every(Number.isFinite) : '-'}`); ok(!T.voiced && T.fr.length > 0 && c && [...c.re, ...c.im].every(Number.isFinite), 'no pitch') }

console.log('5. silence, and a sound too short: no places, and nothing thrown');
{ const a = smpScan(sil(48000, 1), sil(48000, 1), 48000), b = smpScan(new Float32Array(900), new Float32Array(900), 48000); console.log(`   silence ${a.fr.length} | 900 values ${b.fr.length}`); ok(!a.fr.length && !b.fr.length, 'empty') }

console.log('6. how long the search takes on the longest sound the page keeps (45 seconds of talk)');
{ const sr = 48000, parts = []; for (let i = 0; i < 45; i++) { parts.push(vowel(sr, .6, 100 + 60 * rnd(), [AH, EE, OH][i % 3]).x, noise(sr, .15), sil(sr, .25)) } const x = cat(...parts), t0 = performance.now(), T = smpScan(x, x, sr), t1 = performance.now(); smpCycle(x, x, sr, T.fr[5], true); const t2 = performance.now();
  console.log(`   ${(x.length / sr).toFixed(0)} s of sound: search ${(t1 - t0).toFixed(0)} ms on this machine, one cycle cut in ${(t2 - t1).toFixed(1)} ms | ${T.fr.length} places kept (64 at most)`); ok(T.fr.length <= 64, 'thinned') }
console.log(bad ? bad + ' CHECKS FAIL' : 'all checks pass');
