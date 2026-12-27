import soundfile as sf, numpy as np, sys
from scipy.signal import butter, sosfilt
SR=48000
def db(x): return 10*np.log10(x+1e-30)
def edc(ir):
    e=np.cumsum(ir[::-1]**2)[::-1]; return db(e/e[0])
def rt(ir):
    d=edc(ir); t=np.arange(len(d))/SR
    i5=np.argmax(d<=-5); i25=np.argmax(d<=-25); i35=np.argmax(d<=-35)
    t20=(t[i25]-t[i5])*3 if i25>i5 else np.nan; t30=(t[i35]-t[i5])*2 if i35>i5 else np.nan
    return t20,t30
def band(x,lo,hi):
    sos=butter(4,[lo,hi],btype='band',fs=SR,output='sos'); return sosfilt(sos,x)
def report(path):
    x,_=sf.read(path)
    print(path, x.shape, 'peak dBFS %.1f'%(20*np.log10(abs(x).max())))
    s=int(0.5*SR)
    seg=x[s-480:s+int(11.5*SR)]
    L=seg[:,0]; R=seg[:,1]
    # direct sound: sample at impulse time
    d0=np.abs(seg[480-5:480+5]).max(); print('  level at impulse sample: %.3f (dry impulse is 0.5)'%d0)
    on=np.argmax(np.abs(L)>np.abs(L).max()*0.05)-480; print('  first energy (5%% of peak) at %.1f ms after the impulse'%(on/SR*1000))
    pk=np.argmax(np.abs(L))-480; print('  biggest peak at %.1f ms'%(pk/SR*1000))
    m=(L+R)/2
    t20,t30=rt(m[480:]); print('  broadband T20 %.2f s  T30 %.2f s'%(t20,t30))
    for lo,hi in ((63,125),(125,250),(250,500),(500,1000),(1000,2000),(2000,4000),(4000,8000),(8000,16000)):
        b=band(m[480:],lo,hi); print('   %5d-%5d Hz  T20 %.2f  T30 %.2f'%((lo,hi)+rt(b)))
    # stereo: correlation of tail
    a=480+int(0.05*SR); b=480+int(1.0*SR)
    print('  L/R correlation 50 ms-1 s: %.2f'%np.corrcoef(L[a:b],R[a:b])[0,1])
    # modulation: impulse A vs B (12 s later)
    sB=int(12.5*SR); B=x[sB-480:sB+int(11.5*SR)]
    n=min(len(seg),len(B)); diff=seg[:n]-B[:n]
    for t0,t1 in ((0,0.1),(0.1,0.5),(0.5,1.5),(1.5,3)):
        i,j=480+int(t0*SR),480+int(t1*SR)
        print('   A vs B difference %.1f-%.1f s: %.1f dB below the tail'%(t0,t1, db(np.sum(seg[i:j]**2))-db(np.sum(diff[i:j]**2))))
    # L-only impulse: cross-feed
    sL=int(24.5*SR); Li=x[sL:sL+int(3*SR)]
    print('  left-only impulse: R/L energy %.1f dB'%(db(np.sum(Li[:,1]**2))-db(np.sum(Li[:,0]**2))))
    # level: -30 impulse vs -6
    s30=int(48.51*SR); I30=x[s30-480:s30+int(5*SR)]
    print('  -30 dBFS impulse vs -6: %.1f dB (linear = -24.0)'%(db(np.sum(I30**2))-db(np.sum(seg[:len(I30)]**2))))
for p in sys.argv[1:]: report(p)
