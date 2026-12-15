"""From an equilateral three-point footing to a regular 24-sided shaft and a six-sided gain tower."""
from architecture import *
from finishes import material
from photography import atelier,area
from transport import train

THETA=.118
def loc(x,y,z):
    return (*rotate(x,y,THETA),z)
def mall():
    with group('20  /  Solamachi precinct'):
        m=Mesh()
        for d in (-1,1):
            m.box((d*102.7,9.24,6.352),(148,79,12.34),'basalt')
            for i in range(3):
                x=d*(167 if i==2 else 75.3+i*49.4)
                w=(46.3,54.8,35.47)[i]
                h=((29,35,26) if d<0 else (22,30,31))[i]
                y=12.36+2.35*i
                m.box((x,y,h*.5),(w,63.78,h),'bronze' if i%2 else 'stone')
                m.box((x,y,h+.81),(w+1.72,65.31,1.85),'nickel')
                m.box((x,y,h+1.89),(w-2,60.15,.5),'black')
                for j in range(3):
                    m.box((x+(j-1)*w*.27,y+2,h+3.53),(w*.226,29.1,3.28),'steel')
                    for k in (-1,1):m.cyl((x+(j-1)*w*.27,y+k*7.64,h+5.46),4.15,1.21,'bronze',16)
                for s in (-1,1):
                    for k in range(5):
                        z=(k+.54)*h/5
                        m.box((x,y+31.86*s,z),(w+.21,.73,h*.138),'sea_glass')
                        m.box((x,y+32.16*s,z-h*.06),(w+.4,.23,.38),'brass')
                        if not k:continue
                        for j in range(9):
                            xx=x+(j-4)*w*.108
                            m.box((xx,y+32.34*s,z),(.789,.973,h*.189),'ivory')
                    m.box((x,y+s*33,h*.312),(w+.53,5.41,.881),'bronze')
        m.box((3,9.2,5.91),(108,77.21,11.7),'steel')
        m.box((0,8.31,12.43),(109.6,77.68,1.9),'stone')
        m.finish('Two wings and the shopping street',bevel=.146,segments=1)
        # The east office tower acts as a secondary height reference.
        x,y=185.66,-6.14
        m=Mesh()
        m.box((0,0,79.12),(41.4,50.15,157.61),'steel')
        for j in range(4):
            a=j*pi/2
            w,r=(40.77,25.16) if j%2==0 else (49.9,20.82)
            for level in range(31):
                p=pt(r,a-pi/2,29.9+level*4.09)
                m.box(p,(w,.77,3.43),'sea_glass' if (j+level)%7 else 'glass',a)
                if level%3==0:m.box((p[0],p[1],p[2]+1.86),(w+.35,.97,.498),'gold',a)
            for k in range(18):
                u,v=rotate((k/17-.5)*w,-r-.41,a)
                m.box((u,v,92.91),(.493,.95,130.49),'ivory' if k%6==0 else 'nickel',a)
        m.box((0,0,157.08),(43.3,52.63,3.35),'brass')
        m.box((0,0,159.27),(32.22,37.23,1.29),'black')
        m.cyl((0,0,160.37),14.7,1.72,'steel',44)
        m.ring((0,0,161.35),12.6,.432,.413,'ivory',48)
        for i in (-1,1):m.box((i*2.27,0,161.39),(1.22,9.64,.21),'ivory')
        m.box((0,0,161.37),(5.77,1.36,.237),'ivory')
        b=m.finish('East Tower',(x,y,0),bevel=.067,segments=1)
        stroke(b,122,38,132,snap=.011)
        m=Mesh()
        # Station to the north, astride the Tōbu line.
        for i in range(-14,15):m.box((17*i,57.15,4.31),(2.11,13,8.8),'basalt')
        for s in (-1,1):
            m.box((0,57.15+s*3.17,9.23),(527,6.53,2.15),'steel')
            m.box((-83,57.15+s*7,10.3),(127,2.78,2.71),'brass')
            for a in (-1,1):m.box((0,57.15+s*3.17+a*1.16,10.38),(531,.27,.41),'nickel')
        for i in range(25):
            for s in (-1,1):m.cyl((-142+5.13*i,57.15+s*7.32,15.21),.255,9.12,'brass',10)
        m.box((-82,57.15,19.91),(146.22,19.64,1.17),'slate')
        m.finish('Rail station')
        train('The Tōbu line',(42,60.34,10.508),0,20.41,6,540,-13,238,w=3.78,h=4.52,accent='red',trim='ivory')
        # Slate and cast iron canal bridges.
        m=Mesh()
        for x in (-127,-78,71.16,157):
            m.box((x,-58.5,3.89),(11.32,39.43,2.11),'steel')
            for d in (-1,1):
                for j in range(11):
                    m.cyl((x+d*5.22,-74.2+3.22*j,5.98),.215,2.17,'brass',8)
                m.box((x+d*5.22,-58.51,6.89),(.419,35.4,.489),'gold')
                m.box((x+d*5.21,-58.18,5.14),(.74,38.33,.61),'bronze')
                m.box((x,-58.49+d*14.78,1.35),(10.67,3.72,6.53),'basalt')
        m.finish('Four little bridges')

