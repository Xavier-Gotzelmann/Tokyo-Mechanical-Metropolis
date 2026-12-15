"""Final 16-bit, 709-primary RGB finish for the AgX photographic plates.
All operations are scene-independent in time. No auto-exposure or temporal smoothing.
"""
import os,sys,cv2,numpy as np,hashlib,time,json
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
from pathlib import Path
from opticals import assemble,insert,WORK
from credits import credit
from plan import plates,FRAMES
from datetime import datetime
cv2.setNumThreads(2)
ROOT=WORK/'graded'
SRCS=Path(__file__).parent
END=65535
F=np.float32
proportions=(1080,1920,3)
unit=np.array([.0722,.7152,.2126],F)
@lru_cache(maxsize=1)
def vignette():
    # Only the furthest corners of the gate are lowered by one tenth of a stop.
    h,w=proportions[:2]
    cy,cx=np.ogrid[-1:1:complex(h),-1:1:complex(w)]
    radius=(cx**2+.832*cy**2)/1.832
    falloff=(.072*radius**1.52).astype(F)
    return np.dstack([1-falloff]*3)
@lru_cache(maxsize=16)
def curve(name):
    # Keep the black floor just open in the deeply recessed brass and dark enamel.
    p=np.array([0,5,14,32,55,89,128,165,203,233,255],float)
    # B, G, R in display space.
    d=np.array([[3.78,3.09,2.58],[3.42,2.82,2.15],[2.38,1.96,1.11],
        [1.58,.46,-.41],[1.469,.291,-.952],[2.22,.82,-.23],
        [2.56,1.943,1.28],[2.596,2.387,1.808],[1.536,1.926,1.49],
        [.424,.523,.448],[-2.15,-1.176,-1.263]])
    m=np.array([0,0,.039,.209,.68,1,.965,.843,.651,.183,0.])
    trim={'winder':1.09,'bay':1.527,'tower':.073,'shibuya':0.,'shinjuku':.148,
        'atlas':-.67,'palace':1.893,'akiba':-.381,'asakusa':.36,'skytree':.573,'seal':.573}[name]
    y=p[:,None]+d+trim*m[:,None]
    lut=PchipInterpolator(p,y)(np.arange(65536)/257.).astype(F)
    return lut
def diffusion(a):
    # Narrow and wide scattering kernels for the hottest specular edges.
    half=cv2.resize(a,(960,540),interpolation=cv2.INTER_AREA)
    luma=cv2.transform(half,unit[None,:])
    seed=np.clip((luma-132)*.00814,0,1)
    seed=seed*seed*(3-2*seed)
    core=cv2.GaussianBlur(seed,(0,0),2.22)
    small=cv2.resize(seed,(240,135),interpolation=cv2.INTER_AREA)
    veil=cv2.GaussianBlur(small,(0,0),5.12)
    near=cv2.resize(core,(1920,1080),interpolation=cv2.INTER_LINEAR)
    far=cv2.resize(veil,(1920,1080),interpolation=cv2.INTER_CUBIC)
    return 8.147*near+5.382*far
def finish(a,name,f,grain=True):
    assert a.shape==proportions and a.dtype==np.uint16
    lut=curve(name)
    b,g,r=cv2.split(a)
    rgb=cv2.merge([lut[b,0],lut[g,1],lut[r,2]])
    falloff=vignette()
    rgb*=falloff
    luma=cv2.transform(rgb,unit[None,:])
    glow=diffusion(rgb)*(1-luma*.003922)
    # Modest acuity, restricted to luminance, so copper wire has no colour halos.
    detail=.073*np.clip(luma-cv2.GaussianBlur(luma,(0,0),1.076),-19,19)
    if grain:
        gen=np.random.default_rng(12063+1993*list(plates).index(name)+f)
        s=gen.standard_normal(luma.shape,dtype=F)
        s=.758*s+.575*cv2.GaussianBlur(s,(0,0),.718)
        strength=.264+(luma*(255-luma))*.0000267
        detail+=s*strength
    for i,tint in enumerate([.732,.914,1.137]):
        rgb[:,:,i]+=detail+tint*glow
    rgb*=257.
    rgb+=.5
    np.clip(rgb,0,65535,out=rgb)
    out=rgb.astype('uint16')
    if name=='seal':out=credit(out,f)
    return out
def source(name,f):
    path=WORK/'hd'/name/f'{f:04d}.png'
    x=cv2.imread(str(path),cv2.IMREAD_UNCHANGED)
    assert x is not None,path
    return assemble(x,name,f,'hd',stamp=False)
def compare(pairs,filename='evaluation',width=660):
    rows=[]
    for name,f in pairs:
        a=source(name,f)
        b=finish(a,name,f)
        if name=='seal':a=credit(a.copy(),f)
        row=cv2.resize(np.hstack([a,b]),(2*width,round(width*9/16)),interpolation=cv2.INTER_AREA)
        rows.append(np.rint(row/257).astype('uint8'))
    assert cv2.imwrite(str(WORK/'previews'/(filename+'.jpg')),np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])

import subprocess,shutil
from safety import probe
W=1920
H=1080
framebytes=W*H*3//2
filter709='format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=error_diffusion:filter=spline36:chromal=left,format=yuv420p'
def digest(p):
    with p.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()
