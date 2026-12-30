  /* ---------- a fill, and its gravity ----------
     A fill is {from, to, rows, on, g}, for the steps from `from` up to `to` (rows and on by engine row: kick, skin, wood, snare, shaker, bass). A fill adds: a drum's own rhythm goes on where `on` says so, and the hits of its row here are put in as well.
     Where a hit of the row would land on a hit of the drum's own, only the drum's own is struck (as an accent, if the row's was one). A drum with `on` at 0 and no row is silent; with `on` at 0 and a row it plays the row alone.
     The first step after a fill is the landing: what the drums play there of their own, they play as an accent.
     A fill need not strike anything new. With sk at 1 it echoes: the drums marked in fd play their own rhythm into the delay of gravity's second kind as well as out, and nothing is added. There g.v is how loud the echoes are by the line (they begin at 0.45 of it, grow to it, and after the line fall away in about a third of a second; elsewhere they are 0.75 throughout), the delay begins a quarter of the fill long (no less than one step and no more than three), g.r is how much of each echo goes round again while the fill lasts (elsewhere 0.8), and the echoes are brighter (cut at 5.2 kHz, not 3.2). The marked drums' own hits grow as well, to 1.4 times as loud on the last step.
     With sk at 2 it only rises, to 1.7 times: no page sends that now. (this.tf and this.rs say which drums, for the length of one step; see hit)
     Gravity never cuts a sound short. g.a is how much, g.k is what it pulls on:
     1, the hits. The rhythm stays on the grid, and the fill's hits come off it: every hit is struck afresh, but the time between one step of the fill and the next shrinks by the same ratio each time, so they crowd onto the line like a ball coming to rest. The last step is 24^-a of the first, and together they last exactly as long as the fill did.
        Each is louder than the last by the same ratio as well, from 0.65 of its level up to all of it. One that would land within 30 ms of a hit of its drum's own (a third of a step, if that is less) is left out.
     2, an echo. The fill is played as it is, and into a delay as well, three steps long as the fill begins and shrinking exponentially from there. It is one delay whose length changes, as when the time of a tape echo is turned down, so the echoes come closer and climb in pitch as they do. They go from side to side, each duller, and may run on past the line.
     (The third, the tones, is done by the page: see flTones) */
  fillAt(s){const Q=this.fq;while(Q.length&&s>=Q[0].to)Q.shift();for(const f of Q)if(s>=f.from&&s<f.to)return f;return null}
  fillIn(f){const ns=this.ns==null?-1e15:this.ns;if(!f){this.fq=this.fq.filter(q=>q.from<ns);return}if(!f.rows||!(f.to>f.from))return;
    /* a fill that has begun, sent again because a drum's part has changed: only the parts are taken. With gravity on the hits they are already laid out, so there a drum can be let go on or be silenced, but not put in */
    const o=this.fq.find(q=>q.to===f.to&&q.from===f.from&&q.from<ns);if(o){if(f.fd)o.fd=f.fd;for(let q=0;q<6;q++){o.on[q]=f.on[q];if(o.st===2){if(!f.rows[q])this.ev=this.ev.filter(e=>e.q!==q)}else if(f.rows[q])o.rows[q]=f.rows[q];else delete o.rows[q]}return}
    this.fq=this.fq.filter(q=>q.to>ns&&q.to!==f.to);this.fq.push(f);this.fq.sort((a,b)=>a.from-b.from);if(this.fq.length>6)this.fq.length=6}
  fhit(q,x,o,d,fl,m){const n0=this.v.length;if(!(m>0))m=1;this.hq={c:x,j:o,d,o};if(q===0){if(this.p.kick)this.hit(0,m*[0,.5,.84,1][x])}else if(q===5)this.hit(5,m,false,x-1);else if(q===4)this.hit(4,m*[0,.38,.7,1][x],false,x===3?.7:.05);else this.hit(q,m*(x===1?.3:[0,0,.8,1][x]*(1+.3*d)));if(fl&&this.G)for(let k=n0;k<this.v.length;k++)this.v[k].fl=1}
  /* does the drum of row q strike step s with its own rhythm: the kick's ring, the nest's rings, the bass by its line. It answers as step() plays them */
  own(q,s){const p=this.p,md=(x,m)=>((x%m)+m)%m;if(!p.nest)return 0;
    if(q===0)return p.kick&&this.nkpat[md(s,this.nk[0])]?1:0;
    if(q===5){if(p.bsq){const Q=p.bsq,n=Q.e.length,push=Q.pv>1&&md(Math.floor(s/16),Q.pv)===Q.pv-1&&md(s,16)>=8;return Q.e[md(push?s+1:s,n)]?1:0}
      if(p.bgen){const Br=this.nbr,j=md(s,Br[0]);if(!this.nbpat[j])return 0;const o=Math.floor(s/Br[0])*Math.min(Br[1],Br[0])+this.nbord[j],c=this.bcyc,x=c[((o%c.length)+c.length)%c.length],r=p.brest|0;return x>0&&!(r>1&&md(o,r)===r-1)?1:0}
      const F=this.fig[5];return F&&F[md(s,F.length)]?1:0}
    const i=[-1,0,2,3,1][q];if(!(i>=0)||(!p.nall&&(p.nmode?i!==this.nd:i>this.nd)))return 0;return this.npat[i][md(s,this.nr[i][0])]?1:0}
  /* would a hit of the fill's, on row q at time te, land on top of the drum's own hit: on the step before, or on the one coming at ts */
  near(q,te,ts){const w=Math.min(.03,.3/(4*this.fb)),S=this.ns,snd=s=>{const F=this.fq.find(f=>s>=f.from&&s<f.to);return(!F||(F.on?!!F.on[q]:q===0||q===5))&&!!this.own(q,s)};
    return(ts-te<w&&snd(S))||(te-this.when(S-1)<w&&snd(S-1))}
  gravGo(f,s,fon){const g=f.g,a=Math.max(0,Math.min(1,+g.a||0)),T0=this.when(s),D=this.when(f.to)-T0,n=f.to-s;if(!(D>.02)||!(a>0||g.k===2&&f.sk===1))return;
    if(g.k===1&&n>1){const r=Math.pow(24,-a/(n-1)),z=1-Math.pow(r,n);f.st=2;this.ev=[];for(let j=0;j<n;j++)for(let q=0;q<6;q++){const x=f.rows[q]&&f.rows[q][s-f.from+j]|0;if(x)this.ev.push({t:T0+D*(1-Math.pow(r,j))/z,q,x,o:j,m:Math.pow(.65,1-j/(n-1))})}}
    else if(g.k===2){let d=(g.v?Math.max(1,Math.min(3,n/4))/4:.75)/this.fb;while(d>.9)d/=2;if(!this.gc)this.gc=[new Float32Array(65536),new Float32Array(65536)];this.gc[0].fill(0);this.gc[1].fill(0);this.G={w:0,d:d*this.sr,k:Math.exp(-a*Math.log(24)/(D*this.sr)),D:D*this.sr,l:[0,0],h:[0,0],pk:0,n:0,v:+g.v||0,r:+g.r||0}}}
  /* the echo: what the fill's drums play is in gl and gr, and goes out as it is; the delay is fed with it and with itself, crossed over */
  echo(L0,R0,a,b){const G=this.G,[bl,br]=this.gc,X=this.gl,Y=this.gr,sr=this.sr,lc=1-Math.exp(-6.2832*(G.v?5200:3200)/sr),hc=1-Math.exp(-6.2832*140/sr),lo=.018*sr,l=G.l,h=G.h;let w=G.w,d=G.d;const k=w<G.D?(G.r||.8):.6;
    for(let i=a;i<b;i++){d*=G.k;const p=w-d,j=Math.floor(p),u=p-j,x0=j>=0?bl[j&65535]+(bl[(j+1)&65535]-bl[j&65535])*u:0,y0=j>=0?br[j&65535]+(br[(j+1)&65535]-br[j&65535])*u:0;
      l[0]+=lc*(x0-l[0]);l[1]+=lc*(y0-l[1]);h[0]+=hc*(l[0]-h[0]);h[1]+=hc*(l[1]-h[1]);const x=l[0]-h[0],y=l[1]-h[1],o=d>4*lo?1:d>lo?(d-lo)/(3*lo):0;
      bl[w&65535]=X[i]*.9+y*k;br[w&65535]=Y[i]*.35+x*k;const wv=G.v?(w<G.D?G.v*(.45+.55*w/G.D):G.v*Math.exp((G.D-w)/(.15*sr))):.75;L0[i]+=X[i]+wv*o*x;R0[i]+=Y[i]+wv*o*y;w++;const m=Math.abs(x)+Math.abs(y);if(m>G.pk)G.pk=m}
    G.w=w;G.d=d;G.n+=b-a;if(d<lo&&w>=G.D){this.G=null}else if(G.n>.3*sr){if(w>G.D+.3*sr&&G.pk<3e-4||w>G.D+6*sr)this.G=null;G.n=0;G.pk=0}}
