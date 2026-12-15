"""Inspect exposure and motion both sides of every camera change."""
from pathlib import Path
from coordinates import WORK
from plan import plates,timeline
import json,sys,os
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(2)
def frame(stage,plate,f):return WORK/stage/plate/f'{f:04d}.png'
def montage(data,path,w=335,cols=4,gap=4):
    h=round(w*9/16)
    sheet=Image.new('RGB',((w+gap)*cols+gap,(h+gap)*((len(data)+cols-1)//cols)+gap),(12,14,16))
    draw=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',max(11,round(w/29)))
    for j,(file,tag) in enumerate(data):
        x=gap+(j%cols)*(w+gap)
        y=gap+(j//cols)*(h+gap)
        if not file.is_file():continue
        with Image.open(file) as ff:sheet.paste(ff.convert('RGB').resize((w,h),Image.Resampling.LANCZOS),(x,y))
        if tag:draw.text((x+4,y+3),tag,font=font,fill='#FFD795',stroke_width=2,stroke_fill='#110F13')
    sheet.save(path,quality=94,subsampling=0)
def matchcuts(stage,beg=0,end=10,w=323):
    data=[]
    keys=list(plates)
    for k in range(beg,end):
        a,b=keys[k:k+2]
        n=plates[a].frames
        for name,f in ((a,n-6),(a,n),(b,1),(b,7)):
            data.append((frame(stage,name,f),f'{name}  {f:03d}'))
    montage(data,WORK/'previews'/f'changes{beg}.jpg',w)
def moments(stage,step=24,ncols=5,lines=5,w=370,plateset=None):
    data=[]
    for name,S in plates.items():
        if plateset and name not in plateset:continue
        for j in range(1,S.frames+1,step):
            f=min(j+step//2,S.frames)
            data.append((frame(stage,name,f),f'{name} {f:03d}'))
    for i in range(0,len(data),ncols*lines):
        montage(data[i:i+ncols*lines],WORK/'previews'/f'{stage}_proof_{i//(ncols*lines)}.jpg',w,ncols)
def metrics(stage,name):
    S=plates[name]
    past=None
    out=[]
    for f in range(1,S.frames+1):
        file=frame(stage,name,f)
        if not file.is_file():break
        im=cv2.imread(str(file),cv2.IMREAD_COLOR)
        if im is None:raise IOError(file)
        bw=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
        im=cv2.resize(bw,(352,198),interpolation=cv2.INTER_AREA)
        lo,mid,hi=np.percentile(im,[5,50,95])
        score=dict(frame=f,mean=im.mean(),sd=im.std(),p05=lo,p50=mid,p95=hi,dark=(im<8).mean()*100,hot=(im>=249).mean()*100,detail=cv2.Laplacian(im,cv2.CV_32F).std())
        if past is not None:
            flow=cv2.calcOpticalFlowFarneback(past,im,None,.5,3,21,3,5,1.2,0)
            speed=np.sqrt((flow**2).sum(axis=2))
            diff=cv2.absdiff(past,im)
            score.update(diff=diff.mean(),median_flow=np.median(speed),q90_flow=np.percentile(speed,90),motion_x=np.median(flow[:,:,0]),motion_y=np.median(flow[:,:,1]))
        past=im
        out.append({k:round(float(v),3) for k,v in score.items()})
    if not out:return
    (WORK/'log'/f'{stage}_{name}_metrics.json').write_text(json.dumps(out))
    if len(out)<2:return
    def top(q):return max(range(1,len(out)),key=lambda i:out[i][q])
    def fmt(q):
        vals=[r[q] for r in out[1:]]
        t=top(q)
        return f'{np.median(vals):.1f} / {vals[t-1]:.1f}@{t+1}'
    print(name,len(out),f"luma {min(v['mean'] for v in out):.0f}-{max(v['mean'] for v in out):.0f}",'diff',fmt('diff'),'flow',fmt('q90_flow'),'hot%',fmt('hot'),'low%',fmt('dark'),flush=True)
if __name__=='__main__':
    stage=sys.argv[1]
    for name in (sys.argv[2:] or plates):metrics(stage,name)
