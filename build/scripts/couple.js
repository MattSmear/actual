  /* ---------- the wobble's speed, taken from the tones' swells (Drift path) ----------
     this.sw is each sounding tone's swell clock: [turns a second, where it stood, when]. swS is how far up the swells are, taken together: each from 0 at its bottom to 1 at its top,
     and the mean of them; or, with this.swm set, all of them multiplied together, which is near 1 only when every swell is up at once and so brings the differences between the swells' rates into it. A steady tone is always at its top. With no tone sounding it answers -1, and the wobble goes as Mixed does.
     With the wobble's rate at -2 the swells do not move the wobble itself but how fast it goes: 6^S wobbles a beat, which is 1 when every swell is down and 6 when every one is up.
     swPh is where that wobble stands, in turns: its speed added up, two thousandths of a second at a time, from the last beat the swells were put back on the kick (every this.swn beats; 0, never).
     The first version of this page took the wobble's depth from the swells' differences instead. It was refused by ear */
  swS(t){const S=this.sw;if(!S||!S.length)return -1;const mu=this.swm;let a=mu?1:0;for(let k=0;k<S.length;k++){const q=S[k],x=.5+.5*Math.cos(6.283185307*(q[1]+q[0]*(t-q[2])));if(mu)a*=x;else a+=x}return mu?a:a/S.length}
  swPh(t){if(!this.sw||!this.sw.length)return -1;const fb=this.fb,rn=this.swn|0;if(this.wsT==null||t<this.wsT||t-this.wsT>30){this.wsT=t;this.wsp=0;this.wsc=null}
    while(this.wsT<t){const h=Math.min(.002,t-this.wsT),S=this.swS(this.wsT);if(S<0){this.wsT=t;return -1}
      if(rn>0){const c=Math.floor((this.wsT-this.tref)*fb/rn+1e-9);if(c!==this.wsc){this.wsc=c;this.wsp=0}}
      this.wsp+=Math.pow(6,S)*fb*h;this.wsT+=h}
    return this.wsp-Math.floor(this.wsp)}