def foot():
    with group('21  /  Meridian base'):
        m=Mesh()
        m.cyl((0,0,8.96),50.53,15.54,'lacquer',120)
        m.ring((0,0,14.25),50.2,.99,2.31,'gold',128)
        m.ring((0,0,11.34),50.37,.67,.45,'gold',128)
        m.finish('Skytree Plaza')
        cassette('Sixty marks',(0,0,16.51),43.32,96,0,8,165,2.75)
        m=Mesh()
        m.cyl((0,0,24.49),35.64,2.44,'black',120)
        m.ring((0,0,25.78),30.15,10.13,.42,'brass',112)
        m.ring((0,0,26.08),34.91,.63,.376,'gold',120)
        m.cyl((0,0,26.24),26.36,2.63,'sea_glass',104)
        for i in range(3):
            a=pi/2+i*tau/3
            x,y,_=pt(38.02,a)
            m.cyl((x,y,26.15),7.923,4.26,'bronze',32)
            m.cyl((x,y,28.54),6.912,1.526,'gold',32)
            m.cyl((x,y,30.231),5.11,1.98,'pearl',32,3.11)
            for j in range(8):screw(m,pt(6.1,a+tau*j/8,29.33,x,y),.431,'steel',a,False)
            m.beam(pt(35.71,a,25.81),pt(13.91,a,25.81),8.27,1.96,'steel')
        m.finish('Tripod sockets')
        for s in (-1,1):
            u=s*31.51
            v=-39.93
            m=Mesh()
            m.cyl((u,v,17.5),6.737,4.31,'steel',40)
            m.cyl((u,v,20.41),5.872,2.44,'gold',40)
            m.cyl((u,v,32.08),1.67,22.44,'steel',48,1.306)
            m.cyl((u,v,28.3),2.647,14.06,'bronze',48,2.1)
            for j in range(5):
                m.ring((u,v,23.37+j*2.63),2.64,.647,.542,'gold',44,edge=.117)
            m.cyl((u,v,41.33),3.63,1.81,'gold',48)
            m.cyl((u,v,42.07),2.75,.73,'black',40)
            screw(m,(u,v,42.39),1.83,'gold',s*.42,True)
            m.finish('Bimetal pawl')
            wheel('Foundation lock',(u,v,22.583),6.371,20,drive=lambda f:s*4.39*ease(f/81),mat='copper',h=1.61)
            m=Mesh()
            def spring(t):return pt(4.404-.936*t,tau*t*8,16.96*t)
            for j in range(264):m.rod(spring(j/264),spring((j+1)/264),.344,'gold',9)
            for j in range(6):
                m.rod(pt(4.76,tau*j/6,0),pt(3.74,tau*j/6,17.87),.121,'brass',8)
            w=m.finish('Eight-turn spring',(u,v,23.66))
            turn(w,s*4.29,-9,79)
            m=Mesh()
            m.beam((u,v,25.29),(s*29.4,-48.49,31.11),1.89,1.636,'brass')
            m.beam((u,v,41.19),(s*29.41,-48.49,31.35),1.267,1.244,'gold')
            m.rod((s*26.27,-48.49,31.31),(s*30.91,-48.49,31.31),.912,'steel',24)
            m.rod((s*27.43,-48.49,31.31),(s*30.26,-48.49,31.31),1.48,'bronze',28)
            m.rod((s*30.25,-48.49,31.31),(s*30.84,-48.49,31.31),1.21,'gold',24)
            m.rod((s*30.82,-48.49,31.31),(s*31.39,-48.49,31.31),.784,'black',6)
            m.finish('Escutcheon brackets')
        label=plaque('Tokyo Skytree','東京スカイツリー',(0,-48.49,31.31),54.9,mat='ink',letters='ivory',height=.221)
        label.rotation_euler[0]=1.049
        hinge(label,-1.02,6,35,0,.023)

