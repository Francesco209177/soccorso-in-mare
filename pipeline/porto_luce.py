"""Porto: calcola per ogni vertice cielo visibile e luce dei lampioni, poi scrive porto.json.
   Uso: python porto_luce.py <cartella di porto_gen.mjs> <porto.json>. Serve bpy (per mathutils) e numpy."""
import sys,json,math,os,base64,zlib,time
import numpy as np,bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
SRC,OUT=sys.argv[1:3];t0=time.time()
f=lambda n,c,t='f4':np.fromfile(f'{SRC}/{n}',t).reshape(-1,c)
P,N,U,C,K,I=f('pos.f32',3),f('nor.f32',3),f('uv.f32',2),f('col.f32',3),f('kind.f32',1)[:,0].astype(int),f('idx.u32',3,'u4');meta=json.load(open(SRC+'/meta.json'))
solid=I[K[I[:,0]]!=5];tree=BVHTree.FromPolygons([tuple(p) for p in P.tolist()],[tuple(t) for t in solid.tolist()])
# direzioni su emisfero, distribuite col coseno
R=48;a=(np.arange(R)*2.399963)%(2*np.pi);r=np.sqrt((np.arange(R)+.5)/R);HD=np.stack([np.cos(a)*r,np.sin(a)*r,np.sqrt(1-r*r)],1)
L=np.array(meta['lamps'])
def work(ids):
    out=np.zeros((len(ids),2),'f4');rng=np.random.default_rng(int(ids[0])+1)
    for q,i in enumerate(ids):
        n=N[i];p=P[i]+n*.04;up=np.array([0,0,1.]) if abs(n[1])>.9 else np.array([0,1.,0]);t=np.cross(up,n);t/=np.linalg.norm(t);b=np.cross(n,t);w=rng.random()*6.283;cs,sn=math.cos(w),math.sin(w)
        t,b=t*cs+b*sn,b*cs-t*sn;D=HD[:,:1]*t+HD[:,1:2]*b+HD[:,2:]*n;o=Vector(p);far=9. if K[i]==2 else 16.;s=0.
        for d in D:
            if d[1]<-.05:s+=.42;continue   # verso il basso: luce rimbalzata da mare e terra
            h=tree.ray_cast(o,Vector(d),far)[3];s+=1. if h is None else .10+.55*(h/far)**1.3
        out[q,0]=s/R;g=0.
        for x,y,z,k in L:
            v=np.array([x,y,z])-p;d2=float(v@v)
            if d2>900:continue
            d=math.sqrt(d2);v/=d;nl=float(v@n)
            if nl<=.02:continue
            h=tree.ray_cast(o,Vector(v),d-.45)[3] if d>.6 else None
            if h is None:g+=k*nl*11./(d2+3.)
        out[q,1]=g
    return out
n=len(P);NP=os.cpu_count();sl=np.array_split(np.random.default_rng(3).permutation(n),NP);fs=[]
for j,ids in enumerate(sl):
    pid=os.fork()
    if pid==0:np.save(f'{SRC}/l{j}.npy',work(ids));os._exit(0)
    fs.append(pid)
for x in fs:os.waitpid(x,0)
A=np.zeros((n,2),'f4')
for j,ids in enumerate(sl):A[ids]=np.load(f'{SRC}/l{j}.npy')
print('luce',round(time.time()-t0,1),'s  cielo medio',A[:,0].mean().round(3),' lampioni max',A[:,1].max().round(2),flush=True)
def planes(a):
    a=a.astype('i4');d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i4'));z=((d<<1)^(d>>31)).astype('u4');nb=max(1,(int(z.max()).bit_length()+7)//8);return nb,b''.join(((z>>(8*i))&255).astype('u1').T.tobytes() for i in range(nb))
def pack(a):b,s=planes(a);c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
rec=[];far=K[I[:,0]]==2
for name,sel in(('porto',~far),('colline',far)):
    J=I[sel].reshape(-1);u,first=np.unique(J,return_index=True);o=J[np.sort(first)];inv=np.zeros(n,'u4');inv[o]=np.arange(len(o));J=inv[J];p=P[o];lo,hi=p.min(0),p.max(0)
    rec.append(dict(m=name,lo=lo.round(4).tolist(),hi=hi.round(4).tolist(),p=pack(np.round((p-lo)/(hi-lo)*65535)),q=pack(np.round(N[o]*127)),u=pack(np.round(U[o]*4096)),c=pack(np.round(np.sqrt(np.clip(C[o]/1.4,0,1))*255)),a=pack(np.stack([np.round(np.clip(A[o,0],0,1)*255),K[o]*30,np.round(np.clip(np.sqrt(A[o,1]/4.),0,1)*255)],1)),i=pack(J.reshape(-1,1))))
    print(name,len(o),'vertici',len(J)//3,'triangoli')
s='[\n'+json.dumps(meta,separators=(',',':'))+',\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in rec)+'\n]';open(OUT,'w').write(s);print('porto.json',len(s)//1024,'KB',round(time.time()-t0,1),'s')
