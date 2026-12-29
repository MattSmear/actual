  /* ---------- the wah bass ----------
     One voice that is never started again while it is going: a new note takes the voice over where it is, so nothing clicks and the wah is not cut into.
     Under it is a plain sine that the wah does not touch, so the bottom stays put. Over that is one of three voices, p.bwah.k:
     0, low: a square through a low-pass of 24 dB an octave. 1, vowel: a saw through two peaks a mouth has, which travel together from oo (300 and 700 Hz) to ah (760 and 1220), the mouth opening as they go. 2, two saws, a hair apart: they beat once a bar, and go through the low-pass.
     The wah is one slow wave on that filter, in step with the beat and not with the notes: shut on the beat, open between beats. rt is how many wahs a beat; mixed (rt 0) is 1, 2, 1, 3, 1, 4 in turn, half a bar each, and as these are whole numbers it is always shut when it changes.
     d is how far it opens. There is some resonance, never much, and nothing opens past about 1500 Hz: the first sound here had a lot of both, struck on every note, and was refused for it.
     h: 0 plucked, let go at half its step; 1 rung, falls away over a second; 2 held until the next. It goes out on the second pair of channels, which on this page has no room and no echo on it */
  wah(vel,tap,x){const p=this.p,q=this.bq||{},W=p.bwah,bs=p.bs&&p.bs.length?p.bs:[60],f=bs[Math.max(0,Math.min(bs.length-1,x|0))],lv=p.blev||(tap?.5:0);if(!(lv>0))return;const st=this.sr/(4*Math.max(.2,this.fb)),v=this.v.find(v=>v.k===13&&!v.rel),gt=W.h===0?(q.g?1.06:q.a?.62:.5)*st:(tap?.6:4)*this.sr,a=.6*vel*lv;
    if(v){v.f0=f;v.gt=v.t+gt;v.at=a;v.gl=q.s?1:0;if(!q.s||v.ae<.5)v.up=1;v.en2=1;v.dd=1;return}
    for(const v of this.v)if(v.row===5){v.rel=1;v.gt=0}
    this.v.push({k:13,t:0,W,a,at:a,f,fg:0,ph:0,p2:.37,ps:0,gt,ae:0,up:1,gl:0,s:[0,0,0,0,0,0,0,0],lv:0,rel:0})}
  wahPos(t,W){const b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=W.rt>0?W.rt:[1,2,1,3,1,4][((h%6)+6)%6],u=(W.rt>0?b:b-2*h)*r;return .5-.5*Math.cos(6.283185307*(u-Math.floor(u)))}
  wahRun(v,L,R,a,b,t0){const sr=this.sr,W=this.p.bwah||v.W,s=v.s,TAU=6.283185307,d=Math.max(0,Math.min(1,W.d)),kd=W.h===1?Math.exp(-1/(.55*sr)):W.h===0?Math.exp(-1/(.16*sr)):1,kr=Math.exp(-1/(.018*sr)),up=1/(.006*sr),glS=1-Math.exp(-1/(.03*sr)),glN=1-Math.exp(-1/(.0025*sr)),df=.25*this.fb;
    v.W=W;if(!this.p.bwah&&!v.rel){v.rel=1;v.gt=0}   /* another sound has been chosen, or none: this one is let go */
    if(v.K!==W.k){v.K=W.k;v.m=null;s.fill(0)}   /* another of the voices: its filters start from rest */
    let{t,ph,p2,ps,ae,fg,a:am,m,G}=v;if(!fg)fg=v.f;const bl=(x,q)=>x<q?(x/=q,x+x-x*x-1):x>1-q?(x=(x-1)/q,x*x+x+x+1):0,ka=1-Math.exp(-1/(.004*sr));
    let c1=v.c1,c2=v.c2;
    for(let i=a;i<b;i++,t++){fg+=(v.gl?glS:glN)*(v.f-fg);am+=ka*(v.at-am);
      if(t>=v.gt)ae*=kr;else if(v.up){ae+=up*(1.02-ae)*2.2;if(ae>=1){ae=1;v.up=0}}else ae*=kd;
      if(!((t|0)&15)||m==null){m=this.wahPos(t0+i/sr,W);if(W.k===1){const o=Math.min(1,m*d*1.35);c1=300*Math.pow(760/300,o);c2=700*Math.pow(1220/700,o);G=1-Math.exp(-TAU*(170*Math.pow(12,o))/sr)}else{const fc=Math.min(1500,(110+.5*fg)*Math.pow(2,4.4*d*m)),g=Math.tan(Math.PI*fc/sr);G=g/(1+g)}}
      const q=fg/sr;ph+=q;if(ph>=1)ph-=1;ps=ph;let x;
      if(W.k===0){let h=ph+.5;if(h>=1)h-=1;x=.95*((ph<.5?1:-1)+bl(ph,q)-bl(h,q))}
      else if(W.k===1)x=1.1*(2*ph-1-bl(ph,q));
      else{const q2=(fg+df)/sr;p2+=q2;if(p2>=1)p2-=1;x=.75*(2*ph-1-bl(ph,q)+2*p2-1-bl(p2,q2))}
      let y;
      if(W.k===1){/* two band-passes, and a gentle roof over them */
        y=0;for(let n=0;n<2;n++){const g=Math.PI*(n?c2:c1)/sr*1.0,k=n?.22:.26,j=n*2,a1=1/(1+g*(g+k)),v3=x-s[j+1],v1=a1*s[j]+g*a1*v3,v2=s[j+1]+g*v1;s[j]=2*v1-s[j];s[j+1]=2*v2-s[j+1];y+=(n?.8:1.1)*k*v1*2.4}
        s[4]+=G*(y-s[4]);s[5]+=G*(s[4]-s[5]);y=s[5]*2.6}
      else{const z=1-G,k=1.3,S=G*G*G*z*s[0]+G*G*z*s[1]+G*z*s[2]+z*s[3];let u=Math.tanh(.8*(x*1.7-k*S)/(1+k*G*G*G*G));for(let n=0;n<4;n++){const w=(u-s[n])*G;u=w+s[n];s[n]=u+w}y=u*1.5}
      const o=(.16*Math.sin(TAU*ps)+.62*Math.tanh(1.3*y))*ae*am;L[i]+=o;R[i]+=o}
    v.t=t;v.ph=ph;v.p2=p2;v.ps=ps;v.ae=ae;v.fg=fg;v.a=am;v.m=m;v.G=G;v.c1=c1;v.c2=c2;return t>=v.gt&&ae<3e-4}
  /* the sequenced line. p.bsq: e which steps are struck, m which note, a which are accents, g which are tied to the next; pv, every so many bars the second half of the bar comes a sixteenth early */
  seq(s){const Q=this.p.bsq,n=Q.e.length,md=(x,m)=>((x%m)+m)%m,push=Q.pv>1&&md(Math.floor(s/16),Q.pv)===Q.pv-1&&md(s,16)>=8,j=md(push?s+1:s,n);if(!Q.e[j])return;const L=this.bl,ac=this.p.acc>=0?this.p.acc:.2;
    this.bq={a:Q.a[j],g:Q.g[j],s:!!(L&&L.g&&L.s===s-1)};this.bl={s,g:Q.g[j]};this.hq={c:Q.a[j]?3:2,j,d:0,o:s};this.hit(5,Q.a[j]?1.05:1.05*(1-ac),false,Q.m[j]);this.bq=null}
