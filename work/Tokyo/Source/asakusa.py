"""The treasure gate, five timber storeys and the great hall at Sensō-ji."""
from architecture import *
from finishes import material
from photography import atelier,area
from signs import kanban
from joinery import pine,colonnade,roof

TURN=-.0975
def loc(x,y,z):
    return (*rotate(x,y,TURN),z)

def lantern():
    with group(parent=empty('Kobunachō offering',(0,-4.26,6.91))) as hinge_pin:
        m=Mesh()
        # Split bamboo makes the horizontal ribs of the paper shade.
        m.rod((0,0,.29),(0,0,-.49),.094,'bronze',14)
        m.cyl((0,0,-.41),.56,.31,'brass',48,.738)
        m.ring((0,0,-.35),.63,.065,.11,'gold',72)
        m.cyl((0,0,-.62),.853,.195,'ink',60)
        zmid=-2.1
        def radius(z):
            return .672+.704*(max(0,1-(z/1.584)**4))**.56
        section=[]
        for j in range(48):
            z=(j/47-.5)*3.087
            r=radius(z)
            section.extend([(r-.007,z-.031),(r+.009,z),(r-.007,z+.031)])
            m.wire((0,0,zmid+z-.033),r-.006,.0064,'copper',72,4)
        m.lathe((0,0,zmid),section,'washi',96)
        for j in (-1,1):
            for a in (j*.61-pi*.5,j*1.46-pi*.5):
                for k in range(28):
                    def pp(t):return pt(radius(t)+.01,a,t+zmid)
                    m.rod(pp((k-14)*.109),pp((k-13)*.109),.024,'black',6)
                    if k%2:m.rod(pp((k-14)*.109),pp((k-13)*.109),.028,'brass',6)
            z=zmid+1.55*j
            m.cyl((0,0,z),.951,.151,'black',72)
            m.cyl((0,0,z+j*.137),.832,.176,'brass',72)
            for d in (-1,1):
                m.wire((0,0,z+j*.14+d*.098),.855,.039,'gold',72,8)
            for k in range(24):m.ball(pt(.829,k*tau/24,z+j*.142),.058,'gold',10,5)
        m.cyl((0,0,-3.91),.656,.179,'black',72)
        m.cyl((0,0,-4.015),.514,.156,'gold',72)
        m.ball((0,0,-4.06),.237,'copper',16,8)
        m.finish('Paper, split bamboo and gilded rings')
        # Impressions follow the longitudinal and meridional curvature of the paper.
        for j,glyph in enumerate('小舟町'):
            offset=(1-j)*.913
            for mat,depth,emboss,lip in (('ivory',.037,.014,.024),('ink',.023,.071,.003)):
                o=legend(glyph,(0,0,zmid+offset),.829,mat,depth=depth,bevel=lip)
                bpy.context.view_layer.update()
                dg=bpy.context.evaluated_depsgraph_get()
                data=bpy.data.meshes.new_from_object(o.evaluated_get(dg))
                scale=o.scale.x
                for v in data.vertices:
                    x,z,t=v.co*scale
                    a=x/1.335
                    r=radius(z+offset)+t+emboss
                    v.co=(r*sin(a),-r*cos(a),z+offset)
                bpy.data.objects.remove(o,do_unlink=True)
                link(bpy.data.objects.new('Brush  /  '+glyph,data),(0,0,zmid))
        motion(hinge_pin,'rotation_euler',[(1,.122),(20,-.032),(37,.018),(60,-.009),(78,.006),(92,0)],1)

