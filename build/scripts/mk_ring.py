# Drift ring: Drift fuzz (the square, tones, guitars, kick) with the caught bar replaced by drums on a giant Euclidean ring with three nested epicycles, and a knocking kick. Built from the Drift fuzz page.
import re
src='/home/claude/drift-fuzz/index.html'; p='/home/claude/drift-ring/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
# ---------------- the engine ----------------
i=s.index('/*PADS<*/')+len('/*PADS<*/'); j=s.index('/*>PADS*/'); s=s[:i]+'\n'+open('/home/claude/scripts/ring_v1.js',encoding='utf-8').read().rstrip()+'\n'+s[j:]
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
let rOn=true,rMode=0,rLvl=.7,rEject=.4,rPull=.65,rSwing=.58,rHold=false,rSel=1,rAll=false,rView=0,rTouch=null,rD=1,kKind=1,rKey='',ringPoll=null,rGrit=.3,smpKey='',smpBase=0,smpGen=0,smpTimer=0,RG=[[64,11,0,0],[16,9,2,0],[12,5,0,5],[10,3,0,7]];
const RNAME=['Skin','Shake','Wood','Snap'],RSTEPS=[[32,48,64,96,128],[3,4,5,6,7,8,9,10,12,14,16,20,24,32]],rList=()=>RSTEPS[rSel?1:0],
  fold=(f,lo)=>{if(!(f>0))return lo;while(f<lo)f*=2;while(f>=2*lo)f/=2;return f},rName=i=>RG[i][3]?'Catch '+RG[i][3]:RNAME[i];
/* what the engine is told. The skin is tuned to the lowest tone on the square and the wood to the highest, each brought into its own octave */
function ringP(){const fs=dots.map(fOf),lo=fs.length?Math.min(...fs):base,hi=fs.length?Math.max(...fs):base;
  return{on:playing&&rOn,level:2.2*rLvl*rLvl,kick:playing&&kOn&&kKind===1,klev:1.3*kLvl*kLvl,kf:kf(),mode:rMode,eject:rEject,pull:rPull,swing:rSwing,hold:rHold||!!rTouch,lo:fold(lo,95),hi:fold(hi,720),grit:rGrit,sb:smpBase?base/smpBase:1}}
/* a ring that plays one of Drift catch's hits: the page has that page's own maker put the whole of one band's energy into a single hit, tuned to the tones as they stand, cuts the hit out and hands it to the engine.
   It is made again, a moment after things settle, when the tones, the base, Tuned or Spread change */
function smpTick(){const need=[...new Set(RG.map(q=>q[3]).filter(b=>b>0))].sort();if(!need.length||!texPost)return;
  const key=need.join(',')+'|'+[aDiv<0?div:aDiv,aHpb<0?kHpb:aHpb,Math.round(Math.log2(base)*6),cSpread.toFixed(3),cTune.toFixed(3),dots.map(d=>valOf(d.c).toFixed(5)+'x'+Math.round(d.vol*8)).join(' ')].join('|');
  if(key===smpKey)return;smpKey=key;clearTimeout(smpTimer);const gen=++smpGen;
  smpTimer=setTimeout(async()=>{const made=base;
    for(const b of need){const pat=new Array(8).fill(0);pat[b-1]=1;const o=spec(pat);o.cond=1;o.drone=0;o.bright=1;const t=await mkTab(o);if(gen!==smpGen||!t||!texPost)return;
      const N=t.L.length,rate=N/o.T,pre=Math.round(.006*rate),len=Math.min(N-pre-1,Math.round(.7*rate))+pre,L=new Float32Array(len),R=new Float32Array(len);let pk=1e-9;
      for(let i=0;i<len;i++){const j=(i-pre+N)%N;L[i]=t.L[j];R[i]=t.R[j];pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]))}for(let i=0;i<len;i++){L[i]/=pk;R[i]/=pk}
      smpBase=made;const m={smp:{b,L,R,rate,pre,len}};if(engine==='audio'&&texNode&&texNode.port)texNode.port.postMessage(m,[L.buffer,R.buffer]);else texPost(m)}
    rKey=''},350)}
function ringTick(){if(ringPoll)ringPoll();if(!texPost)return;smpTick();const q=ringP(),key=JSON.stringify([q,RG,kKind]);if(key===rKey)return;rKey=key;texPost({rings:RG});texSend();
  if(kickBus)kickBus.gain.setTargetAtTime(kKind===1?0:1,ctx.currentTime,.02)}
