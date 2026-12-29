# Drift bliss strike: Drift bliss (the square, tones, guitars, breaks that read one loaded loop) with three rings beside the breaks, for a kick, a bass and a stab, and with scenes.
# Built from the Drift bliss page, which is left as it is.
import re, os
src='/home/claude/drift-bliss/index.html'; p='/home/claude/drift-bliss-strike/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
for name in ['R3','kKind','bLvl','sLvl','sOct','sLen','r3Swing','r3Sel','r3All','r3Touch','rngNode','rngPost','rngKey','rngBus','stabBus','plRoam','plSeg','plTake','paintPlaces','class Rings','lGrav','lSnip','SNIPS','signPaint','lFade','lDuck','lStag']:
    assert not re.search(r'(?<![\w$.])'+re.escape(name)+r'(?![\w$])',s),name
# ---------------- the engine ----------------
# the breaks' engine is Drift canon's with the bounce and the sign added; with Gravity at nothing and no sign it gives sample for sample what the old one gave
i=s.index('/*PADS<*/')+len('/*PADS<*/'); j=s.index('/*>PADS*/'); s=s[:i]+'\n'+open('/home/claude/scripts/canonb.js',encoding='utf-8').read().rstrip()+'\n'+s[j:]
eng=open('/home/claude/scripts/rings3.js',encoding='utf-8').read().rstrip()
rep("/* the same classes, handed to the audio thread as text */",eng+"\n/* the same classes, handed to the audio thread as text */")
rep(r"""this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate);return true}});";""",
    r"""this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate);return true}});"+Rings.toString()+"\nregisterProcessor('rings',class extends AudioWorkletProcessor{constructor(){super();this.h=new Rings(sampleRate);this.port.onmessage=e=>this.h.set(e.data)}process(i,o){const c=o[0];if(c&&c.length>3)this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate,c[2],c[3]);return true}});";""")
rep("if(strPost)strPost(m);irSet(fbCur*hp)}","if(strPost)strPost(m);if(rngPost)rngPost(m);irSet(fbCur*hp)}")
rep("{const xs=ctx.createGain();xs.gain.value=.35;texBus.connect(xs);xs.connect(conv)}",
    "{const xs=ctx.createGain();xs.gain.value=.35;texBus.connect(xs);xs.connect(conv)}\n"
    "  /* the three rings: kick and bass on one bus with a little of the room, the stab on another with more of it */\n"
    "  rngBus=ctx.createGain();rngBus.gain.value=1;rngBus.connect(master);{const xs=ctx.createGain();xs.gain.value=.2;rngBus.connect(xs);xs.connect(conv)}\n"
    "  stabBus=ctx.createGain();stabBus.gain.value=1;stabBus.connect(master);{const xs=ctx.createGain();xs.gain.value=.5;stabBus.connect(xs);xs.connect(conv)}")
rep("strPost=m=>h.set(m)}\n  strKey='';",
    "strPost=m=>h.set(m)}\n"
    "  /* the three rings: one more engine, with four channels out, kick and bass on the first pair and the stab on the second */\n"
    "  if(!rngNode){const sp=ctx.createChannelSplitter(4),mA=ctx.createChannelMerger(2),mB=ctx.createChannelMerger(2);sp.connect(mA,0,0);sp.connect(mA,1,1);sp.connect(mB,2,0);sp.connect(mB,3,1);mA.connect(rngBus);mB.connect(stabBus);\n"
    "    if(engine==='audio')try{rngNode=new AudioWorkletNode(ctx,'rings',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[4]});rngNode.connect(sp);rngPost=m=>rngNode.port.postMessage(m)}catch(e){rngNode=null}\n"
    "    if(!rngNode){const h=new Rings(ctx.sampleRate);rngNode=ctx.createScriptProcessor(512,0,4);let t0=-1,done=0;\n"
    "      rngNode.onaudioprocess=e=>{const b=e.outputBuffer;if(t0<0)t0=typeof e.playbackTime==='number'&&e.playbackTime>0?e.playbackTime:ctx.currentTime+.03;h.render(b.getChannelData(0),b.getChannelData(1),b.length,t0+done/ctx.sampleRate,b.getChannelData(2),b.getChannelData(3));done+=b.length};\n"
    "      rngNode.connect(sp);rngPost=m=>h.set(m)}}\n"
    "  strKey='';rngKey='';")
