# Drift monotonous: Drift bliss strike with the breaks, the three rings and the scenes taken off the front, and in their place one figure for a kick, a snare, a hat and a bass,
# played as it stands by a drummer who listens to the tones, the guitars and the player's touches. An echo for the stab and the guitars.
import re,os
s=open('/home/claude/drift-bliss-strike/index.html',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)

# ---------------- the engine ----------------
i=s.index('/* The three rings of Drift bliss strike'); tail="SR[i]=Math.tanh(SR[i]*1.1)/1.1}\n  }\n}"; j=s.index(tail,i)+len(tail)
assert s[i:j].count('class Rings{')==1
s=s[:i]+open('/home/claude/scripts/mono.js',encoding='utf-8').read().rstrip()+s[j:]

# ---------------- names, and nothing brought over from other pages ----------------
m=re.search(r'<meta name="claude:search" content="[^"]*">',s); assert m
s=s.replace(m.group(0),'<meta name="claude:search" content="Drift monotonous: a phone sound instrument. Drone tones in small-number ratios on a touch square, two simulated guitars with an echo, and one drum figure, a kick, a skin, wood, a snap, a shaker and a bass in rows of their own lengths, that plays until it is changed, by a drummer who listens.">')
s=s.replace('Drift bliss strike','Drift monotonous').replace('drift-bliss-strike','drift-monotonous')
rep("const KEY='driftblissstrike.v1'","const KEY='driftmonotonous.v1'")
for k in ['driftbliss.v1','driftcanon.v1','driftscrew.v1']:
    assert s.count("localStorage.getItem('%s')"%k)==1,k; s=s.replace("localStorage.getItem('%s')"%k,"null")
rep("const src=s&&Array.isArray(s.dots)?s.dots.slice(0,MAXD+MAXB):[{c:4,r:3},{c:8,r:2},{c:4,r:1,k:1},{c:0,r:2,k:1}];\n  for(const o of src)if(o&&room(o.k?1:0))dots.push(mkDot(o.c,o.r,o.vol,o.k,o.sg));",
    "pOn=false;putK=0;plRoam=0;gSet=0;if(figOld){FIG=figUp(figOld,SEV[sEvery]);figOld=null}   /* this page has no loop, no breaks and no scenes */\n  const src=s&&Array.isArray(s.dots)?s.dots.slice(0,MAXD+MAXB):[{c:4,r:3},{c:8,r:2},{c:6,r:0}];\n  for(const o of src)if(o&&!o.k&&room(0))dots.push(mkDot(o.c,o.r,o.vol,0,0));")

# ---------------- the front: the figure in place of the loop, the rings and the scenes ----------------
rep('<div class="pm"><span class="put">','<div class="pm" id="putrow"><span class="put">')
rep('<div class="pm" id="scrow">',
    '<canvas id="figc" tabindex="0" role="button" aria-label="The figure: the lanes of the drums, or of the band, each a cycle of its own length. Touch a step to change it. Touch a lane\'s name to strike its sound."></canvas>\n'
    '<div class="pm" id="figrow"><span class="chips" id="figviewc" role="group" aria-label="Which lanes show"></span><span class="cbtn"><button type="button" id="fig-new">New</button><button type="button" id="fig-back">Back</button></span><span class="chips" id="figfourc" role="group" aria-label="The kick on every beat"></span><span class="dim" id="fig-t"></span></div>\n'
    '<div class="pm" id="scrow">')
rep("#scrow{margin-top:6px}",
    "#scrow{margin-top:6px}\n"
    "#strip,#r3c,#scrow,#b-pads,#b-rings,#putrow,#loopline,label[for=p-lvl],#p-lvl,#p-lvl-o{display:none!important}\n"
    "#figc{display:block;width:100%;height:180px;height:max(180px,min(256px,calc(100dvh - 522px)));margin-top:6px;border:1px solid var(--ink);touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}\n"
    "#figrow{margin-top:6px}#fig-t{text-align:right;font-family:var(--mono,monospace);font-size:12px;line-height:1.2}\n"
    "#pad{height:min(calc(100vw - 32px),448px,max(210px,calc(100vh - 384px)))!important;height:min(calc(100vw - 32px),448px,max(210px,calc(100dvh - 384px)))!important}\n#figrow .cbtn button{padding:4px 5px}#figrow .chips button{min-height:34px;padding:4px 5px}#fig-t{min-width:0;white-space:pre;overflow:hidden;font-size:11px}#figrow .cbtn{gap:5px}#figrow{gap:5px}")

# ---------------- windows ----------------
rep('  <label for="k-lvl">Kick</label><input id="k-lvl" type="range" min="0" max="1000" step="1"><output id="k-lvl-o" for="k-lvl"></output>\n',
    '  <label for="k-lvl">Kick</label><input id="k-lvl" type="range" min="0" max="1000" step="1"><output id="k-lvl-o" for="k-lvl"></output>\n'
    '  <label for="d-lvl">Drums</label><input id="d-lvl" type="range" min="0" max="1000" step="1"><output id="d-lvl-o" for="d-lvl"></output>\n')
rep('  <label for="s-lvl">Stab</label><input id="s-lvl" type="range" min="0" max="1000" step="1"><output id="s-lvl-o" for="s-lvl"></output>\n',
    '  <label for="s-lvl">Stab</label><input id="s-lvl" type="range" min="0" max="1000" step="1"><output id="s-lvl-o" for="s-lvl"></output>\n'
    '  <label for="e-lvl">Echo</label><input id="e-lvl" type="range" min="0" max="1000" step="1"><output id="e-lvl-o" for="e-lvl"></output>\n')
rep("Knock is short, round and dry, and follows its ring, which the Rings window sets.</p>","Knock is short, round and dry, and plays the kick row of the figure, or every beat.</p>\n  <div class=\"brow\"><span id=\"kfour-l\">Knock plays</span><div class=\"chips\" id=\"kfourc\" role=\"group\" aria-labelledby=\"kfour-l\"></div></div><p class=\"dim hint\">Four on the floor puts the Knock on every beat, all four alike. The figure's own kick row is kept underneath and comes back when you switch to The figure. Floor, under the figure, is the same switch. Touch a step in the kick's lane while it is on and the four become the figure's own kick row, with your change in it.</p>")
rep('\n</section>\n<section class="win" id="w-tones"',
    '\n<p class="sub">The figure</p>\n'
    '<p class="dim hint">One figure, shown under the square, in two rings. The drums: a kick, a skin, a block of wood, a snap and a shaker. The band: the stab, the guitars\' picks (Fuzz) and the bass. Drums and Band, under the figure, choose which ring\'s lanes show; both go on playing. Four steps to a kick. Every row is a cycle of its own length and goes round by itself, so rows of different lengths slide against each other, and the line beside the buttons says how many bars pass before the whole of it comes round. Each row is cut into groups of two and three steps, shaded in turn; a row all in twos is a straight bar and is shaded a beat at a time, beats two and four. It plays as it stands, with no fills, until you change it. New makes another set of the lanes that are showing and leaves the other ring alone; for the band it writes the bass to go with the kick as it stands, and gives the guitars one to three picks. Back returns to the figure before. Touch a step to change it: nothing, a hit, an accent, a ghost. Every step is a column standing on the floor of its lane: a stub where there is nothing, a short column for a ghost, a taller one for a hit, the whole height of the lane for an accent. The bass row is taller, and a note\'s column is taller the higher it sounds. Touch an empty step to put a note there, touch a note to take it away, and slide up or down on a step to change its pitch; you hear it as you slide. Its notes are its lowest note, which is your lowest tone brought down to between 55 and 110 Hz, then every pitch the columns hold in the octave above that, then the octave. Touch a row\'s name to hear its sound.</p>\n'
    '<div class="brow"><span id="m-steps-l">New figures</span><div class="chips" id="m-stepsc" role="group" aria-labelledby="m-steps-l"></div></div>\n'
    '<p class="dim hint">Backbeat, the default, is a bar of sixteen steps drawn from the usual odds of a drum kit. The snap is on two and four. The kick is on one and in one to three other places, most often three, the half-beat after three and the half-beat after two. The shaker plays eighths, sixteenths, the offbeats or the beats. The skin and the wood are extras and are often left out. Sometimes a second bar follows with one thing changed. The other four are the figures as they were.</p>\n'
    '<div class="mix" role="group" aria-label="How far a backbeat strays">\n'
    '  <label for="m-stray">Stray</label><input id="m-stray" type="range" min="0" max="1000" step="1"><output id="m-stray-o" for="m-stray"></output>\n'
    '</div>\n'
    '<p class="dim hint">Stray is how far New keeps to those odds when it makes a backbeat. At nothing it takes the likeliest thing every time, which is the plainest beat there is. In the middle it draws from the odds as they stand, so each beat is a likely one and no two are quite alike. Further up the odds flatten, extras and second bars come more often, and hits land in unlikely places as readily as likely ones. The odds are a rough estimate of common practice, not counted from records.</p>\n'
    '<p class="dim hint">One bar: every row sixteen steps, so each bar is the same. Two bars: the second bar is the first with two or three things changed. Uneven: the kick, the snap and the bass keep to the bar, and the skin, the wood, the shaker, the stab and the guitars each get a length of their own, so no two bars are alike for a long while though no row ever changes. Mixed is two bars or uneven, by chance.</p>\n'
    '<div class="mix" role="group" aria-label="The drummer">\n'
    '  <label for="m-listen">Listen</label><input id="m-listen" type="range" min="0" max="1000" step="1"><output id="m-listen-o" for="m-listen"></output>\n'
    '  <label for="m-swing">Swing</label><input id="m-swing" type="range" min="500" max="750" step="5"><output id="m-swing-o" for="m-swing"></output>\n'
    '  <label for="m-grit">Grit</label><input id="m-grit" type="range" min="0" max="1000" step="1"><output id="m-grit-o" for="m-grit"></output>\n'
    '</div>\n'
    '<p class="dim hint">Listen is how much the drummer hears the rest. At nothing it is a sequencer. Turned up, the steps still never change, but the shaker is played harder when the tones swell, when the guitars are up and just after you touch the square, and softer when things thin out; the ghost notes come and go the same way, and the rest lean a little. A touch on the square is answered with a stronger first step of the kick\'s next cycle. The drums are Drift ring\'s: the skin is tuned to your lowest tone and the wood to your highest. Grit puts the drums and the bass through an old sampler\'s coarser clock.</p>\n'
    '<p class="sub">Bass</p>\n'
    '<div class="brow"><span id="m-boct-l">Bass</span><div class="chips" id="m-boctc" role="group" aria-labelledby="m-boct-l"></div></div>\n'
    '<p class="dim hint">As it is, the bass\'s lowest note is your lowest tone brought down to between 55 and 110 Hz. Octave down puts the whole line an octave lower, its lowest note between 27.5 and 55 Hz: felt more than heard, and a phone\'s own speaker will give only its overtones, so it wants headphones or real speakers. Octave up puts it an octave higher.</p>\n'
    '<p class="sub">Stab and echo</p>\n'
    '<div class="brow" id="m-sevrow" hidden><span id="m-sev-l">Stab on</span><div class="chips" id="m-sevc" role="group" aria-labelledby="m-sev-l"></div></div>\n'
    '<div class="mix" role="group" aria-label="The stab">\n'
    '  <label for="m-soct">Register</label><input id="m-soct" type="range" min="0" max="3" step="1"><output id="m-soct-o" for="m-soct"></output>\n'
    '  <label for="m-slen">Length</label><input id="m-slen" type="range" min="0" max="1000" step="1"><output id="m-slen-o" for="m-slen"></output>\n'
    '</div>\n'
    '<div class="brow"><span id="m-et-l">Echo, steps later</span><div class="chips" id="m-etc" role="group" aria-labelledby="m-et-l"></div></div>\n'
    '<p class="dim hint">The stab is your tones struck as one bell-like chord, on the steps of its row in the figure. The echo repeats the stab and the guitars a set number of steps later, each repeat duller and quieter; its level is in the Levels window.</p>\n'
    '</section>\n<section class="win" id="w-tones"')

