  /* ---------- a fill, and its gravity ----------
     A fill is {from, to, rows, on, g}: for the steps from `from` up to `to` each drum plays its row here in place of its own rhythm, is silent if it has none, or goes on as written where `on` says so (kick, skin, wood, snare, shaker, bass). Several can be waiting.
     Gravity never cuts a sound short. g.a is how much, g.k is what it pulls on:
     1, the hits. The fill is all there and every hit is struck afresh, but the time between one step and the next shrinks by the same ratio each time, so the fill closes up onto the line like a ball coming to rest. The last step is 24^-a of the first, and together they last exactly as long as the fill did.
     2, an echo. The fill is played as it is, and into a delay as well, three steps long as the fill begins and shrinking exponentially from there. It is one delay whose length changes, as when the time of a tape echo is turned down, so the echoes come closer and climb in pitch as they do. They go from side to side, each duller, and may run on past the line.
     (The third, the tones, is done by the page: see flTones) */
  fillAt(s){const Q=this.fq;while(Q.length&&s>=Q[0].to)Q.shift();for(const f of Q)if(s>=f.from&&s<f.to)return f;return null}
  fillIn(f){const ns=this.ns==null?-1e15:this.ns;if(!f){this.fq=this.fq.filter(q=>q.from<ns);return}if(!f.rows||!(f.to>f.from))return;
    /* a fill that has begun, sent again because a drum's part has changed: only the parts are taken. With gravity on the hits they are already laid out, so there a drum can be let go on or be silenced, but not put in */
    const o=this.fq.find(q=>q.to===f.to&&q.from===f.from&&q.from<ns);if(o){for(let q=0;q<6;q++){if(o.st===2){if(!f.rows[q]){this.ev=this.ev.filter(e=>e.q!==q);o.on[q]=f.on[q]}}else{o.on[q]=f.on[q];if(f.rows[q])o.rows[q]=f.rows[q];else delete o.rows[q]}}return}
    this.fq=this.fq.filter(q=>q.to>ns&&q.to!==f.to);this.fq.push(f);this.fq.sort((a,b)=>a.from-b.from);if(this.fq.length>6)this.fq.length=6}
  fhit(q,x,o,d,fl){const n0=this.v.length;this.hq={c:x,j:o,d,o};if(q===0){if(this.p.kick)this.hit(0,[0,.5,.84,1][x])}else if(q===5)this.hit(5,1,false,x-1);else if(q===4)this.hit(4,[0,.38,.7,1][x],false,x===3?.7:.05);else this.hit(q,x===1?.3:[0,0,.8,1][x]*(1+.3*d));if(fl&&this.G)for(let k=n0;k<this.v.length;k++)this.v[k].fl=1}
  gravGo(f,s,fon){const g=f.g,a=Math.max(0,Math.min(1,+g.a||0)),T0=this.when(s),D=this.when(f.to)-T0,n=f.to-s;if(!(D>.02)||!(a>0))return;
    if(g.k===1&&n>1){const r=Math.pow(24,-a/(n-1)),z=1-Math.pow(r,n);f.st=2;this.ev=[];for(let j=0;j<n;j++)for(let q=0;q<6;q++){const x=fon(q)?0:f.rows[q]&&f.rows[q][s-f.from+j]|0;if(x)this.ev.push({t:T0+D*(1-Math.pow(r,j))/z,q,x,o:j})}}
    else if(g.k===2){let d=.75/this.fb;while(d>.9)d/=2;if(!this.gc)this.gc=[new Float32Array(65536),new Float32Array(65536)];this.gc[0].fill(0);this.gc[1].fill(0);this.G={w:0,d:d*this.sr,k:Math.exp(-a*Math.log(24)/(D*this.sr)),D:D*this.sr,l:[0,0],h:[0,0],pk:0,n:0}}}
  /* the echo: what the fill's drums play is in gl and gr, and goes out as it is; the delay is fed with it and with itself, crossed over */
  echo(L0,R0,a,b){const G=this.G,[bl,br]=this.gc,X=this.gl,Y=this.gr,sr=this.sr,lc=1-Math.exp(-6.2832*3200/sr),hc=1-Math.exp(-6.2832*140/sr),lo=.018*sr,l=G.l,h=G.h;let w=G.w,d=G.d;const k=w<G.D?.8:.6;
    for(let i=a;i<b;i++){d*=G.k;const p=w-d,j=Math.floor(p),u=p-j,x0=j>=0?bl[j&65535]+(bl[(j+1)&65535]-bl[j&65535])*u:0,y0=j>=0?br[j&65535]+(br[(j+1)&65535]-br[j&65535])*u:0;
      l[0]+=lc*(x0-l[0]);l[1]+=lc*(y0-l[1]);h[0]+=hc*(l[0]-h[0]);h[1]+=hc*(l[1]-h[1]);const x=l[0]-h[0],y=l[1]-h[1],o=d>4*lo?1:d>lo?(d-lo)/(3*lo):0;
      bl[w&65535]=X[i]*.9+y*k;br[w&65535]=Y[i]*.35+x*k;L0[i]+=X[i]+.75*o*x;R0[i]+=Y[i]+.75*o*y;w++;const m=Math.abs(x)+Math.abs(y);if(m>G.pk)G.pk=m}
    G.w=w;G.d=d;G.n+=b-a;if(d<lo&&w>=G.D){this.G=null}else if(G.n>.3*sr){if(w>G.D+.3*sr&&G.pk<3e-4||w>G.D+6*sr)this.G=null;G.n=0;G.pk=0}}
