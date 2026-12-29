/* One loop read by several voices at once. Every voice plays the same recording the way tape would: at some ratio of the speed that keeps it in step with
   the kick, with its pitch moved by the same ratio. A voice at 1 is the loop locked to the kick. Any other voice runs ahead or falls behind, and every
   so often snaps back to where the locked loop is: on its own period, or, with no period, whenever the page calls a reset.
   Where a voice reads from is worked out from the clock alone, so nothing can drift. A snap is a 4 ms fade from the old place to the new.

   Bounce and sign, after the player's own MATLAB pieces. With Gravity up, a voice with a period no longer reads on between its snaps. At each snap it drops
   a snippet like a ball: the snippet plays once, then again and again from its start, each repeat cut shorter by the same ratio (padding = orig*2^(-grav/K))
   and quieter (exp(-grav/D)), until a repeat is too short or too quiet, or the drop has run three periods. Drops overlap, as they did on the tape.
   Cuts land on the loop's zero crossings (nearzero). How long the snippet is, how fast it shrinks and how fast it fades come from the same sums of beat
   numbers the scripts used, a different sum for each of the four voices, so no two drops are alike and none is random.
   A voice's sign acts on every repeat: minus takes the repeat's own reversal, left and right swapped, away from it (bouncey-fliplr(flipud(bouncey)));
   plus adds it. With Gravity at nothing, a signed voice treats each stretch between two snaps as one such piece.
   Four things keep the drops from piling up. Fade is how fast the repeats grow quiet: slow as the scripts' lead (exp(-grav/48)), or fast as their
   drums, a few repeats and gone. Duck: each new drop of a voice pushes that voice's earlier drops down. Entries: each voice's drops come in an eighth
   of a kick after the voice before it, as the scripts' lead, side and bass did, so the voices do not all land on one instant. And the hold: however many
   of a voice's pieces sound at once, together they are no louder than the voice played plain.
   One at a time. Layered, the voices are several drummers at several speeds. With `one` set they are one drummer, cut between places: at each snap a voice
   takes the drummer, from the place the locked loop has reached, and keeps it until another voice snaps or its hold runs out (`hold`, the share of its period
   it keeps). When two snap on one instant the one with the longer period takes it, so the rarer event is heard; voices with the same period take it in turn.
   While nobody holds it, the voices with no period sound, a kick each in turn; with none of those there is a rest. A voice's own drops cut each other too.
   `every`: with Gravity up, only the last snap of every so many drops a bounce and the rest read on, so a bounce is a fill and not a state.
   Layered, the voices share the level: however many there are, together they come to about the strength of one.
   The same class runs on the audio thread and, where that will not load, on the page thread. It keeps the name the page's loader expects. */
