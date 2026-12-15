"""Physical material library. RGB substrates store separate dye, roughness and height signals."""
import bpy
from bench import D,ASSETS
def linear(hexcode):
    rgb=[int(hexcode[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb)
def material(key,label,hexcode,metal,rough,substrate=None,tile=.19,bump=.14,var=.30,coat=0,light=0):
    m=bpy.data.materials.new(label)
    m.use_nodes=True
    D.materials[key]=m
    rgb=linear(hexcode)
    m.diffuse_color=(*rgb,1)
    m.metallic=metal
    m.roughness=rough
    tree=m.node_tree
    nodes=tree.nodes
    nodes.clear()
    def node(kind,xy):
        o=nodes.new('ShaderNode'+kind);o.location=xy;return o
    def wire(a,b):tree.links.new(a,b)
    out=node('OutputMaterial',(580,130))
    bs=node('BsdfPrincipled',(210,130))
    wire(bs.outputs[0],out.inputs['Surface'])
    bs.inputs['Base Color'].default_value=(*rgb,1)
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=rough
    bs.inputs['Coat Weight'].default_value=coat
    bs.inputs['Coat Roughness'].default_value=.22
    if light:
        bs.inputs['Emission Color'].default_value=(*rgb,1)
        bs.inputs['Emission Strength'].default_value=light
    if substrate:
        coord=node('TexCoord',(-1330,90))
        scale=node('VectorMath',(-1140,90))
        scale.operation='SCALE'
        scale.inputs['Scale'].default_value=D.s/tile
        wire(coord.outputs['Object'],scale.inputs[0])
        tex=node('TexImage',(-930,90))
        tex.image=bpy.data.images.load(str(ASSETS/'Bench'/(substrate+'.png')),check_existing=True)
        tex.image.colorspace_settings.name='Non-Color'
        tex.projection='BOX'
        tex.projection_blend=.27
        tex.extension='REPEAT'
        wire(scale.outputs[0],tex.inputs['Vector'])
        channels=node('SeparateColor',(-615,90))
        wire(tex.outputs['Color'],channels.inputs[0])
        tone=node('ValToRGB',(-355,340))
        tone.label='Handling and age'
        ramp=tone.color_ramp
        for el,pos,f in zip(ramp.elements,(.16,.89),(1-1.5*var,1+var*.69)):
            el.position=pos
            el.color=tuple(max(0,min(1.0,c*f)) for c in rgb)+(1,)
        wire(channels.outputs[0],tone.inputs[0])
        wire(tone.outputs[0],bs.inputs['Base Color'])
        roughen=node('Math',(-297,35))
        roughen.operation='MULTIPLY_ADD'
        roughen.inputs[1].default_value=var*.95
        roughen.inputs[2].default_value=rough-.42*var
        wire(channels.outputs[1],roughen.inputs[0])
        wire(roughen.outputs[0],bs.inputs['Roughness'])
        if bump:
            pits=node('Bump',(-147,-245))
            pits.inputs['Distance'].default_value={'Tide':.014,'Grit':.00058,'Alloy':.00024,'Keyaki':.0004}[substrate]
            pits.inputs['Strength'].default_value=bump
            wire(channels.outputs[2],pits.inputs['Height'])
            wire(pits.outputs[0],bs.inputs['Normal'])
    return m
def palette():
    material('gold','01   Burnished electrum','F9CB7F',.94,.25,'Alloy',.17,.15,.28)
    material('brass','02   Cartographer’s brass','D2A364',.86,.31,'Alloy',.17,.23,.41)
    material('bronze','03   Liver of sulphur','87603D',.8,.37,'Alloy',.18,.26,.47)
    material('copper','04   Red copper','CC7549',.84,.30,'Alloy',.20,.22,.39)
    material('steel','05   Gunmetal blue','47545C',.83,.305,'Alloy',.17,.20,.41)
    material('black','06   Oxidised steel','23282C',.72,.39,'Alloy',.14,.21,.39)
    material('nickel','07   Bright nickel','DFDDD0',.9,.235,'Alloy',.14,.12,.22)
    material('ink','08   Etching ground','151C21',.38,.50)
    material('pin','09   Mirror gold','FFDD94',.92,.2)
    material('ivory','10   Warm porcelain','F7E6C5',.07,.28,'Grit',.2,.065,.10,.19)
    material('red','11   Vermilion lacquer','C6381D',.32,.27,'Alloy',.165,.07,.17,.35)
    material('lacquer','12   Cinnabar shade','792119',.24,.32,'Keyaki',.17,.10,.20,.32)
    material('wood','13   Keyaki, oiled','89442A',.04,.34,'Keyaki',.22,.16,.51,.22)
    material('ebony','14   Black persimmon','3D251E',.03,.34,'Keyaki',.24,.21,.42,.20)
    material('jade','15   Patinated copper','396460',.57,.36,'Alloy',.17,.23,.52)
    material('water','16   Aonibi river enamel','11505C',.43,.215,'Tide',.245,.23,.31,.35)
    material('slate','17   Temple tile','303F46',.35,.34,'Grit',.2,.23,.25)
    material('stone','18   Limestone','C5B499',.04,.56,'Grit',.18,.34,.29)
    material('basalt','19   Foundation basalt','61584E',.14,.5,'Grit',.18,.35,.32)
    material('moss','20   Moss felt','526345',.08,.65,'Grit',.135,.50,.43)
    material('pine','21   Cypress','21413A',.16,.6,'Grit',.12,.36,.43)
    material('leaf','22   Old leaf','9A8245',.23,.59,'Grit',.14,.24,.45)
    material('road','23   Charcoal enamel','303031',.24,.43,'Grit',.18,.17,.25)
    material('glass','24   Smoked blue glass','1E3944',.54,.20,coat=.45)
    material('light','25   Lantern silk','FFBD65',.1,.32,light=2.7)
    material('ruby','26   Ruby pin','FC4F1B',.12,.26,coat=.33,light=1.7)
    # Small, distant façades shade without microscopic relief.
    for k,c,m,r in [('a','AF9270',.52,.39),('b','6B6862',.5,.4),('c','526366',.55,.33),
                     ('d','D6C7A8',.23,.45),('e','836553',.48,.39),('f','3D494E',.47,.4),
                     ('g','B09D7F',.37,.4),('h','393633',.21,.54),('i','856941',.69,.36)]:
        material(k,'Atlas   /   '+k.upper(),c,m,r)
