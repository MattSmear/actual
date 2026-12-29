# Drift screw: Drift hands with the four synthesized pads replaced by one recorded loop to slow and cut. Built from the Drift hands page.
import re,shutil
src='/home/claude/drift-hands/index.html'; p='/home/claude/drift-screw/index.html'; s=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:80],s.count(a)); s=s.replace(a,b)
def cut(a,b,new,incl_b=False):
    global s
    i=s.index(a); assert s.count(a)==1,(a[:60],s.count(a)); j=s.index(b,i)
    if incl_b: j+=len(b)
    s=s[:i]+new+s[j:]
cut('/*PADS<*/','/*>PADS*/','/*PADS<*/\n'+open('/home/claude/scripts/chop.js',encoding='utf-8').read()+'/*>PADS*/',True)
# ---------------- state ----------------
rep("/* the pads: four sounds to play by hand. A pad's number is how many hits it spreads over a bar of four kicks. The loop keeps what was played */",
    "/* the loop: one recording, slowed the way tape is and locked to the kick. The four pads are its four quarters; a pad's number is how many cuts it spreads over a bar of four kicks */")
rep("const PADS=['Thud','Slap','Tick','Drop'],GRIDS=[2,3,4,6,8],LENS=[1,2,4,8],MODES=['Try','Keep','Erase'];","const GRIDS=[2,3,4,6,8],LENS=[1,2,4,8],MODES=['Try','Keep','Erase'],BEATS=[4,8,16,32],BPKS=[[1,2,'1/2'],[1,1,'1'],[2,1,'2']];")
rep("let pOn=true,pR=[3,2,4,3],pSh=[0,0,0,0],pLv=[.8,.8,.8,.8],pGrid=2,pSwing=50,pLen=0,pMode=0,pLvl=.7;",
    "let pOn=true,pR=[4,4,4,4],pSh=[0,0,0,0],pGrid=2,pSwing=50,pLen=0,pMode=0,pLvl=.7,lBeats=2,lBpk=1,lTone=.8,lGrit=.25,lWow=.15,lName='',lOwn=false,srcL=null,srcR=null,srcSR=44100;\nconst padPeaks=[null,null,null,null];")
rep("const texP=()=>({p:{on:playing&&pOn,base,grid:GRIDS[pGrid],swing:pSwing/100,bars:LENS[pLen],mode:pMode,level:pLvl,r:pR.slice(),sh:pSh.slice(),lv:pLv.slice()}});",
    "/* the loop's level slider tops out at half of full strength */\nconst texP=()=>({p:{on:playing&&pOn,grid:GRIDS[pGrid],swing:pSwing/100,bars:LENS[pLen],mode:pMode,level:pLvl*.5,r:pR.slice(),sh:pSh.slice(),beats:BEATS[lBeats],bpk:BPKS[lBpk][0]/BPKS[lBpk][1],tone:lTone,grit:lGrit,wow:lWow}});\n"
    "const bufSend=()=>{if(texPost&&srcL)texPost({buf:{L:srcL,R:srcR,sr:srcSR}})};")