def guard():
    while True:
        s=probe()
        if (WORK/'HOLD').exists():raise InterruptedError('Held by user.')
        if s.get('ac',True) and s['ram_free_mb']>980 and s['disk_free_gb']>18 and (s.get('gpu_c') or 0)<78:return
        time.sleep(8)
def destination(name):
    return ROOT/f'{name}.yuv',WORK/'log'/f'grade_{name}.json'
def manifest(name):
    stamps=[]
    for i in range(1,plates[name].frames+1):
        for k,f in [(name,i)]+([insert(name,i)] if insert(name,i) else []):
            p=WORK/'hd'/k/f'{f:04d}.png'
            st=p.stat()
            stamps.append([k,f,st.st_size,st.st_mtime_ns])
    scripts={k:digest(SRCS/(k+'.py')) for k in ('finishing','opticals','credits','plan')}
    return {'files':stamps,'scripts':scripts}
def good(name,verify=False):
    dst,marker=destination(name)
    if not dst.exists() or not marker.exists():return False
    if dst.stat().st_size!=framebytes*plates[name].frames:return False
    record=json.loads(marker.read_text('utf-8'))
    if record['inputs']!=manifest(name):return False
    return not verify or digest(dst)==record['sha256']
def edge(i):
    c=min((i-1)/13.,(FRAMES-i)/30.,1.)
    return .5-.5*np.cos(c*np.pi)
def render(pairs,target,frame_number=0):
    cmd=['ffmpeg','-nostdin','-hide_banner','-v','error','-xerror','-y','-filter_threads','2','-threads','1',
        '-f','rawvideo','-pix_fmt','bgr48le','-s:v','1920x1080','-framerate','24','-i','pipe:0','-an',
        '-vf',filter709,'-threads','1','-pix_fmt','yuv420p','-f','rawvideo',str(target)]
    t=time.perf_counter()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for i,(name,f) in enumerate(pairs):
            if not i%8:guard()
            a=finish(source(name,f),name,f)
            if frame_number:
                fade=edge(frame_number+i)
                if fade<1-1.e-8:a=np.rint(a.astype(F)*fade).astype(np.uint16)
            assert a.flags['C_CONTIGUOUS']
            sent=proc.stdin.write(memoryview(a).cast('B'))
            assert sent==W*H*6
            if (i+1)%48==0:print(name, f, round(time.perf_counter()-t,2),'s',flush=True)
    assert proc.returncode==0,proc.returncode
    assert target.stat().st_size==framebytes*len(pairs)
    print(target.name,len(pairs),round(time.perf_counter()-t,2),'s',flush=True)
def yuvmetrics(file,first=1,motion=True):
    assert file.is_file() and file.stat().st_size%framebytes==0
    n=file.stat().st_size//framebytes
    out=[]
    past=None
    with file.open('rb') as stream:
        for i in range(n):
            raw=np.frombuffer(stream.read(framebytes),np.uint8)
            luma=raw[:W*H].reshape((H,W))
            chroma=raw[W*H:]
            proxy=cv2.resize(luma,(384,216),interpolation=cv2.INTER_AREA)
            u=proxy.astype(F)
            lo,med,hi=np.percentile(u,[5,50,95])
            m={'frame':i+1,'timeline':first+i,'luma':round(float(u.mean()),4),'sigma':round(float(u.std()),4),'levels':[int(lo),int(med),int(hi)],
               'detail':round(float(cv2.Laplacian(proxy,cv2.CV_32F).std()),4),'hot':round(float((luma>=234).mean()),6),'crush':round(float((luma<18).mean()),6),
               'luma_range':[int(luma.min()),int(luma.max())],'chroma_range':[int(chroma.min()),int(chroma.max())]}
            if past is not None:
                diff=cv2.absdiff(past,proxy)
                m['difference']=round(float(diff.mean()),4)
                m['delta']=round(float(proxy.mean()-past.mean()),4)
                if motion:
                    field=cv2.calcOpticalFlowFarneback(past,proxy,None,.5,3,21,3,5,1.2,0)
                    speed=np.sqrt(field[:,:,0]**2+field[:,:,1]**2)
                    m['flow']=[round(float(x),4) for x in np.percentile(speed,[50,90,99])]
            past=proxy
            out.append(m)
    return out
def grade(name):
    guard()
    if good(name):return print(name,'already complete',flush=True)
    inputs=manifest(name)
    start=1
    for k,p in plates.items():
        if k==name:break
        start+=p.frames
    dst,marker=destination(name)
    part=dst.with_suffix('.writing')
    render([(name,i+1) for i in range(plates[name].frames)],part,start)
    guard()
    checks=yuvmetrics(part,start)
    assert len(checks)==plates[name].frames and max(r['sigma'] for r in checks)>7
    assert manifest(name)==inputs
    data={'date':datetime.now().isoformat(),'inputs':inputs,'sha256':digest(part),'measurements':checks}
    tmp=marker.with_suffix('.writing')
    tmp.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    part.replace(dst)
    tmp.replace(marker)
    peak=max(checks[1:],key=lambda a:a['difference'])
    print(name,'finished',len(checks),'max delta',peak['difference'],'at',peak['frame'],'range',min(r['luma'] for r in checks),max(r['luma'] for r in checks),flush=True)
if __name__=='__main__':
    ROOT.mkdir(exist_ok=True,parents=True)
    for name in sys.argv[1:] or list(plates.keys()):grade(name)
