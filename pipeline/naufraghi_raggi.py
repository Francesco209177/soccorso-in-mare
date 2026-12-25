"""raggi per naufraghi.py (python con bpy): quanto cielo vede ogni punto (occlusione), chi e' nascosto, appoggio su una superficie. uso: naufraghi_raggi.py dati.npz uscita.npz"""
import bpy,sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
d=np.load(sys.argv[1]);b=BVHTree.FromPolygons([tuple(p) for p in d['V'].tolist()],[tuple(t) for t in d['T'].tolist()]);o={}
if 'P' in d: # occlusione: raggi nell'emisfero della normale
    P,N=d['P'],d['N'];n=int(d['raggi']);L=float(d['lung']);rg=np.random.default_rng(3);D=rg.normal(size=(n,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.empty(len(P));C=np.empty(len(P))
    for i in range(len(P)):
        c=D@N[i];s=np.where(c<0,-1.,1.);q=D*s[:,None];w=abs(c)+.02;p=Vector(P[i]+N[i]*.0035);h=0.;f=0
        for e,k in zip(q.tolist(),w):
            r=b.ray_cast(p,e,3.)
            if r[0] is not None:
                f+=1
                if r[3]<L:h+=k*(1-r[3]/L*.55)
        A[i]=1-h/w.sum();C[i]=1-f/n
    o['ao']=A;o['vis']=C
if 'O' in d: # raggi singoli: punto colpito piu' lontano (da dentro verso fuori)
    H=np.empty((len(d['O']),3));M=np.zeros((len(d['O']),3))
    for i,(p,e) in enumerate(zip(d['O'].tolist(),d['E'].tolist())):
        p=Vector(p);e=Vector(e).normalized();u=p.copy();ult=None;nn=None
        for _ in range(12):
            r=b.ray_cast(u,e,1.2)
            if r[0] is None:break
            ult=r[0].copy();nn=r[1].copy();u=r[0]+e*.0004
        H[i]=ult if ult is not None else (np.nan,)*3
        if nn is not None:M[i]=nn if nn.dot(e)>0 else -nn
    o['H']=H;o['M']=M
if 'Q' in d: # punto piu' vicino e distanza con segno rispetto alle normali
    a=[b.find_nearest(p) for p in d['Q'].tolist()];o['q']=np.array([r[0] for r in a]);o['qn']=np.array([r[1] for r in a]);o['qi']=np.array([r[2] for r in a])
if 'G' in d: # telo rigido (giubbotto) steso sul busto: maglie quasi inestensibili, appoggio con distacco c, cintura che stringe
    X=d['G'].copy();E=d['maglie'].astype(int);L=d['luce'];K=d['forza'];c=d['distacco'];tira=d['tira'];gr=d['peso']
    for it in range(int(d['passi'])):
        X+=gr*(.0012 if it<60 else .0006)
        a=np.empty_like(X);nn=np.empty_like(X)
        for i,p in enumerate(X.tolist()):
            r=b.find_nearest(p);a[i]=r[0];nn[i]=r[1]
        v=X-a;dist=np.linalg.norm(v,axis=1);sg=np.where((v*nn).sum(1)<-.25*dist,-1.,1.);u=v/np.maximum(dist,1e-6)[:,None]*sg[:,None];u=np.where((dist<.004)[:,None],nn,u);q=dist*sg
        k=q<c;X[k]+=(u*(c-q)[:,None])[k];t=(~k)&(tira>0);X[t]-=(u*((q-c)*tira)[:,None])[t]
        for _ in range(6):
            D=X[E[:,1]]-X[E[:,0]];l=np.linalg.norm(D,axis=1);m=(D/np.maximum(l,1e-9)[:,None])*((l-L)*K*.5)[:,None];S=np.zeros_like(X);n=np.zeros(len(X));np.add.at(S,E[:,0],m);np.add.at(S,E[:,1],-m);np.add.at(n,E[:,0],1);np.add.at(n,E[:,1],1);X+=S/np.maximum(n,1)[:,None]*2.
    o['X']=X
np.savez(sys.argv[2],**o)
