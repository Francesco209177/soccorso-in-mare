"""Prima parte della pelle: dalle tre isole UV (mano, volto uomo, volto donna) ricava mappe di posizione, normali fini e lisce, curvatura.
uso: python pelle_base.py cartella_npz   -> <cartella>/cotto/<isola>.npz"""
import numpy as np,sys
from scipy.interpolate import LinearNDInterpolator
from scipy.spatial import Delaunay
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw
DIR=sys.argv[1];N=1024
def norm(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def nor_vert(V,L):
    a=V[L[:,2]]-V[L[:,0]];b=V[L[:,3]]-V[L[:,1]];c=np.cross(a,b);n=np.zeros_like(V)
    for k in range(4):
        for j in range(3):n[:,j]+=np.bincount(L[:,k],c[:,j],len(V))
    return norm(n)
def isola(D,l,tu,tv,via=None):
    U=D[f'U{l}'];c=U.mean(1);k=(np.floor(c[:,0])==tu)&(np.floor(c[:,1])==tv)
    if via is not None:k&=~via(c-[tu,tv])
    return D[f'L{l}'][k],U[k]-[tu,tv]
def cuoci(D,nome,tu,tv,via=None):
    V3,V1=D['V3'].astype(float),D['V1'].astype(float);N3,N1=nor_vert(V3,D['L3']),nor_vert(V1,D['L1']);y,x=np.mgrid[0:N,0:N];Q=np.stack([(x+.5)/N,1-(y+.5)/N],-1)
    def mappa(l,val):
        L,U=isola(D,l,tu,tv,via);u=U.reshape(-1,2);v=L.reshape(-1);_,i=np.unique(np.round(u*2e5).astype(int)@[1,400009],return_index=True);return LinearNDInterpolator(Delaunay(u[i]),val[v[i]],fill_value=0.)(Q)
    A=mappa(3,np.c_[V3,N3]);B=mappa(1,np.c_[V1,N1]);P,n3=A[...,:3],norm(A[...,3:]);P1,n1=B[...,:3],norm(B[...,3:])
    im=Image.new('L',(N*2,N*2));d=ImageDraw.Draw(im);_,U=isola(D,1,tu,tv,via)
    for q in U:d.polygon([(a*N*2,(1-b)*N*2) for a,b in q],fill=255)
    M=np.asarray(im.resize((N,N),Image.BOX)).astype(float)/255
    # derivate della superficie liscia e gradienti di u e v
    Pu=np.gradient(P1,axis=1)*N;Pv=-np.gradient(P1,axis=0)*N;g11=(Pu*Pu).sum(-1);g12=(Pu*Pv).sum(-1);g22=(Pv*Pv).sum(-1);dt=np.maximum(g11*g22-g12**2,1e-18);Gu=(Pu*g22[...,None]-Pv*g12[...,None])/dt[...,None];Gv=(Pv*g11[...,None]-Pu*g12[...,None])/dt[...,None]
    # curvatura media in 1/m: divergenza della normale fine
    def div(n):a=np.gradient(n,axis=1)*N;b=-np.gradient(n,axis=0)*N;return (Gu*a).sum(-1)+(Gv*b).sum(-1)
    np.savez(f'{DIR}/cotto/{nome}.npz',P=P.astype(np.float32),n3=n3.astype(np.float32),n1=n1.astype(np.float32),Gu=Gu.astype(np.float32),Gv=Gv.astype(np.float32),M=M.astype(np.float32),K=div(n3).astype(np.float32));print(nome,'texel mm',(1000/np.median(np.linalg.norm(Gu,axis=-1)[M>.9])/N).round(3))
m=np.load(DIR+'/male.npz');f=np.load(DIR+'/female.npz');borsa=lambda c:(c[:,0]>.755)&(c[:,1]<.42)
cuoci(m,'mano',2,2);cuoci(m,'uomo',0,2,borsa);cuoci(f,'donna',0,2,borsa)
