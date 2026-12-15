"""Picture-locked stereo mix. The hall and the little wooden case have separate reflections."""
from acoustic import *
from math import log10
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import pyloudnorm as ln
from pedalboard import Reverb
import sys
WORK=audio.parent
def db(d):return 10**(d/20.)
def rms(a):return np.sqrt(np.mean(a*a,dtype='float64'))
def bell(x,f,w,g):
    alpha=sin(tau*f/SR)/(2*w)
    d=-2*cos(tau*f/SR)
    a=db(.5*g)
    return sig.lfilter([1.+alpha*a,d,1.-alpha*a],[1.+alpha/a,d,1.-alpha/a],x,axis=0).astype('f')
def shelf(x,f,g,hi):
    a=db(.5*g)
    c=cos(tau*f/SR)*(-1 if hi else 1)
    b=sin(tau*f/SR)*np.sqrt(2*a)
    n=a+1-(a-1)*c
    d=a+1+(a-1)*c
    s=1 if hi else -1
    return sig.lfilter(a*np.array([n+b,2*s*(a-1-(a+1)*c)*(-1),n-b]),[d+b,2*s*(a-1+(a+1)*c),d-b],x,axis=0).astype('f')
def room(a,size,shade,predelay,hp,lp):
    x=filt(a,[hp,lp],'bandpass')
    # Sparse specular echoes off the side walls.
    for d,k,r in [(.0133,.171,1),(.0217,-.103,-1),(.0338,.092,-1),(.0464,.069,1)]:
        j=at(d)
        x[j:]+=x[:-j,::r]*k
    plugin=Reverb(room_size=size,damping=shade,wet_level=.4,dry_level=0,width=.963)
    y=plugin(x.T.copy(),SR,buffer_size=4096).T.copy()
    y=filt(y,[hp*.83,lp*1.12],'bandpass')
    n=at(predelay)
    y[n:]=y[:-n]
    y[:n]=0
    y*=rms(a)/max(.000001,rms(y))
    return y
# gain dB, rolloff, low shelf, high shelf, hall and cabinet sends
settings={
'orchestra':(-1.45,35,-1.3,2.3,.872,.071),
'brass':(-.5,106,-.32,2.2,1.076,.165),
'pulses':(-.4,52,-.9,2.3,.752,.183),
'lead':(.42,155,-.94,1.32,1.219,.374),
'koto':(.56,86,-.9,2.49,.972,.277),
'mallets':(.01,67,-1,2.073,1.13,.437),
'drums':(-.68,26,-.67,3.291,.591,.263),
'bells':(-1.01,59,-.64,1.618,1.018,.382),
'contacts':(-4.83,147,-.71,-1.25,.377,1.013),
'metal':(-.95,34,-1.133,.84,.477,.894),
'atmosphere':(-.93,34,-.384,.192,.492,.493)}
def buses():
    orchestra=np.zeros((N,2),dtype=F)
    foley=np.zeros_like(orchestra)
    big=np.zeros_like(orchestra)
    small=np.zeros_like(orchestra)
    for k,(g,hp,bass,air,h,c) in settings.items():
        a,sr=sf.read(stems/(k+'.wav'),dtype='float32')
        assert sr==SR and a.shape==(N,2)
        fx=k in ('contacts','metal','atmosphere')
        a=filt(a,hp,'highpass')
        a=shelf(a,177,bass,False)
        a=shelf(a,2240,air,True)
        if k=='orchestra':a=bell(a,349,.88,-.759)
        if k=='drums':
            a=bell(a,115,.94,1.197)
            a=2.63*np.tanh(a/2.63)
        if k=='lead':
            a=bell(a,577,1.132,-.87)
            # The exposed phrase on the bridge sits closer to the lens.
            a*=line(seconds(96),[(0,1.0),(41,1.),(48,1.044),(53,1.081),(57,1.),(96,1.)])[:,None]
        if k=='contacts':
            a=.891*np.tanh(a/.891)
            a*=line(seconds(96),[(0,.79),(3.6,.85),(5,.91),(9,1.),(64,1.),(68,1.167),(75,1.152),(77,1.),(85,1.),(90,1.147),(96,1.21)])[:,None]
        if k=='metal':a=bell(a,218,.887,-1.491)
        if k=='bells':a=bell(a,85,.672,-1.139)
        if k=='pulses':a=bell(a,195,.923,-1.034)
        a*=db(g)
        if fx:foley+=a
        else:orchestra+=a
        big+=h*a
        small+=c*a
        print(k,'rms %.2fdB'%(20*log10(rms(a))),flush=True)
    del a
    wet1=room(big,.698,.621,.0289,147,7172)*db(-15.82)
    del big
    wet2=room(small,.259,.456,.00838,246,8317)*db(-12.964)
    del small
    # Distinguish the scale of architectural and instrument spaces.
    print('orch, foley, hall, studio',*[round(20*log10(rms(y)),3) for y in (orchestra,foley,wet1,wet2)],flush=True)
    a=orchestra+foley+wet1+wet2
    return a

