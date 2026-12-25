"""Manica della cerata per le braccia in prima persona: stoffa vera simulata (Blender, modulo bpy) su un braccio che si piega.
   python3 manica.py <uscita.npz> [seme]   ->  griglia U x V di posizioni per ogni piega del gomito, nello spazio del braccio disteso"""
import sys,math,numpy as np,bpy
from mathutils import Matrix,Vector
OUT=sys.argv[1];SEME=int(sys.argv[2]) if len(sys.argv)>2 else 1
PIEGA,LUNGO,GIRO=(float(x) for x in (sys.argv[4] if len(sys.argv)>4 else '4,.12,26').split(','))  # rigidita', stoffa in piu', gradi di torsione dell'avambraccio
NU,NV=(int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '110,52').split(','));LA,LB=.30,.28;SC=5.  # la simulazione lavora cinque volte piu' grande: contatti piu' precisi
CH=[(8,34),(38,78),(68,120),(98,162),(126,204)];rg=np.random.default_rng(SEME)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
X0,X1=-.05,LA+LB-.004
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.gravity=(0,-9.81*SC*.55,-9.81*SC*(.22 if SEME%2 else -.16))
def tubo(nu,nv,xs,rag,nome):
    V=[];F=[]
    for i,x in enumerate(xs):
        for j in range(nv):
            a=2*math.pi*j/nv;ry,rz,cy=rag(x,a);V.append((x*SC,(cy+ry*math.cos(a))*SC,rz*math.sin(a)*SC))
    for i in range(len(xs)-1):
        for j in range(nv):k=(j+1)%nv;F.append((i*nv+j,i*nv+k,(i+1)*nv+k,(i+1)*nv+j))
    m=bpy.data.meshes.new(nome);m.from_pydata(V,[],F);m.update();o=bpy.data.objects.new(nome,m);sc.collection.objects.link(o)
    for p in m.polygons:p.use_smooth=True
    return o
# scheletro: due ossa, il gomito in basso (V), l'incavo in alto
arm=bpy.data.armatures.new('a');ao=bpy.data.objects.new('a',arm);sc.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT')
for n,a,b in(('bra',-.1,LA),('ava',LA,LA+LB+.1)):e=arm.edit_bones.new(n);e.head=(a*SC,0,0);e.tail=(b*SC,0,0);e.roll=0
bpy.ops.object.mode_set(mode='OBJECT')
R0={n:ao.pose.bones[n].bone.matrix_local.copy() for n in('bra','ava')}
def posa(th,fr):
    h=math.radians(th)/2;E=Vector((LA*SC,0,0))
    for n,s in(('bra',1),('ava',1)):
        r=-h if n=='bra' else h
        M=Matrix.Translation(E)@Matrix.Rotation(r,4,'Z')@Matrix.Translation(-E)
        if n=='ava':M=M@Matrix.Translation(E)@Matrix.Rotation(math.radians(GIRO*(1 if SEME%2 else -1))*min(1,th/60),4,'X')@Matrix.Translation(-E)
        b=ao.pose.bones[n];b.matrix=M@R0[n];b.rotation_mode='QUATERNION';b.keyframe_insert('location',frame=fr);b.keyframe_insert('rotation_quaternion',frame=fr)
pr=0
posa(0,1);posa(CH[0][0],16);posa(CH[0][0],CH[0][1])
for(t0,f0),(t1,f1) in zip(CH,CH[1:]):posa(t0,f0);posa(t1,f1-15);posa(t1,f1)
def pesa(o,xs,nv,larg):
    g={n:o.vertex_groups.new(name=n) for n in('bra','ava')}
    for i,x in enumerate(xs):
        w=float(ss(LA-larg,LA+larg,x));ix=list(range(i*nv,(i+1)*nv));g['bra'].add(ix,1-w,'REPLACE');g['ava'].add(ix,w,'REPLACE')
    m=o.modifiers.new('arm','ARMATURE');m.object=ao;return m
