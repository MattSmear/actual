/* ---------- the bass: its line and its sound ----------
   bLine: 0 by rule, as before; 1 a sequence. Each keeps a ring of its own in BRG, and the bass's fader, Steps and Turn work whichever is chosen.
   bSnd: 0 round, the bass as it was; 1 rubber (rubber.js). bPl, bBt and bWv are the rubber's pluck, bite and wave.
   The sequence is drawn from one number, bSd, by the rules below, and nothing in it is written out by hand. bPv: every so many bars its second half comes a sixteenth early */
const BPV=[0,2,4,8],SQN=32;
let bLine=1,bSnd=1,bPl=.4,bBt=.6,bWv=0,bPv=2,bSd=12,BRG=[[16,4,0],[16,11,0]],SQH=[];DR[5]=BRG[1].slice();
const bState=()=>({bLine,bSnd,bPl:+bPl.toFixed(3),bBt:+bBt.toFixed(3),bWv,bPv,bSd,BRG:BRG.map(q=>q.slice())}),
  /* q is a save or a scene, its DR already taken. One from before the sequence is as it was; the page as it was last left takes the sequence up (now) */
  bPut=(q,now)=>{const n=(v,c)=>typeof v==='number'&&v>=0&&v<=1?v:c,ok=g=>Array.isArray(g)&&g.length===2&&g.every(r=>drOk([r,r,r,r,r]));if(ok(q.BRG))BRG=q.BRG.map(r=>r.slice(0,3));
    if(q.bLine===0||q.bLine===1){bLine=q.bLine;bSnd=q.bSnd===0?0:1}else if(now){BRG[0]=DR[5].slice();bLine=1;bSnd=1;DR[5]=[16,DR[5][1]?11:0,0];if(Math.abs(CL[5].ct-.5)<.001)CL[5].ct=.66}else{bLine=0;bSnd=0}
    bPl=n(q.bPl,bPl);bBt=n(q.bBt,bBt);bWv=q.bWv===1?1:q.bWv===0?0:bWv;if(BPV[q.bPv]!==undefined)bPv=q.bPv;if(Number.isInteger(q.bSd)&&q.bSd>0)bSd=q.bSd},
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
/* the notes. The rubber sits an octave up from the round one when that is under 80 Hz: root from 80 to 160, octave above it. The fifth is the square's own, or the nearest it has; the neighbour is the next note it has, if that is close */
const bReg=()=>{if(!bSnd||CL[5].sn)return 1;return bassNotes()[0]/BOCT[bOct]<80?2:1},
  bNotes=()=>{const b=bassNotes(),u=bReg(),o=x=>+(x*u).toFixed(2);if(!bLine)return b.map(o);const r=b[0];let v=null;for(const x of b){const q=x/r;if(q>1.3&&q<1.7&&(v==null||Math.abs(Math.log2(q/1.5))<Math.abs(Math.log2(v/1.5))))v=q}if(v==null)v=equal?Math.pow(2,7/12):1.5;const n=b.length>1&&b[1]/r>1.04&&b[1]/r<1.36?b[1]/r:v;return[r,r*v,2*r,r*n].map(o)};
function sqNew(){SQH.push(bSd);if(SQH.length>24)SQH.shift();bSd=1+Math.floor(Math.random()*1e9);rngKey='';paintOut();touch()}
function sqBack(){if(SQH.length)bSd=SQH.pop();rngKey='';paintOut();touch()}
const blNew=()=>bLine?sqNew():bgNew(),blBack=()=>bLine?sqBack():bgBack();
/* the bass's Turn strip: a block for each step struck, as tall as its note is high, dark for an accent, and joined to the next where it slides */
function sqDraw(g,G,live,pos,run){const Q=sqNow(),n=Q.e.length,cw=G.sw/n,H=[9,16,24,13],bot=G.yt+FDS-3;for(let j=0;j<n;j++){const x=G.sx+j*cw;if(j%4===0&&j){g.fillStyle=C.rule;g.fillRect(Math.round(x)-.5,G.yt+1,1,FDS-2)}
    if(Q.e[j]){const h=H[Q.m[j]];g.globalAlpha=(live?1:.4)*(Q.a[j]?1:.5);g.fillStyle=run&&live&&j===pos?C.free:C.ink;g.fillRect(x+1,bot-h,Math.max(2,(Q.g[j]?cw:cw*.72)-1),h);g.globalAlpha=1}else{g.fillStyle=C.rule;g.fillRect(x+cw/2-1,G.yt+FDS/2-1,2,2)}}
  if(run){g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(G.sx+pos*cw+.75,G.yt+1.75,Math.max(2,cw-1.5),FDS-3.5)}}
function bCtl(){const rb=bSnd===1&&!CL[5].sn;$('bround').hidden=bSnd!==0||!!CL[5].sn;$('brub').hidden=!rb;$('b-pl').value=Math.round(bPl*1000);$('b-bt').value=Math.round(bBt*1000);setT($('b-pl-o'),bPl<.2?'tight':bPl<.6?'plucked':'longer');setT($('b-bt-o'),Math.round(bBt*100)+'%');$('bpvrow').hidden=!bLine;$('bl-back').disabled=!(bLine?SQH:BCH).length}
function bInit(){$('bl-new').addEventListener('click',blNew);$('bl-back').addEventListener('click',blBack);for(const[id,f]of [['b-pl',x=>{bPl=x}],['b-bt',x=>{bBt=x}]])$(id).addEventListener('input',ev=>{f(+ev.target.value/1000);paintOut();touch()});$('try-motor').addEventListener('click',motorTry)}
/* Motor: the sequence in the middle of a plain kit, with the tones left as they are above it. Kick on the beats, shaker on the offbeats, snare on two and four, no skin and no wood, and the drummer not leaning. A new scene where there is room */
function motorTry(){if(PL.length<4){PL[plI]=plTake();PL.splice(plI+1,0,plTake());plI++}const q=plTake();Object.assign(q,{bLine:1,bSnd:1,bPl:.4,bBt:.6,bWv:0,bPv:2,bOct:1,BRG:[BRG[0].slice(),[16,11,0]],DR:[[16,4,0],[16,0,0],[16,4,2],[16,0,0],[16,2,4],[16,11,0]],kOn:true,kLvl:.65,dLvl:.6,bLvl:.65,mListen:0,r3Swing:.5});q.CL=clCopy(CL);q.CL[5].sn=0;
  plWant=-1;plPut(q);rev=true;$('rev').checked=true;if(ctx)wet.gain.setTargetAtTime(.6,ctx.currentTime,.15);paintPlaces();paintCtl();paintOut();touch()}
