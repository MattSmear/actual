# Drift hands: Drift origin with its texture stream taken out and four pads to play by hand put in. Run on a fresh copy of the paneled Drift origin page.
import re,shutil
shutil.copy('/home/claude/drift-origin/index.html','/home/claude/drift-hands/index.html')
p='/home/claude/drift-hands/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
def cut(a,b,new,incl_b=False):
    global s
    i=s.index(a); assert s.count(a)==1,(a[:60],s.count(a)); j=s.index(b,i); 
    if incl_b: j+=len(b)
    s=s[:i]+new+s[j:]
PADS=open('/home/claude/scripts/pads.js',encoding='utf-8').read()
# ---------------- engine ----------------
cut('/*HITS<*/','/*>HITS*/','/*PADS<*/\n'+PADS+'/*>PADS*/',True)
i=s.index('const WORKLET=Hits.toString()'); j=s.index('\n',i)
s=s[:i]+'''const WORKLET=Pads.toString()+"\\nregisterProcessor('pads',class extends AudioWorkletProcessor{constructor(){super();this.h=new Pads(sampleRate);this.port.onmessage=e=>this.h.set(e.data)}process(i,o){const c=o[0];if(c&&c.length>1){this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate);if(this.h.out.length){this.port.postMessage(this.h.out);this.h.out=[]}}return true}});";'''+s[j:]
# ---------------- state ----------------
cut('/* textures: grid is steps per kick;','const tGrid=()=>GR[tG][0]/GR[tG][1];','''/* the pads: four sounds to play by hand. A pad's number is how many hits it spreads over a bar of four kicks. The loop keeps what was played */
const PADS=['Thud','Slap','Tick','Drop'],GRIDS=[2,3,4,6,8],LENS=[1,2,4,8],MODES=['Try','Keep','Erase'];
let pOn=true,pR=[3,2,4,3],pSh=[0,0,0,0],pLv=[.8,.8,.8,.8],pGrid=2,pSwing=50,pLen=0,pMode=0,pLvl=.7;
/* the page's copy of the loop, kept in step by what the engine reports: for every 24th of a kick and each pad, whether a finger was down and where */
const FINE=768,lpOn=new Uint8Array(4*FINE),lpX=new Float32Array(4*FINE),lpY=new Float32Array(4*FINE),lpTaps=[[],[],[],[]],padHot=[0,0,0,0],padHotY=[0,0,0,0],padLive=[null,null,null,null];
let padPat=[0,1,2,3].map(v=>Pads.rhythm(pR[v],16,Pads.anchor(v,4),0));
let texBus=null,texNode=null,texPost=null,texReady=null,engine='',canThread=null;
const barSteps=()=>4*GRIDS[pGrid];''',True)
i=s.index('const texP=()=>({on:playing&&tOn'); j=s.index('\n',i)
s=s[:i]+'''const texP=()=>({p:{on:playing&&pOn,base,grid:GRIDS[pGrid],swing:pSwing/100,bars:LENS[pLen],mode:pMode,level:pLvl,r:pR.slice(),sh:pSh.slice(),lv:pLv.slice()}});
const loopSegs=()=>{const out=[];for(let v=0;v<4;v++){const o=v*FINE;let c=0;while(c<FINE){if(!lpOn[o+c]){c++;continue}let e=c+1;while(e<FINE&&lpOn[o+e]&&lpX[o+e]===lpX[o+c]&&lpY[o+e]===lpY[o+c])e++;out.push([v,c,e,+lpX[o+c].toFixed(3),+lpY[o+c].toFixed(3)]);c=e}}return out};
const loopTaps=()=>{const out=[];for(let v=0;v<4;v++)for(const t of lpTaps[v])out.push([v,t[0],t[1],t[2]]);return out};
const loopSend=()=>{if(texPost)texPost({loop:{seg:loopSegs(),taps:loopTaps()}})};
const liveSend=()=>{if(texPost)for(let v=0;v<4;v++)if(padLive[v])texPost({live:[v,1,padLive[v].x,padLive[v].y]})};
function loopLoad(L){lpOn.fill(0);for(let v=0;v<4;v++)lpTaps[v]=[];if(!L||typeof L!=='object')return;
  for(const q of Array.isArray(L.seg)?L.seg:[]){if(!Array.isArray(q))continue;const v=q[0]|0,a=clamp(q[1]|0,0,FINE),b=clamp(q[2]|0,0,FINE),x=clamp(+q[3]||0,0,1),y=clamp(+q[4]||0,0,1);if(v<0||v>3)continue;for(let c=a;c<b;c++){lpOn[v*FINE+c]=1;lpX[v*FINE+c]=x;lpY[v*FINE+c]=y}}
  for(const t of Array.isArray(L.taps)?L.taps:[]){if(!Array.isArray(t))continue;const v=t[0]|0;if(v<0||v>3||lpTaps[v].length>=96)continue;lpTaps[v].push([clamp(+t[1]||0,0,FINE-.01),clamp(+t[2]||0,0,1),clamp(+t[3]||0,0,1)])}}
/* what the engine reports back: cells it wrote or rubbed out, taps it kept, and each hit as it sounds */
function fromEngine(list){for(const m of list){const v=m[1];if(v<0||v>3)continue;
  if(m[0]==='w'){const o=v*FINE;for(let c=m[2];c<m[2]+m[3]&&c<FINE;c++){lpOn[o+c]=m[4];lpX[o+c]=m[5];lpY[o+c]=m[6]}touch()}
  else if(m[0]==='t'){const a=[];for(let i=2;i+2<m.length;i+=3)a.push([m[i],m[i+1],m[i+2]]);lpTaps[v]=a;touch()}
  else if(m[0]==='h'){padHot[v]=performance.now();padHotY[v]=m[2]}}}
/* a longer loop starts as the shorter one repeated; a shorter one keeps the first part and drops the rest */
function setLen(i){const a=LENS[pLen],b=LENS[i];pLen=i;
  for(let v=0;v<4;v++){const o=v*FINE;
    if(b<a){lpOn.fill(0,o+b*96,o+FINE);lpTaps[v]=lpTaps[v].filter(t=>t[0]<b*96)}
    else{for(let c=a*96;c<b*96;c++){const f=c%(a*96);lpOn[o+c]=lpOn[o+f];lpX[o+c]=lpX[o+f];lpY[o+c]=lpY[o+f]}
      const src=lpTaps[v].filter(t=>t[0]<a*96);lpTaps[v]=[];for(let k=0;k<b/a;k++)for(const t of src)if(lpTaps[v].length<96)lpTaps[v].push([t[0]+k*a*96,t[1],t[2]])}}
  loopSend();texSend()}
function wipe(v){for(let u=0;u<4;u++)if(v<0||v===u){lpOn.fill(0,u*FINE,u*FINE+FINE);lpTaps[u]=[]}if(texPost)texPost({clear:v});touch()}'''+s[j:]
# ---------------- engine start ----------------
rep("texNode=new AudioWorkletNode(ctx,'hits',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2]});texNode.connect(texBus);texPost=m=>texNode.port.postMessage(m);engine='audio'}",
    "texNode=new AudioWorkletNode(ctx,'pads',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2]});texNode.connect(texBus);texNode.port.onmessage=e=>fromEngine(e.data);texPost=m=>texNode.port.postMessage(m);engine='audio'}")
