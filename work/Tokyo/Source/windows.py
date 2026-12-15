"""Projection tiles for distant machined city blocks. Keep roof material independent of wall patterns."""
from bench import *
from finishes import linear
def engrave(dusk=False):
    maps=[]
    for variant in range(3):
        rng=np.random.default_rng(881+variant)
        W=512
        # Channels contain recess, roughness and warm window masks. One tile covers 16 floors.
        size=32
        y,x=np.mgrid[:W,:W]
        i,j=x//size,y//size
        x,y=x%size,y%size
        lo=(4,2,6)[variant]
        width=(28,31,25)[variant]
        sill=(8,12,5)[variant]
        height=(26,24,27)[variant]
        window=(x>=lo)&(x<=width)&(y>=sill)&(y<=height)
        if variant==1:window&=(j%5!=4)|(i%2==0)
        if variant==2:window&=(i%5!=0)
        randoms=rng.random((16,16))[j,i]
        rows=rng.random(16)[j]
        mask=(randoms>.941-(.14 if dusk else .019)*rows)&window
        if variant==0:mask&=((x>13)|(y<23))
        image=np.ones((W,W,4),'f')
        image[:,:,0]=np.where(window,.205+randoms*.19,np.where(y<2,.69,.945))
        image[:,:,1]=np.where(window,.237+.079*rows,.429)
        image[:,:,2]=np.where(mask,.24+(randoms*.861),0)
        image[y==sill-1,0]=.598
        raw=bpy.data.images.new('Fenestration • %d'%variant,width=W,height=W,alpha=True,float_buffer=False)
        raw.colorspace_settings.name='Non-Color'
        raw.pixels.foreach_set(image.ravel())
        raw.update()
        raw.pack()
        maps.append(raw)
    for i,key in enumerate('abcdefghi'):
        mat=D.materials[key]
        nodes=mat.node_tree.nodes
        wire=mat.node_tree.links.new
        bs=nodes.get('Principled BSDF')
        def node(T,X,Y):
            n=nodes.new('ShaderNode'+T)
            n.location=(X,Y)
            return n
        texco=node('TexCoord',-1350,70)
        scale=node('VectorMath',-1140,160)
        scale.operation='MULTIPLY'
        scale.inputs[1].default_value=(1/(16*(2.71+i*.13)),1/(16*(2.81+i*.116)),1/(16*(3.42+(i%4)*.2)))
        wire(texco.outputs['Object'],scale.inputs[0])
        im=node('TexImage',-920,100)
        im.image=maps[i%3]
        im.projection='BOX'
        im.projection_blend=.08
        wire(scale.outputs[0],im.inputs[0])
        channels=node('SeparateColor',-611,76)
        wire(im.outputs[0],channels.inputs[0])
        geom=node('NewGeometry',-1120,515)
        vertical=node('VectorMath',-916,537)
        vertical.operation='CROSS_PRODUCT'
        vertical.inputs[1].default_value=(0,0,1)
        wire(geom.outputs['Normal'],vertical.inputs[0])
        length=node('VectorMath',-640,482)
        length.operation='LENGTH'
        wire(vertical.outputs[0],length.inputs[0])
        factor=length.outputs['Value']
        dark=node('MixRGB',-299,446)
        dark.blend_type='MULTIPLY'
        if dusk:
            base=linear(['785D47','4B514F','39515A','9B9282','5C4A46','2F414A','776953','323231','725135'][i])
        else:base=tuple(bs.inputs['Base Color'].default_value[:3])
        dark.inputs[1].default_value=(*base,1)
        wire(factor,dark.inputs[0])
        wire(channels.outputs[0],dark.inputs[2])
        wire(dark.outputs[0],bs.inputs['Base Color'])
        strength=node('Math',-321,15)
        strength.operation='MULTIPLY'
        wire(factor,strength.inputs[0])
        wire(channels.outputs[2],strength.inputs[1])
        bs.inputs['Emission Color'].default_value=tuple(c*(1.82 if dusk else .36) for c in linear('FFC478'))+(1,)
        wire(strength.outputs[0],bs.inputs['Emission Strength'])
        wire(channels.outputs[1],bs.inputs['Roughness'])
