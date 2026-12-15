"""The last frame of the instrument. The rosette is the same part as on the first wheel."""
from architecture import *
from photography import area,atelier
from finishes import material

def parts():
    with group('10  /  Ebony lid'):
        m=Mesh()
        m.box((0,0,-6.7),(238,186,5.52),'ebony')
        m.cyl((0,0,-3.29),77,2.34,'black',240)
        m.ring((0,0,-1.91),68,3.62,1.99,'brass',240,edge=.21)
        for j in range(14):
            m.ring((0,0,-1.81),54+j*.803,.147,.142,'bronze',288)
        m.finish('Bed of the instrument')
        for i in range(8):
            a=(i+.5)*pi/4
            n=38 if i%2==0 else 32
            r=49.1*n/160
            wheel('Rim transmission',pt(49.1+r,a,-.29),r,n,angle=mesh_angle(a,160,n),drive=lambda f,n=n:-160/n*(.00126*f-.302*ease(f/58)),mat='bronze',hi=True)
        wheel('Keeper ring',(0,0,-.16),49.1,160,drive=lambda f:.00126*f-.302*ease(f/58),mat='brass',arms=12,h=1.49,hi=True,boss=False)
        m=Mesh()
        m.cyl((0,0,-.41),46.74,3.337,'ink',288)
        for r,w,h,z,c in [(46.49,.622,.383,1.27,'gold'),(45.58,.971,.421,1.246,'bronze'),(45,.167,.343,1.349,'gold'),(43.39,2.69,.36,1.271,'black'),(42.06,.081,.225,1.471,'brass'),(41.63,.186,.188,1.441,'gold')]:
            m.ring((0,0,z),r,w,h,c,288,edge=.023)
        m.cyl((0,0,1.42),41.54,.72,'raden',288)
        m.finish('Black lacquer and gold lip')
        m=Mesh()
        chapter(m,(0,0,1.496),44.56,360,2.047,'gold',period=10)
        for i in range(36):
            a=tau*i/36
            m.ball(pt(42.61,a,1.571),.16,'ruby' if i%3==0 else 'brass',12,6)
        index=m.finish('Phase index')
        turn(index,-.55,1,168,linear=True)
        m=Mesh()
        for s in (-1,1):
            for j in (-1,0,1):
                a=pi*.97 if s<0 else pi*.03
                a+=j*.33
                screw(m,pt(45.88,a,1.44),.49,'nickel',a+.71,True)
            for k in range(3):
                m.ring((0,0,1.82),38.94+k*.419,.046,.055,'bronze' if k!=1 else 'brass',240)
        # Fine inlaid arcs. Their line weight is deliberately much lower than the inscription.
        for side in (-1,1):
            for j in range(6):
                x=side*(22.53+j*2.416)
                for k in range(4):
                    a=pi*.298
                    r=5.34-.617*k
                    m.ring((x,13.52+j*.461,1.807),r,.068,.045,'fleck',24,a,pi-2*a)
        m.finish('Rim points and waves')

def inscription():
    with group('20  /  The seal of Tokyo'):
        m=Mesh()
        # Mechanical crest with porcelain kanji on either side.
        y=20.03
        m.cyl((0,y,1.974),4.273,.512,'bronze',128)
        m.ring((0,y,2.17),4.211,.162,.231,'gold',128,edge=.028)
        m.finish('Seal recess')
        m=Mesh()
        mon(m,(0,0,0),3.87,'foil','red')
        crest=m.finish('Twelve-ray sun',(0,y,2.41))
        turn(crest,pi*.5,1,65)
        for s,word in ((-1,'東'),(1,'京')):
            legend(word,(s*8.11,y+.18,1.92),3.9,'foil',depth=.024,bevel=.009)
            m=Mesh()
            m.box((s*16.31,y,1.946),(8.77,.057,.108),'gold')
            m.box((s*21.36,y,1.953),(.626,.626,.11),'foil',pi/4)
            m.finish('Suspension rule')
        # Gold over a deeper bronze cut gives the inscription a shadow with a crisp bevel.
        legend('TOKYO',(0,3.32,2.16),65.61,'bronze',depth=.024,bevel=.012,spacing=1.28)
        legend('TOKYO',(0,3.32,2.842),65.61,'foil',depth=.014,bevel=.0065,spacing=1.28)
        for s in (-1,1):
            m=Mesh()
            m.box((s*14.83,-8.17,1.91),(27.197,.057,.091),'brass')
            m.box((s*29.16,-8.17,1.924),(.399,.399,.11),'gold',pi/4)
            m.box((s*.26,-8.17,1.943),(.587,.587,.11),'gold',pi/4)
            m.finish('Hairlines')
        legend('A MECHANICAL METROPOLIS',(0,-12.88,1.974),50.58,'ivory',depth=.023,bevel=.005,spacing=1.48)
        m=Mesh()
        for i in range(7):
            m.box(((i-3)*.997,-18.9,1.881),(.135,(1.82 if i==3 else 1.19 if i%2 else .62),.124),'red' if i==3 else 'brass')
        m.finish('Seven index lines')

