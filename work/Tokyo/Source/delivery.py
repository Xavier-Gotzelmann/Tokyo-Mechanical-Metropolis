"""A single constant-frame-rate H.264 release. Validate the delivered streams against the locked frames."""
import json, numpy as np, cv2, sys, re, subprocess, time, os, soundfile as sf
from pathlib import Path
from fractions import Fraction
from finishing import WORK,ROOT,H,W,FRAMES,framebytes,plates,guard,good,digest,destination
OUT=WORK.parent/'outputs'
AUDIO=WORK/'soundtrack.wav'
PENDING=WORK/'Tokyo1080.work.mp4'
MASTER=OUT/'Tokyo.mp4'
LOG=WORK/'log'
def boundaries():
    n=0
    starts={}
    for name,p in plates.items():
        starts[name]=n
        n+=p.frames
    assert n==FRAMES==2304
    return starts
def encode(parts,target,frames=FRAMES,crf=13.5,trial=False):
    guard()
    wav=sf.info(AUDIO)
    assert wav.frames==FRAMES*2000 and wav.samplerate==48000 and wav.channels==2
    assert frames*framebytes==sum(f.stat().st_size for f in parts)
    assert all(f.parent==ROOT for f in parts)
    files='concat:'+'|'.join(f.name for f in parts)
    times=','.join(str(k/24) for k in boundaries().values() if k<frames)
    title='TOKYO — A Mechanical Metropolis'
    cmd=['ffmpeg','-hide_banner','-nostdin','-nostats','-xerror','-y','-f','rawvideo','-framerate','24','-pixel_format','yuv420p','-video_size','1920x1080',
         '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-color_range','tv','-chroma_sample_location','left','-i',files,'-i',str(AUDIO),'-map','0:v:0','-map','1:a:0',
         '-vf','setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709,setsar=1/1','-c:v','libx264','-pix_fmt','yuv420p','-profile:v','high','-level:v','4.2','-threads:v','4' if trial else '7','-preset','slow',
         '-tune','film','-crf',str(crf),'-refs','4','-g','96','-keyint_min','12','-maxrate','60M','-bufsize','62M',
         '-x264-params','aq-mode=3:aq-strength=0.83:qcomp=0.71:rc-lookahead=54:merange=24',
         '-force_key_frames',times,'-fps_mode','passthrough','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
         '-color_range','tv','-chroma_sample_location','left','-video_track_timescale','24000',
         '-c:a','aac','-profile:a','aac_low','-b:a','320k','-ar','48000','-ac','2',
         '-map_metadata','-1','-metadata','title='+title,
         '-metadata','comment=Map data © OpenStreetMap contributors, ODbL 1.0. www.openstreetmap.org/copyright · Extract by BBBike.org',
         '-metadata:s:v:0','handler_name=Tokyo','-metadata:s:a:0','handler_name=Original score and sound design','-movflags','+faststart+write_colr']
    if frames!=FRAMES:cmd+=['-t',f'{frames/24:.9f}']
    cmd+=[str(target)]
    logfile=LOG/(target.stem+'.encode.log')
    start=time.perf_counter()
    with logfile.open('w',encoding='utf-8') as fp:
        subprocess.run(cmd,cwd=ROOT,stdout=fp,stderr=subprocess.STDOUT,check=True)
    print('Encoded',target.name,frames,round(target.stat().st_size/1e6,2),'MB',round(time.perf_counter()-start,2),'s',flush=True)
def prober(file,flags):
    r=subprocess.check_output(['ffprobe','-v','error',*flags,'-of','json',str(file)])
    return json.loads(r)
