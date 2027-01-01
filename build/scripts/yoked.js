/* ---------- rings yoked to pitch (Drift euclid yoked) ----------
   Each tone's swells follow a ring of its own, and the ring is its pitch ratio: of the ratio's two numbers the larger is the steps and the smaller is how many of them swell, spread as evenly as they will go by the drums' own rule. A tone at 3/2 swells on 2 of every 3 steps, one at 8/3 on 3 of every 8, one at 1/1 on every step, which is the plain swell. Left of the origin the ratios are upside down and the rings are the same.
   Nothing sets a ring but where the tone is. A tone that changes column, by a drag, along its path, by a change of notes, or because the origin travels, takes the new column's ring at the next tick, from where the count of steps then stands (d.ek is the ring its swell is on).
   The rest is as in Drift euclid. A tone's row says how fast the steps come. On a step that swells the tone rises to its top exactly on the step, in the shape the plain swell had; on the others it stays down. The steps are counted from beat 0; rows below the origin run half a step late.
   One oscillator plays a whole turn of a ring. euCo works a ring's turn out once, as a sum of cosines and sines (a raised cosine one step wide has the terms W/2 * sinc(mW) / (1 - (mW)^2), W = 1/n), and keeps it; euWave is that turn begun at any point of itself; euMu is its average height, which the tone's level is set by. When the hits are strikes (ES.m, see above) the turn comes from esCo instead. The little drawing shows one hit and three steps left out, twice over, since here there is no one ring to show.
   BE is the ring of the bass's wobble, set by its two sliders as in Drift euclid: of every BE.n wobbles, BE.k open and the rest stay shut */
let BE={k:5,n:8};const euCache=new Map();
const euPat=(k,n)=>{const a=new Uint8Array(n),kk=Math.min(k,n);for(let i=0;i<kk;i++)a[Math.floor(i*n/kk)%n]=1;return a},
  euOk=a=>Array.isArray(a)&&a.length===2&&Number.isInteger(a[0])&&Number.isInteger(a[1])&&a[1]>=1&&a[1]<=16&&a[0]>=1&&a[0]<=a[1],
  euOf=d=>{const q=ratOf(d.c);return{k:Math.min(q[0],q[1]),n:Math.max(q[0],q[1])}},
  euKeyOf=d=>{const q=ratOf(d.c);return Math.min(q[0],q[1])+'/'+Math.max(q[0],q[1])},
  euMu=d=>{const r=euOf(d);return euCo(r.k,r.n).mu},
  esDemo=()=>({k:1,n:4}),
  euCo=(k,n)=>{const key=k+'/'+n+esKey();let C=euCache.get(key);if(C)return C;if(euCache.size>60)euCache.clear();const P=euPat(k,n);if(ES.m){C=esCo(P,n);euCache.set(key,C);return C}const M=Math.min(400,8*n+8),W=1/n,PI=Math.PI,A=new Float32Array(M+1),B=new Float32Array(M+1);
    for(let m=1;m<=M;m++){const x=m*W,c=Math.abs(x-1)<1e-9?W/4:(W/2)*(Math.sin(PI*x)/(PI*x))/(1-x*x);let ca=0,sa=0;for(let h=0;h<n;h++)if(P[h]){ca+=Math.cos(2*PI*m*h/n);sa+=Math.sin(2*PI*m*h/n)}A[m]=2*c*ca;B[m]=2*c*sa}
    C={A,B,mu:k/(2*n)};euCache.set(key,C);return C},
  euWave=(th,r)=>{const C=euCo(r.k,r.n),M=C.A.length-1,re=new Float32Array(M+1),im=new Float32Array(M+1);for(let m=1;m<=M;m++){const c=Math.cos(2*Math.PI*m*th),s=Math.sin(2*Math.PI*m*th);re[m]=C.A[m]*c+C.B[m]*s;im[m]=C.B[m]*c-C.A[m]*s}return ctx.createPeriodicWave(re,im,{disableNormalization:true})},
  beIn=a=>{if(euOk(a))BE={k:a[0],n:a[1]}},
  bePat=()=>BE.k>=BE.n?null:Array.from(euPat(BE.k,BE.n)),
  euPic=(k,n)=>Array.from(euPat(k,n),x=>x?'\u25cf':'\u25cb').join(''),
  euSet=(R,k,n)=>{n=clamp(Math.round(n),1,16);R.n=n;R.k=clamp(Math.round(k),1,n)};
function euPaint(){const a=$('be-k'),b=$('be-n');if(!a||!b)return;a.max=BE.n;a.value=BE.k;b.value=BE.n;setT($('be-k-o'),BE.k+' of '+BE.n);setT($('be-n-o'),String(BE.n));setT($('be-pic'),euPic(BE.k,BE.n))}
