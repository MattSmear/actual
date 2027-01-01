// The waveform String with no browser: ToneStr from tstr.js, fed a sine for its pitch and a swell for its picks
import fs from 'fs';
const ToneStr = new Function(fs.readFileSync(new URL('./tstr.js', import.meta.url), 'utf8') + ';return ToneStr')();
const sr = 48000, dB = v => 20 * Math.log10(v + 1e-12), rms = (x, a, b) => { let s = 0; for (let i = a | 0; i < (b | 0); i++)s += x[i] * x[i]; return Math.sqrt(s / Math.max(1, (b | 0) - (a | 0))) };
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('   FAILS:', m) } };
// run a string: f(t) the tone's pitch, env(t) its swell or null, for secs
function play(secs, fOf, env, lfo, seed = 7) { const n = Math.round(secs * sr), a = new Float32Array(n), e = env ? new Float32Array(n) : null, out = new Float32Array(n); let ph = 0; for (let i = 0; i < n; i++) { ph += 2 * Math.PI * fOf(i / sr) / sr; a[i] = Math.sin(ph); if (e) e[i] = env(i / sr) }
  const s = new ToneStr(sr, fOf(0), seed); if (lfo != null) s.msg({ lfo }); for (let k = 0; k < n; k += 128) { const m = Math.min(128, n - k); s.run(a.subarray(k, k + m), e ? e.subarray(k, k + m) : null, out.subarray(k, k + m), m) } out.picks = s.picks; return out }
// pitch of a stretch, from the phase of its strongest low partial across two windows
const pitch = (x, t0, f) => { const N = Math.round(.4 * sr), a = Math.round(t0 * sr), hop = Math.round(.1 * sr), ph = o => { let re = 0, im = 0; for (let i = 0; i < N; i++) { const w = .5 - .5 * Math.cos(2 * Math.PI * i / N), v = x[a + o + i] * w; re += v * Math.cos(2 * Math.PI * f * (o + i) / sr); im -= v * Math.sin(2 * Math.PI * f * (o + i) / sr) } return Math.atan2(im, re) }; let d = ph(hop) - ph(0); while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; return f + d * sr / (2 * Math.PI * hop) };
const cents = (a, b) => 1200 * Math.log2(a / b);

console.log('1. is it in tune? A string left to ring (bottom row), its pitch against the pitch of the sine it was given, in cents');
{ const fs_ = [45, 60, 90, 120, 135, 160, 180, 202.5, 240, 270, 360, 480, 640]; const c = fs_.map(f => cents(pitch(play(2.2, () => f, null, 0), 1.2, f), f)); console.log('   ' + fs_.map((f, i) => f + ' Hz: ' + c[i].toFixed(2)).join(' | ')); ok(Math.max(...c.map(Math.abs)) < 3, 'tuning') }

console.log('2. is it picked on the hits? A 3 of 8 ring at 4 steps a beat, 112.5 beats a minute: the picks the string makes against the tops of the swell');
const step = 60 / 112.5 / 4, PAT = [1, 0, 0, 1, 0, 0, 1, 0], swell = t => { const x = t / step, j = Math.round(x); return PAT[((j % 8) + 8) % 8] ? .5 + .5 * Math.cos(2 * Math.PI * (x - j)) : 0 }, strike = (A, D, S) => t => { let v = 0; for (let k = Math.floor(t / step); k > Math.floor(t / step) - 12; k--) { if (!PAT[((k % 8) + 8) % 8]) continue; const u = t / step - k; v = Math.max(v, u < A ? u / A : u < 1 ? S + (1 - S) * Math.exp(-3 * (u - A) / D) : (S + (1 - S) * Math.exp(-3 * (1 - A) / D)) * Math.exp(-3 * (u - 1) / D)); break } return v };
const onsets = x => { const W = 96, o = []; let prev = 1e-9, hold = 0; for (let i = 0; i + W < x.length; i += 24) { const r = rms(x, i, i + W); if (hold > 0) hold--; else if (r > 3 * prev + .01) { o.push(i / sr); hold = 80 } prev = .9 * prev + .1 * r } return o };
for (const [nm, env, lead] of [['Swells', t => swell(t) - .3, 0], ['Strikes (attack 0.03, sustain none)', t => strike(.03, 2, 0)(t) - .2, .03 * step], ['Strikes held (sustain full)', t => strike(.03, 2, 1)(t) - .5, .03 * step]]) { const x = play(6, () => 180, env, 1), want = []; for (let k = 0; k * step < 6; k++)if (PAT[k % 8]) want.push(k * step + lead); const on = onsets(x), late = on.map(t => { const w = want.reduce((a, b) => Math.abs(b - t) < Math.abs(a - t) ? b : a); return (t - w) * 1000 });
  console.log(`   ${nm}: ${x.picks} picks for ${want.length} hits | each pick heard ${Math.min(...late).toFixed(1)} to ${Math.max(...late).toFixed(1)} ms after its hit`); ok(Math.abs(x.picks - want.length) <= 1 && Math.max(...late.map(Math.abs)) < 6, nm) }

