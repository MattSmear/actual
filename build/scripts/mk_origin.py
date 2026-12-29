# Build Drift origin from the Drift textures page: a movable origin on the square, and hits remade as slaps and drips.
import re
s=open('/home/claude/drift-textures/index.html',encoding='utf-8').read()
H=open('/home/claude/scripts/hits-origin.js',encoding='utf-8').read().strip('\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
# ---- engine ----
a=s.index('/*HITS<*/')+9; b=s.index('/*>HITS*/'); s=s[:a]+'\n'+H+'\n'+s[b:]
# ---- names ----
rep('<title>Drift textures</title>','<title>Drift origin</title>')
s,n=re.subn(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Drift origin is a touch-pad drone, drum and texture instrument for a phone. You touch a square to place tones over a steady low kick. The origin of the square can be dragged anywhere on its grid: left of it the pitch ratios turn upside down, below it the swells run in opposite phase. A stream of slaps and drips on a Euclidean rhythm, locked to the kick, runs from rain to a sizzle to a break slapped out by hand. It has swing, FM, reverb and hiss, a listener you can move, and recording. A plain black-on-white page. Also a drone maker and Euclidean drum machine.">',s); assert n==1
rep('<h1>Drift textures</h1>','<h1>Drift origin</h1>')
rep('<p class="lede">A steady thump, tones that swell in ratio with it, and a stream of hits on a Euclidean rhythm. The beat is the base pitch, many octaves down. Touch the square to place a tone.</p>',
    '<p class="lede">A steady thump, tones that swell in ratio with it, and a stream of slaps and drips on a Euclidean rhythm. Touch the square to place a tone. Drag the small square to move the origin.</p>')
rep("Across is pitch, as a ratio of the base. Up is swells per beat. Tap a dot to take it away.",
    "Across is pitch, as a ratio of the base. Up is swells per beat. The small square is the origin: drag it to any crossing. Left of it the ratios turn upside down. Below it the swells run in opposite phase, low on the kick where the others are high. Tap a dot to take it away.")
rep("return'drift-textures-take-'","return'drift-origin-take-'"); rep("title:'Drift textures take '","title:'Drift origin take '")
# ---- textures: slaps and drips ----
rep('<p class="dim">One stream of short hits, locked to the kick: rain, a sizzle, a drum break, and what lies between.</p>',
    '<p class="dim">One stream of slaps and drips, locked to the kick: rain, a sizzle, a break slapped out by hand, and what lies between.</p>')
rep('<p class="dim">Small is a short bright tick. Large is a long low drum.</p>','<p class="dim">Small is a fingertip or a fine droplet. Large is a flat hand on something hollow, or a fat drop.</p>')
rep('On the pattern it sorts them into low, middle and high.','On the pattern it sorts them into large, middle and small.')
rep('  <div class="ctl"><label for="ringk">Ring</label><output id="ringk-o" for="ringk"></output><input type="range" id="ringk" min="0" max="1000" step="1"><p class="dim">Noise at one end, pitch at the other. The pitches are the base, its fifth and their octaves.</p></div>',
    '  <div class="ctl"><label for="wetk">Wet</label><output id="wetk-o" for="wetk"></output><input type="range" id="wetk" min="0" max="1000" step="1"><p class="dim">Dry at one end: a slap, the smack of a hand and the thud of what it lands on. Wet at the other: a drip, an air bubble sounding in water, its pitch climbing. In between, slaps that splash. Bubbles and thuds are tuned to the base, its fifth and their octaves.</p></div>')
rep("const PRE=[['Rain',{g:13,k:8,n:16,rot:0,chance:1,size:.18,variety:.55,ring:.06}],['Sizzle',{g:16,k:16,n:16,rot:0,chance:1,size:.05,variety:.2,ring:0}],['Break',{g:5,k:11,n:16,rot:0,chance:0,size:.55,variety:1,ring:.5}]];",
    "const PRE=[['Rain',{g:13,k:8,n:16,rot:0,chance:1,size:.22,variety:.6,wet:1}],['Sizzle',{g:16,k:16,n:16,rot:0,chance:1,size:.04,variety:.25,wet:.7}],['Break',{g:5,k:11,n:16,rot:0,chance:0,size:.5,variety:1,wet:0}],['Drip',{g:3,k:3,n:8,rot:0,chance:0,size:.45,variety:.6,wet:1}]];")
rep("tSize=.55,tVar=1,tRing=.5,tLvl=.7,","tSize=.5,tVar=1,tWet=0,tLvl=.7,")
rep("variety:tVar,ring:tRing,level:tLvl,","variety:tVar,wet:tWet,level:tLvl,")
rep("const ms=Hits.tau(tSize)*1000;setT($('size-o'),'fades in '+(ms<10?ms.toFixed(1):Math.round(ms))+' ms');",
    "setT($('size-o'),tWet>.5?'bubble of '+(Hits.radius(tSize)*1000).toFixed(1)+' mm':'smack of '+(Hits.smack(tSize).tau*1000).toFixed(1)+' ms');")
rep("setT($('ringk-o'),tRing<.005?'all noise':tRing>.995?'all pitch':Math.round(tRing*100)+'% pitch');","setT($('wetk-o'),tWet<.005?'dry, all slap':tWet>.995?'all drip':Math.round(tWet*100)+'% wet');")
rep("$('ringk').value=Math.round(tRing*1000);","$('wetk').value=Math.round(tWet*1000);")
rep("tslide('ringk',x=>{tRing=x});","tslide('wetk',x=>{tWet=x});")
rep("tSize,tVar,tRing,tLvl,hissLvl,","tSize,tVar,tWet,tLvl,ox,oy,hissLvl,")
rep("tRing=num('tRing',0,1,tRing);","tWet=num('tWet',0,1,typeof s.tRing==='number'?clamp(s.tRing,0,1):tWet);ox=Number.isInteger(s.ox)?clamp(s.ox,0,NC-1):0;oy=Number.isInteger(s.oy)?clamp(s.oy,0,NR-1):0;")
rep("tVar=v.variety;tRing=v.ring;","tVar=v.variety;tWet=v.wet;")
# ---- saving: its own key; on a first visit it starts from where Drift textures was left, if that page shares this site ----
rep("const KEY='drifttextures.v2';","const KEY='driftorigin.v1';")
rep("const snap=()=>({v:2,","const snap=()=>({v:3,")
rep("  if(booted)return;booted=true;let s=data&&data.v===2?data:null,old=data&&data.v===1&&'loose' in data?data:null;\n"
    "  if(!s){try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.v===2)s=x}catch(e){}}\n",
    "  if(booted)return;booted=true;let s=data&&data.v===3?data:null;\n"
    "  if(!s){try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.v===3)s=x}catch(e){}}\n"
    "  if(!s){try{const x=JSON.parse(localStorage.getItem('drifttextures.v2')||'null');if(x&&x.v===2)s=x}catch(e){}}   /* a first visit starts from where Drift textures was left, where that page shares this site */\n")
a=s.index("  if(!s&&!old){try{const x=JSON.parse(localStorage.getItem('raintobreak.v1')"); b=s.index("  if(s){const num=(k,lo,hi,cur)=>"); s=s[:a]+s[b:]
# ---- the movable origin ----
rep("let PW=358,PH=358,dots=[],did=1,dirty=false;","let PW=358,PH=358,dots=[],did=1,dirty=false,ox=0,oy=0,orgX=0,orgY=0;")
rep("const fOf=d=>base*RAT[d.c][0]/RAT[d.c][1];\n",
    "/* the origin sits on a crossing of the grid, ox columns and oy rows in from the lower left. Right of it the ratios run 1/1, 6/5 ... as before, and left of it\n"
    "   they turn upside down: 5/6, 4/5 ... Above it the swells run 1/4 ... 4 a beat with their peak on the kick; below it the same swells run in opposite phase */\n"
    "const ratOf=c=>{const i=c-ox,q=RAT[Math.min(NC-1,Math.abs(i))];return i>=0?[q[0],q[1]]:[q[1],q[0]]};\n"
    "const rowOf=r=>{const j=r-oy,i=Math.min(NR-1,Math.abs(j));return{a:AMR[i],i,neg:j<0&&i>0}};\n"
    "const fOf=d=>{const q=ratOf(d.c);return base*q[0]/q[1]};\n")
rep("const amRate=d=>AMR[d.r][0]/AMR[d.r][1];\n","const amRate=d=>{const a=rowOf(d.r).a;return a[0]/a[1]},amFlip=d=>rowOf(d.r).neg?.5:0;\n")
rep("o.setPeriodicWave(waveAt(2*Math.PI*frac(amRate(d)*(beatPos(T)-K0))));","o.setPeriodicWave(waveAt(2*Math.PI*frac(amRate(d)*(beatPos(T)-K0)+amFlip(d))));")
rep("g.fillStyle=C.dim;g.font='10px '+C.mono;g.textAlign='left';g.fillText(AMR[i][2],3,y-8)}","g.fillStyle=C.dim;g.font='10px '+C.mono;g.textAlign='left';{const q=rowOf(i);g.fillText((q.neg?'\\u2212':'')+q.a[2],3,y-8)}}")
rep("g.fillText(RAT[i][0]+'/'+RAT[i][1],(i+.5)*cw,H-10)}","{const q=ratOf(i);g.fillText(q[0]+'/'+q[1],(i+.5)*cw,H-10)}}\n"
    "  /* the two axes cross at the origin */\n"
    "  orgX=Math.round((ox+.5)*cw)+.5;orgY=Math.round(bot-(oy+.5)*rh)+.5;g.strokeStyle=C.ink;g.lineWidth=1.5;g.beginPath();g.moveTo(orgX,TOP);g.lineTo(orgX,bot);g.moveTo(0,orgY);g.lineTo(W,orgY);g.stroke();g.lineWidth=1;")
rep("  if(space&&headMode==='circle'){g.strokeStyle=C.dim;",
    "  /* the origin's handle, drawn over any tone that sits on it */\n"
    "  g.fillStyle=C.paper;g.strokeStyle=C.ink;g.lineWidth=orgDrag?3:2;g.fillRect(orgX-7,orgY-7,14,14);g.strokeRect(orgX-7,orgY-7,14,14);g.lineWidth=1;\n"
    "  if(space&&headMode==='circle'){g.strokeStyle=C.dim;")
rep("const drags=new Map();\n",
    "const drags=new Map();let orgDrag=false;\n"
    "function setOrigin(c,r){c=clamp(c|0,0,NC-1);r=clamp(r|0,0,NR-1);if(c===ox&&r===oy)return;const rows=r!==oy;ox=c;oy=r;\n"
    "  if(rows)for(const d of dots){d.mx=0;if(d.a)lfoStart(d,ctx.currentTime+.03)}touch();paintList()}\n")
rep("  let d=near(p.x,p.y,26),fresh=false;\n",
    "  let d=near(p.x,p.y,26),fresh=false;\n"
    "  /* the origin's handle: a drag from it moves the origin, a tap on it is a tap on that crossing. A tone on a neighbouring crossing keeps its own touch */\n"
    "  {const dO=Math.hypot(p.x-orgX,p.y-orgY);if(dO<22&&(!d||(d.c===ox&&d.r===oy)||dO<=Math.hypot(p.x-d.px,p.y-d.py))){drags.set(ev.pointerId,{org:true,x:p.x,y:p.y,moved:false});return}}\n")
rep("  if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved||s.fresh){place(s.d,p.c,p.r);touch()}});",
    "  if(s.org){if(Math.hypot(p.x-s.x,p.y-s.y)>8){s.moved=true;orgDrag=true}if(s.moved)setOrigin(p.c,p.r);return}\n"
    "  if(Math.hypot(p.x-s.x,p.y-s.y)>8)s.moved=true;if(s.moved||s.fresh){place(s.d,p.c,p.r);touch()}});")
rep("  if(s.turn){touch();go();return}\n",
    "  if(s.turn){touch();go();return}\n"
    "  if(s.org){orgDrag=false;if(!cancel&&!s.moved){const d=near(s.x,s.y,26);if(d)removeDot(d);else if(dots.length<MAXD){const n=mkDot(ox,oy);dots.push(n);if(ctx)attach(n,ctx.currentTime+.03);for(const x of dots)x.mx=0}}go();touch();paintList();return}\n")
rep("setT(li.children[0],(RAT[d.c][0]+'/'+RAT[d.c][1]).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[d.r]);",
    "{const q=ratOf(d.c),w=rowOf(d.r);setT(li.children[0],(q[0]+'/'+q[1]).padEnd(5)+fOf(d).toFixed(2).padStart(8)+' Hz  '+AMTXT[w.i]+(w.neg?', opposite phase':''))}")
for bad in ['ringk','Hits.tau','RAT[d.c]','AMR[d.r]','raintobreak']:
    assert bad not in s, bad
assert not re.search(r'(?<!s\.)tRing',s)
open('/home/claude/drift-origin/index.html','w',encoding='utf-8').write(s)
m=re.search(r'<meta name="claude:search" content="([^"]*)">',s); print('search chars',len(m.group(1)),'| bytes',len(s.encode()),'| lines',s.count('\n'))
