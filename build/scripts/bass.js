/* ---------- the bass: its line and its sound ----------
   bLine: 0 by rule, as before; 1 a sequence of sixteenths; 2 dub, a few long notes with gaps. Each keeps a ring of its own in BRG, and the bass's fader, Steps and Turn work whichever is chosen.
   bSnd: 0 round, the bass as it was; 1 the wobble (wob.js). bVo is which of its voices: 0 sub, 1 growl, 2 the log drum, which is struck and does not wobble. bRt is how many wobbles a beat, bDp how deep, or for the log drum how hard it is struck. bHold is how long a note rings, where the line does not say.
   The sequence and the dub line are drawn from one number, bSd, by the rules below, and nothing in it is written out by hand. bPv: every so many bars its second half comes a sixteenth early */
const BPV=[0,2,4,8],SQN=32,BRT=[1,2,3,4,6,0,-1];
let bLine=1,bSnd=1,bVo=1,bRt=6,bDp=.75,bPv=2,bSd=12,BRG=[[16,4,0],[16,11,0],[32,5,0]],SQH=[];DR[5]=BRG[1].slice();
const bState=()=>({bMg:1,bLine,bSnd,bVo,bRt,bDp:+bDp.toFixed(3),bPv,bSd,BRG:BRG.map(q=>q.slice())}),
  /* q is a save or a scene, its DR already taken. One from before the sequence is as it was; the page as it was last left takes the sequence up (now) */
  bPut=(q,now)=>{const n=(v,c)=>typeof v==='number'&&v>=0&&v<=1?v:c,ok=g=>Array.isArray(g)&&(g.length===2||g.length===3)&&g.every(r=>drOk([r,r,r,r,r]));if(ok(q.BRG)){BRG=q.BRG.map(r=>r.slice(0,3));if(BRG.length<3)BRG.push([32,5,0])}
    if([0,1,2].includes(q.bLine)){bLine=q.bLine;bSnd=q.bSnd===0?0:1}else{bLine=0;bSnd=0}
    /* a save from before the bass had a line of its own takes the sequence up, if it is what was last left */
    if(now&&q.bLine==null){BRG[0]=DR[5].slice();bLine=1;bSnd=1;DR[5]=[16,DR[5][1]?11:0,0]}
    bDp=n(q.bDp,bDp);if(q.bVo===0||q.bVo===1||q.bVo===2)bVo=q.bVo;if(q.bVo!=null&&BRT[q.bRt]!==undefined)bRt=q.bRt;if(BPV[q.bPv]!==undefined)bPv=q.bPv;if(Number.isInteger(q.bSd)&&q.bSd>0)bSd=q.bSd;
    /* one version put the dub line in the sequence's place without being asked. What it moved goes back to the sequence, with its own ring, drawing, and the air between its notes; the scene its Dub button makes is left alone */
    if(!q.bMg&&bSnd===1){if(bLine===2&&!(DR[0][0]===32&&DR[0][1]===3)){BRG[2]=DR[5].slice();bLine=1;DR[5]=BRG[1].slice()}if(bLine===1){bRt=6;bHold=0;q.bHold=0;if(Math.abs(CL[5].ct-.5)<.001)CL[5].ct=.66}}},
  bLineSet=i=>{if(i===bLine)return;BRG[bLine]=DR[5].slice();bLine=i;DR[5]=BRG[i].slice();rngKey=''};
/* the rules. Sixteenths. A cell of three, four, six or eight steps goes round and starts again with the bar, so a three or a six leans across the beat and is set right at the line.
   Two or three notes: the root, its octave, and in some lines the fifth or a neighbour the square has. The cell starts on the root; its leaps are mostly to the octave and fall off the beat.
   w is how much a step wants to be struck: the fader takes that many steps, those that want it most. The first step and the leaps come first, then the ands and the last sixteenths, and the beats, where the kick is, last.
   Accents fall between the beats. One or two notes a bar are tied to the next and slide to it. The second bar, for 32 steps, is the first with its last beat changed */
