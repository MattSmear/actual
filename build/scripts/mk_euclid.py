# Drift euclid: Drift path with a Euclidean ring on the tones' swells and on the bass's wobble (euclid.js).
# Made from the built page of Drift path, which it leaves as it is. The wobble that took its speed from the swells (Swelling) is not on this page.
import os,re,datetime
P='/home/claude/'
s=open(P+'drift-path/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift path as it was left ----------------
rep('<title>Drift path</title>','<title>Drift euclid</title>')
rep('<h1>Drift path</h1>','<h1>Drift euclid</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift euclid: a phone sound instrument. Drone tones in small-number ratios on a touch square, whose swells follow a Euclidean ring, hits spread over steps as the drums\' are, with five drums and a bass whose wobble has a ring of its own.">')
rep("const KEY='driftpath.v1',firstPath=(()=>{try{return!localStorage.getItem('driftpath.v1')}catch(e){return false}})()","const KEY='drifteuclid.v1',firstPath=false")
rep("localStorage.getItem(KEY)||localStorage.getItem('drifthenke.v1')||localStorage.getItem('driftdrifter.v1')","localStorage.getItem(KEY)||localStorage.getItem('driftpath.v1')||localStorage.getItem('drifthenke.v1')||localStorage.getItem('driftdrifter.v1')")
rep("'drift-path-takes'","'drift-euclid-takes'")
rep("return'drift-path-take-'","return'drift-euclid-take-'")
rep("'Drift path take '","'Drift euclid take '")

# ---------------- the swells' ring ----------------
rep("/* each tone: one oscillator, its loudness swelled by a clock-locked cosine */",open(P+'scripts/adsr.js',encoding='utf-8').read()+open(P+'scripts/euclid.js',encoding='utf-8').read()+"/* each tone: one oscillator, its loudness swelled by a clock-locked turn of the swells' ring */")
# the oscillator that swells a tone turns once for a whole ring, and plays the ring's turn from where the count of steps stands
rep("const lfoF=d=>fbCur*amRate(d)*(1+d.dev);","const lfoF=d=>fbCur*amRate(d)*(1+d.dev)/EU.n;")
rep("o.setPeriodicWave(waveAt(2*Math.PI*frac(amRate(d)*(beatPos(T)-K0)+amFlip(d))));o.frequency.value=lfoF(d);d.devA=d.dev;","o.setPeriodicWave(euWave(frac((amRate(d)*beatPos(T)+amFlip(d)-euTurn(d))/EU.n)));o.frequency.value=lfoF(d);d.devA=d.dev;")
# each tone's turn is kept with the tone, and the list of tones says it
rep("sg:d.sg,tp:tpOut(d)}","sg:d.sg,tp:tpOut(d),tu:d.tu}",2)
rep("tpIn(mkDot(d.c,d.r,d.vol,d.k,d.sg),d.tp)","tuIn(tpIn(mkDot(d.c,d.r,d.vol,d.k,d.sg),d.tp),d.tu)")
rep("tpIn(mkDot(o.c,o.r,o.vol,0,0),o.tp)","tuIn(tpIn(mkDot(o.c,o.r,o.vol,0,0),o.tp),o.tu)")
rep("txtOf(d.c).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[w.i]+(w.neg?', opposite phase':''))}","(euTurn(d),txtOf(d.c)).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[w.i]+(w.i?', turn '+d.tu:'')+(w.neg?', opposite phase':''))}")
# the turn goes from nothing to one about its average, so the tone's own level sits at that average and the turn is laid on it at full depth
rep("g.gain.value=0;g.gain.setTargetAtTime(d.amp*depth/2,T,.012);","g.gain.value=0;g.gain.setTargetAtTime(d.amp*depth,T,.012);")
rep("d.ga.gain.setTargetAtTime(d.amp*(1-am/2),now,.05);","d.ga.gain.setTargetAtTime(d.amp*(1-am*(1-euMu())),now,.05);")
rep("if(d.lg&&now>d.lfoT+.08)d.lg.gain.setTargetAtTime(d.amp*am/2,now,.05);","if(d.lg&&now>d.lfoT+.08)d.lg.gain.setTargetAtTime(d.amp*am,now,.05);")
# kept in the scene and in the save
rep(",gRing,depth,wander,resetN,wave,",",gRing,eu:[EU.k,EU.n],depth,wander,resetN,wave,es:esOut(),",s.count(",gRing,depth,wander,resetN,wave,"))
rep("function plPut(q){if(!q)return;q=kOnFix(q);","function plPut(q){if(!q)return;q=kOnFix(q);if(euIn(q.eu))euApply();esIn(q.es);")
rep("const snap=()=>({v:3,dr:1,gA,tpN,","const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),")
rep("if(s&&s.tpN>=1&&s.tpN<=32)tpN=TPS[tpIdx(+s.tpN)];","if(s&&s.tpN>=1&&s.tpN<=32)tpN=TPS[tpIdx(+s.tpN)];if(s)euIn(s.eu);if(s)esIn(s.es);")
rep('<div class="ctl"><label for="depth">Swell depth</label><output id="depth-o" for="depth"></output><input type="range" id="depth" min="0" max="1000" step="1"></div>',
    '<div class="ctl"><label for="depth">Swell depth</label><output id="depth-o" for="depth"></output><input type="range" id="depth" min="0" max="1000" step="1"></div>\n'
    '  <div class="ctl"><label for="eu-k">Swells</label><output id="eu-k-o" for="eu-k"></output><input type="range" id="eu-k" min="1" max="16" step="1"></div>\n'
    '  <div class="ctl"><label for="eu-n">Steps</label><output id="eu-n-o" for="eu-n"></output><input type="range" id="eu-n" min="1" max="16" step="1"><p class="ring" id="eu-pic" aria-hidden="true"></p><p class="dim hint">The swells have a ring, as each drum has. A tone\'s row says how fast the steps come. Of every so many steps, so many swell, spread as evenly as they will go; on the rest the tone stays down. Every tone turns the same ring, each at its own row\'s speed, so a slow row plays the same figure slowly. Each tone\'s ring is turned a different number of steps round, 1 for the first tone, 2 for the next and so on, so they do not all swell on the same steps; the list of tones says each one\'s turn. With as many swells as steps it is the plain swell.</p></div>\n'
    '  <div><span id="esm-l">Each hit is</span><div class="chips" id="esmc" role="group" aria-labelledby="esm-l"></div>'
    '<svg id="es-pic" viewBox="0 0 320 56" width="100%" role="img" aria-label="The tones\' loudness over the ring in the shape as set, with a dot under each step that hits"><line x1="0" y1="40" x2="320" y2="40" stroke="currentColor" stroke-width=".5" opacity=".5"/><polyline id="es-line" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><g id="es-dots"></g></svg>'
    '<p class="dim hint">A swell rises to its top on the step, as a plain swell does. A strike is struck on the step and shaped by four sliders. Attack is how long it takes to reach the top. Decay is how long it takes to fall from there to the Sustain level, where it stays until the step ends. Release is how long it then takes to fall away. The times are in steps, so every row plays the same shape at its own speed. With Sustain at nothing it is a strike that dies away; with Sustain full and a short Release it is a gate, on for the step and off. The drawing is the ring in the shape as set, from silence at the thin line.</p></div>\n'
    '  <div class="ctl es-x" hidden><label for="es-a">Attack</label><output id="es-a-o" for="es-a"></output><input type="range" id="es-a" min="0" max="1000" step="1"></div>\n'
    '  <div class="ctl es-x" hidden><label for="es-d">Decay</label><output id="es-d-o" for="es-d"></output><input type="range" id="es-d" min="0" max="1000" step="1"></div>\n'
    '  <div class="ctl es-x" hidden><label for="es-s">Sustain</label><output id="es-s-o" for="es-s"></output><input type="range" id="es-s" min="0" max="1000" step="1"></div>\n'
    '  <div class="ctl es-x" hidden><label for="es-r">Release</label><output id="es-r-o" for="es-r"></output><input type="range" id="es-r" min="0" max="1000" step="1"></div>')

# ---------------- the wobble's ring ----------------
# the page: kept with the bass in saves and scenes, and sent with the wobble
rep("const bState=()=>({bMg:1,bMul,bLine,bSnd,bVo,bRt,","const bState=()=>({bMg:1,bEu:[BE.k,BE.n],bLine,bSnd,bVo,bRt,")
# a save with the speed taken from the swells, which this page does not have, comes back as Mixed, which is how that went with no tone sounding
rep("if(q.bVo!=null&&BRT[q.bRt]!==undefined)bRt=q.bRt;bMul=q.bMul?1:0;","if(q.bVo!=null){const r=q.bRt===7?5:q.bRt;if(BRT[r]!==undefined)bRt=r}beIn(q.bEu);")
rep("bwob:bSnd&&!CL[5].sn?{k:bVo,rt:BRT[bRt],d:+bDp.toFixed(3),h:bHold}:null","bwob:bSnd&&!CL[5].sn?{k:bVo,rt:BRT[bRt],d:+bDp.toFixed(3),h:bHold,e:bePat()}:null")
rep("BRT=[1,2,3,4,6,0,-1,-2];","BRT=[1,2,3,4,6,0,-1];")
rep("let bLine=1,bSnd=1,bVo=1,bRt=7,","let bLine=1,bSnd=1,bVo=1,bRt=6,")
rep("I=fmIdx();voiceSend();swSend(now,run);","I=fmIdx();voiceSend();")
rep('<div class="brow" id="bmulrow" hidden><span id="bmul-l">The swells are</span><div class="chips" id="bmulc" role="group" aria-labelledby="bmul-l"></div></div>',
    '<div class="mix" role="group" aria-label="The wobble\'s ring: how many open"><label for="be-k">Open</label><input id="be-k" type="range" min="1" max="16" step="1"><output id="be-k-o" for="be-k"></output></div>\n'
    '<div class="mix" role="group" aria-label="The wobble\'s ring: steps"><label for="be-n">Steps</label><input id="be-n" type="range" min="1" max="16" step="1"><output id="be-n-o" for="be-n"></output></div>\n'
    '<p class="ring" id="be-pic" aria-hidden="true"></p>')
rep("chips('bmulc',['Added','Multiplied'],x=>x,()=>bMul,i=>{bMul=i}),()=>{$('bmulrow').hidden=BRT[bRt]!==-2},chips('brtc',BRT,","euPaint,esPaint,chips('esmc',['Swells','Strikes'],x=>x,()=>ES.m,i=>{ES.m=i;esApply()}),chips('brtc',BRT,")
i=s.index(" Swelling takes the wobble's speed from the tones:"); j=s.index("With no tone sounding it goes as Mixed does.",i)+len("With no tone sounding it goes as Mixed does.")
s=s[:i]+" The wobble has a ring as well: of every so many wobbles (Steps), so many open, spread as evenly as they will go, and on the rest the bass stays shut, a plain low note. By the beat the ring is counted from the bar; with Each note, and on the dub line, it is counted in wobbles as they come. With as many open as steps, every wobble opens."+s[j:]
# the sliders of both rings. While a finger is on the swells' ring the tones take it up at most seven times a second, and once more when it is let go
rep("$('tp-clear').addEventListener('click',()=>{for(const d of dots)d.tp=null;paintCtl();touch()});",
    "$('tp-clear').addEventListener('click',()=>{for(const d of dots)d.tp=null;paintCtl();touch()});\n"
    "{let t0=0;const go=(tones,fin)=>{if(tones){const now=performance.now();if(fin||now-t0>140){t0=now;euApply()}}paintCtl();touch()};\n"
    " for(const[id,R,tones]of[['eu',()=>EU,1],['be',()=>BE,0]]){$(id+'-k').addEventListener('input',e=>{const r=R();euSet(r,+e.target.value,r.n);go(tones)});$(id+'-n').addEventListener('input',e=>{const r=R();euSet(r,r.k,+e.target.value);go(tones)});for(const x of['-k','-n'])$(id+x).addEventListener('change',()=>go(tones,1))}}\n"
    # the four sliders of a strike. While a finger is on one the tones take the shape up at most six times a second, and once more when it is let go
    "{let t0=0;const go=fin=>{const now=performance.now();if(fin||now-t0>160){t0=now;esApply()}esPaint();touch()};\n"
    " for(const k of['a','d','r']){$('es-'+k).addEventListener('input',e=>{ES[k]=esTo(k,e.target.value/1000);go()});$('es-'+k).addEventListener('change',()=>go(1))}\n"
    " $('es-s').addEventListener('input',e=>{ES.s=e.target.value/1000;go()});$('es-s').addEventListener('change',()=>go(1));$('depth').addEventListener('input',()=>esDraw())}")
rep("</style>",".ring{margin:6px 0 2px;font-size:15px;letter-spacing:.22em;line-height:1.2;word-break:break-all}.es-x[hidden]{display:none!important}#es-pic{display:block;margin:8px 0 2px}\n</style>",s.count("</style>"))
# the engine: which wobble this is, counted from the bar when the wobble goes by the beat, and in wobbles as they come when it goes by the note
rep("wobPos(t,W){const b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=W.rt>0?W.rt:[2,3,2,4,2,6][((h%6)+6)%6],u=(W.rt>0?b:b-2*h)*r;return u-Math.floor(u)}",
    "wobPos(t,W){const b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=W.rt>0?W.rt:[2,3,2,4,2,6][((h%6)+6)%6],u=(W.rt>0?b:b-2*h)*r;this.wj=W.rt>0?Math.floor(u):Math.floor(h/6)*38+[0,4,10,14,22,26][((h%6)+6)%6]+Math.floor(u);return u-Math.floor(u)}")
rep("let u;if(dub){lp+=dlp;if(lp>=1)lp=v.one?1:lp-1;u=lp}else u=(i&7)&&v.u!=null?v.u:this.wobPos(t0+i/sr,W);v.u=u;",
    "let u;if(dub){lp+=dlp;if(lp>=1){if(v.one)lp=1;else{lp-=1;v.j=this.wn=(this.wn|0)+1}}u=lp}else if((i&7)&&v.u!=null)u=v.u;else{u=this.wobPos(t0+i/sr,W);v.j=this.wj}v.u=u;")
# a wobble the ring leaves out stays shut
rep("const c=(.5-.5*Math.cos(TAU*(W.rt===-2&&v.cr>=0?v.cr:v.one?Math.pow(u,.8):u)))*v.ac;m+=km*(c-m);",
    "const E=W.e,c=E&&E.length&&!E[(((v.j|0)%E.length)+E.length)%E.length]?0:(.5-.5*Math.cos(TAU*(W.rt===-2&&v.cr>=0?v.cr:v.one?Math.pow(u,.8):u)))*v.ac;m+=km*(c-m);")
rep("if(!q.s)v.lp=0;","if(!q.s){v.lp=0;v.j=this.wn=(this.wn|0)+1}")
rep("this.v.push({k:13,t:0,W,a,at:a,f,fg:0,ph:0,p2:0,gt,ae:0,up:1,gl:0,lp:0,rt,one,ac,m:0,","this.v.push({k:13,t:0,W,a,at:a,f,fg:0,ph:0,p2:0,gt,ae:0,up:1,gl:0,lp:0,j:this.wn=(this.wn|0)+1,rt,one,ac,m:0,")
# for the tests
rep("scene:()=>plI,tpOff:()=>tpOff,","scene:()=>plI,tpOff:()=>tpOff,eu:()=>EU,be:()=>BE,es:()=>ES,depth:()=>depth,amFlip,")

# ---------------- the waveform String: each tone a Karplus-Strong string (tstr.js), tuned by the tone's own oscillator and picked by its own swell ----------------
rep("const WAVES=[['sine','Sine',1],['triangle','Triangle',1.1],['square','Square',.38],['sawtooth','Saw',.42],['organ','Organ',.6]];",
    "const WAVES=[['sine','Sine',1],['triangle','Triangle',1.1],['square','Square',.38],['sawtooth','Saw',.42],['organ','Organ',.6],['string','String',1]];")
rep("function setWave(o){if(wave==='organ')","function setWave(o){if(wave==='string'){o.type='sine';return}if(wave==='organ')")
rep("/* the same classes, handed to the audio thread as text */",open(P+'scripts/tstr.js',encoding='utf-8').read()+"/* the same classes, handed to the audio thread as text */")
rep("else this.h.run(null,null,c[0],c[1],c[0].length)}return true}});\";",
    "else this.h.run(null,null,c[0],c[1],c[0].length)}return true}});\"+ToneStr.toString()+\"\\nregisterProcessor('tonestr',class extends AudioWorkletProcessor{static get parameterDescriptors(){return[{name:'f',defaultValue:110,minValue:8,maxValue:9000,automationRate:'k-rate'},{name:'det',defaultValue:0,minValue:-4800,maxValue:4800,automationRate:'k-rate'}]}constructor(o){super();const p=(o&&o.processorOptions)||{};this.h=new ToneStr(sampleRate,p.f,p.seed);this.dead=false;this.port.onmessage=e=>{const m=e.data;if(m&&m.stop)this.dead=true;else if(m&&m.ask)this.port.postMessage({picks:this.h.picks,f:this.h.ft});else this.h.msg(m)}}process(i,o,q){const out=o[0]&&o[0][0];if(out){const f=q.f[0]*Math.pow(2,q.det[0]/1200);if(f>8&&f<20000)this.h.ft=f;this.h.run((i[1]&&i[1][0])||null,out,out.length)}return!this.dead}});\";")
# a tone's string goes on where its oscillator went, and is told the tone's pitch as a number (and the tones' wobble in cents), so it takes a new note at once. Where the audio thread is not there, the oscillator goes straight on, as a sine
rep("d.a.connect(d.ga);d.ga.connect(d.g);d.g.connect(d.an);","strIn(d,f);d.ga.connect(d.g);d.g.connect(d.an);")
rep("function attach(d,T){if(!ctx||d.a||d.k)return;",
    "function strIn(d,f){d.ks=d.kt=null;if(wave==='string'&&engine==='audio'){try{const k=new AudioWorkletNode(ctx,'tonestr',{numberOfInputs:2,numberOfOutputs:1,outputChannelCount:[1],channelCount:1,channelCountMode:'explicit',processorOptions:{f,seed:(Math.random()*4294967296)>>>0}});k.parameters.get('f').value=f;wobSum.connect(k.parameters.get('det'));k.connect(d.ga);d.ks=k;return}catch(e){}}d.a.connect(d.ga)}\n"
    "function strAll(){if(!ctx)return;const T=ctx.currentTime+.03;for(const d of dots)if(!d.k&&d.a){detach(d);attach(d,T)}}\n"
    "function attach(d,T){if(!ctx||d.a||d.k)return;")
rep("function detach(d){ampPart(d);","function detach(d){if(d.ks){const k=d.ks,t=d.kt;d.ks=d.kt=null;setTimeout(()=>{try{k.port.postMessage({stop:1});wobSum.disconnect(k.parameters.get('det'));k.disconnect();t&&t.disconnect()}catch(e){}},700)}ampPart(d);")
# the swell goes to the string as well, before Swell depth, switched over at the very moment a new swell takes over from an old one
rep("if(d.lfo){const o=d.lfo,g=d.lg;try{g.gain.cancelScheduledValues(T);g.gain.setTargetAtTime(0,T,.012);o.stop(T+.2)}catch(e){}setTimeout(()=>{try{o.disconnect();g.disconnect()}catch(e){}},Math.max(0,T-ctx.currentTime)*1000+500)}\n  d.lfo=d.lg=null;d.sw=null;if(!amRate(d))return;",
    "if(d.lfo){const o=d.lfo,g=d.lg,k=d.kt;try{g.gain.cancelScheduledValues(T);g.gain.setTargetAtTime(0,T,.012);o.stop(T+.2);if(k)k.gain.setValueAtTime(0,T)}catch(e){}setTimeout(()=>{try{o.disconnect();g.disconnect();k&&k.disconnect()}catch(e){}},Math.max(0,T-ctx.currentTime)*1000+500)}\n  d.lfo=d.lg=d.kt=null;d.sw=null;if(d.ks)try{d.ks.port.postMessage({lfo:amRate(d)?1:0})}catch(e){}if(!amRate(d))return;")
rep("o.connect(g);g.connect(d.ga.gain);o.start(T);","o.connect(g);g.connect(d.ga.gain);o.start(T);if(d.ks){const k=ctx.createGain();k.gain.value=0;k.gain.setValueAtTime(1,T);o.connect(k);k.connect(d.ks,0,1);d.kt=k}")
rep("if(d.a){d.a.frequency.setTargetAtTime(f,now,.03);","if(d.a){d.a.frequency.setTargetAtTime(f,now,.03);if(d.ks)d.ks.parameters.get('f').setValueAtTime(f,now);")
# choosing String, or leaving it, takes the tones off and puts them back, wired the other way
rep("i=>{wave=WAVES[i][0];for(const d of dots){d.mx=0;if(d.a)setWave(d.a)}}",
    "i=>{const was=wave;wave=WAVES[i][0];if((was==='string')!==(wave==='string'))strAll();else for(const d of dots){d.mx=0;if(d.a)setWave(d.a)}}")
rep("texReady=engineUp();","texReady=engineUp();texReady.then(()=>{if(wave==='string'&&engine==='audio'&&dots.some(d=>d.a&&!d.ks))strAll()});")
rep('<div><span id="wave-l">Waveform</span><div class="chips" id="waves" role="group" aria-labelledby="wave-l"></div></div>',
    '<div><span id="wave-l">Waveform</span><div class="chips" id="waves" role="group" aria-labelledby="wave-l"></div><p class="dim" id="str-msg" hidden></p><p class="dim hint">String makes each tone a plucked string, the string of Karplus and Strong: a loop one cycle of the note long that is filled with a burst of noise and takes a little off its top each time round, so a note starts bright and darkens as it rings. It is picked on the hits of its ring, in Swells or Strikes, and no two picks are alike. Swell depth still says how much the level follows the swell; right down, you hear the picks alone. A tone on the bottom row is picked once and rings on, settling toward a plain tone. When its tone changes note, on a path or under a finger, the string is on the new note at once and rings on. Colour does not reach a string.</p></div>')
rep("\n/* ---------- saving and reloads ---------- */\n","\npaints.push(()=>{const m=$('str-msg'),on=wave==='string'&&(engine==='page'||canThread===false);m.hidden=!on;if(on)setT(m,'String needs the audio thread, which this browser will not start. The tones are sines.')});\n/* ---------- saving and reloads ---------- */\n")
rep("amFlip,mul:()=>bMul,","amFlip,mul:()=>bMul,ks:d=>!!d.ks,")

# ---------------- shorter steps for both rings, and the tones' octaves (2 Jan 2027; the helpers are in adsr.js) ----------------
# the swells: a tone's steps come SX times as fast as its row says
rep("const amRate=d=>{const a=rowOf(d.r).a;return a[0]/a[1]},amFlip=","const amRate=d=>{const a=rowOf(d.r).a;return a[0]/a[1]*SX},amFlip=")
rep("it is the plain swell.</p></div>",
    "it is the plain swell.</p></div>\n"
    '  <div><span id="sx-l">A step is</span><div class="chips" id="sxc" role="group" aria-labelledby="sx-l"></div>'
    '<p class="dim hint">How long a step of the swells\' ring is, against what the tone\'s row says: all of it, a half, a third or a quarter. At a quarter a tone on the 4 a beat row has 16 steps a beat, which is fast enough to be heard as a buzz as much as a rhythm.</p></div>')
rep("chips('fmrs',FMR,x=>x[1],()=>fmr,i=>{fmr=i}),","chips('fmrs',FMR,x=>x[1],()=>fmr,i=>{fmr=i}),chips('sxc',SXS,x=>x===1?'1':'1/'+x,()=>SX-1,i=>{SX=SXS[i];esApply()}),chips('bxc',SXS,x=>x===1?'1':'1/'+x,()=>BX-1,i=>{BX=SXS[i]}),")
rep("wave,es:esOut(),","wave,es:esOut(),sx:SX,",s.count("wave,es:esOut(),"))
rep("const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),","const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),sx:SX,")
rep("esIn(q.es);","esIn(q.es);sxIn(q.sx);")
rep("if(s)esIn(s.es);","if(s)esIn(s.es);if(s)sxIn(s.sx);")
# the wobble: BX wobbles where there was one. By the beat, the count of wobbles is that many times as fast; with Each note, and on the dub line, a note has that many
rep('<p class="ring" id="be-pic" aria-hidden="true"></p>',
    '<p class="ring" id="be-pic" aria-hidden="true"></p>\n'
    '<div class="brow"><span id="bx-l">A step is</span><div class="chips" id="bxc" role="group" aria-labelledby="bx-l"></div></div>\n'
    '<p class="dim hint">How long a wobble is, against what Wobbles a beat says: all of it, a half, a third or a quarter. With Each note a note has that many wobbles in place of one.</p>')
rep("h('be-pic',0);","h('be-pic',0);h('bx-l',1);")
rep("h:bHold,e:bePat()}","h:bHold,e:bePat(),x:BX}")
rep("BRT[bRt]<0?4/Q.l[j]:BRT[bRt]||Q.r[j];","(BRT[bRt]<0?4/Q.l[j]:BRT[bRt]||Q.r[j])*BX;")
rep("bState=()=>({bMg:1,bEu:[BE.k,BE.n],","bState=()=>({bMg:1,bEu:[BE.k,BE.n],bX:BX,")
rep("beIn(q.bEu);","beIn(q.bEu);bxIn(q.bX);")
rep("wobPos(t,W){const b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=W.rt>0?W.rt:[2,3,2,4,2,6][((h%6)+6)%6],u=(W.rt>0?b:b-2*h)*r;this.wj=W.rt>0?Math.floor(u):Math.floor(h/6)*38+[0,4,10,14,22,26][((h%6)+6)%6]+Math.floor(u);return u-Math.floor(u)}",
    "wobPos(t,W){const X=W.x>1?W.x:1,b=(t-this.tref)*this.fb,h=Math.floor(b/2),r=(W.rt>0?W.rt:[2,3,2,4,2,6][((h%6)+6)%6])*X,u=(W.rt>0?b:b-2*h)*r;this.wj=W.rt>0?Math.floor(u):(Math.floor(h/6)*38+[0,4,10,14,22,26][((h%6)+6)%6])*X+Math.floor(u);return u-Math.floor(u)}")
rep("dlp=v.rt*this.fb/sr,","WX=W.x>1?W.x:1,dlp=v.rt*WX*this.fb/sr,")
rep("if(lp>=1){if(v.one)lp=1;else{lp-=1;v.j=this.wn=(this.wn|0)+1}}u=lp}","if(lp>=1){if(v.one&&(v.wc=(v.wc|0)+1)>=WX)lp=1;else{lp-=1;v.j=this.wn=(this.wn|0)+1}}u=lp}")
rep("if(!q.s){v.lp=0;v.j=this.wn=(this.wn|0)+1}","if(!q.s){v.lp=0;v.wc=0;v.j=this.wn=(this.wn|0)+1}")
# the tones' octaves
rep("function mkDot(c,r,v,k,sg){return{k:k?1:0,","function mkDot(c,r,v,k,sg){return{o:1,k:k?1:0,")
rep("const fOf=d=>base*valOf(d.c);","const fOf=d=>base*valOf(d.c)*(1<<((d.o||1)-1));")
rep("dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg,tp:tpOut(d),tu:d.tu}))","dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg,tp:tpOut(d),tu:d.tu,o:d.o}))",2)
rep("tuIn(tpIn(mkDot(d.c,d.r,d.vol,d.k,d.sg),d.tp),d.tu)","ocIn(tuIn(tpIn(mkDot(d.c,d.r,d.vol,d.k,d.sg),d.tp),d.tu),d.o)")
rep("tuIn(tpIn(mkDot(o.c,o.r,o.vol,0,0),o.tp),o.tu)","ocIn(tuIn(tpIn(mkDot(o.c,o.r,o.vol,0,0),o.tp),o.tu),o.o)")
# a tap is the next octave; a held finger takes the circle away; a tone's path is kept until the tone is dragged
rep("drags.set(ev.pointerId,{org:true,x:p.x,y:p.y,moved:false});return}}","drags.set(ev.pointerId,{org:true,x:p.x,y:p.y,moved:false});holdArm(ev.pointerId);return}}")
rep("tp:tpOn&&!d.k?[{t:0,c:d.c,r:d.r}]:null});if(tpOn&&!d.k)d.tp=null;touch();paintList()});","tp:tpOn&&!d.k?[{t:0,c:d.c,r:d.r}]:null});if(!fresh)holdArm(ev.pointerId);touch();paintList()});")
rep("if(s.org){if(Math.hypot(p.x-s.x,p.y-s.y)>8){s.moved=true;orgDrag=true}","if(s.org){if(Math.hypot(p.x-s.x,p.y-s.y)>8){s.moved=true;orgDrag=true;holdOff(s)}")
rep("if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved||s.fresh){if(s.moved&&!s.tp&&s.d.tp)s.d.tp=null;","if(Math.hypot(p.x-s.x,p.y-s.y)>8){s.moved=true;holdOff(s)}if(s.moved||s.fresh){if(s.moved&&s.d.tp)s.d.tp=null;")
rep("function endDrag(ev,cancel){const s=drags.get(ev.pointerId);if(!s)return;drags.delete(ev.pointerId);","function endDrag(ev,cancel){const s=drags.get(ev.pointerId);if(!s)return;drags.delete(ev.pointerId);holdOff(s);")
rep("if(!cancel&&!s.moved){const d=near(s.x,s.y,26);if(d)removeDot(d);else if(room(putK)){","if(!cancel&&!s.moved&&!s.gone){const d=near(s.x,s.y,26);if(d){if(!d.k)ocUp(d)}else if(room(putK)){")
rep("if(!cancel&&!s.fresh&&!s.moved&&performance.now()-s.t<450)removeDot(s.d);","if(!cancel&&!s.fresh&&!s.moved&&!s.gone&&!s.d.k)ocUp(s.d);")
# the number in the circle, drawn after the origin's handle so a tone that sits on the origin shows its number too
rep("g.fillRect(orgX-7,orgY-7,14,14);g.strokeRect(orgX-7,orgY-7,14,14);g.lineWidth=1;",
    "g.fillRect(orgX-7,orgY-7,14,14);g.strokeRect(orgX-7,orgY-7,14,14);g.lineWidth=1;\n"
    "  g.font='600 13px system-ui,-apple-system,sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';for(const d of dots)if(!d.k){const t=String(d.o||1);g.lineWidth=3;g.strokeStyle=C.paper;g.strokeText(t,d.px,d.py+.5);g.fillStyle=C.ink;g.fillText(t,d.px,d.py+.5)}g.lineWidth=1;g.textAlign='start';g.textBaseline='alphabetic';")
rep("amFlip,mul:()=>bMul,ks:d=>!!d.ks,","amFlip,mul:()=>bMul,ks:d=>!!d.ks,org:()=>[ox,oy],sx:()=>SX,bx:()=>BX,")
rep("Tap a dot to take it away.","The number in a tone's circle is its octave: it is put down at 1, a tap takes it up one, each octave twice the pitch, and after 6 it is at 1 again. Hold a finger on a circle to take it away.")

# ---------------- the deal: the swells' ring as one line, its hits dealt round the tones (deal.js) ----------------
# Drift euclid yoked has no one ring to deal, so it is made from the page as it stands here, before the deal goes in
NODEAL=s
rep("/* each tone: one oscillator, its loudness swelled by a clock-locked turn of the swells' ring */",open(P+'scripts/deal.js',encoding='utf-8').read()+"/* each tone: one oscillator, its loudness swelled by a clock-locked turn of the swells' ring, or of the cycle it is dealt */")
# a tone's swell oscillator turns once for the whole cycle it is dealt
rep("const lfoF=d=>fbCur*amRate(d)*(1+d.dev)/EU.n;","const lfoF=d=>fbCur*amRate(d)*(1+d.dev)/(d.dq?d.dq.L:EU.n);")
rep("d.lfo=d.lg=d.kt=null;d.sw=null;if(d.ks)try{","d.lfo=d.lg=d.kt=null;d.sw=null;d.dq=null;if(d.ks)try{")
rep("o.setPeriodicWave(euWave(frac((amRate(d)*beatPos(T)+amFlip(d)-euTurn(d))/EU.n)));o.frequency.value=lfoF(d);d.devA=d.dev;",
    "d.dq=DL.on?dlCo(d):null;o.setPeriodicWave(d.dq?dlWave(d,T):euWave(frac((amRate(d)*beatPos(T)+amFlip(d)-euTurn(d))/EU.n)));o.frequency.value=lfoF(d);d.devA=d.dev;")
rep("d.ga.gain.setTargetAtTime(d.amp*(1-am*(1-euMu())),now,.05);","d.ga.gain.setTargetAtTime(d.amp*(1-am*(1-(d.dq?d.dq.mu:euMu()))),now,.05);")
rep("W=wanderPct(),I=fmIdx();voiceSend();","W=wanderPct(),I=fmIdx();voiceSend();dlTick();")
# kept in the scene and in the save
rep("wave,es:esOut(),","wave,es:esOut(),dl:dlOut(),",s.count("wave,es:esOut(),"))
rep("const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),","const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),dl:dlOut(),")
rep("if(euIn(q.eu))euApply();esIn(q.es);","if(euIn(q.eu))euApply();esIn(q.es);dlIn(q.dl);")
rep("if(s)euIn(s.eu);if(s)esIn(s.es);","if(s)euIn(s.eu);if(s)esIn(s.es);if(s)dlIn(s.dl);")
# the controls, under the strike's sliders
rep('  <div class="ctl es-x" hidden><label for="es-r">Release</label><output id="es-r-o" for="es-r"></output><input type="range" id="es-r" min="0" max="1000" step="1"></div>',
    '  <div class="ctl es-x" hidden><label for="es-r">Release</label><output id="es-r-o" for="es-r"></output><input type="range" id="es-r" min="0" max="1000" step="1"></div>\n'
    '  <div><span id="dl-l">The hits go to</span><div class="chips" id="dlc" role="group" aria-labelledby="dl-l"></div>'
    '<svg id="dl-pic" viewBox="0 0 320 4" width="100%" role="img" aria-label="Which tone has each hit: a row for each tone, highest at the top, over one round of the deal"></svg><p class="dim" id="dl-say"></p>'
    '<p class="dim hint">Every tone: each tone plays every hit of the ring. Dealt round: the ring is one line, and its hits are dealt round the tones as a fill\'s are round the drums, a hand of steps to one tone and then the next, so the chord speaks as a melody. Hand is how many steps one tone holds before the next takes over; at 1 step every hit goes to the next tone. Deal again draws another order for the tones. Tones on one row share the line and sound one at a time; tones on other rows take their hands on their own clock. A steady tone is left out of the deal and drones on. The drawing is who has each hit, highest tone at the top.</p></div>\n'
    '  <div class="ctl dl-x" hidden><label for="dl-h">Hand</label><output id="dl-h-o" for="dl-h"></output><input type="range" id="dl-h" min="1" max="8" step="1"></div>\n'
    '  <div class="dl-x" hidden><button type="button" id="dl-new">Deal again</button></div>')
rep("chips('esmc',['Swells','Strikes'],x=>x,()=>ES.m,i=>{ES.m=i;esApply()}),","chips('esmc',['Swells','Strikes'],x=>x,()=>ES.m,i=>{ES.m=i;esApply()}),chips('dlc',['Every tone','Dealt round'],x=>x,()=>DL.on,i=>{DL.on=i}),dlPaint,")
rep("$('es-s').addEventListener('change',()=>go(1));$('depth').addEventListener('input',()=>esDraw())}",
    "$('es-s').addEventListener('change',()=>go(1));$('depth').addEventListener('input',()=>esDraw())}\n"
    "$('dl-h').addEventListener('input',e=>{DL.h=clamp(Math.round(+e.target.value),1,8);dlPaint();touch()});$('dl-new').addEventListener('click',()=>{dlAgain();dlPaint();touch()});")
rep(".es-x[hidden]{display:none!important}",".es-x[hidden],.dl-x[hidden]{display:none!important}#dl-pic{display:block;margin:8px 0 2px}#dl-say{margin:4px 0 0}#dl-say:empty{display:none}#dl-new{min-height:38px;margin-top:4px}",s.count(".es-x[hidden]{display:none!important}"))
# the list of tones says each one's hand
rep("(w.i?', turn '+d.tu:'')","(w.i?(DL.on?dlSay(d):', turn '+d.tu):'')")
rep("amFlip,mul:()=>bMul,ks:d=>!!d.ks,","amFlip,mul:()=>bMul,ks:d=>!!d.ks,dl:()=>DL,dlOrd:()=>dlOrd().map(d=>d.id),dq:d=>d.dq?{L:d.dq.L,p:d.dq.p,T:d.dq.T,mu:d.dq.mu,Q:Array.from(d.dq.Q)}:null,")

stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).strftime('%-d %b, %H:%M')
m=re.search(r'This copy was built [^<]*?\.</p>',s); assert m
s=s.replace(m.group(0),'This copy was built '+stamp+'.</p>')
os.makedirs(P+'drift-euclid',exist_ok=True)
open(P+'drift-euclid/index.html','w',encoding='utf-8').write(s)
os.makedirs(P+'scripts/out',exist_ok=True)
open(P+'scripts/out/drift-euclid-nodeal.html','w',encoding='utf-8').write(NODEAL.replace(re.search(r'This copy was built [^<]*?\.</p>',NODEAL).group(0),'This copy was built '+stamp+'.</p>'))
print('built',len(s))
