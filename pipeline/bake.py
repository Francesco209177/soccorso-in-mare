"""Lavora la barca in Blender: smussa gli spigoli, simula reti e telone, calcola la luce indiretta e quella della plafoniera, scrive boat.json.
uso: python bake.py <cartella con .f32 e meta.json> <boat.json> <fase> [campioni]
fasi indipendenti, anche in parallelo: smussi (serve MOB=<cartella npz degli oggetti scansionati>), telone, mucchio0, mucchio1, appesa; poi: luce; poi: scrivi (livelli di dettaglio e boat.json)
Ogni pezzo porta il suo nome (tag, per muoverlo o staccarlo nella pagina) e se sta dentro la cabina (den)."""
import bpy,bmesh,addon_utils,numpy as np,json,sys,time,base64,zlib,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
SRC,OUT=sys.argv[1],sys.argv[2];FASE=sys.argv[3];SPP=int(sys.argv[4]) if len(sys.argv)>4 else 48
import pickle,glob
T0=time.time();log=lambda *a:print(f'{time.time()-T0:6.1f}s',*a,flush=True)
addon_utils.enable('cycles');bpy.ops.wm.read_factory_settings(use_empty=True);addon_utils.enable('cycles')
sc=bpy.context.scene;META=json.load(open(SRC+'/meta.json'));meta,PERNI,MOD=META['parti'],META['perni'],META['mod'];PLO=np.array(META.get('plo',[0,0,0]),float);   # dove sta la plancia di questo modello: le maglie della cabina si scrivono rispetto a lei
rng=np.random.default_rng(7)
out={}   # (materiale, dentro) -> lista di (P,N,UV,edge,indici,nome)
def put(k,P,N,U,E,I,t='',d=0):out.setdefault((k,d),[]).append((P.astype('f4'),N.astype('f4'),U.astype('f4'),E.astype('f4'),I.astype('i8'),t))
CRUDI=('glass','deck','vetro','carta','lume','foto')
def dedupe(A,I=None):
    q=np.round(A*np.array([2e4]*3+[400]*3+[4e3]*2+[1]*(A.shape[1]-8))).astype('i8');_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True)
    order=np.argsort(f);rank=np.empty_like(order);rank[order]=np.arange(len(order));return A[f[order]],rank[inv.reshape(-1)]
def tess(D,I,L=.42):  # divide i lati piu' lunghi di L: la luce per vertice ha bisogno di punti vicini
    F=I.reshape(-1,3)
    for _ in range(8):
        a=F;b=np.roll(F,-1,1);lon=np.linalg.norm(D[a,:3]-D[b,:3],axis=2)>L
        if not lon.any():break
        # soglia sul lato, uguale per le due facce che lo condividono: nessuna fessura
        e=np.sort(np.stack([a[lon],b[lon]],1),1);u,inv=np.unique(e,axis=0,return_inverse=True);m=(D[u[:,0]]+D[u[:,1]])/2;m[:,3:6]/=np.linalg.norm(m[:,3:6],axis=1)[:,None]+1e-9
        mid=np.full(F.shape,-1);mid[lon]=inv.reshape(-1)+len(D);D=np.concatenate([D,m]);n=lon.sum(1);out_=[F[n==0]]
        for k in(1,2,3):
            q=n==k
            if not q.any():continue
            f,md,lg=F[q],mid[q],lon[q]
            r=(lg.argmax(1) if k==1 else ((~lg).argmax(1)+1)%3 if k==2 else np.zeros(len(f),int));ix=(np.arange(3)[None]+r[:,None])%3;f=np.take_along_axis(f,ix,1);md=np.take_along_axis(md,ix,1);A,B,C=f.T;x,y,z=md.T
            T={1:[(A,x,C),(x,B,C)],2:[(x,B,y),(A,x,y),(A,y,C)],3:[(A,x,z),(x,B,y),(z,y,C),(x,y,z)]}[k];out_+=[np.stack(t,1) for t in T]
        F=np.concatenate(out_)
    return D,F.reshape(-1)
def griglia(ob,L):  # pannelli piatti con le finestre: ritriangola su una griglia regolare, cosi' la luce per vertice non fa pieghe sulle schegge lunghe
    bm=bmesh.new();bm.from_mesh(ob.data);bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=2e-5);bmesh.ops.dissolve_limit(bm,angle_limit=.004,use_dissolve_boundaries=False,verts=bm.verts[:],edges=bm.edges[:])
    lo=[min(v.co[a] for v in bm.verts) for a in range(3)];hi=[max(v.co[a] for v in bm.verts) for a in range(3)]
    for a in range(3):
        n=int((hi[a]-lo[a])/L);no=Vector([float(a==i) for i in range(3)])
        for i in range(1,n+1):
            c=lo[a]+(hi[a]-lo[a])*i/(n+1);g=[f for f in bm.faces if min(v.co[a] for v in f.verts)<c-1e-4 and max(v.co[a] for v in f.verts)>c+1e-4]
            if g:bmesh.ops.bisect_plane(bm,geom=list({x for f in g for x in (*f.verts,*f.edges)})+g,dist=1e-5,plane_co=[c if a==j else 0 for j in range(3)],plane_no=no)
    bmesh.ops.triangulate(bm,faces=bm.faces[:],quad_method='BEAUTY',ngon_method='BEAUTY');bm.to_mesh(ob.data);bm.free()
