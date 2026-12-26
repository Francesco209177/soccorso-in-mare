"""occlusione e luce delle lampade per i mezzi, coi raggi di Blender. uso: python raggi_luce.py in.npz out.npy raggi i n   (i di n: la fetta di vertici da fare, per lavorare in parallelo)
in.npz: P N; per ogni gruppo k: Tk triangoli, vk vertici da misurare, dk distanza dell'occlusione, Lk 1 se vanno misurate anche le lampade; LA LB lampade [x y z nx ny nz raggio forza]"""
import bpy,sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
d=np.load(sys.argv[1]);nr,I_,N_=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);P,N=d['P'],d['N'];rg=np.random.default_rng(3);D=rg.normal(size=(nr,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.full((len(P),3),np.nan);VV=[tuple(p) for p in P.tolist()];LL=[d['LA'],d['LB']];nl_=max(2,nr//6)
S=rg.normal(size=(nl_,3));S/=np.linalg.norm(S,axis=1,keepdims=True)
for g in range(int(d['k'])):
    b=BVHTree.FromPolygons(VV,[tuple(t) for t in d[f'T{g}'].tolist()]);L=float(d[f'd{g}']);lu=int(d[f'L{g}'])
    for i in d[f'v{g}'][I_::N_]:
        n=N[i];E=D*np.where(D@n<0,-1,1)[:,None];w=np.maximum(E@n,1e-4);p0=P[i]+n*.0015;o=Vector(p0);h=0.
        for e,q in zip(E.tolist(),w):
            r=b.ray_cast(o,Vector(e),L)
            if r[0] is not None:h+=q*(1-r[3]/L*.7)
        A[i,0]=1-h/w.sum()
        if lu:
            p1=P[i]+n*.004;o1=Vector(p1)
            for c in(0,1):
                s=0.
                for q in LL[c]:
                    v=q[:3]-p1;r2=v@v
                    if q[7]/max(r2,.02)<.004:continue
                    for k in range(nl_):
                        t=q[:3]+S[k]*q[6]-p1;r_=np.sqrt(t@t);t=t/r_;a=t@n
                        if a<=0:continue
                        m=1. if not q[3:6].any() else max(0.,-(t@q[3:6]))
                        if m<=0:continue
                        x=b.ray_cast(o1,Vector(t),max(.01,r_-q[6]-.03))
                        if x[0] is None:s+=q[7]*a*m/max(r_*r_,.03)/nl_
                A[i,1+c]=s
np.save(sys.argv[2],A)
