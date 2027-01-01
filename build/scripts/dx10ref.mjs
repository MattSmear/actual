// The mda DX10's own arithmetic, ported line for line from its source (Paul Kellett, MIT licence; read in M.I. Hollemans's JUCE version, DX10/Source/PluginProcessor.cpp), with the numbers of its "Log Drum" preset.
// It is here as the yardstick: the page's log drum is checked against what this gives.
export const LOGDRUM = { att: 0, dec: .3, rel: .5, coarse: .32, fine: 0, mInit: .467, mDec: .079, mSus: .158, mRel: .5, mVel: .5, oct: .4, rich: .151, thru: .02 };
export const CLUNK = { att: 0, dec: .6, rel: .4, coarse: .23, fine: 0, mInit: .45, mDec: .32, mSus: .05, mRel: .9, mVel: .5, oct: .2, rich: .52, thru: .105 };
// one note: MIDI note number and velocity, held for `held` seconds, at sample rate fs. Returns the samples, without the master volume
// car0 is where the carrier starts: 0 on the synthesizer itself
export function dx10(P, note, velocity, secs, held = 1e9, fs = 44100, car0 = 0) {
  const ifs = 1 / fs, tune = 8.175798915644 * ifs * Math.pow(2, Math.floor(P.oct * 6.9) - 2);
  let coarse = Math.floor(40.1 * P.coarse * P.coarse), fine = P.fine;
  if (fine < .5) fine = .2 * fine * fine; else fine = [.25, 1 / 3, .5, 2 / 3][Math.floor(8.9 * fine) - 4] ?? .75;
  const ratio = 1.570796326795 * (coarse + fine), attack = 1 - Math.exp(-ifs * Math.exp(8 - 8 * P.att)), decay = P.dec > .98 ? 1 : Math.exp(-ifs * Math.exp(5 - 8 * P.dec)), release = Math.exp(-ifs * Math.exp(5 - 5 * P.rel)),
    modInit = .0002 * P.mInit * P.mInit, modDecay = 1 - Math.exp(-ifs * Math.exp(6 - 7 * P.mDec)), modSus = .0002 * P.mSus * P.mSus, modRel = 1 - Math.exp(-ifs * Math.exp(5 - 8 * P.mRel)), rich = .5 - 3 * P.rich * P.rich, modMix = .25 * P.thru * P.thru;
  let p = Math.exp(.05776226505 * note); const dcar = tune * p; if (p > 50) p = 50; p *= 64 + P.mVel * (velocity - 64);
  let car = car0, menv = modInit * p, mlev = modSus * p, mdec = modDecay, dm = ratio * dcar, mod0 = 0, mod1 = Math.sin(dm), dmod = 2 * Math.cos(dm), env = (1.5 - P.rich) * (velocity + 10), cdec = decay, catt = attack, cenv = 0;
  const n = Math.round(secs * fs), out = new Float32Array(n), off = Math.round(held * fs);
  for (let i = 0; i < n; i++) { if (i === off) { cdec = release; env = cenv; catt = 1; mlev = 0; mdec = modRel }
    const e = env; env = e * cdec; cenv += catt * (e - cenv); const y = dmod * mod0 - mod1; mod1 = mod0; mod0 = y; menv += mdec * (mlev - menv);
    let x = car + dcar + y * menv; while (x > 1) x -= 2; while (x < -1) x += 2; car = x; out[i] = cenv * (modMix * mod1 + (x + x * x * x * (rich * x * x - 1 - rich))) }
  return { out, f: dcar * fs / 2, ratio: (coarse + fine) / 2, tauAmp: -1 / (fs * Math.log(decay)), tauRel: -1 / (fs * Math.log(release)), tauMod: -1 / (fs * Math.log(1 - modDecay)), /* how far the carrier's frequency is pushed, as an FM index: the push in Hz over the modulator's pitch */ idx0: modInit * p / dcar / ((coarse + fine) / 2), idxS: modSus * p / dcar / ((coarse + fine) / 2), rich } }