def hozomon():
    with group('22  /  Hōzōmon'):
        m=Mesh()
        for i in range(3):
            m.box((0,0,.56+.19*i),(28.34-i*.65,15.3-i*.84,.39),'stone' if i!=1 else 'bronze')
        m.box((0,0,1.02),(26.63,13.73,.25),'basalt')
        m.finish('Granite courses',bevel=.029)
        for s in (-1,1):
            m=Mesh()
            # Painted statues are represented by the paired brass guardian mechanisms.
            for y in (-4.28,0,4.28):
                for x in (2.753,7.32,12.08):
                    x*=s
                    m.cyl((x,y,4.41),.377,6.87,'red',24)
                    m.cyl((x,y,1.55),.459,.832,'black',24)
                    m.cyl((x,y,1.229),.532,.187,'brass',24)
                    for z in (1.927,2.099,5.892,6.47):
                        m.cyl((x,y,z),.411,.089,'gold',24)
                    for j in range(4):
                        m.box((x,y,6.58+j*.278),(1.01+j*.43,1.07+j*.43,.244),'ivory' if j==1 else 'red')
                        m.box((x,y,6.682+j*.278),(.686+j*.39,1.53+j*.48,.1),'wood')
                    m.rod((x,y-.273,5.946),(x,y-1.44,7.33),.13,'brass',10)
            m.box((9.77*s,.72,4.15),(4.27,6.87,6.06),'lacquer')
            for k in range(10):
                m.cyl(((7.74+.454*k)*s,-4.17,4.15),.095,5.99,'red',10)
            for z in (1.71,3.11,5.12,6.59):
                m.box((9.73*s,-4.18,z),(4.86,.182,.18),'red')
            m.finish('Vermilion columns and tokyō brackets',bevel=.016,segments=1)
            with group(parent=empty('Guardian bearing',(9.69*s,-3.75,4.33),(pi/2,0,0))):
                wheel('Gate winch',(0,0,0),1.932,28,drive=lambda f:s*2.12*ease((f-8)/62),mat='brass',h=.28)
            # Pair of openwork gilt bronze lanterns
            m=Mesh()
            x=5.08*s
            m.cyl((x,-3.63,6.42),.091,1.82,'brass',12)
            m.cyl((x,-3.63,5.13),.657,1.23,'black',6,.87)
            for j in range(6):
                a=tau*j/6
                m.rod(pt(.659,a,4.52,x,-3.63),pt(.876,a,5.74,x,-3.63),.047,'gold',8)
                m.ball(pt(.87,a,5.76,x,-3.63),.097,'gold',9,6)
            for t in (0,.25,.5,.75,1):
                m.cyl((x,-3.63,4.52+1.22*t),.714+.209*t,.064,'bronze' if t in (.25,.75) else 'gold',6)
            m.cyl((x,-3.63,5.99),1.087,.516,'brass',6,.28)
            m.cyl((x,-3.63,4.3),.272,.4,'gold',6,.865)
            m.ball((x,-3.63,4.04),.195,'brass',10)
            m.finish('Bronze tōrō')
        m=Mesh()
        for y in (-4.28,0,4.28):
            m.box((0,y,6.51),(25.83,.491,.354),'red')
            m.box((0,y,7.38),(27.36,1.21,.627),'red')
            m.box((0,y,7.78),(27.61,1.32,.197),'gold')
        m.box((0,0,7.94),(25.28,10.81,.47),'wood')
        for j in range(41):
            x=(j-20)*.651
            m.box((x,0,7.721),(.277,12.57,.388),'red')
            for s in (-1,1):
                m.box((x,s*6.25,7.714),(.282,.173,.397),'ivory')
        m.finish('Crossbeams and mortised red soffit',bevel=.019,segments=1)
        lantern()
        roof('Lower canopy',(0,0,8.27),30.24,16.66,3.37,frame='red',curve=.389,fold=(11,49))
        with group(parent=empty('Upper treasury',(0,0,10.83))) as upper:
            m=Mesh()
            for j in range(3):m.box((0,0,-.42+j*.28),(24.13+j*.82,10.79+j*.71,.28),('wood','gold','red')[j])
            m.box((0,0,2.084),(21.8,8.65,4.06),'ivory')
            colonnade(m,.25,4.65,22.84,9.12,7,balcony=True)
            for j in range(-3,4):
                m.box((j*3.252,-4.46,2.36),(2.93,.354,3.87),'lacquer')
                for k in range(-3,4):
                    m.box((j*3.252+k*.398,-4.679,2.35),(.147,.143,3.69),'red')
            for y in (-4.76,4.76):
                for j in range(-18,19):m.box((j*.65,y,4.66),(.36,4.17,.376),'red')
            m.box((0,0,4.928),(24.42,11.94,.6),'wood')
            for j in (-1,1):piston(m,(j*4.2,0,5.18),.565,5.85,'brass')
            m.finish('Treasury, shutters and crown')
            kanban((0,-5.26,2.71),10.221,2.16,'ASAKUSA','black','gold',vertical=False)
            for d in (-1,1):kanban((d*9.92,-5.14,2.54),1.636,3.26,'浅草','black','ivory')
            roof('Treasure roof',(0,0,5.08),31.46,18.5,5.4,frame='red',curve=.334,open_at=(55,96,1.13))
            stroke(upper,2.43,26,70,snap=.014)
        # A passing lattice echoes the last door of the Chūō–Sōbu train.
        m=Mesh()
        for j in range(19):
            m.box((.47*j-4.23,0,0),(.311,.142,5.59),'ebony' if j%4 else 'red')
            m.box((.47*j-4.23,-.083,0),(.043,.072,5.6),'gold')
        for z in (-.64,.78):
            m.box((0,-.157,z),(8.97,.203,.189),'brass')
        lattice=m.finish('Sliding lattice',(.28,-8.55,5.1),bevel=.023)
        motion(lattice,'location',[(-6,3.41),(1,.29),(6,-2.61),(16,-9.04),(31,-17.53),(66,-38.89)],0)