console.log('3. does it darken? One pick at 120 Hz, picked then left: the share of its energy above 600 Hz, and its level, as it rings');
{ const x = play(6.5, () => 120, t => (t > .2 && t < .3 ? 1 : 0) * (.5 - .5 * Math.cos(2 * Math.PI * (t - .2) / .1)), 1), hi = (t0) => { const a = Math.round(t0 * sr), n = Math.round(.2 * sr); let lo = 0, al = 0, lp = 0; const k = 1 - Math.exp(-2 * Math.PI * 600 / sr); for (let i = 0; i < n; i++) { const v = x[a + i]; lp += k * (v - lp); lo += lp * lp; al += v * v } return 100 * Math.max(0, 1 - lo / al) };
  console.log('   ' + [.26, .5, 1, 2, 4, 6].map(t => `${t} s: ${hi(t).toFixed(0)}% above, ${dB(rms(x, t * sr, (t + .2) * sr)).toFixed(1)} dB`).join(' | ')) }

console.log('4. the bottom row: picked once and left. Its level over two minutes (it must not die)');
{ const x = play(120, () => 120, null, 0); console.log('   ' + [.2, 1, 5, 20, 60, 119].map(t => `${t} s: ${dB(rms(x, t * sr, (t + .5) * sr)).toFixed(1)} dB`).join(' | ') + ` | picks ${x.picks}`); ok(rms(x, 119 * sr, 119.5 * sr) > .3 * rms(x, 1 * sr, 1.5 * sr), 'drone') }
{ const x = play(1500, () => 202.5, null, 0), lv = [60, 300, 600, 1200, 1499].map(t => dB(rms(x, t * sr, (t + .5) * sr))); let m = 0; for (let i = 1490 * sr; i < 1499 * sr; i++)m += x[i]; m /= 9 * sr; console.log(`   and over 25 minutes at 202.5 Hz: ${lv.map(v => v.toFixed(2)).join(' ')} dB at 1, 5, 10, 20 and 25 minutes | its average value at the end ${m.toExponential(1)} | pitch at the end ${cents(pitch(x, 1495, 202.5), 202.5).toFixed(3)} cents off`); ok(Math.abs(lv[4] - lv[2]) < .5 && Math.abs(m) < 1e-3, 'long drone') }

console.log('5. a tone whose pitch slides from 120 to 180 Hz in half a second (a path, an origin that travels): the string follows');
{ const f = t => t < 1 ? 120 : t < 1.5 ? 120 * Math.pow(1.5, (t - 1) / .5) : 180, x = play(3.5, f, null, 0); console.log(`   before ${cents(pitch(x, .4, 120), 120).toFixed(2)} cents off 120 | after ${cents(pitch(x, 2.4, 180), 180).toFixed(2)} cents off 180 | all values finite ${x.every(Number.isFinite)}`); ok(Math.abs(cents(pitch(x, 2.4, 180), 180)) < 3, 'glide') }

console.log('6. how loud: the level of a picked ring (3 of 8) over 4 s, at five pitches, and its loudest value (a sine at full level is -3.0 dB)');
{ const r = [60, 120, 180, 240, 360].map(f => { const x = play(5, () => f, t => swell(t) - .3, 1); let pk = 0; for (let i = sr; i < x.length; i++)pk = Math.max(pk, Math.abs(x[i])); return `${f} Hz: ${dB(rms(x, sr, 5 * sr)).toFixed(1)} dB, loudest ${pk.toFixed(2)}` }); console.log('   ' + r.join(' | ')) }
console.log('7. no two picks alike: the same tone picked twice, how alike the two first tenths of a second are (1 is the same)');
{ const a = play(.4, () => 120, null, 0, 11), b = play(.4, () => 120, null, 0, 12); let ab = 0, aa = 0, bb = 0; for (let i = 0; i < .1 * sr; i++) { ab += a[i] * b[i]; aa += a[i] * a[i]; bb += b[i] * b[i] } console.log('   ' + (ab / Math.sqrt(aa * bb)).toFixed(2)) }
console.log(bad ? bad + ' CHECKS FAIL' : 'all checks pass');
