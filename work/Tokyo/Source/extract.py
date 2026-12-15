"""Decode OSM once. Store projected vectors and label anchors in a rebuildable spatial index."""
from coordinates import *
import osmium as osm
import json,sqlite3,re,time,collections
from shapely import from_wkb, to_wkb, affinity, make_valid, Point
DB=WORK/'cartography.sqlite'
def connect():
    return sqlite3.connect(DB)
def features(db,x,y,r,kinds=None):
    box=(x-r,x+r,y-r,y+r)
    for k,i,t,g in db.execute('select k,i,t,g from bbox join vectors using(rowid) where x1>=? and x0<=? and y1>=? and y0<=?',box):
        if not kinds or k in kinds: yield k,i,json.loads(t),from_wkb(g)
def build():
    WORK.mkdir(exist_ok=True)
    db=connect()
    db.executescript("""PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF; PRAGMA cache_size=-65536;
    drop table if exists vectors; drop table if exists bbox; drop table if exists labels;
    create table vectors(rowid integer primary key,k text,i integer,t text,g blob);
    create virtual table bbox using rtree(rowid,x0,x1,y0,y1);
    create table labels(k text,i integer,n text,x real,y real);""")
    file=ATLAS/'Tokyo.osm.pbf'
    fp=osm.FileProcessor(str(file)).with_locations('sparse_mem_array').with_areas()
    fac=osm.geom.WKBFactory()
    count=collections.Counter()
    start=time.time()
    sel=set('name name:en name:ja building building:levels levels height min_height highway railway bridge tunnel layer lanes landuse leisure natural water waterway aeroway amenity historic man_made admin_level barrier place'.split())
    def register(k,i,t,g):
        x0,y0,x1,y1=g.bounds
        if x1<139.66 or x0>139.85 or y1<35.602 or y0>35.752: return
        geom=affinity.affine_transform(g,[EAST,0,0,NORTH,-LON*EAST,-LAT*NORTH])
        if k=='building' and geom.area<3: return
        if not geom.is_valid: geom=make_valid(geom)
        if geom.is_empty: return
        tags={a.k:a.v for a in t if a.k in sel}
        row=db.execute('insert into vectors(k,i,t,g) values(?,?,?,?)',(k,i,json.dumps(tags,ensure_ascii=False),to_wkb(geom))).lastrowid
        a,b,c,d=geom.bounds
        db.execute('insert into bbox values(?,?,?,?,?)',(row,a,c,b,d))
        if 'name' in tags or 'name:en' in tags:
            p=geom.centroid
            db.execute('insert into labels values(?,?,?,?,?)',(k,i,tags.get('name','')+' '+tags.get('name:en',''),p.x,p.y))
        count[k]+=1
        if row%25000==0:
            db.commit()
            print(row,round(time.time()-start,2),count,flush=True)
    admin={}
    for rel in osm.FileProcessor(str(file),osm.osm.RELATION):
        if rel.tags.get('boundary')=='administrative' and rel.tags.get('admin_level') in ('4','5','6','7','8','9','10'):
            for m in rel.members:
                if m.type=='w':admin[m.ref]=rel.tags.get('admin_level')
    for o in fp:
        tags=o.tags
        if o.is_node():
            if 'name' in tags and any(tag in tags for tag in ('place','tourism','amenity','historic','railway','highway','man_made')):
                x,y=xy(o.location.lon,o.location.lat)
                db.execute('insert into labels values(?,?,?,?,?)',('node',o.id,tags.get('name','')+' '+tags.get('name:en',''),x,y))
            continue
        k=None
        if o.is_way():
            if tags.get('natural')=='coastline':k='coast'
            elif 'railway' in tags and tags.get('railway') in ('rail','light_rail','tram','subway','monorail','narrow_gauge'):k='rail'
            elif 'highway' in tags and tags.get('area')!='yes':k='road'
            elif tags.get('waterway') in ('stream','river','canal','ditch'):k='stream'
            elif tags.get('barrier') in ('city_wall','retaining_wall','castle_wall'):k='wall'
            elif o.id in admin or tags.get('boundary')=='administrative':k='boundary'
            elif tags.get('man_made') in ('bridge','pier','breakwater'):k='pier'
            if not k:continue
            try:
                p=o.nodes[0]
                if not (139.61<p.lon<139.9 and 35.56<p.lat<35.78):continue
                g=from_wkb(fac.create_linestring(o))
            except (RuntimeError,IndexError,osm.InvalidLocationError):continue
            register(k,o.id,tags,g)
        elif o.is_area():
            if 'building' in tags and tags.get('building')!='no':k='building'
            elif tags.get('natural') in ('water','bay','strait') or tags.get('waterway')=='riverbank' or tags.get('landuse') in ('reservoir','basin'):k='water'
            elif tags.get('leisure') in ('park','garden','nature_reserve','pitch','playground') or tags.get('landuse') in ('forest','grass','meadow','cemetery','village_green','recreation_ground') or tags.get('natural') in ('wood','scrub','grassland','wetland'):k='park'
            elif tags.get('boundary')=='administrative':k='district'
            elif 'historic' in tags or 'tourism' in tags or 'man_made' in tags or tags.get('amenity')=='place_of_worship':k='site'
            if not k:continue
            try:
                p=next(iter(o.outer_rings()))[0]
                if not (139.61<p.lon<139.9 and 35.56<p.lat<35.78):continue
                g=from_wkb(fac.create_multipolygon(o))
            except (RuntimeError,IndexError,osm.InvalidLocationError,StopIteration):continue
            register(k,o.orig_id() if o.from_way() else -o.orig_id(),tags,g)
    db.commit()
    db.execute('create index labels_Name on labels (n)')
    db.commit()
    print('Finished',count,round(time.time()-start,1))
    db.close()
if __name__=='__main__':build()
