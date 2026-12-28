import soundfile as sf, numpy as np, sys
SR=48000
o,_=sf.read('/home/claude/out/MOTTO test signal.wav')
def lag(x):
    # latency from the impulse at 0.5 s (the drum-loop cross-correlation hit its search edge on 2-track renders)
    s=int(0.5*SR); return int(np.argmax(np.abs(x[s:s+4800,0])))
def harm(seg,f,n=6):
    t=np.arange(len(seg))/SR; out=[]
    for k in range(1,n+1):
        out.append(2*np.hypot(seg@np.cos(2*np.pi*k*f*t),seg@np.sin(2*np.pi*k*f*t))/len(seg))
    return np.array(out)
def db(x): return 20*np.log10(np.maximum(x,1e-12))
def report(p):
    x,_=sf.read(p); L=lag(x); print(p,'lag',L,'samples')
    for f,st in ((100,2.0),(1000,19.4),(8000,36.8)):
        row=[]
        for d in (-40,-24,-18,-12,-6,-3,0):
            i=(d+80)//2; a=int((st+i*0.4+0.2)*SR)+L; b=a+int(0.18*SR)
            h=harm(x[a:b,0],f, 5 if f<5000 else 2); g=db(h[0])-d
            row.append(f'{d}:{g:+.2f}'+ (f' H2 {db(h[1])-db(h[0]):.0f} H3 {db(h[2])-db(h[0]):.0f}' if f<5000 else ''))
        print(f' {f}Hz', ' | '.join(row))
    T=6.0; k=np.log(1000)
    for lvl,st in ((-40,67.7),(-12,74.7),(0,81.7)):
        r=[]
        for fq in (20,30,40,50,63,80,100,150,250,500,1000,2000,5000,8000,10000,12000,15000,18000):
            t=T*np.log(fq/20)/k; a=int((st+max(t,0.03)-0.03)*SR); b=a+int(0.06*SR)
            r.append(f'{fq}:{10*np.log10(np.mean(x[a+L:b+L,0]**2)/np.mean(o[a:b,0]**2)):+.1f}')
        print(f' sweep {lvl}:',' '.join(r))
    a=int(116.2*SR); s=x[a+L:a+L+8*SR]; so=o[a:a+8*SR]
    print(' loop RMS %+.2f dB vs input, peak %.1f dBFS (input %.1f)'%(10*np.log10(np.mean(s**2)/np.mean(so**2)),db(abs(s).max()),db(abs(so).max())))
for p in sys.argv[1:]: report(p)
