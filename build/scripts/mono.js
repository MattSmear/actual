/* The drummer of Drift monotonous, with a bass and a stab.
   One figure: a row each for a kick, a skin, a block of wood, a snap, a shaker, a bass and a stab. Every row is a cycle of steps of its own length, four steps to a kick, and goes round by itself,
   so rows of different lengths slide against each other and the whole figure comes round only when all of them do. It is played as it stands until the page sends another. There are no fills.
   A step is 0 for nothing, 1 for a ghost, 2 for a hit, 3 for an accent. In the bass row it is 0, or the number of the note to play, counting up from 1 through the notes the page sends (`bs`): its lowest note and the pitches of the scale above it.
   The drummer listens. The page sends, a few times a second, how much is going on around the drums, from 0 to 1 (`ear`). With `listen` up, the shaker is played harder when there is more and softer when there is less,
   the ghost notes come up out of nothing as it fills, and the rest lean a little the same way. The steps played never change. A touch on the square is answered once, with a stronger first step of the kick's next cycle (`nod`).
   The sounds are Drift ring's. The kick is tuned to the base and is one of two (`kt`): the Knock, short, round and dry with a quick fall in pitch at its front, or the Thump of the first pages, a long soft low sine.
   The skin and the wood are a few decaying partials each, tuned to the lowest and the highest tone on the square; the shaker and the snap are filtered noise.
   The fourth row is a snare or the snap (`sn`). The snare is a small drum an octave over the skin, two partials with a fall in pitch at the front, and its wires: noise that rattles with the head and rings a little longer. Grit puts the drums and the bass through an old sampler's coarser clock and fewer bits, with a little drive.
   The bass is one voice: the chosen tone brought down by whole octaves with the chord, so the lowest tone lies between 55 and 110 Hz. The stab strikes the tones as one bell-like chord that fades, on the steps of its own row.
   The kit can be cut from a loop instead. The page finds the hits in a loop the player loads and sends a pool of them for each of the five drums, loudest first. An accent takes its pool's loudest hit and a ghost its quietest;
   a plain hit takes the one its step counts to, so every step of a row keeps a hit of its own and the figure comes round the same, yet its hits are not copies of each other. With `listen` up, a plain hit reaches one louder when there is a lot going on and one quieter when there is little.
   Drums and bass go out on the first pair of channels, the stab on the second pair, so the page can give the stab more of the room and send it to the echo.
   With a kit from a loop the kick can still be the tuned one, the loop's, or both together (`kk`), and the fourth row the snare, the snap or the loop's (`sn` 0, 1, 2).
   The same class runs on the audio thread and, where that will not load, on the page thread. */
