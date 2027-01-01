/* ---------- the fills ----------
   FL is how the fills are now, and belongs to the scene. w: what each drum does in a fill, in the faders' order: -1 goes on with its own rhythm, 0 rests, 1 adds: it goes on, and the fill's hits are put in as well. n beats long. bz how busy. ev every so many bars, 0 not. kp keeps the same fill every time, sd is which one.
   g is how much gravity, 0 none; gk is what it pulls on: 1 the hits, 2 an echo, 3 the tones.
   Six more numbers were fixed in the making of a fill until 1 Jan 2027 and now have sliders at the foot of the Beat window. With each where it begins, a fill is made exactly as before.
   ts: in a fill of more than one run, the chance a hit of the first run is kept (.45); the chance rises evenly to 1 at the last run. hd: the most steps in a row dealt to one drum (4). gh: of the hits Busy puts in, the share that are ghosts (.35).
   rs: with gravity on the hits, how loud the fill's first hit is against its last (.65). rm: and how near, in ms, one may come to a hit of the drum's own before it is left out (30). ld: how much harder the first step after the fill is struck (1.2) */
const FLN=[1,2,3,4,6,8],FLEV=[0,1,2,3,4,6,8,12,16],flDef=()=>({w:[-1,1,1,1,1,-1],n:2,gk:1,g:0,bz:.5,ev:0,kp:0,sd:1,ad:2,ts:.45,hd:4,gh:.35,rs:.65,rm:30,ld:1.2}),
  flOk=f=>!!f&&Array.isArray(f.w)&&f.w.length===6&&f.w.every(x=>typeof x==='number')&&FLN.includes(f.n)&&typeof f.g==='number'&&typeof f.bz==='number'&&f.bz>=0&&f.bz<=1&&FLEV.includes(f.ev)&&Number.isInteger(f.sd),
  /* a save from the first gravity, which cut the fill up, comes back with none. One from before fills added (no `ad`), with the parts as they then began, has the shaker go on; and one from before the hits were dealt round the drums (`ad` not 2), with the parts as they then began, takes the parts as they begin now: the shaker adds. Parts set by hand are kept */
  flCopy=f=>({w:f.w.map(x=>x<0?-1:x>0?1:0).map((x,i,w)=>!f.ad&&i===2&&w.join()==='-1,1,0,1,1,-1'?-1:x).map((x,i,w)=>f.ad!==2&&i===2&&w.join()==='-1,1,-1,1,1,-1'?1:x),ad:2,n:f.n,gk:[1,2,3].includes(f.gk)?f.gk:1,g:[1,2,3].includes(f.gk)?+clamp(f.g,0,1).toFixed(3):0,bz:+f.bz.toFixed(3),ev:f.ev,kp:f.kp?1:0,sd:f.sd,
    ts:typeof f.ts==='number'?+clamp(f.ts,0,1).toFixed(3):.45,hd:Number.isInteger(f.hd)&&f.hd>=1&&f.hd<=8?f.hd:4,gh:typeof f.gh==='number'?+clamp(f.gh,0,1).toFixed(3):.35,rs:typeof f.rs==='number'?+clamp(f.rs,.2,1).toFixed(3):.65,rm:typeof f.rm==='number'?Math.round(clamp(f.rm,0,80)):30,ld:typeof f.ld==='number'?+clamp(f.ld,1,1.6).toFixed(3):1.2});
let FL=flDef(),flPl=[],flWait=null,toneIn=null;
/* the runs the fills are made of: a beat's worth, and half a bar's. 1 skin, 2 wood, 3 snare; and in each, 1 a ghost, 2 a hit, 3 an accent */
const FILLS=[null,[{3:[1,2,2,3]},{3:[2,0,2,2]},{2:[2,2,0,0],1:[0,0,2,3]},{3:[2,2,0,0],1:[0,0,2,2]},{3:[0,2,0,3]}],
  [{3:[2,0,2,0,2,2,2,3]},{3:[2,2,0,0,0,0,0,0],2:[0,0,2,2,0,0,0,0],1:[0,0,0,0,2,2,2,3]},{3:[2,0,0,2,0,0,2,0],1:[0,0,0,0,0,0,0,2]},{3:[1,1,1,2,2,2,3,3]},{3:[0,0,2,0,2,2,0,3],1:[2,0,0,2,0,0,0,0]}]],
  FLROW=[0,1,4,2,3,5],FLTPL={1:1,2:3,3:4};   /* a fader's row in the engine; a run's drum as a fader */
