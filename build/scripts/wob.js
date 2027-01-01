  /* ---------- the wobble bass ----------
     One voice, low, that is never started again while it is going: a new note takes it over where it is. There is no saw in it, no square, and no filter with a peak: two sounds here had those, and both were refused as rave.
     p.bwob.k: 0, sub. A sine and nothing else, driven into a soft clip. The wobble is how hard it is driven and how loud it is: shut, it is a plain sine far down; open, its overtones bloom out of it.
     1, growl. Frequency modulation, as the square's own tones have: a sine whose phase is pushed by two others, an octave up and in unison, the upper one a little off so that the two turn against each other twice a bar. The wobble is how far it is pushed. A plain sine lies under it, and what is over about 1100 Hz is rounded away.
     d is how deep the wobble is and rt how many a beat. rt -1 is one for each note: it begins shut, opens and is shut again when the note is over, so the wobble has the rhythm of the line and nothing of its own. An accent opens further than the rest, and two notes tied together share one.
     On the dub line each note brings a rate as well (rt 0 takes it). On the other lines any other rt goes by the beat, and rt 0 is 2, 3, 2, 4, 2, 6, half a bar each.
     How long a note lasts is the dub line's to say. On the others h says: 0 plucked, let go within its step, so that the steps that are not struck are silent; 1 rung, 2 held until the next. It goes out on the second pair of channels, which on this page has no room and no echo on it */
  wob(vel,tap,x){const p=this.p,q=this.bq||{},W=p.bwob,bs=p.bs&&p.bs.length?p.bs:[60],f=bs[Math.max(0,Math.min(bs.length-1,x|0))],lv=p.blev||(tap?.5:0);if(!(lv>0))return;const st=this.sr/(4*Math.max(.2,this.fb)),v=this.v.find(v=>v.k===13&&!v.rel),one=W.rt<0,n1=q.len||(q.nx?(W.h===0?1:W.h===1?Math.min(2,q.nx):q.nx):tap?3:W.h===0?2:4),gt=q.len||(one&&!tap)?(n1+(q.g?.06:-.14))*st:W.h===0?(q.g?1.06:q.a?.62:.5)*st:(tap?.8:4)*this.sr,a=.6*vel*lv,rt=one?4/(q.g?n1+1:n1):q.len?(W.rt||q.rt||2):-1,ac=!one||q.a||q.len||tap?1:.72;
    if(W.k===2){this.logHit(q,f,a,tap,st);return}
    if(v&&!v.lg){v.f0=f;v.gt=v.t+gt;v.at=a;v.gl=q.s?1:0;if(!q.s||v.ae<.5)v.up=1;if(!q.s)v.lp=0;if(!q.s||!one)v.rt=rt;v.one=one;v.ac=ac;v.en2=1;v.dd=1;return}
    for(const v of this.v)if(v.row===5){v.rel=1;v.gt=0}
    this.v.push({k:13,t:0,W,a,at:a,f,fg:0,ph:0,p2:0,gt,ae:0,up:1,gl:0,lp:0,rt,one,ac,m:0,x1:0,y1:0,l1:0,l2:0,rel:0})}
  wobPos(t,W){const b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=W.rt>0?W.rt:[2,3,2,4,2,6][((h%6)+6)%6],u=(W.rt>0?b:b-2*h)*r;return u-Math.floor(u)}
  wobRun(v,L,R,a,b,t0){if(v.lg)return this.logRun(v,L,R,a,b,t0);const sr=this.sr,W=this.p.bwob||v.W,TAU=6.283185307,d=Math.max(0,Math.min(1,W.d)),dub=v.rt>0,kd=dub||W.h===2?1:Math.exp(-1/((W.h===1?.55:.16)*sr)),kr=Math.exp(-1/(.022*sr)),glS=1-Math.exp(-1/(.055*sr)),glN=1-Math.exp(-1/(.003*sr)),ka=1-Math.exp(-1/(.005*sr)),km=1-Math.exp(-1/(.0025*sr)),hp=Math.exp(-TAU*18/sr),dlp=v.rt*this.fb/sr,lc=1-Math.exp(-TAU*1100/sr),of=.5*this.fb/sr;
    v.W=W;if(!this.p.bwob&&!v.rel){v.rel=1;v.gt=0}   /* another sound has been chosen, or none: this one is let go */
    let{t,ph,p2,ae,fg,a:am,m,lp,x1,y1,l1,l2}=v;if(!fg)fg=v.f;
    for(let i=a;i<b;i++,t++){fg+=(v.gl?glS:glN)*(v.f-fg);am+=ka*(v.at-am);
      if(t>=v.gt)ae*=kr;else if(v.up){ae+=(1.02-ae)*2.2/(.007*sr);if(ae>=1){ae=1;v.up=0}}else ae*=kd;
      let u;if(dub){lp+=dlp;if(lp>=1)lp=v.one?1:lp-1;u=lp}else u=(i&7)&&v.u!=null?v.u:this.wobPos(t0+i/sr,W);v.u=u;
      const c=(.5-.5*Math.cos(TAU*(v.one?Math.pow(u,.8):u)))*v.ac;m+=km*(c-m);
      const q=fg/sr;ph+=q;if(ph>=1)ph-=1;p2+=2*q+of;if(p2>=1)p2-=1;const s=Math.sin(TAU*ph),o=1-d*.82*(1-m);let y;
      if(W.k===1){const I=.2+7*d*m;y=Math.sin(TAU*ph+I*(.72*Math.sin(TAU*p2)+.42*s));const z=y-x1+hp*y1;x1=y;y1=z;l1+=lc*(z-l1);l2+=lc*(l1-l2);y=.6*Math.tanh(2.4*l2)*o+.26*s}
      else{const D=1+11*d*m,B=.3*d*m;y=(Math.tanh(D*s+B)-Math.tanh(B))/Math.tanh(D);const z=y-x1+hp*y1;x1=y;y1=z;l1+=lc*(z-l1);y=.8*l1*o+.12*s}
      const w=y*ae*am;L[i]+=w;R[i]+=w}
    v.t=t;v.ph=ph;v.p2=p2;v.ae=ae;v.fg=fg;v.a=am;v.m=m;v.lp=lp;v.x1=x1;v.y1=y1;v.l1=l1;v.l2=l2;return t>=v.gt&&ae<3e-4}
  /* ---------- the log drum ----------
     p.bwob.k: 2. A third voice for the same line, and a struck one: every note that is not tied to the one before is hit again.
     It is frequency modulation and nothing else: one sine whose phase is pushed by another 11/16 as fast, so the overtones it makes are close together and fit no series, which is what reads as wood. How far it is pushed is greatest at the strike; most of it is gone in a few hundredths of a second and the rest in a few tenths, so the knock falls inward onto a plain low note. Wood (d) is how far.
     At the strike the note stands above its pitch, an octave for an accent and a fourth for the rest, and is down on it within a thirtieth of a second. The low note is a little held back while the knock lasts and comes up as it goes.
     A light soft clip, leaning to one side, gives the low note its octave and its twelfth, so it is there on a small speaker. What is over about 900 Hz is rounded away; there is no filter with a peak.
     The note rings down by itself and is ended by the next strike: Notes (h) says how long, plucked, rung or held. A note tied to the one before is not struck: the pitch slides to it and the level is lifted. On the dub line a note lasts as long as the line says */
  logHit(q,f,a,tap,st){const v=this.v.find(v=>v.k===13&&v.lg&&!v.rel),sl=!!(q.s&&v&&v.ae>.02),gt=q.len?(q.len-.15)*st:1e12;
    if(v){v.f0=f;v.at=a;v.gt=v.t+gt;v.gl=sl?1:0;v.up=1;v.en2=1;v.dd=1;if(sl)v.pk=Math.max(v.ae,.8);else{v.pk=1;v.ts=0;v.dr=q.a||tap?2:4/3}return}
    for(const v of this.v)if(v.row===5||v.k===13){v.rel=1;v.gt=0}
    this.v.push({k:13,lg:1,t:0,W:this.p.bwob,a,at:a,f,fg:0,ph:0,p2:0,gt,ae:0,up:1,pk:1,gl:0,ts:0,dr:q.a||tap?2:4/3,pe:0,ie:0,i2:0,be:0,x1:0,y1:0,l1:0,l2:0,rel:0})}
  logRun(v,L,R,a,b,t0){const sr=this.sr,P=this.p.bwob,W=P&&P.k===2?P:v.W,TAU=6.283185307,d=Math.max(0,Math.min(1,W.d)),kd=Math.exp(-1/(([.12,.32,1][W.h|0]||.12)*sr)),kr=Math.exp(-1/(.045*sr)),kp=Math.exp(-1/(.009*sr)),ki=Math.exp(-1/(.02*sr)),k2=Math.exp(-1/(.08*sr)),kb=Math.exp(-1/(.03*sr)),
      glS=1-Math.exp(-1/(.06*sr)),glN=1-Math.exp(-1/(.002*sr)),ka=1-Math.exp(-1/(.005*sr)),hp=Math.exp(-TAU*18/sr),lc=1-Math.exp(-TAU*900/sr),up=1/(.0015*sr),B=.3,TB=Math.tanh(B),NR=1/(Math.tanh(1.5-B)+TB);
    v.W=W;if(!(P&&P.k===2)&&!v.rel){v.rel=1;v.gt=0}
    let{t,ts,ph,p2,ae,fg,a:am,pe,ie,i2,be,x1,y1,l1,l2}=v;if(!fg)fg=v.f;
    for(let i=a;i<b;i++,t++,ts++){if(!ts){pe=v.dr-1;ie=.85;i2=.15;be=1}
      fg+=(v.gl?glS:glN)*(v.f-fg);am+=ka*(v.at-am);
      if(v.rel||t>=v.gt)ae*=kr;else if(v.up){ae+=up*v.pk;if(ae>=v.pk){ae=v.pk;v.up=0}}else ae*=kd;
      pe*=kp;ie*=ki;i2*=k2;be*=kb;const q=fg*(1+pe)/sr;ph+=q;if(ph>=1)ph-=1;p2+=.6875*q;if(p2>=1)p2-=1;
      const y=(Math.tanh(1.5*Math.sin(TAU*ph+9*d*(ie+i2)*Math.sin(TAU*p2))+B)-TB)*NR,z=y-x1+hp*y1;x1=y;y1=z;l1+=lc*(z-l1);l2+=lc*(l1-l2);
      const w=l2*(1-.28*be)*ae*am;L[i]+=w;R[i]+=w}
    v.t=t;v.ts=ts;v.ph=ph;v.p2=p2;v.ae=ae;v.fg=fg;v.a=am;v.pe=pe;v.ie=ie;v.i2=i2;v.be=be;v.x1=x1;v.y1=y1;v.l1=l1;v.l2=l2;return!v.up&&ae<3e-4}
  /* the sequenced line. p.bsq: e which steps are struck, m which note, a which are accents, g which are tied to the next; pv, every so many bars the second half of the bar comes a sixteenth early */
  seq(s){const Q=this.p.bsq,n=Q.e.length,md=(x,m)=>((x%m)+m)%m,push=Q.pv>1&&md(Math.floor(s/16),Q.pv)===Q.pv-1&&md(s,16)>=8,j=md(push?s+1:s,n);if(!Q.e[j])return;
    /* the dub line: l how many steps a note lasts, r how many wobbles a beat it has, s whether it slides from the note before */
    if(Q.l){this.bq={len:Q.l[j],rt:Q.r[j],s:!!Q.s[j]};this.hq={c:3,j,d:0,o:s};this.hit(5,1.05,false,Q.m[j]);this.bq=null;return}
    const L=this.bl,ac=this.p.acc>=0?this.p.acc:.2;
    let nx=1;while(nx<n&&!Q.e[(j+nx)%n])nx++;this.bq={a:Q.a[j],g:Q.g[j],s:!!(L&&L.g&&L.s===s-1),nx};this.bl={s,g:Q.g[j]};this.hq={c:Q.a[j]?3:2,j,d:0,o:s};this.hit(5,Q.a[j]?1.05:1.05*(1-ac),false,Q.m[j]);this.bq=null}