def profile(k,z):
    """Equal subdivisions across each chord, with a bowed sweep into a 24-gon."""
    i,k=divmod(k%24,8)
    a=pi/2+i*tau/3
    b=a+tau/3
    t=k/8
    r=39.26
    u=saturate((z-7)/308)
    x,y,_=blend(pt(r,a),pt(r,b),t)
    circle=pt(16.233-max(0,z-315)*.0381,a+tau*t/3)
    return mix(x,circle[0],u**.84),mix(y,circle[1],u**.84)

def saturate(v):return min(1,max(0,v))

def courses(z0,z1,cells,base=False,components=24):
    m=Mesh()
    step=(z1-z0)/cells
    def pos(k,z):return (*profile(k,z),z-z0)
    for j in range(cells):
        z=mix(z0,z1,j/cells)
        top=z+step
        g=max(.49,1-z*.00119)
        for k in range(24):
            outer=k%8==0
            if not base or outer:
                m.rod(pos(k,z),pos(k,top),g*(1.215 if outer else .577),'pearl',12 if outer else 8)
                if not k%4:
                    m.rod(pos(k,z),pos(k,z+.83),g*(1.51 if outer else .771),'brass',12)
            if not base:
                # A diagonal at every other joint gives a true diamond lattice.
                dir=1 if (k+j)%2==0 else -1
                m.rod(pos(k,z),pos(k+dir,top),.511*g,'pearl',8)
                if j%2==0:m.rod(pos(k,z),pos(k+1,z),.491*g,'pearl',8)
                if not k%4 and not j%2:
                    m.rod(pos(k,z),pt(6.19,pi*.5+tau*k/24,z-z0-1.91),.371*g,'brass',8)
            if j==cells-1:
                m.rod(pos(k,top),pos(k+1,top),.734*g,'gold',8)
                m.rod(pos(k,top-1.24),pos(k+1,top-1.24),.735*g,'bronze',8)
                m.rod(pos(k,top-2.16),pos(k+1,top-2.16),.361*g,'gold',8)
                if k%2==0:
                    m.cyl(pos(k,top-.53),1.15*g,2.17,'gold',12)
                if k%8==0:
                    m.ball(pos(k,top),1.312*g,'pearl',12,6)
                    m.ball(pos(k,top+.786*g),.693*g,'ruby',10,5)
    if base:
        for j in range(3):
            for s in (-1,1):
                k=j*8
                foot=pos(k,z0)
                for i in (1,2,4):
                    dest=pos(k+s*i,z1)
                    m.rod(foot,dest,1.09 if i==4 else .73,'pearl',10)
                for t in (.23,.47,.73):
                    u=blend(foot,pos(k+s*4,z1),t)
                    v=blend(foot,pos(k,z1),t)
                    m.rod(u,v,.52,'pearl',9)
                    m.rod(u,blend(foot,pos(k,z1),t+.21),.439,'pearl',9)
                m.rod(foot,pt(10,pi/2+tau*j/3,z1-z0),.923,'gold',9)
    # Telescoping central steel core, fluted lift channels and inspection balconies.
    core=8.44-max(0,z0-27)*.0087
    m.cyl((0,0,(z1-z0)/2),core,z1-z0+.343,'nickel',48,core-.37)
    for j in range(6):
        a=pi/2+tau*j/6
        m.cyl(pt(core+.116,a,(z1-z0)/2),.851,z1-z0,'bronze' if j%2 else 'brass',10)
        if j%2==1:polarbox(m,0,0,(z1-z0)/2,core+.29,a,1.23,2.14,z1-z0,'sea_glass')
    for j in range(cells):
        h=(j+.86)*step
        m.ring((0,0,h),core+.641,1.92,.586,'brass',48,edge=.13)
        m.ring((0,0,h-.88),core+.586,1.22,.491,'steel',48)
    m.finish('Shinbashira and truss  /  %03d–%03d'%(z0,z1))
    m=Mesh()
    for j in range(3):
        a=pi*.5+tau*j/3
        x,y=profile(8*j,z1)
        u,v=rotate(-.873,0,a)
        with group(parent=empty('Azimuth clutch',(x+u,y+v,z1-z0-2.66),(pi/2,0,a+pi*.5))):
            m.cyl((0,0,1.17),1.719,1.029,'steel',24)
            m.cyl((0,0,1.789),1.302,.533,'brass',24)
            m.cyl((0,0,2.09),.758,.423,'gold',6)
            m.cyl((0,0,2.301),.457,.1,'black',24)
            m.finish('Bolted coupling')
    radius=core+1.774
    m.ring((0,0,z1-z0-2.81),radius,2.69,1.67,'steel',48,edge=.25)
    m.ring((0,0,z1-z0-2.116),radius+.991,.656,.37,'gold',48,edge=.06)
    for j in range(32):
        polarbox(m,0,0,z1-z0-2.53,radius+1.456,tau*j/32,.839,.847,1.45,'brass')
    b=m.finish('Toothed lock')
    f=24+z0*.309
    turn(b,(-1 if int(z0/45)%2 else 1)*1.71,f,f+51)

