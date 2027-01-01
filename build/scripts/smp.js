/* ---------- the sample as the tones' wave ----------
   The loop in the Kit window, a file or what the microphone heard, is also where the tones can take their wave (the waveform Sample): one cycle of the sound, cut where it has a pitch, and played round and round at the tone's own pitch.
   smpScan finds the places. Every 25 ms it asks how well the sound matches itself a little later, at every lag from 1/500 to 1/60 of a second, on a copy thinned to about 11 kHz. Where the match is good the sound has a pitch there, and the shortest lag that matches nearly as well as the best is its cycle. A sound with no pitch anywhere (a drum loop) gives its loudest places instead, with a cycle of 1/110 of a second.
   smpCycle cuts the cycle at one place: the lag found again to a fraction of a sample, up to four cycles in a row laid over each other, the small step where the end does not meet the start taken out, and the result as the strengths of its overtones, turned so that the lowest starts from zero going up. Overtones above 8 kHz in the sound as it was are left out: up there a voice is breath, and the tones are to have no hiss. Every cycle is brought to the same strength. */
/*smp-pure*/
function smpScan(L,R,sr){
  const n=L.length,D=Math.max(1,Math.round(sr/11025)),m=Math.floor(n/D),x=new Float32Array(m);
  for(let i=0,o=0;i<m;i++,o+=D){let s=0;for(let k=0;k<D;k++)s+=L[o+k]+R[o+k];x[i]=s/(2*D)}
  const srd=sr/D,lo=Math.max(2,Math.floor(srd/500)),hi=Math.ceil(srd/60),W=2*hi,hop=Math.max(1,Math.round(srd*.025)),r=new Float32Array(hi+2),q=new Float64Array(m+1),all=[];
  for(let i=0;i<m;i++)q[i+1]=q[i]+x[i]*x[i];
  let emax=0;for(let a=0;a+W+hi<m;a+=hop){const e=(q[a+W]-q[a])/W;if(e>emax)emax=e}
  if(emax<1e-9)return{fr:[],voiced:false,secs:n/sr};
  for(let a=0;a+W+hi<m;a+=hop){const e0=q[a+W]-q[a];if(e0/W<emax*.0025)continue;
    let best=0;for(let t=lo-1;t<=hi+1;t++){let s=0;for(let i=0;i<W;i++)s+=x[a+i]*x[a+i+t];const den=e0+q[a+t+W]-q[a+t];r[t]=den>1e-12?2*s/den:0;if(t>=lo&&t<=hi&&r[t]>best)best=r[t]}
    let t0=-1;if(best>0)for(let t=lo;t<=hi;t++)if(r[t]>=.92*best&&r[t]>=r[t-1]&&r[t]>=r[t+1]){t0=t;break}
    all.push({p:a*D,T:t0<0?0:t0*D,v:t0<0?0:r[t0],e:Math.sqrt(e0/W)})}
  const top=Math.sqrt(emax);let fr=all.filter(f=>f.v>=.7&&f.e>=.12*top),voiced=fr.length>=3;
  if(!voiced){const T=Math.round(sr/110);fr=all.filter(f=>f.e>=.3*top&&f.p+2*T+2<n).map(f=>({p:f.p,T,v:0,e:f.e}))}
  if(fr.length>64){const k=fr.length,o=[];for(let i=0;i<64;i++)o.push(fr[Math.round(i*(k-1)/63)]);fr=o}
  return{fr,voiced,secs:n/sr}}
