/* The textures: one stream of short hits. The same code runs on the audio thread (a worklet) and, where that will not load, on the page thread.
   When: a Euclidean rhythm on a grid that cuts the kick interval, swung as on an MPC, with a chance amount that slides it toward hits falling at random at the same rate.
   What: each hit is a sine and a band of noise under one fast-decaying envelope. */
class Hits{
  /* Bjorklund's algorithm as Toussaint describes it: n steps, k of them hits, spread as evenly as possible */
  static euclid(k,n){
    n=Math.max(1,n|0);k=Math.max(0,Math.min(n,k|0));
    if(k===0)return new Array(n).fill(0);
    if(k===n)return new Array(n).fill(1);
    let a=[],b=[];for(let i=0;i<k;i++)a.push([1]);for(let i=0;i<n-k;i++)b.push([0]);
    do{const m=Math.min(a.length,b.length),na=[];for(let i=0;i<m;i++)na.push(a[i].concat(b[i]));const ra=a.slice(m),rb=b.slice(m);a=na;b=ra.length?ra:rb}while(b.length>1);
    const out=[];for(const s of a)for(const x of s)out.push(x);for(const s of b)for(const x of s)out.push(x);return out}
  /* -1 is a rest; 2, 1 and 0 are a low, a middle and a high hit. The kinds are Euclidean rhythms over the hits themselves:
     a quarter of them low, a quarter middle and set between the lows, the rest high. They turn with the pattern. */
  static pattern(k,n,rot){
    const e=Hits.euclid(k,n);n=e.length;k=0;for(const x of e)k+=x;
    const kind=new Array(k).fill(0);
    if(k>0){const kl=Math.max(1,Math.round(k/4)),lo=Hits.euclid(kl,k);for(let i=0;i<k;i++)if(lo[i])kind[i]=2;
      if(k>1){const off=Math.max(1,Math.round(k/(2*kl)));for(let i=0;i<k;i++)if(lo[i]){const j=(i+off)%k;if(kind[j]!==2)kind[j]=1}}}
    let h=0;const flat=e.map(x=>x?kind[h++]:-1),out=new Array(n);
    rot=(((rot|0)%n)+n)%n;for(let j=0;j<n;j++)out[j]=flat[(j+rot)%n];return out}
  /* swing as on an MPC: every second step plays late. sw is the share of each pair of steps given to the first one: 0.5 is straight, 2/3 a triplet, 0.75 the limit.
     It needs an even number of steps a kick, so that no late step falls on a kick. Where a step is a whole number of 96ths of a kick, the lag is rounded to them,
     as that machine's clock would, which makes 66% an exact triplet on sixteenths. Returns the lag as a share of one step. */
  static swingLag(sw,grid){if(!(sw>.5)||!Number.isInteger(grid)||grid%2)return 0;const x=2*Math.min(.75,sw)-1,tp=96/grid;return Number.isInteger(tp)&&tp>=12?Math.round(x*tp)/tp:x}
  /* size 0 to 1 gives the time constant of the decay, the pitch of the sine and the centre of the noise band */
  static tau(s){return Math.exp(-7.82+11.25*s-5.26*s*s)}
  static pitch(s){return Math.exp(8.52-8.27*s+3.66*s*s)}
  static band(s){const u=Math.max(0,s-.5);return Math.exp(9.21-1.84*s-9.4*u*u)}

  constructor(sr){
    this.sr=sr;const N=this.NV=64,F=()=>new Float64Array(N);
    this.p={on:false,tref:0,fb:1.72,base:220,grid:4,k:11,n:16,rot:0,loose:0,swing:.5,size:.55,variety:1,ring:.5,level:.7,kick:true,kickLvl:.7,kOct:2};
    this.pat=Hits.pattern(11,16,0);this.pn=16;this.pk=11;this.pr=0;this.dirty=true;this.rs=0x2545f491;
    this.on=new Uint8Array(N);this.wait=new Int32Array(N);this.left=new Int32Array(N);this.age=new Int32Array(N);this.atk=new Int32Array(N);
    this.d=F();this.dec=F();this.gL=F();this.gR=F();this.tA=F();this.nA=F();this.ph=F();this.w=F();this.gl=F();this.gd=F();this.p2=F();
    this.b0=F();this.a1=F();this.a2=F();this.z1=F();this.z2=F();
    this.pT=[];this.pK=[];this.pU=[];                 /* hits waiting for their moment */
    this.m=0;this.q=0;this.tp=Infinity;this.lastStepT=-1e9;this.lastKickT=-1e9;this.kv=0;
    this.stepDur=.145;this.comp=1;this.lam=0;this.was=false;this.fired=0;this.stolen=0;this.pend=null;this.clocked=false;this.lag=0;this.sdWas=0;this.trefWas=0}
  /* a clock change comes with the moment it takes hold, so the stream and the oscillators change together */
  set(o){for(const k in o){if(k==='clock')this.pend=o.clock;else{this.p[k]=o[k];if(k==='tref')this.clocked=true}}this.dirty=true}
  rnd(){let s=this.rs;s^=s<<13;s^=s>>>17;s^=s<<5;this.rs=s;return(s>>>0)/4294967296}
  stepT(m){return this.p.tref+m*this.stepDur+((m&1)?this.lag:0)}   /* when step m sounds: odd steps are the late ones */
  gauss(){let u=this.rnd();if(u<1e-9)u=1e-9;return Math.sqrt(-2*Math.log(u))*Math.cos(6.283185307179586*this.rnd())}

