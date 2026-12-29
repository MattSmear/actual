/* ---------- the fills ----------
   FL is how the fills are now, and belongs to the scene. w: what each fader's drum does in a fill: -1 goes on with its own rhythm, 0 rests, and above that how big a share of the fill it takes. n beats long. g the gravity, -5 to 5: 0 none, above it falls, below it rises, and the further from the middle the longer the first piece.
   fd how much quieter the shorter pieces are. bz how busy. ev every so many bars, 0 not. kp keeps the same fill every time, sd is which one */
const FLN=[1,2,3,4,6,8],FLM=[0,8,6,4,3,2],FLEV=[0,1,2,3,4,6,8,12,16],FM_FILL=7,flDef=()=>({w:[-1,1,0,1,1,-1],n:2,g:4,fd:.5,bz:.5,ev:0,kp:0,sd:1}),
  flOk=f=>!!f&&Array.isArray(f.w)&&f.w.length===6&&f.w.every(x=>typeof x==='number'&&x>=-1&&x<=1)&&FLN.includes(f.n)&&Number.isInteger(f.g)&&Math.abs(f.g)<=5&&[f.fd,f.bz].every(x=>typeof x==='number'&&x>=0&&x<=1)&&FLEV.includes(f.ev)&&Number.isInteger(f.sd),
  flCopy=f=>({w:f.w.map(x=>x<0?-1:+x.toFixed(3)),n:f.n,g:f.g,fd:+f.fd.toFixed(3),bz:+f.bz.toFixed(3),ev:f.ev,kp:f.kp?1:0,sd:f.sd});
let FL=flDef(),flPl=[],flWait=null;
/* the runs the fills are made of: a beat's worth, and half a bar's. 1 skin, 2 wood, 3 snare; and in each, 1 a ghost, 2 a hit, 3 an accent */
const FILLS=[null,[{3:[1,2,2,3]},{3:[2,0,2,2]},{2:[2,2,0,0],1:[0,0,2,3]},{3:[2,2,0,0],1:[0,0,2,2]},{3:[0,2,0,3]}],
  [{3:[2,0,2,0,2,2,2,3]},{3:[2,2,0,0,0,0,0,0],2:[0,0,2,2,0,0,0,0],1:[0,0,0,0,2,2,2,3]},{3:[2,0,0,2,0,0,2,0],1:[0,0,0,0,0,0,0,2]},{3:[1,1,1,2,2,2,3,3]},{3:[0,0,2,0,2,2,0,3],1:[2,0,0,2,0,0,0,0]}]],
  FLROW=[0,1,4,2,3,5],FLTPL={1:1,2:3,3:4};   /* a fader's row in the engine; a run's drum as a fader */
/* a fill, from its number: the runs drawn, thinner at the start of a long one; then thinned or filled in, by Busy; then given to the drums. A group of hits on one drum stays together. A drum keeps the groups the runs give it, unless others have been given a share as well */
function flMake(sd,skip){let z=(sd*2654435761)>>>0||1;const R=()=>{z^=z<<13;z>>>=0;z^=z>>>17;z^=z<<5;z>>>=0;return z/4294967296};R();R();
  const seg=FL.n===1?[1]:FL.n===3?[1,2]:new Array(FL.n/2).fill(2),S=[];
  seg.forEach((k,j)=>{const f=FILLS[k][Math.floor(R()*5)],n=4*k,last=j===seg.length-1,keep=seg.length<2?1:.45+.55*j/(seg.length-1);
    for(let i=0;i<n;i++){let h=null;for(const q of [3,2,1])if(f[q]&&f[q][i])h=[FLTPL[q],last?f[q][i]:Math.min(2,f[q][i])];const r=R();if(h&&i&&r>keep)h=null;S.push(h)}});
  let lastHit=0;S.forEach((h,i)=>{if(h)lastHit=i});
  for(let i=0,pd=4;i<S.length;i++){const r=R(),r2=R();if(S[i]){pd=S[i][0];if(FL.bz<.5&&i&&i!==lastHit&&r>2*FL.bz)S[i]=null}else if(FL.bz>.5&&r<.9*(2*FL.bz-1))S[i]=[pd,r2<.35?1:2]}
  if(FL.g&&!S[skip])S[skip]=[(S.find((h,i)=>h&&i>skip)||[4])[0],2];
  const w=FL.w,P=[0,1,2,3,4,5].filter(d=>w[d]>0),rows={};let was=-1,to=-1;
  for(let i=0;i<S.length;i++){const r=R(),r2=R(),h=S[i];if(!h||!P.length){if(i%4===3)was=-1;continue}
    if(h[0]!==was){was=h[0];const own=Math.max(0,w[was]),o=P.filter(d=>d!==was).map(d=>[d,[1,3,4].includes(d)?(own>0?Math.max(0,w[d]-own):w[d]):w[d]]),T=o.reduce((a,x)=>a+x[1],0);
      if(own>0&&r<own/(own+T))to=was;else{let x=r2*T;to=o.length?o[o.length-1][0]:was;for(const[d,v]of o){if(x<v){to=d;break}x-=v}}}
    if(i<skip)continue;const q=FLROW[to];(rows[q]=rows[q]||new Array(S.length-skip).fill(0))[i-skip]=to===5?1+(i%3===2?1:0):h[1]}
  const on=[0,0,0,0,0,0];w.forEach((x,d)=>{on[FLROW[d]]=x<0?1:0});return{rows,on,g:FL.g?{m:FLM[Math.abs(FL.g)],up:FL.g<0?1:0,fade:FL.fd}:0}}
