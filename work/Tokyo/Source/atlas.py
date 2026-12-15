"""An overhead longitude plate links Shinjuku with the palace precinct."""
from architecture import *
from photography import atelier
from coordinates import xy
from plan import plates
def mapsurface():
    read_map()
    disk=Point(0,0).buffer(7630,quad_segs=82)
    D.dry=D.dry.intersection(disk)
    D.water=D.water.intersection(disk)
    for k in ('road','rail'):
        D.map[k]=[(i,w,b,pts) for i,w,b,pts in D.map[k] if hypot(*pts[0])<7550 and hypot(*pts[-1])<7700]
    D.map['park']=[p for p in D.map['park'] if hypot(*p[0][0][0])<7440]
    D.map['district']=[(i,n,[l for l in loops if max(hypot(*q) for q in l)<9000]) for i,n,loops in D.map['district']]
    D.map['building']=[p for p in D.map['building'] if hypot(*p[-1][0][0])<7530]
    surface(trees=False)
    roads()
    # A shallow relief is legible from above without overwhelming the names.
    def height(x,y,h,i):return min(h*.79,90)
    def clear():
        return union_all([Point(*origin(k)).buffer(400 if k!='shinjuku' else 572) for k in ('tower','shinjuku','skytree')])
    metropolis(clear=clear(),height_filter=height)
def origin(k):
    pl=plates[k]
    return tuple(a-b for a,b in zip(xy(pl.lon,pl.lat),xy(D.plate.lon,D.plate.lat)))
def case():
    with group('20  /  Surveyor’s compass'):
        m=Mesh()
        m.ring((0,0,21),8888,2534,660,'black',256,edge=64)
        m.ring((0,0,91),7832,447,584,'bronze',288,edge=62)
        m.ring((0,0,429),7793,338,189,'brass',288,edge=38)
        m.ring((0,0,428),7682,68,207,'gold',288,edge=11)
        m.ring((0,0,412),8206,551,183,'steel',288,edge=18)
        m.ring((0,0,518),8484,61,71,'gold',288,edge=14)
        m.ring((0,0,518),7964,60,67,'gold',288,edge=14)
        m.ring((0,0,514),8907,784,124,'ebony',264,edge=36)
        m.ring((0,0,612),9330,97,159,'brass',284,edge=21)
        m.ring((0,0,619),9724,644,124,'jade',256,edge=18)
        chapter(m,(0,0,534),8420,720,398,'pin',10)
        for j in range(120):
            a=tau*j/120
            mat='red' if j%10==0 else 'gold'
            polarbox(m,0,0,704,9744,a,432 if j%5==0 else 196,36,40,mat)
            if j%5==0:screw(m,pt(8671,a,565),88,'gold',a)
        for j in range(12):
            a=j*tau/12
            polarbox(m,0,0,556,8920,a,598,68,85,'brass')
        m.finish('Chapter rings')
        for j,title in enumerate('子丑寅卯辰巳午未申酉戌亥'):
            a=pi*.5-(j+.5)*tau/12
            legend(title,pt(8903,a,592),562,'ivory',a-pi/2)
        # Longitude hand with a carved central rail. It moves out over the bay.
        m=Mesh()
        m.ring((0,0,0),8208,142,186,'copper',224,edge=31)
        m.ring((0,0,91),8194,72,49,'gold',224)
        for j in range(12):
            a=tau*j/12
            m.poly([[pt(8210,a-.018),pt(8240,a+.018),pt(7250,a)]],-62,56,'bronze','red' if j%3==0 else 'gold')
            screw(m,pt(8205,a,93),64,'nickel',a)
        pointer=m.finish('Revolving index',(0,0,761),.53)
        turn(pointer,-.77,1,145)
        for j in range(5):
            m=Mesh()
            radius=[982,2380,3850,5460,6900][j]
            for delta in (0,48):m.ring((0,0,1.05),radius+delta,6,8,'gold',172)
            chapter(m,(0,0,3),radius+95,144,77,'brass',6)
            m.finish('Range arc '+str(j+1))