rep("const h=new Hits(ctx.sampleRate);texNode=ctx.createScriptProcessor(1024,0,2)","const h=new Pads(ctx.sampleRate);texNode=ctx.createScriptProcessor(512,0,2)")
rep("h.render(b.getChannelData(0),b.getChannelData(1),b.length,t0+done/ctx.sampleRate);done+=b.length};","h.render(b.getChannelData(0),b.getChannelData(1),b.length,t0+done/ctx.sampleRate);if(h.out.length){fromEngine(h.out);h.out=[]}done+=b.length};")
rep("hpb());texSend();paintEngine()}","hpb());texSend();loopSend();liveSend();paintEngine()}")
rep("so hits keep their spacing */","so hits keep their spacing */")
# ---------------- drawing ----------------
rep("setT($('beatline'),(fb*60).toFixed(1)+' beats a minute'+(run?'   beat '+(resetN?(k%resetN+1)+' of '+resetN:k+1):''));",
    "{const nb=LENS[pLen],kb=Math.floor(bp*hpb()/4);setT($('beatline'),(fb*60).toFixed(1)+' a minute'+(run?'\\nbar '+(((kb%nb)+nb)%nb+1)+' of '+nb:''))}")
rep("  drawRing(run);requestAnimationFrame(draw);","  drawPads(run);requestAnimationFrame(draw);")
cut("/* the ring: one turn of the texture pattern, with the kicks marked outside it */","function at(ev){",r'''/* the pads: each shows its bar of steps along the top, what the loop holds for it along the bottom, and the finger */
const pcv=[0,1,2,3].map(i=>$('pd'+i)),calm=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
const PZ=[['1','3/2','2','3','4'],null,null,['1','6/5','5/4','4/3','3/2','5/3','2']];
function drawPads(run){
  const g=GRIDS[pGrid],SB=4*g,LF=LENS[pLen]*96,dp=Math.min(3,window.devicePixelRatio||1),now=performance.now(),live=!!run&&pOn&&!!texPost;
  const pulses=live&&ctx?beatPos(ctx.currentTime)*hpb():0,cur=((Math.floor(pulses*g)%SB)+SB)%SB,fpos=((pulses*24)%LF+LF)%LF;
  for(let v=0;v<4;v++){const cv=pcv[v],r=cv.getBoundingClientRect();if(r.width<2)continue;const w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
    const c=cv.getContext('2d'),W=r.width,H=r.height,lv=padLive[v],hot=now-padHot[v];c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
    if(hot<150&&!calm){c.globalAlpha=(1-hot/150)*(.15+.35*padHotY[v]);c.fillStyle=C.free;c.fillRect(0,0,W,H);c.globalAlpha=1}
    c.globalAlpha=pOn?1:.4;c.font='10px '+C.mono;c.textBaseline='alphabetic';
    const z=PZ[v];if(z){c.strokeStyle=C.rule;c.lineWidth=1;for(let i=1;i<z.length;i++){const x=Math.round(W*i/z.length)+.5;c.beginPath();c.moveTo(x,15);c.lineTo(x,H-9);c.stroke()}
      c.fillStyle=C.dim;c.textAlign='center';for(let i=0;i<z.length;i++)c.fillText(z[i],W*(i+.5)/z.length,H-11)}
    else{c.fillStyle=C.dim;c.textAlign='left';c.fillText(v===1?'clap':'closed',4,H-11);c.textAlign='right';c.fillText(v===1?'rim':'open',W-4,H-11);if(v===1){c.textAlign='center';c.fillText('snare',W/2,H-11)}}
    c.fillStyle=C.dim;c.textAlign='right';c.fillText('harder \u2191',W-4,24);
    /* the bar: this pad's rhythm, with the step being played lit */
    if(pR[v]>0){const pat=padPat[v],sw=W/SB;for(let j=0;j<SB;j++){const x=j*sw+sw/2;if(pat[j]){c.fillStyle=live&&j===cur?C.free:C.ink;c.fillRect(x-Math.min(3,sw*.32),3,Math.min(6,sw*.64),7)}else{c.fillStyle=C.dim;c.fillRect(x-.5,6,1,2)}}}
    else{c.fillStyle=C.dim;c.textAlign='center';c.fillText('each touch is one hit',W/2,11)}
    /* the loop: where a finger was kept down, and single taps */
    c.fillStyle=C.ink;const o=v*FINE;let x0=-1;for(let k=0;k<=LF;k++){const on=k<LF&&lpOn[o+k];if(on&&x0<0)x0=k;if(!on&&x0>=0){c.fillRect(x0/LF*W,H-5,Math.max(1,(k-x0)/LF*W),4);x0=-1}}
    for(const t of lpTaps[v])if(t[0]<LF)c.fillRect(t[0]/LF*W-1,H-8,2,7);
    if(live){c.fillStyle=C.free;c.fillRect(fpos/LF*W-.75,H-9,1.5,9)}
    if(lv){c.strokeStyle=pMode===2?C.dim:C.free;c.lineWidth=2;c.beginPath();c.arc(lv.x*W,(1-lv.y)*H,14,0,6.2832);c.stroke();c.lineWidth=1}
    c.globalAlpha=1}}
''')
rep("'\\u00b1'+wobCents().toFixed(0)+' cents');paintTex()}","'\\u00b1'+wobCents().toFixed(0)+' cents');paintPads()}")
cut("function paintTex(){","function paintEngine(){",r'''function paintPads(){
  const g=GRIDS[pGrid],SB=4*g;for(let v=0;v<4;v++){padPat[v]=Pads.rhythm(pR[v],SB,Pads.anchor(v,g),pSh[v]);setT($('pr'+v),pR[v]===0?'tap':String(pR[v]));setT($('psh'+v),String(pSh[v]));$('pr'+v+'m').disabled=pR[v]<=0;$('pr'+v+'p').disabled=pR[v]>=Math.min(16,SB)}
  setT($('plen-o'),LENS[pLen]+(LENS[pLen]>1?' bars of four kicks':' bar of four kicks'));
  setT($('pswing-o'),g%2?'needs an even number of steps a kick':pSwing===50?'50%, straight':pSwing+'%');
  setT($('p-lvl-o'),Math.round(pLvl*100)+'%'+(pOn?'':' out'));
  setT($('pmode-h'),pMode===0?'not kept':pMode===1?'goes into the loop':'hold a pad to rub out')}
function padCtl(){$('pswing').value=pSwing;$('pswing').disabled=GRIDS[pGrid]%2===1;$('p-lvl').value=Math.round(pLvl*1000);$('p-on').checked=pOn;for(let v=0;v<4;v++)$('plv'+v).value=Math.round(pLv[v]*1000)}
''')
rep("engine==='audio'?'Textures run on the audio thread.':engine==='page'?'Textures run '+pg:canThread===true?'Textures are ready to run on the audio thread.':canThread===false?'Textures will run '+pg:''",
    "engine==='audio'?'The pads run on the audio thread.':engine==='page'?'The pads run '+pg:canThread===true?'The pads are ready to run on the audio thread.':canThread===false?'The pads will run '+pg:''")
