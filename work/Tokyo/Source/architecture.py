"""City at three distances. Every ordinary façade starts on a measured footprint."""
from terrain import *
def facade(m,verts,length_metric,h,body,trim,style,hero,rng,center):
    # Local outward normals come from the ring orientation.
    signed=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(verts,verts[1:]+verts[:1]))
    sign=1 if signed>0 else -1
    n=max(1,min(42 if hero else 14,round(h/(3.8 if hero else 6.2))))
    floors=h/n
    edge_count=0
    for a,b in sorted(zip(verts,verts[1:]+verts[:1]),key=lambda e:-math.dist(*e)):
        w=math.dist(a,b)
        if w<3.5 or edge_count>=(7 if hero else 4):continue
        edge_count+=1
        ux=(b[0]-a[0])/w
        uy=(b[1]-a[1])/w
        nx=uy*sign
        ny=-ux*sign
        alpha=atan2(uy,ux)
        mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
        def at(shift,z,offset):
            return (mid[0]+ux*shift+nx*offset,mid[1]+uy*shift+ny*offset,z)
        if hero:
            m.box(at(0,.9,.055),(w*.993,.24,1.8),'steel',alpha)
            m.box(at(0,h-.14,.11),(w*.997,.44,.4),trim,alpha)
        if n<2:continue
        post=style in (1,3)
        if hero or post:
            for j in range(n):
                z=floors*(j+.58)
                if z<2.1:continue
                v='glass' if hero else 'f'
                m.box(at(0,z,.033),(w-.46,.122,floors*(.61 if post else .42)),v,alpha)
                if hero and (style==0 or j%4==0):
                    m.box(at(0,z+floors*.303,.092),(w-.12,.24,.14),trim,alpha)
        if post or hero:
            count=max(2,min(18,int(w/(2.9 if hero else 5.2))))
            for j in range(count+1):
                offset=(w-.5)*(j/count-.5)
                mat=trim if j%4==0 else body
                m.box(at(offset,h*.5,.146),(.28 if hero else .47,.28,h-.25),mat,alpha)
                if hero and rng.random()<.54 and n>3:
                    z=(rng.randint(1,n-1)+.58)*floors
                    if z<h-.3 and j<count:
                        m.panel([at(offset+.24,z-.36,.116),at(offset+w/count-.28,z-.36,.116),
                                 at(offset+w/count-.28,z+.35,.116),at(offset+.24,z+.35,.116)],rng.choice(['ivory','bronze','brass','d']))
        if not hero and not post:
            for j in range(1,n):m.box(at(0,j*floors,.041),(w,.185,floors*.31),trim,alpha)
        if hero and h>26:
            # Standing seams and deep extruded pilasters break up the window banding.
            for shift in (-.479*w,.479*w):
                m.box(at(shift,h*.508,.39),(.69,.76,h*1.008),'brass' if style in (0,2) else 'steel',alpha)
                m.box(at(shift,h*.53,.82),(.21,.158,h*.942),'nickel',alpha)
            m.box(at(0,h+.31,.08),(w,.74,.84),'bronze',alpha)
            if style==0:
                for f in (.26,.59,.88):
                    m.box(at(0,h*f,.16),(w,.76,1.41),'steel',alpha)
            if style==2:
                m.box(at(-.18*w,h*.63,.52),(w*.146,.75,h*.73),trim,alpha)
    x,y=center
    if hero and length_metric>19 and h>19:
        q=min(16,length_metric*.32)
        yaw=atan2(verts[1][1]-verts[0][1],verts[1][0]-verts[0][0])
        if style in (1,2):
            m.cyl((x,y,h+q*.06),q*.99,q*.12,'steel',24)
            m.ring((x,y,h+q*.132),q*.85,q*.054,q*.098,'gold',36)
            m.cyl((x,y,h+q*.18),q*.71,q*.12,'brass',24)
            for j in range(12):
                a=j*tau/12
                polarbox(m,x,y,h+q*.244,.53*q,a,.21*q,.051*q,.026*q,'black')
        else:
            m.box((x,y,h+q*.076),(q*1.86,q*1.36,q*.152),'steel',yaw)
            m.box((x,y,h+q*.183),(q*1.56,q*1.16,q*.098),trim,yaw)
            for t in (-1,1):
                u,v=rotate(t*q*.46,0,yaw)
                m.box((x+u,y+v,h+q*.321),(.48*q,.94*q,.207*q),'bronze',yaw)
                for j in range(6):
                    u,v=rotate(t*q*.46,(j-2.5)*.14*q,yaw)
                    m.box((x+u,y+v,h+.437*q),(.42*q,.048*q,.038*q),'nickel',yaw)
        if style!=3:
            m.cyl((x,y,h+q*.52),.19,q*.83,'gold',8)
            m.cyl((x,y,h+q*.73),.084,q*.74,'steel',8)
            m.ball((x,y,h+1.1*q),.22,'ruby',8,5)
        return
    q=min(7.5,length_metric*.24)
    if q>.7:
        ht=min(h*.18,q*.91)
        m.box((x,y,h+ht*.5),(q*1.28,q,ht),body)
        m.box((x,y,h+ht+.12),(q*1.36,q*1.13,.24),trim)
        if hero:
            m.cyl((x,y,h+ht+.28),q*.34,.28,'steel',16)
            for j in range(5):
                m.box((x,y+q*(j-2)*.096,h+ht+.44),(.48*q,.038,.042),'nickel')
            if rng.random()<.28:
                m.cyl((x+q*.4,y,h+ht+2.3),.079,4.6,'brass',7)
                m.ball((x+q*.4,y,h+ht+4.62),.13,'ruby',8,5)