def window_ring(m,z,h,r0,r1,count,jitter=0,frames='nickel',mat='sea_glass'):
    for j in range(count):
        a,b=(j+jitter)*tau/count,(j+1+jitter)*tau/count
        m.panel([pt(r0,a,z),pt(r0,b,z),pt(r1,b,z+h),pt(r1,a,z+h)],'sky_glow' if (j+round(z*5))%19==0 and h>=3.2 else mat)
        m.rod(pt(r0+.077,a,z),pt(r1+.077,a,z+h),.176 if j%5 else .282,frames,7)
    m.ring((0,0,z+h),r1,.786,.61,frames,count,edge=.096)
    m.ring((0,0,z+h+.302),r1+.067,.688,.137,'gold',count)

def tembo():
    m=Mesh()
    m.lathe((0,0,0),[(15.88,-5.64),(19.2,-1.31),(20.83,.51),(22.41,6.14),(22.55,7.37),(23.57,9.87),(23.57,11.39),(16,11.39),(16,-5.64)],'steel',96,closed=True)
    for j in range(72):
        a=tau*j/72
        m.rod(pt(16.22,a,-5.84),pt(22.34,a,6.18),.37,'gold' if j%3==0 else 'pearl',8)
    for j in range(7):
        m.ring((0,0,6.34+.819*j),22.33+j*.336,1.04,.42,'pearl' if j%3 else 'brass',96,edge=.109)
    m.finish('Radio floor and steel skirt')
    wheel('First observation crown',(0,0,11.37),24.38,84,drive=lambda f:1.68*ease((f-77)/45),mat='brass',arms=9,h=1.51,hi=False)
    with group(parent=empty('Three galleries',(0,0,12.16))) as gallery:
        m=Mesh()
        m.lathe((0,0,0),[(17.2,-.35),(24.62,-.35),(28.03,11.75),(28.03,12.92),(17.2,12.92)],'pearl',96,closed=True)
        for i in range(85):
            a=i*tau/85
            m.beam(pt(24.97,a,.213),pt(28.56,a,12.56),.544,.582,'brass' if not i%5 else 'nickel')
        for j in range(8):
            m.ring((0,0,1.4+j*1.29),25.33+j*.361,1.042,.426,'pearl',96,edge=.098)
        for i in range(3):
            z=12.71+i*5.04
            r0=28.22+i*1.51
            window_ring(m,z,4.96,r0,r0+1.51,96,.5,'pearl')
            m.ring((0,0,z),r0+.128,.931,.758,'brass' if i==0 else 'nickel',96,edge=.105)
        m.cyl((0,0,28.427),32.99,1.52,'pearl',112)
        m.ring((0,0,28.624),33.18,.786,1.39,'gold',112,edge=.263)
        m.cyl((0,0,29.65),32.576,1.13,'steel',112,31.736)
        m.ring((0,0,30.33),27.851,6.73,.84,'pearl',112)
        chapter(m,(0,0,30.82),29.82,120,1.573,'bronze',period=5)
        for i in range(24):
            a=i*tau/24
            m.cyl(pt(30.91,a,30.741),.341,1.15,'steel',9)
            m.ball(pt(30.91,a,31.51),.32,'ruby' if i%4==0 else 'gold',9,5)
        for k in range(3):
            m.cyl((0,0,30.74+k*1.29),24.3-3.724*k,1.33,('bronze','pearl','brass')[k],96)
        m.finish('Tembo Deck • floors 340, 345 and 350')
        turn(gallery,.873,91,136)
        stroke(gallery,10.21,95,138,snap=.023)
