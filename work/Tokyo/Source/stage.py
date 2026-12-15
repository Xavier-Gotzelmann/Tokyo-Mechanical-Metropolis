"""Blender entry point. Frame writes go through a side file then an atomic rename."""
import bpy,sys,os,time,json,importlib,gc,datetime,traceback
from pathlib import Path
SRC=Path(__file__).resolve().parent
sys.path.insert(0,str(SRC))
from coordinates import WORK,ROOT
sys.path.append(str(WORK/'bpydeps'))
from plan import plates,inserts
from bench import D,reset
from photography import devices
from finishes import palette
options=json.loads(sys.argv[sys.argv.index('--')+1])
name=options['plate']
plate={**plates,**inserts}[name]
stage=options['stage']
# width, height, sample cap, adaptive threshold
presets={'scout':(640,360,2,.2),'layout':(854,480,5,.16),'animatic':(854,480,5,.19),'revision':(854,480,6,.17),
         'look':(1280,720,16,.06),'proof':(1920,1080,24,.05),
         'hd':(1920,1080,112,.022),'master':(3840,2160,24,.055),
         'ultra':(3840,2160,36,.042),'benchmark':(3840,2160,18,.064),'still':(3840,2160,72,.027)}
def settings(quality):
    sc=D.scene
    r=sc.render
    r.engine='CYCLES'
    c=sc.cycles
    w,h,spp,threshold=presets[quality]
    r.resolution_x=w
    r.resolution_y=h
    r.resolution_percentage=100
    r.use_persistent_data=True
    r.film_transparent=name in inserts
    r.use_motion_blur=True
    r.motion_blur_shutter=.46
    r.motion_blur_position='CENTER'
    r.use_compositing=True
    r.use_sequencer=False
    r.use_file_extension=True
    im=r.image_settings
    im.file_format='PNG'
    im.color_mode='RGBA' if name in inserts else 'RGB'
    im.color_depth='16' if h>=1080 else '8'
    im.compression=15
    c.samples=options['samples'] or spp
    c.use_adaptive_sampling=c.samples>=8
    c.adaptive_threshold=threshold
    c.adaptive_min_samples=4 if c.samples<=24 else 12
    c.max_bounces=4 if h>=720 else 3
    c.diffuse_bounces=2 if h>=720 else 1
    c.glossy_bounces=3 if h>=720 else 2
    c.transparent_max_bounces=4
    c.transmission_bounces=2
    c.caustics_reflective=False
    c.caustics_refractive=False
    c.sample_clamp_indirect=3.2
    c.sample_clamp_direct=20
    c.blur_glossy=.55
    c.use_denoising=True
    c.denoiser='OPENIMAGEDENOISE'
    c.denoising_use_gpu=True
    c.denoising_quality='HIGH' if h>=720 else 'FAST'
    c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.denoising_prefilter='ACCURATE'
    c.use_auto_tile=False
    c.use_animated_seed=False
    c.seed=84
    c.pixel_filter_type='BLACKMAN_HARRIS'
    c.filter_width=1.43
    if hasattr(sc,'render') and hasattr(r,'compositor_device'):r.compositor_device='GPU'
def frame_numbers(spec):
    for s in spec.split(','):
        v=list(map(int,s.split(':')))
        if len(v)==1:yield v[0]
        else:yield from range(v[0],v[1]+1,v[2] if len(v)>2 else 1)
def build():
    t=time.perf_counter()
    if options['use_scene']:
        D.scene=bpy.context.scene
        D.plate=plate;D.key=name;D.s=plate.scale;D.n=plate.frames
    else:
        reset(name,plate)
        palette()
        module=importlib.import_module(name)
        module.build()
    sc=D.scene
    sc.frame_set(1)
    sc.render.filepath='//../Renders/'+name+'/'
    assert sc.camera and sc.frame_end==plate.frames
    bpy.context.view_layer.update()
    print('BUILT',name,len(sc.objects),'objects,',sum(len(m.polygons) for m in bpy.data.meshes),'source faces in',round(time.perf_counter()-t,2),flush=True)
    devices()
    if options['save']:
        settings('hd')
        bpy.context.preferences.filepaths.save_version=0
        for screen in bpy.data.screens:
            for area in screen.areas:
                if area.type=='VIEW_3D':
                    space=area.spaces.active
                    space.clip_start=.0003
                    space.clip_end=200
                    space.region_3d.view_perspective='CAMERA'
                    space.region_3d.view_camera_zoom=8
                    space.overlay.show_overlays=False
                    space.shading.color_type='MATERIAL'
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Scenes'/(name+'.blend')),relative_remap=True,compress=True)
        bpy.ops.file.make_paths_relative()
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Scenes'/(name+'.blend')),compress=True)
    gc.collect()
    if stage=='check':
        for f in range(1,D.n+1):
            sc.frame_set(f)
            assert sc.camera.data.dof.focus_distance>.001
            assert sc.camera.data.lens>=8
        print('CHECKED',name,sc.frame_end)
    elif stage!='build':
        settings(stage)
        render()
def hold():
    gate=os.getenv('TOKYO_GATE')
    while (gate and Path(gate).exists()) or (WORK/'HOLD').exists():time.sleep(2)
def render():
    sc=D.scene
    target=WORK/stage/name
    target.mkdir(parents=True,exist_ok=True)
    for f in frame_numbers(options['frames']):
        assert 1<=f<=D.n,f
        result=target/('%04d.png'%f)
        if result.is_file() and result.stat().st_size>5000 and not options['force']:continue
        hold()
        start=time.perf_counter()
        sc.frame_set(f)
        path=result.with_suffix('.work.png')
        sc.render.filepath=str(path)
        bpy.ops.render.render(write_still=True)
        path.replace(result)
        record=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),plate=name,stage=stage,frame=f,
                   width=sc.render.resolution_x,height=sc.render.resolution_y,samples=sc.cycles.samples,
                   camera=sc.camera.name,seconds=round(time.perf_counter()-start,3),bytes=result.stat().st_size)
        with (WORK/'log'/'frames.jsonl').open('a',encoding='utf8') as log:print(json.dumps(record,ensure_ascii=False),file=log)
        print('FRAME',json.dumps(record),flush=True)
build()