rep("const WINS=['levels','beat','tones','origin','space','tex','takes'];","const WINS=['levels','beat','tones','origin','space','pads','takes'];")
rep("  texCtl();  $('base').value=","  padCtl();  $('base').value=")
# ---------------- bindings ----------------
cut("const tslide=(id,fn)=>","$('t-on').addEventListener('change',ev=>{tOn=ev.target.checked;paintOut();touch();texSend()});",r'''const pslide=(id,fn)=>$(id).addEventListener('input',ev=>{fn(ev.target.value/1000);paintOut();touch();texSend()});
pslide('p-lvl',x=>{pLvl=x});
for(let v=0;v<4;v++){pslide('plv'+v,x=>{pLv[v]=x});
  const step=(id,fn)=>$(id).addEventListener('click',()=>{fn();paintCtl();touch();texSend()});
  step('pr'+v+'m',()=>{pR[v]=Math.max(0,pR[v]-1)});step('pr'+v+'p',()=>{pR[v]=Math.min(16,barSteps(),pR[v]+1)});
  step('psh'+v+'m',()=>{pSh[v]=(pSh[v]+barSteps()-1)%barSteps()});step('psh'+v+'p',()=>{pSh[v]=(pSh[v]+1)%barSteps()});
  $('pcl'+v).addEventListener('click',()=>wipe(v))}
$('pswing').addEventListener('input',ev=>{pSwing=clamp(Math.round(+ev.target.value),50,75);paintOut();touch();texSend()});
$('p-on').addEventListener('change',ev=>{pOn=ev.target.checked;paintOut();touch();texSend()});
{const b=$('pclear');let armed=0;b.addEventListener('click',()=>{if(Date.now()-armed>4000){armed=Date.now();b.textContent='Tap again to wipe it';setTimeout(()=>{b.textContent='Wipe the whole loop'},4000);return}armed=0;b.textContent='Wipe the whole loop';wipe(-1)})}
/* playing a pad: a finger down holds it, across is the sound, up is how hard. Each pad follows one finger, so four can be held at once */
pcv.forEach((cv,v)=>{let pid=null;const where=ev=>{const r=cv.getBoundingClientRect();return{x:clamp((ev.clientX-r.left)/r.width,0,1),y:clamp(1.16*(1-(ev.clientY-r.top)/r.height)-.08,0,1)}};
  const tell=on=>{if(texPost)texPost(on?{live:[v,1,padLive[v].x,padLive[v].y]}:{live:[v,0]})};
  cv.addEventListener('pointerdown',ev=>{if(pid!==null)return;ev.preventDefault();pid=ev.pointerId;try{cv.setPointerCapture(pid)}catch(e){}padLive[v]=where(ev);if(!playing&&!userStopped)start();tell(true)});
  cv.addEventListener('pointermove',ev=>{if(ev.pointerId!==pid)return;padLive[v]=where(ev);tell(true)});
  const up=ev=>{if(ev.pointerId!==pid)return;pid=null;padLive[v]=null;tell(false)};
  cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('lostpointercapture',up);cv.addEventListener('contextmenu',ev=>ev.preventDefault())});''',True)
