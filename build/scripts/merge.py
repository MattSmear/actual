# Build Drift textures = the whole Drift + drums page + the hit stream, on one clock.
import re
dd=open('/home/claude/drift-drums/index.html',encoding='utf-8').read()
tx=open('/home/claude/scripts/keep/textures-only.html',encoding='utf-8').read()
s=dd
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)

# ---- the engine, taken from the textures-only page, with a clock it is told about ----
a=tx.index('/*HITS<*/')+9; b=tx.index('/*>HITS*/'); H=tx[a:b].strip('\n')
def hrep(x,y):
    global H
    assert H.count(x)==1,(x[:90],H.count(x)); H=H.replace(x,y)
hrep("set(o){for(const k in o)this.p[k]=o[k];this.dirty=true}",
     "/* a clock change comes with the moment it takes hold, so the stream and the oscillators change together */\n  set(o){for(const k in o){if(k==='clock')this.pend=o.clock;else{this.p[k]=o[k];if(k==='tref')this.clocked=true}}this.dirty=true}")
hrep("this.stepDur=.145;this.comp=1;this.lam=0;this.was=false;this.fired=0;this.stolen=0}",
     "this.stepDur=.145;this.comp=1;this.lam=0;this.was=false;this.fired=0;this.stolen=0;this.pend=null;this.clocked=false}")
hrep("plan(t0){\n    const p=this.p;this.dirty=false;","plan(t0,on){\n    const p=this.p;this.dirty=false;")
hrep("if(!p.on){this.pT.length=this.pK.length=this.pU.length=0;this.was=false;return}","if(!on){this.pT.length=this.pK.length=this.pU.length=0;this.was=false;return}")
hrep("    if(this.dirty||p.on!==this.was)this.plan(t0);\n    if(p.on){",
     "    if(this.pend&&t1>this.pend.at){p.tref=this.pend.tref;p.fb=this.pend.fb;this.pend=null;this.clocked=true;this.dirty=true}\n    const on=p.on&&this.clocked;\n    if(this.dirty||on!==this.was)this.plan(t0,on);\n    if(on){")
hrep("/* One stream of short hits. The same code runs on the audio thread (a worklet) and, where that will not load, on the page thread.",
     "/* The textures: one stream of short hits. The same code runs on the audio thread (a worklet) and, where that will not load, on the page thread.")

