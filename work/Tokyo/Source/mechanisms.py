"""Clockwork, chapter rings, engraved cartouches, slide bearings and register marks."""
from choreography import *
def involute(n,r,fine=True):
    mod=2*r/n
    base=r*cos(radians(20))
    root=r-1.21*mod
    tip=r+.974*mod
    def flank(rad):
        a=math.acos(min(1,base/rad))
        return (pi*.5-.045)/n+(math.tan(radians(20))-radians(20))-(math.tan(a)-a)
    first=max(base,root+mod*.12)
    steps=[mix(first,tip,t) for t in ((0,.29,.56,.8,1) if fine else (0,.51,1))]
    outline=[]
    for i in range(n):
        phi=tau*i/n
        outline.append(pt(root,phi-pi/n))
        outline.append(pt(root,phi-flank(first)-.075/n))
        for u in steps:outline.append(pt(u,phi-flank(u)))
        for u in steps[::-1]:outline.append(pt(u,phi+flank(u)))
        outline.append(pt(root,phi+flank(first)+.075/n))
    return outline
def screw(m,p,r,mat='nickel',a=0,hi=True):
    x,y,z=p
    m.cyl((x,y,z+.085*r),r*1.2,.17*r,'black',16 if hi else 8)
    m.cyl((x,y,z+.33*r),r,.38*r,mat,20 if hi else 8,r*.88)
    m.box((x,y,z+.525*r),(r*1.56,r*.205,r*.039),'ink',a)
    if hi:m.ring((x,y,z+.17*r),r*1.12,r*.11,r*.1,'pin',24)
def bearing(m,x,y,z,r,accent='gold',hi=True):
    n=64 if hi else 24
    for t,w,h,mat in ((0,1,.25,'bronze'),(.25,.91,.17,accent),(.42,.8,.17,'black'),(.59,.68,.13,'brass'),(.72,.52,.19,'steel')):
        m.cyl((x,y,z+(t+h*.5)*r),r*w,r*h,mat,n)
    m.ring((x,y,z+r*.73),r*.61,r*.067,r*.055,'pin',n)
    m.cyl((x,y,z+1.00*r),r*.42,r*.18,accent,6,a=.1,sm=False)
    screw(m,(x,y,z+1.09*r),.23*r,'steel',.6,hi)
    if hi:
        m.wire((x,y,z+.39*r),.88*r,.027*r,'gold',64)
        m.ring((x,y,z+.92*r),r*.48,.032*r,.03*r,'nickel',52)
def chapter(m,p,r,n,tick,mat='gold',period=5,arc=tau,a=0,height=None):
    x,y,z=p
    h=height or tick*.079
    for i in range(n):
        long=i%period==0
        length=tick*(1.0 if long else .44)
        ang=a+arc*i/n
        width=min(tick*(.153 if long else .078),r*arc/n*.47)
        m.box(pt(r-length*.5,ang,z,x,y),(length,width,h),mat,ang)
def mon(m,p,r,mat='gold',base='red',rays=12):
    x,y,z=p
    if base:
        m.cyl((x,y,z),r,.062*r,base,80)
    m.ring((x,y,z+.042*r),r*.912,.034*r,.036*r,mat,80)
    for j in range(rays):
        ang=tau*j/rays
        def v(rad,shift):return pt(r*rad,ang+shift,0,x,y)
        m.poly([[v(.249,-.142),v(.674,-.137),v(.842,0),v(.674,.137),v(.249,.142),v(.346,0)]],z+.031*r,z+.060*r,mat)
    m.cyl((x,y,z+.051*r),r*.166,r*.04,mat,32)
def wheel(name,pos,r,n,angle=0,drive=None,mat='brass',arms=6,h=None,hi=True,boss=True,marks=True):
    """Spur wheel defined at pitch radius. Driver is a shared frame/angle function."""
    x,y,z=pos
    m=Mesh()
    mod=2*r/n
    h=h or min(r*.17,mod*2.4)
    ri=r-max(2.6*mod,r*.166)
    ri=max(r*.525,ri)
    rim=r-1.23*mod
    inside=radial(max(n*2,64),ri)
    m.poly([involute(n,r,hi),inside],-h*.5,h*.5,mat)
    fillet=min(.037*mod,.038*h)
    o=m.finish(name,pos,angle,bevel=fillet if hi else 0,segments=2)
    with group(parent=o):
        m=Mesh()
        m.ring((0,0,0),ri-.009*r,.048*r,h*.81,'bronze',max(60,n*2),edge=.004*r)
        m.ring((0,0,h*.42),ri-.025*r,.028*r,h*.17,'gold',max(60,n*2),edge=.003*r)
        m.ring((0,0,h*.501),ri+(rim-ri)*.58,(rim-ri)*.41,.022*h,'bronze',max(60,n*2))
        m.ring((0,0,h*.526),ri+(rim-ri)*.63,(rim-ri)*.057,.029*h,'pin',max(60,n*2))
        m.cyl((0,0,0),r*.255,h*1.18,mat,56)
        for j in range(arms):
            a=tau*j/arms
            points=[]
            for cr,side in ((.18,-.106),(.28,-.086),(.41,-.052),(.62,-.054),(.78,-.085),(.84,-.133),
                    (.84,.133),(.78,.085),(.62,.054),(.41,.052),(.28,.086),(.18,.106)):
                u=(cr-.18)/.66
                v=rotate(r*mix(.18,ri/r+.012,u),side*r,a)
                points.append(v)
            m.poly([points],-h*.35,h*.35,mat)
            if hi:
                polarbox(m,0,0,h*.368,(ri+r*.24)*.5,a,ri-r*.24,r*.062,h*.05,'bronze')
                polarbox(m,0,0,h*.401,(ri+r*.24)*.5,a,ri-r*.25,r*.012,h*.028,'gold')
                screw(m,pt(ri+(rim-ri)*.38,a,h*.546),min(r*.022,(rim-ri)*.27),'nickel',a+.76,True)
            if marks:
                for side in (-1,1):
                    polarbox(m,0,0,h*.52,ri+(rim-ri)*.24,a+side*.097,(rim-ri)*.38,r*.013,h*.043,'gold')
        if marks:
            a=pi/arms
            polarbox(m,0,0,h*.541,ri+(rim-ri)*.51,a,(rim-ri)*.88,.082*r,h*.067,'red')
        if boss:
            bearing(m,0,0,h*.58,r*.243,'copper' if mat=='brass' else 'gold',hi)
        else:
            m.ring((0,0,h*.63),r*.19,r*.086,h*.22,'steel',48)
        m.finish('Hub, webs and index  •  %dT'%n,bevel=min(h*.012,r*.0016) if hi else 0,segments=1)
    if drive is not None:
        motion(o,'rotation_euler',[(f,angle+drive(f)) for f in range(-2,D.n+6,4)],2)
    return o
