/* ---------- the rings of the swells and of the wobble (Drift euclid) ----------
   The swells have a ring, as each drum has: EU.n steps, EU.k of them swell, spread as evenly as they will go by the drums' own rule.
   A tone's row says how fast the steps come (its swells a beat, as before). On a step that swells the tone rises to its top exactly on the step, in the shape the plain swell had; on the other steps it stays down. So with k = n it is the plain swell, and anything less leaves swells out.
   The steps are counted from beat 0, the same for every tone on a row. Rows below the origin run half a step late, as their swells always did.
   One oscillator plays a whole turn of the ring. euCo works the turn out once, as a sum of cosines and sines (a raised cosine one step wide has the terms W/2 * sinc(mW) / (1 - (mW)^2), W = 1/n); euWave is that turn begun at any point of itself; euMu is its average height, which the tone's level is set by. When the hits are strikes (ES.m, see above) the turn comes from esCo instead.
   BE is the same for the bass's wobble: of every BE.n wobbles, BE.k open and the rest stay shut. The engine is sent which (bePat), and nothing when all of them open */
let EU={k:3,n:8},BE={k:5,n:8},euKey='',euA=null,euB=null,euM=.5;
const euPat=(k,n)=>{const a=new Uint8Array(n),kk=Math.min(k,n);for(let i=0;i<kk;i++)a[Math.floor(i*n/kk)%n]=1;return a},
  euOk=a=>Array.isArray(a)&&a.length===2&&Number.isInteger(a[0])&&Number.isInteger(a[1])&&a[1]>=1&&a[1]<=16&&a[0]>=1&&a[0]<=a[1],
  euMu=()=>{euCo();return euM},
  esDemo=()=>EU,
  euCo=()=>{const key=EU.k+'/'+EU.n+esKey();if(key===euKey)return;euKey=key;const n=EU.n,P=euPat(EU.k,n);if(ES.m){const C=esCo(P,n);euA=C.A;euB=C.B;euM=C.mu;return}euM=EU.k/(2*n);const M=Math.min(160,8*n+8),W=1/n,PI=Math.PI;euA=new Float32Array(M+1);euB=new Float32Array(M+1);
    for(let m=1;m<=M;m++){const x=m*W,c=Math.abs(x-1)<1e-9?W/4:(W/2)*(Math.sin(PI*x)/(PI*x))/(1-x*x);let ca=0,sa=0;for(let h=0;h<n;h++)if(P[h]){ca+=Math.cos(2*PI*m*h/n);sa+=Math.sin(2*PI*m*h/n)}euA[m]=2*c*ca;euB[m]=2*c*sa}},
  euWave=th=>{euCo();const M=euA.length-1,re=new Float32Array(M+1),im=new Float32Array(M+1);for(let m=1;m<=M;m++){const c=Math.cos(2*Math.PI*m*th),s=Math.sin(2*Math.PI*m*th);re[m]=euA[m]*c+euB[m]*s;im[m]=euB[m]*c-euA[m]*s}return ctx.createPeriodicWave(re,im,{disableNormalization:true})},
  /* a new ring: every sounding tone's swell is begun again on it, where the count of steps now stands */
  euApply=()=>{if(!ctx)return;const T=ctx.currentTime+.03;for(const d of dots)if(d.a&&!d.k)lfoStart(d,T)},
  euIn=a=>{if(!euOk(a)||(a[0]===EU.k&&a[1]===EU.n))return false;EU={k:a[0],n:a[1]};return true},
  beIn=a=>{if(euOk(a))BE={k:a[0],n:a[1]}},
  bePat=()=>BE.k>=BE.n?null:Array.from(euPat(BE.k,BE.n)),
  euPic=(k,n)=>Array.from(euPat(k,n),x=>x?'\u25cf':'\u25cb').join(''),
  euSet=(R,k,n)=>{n=clamp(Math.round(n),1,16);R.n=n;R.k=clamp(Math.round(k),1,n)};
function euPaint(){for(const[id,R]of[['eu',EU],['be',BE]]){const a=$(id+'-k'),b=$(id+'-n');if(!a||!b)continue;a.max=R.n;a.value=R.k;b.value=R.n;setT($(id+'-k-o'),R.k+' of '+R.n);setT($(id+'-n-o'),String(R.n));setT($(id+'-pic'),euPic(R.k,R.n))}}
