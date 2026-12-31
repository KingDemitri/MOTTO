import soundfile as sf, numpy as np, sys
from scipy.signal import fftconvolve
SR=48000; o,_=sf.read('/home/claude/out/Tone test signal.wav'); b=o[:,0]; n=len(b); N=1<<21
FR=(20,30,40,50,63,80,100,150,200,300,500,1000,2000,3000,5000,8000,10000,12000,16000,20000)
k=np.log(1000)
def resp(x):
    c=fftconvolve(x[:int(40*SR),0],b[:int(12*SR)][::-1],'full'); L=int(np.argmax(abs(c))-(int(12*SR)-1))
    L=0; X=np.fft.rfft(x[L:L+n,0],N); B=np.fft.rfft(b,N); f=np.fft.rfftfreq(N,1/SR); H=X/(B+1e-12)
    out=[20*np.log10(np.median(np.abs(H[(f>q/1.04)&(f<q*1.04)]))) for q in FR]
    return L,out,f,H
def swlev(x,L,st,fq,T=4.0):
    tt=T*np.log(fq/20)/k; a=int((st+max(tt,0.03)-0.03)*SR); bb=a+int(0.06*SR)
    return 10*np.log10(np.mean(x[a+L:bb+L,0]**2)/np.mean(o[a:bb,0]**2))
def harm3(x,L,d,f=100,st=16.25):
    i=(d+36)//4; a=int((st+i*0.3+0.08)*SR)+L; s=x[a:a+int(0.18*SR),0]; t=np.arange(len(s))/SR
    h=[2*np.hypot(s@np.cos(2*np.pi*m*f*t),s@np.sin(2*np.pi*m*f*t))/len(s) for m in (1,2,3)]
    return 20*np.log10(h[1]/h[0]+1e-12),20*np.log10(h[2]/h[0]+1e-12)
if __name__=='__main__':
    print('freqs',' '.join(str(q) for q in FR))
    for p in sys.argv[1:]:
        x,_=sf.read(p); L,r,f,H=resp(x)
        d=[swlev(x,L,6.75,q)-swlev(x,L,2.0,q) for q in (100,1000,10000)]
        h=harm3(x,L,0)
        print(p.split('/')[-1],'lag',L,' '.join(f'{v:+.1f}' for v in r),f'| loud-vs-quiet sweep 100/1k/10k {d[0]:+.1f}/{d[1]:+.1f}/{d[2]:+.1f} | 100Hz@0 H2/H3 {h[0]:.0f}/{h[1]:.0f}')
