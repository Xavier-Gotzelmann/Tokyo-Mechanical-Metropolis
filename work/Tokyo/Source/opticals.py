"""Assemble the two foreground passes. Preserve full precision to the display transform."""
from coordinates import WORK
import cv2
import numpy as np
from credits import credit
cv2.setNumThreads(3)
masks={'limb':(2,23),'lid':(10,24)}
def insert(name,f):
    if name=='tower' and f>=230:return 'limb',f-228
    if name=='shibuya' and f<=11:return 'limb',12+f
    if name=='skytree' and f>=274:return 'lid',f-264
    return None
def combine(base,pas):
    assert pas.shape[:2]==base.shape[:2] and pas.shape[2]==4
    limit=float(np.iinfo(base.dtype).max)
    fg=pas[:,:,:3].astype(np.float32)
    alpha=pas[:,:,3,None].astype(np.float32)/limit
    # Squared, display-linear approximation used only on motion-blurred boundaries.
    composite=np.sqrt(np.square(base,dtype='f')*(1-alpha)+fg*fg*alpha)
    return np.clip(composite+.5,0,limit).astype(base.dtype)
def assemble(a,name,f,stage,stamp=True):
    pas=insert(name,f)
    if pas:
        path=WORK/stage/pas[0]/f'{pas[1]:04d}.png'
        assert path.is_file(),path
        a=combine(a,cv2.imread(str(path),cv2.IMREAD_UNCHANGED))
    if name=='seal' and stamp:a=credit(a,f)
    return a
if __name__=='__main__':
    from inspect_reel import montage,frame
    from plan import plates
    d=WORK/'previews'/'transit'
    d.mkdir(exist_ok=True)
    for idx,cuts in enumerate([[('tower',[229,231,233,235,237,238,239,240]),('shibuya',[1,2,3,5,7,9,10,11])],[('skytree',[270,272,274,276,278,280,282,284,286,287,288]),('seal',[1,5,11,18,26])]]):
        pack=[]
        for name,times in cuts:
            for f in times:
                a=assemble(cv2.imread(str(frame('animatic',name,f))),name,f,'layout')
                dst=d/f'{name}{f:04d}.png'
                cv2.imwrite(str(dst),a)
                pack.append((dst,f'{name} {f}'))
        montage(pack,WORK/'previews'/f'wipe{idx}.jpg',319,4)
