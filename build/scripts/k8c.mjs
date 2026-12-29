import { b, db, open } from './k8lib.mjs';
// a. the Kit window with the 808: what it shows, New kit, Back, and what is saved
{ const h = await open(); await h.click('power'); await h.p.waitForTimeout(800); await h.click('b-kit'); await h.p.waitForTimeout(400); const out = [];
  out.push(`drums ${await h.chips('kitsrcc')} | kick ${await h.chips('kitkkc')} | snare ${await h.chips('kitsnc')} | each hit ${await h.chips('kitdrawc')} | "${await h.T('kit-t')}" | credit: ${(await h.T('kit-credit')).slice(0, 60)}…`);
  await h.p.screenshot({ path: '/home/claude/scripts/out/k8-kit.png' });
  const kits = []; for (let i = 0; i < 4; i++) { await h.click('kit-new'); await h.p.waitForTimeout(150); kits.push(JSON.stringify((await h.st()).kit8)) } out.push(`four new kits: ${kits.join(' | ')}`);
  await h.click('kit-back'); await h.p.waitForTimeout(150); out.push(`Back gives the third again: ${JSON.stringify((await h.st()).kit8) === kits[2]}`);
  await h.p.waitForTimeout(600); await h.p.screenshot({ path: '/home/claude/scripts/out/k8-kit2.png' });
  await h.p.reload(); await h.p.waitForTimeout(900); out.push(`kept over a reload: ${JSON.stringify((await h.st()).kit8) === kits[2]}`);
  const bad = await h.p.evaluate(() => { document.getElementById('b-kit').click(); const W = document.getElementById('w-kit'), o = []; for (const e of W.querySelectorAll('input[type=range],button,label.btn')) { if (!e.offsetParent) continue; W.scrollTop = 0; e.scrollIntoView({ block: 'center' }); const r = e.getBoundingClientRect(), hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); if (!(hit === e || e.contains(hit))) o.push(e.id || e.textContent.slice(0, 10)) } return { covered: o, scroll: [W.scrollHeight, W.clientHeight], canvas: Math.round(document.getElementById('kitc').getBoundingClientRect().height) } }); out.push(`Kit window: content ${bad.scroll.join('/')}, picture ${bad.canvas} px, covered controls: ${bad.covered.join(', ') || 'none'}`);
  console.log(out.join('\n  ') + `\n  errors: ${h.errs.join('; ') || 'none'}\n`); await h.ctx.close() }
// b. Loop: the stand-in break, then a loaded loop; how many hits each drum has; in turn and by chance
{ const h = await open(); await h.click('power'); await h.p.waitForTimeout(800); await h.click('b-kit'); await h.chip('kitsrcc', 1); await h.p.waitForTimeout(600); const out = []; let s = await h.st();
  out.push(`stand-in break: "${await h.T('kit-t')}", hits a drum ${s.kitPools.map(a => a.length).join(' ')} (kick skin wood snare shaker)`);
  await h.p.setInputFiles('#kitfile', '/home/claude/scripts/out/testloop.wav'); await h.p.waitForTimeout(2500); s = await h.st(); out.push(`the test loop: "${await h.T('kit-t')}", hits a drum ${s.kitPools.map(a => a.length).join(' ')}; pools ${JSON.stringify(s.kitPools)}; snare ${await h.chips('kitsnc')}`);
  await h.p.screenshot({ path: '/home/claude/scripts/out/k8-loop.png' });
  await h.click('kit-new'); await h.p.waitForTimeout(200); s = await h.st(); out.push(`New kit: ${JSON.stringify(s.kitPools)}`); await h.click('kit-back'); await h.p.waitForTimeout(200);
  await h.click('b-kit'); await h.only(4); await h.fader(4, .25); await h.p.waitForTimeout(600); let r = await h.rec(8.6); out.push(`snare alone, 4 of 16, in turn: ${r.n} hits, levels ${r.hits.slice(0, 12).map(x => x.pk.toFixed(2)).join(' ')}`);
  await h.click('b-kit'); await h.chip('kitdrawc', 1); await h.p.waitForTimeout(400); r = await h.rec(8.6); out.push(`by chance: ${r.n} hits, levels ${r.hits.slice(0, 12).map(x => x.pk.toFixed(2)).join(' ')}`);
  console.log(out.join('\n  ') + `\n  errors: ${h.errs.join('; ') || 'none'}\n`); await h.ctx.close() }
// c. saves from before the 808: the made-up snare does not come back; a scene from before does not bring it back either
{ const h = await open('', { v: 3, dr: 1, kitOn: 0, snKind: 0, kitKick: 0, fz: false, PL: [{ dr: 1, snKind: 0, kitKick: 0 }, { dr: 1, snKind: 1, kitKick: 0 }], plI: 0 }); await h.click('power'); await h.p.waitForTimeout(900); let s = await h.st(); const out = [`a save from before, with the made-up Snare: opens with snare kind ${s.snKind} (2 is the kit's), 808 kit ${JSON.stringify(s.kit8)}`];
  const sc = t => h.p.evaluate(t => { const x = [...document.querySelectorAll('#scrow button')].find(b => b.textContent.trim() === t || b.textContent.trim() === 'Scene ' + t); if (x) x.click(); return !!x }, t); if (await sc('2')) { await h.p.waitForTimeout(4500); s = await h.st(); out.push(`after going to its second scene (scene ${s.plI + 1}): snare kind ${s.snKind}`) } else out.push('no second scene button');
  await h.click('b-kit'); await h.chip('kitsnc', 1); await h.p.waitForTimeout(300); if (await sc('+')) { await h.p.waitForTimeout(3000); await h.click('b-kit'); await h.chip('kitsnc', 2); await sc('1'); await h.p.waitForTimeout(4500); await sc('3'); await h.p.waitForTimeout(4500); s = await h.st(); out.push(`a scene made now with Snap, come back to (scene ${s.plI + 1}): snare kind ${s.snKind}`) }
  console.log(out.join('\n  ') + `\n  errors: ${h.errs.join('; ') || 'none'}`); await h.ctx.close() }
await b.close(); process.exit(0);
