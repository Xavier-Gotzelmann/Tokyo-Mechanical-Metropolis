"""Inlaid streets, parks, ward lines, hydrography and the edge of the map."""
from mechanisms import *
import json,gzip
from shapely import Polygon,LineString,Point,box,union_all,make_valid,prepare
def shapes(g,kind='Polygon'):
    if g.is_empty:return
    if g.geom_type==kind:yield g
    elif hasattr(g,'geoms'):
        for part in g.geoms:yield from shapes(part,kind)
def outlines(g):
    return [list(g.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in g.interiors]
def plate(m,g,z0,z1,side,top=None):
    for poly in shapes(g):
        if poly.area<.05:continue
        m.poly(outlines(poly),z0,z1,side,top,False)
def read_map():
    with gzip.open(ATLAS/(D.key+'.json.gz'),'rt',encoding='utf8') as f:D.map=json.load(f)['layers']
    D.r=D.plate.reach
    D.detail=D.plate.detail
    D.k={'bay':2.8,'tower':1.35,'shibuya':.46,'shinjuku':1.65,'atlas':8.5,'palace':1.1,'akiba':.53,'asakusa':.42,'skytree':1.68}[D.key]
    D.wz=-{'bay':6.6,'atlas':14,'palace':4.8,'akiba':2.65}.get(D.key,D.k*2.6)
    D.map['water']=D.map.get('water',[])
    D.water=union_all([make_valid(Polygon(l[0],l[1:])) for l, in D.map['water']],grid_size=.05)
    prepare(D.water)
    D.dry=box(-D.r,-D.r,D.r,D.r).difference(D.water)
    prepare(D.dry)
    D.atlas=D.key=='atlas'
def surround():
    """Layered outer case and a curved, unfocused background beyond the survey."""
    r=D.r
    m=Mesh()
    m.cyl((0,0,-r*.060),r*2.7,r*.097,'ebony',168)
    for j,(rad,w,h,z,mat) in enumerate([(1.31,.17,.04,-.012,'wood'),(1.41,.033,.071,.005,'brass'),
         (1.455,.045,.073,.014,'steel'),(1.51,.081,.088,.015,'bronze'),(1.69,.22,.15,.044,'ebony'),
         (1.81,.04,.16,.06,'brass'),(1.88,.064,.19,.06,'black'),(2,.14,.23,.095,'wood')]):
        m.ring((0,0,r*z),rad*r,r*w,r*h,mat,180,edge=.004*r)
    chapter(m,(0,0,.060*r),r*1.543,360,.060*r,'gold',10)
    for j in range(48):
        a=tau*j/48
        screw(m,pt(1.803*r,a,r*.14),.011*r,'brass',j,False)
    m.ring((0,0,r*1.8),r*2.57,r*.05,r*4,'black',128)
    for j in range(72):
        a=tau*j/72
        h=(.2+(.5*sin(4*a)+.5)**2*.31)*r
        polarbox(m,0,0,.5*h,2.42*r,a,.14*r,.18*r,h,'ebony' if j%3 else 'bronze')
        polarbox(m,0,0,.5*h,2.337*r,a,.02*r,.009*r,h,'brass')
        m.ball(pt(r*2.32,a,h*.87),r*.012,'light' if j%5==0 else 'gold',8,5)
    m.finish('Outer case and distant index')
def surface(cutout=None,trees=True,cutparks=None):
    k=D.k
    with group('10  /  Survey plate'):
        surround()
        m=Mesh()
        dry=D.dry if cutout is None else D.dry.difference(cutout)
        plate(m,dry,D.wz-3*k,-.22*k,'bronze','wood' if not D.atlas else 'steel')
        m.finish('Land • cut to the shoreline')
        m=Mesh()
        for g in shapes(D.water):
            if g.area<20:continue
            m.poly(outlines(g),D.wz-.85*k,D.wz,'jade','water',False)
        m.finish('River enamel and estuary')
        banks=Mesh()
        for g in shapes(D.water):
            if g.area<140:continue
            for loop in outlines(g.simplify(.65*k)):
                for a,b in zip(loop,loop[1:]+loop[:1]):
                    if abs(a[0])>D.r-1 and abs(b[0])>D.r-1 or abs(a[1])>D.r-1 and abs(b[1])>D.r-1:continue
                    if math.dist(a,b)<.1:continue
                    banks.beam((*a,-.16*k),(*b,-.16*k),k*.55,.21*k,'brass')
                    if hypot(*a)<D.detail*1.3:
                        banks.beam((*a,D.wz*.68),(*b,D.wz*.68),k*.6,.12*k,'copper')
        banks.finish('Chased waterline')
        lawn=Mesh()
        treepoints=[]
        rng=random.Random(394)
        for loops, in D.map.get('park',[]):
            poly=make_valid(Polygon(loops[0],loops[1:]))
            if poly.area<(325 if D.atlas else 12):continue
            if cutparks is not None and poly.intersects(cutparks):poly=poly.difference(cutparks)
            if poly.is_empty:continue
            plate(lawn,poly,-.28*k,-.103*k,'pine','moss' if rng.random()<.7 else 'pine')
            if not trees or D.atlas or poly.area<60:continue
            a,b,c,d=poly.bounds
            dist=poly.distance(Point(0,0))
            if dist>D.detail*2:continue
            prepare(poly)
            for j in range(min(340,int(poly.area/(94 if dist<D.detail else 490))+1)):
                x,y=rng.uniform(a,c),rng.uniform(b,d)
                if poly.contains(Point(x,y)):treepoints.append((x,y,rng.uniform(2.3,7.3)))
        lawn.finish('Parks and gardens')
        m=Mesh()
        for x,y,h in treepoints[:1600]:
            m.rod((x,y,-.26*k),(x,y,h*.75),h*.069,'ebony',5)
            m.ball((x,y,h*.76),1,rng.choice(('moss','jade','pine','pine','leaf')),7,4,(h*.39,h*.44,h*.45))
        m.finish('Carved park canopies')
        if D.atlas:
            m=Mesh()
            for i,name,loops in D.map.get('district',[]):
                for pts in loops:
                    for a,b in zip(pts,pts[1:]+pts[:1]):
                        if math.dist(a,b)<12:continue
                        m.beam((*a,.44*k),(*b,.44*k),k*1.48,k*.25,'copper')
            m.finish('Ward boundaries  /  区')
def roads(cutout=None,skip=(),rail=True):
    k=D.k
    with group('11  /  Lines of travel'):
        m=Mesh()
        for layer in (['road','rail'] if rail else ['road']):
            for i,w,bridge,pts in D.map.get(layer,[]):
                if i in skip:continue
                railway=layer=='rail'
                if D.key=='bay' and math.dist(pts[0],(0,0))<650 and math.dist(pts[-1],(0,0))<650:continue
                if D.key=='palace' and bridge and any(hypot(*p)<220 for p in pts):continue
                if D.key=='akiba' and railway and min(hypot(*p) for p in pts)<130:continue
                paths=[pts]
                if cutout is not None:
                    ls=LineString(pts)
                    if cutout.intersects(ls):paths=[list(g.coords) for g in shapes(ls.difference(cutout),'LineString')]
                if not paths:continue
                if D.atlas:w=max(7,w*1.48)
                if railway:z=k*(1.01 if not D.atlas else .76)
                else:z=k*(.003*w+(i%37)*.0006-.025)
                if bridge:z+=k*(1 if D.atlas else 1.38)
                for path in paths:
                    for a,b in zip(path,path[1:]):
                        length=math.dist(a,b)
                        if length<.11:continue
                        mx,my=(a[0]+b[0])*.5,(a[1]+b[1])*.5
                        far=hypot(mx,my)>D.detail*1.6
                        if far and w<4 and not railway:continue
                        if not bridge and not D.water.is_empty and D.water.contains(Point(mx,my)):continue
                        ang=atan2(b[1]-a[1],b[0]-a[0])
                        if railway:
                            m.box((mx,my,z-k*.34),(length+.12*w,w,k*.66),'steel' if not far else 'f',ang)
                            for d in (-1,1):
                                ofs=w*.317*d
                                m.box((mx-sin(ang)*ofs,my+cos(ang)*ofs,z+k*.038),(length+.085*w,w*.13,.15*k),'nickel' if not far else 'a',ang)
                            if not far and not D.atlas:
                                for j in range(max(1,int(length/29))):
                                    u,v=blend(a,b,(j+.5)/max(1,int(length/29)))
                                    m.box((u,v,(D.wz+z)*.5),(w*.46,w*.59,z-D.wz),'steel',ang)
                        else:
                            if D.atlas:
                                m.box((mx,my,z-.08*k),(length+w*.15,w,.19*k),'a' if w<16 else 'brass',ang)
                            else:
                                h=k*(1.12 if bridge else .27)
                                m.box((mx,my,z-h*.5),(length+w*.08,w,h),'road' if not far else 'h',ang)
                                if w>=6.4 or bridge:
                                    if far:m.box((mx,my,z+.045*k),(length+w*.13,w*.33,.1*k),'a',ang)
                                    else:
                                        for d in (-1,1):
                                            ofs=w*.47*d
                                            m.box((mx-sin(ang)*ofs,my+cos(ang)*ofs,z+k*.045),(length+.08*w,w*.055,.12*k),'brass',ang)
                                        if w>=10:
                                            m.box((mx,my,z+k*.022),(length,w*.028,k*.055),'d',ang)
                                if bridge and not far and length>8:
                                    count=math.ceil(length/60)
                                    for j in range(count):
                                        u,v=blend(a,b,(j+.5)/count)
                                        m.box((u,v,(D.wz+z)*.5),(w*.2,w*.66,z-D.wz+.13*k),'bronze',ang)
                if len(m.lo)>67000:m.finish('Trackway' if railway else 'Street inlay')
            m.finish('Surface rail' if layer=='rail' else 'Street inlay')