rep("hpb());texSend();loopSend();liveSend();paintEngine()}","hpb());texSend();bufSend();loopSend();liveSend();paintEngine()}")
# ---------------- the loop's sound: stand-in, file, storage ----------------
rep("/* a longer loop starts as the shorter one repeated; a shorter one keeps the first part and drops the rest */",r'''/* the loop's sound. Until the player loads a recording of their own, a stand-in: a plain break the page plays once into memory, drums in one small room, a little squashed */
function standIn(){const sr=44100,bpm=132,spb=60/bpm,N=Math.round(16*spb*sr),m=new Float32Array(N);let z=0x9e3779b9;const rnd=()=>{z^=z<<13;z^=z>>>17;z^=z<<5;return(z>>>0)/4294967296};
  const hit=(t,kind,vel)=>{let i0=Math.round(t*sr);if(i0<0)i0=0;const dur=Math.round((kind===0?.3:kind===1?.22:kind===3?.3:.06)*sr);let ph=0,lp=0,hp=0,pv=0;
    for(let i=0;i<dur;i++){const k=(i0+i)%N,u=i/sr,nz=rnd()*2-1;let x;
      if(kind===0){ph+=6.2832*(46+70*Math.exp(-u/.02))/sr;x=(Math.sin(ph)*Math.exp(-u/.07)+nz*.3*Math.exp(-u/.003))*.62}
      else if(kind===1){ph+=6.2832*(185+60*Math.exp(-u/.01))/sr;lp+=.5*(nz-lp);x=Math.sin(ph)*.5*Math.exp(-u/.05)+(nz-lp*.6)*.85*Math.exp(-u/.075)}
      else{hp=.72*(hp+nz-pv);pv=nz;x=hp*.62*Math.exp(-u/(kind===3?.09:.018))}
      m[k]+=x*vel*Math.min(1,i/40)}};
  const K=['x..x..x...x..x..','x..x..x...x..x..','x..x......xx.x..','x.....x...x..x.x'],S=['....x..g.g..x...','....x..g.g..x..g','....x..g.g..x...','....x.gg.g..xgxx'];
  for(let b=0;b<4;b++)for(let j=0;j<16;j++){const sw=(j&1)?.08:0,t=(b*16+j+sw)*spb/4+(rnd()-.5)*.008;
    if(K[b][j]==='x')hit(t,0,.9+.1*rnd());if(S[b][j]==='x')hit(t+.004,1,.8+.2*rnd());if(S[b][j]==='g')hit(t,1,.16+.1*rnd());
    if(!(j&1))hit(t,(b===3&&j===14)||j===6?3:2,(j%4?.5:.8)*(.8+.3*rnd()))}
  /* one room and one squash for all of it, then a 12-bit sampler */
  const L=new Float32Array(N),R=new Float32Array(N),d1=Math.round(.0297*sr),d2=Math.round(.0371*sr),d3=Math.round(.0113*sr);let a1=new Float32Array(d1),a2=new Float32Array(d2),a3=new Float32Array(d3);
  for(let pass=0;pass<2;pass++)for(let i=0;i<N;i++){const x=m[i],c1=a1[i%d1],c2=a2[i%d2];a1[i%d1]=x+c1*.62;a2[i%d2]=x+c2*.58;const w=(c1+c2)*.5,ap=a3[i%d3];a3[i%d3]=w+ap*.5;const rm=ap-w*.5;
    if(pass){L[i]=Math.round(Math.tanh((x+rm*.2)*1.25)*2048)/2048;R[i]=Math.round(Math.tanh((x+c2*.14+rm*.1)*1.25)*2048)/2048}}
  return{L,R,sr,beats:16}}
function peaks(){const N=srcL.length,W=180;let top=1e-6;for(let v=0;v<4;v++){const a=new Float32Array(W),q0=Math.floor(N*v/4),qn=Math.floor(N/4);for(let i=0;i<W;i++){let mx=0;const e=q0+Math.floor(qn*(i+1)/W);for(let k=q0+Math.floor(qn*i/W);k<e;k+=3){const x=Math.abs(srcL[k]);if(x>mx)mx=x}a[i]=mx;if(mx>top)top=mx}padPeaks[v]=a}
  for(let v=0;v<4;v++)for(let i=0;i<W;i++)padPeaks[v][i]/=top}
function setLoop(o,name,own){srcL=o.L;srcR=o.R||o.L;srcSR=o.sr;lName=name;lOwn=own;if(o.beats&&BEATS.includes(o.beats))lBeats=BEATS.indexOf(o.beats);peaks();bufSend();texSend()}
/* a file of the player's own. It is read on this device and kept in this browser's storage; it is never sent anywhere */
const loopSay=x=>setT($('loop-msg'),x);
function decode(buf){const c=ctx||new(window.OfflineAudioContext||window.webkitOfflineAudioContext)(1,1,44100);return new Promise((ok,no)=>{try{const pr=c.decodeAudioData(buf,ok,no);if(pr&&pr.catch)pr.catch(no)}catch(e){no(e)}})}
async function takeBytes(bytes,name,beats){const ab=await decode(bytes.slice(0)),sr=ab.sampleRate,max=Math.round(45*sr);let L=ab.getChannelData(0),R=ab.numberOfChannels>1?ab.getChannelData(1):L;
  let pk=0;for(let i=0;i<L.length;i++){const x=Math.max(Math.abs(L[i]),Math.abs(R[i]));if(x>pk)pk=x}if(pk<1e-5)throw new Error('silent');
  let a=0;const lim=Math.min(L.length,Math.round(.15*sr));while(a<lim&&Math.abs(L[a])<.01*pk&&Math.abs(R[a])<.01*pk)a++;        /* the silence some file formats put in front */
  const n=Math.min(max,L.length-a),g=.89/pk,l=new Float32Array(n),r=new Float32Array(n);for(let i=0;i<n;i++){l[i]=L[a+i]*g;r[i]=R[a+i]*g}
  const D=n/sr;if(!beats){let best=16,bd=9;for(const b of BEATS){const d=Math.abs(Math.log2(60*b/D/110));if(d<bd){bd=d;best=b}}beats=best}
  setLoop({L:l,R:r,sr,beats},name,true);return L.length-a>max}
function loopDb(){return new Promise(res=>{if(inClaude||!window.indexedDB){res(null);return}try{const q=indexedDB.open('drift-screw-loop',1);q.onupgradeneeded=()=>{q.result.createObjectStore('loop')};q.onsuccess=()=>res(q.result);q.onerror=q.onblocked=()=>res(null)}catch(e){res(null)}})}
async function loopKeep(rec){const db=await loopDb();if(!db)return false;return new Promise(res=>{try{const x=db.transaction('loop','readwrite');if(rec)x.objectStore('loop').put(rec,'file');else x.objectStore('loop').delete('file');x.oncomplete=()=>res(true);x.onerror=x.onabort=()=>res(false)}catch(e){res(false)}})}
async function loopBack(nb){const db=await loopDb();if(!db)return;try{const rec=await new Promise((ok,no)=>{const q=db.transaction('loop','readonly').objectStore('loop').get('file');q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)});
    if(rec&&rec.bytes){await takeBytes(rec.bytes,rec.name||'your loop',BEATS[nb]);paintCtl()}}catch(e){}}
async function loadFile(f){if(!f)return;loopSay('Reading '+f.name+' \u2026');
  try{const bytes=await f.arrayBuffer(),long=await takeBytes(bytes,f.name,0),kept=await loopKeep({name:f.name,bytes});
    loopSay((long?'Only the first 45 seconds are used. ':'')+(kept?'Kept on this device for next time.':inClaude?'It stays until this page is closed.':'It could not be kept for next time.'));paintCtl();touch()}
  catch(e){loopSay('That file could not be read as sound.')}}
/* a longer loop starts as the shorter one repeated; a shorter one keeps the first part and drops the rest */''')
# ---------------- drawing ----------------
rep("const PZ=[['1','3/2','2','3','4'],null,null,['1','6/5','5/4','4/3','3/2','5/3','2']];\n","const SPD=['1','3/4','2/3','1/2'];\n")
rep("  const pulses=live&&ctx?beatPos(ctx.currentTime)*hpb():0,cur=((Math.floor(pulses*g)%SB)+SB)%SB,fpos=((pulses*24)%LF+LF)%LF;",
    "  const pulses=live&&ctx?beatPos(ctx.currentTime)*hpb():0,cur=((Math.floor(pulses*g)%SB)+SB)%SB,fpos=((pulses*24)%LF+LF)%LF,lf=frac(pulses*BPKS[lBpk][0]/BPKS[lBpk][1]/BEATS[lBeats])*4;")
