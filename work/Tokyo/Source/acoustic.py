"""Sample playback, small acoustic instruments and stereo stem buses."""
from orchestra import lib,audio
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from math import pi,tau,sin,cos
import os,re,time,random
import numpy as np
import scipy.signal as sig
import soundfile as sf
import soxr
SR=48000
N=96*SR
R=random.Random(531)
noise=np.random.default_rng(91263)
F=np.float32
mix=defaultdict(lambda:np.zeros((N,2),'f'))
stems=audio/'stems'
stems.mkdir(exist_ok=True)
def at(t):return round(t*SR)
def seconds(t):return np.arange(at(t),dtype=F)/SR
def pitch(n):return 440.*2**((n-69)/12)
def line(t,points):return np.interp(t,*zip(*points)).astype('f')
def filt(x,fc,kind='lowpass',order=2):
    filt=sig.butter(order,fc,btype=kind,output='sos',fs=SR)
    return sig.sosfilt(filt,x,axis=0).astype('f')
def noise_source(length):return noise.standard_normal(at(length),dtype=F)
def split(x):
    if x.ndim>1 and x.shape[1]==2:return x
    return np.repeat(x.reshape(-1,1),2,axis=1)
def env(x,a=.008,r=.023):
    n=len(x)
    a=min(n,at(a))
    r=min(n,at(r))
    if a:x[:a]*=np.sin(np.linspace(0,pi/2,a,dtype=F))[:,None]**2
    if r:x[-r:]*=np.cos(np.linspace(0,pi/2,r,dtype=F))[:,None]**2
    return x
