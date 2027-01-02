/* ---------- a hit's shape: a swell, or a strike with attack, decay, sustain and release ----------
   ES.m 0: each hit is the plain swell, rising to its top exactly on the step, as these pages were first made.
   ES.m 1: each hit is struck on its step. The tone rises to its top in ES.a of a step (attack); falls from there toward ES.s of the way up (sustain), getting 95% of the way in ES.d steps (decay); stays there until the step ends; and then falls away, 95% of the way in ES.r steps (release). A hit on the very next step strikes again from wherever the tone then is.
   All the times are in steps, so every row plays the same shape at its own speed.
   esTurn is one turn of a ring in the shape chosen, worked out point by point over two turns so that the start of the turn carries what is left of its end. esCo turns a struck turn into the cosines and sines the oscillator needs, by a Fourier transform of 4096 points, which is as finely as the browsers keep such a wave. esDemo, which each page gives, is the ring the little drawing shows */
let ES={m:0,a:.03,d:2,s:0,r:2};
/* each tone's turn: its ring is turned that many steps round, as a drum's ring can be, so the tones do not all swell on the same steps. Nothing sets it. A tone takes the next number the first time it is listed or sounds, 1 for the first, 2 for the next and on, and keeps it (saved with the tone as tu), so taking a tone away leaves the others' rhythms where they were */
const euTurn=d=>{if(!(d.tu>0)){let m=0;for(const x of dots)if(!x.k&&x.tu>m)m=x.tu;d.tu=m+1}return d.tu},tuIn=(d,t)=>{if(Number.isInteger(t)&&t>0&&t<1e5)d.tu=t;return d};
const esKey=()=>ES.m?'|'+ES.a.toFixed(3)+','+ES.d.toFixed(3)+','+ES.s.toFixed(3)+','+ES.r.toFixed(3):'',
  esTurn=(P,n,N)=>{const w=new Float32Array(N);
    if(!ES.m){for(let i=0;i<N;i++){const x=i*n/N,j=Math.round(x);w[i]=P[j%n]?.5+.5*Math.cos(2*Math.PI*(x-j)):0}return w}
    const A=Math.max(.01,ES.a),Dk=3/Math.max(.02,ES.d),Rk=3/Math.max(.02,ES.r),S=ES.s;let lvl=0,l0=0,lr=0,tr=0,gate=false,cur=-1;
    for(let pass=0;pass<2;pass++)for(let i=0;i<N;i++){const X=pass*n+i*n/N,a=Math.floor(X+1e-9),t=X-a;
      if(a!==cur){cur=a;if(P[a%n]){l0=lvl;gate=true}else if(gate){gate=false;lr=lvl;tr=X}}
      lvl=gate?(t<A?l0+(1-l0)*t/A:S+(1-S)*Math.exp(-Dk*(t-A))):lr*Math.exp(-Rk*(X-tr));if(pass)w[i]=lvl}
    return w},
  esFft=(re,im)=>{const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
    for(let len=2;len<=n;len<<=1){const ang=-2*Math.PI/len,wr=Math.cos(ang),wi=Math.sin(ang);for(let i=0;i<n;i+=len){let cr=1,ci=0;for(let k=0;k<len/2;k++){const a=i+k,b=a+len/2,xr=re[b]*cr-im[b]*ci,xi=re[b]*ci+im[b]*cr;re[b]=re[a]-xr;im[b]=im[a]-xi;re[a]+=xr;im[a]+=xi;const t=cr*wr-ci*wi;ci=cr*wi+ci*wr;cr=t}}}},
  esCo=(P,n)=>{const N=4096,w=esTurn(P,n,N),re=new Float64Array(N),im=new Float64Array(N);let mu=0;for(let i=0;i<N;i++){re[i]=w[i];mu+=w[i]/N}esFft(re,im);const M=N/2-1,A=new Float32Array(M+1),B=new Float32Array(M+1);for(let m=1;m<=M;m++){A[m]=2*re[m]/N;B[m]=-2*im[m]/N}return{A,B,mu}},
  /* a new shape: every sounding tone's swell is begun again in it, where the count of steps now stands */
  esApply=()=>{if(!ctx)return;const T=ctx.currentTime+.03;for(const d of dots)if(d.a&&!d.k)lfoStart(d,T)},
  esOut=()=>[ES.m,+ES.a.toFixed(3),+ES.d.toFixed(3),+ES.s.toFixed(3),+ES.r.toFixed(3)],
  esIn=a=>{if(!Array.isArray(a)||a.length!==5||!a.every(Number.isFinite))return;const q={m:a[0]?1:0,a:clamp(a[1],.02,1),d:clamp(a[2],.1,4),s:clamp(a[3],0,1),r:clamp(a[4],.05,4)};if(q.m===ES.m&&q.a===ES.a&&q.d===ES.d&&q.s===ES.s&&q.r===ES.r)return;ES=q;esApply()},
  /* the three sliders of time run evenly in how many times longer, so the short end has room */
  ESR={a:[.02,1],d:[.1,4],r:[.05,4]},esTo=(k,x)=>ESR[k][0]*Math.pow(ESR[k][1]/ESR[k][0],clamp(x,0,1)),esFrom=(k,v)=>Math.log(v/ESR[k][0])/Math.log(ESR[k][1]/ESR[k][0]),
  esSay=v=>Math.abs(v-1)<.05?'1 step':v<1?(v<.095?v.toFixed(2):v.toFixed(1))+' of a step':v.toFixed(1)+' steps';
