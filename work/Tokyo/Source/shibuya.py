"""Five crossing paths rise on their own carriers at Hachikō Square."""
from architecture import *
from signs import *
from photography import atelier,area
from shapely import affinity
# The five OSM footways, ordered clockwise. Last path is the long diagonal.
ZEBRA=[(355248078,6.45),(355248080,6.4),(355248081,6.6),(1157451161,7.8),(754454449,8.12)]
def crossings():
    rows=[]
    for ref,width in ZEBRA:
        path=next(points for i,w,b,points in D.map['road'] if i==ref)
        if ref==355248078:path=[(x+1.45,y-.36) for x,y in path]
        rows.append((path,width))
    return rows
def plaza():
    with group('20  /  The five paths'):
        m=Mesh()
        m.cyl((0,0,-6.45),40.1,1.6,'black',144)
        m.ring((0,0,-3.38),39.75,1.85,7.4,'bronze',148,edge=.35)
        m.ring((0,0,.41),39.54,1.5,.56,'brass',150,edge=.14)
        chapter(m,(0,0,.732),40.1,240,.95,'black',10)
        for j in range(36):
            a=tau*j/36
            screw(m,pt(40.65,a,.1),.29,'gold',a)
        m.finish('Circular steel well • minutes')
        wheel('Scramble drive',(0,0,-3.34),36.98,100,drive=lambda f:-.54*ease((f+1)/109),h=2.8,arms=10,boss=False)
        m=Mesh()
        m.cyl((0,0,-1.31),34.81,1.76,'black',128)
        m.ring((0,0,-.347),32.7,2.6,.18,'brass',124)
        for j in range(24):
            a=tau*j/24
            polarbox(m,0,0,-.35,19,a,29,.69,.22,'copper')
        mon(m,(0,0,-.30),4.31)
        for r in (6,19,21.4,28,29.1):
            m.ring((0,0,-.253),r,.23,.197,'gold',104)
        chapter(m,(0,0,-.17),27.82,120,5.62,'brass')
        for j in range(24):
            a=tau*(j+.5)/24
            screw(m,pt(31.46,a,-.25),.53,'gold',a)
        coupling=m.finish('Rotating coupling')
        turn(coupling,-.42,-8,73)
        region=Point(0,0).buffer(35.57,quad_segs=42)
        roads=union_all([Polygon([(-31,12),(-19,17),(-3,22),(13,18),(19,5),(16,-11),(9,-14),(0,-18),(-21,-14),(-33,-4)]),
                         LineString([(-40,6),(0,0),(45,-4.6)]).buffer(8.32),LineString([(0,0),(12,45)]).buffer(7.6),
                         LineString([(0,0),(-10,-42)]).buffer(9.1)])
        tracks=[]
        for j,(pts,width) in enumerate(crossings()):
            a,b=pts[0],pts[-1]
            length=math.dist(a,b)
            ang=atan2(b[1]-a[1],b[0]-a[0])
            track=LineString([a,b]).buffer(width/2+.11,cap_style='flat')
            tracks.append(track)
            m=Mesh()
            span=length-.14
            m.box((0,0,0),(span,width+.14,1.84),'bronze')
            m.box((0,0,.859),(span-.094,width,.165),'road')
            for side in (-1,1):
                m.box((0,side*width*.488,.957),(span,.096,.092),'brass')
                m.box((side*length*.41,0,-1.15),(.65,width*.9,1.61),'steel')
            m.finish('Crosswalk cassette %02d'%(j+1),bevel=.035)
            carrier=bpy.context.scene.objects.get('Crosswalk cassette %02d'%(j+1))
            carrier.location=(*blend(a,b,.5),.86)
            carrier.rotation_euler[2]=ang
            stroke(carrier,4.02,24+j*6,61+j*7,snap=.011)
            with group(parent=carrier):
                count=round(length/1.23)
                for k in range(count):
                    u=(k+.5)/count
                    m=Mesh()
                    m.box((0,0,0),(.635,width-.56,.206),'ivory')
                    m.box((0,0,-.17),(.54,width-.58,.18),'brass')
                    obj=m.finish('Porcelain key',((u-.5)*span,0,1.022),bevel=.034,segments=1)
                    start=52+j*7+u*15
                    stroke(obj,.51,start,start+11,snap=.042)
        # Seams between sectors remain visible after the drive has stopped.
        slots=union_all(tracks)
        for j in range(8):
            a=j*pi/4+.15
            sector=Polygon([(0,0),pt(56,a)[:2],pt(56,a+pi/4)[:2]])
            tile=region.intersection(sector).difference(slots).buffer(-.064)
            m=Mesh()
            plate(m,tile,-.82,1.58,'bronze','brass')
            plate(m,tile.buffer(-.137).intersection(roads),1.55,1.797,'steel','road')
            plate(m,tile.buffer(-.137).difference(roads),1.55,1.845,'bronze','basalt')
            for d in range(6):
                alpha=a+.091+d*.118
                if tile.contains(Point(*pt(34.52,alpha)[:2])):
                    screw(m,pt(34.52,alpha,1.847),.21,'gold',alpha,False)
            obj=m.finish('Overlapping street plate %02d'%(j+1))
            stroke(obj,3.97,j*2,32+j*4,snap=.008)
        # Pavement markings and stepped kerbs at the four approaches.
        m=Mesh()
        for a in (-.091,1.31,-1.81):
            for side in (-1,1):
                for k in range(3):
                    x,y=rotate(25.8+k*3.63,side*3.78,a)
                    m.box((x,y,1.869),(2.37,.135,.053),'ivory',a)
            x,y=rotate(24.32,0,a)
            if a>2:x,y=rotate(33.1,0,a)
            m.box((x,y,1.858),(.366,8.41,.06),'ivory',a)
        mark=m.finish('Traffic inlay')
        stroke(mark,3.15,63,83,snap=.001)
        for j,(x,y,a) in enumerate([(-19.6,15.27,-.46),(14.6,15.67,-2.02),(14,-17,2.43),(-28.7,-8.46,.5)]):
            m=Mesh()
            m.cyl((0,0,4.15),.15,7.35,'steel',10)
            m.cyl((0,0,2.4),.38,1.6,'brass',14)
            m.rod((0,0,7.65),(3.9,0,7.65),.117,'steel',8)
            m.box((3.27,0,7.11),(2.41,.46,.86),'black')
            for k,c in enumerate(('jade','bronze','ruby')):
                m.rod((2.55+k*.72,-.29,7.11),(2.55+k*.72,-.45,7.11),.25,c,14)
            m.ball((0,0,7.86),.24,'gold')
            post=m.finish('Signal', (x,y,0),a,bevel=.035,segments=1)
            stroke(post,7.96,55+j*4,98+j*3)