function sqMake(sd){let z=(sd*2654435761)>>>0||1;const R=()=>{z^=z<<13;z>>>=0;z^=z>>>17;z^=z<<5;z>>>=0;return z/4294967296};R();R();R();
  const c=[3,4,6,6,8,8,8][Math.floor(R()*7)],x3=R(),pal=x3<.45?[2]:x3<.82?[2,2,1]:[2,2,3],cm=new Array(c).fill(0),ca=new Array(c).fill(0),cw=cm.map(()=>.6*R()),nl=Math.max(1,Math.round(c*(.22+.2*R())));
  for(let k=0,g=0;k<nl&&g<40;g++){const i=1+Math.floor(R()*(c-1));if(cm[i]||(i%4===0&&R()<.8))continue;cm[i]=pal[Math.floor(R()*pal.length)];cw[i]+=.35;k++}
  for(let k=0,na=c>4?2:1,g=0;k<na&&g<40;g++){const i=1+Math.floor(R()*(c-1));if(ca[i]||i%4===0)continue;ca[i]=1;cw[i]+=.2;k++}
  const base=[.34,.5,.74,.66],w=[],m=[],a=[],g=[];
  for(let j=0;j<16;j++){const i=j%c;m[j]=cm[i];a[j]=ca[i]&&j%4?1:0;w[j]=(j?base[j%4]:3)+cw[i];g[j]=0}
  if(R()<.35){const i=[13,14,15][Math.floor(R()*3)];m[i]=m[i]?0:2;w[i]+=.3}
  const cand=[];for(let j=1;j<16;j++)if(m[j]!==m[(j+1)%16])cand.push(j);for(let k=0,ns=1+(R()<.4?1:0);k<ns&&cand.length;k++){let b=0,bv=-1;cand.forEach((j,i)=>{const v=R()+(j>=13?.9:j===6||j===7?.5:0);if(v>bv){bv=v;b=i}});const j=cand.splice(b,1)[0];g[j]=1;w[j]+=.5;if(j<15)w[j+1]+=.5}
  for(let j=16;j<SQN;j++){w[j]=w[j-16]-(j===16?1:0);m[j]=m[j-16];a[j]=a[j-16];g[j]=g[j-16]}
  for(const j of [28,29,30,31])if(R()<.6){m[j]=pal[Math.floor(R()*pal.length)]*(R()<.65?1:0);w[j]+=.3*R();a[j]=j%4&&R()<.4?1:0}
  return{w,m,a,g}}
/* the line as it is played: the ring's steps, hits and turn put on it */
function sqNow(){const[n,k,r]=DR[5],S=sqMake(bSd),ord=[...Array(n).keys()].sort((x,y)=>S.w[y]-S.w[x]||x-y).slice(0,Math.min(k,n)),e=new Array(n).fill(0),m=e.slice(),a=e.slice(),g=e.slice();for(const j of ord)e[(j+r)%n]=1;for(let j=0;j<n;j++){const i=(j+r)%n;m[i]=S.m[j];a[i]=S.a[j];g[i]=S.g[j]}
  for(let j=0;j<n;j++)if(g[j]&&!(e[j]&&e[(j+1)%n]))g[j]=0;return{e,m,a,g,pv:BPV[bPv]}}
/* the dub line's rules. Two bars. The first note is on the one, low and long. After it a few more, on the steps that lean away from the beat; hardly ever where a half-time snare is, on the third beat. w is how much a step wants a note, and the fader takes that many.
   No octaves. Most notes are the root; the others are the near neighbour above it or the fifth brought below it. Some slide in from the note before.
   l is how long a note would last; it is cut off by the next, and often a step before it, so there is silence in the line. r is its wobble: a long note has 2, 3, 4 or 6 a beat and never the same as the last; a short one has a single wobble for its whole length */