# ---------------- the figure: state, the roll, the ear ----------------
rep("function rngP(){",
r"""/* ---------- the figure ----------
   Six rows: kick, skin, wood, snap, shaker, bass. Each is a cycle of steps of its own length, four steps to a kick, and goes round by itself. 0 is nothing, 1 a ghost, 2 a hit, 3 an accent;
   in the bass row 0 is nothing and 1, 2, 3 are the lowest tone on the square and the next two up. Each row is cut into groups of two and three steps (p). It is played as it stands until it is changed: there are no fills. */
const FROWS=['Kick','Skin','Wood','Snap','Shaker','Stab','Fuzz','Bass'];
const BASS0=[1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,5,0,0,0];   /* the first bass line: the low note every half bar, and once in two bars a step up to the fifth and back */
const FIG0={r:[[3,0,0,0,0,0,0,0,2,0,2,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0],[0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0],[0,0,0,0,3,0,0,0,0,0,0,0,3,0,0,0],[2,0,2,0,2,0,2,0,2,0,2,0,2,0,2,0],[3,0,0,0,2,0,0,0,2,0,0,0,2,0,0,0],[0,0,2,0,0,0,2,0,0,0,2,0,0,0,2,0],BASS0.slice()],p:[[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2],[2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]]};
const BOCT=[.5,1,2];let bOct=1;   /* the bass an octave down, as it is, or an octave up */
let FIG=JSON.parse(JSON.stringify(FIG0)),FIGH=[],figEdited=false,figView=0,dLvl=.55,mGrit=.3,mListen=.5,sEvery=1,eLvl=.5,eTime=1,figKind=0,kFour=0,mStray=.5,touchAt=-1e9,earN=0,echoIn=null,echoD=null,echoOut=null;
const SEV=[0,1,2,4],ETIMES=[2,3,4,6];
/* four on the floor: the kick on every beat, all four alike. While it is on, this row plays and shows in place of the figure's own kick row, which is kept underneath */
const K4=[3,0,0,0,3,0,0,0,3,0,0,0,3,0,0,0],K4P=[2,2,2,2,2,2,2,2],kRow=()=>kFour?K4:FIG.r[0],kPart=()=>kFour?K4P:FIG.p[0];
let figOld=null;const figRows=(F,N)=>!!F&&Array.isArray(F.r)&&F.r.length===N&&Array.isArray(F.p)&&F.p.length===N&&F.r.every((a,q)=>Array.isArray(a)&&a.length>=2&&a.length<=64&&a.every(x=>Number.isInteger(x)&&x>=0&&x<=(q===N-1?9:3))&&Array.isArray(F.p[q])&&F.p[q].every(x=>x===2||x===3)&&F.p[q].reduce((u,x)=>u+x,0)===a.length),figOk=F=>figRows(F,8),figTwos=n=>{const p=[];let l=n;while(l>0){const c=l===3?3:2;p.push(c);l-=c}return p};
/* a figure kept by the page as it first was, six rows with the stab on a count of cycles and the guitars on a ring of their own: the stab and the guitars are given rows that play what they played */
function figUp(F,sv){const st=sv>0?new Array(16*sv).fill(0):[0,0];if(sv>0)st[0]=3;const fr=new Array(gN).fill(0);for(let j=0;j<Math.min(gK,gN);j++)fr[(Math.floor(j*gN/gK)+gRot)%gN]=j?2:3;
  return{r:[F.r[0],F.r[1],F.r[2],F.r[3],F.r[4],st,fr,F.r[5]],p:[F.p[0],F.p[1],F.p[2],F.p[3],F.p[4],figTwos(st.length),figTwos(fr.length),F.p[5]]}}
const foldTo=(f,lo)=>{if(!(f>0))return lo;while(f<lo)f*=2;while(f>=2*lo)f/=2;return f},gcd=(a,b)=>b?gcd(b,a%b):a,figSpan=()=>FIG.r.reduce((l,a,q)=>{const n=!q&&kFour?4:a.length;return l/gcd(l,n)*n},1);
/* a length cut into twos and threes, and where its groups start */
const figCut=n=>{const p=[];let left=n;while(left>0){let c=left<=4?(left===3?3:2):(Math.random()<.55?3:2);if(left-c===1)c=c===3?2:3;p.push(c);left-=c}return p},figStarts=p=>{const s=[];let a=0;for(const c of p){s.push(a);a+=c}return s};
/* one bar for all six rows on one cut. The kick takes the first step and some of the other group starts. The snap takes a group start the kick left free, the skin answers on what is left,
   the wood ticks on steps that start no group, the shaker goes one of three ways, and the bass goes with the kick, one of its notes perhaps a higher tone */
function figBar(){const R=Math.random,n=16,parts=figCut(n),st=figStarts(parts),rest=st.slice(1),z=()=>new Array(n).fill(0),k=z(),t=z(),w=z(),c=z(),h=z(),b=z(),cnt=r=>r.filter(x=>x).length,pick=l=>l[Math.floor(R()*l.length)];
  k[0]=3;for(const x of rest)if(R()<.4)k[x]=2;if(cnt(k)<2)k[pick(rest)]=2;for(const x of rest.slice().reverse()){if(cnt(k)<=4)break;k[x]=0}
  let free=rest.filter(x=>!k[x]);{const x=free.length?pick(free):pick(rest);c[x]=3;k[x]=0;free=free.filter(y=>y!==x);if(free.length&&R()<.35){const y=pick(free);c[y]=2;free=free.filter(q=>q!==y)}}
  for(const x of free)if(R()<.6)t[x]=cnt(t)?2:3;
  for(let i=1;i<n;i++)if(!st.includes(i)&&cnt(w)<4&&R()<.22)w[i]=R()<.6?1:2;
  const hm=Math.floor(R()*3);for(let i=0;i<n;i++){const g=st.includes(i);h[i]=hm===0?(i%2?0:g?3:2):hm===1?(g?3:1):(g?2:0)}
  if(hm===2)for(const x of st)if(x+1<n&&!st.includes(x+1)&&R()<.5)h[x+1]=1;
  const ks=[];for(let i=0;i<n;i++)if(k[i])ks.push(i);for(const x of ks)b[x]=1;if(ks.length>1&&R()<.6)b[ks[1+Math.floor(R()*(ks.length-1))]]=2+Math.floor(R()*2);
  return{r:[k,t,w,c,h,b],p:[0,1,2,3,4,5].map(()=>parts.slice())}}
/* a second bar: the first with two or three things changed. A hit goes a step or two along, or is left out, or one is added. The first step of the kick and the shaker are left alone */
function figVary(A){const B=A.map(a=>a.slice()),R=Math.random,n=2+Math.floor(R()*2);
  for(let o=0;o<n;o++){const q=[1,2,3,0,5][Math.floor(R()*5)],row=B[q],on=[],off=[];for(let i=1;i<row.length;i++)(row[i]?on:off).push(i);const m=R();
    if(m<.45&&on.length&&off.length){const i=on[Math.floor(R()*on.length)],nr=off.filter(j=>Math.abs(j-i)<=2),l=nr.length?nr:off,j=l[Math.floor(R()*l.length)];row[j]=row[i];row[i]=0}
    else if(m<.7&&on.length>1)row[on[Math.floor(R()*on.length)]]=0;
    else if(off.length)row[off[Math.floor(R()*off.length)]]=q===5?1:q===0?2:R()<.5?1:2}
  return B}
/* a row of a length of its own */
function figRow(n,kind){const R=Math.random,parts=figCut(n),st=figStarts(parts),a=new Array(n).fill(0);
  if(kind===1){for(const x of st)if(R()<.45)a[x]=2;if(!a.some(x=>x))a[st[Math.floor(R()*st.length)]]=2;a[a.findIndex(x=>x)]=3;for(let i=0;i<n;i++)if(!a[i]&&!st.includes(i)&&R()<.1)a[i]=1}
  else if(kind===2){for(let i=0;i<n;i++)if(R()<.27)a[i]=R()<.55?1:2;if(!a.some(x=>x))a[Math.floor(R()*n)]=2}
  else{const hm=Math.floor(R()*3);let g0=0;for(let i=0;i<n;i++){const g=st.includes(i);if(g)g0=i;a[i]=hm===0?(g?3:(i-g0)%2?0:2):hm===1?(g?3:1):(g?2:R()<.4?1:0)}}
  return[a,parts]}
function figRoll(kind){const R=Math.random,pick=l=>l[Math.floor(R()*l.length)],A=figBar();if(kind===0)kind=R()<.4?2:3;if(kind===1)return A;
  let r=A.r,p=A.p;if(kind===2||R()<.3){const B=figVary(A.r);r=r.map((a,q)=>q===4?a.concat(a):a.concat(B[q]));p=p.map(x=>x.concat(x))}
  if(kind===3){const sk=figRow(pick([12,20,24,10]),1),wd=figRow(pick([10,14,18,12,6]),2),sh=figRow(pick([6,10,12,14]),4);r[1]=sk[0];p[1]=sk[1];r[2]=wd[0];p[2]=wd[1];r[4]=sh[0];p[4]=sh[1]}
  return{r,p}}
/* ---- a backbeat drawn from the usual odds of a drum kit ----
   Stray says how far a draw keeps to the odds. T is the exponent: every weight is raised to 1/T before the draw, so near nothing the likeliest thing is taken every time,
   at 1 the odds are used as they stand, and above 1 they flatten. The odds are a rough estimate of common practice, not counted from records */
const strayT=()=>mStray<.5?.01+1.98*mStray:1+4*(mStray-.5);
function drawW(ws,T){const e=ws.map(w=>w>0?Math.pow(w,1/T):0);let t=0;for(const x of e)t+=x;if(!(t>0))return Math.max(0,ws.findIndex(w=>w>0));let u=Math.random()*t;for(let i=0;i<e.length;i++){u-=e[i];if(u<0)return i}return e.length-1}
/* how likely each of the sixteen steps is: a kick after the one on the first step (never on two or four, which are the snap's), a ghost of the snap, the skin, the wood */
const KW=[0,.02,.06,.12,0,.02,.28,.15,.55,.03,.40,.12,0,.03,.15,.06],GW=[0,0,0,.05,0,0,.1,.3,0,.3,.15,.05,0,.05,.1,.25],TW=[0,0,0,.2,0,0,.3,.3,0,.1,.4,.4,0,.5,.8,.6],WW=[0,.15,.3,.5,0,.2,.6,.4,0,.25,.6,.4,0,.4,.3,.3];
function figStraight(){const R=Math.random,T=strayT(),z=()=>new Array(16).fill(0),k=z(),t=z(),w=z(),c=z(),h=z(),some=(row,ws,n,val)=>{const l=ws.slice();for(let m=0;m<n;m++){const i=drawW(l,T);if(!(l[i]>0))break;l[i]=0;row[i]=val(m)}};
  /* the kick: the first step, then one, two or three more */
  k[0]=3;some(k,KW,drawW([0,.45,.4,.15],T),()=>2);
  /* the snap: two and four, and at most one ghost */
  c[4]=3;c[12]=3;if(R()<.5*mStray)some(c,GW,1,()=>1);
  /* the shaker: eighths, sixteenths, the offbeats, or the beats. With the kick on every beat the offbeats are likeliest */
  const hm=drawW(kFour?[.35,.18,.45,.02]:[.6,.2,.13,.07],T);
  if(hm===0){const v=drawW([.5,.25,.25],T);for(let i=0;i<16;i+=2)h[i]=v===2&&i%4===0?3:2;if(v===1)h[14]=3}
  else if(hm===1){for(let i=0;i<16;i++)h[i]=i%2?1:2}
  else if(hm===2){const v=R()<.6?3:2;for(let i=2;i<16;i+=4)h[i]=v}
  else for(let i=0;i<16;i+=4)h[i]=2;
  /* the skin and the wood are extras, more often there the further it strays: a skin or two late in the bar, one to three ticks of wood off the beat */
  if(R()<.75*mStray)some(t,TW,drawW([0,.65,.35],T),()=>R()<.3?1:2);
  if(R()<.75*mStray)some(w,WW,drawW([0,.4,.4,.2],T),()=>R()<.5?1:2);
  let r=[k,t,w,c,h];
  /* sometimes a second bar: the first with one thing changed, a kick more or a kick fewer or the shaker leant on before the turn */
  if(R()<.7*mStray){const B=r.map(a=>a.slice()),ex=[];for(let i=1;i<16;i++)if(B[0][i])ex.push(i);let v=drawW([.5,.25,.25],T);if(v===1&&ex.length<2)v=0;if(v===2&&!B[4][14])v=0;
    if(v===0){const l=KW.map((x,i)=>B[0][i]?0:x),i=drawW(l,T);if(l[i]>0)B[0][i]=2}else if(v===1)B[0][ex[Math.floor(R()*ex.length)]]=0;else B[4][14]=3;
    r=r.map((a,q)=>a.concat(B[q]))}
  return{r,p:r.map(a=>new Array(a.length/2).fill(2))}}
/* the bass's notes, low to high: its lowest note, which is the lowest tone on the square (the base, with none) brought down by whole octaves until it lies between 55 and 110 Hz;
   every other pitch the columns hold, brought into the octave above it; and that octave. Eight and the octave at most */
function bassNotes(){const ts=dots.filter(d=>!d.k).map(fOf),r0=ts.length?Math.min(...ts):base;let rf=r0;while(rf>=110)rf/=2;while(rf<55)rf*=2;rf*=BOCT[bOct];const rs=[1];
  for(let c=0;c<NC;c++){let r=Math.pow(2,((Math.log2(base*valOf(c)/r0)%1)+1)%1);if(r>1.985)r=1;if(!rs.some(x=>Math.abs(Math.log2(x/r))<.012))rs.push(r)}
  rs.sort((a,b)=>a-b);const out=rs.slice(0,8);out.push(2);return out.map(r=>+(rf*r).toFixed(2))}
/* the band: a stab, the guitars' picks and a bass. The bass is a line of a few notes: its lowest note on the first step and on most of the kick's steps, and two or three other notes, the fifth and the octave among them, on the rest, on steps the kick leaves free and on the step before a kick. The stab is sparse, one to three strikes in a cycle of its own. The guitars pick little: one to three times in a cycle, on the starts of their own twos and threes */
function figBand(kind){const R=Math.random,pick=l=>l[Math.floor(R()*l.length)],conv=kind<0;if(conv)kind=FIG.r[4].length>16?2:1;if(kind===0)kind=R()<.4?2:3;
  const k=kFour&&FIG.r[4].length>16?K4.concat(K4):kRow(),n=k.length,pk=kFour?new Array(n/2).fill(2):kPart(),b=new Array(n).fill(0),ks=[],bn=bassNotes(),N=bn.length,near=r=>{let bi=1,bd=9;for(let i=1;i<N;i++){const d=Math.abs(Math.log2(bn[i]/bn[0]/r));if(d<bd){bd=d;bi=i}}return bi+1};
  const pal=[near(1.5),N];{const o=2+Math.floor(R()*(N-1));if(!pal.includes(o))pal.push(o)}const other=()=>pal[Math.floor(R()*R()*pal.length)];
  for(let i=0;i<n;i++)if(k[i])ks.push(i);
  /* under four on the floor the bass is as often on the offbeats, between the kicks, as with them */
  if(kFour&&R()<.5){for(let i=2;i<n;i+=4)b[i]=i>2&&R()<.3?other():1}
  else{for(const i of ks)b[i]=i&&R()<.35?other():1;
    for(const x of figStarts(pk))if(!b[x]&&R()<(conv?.12:.45))b[x]=R()<.5?1:other();for(const x of ks){const y=(x-1+n)%n;if(!b[y]&&R()<(conv?.2:.3))b[y]=other()}}
  if(!b.some(v=>v>1)){const on=[];for(let i=1;i<n;i++)if(b[i])on.push(i);if(on.length)b[on[on.length-1]]=pal[0];else b[Math.floor(n/2)]=pal[0]}
  if(conv){/* a backbeat's band is drawn from odds as its drums are, and Stray flattens them. The stab: every beat (four on the floor) far the likeliest, then one and three, the one alone, two and four, the offbeats, three-three-two.
       The guitars: the offbeats (the skank) far the likeliest, then two and four, the offbeats after two and four alone, the skank without its first, the skank doubled, the one alone */
    const T=strayT(),bars=n>16?2:1,lay=(sets)=>{const a=new Array(16*bars).fill(0),q=sets[drawW(sets.map(x=>x[0]),T)][1];for(let m=0;m<bars;m++)for(const[i,v]of q)a[16*m+i]=v;return a},
      s=lay([[.6,[[0,3],[4,2],[8,2],[12,2]]],[.14,[[0,3],[8,2]]],[.12,[[0,3]]],[.06,[[4,2],[12,2]]],[.04,[[2,2],[6,2],[10,2],[14,2]]],[.04,[[0,3],[6,2],[12,2]]]]),
      f=lay([[.6,[[2,2],[6,2],[10,2],[14,2]]],[.1,[[4,2],[12,2]]],[.1,[[6,2],[14,2]]],[.07,[[6,2],[10,2],[14,2]]],[.08,[[2,2],[3,1],[6,2],[7,1],[10,2],[11,1],[14,2],[15,1]]],[.05,[[0,3]]]]),tw=new Array(8*bars).fill(2);
    return{r:[s,f,b],p:[tw,tw.slice(),pk.slice()]}}
  const sn=kind===1?16:kind===2?32:pick([12,20,24,32,48]),sp=figCut(sn),ss=figStarts(sp),s=new Array(sn).fill(0);s[R()<.7?0:pick(ss)]=3;for(let i=kind===1?(R()<.4?1:0):1+Math.floor(R()*2);i>0;i--){const x=pick(ss);if(!s[x])s[x]=R()<.5?2:1}
  const fn=kind===1?16:kind===2?32:pick([10,12,14,20,24]),fp=figCut(fn),fs=figStarts(fp),f=new Array(fn).fill(0);{const first=R()<.7?0:pick(fs),rest=fs.filter(x=>x!==first);f[first]=3;for(let m=(R()<.55?1:0)+(R()<.2?1:0)+(fn>=32?1:0);m>0&&rest.length;m--)f[rest.splice(Math.floor(R()*rest.length),1)[0]]=R()<.3?1:2}
  return{r:[s,f,b],p:[sp,fp,pk.slice()]}}
function figKeep(){FIGH.push(JSON.stringify(FIG));if(FIGH.length>12)FIGH.shift()}
function figNew(){figKeep();const A=figKind?figRoll(figKind-1):figStraight();for(let q=0;q<5;q++){FIG.r[q]=A.r[q];FIG.p[q]=A.p[q]}figEdited=false;rngKey='';paintOut();touch()}
function figNewB(){figKeep();const B=figBand(figKind-1);for(let q=0;q<3;q++){FIG.r[5+q]=B.r[q];FIG.p[5+q]=B.p[q]}figEdited=false;rngKey='';paintOut();touch()}
function figBack(){while(FIGH.length){let F=null;try{F=JSON.parse(FIGH.pop())}catch(e){}if(figOk(F)){FIG=F;break}}figEdited=false;rngKey='';paintOut();touch()}
/* what the drummer hears, from 0 to 1: how full the tones are at this instant, each one's swell counted, how much guitar there is, and whether the square was touched in the last few seconds */
function earNow(){let t=0;for(const d of dots)if(!d.k)t+=(d.env==null?1:d.env)*Math.pow(d.vol/.75,2);
  const tone=Math.min(1,tonesLvl/.7)*Math.min(1,t/3),gtr=fz?Math.min(1,gLvl/.5*(.25+.6*gGain)):0,act=Math.exp(-(performance.now()-touchAt)/4000);return clamp(.55*tone+.3*gtr+.35*act,0,1)}
/* the echo follows the tempo: so many steps, four steps to a kick */
function echoTick(){if(!echoD||!ctx)return;const kps=fbCur*hpNow();if(kps>0){const t=clamp(ETIMES[eTime]/(4*kps),.03,1.9);if(Math.abs(t-echoD.delayTime.value)>2e-4)echoD.delayTime.setTargetAtTime(t,ctx.currentTime,.05)}echoOut.gain.setTargetAtTime(1.4*eLvl*eLvl,ctx.currentTime,.05)}
const fcv=$('figc'),FX0=48,FTOP=2,FBMIN=10;
/* where row q lies. Only one ring shows at a time, so each lane is tall enough for a thumb: the five drums, or the stab, the guitars and the bass, the bass with one and six tenths of a lane so its line has room to rise and fall. A row that is not showing has no place */
const figGeo=(H,q)=>{const T=H-FTOP-2;if(figView){if(q<5)return null;const u=T/3.6;return[FTOP+u*(q-5),q===7?1.6*u:u]}if(q>4)return null;const u=T/5;return[FTOP+u*q,u]};
function figDraw(run){const cv=fcv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,span=W-FX0-4,on=[kOn&&kLvl>0&&kKind===1,dLvl>0,dLvl>0,dLvl>0,dLvl>0,sLvl>0,fz&&gLvl>0&&gFeed!==1&&PICKS[gMode][1]>0,bLvl>0],NB=bassNotes().length;
  c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  const live=!!run&&playing&&ctx,st=live?Math.floor(beatPos(ctx.currentTime)*hpNow()*4):-1;
  FIG.r.forEach((rw,q)=>{const g=figGeo(H,q);if(!g)return;const row=q?rw:kRow(),n=row.length,cw=span/n,y0=g[0],rh=g[1],y=y0+rh/2,cur=live?((st%n)+n)%n:-1;
    /* the row's twos and threes, every other group shaded */
    const pp=q?FIG.p[q]:kPart();if(n%4===0&&pp.every(x=>x===2)){/* a row all in twos is a straight bar: beats two and four are shaded */c.globalAlpha=.07;c.fillStyle=C.ink;for(let i=4;i<n;i+=8)c.fillRect(FX0+i*cw,y0,4*cw,rh);c.globalAlpha=1}
    else{let a=0;pp.forEach((gp,i)=>{if(i%2){c.globalAlpha=.07;c.fillStyle=C.ink;c.fillRect(FX0+a*cw,y0,gp*cw,rh);c.globalAlpha=1}a+=gp})}
    if(cur>=0){c.globalAlpha=.18;c.fillStyle=C.free;c.fillRect(FX0+cur*cw,y0,cw,rh);c.globalAlpha=1}
    if(q&&q!==5){c.strokeStyle=C.rule;c.lineWidth=1;const yy=Math.round(y0)+.5;c.beginPath();c.moveTo(0,yy);c.lineTo(W,yy);c.stroke()}
    c.globalAlpha=on[q]?1:.35;c.fillStyle=C.ink;c.textAlign='left';c.textBaseline='middle';c.font='11px '+C.mono;if(!q&&kFour){c.fillText('Kick',4,y-6);c.fillText('floor',4,y+7)}else c.fillText(FROWS[q],4,y);
    /* every step is a column standing on the lane's floor: a stub where there is nothing, a third of the lane for a ghost, two thirds for a hit, the whole lane for an accent; a bass note's column is taller the higher the note */
    const gap=Math.max(1.5,Math.min(6,cw*.18)),bw=cw-gap,fl=y0+rh-2,top=rh-5;
    for(let i=0;i<n;i++){const v=row[i],x=FX0+i*cw+gap/2;
      if(!v){c.fillStyle=C.dim;c.fillRect(x,fl-2,bw,2);continue}
      c.fillStyle=i===cur?C.free:C.ink;
      const hh=q===7?FBMIN+(Math.min(v,NB)-1)/Math.max(1,NB-1)*(top-FBMIN):top*[0,.34,.67,1][v];c.fillRect(x,fl-hh,bw,hh)}
    c.globalAlpha=1});
  c.globalAlpha=1}
let bassLast=1;
/* a touch on a lane opens its row in the editor, at the bar that was touched; a touch on a lane's name strikes its sound */
fcv.addEventListener('pointerdown',ev=>{ev.preventDefault();const r=fcv.getBoundingClientRect(),x=ev.clientX-r.left,y=ev.clientY-r.top;let q=figView?7:4;for(let k=figView?5:0;k<(figView?8:5);k++){const g=figGeo(r.height,k);if(y<g[0]+g[1]){q=k;break}}
  if(x<FX0){if(rngPost&&q!==6)rngPost({tap:q<5?q:q===5?6:5});return}
  const n=(q?FIG.r[q]:kRow()).length;edOpen(q,clamp(Math.floor((x-FX0)/((r.width-FX0-4)/n)),0,n-1))});
/* ---- the editor: one row, opened up as pads ----
   A line is a beat, four steps, numbered down the side; a page is a bar. A touch on a pad puts a hit there, or takes away the one that is there. A slide up or down on a pad sets how strong
   (nothing, a ghost, a hit, an accent; the kick has no ghost) or, in the bass, how high. Every touch or slide is one entry for Back.
   The small letters in a pad are the other rows that fall on that step, for the rows whose cycle goes into this one a whole number of times, so that the letters stay true every time round */
let edQ=3,edPage=0,edDrag=null;const edLast=[2,2,2,2,2,3,2],ecv=$('edc'),EDX0=24,EDGAP=6,EDL=['K','Sk','W','Sn','Sh','St','Fz','B'];
const edRow=()=>edQ?FIG.r[edQ]:kRow(),edPart=()=>edQ?FIG.p[edQ]:kPart();
function edOpen(q,i){edQ=q;edPage=Math.floor(i/16);edDrag=null;setWin('edit');paintCtl();paintOut()}
/* the first change a touch makes keeps the figure for Back; in the kick's row with Floor on, the four first become the figure's own row */
function edSet(d,v){if(!d.did){d.did=true;figKeep();figEdited=true;if(!edQ&&kFour){FIG.r[0]=K4.slice();FIG.p[0]=K4P.slice();kFour=0;paintCtl()}}
  const row=FIG.r[edQ];if(d.i>=row.length||row[d.i]===v)return false;row[d.i]=v;rngKey='';return true}
/* which step a touch is on: the gaps between pads belong to the nearest pad */
const edAt=ev=>{const r=ecv.getBoundingClientRect(),pw=(r.width-EDX0-3*EDGAP)/4,ph=(r.height-3*EDGAP)/4,x=ev.clientX-r.left-EDX0,y=ev.clientY-r.top;if(x<-EDGAP/2)return-1;
  const c=clamp(Math.floor((x+EDGAP/2)/(pw+EDGAP)),0,3),l=clamp(Math.floor((y+EDGAP/2)/(ph+EDGAP)),0,3),i=edPage*16+l*4+c;return i<edRow().length?i:-1};
ecv.addEventListener('pointerdown',ev=>{ev.preventDefault();const i=edAt(ev);if(i<0)return;edDrag={i,y:ev.clientY,v0:edRow()[i],moved:false,did:false,id:ev.pointerId};try{ecv.setPointerCapture(ev.pointerId)}catch(e){}});
ecv.addEventListener('pointermove',ev=>{const d=edDrag;if(!d||d.id!==ev.pointerId)return;const dy=d.y-ev.clientY;if(!d.moved&&Math.abs(dy)<12)return;d.moved=true;
  let v;if(edQ===7)v=clamp(d.v0+Math.round(dy/14),0,bassNotes().length);else{const L=edQ?[0,1,2,3]:[0,2,3];v=L[clamp(Math.max(0,L.indexOf(d.v0))+Math.round(dy/18),0,L.length-1)]}
  if(edSet(d,v)&&edQ===7&&v&&rngPost)rngPost({tap:5,x:v-1})});
const edEnd=ev=>{const d=edDrag;if(!d||d.id!==ev.pointerId)return;edDrag=null;
  if(!d.moved){if(ev.type==='pointerup'){const v=d.v0?0:edQ===7?clamp(bassLast,1,bassNotes().length):edLast[edQ];
    /* a hit that is put down is heard there and then, unless the figure is playing, when it is heard as it comes round; a bass note is always heard */
    if(edSet(d,v)&&v&&rngPost&&edQ!==6&&(edQ===7||!playing))rngPost({tap:edQ<5?edQ:edQ===5?6:5,x:v-1})}}
  else{const v=FIG.r[edQ][d.i];if(v){if(edQ===7)bassLast=v;else edLast[edQ]=v}}
  rngKey='';paintOut();touch()};
ecv.addEventListener('pointerup',edEnd);ecv.addEventListener('pointercancel',edEnd);
$('ed-clear').addEventListener('click',()=>{figKeep();figEdited=true;if(!edQ&&kFour){FIG.r[0]=new Array(16).fill(0);FIG.p[0]=K4P.slice();kFour=0;paintCtl()}else FIG.r[edQ].fill(0);rngKey='';paintOut();touch()});
$('ed-back').addEventListener('click',figBack);
function edDraw(run){if(winOpen!=='edit')return;const cv=ecv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,pw=(W-EDX0-3*EDGAP)/4,ph=(H-3*EDGAP)/4,row=edRow(),n=row.length,pages=Math.ceil(n/16);if(edPage>=pages)edPage=pages-1;
  c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  const live=!!run&&playing&&ctx,st=live?Math.floor(beatPos(ctx.currentTime)*hpNow()*4):-1,cur=live?((st%n)+n)%n:-1,bn=bassNotes(),NB=bn.length;
  const part=edPart(),grp=[];part.forEach((g,k)=>{for(let j=0;j<g;j++)grp.push(k)});const straight=n%4===0&&part.every(x=>x===2);
  const others=[];for(const q of(edQ<5?[0,1,2,3,4]:[0,5,6,7])){if(q===edQ)continue;const o=q?FIG.r[q]:kRow();if(n%o.length===0)others.push([q,o])}
  c.textBaseline='middle';c.textAlign='left';
  for(let l=0;l<4;l++){const y=l*(ph+EDGAP),i0=edPage*16+l*4;if(i0>=n)break;
    c.fillStyle=C.dim;c.font='13px '+C.mono;c.fillText(String(l+1),5,y+ph/2);
    for(let k=0;k<4;k++){const i=i0+k;if(i>=n)break;const x=EDX0+k*(pw+EDGAP),v=row[i],on=i===cur,fr=!v?0:edQ===7?.34+.66*(Math.min(v,NB)-1)/Math.max(1,NB-1):[0,.34,.67,1][v],hh=fr*(ph-2);
      if(!straight&&grp[i]%2){c.globalAlpha=.07;c.fillStyle=C.ink;c.fillRect(x,y,pw,ph);c.globalAlpha=1}
      if(v){c.fillStyle=on?C.free:C.ink;c.fillRect(x+1,y+ph-1-hh,pw-2,hh)}
      c.lineWidth=on?3:1;c.strokeStyle=on?C.free:C.ink;c.strokeRect(x+(on?1.5:.5),y+(on?1.5:.5),pw-(on?3:1),ph-(on?3:1));
      let m='';for(const[q,o]of others)if(o[i%o.length])m+=(m?' ':'')+EDL[q];
      if(m){c.font='9px '+C.mono;c.fillStyle=fr>.75?(C.paper||'#fff'):C.dim;c.fillText(m,x+5,y+9)}
      if(v){c.font='11px '+C.mono;c.fillStyle=C.paper||'#fff';c.fillText(edQ===7?Math.round(bn[Math.min(v,NB)-1])+' Hz':['','ghost','hit','accent'][v],x+5,y+ph-9)}}}}
$('fig-new').addEventListener('click',()=>{if(figView)figNewB();else figNew()});$('fig-back').addEventListener('click',figBack);
function rngP(){""")
rep("function rngP(){const fs=dots.filter(d=>!d.k).map(fOf).sort((a,b)=>a-b).map(x=>+x.toFixed(1));","function rngP(){const fs=dots.filter(d=>!d.k).map(fOf).sort((a,b)=>a-b).map(x=>+x.toFixed(1)),lo0=fs.length?fs[0]:base,hi0=fs.length?fs[fs.length-1]:base;")
rep("oct:sOct,len:+sLenS().toFixed(3)}}","oct:sOct,len:+sLenS().toFixed(3),bs:bassNotes(),dlev:+(2.2*dLvl*dLvl).toFixed(3),lo:+foldTo(lo0,95).toFixed(1),hi:+foldTo(hi0,720).toFixed(1),grit:mGrit,listen:mListen,sev:SEV[sEvery]}}")
rep("const q=rngP(),key=JSON.stringify([q,R3]);if(key===rngKey)return;rngKey=key;rngPost({rings:R3,p:q});","const q=rngP(),fr=[kRow(),FIG.r[1],FIG.r[2],FIG.r[3],FIG.r[4],FIG.r[7],FIG.r[5]],key=JSON.stringify([q,fr]);if(key===rngKey)return;rngKey=key;rngPost({fig:fr,p:q});")
rep("strTick(!!run);rngTick();","strTick(!!run);rngTick();if(run&&rngPost&&(earN=(earN+1)%3)===0)rngPost({ear:+earNow().toFixed(3)});echoTick();")
rep("pad.addEventListener('pointerdown',ev=>{ev.preventDefault();","pad.addEventListener('pointerdown',ev=>{ev.preventDefault();touchAt=performance.now();if(rngPost&&playing)rngPost({nod:1});")
rep("drawStrip(run);rngDraw();requestAnimationFrame(draw);","drawStrip(run);rngDraw();figDraw(run);requestAnimationFrame(draw);")