/* a fill that ends on step `at`. If there is no longer room for all of it, its end is played */
function flPlan(at,hand){if(!rngPost||!chRun())return false;const s=chStep();flPl=flPl.filter(p=>p.at>s-16);if(flPl.some(p=>p.at===at))return false;const N=4*FL.n,from=Math.max(at-N,Math.ceil(s+.4));if(at-from<2)return false;
  if(!FL.kp)FL.sd=1+Math.floor(Math.random()*1e9);const f=flMake(FL.sd,N-(at-from));rngPost({fill:Object.assign(f,{from,to:at})});flPl.push({at,from});if(hand)flWait=at;return true}
function fillPlan(at){if(fillK)flPlan(at,false)}
function fillCancel(){if(rngPost)rngPost({fill:0});if(chRun()){const s=chStep();flPl=flPl.filter(p=>p.from<=s)}else flPl=[];flWait=null}
/* the Fill button: a fill that lands on the first bar line it has room to reach. A touch while it waits calls it off */
function flThrow(){if(!chRun())return;const s=chStep(),w=flPl.find(p=>p.at===flWait&&p.from>s);if(w){fillCancel();return}
  let at=16*Math.ceil((s+4*FL.n+.3)/16);for(let k=0;k<4&&!flPlan(at,true);k++)at+=16}
