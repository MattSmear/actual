import fs from 'fs';
const New = new Function(fs.readFileSync('mono.js', 'utf8') + '\nreturn Rings')();
const sr = 48000, fb = 1.875, bar = 4 / fb;
const h = new New(sr); h.set({ clock: { at: 0, tref: 0, fb } });
h.set({ p: { on: true, kick: false, klev: 0, kf: 60, kfT: 60, kt: 0, blev: 1, slev: 0, dlev: 0, fs: [120], bs: [60, 72, 75, 80, 90, 120], nest: true, nall: true, nhold: true, eject: 0, bgen: 1, brest: 5, bdec: 2.5 }, nrings: [[16, 0, 0], [16, 0, 0], [16, 0, 0], [16, 0, 0]], nkrg: [16, 0, 0], nbrg: [16, 4, 0], bcyc: [1, 1, 1, 1, 1, 2, 1] });
const log = []; let stp = 0; const st = h.step.bind(h); h.step = s => { stp = s; st(s) }; const h0 = h.hit0.bind(h); h.hit0 = (i, v, t, x) => { if (i === 5) log.push([stp, x]); h0(i, v, t, x) };
const B = 128, a = new Float32Array(B), b = new Float32Array(B), c = new Float32Array(B), d = new Float32Array(B); let bad = false; for (let i = 0; i < 12 * bar * sr; i += B) { h.render(a, b, B, i / sr, c, d); for (const v of a) if (!Number.isFinite(v)) bad = true }
const beats = []; for (let k = 0; k < 48; k++) { const e = log.find(x => x[0] === 4 * k); beats.push(e ? String(e[1] + 1) : '.') }
console.log('the bass over 12 bars, one mark a beat (1 the low note, 2 the next up, . left out):'); for (let k = 0; k < 12; k++) console.log('  bar ' + String(k + 1).padStart(2) + ': ' + beats.slice(4 * k, 4 * k + 4).join(' ')); console.log('strokes only on the ring\'s steps:', log.every(x => x[0] % 4 === 0), '| finite:', !bad);
const rows = []; for (let k = 0; k < 12; k++) rows.push(beats.slice(4 * k, 4 * k + 4).join('')); console.log('different bars among the twelve:', new Set(rows).size, '| the line comes round after', 35, 'strokes: stroke 0..34 against 35..47 equal:', beats.slice(0, 13).join('') === beats.slice(35, 48).join(''));