/* a fill, from its number: the runs drawn, thinner at the start of a long one; then thinned or filled in, by Busy; then dealt round the drums that add, a hand of two to four steps to each in turn, in an order drawn for this fill. Every drum that adds gets its share, and a short fill is dealt in smaller hands so that more of them get one. (Until 30 Dec 2026 a drum kept the hits the runs gave it, and the runs are nearly all the snare's) */
function flMake(sd,skip){let z=(sd*2654435761)>>>0||1;const R=()=>{z^=z<<13;z>>>=0;z^=z>>>17;z^=z<<5;z>>>=0;return z/4294967296};R();R();
  const seg=FL.n===1?[1]:FL.n===3?[1,2]:new Array(FL.n/2).fill(2),S=[];
  seg.forEach((k,j)=>{const f=FILLS[k][Math.floor(R()*5)],n=4*k,last=j===seg.length-1,keep=seg.length<2?1:FL.ts+(1-FL.ts)*j/(seg.length-1);
    for(let i=0;i<n;i++){let h=null;for(const q of [3,2,1])if(f[q]&&f[q][i])h=[FLTPL[q],last?f[q][i]:Math.min(2,f[q][i])];const r=R();if(h&&i&&r>keep)h=null;S.push(h)}});
  let lastHit=0;S.forEach((h,i)=>{if(h)lastHit=i});
  for(let i=0,pd=4;i<S.length;i++){const r=R(),r2=R();if(S[i]){pd=S[i][0];if(FL.bz<.5&&i&&i!==lastHit&&r>2*FL.bz)S[i]=null}else if(FL.bz>.5&&r<.9*(2*FL.bz-1))S[i]=[pd,r2<FL.gh?1:2]}
  const w=FL.w,P=[0,1,2,3,4,5].filter(d=>w[d]>0),rows={},ord=P.slice();for(let i=ord.length-1;i>0;i--){const j=Math.floor(R()*(i+1)),t=ord[i];ord[i]=ord[j];ord[j]=t}
  const hand=P.length?Math.max(Math.min(2,FL.hd),Math.min(FL.hd,Math.floor(S.length/P.length))):FL.hd;let was=-1,to=-1,gi=-1;
  for(let i=0;i<S.length;i++){const h=S[i];if(!h||!P.length)continue;const c=Math.floor(i/hand);if(c!==was){was=c;to=ord[++gi%ord.length]}
    if(i<skip)continue;const q=FLROW[to];(rows[q]=rows[q]||new Array(S.length-skip).fill(0))[i-skip]=to===5?1+(i%3===2?1:0):h[1]}
  /* a fill adds: every drum goes on with its own rhythm but one that rests, and the engine puts the rows in around it */
  const on=[0,0,0,0,0,0];w.forEach((x,d)=>{on[FLROW[d]]=x?1:0});return{rows,on,g:FL.g>.004&&FL.gk<3?{k:FL.gk,a:FL.g}:0,rs:FL.rs,rm:FL.rm/1000,ld:FL.ld}}
/* a fill that ends on step `at`. If there is no longer room for all of it, its end is played */
function flPlan(at,hand){if(!rngPost||!chRun())return false;const s=chStep();flPl=flPl.filter(p=>p.at>s-16);if(flPl.some(p=>p.at===at))return false;const N=4*FL.n,from=Math.max(at-N,Math.ceil(s+.4));if(at-from<2)return false;
  if(!FL.kp)FL.sd=1+Math.floor(Math.random()*1e9);const f=flMake(FL.sd,N-(at-from));rngPost({fill:Object.assign(f,{from,to:at})});if(FL.g>.004&&FL.gk===3)flTones(from,at);flPl.push({at,from,sd:FL.sd,n:FL.n,on:f.on});if(hand)flWait=at;return true}
