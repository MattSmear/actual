# Drift canon: the tone square, where a dot can also be a break: the loop read at a ratio of its locked speed, snapping back into step. Built from the Drift screw page.
import re
src='/home/claude/drift-screw/index.html'; p='/home/claude/drift-canon/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
def cut(a,b,new,incl_b=False):
    global s
    assert s.count(a)==1,(a[:70],s.count(a)); i=s.index(a); j=s.index(b,i)
    if incl_b: j+=len(b)
    s=s[:i]+new+s[j:]
cut('/*PADS<*/','/*>PADS*/','/*PADS<*/\n'+open('/home/claude/scripts/canon.js',encoding='utf-8').read()+'/*>PADS*/',True)
# ---------------- state ----------------
cut("/* the loop: one recording, slowed the way tape is and locked to the kick. The four pads","let texBus=null,",r'''/* the loop: one recording. A break is a dot on the square that reads it: its column is its speed against the loop locked to the kick, and its row is how often it snaps back into step */
const BEATS=[4,8,16,32],BPKS=[[1,2,'1/2'],[1,1,'1'],[2,1,'2']],MAXB=4,SNAP=['snaps back at each reset','snaps back every 4 beats','snaps back every 2 beats','snaps back every beat','snaps back 3 times in 2 beats','snaps back twice a beat','snaps back 3 times a beat','snaps back 4 times a beat'];
let pOn=true,pLvl=.7,putK=0,lBeats=2,lBpk=1,lTone=.8,lGrit=.25,lWow=.15,lName='',lOwn=false,srcL=null,srcR=null,srcSR=44100,ancCur=0,ancNext=null;
const padPeaks=[null,null,null,null];
''')
rep("const barSteps=()=>4*GRIDS[pGrid];\n","")
rep("let PW=358,PH=358,dots=[],did=1,dirty=false,ox=0,oy=0","let PW=358,PH=358,dots=[],did=1,dirty=false,ox=4,oy=0")
rep("function mkDot(c,r,v){return{id:did++,","function mkDot(c,r,v,k){return{k:k?1:0,id:did++,")
rep("function attach(d,T){if(!ctx||d.a)return;","function attach(d,T){if(!ctx||d.a||d.k)return;")
# ---------------- what the engine is told ----------------
cut("/* the loop's level slider tops out at half of full strength */","/* the loop's sound. Until",r'''/* the loop's level slider tops out at half of full strength */
const texP=()=>({p:{on:playing&&pOn,level:pLvl*.5,beats:BEATS[lBeats],bpk:BPKS[lBpk][0]/BPKS[lBpk][1],tone:lTone,grit:lGrit,wow:lWow}});
const bufSend=()=>{if(texPost&&srcL)texPost({buf:{L:srcL,R:srcR,sr:srcSR}})};
const hpNow=()=>aHpb>=0?HPB[aHpb][0]/HPB[aHpb][1]:hpb();
const cnt=k=>dots.reduce((n,d)=>n+(!!d.k===!!k?1:0),0),room=k=>cnt(k)<(k?MAXB:MAXD);
function nearK(x,y,k){let best=null,bd=1e18;for(const d of dots){if(!!d.k!==!!k)continue;const q=(d.px-x)*(d.px-x)+(d.py-y)*(d.py-y);if(q<bd){bd=q;best=d}}return best}
/* a break as the engine wants it: speed, kicks between snaps, whether it snaps half a period late, and how loud in each ear.
   With Space on, the ears are the head's. With it off, a break sits a little to the side its column is on, so two breaks can be told apart */
function voiceOf(d){const q=ratOf(d.c),w=rowOf(d.r),per=w.a[0]?hpNow()*w.a[1]/w.a[0]:0;let gl=1,gr=1;
  if(space){const xy=dotXY(d),e=ears(xy.x/PW*ROOM,xy.y/PW*ROOM,hx*ROOM,hy*PH/PW*ROOM,ha);gl=e.gl;gr=e.gr}
  else{const u=(.3+.4*(d.c+.5)/NC)*Math.PI/2;gl=Math.SQRT2*Math.cos(u);gr=Math.SQRT2*Math.sin(u)}
  return{id:d.id,q:q[0]/q[1],per,ph:w.neg?.5:0,g:+Math.pow(d.vol/.75,2).toFixed(3),gl:+gl.toFixed(3),gr:+gr.toFixed(3)}}
let voiceKey='';
function voiceSend(force){if(!texPost)return;const vs=dots.filter(d=>d.k).map(voiceOf),key=JSON.stringify(vs);if(force||key!==voiceKey){voiceKey=key;texPost({voices:vs})}}
/* where in the loop a break is reading, 0 to 1, at kick position f: the same sum the engine does */
function voicePos(d,f){const v=voiceOf(d),K=BPKS[lBpk][0]/BPKS[lBpk][1]/BEATS[lBeats];if(v.per>0){const fr=(Math.floor(f/v.per-v.ph)+v.ph)*v.per;return frac(K*(fr+v.q*(f-fr)))}return frac(K*(ancCur+v.q*(f-ancCur)))}
''')
cut("/* a longer loop starts as the shorter one repeated; a shorter one keeps the first part and drops the rest */","const texSend=","")
rep("texNode.port.onmessage=e=>fromEngine(e.data);","")
rep("if(h.out.length){fromEngine(h.out);h.out=[]}","")
rep("texSend();bufSend();loopSend();liveSend();paintEngine()}","texSend();bufSend();voiceSend(true);paintEngine()}")
rep("K0=nextResetK;for(const d of dots)if(d.a)lfoStart(d,T);","K0=nextResetK;ancNext=K0*hpb();if(texPost)texPost({anc:ancNext});for(const d of dots)if(d.a)lfoStart(d,T);")
rep("const norm=.42/Math.sqrt(Math.max(1,dots.length)),W=wanderPct(),I=fmIdx();\n  for(const d of dots){\n","const norm=.42/Math.sqrt(Math.max(1,cnt(0))),W=wanderPct(),I=fmIdx();voiceSend();\n  for(const d of dots){if(d.k)continue;\n")
# ---------------- drawing ----------------
rep("g.fillStyle=C.free;g.globalAlpha=.2+.8*d.env;g.beginPath();g.arc(x,y,rad,0,6.2832);g.fill();g.globalAlpha=1;g.strokeStyle=C.free;g.lineWidth=1.5;g.beginPath();g.arc(x,y,18,0,6.2832);g.stroke();",
    "if(d.k){g.fillStyle=C.free;g.globalAlpha=pOn?.85:.3;g.fillRect(x-10,y-10,20,20);g.globalAlpha=1;g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(x-17,y-17,34,34)}\n"
    "    else{g.fillStyle=C.free;g.globalAlpha=.2+.8*d.env;g.beginPath();g.arc(x,y,rad,0,6.2832);g.fill();g.globalAlpha=1;g.strokeStyle=C.free;g.lineWidth=1.5;g.beginPath();g.arc(x,y,18,0,6.2832);g.stroke()}")