def format_check(path,frames=FRAMES):
    data=prober(path,['-show_format','-show_streams'])
    v,a=data['streams']
    print('Probe',v['codec_name'],v['width'],v['height'],v['r_frame_rate'],v['nb_frames'],v['duration'],a['codec_name'],a['sample_rate'],a['duration'],v['pix_fmt'],v['color_space'],flush=True)
    assert (v['codec_name'],v['profile'],v['level'])==('h264','High',42)
    assert (v['height'],v['width'],v['pix_fmt'],v['field_order'])==(1080,1920,'yuv420p','progressive')
    assert all(v[k]=='bt709' for k in ['color_space','color_transfer','color_primaries']) and v['color_range']=='tv'
    assert int(v['nb_frames'])==frames and v['r_frame_rate']==v['avg_frame_rate']=='24/1'
    assert abs(float(v['duration'])-frames/24)<.00001
    assert a['codec_name']=='aac' and a['profile']=='LC' and a['sample_rate']=='48000' and a['channel_layout']=='stereo'
    assert abs(float(a['duration'])-frames/24)<.001 and int(a['channels'])==2
    assert float(v['start_time'])==float(a['start_time'])==0.
    packets=prober(path,['-select_streams','v:0','-show_entries','packet=pts,dts,duration,flags','-show_packets'])['packets']
    scale=Fraction(v['time_base'])
    assert sorted(p['pts']*scale for p in packets)==[Fraction(i,24) for i in range(frames)]
    assert all(p['duration']*scale==Fraction(1,24) for p in packets)
    assert all(a['dts']<b['dts'] for a,b in zip(packets,packets[1:]))
    data['keyframes']=[int(p['pts']*scale*24)+1 for p in packets if 'K' in p['flags']]
    assert all((i+1) in data['keyframes'] for i in boundaries().values() if i<frames)
    with path.open('rb') as stream:
        head=stream.read(128*1024)
        assert head[4:8]==b'ftyp' and head.find(b'moov')>0 and (head.find(b'mdat')<0 or head.find(b'mdat')>head.find(b'moov'))
    return data
def compare_video(path,parts):
    cmd=['ffmpeg','-nostdin','-v','error','-xerror','-threads','4','-i',str(path),'-map','0:v:0','-an','-fps_mode','passthrough','-pix_fmt','yuv420p','-threads','1','-f','rawvideo','pipe:1']
    measurements=[]
    previous=None
    with subprocess.Popen(cmd,stdout=subprocess.PIPE,bufsize=framebytes*2) as proc:
        for file in parts:
            count=file.stat().st_size//framebytes
            with file.open('rb') as src:
                for i in range(count):
                    expected=np.frombuffer(src.read(framebytes),np.uint8)
                    decoded=np.frombuffer(proc.stdout.read(framebytes),np.uint8)
                    assert expected.size==decoded.size==framebytes
                    n=W*H
                    Y=decoded[:n].reshape(H,W)
                    y=expected[:n].reshape(H,W)
                    diff=cv2.absdiff(y,Y)
                    peak=int(cv2.minMaxLoc(diff)[1])
                    score=cv2.PSNR(y,Y)
                    chroma=cv2.PSNR(expected[n:],decoded[n:])
                    m={'frame':len(measurements)+1,'plate':file.stem,'local':i+1,'luma_psnr':round(score,3),'chroma_psnr':round(chroma,3),
                       'max_error':peak,'luma_mean':round(cv2.mean(Y)[0],4),'mae':round(cv2.mean(diff)[0],4)}
                    if previous is not None:
                        m['change']=round(cv2.mean(cv2.absdiff(Y,previous))[0],5)
                    measurements.append(m)
                    previous=Y
            print('Decoded',file.name,count,flush=True)
        assert not proc.stdout.read(1),'long video'
    assert proc.returncode==0
    for k in ['luma_psnr','chroma_psnr','mae','max_error','change']:
        a=[e[k] for e in measurements[1:]]
        print(k,np.percentile(a,[0,1,50,99,100]).round(3),flush=True)
    return measurements