def great_hall():
    with group('23  /  Kannondō',empty('Main Hall',(0,89,.12))):
        m=Mesh()
        for i in range(9):
            m.box((0,-3.16,.43+i*.356),(51.33-i*.716,52.73-i*1.029,.614),'stone' if i%3 else 'basalt')
        for i in range(16):
            m.box((0,-33.68+i*.643,.45+i*.19),(26.81,2.12,.28),'ivory' if i%5 else 'stone')
        for k in (-1,0,1):
            m.rod((12.68*k,-34.23,1.96),(12.68*k,-23.67,4.96),.145,'brass',10)
            for j in range(6):m.cyl((k*12.68,-34.1+j*2.13,1.16+j*.61),.14,1.72,'red',9)
        m.finish('Broad stone staircase')
        with group(parent=empty('Sanctuary rack',(0,0,3.38))) as hall:
            m=Mesh()
            m.box((0,1.25,5.86),(33.62,29.81,11.76),'red')
            m.box((0,0,11.26),(40.36,39.18,.754),'wood')
            for j in range(-3,4):
                m.box((j*4.724,-13.73,4.128),(4.226,.342,7.68),'ebony')
                for i in range(-4,5):
                    m.box((j*4.724+.471*i,-13.94,4.13),(.136,.136,7.66),'gold' if abs(i)==4 else 'red')
            colonnade(m,0,11.28,38.8,37.11,9,balcony=True)
            for j in (-1,1):
                m.box((j*12.22,0,13.234),(1.12,17.2,5),'wood')
                m.box((j*3.871,0,14.134),(2.92,25,6),'red')
            m.ball((0,-18.66,5.4),2.47,'red',18,12,sz=(2.24,2.24,3.14))
            m.cyl((0,-18.67,2.64),1.68,.65,'brass',16)
            m.cyl((0,-18.67,8.88),1.54,2.38,'brass',16)
            m.finish('The five bays',bevel=.047,segments=1)
            roof('Copper tiled sanctuary',(0,0,11.95),52.22,45.6,14.27,tiles='slate',frame='red',gables=True,fold=(62,103),curve=.199)
            kanban((0,-19.73,9.27),6.82,2.259,'浅草寺','black','gold',vertical=False)
            stroke(hall,9.22,53,108,snap=.011)

