"""Electric Town / a concertina of display cabinets and a brass commuter line."""
from architecture import *
from transport import train
from signs import kanban
from photography import atelier,area
from finishes import material
THETA=-.099
def boulevard():
    with group('20  /  Chūō-dōri'):
        m=Mesh()
        m.box((0,0,.105),(28.2,202,.38),'black')
        m.box((0,0,.355),(22.54,200,.27),'road')
        for side in (-1,1):
            m.box((12.34*side,0,.61),(3.15,198,.71),'steel')
            for x in (10.94,13.59):
                m.box((x*side,0,.925),(.15,196,.19),'brass')
            for x in (.36,9.35):
                m.box((x*side,0,.511),(.15,197,.05),'brass' if x<4 else 'ivory')
            for j in range(36):
                for x in (3.57,6.82):m.box((x*side,5.5*j-93,.524),(.125,2.67,.049),'ivory')
        for y in (-39,-6,9,48):
            for k in range(19):
                m.box((1.06*(k-9),y,.557),(.57,4.32,.09),'ivory')
            for side in (-1,1):
                m.box((side*5,y+side*3.12,.553),(8.84,.41,.091),'ivory')
        m.finish('Avenue  /  inlaid ivory lanes')
        m=Mesh()
        for side in (-1,1):
            for j in range(13):
                y=-82+j*14.12
                x=11.27*side
                m.cyl((x,y,3.75),.103,6.54,'steel',9)
                m.cyl((x,y,1.57),.253,1.46,'brass',12)
                m.rod((x,y,6.96),(x-1.69*side,y,7.36),.089,'copper',8)
                m.box((x-1.61*side,y,7.32),(.86,.42,.189),'light')
                for l in range(5):m.cyl((x,y+1.79*l,1.36),.066,.94,'brass',6)
                m.rod((x,y,1.8),(x,y+7.14,1.8),.073,'steel',7)
        m.finish('Brass bollards and reading lights')
def gantry():
    with group('22  /  Sōbu railway',empty('Overpass • heading',(.96,35.6,0),THETA)):
        m=Mesh()
        for d in (-1,1):
            for j in range(6):
                x=(14.12+20*j)*d
                m.box((x,0,5.1),(2.27,9.6,10.2),'basalt')
                m.box((x,0,8.11),(3.49,10.26,2.13),'brass')
                m.box((x,0,2.43),(2.91,10,4.73),'steel')
                for s in (-1,1):m.cyl((x,4.68*s,5.4),.55,9.63,'jade',8)
        m.box((0,0,10.55),(275,10.24,1.11),'black')
        for s in (-1,1):
            # The inside edges trace a low cambered girder, with plated rivets.
            for i in range(20):
                x=i*1.4-14
                def v(t):return (t,s*4.91,9.8-2.68*(t/14)**4)
                p,q=v(x),v(x+1.4)
                m.panel([p,q,(x+1.4,p[1],10.84),(x,p[1],10.84)],'jade')
                m.beam(p,q,.66,.53,'steel')
                m.beam(p,(p[0],p[1],10.84),.29,.28,'brass')
                m.ball((x,s*5.16,p[2]),.14,'gold',8,5)
            m.box((0,5.21*s,10.93),(275,.61,1.04),'jade')
            m.box((0,5.55*s,10.59),(274,.17,.17),'brass')
            m.box((0,5.29*s,12.22),(275,.17,.18),'gold')
            for i in range(-53,54):m.box((2.5*i,s*5.27,11.77),(.071,.16,1.41),'steel')
            for j in range(2):m.box((0,(1.62+j*1.59)*s,11.41),(274,.23,.38),'nickel')
        for j in range(-66,67):
            m.box((j*.47,0,9.88),(.18,9.61,.52),'steel' if j%3 else 'brass')
        for j in (-55,-29,-12.11,12.11,29,55):
            for s in (-1,1):
                m.box((j,s*4.64,14.41),(.2,.2,7.5),'steel')
                m.beam((j,s*4.64,16),(j,s*2.67,17.89),.14,.14,'brass')
                m.cyl((j,s*4.6,18.46),.18,.62,'ivory',8)
            m.box((j,0,17.93),(.32,9.86,.2),'nickel')
        for y in (-2.5,2.5):
            for j in [-55,-29,-12.11,12.11,29]:
                b={-55:-29,-29:-12.11,-12.11:12.11,12.11:29,29:55}[j]
                m.rod((j,y,17.75),((j+b)/2,y,17.05),.052,'ebony',6)
                m.rod(((j+b)/2,y,17.05),(b,y,17.75),.052,'ebony',6)
        m.finish('Enamel-green bridge and catenary',bevel=.027,segments=1)
        kanban((0,-5.84,10.49),16.46,2.57,'AKIHABARA','black','ivory',vertical=False)
        kanban((0,5.84,10.49),15,2.55,'秋葉原駅','jade','ivory',pi,False)
        train('Eastbound  /  gold band',(0,-2.26,11.55),0,17.6,5,268,-44,166,w=3.54,h=4.9,accent='sunrail',trim='nickel',high=True)
        train('Local  /  westbound',(55,2.25,11.56),pi,16.7,6,235,1,309,w=3.43,h=4.71,accent='sunrail',trim='steel',high=True)
