"""A small interval of still water at the stone bridge."""
from architecture import *
from joinery import roof,pine
from photography import atelier,area
A=radians(66.91)
def axis(x,y,z):
    u,v=rotate(x,y,A)
    return (u,v,z)
def lamp(m,x,y,z,s):
    for l,r,h,mat in ((0,.37,.45,'bronze'),(.45,.3,.39,'gold'),(.84,.134,1.73,'black'),(2.49,.22,.28,'brass')):
        m.cyl((x,y,z+(l+h*.5)*s),r*s,h*s,mat,12)
    for j in (-1,0,1):
        u=x+j*.53*s
        h=z+s*(2.83 if j else 3.28)
        m.rod((x,y,z+2.27*s),(u,y,h-.11*s),.064*s,'bronze',8)
        m.cyl((u,y,h),.22*s,.21*s,'black',8)
        m.cyl((u,y,h+.371*s),.208*s,.53*s,'light',8,.265*s)
        for i in range(4):
            a=pi/4+i*pi/2
            m.rod(pt(.21*s,a,h+.09*s,u,y),pt(.271*s,a,h+.65*s,u,y),.024*s,'black',5)
        m.cyl((u,y,h+.706*s),.35*s,.212*s,'brass',8,.122*s)
        m.ball((u,y,h+.872*s),.081*s,'pin',8,5)
def span(j):
    m=Mesh()
    x=j*10.59
    r=8.81
    spring=-3.98
    rise=7.64
    ztop=5.22
    def v(t,add=0):
        return (x-(r+add)*cos(t),spring+(rise+add)*sin(t))
    curve=[v(pi*k/40) for k in range(41)]
    outline=[(x-r-1.65,spring),(x-r,spring),*curve[1:],(x+r+1.65,spring),(x+r+1.65,ztop),(x-r-1.65,ztop)]
    # Construct in XY using height as local Y. Rotate upright around X.
    m.poly([outline],-5.04,5.04,'basalt','stone')
    for side in (-1,1):
        for k in range(23):
            phi=k*pi/23+.0018
            psi=(k+1)*pi/23-.0018
            rad=1.12 if k!=11 else 1.44
            face=[v(phi),v(phi,rad),v(psi,rad),v(psi)]
            m.poly([face],5.01*side,5.29*side,'basalt','stone' if k%4!=1 else 'd')
            for l0,l1,mat in ((rad-.071,rad+.081,'brass'),(0,.16,'bronze')):
                m.poly([[v(phi,l0),v(phi,l1),v(psi,l1),v(psi,l0)]],5.291*side,5.36*side,mat)
        for k in range(7):
            ht=spring+1.21*k
            outside=(r+1.25)*sqrt(max(0,1-((ht-spring)/(rise+1.25))**2))
            if outside<r+1.28:
                for d in (-1,1):
                    start=x+d*outside
                    end=x+d*(r+1.48)
                    m.beam((start,ht,side*5.058),(end,ht,side*5.058),.045,.045,'bronze')
    m.finish('Cut voussoirs',rot=(pi/2,0,0),bevel=.027,segments=1)
    m=Mesh()
    m.box((x,0,5.41),(21.22,10.91,.64),'stone')
    m.box((x,0,5.84),(21.22,11.21,.41),'ivory')
    m.box((x,0,6.073),(21.22,9.41,.107),'basalt')
    for d in (-1,1):
        m.box((x,5.46*d,6.09),(21.22,.37,.18),'bronze')
        for k in range(19):
            u=x+(k-9)*1.08
            m.cyl((u,5.14*d,6.68),.16,1.66,'stone',10)
            m.cyl((u,5.14*d,6.77),.233,.75,'stone',10,.138)
            m.cyl((u,5.14*d,6.45),.223,.18,'brass',10)
        for h,w,mat in ((6.22,.52,'stone'),(7.39,.53,'stone'),(7.57,.64,'bronze')):
            m.box((x,5.1*d,h),(21.26,w,.21),mat)
        for u in (x-5.86,x+5.86):
            m.box((u,d*5.16,6.82),(.92,.92,1.58),'stone')
            m.cyl((u,d*5.16,7.68),.48,.39,'gold',12)
    m.finish('Carved balustrade',bevel=.049,segments=1)
    with group(parent=empty('Bridge legend',(x,-5.79,5.76),(pi*.5,0,0))):
        m=Mesh()
        m.box((0,0,0),(15.82,1.46,.25),'black')
        for d in (-1,1):
            m.box((0,d*.728,0),(15.98,.08,.31),'gold')
            screw(m,(d*7.18,0,.12),.178,'gold',.45)
        m.finish('Engraved frieze',bevel=.016)
        legend('IMPERIAL' if j<0 else 'PALACE',(0,0,.131),10.46 if j<0 else 8.71,'ivory',spacing=1.42)