  /* work out the pattern and where the grid stands; called whenever a knob has moved */
  plan(t0,on){
    const p=this.p;this.dirty=false;
    const n=Math.max(1,Math.min(64,p.n|0)),k=Math.max(0,Math.min(n,p.k|0));
    if(n!==this.pn||k!==this.pk||p.rot!==this.pr){this.pat=Hits.pattern(k,n,p.rot);this.pn=n;this.pk=k;this.pr=p.rot}
    const same=this.was&&this.sdWas===1/(p.fb*p.grid)&&this.trefWas===p.tref;   /* the grid has not moved: carry on from the next step, so turning the swing never drops or doubles a hit */
    this.stepDur=1/(p.fb*p.grid);this.lag=Hits.swingLag(p.swing,p.grid)*this.stepDur;
    const rate=(k/n)/this.stepDur;
    this.comp=1/Math.sqrt(1+2*rate*Hits.tau(p.size));          /* many overlapping hits are each made quieter, so the level knob means the same everywhere */
    this.lam=p.loose*rate;
    if(!on){this.pT.length=this.pK.length=this.pU.length=0;this.was=false;return}
    if(!same){this.m=Math.ceil((t0-p.tref)*p.fb*p.grid-1e-9)-1;      /* one step back, because a late step may still be to come */
      while(this.stepT(this.m)<t0-1e-6||this.stepT(this.m)<=this.lastStepT+.25*this.stepDur)this.m++}
    this.sdWas=this.stepDur;this.trefWas=p.tref;
    this.q=Math.ceil((t0-p.tref)*p.fb-1e-9);
    while(p.tref+this.q/p.fb<=this.lastKickT+.25/p.fb)this.q++;
    this.tp=this.lam>0?Math.max(t0,p.tref)-Math.log(1-this.rnd())/this.lam:Infinity;this.was=true}

  /* start one hit. kind 3 is the kick, 2 1 0 are low, middle and high hits on the pattern, -1 is a hit that fell at random */
  voice(wait,kind,r){
    const p=this.p,sr=this.sr;let v;
    if(kind===3){v=this.kv;this.kv^=1}
    else{v=2;let best=9;for(let i=2;i<this.NV;i++){if(!this.on[i]){v=i;best=-1;break}if(this.d[i]<best){best=this.d[i];v=i}}if(best>=0)this.stolen++}
    let s,tau,f,ring,amp,pan,g,tg,p2;
    if(kind===3){s=1;tau=.16;f=p.base/Math.pow(2,p.kOct);ring=1;amp=1.3*p.kickLvl*p.kickLvl;pan=0;g=.6;tg=1/(.6*f);p2=0}
    else{
      let off=kind===2?.45:kind===1?0:kind===0?-.2:-.25+.7*Math.pow(r,3.5);off*=p.variety;   /* random hits: many small, few large */
      s=Math.min(1,Math.max(0,p.size+off));
      const rel=off>0?off/.45:off/.25;                         /* -1 to 1: how far this hit sits from the centre size */
      ring=Math.pow(Math.min(1,Math.max(0,p.ring)),rel>0?1-.9*rel:1-2.5*rel);   /* bigger hits lean to pitch, smaller ones to noise; the two ends of the knob stay pure */
      tau=Hits.tau(s);
      f=Hits.pitch(s);{const x=Math.log2(f/p.base),a=Math.round(x),b=Math.round(x-.585)+.585;f=p.base*Math.pow(2,Math.abs(x-a)<=Math.abs(x-b)?a:b)}   /* the base, its fifth, and their octaves */
      const u=Math.min(1,Math.max(0,(s-.55)/.45)),big=u*u*(3-2*u);g=.9*big;tg=Math.min(.03,.25*tau);p2=.3*(1-big);
      amp=p.level*p.level*this.comp*Math.pow(10,(rel>0?3*rel:9*rel)/20);
      pan=kind===2?0:kind===1?-.12:kind===0?.22:.9*(2*this.rnd()-1)}
    const fn=Math.min(.45*sr,Hits.band(s)),w0=6.283185307179586*fn/sr,al=Math.sin(w0)/1.8,a0=1+al;
    this.b0[v]=al/a0;this.a1[v]=-2*Math.cos(w0)/a0;this.a2[v]=(1-al)/a0;this.z1[v]=0;this.z2[v]=0;
    this.nA[v]=(1-ring)*1.25/Math.sqrt(Math.max(.02,Math.min(1,(1.5708*fn/.9)/(sr/2))));this.tA[v]=ring;
    const th=(pan+1)*.7853981633974483;this.gL[v]=amp*Math.cos(th);this.gR[v]=amp*Math.sin(th);
    this.ph[v]=0;this.w[v]=6.283185307179586*f/sr;this.gl[v]=g;this.gd[v]=Math.exp(-1/(tg*sr));this.p2[v]=p2;
    this.d[v]=1;this.dec[v]=Math.exp(-1/(tau*sr));this.left[v]=Math.ceil(6.2*tau*sr)+1;this.age[v]=0;
    this.atk[v]=Math.max(2,Math.round(Math.min(kind===3?.006:.0015,.4*tau)*sr));this.wait[v]=wait;this.on[v]=1;this.fired++}