cut("    const z=PZ[v];if(z){","    /* the bar: this pad's rhythm, with the step being played lit */",r'''    /* this quarter of the loop, drawn so the hits can be seen and touched; eight places across, four speeds down */
    const pk=padPeaks[v];if(pk){c.fillStyle=C.dim;const mid=(13+H-9)/2,amp=(H-26)/2,n=pk.length;for(let i=0;i<n;i++){const hh=Math.max(.5,pk[i]*amp);c.fillRect(i/n*W,mid-hh,Math.max(1,W/n-.4),2*hh)}}
    c.strokeStyle=C.rule;c.lineWidth=1;for(let i=1;i<8;i++){const x=Math.round(W*i/8)+.5;c.beginPath();c.moveTo(x,13);c.lineTo(x,H-9);c.stroke()}
    c.textAlign='right';for(let i=0;i<4;i++){const ty=13+(H-22)*(i+.5)/4+3;c.fillStyle=C.paper;c.globalAlpha=(pOn?1:.4)*.8;c.fillRect(W-22,ty-9,21,11);c.globalAlpha=pOn?1:.4;c.fillStyle=C.ink;c.fillText(SPD[i],W-3,ty)}
    if(live&&Math.floor(lf)===v){c.fillStyle=C.ink;c.fillRect((lf-v)*W-.5,13,1.5,H-22)}
''')
# ---------------- painting the controls ----------------
cut("function paintPads(){","function paintEngine(){",r'''function paintPads(){
  const g=GRIDS[pGrid],SB=4*g;for(let v=0;v<4;v++){padPat[v]=Pads.rhythm(pR[v],SB,Pads.anchor(v,g),pSh[v]);setT($('pr'+v),pR[v]===0?'tap':String(pR[v]));setT($('psh'+v),String(pSh[v]));$('pr'+v+'m').disabled=pR[v]<=0;$('pr'+v+'p').disabled=pR[v]>=Math.min(16,SB)}
  setT($('plen-o'),LENS[pLen]+(LENS[pLen]>1?' bars of four kicks':' bar of four kicks'));
  setT($('pswing-o'),g%2?'needs an even number of steps a kick':pSwing===50?'50%, straight':pSwing+'%');
  setT($('p-lvl-o'),Math.round(pLvl*100)+'%'+(pOn?'':' out'));
  setT($('pmode-h'),pMode===0?'not kept':pMode===1?'goes into the loop':'hold a pad to rub out');
  /* how fast the loop is played, against the speed it was recorded at */
  if(srcL){const D=srcL.length/srcSR,b=BEATS[lBeats],own=60*b/D,now=fbeat()*hpb()*BPKS[lBpk][0]/BPKS[lBpk][1]*60,r=now/own,st=12*Math.log2(r);
    setT($('loop-name'),(lOwn?lName:'The stand-in break')+', '+D.toFixed(2)+' s');
    setT($('lbeats-o'),own.toFixed(1)+' beats a minute as recorded');
    setT($('lbpk-o'),'plays at '+r.toFixed(2)+' of its speed, '+(Math.abs(st)<.05?'at pitch':Math.abs(st).toFixed(1)+' semitones '+(st<0?'down':'up')));
    setT($('loopline'),lOwn?lName:'stand-in break')}
  setT($('ltone-o'),lTone>.995?'open':Math.round(500*Math.pow(36,lTone))+' Hz');setT($('lgrit-o'),lGrit<.005?'clean':Math.round(lGrit*100)+'%');setT($('lwow-o'),lWow<.005?'steady':Math.round(lWow*100)+'%');
  $('standin').hidden=!lOwn}
function padCtl(){$('pswing').value=pSwing;$('pswing').disabled=GRIDS[pGrid]%2===1;$('p-lvl').value=Math.round(pLvl*1000);$('p-on').checked=pOn;$('ltone').value=Math.round(lTone*1000);$('lgrit').value=Math.round(lGrit*1000);$('lwow').value=Math.round(lWow*1000)}
''')
rep("engine==='audio'?'The pads run on the audio thread.':engine==='page'?'The pads run '+pg:canThread===true?'The pads are ready to run on the audio thread.':canThread===false?'The pads will run '+pg:''",
    "engine==='audio'?'The loop runs on the audio thread.':engine==='page'?'The loop runs '+pg:canThread===true?'The loop is ready to run on the audio thread.':canThread===false?'The loop will run '+pg:''")
