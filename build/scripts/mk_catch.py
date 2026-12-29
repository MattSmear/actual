# Drift catch: the tone square, and under it one bar of sound that the page varies and the player catches. Built from the Drift hands page.
import re
src='/home/claude/drift-hands/index.html'; p='/home/claude/drift-catch/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i)
    if incl_b: j+=len(b)
    s=s[:i]+new+s[j:]
rd=lambda f:open('/home/claude/scripts/'+f,encoding='utf-8').read()
cut('/*PADS<*/','/*>PADS*/','/*PADS<*/\n'+rd('bar.js')+'/*>PADS*/\n/*LIB<*/\n'+rd('catchlib.js')+'/*>LIB*/\nconst Lib=catchLib();',True)
# ---------------- state ----------------
cut("/* the pads: four sounds to play by hand.","let texBus=null,",r'''/* the bar: for each of eight bands, the steps of sixteen on which it arrives. One bar is kept, and the page offers bars one change away from it */
const EVERY=[2,4,8],REACH=[1,2,4],LENB=[1,2,4,8],NB=Lib.NB,NS=Lib.NS;
const freshPat=()=>{const q=[0,0,0,0,0,0,0,0];q[1+Math.floor(Math.random()*7)]=1<<(2*Math.floor(Math.random()*8));return q},zeroPat=()=>[0,0,0,0,0,0,0,0],xorPat=(a,b)=>a.map((m,i)=>m^b[i]);
/* what is kept: one bar, cA, and two turns. A turn is a list of the cells in which a turn bar differs from the kept bar, so a turn follows the kept bar when that changes.
   The loop is the kept bar played 1, 2, 4 or 8 times, with its last bar the turn, and in a loop of eight a lesser turn at bar four */
let pOn=true,pLvl=.7,cA=freshPat(),cD=[zeroPat(),zeroPat()],cLen=0,cHist=[],cCond=.85,cSpread=.5,cTune=.6,cDrone=1,cBright=.5,cEvery=0,cReach=0,cHold=false,cKeeps=0,cOffers=0;
/* what is sounding and what comes next: cur is what the engine is playing; cNext is what it has been sent, or will go on with, for the bar that has not begun;
   cLast is the offer that can still be kept. A table is a bar of sound, stored under the pattern and settings it was made from */
const tabs=new Map(),tv=[0,0];let cBar=-1,cur={kind:'kept',id:''},cNext=null,cSince=0,cBusy=false,cLast=null,cGen=0,cKeptAt=-1e9;   /* tv counts the times each turn has come round */
''')
rep("const barSteps=()=>4*GRIDS[pGrid];\n","")
rep("rev=true,hiss=true,","rev=true,hiss=false,")
# ---------------- the conductor ----------------
cut("const texP=()=>({p:{on:playing&&pOn,base,","const texSend=()=>",r'''const texP=()=>({p:{on:playing&&pOn,level:pLvl}});
const hpNow=()=>aHpb>=0?HPB[aHpb][0]/HPB[aHpb][1]:hpb(),barPos=t=>beatPos(t)*hpNow()/4;
/* tables are made off the page thread where the browser allows it, so the picture and the fingers stay quick */
const LIBSRC='const L=('+catchLib.toString()+')();onmessage=e=>{const t=L.makeTable(e.data.o);postMessage({id:e.data.id,L:t.L,R:t.R},[t.L.buffer,t.R.buffer])};';
let wk=null,wkSeq=0;const wkWait=new Map(),wkDown=()=>{wk=null;for(const f of Array.from(wkWait.values()))f(null);wkWait.clear()};
try{wk=new Worker(URL.createObjectURL(new Blob([LIBSRC],{type:'text/javascript'})));wk.onmessage=e=>{const f=wkWait.get(e.data.id);if(f){wkWait.delete(e.data.id);f(e.data)}};wk.onerror=wkDown}catch(e){wk=null}
const mkTab=o=>new Promise(res=>{const here=()=>setTimeout(()=>res(Lib.makeTable(o)),0);if(!wk){here();return}
  const id=++wkSeq;wkWait.set(id,d=>d?res({L:d.L,R:d.R}):here());try{wk.postMessage({id,o})}catch(e){wkWait.delete(id);here();return}setTimeout(()=>{if(wkWait.has(id))wkDown()},5000)});
/* everything but the pattern that a table depends on. The base is counted in steps of a whole tone: between them the table is simply read faster or slower, and stays in tune */
const specKey=()=>[aDiv<0?div:aDiv,aHpb<0?kHpb:aHpb,Math.round(Math.log2(base)*6),cCond.toFixed(3),cSpread.toFixed(3),cTune.toFixed(3),cDrone.toFixed(3),cBright.toFixed(3),dots.map(d=>ratOf(d.c).join('/')+'x'+Math.round(d.vol*8)).join(' ')].join('|');
const spec=pat=>({pat:pat.slice(),T:4/((fbCur||fbeat())*hpNow()),base,tones:dots.map(d=>{const q=ratOf(d.c);return[q[0]/q[1],d.vol]}),cond:cCond,spread:cSpread,tune:cTune,drone:cDrone,bright:cBright});
const loopLen=()=>LENB[cLen],posOf=B=>((B%loopLen())+loopLen())%loopLen(),idOf=pat=>specKey()+'#'+pat.join(',');
const slotT=n=>{const L=loopLen();return L>1&&n===L-1?0:L===8&&n===3?1:-1},patAt=n=>{const t=slotT(n);return t<0?cA:xorPat(cA,cD[t])};   /* which turn a bar of the loop is, if any, and so what its pattern is */
/* hand a table to the engine, to take over on bar line `at`, or at once. The audio thread is given its own copy outright, so it has nothing to unpack */
function tabPost(t,at){if(!texPost||!t)return;if(engine==='audio'&&texNode&&texNode.port){const L=t.L.slice(),R=t.R.slice();texNode.port.postMessage({buf:{L,R,at}},[L.buffer,R.buffer])}else texPost({buf:{L:t.L,R:t.R,at}})}
/* the bar of sound for a pattern at the present settings: from the store, or made and stored. A dozen are kept */
function tabFor(pat){const id=idOf(pat),t=tabs.get(id);if(t)return Promise.resolve(t);return mkTab(spec(pat)).then(r=>{const n={L:r.L,R:r.R,pat:pat.slice(),id};tabs.set(id,n);while(tabs.size>12)tabs.delete(tabs.keys().next().value);return n})}
function pile(){cHist.push({a:cA.slice(),d:cD.map(q=>q.slice())});if(cHist.length>40)cHist.shift()}
/* whatever was sent ahead is void: the engine is told to go on with what it is playing, and the next bar is planned afresh */
function replan(){cGen++;cNext=null;tabPost(tabs.get(cur.id))}
/* the one gesture. An offer for the bar becomes the kept bar, in every bar of the loop at once. An offer for a turn becomes that turn. What was kept before goes on the pile that Back takes from */
function keep(){if(!cLast)return false;pile();if(cLast.t<0)cA=cLast.pat.slice();else cD[cLast.t]=xorPat(cLast.pat,cA);if(cur.kind==='offer')cur.kind='kept';cLast=null;cKeeps++;cKeptAt=performance.now();cSince=0;replan();touch();paintCatch();return true}
/* the kept bar and turns set by any other means: whatever was on offer is void */
function setKept(a,d){cA=a;cD=d;cLast=null;if(cur.kind==='offer')cur={kind:'kept',id:''};replan();touch();paintCatch()}
function back(){if(!cHist.length)return;const h=cHist.pop();setKept(h.a,h.d)}
function startFrom(q){pile();setKept(q.slice(),[zeroPat(),zeroPat()])}
/* the length of the loop changes only where the turns fall: nothing kept is lost */
function setLen(i){if(i===cLen)return;cLen=i;cLast=null;if(cur.kind==='offer')cur={kind:'kept',id:''};replan();touch();paintCatch()}
/* a plain beat, made only of rhythms a band can have whole: the low band on steps 1 and 9, a mid band on 5 and 13, the top band on the four off-beats */
const PLAIN=[0,257,0,0,0,4112,0,17476];
/* called many times a second. It follows the bar lines, sees that what sounds is the bar of the loop that should, and sends the engine what the next bar is to be:
   the next bar of the loop, or, when enough kept bars have gone by, that bar with a change, as an offer. One table is made at a time */
function conduct(now,run){
  let bp=0,B=0;const live=run&&!!texPost;
  if(live){bp=barPos(now);B=Math.floor(bp);
    if(cBar<0||B<cBar||B>cBar+1){cBar=B;cur={kind:'kept',id:''};cNext=null;cSince=0;cGen++;cLast=null}   /* the first bar, or the clock jumped */
    else if(B!==cBar){cBar=B;
      if(cNext&&cNext.bar<=B){if(cNext.kind==='offer'){cur={kind:'offer',id:cNext.tab.id};cLast={pat:cNext.tab.pat,pos:cNext.pos,t:cNext.t,bar:B};cSince=0;cOffers++;paintCatch()}else{cur={kind:'kept',id:cNext.id};cSince++}cNext=null}
      else{if(cur.kind==='offer')cur={kind:'kept',id:''};cSince++}   /* nothing was sent in time, so the engine went on with what it had */
      if(cLast&&B>cLast.bar+1)cLast=null;{const t=slotT(posOf(B));if(t>=0)tv[t]++}}}
  if(cBusy)return;
  /* what should be sounding now */
  {const pat=patAt(live?posOf(B):0),id=idOf(pat);
    if(cur.kind!=='offer'&&cur.id!==id){const t=tabs.get(id);if(t){tabPost(t);cur={kind:'kept',id};cNext=null}else{cBusy=true;tabFor(pat).then(()=>{cBusy=false},()=>{cBusy=false})}return}}
  if(!live)return;
  const P1=posOf(B+1),nid=idOf(patAt(P1));
  if(cNext&&cNext.kind==='kept'&&cNext.id!==nid)cNext=null;   /* the settings or the loop changed after the next bar was planned */
  if(cNext||bp-B>.8)return;
  if(!tabs.has(nid)){cBusy=true;tabFor(patAt(P1)).then(()=>{cBusy=false},()=>{cBusy=false});return}
  /* an offer, if it is time for one. A turn gets an offer every other time it comes round, with one change more than the kept bar gets, since a turn is heard less often.
     The kept bar gets one once enough kept bars have gone by, but not in the bar before a turn that is about to get its own, so that the two never run together */
  const T1=slotT(P1),T2=slotT(posOf(B+2)),due=T1>=0?tv[T1]%2===1:cSince>=EVERY[cEvery]-1&&!(T2>=0&&tv[T2]%2===1);
  if(cur.kind==='kept'&&!cHold&&pOn&&due&&bp-B<.6){const gen=cGen,bar=B+1,from=patAt(P1);let q=from;
    for(let i=0;i<REACH[cReach]+(T1<0?0:1);i++)q=Lib.vary(q,Math.random);for(let i=0;i<6&&q.join()===from.join();i++)q=Lib.vary(q,Math.random);
    cBusy=true;tabFor(q).then(t=>{cBusy=false;if(gen!==cGen||cHold||!ctx||!playing||cNext||Math.floor(barPos(ctx.currentTime))+1!==bar)return;tabPost(t,bar);cNext={bar,kind:'offer',tab:t,pos:P1,t:T1}},()=>{cBusy=false});return}
  /* else the next bar of the kept loop. If that is the bar already sounding there is nothing to send */
  if(!(cur.kind==='kept'&&cur.id===nid))tabPost(tabs.get(nid),B+1);cNext={bar:B+1,kind:'kept',id:nid}
}
''')
rep("texNode.port.onmessage=e=>fromEngine(e.data);","")
rep("if(h.out.length){fromEngine(h.out);h.out=[]}","")
rep("hpb());texSend();loopSend();liveSend();paintEngine()}","hpb());texSend();tabPost(tabs.get(cur.id));paintEngine()}")
rep("  headStep(dt);faceStep(dt);orgStep(dt);\n","  headStep(dt);faceStep(dt);orgStep(dt);conduct(now,!!run);\n")
# ---------------- drawing ----------------
rep(r"""  {const nb=LENS[pLen],kb=Math.floor(bp*hpb()/4);setT($('beatline'),(fb*60).toFixed(1)+' a minute'+(run?'\nbar '+(((kb%nb)+nb)%nb+1)+' of '+nb:''))}
  drawPads(run);requestAnimationFrame(draw);""","""  setT($('beatline'),(fb*60).toFixed(1)+' a minute');
  drawCatch(run);requestAnimationFrame(draw);""")