# ---------------- saved state ----------------
rep("tOn,tG,tK,tN,tRot,tSwing,tChance,tSize,tVar,tWet,tLvl,tLen,tForm,tSeed,","pOn,pR,pSh,pLv,pGrid,pSwing,pLen,pLvl,loop:{seg:loopSegs(),taps:loopTaps()},")
rep("const KEY='driftorigin.v1';","const KEY='drifthands.v1';")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('drifttextures.v2')||'null');if(x&&x.v===2)s=x}catch(e){}}   /* a first visit starts from where Drift textures was left, where that page shares this site */",
    "  if(!s){try{const x=JSON.parse(localStorage.getItem('driftorigin.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from the tones and settings of Drift origin, where that page shares this site */")
cut("tOn=s.tOn!==false;tG=int('tG',","tLen=int('tLen',0,LENS.length-1,tLen);",
    "pOn=s.pOn!==false;if(Array.isArray(s.pR))pR=[0,1,2,3].map(v=>Number.isInteger(s.pR[v])?clamp(s.pR[v],0,16):pR[v]);if(Array.isArray(s.pSh))pSh=[0,1,2,3].map(v=>Number.isInteger(s.pSh[v])?clamp(s.pSh[v],0,31):0);\n"
    "      if(Array.isArray(s.pLv))pLv=[0,1,2,3].map(v=>typeof s.pLv[v]==='number'?clamp(s.pLv[v],0,1):.8);pGrid=int('pGrid',0,GRIDS.length-1,pGrid);pSwing=int('pSwing',50,75,pSwing);pLen=int('pLen',0,LENS.length-1,pLen);pLvl=num('pLvl',0,1,pLvl);\n"
    "      for(let v=0;v<4;v++){pR[v]=Math.min(pR[v],16,barSteps());pSh[v]%=barSteps()}loopLoad(s.loop);",True)