function dbMake(sd){let z=(sd*2654435761)>>>0||1;const R=()=>{z^=z<<13;z>>>=0;z^=z>>>17;z^=z<<5;z>>>=0;return z/4294967296};R();R();R();
  const B=[.9,.05,.25,.6,.1,.15,.75,.3,.02,.1,.7,.45,.1,.15,.65,.3],w=[],m=[],l=[],r=[],s=[],c=[],pk=a=>a[Math.floor(R()*a.length)];
  for(let j=0;j<SQN;j++){const p=j%16,x=R();w[j]=j?B[p]+.5*R():3;m[j]=!j||x<.6?0:x<.82?3:4;l[j]=!p?pk([6,6,8,10]):pk([2,3,3,4,4,6]);r[j]=pk([2,2,3,3,4,4,6]);s[j]=j&&R()<.35?1:0;c[j]=R()<.55?1:0}return{w,m,l,r,s,c}}
function dbNow(){const[n,k,t]=DR[5],S=dbMake(bSd),ord=[...Array(n).keys()].sort((x,y)=>S.w[y]-S.w[x]||x-y).slice(0,Math.min(k,n)).sort((x,y)=>x-y),z=()=>new Array(n).fill(0),e=z(),m=z(),a=z(),l=z(),r=z(),s=z();let was=0;
  ord.forEach((j,i)=>{const nx=i+1<ord.length?ord[i+1]:ord[0]+n,gap=nx-j,len=Math.max(1,Math.min(S.l[j],gap>2&&S.c[j]?gap-1:gap)),q=(j+t)%n;let v=len<4?4/len:S.r[j];if(v===was&&len>=4)v=v===3?4:3;was=v;e[q]=1;m[q]=S.m[j];l[q]=len;r[q]=v;s[q]=S.s[j]});return{e,m,a,g:z(),pv:0,l,r,s}}
const blNow=()=>bLine===2?dbNow():sqNow();
/* the notes of the sequence and the dub line: the root, the fifth, the octave, the neighbour, the fifth below. The fifth is the square's own, or the nearest it has; the neighbour is the next note it has, if that is close */
const bNotes=()=>{const b=bassNotes();if(!bLine)return b;const r=b[0];let v=null;for(const x of b){const q=x/r;if(q>1.3&&q<1.7&&(v==null||Math.abs(Math.log2(q/1.5))<Math.abs(Math.log2(v/1.5))))v=q}if(v==null)v=equal?Math.pow(2,7/12):1.5;const n=b.length>1&&b[1]/r>1.04&&b[1]/r<1.36?b[1]/r:v;return[r,r*v,2*r,r*n,r*v/2].map(x=>+x.toFixed(2))};
function sqNew(){SQH.push(bSd);if(SQH.length>24)SQH.shift();bSd=1+Math.floor(Math.random()*1e9);rngKey='';paintOut();touch()}
function sqBack(){if(SQH.length)bSd=SQH.pop();rngKey='';paintOut();touch()}
const blNew=()=>bLine?sqNew():bgNew(),blBack=()=>bLine?sqBack():bgBack();
/* the bass's Turn strip: a block for each step struck, as tall as its note is high, dark for an accent, and joined to the next where it slides. On the dub line a block is as long as its note and has its wobbles drawn in it */
function sqDraw(g,G,live,pos,run){const Q=blNow(),n=Q.e.length,cw=G.sw/n,H=[14,16,24,20,9],bot=G.yt+FDS-3;for(let j=0;j<n;j++){const x=G.sx+j*cw;if(j%4===0&&j){g.fillStyle=C.rule;g.fillRect(Math.round(x)-.5,G.yt+1,1,FDS-2)}
    if(!Q.e[j]){if(!Q.l){g.fillStyle=C.rule;g.fillRect(x+cw/2-1,G.yt+FDS/2-1,2,2)}}else if(!Q.l){const h=H[Q.m[j]];g.globalAlpha=(live?1:.4)*(Q.a[j]?1:.5);g.fillStyle=run&&live&&j===pos?C.free:C.ink;g.fillRect(x+1,bot-h,Math.max(2,(Q.g[j]?cw:cw*.72)-1),h);g.globalAlpha=1}}
  if(Q.l)for(let j=0;j<n;j++)if(Q.e[j]){const on=run&&live&&((pos-j+n)%n)<Q.l[j],h=H[Q.m[j]]+2,T=BRT[bRt]<0?4/Q.l[j]:BRT[bRt]||Q.r[j];g.globalAlpha=live?1:.4;g.fillStyle=on?C.free:C.ink;for(let x=0;x<Q.l[j]*cw-1.5;x++){const y=h*(1-(bSnd&&bVo!==2&&!CL[5].sn?bDp*.8:0)*(.5+.5*Math.cos(6.2832*x/cw/4*T))),X=G.sx+((j*cw+x)%G.sw);g.fillRect(X,bot-y,1.2,y)}g.globalAlpha=1}
  if(run){g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(G.sx+pos*cw+.75,G.yt+1.75,Math.max(2,cw-1.5),FDS-3.5)}}