def stone_bridge():
    with group('20  /  Seimon Ishibashi',empty('Stone bridge',(0,0,0),A)):
        m=Mesh()
        for x in (-21.18,0,21.18):
            m.box((x,0,.16),(3.32,11.55,11.47),'basalt')
            for i in range(9):
                m.box((x,0,-4.3+i*1.22),(3.37,11.76,1.164),'stone' if i%3 else 'd')
            m.box((x,0,5.55),(4.19,12.9,.69),'ivory')
            m.box((x,0,6.02),(4.32,13.22,.34),'brass')
            for y in (-5.6,5.6):
                m.box((x,y,6.83),(1.71,1.44,1.57),'stone')
                m.box((x,y,7.66),(1.91,1.62,.22),'gold')
                lamp(m,x,y,7.74,1.12)
        m.finish('Piers and six bronze lanterns',bevel=.044,segments=1)
        with group(parent=empty('Mon on the central pier',(0,-5.99,2.76),(pi/2,0,0))):
            m=Mesh()
            m.cyl((0,0,0),1.7,.37,'bronze',72)
            m.ring((0,0,.19),1.51,.174,.193,'gold',80,edge=.035)
            m.cyl((0,0,.21),1.45,.13,'black',64)
            mon(m,(0,0,.31),1.27)
            emblem=m.finish('The garden seal')
            turn(emblem,.42,1,67)
        for index,d in enumerate((-1,1)):
            with group(parent=empty('Arch carrier')) as arch:
                span(d)
                stroke(arch,12.77,4+index*8,67+index*8,snap=.005)
        for side in (-1,1):
            legend('皇居',(21.18*side,-5.93,2.68),2.94,'gold',(pi*.5,0,0),spacing=1.02)
def battlement(m,a,b,base,height,width,depth=1.4):
    length=math.dist(a,b)
    theta=atan2(b[1]-a[1],b[0]-a[0])
    u,v=-sin(theta),cos(theta)
    rows=max(5,int((height-base)/width*2))
    rng=random.Random(round(length*10))
    size=(height-base)/rows
    for j in range(rows):
        cnt=max(2,round(length/width))
        cuts=[0]+[(i+(.45 if j%2 else -.12)+rng.uniform(-.21,.17))/cnt for i in range(1,cnt)]+[1]
        for p,q in zip(cuts,cuts[1:]):
            t=blend(a,b,(p+q)/2)
            offset=j/rows*depth*1.08
            m.box((t[0]+u*offset,t[1]+v*offset,base+size*(j+.5)),((q-p)*length-.06,depth+rng.uniform(-.05,.08),size-.061),rng.choice(['basalt','basalt','basalt','basalt','b','b','e']),theta)
    mid=blend(a,b,.5)
    m.box((mid[0]+u*depth,mid[1]+v*depth,height),(length+.2,depth*1.2,.36),'stone',theta)
