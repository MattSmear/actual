# Drift path: Drift henke with tones that walk a drawn path (paths.js) and a wobble whose speed is taken from the tones' swells (couple.js).
# Made from the built page of Drift henke, which it leaves as it is.
import os,re,datetime
P='/home/claude/'
s=open(P+'drift-henke/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift henke as it was left, with the wobble on the swells ----------------
rep('<title>Drift henke</title>','<title>Drift path</title>')
rep('<h1>Drift henke</h1>','<h1>Drift path</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift path: a phone sound instrument. Drone tones in small-number ratios on a touch square that walk paths you draw, stepping from note to note, with five drums and a bass on six faders. The bass wobbles faster as the tones swell.">')
rep("const KEY='drifthenke.v1'","const KEY='driftpath.v1',firstPath=(()=>{try{return!localStorage.getItem('driftpath.v1')}catch(e){return false}})()")
rep("localStorage.getItem(KEY)||localStorage.getItem('driftdrifter.v1')","localStorage.getItem(KEY)||localStorage.getItem('drifthenke.v1')||localStorage.getItem('driftdrifter.v1')")
rep("'drift-henke-takes'","'drift-path-takes'")
rep("return'drift-henke-take-'","return'drift-path-take-'")
rep("'Drift henke take '","'Drift path take '")
rep("fsBack(s?s.kitF:null);","if(firstPath&&s){if(bSnd===1)bRt=7;for(const q of PL)if(q&&q.bSnd===1)q.bRt=7}fsBack(s?s.kitF:null);")

# ---------------- tones that walk ----------------
rep("function tick(dt){",open(P+'scripts/paths.js',encoding='utf-8').read()+"function tick(dt){")
rep("amp:0,lfoT:0,","amp:0,lfoT:0,tp:null,tq:-1,sw:null,")
rep("headStep(dt);faceStep(dt);orgStep(dt);","headStep(dt);faceStep(dt);orgStep(dt);tpStep();")
# a drag draws the path, or with Still chosen takes a walking tone's path away
rep("d.drag=true;drags.set(ev.pointerId,{d,x:p.x,y:p.y,t:performance.now(),fresh,moved:false});touch();paintList()});",
    "d.drag=true;drags.set(ev.pointerId,{d,x:p.x,y:p.y,t:performance.now(),fresh,moved:false,tp:tpOn&&!d.k?[{t:0,c:d.c,r:d.r}]:null});if(tpOn&&!d.k)d.tp=null;touch();paintList()});")
rep("if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved||s.fresh){place(s.d,p.c,p.r);touch()}});",
    "if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved||s.fresh){if(s.moved&&!s.tp&&s.d.tp)s.d.tp=null;place(s.d,p.c,p.r);if(s.tp){const L=s.tp[s.tp.length-1];if((L.c!==s.d.c||L.r!==s.d.r)&&s.tp.length<64)s.tp.push({t:(performance.now()-s.t)/1000,c:s.d.c,r:s.d.r})}touch()}});")
rep("s.d.drag=false;if(!cancel&&!s.fresh&&!s.moved&&performance.now()-s.t<450)removeDot(s.d);go();touch();paintList()}",
    "s.d.drag=false;if(!cancel&&s.tp&&s.tp.length>1){const T=(performance.now()-s.t)/1000;s.d.tp={n:tpN,D:Math.max(T,s.tp[s.tp.length-1].t+.05),p:s.tp};s.d.tq=-1}if(!cancel&&!s.fresh&&!s.moved&&performance.now()-s.t<450)removeDot(s.d);go();touch();paintList();paintCtl()}")
# the paths, drawn under the tones: dotted, through the crossings
rep("  for(const d of dots){measure(d);const p=dotXY(d),x=p.x,y=p.y,rad=",
    "  {const cx=q=>(clamp(q.c,0,NC-1)+.5)*cw,cy=q=>bot-(clamp(q.r,0,NR-1)+.5)*rh,ln=(pp,a)=>{if(pp.length<2)return;g.strokeStyle=C.free;g.globalAlpha=a;g.lineWidth=2.5;g.lineCap='round';g.setLineDash([.5,6]);g.beginPath();pp.forEach((q,i)=>i?g.lineTo(cx(q),cy(q)):g.moveTo(cx(q),cy(q)));g.stroke();g.setLineDash([]);g.lineCap='butt';g.lineWidth=1;g.globalAlpha=1};for(const d of dots)if(d.tp)ln(d.tp.p,.6);for(const q of drags.values())if(q.tp)ln(q.tp,1)}\n"
    "  for(const d of dots){measure(d);const p=dotXY(d),x=p.x,y=p.y,rad=")
# kept in saves and in scenes
rep("dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg}))","dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg,tp:tpOut(d)}))",2)
rep("dots=q.dots.slice(0,24).map(d=>mkDot(d.c,d.r,d.vol,d.k,d.sg));","dots=q.dots.slice(0,24).map(d=>tpIn(mkDot(d.c,d.r,d.vol,d.k,d.sg),d.tp));")
rep("dots.push(mkDot(o.c,o.r,o.vol,0,0));","dots.push(tpIn(mkDot(o.c,o.r,o.vol,0,0),o.tp));")
rep("const snap=()=>({v:3,dr:1,gA,","const snap=()=>({v:3,dr:1,gA,tpN,")
# a scene's paths pick up where they left off: the count of the scene being left is kept, and the one coming in takes its own up again
rep("function plGoto(i){if(i===plI||!PL[i])return;PL[plI]=plTake();plI=i;plPut(PL[i]);touch()}",
    "function plGoto(i){if(i===plI||!PL[i])return;const tb=tpLine(rngAt);PL[plI]=plTake();tpLeave(PL[plI],tb);plI=i;tpEnter(PL[i],tb);plPut(PL[i]);touch()}")
rep("function plAdd(){if(PL.length>=4)return;PL[plI]=plTake();PL.push(plTake());plI=PL.length-1;rngPaint();touch()}",
    "function plAdd(){if(PL.length>=4)return;PL[plI]=plTake();tpLeave(PL[plI],tpLine(null));PL.push(plTake());plI=PL.length-1;rngPaint();touch()}")
rep("PL.splice(plI,1);plI=Math.min(plI,PL.length-1);plPut(PL[plI]);touch()}","PL.splice(plI,1);plI=Math.min(plI,PL.length-1);tpEnter(PL[plI],tpLine(null));plPut(PL[plI]);touch()}")
rep("kSpd=num('kSpd',0,1,.5);","kSpd=num('kSpd',0,1,.5);if(s&&s.tpN>=1&&s.tpN<=32)tpN=TPS[tpIdx(+s.tpN)];")
# the window: it is Paths now, with the tones first and the origin after
rep('<section class="win" id="w-origin" hidden aria-label="Origin">\n<div class="win-h"><span>Origin</span>','<section class="win" id="w-origin" hidden aria-label="Paths">\n<div class="win-h"><span>Paths</span>')
rep('aria-controls="w-origin">Origin</button>','aria-controls="w-origin">Paths</button>')
rep('<div class="ctls">\n  <div><span id="org-l">Origin</span>',
'''<div class="ctls">
  <div><span id="tp-l">Tones</span><div class="chips" id="tps" role="group" aria-labelledby="tp-l"></div><p class="dim" id="tp-say" aria-live="polite"></p><button type="button" id="tp-clear" hidden>Stop them all</button><p class="dim hint">Still: a drag moves a tone, and it stays where you leave it. My path: a drag draws a path for the tone through the crossings you pass, and the tone walks it there and back, at the pace you drew it. It steps: on a sixteenth it goes from one note to the next, and from one swell to the next as it changes row. A touch on empty ground and a drag makes a new tone that walks. With Still chosen, dragging a walking tone takes its path away. A tap takes a tone away, as ever.</p></div>
  <div><span id="tpn-l">The next path you draw goes there and back every <output id="tp-n-o" for="tp-n"></output></span><input id="tp-n" type="range" min="0" max="1000" step="1" aria-labelledby="tpn-l"><p class="dim hint">From 1 beat to 32. Whole beats are the wide stops; up to 8 beats there are quarter beats between them, and up to 16, halves. Each tone keeps the length it was drawn with, and all the paths in a scene are counted from the same beat. So a path of 3 beats meets the bar every 12 beats, and one of 4¼ beats comes round a sixteenth later each time. The count stops while another scene plays: when a scene comes back, its paths carry on from where they left off, so a path longer than its scene's turn is heard through, a turn at a time.</p></div>
</div>
<p class="sub">The origin</p>
<div class="ctls">
  <div><span id="org-l">Origin</span>''')
rep("chips('orgs',HEADS,","chips('tps',TPM,x=>x,()=>tpOn?1:0,i=>{tpOn=!!i}),()=>{const e=$('tp-n'),t=tpSay(tpN);if(!tpDrag)e.value=Math.round(tpPos(tpN)*1000);setT($('tp-n-o'),t);e.setAttribute('aria-valuetext',t)},()=>{const n=dots.filter(d=>d.tp).length;setT($('tp-say'),n?n+(n>1?' tones are':' tone is')+' walking':'');$('tp-clear').hidden=!n},chips('orgs',HEADS,")
rep("$('org-clear').addEventListener('click',","$('tp-clear').addEventListener('click',()=>{for(const d of dots)d.tp=null;paintCtl();touch()});\n"
    # the length slider: while a finger is on it only the words follow it; when it is let go the thumb sits in the middle of its stop. The arrow keys go a stop at a time
    "{const e=$('tp-n');e.addEventListener('pointerdown',()=>{tpDrag=true});e.addEventListener('input',()=>{tpN=tpAt(+e.value/1000);const t=tpSay(tpN);setT($('tp-n-o'),t);e.setAttribute('aria-valuetext',t);touch()});e.addEventListener('change',()=>{tpDrag=false;paintCtl();touch()});for(const k of['pointerup','pointercancel','blur'])e.addEventListener(k,()=>{tpDrag=false});\n"
    " e.addEventListener('keydown',ev=>{const d=ev.key==='ArrowRight'||ev.key==='ArrowUp'?1:ev.key==='ArrowLeft'||ev.key==='ArrowDown'?-1:0;if(!d)return;ev.preventDefault();tpN=TPS[Math.min(TPS.length-1,Math.max(0,tpIdx(tpN)+d))];paintCtl();touch()})}\n"
    "$('org-clear').addEventListener('click',")
rep("</style>","#tps button{min-width:0}#tp-n{display:block;width:100%;height:32px;margin:8px 0 2px}#tp-n-o{font-weight:600;white-space:nowrap}#tp-say{margin:5px 0 0}#tp-say:empty{display:none}#tp-clear{margin-top:6px;min-height:38px}#tp-clear[hidden]{display:none}\n</style>",s.count("</style>"))

# ---------------- the wobble, taken from the swells ----------------
# the page keeps each swell's clock and tells the engine
rep("d.lfo=d.lg=null;if(!amRate(d))return;","d.lfo=d.lg=null;d.sw=null;if(!amRate(d))return;")
rep("o.start(T);d.lfo=o;d.lg=g;d.lfoT=T}","o.start(T);d.lfo=o;d.lg=g;d.lfoT=T;d.sw={T,p:frac(amRate(d)*(beatPos(T)-K0)+amFlip(d)),f:lfoF(d)}}")
rep("for(const d of dots)if(d.lfo){d.lfo.frequency.setValueAtTime(lfoF(d),tc);d.devA=d.dev}","for(const d of dots)if(d.lfo){swKeep(d,tc);d.lfo.frequency.setValueAtTime(lfoF(d),tc);d.devA=d.dev}")
rep("if(d.lfo&&Math.abs(d.dev-d.devA)>1e-5){d.lfo.frequency.setValueAtTime(lfoF(d),now+.01);d.devA=d.dev}","if(d.lfo&&Math.abs(d.dev-d.devA)>1e-5){swKeep(d,now+.01);d.lfo.frequency.setValueAtTime(lfoF(d),now+.01);d.devA=d.dev}")
rep("I=fmIdx();voiceSend();","I=fmIdx();voiceSend();swSend(now,run);")
# the engine
rep("  set(o){if(o.clock)this.pend=o.clock;\n    /* a figure and settings marked `at` wait for that step","  set(o){if(o.sw){this.sw=o.sw;this.swn=o.rn|0;this.swm=o.mu?1:0}if(o.clock)this.pend=o.clock;\n    /* a figure and settings marked `at` wait for that step")
rep("  wobPos(t,W){",open(P+'scripts/couple.js',encoding='utf-8').read()+"  wobPos(t,W){")
rep("const c=(.5-.5*Math.cos(TAU*(v.one?Math.pow(u,.8):u)))*v.ac;m+=km*(c-m);",
    "if(W.rt===-2&&(!(i&7)||v.cr==null))v.cr=this.swPh(t0+i/sr);const c=(.5-.5*Math.cos(TAU*(W.rt===-2&&v.cr>=0?v.cr:v.one?Math.pow(u,.8):u)))*v.ac;m+=km*(c-m);")
# a rate of its own among the wobble's, and the one this page begins on
# only Each note gives each note a wobble of its own and a length to match: with the swells setting the speed, notes last as they do at any other speed
rep("v=this.v.find(v=>v.k===13&&!v.rel),one=W.rt<0,n1=","v=this.v.find(v=>v.k===13&&!v.rel),one=W.rt===-1,n1=")
rep("BRT=[1,2,3,4,6,0,-1];","BRT=[1,2,3,4,6,0,-1,-2];")
rep("x=>x<0?'Each note':x?String(x):'Mixed'","x=>x===-2?'Swelling':x<0?'Each note':x?String(x):'Mixed'")
rep("let bLine=1,bSnd=1,bVo=1,bRt=6,","let bLine=1,bSnd=1,bVo=1,bRt=7,")
# added or multiplied: a choice that shows with Swelling, kept with the bass in saves and scenes
rep("const bState=()=>({bMg:1,bLine,bSnd,bVo,bRt,","const bState=()=>({bMg:1,bMul,bLine,bSnd,bVo,bRt,")
rep("if(q.bVo!=null&&BRT[q.bRt]!==undefined)bRt=q.bRt;","if(q.bVo!=null&&BRT[q.bRt]!==undefined)bRt=q.bRt;bMul=q.bMul?1:0;")
rep('<div class="brow"><span id="brt-l">Wobbles a beat</span><div class="chips" id="brtc" role="group" aria-labelledby="brt-l"></div></div>',
    '<div class="brow"><span id="brt-l">Wobbles a beat</span><div class="chips" id="brtc" role="group" aria-labelledby="brt-l"></div></div>\n<div class="brow" id="bmulrow" hidden><span id="bmul-l">The swells are</span><div class="chips" id="bmulc" role="group" aria-labelledby="bmul-l"></div></div>')
rep("chips('brtc',BRT,","chips('bmulc',['Added','Multiplied'],x=>x,()=>bMul,i=>{bMul=i}),()=>{$('bmulrow').hidden=BRT[bRt]!==-2},chips('brtc',BRT,")
rep("</style>","#bmulrow[hidden]{display:none}#bmulc{gap:4px}#bmulc button{min-width:0;padding:5px 9px}\n</style>",s.count("</style>"))
rep("Mixed changes speed, by the half bar, or by the note on the dub line.","Mixed changes speed, by the half bar, or by the note on the dub line. Swelling takes the wobble's speed from the tones: 1 a beat when every tone's swell is down, 6 a beat when every one is up, and between as they rise and fall, so the wobble hurries and slackens with the tones. A steady tone counts as always up. Added: the speed follows how far up the swells are on average. Multiplied: the swells are multiplied together, so the wobble is fast only when they are all up at once and slow the rest of the time, and the differences between the swells' rates come into its rhythm. It starts afresh whenever the swells are put back on the kick. With no tone sounding it goes as Mixed does.")

stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).strftime('%-d %b, %H:%M')
m=re.search(r'This copy was built [^<]*?\.</p>',s); assert m
s=s.replace(m.group(0),'This copy was built '+stamp+'.</p>')
os.makedirs(P+'drift-path',exist_ok=True)
open(P+'drift-path/index.html','w',encoding='utf-8').write(s)
print('built',len(s))
