/* Two simulated guitars, one to each side, with a string for each tone on the square.
   A string is a loop of delay one cycle of its note long, with a little of the top taken off each time round, the way Karplus and Strong made one:
   a pick fills the loop with a burst of noise, and the loop turns the burst into a note that rings and darkens.
   Each string is picked on its own count of kicks, taken from the page's clock, so a strum is six counts a few thousandths of a second apart.
   The picks can be put on a ring instead: a Euclidean rhythm, strummed, or picked a string at a time.
   Both guitars lean on a tremolo arm. All the strings of a guitar go flat together and come back once in so many bars, the second guitar a third of a cycle
   behind the first, so the two are seldom in tune with each other.
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Strings{
  constructor(sr){this.sr=sr;this.on=false;this.spec=null;this.alt=false;this.cents=0;this.gper=2;this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.fresh=false;
    this.ring=null;this.seed=[0x9e3779b9,0x51ed270b];this.gs=[[],[]];this.tmp=new Float32Array(8192);this.gl=[1,1]}
  rnd(g){let x=this.seed[g];x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed[g]=x;return x/2147483648-1}
  set(o){if(o.clock)this.pend=o.clock;
    if(o.p){if(o.p.on!=null){if(o.p.on&&!this.on)this.fresh=true;this.on=o.p.on}if(o.p.cents!=null)this.cents=o.p.cents;if(o.p.gper!=null)this.gper=o.p.gper}
    if(o.str){this.spec=o.str;this.alt=!!o.alt;this.ring=o.ring||null;this.fresh=true}}
  /* the kick count at which string s of guitar g is next picked: every P kicks, a down stroke at off and, where strokes alternate, an up stroke at up */
  kAt(s,g){const r=this.ring;if(r){const st=this.stepOf(s.j);return st/4+(st&1?s.up:s.off)+g*.007*this.fb}return s.j*s.P+(this.alt&&(s.j&1)?s.up:s.off)+g*.007*this.fb}
  /* On a ring the picks fall on the ring's hits: so many of them spread over so many steps, four steps to a kick, round and round. The hand keeps going down and up in sixteenths, as a strumming hand does,
     so a hit on an even step is a down stroke and one on an odd step an up stroke. Pick j of a ring falls on this step */
  stepOf(j){const r=this.ring,L=r.hs.length,lap=Math.floor(j/L);return lap*r.n+r.hs[j-lap*L]}
  sync(s,g,K){const r=this.ring;s.j=r?(Math.floor(K*4/r.n)-1)*r.hs.length:Math.floor((K-Math.max(s.off,s.up))/s.P)-1;while(this.kAt(s,g)<K-1e-9)s.j++}
  /* strummed, every string is picked at every hit. Picked one at a time, each hit takes the next string, up through them and back down, the second guitar starting from the top */
  mine(s,g){const r=this.ring;if(!r||!r.arp)return true;const ns=Math.max(1,r.ns|0),p=Math.max(1,2*ns-2),x=((s.j%p)+p)%p,rk=x<ns?x:p-x;return(g?ns-1-rk:rk)===s.rank}
  /* how far the arm has the guitar's pitch, as a ratio, at a kick count */
  arm(g,K){const x=K/(4*this.gper)+g*.31;return Math.pow(2,-this.cents*(g?.85:1)*(.5-.5*Math.cos(6.283185307*x))/1200)}
  pick(s,g){const b=s.b,M=b.length-1,N=Math.max(8,Math.min(8000,Math.round(this.sr/(s.fc*this.gl[g])))),pos=Math.max(1,Math.round(N*.26)),t=this.tmp;
    const r=this.ring,st=r?this.stepOf(s.j):0,onK=r?(st&3)===0:s.P>=1||Math.abs(s.j*s.P-Math.round(s.j*s.P))<1e-6,up=r?(st&1)===1:this.alt&&(s.j&1),lead=r&&((s.j%r.hs.length)+r.hs.length)%r.hs.length===0,
      vel=(r?(lead?1:onK?.88:.7):(onK?1:.72))*(up?.85:1)*(1+.1*this.rnd(g)),a=1-Math.exp(-6.2832*s.fc*(.6+1.4*vel)/this.sr);   /* a plucked string has less in each harmonic the higher it is, and a soft pick less still */
    let lp=0,m=0;for(let k=0;k<N;k++){lp+=a*(this.rnd(g)-lp);t[k]=lp;m+=lp}m/=N;
    /* the pick is a quarter of the way along the string, toward the neck, which takes out every fourth harmonic and leaves the low ones full */
    let e=0;for(let k=N-1;k>=0;k--){t[k]=(t[k]-m)-(t[(k-pos+N)%N]-m);e+=t[k]*t[k]}
    const sc=.4*vel/Math.sqrt(e/N+1e-12),w=s.w;for(let k=0;k<N;k++){const i=(w-N+k)&M;b[i]=b[i]*.3+t[k]*sc}
    s.z=b[(w-N-1)&M];s.pk=1}
  render(L,R,n,t0){
    const sr=this.sr;
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true;this.fresh=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(!this.clocked||!(this.fb>0)||!this.spec)return;
    const K0=(t0-this.tref)*this.fb,dK=this.fb/sr;
    if(this.fresh){this.fresh=false;
      for(let g=0;g<2;g++){const a=this.gs[g];a.length=Math.min(a.length,this.spec.length);
        this.spec.forEach((q,i)=>{let s=a[i];if(!s)s=a[i]={b:new Float32Array(8192),w:0,z:0,fc:q[0],pk:0,j:0};
          s.f=Math.max(12,q[0]);s.vol=q[1];s.P=Math.max(.01,q[2]);s.off=q[3];s.up=q[4];s.rank=q[5]|0;s.rho=Math.pow(10,-3/(s.f*6));
          this.sync(s,g,K0)})}}
    for(let g=0;g<2;g++){const out=g?R:L,r0=this.arm(g,K0),dr=(this.arm(g,K0+n*dK)-r0)/n;this.gl[g]=r0;
      for(const s of this.gs[g]){let i=0;
        while(i<n){let end=n;
          if(this.on&&!(this.ring&&!this.ring.hs.length)){const m=Math.ceil((this.kAt(s,g)-K0)/dK);
            if(m<i-4096){this.sync(s,g,K0+i*dK);continue}   /* far behind the clock: skip to now sooner than pick the lot */
            if(m<=i){if(this.mine(s,g))this.pick(s,g);s.j++;continue}if(m<n)end=m}
          if(s.pk>1e-5){const b=s.b,M=b.length-1,sh=.3,rho=s.rho,vol=s.vol*.4,ft=s.f;let w=s.w,z=s.z,fc=s.fc,pk=s.pk;
            for(;i<end;i++){fc+=(ft-fc)*.0015;
              const x=w-sr/(fc*(r0+dr*i))+sh,xi=Math.floor(x),v0=b[xi&M],v=v0+(b[(xi+1)&M]-v0)*(x-xi),y=rho*(v+(z-v)*sh);
              z=v;b[w&M]=y;w++;out[i]+=y*vol;const ay=y<0?-y:y;pk=ay>pk?ay:pk*.99995}
            s.w=w&M;s.z=z;s.fc=fc;s.pk=pk;if(pk<=1e-5){b.fill(0);s.z=0}}
          else{s.fc=s.f;s.w=(s.w+end-i)&8191;i=end}}}}
  }
}