def pedestrians():
    """Turned wood figures travel in two lanes like the automata in a music box."""
    rng=random.Random(1338)
    with group('21  /  Clockwork pedestrians'):
        prototypes={}
        for j,(pts,width) in enumerate(crossings()):
            a,b=pts[0],pts[-1]
            length=math.dist(a,b)
            angle=atan2(b[1]-a[1],b[0]-a[0])
            for side in (-1,1):
                with group(parent=empty('Pedestrian track',(*blend(a,b,.5),1.993),angle)):
                    for k in range(18 if j<4 else 32):
                        color=rng.choice(['steel','ebony','black','red','brass','jade','ivory','ink','copper'])
                        if color not in prototypes:
                            m=Mesh()
                            m.cyl((0,0,.011),.29,.076,'bronze',10)
                            m.cyl((0,0,.436),.123,.78,'ebony',8)
                            m.cyl((0,0,.932),.325,.84,color,10,.21)
                            m.cyl((0,0,1.316),.23,.096,'gold',12)
                            m.ball((0,0,1.571),.24,rng.choice(['brass','wood','ebony']),10,6)
                            prototypes[color]=m.finish('Traveller • '+color)
                            o=prototypes[color]
                        else:o=instance(prototypes[color],(0,0,0))
                        height=rng.uniform(.78,1.13)
                        o.scale=(height,)*3
                        x=side*(length*.5+1.26*(k//4)+rng.uniform(.1,.68))
                        y=side*(.43+(k%4)*width*.109)+rng.uniform(-.128,.128)
                        o.location=(x,y,1.93)
                        f=91+2.7*j+rng.uniform(0,9)
                        stroke(o,7.8,f-20,f-8,snap=.01)
                        motion(o,'location',[(f,x),(f+52,x-side*length*.56),(f+108,-x)],0)
def street_detail():
    with group('25  /  Waiting traffic'):
        for j,(a,r,b,color) in enumerate([(-.091,28,-1.77,'red'),(-.091,32.65,-1.77,'black'),(-.091,29.1,-5.44,'ivory'),
                    (1.31,28.1,-2.09,'jade'),(1.31,33.08,-2.09,'black'),(1.31,30,-5.38,'brass'),
                    (-1.81,28,-1.92,'black'),(-1.81,32.83,-1.96,'ivory'),(-1.81,29,-5.51,'copper')]):
            m=Mesh()
            m.box((0,0,.61),(4.28,1.91,.8),color)
            m.box((-.12,0,1.17),(2.56,1.69,.65),'glass')
            m.box((-.14,0,1.53),(2.21,1.74,.14),color)
            if j%3:m.box((-.13,0,1.71),(.51,.69,.25),'light')
            for s in (-1,1):
                m.box((2.13,.62*s,.71),(.116,.42,.23),'light')
                m.box((-2.13,.61*s,.71),(.11,.49,.188),'ruby')
                m.rod((1.33*s,-1.01,.37),(1.33*s,1.01,.37),.37,'black',12)
                m.box((.14,.876*s,1.19),(.12,.12,.81),'gold')
                m.box((0,.962*s,.68),(3.75,.034,.12),'brass')
            u,v=rotate(r,b,a)
            o=m.finish('Taxi • stop line', (u,v,1.84),a+pi,bevel=.041,segments=1)
            stroke(o,5.33,63+j*2,99+j*2,snap=.013)
        # Curved brass island rails, lights and sockets flank the crowd.
        for j,(x,y,a) in enumerate([(-24.6,18.4,.06),(-20.66,-23.9,-.26),(21.19,8.17,1.29),(23.14,-14,1.39),(11.15,-25.67,-.31),(-6.74,25.2,-.26)]):
            m=Mesh()
            for s in range(7):m.cyl(((s-3)*1.05,0,.58),.073,1.21,'steel',8)
            for z in (.49,1.09):m.rod((-3.35,0,z),(3.35,0,z),.083,'gold',8)
            m.cyl((0,0,2.24),.107,4.54,'steel',10)
            m.cyl((0,0,4.53),.21,.24,'brass',10)
            m.ball((0,0,4.95),.361,'light',12,6)
            o=m.finish('Avenue fixture',(x,y,1.82),a)
            stroke(o,7.4,54+2*j,96+2*j)
def qfront():
    with group('23  /  Q-Front',empty('Q-Front',(-16.94,33.7,0),radians(11))) as q:
        m=Mesh()
        m.box((0,10.47,21.3),(28,20.4,42.6),'steel')
        for i in range(10):
            m.box((0,10.1,1.7+i*4.44),(28.42,21.9,3.56),'glass')
            m.box((0,10,3.67+i*4.44),(28.74,22,.38),'nickel')
        for i in range(17):
            m.box(((i-8)*1.72,-1.013,21.41),(.122,.55,42.91),'brass')
        for s in (-1,1):
            m.box((14*s,-.93,22),(.74,1.83,44),'gold')
            for i in range(12):m.box((14.4*s,1+i*1.64,22),(.33,.22,44),'steel')
        m.box((0,10,44.72),(29.04,22.53,1.93),'bronze')
        m.box((0,10,45.87),(28.74,22,.46),'gold')
        m.box((0,12,46.9),(15.84,10.3,2.28),'black')
        for j in range(3):
            m.cyl((j*4.49-4.49,12,48.1),1.95,1.02,'nickel',24)
            m.cyl((j*4.49-4.49,12,48.69),1.64,.24,'steel',24)
        m.finish('Copper curtain wall',bevel=.06,segments=1)
        rising_sun((0,-1.4,29.72),26.4,19.2)
        kanban((0,-2.2,15.71),26.7,5.66,'SHIBUYA','black','gold',vertical=False)
        kanban((-9.48,-1.76,6.73),4.21,11.39,'渋谷','red')
        kanban((0,-1.78,41.66),25.8,3.11,'Q - FRONT','jade','ivory',vertical=False)
        # Gold shutters peel away from the enamel picture.
        for j in range(15):
            x=(j-7)*1.75
            m=Mesh()
            m.box((0,0,0),(1.69,.31,18.82),'brass')
            m.box((0,-.166,0),(.11,.083,18.25),'black')
            obj=m.finish('Picture shutter', (x,-2.44,29.72),bevel=.022,segments=1)
            motion(obj,'location',[(153+abs(j-7),29.72),(186+abs(j-7),10.66)],2)
            # Each shutter slides into a dark pocket behind the glass before the picture comes forward.
            motion(obj,'location',[(165,-2.44),(187+abs(j-7),1.28)],1)
        stroke(q,51,53,130,snap=.007)
def magnet():
    with group('24  /  Magnet corner',empty('The round corner',(27.47,22.67,0),-.19)) as root:
        m=Mesh()
        m.box((3.27,19.5,16.7),(18,40,33.4),'stone')
        m.cyl((0,0,16.76),9.7,33.52,'steel',72)
        for j in range(8):
            m.cyl((0,0,1.92+j*4.18),9.85,3.23,'glass',72)
            m.ring((0,0,3.73+j*4.18),9.92,.78,.43,'ivory',80)
            m.box((3.3,20.1,j*4.18+1.6),(18.36,39.6,2.94),'glass')
        for k in range(16):
            a=k*tau/16
            m.cyl(pt(9.91,a,16.82),.116,33.7,'brass',8)
        m.cyl((0,0,33.81),10.24,.72,'gold',88)
        m.ring((0,0,35.08),9.3,.87,2.11,'steel',80)
        m.finish('Curved façade',bevel=.047,segments=1)
        kanban((-6.84,-8.16,23.5),12.73,15.4,'東京','ivory','red',-.67,False)
        kanban((-9.88,4.26,17),4.6,28.69,'音楽堂','lacquer','ivory',-pi/2)
        stroke(root,39,41,113,snap=.012)
def build():
    atelier(33,key=113,rim=91,fill=64,world=.44,exposure=-.49,mist=(.92,2.0,.29),tint='899CA0',aim=(0,0,.164))
    with group('00  /  Photography'):
        area('Bounced light  /  picture',(-.462,-.166,.54),(-.14,.25,.217),.355,8.4,'FFE8CD',.47)
    center=Point(0,0).buffer(38.6)
    def nearby(x,y,h,i):
        if y<2 and -48<x<54:return min(13,h)
        if -49<x<22 and 13<y<56:return min(7,h)
        return min(h,68)
    def shift(x,y,h,i):
        if hypot(x,y)>135 or h<7:return None
        first=13+(abs(i)%7)*5
        return first,first+65,14+(abs(i)%4)*4
    town((136691386,116806281),center,center,center,height_filter=nearby,lift=shift,density=.9,high_count=91,mid_count=214)
    plaza()
    pedestrians()
    street_detail()
    qfront()
    magnet()
    with group('22  /  Street displays'):
        for j,(x,y,ang,label,base,height) in enumerate([(-40,22,-.3,'時計','lacquer',21),(-36,26,.26,'渋谷駅','jade',16),(-42,30,.6,'珈琲','black',27),(41,12,-.3,'音響','red',19),(-47,-8,-.4,'百貨店','black',29)]):
            m=Mesh()
            m.box((0,3,height/2),(6.5,5.66,height),'steel')
            k=m.finish('Display column',(x,y,0),ang,bevel=.14)
            with group(parent=k):kanban((0,0,height*.52),6.23,height*.96,label,base)
            stroke(k,height,30+j*6,93+j*5)
    cam('05  /  Five directions',[
        (1,(134,-106,176),(-5,3,2),48,3.4,1,-2),
        (42,(80,-51,172),(-2,-1,-.5),53,3.5,1,0),
        (94,(27,-34,155),(-4,-1,1),50,4.2,1,2),
        (128,(17,-46,121),(-5,0,1.81),47,5.5,1,1),
        (164,(8,-69,66),(-5,4,5.7),43,6.8,1,0),
        (196,(1,-64,34),(-9,17,19.7),44,6.4,1.08,0),
        (218,(-2,-43,29),(-15.9,29,24.15),49,6.8,1.04,0),
        (240,(-11.33,10.2,31.78),(-12.82,32.52,31.63),59,8.2,1,0)])
