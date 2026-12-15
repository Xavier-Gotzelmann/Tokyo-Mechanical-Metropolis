"""The civic machine. Stepped towers run on independent vertical guides."""
from architecture import *
from shapely import affinity
from photography import atelier,area
ANG=radians(10.47)
def world(v):
    x,y=rotate(*v[:2],ANG)
    return x,y,v[2]
def substructure():
    with group('20  /  Citizens’ plaza'):
        m=Mesh()
        m.box((55,0,1),(227,153,6),'ebony')
        m.box((55,0,4),(225,151,1),'bronze')
        for k in range(6):
            m.ring((72,0,4.6+.27*k),55-k*2,2.6,.7,'stone' if k%2==0 else 'brass',144,edge=.09)
        m.cyl((72,0,5.3),44,2.6,'black',144)
        m.ring((72,0,6.99),43.19,1.54,.85,'gold',128,edge=.15)
        for j in range(32):
            a=tau*j/32
            polarbox(m,72,0,5.22,51,a,12,.6,.36,'brass')
            screw(m,pt(56,a,4.89,72,0),.71,'gold',a,False)
        m.finish('Forecourt / concentric steps')
        wheel('Central escapement',(72,0,7.8),39.82,72,drive=lambda f:.88*ease(f/119),h=2.78,mat='brass',arms=8,boss=False)
        m=Mesh()
        m.cyl((0,0,0),30,2.74,'bronze',108)
        m.ring((0,0,1.56),28.82,2.15,.76,'gold',112,edge=.16)
        m.cyl((0,0,1.35),28,1.46,'jade',132)
        m.cyl((0,0,2.45),19.7,1.12,'red',160)
        m.ring((0,0,3.02),19.62,.35,.27,'pin',140)
        chapter(m,(0,0,2.19),27.17,120,4.84,'gold',5)
        disk=m.finish('Red enamel  /  azimuth plate',(72,0,10.7),bevel=.053,segments=1)
        turn(disk,-1.55,1,124)
        # The legend emerges independently from the lid.
        face=plaque('Shinjuku','新宿',(72,0,16.83),65,pi*.5,letters='ivory',height=.26)
        stroke(face,-72,3,39,axis=1,snap=.011)
        m=Mesh()
        for side in (-1,1):
            for x in (-1,1):m.cyl((72+x*4,side*22,13.5),1.12,4.12,'brass',16)
        spacers=m.finish('Spacers')
        stroke(spacers,-72,3,39,axis=1,snap=.011)
        m=Mesh()
        for side in (-1,1):
            m.box((28,61.95*side,10.52),(102,13,13.5),'glass')
            for h in (5,11,17):m.box((28,61.95*side,h),(103,14.5,1.63),'stone')
            for i in range(18):
                m.box((-22+i*5.8,61.95*side,11),(1.26,15,14),'brass' if i%4==0 else 'ivory')
        for j in range(32):
            a=-pi/2+(j+.5)*pi/32
            for z,h,r,w,mat in [(13,16,62,14,'glass'),(25.2,8.55,63,15,'steel'),(32,6.6,65,16,'glass'),(36.4,2.2,65,18,'brass')]:
                polarbox(m,72,0,z,r,a,w,r*pi/32+.39,h,mat)
            for z in (7,12,17,22,26,30,34.5):
                polarbox(m,72,0,z,63,a,16.3,6.76,.61,'stone')
            polarbox(m,72,0,20,55,a,.89,.76,31,'ivory')
            polarbox(m,72,0,20,71.3,a,.94,.86,32,'gold')
        m.box((151,0,21),(22,143,33),'steel')
        for j in range(8):m.box((151,0,7.4+j*4.46),(24,145,.94),'stone')
        for j in range(35):m.box((163.41,(j-17)*4,21),(1.3,1.3,34),'ivory')
        m.box((151,0,40),(25,146,3),'brass')
        block=m.finish('Metropolitan Assembly • curved court',bevel=.12,segments=1)
        stroke(block,37,-9,66,snap=.009)
