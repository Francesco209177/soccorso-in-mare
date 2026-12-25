"""Attrezzi di modellazione del sommozzatore: forme di rivoluzione, tubi, nastri, scatole smussate, sagome estruse, raggi. Solo numpy. Assi: x sinistra, y alto, z avanti."""
import numpy as np
PI=np.pi;ar=lambda *a:np.array(a,float)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
lerp=lambda a,b,t:a+(b-a)*t
def nor(v):v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
_rg=np.random.default_rng(7);_pp=_rg.permutation(256);_pp=np.r_[_pp,_pp];_gg=nor(_rg.normal(size=(256,3)))
def rumore(P,s=0.):
    """rumore di Perlin a tre dimensioni, circa -1..1"""
    P=np.asarray(P,float)+s*17.31;i=np.floor(P).astype(int);f=P-i;u=f*f*f*(f*(f*6-15)+10);i&=255;r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                g=_gg[_pp[_pp[_pp[(i[...,0]+a)&255]+((i[...,1]+b)&255)]+((i[...,2]+c)&255)]];d=f-ar(a,b,c);w=(u[...,0] if a else 1-u[...,0])*(u[...,1] if b else 1-u[...,1])*(u[...,2] if c else 1-u[...,2]);r=r+w*(g*d).sum(-1)
    return r*1.6
def adiac(F,n):
    A=[set() for _ in range(n)]
    for f in F:
        for i in range(len(f)):a,b=f[i],f[(i+1)%len(f)];A[a].add(b);A[b].add(a)
    return [np.array(sorted(a),int) for a in A]
def tri(F):return np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)],int).reshape(-1,3)
def normali(V,Tr):
    c=np.cross(V[Tr[:,1]]-V[Tr[:,0]],V[Tr[:,2]]-V[Tr[:,0]]);N=np.zeros_like(V)
    for k in range(3):np.add.at(N,Tr[:,k],c)
    return nor(N)
def spigoli(P,F,uv,ang=38):
    """divide i vertici sugli spigoli vivi: normali pulite. Torna P,Tr,uv,N,origine"""
    Tr=tri(F);c=np.cross(P[Tr[:,1]]-P[Tr[:,0]],P[Tr[:,2]]-P[Tr[:,0]]);ok=np.linalg.norm(c,axis=1)>1e-14;Tr,c=Tr[ok],c[ok];n=nor(c);vf=[[] for _ in range(len(P))]
    # vertici coincidenti ma separati dalle uv contano insieme per le normali
    _,sa=np.unique(np.round(P*2e5).astype(np.int64),axis=0,return_inverse=True);sa=sa.ravel();sf=[[] for _ in range(sa.max()+1)]
    for t,q in enumerate(Tr):
        for v in q:sf[sa[v]].append(t)
    co=np.cos(np.radians(ang));key={};oP,oN,oO=[],[],[];R=np.empty_like(Tr)
    for t,q in enumerate(Tr):
        for k,v in enumerate(q):
            l=np.array(sf[sa[v]]);m=c[l][(n[l]@n[t])>co].sum(0);m=m/max(np.linalg.norm(m),1e-15);h=(int(v),*np.round(m*24).astype(int))
            i=key.get(h)
            if i is None:i=key[h]=len(oP);oP.append(P[v]);oN.append(m);oO.append(v)
            R[t,k]=i
    oO=np.array(oO);return np.array(oP),R,uv[oO],np.array(oN),oO
class Rag:
    """raggi contro una maglia, a forza bruta"""
    def __init__(s,P,Tr):s.a=P[Tr[:,0]];s.e=P[Tr[:,1]]-s.a;s.f=P[Tr[:,2]]-s.a;s.T=Tr;s.n=nor(np.cross(s.e,s.f))
    def __call__(s,o,d):
        d=nor(d);h=np.cross(d,s.f);a=(s.e*h).sum(1);a=np.where(abs(a)<1e-12,1e-12,a);q=o-s.a;u=(q*h).sum(1)/a;c=np.cross(q,s.e);v=(c@d)/a;t=(s.f*c).sum(1)/a;k=(u>-1e-6)&(v>-1e-6)&(u+v<1+1e-6)&(t>1e-6)
        if not k.any():return None
        i=np.flatnonzero(k)[np.argmin(t[k])];return o+d*t[i],s.n[i],i,ar(1-u[i]-v[i],u[i],v[i])