def audio_check(path,frames=FRAMES):
    raw=subprocess.check_output(['ffmpeg','-v','error','-nostdin','-xerror','-i',str(path),'-map','0:a:0','-vn','-c:a','pcm_f32le','-f','f32le','pipe:1'])
    dec=np.frombuffer(raw,'<f4').reshape(-1,2)
    assert abs(len(dec)-2000*frames)<1025,len(dec)
    x,rate=sf.read(AUDIO,dtype='float32',frames=frames*2000)
    x=x[:len(dec)]
    dec=dec[:len(x)]
    corr=np.sum(dec*x,axis=0,dtype=np.float64)/np.sqrt(np.sum(x*x,axis=0,dtype=np.float64)*np.sum(dec*dec,axis=0,dtype=np.float64))
    nwin=len(x)//4800
    r=np.sqrt(np.mean(dec[:4800*nwin].reshape(nwin,-1)**2,axis=1))
    stats=subprocess.run(['ffmpeg','-v','info','-hide_banner','-nostdin','-nostats','-xerror','-i',str(path),'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True)
    out=stats.stderr.decode(errors='replace').split('Summary:')[-1]
    find=lambda key:float(re.search(key+r':\s+([-+.0-9]+)\s',out)[1])
    row={'sample_frames':len(raw)//8,'correlation':corr.tolist(),'min_rms':float(np.min(r)),'max':float(np.max(abs(dec))),
         'integrated_LUFS':find('I'),'peak_dBTP':find('Peak'),'range_LU':find('LRA')}
    print(row,flush=True)
    assert corr.min()>.985 and row['max']<1.
    if frames==FRAMES:
        assert row['sample_frames']==frames*2000 and min(r[2:-10])>.0007
        assert row['peak_dBTP']<-.95 and abs(row['integrated_LUFS']+15.4)<.75
    return row
def verify(path,parts,frames=FRAMES):
    data=format_check(path,frames)
    assert data['streams'][0]['sample_aspect_ratio']=='1:1'
    assert data['streams'][0]['display_aspect_ratio']=='16:9'
    data['audio']=audio_check(path,frames)
    m=compare_video(path,parts)
    data['video_quality']=m
    data['digest']=digest(path)
    (LOG/(path.stem+'.quality.json')).write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    assert len(m)==frames
    assert min(r['luma_psnr'] for r in m)>34
    assert min(r['chroma_psnr'] for r in m)>36
    if frames==FRAMES:
        assert m[0]['luma_mean']<=16.03 and m[-1]['luma_mean']<=16.03
        # At the very bottom of the fades a pair of black frames can quantize alike.
        duplicates=[r['frame'] for r in m[2:-2] if r['change']<.0005]
        assert not duplicates,duplicates
    return data
def master(crf=13.5):
    for name in plates:
        assert good(name,verify=True),f'Stale or missing grade for {name}'
    parts=[destination(name)[0] for name in plates]
    encode(parts,PENDING,crf=crf)
    data=verify(PENDING,parts)
    print('Passed QA',data['digest'],flush=True)
def deliver():
    # Only called after inspection of the file on the edit bench.
    rec=json.loads((LOG/(PENDING.stem+'.quality.json')).read_text('utf-8'))
    assert digest(PENDING)==rec['digest']
    assert len(rec['video_quality'])==FRAMES
    assert rec['audio']['sample_frames']==FRAMES*2000
    assert all(good(k) for k in plates)
    OUT.mkdir(exist_ok=True,parents=True)
    if MASTER.exists() and digest(MASTER)!=rec['digest']:
        raise FileExistsError(MASTER)
    PENDING.replace(MASTER)
    assert digest(MASTER)==rec['digest']
    format_check(MASTER)
    print('Ready',MASTER,MASTER.stat().st_size,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='master':master(float(sys.argv[2]) if len(sys.argv)>2 else 13.5)
    elif sys.argv[1]=='deliver':deliver()
    elif sys.argv[1]=='verify':verify(PENDING,[destination(k)[0] for k in plates])
    else:raise ValueError(sys.argv[1])
