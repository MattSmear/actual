# a spectrogram picture of a recording, to look at: time left to right, 0 to fmax Hz bottom to top
import sys, wave, numpy as np
from PIL import Image
def spec(path, fmax=5000, F=4096, hop=256, t0=0.3, t1=None):
    w=wave.open(path); sr=w.getframerate(); n=w.getnframes(); ch=w.getnchannels(); x=np.frombuffer(w.readframes(n),dtype=np.int16).reshape(-1,ch).astype(np.float32)/32768; x=x[:,0]
    a=int(t0*sr); b=int(t1*sr) if t1 else len(x); x=x[a:b]
    win=np.hanning(F); cols=[]
    for s in range(0,len(x)-F,hop): cols.append(np.abs(np.fft.rfft(x[s:s+F]*win))[:int(fmax*F/sr)])
    S=20*np.log10(np.array(cols).T+1e-6); S=np.clip((S-S.max()+70)/70,0,1); S=S[::-1]
    img=Image.fromarray((255*S**1.2).astype(np.uint8)); return img
imgs=[spec(p,*(float(v) for v in sys.argv[2].split(','))) if False else spec(p) for p in sys.argv[3:]]
W=max(i.width for i in imgs); H=sum(i.height for i in imgs)+8*(len(imgs)-1); out=Image.new('L',(W,H),80); y=0
for i in imgs: out.paste(i,(0,y)); y+=i.height+8
sc=float(sys.argv[2]); out=out.resize((int(W*sc),int(H*sc*0.55))); out.save(sys.argv[1]); print(out.size)