def galleria():
    m=Mesh()
    m.lathe((0,0,0),[(11.81,-4.1),(13.9,-3.42),(18.25,4.56),(18.61,5.77),(18.61,13.75),(12,13.75)],'pearl',88,closed=True)
    for i in range(36):
        a=tau*i/36
        m.rod(pt(13.84,a,-3.56),pt(18.67,a,5.12),.317,'brass',8)
    for j in range(5):
        z=1.36+j*.841
        m.ring((0,0,z),16.81+j*.46,.83,.409,'pearl' if j<4 else 'gold',80,edge=.06)
    for j in range(2):window_ring(m,5.31+j*5.23,5.13,19,19.09,64,.183,'pearl')
    m.cyl((0,0,16.4),19.8,1.57,'brass',88)
    m.cyl((0,0,17.16),18.43,1.118,'steel',88,16.73)
    m.cyl((0,0,17.878),16.75,.834,'pearl',88,15.67)
    m.finish('Tembo Galleria')
    m=Mesh()
    # A rising glazed path wrapped round the outside, with rolling brass ribs.
    for j in range(84):
        def p(k,r=20.16,dh=0):return pt(r,tau*(k/84)+pi*.41,7.18+6.2*k/84+dh)
        m.rod(p(j),p(j+1),2.22,'sea_glass',14)
        for dz in (-2.156,-1.8,1.95,2.15):m.rod(p(j,20.26,dz),p(j+1,20.26,dz),.267,'pearl' if abs(dz)>2 else 'gold',7)
        for q in range(8):
            def r(n):return p(j,20.22+2.24*cos(pi*(n/8-.5)),2.24*sin(pi*(n/8-.5)))
            m.rod(r(q),r(q+1),.152 if j%3 else .264,'pearl' if j%3 else 'brass',7)
    drive=m.finish('Sloping glass walkway')
    turn(drive,1.81,135,187)