def newmesh(V,F,name='m'):
    me=bpy.data.meshes.new(name);me.from_pydata(V.tolist(),[],F.tolist());me.update();ob=bpy.data.objects.new(name,me);sc.collection.objects.link(ob);return ob
def read(me):
    me.calc_loop_triangles();n=len(me.loop_triangles);L=np.empty(n*3,'i4');me.loop_triangles.foreach_get('loops',L);VI=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',VI)
    P=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);N=np.empty(len(me.loops)*3,'f4');me.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)
    M=np.empty(len(me.polygons),'i4');me.polygons.foreach_get('material_index',M);PI=np.empty(n,'i4');me.loop_triangles.foreach_get('polygon_index',PI)
    return P[VI[L]],N[L],np.repeat(M[PI],3)
sg=bpy.data.materials.new('a'),bpy.data.materials.new('b')
if FASE=='smussi':
  for k,m in meta.items():
      A=np.fromfile(f'{SRC}/{k}.f32','f4').reshape(-1,8);bins={};rawI={}
      for s,c,raw,uv,tg,den in m['pc']:
          B=A[s:s+c];t=B[:,:3].reshape(-1,3,3);cr=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ar=np.linalg.norm(cr,axis=1).sum()/2;vol=abs(np.einsum('ij,ij->i',t[:,0]-t[0,0],cr).sum()/6);th=2*vol/max(ar,1e-9)
          if raw or k in CRUDI:rawI.setdefault((tg,den),[]).append((s,c));continue
          w=0 if th<.012 else round(min(max(.15*th,.0018),.018 if th>.5 else .010)/.0016)*.0016
          bins.setdefault((w,tg,den),[]).append((s,c))
      for (tg,den),ps in rawI.items():
          pia=[];
          if k in('white','crate','roof','legno','steel','inox'):   # pannelli grandi e piatti
              for s,c in ps:
                  t=A[s:s+c,:3].reshape(-1,3,3);ar=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1);n=A[s:s+c:3,3:6];f=A[s:s+c,3:6].reshape(-1,3,3)
                  if ar.sum()/2>.5 and np.abs(f-f[:,:1]).max()<.01 and ar[np.abs(n@n[ar.argmax()])>.999].sum()>.6*ar.sum():pia.append((s,c))
          ps=[p for p in ps if p not in pia]
          for s,c in pia:
              B=A[s:s+c];q=np.round(B[:,:3]*5e4).astype('i8');u,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);f3=inv.reshape(-1,3);f3=f3[(f3[:,0]!=f3[:,1])&(f3[:,1]!=f3[:,2])&(f3[:,0]!=f3[:,2])]
              ob=newmesh(B[:,:3][f],f3);griglia(ob,.17 if den else .26);ob.data.shade_flat();P,N,_=read(ob.data);bpy.data.objects.remove(ob);D,I=dedupe(np.concatenate([P,N,np.zeros((len(P),2),'f4')],1));put(k,D[:,:3],D[:,3:6],D[:,6:8],np.zeros(len(D)),I,tg,den);log('pannello',k,den,c//3,'->',len(I)//3)
          if not ps:continue
          B=np.concatenate([A[s:s+c] for s,c in ps]);D,I=tess(*dedupe(B),.32 if den else .42);put(k,D[:,:3],D[:,3:6],D[:,6:8],np.zeros(len(D)),I,tg,den)
      for (w,tg,den),ps in bins.items():
          V=[];F=[];o=0
          for s,c in ps:
              q=np.round(A[s:s+c,:3]*5e4).astype('i8');u,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);f3=inv.reshape(-1,3);f3=f3[(f3[:,0]!=f3[:,1])&(f3[:,1]!=f3[:,2])&(f3[:,0]!=f3[:,2])]
              V.append(A[s:s+c,:3][f]);F.append(f3+o);o+=len(u)
          V=np.concatenate(V);F=np.concatenate(F);ob=newmesh(V,F);me=ob.data
          if w:
              bm=bmesh.new();bm.from_mesh(me);bmesh.ops.join_triangles(bm,faces=bm.faces[:],angle_face_threshold=.03,angle_shape_threshold=.8);bm.to_mesh(me);bm.free()
              for x in sg:me.materials.append(x)
              b=ob.modifiers.new('b','BEVEL');b.width=w;b.segments=1 if den and w<.0045 else 2;b.limit_method='ANGLE';b.angle_limit=math.radians(50);b.use_clamp_overlap=True;b.material=1;b.miter_outer='MITER_ARC'
              dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
          me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(52))
          if w:
              # facce grandi piatte, smussi morbidi: normali pesate
              o2=bpy.data.objects.new('w',me);sc.collection.objects.link(o2);x=o2.modifiers.new('n','WEIGHTED_NORMAL');x.keep_sharp=True;x.weight=80;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o2.evaluated_get(dg));bpy.data.objects.remove(o2)
          P,N,E=read(me);bpy.data.objects.remove(ob);U=np.zeros((len(P),2),'f4')
          if k=='hull':
              t=P.reshape(-1,3,3);fn=np.repeat(np.abs(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])),3,axis=0);ax=fn.argmax(1);U[:,0]=np.where(ax==0,P[:,2],P[:,0])*.21+.13;U[:,1]=np.where(ax==1,P[:,2],P[:,1])*.21+.37
          D,I=tess(*dedupe(np.concatenate([P,N,U,E[:,None]],1)),.32 if den else .30 if k=='white' else .42);put(k,D[:,:3],D[:,3:6],D[:,6:8],D[:,8],I,tg,den)
  import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import barca_mobili
  Q,q=barca_mobili.pezzi(MOD,os.environ['MOB'],os.path.dirname(os.path.abspath(__file__))+'/cabina.json');
  for k_ in q:
      if any(d['t']==k_ and d['dentro'] for d in Q):q[k_]['p']=(np.array(q[k_]['p'],float)+PLO).tolist()
  PERNI.update(q)
  for d in Q:put(d['m'],d['P']+(PLO if d['dentro'] else 0),d['N'],d['U'],np.zeros(len(d['P'])),d['I'].reshape(-1),d['t'],int(d['dentro']))
