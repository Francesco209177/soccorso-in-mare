"""Il negozio del porto: una stanza vera con modelli CC0 di Poly Haven, illuminata con Cycles e cotta in un solo foglio (luce compresa).
uso: python bottega.py <cartella dl (t, m)> <foto del porto dalla finestra.jpg> <uscita> anteprima|cuoci|oggetti|icone [misura]
  anteprima: due vedute rapide per comporre; cuoci: bottega.json + bottega.webp; oggetti: i pezzi in vendita (oggetti.json, oggetti_c/n.webp); icone: oggetti.webp per le tessere"""
import bpy,bmesh,sys,os,json,math,random,numpy as np
from mathutils import Vector,Matrix,Euler
DL,FOTO,OUT,FASE=sys.argv[1:5];MIS=int(sys.argv[5]) if len(sys.argv)>5 else 2048;random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);import addon_utils;addon_utils.enable('cycles')
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.view_settings.view_transform='Standard';sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','3'))
W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.55,.42,.40,1);W.node_tree.nodes['Background'].inputs[1].default_value=1.1
IM={}
def img(p,dati=False):
    if (p,dati) not in IM:
        i=bpy.data.images.load(p,check_existing=False)
        if dati:i.colorspace_settings.name='Non-Color'
        IM[p,dati]=i
    return IM[p,dati]
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c)+(1,)
MAT={}
def mat(nome,foto=None,t=1.,tinta=None,ru=None,em=None,sat=1.,met=0.):
    k=(nome,foto,t,tinta,em,ru)
    if k in MAT:return MAT[k]
    m=bpy.data.materials.new(nome);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=met
    if em:b.inputs['Emission Color'].default_value=lin(em[0]);b.inputs['Emission Strength'].default_value=em[1]
    if foto:
        uv=N.nodes.new('ShaderNodeUVMap');uv.uv_map='UVMap';mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/t,1/t,1);N.links.new(uv.outputs[0],mp.inputs[0])
        def f(s,d):
            p=[q for q in(f'{DL}/t/{foto}_{s}.jpg',) if os.path.exists(q)]
            if not p:return None
            n=N.nodes.new('ShaderNodeTexImage');n.image=img(p[0],d);N.links.new(mp.outputs[0],n.inputs[0]);return n
        c=f('Diffuse',False) or f('diff',False);last=c.outputs[0]
        if sat!=1:h=N.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;N.links.new(last,h.inputs['Color']);last=h.outputs[0]
        if tinta:x=N.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;N.links.new(last,x.inputs[6]);x.inputs[7].default_value=lin(tinta);last=x.outputs[2]
        N.links.new(last,b.inputs['Base Color']);a=f('arm',True);n=f('nor_gl',True)
        if a:s=N.nodes.new('ShaderNodeSeparateColor');N.links.new(a.outputs[0],s.inputs[0]);N.links.new(s.outputs[1],b.inputs['Roughness'])
        if n:q=N.nodes.new('ShaderNodeNormalMap');q.uv_map='UVMap';N.links.new(n.outputs[0],q.inputs['Color']);N.links.new(q.outputs[0],b.inputs['Normal'])
    else:b.inputs['Base Color'].default_value=lin(tinta or '#888888')
    if ru is not None and not foto:b.inputs['Roughness'].default_value=ru
    MAT[k]=m;return m
def ogg(nome,me,m,loc=(0,0,0),rot=(0,0,0),sc_=1):
    o=bpy.data.objects.new(nome,me);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(sc_,)*3 if not hasattr(sc_,'__len__') else sc_
    if m is not None:me.materials.append(m)
    return o
def scat(p,s,m,rot=(0,0,0),sm=.006,ori=0,nome='s'):  # scatola col centro in p, spigoli smussati, uv in metri (ori 1: vena in verticale)
    x,y,z=[v/2 for v in s];bm=bmesh.new();bmesh.ops.create_cube(bm,size=2,matrix=Matrix.Diagonal((x,y,z,1)))
    if sm:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(sm,min(x,y,z)*.6),segments=2,profile=.7,affect='EDGES')
    L=bm.loops.layers.uv.new('UVMap');o=(random.random()*3,random.random()*3)
    for f in bm.faces:
        n=f.normal;a=max(range(3),key=lambda i:abs(n[i]))
        for l in f.loops:
            c=l.vert.co;u,v=((c.y,c.z) if a==0 else (c.x,c.z) if a==1 else (c.x,c.y))
            if ori:u,v=v,u
            l[L].uv=(u+o[0],v+o[1])
        f.smooth=False
    me=bpy.data.meshes.new(nome);bm.to_mesh(me);bm.free();return ogg(nome,me,m,p,rot)