rep("because the audio thread will not load it here. They may stutter while the screen is off.","because the audio thread will not load it here. It may stutter while the screen is off.")
# ---------------- bindings ----------------
rep("for(let v=0;v<4;v++){pslide('plv'+v,x=>{pLv[v]=x});\n","pslide('ltone',x=>{lTone=x});pslide('lgrit',x=>{lGrit=x});pslide('lwow',x=>{lWow=x});\n"
    "$('loopfile').addEventListener('change',ev=>{const f=ev.target.files&&ev.target.files[0];ev.target.value='';loadFile(f)});\n"
    "$('standin').addEventListener('click',()=>{loopKeep(null);setLoop(standIn(),'',false);loopSay('');paintCtl();touch()});\n"
    "for(let v=0;v<4;v++){\n")
rep("    chips('pmodes',MODES,x=>x,()=>pMode,i=>{pMode=i;texSend()}),","    chips('pmodes',MODES,x=>x,()=>pMode,i=>{pMode=i;texSend()}),chips('lbeatsc',BEATS,x=>String(x),()=>lBeats,i=>{lBeats=i;texSend()}),chips('lbpks',BPKS,x=>x[2],()=>lBpk,i=>{lBpk=i;texSend()}),")
# ---------------- saved state ----------------
rep("pOn,pR,pSh,pLv,pGrid,pSwing,pLen,pLvl,loop:","pOn,pR,pSh,pGrid,pSwing,pLen,pLvl,lBeats,lBpk,lTone,lGrit,lWow,loop:")
rep("const KEY='drifthands.v1';","const KEY='driftscrew.v1';")
rep("      if(Array.isArray(s.pLv))pLv=[0,1,2,3].map(v=>typeof s.pLv[v]==='number'?clamp(s.pLv[v],0,1):.8);pGrid=","      lBeats=int('lBeats',0,BEATS.length-1,lBeats);lBpk=int('lBpk',0,BPKS.length-1,lBpk);lTone=num('lTone',0,1,lTone);lGrit=num('lGrit',0,1,lGrit);lWow=num('lWow',0,1,lWow);pGrid=")
rep("  colors();paintCtl();paintList();","  {const nb=lBeats;setLoop(standIn(),'',false);loopBack(nb)}   /* the stand-in is 16 beats; a loop of the player's own keeps the length they set for it */\n  colors();paintCtl();paintList();")
rep("return'drift-hands-take-'","return'drift-screw-take-'"); rep("indexedDB.open('drift-hands-takes',1)","indexedDB.open('drift-screw-takes',1)")
s=s.replace("title:'Drift hands take '","title:'Drift screw take '")
open(p,'w',encoding='utf-8').write(s); print('script part',len(s.encode()))
# ================= markup =================
s=open(p,encoding='utf-8').read()
def cell(v):
    n='Part %d'%(v+1)
    return ('  <div class="pc"><div class="ph"><span>%s</span><span class="st"><button type="button" id="pr%dm" aria-label="%s: fewer cuts in a bar">&minus;</button><output id="pr%d"></output><button type="button" id="pr%dp" aria-label="%s: more cuts in a bar">+</button></span></div>'
            '<canvas id="pd%d" role="img" aria-label="%s of the loop. Hold it to cut the loop to the place under the finger. Lower plays the cut slower."></canvas></div>')%(n,v,n,v,v,n,v,n)