# braccio vero sotto la stoffa
xb=np.linspace(-.09,LA+LB+.03,70)
def rb(x,a):
    r=np.interp(x,[-.1,0,.10,.20,LA-.03,LA+.02,LA+.07,LA+.14,LA+.22,LA+LB,LA+LB+.03],[.058,.056,.052,.049,.043,.045,.046,.041,.033,.0275,.028]);q=np.interp(x,[LA+.1,LA+LB],[1,.80]);return r*q,r,0
b=tubo(70,40,xb,rb,'braccio');pesa(b,xb,40,.035);c=b.modifiers.new('c','COLLISION');b.collision.thickness_outer=.004*SC;b.collision.cloth_friction=9
# manica: larga, raccolta al polsino
xs=np.linspace(X0,X1,NU)
def rm(x,a):
    r=np.interp(x,[X0,0,.12,LA-.02,LA+.08,LA+.18,LA+.232,LA+LB-.030,X1],[.080,.078,.073,.069,.066,.062,.058,.0455,.0445]);e=float(ss(LA+.10,LA+.24,x))
    r=r+.0012*math.sin(a*9+SEME)*(1-abs(2*e-1))*(e>0);return r*(1-.10*e),r,-.006*(1-e)
o=tubo(NU,NV,xs,rm,'manica');n0=rg.normal(size=(NU,NV));K=np.fft.fftfreq(NU)[:,None]**2*400+np.fft.fftfreq(NV)[None]**2*160;n0=np.fft.ifft2(np.fft.fft2(n0)*np.exp(-K)).real;n0/=n0.std()
for i,v in enumerate(o.data.vertices):
    d=Vector((0,v.co.y,v.co.z)).normalized();v.co+=d*float(n0.flat[i])*.0004*SC
pesa(o,xs,NV,.05);pin=o.vertex_groups.new(name='pin')
for i,x in enumerate(xs):
    w=max(float(ss(.012,-.02,x)) if x<.012 else 0,float(ss(LA+LB-.036,LA+LB-.024,x)));w=1. if i in(0,NU-1) else w
    if w>0:pin.add(list(range(i*NV,(i+1)*NV)),w,'REPLACE')
cl=o.modifiers.new('s','CLOTH');s=cl.settings;s.quality=6;s.mass=.32;s.air_damping=1.2;s.tension_stiffness=22;s.compression_stiffness=16;s.shear_stiffness=7;s.bending_stiffness=PIEGA;s.tension_damping=8;s.compression_damping=8;s.shear_damping=8;s.bending_damping=1.2;s.vertex_group_mass='pin';s.pin_stiffness=1.;s.shrink_min=-LUNGO;s.shrink_max=-LUNGO;s.time_scale=1
q=cl.collision_settings;q.collision_quality=2;q.distance_min=.004*SC;q.use_self_collision=True;q.self_distance_min=.0042*SC;q.self_friction=5
cl.point_cache.frame_start=1;cl.point_cache.frame_end=CH[-1][1]
sc.frame_start=1;sc.frame_end=CH[-1][1]
ris=[];W=ss(LA-.055,LA+.055,np.linspace(X0,X1,NU))
import time;t0=time.time()
for f in range(1,CH[-1][1]+1):
    sc.frame_set(f)
    if f%10==0:print(f,round(time.time()-t0,1),flush=True)
    for th,fk in CH:
        if f==fk:
            d=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(d);m=e.to_mesh();P=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',P);P=P.reshape(NU,NV,3)/SC;e.to_mesh_clear();ris.append(P);print('piega',th,'s',round(time.time()-t0,1),'raggio medio',float(np.linalg.norm(P[NU//2]-P[NU//2].mean(0),axis=1).mean()),flush=True)
np.savez(OUT,P=np.array(ris),th=np.array([c[0] for c in CH]),xs=xs,LA=LA,LB=LB)