function flTick(){if(!chRun()){flPl=[];flWait=null;return}const s=chStep();if(FL.ev&&!r3Touch){const P=16*FL.ev,at=(Math.floor(s/P)+1)*P;if(at-s<=4*FL.n+3)flPlan(at,false)}flPaint(s)}
function flPaint(s){const b=$('fmodec').children[FM_FILL];if(!b)return;const run=s!=null&&flPl.some(p=>p.from<=s&&p.at>s),wait=s!=null&&flWait!=null&&flPl.some(p=>p.at===flWait&&p.from>s);if(b.classList.contains('on')!==run)b.classList.toggle('on',run);if(b.classList.contains('wait')!==wait)b.classList.toggle('wait',wait)}
const flW2x=w=>w<0?0:w===0?.14:.2+.8*w,flX2w=x=>x<.08?-1:x<.2?0:Math.max(.02,(x-.2)/.8);
/* the pieces a fill is cut into, as parts of its length, with how loud each is: for the picture */
function flPieces(){const m=FLM[Math.abs(FL.g)],r=1-1/m,pw=1.2*FL.fd,l=[];let x=1/m;while(x>.012&&l.length<60){l.push([x,Math.pow(x*m,pw)]);x*=r}if(FL.g<0){l.reverse();const s=l.reduce((a,q)=>a+q[0],0);if(s<1)l.unshift([1-s,0])}return l}
/* with Fill chosen the two strips are how long a fill is, in beats, and its gravity: the picture is the fill from its start to the line, a block for each piece, and the finger goes left of the middle to rise and right of it to fall */
function flStrips(g,G,mono,paper){const n=FLN.length,cw=G.sw/n;g.textAlign='left';g.fillStyle=C.ink;g.font='12px '+mono;g.fillText('Beats',4,G.ys+FDS/2);g.font='10px '+mono;g.fillText('Gravity',2,G.yt+FDS/2);
  g.lineWidth=1;g.textAlign='center';g.font='13px '+mono;FLN.forEach((v,i)=>{const x=G.sx+i*cw,on=v===FL.n;if(on){g.fillStyle=C.ink;g.fillRect(x+1,G.ys+1,cw-2,FDS-2)}g.fillStyle=on?paper:C.ink;g.fillText(String(v),x+cw/2,G.ys+FDS/2);if(i){g.fillStyle=C.rule;g.fillRect(Math.round(x)-.5,G.ys+1,1,FDS-2)}});
  g.strokeStyle=C.rule;g.strokeRect(G.sx+.5,G.ys+.5,G.sw-1,FDS-1);g.strokeRect(G.sx+.5,G.yt+.5,G.sw-1,FDS-1);
  const top=G.yt+3,h=FDS-11,ty=G.yt+FDS-6,kw=G.sw/11;
  if(FL.g){let x=0;for(const[l,a]of flPieces()){const X=G.sx+2+x*(G.sw-4),W=l*(G.sw-4),H=Math.max(a?2:0,h*a);g.fillStyle=C.ink;g.fillRect(X,top+h-H,Math.max(.8,W-(W>4?1.5:.4)),H);x+=l}}
  else{g.fillStyle=C.dim;g.font='11px '+mono;g.fillText('none',G.sx+G.sw/2,top+h/2+1)}
  g.fillStyle=C.rule;for(let i=0;i<11;i++)g.fillRect(G.sx+(i+.5)*kw-1,ty+1,2,3);g.fillStyle=C.free;g.fillRect(G.sx+(FL.g+5)*kw+2,ty,kw-4,4);
  const s=chRun()?chStep():0,p=flPl.find(q=>q.from<=s&&q.at>s);if(p){g.fillRect(G.sx+1+(s-p.from)/(p.at-p.from)*(G.sw-3),G.yt+1,2,FDS-8)}}

/* ---------- Reset ----------
   Everything back to how the page is when nothing has been set on it, but with no tones on the square: all the scenes, the form, the kit, the cells, the fills, the levels, the tuning and the tempo. The sound goes on if it was on. Takes, and any loop or sounds that were loaded, stay.
   For half a minute the same button brings back what was there */
let DEFALL=null,rsUndo=null,rsT=0;
const allTake=()=>JSON.parse(JSON.stringify({PL:(PL.length?(PL[plI]=plTake(),PL):[plTake()]),plI,g:{base,div,kHpb,kOct,vol,rev,kitOn,kit8,kitDraw,fMode,dSel,chMode,lineK,fUnit,FORMP,fillK,plRoam,roamLast,kF:kitF}}));
function allPut(o){const a=JSON.parse(JSON.stringify(o)),g=a.g;if(fCap)capStop();plWant=-1;fillCancel();
  base=g.base;div=g.div;kHpb=g.kHpb;kOct=g.kOct;vol=g.vol;rev=g.rev;kitOn=g.kitOn;kit8=g.kit8;kitDraw=g.kitDraw;fMode=g.fMode;dSel=g.dSel;chMode=g.chMode;lineK=g.lineK;fUnit=g.fUnit;FORMP=g.FORMP;fillK=g.fillK;plRoam=g.plRoam;roamLast=g.roamLast;if(FS.length&&kitFOk(g.kF)&&g.kF.some(q=>q.length))kitF=g.kF;
  KITH=[];BCH=[];kitVer++;fPadSeen=null;plSeg=null;fmPage=0;PL=a.PL;plI=a.plI;plPut(PL[plI]);if(ctx){const t=ctx.currentTime;if(playing)master.gain.setTargetAtTime(vol*vol,t,.05);wet.gain.setTargetAtTime(rev?.6:0,t,.15)}
  paintPlaces();paintCtl();paintList();paintOut();dirty=true;save()}
function rsEnd(){clearTimeout(rsT);rsUndo=null;setT($('reset'),'Reset')}
$('reset').addEventListener('click',()=>{if(rsUndo){const u=rsUndo;rsEnd();allPut(u);return}if(!DEFALL)return;const u=allTake();allPut(DEFALL);rsUndo=u;setT($('reset'),'Undo');clearTimeout(rsT);rsT=setTimeout(rsEnd,30000)});