def giro(prof,m,p,n=28,rot=(0,0,0),t=1.,sc_=1):  # solido di rotazione [(r,z)]
    bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap');R=[[bm.verts.new((r*math.cos(a),r*math.sin(a),z)) for a in(i*2*math.pi/n for i in range(n))] for r,z in prof]
    for j in range(len(prof)-1):
        for i in range(n):
            f=bm.faces.new((R[j][i],R[j][(i+1)%n],R[j+1][(i+1)%n],R[j+1][i]));f.smooth=True
            for l,(u,v) in zip(f.loops,((i/n,j),((i+1)/n,j),((i+1)/n,j+1),(i/n,j+1))):l[L].uv=(u*t,v*t*.2)
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();return ogg('g',me,m,p,rot,sc_)
def corda(P,r,m,n=8):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1;cu.resolution_u=2;s=cu.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=3
    for q,p in zip(s.points,P):q.co=(*p,1)
    o=bpy.data.objects.new('corda',cu);bpy.context.collection.objects.link(o);d=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(d));bpy.data.objects.remove(o)
    if not me.uv_layers:me.uv_layers.new(name='UVMap')
    me.uv_layers[0].name='UVMap'
    return ogg('corda',me,m)
CACHE={}
def modello(n,p,rz=0,s=1.,tri=6000,solo=None,rx=0,ry=0,alt=None):  # modello di Poly Haven: unito, alleggerito, appoggiato a terra; alt = altezza voluta in metri
    k=(n,tri,str(solo))
    if k not in CACHE:
        pri=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{DL}/m/{n}/{n}.gltf');nu=[o for o in bpy.data.objects if o not in pri];bpy.context.view_layer.update();ms=[]
        for o in nu:
            if o.type!='MESH' or solo and not any(q in o.name for q in solo):continue
            me=o.data.copy();me.transform(o.matrix_world)
            if me.uv_layers:me.uv_layers.active.name='UVMap'
            ms.append(me)
        bm=bmesh.new();MM=[]
        for me in ms:
            off=len(MM);MM+=list(me.materials);t=me.copy();
            for f in t.polygons:f.material_index+=off
            bm.from_mesh(t)
        for o in nu:bpy.data.objects.remove(o)
        me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free()
        for m in MM:me.materials.append(m)
        # i vetri nella cottura verrebbero neri: via (quadrante dell'orologio, lumi)
        ve={i for i,m in enumerate(MM) if m and m.use_nodes and any(q.type=='BSDF_PRINCIPLED' and (q.inputs['Transmission Weight'].default_value>.3 or 'glass' in m.name.lower()) for q in m.node_tree.nodes)}
        if ve and len(ve)<len(MM):bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in ve],context='FACES');bm.to_mesh(me);bm.free();print('vetri via',n)
        nt=sum(len(f.vertices)-2 for f in me.polygons)
        if nt>tri:
            o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=tri/nt;dg=bpy.context.evaluated_depsgraph_get();m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);me=m2
        v=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',v);v=v.reshape(-1,3);lo,hi=v.min(0),v.max(0);me.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])));CACHE[k]=(me,hi-lo)
    me,d=CACHE[k];s=alt/d[2] if alt else s;return ogg(n,me.copy(),None,p,(rx,ry,rz),s)
def sfuso(p,c,i,r=.04):l=bpy.data.lights.new('l','POINT');l.color=lin(c)[:3];l.energy=i;l.shadow_soft_size=r;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;return o
X0,X1,Y0,Y1,H=-3.7,3.7,-3.6,2.4,2.95
NOME,VISTE,OCCHI_,CAMB='bottega',(('a',(0,-2.45,1.62),(0,.60,1.445),38.5),('b',(.32,-1.95,1.52),(2.05,-.02,1.13),40)),None,((.75,-2.35,1.66),(-.55,1.0,1.22),46)
for _f in ['bottega_stanza.py']+([os.environ['STANZA']+'_stanza.py'] if os.environ.get('STANZA') else []):exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),_f)).read(),_f,'exec'))  # STANZA=circolo: l'altra stanza, coi suoi pezzi al posto di questi
def camera(e,t,f):
    c=bpy.data.cameras.new('c');c.lens_unit='FOV';c.sensor_fit='VERTICAL';c.angle=math.radians(f);o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=e;o.rotation_euler=(Vector(t)-Vector(e)).to_track_quat('-Z','Y').to_euler();sc.camera=o
if FASE=='anteprima':
    FU,*m=stanza();merce(*m);luci();sc.cycles.samples=int(os.environ.get('SPP','32'));sc.cycles.use_denoising=True;sc.render.resolution_x,sc.render.resolution_y=MIS,int(MIS*.5375);print('triangoli',sum(len(p.vertices)-2 for o in bpy.data.objects if o.type=='MESH' for p in o.data.polygons),flush=True)
    for n,e,t,f in VISTE:
        if n not in os.environ.get('VI','abcd'):continue
        camera(e,t,f);sc.render.filepath=f'{OUT}/{NOME[:3]}_{n}.png';bpy.ops.render.render(write_still=True)