def tower():
    with group('24  /  Five-storeyed pagoda',empty('Gojū-no-tō',(-58.22,13.46,0))):
        m=Mesh()
        m.box((0,0,2.77),(31.1,32.77,5.28),'basalt')
        for j in range(5):
            m.box((0,0,4.82+.29*j),(31.33-.413*j,33.08-.414*j,.321),'stone' if j!=3 else 'bronze')
        for s in (-1,1):
            for j in range(-5,6):
                m.box((j*2.68,s*16.12,2.59),(2.49,.71,4.41),'stone')
                m.box((j*2.68,s*16.49,2.18),(1.98,.06,3.26),'steel')
                if j%2==0:
                    m.box((s*15.2,j*2.68,2.61),(.84,4.93,4.32),'wood')
                    m.box((s*15.62,j*2.68,2.66),(.17,4.4,3.63),'lacquer')
        m.finish('Reliquary • granite plinth',bevel=.04,segments=1)
        cassette('Pagoda drive',(0,0,5.61),10.73,68,0,108,201,pi*.5,True)
        m=Mesh()
        m.cyl((0,0,7.29),8.6,1.844,'lacquer',32)
        for j in range(4):
            m.cyl((0,0,7.95+.176*j),8.81-.37*j,.181,'gold' if j==1 else 'black',32)
        m.finish('Carrier')
        # Each successive storey is mounted on a smaller central sleeve.
        parent=D.parent
        for i in range(5):
            f=104+13*i
            w=17.64-i*1.13
            h=6.175 if i else 7.56
            with group(parent=empty('Storey %d'%(i+1),(0,0,8.44 if i==0 else 7.56 if i==1 else 6.175),parent=parent)) as level:
                parent=level
                m=Mesh()
                m.cyl((0,0,(h-1.26)/2),1.51-.191*i,h+4.7,'brass',16)
                m.box((0,0,h*.551),(w*.545,w*.545,h*.92),'lacquer')
                m.box((0,0,.13),(w*.717,w*.717,.41),'red')
                for d in range(4):
                    a=pi*d*.5
                    for b in (-1,0,1):
                        p=(*rotate(b*w*.169,-w*.272,a),h*.513)
                        m.box(p,(w*.137,.19,h*.731),'ivory' if b==0 else 'wood',a)
                        for j in range(-2,3):
                            x,y=rotate(b*w*.169+j*w*.025,-w*.283,a)
                            m.box((x,y,h*.52),(.098,.183,h*.72),'red',a)
                    for j in range(-6,7):
                        x,y=rotate(j*w*.05,-w*.334,a)
                        m.box((x,y,h*.813),(.31,w*.23,.351),'red',a)
                        if j%2==0:
                            m.beam((x,y,h*.778),(*rotate(j*w*.065,-w*.485,a),h*.883+.64*(abs(j)/6)**2),.177,.22,'brass')
                colonnade(m,.23,h*.85,w*.601,w*.601,4,balcony=True)
                m.finish('Lattices and balcony  /  %02d'%(i+1))
                # Nesting skirts travel with the storeys. The crown opens last.
                roof('Pagoda  /  '+str(i+1),(0,0,h*.932),w,w,3.4-i*.123,frame='red',fold=(f+12,f+35),
                     open_at=(f+13,f+43,.98) if i==4 else None,curve=.366)
                if i:
                    stroke(level,(7.56 if i==1 else 6.175)-2.16,f,f+37,snap=.024)
                else:stroke(level,6.61,f,f+39,snap=.023)
        with group(parent=empty('Gilt sōrin',(0,0,8.39),parent=parent)) as finial:
            m=Mesh()
            m.cyl((0,0,5.683),.359,11.52,'brass',20,.119)
            m.cyl((0,0,.413),1.449,.99,'bronze',16,.721)
            m.cyl((0,0,.955),.752,.27,'gold',36,1.193)
            m.cyl((0,0,1.235),1.227,.356,'brass',36,.654)
            m.ball((0,0,1.66),.717,'gold',28,13)
            for k in range(9):
                z=2.04+k*.753
                rad=1.421-k*.0834
                m.wire((0,0,z),rad,.111,'gold',44,8)
                for j in range(8):
                    m.rod((0,0,z-.134),pt(rad,j*pi/4,z),.061,'brass',7)
            for j in range(8):
                a=j*pi/4
                m.rod(pt(1.427,a,2.07),pt(.749,a,8.05),.042,'bronze',6)
                m.rod(pt(1.261,a,1.949),pt(.374,a,1.15),.103,'gold',8)
                x,y=rotate(.186,0,a)
                m.panel([(x,y,8.38),pt(.641,a,9.72),pt(.257,a,9.96),pt(.437,a,10.54),(x,y,10.88)],'brass')
            m.ball((0,0,11.37),.379,'gold',20,10)
            m.cyl((0,0,11.97),.293,.869,'gold',16,.016)
            m.finish('Nine circles and water flame')
            stroke(finial,10.995,185,216,snap=.013)