if FASE=='smussi':log('smussi fatti',sum(len(x[4])//3 for v in out.values() for x in v),'triangoli')

# ───── tessuti simulati ─────
def collider(V,F,fr=6.):
    ob=newmesh(np.array(V,'f4'),np.array(F));ob.modifiers.new('c','COLLISION');ob.collision.thickness_outer=.012;ob.collision.cloth_friction=fr;return ob
def boxc(c,h,ry=0,**k):
    q=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],'f4')*np.array(h);a,b=math.cos(ry),math.sin(ry);q=np.stack([q[:,0]*a+q[:,2]*b,q[:,1],-q[:,0]*b+q[:,2]*a],1)+np.array(c);return collider(q,[[0,1,3],[0,3,2],[4,6,7],[4,7,5],[0,4,5],[0,5,1],[2,3,7],[2,7,6],[0,2,6],[0,6,4],[1,5,7],[1,7,3]],**k)
def cylc(c,r,h,ax=1,n=24):
    a=np.arange(n)*2*np.pi/n;V=[];
    for e in(-h,h):
        for t in a:
            v=[0,0,0];v[ax]=e;v[(ax+1)%3]=r*math.cos(t);v[(ax+2)%3]=r*math.sin(t);V.append(v)
    F=[]
    for i in range(n):j=(i+1)%n;F+=[[i,j,n+j],[i,n+j,n+i]]
    V+=[[0]*ax+[-h]+[0]*(2-ax),[0]*ax+[h]+[0]*(2-ax)]
    for i in range(n):j=(i+1)%n;F+=[[2*n,j,i],[2*n+1,n+i,n+j]]
    return collider(np.array(V,'f4')+np.array(c),F)
def cloth(nu,nv,w,h,init,frames,pins=None,mass=.25,bend=.4,selfc=True,air=2.,q=6):
    u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1),indexing='ij');u=u.ravel();v=v.ravel();flat=np.stack([(u-.5)*w,0*u+3,(v-.5)*h],1)
    ii=lambda i,j:i*(nv+1)+j;F=np.array([[ii(i,j),ii(i,j+1),ii(i+1,j+1),ii(i+1,j)] for i in range(nu) for j in range(nv)])
    ob=newmesh(flat,F,'cloth');ob.shape_key_add(name='Basis');kk=ob.shape_key_add(name='init');X=init(u,v).astype('f4');kk.data.foreach_set('co',X.ravel());kk.value=1
    m=ob.modifiers.new('k','CLOTH');s=m.settings;s.rest_shape_key=ob.data.shape_keys.key_blocks['Basis'];s.quality=q;s.mass=mass;s.air_damping=air;s.tension_stiffness=s.compression_stiffness=18;s.shear_stiffness=6;s.bending_stiffness=bend
    if pins is not None:
        g=ob.vertex_groups.new(name='p');g.add([int(i) for i in np.nonzero(pins(u,v))[0]],1,'REPLACE');s.vertex_group_mass='p'
    c=m.collision_settings;c.use_collision=True;c.distance_min=.012;c.use_self_collision=selfc;c.self_distance_min=.008;c.collision_quality=3;m.point_cache.frame_end=frames
    for f in range(1,frames+1):sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();me=ob.evaluated_get(dg).data;P=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3).copy();me.shade_smooth() if hasattr(me,'shade_smooth') else 0
    N=np.empty(len(P)*3,'f4');me.vertices.foreach_get('normal',N);N=N.reshape(-1,3).copy();bpy.data.objects.remove(ob);I=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]],1).reshape(-1)
    return P,N,np.stack([u*w,v*h],1),I