rep("kickBus=ctx.createGain();kickBus.gain.value=1;","kickBus=ctx.createGain();kickBus.gain.value=kKind===1?0:1;   /* the Thump is silent while the Knock has the kick */\n  ")
rep("strTick(!!run);","strTick(!!run);rngTick();")
# a first visit starts at a base of 120, with the beat and the kick's octave set so the tempo and the kick's pitch stay about where they were at 220
rep("let vol=.65,base=220,div=1,","let vol=.65,base=120,div=0,"); rep("let kOn=true,kLvl=.7,kOct=2,kHpb=1","let kOn=true,kLvl=.7,kOct=1,kHpb=1")
rep("drawStrip(run);requestAnimationFrame(draw);","drawStrip(run);rngDraw();requestAnimationFrame(draw);")
# ---------------- the page's side of the rings, and the scenes ----------------
rep("function build(){",
r"""/* ---------- the three rings: kick, bass and stab, each a Euclidean rhythm on its own ring of steps ---------- */
let R3=[[16,4,0,0],[16,3,0,0],[16,2,4,0]],kKind=1,bLvl=.6,sLvl=.6,sOct=2,sLen=.6,r3Swing=.5,r3Sel=1,r3All=false,r3Touch=null,rngNode=null,rngPost=null,rngKey='',rngBus=null,stabBus=null,PL=[],plI=0,plRoam=0,plSeg=null;
/* bounce and sign, for the breaks. lGrav: 0 is no bounce. lSnip: which part of a break's period its snippet takes, 0 for the scripts' own sums. A break's sign is kept on its dot */
/* against the pile: lFade, how fast a drop's repeats grow quiet; lDuck, how far a new drop pushes a break's earlier drops down; lStag, whether each break's drops come in an eighth of a kick after the last break's */
let lGrav=.6,lSnip=0,lFade=.5,lDuck=.6,lStag=1;const SNIPS=[0,1,2,3,4,6,8],gravK=()=>48*Math.pow(1/24,lGrav);
function signPaint(){const box=$('lsignc');if(!box)return;const bs=dots.filter(d=>d.k),key=bs.map(d=>d.id+':'+d.c+':'+d.r+':'+d.sg).join('|')||'none';if(box.dataset.k===key)return;box.dataset.k=key;box.textContent='';
  setT($('lsign-o'),bs.length?'':'no breaks on the square');
  for(const d of bs){const q=ratOf(d.c),b=document.createElement('button'),free=!rowOf(d.r).a[0];b.type='button';b.textContent=q[0]+'/'+q[1]+' '+(d.sg<0?'minus':d.sg>0?'plus':'plain');b.setAttribute('aria-pressed',d.sg!==0);
    b.setAttribute('aria-label','The break on '+q[0]+'/'+q[1]+': '+(d.sg<0?'minus':d.sg>0?'plus':'plain')+(free?'. It is on the bottom row, where it has no period, so its sign does nothing':'')+'. Touch to change');if(free)b.style.opacity=.5;
    b.addEventListener('click',()=>{d.sg=d.sg===0?-1:d.sg<0?1:0;signPaint();voiceSend();touch()});box.appendChild(b)}}
const R3NAME=['Kick','Bass','Stab'],R3STEPS=[3,4,5,6,7,8,9,10,12,14,16,20,24,32,48,64],ROAMS=[0,4,8,16,32],sLenS=()=>.08*Math.pow(18.75,sLen),
  /* the Knock is never tuned below 40 Hz: at a base of 60 or 120 the kick's own pitch can be 30 or 15, which is a pitch for the Thump only */
  kfK=()=>{let f=kf();while(f<40)f*=2;return f},SREG=['as the tones','low','middle','high'];
/* what the engine is told. The bass and the stab take their notes from the tones on the square, lowest first; the breaks are left out */
function rngP(){const fs=dots.filter(d=>!d.k).map(fOf).sort((a,b)=>a-b).map(x=>+x.toFixed(1));
  return{on:!!playing,kick:!!playing&&kOn&&kKind===1,klev:1.3*kLvl*kLvl,kf:kfK(),blev:2.2*bLvl*bLvl,slev:2.2*sLvl*sLvl,swing:r3Swing,fs:fs.length?fs:[+base.toFixed(1)],oct:sOct,len:+sLenS().toFixed(3)}}
/* Scenes. A scene is how the three rings, the kick, the guitars, the loop, the levels and the notes are set. The page keeps up to four, and each remembers how it was left.
   A touch on a scene's button goes there at once. With Roam on, at every fourth bar line the piece may be thrown to another scene, and it stays in each for between half and one and a half times as many bars as Roam says, in whole fours.
   While the Tones window's Change is going, that owns the notes and a scene leaves them alone */
const plTake=()=>({R3:R3.map(q=>q.slice()),kKind,kOn,kLvl,bLvl,sLvl,sOct,sLen,r3Swing,fz,gFeed,gMode,gK,gN,gRot,gGain,gBlur,gGlide,gTone,gLvl,tonesLvl,noteSet,pOn,pLvl,lBpk,lTone,lGrit,lWow,lGrav,lSnip,lFade,lDuck,lStag});
function plPut(q){if(!q)return;const n=(v,cur,lo,hi)=>typeof v==='number'&&isFinite(v)?clamp(v,lo,hi):cur,ix=(v,arr,cur)=>Number.isInteger(v)&&arr[v]!==undefined?v:cur;
  if(Array.isArray(q.R3)&&q.R3.length===3)R3=q.R3.map((r,i)=>{const N=R3STEPS.includes(r[0])?r[0]:R3[i][0];return[N,clamp(Math.round(r[1])||0,0,N),clamp(Math.round(r[2])||0,0,N-1),r[3]?1:0]});
  kKind=q.kKind===0?0:1;kOn=q.kOn!==false;kLvl=n(q.kLvl,kLvl,0,1);bLvl=n(q.bLvl,bLvl,0,1);sLvl=n(q.sLvl,sLvl,0,1);sOct=ix(q.sOct,[0,1,2,3],sOct);sLen=n(q.sLen,sLen,0,1);r3Swing=n(q.r3Swing,r3Swing,.5,.75);
  fz=q.fz!==false;gFeed=ix(q.gFeed,FEEDS,gFeed);gMode=ix(q.gMode,PICKS,gMode);if(GSTEPS.includes(q.gN))gN=q.gN;gK=clamp(Math.round(n(q.gK,gK,0,gN)),0,gN);gRot=clamp(Math.round(n(q.gRot,gRot,0,gN-1)),0,gN-1);
  gGain=n(q.gGain,gGain,0,1);gBlur=n(q.gBlur,gBlur,0,1);gGlide=n(q.gGlide,gGlide,0,1);gTone=n(q.gTone,gTone,0,1);gLvl=n(q.gLvl,gLvl,0,1);tonesLvl=n(q.tonesLvl,tonesLvl,0,1);
  pOn=q.pOn!==false;pLvl=n(q.pLvl,pLvl,0,1);lBpk=ix(q.lBpk,BPKS,lBpk);lTone=n(q.lTone,lTone,0,1);lGrit=n(q.lGrit,lGrit,0,1);lWow=n(q.lWow,lWow,0,1);lGrav=n(q.lGrav,lGrav,0,1);lSnip=ix(q.lSnip,SNIPS,lSnip);lFade=n(q.lFade,lFade,0,1);lDuck=n(q.lDuck,lDuck,0,1);if(q.lStag===0||q.lStag===1)lStag=q.lStag;
  if(ctx)toneBus.gain.setTargetAtTime(toneGain(),ctx.currentTime,.05);if(!flipOn()&&q.noteSet!==noteSet&&SETS[q.noteSet]){notePrev=noteSet;setNotes(q.noteSet)}ampSet();rngKey='';strKey='';texSend();paintCtl();paintOut()}
function plGoto(i){if(i===plI||!PL[i])return;PL[plI]=plTake();plI=i;plPut(PL[i]);touch()}
function plAdd(){if(PL.length>=4)return;PL[plI]=plTake();PL.push(plTake());plI=PL.length-1;rngPaint();touch()}
function plDrop(){if(PL.length<2)return;PL.splice(plI,1);plI=Math.min(plI,PL.length-1);plPut(PL[plI]);touch()}
function plTick(){const n=ROAMS[plRoam],run=ctx&&playing&&ctx.state==='running';if(!run||!n||PL.length<2||r3Touch){plSeg=null;return}
  /* plSeg is the four-bar line at which the next throw falls. A stay is drawn afresh each time: 4 bars for Roam 4; 4, 8 or 12 for Roam 8; 8 to 24 for 16; 16 to 48 for 32 */
  const seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+.03)*hpNow())/16),lo=Math.max(1,Math.floor(n/8)),hi=Math.max(lo,Math.floor(3*n/8)),stay=()=>lo+Math.floor(Math.random()*(hi-lo+1));
  if(plSeg==null||plSeg-seg>hi){plSeg=seg+stay();return}if(seg<plSeg)return;plSeg=seg+stay();let j=Math.floor(Math.random()*(PL.length-1));if(j>=plI)j++;plGoto(j)}
function paintPlaces(){const box=$('places');if(!PL.length)PL=[plTake()];const want=PL.length+'|'+plI;if(box.dataset.k===want)return;box.dataset.k=want;box.textContent='';
  const mk=(t,lab,fn,on)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-label',lab);if(on!=null)b.setAttribute('aria-pressed',on);b.addEventListener('click',fn);box.appendChild(b)};
  PL.forEach((q,i)=>mk(i?String(i+1):'Scene 1','Scene '+(i+1),()=>{plSeg=null;plGoto(i)},i===plI));if(PL.length<4)mk('+','Keep how everything is set now as a new scene',plAdd);if(PL.length>1)mk('\u00d7','Forget this scene',plDrop)}
function rngTick(){plTick();if(!rngPost)return;const q=rngP(),key=JSON.stringify([q,R3]);if(key===rngKey)return;rngKey=key;rngPost({rings:R3,p:q});
  if(kickBus)kickBus.gain.setTargetAtTime(kKind===1?0:1,ctx.currentTime,.02)}
function rngPaint(){paintPlaces();const i=r3Sel,q=R3[i],lv=[kLvl,bLvl,sLvl][i];setT($('rroam'),ROAMS[plRoam]?'Roam '+ROAMS[plRoam]:'Roam off');$('rroam').setAttribute('aria-pressed',!!ROAMS[plRoam]);
  setT($('r3-lvl-o'),Math.round(lv*100)+'%'+(i===0&&!kOn?' out':''));setT($('r3-oct-o'),SREG[sOct]);setT($('r3-len-o'),sLenS().toFixed(2)+' s');
  setT($('r3-hits-o'),i===0&&kKind===0?'steady, each kick':q[1]+' of '+q[0]);setT($('r3-steps-o'),q[0]+(q[0]%16?'':', '+q[0]/16+(q[0]===16?' bar':' bars')));setT($('r3-turn-o'),String(q[2]));setT($('r3-swing-o'),Math.round(r3Swing*100)+'%');
  setT($('b-lvl-o'),Math.round(bLvl*100)+'%');setT($('s-lvl-o'),Math.round(sLvl*100)+'%')}
function rngCtl(){const i=r3Sel,q=R3[i],l=R3STEPS,hide=(ids,on)=>{for(const id of ids)for(const e of[$(id),$(id+'-o'),document.querySelector('label[for='+id+']')])if(e)e.hidden=on};
  $('r3kickc').hidden=r3All||i!==0;$('r3bassc').hidden=r3All||i!==1;$('r3stabc').hidden=r3All||i!==2;$('r3mixA').hidden=r3All;$('r3mixB').hidden=!r3All;hide(['r3-oct','r3-len'],i!==2);
  $('r3-lvl').value=Math.round(1000*[kLvl,bLvl,sLvl][i]);$('r3-oct').value=Math.round(1000*sOct/3);$('r3-len').value=Math.round(1000*sLen);$('r3-hits').value=Math.round(1000*q[1]/q[0]);$('r3-steps').value=Math.round(1000*Math.max(0,l.indexOf(q[0]))/(l.length-1));$('r3-turn').value=Math.round(1000*q[2]/Math.max(1,q[0]-1));
  $('r3-swing').value=Math.round((r3Swing-.5)*4000);$('b-lvl').value=Math.round(bLvl*1000);$('s-lvl').value=Math.round(sLvl*1000)}
/* The picture, and what a finger does on it: three rows under the loop, kick, bass and stab, each with its own line moving through it. A hit sounds as the line reaches its dot.
   A finger on a row strikes that row's sound at once and chooses it for the Rings window. Sliding along the row adds hits or takes them away, one for each step passed */
const R3GUT=40;
function r3Down(ev){const cv=ev.currentTarget,b=cv.getBoundingClientRect(),i=Math.floor(3*(ev.clientY-b.top)/b.height);if(i<0||i>2)return;try{cv.setPointerCapture(ev.pointerId)}catch(e){}
  r3Touch={id:ev.pointerId,i,u:(ev.clientX-b.left)/b.width,acc:0,cv};r3Sel=i;r3All=false;if(rngPost)rngPost({tap:i});paintCtl();ev.preventDefault()}
function r3Drag(ev){if(!r3Touch||ev.pointerId!==r3Touch.id)return;const b=r3Touch.cv.getBoundingClientRect(),u=(ev.clientX-b.left)/b.width;r3Touch.acc+=u-r3Touch.u;r3Touch.u=u;
  const g=R3[r3Touch.i],per=Math.max(1/g[0],.04),n=Math.trunc(r3Touch.acc/per);if(!n)return;r3Touch.acc-=n*per;const k=clamp(g[1]+n,0,g[0]);if(k!==g[1]){g[1]=k;if(r3Touch.i===0)kKind=1;paintCtl();touch()}}
function r3Up(ev){if(r3Touch&&ev.pointerId===r3Touch.id){r3Touch=null;touch()}}
function rngDraw(){rngDrawOn($('r3c'));rngDrawOn($('r3w'))}
function rngDrawOn(cv){if(!cv||!cv.offsetParent)return;const r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dp)),h=Math.max(1,Math.round(r.height*dp));
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}const g=cv.getContext('2d'),W=r.width,H=r.height,TAU=6.283185307,lh=H/3;g.setTransform(dp,0,0,dp,0,0);g.globalAlpha=1;g.fillStyle=C.paper||'#fff';g.fillRect(0,0,W,H);
  const K=ctx&&playing&&ctx.state==='running'?beatPos(ctx.currentTime)*hpNow():0,run=K>0;g.font='11px '+(C.mono||'monospace');g.textBaseline='middle';
  for(let i=0;i<3;i++){const thump=i===0&&kKind===0,Q=thump?[16,4,0]:R3[i],N=Q[0],k=Math.min(Q[1],N),rot=Q[2],live=i===0?kOn:(i===1?bLvl:sLvl)>.005,y0=i*lh,cy=y0+lh/2,cw=(W-R3GUT)/N,pos=frac(4*K/N)*N,held=r3Touch&&r3Touch.i===i,sel=!r3All&&r3Sel===i;
    if(held||sel){g.globalAlpha=held?.3:.1;g.fillStyle=C.free;g.fillRect(0,y0,W,lh);g.globalAlpha=1}
    if(i){g.strokeStyle=C.rule;g.lineWidth=1;g.beginPath();g.moveTo(0,Math.round(y0)+.5);g.lineTo(W,Math.round(y0)+.5);g.stroke()}
    if(N<=32){g.fillStyle=C.rule;for(let j=0;j<N;j++){g.beginPath();g.arc(R3GUT+(j+.5)*cw,cy,1.2,0,TAU);g.fill()}}
    for(let j=0;j<k;j++){const st=(Math.floor(j*N/k)+rot)%N,on=run&&live&&st===Math.floor(pos),x=R3GUT+(st+.5)*cw,rad=on?6.5:j?3.2:4.6;g.beginPath();g.arc(x,cy,rad,0,TAU);
      /* the Thump is steady, a hit on every kick whatever its ring holds: drawn hollow */
      if(thump&&!on){g.fillStyle=C.paper||'#fff';g.fill();g.strokeStyle=live?C.ink:C.dim;g.lineWidth=1.3;g.stroke()}else{g.fillStyle=on?C.free:live?C.ink:C.dim;g.fill()}}
    if(run){const x=R3GUT+pos*cw;g.strokeStyle=C.ink;g.globalAlpha=live?.9:.3;g.lineWidth=1.5;g.beginPath();g.moveTo(x,y0+2);g.lineTo(x,y0+lh-2);g.stroke();g.globalAlpha=1}
    g.textAlign='left';g.fillStyle=live?C.ink:C.dim;g.fillText(R3NAME[i],5,cy+.5)}}
function build(){""")
rep("function paintOut(){paintFuzz();","function paintOut(){paintFuzz();rngPaint();"); rep("function paintCtl(){fuzzCtl();","function paintCtl(){fuzzCtl();rngCtl();")
rep("slide('base',x=>{base=baseTo(x);paintList();texSend()});",
r"""slide('r3-lvl',x=>{if(r3Sel===0)kLvl=x;else if(r3Sel===1)bLvl=x;else sLvl=x;$('k-lvl').value=Math.round(kLvl*1000);$('b-lvl').value=Math.round(bLvl*1000);$('s-lvl').value=Math.round(sLvl*1000)});
slide('b-lvl',x=>{bLvl=x;if(r3Sel===1)$('r3-lvl').value=Math.round(x*1000)});slide('s-lvl',x=>{sLvl=x;if(r3Sel===2)$('r3-lvl').value=Math.round(x*1000)});
slide('r3-oct',x=>{sOct=Math.round(x*3)});slide('r3-len',x=>{sLen=x});slide('r3-swing',x=>{r3Swing=.5+.25*x});
slide('r3-hits',x=>{const q=R3[r3Sel];q[1]=Math.round(x*q[0]);if(r3Sel===0&&kKind!==1){kKind=1;for(const f of paints)f()}});slide('r3-steps',x=>{const q=R3[r3Sel],l=R3STEPS;q[0]=l[Math.round(x*(l.length-1))];q[1]=Math.min(q[1],q[0]);q[2]=Math.min(q[2],q[0]-1);rngCtl()});slide('r3-turn',x=>{const q=R3[r3Sel];q[2]=Math.round(x*(q[0]-1))});
$('rroam').addEventListener('click',()=>{plRoam=(plRoam+1)%ROAMS.length;plSeg=null;rngPaint();touch()});
for(const cv of[$('r3c'),$('r3w')]){cv.addEventListener('pointerdown',r3Down);cv.addEventListener('pointermove',r3Drag);cv.addEventListener('pointerup',r3Up);cv.addEventListener('pointercancel',r3Up)}
slide('base',x=>{base=baseTo(x);paintList();texSend()});""")
rep("slide('k-lvl',x=>{kLvl=x});","slide('k-lvl',x=>{kLvl=x;if(r3Sel===0)$('r3-lvl').value=Math.round(x*1000)});")
rep("    chips('orgs',HEADS,x=>x[1],",
    "    chips('lstagc',['Together','Staggered'],x=>x,()=>lStag,i=>{lStag=i;texSend()}),\n    chips('r3selc',R3NAME.concat(['All']),x=>x,()=>r3All?3:r3Sel,i=>{if(i===3)r3All=true;else{r3All=false;r3Sel=i}}),chips('r3kickc',['Thump','Knock'],x=>x,()=>kKind,i=>{kKind=i}),chips('kkindc',['Thump','Knock'],x=>x,()=>kKind,i=>{kKind=i}),\n"
    "    chips('r3bassc',['Lowest tone','Walking'],x=>x,()=>R3[1][3]?1:0,i=>{R3[1][3]=i}),chips('r3stabc',['Whole chord','One tone a hit'],x=>x,()=>R3[2][3]?1:0,i=>{R3[2][3]=i}),\n"
    "    chips('orgs',HEADS,x=>x[1],")
