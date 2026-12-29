# Drift fuzz: Drift catch (the square, tones, kick, and the bar that is caught), with every tone through one fuzz, a choice of note sets for the columns, and a just or piano tuning. Built from the Drift catch page.
import re
src='/home/claude/drift-catch/index.html'; p='/home/claude/drift-fuzz/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:90],s.count(a)); s=s.replace(a,b)
rep("cTune=.6,cDrone=1,cBright=.5,cEvery=0","cTune=.6,cDrone=.7,cBright=.4,cEvery=0")
# ---------------- notes and tuning ----------------
rep("const RAT=[[1,1],[6,5],[5,4],[4,3],[3,2],[5,3],[2,1],[5,2],[3,1]],NC=RAT.length;",
r'''/* the notes a column can be. A set is a row of ratios of the base, low to high. The tuning then leaves each on its ratio, or shifts it to the nearest of the piano's twelve equal steps */
const SETS=[['Small ratios',[[1,1],[6,5],[5,4],[4,3],[3,2],[5,3],[2,1],[5,2],[3,1]]],['Wider top',[[1,1],[6,5],[5,4],[4,3],[3,2],[5,3],[2,1],[9,4],[5,2],[8,3],[3,1]]],
  ['Sevens',[[1,1],[8,7],[7,6],[9,7],[4,3],[3,2],[12,7],[7,4],[2,1],[7,3],[3,1]]],['Pentatonic',[[1,1],[9,8],[5,4],[3,2],[5,3],[2,1],[9,4],[5,2],[3,1]]],['Minor pentatonic',[[1,1],[6,5],[4,3],[3,2],[9,5],[2,1],[12,5],[8,3],[3,1]]],
  /* three from the ViSoND list of scales: 1 2 4 5 b7, 1 2 b3 5 6, and 1 b3 4 b5 5 b7. The flat seventh is 9/5 as in Minor pentatonic, so a change between these sets moves as few tones as it can; the blue note is 7/5 */
  ['Pentatonic Egyptian',[[1,1],[9,8],[4,3],[3,2],[9,5],[2,1],[9,4],[8,3],[3,1]]],['Pentatonic Dorian',[[1,1],[9,8],[6,5],[3,2],[5,3],[2,1],[9,4],[12,5],[3,1]]],['Blues minor',[[1,1],[6,5],[4,3],[7,5],[3,2],[9,5],[2,1],[12,5],[8,3],[14,5],[3,1]]]];
let noteSet=0,equal=false,RAT=SETS[0][1],NC=RAT.length,notePrev=-1,nFlip=0,flipSeg=null,flipLeft=null;
/* the guitars */
let fz=true,gFeed=0,gMode=0,gK=16,gN=16,gRot=0,gSet=0,gGain=.8,gBlur=1,gGlide=.5,gTone=.6,gLvl=.55,fzDry=null,gBus=null,gIn=null,gTon=null,amps=null,glLfo=null,glG=null,strNode=null,strPost=null,strKey='',irKey='';
const FEEDS=['Strings','Tones','Both'],AMPS=['Off','Strings','Tones','Both'],PICKS=[['Strum',1],['Arp',2],['Swells',0]],GSTEPS=[3,4,5,6,7,8,9,10,12,14,16,20,24,32],FLIPS=[0,1,2,4,8,16,32,64],
  GSETS=[['Wall',{gFeed:0,gMode:0,gK:16,gN:16,gRot:0,gGain:.8,gBlur:1,gGlide:.5,gTone:.6}],['Haze',{gFeed:0,gMode:2,gGain:.3,gBlur:.6,gGlide:.25,gTone:.75}],['Tones in',{gFeed:1,gGain:.75,gBlur:.9,gGlide:.4,gTone:.55}]],
  GMK=[2.43,1.17,.81,.72,.7],TONEIN=2.2,gCents=()=>100*Math.pow(gGlide,1.5),gHz=()=>600*Math.pow(9,gTone),gDrive=()=>.25*Math.pow(240,gGain),gMake=()=>{const x=clamp(gGain,0,1)*4,i=Math.min(3,Math.floor(x));return GMK[i]+(GMK[i+1]-GMK[i])*(x-i)},
  gOut=()=>1.6*gLvl*gLvl,dotK=()=>Math.min(1,(PW/NC/2-1)/18);''')