sc.gravity=(0,-9.81,0)
nz=lambda u,v,s:sum(np.sin((u*a+v*b)*s+p)*c for a,b,p,c in[(1.3,.7,.4,.5),(-.8,1.9,2.1,.35),(2.7,-1.6,4.2,.25),(3.9,3.1,1.2,.15)])
DECK=1.0
cs=[boxc((0,DECK-.3,-6),(4,.3,7)),boxc((-3.35,1.4,-6),(.45,1.2,7))]
if FASE=='telone':
  # telone su bidoni e ultima pila di cassette
  cs+=[boxc((-2.12,1.33,-5.54),(.45,.31,.30)),cylc((-2.25,1.29,-6.2),.21,.32),cylc((-2.25,1.29,-6.66),.21,.32)]
  P,N,U,I=cloth(64,84,1.9,2.35,lambda u,v:np.stack([-2.12+(u-.5)*1.86,1.95+.05*nz(u,v,4),-6.05+(v-.5)*2.3],1),70,mass=.45,bend=1.6,air=3)
  log('telone',P.min(0).round(2),P.max(0).round(2));TP=(P,I);put('tarp',P,N,U/np.array([1.9,2.35]),np.zeros(len(P)),I)
  bv=BVHTree.FromPolygons([Vector(p) for p in P.tolist()],I.reshape(-1,3).tolist())
def tube(k,pts,r,sm=7):
    p=np.array(pts,'f4');t=np.gradient(p,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]);r0=np.array([0,1.,0]);V=[];Q=[];W=[]
    for i in range(len(p)):
        b=np.cross(t[i],r0);b/=np.linalg.norm(b)+1e-9;n=np.cross(b,t[i]);r0=n
        for j in range(sm+1):a=j/sm*2*np.pi;d=n*math.cos(a)+b*math.sin(a);V.append(p[i]+d*r);Q.append(d);W.append([L[i]/(r*5.5),j/sm])
    F=[]
    for i in range(len(p)-1):
        for j in range(sm):a=i*(sm+1)+j;b=a+sm+1;F+=[a,a+1,b,b,a+1,b+1]
    put(k,np.array(V),np.array(Q),np.array(W),np.zeros(len(V)),np.array(F))
if FASE=='telone':
  for z in(-5.62,-6.42):
      pts=[]
      for x in np.linspace(-2.88,-1.35,70):
          h=bv.ray_cast(Vector((x,3,z)),Vector((0,-1,0)));y=h[0].y if h[0] else DECK+.02;pts.append([x,y+.013,z+.02*math.sin(x*5)])
      pts=np.array(pts);ys=pts[:,1].copy()   # la cima resta tesa: inviluppo convesso
      for i in range(len(ys)):
          for a in range(0,i):
              pass
      hull=[0]
      for i in range(1,len(ys)):
          while len(hull)>1 and (ys[hull[-1]]-ys[hull[-2]])*(pts[i,0]-pts[hull[-2],0])<=(ys[i]-ys[hull[-2]])*(pts[hull[-1],0]-pts[hull[-2],0]):hull.pop()
          hull.append(i)
      pts[:,1]=.65*np.interp(pts[:,0],pts[hull,0],ys[hull])+.35*ys;pts[:,1]=np.maximum(pts[:,1],ys);tube('rope',pts,.009)
  for c in cs[2:]:bpy.data.objects.remove(c)
# mucchio di rete a poppa: due teli che cadono accartocciati
if FASE[:7]=='mucchio':
  for j,(cx,cz,sd) in enumerate([(-.95,-9.62,0.),(.55,-9.75,3.)]):
      if j!=int(FASE[7:]):continue
      cc=[cylc((0,1.75,-7.55),.86,1.2,ax=0)]+[boxc((s*2.42,2,-9.3),(.14,1.2,.14)) for s in(-1,1)]+[boxc((0,1.4,-10.95),(3.2,.6,.16))]
      P,N,U,I=cloth(66,56,3.4,2.9,lambda u,v:np.stack([cx+(u-.5)*(1.55 if j==0 else 1.3)+.16*nz(u+sd,v,9),1.55+.34*nz(v+sd,u,11)+.2*nz(u,v+sd,23),cz+(v-.5)*1.05+.15*nz(v,u+sd,10)],1),46,mass=.3,bend=.05,air=1.5,q=5)
      P[:,1]=np.maximum(P[:,1],DECK+.004);log('mucchio',P.min(0).round(2),P.max(0).round(2));put('mesh',P,N,U/.18,np.zeros(len(P)),I)
      for c in cc:bpy.data.objects.remove(c)