# ---------------- bounce and sign: the page's side ----------------
rep("function voiceOf(d){","function voiceOf(d,vi){")
rep("return{id:d.id,q:q[0]/q[1],per,ph:w.neg?.5:0,g:","return{id:d.id,sg:d.sg|0,vi:(vi|0)&3,q:q[0]/q[1],per,ph:w.neg?.5:0,g:")
rep("tone:lTone,grit:lGrit,wow:lWow}});","tone:lTone,grit:lGrit,wow:lWow,grav:lGrav,snip:SNIPS[lSnip],fade:lFade,duck:lDuck,stag:lStag}});")
rep("function mkDot(c,r,v,k){return{k:k?1:0,","function mkDot(c,r,v,k,sg){return{k:k?1:0,sg:k?(sg>0?1:sg<0?-1:0):0,")
rep("dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k}))","dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg}))")
rep("dots.push(mkDot(o.c,o.r,o.vol,o.k));","dots.push(mkDot(o.c,o.r,o.vol,o.k,o.sg));")
rep("lWow=num('lWow',0,1,lWow);","lWow=num('lWow',0,1,lWow);lGrav=num('lGrav',0,1,lGrav);lSnip=int('lSnip',0,SNIPS.length-1,lSnip);lFade=num('lFade',0,1,lFade);lDuck=num('lDuck',0,1,lDuck);if(s.lStag===0||s.lStag===1)lStag=s.lStag;")
rep("function putHint(){","function putHint(){signPaint();")
rep("$('lwow').value=Math.round(lWow*1000)}","$('lwow').value=Math.round(lWow*1000);$('lgrav').value=Math.round(lGrav*1000);$('lsnip').value=lSnip;$('lfade').value=Math.round(lFade*1000);$('lduck').value=Math.round(lDuck*1000)}")
rep("setT($('lwow-o'),lWow<.005?'steady':Math.round(lWow*100)+'%');",
    "setT($('lwow-o'),lWow<.005?'steady':Math.round(lWow*100)+'%');{const k=gravK();setT($('lgrav-o'),lGrav<.005?'off':'half in '+(k<10?k.toFixed(1):Math.round(k)));const m=SNIPS[lSnip];setT($('lsnip-o'),!m?'varies':m===1?'whole':'1/'+m);setT($('lfade-o'),Math.round(lFade*100)+'%');setT($('lduck-o'),lDuck<.005?'none':lDuck>.995?'cut':'\u2212'+(-20*Math.log10(1-lDuck)).toFixed(0)+' dB')}")
