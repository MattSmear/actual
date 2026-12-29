  /* ---------- the rubber bass ----------
     One voice, as a small analogue synthesizer with one oscillator has: a saw or a narrow pulse (their corners rounded off so that they do not alias), a low-pass of 24 dB an octave with resonance, and two envelopes with a fast attack and a short decay, one on the filter and one on the volume.
     p.brub: pl, how long the pluck is; bt, the bite: how far the filter opens on each note and how much it rings; wv, 0 saw and 1 pulse.
     A note is let go at half its step, so there is air before the next. A tied note (bq.g on the note before it) is not struck: the same note goes on and slides to the new pitch.
     It goes out on the second pair of channels, which on this page has no room and no echo on it */
  rub(vel,tap,x){const p=this.p,q=this.bq||{},bs=p.bs&&p.bs.length?p.bs:[110],f=bs[Math.max(0,Math.min(bs.length-1,x|0))],lv=p.blev||(tap?.5:0);if(!(lv>0))return;const st=this.sr/(4*Math.max(.2,this.fb)),gt=(q.g?1.06:q.a?.62:.5)*st;
    if(q.s){const v=this.v.find(v=>v.k===13&&!v.rel);if(v){v.f0=f;v.gt=v.t+gt;v.fe=Math.max(v.fe,.5);v.ae=Math.max(v.ae,.7);v.en2=1;v.dd=1;return}}
    for(const v of this.v)if(v.row===5&&!v.rel){v.rel=1;v.gt=0}
    this.v.push({k:13,t:0,a:.68*vel*lv,f,fg:0,ph:0,gt,fe:1,ae:1,on:0,ac:q.a?1:0,s:[0,0,0,0],G:0,rel:0})}
  rubRun(v,L,R,a,b){const sr=this.sr,B=this.p.brub||{pl:.4,bt:.5,wv:0},bt=Math.max(0,Math.min(1,B.bt)),pl=Math.max(0,Math.min(1,B.pl)),kf=Math.exp(-1/(.03*Math.pow(9.5,pl)*sr)),ka=Math.exp(-1/(.045*Math.pow(8,pl)*sr)),kr=Math.exp(-1/(.009*sr)),gl=1-Math.exp(-1/(.026*sr)),oc=1.4+2.9*bt+.8*v.ac,k=(.5+2.8*bt)*(1+.1*v.ac),sq=B.wv===1,pw=.32,s=v.s,up=1/(.0012*sr);
    let t=v.t,fg=v.fg||v.f,ph=v.ph,fe=v.fe,ae=v.ae,on=v.on,G=v.G;
    /* the corner of a wave, rounded over the one sample either side of it */
    const bl=(x,d)=>x<d?(x/=d,x+x-x*x-1):x>1-d?(x=(x-1)/d,x*x+x+x+1):0;
    for(let i=a;i<b;i++,t++){fg+=gl*(v.f-fg);const held=t<v.gt;fe*=kf;ae=held?.22+(ae-.22)*ka:ae*kr;if(on<1)on=Math.min(1,on+up);
      if(!((t|0)&15)||!G){const fc=Math.min(9000,fg*(1.5+2.6*bt)*Math.pow(2,oc*fe)),g=Math.tan(Math.PI*fc/sr);G=g/(1+g)}
      const d=fg*(1+.3*Math.exp(-t/(.005*sr)))/sr;ph+=d;if(ph>=1)ph-=1;
      let x;if(sq){let p2=ph+1-pw;if(p2>=1)p2-=1;x=(ph<pw?1:-1)+bl(ph,d)-bl(p2,d)-(2*pw-1);x*=.8}else x=2*ph-1-bl(ph,d);
      const z=1-G,S=G*G*G*z*s[0]+G*G*z*s[1]+G*z*s[2]+z*s[3];let u=Math.tanh(1.6*(x*(1+.45*k)-k*S)/(1+k*G*G*G*G));
      for(let q=0;q<4;q++){const w=(u-s[q])*G;u=w+s[q];s[q]=u+w}
      const y=Math.tanh(2.4*u)*ae*on*v.a;L[i]+=y;R[i]+=y}
    v.t=t;v.fg=fg;v.ph=ph;v.fe=fe;v.ae=ae;v.on=on;v.G=G;return t>=v.gt&&ae<3e-4}
  /* the sequenced line. p.bsq: e which steps are struck, m which note, a which are accents, g which are tied to the next; pv, every so many bars the second half of the bar comes a sixteenth early */
  seq(s){const Q=this.p.bsq,n=Q.e.length,md=(x,m)=>((x%m)+m)%m,push=Q.pv>1&&md(Math.floor(s/16),Q.pv)===Q.pv-1&&md(s,16)>=8,j=md(push?s+1:s,n);if(!Q.e[j])return;const L=this.bl,ac=this.p.acc>=0?this.p.acc:.2;
    this.bq={a:Q.a[j],g:Q.g[j],s:!!(L&&L.g&&L.s===s-1)};this.bl={s,g:Q.g[j]};this.hq={c:Q.a[j]?3:2,j,d:0,o:s};this.hit(5,Q.a[j]?1.05:1.05*(1-ac),false,Q.m[j]);this.bq=null}