cut("/* the pads: each shows its bar of steps along the top,","function at(",r'''/* the picture of the bar: eight bands up, sixteen steps across. A square is the share of its band that lands on that step, so one hit in a band is large
   and eight are small, and a rhythm that cannot be had whole shows its leak as small grey squares. The line through a band is what is left of it as drone.
   While an offer plays, the picture is the offer, with what it changes in blue */
const ccv=$('catch'),calm=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
const hzLab=f=>f>=1000?(f/1000).toFixed(f>=10000?0:1)+'k':String(Math.round(f));
function drawCatch(run){
  const cv=ccv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,now=performance.now(),live=!!run&&pOn&&!!texPost,dimA=pOn?1:.4;
  c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  const LL=loopLen(),P=live?posOf(cBar):0,LM=31,RM=4,TM=LL>1?14:4,BM=12,gw=(W-LM-RM)/NS,gh=(H-TM-BM)/NB,S=Math.min(gw,gh)-3,offer=live&&cur.kind==='offer'&&cLast?cLast:null,grace=live&&cur.kind==='kept'&&cLast?cLast:null;
  const fl=now-cKeptAt;if(fl<300&&!calm){c.globalAlpha=(1-fl/300)*.3;c.fillStyle=C.free;c.fillRect(0,0,W,H)}
  const TP=slotT(P),shown=offer?offer.pat:patAt(P),other=offer?patAt(offer.pos):grace&&LL===1?grace.pat:null,turn=!offer&&TP>=0?cD[TP]:null;
  /* the bars of the loop along the top: the one sounding is filled, the turns stand taller, and a bar that is on offer is blue */
  if(LL>1){const bw=Math.min(26,(W-LM-RM)/LL-4),mark=offer?offer.pos:-1;c.globalAlpha=dimA;for(let i=0;i<LL;i++){const x=LM+i*(bw+4),tall=slotT(i)>=0,y=tall?1:5,hh=tall?9:5;c.fillStyle=i===mark?C.free:C.ink;if(i===P&&live)c.fillRect(x,y,bw,hh);else{c.strokeStyle=i===mark?C.free:C.dim;c.lineWidth=1;c.strokeRect(x+.5,y+.5,bw-1,hh-1)}}}
  c.globalAlpha=dimA;c.strokeStyle=C.rule;c.lineWidth=1;for(let i=4;i<NS;i+=4){const x=Math.round(LM+i*gw)+.5;c.beginPath();c.moveTo(x,TM);c.lineTo(x,H-BM);c.stroke()}
  c.font='9px '+C.mono;c.textBaseline='middle';c.textAlign='right';
  for(let b=0;b<NB;b++){const ym=TM+(NB-1-b+.5)*gh,m=shown[b]&65535,sh=m?Lib.classes(m).share:null,dr=m?1-cCond:1;
    c.globalAlpha=dimA;c.fillStyle=C.dim;c.fillText(hzLab(Lib.BANDS[b]*base),LM-5,ym);
    c.globalAlpha=dimA*(.12+.5*dr);c.fillRect(LM,ym-(.5+1.5*dr),W-LM-RM,1+3*dr);
    for(let i=0;i<NS;i++){const x=LM+(i+.5)*gw,on=m>>i&1,was=other?other[b]>>i&1:on;
      if(on){const q=S*Math.min(1,.22+.78*Math.sqrt(sh[i]));c.globalAlpha=dimA*(.3+.7*cCond);c.fillStyle=offer&&!was?C.free:C.ink;c.fillRect(x-q/2,ym-q/2,q,q)}
      else if(sh&&sh[i]>.012){const q=S*Math.sqrt(sh[i]);c.globalAlpha=dimA*(.3+.7*cCond)*.7;c.fillStyle=C.dim;c.fillRect(x-q/2,ym-q/2,q,q)}
      if(other&&on!==was){c.globalAlpha=dimA*(offer?1:.7);c.strokeStyle=C.free;c.lineWidth=1.5;const q=S*.8;c.strokeRect(x-q/2,ym-q/2,q,q);c.lineWidth=1}
      else if(turn&&turn[b]>>i&1){c.globalAlpha=dimA;c.strokeStyle=C.ink;c.lineWidth=1;const q=S*.92;c.strokeRect(x-q/2,ym-q/2,q,q)}}}   /* where a turn differs from the kept bar */
  /* the kicks along the bottom, and where the bar has got to */
  c.globalAlpha=dimA;c.fillStyle=C.ink;for(let i=0;i<NS;i+=4)c.fillRect(LM+i*gw,H-BM+4,Math.max(3,gw*.5),4);
  if(live){const x=LM+frac(barPos(ctx.currentTime))*(W-LM-RM);c.fillStyle=offer?C.free:C.ink;c.fillRect(x-.75,TM,1.5,H-TM-2)}
  if(offer){c.globalAlpha=1;c.strokeStyle=C.free;c.lineWidth=3;c.strokeRect(1.5,1.5,W-3,H-3);c.lineWidth=1}
  c.globalAlpha=1;
  const st=$('cstat');st.classList.toggle('on',!!offer);
  const tn=o=>o.t===0?'the turn':'the half-way turn';
  setT(st,!run?'Start sound, then touch the picture to keep an offer.':!pOn?'The bar is switched out.':fl<1500?'Kept.':offer?(offer.t>=0?'An offer for '+tn(offer)+'. Touch to keep it.':'An offer. Touch to keep it.'):grace?(grace.t>=0?'That was an offer for '+tn(grace)+'. Touch to keep it.':'That was an offer. Touch to keep it.'):LL>1?'Bar '+(P+1)+' of '+LL+(TP===0?', the turn.':TP===1?', the half-way turn.':'.')+(cHold?' Hold is on.':''):cHold?'The kept bar. Hold is on.':'The kept bar.')}
''')
# ---------------- painting the controls ----------------
cut("function paintPads(){","function paintEngine(){",r'''function paintPads(){
  setT($('p-lvl-o'),Math.round(pLvl*100)+'%'+(pOn?'':' out'));setT($('ccond-o'),Math.round(cCond*100)+'%');
  setT($('cspread-o'),Math.abs(cSpread)<.02?'clicks':(cSpread>0?'falling, ':'rising, ')+(.25*Math.pow(16,Math.abs(cSpread))).toFixed(1)+'\u00d7');
  setT($('ctune-o'),cTune<.005?'none':Math.round(cTune*100)+'%');setT($('cdrone-o'),Math.round(cDrone*100)+'%');setT($('cbright-o'),cBright>.995?'full':Math.round(cBright*100)+'%');paintCatch()}
function paintCatch(){const LL=loopLen(),cnt=q=>{let n=0;for(const m of q)for(let i=0;i<NS;i++)n+=m>>i&1;return n},n=cnt(cA),k=cnt(cD[0]),k2=cnt(cD[1]);setT($('ccount'),n+(n===1?' hit':' hits')+' in the kept bar. '+(LL>1?'The turn differs in '+k+(k===1?' place':' places')+(LL===8?', the half-way turn in '+k2:'')+'. ':'')+cKeeps+' kept of '+cOffers+' offered.');$('cback').disabled=!cHist.length;$('chold').setAttribute('aria-pressed',cHold)}
function padCtl(){$('p-lvl').value=Math.round(pLvl*1000);$('p-on').checked=pOn;$('ccond').value=Math.round(cCond*1000);$('cspread').value=Math.round((cSpread+1)*500);$('ctune').value=Math.round(cTune*1000);$('cdrone').value=Math.round(cDrone*1000);$('cbright').value=Math.round(cBright*1000)}
''')
rep("engine==='audio'?'The pads run on the audio thread.':engine==='page'?'The pads run '+pg:canThread===true?'The pads are ready to run on the audio thread.':canThread===false?'The pads will run '+pg:''",
    "engine==='audio'?'The bar plays on the audio thread.':engine==='page'?'The bar plays '+pg:canThread===true?'The bar is ready to play on the audio thread.':canThread===false?'The bar will play '+pg:''")
