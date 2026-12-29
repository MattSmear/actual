/* The three rings of Drift bliss strike: a kick, a bass and a stab.
   Three rings of steps turn together on the page's clock, sixteen steps to a bar. Each holds a Euclidean rhythm, its hits spread as evenly round it as its steps allow, and each has one sound.
   The kick is the short, round, dry one, with a quick fall in pitch at its front. The bass is the lowest tone on the square, brought down by whole octaves until it lies between 55 and 110 Hz, or it walks up through the tones and back, one a hit, the whole chord brought down with it so the walk keeps the chord's shape.
   The stab sits in a register of its own whatever the base: the chord is moved by whole octaves until its lowest tone lies where the register says.
   The stab strikes the tones as one chord that fades, each with a second tone inside it that fades faster, which is what makes a bell or an electric piano; or it strikes one tone a hit.
   Kick and bass go out on the first pair of channels, the stab on the second pair, so the page can give the stab more of the room.
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Rings{
  constructor(sr){this.sr=sr;this.p={on:false,kick:false,klev:.5,kf:55,blev:.8,slev:.8,swing:.5,fs:[110],oct:2,len:.45};
    this.rg=[[16,4,0,0],[16,3,0,0],[16,2,4,0]];this.mk();this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.ns=null;this.seed=0x2545f491;this.v=[];this.wk=[0,0,0];this.side=1;
    this.KP=Math.exp(-1/(.014*sr));this.KE=Math.exp(-1/(.075*sr));this.BD=Math.exp(-1/(.22*sr));this.SI=Math.exp(-1/(.05*sr));this.RL=Math.exp(-1/(.006*sr));this.BR=Math.exp(-1/(.012*sr));
    /* one turn of a sine, looked up: a chord of six tones, four deep, is a great many sines a second */
    this.T=new Float32Array(4098);for(let i=0;i<4098;i++)this.T[i]=Math.sin(6.283185307*i/4096)}
  rnd(){let x=this.seed;x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed=x;return x/4294967296}
  /* each ring's hits: k of them spread over n steps, turned by r. The first is the ring's accent */
  mk(){const E=([n,k,r])=>{const a=new Uint8Array(n);k=Math.min(k,n);for(let i=0;i<k;i++)a[(Math.floor(i*n/k)+r)%n]=i?1:2;return a};this.pat=this.rg.map(E)}
  set(o){if(o.clock)this.pend=o.clock;
    if(o.p)for(const k in o.p)this.p[k]=o.p[k];
    if(o.rings){this.rg=o.rings.map(q=>q.slice());this.mk()}
    /* a finger on a ring's row: its sound is struck then and there */
    if(o.tap!=null)this.hit(Math.max(0,Math.min(2,o.tap|0)),1,true)}
  /* when step s falls, in seconds: four steps to a kick, every second step late by the swing */
  when(s){const h=Math.floor(s/2);return this.tref+(h*.5+(s-2*h?this.p.swing*.5:0))/this.fb}
  hit(i,vel,tap){const p=this.p,a=vel*(.9+.2*this.rnd());
    if(i===0){this.v.push({k:0,t:0,a:vel*(p.klev||(tap?.5:0)),f:p.kf,ph:0,pe:1,en:1});return}
    const fs=p.fs&&p.fs.length?p.fs:[110],ns=fs.length,per=Math.max(1,2*ns-2),x=this.wk[i]++%per,one=fs[x<ns?x:per-x];
    const f0=fs[0]>1?fs[0]:110;
    if(i===1){if(!(p.blev>0))return;let dn=1;while(f0*dn>=110)dn/=2;while(f0*dn<55)dn*=2;let f=(this.rg[1][3]?one:f0)*dn;while(f>=220)f/=2;   /* a note of the walk that would climb past 220 Hz comes down an octave */
      for(const v of this.v)if(v.k===1)v.rel=1;   /* the bass is one voice: a new note lets the last one go */
      this.v.push({k:1,t:0,a:a*.42*p.blev,f,ph:0,pe:1,en:1,rel:0});return}
    if(!(p.slev>0))return;
    /* register 0 is as the tones; 1, 2 and 3 put the chord's lowest tone in 110 to 220, 220 to 440 or 440 to 880 Hz */
    let up=1;const o=Math.max(0,Math.min(3,p.oct|0));if(o){const lo=55*Math.pow(2,o);while(f0*up<lo)up*=2;while(f0*up>=2*lo)up/=2}
    const list=(this.rg[2][3]?[one]:fs).map(f=>f*up);
    /* four stabs at once at most: the oldest lets go, quickly, without a click */
    let n=0;for(const v of this.v)if(v.k===2&&!v.rel)n++;if(n>=4){const o=this.v.find(v=>v.k===2&&!v.rel);if(o)o.rel=1}
    this.side=-this.side;
    this.v.push({k:2,t:0,a:a*.36*p.slev/Math.sqrt(list.length),f:list,ph:list.map(()=>0),pm:list.map(()=>0),en:1,ei:1,dc:Math.exp(-1/(Math.max(.05,Math.min(3,p.len))*this.sr)),pan:.26*this.side,rel:0})}
  step(s){const p=this.p,md=(x,n)=>((x%n)+n)%n;if(!p.on)return;
    for(let i=0;i<3;i++){if(i===0&&!p.kick)continue;const h=this.pat[i][md(s,this.rg[i][0])];if(!h)continue;
      /* the kick: the ring's first hit and every one on the half bar at full strength, the rest a little softer */
      this.hit(i,i===0?(h===2||md(s,8)===0?1:.8):(h===2?1:.8))}}
  run(L,R,SL,SR,a,b){if(b<=a)return;const sr=this.sr,TAU=6.283185307;
    for(let q=this.v.length-1;q>=0;q--){const v=this.v[q];let t=v.t,dead=false;
      if(v.k===0){const at=.003*sr,hold=.03*sr,KP=this.KP,KE=this.KE;let ph=v.ph,pe=v.pe,en=v.en;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+1.9*pe)/sr;pe*=KP;const env=t<at?t/at:t<hold?1:(en*=KE),y=Math.tanh(1.7*Math.sin(ph)*env)*1.07*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.pe=pe;v.en=en;dead=en<2e-4}
      else if(v.k===1){const at=.004*sr,dc=v.rel?this.BR:this.BD,dp=this.KP;let ph=v.ph,en=v.en,pe=v.pe;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+.02*pe)/sr;pe*=dp;const env=(t<at?t/at:1)*(en*=dc),y=Math.tanh(1.6*(Math.sin(ph)+.35*Math.sin(2*ph))*env)*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.en=en;v.pe=pe;dead=en<3e-4}
      else{const x=(v.pan+1)*.7853981634,gl=Math.cos(x)*1.4142,gr=Math.sin(x)*1.4142,at=.003*sr,dc=v.rel?this.RL:v.dc,di=this.SI,ph=v.ph,pm=v.pm,nt=ph.length,f=v.f,T=this.T;let en=v.en,ei=v.ei;
        /* phases are kept in turns, not radians, so the table can be read straight off them */
        for(let i=a;i<b;i++,t++){const env=(t<at?t/at:1)*(en*=dc);ei*=di;const dx=.2228*ei;let y=0;
          for(let j=0;j<nt;j++){const w=f[j]/sr;let c=ph[j]+w;if(c>=1)c-=1;ph[j]=c;
            if(dx>2e-4){let m=pm[j]+2*w;if(m>=1)m-=1;pm[j]=m;const um=m*4096,km=um|0;c+=dx*(T[km]+(T[km+1]-T[km])*(um-km));c-=Math.floor(c)}
            const u=c*4096,k=u|0;y+=T[k]+(T[k+1]-T[k])*(u-k)}
          y*=env*v.a;SL[i]+=y*gl;SR[i]+=y*gr}
        v.en=en;v.ei=ei;dead=en<1e-3}
      v.t=t;if(dead)this.v.splice(q,1)}}
  render(L,R,n,t0,SL,SR){const sr=this.sr,two=!!SL&&SL!==L;if(!two){SL=L;SR=R}
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true;this.ns=null}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}if(two)for(let i=0;i<n;i++){SL[i]=0;SR[i]=0}
    if(!this.clocked||!(this.fb>0))return;
    if(this.ns==null||this.when(this.ns)<t0-.05){let s=Math.floor((t0-this.tref)*this.fb*4)-2;while(this.when(s)<t0)s++;this.ns=s}
    const t1=t0+n/sr;let i0=0;
    for(;;){const ts=this.when(this.ns);if(ts>=t1)break;const at=Math.max(i0,Math.min(n-1,Math.round((ts-t0)*sr)));this.run(L,R,SL,SR,i0,at);i0=at;this.step(this.ns);this.ns++}
    this.run(L,R,SL,SR,i0,n);
    /* a soft ceiling */
    for(let i=0;i<n;i++){L[i]=Math.tanh(L[i]*1.1)/1.1;R[i]=Math.tanh(R[i]*1.1)/1.1}
    if(two)for(let i=0;i<n;i++){SL[i]=Math.tanh(SL[i]*1.1)/1.1;SR[i]=Math.tanh(SR[i]*1.1)/1.1}
  }
}