function ringMsg(list){for(const m of list)if(m&&m.d!=null)rD=m.d;paintRing()}
function paintRing(){const q=RG[rSel];setT($('r-snd-o'),q[3]?'Catch '+q[3]+', '+Math.round(Lib.BANDS[q[3]-1]*base)+' to '+Math.round(Lib.BANDS[q[3]]*base)+' Hz':RNAME[rSel]);setT($('r-grit-o'),Math.round(rGrit*100)+'%');setT($('r-tune-o'),Math.round(cTune*100)+'%');setT($('r-spread-o'),String(Math.round(cSpread*100)));
  document.querySelectorAll('#rselc button').forEach((b,i)=>{if(i<4)setT(b,rName(i))});setT($('r-hits-o'),q[1]+' of '+q[0]);setT($('r-steps-o'),q[0]+(q[0]%16?'':', '+q[0]/16+(q[0]===16?' bar':' bars')));setT($('r-turn-o'),String(q[2]));
  setT($('r-eject-o'),Math.round(rEject*100)+'% a lap');setT($('r-pull-o'),Math.round(rPull*100)+'% in');setT($('r-swing-o'),Math.round(rSwing*100)+'%');setT($('r-lvl-o'),Math.round(rLvl*100)+'%'+(rOn?'':' out'));
  setT($('rstat'),!rOn?'The drums are switched out.':'In '+rName(rD)+(rMode?' \u00b7 alone':rD?' \u00b7 '+(rD+1)+' deep':' \u00b7 the giant ring')+(rHold?' \u00b7 held':''));
  setT($('rview'),rView?'Rings':'Lanes');$('rhold').setAttribute('aria-pressed',rHold)}
function ringCtl(){const q=RG[rSel],l=rList();$('rmixA').hidden=rAll;$('rmixB').hidden=!rAll;$('r-snd').value=Math.round(1000*q[3]/8);$('r-grit').value=Math.round(rGrit*1000);$('r-tune').value=Math.round(cTune*1000);$('r-spread').value=Math.round((cSpread+1)*500);$('r-hits').value=Math.round(1000*q[1]/q[0]);$('r-steps').value=Math.round(1000*Math.max(0,l.indexOf(q[0]))/(l.length-1));$('r-turn').value=Math.round(1000*q[2]/Math.max(1,q[0]-1));
  $('r-eject').value=Math.round(rEject*1000);$('r-pull').value=Math.round(rPull*1000);$('r-swing').value=Math.round((rSwing-.5)*4000);$('r-lvl').value=Math.round(rLvl*1000)}
/* The picture, and what a finger does on it. The four rings are drawn one inside the other, the giant one outermost, and they turn like records under one needle at the top:
   a hit sounds as its dot comes under the needle. The lit rings are the ones sounding. Lanes draws the same four as rows, the giant one on top, each with its own moving line.
   A finger on a ring strikes that ring's sound at once and brings the rhythm to it, where it stays while the finger is down. Sliding in or out goes from ring to ring.
   Winding round the centre (or, in lanes, sliding along the row) adds hits to the ring or takes them away, one for each step of the ring passed */
const RB=[1,.77,.54,.31],ringK=()=>ctx&&playing&&ctx.state==='running'?beatPos(ctx.currentTime)*hpNow():0;
function ringAt(ev){const cv=$('ringc'),b=cv.getBoundingClientRect(),x=ev.clientX-b.left,y=ev.clientY-b.top,W=b.width,H=b.height;
  if(rView){const i=Math.floor(4*y/H);return i<0||i>3||x<0||x>W?null:{i,u:x/W}}
  const r=Math.hypot(x-W/2,y-H/2)/(Math.min(W,H)/2-4);if(r>1.06)return null;let i=3;for(let k=0;k<3;k++)if(r>RB[k+1]){i=k;break}return{i,u:Math.atan2(y-H/2,x-W/2)/6.283185307}}