def metropolis(exclude=(),clear=None,height_filter=None,lift=None,density=1,high_count=45,mid_count=140,custom=None):
    with group('12  /  Metropolitan fabric'):
        candidates=[]
        for i,h,src,label,loops in D.map['building']:
            if i in exclude:continue
            outer=loops[0]
            if len(outer)<3:continue
            x=sum(p[0] for p in outer)/len(outer)
            y=sum(p[1] for p in outer)/len(outer)
            dist=hypot(x,y)
            if clear is not None and clear.intersects(Polygon(outer)):
                if clear.contains(Point(x,y)) or clear.intersection(make_valid(Polygon(outer))).area>Polygon(outer).area*.15:continue
            if height_filter is not None:h=height_filter(x,y,h,i)
            if h<1.4:continue
            # Clip occasional mismatched heights on very small kiosks.
            size=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(outer,outer[1:]+outer[:1]))*.5)
            if size<25 and h>16:h=9
            if not D.atlas and dist>D.detail and random.Random(487*i).random()>density:continue
            if D.atlas:h=max(14,h*1.56)
            score=(size**.26+h**.53)/(dist+D.detail*.17)
            candidates.append((-score,i,h,loops,x,y,dist,size))
        candidates.sort(key=lambda x:x[0])
        if D.atlas:high_count=mid_count=0
        batches={}
        counts=[0,0,0]
        for rank,(_,i,h,loops,x,y,dist,size) in enumerate(candidates):
            rng=random.Random(i*21)
            level=0 if rank<high_count and dist<D.detail else 1 if rank<mid_count and dist<D.detail*1.65 else 2
            if D.atlas:level=2
            counts[level]+=1
            phaseid=lift(x,y,h,i) if lift else None
            bin=(level,phaseid)
            if bin not in batches:batches[bin]=Mesh()
            m=batches[bin]
            base=rng.choice(['a','b','c','d','e','f','g','a','d','i','g'])
            trim=rng.choice(['a','b','d','h','i','f'])
            if level==0:
                base=rng.choice(['stone','bronze','steel','jade','ivory','basalt','a','d','b'])
                trim=rng.choice(['brass','nickel','bronze','steel','brass','black'])
            if D.atlas:base=rng.choice(['a','d','i','a','b','e'])
            # No duplicate floor on the back of a static block.
            roof=trim if level<2 or h>24 else base
            m.poly(loops,-D.k*.32,h,base,roof,bottom=False)
            if level<2:
                center=Polygon(loops[0],loops[1:]).representative_point().coords[0]
                facade(m,loops[0],sqrt(size),h,base,trim,rng.randrange(4),level==0,rng,center)
            elif h>32 and (dist<D.detail*1.6 or D.atlas):
                q=min(sqrt(size)*.38,h*.31)
                if q>2:m.box((x,y,h+q*.073),(q,q*.66,q*.148),rng.choice(['a','h','f']))
            if custom:custom(m,i,x,y,h,loops,level)
            if len(m.lo)>55000:finish_blocks(m,bin)
        for key,m in batches.items():finish_blocks(m,key)
        print('OSM blocks by detail:',counts,flush=True)
def finish_blocks(m,bin):
    level,phaseid=bin
    if not m.lo:return
    obj=m.finish(('Foreground cornices','Midground elevations','Far ward silhouettes')[level])
    if phaseid is not None:
        start,end,distance=phaseid
        stroke(obj,distance,start,end,snap=.009)
def town(exclude=(),void=None,clear=None,cutparks=None,skip=(),trees=True,rail=True,**others):
    read_map()
    surface(void,trees,cutparks)
    roads(void,skip,rail)
    metropolis(exclude,clear,**others)
