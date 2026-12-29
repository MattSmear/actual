/* One loop read by several voices at once. Every voice plays the same recording the way tape would: at some ratio of the speed that keeps it in step with
   the kick, with its pitch moved by the same ratio. A voice at 1 is the loop locked to the kick. Any other voice runs ahead or falls behind, and every
   so often snaps back to where the locked loop is: on its own period, or, with no period, whenever the page calls a reset.
   Where a voice reads from is worked out from the clock alone, so nothing can drift. A snap is a 4 ms fade from the old place to the new.
   The same class runs on the audio thread and, where that will not load, on the page thread. It keeps the name the page's loader expects. */
class Pads{
  constructor(sr){this.sr=sr;this.p={on:false,level:.35,beats:16,bpk:1,tone:1,grit:0,wow:0};this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;
    this.bL=null;this.bR=null;this.bN=0;this.vs=[];this.anc=0;this.ancOld=0;this.ancAt=-1e9;this.ancN=null;this.lp=[0,0,0,0];this.hold=[0,0];this.hc=0;this.out=[]}
  /* q: speed against the locked loop. per: kicks between snaps, 0 for none. ph: 0, or .5 to snap half a period late. g, gl, gr: level, and left and right */
  set(o){if(o.clock)this.pend=o.clock;if(o.p)for(const k in o.p)this.p[k]=o.p[k];
    if(o.buf){this.bL=o.buf.L;this.bR=o.buf.R||o.buf.L;this.bN=o.buf.L.length}
    if(o.anc!=null)this.ancN=o.anc;
    if(o.voices){const seen=new Set();
      for(const w of o.voices){let v=this.vs.find(x=>!x.die&&x.id===w.id);
        if(v&&v.q===w.q&&v.per===w.per&&v.ph===w.ph){v.g=w.g;v.gl=w.gl;v.gr=w.gr}
        else{if(v)v.die=true;this.vs.push({id:w.id,q:w.q,per:w.per,ph:w.ph,g:w.g,gl:w.gl,gr:w.gr,cg:w.g,cl:w.gl,cr:w.gr,a:0,die:false})}seen.add(w.id)}
      for(const v of this.vs)if(!seen.has(v.id))v.die=true;
      if(this.vs.length>10)this.vs=this.vs.filter(v=>!v.die).concat(this.vs.filter(v=>v.die).slice(-4))}}
  render(L,R,n,t0){
    const sr=this.sr,p=this.p;
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(!p.on||!this.clocked||!this.bN||!(this.fb>0)){this.vs=this.vs.filter(v=>!v.die);for(const v of this.vs)v.a=0;return}
    const N=this.bN,bL=this.bL,bR=this.bR,fb=this.fb,tref=this.tref,K=p.bpk/p.beats*N,xk=.004*fb,da=1/(.008*sr),sm=1-Math.exp(-1/(.012*sr)),wowA=p.wow*N*fb*p.bpk/p.beats;
    {const f0=(t0-tref)*fb;if(this.ancN!=null&&f0>=this.ancN){this.ancOld=this.anc;this.anc=this.ancN;this.ancAt=f0;this.ancN=null}}
    const anc=this.anc,ancOld=this.ancOld,ancAt=this.ancAt;
    const rd=(buf,x)=>{x-=Math.floor(x/N)*N;const i=Math.floor(x),f=x-i,a=buf[(i-1+N)%N],b=buf[i],c=buf[(i+1)%N],d=buf[(i+2)%N];return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))};
    for(const v of this.vs){const q=v.q,per=v.per,ph=v.ph;
      for(let i=0;i<n;i++){const t=t0+i/sr,f=(t-tref)*fb,w=wowA?wowA*(.0035*Math.sin(2.325*t)+.002*Math.sin(7.1*t+1.3)+.0012*Math.sin(18.2*t+.4)):0;let pos,old=0,mix=1;
        if(per>0){const u=f/per-ph,fr=(Math.floor(u)+ph)*per,s=f-fr;pos=K*(fr+q*s);if(s<xk&&q!==1){mix=s/xk;old=K*(fr-per+q*(s+per))}}
        else{const s=f-ancAt;pos=K*(anc+q*(f-anc));if(s<xk&&q!==1){mix=Math.max(0,s/xk);old=K*(ancOld+q*(f-ancOld))}}
        v.a=v.die?Math.max(0,v.a-da):Math.min(1,v.a+da);v.cg+=sm*(v.g-v.cg);v.cl+=sm*(v.gl-v.cl);v.cr+=sm*(v.gr-v.cr);
        let l=rd(bL,pos+w),r=rd(bR,pos+w);if(mix<1){l=l*mix+rd(bL,old+w)*(1-mix);r=r*mix+rd(bR,old+w)*(1-mix)}
        const g=v.a*v.cg;L[i]+=l*g*v.cl;R[i]+=r*g*v.cr}}
    this.vs=this.vs.filter(v=>!(v.die&&v.a<=0));
    /* the sampler and the tape, for all the voices together: a coarser clock and fewer bits as Grit rises, then a little drive, then the tone filter */
    const lev=p.level,tone=1-Math.exp(-6.2832*Math.min(.45*sr,500*Math.pow(36,p.tone))/sr),gr=p.grit,hn=1+Math.floor(gr*6),qz=Math.pow(2,15-9*gr),dg=1+2.5*gr,dn=1/Math.tanh(dg),z=this.lp;
    for(let i=0;i<n;i++){let l=L[i],r=R[i];
      if(gr>0){if(this.hc<=0){this.hold[0]=Math.round(l*qz)/qz;this.hold[1]=Math.round(r*qz)/qz;this.hc=hn}this.hc--;l=Math.tanh(this.hold[0]*dg)*dn;r=Math.tanh(this.hold[1]*dg)*dn}
      z[0]+=tone*(l-z[0]);z[1]+=tone*(z[0]-z[1]);z[2]+=tone*(r-z[2]);z[3]+=tone*(z[2]-z[3]);L[i]=z[1]*lev;R[i]=z[3]*lev}
  }
}