rep("const fOf=d=>{const q=ratOf(d.c);return base*q[0]/q[1]};",
r'''const stOf=q=>Math.round(12*Math.log2(q[0]/q[1]));   /* a ratio's nearest piano step, counted from the base */
const valOf=c=>{const q=ratOf(c);return equal?Math.pow(2,stOf(q)/12):q[0]/q[1]};
const txtOf=c=>{const q=ratOf(c);if(!equal)return q[0]+'/'+q[1];const n=stOf(q);return(n>0?'+':n<0?'\u2212':'')+Math.abs(n)};
const fOf=d=>base*valOf(d.c);
/* a new set of notes: the origin keeps its column where it can, and each tone goes to the note of the new set nearest the pitch it had */
function setNotes(i){const was=dots.map(d=>{if(d.wc===d.c&&d.wox===ox&&d.want!=null)return d.want;const q=ratOf(d.c);return Math.log2(q[0]/q[1])});noteSet=i;RAT=SETS[i][1];NC=RAT.length;ox=clamp(ox,0,NC-1);
  dots.forEach((d,k)=>{let best=0,bd=1e9;for(let c=0;c<NC;c++){const q=ratOf(c),e=Math.abs(Math.log2(q[0]/q[1])-was[k]);if(e<bd-1e-9){bd=e;best=c}}d.c=best;d.mx=0;d.want=was[k];d.wc=best;d.wox=ox});orgSet();paintList();touch()}''')
rep("{const q=ratOf(i);g.fillText(q[0]+'/'+q[1],(i+.5)*cw,H-10)}","g.fillText(txtOf(i),(i+.5)*cw,H-10)")
rep("g.fillStyle=C.ink;g.font='bold 12px '+C.mono;g.textAlign='center';g.fillText(txtOf(i)","g.fillStyle=C.ink;g.font='bold '+(NC>9?10:12)+'px '+C.mono;g.textAlign='center';g.fillText(txtOf(i)")
rep("{const q=ratOf(d.c),w=rowOf(d.r);setT(li.children[0],(q[0]+'/'+q[1]).padEnd(5)","{const w=rowOf(d.r);setT(li.children[0],txtOf(d.c).padEnd(5)")
rep("rad=8+10*d.env","rad=(8+10*d.env)*dotK()"); rep("g.arc(x,y,18,0,6.2832)","g.arc(x,y,18*dotK(),0,6.2832)")
# ---------------- the guitars: strings, a backwards reverb, an amplifier ----------------
strings=open('/home/claude/scripts/strings.js',encoding='utf-8').read().rstrip()
rep("/* the same class, handed to the audio thread as text */",strings+"\n/* the same classes, handed to the audio thread as text */")
rep("if(this.h.out.length){this.port.postMessage(this.h.out);this.h.out=[]}}return true}});\";",
  "if(this.h.out.length){this.port.postMessage(this.h.out);this.h.out=[]}}return true}});\"+Strings.toString()+\"\\nregisterProcessor('strings',class extends AudioWorkletProcessor{constructor(){super();this.h=new Strings(sampleRate);this.port.onmessage=e=>this.h.set(e.data)}process(i,o){const c=o[0];if(c&&c.length>1)this.h.render(c[0],c[1],c[0].length,currentFrame/sampleRate);return true}});\";")
rep("texPost=m=>texNode.port.postMessage(m);engine='audio'}catch(e){texNode=null}}",
  "texPost=m=>texNode.port.postMessage(m);engine='audio'}catch(e){texNode=null}\n    if(texNode)try{strNode=new AudioWorkletNode(ctx,'strings',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2]});strNode.connect(gIn);strPost=m=>strNode.port.postMessage(m)}catch(e){strNode=null}}")
rep("texNode.connect(texBus);texPost=m=>h.set(m);engine='page'}",
  "texNode.connect(texBus);texPost=m=>h.set(m);engine='page'}\n  if(!strNode){const h=new Strings(ctx.sampleRate);strNode=ctx.createScriptProcessor(512,0,2);let t0=-1,done=0;\n    strNode.onaudioprocess=e=>{const b=e.outputBuffer;if(t0<0)t0=typeof e.playbackTime==='number'&&e.playbackTime>0?e.playbackTime:ctx.currentTime+.03;h.render(b.getChannelData(0),b.getChannelData(1),b.length,t0+done/ctx.sampleRate);done+=b.length};\n    strNode.connect(gIn);strPost=m=>h.set(m)}\n  strKey='';")
