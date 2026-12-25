"""Dalle simulazioni (manica.py) alla manica del gioco: braccia.json.
   Per ogni manica: griglia NU x NV a riposo (braccio disteso lungo x, incavo verso y), quattro ossa, e per ogni piega del gomito lo scarto dalla posa a riposo, le normali e l'ombra nelle pieghe.
   PYTHONPATH=<bpy> python3 manica_esporta.py destra.npz sinistra.npz ../braccia.json"""
import sys,json,math,zlib,base64,numpy as np
import bpy
from mathutils.bvhtree import BVHTree
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def pacca(V,b):  # stesso formato di persone.json: differenze a zigzag, byte separati
    V=np.asarray(V,np.int64);n,c=V.shape;B=np.zeros(n*c*b,np.uint8)
    for k in range(c):
        d=np.diff(V[:,k],prepend=0);z=np.where(d<0,-2*d-1,2*d)
        for q in range(b):B[(q*c+k)*n:(q*c+k+1)*n]=(z>>(8*q))&255
    o=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=n,c=c,b=b,d=base64.b64encode(o.compress(B.tobytes())+o.flush()).decode())
def rot(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def liscia(P,n=1):
    for _ in range(n):
        Q=P.copy();Q[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4;Q=(np.roll(Q,1,1)+2*Q+np.roll(Q,-1,1))/4;P=np.concatenate([P[:1],Q[1:-1],P[-1:]])
    return P
def cat(P,x0,x1,per):  # curva di Catmull-Rom lungo il primo asse
    n=len(P);i=np.clip(np.searchsorted(x0,x1,side='right')-1,0,n-(1 if per else 2));q=(lambda j:P[j%n]) if per else (lambda j:P[np.clip(j,0,n-1)]);h=(x0[1]-x0[0]);t=((x1-x0[i])/h)[:,None,None];a,b,c,d=q(i-1),q(i),q(i+1),q(i+2)
    return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)))
def infittisci(P,mu,mv):  # dalla griglia della simulazione a una piu' fitta, senza spigoli
    nu,nv=P.shape[:2];P=cat(P,np.linspace(0,1,nu),np.linspace(0,1,mu),0);return cat(P.swapaxes(0,1),np.arange(nv)/nv,np.arange(mv)/mv,1).swapaxes(0,1)
def normali(P):
    du=np.gradient(P,axis=0);dv=(np.roll(P,-1,1)-np.roll(P,1,1))/2;n=np.cross(dv,du);n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-12;c=P.mean(1,keepdims=True)
    return n*np.sign(((P-c)*n).sum(2).mean())
def ombra(P,N,F):
    V=P.reshape(-1,3);M=N.reshape(-1,3);b=BVHTree.FromPolygons(V.tolist(),F);rg=np.random.default_rng(5);D=rg.normal(size=(26,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.zeros(len(V))
    for i in range(len(V)):
        o=V[i]+M[i]*.0016;t=w=0
        for d in D:
            c=float(d@M[i])
            if c<0:d=-d;c=-c
            w+=c;h=b.ray_cast(o.tolist(),d.tolist(),.07)[3];t+=c*(1 if h is None else (h/.07)**.6)
        A[i]=t/w
    return A
out={}
for nome,f in(('D',sys.argv[1]),('S',sys.argv[2])):
    Z=np.load(f);K=len(Z['P']);nu,nv=118,56;PP=[infittisci(p,nu,nv) for p in Z['P']];xs,LA,LB,th=np.linspace(Z['xs'][0],Z['xs'][-1],nu),float(Z['LA']),float(Z['LB']),Z['th'];E=np.array([LA,0,0]);w=ss(LA-.05,LA+.05,xs)
    # orlo: la stoffa risvolta dentro il polsino, con il suo spessore
    # fo: dove il rilievo delle pieghe viene accentuato (non sull'orlo)
    fo=(ss(0,.05,xs)*(1-ss(LA+LB-.075,LA+LB-.035,xs)))[:,None,None];IN=[(0,-.0010),(.0009,-.0022),(-.0006,-.0040),(-.010,-.0052),(-.030,-.0062)];tutte=[]
    for k in range(K):
        P=liscia(PP[k],1);P=P+.15*fo*(P-liscia(P,18));h=math.radians(float(th[k]))/2;A,B=rot(-h),rot(h);G=np.empty_like(P)
        for i in range(nu):  # torna alla posa distesa togliendo la piega delle ossa
            M=(1-w[i])*A+w[i]*B;G[i]=(np.linalg.inv(M)@(P[i]-E).T).T+E
        c=G[-1].mean(0);r=G[-1]-c;r[:,0]=0;l=np.linalg.norm(r,axis=1,keepdims=True);G=np.concatenate([G]+[(G[-1]+r/l*dr+[dx,0,0])[None] for dx,dr in IN]);tutte.append(G)
    NU=nu+len(IN);X=np.concatenate([xs,[xs[-1]+d for d,_ in IN]]);W=ss(LA-.05,LA+.05,X);Fq=[(i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j) for i in range(NU-1) for j in range(nv)]
    T=np.array(tutte);base=T[1];nn=[];ao=[]
    for k in range(K):
        h=math.radians(float(th[k]))/2;A,B=rot(-h),rot(h);Q=np.empty_like(T[k]);M=[(1-W[i])*A+W[i]*B for i in range(NU)]
        for i in range(NU):Q[i]=(M[i]@(T[k][i]-E).T).T+E
        n=normali(Q);o=ombra(Q,n,Fq).reshape(NU,nv);cv=((liscia(Q,7)-Q)*n).sum(2);o*=1-.30*ss(.0002,.0026,cv);o[nu+2:]*=.35;ao.append(o)
        for i in range(NU):n[i]=(np.linalg.inv(M[i])@n[i].T).T
        n/=np.linalg.norm(n,axis=2,keepdims=True);nn.append(n)
    nn=np.array(nn);ao=np.array(ao);sc=.4/32000
    # colonna di chiusura per le coordinate della stoffa
    ch=lambda V:np.concatenate([V,V[:,:1]],1)
    L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(T[1],axis=0),axis=2).mean(1))])
    out[nome]=dict(nu=NU,nv=nv+1,la=LA,lb=LB,th=[int(t) for t in th],s=sc,x=[round(float(v),5) for v in X],l=[round(float(v),5) for v in L],
        p=[pacca(np.rint(ch(T[k]-[LA,0,0]).reshape(-1,3)/sc) if k==0 else np.rint(ch(T[k]-T[k-1]).reshape(-1,3)/sc),2) for k in range(K)],
        n=[pacca(np.rint(ch(nn[k]).reshape(-1,3)*127),1 if False else 2) for k in range(K)],a=[pacca(np.rint(ch(ao[k][...,None]).reshape(-1,1)*255),2) for k in range(K)])
    print(nome,NU,nv+1,'ombra',ao.min().round(2),ao.mean().round(2),'scarto max',np.abs(T-T[1]).max().round(3))
json.dump(out,open(sys.argv[3],'w'),separators=(',',':'));import os;print(os.path.getsize(sys.argv[3])//1024,'KB')
