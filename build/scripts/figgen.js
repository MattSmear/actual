/* A figure from its number. Dots and dashes that fill the cycle, the hands in turn, accents only after a dash */
function figRand(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
function mkFig(num,N){const r=figRand(Math.imul(num|0,7919)+Math.imul(N|0,104729)+17);for(let i=0;i<3;i++)r();
  /* how many dashes: between a fifth and two fifths of the units. The rest of the cycle is dots */
  const lo=Math.max(1,Math.round(N*.2)),hi=Math.max(lo,Math.min(Math.floor(N/2),Math.round(N*.4))),D=lo+Math.floor(r()*(hi-lo+1)),S=N-D,sym=new Array(S).fill(1);
  for(let put=0;put<D;){const i=Math.floor(r()*S);if(sym[i]===1){sym[i]=2;put++}}
  /* an accent may fall only on the stroke after a dash; about three in five of those places take one, and at least one does */
  const el=[];for(let i=0;i<S;i++)if(sym[(i-1+S)%S]===2)el.push(i);const acc=new Array(S).fill(0);for(const i of el)if(r()<.6)acc[i]=1;if(!acc.some(Boolean))acc[el[Math.floor(r()*el.length)]]=1;
  /* laid out unit by unit. With an odd count of dots and dashes the hands change over each pass, so the rows run for two passes */
  const passes=S%2?2:1,M=N*passes,h=new Array(M).fill(-1),l=new Array(M).fill(0),k=new Array(M).fill(0),b=new Array(M).fill(0);
  let u=0,hand=1;for(let ps=0;ps<passes;ps++)for(let i=0;i<S;i++){h[u]=hand;l[u]=acc[i]?3:2;if(sym[i]===2){h[u+1]=hand;l[u+1]=1}u+=sym[i];hand^=1}
  /* the kick: the start of every pass, and under each accent the right hand plays. The bass goes with it, and in most figures one kick away from the start carries the second tone */
  for(let ps=0;ps<passes;ps++)k[ps*N]=1;for(let x=0;x<M;x++)if(l[x]===3&&h[x]===1&&!k[x])k[x]=.8;
  const ks=[];for(let x=0;x<M;x++){if(k[x]){b[x]=1;if(x%N)ks.push(x)}}if(ks.length&&r()<.6)b[ks[Math.floor(r()*ks.length)]]=2;
  return{n:N,m:M,h,l,k,b,sym,acc,S,D}}
const figWord=F=>F.sym.map((x,i)=>x===2?(F.acc[i]?'\u2501':'\u2014'):(F.acc[i]?'\u25cf':'\u00b7')).join(' ');
