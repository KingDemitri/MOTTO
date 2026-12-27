import soundfile as sf, numpy as np, sys
SR=48000
o,_=sf.read('out/MOTTO test signal.wav')
def load(n):
    x,_=sf.read(f'renders/{n}.wav'); return x
def lat(x):
    # latency from drum loop xcorr
    s=int(116.2*SR); e=s+SR*4
    c=np.correlate(x[s:e+2000,0],o[s:e,0],'valid'); return int(np.argmax(abs(c)))
def tone_amp(seg,f):
    t=np.arange(len(seg))/SR; c=np.cos(2*np.pi*f*t); s=np.sin(2*np.pi*f*t)
    return 2*np.hypot(seg@c,seg@s)/len(seg)
def stair(x,f,start,lag):
    out=[]
    for i,d in enumerate(range(-80,1,2)):
        a=int((start+i*0.4+0.2)*SR)+lag; b=a+int(0.18*SR)
        out.append((d,20*np.log10(tone_amp(x[a:b,0],f)+1e-12)))
    return out
if __name__=='__main__':
    n=sys.argv[1]; x=load(n); L=lat(x); print('latency',L)
    for f,st in ((100,2.0),(1000,19.4),(8000,36.8)):
        r=stair(x,f,st,L)
        print(f, ' '.join(f'{d}:{v-d:+.1f}' for d,v in r[::2]))
