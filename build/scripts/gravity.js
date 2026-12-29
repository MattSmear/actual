  /* ---------- a fill, and its gravity ----------
     A fill is {from, to, rows, on, g}: for the steps from `from` up to `to` each drum plays its row here in place of its own rhythm, is silent if it has none, or goes on as written where `on` says so (kick, skin, wood, snare, shaker, bass). Several can be waiting.
     g is the gravity, after the player's own MATLAB pieces and Drift bliss strike: the front of the fill is dropped like a ball. It plays, then again and again from its start, each time cut shorter by the same ratio (padding = orig*2^(-grav/K)) and quieter.
     The ratio is not free here. A first piece one m-th of the fill long, and every next one 1 - 1/m times the last, add up to the fill exactly: the ball comes to rest on the line the fill was leading to, whatever the tempo and the length.
     Upside down (up), the pieces come in the other order: it starts as a flutter and opens out until the longest lands on the line.
     What is dropped is the sound itself, as it leaves the drums' cells, not the hits: the drums in the fill are written to a memory from its first moment, and what is heard is that memory read from its start, piece after piece. A piece never reads ahead of the writing, in either order */
  fillAt(s){const Q=this.fq;while(Q.length&&s>=Q[0].to)Q.shift();for(const f of Q)if(s>=f.from&&s<f.to)return f;return null}
  fillIn(f){const ns=this.ns==null?-1e15:this.ns;if(!f){this.fq=this.fq.filter(q=>q.from<ns);return}if(!f.rows||!(f.to>f.from))return;this.fq=this.fq.filter(q=>q.to>ns&&q.to!==f.to);this.fq.push(f);this.fq.sort((a,b)=>a.from-b.from);if(this.fq.length>6)this.fq.length=6}
  gravGo(f,s){const sr=this.sr,D=Math.round((this.when(f.to)-this.when(s))*sr),m=Math.max(1.5,Math.min(32,+f.g.m||4)),r=1-1/m,lo=.009*sr,pw=1.2*Math.max(0,Math.min(1,+f.g.fade||0));if(!(D>4*lo))return;
    const l=[];let x=D/m,sum=0;while(x>=lo&&l.length<200){l.push([Math.round(x),Math.pow(x*m/D,pw)]);sum+=Math.round(x);x*=r}
    if(f.g.up){l.reverse();const rest=D-sum;if(rest>=lo)l.unshift([rest,l[0][1]]);else l[0][0]+=rest}
    let mx=0;for(const q of l)if(q[0]>mx)mx=q[0];if(!this.gc||this.gc[0].length<mx)this.gc=[new Float32Array(mx+64),new Float32Array(mx+64)];
    this.v=this.v.filter(v=>!v.fl);
    this.G={l,mx,D,w:0,k:0,u:0}}
  grav(L0,R0,a,b){const G=this.G,[cl,cr]=this.gc,X=this.gl,Y=this.gr,l=G.l,e=.0015*this.sr;
    for(let i=a;i<b;i++){if(G.w<G.mx){cl[G.w]=X[i];cr[G.w]=Y[i]}G.w++;if(G.k<l.length){const q=l[G.k],n=q[0],z=n-G.u,g=q[1]*(z<e?z/e:1);L0[i]+=cl[G.u]*g;R0[i]+=cr[G.u]*g;if(++G.u>=n){G.u=0;G.k++}}
      if(G.w>=G.D){this.G=null;this.v=this.v.filter(v=>!v.fl);return}}}
