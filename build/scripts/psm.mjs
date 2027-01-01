// Drift sample in Chrome at phone size, with a made-up voice standing in for the microphone: the recording becomes the loop, the drums are cut from it, the tones take their wave from it
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'fs';
const O = 'http://localhost:8790/', SR = 48000; let seed = 7; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
const amps = (f0, F, top = 8000) => { const a = [0]; for (let h = 1; h * f0 < top; h++) { let v = 0; for (const [fc, bw, g] of F) v += g / Math.sqrt(1 + ((h * f0 - fc) / bw) ** 2); a.push(v / Math.sqrt(h)) } return a };
const vowel = (secs, f0, F) => { const n = Math.round(SR * secs), x = new Float32Array(n), A = amps(f0, F), ph = A.map(() => 2 * Math.PI * rnd()); for (let i = 0; i < n; i++) { let s = 0; for (let h = 1; h < A.length; h++)s += A[h] * Math.sin(2 * Math.PI * h * f0 * i / SR + ph[h]); x[i] = s * Math.min(1, i / (.02 * SR), (n - 1 - i) / (.04 * SR)) } let pk = 0; for (const v of x) pk = Math.max(pk, Math.abs(v)); for (let i = 0; i < n; i++)x[i] *= .6 / pk; return x };
const AH = [[700, 90, 1], [1200, 110, .6], [2600, 160, .3]], EE = [[300, 70, 1], [2300, 130, .5], [3000, 170, .3]], OH = [[450, 80, 1], [800, 100, .7], [2500, 160, .15]], VOW = [[118, AH, 'ah'], [142, EE, 'ee'], [101, OH, 'oh']];
const sil = s => new Float32Array(Math.round(SR * s)), noise = (s, g = .25) => { const o = new Float32Array(Math.round(SR * s)); let lp = 0; for (let i = 0; i < o.length; i++) { const w = rnd() * 2 - 1; lp += .3 * (w - lp); o[i] = g * (w - lp) } return o };
const parts = [sil(.2), vowel(.5, 118, AH), sil(.15), vowel(.45, 142, EE), noise(.25), sil(.1), vowel(.6, 101, OH), sil(.2)], N = parts.reduce((s, a) => s + a.length, 0), wav = Buffer.alloc(44 + 2 * N);
wav.write('RIFF', 0); wav.writeUInt32LE(36 + 2 * N, 4); wav.write('WAVEfmt ', 8); wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(1, 22); wav.writeUInt32LE(SR, 24); wav.writeUInt32LE(2 * SR, 28); wav.writeUInt16LE(2, 32); wav.writeUInt16LE(16, 34); wav.write('data', 36); wav.writeUInt32LE(2 * N, 40);
{ let o = 44; for (const a of parts) for (const v of a) { wav.writeInt16LE(Math.round(Math.max(-1, Math.min(1, v)) * 32767), o); o += 2 } } fs.writeFileSync('/tmp/voice48.wav', wav);
const launch = mic => chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--no-proxy-server', '--use-fake-device-for-media-stream', ...(mic ? ['--use-fake-ui-for-media-stream', '--use-file-for-fake-audio-capture=/tmp/voice48.wav'] : [])] });
const worst = (got, want, H) => { const g1 = Math.max(...got.slice(1, H + 1)), w1 = Math.max(...want.slice(1, H + 1)); let e = 0; for (let h = 1; h <= H; h++)e = Math.max(e, Math.abs(got[h] / g1 - want[h] / w1)); return e };
const kit = p => ({ click: id => p.evaluate(id => document.getElementById(id).click(), id), chip: (g, i) => p.evaluate(([g, i]) => document.querySelectorAll('#' + g + ' button')[i].click(), [g, i]), txt: id => p.evaluate(id => document.getElementById(id).textContent, id), shown: id => p.evaluate(id => { const e = document.getElementById(id); return !!e && !e.hidden && e.getClientRects().length > 0 }, id),
  slide: (id, v) => p.evaluate(([id, v]) => { const e = document.getElementById(id); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })) }, [id, v]), st: k => p.evaluate(k => { dispatchEvent(new Event('pagehide')); return JSON.parse(localStorage.getItem(k)) }, k),
  tones: () => p.evaluate(() => __dp.dots().filter(d => !d.k).map(d => ({ c: d.c, r: d.r, tu: d.tu, si: d.si, type: d.a ? d.a.type : null, f: d.a ? d.a.frequency.value : 0 }))),
  db: nm => p.evaluate(nm => new Promise(res => { const q = indexedDB.open(nm, 1); q.onupgradeneeded = () => q.result.createObjectStore('loop'); q.onsuccess = () => { const g = q.result.transaction('loop', 'readonly').objectStore('loop').get('file'); g.onsuccess = () => { const r = g.result; q.result.close(); res(r ? (r.bytes ? r.name + ' (' + r.bytes.byteLength + ' bytes)' : JSON.stringify(r)) : 'nothing') } }; q.onerror = () => res('no store') }), nm),
  wide: () => p.evaluate(() => [innerWidth, document.scrollingElement.scrollWidth]) });