rep("because the audio thread will not load it here. They may stutter while the screen is off.","because the audio thread will not load it here. It may stutter while the screen is off.")
rep("canThread===false?'The bar will play '+pg:'')}","canThread===false?'The bar will play '+pg:'')+(wk?' Bars are made on a thread of their own.':' Bars are made on the page thread.'))}")
rep("setT($('engine'),engine==='audio'","setT($('engine'),(engine==='audio'")
# ---------------- bindings ----------------
cut("pslide('p-lvl',x=>{pLvl=x});\n","$('power').addEventListener('click'",r'''pslide('p-lvl',x=>{pLvl=x});
{const cs=(id,fn)=>$(id).addEventListener('input',ev=>{fn(+ev.target.value);paintOut();touch()});
  cs('ccond',x=>{cCond=x/1000});cs('ctune',x=>{cTune=x/1000});cs('cdrone',x=>{cDrone=x/1000});cs('cbright',x=>{cBright=x/1000});cs('cspread',x=>{const v=x/500-1;cSpread=Math.abs(v)<.04?0:clamp(v,-1,1)})}
$('p-on').addEventListener('change',ev=>{pOn=ev.target.checked;paintOut();touch();texSend()});
$('cback').addEventListener('click',back);
$('chold').addEventListener('click',()=>{cHold=!cHold;paintCatch();touch()});
{const arm=(id,label,again,fn)=>{const b=$(id);let armed=0;b.addEventListener('click',()=>{if(Date.now()-armed>4000){armed=Date.now();b.textContent=again;setTimeout(()=>{if(armed)b.textContent=label},4000);return}armed=0;b.textContent=label;fn()})};
  arm('cnew','Start over','Tap again to start over',()=>startFrom(freshPat()));arm('cbeat','Start from a plain beat','Tap again for the plain beat',()=>startFrom(PLAIN.slice()))}
/* the one gesture: a touch on the picture keeps the bar on offer */
{const go=ev=>{ev.preventDefault();if(!playing&&!userStopped){start();return}keep()};
  ccv.addEventListener('pointerdown',go);ccv.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' ')go(ev)});ccv.addEventListener('contextmenu',ev=>ev.preventDefault())}
''')
cut("    chips('pmodes',MODES,","    chips('orgs',HEADS,","    chips('clenc',LENB,x=>String(x),()=>cLen,i=>setLen(i)),chips('cevery',EVERY,x=>String(x),()=>cEvery,i=>{cEvery=i}),chips('creach',REACH,x=>String(x),()=>cReach,i=>{cReach=i}),\n")
# ---------------- saved state ----------------
rep("pOn,pR,pSh,pLv,pGrid,pSwing,pLen,pLvl,loop:{seg:loopSegs(),taps:loopTaps()},","pOn,pLvl,cPat:cA,cD,cLen,cHist:cHist.slice(-30),cCond,cSpread,cTune,cDrone,cBright,cEvery,cReach,cHold,cKeeps,cOffers,")
rep("const KEY='drifthands.v1';","const KEY='driftcatch.v1';")
rep("if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from the tones and settings of Drift origin, where that page shares this site */",
    "if(x&&x.v===3){s=x;s.hiss=false}}catch(e){}}   /* a first visit starts from the tones and settings of Drift origin, where that page shares this site; its hiss stays out, since the bar brings its own */")