class Pads{
  constructor(sr){this.sr=sr;this.p={on:false,level:.35,beats:16,bpk:1,tone:1,grit:0,wow:0,grav:0,snip:0,fade:.5,duck:0,stag:0,one:0,hold:1,every:1};this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;
    this.bL=null;this.bR=null;this.qL=null;this.qR=null;this.bN=0;this.bsr=44100;this.zc=null;this.vs=[];this.anc=0;this.ancOld=0;this.ancAt=-1e9;this.ancN=null;this.lp=[0,0,0,0];this.hold=[0,0];this.hc=0;this.out=[];this.ow=null;this.cand=new Int8Array(8);this.sh=1}
  /* q: speed against the locked loop. per: kicks between snaps, 0 for none. ph: 0, or .5 to snap half a period late. g, gl, gr: level, and left and right.
     sg: the sign, -1, 0 or 1. vi: which of the four voices it is, for the sums */
  set(o){if(o.clock)this.pend=o.clock;if(o.p)for(const k in o.p)this.p[k]=o.p[k];
    if(o.buf){this.bL=o.buf.L;this.bR=o.buf.R||o.buf.L;this.bN=o.buf.L.length;this.bsr=o.buf.sr||44100;
      /* the same loop with a little of itself added round the join, so a piece's read needs no wrapping of each neighbour */
      {const N=this.bN,pad=b=>{const q=new Float32Array(N+3);for(let i=0;i<N+3;i++)q[i]=b[(i-1+N)%N];return q};this.qL=pad(this.bL);this.qR=this.bR===this.bL?this.qL:pad(this.bR)}
      /* where the left side changes sign: z=find(diff(x>=0)~=0) */
      const b=this.bL,N=this.bN,z=[];let s=b[0]>=0;for(let i=1;i<N;i++){const t=b[i]>=0;if(t!==s){z.push(i);s=t}}this.zc=Int32Array.from(z);for(const v of this.vs)v.ch=[]}
    if(o.anc!=null)this.ancN=o.anc;
    if(o.voices){const seen=new Set();
      for(const w of o.voices){let v=this.vs.find(x=>!x.die&&x.id===w.id);
        if(v&&v.q===w.q&&v.per===w.per&&v.ph===w.ph){v.g=w.g;v.gl=w.gl;v.gr=w.gr;v.sg=w.sg|0;v.vi=w.vi|0}
        else{if(v)v.die=true;this.vs.push({id:w.id,q:w.q,per:w.per,ph:w.ph,g:w.g,gl:w.gl,gr:w.gr,sg:w.sg|0,vi:w.vi|0,cg:w.g,cl:w.gl,cr:w.gr,a:0,die:false,ch:[],ver:'',hs:1,gt:this.p.one?0:1,oi:-99})}seen.add(w.id)}
      for(const v of this.vs)if(!seen.has(v.id))v.die=true;
      if(this.vs.length>10)this.vs=this.vs.filter(v=>!v.die).concat(this.vs.filter(v=>v.die).slice(-4))}}
  /* the zero crossing nearest a place in the loop, if there is one within 12 ms of it */
  nz(x){const z=this.zc,n=z?z.length:0;if(!n)return x;const N=this.bN,base=Math.floor(x/N)*N,y=x-base;let lo=0,hi=n-1;while(lo<hi){const m=(lo+hi)>>1;if(z[m]<y)lo=m+1;else hi=m}
    let best=z[lo],d=Math.abs(z[lo]-y);if(lo>0&&y-z[lo-1]<d){best=z[lo-1];d=y-z[lo-1]}if(z[0]+N-y<d){best=z[0]+N;d=z[0]+N-y}if(y-(z[n-1]-N)<d){best=z[n-1]-N;d=y-(z[n-1]-N)}
    return d<=.012*this.bsr?base+best:x}
  /* one drop: the pieces a voice plays from its snap number j on. Times are in kicks from the snap, places in samples of the loop */
  chain(v,j,K,fb,dl){const p=this.p,per=v.per,fr=(j+v.ph)*per,Kq=K*v.q,sg=v.sg,g=p.grav,c={j,fr:fr+dl,p0:K*fr,st:[],ln:[],am:[],sg:[],sw:[],end:0,k:0},
      push=(len,a,s,w)=>{c.st.push(c.end);c.ln.push(len);c.am.push(a);c.sg.push(s);c.sw.push(w);c.end+=len};
    const md=(a,b)=>((a%b)+b)%b,ev=p.every|0;
    if(!(g>0)||(ev>1&&md(j,ev)!==ev-1)){push(per,1,sg,0);return c}
    const now=md(j,96)+1,bar=md(Math.floor(fr/4),8)+1,beat=md(j,4)+1,vi=v.vi&3;
    /* the snippet is the period over m: spb/(mod(now^bar,2^fill)+1) for the first voice, and the other voices' divisors for the others, which are not whole numbers */
    let m=p.snip;if(!(m>0))m=vi===0?(Math.pow(now,bar)%4)+1:vi===1?(Math.pow(now,bar)%4.5369)+1:vi===2?(Math.pow(now,5)%1.44)+1:((11*now)%1.050625)+1;if(!(m>=1))m=1;
    const p0=this.nz(K*fr),want0=Kq*per/m;let Ls=this.nz(p0+want0)-p0;if(!(Ls>8))Ls=want0;
    /* Kv: repeats for the length to halve, from 48 at the least Gravity to 2 at the most, a different rate for each voice as in the scripts.
       D: repeats for the level to fall to 1/e. The scripts' drums used mod(beat*7,12)+1 = 8, 3, 10, 5 on four snaps running, which is Fade at its middle;
       at its least that is six times slower, about the lead's 48, and at its most six times faster, one repeat or two */
    const fd=p.fade>=0&&p.fade<=1?p.fade:.5,Kv=48*Math.pow(1/24,g)*[1,1.5,2,3][vi],D=((beat*7)%12+1)*6*Math.pow(1/36,fd),cap=3*per,lmin=.006*fb;
    c.p0=p0;push(Ls/Kq,1,0,0);
    for(let n=0;n<240&&c.end<cap;n++){const want=Ls*Math.pow(2,-n/Kv),a=Math.exp(-n/D);let len=this.nz(p0+want)-p0;if(!(len>8))len=want;if(want/Kq<lmin||a<.15)break;push(len/Kq,a,sg,n&1)}
    if(c.end>cap){const k=c.ln.length-1;c.ln[k]-=c.end-cap;c.end=cap}
    return c}
  render(L,R,n,t0){
    const sr=this.sr,p=this.p;
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(!p.on||!this.clocked||!this.bN||!(this.fb>0)){this.vs=this.vs.filter(v=>!v.die);for(const v of this.vs)v.a=0;return}
    const N=this.bN,bL=this.bL,bR=this.bR,fb=this.fb,tref=this.tref,K=p.bpk/p.beats*N,xk=.004*fb,da=1/(.008*sr),sm=1-Math.exp(-1/(.012*sr)),wowA=p.wow*N*fb*p.bpk/p.beats;
    {const f0=(t0-tref)*fb;if(this.ancN!=null&&f0>=this.ancN){this.ancOld=this.anc;this.anc=this.ancN;this.ancAt=f0;this.ancN=null}}
    const anc=this.anc,ancOld=this.ancOld,ancAt=this.ancAt,grav=p.grav>0;
    /* one at a time: for every sample of the block, which voice has the drummer. 0 and up is a voice with a period, -1 and down a voice without one, -100 a rest */
    const one=!!p.one,gUp=1-Math.exp(-1/(.0004*sr)),gDn=1-Math.exp(-1/(.003*sr));let ow=null;   /* a voice comes in at once, so the hit on its snap keeps its front, and goes out over a few thousandths of a second */
    if(one){const live=this.vs.filter(v=>!v.die).sort((a,b)=>a.vi-b.vi),pv=live.filter(v=>v.per>0),fv=live.filter(v=>!(v.per>0)),np=pv.length,nf=fv.length,hold=Math.max(.02,Math.min(1,p.hold>0?p.hold:1)),cand=this.cand;
      for(const v of this.vs)v.oi=-99;pv.forEach((v,a)=>{v.oi=a});fv.forEach((v,a)=>{v.oi=-1-a});
      if(!this.ow||this.ow.length<n)this.ow=new Int8Array(n);ow=this.ow;
      for(let i=0;i<n;i++){const f=(t0+i/sr-tref)*fb;let bs=-1e18,bp=0,m=0,jb=0;
        for(let a=0;a<np;a++){const v=pv[a],js=Math.floor(f/v.per-v.ph),ls=(js+v.ph)*v.per;if(f-ls>=hold*v.per)continue;
          if(ls>bs+1e-7||(ls>bs-1e-7&&v.per>bp+1e-7)){bs=ls;bp=v.per;m=0;cand[m++]=a;jb=js}else if(ls>bs-1e-7&&v.per>bp-1e-7&&m<8)cand[m++]=a}
        ow[i]=m?cand[((jb%m)+m)%m]:nf?-1-((Math.floor(f)%nf+nf)%nf):-100}}
    const rd=(buf,x)=>{x-=Math.floor(x/N)*N;const i=Math.floor(x),f=x-i,a=buf[(i-1+N)%N],b=buf[i],c=buf[(i+1)%N],d=buf[(i+2)%N];return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))};
    for(const v of this.vs){const q=v.q,per=v.per,ph=v.ph;
      if(per>0&&(grav||v.sg)){
        /* pieces: the drops that can still be sounding are those of this snap and, with Gravity up, the three before it */
        if(ow&&!v.die&&v.gt<1e-4){let any=false;const oi=v.oi;for(let i=0;i<n;i++)if(ow[i]===oi){any=true;break}if(!any){v.gt=0;v.a=1;v.cg=v.g;v.cl=v.gl;v.cr=v.gr;continue}}
        const dl=p.stag&&!one?(v.vi&3)/8:0,ver=p.grav+'|'+p.snip+'|'+p.fade+'|'+dl+'|'+v.sg+'|'+v.vi+'|'+K+'|'+fb+'|'+(p.every|0),f0=(t0-tref)*fb,j1=Math.floor((f0-dl+n/sr*fb)/per-ph),j0=Math.floor((f0-dl)/per-ph)-(grav?(one?1:3):0);
        if(v.ver!==ver){v.ver=ver;v.ch=[]}v.ch=v.ch.filter(c=>c.j>=j0&&c.j<=j1);for(let j=j0;j<=j1;j++)if(!v.ch.some(c=>c.j===j))v.ch.push(this.chain(v,j,K,fb,dl));
        const Kq=K*q,edge=sr/fb/24,qL=this.qL,qR=this.qR,mono=qL===qR,df=fb/sr,   /* edge: every piece fades in and out over 24 samples, half a millisecond */
          /* Duck: a drop is turned down once for each later drop of its voice, over 8 ms at that drop's start */
          dk=grav?(one?0:1-Math.max(0,Math.min(1,p.duck||0))):1,pw=[1,dk,dk*dk,dk*dk*dk,0],rmp=1/(.008*fb),hc=1-Math.exp(-1/(.006*sr)),
          lv=grav?.8:1;   /* a drop keeps replaying the front of a hit, which is the loud part, so the bounce is turned down a little to sit where the plain break sat */
        if(!this.tl||this.tl.length<n){this.tl=new Float32Array(n);this.tr=new Float32Array(n);this.tw=new Float32Array(n);this.tp=new Float32Array(n)}
        const tl=this.tl,tr=this.tr,tw=this.tw,tp=this.tp;for(let i=0;i<n;i++){tl[i]=0;tr[i]=0;tp[i]=0}
        if(wowA)for(let i=0;i<n;i++){const t=t0+i/sr;tw[i]=wowA*(.0035*Math.sin(2.325*t)+.002*Math.sin(7.1*t+1.3)+.0012*Math.sin(18.2*t+.4))}else for(let i=0;i<n;i++)tw[i]=0;
        /* one drop at a time through the block. A read takes four neighbours from the loop that carries its own join */
        for(const c of v.ch){const st=c.st,lns=c.ln,am=c.am,sgs=c.sg,sws=c.sw,last=lns.length-1,end=c.end,p0=c.p0-Math.floor(c.p0/N)*N;let s=f0-c.fr,k=c.k;if(s<st[k])k=0;
          for(let i=0;i<n;i++,s+=df){if(s<0||s>=end)continue;while(k<last&&s>=st[k]+lns[k])k++;
            let dg=1;if(dk<1&&s>=per){const gen=Math.min(4,Math.floor(s/per)),u=(s-gen*per)*rmp;dg=u<1?pw[gen-1]+(pw[gen]-pw[gen-1])*u:pw[gen]}
            const ln=lns[k],tau=s-st[k],e=(tau<ln-tau?tau:ln-tau)*edge,a0g=am[k]*dg,a=a0g*(e<1?(e>0?e:0):1),sg=sgs[k],A=sws[k]?qR:qL;tp[i]+=a0g*a0g;
            let x=p0+Kq*tau+tw[i];if(x>=N||x<0)x-=Math.floor(x/N)*N;let j=x|0,f=x-j,a0=A[j],b0=A[j+1],c0=A[j+2],d0=A[j+3],fl=b0+.5*f*(c0-a0+f*(2*a0-5*b0+4*c0-d0+f*(3*(b0-c0)+d0-a0))),fr2=fl;
            if(!mono){const B=sws[k]?qL:qR;a0=B[j];b0=B[j+1];c0=B[j+2];d0=B[j+3];fr2=b0+.5*f*(c0-a0+f*(2*a0-5*b0+4*c0-d0+f*(3*(b0-c0)+d0-a0)))}
            if(sg){let y=p0+Kq*(ln-tau)+tw[i];if(y>=N||y<0)y-=Math.floor(y/N)*N;j=y|0;f=y-j;a0=A[j];b0=A[j+1];c0=A[j+2];d0=A[j+3];const ra=b0+.5*f*(c0-a0+f*(2*a0-5*b0+4*c0-d0+f*(3*(b0-c0)+d0-a0)));let rb=ra;
              if(!mono){const B=sws[k]?qL:qR;a0=B[j];b0=B[j+1];c0=B[j+2];d0=B[j+3];rb=b0+.5*f*(c0-a0+f*(2*a0-5*b0+4*c0-d0+f*(3*(b0-c0)+d0-a0)))}
              /* the piece and its own reversal, the reversal's left and right swapped */
              tl[i]+=.75*a*(fl+sg*rb);tr[i]+=.75*a*(fr2+sg*ra)}
            else{tl[i]+=a*fl;tr[i]+=a*fr2}}
          c.k=k}
        /* the hold: the voice's pieces together are kept to the strength of one */
        for(let i=0;i<n;i++){v.a=v.die?Math.max(0,v.a-da):Math.min(1,v.a+da);v.cg+=sm*(v.g-v.cg);v.cl+=sm*(v.gl-v.cl);v.cr+=sm*(v.gr-v.cr);const P=tp[i];v.hs+=hc*((P>1?1/Math.sqrt(P):1)-v.hs);{const tg=ow&&!v.die?(ow[i]===v.oi?1:0):ow?v.gt:1;v.gt+=(tg>v.gt?gUp:gDn)*(tg-v.gt)}const g=v.a*v.cg*v.hs*lv*v.gt;L[i]+=tl[i]*g*v.cl;R[i]+=tr[i]*g*v.cr}
        continue}
      if(ow&&!v.die&&v.gt<1e-4){let any=false;const oi=v.oi;for(let i=0;i<n;i++)if(ow[i]===oi){any=true;break}if(!any){v.gt=0;v.a=1;v.cg=v.g;v.cl=v.gl;v.cr=v.gr;continue}}
      for(let i=0;i<n;i++){const t=t0+i/sr,f=(t-tref)*fb,w=wowA?wowA*(.0035*Math.sin(2.325*t)+.002*Math.sin(7.1*t+1.3)+.0012*Math.sin(18.2*t+.4)):0;let pos,old=0,mix=1;
        if(per>0){const u=f/per-ph,fr=(Math.floor(u)+ph)*per,s=f-fr;pos=K*(fr+q*s);if(s<xk&&q!==1){mix=s/xk;old=K*(fr-per+q*(s+per))}}
        else{const s=f-ancAt;pos=K*(anc+q*(f-anc));if(s<xk&&q!==1){mix=Math.max(0,s/xk);old=K*(ancOld+q*(f-ancOld))}}
        v.a=v.die?Math.max(0,v.a-da):Math.min(1,v.a+da);v.cg+=sm*(v.g-v.cg);v.cl+=sm*(v.gl-v.cl);v.cr+=sm*(v.gr-v.cr);
        let l=rd(bL,pos+w),r=rd(bR,pos+w);if(mix<1){l=l*mix+rd(bL,old+w)*(1-mix);r=r*mix+rd(bR,old+w)*(1-mix)}
        {const tg=ow&&!v.die?(ow[i]===v.oi?1:0):ow?v.gt:1;v.gt+=(tg>v.gt?gUp:gDn)*(tg-v.gt)}const g=v.a*v.cg*v.gt;L[i]+=l*g*v.cl;R[i]+=r*g*v.cr}}
    /* layered, the voices share the level */
    let nl=0;for(const v of this.vs)if(!v.die)nl++;const share=one||nl<2?1:1/Math.sqrt(nl),sc=1-Math.exp(-1/(.03*sr));
    this.vs=this.vs.filter(v=>!(v.die&&v.a<=0));
    /* the sampler and the tape, for all the voices together: a coarser clock and fewer bits as Grit rises, then a little drive, then the tone filter */
    const lev=p.level,tone=1-Math.exp(-6.2832*Math.min(.45*sr,500*Math.pow(36,p.tone))/sr),gr=p.grit,hn=1+Math.floor(gr*6),qz=Math.pow(2,15-9*gr),dg=1+2.5*gr,dn=1/Math.tanh(dg),z=this.lp;
    for(let i=0;i<n;i++){let l=L[i],r=R[i];
      if(gr>0){if(this.hc<=0){this.hold[0]=Math.round(l*qz)/qz;this.hold[1]=Math.round(r*qz)/qz;this.hc=hn}this.hc--;l=Math.tanh(this.hold[0]*dg)*dn;r=Math.tanh(this.hold[1]*dg)*dn}
      z[0]+=tone*(l-z[0]);z[1]+=tone*(z[0]-z[1]);z[2]+=tone*(r-z[2]);z[3]+=tone*(z[2]-z[3]);this.sh+=sc*(share-this.sh);L[i]=z[1]*lev*this.sh;R[i]=z[3]*lev*this.sh}
  }
}
