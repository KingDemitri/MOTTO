#!/usr/bin/env python3
"""Sub test signal for subharmonic / bass enhancers (48 kHz float stereo)."""
import sys, struct, numpy as np
SR=48000; db=lambda d:10**(d/20); out=[]; marks=[]; pos=0
def add(name,x,gap=0.75):
    global pos
    marks.append((pos/SR,name)); out.append(x); pos+=len(x); out.append(np.zeros(int(gap*SR))); pos+=int(gap*SR)
def fade(x,n=480):
    w=0.5-0.5*np.cos(np.linspace(0,np.pi,n)); x[:n]*=w; x[-n:]*=w[::-1]; return x
t=lambda s: np.arange(int(s*SR))/SR
add("lead-in",np.zeros(SR//4),gap=0)
for f in (40,60,80,100,120,160,240,320):
    add(f"steady sine {f} Hz, -12 dBFS, 1.5 s",fade(db(-12)*np.sin(2*np.pi*f*t(1.5))))
add("staircase 100 Hz -48..0 dBFS, 4 dB steps of 0.5 s",np.concatenate([fade(db(d)*np.sin(2*np.pi*100*t(0.5)),240) for d in range(-48,1,4)]))
T=6.0; tt=t(T); f=200*np.exp(np.log(40/200)*tt/T); add("glide 200 -> 40 Hz, 6 s, -12 dBFS",fade(db(-12)*np.sin(2*np.pi*np.cumsum(f)/SR)))
add("two tones 100 + 150 Hz, each -18 dBFS, 2 s",fade(db(-18)*(np.sin(2*np.pi*100*t(2))+np.sin(2*np.pi*150*t(2)))))
saw=sum(np.sin(2*np.pi*k*110*t(2))/k for k in range(1,40)); add("saw 110 Hz, -12 dBFS peak-ish, 2 s",fade(db(-12)*saw/np.abs(saw).max()))
# kick + bass loop, 120 BPM, 2 bars
step=int(SR*0.125); N=step*32; L=np.zeros(N)
for i in range(32):
    a=i*step
    if i%8 in (0,3,6):
        k=t(0.4); fr=50+150*np.exp(-k/0.03); s=0.8*np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-k/0.15); e=min(N,a+len(s)); L[a:e]+=s[:e-a]
notes=[55,55,73.4,49]
for b in range(4):
    n=step*8; k=t(n/SR); s=0.3*np.tanh(2*np.sin(2*np.pi*notes[b]*k)); s[:200]*=np.linspace(0,1,200); s[-400:]*=np.linspace(1,0,400); L[b*n:(b+1)*n]+=s
L*=db(-3)/np.abs(L).max(); add("kick + bass loop, 2 bars at 120 BPM",L,gap=1.0)
x=np.concatenate(out).astype(np.float32); s2=np.stack([x,x],1).astype(np.float32); d=s2.tobytes(); p=sys.argv[1]
with open(p,"wb") as fh: fh.write(b"RIFF"+struct.pack("<I",36+len(d))+b"WAVE"+b"fmt "+struct.pack("<IHHIIHH",16,3,2,SR,SR*8,8,32)+b"data"+struct.pack("<I",len(d))+d)
lines=[f"{tm:7.2f} s  {nm}" for tm,nm in marks]+[f"{len(x)/SR:7.2f} s  end"]
open(p.rsplit('.',1)[0]+"_timeline.txt","w").write("\n".join(lines)+"\n"); print("\n".join(lines))