/* a drum's part changed: the fills that are waiting, and the one that is playing, are drawn again from the same number with the new parts. The engine takes a fill it already has as a change to it, and one that has begun keeps its place and its gravity */
function flAgain(){if(!rngPost||!chRun())return;const s=chStep(),n0=FL.n;for(const p of flPl){if(p.at<=s)continue;FL.n=p.n;const f=flMake(p.sd,4*p.n-(p.at-p.from));p.on=f.on;rngPost({fill:Object.assign(f,{from:p.from,to:p.at})})}FL.n=n0}
/* gravity on the tones: the fill is played as it is, and under it the whole drone is let fall. It sinks and comes back, two times a beat at first or as few as four in all, each time sooner than the last by the same ratio, and is whole again on the line. It is ahead of the amplifier, so that takes part */
function flTones(from,at){if(!toneIn||!ctx)return;const q=4*hpNow(),T0=beatTime(from/q),D=beatTime(at/q)-T0,now=ctx.currentTime;if(!(D>.05)||T0<now+.005)return;const N=Math.max(4,Math.round((at-from)/2)),r=Math.pow(24,-FL.g/(N-1)),z=1-Math.pow(r,N),up=.05,n=Math.min(4000,Math.ceil((D+up)*400)),c=new Float32Array(n),lo=.1;let k=0,a=0,b=D*(1-r)/z,was=1;
  for(let i=0;i<n;i++){const t=i/(n-1)*(D+up);while(k<N&&t>=b){was=lo+(1-lo)*Math.exp(-2.6);k++;a=b;b=k<N-1?D*(1-Math.pow(r,k+1))/z:D}
    if(k>=N||t>=D){c[i]=was+(1-was)*Math.min(1,(t-D)/up);continue}const g=b-a,at0=Math.min(.02,.3*g),x=t-a;c[i]=x<at0&&k?was+(1-was)*x/at0:lo+(1-lo)*Math.exp(-2.6*(k?(x-at0)/(g-at0):x/g))}
  c[n-1]=1;try{toneIn.gain.cancelScheduledValues(T0);toneIn.gain.setValueCurveAtTime(c,T0,D+up)}catch(e){}}
function flTonesOff(from){if(!toneIn||!ctx)return;const t=ctx.currentTime;try{toneIn.gain.cancelScheduledValues(t);toneIn.gain.setTargetAtTime(1,t,.03)}catch(e){}}
function fillPlan(at){if(fillK)flPlan(at,false)}
function fillCancel(){if(rngPost)rngPost({fill:0});if(chRun()){const s=chStep();const n=flPl.length;flPl=flPl.filter(p=>p.from<=s);if(flPl.length<n&&!flPl.some(p=>p.at>s))flTonesOff()}else{flPl=[];flTonesOff()}flWait=null}
/* the Fill button: a fill that lands on the first bar line it has room to reach. A touch while it waits calls it off */
function flThrow(){if(!chRun())return;const s=chStep(),w=flPl.find(p=>p.at===flWait&&p.from>s);if(w){fillCancel();return}
  let at=16*Math.ceil((s+4*FL.n+.3)/16);for(let k=0;k<4&&!flPlan(at,true);k++)at+=16}
function flTick(){if(!chRun()){flPl=[];flWait=null;return}const s=chStep();if(FL.ev&&!r3Touch){const P=16*FL.ev,at=(Math.floor(s/P)+1)*P;if(at-s<=4*FL.n+3)flPlan(at,false)}flPaint(s)}
function flPaint(s){const run=s!=null&&flPl.some(p=>p.from<=s&&p.at>s),wait=s!=null&&flWait!=null&&flPl.some(p=>p.at===flWait&&p.from>s);for(const id of ['fl-btn','fl-go']){const b=$(id);if(b.classList.contains('on')!==run)b.classList.toggle('on',run);if(b.classList.contains('wait')!==wait)b.classList.toggle('wait',wait)}}
/* the Fills part of the Beat window */
function flCtl(){[...$('flwc').children].forEach((b,i)=>{const w=FL.w[i];b.setAttribute('aria-pressed',w>0);setT(b.children[0],DNAME(i));setT(b.children[1],w<0?'goes on':w?'adds':'rests')});
  $('fl-ch').checked=!!fillK;$('fl-bz').value=Math.round(FL.bz*1000);$('fl-g').value=Math.round(FL.g*1000);setT($('fl-g-o'),FL.g<.005?'off':Math.round(FL.g*100)+'%');setT($('fl-bz-o'),Math.abs(FL.bz-.5)<.02?'as drawn':FL.bz<.5?'thinner':'fuller');
  for(const[id,k,v,say]of FLK){$(id).value=v(FL[k]);setT($(id+'-o'),say(FL[k]))}}