def relief():
    with group('21  /  Scale landmarks'):
        for k in ('shinjuku','tower','skytree','shibuya','asakusa','akiba','bay','palace'):
            x,y=origin(k)
            m=Mesh()
            r=324 if k!='shinjuku' else 487
            m.cyl((x,y,42),r,101,'bronze',60)
            m.ring((x,y,104),r*.88,r*.16,54,'gold',72,edge=9)
            m.cyl((x,y,101),r*.75,66,'steel',64)
            if k in ('akiba','bay','palace','shibuya','asakusa'):
                mon(m,(x,y,141),r*.62)
            if k=='shinjuku':
                m.box((x,y,289),(144,382,351),'steel')
                for d in (-1,1):
                    yy=y+d*123
                    m.box((x,yy,380),(154,139,518),'glass')
                    for z in range(193,646,32):
                        m.box((x,yy,z),(159,142,9),'ivory')
                    for j in range(5):
                        for s in (-1,1):
                            m.box((x+(j-2)*34,yy+s*68,389),(9,10,515),'brass')
                            m.box((x+s*77,yy+(j-2)*31,388),(10,11,517),'stone')
                    m.box((x,yy,669),(119,107,69),'ivory')
                    m.cyl((x,yy,716),56,33,'brass',8)
                m.ring((x+213,y,172),171,51,96,'ivory',48,-pi/2,pi,9)
                m.cyl((x+213,y,141),130,61,'jade',48)
            if k=='tower':
                for j in range(4):
                    a=j*pi/2
                    for z0,z1,r1,r2 in [(120,314,182,96),(314,510,96,45),(510,763,45,19)]:
                        p,q=pt(r1,a,z0,x,y),pt(r2,a,z1,x,y)
                        m.rod(p,q,20,'red',8,13)
                        m.rod(p,pt(r2,a+pi/2,z1,x,y),10,'red',6)
                        m.rod(q,pt(r2,a+pi/2,z1,x,y),11,'ivory',6)
                m.box((x,y,512),(132,132,51),'red')
                m.box((x,y,529),(135,135,18),'ivory')
                m.cyl((x,y,752),44,40,'red',16)
                m.cyl((x,y,838),17,166,'ivory',8,6)
            if k=='skytree':
                m.cyl((x,y,527),104,806,'nickel',12,37)
                for h,r in ((745,115),(913,76)):
                    m.cyl((x,y,h),r*.74,86,'steel',28,r)
                    m.ring((x,y,h+40),r,13,24,'ivory',36)
                m.cyl((x,y,1080),38,282,'ivory',12,14)
            m.finish('Survey marker • '+plates[k].name,bevel=2,segments=1)
        for j,(k,dx,dy,w) in enumerate([('shinjuku',667,-705,1900),('shibuya',160,-550,2060),('tower',80,-648,2440),('bay',355,-517,2410),('akiba',-534,672,2130),('asakusa',-748,628,1890),('skytree',-256,-706,2460)]):
            x,y=origin(k)
            m=Mesh()
            m.cyl((x+dx,y+dy,110),w*.053,410,'bronze',28)
            m.finish('Map anchor')
            plaque(plates[k].name,'',(x+dx,y+dy,344),w,0,letters='ivory',height=.199)
def build():
    atelier(55,key=114,fill=38,rim=53,world=.47,exposure=-.46,mist=(1.88,2.6,.18),tint='96A7AC')
    mapsurface()
    case()
    relief()
    cam('07  /  Meridian',[
        (1,(-2960,-1930,2340),(-4720,1300,356),53,14.2,1.045,0),
        (10,(-3101,-2541,3216),(-4611,1171,302),51,11.5,1.02,.11),
        (28,(-3780,-5878,8600),(-2770,580,200),44,6.7,1,0),
        (63,(-1004,-8320,21602),(-235,-334,140),40,7.3,1,0),
        (91,(712,-7111,21804),(362,-303,100),40,7.9,1,-1),
        (119,(1740,-3429,10573),(594,259,81),47,7.5,1,0),
        (144,(1283,-998,3560),(474,179,122),48,10,1,0)])
