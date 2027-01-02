/* ---------- the deal: the swells' ring as one line, its hits dealt round the tones (Drift euclid, 1 Jan 2027) ----------
   It is the fills' deal, done to the tones. In a fill the hits are dealt round the drums, a hand of steps to each in turn, in an order drawn for that fill. Here the swells' ring is the line, the tones are the drums, and each hit of the ring goes to one tone, so a chord speaks as a melody.
   DL.on 0: every tone plays every hit of the ring, each turned its own number of steps, as before. DL.on 1: dealt.
   DL.h is the hand: the ring's turn is cut into stretches of so many steps, and the hits in one stretch go to one tone. A stretch with no hit in it is passed over, so the next tone is not skipped.
   DL.sd draws the order the tones take their hands in. Each tone has a number of its own from DL.sd and its turn number (tu), and the order is by that number, so a tone that comes or goes leaves the others in the order they had.
   The tones dealt to are those that swell (any row but the steady one). With T of them and S stretches in a turn that hold hits, the deal comes round after T/gcd(S,T) turns, and a tone's swell oscillator plays that whole cycle once (dlPat is which of its steps are the tone's; dlFour is the cycle as cosines and sines, by the strikes' own point-by-point turn and transform).
   Every tone reads the same ring unturned, counted from beat 0 on its own row's clock. So tones on one row share the line exactly and sound one at a time; tones on different rows each take their hands on their own clock.
   dlTick sees the order, the hand or the number change and begins the swells again. d.dq is the deal a tone's swell is playing, or null */
let DL={on:0,h:2,sd:1},dlLast='';
const dlNo=(sd,tu)=>{let x=(Math.imul(sd|0,0x9E3779B1)^Math.imul(tu|0,0x85EBCA6B))>>>0;x^=x>>>16;x=Math.imul(x,0x7FEB352D)>>>0;x^=x>>>15;x=Math.imul(x,0x846CA68B)>>>0;x^=x>>>16;return x>>>0},
  dlOrd=sd=>dots.filter(d=>!d.k&&amRate(d)>0).map(d=>[dlNo(sd==null?DL.sd:sd,euTurn(d)),d]).sort((a,b)=>a[0]-b[0]||a[1].tu-b[1].tu).map(x=>x[1]),
  dlPat=(P,n,h,T,p)=>{const si=new Int16Array(n);let S=0,was=-1;for(let i=0;i<n;i++){if(!P[i]){si[i]=-1;continue}const c=Math.floor(i/h);if(c!==was){was=c;S++}si[i]=S-1}
    const g=(a,b)=>b?g(b,a%b):a,m=T/g(S,T),L=n*m,Q=new Uint8Array(L);for(let t=0;t<m;t++)for(let i=0;i<n;i++)if(si[i]>=0&&(t*S+si[i])%T===p)Q[t*n+i]=1;return{Q,L,m,S}},
  dlFour=(Q,L,N)=>{const w=esTurn(Q,L,N),re=new Float64Array(N),im=new Float64Array(N);let mu=0;for(let i=0;i<N;i++){re[i]=w[i];mu+=w[i]/N}esFft(re,im);const M=N/2-1,A=new Float32Array(M+1),B=new Float32Array(M+1);for(let m=1;m<=M;m++){A[m]=2*re[m]/N;B[m]=-2*im[m]/N}return{A,B,mu}},
  dlCo=d=>{const W=dlOrd(),T=W.length,p=W.indexOf(d);if(p<0)return null;const n=EU.n,key=EU.k+'/'+n+'|'+ES.m+esKey()+'|'+DL.h+'|'+T+'|'+p;if(d.dc&&d.dc.key===key)return d.dc;
    const D=dlPat(euPat(EU.k,n),n,DL.h,T,p),C=dlFour(D.Q,D.L,D.L>32?8192:4096);return d.dc={key,A:C.A,B:C.B,mu:C.mu,L:D.L,Q:D.Q,p,T}},
  /* the cycle begun where the count of steps stands. A browser that will not take the longer wave is given its first 2047 terms */
  dlWave=(d,T)=>{const C=d.dq,th=frac((amRate(d)*beatPos(T)+amFlip(d))/C.L);let M=C.A.length-1;for(;;){const re=new Float32Array(M+1),im=new Float32Array(M+1);for(let m=1;m<=M;m++){const c=Math.cos(2*Math.PI*m*th),s=Math.sin(2*Math.PI*m*th);re[m]=C.A[m]*c+C.B[m]*s;im[m]=C.B[m]*c-C.A[m]*s}
    try{return ctx.createPeriodicWave(re,im,{disableNormalization:true})}catch(e){if(M<=2047)throw e;M=2047}}},
  dlSig=()=>DL.on?DL.h+'|'+dlOrd().map(d=>d.id).join(','):'',
  dlTick=()=>{const g=dlSig();if(g===dlLast)return;dlLast=g;euApply();paintList();dlDraw()},
  dlOut=()=>[DL.on,DL.h,DL.sd],
  dlIn=a=>{if(!Array.isArray(a)||a.length!==3||!a.every(Number.isInteger))return;DL={on:a[0]?1:0,h:clamp(a[1],1,8),sd:clamp(a[2],1,2e9)}},
  /* another order: numbers are drawn until the tones stand in an order they did not have */
  dlAgain=()=>{const was=dlOrd().map(d=>d.id).join(',');for(let i=0;i<24;i++){const sd=1+Math.floor(Math.random()*1e9);DL.sd=sd;if(dlOrd().length<2||dlOrd().map(d=>d.id).join(',')!==was)break}},
  dlSay=d=>{const W=dlOrd(),p=W.indexOf(d);return p<0?'':', hand '+(p+1)+' of '+W.length};