def cabinet(m,center,size,z0,z1,floors,side='stone',trim='gold',core='glass',cols=13,ty=0):
    x,y=center
    dx,dy=size
    h=z1-z0
    mid=(z1+z0)/2
    m.box((x,y,mid),(dx-.34,dy-.34,h),core)
    for z,d,material in ((z0+.54,1.06,'bronze'),(z0+1.43,.73,trim),(z1-1,1.91,side),(z1,.72,trim)):
        m.box((x,y,z),(dx+.74,dy+.74,d),material)
    for j in range(floors):
        z=z0+(j+.16)*h/floors
        m.box((x,y,z),(dx+.05,dy+.05,1.13 if j%4 else 1.9),side)
        if j%4==0:
            m.box((x,y,z+.93),(dx+.36,dy+.36,.37),'brass')
    for j in range(4):
        a=pi*j/2
        r,w=(dx,dy) if j%2==0 else (dy,dx)
        for k in range(cols+1):
            thick=(k%4==0 or k==cols)
            u,v=rotate(r*.5-.02,(w-.74)*(k/cols-.5),a)
            m.box((u+x,v+y,mid),(1.27 if thick else .52,1.25 if thick else .47,h-.21),side if thick else 'nickel',a)
            if thick:
                u,v=rotate(r*.5+.58,(w-.83)*(k/cols-.5),a)
                m.box((u+x,v+y,mid),(.28,.31,h-.39),trim,a)
                for b in range(floors//3):
                    if (k//4+b+ty)%3==0:
                        u,v=rotate(r*.5+.16,(w-.83)*(k/cols-.5)+(1.25 if k!=cols else -1.25),a)
                        m.box((u+x,v+y,z0+(b*3+1.45)*h/floors),(.62,2.94,2.28*h/floors),side,a)
def sill():
    with group('21  /  Nested podium'):
        for side in (-1,1):
            cassette('Main jack  /  %d'%side,(0,side*32,5),27.36,52,travel=6,start=6,end=105,angle=side*2.2,hi=True)
        for x in (-1,1):
            for y in (-1,1):
                m=Mesh()
                piston(m,(x*24.3,y*44,2),4.7,32)
                m.finish('Rams')
        m=Mesh()
        cabinet(m,(0,0),(39,108),8,34,5,'basalt','gold',cols=16)
        for s in (-1,1):
            m.box((s*22,0,20),(6,41,18),'stone')
            for k in range(9):
                m.box((s*25,(k-4)*4.13,19),(3,1.82,18),'brass')
            m.box((s*26,0,29.72),(10,46,1.62),'gold')
        m.finish('Pilaster hall',bevel=.14,segments=1)
        with group(parent=empty('First sleeve')) as sleeve:
            m=Mesh()
            cabinet(m,(0,0),(33,97),30,91,13,'stone','brass',cols=20)
            for side in (-1,1):
                for x in (-1,1):
                    m.box((x*18,side*32,59),(6.3,24,58),'steel')
                    for k in range(6):
                        m.box((x*21.3,side*32+(k-2.5)*4.1,59),(.96,.97,58),'stone')
                    m.cyl((x*22.25,side*21.32,61),1.22,61,'gold',12)
            m.finish('Common trunk • one',bevel=.085,segments=1)
            stroke(sleeve,59,24,98,snap=.009)
            with group(parent=empty('Second sleeve')) as main:
                m=Mesh()
                cabinet(m,(0,0),(28.7,91),90,137,10,'stone','gold',cols=22)
                for side in (-1,1):
                    for x in (-1,1):
                        m.box((x*16.3,side*32,112),(5,21.6,45),'glass')
                        for k in range(5):m.box((x*19.04,side*32+(k-2)*4.55,112),(1.05,1.53,46),'stone')
                    for z in (129,133,137):
                        m.box((0,side*31.5,z),(45,43.2,1.59),'bronze' if z==133 else 'brass')
                m.finish('Common trunk • two',bevel=.069,segments=1)
                stroke(main,48,59,120,snap=.011)
                for side in (-1,1):turret(side)
def turret(side):
    delta=10 if side==-1 else 0
    with group(parent=empty(('South' if side<0 else 'North')+' • observatory',(0,side*31.9,0))) as carrier:
        m=Mesh()
        cabinet(m,(0,0),(33,33),136,192,12,'stone','bronze',cols=12)
        for j in range(4):
            a=pi*j/2
            polarbox(m,0,0,164.1,17.9,a,5.21,14.92,55.77,'glass')
            for k in range(5):
                x,y=rotate(20.42,(k-2)*3.34,a)
                m.box((x,y,164.1),(1.04,1.63 if k%2==0 else .55,56.92),'stone',a)
            for k in range(10):polarbox(m,0,0,140+4.65*k,19.68,a,2.2,15.27,.79,'brass')
            polarbox(m,0,0,191,17.7,a,7,19,2.37,'gold')
        m.finish('Faceted lower shaft',bevel=.084,segments=1)
        stroke(carrier,56,79+delta,142+delta,snap=.011)
        with group(parent=empty('Lantern')) as top:
            m=Mesh()
            cabinet(m,(0,0),(29.65,29.65),191,228,8,'ivory','brass',cols=10)
            for j in range(4):
                a=pi*j/2
                polarbox(m,0,0,208,16.4,a,4.5,13.93,33,'steel')
                for k in (-1,1):
                    x,y=rotate(17.76,k*5.3,a)
                    m.box((x,y,208),(2.6,2.74,34),'stone',a)
                for k in range(6):
                    polarbox(m,0,0,197.27+4.63*k,18.78,a,.89,12.9,.82,'brass')
                polarbox(m,0,0,224.9,15.4,a,6.54,14.2,2.26,'ivory')
                polarbox(m,0,0,231.44,13.8,a,2.3,14,5.35,'steel')
                for k in range(4):
                    x,y=rotate(14.79,(k-1.5)*3.47,a)
                    m.box((x,y,232.2),(1.5,.87,7.1),'gold',a)
            m.box((0,0,230.42),(25,25,5.21),'brass')
            m.cyl((0,0,235.21),13.76,5.43,'steel',8,a=pi/8,sm=False)
            m.cyl((0,0,238.03),13.38,.95,'brass',8,a=pi/8,sm=False)
            m.cyl((0,0,238.75),10.1,.62,'jade',48)
            m.ring((0,0,239.22),8.23,.77,.32,'ivory',60)
            for x in (-1,1):
                m.box((x*2.32,0,239.18),(1.07,7.93,.33),'ivory')
                m.cyl((10.71*x,2.1,241.17),.324,4.62,'gold',9)
                m.ball((10.71*x,2.1,243.52),.54,'ruby')
            m.box((0,0,239.23),(5.2,1.05,.43),'ivory')
            m.finish('Crown • heliport',bevel=.07,segments=1)
            stroke(top,48,115+delta,167+delta,snap=.008)
def cocoon():
    with group('22  /  Cocoon Tower',empty('Mode Gakuen',(474,232,0),.18)):
        cassette('Iris foot',(0,0,.24),32.22,56,travel=9,start=79,end=185,angle=-2.6,hi=False)
        with group(parent=empty('Woven spindle')) as needle:
            m=Mesh()
            def xyz(t,a,r=0):
                radius=17.31+10.24*max(0,sin(t*pi))**.75-2.8*t
                radius*=1-.043*cos(3*a)
                return pt(radius+r,a,4+t*199.71)
            U,V=60,42
            for k in range(V):
                t=k/V;u=(k+1)/V
                for j in range(U):
                    a=tau*j/U;b=tau*(j+1)/U
                    m.panel([xyz(t,a),xyz(t,b),xyz(u,b),xyz(u,a)],'glass' if j%20 not in (0,1,19) else 'steel',True)
                    if k%2==0:
                        m.rod(xyz(u,a,.033),xyz(u,b,.033),.26,'nickel',5)
            for j in range(3):
                for k in range(V):
                    t,u=k/V,(k+1)/V
                    for b in (-.16,.16):
                        a=j*tau/3+b
                        m.rod(xyz(t,a,.3),xyz(u,a,.3),1.36,'ivory',8)
            for j in range(19):
                for s in (1,-1):
                    for k in range(V):
                        t,u=k/V,(k+1)/V
                        a=j*tau/19+s*t*3.27
                        b=j*tau/19+s*u*3.27
                        if abs((a+pi/3)%(tau/3)-pi/3)>.13:
                            m.rod(xyz(t,a,.48),xyz(u,b,.48),.71,'ivory',7)
            m.cyl((0,0,203.7),14.94,.68,'steel',54)
            m.ring((0,0,204.1),14.54,.85,.74,'nickel',60)
            m.finish('Cross-woven exoskeleton')
            stroke(needle,208,107,185,snap=.006)
            turn(needle,.92,90,187)
        m=Mesh()
        m.ball((39,-11,0),1,'nickel',24,14,(21,21,25))
        for z in (5,9,13,17,21):
            m.ring((39,-11,z),21*sqrt(1-(z/25)**2),.44,.64,'steel',48)
        m.finish('Annex • the egg')
def build():
    from windows import engrave
    engrave()
    atelier(128,world=.50,key=129,rim=107,fill=48,exposure=-.50,mist=(.82,2.63,.335),tint='899BA4',aim=(.15,.02,.21))
    with group('00  /  Photography'):
        area('Façade bounce',(.69,-.41,.55),(0,0,.14),.77,18.1,'D9EDFF',.36)
    court=affinity.rotate(box(-53,-78,171,78),10.47,(0,0))
    void=union_all([court,Point(474,232).buffer(51)])
    def height(x,y,h,i):
        if hypot(x-203,y)<230 and x>112:return min(h,86)
        if x>0 and y<-60:return min(h,80 if x>298 else 90)
        return min(h,149)
    def lift(x,y,h,i):
        if h<28 or hypot(x,y)>710:return None
        first=28+(abs(i)%9)*7
        return (first,first+83,38+18*(abs(i)%5))
    town(exclude=(89877471,89878322,145495557),void=void,clear=void,cutparks=void,height_filter=height,lift=lift,high_count=135,mid_count=530,density=.63)
    with group(parent=empty('Civic axis',(0,0,0),ANG)):
        substructure()
        sill()
    cocoon()
    cam('06   /   Paired elevators',[
        (1,world((87,-1,87)),world((72,0,13.4)),49,24,1,0),
        (33,world((133,-9,163)),world((70,0,14)),56,13,1,0),
        (69,world((245,-42,181)),world((27,0,47)),50,10,1,-2),
        (101,world((262,-55,183)),world((4,0,118)),48,8.8,1,-1),
        (135,world((293,-169,233)),world((0,0,172)),48,7.3,1,0),
        (169,world((373,-399,333)),world((17,0,175)),48,5.1,1,2),
        (203,world((491,-716,418)),world((214,14,140)),40,4.4,1,1),
        (240,world((564,-828,572)),world((167,31,133)),42,3.9,1,0)])