/* the little drawing: the ring in the shape as set, from silence at the thin line up to full, with a dot under each step that hits. A ring of 8 steps or fewer is drawn twice over */
function esDraw(){const line=$('es-line'),g=$('es-dots');if(!line||!g)return;const R=esDemo(),n=R.n,P=euPat(R.k,n),turns=n<=8?2:1,N=40*n,w=esTurn(P,n,N),W=320,H=34,y0=40,pts=[];
  for(let t=0;t<turns;t++)for(let i=0;i<N;i++)pts.push((4+(t*N+i)/(turns*N)*(W-8)).toFixed(1)+','+(y0-H*(1-depth+depth*w[i])).toFixed(1));
  pts.push((W-4)+','+(y0-H*(1-depth+depth*w[0])).toFixed(1));line.setAttribute('points',pts.join(' '));
  while(g.firstChild)g.removeChild(g.firstChild);const ns=turns*n;for(let s=0;s<=ns;s++){const c=document.createElementNS('http://www.w3.org/2000/svg','circle'),hit=P[s%n];c.setAttribute('cx',(4+s/ns*(W-8)).toFixed(1));c.setAttribute('cy',50);c.setAttribute('r',hit?3:2.2);c.setAttribute('fill',hit?'currentColor':'none');c.setAttribute('stroke','currentColor');c.setAttribute('stroke-width',1);if(!hit)c.setAttribute('opacity',.55);g.appendChild(c)}}
function esPaint(){if(!$('es-a'))return;for(const e of document.querySelectorAll('.es-x'))e.hidden=!ES.m;for(const k of['a','d','r']){$('es-'+k).value=Math.round(esFrom(k,ES[k])*1000);setT($('es-'+k+'-o'),esSay(ES[k]))}$('es-s').value=Math.round(ES.s*1000);setT($('es-s-o'),ES.s<.005?'nothing':Math.round(ES.s*100)+'%');esDraw()}

/* ---------- shorter steps, and the tones' octaves (2 Jan 2027) ----------
   SX: a step of the swells' ring is 1, 1/2, 1/3 or 1/4 of what the tone's row says (SX is 1 to 4, and amRate is that many times the row's). BX is the same for the bass's wobble: that many wobbles where there was one (sent to the engine as bwob.x).
   A tone has an octave, d.o, 1 to 6: 1 is where it is put down, and each one up doubles its pitch. A tap on a tone takes it to the next, and after 6 to 1 again. A finger held on a circle (HOLDMS) takes it away, where a tap did before. The number is drawn in the circle */
let SX=1,BX=1;
const SXS=[1,2,3,4],HOLDMS=550,
  sxIn=v=>{if(Number.isInteger(v)&&v>=1&&v<=4&&v!==SX){SX=v;esApply()}},
  bxIn=v=>{if(Number.isInteger(v)&&v>=1&&v<=4)BX=v},
  ocIn=(d,o)=>{if(Number.isInteger(o)&&o>=1&&o<=6)d.o=o;return d},
  ocUp=d=>{d.o=(d.o||1)%6+1;touch();paintList()},
  holdOff=s=>{if(s&&s.hold){clearTimeout(s.hold);s.hold=0}};
function holdArm(id){const s=drags.get(id);if(!s)return;s.hold=setTimeout(()=>{s.hold=0;if(drags.get(id)!==s||s.moved)return;const d=s.org?near(s.x,s.y,26):s.d;if(!d||dots.indexOf(d)<0)return;s.gone=true;removeDot(d);touch();paintList();paintCtl()},HOLDMS)}
