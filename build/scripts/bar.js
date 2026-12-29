/* One bar of sound, played round and round in time with the kick. The page computes each bar as a table and hands it over; this only reads it.
   A new table comes in just before the bar line it is meant for, faded in over a thirtieth of a second, so the first hit of the new bar is whole.
   The same class runs on the audio thread and, where that will not load, on the page thread. It keeps the name the page's loader expects. */
class Pads{
  constructor(sr){this.sr=sr;this.p={on:false,level:.7};this.tref=0;this.fb=1.72;this.clocked=false;this.pend=null;this.cur=null;this.old=null;this.nxt=null;this.g=1;this.out=[]}
  set(o){if(o.clock)this.pend=o.clock;if(o.p)for(const k in o.p)this.p[k]=o.p[k];if(o.buf)this.nxt={L:o.buf.L,R:o.buf.R||o.buf.L,N:o.buf.L.length,at:o.buf.at}}
  render(L,R,n,t0){
    const sr=this.sr,p=this.p;
    if(this.pend&&t0>=this.pend.at-1e-4){this.tref=this.pend.tref;this.fb=this.pend.fb;this.pend=null;this.clocked=true}
    for(let i=0;i<n;i++){L[i]=0;R[i]=0}
    if(!this.cur&&this.nxt){this.cur=this.nxt;this.nxt=null;this.g=1}
    if(!p.on||!this.clocked||!(this.fb>0)||!this.cur)return;
    const turn=this.fb/4,XF=.03,dg=1/(XF*sr),lev=p.level;
    const rd=(b,N,x)=>{const i=Math.floor(x),f=x-i,a=b[(i-1+N)%N],c=b[i%N],d=b[(i+1)%N],e=b[(i+2)%N];return c+.5*f*(d-a+f*(2*a-5*c+4*d-e+f*(3*(c-d)+e-a)))};
    for(let i=0;i<n;i++){const f=(t0+i/sr-this.tref)*turn,ph=f-Math.floor(f);
      if(this.nxt&&(this.nxt.at==null||f>=this.nxt.at-XF*turn)){this.old=this.cur;this.cur=this.nxt;this.nxt=null;this.g=0}
      let c=this.cur,l=rd(c.L,c.N,ph*c.N),r=rd(c.R,c.N,ph*c.N);
      if(this.g<1){const o=this.old,g=this.g;l=l*g+rd(o.L,o.N,ph*o.N)*(1-g);r=r*g+rd(o.R,o.N,ph*o.N)*(1-g);this.g=Math.min(1,g+dg);if(this.g>=1)this.old=null}
      /* a soft ceiling, so a bar whose bands all arrive at once does not clip */
      L[i]=Math.tanh(l*1.3)/1.3*lev;R[i]=Math.tanh(r*1.3)/1.3*lev}
  }
}