def level(x,window=.068):
    size=min(max(1,at(window)),len(x))
    tmp=x[:len(x)//size*size].reshape(-1,2*size)
    return max(.00000001,np.sqrt(np.max(np.mean(tmp*tmp,axis=1))))
def place(bus,x,t,g,pan=0,width=1,standard=True):
    f=at(t)
    lo=max(0,f)
    hi=min(N,f+len(x))
    if hi<=lo:return
    x=split(np.asarray(x,'f'))
    if np.ndim(pan)>0:
        pan=np.asarray(pan,'f')
        if len(pan)==2:pan=np.linspace(*pan,len(x),dtype=F)
    if standard:g/=level(x)
    l,r=np.sqrt(1-pan)*g,np.sqrt(1+pan)*g
    out=mix[bus][lo:hi]
    a,b=(.5+.5*width),(.5-.5*width)
    out[:,0]+=((a*x[:,0]+b*x[:,1])*l)[lo-f:hi-f]
    out[:,1]+=((b*x[:,0]+a*x[:,1])*r)[lo-f:hi-f]
def save(*buses):
    for k in (buses or list(mix.keys())):
        a=mix.pop(k)
        assert np.isfinite(a).all()
        print(k,'rms',np.sqrt(np.mean(a**2)).round(4),'peak',np.max(abs(a)).round(4),flush=True)
        sf.write(stems/(k+'.wav'),a,SR,subtype='FLOAT')
folders={
 'vl':'Strings/Violin Section/susVib','va':'Strings/Viola Section/susvib','vc':'Strings/Cello Section/susvib','bs':'Strings/Solo Contrabass/SusNV',
 'vls':'Strings/Violin Section/Spic','vas':'Strings/Viola Section/spic','vcs':'Strings/Cello Section/spic','bss':'Strings/Solo Contrabass/Spic',
 'vlp':'Strings/Violin Section/Pizz','vap':'Strings/Viola Section/pizz','vcp':'Strings/Cello Section/pizzT','bsp':'Strings/Solo Contrabass/Pizz',
 'vlt':'Strings/Violin Section/Trem','vat':'Strings/Viola Section/trem','vct':'Strings/Cello Section/trem','bst':'Strings/Solo Contrabass/Trem',
 'hr':'Brass/F Horn/sus','hp':'Strings/Harp','gl':'Percussion/Glock','ma':'Percussion/Marimba','fl':'Woodwinds/Flute/expvib'}
sounds=defaultdict(list)
letters={'C':0,'C#':1,'D':2,'D#':3,'E':4,'F':5,'F#':6,'G':7,'G#':8,'A':9,'A#':10,'B':11}
def note(v):
    if isinstance(v,str):return letters[v[:-1]]+12*(1+int(v[-1]))
    return v
for inst,path in folders.items():
    for file in sorted((lib/path).glob('*.wav')):
        m=re.search(r'_([A-G]#?-?\d)',file.stem)
        if m is None:continue
        n=note(m[1])+(0 if inst=='hp' else 12)
        v=re.search(r'_v(\d)',file.stem.lower())
        rr=re.search(r'_rr(\d)',file.stem.lower())
        sounds[inst].append((file,n,(int(v[1]) if v else 2),int(rr[1]) if rr else 1))
sounds['bamboo']=[(audio/'shakuhachi.ogg',69,1,1)]
@lru_cache(maxsize=76)
def read(path):
    a,sr=sf.read(path,dtype='float32',always_2d=True)
    a=split(a)
    y=np.max(abs(a),axis=1)
    audible=np.flatnonzero(y>max(1e-6,.019*y.max()))
    if len(audible):a=a[max(0,audible[0]-int(.012*sr)):]
    a=a-a.mean(axis=0)
    return np.ascontiguousarray(a),sr
def resamp(file,rate=1,length=None,start=0):
    x,sr=read(file)
    p=int(sr*start)
    q=int(sr*rate*length+111)+p if length else len(x)
    a=soxr.resample(x[p:q],sr*rate,SR,quality='HQ')
    if length:a=a[:at(length)]
    return a
def source(inst,n,vel,rr,alternative=0):
    choices=sounds[inst]
    levels=sorted(set(item[2] for item in choices))
    levelid=levels[round(max(0,min(1,vel))*(len(levels)-1))]
    alt=sorted(choices,key=lambda c:abs(c[1]-n)+abs(c[2]-levelid)*.98+.22*abs(c[3]-rr))
    if alternative:
        a=[p for p in alt if p[1]!=alt[0][1]]
        if a:return a[0][:2]
    return alt[0][:2]
default_pan={'vl':-.31,'va':-.117,'vc':.243,'bs':.098,'fl':-.119,'hr':.17,'gl':.284,'ma':.11,'hp':-.24,'bamboo':.06}
def play(inst,t,n,dur,g,bus='music',pan=None,vel=.63,rr=1,a=None,r=None,curve=None,detune=0,other=0,start=0,low=0,bend=None,width=.81):
    n=note(n)
    pan=default_pan[inst if inst=='bamboo' else inst[:2]] if pan is None else pan
    path,root=source(inst,n,vel,rr,other)
    rate=2**((n-root+detune*.01)/12)
    if inst=='bamboo':
        start=max(start,R.uniform(.12,1.46))
        width=0.
    x=resamp(path,rate,dur+(.102 if bend else 0),start)
    if not len(x):return
    if bend:
        i=np.arange(len(x),dtype='f')
        f=line(i/SR,bend)
        index=np.cumsum(2**(f/12),dtype=np.float64)-1
        index=index[:min(at(dur),np.searchsorted(index,len(x)))]
        x=np.transpose([np.interp(index,i,x[:,j]) for j in range(2)]).astype('f')
    attack=inst in ('bamboo','vl','va','vc','bs','hr','fl','vlt','vat','vct','bst')
    if a is None:a=.084 if attack else .004
    if r is None:r=min(.291,dur*.361) if attack else min(.146,dur*.194)
    size=level(x)
    if low:x=filt(x,low)
    if curve:
        k=np.arange(len(x),dtype='f')/len(x)
        x*=line(k,curve)[:,None]
    x=env(x,a,r)
    place(bus,x,t,g/size,pan,width,False)
def hit(p,t,g,rate=1,bus='drums',pan=0,dur=None,a=.003,r=.113,cut=0,hp=0,reverse=False,width=.91,start=0):
    path=lib/'Percussion'/p
    x=resamp(path,rate,dur,start)
    if cut:x=filt(x,cut)
    if hp:x=filt(x,hp,'highpass')
    if reverse:
        x=x[::-1].copy()
        t-=len(x)/SR
    env(x,a,min(len(x)/SR*.3,r))
    place(bus,x,t,g,pan,width)

def pluck(t,n,g,pan=0,dur=2.2,bend=0,soft=0.,bus='koto'):
    """A string in two polarisations over a hollow wooden bridge. The finger bends the stopped string."""
    n=note(n)
    z=seconds(dur)
    fs=pitch(n)
    attack=.01
    tension=1+R.uniform(.009,.022)*np.exp(-z/.034)
    if bend:tension*=2**(line(z,[(0,0),(.19,0),(.249,bend*.12),(.38,bend),(.473,bend*.91),(.541,bend),(.73,bend*.67),(.953,0)])/12)
    phase=(2*pi*fs/SR)*np.cumsum(tension,dtype=np.float64)
    p=R.uniform(.086,.149)
    x=np.zeros_like(z)
    inharm=R.uniform(.000054,.000124)
    for harmonic in range(1,min(23,int(10800/fs))):
        v=harmonic
        amp=sin(p*pi*v)/(v**(1.281+.49*soft))
        theta=phase*(v*(1+inharm*v*v)**.5)
        damp=(1.87+v*.59+.031*v*v)*(fs/330)**.369
        x+=amp*np.sin(theta+R.uniform(-.37,.37))*np.exp(-z*damp)
        x+=amp*.32*np.sin(theta*1.0017+1.16)*np.exp(-z*damp*.76)
    scrape=filt(noise_source(dur),[1570,6050],'bandpass')*np.exp(-z/.0054)*.081
    x+=scrape
    for f,a0 in [(107,.041),(279,.051),(397,.026),(745,.017)]:
        x+=a0*np.sin(tau*f*z)*np.exp(-z/.036)
    x=filt(x,7300-soft*3200)
    place(bus,env(split(x),.001,.14),t,g*.806,pan)
    play('hp',t+.006,n,dur,g*.547,bus,pan,low=7200,width=.49,bend=[(.0,.02),(.16,0),(.41,bend),(.53,bend),(.93,0)] if bend else None)
