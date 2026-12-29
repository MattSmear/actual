/* A loop to cut by hand. The loop, a drum break or anything else, plays locked to the kick and is slowed or sped the way tape is, so its pitch follows its speed.
   The four pads are the four quarters of the loop. Hold one and the loop cuts to the spot under the finger, again on every hit of that pad's rhythm;
   let go and the loop carries on where it would have been. Lower on the pad plays the cut slower. What is played can be kept in a loop of gestures.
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
  /* how fast a cut plays against the loop's own speed, by how high the finger is: small-number ratios, an octave down at the bottom */
  static speed(y){return[.5,2/3,.75,1][Math.min(3,Math.max(0,Math.floor(y*4)))]}
  /* where a cut starts, as a share of the whole loop: pad v is quarter v, and across it are eight places */
  static slice(v,x){return(v+Math.min(7,Math.max(0,Math.floor(x*8)))/8)/4}

  constructor(sr){
    this.sr=sr;
    this.p={on:false,grid:4,swing:.5,bars:1,mode:0,level:.7,r:[4,4,4,4],sh:[0,0,0,0],beats:16,bpk:1,tone:1,grit:0,wow:0};
    this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.dirty=true;this.wasOn=false;this.gWas=0;
    /* the gestures kept: for every 24th of a kick, for each pad, whether a finger was down and where. Eight bars of four kicks at most */
    this.FINE=768;this.on=new Uint8Array(4*768);this.cx=new Float32Array(4*768);this.cy=new Float32Array(4*768);
    this.TN=96;this.tapN=new Int32Array(4);this.tapP=new Float32Array(4*96);this.tapX=new Float32Array(4*96);this.tapY=new Float32Array(4*96);this.tapB=new Int32Array(4*96);
    this.live=[0,1,2,3].map(()=>({on:false,x:.5,y:.9,fresh:false}));
    this.pat=[new Uint8Array(16),new Uint8Array(16),new Uint8Array(16),new Uint8Array(16)];
    this.m=0;this.block=0;this.lastTrig=[-1e9,-1e9,-1e9,-1e9];this.out=[];this.fired=0;this.rs=0x2545f491;this.log=null;
    /* the loop itself, and two readers of it: the one heard and the one fading out behind it */
    this.bL=null;this.bR=null;this.bN=0;this.A={main:true,pos:0,mult:1,g:1};this.B={main:true,pos:0,mult:1,g:0};
    this.jq=[];this.chop=false;this.rel=false;this.backAt=-1;this.T=0;
    this.hold=[0,0];this.hc=0;this.lp=[0,0,0,0]}
  rnd(){let s=this.rs;s^=s<<13;s^=s>>>17;s^=s<<5;this.rs=s;return(s>>>0)/4294967296}

  /* messages from the page */
  set(o){
    if(o.clock)this.pend=o.clock;
    if(o.p){for(const k in o.p)this.p[k]=o.p[k];this.dirty=true}
    if(o.buf){this.bL=o.buf.L;this.bR=o.buf.R||o.buf.L;this.bN=this.bL?this.bL.length:0;this.A={main:true,pos:0,mult:1,g:1};this.B={main:true,pos:0,mult:1,g:0};this.jq.length=0;this.chop=false;this.backAt=-1}
    if(o.live){const l=this.live[o.live[0]];if(l){const on=!!o.live[1];if(on&&!l.on)l.fresh=true;if(!on&&l.on)this.rel=true;l.on=on;if(typeof o.live[2]==='number'){l.x=Math.min(1,Math.max(0,o.live[2]));l.y=Math.min(1,Math.max(0,o.live[3]))}}}
    if(o.clear!=null)this.clear(o.clear);
    if(o.loop){this.clear(-1);
      for(const s of o.loop.seg||[]){const v=s[0]|0,a=Math.max(0,s[1]|0),b=Math.min(this.FINE,s[2]|0);if(v<0||v>3)continue;for(let c=a;c<b;c++){this.on[v*768+c]=1;this.cx[v*768+c]=s[3];this.cy[v*768+c]=s[4]}}
      for(const t of o.loop.taps||[]){const v=t[0]|0;if(v<0||v>3||this.tapN[v]>=this.TN)continue;const i=v*this.TN+this.tapN[v]++;this.tapP[i]=t[1];this.tapX[i]=t[2];this.tapY[i]=t[3];this.tapB[i]=-1}}}
  clear(v){for(let u=0;u<4;u++)if(v<0||v===u){this.on.fill(0,u*768,u*768+768);this.tapN[u]=0}}
  write(v,fi,q,on,x,y){const o=v*768;for(let c=fi;c<fi+q&&c<768;c++){this.on[o+c]=on;this.cx[o+c]=x;this.cy[o+c]=y}this.out.push(['w',v,fi,q,on,+x.toFixed(3),+y.toFixed(3)])}
  sendTaps(v){const a=['t',v];for(let i=0;i<this.tapN[v];i++){const k=v*this.TN+i;a.push(+this.tapP[k].toFixed(2),+this.tapX[k].toFixed(3),+this.tapY[k].toFixed(3))}this.out.push(a)}

  /* cut the loop to the place pad v and the finger name, `wait` samples from now; and the way back */
  cut(v,x,y,wait){this.jq.push({at:Math.max(0,wait|0),main:false,pos:Pads.slice(v,x)*this.bN,mult:Pads.speed(y)});this.chop=true;this.backAt=-1;this.fired++;
    this.out.push(['h',v,+y.toFixed(2)]);if(this.log)this.log.push([v,x,y,wait])}
  back(wait){this.jq.push({at:Math.max(0,wait|0),main:true,pos:0,mult:1});this.chop=false;this.backAt=-1;if(this.log)this.log.push([-1,0,0,wait])}

  render(L,R,n,t0){
    const sr=this.sr,p=this.p;this.block++;this.T=t0;
    if(this.pend&&t0>=this.pend.at-1e-4){const c=this.pend,g=p.grid,a=(t0-this.tref)*this.fb*g,b=(t0-c.tref)*c.fb*g;this.pend=null;this.tref=c.tref;this.fb=c.fb;
      if(!this.clocked||Math.abs(a-b)>.02)this.m=Math.ceil(b-1e-6);this.clocked=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    const run=p.on&&this.clocked&&this.fb>0&&this.bN>8;
    if(!run){for(const lv of this.live)lv.fresh=false;this.wasOn=false;this.jq.length=0;this.chop=false;this.rel=false;return}
    const g=Math.max(1,p.grid|0),sd=1/(this.fb*g),lag=Pads.swingLag(p.swing,g)*sd,t1=t0+n/sr,SB=4*g,bars=Math.max(1,Math.min(8,p.bars|0)),SL=bars*SB,q=24/g,LF=bars*96;
    if(this.dirty||g!==this.gWas){for(let v=0;v<4;v++)this.pat[v]=Pads.rhythm(p.r[v],SB,Pads.anchor(v,g),p.sh[v]);this.dirty=false}
    const pos=(t0-this.tref)*this.fb*g;
    if(!this.wasOn||g!==this.gWas||this.tref+this.m*sd<t0-.25||this.m-pos>2)this.m=Math.ceil(pos-1e-6);
    this.gWas=g;this.wasOn=true;
    const stepT=m=>this.tref+m*sd+((m&1)?lag:0),anyLive=()=>p.mode!==2&&this.live.some(l=>l.on);
    const cellGate=m=>{const fi=(((m%SL)+SL)%SL)*q;for(let v=0;v<4;v++)if(p.r[v]>0&&this.on[v*768+fi])return true;return false};
    /* a finger has lifted: if nothing else holds the loop, it goes back to where it would have been */
    if(this.rel){this.rel=false;if(this.chop&&!anyLive()&&!cellGate(this.m-1))this.back(0)}
    if(this.backAt>=0&&this.backAt<t1){if(this.chop&&!anyLive())this.back(Math.round((this.backAt-t0)*sr));this.backAt=-1}
    /* single cuts kept in the loop of gestures, for pads whose number is 0: each plays one place of the loop and goes back */
    const fa=(((t0-this.tref)*this.fb*24)%LF+LF)%LF,fw=n/sr*this.fb*24;
    for(let v=0;v<4;v++){if(p.r[v]>0)continue;const o=v*this.TN,lv=this.live[v],rub=lv.on&&p.mode===2;let gone=false;
      for(let i=0;i<this.tapN[v];i++){if(this.tapB[o+i]===this.block)continue;const d=((this.tapP[o+i]-fa)%LF+LF)%LF;if(d>=fw||this.tapP[o+i]>=LF)continue;
        if(rub){const z=--this.tapN[v];this.tapP[o+i]=this.tapP[o+z];this.tapX[o+i]=this.tapX[o+z];this.tapY[o+i]=this.tapY[o+z];this.tapB[o+i]=this.tapB[o+z];i--;gone=true}
        else{const w=Math.round(d/(this.fb*24)*sr);this.cut(v,this.tapX[o+i],this.tapY[o+i],w);this.backAt=t0+w/sr+p.beats/32/(this.fb*p.bpk)}}
      if(gone)this.sendTaps(v)}
    /* a finger that has just come down */
    for(let v=0;v<4;v++){const lv=this.live[v];if(!lv.fresh)continue;lv.fresh=false;
      if(p.r[v]<=0){if(p.mode===2)continue;this.cut(v,lv.x,lv.y,0);
        if(p.mode===1&&this.tapN[v]<this.TN){const i=v*this.TN+this.tapN[v]++;this.tapP[i]=fa;this.tapX[i]=lv.x;this.tapY[i]=lv.y;this.tapB[i]=this.block;this.sendTaps(v)}
        continue}
      /* a touch a moment late still counts for the step that has just gone by */
      const mp=this.m-1,ts=stepT(mp),tol=Math.min(.45*sd,.09);
      if(t0>=ts&&t0-ts<tol){const idx=((mp%SL)+SL)%SL,fi=idx*q;
        if(p.mode===2){this.write(v,fi,q,0,0,0)}
        else{if(p.mode===1)this.write(v,fi,q,1,lv.x,lv.y);if(this.pat[v][idx%SB]&&this.lastTrig[v]!==mp){this.cut(v,lv.x,lv.y,0);this.lastTrig[v]=mp}}}}
    /* the steps that fall in this stretch of sound */
    for(;;){const ts=stepT(this.m);if(ts>=t1)break;const wait=Math.max(0,Math.round((ts-t0)*sr)),idx=((this.m%SL)+SL)%SL,j=idx%SB,fi=idx*q;let any=false;
      for(let v=0;v<4;v++){const lv=this.live[v];if(p.r[v]<=0){if(lv.on&&p.mode!==2)any=true;continue}let gate=false,x=0,y=0;
        if(lv.on){if(p.mode===2){if(this.on[v*768+fi])this.write(v,fi,q,0,0,0)}else{gate=true;x=lv.x;y=lv.y;if(p.mode===1)this.write(v,fi,q,1,x,y)}}
        else{const c=v*768+fi;gate=this.on[c]===1;x=this.cx[c];y=this.cy[c]}
        if(gate)any=true;
        if(gate&&this.pat[v][j]&&this.lastTrig[v]!==this.m){this.cut(v,x,y,wait);this.lastTrig[v]=this.m}}
      if(!any&&this.chop&&this.backAt<0)this.back(wait);
      this.m++}
    /* the loop, read at tape speed: one turn of it spans beats/bpk kicks, and its pitch falls with its speed */
    const N=this.bN,bL=this.bL,bR=this.bR,turn=this.fb*p.bpk/p.beats,rate=turn*N/sr,XF=1/Math.max(8,Math.round(.004*sr));
    const mainAt=t=>{const f=(t-this.tref)*turn;return(f-Math.floor(f))*N};
    this.jq.sort((a,b)=>a.at-b.at);let A=this.A,B=this.B;if(A.main)A.pos=mainAt(t0);if(B.main)B.pos=mainAt(t0);
    const lev=p.level,wow=p.wow*N*turn,tone=1-Math.exp(-6.2832*Math.min(.45*sr,500*Math.pow(36,p.tone))/sr),gr=p.grit,hn=1+Math.floor(gr*6),qz=Math.pow(2,15-9*gr),dg=1+2.5*gr,dn=1/Math.tanh(dg);
    const rd=(buf,x)=>{x-=Math.floor(x/N)*N;const i=Math.floor(x),f=x-i,a=buf[(i-1+N)%N],b=buf[i],c=buf[(i+1)%N],d=buf[(i+2)%N];return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))};
    let ji=0;
    for(let i=0;i<n;i++){
      while(ji<this.jq.length&&this.jq[ji].at<=i){const j=this.jq[ji++];B.main=A.main;B.pos=A.pos;B.mult=A.mult;B.g=A.g;A.main=j.main;A.mult=j.mult;A.g=0;A.pos=j.main?mainAt(t0+i/sr):j.pos}
      const t=t0+i/sr,w=wow?wow*(.0035*Math.sin(2.325*t)+.002*Math.sin(7.1*t+1.3)+.0012*Math.sin(18.2*t+.4)):0;
      let l=rd(bL,A.pos+w)*A.g,r=rd(bR,A.pos+w)*A.g;A.pos+=rate*A.mult;if(A.g<1)A.g=Math.min(1,A.g+XF);
      if(B.g>0){l+=rd(bL,B.pos+w)*B.g;r+=rd(bR,B.pos+w)*B.g;B.pos+=rate*B.mult;B.g=Math.max(0,B.g-XF)}
      /* the sampler and the tape: a coarser clock and fewer bits as Grit rises, then a little drive, then the tone filter */
      if(gr>0){if(this.hc<=0){this.hold[0]=Math.round(l*qz)/qz;this.hold[1]=Math.round(r*qz)/qz;this.hc=hn}this.hc--;l=Math.tanh(this.hold[0]*dg)*dn;r=Math.tanh(this.hold[1]*dg)*dn}
      const z=this.lp;z[0]+=tone*(l-z[0]);z[1]+=tone*(z[0]-z[1]);z[2]+=tone*(r-z[2]);z[3]+=tone*(z[2]-z[3]);
      L[i]=z[1]*lev;R[i]=z[3]*lev}
    this.jq.length=0}
}
