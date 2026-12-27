#!/usr/bin/env python3
"""Reverb test signal (48 kHz, 32-bit float stereo). Long gaps so tails decay fully.
Two identical impulses 12.5 s apart show how much the reverb's modulation changes the tail;
L-only / R-only impulses give the full stereo matrix (L->L, L->R, R->L, R->R)."""
import sys, struct, numpy as np
SR=48000; db=lambda d:10**(d/20); rng=np.random.default_rng(3)
out=[]; marks=[]; pos=0
def add(name,L,R=None,gap=12.0):
    global pos
    R=L if R is None else R
    marks.append((pos/SR,name)); out.append(np.stack([L,R],1)); pos+=len(L)
    out.append(np.zeros((int(gap*SR),2))); pos+=int(gap*SR)
def imp(a=0.5): x=np.zeros(64); x[0]=a; return x
z=np.zeros(64)
add("lead-in",np.zeros(SR//2),gap=0)
add("impulse -6 dBFS, both channels (A)",imp())
add("impulse -6 dBFS, both channels (B, identical: modulation check)",imp())
add("impulse -6 dBFS, LEFT only",imp(),z)
add("impulse -6 dBFS, RIGHT only",z,imp())
add("impulse -30 dBFS, both channels (level check)",imp(db(-30)))
w=np.fft.rfft(rng.standard_normal(int(0.03*SR))); k=np.arange(len(w)); k[0]=1
p=np.fft.irfft(w/np.sqrt(k),int(0.03*SR)); p*=db(-12)/np.sqrt(np.mean(p**2)); p*=np.hanning(len(p))
add("pink noise burst 30 ms",p,gap=10.0)
T=8.0; t=np.arange(int(T*SR))/SR; kk=np.log(1000)
sw=db(-12)*np.sin(2*np.pi*20*T/kk*(np.exp(t/T*kk)-1)); n=480; sw[:n]*=np.linspace(0,1,n); sw[-n:]*=np.linspace(1,0,n)
add("log sweep 20 Hz-20 kHz, 8 s, -12 dBFS",sw)
# short drum figure: kick, snare, hats, 2 bars at 100 BPM, then silence for the tail
step=int(SR*60/100/4); N=step*32; L=np.zeros(N)
def put(at,x): e=min(N,at+len(x)); L[at:e]+=x[:e-at]
for i in range(32):
    tt=np.arange(int(0.3*SR))/SR
    if i%16 in (0,10): put(i*step,0.7*np.sin(2*np.pi*np.cumsum(50+100*np.exp(-tt/0.03))/SR)*np.exp(-tt/0.1))
    if i%8==4: put(i*step,(0.4*rng.standard_normal(len(tt))*np.exp(-tt/0.05)+0.3*np.sin(2*np.pi*200*tt)*np.exp(-tt/0.04)))
    if i%2==0: h=np.diff(rng.standard_normal(2400),prepend=0)*0.08*np.exp(-np.arange(2400)/500); put(i*step,h)
L*=db(-6)/abs(L).max()
add("drum figure, 2 bars at 100 BPM",L,gap=10.0)
x=np.concatenate(out).astype(np.float32); d=x.tobytes(); path=sys.argv[1]
with open(path,"wb") as f:
    f.write(b"RIFF"+struct.pack("<I",36+len(d))+b"WAVE"+b"fmt "+struct.pack("<IHHIIHH",16,3,2,SR,SR*8,8,32)+b"data"+struct.pack("<I",len(d))+d)
lines=[f"{t:7.2f} s  {n}" for t,n in marks]+[f"{len(x)/SR:7.2f} s  end"]
open(path.rsplit('.',1)[0]+"_timeline.txt","w").write("\n".join(lines)+"\n"); print("\n".join(lines))