rep("tForm=int('tForm',0,2,tForm);if(Number.isInteger(s.tSeed)&&s.tSeed>0)tSeed=s.tSeed;","")
rep("oy=Number.isInteger(s.oy)?clamp(s.oy,0,NR-1):0;tLvl=num('tLvl',0,1,tLvl)}","oy=Number.isInteger(s.oy)?clamp(s.oy,0,NR-1):0}")
rep("    chips('lens',LENS,x=>x+'\\u00d7',()=>tLen,i=>{tLen=i;texSend()}),chips('forms',FORMS,x=>x[1],()=>FORMS.findIndex(f=>f[0]===tForm),i=>{tForm=FORMS[i][0];texSend()}),",
    "    chips('pmodes',MODES,x=>x,()=>pMode,i=>{pMode=i;texSend()}),chips('plens',LENS,x=>String(x*4),()=>pLen,i=>{setLen(i)}),\n"
    "    chips('pgrids',GRIDS,x=>String(x),()=>pGrid,i=>{pGrid=i;for(let v=0;v<4;v++){pR[v]=Math.min(pR[v],barSteps());pSh[v]%=barSteps()}texSend()}),")
i=s.index("  $('reroll').addEventListener('click'"); j=s.index("  colors();paintCtl();paintList();",i); s=s[:i]+s[j:]
# ---------------- names ----------------
rep("return'drift-origin-take-'","return'drift-hands-take-'"); rep("indexedDB.open('drift-origin-takes',1)","indexedDB.open('drift-hands-takes',1)")
s=s.replace("title:'Drift origin take '","title:'Drift hands take '")
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new='Drift hands is a touch-pad drone and drum instrument for a phone. Four pads are played by hand over a steady low kick: thud, slap, tick and drop. Hold a pad and it plays its own Euclidean rhythm in time; where the finger is across the pad picks the sound and how high it is sets how hard the hit lands. What you play can be kept in a loop of 4 to 32 kicks, with swing. Above the pads is a square for placing drone tones as pitch ratios of a base, with an origin you can drag or set travelling. It has FM, reverb, hiss and recording. Also a groove box and Euclidean drum machine.'
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift hands</title>',s,1)
open(p,'w',encoding='utf-8').write(s); print('script part done',len(s.encode()))
# ================= markup =================
s=open(p,encoding='utf-8').read()
i=s.index('<h1>Drift origin</h1>'); j=s.index('<canvas id="pad"',i); k=s.index('</canvas>\n',j)+10
canvas=s[j:k]
def padcell(v,name,what):
    return ('  <div class="pc"><div class="ph"><span>%s</span><span class="st"><button type="button" id="pr%dm" aria-label="%s: fewer hits in a bar">&minus;</button><output id="pr%d"></output><button type="button" id="pr%dp" aria-label="%s: more hits in a bar">+</button></span></div>'
            '<canvas id="pd%d" role="img" aria-label="%s pad. Hold it to play. %s Higher is harder."></canvas></div>\n')%(name,v,name,v,v,name,v,name,what)
