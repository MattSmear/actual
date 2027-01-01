  /* ---------- the wobble bass ----------
     One voice, low, that is never started again while it is going: a new note takes it over where it is. There is no saw in it, no square, and no filter with a peak: two sounds here had those, and both were refused as rave.
     p.bwob.k: 0, sub. A sine and nothing else, driven into a soft clip. The wobble is how hard it is driven and how loud it is: shut, it is a plain sine far down; open, its overtones bloom out of it.
     1, growl. Frequency modulation, as the square's own tones have: a sine whose phase is pushed by two others, an octave up and in unison, the upper one a little off so that the two turn against each other twice a bar. The wobble is how far it is pushed. A plain sine lies under it, and what is over about 1100 Hz is rounded away.
     d is how deep the wobble is and rt how many a beat. rt -1 is one for each note: it begins shut, opens and is shut again when the note is over, so the wobble has the rhythm of the line and nothing of its own. An accent opens further than the rest, and two notes tied together share one.
     On the dub line each note brings a rate as well (rt 0 takes it). On the other lines any other rt goes by the beat, and rt 0 is 2, 3, 2, 4, 2, 6, half a bar each.
     How long a note lasts is the dub line's to say. On the others h says: 0 plucked, let go within its step, so that the steps that are not struck are silent; 1 rung, 2 held until the next. It goes out on the second pair of channels, which on this page has no room and no echo on it */
  wob(vel,tap,x){const p=this.p,q=this.bq||{},W=p.bwob,bs=p.bs&&p.bs.length?p.bs:[60],f=bs[Math.max(0,Math.min(bs.length-1,x|0))],lv=p.blev||(tap?.5:0);if(!(lv>0))return;const st=this.sr/(4*Math.max(.2,this.fb)),v=this.v.find(v=>v.k===13&&!v.rel),one=W.rt<0,n1=q.len||(q.nx?(W.h===0?1:W.h===1?Math.min(2,q.nx):q.nx):tap?3:W.h===0?2:4),gt=q.len||(one&&!tap)?(n1+(q.g?.06:-.14))*st:W.h===0?(q.g?1.06:q.a?.62:.5)*st:(tap?.8:4)*this.sr,a=.6*vel*lv,rt=one?4/(q.g?n1+1:n1):q.len?(W.rt||q.rt||2):-1,ac=!one||q.a||q.len||tap?1:.72;
    if(W.k===2){this.logHit(q,f,a,tap,st,vel);return}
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
     p.bwob.k: 2. The amapiano log drum is one preset of one small synthesizer: "Log Drum" in FL Studio's Fruity DX10, which Image-Line's manual calls an enhanced version of Paul Kellett's DX10. Kellett's DX10 is open source (mda, MIT licence). What is below is that synthesizer's own arithmetic with that preset's own numbers, read from its source in M.I. Hollemans's JUCE version (DX10/Source/PluginProcessor.cpp); dx10ref.mjs is the same arithmetic ported line for line, and elog.mjs checks one against the other. The DX10 is copyright (c) 2008 Paul Kellett, its JUCE version (c) 2021-2025 M.I. Hollemans, under the MIT licence, whose text is in build/scripts/LICENSE-mda.txt of this page's repository. The first log drum on this page was built from a description instead, and had the wrong modulator, a pitch drop the synthesizer does not have, and a tail that was too long and too plain.
     The preset, in its own terms: Attack 0, Decay .3, Release .5, Coarse .32, Fine 0, Mod Init .467, Mod Dec .079, Mod Sus .158, Mod Rel .5, Mod Vel .5, Waveform .151, Mod Thru .02. What those come to:
       one sine (nearly: a fifth-order curve, bent a little toward a saw) whose frequency is pushed by a second sine at twice its pitch, so the overtones are the odd ones, the hollow sound of a tube closed at one end;
       the push starts near ten times what it settles to and gets there with a time constant of 4.3 ms. That burst is the knock. There is no drop in pitch: the knock is the overtones falling inward;
       the push does not go to nothing. It stays at about a tenth, so the note that is left is hollow and not a plain sine;
       both sines start from nothing at every strike, so every strike of a note is the same strike. How the two stand to each other after the burst depends on the pitch, so each pitch has its own colour;
       the level falls from the strike with a time constant of 74 ms; a note let go falls with 82 ms. How hard it is struck (velocity) sets the level and half of the push.
     One thing follows from that which matters for a bass: after the burst the note's own pitch can come out strong, or nearly cancelled with its twelfth standing in for it, by pitch and by how hard it was struck (17 dB apart between two strikes of one note, by the synthesizer's arithmetic).
     What is not the synthesizer's but the producers', from what they have said in print: a sub under it with the same envelope and in step with it, and a soft clip after it (Kooldrink, to Splice). The sub here is a sine at the note's pitch that rises and falls with the note. To be in step it has to start where the note's own pitch will stand once the burst is over, which differs from strike to strike, so the two sines are run ahead silently for a thirtieth of a second to find it.
     One thing here is not as the synthesizer has it, and it is this page's own. On the synthesizer the first sine starts from nothing, and so which strikes keep their own pitch and which give it up to the twelfth is as it falls: on a line of roots, fifths and octaves the ear hears more notes than are played, and the line wanders. Here the first sine starts, at each strike, from the place that leaves the note's own pitch strongest (found by running ahead from three starting places; kept for each pitch and strength once found). Everything after that start is the synthesizer's arithmetic.
     On this page: Hit (d) is how hard it is struck, and an accent is struck harder than the rest. Notes (h) is the preset's Decay: as it is, or turned up to .45 or .6. A note is let go when the next is struck, and the two overlap, as on the synthesizer. A note tied to the one before is not struck: the pitch slides and the level is lifted, which is this page's own.
     FL's DX10 has a second modulator that Kellett's has not; what the preset does with it there I could not read, so it is not here */
  logHit(q,f,a,tap,st,vel){const v=this.v.find(v=>v.k===13&&v.lg&&!v.rel),W=this.p.bwob,N=v&&v.n.length?v.n[v.n.length-1]:null,sl=!!(q.s&&N&&!N.off&&N.env>.01),gt=q.len?(q.len-.1)*st:1e12,
      mv=Math.max(1,Math.min(127,127*(.3+.7*Math.max(0,Math.min(1,W.d)))*Math.min(1,(vel>0?vel:1)/1.05))),at=a/(vel>0?vel:1);
    if(v){v.f0=f;v.at=at;v.gt=v.t+gt;v.en2=1;v.dd=1;if(sl){v.gl=1;v.lift=1}else{v.gl=0;v.mv=mv;v.st=1}return}
    for(const v of this.v)if(v.row===5||v.k===13){v.rel=1;v.gt=0}
    this.v.push({k:13,lg:1,t:0,W,a:at,at,f,fg:0,gt,mv,st:1,gl:0,lift:0,n:[],x1:0,y1:0,sh:0,rel:0,dn:0})}
  logRun(v,L,R,a,b,t0){const sr=this.sr,P=this.p.bwob,W=P&&P.k===2?P:v.W,isr=1/sr,TAU=6.283185307,RICH=.5-3*.151*.151,MIX=.25*.02*.02,
      att=1-Math.exp(-isr*Math.exp(8)),dec=Math.exp(-isr*Math.exp(5-8*([.3,.45,.6][W.h|0]||.3))),rls=Math.exp(-isr*Math.exp(2.5)),mdc=1-Math.exp(-isr*Math.exp(6-7*.079)),mrl=1-Math.exp(-isr*Math.exp(1)),
      MI=.0002*.467*.467,MS=.0002*.158*.158,K44=44100*isr,glS=1-Math.exp(-isr/.05),ka=1-Math.exp(-isr/.005),hp=Math.exp(-TAU*18*isr),DRV=1.3,NRM=1/Math.tanh(DRV*1.8),OUT=[.8,.62,.55][W.h|0]||.8,n=v.n,
      off=p=>{if(!p.off){p.off=1;p.cdec=rls;p.env=p.cenv;p.catt=1;p.mlev=0;p.mdec=mrl}};
    v.W=W;if(!(P&&P.k===2)&&!v.rel){v.rel=1;v.gt=0}
    if(!v.fg)v.fg=v.f;
    if(v.st){v.st=0;for(const p of n)off(p);v.fg=v.f;   /* a strike: the notes before are let go, and a new one starts from nothing */
      const pn=Math.min(50,v.f/4.08789945782)*(64+.5*(v.mv-64)),pr={car:0,mp:0,m1:0,sp:0,menv:MI*pn,mlev:MS*pn,mdec:mdc,env:(v.mv+10)/137,cenv:0,cdec:dec,catt:att,f:v.f,off:0};
      {const dc=2*v.f*isr,th=TAU*dc,w=TAU*v.f*isr,N1=Math.ceil(.03*sr),M=Math.max(8,Math.round(2*sr/v.f)),m0=pr.menv,ml=pr.mlev,G=this.lgc||(this.lgc=new Map()),key=Math.round(v.f*100)+'/'+Math.round(v.mv*4),
          ahead=c=>{let x=c,mp=0,me=m0,A=0,C=0;for(let i=1;i<=N1+M;i++){mp+=th;me+=mdc*(ml-me);x+=dc-Math.sin(mp)*me*K44;if(i>N1){const u=x-2*Math.floor((x+1)/2),s=u+u*u*u*(RICH*u*u-1-RICH);A+=s*Math.sin(w*i);C+=s*Math.cos(w*i)}}return[A,C]};
        let r=G.get(key);if(!r){const Q=[0,1/3,2/3].map(c=>{const q=ahead(c);return q[0]*q[0]+q[1]*q[1]}),c=((Math.atan2((Q[1]-Q[2])/Math.sqrt(3),(2*Q[0]-Q[1]-Q[2])/3)/TAU)%1+1)%1,q=ahead(c);r=[c,Math.atan2(q[1],q[0])/TAU];if(G.size>200)G.clear();G.set(key,r)}
        pr.car=pr.c0=r[0];pr.sp=r[1]}
      n.push(pr);
      while(n.length>4)n.shift()}
    if(v.lift){v.lift=0;const p=n[n.length-1];if(p&&!p.off){p.env=Math.max(p.env,.7*(v.mv+10)/137);p.catt=1-Math.exp(-isr/.004)}}
    if(v.rel&&!v.dn){v.dn=1;for(const p of n)off(p)}
    let{t,fg,a:am,x1,y1,sh}=v;const top=n[n.length-1];
    for(let i=a;i<b;i++,t++){if(v.gl)fg+=glS*(v.f-fg);else fg=v.f;am+=ka*(v.at-am);if(top&&t>=v.gt&&!top.off)off(top);
      let o=0,sb=0;for(let k=0;k<n.length;k++){const p=n[k],f=p===top?fg:p.f,dcar=2*f*isr,e=p.env;p.env=e*p.cdec;p.cenv+=p.catt*(e-p.cenv);p.sp+=f*isr;if(p.sp>1)p.sp-=1;sb+=p.cenv*Math.sin(TAU*p.sp);
        p.mp+=TAU*dcar;if(p.mp>TAU)p.mp-=TAU;const y=-Math.sin(p.mp);p.menv+=p.mdec*(p.mlev-p.menv);
        let x=p.car+dcar+y*p.menv*K44;while(x>1)x-=2;while(x<-1)x+=2;p.car=x;o+=p.cenv*(MIX*p.m1+(x+x*x*x*(RICH*x*x-1-RICH)));p.m1=y}
      o*=3.03;let w;
      if(W.raw)w=W.raw===2?.8*sb:o;else{const y=Math.tanh(DRV*(o+.8*sb))*NRM,z=y-x1+hp*y1;x1=y;y1=z;w=OUT*z}
      w*=am;L[i]+=w;R[i]+=w}
    if(top)top.f=fg;for(let k=n.length-1;k>=0;k--)if(n[k].off&&n[k].env<2e-5)n.splice(k,1);
    v.t=t;v.fg=fg;v.a=am;v.x1=x1;v.y1=y1;v.sh=sh;return!n.length&&!v.st}
  /* the sequenced line. p.bsq: e which steps are struck, m which note, a which are accents, g which are tied to the next; pv, every so many bars the second half of the bar comes a sixteenth early */
  seq(s){const Q=this.p.bsq,n=Q.e.length,md=(x,m)=>((x%m)+m)%m,push=Q.pv>1&&md(Math.floor(s/16),Q.pv)===Q.pv-1&&md(s,16)>=8,j=md(push?s+1:s,n);if(!Q.e[j])return;
    /* the dub line: l how many steps a note lasts, r how many wobbles a beat it has, s whether it slides from the note before */
    if(Q.l){this.bq={len:Q.l[j],rt:Q.r[j],s:!!Q.s[j]};this.hq={c:3,j,d:0,o:s};this.hit(5,1.05,false,Q.m[j]);this.bq=null;return}
    const L=this.bl,ac=this.p.acc>=0?this.p.acc:.2;
    let nx=1;while(nx<n&&!Q.e[(j+nx)%n])nx++;this.bq={a:Q.a[j],g:Q.g[j],s:!!(L&&L.g&&L.s===s-1),nx};this.bl={s,g:Q.g[j]};this.hq={c:Q.a[j]?3:2,j,d:0,o:s};this.hit(5,Q.a[j]?1.05:1.05*(1-ac),false,Q.m[j]);this.bq=null}