rep("const texClock=(at,hp)=>{if(texPost&&fbCur)texPost({clock:{at,tref:Tref-Kref/fbCur,fb:fbCur*hp}})};",
  "const texClock=(at,hp)=>{if(!fbCur)return;const m={clock:{at,tref:Tref-Kref/fbCur,fb:fbCur*hp}};if(texPost)texPost(m);if(strPost)strPost(m);irSet(fbCur*hp)};")
rep("merger.connect(toneBus);toneBus.connect(master);","fzDry=ctx.createGain();merger.connect(fzDry);fzDry.connect(toneBus);toneBus.connect(master);")
rep("const ts=ctx.createGain();ts.gain.value=.7;toneBus.connect(ts);ts.connect(conv);",
r"""const ts=ctx.createGain();ts.gain.value=.7;toneBus.connect(ts);ts.connect(conv);
  /* The guitars. Two of them, one to each side, each through its own chain, and the order of the chain is the point of it:
     a backwards reverb first, which rises for a third of a second and stops, so a pick has no front edge and what comes out is a smear of the last few strums;
     then an amplifier driven past what it can pass, which is handed that smear with the arm bending it, a crowd of notes not quite in tune, and makes sums and differences of them that never settle;
     then a speaker, which passes very little above a few thousand Hz and takes the fizz off.
     The amplifier is two clippers one after the other, the first uneven between the halves of the wave, as a valve is, with the low end cut before it so it does not turn to mud.
     The tones can be sent through the same chain in place of the strings or beside them */
  gBus=ctx.createGain();gBus.gain.value=0;gBus.connect(master);{const gs=ctx.createGain();gs.gain.value=.6;gBus.connect(gs);gs.connect(conv)}
  gIn=ctx.createGain();gTon=ctx.createGain();gTon.gain.value=0;merger.connect(gTon);
  {const spS=ctx.createChannelSplitter(2),spT=ctx.createChannelSplitter(2),mix=ctx.createChannelMerger(2);gIn.connect(spS);gTon.connect(spT);mix.connect(gBus);
    const bq=(type,f,q,g)=>{const b=ctx.createBiquadFilter();b.type=type;b.frequency.value=f;b.Q.value=q;if(g!=null)b.gain.value=g;return b},gn=v=>{const g=ctx.createGain();g.gain.value=v;return g},
      sh=fn=>{const w=ctx.createWaveShaper(),n=4097,c=new Float32Array(n);for(let i=0;i<n;i++)c[i]=fn(2*i/(n-1)-1);w.curve=c;w.oversample='4x';return w},
      chain=(...a)=>{for(let i=1;i<a.length;i++)a[i-1].connect(a[i])};
    amps=[0,1].map(c=>{const pre=bq('highpass',110,.7),dry=gn(0),cv=ctx.createConvolver(),wetg=gn(1),drv=gn(1),lpT=bq('lowpass',2000,.7),out=gn(0),near=gn(.9),far=gn(.3);
      cv.normalize=false;spS.connect(pre,c);spT.connect(pre,c);pre.connect(dry);pre.connect(cv);cv.connect(wetg);dry.connect(drv);wetg.connect(drv);
      chain(drv,sh(u=>Math.tanh(2.5*u+.3)-Math.tanh(.3)),bq('highpass',60,.7),bq('lowpass',5200,.7),gn(.6),sh(u=>Math.tanh(1.5*u)),lpT,bq('highpass',85,1),bq('peaking',2600,1.2,3),bq('lowpass',4600,.8),bq('lowpass',6000,.6),out);
      out.connect(near);near.connect(mix,0,c);out.connect(far);far.connect(mix,0,1-c);return{dry,cv,wetg,drv,lpT,out}})}
  /* when the tones go through the amplifier they get the arm as well: a slow bend either side of their pitch, once in two bars */
  glLfo=ctx.createOscillator();glLfo.frequency.value=.1;glG=ctx.createGain();glG.gain.value=0;glLfo.connect(glG);glG.connect(wobSum);glLfo.start();
  irKey='';irSet((fbCur||fbeat())*hpNow());ampSet();""")