i=s.index('<div id="pads">\n'); j=s.index('\n</div>\n',i)+8
s=s[:i]+'<div id="pads">\n'+'\n'.join(cell(v) for v in range(4))+'\n</div>\n'+s[j:]
rep('<div class="idb"><h1>Drift hands</h1><p id="beatline"></p></div>','<div class="idb"><h1>Drift screw</h1><p id="beatline"></p><p id="loopline"></p></div>')
rep('<label for="p-lvl">Pads</label>','<label for="p-lvl">Loop</label>')
rep('aria-controls="w-pads">Pads</button>','aria-controls="w-pads">Loop</button>')
def pv(v):
    n='Part %d'%(v+1)
    return ('  <div class="pv"><span>%s</span><span class="st"><button type="button" id="psh%dm" aria-label="%s: turn its rhythm a step earlier">&lsaquo;</button><output id="psh%d"></output>'
            '<button type="button" id="psh%dp" aria-label="%s: turn its rhythm a step later">&rsaquo;</button></span><button type="button" id="pcl%d" aria-label="Wipe what is kept for %s">Wipe</button></div>\n')%(n,v,n,v,v,n,v,n)
win='''<section class="win" id="w-pads" hidden aria-label="Loop">
<div class="win-h"><span>Loop</span><button type="button" class="win-q" aria-pressed="false" aria-label="Show the explanations">?</button><button type="button" class="win-x" data-win="pads">Close</button></div>
<p class="dim hint">One recording plays round and round in time with the kick, slowed the way tape is, so its pitch falls with its speed. The four pads are its four quarters, with the sound drawn on them. Hold a pad and the loop cuts to the place under the finger, again on every hit of that pad's number. Let go and the loop carries on where it would have been. Lower on a pad plays the cut slower. With Keep, what you play is kept and repeats. With Erase, holding a pad rubs that out as it passes.</p>
<div><label class="chk"><input type="checkbox" id="p-on" checked> Loop</label></div>
<p id="loop-name"></p>
<div class="acts"><label class="btn" for="loopfile">Load a loop</label><input type="file" id="loopfile" class="vh" accept="audio/*,.wav,.aif,.aiff,.mp3,.m4a,.flac,.ogg"><button type="button" id="standin" hidden>Back to the stand-in</button></div>
<p class="dim" id="loop-msg" aria-live="polite"></p>
<p class="dim hint">Pick a sound file from this device. A drum break cut to a whole number of bars works best. It is read here and kept in this browser; it is not sent anywhere. Until one is loaded, the page plays a plain break of its own.</p>
<div class="ctls">
  <div><div class="row"><span id="lbeats-l">The loop is this many beats long</span><output id="lbeats-o"></output></div><div class="chips" id="lbeatsc" role="group" aria-labelledby="lbeats-l"></div><p class="dim hint">A four-bar break is 16 beats. The page guesses when a file is loaded. Set it right if the loop runs at half or double the speed you expect.</p></div>
  <div><div class="row"><span id="lbpk-l">Loop beats to a kick</span><output id="lbpk-o"></output></div><div class="chips" id="lbpks" role="group" aria-labelledby="lbpk-l"></div><p class="dim hint">At 1, each beat of the loop takes one kick. At 1/2 the loop is twice as slow and an octave lower again. The tempo itself follows the base pitch, in Beat.</p></div>
  <div class="ctl"><label for="ltone">Tone</label><output id="ltone-o" for="ltone"></output><input type="range" id="ltone" min="0" max="1000" step="1"><p class="dim hint">A low-pass filter. Down for a muffled loop.</p></div>
  <div class="ctl"><label for="lgrit">Grit</label><output id="lgrit-o" for="lgrit"></output><input type="range" id="lgrit" min="0" max="1000" step="1"><p class="dim hint">An old sampler: fewer bits, a coarser clock, some drive.</p></div>
  <div class="ctl"><label for="lwow">Wobble</label><output id="lwow-o" for="lwow"></output><input type="range" id="lwow" min="0" max="1000" step="1"><p class="dim hint">Tape that does not run quite steadily. The pitch drifts a little and the loop still keeps time.</p></div>
</div>
<p class="sub">What is kept</p>
<div class="ctls">
  <div><div class="row"><span id="plen-l">It repeats every, in kicks</span><output id="plen-o"></output></div><div class="chips" id="plens" role="group" aria-labelledby="plen-l"></div><p class="dim hint">Longer starts as the shorter one repeated, ready to be changed. Shorter keeps the first part and drops the rest.</p></div>
  <div><span id="pgrid-l">Steps a kick</span><div class="chips" id="pgrids" role="group" aria-labelledby="pgrid-l"></div><p class="dim hint">How finely a kick is cut for the pads' rhythms. A pad's number is how many cuts it spreads over a bar of four kicks; at 0 each touch is one cut.</p></div>
  <div class="ctl"><label for="pswing">Swing</label><output id="pswing-o" for="pswing"></output><input type="range" id="pswing" min="50" max="75" step="1"><p class="dim hint">The share of each pair of steps given to the first, as on an MPC. It moves where the cuts fall, not the loop itself.</p></div>
</div>
<p class="sub">Each pad</p>
<div class="pvs">
'''+''.join(pv(v) for v in range(4))+'''</div>
<p class="dim hint">The arrows turn a pad's rhythm a step earlier or later in the bar. Wipe empties what is kept for that pad.</p>
<div class="acts"><button id="pclear" type="button">Wipe all that is kept</button></div>
</section>
'''
i=s.index('<section class="win" id="w-pads"'); j=s.index('</section>\n',i)+11; s=s[:i]+win+s[j:]
rep("'Wipe the whole loop'","'Wipe all that is kept'",2)
rep(".pv{display:grid;grid-template-columns:2.8em 1fr auto auto;column-gap:8px;align-items:center}",".pv{display:grid;grid-template-columns:1fr auto auto;column-gap:10px;align-items:center}")
rep("calc(100vh - 428px)","calc(100vh - 446px)"); rep("calc(100dvh - 428px)","calc(100dvh - 446px)")
rep("#beatline{margin-top:0;font-size:12px;line-height:1.3;white-space:pre}","#beatline{margin-top:0;font-size:12px;line-height:1.3;white-space:pre}\n#loopline{font:12px/1.3 var(--mono);color:var(--dim);max-width:9.5rem;margin-left:auto;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n#loop-name{font:14px/1.5 var(--mono);margin-top:6px;overflow-wrap:anywhere}\nlabel.btn{display:inline-flex;align-items:center;box-sizing:border-box;min-height:40px;padding:7px 11px;border:1px solid var(--ink);font-weight:bold;cursor:pointer}\n.vh{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden}\n.vh:focus-visible+button,label.btn:focus-within{outline:2px solid var(--free);outline-offset:2px}")
rep("#rec-s{position:absolute;left:17px;right:17px;top:62px;","#rec-s{position:absolute;left:17px;right:17px;top:78px;")
rep(":root{/* plan: Drift hands. The same plain page as Drift field.",":root{/* plan: Drift screw. The same plain page as Drift field.")
m=re.search(r'<meta name="claude:search" content="[^"]*">',s)
new='Drift screw is a touch instrument for a phone that slows and cuts one drum loop over a steady low kick. The loop plays locked to the kick at tape speed, so its pitch falls as it slows. Four pads are the four quarters of the loop, with the sound drawn on them: hold one and the loop cuts to the place under the finger, again and again on a Euclidean rhythm, then carries on in time when you let go. You can load a loop of your own, add tone, grit and tape wobble, and keep what you play. Above the pads is a square for placing drone tones. Also a chopped and screwed breakbeat sampler.'
assert len(new)<600,len(new); s=s.replace(m.group(0),'<meta name="claude:search" content="'+new+'">')
s=re.sub(r'<title>[^<]*</title>','<title>Drift screw</title>',s,count=1)
open(p,'w',encoding='utf-8').write(s); print('markup',len(s.encode()))