def smooth(y,secs):
    # Zero-phase read ahead for batch mastering.
    return uniform_filter1d(y,max(at(secs),3),mode='nearest')
def gain_rides(a):
    p=a[:,0]**2+a[:,1]**2
    p=smooth(smooth(p,.115),.137)
    d=10*np.log10(np.maximum(p*.5,.000001))
    # Broad soft knee and no upwards noise expansion.
    drop=np.logaddexp(0,(d+6.)*.435)*.948
    drop=smooth(smooth(drop,.147),.132)
    print('rms compression',np.percentile(drop,[50,90,99,100]).round(3),flush=True)
    return db(-drop)
def measure(a):
    return ln.Meter(SR).integrated_loudness(a)
def limit(a,ceiling=-1.66):
    z=db(ceiling)
    # Locate intersample peaks in small overlapping strips.
    c=np.zeros(N,dtype=F)
    hop=SR*4
    for i in range(0,N,hop):
        left=max(0,i-2016)
        right=min(N,i+hop+2016)
        ov=np.abs(soxr.resample(a[left:right],SR,SR*4,quality='HQ')).reshape(-1,8)
        c[i:i+hop]=np.max(ov[i-left:i-left+hop],axis=1)
    c=np.maximum(c,abs(a).max(1))
    # Two stages keep the long release off the sharpest peaks.
    b=maximum_filter1d(c,at(.127))
    g=np.maximum(1.,b*db(-3.75)/z)
    h=smooth(smooth(g,.081),.031)
    r=maximum_filter1d(np.maximum(1.,c/(h*z)),at(.0159))
    q=smooth(smooth(r,.0087),.006)
    gain=h*q
    print('limiting dB',np.percentile(20*np.log10(gain),[97,99,99.96,100]).round(3),flush=True)
    a/=gain[:,None]
def finish(a,target=-15.42):
    # Preserve a centred low end on small speakers.
    a=filt(a,25.,'highpass',2)
    mid=.5*(a[:,0]+a[:,1])
    side=.5*(a[:,0]-a[:,1])
    side=filt(side,72,'highpass',1)*1.069
    a[:,0]=mid+side
    a[:,1]=mid-side
    del mid,side
    a=bell(a,313,.672,-.891)
    a=shelf(a,1637,1.214,True)
    a=shelf(a,7316,.797,True)
    a*=gain_rides(a)[:,None]
    # Let the final decay finish under black.
    env(a,.07,1.674)
    before=measure(a)
    a*=db(target-before)
    limit(a)
    after=measure(a)
    print('pre, final, sample max',before,after,20*log10(np.max(abs(a))),flush=True)
    assert np.isfinite(a).all() and np.max(abs(a))<.97
    # Only the 24-bit intermediate is quantized. Dither below the film's acoustic floor.
    a+=(noise.random(a.shape,dtype=F)-noise.random(a.shape,dtype=F))/(2**23)
    sf.write(WORK/'soundtrack.part.wav',a,SR,subtype='PCM_24')
    (WORK/'soundtrack.part.wav').replace(WORK/'soundtrack.wav')
if __name__=='__main__':
    finish(buses())
