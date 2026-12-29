# Drift ring: Drift fuzz (the square, tones, guitars, kick) with the caught bar replaced by drums on a giant Euclidean ring with three nested epicycles, and a knocking kick. Built from the Drift fuzz page.
import re
src='/home/claude/drift-fuzz/index.html'; p='/home/claude/drift-strike/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
# ---------------- the engine ----------------
i=s.index('/*PADS<*/')+len('/*PADS<*/'); j=s.index('/*>PADS*/'); s=s[:i]+'\n'+open('/home/claude/scripts/ring.js',encoding='utf-8').read().rstrip()+'\n'+s[j:]
rep("function conduct(now,run){","function conduct(now,run){return;   /* this page has no caught bar; what is left of it below never runs */\n  ")
rep("const texP=()=>({p:{on:playing&&pOn,level:pLvl}});","const texP=()=>({p:ringP()});")
rep("texPost=m=>texNode.port.postMessage(m);engine='audio'}","texPost=m=>texNode.port.postMessage(m);texNode.port.onmessage=e=>ringMsg(e.data);engine='audio'}")
rep("texPost=m=>h.set(m);engine='page'}","texPost=m=>h.set(m);ringPoll=()=>{if(h.out.length){const o=h.out;h.out=[];ringMsg(o)}};engine='page'}")
rep("strPost=m=>h.set(m)}\n  strKey='';","strPost=m=>h.set(m)}\n  strKey='';rKey='';")
rep("strTick(!!run);","strTick(!!run);ringTick();")
rep("function draw(){","function draw(){ringDraw();")
# ---------------- the page's side of the ring ----------------
rep("function build(){",
r"""/* ---------- the ring: drums on a giant Euclidean ring with three smaller rings nested in it ---------- */
let rOn=true,rMode=0,rLvl=.7,rEject=.4,rPull=.65,rSwing=.58,rHold=false,rSel=1,rAll=false,rView=0,rTouch=null,rD=1,kKind=1,rKey='',ringPoll=null,rGrit=.3,smpKey='',smpBase=0,smpGen=0,smpTimer=0,RG=[[64,11,0,0],[16,9,2,0],[12,5,0,5],[10,3,0,7]],KR=[16,4,0],PL=[],plI=0,plRoam=0,plSeg=null;
const RNAME=['Skin','Shake','Wood','Snap'],ROAMS=[0,4,8,16,32],rq=()=>rSel===4?KR:RG[rSel],RSTEPS=[[32,48,64,96,128],[3,4,5,6,7,8,9,10,12,14,16,20,24,32]],rList=()=>RSTEPS[rSel?1:0],
  fold40=f=>{while(f<40)f*=2;return f},   /* the Knock is never tuned below 40 Hz, where a base of 60 or 120 would otherwise put it */
  fold=(f,lo)=>{if(!(f>0))return lo;while(f<lo)f*=2;while(f>=2*lo)f/=2;return f},rName=i=>i===4?'Kick':RG[i][3]>10?'Stab':RG[i][3]>8?'Bass':RG[i][3]?'Catch '+RG[i][3]:RNAME[i],rShort=i=>RG[i][3]>10?'Stab':RG[i][3]>8?'Bass':RG[i][3]?'C'+RG[i][3]:RNAME[i];
/* what the engine is told. The skin is tuned to the lowest tone on the square and the wood to the highest, each brought into its own octave */
function ringP(){const fs=dots.map(fOf),lo=fs.length?Math.min(...fs):base,hi=fs.length?Math.max(...fs):base;
  return{on:playing&&rOn,level:2.2*rLvl*rLvl,kick:playing&&kOn&&kKind===1,klev:1.3*kLvl*kLvl,kf:fold40(kf()),mode:rMode,eject:rEject,pull:rPull,swing:rSwing,hold:rHold||!!rTouch,lo:fold(lo,95),hi:fold(hi,720),fs:fs.slice().sort((a,b)=>a-b).map(x=>+x.toFixed(3)),grit:rGrit,sb:smpBase?base/smpBase:1}}
/* a ring that plays one of Drift catch's hits: the page has that page's own maker put the whole of one band's energy into a single hit, tuned to the tones as they stand, cuts the hit out and hands it to the engine.
   It is made again, a moment after things settle, when the tones, the base, Tuned or Spread change */
function smpTick(){const need=[...new Set(RG.map(q=>q[3]).filter(b=>b>0&&b<9))].sort();if(!need.length||!texPost)return;
  const key=need.join(',')+'|'+[aDiv<0?div:aDiv,aHpb<0?kHpb:aHpb,Math.round(Math.log2(base)*6),cSpread.toFixed(3),cTune.toFixed(3),dots.map(d=>valOf(d.c).toFixed(5)+'x'+Math.round(d.vol*8)).join(' ')].join('|');
  if(key===smpKey)return;smpKey=key;clearTimeout(smpTimer);const gen=++smpGen;
  smpTimer=setTimeout(async()=>{const made=base;
    for(const b of need){const pat=new Array(8).fill(0);pat[b-1]=1;const o=spec(pat);o.cond=1;o.drone=0;o.bright=1;const t=await mkTab(o);if(gen!==smpGen||!t||!texPost)return;
      const N=t.L.length,rate=N/o.T,pre=Math.round(.006*rate),len=Math.min(N-pre-1,Math.round(.7*rate))+pre,L=new Float32Array(len),R=new Float32Array(len);let pk=1e-9;
      for(let i=0;i<len;i++){const j=(i-pre+N)%N;L[i]=t.L[j];R[i]=t.R[j];pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]))}for(let i=0;i<len;i++){L[i]/=pk;R[i]/=pk}
      smpBase=made;const m={smp:{b,L,R,rate,pre,len}};if(engine==='audio'&&texNode&&texNode.port)texNode.port.postMessage(m,[L.buffer,R.buffer]);else texPost(m)}
    rKey=''},350)}
/* Places. A place is how the drums, the kick, the guitars, the levels and the notes are set. The page keeps up to four, and each remembers how it was left.
   A touch on a place's number goes there at once. With Roam on, at every fourth bar line the piece may be thrown to another place, and it stays in each for between half and one and a half times as many bars as Roam says, in whole fours.
   While the Tones window's Change is going, that owns the notes and a scene leaves them alone */
const plTake=()=>({RG:RG.map(q=>q.slice()),KR:KR.slice(),kKind,kOn,rOn,rMode,rEject,rPull,rSwing,rGrit,rLvl,fz,gFeed,gMode,gK,gN,gRot,gGain,gBlur,gGlide,gTone,gLvl,tonesLvl,kLvl,noteSet});
function plPut(p){if(!p)return;RG=p.RG.map(q=>q.slice());KR=p.KR.slice();kKind=p.kKind;kOn=p.kOn;rOn=p.rOn;rMode=p.rMode;rEject=p.rEject;rPull=p.rPull;rSwing=p.rSwing;rGrit=p.rGrit;rLvl=p.rLvl;fz=p.fz;gFeed=p.gFeed;gMode=p.gMode;gK=p.gK;gN=p.gN;gRot=p.gRot;gGain=p.gGain;gBlur=p.gBlur;gGlide=p.gGlide;gTone=p.gTone;gLvl=p.gLvl;tonesLvl=p.tonesLvl;kLvl=p.kLvl;
  if(ctx)toneBus.gain.setTargetAtTime(toneGain(),ctx.currentTime,.05);if(!flipOn()&&p.noteSet!==noteSet&&SETS[p.noteSet]){notePrev=noteSet;setNotes(p.noteSet)}ampSet();rKey='';strKey='';$('k-on').checked=kOn;paintCtl();paintOut()}
function plGoto(i){if(i===plI||!PL[i])return;PL[plI]=plTake();plI=i;plPut(PL[i]);touch()}
function plAdd(){if(PL.length>=4)return;PL[plI]=plTake();PL.push(plTake());plI=PL.length-1;paintRing();touch()}
function plDrop(){if(PL.length<2)return;PL.splice(plI,1);plI=Math.min(plI,PL.length-1);plPut(PL[plI]);touch()}
function plTick(){const n=ROAMS[plRoam],run=ctx&&playing&&ctx.state==='running';if(!run||!n||PL.length<2||rTouch){plSeg=null;return}
  /* plSeg is the four-bar line at which the next throw falls. A stay is drawn afresh each time: 4 bars for Roam 4; 4, 8 or 12 for Roam 8; 8 to 24 for 16; 16 to 48 for 32 */
  const seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+.03)*hpNow())/16),lo=Math.max(1,Math.floor(n/8)),hi=Math.max(lo,Math.floor(3*n/8)),stay=()=>lo+Math.floor(Math.random()*(hi-lo+1));
  if(plSeg==null||plSeg-seg>hi){plSeg=seg+stay();return}if(seg<plSeg)return;plSeg=seg+stay();let j=Math.floor(Math.random()*(PL.length-1));if(j>=plI)j++;plGoto(j)}
function paintPlaces(){const box=$('places');if(!PL.length)PL=[plTake()];const want=PL.length+'|'+plI;if(box.dataset.k===want)return;box.dataset.k=want;box.textContent='';
  const mk=(t,lab,fn,on)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-label',lab);if(on!=null)b.setAttribute('aria-pressed',on);b.addEventListener('click',fn);box.appendChild(b)};
  PL.forEach((p,i)=>mk(i?String(i+1):'Scene 1','Scene '+(i+1),()=>{plSeg=null;plGoto(i)},i===plI));if(PL.length<4)mk('+','Keep how everything is set now as a new scene',plAdd);if(PL.length>1)mk('\u00d7','Forget this scene',plDrop)}
function ringTick(){if(ringPoll)ringPoll();plTick();if(!texPost)return;smpTick();const q=ringP(),key=JSON.stringify([q,RG,KR,kKind]);if(key===rKey)return;rKey=key;texPost({rings:RG,krg:KR});texSend();
  if(kickBus)kickBus.gain.setTargetAtTime(kKind===1?0:1,ctx.currentTime,.02)}
function ringMsg(list){for(const m of list)if(m&&m.d!=null)rD=m.d;paintRing()}
function paintRing(){paintPlaces();const q=rq(),snd=rSel<4?q[3]||0:0,kind=snd===0?0:snd<9?1:snd<11?2:3;setT($('rroam'),ROAMS[plRoam]?'Roam '+ROAMS[plRoam]:'Roam off');$('rroam').setAttribute('aria-pressed',!!ROAMS[plRoam]);
  setT($('r-snd-l'),kind===1?'Band':'Notes');{const b=document.querySelector('#rkindc button');if(b&&rSel<4)setT(b,RNAME[rSel])}setT($('r-snd-o'),kind>1?['the lowest tone','walking, one a hit','the whole chord','one tone a hit'][snd-9]:kind?snd+', '+Math.round(Lib.BANDS[q[3]-1]*base)+' to '+Math.round(Lib.BANDS[q[3]]*base)+' Hz':RNAME[rSel]);setT($('r-grit-o'),Math.round(rGrit*100)+'%');setT($('r-tune-o'),Math.round(cTune*100)+'%');setT($('r-spread-o'),String(Math.round(cSpread*100)));
  document.querySelectorAll('#rselc button').forEach((b,i)=>{if(i<4)setT(b,rShort(i))});setT($('r-hits-o'),q[1]+' of '+q[0]);setT($('r-steps-o'),q[0]+(q[0]%16?'':', '+q[0]/16+(q[0]===16?' bar':' bars')));setT($('r-turn-o'),String(q[2]));
  setT($('r-eject-o'),Math.round(rEject*100)+'% a lap');setT($('r-pull-o'),Math.round(rPull*100)+'% in');setT($('r-swing-o'),Math.round(rSwing*100)+'%');setT($('r-lvl-o'),Math.round(rLvl*100)+'%'+(rOn?'':' out'));
  setT($('rstat'),!rOn?'The drums are switched out.':'In '+rName(rD)+(rMode?' \u00b7 alone':rD?' \u00b7 '+(rD+1)+' deep':' \u00b7 the giant ring')+(rHold?' \u00b7 held':''));
  $('rhold').setAttribute('aria-pressed',rHold)}
function ringCtl(){const q=rq(),l=rList(),snd=rSel<4?q[3]||0:0,kind=snd===0?0:snd<9?1:snd<11?2:3,hide=(ids,on)=>{for(const id of ids)for(const e of[$(id),$(id+'-o'),document.querySelector('label[for='+id+']')])if(e)e.hidden=on};
  hide(['r-snd'],rSel===4||kind===0);hide(['r-tune','r-spread'],rSel===4||kind!==1);$('rkindc').hidden=rAll||rSel===4;$('kkind2').hidden=rAll||rSel!==4;for(const id of['rm-l','rmodec','rv-l','rviewc'])$(id).hidden=!rAll;$('rmixA').hidden=rAll;$('rmixB').hidden=!rAll;$('r-snd').value=kind===1?Math.round(1000*(snd-1)/7):kind>1?1000*(snd-(kind===2?9:11)):0;$('r-grit').value=Math.round(rGrit*1000);$('r-tune').value=Math.round(cTune*1000);$('r-spread').value=Math.round((cSpread+1)*500);$('r-hits').value=Math.round(1000*q[1]/q[0]);$('r-steps').value=Math.round(1000*Math.max(0,l.indexOf(q[0]))/(l.length-1));$('r-turn').value=Math.round(1000*q[2]/Math.max(1,q[0]-1));
  $('r-eject').value=Math.round(rEject*1000);$('r-pull').value=Math.round(rPull*1000);$('r-swing').value=Math.round((rSwing-.5)*4000);$('r-lvl').value=Math.round(rLvl*1000)}
/* The picture, and what a finger does on it. The four rings are drawn one inside the other, the giant one outermost, and they turn like records under one needle at the top:
   a hit sounds as its dot comes under the needle. The lit rings are the ones sounding. Lanes draws the same four as rows, the giant one on top, each with its own moving line.
   A finger on a ring strikes that ring's sound at once and brings the rhythm to it, where it stays while the finger is down. Sliding in or out goes from ring to ring.
   Winding round the centre (or, in lanes, sliding along the row) adds hits to the ring or takes them away, one for each step of the ring passed */
const RB=[.84,.64,.44,.24],ringK=()=>ctx&&playing&&ctx.state==='running'?beatPos(ctx.currentTime)*hpNow():0;
function ringAt(ev){const cv=$('ringc'),b=cv.getBoundingClientRect(),x=ev.clientX-b.left,y=ev.clientY-b.top,W=b.width,H=b.height;
  if(rView){const i=Math.floor(5*y/H);return i<0||i>4||x<0||x>W?null:{i,u:x/W}}
  const r=Math.hypot(x-W/2,y-H/2)/(Math.min(W,H)/2-4);if(r>1.06)return null;let i=3;if(r>RB[0])i=4;else for(let k=0;k<3;k++)if(r>RB[k+1]){i=k;break}return{i,u:Math.atan2(y-H/2,x-W/2)/6.283185307}}
function ringGrab(q){rSel=q.i;rAll=false;if(q.i===4){if(texPost)texPost({tap:4})}else{rD=q.i;if(!rOn)rOn=true;if(texPost){texSend();texPost({go:q.i,tap:q.i})}}paintCtl();paintRing()}
function ringDown(ev){const q=ringAt(ev);if(!q)return;try{ev.currentTarget.setPointerCapture(ev.pointerId)}catch(e){}rTouch={id:ev.pointerId,i:q.i,u:q.u,acc:0};ringGrab(q);ev.preventDefault()}
function ringDrag(ev){if(!rTouch||ev.pointerId!==rTouch.id)return;const q=ringAt(ev);if(!q)return;
  if(q.i!==rTouch.i){rTouch.i=q.i;rTouch.u=q.u;rTouch.acc=0;ringGrab(q);return}
  let du=q.u-rTouch.u;if(!rView){if(du>.5)du-=1;if(du<-.5)du+=1}rTouch.u=q.u;rTouch.acc+=du;
  const g=q.i===4?KR:RG[q.i],per=Math.max(1/g[0],rView?.04:1/36),n=Math.trunc(rTouch.acc/per);if(!n)return;rTouch.acc-=n*per;const k=clamp(g[1]+n,0,g[0]);if(k!==g[1]){g[1]=k;if(q.i===4)kKind=1;paintCtl();paintRing();touch()}}
function ringUp(ev){if(rTouch&&ev.pointerId===rTouch.id){rTouch=null;if(texPost)texPost({stay:1});paintRing();touch()}}
function ringDraw(){const cv=$('ringc');if(!cv||!cv.offsetParent)return;const r=cv.getBoundingClientRect(),dp=Math.min(3,window.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dp)),h=Math.max(1,Math.round(r.height*dp));
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}const g=cv.getContext('2d'),W=r.width,H=r.height,TAU=6.283185307;g.setTransform(dp,0,0,dp,0,0);g.globalAlpha=1;g.fillStyle=C.paper||'#fff';g.fillRect(0,0,W,H);
  const K=ringK(),run=K>0;g.font='11px ui-monospace,Menlo,Consolas,monospace';g.textBaseline='middle';
  for(let i=0;i<5;i++){const Q=i===4?KR:RG[i],N=Q[0],k=Math.min(Q[1],N),rot=Q[2],live=i===4?kOn&&kKind===1:rOn&&(rMode?i===rD:i<=rD),here=i<4&&rOn&&i===rD,held=rTouch&&rTouch.i===i&&(here||i===4),pos=frac(4*K/N)*N,tint=held?.34:here?.2:live?.09:0;
    if(rView){const y0=i*H/5,lh=H/5,cw=W/N;
      if(tint){g.globalAlpha=tint;g.fillStyle=C.free;g.fillRect(0,y0+1,W,lh-2);g.globalAlpha=1}g.strokeStyle=live?C.ink:C.rule;g.lineWidth=here?2:1;g.strokeRect(.5,y0+1.5,W-1,lh-3);
      if(N<=32){g.fillStyle=C.rule;for(let j=0;j<N;j++){g.beginPath();g.arc((j+.5)*cw,y0+lh/2,1.2,0,TAU);g.fill()}}
      for(let j=0;j<k;j++){const st=(Math.floor(j*N/k)+rot)%N,on=run&&live&&st===Math.floor(pos);g.fillStyle=on?C.free:live?C.ink:C.dim;g.beginPath();g.arc((st+.5)*cw,y0+lh/2,on?7:j?3.2:4.6,0,TAU);g.fill()}
      if(run){g.strokeStyle=C.ink;g.globalAlpha=live?.9:.3;g.lineWidth=1.5;g.beginPath();g.moveTo(pos*cw,y0+3);g.lineTo(pos*cw,y0+lh-3);g.stroke();g.globalAlpha=1}
      g.textAlign='left';g.fillStyle=live?C.ink:C.dim;g.fillText(rName(i),6,y0+11);continue}
    const cx=W/2,cy=H/2,M=Math.min(W,H)/2-4,ro=i===4?M:RB[i]*M,ri=i===4?RB[0]*M:i<3?RB[i+1]*M:0,rm=i===3?ro*.66:(ro+ri)/2;
    if(tint){g.globalAlpha=tint;g.fillStyle=C.free;g.beginPath();g.arc(cx,cy,ro,0,TAU);if(ri)g.arc(cx,cy,ri,0,TAU,true);g.fill('evenodd');g.globalAlpha=1}
    g.strokeStyle=live?C.ink:C.rule;g.lineWidth=here?2:1;g.beginPath();g.arc(cx,cy,ro-.5,0,TAU);g.stroke();
    /* the ring turns clockwise under the needle: a step still to come sits to the needle's left */
    const ang=st=>-TAU/4-TAU*(((st-pos)%N+N)%N)/N;
    if(N<=32){g.fillStyle=C.rule;for(let j=0;j<N;j++){const a=ang(j);g.beginPath();g.arc(cx+rm*Math.cos(a),cy+rm*Math.sin(a),1.2,0,TAU);g.fill()}}
    for(let j=0;j<k;j++){const st=(Math.floor(j*N/k)+rot)%N,a=ang(st),on=run&&live&&st===Math.floor(pos);g.fillStyle=on?C.free:live?C.ink:C.dim;g.beginPath();g.arc(cx+rm*Math.cos(a),cy+rm*Math.sin(a),on?7:j?3.2:4.6,0,TAU);g.fill()}
    g.textAlign='center';g.lineWidth=4;g.strokeStyle=C.paper||'#fff';g.strokeText(rName(i),cx,i===3?cy:cy+rm);g.fillStyle=live?C.ink:C.dim;g.fillText(rName(i),cx,i===3?cy:cy+rm)}
  if(!rView){const cx=W/2,cy=H/2,M=Math.min(W,H)/2-4;g.strokeStyle=C.ink;g.globalAlpha=.75;g.lineWidth=1.5;g.beginPath();g.moveTo(cx,cy-M-3);g.lineTo(cx,cy-RB[3]*M*.42);g.stroke();g.globalAlpha=1;
    /* what a finger does, in the corners the rings leave free */
    g.fillStyle=C.dim;g.textAlign='left';g.fillText('touch: strike',4,9);g.fillText('and hold',4,22);g.fillText('slide in:',4,H-22);g.fillText('more rings',4,H-9);g.textAlign='right';g.fillText('wind round:',W-4,9);g.fillText('more hits',W-4,22);if(rOn){g.fillText(rName(rD)+(rHold?', held':''),W-4,H-22);g.fillText(rMode?'alone':(rD+1)+' deep',W-4,H-9)}}}
function build(){""")
rep("function paintOut(){paintFuzz();","function paintOut(){paintFuzz();paintRing();"); rep("function paintCtl(){fuzzCtl();","function paintCtl(){fuzzCtl();ringCtl();")
rep("slide('base',x=>{base=baseTo(x);paintList();texSend()});",
r"""slide('r-snd',x=>{if(rSel>3)return;const q=RG[rSel],s0=q[3]||0;if(s0>0&&s0<9)q[3]=1+Math.round(x*7);else if(s0>8)q[3]=(s0<11?9:11)+Math.round(x)});$('rroam').addEventListener('click',()=>{plRoam=(plRoam+1)%ROAMS.length;plSeg=null;paintRing();touch()});slide('r-grit',x=>{rGrit=x});slide('r-tune',x=>{cTune=x});slide('r-spread',x=>{cSpread=2*x-1});
slide('r-hits',x=>{const q=rq();q[1]=Math.round(x*q[0]);if(rSel===4)kKind=1});slide('r-steps',x=>{const q=rq(),l=rList();q[0]=l[Math.round(x*(l.length-1))];q[1]=Math.min(q[1],q[0]);q[2]=Math.min(q[2],q[0]-1);ringCtl()});
slide('r-turn',x=>{const q=rq();q[2]=Math.round(x*(q[0]-1))});slide('r-eject',x=>{rEject=x});slide('r-pull',x=>{rPull=x});slide('r-swing',x=>{rSwing=.5+.25*x});slide('r-lvl',x=>{rLvl=x});
$('rhold').addEventListener('click',()=>{rHold=!rHold;paintRing()});
{const cv=$('ringc');cv.addEventListener('pointerdown',ringDown);cv.addEventListener('pointermove',ringDrag);cv.addEventListener('pointerup',ringUp);cv.addEventListener('pointercancel',ringUp)}
slide('base',x=>{base=baseTo(x);paintList();texSend()});""")
rep("    chips('orgs',HEADS,x=>x[1],","    chips('kkindc',['Thump','Knock'],x=>x,()=>kKind,i=>{kKind=i}),chips('kkind2',['Thump','Knock'],x=>x,()=>kKind,i=>{kKind=i}),chips('rviewc',['Rings','Rows'],x=>x,()=>rView,i=>{rView=i}),\n    chips('rkindc',['Drum','Catch','Bass','Stab'],x=>x,()=>{const v=rSel<4?RG[rSel][3]||0:0;return v===0?0:v<9?1:v<11?2:3},i=>{if(rSel>3)return;const q=RG[rSel],v=q[3]||0,k=v===0?0:v<9?1:v<11?2:3;if(i!==k)q[3]=[0,5,9,11][i]}),chips('rmodec',['Off','Nested','Alone'],x=>x,()=>rOn?rMode+1:0,i=>{if(i)rMode=i-1;rOn=!!i}),chips('rselc',RNAME.concat(['Kick','All']),x=>x,()=>rAll?5:rSel,i=>{if(i===5)rAll=true;else{rAll=false;rSel=i}}),\n    chips('orgs',HEADS,x=>x[1],")
rep('gTone=.6,gLvl=.55,','gTone=.6,gLvl=.45,')
# ---------------- saved state ----------------
rep("const KEY='driftfuzz.v1';","const KEY='driftstrike.v1';")
rep("const snap=()=>({v:3,win:winOpen,hints,tonesLvl,","const snap=()=>({v:3,win:winOpen,hints,tonesLvl,rOn,rMode,rLvl,rEject,rPull,rSwing,rSel,RG,kKind,rGrit,rView,KR,plRoam,plI,PL:(PL.length?(PL[plI]=plTake(),PL):PL),")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcatch.v1')","  if(!s){try{const x=JSON.parse(localStorage.getItem('driftring.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from Drift ring as it was left, where that page shares this site; failing that, from Drift fuzz */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftfuzz.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcatch.v1')")
rep("    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);",
"    rOn=s.rOn!==false;rMode=s.rMode===1?1:0;rLvl=num('rLvl',0,1,rLvl);rEject=num('rEject',0,1,rEject);rPull=num('rPull',0,1,rPull);rSwing=num('rSwing',.5,.75,rSwing);rSel=idx('rSel',[0,1,2,3,4],rSel);plRoam=idx('plRoam',ROAMS,plRoam);if(Array.isArray(s.KR)&&s.KR.length===3&&s.KR.every(Number.isFinite)&&RSTEPS[1].includes(s.KR[0]))KR=[s.KR[0],clamp(Math.round(s.KR[1]),0,s.KR[0]),clamp(Math.round(s.KR[2]),0,s.KR[0]-1)];\n    if(Array.isArray(s.PL)&&s.PL.length&&s.PL.length<=4&&s.PL.every(p=>p&&Array.isArray(p.RG)&&p.RG.length===4&&p.RG.every(q=>Array.isArray(q)&&q.length===4)&&Array.isArray(p.KR)&&p.KR.length===3)){PL=s.PL;plI=clamp(Math.round(num('plI',0,3,0)),0,PL.length-1)}kKind=s.kKind===0?0:1;rGrit=num('rGrit',0,1,rGrit);rView=s.rView===1?1:0;\n"
"    if(Array.isArray(s.RG)&&s.RG.length===4&&s.RG.every(q=>Array.isArray(q)&&q.length>=3&&q.every(Number.isFinite)))RG=s.RG.map((q,i)=>{const l=RSTEPS[i?1:0],N=l.includes(q[0])?q[0]:RG[i][0];return[N,clamp(Math.round(q[1]),0,N),clamp(Math.round(q[2]),0,N-1),q.length>3?clamp(Math.round(q[3]),0,12):RG[i][3]]});\n"
"    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);")
rep("return'drift-fuzz-take-'","return'drift-strike-take-'"); rep("indexedDB.open('drift-fuzz-takes',1)","indexedDB.open('drift-strike-takes',1)"); rep("title:'Drift fuzz take '","title:'Drift strike take '")
# ================= markup =================
rep('<h1>Drift fuzz</h1>','<h1>Drift strike</h1>')
rep('aria-controls="w-pads">Catch</button>','aria-controls="w-pads">Ring</button>')
rep('<div class="pm"><p id="cstat"></p>','<div class="pm"><p id="rstat" aria-live="polite"></p><span class="cbtn" id="places" role="group" aria-label="Scenes"></span><span class="cbtn"><button type="button" id="rroam" aria-pressed="false">Roam off</button><button type="button" id="rhold" aria-pressed="false">Hold</button></span></div>\n<canvas id="ringc" tabindex="0" role="button" aria-label="The four rings of the drums, the giant one outermost. Touch a ring to strike its sound and bring the rhythm to it; it stays while the finger is down. Slide in or out to another ring. Wind round the centre for more hits on the ring, or back for fewer."></canvas>\n<div class="pm" id="oldpm"><p id="cstat"></p>')
rep('<label for="p-lvl">Bar</label>','<label for="r-lvl">Drums</label><input id="r-lvl" type="range" min="0" max="1000" step="1"><output id="r-lvl-o" for="r-lvl"></output>\n  <label for="p-lvl">Bar</label>')
rep('<div><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label></div>','<div class="krow"><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label><span class="chips" id="kkindc" role="group" aria-label="The kick\'s sound"></span></div><p class="dim hint">Thump is the long, soft, low one. Knock is short, round and dry, with a quick fall in pitch at its front, and every second one a little softer.</p>')
win='''<section class="win" id="w-pads" hidden aria-label="Ring">
<div class="win-h"><span>Ring</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">Four rings of steps turn together, sixteen steps to a bar: a giant one, and three smaller ones nested in it, each carried round on the hand of the one outside it. Each holds a Euclidean rhythm, its hits spread as evenly round it as its steps allow, and each has its own instrument: a low skin, a shaker, a block of wood, a snap. The rhythm is at some depth in the nest. It stays a lap at least, then may be thrown a ring further in or back out.</p>
<p class="dim hint">The picture under the square shows the four rings turning under a needle; a hit sounds as its dot comes under it, and the lit rings are the ones sounding. Touch a ring: its sound is struck at once and the rhythm comes to it, and stays while your finger is down and for two bars after. Slide in or out for more rings or fewer. Wind round the centre for more hits on the ring under your finger, or back for fewer. Lanes shows the same as four rows.</p>
<div class="gz">
  <div class="chips" id="rselc" role="group" aria-label="Which ring the sliders set, or all of them" style="grid-column:1/3"></div>
  <div class="chips" id="rkindc" role="group" aria-label="What this ring plays" style="grid-column:1/3"></div>
  <div class="chips" id="kkind2" role="group" aria-label="The kick's sound" style="grid-column:1/3" hidden></div>
  <span id="rm-l" hidden>Drums</span><div class="chips" id="rmodec" role="group" aria-labelledby="rm-l" hidden></div>
  <span id="rv-l" hidden>Picture</span><div class="chips" id="rviewc" role="group" aria-labelledby="rv-l" hidden></div>
</div>
<p class="dim hint">The first row chooses what the rest of this window sets: one ring, the kick, or All for what the rings share. The second row is what the chosen ring plays. Its own drum. Catch: one of Drift catch's hits, a burst of noise in one of eight bands that rings on at the pitches of your tones. Bass: your lowest tone, brought down by whole octaves until it lies between 55 and 110 Hz, under the tones where there is room, or walking up through your tones and back. Stab: your tones struck as one bell-like chord that fades, or one tone a hit, lifted by whole octaves until the lowest lies between 220 and 440 Hz, so it sits in the middle whatever the base. The tones on the square go on sounding under all of it.</p>
<div class="mix" id="rmixA" role="group" aria-label="The chosen ring">
  <label for="r-snd" id="r-snd-l">Band</label><input id="r-snd" type="range" min="0" max="1000" step="1"><output id="r-snd-o" for="r-snd"></output>
  <label for="r-tune">Tuned</label><input id="r-tune" type="range" min="0" max="1000" step="1"><output id="r-tune-o" for="r-tune"></output>
  <label for="r-spread">Spread</label><input id="r-spread" type="range" min="0" max="1000" step="1"><output id="r-spread-o" for="r-spread"></output>
  <label for="r-hits">Hits</label><input id="r-hits" type="range" min="0" max="1000" step="1"><output id="r-hits-o" for="r-hits"></output>
  <label for="r-steps">Steps</label><input id="r-steps" type="range" min="0" max="1000" step="1"><output id="r-steps-o" for="r-steps"></output>
  <label for="r-turn">Turn</label><input id="r-turn" type="range" min="0" max="1000" step="1"><output id="r-turn-o" for="r-turn"></output>
</div>
<p class="dim hint">Band is which of the eight bands a Catch hit is in, low to high, and Tuned and Spread shape it as they did on Drift catch. Notes is whether a Bass or a Stab stays put or walks through your tones. Hits, Steps and Turn are how many hits, spread over how many steps, turned how far round. For the Knock kick, four of sixteen is four on the floor, two of sixteen is half time, three of eight is the three-against-two of a great deal of dance music, none is no kick.</p>
<div class="mix" id="rmixB" role="group" aria-label="All the rings" hidden>
  <label for="r-eject">Eject</label><input id="r-eject" type="range" min="0" max="1000" step="1"><output id="r-eject-o" for="r-eject"></output>
  <label for="r-pull">Pull</label><input id="r-pull" type="range" min="0" max="1000" step="1"><output id="r-pull-o" for="r-pull"></output>
  <label for="r-swing">Swing</label><input id="r-swing" type="range" min="0" max="1000" step="1"><output id="r-swing-o" for="r-swing"></output>
  <label for="r-grit">Grit</label><input id="r-grit" type="range" min="0" max="1000" step="1"><output id="r-grit-o" for="r-grit"></output>
</div>
<p class="dim hint">Drums: Nested sounds every ring from the giant one in to the one the rhythm is in, so deeper is fuller; Alone sounds only the ring it is in. Eject is the chance, each lap, that the rhythm is thrown out of the ring it is in; a ring longer than two bars is asked every two bars. Pull is how often that throw goes further in, not back out. Swing plays every second step late: 50% is straight, 66% a triplet feel. Grit is the old sampler from Drift screw, on the drums and the Knock kick together. Picture draws the rings as rings or as rows.</p>
<p class="dim hint">Scenes are under the square. A scene is everything as it is set now: the rings, the kick, the guitars, the levels and the notes. + keeps the present setting as a new scene, a number switches to that scene at once, and each scene remembers how you left it. Roam, beside them, has the page switch scenes by itself at the bar line, staying in each for between half and one and a half times as many bars as it says. While Change in the Tones window is going back and forth between two sets of notes, scenes leave the notes alone.</p>
</section>
<section class="win" id="w-oldcatch" hidden aria-hidden="true">'''
rep('<section class="win" id="w-pads" hidden aria-label="Catch">',win)
m=re.search(r'#catch\{[^}]*\}',s); assert m
i=s.index('</style>'); s=s[:i]+m.group(0).replace('#catch','#ringc')+'\n#ringc{margin-top:4px;touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none}\n#catch,#oldpm,#p-lvl,#p-lvl-o,label[for=p-lvl]{display:none!important}\n#rstat{position:absolute;left:-9999px}\n#places button{min-width:30px;padding:4px 6px}\n#rroam,#rhold{padding:4px 7px}\n.gz [hidden]{display:none!important}\n.mix [hidden]{display:none!important}\n#rselc button{padding:3px 7px}\n.krow{display:flex;align-items:center;gap:6px}.krow .chips{margin:0}.krow .chk{margin-right:8px}\n#w-pads{padding-bottom:10px}#w-pads .mix{margin-top:6px}.mix[hidden]{display:none!important}#w-pads .mix input{height:29px}\n@media (max-height:680px){#w-pads .mix input{height:24px}#w-pads{padding-bottom:6px}}\n'+s[i:]
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift strike is a touch instrument for a phone: drone tones on a grid of pitch ratios, two simulated shoegaze guitars, and drums on rings of Euclidean rhythm, a giant one with three nested in it and one for the kick. '
     'A ring can also strike the tones, as a bass or as a bell-like stab. Up to four places, each a whole setting of drums, kick, guitars and notes, with the piece thrown between them by chance at the bar line. '
     'Grit, swing, just intonation, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift strike</title>',s,count=1)
import os; os.makedirs('/home/claude/drift-strike',exist_ok=True)
# a first visit starts at a base of 120, with the beat and the kick's octave set so the tempo and the kick's pitch stay about where they were at 220
rep("let vol=.65,base=220,div=1,","let vol=.65,base=120,div=0,"); rep("let kOn=true,kLvl=.7,kOct=2,kHpb=1","let kOn=true,kLvl=.7,kOct=1,kHpb=1")
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