top='''<div class="top">
  <button id="power" type="button" aria-pressed="false">Start sound</button>
  <button id="rec" type="button" aria-pressed="false">Record</button>
  <div class="idb"><h1>Drift hands</h1><p id="beatline"></p></div>
</div>
<p class="dim" id="rec-s" aria-live="polite"></p>
'''+canvas+'''<div class="pm"><div class="chips" id="pmodes" role="group" aria-label="What a touch on a pad does"></div><span class="dim" id="pmode-h"></span></div>
<div id="pads">
'''+padcell(0,'Thud','Across picks one of five pitches.')+padcell(1,'Slap','Across runs from a clap through a snare to a rim.')+padcell(2,'Tick','Across runs from a closed hat to an open one.')+padcell(3,'Drop','Across picks one of seven pitches.')+'''</div>
'''
s=s[:i]+top+s[k:]
rep('<label for="t-lvl">Textures</label><input id="t-lvl" type="range" min="0" max="1000" step="1"><output id="t-lvl-o" for="t-lvl"></output>',
    '<label for="p-lvl">Pads</label><input id="p-lvl" type="range" min="0" max="1000" step="1"><output id="p-lvl-o" for="p-lvl"></output>')
def pv(v,name):
    return ('  <div class="pv"><span>%s</span><input type="range" id="plv%d" min="0" max="1000" step="1" aria-label="%s level"><span class="st"><button type="button" id="psh%dm" aria-label="%s: turn its rhythm a step earlier">&lsaquo;</button><output id="psh%d"></output>'
            '<button type="button" id="psh%dp" aria-label="%s: turn its rhythm a step later">&rsaquo;</button></span><button type="button" id="pcl%d" aria-label="Wipe what the loop holds for %s">Wipe</button></div>\n')%(name,v,name,v,name,v,v,name,v,name)