# ---- head ----
rep('<title>Drift + drums</title>','<title>Drift textures</title>')
s,n=re.subn(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Drift textures is a touch-pad drone, drum and texture instrument for a phone. A steady low sine kick thumps at a beat that is the base pitch many octaves down. You touch a square to place tones that swell in ratio with the kick. A stream of short hits on a Euclidean rhythm, locked to the kick, runs from rain to a sizzle to a drum break, and a ring shows its pattern. It has FM, reverb and hiss, a listener you can move, and recording. A plain black-on-white page. Also a drone maker, Euclidean drum machine, ambient techno toy.">',s); assert n==1
rep('<h1>Drift + drums</h1>','<h1>Drift textures</h1>')
rep('<p class="lede">A steady thump, and tones that swell in ratio with it. The beat is the base pitch, many octaves down. Touch the square to place a tone.</p>',
    '<p class="lede">A steady thump, tones that swell in ratio with it, and a stream of hits on a Euclidean rhythm. The beat is the base pitch, many octaves down. Touch the square to place a tone.</p>')

# ---- the textures section, after Drums ----
TEXHTML='''<style>
#ring{display:block;width:100%;max-width:300px;aspect-ratio:1;margin:6px auto 0}
#patline,#texline{font:14px/1.5 var(--mono);font-variant-numeric:tabular-nums;white-space:pre-wrap;overflow-wrap:anywhere}
#patline{text-align:center}
</style>
<p class="sub">Textures</p>
<p class="dim">One stream of short hits, locked to the kick: rain, a sizzle, a drum break, and what lies between.</p>
<div><label class="chk"><input type="checkbox" id="t-on" checked> Textures</label></div>
<div><span id="pre-l">Start from</span><div class="chips" id="pres" role="group" aria-labelledby="pre-l"></div></div>
<canvas id="ring" role="img" aria-label="The pattern, drawn as a ring of steps."></canvas>
<p id="patline"></p>
<p id="texline"></p>
<p class="dim">The ring is one turn of the pattern, starting at the top. Filled dots are hits: large is low, small is high. The marks outside the ring are the kicks.</p>
<div class="ctls">
  <div class="ctl"><label for="grid">Grid</label><output id="grid-o" for="grid"></output><input type="range" id="grid" min="0" max="17" step="1"><p class="dim">How finely one kick interval is cut into steps. Past about 32 steps a kick, a strict pattern stops being a rhythm and becomes a buzz, or with Ring up, a tone in tune with the base.</p></div>
  <div class="ctl"><label for="hits">Hits</label><output id="hits-o" for="hits"></output><input type="range" id="hits" min="0" max="16" step="1"><p class="dim">How many steps of the pattern sound. They are spread as evenly as the steps allow.</p></div>
  <div class="ctl"><label for="steps">Steps</label><output id="steps-o" for="steps"></output><input type="range" id="steps" min="1" max="32" step="1"><p class="dim">How many steps before the pattern repeats.</p></div>
  <div class="ctl"><label for="phase">Phase</label><output id="phase-o" for="phase"></output><input type="range" id="phase" min="0" max="15" step="1"><p class="dim">Which step the pattern starts on. It turns the ring against the kick.</p></div>
  <div class="ctl"><label for="loose">Loose</label><output id="loose-o" for="loose"></output><input type="range" id="loose" min="0" max="1000" step="1"><p class="dim">At 0% every hit sits on its step. At 100% hits fall by chance, as many a second as the pattern would give.</p></div>
  <div class="ctl"><label for="size">Size</label><output id="size-o" for="size"></output><input type="range" id="size" min="0" max="1000" step="1"><p class="dim">Small is a short bright tick. Large is a long low drum.</p></div>
  <div class="ctl"><label for="variety">Variety</label><output id="variety-o" for="variety"></output><input type="range" id="variety" min="0" max="1000" step="1"><p class="dim">How unlike each other the hits are. On the pattern it sorts them into low, middle and high. Hits that fall by chance get many small and a few large.</p></div>
  <div class="ctl"><label for="ringk">Ring</label><output id="ringk-o" for="ringk"></output><input type="range" id="ringk" min="0" max="1000" step="1"><p class="dim">Noise at one end, pitch at the other. The pitches are the base, its fifth and their octaves.</p></div>
  <div class="ctl"><label for="t-lvl">Texture level</label><output id="t-lvl-o" for="t-lvl"></output><input type="range" id="t-lvl" min="0" max="1000" step="1"></div>
</div>

'''
rep('<p class="sub">Tones</p>',TEXHTML+'<p class="sub">Tones</p>')
rep('\n</main>','<p class="dim" id="engine" style="margin-top:22px"></p>\n\n</main>')

# ---- script: the engine class and its state ----
rep("const setT=(el,s)=>{if(el.textContent!==s)el.textContent=s};\n",
    "const setT=(el,s)=>{if(el.textContent!==s)el.textContent=s};\n/*HITS<*/\n"+H+"\n/*>HITS*/\n"
    "/* the same class, handed to the audio thread as text */\n"
    "const WORKLET=Hits.toString()+\"\\nregisterProcessor('hits',class extends AudioWorkletProcessor{constructor(){super();this.h=new Hits(sampleRate);this.port.onmessage=e=>this.h.set(e.data)}process(i,o){const c=o[0];if(c&&c.length>1)this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate);return true}});\";\n")
rep("let kOn=true,kLvl=.7,kOct=2,kHpb=1;\n",
    "let kOn=true,kLvl=.7,kOct=2,kHpb=1;\n"
    "/* textures: grid is steps per kick; hits, steps and phase make the Euclidean rhythm */\n"
    "const GR=[[1,4],[1,2],[1,1],[2,1],[3,1],[4,1],[6,1],[8,1],[12,1],[16,1],[24,1],[32,1],[64,1],[128,1],[256,1],[512,1],[1024,1],[2048,1]];\n"
    "const grTxt=i=>{const[a,b]=GR[i];return b>1?'1 step in '+b+' kicks':a===1?'1 step a kick':a+' steps a kick'};\n"
    "const PRE=[['Rain',{g:13,k:8,n:16,rot:0,loose:1,size:.18,variety:.55,ring:.06}],['Sizzle',{g:16,k:16,n:16,rot:0,loose:1,size:.05,variety:.2,ring:0}],['Break',{g:5,k:11,n:16,rot:0,loose:.03,size:.55,variety:1,ring:.5}]];\n"
    "let tOn=true,tG=5,tK=11,tN=16,tRot=0,tLoose=.03,tSize=.55,tVar=1,tRing=.5,tLvl=.7,tPat=Hits.pattern(11,16,0);\n"
    "let texBus=null,texNode=null,texPost=null,texReady=null,engine='',canThread=null;\n"
    "const tGrid=()=>GR[tG][0]/GR[tG][1];\n")
# clock hand-off, after the clock is declared
rep("const beatPos=t=>fbCur?Kref+(t-Tref)*fbCur:0,beatTime=k=>Tref+(k-Kref)/fbCur;\n",
    "const beatPos=t=>fbCur?Kref+(t-Tref)*fbCur:0,beatTime=k=>Tref+(k-Kref)/fbCur;\n"
    "/* the textures count kicks, not beats: kick position is beat position times hits per beat */\n"
    "const texP=()=>({on:playing&&tOn,base,grid:tGrid(),k:tK,n:tN,rot:tRot,loose:tLoose,size:tSize,variety:tVar,ring:tRing,level:tLvl,kick:false});\n"
    "const texSend=()=>{if(texPost)texPost(texP())};\n"
    "const texClock=(at,hp)=>{if(texPost&&fbCur)texPost({clock:{at,tref:Tref-Kref/fbCur,fb:fbCur*hp}})};\n")
# engine start
rep("function build(){\n",
    "async function engineUp(){\n"
    "  if(!/pagethread/.test(location.search)&&ctx.audioWorklet&&window.AudioWorkletNode){\n"
    "    try{await ctx.audioWorklet.addModule(URL.createObjectURL(new Blob([WORKLET],{type:'text/javascript'})));\n"
    "      texNode=new AudioWorkletNode(ctx,'hits',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2]});texNode.connect(texBus);texPost=m=>texNode.port.postMessage(m);engine='audio'}catch(e){texNode=null}}\n"
    "  if(!texNode){   /* the audio thread would not take the code: run the same class here, counting its own frames so hits keep their spacing */\n"
    "    const h=new Hits(ctx.sampleRate);texNode=ctx.createScriptProcessor(1024,0,2);let t0=-1,done=0;\n"
    "    texNode.onaudioprocess=e=>{const b=e.outputBuffer;if(t0<0)t0=typeof e.playbackTime==='number'&&e.playbackTime>0?e.playbackTime:ctx.currentTime+.03;h.render(b.getChannelData(0),b.getChannelData(1),b.length,t0+done/ctx.sampleRate);done+=b.length};\n"
    "    texNode.connect(texBus);texPost=m=>h.set(m);engine='page'}\n"
    "  texClock(clockBusy-.01,aHpb>=0?HPB[aHpb][0]/HPB[aHpb][1]:hpb());texSend();paintEngine()}\n"
    "function build(){\n")
rep("conv=ctx.createConvolver();conv.buffer=makeIR();wet=ctx.createGain();wet.gain.value=rev?.6:0;conv.connect(wet);wet.connect(master);\n",
    "conv=ctx.createConvolver();conv.buffer=makeIR();wet=ctx.createGain();wet.gain.value=rev?.6:0;conv.connect(wet);wet.connect(master);\n"
    "  texBus=ctx.createGain();texBus.gain.value=1;texBus.connect(master);{const xs=ctx.createGain();xs.gain.value=.35;texBus.connect(xs);xs.connect(conv)}\n")
rep("  for(const d of dots)attach(d,T0);ctx.onstatechange=paintPower;return true;\n","  for(const d of dots)attach(d,T0);ctx.onstatechange=paintPower;texReady=engineUp();return true;\n")
rep("  try{if(navigator.wakeLock)navigator.wakeLock.request('screen').then(x=>{wl=x}).catch(()=>{})}catch(e){}\n  paintPower();\n}",
    "  try{if(!inClaude&&navigator.wakeLock)navigator.wakeLock.request('screen').then(x=>{wl=x}).catch(()=>{})}catch(e){}\n  texReady.then(texSend);paintPower();\n}")
rep("  recStop();playing=false;userStopped=true;if(ctx){","  recStop();playing=false;userStopped=true;texSend();if(ctx){")
rep("  Kref=beatPos(tc);Tref=tc;fbCur=fbeat();clockBusy=tc+.01;\n","  Kref=beatPos(tc);Tref=tc;fbCur=fbeat();clockBusy=tc+.01;texClock(tc,hpb());\n")

# ---- the ring ----
rep("  requestAnimationFrame(draw);\n}\nfunction at(ev)",
    "  drawRing(run);requestAnimationFrame(draw);\n}\n"
    "/* the ring: one turn of the texture pattern, with the kicks marked outside it */\n"
    "const cv=$('ring'),calm=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);\n"
    "function drawRing(run){\n"
    "  const r=cv.getBoundingClientRect();if(r.width<2||r.bottom<0||r.top>window.innerHeight)return;\n"
    "  const dp=Math.min(3,window.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dp)),h=Math.max(1,Math.round(r.height*dp));\n"
    "  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}\n"
    "  const c=cv.getContext('2d');c.setTransform(dp,0,0,dp,0,0);const W=r.width,H=r.height,cx=W/2,cy=H/2,R=Math.min(W,H)*.36;c.clearRect(0,0,W,H);\n"
    "  const N=tPat.length,ang=j=>-Math.PI/2+2*Math.PI*j/N,G=tGrid(),fp=fbeat()*hpb(),live=!!run&&tOn&&!!texPost;\n"
    "  const pulses=live?Math.max(0,beatPos(ctx.currentTime)*hpb()):0,steps=pulses*G,turn=Math.floor(steps/N)*N,pos=steps-turn;\n"
    "  c.strokeStyle=C.rule;c.lineWidth=1;c.beginPath();c.arc(cx,cy,R,0,2*Math.PI);c.stroke();\n"
    "  if(N/G<=48){c.strokeStyle=C.ink;c.lineWidth=2;for(let p=Math.ceil(turn/G-1e-9);p*G<turn+N-1e-9;p++){const a=-Math.PI/2+2*Math.PI*(p*G-turn)/N;c.beginPath();c.moveTo(cx+(R+13)*Math.cos(a),cy+(R+13)*Math.sin(a));c.lineTo(cx+(R+22)*Math.cos(a),cy+(R+22)*Math.sin(a));c.stroke()}}\n"
    "  const on=[];for(let j=0;j<N;j++)if(tPat[j]>=0)on.push(j);\n"
    "  if(on.length>1){c.strokeStyle=C.dim;c.lineWidth=1;c.beginPath();on.forEach((j,i)=>{const x=cx+R*Math.cos(ang(j)),y=cy+R*Math.sin(ang(j));i?c.lineTo(x,y):c.moveTo(x,y)});c.closePath();c.stroke()}\n"
    "  const sc=Math.min(1,2*Math.PI*R/N/22),slow=fp*G/N<=2.5&&!calm,stepSec=1/(fp*G),cur=Math.floor(pos);\n"
    "  for(let j=0;j<N;j++){const x=cx+R*Math.cos(ang(j)),y=cy+R*Math.sin(ang(j)),kd=tPat[j];\n"
    "    if(kd<0){c.fillStyle=C.dim;c.beginPath();c.arc(x,y,1.6,0,2*Math.PI);c.fill();continue}\n"
    "    const rad=sc*(6.5+tVar*((kd===2?10:kd===1?7:4)-6.5)),hot=live&&slow&&j===cur&&(pos-cur)*stepSec<.14&&tLoose<.999;\n"
    "    c.fillStyle=hot?C.free:C.ink;c.globalAlpha=tOn?1:.4;c.beginPath();c.arc(x,y,rad,0,2*Math.PI);c.fill();c.globalAlpha=1}\n"
    "  c.fillStyle=C.dim;c.font='11px '+C.mono;c.textAlign='center';c.textBaseline='bottom';c.fillText('0',cx,cy-R-24);\n"
    "  if(live&&slow){const a=-Math.PI/2+2*Math.PI*pos/N;c.strokeStyle=C.free;c.lineWidth=1.5;c.beginPath();c.moveTo(cx,cy);c.lineTo(cx+(R-14)*Math.cos(a),cy+(R-14)*Math.sin(a));c.stroke()}\n"
    "  const age=live&&kOn?(pulses-Math.floor(pulses))/fp:9;c.beginPath();c.arc(cx,cy,5,0,2*Math.PI);\n"
    "  if(age<.15&&!calm){c.globalAlpha=1-age/.15;c.fillStyle=C.free;c.fill();c.globalAlpha=1}c.strokeStyle=C.ink;c.lineWidth=1;c.stroke()}\n"
    "function at(ev)")

# ---- controls ----
rep("setT($('wob-o'),wob<.005?'none':'\\u00b1'+wobCents().toFixed(0)+' cents')}\n",
    "setT($('wob-o'),wob<.005?'none':'\\u00b1'+wobCents().toFixed(0)+' cents');paintTex()}\n"
    "const f1=x=>x>=100?String(Math.round(x)):x>=10?x.toFixed(1):x.toFixed(2);\n"
    "function paintTex(){\n"
    "  tPat=Hits.pattern(tK,tN,tRot);const txt=tPat.map(x=>x<0?'.':'x').join('');\n"
    "  setT($('patline'),'E('+tK+','+tN+')  '+txt);cv.setAttribute('aria-label','The pattern, drawn as a ring of '+tN+' steps with '+tK+' hits: '+txt);\n"
    "  const sps=fbeat()*hpb()*tGrid();setT($('texline'),f1(sps)+' steps a second   '+f1(sps*tK/tN)+' hits a second');\n"
    "  setT($('grid-o'),grTxt(tG));setT($('hits-o'),tK+' of '+tN);setT($('steps-o'),String(tN));setT($('phase-o'),'starts on step '+tRot);\n"
    "  setT($('loose-o'),Math.round(tLoose*100)+'%');const ms=Hits.tau(tSize)*1000;setT($('size-o'),'fades in '+(ms<10?ms.toFixed(1):Math.round(ms))+' ms');\n"
    "  setT($('variety-o'),Math.round(tVar*100)+'%');setT($('ringk-o'),tRing<.005?'all noise':tRing>.995?'all pitch':Math.round(tRing*100)+'% pitch');setT($('t-lvl-o'),Math.round(tLvl*100)+'%')}\n"
    "function texCtl(){$('hits').max=tN;$('phase').max=Math.max(0,tN-1);$('phase').disabled=tN<2;$('grid').value=tG;$('hits').value=tK;$('steps').value=tN;$('phase').value=tRot;\n"
    "  $('loose').value=Math.round(tLoose*1000);$('size').value=Math.round(tSize*1000);$('variety').value=Math.round(tVar*1000);$('ringk').value=Math.round(tRing*1000);$('t-lvl').value=Math.round(tLvl*1000);$('t-on').checked=tOn}\n"
    "function paintEngine(){const pg='on the page thread, because the audio thread will not load it here. They may stutter while the screen is off.';\n"
    "  setT($('engine'),engine==='audio'?'Textures run on the audio thread.':engine==='page'?'Textures run '+pg:canThread===true?'Textures are ready to run on the audio thread.':canThread===false?'Textures will run '+pg:'')}\n"
    "/* ask, before any sound, whether the audio thread will take the code */\n"
    "(async()=>{try{const OC=window.OfflineAudioContext||window.webkitOfflineAudioContext,oc=new OC(2,128,44100);if(!oc.audioWorklet||/pagethread/.test(location.search))throw 0;\n"
    "  await oc.audioWorklet.addModule(URL.createObjectURL(new Blob([WORKLET],{type:'text/javascript'})));canThread=true}catch(e){canThread=false}paintEngine()})();\n")
rep("function paintCtl(){\n","function paintCtl(){\n  texCtl();")
rep("slide('base',x=>{base=baseTo(x);paintList()});","slide('base',x=>{base=baseTo(x);paintList();texSend()});")
rep("$('hiss').addEventListener('change',ev=>{hiss=ev.target.checked;if(ctx)hissG.gain.setTargetAtTime(hissGain(),ctx.currentTime,.15);touch()});\n",
    "$('hiss').addEventListener('change',ev=>{hiss=ev.target.checked;if(ctx)hissG.gain.setTargetAtTime(hissGain(),ctx.currentTime,.15);touch()});\n"
    "const tslide=(id,fn)=>$(id).addEventListener('input',ev=>{fn(ev.target.value/1000);paintOut();touch();texSend()});\n"
    "const twhole=(id,fn)=>$(id).addEventListener('input',ev=>{fn(Math.round(+ev.target.value));paintCtl();touch();texSend()});\n"
    "twhole('grid',x=>{tG=clamp(x,0,GR.length-1)});twhole('hits',x=>{tK=clamp(x,0,tN)});twhole('steps',x=>{tN=clamp(x,1,32);tK=Math.min(tK,tN);tRot=Math.min(tRot,tN-1)});twhole('phase',x=>{tRot=clamp(x,0,tN-1)});\n"
    "tslide('loose',x=>{tLoose=x});tslide('size',x=>{tSize=x});tslide('variety',x=>{tVar=x});tslide('ringk',x=>{tRing=x});tslide('t-lvl',x=>{tLvl=x});\n"
    "$('t-on').addEventListener('change',ev=>{tOn=ev.target.checked;touch();texSend()});\n")

# ---- takes, saving ----
rep("return'drift-drums-take-'+t.n","return'drift-textures-take-'+t.n")
rep("title:'Drift + drums take '+t.n","title:'Drift textures take '+t.n")
rep("const KEY='driftdrums.v1';","const KEY='drifttextures.v2';")
rep("const snap=()=>({v:1,hissLvl,","const snap=()=>({v:2,tOn,tG,tK,tN,tRot,tLoose,tSize,tVar,tRing,tLvl,hissLvl,")
rep("  if(booted)return;booted=true;let s=data&&data.v===1?data:null;\n  if(!s){try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.v===1)s=x}catch(e){}}\n",
    "  if(booted)return;booted=true;let s=data&&data.v===2?data:null,old=data&&data.v===1&&'loose' in data?data:null;\n"
    "  if(!s){try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.v===2)s=x}catch(e){}}\n"
    "  if(!s&&!old){try{const x=JSON.parse(localStorage.getItem('raintobreak.v1')||'null');if(x&&x.v===1)old=x}catch(e){}}   /* texture knobs saved by this page before it had tones */\n"
    "  if(!s&&old)s={v:2,tG:old.g,tK:old.k,tN:old.n,tRot:old.rot,tLoose:old.loose,tSize:old.size,tVar:old.variety,tRing:old.ring,tLvl:old.level};\n")
rep("    if(Array.isArray(s.path))path=",
    "    {const int=(k,lo,hi,cur)=>Number.isInteger(s[k])?clamp(s[k],lo,hi):cur;tOn=s.tOn!==false;tG=int('tG',0,GR.length-1,tG);tN=int('tN',1,32,tN);tK=int('tK',0,tN,Math.min(tK,tN));tRot=int('tRot',0,tN-1,Math.min(tRot,tN-1));\n"
    "      tLoose=num('tLoose',0,1,tLoose);tSize=num('tSize',0,1,tSize);tVar=num('tVar',0,1,tVar);tRing=num('tRing',0,1,tRing);tLvl=num('tLvl',0,1,tLvl)}\n"
    "    if(Array.isArray(s.path))path=")
rep("  colors();paintCtl();paintList();paintPower();paintRec();paintTakes();\n",
    "  for(const[name,v]of PRE){const b=document.createElement('button');b.type='button';b.textContent=name;b.addEventListener('click',()=>{tG=v.g;tK=v.k;tN=v.n;tRot=v.rot;tLoose=v.loose;tSize=v.size;tVar=v.variety;tRing=v.ring;paintCtl();touch();texSend()});$('pres').appendChild(b)}\n"
    "  colors();paintCtl();paintList();paintPower();paintRec();paintTakes();paintEngine();\n")
open('/home/claude/drift-textures/index.html','w',encoding='utf-8').write(s)
m=re.search(r'<meta name="claude:search" content="([^"]*)">',s); print('search chars',len(m.group(1)),'| bytes',len(s.encode()),'| lines',s.count('\n'))