def giro(P,F,uv=None):return P,F,(np.zeros((len(P),2)) if uv is None else uv)
def base(z,su=(0,1,0)):
    """tre assi con z dato"""
    z=nor(z);x=np.cross(su,z)
    if np.linalg.norm(x)<1e-3:x=np.cross((1,0,0),z)
    x=nor(x);return x,np.cross(z,x),z
def tra(q,o,X=(1,0,0),Y=(0,1,0),Z=(0,0,1),s=1.):P,F,u=q;M=np.stack([nor(X),nor(Y),nor(Z)]);r=np.asarray(o,float)+(P*s)@M;return r,([f[::-1] for f in F] if np.linalg.det(M)*np.prod(np.sign(np.broadcast_to(s,3)))<0 else F),u
def unisci(*Q):
    P,F,U=[],[],[];n=0
    for p,f,u in Q:P.append(p);U.append(u);F+=[tuple(i+n for i in q) for q in f];n+=len(p)
    return np.concatenate(P),F,np.concatenate(U)
def griglia(nu,nv,chiuso=False,inv=False):
    k=nv+1;F=[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(nu) for j in range(nv)];return [f[::-1] for f in F] if inv else F
def loft(S,uv=None,cap=(0,0)):
    """sezioni chiuse con lo stesso numero di punti; la cucitura delle uv e' raddoppiata"""
    S=np.asarray(S,float);m,n=S.shape[:2];Q=np.concatenate([S,S[:,:1]],1);P=Q.reshape(-1,3)
    if uv is None:
        l=np.linalg.norm(np.diff(Q,axis=1),axis=2);u=np.c_[np.zeros(m),np.cumsum(l,1)];u=u/np.maximum(u[:,-1:],1e-9)*u[:,-1].mean();c=S.mean(1);v=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))+0];uv=np.stack([u,np.repeat(v[:,None],n+1,1)],-1).reshape(-1,2)
    F=griglia(m-1,n);c=S.reshape(-1,3).mean(0);a=0.  # verso: verso l'esterno rispetto all'asse della sezione
    for f in F[:n*2] if m>2 else F:
        p=P[list(f)];g=np.cross(p[2]-p[0],p[3]-p[1]);a+=g@(p.mean(0)-S[min(f[0]//(n+1),m-1)].mean(0))
    if a<0:F=[f[::-1] for f in F]
    for k,i in((0,0),(1,m-1)):
        if cap[k]:
            ce=S[i].mean(0);b=len(P);P=np.r_[P,S[i],[ce]];uv=np.r_[uv,uv[i*(n+1):i*(n+1)+n],[uv[i*(n+1)]]];g=[(b+j,b+(j+1)%n,b+n) for j in range(n)];out=ce-S[1 if i==0 else m-2].mean(0)
            q=sum(np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]) for f in g);F+=g if q@out>=0 else [f[::-1] for f in g]
    return P,F,uv
def lathe(pr,n=16,cap=(1,1)):
    """profilo [(raggio, quota z)] attorno a z"""
    pr=np.asarray(pr,float);a=np.arange(n)/n*2*PI;S=np.stack([np.c_[np.cos(a)*r,np.sin(a)*r,np.full(n,h)] for r,h in pr]);r=max(p[0] for p in pr);l=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];b=np.arange(n+1)/n*2*PI*r;uv=np.stack([np.tile(b,(len(pr),1)),np.repeat(l[:,None],n+1,1)],-1).reshape(-1,2);return loft(S,uv,cap)
def curva(C,n):
    """Catmull-Rom centripeta semplice per n punti"""
    C=np.asarray(C,float);C=np.r_[[2*C[0]-C[1]],C,[2*C[-1]-C[-2]]];m=len(C)-3;t=np.linspace(0,m,n);i=np.minimum(t.astype(int),m-1);f=(t-i)[:,None];a,b,c,d=C[i],C[i+1],C[i+2],C[i+3];return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def assi(P,su=None):
    t=np.gradient(P,axis=0);t=nor(t);x,y,_=base(t[0],(0,1,0) if su is None else su);X=[x]
    for i in range(1,len(P)):v=X[-1]-t[i]*(X[-1]@t[i]);X.append(v/np.linalg.norm(v))
    X=np.array(X);return X,np.cross(t,X),t
