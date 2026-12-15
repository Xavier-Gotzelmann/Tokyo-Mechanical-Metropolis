"""The tide clock. A short crank brings the connecting rod through dead centre."""
from mechanisms import *
from photography import atelier
def build():
    atelier(39,key=115,fill=54,rim=62,world=.39,exposure=-.63,mist=None)
    with group('10  /  Deep movement'):
        m=Mesh()
        m.box((0,0,-8),(180,170,4),'ebony')
        m.cyl((0,0,-5),53,2,'black',144)
        for i in range(27):
            m.ring((0,0,-3.975),3+i*1.5,.07,.09,'bronze',120)
        m.ring((0,0,-3.94),29,3,.18,'wood',144)
        for i in range(30):
            a=tau*i/30
            polarbox(m,0,0,-3.82,31,a,20,.14,.19,'brass')
        m.finish('Engine-turned bed')
        for x,y,r,n in ((-2,-9,8,48),(10,-8,4,24),(22,20,13,60),(-18,22,10,45),(-24,-11,11,46)):
            wheel('Lower train',(x,y,-2.43),r,n,drive=lambda f,r=r:f*.18/r,mat='bronze',hi=False)
    with group('20  /  Transfer train'):
        step=lambda f:-.014*f+.15*math.sin(.047*f+.52)
        x,y=-10.4,2.2
        c=wheel('Tide  •  60 teeth',(x,y,0),14.4,60,angle=-.05,drive=step,mat='brass')
        hub=wheel('Receiver  •  30 teeth',(11.2,y,0),7.2,30,angle=mesh_angle(0,60,30,-.05),drive=lambda f:-2*step(f),mat='copper',arms=5)
        a=radians(-61)
        w=pt(12,a,0,11.2,y)
        wheel('Escape  •  20 teeth',w,4.8,20,angle=mesh_angle(a,30,20,mesh_angle(0,60,30,-.05)),drive=lambda f:3*step(f),mat='nickel',arms=4)
        a=radians(-87)
        w2=pt(20.16,a,0,x,y)
        wheel('Return  •  24 teeth',w2,5.76,24,angle=mesh_angle(a,60,24,-.05),drive=lambda f:-2.5*step(f),mat='steel',arms=4)
        m=Mesh()
        for xx,yy,r in ((x,y,3.0),(11.2,y,1.5),(*w[:2],1.3),(*w2[:2],1.3)):
            m.cyl((xx,yy,-2.91),r,5.81,'steel',48)
            m.cyl((xx,yy,-3.2),r*1.65,1.38,'brass',48)
        m.finish('Bearings • lower face',bevel=.07)
        with group(parent=c):
            m=Mesh()
            m.ring((0,0,.60),10.61,3.18,.75,'bronze',180,edge=.05)
            m.ring((0,0,.984),10.85,1.71,.105,'jade',180,edge=.032)
            m.ring((0,0,1.043),11.65,.046,.052,'pin',180)
            m.ring((0,0,1.043),10.21,.046,.052,'pin',180)
            m.ring((0,0,1.07),9.57,.98,.3,'black',180,edge=.06)
            for i in range(12):
                phi=tau*(i+.5)/12
                screw(m,pt(10.9,phi,1.051),.23,'brass',phi,True)
                for s in (-1,1):
                    m.ring((0,0,1.06),10.90,.043,.02,'gold',9,phi+s*.057-.042,.084)
            for j in range(6):
                phi=tau*j/6
                for a in (-.12,.12):
                    u=phi+a
                    m.rod(pt(3.3,phi,.07),pt(9.2,u,.34),.147,'gold',10)
                screw(m,pt(6.38,phi,.539),.32,'nickel',phi,True)
            m.ring((0,0,3.50),2.46,.083,.46,'gold',72)
            m.ring((0,0,1.22),10.05,.067,.08,'pin',132)
            m.ring((0,0,1.22),9.09,.076,.08,'gold',132)
            chapter(m,(0,0,1.25),9.93,180,.63,period=5)
            mon(m,(0,0,5.02),1.36)
            m.cyl((0,0,4.67),1.58,.68,'gold',72)
            m.finish('Minute track and red seal')
            for i in range(12):
                a=tau*i/12
                legend('%02d'%(i*5),pt(10.89,a,1.046),1.04,'ivory',a-pi/2,depth=.012,spacing=1.03)
        # The crank pin, connecting rod and slider share a closed-form constraint.
        with group(parent=hub):
            m=Mesh()
            m.cyl((4.38,0,1.95),.62,3.5,'steel')
            m.cyl((4.38,0,1.25),.96,.64,'gold')
            m.finish('Eccentric pin',bevel=.043)
        rod=empty('Connecting rod • 18 m')
        slider=empty('Guided piston')
        with group(parent=rod):
            m=Mesh()
            m.box((9,0,0),(16.9,1.26,.61),'steel')
            m.box((9,0,.32),(15.3,.55,.086),'brass')
            m.box((9,0,.39),(14.95,.14,.063),'black')
            for j in (0,18):
                m.cyl((j,0,0),1.47,.92,'bronze',56)
                m.ring((j,0,.41),1.18,.42,.35,'gold',48)
                screw(m,(j,0,.58),.77,'nickel',.72)
            m.finish('Rod and split bearings',bevel=.028)
        with group(parent=slider):
            m=Mesh()
            m.rod((0,0,0),(23,0,0),.67,'nickel',32)
            m.rod((1,0,0),(3.3,0,0),1,'brass',32)
            m.finish('Crosshead and plunger',bevel=.04)
        for f in range(-2,102,3):
            a=mesh_angle(0,60,30,-.05)-2*step(f)
            X,Y,Z=pt(4.38,a,3.27,11.2,y)
            dx=sqrt(18**2-(Y-y)**2)
            rod.location=(X,Y,Z)
            rod.rotation_euler[2]=atan2(y-Y,dx)
            slider.location=(X+dx,y,Z)
            rod.keyframe_insert(data_path='rotation_euler',index=2,frame=f)
            rod.keyframe_insert(data_path='location',frame=f)
            slider.keyframe_insert(data_path='location',frame=f)
        m=Mesh()
        m.rod((37,y,3.27),(47,y,3.27),2.4,'steel',48)
        for j in range(7):
            m.rod((37+j*1.2,y,3.27),(37.45+j*1.2,y,3.27),2.5,'brass',48)
        m.finish('Fixed cylinder',bevel=.08)
    with group('30  /  Bezel'):
        m=Mesh()
        for r,w,z,h,mat in ((30.7,2.3,0,7,'bronze'),(29.45,.24,3.2,.48,'gold'),(32.5,3.35,3.32,.59,'steel'),(34,1,3.7,.88,'brass'),(39,8,1.4,4,'ebony')):
            m.ring((-2,0,z),r,w,h,mat,160,.225,tau-.5,edge=.08)
        chapter(m,(-2,0,3.63),33.44,300,1.24,'gold',10,arc=tau-.5,a=.225)
        for k in range(22):
            a=.3+(tau-.6)*k/21
            screw(m,pt(30.1,a,3.54,-2,0),.38,'nickel',k)
        m.finish('Gimballed bezel')
        m=Mesh()
        for r,h,mat,z in ((34,1,'bronze',9.4),(33.36,.42,'gold',9.8),(35.2,1.3,'black',10)):
            m.ring((-2,0,z),r,h,2.1,mat,144,edge=.13)
        m.finish('High bridge')
    cam('01   /   The red tooth',[
        (1,(-20,-14,14),(-8.7,1.9,3.65),60,6.6,.942,-8),
        (29,(-12,-19,16),(-5.7,1.1,2.5),57,6.3,1.0,-5),
        (60,(-.1,-24,21),(1.25,1.3,.77),52,7.2,1,1),
        (96,(14,-27,26),(11.36,.86,1.15),57.42,8.4,1.01,3)])
