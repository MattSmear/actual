# Drift drifted: Drift drifter as it was before its drums went back onto rings. Drift monotonous with the stab and the Fuzz row's own voice cut out: tones, the drum figure, a bass, scenes and the form, and the amplifier for the tones.
# Made from the built page of Drift monotonous, so whatever that page's drums, bass, tones and scenes are, these are.
import os,re
s=open('/home/claude/drift-monotonous/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift monotonous as it was left ----------------
rep('<title>Drift monotonous</title>','<title>Drift drifted</title>')
rep('<h1>Drift monotonous</h1>','<h1>Drift drifted</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift drifted: a phone sound instrument. Drone tones in small-number ratios on a touch square, one drum figure whose rows go round at their own lengths, a bass line, scenes, and an amplifier to put the tones through. Nothing else.">')
rep("const KEY='driftmonotonous.v1'","const KEY='driftdrifted.v1'")
rep("localStorage.getItem(KEY)||'null')","localStorage.getItem(KEY)||localStorage.getItem('driftdrifter.v1')||localStorage.getItem('driftmonotonous.v1')||'null')")
rep("'drift-monotonous-takes'","'drift-drifted-takes'")
rep("return'drift-monotonous-take-'","return'drift-drifted-take-'")
rep("'Drift monotonous take '","'Drift drifted take '")

# ---------------- the stab is out ----------------
rep("slev:2.2*sLvl*sLvl,","slev:0,")
rep("fr=[kRow(),FIG.r[1],FIG.r[2],FIG.r[3],FIG.r[4],FIG.r[7],FIG.r[5]]","fr=[kRow(),FIG.r[1],FIG.r[2],FIG.r[3],FIG.r[4],FIG.r[7],FIG.r[5].map(()=>0)]")
# the two rows that are gone are kept empty, so that nothing of them shows in the pads or counts toward how long the figure takes to come round
rep("function rngTick(){chTick();","function rngTick(){for(const q of [5,6])if(FIG.r[q].some(v=>v))FIG.r[q]=FIG.r[q].map(()=>0);chTick();")
rep("figSpan=()=>FIG.r.reduce((l,a,q)=>{const n=!q&&kFour?4:a.length;","figSpan=()=>FIG.r.reduce((l,a,q)=>{const n=q===5||q===6?1:!q&&kFour?4:a.length;")

# ---------------- the Fuzz row's own voice is out: no strings, no catch. The amplifier stays, for the tones ----------------
rep("cbTick(run);const on=run&&fz&&gFeed!==1,","const on=false,")
i=s.index("/* The bar, as a table of sound one bar long."); j=s.index("cbNextBar=B+1;cbNextId=t.id})}}",i)+len("cbNextBar=B+1;cbNextId=t.id})}}")
assert 8000<j-i<16000,(j-i)
s=s[:i]+s[j:]
rep("strPost=m=>strNode.port.postMessage(m);cbNow='';cbNextId=''","strPost=m=>strNode.port.postMessage(m)")
rep("strPost=m=>h.set(m);cbNow='';cbNextId=''","strPost=m=>h.set(m)")
assert 'cbTick' not in s and 'catchLib' not in s and 'cbNow' not in s
# the amplifier takes the tones and nothing else. It starts out of the way; a save or a scene from Drift monotonous keeps it on only if the tones were going through it there
rep("let fz=true,gFeed=0,","let fz=false,gFeed=1,")
rep("fz=s.fz!==false;gFeed=idx('gFeed',FEEDS,gFeed);","fz=s.fz!==false&&(s.dr===1||s.gFeed===1||s.gFeed===2);gFeed=1;")
rep("fz=q.fz!==false;gFeed=ix(q.gFeed,FEEDS,gFeed);","fz=q.fz!==false&&(q.dr===1||q.gFeed===1||q.gFeed===2);gFeed=1;")
rep("const snap=()=>({v:3,","const snap=()=>({v:3,dr:1,")
rep("const plTake=()=>({","const plTake=()=>({dr:1,")
rep("chips('feedc',AMPS,x=>x,()=>fz?gFeed+1:0,i=>{if(i)gFeed=i-1;fz=!!i;gSet=0;ampSet()})","chips('feedc',['Off','On'],x=>x,()=>fz?1:0,i=>{gFeed=1;fz=!!i;gSet=0;ampSet()})")
# switched on for the first time, it is set as the Try button Tones in set it
rep("if(airFirst){gGain=.15;airFirst=false}","if(airFirst){gGain=.75;gBlur=.9;gGlide=.4;gTone=.55;airFirst=false}")
# the echo repeated the stab and the guitars, so it goes with them
rep("echoOut.gain.setTargetAtTime(1.4*eLvl*eLvl,ctx.currentTime,.05)}","echoOut.gain.setTargetAtTime(0,ctx.currentTime,.05)}")
rep("echoOut.gain.value=1.4*eLvl*eLvl;","echoOut.gain.value=0;")

# ---------------- the figure's second view is the bass alone, with the whole height to itself ----------------
rep("if(figView){if(q<5)return null;const u=T/3.6;return[FTOP+u*(q-5),q===7?1.6*u:u]}","if(figView)return q===7?[FTOP,T]:null;")
rep("let q=figView?7:4;for(let k=figView?5:0;k<(figView?8:5);k++){","let q=figView?7:4;for(let k=figView?7:0;k<(figView?8:5);k++){")
rep("for(let q=0;q<3;q++){FIG.r[5+q]=B.r[q];FIG.p[5+q]=B.p[q]}","for(let q=2;q<3;q++){FIG.r[5+q]=B.r[q];FIG.p[5+q]=B.p[q]}")
rep("chips('figviewc',['Drums','Band'],","chips('figviewc',['Drums','Bass'],")

# ---------------- what is no longer there to set is no longer shown ----------------
css=("\n/* Drift drifter: the stab, the strings, the catch bar and the echo are cut */\n"
     "label[for=s-lvl],#s-lvl,#s-lvl-o,label[for=e-lvl],#e-lvl,#e-lvl-o,label[for=m-soct],#m-soct,#m-soct-o,label[for=m-slen],#m-slen,#m-slen-o,label[for=s-shim],#s-shim,#s-shim-o,label[for=s-soft],#s-soft,#s-soft-o,"
     "#m-sevrow,#m-etrow,#stabsub,#stabhint,#edrowbc,#g-setB,#pickc,#try-l,#gsets,#gmixB,#gmixC{display:none!important}\n#gmixA{display:grid!important}\n")
rep("</style>",css+"</style>",s.count("</style>"))
rep('<p class="sub">Stab and echo</p>','<p class="sub" id="stabsub">Stab and echo</p>')
rep('<div class="brow"><span id="m-et-l">Echo, steps later</span>','<div class="brow" id="m-etrow"><span id="m-et-l">Echo, steps later</span>')
rep('<label for="g-lvl">Guitars</label>','<label for="g-lvl">Amplifier</label>')
# the Fuzz window is the amplifier: its switch and its four sliders, and one explanation
i=s.index('<section class="win" id="w-fuzz"'); j=s.index('</section>',i); w=s[i:j]
w=re.sub(r'<p class="dim hint"[^>]*>.*?</p>\n?','',w,flags=re.S)
w=w.replace('aria-label="Guitars"','aria-label="Amplifier"').replace('<div class="win-h"><span>Guitars</span>','<div class="win-h"><span>Amplifier</span>')
assert '<span>Amplifier</span>' in w and 'id="gmixA"' in w
w=w.replace('<div class="mix" id="gmixC"','<p class="dim hint">The amplifier is for the tones: On puts them through it, and they go on sounding plain beside it. Gain is how hard it is driven, from a little warmth to a wall. Blur smears what comes out of it. Glide lets its pitch sag and come back, once in two bars. Tone is how bright it is. Its level is Amplifier, in the Levels window. The guitar on the square is the same amplifier to hold: across is where it sits between left and right, up is more Gain, Blur and Glide and a darker Tone, and a touch that does not slide switches it off and on.</p>\n<div class="mix" id="gmixC"')
s=s[:i]+w+s[j:]

# ---------------- the explanations say what is here ----------------
rep("the stab as a bowl struck once in two bars, the low bass line,","the low bass line,",2)
rep(" The band: the stab, the guitars' picks (Fuzz) and the bass. Drums and Band, under the figure, choose which ring's lanes show; both go on playing."," And a bass. Drums and Bass, under the figure, choose which lanes show; both go on playing.")
rep("and how the kick, the snare, the guitars and the levels are set.","and how the kick, the snare, the amplifier and the levels are set.")
rep("New makes another set of the lanes that are showing and leaves the other ring alone; for the band it writes the bass to go with the kick as it stands, and gives the guitars one to three picks.","New makes another set of the lanes that are showing and leaves the others alone; for the bass it writes a line to go with the kick as it stands.")
rep(" The band is drawn the same way: the stab is likeliest on every beat, four on the floor, and the guitars likeliest on the offbeats, the skank; Stray at nothing gives exactly those."," The bass is drawn the same way, from the usual odds.")
rep("and the skin, the wood, the shaker, the stab and the guitars each get a length of their own,","and the skin, the wood and the shaker each get a length of their own,")
rep("when the tones swell, when the guitars are up and just after you touch the square,","when the tones swell and just after you touch the square,")
rep('<p class="dim hint">The stab is your tones struck as one bell-like chord, on the steps of its row in the figure.','<p class="dim hint" id="stabhint" hidden>The stab is your tones struck as one bell-like chord, on the steps of its row in the figure.')
rep("K kick, Sk skin, W wood, Sn snare, Sh shaker, St stab, Fz guitars, B bass.","K kick, Sk skin, W wood, Sn snare, Sh shaker, B bass.")
rep("The figure: the lanes of the drums, or of the band, each a cycle of its own length.","The figure: the lanes of the drums, or the bass, each a cycle of its own length.")


# ---------------- no guitar on the square. The amplifier has no place of its own: what comes out of it comes from where each tone's circle is ----------------
rep("gtrDraw(g);","")
rep("if(dG<24&&(!dn||","if(false&&dG<24&&(!dn||")
rep("let gPan=.5,gtrHl=0;","let gPan=.5,gtrHl=-1e9;")
rep("/* where the guitars sit: one to the left of the place chosen and one to the right, each shared between the two sides at equal power. In the middle this is the sound as it was, .9 to its own side and .3 to the other; towards an edge the two close up */",
    "/* the amplifier has no place of its own. The tones reach it already placed, each by its circle and the head, the left side into one amplifier and the right into the other, and each amplifier goes out on its own side only, at the loudness the tones have on that side (ampPlace). So what it does to a tone is heard from where that tone's circle is */")
rep("{const sp=.2952*(1-.5*Math.abs(2*gPan-1));amps.forEach((a,c)=>{const u=clamp(gPan+(c?sp:-sp),0,1)*Math.PI/2,own=c?Math.sin(u):Math.cos(u),oth=c?Math.cos(u):Math.sin(u);a.near.gain.setTargetAtTime(.9487*own,t,.03);a.far.gain.setTargetAtTime(.9487*oth,t,.03)})}",
    "amps.forEach(a=>{a.far.gain.setTargetAtTime(0,t,.03)});ampPlace();")
# An amplifier driven hard presses everything to much the same loudness, so the side a tone is on, and how far off it is, would be lost inside it (measured: 5.4 dB between the ears going in, 0.0 coming out).
# They are put back after it: each side of the amplifier is turned to the loudness the tones have at that ear, taken together and weighted by how loud each is
rep("function strTick(run){flipTick(run);",
    "function ampPlace(){if(!ctx||!amps||!fz)return;let L=0,R=0,W=0;for(const d of dots){if(d.k)continue;const w=d.vol*d.vol+1e-4;let gl=1,gr=1;if(space){const p=dotXY(d),e=ears(p.x/PW*ROOM,p.y/PW*ROOM,hx*ROOM,hy*PH/PW*ROOM,ha);gl=e.gl;gr=e.gr}L+=w*gl*gl;R+=w*gr*gr;W+=w}\n"
    "  const t=ctx.currentTime;amps[0].near.gain.setTargetAtTime(1.1*(W?Math.sqrt(L/W):1),t,.06);amps[1].near.gain.setTargetAtTime(1.1*(W?Math.sqrt(R/W):1),t,.06)}\n"
    "function strTick(run){flipTick(run);ampPlace();")
rep("The amplifier is for the tones: On puts them through it, and they go on sounding plain beside it. Gain is how hard it is driven, from a little warmth to a wall. Blur smears what comes out of it. Glide lets its pitch sag and come back, once in two bars. Tone is how bright it is. Its level is Amplifier, in the Levels window. The guitar on the square is the same amplifier to hold: across is where it sits between left and right, up is more Gain, Blur and Glide and a darker Tone, and a touch that does not slide switches it off and on.",
    "The amplifier is for the tones. On puts them through it, in place of the plain tones. It has no place of its own: what it does to a tone is heard from where that tone's circle is, so with Space on a tone to the left of the head is fuzzed on the left. With Space off every tone is in the middle, and so is the amplifier. Gain is how hard it is driven, from a little warmth to a wall. Blur smears what comes out of it. Glide lets the tones sag in pitch and come back, once in two bars. Tone is how bright it is. Its level is Amplifier, in the Levels window.")
# its own stamp, so that a copy of this page can be told from the one before it
import datetime
_st=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=8)).strftime('%-d %b, %H:%M')
_m=re.search(r'(<p class="dim" id="build">This copy was built )[^<]*(</p>)',s); assert _m
s=s[:_m.start()]+_m.group(1)+_st+'.'+_m.group(2)+s[_m.end():]
os.makedirs('/home/claude/drift-drifted',exist_ok=True)
open('/home/claude/drift-drifted/index.html','w',encoding='utf-8').write(s); print('built',len(s.encode()))
