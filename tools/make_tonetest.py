#!/usr/bin/env python3
"""Short test signal for EQs / tone shapers (48 kHz, 32-bit float stereo).
impulse -> linear curve; sweeps at 3 levels -> level-dependent curve (analog EQs);
staircases -> saturation from the EQ's 'iron'; pink noise -> real-world check."""
import sys, struct, numpy as np
SR=48000; db=lambda d:10**(d/20); rng=np.random.default_rng(7)
out=[]; marks=[]; pos=0
def add(name,x,gap=0.75):
    global pos
    marks.append((pos/SR,name)); out.append(x); pos+=len(x)
    out.append(np.zeros(int(gap*SR))); pos+=int(gap*SR)
def fade(x,n=96):
    w=0.5-0.5*np.cos(np.linspace(0,np.pi,n)); x[:n]*=w; x[-n:]*=w[::-1]; return x
add("lead-in",np.zeros(SR//4),gap=0)
imp=np.zeros(SR); imp[0]=0.25; add("impulse -12 dBFS (1 s)",imp)
for l in (-30,-12,0):
    T=4.0; t=np.arange(int(T*SR))/SR; k=np.log(1000)
    add(f"log sweep 20 Hz-20 kHz 4 s at {l} dBFS",fade(db(l)*np.sin(2*np.pi*20*T/k*(np.exp(t/T*k)-1))))
for f in (100,3000):
    t=np.arange(int(0.3*SR))/SR
    add(f"staircase {f} Hz -36..0 dBFS, 4 dB steps of 0.3 s",
        np.concatenate([fade(db(d)*np.sin(2*np.pi*f*t)) for d in range(-36,1,4)]))
w=np.fft.rfft(rng.standard_normal(3*SR)); k=np.arange(len(w)); k[0]=1
p=np.fft.irfft(w/np.sqrt(k),3*SR); p*=db(-20)/np.sqrt(np.mean(p**2)); add("pink noise RMS -20 dBFS (3 s)",fade(p),gap=1.0)
x=np.concatenate(out).astype(np.float32); s=np.stack([x,x],1).astype(np.float32)
path=sys.argv[1]; d=s.tobytes()
with open(path,"wb") as f:
    f.write(b"RIFF"+struct.pack("<I",36+len(d))+b"WAVE"+b"fmt "+struct.pack("<IHHIIHH",16,3,2,SR,SR*8,8,32)+b"data"+struct.pack("<I",len(d))+d)
L=[f"{t:7.3f} s  {n}" for t,n in marks]+[f"{len(x)/SR:7.3f} s  end"]
open(path.rsplit('.',1)[0]+"_timeline.txt","w").write("\n".join(L)+"\n"); print("\n".join(L))
