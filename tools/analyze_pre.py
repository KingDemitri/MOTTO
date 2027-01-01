import sys; sys.path.insert(0,'/home/claude/motto/tools')
import soundfile as sf, numpy as np
from analyze_tape import harm, db, o, SR
T=6.0;k=np.log(1000)
for p in sys.argv[1:]:
    x,_=sf.read(p); s=int(0.5*SR); L=int(np.argmax(abs(x[s:s+4800,0])))
    def g(f,st,d):
        i=(d+80)//2; a=int((st+i*0.4+0.2)*SR)+L; h=harm(x[a:a+int(0.18*SR),0],f,5); return [db(h[0])-d]+[db(h[m])-db(h[0]) for m in range(1,5)]
    def sw(st,fq):
        t=T*np.log(fq/20)/k; a=int((st+max(t,0.03)-0.03)*SR)+L; b=a+int(0.06*SR)
        return 10*np.log10(np.mean(x[a:b,0]**2)/np.mean(o[a-L:b-L,0]**2)+1e-30)
    print(p.split('/')[-1],f'L{L} peak {20*np.log10(abs(x).max()):.1f}')
    for d in (-40,-20,-12,-6,0):
        v=g(1000,19.4,d); w=g(100,2.0,d); print(f'   {d:>4} dBFS 1k gain {v[0]:+.1f} H2..H5 '+' '.join(f'{q:.0f}' for q in v[1:])+f' | 100Hz gain {w[0]:+.1f} H2 {w[1]:.0f} H3 {w[2]:.0f}')
    for lv,st in ((-40,67.7),(0,81.7)): print(f'   sweep {lv}: '+' '.join(f'{f}:{sw(st,f):+.1f}' for f in (20,30,50,100,200,1000,5000,10000,15000,19000)))
    dl=int(116.2*SR)+L; seg=x[dl:dl+int(8*SR),0]; si=o[dl-L:dl-L+int(8*SR),0]
    cr=lambda z: 20*np.log10(abs(z).max()/np.sqrt(np.mean(z**2)))
    print('   loop crest in %.1f out %.1f, rms %+.1f'%(cr(si),cr(seg),10*np.log10(np.mean(seg**2)/np.mean(si**2))))
