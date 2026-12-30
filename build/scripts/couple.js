  /* ---------- the wobble, taken from the tones' swells (Drift path) ----------
     this.sw is each sounding tone's swell clock: [turns a second, where it stood, when]. Each is a pointer going round; add the pointers and take the length of the sum, squared,
     over what it would be with all of them together. That is 1 when every swell is at its top at once and falls as they part, and what moves in it is only the differences
     between the swells' rates: two tones swelling 1 and 3/2 times a beat give a wobble of 1/2 a beat. One tone alone is measured against the beat, so the wobble is its own swell.
     With no tone sounding it answers -1, and the wobble is each note's own */
  swR(t){const S=this.sw;if(!S||!S.length)return -1;let re=0,im=0,n=S.length;for(let k=0;k<n;k++){const q=S[k],th=6.283185307*(q[1]+q[0]*(t-q[2]));re+=Math.cos(th);im+=Math.sin(th)}if(n===1){re+=1;n=2}return(re*re+im*im)/(n*n)}
