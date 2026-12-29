/* The drummer of Drift monotone. One figure, played without change for as long as the page sounds.
   The figure is written the way Jaki Liebezeit wrote his: in dots and dashes. A dot is one stroke with one hand and lasts one unit. A dash is two strokes
   with the same hand and lasts two units; its second stroke is softer than its first, down to nothing. The hands take the dots and dashes in turn, left, right,
   left, right. A stroke may be accented only when it follows a dash. The page makes the figure and sends it here as rows, one entry to a unit:
   h, the hand (0 left, 1 right); l, the stroke (1 the soft second stroke of a dash, 2 a plain stroke, 3 an accent); k, a kick; b, a bass note (1 the low tone, 2 the next one up).
   A figure with an odd number of dots and dashes comes round with the hands changed over, so its rows run for two passes.
   Units are steps of the page's clock, four to a kick, or two to a kick at half speed.
   The drums are tuned to the tones: the low tom is the lowest tone on the square brought into 82 to 165 Hz, the high tom a fifth above it.
   The drummer listens: `lean` says how far the tones and guitars are above or below their usual level, and the plain and soft strokes come up or fall back with it.
   The accents, the kick and the figure itself never change.
   Kick, bass and drums go out on the first pair of channels, the bell on the second pair, so the page can give the bell more of the room.
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Rings{
  constructor(sr){this.sr=sr;this.p={on:false,kick:false,klev:.5,kf:55,blev:.8,slev:.8,dlev:.7,swing:.5,fs:[110],oct:2,len:.45,kit:0,lean:.5,sec:.35,spd:1,bev:2,kmode:0};
    this.F={n:16,m:16,h:new Array(16).fill(-1),l:new Array(16).fill(0),k:new Array(16).fill(0),b:new Array(16).fill(0)};
    this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.ns=null;this.seed=0x2545f491;this.nz=0x1234567;this.v=[];this.side=1;
    this.KP=Math.exp(-1/(.014*sr));this.KE=Math.exp(-1/(.075*sr));this.BD=Math.exp(-1/(.22*sr));this.SI=Math.exp(-1/(.05*sr));this.RL=Math.exp(-1/(.006*sr));this.BR=Math.exp(-1/(.012*sr));this.TP=Math.exp(-1/(.03*sr));
    /* one turn of a sine, looked up: a chord of six tones, four deep, is a great many sines a second */
    this.T=new Float32Array(4098);for(let i=0;i<4098;i++)this.T[i]=Math.sin(6.283185307*i/4096)}
  rnd(){let x=this.seed;x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed=x;return x/4294967296}
  set(o){if(o.clock)this.pend=o.clock;
    if(o.p)for(const k in o.p)this.p[k]=o.p[k];
    if(o.fig&&o.fig.m>0&&o.fig.h&&o.fig.h.length===o.fig.m)this.F=o.fig;
    /* a finger on a hand's row: that hand strikes, accented, then and there */
    if(o.tap!=null){if(o.tap===2)this.kick(1,true);else this.drum(o.tap?1:0,3)}}
  /* when step s falls, in seconds: four steps to a kick, every second step late by the swing */
  when(s){const h=Math.floor(s/2);return this.tref+(h*.5+(s-2*h?this.p.swing*.5:0))/this.fb}
  f0(){const fs=this.p.fs;return fs&&fs.length&&fs[0]>1?fs[0]:110}
  kick(vel,tap){const p=this.p;this.v.push({k:0,t:0,a:vel*(p.klev||(tap?.5:0)),f:p.kf,ph:0,pe:1,en:1})}
  bass(which,vel){const p=this.p;if(!(p.blev>0))return;const fs=p.fs&&p.fs.length?p.fs:[110],f0=this.f0();let dn=1;while(f0*dn>=110)dn/=2;while(f0*dn<55)dn*=2;
    let f=(which===2&&fs.length>1?fs[1]:f0)*dn;while(f>=220)f/=2;
    for(const v of this.v)if(v.k===1)v.rel=1;   /* the bass is one voice: a new note lets the last one go */
    this.v.push({k:1,t:0,a:vel*(.9+.2*this.rnd())*.42*p.blev,f,ph:0,pe:1,en:1,rel:0})}
  bell(){const p=this.p;if(!(p.slev>0))return;const fs=p.fs&&p.fs.length?p.fs:[110],f0=this.f0();
    /* register 0 is as the tones; 1, 2 and 3 put the chord's lowest tone in 110 to 220, 220 to 440 or 440 to 880 Hz */
    let up=1;const o=Math.max(0,Math.min(3,p.oct|0));if(o){const lo=55*Math.pow(2,o);while(f0*up<lo)up*=2;while(f0*up>=2*lo)up/=2}
    const list=fs.map(f=>f*up);let n=0;for(const v of this.v)if(v.k===2&&!v.rel)n++;if(n>=4){const o=this.v.find(v=>v.k===2&&!v.rel);if(o)o.rel=1}
    this.side=-this.side;
    this.v.push({k:2,t:0,a:(.9+.2*this.rnd())*.36*p.slev/Math.sqrt(list.length),f:list,ph:list.map(()=>0),pm:list.map(()=>0),en:1,ei:1,dc:Math.exp(-1/(Math.max(.05,Math.min(3,p.len))*this.sr)),pan:.26*this.side,rel:0})}
  /* one stroke of one hand. c is 1 for the soft second stroke of a dash, 2 for a plain stroke, 3 for an accent */
  drum(hand,c){const p=this.p,sr=this.sr;if(!(p.dlev>0))return;const lean=Math.max(0,Math.min(1,p.lean)),plain=.3+.34*lean,lv=c===3?1:c===2?plain:plain*Math.max(0,Math.min(1,p.sec))*(.55+.9*lean);
    if(lv<.004)return;const a=lv*p.dlev*(.94+.12*this.rnd()),x=((hand?.3:-.3)+1)*.7853981634,gl=Math.cos(x)*1.4142,gr=Math.sin(x)*1.4142,kit=p.kit|0,lp=f=>1-Math.exp(-6.283185307*f/sr),dc=t=>Math.exp(-1/(t*sr));
    if(kit===0){let f=this.f0();while(f>=164.8)f/=2;while(f<82.4)f*=2;if(hand)f*=1.5;
      this.v.push({k:3,t:0,a:a*.5,f,ph:0,pe:1,en:1,dc:dc((hand?.11:.15)*(c===3?1.25:c===1?.6:1)),gl,gr,bend:c===3?.5:.3});return}
    if(hand){/* the right hand on the hat: tight, and a little open on an accent */
      this.v.push({k:4,t:0,a:a*.34,an:1,dn:dc(c===3?.045:c===1?.01:.017),lc:lp(8000+5000*lean),hc:lp(6500),z1:0,z2:0,z3:0,en:1,ba:0,bf:0,bd:0,eb:0,ph:0,gl,gr});return}
    if(kit===1){/* the left hand on the rim */
      this.v.push({k:4,t:0,a:a*.4,an:.7,dn:dc(.004),lc:lp(9000),hc:lp(1800),z1:0,z2:0,z3:0,en:1,ba:.9,bf:c===3?540:500,bd:dc(c===1?.01:.018),eb:1,ph:0,gl,gr});return}
    /* the left hand on the snare, with brushes */
    this.v.push({k:4,t:0,a:a*.42,an:.9,dn:dc(c===3?.075:c===1?.025:.045),lc:lp(5500+3000*lean),hc:lp(900),z1:0,z2:0,z3:0,en:1,ba:c===3?.5:.25,bf:185,bd:dc(.04),eb:1,ph:0,gl,gr})}
  step(s){const p=this.p,F=this.F,md=(x,n)=>((x%n)+n)%n;if(!p.on)return;const sp=p.spd>1?2:1;if(md(s,sp))return;const us=Math.floor(s/sp),u=md(us,F.m);
    const every=(p.kmode|0)===1,kv=every?(md(us,4)?0:md(us,16)?.8:1):F.k[u];
    if(kv){if(p.kick)this.kick(kv);this.bass(every?1:(F.b[u]||1),kv)}
    if(p.bev>0&&md(us,F.n)===0&&md(Math.floor(us/F.n),p.bev|0)===0)this.bell();
    if(F.l[u])this.drum(F.h[u]?1:0,F.l[u])}
  run(L,R,SL,SR,a,b){if(b<=a)return;const sr=this.sr,TAU=6.283185307;
    for(let q=this.v.length-1;q>=0;q--){const v=this.v[q];let t=v.t,dead=false;
      if(v.k===0){const at=.003*sr,hold=.03*sr,KP=this.KP,KE=this.KE;let ph=v.ph,pe=v.pe,en=v.en;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+1.9*pe)/sr;pe*=KP;const env=t<at?t/at:t<hold?1:(en*=KE),y=Math.tanh(1.7*Math.sin(ph)*env)*1.07*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.pe=pe;v.en=en;dead=en<2e-4}
      else if(v.k===1){const at=.004*sr,dc=v.rel?this.BR:this.BD,dp=this.KP;let ph=v.ph,en=v.en,pe=v.pe;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+.02*pe)/sr;pe*=dp;const env=(t<at?t/at:1)*(en*=dc),y=Math.tanh(1.6*(Math.sin(ph)+.35*Math.sin(2*ph))*env)*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.en=en;v.pe=pe;dead=en<3e-4}
      else if(v.k===3){/* a tom: a sine whose pitch falls a little at its front */
        const at=.002*sr,TP=this.TP,dc=v.dc,bend=v.bend,gl=v.gl,gr=v.gr;let ph=v.ph,en=v.en,pe=v.pe;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+bend*pe)/sr;pe*=TP;const y=Math.sin(ph)*(t<at?t/at:1)*(en*=dc)*v.a;L[i]+=y*gl;R[i]+=y*gr}
        v.ph=ph;v.en=en;v.pe=pe;dead=en<3e-4}
      else if(v.k===4){/* hat, rim or snare: noise through a low cut and a high cut, with a short tone under it for the rim and the snare */
        const at=.0006*sr,lc=v.lc,hc=v.hc,dn=v.dn,bd=v.bd,an=v.an,ba=v.ba,gl=v.gl,gr=v.gr,w=TAU*v.bf/sr;let en=v.en,eb=v.eb,z1=v.z1,z2=v.z2,z3=v.z3,ph=v.ph,nz=this.nz;
        for(let i=a;i<b;i++,t++){nz=(Math.imul(nz,1664525)+1013904223)|0;z1+=lc*(nz/2147483648-z1);z2+=hc*(z1-z2);const h1=z1-z2;z3+=hc*(h1-z3);en*=dn;let y=(h1-z3)*en*an*2.2;
          if(ba>0){eb*=bd;ph+=w;y+=Math.sin(ph)*eb*ba}y*=v.a*(t<at?t/at:1);L[i]+=y*gl;R[i]+=y*gr}
        v.en=en;v.eb=eb;v.z1=z1;v.z2=z2;v.z3=z3;v.ph=ph;this.nz=nz;dead=en<3e-4&&(!(ba>0)||eb<3e-4)}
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
