# Drift henke: Drift drifter with every drum and the bass put through a sample cell of its own, after the published description of MicroDrum, Robert Henke's Max for Live device (cell.js), the cells played on the same six faders, and a kit from the player's own files (henke.js).
# Made from the built page of Drift drifter. None of MicroDrum's code or sounds is here: the player loads its zip on their own device.
import os,re,datetime
P='/home/claude/'
s=open(P+'drift-drifter/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift drifter as it was left ----------------
rep('<title>Drift drifter</title>','<title>Drift henke</title>')
rep('<h1>Drift drifter</h1>','<h1>Drift henke</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift henke: a phone sound instrument. Drone tones in small-number ratios on a touch square, with five drums and a bass on six faders, each through an 8-bit sample cell with its own tune, decay, damping, clock and filter. Plays TR-808 sounds, a loop, or your own files.">')
rep("const KEY='driftdrifter.v1'","const KEY='drifthenke.v1'")
rep("localStorage.getItem(KEY)||localStorage.getItem('driftmonotonous.v1')||'null')","localStorage.getItem(KEY)||localStorage.getItem('driftdrifter.v1')||localStorage.getItem('driftmonotonous.v1')||'null')")
rep("'drift-drifter-takes'","'drift-henke-takes'")
rep("return'drift-drifter-take-'","return'drift-henke-take-'")
rep("'Drift drifter take '","'Drift henke take '")

# ---------------- the engine: a cell for each row ----------------
rep("  hit(i,vel,tap,x){const n0=this.v.length;this.hit0(i,vel,tap,x);",
    open(P+'scripts/cell.js',encoding='utf-8').read()+"  hit(i,vel,tap,x){const n0=this.v.length,cc=i<6&&this.p.cell?this.p.cell[i]:null;if(cc&&cc.sn)this.sine(i,vel,tap,x);else this.hit0(i,vel,tap,x);if(cc)for(let q=n0;q<this.v.length;q++)this.cellIn(this.v[q],i,cc);")
rep("a=vel*(.975+.05*this.rnd()),dl=","a=p.cell?vel:vel*(.975+.05*this.rnd()),dl=")   # the device sets volume in two steps and nothing between
rep("nest:false,nall:false,eject:.4,","cell:null,acc:-1,nest:false,nall:false,eject:.4,")
rep("this.wl=new Float32Array(8192);","this.cf=[];this.xl=new Float32Array(8192);this.xr=new Float32Array(8192);this.wl=new Float32Array(8192);")
rep("len:S.L.length,g:S.g||1,","len:S.L.length,r:S.r||0,g:S.g||1,")
rep("const kinc=this.krate/this.sr*","const kinc=(S.r||this.krate)/this.sr*")
rep("const v=this.v[q],L=bzOn&&v.bz?EL:L0,R=bzOn&&v.bz?ER:R0;let t=v.t,dead=false;\n      if(v.k===0){",
    "const v=this.v[q],cc=v.ce?this.p.cell[v.row]:null,L=cc?this.xl:bzOn&&v.bz?EL:L0,R=cc?this.xr:bzOn&&v.bz?ER:R0;let t=v.t,dead=false;if(cc){L.fill(0,a,b);R.fill(0,a,b);if(v.f0>0&&v.k!==12)v.f=v.f0*cc.tn}\n      if(cc&&(v.k===9||v.k===12)){dead=this.cellSrc(v,cc,a,b);t+=b-a}\n      else if(v.k===0){")
rep("      v.t=t;if(dead)this.v.splice(q,1)}}","      if(cc&&this.cellOut(v,cc,L0,R0,a,b))dead=true;v.t=t;if(dead)this.v.splice(q,1)}}")
# two loudnesses, the accent's and the rest's
rep("if(p.nest){const R=this.nr,","if(p.nest){const R=this.nr,av=(cl,x)=>cl===2&&p.acc>=0?1-p.acc:x,")
rep("this.hit(0,[0,.5,.84,1][cl]*(1+.14*d)*nod)}}\n","this.hit(0,av(cl,[0,.5,.84,1][cl])*(1+.14*d)*nod)}}\n")
rep("if(i===0)this.hit(1,[0,0,.8,1][cl]*(1+.3*d));else if(i===1)this.hit(4,[0,.38,.7,1][cl]*(1+1.1*d)","if(i===0)this.hit(1,av(cl,[0,0,.8,1][cl])*(1+.3*d));else if(i===1)this.hit(4,av(cl,[0,.38,.7,1][cl])*(1+1.1*d)")
rep("else if(i===2)this.hit(2,[0,0,.75,1][cl]*(1+.5*d));else this.hit(3,[0,0,.8,1][cl]*(1+.3*d))}","else if(i===2)this.hit(2,av(cl,[0,0,.75,1][cl])*(1+.5*d));else this.hit(3,av(cl,[0,0,.8,1][cl])*(1+.3*d))}")

# ---------------- the page: the cells, the faders' other uses, the files ----------------
rep("$('kitfile').addEventListener('change',async ev=>",open(P+'scripts/henke.js',encoding='utf-8').read()+"$('kitfile').addEventListener('change',async ev=>")
rep("grit:mGrit,kit:kitLive()?1:0,kspd:+(.5+kitSpd).toFixed(3),klen:+kitLen.toFixed(3),","grit:0,kit:kitLive()?1:0,kspd:kitOn===1?+kSpdX().toFixed(4):1,klen:1,cell:cellP(),acc:+cAcc.toFixed(3),")
# a loop's sounds can go at a quarter to four times their speed
rep("*Math.max(.25,Math.min(2,p.kspd||1))*tn;","*Math.max(.25,Math.min(4,p.kspd||1))*tn;")
# a loop's hits come to its drum most of the way level: one that was 12 dB under the drum's loudest plays 3 dB under it
rep("g:.8/top}","g:.8/top*Math.pow(top/Math.max(s.pk,.05*top),.75)}")
rep("if(t.kind==='f'){const k=clamp(","if(t.kind==='f'&&fMode){const x=clamp(1-(p.y-G.y0)/G.fh,0,1);if(Math.abs(x-fmGet(t.i))>.002){fmPut(t.i,x);fdChg()}}\n  else if(t.kind==='f'){const k=clamp(")
rep("    /* the fader: a line for every hit it could hold, filled to the hits it has */","    if(fMode){cellBar(g,i,tx,G.y0,tw,G.fh,live,sel,held.has(i));g.font='12px '+mono;g.fillStyle=live?C.ink:C.dim;g.fillText(fmTxt(i),x0+G.cw/2,G.yr+FDR/2);continue}\n    /* the fader: a line for every hit it could hold, filled to the hits it has */")
rep("function fdPaint(){","function fdPaint(){cellPaint();")
rep('<div class="pm" id="figrow"><span class="chips" id="figviewc"','<div class="pm" id="figrow"><span class="chips" id="fmodec" role="group" aria-label="What the faders hold"></span><span class="chips" id="figviewc"')
# New and Back for the bass go up beside the scenes, as the row over the faders is now full
_nb='<span class="cbtn" id="fignb"><button type="button" id="fig-new">New</button><button type="button" id="fig-back">Back</button></span>'
rep(_nb,'')
rep('<span class="cbtn"><button type="button" id="rroam"',_nb+'<span class="cbtn"><button type="button" id="rroam"')
# saves and scenes
rep("const snap=()=>({v:3,dr:1,DR,dSel,","const snap=()=>({v:3,dr:1,CL:clCopy(CL),cAcc,fMode,kitF,DR,dSel,kSpd,")
rep("const plTake=()=>({dr:1,","const plTake=()=>({dr:1,CL:clCopy(CL),cAcc,")
rep("gFeed=1;if(drOk(s.DR))","gFeed=1;if(clOk(s.CL))CL=clCopy(s.CL);cAcc=num('cAcc',0,1,cAcc);kSpd=num('kSpd',0,1,.5);fMode=idx('fMode',FMODES,0);if(drOk(s.DR))")
rep("gFeed=1;if(drOk(q.DR))","gFeed=1;if(clOk(q.CL))CL=clCopy(q.CL);cAcc=n(q.cAcc,cAcc,0,1);if(drOk(q.DR))")
rep("kitOn=s.kitOn===1?1:0;","kitOn=s.kitOn===1||s.kitOn===2?s.kitOn:0;")
rep("  paints.push(chips('divs',","  fsBack(s?s.kitF:null);FMODES.forEach((n,k)=>{const b=document.createElement('button');b.type='button';b.textContent=n;b.addEventListener('click',()=>{fMode=k;paintOut();touch()});$('fmodec').appendChild(b)});\n"
    "  for(const[id,n,f]of [['clwhoc',6,k=>{dSel=k}],['clplayc',4,k=>plSet(dSel,k)],['clbitc',2,k=>{CL[dSel].b12=k}]])for(let k=0;k<n;k++){const b=document.createElement('button');b.type='button';b.textContent=id==='clwhoc'?['Kick','Skin','Shaker','Wood','Snare','Bass'][k]:id==='clbitc'?['8 bit','12 bit'][k]:'';b.addEventListener('click',()=>{f(k);paintOut();touch()});$(id).appendChild(b)}\n"
    "  $('cl-fr').addEventListener('change',ev=>{CL[dSel].fr=ev.target.checked?1:0;paintOut();touch()});for(const[id,f]of [['cl-st',x=>{CL[dSel].st=x}],['cl-rp',x=>{CL[dSel].rp=x}],['cl-acc',x=>{cAcc=x}],['kit-spd',x=>{kSpd=x}]])$(id).addEventListener('input',ev=>{f(+ev.target.value/1000);paintOut();touch()});\n"
    "  paints.push(chips('divs',")
# the third kit
rep("kitLive=()=>kitOn?!!(KIT&&srcL):true;","kitLive=()=>kitOn===1?!!(KIT&&srcL):true;")
rep("function kitMsg(){if(!kitOn){const T=k8();return{kit:{rate:44100,rows:kit8.map((p,q)=>{const ss=","function kitMsg(){if(kitOn!==1){const T=k8();return{kit:{rate:44100,rows:kit8.map((p,q)=>{if(kitOn===2&&kitF[q].length){const ff=kitF[q].map(i=>FS[i]);let top=1e-6;for(const x of ff)if(x.pk>top)top=x.pk;return ff.map(x=>({L:x.L,R:x.L,r:x.sr,g:1/top,f:0}))}const ss=")
rep("function kitNew(){if(kitOn&&!KIT)return;if(kitOn)kitWant=null;KITH.push(JSON.stringify(kitOn?kitPools:kit8));if(KITH.length>12)KITH.shift();if(kitOn)kitDeal(false);","function kitNew(){if(kitOn===1&&!KIT||kitOn===2&&!FS.length)return;if(kitOn===1)kitWant=null;KITH.push(JSON.stringify([kit8,kitPools,kitF][kitOn]));if(KITH.length>12)KITH.shift();if(kitOn===2)fsDeal(false);else if(kitOn)kitDeal(false);")
rep("const P=JSON.parse(KITH.pop());if(kitOn)kitPools=P;","const P=JSON.parse(KITH.pop());if(kitOn===2){if(kitFOk(P))kitF=P}else if(kitOn)kitPools=P;")
rep("if(!kitOn){kit8Pic(run);return}","if(kitOn!==1){kit8Pic(run);return}")
rep("  kit8.forEach((p,q)=>{const y=q*rh,on=q?","  kit8.map((p,q)=>kitOn===2&&kitF[q].length?kitF[q].map(i=>FS[i].n):p).forEach((p,q)=>{const y=q*rh,on=q?")
rep("c.fillText(n,x+(cw-3)/2,y+rh/2+.5)});c.globalAlpha=1})}","{let t=n;while(t.length>2&&c.measureText(t).width>cw-7)t=t.slice(0,-1);c.fillText(t,x+(cw-3)/2,y+rh/2+.5)}});c.globalAlpha=1})}")
rep("setT($('kit-t'),kitOn?(","setT($('kit-t'),kitOn===2?(FS.length?kitF.reduce((n,a)=>n+a.length,0)+' of '+FS.length+' sounds':'no files yet, 808 plays'):kitOn?(")
rep("chips('kitsrcc',['808','Loop'],","chips('kitsrcc',['808','Loop','Files'],")
rep("if(!kitOn)snKind=2;kitOn=1;","if(!kitOn)snKind=2;kitOn=1;KITH=[];kitVer++;")
rep("chips('kitkkc',['Tuned','Kit\\'s','Both'],x=>x,()=>kitKick,i=>{kitKick=i}),chips('kitsnc',['Snare','Snap','Kit\\'s'],x=>x,()=>snKind,i=>{snKind=i}),","")
rep("$('kitkkrow').hidden=false;{const c3=$('kitsnc').children[2];if(c3)c3.hidden=false}","")
rep("setT($('kit-spd-o'),(.5+kitSpd).toFixed(2)+'×');setT($('kit-len-o'),Math.round(kitLen*100)+'%');","")
rep("$('kit-spd').value=Math.round(kitSpd*1000);$('kit-len').value=Math.round(kitLen*1000);","")
rep("ms('kit-spd',x=>{kitSpd=x/1000});ms('kit-len',x=>{kitLen=x/1000});","")

# ---------------- the Kit window: which sounds, then one drum's cell ----------------
i=s.index('<section class="win" id="w-kit"'); j=s.index('</section>',i)
s=s[:i]+'''<section class="win" id="w-kit" hidden aria-label="Kit">
<div class="win-h"><span>Kit</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="kit">Close</button></div>
<div class="brow"><span id="kit-src-l">Sounds</span><div class="chips" id="kitsrcc" role="group" aria-labelledby="kit-src-l"></div></div>
<p class="dim hint">808 is the TR-808's own sounds, recorded from the machine. Loop cuts the kit out of a loop: every hit found in it goes to the drum it suits best. Files is a kit of your own sounds.</p>
<div class="acts" id="fsload" hidden><label class="btn" for="fsfile">Load sounds</label><input type="file" id="fsfile" class="vh" multiple accept="audio/*,.wav,.aif,.aiff,.mp3,.m4a,.flac,.ogg,.zip,application/zip"><span class="dim" id="fs-msg" aria-live="polite"></span></div>
<p class="dim hint">Choose several sounds, or a zip with sounds in it. MicroDrum.zip, from <a href="https://www.roberthenke.com/technology/microdrum.html" target="_blank" rel="noopener">Robert Henke's page</a>, can be loaded as it is downloaded. Files are read on this device and kept in this browser for next time; they are never sent anywhere. Each sound goes to a drum by its name, or by how it sounds where the name does not say. In the picture, touch a sound to hear it, and touch it again to give it to the next drum. A drum with no file of its own keeps its 808 sounds.</p>
<div class="acts" id="loopload" hidden><label class="btn" for="kitfile">Load a loop</label><input type="file" id="kitfile" class="vh" accept="audio/*,.wav,.aif,.aiff,.mp3,.m4a,.flac,.ogg"><span class="dim" id="kit-msg" aria-live="polite"></span></div>
<div class="mix" id="loopspd" hidden role="group" aria-label="The loop's speed">
  <label for="kit-spd">Speed</label><input id="kit-spd" type="range" min="0" max="1000" step="1"><output id="kit-spd-o" for="kit-spd"></output>
</div>
<p class="dim hint">Speed plays every sound cut from the loop faster or slower, pitch and all: a quarter of its speed at the left, as it is in the middle, four times at the right. Each drum's Tune, on the faders, is on top of it. A loop's hits are brought most of the way level within each drum, so a quiet one is not lost.</p>
<canvas id="kitc" role="img" aria-label="The kit: each drum and its sounds, or the loop with the hits in the kit shaded."></canvas>
<div class="pm" id="kitrow"><span class="cbtn"><button type="button" id="kit-new">New kit</button><button type="button" id="kit-back">Back</button></span><span class="dim" id="kit-t"></span></div>
<p class="dim hint">The picture is each drum and its sounds, and one lights as it is played. New kit draws again, one to four sounds a drum, or from a loop half or more of each drum's hits. Back returns to the kit before.</p>
<p class="sub">One drum</p>
<div class="chips" id="clwhoc" role="group" aria-label="Which drum"></div>
<div class="brow"><span id="clplay-l">Plays</span><div class="chips" id="clplayc" role="group" aria-labelledby="clplay-l"></div></div>
<p class="dim hint">Kit's is the kit's sound. For the kick, Tuned is the Knock or the Thump, whichever the Beat window has, and Both is the two together. Snare is a small drum with wires and Snap three bursts of noise. Sine puts a sine in place of the sound: its pitches are the square's own notes, taken in turn, so it is in tune with the tones.</p>
<div class="brow"><div class="chips" id="clbitc" role="group" aria-label="How finely each value is kept"></div><label class="chk"><input type="checkbox" id="cl-fr"> Free</label></div>
<div class="mix" role="group" aria-label="One drum's cell">
  <label for="cl-st">Start</label><input id="cl-st" type="range" min="0" max="1000" step="1"><output id="cl-st-o" for="cl-st"></output>
  <label for="cl-rp">Scatter</label><input id="cl-rp" type="range" min="0" max="1000" step="1"><output id="cl-rp-o" for="cl-rp"></output>
</div>
<p class="dim hint">Every drum, and the bass, goes through a sample cell of its own. The rest of the cell is on the faders under the square. Tune is the speed of its clock, in the square's small-number ratios, or in semitones when the tones have the piano's tuning. Decay shortens the sound. Damp fades what is above 500 Hz sooner than the rest. Down keeps one value in two, three and so on up to sixteen, for a coarser clock. Cut takes the top off. 8 bit is the uneven steps of the old drum machines, whose roughness rises and falls with the sound; 12 bit is nearly clean. Free never starts a sound from its beginning: the sound goes round without stopping, and each hit opens it wherever it is, so no two hits are quite alike. Start leaves off the front of the sound. Scatter throws each hit to the left or the right by chance.</p>
<p class="sub">All of them</p>
<div class="brow"><span id="kit-draw-l">Each hit</span><div class="chips" id="kitdrawc" role="group" aria-labelledby="kit-draw-l"></div></div>
<div class="mix" role="group" aria-label="Accent">
  <label for="cl-acc">Accent</label><input id="cl-acc" type="range" min="0" max="1000" step="1"><output id="cl-acc-o" for="cl-acc"></output>
</div>
<p class="dim hint">In turn: each hit a drum plays is the next of its sounds, going round. By chance: every hit is drawn. A drum has two loudnesses: the first hit of its lap is the accent, and Accent is how far the others lie under it.</p>
<p class="dim" id="kit-credit">The cell follows Robert Henke's description of <a href="https://www.roberthenke.com/technology/microdrum.html" target="_blank" rel="noopener">MicroDrum</a>, a Max for Live device. None of its code or sounds is in this page, and he had no part in it. The 808 sounds are from the Roland TR-808 Rhythm Composer Sound Sample Set 1.0.0 (1994) by Michael Fischer (Technopolis).</p>
'''+s[j:]
rep("</style>","\n/* the kick's and the snare's levels are on the faders, and Grit is in the cells. The bass's is on its fader and in the Levels window as well */\nlabel[for=k-lvl],#k-lvl,#k-lvl-o,label[for=sn-lvl],#sn-lvl,#sn-lvl-o,label[for=m-grit],#m-grit,#m-grit-o,#fig-t{display:none!important}\n"
    "#fmodec{gap:3px;width:100%}#figrow #fmodec button{flex:1 1 auto;min-width:0;padding:4px 4px;font-size:15px}#scrow{gap:6px}#scrow #fignb button{padding:4px 5px;font-size:15px}#scrow #places button{min-width:28px}#clwhoc,#clplayc{gap:4px}#clwhoc button{min-width:0;padding:5px 7px;min-height:36px}#clwhoc{margin-top:8px}#cl-fr:disabled,#w-kit input[type=range]:disabled{opacity:.35}#clplayc button[hidden]{display:none}\n"
    "@media (max-width:429px){#scrow button,#scrow #places button{padding:4px 5px;font-size:15px}#scrow #places{gap:4px}#scrow #places button{min-width:25px}}\n"
    "@media (max-width:379px){#figrow #fmodec button{padding:4px 2px;font-size:14px}#scrow button,#scrow #fignb button{padding:4px 4px;font-size:14px}#scrow #places{gap:4px}#scrow #places button{padding:4px 5px;min-width:24px}#clwhoc button{padding:5px 4px;font-size:15px}}\n</style>",s.count("</style>"))
# what the other windows say
rep(" Grit puts the drums and the bass through an old sampler's coarser clock.</p>","</p>")
rep("<p class=\"dim hint\">Six faders under the square: kick, skin, shaker, wood, snare and bass. Each is a Euclidean rhythm:","<p class=\"dim hint\">Six faders under the square: kick, skin, shaker, wood, snare and bass. The buttons over them say what they hold: Hits is the rhythm, Level how loud each is, and Tune, Decay, Damp, Down and Cut are each drum's sample cell, explained in the Kit window, and Fill is under Fills, below. Each drum is a Euclidean rhythm:")
# ---------------- the fills: thrown by hand, every so many bars, or before a change; which drums, how long, how busy; and gravity (gravity.js, fills.js) ----------------
rep("  step(s){if(this.later&&s>=this.later.at)this.takeLater();",open(P+'scripts/gravity.js',encoding='utf-8').read()+"  step(s){if(this.later&&s>=this.later.at)this.takeLater();")
rep("    /* a fill: for the steps from `from` up to `to` the skin, wood, snare and shaker play these in place of their rows (a row left out is silent); the kick, the bass and the stab go on as written */\n    if('fill' in o)this.fill=o.fill&&o.fill.rows&&o.fill.to>o.fill.from?o.fill:null;","    if('fill' in o)this.fillIn(o.fill);")
rep("this.bzOn=false;this.fill=null;","this.bzOn=false;this.fq=[];this.ev=[];this.G=null;this.fland=null;this.gc=null;this.gl=new Float32Array(8192);this.gr=new Float32Array(8192);")
rep("if(this.fill&&s>=this.fill.to)this.fill=null;const Fl=this.fill&&s>=this.fill.from?this.fill:null,","const Fl=this.fillAt(s),land=this.fland===s,fx=q=>Fl&&Fl.st!==2&&Fl.rows[q]?Fl.rows[q][s-Fl.from]|0:0,fon=q=>!Fl||(Fl.on?!!Fl.on[q]:q===0||q===5),")
# the landing: the first step after a fill is struck as an accent
rep("let nod=1;if(this.nod&&one){nod=1.2;this.nod=0}","let nod=1;if(this.nod&&one){nod=1.2;this.nod=0}if(land)nod=this.fld>0?this.fld:1.2;if(Fl){this.fland=Fl.to;this.fld=Fl.ld}else if(land)this.fland=null;")
rep("const R=this.nr,av=","if(Fl&&Fl.g&&!Fl.st){Fl.st=1;this.gravGo(Fl,s,fon)}const R=this.nr,av=")
rep("kh=this.nkpat[kj];if(kh&&p.kick){const cl=kh===2||md(s,8)===0?3:2;","kh=this.nkpat[kj];if(kh&&p.kick&&fon(0)){const cl=kh===2||md(s,8)===0||land||fx(0)===3?3:2;")
i=s.index("      if(Fl){const sk=fa(1),w=fa(2)"); j=s.index("      else for(let i=0;i<4;i++){if(!p.nall",i)
s=s[:i]+"      if(Fl&&Fl.st!==2)for(let q=0;q<6;q++){const x=fx(q);if(x&&!(fon(q)&&this.own(q,s)))this.fhit(q,x,s-Fl.from,d,!!Fl.g)}\n"+s[j:].replace("      else for(let i=0;i<4;i++){if(!p.nall","      for(let i=0;i<4;i++){if(!fon([1,4,2,3][i]))continue;if(!p.nall",1)
rep("const cl=hh===2?3:2;Qn(cl,j,turn(R[i],this.nord[i],j));","const cl=hh===2||land||fx([1,4,2,3][i])===3?3:2;Qn(cl,j,turn(R[i],this.nord[i],j));")
rep("if(p.bgen){const B=this.nbr,","if(!fon(5)){}else if(p.bgen){const B=this.nbr,")
rep("  run(L0,R0,SL,SR,a,b){if(b<=a)return;const sr=this.sr,","  run(L0,R0,SL,SR,a,b){if(b<=a)return;if(this.G){this.gl.fill(0,a,b);this.gr.fill(0,a,b)}const sr=this.sr,")
rep("if(cc&&this.cellOut(v,cc,L0,R0,a,b))dead=true;v.t=t;if(dead)this.v.splice(q,1)}}","if(cc&&this.cellOut(v,cc,v.fl&&this.G?this.gl:L0,v.fl&&this.G?this.gr:R0,a,b))dead=true;v.t=t;if(dead)this.v.splice(q,1)}\n    if(this.G)this.echo(L0,R0,a,b)}")
rep("for(;;){const ts=this.when(this.ns);if(ts>=t1)break;const at=Math.max(i0,Math.min(n-1,Math.round((ts-t0)*sr)));this.run(L,R,SL,SR,i0,at);i0=at;this.step(this.ns);this.ns++}",
    "for(;;){const ts=this.when(this.ns),E=this.ev[0],te=E?E.t:1e15,tn=Math.min(ts,te);if(tn>=t1)break;const at=Math.max(i0,Math.min(n-1,Math.round((tn-t0)*sr)));this.run(L,R,SL,SR,i0,at);i0=at;if(te<ts){this.ev.shift();if(this.p.on&&!this.near(E.q,te,ts))this.fhit(E.q,E.x,E.o,0,false,E.m)}else{this.step(this.ns);this.ns++}}")
# the page
i=s.index("/* the fills: a beat, or half a bar, before a change."); j=s.index("/* a touch on a scene's button */",i)
s=s[:i]+open(P+'scripts/fills.js',encoding='utf-8').read()+s[j:]
rep("fillK=0,plWant=-1,plWantAt=0,rngAt=null,fillFor=null,","fillK=1,plWant=-1,plWantAt=0,rngAt=null,")
rep("function chTick(){const run=chRun();","function chTick(){const run=chRun();flTick();")
rep("  paints.push(chips('divs',","  flInit();\n  paints.push(chips('divs',")
rep("merger.connect(fzDry);","toneIn=ctx.createGain();merger.connect(toneIn);toneIn.connect(fzDry);")
rep("merger.connect(gTon);","toneIn.connect(gTon);")
rep('id="fmodec" role="group" aria-label="What the faders hold"></span>','id="fmodec" role="group" aria-label="What the faders hold"></span><button type="button" id="fl-btn">Fill</button>')
# a drum that is in a fill does not light for its own rhythm
rep("hitNow=run&&live&&pat[pos]>0,","hitNow=run&&live&&pat[pos]>0&&!flPl.some(p=>p.from<=4*K&&p.at>4*K&&p.on&&!p.on[FLROW[i]]),")
# saves, scenes, reset
rep("CL:clCopy(CL),cAcc,fMode,kitF,DR,","CL:clCopy(CL),FL:flCopy(FL),cAcc,fMode,kitF,DR,")
rep("({dr:1,CL:clCopy(CL),cAcc,","({dr:1,CL:clCopy(CL),FL:flCopy(FL),cAcc,")
rep("if(clOk(q.CL))CL=clCopy(q.CL);","if(clOk(q.CL))CL=clCopy(q.CL);if(flOk(q.FL))FL=flCopy(q.FL);")
rep("if(clOk(s.CL))CL=clCopy(s.CL);","if(clOk(s.CL))CL=clCopy(s.CL);if(flOk(s.FL))FL=flCopy(s.FL);else if(s.fillK===1||s.fillK===2)FL.n=s.fillK;")
rep("fillK=Math.round(num('fillK',0,2,fillK));","fillK=s.fillK===0?0:1;")
rep("  if(booted)return;booted=true;","  if(booted)return;booted=true;orgSet();headSet();DEFALL=allTake();PL=[];Object.assign(DEFALL.PL[0],{gGain:.75,gBlur:.9,gGlide:.4,gTone:.55});")   # the amplifier as a first visit has it
rep("chips('fillc',['Off','A beat','Half a bar'],x=>x,()=>fillK,i=>{fillK=i;if(!i)fillCancel()}),","chips('flevc',FLEV,x=>x?String(x):'Off',()=>FLEV.indexOf(FL.ev),i=>{FL.ev=FLEV[i]}),chips('flkpc',['A new one','The last one'],x=>x,()=>FL.kp?1:0,i=>{FL.kp=i}),chips('flnc',FLN,x=>String(x),()=>FLN.indexOf(FL.n),i=>{FL.n=FLN[i]}),chips('flgkc',['Off','Hits','Echo','Tones'],x=>x,()=>FL.g<.005?0:FL.gk,i=>{if(!i)FL.g=0;else{FL.gk=i;if(FL.g<.005)FL.g=.6}}),flCtl,")
rep("function cellPaint(){","function cellPaint(){flCtl();$('clkick').hidden=dSel!==0;$('clbass').hidden=dSel!==5;")
rep('<button id="rec" type="button" aria-pressed="false">Record</button>','<button id="rec" type="button" aria-pressed="false">Record</button>\n  <button id="reset" type="button">Reset</button>')
i=s.index('<div class="brow"><span id="fill-l">Fill</span>'); j=s.index('<div class="brow" id="roamrow">',i)
s=s[:i]+s[j:]

# ---------------- what is where: the Beat window is the fills, the tempo and the drummer; what the kick and the bass sound like is in the Kit window, under One drum ----------------
i=s.index('<section class="win" id="w-beat"'); j=s.index('</section>',i); W=s[i:j]
def cut(a,b,inc=True):
    global W
    x=W.index(a); y=W.index(b,x)+(len(b) if inc else 0); t=W[x:y]; W=W[:x]+W[y:]; return t
kick=cut('<p class="sub">Kick</p>','<p class="sub" id="figsub">',False)
bass=cut('<p class="sub">Bass</p>','<p class="sub" id="stabsub">',False)
khpb=re.search(r'<div><span id="khpb-l">.*?</div></div>',kick,re.S).group(0)
koct=re.search(r'<div><div class="row"><span id="koct-l">.*?</div></div>',kick,re.S).group(0)
four=re.search(r'<div class="brow" id="kfourrow">.*?</div></div>',kick,re.S).group(0)
brow=re.findall(r'<div class="brow">.*?</div></div>',bass,re.S); assert len(brow)==2
bhint=re.search(r'<p class="dim hint">.*?</p>',bass,re.S).group(0)
KICK='<div id="clkick" hidden><div class="brow"><span id="kkind-l">Tuned kick</span><span class="chips" id="kkindc" role="group" aria-labelledby="kkind-l"></span></div>'+koct+'<label class="chk" hidden><input type="checkbox" id="k-on" checked> Kick</label>'+four+'<p class="dim hint">Thump is long, soft and low. Knock is short, round and dry. Both are tuned to the base, this many octaves below it, and are heard when the kick plays Tuned or Both.</p></div>\n'
BASS='<div id="clbass" hidden>'+brow[0].replace('>Bass<','>Pitch<')+brow[1].replace('>Its notes<','>Notes<')+bhint+'</div>\n'
FILLS="""<p class="sub first">Fills</p>
<div class="brow"><button type="button" id="fl-go">Throw a fill</button></div>
<div class="mix" role="group" aria-label="Gravity">
  <label for="fl-g">Gravity</label><input id="fl-g" type="range" min="0" max="1000" step="1"><output id="fl-g-o" for="fl-g"></output>
</div>
<div class="brow"><span id="flgk-l">Pulls on</span><div class="chips" id="flgkc" role="group" aria-labelledby="flgk-l"></div></div>
<p class="dim hint">A fill adds to the rhythm and takes nothing out of it, and the first beat after it is struck as an accent. Gravity is how steeply it falls, and right down is off: the fill as it is, on the grid. Hits: the rhythm stays where it is and the fill's hits come off the grid over it, far apart at first, each gap shorter than the last by the same ratio and each hit louder, crowding onto the first beat of the next bar. Echo: the fill's hits go into a delay as well, whose time falls away, so the echoes crowd together and climb. Tones: the fill is played as it is, and the drone bounces under it, faster and faster, and is whole again on the line.</p>
<div class="brow"><span id="fln-l">Beats long</span><div class="chips" id="flnc" role="group" aria-labelledby="fln-l"></div></div>
<div id="flwc" role="group" aria-label="What each drum does in a fill"></div>
<p class="dim hint">Touch a drum to change what it does in a fill. Adds: it keeps its own rhythm, and the fill's hits are put in around it; where one would land on a hit of its own, its own is the one struck. The fill's hits are dealt round the drums that add, a few steps to each in turn. Goes on: its own rhythm and nothing more. Rests: silent, so with some at rest a fill has a gap in it. A touch counts at once, in the middle of a fill too.</p>
<div class="mix" role="group" aria-label="The fills">
  <label for="fl-bz">Busy</label><input id="fl-bz" type="range" min="0" max="1000" step="1"><output id="fl-bz-o" for="fl-bz"></output>
</div>
<div class="brow"><span id="flkp-l">Each time</span><div class="chips" id="flkpc" role="group" aria-labelledby="flkp-l"></div></div>
<div class="brow"><span id="flev-l">Every, bars</span><div class="chips" id="flevc" role="group" aria-labelledby="flev-l"></div></div>
<div class="brow"><label class="chk"><input type="checkbox" id="fl-ch"> Before a change of scene</label></div>
<p class="dim hint">Throw a fill, and Fill at the end of the row over the faders, are the same: a fill lands on the first bar line it has room to reach, and the button blinks while it waits. Touch it again before it starts to call it off. Busy thins the fill out or fills it in. A new one is drawn each time, or The last one is kept.</p>
"""
FILLMORE="""<p class="sub">How a fill is made</p>
<div class="mix" role="group" aria-label="How a fill is made">
  <label for="fl-ts">Start</label><input id="fl-ts" type="range" min="0" max="1000" step="1"><output id="fl-ts-o" for="fl-ts"></output>
  <label for="fl-hd">Hand</label><input id="fl-hd" type="range" min="1" max="8" step="1"><output id="fl-hd-o" for="fl-hd"></output>
  <label for="fl-gh">Ghosts</label><input id="fl-gh" type="range" min="0" max="1000" step="1"><output id="fl-gh-o" for="fl-gh"></output>
  <label for="fl-rs">Rise</label><input id="fl-rs" type="range" min="200" max="1000" step="1"><output id="fl-rs-o" for="fl-rs"></output>
  <label for="fl-rm">Room</label><input id="fl-rm" type="range" min="0" max="80" step="1"><output id="fl-rm-o" for="fl-rm"></output>
  <label for="fl-ld">Landing</label><input id="fl-ld" type="range" min="1000" max="1600" step="1"><output id="fl-ld-o" for="fl-ld"></output>
</div>
<div class="brow"><button type="button" id="fl-def">As they began</button></div>
<p class="dim hint">These six numbers were fixed until now. A fill is made like this. Its length is cut into runs of a beat or half a bar, and for each a written run is drawn from five, for skin, wood and snare, in ghosts, hits and accents. In a fill of more than one run the early runs are thinned and the last is whole, and accents are kept for the last: Start is the chance a hit of the first run is kept. Busy then takes hits out or puts them in, and Ghosts is how many of those put in are ghosts. Then the hits are dealt round the drums that add, in an order drawn for that fill: Hand is the most steps in a row one drum is given. With Gravity pulling on the hits, each hit is louder than the one before, and Rise is how loud the first is against the last; and a hit that would land nearer than Room to a hit of the drum\'s own is left out. Landing is how much harder the first step after the fill is struck. As they began puts the six back.</p>
"""
x=W.index('<div class="ctls">'); W=W[:x]+FILLS+'<p class="sub">Tempo</p>\n'+W[x:]
y=W.index('id="divs"'); y=W.index('</div></div>',y)+len('</div></div>'); W=W[:y]+'\n  '+khpb+W[y:]
x=W.index('<div class="mix" role="group" aria-label="The drummer">'); W=W[:x]+'<p class="sub">The drummer</p>\n'+W[x:]
W=W.replace("explained in the Kit window, and Fill is under Fills, below. Each drum","explained in the Kit window. Each drum")
W=W+FILLMORE
s=s[:i]+W+s[j:]
i=s.index('<section class="win" id="w-kit"'); j=s.index('</section>',i); W=s[i:j]
one=cut('<p class="sub">One drum</p>','<p class="sub">All of them</p>',False).replace('<p class="sub">One drum</p>','<p class="sub first">One drum</p>')
x=one.index('<div class="brow"><div class="chips" id="clbitc"'); one=one[:x]+KICK+BASS+one[x:]
x=W.index('<div class="brow"><span id="kit-src-l">'); W=W[:x]+one+'<p class="sub">The kit</p>\n'+W[x:]
W=W.replace('For the kick, Tuned is the Knock or the Thump, whichever the Beat window has, and Both is the two together.','For the kick, Tuned is the Knock or the Thump, and Both is the two together.')
s=s[:i]+W+s[j:]
# the kick is on or off by its fader; a save with it switched off comes back with no hits on it
rep("function plPut(q){if(!q)return;","function plPut(q){if(!q)return;q=kOnFix(q);")
rep("const plTake=()=>","const kOnFix=q=>q&&q.kOn===false?Object.assign({},q,{kOn:true,DR:drOk(q.DR)?q.DR.map((r,i)=>i?r:[r[0],0,r[2]]):q.DR}):q;\nconst plTake=()=>")
rep("  if(s){const num=(k,lo,hi,cur)=>","  s=kOnFix(s);if(s){const num=(k,lo,hi,cur)=>")
rep("</style>","#reset{padding-left:8px;padding-right:8px}.top{gap:6px}#figrow{gap:6px}#figrow #fmodec{width:auto;flex:1 1 auto}#fl-btn{min-height:34px;padding:4px 7px;font-size:15px;font-weight:700;flex:none}#fl-go{font-weight:700}#fl-btn.on,#fl-go.on{background:var(--free);color:var(--paper);border-color:var(--free)}#fl-btn.wait,#fl-go.wait{animation:wt .5s steps(2,jump-none) infinite}@keyframes wt{to{opacity:.35}}\n"
    "#w-beat{max-height:56vh;max-height:56dvh}.sub.first{border-top:0;margin-top:0;padding-top:4px}#flnc button{min-width:0;padding:5px 7px}#flevc{gap:4px}#flevc button{min-width:0;padding:5px}#flev-l{white-space:nowrap}#flwc{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:4px;margin:8px 0}#flwc button{min-width:0;padding:5px 0;line-height:1.15;font-size:15px}#flwc span,#flwc small{display:block}#flwc small{font-size:12px}#clkick[hidden],#clbass[hidden]{display:none}#clkick .chips,#clbass .chips{gap:4px}\n"
    "@media (max-width:379px){#power,#rec,#reset{padding-left:6px;padding-right:6px}.top{gap:5px}#beatline{font-size:11px}.idb h1{font-size:15px}#fl-btn{padding:4px 5px;font-size:14px}}\n</style>",s.count("</style>"))
# ---------------- the bass: a sequenced line, a dub line, and a wobble, dry (wob.js, bass.js) ----------------
rep("  hit(i,vel,tap,x){const n0=this.v.length,cc=i<6&&this.p.cell?this.p.cell[i]:null;if(cc&&cc.sn)this.sine(i,vel,tap,x);",
    open(P+'scripts/wob.js',encoding='utf-8').read()+"  hit(i,vel,tap,x){const n0=this.v.length,cc=i<6&&this.p.cell?this.p.cell[i]:null;if(cc&&cc.sn)this.sine(i,vel,tap,x);else if(cc&&i===5&&this.p.bwob)this.wob(vel,tap,x);")
rep("cell:null,acc:-1,","cell:null,acc:-1,bwob:null,bsq:null,")
rep("this.fq=[];this.ev=[];","this.fq=[];this.ev=[];this.bq=null;this.bl=null;")
rep("if(!fon(5)){}else if(p.bgen){","if(!fon(5)){}else if(p.bsq)this.seq(s);else if(p.bgen){")
rep("      else if(v.k===1){const at=.004*sr,","      else if(v.k===13){dead=this.wobRun(v,L,R,a,b,this.tNow);t=v.t}\n      else if(v.k===1){const at=.004*sr,")
rep("v.fl&&this.G?this.gl:L0,v.fl&&this.G?this.gr:R0,a,b)","v.fl&&this.G?this.gl:v.k===13?SL:L0,v.fl&&this.G?this.gr:v.k===13?SR:R0,a,b)")
rep("{0:1.07,5:1.9,6:1.55,7:1.2,8:1.5,11:1.6}","{0:1.07,5:1.9,6:1.55,7:1.2,8:1.5,11:1.6,13:1}")
rep("for(const v of this.v)if(v.row===i&&(v.k===12||(i===5&&v.k===1)))v.rel=1;","for(const v of this.v)if(v.row===i&&(v.k===12||(i===5&&(v.k===1||v.k===13)))){v.rel=1;v.gt=0}")
rep("if(!(this.p.blev>0))for(const v of this.v)if(v.k===1)v.rel=1}","if(!(this.p.blev>0))for(const v of this.v)if(v.k===1||v.k===13){v.rel=1;v.gt=0}}")
rep("      for(const v of this.v)if(v.k===1)v.rel=1;   /* the bass is one voice","      for(const v of this.v)if(v.k===1||v.k===13){v.rel=1;v.gt=0}   /* the bass is one voice")
# the second pair of channels is the wobble bass's alone here: straight out, no room, no echo
rep("stabBus.connect(master);{const xs=ctx.createGain();xs.gain.value=.5;stabBus.connect(xs);xs.connect(conv)}","stabBus.connect(master);")
rep("xs.connect(conv);stabBus.connect(echoIn)}","xs.connect(conv)}")
# the page
rep("const DMAX=32,DTAP=",open(P+'scripts/bass.js',encoding='utf-8').read()+"const DMAX=32,DTAP=")
rep("bs:bassNotes(),","bs:bNotes(),bwob:bSnd&&!CL[5].sn?{k:bVo,rt:BRT[bRt],d:+bDp.toFixed(3),h:bHold}:null,bsq:bLine?blNow():null,")
rep("$('fig-new').addEventListener('click',bgNew);$('fig-back').addEventListener('click',bgBack);","$('fig-new').addEventListener('click',blNew);$('fig-back').addEventListener('click',blBack);")
rep("$('fignb').hidden=!b;$('fig-back').disabled=!BCH.length;","$('fignb').hidden=!b;$('fig-back').disabled=!(bLine?SQH:BCH).length;")
rep("const cw=G.sw/n;for(let j=0;j<n;j++){const x=G.sx+j*cw;if(j%4===0&&n%4===0&&j)","if(bass&&bLine){sqDraw(g,G,live,pos,run);return}\n    const cw=G.sw/n;for(let j=0;j<n;j++){const x=G.sx+j*cw;if(j%4===0&&n%4===0&&j)")
rep("pat=drPat(q),pos=Math.floor(frac(4*K/n)*n),hitNow=","pat=i===5&&bLine?blNow().e:drPat(q),pos=Math.floor(frac(4*K/n)*n),hitNow=")
rep("['Bass','Sine']],","['Round','Wobble','Sine']],")
rep("i===0?kitKick:i===4?snKind:0,plSet","i===0?kitKick:i===4?snKind:i===5?bSnd:0,plSet")
rep("else if(i===4)snKind=k}}","else if(i===4)snKind=k;else if(i===5)bSnd=k}}")
rep("function cellPaint(){flCtl();","function cellPaint(){flCtl();bCtl();")
rep("CLN(.5,{b12:1})]","CLN(.66,{b12:1})]")
# saves, scenes, Bath, Reset
rep("({dr:1,CL:clCopy(CL),FL:flCopy(FL),","({dr:1,...bState(),CL:clCopy(CL),FL:flCopy(FL),")
rep("CL:clCopy(CL),FL:flCopy(FL),cAcc,fMode,","...bState(),CL:clCopy(CL),FL:flCopy(FL),cAcc,fMode,")
rep("if(drOk(q.DR))DR=drFix(q.DR);","if(drOk(q.DR))DR=drFix(q.DR);bPut(q,false);")
rep("if(drOk(s.DR))DR=drFix(s.DR);","if(drOk(s.DR)){DR=drFix(s.DR);bPut(s,true)}")
rep("BC:{n:[1],r:0}});","BC:{n:[1],r:0},bLine:0,bSnd:0});")
rep("KITH=[];BCH=[];","KITH=[];BCH=[];SQH=[];")
rep("  flInit();\n","  flInit();bInit();\n")
rep("chips('flevc',FLEV,","chips('blinec',['By rule','Sequence','Dub'],x=>x,()=>bLine,i=>bLineSet(i)),chips('bpvc',BPV,x=>x?String(x):'Off',()=>bPv,i=>{bPv=i}),chips('bvoc',['Sub','Growl','Log'],x=>x,()=>bVo,i=>{bVo=i}),chips('brtc',BRT,x=>x<0?'Each note':x?String(x):'Mixed',()=>bRt,i=>{bRt=i}),chips('flevc',FLEV,")
# the windows
rep('<p class="sub">Tempo</p>\n',"""<p class="sub">Bass line</p>
<div class="brow"><span id="bline-l">Line</span><div class="chips" id="blinec" role="group" aria-labelledby="bline-l"></div></div>
<div class="brow"><span>Another</span><span class="cbtn"><button type="button" id="bl-new">New</button><button type="button" id="bl-back">Back</button></span></div>
<div class="brow" id="bpvrow"><span id="bpv-l">Push, bars</span><div class="chips" id="bpvc" role="group" aria-labelledby="bpv-l"></div></div>
<p class="dim hint">Sequence is a tight loop of sixteenths on two or three notes: the root, leaps to its octave, sometimes the fifth or a note close by, always from the square. Accents fall between the beats, and once or twice a bar a note slides into the next. The bass's Hits fader is how many of the steps are struck. The beats, where the kick is, are the last to be filled. Steps is how long the loop is, and Turn slides it against the drums. New draws another line and Back returns. Push: every so many bars, the second half of the bar comes a sixteenth early, into the line. Dub is a few long low notes over two bars, with silence between them and no octaves; its Hits fader is how many notes there are. By rule is the bass as it was. In the strip, a block is as tall as its note is high, dark for an accent, and joined to the next where it slides; on the dub line it is as long as the note, with its wobbles in it.</p>
<p class="sub">Tempo</p>
""")
# the base pitch, from the Beat window to the top of Tuning
m=re.search(r'  <div class="ctl"><label for="base">Base pitch</label>.*?</div>\n',s); assert m
BASE=m.group(0); rep(BASE,'')
rep('aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="tones">Close</button></div>\n<div class="ctls">\n','aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="tones">Close</button></div>\n<div class="ctls">\n'+BASE)
rep('<div class="chips" id="divs" role="group" aria-labelledby="div-l"></div></div>','<div class="chips" id="divs" role="group" aria-labelledby="div-l"></div><p class="dim hint">The base pitch is at the top of Tuning.</p></div>')
i=s.index('<div id="clbass" hidden>'); j=s.index('</div>\n',s.index('<p class="dim hint">',i)); K=s[i:j]
rows=re.findall(r'<div class="brow">.*?</div></div>',K,re.S); assert len(rows)==2,len(rows)
s=s[:i]+'<div id="clbass" hidden>'+rows[0]+'<div id="bround">'+rows[1]+"""</div><div id="bwob"><div class="brow"><span id="bvo-l">Voice</span><div class="chips" id="bvoc" role="group" aria-labelledby="bvo-l"></div></div>
<div class="brow"><span id="brt-l">Wobbles a beat</span><div class="chips" id="brtc" role="group" aria-labelledby="brt-l"></div></div>
<div class="mix" role="group" aria-label="The wobble">
  <label for="b-dp">Wobble</label><input id="b-dp" type="range" min="0" max="1000" step="1"><output id="b-dp-o" for="b-dp"></output>
</div></div>"""+K[K.index('<p class="dim hint">'):].replace('<p class="dim hint">','<p class="dim hint">Round is the bass as it was. Wobble is one low voice in two kinds. Sub is a sine that is driven harder and softer, so its overtones bloom and sink. Growl is the same frequency modulation the tones have, pushed in and out over a plain sine. Log is the amapiano log drum: the Log Drum preset of the DX10 synthesizer, worked out here by that synthesizer\'s own arithmetic, with a soft clip after it. Each note is struck: a burst of hollow overtones that is over in a hundredth of a second, then a short hollow note. One thing is this page\'s own: each strike starts from the place that leaves the note\'s own pitch strongest, so every note of the line is heard at its own pitch. On the synthesizer some strikes come out with the twelfth on top instead, as it falls. With it the slider is Hit, how hard it is struck: harder is louder, brighter and more clipped, and an accent is struck harder than the rest. Notes is the preset\'s own decay, as it is at Plucked and longer at Rung and Held. A note tied to the next slides into it. Wobbles a beat is how fast. Each note gives every note one swell, so the wobble has the rhythm of the line; Mixed changes speed, by the half bar, or by the note on the dub line. Notes: Plucked leaves the steps that are not struck silent, and Held runs each note into the next. Wobble is how deep. It goes straight out, with no room on it. ',1)+s[j:]
rep('<button type="button" id="try-bath">Bath</button>','<button type="button" id="try-bath">Bath</button><button type="button" id="try-motor">Motor</button><button type="button" id="try-dub">Dub</button>')
rep('<p class="dim hint">Bath sets a slow, soft place',"<p class=\"dim hint\">Motor is the opposite of Bath: a dry sequenced bass carrying the beat, with the kick on the beats, the shaker between them, the snare on two and four and nothing else, under your tones as they are. Dub is half time: the kick on the one, the snare on the third beat, a few hats, and long wobbling notes under them. Both leave the tempo alone.</p>\n<p class=\"dim hint\">Bath sets a slow, soft place")
rep("</style>","#bround[hidden],#bwob[hidden],#bpvrow[hidden]{display:none}#blinec,#brtc,#bvoc{gap:4px}#blinec button{min-width:0;padding:5px 9px}#brtc button{min-width:0;padding:5px 8px}#bl-new,#bl-back{min-height:38px}\n</style>",s.count("</style>"))
# ---------------- the amplifier: three kinds that bend each tone by itself, in place of the fuzz (bliss.js) ----------------
i=s.index("function ampSet(){if(!ctx||!amps)return;"); j=s.index("/* tell the strings what to play, when it has changed",i)
s=s[:i]+open(P+'scripts/bliss.js',encoding='utf-8').read()+s[j:]
i=s.index("function ampPlace(){if(!ctx||!amps||!fz)return;"); j=s.index("function strTick(run)",i); s=s[:i]+s[j:]
rep("const AMPLEV=.27;   /* set so that three tones through the amplifier are about as loud as the same three plain (measured: from 2 dB over to 1 dB under, from no Gain to full). Its own slider, at its middle, gave .4 */","const AMPLEV=.8;   /* as the plain tones have it: the amplifier gives back as much as it is given */")
rep("let fz=false,gFeed=1,gMode=1,gK=7,gN=16,gRot=0,gSet=0,gGain=.3,gBlur=.6,gGlide=.25,gTone=.75,","let fz=false,gFeed=1,gMode=1,gK=7,gN=16,gRot=0,gSet=0,gGain=.55,gBlur=.4,gGlide=.2,gTone=.6,")
i=s.index("  gIn=ctx.createGain();gTon=ctx.createGain();gTon.gain.value=0;toneIn.connect(gTon);"); j=s.index("  /* when the tones go through the amplifier they get the arm as well",i)
s=s[:i]+"  gIn=ctx.createGain();gPre=null;ampBuild();\n"+s[j:]
i=s.index("  /* The guitars. Two of them, one to each side, each through its own chain"); j=s.index("  gBus=ctx.createGain();gBus.gain.value=0;gBus.connect(master);",i); s=s[:i]+"  /* the amplifier's way out, with a little of the room on it: it has a tail of its own */\n"+s[j:]
rep("gBus.connect(master);{const gs=ctx.createGain();gs.gain.value=.6;gBus.connect(gs);gs.connect(conv)}","gBus.connect(master);{const gs=ctx.createGain();gs.gain.value=.3;gBus.connect(gs);gs.connect(conv)}")
i=s.index("function irSet(fbk){if(!ctx||!amps"); j=s.index("  glLfo.frequency.setTargetAtTime(fbk/8,ctx.currentTime,.05)}",i); s=s[:i]+"function irSet(fbk){if(!ctx||!glLfo||!(fbk>0))return;const k=fbk.toFixed(4);if(k===irKey)return;irKey=k;\n"+s[j:]
# each tone's own path
rep("d.g.connect(d.dl);d.dl.connect(d.gl);d.gl.connect(merger,0,0);d.g.connect(d.dr);","const pl=ampJoin(d);pl.connect(d.dl);d.dl.connect(d.gl);d.gl.connect(merger,0,0);pl.connect(d.dr);")
rep("function detach(d){","function detach(d){ampPart(d);")
rep("d.ga.gain.setTargetAtTime(d.amp*(1-am/2),now,.05);","d.ga.gain.setTargetAtTime(d.amp*(1-am/2),now,.05);ampTone(d);")
# its state: which kind, in saves and scenes. A save from the fuzz comes over to the first kind, with the sliders where this amplifier starts, since they meant something else
s=re.sub(r"const plTake=\(\)=>\(\{dr:1,","const plTake=()=>({dr:1,gA,",s,count=1); rep("const snap=()=>({v:3,dr:1,","const snap=()=>({v:3,dr:1,gA,")
rep("gGain=n(q.gGain,gGain,0,1);gBlur=n(q.gBlur,gBlur,0,1);gGlide=n(q.gGlide,gGlide,0,1);gTone=n(q.gTone,gTone,0,1);","if(q.gA==null)q=Object.assign({},q,AMPD);gA=ix(q.gA,GAMPS,0);gGain=n(q.gGain,gGain,0,1);gBlur=n(q.gBlur,gBlur,0,1);gGlide=n(q.gGlide,gGlide,0,1);gTone=n(q.gTone,gTone,0,1);")
rep("gGain=num('gGain',0,1,gGain);gBlur=num('gBlur',0,1,gBlur);","if(s.gA==null)Object.assign(s,AMPD);gA=idx('gA',GAMPS,0);gGain=num('gGain',0,1,gGain);gBlur=num('gBlur',0,1,gBlur);")
rep("DEFALL=allTake();PL=[];Object.assign(DEFALL.PL[0],{gGain:.75,gBlur:.9,gGlide:.4,gTone:.55});","DEFALL=allTake();PL=[];")
rep("if(airFirst){gGain=.75;gBlur=.9;gGlide=.4;gTone=.55;airFirst=false}","airFirst=false;")
# the window
rep("chips('feedc',['Off','On'],x=>x,()=>fz?1:0,i=>{gFeed=1;fz=!!i;gSet=0;ampSet()})","chips('feedc',['Off'].concat(GAMPS),x=>x,()=>fz?gA+1:0,i=>{gFeed=1;fz=!!i;if(i)gA=i-1;gSet=0;ampSet()})")
i=s.index('<p class="dim hint">The amplifier is for the tones. On puts them through it'); j=s.index('</p>',i)+4
s=s[:i]+"""<p class="dim hint">The amplifier is for the tones, and works on each of them by itself, so a chord stays as clear as it was and every tone keeps its swell. Bloom grows the overtones above each tone, and they come up and sink with its swell; Gain is how many. Halo leaves the tones as they are and hangs their octaves and twelfths over them in a long tail; Gain is how much of those. Rotary is a gentler Bloom through a slowly turning speaker. Blur is the tail: how much of the sound is heard as a haze of several seconds. Glide lets the tones sag in pitch and come back, once in two bars. Tone is how bright it is. It is as loud as Tones, in the Levels window, makes it.</p>"""+s[j:]
st=(datetime.datetime.now(datetime.timezone.utc)-datetime.timedelta(hours=8)).strftime('%-d %b, %H:%M')
m=re.search(r'(<p class="dim" id="build">This copy was built )[^<]*(</p>)',s); assert m
s=s[:m.start()]+m.group(1)+st+'.'+m.group(2)+s[m.end():]
os.makedirs(P+'drift-henke',exist_ok=True)
open(P+'drift-henke/index.html','w',encoding='utf-8').write(s); print('built',len(s.encode()))