# ---------------- the echo: the stab and the guitars, repeated so many steps later, each repeat duller and quieter ----------------
rep("{const xs=ctx.createGain();xs.gain.value=.5;stabBus.connect(xs);xs.connect(conv)}",
    "{const xs=ctx.createGain();xs.gain.value=.5;stabBus.connect(xs);xs.connect(conv)}\n"
    "  {echoIn=ctx.createGain();echoD=ctx.createDelay(2);echoD.delayTime.value=.4;echoOut=ctx.createGain();echoOut.gain.value=1.4*eLvl*eLvl;\n"
    "    const fbk=ctx.createGain(),lp=ctx.createBiquadFilter(),hp=ctx.createBiquadFilter(),xs=ctx.createGain();fbk.gain.value=.45;lp.type='lowpass';lp.frequency.value=2300;lp.Q.value=.5;hp.type='highpass';hp.frequency.value=170;hp.Q.value=.5;xs.gain.value=.3;\n"
    "    echoIn.connect(echoD);echoD.connect(lp);lp.connect(hp);hp.connect(fbk);fbk.connect(echoD);hp.connect(echoOut);echoOut.connect(master);echoOut.connect(xs);xs.connect(conv);stabBus.connect(echoIn)}")
rep("mix.connect(gBus);","mix.connect(gBus);{const gs=ctx.createGain();gs.gain.value=.5;gBus.connect(gs);gs.connect(echoIn)}")

# ---------------- controls, paint, keeping ----------------
rep("    chips('lstagc',['Together','Staggered'],x=>x,()=>lStag,i=>{lStag=i;texSend()}),",
    "    chips('m-sevc',['Off','Every cycle','2nd','4th'],x=>x,()=>sEvery,i=>{sEvery=i}),chips('figviewc',['Drums','Band'],x=>x,()=>figView,i=>{figView=i}),chips('m-boctc',['Octave down','As it is','Octave up'],x=>x,()=>bOct,i=>{bOct=i}),chips('m-etc',ETIMES,x=>String(x),()=>eTime,i=>{eTime=i}),chips('m-stepsc',['Backbeat','Mixed','One bar','Two bars','Uneven'],x=>x,()=>figKind,i=>{figKind=i}),chips('kfourc',['The figure','Four on the floor'],x=>x,()=>kFour,i=>{kFour=i;if(i){kKind=1;kOn=true;$('k-on').checked=true}rngKey='';paintOut()}),chips('figfourc',['Floor'],x=>x,()=>kFour?0:-1,()=>{kFour=kFour?0:1;if(kFour){kKind=1;kOn=true;$('k-on').checked=true}rngKey='';paintOut()}),\n"
    "    chips('lstagc',['Together','Staggered'],x=>x,()=>lStag,i=>{lStag=i;texSend()}),")
rep("pslide('lwow',x=>{lWow=x});",
    "pslide('lwow',x=>{lWow=x});\n"
    "  {const ms=(id,fn)=>$(id).addEventListener('input',ev=>{fn(+ev.target.value);paintOut();touch()});\n"
    "    ms('d-lvl',x=>{dLvl=x/1000});ms('e-lvl',x=>{eLvl=x/1000});ms('m-listen',x=>{mListen=x/1000});ms('m-swing',x=>{r3Swing=x/1000});ms('m-grit',x=>{mGrit=x/1000});ms('m-stray',x=>{mStray=x/1000});ms('m-soct',x=>{sOct=clamp(Math.round(x),0,3)});ms('m-slen',x=>{sLen=x/1000})}")
rep("$('lduck').value=Math.round(lDuck*1000);$('lhold').value=lHold}",
    "$('lduck').value=Math.round(lDuck*1000);$('lhold').value=lHold;\n"
    "    $('d-lvl').value=Math.round(dLvl*1000);$('e-lvl').value=Math.round(eLvl*1000);$('m-listen').value=Math.round(mListen*1000);$('m-swing').value=Math.round(r3Swing*1000);$('m-grit').value=Math.round(mGrit*1000);$('m-stray').value=Math.round(mStray*1000);$('m-soct').value=sOct;$('m-slen').value=Math.round(sLen*1000)}")
rep("setT($('lhold-o'),HOLDN[lHold]);",
    "setT($('lhold-o'),HOLDN[lHold]);\n"
    "    {const pc=x=>Math.round(x*100)+'%',bars=figSpan()/16;setT($('d-lvl-o'),pc(dLvl));setT($('e-lvl-o'),eLvl<.005?'off':pc(eLvl));setT($('m-listen-o'),mListen<.005?'a sequencer':pc(mListen));setT($('m-swing-o'),Math.round(r3Swing*100)+'%');setT($('m-grit-o'),mGrit<.005?'none':pc(mGrit));setT($('m-stray-o'),mStray<.03?'by the book':Math.abs(mStray-.5)<.03?'the usual odds':mStray>.97?'anywhere':pc(mStray));setT($('m-soct-o'),SREG[sOct]);setT($('m-slen-o'),sLenS().toFixed(2)+' s');\n"
    "      setT($('fig-t'),'round in\\n'+(bars===1?'1 bar':(Number.isInteger(bars)?bars:bars.toFixed(1))+' bars'));$('fig-back').disabled=!FIGH.length}")
rep("r3v:2,gPan,","r3v:2,fig:FIG,figh:FIGH.slice(-8),dLvl,mGrit,mListen,sEvery,eLvl,eTime,figKind,kFour,mStray,figView,bOct,gPan,")
rep("gTone=num('gTone',0,1,gTone);gPan=num('gPan',0,1,gPan);",
    "gTone=num('gTone',0,1,gTone);gPan=num('gPan',0,1,gPan);dLvl=num('dLvl',0,1,dLvl);mGrit=num('mGrit',0,1,mGrit);mListen=num('mListen',0,1,mListen);eLvl=num('eLvl',0,1,eLvl);sEvery=Math.round(num('sEvery',0,3,sEvery));eTime=Math.round(num('eTime',0,3,eTime));figKind='kFour' in s?Math.round(num('figKind',0,4,figKind)):0;kFour=s.kFour===1?1:0;mStray=num('mStray',0,1,mStray);figView=s.figView===1?1:0;bOct=Math.round(num('bOct',0,2,bOct));\n"
    "    if(figOk(s.fig))FIG=s.fig;else if(figRows(s.fig,6))figOld=s.fig;if(Array.isArray(s.figh))FIGH=s.figh.filter(x=>typeof x==='string'&&x.length<6000).slice(-8);")
rep('<p class="dim hint">A square dot is a break. Its column is its speed against the loop locked to the kick, and its pitch moves with it: at 3/2 it runs half again as fast and a fifth up, at 2/3 it drags a fifth down. Its row is how often it snaps back into step, in place of swells. Below the origin it snaps off the beat.</p>','')
# ---------------- a kit cut from a loop the player loads ----------------
rep("const WINS=['levels','beat','tones','fuzz','origin','space','pads','rings','takes'];","const WINS=['levels','beat','tones','fuzz','origin','space','pads','rings','kit','takes'];")
rep('<button type="button" id="b-takes" data-win="takes"','<button type="button" id="b-kit" data-win="kit" aria-pressed="false" aria-controls="w-kit">Kit</button><button type="button" id="b-takes" data-win="takes"')
rep("#w-rings,#w-levels,#w-pads{max-height:56vh;max-height:56dvh}","#w-rings,#w-levels,#w-pads,#w-kit{max-height:56vh;max-height:56dvh}\n#kitc{display:block;width:100%;height:74px;margin-top:8px;border:1px solid var(--ink)}#kit-msg{margin-left:10px}#kitrow{margin-top:6px}#kit-t{text-align:right;font-family:var(--mono,monospace);font-size:12px;line-height:1.2}")
rep('<section class="win" id="w-tones"',
    '<section class="win" id="w-kit" hidden aria-label="Kit">\n'
    '<div class="win-h"><span>Kit</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="kit">Close</button></div>\n'
    '<div class="brow"><span id="kit-src-l">Drums</span><div class="chips" id="kitsrcc" role="group" aria-labelledby="kit-src-l"></div></div>\n'
    '<p class="dim hint">Ring is Drift ring\'s drums. Loop cuts the kit out of a loop: the page finds every hit in it and gives each of the five drums a few that suit it. The kick gets the lowest, the skin low ones with some middle in them, the wood quiet ones, the snap loud ones without much low, the shaker the brightest. Until you load a loop of your own, the stand-in break is the one that is cut.</p>\n'
    '<div class="acts"><label class="btn" for="kitfile">Load a loop</label><input type="file" id="kitfile" class="vh" accept="audio/*,.wav,.aif,.aiff,.mp3,.m4a,.flac,.ogg"><span class="dim" id="kit-msg" aria-live="polite"></span></div>\n'
    '<p class="dim hint">Any recording with drums in it, up to 45 seconds. The file is read on this device and kept in this browser for next time; it is never sent anywhere.</p>\n'
    '<canvas id="kitc" role="img" aria-label="The loop from start to end, with a line at every hit found and the hits in the kit shaded."></canvas>\n'
    '<div class="pm" id="kitrow"><span class="cbtn"><button type="button" id="kit-new">New kit</button><button type="button" id="kit-back">Back</button></span><span class="dim" id="kit-t"></span></div>\n'
    '<p class="dim hint">The picture is the loop from start to end, with a line at every hit found. The shaded stretches are the hits in the kit, marked K, Sk, W, Sn and Sh for the row that plays them, and one lights as it is played. New kit draws again: one to three hits for each drum, by chance, the better suited the likelier. Back returns to the kit before.</p>\n'
    '<div class="mix" role="group" aria-label="The hits">\n'
    '  <label for="kit-spd">Speed</label><input id="kit-spd" type="range" min="0" max="1000" step="1"><output id="kit-spd-o" for="kit-spd"></output>\n'
    '  <label for="kit-len">Length</label><input id="kit-len" type="range" min="100" max="1000" step="1"><output id="kit-len-o" for="kit-len"></output>\n'
    '</div>\n'
    '<div class="brow"><span id="kit-draw-l">Each step</span><div class="chips" id="kitdrawc" role="group" aria-labelledby="kit-draw-l"></div></div>\n'
    '<p class="dim hint">Speed plays the hits slower and lower or faster and higher, the way tape does. Length cuts each hit short. Keeps its hit: an accent takes its row\'s loudest hit, a ghost its quietest, and a plain hit the one its step counts to, so the figure comes round the same and yet its hits are not copies of each other. With Listen up, a plain hit reaches one louder when a lot is going on and one quieter when little is. Draws again: every hit is drawn from its row by chance.</p>\n'
    '</section>\n<section class="win" id="w-tones"')
rep("function rngP(){const fs=",
r"""/* ---------- a kit cut from a loop ----------
   The loop is searched for its hits: the places where its loudness jumps. Each hit is the stretch from one jump to the next, 0.45 s at most, and is measured over its first eighth of a second:
   how loud it is, how much of it lies below 160 Hz, how much above 5 kHz. Each of the five drums has a score that says how well a hit suits it, and the best few are its candidates (cand).
   A kit is a pool of one to three candidates for each drum, loudest first (kitPools, as numbers into the list of hits). The engine is sent the sound of those hits */
const KROWS=['K','Sk','W','Sn','Sh'];
let kitOn=0,kitSpd=.5,kitLen=1,kitDraw=0,KIT=null,kitPools=[[],[],[],[],[]],kitFor='',kitWant=null,kitWantFor='',KITH=[],kitVer=0,kitSent=-1;
function kitCut(){KIT=null;kitVer++;if(!srcL||srcL.length<2000)return;
  const L=srcL,R=srcR||srcL,sr=srcSR,n=L.length,H=Math.max(32,Math.round(sr*.004)),nh=Math.floor(n/H),e=new Float32Array(nh),eh=new Float32Array(nh),cH=1-Math.exp(-6.2832*2000/sr);let emax=1e-9,ehmax=1e-9,lpS=0;
  /* loudness every 4 ms, of the whole sound and of what lies above 2 kHz. The high band is what shows a hat or a ghost note that lands in the tail of a kick */
  for(let h=0;h<nh;h++){let s=0,sh=0;const o=h*H;for(let i=0;i<H;i++){const x=(L[o+i]+R[o+i])*.5;lpS+=cH*(x-lpS);const y=x-lpS;s+=x*x;sh+=y*y}e[h]=Math.sqrt(s/H);eh[h]=Math.sqrt(sh/H);if(e[h]>emax)emax=e[h];if(eh[h]>ehmax)ehmax=eh[h]}
  /* a jump: a stretch louder by a fifth, in either band, than the loudest of the three before it, the loop taken as a circle so a hit on its first instant counts. Jumps closer than 55 ms count as one */
  const W=h=>(h+nh)%nh,rise=(a,h)=>Math.max(0,a[h]-1.2*Math.max(a[W(h-1)],a[W(h-2)],a[W(h-3)])),on=new Float32Array(nh);for(let h=0;h<nh;h++)on[h]=Math.max(rise(e,h)/emax,rise(eh,h)/ehmax);
  const thr=.05,gap=Math.max(2,Math.round(.055*sr/H)),ons=[];
  for(let h=0;h<nh;h++){if(on[h]<thr||on[h]<on[W(h-1)]||on[h]<on[W(h+1)])continue;const l=ons.length-1;if(l>=0&&h-ons[l]<gap){if(on[h]>on[ons[l]])ons[l]=h;continue}ons.push(h)}
  let cuts=[];for(const h of ons){const s0=Math.max(0,(h-1)*H),s1=Math.min(n,(h+3)*H);let pk=0;for(let i=s0;i<s1;i++){const x=Math.abs(L[i]+R[i])*.5;if(x>pk)pk=x}let a=s0;while(a<s1&&Math.abs(L[a]+R[a])*.5<.08*pk)a++;cuts.push(Math.max(0,a-Math.round(.0012*sr)))}
  const even=cuts.length<6;if(even){cuts=[];for(let i=0;i<16;i++)cuts.push(Math.floor(n*i/16))}   /* a loop with no clear hits is cut into sixteen equal parts */
  const sl=[],c1=1-Math.exp(-6.2832*160/sr),c5=1-Math.exp(-6.2832*5000/sr),maxLen=Math.round(.45*sr),minLen=Math.round(.02*sr);
  for(let q=0;q<cuts.length;q++){const a=cuts[q],b=Math.min(q+1<cuts.length?cuts[q+1]:n,a+maxLen);if(b-a<minLen)continue;const m=Math.min(b,a+Math.round(.12*sr));let lp=0,l5=0,eT=1e-12,eL=0,eH=0,pk=0;
    for(let i=a;i<m;i++){const x=(L[i]+R[i])*.5;lp+=c1*(x-lp);l5+=c5*(x-l5);eT+=x*x;eL+=lp*lp;const hx=x-l5;eH+=hx*hx}
    for(let i=a;i<b;i++){const x=Math.max(Math.abs(L[i]),Math.abs(R[i]));if(x>pk)pk=x}
    sl.push({a,b,lv:Math.sqrt(eT/(m-a)),lo:Math.min(1,eL/eT),hi:Math.min(1,eH/eT),pk})}
  if(sl.length<2)return;let mx=1e-9;for(const s of sl)if(s.lv>mx)mx=s.lv;for(const s of sl)s.rv=s.lv/mx;
  /* how well a hit suits the kick, the skin, the wood, the snap and the shaker */
  const sc=[s=>s.lo*Math.sqrt(s.rv),s=>Math.sqrt(s.lo*(1-s.lo))*s.rv*(1-s.hi),s=>(1-s.lo)*(1-s.hi)*(1-.8*s.rv)*(s.rv>.04?1:.2),s=>(1-s.lo)*s.rv*(.4+s.hi),s=>s.hi*(1-.6*s.rv)*(s.rv>.03?1:.2)],K=clamp(Math.round(sl.length/4),2,6);
  const ix=sl.map((_,i)=>i),cand=sc.map(f=>ix.slice().sort((x,y)=>f(sl[y])-f(sl[x])).slice(0,K));
  KIT={sl,cand,even,id:lName+'|'+n};
  const ok=P=>Array.isArray(P)&&P.length===5&&P.every(a=>Array.isArray(a)&&a.length>=1&&a.length<=4&&a.every(i=>Number.isInteger(i)&&i>=0&&i<sl.length));
  /* a kit kept from last time waits for its own loop: the stand-in is cut first, and the player's loop arrives a moment later */
  if(kitWant&&kitWantFor===KIT.id&&ok(kitWant)){kitPools=kitWant.map(a=>a.slice());kitWant=null}else kitDeal(true);
  kitFor=KIT.id;KITH=[]}
/* a kit: for each drum, a few of the hits that suit it, loudest first. The first kit takes the two that suit each best; a new one draws one to three by chance, the better suited the likelier */
function kitDeal(first){if(!KIT)return;const used=new Set(),out=[[],[],[],[],[]];
  /* dealt in this order, kick, snap, shaker, skin, wood, and a hit one drum has taken is passed over by the next while it has others to choose from */
  for(const q of[0,3,4,1,2]){const fr=KIT.cand[q].filter(i=>!used.has(i)),c=fr.length?fr:KIT.cand[q];let p;if(first)p=c.slice(0,2);else{const pool=c.slice(),k=1+Math.floor(Math.random()*3);p=[];while(p.length<k&&pool.length)p.push(pool.splice(Math.floor(Math.random()*Math.random()*pool.length),1)[0])}
    for(const i of p)used.add(i);out[q]=p.sort((x,y)=>KIT.sl[y].lv-KIT.sl[x].lv)}
  kitPools=out;kitVer++}
/* what the engine is sent: the sound of each pool's hits, each pool brought to the same top level so the five drums start out balanced */
function kitMsg(){if(!KIT||!srcL)return{kit:{rows:null}};const R=srcR||srcL;return{kit:{rate:srcSR,rows:kitPools.map(p=>{let top=1e-6;for(const i of p)if(KIT.sl[i].pk>top)top=KIT.sl[i].pk;return p.map(i=>{const s=KIT.sl[i];return{L:srcL.slice(s.a,s.b),R:R.slice(s.a,s.b),g:.8/top}})})}}}
function kitNew(){if(!KIT)return;kitWant=null;KITH.push(JSON.stringify(kitPools));if(KITH.length>12)KITH.shift();kitDeal(false);paintOut();touch()}
function kitBack(){if(!KITH.length)return;try{kitPools=JSON.parse(KITH.pop());kitVer++}catch(e){}paintOut();touch()}
const kcv=$('kitc');
function kitPic(run){if(winOpen!=='kit')return;const cv=kcv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,top=13,mid=(top+H)/2,amp=(H-top-4)/2;c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  c.fillStyle=C.dim;for(let v=0;v<4;v++){const pk=padPeaks[v];if(!pk)continue;const n=pk.length,bw=Math.max(1,W/(4*n)-.3);for(let i=0;i<n;i++){const hh=Math.max(.5,pk[i]*amp);c.fillRect((v+i/n)/4*W,mid-hh,bw,2*hh)}}
  if(!KIT||!srcL)return;const N=srcL.length;c.globalAlpha=.5;c.fillStyle=C.ink;for(const s of KIT.sl)c.fillRect(s.a/N*W,top,.75,H-top);c.globalAlpha=1;
  const live=!!run&&playing&&ctx&&kitOn,st=live?Math.floor(beatPos(ctx.currentTime)*hpNow()*4):0;c.font='9px '+C.mono;c.textBaseline='top';c.textAlign='left';
  kitPools.forEach((p,q)=>{const row=FIG.r[q],n=row.length,j=((st%n)+n)%n,v=live?row[j]:0,now=v&&!kitDraw&&p.length?(v===3?0:v===1?p.length-1:j%p.length):-1;
    p.forEach((i,z)=>{const s=KIT.sl[i];if(!s)return;const x=s.a/N*W,ww=Math.max(2,(s.b-s.a)/N*W);c.globalAlpha=z===now?.5:.16;c.fillStyle=C.free;c.fillRect(x,top,ww,H-top);c.globalAlpha=1;c.fillStyle=C.ink;c.fillText(KROWS[q],x+1,1)})})}
$('kit-new').addEventListener('click',kitNew);$('kit-back').addEventListener('click',kitBack);
$('kitfile').addEventListener('change',async ev=>{const f=ev.target.files&&ev.target.files[0];ev.target.value='';if(!f)return;setT($('kit-msg'),'Reading '+f.name+' \u2026');await loadFile(f);
  if(lOwn&&lName===f.name){kitOn=1;paintCtl();paintOut();touch()}else setT($('kit-msg'),'That file could not be read as sound.')});
function rngP(){const fs=""")
rep("grit:mGrit,listen:mListen,","grit:mGrit,kit:kitOn&&KIT?1:0,kspd:+(.5+kitSpd).toFixed(3),klen:+kitLen.toFixed(3),kdraw:kitDraw,listen:mListen,")
rep("function rngTick(){plTick();if(!rngPost)return;","function rngTick(){plTick();if(!rngPost)return;if(kitSent!==kitVer){kitSent=kitVer;rngPost(kitMsg())}")
rep("strKey='';rngKey='';","strKey='';rngKey='';kitSent=-1;")
rep("peaks();bufSend();texSend()}","peaks();bufSend();texSend();kitCut()}")
rep("figDraw(run);requestAnimationFrame(draw);","figDraw(run);kitPic(run);requestAnimationFrame(draw);")
rep("    chips('m-sevc',","    chips('kitsrcc',['Ring','Loop'],x=>x,()=>kitOn,i=>{kitOn=i}),chips('kitdrawc',['Keeps its hit','Draws again'],x=>x,()=>kitDraw,i=>{kitDraw=i}),\n    chips('m-sevc',")
rep("ms('m-soct',x=>","ms('kit-spd',x=>{kitSpd=x/1000});ms('kit-len',x=>{kitLen=x/1000});ms('m-soct',x=>")
rep("$('m-soct').value=sOct;","$('m-soct').value=sOct;$('kit-spd').value=Math.round(kitSpd*1000);$('kit-len').value=Math.round(kitLen*1000);")
rep("setT($('m-soct-o'),SREG[sOct]);","setT($('m-soct-o'),SREG[sOct]);setT($('kit-spd-o'),(.5+kitSpd).toFixed(2)+'\u00d7');setT($('kit-len-o'),Math.round(kitLen*100)+'%');setT($('kit-msg'),lOwn?lName:'the stand-in break');$('kit-back').disabled=!KITH.length;\n"
    "      setT($('kit-t'),KIT?KIT.sl.length+(KIT.even?' even cuts':' hits found'):'no hits found');")