rep("hiss=s.hiss!==false;","hiss=s.hiss===true;")
cut("pOn=s.pOn!==false;if(Array.isArray(s.pR))","loopLoad(s.loop);",
    "pOn=s.pOn!==false;pLvl=num('pLvl',0,1,pLvl);const okPat=q=>Array.isArray(q)&&q.length===NB&&q.every(m=>Number.isInteger(m)&&m>=0&&m<65536),okLoop=l=>Array.isArray(l)&&l.length===8&&l.every(okPat);\n"
    "      cLen=int('cLen',0,LENB.length-1,0);cDrone=num('cDrone',0,1,cDrone);cBright=num('cBright',0,1,cBright);if(okPat(s.cPat))cA=s.cPat.slice();\n"
    "      if(Array.isArray(s.cD)&&s.cD.length===2&&s.cD.every(okPat))cD=s.cD.map(q=>q.slice());else if(okLoop(s.cLoop)){const L=LENB[cLen];cA=s.cLoop[0].slice();cD=[L>1?xorPat(s.cLoop[L-1],cA):zeroPat(),L===8?xorPat(s.cLoop[3],cA):zeroPat()]}   /* a loop from the day each bar had its own pattern: its first bar is kept, and its last becomes the turn */\n"
    "      if(Array.isArray(s.cHist))cHist=s.cHist.map(h=>okPat(h)?{a:h.slice(),d:[zeroPat(),zeroPat()]}:h&&okLoop(h.loop)?{a:h.loop[0].slice(),d:[zeroPat(),zeroPat()]}:h&&okPat(h.a)&&Array.isArray(h.d)&&h.d.length===2&&h.d.every(okPat)?{a:h.a.slice(),d:h.d.map(q=>q.slice())}:null).filter(Boolean).slice(-40);cCond=num('cCond',0,1,cCond);cSpread=num('cSpread',-1,1,cSpread);cTune=num('cTune',0,1,cTune);\n"
    "      cEvery=int('cEvery',0,EVERY.length-1,cEvery);cReach=int('cReach',0,REACH.length-1,cReach);cHold=s.cHold===true;cKeeps=int('cKeeps',0,1e9,0);cOffers=int('cOffers',0,1e9,0);",True)
