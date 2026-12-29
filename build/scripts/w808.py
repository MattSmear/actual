# Read the 808 set's WAV files as data and report each one's format, length and level
import sys,os,wave,struct,math
d=sys.argv[1]; rows=[]
files=[]
for root,_,fs in os.walk(d):
    if os.path.basename(root)=='BDTuned': continue   # the packager's own two files, not part of the set
    files+=[(f,os.path.join(root,f)) for f in fs if f.lower().endswith('.wav')]
for f,path in sorted(files):
    try:
        w=wave.open(path,'rb'); ch,sw,sr,n=w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes(); raw=w.readframes(n); w.close()
    except Exception as e:
        rows.append((f,'unreadable: %s'%e)); continue
    if sw!=2: rows.append((f,'sample width %d'%sw)); continue
    x=struct.unpack('<%dh'%(len(raw)//2),raw)[::ch]; pk=max(1,max(abs(v) for v in x))
    # where the sound has fallen 60 dB under its peak for good
    thr=pk*0.001; end=len(x)
    while end>1 and abs(x[end-1])<thr: end-=1
    # centre of its spectrum, roughly: zero crossings a second over the first 50 ms
    m=min(len(x),int(.05*sr)); zc=sum(1 for i in range(1,m) if (x[i-1]<0)!=(x[i]<0))/(m/sr)/2
    rows.append((f,ch,sr,n/sr,end/sr,pk/32768,zc))
for r in rows:
    if len(r)==2: print(r[0],r[1])
    else: print('%-14s ch%d %5d Hz  %5.2f s  to -60 dB %5.2f s  peak %.2f  ~%5.0f Hz'%r)
tot=sum(r[3] for r in rows if len(r)>2); print(len(rows),'files,',round(tot,1),'s in all')