function ringGrab(q){rD=q.i;rSel=q.i;rAll=false;if(!rOn)rOn=true;if(texPost){texSend();texPost({go:q.i,tap:q.i})}paintCtl();paintRing()}
function ringDown(ev){const q=ringAt(ev);if(!q)return;try{ev.currentTarget.setPointerCapture(ev.pointerId)}catch(e){}rTouch={id:ev.pointerId,i:q.i,u:q.u,acc:0};ringGrab(q);ev.preventDefault()}
function ringDrag(ev){if(!rTouch||ev.pointerId!==rTouch.id)return;const q=ringAt(ev);if(!q)return;
  if(q.i!==rTouch.i){rTouch.i=q.i;rTouch.u=q.u;rTouch.acc=0;ringGrab(q);return}
  let du=q.u-rTouch.u;if(!rView){if(du>.5)du-=1;if(du<-.5)du+=1}rTouch.u=q.u;rTouch.acc+=du;
  const g=RG[q.i],per=Math.max(1/g[0],rView?.04:1/36),n=Math.trunc(rTouch.acc/per);if(!n)return;rTouch.acc-=n*per;const k=clamp(g[1]+n,0,g[0]);if(k!==g[1]){g[1]=k;paintCtl();paintRing();touch()}}
function ringUp(ev){if(rTouch&&ev.pointerId===rTouch.id){rTouch=null;if(texPost)texPost({stay:1});paintRing();touch()}}
function ringDraw(){const cv=$('ringc');if(!cv||!cv.offsetParent)return;const r=cv.getBoundingClientRect(),dp=Math.min(3,window.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dp)),h=Math.max(1,Math.round(r.height*dp));
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}const g=cv.getContext('2d'),W=r.width,H=r.height,TAU=6.283185307;g.setTransform(dp,0,0,dp,0,0);g.globalAlpha=1;g.fillStyle=C.paper||'#fff';g.fillRect(0,0,W,H);
  const K=ringK(),run=K>0;g.font='11px ui-monospace,Menlo,Consolas,monospace';g.textBaseline='middle';
  for(let i=0;i<4;i++){const N=RG[i][0],k=Math.min(RG[i][1],N),rot=RG[i][2],live=rOn&&(rMode?i===rD:i<=rD),here=rOn&&i===rD,held=here&&rTouch&&rTouch.i===i,pos=frac(4*K/N)*N,tint=held?.34:here?.2:live?.09:0;
    if(rView){const y0=i*H/4,lh=H/4,cw=W/N;
      if(tint){g.globalAlpha=tint;g.fillStyle=C.free;g.fillRect(0,y0+1,W,lh-2);g.globalAlpha=1}g.strokeStyle=live?C.ink:C.rule;g.lineWidth=here?2:1;g.strokeRect(.5,y0+1.5,W-1,lh-3);
      if(N<=32){g.fillStyle=C.rule;for(let j=0;j<N;j++){g.beginPath();g.arc((j+.5)*cw,y0+lh/2,1.2,0,TAU);g.fill()}}
      for(let j=0;j<k;j++){const st=(Math.floor(j*N/k)+rot)%N,on=run&&live&&st===Math.floor(pos);g.fillStyle=on?C.free:live?C.ink:C.dim;g.beginPath();g.arc((st+.5)*cw,y0+lh/2,on?7:j?3.2:4.6,0,TAU);g.fill()}
      if(run){g.strokeStyle=C.ink;g.globalAlpha=live?.9:.3;g.lineWidth=1.5;g.beginPath();g.moveTo(pos*cw,y0+3);g.lineTo(pos*cw,y0+lh-3);g.stroke();g.globalAlpha=1}
      g.textAlign='left';g.fillStyle=live?C.ink:C.dim;g.fillText(rName(i),6,y0+11);continue}
    const cx=W/2,cy=H/2,M=Math.min(W,H)/2-4,ro=RB[i]*M,ri=i<3?RB[i+1]*M:0,rm=i<3?(ro+ri)/2:ro*.66;
    if(tint){g.globalAlpha=tint;g.fillStyle=C.free;g.beginPath();g.arc(cx,cy,ro,0,TAU);if(ri)g.arc(cx,cy,ri,0,TAU,true);g.fill('evenodd');g.globalAlpha=1}
    g.strokeStyle=live?C.ink:C.rule;g.lineWidth=here?2:1;g.beginPath();g.arc(cx,cy,ro-.5,0,TAU);g.stroke();
    /* the ring turns clockwise under the needle: a step still to come sits to the needle's left */
    const ang=st=>-TAU/4-TAU*(((st-pos)%N+N)%N)/N;
    if(N<=32){g.fillStyle=C.rule;for(let j=0;j<N;j++){const a=ang(j);g.beginPath();g.arc(cx+rm*Math.cos(a),cy+rm*Math.sin(a),1.2,0,TAU);g.fill()}}
    for(let j=0;j<k;j++){const st=(Math.floor(j*N/k)+rot)%N,a=ang(st),on=run&&live&&st===Math.floor(pos);g.fillStyle=on?C.free:live?C.ink:C.dim;g.beginPath();g.arc(cx+rm*Math.cos(a),cy+rm*Math.sin(a),on?7:j?3.2:4.6,0,TAU);g.fill()}
    g.textAlign='center';g.lineWidth=4;g.strokeStyle=C.paper||'#fff';g.strokeText(rName(i),cx,i<3?cy+rm:cy);g.fillStyle=live?C.ink:C.dim;g.fillText(rName(i),cx,i<3?cy+rm:cy)}
  if(!rView){const cx=W/2,cy=H/2,M=Math.min(W,H)/2-4;g.strokeStyle=C.ink;g.globalAlpha=.75;g.lineWidth=1.5;g.beginPath();g.moveTo(cx,cy-M-3);g.lineTo(cx,cy-RB[3]*M*.42);g.stroke();g.globalAlpha=1;
    /* what a finger does, in the corners the rings leave free */
    g.fillStyle=C.dim;g.textAlign='left';g.fillText('touch: strike',4,9);g.fillText('and hold',4,22);g.fillText('slide in:',4,H-22);g.fillText('more rings',4,H-9);g.textAlign='right';g.fillText('wind round:',W-4,9);g.fillText('more hits',W-4,22)}}