rep("r3v:2,fig:FIG,","r3v:2,kitOn,kitSpd,kitLen,kitDraw,kitPools:kitWant||kitPools,kitFor:kitWant?kitWantFor:kitFor,fig:FIG,")
rep("if(figOk(s.fig))FIG=s.fig;","kitOn=s.kitOn===1?1:0;kitSpd=num('kitSpd',0,1,kitSpd);kitLen=num('kitLen',.1,1,kitLen);kitDraw=s.kitDraw===1?1:0;if(Array.isArray(s.kitPools)&&typeof s.kitFor==='string'){kitWant=s.kitPools;kitWantFor=s.kitFor;if(KIT&&KIT.id===kitWantFor){const P=kitWant;if(P.length===5&&P.every(a=>Array.isArray(a)&&a.length>=1&&a.length<=4&&a.every(i=>Number.isInteger(i)&&i>=0&&i<KIT.sl.length))){kitPools=P.map(a=>a.slice());kitVer++}}}\n    if(figOk(s.fig))FIG=s.fig;")
# ---------------- the guitars pick on their row of the figure ----------------
rep("let ring=null,gap=.013*fbk;if(mode){const hs=[...new Set(Array.from({length:Math.min(gK,gN)},(_,j)=>(Math.floor(j*gN/gK)+gRot)%gN))].sort((a,b)=>a-b);let mn=gN;",
    "let ring=null,gap=.013*fbk;if(mode){/* the picks are the Fuzz row of the figure: where it has a step, and how hard */\n    const row=FIG.r[6],gN=row.length,hs=[],vs=[];row.forEach((v,i)=>{if(v){hs.push(i);vs.push([0,.5,.85,1][v])}});let mn=gN;")
rep("gap=clamp(mn*.25/fbk*.05,.004,.013)*fbk;ring={n:gN,hs,arp:mode===2,ns:n}}","gap=clamp(mn*.25/fbk*.05,.004,.013)*fbk;ring={n:gN,hs,vs,arp:mode===2,ns:n}}")
rep("vel=(r?(lead?1:onK?.88:.7):(onK?1:.72))*(up?.85:1)","vel=(r?(r.vs?r.vs[((s.j%r.hs.length)+r.hs.length)%r.hs.length]:lead?1:onK?.88:.7):(onK?1:.72))*(up?.85:1)")
rep("gSet=1","gSet=0",2)
rep("Pick is how the strings are picked. Strum and Arp put the picks on a ring, a Euclidean rhythm of so many hits spread over so many steps, sixteen steps to a bar: Strum picks every string at each hit, down strokes on the even steps and up strokes on the odd ones; Arp picks one string at each hit, up through the strings and back, the second guitar starting from the top. Swells picks each string once a swell of its own tone. Press Amp or Pick, at the left, to choose whose sliders show below.",
    "Pick is how the strings are picked. Strum and Arp pick on the Fuzz row of the figure under the square: Strum picks every string at each step of the row, down strokes on the even steps and up strokes on the odd ones, harder on an accent and softer on a ghost; Arp picks one string at each step, up through the strings and back, the second guitar starting from the top. Swells leaves the row aside and picks each string once a swell of its own tone.")
rep("Wall: strummed four times a kick, all of it through the backwards reverb, the amplifier hard on.","Wall: strummed, all of it through the backwards reverb, the amplifier hard on.")
rep('<p class="dim hint">Hits, Steps and Turn set the ring that Strum and Arp pick on: how many picks, spread over how many steps, turned how far round. 16 of 16 is four to a kick; 4 of 16 is on the kick; a ring of 12 or 10 steps goes round against the bar.</p>','')
# ---------------- the guitars as a twangy clean guitar of the early sixties, heard through a sampler of 1987 ----------------
# Four more settings, all at nothing unless turned up, so the guitars as they were are still there: Twang (the string itself), Tremolo, Slap, and the sampler.
rep("/* the same classes, handed to the audio thread as text */\nconst WORKLET=",open('/home/claude/scripts/sp12.js',encoding='utf-8').read().rstrip()+"\n/* the same classes, handed to the audio thread as text */\nconst WORKLET=")
rep("process(i,o){const c=o[0];if(c&&c.length>3)this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate,c[2],c[3]);return true}});\";",
    "process(i,o){const c=o[0];if(c&&c.length>3)this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate,c[2],c[3]);return true}});\"+Sp12.toString()+\"\\nregisterProcessor('sp12',class extends AudioWorkletProcessor{constructor(){super();this.h=new Sp12(sampleRate);this.port.onmessage=e=>this.h.set(e.data)}process(i,o){const a=i[0],c=o[0];if(c&&c.length>1){if(a&&a.length)this.h.run(a[0],a[1]||a[0],c[0],c[1],c[0].length);else this.h.run(null,null,c[0],c[1],c[0].length)}return true}});\";")
# the string: Twang moves the pick toward the bridge, brightens the pluck, and lets the top of the note fade sooner and the whole note sooner too
rep("this.ring=null;this.seed=[0x9e3779b9,0x51ed270b];","this.ring=null;this.tw=0;this.seed=[0x9e3779b9,0x51ed270b];")
rep("if(o.p.cents!=null)this.cents=o.p.cents;if(o.p.gper!=null)this.gper=o.p.gper}","if(o.p.cents!=null)this.cents=o.p.cents;if(o.p.gper!=null)this.gper=o.p.gper;if(o.p.tw!=null&&o.p.tw!==this.tw){this.tw=Math.max(0,Math.min(1,+o.p.tw||0));this.fresh=true}}")
rep("pos=Math.max(1,Math.round(N*.26)),t=this.tmp;","pos=Math.max(1,Math.round(N*(.26-.15*this.tw))),t=this.tmp;")
rep("a=1-Math.exp(-6.2832*s.fc*(.6+1.4*vel)/this.sr);","a=Math.min(.98,1-Math.exp(-6.2832*s.fc*(.6+1.4*vel)*(1+3*this.tw)/this.sr));")
rep("s.rho=Math.pow(10,-3/(s.f*6));","s.rho=Math.pow(10,-3/(s.f*(6-1.5*this.tw)));")
rep("const b=s.b,M=b.length-1,sh=.3,rho=s.rho,vol=s.vol*.4,ft=s.f;","const b=s.b,M=b.length-1,sh=.3+.08*this.tw,rho=s.rho,vol=s.vol*.4,ft=s.f;")
# state
rep("let fz=true,gFeed=0,gMode=1,gK=7,gN=16,gRot=0,gSet=0,","let gTw=0,gTrem=0,gSlap=0,gSp=0,gTrG=null,gTrL=null,gTrD=null,gPre=null,gSlD=null,gSlG=null,spNode=null,spPost=null,spAmt=-1;\nlet fz=true,gFeed=0,gMode=1,gK=7,gN=16,gRot=0,gSet=0,")
rep("['Tones in',{gFeed:1,gGain:.75,gBlur:.9,gGlide:.4,gTone:.55}]],","['Tones in',{gFeed:1,gGain:.75,gBlur:.9,gGlide:.4,gTone:.55}],['Twang',{gFeed:0,gMode:0,gGain:.22,gBlur:0,gGlide:.3,gTone:.95,gTw:1,gTrem:.6,gSlap:.5,gSp:.6}]],")
rep("gGain=v.gGain;gBlur=v.gBlur;gGlide=v.gGlide;gTone=v.gTone;gSet=0;ampSet();","gGain=v.gGain;gBlur=v.gBlur;gGlide=v.gGlide;gTone=v.gTone;gTw=v.gTw||0;gTrem=v.gTrem||0;gSlap=v.gSlap||0;gSp=v.gSp||0;gSet=0;ampSet();")
# the graph: tremolo, slap, and a place for the sampler, between the amplifiers and the guitars' level
rep("mix.connect(gBus);",
    "/* between the amplifiers and the mix: a tremolo, the loudness swelling three times to a kick; a slap, one duller repeat a step later; and then the sampler, put in by engineUp */\n"
    "    gTrG=ctx.createGain();gTrL=ctx.createOscillator();gTrD=ctx.createGain();gTrD.gain.value=0;gTrL.frequency.value=5.6;gTrL.connect(gTrD);gTrD.connect(gTrG.gain);gTrL.start();\n"
    "    gPre=ctx.createGain();gSlD=ctx.createDelay(.5);gSlD.delayTime.value=.13;gSlG=ctx.createGain();gSlG.gain.value=0;{const lp=ctx.createBiquadFilter();lp.type='lowpass';lp.frequency.value=3200;lp.Q.value=.5;mix.connect(gTrG);gTrG.connect(gPre);gTrG.connect(gSlD);gSlD.connect(lp);lp.connect(gSlG);gSlG.connect(gPre)}\n"
    "    gPre.connect(gBus);")
rep("  /* the three rings: one more engine, with four channels out, kick and bass on the first pair and the stab on the second */\n  if(!rngNode){",
    "  /* the sampler the guitars are heard through: put between the guitars and their level. If it will not start, the guitars go straight on as they do now */\n"
    "  if(!spNode&&gPre&&gBus){try{if(engine==='audio'){spNode=new AudioWorkletNode(ctx,'sp12',{numberOfInputs:1,numberOfOutputs:1,outputChannelCount:[2],channelCount:2,channelCountMode:'explicit'});const nd=spNode;spPost=m=>nd.port.postMessage(m)}\n"
    "      else{const h=new Sp12(ctx.sampleRate);spNode=ctx.createScriptProcessor(512,2,2);spNode.onaudioprocess=e=>{const a=e.inputBuffer,b=e.outputBuffer;h.run(a.getChannelData(0),a.getChannelData(1),b.getChannelData(0),b.getChannelData(1),b.length)};spPost=m=>h.set(m)}\n"
    "      gPre.disconnect(gBus);gPre.connect(spNode);spNode.connect(gBus);spAmt=-1}catch(e){spNode=null;spPost=null;try{gPre.connect(gBus)}catch(e2){}}}\n"
    "  /* the three rings: one more engine, with four channels out, kick and bass on the first pair and the stab on the second */\n  if(!rngNode){")
rep("  strKey=''}\n/* tell","  if(gTrG){gTrD.gain.setTargetAtTime(.5*gTrem,t,.05);gTrG.gain.setTargetAtTime(1-.5*gTrem,t,.05);gSlG.gain.setTargetAtTime(.75*gSlap,t,.05)}\n  strKey=''}\n/* tell")
# the tempo: three swells to a kick, kept between 3 and 9 a second, and the slap a step behind, kept between 70 and 160 ms
rep("function echoTick(){if(!echoD||!ctx)return;const kps=fbCur*hpNow();if(kps>0){",
    "function echoTick(){if(!echoD||!ctx)return;const kps=fbCur*hpNow();if(spPost&&spAmt!==(fz?gSp:0)){spAmt=fz?gSp:0;spPost({amt:spAmt})}\n"
    "  if(kps>0&&gTrL){let f=3*kps;while(f>9)f/=2;while(f<3)f*=2;if(Math.abs(f-gTrL.frequency.value)>.01)gTrL.frequency.setTargetAtTime(f,ctx.currentTime,.1);let d=.25/kps;while(d>.16)d/=2;while(d<.07)d*=2;if(Math.abs(d-gSlD.delayTime.value)>5e-4)gSlD.delayTime.setTargetAtTime(d,ctx.currentTime,.05)}\n"
    "  if(kps>0){")
# what the strings are told
rep("const key=on+'|'+gCents().toFixed(1)+'|'+JSON.stringify(ring)","const key=on+'|'+gTw.toFixed(3)+'|'+gCents().toFixed(1)+'|'+JSON.stringify(ring)")
rep("strPost({p:{on,cents:gCents(),gper:2},str,ring,alt:false})}","strPost({p:{on,cents:gCents(),gper:2,tw:gTw},str,ring,alt:false})}")
# the window
rep('  <label for="g-tone">Tone</label><input id="g-tone" type="range" min="0" max="1000" step="1"><output id="g-tone-o" for="g-tone"></output>\n</div>\n',
    '  <label for="g-tone">Tone</label><input id="g-tone" type="range" min="0" max="1000" step="1"><output id="g-tone-o" for="g-tone"></output>\n</div>\n'
    '<div class="mix" id="gmixC" role="group" aria-label="Twang, tremolo, slap and sampler">\n'
    '  <label for="g-tw">Twang</label><input id="g-tw" type="range" min="0" max="1000" step="1"><output id="g-tw-o" for="g-tw"></output>\n'
    '  <label for="g-trem">Tremolo</label><input id="g-trem" type="range" min="0" max="1000" step="1"><output id="g-trem-o" for="g-trem"></output>\n'
    '  <label for="g-slap">Slap</label><input id="g-slap" type="range" min="0" max="1000" step="1"><output id="g-slap-o" for="g-slap"></output>\n'
    '  <label for="g-sp">Sampler</label><input id="g-sp" type="range" min="0" max="1000" step="1"><output id="g-sp-o" for="g-sp"></output>\n'
    '</div>\n'
    '<p class="dim hint">These four are at nothing unless you turn them up, and the Try button Twang sets them together with a clean amplifier. Twang is the string itself: the pick goes toward the bridge, the pluck is brighter, and the top of each note fades sooner. Tremolo swells the loudness three times to a kick. Slap is one duller repeat a step later, as a tape machine gave. Sampler puts the guitars through a drum sampler of 1987: over the first quarter of the slider it comes in, twelve bits and 26,040 samples a second with nothing to smooth the steps, so there is grain on top and the quiet tails break up; past that its clock falls, to 12,000 a second at the far end, as when a record was sampled fast and played back slow. A filter after it opens with each note and closes as it fades.</p>\n')
