/* The bar, as a table of sound one bar long.
   Its spectrum is fixed: partials at every multiple of the bar's rate, pink from bottom to top, with a struck resonance at each of the first harmonics
   of each tone on the square. What a pattern changes is only when the partials arrive. A band whose partials arrive together is a hit, and the
   resonances ring after it; a band whose partials arrive whenever is drone. So the more hits a bar holds, the less drone is left.
   A band's partials are dealt into sixteen classes, one for each way of counting round the bar's sixteen steps, and each class is given one phase.
   Those sixteen phases decide how the band's energy is shared among the sixteen steps. The energy is fixed, so not every rhythm can be had whole:
   one hit can, or hits spaced evenly; any other set of hits leaks, and the leak lands on other steps as quieter hits that were not asked for.
   This function holds everything the maker needs, so its text can be handed to a worker as it stands. */
function catchLib(){
const NB=8,NS=16,BANDS=[.18,.36,.7,1.4,2.8,5.6,11.2,22.4,64],BLEN=[.09,.07,.05,.05,.06,.07,.05,.035],BW=[1.5,1.7,1.25,1,1,1,1,1.1],TAU=6.283185307179586;
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
  for(let len=2;len<=n;len<<=1){const a=TAU/len,wr=Math.cos(a),wi=Math.sin(a),h=len>>1;for(let i=0;i<n;i+=len){let cr=1,ci=0;for(let j=0;j<h;j++){const u=i+j,v=u+h,xr=re[v]*cr-im[v]*ci,xi=re[v]*ci+im[v]*cr;re[v]=re[u]-xr;im[v]=im[u]-xi;re[u]+=xr;im[u]+=xi;const t=cr*wr-ci*wi;ci=cr*wi+ci*wr;cr=t}}}}
/* the sixteen class phases for a band that should arrive on the steps in `mask`: found by going back and forth between what is wanted
   (all the energy on those steps) and what is allowed (every class at full strength), in the manner of Gerchberg and Saxton.
   Gives the phases, and the share of the band's energy that lands on each step */
const seen=new Map();
function classes(mask){mask&=65535;let got=seen.get(mask);if(got)return got;
  const n=NS,cr=new Float64Array(n),ci=new Float64Array(n),pr=new Float64Array(n),pi=new Float64Array(n),W=TAU/n;let m=0;for(let i=0;i<n;i++)if(mask>>i&1)m++;
  for(let j=0;j<n;j++){const a=Math.PI*j*j/n+.7*j;cr[j]=Math.cos(a);ci[j]=Math.sin(a)}
  const fwd=()=>{for(let i=0;i<n;i++){let a=0,b=0;for(let j=0;j<n;j++){const w=W*j*i,c=Math.cos(w),d=Math.sin(w);a+=cr[j]*c-ci[j]*d;b+=cr[j]*d+ci[j]*c}pr[i]=a/n;pi[i]=b/n}};
  for(let it=0;it<40&&m;it++){fwd();const amp=1/Math.sqrt(m);for(let i=0;i<n;i++){if(mask>>i&1){const g=Math.hypot(pr[i],pi[i])||1;pr[i]*=amp/g;pi[i]*=amp/g}else{pr[i]*=.02;pi[i]*=.02}}
    for(let j=0;j<n;j++){let a=0,b=0;for(let i=0;i<n;i++){const w=-W*j*i,c=Math.cos(w),d=Math.sin(w);a+=pr[i]*c-pi[i]*d;b+=pr[i]*d+pi[i]*c}const g=Math.hypot(a,b)||1;cr[j]=a/g;ci[j]=b/g}}
  fwd();const ph=new Float64Array(n),share=new Float64Array(n);for(let j=0;j<n;j++)ph[j]=Math.atan2(ci[j],cr[j]);for(let i=0;i<n;i++)share[i]=m?pr[i]*pr[i]+pi[i]*pi[i]:0;
  got={ph,share};if(seen.size>4000)seen.clear();seen.set(mask,got);return got}
const hsh=(k,s)=>{let x=(Math.imul(k,2654435761)^Math.imul(s,40503))>>>0;x^=x>>>15;x=Math.imul(x,2246822519);x^=x>>>13;x=Math.imul(x,3266489917);x^=x>>>16;return(x>>>0)/4294967296};
const work=new Map();
/* o: pat (for each band, a 16-bit mask of the steps where it arrives), T (the bar in seconds), base (Hz), tones (pairs: ratio of the base, level),
   cond (the share of partials that keep their appointment), drone (how loud the partials that keep none are, 0 to 1), bright (1 leaves the drone pink; lower, the drone in each band above the third is turned down by a further step, up to 9 dB a band. The hits keep their full top end), spread (-1 to 1: how long a hit is; above 0 the low bands fall in pitch and the rest
   burst, below 0 every band rises), tune (how much of each band sits on the tones) */
