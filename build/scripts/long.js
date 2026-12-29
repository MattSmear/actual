  /* a longer pattern: the pattern of n steps taken len times over, with a rule for how those turns differ. The first turn is always the plain pattern.
     form 0, fuller: the turns are neighbouring Euclidean rhythms. Every second turn has one more hit, every fourth two more, the eighth three more
       (a pattern with fewer than three rests loses hits instead). Step 0 of every turn stays a large hit.
     form 1, walk: every later turn is the plain pattern with one small change, a small hit left out or one put into a rest, one place earlier each turn.
     form 2, drift: every turn copies the one before and changes one small thing, picked by chance from the seed. Then it starts again from the plain pattern.
     Walk and drift never touch the large and middle hits, so those keep their places against the kick. */
  static long(k,n,rot,len,form,seed){
    n=Math.max(1,Math.min(64,n|0));k=Math.max(0,Math.min(n,k|0));len=Math.max(1,Math.min(8,len|0));
    const base=Hits.pattern(k,n,0),flat=[],free=[];
    for(let j=0;j<n;j++)if(base[j]<=0)free.push(j);                 /* rests and small hits: where a change may fall */
    let cur=base,s=(seed|0)||1;const used=new Set();
    for(let b=0;b<len;b++){
      let bar=base;
      if(b>0&&k>0){
        if(form===0){let d=0;for(let x=b+1;!(x&1);x>>=1)d++;bar=Hits.pattern(k+3<=n?k+d:Math.max(1,k-d),n,0)}
        else if(free.length){
          if(form===1){bar=base.slice();const j=free[free.length-1-((b-1)%free.length)];bar[j]=bar[j]<0?0:-1}
          else{if(used.size>=free.length)used.clear();let i;do{s^=s<<13;s^=s>>>17;s^=s<<5;i=(s>>>0)%free.length}while(used.has(i));used.add(i);
            const j=free[i];cur=cur.slice();cur[j]=cur[j]<0?0:-1;bar=cur}}}
      for(let j=0;j<n;j++)flat.push(bar[j])}
    const N=flat.length,out=new Array(N);rot=(((rot|0)%N)+N)%N;for(let j=0;j<N;j++)out[j]=flat[(j+rot)%N];return out}