def shutter_bays(m,w,z0,z1,n,base,accent):
    m.box((0,w*.63,(z0+z1)*.5),(w,w*1.21,z1-z0),base)
    for j in range(n):
        z=mix(z0,z1,(j+.5)/n)
        height=(z1-z0)/n
        m.box((0,.27,z),(w-.53,.72,height*.84),'glass')
        m.box((0,w*.6,z-height*.46),(w+.14,w*1.23,height*.125),accent)
        for k in range(7):
            x=(k-3)*w*.137
            m.box((x,.042,z),(.126,.55,height),accent)
            if (j+k)%4==0:m.box((x+w*.068,-.102,z+.13),(w*.1,.06,height*.38),'silk')
    for d in (-1,1):
        m.box((d*(w*.5-.38),.04,(z0+z1)*.5),(.69,.81,z1-z0),'brass')
    m.box((0,w*.61,z1+.41),(w+.38,w*1.32,.96),'gold')
    m.box((0,w*.59,z1+1.54),(w*.68,w*.79,1.76),'black')
    for j in (-1,0,1):
        m.cyl((w*.222*j,w*.72,z1+2.67),w*.09,.59,'nickel',14)
        m.cyl((w*.222*j,w*.72,z1+3.01),w*.074,.12,'steel',16)
def cabinet(x,y,width,height,num,words,color,side):
    a=pi/2 if side<0 else -pi/2
    start=15+(num%5)*9
    end=74+(num%5)*8
    rng=random.Random(1000+num)
    with group(parent=empty('Shop • '+words,(x,y,0),a)) as frontage:
        m=Mesh()
        shutter_bays(m,width,.69,height,max(2,round(height/4)),rng.choice(('steel','bronze','basalt','lacquer')),rng.choice(('ivory','bronze','steel')))
        m.box((0,-.5,3.9),(width,1.56,.51),'red' if num%2 else 'jade')
        for d in (-1,1):m.cyl((d*width*.39,-.31,2.26),.15,4.52,'gold',10)
        for j in range(7):
            m.box(((j-3)*width*.126,-1.19,3.46),(.58,.128,.27),'light')
        m.finish('Ventilated brass cabinet',bevel=.043,segments=1)
        stroke(frontage,height*.96,start,end,snap=.016)
        if num%3==1:
            kanban((0,-.69,height-.81),width*.97,3.72,words,color,'red' if color=='ivory' else 'ivory',vertical=False)
            with group(parent=empty('Dial mounting',(0,-1.01,height*.54),(pi*.5,0,0))):
                m=Mesh()
                m.cyl((0,0,0),width*.461,.44,'black',64)
                m.ring((0,0,.245),width*.45,.21,.39,'gold',68)
                m.finish('Clock case')
                wheel('Staged contact',(0,0,.5),width*.397,32,drive=lambda f:f*.019,mat='copper',arms=5,h=.41,hi=False)
        else:
            flap=kanban((-.17*width,-.89,height*.55),width*.43,height*.68,words,color,'red' if color=='ivory' else 'ivory')
            hinge(flap,-.93,start+38,end+29,2,.019)
            small=kanban((.235*width,-.87,height*.66),width*.291,height*.62,rng.choice(('音響','無線','電気','映像','電器')),rng.choice(('black','jade','red')),'gold')
            hinge(small,1.03,start+41,end+32,2)
            for j,c in enumerate(('ruby','light','ivory','ruby','light','ivory')):
                m.cyl((width*.466,-.79,height*.28+j*height*.09),.171,.58,c,8)
            m.finish('Signal ladder')
        if num%2==0:
            # A perpendicular blade sign folds 85 degrees into the street.
            with group(parent=empty('Blade pivot',(width*.41,-.26,height*.57))) as blade:
                kanban((-1.36,0,0),2.86,min(height*.64,13),rng.choice(('東京','真空管','商会','電脳','電波')),'red','ivory')
                m=Mesh()
                m.cyl((0,0,0),.18,height*.67,'brass',12)
                m.finish('Hinge rod')
                motion(blade,'rotation_euler',[(start+47,0),(end+42,1.57),(end+49,1.54)],2)