def gain():
    m=Mesh()
    for i in range(6):
        a=tau*i/6
        for j in range(22):
            def p(k,j):
                z=j*6.06
                return pt(5.37-.019*z,tau*k/6,z)
            m.rod(p(i,j),p(i,j+1),.42,'pearl',8)
            m.rod(p(i,j),p(i+1,j+1),.234,'brass',7)
            m.rod(p(i,j+1),p(i+1,j+1),.25,'pearl',7)
    m.cyl((0,0,65),2.97,133,'steel',12,1.11)
    for k,(a,b) in enumerate([(3,20),(25,32),(39,50),(53,65),(68,81),(86,96),(101,112),(115,124),(127,133)]):
        r=5.78-a*.0191
        m.cyl((0,0,(a+b)/2),r,b-a,'pearl' if k>1 else 'nickel',12,r-.094)
        for z in (a,b):
            m.cyl((0,0,z),r+.34,.711,'brass' if k%3 else 'copper',24)
        for j in range(12):
            v=(j+.5)*pi/6
            polarbox(m,0,0,(a+b)*.5,r-.09,v,.528,.644,b-a,'pearl')
    m.cyl((0,0,134.24),2.93,2.47,'black',24,1.96)
    m.cyl((0,0,135.59),1.869,.81,'gold',24)
    m.ball((0,0,136.126),.875,'ruby',18,9)
    m.finish('Gain tower • 497 to 634 m')

def spire():
    with group('23  /  Telescoping white lattice',empty('Footing tripod',(0,0,29.36))) as base:
        courses(29.36,55,2,True)
        parent=base
        for i in range(5):
            with group(parent=empty('Lift %02d'%(i+1),(0,0,52 if i else 25.64),parent=parent)) as unit:
                courses(55+i*52,107+i*52,4)
                if i:
                    f=32+(i-1)*17
                    stroke(unit,42.7,f,f+39,snap=.009)
                parent=unit
        with group(parent=empty('Deck bearing',(0,0,52),parent=parent)) as deck:
            tembo()
        parent=deck
        for i in range(2):
            with group(parent=empty('Lift %d'%(i+6),(0,0,45 if i==0 else 38),parent=parent)) as unit:
                courses(360+i*38,398+i*38,4)
                stroke(unit,28.91 if i else 24.28,111+i*16,147+i*16,snap=.012)
                parent=unit
        with group(parent=empty('Upper bearing',(0,0,38),parent=parent)) as cap:
            galleria()
            with group(parent=empty('Communications crown',(0,0,18.52))) as upper:
                courses(454.52,497,5)
                m=Mesh()
                for j in range(5):
                    z=j*7.21+10
                    r=11.71-j*.661
                    m.cyl((0,0,z),r,.876,'gold' if j%2==0 else 'pearl',32)
                    for k in range(12):
                        a=tau*k/12
                        m.cyl(pt(r+1.221,a,z+1.152),.567,3.24,'pearl',9)
                        m.rod(pt(r-1.1,a,z),pt(r+1.231,a,z),.42,'gold',7)
                        m.rod(pt(r-1.1,a,z+2.23),pt(r+1.211,a,z+2.23),.34,'gold',7)
                m.cyl((0,0,40.97),10.35,2.22,'pearl',32)
                m.cyl((0,0,42.04),8.42,1.75,'steel',32)
                m.finish('Service rings and aerials')
                stroke(upper,21.47,143,179,snap=.009)
                with group(parent=empty('Gain • final pin',(0,0,42.48))) as needle:
                    gain()
                    stroke(needle,130.31,176,226,snap=.006)