/* the drawing: the tones dealt to, highest at the top, and the steps that are each one's, over the longest of their cycles (64 beats at most). Time runs in beats, so tones on different rows are drawn against each other as they sound */
function dlDraw(){const v=$('dl-pic');if(!v)return;while(v.firstChild)v.removeChild(v.firstChild);if(!DL.on){v.setAttribute('viewBox','0 0 320 4');return}
  const W=dlOrd(),T=W.length,n=EU.n,P=euPat(EU.k,n),rows=W.map((d,p)=>({d,r:amRate(d),fl:amFlip(d),D:dlPat(P,n,DL.h,T,p)})).sort((a,b)=>fOf(b.d)-fOf(a.d)),NS='http://www.w3.org/2000/svg',X0=46,XW=270,RH=11;
  const span=Math.min(64,Math.max(1,...rows.map(o=>o.D.L/o.r))),el=(t,a)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);v.appendChild(e);return e};
  v.setAttribute('viewBox','0 0 320 '+(Math.max(1,T)*RH+6));
  rows.forEach((o,i)=>{const y=3+i*RH;el('line',{x1:X0,y1:y+RH-2,x2:X0+XW,y2:y+RH-2,stroke:'currentColor','stroke-width':.4,opacity:.45});const t=el('text',{x:0,y:y+RH-3,'font-size':8.5,fill:'currentColor'});t.textContent=txtOf(o.d.c)+(o.d.o>1?' ('+o.d.o+')':'');
    const st=1/o.r,w=Math.max(1.6,st/span*XW-.8);for(let j=0;;j++){const b=(j-o.fl)*st;if(b>=span-1e-9)break;if(b<-1e-9||!o.D.Q[j%o.D.L])continue;el('rect',{x:(X0+b/span*XW).toFixed(1),y:y+1,width:Math.min(w,X0+XW-(X0+b/span*XW)).toFixed(1),height:RH-4,fill:'currentColor'})}})}
function dlPaint(){if(!$('dl-h'))return;for(const e of document.querySelectorAll('.dl-x'))e.hidden=!DL.on;$('dl-h').value=DL.h;setT($('dl-h-o'),DL.h+(DL.h===1?' step':' steps'));const n=dlOrd().length;setT($('dl-say'),!DL.on?'':n<2?'The deal wants two tones or more that swell: put tones on any row above the steady one.':'');dlDraw()}