  /* fill n frames that begin at time t0, in seconds on the audio clock */
  render(L,R,n,t0){
    const p=this.p,sr=this.sr,t1=t0+n/sr;
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(this.pend&&t1>this.pend.at){p.tref=this.pend.tref;p.fb=this.pend.fb;this.pend=null;this.clocked=true;this.dirty=true}
    const on=p.on&&this.clocked;
    if(this.dirty||on!==this.was)this.plan(t0,on);
    if(on){
      const sd=this.stepDur,look=p.loose>0?Math.min(.5*sd,.25):0;
      let tm=this.stepT(this.m);
      if(tm<t0-sd){this.m=Math.ceil((t0-p.tref)/sd-1e-9);tm=this.stepT(this.m)}
      for(let c=0;tm<t1+look&&c<8192;c++){
        const kind=this.pat[((this.m%this.pn)+this.pn)%this.pn];
        if(kind>=0&&tm>=t0-sd&&(p.loose<=0||this.rnd()>=p.loose)){
          let t=tm<t0?t0:tm;if(look>0){const j=this.gauss()*.25*p.loose*sd;t+=Math.max(-look,Math.min(look,j))}
          this.pT.push(t);this.pK.push(kind);this.pU.push(0)}
        this.lastStepT=tm;this.m++;tm=this.stepT(this.m)}
      for(let c=0;this.tp<t1&&c<8192;c++){this.pT.push(this.tp);this.pK.push(-1);this.pU.push(this.rnd());this.tp-=Math.log(1-this.rnd())/this.lam}
      let tk=p.tref+this.q/p.fb;
      if(tk<t0-1/p.fb){this.q=Math.ceil((t0-p.tref)*p.fb-1e-9);tk=p.tref+this.q/p.fb}
      while(tk<t1){if(p.kick&&tk>=t0-1e-4){this.pT.push(tk);this.pK.push(3);this.pU.push(0)}this.lastKickT=tk;this.q++;tk=p.tref+this.q/p.fb}
    }
    for(let i=this.pT.length-1;i>=0;i--){const t=this.pT[i];if(t<t1){
      const w=Math.max(0,Math.min(n-1,Math.round((t-t0)*sr)));this.voice(w,this.pK[i],this.pU[i]);
      const z=this.pT.length-1;this.pT[i]=this.pT[z];this.pK[i]=this.pK[z];this.pU[i]=this.pU[z];this.pT.pop();this.pK.pop();this.pU.pop()}}
    let rs=this.rs;
    for(let v=0;v<this.NV;v++){
      if(!this.on[v])continue;
      let i=this.wait[v];if(i>=n){this.wait[v]=i-n;continue}this.wait[v]=0;
      let d=this.d[v],ph=this.ph[v],gl=this.gl[v],z1=this.z1[v],z2=this.z2[v],age=this.age[v],left=this.left[v];
      const dec=this.dec[v],gL=this.gL[v],gR=this.gR[v],tA=this.tA[v],nA=this.nA[v],w=this.w[v],gd=this.gd[v],p2=this.p2[v],b0=this.b0[v],a1=this.a1[v],a2=this.a2[v],atk=this.atk[v];
      for(;i<n&&left>0;i++,left--,age++){
        let x=0;
        if(tA>0){x=tA*(p2>0?Math.sin(ph)+p2*d*Math.sin(1.593*ph):Math.sin(ph));ph+=w*(1+gl);gl*=gd}
        if(nA>0){rs^=rs<<13;rs^=rs>>>17;rs^=rs<<5;const u=(rs|0)*4.656612875245797e-10,y=b0*u+z1;z1=z2-a1*y;z2=-b0*u-a2*y;x+=nA*y}
        x*=age<atk?d*(age+1)/atk:d;d*=dec;
        L[i]+=gL*x;R[i]+=gR*x}
      if(left<=0)this.on[v]=0;
      this.d[v]=d;this.ph[v]=ph;this.gl[v]=gl;this.z1[v]=z1;this.z2[v]=z2;this.age[v]=age;this.left[v]=left}
    this.rs=rs}
}