function bCtl(){const sn=!!CL[5].sn;$('bround').hidden=sn;$('bwob').hidden=sn||bSnd!==1;if(bLine===2&&bSnd===1)$('bround').hidden=true;$('b-dp').value=Math.round(bDp*1000);setT($('b-dp-o'),bDp<.005?'none':Math.round(bDp*100)+'%');$('bpvrow').hidden=bLine!==1;{const lg=bVo===2,h=(id,up)=>{const e=$(id);if(e)(up?e.parentElement:e).hidden=lg},l=document.querySelector('label[for="b-dp"]');h('brt-l',1);h('be-k',1);h('be-n',1);h('be-pic',0);if(l)setT(l,lg?'Hit':'Wobble')}$('bl-back').disabled=!(bLine?SQH:BCH).length}
function bInit(){$('bl-new').addEventListener('click',blNew);$('bl-back').addEventListener('click',blBack);$('b-dp').addEventListener('input',ev=>{bDp=+ev.target.value/1000;paintOut();touch()});$('try-motor').addEventListener('click',motorTry);$('try-dub').addEventListener('click',dubTry)}
/* Motor: the sequence in the middle of a plain kit, with the tones left as they are above it. Kick on the beats, shaker on the offbeats, snare on two and four, no skin and no wood, and the drummer not leaning. A new scene where there is room */
function motorTry(){if(PL.length<4){PL[plI]=plTake();PL.splice(plI+1,0,plTake());plI++}const q=plTake();Object.assign(q,{bLine:1,bSnd:1,bRt:6,bHold:0,bPv:2,bOct:1,BRG:[BRG[0].slice(),[16,11,0],BRG[2].slice()],DR:[[16,4,0],[16,0,0],[16,4,2],[16,0,0],[16,2,4],[16,11,0]],kOn:true,kLvl:.65,dLvl:.6,bLvl:.65,mListen:0,r3Swing:.5});q.CL=clCopy(CL);q.CL[5].sn=0;
  plWant=-1;plPut(q);rev=true;$('rev').checked=true;if(ctx)wet.gain.setTargetAtTime(.6,ctx.currentTime,.15);paintPlaces();paintCtl();paintOut();touch()}
/* Dub: half time. The kick on the one and twice more in two bars, the snare on the third beat, a few hats, a little swing, and the dub line under it on the wobble. The tones stay as they are. A new scene where there is room */
function dubTry(){if(PL.length<4){PL[plI]=plTake();PL.splice(plI+1,0,plTake());plI++}const q=plTake();Object.assign(q,{bLine:2,bSnd:1,bRt:5,bDp:.75,bOct:1,BRG:[BRG[0].slice(),BRG[1].slice(),[32,5,0]],DR:[[32,3,0],[16,0,0],[32,7,2],[16,0,0],[16,1,8],[32,5,0]],kOn:true,kKind:0,kitKick:0,kLvl:.65,dLvl:.6,bLvl:.7,mListen:.2,r3Swing:.57});q.CL=clCopy(CL);q.CL[5].sn=0;
  plWant=-1;plPut(q);rev=true;$('rev').checked=true;if(ctx)wet.gain.setTargetAtTime(.6,ctx.currentTime,.15);paintPlaces();paintCtl();paintOut();touch()}