rep(r"""  {const nb=LENS[pLen],kb=Math.floor(bp*hpb()/4);setT($('beatline'),(fb*60).toFixed(1)+' a minute'+(run?'\nbar '+(((kb%nb)+nb)%nb+1)+' of '+nb:''))}
  drawPads(run);requestAnimationFrame(draw);""","""  setT($('beatline'),(fb*60).toFixed(1)+' a minute');
  drawStrip(run);requestAnimationFrame(draw);""")
cut("/* the pads: each shows its bar of steps along the top,","function at(",r'''/* the loop's sound from start to end, with a line where each break is reading it. Breaks at other speeds run ahead of the locked one or fall behind, and jump back to it when they snap */
const scv=$('strip'),calm=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
function drawStrip(run){
  const cv=scv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,live=!!run&&pOn&&!!texPost,dimA=pOn?1:.4;c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  c.globalAlpha=dimA;c.fillStyle=C.dim;const top=24,mid=(top+H)/2,amp=(H-top-6)/2;
  for(let v=0;v<4;v++){const pk=padPeaks[v];if(!pk)continue;const n=pk.length,bw=Math.max(1,W/(4*n)-.3);for(let i=0;i<n;i++){const hh=Math.max(.5,pk[i]*amp);c.fillRect((v+i/n)/4*W,mid-hh,bw,2*hh)}}
  c.strokeStyle=C.rule;c.lineWidth=1;for(let i=1;i<4;i++){const x=Math.round(W*i/4)+.5;c.beginPath();c.moveTo(x,top);c.lineTo(x,H);c.stroke()}
  c.font='10px '+C.mono;c.textBaseline='top';const f=ctx?beatPos(ctx.currentTime)*hpNow():0;if(ancNext!=null&&f>=ancNext){ancCur=ancNext;ancNext=null}
  let any=0;for(const d of dots){if(!d.k)continue;const x=(live?voicePos(d,f):0)*W,q=ratOf(d.c),right=x>W-30;c.globalAlpha=dimA*(live?1:.5);c.fillStyle=C.free;c.fillRect(x-1,top-2,2,H-top+2);c.fillRect(x-1,any%2?12:1,2,top);c.textAlign=right?'right':'left';c.fillText(q[0]+'/'+q[1],x+(right?-3:3),any%2?12:1);any++}
  if(!any){c.globalAlpha=dimA;c.fillStyle=C.ink;c.textAlign='center';c.fillText('No breaks on the square. Set Place a to Break, then touch it.',W/2,1)}
  c.globalAlpha=1}
''')
rep("if(!d){if(dots.length<MAXD){d=mkDot(p.c,p.r);dots.push(d);if(ctx)attach(d,ctx.currentTime+.03);for(const x of dots)x.mx=0}else{d=near(p.x,p.y,1e4);place(d,p.c,p.r)}fresh=true}",
    "if(!d){if(room(putK)){d=mkDot(p.c,p.r,null,putK);dots.push(d);if(ctx)attach(d,ctx.currentTime+.03);for(const x of dots)x.mx=0}else{d=nearK(p.x,p.y,putK);place(d,p.c,p.r)}fresh=true}")