def grounds():
    with group('20  /  Precinct'):
        rng=random.Random(2196)
        m=Mesh()
        m.box((-14,38,.129),(128,157,.407),'basalt')
        m.box((-14,38,.381),(127.2,156.22,.13),'stone')
        for i in range(-4,5):
            for j in range(-17,31):
                m.box((i*2.19,1.936*j,.499),(2.162,1.914,.114),'ivory' if abs(i)==4 else ('stone' if (i+j)%3 else 'basalt'))
        for d in (-1,1):
            m.box((d*10.46,3,.548),(.152,116,.215),'bronze')
            for y in (26.4,45.6):
                x=9.78*d
                m.box((x,y,2.1),(6.31,13.51,3.64),'wood')
                m.box((x,y,1.82),(6.61,13.12,1.94),'lacquer')
                m.box((x,y,3.61),(7.27,14.46,.331),'gold')
                for k in range(-4,5):
                    m.cyl((x-3.16*d,y+k*1.45,2.35),.123,3.78,'red',10)
                    m.ball((x-3.53*d,y+k*1.45,3.17),.228,'light',8,5)
                with group(parent=empty('Fortune stall',(x,y,3.973),pi/2)):
                    roof('Daily fortunes',(0,0,0),15.81,8.051,2.66,quality=0)
            for j in range(9):
                x=11.41*d
                y=-11.27-3.7*j
                m.cyl((x,y,2.48),.164,4.74,'red',9)
                m.cyl((x,y,1.19),.279,1.36,'brass',9)
                m.cyl((x,y,4.73),.448,1.267,'red',16)
                for z in (4.16,5.29):m.cyl((x,y,z),.461,.131,'gold',16)
                m.cyl((x,y,5.64),.812,.539,'slate',8,.112)
            for j in range(6):
                x=24.1*d
                y=-15.18-j*6.62
                m.box((x,y,2.69),(13.69,6.52,4.88),'wood' if j%3 else 'red')
                m.box((x,y,5.344),(14.81,6.61,.94),'jade' if j%3 else 'slate')
                m.box((x,y,3.56),(16.49,6.36,.564),'red' if j%2 else 'ivory')
        m.finish('Cut stone, red shops and offering stalls')
        for x0,y0,w,d,n in ((-24,37,12,46,13),(35,25,28,57,22),(-47,-14,32,16,9),(-57.1,62,35,38,21),(29,-15,9,19,6),(-88,23,18,54,20)):
            for j in range(n):
                x,y=x0+rng.uniform(-w*.5,w*.5),y0+rng.uniform(-d*.5,d*.5)
                pine(m,(x,y,.39),rng.uniform(6.81,14.4),rng.randint(50,1800),True,j%6==0)
        for j in range(49):
            x=rng.uniform(-115,48)
            y=rng.uniform(94,142) if x<-35 else rng.uniform(121,145)
            pine(m,(x,y,.33),rng.uniform(8.75,15.4),rng.randint(30,10040),False,j%7==0)
        for j in range(28):
            x,y=rng.uniform(-87,-43),rng.uniform(50,93)
            h=rng.uniform(4.7,11.56)
            for k in range(2):
                m.cyl((x,y,h*.11),h*(.44-.09*k),h*(.13+.043*k),'basalt' if not k else 'moss',10)
            pine(m,(x,y,1),h,rng.randint(500,14000),False,j%5==0)
        m.finish('Copper and malachite grove')
        for x,y,a,n in [(-36.4,93,pi*.5,21),(35.1,90,pi*.5,19),(-4,123,0,31),(-52,109,0,8)]:
            with group(parent=empty('Flanking corridors',(x,y,.27),a)):
                m.box((0,0,2.13),(2.62*n,4.24,4.27),'ivory')
                m.box((0,0,4.584),(2.64*n,6.77,.991),'slate')
                m.box((0,0,5.34),(2.57*n,4.27,.57),'slate')
                m.box((0,0,5.89),(2.54*n,1.61,.72),'brass')
                for i in range(n):
                    xx=2.62*(i-.5*(n-1))
                    m.box((xx,0,2.133),(.41,4.72,4.17),'red')
                    m.box((xx,-2.482,3.35),(.61,.573,.736),'light' if i%5==0 else 'red')
                m.finish('Garden gallery')
        for s in (-1,1):
            for j in range(46):
                x=s*rng.uniform(.83,4.45)
                y=rng.uniform(7,51)
                if (20<y<43 and abs(x)<3.68) or 28<y<37:continue
                height=rng.uniform(.85,1.075)
                m.cyl((x,y,.587),.307,.09,'brass',9)
                m.cyl((x,y,.55+.43*height),.165,.834*height,'wood',8)
                m.cyl((x,y,.55+.88*height),.363,.873*height,rng.choice(('ink','red','jade','brass','ivory','bronze','black')),8,.203)
                m.ball((x,y,.55+height*1.55),.245,'gold' if j%3 else 'wood',8,5)
            line=m.finish('Pilgrims')
            motion(line,'location',[(f,s*.044*(f-118)) for f in (-10,24,140,200,253)],1)
        for x,y,w,d in [(-56,36,42,6.7),(-36,15,6.19,41),(-61,-4.2,39,6.33),(-80.6,16.61,6.2,47)]:
            m.box((x,y,2.235),(w,d,3.88),'wood')
            m.box((x,y,4.533),(w+1.72,d+1.72,1.14),'slate')
            n=int(max(w,d)/2.7)
            for j in range(n):
                u=j/n-.5
                m.box((x+(u*w if w>d else .49*w),y+(u*d if w<d else -.49*d),2.18),(.54,.54,3.919),'red')
        m.finish('Pagoda walls')
        with group(parent=empty('Incense burner',(0,33.58,.799))):
            m=Mesh()
            colonnade(m,0,4.57,4.99,4.99,2,'wood')
            m.cyl((0,0,.69),1.19,1.43,'jade',24)
            m.cyl((0,0,1.64),1.22,.496,'brass',24,1.76)
            m.cyl((0,0,1.997),1.77,.299,'jade',24)
            m.finish('Incense burner')
            roof('Smoke pavilion',(0,0,4.6),8.36,8.36,3.68,tiles='jade',quality=0)
