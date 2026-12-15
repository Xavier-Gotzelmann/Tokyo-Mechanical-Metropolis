"""Small moving details for the rail corridor and the tidal basin."""
from mechanisms import *
def train(name,pos,angle,length,cars,travel,start,end,w=3.18,h=3.72,accent='brass',trim='ivory',high=False):
    with group(parent=empty(name,pos,angle)) as route:
        with group(parent=empty('Rail carriages')) as consist:
            m=Mesh()
            for i in range(cars):
                x=(i-(cars-1)/2)*length
                m.box((x,0,.21*h),(length*.982,w,.36*h),'steel')
                m.box((x,0,.60*h),(length*.974,w,h*.71),trim)
                m.box((x,0,.97*h),(length*.966,w*.96,h*.085),'nickel')
                m.box((x,0,1.06*h),(length*.44,w*.64,.106*h),'steel')
                for d in (-1,1):
                    m.box((x,d*w*.506,.39*h),(length*.968,.054,h*.135),accent)
                    for j in range(9):
                        u=x+length*(j-4)/9.5
                        door=j in (1,4,7)
                        if door:
                            m.box((u,d*w*.514,h*.574),(.089*length,.07,h*.68),'nickel')
                            m.box((u,d*w*.543,h*.57),(.005*length,.045,h*.66),'black')
                        m.box((u,d*w*(.532 if door else .51),h*.655),(.071*length,.078,h*(.285 if door else .35)),'glass' if i%2 or j!=5 else 'light')
                        if high:
                            m.box((u,d*w*.53,h*.85),(.075*length,.035,h*.022),'black')
                    m.box((x+d*length*.49,0,h*.69),(.056,w*.88,h*.40),'glass')
                    for sign in (-1,1):
                        m.ball((x+d*length*.497,sign*w*.35,h*.39),h*.053,'light' if d==1 else 'ruby',10,6)
                    for k in (-1,1):
                        xx=x+length*(d*.31+k*.063)
                        m.rod((xx,-w*.52,.16*h),(xx,w*.52,.16*h),h*.16,'black',12)
                if i: m.box((x-length*.5,0,h*.5),(.044*length,w*.86,.7*h),'black')
            m.finish('Cars, bogies and contact gear',bevel=.019 if high else 0,segments=1)
            motion(consist,'location',[(mix(start,end,i/12),travel*(i/12-.5)) for i in range(-1,14)],0)
    return route
def launch(x,y,z,a,distance):
    with group(parent=empty('Tide launch',(x,y,z),a)):
        m=Mesh()
        shape=[(-18,-5),(6,-5),(12,-3.6),(18,0),(12,3.6),(6,5),(-18,5)]
        m.poly([shape],-.77,2.3,'lacquer','wood')
        m.poly([[(u*1.02,v*1.04) for u,v in shape]],2.3,2.9,'gold','ivory')
        m.box((0,0,4.3),(20,7,3.2),'ivory')
        m.box((1,0,5.8),(17,7.4,1.59),'glass')
        m.box((0,0,6.73),(21,8,.48),'copper')
        m.cyl((-7,0,7.4),1.7,2.65,'steel',16)
        m.cyl((3,0,9.18),.21,5.5,'brass',8)
        m.ball((3,0,12),.55,'ruby')
        for i in (-1,1):
            for j in range(8):m.box((j*2.3-7.23,i*3.74,5.8),(.37,.35,1.65),'brass')
            for j in range(3):
                m.beam((-15,i*(3.7+.86*j),.21),(-59+8*j,i*(10+3*j),.21),.48,.19,'gold' if j==0 else 'jade')
        obj=m.finish('Pilot boat and engraved wake',bevel=.045,segments=1)
        turnangle=.04
        motion(obj,'location',[(mix(1,D.n,i/10),distance*(i/10-.5)) for i in range(-1,12)],0)
