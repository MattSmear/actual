/* One string for one tone: the waveform String.
   It is the string of the two guitars above, which is Karplus and Strong's: a loop of delay one cycle of the note long, with a little of the top taken off each time round. A pick fills the loop with a burst of noise, and the loop turns the burst into a note that rings and darkens.
   The burst is the guitars' too: noise with less in it the higher it goes, picked a quarter of the way along the string, and never the same twice.
   Its pitch is told to it as a number (this.ft), by whoever runs it; on the page that is the tone's own pitch, through a parameter of the audio thread, with the tones' wobble beside it in cents. The loop is that long within a few thousandths of a second, so when the tone changes note the string is on the new note at once, still ringing, as under a finger put down.
     (Until 1 Jan 2027, evening, the string measured its pitch off the tone's oscillator, crossing by crossing, and eased toward it. A change of note took a fifth of a second to arrive and slid all the way, a tone on a path never arrived, and Colour, which bends that oscillator, could put the string on another note altogether. `keep/tstr-v1.js`.)
   It has one input, the tone's own swell, before Swell depth. Where the swell stops rising, the string is picked. So it is picked on the hits of its ring, in Swells or Strikes, on its own turn, and Swell depth is left to say how much the level follows the swell as well.
   A tone that does not swell (the bottom row) is picked once and left to ring. There the loop gives back exactly what it takes from the note's own pitch, and no more, so that pitch rings on for as long as the page is open while everything above it goes, fastest at the top: over a minute or so the string settles toward a plain tone, which keeps the drone. (Giving back would also let a standing offset creep up, so the loop's average is taken out as it goes.) A tone that swells rings for about six seconds if it is not picked again.
   A string left to ring (the bottom row) is a loop that gives back exactly what it takes at the note's own pitch. Three things keep it there.
     A standing push (a value that is the same all the way round) is the one thing such a loop makes grow, because what is given back to the note is given to it too. A filter inside the loop lets none of it through (hp = in - last in + R * last hp). What that filter takes from the note, and how far ahead it puts it, are worked out at the note's pitch and given back, so the note is neither quieter nor out of tune for it. The filter reaches higher for a higher note (.3 of the square of the note's pitch, in radians a sample), which leaves every overtone still losing a little each time round.
     The loop is held to a loudest value of 1: while it is under, it gives back a hair more, and while over a hair less (one and a half times the shortfall a second).
     And if a loop ever runs away, it is emptied and picked again, so nothing of it reaches the page.
     (Until 2 Jan 2027 the standing push was followed slowly and taken off at a fixed rate. That held below about 500 Hz, which was the whole range then. With the tones' octaves a string left to ring could be far higher, and there the push outran it: the loop ran away after a minute at 600 Hz, a second and a half at 1200, at once above 4 kHz, and took the page's sound with it. `keep/tstr-v3.js`.)
   How loud (OUT): until 1 Jan 2027, night, every string came out at .6 of the loop. Read off the page, a picked string was then 12 to 16 dB under the same tone as a sine and a string left to ring 6 dB under, and Matt: "the strings need to be louder". A picked string now comes out at 1.9 (10 dB more) and one left to ring at a loudest value of 1.4 (6 dB more, which is the sine's level). `keep/tstr-v2.js` is the string before. */
