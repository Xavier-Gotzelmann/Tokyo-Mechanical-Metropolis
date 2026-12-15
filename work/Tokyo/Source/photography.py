"""Tabletop lighting, AgX viewing transform and a depth-driven air pass."""
from bench import *
from finishes import linear
def area(name,p,aim,size,energy,color,short=None):
    data=bpy.data.lights.new(name,'AREA')
    data.energy=energy
    data.color=linear(color)
    data.shape='RECTANGLE' if short else 'DISK'
    data.size=size
    if short:data.size_y=short
    o=bpy.data.objects.new(name,data)
    D.col.objects.link(o)
    o.location=p
    o.rotation_euler=(Vector(aim)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return o
def air(start,depth,strength,tint):
    sc=D.scene
    sc.view_layers[0].use_pass_mist=True
    mist=sc.world.mist_settings
    mist.start=start
    mist.depth=depth
    mist.falloff='QUADRATIC'
    tree=bpy.data.node_groups.new('Atmospheric perspective    /    blue-gold skylight','CompositorNodeTree')
    sc.compositing_node_group=tree
    tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    def node(name,x,y):
        n=tree.nodes.new(name)
        n.location=(x,y)
        return n
    im=node('CompositorNodeRLayers',-500,10)
    m=node('ShaderNodeMath',-195,-180)
    m.operation='MULTIPLY'
    m.inputs[1].default_value=strength
    mix=node('ShaderNodeMix',130,30)
    mix.data_type='RGBA'
    color=[s for s in mix.inputs if s.type=='RGBA']
    color[1].default_value=(*linear(tint),1)
    out=node('NodeGroupOutput',410,20)
    tree.links.new(im.outputs['Mist'],m.inputs[0])
    tree.links.new(m.outputs[0],mix.inputs[0])
    tree.links.new(im.outputs['Image'],color[0])
    tree.links.new([s for s in mix.outputs if s.type=='RGBA'][0],out.inputs[0])
def atelier(yaw=0,key=136,fill=54,rim=75,world=.48,exposure=-.22,mist=(.65,2.0,.16),aim=(0,0,.09),tint='BCC9CC'):
    s=D.scene
    s.render.engine='CYCLES'
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=exposure
    s.world=bpy.data.worlds.new('Above the workbench')
    s.world.use_nodes=True
    tree=s.world.node_tree
    tree.nodes.clear()
    out=tree.nodes.new('ShaderNodeOutputWorld')
    out.location=(640,0)
    bg=tree.nodes.new('ShaderNodeBackground')
    bg.location=(370,0)
    bg.inputs['Strength'].default_value=world
    probe=tree.nodes.new('ShaderNodeTexEnvironment')
    probe.location=(0,0)
    probe.image=bpy.data.images.load(str(ASSETS/'Bench'/'Atelier.hdr'),check_existing=True)
    coord=tree.nodes.new('ShaderNodeTexCoord')
    coord.location=(-480,0)
    spin=tree.nodes.new('ShaderNodeMapping')
    spin.location=(-264,0)
    spin.inputs['Rotation'].default_value[2]=radians(-yaw)
    tree.links.new(coord.outputs['Generated'],spin.inputs[0])
    tree.links.new(spin.outputs[0],probe.inputs[0])
    tree.links.new(probe.outputs[0],bg.inputs['Color'])
    tree.links.new(bg.outputs[0],out.inputs['Surface'])
    def rotate_light(x,y,z):
        a,b=rotate(x,y,radians(yaw))
        return a+aim[0],b+aim[1],z+aim[2]
    with group('00  /  Photography'):
        area('A  /  North window',rotate_light(-1.32,.83,1.74),aim,1.05,key,'FFE0AF',.62)
        area('B  /  Cool silk',rotate_light(1.65,-.50,1.3),aim,1.68,fill,'C0DDFF',.85)
        area('C  /  Rake',rotate_light(.45,1.72,.84),aim,1.1,rim,'FFCA88',.22)
    if mist:air(*mist,tint)
def devices():
    pref=bpy.context.preferences.addons['cycles'].preferences
    for mode in ['OPTIX','CUDA','HIP','METAL']:
        try:
            pref.compute_device_type=mode
            pref.refresh_devices()
            found=False
            for d in pref.devices:
                d.use=d.type==mode
                if d.use:
                    print('DEVICE',mode,d.name,flush=True)
                    found=True
            if found:
                D.scene.cycles.device='GPU'
                return mode
        except (TypeError,RuntimeError): continue
    D.scene.cycles.device='CPU'
    return 'CPU'