rep("return'drift-hands-take-'","return'drift-catch-take-'"); rep("indexedDB.open('drift-hands-takes',1)","indexedDB.open('drift-catch-takes',1)")
s=s.replace("title:'Drift hands take '","title:'Drift catch take '")
# ================= markup =================
i=s.index('<div class="pm">'); j=s.index('\n</div>\n',s.index('<div id="pads">\n',i))+8
s=s[:i]+'''<div class="pm"><p id="cstat"></p><span class="cbtn"><button type="button" id="cback">Back</button><button type="button" id="chold" aria-pressed="false">Hold</button></span></div>
<canvas id="catch" tabindex="0" role="button" aria-label="The bar: eight bands up, sixteen steps across. Touch it while an offer plays, or during the bar after, to keep the offer."></canvas>
'''+s[j:]
rep('<div class="idb"><h1>Drift hands</h1><p id="beatline"></p></div>','<div class="idb"><h1>Drift catch</h1><p id="beatline"></p></div>')
rep('<label for="p-lvl">Pads</label>','<label for="p-lvl">Bar</label>')
rep('aria-controls="w-pads">Pads</button>','aria-controls="w-pads">Catch</button>')
win='''<section class="win" id="w-pads" hidden aria-label="Catch">
<div class="win-h"><span>Catch</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">One bar of sound plays round and round in time with the kick. Its spectrum never changes: pink from bottom to top, with a ring at each tone on the square. What changes is when each band arrives. A band that arrives together is a hit. A band that arrives whenever is drone. So every hit is made of drone that is no longer there.</p>
<p class="dim hint">The page plays the kept bar, then a bar with a change: a hit added, taken away, or shifted a step. Touch the picture while the offer plays, or during the bar after it, and the offer becomes the kept bar. Leave it and it is dropped. Nothing else programs the beat.</p>
<div><label class="chk"><input type="checkbox" id="p-on" checked> Bar</label></div>
<p id="ccount" class="mono"></p>
<div class="ctls">
  <div class="ctl"><label for="ccond">Condense</label><output id="ccond-o" for="ccond"></output><input type="range" id="ccond" min="0" max="1000" step="1"><p class="dim hint">The share of each band that keeps to its steps. The rest stays drone. At 0 the whole bar is drone, whatever is kept.</p></div>
  <div class="ctl"><label for="cspread">Spread</label><output id="cspread-o" for="cspread"></output><input type="range" id="cspread" min="0" max="1000" step="1"><p class="dim hint">How long a hit takes to arrive. In the middle it is a click. To the right the low bands fall in pitch, as a struck skin does, and the higher bands burst. To the left every band rises, as a drip does.</p></div>
  <div class="ctl"><label for="ctune">Tuned</label><output id="ctune-o" for="ctune"></output><input type="range" id="ctune" min="0" max="1000" step="1"><p class="dim hint">How much of each band sits on the pitches of the tones. At none the bar is plain pink noise. At full, each hit rings the chord on the square.</p></div>
  <div class="ctl"><label for="cdrone">Drone</label><output id="cdrone-o" for="cdrone"></output><input type="range" id="cdrone" min="0" max="1000" step="1"><p class="dim hint">How loud the drone is: the part of the bar that is not hits. Lower, the hits stand in a quieter bed.</p></div>
  <div class="ctl"><label for="cbright">Bright</label><output id="cbright-o" for="cbright"></output><input type="range" id="cbright" min="0" max="1000" step="1"><p class="dim hint">How much of the drone's top end is let through. At full the drone is pink, with as much in each high octave as in each low one, which the ear takes as hiss. Lower, it turns from hiss to a darker rush. The hits keep all of their top end whatever this is set to.</p></div>
  <div><span id="clen-l">The loop, in bars</span><div class="chips" id="clenc" role="group" aria-labelledby="clen-l"></div><p class="dim hint">The kept bar plays in every bar of the loop, so an offer you keep is heard in the next bar and every bar after. The last bar of the loop is the turn: the kept bar with a few changes of its own. A loop of eight has a lesser turn at bar four as well. Now and then an offer is for a turn, and the line above the picture says so. The small boxes over the picture are the bars of the loop, with the turns standing taller, and in a turn the changed places are ringed.</p></div>
  <div><span id="cevery-l">An offer every, in bars</span><div class="chips" id="cevery" role="group" aria-labelledby="cevery-l"></div><p class="dim hint">At 2 the kept bar and an offer take turns. At 8 the kept bar plays seven times between offers.</p></div>
  <div><span id="creach-l">Changes in an offer</span><div class="chips" id="creach" role="group" aria-labelledby="creach-l"></div><p class="dim hint">How far an offer is from the kept bar. One change is a small step; four is a leap.</p></div>
</div>
<p class="dim hint">In the picture a square is the share of its band that lands on that step, so a band with one hit shows one large square and a band with eight shows eight small ones. Hits spaced evenly can be had whole. Any other rhythm leaks, and the leak shows as small grey squares: quieter hits that were not asked for. Blue marks what an offer changes.</p>
<div class="acts"><button id="cnew" type="button">Start over</button><button id="cbeat" type="button">Start from a plain beat</button></div>
<p class="dim hint">Start over goes back to drone with a single hit. Start from a plain beat puts a low hit on steps 1 and 9, a mid hit on 5 and 13 and a high hit on the four off-beats, so the sliders have a kit to work on at once. Back, beside the picture, returns to the bar kept before either.</p>
</section>
'''
i=s.index('<section class="win" id="w-pads"'); j=s.index('</section>\n',i)+11; s=s[:i]+win+s[j:]
# ---------------- styles ----------------
rep("/* this page keeps the square and the four pads on one screen: a small top row, a square that gives up height when the screen is short, the pads, and the bar */",
    "/* this page keeps the square and the picture of the bar on one screen: a small top row, a square that gives up height when the screen is short, the picture, and the row of buttons */")