def doors():
    with group('30  /  Pierced shutters'):
        for s in (-1,1):
            with group(parent=empty('Sliding leaf',(s*53.64,0,5.38))) as leaf:
                m=Mesh()
                if s==-1:m.box((-.23,0,-1.04),(1.131,120,.19),'black')
                m.box((s*36,0,-.45),(71.93,120,.89),'ebony')
                m.box((s*35.99,0,.036),(71.89,119,.09),'raden')
                for x,w,z,mat in ((.13,.24,.193,'gold'),(.911,1.34,.11,'black'),(1.642,.163,.236,'brass'),(2.04,.154,.113,'gold'),(8.84,.07,.126,'brass'),(9.33,.34,.172,'bronze')):
                    m.box((s*x,0,z),(w,118,.23),mat)
                for y in range(-48,49,4):
                    m.box((s*.919,y,.269),(.644,.872,.16),'brass',.785398)
                for x,y,r in ((5.34,0,2.71),(5.34,23.1,2.286),(5.34,-23.1,2.286)):
                    m.cyl((s*x,y,.415),r,.68,'bronze',48)
                    m.ring((s*x,y,.818),r*.955,.149,.14,'gold',48)
                    screw(m,(s*x,y,.892),r*.638,'brass',s*.74,True)
                m.finish('Shutter guides and screws',bevel=.026,segments=1)
                m=Mesh()
                for j in range(8):
                    a=-pi/2 if s>0 else pi/2
                    m.ring((0,0,.139),13+j*.76,.084,.11,'brass' if j%3 else 'gold',96,a,pi)
                for j in range(2):
                    for k in range(4):
                        m.ring((0,0,.126),26+j*1.8+k*.36,.039,.072,'bronze',120,a,pi)
                for i in range(46):
                    a=(i+.5)*pi/46+(-pi*.5 if s>0 else pi*.5)
                    polarbox(m,0,0,.194,21.74,a,5.27 if i%3==0 else 3.134,.112,.239,'brass')
                    if i%3==0:m.box(pt(25.1,a,.182),(.47,.47,.171),'gold',a+pi*.25)
                m.finish('Split chapter')
                if D.key=='lid':
                    motion(leaf,'location',[(1,s*65.7),(8,s*52.23),(14,s*30.46),(19,s*7.52),(22,s*.43),(24,s*.062)],0)
                    continue
                motion(leaf,'location',[(1,s*.062),(4,s*.263),(12,s*7.23),(23,s*33.46),(37,s*54.13),(42,s*53.49),(50,s*53.64)],0)

def build():
    material('raden','Night lacquer','091017',.61,.623,'Keyaki',.79,.134,.25,.015)
    material('foil','Kanazawa leaf','FCD392',.74,.294,'Alloy',.173,.076,.208,.107,light=.163)
    material('fleck','Inlay','705639',.66,.36)
    D.materials['raden'].node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.147
    atelier(51,key=68,fill=23,rim=39,world=.281,exposure=-.834,mist=None)
    with group('00  /  Photography'):
        area('Upper sky',(.29,.71,1.39),(.06,0,.02),1.36,15.3,'FFE3B8',.644)
        light=area('Reading left to right',(-.8,.16,.899),(.0,.0,.022), .217,9.9,'FFEDC9',.867)
        motion(light,'location',[(4,-.743),(55,-.147),(98,.39),(165,1.12)],0)
    if D.key=='lid':
        light.animation_data_clear()
        light.location.x=-.752
        doors()
        cam('11b  /  Close the dial',[(1,(.94,-34.89,126.62),(0,0,3.437),52,9.8,1,0),(24,(.73,-27.38,133.5),(0,0,3.13),53,9.5,1,0)])
        return
    parts()
    inscription()
    doors()
    cam('12  /  Tokyo',[
        (1,(.73,-27.38,133.5),(0,0,3.13),53,9.5,1,0),
        (34,(.31,-15.2,164.83),(0,0,2.56),54,7.6,1,0),
        (73,(.03,-6.93,174.88),(0,0,2.19),54,7,1,0),
        (168,(0,-3.42,179.71),(0,0,2.08),54,7,1,0)])