const record = async (p, K, secs) => { await K.click('mic'); await p.waitForTimeout(700); const during = { button: await K.txt('mic'), says: await K.txt('mic-msg'), level: await p.evaluate(() => __dp.mg()) }; await p.waitForTimeout(secs * 1000 - 700); await K.click('mic'); await p.waitForFunction(() => /^(Your voice|Nothing)/.test(document.getElementById('mic-msg').textContent), null, { timeout: 15000 }); return during };

let b = await launch(true);
for (const [q, vp] of [['', { width: 390, height: 734 }], ['?pagethread', { width: 360, height: 640 }]]) { console.log('=====', q || 'audio thread', vp.width + 'x' + vp.height);
  const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block', permissions: ['microphone'] }), p = await ctx.newPage(), errs = [], K = kit(p);
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/404|Failed to load resource/.test(m.text())) errs.push('console: ' + m.text()) });
  await p.goto(O + 'drift-sample/?probe' + (q ? '&' + q.slice(1) : '')); await p.waitForTimeout(900);
  console.log('a first visit:', await p.title(), '| waveforms:', (await p.evaluate(() => [...document.querySelectorAll('#waves button')].map(x => x.textContent))).join(' '), '| loop', JSON.stringify(await p.evaluate(() => __dp.loop())));
  // Sample with no loop of one's own
  await K.click('power'); await p.waitForTimeout(900); await K.click('b-fuzz'); await p.waitForTimeout(150); await K.chip('waves', 6); await p.waitForTimeout(200);
  console.log('Sample chosen with no loop of your own:', JSON.stringify(await K.txt('smp-msg')), '| Place showing:', await K.shown('smp-ctl'), '| the tones are', (await K.tones()).map(t => t.type).join(' '), '| page', (await K.wide()).join('/'));
  await K.chip('waves', 0); await K.click('b-fuzz'); await K.click('b-kit'); await p.waitForTimeout(200);
  console.log('Kit window: the button reads', JSON.stringify(await K.txt('mic')), '| level before', (await p.evaluate(() => __dp.mg())).toFixed(3), '| page', (await K.wide()).join('/'));
  const during = await record(p, K, 3.6); await p.waitForTimeout(1500);
  console.log('while it listens: button', JSON.stringify(during.button), '| says', JSON.stringify(during.says), '| the page\'s level', during.level.toFixed(4));
  console.log('after:', JSON.stringify(await K.txt('mic-msg')), '| button', JSON.stringify(await K.txt('mic')), '| Sounds is', ['808', 'Loop', 'Files'][await p.evaluate(() => __dp.kit())], 'with', await p.evaluate(() => __dp.hits()), 'hits | waveform', await p.evaluate(() => __dp.wave()), '| level back at', (await p.evaluate(() => __dp.mg())).toFixed(3), '| loop', JSON.stringify(await p.evaluate(() => __dp.loop())));
  // each tone's cycle against the vowel it was cut from
  const T = await p.evaluate(() => { const t = __dp.smp(); return t ? { n: t.fr.length, voiced: t.voiced, secs: t.secs, ps: t.fr.map(f => +(f.p / __dp.loop().sr).toFixed(2)) } : null }); console.log('places:', T ? T.n + ', pitch found ' + T.voiced + ', in ' + T.secs.toFixed(2) + ' s' : 'none');
  const tones = await K.tones();
  for (const t of tones) { const c = await p.evaluate(i => __dp.cyc(i), t.si), sr = (await p.evaluate(() => __dp.loop())).sr; if (!c) { console.log('   tone', t.tu, 'has no cycle'); continue } const f0 = sr / c.P, v = VOW.reduce((a, x) => Math.abs(x[0] - f0) < Math.abs(a[0] - f0) ? x : a), A = amps(v[0], v[1]), mg = [0]; for (let h = 1; h <= c.H; h++)mg.push(Math.hypot(c.re[h], c.im[h]));
    const H = Math.min(c.H, A.length - 1, 40), e = worst(mg, A, H);
    // and what the oscillator itself sounds: its overtones against the cycle it was given
    const heard = await p.evaluate(async ([c, r]) => { const d = __dp.dots().find(d => !d.k && d.c === c && d.r === r), ac = d.a.context, an = ac.createAnalyser(); an.fftSize = 32768; an.smoothingTimeConstant = 0; d.a.connect(an); await new Promise(z => setTimeout(z, 1100)); const sp = new Float32Array(an.frequencyBinCount); an.getFloatFrequencyData(sp); d.a.disconnect(an); const f = d.a.frequency.value, bw = ac.sampleRate / an.fftSize, out = []; for (let h = 1; h * f < 9000 && h <= 40; h++) { const k = Math.round(h * f / bw); let m = -200; for (let j = k - 2; j <= k + 2; j++)m = Math.max(m, sp[j]); out.push(m) } return { f, out } }, [t.c, t.r]);
    const want = mg.slice(1, heard.out.length + 1).map(x => 20 * Math.log10(x + 1e-9)), top = Math.max(...want), ref = want.indexOf(top); let de = 0, cnt = 0; for (let h = 0; h < want.length; h++)if (want[h] > top - 30) { de = Math.max(de, Math.abs((heard.out[h] - heard.out[ref]) - (want[h] - top))); cnt++ }
    console.log(`   tone ${t.tu} at ${heard.f.toFixed(1)} Hz: place ${t.si} (${T.ps[t.si]} s), cut from the ${v[2]} (${f0.toFixed(1)} Hz, ${c.K} cycles, ${c.H} overtones) | its first ${H} overtones off the vowel's by at most ${(100 * e).toFixed(1)}% of the strongest | the oscillator is ${t.type}, and its ${cnt} strongest overtones sound within ${de.toFixed(2)} dB of the cycle`) }
  // Place
  await K.click('b-kit'); await K.click('b-fuzz'); await p.waitForTimeout(200); const o0 = await K.txt('smp-at-o'), s0 = tones.map(t => t.si).join(','); await K.slide('smp-at', 800); await p.waitForTimeout(250);
  console.log('Timbre: Place showing', await K.shown('smp-ctl'), 'and reading', JSON.stringify(o0), '| tones at places', s0, '| Place slid to 800:', JSON.stringify(await K.txt('smp-at-o')), 'tones at places', (await K.tones()).map(t => t.si).join(','), '| page', (await K.wide()).join('/'));
  let S = await K.st('driftsample.v1'); console.log('saved: waveform', S.wave, '| place', S.sa, '| in the scene', S.PL && S.PL[S.plI] ? S.PL[S.plI].sa : '(scene not yet taken)', '| kit', S.kitOn, '| this page\'s store:', await K.db('drift-sample-loop'), '| the other pages\' store:', await K.db('drift-screw-loop'));
  // a reload
  await p.reload(); await p.waitForTimeout(1500); await K.click('power'); await p.waitForTimeout(900);
  console.log('after a reload: loop', JSON.stringify(await p.evaluate(() => __dp.loop())), '| waveform', await p.evaluate(() => __dp.wave()), '| tones', (await K.tones()).map(t => t.type + '@' + t.si).join(' '), '| hits', await p.evaluate(() => __dp.hits()));
  // back to the stand-in: the tones are sines again, and it stays so over a reload
  await K.click('standin'); await p.waitForTimeout(300); console.log('back to the stand-in: loop own', (await p.evaluate(() => __dp.loop())).own, '| tones', (await K.tones()).map(t => t.type).join(' '), '| store', await K.db('drift-sample-loop'));
  await p.reload(); await p.waitForTimeout(1200); console.log('and after a reload: loop own', (await p.evaluate(() => __dp.loop())).own);
  console.log('errors', JSON.stringify(errs)); await ctx.close() }