def garden_walls():
    m=Mesh()
    for a,b in [((-218,46),(-118,43)),((-118,43),(-57,34)),((-57,34),(-38,56)),((-38,56),(-6,145))]:
        battlement(m,a,b,-5.5,11.5,3.7,3.65)
    for a,b in [(axis(-22.9,-35,0)[:2],axis(-22.9,105,0)[:2]),((-105,19),(-211,22))]:
        battlement(m,a,b,-5.5,3.94,2.66,2.72)
    for a,b in [(axis(23.4,12,0)[:2],axis(23.4,-70,0)[:2]),((74,-8),(45,-86)),((42,135),(2,25))]:
        battlement(m,a,b,-5.3,2.4,2.48,1.97)
    m.finish('Hand-set stones and stepped parapet',bevel=.042,segments=1)
    m=Mesh()
    m.poly([[(-219,49),(-118,46),(-57,37),(-32,68),(-8,143),(-202,130)]],-1,11.35,'basalt','moss')
    m.poly([[(-207,15),(-104,12),(26,-38),(-5,-94),(-179,-110)]],-2,3.7,'bronze','moss')
    m.poly([[(4,27),(91,-12),(162,66),(85,177),(33,124)]],-2,2.37,'bronze','moss')
    m.finish('Gardens on the ramparts')
    with group(parent=empty('Inner iron bridge',(-99,28,0),radians(81))) as bridge:
        m=Mesh()
        m.box((0,0,8.2),(35,8.52,1.32),'steel')
        for side in (-1,1):
            m.box((0,side*4.1,10.2),(35,.38,.34),'gold')
            for k in range(32):
                x=k*1.1-17
                def arch(t):return (t,side*4.24,6-.026*t*t)
                m.beam(arch(x),arch(x+1.1),.48,.56,'brass')
                m.beam(arch(x),(x,side*4.24,10.2),.18,.17,'black')
        m.finish('Nijūbashi  /  ironwork')
        stroke(bridge,9,28,86,snap=.004)
def yagura():
    with group('22  /  Fushimi-yagura',empty('Fushimi watchtower',(-165,70,11.1),.02)):
        m=Mesh()
        w,d=26,24
        for i in range(6):
            m.box((0,0,.76+i*1.35),(w-i*.96,d-i*.9,1.32),'basalt' if i%2==0 else 'b')
        m.box((0,0,8.27),(21.9,20.8,.85),'stone')
        m.finish('Stone tower base',bevel=.16)
        with group(parent=empty('Watchtower')) as tower:
            for j,(z,w,d,h) in enumerate([(8.64,20,18,7),(17.15,14.8,12.59,6.21)]):
                m=Mesh()
                m.box((0,0,z+h*.5),(w,d,h),'ivory')
                for q in range(4):
                    a=q*pi/2
                    along,across=(w,d) if q%2==0 else (d,w)
                    m.box(pt(across*.5,a-pi/2,z+.51),(along,.52,.92),'steel',a)
                    for k in range(5 if not j else 3):
                        x,y=rotate((k-(1 if j else 2))*2.97,-across*.5-.09,a)
                        m.box((x,y,z+h*.58),(1.49,.35,2.52),'black',a)
                        for s in (-1,0,1):
                            x1,y1=rotate(.41*s,-.25,a)
                            m.box((x+x1,y+y1,z+h*.58),(.14,.19,2.53),'bronze',a)
                m.finish('White plaster and grille',bevel=.073)
                roof('Yagura roof',(0,0,z+h),w+6,d+4,4.13 if not j else 5.61,frame='ebony',ridge='jade',gables=j==1)
            stroke(tower,17.6,39,115,snap=.004)
        m=Mesh()
        m.box((26,-2,4.7),(32,7,9.3),'ivory')
        for j in range(17):m.box((11+j*1.9,-5.58,5.33),(.45,.47,1.4),'black')
        m.finish('Perimeter gallery',bevel=.09)
        roof('Gallery roof',(26,-2,9.5),35,10,3,frame='ebony',quality=0)
    with group('23  /  Main gate',empty('Seimon',(-14.24,-33.12,3.63),radians(-22))):
        m=Mesh()
        for s in (-1,1):
            m.box((s*8.66,0,3.88),(9.2,9.26,7.72),'ebony')
            for j in range(7):
                m.box((s*(4.6+j*1.34),-4.64,4),(.31,.34,7.52),'wood')
            m.box((s*4.29,0,3.86),(.88,10.2,7.84),'brass')
        m.box((0,0,9.64),(27.21,9.58,4.19),'ivory')
        for j in range(11):
            m.box(((j-5)*2.26,-4.84,9.64),(1.59,.22,2.2),'black')
            m.box(((j-5)*2.26,4.84,9.64),(1.59,.22,2.2),'black')
        m.finish('Seimon • timber doors',bevel=.079)
        roof('Gate roof',(0,0,11.83),32,14,5.1,tiles='slate',frame='ebony',ridge='jade')
