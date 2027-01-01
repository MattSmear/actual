# Drift euclid yoked: Drift euclid with each tone's ring taken from its own pitch ratio (yoked.js), and no ring to set for the tones.
# For its first half hour, on 31 Dec 2026, the page was called Euclid yoked and lived in `euclid-yoked/`. A save left there (euclidyoked.v1) is taken up on a first visit, and the takes are kept under the name they had.
# Made from the built page of Drift euclid, which it leaves as it is.
import os,re,datetime
P='/home/claude/'
# (the built page as it stands before the deal goes in: `mk_euclid.py` writes it beside the page itself. The deal is of one ring, and here each tone has its own)
s=open(P+'scripts/out/drift-euclid-nodeal.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110])
    s=s.replace(a,b)

# ---------------- its own name, save and takes; a first visit starts from Drift euclid as it was left, or Drift path ----------------
rep('<title>Drift euclid</title>','<title>Drift euclid yoked</title>')
rep('<h1>Drift euclid</h1>','<h1>Drift euclid yoked</h1>')
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift euclid yoked: a phone sound instrument. Drone tones in small-number ratios on a touch square. Each tone\'s swells follow a Euclidean ring taken from its own pitch ratio, so rhythm and pitch share their numbers. With five drums and a bass whose wobble has a ring of its own.">')
rep("const KEY='drifteuclid.v1',firstPath=false","const KEY='drifteuclidyoked.v1',firstPath=false")
rep("localStorage.getItem(KEY)||localStorage.getItem('driftpath.v1')||","localStorage.getItem(KEY)||localStorage.getItem('euclidyoked.v1')||localStorage.getItem('drifteuclid.v1')||localStorage.getItem('driftpath.v1')||")
rep("'drift-euclid-takes'","'euclid-yoked-takes'")
rep("return'drift-euclid-take-'","return'drift-euclid-yoked-take-'")
rep("'Drift euclid take '","'Drift euclid yoked take '")

# ---------------- each tone's ring is its ratio ----------------
rep(open(P+'scripts/euclid.js',encoding='utf-8').read(),open(P+'scripts/yoked.js',encoding='utf-8').read())
rep("const lfoF=d=>fbCur*amRate(d)*(1+d.dev)/EU.n;","const lfoF=d=>fbCur*amRate(d)*(1+d.dev)/euOf(d).n;")
rep("o.setPeriodicWave(euWave(frac((amRate(d)*beatPos(T)+amFlip(d)-euTurn(d))/EU.n)));o.frequency.value=lfoF(d);d.devA=d.dev;",
    "{const r=euOf(d);d.ek=r.k+'/'+r.n;o.setPeriodicWave(euWave(frac((amRate(d)*beatPos(T)+amFlip(d)-euTurn(d))/r.n),r))}o.frequency.value=lfoF(d);d.devA=d.dev;")
rep("d.ga.gain.setTargetAtTime(d.amp*(1-am*(1-euMu())),now,.05);","d.ga.gain.setTargetAtTime(d.amp*(1-am*(1-euMu(d))),now,.05);")
# a tone that has come to a column with another ring takes that ring up
rep("if(d.lg&&now>d.lfoT+.08)d.lg.gain.setTargetAtTime(d.amp*am,now,.05);","if(d.lg&&now>d.lfoT+.08)d.lg.gain.setTargetAtTime(d.amp*am,now,.05);if(d.lfo&&d.ek!==euKeyOf(d))lfoStart(d,now+.02);")
# there is no ring to keep: it is where the tones are
rep(",gRing,eu:[EU.k,EU.n],depth,wander,resetN,wave,",",gRing,depth,wander,resetN,wave,")
rep("function plPut(q){if(!q)return;q=kOnFix(q);if(euIn(q.eu))euApply();","function plPut(q){if(!q)return;q=kOnFix(q);")
rep("const snap=()=>({v:3,dr:1,gA,tpN,eu:[EU.k,EU.n],","const snap=()=>({v:3,dr:1,gA,tpN,")
rep("if(s)euIn(s.eu);","")
# no sliders for it, and what it is said once, behind the ?
i=s.index('\n  <div class="ctl"><label for="eu-k">Swells</label>'); j=s.index('it is the plain swell.</p></div>',i)+len('it is the plain swell.</p></div>')
s=s[:i]+s[j:]
rep('<div class="ctl"><label for="depth">Swell depth</label><output id="depth-o" for="depth"></output><input type="range" id="depth" min="0" max="1000" step="1"></div>',
    '<div class="ctl"><label for="depth">Swell depth</label><output id="depth-o" for="depth"></output><input type="range" id="depth" min="0" max="1000" step="1"><p class="dim hint">Each tone\'s swells follow a ring of its own, and the ring is its pitch. Of the two numbers of its ratio, the larger is the steps and the smaller is how many of them swell, spread as evenly as they will go. So a tone at 3/2 swells on 2 of every 3 steps, one at 8/3 on 3 of every 8, and one at 1/1 on every step, the plain swell. On the other steps the tone stays down, as far as Swell depth says. A tone\'s row says how fast the steps come. Move a tone to another column and its rhythm changes with its pitch. Each tone\'s ring is also turned a different number of steps round, 1 for the first tone, 2 for the next and so on, so tones with the same ring do not swell on the same steps. The list of tones shows each one\'s ring and its turn.</p></div>')
rep("The drawing is the ring in the shape as set, from silence at the thin line.","The drawing is one hit and the three steps after it, twice over, from silence at the thin line.")
rep("for(const[id,R,tones]of[['eu',()=>EU,1],['be',()=>BE,0]])","for(const[id,R,tones]of[['be',()=>BE,0]])")
rep("{let t0=0;const go=(tones,fin)=>{if(tones){const now=performance.now();if(fin||now-t0>140){t0=now;euApply()}}paintCtl();touch()};","{const go=()=>{paintCtl();touch()};")
# the list of tones says each one's ring
rep("+' Hz  '+AMTXT[w.i]+(w.i?', turn '+d.tu:'')+(w.neg?', opposite phase':''))}","+' Hz  '+(w.i?euKeyOf(d).replace('/',' of ')+', turn '+d.tu+', at '+AMR[w.i][2]+' a beat':'steady')+(w.neg?', half a step late':''))}")
rep("eu:()=>EU,be:()=>BE,","eu:d=>euOf(d),be:()=>BE,ratOf,")

stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-8))).strftime('%-d %b, %H:%M')
m=re.search(r'This copy was built [^<]*?\.</p>',s); assert m
s=s.replace(m.group(0),'This copy was built '+stamp+'.</p>')
os.makedirs(P+'drift-euclid-yoked',exist_ok=True)
open(P+'drift-euclid-yoked/index.html','w',encoding='utf-8').write(s)
print('built',len(s))