/* the six numbers of the making, as sliders: the slider, the number, the number as the slider has it, how it is said, and the slider's value as the number */
const FLK=[['fl-ts','ts',x=>Math.round(x*1000),x=>Math.round(x*100)+'%',v=>v/1000],['fl-hd','hd',x=>x,x=>x+(x===1?' step':' steps'),v=>Math.round(v)],['fl-gh','gh',x=>Math.round(x*1000),x=>Math.round(x*100)+'%',v=>v/1000],
  ['fl-rs','rs',x=>Math.round(x*1000),x=>x>.995?'level':'from '+Math.round(x*100)+'%',v=>v/1000],['fl-rm','rm',x=>x,x=>x?x+' ms':'none',v=>Math.round(v)],['fl-ld','ld',x=>Math.round(x*1000),x=>x<1.005?'as the rest':'+'+Math.round((x-1)*100)+'%',v=>v/1000]];
function flInit(){$('fl-btn').addEventListener('click',flThrow);$('fl-go').addEventListener('click',flThrow);
  for(let i=0;i<6;i++){const b=document.createElement('button');b.type='button';b.append(document.createElement('span'),document.createElement('small'));b.addEventListener('click',()=>{FL.w[i]=FL.w[i]<0?1:FL.w[i]>0?0:-1;flAgain();paintOut();touch()});$('flwc').appendChild(b)}
  $('fl-ch').addEventListener('change',ev=>{fillK=ev.target.checked?1:0;touch()});for(const[id,k,,,from]of FLK)$(id).addEventListener('input',ev=>{FL[k]=from(+ev.target.value);flAgain();flCtl();touch()});
  $('fl-def').addEventListener('click',()=>{const d=flDef();for(const[,k]of FLK)FL[k]=d[k];flAgain();flCtl();touch()});for(const[id,f]of [['fl-bz',x=>{FL.bz=x}],['fl-g',x=>{FL.g=x}]])$(id).addEventListener('input',ev=>{f(+ev.target.value/1000);paintCtl();touch()})}

/* ---------- Reset ----------
   Everything back to how the page is when nothing has been set on it, but with no tones on the square: all the scenes, the form, the kit, the cells, the fills, the levels, the tuning and the tempo. The sound goes on if it was on. Takes, and any loop or sounds that were loaded, stay.
   For half a minute the same button brings back what was there */
let DEFALL=null,rsUndo=null,rsT=0;
const allTake=()=>JSON.parse(JSON.stringify({PL:(PL.length?(PL[plI]=plTake(),PL):[plTake()]),plI,g:{base,div,kHpb,kOct,vol,rev,kitOn,kit8,kitDraw,kSpd,fMode,dSel,chMode,lineK,fUnit,FORMP,fillK,plRoam,roamLast,kF:kitF}}));
function allPut(o){const a=JSON.parse(JSON.stringify(o)),g=a.g;if(fCap)capStop();plWant=-1;fillCancel();
  base=g.base;div=g.div;kHpb=g.kHpb;kOct=g.kOct;vol=g.vol;rev=g.rev;kitOn=g.kitOn;kit8=g.kit8;kitDraw=g.kitDraw;kSpd=typeof g.kSpd==='number'?g.kSpd:.5;fMode=g.fMode;dSel=g.dSel;chMode=g.chMode;lineK=g.lineK;fUnit=g.fUnit;FORMP=g.FORMP;fillK=g.fillK;plRoam=g.plRoam;roamLast=g.roamLast;if(FS.length&&kitFOk(g.kF)&&g.kF.some(q=>q.length))kitF=g.kF;
  KITH=[];BCH=[];kitVer++;fPadSeen=null;plSeg=null;fmPage=0;PL=a.PL;plI=a.plI;plPut(PL[plI]);if(ctx){const t=ctx.currentTime;if(playing)master.gain.setTargetAtTime(vol*vol,t,.05);wet.gain.setTargetAtTime(rev?.6:0,t,.15)}
  paintPlaces();paintCtl();paintList();paintOut();dirty=true;save()}
function rsEnd(){clearTimeout(rsT);rsUndo=null;setT($('reset'),'Reset')}
$('reset').addEventListener('click',()=>{if(rsUndo){const u=rsUndo;rsEnd();allPut(u);return}if(!DEFALL)return;const u=allTake();allPut(DEFALL);rsUndo=u;setT($('reset'),'Undo');clearTimeout(rsT);rsT=setTimeout(rsEnd,30000)});
