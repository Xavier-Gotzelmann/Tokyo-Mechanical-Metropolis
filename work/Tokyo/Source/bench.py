"""Lightweight hard-surface mesh builder. Author at survey scale, photograph at model scale."""
import bpy,math,random
from math import pi,sin,cos,sqrt,atan2,hypot,radians,tau
from mathutils import Vector,Euler,Matrix
from array import array
from contextlib import contextmanager
from types import SimpleNamespace
import numpy as np
import mapbox_earcut as cut
from coordinates import ASSETS,ATLAS,ROOT,WORK
D=SimpleNamespace()
def reset(key,plate):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    D.__dict__.clear()
    D.scene=bpy.context.scene
    D.scene.name=plate.name+'   /   '+plate.japanese
    D.key=key
    D.plate=plate
    D.n=plate.frames
    D.s=plate.scale
    D.col=D.scene.collection
    D.parent=None
    D.collections={}
    D.materials={}
    D.fonts={}
    D.textcache={}
    D.origin=empty('Cartographic origin    |    east • north • height')
    D.origin.scale=(D.s,)*3
    D.parent=D.origin
    D.scene.frame_start=1
    D.scene.frame_end=D.n
    D.scene.render.fps=24
    D.scene.render.fps_base=1.
    D.scene['Survey longitude']=plate.lon
    D.scene['Survey latitude']=plate.lat
    D.scene['Model metres per geographic metre']=plate.scale
    D.scene['Map credit']='© OpenStreetMap contributors • ODbL 1.0 • www.openstreetmap.org/copyright'
    random.seed(3900+sum(map(ord,key)))
@contextmanager
def group(name=None,parent=None):
    previous=D.col,D.parent
    if name:
        if name not in D.collections:
            c=bpy.data.collections.new(name)
            D.col.children.link(c)
            D.collections[name]=c
        D.col=D.collections[name]
    if parent is not None:D.parent=parent
    try:yield D.parent
    finally:D.col,D.parent=previous
def link(o,p=(0,0,0),rot=None,parent=None):
    D.col.objects.link(o)
    o.parent=D.parent if parent is None else parent
    o.location=p
    if rot is not None:o.rotation_euler=(0,0,rot) if isinstance(rot,(int,float)) else rot
    return o
def empty(name,p=(0,0,0),rot=None,parent=None):
    o=bpy.data.objects.new(name,None)
    o.empty_display_type='PLAIN_AXES'
    o.empty_display_size=.2
    return link(o,p,rot,parent)
def instance(o,p,rot=None,parent=None,name=None):
    new=o.copy()
    new.animation_data_clear()
    if name:new.name=name
    return link(new,p,rot,parent)
def pt(r,a,z=0,x=0,y=0):return (x+r*cos(a),y+r*sin(a),z)
def radial(n,r=1,z=0,a=0,x=0,y=0):
    return [pt(r,a+tau*i/n,z,x,y) for i in range(n)]
def rotate(x,y,a):return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)
def mix(a,b,t):return a+(b-a)*t
def blend(a,b,t):return tuple(mix(x,y,t) for x,y in zip(a,b))
def clamp(x,a=0,b=1):return max(a,min(b,x))
def polarbox(m,x,y,z,r,a,length,w,h,mat,off=0):
    m.box(pt(r,a,z,x,y),(length,w,h),mat,a+off)