cut(".pm{display:flex;","#pmode-h{text-align:right;line-height:1.15}\n",".pm{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:8px;min-height:38px}\n#cstat{margin:0;line-height:1.2}\n#cstat.on{font-weight:bold;color:var(--free)}\n.cbtn{display:inline-flex;gap:6px;flex:none}\n.cbtn button{min-height:36px;padding:4px 12px}\n.mono{font:14px var(--mono);font-variant-numeric:tabular-nums}\n",True)
cut("#pads{display:grid;",".pv>button{min-height:34px;padding:4px 9px;font-size:15px}\n","#catch{display:block;width:100%;height:244px;height:max(244px,min(380px,calc(100vh - 184px - min(calc(100vw - 32px),448px,max(210px,calc(100vh - 428px))))));height:max(244px,min(380px,calc(100dvh - 184px - min(calc(100vw - 32px),448px,max(210px,calc(100dvh - 428px))))));margin-top:6px;border:1px solid var(--ink);touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none;cursor:pointer}\n",True)
rep(":root{/* plan: Drift hands. The same plain page as Drift field.",":root{/* plan: Drift catch. The same plain page as Drift field.")
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift catch is a touch instrument for a phone that grows a drum beat out of a drone. One bar of sound with a fixed spectrum, tuned to the tones on a grid of small-number pitch ratios, '
     'plays in time with a steady low kick. Where a band of it arrives together there is a hit; the rest is drone. The page offers a bar with one change, and a touch keeps it. '
     'Condense, spread and tuning sliders, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift catch</title>',s,count=1)
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
for w in ['padLive','lpOn','lpTaps','loopSend','liveSend','fromEngine','PADS[','GRIDS','LENS','MODES','pGrid','pSwing','pLen','pMode','pR[','pSh','pLv[','padPat','drawPads','setLen','wipe(','pcv','barSteps','Drift hands','drift-hands','pmode','plens','pgrids','pswing','pclear']:
    if w in s: print('  still mentions',w,s.count(w))