# ───────── cottura: si tengono solo le facce che si possono vedere, tutte in un foglio, con la luce gia' dentro
def unisci(oo,nome):
    bpy.ops.object.select_all(action='DESELECT')
    for o in oo:o.select_set(True)
    bpy.context.view_layer.objects.active=oo[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);bpy.ops.object.join();o=bpy.context.view_layer.objects.active;o.name=nome;return o
def foglio(n,s,dati=False):
    i=bpy.data.images.new(n,s,s,alpha=False,float_buffer=True);i.colorspace_settings.name='Non-Color';return i
def bersaglio(o,i):
    for m in o.data.materials:
        N=m.node_tree;t=N.nodes.get('BERS') or N.nodes.new('ShaderNodeTexImage');t.name='BERS';t.image=i
        if not t.inputs[0].links:u=N.nodes.new('ShaderNodeUVMap');u.uv_map='cotto';N.links.new(u.outputs[0],t.inputs[0])
        for q in N.nodes:q.select=False
        t.select=True;N.nodes.active=t
def leggi(i,s):a=np.empty(s*s*4,'f4');i.pixels.foreach_get(a);return a.reshape(s,s,4)[...,:3]
def pulisci(a,alb):  # Open Image Denoise 1.4 (pacchetto pip oidn) in un processo a parte: la sua libreria di thread litiga con quella di bpy
    import subprocess;np.save(OUT+'/_a.npy',np.ascontiguousarray(a,'f4'));np.save(OUT+'/_b.npy',np.ascontiguousarray(alb,'f4'));L=os.environ['OIDN'];q="""
import sys,numpy as np;sys.path.insert(0,sys.argv[1]);import oidn;a,b=np.load(sys.argv[2]+'/_a.npy'),np.load(sys.argv[2]+'/_b.npy');h,w=a.shape[:2];o=np.zeros_like(a);d=oidn.NewDevice();oidn.CommitDevice(d);f=oidn.NewFilter(d,'RT')
for n,x in(('color',a),('albedo',b),('output',o)):oidn.SetSharedFilterImage(f,n,x,oidn.FORMAT_FLOAT3,w,h)
import ctypes;g=ctypes.CDLL('libOpenImageDenoise.so.1').oidnSetFilter1b;g.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_bool];g(f,b'hdr',True);oidn.CommitFilter(f);oidn.ExecuteFilter(f);print('oidn',oidn.GetDeviceError(d));np.save(sys.argv[2]+'/_c.npy',o)"""
    print(subprocess.run(['python3','-c',q,L,OUT],env={**os.environ,'LD_LIBRARY_PATH':L+'/oidn/lib.linux.x64'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True).stdout.strip()[-400:],flush=True);o=np.load(OUT+'/_c.npy');[os.remove(OUT+f'/_{k}.npy') for k in'abc'];return o
def visibili(o,occhi):  # indici delle facce viste da almeno un occhio
    from mathutils.bvhtree import BVHTree
    me=o.data;me.calc_loop_triangles();P=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);pol=[tuple(p.vertices) for p in me.polygons];T=BVHTree.FromPolygons(P.tolist(),pol);ok=np.zeros(len(pol),bool);dis=np.full(len(pol),99.)
    for i,p in enumerate(me.polygons):
        c=np.array(p.center);n=np.array(p.normal);vv=P[list(p.vertices)];pun=[c]+[c+(v-c)*.86 for v in vv]+([c+(v-c)*.45 for v in vv] if p.area>.004 else [])
        for e in occhi:
            if (e-c)@n<=-.02:continue
            for q in pun:
                d=e-q;l=float(np.sqrt(d@d));h=T.ray_cast(Vector(q+d/l*.004+n*.002),Vector(d/l),l-.01)
                if h[0] is None:ok[i]=True;dis[i]=min(dis[i],l);break
            if ok[i]:break
    return ok,dis
