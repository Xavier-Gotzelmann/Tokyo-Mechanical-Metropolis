"""A compass limb passes across the two viewing stations, hiding the change of scale."""
from architecture import *

def limb(lens,entering=False):
    with group('01  /  Azimuth transit'):
        near=.293 if not entering else .321
        angle=.273
        scale=near*36/lens/75
        holder=empty('Near gimbal',(0,0,-near),(0,0,angle),parent=D.scene.camera)
        holder.scale=(scale,)*3
        with group(parent=holder):
            rail=empty('Gimbal travel')
            with group(parent=rail):
                m=Mesh()
                # Pierced outriders on the inside of a broad copper dial.
                center=147
                for r,w,z,h,mat in [(77,3,0,5,'brass'),(91,7,.4,4,'bronze'),(94,1,2.61,1,'gold'),(120,67,-4,3,'black'),
                                (147,106,-1.39,3.24,'bronze'),(97,5,.66,3.81,'gold'),(104,7,0,4.04,'black'),
                                (110,2,1.6,1.24,'gold'),(128,34,.37,2.42,'jade'),(147,3,.5,3.64,'brass'),(161,23,.5,2.67,'lacquer'),
                                (176,6,.31,3.95,'brass'),(189,17,.4,3.39,'steel'),(200,3,.47,4.07,'gold'),
                                (212,5,0,3.47,'bronze'),(216,1,0,3.63,'gold')]:
                    m.ring((0,0,z),r,w,h,mat,112,-1.38,2.76,edge=.33)
                for j in range(-18,19):
                    a=j*.092
                    for r,z in ((81,2.13),(207,2.36)):
                        polarbox(m,0,0,z-.83,r,a,17,3.27,2.24,'steel')
                    if abs(j)<14:
                        polarbox(m,0,0,2.22,136.41,a,16.04 if j%3 else 21.24,2.04 if j%3 else 3.74,1.416,'gold')
                        for i in range(1,4):
                            polarbox(m,0,0,2.28,140.51,a+.023*i,6.43,1.128,.827,'ivory')
                        if j%3==0:
                            screw(m,pt(160.83,a,2.188),6.11,'brass',a+.671,True)
                            screw(m,pt(189.44,a,2.413),3.58,'nickel',a+1.866,True)
                        else:
                            m.box(pt(160.8,a,2.071),(4.81,4.8,.638),'gold',a+.785)
                o=m.finish('Vernier and hour markers')
                o.visible_shadow=False
                o.visible_glossy=False
                o.visible_diffuse=False
                o.visible_transmission=False
                o.visible_volume_scatter=False
                shift=12.5 if D.key=='limb' else (.5 if entering else D.n+.5)
                def travel(t):return -center-11.28*t
                times=list(range(-13,14))
                motion(rail,'location',[(shift+t,travel(t)) for t in times],0)
                motion(o,'rotation_euler',[(shift+t,-.02*t) for t in times],2)
                # Keep the limb outside the light field except during the crossing.
                for f,v in [(shift-14,True),(shift-13,False),(shift+13,False),(shift+14,True)]:
                    o.hide_render=v
                    o.keyframe_insert(data_path='hide_render',frame=f)
