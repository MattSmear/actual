# Drift drifter: Drift monotonous with the stab and the Fuzz row's own voice cut out. Tones, drums, a bass, scenes and the form, and the amplifier for the tones.
# Made from the built page of Drift monotonous, so whatever that page's drums, bass, tones and scenes are, these are.
import os,re
s=open('/home/claude/drift-monotonous/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift monotonous as it was left ----------------
rep('<title>Drift monotonous</title>','<title>Drift drifter</title>')
rep('<h1>Drift monotonous</h1>','<h1>Drift drifter</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift drifter: a phone sound instrument. Drone tones in small-number ratios on a touch square, five drums on five faders, each a Euclidean rhythm with its own number of steps, a bass line, scenes, and an amplifier to put the tones through. Nothing else.">')
rep("const KEY='driftmonotonous.v1'","const KEY='driftdrifter.v1'")
rep("localStorage.getItem(KEY)||'null')","localStorage.getItem(KEY)||localStorage.getItem('driftmonotonous.v1')||'null')")
rep("'drift-monotonous-takes'","'drift-drifter-takes'")
rep("return'drift-monotonous-take-'","return'drift-drifter-take-'")
rep("'Drift monotonous take '","'Drift drifter take '")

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

# ---------------- the drums: five Euclidean rhythms on five faders. The engine plays them as the nest held open (mono.js): every ring sounds and none is thrown ----------------
rep("const fcv=$('figc'),FX0=48,FTOP=2,FBMIN=10;", "const fcv=$('figc'),FX0=48,FTOP=2,FBMIN=10;\n"+r"""
/* ---------- the drums: five Euclidean rhythms on five faders ----------
   Each drum has so many hits, spread as evenly as its steps allow. A fader is a drum's hits: up for more, down to nothing for silence. Every drum has its own number of steps, so they need not come round together.
   The two strips under the faders belong to the drum touched last: Steps is its number of steps, the denominator, and Turn is its rhythm drawn out, to be dragged round.
   Several fingers can hold several faders at once. A touch on a drum's name strikes it */
let DR=[[16,4,0],[16,3,0],[16,8,0],[16,5,0],[16,2,4],[16,4,0]],dSel=4,BC={n:[1,1,1,1,1,2,1],r:5},BCH=[];
/* the bass is the sixth fader. Its ring says when it strikes. What it strikes is BC: a short cycle of notes taken in turn, stroke by stroke (1 its lowest note, 2 the next note the square holds, and so on), and every r-th stroke left out.
   Three cycles of different lengths, the ring, the notes and the leaving out, so the line is made of very little and still takes many bars to come round. The notes are the square's own, so it is in tune with the tones whatever the temperament */
const drFix=g=>{const o=g.map(q=>q.slice(0,3));if(o.length<6)o.push(DR[5]?DR[5].slice():[16,4,0]);return o},bcOk=b=>!!b&&Array.isArray(b.n)&&b.n.length>=1&&b.n.length<=16&&b.n.every(x=>Number.isInteger(x)&&x>=0&&x<=9)&&Number.isInteger(b.r)&&b.r>=0&&b.r<=16;
/* another cycle of notes: three, four, five or seven long, all the low note but for one step up, or two where the square has them close by (a step is a step: nothing further off than a third or so); and the leaving out every fourth, fifth, seventh or ninth stroke, or never, but never the cycle's own length, which would lock the two together */
function bgNew(){BCH.push(JSON.stringify(BC));if(BCH.length>12)BCH.shift();const R=Math.random,bn=bassNotes(),N=bn.length-1,s1=N>=2&&bn[1]/bn[0]<1.27,s2=s1&&N>=3&&bn[2]/bn[0]<1.36,m=[3,4,5,5,7,7][Math.floor(R()*6)],n=new Array(m).fill(1);
  if(s1){n[Math.floor(R()*m)]=2;if(s2&&m>=5&&R()<.5){const i=Math.floor(R()*m);if(n[i]===1)n[i]=3}}
  const rs=[0,4,5,5,7,9].filter(x=>x!==m);BC={n,r:rs[Math.floor(R()*rs.length)]};rngKey='';paintOut();touch()}
function bgBack(){while(BCH.length){let b=null;try{b=JSON.parse(BCH.pop())}catch(e){}if(bcOk(b)){BC=b;break}}rngKey='';paintOut();touch()}
const DMAX=32,DTAP=[0,1,4,2,3],DNAME=i=>i===5?'Bass':i===4?(snKind===1?'Snap':'Snare'):['Kick','Skin','Shaker','Wood'][i],
  drOk=g=>Array.isArray(g)&&(g.length===5||g.length===6)&&g.every(q=>Array.isArray(q)&&q.length>=3&&Number.isInteger(q[0])&&q[0]>=2&&q[0]<=DMAX&&Number.isInteger(q[1])&&q[1]>=0&&q[1]<=q[0]&&Number.isInteger(q[2])&&q[2]>=0&&q[2]<q[0]),
  drPat=q=>{const n=q[0],k=Math.min(q[1],n),a=new Uint8Array(n);for(let i=0;i<k;i++)a[(Math.floor(i*n/k)+q[2])%n]=i?1:2;return a},drK=()=>ctx&&playing&&ctx.state==='running'?beatPos(ctx.currentTime)*hpNow():0,
  FDT=24,FDR=18,FDS=32,FDG=7,FDX=48,
  fdGeo=(W,H)=>{const yt=H-FDS-3,ys=yt-FDG-FDS,yr=ys-FDG-FDR;return{cw:W/6,y0:FDT,yr,fh:Math.max(20,yr-FDT-3),ys,yt,sx:FDX,sw:W-FDX-6}};
const fdT=new Map();
function fdPt(ev){const b=fcv.getBoundingClientRect();return{x:ev.clientX-b.left,y:ev.clientY-b.top,W:b.width,G:fdGeo(b.width,b.height)}}
function fdChg(){fdPaint();touch()}
function fdMove(t,p){const q=DR[t.i],G=p.G;
  if(t.kind==='f'){const k=clamp(Math.round((1-(p.y-G.y0)/G.fh)*q[0]),0,q[0]);if(k!==q[1]){q[1]=k;fdChg()}}
  else if(t.kind==='s'){const n=clamp(Math.round(2+(DMAX-2)*clamp((p.x-G.sx)/G.sw,0,1)),2,DMAX);if(n!==q[0]){q[1]=Math.min(q[1],n);q[2]=q[2]%n;q[0]=n;t.r0=q[2];t.c0=clamp(Math.floor((p.x-G.sx)/G.sw*n),0,n-1);fdChg()}}
  else if(t.kind==='t'){const n=q[0],c=clamp(Math.floor((p.x-G.sx)/G.sw*n),0,n-1),r=((t.r0+c-t.c0)%n+n)%n;if(r!==q[2]){q[2]=r;fdChg()}}}
function fdDown(ev){const p=fdPt(ev),G=p.G;let t=null;
  if(p.y>=G.yt-3)t={kind:'t',i:dSel};else if(p.y>=G.ys-3)t={kind:'s',i:dSel};
  else{const i=clamp(Math.floor(p.x/G.cw),0,5);dSel=i;if(p.y<G.y0){if(rngPost)rngPost(i===5?{tap:5,x:0}:{tap:DTAP[i]});fdPaint();touch();return}t={kind:'f',i}}
  {const q=DR[t.i];t.r0=q[2];t.c0=clamp(Math.floor((p.x-G.sx)/G.sw*q[0]),0,q[0]-1)}
  try{fcv.setPointerCapture(ev.pointerId)}catch(e){}fdT.set(ev.pointerId,t);fdMove(t,p);fdPaint()}
function fdDrag(ev){const t=fdT.get(ev.pointerId);if(t)fdMove(t,fdPt(ev))}
function fdUp(ev){if(fdT.delete(ev.pointerId)){fdPaint();touch()}}
function fdDraw(){const cv=fcv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.max(1,Math.round(r.width*dp)),h=Math.max(1,Math.round(r.height*dp));
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}const g=cv.getContext('2d'),W=r.width,H=r.height,G=fdGeo(W,H),paper=C.paper||'#fff';g.setTransform(dp,0,0,dp,0,0);g.globalAlpha=1;g.fillStyle=paper;g.fillRect(0,0,W,H);
  const K=drK(),run=K>0,mono='ui-monospace,Menlo,Consolas,monospace',held=new Set([...fdT.values()].filter(t=>t.kind==='f').map(t=>t.i));g.textBaseline='middle';
  for(let i=0;i<6;i++){const q=DR[i],n=q[0],k=Math.min(q[1],n),x0=i*G.cw,live=i===5?bLvl>0:i?dLvl>0:kOn&&kLvl>0,pat=drPat(q),pos=Math.floor(frac(4*K/n)*n),hitNow=run&&live&&pat[pos]>0,sel=i===dSel,tx=x0+9,tw=G.cw-18;
    /* the name: the chosen drum's is inked in; any name lights as its drum sounds */
    if(sel){g.fillStyle=C.ink;g.fillRect(x0+3,2,G.cw-6,FDT-5)}if(hitNow){g.globalAlpha=.85;g.fillStyle=C.free;g.fillRect(x0+3,2,G.cw-6,FDT-5);g.globalAlpha=1}
    g.font='13px '+mono;g.textAlign='center';g.fillStyle=sel||hitNow?paper:live?C.ink:C.dim;g.fillText(DNAME(i),x0+G.cw/2,FDT/2);
    /* the fader: a line for every hit it could hold, filled to the hits it has */
    g.strokeStyle=held.has(i)?C.ink:C.rule;g.lineWidth=held.has(i)?2:1;g.strokeRect(tx+.5,G.y0+.5,tw-1,G.fh-1);const fhh=G.fh*k/n;
    if(k){g.globalAlpha=live?(sel?.95:.7):.35;g.fillStyle=live?C.free:C.dim;g.fillRect(tx+1,G.y0+G.fh-fhh,tw-2,fhh-1);g.globalAlpha=1}
    if(G.fh/n>=3.2){g.strokeStyle=paper;g.lineWidth=1;g.globalAlpha=.9;g.beginPath();for(let j=1;j<n;j++){const y=Math.round(G.y0+G.fh-G.fh*j/n)+.5;g.moveTo(tx+1,y);g.lineTo(tx+tw-1,y)}g.stroke();g.globalAlpha=1}
    g.font='12px '+mono;g.fillStyle=live?C.ink:C.dim;g.fillText(k+' of '+n,x0+G.cw/2,G.yr+FDR/2)}
  /* the two strips, for the drum chosen */
  {const q=DR[dSel],n=q[0],pat=drPat(q),bass=dSel===5,live=bass?bLvl>0:dSel?dLvl>0:kOn&&kLvl>0,pos=Math.floor(frac(4*K/n)*n),kk=Math.min(q[1],n),lap=Math.floor(Math.floor(4*K)/n),bm=BC.n.length;let oc=0;g.font='12px '+mono;g.textAlign='left';g.fillStyle=C.ink;g.fillText('Steps',4,G.ys+FDS/2);g.fillText('Turn',4,G.yt+FDS/2);
    g.strokeStyle=C.rule;g.lineWidth=1;g.strokeRect(G.sx+.5,G.ys+.5,G.sw-1,FDS-1);g.strokeRect(G.sx+.5,G.yt+.5,G.sw-1,FDS-1);
    const sxn=v=>G.sx+G.sw*(v-2)/(DMAX-2);g.textAlign='center';g.font='10px '+mono;
    for(let v=2;v<=DMAX;v++){const x=sxn(v),big=v%4===0;g.fillStyle=C.rule;g.fillRect(Math.round(x)-.5,G.ys+(big?FDS-11:FDS-6),1,big?9:4);if(v===4||v===8||v===12||v===16||v===24||v===32){g.fillStyle=C.dim;g.fillText(String(v),clamp(x,G.sx+8,G.sx+G.sw-8),G.ys+9)}}
    {const x=clamp(sxn(n),G.sx+9,G.sx+G.sw-9);g.fillStyle=C.ink;g.fillRect(x-9,G.ys+2,18,FDS-4);g.fillStyle=paper;g.font='12px '+mono;g.fillText(String(n),x,G.ys+FDS/2)}
    const cw=G.sw/n;for(let j=0;j<n;j++){const x=G.sx+j*cw;if(j%4===0&&n%4===0&&j){g.fillStyle=C.rule;g.fillRect(Math.round(x)-.5,G.yt+1,1,FDS-2)}
      if(pat[j]){let m=pat[j]===2?FDS-8:FDS-16,gap=false;const bw=Math.max(2,cw-2);
        /* the bass: each stroke of this lap drawn as tall as its note is high, and a stroke that is left out as an empty box */
        if(bass){const o=lap*kk+oc,nt=BC.n[((o%bm)+bm)%bm];gap=!nt||(BC.r>1&&((o%BC.r)+BC.r)%BC.r===BC.r-1);m=8+6*Math.min(3,Math.max(0,nt-1))}oc++;
        g.globalAlpha=live?1:.4;if(gap){g.strokeStyle=C.ink;g.lineWidth=1;g.strokeRect(x+1.5,G.yt+FDS/2-3.5,Math.max(1,bw-1),7)}else{g.fillStyle=run&&live&&j===pos?C.free:C.ink;g.fillRect(x+1,bass?G.yt+FDS-3-m:G.yt+(FDS-m)/2,bw,m)}g.globalAlpha=1}
      else{g.fillStyle=C.rule;g.fillRect(x+cw/2-1,G.yt+FDS/2-1,2,2)}}
    if(run){g.strokeStyle=C.free;g.lineWidth=1.5;g.strokeRect(G.sx+pos*cw+.75,G.yt+1.75,Math.max(2,cw-1.5),FDS-3.5)}}}
function fdPaint(){const q=DR[dSel],b=dSel===5;$('fignb').hidden=!b;$('fig-back').disabled=!BCH.length;setT($('fig-t'),b?'Bass '+q[1]+' of '+q[0]+(q[2]?', turned '+q[2]:'')+'\nnotes '+BC.n.join(' ')+(BC.r>1?', rests every '+BC.r:''):DNAME(dSel)+'\n'+q[1]+' of '+q[0]+(q[2]?', turned '+q[2]:''))}
""")
rep("function figDraw(run){","function figDraw(run){if(!figView){fdDraw();return}")
rep("fcv.addEventListener('pointerdown',ev=>{ev.preventDefault();","fcv.addEventListener('pointerdown',ev=>{ev.preventDefault();if(!figView){fdDown(ev);return}")
rep("$('fig-back').disabled=!FIGH.length;","$('fig-back').disabled=!FIGH.length;fdPaint();")
rep("return{on:!!playing,kick:!!playing&&kOn,","return{nest:true,eject:0,pull:.5,nmode:0,nhold:true,bgen:1,brest:BC.r,on:!!playing,kick:!!playing&&kOn,")
rep("key=JSON.stringify([q,fr]);","key=JSON.stringify([q,fr,DR,BC]);")
rep("rngPost(rngAt!=null?{fig:fr,p:q,at:rngAt}:{fig:fr,p:q});","rngPost(rngAt!=null?{fig:fr,p:q,nrings:DR.slice(1,5),nkrg:DR[0],nbrg:DR[5],bcyc:BC.n,at:rngAt}:{fig:fr,p:q,nrings:DR.slice(1,5),nkrg:DR[0],nbrg:DR[5],bcyc:BC.n});")
rep("strKey='';rngKey='';kitSent=-1;","strKey='';rngKey='';kitSent=-1;if(rngPost)rngPost({go:3});")
rep("const snap=()=>({v:3,dr:1,","const snap=()=>({v:3,dr:1,DR,dSel,BC,")
rep("fz=s.fz!==false&&(s.dr===1||s.gFeed===1||s.gFeed===2);gFeed=1;","fz=s.fz!==false&&(s.dr===1||s.gFeed===1||s.gFeed===2);gFeed=1;if(drOk(s.DR))DR=drFix(s.DR);if([0,1,2,3,4,5].includes(s.dSel))dSel=s.dSel;if(bcOk(s.BC))BC={n:s.BC.n.slice(),r:s.BC.r};")
rep("const plTake=()=>({dr:1,","const plTake=()=>({dr:1,DR:DR.map(q=>q.slice()),BC:{n:BC.n.slice(),r:BC.r},")
rep("fz=q.fz!==false&&(q.dr===1||q.gFeed===1||q.gFeed===2);gFeed=1;","fz=q.fz!==false&&(q.dr===1||q.gFeed===1||q.gFeed===2);gFeed=1;if(drOk(q.DR))DR=drFix(q.DR);if(bcOk(q.BC))BC={n:q.BC.n.slice(),r:q.BC.r};")
rep("sOct:2,eLvl:.3,fz:false});","sOct:2,eLvl:.3,fz:false,DR:[[16,4,0],[32,2,0],[16,4,2],[16,0,0],[16,0,0]]});")
rep("$('fig-new').addEventListener('click',()=>{if(figView)figNewB();else figNew()});$('fig-back').addEventListener('click',figBack);","$('fig-new').addEventListener('click',bgNew);$('fig-back').addEventListener('click',bgBack);")
rep("figView=s.figView===1?1:0;","figView=0;")
rep("slide('s-shim',x=>{sShim=x});","slide('s-shim',x=>{sShim=x});fcv.addEventListener('pointermove',fdDrag);fcv.addEventListener('pointerup',fdUp);fcv.addEventListener('pointercancel',fdUp);")
rep('<span class="cbtn"><button type="button" id="fig-new">New</button><button type="button" id="fig-back">Back</button></span>','<span class="cbtn" id="fignb"><button type="button" id="fig-new">New</button><button type="button" id="fig-back">Back</button></span>')
rep('aria-label="The figure: the lanes of the drums, or the bass, each a cycle of its own length. Touch a lane to open its row as pads. Touch a lane\'s name to strike its sound."','aria-label="The drums: five faders, one for each drum, kick, skin, shaker, wood and snare. A fader is how many hits that drum has, spread evenly over its steps. Under them, two strips for the one touched last: its number of steps, and its rhythm, which can be dragged round. The sixth fader is the bass."')
css2=("\n/* the faders need more height than the lanes had, and the square gives it up, so that the whole page still fits a phone's screen */\n"
      "#figc{height:clamp(212px,calc(100vh - 424px),250px)!important;height:clamp(212px,calc(100dvh - 424px),250px)!important}\n#pad{height:min(calc(100vw - 32px),448px,max(196px,calc(100vh - 462px)))!important;height:min(calc(100vw - 32px),448px,max(196px,calc(100dvh - 462px)))!important}\n"
      "#figviewc,#figfourc,#kfourrow,#figsub,#msteprow,#straymix,#hfour,#hkinds,#hstray,#hkinds2{display:none!important}\n#fignb[hidden]{display:none!important}\n")
rep("</style>",css2+"</style>",s.count("</style>"))
rep('<div class="brow"><span id="kfour-l">Kick plays</span>','<div class="brow" id="kfourrow"><span id="kfour-l">Kick plays</span>')
rep('<p class="sub">The figure</p>','<p class="sub" id="figsub">The figure</p>')
rep('<div class="brow"><span id="m-steps-l">New figures</span>','<div class="brow" id="msteprow"><span id="m-steps-l">New figures</span>')
rep('<div class="mix" role="group" aria-label="How far a backbeat strays">','<div class="mix" id="straymix" role="group" aria-label="How far a backbeat strays">')
rep('<p class="dim hint">Four on the floor puts the kick on every beat, all four alike.','<p class="dim hint" id="hfour">Four on the floor puts the kick on every beat, all four alike.')
rep('<p class="dim hint">Backbeat, the default, is a bar of sixteen steps drawn from the usual odds of a drum kit.','<p class="dim hint" id="hkinds">Backbeat, the default, is a bar of sixteen steps drawn from the usual odds of a drum kit.')
rep('<p class="dim hint">Stray is how far New keeps to those odds when it makes a backbeat.','<p class="dim hint" id="hstray">Stray is how far New keeps to those odds when it makes a backbeat.')
rep('<p class="dim hint">One bar: every row sixteen steps, so each bar is the same.','<p class="dim hint" id="hkinds2">One bar: every row sixteen steps, so each bar is the same.')
rep("Both are tuned to the base, and either plays the kick row of the figure, or every beat.","Both are tuned to the base, and either plays the kick's fader.")
m=re.search(r'<p class="dim hint">One figure, shown under the square, in two rings\..*?</p>',s,flags=re.S); assert m
s=s[:m.start()]+'<p class="dim hint">Six faders under the square: kick, skin, shaker, wood, snare and bass. Each is a Euclidean rhythm: so many hits spread as evenly as its steps allow. A fader is its hits: up for more, right down for none, and several fingers can hold several faders. Four steps to a kick, so 4 of 16 on the kick is four on the floor and 2 of 16 on the snare, turned 4, is two and four. The two strips under the faders belong to the one touched last, whose name is inked in. Steps is its number of steps, from 2 to 32: every one has its own, so one of 12 or 7 slides against the ones of 16. Turn is its rhythm drawn out, with the step being played outlined: drag it sideways to turn the rhythm round. A touch on a name strikes that sound. The bass is made of three small cycles. Its fader says when it strikes. Its notes are a short cycle taken in turn, stroke by stroke: mostly its lowest note, with a step up to the next note the square holds. And every so many strokes one is left out. The three are different lengths, so a line made of very little takes many bars to come round. With the bass chosen, the Turn strip shows this lap of it, each stroke as tall as its note is high and a stroke left out as an empty box; New draws another cycle of notes and another leaving out, and Back returns to the one before. Its notes are the square\'s own, so it is in tune with the tones in either temperament. Scenes keep all six faders and the bass\'s cycle with everything else.</p>'+s[m.end():]
rep("the Thump on every beat, no snare, the shaker far back, sine tones","the Thump on every beat, the skin twice in two bars, the shaker far back on the offbeats, no wood and no snare, sine tones",2 if s.count("the Thump on every beat, no snare, the shaker far back, sine tones")==2 else 1)
# ---------------- every drum sounds, whatever the engine holds as the rhythm's place; Bath leaves the snare turned to two and four ----------------
rep("return{nest:true,eject:0,","return{nest:true,nall:true,eject:0,")
rep("DR:[[16,4,0],[32,2,0],[16,4,2],[16,0,0],[16,0,0]]});","DR:[[16,4,0],[32,2,0],[16,4,2],[16,0,0],[16,0,4],[16,2,0]],BC:{n:[1],r:0}});")

# ---------------- the amplifier has no level of its own: Tones, in the Levels window, is how loud the tones are, through it or not ----------------
rep("gOut=()=>1.6*gLvl*gLvl,","gOut=()=>AMPLEV*Math.pow(tonesLvl/.7,2),")
rep("let fz=false,gFeed=1,","const AMPLEV=.27;   /* set so that three tones through the amplifier are about as loud as the same three plain (measured: from 2 dB over to 1 dB under, from no Gain to full). Its own slider, at its middle, gave .4 */\nlet fz=false,gFeed=1,")
rep("gLvl=n(q.gLvl,gLvl,0,1);","gLvl=.5;")
rep("gLvl=num('gLvl',0,1,gLvl);","gLvl=.5;")
rep("amps[1].near.gain.setTargetAtTime(1.1*(W?Math.sqrt(R/W):1),t,.06)}","amps[1].near.gain.setTargetAtTime(1.1*(W?Math.sqrt(R/W):1),t,.06);if(gBus)gBus.gain.setTargetAtTime(gOut(),t,.05)}")

# ---------------- two windows in place of Tones and Fuzz. Tuning: which notes, and how they are tempered. Timbre: everything about how a tone sounds, in the order the sound is made ----------------
_i=s.index('<section class="win" id="w-tones"'); _j=s.index('</section>',_i)+len('</section>'); _T=s[_i:_j]
_a=_T.index('<div class="ctls">\n  <div><span id="wave-l">'); _Q=_T[_a:_T.rindex('</section>')]; _T=_T[:_a].rstrip()+'\n</section>'
_f=_Q.index('<p class="sub">FM</p>'); _v=_Q.index('<p class="sub" id="tl-l">'); _Q1,_Q2,_Q3=_Q[:_f].strip(),_Q[_f:_v].strip(),_Q[_v:].strip()
_L=_Q1.split('\n'); assert _L[0]=='<div class="ctls">' and _L[-1]=='</div>' and len(_L)==6 and all(x.startswith('  <div') and x.endswith('</div>') for x in _L[1:-1]) and 'id="wave-l"' in _L[1] and 'for="depth"' in _L[2] and 'for="wander"' in _L[3] and 'id="reset-l"' in _L[4]
for _x,_y in [('aria-label="Tones">','aria-label="Tuning">'),('<span>Tones</span>','<span>Tuning</span>'),('<span id="tune-l">Tuning</span>','<span id="tune-l">Temperament</span>'),('The tones, the strings and the columns all go with it.','The tones and the columns go with it.')]:
    assert _T.count(_x)==1,_x; _T=_T.replace(_x,_y)
s=s[:_i]+_T+s[_j:]
_i=s.index('<section class="win" id="w-fuzz"'); _j=s.index('</section>',_i)+len('</section>'); _F=s[_i:_j]
_h=_F.index('</div>',_F.index('<div class="win-h">'))+len('</div>'); _head,_body=_F[:_h],_F[_h:_F.rindex('</section>')].strip()
for _x,_y in [('aria-label="Amplifier">','aria-label="Timbre">'),('<span>Amplifier</span>','<span>Timbre</span>')]:
    assert _head.count(_x)==1,_x; _head=_head.replace(_x,_y)
_x=' Its level is Amplifier, in the Levels window.'; assert _body.count(_x)==1; _body=_body.replace(_x,' It is as loud as Tones, in the Levels window, makes it: it has no level of its own.')
s=s[:_i]+_head+'\n<p class="dim hint">How a tone sounds, from top to bottom in the order the sound is made: the wave it starts as, what shakes its pitch, how it swells, and the amplifier all the tones go through. Which notes there are is in the Tuning window.</p>\n<div class="ctls">\n'+_L[1]+'\n</div>\n\n'+_Q2+'\n\n<p class="sub">Swells</p>\n<div class="ctls">\n'+'\n'.join(_L[2:5])+'\n</div>\n\n<p class="sub">Amplifier</p>\n'+_body+'\n\n'+_Q3+'\n</section>'+s[_j:]
rep('aria-controls="w-tones">Tones</button>','aria-controls="w-tones">Tuning</button>')
rep('aria-controls="w-fuzz">Fuzz</button>','aria-controls="w-fuzz">Timbre</button>')
rep('While Change in the Tones window is going back and forth','While Change in the Tuning window is going back and forth')
rep("</style>","\nlabel[for=g-lvl],#g-lvl,#g-lvl-o{display:none!important}\n</style>",s.count("</style>"))

# ---------------- the kit. 808: a selection of the TR-808 sample set, in place of the page's own made-up drums. Loop: every hit the loop has goes to a drum. Either way a drum takes its sounds in turn ----------------
_K8=open('/home/claude/scripts/k808.js',encoding='utf-8').read().rstrip()
rep("function kitCut(){KIT=null;kitVer++;", _K8+r"""
/* the 808's sounds by name, read from the table the first time they are wanted; which drum each belongs to; the kit the page opens with; and the kit in use: for each drum, the names of its sounds in the order they take their turns */
let K8=null;const K8Q={},K8SET=[[],[],[],[],[]];for(const r of K8T){K8Q[r[0]]=r[1];K8SET[r[1]].push(r[0])}
const k8=()=>{if(K8)return K8;K8={};for(const[n,q,f,b]of K8T){const s=atob(b),m=s.length>>1,L=new Float32Array(m);let pk=0;for(let i=0;i<m;i++){let v=s.charCodeAt(2*i)|(s.charCodeAt(2*i+1)<<8);if(v>32767)v-=65536;const x=v/32768;L[i]=x;const a=x<0?-x:x;if(a>pk)pk=a}K8[n]={L,pk,f,q}}return K8},
  K8DEF=[['BD0050'],['LC50','MC50','HC50'],['CL','RS'],['SD5050'],['CH']],kit8Ok=P=>Array.isArray(P)&&P.length===5&&P.every((a,q)=>Array.isArray(a)&&a.length>=1&&a.length<=8&&a.every(n=>K8Q[n]===q)),
  kitLive=()=>kitOn?!!(KIT&&srcL):true;
let kit8=K8DEF.map(a=>a.slice());
/* a new 808 kit: one to four of each drum's sounds, by chance, in the order drawn */
function kit8Deal(){kit8=K8SET.map(a=>{const pool=a.slice(),k=1+Math.floor(Math.random()*Math.min(4,a.length)),p=[];while(p.length<k&&pool.length)p.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0]);return p});kitVer++}
/* which of a drum's sounds its fader is on at step st, counted as the engine counts it (so many hits a lap, and how many before this one in the lap); -1 where the step has no hit, -2 where the draw is by chance */
const KROWDR=[0,1,3,4,2];
function kitTurn(q,st,n){if(!n)return -1;const d=DR[KROWDR[q]],N=d[0],k=Math.min(d[1],N);if(!k)return -1;const pat=drPat(d),j=((st%N)+N)%N;if(!pat[j])return -1;if(kitDraw)return -2;let o=0;for(let x=0;x<j;x++)if(pat[x])o++;return(((Math.floor(st/N)*k+o)%n)+n)%n}
function kitCut(){KIT=null;kitVer++;""")
# every hit of the loop goes to the one drum it suits best
rep("KIT={sl,cand,even,id:lName+'|'+n};", r"""/* every hit goes to the one drum it suits best, by where it stands in each drum's order of preference. A drum keeps up to eight, in the order the loop plays them; a drum left with none takes the two that suit it best, shared or not */
  const rk=sc.map(f=>{const a=ix.slice().sort((x,y)=>f(sl[y])-f(sl[x])),r=new Array(sl.length);a.forEach((i,z)=>{r[i]=z});return r}),own=[[],[],[],[],[]];
  for(const i of ix){let b=0,bv=1e9;for(const q of[0,3,4,1,2])if(rk[q][i]<bv){bv=rk[q][i];b=q}own[b].push(i)}
  for(let q=0;q<5;q++){if(own[q].length>8)own[q]=own[q].sort((x,y)=>rk[q][x]-rk[q][y]).slice(0,8);if(!own[q].length)own[q]=cand[q].slice(0,2);own[q].sort((x,y)=>x-y)}
  KIT={sl,cand,own,even,id:lName+'|'+n};""")
rep("a.length>=1&&a.length<=4&&a.every(i=>Number.isInteger(i)","a.length>=1&&a.length<=8&&a.every(i=>Number.isInteger(i)",2)
_a=s.index("/* a kit: for each drum, a few of the hits that suit it, loudest first."); _b=s.index("function kitNew(){"); assert _a<_b
s=s[:_a]+r"""/* a kit from a loop: for each drum, hits of its own. The first kit is all of them, in the order the loop plays them; a new one draws half or more of each drum's, in a new order */
function kitDeal(first){if(!KIT)return;const own=KIT.own||KIT.cand;
  kitPools=own.map(a=>{if(first||a.length<2)return a.slice();const pool=a.slice(),h=Math.ceil(a.length/2),k=h+Math.floor(Math.random()*(a.length-h+1)),p=[];while(p.length<k&&pool.length)p.push(pool.splice(Math.floor(Math.random()*pool.length),1)[0]);return p});kitVer++}
/* what the engine is sent: the sound of each drum's hits, each drum brought to the same top level so the five start out balanced (the 808's a little higher than a loop's, as its hits are short and dry). The 808's bass drums carry their settled pitch, so the engine can bring them to the tuned kick's */
function kitMsg(){if(!kitOn){const T=k8();return{kit:{rate:44100,rows:kit8.map((p,q)=>{const ss=p.map(n=>T[n]).filter(x=>x);let top=1e-6;for(const x of ss)if(x.pk>top)top=x.pk;return ss.map(x=>({L:x.L,R:x.L,g:1/top,f:q===0?x.f:0}))})}}}
  if(!KIT||!srcL)return{kit:{rows:null}};const R=srcR||srcL;return{kit:{rate:srcSR,rows:kitPools.map(p=>{let top=1e-6;for(const i of p)if(KIT.sl[i].pk>top)top=KIT.sl[i].pk;return p.map(i=>{const s=KIT.sl[i];return{L:srcL.slice(s.a,s.b),R:R.slice(s.a,s.b),g:.8/top}})})}}}
"""+s[_b:]
rep("function kitNew(){if(!KIT)return;kitWant=null;KITH.push(JSON.stringify(kitPools));if(KITH.length>12)KITH.shift();kitDeal(false);paintOut();touch()}",
    "function kitNew(){if(kitOn&&!KIT)return;if(kitOn)kitWant=null;KITH.push(JSON.stringify(kitOn?kitPools:kit8));if(KITH.length>12)KITH.shift();if(kitOn)kitDeal(false);else kit8Deal();paintOut();touch()}")
rep("function kitBack(){if(!KITH.length)return;try{kitPools=JSON.parse(KITH.pop());kitVer++}catch(e){}paintOut();touch()}",
    "function kitBack(){if(!KITH.length)return;try{const P=JSON.parse(KITH.pop());if(kitOn)kitPools=P;else if(kit8Ok(P))kit8=P;kitVer++}catch(e){}paintOut();touch()}")
# the picture: the loop with its hits, or the 808's five drums and their sounds; the one that plays lights
rep("function kitPic(run){if(winOpen!=='kit')return;","""function kit8Pic(run){const cv=kcv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,paper=C.paper||'#fff';c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=paper;c.fillRect(0,0,W,H);
  const live=!!run&&playing&&ctx,st=live?Math.floor(beatPos(ctx.currentTime)*hpNow()*4):0,rh=H/5,x0=26;c.font='11px '+C.mono;c.textBaseline='middle';
  kit8.forEach((p,q)=>{const y=q*rh,on=q?q!==3||snKind===2:kitKick>0,now=live&&on?kitTurn(q,st,p.length):-1,cw=(W-x0-2)/Math.max(4,p.length);c.globalAlpha=on?1:.35;c.fillStyle=C.ink;c.textAlign='left';c.fillText(KROWS[q],4,y+rh/2);c.textAlign='center';
    p.forEach((n,z)=>{const x=x0+z*cw;if(z===now){c.fillStyle=C.free;c.fillRect(x,y+2,cw-3,rh-4);c.fillStyle=paper}else{c.strokeStyle=C.rule;c.lineWidth=1;c.strokeRect(x+.5,y+2.5,cw-4,rh-5);c.fillStyle=C.ink}c.fillText(n,x+(cw-3)/2,y+rh/2+.5)});c.globalAlpha=1})}
function kitPic(run){if(winOpen!=='kit')return;if(!kitOn){kit8Pic(run);return}""")
rep("kitPools.forEach((p,q)=>{const row=q?FIG.r[q]:kRow(),n=row.length,j=((st%n)+n)%n,v=live&&(q?q!==3||snKind===2:kitKick>0)?row[j]:0,now=v&&!kitDraw&&p.length?(v===3?0:v===1?p.length-1:j%p.length):-1;",
    "kitPools.forEach((p,q)=>{const now=live&&(q?q!==3||snKind===2:kitKick>0)?kitTurn(q,st,p.length):-1;")
# what the engine is told
rep("sn:snKind===2&&!(kitOn&&KIT)?0:snKind,","sn:snKind===2&&!kitLive()?0:snKind,")
rep("kit:kitOn&&KIT?1:0,","kit:kitLive()?1:0,")
rep("kdraw:kitDraw,","kdraw:kitDraw?1:2,")
# the fourth drum plays the kit's own snare unless one of the two made-up ones is chosen; a scene from before the 808 does not bring the made-up snare back
rep("let kitKick=0,snKind=0,kitOn=0,","let kitKick=0,snKind=2,kitOn=0,")
rep("if(q.snKind===0||q.snKind===1||(q.snKind===2&&kitOn))snKind=q.snKind;","if(q.snKind===2||(q.k8&&(q.snKind===0||q.snKind===1)))snKind=q.snKind;")
rep("const plTake=()=>({dr:1,DR:DR.map(q=>q.slice()),","const plTake=()=>({dr:1,k8:1,DR:DR.map(q=>q.slice()),")
rep("const snap=()=>({v:3,dr:1,DR,dSel,","const snap=()=>({v:3,dr:1,DR,dSel,k8:1,kit8,")
rep("snKind='snKind' in s?Math.round(num('snKind',0,2,0)):(kitOn?2:0);","snKind='snKind' in s&&s.k8?Math.round(num('snKind',0,2,2)):2;if(kit8Ok(s.kit8))kit8=s.kit8.map(a=>a.slice());")
rep("$('kitkkrow').hidden=!kitOn;{const c3=$('kitsnc').children[2];if(c3)c3.hidden=!kitOn}","$('kitkkrow').hidden=false;{const c3=$('kitsnc').children[2];if(c3)c3.hidden=false}")
rep("setT($('kit-t'),KIT?KIT.sl.length+(KIT.even?' even cuts':' hits found'):'no hits found');","setT($('kit-t'),kitOn?(KIT?KIT.sl.length+(KIT.even?' even cuts':' hits found')+', '+kitPools.reduce((n,a)=>n+a.length,0)+' in the kit':'no hits found'):kit8.reduce((n,a)=>n+a.length,0)+' of '+K8T.length+' sounds');")
rep("chips('kitsrcc',['Ring','Loop'],x=>x,()=>kitOn,i=>{if(i!==kitOn){kitOn=i;snKind=i?2:snKind===2?0:snKind}paintOut()})","chips('kitsrcc',['808','Loop'],x=>x,()=>kitOn,i=>{if(i!==kitOn){kitOn=i;KITH=[];kitVer++}paintOut()})")
rep("chips('kitkkc',['Tuned','Loop\\'s','Both'],","chips('kitkkc',['Tuned','Kit\\'s','Both'],")
rep("chips('kitsnc',['Snare','Snap','Loop\\'s'],","chips('kitsnc',['Snare','Snap','Kit\\'s'],")
rep("chips('kitdrawc',['Keeps its hit','Draws again'],","chips('kitdrawc',['In turn','By chance'],")
rep('<span id="kit-draw-l">Each step</span>','<span id="kit-draw-l">Each hit</span>')
# the explanations, and whose sounds they are
_i=s.index('<section class="win" id="w-kit"'); _j=s.index('</section>',_i); _K=s[_i:_j]
_H=["808 is a kit of the TR-808's own sounds, recorded from the machine: bass drums on the kick, congas and toms on the skin, claves, rim shot and cowbell on the wood, snares and the hand clap on the snare, hats and maracas on the shaker. Loop cuts the kit out of a loop: the page finds every hit in it and gives each to the one drum it suits best, up to eight a drum. The kick gets the lowest, the skin low ones with some middle in them, the wood quiet ones, the snare loud ones without much low, the shaker the brightest. Until you load a loop of your own, the stand-in break is the one that is cut.",
    "Kick: Tuned is the Knock or the Thump, whichever the Beat window has, tuned to the base; Kit's is the kit's own kick; Both plays the two together. An 808 bass drum is played at the tuned kick's pitch, or the octave of it nearest its own, so the two do not beat against each other. Snare is what the snare's fader plays: Kit's is the kit's own; Snare is a small drum with wires, tuned an octave over the skin; Snap is three bursts of noise. Snare, in the Levels window, is how loud it is over the other drums.",
    "Any recording with drums in it, up to 45 seconds. The file is read on this device and kept in this browser for next time; it is never sent anywhere.",
    "With 808, the picture is the five drums and the sounds each has, named as the sample set names them, and one lights as it is played. With Loop, it is the loop from start to end, with a line at every hit found; the shaded stretches are the hits in the kit, marked K, Sk, W, Sn and Sh for the drum that plays them. The first kit from a loop is every hit found for each drum, in the order the loop plays them. New kit draws again: from a loop, half or more of each drum's hits in a new order; from the 808, one to four sounds for each drum. Back returns to the kit before.",
    "Speed plays the hits slower and lower or faster and higher, the way tape does. Length cuts each hit short. In turn: each hit a drum plays is the next of its sounds, going round, so a fader with four hits and a drum with three sounds come round together every three laps. By chance: every hit is drawn from its drum's sounds by chance. A touch on a drum's name, over its fader, goes through its sounds one at a time."]
_n=[0]
def _sub(m):
    k=_n[0]; _n[0]+=1; return m.group(1)+_H[k]+'</p>'
_K2=re.sub(r'(<p class="dim hint"[^>]*>).*?</p>',_sub,_K,flags=re.S); assert _n[0]==5,_n
s=s[:_i]+_K2+'<p class="dim" id="kit-credit">The 808 sounds are from the Roland TR-808 Rhythm Composer Sound Sample Set 1.0.0 (1994) by Michael Fischer (Technopolis).</p>\n'+s[_j:]
rep("</style>","\n#kitc{height:96px!important}\n</style>",s.count("</style>"))

# ---------------- the bass: a plain line. One low note, struck evenly, that hardly leaves; and notes that ring on ----------------
rep("const BASS0=[1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,5,0,0,0];   /* the first bass line: the low note every half bar, and once in two bars a step up to the fifth and back */",
    "const BASS0=[1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0],BATHB=[1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0];   /* the first bass line: the low note on every beat and nothing else. Bath's: the same note every half bar */")
rep(",z(16),BASS0.slice()],p:[",",z(16),BATHB.slice()],p:[")
rep("const BOCT=[.5,1,2];let bOct=1;","const BOCT=[.5,1,2],BDEC=[.22,.8,2.5];let bOct=1,bHold=2;   /* how long a bass note rings, in seconds: plucked, rung, or held until the next */\nlet _bo=1;")
rep("let _bo=1;","")
rep("function figNewB(){figKeep();const B=figBand(figKind-1);for(let q=2;q<3;q++){FIG.r[5+q]=B.r[q];FIG.p[5+q]=B.p[q]}figEdited=false;rngKey='';paintOut();touch()}",
    r"""/* a bass line of the plainest kind: one low note, struck evenly, that hardly leaves. Its strokes are every half beat, every beat or every two beats, and it is one bar long or two.
   At most one thing happens in it, at its very end: the last stroke steps up to the next note and the line falls back on the one; or the last two strokes come down by step onto it; or the last stroke is left out.
   A step is a step: where the next note up is further off than a third, there is no turn. No fifths and no octaves, which are what made the old lines bounce */
function bassPlain(){const R=Math.random,bn=bassNotes(),N=bn.length-1,n=R()<.65?32:16,sp=[2,4,4,4,8][Math.floor(R()*5)],b=new Array(n).fill(0);for(let i=0;i<n;i+=sp)b[i]=1;
  const t=R(),s1=N>=2&&bn[1]/bn[0]<1.27,s2=s1&&N>=3&&bn[2]/bn[0]<1.36;
  if(s2&&t<.2&&sp>=4){b[n-sp]=3;b[n-sp/2]=2}else if(s1&&t<.55)b[n-sp]=2;else if(t<.7&&n/sp>2)b[n-sp]=0;return b}
function figNewB(){figKeep();const b=bassPlain();FIG.r[7]=b;FIG.p[7]=new Array(b.length/2).fill(2);figEdited=false;rngKey='';paintOut();touch()}""")
rep("blev:2.2*bLvl*bLvl,","blev:2.2*bLvl*bLvl,bdec:BDEC[bHold],")
rep("eLvl,eTime,bOct,kitKick,","eLvl,eTime,bOct,bHold,kitKick,")
rep("figView,bOct,gPan,","figView,bOct,bHold,gPan,")
rep("bOct=ix(q.bOct,BOCT,bOct);","bOct=ix(q.bOct,BOCT,bOct);bHold=ix(q.bHold,BDEC,bHold);")
rep("bOct=Math.round(num('bOct',0,2,bOct));","bOct=Math.round(num('bOct',0,2,bOct));bHold='bHold' in s?Math.round(num('bHold',0,2,2)):2;")
rep("chips('m-boctc',['Octave down','As it is','Octave up'],x=>x,()=>bOct,i=>{bOct=i}),","chips('m-boctc',['Octave down','As it is','Octave up'],x=>x,()=>bOct,i=>{bOct=i}),chips('m-bholdc',['Plucked','Rung','Held'],x=>x,()=>bHold,i=>{bHold=i}),")
rep('<div class="brow"><span id="m-boct-l">Bass</span><div class="chips" id="m-boctc" role="group" aria-labelledby="m-boct-l"></div></div>',
    '<div class="brow"><span id="m-boct-l">Bass</span><div class="chips" id="m-boctc" role="group" aria-labelledby="m-boct-l"></div></div>\n<div class="brow"><span id="m-bhold-l">Its notes</span><div class="chips" id="m-bholdc" role="group" aria-labelledby="m-bhold-l"></div></div>')
rep("Octave up puts it an octave higher.</p>","Octave up puts it an octave higher. Its notes: Plucked fades in a fifth of a second; Rung rings for most of a second; Held goes on until the next note, so an even line becomes a low drone with a pulse in it. The bass is the sixth fader under the square.</p>")

# The scenes row and the view's buttons go above the drums' picture, between the square and the faders
_m=re.search(r'(<canvas id="figc"[^>]*></canvas>)\n(<div class="pm" id="figrow">.*?</div>)\n(<div class="pm" id="scrow">.*?</div>)\n',s,flags=re.S); assert _m and '<canvas' not in _m.group(2) and '<canvas' not in _m.group(3)
s=s[:_m.start()]+_m.group(3)+'\n'+_m.group(2)+'\n'+_m.group(1)+'\n'+s[_m.end():]
# its own stamp, so that a copy of this page can be told from the one before it
import datetime
_st=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=8)).strftime('%-d %b, %H:%M')
_m=re.search(r'(<p class="dim" id="build">This copy was built )[^<]*(</p>)',s); assert _m
s=s[:_m.start()]+_m.group(1)+_st+'.'+_m.group(2)+s[_m.end():]
os.makedirs('/home/claude/drift-drifter',exist_ok=True)
open('/home/claude/drift-drifter/index.html','w',encoding='utf-8').write(s); print('built',len(s.encode()))
