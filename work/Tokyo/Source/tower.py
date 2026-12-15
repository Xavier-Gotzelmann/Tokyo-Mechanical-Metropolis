"""Tokyo Tower. Four trussed legs hinge onto a separate elevated carriage."""
from architecture import *
from photography import atelier
def hub():
    with group('20  /  Azimuth and footings'):
        m=Mesh()
        m.cyl((0,0,-1.7),105,4.1,'ebony',160)
        m.ring((0,0,.56),102,3.2,1.6,'brass',160,edge=.25)
        m.ring((0,0,.8),96,8.5,2.3,'steel',160,edge=.5)
        m.ring((0,0,2.1),98.7,.59,.62,'pin',160)
        chapter(m,(0,0,2.2),98,240,4.3,'gold',10)
        m.cyl((0,0,1.2),75,3,'bronze',112)
        m.ring((0,0,2.8),53,31,.5,'wood',120)
        for j in range(16):
            a=j*tau/16
            screw(m,pt(101.8,a,1.35),1.17,'steel',a)
        for j in range(4):
            a=pi*j/2
            for s in (-1,1):m.box(pt(61,a+s*.037,3.14),(35,1.7,1.16),'brass',a)
            m.box(pt(47,a,3.6),(12,14,2.1),'stone',a)
            for k in range(5):m.box(pt(47+k,a,4.55+k*.15),(2,17,.65),'ivory',a)
        m.finish('Platform • compass rose')
        w=wheel('Azimuth  /  100 teeth',(0,0,3.5),86,100,drive=lambda f:1.1*ease((f+10)/175),arms=12,mat='brass',h=4.55,boss=False)
        # Only the crown is visible outside the centre island.
        m=Mesh()
        m.cyl((0,0,5.09),76,2.94,'bronze',132)
        m.ring((0,0,6.74),74,2.95,.8,'gold',132,edge=.2)
        m.ring((0,0,6.6),67,10,.67,'ebony',120)
        m.cyl((0,0,6.64),61,.76,'wood',120)
        for d in range(4):
            a=pi*.25+d*pi*.5
            m.box(pt(66,a,8),(16,19,3),'black',a)
            for side in (-1,1):
                m.box(pt(65,a+.117*side,10),(14,4.6,5.4),'brass',a)
                screw(m,pt(69,a+.117*side,12.75),1.59,'steel',a)
        m.finish('Pivot saddles',bevel=.16)
        # FootTown • a stepped visitor pavilion with red banding and a glazed envelope.
        m=Mesh()
        for z,height,size,face in ((7.8,1.6,61,'steel'),(11,5,59,'glass'),(13.5,1,60,'ivory'),(16,5,56,'glass'),(18.7,1.44,58,'red'),(19.7,.8,59,'nickel')):
            m.box((0,0,z),(size,size,height),face)
        for i in range(4):
            a=i*pi/2
            for j in range(13):
                x,y=rotate(29.55,(j-6)*4.35,a)
                m.box((x,y,13.16),(.83,.67,11.26),'stone',a)
        m.cyl((0,0,20.4),20,1,'steel',64)
        m.ring((0,0,21),18,2,1.54,'brass',64)
        for j in range(4):
            a=j*pi/2
            for k in (-1,1):
                x,y=rotate(25.56,k*24.54,a)
                piston(m,(x,y,19.5),1.2,4.37,'bronze')
        m.finish('FootTown',bevel=.12)
        plaque('Tokyo Tower','東京タワー',(0,-79,11.07),87,.032,letters='ivory',height=.226)