rep("Wall: strummed, all of it through the backwards reverb, the amplifier hard on.","Twang: a clean amplifier, a bright string picked near the bridge, tremolo, a slap and the sampler. Wall: strummed, all of it through the backwards reverb, the amplifier hard on.")
rep("slide('g-gain',x=>{gGain=x;ampSet()});","slide('g-tw',x=>{gTw=x;strKey=''});slide('g-trem',x=>{gTrem=x;ampSet()});slide('g-slap',x=>{gSlap=x;ampSet()});slide('g-sp',x=>{gSp=x});slide('g-gain',x=>{gGain=x;ampSet()});")
rep("function fuzzCtl(){for(const[id,v]of[['g-gain',gGain],['g-blur',gBlur],['g-glide',gGlide],['g-tone',gTone],['g-lvl',gLvl]])","function fuzzCtl(){for(const[id,v]of[['g-gain',gGain],['g-blur',gBlur],['g-glide',gGlide],['g-tone',gTone],['g-lvl',gLvl],['g-tw',gTw],['g-trem',gTrem],['g-slap',gSlap],['g-sp',gSp]])")
rep("function paintFuzz(){const off=fz?'':' out';","function paintFuzz(){const off=fz?'':' out';{const pc=x=>x<.005?'none':Math.round(x*100)+'%';setT($('g-tw-o'),pc(gTw));setT($('g-trem-o'),pc(gTrem));setT($('g-slap-o'),pc(gSlap));setT($('g-sp-o'),gSp<.005?'off':gSp<.25?Math.round(gSp*400)+'% in':(26.04*Math.pow(2,-1.12*(gSp-.25)/.75)).toFixed(1)+' kHz')}")
rep("r3v:2,kitOn,","r3v:2,gTw,gTrem,gSlap,gSp,kitOn,")
rep("kitOn=s.kitOn===1?1:0;","gTw=num('gTw',0,1,gTw);gTrem=num('gTrem',0,1,gTrem);gSlap=num('gSlap',0,1,gSlap);gSp=num('gSp',0,1,gSp);kitOn=s.kitOn===1?1:0;")
# ---------------- the tuned kick under any kit, the Thump on the figure, a snare ----------------
# Both tuned kicks now play the kick row (or every beat, with Floor) from the drum engine, so the steady Thump of the first pages is Thump with Floor on; its own oscillator stays silent.
rep("kick:!!playing&&kOn&&kKind===1,","kick:!!playing&&kOn,kt:kKind,kk:kitKick,sn:snKind===2&&!(kitOn&&KIT)?0:snKind,kfT:+kf().toFixed(2),")
rep("kickBus.gain.value=kKind===1?0:1;","kickBus.gain.value=0;")
rep("kickBus.gain.setTargetAtTime(kKind===1?0:1,ctx.currentTime,.02)","kickBus.gain.setTargetAtTime(0,ctx.currentTime,.02)")
rep("on=[kOn&&kLvl>0&&kKind===1,dLvl>0,","on=[kOn&&kLvl>0,dLvl>0,")
rep("if(i){kKind=1;kOn=true;$('k-on').checked=true}","if(i){kOn=true;$('k-on').checked=true}")
rep("if(kFour){kKind=1;kOn=true;$('k-on').checked=true}","if(kFour){kOn=true;$('k-on').checked=true}")
rep("let kitOn=0,","/* with a kit from a loop: the kick tuned (0), the loop's (1) or both (2); the fourth row a snare (0), the snap (1) or the loop's (2) */\nlet kitKick=0,snKind=0,kitOn=0,")
rep("const FROWS=['Kick','Skin','Wood','Snap','Shaker','Stab','Fuzz','Bass'];","const FROWS=['Kick','Skin','Wood','Snare','Shaker','Stab','Fuzz','Bass'];")
rep("else c.fillText(FROWS[q],4,y);","else c.fillText(q===3&&snKind===1?'Snap':FROWS[q],4,y);")
rep("r3v:2,gTw,","r3v:2,kitKick,snKind,gTw,")
rep("kitOn=s.kitOn===1?1:0;","kitOn=s.kitOn===1?1:0;kitKick='kitKick' in s?Math.round(num('kitKick',0,2,0)):0;snKind='snKind' in s?Math.round(num('snKind',0,2,0)):(kitOn?2:0);\n    /* a save from before the Thump followed the figure: it was steady on every beat, so it opens with Floor on */\n    if(!('kitKick' in s)&&s.kKind===0)kFour=1;")
rep("if(lOwn&&lName===f.name){kitOn=1;","if(lOwn&&lName===f.name){if(!kitOn)snKind=2;kitOn=1;")
rep("chips('kitsrcc',['Ring','Loop'],x=>x,()=>kitOn,i=>{kitOn=i}),",
    "chips('kitsrcc',['Ring','Loop'],x=>x,()=>kitOn,i=>{if(i!==kitOn){kitOn=i;snKind=i?2:snKind===2?0:snKind}paintOut()}),chips('kitkkc',['Tuned','Loop\\'s','Both'],x=>x,()=>kitKick,i=>{kitKick=i}),chips('kitsnc',['Snare','Snap','Loop\\'s'],x=>x,()=>snKind,i=>{snKind=i}),")
rep("the snap loud ones without much low, the shaker the brightest. Until you load a loop of your own, the stand-in break is the one that is cut.</p>\n",
    "the snare row loud ones without much low, the shaker the brightest. Until you load a loop of your own, the stand-in break is the one that is cut.</p>\n"
    '<div class="brow" id="kitkkrow"><span id="kit-kk-l">Kick</span><div class="chips" id="kitkkc" role="group" aria-labelledby="kit-kk-l"></div></div>\n'
    '<div class="brow"><span id="kit-sn-l">Snare</span><div class="chips" id="kitsnc" role="group" aria-labelledby="kit-sn-l"></div></div>\n'
    '<p class="dim hint">Kick, with a kit from a loop: Tuned is the Knock or the Thump, whichever the Beat window has, tuned to the base as on the other pages; Loop\'s is the kick cut from the loop; Both plays the two together. With Ring the kick is always the tuned one. Snare is what the fourth row plays: Snare is a small drum with wires, tuned an octave over the skin; Snap is Drift ring\'s three bursts of noise; Loop\'s is the loop\'s own hits. Snare, in the Levels window, is how loud that row is over the other drums.</p>\n')
rep("$('fig-back').disabled=!FIGH.length}","$('fig-back').disabled=!FIGH.length;$('kitkkrow').hidden=!kitOn;{const c3=$('kitsnc').children[2];if(c3)c3.hidden=!kitOn}}")
rep("#kitrow{margin-top:6px}","#kitrow{margin-top:6px}#kitsnc button[hidden],#kitkkrow[hidden]{display:none}")
rep("Thump is the long, soft, low one, steady on every kick. Knock is short, round and dry, and plays the kick row of the figure, or every beat.</p>","Thump is the long, soft, low one of the first pages. Knock is short, round and dry. Both are tuned to the base, and either plays the kick row of the figure, or every beat. With a kit cut from a loop, the Kit window says whether the kick is this one, the loop\'s, or both.</p>")
rep('<span id="kfour-l">Knock plays</span>','<span id="kfour-l">Kick plays</span>')
rep("Four on the floor puts the Knock on every beat, all four alike.","Four on the floor puts the kick on every beat, all four alike.")
rep("The drums: a kick, a skin, a block of wood, a snap and a shaker.","The drums: a kick, a skin, a block of wood, a snare (or a snap: the Kit window chooses) and a shaker.")
rep("The snap is on two and four. The kick is on one","The snare is on two and four. The kick is on one")
rep("Uneven: the kick, the snap and the bass keep to the bar","Uneven: the kick, the snare and the bass keep to the bar")
rep("const row=FIG.r[q],n=row.length,j=((st%n)+n)%n,v=live?row[j]:0,","const row=q?FIG.r[q]:kRow(),n=row.length,j=((st%n)+n)%n,v=live&&(q?q!==3||snKind===2:kitKick>0)?row[j]:0,")
# ---------------- the editor: a row opened up as pads ----------------
import datetime
STAMP=(datetime.datetime.utcnow()-datetime.timedelta(hours=8)).strftime('%-d %b, %H:%M')
rep("figDraw(run);kitPic(run);requestAnimationFrame(draw);","figDraw(run);kitPic(run);edDraw(run);requestAnimationFrame(draw);")
rep("const WINS=['levels','beat','tones','fuzz','origin','space','pads','rings','kit','takes'];","const WINS=['levels','beat','tones','fuzz','origin','space','pads','rings','kit','edit','takes'];")
rep('<button type="button" id="b-kit" data-win="kit"','<button type="button" id="b-edit" data-win="edit" aria-pressed="false" aria-controls="w-edit">Edit</button><button type="button" id="b-kit" data-win="kit"')
rep("#w-rings,#w-levels,#w-pads,#w-kit{max-height:56vh;max-height:56dvh}",
    "#w-rings,#w-levels,#w-pads,#w-kit{max-height:56vh;max-height:56dvh}\n#w-edit{max-height:72vh;max-height:72dvh}#b-edit{display:none!important}\n"
    "#edc{display:block;width:100%;height:230px;height:min(230px,max(176px,calc(100dvh - 430px)));margin-top:8px;touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}\n"
    "#edrowdc,#edrowbc,#edrow2{margin-top:8px}#edrowdc[hidden],#edrowbc[hidden],#edpagec[hidden],#edpagec button[hidden]{display:none}#edrowdc button,#edrowbc button{padding:6px 7px;min-height:38px}#build{margin-top:14px;font-size:13px}")
rep('<section class="win" id="w-kit" hidden aria-label="Kit">',
    '<section class="win" id="w-edit" hidden aria-label="Edit a row">\n'
    '<div class="win-h"><span id="ed-h">Edit</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="edit">Close</button></div>\n'
    '<div class="chips" id="edrowdc" role="group" aria-label="Which drum"></div><div class="chips" id="edrowbc" role="group" aria-label="Which of the band"></div>\n'
    '<canvas id="edc" role="img" aria-label="The row as pads, four to a line, a line for each beat. Touch a pad to put a hit there or take it away; slide up or down on it for how strong."></canvas>\n'
    '<div class="pm" id="edrow2"><span class="chips" id="edpagec" role="group" aria-label="Which bar"></span><span class="cbtn"><button type="button" id="ed-clear">Clear</button><button type="button" id="ed-back">Back</button></span></div>\n'
    '<p class="dim hint">One row, opened up. Each line is a beat, numbered down the side, and holds its four steps, so a backbeat is the first pad of lines 2 and 4. A row longer than a bar has a button for each bar. Touch a pad to put a hit there. Touch a hit to take it away. Slide up or down on a pad for how strong: a ghost, a hit, an accent, and all the way down is nothing. In the bass the slide is the pitch, and you hear it as you go. The small letters in a pad are what else falls on that step: K kick, Sk skin, W wood, Sn snare, Sh shaker, St stab, Fz guitars, B bass. They show for the rows whose cycle goes into this one a whole number of times. The pad being played is outlined. The buttons along the top choose another row. Clear empties the row. Back undoes the last touch.</p>\n'
    '</section>\n<section class="win" id="w-kit" hidden aria-label="Kit">')
rep("chips('kitsrcc',","chips('edrowdc',['Kick','Skin','Wood','Snare','Shaker'],x=>x,()=>edQ,i=>{edQ=i;edPage=0;paintOut()}),chips('edrowbc',['Stab','Fuzz','Bass'],x=>x,()=>edQ-5,i=>{edQ=5+i;edPage=0;paintOut()}),chips('edpagec',['Bar 1','Bar 2','Bar 3','Bar 4'],x=>x,()=>edPage,i=>{edPage=i}),chips('kitsrcc',")
rep("$('fig-back').disabled=!FIGH.length;","$('fig-back').disabled=!FIGH.length;$('ed-back').disabled=!FIGH.length;\n"
    "      {const pg=Math.ceil(edRow().length/16);if(edPage>=pg)edPage=pg-1;$('edrowdc').hidden=edQ>4;$('edrowbc').hidden=edQ<5;$('edpagec').hidden=pg<2;[...$('edpagec').children].forEach((b,i)=>{b.hidden=i>=pg;b.setAttribute('aria-pressed',i===edPage)});const s3=$('edrowdc').children[3];if(s3)s3.textContent=snKind===1?'Snap':'Snare';\n"
    "        setT($('ed-h'),(edQ===3&&snKind===1?'Snap':FROWS[edQ])+(edQ===0&&kFour?', every beat':', '+edRow().length+' steps'))}")
# the page says when it was built, so that an old copy can be told from a new one
_i=s.index('id="w-levels"'); _j=s.index('</section>',_i)
s=s[:_j]+'<p class="dim" id="build">This copy was built '+STAMP+'.</p>\n'+s[_j:]
rep("Touch a step to change it. Touch a lane\'s name to strike its sound.","Touch a lane to open its row as pads. Touch a lane\'s name to strike its sound.")
rep("Touch a step in the kick\'s lane while it is on and the four become the figure\'s own kick row, with your change in it.","Change a step of the kick\'s row while it is on and the four become the figure\'s own kick row, with your change in it.")
rep("Touch a step to change it: nothing, a hit, an accent, a ghost. Every step is a column","Touch a lane and its row opens as sixteen big pads, a beat to a line: touch a pad to put a hit there or take it away, and slide up or down on it for how strong. Every step is a column")
rep("Touch an empty step to put a note there, touch a note to take it away, and slide up or down on a step to change its pitch; you hear it as you slide. ","On the bass\'s pads a slide up or down changes the pitch, and you hear it as you slide. ")
# ---------------- the snare's own level; scenes back ----------------
rep("let kitKick=0,snKind=0,kitOn=0,","let snLvl=.7;   /* the fourth row's level over the drums': 7 times its square, so 0.7 is nearly three and a half times, 11 dB */\nlet kitKick=0,snKind=0,kitOn=0,")
rep("kfT:+kf().toFixed(2),","kfT:+kf().toFixed(2),snl:+(7*snLvl*snLvl).toFixed(3),")
rep('  <label for="b-lvl">Bass</label>','  <label for="sn-lvl">Snare</label><input id="sn-lvl" type="range" min="0" max="1000" step="1"><output id="sn-lvl-o" for="sn-lvl"></output>\n  <label for="b-lvl">Bass</label>')
rep("ms('d-lvl',x=>{dLvl=x/1000});","ms('d-lvl',x=>{dLvl=x/1000});ms('sn-lvl',x=>{snLvl=x/1000});")
rep("$('d-lvl').value=Math.round(dLvl*1000);","$('d-lvl').value=Math.round(dLvl*1000);$('sn-lvl').value=Math.round(snLvl*1000);")
rep("setT($('d-lvl-o'),pc(dLvl));","setT($('d-lvl-o'),pc(dLvl));setT($('sn-lvl-o'),pc(snLvl));")
rep("r3v:2,kitKick,snKind,","r3v:2,snLvl,kitKick,snKind,")
rep("kitOn=s.kitOn===1?1:0;kitKick=","snLvl=num('snLvl',0,1,snLvl);kitOn=s.kitOn===1?1:0;kitKick=")
# scenes: a scene now holds the figure and what this page has added
_a=s.index("const plTake=()=>({"); _b=s.index("});",_a)+3
s=s[:_a]+"const plTake=()=>({fig:JSON.parse(JSON.stringify(FIG)),kFour,kKind,kOn,kLvl,bLvl,sLvl,dLvl,snLvl,sOct,sLen,r3Swing,mGrit,mListen,eLvl,eTime,bOct,kitKick,snKind,fz,gFeed,gMode,gGain,gBlur,gGlide,gTone,gLvl,gPan,gTw,gTrem,gSlap,gSp,tonesLvl,noteSet,R3:R3.map(q=>q.slice()),gK,gN,gRot,lOne,lHold,lEvery,pOn:false,pLvl,lBpk,lTone,lGrit,lWow,lGrav,lSnip,lFade,lDuck,lStag});"+s[_b:]
rep("  if(Array.isArray(q.R3)&&q.R3.length===3)R3=q.R3.map(",
    "  if(figOk(q.fig))FIG=JSON.parse(JSON.stringify(q.fig));if(q.kFour===0||q.kFour===1)kFour=q.kFour;dLvl=n(q.dLvl,dLvl,0,1);snLvl=n(q.snLvl,snLvl,0,1);mGrit=n(q.mGrit,mGrit,0,1);mListen=n(q.mListen,mListen,0,1);eLvl=n(q.eLvl,eLvl,0,1);eTime=ix(q.eTime,ETIMES,eTime);bOct=ix(q.bOct,BOCT,bOct);\n"
    "  kitKick=ix(q.kitKick,[0,1,2],kitKick);if(q.snKind===0||q.snKind===1||(q.snKind===2&&kitOn))snKind=q.snKind;gTw=n(q.gTw,gTw,0,1);gTrem=n(q.gTrem,gTrem,0,1);gSlap=n(q.gSlap,gSlap,0,1);gSp=n(q.gSp,gSp,0,1);figEdited=false;\n"
    "  if(Array.isArray(q.R3)&&q.R3.length===3)R3=q.R3.map(")
rep("if(ctx)toneBus.gain.setTargetAtTime(toneGain(),ctx.currentTime,.05);if(!flipOn()","pOn=false;if(ctx)toneBus.gain.setTargetAtTime(toneGain(),ctx.currentTime,.05);if(!flipOn()")
rep("A scene is how the three rings, the kick, the guitars, the loop, the levels and the notes are set.","A scene is the figure, with how the kick, the snare, the guitars, the levels and the notes are set.")
rep("pOn=false;putK=0;plRoam=0;gSet=0;","pOn=false;putK=0;gSet=0;")
rep("/* this page has no loop, no breaks and no scenes */","/* this page has no loop and no breaks */")
rep("#strip,#r3c,#scrow,#b-pads,#b-rings,","#strip,#r3c,#b-pads,#b-rings,")
rep("height:180px;height:max(180px,min(256px,calc(100dvh - 522px)))","height:176px;height:max(176px,min(256px,calc(100dvh - 544px)))")
rep("max(210px,calc(100vh - 384px))","max(196px,calc(100vh - 402px))")
rep("max(210px,calc(100dvh - 384px))","max(196px,calc(100dvh - 402px))")
rep("New makes another set of the lanes that are showing and leaves the other ring alone;","Scenes, in the row under that: a scene is the figure together with how the kick, the snare, the guitars, the levels and the notes are set. + keeps how everything is now as a new scene, up to four. A touch on a scene\'s button goes there at once, and each scene remembers how it was left. \u00d7 forgets the scene you are in. With Roam on, the piece is thrown to another scene at a four-bar line, and stays in each for about as many bars as Roam says. New makes another set of the lanes that are showing and leaves the other ring alone;")
# ---------------- a last soft ceiling after the limiter ----------------
# The limiter takes 3 ms to act, so a loud snare's front could pass 1 and be cut square by the phone. What comes out of the limiter is now bent over gently above 0.7 and never passes 0.93.
rep("master.connect(lim);lim.connect(ctx.destination);",
    "master.connect(lim);outClip=ctx.createWaveShaper();{const N=4097,cv=new Float32Array(N);for(let i=0;i<N;i++){const x=2*i/(N-1)-1,a=Math.abs(x);cv[i]=a<.7?x:Math.sign(x)*(.7+.3*Math.tanh((a-.7)/.3))}outClip.curve=cv;try{outClip.oversample='2x'}catch(e){}}lim.connect(outClip);outClip.connect(ctx.destination);")
rep("recDest=ctx.createMediaStreamDestination();lim.connect(recDest)","recDest=ctx.createMediaStreamDestination();outClip.connect(recDest)")
rep("function recStart(){","let outClip=null;\nfunction recStart(){")
# ---------------- a scene holds the origin; Roam in threes as well as fours ----------------
rep("const plTake=()=>({fig:JSON.parse(JSON.stringify(FIG)),","const plTake=()=>({ox,oy,orgMode,orgN,oR:+oR.toFixed(4),oAx:+oAx.toFixed(4),oAy:+oAy.toFixed(4),fig:JSON.parse(JSON.stringify(FIG)),")
rep("  if(figOk(q.fig))FIG=JSON.parse(JSON.stringify(q.fig));",
    "  /* the origin goes to where the scene has it, and travels as the scene has it travel: still, round its circle, on its drift, or along the path */\n"
    "  if(Number.isInteger(q.ox)&&Number.isInteger(q.oy)){if(HEADS.some(h=>h[0]===q.orgMode))orgMode=q.orgMode;if(HEADNS.includes(q.orgN))orgN=q.orgN;setOrigin(q.ox,q.oy);orgSet();if(typeof q.oR==='number')oR=clamp(q.oR,.06,1);if(typeof q.oAx==='number'&&typeof q.oAy==='number'){oAx=clamp(q.oAx,0,1);oAy=clamp(q.oAy,0,1)}}\n"
    "  if(figOk(q.fig))FIG=JSON.parse(JSON.stringify(q.fig));")
rep("A scene is the figure, with how the kick, the snare, the guitars, the levels and the notes are set.","A scene is the figure and the origin (where it is and how it travels), with how the kick, the snare, the guitars, the levels and the notes are set.")
rep("ROAMS=[0,4,8,16,32],","ROAMS=[0,3,4,6,8,12,16,24,32],")
rep("/* plSeg is the four-bar line at which the next throw falls. A stay is drawn afresh each time: 4 bars for Roam 4; 4, 8 or 12 for Roam 8; 8 to 24 for 16; 16 to 48 for 32 */",
    "/* Roam counts in threes of bars when its number is a multiple of three, and in fours otherwise. plSeg is the line, in those threes or fours, at which the next throw falls.\n     A stay is drawn afresh each time, between half and one and a half times Roam's number: 3 bars for Roam 3; 3, 6 or 9 for 6; 6 to 18 for 12; 12 to 36 for 24; 4 for Roam 4; 4, 8 or 12 for 8; 8 to 24 for 16; 16 to 48 for 32 */")