function build(){""")
rep("function paintOut(){paintFuzz();","function paintOut(){paintFuzz();paintRing();"); rep("function paintCtl(){fuzzCtl();","function paintCtl(){fuzzCtl();ringCtl();")
rep("slide('base',x=>{base=baseTo(x);paintList();texSend()});",
r"""slide('r-snd',x=>{RG[rSel][3]=Math.round(x*8)});slide('r-grit',x=>{rGrit=x});slide('r-tune',x=>{cTune=x});slide('r-spread',x=>{cSpread=2*x-1});
slide('r-hits',x=>{const q=RG[rSel];q[1]=Math.round(x*q[0])});slide('r-steps',x=>{const q=RG[rSel],l=rList();q[0]=l[Math.round(x*(l.length-1))];q[1]=Math.min(q[1],q[0]);q[2]=Math.min(q[2],q[0]-1);ringCtl()});
slide('r-turn',x=>{const q=RG[rSel];q[2]=Math.round(x*(q[0]-1))});slide('r-eject',x=>{rEject=x});slide('r-pull',x=>{rPull=x});slide('r-swing',x=>{rSwing=.5+.25*x});slide('r-lvl',x=>{rLvl=x});
$('rhold').addEventListener('click',()=>{rHold=!rHold;paintRing()});$('rview').addEventListener('click',()=>{rView=rView?0:1;paintRing();touch()});
{const cv=$('ringc');cv.addEventListener('pointerdown',ringDown);cv.addEventListener('pointermove',ringDrag);cv.addEventListener('pointerup',ringUp);cv.addEventListener('pointercancel',ringUp)}
slide('base',x=>{base=baseTo(x);paintList();texSend()});""")
rep("    chips('orgs',HEADS,x=>x[1],","    chips('kkindc',['Thump','Knock'],x=>x,()=>kKind,i=>{kKind=i}),chips('rmodec',['Off','Nested','Alone'],x=>x,()=>rOn?rMode+1:0,i=>{if(i)rMode=i-1;rOn=!!i}),chips('rselc',RNAME.concat(['All']),x=>x,()=>rAll?4:rSel,i=>{if(i===4)rAll=true;else{rAll=false;rSel=i}}),\n    chips('orgs',HEADS,x=>x[1],")
rep('gTone=.6,gLvl=.55,','gTone=.6,gLvl=.45,')
# ---------------- saved state ----------------
rep("const KEY='driftfuzz.v1';","const KEY='driftring.v1';")
rep("const snap=()=>({v:3,win:winOpen,hints,tonesLvl,","const snap=()=>({v:3,win:winOpen,hints,tonesLvl,rOn,rMode,rLvl,rEject,rPull,rSwing,rSel,RG,kKind,rGrit,rView,")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcatch.v1')","  try{const raw=localStorage.getItem('driftring.v1');if(raw&&raw.indexOf('PL')>0&&!localStorage.getItem('driftstrike.v1'))localStorage.setItem('driftstrike.v1',raw)}catch(e){}   /* places and the rest that the newer page saved under this name are handed on to Drift strike before this page saves over them */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftfuzz.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from Drift fuzz as it was left, where that page shares this site */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcatch.v1')")
rep("    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);",
"    rOn=s.rOn!==false;rMode=s.rMode===1?1:0;rLvl=num('rLvl',0,1,rLvl);rEject=num('rEject',0,1,rEject);rPull=num('rPull',0,1,rPull);rSwing=num('rSwing',.5,.75,rSwing);rSel=idx('rSel',RNAME,rSel);kKind=s.kKind===0?0:1;rGrit=num('rGrit',0,1,rGrit);rView=s.rView===1?1:0;\n"
"    if(Array.isArray(s.RG)&&s.RG.length===4&&s.RG.every(q=>Array.isArray(q)&&q.length>=3&&q.every(Number.isFinite)))RG=s.RG.map((q,i)=>{const l=RSTEPS[i?1:0],N=l.includes(q[0])?q[0]:RG[i][0];return[N,clamp(Math.round(q[1]),0,N),clamp(Math.round(q[2]),0,N-1),q.length>3&&q[3]<=8?clamp(Math.round(q[3]),0,8):RG[i][3]]});\n"
"    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);")
rep("return'drift-fuzz-take-'","return'drift-ring-take-'"); rep("indexedDB.open('drift-fuzz-takes',1)","indexedDB.open('drift-ring-takes',1)"); rep("title:'Drift fuzz take '","title:'Drift ring take '")
# ================= markup =================
rep('<h1>Drift fuzz</h1>','<h1>Drift ring</h1>')
rep('aria-controls="w-pads">Catch</button>','aria-controls="w-pads">Ring</button>')
rep('<div class="pm"><p id="cstat"></p>','<div class="pm"><p id="rstat" aria-live="polite"></p><span class="cbtn"><button type="button" id="rview">Lanes</button><button type="button" id="rhold" aria-pressed="false">Hold</button></span></div>\n<canvas id="ringc" tabindex="0" role="button" aria-label="The four rings of the drums, the giant one outermost. Touch a ring to strike its sound and bring the rhythm to it; it stays while the finger is down. Slide in or out to another ring. Wind round the centre for more hits on the ring, or back for fewer."></canvas>\n<div class="pm" id="oldpm"><p id="cstat"></p>')
rep('<label for="p-lvl">Bar</label>','<label for="r-lvl">Drums</label><input id="r-lvl" type="range" min="0" max="1000" step="1"><output id="r-lvl-o" for="r-lvl"></output>\n  <label for="p-lvl">Bar</label>')
rep('<div><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label></div>','<div class="krow"><label class="chk"><input type="checkbox" id="k-on" checked> Kick</label><span class="chips" id="kkindc" role="group" aria-label="The kick\'s sound"></span></div><p class="dim hint">Thump is the long, soft, low one. Knock is short, round and dry, with a quick fall in pitch at its front, and every second one a little softer.</p>')
win='''<section class="win" id="w-pads" hidden aria-label="Ring">
<div class="win-h"><span>Ring</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">Four rings of steps turn together, sixteen steps to a bar: a giant one, and three smaller ones nested in it, each carried round on the hand of the one outside it. Each holds a Euclidean rhythm, its hits spread as evenly round it as its steps allow, and each has its own instrument: a low skin, a shaker, a block of wood, a snap. The rhythm is at some depth in the nest. It stays a lap at least, then may be thrown a ring further in or back out.</p>
<p class="dim hint">The picture under the square shows the four rings turning under a needle; a hit sounds as its dot comes under it, and the lit rings are the ones sounding. Touch a ring: its sound is struck at once and the rhythm comes to it, and stays while your finger is down and for two bars after. Slide in or out for more rings or fewer. Wind round the centre for more hits on the ring under your finger, or back for fewer. Lanes shows the same as four rows.</p>
<div class="gz">
  <span id="rm-l">Drums</span><div class="chips" id="rmodec" role="group" aria-labelledby="rm-l"></div>
  <div class="chips" id="rselc" role="group" aria-label="Which ring the sliders set, or all of them" style="grid-column:1/3"></div>
</div>
<p class="dim hint">Nested: every ring sounds, from the giant one in to the one the rhythm is in, so deeper is fuller. Alone: only the ring it is in. The second row chooses what the sliders set: one ring, or All for what the rings share.</p>
<div class="mix" id="rmixA" role="group" aria-label="The chosen ring">
  <label for="r-snd">Sound</label><input id="r-snd" type="range" min="0" max="1000" step="1"><output id="r-snd-o" for="r-snd"></output>
  <label for="r-hits">Hits</label><input id="r-hits" type="range" min="0" max="1000" step="1"><output id="r-hits-o" for="r-hits"></output>
  <label for="r-steps">Steps</label><input id="r-steps" type="range" min="0" max="1000" step="1"><output id="r-steps-o" for="r-steps"></output>
  <label for="r-turn">Turn</label><input id="r-turn" type="range" min="0" max="1000" step="1"><output id="r-turn-o" for="r-turn"></output>
</div>
<p class="dim hint">Sound, at the left, is the ring's own instrument. Further right it is one of Drift catch's hits: a burst of noise in one of eight bands, low to high, that rings on at the pitches of your tones. Hits, Steps and Turn are how many hits, spread over how many steps, turned how far round.</p>
<div class="mix" id="rmixB" role="group" aria-label="All the rings" hidden>
  <label for="r-eject">Eject</label><input id="r-eject" type="range" min="0" max="1000" step="1"><output id="r-eject-o" for="r-eject"></output>
  <label for="r-pull">Pull</label><input id="r-pull" type="range" min="0" max="1000" step="1"><output id="r-pull-o" for="r-pull"></output>
  <label for="r-swing">Swing</label><input id="r-swing" type="range" min="0" max="1000" step="1"><output id="r-swing-o" for="r-swing"></output>
  <label for="r-grit">Grit</label><input id="r-grit" type="range" min="0" max="1000" step="1"><output id="r-grit-o" for="r-grit"></output>
  <label for="r-tune">Tuned</label><input id="r-tune" type="range" min="0" max="1000" step="1"><output id="r-tune-o" for="r-tune"></output>
  <label for="r-spread">Spread</label><input id="r-spread" type="range" min="0" max="1000" step="1"><output id="r-spread-o" for="r-spread"></output>
</div>
<p class="dim hint">Eject is the chance, each lap, that the rhythm is thrown out of the ring it is in; a ring longer than two bars is asked every two bars. Pull is how often that throw goes further in, not back out. Swing plays every second step late: 50% is straight, 66% a triplet feel. Grit is the old sampler from Drift screw, on the drums and the Knock kick together: fewer bits, a coarser clock, some drive. Tuned and Spread shape the hits from Drift catch as they did there: how strongly they ring at your tones, and whether a hit arrives all at once (0), falls in pitch (above 0), or rises (below).</p>
</section>
<section class="win" id="w-oldcatch" hidden aria-hidden="true">'''
rep('<section class="win" id="w-pads" hidden aria-label="Catch">',win)
m=re.search(r'#catch\{[^}]*\}',s); assert m
i=s.index('</style>'); s=s[:i]+m.group(0).replace('#catch','#ringc')+'\n#ringc{margin-top:4px;touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none}\n#catch,#oldpm,#p-lvl,#p-lvl-o,label[for=p-lvl]{display:none!important}\n#rstat{margin:0;line-height:1.2}\n.krow{display:flex;align-items:center;gap:6px}.krow .chips{margin:0}.krow .chk{margin-right:8px}\n#w-pads{padding-bottom:10px}#w-pads .mix{margin-top:6px}.mix[hidden]{display:none!important}#w-pads .mix input{height:29px}\n@media (max-height:680px){#w-pads .mix input{height:24px}#w-pads{padding-bottom:6px}}\n'+s[i:]
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift ring is a touch instrument for a phone: drone tones on a grid of pitch ratios, two simulated shoegaze guitars, and drums on a giant Euclidean ring with three smaller rings nested in it, each ring with its own rhythm and its own instrument. '
     'The rhythm is caught in one ring for a few laps and then thrown further in or back out, by a chance you set; a touch sends it to a ring or holds it there. '
     'Any ring can play a hit from Drift catch. A short, round, dry kick in the manner of minimal techno, swing, grit, just intonation, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift ring</title>',s,count=1)
import os; os.makedirs('/home/claude/drift-ring',exist_ok=True)
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
