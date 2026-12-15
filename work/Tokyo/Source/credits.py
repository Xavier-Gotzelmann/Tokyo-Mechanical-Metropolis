"""Small optical cartography credit printed after the lacquer shutters part."""
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
import numpy as np
@lru_cache(maxsize=4)
def label(w,h):
    k=3
    sh=round(.106*h)
    image=Image.new('L',(w*k,sh*k),0)
    d=ImageDraw.Draw(image)
    for text,pos,sz,level in [('Map data © OpenStreetMap contributors   ·   ODbL 1.0',.304,26,253),
            ('www.openstreetmap.org/copyright   ·   Extract by BBBike.org',.642,23,226)]:
        f=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',round(sz*k*h/1080))
        d.text((w*k//2,round(pos*sh*k)),text,level,font=f,anchor='mm')
    alpha=np.array(image.resize((w,sh),Image.Resampling.LANCZOS),dtype=np.float32)/255
    return alpha[:,:,None],int(h*.815)
def credit(a,t):
    if t<35:return a
    h,w=a.shape[:2]
    weight=max(0,min(1,(t-35)/12))
    weight=weight**2*(3-2*weight)
    mask,top=label(w,h)
    m=mask*weight
    col=np.array([197.,224.,239.],np.float32)/255
    if np.issubdtype(a.dtype, np.integer):col*=np.iinfo(a.dtype).max
    part=a[top:top+len(mask)]
    part[:]=part*(1-m)+col*m
    return a