rep("const seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+.03)*hpNow())/16),lo=Math.max(1,Math.floor(n/8)),hi=Math.max(lo,Math.floor(3*n/8)),",
    "const u=n%3?4:3,seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+.03)*hpNow())/(4*u)),lo=Math.max(1,Math.floor(n/(2*u))),hi=Math.max(lo,Math.floor(3*n/(2*u))),")
# the button turns Roam on and off; its number is chosen in the Beat window
rep("$('rroam').addEventListener('click',()=>{plRoam=(plRoam+1)%ROAMS.length;plSeg=null;rngPaint();touch()});",
    "$('rroam').addEventListener('click',()=>{if(plRoam){roamLast=plRoam;plRoam=0}else plRoam=roamLast||2;plSeg=null;rngPaint();paintCtl();touch()});")
rep("let snLvl=.7;","let roamLast=2;   /* the Roam number last used, as a place in ROAMS, for the button that turns it on and off */\nlet snLvl=.7;")
rep("chips('kitsrcc',","chips('roamc',ROAMS.slice(1),x=>String(x),()=>(plRoam||roamLast)-1,i=>{plRoam=roamLast=i+1;plSeg=null;rngPaint()}),chips('kitsrcc',")
rep('<div class="brow"><span id="m-steps-l">New figures</span>',
    '<div class="brow"><span id="roam-l">Roam, bars</span><div class="chips" id="roamc" role="group" aria-labelledby="roam-l"></div></div>\n'
    '<p class="dim hint">How long Roam stays in a scene before it throws the piece to another. Choosing a number turns Roam on; the Roam button under the figure turns it off and on again. 3 and 4 are exact: a change every three bars, or every four. The others are drawn afresh each time, between half and one and a half times the number, in whole threes for 6, 12 and 24 and in whole fours for 8, 16 and 32.</p>\n'
    '<div class="brow"><span id="m-steps-l">New figures</span>')
rep("With Roam on, the piece is thrown to another scene at a four-bar line, and stays in each for about as many bars as Roam says.","The origin is part of a scene: where it is, and whether it stays still, circles, drifts or follows the path, so a change of scene is a change of chord as well. With Roam on, the piece is thrown to another scene on a bar line, and stays in each for about as many bars as Roam says.")
rep("a scene is the figure together with how the kick, the snare, the guitars, the levels and the notes are set.","a scene is the figure and the origin together with how the kick, the snare, the guitars, the levels and the notes are set.")
rep("r3v:2,snLvl,","r3v:2,roamN:ROAMS[plRoam],roamLast,snLvl,")
rep("plRoam=idx('plRoam',ROAMS,plRoam);","plRoam='roamN' in s?Math.max(0,ROAMS.indexOf(s.roamN)):Math.max(0,ROAMS.indexOf([0,4,8,16,32][s.plRoam]||0));roamLast=Number.isInteger(s.roamLast)&&s.roamLast>0&&s.roamLast<ROAMS.length?s.roamLast:(plRoam||2);")
# ---------------- composing: changes wait for the line, the Form, Capture, fills; the row editor by taps ----------------
import re as _re
_a=s.index("function paintPlaces(){"); _b=s.index("function rngTick(){",_a)
FORMJS=r"""/* ---- how scenes change ----
   chMode: 0 by hand, 1 by the form, 2 Roam. By hand, a touch on a scene is kept until the line (lineK: 0 at once, 1 the next bar, 2 the next pad's edge) and its button blinks meanwhile.
   The form is a row of pads, each fUnit bars long, each holding a scene; it goes round. fOrg is the step at which its first pad began. Capture writes the form down from what is played by hand.
   A change is handed to the drum engine marked with the step of its line, and the engine holds it until that step, so the figure changes exactly there. The rest of the page changes within a twentieth of a second before it */
const FUNITS=[1,2,3,4,8],CHLOOK=.05,FORMMAX=64;
let chMode=0,lineK=1,fUnit=4,FORMP=[0],fOrg=0,fCap=0,fillK=0,plWant=-1,plWantAt=0,rngAt=null,fillFor=null,fPadSeen=null,fmPage=0;
const chRun=()=>!!(ctx&&playing&&ctx.state==='running'&&fbCur),chStep=look=>beatPos(ctx.currentTime+(look||0))*hpNow()*4,padSteps=()=>16*fUnit,formAt=k=>{const n=FORMP.length;return Math.min(FORMP[((k%n)+n)%n]|0,PL.length-1)};
function plGo(i,at){rngAt=at;plGoto(i);paintPlaces()}
/* the fills: a beat, or half a bar, before a change. 1 skin, 2 wood, 3 snare; the shaker rests */
const FILLS=[null,[{3:[1,2,2,3]},{3:[2,0,2,2]},{2:[2,2,0,0],1:[0,0,2,3]},{3:[2,2,0,0],1:[0,0,2,2]},{3:[0,2,0,3]}],
  [{3:[2,0,2,0,2,2,2,3]},{3:[2,2,0,0,0,0,0,0],2:[0,0,2,2,0,0,0,0],1:[0,0,0,0,2,2,2,3]},{3:[2,0,0,2,0,0,2,0],1:[0,0,0,0,0,0,0,2]},{3:[1,1,1,2,2,2,3,3]},{3:[0,0,2,0,2,2,0,3],1:[2,0,0,2,0,0,0,0]}]];
function fillPlan(at){if(!fillK||!rngPost||fillFor===at)return;fillFor=at;const set=FILLS[fillK],f=set[Math.floor(Math.random()*set.length)];rngPost({fill:{from:at-(fillK===1?4:8),to:at,rows:f}})}
function fillCancel(){if(fillFor!=null&&rngPost)rngPost({fill:0});fillFor=null}
/* a touch on a scene's button */
function plAsk(i){plSeg=null;if(!PL[i])return;
  if(i===plI){if(plWant>=0){plWant=-1;fillCancel();paintPlaces()}return}          /* the scene you are in: a waiting change is called off */
  if(!chRun()||(lineK===0&&!fCap)||plWant===i){plWant=-1;fillCancel();plGo(i,null);return}   /* at once: nothing playing, set so, or a second touch on the one that waits */
  const s=chStep(),P=(lineK===2||fCap)?padSteps():16,o=(lineK===2||fCap)?fOrg:0;let line=o+(Math.floor((s-o)/P)+1)*P;if(line-s<.06*fbCur*hpNow()*4)line+=P;
  if(plWant>=0)fillCancel();plWant=i;plWantAt=line;fillPlan(line);paintPlaces()}
function capStart(){if(fCap||!chRun())return;const s=chStep();fOrg=(Math.floor(s/16)+1)*16;FORMP=[];fCap=1;plWant=-1;fmPage=0;paintOut();touch()}
function capStop(){if(!fCap)return;fCap=0;if(!FORMP.length){FORMP=[plI];fOrg=Math.floor(chRun()?chStep()/16:0)*16}chMode=1;plRoam=0;fPadSeen=chRun()?Math.floor((chStep(CHLOOK)-fOrg)/padSteps()):null;paintCtl();paintOut();touch()}
function chTick(){const run=chRun();
  if(plWant>=0){if(!run){const j=plWant;plWant=-1;plGo(j,null)}else if(chStep(CHLOOK)>=plWantAt){const j=plWant,at=plWantAt;plWant=-1;plGo(j,at)}}
  if(fCap){if(!run){capStop()}else{const k=Math.floor((chStep()-fOrg)/padSteps());while(FORMP.length<=k&&FORMP.length<FORMMAX)FORMP.push(plI);if(k>=FORMMAX)capStop()}}
  else if(chMode===1&&run&&plWant<0){const P=padSteps(),k=Math.floor((chStep(CHLOOK)-fOrg)/P);
    if(k!==fPadSeen){const first=fPadSeen==null;fPadSeen=k;if(!first){const want=formAt(k);if(want!==plI&&PL[want])plGo(want,fOrg+k*P)}}
    if(fillK&&formAt(k+1)!==formAt(k))fillPlan(fOrg+(k+1)*P)}
  else if(chMode!==1)fPadSeen=null;
  if(chMode===2&&!fCap)plTick();else plSeg=null}
function paintPlaces(){if(!PL.length)PL=[plTake()];const want=PL.length+'|'+plI+'|'+plWant;
  for(const[id,full]of[['places',1],['fplaces',0]]){const box=$(id);if(!box||box.dataset.k===want)continue;box.dataset.k=want;box.textContent='';
    const mk=(t,lab,fn,on,wait)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-label',lab);if(on!=null)b.setAttribute('aria-pressed',on);if(wait)b.className='wait';b.addEventListener('click',fn);box.appendChild(b)};
    PL.forEach((q,i)=>mk(full&&!i?'Scene 1':String(i+1),'Scene '+(i+1)+(i===plWant?', waiting for the line':''),()=>plAsk(i),i===plI,i===plWant));
    if(full){if(PL.length<4)mk('+','Keep how everything is set now as a new scene',plAdd);if(PL.length>1)mk('\u00d7','Forget this scene',plDrop)}}}
/* the form's pads: four to a line, sixteen to a page. A touch on a pad gives it the next scene; a touch on the dashed pad after the last adds one */
const fmv=$('fmc'),FMX0=30,FMGAP=6;
function fmDraw(run){if(winOpen!=='form')return;const cv=fmv,r=cv.getBoundingClientRect();if(r.width<2)return;const dp=Math.min(3,window.devicePixelRatio||1),w=Math.round(r.width*dp),h=Math.round(r.height*dp);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
  const c=cv.getContext('2d'),W=r.width,H=r.height,pw=(W-FMX0-3*FMGAP)/4,ph=(H-3*FMGAP)/4,n=FORMP.length,pages=Math.ceil(Math.min(FORMMAX,n+1)/16);if(fmPage>=pages)fmPage=pages-1;
  c.setTransform(dp,0,0,dp,0,0);c.globalAlpha=1;c.fillStyle=C.paper||'#fff';c.fillRect(0,0,W,H);
  const live=!!run&&chRun()&&(chMode===1||fCap),cur=live?(fCap?Math.floor((chStep()-fOrg)/padSteps()):(((Math.floor((chStep()-fOrg)/padSteps())%n)+n)%n)):-1;
  c.textBaseline='middle';
  for(let l=0;l<4;l++){const y=l*(ph+FMGAP),i0=fmPage*16+l*4;if(i0>n||i0>=FORMMAX)break;
    c.fillStyle=C.dim;c.font='11px '+C.mono;c.textAlign='left';c.fillText(String(i0*fUnit+1),2,y+ph/2);
    for(let k=0;k<4;k++){const i=i0+k;if(i>n||i>=FORMMAX)break;const x=FMX0+k*(pw+FMGAP);
      if(i===n){if(fCap)break;c.setLineDash([4,4]);c.lineWidth=1;c.strokeStyle=C.dim;c.strokeRect(x+.5,y+.5,pw-1,ph-1);c.setLineDash([]);c.fillStyle=C.dim;c.font='18px '+C.mono;c.textAlign='center';c.fillText('+',x+pw/2,y+ph/2);break}
      const v=Math.min(FORMP[i]|0,PL.length-1),on=i===cur,hh=(.46+.54*v/3)*(ph-2);
      c.fillStyle=on?C.free:C.ink;c.fillRect(x+1,y+ph-1-hh,pw-2,hh);c.lineWidth=on?3:1;c.strokeStyle=on?C.free:C.ink;c.strokeRect(x+(on?1.5:.5),y+(on?1.5:.5),pw-(on?3:1),ph-(on?3:1));
      c.fillStyle=C.paper||'#fff';c.font='bold 15px '+C.mono;c.textAlign='left';c.fillText(String(v+1),x+7,y+ph-11)}}}
fmv.addEventListener('pointerdown',ev=>{ev.preventDefault();if(fCap)return;const r=fmv.getBoundingClientRect(),pw=(r.width-FMX0-3*FMGAP)/4,ph=(r.height-3*FMGAP)/4,x=ev.clientX-r.left-FMX0,y=ev.clientY-r.top;if(x<-FMGAP/2)return;
  const k=clamp(Math.floor((x+FMGAP/2)/(pw+FMGAP)),0,3),l=clamp(Math.floor((y+FMGAP/2)/(ph+FMGAP)),0,3),i=fmPage*16+l*4+k,n=FORMP.length;
  if(i<n)FORMP[i]=(Math.min(FORMP[i]|0,PL.length-1)+1)%PL.length;else if(i===n&&n<FORMMAX)FORMP.push(FORMP[n-1]|0);else return;paintOut();touch()});
$('fm-less').addEventListener('click',()=>{if(fCap||FORMP.length<2)return;FORMP.pop();paintOut();touch()});
$('fm-cap').addEventListener('click',()=>{if(fCap)capStop();else capStart()});
"""
s=s[:_a]+FORMJS+s[_b:]
rep("function rngTick(){plTick();if(!rngPost)return;","function rngTick(){chTick();if(!rngPost){rngAt=null;return}")
rep("if(key===rngKey)return;rngKey=key;rngPost({fig:fr,p:q});","if(key===rngKey){rngAt=null;return}rngKey=key;rngPost(rngAt!=null?{fig:fr,p:q,at:rngAt}:{fig:fr,p:q});rngAt=null;")
# Roam throws exactly on its line too, and a fill can come before it
rep("seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+.03)*hpNow())/(4*u)),","seg=Math.floor(Math.max(0,beatPos(ctx.currentTime+CHLOOK)*hpNow())/(4*u)),")
rep("if(plSeg==null||plSeg-seg>hi){plSeg=seg+stay();return}if(seg<plSeg)return;plSeg=seg+stay();let j=Math.floor(Math.random()*(PL.length-1));if(j>=plI)j++;plGoto(j)}",
    "if(plSeg==null||plSeg-seg>hi){plSeg=seg+stay();fillPlan(plSeg*16*u);return}if(seg<plSeg)return;const at=plSeg*16*u;plSeg=seg+stay();fillPlan(plSeg*16*u);let j=Math.floor(Math.random()*(PL.length-1));if(j>=plI)j++;plGo(j,at)}")
rep("function plDrop(){if(PL.length<2)return;PL.splice(plI,1);","function plDrop(){if(PL.length<2)return;{const o=plI;FORMP=FORMP.map(v=>v>o?v-1:v);plWant=-1}PL.splice(plI,1);")
rep("figDraw(run);kitPic(run);edDraw(run);","figDraw(run);kitPic(run);edDraw(run);fmDraw(run);")
rep("'rings','kit','edit','takes'];","'rings','kit','edit','form','takes'];")
rep('<button type="button" id="b-edit" data-win="edit"','<button type="button" id="b-form" data-win="form" aria-pressed="false" aria-controls="w-form">Form</button><button type="button" id="b-edit" data-win="edit"')
rep("#b-edit{display:none!important}","#b-edit,#b-form{display:none!important}#w-form{max-height:76vh;max-height:76dvh}\n"
    "#fmc{display:block;width:100%;height:200px;margin-top:8px;touch-action:none;cursor:pointer;-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}#fmrow{margin-top:8px}#fmpagec[hidden],#fmpagec button[hidden],#roamrow[hidden],#linerow[hidden],#ednotec[hidden],#ednotec button[hidden]{display:none}#fm-t{margin-top:6px;font-size:13px}\n"
    "#ednotec{margin-top:8px}#ednotec button{padding:6px 5px;min-width:0}\n"
    ".wait{animation:waitb .5s steps(2,start) infinite}@keyframes waitb{50%{opacity:.2}}@media (prefers-reduced-motion:reduce){.wait{animation:none;outline:3px dashed currentColor;outline-offset:-5px}}")
# the Roam button under the figure now opens the Form window and says how scenes are changing
rep("$('rroam').addEventListener('click',()=>{if(plRoam){roamLast=plRoam;plRoam=0}else plRoam=roamLast||2;plSeg=null;rngPaint();paintCtl();touch()});","$('rroam').addEventListener('click',()=>$('b-form').click());")
rep("setT($('rroam'),ROAMS[plRoam]?'Roam '+ROAMS[plRoam]:'Roam off');$('rroam').setAttribute('aria-pressed',!!ROAMS[plRoam]);","setT($('rroam'),fCap?'Capturing':chMode===1?'Form':chMode===2?'Roam '+ROAMS[plRoam]:'By hand');$('rroam').setAttribute('aria-pressed',winOpen==='form');")
rep('<button type="button" id="rroam" aria-pressed="false">Roam off</button>','<button type="button" id="rroam" aria-pressed="false" aria-controls="w-form">By hand</button>')
# Roam's numbers go to the Form window
_n=len(s); s=_re.sub(r'<div class="brow"><span id="roam-l">Roam, bars</span>.*?whole fours for 8, 16 and 32\.</p>\n','',s,count=1,flags=_re.S); assert len(s)<_n
rep("chips('roamc',ROAMS.slice(1),x=>String(x),()=>(plRoam||roamLast)-1,i=>{plRoam=roamLast=i+1;plSeg=null;rngPaint()}),",
    "chips('roamc',ROAMS.slice(1),x=>String(x),()=>(plRoam||roamLast)-1,i=>{plRoam=roamLast=i+1;chMode=2;plSeg=null;paintOut()}),"
    "chips('chmodec',['By hand','The form','Roam'],x=>x,()=>chMode,i=>{if(fCap)capStop();chMode=i;plRoam=i===2?(roamLast||2):0;plSeg=null;fPadSeen=null;if(i!==0&&plWant>=0){plWant=-1;fillCancel()}paintOut()}),"
    "chips('linec',['At once','The next bar','The next pad'],x=>x,()=>lineK,i=>{lineK=i}),chips('funitc',FUNITS,x=>String(x),()=>FUNITS.indexOf(fUnit),i=>{fUnit=FUNITS[i];fPadSeen=null;paintOut()}),"
    "chips('fillc',['Off','A beat','Half a bar'],x=>x,()=>fillK,i=>{fillK=i;if(!i)fillCancel()}),chips('fmpagec',['1','2','3','4'],x=>x,()=>fmPage,i=>{fmPage=i}),"
    "chips('ednotec',[1,2,3,4,5,6,7,8,9],x=>String(x),()=>edNote-1,i=>{edNote=i+1;if(rngPost)rngPost({tap:5,x:i})}),")
rep('<section class="win" id="w-edit" hidden aria-label="Edit a row">',
    '<section class="win" id="w-form" hidden aria-label="Form">\n'
    '<div class="win-h"><span>Form</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="form">Close</button></div>\n'
    '<div class="brow"><span id="chm-l">Scenes change</span><div class="chips" id="chmodec" role="group" aria-labelledby="chm-l"></div></div>\n'
    '<p class="dim hint">By hand: you touch a scene and it waits for the line, its button blinking until then. The form: the pads below say which scene plays when, and the form goes round. Roam: thrown to another scene by chance, as before, now exactly on a bar line.</p>\n'
    '<div class="brow"><span id="fgo-l">Go to scene</span><span class="cbtn" id="fplaces" role="group" aria-labelledby="fgo-l"></span></div>\n'
    '<p class="dim hint">The same buttons as under the figure. A second touch on a scene that is waiting sends it at once; a touch on the scene you are in calls the wait off. With nothing playing a change is at once.</p>\n'
    '<canvas id="fmc" role="img" aria-label="The form as pads, four to a line. Each pad holds a scene for a number of bars. Touch a pad to give it the next scene."></canvas>\n'
    '<div class="pm" id="fmrow"><span class="chips" id="fmpagec" role="group" aria-label="Which sixteen pads"></span><span class="cbtn"><button type="button" id="fm-cap" aria-pressed="false">Capture</button><button type="button" id="fm-less">\u2212 pad</button></span></div>\n'
    '<p class="dim" id="fm-t"></p>\n'
    '<p class="dim hint">Each pad is a stretch of bars and holds a scene: the number in it, and the taller the column the higher the number. Touch a pad and it takes the next scene. Touch the dashed pad after the last to add one; \u2212 pad takes the last away. The number at the left of a line is the bar its first pad starts on. With The form chosen the pads are played in order and round again, and the one being played is outlined; a scene comes in exactly at its pad\'s first beat. Capture writes the form for you: press it, change scenes by hand, and each change lands on a pad\'s edge and is written down, a pad at a time, starting from the next bar. Press it again to stop, and what you played goes round.</p>\n'
    '<div class="brow"><span id="fu-l">A pad is, bars</span><div class="chips" id="funitc" role="group" aria-labelledby="fu-l"></div></div>\n'
    '<div class="brow" id="linerow"><span id="line-l">By hand, a change waits for</span><div class="chips" id="linec" role="group" aria-labelledby="line-l"></div></div>\n'
    '<div class="brow"><span id="fill-l">Fill</span><div class="chips" id="fillc" role="group" aria-labelledby="fill-l"></div></div>\n'
    '<p class="dim hint">A fill is a short run on the snare, the skin and the wood in the last beat, or the last half bar, before a change of scene, drawn afresh each time from five of each length. The shaker rests for it and the kick goes on. It comes before a change by hand, by the form or by Roam.</p>\n'
    '<div class="brow" id="roamrow"><span id="roam-l">Roam, bars</span><div class="chips" id="roamc" role="group" aria-labelledby="roam-l"></div></div>\n'
    '<p class="dim hint">How long Roam stays in a scene. 3 and 4 are exact. The others are drawn afresh each time, between half and one and a half times the number, in whole threes for 6, 12 and 24 and in whole fours for 8, 16 and 32.</p>\n'
    '</section>\n<section class="win" id="w-edit" hidden aria-label="Edit a row">')
