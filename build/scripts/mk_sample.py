# Drift sample: Drift euclid with a microphone and with the loop as the tones' wave.
# Microphone, in the Kit window, records up to 30 seconds and makes it the loop (mic.js). The waveform Sample, in Timbre, gives each tone one cycle cut from the loop, with a Place slider (smp.js).
# The page keeps its loop in a store of its own, so a voice recorded here does not take the place of the loop the other pages share; on a first visit it reads theirs.
# Made from the built page of Drift euclid, which it leaves as it is.
import os,re,datetime
P='/home/claude/'
s=open(P+'drift-euclid/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)
for i in ('id="mic"','id="smp-at"','smpScan','micStart'): assert i not in s,i

# ---------------- its own name, save and takes; a first visit starts from Drift euclid as it was left, or Drift path ----------------
rep('<title>Drift euclid</title>','<title>Drift sample</title>')
rep('<h1>Drift euclid</h1>','<h1>Drift sample</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift sample: a phone sound instrument. Talk or sing into the microphone, or load a sound: the drums are cut from it, and the drone tones take their waveform from it, one cycle each, in small-number ratios on a touch square. With Euclidean swells, five drums and a bass.">')
rep("const KEY='drifteuclid.v1',firstPath=false","const KEY='driftsample.v1',firstPath=false")
rep("localStorage.getItem(KEY)||localStorage.getItem('driftpath.v1')||","localStorage.getItem(KEY)||localStorage.getItem('drifteuclid.v1')||localStorage.getItem('driftpath.v1')||")
rep("'drift-euclid-takes'","'drift-sample-takes'")
rep("return'drift-euclid-take-'","return'drift-sample-take-'")
rep("'Drift euclid take '","'Drift sample take '")

# ---------------- the loop is kept in this page's own store; with nothing there yet, the other pages' loop is read and left alone ----------------
rep("function loopDb(){return new Promise(res=>{if(inClaude||!window.indexedDB){res(null);return}try{const q=indexedDB.open('drift-screw-loop',1);",
    "function loopDb(nm){return new Promise(res=>{if(inClaude||!window.indexedDB){res(null);return}try{const q=indexedDB.open(nm||'drift-sample-loop',1);")
rep("if(rec)x.objectStore('loop').put(rec,'file');else x.objectStore('loop').delete('file');","x.objectStore('loop').put(rec||{gone:1},'file');")
rep("""async function loopBack(nb){const db=await loopDb();if(!db)return;try{const rec=await new Promise((ok,no)=>{const q=db.transaction('loop','readonly').objectStore('loop').get('file');q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)});
    if(rec&&rec.bytes){await takeBytes(rec.bytes,rec.name||'your loop',BEATS[nb]);paintCtl()}}catch(e){}}""",
"""async function loopBack(nb){const get=async nm=>{const db=await loopDb(nm);if(!db)return null;return new Promise((ok,no)=>{const q=db.transaction('loop','readonly').objectStore('loop').get('file');q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)})};
  try{let rec=await get();if(rec===undefined)rec=await get('drift-screw-loop');if(rec&&rec.bytes){await takeBytes(rec.bytes,rec.name||'your loop',BEATS[nb]);paintCtl()}}catch(e){}}""")

# ---------------- the sample as the tones' wave ----------------
rep("const WAVES=[['sine','Sine',1],['triangle','Triangle',1.1],['square','Square',.38],['sawtooth','Saw',.42],['organ','Organ',.6],['string','String',1]];",
    "const WAVES=[['sine','Sine',1],['triangle','Triangle',1.1],['square','Square',.38],['sawtooth','Saw',.42],['organ','Organ',.6],['string','String',1],['sample','Sample',1]];")
rep("function setWave(o){if(wave==='string'){o.type='sine';return}if(wave==='organ')",open(P+'scripts/smp.js',encoding='utf-8').read()+"function setWave(o,d){if(wave==='sample'){const w=d?smpWave(d):null;if(w)o.setPeriodicWave(w);else{o.type='sine';if(d)d.si=-1}return}if(d)d.si=-1;if(wave==='string'){o.type='sine';return}if(wave==='organ')")
rep("d.a=ctx.createOscillator();setWave(d.a);d.a.frequency.value=f;","d.a=ctx.createOscillator();setWave(d.a,d);d.a.frequency.value=f;")
rep("strAll();else for(const d of dots){d.mx=0;if(d.a)setWave(d.a)}}","strAll();else for(const d of dots){d.mx=0;if(d.a)setWave(d.a,d)}}")
rep("peaks();bufSend();texSend();kitCut()}","peaks();bufSend();texSend();kitCut();smpNew()}")
# Place is kept with the waveform, in the save and in each scene
rep("depth,wander,resetN,wave,es:esOut(),","depth,wander,resetN,wave,sa:+sAt.toFixed(3),es:esOut(),")
rep("if(WAVES.some(w=>w[0]===q.wave))wave=q.wave;","if(WAVES.some(w=>w[0]===q.wave))wave=q.wave;sAt=n(q.sa,sAt,0,1);")
rep("const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),","const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],es:esOut(),sa:+sAt.toFixed(3),")
rep("if(WAVES.some(w=>w[0]===s.wave))wave=s.wave;","if(WAVES.some(w=>w[0]===s.wave))wave=s.wave;sAt=num('sa',0,1,sAt);")
rep('<p class="dim" id="str-msg" hidden></p>',
    '<p class="dim" id="str-msg" hidden></p><p class="dim" id="smp-msg" hidden></p><p class="dim hint">Sample takes each tone\'s wave from the loop in the Kit window, which can be a file or what the microphone heard: one cycle of the sound, cut where it has a pitch, and played round and round at the tone\'s own pitch. A voice sung or spoken low comes out dark and large; the same voice on a high tone comes out small and bright. Until there is a loop of your own, the tones stay sines.</p>')
rep('Colour bends the string\'s pitch a little.</p></div>',
    'Colour bends the string\'s pitch a little.</p></div>\n'
    '  <div class="ctl" id="smp-ctl" hidden><label for="smp-at">Place</label><output id="smp-at-o" for="smp-at"></output><input type="range" id="smp-at" min="0" max="1000" step="1"><p class="dim hint">Place is where in the sound the first tone\'s cycle is cut, so sliding it goes through the sound\'s vowels. Each tone cuts its own cycle further on, in the order of their turns, so a chord is several moments of the sound at once.</p></div>')

# ---------------- the microphone ----------------
# it is the first thing in the Kit window, so it is there as the window opens
rep('<p class="sub first">One drum</p>\n<div class="chips" id="clwhoc"',
    '<p class="sub first">Your voice</p>\n'
    '<div class="acts" id="microw"><button type="button" id="mic" aria-pressed="false">Microphone</button></div><p class="dim" id="mic-msg" aria-live="polite"></p>\n'
    '<p class="dim hint">Microphone listens for up to 30 seconds; touch it again to end. The page goes quiet while it listens. What it heard becomes the loop: Sounds, further down, goes to Loop, so the drums are cut from it, and the tones take their wave from it (Timbre, Waveform, Sample). It is kept in this browser for next time and is never sent anywhere. A loop kept here is this page\'s own; the other Drift pages keep theirs.</p>\n<p class="sub">One drum</p>\n<div class="chips" id="clwhoc"')
rep("#kit-msg{margin-left:10px}","#kit-msg{margin-left:10px}#mic-msg{margin:6px 0 0}#mic-msg:empty{display:none}#smp-msg{margin:6px 0 0}")
rep("\n/* ---------- saving and reloads ---------- */\n","\n"+open(P+'scripts/mic.js',encoding='utf-8').read()+"\n/* ---------- saving and reloads ---------- */\n")
rep("amFlip,mul:()=>bMul,","amFlip,mul:()=>bMul,smp:()=>smpTab(),sAt:()=>sAt,wave:()=>wave,kit:()=>kitOn,mg:()=>master?master.gain.value:null,loop:()=>({own:lOwn,name:lName,n:srcL?srcL.length:0,sr:srcSR}),hits:()=>KIT?KIT.sl.length:0,cyc:i=>{const T=smpTab();if(!T||!T.fr[i])return null;const c=smpCycle(srcL,srcR||srcL,srcSR,T.fr[i],T.voiced);return{re:Array.from(c.re),im:Array.from(c.im),P:c.P,K:c.K,H:c.H}},")

stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).strftime('%-d %b, %H:%M')
m=re.search(r'This copy was built [^<]*?\.</p>',s); assert m
s=s.replace(m.group(0),'This copy was built '+stamp+'.</p>')
os.makedirs(P+'drift-sample',exist_ok=True)
open(P+'drift-sample/index.html','w',encoding='utf-8').write(s)
print('built',len(s))
