/* ---------- the amplifier ----------
   Three kinds, chosen by gA. In all of them the bending is done to each tone by itself, before the tones are added together. A curve put on one tone gives only that tone's own overtones; a curve put on a whole chord gives every sum and difference of its notes as well, which is what made the fuzz that was here before harsh.
   Every curve is driven by the tone's own swell, so the overtones come up as the tone comes up and sink as it sinks, and the swell itself is left whole.
   0 Bloom: each tone grows the overtones above it, every one the same fraction of the one below, a larger fraction the more Gain.
   1 Halo: the tones stay as they are; the octave, the twelfth and the second octave above each are made from it and heard only in the tail.
   2 Rotary: Bloom, gentler, through a turning speaker. What is above 700 Hz goes round about two times in three seconds and what is below a little slower. A turning speaker bends every tone by the same share, so the ratios between them hold.
   After any of them: Tone, a soft low-pass with no peak in it; and Blur, a tail of several seconds that rises before it falls, so it has no front edge.
   The bent sound takes the plain one's place in each tone's own path, ahead of where the tone is put in the room, so each is still heard from its circle */
const GAMPS=['Bloom','Halo','Rotary'],BLR=.74,BLD=.35,AMPD={gGain:.55,gBlur:.4,gGlide:.2,gTone:.6};
let gA=0,am=null;
const blN=2049,blBloom=(()=>{const c=new Float32Array(blN),r=BLR;for(let i=0;i<blN;i++){const x=2*i/(blN-1)-1;c[i]=((1-r*r)/(1+r*r-2*r*x)-1)/(2*r)}return c})(),
  blHalo=(()=>{const c=new Float32Array(blN);for(let i=0;i<blN;i++){const x=2*i/(blN-1)-1,x2=x*x;c[i]=.7*(2*x2-1)+.4*(4*x2*x-3*x)+.25*(8*x2*x2-8*x2+1)}return c})(),
  ampOn=()=>fz,
  /* how hard a tone goes into the curve, 0 to 1; a little less the higher it is */
  ampA=f=>Math.min(1,(.15+.85*Math.pow(gA===2?.6*gGain:gGain,.7))*Math.min(1,Math.pow(260/f,.3))),
  /* what the curve makes of a sine of that height: F is its first partial, and each overtone is q of the one below. A share of the plain tone (BLD) goes beside it, which keeps the bottom of a deep swell from falling away. Both are set so that tone and overtones together are as loud as the tone was */
  ampMk=A=>{const r=BLR,k=2*r*A/(1+r*r),q=(1-Math.sqrt(1-k*k))/k,F=(1-r*r)*q*q/(r*r*A*(1-q*q)),n=(1+.25*gGain)/Math.sqrt(1+(1-BLD)*(1-BLD)*q*q/(1-q*q));return[n*BLD,n*(1-BLD)/F]};
/* each tone's own part of it */
function ampJoin(d){const g=v=>{const x=ctx.createGain();x.gain.value=v;return x},hp=()=>{const b=ctx.createBiquadFilter();b.type='highpass';b.frequency.value=16;b.Q.value=.6;return b},sh=c=>{const w=ctx.createWaveShaper();w.curve=c;return w};
  const B={dry:g(1),pr:g(0),po:g(0),pr2:g(0),po2:g(0),s:sh(blBloom),s2:sh(blHalo),h:hp(),h2:hp(),sum:g(1)};
  d.g.connect(B.dry);B.dry.connect(B.sum);d.g.connect(B.pr);B.pr.connect(B.s);B.s.connect(B.h);B.h.connect(B.po);B.po.connect(B.sum);
  d.g.connect(B.pr2);B.pr2.connect(B.s2);B.s2.connect(B.h2);B.h2.connect(B.po2);if(am)B.po2.connect(am.halo);d.B=B;ampTone(d,true);return B.sum}
/* a tone that has only just been put down has no loudness yet, and nothing is sent to its curve until it has */
function ampTone(d,now){const B=d.B;if(!B||!ctx)return;const t=ctx.currentTime,on=ampOn(),am1=d.amp>1e-4,a=am1?d.amp:0,f=fOf(d),bl=on&&gA!==1,ha=on&&gA===1,A=ampA(f),mk=ampMk(A),set=(p,v)=>{if(now===true)p.value=v;else p.setTargetAtTime(v,t,.05)};
  set(B.dry.gain,bl?mk[0]:1);set(B.pr.gain,bl&&am1?A/a:0);set(B.po.gain,bl?a*mk[1]:0);
  set(B.pr2.gain,ha&&am1?1/a:0);set(B.po2.gain,ha?a*1.4*Math.pow(gGain,1.4)*Math.min(1,Math.sqrt(300/f)):0)}