rep("$('ed-back').disabled=!FIGH.length;","$('ed-back').disabled=!FIGH.length;\n"
    "      {const pgs=Math.ceil(Math.min(FORMMAX,FORMP.length+1)/16);if(fmPage>=pgs)fmPage=pgs-1;$('fmpagec').hidden=pgs<2;[...$('fmpagec').children].forEach((b,i)=>{b.hidden=i>=pgs;b.textContent=(i*16+1)+'\\u2013'+(i*16+16);b.setAttribute('aria-pressed',i===fmPage)});\n"
    "        setT($('fm-t'),fCap?'Capturing: '+FORMP.length+(FORMP.length===1?' pad':' pads')+' so far. Change scenes by hand; press Stop when done.':FORMP.length+(FORMP.length===1?' pad':' pads')+' of '+fUnit+(fUnit===1?' bar':' bars')+': '+FORMP.length*fUnit+' bars'+(chMode===1?', going round.':'. Choose The form to play it.'));\n"
    "        setT($('fm-cap'),fCap?'Stop':'Capture');$('fm-cap').setAttribute('aria-pressed',!!fCap);$('fm-less').disabled=!!fCap||FORMP.length<2;$('roamrow').hidden=chMode!==2;$('linerow').hidden=chMode!==0;\n"
    "        const nb=bassNotes(),ec=$('ednotec');ec.hidden=edQ!==7;if(edNote>nb.length)edNote=nb.length;[...ec.children].forEach((b,i)=>{b.hidden=i>=nb.length;if(i<nb.length)b.textContent=String(Math.round(nb[i]))})}")
rep("r3v:2,roamN:ROAMS[plRoam],","r3v:2,chMode,lineK,fUnit,FORMP,fillK,edNote,roamN:ROAMS[plRoam],")
rep("roamLast=Number.isInteger(s.roamLast)&&s.roamLast>0&&s.roamLast<ROAMS.length?s.roamLast:(plRoam||2);",
    "roamLast=Number.isInteger(s.roamLast)&&s.roamLast>0&&s.roamLast<ROAMS.length?s.roamLast:(plRoam||2);\n"
    "    chMode='chMode' in s?Math.round(num('chMode',0,2,0)):(plRoam?2:0);if(chMode!==2)plRoam=0;else if(!plRoam)plRoam=roamLast;lineK=Math.round(num('lineK',0,2,lineK));if(FUNITS.includes(s.fUnit))fUnit=s.fUnit;fillK=Math.round(num('fillK',0,2,fillK));edNote=Math.round(num('edNote',1,9,edNote));\n"
    "    if(Array.isArray(s.FORMP)&&s.FORMP.length&&s.FORMP.length<=FORMMAX&&s.FORMP.every(v=>Number.isInteger(v)&&v>=0&&v<4))FORMP=s.FORMP.slice();")
# ---- the row editor: a touch steps a pad through ghost, hit, accent, nothing; the bass has a button for each note ----
_a=s.index("/* the first change a touch makes keeps the figure for Back;"); _b=s.index("$('ed-clear').addEventListener('click'",_a)
s=s[:_a]+r"""/* a touch on a pad is one change and one entry for Back: nothing, a ghost, a hit, an accent, nothing (the kick has no ghost). In the bass a touch puts the note chosen above, or takes it away if it is there already.
   In the kick's row with Floor on, the four first become the figure's own row */
let edNote=1;
const edAt=ev=>{const r=ecv.getBoundingClientRect(),pw=(r.width-EDX0-3*EDGAP)/4,ph=(r.height-3*EDGAP)/4,x=ev.clientX-r.left-EDX0,y=ev.clientY-r.top;if(x<-EDGAP/2)return-1;
  const c=clamp(Math.floor((x+EDGAP/2)/(pw+EDGAP)),0,3),l=clamp(Math.floor((y+EDGAP/2)/(ph+EDGAP)),0,3),i=edPage*16+l*4+c;return i<edRow().length?i:-1};
ecv.addEventListener('pointerdown',ev=>{ev.preventDefault();const i=edAt(ev);if(i<0)return;figKeep();figEdited=true;if(!edQ&&kFour){FIG.r[0]=K4.slice();FIG.p[0]=K4P.slice();kFour=0;paintCtl()}
  const row=FIG.r[edQ],was=row[i];let v;if(edQ===7){const nb=bassNotes().length;edNote=clamp(edNote,1,nb);v=was===edNote?0:edNote}else v=edQ?(was+1)%4:[2,0,3,0][was];row[i]=v;
  /* what is put down is heard there and then, unless the figure is playing, when it is heard as it comes round; a bass note is always heard */
  if(v&&rngPost&&edQ!==6&&(edQ===7||!playing))rngPost({tap:edQ<5?edQ:edQ===5?6:5,x:v-1});rngKey='';paintOut();touch()});
"""+s[_b:]
rep("let edQ=3,edPage=0,edDrag=null;const edLast=[2,2,2,2,2,3,2],ecv=$('edc'),","let edQ=3,edPage=0;const ecv=$('edc'),")
rep("function edOpen(q,i){edQ=q;edPage=Math.floor(i/16);edDrag=null;setWin('edit');","function edOpen(q,i){edQ=q;edPage=Math.floor(i/16);setWin('edit');")
rep('<canvas id="edc" role="img" aria-label="The row as pads, four to a line, a line for each beat. Touch a pad to put a hit there or take it away; slide up or down on it for how strong."></canvas>',
    '<div class="chips" id="ednotec" role="group" aria-label="The bass note that a touch puts down, in Hz"></div>\n<canvas id="edc" role="img" aria-label="The row as pads, four to a line, a line for each beat. Each touch on a pad is one change: a ghost, a hit, an accent, nothing."></canvas>')
rep("Touch a pad to put a hit there. Touch a hit to take it away. Slide up or down on a pad for how strong: a ghost, a hit, an accent, and all the way down is nothing. In the bass the slide is the pitch, and you hear it as you go.","Each touch on a pad is one change: the first makes a ghost, the second a hit, the third an accent, and the fourth takes it away (the kick has no ghost). In the bass, the buttons above the pads are its notes in Hz, low to high: choose one and touch a pad to put it there, or touch a pad that already has it to take it away.")
rep("Touch a lane and its row opens as sixteen big pads, a beat to a line: touch a pad to put a hit there or take it away, and slide up or down on it for how strong.","Touch a lane and its row opens as sixteen big pads, a beat to a line. Each touch on a pad is one change: a ghost, a hit, an accent, nothing.")
rep("On the bass\'s pads a slide up or down changes the pitch, and you hear it as you slide. ","The bass\'s pads take the note chosen from the buttons above them. ")
rep("The origin is part of a scene: where it is, and whether it stays still, circles, drifts or follows the path, so a change of scene is a change of chord as well. With Roam on, the piece is thrown to another scene on a bar line, and stays in each for about as many bars as Roam says.","The origin is part of a scene: where it is, and whether it stays still, circles, drifts or follows the path, so a change of scene is a change of chord as well. A scene you touch waits for the line before it comes in. The button at the end of that row opens the Form window, where the order of scenes can be written on pads, captured from what you play, or left to Roam, and where a fill before each change can be turned on.")
rep("Clear empties the row. Back undoes the last touch.</p>","Clear empties the row. Back undoes the last touch.</p>")
# ---------------- no hiss; a scene holds its tones, its notes and its head; the band's odds ----------------
rep("rev=true,hiss=true,hissLvl=.5","rev=true,hiss=false,hissLvl=.5")
rep("const hissGain=()=>hiss?.064*hissLvl*hissLvl:0;","const hissGain=()=>0;   /* this page has no hiss */")
rep("hiss=s.hiss!==false;","hiss=false;")
rep('<label class="chk"><input type="checkbox" id="hiss" checked> Hiss</label>','<label class="chk" style="display:none"><input type="checkbox" id="hiss"> Hiss</label>')
rep("#b-edit,#b-form{display:none!important}","#b-edit,#b-form,label[for=hiss-lvl],#hiss-lvl,#hiss-lvl-o{display:none!important}")
rep("const plTake=()=>({ox,oy,orgMode,orgN,",
    "const plPath=a=>a.map(q=>({t:+q.t.toFixed(3),x:+q.x.toFixed(4),y:+q.y.toFixed(4)})),plPathIn=a=>a.slice(0,800).map(p=>({t:+p.t||0,x:clamp(+p.x||0,0,1),y:clamp(+p.y||0,0,1)}));\n"
    "const plTake=()=>({dots:dots.map(d=>({c:d.c,r:d.r,vol:d.vol,k:d.k,sg:d.sg})),depth,wander,resetN,wave,fm,fmr,wob,wobr,equal,notePrev,nFlip,space,hx:+hx.toFixed(4),hy:+hy.toFixed(4),ha:+ha.toFixed(4),face,headMode,headN,ancX:+ancX.toFixed(4),ancY:+ancY.toFixed(4),path:plPath(path),orgPath:plPath(orgPath),ox,oy,orgMode,orgN,")
rep("  /* the origin goes to where the scene has it, and travels as the scene has it travel: still, round its circle, on its drift, or along the path */\n  if(Number.isInteger(q.ox)&&Number.isInteger(q.oy)){",
    "  /* the notes: the set, Western tuning or not, the second set and how often the two change places */\n"
    "  const full=Array.isArray(q.dots)&&Number.isInteger(q.noteSet)&&!!SETS[q.noteSet];\n"
    "  if(full){noteSet=q.noteSet;RAT=SETS[noteSet][1];NC=RAT.length;if(typeof q.equal==='boolean')equal=q.equal;notePrev=Number.isInteger(q.notePrev)&&SETS[q.notePrev]?q.notePrev:-1;nFlip=ix(q.nFlip,FLIPS,nFlip);flipSeg=null}\n"
    "  if(Array.isArray(q.orgPath)&&!orgRec)orgPath=plPathIn(q.orgPath);\n"
    "  /* the origin goes to where the scene has it, and travels as the scene has it travel: still, round its circle, on its drift, or along the path */\n  if(Number.isInteger(q.ox)&&Number.isInteger(q.oy)){")
rep("  if(figOk(q.fig))FIG=JSON.parse(JSON.stringify(q.fig));if(q.kFour===0||q.kFour===1)kFour=q.kFour;",
    "  /* the tones: which there are, where, how loud, and how they are made. The old ones fade out as the new ones fade in */\n"
    "  if(full){try{drags.clear()}catch(e){}for(const d of dots)detach(d);dots=q.dots.slice(0,24).map(d=>mkDot(d.c,d.r,d.vol,d.k,d.sg));\n"
    "    depth=n(q.depth,depth,0,1);wander=n(q.wander,wander,0,1);if(RESETS.includes(q.resetN))resetN=q.resetN;if(WAVES.some(w=>w[0]===q.wave))wave=q.wave;fm=n(q.fm,fm,0,1);fmr=ix(q.fmr,FMR,fmr);wob=n(q.wob,wob,0,1);{const w0=wobr;wobr=ix(q.wobr,WOBR,wobr);if(ctx&&wobr!==w0)wobStart(ctx.currentTime+.03)}nextResetK=0;\n"
    "    if(ctx){const T=ctx.currentTime+.03;for(const d of dots)attach(d,T)}paintList()}\n"
    "  /* the head: whether it is there, where, which way it faces, how it travels, and its path */\n"
    "  if(typeof q.hx==='number'&&typeof q.hy==='number'&&!rec){if(typeof q.space==='boolean')space=q.space;hx=clamp(q.hx,0,1);hy=clamp(q.hy,0,1);ha=n(q.ha,ha,-1e4,1e4);if(typeof q.face==='boolean')face=q.face;if(HEADS.some(h=>h[0]===q.headMode))headMode=q.headMode;if(HEADNS.includes(q.headN))headN=q.headN;if(Array.isArray(q.path))path=plPathIn(q.path);headSet();if(typeof q.ancX==='number'&&typeof q.ancY==='number'){ancX=clamp(q.ancX,0,1);ancY=clamp(q.ancY,0,1)}}\n"
    "  if(figOk(q.fig))FIG=JSON.parse(JSON.stringify(q.fig));if(q.kFour===0||q.kFour===1)kFour=q.kFour;")
rep("a scene is the figure and the origin together with how the kick, the snare, the guitars, the levels and the notes are set.","a scene is everything that makes a section: the figure; the tones (which there are, where, how loud, their wave, swell, wander and FM); the notes (the set, Western tuning, the second set and its Change); the origin and the head, each with where it is, how it travels and its own path; and how the kick, the snare, the guitars and the levels are set. The base, and so the tempo, is the same in every scene.")
rep("Sometimes a second bar follows with one thing changed. The other four are the figures as they were.","Sometimes a second bar follows with one thing changed. The band is drawn the same way: the stab is likeliest on every beat, four on the floor, and the guitars likeliest on the offbeats, the skank; Stray at nothing gives exactly those. The other four are the figures as they were.")
# ---------------- Ring: how long the guitar strings ring before the hand stops them ----------------
# At the top the strings ring on as they always did. Below it, a string rings as before for a while after each pick (0.03 s at the bottom of the slider, 3 s just under the top) and is then stopped, fading in about a twentieth of a second.
rep("this.ring=null;this.tw=0;","this.ring=null;this.tw=0;this.rg=1;this.holdS=Infinity;")
rep("if(o.p.tw!=null&&o.p.tw!==this.tw){","if(o.p.rg!=null){this.rg=Math.max(0,Math.min(1,+o.p.rg));this.holdS=this.rg>=.995?Infinity:this.sr*.03*Math.pow(100,this.rg)}if(o.p.tw!=null&&o.p.tw!==this.tw){")
rep("s.z=b[(w-N-1)&M];s.pk=1}","s.z=b[(w-N-1)&M];s.pk=1;s.age=0}")
rep("if(!s)s=a[i]={b:new Float32Array(8192),w:0,z:0,fc:q[0],pk:0,j:0};","if(!s)s=a[i]={b:new Float32Array(8192),w:0,z:0,fc:q[0],pk:0,j:0,age:1e9};")
rep("s.rho=Math.pow(10,-3/(s.f*(6-1.5*this.tw)));","s.rho=Math.pow(10,-3/(s.f*(6-1.5*this.tw)));s.rhoD=Math.pow(10,-3/(s.f*.045));")
rep("rho=s.rho,vol=s.vol*.4,ft=s.f;let w=s.w,z=s.z,fc=s.fc,pk=s.pk;","rho=s.rho,rhoD=s.rhoD,hold=this.holdS,vol=s.vol*.4,ft=s.f;let w=s.w,z=s.z,fc=s.fc,pk=s.pk,age=s.age;")
rep("y=rho*(v+(z-v)*sh);","y=(age<hold?rho:rhoD)*(v+(z-v)*sh);age++;")
rep("s.w=w&M;s.z=z;s.fc=fc;s.pk=pk;if(pk<=1e-5)","s.w=w&M;s.z=z;s.fc=fc;s.pk=pk;s.age=age;if(pk<=1e-5)")
rep("let gTw=0,gTrem=0,","let gRing=1;const ringSecs=()=>gRing>=.995?Infinity:.03*Math.pow(100,gRing);\nlet gTw=0,gTrem=0,")
rep("const key=on+'|'+gTw.toFixed(3)+'|'","const key=on+'|'+gTw.toFixed(3)+'|'+gRing.toFixed(3)+'|'")
rep("strPost({p:{on,cents:gCents(),gper:2,tw:gTw},","strPost({p:{on,cents:gCents(),gper:2,tw:gTw,rg:gRing},")
rep('  <label for="g-tw">Twang</label>','  <label for="g-ring">Ring</label><input id="g-ring" type="range" min="0" max="1000" step="1"><output id="g-ring-o" for="g-ring"></output>\n  <label for="g-tw">Twang</label>')
rep("slide('g-tw',x=>{gTw=x;strKey=''});","slide('g-ring',x=>{gRing=x;strKey=''});slide('g-tw',x=>{gTw=x;strKey=''});")
rep("['g-lvl',gLvl],['g-tw',gTw],","['g-lvl',gLvl],['g-ring',gRing],['g-tw',gTw],")
rep("setT($('g-tw-o'),pc(gTw));","setT($('g-tw-o'),pc(gTw));{const t=ringSecs();setT($('g-ring-o'),t===Infinity?'rings on':t<1?Math.round(t*1000)+' ms':t.toFixed(1)+' s')}")
rep("roamLast,snLvl,","roamLast,gRing,snLvl,")
rep("snLvl=num('snLvl',0,1,snLvl);","snLvl=num('snLvl',0,1,snLvl);gRing=num('gRing',0,1,gRing);")
rep("gTw=v.gTw||0;gTrem=v.gTrem||0;","gRing=1;gTw=v.gTw||0;gTrem=v.gTrem||0;")
rep("Try sets everything here to one of three places to start.","Ring is how long the strings ring after each pick before the hand stops them: at the top they ring on, as they always did; lower down they are cut short, down to a clipped chop at the bottom, which is what a skank wants. Try sets everything here to one of three places to start, and sets Ring back to the top.")
rep("depth,wander,resetN,wave,fm,fmr,wob,wobr,equal,notePrev,nFlip,space,","gRing,depth,wander,resetN,wave,fm,fmr,wob,wobr,equal,notePrev,nFlip,space,")
rep("gTw=n(q.gTw,gTw,0,1);gTrem=n(q.gTrem,gTrem,0,1);","gRing=n(q.gRing,gRing,0,1);gTw=n(q.gTw,gTw,0,1);gTrem=n(q.gTrem,gTrem,0,1);")
# ---------------- the stab from bell to bowl; Air in place of the guitars; a Bath button ----------------
# the stab: Length now reaches 8 s, with Shimmer and Soft
rep("sLenS=()=>.08*Math.pow(18.75,sLen),","sLenS=()=>.08*Math.pow(100,sLen),")
rep("let snLvl=.7;","let sShim=0,sSoft=0;   /* the stab's shimmer and how softly it is struck */\nlet gVoice=1,gCond=.85,gSpr=.5,gTune=.8,gDrone=.7,gBright=.25,airFirst=true;   /* what the Fuzz row plays: 1 the bar of Drift catch, 0 the strings; and the bar's own settings, as that page has them */\nlet snLvl=.7;")
rep("oct:sOct,len:+sLenS().toFixed(3),","oct:sOct,len:+sLenS().toFixed(3),shim:sShim,soft:sSoft,")
rep('<label for="m-slen">Length</label><input id="m-slen" type="range" min="0" max="1000" step="1"><output id="m-slen-o" for="m-slen"></output>',
    '<label for="m-slen">Length</label><input id="m-slen" type="range" min="0" max="1000" step="1"><output id="m-slen-o" for="m-slen"></output>\n'
    '  <label for="s-shim">Shimmer</label><input id="s-shim" type="range" min="0" max="1000" step="1"><output id="s-shim-o" for="s-shim"></output>\n'
    '  <label for="s-soft">Soft</label><input id="s-soft" type="range" min="0" max="1000" step="1"><output id="s-soft-o" for="s-soft"></output>')
rep("slide('r3-len',x=>{sLen=x});","slide('r3-len',x=>{sLen=x});slide('s-shim',x=>{sShim=x});slide('s-soft',x=>{sSoft=x});slide('g-cond',x=>{gCond=x});slide('g-spr',x=>{const v=2*x-1;gSpr=Math.abs(v)<.04?0:v});slide('g-tune',x=>{gTune=x});slide('g-drone',x=>{gDrone=x});slide('g-bright',x=>{gBright=x});")
rep("setT($('r3-len-o'),sLenS().toFixed(2)+' s');","setT($('r3-len-o'),sLenS().toFixed(2)+' s');$('s-shim').value=Math.round(sShim*1000);$('s-soft').value=Math.round(sSoft*1000);setT($('s-shim-o'),sShim<.005?'none':(.25+2.75*sShim).toFixed(1)+' a second');setT($('s-soft-o'),sSoft<.005?'none':Math.round(sSoft*100)+'%');\n"
    "      $('g-cond').value=Math.round(gCond*1000);$('g-spr').value=Math.round((gSpr+1)*500);$('g-tune').value=Math.round(gTune*1000);$('g-drone').value=Math.round(gDrone*1000);$('g-bright').value=Math.round(gBright*1000);setT($('g-cond-o'),Math.round(gCond*100)+'%');setT($('g-spr-o'),gSpr===0?'a click':(gSpr>0?'falls ':'rises ')+Math.round(Math.abs(gSpr)*100)+'%');setT($('g-tune-o'),gTune<=.5?Math.round(gTune*200)+'%':'full +'+Math.round((gTune-.5)*200)+'%');setT($('g-drone-o'),Math.round(gDrone*100)+'%');setT($('g-bright-o'),gBright>.995?'full':Math.round(gBright*100)+'%');{const c1=$('edrowbc').children[1];if(c1)c1.textContent=gVoice?'Catch':'Fuzz'}")