rep("pslide('lwow',x=>{lWow=x});","pslide('lwow',x=>{lWow=x});pslide('lgrav',x=>{lGrav=x});pslide('lfade',x=>{lFade=x});pslide('lduck',x=>{lDuck=x});$('lsnip').addEventListener('input',ev=>{lSnip=clamp(Math.round(+ev.target.value),0,SNIPS.length-1);paintOut();touch();texSend()});")
# the sign shows inside the break's square, and beside its ratio on the loop's picture; with the bounce on, the picture's line sits where the snippet starts
rep("g.fillRect(x-10,y-10,20,20);g.globalAlpha=1;g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(x-17,y-17,34,34)}",
    "g.fillRect(x-10,y-10,20,20);g.globalAlpha=1;if(d.sg){g.fillStyle=C.paper||'#fff';g.fillRect(x-6,y-1.5,12,3);if(d.sg>0)g.fillRect(x-1.5,y-6,3,12)}g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(x-17,y-17,34,34)}")
rep("c.fillText(q[0]+'/'+q[1],x+(right?-3:3),any%2?12:1);","c.fillText(q[0]+'/'+q[1]+(d.sg<0?' \\u2212':d.sg>0?' +':''),x+(right?-3:3),any%2?12:1);")
rep("return frac(K*(fr+v.q*(f-fr)))}","return frac(K*(fr+(lGrav>0?0:v.q*(f-fr))))}")
rep('<div><label class="chk"><input type="checkbox" id="p-on" checked> Loop</label></div>',
"""<div><label class="chk"><input type="checkbox" id="p-on" checked> Loop</label></div>
<div id="bounce">
<div class="mix" role="group" aria-label="Bounce">
  <label for="lgrav">Gravity</label><input type="range" id="lgrav" min="0" max="1000" step="1"><output id="lgrav-o" for="lgrav"></output>
  <label for="lsnip">Snippet</label><input type="range" id="lsnip" min="0" max="6" step="1"><output id="lsnip-o" for="lsnip"></output>
  <label for="lfade">Fade</label><input type="range" id="lfade" min="0" max="1000" step="1"><output id="lfade-o" for="lfade"></output>
  <label for="lduck">Duck</label><input type="range" id="lduck" min="0" max="1000" step="1"><output id="lduck-o" for="lduck"></output>
</div>
<p class="dim hint">Gravity is the bounce from your MATLAB pieces. At nothing, a break reads on between its snaps as before. Up from there, every snap drops a snippet like a ball: it plays, then again and again from its start, each repeat cut shorter by the same ratio and quieter, until a repeat is too short or too quiet to hear, or the drop has run three of the break's periods. The number is how many repeats it takes for the length to halve. Low Gravity is a roll of nearly equal repeats; high Gravity collapses fast. The row a break sits on is how often it is dropped, and each of the four breaks shrinks at its own rate. Cuts land on the loop's zero crossings. A break on the bottom row has no period and plays as before.</p>
<p class="dim hint">Snippet is how much of the period between two snaps the snippet takes. Varies uses the sums from the scripts, a different one for each break: the first takes a half, a third, a quarter, the whole, by mod(now^bar,4)+1.</p>
<p class="dim hint">Fade and Duck keep the drops from piling up. Fade is how fast a drop's repeats grow quiet: at the bottom slowly, as your lead did, so a drop stays loud to its end; in the middle as your drums did; at the top one repeat or two and it is gone. Duck is how far a break's new drop pushes its earlier drops down: none leaves three drops sounding at full, cut leaves only the newest. And whatever these are set to, the pieces of one break together are held to the loudness of that break played plain.</p>
<div class="brow"><span id="lstag-l">Entries</span><div class="chips" id="lstagc" role="group" aria-labelledby="lstag-l"></div></div>
<p class="dim hint">Together, every break drops on its snap, so several can land on the same instant. Staggered, the second break's drops come in an eighth of a kick late, the third's two eighths, the fourth's three, as the lead, side and bass did in your scripts.</p>
<div class="brow"><span id="lsign-l">Sign</span><div class="chips" id="lsignc" role="group" aria-labelledby="lsign-l"></div><output id="lsign-o"></output></div>
<p class="dim hint">Touch a break here to change its sign: plain, minus, plus. Minus takes each repeat's own reversal, left and right swapped, away from it, as bouncey-fliplr(flipud(bouncey)) did. Plus adds it. Either way a hit gains a reversed swell at the far end of its piece. With Gravity at nothing, a signed break treats each stretch between two snaps as one piece. The sign shows inside the break's square.</p>
</div>""")
# ---------------- saved state ----------------
rep("const KEY='driftbliss.v1';","const KEY='driftblissstrike.v1';")
rep("const snap=()=>({v:3,win:winOpen,hints,tonesLvl,","const snap=()=>({v:3,win:winOpen,hints,tonesLvl,r3v:2,lGrav,lSnip,lFade,lDuck,lStag,R3,kKind,bLvl,sLvl,sOct,sLen,r3Swing,r3Sel,plRoam,plI,PL:(PL.length?(PL[plI]=plTake(),PL):PL),")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcanon.v1')","  if(!s){try{const x=JSON.parse(localStorage.getItem('driftbliss.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from Drift bliss as it was left, where that page shares this site */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcanon.v1')")
rep("    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);",
    "    kKind=s.kKind===0?0:1;bLvl=num('bLvl',0,1,bLvl);sLvl=num('sLvl',0,1,sLvl);sOct=idx('sOct',[0,1,2,3],sOct);sLen=num('sLen',0,1,sLen);r3Swing=num('r3Swing',.5,.75,r3Swing);r3Sel=idx('r3Sel',[0,1,2],r3Sel);plRoam=idx('plRoam',ROAMS,plRoam);\n"
    "    if(Array.isArray(s.R3)&&s.R3.length===3&&s.R3.every(q=>Array.isArray(q)&&q.length>=3&&q.slice(0,3).every(Number.isFinite)))R3=s.R3.map((q,i)=>{const N=R3STEPS.includes(q[0])?q[0]:R3[i][0];return[N,clamp(Math.round(q[1]),0,N),clamp(Math.round(q[2]),0,N-1),q[3]?1:0]});\n"
    "    if(Array.isArray(s.PL)&&s.PL.length&&s.PL.length<=4&&s.PL.every(q=>q&&Array.isArray(q.R3)&&q.R3.length===3&&q.R3.every(r=>Array.isArray(r)&&r.length>=3&&r.slice(0,3).every(Number.isFinite)))){PL=s.PL;plI=clamp(Math.round(num('plI',0,3,0)),0,PL.length-1)}\n"
    "    /* the stab's Octave became its Register: what was an octave up is the middle, two octaves up is high */\n"
    "    if(s.r3v!==2&&typeof s.sOct==='number'){if(sOct>0)sOct=Math.min(3,sOct+1);for(const q of PL)if(q&&q.sOct>0)q.sOct=Math.min(3,q.sOct+1)}\n"
    "    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);")
