import fs from 'fs';
const sr = 44100, secs = 4, n = sr * secs, x = new Float32Array(n); let seed = 12345; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296 * 2 - 1;
const beat = .5;
for (let bI = 0; bI < 8; bI++) { const t0 = Math.round(bI * beat * sr);
  if (bI % 2 === 0 || bI === 5) for (let i = 0; i < .25 * sr; i++) { const t = i / sr, f = 50 + 90 * Math.exp(-t * 30); x[t0 + i] += .9 * Math.sin(2 * Math.PI * (50 * t + 90 / 30 * (1 - Math.exp(-t * 30)))) * Math.exp(-t * 14) }
  if (bI % 2 === 1) { let lp = 0; for (let i = 0; i < .18 * sr; i++) { const t = i / sr, w = rnd(); lp += .35 * (w - lp); x[t0 + i] += .8 * (w - lp * .6) * Math.exp(-t * 22) + .3 * Math.sin(2 * Math.PI * 190 * t) * Math.exp(-t * 30) } }
  for (const off of [0, .25]) { const h0 = t0 + Math.round(off * sr); let prev = 0; for (let i = 0; i < .04 * sr; i++) { const t = i / sr, w = rnd(); x[h0 + i] += .25 * (w - prev) * Math.exp(-t * 90); prev = w } } }
const buf = Buffer.alloc(44 + n * 2); buf.write('RIFF', 0); buf.writeUInt32LE(36 + n * 2, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(1, 22); buf.writeUInt32LE(sr, 24); buf.writeUInt32LE(sr * 2, 28); buf.writeUInt16LE(2, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(n * 2, 40);
for (let i = 0; i < n; i++) buf.writeInt16LE(Math.max(-32767, Math.min(32767, Math.round(x[i] * 30000))), 44 + i * 2);
fs.writeFileSync('/home/claude/scripts/out/testloop.wav', buf); console.log('wrote a made-up test loop', buf.length);