rep("roamLast,gRing,snLvl,","roamLast,sShim,sSoft,gVoice,gCond,gSpr,gTune,gDrone,gBright,gRing,snLvl,")
rep("snLvl=num('snLvl',0,1,snLvl);gRing=","if(!('sShim' in s)){if(typeof s.sLen==='number'){s.sLen*=.6365;sLen=clamp(s.sLen,0,1)}if(Array.isArray(s.PL))for(const q of s.PL)if(q&&typeof q.sLen==='number'&&q.sShim==null){q.sLen*=.6365;q.sShim=0}}sShim=num('sShim',0,1,sShim);sSoft=num('sSoft',0,1,sSoft);\n"
    "    /* a save from before the air: the air takes the strings' place, and the amplifier is turned down from fuzz unless it is the tones that are going through it */\n"
    "    airFirst=false;if('gVoice' in s)gVoice=s.gVoice?1:0;else{gVoice=1;if(gFeed===0)gGain=Math.min(gGain,.2)}gCond=num('gCond',0,1,gCond);gSpr=num('gSpr',-1,1,gSpr);gTune=num('gTune',0,1,gTune);gDrone=num('gDrone',0,1,gDrone);gBright=num('gBright',0,1,gBright);\n"
    "    snLvl=num('snLvl',0,1,snLvl);gRing=")
rep("const plTake=()=>({dots:","const plTake=()=>({sShim,sSoft,gVoice,gCond,gSpr,gTune,gDrone,gBright,dots:")
rep("gRing=n(q.gRing,gRing,0,1);gTw=n(q.gTw,gTw,0,1);","gRing=n(q.gRing,gRing,0,1);sShim=n(q.sShim,sShim,0,1);sSoft=n(q.sSoft,sSoft,0,1);if(q.gVoice===0||q.gVoice===1)gVoice=q.gVoice;gCond=n(q.gCond,gCond,0,1);gSpr=n(q.gSpr,gSpr,-1,1);gTune=n(q.gTune,gTune,0,1);gDrone=n(q.gDrone,gDrone,0,1);gBright=n(q.gBright,gBright,0,1);gTw=n(q.gTw,gTw,0,1);")
# the air: in the string engine a pick becomes a breath of noise into the string's own length, so the noise is tuned to the note
rep("this.ring=null;this.tw=0;this.rg=1;this.holdS=Infinity;","this.ring=null;this.tw=0;this.rg=1;this.holdS=Infinity;this.air=0;this.cur=null;this.old=null;this.nxt=null;this.xf=1;this.lv=0;")
rep("if(o.p.rg!=null){this.rg=","if(o.p.air!=null&&(o.p.air?1:0)!==this.air){this.air=o.p.air?1:0;this.fresh=true}if(o.p.rg!=null){this.rg=")
# Catch: the bar of Drift catch, read from a table the page makes, in the string engine's place. No string, no picks
rep("  set(o){if(o.clock)this.pend=o.clock;\n    if(o.p){if(o.p.on!=null){if(o.p.on&&!this.on)this.fresh=true;",
    "  set(o){if(o.clock)this.pend=o.clock;if(o.buf)this.nxt={L:o.buf.L,R:o.buf.R||o.buf.L,N:o.buf.L.length,at:o.buf.at};\n    if(o.p){if(o.p.on!=null){if(o.p.on&&!this.on)this.fresh=true;")
rep("    if(!this.clocked||!(this.fb>0)||!this.spec)return;",
    "    if(!this.clocked||!(this.fb>0))return;\n"
    "    /* Catch: one bar of sound, made by the page as a table the way Drift catch makes it, read round and round in time with the kick. A new table comes in just before the bar line it is meant for,\n"
    "       faded in over a thirtieth of a second, or at once when the page says so. The reading is Drift catch's own */\n"
    "    if(this.air){if(!this.cur&&this.nxt){this.cur=this.nxt;this.nxt=null;this.xf=1}if(!this.cur)return;\n"
    "      const turn=this.fb/4,XF=.03,dg=1/(XF*sr),kl=1-Math.exp(-1/(.02*sr)),want=this.on?1:0;if(!want&&this.lv<1e-4&&!this.nxt)return;\n"
    "      const rd=(b,N,x)=>{const i=Math.floor(x),f=x-i,a=b[(i-1+N)%N],c=b[i%N],d=b[(i+1)%N],e=b[(i+2)%N];return c+.5*f*(d-a+f*(2*a-5*c+4*d-e+f*(3*(c-d)+e-a)))};\n"
    "      for(let i=0;i<n;i++){const f=(t0+i/sr-this.tref)*turn,ph=f-Math.floor(f);\n"
    "        if(this.nxt&&(this.nxt.at==null||f>=this.nxt.at-XF*turn)){this.old=this.cur;this.cur=this.nxt;this.nxt=null;this.xf=0}\n"
    "        const c=this.cur;let l=rd(c.L,c.N,ph*c.N),r=rd(c.R,c.N,ph*c.N);\n"
    "        if(this.xf<1){const o=this.old,g=this.xf;l=l*g+rd(o.L,o.N,ph*o.N)*(1-g);r=r*g+rd(o.R,o.N,ph*o.N)*(1-g);this.xf=Math.min(1,g+dg);if(this.xf>=1)this.old=null}\n"
    "        this.lv+=kl*(want-this.lv);const lev=this.lv*1.6;L[i]=Math.tanh(l*1.3)/1.3*lev;R[i]=Math.tanh(r*1.3)/1.3*lev}\n"
    "      return}\n"
    "    if(!this.spec)return;")
rep("const key=on+'|'+gTw.toFixed(3)+'|'+gRing.toFixed(3)+'|'","const key=on+'|'+gVoice+'|'+gTw.toFixed(3)+'|'+gRing.toFixed(3)+'|'")
rep("tw:gTw,rg:gRing},","tw:gTw,rg:gRing,air:gVoice},")
rep("GSETS=[['Wall',{gFeed:0,","GSETS=[['Catch',{gVoice:1,gFeed:0,gGain:.3,gBlur:.5,gGlide:.2,gTone:.7}],['Wall',{gVoice:0,gFeed:0,")
rep("['Haze',{gFeed:0,","['Haze',{gVoice:0,gFeed:0,")
rep("['Twang',{gFeed:0,","['Twang',{gVoice:0,gFeed:0,")
rep("gRing=1;gTw=v.gTw||0;","gRing=1;if(v.gVoice!=null)gVoice=v.gVoice;if(v.gVoice===1){gCond=.85;gSpr=.5;gTune=.8;gDrone=.7;gBright=.25}gTw=v.gTw||0;")
rep('  <label for="g-ring">Ring</label>','  <label for="g-cond">Condense</label><input id="g-cond" type="range" min="0" max="1000" step="1"><output id="g-cond-o" for="g-cond"></output>\n  <label for="g-spr">Spread</label><input id="g-spr" type="range" min="0" max="1000" step="1"><output id="g-spr-o" for="g-spr"></output>\n  <label for="g-tune">Tuned</label><input id="g-tune" type="range" min="0" max="1000" step="1"><output id="g-tune-o" for="g-tune"></output>\n  <label for="g-drone">Drone</label><input id="g-drone" type="range" min="0" max="1000" step="1"><output id="g-drone-o" for="g-drone"></output>\n  <label for="g-bright">Bright</label><input id="g-bright" type="range" min="0" max="1000" step="1"><output id="g-bright-o" for="g-bright"></output>\n  <label for="g-ring">Ring</label>')
rep("Ring is how long the strings ring after each pick","Catch, the first Try button and what this row now plays unless you choose otherwise, is Drift catch itself: one bar of sound, pink noise with a ring at each tone on the square and its first harmonics, read round in time with the kick. The spectrum never changes; the Fuzz row says when its bands arrive. On a step of the row the middle bands arrive together and that is a hit; the rest of the bar is drone. A ghost gathers only the upper bands, an accent all but the lowest. The five sliders are that page\'s own. Condense is the share of each band that keeps to the steps. Spread is how long a hit takes to arrive: a click in the middle, falling like a struck skin to the right, rising like a drip to the left. Tuned is how much of the sound sits on the tones: its first half is the whole of Drift catch\'s slider, and past the middle the floor between the rings goes down, the rings narrow and the bands with no tone in them are turned down. Drone is how loud the parts that keep no step are. Bright is how much of the drone\'s top end is let through. The amplifier is still here, and Tones in still puts the tones through it. Wall, Haze and Twang bring the strings back, and Ring, Twang, Tremolo, Slap and Sampler are theirs. Ring is how long the strings ring after each pick")
rep("else c.fillText(q===3&&snKind===1?'Snap':FROWS[q],4,y);","else c.fillText(q===3&&snKind===1?'Snap':q===6&&gVoice?'Catch':FROWS[q],4,y);")
rep("setT($('ed-h'),(edQ===3&&snKind===1?'Snap':FROWS[edQ])","setT($('ed-h'),(edQ===3&&snKind===1?'Snap':edQ===6&&gVoice?'Catch':FROWS[edQ])")
# the C++ of a wasm string engine, if the page has one, is left alone: the air lives in the script engine only
# ---- Bath: a place to start from
rep("function capStart(){",
    "/* Bath: a place to start from. Where there is room it is made as a new scene, so the one you were in is kept. Slow, soft and consonant: the Thump on every beat, no snare, the shaker far back, sine tones on the root, the fifth and the third\n"
    "   swelling slowly, the stab as a bowl struck once in two bars, the low bass line, nothing through the amplifier, the room on. The tempo is the page's, not a scene's: it takes the division that brings the kick nearest 58 a minute */\n"
    "function bathTry(){if(PL.length<4){PL[plI]=plTake();PL.splice(plI+1,0,plTake());plI++}\n"
    "  const q=plTake(),tw=n=>new Array(n).fill(2),z=n=>new Array(n).fill(0),sh=z(16),st=z(32);for(let i=2;i<16;i+=4)sh[i]=1;st[0]=3;\n"
    "  Object.assign(q,{noteSet:0,equal:false,notePrev:-1,nFlip:0,dots:[{c:4,r:1,vol:.75,k:0,sg:0},{c:8,r:2,vol:.55,k:0,sg:0},{c:6,r:1,vol:.5,k:0,sg:0}],wave:'sine',depth:.6,wander:.15,fm:0,wob:0,tonesLvl:.75,ox:4,oy:0,orgMode:'still',\n"
    "    fig:{r:[[3].concat(z(15)),z(16),z(16),z(16),sh,st,z(16),BASS0.slice()],p:[tw(8),tw(8),tw(8),tw(8),tw(8),tw(16),tw(8),tw(16)]},\n"
    "    kFour:1,kKind:0,kOn:true,kLvl:.5,dLvl:.3,mGrit:0,mListen:.5,bLvl:.5,bOct:1,sLvl:.55,sLen:.85,sShim:.35,sSoft:.6,sOct:2,eLvl:.3,fz:false});\n"
    "  plWant=-1;plPut(q);{let best=div,bd=1e9;DIVS.forEach((d,i)=>{const e=Math.abs(base/d*60-58);if(e<bd){bd=e;best=i}});div=best;kHpb=1;kOct=1}\n"
    "  rev=true;$('rev').checked=true;if(ctx)wet.gain.setTargetAtTime(.6,ctx.currentTime,.15);paintPlaces();paintCtl();paintOut();touch()}\n"
    "$('try-bath').addEventListener('click',bathTry);\n"
    "function capStart(){")
_m=_re.search(r'(<section class="win" id="w-levels"[^>]*>\s*<div class="win-h">.*?</div>\n)',s,flags=_re.S); assert _m
s=s[:_m.end()]+'<div class="brow"><span id="try-l">Try</span><span class="cbtn"><button type="button" id="try-bath">Bath</button></span></div>\n<p class="dim hint">Bath sets a slow, soft place to start from: the Thump on every beat, no snare, the shaker far back, sine tones on the root, the fifth and the third, the stab as a bowl struck once in two bars, the low bass line, nothing through the amplifier, the room on. Where there is room it is made as a new scene, so the scene you were in is kept. It also slows the whole page to about 56 kicks a minute, because the tempo is not part of a scene.</p>\n'+s[_m.end():]
rep("Register/Length","Register/Length") if False else None
rep("if(figOld){FIG=figUp(figOld,SEV[sEvery]);figOld=null}","if(figOld){FIG=figUp(figOld,SEV[sEvery]);figOld=null}if(airFirst){gGain=.15;airFirst=false}")
rep("sOct=2,sLen=.6,","sOct=2,sLen=.382,")   # the same 0.46 s as before on the longer scale

# the stab's Register is called Octave, and its readout says where the chord's lowest note lands
rep('<label for="r3-oct">Register</label>','<label for="r3-oct">Octave</label>')
rep("SREG=['as the tones','low','middle','high']","SREG=['as the tones','from 110 Hz','from 220 Hz','from 440 Hz']")
rep(" Register is where the stab sits, whatever the base: as the tones, or the chord moved by whole octaves until its lowest tone is low (110 to 220 Hz), in the middle (220 to 440) or high (440 to 880)."," Octave is which octave the stab's chord sits in, whatever the base: as the tones, or the whole chord moved by octaves until its lowest note lands between 110 and 220 Hz, 220 and 440, or 440 and 880.")

# ---- the Fuzz row as the bar of Drift catch: that page's own table maker, and the handing over of tables ----
_CLIB=open('/home/claude/scripts/catchlib.js',encoding='utf-8').read()
_CB=r"""
/* The Fuzz row as the bar of Drift catch. The page makes each bar as a table, off the page thread where the browser allows it, and hands it to the row's engine: at once when what is sounding is not what
   the row and the settings now ask for, and otherwise ahead of the bar line it is meant for. A row of sixteen steps is one table; a longer row, or one that does not divide the bar, is a few, kept by. */
const CLib=catchLib();
const CLIBSRC='const L=('+catchLib.toString()+')();onmessage=e=>{const t=L.makeTable(e.data.o);postMessage({id:e.data.id,L:t.L,R:t.R},[t.L.buffer,t.R.buffer])};';
let cwk=null,cwkSeq=0;const cwkWait=new Map(),cwkDown=()=>{cwk=null;for(const f of Array.from(cwkWait.values()))f(null);cwkWait.clear()};
try{cwk=new Worker(URL.createObjectURL(new Blob([CLIBSRC],{type:'text/javascript'})));cwk.onmessage=e=>{const f=cwkWait.get(e.data.id);if(f){cwkWait.delete(e.data.id);f(e.data)}};cwk.onerror=cwkDown}catch(e){cwk=null}
const cbMk=o=>new Promise(res=>{const here=()=>setTimeout(()=>res(CLib.makeTable(o)),0);if(!cwk){here();return}
  const id=++cwkSeq;cwkWait.set(id,d=>d?res({L:d.L,R:d.R}):here());try{cwk.postMessage({id,o})}catch(e){cwkWait.delete(id);here();return}setTimeout(()=>{if(cwkWait.has(id))cwkDown()},5000)});
/* the row's steps in bar B, as Drift catch wants them: for each of its eight bands, the steps of sixteen on which the band arrives. A hit gathers the four middle bands, a ghost the upper two of those, an accent all but the lowest two */
const cbPat=B=>{const row=FIG.r[6],n=row.length,q=[0,0,0,0,0,0,0,0];for(let i=0;i<16;i++){const v=row[(((16*B+i)%n)+n)%n];if(v){const lo=v===1?5:v===2?3:2,hi=v===3?7:6;for(let b=lo;b<=hi;b++)q[b]|=1<<i}}return q};
const cbTones=()=>dots.filter(d=>!d.k).map(d=>[fOf(d)/base,d.vol]);
const cbKey=()=>{const fbk=(fbCur||fbeat())*hpNow();return[(4/fbk).toFixed(4),base.toFixed(2),gCond.toFixed(3),gSpr.toFixed(3),gTune.toFixed(3),gDrone.toFixed(3),gBright.toFixed(3),cbTones().map(q=>q[0].toFixed(4)+'x'+Math.round(q[1]*8)).join(' ')].join('|')};
/* Tuned: its first half is the whole of Drift catch's slider; past the middle it goes on where that stops. The two lowest bands are the kick's and the bass's here, so the lowest is left out and the next turned down */
const cbSpec=pat=>{const fbk=(fbCur||fbeat())*hpNow();return{pat,T:4/fbk,base,tones:cbTones(),cond:gCond,spread:gSpr,tune:Math.min(1,2*gTune),sharp:Math.max(0,2*gTune-1),drone:gDrone,bright:gBright,lev:[0,.4,1,1,1,1,1,1]}};
const cbTabs=new Map();let cbNow='',cbNextBar=-1e9,cbNextId='',cbAsk='';
function cbTab(pat){const id=cbKey()+'#'+pat.join(','),t=cbTabs.get(id);if(t)return Promise.resolve(t);return cbMk(cbSpec(pat)).then(r=>{const n={L:r.L,R:r.R,id};cbTabs.set(id,n);while(cbTabs.size>6)cbTabs.delete(cbTabs.keys().next().value);return n})}
function cbTick(run){if(!gVoice||!strPost||!ctx||!fz||gFeed===1)return;
  const barOf=()=>Math.floor(beatPos(ctx.currentTime)*hpNow()/4),B=barOf(),key=cbKey(),idOf=b=>key+'#'+cbPat(b).join(',');
  if(B>=cbNextBar&&cbNextId){cbNow=cbNextId;cbNextId='';cbNextBar=-1e9}
  const idB=idOf(B),idN=idOf(B+1);
  if(cbNow!==idB){if(cbAsk!==idB){cbAsk=idB;cbTab(cbPat(B)).then(t=>{if(cbAsk===idB)cbAsk='';if(t.id!==cbKey()+'#'+cbPat(barOf()).join(','))return;strPost({buf:{L:t.L,R:t.R}});cbNow=t.id;cbNextId='';cbNextBar=-1e9})}return}
  if(!run)return;
  const will=cbNextBar===B+1&&cbNextId?cbNextId:cbNow;
  if(will!==idN&&cbAsk!==idN){cbAsk=idN;cbTab(cbPat(B+1)).then(t=>{if(cbAsk===idN)cbAsk='';if(barOf()!==B||t.id!==cbKey()+'#'+cbPat(B+1).join(','))return;strPost({buf:{L:t.L,R:t.R,at:B+1}});cbNextBar=B+1;cbNextId=t.id})}}
"""
rep("gBright=.25,airFirst=true;   /* what the Fuzz row plays: 1 the bar of Drift catch, 0 the strings; and the bar's own settings, as that page has them */",
    "gBright=.25,airFirst=true;   /* what the Fuzz row plays: 1 the bar of Drift catch, 0 the strings; and the bar's own settings, as that page has them */\n"+_CLIB+"\n"+_CB)
rep("function strTick(run){flipTick(run);if(!strPost)return;","function strTick(run){flipTick(run);if(!strPost)return;cbTick(run);")
rep("strNode.connect(gIn);strPost=m=>strNode.port.postMessage(m)","strNode.connect(gIn);strPost=m=>strNode.port.postMessage(m);cbNow='';cbNextId=''")
rep("strNode.connect(gIn);strPost=m=>h.set(m)","strNode.connect(gIn);strPost=m=>h.set(m);cbNow='';cbNextId=''")
rep('<label for="m-soct">Register</label>','<label for="m-soct">Octave</label>')
rep("The stab is your tones struck as one bell-like chord, on the steps of its row in the figure.","The stab is your tones struck as one bell-like chord, on the steps of its row in the figure. Octave is which octave the chord sits in: as the tones, or with its lowest note from 110, 220 or 440 Hz. Length runs to 8 s. Shimmer gives every partial a twin a little higher, so the two beat slowly. Soft is a slower strike with less of the bell\'s clang.")
os.makedirs('/home/claude/drift-monotonous',exist_ok=True)
open('/home/claude/drift-monotonous/index.html','w',encoding='utf-8').write(s); print('built',len(s.encode()))
