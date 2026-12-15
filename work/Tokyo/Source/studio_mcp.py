"""Project-local stdio MCP. No listener, arbitrary code input, or user-preference changes."""
from mcp.server import MCPServer
from coordinates import ROOT,WORK
from safety import probe,supervise
from pathlib import Path
import os,shutil,sys,json,re
app=MCPServer('Tokyo miniature studio',log_level='WARNING')
BLENDER=os.getenv('TOKYO_BLENDER') or shutil.which('blender') or 'blender'
SRC=ROOT/'Source'
def blender():
    return [BLENDER,'-b','--factory-startup','-t','6','--python-exit-code','11']
@app.tool()
def health() -> dict:
    """Read thermals, free RAM, power state, storage and GPU availability."""
    return probe()
@app.tool()
def inspect_blender() -> dict:
    """Query installed Blender and Cycles device matrix."""
    return supervise(blender()+['--python-expr',"import bpy,sys,json; c=bpy.context.preferences.addons['cycles'].preferences; c.compute_device_type='OPTIX';c.refresh_devices(); print(json.dumps(dict(blender=bpy.app.version_string,python=sys.version,devices=[(d.name,d.type) for d in c.devices],agx=bpy.context.scene.view_settings.view_transform)))"],'hardware')
@app.tool()
def shot(plate: str, stage: str='layout', frames: str='1', samples: int=0, save: bool=False, use_scene: bool=False, force: bool=False) -> dict:
    """Build, inspect or render a shot. Frame selection is a CSV or start:end:step inclusive range."""
    if not re.fullmatch(r'[a-z0-9_]{1,18}',plate):raise ValueError(plate)
    if stage not in ('build','layout','look','benchmark','animatic','revision','master','still','check','proof','ultra','hd','scout'):raise ValueError(stage)
    if not re.fullmatch('[0-9,:]+',frames) or not 0<=samples<=1024:raise ValueError('invalid range')
    args=blender()
    if use_scene:args+=[str(ROOT/'Scenes'/(plate+'.blend'))]
    opts=dict(plate=plate,stage=stage,frames=frames,samples=samples,save=save,use_scene=use_scene,force=force)
    return supervise(args+['--python',str(SRC/'stage.py'),'--',json.dumps(opts)],stage+'_'+plate)
@app.tool()
def progress(stage:str) -> dict:
    """Count completed frames and show the latest journal entries."""
    if not re.fullmatch('[a-z]{1,12}',stage):raise ValueError(stage)
    p=WORK/stage
    paths=sorted(p.glob('*/*.*'),key=lambda f:f.stat().st_mtime)
    return {'frames':len(paths),'latest':[str(f.relative_to(p)) for f in paths[-3:]],**probe()}
if __name__=='__main__':app.run(transport='stdio')
