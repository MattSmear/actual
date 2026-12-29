  /* ---------- the cell ----------
     Every drum, and the bass, goes through a cell of its own, built after the published description of MicroDrum, Robert Henke's Max for Live device (2014), which is itself an 8-bit drum machine's sample cell. Written from that description alone: none of its code is here.
     A sound is read out by a clock. Tune is the clock's speed, so a sound tuned down is slower and its steps are coarser. Each value is held until the next tick, as a converter holds it. Down keeps one value in so many.
     8 bits are a sign, three bits of exponent and four of step, the companding of the converters those machines had: the error is a fixed share of the sound, so it falls with the sound and is nothing when the sound is nothing. 12 are even steps.
     After the converter: a decay, which is volume; Damp, which fades what is above 500 Hz sooner than the rest; and Cut, a low-pass of 24 dB an octave.
     p.cell holds one of these for each row: tn the clock's speed, dc the decay in seconds (0 none), dm the damping in seconds (0 none), dn, ct in Hz, st how much of the front is left off, b12, fr, rp how far a hit is thrown to a side, lv, sn */
  q8(x){const s=x<0?-1:1,m=(s*x*8158+33)|0,g=26-Math.clz32(m);return s*(((((m>>(g+1))&15)*2+33)<<g)-33)/8158}
  q12(x){return Math.round(x*2047)/2047}
  mono(S){if(!S.M){if(S.L===S.R)S.M=S.L;else{const n=S.len,M=new Float32Array(n);for(let i=0;i<n;i++)M[i]=.5*(S.L[i]+S.R[i]);S.M=M}}return S.M}
  /* Free. The sound's own fading is taken out of it over the stretch where it is within 30 dB of its top, that stretch is joined into a ring that never stops turning, and a hit opens the volume on whatever is passing. The fading is put back as the volume's decay. So no two hits are the same, and all are the same sound */
  flat(S){if(S.F)return S.F;const M=this.mono(S),r=S.r||this.krate,n=M.length,w=Math.max(16,Math.round(.004*r)),nw=Math.max(1,Math.floor(n/w)),e=new Float32Array(nw+1);let pk=1e-9,p=0;
    for(let k=0;k<nw;k++){let s=0;for(let i=k*w;i<(k+1)*w;i++)s+=M[i]*M[i];e[k]=Math.sqrt(s/w);if(e[k]>pk){pk=e[k];p=k}}e[nw]=e[nw-1];
    let z=p+1,t20=0;while(z<nw&&e[z]>.0316*pk){if(!t20&&e[z]<.1*pk)t20=z-p;z++}if(!t20)t20=Math.max(1,z-p);
    const a=p*w,len=Math.max(Math.min(n-a,64),Math.min(n-a,(z-p)*w,Math.round(.4*r))),xf=Math.floor(len/4),N=Math.max(16,len-xf),f=i=>{const u=(a+i)/w-.5,k=Math.max(0,Math.min(nw-1,Math.floor(u))),h=Math.max(0,Math.min(1,u-k)),v=e[k]+(e[k+1]-e[k])*h;return a+i<n?M[a+i]/Math.max(v,.02*pk)*pk:0},d=new Float32Array(N);
    for(let i=0;i<N;i++)d[i]=i<xf?f(i)*Math.sqrt(i/xf)+f(N+i)*Math.sqrt(1-i/xf):f(i);
    return S.F={d,n:N,tau:Math.max(.012,t20*w/r/2.3026)}}
  /* a sine in place of the drum's sound (on the device, a touch on its ~ fills the memory with one). Its pitches are the square's own notes, taken in turn, each brought by octaves into the drum's register; the kick's is the tuned kick's, and the bass's is the note its rule has come to */
  sine(i,vel,tap,x){const p=this.p,dl=(p.dlev||(tap?.7:0))*(i===3?(p.snl>=0?p.snl:1):1),lv=i===0?1.1*(p.klev||(tap?.5:0)):i===5?.42*p.blev:[0,.6,.3,.22,.12][i]*dl;if(!(lv>0))return;
    let f;if(i===0)f=p.kt===0&&p.kfT>1?p.kfT:p.kf;else if(i===5){const b=p.bs&&p.bs.length?p.bs:[55];f=b[Math.max(0,Math.min(b.length-1,x|0))]}
    else{const F=p.fs&&p.fs.length?p.fs:[110],q=this.hq,n=F.length,o=q.o!=null?q.o:q.j,lo=[0,110,440,220,880][i];f=F[p.kdraw===1?Math.floor(this.rnd()*n):((o%n)+n)%n];while(f<lo)f*=2;while(f>=2*lo)f/=2}
    for(const v of this.v)if(v.row===i&&(v.k===12||(i===5&&v.k===1)))v.rel=1;
    this.v.push({k:12,t:0,row:i,pos:0,f,a:vel*lv,tau:i===5?(p.bdec>0?p.bdec:.8):[1.2,.9,.7,.5,.35][i],rel:0,rg:1})}
  cellIn(v,i,c){v.ce=1;v.row=i;v.f0=v.f;v.cp=Math.max(-1,Math.min(1,(v.pan||0)+c.rp*(2*this.rnd()-1)));if(v.pan!=null)v.pan=0;v.a*=c.lv;v.en2=1;v.dd=1;v.lpd=0;v.z=[0,0,0,0];v.hc=0;v.hv=0;v.rg2=1;
    if(v.k===9){v.fr=c.fr?1:0;const r=v.S.r||this.krate;v.pos=v.fr?Math.floor(this.tNow*r)%this.flat(v.S).n:c.st*.6*v.S.len;v.p0=v.pos}}
  /* the clock's side, for a sample or a sine: from held step to held step, each output value the average of what was held while it lasted, so that a clock the output's rate does not divide leaves no whistles */
  cellSrc(v,c,a,b){const X=this.xl,dn=c.dn,b12=c.b12,k12=v.k===12,S=v.S,F=v.fr?this.flat(S):null,D=k12?null:F?F.d:this.mono(S),n1=k12?0:F?F.n:Math.min(S.len-1,v.end),g=k12?1:S.g,w=k12?6.283185307179586*v.f/44100:0,fo=n1-Math.max(96,n1*.33);
    const get=k=>{let i=k*dn;if(k12)i=Math.sin(i*w);else if(F)i=D[i%n1]*g;else i=i<n1?D[i]*g*(i>fo?(n1-i)/(n1-fo):1):0;return b12?this.q12(i):this.q8(i)};
    const inc=(k12?44100/this.sr:v.inc)*c.tn/dn;let u=v.pos/dn,k=Math.floor(u),h=get(k);
    for(let i=a;i<b;i++){const u1=u+inc,k1=Math.floor(u1);let y;if(k1===k)y=h;else{let s=h*(k+1-u);k++;h=get(k);while(k<k1){s+=h;k++;h=get(k)}s+=h*(u1-k);y=s/inc}X[i]=y;u=u1}
    v.pos=u*dn;return !k12&&!F&&v.pos>=n1}
  cellOut(v,c,L0,R0,a,b){const sr=this.sr,X=this.xl,Y=this.xr,src=v.k===9||v.k===12,E=t=>t>0?Math.exp(-1/(t*sr)):1,ref=src?0:Math.max(1e-9,v.a*({0:1.07,5:1.9,6:1.55,7:1.2,8:1.5,11:1.6}[v.k]||1)),A=v.k===9?v.a/v.S.g:v.k===12?v.a:1,x0=(v.cp+1)*.7853981634,gl=Math.cos(x0)*1.4142*A,gr=Math.sin(x0)*1.4142*A,
      own=v.k===12?E(v.tau):v.fr?E(this.flat(v.S).tau):1,dc=E(c.dc)*own,dd=E(c.dm),cd=1-Math.exp(-6.2832*500/sr),rel=src&&v.rel?.994:1,at=.001*sr,dn=c.dn,b12=c.b12,z=v.z;
    const C=this.cf[v.row]||(this.cf[v.row]={f:0});if(C.f!==c.ct){C.f=c.ct;const G=Math.tan(Math.PI*Math.min(c.ct,.45*sr)/sr);C.q=[.5411961,1.3065630].map(Q=>{const a1=1/(1+G*(G+1/Q));return[a1,G*a1,G*G*a1]})}
    const[p1,p2,p3]=C.q[0],[q1,q2,q3]=C.q[1];let e=v.en2,d=v.dd,lp=v.lpd,hc=v.hc,hv=v.hv,rg=v.rg2,t=v.ct||0,z0=z[0],z1=z[1],z2=z[2],z3=z[3];
    for(let i=a;i<b;i++,t++){let x;if(src){x=X[i]*(t<at?t/at:1);rg*=rel}else{if(hc<=0){hv=.5*(X[i]+Y[i])/ref;hv=(b12?this.q12(hv):this.q8(hv))*ref;hc=dn}hc--;x=hv}
      e*=dc;x*=e*rg;if(dd<1||d<1){d*=dd;lp+=cd*(x-lp);x=lp+(x-lp)*d}else lp=x;
      let w=x-z1,m=p1*z0+p2*w,y=z1+p2*z0+p3*w;z0=2*m-z0;z1=2*y-z1;w=y-z3;m=q1*z2+q2*w;y=z3+q2*z2+q3*w;z2=2*m-z2;z3=2*y-z3;
      L0[i]+=y*gl;R0[i]+=y*gr}
    v.en2=e;v.dd=d;v.lpd=lp;v.hc=hc;v.hv=hv;v.rg2=rg;v.ct=t;z[0]=z0;z[1]=z1;z[2]=z2;z[3]=z3;return e<4e-4||rg<1e-3}