# rete appesa al traverso
top=lambda u:np.stack([-1.35+u*2.25,4.12-.05*np.abs(np.sin(u*np.pi*6)),-9.42+.03*np.sin(u*9)],1)
def hang(u,v):p=top(u);p[:,1]-=v*2.25;p[:,2]+=.05*np.sin(u*40)*(.3+v)+.03*np.sin(v*9);return p
if FASE=='appesa':
  P,N,U,I=cloth(90,64,3.5,2.35,hang,55,pins=lambda u,v:(v==0)&(np.round(u*90)%5==0),mass=.3,bend=.05,air=1.5,selfc=False)
  log('rete appesa',P.min(0).round(2),P.max(0).round(2));put('mesh',P,N,U/.18,np.zeros(len(P)),I)
  tube('rope',[[-1.4+i/60*2.35,4.125-.05*abs(math.sin(i/60*np.pi*6)),-9.42+.03*math.sin(i/60*9)] for i in range(61)],.011)
# rete avvolta sul tamburo
if FASE=='smussi':
  nu,nv=72,150;u,v=np.meshgrid(np.arange(nu+1)/nu,np.arange(nv+1)/nv,indexing='ij');u=u.ravel();v=v.ravel();a=v*2*np.pi;lp=lambda s:np.sin(a*1+u*s)*.5+np.sin(a*3+u*s*2.3+1)*.3+np.sin(a*2-u*s*3.1+2)*.35
  for q,(R0,am) in enumerate([(.775,.030),(.80,.034)]):
      r=R0+am*lp(9+q*5)+.012*np.sin(u*70+3*np.sin(a*2+q))-.10*np.abs(2*u-1)**8;P=np.stack([-1.17+2.34*u,1.75+np.sin(a)*r,-7.55+np.cos(a)*r],1);G=P.reshape(nu+1,nv+1,3);du=np.gradient(G,axis=0);dv=np.gradient(G,axis=1);N=np.cross(dv,du);N/=np.linalg.norm(N,axis=2)[:,:,None]
      if (N[5,0]@np.array([0,0,1.]))<0:N=-N
      ii=lambda i,j:i*(nv+1)+j;F=[]
      for i in range(nu):
          for j in range(nv):F+=[ii(i,j),ii(i,j+1),ii(i+1,j+1),ii(i,j),ii(i+1,j+1),ii(i+1,j)]
      put('mesh',P,N.reshape(-1,3),np.stack([u*2.34/.18*1.3+.6*np.sin(a*2+q),v*5./.18+.8*np.sin(u*11+q)],1),np.zeros(len(P)),np.array(F),'tamN')
if FASE not in('luce','scrivi'):pickle.dump(out if FASE!='smussi' else dict(out=out,perni=PERNI),open(f'{SRC}/fase_{FASE}.pkl','wb'));log(FASE,'fatta');sys.exit()
NOMEF=dict(telone='telo',mucchio0='muc',mucchio1='muc',appesa='tenda')
for f in sorted(glob.glob(SRC+'/fase_*.pkl')):
    q=pickle.load(open(f,'rb'));n=f.split('fase_')[-1][:-4]
    if n=='smussi':PERNI=q['perni'];q=q['out']
    for k,v in q.items():
        if n=='smussi':out.setdefault(k,[]).extend(v)
        else:out.setdefault((k if isinstance(k,str) else k[0],0),[]).extend([(*x[:5],NOMEF[n]) for x in v])   # tessuti gia' simulati
TAGS=['']+sorted({x[5] for v in out.values() for x in v}-{''});TIX={t:i for i,t in enumerate(TAGS)};assert len(TAGS)<256
# ───── luce indiretta: cielo coperto uniforme, mare scuro sotto, rimbalzi colorati ─────
COL=dict(hull=(.35,.05,.03),white=(.6,.6,.57),roof=(.15,.19,.17),deck=(.2,.15,.1),steel=(.2,.21,.21),dark=(.02,.02,.02),rubber=(.02,.02,.02),orange=(.45,.08,.02),buff=(.4,.24,.05),rope=(.32,.25,.12),wire=(.08,.08,.08),net=(.02,.08,.05),blue=(.02,.08,.24),crate=(.55,.55,.48),float=(.6,.1,.02),yellow=(.55,.33,.02),red=(.4,.02,.02),glass=(.03,.03,.03),tarp=(.03,.1,.2),mesh=(.03,.09,.06),vetro=(1,1,1),legno=(.23,.085,.035),ottone=(.5,.33,.10),inox=(.5,.51,.52),pelle=(.02,.03,.07),vela=(.34,.10,.035),carta=(.55,.52,.44),foto=(.28,.24,.18),lume=(.2,.2,.18))
# colori veri dei tre modelli: decidono il tono dei rimbalzi, tenerli uguali a tinte() nella pagina
COL.update({1:dict(hull=(.010,.060,.205),orange=(.66,.36,.012),roof=(.105,.150,.185),deck=(.125,.165,.150),legno=(.38,.26,.145),pelle=(.022,.026,.030),ottone=(.45,.46,.47)),
 2:dict(hull=(.66,.60,.46),orange=(.014,.105,.052),buff=(.46,.25,.045),roof=(.47,.45,.36),legno=(.205,.052,.018),pelle=(.135,.030,.018))}.get(MOD,{}))
