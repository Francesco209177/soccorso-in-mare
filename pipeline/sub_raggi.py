"""occlusione per sub.py: raggi corti col BVH di Blender. uso: python sub_raggi.py in.npz out.npy raggi"""
import bpy,sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
d=np.load(sys.argv[1]);P,N,L=d['P'],d['N'],float(d['dist']);nr=int(sys.argv[3]);rg=np.random.default_rng(3);D=rg.normal(size=(nr,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.full(len(P),np.nan);VV=[tuple(p) for p in P.tolist()]
for g in range(int(d['k'])):
    b=BVHTree.FromPolygons(VV,[tuple(t) for t in d[f'T{g}'].tolist()])
    for i in d[f'v{g}']:
        n=N[i];E=D*np.where(D@n<0,-1,1)[:,None];w=E@n;o=Vector(P[i]+n*.0015);h=0.
        for e,q in zip(E.tolist(),w):
            r=b.ray_cast(o,Vector(e),L)
            if r[0] is not None:h+=q*(1-r[3]/L*.7)
        A[i]=1-h/w.sum()
np.save(sys.argv[2],np.clip(A,.08,1))