def pack(a):
    import zlib,base64
    if a.ndim==1:a=a.reshape(-1,1)
    a=a.astype('i4');d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i4'));z=((d<<1)^(d>>31)).astype('u4');b=max(1,(int(z.max()).bit_length()+7)//8);s=b''.join(((z>>(8*i))&255).astype('u1').T.tobytes() for i in range(b));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def esporta(o,uvn,norm=False):  # Y in alto, z verso chi guarda: (x,z,-y)
    me=o.data;me.calc_loop_triangles();n=len(me.loop_triangles);L=np.empty(n*3,'i4');me.loop_triangles.foreach_get('loops',L);V=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',V);P=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3)[V[L]];U=np.empty(len(me.loops)*2,'f4');me.uv_layers[uvn].data.foreach_get('uv',U);U=U.reshape(-1,2)[L];N=np.empty(len(me.loops)*3,'f4');me.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)[L]
    q=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1);P,N=q(P),q(N);lo,hi=P.min(0),P.max(0);p=np.round((P-lo)/(hi-lo)*65535).astype('i8');u=np.round(np.clip(U,0,1)*65535).astype('i8');k=np.c_[p,u,np.round(N*(30 if norm else 0)).astype('i8')];_,f,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1);of=np.argsort(f);r=np.empty_like(of);r[of]=np.arange(len(of));f=f[of];I=r[inv]
    J=dict(lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pack(p[f]),u=pack(u[f]),i=pack(I))
    if norm:J['q']=pack(np.round(N[f]*127))
    return J,len(f),n
def webp(a,f,q):  # l'ambiente di bpy non ha PIL: ci pensa il python di sistema
    import subprocess;np.save(OUT+'/_w.npy',(np.clip(a[::-1],0,1)*255+.5).astype('u1'));subprocess.run(['python3','-c',"import sys,numpy as np;from PIL import Image;Image.fromarray(np.load(sys.argv[1])).save(sys.argv[2],quality=int(sys.argv[3]),method=6)",OUT+'/_w.npy',f,str(q)],check=True);os.remove(OUT+'/_w.npy')
