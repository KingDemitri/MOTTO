import soundfile as sf, numpy as np
SR=48000
o,_=sf.read('out/MOTTO test signal.wav')
def tone_amp(seg,f):
    t=np.arange(len(seg))/SR; return 2*np.hypot(seg@np.cos(2*np.pi*f*t),seg@np.sin(2*np.pi*f*t))/len(seg)
def db(x): return 20*np.log10(x+1e-12)
def static(x,f,start,lvls=(-70,-50,-30,-20,-10,0)):
    r=[]
    for d in lvls:
        i=(d+80)//2; a=int((start+i*0.4+0.2)*SR); b=a+int(0.18*SR)
        r.append(db(tone_amp(x[a:b,0],f))-d)
    return r
def envgain(x,f,start):
    # gain in dB over time for level jump section, 5 ms frames
    fr=int(0.005*SR); n=int(4.5*SR)//fr; g=[]
    for k in range(n):
        a=int(start*SR)+k*fr; seg=x[a:a+fr,0]; si=o[a:a+fr,0]
        g.append(db(np.sqrt(np.mean(seg**2)))-db(np.sqrt(np.mean(si**2))))
    return np.array(g)
def tconst(g,i0,i1):
    seg=g[i0:i1]; tgt=seg[-20:].mean(); st=seg[0]; d=tgt-st
    if abs(d)<0.5: return float('nan')
    k=np.argmax((seg-st)/d>=0.632); return k*5.0
def sweep_resp(x,start,lvl,freqs=(40,80,150,300,600,1200,2500,5000,10000,16000)):
    T=6.0; k=np.log(1000); res=[]
    for f in freqs:
        t=T*np.log(f/20)/k; a=int((start+t-0.03)*SR); b=int((start+t+0.03)*SR)
        res.append(db(np.sqrt(np.mean(x[a:b,0]**2)))-db(np.sqrt(np.mean(o[a:b,0]**2))))
    return res
def stereo(x):
    a=int(109.2*SR); b=int(110.0*SR)
    return db(np.sqrt(np.mean(x[a:b,1]**2)))-db(np.sqrt(np.mean(x[a:b,0]**2)))
def report(n):
    x,_=sf.read(f'renders/{n}.wav')
    out=[n]
    for f,st in ((100,2.0),(1000,19.4),(8000,36.8)):
        out.append(f'  static {f:>5}Hz '+' '.join(f'{v:+5.1f}' for v in static(x,f,st)))
    for f,st in ((100,54.2),(1000,58.7),(8000,63.2)):
        g=envgain(x,f,st)
        att=tconst(g,200,400); rel=tconst(g,400,900)
        out.append(f'  jump {f:>5}Hz  attack63 {att:6.0f} ms  release63 {rel:6.0f} ms  gain@-50 {g[150:195].mean():+5.1f} @-10 {g[380:398].mean():+5.1f}')
    for lvl,st in ((-40,67.7),(-12,74.7),(0,81.7)):
        out.append(f'  sweep {lvl:>3}dB '+' '.join(f'{v:+5.1f}' for v in sweep_resp(x,st,lvl)))
    out.append(f'  stereo R-L in (L-20,R-26) section: {stereo(x):+.2f} dB (input -6.00)')
    pn=[db(np.sqrt(np.mean(x[int(s*SR):int((s+2)*SR)]**2))) for s in (88.7,91.7,94.7,97.7)]
    out.append('  pink out RMS '+' '.join(f'{v:6.1f}' for v in pn)+'   (in -63 -43 -23 -15)')
    a=int(116.2*SR); b=int(124.2*SR); s=x[a:b]
    out.append(f'  loop RMS {db(np.sqrt(np.mean(s**2))):.1f} peak {db(abs(s).max()):.1f}')
    print('\n'.join(out))
import sys
for n in sys.argv[1:]: report(n)