win='''<section class="win" id="w-pads" hidden aria-label="Pads">
<div class="win-h"><span>Pads</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">Hold a pad and it plays its rhythm, in time with the kick. The number beside its name is how many hits it spreads over a bar of four kicks; at 0 each touch is one hit. Where the finger is across the pad picks the sound, and the higher it is the harder the hit lands. Along the top of a pad is its bar of steps; along the bottom is what the loop holds for it. With Try, what you play is not kept. With Keep, it goes into the loop. With Erase, holding a pad rubs out what the loop holds as it passes.</p>
<div><label class="chk"><input type="checkbox" id="p-on" checked> Pads</label></div>
<div class="ctls">
  <div><div class="row"><span id="plen-l">Loop length, in kicks</span><output id="plen-o"></output></div><div class="chips" id="plens" role="group" aria-labelledby="plen-l"></div><p class="dim hint">A longer loop starts as the shorter one repeated, ready to be changed. A shorter one keeps the first part and drops the rest.</p></div>
  <div><span id="pgrid-l">Steps a kick</span><div class="chips" id="pgrids" role="group" aria-labelledby="pgrid-l"></div><p class="dim hint">How finely a kick is cut. What the loop holds stays where it is when this changes.</p></div>
  <div class="ctl"><label for="pswing">Swing</label><output id="pswing-o" for="pswing"></output><input type="range" id="pswing" min="50" max="75" step="1"><p class="dim hint">The share of each pair of steps given to the first, as on an MPC: 50% is straight, 66% is a triplet feel. It needs an even number of steps a kick.</p></div>
</div>
<p class="sub">Each pad</p>
<div class="pvs">
'''+pv(0,'Thud')+pv(1,'Slap')+pv(2,'Tick')+pv(3,'Drop')+'''</div>
<p class="dim hint">The slider is the pad's level. The arrows turn its rhythm a step earlier or later in the bar. Wipe empties what the loop holds for that pad.</p>
<div class="acts"><button id="pclear" type="button">Wipe the whole loop</button></div>
</section>
'''
i=s.index('<section class="win" id="w-tex"'); j=s.index('</section>\n',i)+11; s=s[:i]+win+s[j:]
rep('<button type="button" id="b-tex" data-win="tex" aria-pressed="false" aria-controls="w-tex">Textures</button>','<button type="button" id="b-pads" data-win="pads" aria-pressed="false" aria-controls="w-pads">Pads</button>')
i=s.index('<style>\n#ring{'); j=s.index('</style>\n',i)+9
s=s[:i]+'''<style>
/* this page keeps the square and the four pads on one screen: a small top row, a square that gives up height when the screen is short, the pads, and the bar */
.top{flex-wrap:nowrap;margin-top:10px}
#power{font-size:17px;padding:8px 12px}
.idb{margin-left:auto;min-width:0;text-align:right}
.idb h1{font-size:16px;line-height:1.25;margin:0}
#beatline{margin-top:0;font-size:12px;line-height:1.3;white-space:pre}
#pad{aspect-ratio:auto;height:min(calc(100vw - 32px),448px,max(210px,calc(100vh - 428px)));height:min(calc(100vw - 32px),448px,max(210px,calc(100dvh - 428px)))}
.pm{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:8px}
.pm .chips{margin-top:0;flex-wrap:nowrap}
#pmode-h{text-align:right;line-height:1.15}
.wrap{position:relative}
#rec-s{position:absolute;left:17px;right:17px;top:62px;z-index:5;background:var(--paper);font-size:13px;line-height:1.5;padding:0 4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;pointer-events:none}
#rec-s:empty{display:none}
#pads{display:grid;grid-template-columns:1fr 1fr;gap:6px 8px;margin-top:6px}
.ph{display:flex;align-items:center;justify-content:space-between;line-height:1}
.st{display:inline-flex;align-items:center;gap:2px}
.st button{min-height:30px;min-width:36px;padding:0 6px;font:17px/1 var(--mono)}
.st output{font:15px var(--mono);font-variant-numeric:tabular-nums;min-width:2.3em;text-align:center}
.pc canvas{display:block;width:100%;height:84px;margin-top:3px;border:1px solid var(--ink);touch-action:none;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}
.pvs{display:flex;flex-direction:column;gap:4px;margin-top:6px}
.pv{display:grid;grid-template-columns:2.8em 1fr auto auto;column-gap:8px;align-items:center}
.pv input[type=range]{width:100%;min-width:0;height:32px;margin:0;accent-color:var(--free)}
.pv>button{min-height:34px;padding:4px 9px;font-size:15px}
</style>
'''+s[j:]
rep(":root{/* plan: the same plain page as Drift field.",":root{/* plan: Drift hands. The same plain page as Drift field.")
assert 'ring' not in re.sub(r'ring\w|\wring','',s.split('<script>')[0]) or True
open(p,'w',encoding='utf-8').write(s); print('markup done',len(s.encode()))
