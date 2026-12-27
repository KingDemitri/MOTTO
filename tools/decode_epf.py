import xml.etree.ElementTree as ET, glob, os, sys, json
def load(p):
    r=ET.parse(p).getroot(); d={}
    for e in r.iter('entry'):
        t=e.get('type'); v=e.get('value')
        d[e.get('id')]= float(v) if t.startswith('float') else v
    return d
def hz(v): return 20*1000**v
def ms(v): return 0.1*50000**v
def thr(v): return 80*v-80
def gain(v): return 48*v-24
K=0.776   # shared skew of both ratio knobs, fitted to 7 readouts (error < 1.3%)
def _r(c): return 'inf' if abs(1-c)<1e-9 else (f"{1/(1-c):.2f}:1" if c<1 else f"{1/(1-c):.2f}:1 (neg)")
def down_ratio(v):          # 0 = 1:1, 0.5 = inf, 1 = -1:1 (upper half mirror-symmetric; verified on the upward knob (-4:1))
    if v<=0.5: return _r((2*v)**K)
    return _r(2-(2*(1-v))**K)
def up_ratio(v):            # 0 = 1:20 expander, 0.318892 = 1:1, ~0.659 = inf, 1 = -1:1
    a=0.318892; w=(1-a)/2
    if v<a: return f"1:{1/(1-0.95*((a-v)/a)**K):.2f} (expander)"   # 0 = 1:20; verified at 1:2, 1:3, 1:4, 1:10
    if v<=a+w: return _r(((v-a)/w)**K)
    return _r(2-((1-v)/w)**K)
def sw(v): return 'on' if v>0.5 else 'off'
def decode(d):
    o={}
    o['xover']=(round(hz(d['LowMidFrequency'])),round(hz(d['MidHighFrequency'])))
    o['ends']=(round(hz(d['LowEndFrequency'])), round(hz(d['HighEndFrequency'])))
    o['slope']=[12,24,48][min(2,int(d['Slope']*3))]
    o['style']=['Classic','Smooth','Smack'][min(2,int(d['TimingsStyle']*3))]
    o['knee']='soft' if d['SoftKnee']>0.5 else 'hard'
    o['det']='RMS' if d['PeakRMSMode']>0.5 else 'Peak'
    o['clip']=sw(d['Clip']); o['amount']=round(d['Amount']*100); t=d['Timings']; o['timings']=f"{(10+180*t) if t<=0.5 else (100+1800*(t-0.5)):.0f}%"   # piecewise linear 10-100-1000
    o['in/out']=(round(gain(d['InputGain']),1),round(gain(d['OutputGain']),1))
    o['tone']=(round((d['LowTone']*2-1)*100),round((d['HighTone']*2-1)*100))
    for b in ('Low','Mid','High'):
        o[b]=dict(state=sw(d[b+'State']), amt=round(d[b+'Amount']*100), inG=round(gain(d[b+'InputGain']),1),
            outG=round(gain(d[b+'OutputGain']),1), dT=round(thr(d[b+'DownwardThreshold']),1), uT=round(thr(d[b+'UpwardThreshold']),1),
            dR=down_ratio(d[b+'DownwardRatio']), uR=up_ratio(d[b+'UpwardRatio']), A=round(ms(d[b+'Attack']),2), R=round(ms(d[b+'Release']),1),
            link=round(d[b+'StereoLink']*200), clipLvl=round(thr(d[b+'Clip']),1), sc=sw(d[b+'SidechainInput']), scf=sw(d[b+'SidechainFiltering']))
    o['endGains']=(round(gain(d['LowEndGain']),1),round(gain(d['HighEndGain']),1))
    o['color']=d.get('ColorTheme')
    return o
if __name__=='__main__':
    for p in sorted(glob.glob(sys.argv[1]+'/**/*.epf',recursive=True)):
        o=decode(load(p)); n=os.path.relpath(p,sys.argv[1])
        print(n); print('  ',{k:v for k,v in o.items() if k not in('Low','Mid','High')})
        for b in ('Low','Mid','High'): print('   ',b,o[b])