rep("else if(dots.length<MAXD){const n=mkDot(ox,oy);dots.push(n);","else if(room(putK)){const n=mkDot(ox,oy,null,putK);dots.push(n);")
# ---------------- painting the controls ----------------
rep("function paintList(){\n","function paintList(){putHint();\n")
rep("{const q=ratOf(d.c),w=rowOf(d.r);setT(li.children[0],(q[0]+'/'+q[1]).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[w.i]+(w.neg?', opposite phase':''))}",
    "{const q=ratOf(d.c),w=rowOf(d.r);setT(li.children[0],d.k?('break '+q[0]+'/'+q[1]).padEnd(11)+(q[0]===q[1]?'in step with the kick':SNAP[w.i]+(w.neg?', off the beat':'')):(q[0]+'/'+q[1]).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[w.i]+(w.neg?', opposite phase':''))}")
cut("function paintPads(){","function paintEngine(){",r'''function paintPads(){
  setT($('p-lvl-o'),Math.round(pLvl*100)+'%'+(pOn?'':' out'));
  /* how fast the locked loop is played, against the speed it was recorded at */
  if(srcL){const D=srcL.length/srcSR,b=BEATS[lBeats],own=60*b/D,now=fbeat()*hpb()*BPKS[lBpk][0]/BPKS[lBpk][1]*60,r=now/own,st=12*Math.log2(r);
    setT($('loop-name'),(lOwn?lName:'The stand-in break')+', '+D.toFixed(2)+' s');
    setT($('lbeats-o'),own.toFixed(1)+' beats a minute as recorded');
    setT($('lbpk-o'),'at 1/1 it plays at '+r.toFixed(2)+' of its speed, '+(Math.abs(st)<.05?'at pitch':Math.abs(st).toFixed(1)+' semitones '+(st<0?'down':'up')));
    setT($('loopline'),lOwn?lName:'stand-in break')}
  setT($('ltone-o'),lTone>.995?'open':Math.round(500*Math.pow(36,lTone))+' Hz');setT($('lgrit-o'),lGrit<.005?'clean':Math.round(lGrit*100)+'%');setT($('lwow-o'),lWow<.005?'steady':Math.round(lWow*100)+'%');
  $('standin').hidden=!lOwn;putHint()}
function putHint(){setT($('put-h'),putK?cnt(1)+' of '+MAXB+' breaks':cnt(0)+' of '+MAXD+' tones')}
function padCtl(){$('p-lvl').value=Math.round(pLvl*1000);$('p-on').checked=pOn;$('ltone').value=Math.round(lTone*1000);$('lgrit').value=Math.round(lGrit*1000);$('lwow').value=Math.round(lWow*1000)}
''')
# ---------------- bindings ----------------
cut("pslide('p-lvl',x=>{pLvl=x});\n","$('power').addEventListener('click'",r'''pslide('p-lvl',x=>{pLvl=x});
pslide('ltone',x=>{lTone=x});pslide('lgrit',x=>{lGrit=x});pslide('lwow',x=>{lWow=x});
$('loopfile').addEventListener('change',ev=>{const f=ev.target.files&&ev.target.files[0];ev.target.value='';loadFile(f)});
$('standin').addEventListener('click',()=>{loopKeep(null);setLoop(standIn(),'',false);loopSay('');paintCtl();touch()});
$('p-on').addEventListener('change',ev=>{pOn=ev.target.checked;paintOut();touch();texSend()});
''')
cut("    chips('pmodes',MODES,","    chips('orgs',HEADS,","    chips('putk',['Tone','Break'],x=>x,()=>putK,i=>{putK=i}),chips('lbeatsc',BEATS,x=>String(x),()=>lBeats,i=>{lBeats=i;texSend()}),chips('lbpks',BPKS,x=>x[2],()=>lBpk,i=>{lBpk=i;texSend()}),\n")
# ---------------- saved state ----------------
rep("pOn,pR,pSh,pGrid,pSwing,pLen,pLvl,lBeats,lBpk,lTone,lGrit,lWow,loop:{seg:loopSegs(),taps:loopTaps()},","pOn,pLvl,putK,lBeats,lBpk,lTone,lGrit,lWow,")
rep("dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol}))","dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k}))")
rep("const KEY='driftscrew.v1';","const KEY='driftcanon.v1';")
cut("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftorigin.v1')","\n",
    "  if(!s){try{const x=JSON.parse(localStorage.getItem('driftscrew.v1')||'null');if(x&&x.v===3){s=x;delete s.dots;delete s.ox;delete s.oy;delete s.win;s.orgMode='still'}}catch(e){}}   /* a first visit takes its levels, tempo and loop settings from Drift screw, where that page shares this site, and starts with its own dots */")