def mesh_angle(axis,n1,n2,angle=0):return axis+pi+pi/n2-(angle-axis)*n1/n2
def cassette(name,p,r,n=52,travel=0,start=2,end=None,angle=1.3,hi=True,mat='brass'):
    """Recessed turntable with a fixed register, spur ring, retaining clips and axle."""
    end=end or D.n
    with group(parent=empty(name,p)) as carrier:
        m=Mesh()
        m.cyl((0,0,-r*.077),r*1.22,r*.14,'black',96)
        m.ring((0,0,.016*r),r*1.145,r*.14,r*.13,'bronze',96,edge=.02*r)
        m.ring((0,0,.087*r),r*1.15,r*.115,r*.024,'steel',96,edge=.005*r)
        m.ring((0,0,.098*r),r*1.094,r*.018,r*.018,'gold',96)
        m.ring((0,0,.098*r),r*1.2,r*.02,r*.013,'brass',96)
        m.cyl((0,0,r*.048),r*.724,r*.1,'bronze',64)
        m.ring((0,0,r*.1),r*.56,r*.29,r*.072,'black',80)
        chapter(m,(0,0,r*.11),r*1.186,120,.073*r,period=5)
        for i in range(8):
            a=tau*i/8
            screw(m,pt(r*1.25,a,-.01*r),r*.04,'brass',a+.32,hi)
            polarbox(m,0,0,-.052*r,1.21*r,a,.23*r,.15*r,.1*r,'steel')
        m.finish('Fixed azimuth scale')
        # An independent grooved lid masks the web centre while preserving the toothed annulus.
        drive=lambda f: angle*ease((f-start)/max(1,end-start))
        wheel('Driven crown', (0,0,r*.129),r,n,drive=drive,mat=mat,h=.105*r,hi=hi,boss=False)
        if travel:stroke(carrier,travel,start,end)
    return carrier
def piston(m,p,r,h,mat='steel'):
    x,y,z=p
    m.cyl((x,y,z+h*.46),r*.51,h*.92,'nickel',20)
    m.cyl((x,y,z+h*.265),r,h*.53,mat,24)
    for f in (.07,.39,.50,.9):
        m.cyl((x,y,z+h*f),r*(1.09 if f<.8 else .81),h*.059,'brass',24)
    m.cyl((x,y,z+h*.96),r*.96,h*.08,'black',24)
def plaque(title,jp,p,w,a=0,mat='black',letters='gold',height=.212):
    """Two stepped metal borders, a recessed label bed and geometric registration details."""
    with group(parent=empty('Engraving    /    '+title,p,a)) as carrier:
        h=w*height
        m=Mesh()
        def cutcorner(width,thick,z0,z1,material):
            rx,ry=width/2,thick/2
            s=min(ry*.4,w*.019)
            m.poly([[(-rx+s,-ry),(rx-s,-ry),(rx,-ry+s),(rx,ry-s),(rx-s,ry),(-rx+s,ry),(-rx,ry-s),(-rx,-ry+s)]],z0,z1,material)
        cutcorner(w,h,-w*.029,0,'bronze')
        cutcorner(w*.992,h-w*.009,0,w*.006,'gold')
        cutcorner(w*.974,h-w*.024,w*.006,w*.009,mat)
        for i in (-1,1):
            screw(m,(w*.453*i,0,w*.009),w*.01,'gold',i*.6,True)
            m.box((w*.42*i,0,w*.0098),(w*.0016,h*.51,w*.0017),'brass')
        m.finish('Stepped cartouche',bevel=w*.0005,segments=1)
        if jp:
            legend(jp,(0,h*.183,w*.010),min(w*.405,len(jp)*h*.34),letters,spacing=1.21)
        if title:
            legend(title.upper(),(0,-h*.176 if jp else 0,w*.010),min(w*.73,len(title)*w*(.071 if jp else .10)),letters,spacing=1.27)
    return carrier