rep("function build(){",
r"""/* the backwards reverb: noise that rises and stops. Its length is the kick's own time halved or doubled until it is between a fifth and two fifths of a second, so the smear of a strum ends on a later one */
function irSet(fbk){if(!ctx||!amps||!(fbk>0))return;let len=1/fbk;while(len>.42)len/=2;while(len<.21)len*=2;const k=len.toFixed(4);if(k===irKey)return;irKey=k;
  const sr=ctx.sampleRate,n=Math.round(len*sr);
  for(const a of amps){const b=ctx.createBuffer(1,n,sr),d=b.getChannelData(0);let e=0;for(let i=0;i<n;i++){const x=i/n;d[i]=(Math.random()*2-1)*x*x*Math.min(1,(n-i)/(sr*.004));e+=d[i]*d[i]}const g=1/Math.sqrt(e);for(let i=0;i<n;i++)d[i]*=g;a.cv.buffer=b}
  glLfo.frequency.setTargetAtTime(fbk/8,ctx.currentTime,.05)}
function ampSet(){if(!ctx||!amps)return;const t=ctx.currentTime,tn=fz&&gFeed>0,b=gBlur*Math.PI/2,hz=Math.min(gHz(),.45*ctx.sampleRate);
  fzDry.gain.setTargetAtTime(tn?0:1,t,.02);gTon.gain.setTargetAtTime(tn?TONEIN:0,t,.02);gBus.gain.setTargetAtTime(fz?gOut():0,t,.03);glG.gain.setTargetAtTime(tn?gCents()/2:0,t,.05);
  for(const a of amps){a.dry.gain.setTargetAtTime(Math.cos(b),t,.03);a.wetg.gain.setTargetAtTime(Math.sin(b),t,.03);a.drv.gain.setTargetAtTime(gDrive(),t,.03);a.lpT.frequency.setTargetAtTime(hz,t,.03);a.out.gain.setTargetAtTime(gMake(),t,.03)}
  strKey=''}
/* tell the strings what to play, when it has changed: a string for each tone, at its pitch and loudness, and the kick counts it is picked on.
   A strum picks them low string first on the way down and high string first on the way back, a few thousandths of a second apart. With Swells each string is picked once a swell of its own tone, where the swell is fullest */
/* the change of notes: with a second set chosen and Change on, the square goes back and forth between the two sets, at the bar line, every so many bars. Each tone goes to the nearest note of the other set and comes back to where it was */
/* the change of chord. Bars are counted from the start of the sound, four kicks to a bar, and the two sets change places each time the count passes a multiple of the number chosen.
   The count is never taken below nothing, and a change is made only when it has gone forward, so starting the sound or moving the clock cannot set one off */
const flipOn=()=>nFlip>0&&notePrev>=0&&notePrev!==noteSet&&!!SETS[notePrev];
function flipLabel(){setT($('flip-l'),notePrev>=0&&notePrev!==noteSet&&SETS[notePrev]?'Change to '+SETS[notePrev][0]+' and back'+(flipLeft!=null?' (next in '+flipLeft+(flipLeft===1?' bar)':' bars)'):'')+', every':'Change (choose a second set of notes first), every')}
function flipTick(run){if(!ctx||!run||!flipOn()){flipSeg=null;if(flipLeft!=null){flipLeft=null;flipLabel()}return}
  const n=FLIPS[nFlip],bars=Math.max(0,beatPos(ctx.currentTime+.03)*hpNow()/4),seg=Math.floor(bars/n),left=Math.max(1,Math.ceil((seg+1)*n-bars));
  if(flipSeg==null||seg<flipSeg)flipSeg=seg;else if(seg>flipSeg){flipSeg=seg;const o=noteSet;setNotes(notePrev);notePrev=o;paintCtl();paintOut()}
  if(left!==flipLeft){flipLeft=left;flipLabel()}}
function strTick(run){flipTick(run);if(!strPost)return;const on=run&&fz&&gFeed!==1,hp=hpNow(),fbk=(fbCur||fbeat())*hp,mode=PICKS[gMode][1],n=dots.length,pos=[];
  dots.map((d,i)=>[fOf(d),i]).sort((a,b)=>a[0]-b[0]).forEach((q,k)=>{pos[q[1]]=k});
  /* on a ring: its hits, so many spread over so many steps and turned; and how close the nearest two are, which sets how quickly a strum crosses the strings */
  let ring=null,gap=.013*fbk;if(mode){const hs=[...new Set(Array.from({length:Math.min(gK,gN)},(_,j)=>(Math.floor(j*gN/gK)+gRot)%gN))].sort((a,b)=>a-b);let mn=gN;hs.forEach((x,j)=>{if(hs.length>1)mn=Math.min(mn,((hs[(j+1)%hs.length]-x)+gN)%gN||gN)});
    gap=clamp(mn*.25/fbk*.05,.004,.013)*fbk;ring={n:gN,hs,arp:mode===2,ns:n}}
  const str=dots.map((d,i)=>{const v=Math.pow(d.vol/.75,2),r=mode?0:amRate(d);if(mode===2)return[fOf(d),v,4,0,0,pos[i]];if(mode||!r)return[fOf(d),v,4,pos[i]*gap,(n-1-pos[i])*gap,pos[i]];const P=hp/r,o=((hp*(K0-amFlip(d)/r))%P+P)%P;return[fOf(d),v,P,o,o,pos[i]]});
  const key=on+'|'+gCents().toFixed(1)+'|'+JSON.stringify(ring)+'|'+str.map(q=>q.map(x=>x.toFixed(4)).join(',')).join(';');if(key===strKey)return;strKey=key;strPost({p:{on,cents:gCents(),gper:2},str,ring,alt:false})}
function paintFuzz(){const off=fz?'':' out';setT($('g-gain-o'),Math.round(gGain*100)+'%'+off);setT($('g-blur-o'),Math.round(gBlur*100)+'%');setT($('g-glide-o'),gGlide<.005?'none':Math.round(gCents())+' cents');setT($('g-tone-o'),Math.round(gHz())+' Hz');setT($('g-lvl-o'),Math.round(gLvl*100)+'%'+off);
  setT($('g-hits-o'),gK+' of '+gN);setT($('g-steps-o'),gN+(gN%16?'':', '+gN/16+(gN===16?' bar':' bars')));setT($('g-turn-o'),String(gRot));
  flipLabel()}
function fuzzCtl(){for(const[id,v]of[['g-gain',gGain],['g-blur',gBlur],['g-glide',gGlide],['g-tone',gTone],['g-lvl',gLvl]])$(id).value=Math.round(v*1000);
  $('g-hits').value=Math.round(1000*gK/gN);$('g-steps').value=Math.round(1000*Math.max(0,GSTEPS.indexOf(gN))/(GSTEPS.length-1));$('g-turn').value=Math.round(1000*gRot/Math.max(1,gN-1));
  $('gmixA').hidden=gSet===1;$('gmixB').hidden=gSet!==1;$('g-setA').setAttribute('aria-pressed',gSet!==1);$('g-setB').setAttribute('aria-pressed',gSet===1)}
function build(){""")
rep("function paintOut(){","function paintOut(){paintFuzz();"); rep("function paintCtl(){","function paintCtl(){fuzzCtl();")
rep("orgStep(dt);conduct(now,!!run);","orgStep(dt);conduct(now,!!run);strTick(!!run);")
rep("slide('base',x=>{base=baseTo(x);paintList();texSend()});","slide('g-gain',x=>{gGain=x;ampSet()});slide('g-blur',x=>{gBlur=x;ampSet()});slide('g-glide',x=>{gGlide=x;ampSet()});slide('g-tone',x=>{gTone=x;ampSet()});slide('g-lvl',x=>{gLvl=x;ampSet()});slide('g-hits',x=>{gK=Math.round(x*gN)});slide('g-steps',x=>{gN=GSTEPS[Math.round(x*(GSTEPS.length-1))];gK=Math.min(gK,gN);gRot=Math.min(gRot,gN-1);fuzzCtl()});slide('g-turn',x=>{gRot=Math.round(x*(gN-1))});$('g-setA').addEventListener('click',()=>{gSet=0;fuzzCtl()});$('g-setB').addEventListener('click',()=>{gSet=1;fuzzCtl()});\nGSETS.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=q[0];b.addEventListener('click',()=>{const v=q[1];fz=true;gFeed=v.gFeed;if(v.gMode!=null)gMode=v.gMode;if(v.gK!=null){gK=v.gK;gN=v.gN;gRot=v.gRot}gGain=v.gGain;gBlur=v.gBlur;gGlide=v.gGlide;gTone=v.gTone;gSet=0;ampSet();paintCtl();paintOut();touch()});$('gsets').appendChild(b)});\nslide('base',x=>{base=baseTo(x);paintList();texSend()});")
rep("    chips('orgs',HEADS,x=>x[1],","    chips('notesc',SETS,x=>x[0],()=>noteSet,i=>{if(i!==noteSet)notePrev=noteSet;flipSeg=null;setNotes(i)}),chips('flipc',FLIPS,x=>x?x+(x===1?' bar':''):'Off',()=>nFlip,i=>{nFlip=i;flipSeg=null}),chips('tunec',['Just','Piano'],x=>x,()=>equal?1:0,i=>{equal=!!i;paintList()}),chips('feedc',AMPS,x=>x,()=>fz?gFeed+1:0,i=>{if(i)gFeed=i-1;fz=!!i;gSet=0;ampSet()}),chips('pickc',PICKS,x=>x[0],()=>gMode,i=>{gMode=i;gSet=1}),\n    chips('orgs',HEADS,x=>x[1],")
# ---------------- no textures on this page ----------------
rep("const WINS=['levels','beat','tones','origin','space','pads','takes'];","const WINS=['levels','beat','tones','fuzz','origin','space','pads','takes'];")
# the bar's drone rings at the tones' pitches, so it follows the tuning as well
rep("tones:dots.map(d=>{const q=ratOf(d.c);return[q[0]/q[1],d.vol]})","tones:dots.map(d=>[valOf(d.c),d.vol])")
rep("dots.map(d=>ratOf(d.c).join('/')+'x'+Math.round(d.vol*8)).join(' ')","dots.map(d=>valOf(d.c).toFixed(5)+'x'+Math.round(d.vol*8)).join(' ')")
# ---------------- saved state ----------------
rep("const KEY='driftcatch.v1';","const KEY='driftfuzz.v1';")
rep("const snap=()=>({v:3,win:winOpen,hints,tonesLvl,","const snap=()=>({v:3,win:winOpen,hints,tonesLvl,noteSet,equal,notePrev,nFlip,fz,gFeed,gMode,gK,gN,gRot,gGain,gBlur,gGlide,gTone,gLvl,")
rep("  if(!s){try{const x=JSON.parse(localStorage.getItem('driftorigin.v1')","  if(!s){try{const x=JSON.parse(localStorage.getItem('driftcatch.v1')||'null');if(x&&x.v===3)s=x}catch(e){}}   /* a first visit starts from Drift catch as it was left, bar and all, where that page shares this site */\n  if(!s){try{const x=JSON.parse(localStorage.getItem('driftorigin.v1')")
rep("    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);","    if(Number.isInteger(s.noteSet)&&SETS[s.noteSet]){noteSet=s.noteSet;RAT=SETS[noteSet][1];NC=RAT.length}equal=s.equal===true;fz=s.fz!==false;gFeed=idx('gFeed',FEEDS,gFeed);notePrev=Number.isInteger(s.notePrev)&&SETS[s.notePrev]?s.notePrev:-1;nFlip=idx('nFlip',FLIPS,nFlip);\n    if(s.gMode==null&&Number.isInteger(s.gPick)){gMode=s.gPick===4?2:0;if(s.gPick>=0&&s.gPick<4){gN=16;gK=[1,4,8,16][s.gPick];gRot=0}}   /* settings saved before the ring: once a bar, on the kick, twice and four times a kick are 1, 4, 8 and 16 hits of 16 */\n    else{gMode=idx('gMode',PICKS,gMode);if(GSTEPS.includes(s.gN))gN=s.gN;gK=clamp(Math.round(num('gK',0,gN,gK)),0,gN);gRot=clamp(Math.round(num('gRot',0,gN-1,gRot)),0,gN-1)}gGain=num('gGain',0,1,gGain);gBlur=num('gBlur',0,1,gBlur);gGlide=num('gGlide',0,1,gGlide);gTone=num('gTone',0,1,gTone);gLvl=num('gLvl',0,1,gLvl);\n    vol=num('vol',0,1,vol);base=num('base',BLO,BHI,base);")
rep("return'drift-catch-take-'","return'drift-fuzz-take-'"); rep("indexedDB.open('drift-catch-takes',1)","indexedDB.open('drift-fuzz-takes',1)"); s=s.replace("title:'Drift catch take '","title:'Drift fuzz take '")
# ================= markup =================
rep('<h1>Drift catch</h1>','<h1>Drift fuzz</h1>')
rep('<button type="button" id="b-tones" data-win="tones" aria-pressed="false" aria-controls="w-tones">Tones</button>','<button type="button" id="b-tones" data-win="tones" aria-pressed="false" aria-controls="w-tones">Tones</button><button type="button" id="b-fuzz" data-win="fuzz" aria-pressed="false" aria-controls="w-fuzz">Fuzz</button>')
head='<div class="win-h"><span>Tones</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="tones">Close</button></div>\n'
rep(head,head+'''<div class="ctls">
  <div><span id="notes-l">Notes</span><div class="chips" id="notesc" role="group" aria-labelledby="notes-l"></div><p class="dim hint">Which pitches the columns hold, as ratios of the base. Wider top adds 9/4 and 8/3 above the octave. Sevens brings in the ratios with a 7 in them; left of the origin they turn upside down, to 7/8, 6/7 and on down. Pentatonic Egyptian is 1 2 4 5 b7, Pentatonic Dorian 1 2 b3 5 6, and Blues minor 1 b3 4 b5 5 b7 with 7/5 for the blue note. Each tone goes to the note of the new set nearest the pitch it had.</p></div>
  <div><span id="flip-l">Change</span><div class="chips" id="flipc" role="group" aria-labelledby="flip-l"></div><p class="dim hint">A change of chord: choose one set of notes and then another, and the square goes back and forth between those two at the bar line, every so many bars. A bar is four kicks, counted from the start of the sound, and the line above counts down to the next change. The tones, the strings and the columns all go with it.</p></div>
  <div><span id="tune-l">Tuning</span><div class="chips" id="tunec" role="group" aria-labelledby="tune-l"></div><p class="dim hint">Just leaves each note on its ratio. Piano shifts each to the nearest of the piano's twelve equal steps, and the columns then show steps from the base. Fourths and fifths hardly shift. Thirds and sixths shift by about a seventh of a step, and the sevens by up to a third of one.</p></div>
</div>
''')
rep('<label for="k-lvl">Kick</label>','<label for="g-lvl">Guitars</label><input id="g-lvl" type="range" min="0" max="1000" step="1"><output id="g-lvl-o" for="g-lvl"></output>\n  <label for="k-lvl">Kick</label>')
win='''<section class="win" id="w-fuzz" hidden aria-label="Guitars">
<div class="win-h"><span>Guitars</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="fuzz">Close</button></div>
<p class="dim hint">Two guitars, one to each side, with a string for each tone on the square, tuned to it. Each goes through a backwards reverb, then an overdriven amplifier, then a speaker, in that order. The amplifier is handed a smear of notes that are not quite in tune, and what it makes of them never settles. Their level is in the Levels window.</p>
<div class="gz">
  <button type="button" class="lab" id="g-setA" aria-pressed="true" aria-label="Amp: show its sliders">Amp</button><div class="chips" id="feedc" role="group" aria-label="What goes into the amplifier"></div>
  <button type="button" class="lab" id="g-setB" aria-pressed="false" aria-label="Pick: show its sliders">Pick</button><div class="chips" id="pickc" role="group" aria-label="How the strings are picked"></div>
  <span id="try-l">Try</span><div class="chips" id="gsets" role="group" aria-labelledby="try-l"></div>
</div>
<p class="dim hint">Amp is what goes into the amplifier. Strings adds the guitars and leaves the tones as they are. Tones sends the tones through in place of the strings, and bends them with the arm. Both does both.</p>
<p class="dim hint">Pick is how the strings are picked. Strum and Arp put the picks on a ring, a Euclidean rhythm of so many hits spread over so many steps, sixteen steps to a bar: Strum picks every string at each hit, down strokes on the even steps and up strokes on the odd ones; Arp picks one string at each hit, up through the strings and back, the second guitar starting from the top. Swells picks each string once a swell of its own tone. Press Amp or Pick, at the left, to choose whose sliders show below.</p>
<p class="dim hint">Try sets everything here to one of three places to start. Wall: strummed four times a kick, all of it through the backwards reverb, the amplifier hard on. Haze: each string picked with its swell, the amplifier close to clean. Tones in: no strings; the tones go through the reverb and the amplifier.</p>
<div class="mix" id="gmixB" role="group" aria-label="The picking ring" hidden>
  <label for="g-hits">Hits</label><input id="g-hits" type="range" min="0" max="1000" step="1"><output id="g-hits-o" for="g-hits"></output>
  <label for="g-steps">Steps</label><input id="g-steps" type="range" min="0" max="1000" step="1"><output id="g-steps-o" for="g-steps"></output>
  <label for="g-turn">Turn</label><input id="g-turn" type="range" min="0" max="1000" step="1"><output id="g-turn-o" for="g-turn"></output>
</div>
<p class="dim hint">Hits, Steps and Turn set the ring that Strum and Arp pick on: how many picks, spread over how many steps, turned how far round. 16 of 16 is four to a kick; 4 of 16 is on the kick; a ring of 12 or 10 steps goes round against the bar.</p>
<div class="mix" id="gmixA" role="group" aria-label="Amplifier">
  <label for="g-gain">Gain</label><input id="g-gain" type="range" min="0" max="1000" step="1"><output id="g-gain-o" for="g-gain"></output>
  <label for="g-blur">Blur</label><input id="g-blur" type="range" min="0" max="1000" step="1"><output id="g-blur-o" for="g-blur"></output>
  <label for="g-glide">Glide</label><input id="g-glide" type="range" min="0" max="1000" step="1"><output id="g-glide-o" for="g-glide"></output>
  <label for="g-tone">Tone</label><input id="g-tone" type="range" min="0" max="1000" step="1"><output id="g-tone-o" for="g-tone"></output>
</div>
<p class="dim hint">Gain is how hard the amplifier is driven. Low, the strings are close to clean. High, they hold their loudness between picks and the notes between the notes come up.</p>
<p class="dim hint">Blur is how much of the sound goes through the backwards reverb on its way to the amplifier. At full nothing arrives unsmeared.</p>
<p class="dim hint">Glide is how far the tremolo arm is leaned on. Each guitar goes flat by this much and comes back, once in two bars, the second guitar a third of a cycle behind the first.</p>
<p class="dim hint">Tone is a low-pass between the amplifier and its speaker. Down for wool, up for edge.</p>
</section>
'''
rep('<section class="win" id="w-space" hidden aria-label="Space">',win+'<section class="win" id="w-space" hidden aria-label="Space">')
i=s.index('</style>'); s=s[:i]+'/* eight buttons in the row on this page */\nnav#bar{gap:3px}\nnav#bar button{font-size:13px;padding:6px 2px}\n.gz{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;align-items:center;margin-top:8px}\n.gz .chips{margin:0}\n.gz .chips button{min-width:40px;min-height:34px;padding:3px 9px}\n#w-fuzz{padding-bottom:10px}\n#w-fuzz .mix{margin-top:6px}\n.mix[hidden]{display:none!important}\n.lab{border:0;background:none;padding:3px 2px;min-height:34px;min-width:0;font:inherit;color:inherit;text-decoration:underline dotted;text-underline-offset:3px;text-align:left}\n.lab[aria-pressed=true]{font-weight:700;text-decoration:underline}\n@media (max-height:680px){#w-fuzz .mix input,#w-levels .mix input{height:28px}.gz .chips button{min-height:32px}#w-fuzz,#w-levels{padding-bottom:6px}#w-levels .mix{margin-top:6px}}\n'+s[i:]
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new=('Drift fuzz is a touch instrument for a phone that simulates shoegaze guitar: drone tones on a grid of pitch ratios, and two simulated guitars with a string for each tone, strummed in time with a steady low kick, '
     'bent with a tremolo arm, and sent through a backwards reverb into an overdriven amplifier and speaker. Under them, a drum beat grown out of a drone, which the page offers a change at a time and a touch keeps. '
     'Choose the notes the grid holds, including ratios of seven, in just intonation or piano tuning. Spatial sound, recording.')
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift fuzz</title>',s,count=1)
open(p,'w',encoding='utf-8').write(s); print('built',len(s.encode()))