OCCHI=[np.array(e) for e in((0,-2.45,1.62),(.12,-2.45,1.66),(-.12,-2.45,1.58),(.25,-3.2,1.62),(.1,-2.9,1.62),(.32,-1.95,1.52),(.45,-1.95,1.56),(.2,-2.0,1.48),(.5,-2.6,1.55),(.2,-2.2,1.6))]
OCCHI=OCCHI_ or OCCHI
if FASE=='cuoci':
    import time;t0=time.time();FU,*m=stanza();merce(*m);luci();oo=[o for o in bpy.data.objects if o.type=='MESH' and o!=FU];S=unisci(oo,'S')
    while len(S.data.uv_layers)>1:S.data.uv_layers.remove(S.data.uv_layers[-1])
    ok,dis=visibili(S,OCCHI);print('facce',len(ok),'viste',int(ok.sum()),round(time.time()-t0),'s',flush=True)
    bm=bmesh.new();bm.from_mesh(S.data);bm.faces.ensure_lookup_table();R_=S.copy();R_.data=S.data.copy();bpy.context.collection.objects.link(R_);bmesh.ops.delete(bm,geom=[f for f,k in zip(bm.faces,ok) if not k],context='FACES');bm.to_mesh(S.data);bm.free();b2=bmesh.new();b2.from_mesh(R_.data);b2.faces.ensure_lookup_table();bmesh.ops.delete(b2,geom=[f for f,k in zip(b2.faces,ok) if k],context='FACES');b2.to_mesh(R_.data);b2.free();dis=dis[ok]
    S.data.uv_layers.new(name='cotto');S.data.uv_layers.active=S.data.uv_layers['cotto'];bpy.ops.object.select_all(action='DESELECT');S.select_set(True);bpy.context.view_layer.objects.active=S;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(58),island_margin=0,area_weight=0,correct_aspect=False,scale_to_bounds=False);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.object.mode_set(mode='OBJECT')
    # chi e' vicino a chi guarda prende piu' foglio: isole = facce unite per coordinate uguali
    me=S.data;uv=np.empty(len(me.loops)*2,'f4');me.uv_layers['cotto'].data.foreach_get('uv',uv);uv=uv.reshape(-1,2);vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);ls=np.empty(len(me.polygons),'i4');me.polygons.foreach_get('loop_start',ls);lt=np.empty(len(me.polygons),'i4');me.polygons.foreach_get('loop_total',lt);fp=np.repeat(np.arange(len(ls)),lt);k=np.c_[vi,np.round(uv*2e4).astype('i8')];_,inv=np.unique(k,axis=0,return_inverse=True);inv=inv.reshape(-1);par=np.arange(len(ls))
    from collections import defaultdict
    def tr(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    pr={}
    for f,v in zip(fp.tolist(),inv.tolist()):
        if v in pr:a,b=tr(pr[v]),tr(f);par[a]=b
        pr[v]=f
    ra=np.array([tr(i) for i in range(len(ls))]);_,isl=np.unique(ra,return_inverse=True);isl=isl.reshape(-1);d=np.full(isl.max()+1,99.);np.minimum.at(d,isl,dis);nz=np.zeros(isl.max()+1);ar=np.array([q.area for q in me.polygons]);np.add.at(nz,isl,ar*np.array([q.normal.z for q in me.polygons]));at=np.zeros(isl.max()+1);np.add.at(at,isl,ar);gr=at>1.;w=(np.clip(2.6/d,.42,1.5)*np.where(gr&(nz/at<-.5),.36,np.where(gr&(nz/at>.5),.55,np.where(gr,.72,1.25))))[isl][fp]  # soffitto, pavimento e pareti grandi: meno foglio, piu' alla merce
    w=w.astype('f8');c=np.zeros((isl.max()+1,2));n=np.zeros(isl.max()+1);np.add.at(c,isl[fp],uv);np.add.at(n,isl[fp],1);c/=n[:,None];uv=(c[isl[fp]]+(uv-c[isl[fp]])*w[:,None]).astype('f4');me.uv_layers['cotto'].data.foreach_set('uv',uv.ravel());print('isole',len(n),flush=True)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(rotate=True,scale=True,margin_method='FRACTION',margin=1.6/MIS,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT');print('foglio pronto',round(time.time()-t0),'s',flush=True)
    J,nv,nt=esporta(S,'cotto');json.dump(J,open(OUT+f'/{NOME}.json','w'),separators=(',',':'));print('vertici',nv,'triangoli',nt,os.path.getsize(OUT+f'/{NOME}.json')//1024,'KB',flush=True)
    camera(*CAMB);sc.render.bake.margin=6;sc.render.bake.view_from='ACTIVE_CAMERA';sc.render.bake.use_clear=True;sc.cycles.use_denoising=False;sc.cycles.max_bounces=6
    A=foglio('alb',MIS);bersaglio(S,A);sc.cycles.samples=4;sc.render.bake.use_pass_direct=False;sc.render.bake.use_pass_indirect=False;sc.render.bake.use_pass_color=True;bpy.ops.object.bake(type='DIFFUSE');alb=leggi(A,MIS);np.save(OUT+'/alb.npy',alb.astype('f2'));print('colore',round(time.time()-t0),'s',flush=True)
    B=foglio('luce',MIS);bersaglio(S,B);sc.cycles.samples=int(os.environ.get('SPP','48'));sc.render.bake.use_pass_direct=True;sc.render.bake.use_pass_indirect=True;bpy.ops.object.bake(type='COMBINED');x=leggi(B,MIS);np.save(OUT+'/luce.npy',x.astype('f2'));print('luce',round(time.time()-t0),'s',flush=True)
    y=pulisci(x,np.clip(alb,0,1));np.save(OUT+'/pulita.npy',y.astype('f2'));webp(np.power(np.clip(y/4,0,1),1/2.6),OUT+f'/{NOME}.webp',86);print('fatto',round(time.time()-t0),'s',os.path.getsize(OUT+f'/{NOME}.webp')//1024,'KB',flush=True)
if FASE=='rifinisci':  # solo l'ultimo passo, dai file di una cottura gia' fatta
    x,alb=(np.load(OUT+f'/{k}.npy').astype('f4') for k in('luce','alb'));y=pulisci(x,np.clip(alb,0,1));np.save(OUT+'/pulita.npy',y.astype('f2'));print('media',y.mean((0,1)),'max',y.max());webp(np.power(np.clip(y/4,0,1),1/2.6),OUT+f'/{NOME}.webp',86);print('KB',os.path.getsize(OUT+f'/{NOME}.webp')//1024)
# ───────── i pezzi in vendita: forme proprie o modelli CC0, ognuno con un riquadro 512 del foglio (colore + metallo in alfa; rilievo xy + ruvidita')
def pezzi():
    leg=mat('leg','fine_grained_wood',.5,'#c98f5a');ott=mat('ott',tinta='#d0a04a',ru=.22,met=1.);acc=mat('acc',tinta='#c8ccce',ru=.22,met=1.);ner=mat('ner',tinta='#17191b',ru=.6);ara=mat('ara',tinta='#d8481a',ru=.34);ros=mat('ros',tinta='#a3211a',ru=.4);gia=mat('gia',tinta='#d9a514',ru=.32);car=mat('car',tinta='#e6d9b8',ru=.85);ghi=mat('ghi',tinta='#dcebf2',ru=.12);terr=mat('terr',tinta='#3a2718',ru=.95);ver=mat('ver',tinta='#c97a6a',ru=.4);sar=mat('sar',tinta='#8fa3b0',ru=.25,met=.55);rosa=mat('rosa',tinta='#b5605a',ru=.45);cer=mat('cer',tinta='#8f1a18',ru=.3);ver2=mat('ver2',tinta='#2f6b4f',ru=.45);R=random.uniform;O={}
    def P(nome,f):
        pri=set(bpy.data.objects);f();nu=[o for o in bpy.data.objects if o not in pri and o.type=='MESH'];o=unisci(nu,nome)
        while len(o.data.uv_layers)>1:o.data.uv_layers.remove(o.data.uv_layers[-1])
        O[nome]=o
    P('kit',lambda:modello('metal_toolbox',(0,0,0),rz=0,tri=9000,alt=.20))
    def pastura():
        modello('wooden_bucket_01',(0,0,0),tri=6000,alt=.30);giro([(0,.150),(.105,.146),(.112,.140)],terr,(0,0,0),26)
        for i in range(34):
            a,r=R(0,6.3),.092*math.sqrt(R(0,1));giro([(0,-.034),(.007,-.026),(.0125,-.008),(.0115,.010),(.005,.024),(.0085,.034),(0,.031)],(sar,sar,rosa)[i%3],(r*math.cos(a),r*math.sin(a),.152+R(0,.022)),9,rot=(R(1.1,2.0),R(-.4,.4),R(0,6.3)),sc_=R(.8,1.25))
    P('pastura',pastura)
    def razzo():
        giro([(0,0),(.0165,0),(.0165,.118),(.0145,.120),(.0145,.02),(0,.02)],ara,(0,0,.105),28,rot=(0,math.pi/2,0));scat((-.012,0,.103),(.060,.030,.050),ara,sm=.007);scat((-.040,0,.050),(.036,.027,.105),ner,rot=(0,.28,0),sm=.010);corda([(-.005,0,.080),(.004,0,.055),(-.012,0,.045),(-.030,0,.050)],.0028,acc);corda([(.006,0,.078),(.003,0,.066),(-.004,0,.060)],.003,ner);scat((-.046,0,.134),(.012,.010,.016),ner,rot=(0,-.5,0),sm=.003)
        for i,(x,y,a) in enumerate(((.075,-.060,.4),(.11,-.018,1.1),(.02,-.082,-.3))):giro([(0,0),(.0135,0),(.0135,.012),(.0128,.013),(.0128,.075),(0,.075)],(ros,ver2,ros)[i],(x,y,.0135),22,rot=(math.pi/2,0,a));giro([(0,-.0005),(.0142,-.0005),(.0142,.006),(.013,.012)],ott,(x,y,.0136),22,rot=(math.pi/2,0,a))
    P('razzo',razzo);P('olio',lambda:modello('oil_tin',(0,0,0),tri=6000,alt=.27))
    def ghiaccio():
        for x,y,s in((0,-.13,(.40,.018,.17)),(0,.13,(.40,.018,.17)),(-.19,0,(.018,.25,.17)),(.19,0,(.018,.25,.17))):scat((x,y,.095),s,mat('cas',tinta='#2f79a8',ru=.42),sm=.005)
        scat((0,0,.012),(.38,.26,.02),mat('cas',tinta='#2f79a8',ru=.42),sm=.004);scat((0,0,.105),(.35,.235,.09),ghi,sm=.02)
        for i in range(120):s=R(.020,.038);scat((R(-.165,.165),R(-.105,.105),.150+R(0,.036)),(s,s*R(.7,1),s*R(.6,1)),ghi,rot=(R(0,3),R(0,3),R(0,3)),sm=.004)
    P('ghiaccio',ghiaccio)
    def caffe():modello('plastic_thermos',(0,0,0),tri=7000,alt=.31);giro([(0,.004),(.030,.004),(.034,.010),(.041,.075),(.0395,.076),(.033,.012),(0,.012)],acc,(.13,-.03,0),28);giro([(0,.060),(.0378,.060)],mat('caf',tinta='#24120a',ru=.08),(.13,-.03,0),24);corda([(.168,-.03,.062),(.196,-.03,.058),(.196,-.03,.028),(.165,-.03,.022)],.0042,acc)
    P('caffe',caffe)
    def bombola():
        giro([(0,0),(.072,0),(.078,.008),(.078,.075),(.0735,.078)],ner,(0,0,0),36);giro([(.0725,.07),(.0725,.40),(.069,.43),(.058,.455),(.038,.470),(.022,.476),(.020,.49),(0,.49)],gia,(0,0,0),40);giro([(.0735,.20),(.0735,.225)],ner,(0,0,0),40);giro([(.0735,.33),(.0735,.355)],ner,(0,0,0),40);giro([(0,.48),(.019,.48),(.019,.525),(.014,.53),(0,.53)],acc,(0,0,0),20);giro([(0,0),(.013,0),(.013,.05),(0,.05)],acc,(.0,0,.508),18,rot=(0,math.pi/2,0));giro([(0,0),(.022,0),(.025,.006),(.025,.020),(.022,.026),(0,.026)],ner,(.048,0,.508),12,rot=(0,math.pi/2,0));scat((-.022,0,.512),(.026,.034,.040),acc,sm=.005);corda([(-.036,0,.515),(-.11,-.02,.50),(-.135,-.03,.36),(-.115,-.035,.22),(-.10,-.075,.12)],.0062,ner);giro([(0,0),(.028,0),(.031,.005),(.031,.018),(.026,.024),(0,.024)],ner,(-.098,-.078,.105),24,rot=(1.3,0,-.7))
    P('bombola',bombola)
    def polizza():
        giro([(0,-.15),(.020,-.15),(.0225,-.149),(.0225,.149),(.020,.15),(0,.15)],car,(0,.045,.0225),30,rot=(0,math.pi/2,.18));giro([(.0232,-.012),(.0232,.012)],cer,(0,.045,.0225),30,rot=(0,math.pi/2,.18))
        bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap');n,m=16,20;V=[[bm.verts.new((-.145+.29*i/n,-.21+.23*j/m,.003+.012*math.exp(-j*.35)+.006*math.sin(i*.35)*math.exp(-(m-j)*.2)+.018*max(0,(j/m-.86))/.14)) for i in range(n+1)] for j in range(m+1)]
        for j in range(m):
            for i in range(n):
                f=bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]));f.smooth=True
                for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):l[L].uv=(a/n,b/m)
        me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();ogg('c',me,car)
        for j in range(9):scat((-.02 if j%3!=2 else -.05,-.01-.0175*j,.0125),((.21 if j%3!=2 else .15),.0035,.0006),ner,sm=0)
        giro([(0,0),(.024,0),(.0255,.003),(.023,.007),(.018,.0062),(.017,.0085),(0,.0085)],cer,(.095,-.17,.010),26);corda([(.090,-.175,.012),(.115,-.205,.008),(.135,-.215,.005)],.0034,cer)
    P('polizza',polizza);P('dritta',lambda:modello('seadogs_compass',(0,0,0),tri=12000,alt=.13))
    def esca():
        giro([(0,0),(.092,0),(.095,.004),(.095,.064),(.0925,.064),(.0925,.010),(0,.010)],mat('lat',tinta='#7d8f86',ru=.35,met=.8),(0,0,0),44);giro([(0,.046),(.05,.050),(.0922,.044)],terr,(0,0,0),30)
        for i in range(26):
            a,r=R(0,6.3),.070*math.sqrt(R(0,1));x,y=r*math.cos(a),r*math.sin(a);b=R(0,6.3);Q=[]
            for k in range(8):Q.append((x,y,.050+.007*abs(math.sin(k*1.1+i))));b+=R(-.9,.9);x+=.010*math.cos(b);y+=.010*math.sin(b)
            corda(Q,R(.0026,.0036),ver)
        giro([(0,0),(.096,0),(.098,.003),(.098,.012),(.096,.012),(.0955,.004),(0,.004)],mat('lat',tinta='#7d8f86',ru=.35,met=.8),(.125,.05,.075),44,rot=(0,1.05,.35))
    P('esca',esca)
    def corno():
        prof=[(.012,0),(.013,.06),(.016,.13),(.022,.20),(.033,.26),(.052,.305),(.080,.335),(.112,.352),(.116,.356),(.112,.357),(.078,.341),(.050,.311),(.030,.266),(.018,.20),(.010,.13)]
        for y,s in((-.055,1.),(.075,.80)):giro(prof,ott,(-.17,y,.155 if s==1 else .17),40,rot=(0,math.pi/2,0),sc_=s)
        scat((-.19,.01,.155),(.075,.22,.055),ner,sm=.012);scat((-.19,.01,.012),(.13,.24,.022),leg,sm=.006);scat((-.19,-.055,.075),(.022,.022,.11),acc,sm=.004);scat((-.19,.075,.075),(.022,.022,.11),acc,sm=.004)
        for x in(-.235,-.145):
            for y in(-.085,.105):giro([(0,0),(.008,0),(.008,.005),(0,.006)],ott,(x,y,.023),6)
    P('corno',corno);return O
if FASE in('oggetti','icone'):
    O=pezzi();NO=list(O);print({k:sum(len(p.vertices)-2 for p in o.data.polygons) for k,o in O.items()},flush=True)
    if FASE=='icone':
        W.node_tree.nodes['Background'].inputs[0].default_value=(.62,.70,.78,1);W.node_tree.nodes['Background'].inputs[1].default_value=.9;sc.render.film_transparent=True;sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.render.resolution_x=sc.render.resolution_y=192;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
        l=sfuso((-.9,-1.2,1.5),'#ffe2bc',60,.25);l2=sfuso((1.1,-.2,1.0),'#a9ccff',22,.2)
        for i,k in enumerate(NO[:10]):
            for q,o in O.items():o.hide_render=q!=k
            o=O[k];v=[Vector(c) for c in o.bound_box];lo,hi=np.min(v,0),np.max(v,0);c=(lo+hi)/2;r=float(np.linalg.norm(hi-lo))/2;o.rotation_euler=(0,0,{'razzo':.35,'polizza':.5,'kit':-.45,'ghiaccio':-.4}.get(k,-.5));c=np.array(o.rotation_euler.to_matrix()@Vector(c));e=c+np.array([.0,-1.,.62])/1.177*r*4.3;camera(tuple(e),tuple(c),27);l.location=tuple(c+np.array([-.9,-1.2,1.5])*r*2.6);l.data.energy=60*(r*2.6)**2;l2.location=tuple(c+np.array([1.1,-.2,1.0])*r*2.6);l2.data.energy=26*(r*2.6)**2;sc.render.filepath=f'{OUT}/ic_{i}.png';bpy.ops.render.render(write_still=True)
    else:
        Q=512;nc=4;nr=-(-len(NO)//nc);CC=np.zeros((nr*Q,nc*Q,4),'f4');NN=np.zeros((nr*Q,nc*Q,4),'f4');NN[...,:2]=.5;NN[...,3]=1;OUTJ={};sc.cycles.samples=6;sc.render.bake.margin=8;sc.render.bake.use_clear=True;sc.cycles.use_denoising=False
        for i,k in enumerate(NO):
            for q,o in O.items():o.hide_render=q!=k
            o=O[k];o.data.uv_layers.new(name='cotto');o.data.uv_layers.active=o.data.uv_layers['cotto'];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=0);bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,scale=True,margin_method='FRACTION',margin=3./Q,shape_method='AABB');bpy.ops.object.mode_set(mode='OBJECT')
            I=foglio('f'+k,Q);bersaglio(o,I);px=lambda:np.array(I.pixels[:],'f4').reshape(Q,Q,4);r,c=i//nc,i%nc;y0=(nr-1-r)*Q
            sc.render.bake.use_pass_direct=sc.render.bake.use_pass_indirect=False;sc.render.bake.use_pass_color=True;me=[(m,m.node_tree.nodes['Principled BSDF']) for m in o.data.materials if m.node_tree.nodes.get('Principled BSDF')];
            # metallo: letto a parte, poi azzerato perche' il colore dei metalli non sparisca dalla cottura del diffuso
            NT=[]
            for m,b in me:
                s=b.inputs['Metallic'];lk=s.links[0].from_socket if s.links else None;v=s.default_value;NT.append((m,b,lk,v))
                e=b.inputs['Emission Color'];st=b.inputs['Emission Strength'];st.default_value=1
                if lk:m.node_tree.links.new(lk,e)
                else:e.default_value=(v,v,v,1)
            bpy.ops.object.bake(type='EMIT');met=px()[...,0]
            for m,b,lk,v in NT:
                e=b.inputs['Emission Color'];[m.node_tree.links.remove(l) for l in list(e.links)];b.inputs['Emission Strength'].default_value=0;s=b.inputs['Metallic'];[m.node_tree.links.remove(l) for l in list(s.links)];s.default_value=0
            bpy.ops.object.bake(type='DIFFUSE');col_=px();bpy.ops.object.bake(type='ROUGHNESS');ru=px()[...,0];bpy.ops.object.bake(type='NORMAL',normal_space='TANGENT');no=px()
            CC[y0:y0+Q,c*Q:c*Q+Q,:3]=np.where(col_[...,:3]<=.0031308,col_[...,:3]*12.92,1.055*np.clip(col_[...,:3],0,None)**(1/2.4)-.055);CC[y0:y0+Q,c*Q:c*Q+Q,3]=np.clip(met,.004,1);NN[y0:y0+Q,c*Q:c*Q+Q,:2]=no[...,:2];NN[y0:y0+Q,c*Q:c*Q+Q,2]=ru
            uv=o.data.uv_layers['cotto'].data;a=np.empty(len(uv)*2,'f4');uv.foreach_get('uv',a);a=a.reshape(-1,2);a=(a+[c,nr-1-r])/[nc,nr];uv.foreach_set('uv',a.astype('f4').ravel());J,nv,nt=esporta(o,'cotto',True);OUTJ[k]=J;print(k,nv,nt,flush=True)
        json.dump(OUTJ,open(OUT+'/oggetti.json','w'),separators=(',',':'));np.save(OUT+'/_o.npy',np.stack([(np.clip(x[::-1],0,1)*255+.5).astype('u1') for x in(CC,NN)]))
        import subprocess;subprocess.run(['python3','-c',"import sys,numpy as np;from PIL import Image;a=np.load(sys.argv[1]+'/_o.npy');Image.fromarray(a[0],'RGBA').save(sys.argv[1]+'/oggetti_c.webp',quality=88,method=6,exact=True);Image.fromarray(a[1][...,:3]).save(sys.argv[1]+'/oggetti_n.webp',quality=90,method=6)",OUT],check=True);os.remove(OUT+'/_o.npy');print(os.path.getsize(OUT+'/oggetti.json')//1024,'KB')
