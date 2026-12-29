# Drift bliss: Drift canon (the square, tones, kick, and breaks placed on the square that all read one loaded loop) with Drift fuzz's two simulated guitars and its note sets and tunings.
# It runs the Drift fuzz builder's own edits against the Drift canon page, leaving out the few that belong to the caught bar, then makes the edits that are this page's own.
import re
SKIP=("cTune=.6,cDrone=1,cBright=.5,cEvery=0","{const q=ratOf(d.c),w=rowOf(d.r);setT(li.children[0],(q[0]+'/'+q[1]).padEnd(5)","orgStep(dt);conduct(now,!!run);","tones:dots.map(d=>{const q=ratOf(d.c);return[q[0]/q[1],d.vol]})",
      "dots.map(d=>ratOf(d.c).join('/')+'x'+Math.round(d.vol*8)).join(' ')","const KEY='driftcatch.v1';","  if(!s){try{const x=JSON.parse(localStorage.getItem('driftorigin.v1')","return'drift-catch-take-'","indexedDB.open('drift-catch-takes',1)","<h1>Drift catch</h1>")
code=open('/home/claude/scripts/mk_fuzz.py',encoding='utf-8').read()
code=code.replace("/home/claude/drift-catch/index.html","/home/claude/drift-canon/index.html").replace("/home/claude/drift-fuzz/index.html","/home/claude/drift-bliss/index.html")
code,n=re.subn(r"def rep\(a,b,n=1\):\n    global s\n    assert s\.count\(a\)==n,\(a\[:90\],s\.count\(a\)\); s=s\.replace\(a,b\)\n",
  "def rep(a,b,n=1):\n    global s\n    if a.startswith(SKIP): return\n    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)\n",code); assert n==1
exec(code,{'SKIP':SKIP})
p='/home/claude/drift-bliss/index.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
# the tones list names a tone by its note set and tuning; a break keeps its ratio
rep("):(q[0]+'/'+q[1]).padEnd(5)+fOf(d).toFixed(2)","):txtOf(d.c).padEnd(5)+fOf(d).toFixed(2)")
# the strings are for the tones only, not the breaks
rep("faceStep(dt);orgStep(dt);","faceStep(dt);orgStep(dt);strTick(!!run);")
rep("mode=PICKS[gMode][1],n=dots.length,pos=[];","mode=PICKS[gMode][1],ds=dots.filter(d=>!d.k),n=ds.length,pos=[];")
rep("  dots.map((d,i)=>[fOf(d),i]).sort((a,b)=>a[0]-b[0]).forEach((q,k)=>{pos[q[1]]=k});","  ds.map((d,i)=>[fOf(d),i]).sort((a,b)=>a[0]-b[0]).forEach((q,k)=>{pos[q[1]]=k});")
rep("  const str=dots.map((d,i)=>{const v=Math.pow(d.vol/.75,2)","  const str=ds.map((d,i)=>{const v=Math.pow(d.vol/.75,2)")
# the guitars start hazy here: each string picked with its tone's swell, the amplifier close to clean
rep("let fz=true,gFeed=0,gMode=0,gK=16,gN=16,gRot=0,gSet=0,gGain=.8,gBlur=1,gGlide=.5,gTone=.6,gLvl=.55,","let fz=true,gFeed=0,gMode=1,gK=7,gN=16,gRot=0,gSet=0,gGain=.3,gBlur=.6,gGlide=.25,gTone=.75,gLvl=.5,")
# names, saved state: a first visit starts from Drift canon as it was left, breaks and all
rep("const KEY='driftcanon.v1';","const KEY='driftbliss.v1';")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftscrew.v1')","  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcanon.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from Drift canon as it was left, where that page shares this site */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftscrew.v1')")
for a,b in [("return'drift-canon-take-'","return'drift-bliss-take-'"),("indexedDB.open('drift-canon-takes',1)","indexedDB.open('drift-bliss-takes',1)"),("title:'Drift canon take '","title:'Drift bliss take '"),("<h1>Drift canon</h1>","<h1>Drift bliss</h1>")]:
    if s.count(a)==1: s=s.replace(a,b)
    else: print('name not found:',a,s.count(a))
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift bliss is a touch instrument for a phone, for slow hazy breakbeat music: drone tones on a grid of pitch ratios, two simulated shoegaze guitars with a string for each tone, '
     'and breaks placed on the same grid, which all read one drum loop that you load, each at its own small-ratio speed and snapping back in step with a steady kick. '
     'Grit, tone and wobble for the loop, a tremolo-arm glide and a backwards reverb for the guitars, note sets and tunings, spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift bliss</title>',s,count=1)
rep('Drift canon. The same plain page as Drift field','Drift bliss. The same plain page as Drift field')
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))
