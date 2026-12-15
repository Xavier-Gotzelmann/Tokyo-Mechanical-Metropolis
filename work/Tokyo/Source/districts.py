"""Prepare deterministic, view-independent district LODs in OSM metres."""
import math,hashlib,sys,random,collections,time,gzip,sqlite3,re,json
from coordinates import ATLAS,WORK,xy
from plan import plates
from extract import connect,features
from shapely import box,Point,LineString,from_wkb,union_all,make_valid,intersection,prepare
from shapely.ops import polygonize
def chunks(geom,kind='Polygon'):
    if geom.is_empty:return
    if geom.geom_type==kind:yield geom
    elif hasattr(geom,'geoms'):
        for child in geom.geoms:yield from chunks(child,kind)
def sea(db):
    """Coastline encloses oriented land. Node shore and frame, flood the open bay basin."""
    frame=box(-8000,-8200,8500,7420)
    coasts=[from_wkb(g) for (g,) in db.execute("select g from vectors where k='coast'")]
    shapes=list(polygonize(union_all([l.intersection(frame) for l in coasts]+[frame.boundary])))
    p=next(g for g in shapes if g.contains(Point(xy(139.7640,35.6356))))
    assert p.area<110e6 and not p.contains(Point(0,0)), (p.bounds,p.area)
    return p
def number(s):
    m=re.search(r'\d+(?:\.\d+)?',s or '')
    return float(m[0]) if m else 0
def height(t,size,id):
    r=random.Random(id)
    high=number(t.get('height'))
    levels=number(t.get('building:levels'))
    if 2<=high<=660 and (not levels or high/levels>1.7):return round(high,1),'h'
    if 0<levels<100:return round(levels*3.45+1,1),'f'
    if t['building'] in ('house','detached','hut','garage','shed','roof'):return r.randint(1,2)*3.2,'p'
    if size>1100 and t['building'] in ('office','commercial','apartments','hotel','retail'):return r.randint(8,19)*3.6,'p'
    if size>350:return r.randint(4,10)*3.3,'p'
    if size>125:return r.randint(2,6)*3.3,'p'
    return r.randint(2,3)*3.1,'p'
WIDTH=dict(motorway=13,trunk=14,primary=12,secondary=10,tertiary=8,unclassified=5.4,residential=4.5,service=3.0,pedestrian=4,footway=1.8,path=1.5,living_street=3.5)
def district(name,db,bay):
    p=plates[name]
    x,y=xy(p.lon,p.lat)
    r=p.reach
    area=box(x-r,y-r,x+r,y+r)
    prepare(area)
    start=time.time()
    atlas=name=='atlas'
    layers=collections.defaultdict(list)
    tallies=collections.Counter()
    seaMask=bay.intersection(area) if bay.intersects(area) else None
    hydro=[seaMask] if seaMask is not None else []
    parks=[]
    def line(g):
        return [[round(a-x,2),round(b-y,2)] for a,b in g.coords]
    def record(target,g,tol,attrs):
        for poly in chunks(g):
            if poly.area<max(.5,tol*tol):continue
            poly=poly.simplify(tol)
            if poly.is_empty or poly.geom_type!='Polygon':continue
            layers[target].append([*attrs,[line(poly.exterior)[:-1]]+[line(h)[:-1] for h in poly.interiors if LineString(h).length>tol*10]])
    for k,i,t,g in features(db,x,y,r,{'building','park','water','district','rail','road','stream','wall','coast'}):
        if not area.intersects(g): continue
        a,b=g.bounds[:2] if k!='building' else g.centroid.coords[0]
        d=math.hypot(a-x,b-y)
        if k=='building':
            if d>r*1.15:continue
            size=g.area
            h,where=height(t,size,i)
            far=d/max(p.detail,1)
            if atlas:
                if size<1200 and h<46 and (size<115 or (i*397)%100>3):continue
                if d>7600 and size<750 and h<65:continue
            else:
                if far>1 and size<min(490,far**1.5*50) and h<20+far*4 and (i*173)%100>26/max(far,.8):continue
                if far>2.4 and size<900 and h<50 and (i*713)%100>17:continue
            tol=3.6 if atlas else (.19 if far<1 else min(far*.53,4.5))
            record(k,g,tol,[i,round(h,2),where,t.get('name:en',t.get('name','')) if far<1 else ''])
            tallies[where]+=1
        elif k=='park' or k=='water':
            if g.area< (1400 if atlas else 28): continue
            dest=hydro if k=='water' else parks
            dest.append(g.intersection(area))
        elif k=='district':
            if t.get('admin_level')=='7':
                record(k,g.intersection(area),6 if atlas else 1,[i,t.get('name:en','')])
        elif k in {'rail','road','stream','wall','coast'}:
            if t.get('tunnel') in ('yes','building_passage') or str(t.get('layer','0')).startswith('-'): continue
            if t.get('railway')=='subway' and not t.get('bridge'):continue
            w=0
            if k=='road':
                w=WIDTH.get(t.get('highway','').replace('_link',''),0)
                if w<1 or (atlas and w<8) or (w<4 and (r>1600 or d>p.detail*1.5)) or (d>p.detail*2 and w<6.5):continue
            elif k=='rail':w=3.45
            elif k=='stream':w={'river':15,'canal':7,'stream':3}.get(t.get('waterway'),1.8)
            elif k=='wall':w=1
            for ls in chunks(g.intersection(area),'LineString'):
                if ls.length<(.4 if not atlas else 20):continue
                layers[k].append([i,w,int(t.get('bridge','no')!='no'),line(ls.simplify(7 if atlas else .48))])
    tol=3.0 if atlas else max(.2,r/4800)
    water=union_all(hydro,grid_size=.04)
    garden=union_all(parks,grid_size=.04).difference(water)
    record('water',water,tol,[])
    record('park',garden,tol*1.7,[])
    print(name,round(time.time()-start,2),{k:len(v) for k,v in layers.items()},dict(tallies),flush=True)
    with gzip.open(ATLAS/(name+'.json.gz'),'wt',encoding='utf8',compresslevel=5) as f:
        json.dump(dict(origin=[p.lon,p.lat],reach=r,units='m',counts=dict(tallies),layers=layers),f,ensure_ascii=False,separators=(',',':'))
def main():
    db=connect()
    bay=sea(db)
    for name in sys.argv[1:] or [n for n,p in plates.items() if p.reach and n!='atlas']+['atlas']:
        district(name,db,bay)
if __name__=='__main__':main()