class Rings{
  constructor(sr){this.sr=sr;this.p={on:false,kick:false,klev:.5,kf:55,blev:.8,slev:.8,dlev:.7,lo:110,hi:880,grit:0,kit:0,kspd:1,klen:1,kdraw:0,swing:.5,fs:[110],oct:2,len:.45,listen:.5,sev:1,kt:1,kk:1,sn:1,kfT:55,snl:1,shim:0,soft:0,bz:0,bdry:1,bfirst:2,brho:.875,bfade:1,bsm:0,brow:30,nest:false,nall:false,eject:.4,pull:.65,nmode:0,nhold:false};
    this.fig=[[3,0,0,2,0,0,0,0,2,0,0,2,0,0,0,0],[0,0,0,2,0,0,0,0,0,2,1,0],[0,0,1,0,0,2,0,0,1,0],[0,0,0,0,0,0,3,0,0,0,0,0,0,0,0,0],[3,1,2,1,2,1],[1,0,0,0,0,0,0,0,1,0,0,2,0,0,0,0],[3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]];
    this.tref=0;this.fb=1.72;this.cb=[];this.wl=new Float32Array(8192);this.wr=new Float32Array(8192);this.clocked=false;this.pend=null;this.later=null;this.nbr=[16,4,0];this.bcyc=[1];this.nr=[[64,11,0],[16,9,2],[12,5,0],[10,3,0]];this.nk=[16,4,0];this.nd=1;this.nsince=0;this.out=[];this.nmk();this.bzS=null;this.bzOn=false;this.fill=null;this.tNow=0;this.ns=null;this.seed=0x2545f491;this.v=[];this.side=1;this.ear=.5;this.earT=.5;this.nod=0;this.hc=0;this.hold=[0,0];this.kit=null;this.krate=44100;this.hq={c:2,j:0,d:0};
    const E=t=>Math.exp(-1/(t*sr)),dec=a=>a.map(E);this.KP=E(.014);this.KE=E(.075);this.BD=E(.22);this.SI=E(.05);this.RL=E(.006);this.BR=E(.012);this.BT=E(.5);this.TE=E(.16);this.TR=E(.004);this.S0=E(.07);this.S1=E(.04);this.SB=E(.012);this.SW=E(.09);this.SG=E(.045);
    this.M0={r:[1,1.59,2.14,2.65],a:[1,.45,.28,.14],d:dec([.15,.08,.05,.035]),bd:E(.018)};
    this.M2={r:[1,2.71,5.18],a:[1,.35,.18],d:dec([.045,.022,.011])};
    /* one turn of a sine, looked up: a chord of six tones, four deep, is a great many sines a second */
    this.T=new Float32Array(4098);for(let i=0;i<4098;i++)this.T[i]=Math.sin(6.283185307*i/4096)}
  rnd(){let x=this.seed;x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed=x;return x/4294967296}
  set(o){if(o.clock)this.pend=o.clock;
    /* a figure and settings marked `at` wait for that step, so that a change of scene falls exactly on its line. Whatever else arrives while they wait belongs to the scene that is coming, and waits with them.
       If the steps are not running they are taken up after a second and a half all the same */
    if(o.at!=null&&(o.fig||o.p||o.nrings)&&this.ns!=null&&this.ns<o.at){const w=this.later;this.later={at:o.at,fig:o.fig||(w&&w.fig)||null,p:Object.assign((w&&w.p)||{},o.p||{}),nr:o.nrings||(w&&w.nr)||null,nk:o.nkrg||(w&&w.nk)||null,nb:o.nbrg||(w&&w.nb)||null,bc:o.bcyc||(w&&w.bc)||null,dead:this.tNow+1.5};o=Object.assign({},o,{fig:null,p:null,nrings:null,nkrg:null,nbrg:null,bcyc:null})}
    else if(this.later&&(o.fig||o.p||o.nrings)){if(o.fig)this.later.fig=o.fig;if(o.p)Object.assign(this.later.p,o.p);if(o.nrings)this.later.nr=o.nrings;if(o.nkrg)this.later.nk=o.nkrg;if(o.nbrg)this.later.nb=o.nbrg;if(o.bcyc)this.later.bc=o.bcyc;o=Object.assign({},o,{fig:null,p:null,nrings:null,nkrg:null,nbrg:null,bcyc:null})}
    /* a fill: for the steps from `from` up to `to` the skin, wood, snare and shaker play these in place of their rows (a row left out is silent); the kick, the bass and the stab go on as written */
    if('fill' in o)this.fill=o.fill&&o.fill.rows&&o.fill.to>o.fill.from?o.fill:null;
    if(o.p){for(const k in o.p)this.p[k]=o.p[k];if(!(this.p.blev>0))for(const v of this.v)if(v.k===1)v.rel=1}
    /* the nest (see step): four rings, each steps, hits and how far it is turned, and the kick's ring. A finger on the picture brings the rhythm to that ring at once and leaves it there two bars at least after the finger lifts */
    {const ok=(q,lo,hi)=>Array.isArray(q)&&q.length>=3&&q[0]>=lo&&q[0]<=hi,cl=q=>{const n=q[0]|0;return[n,Math.max(0,Math.min(n,q[1]|0)),((q[2]|0)%n+n)%n]};
      if(Array.isArray(o.nrings)&&o.nrings.length===4&&o.nrings.every(q=>ok(q,2,128))){this.nr=o.nrings.map(cl);if(ok(o.nkrg,2,128))this.nk=cl(o.nkrg);this.nmk()}else if(ok(o.nkrg,2,128)){this.nk=cl(o.nkrg);this.nmk()}
      if(ok(o.nbrg,2,128)){this.nbr=cl(o.nbrg);this.nmk()}if(Array.isArray(o.bcyc)&&o.bcyc.length>=1&&o.bcyc.length<=16)this.bcyc=o.bcyc.map(x=>Math.max(0,Math.min(25,x|0)))}
    if(o.go!=null){this.nd=Math.max(0,Math.min(3,o.go|0));this.nsince=-32;this.out.push({d:this.nd})}
    if(o.stay)this.nsince=-32;
    if(o.where)this.out.push({d:this.nd});
    if(o.fig&&Array.isArray(o.fig)&&o.fig.length===7){const f=o.fig.map((a,q)=>Array.isArray(a)&&a.length>=2&&a.length<=64?a.map(x=>Math.max(0,Math.min(q===5?25:3,x|0))):null);if(f.every(a=>a))this.fig=f}
    if(o.kit){this.kit=o.kit.rows?o.kit.rows.map(r=>r.map(S=>({L:S.L,R:S.R||S.L,len:S.L.length,g:S.g||1,f:S.f>0?S.f:0}))):null;this.krate=o.kit.rate||44100}
    if(o.ear!=null)this.earT=Math.max(0,Math.min(1,+o.ear||0));
    if(o.nod)this.nod=1;
    /* a finger on a row's name: its sound is struck then and there. 0 kick, 1 skin, 2 wood, 3 snap, 4 shaker, 5 bass, 6 stab */
    if(o.tap!=null){this.tapN=(this.tapN||0)+1;this.hq={c:3,j:0,d:0,o:this.tapN};this.hit(Math.max(0,Math.min(6,o.tap|0)),1,true,o.x|0)}}
  /* when step s falls, in seconds: four steps to a kick, every second step late by the swing */
  when(s){const h=Math.floor(s/2);return this.tref+(h*.5+(s-2*h?this.p.swing*.5:0))/this.fb}
  /* a hit of a row that is dropped (Wash window) is marked, so that its sound goes to the bounces and not straight out */
  hit(i,vel,tap,x){const n0=this.v.length;this.hit0(i,vel,tap,x);if(i<5&&this.p.bz>.005&&(((this.p.brow|0)>>i)&1))for(let q=n0;q<this.v.length;q++)this.v[q].bz=1}
  hit0(i,vel,tap,x){const p=this.p,a=vel*(.975+.05*this.rnd()),dl=(p.dlev||(tap?.7:0))*(i===3?(p.snl>=0?p.snl:1):1),TH=1.19,SN=.31;   /* snl: the fourth row's own level, over the drums' */
    /* a kit from a loop plays the row, unless the kick is to be the tuned one or the fourth row the snare or the snap */
    const both=i===0&&p.kk===2;
    if(i<5&&p.kit&&this.kit&&this.kit[i]&&this.kit[i].length&&(i!==0||p.kk>0)&&(i!==3||p.sn===2)){const pool=this.kit[i],n=pool.length,q=this.hq,lv=i===0?1.3*(p.klev||(tap?.5:0)):[0,.85,.65,.85,.6][i]*dl;if(!(lv>0))return;
      /* which of the row's hits: an accent the loudest, a ghost the quietest, a plain hit the one its step counts to, moved one louder or quieter by what the drummer hears */
      let ix=p.kdraw===2?(((q.o!=null?q.o:q.j)%n)+n)%n:p.kdraw?Math.floor(this.rnd()*n):q.c===3?0:q.c===1?n-1:q.j%n;if(!p.kdraw&&q.c===2){if(q.d>.12&&ix>0)ix--;else if(q.d<-.12&&ix<n-1)ix++}
      const S=pool[ix];if(i===0||i===4)for(const v of this.v)if(v.k===9&&v.row===i)v.rel=1;   /* the kick and the shaker are one voice each: a new hit stops the last */
      let tn=1;if(S.f>0){const ft=p.kt===0&&p.kfT>1?p.kfT:p.kf;if(ft>1){tn=ft/S.f;while(tn>1.4142)tn/=2;while(tn<.7071)tn*=2}}
      const kinc=this.krate/this.sr*Math.max(.25,Math.min(2,p.kspd||1))*tn;let sg=1;
      /* Both, with a bass drum brought to the tuned kick's own pitch: two sines of one pitch add or cancel by how their turns lie against each other. The first tenth of a second of the two is run ahead here, and the bass drum is turned over if it would take from the tuned kick */
      if(both&&S.f>0){const th=p.kt===0,ft=th&&p.kfT>1?p.kfT:p.kf,sr=this.sr,km=th?.6:1.9,dp=th?Math.exp(-.6*ft/sr):this.KP,n=Math.min(Math.round(.11*sr),Math.floor((S.len-2)/kinc)),n0=Math.round(.008*sr);let ph=0,pe=1,pos=0,acc=0;for(let t=0;t<n;t++){ph+=6.283185307*ft*(1+km*pe)/sr;pe*=dp;if(t>n0)acc+=Math.sin(ph)*S.L[pos|0];pos+=kinc}if(acc<0)sg=-1}
      this.v.push({k:9,t:0,row:i,S,pos:0,inc:kinc,a:a*lv*S.g*(both?.8:1)*sg,end:Math.max(64,S.len*Math.max(.1,Math.min(1,p.klen||1))),rel:0,rg:1});if(!both)return;vel*=.8}
    if(i===0){const lev=vel*(p.klev||(tap?.5:0));if(!(lev>0))return;
      if(p.kt===0){for(const v of this.v)if(v.k===10)v.rel=1;this.v.push({k:10,t:0,a:lev*TH,f:p.kfT>1?p.kfT:p.kf,ph:0,pe:1,en:1,rg:1,rel:0})}   /* the Thump is one voice: a new one lets the last go */
      else this.v.push({k:0,t:0,a:lev,f:p.kf,ph:0,pe:1,en:1});return}
    if(i===1){if(dl>0)this.v.push({k:5,t:0,a:a*.6*dl,f:p.lo*(1+.006*(this.rnd()-.5)),ph:[0,0,0,0],e:[1,1,1,1],be:.45,lp:0,pan:-.12});return}
    if(i===2){if(dl>0)this.v.push({k:6,t:0,a:a*.45*dl,f:p.hi*(1+.008*(this.rnd()-.5)),ph:[0,0,0],e:[1,1,1],pan:-.36});return}
    if(i===3){if(dl>0){if(p.sn===1)this.v.push({k:8,t:0,a:a*.9*dl,fc:1300+500*this.rnd(),lp:0,bp:0,pan:.2});
        else{const gho=vel<.4;this.v.push({k:11,t:0,a:a*SN*dl,f:2*p.lo*(1+.008*(this.rnd()-.5)),ph:[0,0],e:[1,1],be:.45,lp:0,bp:0,w1:0,we:1,wd:gho?this.SG:this.SW,bl:gho?.45:1,wl:gho?1.1:1,pan:.08})}}return}
    if(i===4){if(dl>0){const lean=Math.max(0,Math.min(1,x||0));this.v.push({k:7,t:0,a:a*(.27+.13*lean)*dl,tau:.017+.033*lean,fc:6200+2600*this.rnd(),lp:0,bp:0,en:1,pan:.32})}return}
    const fs=p.fs&&p.fs.length?p.fs:[110],ns=fs.length,f0=fs[0]>1?fs[0]:110;
    if(i===5){if(!(p.blev>0))return;let f;const bs=p.bs;if(bs&&bs.length)f=bs[Math.max(0,Math.min(bs.length-1,x|0))];else{let dn=1;while(f0*dn>=110)dn/=2;while(f0*dn<55)dn*=2;f=fs[Math.max(0,Math.min(ns-1,x|0))]*dn;while(f>=220)f/=2}
      for(const v of this.v)if(v.k===1)v.rel=1;   /* the bass is one voice: a new note lets the last one go */
      {const T=p.bdec>0?Math.max(.05,Math.min(6,p.bdec)):.22;this.v.push({k:1,t:0,a:a*.42*p.blev*(T>1.5?.62:T>.5?.8:1),f,ph:0,pe:1,en:1,rel:0,dc:Math.abs(T-.22)<1e-6?0:Math.exp(-1/(T*this.sr))})}return}
    if(!(p.slev>0))return;
    /* register 0 is as the tones; 1, 2 and 3 put the chord's lowest tone in 110 to 220, 220 to 440 or 440 to 880 Hz */
    let up=1;const o=Math.max(0,Math.min(3,p.oct|0));if(o){const lo=55*Math.pow(2,o);while(f0*up<lo)up*=2;while(f0*up>=2*lo)up/=2}
    const list=fs.map(f=>f*up);
    let n=0;for(const v of this.v)if(v.k===2&&!v.rel)n++;if(n>=4){const o=this.v.find(v=>v.k===2&&!v.rel);if(o)o.rel=1}
    this.side=-this.side;
    this.v.push({k:2,t:0,a:a*.36*p.slev/Math.sqrt(list.length)*(p.shim>0?.78:1),f:list,ph:list.map(()=>0),pm:list.map(()=>0),en:1,ei:1,dc:Math.exp(-1/(Math.max(.05,Math.min(12,p.len))*this.sr)),pan:.26*this.side,rel:0,ph2:list.map(()=>0),sh:Math.max(0,Math.min(1,+p.shim||0)),so:Math.max(0,Math.min(1,+p.soft||0))})}
  /* where the bounces fall and how loud each is: worked out again only when the tempo or a setting changes. Up to 48 of them; they stop when a gap is under a thousandth of a second or a bounce is 50 dB down */
  bzGet(){let B=this.bzS;if(!B)B=this.bzS={I:null,Q:null,M:0,w:0,d1:0,s:new Float64Array(32),ca:[.6923878,.9360654322959,.988229522686,.9987488452737].map(x=>x*x),cb:[.4021921162426,.856171088242,.9722909545651,.9952884791278].map(x=>x*x),
      D:new Int32Array(48),A:new Float32Array(48),PL:new Float32Array(48),PR:new Float32Array(48),n:0,g:0,key:''};
    const p=this.p,sr=this.sr,key=this.fb+'|'+p.bfirst+'|'+p.brho+'|'+p.bfade;
    if(key!==B.key){B.key=key;const F=Math.max(.125,Math.min(8,+p.bfirst||2))*sr/(4*this.fb),r0=+p.brho,grav=r0<.999,rho=grav?Math.max(.3,Math.min(.95,r0)):1,gm=Math.max(.2,Math.min(3,+p.bfade||1)),q=Math.pow(grav?rho:.6,gm),cap=(1<<21)-9000;
      let n=0,at=0,gap=F,a=1,e=0;
      while(n<48){at+=gap;a*=q;if(a<.003||gap<.001*sr||at>cap)break;B.D[n]=Math.max(1,Math.round(at));B.A[n]=a;
        /* left and right in turn, closing on the middle as the gaps close */
        const x=(.5+.45*Math.sqrt(gap/F)*(n&1?1:-1))*1.5707963;B.PL[n]=Math.cos(x)*1.4142;B.PR[n]=Math.sin(x)*1.4142;n++;gap*=rho}
      if(n===48)for(let k=0;k<8;k++)B.A[47-k]*=(k+1)/9;
      for(let k=0;k<n;k++)e+=B.A[k]*B.A[k];
      B.n=n;B.g=n?Math.min(1,1/Math.sqrt(e)):0;
      /* the memory the bounces are read from: long enough for the last of them, and made anew only when that grows */
      const need=(n?B.D[n-1]:0)+9000;let N=1<<16;while(N<need)N<<=1;if(!B.I||B.I.length<N){B.I=new Float32Array(N);B.Q=new Float32Array(N);B.M=N-1;B.w=0}}
    return B}
  takeLater(){const l=this.later;this.later=null;if(l)this.set({fig:l.fig,p:l.p,nrings:l.nr,nkrg:l.nk,nbrg:l.nb,bcyc:l.bc})}
  /* each ring's hits: k of them spread as evenly over n steps as they will go, turned by r. The first is the ring's accent */
  nmk(){const E=([n,k,r])=>{const a=new Uint8Array(n);k=Math.min(k,n);for(let i=0;i<k;i++)a[(Math.floor(i*n/k)+r)%n]=i?1:2;return a};this.npat=this.nr.map(E);this.nkpat=E(this.nk);
    const O=a=>{const o=new Uint16Array(a.length);let c=0;for(let i=0;i<a.length;i++){o[i]=c;if(a[i])c++}return o};this.nord=this.npat.map(O);this.nkord=O(this.nkpat);this.nbpat=E(this.nbr);this.nbord=O(this.nbpat)}
  step(s){if(this.later&&s>=this.later.at)this.takeLater();const p=this.p,F=this.fig,md=(x,m)=>((x%m)+m)%m,at=q=>F[q][md(s,F[q].length)],one=md(s,F[0].length)===0;
    if(this.fill&&s>=this.fill.to)this.fill=null;const Fl=this.fill&&s>=this.fill.from?this.fill:null,fa=q=>Fl?(Fl.rows[q]?Fl.rows[q][s-Fl.from]|0:0):at(q);
    this.ear+=.35*(this.earT-this.ear);if(!p.on)return;
    /* how far the drummer leans: nothing with listen at 0; with it full, from well under to well over as the ear goes from 0 to 1 */
    const Ls=Math.max(0,Math.min(1,p.listen)),e=this.ear,d=Ls*(e-.5),gh=1-Ls+2*Ls*e;let nod=1;if(this.nod&&one){nod=1.2;this.nod=0}
    /* The nest, as on Drift ring. Four rings of steps turn together, a giant one and three smaller ones inside it, each with a Euclidean rhythm and a drum of its own: the skin, the shaker, the wood, the snare.
       The rhythm is at some depth in the nest. It stays a lap at least (two bars at least, in a ring longer than that). Then, each time the ring it is in comes round, `eject` is the chance it is thrown out of it,
       and `pull` is how often that throw goes a ring further in and not a ring back out. Nested, every ring from the giant one in to the one it is in sounds; alone, only the one it is in.
       The kick has a ring of its own outside them all. A fill, while it lasts, plays in the rings' place. The page is told when the rhythm goes to another ring */
    if(p.nest){const R=this.nr,Qn=(cl,j,o)=>{this.hq={c:cl,j,d,o}},turn=(q,ord,j)=>Math.floor(s/q[0])*Math.min(q[1],q[0])+ord[j];
      {const kj=md(s,this.nk[0]),kh=this.nkpat[kj];if(kh&&p.kick){const cl=kh===2||md(s,8)===0?3:2;Qn(cl,kj,turn(this.nk,this.nkord,kj));this.hit(0,[0,.5,.84,1][cl]*(1+.14*d)*nod)}}
      {const N=Math.min(R[this.nd][0],32);this.nsince++;
        if(!p.nhold&&this.nsince>=N&&md(s,N)===0&&this.rnd()<p.eject){const dir=this.rnd()<p.pull?1:-1;let nd=this.nd+dir;if(nd<0||nd>3)nd=this.nd-dir;this.nd=nd;this.nsince=0;this.out.push({d:nd})}}
      if(Fl){const sk=fa(1),w=fa(2),c=fa(3),h=fa(4);if(sk){Qn(sk,s-Fl.from);this.hit(1,sk===1?.3*gh:[0,0,.8,1][sk]*(1+.3*d))}if(w){Qn(w,s-Fl.from);this.hit(2,w===1?.3*gh:[0,0,.75,1][w]*(1+.5*d))}
        if(c){Qn(c,s-Fl.from);this.hit(3,c===1?.25*gh:[0,0,.8,1][c]*(1+.3*d))}if(h){Qn(h,s-Fl.from);this.hit(4,[0,.38,.7,1][h]*(1+1.1*d)*nod,false,(h===3?.7:.05)+.8*d+(nod>1?.3:0))}}
      else for(let i=0;i<4;i++){if(!p.nall&&(p.nmode?i!==this.nd:i>this.nd))continue;const j=md(s,R[i][0]),hh=this.npat[i][j];if(!hh)continue;const cl=hh===2?3:2;Qn(cl,j,turn(R[i],this.nord[i],j));
        if(i===0)this.hit(1,[0,0,.8,1][cl]*(1+.3*d));else if(i===1)this.hit(4,[0,.38,.7,1][cl]*(1+1.1*d)*nod,false,(cl===3?.7:.05)+.8*d+(nod>1?.3:0));else if(i===2)this.hit(2,[0,0,.75,1][cl]*(1+.5*d));else this.hit(3,[0,0,.8,1][cl]*(1+.3*d))}
      /* the bass by rule (bgen): its ring says when; its notes are a short cycle taken in turn, stroke by stroke; and every brest-th stroke is left out. Three cycles of different lengths, so the line takes many bars to come round */
      if(p.bgen){const B=this.nbr,j=md(s,B[0]),hh=this.nbpat[j];if(hh){const o=turn(B,this.nbord,j),c=this.bcyc,x=c[((o%c.length)+c.length)%c.length],r=p.brest|0;if(x>0&&!(r>1&&md(o,r)===r-1))this.hit(5,hh===2?1.08:1,false,x-1)}}
      else{const b=at(5);if(b)this.hit(5,nod>1?1.08:1,false,b-1)}{const sb=at(6);if(sb)this.hit(6,[0,.45,.8,1][sb])}return}
    const k=at(0),sk=fa(1),w=fa(2),c=fa(3),h=fa(4),b=at(5),Q=(q,cl)=>{this.hq={c:cl,j:md(s,F[q].length),d}};
    if(k&&p.kick){Q(0,k);this.hit(0,[0,.5,.84,1][k]*(1+.14*d)*nod)}
    if(sk){Q(1,sk);this.hit(1,sk===1?.3*gh:[0,0,.8,1][sk]*(1+.3*d))}
    if(w){Q(2,w);this.hit(2,w===1?.3*gh:[0,0,.75,1][w]*(1+.5*d))}
    if(c){Q(3,c);this.hit(3,c===1?.25*gh:[0,0,.8,1][c]*(1+.3*d))}
    if(h){Q(4,h);this.hit(4,[0,.38,.7,1][h]*(1+1.1*d)*nod,false,(h===3?.7:.05)+.8*d+(nod>1?.3:0))}
    if(b)this.hit(5,nod>1?1.08:1,false,b-1);
    {const sb=at(6);if(sb)this.hit(6,[0,.45,.8,1][sb])}}
  run(L0,R0,SL,SR,a,b){if(b<=a)return;const sr=this.sr,TAU=6.283185307,bzOn=this.bzOn,EL=this.wl,ER=this.wr;
    for(let q=this.v.length-1;q>=0;q--){const v=this.v[q],L=bzOn&&v.bz?EL:L0,R=bzOn&&v.bz?ER:R0;let t=v.t,dead=false;
      if(v.k===0){const at=.003*sr,hold=.03*sr,KP=this.KP,KE=this.KE;let ph=v.ph,pe=v.pe,en=v.en;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+1.9*pe)/sr;pe*=KP;const env=t<at?t/at:t<hold?1:(en*=KE),y=Math.tanh(1.7*Math.sin(ph)*env)*1.07*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.pe=pe;v.en=en;dead=en<2e-4}
      else if(v.k===1){const at=.004*sr,dc=v.rel?this.BR:(v.dc?(t>2*sr?this.BT:v.dc):this.BD),dp=this.KP;let ph=v.ph,en=v.en,pe=v.pe;
        /* under 60 Hz the note is given more of its second harmonic and some of its third, so that a bass set an octave down can still be made out on small speakers */
        const lo=v.f<60?Math.min(1,(60-v.f)/30):0,h2=.35+.25*lo,h3=.2*lo;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+.02*pe)/sr;pe*=dp;const env=(t<at?t/at:1)*(en*=dc),y=Math.tanh(1.6*(Math.sin(ph)+h2*Math.sin(2*ph)+(h3?h3*Math.sin(3*ph):0))*env)*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.en=en;v.pe=pe;dead=en<3e-4}
      else if(v.k===2){const x=(v.pan+1)*.7853981634,gl=Math.cos(x)*1.4142,gr=Math.sin(x)*1.4142,at=(.003+.12*v.so)*sr,dc=v.rel?this.RL:v.dc,di=this.SI,ph=v.ph,pm=v.pm,ph2=v.ph2,shz=v.sh>0?.25+2.75*v.sh:0,fmk=1-.9*v.so,   /* shimmer: every partial has a twin a little higher, so the two beat, each pair at its own rate; soft: a slower strike with less of the bell's clang */
        nt=ph.length,f=v.f,T=this.T;let en=v.en,ei=v.ei;
        /* phases are kept in turns, not radians, so the table can be read straight off them */
        for(let i=a;i<b;i++,t++){const env=(t<at?t/at:1)*(en*=dc);ei*=di;const dx=.2228*ei*fmk;let y=0;
          for(let j=0;j<nt;j++){const w=f[j]/sr;let c=ph[j]+w;if(c>=1)c-=1;ph[j]=c;
            if(dx>2e-4){let m=pm[j]+2*w;if(m>=1)m-=1;pm[j]=m;const um=m*4096,km=um|0;c+=dx*(T[km]+(T[km+1]-T[km])*(um-km));c-=Math.floor(c)}
            const u=c*4096,k=u|0;y+=T[k]+(T[k+1]-T[k])*(u-k);
            if(shz){let c2=ph2[j]+(f[j]+shz*(1+.37*j))/sr;if(c2>=1)c2-=1;ph2[j]=c2;const u2=c2*4096,k2=u2|0;y+=.8*(T[k2]+(T[k2+1]-T[k2])*(u2-k2))}}
          y*=env*v.a;SL[i]+=y*gl;SR[i]+=y*gr}
        v.en=en;v.ei=ei;dead=en<1e-3}
      else if(v.k===10){/* the Thump: a long, soft, low sine with a short fall in pitch at its front, as the first pages had it. In over 8 ms, then fading with a time of 0.16 s */
        const at=.008*sr,TE=this.TE,TR=this.TR,dp=Math.exp(-.6*v.f/sr);let ph=v.ph,pe=v.pe,en=v.en,rg=v.rg;
        for(let i=a;i<b;i++,t++){ph+=TAU*v.f*(1+.6*pe)/sr;pe*=dp;if(v.rel)rg*=TR;const env=(t<at?t/at:(en*=TE))*rg,y=Math.sin(ph)*env*v.a;L[i]+=y;R[i]+=y}
        v.ph=ph;v.pe=pe;v.en=en;v.rg=rg;dead=en<2e-4||rg<1e-3}
      else if(v.k===9){/* a hit cut from the loop: read at the loop's own speed times Speed, in over a thousandth of a second, out over its last third */
        const S=v.S,n1=Math.min(S.len-2,v.end),fo=Math.max(0,n1-Math.max(96,n1*.33)),inc=v.inc,SLn=S.L,SRn=S.R;let pos=v.pos,rg=v.rg;
        for(let i=a;i<b;i++){if(pos>=n1){dead=true;break}if(v.rel){rg*=.9935;if(rg<1e-3){dead=true;break}}const j=pos|0,fr=pos-j,e=(pos<48?pos/48:1)*(pos>fo?(n1-pos)/(n1-fo):1)*v.a*rg;L[i]+=(SLn[j]+(SLn[j+1]-SLn[j])*fr)*e;R[i]+=(SRn[j]+(SRn[j+1]-SRn[j])*fr)*e;pos+=inc}
        v.pos=pos;v.rg=rg}
      else{const x=((v.pan||0)+1)*.7853981634,gl=Math.cos(x)*1.4142,gr=Math.sin(x)*1.4142;
        if(v.k===5||v.k===6){/* the skin and the wood: a few partials that fade at their own rates; the skin has a fall in pitch and a thud of noise at its front, the wood a click */
          const m=v.k===6?this.M2:this.M0,ph=v.ph,e=v.e,nm=ph.length,at=.001*sr;let be=v.be||0,lp=v.lp||0;
          for(let i=a;i<b;i++,t++){const w=TAU*v.f*(1+be)/sr;if(be)be*=m.bd;let y=0;for(let j=0;j<nm;j++){ph[j]+=w*m.r[j];e[j]*=m.d[j];y+=m.a[j]*e[j]*Math.sin(ph[j])}
            if(v.k===5){if(t<400){lp+=.12*((this.rnd()*2-1)*Math.exp(-t/(.004*sr))-lp);y+=lp*1.2}}else if(t<60)y+=(this.rnd()*2-1)*.5*(1-t/60);
            y*=v.a*(t<at?t/at:1);L[i]+=y*gl;R[i]+=y*gr}
          v.be=be;v.lp=lp;dead=t>(v.k===6?.35:.9)*sr}
        else if(v.k===7){/* the shaker: high noise, short, or longer when it is leant on */
          const f=2*Math.sin(Math.PI*Math.min(v.fc,sr*.16)/sr),at=.0015*sr,dc=Math.exp(-1/(v.tau*sr));let lp=v.lp,bp=v.bp,en=v.en;
          for(let i=a;i<b;i++,t++){const n=this.rnd()*2-1,hp=n-lp-.8*bp;bp+=f*hp;lp+=f*bp;const env=t<at?t/at:(en*=dc),y=(hp*.6+bp*.4)*env*v.a;L[i]+=y*gl;R[i]+=y*gr}
          v.lp=lp;v.bp=bp;v.en=en;dead=en<1e-4}
        else if(v.k===11){/* the snare: the head, two partials with a fall in pitch at the front, and the wires, noise in a wide band about 3.4 kHz, falling away above 7 kHz, that rattles with the head and rings a little longer */
          const ph=v.ph,e=v.e,at=.0008*sr,fw=2*Math.sin(Math.PI*Math.min(3400,sr*.2)/sr),d0=this.S0,d1=this.S1,bd=this.SB,wd=v.wd,wc=1-Math.exp(-6.283185307*Math.min(7000,sr*.3)/sr);let be=v.be,lp=v.lp,bp=v.bp,we=v.we,w1=v.w1;
          for(let i=a;i<b;i++,t++){const w=TAU*v.f*(1+be)/sr;be*=bd;ph[0]+=w;ph[1]+=w*1.59;e[0]*=d0;e[1]*=d1;const body=e[0]*Math.sin(ph[0])+.45*e[1]*Math.sin(ph[1]);
            we*=wd;const n=this.rnd()*2-1,hp=n-lp-1.3*bp;bp+=fw*hp;lp+=fw*bp;w1+=wc*(bp-w1);const wires=3*w1*we*(.55+.9*Math.abs(body));
            const y=(v.bl*body+v.wl*wires)*v.a*(t<at?t/at:1);L[i]+=y*gl;R[i]+=y*gr}
          v.be=be;v.lp=lp;v.bp=bp;v.we=we;v.w1=w1;dead=t>.6*sr}
        else{/* the snap: three quick bursts of mid noise and a short tail */
          const f=2*Math.sin(Math.PI*v.fc/sr);let lp=v.lp,bp=v.bp;
          for(let i=a;i<b;i++,t++){const ts=t/sr,env=ts<.01?Math.exp(-ts/.004):ts<.019?Math.exp(-(ts-.01)/.004):Math.exp(-(ts-.019)/.004)+.55*Math.exp(-(ts-.019)/.06);
            const n=this.rnd()*2-1,hp=n-lp-.4*bp;bp+=f*hp;lp+=f*bp;const y=bp*env*v.a;L[i]+=y*gl;R[i]+=y*gr}
          v.lp=lp;v.bp=bp;dead=t>.45*sr}}
      v.t=t;if(dead)this.v.splice(q,1)}}
  render(L,R,n,t0,SL,SR){const sr=this.sr,two=!!SL&&SL!==L;if(!two){SL=L;SR=R}this.tNow=t0;if(this.later&&t0>this.later.dead)this.takeLater();
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true;this.ns=null}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}if(two)for(let i=0;i<n;i++){SL[i]=0;SR[i]=0}
    if(!this.clocked||!(this.fb>0))return;
    if(this.ns==null||this.when(this.ns)<t0-.05){let s=Math.floor((t0-this.tref)*this.fb*4)-2;while(this.when(s)<t0)s++;this.ns=s}
    const bz=this.p.bz>.005&&n<=8192;this.bzOn=bz;if(bz){this.wl.fill(0,0,n);this.wr.fill(0,0,n)}
    const t1=t0+n/sr;let i0=0;
    for(;;){const ts=this.when(this.ns);if(ts>=t1)break;const at=Math.max(i0,Math.min(n-1,Math.round((ts-t0)*sr)));this.run(L,R,SL,SR,i0,at);i0=at;this.step(this.ns);this.ns++}
    this.run(L,R,SL,SR,i0,n);
    /* the bounces (Wash). The rows that are dropped do not go straight out. Each of their hits is let fall like a ball, by the rule the breaks have on Drift bliss strike: it comes back after a first gap,
       then again and again, every gap the last one times the same ratio (padding = orig*2^(-grav/K)), so the bounces close up and come to rest first gap / (1 - ratio) after the hit, a point the page puts on a line of the bar.
       A bounce is as much quieter as it is closer, to the power `bfade`, which is what a ball does when that is 1. And every bounce is moved in frequency by the same number of Hz more than the one before it. That is not
       a change of pitch: every partial goes up or down by the same amount, so the ratios between them go. It is done by taking the sound apart into two copies a quarter turn apart at every frequency (two chains
       of all-pass filters, Olli Niemitalo's pair: within 0.7 of a degree from about 25 Hz up at 48 kHz) and turning that pair at the shift's rate. The turning is counted from the clock, so with a shift of
       whole kicks a second every bounce is back in step with the others on every kick. A bounce train is held to the loudness of the one hit it came from. */
    if(bz){const B=this.bzGet(),I=B.I,Q=B.Q,M=B.M,w0=B.w,S=B.s,ca=B.ca,cb=B.cb,EL=this.wl,ER=this.wr;let d1=B.d1;
      for(let i=0;i<n;i++){const x=.5*(EL[i]+ER[i])+1e-18;let u=d1;d1=x;
        for(let k=0;k<4;k++){const o=k*4,y=ca[k]*(u+S[o+3])-S[o+1];S[o+1]=S[o];S[o]=u;S[o+3]=S[o+2];S[o+2]=y;u=y}
        Q[(w0+i)&M]=u;u=x;
        for(let k=0;k<4;k++){const o=16+k*4,y=cb[k]*(u+S[o+3])-S[o+1];S[o+1]=S[o];S[o]=u;S[o+3]=S[o+2];S[o+2]=y;u=y}
        I[(w0+i)&M]=u}
      const p=this.p,N=B.n,dry=p.bdry<0?0:p.bdry>1?1:+p.bdry,wet=B.g*Math.min(1,p.bz),D=B.D,A=B.A,PL=B.PL,PR=B.PR,dHz=(+p.bsm||0)*this.fb,th=dHz*(t0-this.tref),T2=6.283185307179586;
      for(let i=0;i<n;i++){L[i]+=dry*EL[i];R[i]+=dry*ER[i]}
      for(let k=0;k<N;k++){const a=A[k]*wet,gl=a*PL[k],gr=a*PR[k];let j=(w0-D[k])&M;
        if(dHz===0)for(let i=0;i<n;i++){const y=I[j];j=(j+1)&M;L[i]+=y*gl;R[i]+=y*gr}
        else{const f0=(k+1)*th,ang=T2*(f0-Math.floor(f0)),dw=T2*(k+1)*dHz/sr,cw=Math.cos(dw),sw=Math.sin(dw);let zr=Math.cos(ang),zi=Math.sin(ang);
          for(let i=0;i<n;i++){const y=I[j]*zr-Q[j]*zi;j=(j+1)&M;L[i]+=y*gl;R[i]+=y*gr;const z=zr*cw-zi*sw;zi=zr*sw+zi*cw;zr=z}}}
      B.w=(w0+n)&M;B.d1=d1}
    /* grit, for the drums and the bass together: an old sampler's coarser clock and fewer bits as Grit rises, and a little drive */
    {const gr=this.p.grit;if(gr>0){const hn=1+Math.floor(gr*6),qz=Math.pow(2,15-9*gr),dg=1+2.5*gr,dn=1/Math.tanh(dg),h=this.hold;
      for(let i=0;i<n;i++){if(this.hc<=0){h[0]=Math.round(L[i]*qz)/qz;h[1]=Math.round(R[i]*qz)/qz;this.hc=hn}this.hc--;L[i]=Math.tanh(h[0]*dg)*dn;R[i]=Math.tanh(h[1]*dg)*dn}}}
    /* a soft ceiling: at 2, so that a snare well over the rest still comes through whole */
    for(let i=0;i<n;i++){L[i]=Math.tanh(L[i]*.5)/.5;R[i]=Math.tanh(R[i]*.5)/.5}
    if(two)for(let i=0;i<n;i++){SL[i]=Math.tanh(SL[i]*1.1)/1.1;SR[i]=Math.tanh(SR[i]*1.1)/1.1}
  }
}