class ToneStr{
  constructor(sr,f,seed){this.sr=sr;this.b=new Float32Array(8192);this.tmp=new Float32Array(8192);this.w=0;this.z=0;this.ft=f>12?f:110;this.fc=this.ft;this.pk=0;this.seed=(seed>>>0)||0x9e3779b9;
    this.lfo=-1;this.todo=0;this.hx=0;this.hy=0;this.burst=0;this.kf=1-Math.exp(-1/(.002*sr));this.hi=0;this.lo=0;this.st=0;this.base=0;this.top=0;this.flat=0;this.got=false;this.picks=0}
  rnd(){let x=this.seed;x^=x<<13;x^=x>>>17;x^=x<<5;x>>>=0;this.seed=x||0x9e3779b9;return x/2147483648-1}
  msg(o){if(o&&o.lfo!=null){const v=o.lfo?1:0;if(v!==this.lfo){this.lfo=v;if(!v)this.todo=.85}}}
  pick(vel){const b=this.b,M=b.length-1,sr=this.sr,N=Math.max(8,Math.min(8000,Math.round(sr/this.fc))),pos=Math.max(1,Math.round(N*.26)),t=this.tmp,a=Math.min(.98,1-Math.exp(-6.2832*this.fc*(.6+1.4*vel)/sr));
    let lp=0,m=0;for(let k=0;k<N;k++){lp+=a*(this.rnd()-lp);t[k]=lp;m+=lp}m/=N;
    let e=0;for(let k=N-1;k>=0;k--){t[k]=(t[k]-m)-(t[(k-pos+N)%N]-m);e+=t[k]*t[k]}
    const sc=.4*vel/Math.sqrt(e/N+1e-12),w=this.w;for(let k=0;k<N;k++){const i=(w-N+k)&M;b[i]=b[i]*.3+t[k]*sc}
    this.z=b[(w-N-1)&M];this.pk=1;this.picks++}
  /* e: the tone's swell, which may be missing; out: the string */
  run(e,out,n){const sr=this.sr,b=this.b,M=b.length-1,sh=.3,kR=1/(4*sr),dr=this.lfo===0,rho=dr?1:Math.pow(10,-3/(this.fc*6)),kf=this.kf,OUT=dr?1.4:1.9;let w=this.w,z=this.z,fc=this.fc,pk=this.pk,hx=this.hx,hy=this.hy;
    /* the numbers of a string left to ring, worked out once for this stretch: R is the pole of the filter that keeps a standing push out of the loop, hg what that filter takes from the note's own pitch, hd how far ahead it puts it (in samples), ka how hard the loop is held to a loudest value of 1 */
    let R=0,hg=1,hd=0,ka=0;if(dr){const w0=6.283185307*fc/sr,c=1-Math.cos(w0),wc=Math.min(.5,.3*w0*w0);R=1-wc;hg=Math.sqrt((wc*wc+2*R*c)/(2*c));
      /* hd: the filter's lead, less what the loop's own smoothing really holds the note back by beyond the .3 of a sample it is reckoned at (the two differ only high up) */
      hd=((Math.PI-w0)/2-Math.atan2(R*Math.sin(w0),1-R*Math.cos(w0)))/w0-(Math.atan2(sh*Math.sin(w0),1-sh+sh*Math.cos(w0))/w0-sh);ka=1.5/fc}
    if(this.todo){this.pick(this.todo*(1+.1*this.rnd()));this.todo=0;z=this.z;pk=this.pk}
    for(let i=0;i<n;i++){
      if(e&&this.lfo!==0){const v=e[i];if(!this.got){this.got=true;this.hi=this.lo=this.base=this.top=v}
        if(v>this.hi)this.hi=v;else this.hi+=(v-this.hi)*kR;if(v<this.lo)this.lo=v;else this.lo+=(v-this.lo)*kR;const H=.15*(this.hi-this.lo);
        if(!this.st){if(v<this.base)this.base=this.top=v;if(v>this.top){this.top=v;this.flat=0}else if(H>1e-5&&this.top-this.base>=H&&++this.flat>=3){this.w=w;this.z=z;this.fc=fc;this.pick(1+.1*this.rnd());z=this.z;pk=this.pk;this.st=1;this.base=v}}
        else{if(v<this.base)this.base=v;else if(v>this.base+.5*H){this.st=0;this.top=v;this.flat=0}}}
      fc+=(this.ft-fc)*kf;
      if(pk>1e-6){const x=w-sr/fc+sh-hd,xi=Math.floor(x);let et=x-xi;
      /* left to ring, the reading between two samples is weighted so that the note's own pitch is held back by exactly the part of a sample asked for (a plain weighting is a little off high up, and a loop that gives back everything has to be exact) */
      if(dr){const w0=6.283185307*fc/sr,a=Math.sin(et*w0),q=a+Math.sin((1-et)*w0);if(q>1e-9)et=a/q}
      const v0=b[xi&M],v=v0+(b[(xi+1)&M]-v0)*et;let y=rho*(v+(z-v)*sh);
        if(dr){const c=1-Math.cos(6.283185307*fc/sr);y*=hg/Math.sqrt((1-2*sh*(1-sh)*c)*(1-2*et*(1-et)*c));const h=y-hx+R*hy;hx=y;hy=h;y=h*(1+(pk>2?-1:1-pk)*ka)}
        if(!(y>-16&&y<16)){b.fill(0);y=0;hx=hy=0;pk=0;this.z=0;if(dr)this.todo=1;this.burst=(this.burst|0)+1}   /* a loop that has run away is emptied, and a string left to ring is picked again: it must never reach the page's output */
        z=pk?v:0;b[w&M]=y;w=(w+1)&M;out[i]=y*OUT;const ay=y<0?-y:y;pk=ay>pk?ay:pk*.99995}
      else{out[i]=0;w=(w+1)&M}}
    this.w=w;this.z=z;this.fc=fc;this.pk=pk;this.hx=hx;this.hy=hy}
}