cut("pOn=s.pOn!==false;if(Array.isArray(s.pR))","loopLoad(s.loop);",
    "pOn=s.pOn!==false;pLvl=num('pLvl',0,1,pLvl);putK=s.putK===1?1:0;lBeats=int('lBeats',0,BEATS.length-1,lBeats);lBpk=int('lBpk',0,BPKS.length-1,lBpk);lTone=num('lTone',0,1,lTone);lGrit=num('lGrit',0,1,lGrit);lWow=num('lWow',0,1,lWow);",True)
rep("ox=Number.isInteger(s.ox)?clamp(s.ox,0,NC-1):0;","ox=Number.isInteger(s.ox)?clamp(s.ox,0,NC-1):4;")
rep("const src=s&&Array.isArray(s.dots)?s.dots.slice(0,MAXD):[{c:0,r:3},{c:4,r:2},{c:2,r:5}];","const src=s&&Array.isArray(s.dots)?s.dots.slice(0,MAXD+MAXB):[{c:4,r:3},{c:8,r:2},{c:4,r:1,k:1},{c:0,r:2,k:1}];")
rep("for(const o of src)dots.push(mkDot(o.c,o.r,o.vol));","for(const o of src)if(o&&room(o.k?1:0))dots.push(mkDot(o.c,o.r,o.vol,o.k));")
rep("return'drift-screw-take-'","return'drift-canon-take-'"); rep("indexedDB.open('drift-screw-takes',1)","indexedDB.open('drift-canon-takes',1)")
s=s.replace("title:'Drift screw take '","title:'Drift canon take '")
# ================= markup =================
i=s.index('<div class="pm">'); j=s.index('\n</div>\n',s.index('<div id="pads">\n',i))+8
s=s[:i]+'''<div class="pm"><span class="put"><span id="put-l">Place a</span><span class="chips" id="putk" role="group" aria-labelledby="put-l"></span></span><span class="dim" id="put-h"></span></div>
<canvas id="strip" role="img" aria-label="The loop's sound from start to end, with a line where each break on the square is reading it."></canvas>
'''+s[j:]
rep('<h1>Drift screw</h1>','<h1>Drift canon</h1>')
rep('aria-controls="w-pads">Loop</button>','aria-controls="w-pads">Loop</button>')
rep('No tones. Touch the square.','Nothing on the square. Touch it.')
cut('<p class="dim hint">Across is pitch, as a ratio of the base.','</p>','''<p class="dim hint">Across is pitch, as a ratio of the base. Up is swells per beat. The small square is the origin: drag it to any crossing. Left of it the ratios turn upside down. Below it the swells run in opposite phase, low on the kick where the others are high. Tap a dot to take it away. The thump is very low, so use headphones or speakers, or raise it an octave for a phone speaker.</p>
<p class="dim hint">A square dot is a break. Its column is its speed against the loop locked to the kick, and its pitch moves with it: at 3/2 it runs half again as fast and a fifth up, at 2/3 it drags a fifth down. Its row is how often it snaps back into step, in place of swells. Below the origin it snaps off the beat.''',False)
win='''<section class="win" id="w-pads" hidden aria-label="Loop">
<div class="win-h"><span>Loop</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">One recording, read by every break on the square at once. Set Place a to Break, above the picture of the loop, then touch the square: up to four breaks. A break on 1/1 is the loop locked to the kick, slowed the way tape is. Any other column plays the same loop faster and higher, or slower and lower, by that ratio, so the breaks are in tune with each other and in polyrhythm at once.</p>
<p class="dim hint">A break that is not on 1/1 runs ahead of the locked loop or falls behind it. Its row says how often it snaps back to where the locked loop is. On the bottom row of the grid it runs free until the tones' phase reset, set in the Beat window. The picture shows where each break is reading.</p>
<div><label class="chk"><input type="checkbox" id="p-on" checked> Loop</label></div>
<p id="loop-name"></p>
<div class="acts"><label class="btn" for="loopfile">Load a loop</label><input type="file" id="loopfile" class="vh" accept="audio/*,.wav,.aif,.aiff,.mp3,.m4a,.flac,.ogg"><button type="button" id="standin" hidden>Back to the stand-in</button></div>
<p class="dim" id="loop-msg" aria-live="polite"></p>
<p class="dim hint">Pick a sound file from this device. A drum break cut to a whole number of bars works best. It is read here and kept in this browser; it is not sent anywhere. This page and Drift screw share the one loop. Until one is loaded, the page plays a plain break of its own.</p>
<div class="ctls">
  <div><div class="row"><span id="lbeats-l">The loop is this many beats long</span><output id="lbeats-o"></output></div><div class="chips" id="lbeatsc" role="group" aria-labelledby="lbeats-l"></div><p class="dim hint">A four-bar break is 16 beats. The page guesses when a loop is loaded; set it right here if the guess is wrong.</p></div>
  <div><div class="row"><span id="lbpk-l">Loop beats to a kick</span><output id="lbpk-o"></output></div><div class="chips" id="lbpks" role="group" aria-labelledby="lbpk-l"></div><p class="dim hint">At 1, each beat of the locked loop takes one kick. At 1/2 it is twice as slow and an octave lower; at 2, twice as fast and an octave up. Every break follows.</p></div>
  <div class="ctl"><label for="ltone">Tone</label><output id="ltone-o" for="ltone"></output><input type="range" id="ltone" min="0" max="1000" step="1"><p class="dim hint">A low-pass filter. Down for a muffled loop.</p></div>
  <div class="ctl"><label for="lgrit">Grit</label><output id="lgrit-o" for="lgrit"></output><input type="range" id="lgrit" min="0" max="1000" step="1"><p class="dim hint">An old sampler: fewer bits, a coarser clock, some drive.</p></div>
  <div class="ctl"><label for="lwow">Wobble</label><output id="lwow-o" for="lwow"></output><input type="range" id="lwow" min="0" max="1000" step="1"><p class="dim hint">Tape that does not run quite steadily. The pitch drifts a little and the breaks still keep their places.</p></div>
</div>
<p class="dim hint">Each break has its own volume in the Tones window, in the list with the tones.</p>
</section>
'''
i=s.index('<section class="win" id="w-pads"'); j=s.index('</section>\n',i)+11; s=s[:i]+win+s[j:]
# ---------------- styles ----------------
cut("#pmode-h{text-align:right;line-height:1.15}\n","","#put-h{text-align:right;line-height:1.15}\n.put{display:inline-flex;align-items:center;gap:8px}\n#tl .tl-t{white-space:pre-wrap}\n"
    "#strip{display:block;width:100%;height:96px;"+"".join("height:max(96px,min(300px,calc(100%s - 196px - min(calc(100vw - 32px),448px,max(210px,calc(100%s - 286px))))));"%(u,u) for u in('vh','dvh'))+"margin-top:6px;border:1px solid var(--ink)}\n",False)
rep("#pmode-h{text-align:right;line-height:1.15}\n","")
cut("#pads{display:grid;",".pv>button{min-height:34px;padding:4px 9px;font-size:15px}\n","",True)
rep("calc(100vh - 446px)","calc(100vh - 286px)"); rep("calc(100dvh - 446px)","calc(100dvh - 286px)")
rep(":root{/* plan: Drift screw.",":root{/* plan: Drift canon.")
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift canon is a touch instrument for a phone that plays one drum loop at several speeds at once over a steady low kick. A square dot on a grid of small-number ratios is a break: '
     'its column is its speed and pitch against the loop locked to the kick, and its row is how often it snaps back into step. Round dots are drone tones on the same grid. '
     'Load a loop of your own, tone, grit and wobble, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift canon</title>',s,count=1)
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
for w in ['padLive','lpOn','lpTaps','loopSend','liveSend','fromEngine','GRIDS','LENS','MODES','pGrid','pSwing','pLen','pMode','pR[','pSh','padPat','drawPads','setLen','wipe(','pcv','barSteps','Drift screw take','drift-screw-take','pmode','plens','pgrids','pswing','pclear','Pads.rhythm','Pads.slice','SPD']:
    if w in s: print('  still mentions',w,s.count(w))