function makeTable(o){
  const T=o.T,f0=1/T,base=o.base;let TN=16384;while(TN<36000*T&&TN<262144)TN*=2;
  let w=work.get(TN);if(!w){work.clear();w={reL:new Float64Array(TN),imL:new Float64Array(TN),reR:new Float64Array(TN),imR:new Float64Array(TN)};work.set(TN,w)}
  const{reL,imL,reR,imR}=w;reL.fill(0);imL.fill(0);reR.fill(0);imR.fill(0);
  const dn=o.drone==null?1:o.drone,dark=9*(1-(o.bright==null?1:o.bright)),kmax=Math.min(TN/2-1,Math.floor(Math.min(12000,.43*TN*f0)/f0)),s=o.spread,len=.25*Math.pow(16,Math.abs(s)),g=o.tune,sh=o.sharp||0,flo=(1-.8*g)*(1-.9*sh),G=5*g,Q=90*(1+1.5*sh);   /* sharp: past what Drift catch's Tuned reaches. The floor between the rings goes down, the rings narrow, and a band with no ring in it is turned down */
  /* the resonances: the first six harmonics of each tone, and the two octaves under the base where the kick lives */
  const pk=[];for(const t of o.tones||[])for(let h=1;h<=6;h++){const F=t[0]*base*h;if(F<12000)pk.push(F,F/(2*Q),t[1]/Math.pow(h,.8))}pk.push(base/2,base/(4*Q),.7,base/4,base/(8*Q),.7);
  let tot=0;
  for(let b=0;b<NB;b++){const fl=BANDS[b]*base,fh=BANDS[b+1]*base,k0=Math.max(1,Math.ceil(fl/f0)),k1=Math.min(kmax,Math.ceil(fh/f0)-1);if(k1<k0)continue;
    const m=o.pat[b]&65535,dk=Math.pow(10,-dark*Math.max(0,b-2)/20),cl=m?classes(m).ph:null,Ls=BLEN[b]*len,L=Ls/T,nw=Math.max(.5,Math.min(6,(fh-fl)*Ls/4)),w1=TAU*nw/(fh-fl),w2=w1*.618,lg=Math.log(fh/fl);let S=0,E=0,Ef=0;
    for(let k=k0;k<=k1;k++){const f=k*f0;let hr=flo,hi=0;
      for(let i=0;i<pk.length;i+=3){const d=(f-pk[i])/pk[i+1];if(d>-80&&d<80){const q=G*pk[i+2]/(1+d*d);hr+=q;hi-=q*d}}
      const sl=1/Math.sqrt(f);Ef+=flo*flo*sl*sl;hr*=sl;hi*=sl;E+=hr*hr+hi*hi;
      /* where in the hit this partial lands, 0 to 1 */
      const shape=s<0?Math.log(f/fl)/lg:b<3?Math.log(fh/f)/lg:.5+.28*Math.sin(w1*f+b)+.22*Math.sin(w2*f+2.2*b);S+=shape;
      if(m&&hsh(k,2)<o.cond){const p=cl[k%NS]-TAU*L*S,c=Math.cos(p),d=Math.sin(p),xr=hr*c-hi*d,xi=hr*d+hi*c;reL[k]=reR[k]=xr;imL[k]=imR[k]=xi}
      else{const a=Math.hypot(hr,hi)*dn*dk,pl=TAU*hsh(k,4),pr=TAU*hsh(k,5);reL[k]=a*Math.cos(pl);imL[k]=a*Math.sin(pl);reR[k]=a*Math.cos(pr);imR[k]=a*Math.sin(pr)}}
    /* each band keeps its own share of the whole, wherever the tones sit */
    const sc=Math.sqrt(BW[b]/(E+1e-30))*(o.lev?o.lev[b]:1)*(1-sh*Math.min(1,Ef/(E+1e-30)));tot+=BW[b];for(let k=k0;k<=k1;k++){reL[k]*=sc;imL[k]*=sc;reR[k]*=sc;imR[k]*=sc;reL[TN-k]=reL[k];imL[TN-k]=-imL[k];reR[TN-k]=reR[k];imR[TN-k]=-imR[k]}}
  fft(reL,imL);fft(reR,imR);
  const gn=.14/Math.sqrt(2*tot+1e-30),L=new Float32Array(TN),R=new Float32Array(TN);for(let i=0;i<TN;i++){L[i]=reL[i]*gn;R[i]=reR[i]*gn}return{L,R}}
/* one small change to a pattern: a hit added, a hit taken away, or a hit shifted a step. The fuller the bar, the likelier a hit is taken away */
function vary(pat,rnd){const p=pat.slice();let n=0;const on=[];for(let b=0;b<NB;b++)for(let i=0;i<NS;i++)if(p[b]>>i&1){n++;on.push(b*NS+i)}
  const u=rnd(),pa=n<3?.8:n<10?.5:n<20?.3:.15,pr=n<3?0:n<10?.15:n<20?.3:.45;
  if(!n||u<pa){for(let t=0;t<50;t++){const b=Math.floor(rnd()*NB),i=Math.floor(rnd()*NS);if(!(p[b]>>i&1)){p[b]|=1<<i;return p}}return p}
  const c=on[Math.floor(rnd()*on.length)],b=Math.floor(c/NS),i=c%NS;
  if(u<pa+pr&&n>1){p[b]&=~(1<<i);return p}
  const j=(i+(rnd()<.5?1:NS-1))%NS;if(p[b]>>j&1){p[b]&=~(1<<i);return p}p[b]=(p[b]&~(1<<i))|1<<j;return p}
return{NB,NS,BANDS,classes,makeTable,vary}}