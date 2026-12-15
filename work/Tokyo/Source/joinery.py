"""Swept ceramic roofs, bracket sets and hand-cut tree silhouettes."""
from mechanisms import *
def roof(name,p,span,depth,rise,tiles='slate',frame='wood',ridge='brass',fold=None,quality=1,curve=.23,gables=False,open_at=None):
    """Hipped roof, nonplanar eaves, hip rolls, round ridge tiles and gilded end caps."""
    with group(parent=empty(name,p)) as obj:
        width=span/2
        length=depth/2
        top=max(.008,(width-length)*.81)
        pitch=min(span,depth)
        thick=.024*pitch
        m=Mesh()
        for s in range(4):
            a=s*pi*.5
            half=width if s%2==0 else length
            reach=length if s%2==0 else width
            c=top if s%2==1 else 0
            e=top if s%2==0 else .001
            # Fold along the horizontal ridge in the two long slopes.
            def point(u,t,dz=0):
                x=u*mix(e,half,t)
                y=-mix(c,reach,t)
                z=rise*(1-t**.79+curve*t**1.8*abs(u)**3.3)+dz
                X,Y=rotate(x,y,a)
                return (X,Y,z)
            rows=7 if quality else 4
            cols=max(7,min(42,round(half*2/(.475 if quality else 1.06))))
            for row in range(rows):
                v=row/rows;w=(row+1)/rows
                for j in range(cols):
                    l=j*2/cols-1
                    r=(j+1)*2/cols-1
                    m.panel([point(l,w),point(r,w),point(r,v),point(l,v)],tiles,True)
                    if quality or j%2==0:
                        m.rod(point(l,v),point(l,w),min(.102,pitch*.0066),tiles if j%7 else 'steel',6,sm=True)
                    if row==0:continue
                    if j==0:
                        m.rod(point(-1,v),point(-1,w),thick*.57,ridge,8)
            # Curved fascia and an under-eave liner with staggered brackets.
            for j in range(cols):
                l=j*2/cols-1;r=(j+1)*2/cols-1
                m.beam(point(l,1,-thick*.59),point(r,1,-thick*.59),thick*.67,thick*1.2,frame)
                m.beam(point(l,1,-thick*1.12),point(r,1,-thick*1.12),thick*.67,thick*.25,ridge)
                m.panel([point(l,1,-thick),point(l,.48,-rise*.37-thick),point(r,.48,-rise*.37-thick),point(r,1,-thick)],frame)
                if quality or j%2==0:
                    m.ball(point(l,1,-thick*.08),thick*.293,ridge if j%5==0 else tiles,7,4)
                    m.beam(point(l,.64,-rise*.277-thick),point(l,1,-thick*.99),thick*.28,thick*.38,'brass' if j%4==0 else frame)
            m.rod(point(-1,.964),point(-1,1.05,thick*1.17),thick*.47,ridge,8,thick*.22)
            m.ball(point(-1,1.05,thick*1.17),thick*.36,'gold',8,5)
            if open_at:
                # Every slope is mounted on a separate ridge axle. The return springs
                # are let into the upper beam. The face travels about that axle.
                start,end,*opt=open_at
                travel=opt[0] if opt else .83
                centre=(*rotate(0,-c,a),rise)
                with group(parent=empty('Ridge axle  /  %d'%s,centre)) as axle:
                    m.finish('Articulated roof  /  '+name,tuple(-b for b in centre))
                    sign=(-1,-1,1,1)[s]
                    hinge(axle,sign*travel,start+(s%2)*4,end+(s%2)*4,s%2,.018)
                    m=Mesh()
                    x,y=rotate(0,-reach*.59,a)
                    for off in (-1,1):
                        u,v=rotate(off*half*.104,0,a)
                        m.beam((u,v,-thick*1.54),(x+u,y+v,-rise*.65-thick*1.54),thick*.61,thick*.57,'brass')
                    m.finish('Eave lever')
                L=max(.137*half,e+thick*.85)
                x,y=rotate(L,0,a)
                m.rod((centre[0]-x,centre[1]-y,rise),(centre[0]+x,centre[1]+y,rise),thick*.89,'bronze',14)
                for d in (-1,1):
                    m.ball((centre[0]+d*x,centre[1]+d*y,rise),thick*.87,'gold',10,6)
                m.finish('Hinge and end stop')
        if top>.12:
            m.rod((-top*1.22,0,rise),(top*1.22,0,rise),thick*.938,tiles,12)
            m.beam((-top*1.21,0,rise+thick*.7),(top*1.21,0,rise+thick*.7),thick,.48*thick,ridge)
            for d in (-1,1):
                m.ball((top*d*1.198,0,rise+thick*.87),thick*.82,'gold',12,7)
                m.rod((d*top*1.21,0,rise),(d*(top*1.18+thick),0,rise+thick*2.6),thick*.65,ridge,10,thick*.22)
        m.finish('Curved eaves  /  '+name)
        if gables:
            m=Mesh()
            for d in (-1,1):
                y=d*length*.84
                ha=width*.39
                peak=rise*.725
                wing=[(-ha,y,0),(0,y,peak),(ha,y,0)]
                m.panel(wing,'ivory')
                for a,b in zip(wing,wing[1:]):
                    m.beam(a,b,thick*1.73,thick*1.78,tiles)
                    m.beam((a[0],a[1]+d*thick,a[2]),(b[0],b[1]+d*thick,b[2]),thick*.31,thick*.48,ridge)
                for j in range(-5,6):
                    x=ha*j/6
                    m.beam((x,y+d*.06,0),(x,y+d*.06,peak*(1-abs(j/6))),thick*.38,thick*.37,frame)
            m.finish('Gable and bargeboard')
        if fold:
            # Two halves of an eave pull out from their fixed tracks.
            for d in (-1,1):
                m=Mesh()
                for j in range(13):
                    u=(j-6)/6
                    z=rise*curve*abs(u)**3.3
                    m.beam((width*u*.81,d*depth*.29,-thick*2.41),(width*u*.93,d*depth*.49,z-thick*1.26),thick*.49,thick*.63,'brass')
                rib=m.finish('Sliding roof braces')
                stroke(rib,d*depth*.14,fold[0],fold[1],1)
    return obj