rep("const WINS=['levels','beat','tones','fuzz','origin','space','pads','takes'];","const WINS=['levels','beat','tones','fuzz','origin','space','pads','rings','takes'];")
for a,b in [("return'drift-bliss-take-'","return'drift-bliss-strike-take-'"),("indexedDB.open('drift-bliss-takes',1)","indexedDB.open('drift-bliss-strike-takes',1)"),("title:'Drift bliss take '","title:'Drift bliss strike take '"),("<h1>Drift bliss</h1>","<h1>Drift bliss strike</h1>")]:
    rep(a,b)
# ================= markup =================
rep('aria-controls="w-pads">Loop</button>','aria-controls="w-pads">Loop</button><button type="button" id="b-rings" data-win="rings" aria-pressed="false" aria-controls="w-rings">Rings</button>')
rep('''<canvas id="strip" role="img" aria-label="The loop's sound from start to end, with a line where each break on the square is reading it."></canvas>''',
'''<canvas id="strip" role="img" aria-label="The loop's sound from start to end, with a line where each break on the square is reading it."></canvas>
<canvas id="r3c" tabindex="0" role="button" aria-label="The three rings as three rows: kick, bass and stab. Touch a row to strike its sound. Slide along a row for more hits, or back for fewer."></canvas>
<div class="pm" id="scrow"><span class="cbtn" id="places" role="group" aria-label="Scenes"></span><span class="cbtn"><button type="button" id="rroam" aria-pressed="false">Roam off</button></span></div>''')
rep('''  <label for="p-lvl">Loop</label>''','''  <label for="b-lvl">Bass</label><input id="b-lvl" type="range" min="0" max="1000" step="1"><output id="b-lvl-o" for="b-lvl"></output>
  <label for="s-lvl">Stab</label><input id="s-lvl" type="range" min="0" max="1000" step="1"><output id="s-lvl-o" for="s-lvl"></output>
  <label for="p-lvl">Loop</label>''')