M={}
for k in sorted(out):
    x=[np.concatenate([p[i] for p in out[k]]) for i in range(4)];o=0;I=[]
    for p in out[k]:I.append(p[4]+o);o+=len(p[0])
    M[k]=x+[np.concatenate(I),np.concatenate([np.full(len(p[0]),TIX[p[5]]) for p in out[k]])]
V=[];F=[];NN=[];mi=[];vt=[];vd=[];o=0;off={}
for q,k in enumerate(M):
    P,N,U,E,I,t=M[k];off[k]=(o,len(P));V.append(P);NN.append(N);F.append(I.reshape(-1,3)+o);mi.append(np.full(len(I)//3,q));vt.append(t);vd.append(np.full(len(P),k[1]));o+=len(P)
V=np.concatenate(V);F=np.concatenate(F);NN=np.concatenate(NN);mi=np.concatenate(mi);vt=np.concatenate(vt);vd=np.concatenate(vd)
import re
LIV=np.array([int(m.group(1)) if (m:=re.match(r'(?:mot|sca|sti|rad|far)([123])',t)) else 0 for t in TAGS])   # miglioramento a cui appartiene il pezzo: si illumina da solo, senza scurire la barca di serie

if FASE=='luce':
  for x in list(bpy.data.objects):bpy.data.objects.remove(x)  # via gli appoggi usati dalle simulazioni
  SEA=(.13,.16,.165);mats=[]
  for k,_ in M:
      mt=bpy.data.materials.new(k);mt.use_nodes=True;nt=mt.node_tree;nt.nodes.clear();d=nt.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(*COL[k],1);o_=nt.nodes.new('ShaderNodeOutputMaterial')
      if k in('mesh','vetro'):  # rete: per tre quarti vuota; vetri: passa quasi tutto
          t=nt.nodes.new('ShaderNodeBsdfTransparent');mx=nt.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.28 if k=='mesh' else .06;nt.links.new(t.outputs[0],mx.inputs[1]);nt.links.new(d.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o_.inputs[0])
      else:nt.links.new(d.outputs[0],o_.inputs[0])
      mats.append(mt)
  LF=LIV[vt[F[:,0]]];sce={}
  for l in range(4):   # la barca di serie e i pezzi dei tre livelli di miglioramento, in oggetti separati da accendere e spegnere
      q=LF==l
      if not q.any():continue
      u,inv=np.unique(F[q],return_inverse=True);me=bpy.data.meshes.new(f'barca{l}');me.from_pydata(V[u].tolist(),[],inv.reshape(-1,3).tolist())
      for mt in mats:me.materials.append(mt)
      me.polygons.foreach_set('material_index',mi[q].astype('i4'));me.update();me.shade_smooth();sce[l]=bpy.data.objects.new(f'barca{l}',me);sc.collection.objects.link(sce[l])
  t1=np.cross(NN,np.where(np.abs(NN[:,1:2])<.9,[[0,1.,0]],[[1.,0,0]]));t1/=np.linalg.norm(t1,axis=1)[:,None]+1e-9;t2=np.cross(NN,t1);ce=V[F].mean(1);de=np.zeros_like(V);cn=np.zeros(len(V))
  for j in range(3):np.add.at(de,F[:,j],ce-V[F[:,j]]);np.add.at(cn,F[:,j],1)
  de/=np.maximum(cn,1)[:,None];de-=(de*NN).sum(1)[:,None]*NN;ln=np.linalg.norm(de,axis=1)[:,None];de*=np.minimum(1,.03/np.maximum(ln,1e-9))*.8
  PV=V+NN*np.where(vd[:,None]>0,.0025,.004)+de
  w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');gt=nt.nodes.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=0;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*SEA,1);mx.inputs[7].default_value=(1,1,1,1);bg=nt.nodes.new('ShaderNodeBackground');wo=nt.nodes.new('ShaderNodeOutputWorld')
  L=nt.links.new;L(tc.outputs['Generated'],sp.inputs[0]);L(sp.outputs[1],gt.inputs[0]);L(gt.outputs[0],mx.inputs[0]);L(mx.outputs[2],bg.inputs[0]);L(bg.outputs[0],wo.inputs[0])
  sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.transparent_max_bounces=8;cy.use_adaptive_sampling=False;cy.use_auto_tile=False;cy.use_denoising=False;sc.render.threads_mode='AUTO'
  b=sc.render.bake;b.target='VERTEX_COLORS';b.use_pass_direct=True;b.use_pass_indirect=True;b.use_pass_color=False
  # plafoniera della cabina
  pl=bpy.data.materials.new('pl');pl.use_nodes=True;n_=pl.node_tree;n_.nodes.clear();em=n_.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=60;oo=n_.nodes.new('ShaderNodeOutputMaterial');n_.links.new(em.outputs[0],oo.inputs[0])
  bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=.105,location=(PLO[0],5.625+PLO[1],.95+PLO[2]));lam=bpy.context.object;lam.data.materials.append(pl);lam.hide_render=True
  def cuoci(sel,liv,spp,rimb,che):
      # sonde: un triangolino per vertice, pochi mm fuori dalla superficie e invisibile ai raggi (sul vertice esatto si finirebbe dentro i pezzi a contatto)
      ix=np.nonzero(sel)[0]
      if not len(ix):return ix,np.zeros((0,3))
      for l,o in sce.items():o.hide_render=l>liv
      cy.samples=max(1,spp//3);cy.max_bounces=rimb+1;cy.diffuse_bounces=rimb
      PP=np.stack([PV[ix]+(t1[ix]*math.cos(a)+t2[ix]*math.sin(a))*.0020 for a in(0,2.0944,4.18879)],1).reshape(-1,3);me=bpy.data.meshes.new('sonde');me.from_pydata(PP.tolist(),[],np.arange(len(PP)).reshape(-1,3).tolist());pm=bpy.data.materials.new('s');pm.use_nodes=True;me.materials.append(pm)
      at=me.color_attributes.new('amb','FLOAT_COLOR','POINT');me.color_attributes.active_color=at;me.color_attributes.render_color_index=0
      ob=bpy.data.objects.new('sonde',me);sc.collection.objects.link(ob)
      for o in bpy.context.selected_objects:o.select_set(False)
      bpy.context.view_layer.objects.active=ob;ob.select_set(True)
      for a in('diffuse','glossy','transmission','shadow','volume_scatter'):setattr(ob,'visible_'+a,False)
      bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS')
      C=np.empty(len(ix)*12,'f4');me.color_attributes['amb'].data.foreach_get('color',C);C=C.reshape(-1,3,4)[:,:,:3].mean(1);bpy.data.objects.remove(ob);bpy.data.meshes.remove(me);log(che,len(ix),'vertici; media',C.mean(0).round(3));return ix,C
  C=np.zeros((len(V),3),'f4');lv=LIV[vt];log('luce su',len(V),'vertici,',len(F),'triangoli,',len(TAGS),'nomi')
  for sel,liv,spp,r,che in[((lv==0)&(vd==0),0,SPP,3,'fuori'),((lv==0)&(vd>0),0,SPP*4,5,'cabina')]+[(lv==l,l,SPP,3,f'livello {l}') for l in(1,2,3)]:ix,c=cuoci(sel,liv,spp,r,che);C[ix]=c
  s=(1+NN[:,1:2])/2;ref=np.where(vd[:,None]>0,1,s+(1-s)*np.array([SEA]));A=np.clip(C/ref/1.5,0,1)
  bg.inputs[1].default_value=0;lam.hide_render=False;for_=(vd>0)|((V[:,1]>3.1+min(PLO[1],0))&(np.abs(V[:,0])<3.2)&(V[:,2]>-5+PLO[2])&(V[:,2]<7+PLO[2]));ix,c=cuoci(for_&(lv==0),0,int(SPP*2.4),4,'plafoniera');B=np.zeros(len(V));B[ix]=c.mean(1)
  q=(vd>0)&(NN[:,1]>.9)&(np.abs(V[:,1]-3.40-PLO[1])<.02);log('luce della plafoniera sul pavimento',B[q].mean().round(3) if q.any() else '-','massimo',B.max().round(2),'99%',np.percentile(B[vd>0],99).round(3))
  np.save(SRC+'/luce.npy',np.c_[A,B].astype('f4'));log('luce fatta');sys.exit()
A=np.load(SRC+'/luce.npy');assert len(A)==len(V),'rifare la fase luce'
LA=A[:,3:4];A=A[:,:3];A=np.c_[A,np.clip(LA/.6,0,1)]   # nella pagina: t*t*.6
# vertici affondati in altri pezzi (neri): prendono la luce dei vicini, attenuata
_,wi=np.unique(np.round(V*2e3).astype('i8'),axis=0,return_inverse=True);wi=wi.reshape(-1);nw=wi.max()+1;ed=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);ed=wi[ed];ed=np.concatenate([ed,ed[:,::-1]])
bad=A[:,:3].max(1)<np.where(vd>0,.004,.05);W=np.zeros((nw,4));cn=np.zeros(nw);np.add.at(W,wi[~bad],A[~bad]);np.add.at(cn,wi[~bad],1);log('affondati',int(bad.sum()))
for _ in range(14):
    ok=cn>0;S_=np.zeros((nw,4));c_=np.zeros(nw);e=ed[ok[ed[:,1]]&~ok[ed[:,0]]]
    if not len(e):break
    np.add.at(S_,e[:,0],W[e[:,1]]/cn[e[:,1]][:,None]);np.add.at(c_,e[:,0],1);q=c_>0;W[q]=S_[q]/c_[q][:,None]*.88;cn[q]=1
fill=W[wi]/np.maximum(cn[wi],1)[:,None];A[bad]=np.maximum(A[bad],fill[bad])
# ───── scrittura compatta ─────
import meshoptimizer as mo
V=V.copy();V[vd>0]-=PLO
rec=[];e0=vd==0;lo=V[e0].min(0);hi=V[e0].max(0);lo1=V[~e0].min(0) if (~e0).any() else lo;hi1=V[~e0].max(0) if (~e0).any() else hi
def simp(P,I,frac,err):  # semplifica tenendo gli stessi vertici, toglie i pezzetti sotto l'errore (metri)
    d=np.zeros(len(I),'u4');n=mo.simplify(d,I,P,target_index_count=int(len(I)*frac)//3*3,target_error=err,options=mo.SIMPLIFY_ERROR_ABSOLUTE|mo.SIMPLIFY_PRUNE);return cache(d[:n].copy(),len(P))
def cache(I,n):
    if not len(I):return I
    d=np.zeros(len(I),'u4');mo.optimize_vertex_cache(d,I,vertex_count=n);return d
def planes(a):  # differenze successive, zigzag, byte separati
    a=a.astype('i4');d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i4'));z=((d<<1)^(d>>31)).astype('u4');nb=max(1,(int(z.max()).bit_length()+7)//8);return nb,b''.join(((z>>(8*i))&255).astype('u1').T.tobytes() for i in range(nb))
def pack(a):n,b=planes(a);c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=n,d=base64.b64encode(c.compress(b)+c.flush()).decode())
ATL=('carta','foto','lume')   # coordinate sul foglio di cabina_tex.py: 0..1, molto piu' fini
for k in M:
    m,den=k;P,N,U,E,I,t=M[k];P=P-PLO.astype('f4') if den else P;o,n=off[k];C=A[o:o+n];P=np.ascontiguousarray(P,'f4');I=cache(I.astype('u4'),n)
    _,f=np.unique(I,return_index=True);ord_=I[np.sort(f)];inv=np.zeros(n,'u4');inv[ord_]=np.arange(len(ord_));I=inv[I];P,N,U,E,C,t=(np.ascontiguousarray(x[ord_]) for x in(P,N,U,E,C,t))  # vertici in ordine d'uso
    fine=m in('hull','wire','rope') and not den
    if den:J=simp(P,I,.42,.0025);K=simp(P,I,.13,.014)
    else:J=simp(P,I,.42,.002 if fine else .004);K=simp(P,I,.25,.005) if fine else simp(P,I,.10,.03)  # scafo preciso (scritte), cavi continui
    a,b=(lo1,hi1) if den else (lo,hi);col=np.sqrt(C[:,:3]) if den else C[:,:3]
    r=dict(m=m,p=pack(np.round((P-a)/(b-a)*65535)),q=pack(np.round(N*511)),a=pack(np.concatenate([np.round(col*255),np.round(E[:,None]*255)],1)),t=pack(np.c_[t,np.round(np.sqrt(C[:,3])*255)]),i=pack(I.reshape(-1,1)),j=pack(J.reshape(-1,1)),k=pack(K.reshape(-1,1)))
    if den:r['d']=1
    if m in ATL:r['u']=pack(np.round(U*32767));r['us']=32767
    elif m in(('hull','rope','wire','net','mesh','tarp','rubber','red','yellow','white','vela') if not den else ('rope','wire','mesh')):r['u']=pack(np.round(U*2048))
    rec.append(r)
nomi=[]
for i,t in enumerate(TAGS):
    q=V[vt==i];c=(q.min(0)+q.max(0))/2;b=(q.max(0)-q.min(0))/2;p=PERNI.get(t,{});R3=lambda x:[round(float(y),4) for y in x];d=dict(n=t,c=R3(c),b=R3(b))
    if i and vd[vt==i].all():d['d']=1
    if p:d['p']=R3(np.array(p['p'],float)-(PLO if d.get('d') else 0))
    if p.get('a'):d['a']=R3(p['a'])
    nomi.append(d)
json_s='[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in [dict(mod=MOD,lo=lo.tolist(),hi=hi.tolist(),lo1=lo1.tolist(),hi1=hi1.tolist(),tg=nomi)]+rec)+'\n]';open(OUT,'w').write(json_s);log('scritto',len(json_s)//1024,'KB')
tot=lambda x:sum(r[x]['n'] for r in rec)//3
for r in rec:print(r['m'],'dentro' if 'd' in r else '',[r[x]['n']//3 for x in 'ijk'],r['p']['n'])
log('triangoli per livello',[tot(x) for x in 'ijk'],'dentro',[sum(r[x]['n'] for r in rec if 'd' in r)//3 for x in 'ijk'])
