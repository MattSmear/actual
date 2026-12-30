/* ---------- tones that walk (Drift path) ----------
   A tone can have a path, d.tp: the crossings a drag took it through, each with the time the finger came to it, and D, how long the drag lasted.
   It walks the path there and back every tp.n beats, keeping the drag's own timing, and it steps: at each sixteenth it is put on the crossing the path has reached,
   as a finger would put it, so its pitch goes from one note of the set to the next and its swell from one row's rate to the next. Nothing glides but the last 30 ms.
   Every path is counted from the same beat, the first of the piece, so paths of 8 and 12 beats come round together every 24.
   tpOn: a drag draws a path (My path) or only moves the tone (Still). tpN is the number of beats the next path drawn is given */
/* the lengths a path can be given, in beats (TPS), on one slider. Whole beats are the wide stops: up to 8 beats there are quarter beats between them, up to 16 there are halves, and from there to 32 whole beats only. TPW is how wide each stop is, TPC where each begins */
const TPM=['Still','My path'],TPS=[],TPW=[],TPC=[0];for(let q=4;q<=128;q++){const b=q/4,w=b%1===0;if(b>16&&!w||b>8&&b%.5)continue;TPS.push(b);TPW.push(b<=8?(w?2:1):b<=16?(w?1.3:.9):1.1);TPC.push(TPC[TPC.length-1]+TPW[TPW.length-1])}
const tpIdx=n=>{let k=0;for(let i=1;i<TPS.length;i++)if(Math.abs(TPS[i]-n)<Math.abs(TPS[k]-n))k=i;return k},
  tpAt=v=>{const x=Math.min(1,Math.max(0,v))*TPC[TPS.length];let i=0;while(i<TPS.length-1&&TPC[i+1]<=x)i++;return TPS[i]},
  tpPos=n=>{const i=tpIdx(n);return(TPC[i]+TPC[i+1])/2/TPC[TPS.length]},
  tpSay=n=>{const w=Math.floor(n),f=Math.round((n-w)*4);return w+['','\u00bc','\u00bd','\u00be'][f]+(n===1?' beat':' beats')};
let tpOn=false,tpN=8,tpDrag=false;
const tpOut=d=>d.tp?{n:d.tp.n,D:+d.tp.D.toFixed(3),p:d.tp.p.map(q=>[+q.t.toFixed(3),q.c,q.r])}:undefined,
  tpIn=(d,t)=>{if(t&&t.n>=1&&t.n<=32&&Array.isArray(t.p)&&t.p.length>1&&t.D>0&&t.p.every(q=>Array.isArray(q)&&q.length===3&&q.every(Number.isFinite)))d.tp={n:t.n,D:+t.D,p:t.p.slice(0,64).map(q=>({t:Math.max(0,+q[0]),c:q[1]|0,r:q[2]|0}))};return d},
  tpCell=(P,b)=>{let ph=frac(b/P.n)*2*P.D;if(ph>P.D)ph=2*P.D-ph;let i=P.p.length-1;while(i>0&&P.p[i].t>ph)i--;return P.p[i]};
/* a scene's paths keep one count of beats, and the count stops while another scene plays: when the scene comes back, each path carries on from where it left off.
   tpOff is the beat at which the playing scene's count stood at nothing. tpB holds the count each other scene had reached when it was left; it is kept only while the page is open, so after a reload every scene starts its paths from their beginnings.
   tpHold is the beat at which a scene just come in begins to walk: the page brings a scene in a twentieth of a second before its line, and its tones wait there for the line.
   tpLine is the beat of a change: its line, if it has one (given in the drums' steps), or the sixteenth now being played */
let tpOff=0,tpHold=0;const tpB=new WeakMap(),tpLine=at=>ctx&&fbCur?(at!=null&&playing&&ctx.state==='running'?at/(4*hpNow()):Math.floor(beatPos(ctx.currentTime+.03)*4)/4):0,
  tpLeave=(q,tb)=>{if(q)tpB.set(q,tb-tpOff)},tpEnter=(q,tb)=>{tpOff=tb-(tpB.get(q)||0);tpHold=tb};
function tpStep(){if(!ctx||!playing||ctx.state!=='running')return;const k=Math.floor(beatPos(ctx.currentTime+.03)*4);let ch=false;if(k/4<tpHold-1e-6){if(tpHold-k/4<1)return;tpHold=0}
  for(const d of dots){if(!d.tp||d.drag||d.k||d.tq===k)continue;d.tq=k;const q=tpCell(d.tp,k/4-tpOff),c=clamp(q.c,0,NC-1),r=clamp(q.r,0,NR-1);if(c!==d.c||r!==d.r){place(d,c,r);ch=true}}
  if(ch)paintList()}
/* ---------- the swells, told to the bass ----------
   Each tone's swell is a cosine with a clock of its own. d.sw keeps that clock: at time T it stood at p (in turns, 0 the top of the swell) and it runs at f a second.
   The engine is sent the clocks of all the tones that sound, and how many beats lie between the swells' resets, when they change and at least every two seconds; a steady tone is a clock that stands at the top */
let swLast='',swAt=0,bMul=0;   /* bMul: the swells are added (0) or multiplied (1) before they set the wobble's speed */
const swKeep=(d,t)=>{const w=d.sw;if(w){w.p=frac(w.p+w.f*(t-w.T));w.T=t;w.f=lfoF(d)}};
function swSend(now,run){if(!run||!rngPost||now-swAt<.08)return;const a=[];for(const d of dots){if(d.k||!d.a)continue;const w=d.sw;a.push(w?[+w.f.toFixed(5),+w.p.toFixed(5),+w.T.toFixed(4)]:[0,0,0])}
  const sig=resetN+'/'+bMul+JSON.stringify(a);if(sig===swLast&&now-swAt<2)return;swLast=sig;swAt=now;rngPost({sw:a,rn:resetN,mu:bMul})}
/* for the tests, and only when the address asks for it: a look at the tones and the clock from outside */
if(/[?&]probe\b/.test(location.search))window.__dp={dots:()=>dots,beat:()=>ctx?beatPos(ctx.currentTime):0,fb:()=>fbCur,amRate,fOf,rt:()=>BRT[bRt],scene:()=>plI,tpOff:()=>tpOff,mul:()=>bMul,geo:()=>({NC,NR,TOP,BOTPAD}),place};