def leg(index):
    a=pi/4+index*pi/2
    with group(parent=empty('Pivot %d'%(index+1),pt(66,a,11.6),a)):
        m=Mesh()
        m.rod((0,-12.1,0),(0,12.1,0),3.47,'steel',36)
        for sign in (1,-1):
            for y,r,mat in ((9.5,4.17,'brass'),(11.75,3.47,'red'),(12.94,2.84,'pin'),(13.39,1.69,'black')):
                m.rod((0,(y-.48)*sign,0),(0,(y+.48)*sign,0),r,mat,32)
            m.rod((0,13.69*sign,0),(0,14.26*sign,0),1.09,'gold',6)
        m.finish('Trunnion',bevel=.08)
        with group(parent=empty('Hinged lattice leg')) as pivot:
            levels=((0,0,7.55),(-5.8,9.6,7.1),(-11.1,19.2,6.5),(-16.7,30.9,5.93),(-22.4,43.3,5.2),(-27.9,56.9,4.36),(-33.32,70.4,3.91))
            def corners(v):
                x,z,w=v
                return [(x+dx*w,dy*w,z) for dx,dy in ((1,0),(0,1),(-1,0),(0,-1))]
            m=Mesh()
            for j,(v,u) in enumerate(zip(levels,levels[1:])):
                low,high=corners(v),corners(u)
                for d in range(4):
                    e=(d+1)%4
                    m.beam(low[d],high[d],1.30,1.51,'red')
                    m.rod(low[d],high[d],.53,'copper',8)
                    m.beam(low[d],low[e],1.02,1.02,'red')
                    m.beam(low[d],high[e],.64,.76,'red')
                    m.beam(low[e],high[d],.6,.61,'lacquer')
                    m.beam(blend(low[d],high[d],.5),blend(low[e],high[e],.5),.28,.33,'brass')
                    m.ball(low[d],1.016,'brass',12,8)
                for d in (1,3):
                    p=low[d];q=high[d]
                    m.beam((p[0],p[1]*1.10,p[2]),(q[0],q[1]*1.10,q[2]),.40,.32,'gold')
            m.finish('Built-up red steel • diagonal lattice',bevel=.048,segments=1)
            m=Mesh()
            for d in (-1,1):
                m.rod((-4,d*2.46,3),(-30,d*2.46,60),.6,'nickel',12)
                m.rod((-4,d*2.46,3),(-14,d*2.46,24.92),1.26,'steel',14)
                m.rod((-13.37,d*2.46,23.6),(-14.51,d*2.46,26.08),1.55,'gold',16)
            m.finish('Guide pistons')
            hinge(pivot,radians(34),4+index*3,86+index*3,1,.012)
def arches():
    m=Mesh()
    for j in range(4):
        a=pi*j/2
        def arc(q,dh=0):
            z=31+29.5*(1-q*q)**.75+dh
            half=48-.305*z
            x,y=rotate(q*half,-half,a)
            return (x,y,z)
        for i in range(32):
            t=i/16-1
            u=t+1/16
            m.beam(arc(t),arc(u),1.36,1.48,'red')
            m.beam(arc(t,3.2),arc(u,3.2),1.26,1.38,'red')
            m.beam(arc(t),arc(u,3.2),.51,.55,'brass')
            if i%4==0:
                v=arc(t,3.25)
                x,y=rotate(t*23.23,-23.23,a)
                m.beam(v,(x,y,81.3),.67,.75,'red')
    arch=m.finish('Four arch spandrels',bevel=.062,segments=1)
    stroke(arch,75,53,92,snap=.009)
def lattice(m,levels):
    for j,((h,r),(z,t)) in enumerate(zip(levels,levels[1:])):
        col='ivory' if (90<=h<113 or 155<=h<173 or 195<=h<218 or 235<=h<246) else 'red'
        size=clamp((290-h)/150,.55,1.17)
        m.cyl((0,0,(h+z)/2),min(4.23,r*.46),z-h,'lacquer' if col=='red' else 'stone',12)
        for d in range(4):
            a=d*pi*.5
            def v(x,y,z):
                u,w=rotate(x,y,a)
                return (u,w,z)
            p,q=v(-r,-r,h),v(r,-r,h)
            u,w=v(-t,-t,z),v(t,-t,z)
            m.beam(p,u,1.61*size,1.67*size,col)
            m.beam(p,q,1.15*size,1.15*size,col)
            m.beam(p,w,.82*size,.74*size,col)
            m.beam(q,u,.82*size,.74*size,col)
            m.beam(blend(p,u,.5),blend(q,w,.5),.47*size,.46*size,col)
            m.beam(blend(p,q,.5),u,.32*size,.34*size,col)
            m.beam(blend(p,q,.5),w,.32*size,.34*size,col)
            if h<177:
                for f in (.25,.75):
                    m.beam(blend(p,q,f),blend(u,w,f),.26,.26,'brass')
            m.ball(p,1.07*size,'bronze' if j%2==0 else col,8,5)
        if j in (2,5,8):
            m.ring((0,0,h),r*1.39,.62*size,1.2*size,'gold',4,a=pi*.25,sm=False)
