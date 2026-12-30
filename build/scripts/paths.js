/* ---------- tones that walk (Drift path) ----------
   A tone can have a path, d.tp: the crossings a drag took it through, each with the time the finger came to it, and D, how long the drag lasted.
   It walks the path there and back every tp.n beats, keeping the drag's own timing, and it steps: at each sixteenth it is put on the crossing the path has reached,
   as a finger would put it, so its pitch goes from one note of the set to the next and its swell from one row's rate to the next. Nothing glides but the last 30 ms.
   Every path is counted from the same beat, the first of the piece, so paths of 8 and 12 beats come round together every 24.
   tpOn: a drag draws a path (My path) or only moves the tone (Still). tpN is the number of beats the next path drawn is given */
const TPM=['Still','My path'],TPNS=[4,6,8,12,16,24,32];let tpOn=false,tpN=8;
const tpOut=d=>d.tp?{n:d.tp.n,D:+d.tp.D.toFixed(3),p:d.tp.p.map(q=>[+q.t.toFixed(3),q.c,q.r])}:undefined,
  tpIn=(d,t)=>{if(t&&TPNS.includes(t.n)&&Array.isArray(t.p)&&t.p.length>1&&t.D>0&&t.p.every(q=>Array.isArray(q)&&q.length===3&&q.every(Number.isFinite)))d.tp={n:t.n,D:+t.D,p:t.p.slice(0,64).map(q=>({t:Math.max(0,+q[0]),c:q[1]|0,r:q[2]|0}))};return d},
  tpCell=(P,b)=>{let ph=frac(b/P.n)*2*P.D;if(ph>P.D)ph=2*P.D-ph;let i=P.p.length-1;while(i>0&&P.p[i].t>ph)i--;return P.p[i]};
function tpStep(){if(!ctx||!playing||ctx.state!=='running')return;const k=Math.floor(beatPos(ctx.currentTime+.03)*4);let ch=false;
  for(const d of dots){if(!d.tp||d.drag||d.k||d.tq===k)continue;d.tq=k;const q=tpCell(d.tp,k/4),c=clamp(q.c,0,NC-1),r=clamp(q.r,0,NR-1);if(c!==d.c||r!==d.r){place(d,c,r);ch=true}}
  if(ch)paintList()}
/* ---------- the swells, told to the bass ----------
   Each tone's swell is a cosine with a clock of its own. d.sw keeps that clock: at time T it stood at p (in turns, 0 the top of the swell) and it runs at f a second.
   The engine is sent the clocks of all the tones that sound, and how many beats lie between the swells' resets, when they change and at least every two seconds; a steady tone is a clock that stands at the top */
let swLast='',swAt=0,bMul=0;   /* bMul: the swells are added (0) or multiplied (1) before they set the wobble's speed */
const swKeep=(d,t)=>{const w=d.sw;if(w){w.p=frac(w.p+w.f*(t-w.T));w.T=t;w.f=lfoF(d)}};
function swSend(now,run){if(!run||!rngPost||now-swAt<.08)return;const a=[];for(const d of dots){if(d.k||!d.a)continue;const w=d.sw;a.push(w?[+w.f.toFixed(5),+w.p.toFixed(5),+w.T.toFixed(4)]:[0,0,0])}
  const sig=resetN+'/'+bMul+JSON.stringify(a);if(sig===swLast&&now-swAt<2)return;swLast=sig;swAt=now;rngPost({sw:a,rn:resetN,mu:bMul})}
/* for the tests, and only when the address asks for it: a look at the tones and the clock from outside */
if(/[?&]probe\b/.test(location.search))window.__dp={dots:()=>dots,beat:()=>ctx?beatPos(ctx.currentTime):0,fb:()=>fbCur,amRate,fOf,rt:()=>BRT[bRt],mul:()=>bMul,geo:()=>({NC,NR,TOP,BOTPAD}),place};