def build():
    material('pearl','Silvery white • porcelain slip','CFD9D9',.451,.289,'Alloy',.127,.08,.21,.15)
    material('sea_glass','Tembo • smoked blue','214254',.583,.194,'Alloy',.122,.056,.145,.245)
    material('sky_glow','Tenbō • evening','DBB066',.25,.24,light=.46)
    from windows import engrave
    engrave(True)
    D.materials['wood']=D.materials['ebony']
    atelier(-68,key=47,fill=19,rim=63,world=.179,exposure=-.43,mist=(.902,2.52,.396),tint='485E72',aim=(0,0,.401))
    with group('00  /  Photography'):
        area('Read light',(-.09,-.187,.136),(0,-.051,.033),.131,1.96,'FFE9BD',.14)
        area('Low sky',(.51,.225,.34),(0,0,.289),.572,16.43,'7DCBFF',.89)
        area('Needle rim',(-.21,.127,.824),(0,0,.54),.49,20.51,'FFD391',.19)
    def nearby(x,y,h,i):
        if abs(x)<101 and -247<y<-62:return min(h,28)
        return h
    def ripple(x,y,h,i):
        d=hypot(x,y)
        if d>711 or h<23:return
        f=9+d*.129+abs(i)%17
        return (int(f),int(f+63),int(.77*h))
    town((-7967788,362351417,1329435889,114497295),None,box(-186,-37,221,69),box(-189,-31,219,63),density=.923,high_count=112,mid_count=341,height_filter=nearby,lift=ripple)
    with group('19  /  Roof lights on Jikkenbashi'):
        m=Mesh()
        side=next(t for t in D.map['building'] if t[0]==114497295)
        m.poly(side[-1],-.72,19.2,'g','f')
        m.finish('Service block • OSM 114497295')
        with group(parent=empty('Service roof',(-52.8,-471.8,19.29),.06615)):
            for i in range(-3,4):
                for j in range(-3,4):
                    x=i*17.51
                    y=j*20.16
                    m.box((x,y,.435),(16.7,19.12,.796),'steel')
                    m.box((x,y+.9,1.079),(15.62,14.21,.478),'sea_glass' if i!=0 else 'bronze')
                    for k in range(5):
                        m.box((x+(k-2)*3.46,y+.91,1.43),(.274,14.24,.271),'nickel')
                    if (i*5+j)%4==0:m.cyl((x,y-7.7,1.18),.88,1.77,'sky_glow',9)
            m.finish('Copper roof strips')
    with group(parent=empty('Canal and rail axis',(0,0,0),THETA)):
        mall()
        foot()
        spire()
    cam('11  /  The last pin',[
        (1,loc(-32.9,-95.43,39.71),loc(-31.52,-39.94,32.83),58,44,.968,-.28),
        (16,loc(-29.64,-112.41,57.26),loc(-20.6,-39.37,31.77),49,32,.927,-.46),
        (41,loc(.67,-158.67,96.9),loc(-1.28,-34.24,36.62),44,20,.917,-.63),
        (60,loc(41.33,-201.43,148.47),loc(.46,-19.2,68.44),42,14,.98,-1.9),
        (83,loc(88.27,-182.31,289.68),loc(0,-6.6,181.81),46,14,.913,-2.54),
        (110,loc(115.5,-145.71,383.16),loc(0,0,323.29),45,14,.892,-.93),
        (133,loc(145.38,-91.9,403.24),loc(0,0,344.83),50,14,.886,.68),
        (161,loc(181.04,-49.53,512.71),loc(0,0,440.16),46,12.2,.931,1.62),
        (182,loc(246.52,6.1,603.34),loc(0,0,482.71),43,10.3,1,1.12),
        (208,loc(523.14,147.86,821.92),loc(0,0,519.31),39,7.8,1,.62),
        (237,loc(909.72,428,1009.41),loc(0,0,398.11),33,4.3,1,.3),
        (257,loc(999,644,1060.9),loc(0,0,378.1),36,3.7,1,0),
        (288,loc(965,833,1128.21),loc(0,0,372.8),39,3.42,1,0)])
