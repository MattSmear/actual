/* A drum sampler of 1987, for the guitars to be heard through, as if a bar of them had been sampled into it and played back.
   `amt` at 0 passes the sound untouched. Over the first quarter of its travel the sampler comes in: twelve bits, and a clock of 26,040 samples a second with each sample held until the next and nothing to smooth the steps,
   so the top of the sound folds back as grain, and the quiet tail of a note, which has only a few of the twelve bits left to it, breaks into steps. Past a quarter the clock falls, to 12,000 a second at the top:
   what was heard when a record was sampled fast and played back slow to save memory. After the sampler there is a filter that opens with the loudness of what passes and closes as it fades, as that machine's first outputs had.
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Sp12{
  constructor(sr){this.sr=sr;this.amt=0;this.cur=0;this.ph=1;this.h=[0,0];this.p=[0,0,0,0];this.o=[0,0,0,0];this.env=0}
  set(o){if(o&&o.amt!=null)this.amt=Math.max(0,Math.min(1,+o.amt||0))}
  run(iL,iR,oL,oR,n){const sr=this.sr;
    if(!iL){for(let i=0;i<n;i++){oL[i]=0;oR[i]=0}return}
    if(!iR)iR=iL;
    if(this.amt<=0&&this.cur<2e-4){this.cur=0;this.ph=1;for(let i=0;i<n;i++){oL[i]=iL[i];oR[i]=iR[i]}return}
    const c0=this.cur,c1=c0+(this.amt-c0)*(1-Math.exp(-n/(sr*.04))),w0=Math.min(1,c0*4),w1=Math.min(1,c1*4);this.cur=c1;
    const fsp=26040*Math.pow(2,-1.12*Math.max(0,(c1-.25)/.75)),inc=fsp/sr,ca=1-Math.exp(-6.2832*.42*fsp/sr),K=6.2832/sr,G=1,h=this.h,p=this.p,o=this.o;let ph=this.ph,env=this.env;
    for(let i=0;i<n;i++){const xl=iL[i],xr=iR[i],wet=w0+(w1-w0)*i/n;
      /* the way in: a filter a little under half the sampler's clock, then a sample taken on each tick of that clock and rounded to twelve bits */
      p[0]+=ca*(xl-p[0]);p[1]+=ca*(p[0]-p[1]);p[2]+=ca*(xr-p[2]);p[3]+=ca*(p[2]-p[3]);
      ph+=inc;if(ph>=1){ph-=1;const a=p[1]*G,b=p[3]*G;h[0]=Math.round((a>1?1:a<-1?-1:a)*2047)/2047/G;h[1]=Math.round((b>1?1:b<-1?-1:b)*2047)/2047/G}
      /* the way out: the held samples through a filter that follows their loudness, quick to open and slow to close */
      const a=(h[0]<0?-h[0]:h[0])+(h[1]<0?-h[1]:h[1]);env+=(a>env?.3:.00011)*(a-env);
      const cf=1-Math.exp(-K*(2200+9000*(env*4>1?1:env*4)));o[0]+=cf*(h[0]-o[0]);o[1]+=cf*(o[0]-o[1]);o[2]+=cf*(h[1]-o[2]);o[3]+=cf*(o[2]-o[3]);
      oL[i]=xl+(o[1]-xl)*wet;oR[i]=xr+(o[3]-xr)*wet}
    this.ph=ph;this.env=env}
}