rep('<div><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label></div>','<div class="krow"><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label><span class="chips" id="kkindc" role="group" aria-label="The kick\'s sound"></span></div><p class="dim hint">Thump is the long, soft, low one, steady on every kick. Knock is short, round and dry, and follows its ring, which the Rings window sets.</p>')
win='''<section class="win" id="w-rings" hidden aria-label="Rings">
<div class="win-h"><span>Rings</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="rings">Close</button></div>
<canvas id="r3w" role="button" aria-label="The three rows again: kick, bass and stab. Touch a row to strike its sound and choose it. Slide along a row for more hits, or back for fewer."></canvas>
<p class="dim hint">Three rings of steps turn together with the kick, sixteen steps to a bar: one for the kick, one for a bass, one for a stab. Each holds a Euclidean rhythm, its hits spread as evenly round it as its steps allow. The three rows under the loop show them, and again at the top of this window, each with a line moving through it; a hit sounds as the line reaches its dot. Touch a row to strike its sound and choose it. Slide along a row for more hits, or back for fewer.</p>
<div class="gz">
  <div class="chips" id="r3selc" role="group" aria-label="Which ring the sliders set, or all three" style="grid-column:1/3"></div>
  <div class="chips" id="r3kickc" role="group" aria-label="The kick's sound" style="grid-column:1/3" hidden></div>
  <div class="chips" id="r3bassc" role="group" aria-label="The bass's notes" style="grid-column:1/3"></div>
  <div class="chips" id="r3stabc" role="group" aria-label="The stab's notes" style="grid-column:1/3" hidden></div>
</div>
<p class="dim hint">The first row chooses what the rest of this window sets: one ring, or All for what the three share. Kick: Thump is the long, soft, low one, steady on every kick; Knock is short, round and dry, and follows its ring. Bass: your lowest tone, brought down by whole octaves until it lies between 55 and 110 Hz, under the tones where there is room, or walking up through your tones and back, one a hit. Stab: your tones struck as one bell-like chord that fades, or one tone a hit. The breaks are left out of both, and the tones on the square go on sounding under all of it.</p>
<div class="mix" id="r3mixA" role="group" aria-label="The chosen ring">
  <label for="r3-lvl">Level</label><input id="r3-lvl" type="range" min="0" max="1000" step="1"><output id="r3-lvl-o" for="r3-lvl"></output>
  <label for="r3-oct">Register</label><input id="r3-oct" type="range" min="0" max="1000" step="1"><output id="r3-oct-o" for="r3-oct"></output>
  <label for="r3-len">Length</label><input id="r3-len" type="range" min="0" max="1000" step="1"><output id="r3-len-o" for="r3-len"></output>
  <label for="r3-hits">Hits</label><input id="r3-hits" type="range" min="0" max="1000" step="1"><output id="r3-hits-o" for="r3-hits"></output>
  <label for="r3-steps">Steps</label><input id="r3-steps" type="range" min="0" max="1000" step="1"><output id="r3-steps-o" for="r3-steps"></output>
  <label for="r3-turn">Turn</label><input id="r3-turn" type="range" min="0" max="1000" step="1"><output id="r3-turn-o" for="r3-turn"></output>
</div>
<p class="dim hint">Level is the same slider as in the Levels window. Register is where the stab sits, whatever the base: as the tones, or the chord moved by whole octaves until its lowest tone is low (110 to 220 Hz), in the middle (220 to 440) or high (440 to 880). Length is how long a stab rings on: short for a stab, long for chords that hang. Hits, Steps and Turn are how many hits, spread over how many steps, turned how far round. For the Knock kick, four of sixteen is four on the floor, two of sixteen is half time, three of eight is the three-against-two of a great deal of dance music, none is no kick.</p>
<div class="mix" id="r3mixB" role="group" aria-label="All three rings" hidden>
  <label for="r3-swing">Swing</label><input id="r3-swing" type="range" min="0" max="1000" step="1"><output id="r3-swing-o" for="r3-swing"></output>
</div>
<p class="dim hint">Swing plays every second step late on all three rings: 50% is straight, 66% a triplet feel.</p>
<p class="dim hint">Scenes are the buttons under the rows. A scene is everything as it is set now: the three rings, the kick, the guitars, the loop's level, speed, tone and bounce with its fade, duck and entries, the levels and the notes. + keeps the present setting as a new scene, a number switches to that scene at once, and each scene remembers how you left it. Roam, beside them, has the page switch scenes by itself at the bar line, staying in each for between half and one and a half times as many bars as it says. While Change in the Tones window is going back and forth between two sets of notes, scenes leave the notes alone. The tones and breaks on the square are not part of a scene; they stay where they are.</p>
</section>
<section class="win" id="w-takes"'''
rep('<section class="win" id="w-takes"',win)
css='''
/* the three rows and the scenes take 120px under the loop's picture, which gives up most of its height for them; on a short screen the square gives up some too */
#pad{height:min(calc(100vw - 32px),448px,max(210px,calc(100vh - 376px)));height:min(calc(100vw - 32px),448px,max(210px,calc(100dvh - 376px)))}
#strip{height:60px;height:max(60px,min(300px,calc(100vh - 316px - min(calc(100vw - 32px),448px,max(210px,calc(100vh - 376px))))));height:max(60px,min(300px,calc(100dvh - 316px - min(calc(100vw - 32px),448px,max(210px,calc(100dvh - 376px))))))}
#bounce .mix{margin-top:2px}#bounce .mix input{height:30px}#bounce .mix output{min-width:5.6em}
.brow{display:flex;align-items:center;gap:10px;margin-top:6px}.brow .chips{margin:0}.brow output{font:14px var(--mono)}
#r3c{display:block;width:100%;height:72px;margin-top:6px;border:1px solid var(--ink);touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
#scrow{margin-top:6px}
.cbtn{display:inline-flex;gap:6px;flex:none}.cbtn button{min-height:34px;padding:4px 8px}
#places button{min-width:30px;padding:4px 7px}
.gz [hidden]{display:none!important}
.mix [hidden]{display:none!important}
.krow{display:flex;align-items:center;gap:6px}.krow .chips{margin:0}.krow .chk{margin-right:8px}
#r3w{display:block;width:100%;height:66px;margin-top:6px;border:1px solid var(--ink);touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
#w-rings,#w-levels,#w-pads{max-height:56vh;max-height:56dvh}
#w-rings{padding-bottom:10px}#w-rings .mix{margin-top:6px}#w-rings .mix input{height:29px}
@media (max-height:680px){#w-rings .mix input{height:24px}#w-rings{padding-bottom:6px}}
@media (max-width:389px){nav#bar button{font-size:12px;padding:6px 1px}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift bliss strike is a touch instrument for a phone, for slow hazy breakbeat music: drone tones on a grid of pitch ratios, two simulated shoegaze guitars, breaks placed on the same grid that all read one drum loop you load, '
     'and three rings of Euclidean rhythm for a kick, a bass and a bell-like stab that take their notes from the tones. '
     'Up to four scenes, each a whole setting of rings, guitars, loop and notes, with the piece thrown between them by chance at the bar line. Note sets and tunings, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift bliss strike</title>',s,count=1)
rep('Drift bliss. The same plain page as Drift field','Drift bliss strike. The same plain page as Drift field')
# ---------------- the guitar on the square ----------------
# One more thing to hold on the square: a guitar. Across is where the two guitars sit between left and right; up is more gain, blur and arm and a darker tone.
# A touch that does not slide switches the amplifier off and on, as a touch on a tone takes the tone away.
rep("far.connect(mix,0,1-c);return{dry,cv,wetg,drv,lpT,out}})}","far.connect(mix,0,1-c);return{dry,cv,wetg,drv,lpT,out,near,far}})}")
rep("a.out.gain.setTargetAtTime(gMake(),t,.03)}\n  strKey=''}",
    "a.out.gain.setTargetAtTime(gMake(),t,.03)}\n"
    "  /* where the guitars sit: one to the left of the place chosen and one to the right, each shared between the two sides at equal power. In the middle this is the sound as it was, .9 to its own side and .3 to the other; towards an edge the two close up */\n"
    "  {const sp=.2952*(1-.5*Math.abs(2*gPan-1));amps.forEach((a,c)=>{const u=clamp(gPan+(c?sp:-sp),0,1)*Math.PI/2,own=c?Math.sin(u):Math.cos(u),oth=c?Math.cos(u):Math.sin(u);a.near.gain.setTargetAtTime(.9487*own,t,.03);a.far.gain.setTargetAtTime(.9487*oth,t,.03)})}\n"
    "  strKey=''}")
rep("function ampSet(){",
r"""/* ---------- the guitar on the square ---------- */
/* up the square: gain, then blur, arm and tone at four heights. The second is the sound the page starts with */
const GV=[[0,.3,0,.85],[2/9,.6,.25,.75],[7/9,1,.5,.45],[1,1,.7,.4]];
let gPan=.5,gtrHl=0;
const GL=16,GR=28,GT=TOP+36,GB=16,gtrV=()=>clamp((gGain-.1)/.9,0,1),gtrXY=()=>({x:GL+gPan*(PW-GL-GR),y:GT+(1-gtrV())*(PH-BOTPAD-GT-GB)});
function gtrPut(x,y){gPan=clamp((x-GL)/(PW-GL-GR),0,1);const v=clamp(1-(y-GT)/(PH-BOTPAD-GT-GB),0,1);let k=1;while(k<GV.length-1&&v>GV[k][0])k++;const A=GV[k-1],B=GV[k],f=(v-A[0])/(B[0]-A[0]),m=i=>A[i]+(B[i]-A[i])*f;gGain=.1+.9*v;gBlur=m(1);gGlide=m(2);gTone=m(3);gtrHl=performance.now();ampSet();fuzzCtl();paintOut();touch()}
function gtrDraw(g){const q=gtrXY(),paper=C.paper||'#fff',ink=C.ink||'#111',E=(y,rx,ry)=>{g.beginPath();g.ellipse(0,y,rx,ry,0,0,6.2832)};
  g.save();g.translate(q.x,q.y);g.rotate(.6);g.scale(1.25,1.25);g.lineJoin='round';
  /* a paper edge all round, so the guitar shows over a tone or a line */
  g.strokeStyle=paper;g.fillStyle=paper;g.lineWidth=5;g.strokeRect(-1.8,-26,3.6,18);g.strokeRect(-3.3,-32,6.6,7);E(7,9.5,8.5);g.stroke();g.fill();E(-4,7,6.5);g.stroke();g.fill();
  /* the neck and the head, then the body: two rounds, filled when the amplifier is on and hollow when it is off, then the sound hole */
  g.fillStyle=ink;g.strokeStyle=ink;g.lineWidth=1.6;g.fillRect(-1.8,-26,3.6,18);g.fillRect(-3.3,-32,6.6,7);
  if(fz){E(7,9.5,8.5);g.fill();E(-4,7,6.5);g.fill();g.fillStyle=paper;g.beginPath();g.arc(0,2,2.6,0,6.2832);g.fill()}
  else{E(7,9.5,8.5);g.stroke();E(-4,7,6.5);g.stroke();g.fillStyle=paper;E(7,8.7,7.7);g.fill();E(-4,6.2,5.7);g.fill();g.fillStyle=ink;g.beginPath();g.arc(0,2,2.2,0,6.2832);g.fill()}
  g.restore();
  /* for a moment after a touch, what its place means */
  if(performance.now()-gtrHl<1600){const t=(gPan<.47?'left '+Math.round((.5-gPan)*200)+'%':gPan>.53?'right '+Math.round((gPan-.5)*200)+'%':'centre')+' \u00b7 '+(fz?'gain '+Math.round(gGain*100)+'%':'off');
    g.font='11px '+(C.mono||'monospace');g.textAlign='center';g.textBaseline='middle';const hw=g.measureText(t).width/2+6,tx=clamp(q.x,hw,PW-hw),ty=q.y<TOP+84?q.y+30:q.y-52;g.lineWidth=4;g.strokeStyle=paper;g.strokeText(t,tx,ty);g.fillStyle=ink;g.fillText(t,tx,ty);g.lineWidth=1}}
function ampSet(){""")
rep("g.lineWidth=1}\n  if(orgMode==='circle'){","g.lineWidth=1}\n  gtrDraw(g);\n  if(orgMode==='circle'){")
rep("let d=near(p.x,p.y,26),fresh=false;",
    "{const q=gtrXY(),dG=Math.hypot(p.x-q.x,p.y-q.y),dn=near(p.x,p.y,26);if(dG<24&&(!dn||dG<=Math.hypot(p.x-dn.px,p.y-dn.py))){gtrHl=performance.now();drags.set(ev.pointerId,{gtr:true,x:p.x,y:p.y,ox:p.x-q.x,oy:p.y-q.y,t:performance.now(),moved:false});return}}\n"
    "  let d=near(p.x,p.y,26),fresh=false;")
rep("const s=drags.get(ev.pointerId);if(!s)return;const p=at(ev);if(s.turn){ha=Math.atan2(p.x-hx*PW,-(p.y-hy*PH));touch();return}",
    "const s=drags.get(ev.pointerId);if(!s)return;const p=at(ev);if(s.gtr){if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved)gtrPut(p.x-s.ox,p.y-s.oy);return}if(s.turn){ha=Math.atan2(p.x-hx*PW,-(p.y-hy*PH));touch();return}")
rep("if(s.turn){touch();go();return}",
    "if(s.gtr){if(!cancel&&!s.moved&&performance.now()-s.t<450){fz=!fz;gtrHl=performance.now();ampSet();paintCtl();paintOut()}touch();go();return}\n  if(s.turn){touch();go();return}")
rep("r3v:2,lGrav,","r3v:2,gPan,lGrav,")
rep("gTone=num('gTone',0,1,gTone);","gTone=num('gTone',0,1,gTone);gPan=num('gPan',0,1,gPan);")
rep("gLvl,tonesLvl,noteSet,pOn","gLvl,gPan,tonesLvl,noteSet,pOn")
rep("gLvl=n(q.gLvl,gLvl,0,1);","gLvl=n(q.gLvl,gLvl,0,1);gPan=n(q.gPan,gPan,0,1);")
rep("Their level is in the Levels window.</p>","Their level is in the Levels window. The guitar on the square is these two guitars. Slide it across to put them to the left or the right. Slide it up for more Gain, Blur and Glide and a darker Tone, down for a cleaner, drier, brighter sound. The sliders here follow it and can be set one by one afterwards; its height is the Gain slider. A touch on it without sliding switches the amplifier off and on.</p>")
# ---------------- one break at a time, the bounce as a fill, a louder loop, and a gentler fall with distance for the breaks ----------------
rep("let lGrav=.6,lSnip=0,lFade=.5,lDuck=.6,lStag=1;",
    "let lGrav=.6,lSnip=0,lFade=.5,lDuck=.6,lStag=1;\n"
    "/* lOne: the breaks play one at a time, one drummer cut between places, or all at once. lHold: how much of its period a break keeps the drummer. lEvery: which snaps drop a bounce */\n"
    "let lOne=1,lHold=0,lEvery=2;const HOLDS=[1,.75,.5,.25,.125],HOLDN=['whole','3/4','1/2','1/4','1/8'],EVERY=[1,2,4,8],\n"
    "  LTRY=[['Chop',{lOne:1,lHold:0,lGrav:0}],['Gaps',{lOne:1,lHold:2,lGrav:0}],['Fills',{lOne:1,lHold:0,lGrav:.7,lSnip:6,lEvery:2,lFade:.5}],['Pile',{lOne:0,lGrav:.6,lSnip:0,lEvery:0,lFade:.5,lDuck:.6,lStag:1}]];\n"
    "function loopTry(i){const o=LTRY[i][1];if(o.lOne!=null)lOne=o.lOne;if(o.lHold!=null)lHold=o.lHold;if(o.lGrav!=null)lGrav=o.lGrav;if(o.lSnip!=null)lSnip=o.lSnip;if(o.lEvery!=null)lEvery=o.lEvery;if(o.lFade!=null)lFade=o.lFade;if(o.lDuck!=null)lDuck=o.lDuck;if(o.lStag!=null)lStag=o.lStag;texSend()}\n"
    "const loopTryNow=()=>{const cur={lOne,lHold,lGrav,lSnip,lEvery,lFade,lDuck,lStag};return LTRY.findIndex(q=>Object.keys(q[1]).every(k=>Math.abs(q[1][k]-cur[k])<.006))};\n"
    "/* who has the drummer at kick position f when the breaks play one at a time: the break, or null for a rest. The engine works out the same thing by the same rule */\n"
    "function ownerAt(f){const bs=dots.filter(d=>d.k);if(!bs.length)return null;const vs=bs.map(voiceOf),hold=HOLDS[lHold];let b0=-1e18,bp=0,cand=[],jb=0;\n"
    "  vs.forEach((v,a)=>{if(!(v.per>0))return;const js=Math.floor(f/v.per-v.ph),ls=(js+v.ph)*v.per;if(f-ls>=hold*v.per)return;\n"
    "    if(ls>b0+1e-7||(ls>b0-1e-7&&v.per>bp+1e-7)){b0=ls;bp=v.per;cand=[a];jb=js}else if(ls>b0-1e-7&&v.per>bp-1e-7)cand.push(a)});\n"
    "  if(cand.length)return bs[cand[((jb%cand.length)+cand.length)%cand.length]];\n"
    "  const fr=bs.filter((d,a)=>!(vs[a].per>0));return fr.length?fr[((Math.floor(f)%fr.length)+fr.length)%fr.length]:null}")
# the loop's level: twice what it was. One at a time there is one break sounding; all at once the engine shares the level between them
rep("level:pLvl*.5,","level:pLvl,")
rep("fade:lFade,duck:lDuck,stag:lStag}});","fade:lFade,duck:lDuck,stag:lStag,one:lOne,hold:HOLDS[lHold],every:EVERY[lEvery]}});")
# with the head on, a break's level falls with the cube root of what a tone's does: about 7 dB across the whole square in place of 21
rep("if(space){const xy=dotXY(d),e=ears(xy.x/PW*ROOM,xy.y/PW*ROOM,hx*ROOM,hy*PH/PW*ROOM,ha);gl=e.gl;gr=e.gr}",
    "if(space){const xy=dotXY(d),e=ears(xy.x/PW*ROOM,xy.y/PW*ROOM,hx*ROOM,hy*PH/PW*ROOM,ha),gd=(e.gl+e.gr)/2,k=gd>0?.8*Math.cbrt(gd/.8)/gd:1;gl=e.gl*k;gr=e.gr*k}")
# the picture: a break reads on from its snap unless this snap drops a bounce
rep("if(v.per>0){const fr=(Math.floor(f/v.per-v.ph)+v.ph)*v.per;return frac(K*(fr+(lGrav>0?0:v.q*(f-fr))))}",
    "if(v.per>0){const j=Math.floor(f/v.per-v.ph),fr=(j+v.ph)*v.per,ev=EVERY[lEvery],bn=lGrav>0&&(ev<2||((j%ev)+ev)%ev===ev-1);return frac(K*(fr+(bn?0:v.q*(f-fr))))}")
# the break that has the drummer is drawn solid, the others faint, on the square and on the loop's picture
rep("for(const d of dots){measure(d);const p=dotXY(d),x=p.x,y=p.y,rad=(8+10*d.env)*dotK();d.px=x;d.py=y;",
    "const own=lOne&&playing&&pOn&&ctx?ownerAt(beatPos(ctx.currentTime)*hpNow()):undefined;\n  for(const d of dots){measure(d);const p=dotXY(d),x=p.x,y=p.y,rad=(8+10*d.env)*dotK();d.px=x;d.py=y;")
rep("if(d.k){g.fillStyle=C.free;g.globalAlpha=pOn?.85:.3;","if(d.k){g.fillStyle=C.free;g.globalAlpha=pOn&&(own===undefined||own===d)?.85:.25;")
rep("let any=0;for(const d of dots){if(!d.k)continue;const x=(live?voicePos(d,f):0)*W,q=ratOf(d.c),right=x>W-30;c.globalAlpha=dimA*(live?1:.5);",
    "const own=lOne&&live?ownerAt(f):undefined;let any=0;for(const d of dots){if(!d.k)continue;const x=(live?voicePos(d,f):0)*W,q=ratOf(d.c),right=x>W-30;c.globalAlpha=dimA*(live?(own===undefined||own===d?1:.3):.5);")
# controls
rep("    chips('lstagc',['Together','Staggered'],x=>x,()=>lStag,i=>{lStag=i;texSend()}),",
    "    chips('ltryc',LTRY,x=>x[0],loopTryNow,loopTry),chips('lonec',['One at a time','All at once'],x=>x,()=>lOne?0:1,i=>{lOne=i?0:1;texSend()}),chips('leveryc',['Every snap','2nd','4th','8th'],x=>x,()=>lEvery,i=>{lEvery=i;texSend()}),\n"
    "    chips('lstagc',['Together','Staggered'],x=>x,()=>lStag,i=>{lStag=i;texSend()}),")
rep("$('lduck').value=Math.round(lDuck*1000)}","$('lduck').value=Math.round(lDuck*1000);$('lhold').value=lHold}")
rep("setT($('lduck-o'),lDuck<.005?'none':lDuck>.995?'cut':'\u2212'+(-20*Math.log10(1-lDuck)).toFixed(0)+' dB')}",
    "setT($('lduck-o'),lDuck<.005?'none':lDuck>.995?'cut':'\u2212'+(-20*Math.log10(1-lDuck)).toFixed(0)+' dB');setT($('lhold-o'),HOLDN[lHold]);\n"
    "    /* one at a time there is nothing to duck or stagger; all at once nothing holds the drummer */\n"
    "    $('lholdm').hidden=!lOne;$('lstagrow').hidden=!!lOne;for(const e of[$('lduck'),$('lduck-o'),document.querySelector('label[for=lduck]')])if(e)e.hidden=!!lOne;$('leveryrow').style.opacity=lGrav<.005?.5:1}")
rep("pslide('lwow',x=>{lWow=x});","pslide('lwow',x=>{lWow=x});$('lhold').addEventListener('input',ev=>{lHold=clamp(Math.round(+ev.target.value),0,HOLDS.length-1);paintOut();touch();texSend()});")
# kept with the page and with each scene
rep("r3v:2,gPan,lGrav,","r3v:2,gPan,lOne,lHold,lEvery,lGrav,")
rep("gTone=num('gTone',0,1,gTone);gPan=num('gPan',0,1,gPan);","gTone=num('gTone',0,1,gTone);gPan=num('gPan',0,1,gPan);if(s.lOne===0||s.lOne===1)lOne=s.lOne;lHold=Math.round(num('lHold',0,HOLDS.length-1,lHold));lEvery=Math.round(num('lEvery',0,EVERY.length-1,lEvery));")
rep("gLvl,gPan,tonesLvl,noteSet,pOn","gLvl,gPan,lOne,lHold,lEvery,tonesLvl,noteSet,pOn")
rep("gLvl=n(q.gLvl,gLvl,0,1);gPan=n(q.gPan,gPan,0,1);","gLvl=n(q.gLvl,gLvl,0,1);gPan=n(q.gPan,gPan,0,1);if(q.lOne===0||q.lOne===1)lOne=q.lOne;lHold=ix(q.lHold,HOLDS,lHold);lEvery=ix(q.lEvery,EVERY,lEvery);")
# the Loop window
rep('<div id="bounce">\n<div class="mix" role="group" aria-label="Bounce">',
    '<div id="bounce">\n'
    '<div class="brow"><span id="ltry-l">Try</span><div class="chips" id="ltryc" role="group" aria-labelledby="ltry-l"></div></div>\n'
    '<p class="dim hint">Four ways for the breaks to play, to start from. Chop: one break at a time and no bounce. Gaps: the same, each break keeping the drummer for half its period, with rests between. Fills: one at a time, the last snap of every four dropping a bounce. Pile: all at once with a bounce on every snap, as this page was.</p>\n'
    '<div class="brow"><span id="lone-l">Breaks</span><div class="chips" id="lonec" role="group" aria-labelledby="lone-l"></div></div>\n'
    '<p class="dim hint">One at a time, the breaks are one drummer cut between places. At each snap a break takes the drummer, from where the locked loop has got to, and keeps it until another break snaps. If two snap on the same instant, the one that snaps less often takes it, and breaks on the same row take it in turn. The break that has the drummer is drawn solid, on the square and on the picture of the loop, and the others faint. All at once, every break sounds together, as this page was, and they share the loop\'s level.</p>\n'
    '<div class="mix" id="lholdm" role="group" aria-label="Hold"><label for="lhold">Hold</label><input type="range" id="lhold" min="0" max="4" step="1"><output id="lhold-o" for="lhold"></output></div>\n'
    '<p class="dim hint">Hold is how much of its period a break keeps the drummer after a snap. At whole there is always a break playing. Below that there are rests. A break on the bottom row has no period: it plays in the rests, and with two of them there, a kick each in turn.</p>\n'
    '<div class="mix" role="group" aria-label="Bounce">')
rep('<div class="brow"><span id="lstag-l">Entries</span>','<div class="brow" id="leveryrow"><span id="levery-l">Bounce on</span><div class="chips" id="leveryc" role="group" aria-labelledby="levery-l"></div></div>\n'
    '<p class="dim hint">Which snaps drop a bounce, when Gravity is up. Every snap is the bounce all the time. 2nd, 4th or 8th leaves the breaks reading on and drops a bounce only on the last snap of each two, four or eight, as a fill. A break on a higher row snaps more often, so its fills come round sooner.</p>\n'
    '<div class="brow" id="lstagrow"><span id="lstag-l">Entries</span>')
rep("One recording, read by every break on the square at once. Set Place a to Break,","One recording, read by every break on the square. Set Place a to Break,")
rep("by that ratio, so the breaks are in tune with each other and in polyrhythm at once.</p>","by that ratio.</p>")
os.makedirs('/home/claude/drift-bliss-strike',exist_ok=True)
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