function ampPart(d){const B=d.B;d.B=null;if(B)setTimeout(()=>{for(const k in B)try{B[k].disconnect()}catch(e){}},700)}
/* the tail: noise that opens over a third of a second and fades over several, the top sooner than the bottom, brought to unit power so that it is as loud as what goes in */
function ampTail(){const sr=ctx.sampleRate,n=Math.floor(5.5*sr),b=ctx.createBuffer(2,n,sr);for(let c=0;c<2;c++){const d=b.getChannelData(c);let l1=0,l2=0,e=0;
    for(let i=0;i<n;i++){const t=i/sr,k=1-Math.exp(-6.2832*(350+4200*Math.exp(-t/.8))/sr);l1+=k*((Math.random()*2-1)-l1);l2+=k*(l1-l2);const u=Math.min(1,t/.35),z=Math.min(1,(n-i)/(.8*sr));d[i]=l2*Math.sin(1.5708*u)**2*Math.exp(-t/1.7)*z*z;e+=d[i]*d[i]}
    const g=1/Math.sqrt(e);for(let i=0;i<n;i++)d[i]*=g}return b}
function ampBuild(){const g=v=>{const x=ctx.createGain();x.gain.value=v;return x},bq=(type,f,q)=>{const b=ctx.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;return b},osc=(f,phi)=>{const o=ctx.createOscillator();o.setPeriodicWave(waveAt(phi));o.frequency.value=f;o.start();return o};
  const A=am={in:g(0),lp:bq('lowpass',2000,.5),lp2:bq('lowpass',5000,.5),str:g(1),rot:g(0),mix:g(1),dry:g(1),hin:g(0),halo:g(0),hlp:bq('lowpass',2400,.5),hhp:bq('highpass',140,.5),cv:ctx.createConvolver(),wet:g(0),tail:g(TAILK)};
  A.cv.normalize=false;A.cv.buffer=ampTail();toneIn.connect(A.in);A.in.connect(A.lp);A.lp.connect(A.lp2);A.lp2.connect(A.str);A.str.connect(A.mix);A.lp2.connect(A.rot);
  /* the turning speaker: each side hears it from its own place, a third of a turn apart */
  const sp=ctx.createChannelSplitter(2),mg=ctx.createChannelMerger(2),lo=bq('lowpass',700,.5),hi=bq('highpass',700,.5),inv=g(-1),spH=ctx.createChannelSplitter(2);
  A.rot.connect(lo);A.rot.connect(hi);hi.connect(inv);lo.connect(sp);inv.connect(spH);
  for(const[S,hz,dl,am2]of [[spH,.68,.00048,.34],[sp,.57,.0002,.2]])for(let c=0;c<2;c++){const D=ctx.createDelay(.02),G=g(1),o=osc(hz,c*2.1),dd=g(-dl),gg=g(am2);D.delayTime.value=.0015;S.connect(D,c);D.connect(G);G.connect(mg,0,c);o.connect(dd);dd.connect(D.delayTime);o.connect(gg);gg.connect(G.gain)}
  mg.connect(A.mix);
  A.mix.connect(A.dry);A.dry.connect(gBus);A.mix.connect(A.hin);A.hin.connect(A.hhp);A.halo.connect(A.hlp);A.hlp.connect(A.hhp);A.hhp.connect(A.cv);A.cv.connect(A.tail);A.tail.connect(A.wet);A.wet.connect(gBus)}
const TAILK=.28;   /* the noise is dull, so where the tones are it is stronger than its whole: 11 to 12 dB from 80 to 300 Hz, 10 at 700, 5 at 2000 (measured over 24 draws). This takes that back */
function ampSet(){if(!ctx||!am)return;const t=ctx.currentTime,on=ampOn(),b=gBlur*Math.PI/2,hz=Math.min(gHz(),.45*ctx.sampleRate),S=(p,v,k)=>p.setTargetAtTime(v,t,k||.05);
  S(fzDry.gain,on?0:1,.03);S(am.in.gain,on?1:0,.03);S(gBus.gain,on?gOut():0,on?.03:.4);S(glG.gain,on?gCents()/2:0);
  S(am.lp.frequency,hz);S(am.lp2.frequency,Math.min(1.8*hz,.45*ctx.sampleRate));S(am.hlp.frequency,Math.min(1.2*hz,.45*ctx.sampleRate));
  S(am.str.gain,gA===2?0:1);S(am.rot.gain,gA===2?1:0);S(am.dry.gain,Math.max(.25,Math.cos(b)));S(am.hin.gain,on?Math.sin(b):0);S(am.halo.gain,on&&gA===1?.55+.45*gBlur:0);S(am.wet.gain,1);
  for(const d of dots)if(!d.k)ampTone(d)}
function ampPlace(){if(ctx&&am&&ampOn())gBus.gain.setTargetAtTime(gOut(),ctx.currentTime,.05)}