def deck():
    m=Mesh()
    for h,th,diam,mat in ((136,2.3,32,'red'),(138,2,37,'red'),(139.8,1.6,44,'ivory'),
           (142.2,3.4,43,'glass'),(144.3,.88,45,'red'),(146.8,4.1,43,'glass'),(149.3,1.27,45,'ivory'),
           (151,2.1,44,'red'),(152.6,.95,46,'gold'),(153.51,.94,41,'steel')):
        m.box((0,0,h),(diam,diam,th),mat)
    for j in range(4):
        a=pi*j/2
        for i in range(15):
            x,y=rotate((i-7)*3.0,-21.56,a)
            m.box((x,y,144.9),(.36,.47,9.9),'ivory' if i%7==0 else 'brass',a)
            if i%3==0:m.ball((x,y,153.5),.39,'light',8,6)
        for d in (-1,1):
            x,y=rotate(21*d,-21,a)
            m.beam((x,y,139.8),(x*.48,y*.48,129),1.6,1.55,'red')
    m.finish('Main deck • 150',bevel=.09)
def top_deck():
    m=Mesh()
    for h,r,th,mat in ((239,7.5,1.2,'red'),(241,8.92,1.7,'ivory'),(243,10.4,2.6,'red'),(246.57,11,4.82,'glass'),(249.1,11.5,1,'ivory'),(250.44,10.97,1.8,'red'),(251.45,10.4,.64,'gold'),(252.35,8.8,1.3,'nickel')):
        m.cyl((0,0,h),r,th,mat,16,a=pi/16,sm=False)
    for i in range(24):
        a=i*tau/24
        m.rod(pt(10.93,a,244),pt(10.93,a,249),.19,'nickel',6)
        if i%4==0:m.cyl(pt(9.8,a,252.9),.23,2.6,'ruby',7)
    m.finish('Top deck • 250',bevel=.067,segments=1)
def antenna():
    m=Mesh()
    for j in range(12):
        r=4.16-j*.238
        z=250.6+j*6.4
        mat='red' if j//2%2==0 else 'ivory'
        m.cyl((0,0,z+3.2),r,6.52,mat,24,r-.26)
        m.ring((0,0,z+6.1),r,.51,.64,'gold' if j in (1,3,8) else mat,24)
        if j<8:
            for k in range(8):
                a=k*tau/8
                m.rod(pt(r+.32,a,z),pt(r+.05,a,z+6.52),.25,mat,7)
        if j in (1,3,4,6,8):m.cyl((0,0,z),r+1.04,.72,mat,36)
    m.cyl((0,0,329.8),.62,5.8,'red',14,.34)
    m.ball((0,0,333),.87,'ruby',12,7)
    m.finish('Broadcasting mast  /  333 m',bevel=.033,segments=1)
