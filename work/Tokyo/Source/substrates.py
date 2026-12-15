"""Synthesize periodic finish maps (colour, roughness, relief) and a studio light probe."""
import numpy as np,cv2
from coordinates import ASSETS
from scipy.ndimage import gaussian_filter,map_coordinates
out=ASSETS/'Bench'
out.mkdir(exist_ok=True)
rng=np.random.default_rng(1714)
N=1536
def norm(x):
    return (x-x.mean())/max(x.std(),.000001)
def grain(s,y=None):
    return norm(gaussian_filter(rng.standard_normal((N,N),dtype='f'),(s,s if y is None else y),mode='wrap'))
def store(name,r,g,b):
    mat=np.stack([b,g,r],2)
    cv2.imwrite(str(out/(name+'.png')),(np.clip(mat,0,1)*65535).astype('uint16'))
def finishes():
    # Separate the alloy cloud from the linear finishing marks and sparse handling scuffs.
    g0,g1,g2=grain(.35),grain(2),grain(13)
    large=grain(43)
    cloud=norm(large+g2*.78+g1*.44+g0*.3)
    brush=grain(.35,20)
    scrape=np.zeros((N,N),np.float32)
    for _ in range(1100):
        x,y=rng.uniform(0,N,2)
        d=rng.exponential(35)+2
        a=rng.normal(0,.09) if rng.random()<.62 else rng.uniform(0,6.28)
        end=(int(x+d*np.cos(a)),int(y+d*np.sin(a)))
        cv2.line(scrape,(int(x),int(y)),end,float(rng.uniform(.3,.95)),1)
    nick=np.clip(-g1-2.18,0,1)*np.clip(g2+.35,0,1)
    tarnish=np.clip((cloud-.75)*.43,0,1)
    store('Alloy',.64-.26*tarnish+cloud*.066+g0*.052+brush*.04-scrape*.26-nick*.4,
          .40+.23*tarnish+g1*.065+brush*.094+scrape*.23+nick*.35,
          .5+.024*g2+.076*brush+.038*g0-.28*scrape-.4*nick)
    store('Grit',.51+cloud*.12+g0*.094+g1*.068-nick*.3,.6+.12*g1+.062*g0,.5+.1*cloud+.09*g1+.06*g0-.2*nick)
    y,x=np.mgrid[0:N,0:N].astype('f')
    wobble=12*large+3*g2+.46*g1
    annual=np.sin((y+wobble+35*np.sin(x*2*np.pi/N))*np.pi*36/N)
    curls=norm(map_coordinates(grain(1,34),(y+wobble*.36,x),mode='grid-wrap'))
    pores=grain(.6,8)
    wood=.48+annual*.094+pores*.06+curls*.105+cloud*.056-(np.maximum(annual,0)**6)*.13
    store('Keyaki',wood,.45+wood*.23+.064*g0,.5+pores*.05+curls*.09+annual*.03)
    r=norm(grain(7,37)+grain(14,52)*.86+grain(4,12)*.24)
    store('Tide',.51+cloud*.125+r*.045,.3+cloud*.075+r*.034,.5+r*.132+grain(2,11)*.014)
def probe():
    # A tall atelier window and flanking silk cards, in linear radiance.
    h,w=768,1536
    b,a=np.mgrid[0:h,0:w].astype('f')
    az=a/w*360-180
    el=90-b/h*180
    ambient=np.array([.115,.155,.22])+(np.clip(el/64,0,1)**.6)[:,:,None]*[.37,.54,.69]
    ambient[el<-5]*=.24
    for x,y,bw,bh,soft,lum,tone in [
      (-93,34,43,19,1.8,3.8,(1,.8,.52)),(-42,24,8,41,.95,4,(1,.92,.78)),
      (21,33,33,46,4,1.5,(.62,.8,1)),(82,4,71,4,1.4,3.7,(.7,.9,1)),
      (145,42,15,61,1.4,4.5,(1,.75,.46)),(117,57,9,22,.9,2.1,(1,.82,.68)),
      (-151,5,37,5,1,3.4,(1,.72,.52)),(-20,70,98,9,3,1.8,(1,.9,.7))]:
        dx=np.abs((az-x+180)%360-180)
        dy=np.abs(el-y)
        k=np.clip(.5+(bw/2-dx)/soft,0,1)*np.clip(.5+(bh/2-dy)/soft,0,1)
        if bw==43:
            k*=np.clip((np.abs((az-x+5)%10-5)-.33)*3,0,1)
        ambient+=(k*lum)[:,:,None]*tone
    cv2.imwrite(str(out/'Atelier.hdr'),ambient[:,:,::-1].astype('f'))
if __name__=='__main__':finishes();probe()
