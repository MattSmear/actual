// The deal of the swells' ring round the tones, with no browser: the patterns share the line out exactly, the wave the oscillator is given is the cycle dealt, and the order holds when a tone comes or goes
import fs from 'fs';
const P = '/home/claude/scripts/', src = fs.readFileSync(P + 'adsr.js', 'utf8') + fs.readFileSync(P + 'euclid.js', 'utf8') + fs.readFileSync(P + 'deal.js', 'utf8');
const env = { dots: [] }, clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const M = new Function('env', 'clamp', `const $=()=>null,setT=()=>{},amRate=d=>d.rate,amFlip=()=>0,frac=x=>x-Math.floor(x),beatPos=()=>0,fOf=d=>d.f,txtOf=()=>'',paintList=()=>{},lfoStart=()=>{};let ctx=null;const dots=env.dots;\n${src}\nreturn{dlPat,dlFour,dlOrd,dlAgain,dlCo,euPat,esTurn,setES:e=>{ES=e},setEU:(k,n)=>{EU={k,n}},DL:()=>DL,setDL:d=>{DL=d}}`)(env, clamp);
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('   FAILS:', m) } };
console.log('A. the line is shared out exactly: every ring from 1 to 16 steps, 2 to 6 tones, hands of 1 to 8 steps');
{ let n0 = 0, worst = 0, least = 99, longest = 0, uneven = 0;
  for (let n = 1; n <= 16; n++)for (let k = 1; k <= n; k++) { const R = M.euPat(k, n); for (let T = 2; T <= 6; T++)for (let h = 1; h <= 8; h++) { const D = Array.from({ length: T }, (_, p) => M.dlPat(R, n, h, T, p)), L = D[0].L; n0++; longest = Math.max(longest, L); const cnt = D.map(d => d.Q.reduce((a, b) => a + b, 0));
    for (let i = 0; i < L; i++) { const who = D.reduce((a, d) => a + d.Q[i], 0); if (who !== (R[i % n] ? 1 : 0)) worst++ } least = Math.min(least, ...cnt); if (D.some(d => d.L !== L)) worst++; uneven = Math.max(uneven, Math.max(...cnt) / Math.min(...cnt)) } }
  console.log(`   ${n0} deals: steps where the tones do not add up to the ring: ${worst} | the fewest hits any tone has in a cycle: ${least} | the longest cycle: ${longest} steps | the most one tone has against another: ${uneven.toFixed(1)} times`); ok(worst === 0 && least >= 1, 'partition') }
console.log('B. what the oscillator is given is the cycle dealt: the wave rebuilt from its terms against the turn worked out point by point');
for (const [es, name] of [[{ m: 0, a: .03, d: 2, s: 0, r: 2 }, 'swells'], [{ m: 1, a: .03, d: 2, s: 0, r: 2 }, 'strikes'], [{ m: 1, a: .1, d: .5, s: .5, r: .3 }, 'strikes, held']]) { M.setES(es); const out = [];
  for (const [k, n, T, h] of [[3, 8, 3, 2], [5, 8, 4, 2], [7, 16, 6, 3], [3, 8, 2, 8]]) { const D = M.dlPat(M.euPat(k, n), n, h, T, 0), N = D.L > 32 ? 8192 : 4096, C = M.dlFour(D.Q, D.L, N), ref = M.esTurn(D.Q, D.L, N); let e = 0, e2 = 0;
    for (let j = 0; j < 400; j++) { const i = Math.floor(j * N / 400), th = i / N; let v = C.mu; for (let m = 1; m < C.A.length; m++)v += C.A[m] * Math.cos(2 * Math.PI * m * th) + C.B[m] * Math.sin(2 * Math.PI * m * th); e = Math.max(e, Math.abs(v - ref[i])); e2 += (v - ref[i]) ** 2 / 400 }
    out.push(`${k} of ${n}, ${T} tones, hand ${h} (${D.L} steps): worst ${e.toFixed(3)}, rms ${Math.sqrt(e2).toFixed(4)}`); ok(Math.sqrt(e2) < .02, 'wave ' + name) }
  console.log(`   ${name}: ${out.join(' | ')}`) }
console.log('C. the order');
{ const mk = tu => ({ k: 0, tu, id: tu, rate: 2, f: 100 * tu }); env.dots.length = 0; env.dots.push(mk(1), mk(2), mk(3), mk(4)); M.setDL({ on: 1, h: 2, sd: 7 });
  const o4 = M.dlOrd().map(d => d.tu); env.dots.push(mk(5)); const o5 = M.dlOrd().map(d => d.tu); env.dots.splice(1, 1); const o4b = M.dlOrd().map(d => d.tu);
  console.log(`   four tones stand ${o4.join(' ')} | a fifth comes: ${o5.join(' ')} | the second goes: ${o4b.join(' ')}`); ok(o5.filter(x => x !== 5).join() === o4.join() && o4b.join() === o5.filter(x => x !== 2).join(), 'order holds');
  let same = 0; for (let i = 0; i < 200; i++) { const a = M.dlOrd().map(d => d.tu).join(); M.dlAgain(); if (M.dlOrd().map(d => d.tu).join() === a) same++ } console.log(`   Deal again, 200 times with four tones: the order stayed as it was ${same} times`); ok(same === 0, 'again');
  const seen = new Set(); for (let sd = 1; sd <= 400; sd++) { M.setDL({ on: 1, h: 2, sd }); seen.add(M.dlOrd().map(d => d.tu).join()) } console.log(`   over 400 numbers, four tones stood in ${seen.size} of the 24 orders there are`); ok(seen.size === 24, 'orders');
  env.dots.push({ k: 0, tu: 9, id: 9, rate: 0, f: 50 }, { k: 1, tu: 0, id: 10, rate: 2, f: 1 }); console.log(`   with a steady tone and a break on the square as well, the deal is still of ${M.dlOrd().length} tones`); ok(M.dlOrd().length === 4, 'who') }
console.log(bad ? bad + ' CHECKS FAIL' : 'all checks pass');