def build():
    from windows import engrave
    engrave()
    atelier(45,key=164,rim=92,fill=63,world=.44,exposure=-.58,mist=(1.2,2.78,.35),tint='84979D',aim=(0,0,.23))
    safe=Point(0,0).buffer(105)
    def height(x,y,h,i):
        d=hypot(x,y)
        if -95<x<28 and -208<y<-83:return min(h,max(12,(-y-78)*.47))
        return min(h,42+d*.09,147)
    town(exclude=(-4247312,),void=safe,clear=safe,cutparks=safe,height_filter=height,density=.95,high_count=97,mid_count=432)
    # The full structure is oriented diagonally to the red index.
    with group(parent=empty('Tokyo Tower   /   1958',(0,0,0),radians(-11))):
        hub()
        with group('21  /  Four sprung legs'):
            for i in range(4):leg(i)
            arches()
        with group('22  /  Elevator and observation decks'):
            m=Mesh()
            for j in range(4):
                a=pi*j/2
                m.box(pt(4.65,a,51),(1.3,9.4,61),'red',a)
                for d in (-1,1):
                    m.cyl(pt(6.41,a+d*.724,51),.55,60,'gold',12)
                for k in range(14):m.box(pt(5.36,a,22.5+k*4.25),(.65,10,.36),'ivory',a)
            core=m.finish('Lift guide')
            stroke(core,63,27,81)
            with group(parent=empty('Lower trunk')) as bottom:
                m=Mesh()
                lattice(m,[(81,23.5),(90,21.46),(101,19.1),(113,16.9),(124,14.7),(136,12.91),(145,11.9),(155,10.96)])
                m.finish('Red and white lattice I',bevel=.05,segments=1)
                deck()
                stroke(bottom,112,34,106,snap=.007)
                with group(parent=empty('Upper trunk')) as top:
                    m=Mesh()
                    lattice(m,[(154,10.94),(162,10.41),(173,9.37),(184,8.41),(195,7.61),(207,6.95),(218,6.41),(227,6.02),(235,5.6),(246,5.12)])
                    m.finish('Red and white lattice II',bevel=.039,segments=1)
                    top_deck()
                    stroke(top,102,87,162,snap=.006)
                    with group(parent=empty('Aerial')) as tip:
                        antenna()
                        stroke(tip,81,128,193,snap=.005)
    marker('Catch  /  Lower collar',96)
    with group('24  /  Index and lock'):
        m=Mesh()
        for r,w,h,z,mat in [(108,.66,.61,.3,'brass'),(111,.97,.63,.4,'gold'),(114,.37,.46,.36,'bronze'),(134,.81,.64,.13,'bronze'),(136,.52,.94,.33,'brass'),(139,.47,.54,.12,'bronze')]:
            m.ring((0,0,z),r,w,h,mat,192)
        chapter(m,(0,0,.148),132,360,14,'brass',10)
        for j in range(32):
            a=tau*j/32
            polarbox(m,0,0,.13,121,a,13,.68,.37,'gold')
        m.finish('Concentric table engraving')
        m=Mesh()
        for j in range(4):
            a=j*pi*.5+radians(-11)
            for z,w,h,mat in ((79,3.11,1.51,'red'),(80.36,3.26,.81,'gold'),(81.6,3.1,1.6,'steel'),(82.9,3.42,1.03,'red')):
                m.box(pt(22.71,a,z),(w,49,h),mat,a)
            for k in range(13):
                x,y=rotate(24.45,(k-6)*3.83,a)
                m.ball((x,y,81.5),.44,'gold')
        collar=m.finish('Leg • locking rail',bevel=.12)
        stroke(collar,84,43,95)
    cam('03   /   Trunnion',[
        (1,(-52,-154,60),(-54,-49,31),52,14,.974,1),
        (33,(-32,-192,118),(-16,-77,14),44,12,1,0),
        (54,(5,-229,134),(-10,-41,41),44,10,.96,-1),
        (72,(53,-253,133),(0,-9,86),46,9.4,1,-2),
        (85,(87,-245,157),(0,-3,112),51,8.4,1,-4),
        (100,(149,-219,184),(0,0,140),55,8.7,.99,-3),
        (126,(332,-215,257),(0,0,182),49,7.9,1,-2),
        (160,(710,-92,417),(0,0,175),42,3.2,1,0),
        (181,(816,92,462),(6,-12,175),41,3.2,1,0),
        (201,(842,231,512),(19,-28,162),42,3.3,1,1),
        (240,(703,622,631),(16,-47,155),44,3.1,1.005,0)])