def radio_center():
    with group('23  /  Radio Center',empty('Radio Center',(15.1,31.98,0),-pi/2)):
        m=Mesh()
        m.box((0,13.9,4.59),(8.1,28,8.63),'ebony')
        for i in range(11):
            m.box((0,2.56*i,2.89),(8.48,.3,6.1),'gold' if i%4==0 else 'bronze')
            m.box((4.27,2.56*i,3.42),(.42,2.18,4.25),'glass')
            m.box((4.33,2.56*i,6.14),(.34,2.29,.68),'light')
        m.finish('Electronics stalls',bevel=.039)
        kanban((0,-.62,6.24),8.71,2.16,'ラジオセンター','red',vertical=False)
        kanban((0,-.59,3.41),7.5,1.95,'電気街','ivory','red',vertical=False)
    with group('24  /  Radio Kaikan',empty('Radio Kaikan',(64,-10.6,0),pi)) as b:
        m=Mesh()
        shutter_bays(m,23.6,0,39.1,10,'steel','ivory')
        m.finish('Radio Kaikan • ten floors')
        kanban((0,-.6,37.1),23.95,4.61,'ラジオ会館','sunrail','red',vertical=False)
        for j in range(3):
            kanban(((j-1)*7.54,-.55,21.63),7.3,23.4,('音','光','夢')[j],('jade','red','ivory')[j],('gold','ivory','red')[j])
        stroke(b,35,13,102)
def citizens():
    with group('26  /  Motorway tracks'):
        rng=random.Random(1737)
        vehicles={}
        for s in (-1,1):
            for lane in range(3):
                x=(1.97+lane*3.09)*s
                rate=-s*(.35+.054*lane)*rng.uniform(.935,1.05)
                for j in range(5):
                    y=rng.uniform(-7,7)+(j-2)*21 + 10*s
                    color=rng.choice(('steel','ivory','jade','red','black','sunrail','ink','bronze'))
                    if color not in vehicles:
                        m=Mesh()
                        m.box((0,0,.66),(4.38,1.93,.79),color)
                        m.box((-.21,0,1.19),(2.71,1.72,.67),'glass')
                        m.box((-.2,0,1.59),(2.47,1.79,.17),color)
                        if color in ('black','ivory','sunrail','jade'):m.box((-.21,0,1.81),(.42,.68,.33),'light')
                        for k in (-1,1):
                            m.box((k*2.15,0,.39),(.17,1.93,.2),'nickel')
                            m.box((2.22,k*.637,.74),(.118,.456,.234),'light')
                            m.box((-2.22,k*.664,.76),(.128,.443,.193),'ruby')
                            m.rod((k*1.341,-1.017,.371),(k*1.341,1.017,.371),.37,'black',14)
                            m.rod((k*1.341,-1.028,.371),(k*1.341,1.028,.371),.205,'brass',14)
                            for i in (-1,0,1):
                                m.beam((1.36*i-.245,k*.851,.98),(i*1.12-.22,k*.859,1.5),.087,.079,'bronze')
                            m.box((0,.977*k,.736),(4.19,.032,.104),'brass')
                        vehicles[color]=o=m.finish('Wind-up cab • '+color,bevel=.051)
                    else:o=instance(vehicles[color],(0,0,0))
                    o.rotation_euler[2]=-s*pi/2
                    o.location=(x,y,.52)
                    motion(o,'location',[(f,y+rate*(f-120)) for f in range(-12,266,28)],1)
    with group('27  /  Shopping arcade'):
        for s in (-1,1):
            for j in range(2):
                m=Mesh()
                for k in range(64):
                    if rng.random()<.21:continue
                    x=(11.94+1.01*j+rng.uniform(-.067,.067))*s
                    y=k*2.18-53+rng.uniform(-.23,.23)
                    c=rng.choice(('ink','black','red','bronze','jade','ebony','ivory','steel'))
                    h=rng.uniform(.88,1.07)
                    m.cyl((x,y,.04),.291,.072,'brass',8)
                    m.cyl((x,y,.54*h),.133,1.01*h,'black',8)
                    m.cyl((x,y,.915*h),.306,.911*h,c,9,.208)
                    m.ball((x,y,h*1.557),.218,'brass' if k%3 else 'wood',9,5)
                o=m.finish('Two passing promenades',(0,0,1.004))
                motion(o,'location',[(f,(1-2*j)*s*.089*(f-120)) for f in range(-24,300,44)],1)