function smpCycle(L,R,sr,f,voiced){
  const n=L.length,N=1024,M=j=>{j=j<0?0:j>=n?n-1:j;return(L[j]+R[j])*.5},
    X=i=>{const j=Math.floor(i),u=i-j,a=M(j-1),b=M(j),c=M(j+1),d=M(j+2);return((( .5*(d-a)+1.5*(b-c))*u+(a-2.5*b+2*c-.5*d))*u+.5*(c-a))*u+b};   /* between two values of the sound, a smooth curve through the four nearest */
  let P=f.T;
  if(voiced){const D=Math.max(2,Math.round(sr/11025)+1),Wf=Math.max(16,Math.min(2*f.T,n-f.p-f.T-D-2)),rr=[];let bt=f.T,bv=-2;
    for(let t=f.T-D;t<=f.T+D;t++){let s=0,e1=0,e2=0;for(let i=0;i<Wf;i++){const a=L[f.p+i]+R[f.p+i],b=L[f.p+i+t]+R[f.p+i+t];s+=a*b;e1+=a*a;e2+=b*b}const v=2*s/(e1+e2+1e-20);rr.push(v);if(v>bv){bv=v;bt=t}}
    const k=bt-(f.T-D);P=bt;if(k>0&&k<rr.length-1){const a=rr[k-1],b=rr[k],c=rr[k+1],dn=a-2*b+c;if(dn<0)P=bt+.5*(a-c)/dn}}
  let K=voiced?Math.max(1,Math.min(4,Math.floor(sr/30/P))):1;while(K>1&&f.p+(K+1)*P+2>=n)K--;
  const y=new Float64Array(N);let yN=0,mean=0;
  for(let k=0;k<K;k++){const o=f.p+k*P;for(let j=0;j<N;j++)y[j]+=X(o+j*P/N);yN+=X(o+P)}
  const d=(yN-y[0])/K;for(let j=0;j<N;j++){y[j]=y[j]/K-d*j/N;mean+=y[j]}mean/=N;
  let pk=1e-9;for(let j=0;j<N;j++){y[j]-=mean;const a=Math.abs(y[j]);if(a>pk)pk=a}
  const H=Math.max(1,Math.min(255,Math.floor(P/2)-1,Math.floor(8000*P/sr))),re=new Float32Array(H+1),im=new Float32Array(H+1),C=new Float64Array(N),S=new Float64Array(N);
  for(let j=0;j<N;j++){C[j]=Math.cos(2*Math.PI*j/N);S[j]=Math.sin(2*Math.PI*j/N)}
  const A=new Float64Array(H+1),B=new Float64Array(H+1);let pw=0;
  for(let h=1;h<=H;h++){let a=0,b=0;for(let j=0;j<N;j++){const k=(h*j)%N;a+=y[j]*C[k];b+=y[j]*S[k]}A[h]=2*a/N;B[h]=2*b/N;pw+=(A[h]*A[h]+B[h]*B[h])/2}
  const phi=Math.atan2(A[1],B[1]),g=Math.min(.26/Math.sqrt(pw+1e-20),1.15/pk);
  for(let h=1;h<=H;h++){const c=Math.cos(h*phi),s=Math.sin(h*phi);re[h]=g*(A[h]*c-B[h]*s);im[h]=g*(A[h]*s+B[h]*c)}
  return{re,im,P,K,H}}
/*smp-pure-end*/
/* Place, 0 to 1, is where in the sound the first tone's cycle is cut. Each tone cuts its own, a seventh of the places further on for each step of its turn (the number it already has for its ring), so a chord is several moments of the sound at once. */
let sAt=.25,SM=null,smpW=new Map();
const smpHave=()=>!!(lOwn&&srcL&&srcL.length>2000);
function smpTab(){if(!smpHave())return null;if(!SM||SM.src!==srcL){SM=smpScan(srcL,srcR||srcL,srcSR);SM.src=srcL;smpW=new Map()}return SM.fr.length?SM:null}
const smpBase=T=>Math.round(sAt*(T.fr.length-1)),smpIx=d=>{const T=smpTab();if(!T)return-1;const M=T.fr.length;return(smpBase(T)+(euTurn(d)-1)*Math.max(1,Math.round(M/7)))%M};
function smpWave(d){const i=smpIx(d);if(i<0||!ctx)return null;let w=smpW.get(i);
  if(!w){if(smpW.size>=24){const keep=new Set(dots.map(x=>x.si));for(const k of[...smpW.keys()])if(!keep.has(k))smpW.delete(k)}
    const c=smpCycle(srcL,srcR||srcL,srcSR,SM.fr[i],SM.voiced);w=ctx.createPeriodicWave(c.re,c.im,{disableNormalization:true});smpW.set(i,w)}
  d.si=i;return w}
function smpApply(){for(const d of dots)if(!d.k&&d.a){setWave(d.a,d);d.mx=0}}
function smpNew(){SM=null;smpW=new Map();if(wave==='sample')smpApply()}
function smpSay(){const T=wave==='sample'?smpTab():null;if(T)setT($('smp-at-o'),(T.fr[smpBase(T)].p/srcSR).toFixed(2)+' s of '+T.secs.toFixed(1)+(T.voiced?'':', no pitch found'))}
function smpPaint(){const on=wave==='sample',T=on?smpTab():null;$('smp-ctl').hidden=!T;$('smp-msg').hidden=!(on&&!T);
  if(on&&!T)setT($('smp-msg'),smpHave()?'No place in this sound could be cut into a cycle. The tones are sines.':'No sample yet. In the Kit window, use Microphone, or set Sounds to Loop and load a file. The tones are sines until then.');
  if(T){$('smp-at').value=Math.round(sAt*1000);smpSay()}}