def tubo(P,r,n=8,cap=(1,1),sez=None,su=None,chiuso=False):
    P=np.asarray(P,float);X,Y,_=assi(P,su);r=np.broadcast_to(r,(len(P),)) if np.ndim(r)<2 else r;a=np.arange(n)/n*2*PI;s=np.c_[np.cos(a),np.sin(a)] if sez is None else np.asarray(sez,float);S=P[:,None]+(X[:,None]*s[None,:,:1]+Y[:,None]*s[None,:,1:])*np.asarray(r)[:,None,None];return loft(S,None,(0,0) if chiuso else cap)
def nastro(P,N,w,sp,n=0,cap=(1,1)):
    """nastro largo w e spesso sp appoggiato lungo P con normale N: bordi arrotondati"""
    P=np.asarray(P,float);N=nor(N);t=nor(np.gradient(P,axis=0));B=nor(np.cross(N,t));w=np.broadcast_to(w,(len(P),));sp=np.broadcast_to(sp,(len(P),));e=.18
    sz=[(-.5,.0),(-.5,.62),(-.5+e*.5,1.),(0,1.08),(.5-e*.5,1.),(.5,.62),(.5,.0)];S=np.stack([P+B*(a*w)[:,None]+N*(b*sp)[:,None] for a,b in sz],1);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.array([a for a,_ in sz]+[sz[0][0]]);uv=np.stack([np.outer(w,q),np.repeat(l[:,None],len(q),1)],-1).reshape(-1,2);return loft(S,uv,cap)
def scatola(hx,hy,hz,r,seg=1):
    T=np.r_[np.linspace(-1,0,seg+1),np.linspace(0,1,seg+1)];sg=np.r_[-np.ones(seg+1),np.ones(seg+1)];m=len(T);h=ar(hx,hy,hz);P,F,U=[],[],[]
    for ax in range(3):
        for sd in(-1,1):
            b=len(P);u,v=(ax+1)%3,(ax+2)%3
            for i in range(m):
                for j in range(m):q=np.zeros(3);s=np.zeros(3);q[ax]=sd;s[ax]=sd;q[u],q[v]=T[i],T[j];s[u],s[v]=sg[i],sg[j];p=s*(h-r)+r*q/np.linalg.norm(q);P.append(p);U.append((p[u],p[v]))
            for i in range(m-1):
                for j in range(m-1):f=(b+i*m+j,b+(i+1)*m+j,b+(i+1)*m+j+1,b+i*m+j+1);F.append(f if sd>0 else f[::-1])
    return np.array(P),F,np.array(U)
def sagoma(C,sp,sm=.0015,n2=1):
    """contorno chiuso nel piano xy (stellato rispetto al centro), spesso sp lungo z, spigolo smussato"""
    C=np.asarray(C,float)[:,:2];a=np.roll(C,-1,0)-C;are=(C[:,0]*np.roll(C[:,1],-1)-C[:,1]*np.roll(C[:,0],-1)).sum()
    if are<0:C=C[::-1];a=np.roll(C,-1,0)-C
    n1=nor(np.c_[a[:,1],-a[:,0]]);nn=nor(n1+np.roll(n1,1,0));I=C-nn*sm;h=sp/2;S=np.stack([np.c_[I,np.full(len(C),-h)],np.c_[C,np.full(len(C),-h+sm)],np.c_[C,np.full(len(C),h-sm)],np.c_[I,np.full(len(C),h)]]);P,F,uv=loft(S,None,(1,1));uv=P[:,:2].copy();return P,F,uv
def arro(C,n=4,r=.3):
    """arrotonda gli angoli di un contorno (Chaikin)"""
    C=np.asarray(C,float)
    for _ in range(n):D=np.roll(C,-1,0);C=np.stack([C*(1-r)+D*r,C*r+D*(1-r)],1).reshape(-1,C.shape[1])
    return C
