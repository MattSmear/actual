// a kit cut from a loop: the snare's hits one by one, before and now; and the loop's Speed
import { open, b, db } from './k8lib.mjs';
const KEY = 'drifthenke.v1';
const one = async (url, q, spd) => { const h = await open(q, null, { width: 390, height: 734 }, url), p = h.p; await h.click('b-kit'); await p.waitForTimeout(150); await p.evaluate(() => document.querySelectorAll('#kitsrcc button')[1].click()); await p.setInputFiles('#kitfile', '/home/claude/scripts/out/testloop2.wav'); await p.waitForTimeout(1500);
  let shown = null; if (spd != null) { shown = await p.evaluate(v => { const e = document.getElementById('kit-spd'); if (!e) return 'no slider'; e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); return document.getElementById('kit-spd-o').textContent + (document.getElementById('loopspd').hidden ? ' (hidden)' : '') }, spd) }
  const kt = await h.T('kit-t'); await h.click('b-kit'); await h.click('power'); await p.waitForTimeout(1000); await h.only(4); await h.fader(4, .26); await p.waitForTimeout(1600); const r = await h.rec(8.6);
  const st = await p.evaluate(k => { dispatchEvent(new Event('pagehide')); const s = JSON.parse(localStorage.getItem(k)); return { kSpd: s.kSpd, pools: s.kitPools, DR: s.DR && s.DR[4] } }, KEY); const e = h.errs.slice(); await h.ctx.close(); return { r, kt, st, shown, e } };
const pk = r => r.hits.map(x => db(x.pk)).join(' '), hz = r => { const a = r.hits.map(x => x.hz).sort((x, y) => x - y); return a[Math.floor(a.length / 2)] }, gap = r => { const t = r.hits.map(x => x.t); return t.length > 1 ? ((t[t.length - 1] - t[0]) / (t.length - 1)).toFixed(2) : '-' };
for (const q of ['', '?pagethread']) { console.log('=====', q || 'audio thread');
  const old = await one('http://localhost:8790/keep-henke-add-v1.html', q, null), now = await one('http://localhost:8790/drift-henke/', q, null);
  console.log('the kit:', now.kt, '| snare fader', JSON.stringify(now.st.DR), '| snare pool', JSON.stringify(now.st.pools && now.st.pools[3]));
  console.log('snare hits, peaks in dB, before:', pk(old.r), '| spread', (Math.max(...old.r.hits.map(x => 20 * Math.log10(x.pk))) - Math.min(...old.r.hits.map(x => 20 * Math.log10(x.pk)))).toFixed(1), 'dB | level', db(old.r.rms), old.e);
  console.log('snare hits, peaks in dB, now:   ', pk(now.r), '| spread', (Math.max(...now.r.hits.map(x => 20 * Math.log10(x.pk))) - Math.min(...now.r.hits.map(x => 20 * Math.log10(x.pk)))).toFixed(1), 'dB | level', db(now.r.rms), now.e);
  for (const v of [250, 500, 750, 1000]) { const m = await one('http://localhost:8790/drift-henke/', q, v); console.log('Speed slider at', v, 'shows', m.shown, '| saved', m.st.kSpd, '| snare: zero-crossing pitch', hz(m.r), 'Hz, level', db(m.r.rms), 'dB,', m.r.n, 'hits', m.e) } }
await b.close();
