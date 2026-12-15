"""Cut enamel signs. Local minus Y points out of the shop."""
from mechanisms import *
def kanban(p,w,h,words,base='red',letters='ivory',a=0,vertical=True,framed=True):
    with group(parent=empty('Sign  /  '+words,p,a)) as sign:
        m=Mesh()
        m.box((0,0,0),(w,.42,h),'bronze')
        m.box((0,-.23,0),(.97*w,.12,h-.15),base)
        thick=min(.12,.034*w)
        if framed:
            for s in (-1,1):
                m.box((s*(w*.5-thick),-.31,0),(thick,.09,h-.08),'gold')
                m.box((0,-.31,s*(h*.5-thick)),(w-.08,.09,thick),'brass')
        m.finish('Recessed enamel',bevel=.028,segments=1)
        if vertical:
            span=min(w*.78,h*.755/len(words))
            for j,c in enumerate(words):
                legend(c,(0,-.304,((len(words)-1)*.5-j)*span*1.12),span*.91,letters,(pi/2,0,0),depth=.014,bevel=.003)
        else:legend(words,(0,-.33,0),min(w*.86,h*len(words)*.71),letters,(pi/2,0,0),spacing=1.13,depth=.009)
    return sign
def rising_sun(p,w,h):
    """A folding picture of Fuji in precious metal marquetry."""
    with group(parent=empty('The picture window',p,(pi*.5,0,0))) as art:
        m=Mesh()
        def box2(x,y,d,sx,sy,sz,mat):m.box((x*w,y*h,d),(sx*w,sy*h,sz),mat)
        box2(0,0,0,1,1,.44,'brass')
        box2(0,0,.24,.971,.962,.12,'jade')
        for i in range(12):
            y=(i-5.5)*.075
            box2(0,y,.303,.954,.004,.027,'gold')
        m.cyl((w*.136,h*.097,.353),min(w,h)*.235,.095,'red',76)
        m.ring((w*.136,h*.097,.406),min(w,h)*.235,.12,.07,'gold',76)
        def silhouette(pts,z,mat):
            m.poly([[(x*w,y*h) for x,y in pts]],z-.042,z,mat)
        silhouette([(-.485,-.38),(-.485,-.205),(-.31,-.063),(-.113,.28),(-.02,.286),(.211,-.097),(.485,-.31),(.485,-.38)],.463,'steel')
        silhouette([(-.265,.019),(-.113,.28),(-.02,.286),(.144,.017),(.008,.126),(.051,.023),(-.054,.125),(-.085,.03),(-.123,.146),(-.207,.033),(-.181,.112)],.514,'ivory')
        silhouette([(-.485,-.308),(-.337,-.193),(-.236,-.25),(-.104,-.161),(.12,-.243),(.234,-.226),(.477,-.121),(.477,-.464),(-.485,-.464)],.553,'bronze')
        for j in range(6):
            for i in range(7):
                cx=(i-3)*.128
                m.ring((cx*w,(-.456+.022*j)*h,.571),w*.063,w*.005,.032,'gold',12,0,pi)
        for x,y,size in ((-.30,.24,.218),(-.35,.19,.231),(.316,.02,.18),(.36,.08,.16)):
            box2(x,y,.604,size,.017,.06,'ivory')
        m.finish('Mountain inlay')
    return art