// a first visit when another Drift page has a loop: it is read, and a recording here does not take its place
{ const ctx = await b.newContext({ viewport: { width: 390, height: 734 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block', permissions: ['microphone'] }), p = await ctx.newPage(), K = kit(p), errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(O + 'drift-euclid/?probe'); await p.waitForTimeout(600);
  await p.evaluate(async bytes => { const u = Uint8Array.from(atob(bytes), c => c.charCodeAt(0)).buffer; await new Promise(res => { const q = indexedDB.open('drift-screw-loop', 1); q.onupgradeneeded = () => q.result.createObjectStore('loop'); q.onsuccess = () => { const x = q.result.transaction('loop', 'readwrite'); x.objectStore('loop').put({ name: 'a loop from another page', bytes: u }, 'file'); x.oncomplete = () => { q.result.close(); res() } } }) }, wav.toString('base64'));
  await p.goto(O + 'drift-sample/?probe'); await p.waitForTimeout(1500); console.log('===== with a loop kept by another Drift page: a first visit here has', JSON.stringify((await p.evaluate(() => __dp.loop())).name));
  await K.click('power'); await p.waitForTimeout(600); await K.click('b-kit'); await record(p, K, 2.2); await p.waitForTimeout(600);
  console.log('after recording here: this page\'s store:', await K.db('drift-sample-loop'), '| the other pages\' store:', await K.db('drift-screw-loop'), '| errors', JSON.stringify(errs)); await ctx.close() }
await b.close();

// the microphone refused
b = await launch(false);
{ const ctx = await b.newContext({ viewport: { width: 390, height: 734 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block' }), p = await ctx.newPage(), K = kit(p), errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(O + 'drift-sample/?probe'); await p.waitForTimeout(800); await K.click('power'); await p.waitForTimeout(600); await K.click('b-kit'); await K.click('mic'); await p.waitForTimeout(1500);
  console.log('===== the microphone refused: says', JSON.stringify(await K.txt('mic-msg')), '| button', JSON.stringify(await K.txt('mic')), '| level', (await p.evaluate(() => __dp.mg())).toFixed(3), '| waveform', await p.evaluate(() => __dp.wave()), '| errors', JSON.stringify(errs)); await ctx.close() }
await b.close();
