/* ---------- the microphone ----------
   Microphone, in the Kit window, listens for up to 30 seconds and makes what it heard the loop, as if a file had been loaded: the drums are cut from it and the tones take their wave from it.
   The sound is taken as plain numbers through a sound context of its own and written as a WAV, so no codec stands between the voice and the cycle cut from it. That context is made in the touch itself, before the browser has answered about the microphone, because a phone lets a page start sound only from a touch.
   The page goes quiet while it listens, so that it does not record itself. Nothing is sent anywhere. */
const MICMAX=30;let micOn=null,micBusy=false;
const micSay=x=>setT($('mic-msg'),x),micSess=rec=>{try{if(navigator.audioSession)navigator.audioSession.type=rec?'play-and-record':'playback'}catch(e){}},
  micQuiet=q=>{try{if(ctx&&playing){const t=ctx.currentTime;master.gain.cancelScheduledValues(t);master.gain.setTargetAtTime(q?0:vol*vol,t,q?.03:.3)}}catch(e){}};
function micPaint(){const b=$('mic');setT(b,micOn?'End':'Microphone');b.setAttribute('aria-pressed',!!micOn);if(micOn)micSay('Listening, '+mmss((performance.now()-micOn.t0)/1000)+' of '+mmss(MICMAX)+'. Touch End when you are done.')}
/* what was heard, as a WAV: the first tenth of a second left off (a microphone often opens with a click), the quiet before the first sound and after the last cut away, and the rest brought up to full level */
function micWav(x,sr){const i0=Math.min(x.length,Math.round(.1*sr));let pk=0;for(let i=i0;i<x.length;i++){const a=Math.abs(x[i]);if(a>pk)pk=a}if(pk<2e-4)return null;
  const th=.04*pk,pad=Math.round(.03*sr);let a=i0,b=x.length-1;while(a<b&&Math.abs(x[a])<th)a++;while(b>a&&Math.abs(x[b])<th)b--;a=Math.max(i0,a-pad);b=Math.min(x.length-1,b+pad);const n=b-a+1;if(n<.15*sr)return null;
  const g=.95/pk,rate=Math.round(sr),buf=new ArrayBuffer(44+2*n),d=new DataView(buf),w=(o,s)=>{for(let i=0;i<s.length;i++)d.setUint8(o+i,s.charCodeAt(i))},fade=Math.min(n>>1,Math.round(.005*sr));
  w(0,'RIFF');d.setUint32(4,36+2*n,true);w(8,'WAVE');w(12,'fmt ');d.setUint32(16,16,true);d.setUint16(20,1,true);d.setUint16(22,1,true);d.setUint32(24,rate,true);d.setUint32(28,2*rate,true);d.setUint16(32,2,true);d.setUint16(34,16,true);w(36,'data');d.setUint32(40,2*n,true);
  for(let i=0;i<n;i++){let v=x[a+i]*g;if(i<fade)v*=i/fade;else if(n-1-i<fade)v*=(n-1-i)/fade;d.setInt16(44+2*i,Math.max(-32767,Math.min(32767,Math.round(v*32767))),true)}return buf}
async function micStart(){
  if(micOn||micBusy)return;const md=navigator.mediaDevices,AC=window.AudioContext||window.webkitAudioContext;
  if(!md||!md.getUserMedia||!AC){micSay('This browser gives a page no microphone. A voice memo loaded as a loop does the same.');return}
  micBusy=true;micSess(true);let ac=null,st=null;
  try{ac=new AC();const p=ac.resume();if(p&&p.catch)p.catch(()=>{})}catch(e){ac=null}
  try{st=await md.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:false}})}
  catch(e){micBusy=false;micSess(false);try{ac&&ac.close()}catch(e2){}
    micSay(e&&e.name==='NotFoundError'?'No microphone was found on this device.':inClaude?'Claude did not open the microphone to this page. If it asked just now, say yes and touch Microphone again. In the Claude phone app it cannot be opened: use the page on the site, or load a voice memo as a loop.':'The microphone was not allowed. Allow it for this site in the browser\u2019s settings and touch Microphone again, or load a voice memo as a loop.');return}
  micBusy=false;
  if(!ac||!ac.createScriptProcessor){for(const t of st.getTracks())try{t.stop()}catch(e){}micSess(false);try{ac&&ac.close()}catch(e){}micSay('This browser cannot take sound from the microphone here. A voice memo loaded as a loop does the same.');return}
  const bufs=[],src=ac.createMediaStreamSource(st),sp=ac.createScriptProcessor(4096,1,1),z=ac.createGain();z.gain.value=0;
  sp.onaudioprocess=e=>{bufs.push(new Float32Array(e.inputBuffer.getChannelData(0)))};src.connect(sp);sp.connect(z);z.connect(ac.destination);
  try{const p=ac.resume();if(p&&p.catch)p.catch(()=>{})}catch(e){}
  micQuiet(true);micOn={ac,st,src,sp,z,bufs,t0:performance.now(),iv:setInterval(()=>{if(!micOn)return;if((performance.now()-micOn.t0)/1000>=MICMAX)micStop();else micPaint()},250)};micPaint()}
async function micStop(){
  const m=micOn;if(!m)return;micOn=null;clearInterval(m.iv);
  try{m.sp.onaudioprocess=null;m.src.disconnect();m.sp.disconnect();m.z.disconnect()}catch(e){}
  for(const t of m.st.getTracks())try{t.stop()}catch(e){}
  const sr=m.ac.sampleRate;try{m.ac.close()}catch(e){}
  micSess(false);try{if(ctx&&playing){const p=ctx.resume();if(p&&p.catch)p.catch(()=>{})}}catch(e){}micQuiet(false);
  let N=0;for(const b of m.bufs)N+=b.length;const x=new Float32Array(N);{let o=0;for(const b of m.bufs){x.set(b,o);o+=b.length}}
  const wav=micWav(x,sr);micPaint();if(!wav){micSay(N?'Nothing was heard. Try again, closer to the microphone.':'Nothing came from the microphone.');return}
  micSay('Cutting it up \u2026');const name='your voice, '+new Date().toTimeString().slice(0,8);
  try{await takeBytes(wav,name,0);const kept=await loopKeep({name,bytes:wav});
    if(!kitOn)snKind=2;kitOn=1;KITH=[];kitVer++;wave='sample';smpApply();const T=smpTab(),hits=KIT?KIT.sl.length:0;
    micSay('Your voice, '+(srcL.length/srcSR).toFixed(1)+' s: '+hits+(hits===1?' hit':' hits')+' for the drums, '+(T?T.fr.length+(T.voiced?' places':' places, though no pitch was found,'):'no place')+' for the tones.'+(kept?'':inClaude?' It stays until this page is closed.':' It could not be kept for next time.'));
    loopSay('');paintCtl();paintOut();touch()}
  catch(e){micSay('Nothing in that could be used. Try again, closer to the microphone.')}}
$('mic').addEventListener('click',()=>{micOn?micStop():micStart()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&micOn)micStop()});
{let t0=0;$('smp-at').addEventListener('input',ev=>{sAt=ev.target.value/1000;const now=performance.now();if(now-t0>120){t0=now;smpApply()}smpSay();touch()});
  $('smp-at').addEventListener('change',()=>{smpApply();smpSay();touch()})}
paints.push(smpPaint,micPaint);