def colonnade(m,z,h,w,d,columns,mat='red',balcony=False):
    for j in range(4):
        a=pi*j/2
        long,short=(w,d) if j%2==0 else (d,w)
        count=columns if j%2==0 else max(3,round(columns*d/w))
        for k in range(count):
            u=k/count-.5
            x,y=rotate(long*u,-short*.5,a)
            r=min(w,d)*.023
            m.cyl((x,y,z+h*.5),r,h,mat,10)
            m.cyl((x,y,z+h*.087),r*1.24,h*.17,'black',12)
            m.cyl((x,y,z+h*.175),r*1.26,h*.044,'brass',12)
            for t in range(3):
                m.box((x,y,z+h*(.83+.058*t)),(r*(3.7+t*1.41),r*(2.63+t*1.22),h*.061),'ivory' if t==1 else mat,a)
        m.box(pt(short*.5,a-pi*.5,z+h*.99),(long*1.16,r*3,h*.11),mat,a)
        m.box(pt(short*.5,a-pi*.5,z+h*.88),(long*1.12,r*2,h*.038),'gold',a)
        if balcony:
            for k in range(count*3):
                x,y=rotate(long*1.124*(k/(count*3)-.5),-short*.562,a)
                m.cyl((x,y,z+h*.114),r*.42,h*.228,mat,7)
            for f in (.085,.225):
                m.box(pt(short*.562,a-pi*.5,z+h*f),(long*1.14,r*.75,h*.039),'gold' if f>.2 else mat,a)
def pine(m,p,h,seed,close=True,autumn=False):
    """An angled trunk, irregular horizontal pads and satellite branches."""
    rng=random.Random(seed)
    x,y,z=p
    lean=rng.uniform(0,tau)
    mid=pt(h*.069,lean,z+h*.47,x,y)
    tip=pt(h*.035,lean+2,z+h*.9,x,y)
    m.rod(p,mid,h*.055,'ebony',7,h*.043)
    m.rod(mid,tip,h*.043,'wood',7,h*.022)
    for j in range(6 if close else 4):
        a=lean+j*2.4+rng.uniform(-.45,.45)
        end=j==(5 if close else 3)
        f=.98 if end else .44+j*.091
        rad=0 if end else rng.uniform(.17,.38)
        loc=pt(h*rad,a,z+h*f,x,y)
        m.rod(blend(mid,tip,(f-.5)*1.3-.23),loc,h*(.029 if close else .02),'bronze',6,h*.014)
        size=h*rng.uniform(.145,.245)
        leaf=rng.choice(('leaf','wood','copper') if autumn else ('pine','pine','moss','jade'))
        m.ball(loc,1,leaf,9 if close else 6,5 if close else 4,(size*1.11,size*.91,size*.475))
        if close:
            for u in range(4):
                l=pt(size*.74,u*pi/2+a,loc[2]+size*rng.uniform(-.06,.25),*loc[:2])
                m.ball(l,1,leaf if u else 'moss',7,4,(size*.58,size*.52,size*.358))
