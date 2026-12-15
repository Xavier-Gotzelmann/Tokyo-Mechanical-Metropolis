"""The brass tide / Odaiba to Shibaura."""
from architecture import *
from photography import atelier
from transport import train,launch
RZ=radians(-21.19)
def absolute(p):
    x,y=rotate(p[0],p[1],RZ)
    return x-32,y+1,p[2]
def tide():
    with group('21  /  Tide machine'):
        m=Mesh()
        for j,r in enumerate((117,124,128,147,160,163,197,258,322)):
            m.ring((0,-210,-6.45+j*.044),r,1 if j not in (0,3) else 4,1.4,'gold' if j%3==0 else 'jade',160,edge=.14)
        chapter(m,(0,-210,-5.72),144,180,11,'brass',5)
        for j in range(18):
            a=tau*j/18
            screw(m,pt(155,a,-6.51,0,-210),2.1,'gold',a)
        m.finish('Soundings  /  concentric tide rings')
        with group(parent=empty('Submerged carriage',(0,-210,2))) as carriage:
            m=Mesh()
            m.cyl((0,0,-19),112,27,'steel',132)
            m.ring((0,0,-3.54),110,4,9,'brass',144,edge=.83)
            m.ring((0,0,1.11),110,2,1.32,'gold',144,edge=.2)
            m.cyl((0,0,-3),31,13,'bronze',88)
            m.finish('Caisson')
            drive=lambda f:1.05*ease(f/148)+.0032*f
            o=wheel('Tide register  •  64 teeth',(0,0,4),102,64,drive=drive,mat='copper',arms=8,h=13)
            with group(parent=o):
                m=Mesh()
                m.ring((0,0,5.6),69,8,3.5,'steel',132,edge=.8)
                m.ring((0,0,7.3),65,.88,.89,'gold',128)
                m.ring((0,0,7.3),73,.88,.89,'gold',128)
                chapter(m,(0,0,7.56),72,160,5.9,'gold',8)
                mon(m,(0,0,38.5),9.3)
                m.cyl((0,0,37.2),10,2.34,'brass',52)
                m.finish('Ocean dial')
            stroke(carriage,17,-28,48,snap=.025)
        for j in (-1,1):
            with group(parent=empty('Wave escapement',(j*179,-210,-1.12))) as sub:
                wheel('Floodgate ratchet',(0,0,0),54,34,drive=lambda f:-.011*f,mat='brass',arms=5,h=7)
                m=Mesh()
                m.ring((0,0,-1),63,6,9,'bronze',84,edge=1)
                m.ring((0,0,3.3),63,2.1,1,'gold',84)
                m.cyl((0,0,-9),61,9,'black',84)
                m.finish('Auxiliary well')
                stroke(sub,15,1+(j+1)*4,58+(j+1)*5)
        tag=plaque('Tokyo Bay','東京湾',(0,-134,29),198,a=.058,letters='ivory',height=.251)
        stroke(tag,48,3,50,snap=.019)
        m=Mesh()
        for j in (-1,1):
            piston(m,(j*85,-134,-24),4.8,53)
        stem=m.finish('Nameplate supports')
        stroke(stem,48,3,50,snap=.019)
        # The back carriage lifts outside the dial before advancing across it.
        # The plate underside must clear both the toothed rim and chapter ring.
        for o in (tag,stem):stroke(o,-168,14,43,axis=1,snap=0)
        # Sample the actual Blender curves, including the motion-blur interval.
        clearance=[]
        for j in range(8,401):
            D.scene.frame_set(j//8,subframe=(j%8)/8)
            dy=tag.location[1]-carriage.location[1]
            radius=dy*cos(.058)-.5*198*.251
            underside=tag.location[2]-198*.029
            if radius<=107:
                clearance.append((underside-carriage.location[2]-12.74,j/8,radius))
            assert radius>39 and (85**2+dy**2)**.5-4.8*1.09>106
            assert abs(tag.location[1]+134-stem.location[1])<.0002
        D.scene.frame_set(1)
        print('Tide carriage minimum gap / frame / radius',min(clearance),flush=True)
        assert min(clearance)[0]>.36
def pylon(x,delta):
    with group('22  /  Twin pylons'):
        m=Mesh()
        m.cyl((x,0,-18),65,26,'steel',80)
        m.ring((x,0,-6),62.5,2,2,'gold',80)
        m.finish('Submerged footing')
        cassette('Screw jack',(x,0,1.7),45,48,travel=17,start=18+delta,end=68+delta,angle=-1.9,mat='brass')
        with group(parent=empty('Anchorage',(x,0,0))) as base:
            m=Mesh()
            m.box((0,0,11.2),(29,56,12),'bronze')
            m.box((0,0,17),(28,55,2.6),'stone')
            for j in (-1,1):
                m.box((0,19*j,22),(18,18,13),'ivory')
                m.box((0,19*j,27),(17,16,2),'brass')
                for s in (-1,1):
                    m.cyl((s*6,19*j,20),1.5,14,'nickel',16)
            m.finish('Granite island and pivot shoes',bevel=.56)
            stroke(base,28,25+delta,79+delta,snap=.015)
        with group(parent=empty('Suspension tower',(x,0,0))) as tower:
            m=Mesh()
            for d in (-1,1):
                m.beam((0,19*d,19),(0,16*d,127),8.2,7.6,'ivory')
                for side in (-1,1):
                    m.beam((3.99*side,19*d,19),(3.99*side,16*d,127),.56,7.8,'gold')
                    m.beam((0,19*d+3.78*side,19),(0,16*d+3.78*side,127),.58,8,'nickel')
                m.box((0,d*16,126.4),(9.3,9.3,3.3),'brass')
                m.rod((0,d*16-3.93,127.8),(0,d*16+3.93,127.8),3.2,'steel',24)
                m.ball((0,16*d,131.38),.85,'ruby')
                m.box((.1,17*d,75),(8.78,8.3,2.4),'brass')
                m.box((.1,17.82*d,49.5),(9.45,8.5,3.4),'brass')
                for j in range(4):
                    m.box((0,d*(18.2-.41*j),58+j*17),(8.25,8.14,.57),'steel')
            for z,w,h in ((35,40,7.4),(48,39,6.1),(88,34,5.4),(117,33,6)):
                m.box((0,0,z),(6.24,w,h),'ivory')
                m.box((0,0,z+h*.5),(7.32,w,.75),'gold')
                m.box((0,0,z-h*.49),(7.29,w,.56),'bronze')
                for d in (-1,1):
                    for side in (-1,1):
                        m.beam((0,d*8,z),(0,d*16,z+side*8),3.3,3.6,'ivory')
            m.finish('Ivory portal  /  127 m',bevel=.19)
            stroke(tower,143,30,115,snap=.007)
def deck():
    with group('23  /  Rainbow Bridge'):
        with group(parent=empty('Suspended double deck')) as rise:
            m=Mesh()
            for j in (-1,1):
                m.box((0,j*11.61,51),(870,1.91,2.34),'ivory')
                m.box((0,j*11.61,60),(870,1.48,1.79),'ivory')
                m.box((0,j*12.49,60.51),(870,.48,.51),'gold')
                m.box((0,j*11.91,61.7),(870,.38,1.65),'steel')
                m.box((0,j*12.08,62.6),(870,.74,.37),'brass')
                for i in range(-43,44):
                    a=(i*10,11.64*j,51 if i%2 else 60)
                    b=(i*10+10,11.64*j,60 if i%2 else 51)
                    m.beam(a,b,1.07,.94,'ivory')
                    if i%2:m.beam((i*10,j*11.5,51),(i*10,j*11.5,60),.65,.65,'ivory')
                    if i%4==0:
                        m.cyl((i*10,j*11.61,65),.16,7,'bronze',6)
                        m.rod((i*10,j*11.61,68.5),(i*10,j*9.4,69),.18,'brass',6)
                        m.ball((i*10,j*9.4,69),.44,'light',8,4)
                for l in (3,8):
                    m.box((0,j*l,61.1),(870,.23,.29),'ivory')
            m.box((0,0,60),(870,22,2),'road')
            m.box((0,0,51),(870,22,1.76),'steel')
            m.box((0,0,61.53),(870,.69,1.09),'brass')
            for k in range(-60,61):
                for j in (-1,1):m.box((7*k,j*5.44,61.044),(3,.22,.16),'gold')
            m.finish('Expressway 11 and lower rail deck',bevel=.042,segments=1)
            for s in (-1,1):
                m=Mesh()
                for d in (-1,1):
                    for j in range(44):
                        u=j/44
                        v=(j+1)/44
                        def point(t):
                            return 285*t*s,(11.84+4.16*t*t)*d,68.3+61*t*t
                        a,b=point(u),point(v)
                        m.rod(a,b,1.22,'ivory',10)
                        m.ball(a,.92,'brass',8,5)
                        if j%2 and a[2]>62:
                            m.rod((a[0],11.66*d,61),a,.44,'ivory',7)
                    for j in range(18):
                        def far(t):return (285+123*t)*s,(16-4*t)*d,129.3-66*t-31*t*(1-t)
                        a,b=far(j/18),far((j+1)/18)
                        m.rod(a,b,1.22,'ivory',10)
                        if j%2:
                            m.rod((a[0],11.66*d,61),a,.26,'brass',6)
                m.finish('Suspenders • east' if s>0 else 'Suspenders • west')
            stroke(rise,143,30,115,snap=.007)
        for s in (-1,1):
            m=Mesh()
            for j in (0,1,2,3):
                x=(412+j*60)*s
                m.box((x,0,18),(14.4,29,60),'stone')
                m.box((x,0,46),(17,30,5),'brass')
                m.box((x,0,48),(21,28,2),'bronze')
            m.box((s*530,0,53.5),(204,24,13),'steel')
            m.box((s*530,0,60),(204,24,1.9),'road')
            for j in (-1,1):m.box((s*530,12*j,56),(204,1,5),'ivory')
            obj=m.finish('Approach and anchorages',bevel=.47)
            stroke(obj,78,45+(s+1)*7,111+(s+1)*6)
def build():
    from windows import engrave
    engrave()
    atelier(46,world=.55,key=121,fill=58,rim=75,exposure=-.58,mist=(.8,2.38,.38),tint='9AA8A9')
    town(trees=False,density=.56,high_count=9,mid_count=74,skip=(316305907,316305908,275936305,749205417,316305913,4848879))
    with group(parent=empty('Daiba Line    /    21° 11′ SE',(-32,1,0),RZ)):
        tide()
        for x,d in [(-285,0),(285,9)]:pylon(x,d)
        deck()
        line=train("Yurikamome",(19,-9.4,52.2),0,15.5,6,279,1,192,w=3.35,h=4.8,accent="jade")
        stroke(line,143,30,115,snap=.007)
        launch(-153,108,-6.6,.31,212)
        launch(105,240,-6.6,-2.74,159)
    cam('02   /   Water escapement',[
        (1,absolute((43,-586,310)),absolute((1,-219,3)),58,7.4,.985,3),
        (44,absolute((-37,-598,371)),absolute((-5,-145,22)),63,7.7,1,0),
        (82,absolute((-218,-763,382)),absolute((-34,-69,41)),52,7.1,1,-2),
        (127,absolute((-392,-1055,406)),absolute((-7,10,47)),48,7.5,1,-2),
        (154,absolute((-232,-1001,351)),absolute((49,35,60)),47,7.7,1,-1),
        (176,absolute((76,-732,223)),absolute((196,25,73)),45,7.8,1,0),
        (192,absolute((221,-394,147)),absolute((279,2,79)),48,10,1,0)])
