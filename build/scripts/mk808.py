# A selection of the TR-808 sample set (Michael Fischer, Technopolis, 1994), read from its WAV files as data and written out as a table for the page.
# Each sound is the original samples, 16 bit at 44.1 kHz, cut where it has died away (60 dB under its peak) and faded over its last few milliseconds; the longest are stopped a little sooner.
import sys,os,wave,struct,base64,json
src=sys.argv[1]; out=sys.argv[2]
# name, drum (0 kick, 1 skin, 2 wood, 3 snare, 4 shaker), longest it may run in seconds
SEL=[('BD0050',0,1.1),('BD5050',0,1.1),('BD0025',0,1.1),('BD5025',0,1.1),('BD5000',0,1.1),
     ('LC50',1,.7),('MC50',1,.7),('HC50',1,.7),('LT50',1,.7),('MT50',1,.7),('HT50',1,.7),
     ('CL',2,.6),('RS',2,.6),('CB',2,.6),
     ('SD5050',3,.5),('SD0050',3,.5),('SD2575',3,.5),('SD7525',3,.5),('SD5000',3,.5),('CP',3,.9),
     ('CH',4,.5),('MA',4,.5),('OH00',4,.5),('OH25',4,.5),('OH50',4,.5)]
rows=[]; tot=0
for name,q,cap in SEL:
    d=os.path.join(src,''.join(c for c in name if c.isalpha())); f=os.path.join(d,name+'.WAV')
    w=wave.open(f,'rb'); assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,44100),name; n=w.getnframes(); x=list(struct.unpack('<%dh'%n,w.readframes(n))); w.close()
    pk=max(abs(v) for v in x); end=n
    while end>1 and abs(x[end-1])<pk*.001: end-=1
    end=min(n,end+441); capped=end>int(cap*44100)
    if capped: end=int(cap*44100)
    x=x[:end]; fade=int((.08 if capped else .008)*44100)
    for i in range(fade): x[end-1-i]=int(round(x[end-1-i]*i/fade))
    raw=struct.pack('<%dh'%end,*x); tot+=len(raw)
    rows.append([name,q,50 if q==0 else 0,base64.b64encode(raw).decode()])
    print('%-7s drum %d  %.2f s%s  peak %.2f'%(name,q,end/44100,' (stopped early)' if capped else '',pk/32768))
js='/* A selection of the Roland TR-808 Rhythm Composer Sound Sample Set 1.0.0 (1994) by Michael Fischer (Technopolis): 25 of its 116 sounds, the original samples (16 bit, 44.1 kHz, mono), each cut where it has died away. name, drum, settled pitch in Hz (bass drums only), samples in base64 */\nconst K8T='+json.dumps(rows,separators=(',',':'))+';\n'
open(out,'w').write(js); print(len(rows),'sounds,',round(tot/88200,2),'s,',tot,'bytes of samples,',len(js),'bytes of table')
