import os,time,asyncio,sys,subprocess,traceback,json,datetime,shutil
from pathlib import Path
from call import call
from plan import plates,FRAMES,inserts
from opticals import masks,assemble,insert
from coordinates import WORK,ROOT
from PIL import Image
LOG=WORK/'log'/'reel.log'
OUT=WORK.parent/'outputs'
def note(*args):
    s=' '.join(map(str,args))
    with LOG.open('a',encoding='utf8') as f:print(datetime.datetime.now().isoformat(timespec='seconds'),s,file=f,flush=True)
    print(s,flush=True)
def run(name,stage,frames=None,rebuild=False,force=False,samples=0):
    target=WORK/stage/name
    if frames is None:frames=range(masks[name][0],masks[name][1]+1) if name in inserts else range(1,plates[name].frames+1)
    frames=list(frames)
    w,h={'look':(1280,720),'animatic':(854,480),'revision':(854,480),'hd':(1920,1080),'proof':(1920,1080)}[stage]
    def valid(f):
        try:
            p=target/f'{f:04d}.png'
            if p.stat().st_size<(250 if name in inserts else 5000):return False
            with Image.open(p) as im:
                if im.size!=(w,h):return False
                im.verify()
            return True
        except Exception:return False
    for attempt in range(4):
        todo=[i for i in frames if force or not valid(i)]
        if not todo:break
        note('Starting',name,stage,len(todo),'frames',attempt)
        use=not rebuild and (ROOT/'Scenes'/(name+'.blend')).is_file()
        try:
            result=asyncio.run(call('shot',dict(plate=name,stage=stage,frames=','.join(map(str,todo)),save=not use,use_scene=use,force=True,samples=samples)))
            if result['exit']:note(result['last'][-9:])
            else:rebuild=False
        except Exception:note(traceback.format_exc())
        force=False
    if any(not valid(f) for f in frames):raise RuntimeError(f'Failed {stage} {name}')
    note('Finished',name,stage)
def encode(stage,audio=True):
    hd=stage=='hd'
    OUT.mkdir(exist_ok=True)
    file=WORK/('Tokyo1080.work.mp4' if hd else 'edit.work.mp4')
    dest=OUT/'Tokyo.mp4' if hd else WORK/('revision.mp4' if stage=='revision' else 'edit.mp4')
    # Frame links supply a single continuous, numerically ordered input without further image copies.
    links=WORK/('frames_'+stage)
    links.mkdir(exist_ok=True)
    n=0
    for name,P in plates.items():
        for f in range(1,P.frames+1):
            n+=1
            p=links/f'{n:04d}.png'
            if p.exists():p.unlink()
            source=WORK/stage/name/f'{f:04d}.png'
            if (name=='seal' and f>=35) or insert(name,f):
                import cv2
                cv2.setNumThreads(2)
                a=cv2.imread(str(source),cv2.IMREAD_UNCHANGED)
                assert cv2.imwrite(str(p),assemble(a,name,f,stage),[cv2.IMWRITE_PNG_COMPRESSION,1])
            else:os.link(source,p)
    assert n==FRAMES
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y','-framerate','24','-start_number','1','-i',str(links/'%04d.png')]
    wav=WORK/'soundtrack.wav'
    if audio and wav.is_file():cmd+=['-i',str(wav),'-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','320k','-ar','48000']
    vf=['fade=t=in:s=0:n=13','fade=t=out:s=2273:n=30','scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int','format=yuv420p']
    cmd+=['-vf',','.join(vf),'-c:v','libx264','-threads','7','-crf','14' if hd else '17','-preset','slow' if hd else 'fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-metadata','title=TOKYO — A Mechanical Metropolis','-movflags','+faststart',str(file)]
    subprocess.run(cmd,check=True)
    check=json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(file)]))['streams'][0]
    assert check['nb_frames']==str(n) and check['r_frame_rate']=='24/1' and check['height']==(1080 if hd else 480)
    subprocess.run(['ffmpeg','-v','error','-xerror','-threads','5','-i',str(file),'-f','null','-'],check=True)
    file.replace(dest)
    note('Validated',dest,n)
if __name__=='__main__':
    action=sys.argv[1]
    if action=='first':
        for name in list(plates)[:9]:run(name,'animatic',rebuild=True)
    if action=='publish':encode('hd')