def build():
    from windows import engrave
    engrave()
    material('sunrail','Rail ochre','FCB50C',.27,.36,coat=.18)
    material('silk','Shop light','FDD99B',.14,.36,light=.77)
    atelier(12,world=.246,key=64,fill=23,rim=83,exposure=-.37,mist=(.45,2.22,.23),tint='657E89',aim=(0,.18,.13))
    with group('00  /  Photography'):
        area('Warm counter',(-.016,-.22,.32),(.16,.06,.145),.27,4.3,'FFC485',.51)
        area('Cool counter',(.005,.24,.44),(-.14,.299,.17),.31,5.5,'B9E6FF',.83)
        area('Sign bounce',(.01,.005,.18),(.005,.32,.062),.21,1.56,'FFDA95',.27)
    frame=box(-36,-43,37,104)
    zone=box(-15,-96,15,98)
    town((47127856,),None,frame,frame,rail=True,density=.78,high_count=68,mid_count=246,trees=False)
    with group(parent=empty('Avenue axis',(0,0,0),-.043)):
        boulevard()
        citizens()
        with group('21  /  Electric Town'):
            left=[(-34,12,27,'写真機','red'),(-20,14,38,'電気商会','ivory'),(-8,10,21,'光学','jade'),(12,16,33,'オノデン','red'),(24,7.82,24,'無線','black'),
                  (46,9,25,'東京電機','jade'),(59,15,39,'音響館','red'),(73,12.45,25,'電脳街','ivory'),(88,16.67,42,'電気市場','lacquer')]
            right=[(-35,10,38,'電機','red'),(-24,11,29,'映像館','steel'),(-12,12.51,37,'秋葉原','jade'),(13,11.4,26,'電波会館','red'),
                   (22,6.92,23,'九州電気','black'),(48,11,37,'写真','lacquer'),(62,15.71,30,'電気商店','red'),(78,15,50,'無線機','jade'),(91,9.1,31,'東京','black')]
            for side,row in ((-1,left),(1,right)):
                for j,(y,width,h,words,base) in enumerate(row):
                    cabinet(15.8*side,y,width,h,j+(9 if side>0 else 0),words,base,side)
    gantry()
    radio_center()
    cam('09  /  Electric canyon',[
        (1,(.2,15.16,3.53),(.24,31,6.57),40,19,1,0),
        (37,(-.61,-2.76,6.1),(.91,33.6,9.34),40,14.2,.95,.5),
        (77,(-1.32,-42,19),(2.11,25,12),39,9,.91,1),
        (119,(2.91,-74,56),(1,22,11.4),42,7.6,1,-2),
        (151,(14.22,-64,80),(3.35,26,10.94),43,6.4,1,-4),
        (187,(9,-36,42),(3,27,12.57),43,6.4,1,-2),
        (212,(2.8,-12,19.3),(1.5,34,14.7),47,9.3,1,0),
        (240,(-2.4,25.67,14.24),(-1.39,36,14.06),57,22.2,1,0)])
