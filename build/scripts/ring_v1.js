/* The drums of Drift ring, and its knocking kick.
   Four rings of steps turn together on the page's clock, sixteen steps to a bar: a giant one, and three smaller ones nested inside it, each riding on the last.
   Every ring holds a Euclidean rhythm, its hits spread as evenly round it as its steps allow, and every ring has an instrument of its own:
   a low skin on the giant ring, then a shaker, a block of wood, a snap.
   The rhythm is at some depth in that nest. It stays a lap at least (two bars at least, in a ring longer than that). Then, each time the ring it is in comes round, it may be thrown a ring further in or a ring back out,
   by a chance the page sets. Nested, every ring from the giant one down to the one it is in sounds; alone, only the one it is in.
   The skin and the wood are a few decaying partials each, tuned to the lowest and highest tones on the square; the shaker and the snap are filtered noise.
   Any ring can play one of Drift catch's hits in their place.
   The same class runs on the audio thread and, where that will not load, on the page thread. It keeps the name the page's loader expects. */
class Pads{
  constructor(sr){this.sr=sr;this.p={on:false,level:.7,kick:false,klev:.5,kf:55,mode:0,eject:.4,pull:.65,swing:.58,hold:false,lo:110,hi:880,grit:0,sb:1};
    this.rings=[[64,11,0,0],[16,9,2,0],[12,5,0,0],[10,3,0,0]];this.smp={};this.hc=0;this.hold=[0,0];this.mk();this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.out=[];
    this.d=1;this.since=0;this.ns=null;this.go=null;this.seed=0x2545f491;this.v=[];
    const dec=a=>a.map(t=>Math.exp(-1/(t*sr)));
    this.M0={r:[1,1.59,2.14,2.65],a:[1,.45,.28,.14],d:dec([.15,.08,.05,.035]),bd:Math.exp(-1/(.018*sr))};
    this.M2={r:[1,2.71,5.18],a:[1,.35,.18],d:dec([.045,.022,.011])};
    this.KD={p:Math.exp(-1/(.014*sr)),e:Math.exp(-1/(.075*sr))}}
  rnd(){let x=this.seed;x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed=x;return x/4294967296}
  /* each ring's hits: k of them spread over n steps, turned by r. The first is the ring's accent */
  mk(){this.pat=this.rings.map(([n,k,r])=>{const a=new Uint8Array(n);k=Math.min(k,n);for(let i=0;i<k;i++)a[(Math.floor(i*n/k)+r)%n]=i?1:2;return a})}
  set(o){if(o.clock)this.pend=o.clock;
    if(o.p){const was=this.p.on;for(const k in o.p)this.p[k]=o.p[k];if(this.p.on&&!was){this.since=0;this.out.push({d:this.d})}}
    if(o.rings){this.rings=o.rings;this.mk()}
    if(o.smp)this.smp[o.smp.b]=o.smp;
    /* a finger on the picture: the rhythm goes to that ring at once, and is left there for two bars at least after the finger lifts; and the ring's own sound is struck then and there */
    if(o.go!=null){this.d=Math.max(0,Math.min(3,o.go|0));this.since=-32}
    if(o.stay)this.since=-32;
    if(o.tap!=null&&this.p.on)this.hit(Math.max(0,Math.min(3,o.tap|0)),1)}
  /* when step s falls, in seconds: four steps to a kick, every second step late by the swing */
  when(s){const h=Math.floor(s/2);return this.tref+(h*.5+(s-2*h?this.p.swing*.5:0))/this.fb}
  hit(i,vel){const p=this.p,a=vel*(.88+.24*this.rnd())*p.level,acc=vel>.9,S=this.smp[this.rings[i][3]|0];
    /* a ring can be given one of Drift catch's hits in place of its own instrument: a recording of one, cut from a bar the page made */
    if(S){this.v.push({k:5,t:0,a:a*.55,s:S,pos:0,pan:[-.12,.32,-.36,.2][i]});return}
    if(i===0)this.v.push({k:0,t:0,a:a*.6,f:p.lo*(1+.006*(this.rnd()-.5)),ph:[0,0,0,0],e:[1,1,1,1],be:.45,lp:0,pan:-.12});
    else if(i===1)this.v.push({k:1,t:0,a:a*(acc?.4:.27),tau:acc?.05:.017,fc:6200+2600*this.rnd(),lp:0,bp:0,en:1,pan:.32});
    else if(i===2)this.v.push({k:2,t:0,a:a*.45,f:p.hi*(1+.008*(this.rnd()-.5)),ph:[0,0,0],e:[1,1,1],pan:-.36});
    else this.v.push({k:3,t:0,a:a*.9,fc:1300+500*this.rnd(),lp:0,bp:0,pan:.2})}
  step(s){const p=this.p,R=this.rings,md=(x,n)=>((x%n)+n)%n;
    /* the kick: short, round and dry, with a quick fall in pitch at its front, every second one a little softer */
    if(p.kick&&md(s,4)===0)this.v.push({k:4,t:0,a:p.klev*(md(s,8)?.8:1),f:p.kf,ph:0,pe:1,en:1});
    if(!p.on)return;
    {const N=Math.min(R[this.d][0],32);this.since++;   /* a ring longer than two bars is asked every two bars */
      if(!p.hold&&this.since>=N&&md(s,N)===0&&this.rnd()<p.eject){const dir=this.rnd()<p.pull?1:-1;let nd=this.d+dir;if(nd<0||nd>3)nd=this.d-dir;this.d=nd;this.since=0;this.out.push({d:nd})}}
    for(let i=0;i<4;i++){if(p.mode?i!==this.d:i>this.d)continue;const N=R[i][0],h=this.pat[i][md(s,N)];if(h)this.hit(i,h===2?1:.7)}}
  run(L,R,a,b){if(b<=a)return;const sr=this.sr,TAU=6.283185307;
    for(let q=this.v.length-1;q>=0;q--){const v=this.v[q],x=(((v.pan||0)+1)*.7853981634),gl=Math.cos(x)*1.4142,gr=Math.sin(x)*1.4142;let t=v.t,dead=false;
      if(v.k===0||v.k===2){const m=v.k?this.M2:this.M0,ph=v.ph,e=v.e,nm=ph.length,at=.001*sr;let be=v.be||0,lp=v.lp||0;
        for(let i=a;i<b;i++,t++){const w=TAU*v.f*(1+be)/sr;if(be)be*=m.bd;let y=0;for(let j=0;j<nm;j++){ph[j]+=w*m.r[j];e[j]*=m.d[j];y+=m.a[j]*e[j]*Math.sin(ph[j])}
          if(v.k===0){if(t<400){lp+=.12*((this.rnd()*2-1)*Math.exp(-t/(.004*sr))-lp);y+=lp*1.2}}else if(t<60)y+=(this.rnd()*2-1)*.5*(1-t/60);
          y*=v.a*(t<at?t/at:1);L[i]+=y*gl;R[i]+=y*gr}
        v.be=be;v.lp=lp;dead=t>(v.k?.35:.9)*sr}
      else if(v.k===1){const f=2*Math.sin(Math.PI*Math.min(v.fc,sr*.16)/sr),at=.0015*sr,dc=Math.exp(-1/(v.tau*sr));let lp=v.lp,bp=v.bp,en=v.en;
        for(let i=a;i<b;i++,t++){const n=this.rnd()*2-1,hp=n-lp-.8*bp;bp+=f*hp;lp+=f*bp;const env=t<at?t/at:(en*=dc),y=(hp*.6+bp*.4)*env*v.a;L[i]+=y*gl;R[i]+=y*gr}
        v.lp=lp;v.bp=bp;v.en=en;dead=en<1e-4}
      else if(v.k===3){const f=2*Math.sin(Math.PI*v.fc/sr);let lp=v.lp,bp=v.bp;
        for(let i=a;i<b;i++,t++){const ts=t/sr,env=ts<.01?Math.exp(-ts/.004):ts<.019?Math.exp(-(ts-.01)/.004):Math.exp(-(ts-.019)/.004)+.55*Math.exp(-(ts-.019)/.06);
          const n=this.rnd()*2-1,hp=n-lp-.4*bp;bp+=f*hp;lp+=f*bp;const y=bp*env*v.a;L[i]+=y*gl;R[i]+=y*gr}
        v.lp=lp;v.bp=bp;dead=t>.45*sr}
      else if(v.k===5){const S=v.s,n1=S.len-2,inc=S.rate*this.p.sb/sr,fo=S.len*.7;let pos=v.pos;
        for(let i=a;i<b;i++){if(pos>=n1){dead=true;break}const j=pos|0,fr=pos-j,e=(pos<S.pre?pos/S.pre:1)*(pos>fo?(S.len-pos)/(S.len-fo):1)*v.a;L[i]+=(S.L[j]+(S.L[j+1]-S.L[j])*fr)*e*gl;R[i]+=(S.R[j]+(S.R[j+1]-S.R[j])*fr)*e*gr;pos+=inc}
        v.pos=pos}
      else{const K=this.KD,at=.003*sr,hold=.03*sr;let ph=v.ph,pe=v.pe,en=v.en;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+1.9*pe)/sr;pe*=K.p;const env=t<at?t/at:t<hold?1:(en*=K.e),y=Math.tanh(1.7*Math.sin(ph)*env)*1.07*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.pe=pe;v.en=en;dead=en<2e-4}
      v.t=t;if(dead)this.v.splice(q,1)}}
  render(L,R,n,t0){const sr=this.sr;
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true;this.ns=null}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(!this.clocked||!(this.fb>0))return;
    if(this.ns==null||this.when(this.ns)<t0-.05){let s=Math.floor((t0-this.tref)*this.fb*4)-2;while(this.when(s)<t0)s++;this.ns=s}
    const t1=t0+n/sr;let i0=0;
    for(;;){const ts=this.when(this.ns);if(ts>=t1)break;const at=Math.max(i0,Math.min(n-1,Math.round((ts-t0)*sr)));this.run(L,R,i0,at);i0=at;this.step(this.ns);this.ns++}
    this.run(L,R,i0,n);
    /* grit, for all of it together: an old sampler's coarser clock and fewer bits as Grit rises, and a little drive */
    const gr=this.p.grit;if(gr>0){const hn=1+Math.floor(gr*6),qz=Math.pow(2,15-9*gr),dg=1+2.5*gr,dn=1/Math.tanh(dg),h=this.hold;
      for(let i=0;i<n;i++){if(this.hc<=0){h[0]=Math.round(L[i]*qz)/qz;h[1]=Math.round(R[i]*qz)/qz;this.hc=hn}this.hc--;L[i]=Math.tanh(h[0]*dg)*dn;R[i]=Math.tanh(h[1]*dg)*dn}}
    /* a soft ceiling */
    for(let i=0;i<n;i++){L[i]=Math.tanh(L[i]*1.1)/1.1;R[i]=Math.tanh(R[i]*1.1)/1.1}
  }
}
