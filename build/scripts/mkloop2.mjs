// a made-up test loop whose snare hits are not all as loud as each other: two full ones a bar and softer ones between, as a played break has. No recording is used
import fs from 'fs';
const sr = 44100, secs = 4.8, n = Math.round(sr * secs), x = new Float32Array(n); let seed = 4242; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296 * 2 - 1;
const six = .15, at = s => Math.round(s * six * sr);
const kick = (t0, g) => { for (let i = 0; i < .22 * sr && t0 + i < n; i++) { const t = i / sr; x[t0 + i] += g * .9 * Math.sin(2 * Math.PI * (50 * t + 90 / 30 * (1 - Math.exp(-t * 30)))) * Math.exp(-t * 14) } };
const snare = (t0, g) => { let lp = 0; for (let i = 0; i < .13 * sr && t0 + i < n; i++) { const t = i / sr, w = rnd(); lp += .35 * (w - lp); x[t0 + i] += g * (.8 * (w - lp * .6) * Math.exp(-t * 26) + .3 * Math.sin(2 * Math.PI * 190 * t) * Math.exp(-t * 30)) } };
const hat = (t0, g) => { let prev = 0; for (let i = 0; i < .03 * sr && t0 + i < n; i++) { const t = i / sr, w = rnd(); x[t0 + i] += g * .22 * (w - prev) * Math.exp(-t * 110); prev = w } };
for (let bar = 0; bar < 2; bar++) { const o = bar * 16; kick(at(o), 1); kick(at(o + 10), .9); snare(at(o + 4), 1); snare(at(o + 12), .95);
  for (const [s, g] of [[7, .2], [9, .32], [14, .25], [15, .4]]) snare(at(o + s), g);   // softer ones: 14, 10, 12 and 8 dB under
  for (const s of [2, 6]) hat(at(o + s), 1) }
const buf = Buffer.alloc(44 + n * 2); buf.write('RIFF', 0); buf.writeUInt32LE(36 + n * 2, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22); buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(sr * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(n * 2, 40);
for (let i = 0; i < n; i++) buf.writeInt16LE(Math.max(-32767, Math.min(32767, Math.round(x[i] * 30000))), 44 + i * 2);
fs.writeFileSync('/home/claude/scripts/out/testloop2.wav', buf); console.log('wrote a made-up test loop with soft snares', buf.length);
