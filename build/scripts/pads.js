/* Four pads to play by hand: thud, slap, tick, drop. Each has a rhythm number; hold the pad and it plays that rhythm, locked to the kick.
   Where the finger is across the pad picks the sound, how high it is sets how hard the hit lands. What is played can be kept in a loop.
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Pads{
  static euclid(k,n){
    n=Math.max(1,n|0);k=Math.max(0,Math.min(n,k|0));
    if(k===0)return new Array(n).fill(0);
    if(k===n)return new Array(n).fill(1);
    let a=[],b=[];for(let i=0;i<k;i++)a.push([1]);for(let i=0;i<n-k;i++)b.push([0]);
    do{const m=Math.min(a.length,b.length),na=[];for(let i=0;i<m;i++)na.push(a[i].concat(b[i]));const ra=a.slice(m),rb=b.slice(m);a=na;b=ra.length?ra:rb}while(b.length>1);
    const out=[];for(const s of a)for(const x of s)out.push(x);for(const s of b)for(const x of s)out.push(x);return out}
  /* swing as on an MPC: the share of each pair of steps given to the first, as a lag of the second in steps */
  static swingLag(sw,grid){if(!(sw>.5)||!Number.isInteger(grid)||grid%2)return 0;const x=2*Math.min(.75,sw)-1,tp=96/grid;return Number.isInteger(tp)&&tp>=12?Math.round(x*tp)/tp:x}
  /* where in a bar of four kicks each pad's rhythm is hung, in kicks: thud on the one, slap on the two, tick on the off-beat, drop just before the next kick */
  static anchor(v,grid){return Math.round([0,1,.5,.75][v]*grid)}
  /* the rhythm a pad plays while it is held: N hits spread as evenly as the bar's steps allow (a Euclidean rhythm),
     turned by the smallest amount that puts one of them on the pad's own step, then by `shift` steps more */
  static rhythm(N,steps,anchor,shift){
    steps=Math.max(1,steps|0);N=Math.max(0,Math.min(steps,N|0));const e=Pads.euclid(N,steps),out=new Uint8Array(steps);if(!N)return out;
    anchor=((anchor|0)%steps+steps)%steps;let r=0;while(r<steps&&!e[((anchor-r)%steps+steps)%steps])r++;
    const t=r+(shift|0);for(let j=0;j<steps;j++)out[j]=e[(((j-t)%steps)+steps)%steps];return out}
  /* pitches are small-number ratios of the base, brought into a register by octaves */
  static fold(f,lo){while(f<lo)f*=2;while(f>=2*lo)f/=2;return f}
  static thudF(base,x){return Pads.fold(base,41)*[1,1.5,2,3,4][Math.min(4,Math.max(0,Math.floor(x*5)))]}
  static dropF(base,x){const r=[1,6/5,5/4,4/3,3/2,5/3,2][Math.min(6,Math.max(0,Math.floor(x*7)))];return Pads.fold(base,330)*r}

  constructor(sr){
    this.sr=sr;
    this.p={on:false,base:220,grid:4,swing:.5,bars:1,mode:0,level:.7,r:[4,2,4,3],sh:[0,0,0,0],lv:[.8,.8,.8,.8]};
    this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.dirty=true;this.wasOn=false;this.gWas=0;
    /* the loop: for every 24th of a kick, for each pad, whether a finger was down and where. Eight bars of four kicks at most */
    this.FINE=768;this.on=new Uint8Array(4*768);this.cx=new Float32Array(4*768);this.cy=new Float32Array(4*768);
    /* single taps, for a pad whose rhythm number is 0: where in the loop, and where on the pad */
    this.TN=96;this.tapN=new Int32Array(4);this.tapP=new Float32Array(4*96);this.tapX=new Float32Array(4*96);this.tapY=new Float32Array(4*96);this.tapB=new Int32Array(4*96);
    this.live=[0,1,2,3].map(()=>({on:false,x:.5,y:.6,fresh:false}));
    this.pat=[new Uint8Array(16),new Uint8Array(16),new Uint8Array(16),new Uint8Array(16)];
    this.m=0;this.block=0;this.lastTrig=[-1e9,-1e9,-1e9,-1e9];this.out=[];this.fired=0;this.rs=0x2545f491;this.log=null;
    this.NV=28;this.v=[];for(let i=0;i<this.NV;i++)this.v.push({on:false,type:0,wait:0,age:0,dur:0,amp:0,gl:.7,gr:.7,q:new Float64Array(6),w:new Float64Array(6),
      a:0,b:0,c:0,d:0,e:0,f:0,g:0,h:0,i:0,j:0,k:0,l:0,s1:0,s2:0,s3:0,s4:0,e1:1,e2:1,e3:1,e4:1,k1:0,k2:0,k3:0,k4:0,p1:0,p2:0,p3:0,p4:0,n1:0,n2:0,n3:0,fade:1,kf:1})}
  rnd(){let s=this.rs;s^=s<<13;s^=s>>>17;s^=s<<5;this.rs=s;return(s>>>0)/4294967296}

  /* messages from the page */
  set(o){
    if(o.clock)this.pend=o.clock;
    if(o.p){for(const k in o.p)this.p[k]=o.p[k];this.dirty=true}
    if(o.live){const l=this.live[o.live[0]];if(l){const on=!!o.live[1];if(on&&!l.on)l.fresh=true;l.on=on;if(typeof o.live[2]==='number'){l.x=Math.min(1,Math.max(0,o.live[2]));l.y=Math.min(1,Math.max(0,o.live[3]))}}}
    if(o.clear!=null)this.clear(o.clear);
    if(o.loop){this.clear(-1);
      for(const s of o.loop.seg||[]){const v=s[0]|0,a=Math.max(0,s[1]|0),b=Math.min(this.FINE,s[2]|0);if(v<0||v>3)continue;for(let c=a;c<b;c++){this.on[v*768+c]=1;this.cx[v*768+c]=s[3];this.cy[v*768+c]=s[4]}}
      for(const t of o.loop.taps||[]){const v=t[0]|0;if(v<0||v>3||this.tapN[v]>=this.TN)continue;const i=v*this.TN+this.tapN[v]++;this.tapP[i]=t[1];this.tapX[i]=t[2];this.tapY[i]=t[3];this.tapB[i]=-1}}}
  clear(v){for(let u=0;u<4;u++)if(v<0||v===u){this.on.fill(0,u*768,u*768+768);this.tapN[u]=0}}
  write(v,fi,q,on,x,y){const o=v*768;for(let c=fi;c<fi+q&&c<768;c++){this.on[o+c]=on;this.cx[o+c]=x;this.cy[o+c]=y}this.out.push(['w',v,fi,q,on,+x.toFixed(3),+y.toFixed(3)])}
  sendTaps(v){const a=['t',v];for(let i=0;i<this.tapN[v];i++){const k=v*this.TN+i;a.push(+this.tapP[k].toFixed(2),+this.tapX[k].toFixed(3),+this.tapY[k].toFixed(3))}this.out.push(a)}

  /* one hit of pad v: x across the pad picks the sound, y is how hard */
  hit(v,x,y,wait){
    const sr=this.sr,p=this.p,E=t=>Math.exp(-1/(Math.max(1e-4,t)*sr));let s=null,old=null;
    for(const u of this.v){if(!u.on){s=u;break}if(!old||u.age>old.age)old=u}if(!s)s=old;
    /* a drum skin and a closed hat sound once at a time: the hit before is let go quickly */
    if(v===0||v===2)for(const u of this.v)if(u.on&&u.type===v&&u!==s){u.kf=E(v===0?.006:.004)}
    x=Math.min(1,Math.max(0,x));y=Math.min(1,Math.max(0,y));const dyn=(.25+.75*Math.pow(y,1.4))*(1+.05*(this.rnd()*2-1))*(p.lv[v]/.8);let pan=0;
    s.on=true;s.type=v;s.wait=Math.max(0,wait|0);s.age=0;s.fade=1;s.kf=1;s.e1=s.e2=s.e3=s.e4=1;s.p1=s.p2=s.p3=s.p4=0;s.s1=s.s2=s.s3=s.s4=0;s.n1=s.n2=s.n3=0;
    if(v===0){        /* thud: a low skin. Five pitches across; harder is a deeper drop in pitch and more knock */
      const f=Pads.thudF(p.base,x),u=Math.min(4,Math.floor(x*5))/4,tA=.2-.12*u;
      s.a=f;s.b=.5+2.6*y;s.k1=E(tA);s.k2=E(.011+.012*(1-u));s.k3=E(.0022);s.c=.55*y*y*(.3+.7*u);s.d=1+1.2*y;s.amp=.8*dyn;s.dur=Math.ceil(7*tA*sr)}
    else if(v===1){   /* slap: a clap on the left, a snare in the middle, a rim on the right */
      const wc=Math.max(0,1-2*x),wr=Math.max(0,2*x-1),ws=1-wc-wr,fc=(wc*1150+ws*2600+wr*2100)*(.75+.5*y);
      s.a=wc;s.b=ws;s.c=wr;s.d=2*Math.sin(Math.PI*Math.min(fc,sr/7)/sr);s.e=1/(wc*2.2+ws*.9+wr*1.4);
      s.k1=E(.006);s.k2=E(.075);s.k3=E(.07+.07*y);s.k4=E(.0035);s.e2=0;
      s.f=Math.round((.009+.002*this.rnd())*sr);s.g=Math.round((.019+.003*this.rnd())*sr);     /* the clap's second and third hands */
      const f1=Pads.fold(p.base,165),fr=Pads.fold(p.base*1.5,620);
      s.w[0]=2*Math.PI*f1/sr;s.w[1]=2*Math.PI*f1*1.5/sr*1.007;s.w[2]=2*Math.PI*fr/sr;s.w[3]=2*Math.PI*fr*1.59/sr;s.h=E(.055);s.i=E(.013);s.j=E(.012);s.k=.35+.65*y;
      s.amp=.62*dyn;pan=-.18;s.dur=Math.ceil((wc*.45+ws*.55+wr*.12+.05)*sr)}
    else if(v===2){   /* tick: a closed hat on the left opening to the right */
      const tau=(.014+.3*x*x)*(1+.1*(this.rnd()*2-1)),mult=1.85+.25*y,F=[205.3,304.4,369.6,522.7,540,800];
      for(let i=0;i<6;i++){s.q[i]=this.rnd();s.w[i]=F[i]*mult*2/sr}
      const fc=6200+2600*y,rc=1/(2*Math.PI*fc);s.a=rc/(rc+1/sr);s.k1=E(tau);s.b=.3+.3*y;s.amp=.7*dyn;pan=.28;s.dur=Math.ceil(Math.min(2.2,7*tau)*sr)}
    else{             /* drop: a tuned drop of water. Seven pitches across; soft blooms up into its note, hard rings like glass */
      const f=Pads.dropF(p.base,x),t1=.2*Math.pow(700/f,.35);
      s.w[0]=2*Math.PI*f/sr;s.w[1]=4*f<.45*sr?2*Math.PI*4*f/sr*1.003:0;s.w[2]=9.2*f<.45*sr?2*Math.PI*9.2*f/sr:0;
      s.a=.03+.16*(1-y);s.k1=E(t1);s.k2=E(.05);s.k3=E(.016);s.k4=E(.022);s.b=.06+.26*y;s.c=.1*y*y;s.d=.12*y;s.h=E(.0015);
      s.amp=.5*dyn;pan=(x-.5)*.9;s.dur=Math.ceil(7*t1*sr)}
    const th=(pan+1)*Math.PI/4;s.gl=Math.cos(th)*1.2;s.gr=Math.sin(th)*1.2;this.fired++;
    this.out.push(['h',v,+y.toFixed(2)]);if(this.log)this.log.push([v,x,y,wait])}

  render(L,R,n,t0){
    const sr=this.sr,p=this.p;this.block++;
    if(this.pend&&t0>=this.pend.at-1e-4){const c=this.pend,g=p.grid,a=(t0-this.tref)*this.fb*g,b=(t0-c.tref)*c.fb*g;this.pend=null;this.tref=c.tref;this.fb=c.fb;
      if(!this.clocked||Math.abs(a-b)>.02)this.m=Math.ceil(b-1e-6);this.clocked=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    const run=p.on&&this.clocked&&this.fb>0;
    if(run){
      const g=Math.max(1,p.grid|0),sd=1/(this.fb*g),lag=Pads.swingLag(p.swing,g)*sd,t1=t0+n/sr,SB=4*g,bars=Math.max(1,Math.min(8,p.bars|0)),SL=bars*SB,q=24/g,LF=bars*96;
      if(this.dirty||g!==this.gWas){for(let v=0;v<4;v++)this.pat[v]=Pads.rhythm(p.r[v],SB,Pads.anchor(v,g),p.sh[v]);this.dirty=false}
      const pos=(t0-this.tref)*this.fb*g;
      if(!this.wasOn||g!==this.gWas||this.tref+this.m*sd<t0-.25||this.m-pos>2)this.m=Math.ceil(pos-1e-6);
      this.gWas=g;
      const stepT=m=>this.tref+m*sd+((m&1)?lag:0);
      /* single taps kept in the loop, for pads whose number is 0 */
      const fa=(((t0-this.tref)*this.fb*24)%LF+LF)%LF,fw=n/sr*this.fb*24;
      for(let v=0;v<4;v++){if(p.r[v]>0)continue;const o=v*this.TN,lv=this.live[v],rub=lv.on&&p.mode===2;let cut=false;
        for(let i=0;i<this.tapN[v];i++){if(this.tapB[o+i]===this.block)continue;const d=((this.tapP[o+i]-fa)%LF+LF)%LF;if(d>=fw||this.tapP[o+i]>=LF)continue;
          if(rub){const z=--this.tapN[v];this.tapP[o+i]=this.tapP[o+z];this.tapX[o+i]=this.tapX[o+z];this.tapY[o+i]=this.tapY[o+z];this.tapB[o+i]=this.tapB[o+z];i--;cut=true}
          else this.hit(v,this.tapX[o+i],this.tapY[o+i],Math.round(d/(this.fb*24)*sr))}
        if(cut)this.sendTaps(v)}
      /* a finger that has just come down */
      for(let v=0;v<4;v++){const lv=this.live[v];if(!lv.fresh)continue;lv.fresh=false;
        if(p.r[v]<=0){if(p.mode===2)continue;this.hit(v,lv.x,lv.y,0);
          if(p.mode===1&&this.tapN[v]<this.TN){const i=v*this.TN+this.tapN[v]++;this.tapP[i]=fa;this.tapX[i]=lv.x;this.tapY[i]=lv.y;this.tapB[i]=this.block;this.sendTaps(v)}
          continue}
        /* a touch a moment late still counts for the step that has just gone by */
        const mp=this.m-1,ts=stepT(mp),tol=Math.min(.45*sd,.09);
        if(t0>=ts&&t0-ts<tol){const idx=((mp%SL)+SL)%SL,fi=idx*q;
          if(p.mode===2){this.write(v,fi,q,0,0,0)}
          else{if(p.mode===1)this.write(v,fi,q,1,lv.x,lv.y);if(this.pat[v][idx%SB]&&this.lastTrig[v]!==mp){this.hit(v,lv.x,lv.y,0);this.lastTrig[v]=mp}}}}
      /* the steps that fall in this stretch of sound */
      for(;;){const ts=stepT(this.m);if(ts>=t1)break;const wait=Math.max(0,Math.round((ts-t0)*sr)),idx=((this.m%SL)+SL)%SL,j=idx%SB,fi=idx*q;
        for(let v=0;v<4;v++){if(p.r[v]<=0)continue;const lv=this.live[v];let gate=false,x=0,y=0;
          if(lv.on){if(p.mode===2){if(this.on[v*768+fi])this.write(v,fi,q,0,0,0)}else{gate=true;x=lv.x;y=lv.y;if(p.mode===1)this.write(v,fi,q,1,x,y)}}
          else{const c=v*768+fi;gate=this.on[c]===1;x=this.cx[c];y=this.cy[c]}
          if(gate&&this.pat[v][j]&&this.lastTrig[v]!==this.m){this.hit(v,x,y,wait);this.lastTrig[v]=this.m}}
        this.m++}
    }else for(const lv of this.live)lv.fresh=false;
    this.wasOn=run;
    /* the sounds */
    const lev=p.level,T=6.283185307179586;
    for(const s of this.v){if(!s.on)continue;let i=0;if(s.wait>0){if(s.wait>=n){s.wait-=n;continue}i=s.wait;s.wait=0}
      const A=s.amp*lev,gl=s.gl,gr=s.gr;
      if(s.type===0){const atk=.0008*sr;
        for(;i<n;i++){const f=s.a*(1+s.b*s.e2);s.p1+=T*f/sr;s.n1+=.4*((this.rnd()*2-1)-s.n1);
          let x=Math.tanh(Math.sin(s.p1)*s.e1*s.d)/Math.tanh(s.d)+s.n1*s.e3*s.c*3;x*=A*s.fade*(s.age<atk?s.age/atk:1);
          L[i]+=x*gl;R[i]+=x*gr;s.e1*=s.k1;s.e2*=s.k2;s.e3*=s.k3;s.fade*=s.kf;s.age++}}
      else if(s.type===1){
        for(;i<n;i++){if(s.age===s.f||s.age===s.g)s.e1=1;if(s.age===s.g)s.e2=.75;
          const nz=this.rnd()*2-1;s.s1+=s.d*s.s2;const hi=nz-s.s1-s.e*s.s2;s.s2+=s.d*hi;const bp=s.s2;
          const ns=s.a*bp*Math.max(s.e1,s.e2)*2.4+s.b*(hi*.45+bp*.5)*s.e3+s.c*bp*s.e4*.9;
          s.p1+=s.w[0]*(1+.25*s.n2);s.p2+=s.w[1];s.p3+=s.w[2];s.p4+=s.w[3];
          const tn=s.b*(Math.sin(s.p1)+.55*Math.sin(s.p2))*s.n1*.55+s.c*(Math.sin(s.p3)+.5*Math.sin(s.p4))*s.n3*.75;
          if(s.age===0){s.n1=1;s.n2=1;s.n3=1}
          const x=(ns*s.k+tn)*A*s.fade;L[i]+=x*gl;R[i]+=x*gr;
          s.e1*=s.k1;s.e2*=s.k2;s.e3*=s.k3;s.e4*=s.k4;s.n1*=s.h;s.n2*=s.j;s.n3*=s.i;s.fade*=s.kf;s.age++}}
      else if(s.type===2){const q=s.q,w=s.w;
        for(;i<n;i++){let m=0;for(let k=0;k<6;k++){let ph=q[k]+w[k];if(ph>=2)ph-=2;q[k]=ph;m+=ph<1?1:-1}
          let u=m/6+(this.rnd()*2-1)*s.b,h=s.a*(s.s1+u-s.s2);s.s2=u;s.s1=h;u=h;h=s.a*(s.s3+u-s.s4);s.s4=u;s.s3=h;u=h;h=s.a*(s.p1+u-s.p2);s.p2=u;s.p1=h;u=h;h=s.a*(s.p3+u-s.p4);s.p4=u;s.p3=h;   /* four gentle high-passes in a row: only the sizzle is left */
          const x=h*s.e1*A*6.5*s.fade;L[i]+=x*gl;R[i]+=x*gr;s.e1*=s.k1;s.fade*=s.kf;s.age++}}
      else{
        for(;i<n;i++){const gd=1-s.a*s.e4;s.p1+=s.w[0]*gd;s.p2+=s.w[1]*gd;s.p3+=s.w[2]*gd;s.n1+=.5*((this.rnd()*2-1)-s.n1);
          const x=(Math.sin(s.p1)*s.e1+Math.sin(s.p2)*s.e2*s.b+Math.sin(s.p3)*s.e3*s.c+s.n1*s.n2*s.d)*A*s.fade*(s.age<24?s.age/24:1);
          if(s.age===0)s.n2=1;
          L[i]+=x*gl;R[i]+=x*gr;s.e1*=s.k1;s.e2*=s.k2;s.e3*=s.k3;s.e4*=s.k4;s.n2*=s.h;s.fade*=s.kf;s.age++}}
      if(s.age>=s.dur||s.fade<1e-4)s.on=false}
  }
}