def build():
    from windows import engrave
    engrave()
    material('washi','Paper • washi','C12A16',.053,.551,'Grit',.063,.061,.161,light=.197)
    atelier(-21,world=.443,key=113,fill=44,rim=99,exposure=-.328,mist=(.615,1.71,.35),tint='A5B9BA',aim=(-.181,.117,.157))
    with group('00  /  Photography'):
        area('Lantern bounce',(-.093,-.157,.049),(0,-.024,.041),.126,.464,'FFCA87',.147)
        area('Glint',(-.167,.021,.584),(-.466,.139,.318),.21,4.261,'FFE7AD',.54)
    keep=box(-91,-52,45,123)
    town((573271561,173154770,675582837,91008673,675582836),None,keep,keep,trees=True,density=.68,high_count=27,mid_count=148)
    with group(parent=empty('Temple axis',(0,0,0),TURN)):
        grounds()
        great_hall()
        tower()
        hozomon()
    cam('10  /  The treasure gate',[
        (1,loc(-.151,-10.78,5.077),loc(-.166,-4.975,5.083),39,44,1,0),
        (17,loc(.71,-15.27,4.54),loc(.05,-5.583,4.814),41,36,1,-.46),
        (39,loc(3.71,-37.71,5.11),loc(0,-2.11,7.471),40,14.3,.927,-.34),
        (70,loc(2.81,-68.6,9.26),loc(0,0,12.83),39.11,10.1,.976,.36),
        (100,loc(-5.7,-72.22,26.32),loc(-2,5.13,11.86),43,7.2,.974,.58),
        (133,loc(-17.94,-82.74,64.08),loc(-26.06,24.32,15.67),32,7.5,1.07,.66),
        (165,loc(-23.15,-80.6,67.38),loc(-45.62,20.38,26.31),34,7.8,.983,1.14),
        (199,loc(-19.44,-66.07,53.71),loc(-56.53,14.37,34.26),32.34,5.6,.987,.21),
        (218,loc(-17.4,-48.63,48.12),loc(-58.22,13.46,39.36),35,7.1,1,0),
        (240,loc(-40.69,-.696,52.04),loc(-58.22,13.46,48.33),48,16,.976,0)])