class Mesh:
    """One mesh per coherent assembly. Bulk transfer keeps static details inexpensive."""
    def __init__(self):
        self.v=array('f')
        self.f=array('i')
        self.lo=array('i')
        self.ids=array('i')
        self.smooth=array('b')
        self.slots={}
    def vert(self,v):
        i=len(self.v)//3
        self.v.extend(v)
        return i
    def verts(self,lst):
        k=len(self.v)//3
        for v in lst:self.v.extend(v)
        return k
    def face(self,ids,mat,sm=False):
        self.lo.append(len(self.f))
        self.f.extend(ids)
        self.smooth.append(sm)
        self.ids.append(self.slots.setdefault(mat,len(self.slots)))
    def panel(self,pts,mat,sm=False):
        k=self.verts(pts)
        self.face(range(k,k+len(pts)),mat,sm)
    def connect(self,i,j,n,mat,loop=True,sm=False,rev=False):
        for k in range(n if loop else n-1):
            l=(k+1)%n
            self.face((i+k,j+k,j+l,i+l) if rev else (i+k,i+l,j+l,j+k),mat,sm)
    def box(self,p,sz,mat,a=0):
        x,y,z=p
        u,v,w=sz[0]*.5,sz[1]*.5,sz[2]*.5
        if a:
            c,s=cos(a),sin(a)
            ux,uy,vx,vy=c*u,s*u,-s*v,c*v
        else:ux,uy,vx,vy=u,0,0,v
        k=self.verts(((x-ux-vx,y-uy-vy,z-w),(x+ux-vx,y+uy-vy,z-w),
                      (x+ux+vx,y+uy+vy,z-w),(x-ux+vx,y-uy+vy,z-w),
                      (x-ux-vx,y-uy-vy,z+w),(x+ux-vx,y+uy-vy,z+w),
                      (x+ux+vx,y+uy+vy,z+w),(x-ux+vx,y-uy+vy,z+w)))
        self.face((k+3,k+2,k+1,k),mat)
        self.face((k+4,k+5,k+6,k+7),mat)
        self.connect(k,k+4,4,mat)
    def rod(self,a,b,r,mat,n=8,r2=None,sm=None,caps=True):
        p,q=Vector(a),Vector(b)
        z=q-p
        if z.length_squared<1e-13:return
        z.normalize()
        u=Vector((z.y,-z.x,0)).normalized() if abs(z.z)<.999999 else Vector((1,0,0))
        v=z.cross(u).normalized()
        unit=[u*cos(tau*j/n)+v*sin(tau*j/n) for j in range(n)]
        k=self.verts([p+d*r for d in unit])
        j=self.verts([q+d*(r if r2 is None else r2) for d in unit])
        self.connect(k,j,n,mat,True,n>=7 if sm is None else sm)
        if caps:
            self.face(range(k+n-1,k-1,-1),mat)
            self.face(range(j,j+n),mat)
    def beam(self,a,b,w,h,mat,twist=0):
        p,q=Vector(a),Vector(b)
        z=q-p
        if z.length_squared<1e-13:return
        z.normalize()
        u=Vector((z.y,-z.x,0)).normalized() if abs(z.z)<.999999 else Vector((1,0,0))
        v=z.cross(u).normalized()
        if twist:u,v=u*cos(twist)+v*sin(twist),v*cos(twist)-u*sin(twist)
        u*=w*.5
        v*=h*.5
        k=self.verts([p-u-v,p+u-v,p+u+v,p-u+v,q-u-v,q+u-v,q+u+v,q-u+v])
        self.face((k+3,k+2,k+1,k),mat)
        self.face((k+4,k+5,k+6,k+7),mat)
        self.connect(k,k+4,4,mat)
    def lathe(self,p,profile,mat,n=60,a=0,arc=tau,closed=False,sm=True):
        # Profile travels from the lower inside to the outside then up.
        x,y,z=p
        loop=abs(arc-tau)<.000001
        angles=[a+arc*i/n for i in range(n if loop else n+1)]
        xy=[(cos(t),sin(t)) for t in angles]
        keys=[]
        for r,h in profile:keys.append(self.verts([(x+u*r,y+v*r,z+h) for u,v in xy]))
        for l in range(len(keys) if closed else len(keys)-1):
            j=(l+1)%len(keys)
            self.connect(keys[l],keys[j],len(xy),mat[l%len(mat)] if isinstance(mat,(list,tuple)) else mat,loop,sm and abs(profile[l][1]-profile[j][1])>.000001)
        if not loop and closed:
            self.face(keys,mat if isinstance(mat,str) else mat[0])
            self.face([k+n for k in keys[::-1]],mat if isinstance(mat,str) else mat[0])
        return keys
    def cyl(self,p,r,h,mat,n=32,r2=None,a=0,sm=True):
        k,j=self.lathe(p,[(r,-h/2),(r if r2 is None else r2,h/2)],mat,n,a,sm=sm)
        self.face(range(k+n-1,k-1,-1),mat)
        self.face(range(j,j+n),mat)
    def ring(self,p,r,w,h,mat,n=72,a=0,arc=tau,edge=0,sm=True):
        i,o=r-w*.5,r+w*.5
        d=h*.5
        e=min(edge,d*.92,w*.4)
        profile=[(i,-d),(o,-d),(o,d),(i,d)] if e<=0 else [(i+e,-d),(o-e,-d),(o,-d+e),(o,d-e),(o-e,d),(i+e,d),(i,d-e),(i,-d+e)]
        self.lathe(p,profile,mat,n,a,arc,True,sm)
    def wire(self,p,r,th,mat,n=72,m=6,a=0,arc=tau):
        profile=[(r+th*cos(tau*i/m),th*sin(tau*i/m)) for i in range(m)]
        self.lathe(p,profile,mat,n,a,arc,True)
    def ball(self,p,r,mat,n=12,m=7,sz=None):
        x,y,z=p
        if sz:rx,ry,rz=sz
        else:rx=ry=rz=r
        for l in range(m+1):
            ang=pi*(l/m-.5)
            u,v=sin(ang),max(.001,cos(ang))
            j=self.verts([(x+rx*v*cos(tau*k/n),y+ry*v*sin(tau*k/n),z+rz*u) for k in range(n)])
            if l:self.connect(j-n,j,n,mat,True,True)
        self.face(range(j,j+n),mat)
        self.face(range(j-m*n+n-1,j-m*n-1,-1),mat)
    def poly(self,loops,z0,z1,mat,top=None,bottom=True):
        """Constrained triangulation of closed outlines and any number of holes."""
        clean=[]
        for n,loop in enumerate(loops):
            line=[(float(p[0]),float(p[1])) for p in loop]
            if line and line[-1]==line[0]:line.pop()
            if len(line)<3:continue
            if (sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(line,line[1:]+line[:1]))>0)==(n>0):line.reverse()
            clean.append(line)
        if not clean:return
        pts=[p for loop in clean for p in loop]
        size=len(pts)
        ends=np.cumsum([len(loop) for loop in clean],dtype=np.uint32)
        tri=cut.triangulate_float64(np.asarray(pts,dtype=np.float64),ends).tolist()
        upper=self.verts([(x,y,z1) for x,y in pts])
        flat=z0==z1
        if not flat:
            lower=self.verts([(x,y,z0) for x,y in pts])
            i=0
            for loop in clean:
                self.connect(lower+i,upper+i,len(loop),mat)
                i+=len(loop)
        for j in range(0,len(tri),3):
            a,b,c=tri[j:j+3]
            self.face((upper+a,upper+b,upper+c),top or mat)
            if not flat and bottom:self.face((lower+c,lower+b,lower+a),mat)
    def path(self,pts,w,mat,loop=False,h=0):
        for a,b in zip(pts,pts[1:]+pts[:int(loop)]):
            if h:self.beam(a,b,w,h,mat)
            else:self.rod(a,b,w/2,mat,6)
    def finish(self,name,p=(0,0,0),rot=None,bevel=0,segments=2,parent=None,clear=True):
        if not self.lo:return None
        data=bpy.data.meshes.new(name)
        for mat in self.slots:data.materials.append(D.materials[mat])
        data.vertices.add(len(self.v)//3)
        data.vertices.foreach_set('co',self.v)
        data.loops.add(len(self.f))
        data.loops.foreach_set('vertex_index',self.f)
        data.polygons.add(len(self.lo))
        data.polygons.foreach_set('loop_start',self.lo)
        data.polygons.foreach_set('material_index',self.ids)
        data.polygons.foreach_set('use_smooth',np.frombuffer(self.smooth,dtype=bool))
        data.update(calc_edges=True)
        o=link(bpy.data.objects.new(name,data),p,rot,parent)
        if bevel:
            b=o.modifiers.new('Jeweller’s cut','BEVEL')
            b.limit_method='ANGLE'
            b.angle_limit=.56
            b.width=bevel
            b.segments=segments
            b.harden_normals=True
            b.use_clamp_overlap=False
            b.miter_outer='MITER_ARC'
        if clear:self.__init__()
        return o
def legend(text,p,width,mat='gold',rot=None,depth=.015,bevel=.004,spacing=1.12,align='CENTER',font=None,parent=None):
    """Editable curved outlines, real depth and a thin polished cutting edge."""
    family=font or ('jp' if any(ord(c)>255 for c in text) else 'roman')
    if family not in D.fonts:
        path=ASSETS/'Type'/('shipporiminchob1/ShipporiMinchoB1-Bold.ttf' if family=='jp' else 'Cormorant-610.ttf')
        D.fonts[family]=bpy.data.fonts.load(str(path))
    spec=(text,mat,depth,bevel,spacing,align,family)
    if spec not in D.textcache:
        curve=bpy.data.curves.new(text,'FONT')
        curve.body=text
        curve.font=D.fonts[family]
        curve.align_x=align
        curve.align_y='CENTER'
        curve.space_character=spacing
        curve.size=1
        curve.resolution_u=5
        curve.bevel_resolution=1
        curve.extrude=depth
        curve.bevel_depth=bevel
        curve.materials.append(D.materials[mat])
        trial=bpy.data.objects.new('Measure',curve)
        D.col.objects.link(trial)
        bpy.context.view_layer.update()
        span=max(trial.dimensions.x,.001)
        D.col.objects.unlink(trial)
        bpy.data.objects.remove(trial)
        D.textcache[spec]=(curve,span)
    curve,span=D.textcache[spec]
    o=link(bpy.data.objects.new('Inlay   ·   '+text,curve),p,rot,parent)
    o.scale=(width/span,)*3
    return o
