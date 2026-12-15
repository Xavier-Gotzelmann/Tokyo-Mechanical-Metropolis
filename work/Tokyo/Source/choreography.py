"""Analytic eased camera routes and the common mechanical vocabulary."""
from bench import *
def ease(t):
    t=clamp(t)
    return t*t*(3-2*t)
def motion(o,attr,keys,idx=-1):
    for f,value in keys:
        if idx==-1:setattr(o,attr,value)
        else:getattr(o,attr)[idx]=value
        o.keyframe_insert(data_path=attr,index=idx,frame=f,group='Mechanism')
    return o
def turn(o,angle,start=1,end=None,axis=2,linear=False):
    a=o.rotation_euler[axis]
    if end is None:end=D.n
    if linear:
        keys=[(mix(start,end,t/24),a+angle*t/24) for t in range(-1,26)]
    else:keys=[(start,a),(end,a+angle)]
    return motion(o,'rotation_euler',keys,axis)
def stroke(o,travel,start,end,axis=2,snap=.012,anticipate=0):
    resting=o.location[axis]
    a=resting-travel
    keys=[(start,a)]
    if anticipate:keys.append((start+(end-start)*.085,a-anticipate*travel))
    if snap:
        keys.extend([(start+(end-start)*.83,resting+travel*snap),(start+(end-start)*.935,resting-travel*snap*.18)])
    keys.append((end,resting))
    return motion(o,'location',keys,axis)
def hinge(o,angle,start,end,axis=0,snap=.011):
    a=o.rotation_euler[axis]
    return motion(o,'rotation_euler',[(start,a+angle),(mix(start,end,.85),a-angle*snap),(end,a)],axis)
def settle(o,axis,a,start,end,initial=0):
    return motion(o,'rotation_euler',[(start,initial),(mix(start,end,.85),a*1.008),(end,a)],axis)
def phase(t):
    return t-.022*sin(t*tau)
def hermite(rows,t):
    """Monotone component slopes avoid overshoot at interior keys. Endpoint velocities carry through cuts."""
    m=len(rows)-1
    j=0
    while j<m-1 and t>rows[j+1][0]:j+=1
    a,b=rows[j],rows[j+1]
    h=b[0]-a[0]
    q=(t-a[0])/h
    def slope(i,k):return (rows[i+1][k]-rows[i][k])/(rows[i+1][0]-rows[i][0])
    def tangent(i,k):
        if i==0:return .64*slope(0,k)
        if i==m:return .64*slope(m-1,k)
        x,y=slope(i-1,k),slope(i,k)
        if x*y<=0:return 0
        return 2*x*y/(x+y)
    return tuple(mix(a[k],b[k],q*q*(3-2*q))+h*q*(1-q)*((1-q)*tangent(j,k)-q*tangent(j+1,k)) for k in range(1,len(a)))
def cam(name,points,blades=9):
    """Each key is frame, eye, look-at, focal length, iris, focus fraction and optional bank angle."""
    rows=[]
    for f,eye,aim,lens,stop,*extra in points:
        focus,roll=(extra+[1,0][len(extra):])[:2]
        rows.append((f,*eye,*aim,lens,stop,focus,roll))
    with group("00  /  Photography"):
        data=bpy.data.cameras.new(name)
        obj=bpy.data.objects.new(name,data)
        D.col.objects.link(obj)
        data.dof.use_dof=True
        data.dof.aperture_blades=blades
        data.dof.aperture_ratio=1.04
        data.dof.aperture_rotation=.13
        data.clip_start=.0005
        data.clip_end=120
        data.sensor_width=36
        data.display_size=.04
        prev=None
        for f in list(range(rows[0][0]-2,rows[-1][0]+2,3))+[rows[-1][0]+2]:
            v=hermite(rows,f)
            p,q=Vector(v[:3]),Vector(v[3:6])
            obj.location=p*D.s
            direction=q-p
            orientation=direction.to_track_quat('-Z','Y') @ Euler((0,0,radians(v[9]))).to_quaternion()
            e=orientation.to_euler('XYZ',prev) if prev else orientation.to_euler('XYZ')
            prev=e
            obj.rotation_euler=e
            data.lens=v[6]
            data.dof.aperture_fstop=v[7]
            data.dof.focus_distance=direction.length*D.s*v[8]
            obj.keyframe_insert(data_path='location',frame=f)
            obj.keyframe_insert(data_path='rotation_euler',frame=f)
            data.keyframe_insert(data_path='lens',frame=f)
            data.dof.keyframe_insert(data_path='aperture_fstop',frame=f)
            data.dof.keyframe_insert(data_path='focus_distance',frame=f)
        marker=D.scene.timeline_markers.new(name,frame=int(rows[0][0]))
        marker.camera=obj
        if rows[0][0]==1:D.scene.camera=obj
        return obj
def marker(name,f):
    D.scene.timeline_markers.new(name,frame=f)