def garden():
    rng=random.Random(469)
    m=Mesh()
    for j in range(380):
        x,y=rng.uniform(-225,46),rng.uniform(-96,166)
        if -185<x<-115 and 52<y<89:continue
        if -37<x<13 and -52<y<-8:continue
        if x<-47 and max(50,52+(x+60)*.04)<y<122:z=11.32
        elif -183<x<-34 and -83<y<-x*.385-32 and y<0:z=3.58
        elif 27<x<65 and 30<y<91:z=2.35
        else:continue
        pine(m,(x,y,z-.21),rng.uniform(4.3,13.2),j,close=hypot(x,y)<113,autumn=j%21==0)
    for j in range(34):
        xx,yy=axis(-26-rng.uniform(1,12) if j%2 else 26+rng.uniform(0,15),rng.uniform(-42,85) if j%2 else rng.uniform(-48,-4),0)[:2]
        if -35<xx<8 and -42<yy<-20:continue
        pine(m,(xx,yy,1.93 if j%2==0 else 3.32),rng.uniform(4.8,9.3),j+700,close=True)
    for j in range(48):
        x,y=rng.uniform(-200,-61),rng.uniform(72,114)
        if -179<x<-123 and y<94:continue
        pine(m,(x,y,11.13),rng.uniform(8.2,19.3),970+j,False,j%15==0)
    m.finish('Garden • cloud-pruned pines')
def build():
    atelier(-59,world=.42,key=112,fill=46,rim=79,exposure=-.31,mist=(.45,1.73,.46),tint='ABC5C8',aim=(-.22,.11,.07))
    D.materials['water'].node_tree.nodes.get('Bump').inputs['Strength'].default_value=.034
    D.materials['water'].node_tree.nodes.get('Principled BSDF').inputs['Coat Weight'].default_value=.82
    bs=D.materials['water'].node_tree.nodes.get('Principled BSDF')
    bs.inputs['Coat Roughness'].default_value=.024
    bs.inputs['Metallic'].default_value=.54
    bs.inputs['Roughness'].default_value=.056
    bs.id_data.links.remove(bs.inputs['Roughness'].links[0])
    center=Point(-58,9).buffer(265)
    read_map()
    from shapely import affinity
    D.water=union_all([D.water,affinity.rotate(box(-20.21,-29,20.23,25),66.91,(0,0))])
    D.dry=box(-D.r,-D.r,D.r,D.r).difference(D.water)
    surface(cutparks=center)
    roads(skip=(43933154,43933152))
    metropolis((184212776,145402321,778054045,1211910321),clear=center,density=.71,high_count=16,mid_count=82)
    with group('19  /  Imperial gardens'):
        garden_walls()
        garden()
    stone_bridge()
    yagura()
    cam('08  /  Still water',[
        (1,axis(-.4,-23.8,5.9),axis(0,-6,2.8),50,27.4,1,0),
        (28,axis(2.08,-49.4,12),axis(.2,-4.5,3.8),53,18.6,1,.3),
        (65,axis(12.47,-92.4,18.8),axis(-.62,0,4.91),46,10.6,1,0),
        (110,axis(14.3,-107.1,18.3),axis(-2.1,1.3,5.92),46,13.3,1.23,0),
        (151,axis(1.61,-102.4,14.4),axis(-2.22,0,4.53),46,11,1.04,0),
        (184,axis(-9.6,-81.7,10.53),axis(-5.82,0,2.55),46,12,.983,0),
        (204,axis(-12.1,-46.7,4.72),axis(-10.61,-4.4,2.31),45,15.2,1,0),
        (216,axis(-10.74,-16.06,.31),axis(-10.6,-5.1,1.72),41,29,1,0)])
