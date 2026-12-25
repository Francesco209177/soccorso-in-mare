"""Le barche che si vedono in giro per il porto: gozzi, lance, gommoni, vele, lampare, traghetto. Tutto modellato qui a partire dalle linee dello scafo.
uso: python barche_giro.py <porto.json> <barche.json> [tipo ...]   (python con bpy, serve solo mathutils per i raggi)
Ogni tipo ha tre livelli (0 da vicino, 1 a media distanza, 2 da lontano) divisi in gruppi: la pagina monta i gruppi che servono a ogni barca (src/barche.js).
Assi: x a sinistra guardando a prua, y in alto con lo zero al galleggiamento, z verso prua. Colori: 'posto' 0 colore proprio, 1 scafo, 2 finiture, 3 interno, 4 opera viva, 5 telo, 6 filetto, 7 rete."""
import sys,json,math,os,base64,zlib,time
try:import bpy # porta con se' mathutils
except ImportError:pass
from contextlib import contextmanager
import numpy as np
A=np.array;pi=math.pi;t0=time.time()
NOMI=json.load(open(sys.argv[1]))[0]['strati']['nomi'] if __name__=='__main__' else {}
FASCIAME,LUCIDO,OBLO,LUCE,LISCIO=245,246,247,241,244
SCAFO,FINI,DENTRO,CARENA,TELO,FILO,RETE=1,2,3,4,5,6,7
lerp=lambda a,b,t:a+(b-a)*t
def ss(a,b,x):x=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return x*x*(3-2*x)
def nz(v):v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def col(h,k=1.):
    if not isinstance(h,str):return A(h,float)*k
    c=A([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k
U1=np.ones(3)
# ───────── raccolta: LV livello, GR gruppo
OGG={};LV=0;GR='base';MX=[np.eye(4)];TIPO=''
def add(P,N,F,c=U1,m=LISCIO,s=0,uv=None,x=0.):
    P=np.asarray(P,float).reshape(-1,3);n=len(P);F=np.array(F,int).reshape(-1,3);N=np.broadcast_to(np.asarray(N,float),P.shape);f=(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])*N[F].sum(1)).sum(1)<0;F[f]=F[f][:,::-1];M=MX[-1];P=P@M[:3,:3].T+M[:3,3];N=nz(N@np.linalg.inv(M[:3,:3]))
    g=OGG.setdefault((TIPO,LV,GR),dict(P=[],N=[],U=[],C=[],K=[],X=[],S=[],I=[],n=0));k=NOMI[m] if isinstance(m,str) else m
    g['P'].append(P);g['N'].append(N);g['U'].append(np.zeros((n,2)) if uv is None else np.asarray(uv,float).reshape(n,2));g['C'].append(np.broadcast_to(np.asarray(c,float),(n,3)));g['K'].append(np.full(n,k));g['X'].append(np.broadcast_to(np.asarray(x,float),(n,)));g['S'].append(np.full(n,s));g['I'].append(F+g['n']);g['n']+=n
@contextmanager
def fr(x=0,y=0,z=0,ry=0,rx=0,rz=0,s=1.,M=None):
    def R(a,i):
        c,q=math.cos(a),math.sin(a);m=np.eye(4);j,k=[(1,2),(2,0),(0,1)][i];m[j,j]=c;m[j,k]=-q;m[k,j]=q;m[k,k]=c;return m
    T=np.eye(4);T[:3,3]=[x,y,z];D=np.diag([*(s if hasattr(s,'__len__') else (s,s,s)),1.]);MX.append(MX[-1]@(T@R(ry,1)@R(rx,0)@R(rz,2)@D if M is None else M))
    try:yield
    finally:MX.pop()
@contextmanager
def gruppo(n):
    global GR;v=GR;GR=n
    try:yield
    finally:GR=v
_g={}
def griglia(nu,nv,chiuso=0):
    if (nu,nv) not in _g:
        i,j=np.meshgrid(np.arange(nu),np.arange(nv));a=(j*(nu+1)+i).ravel();_g[nu,nv]=np.stack([np.stack([a,a+1,a+nu+2],1),np.stack([a,a+nu+2,a+nu+1],1)],1).reshape(-1,3)
    return _g[nu,nv]
def norm_griglia(Q,cu=0,cv=0):
    """normali lisce di una griglia di punti (nv,nu,3)"""
    def d(Q,ax,c):
        if c:q=np.take(Q,np.arange(Q.shape[ax]-1),ax);r=(np.roll(q,-1,ax)-np.roll(q,1,ax));return np.concatenate([r,np.take(r,[0],ax)],ax)
        return np.gradient(Q,axis=ax) if Q.shape[ax]>1 else np.zeros_like(Q)
    n=np.cross(d(Q,1,cu),d(Q,0,cv));l=np.linalg.norm(n,axis=-1)
    if (l<1e-9).any():  # poli: si prende la normale della riga accanto
        for j in range(len(Q)):
            b=l[j]<1e-9
            if b.any():k=j+1 if j+1<len(Q) and not (l[j+1]<1e-9).any() else j-1;n[j,b]=n[k].mean(0) if b.all() else n[k][b]
    return nz(n)
def pelle(Q,c=U1,m=LISCIO,s=0,uv=None,cu=0,cv=0,verso=None,x=0.,N=None):
    """superficie da una griglia di punti; verso: punto interno (le normali scappano da li') oppure direzione ('+',v)"""
    Q=np.asarray(Q,float);nv,nu=Q.shape[:2]
    if N is None:N=norm_griglia(Q,cu,cv)
    if verso is not None:
        q=(N*(np.asarray(verso[1],float) if isinstance(verso,tuple) else Q-np.asarray(verso,float))).sum()
        if q<0:N=-N
    F=griglia(nu-1,nv-1);P=Q.reshape(-1,3);n=N.reshape(-1,3);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
    if (f*n[F[:,0]]).sum()<0:F=F[:,::-1]
    a=np.linalg.norm(f,axis=1);F=F[a>1e-10]
    if callable(c):c=c(P)
    add(P,n,F,c,m,s,uv if uv is None else np.asarray(uv,float).reshape(-1,2),x)
def tubo(pts,r,c=U1,m=LISCIO,s=0,n=8,cap=1,t=1.,uv=None):
    P=A(pts,float);k=len(P);r=np.broadcast_to(np.asarray(r,float),(k,));D=nz(np.gradient(P,axis=0)) if k>2 else np.repeat(nz(P[1]-P[0])[None],2,0)
    a=np.cross(D[0],[0,1.,0] if abs(D[0,1])<.9 else [1.,0,0]);a=nz(a);R=[]
    for i in range(k):a=nz(a-D[i]*(a@D[i]));R.append((a,np.cross(D[i],a)))
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.arange(n+1)/n*2*pi;aa,bb=A([x[0] for x in R]),A([x[1] for x in R]);E=aa[:,None]*np.cos(q)[None,:,None]+bb[:,None]*np.sin(q)[None,:,None];V=P[:,None]+E*r[:,None,None]
    dr=np.gradient(r)/np.maximum(np.gradient(L),1e-6);pelle(V,c,m,s,np.stack([np.broadcast_to(q/2/pi*max(1,round(2*pi*r.max()/t)),(k,n+1)),np.broadcast_to(L[:,None]/t,(k,n+1))],-1),N=nz(E-D[:,None]*dr[:,None,None]))
    if cap:
        for e,f in((0,-1),(k-1,1)):
            if r[e]>.004:add(np.r_[P[e][None],V[e][:-1]],D[e]*f,[[0,1+i,1+(i+1)%n] for i in range(n)],c,m,s)
def giro(prof,c=U1,m=LISCIO,s=0,n=12,uv=None,fette=(0,1)):
    """solido di rotazione attorno a y: profilo di (raggio, quota); punto doppio = spigolo vivo"""
    pr=A(prof,float);i0=0;q=lerp(fette[0],fette[1],np.arange(n+1)/n)*2*pi
    for i in range(1,len(pr)+1):
        if i==len(pr) or np.allclose(pr[i],pr[i-1]):
            p=pr[i0:i]
            if len(p)>1:
                Q=np.stack([p[:,None,0]*np.cos(q),np.repeat(p[:,1:2],n+1,1),p[:,None,0]*np.sin(q)],-1);d=np.gradient(p,axis=0);N=nz(np.stack([d[:,None,1]*np.cos(q),np.repeat(-d[:,0:1],n+1,1),d[:,None,1]*np.sin(q)],-1));pelle(Q,c,m,s,N=N)
            i0=i
def sfera(p,r,c=U1,m=LISCIO,s=0,n=10,k=7,sc=(1,1,1)):
    a=np.linspace(0,pi,k+1)
    with fr(*p,s=sc):giro(np.stack([np.sin(a)*r,np.cos(a)*r],1),c,m,s,n)
SP=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)] # facce di un esaedro con vertici in ordine binario x y z
def esa(V,b=.006,c=U1,m=LISCIO,s=0,uv=None,senza=(),t=1.):
    """esaedro qualunque con gli spigoli smussati: V[ix*4+iy*2+iz]; le facce restano piane, lo smusso prende la luce"""
    V=A(V,float).reshape(8,3);ce=V.mean(0);P=[];N=[];U=[];F=[];ix={}
    if LV:b=0
    for f,q in enumerate(SP):
        p=V[list(q)];n=nz(np.cross(p[2]-p[0],p[3]-p[1]));n=n if n@(p.mean(0)-ce)>0 else -n;e=nz(p[1]-p[0]);l1,l2=np.linalg.norm(p[1]-p[0]),np.linalg.norm(p[3]-p[0]);lu=l2>l1
        for j in range(4):
            a,d,e_=p[j],p[(j+1)%4],p[(j-1)%4];w=a+(nz(d-a)+nz(e_-a))*b;ix[(q[j],f)]=len(P);P.append(w);N.append(n);r=w-p[0];u_,v_=r@nz(p[1]-p[0]),r@nz(p[3]-p[0]);U.append(((u_,v_) if lu else (v_,u_)))
        if f not in senza:k=ix[(q[0],f)];F+=[(k,k+1,k+2),(k,k+2,k+3)]
    if b:
        es={}
        for f,q in enumerate(SP):
            for j in range(4):es.setdefault(tuple(sorted((q[j],q[(j+1)%4]))),[]).append(f)
        for (a,d),(f,g) in es.items():
            if f in senza or g in senza:continue
            i,j,k,l=ix[(a,f)],ix[(d,f)],ix[(d,g)],ix[(a,g)];F+=[(i,j,k),(i,k,l)]
        for v in range(8):
            q=[ix[(v,f)] for f in range(6) if v in SP[f] and f not in senza]
            if len(q)==3:F.append(tuple(q))
    P,N=A(P),A(N);F=A(F);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);k=(f*(N[F].sum(1))).sum(1)<0;F[k]=F[k][:,::-1];add(P,N,F,c,m,s,A(U)/t)
def cassa(p,d,b=.006,c=U1,m=LISCIO,s=0,senza=(),t=1.,**k):
    h=A(d,float)/2
    with fr(*p,**k):esa([[x*h[0],y*h[1],z*h[2]] for x in(-1,1) for y in(-1,1) for z in(-1,1)],b,c,m,s,senza=senza,t=t)
def lastra(cont,sp,c=U1,m=LISCIO,s=0,buchi=(),b=.0,t=1.,x=0.,facce='ab'):
    """piastra piana: contorno nel piano xy locale, spessore lungo z (da -sp/2 a sp/2), con eventuali buchi"""
    from mathutils.geometry import tessellate_polygon as tp
    L=[A(cont,float),*[A(q,float) for q in buchi]];V=np.concatenate(L);T=tp([[(*p,0.) for p in q] for q in L]);P0=np.c_[V,np.zeros(len(V))]
    for e in(1,-1):
        if ('a' if e>0 else 'b') in facce:add(P0+[0,0,e*sp/2],[0,0,e],T,c,m,s,V/t,x)
    if sp>1e-5:
        for j,q in enumerate(L):
            n=len(q);d=np.roll(q,-1,0)-np.roll(q,1,0);nn=nz(np.stack([d[:,1],-d[:,0]],1));ar=((q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum());nn=nn if (ar>0)==(j==0) else -nn
            Q=np.stack([np.c_[q,np.full(n,z)] for z in(-sp/2,sp/2)]);Q=np.concatenate([Q,Q[:,:1]],1);N=np.stack([np.c_[nn,np.zeros(n)]]*2);N=np.concatenate([N,N[:,:1]],1);pelle(Q,c,m,s,N=N)
def tondo(x0,x1,y0,y1,r,n=3):
    """rettangolo con gli angoli tondi, antiorario"""
    r=min(r,(x1-x0)/2,(y1-y0)/2);P=[]
    for cx,cy,a in((x1-r,y0+r,-pi/2),(x1-r,y1-r,0),(x0+r,y1-r,pi/2),(x0+r,y0+r,pi)):P+=[(cx+r*math.cos(a+k/n*pi/2),cy+r*math.sin(a+k/n*pi/2)) for k in range(n+1)]
    return P
def liscia_c(P,n,chiusa=0):
    """curva morbida (centripeta) per i punti dati, n tratti in tutto a passo costante"""
    P=A(P,float)
    if len(P)<3 and not chiusa:return P[0]+(P[-1]-P[0])*np.linspace(0,1,n+1)[:,None]
    q=np.r_[P[-1:],P,P[:2]] if chiusa else np.r_[2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3];t1=max(np.linalg.norm(b-a)**.5,1e-6);t2=t1+max(np.linalg.norm(c-b)**.5,1e-6);t3=t2+max(np.linalg.norm(d-c)**.5,1e-6)
        for t in np.linspace(t1,t2,12,endpoint=False):A1=(t1-t)/t1*a+t/t1*b;A2=(t2-t)/(t2-t1)*b+(t-t1)/(t2-t1)*c;A3=(t3-t)/(t3-t2)*c+(t-t2)/(t3-t2)*d;B1=(t2-t)/t2*A1+t/t2*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3;o.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    o.append(q[-2]);o=A(o);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];x=np.linspace(0,l[-1],n+1);return np.stack([np.interp(x,l,o[:,k]) for k in range(o.shape[1])],1)
def corda(P,r=.009,c='#c9b68c',n=None,lati=None):tubo(P if n is None else liscia_c(P,n),r,col(c),'tessuto',0,lati or (5 if LV==0 else 3),0)
def duglia(p,R=.17,r=.011,c='#cbb78c',giri=3.4,su=.5):
    """cima raccolta a terra in cerchi"""
    if LV>1:return
    if LV:
        with fr(*p):giro([(R*.35,.0),(R*.5,.035),(R,.035),(R*1.08,.0)],col(c,.8),'tessuto',0,10)
        return
    n=int(giri*13);t=np.linspace(0,giri*2*pi,n+1);rr=R*(1-.13*(t/2/pi%2))+.006*np.sin(t*3.7);corda(np.stack([p[0]+np.cos(t)*rr,p[1]+r+t/2/pi*r*2*su+.004*np.sin(t*2.3),p[2]+np.sin(t)*rr],1),r,c,lati=5)
# ───────── scafo: x = mezza larghezza, da poppa (t=-1) a prua (t=1), da chiglia (v=0) a orlo (v=1)
class Scafo:
    def __init__(s,L,B,sez,orlo,chiglia,pp,ps,forma,sp=.022,tav=8):
        s.L,s.B,s.sp,s.tav=L,B,sp,tav;S=liscia_c(sez,40);l=np.linspace(0,1,41);s.sx=lambda v:np.interp(v,l,S[:,0]);s.sy=lambda v:np.interp(v,l,S[:,1]);s.orlo,s.chiglia,s.pp,s.ps,s.forma=orlo,chiglia,pp,ps,forma
    def P(s,t,v):
        t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float));k,o=s.chiglia(t),s.orlo(t);return np.stack([s.B/2*s.sx(v)*s.forma(t,v),k+(o-k)*s.sy(v),lerp(s.ps(v),s.pp(v),(t+1)/2)],-1)
    def N(s,t,v):
        e=1e-3;t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float));a,b=np.clip(t-e,-1,1),np.clip(t+e,-1,1);c,d=np.clip(v-e,0,1),np.clip(v+e,0,1);n=np.cross(s.P(t,d)-s.P(t,c),s.P(b,v)-s.P(a,v));n=nz(n);return n
    def D(s,t,v,sp=None):
        """pelle interna"""
        q=s.P(t,v)-s.N(t,v)*(s.sp if sp is None else sp);q[...,0]=np.maximum(q[...,0],0);return q
    def vy(s,t,y):
        """v alla quota y"""
        t=np.asarray(t,float);y=np.broadcast_to(np.asarray(y,float),t.shape);l=np.linspace(0,1,81);k,o=s.chiglia(t),s.orlo(t);h=s.sy(l);return np.interp(np.clip((y-k)/(o-k),0,1),h,l)
    def tz(s,z,v=1.):
        l=np.linspace(-1,1,401);return np.interp(z,s.P(l,np.full(401,v))[:,2],l)
    def largo(s,z,y,dentro=1):
        """mezza larghezza a z e quota y"""
        z,y=np.broadcast_arrays(np.asarray(z,float),np.asarray(y,float));o=np.empty(z.shape)
        for i in np.ndindex(z.shape):
            v=.8
            for _ in range(5):t=s.tz(z[i],v);v=float(s.vy(t,y[i]))
            t=s.tz(z[i],v);o[i]=(s.D(t,v) if dentro else s.P(t,v))[0]
        return o if o.ndim else float(o)
    def fascia(s,va,vb,nv,nt,posto,m=FASCIAME,c=U1,dentro=0,sp=None,off=0.,ta=-1,tb=1,lati=(1,-1),fitto=1,cc=None):
        """striscia di fasciame fra due linee v (funzioni di t)"""
        u=np.linspace(-1,1,nt+1);u=np.sin(u*pi/2)*.62+u*.38 if fitto else u;t=lerp(ta,tb,(u+1)/2);a=va(t) if callable(va) else np.full_like(t,va);b=vb(t) if callable(vb) else np.full_like(t,vb);w=np.linspace(0,1,nv+1)[:,None];V=a+(b-a)*w;T=np.broadcast_to(t,V.shape);N=s.N(T,V);Q=s.D(T,V,sp) if dentro else s.P(T,V)+N*off
        if dentro:N=-N
        uv=np.stack([V*s.tav,Q[...,2]/1.6],-1)
        for e in lati:pelle(Q*[e,1,1],c if cc is None else cc(Q).reshape(-1,3),m,posto,uv,N=N*[e,1,1])
    def bordo(s,sez,nt,posto,m=LISCIO,c=U1,v=1.,ta=-1,tb=1,lati=(1,-1),x0=.0,t=1.):
        """modanatura lungo l'orlo: sezione (in fuori, in alto) chiusa"""
        u=np.linspace(-1,1,nt+1);u=np.sin(u*pi/2)*.62+u*.38;tt=lerp(ta,tb,(u+1)/2);vv=v(tt) if callable(v) else np.full_like(tt,v);p=s.P(tt,vv);d=nz(np.gradient(p,axis=0));o=nz(np.cross(d,[0,1.,0])*[-1,1,-1]);o=o*np.sign(o[:,:1]+1e-9);S_=A(list(sez)+[sez[0]],float)
        Q=p[:,None]+o[:,None]*S_[None,:,:1]+A([0,1.,0])*S_[None,:,1:];Q[...,0]=np.maximum(Q[...,0],x0)
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S_,axis=0),axis=1))];L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];uv=np.stack(np.broadcast_arrays(l[None]/t,L_[:,None]/t),-1)
        ds=np.roll(S_[:-1],-1,0)-np.roll(S_[:-1],1,0);ns=nz(np.stack([ds[:,1],-ds[:,0]],1));ar=(S_[:-1,0]*np.roll(S_[:-1,1],-1)-np.roll(S_[:-1,0],-1)*S_[:-1,1]).sum();ns=ns if ar>0 else -ns;ns=np.r_[ns,ns[:1]];N=o[:,None]*ns[None,:,:1]+A([0,1.,0])*ns[None,:,1:]
        for e in lati:pelle(Q*[e,1,1],c,m,posto,uv,N=nz(N*[e,1,1]))
    def ruota(s,prua,larg,sporge,testa,posto,m=LISCIO,c=U1,v0=.05,n=9,alto=0.,avanti=0.,t=1.,punta=None):
        """dritto di prua o di poppa: segue il profilo e sale sopra l'orlo"""
        e=1. if prua else -1.;v=np.linspace(v0,1,n if LV==0 else 5 if LV==1 else 3);p=s.P(np.full_like(v,e),v);p[:,0]=0;d=p[-1]-p[-2];P=list(p)
        if alto:P+=[p[-1]+A([0,alto*.5,avanti*.4]),p[-1]+A([0,alto,avanti])]
        P=A(P);D=nz(np.gradient(P,axis=0));o=np.stack([0*D[:,0],-D[:,2]*e,D[:,1]*e],1);o=o*np.sign((o*[0,0,e]).sum(1)+1e-9)[:,None];k=len(P);w=np.full(k,larg/2);sg=np.broadcast_to(sporge,(k,)).copy()
        if alto:w[-1]*=testa;w[-2]*=(1+testa)/2;sg[-1]*=testa
        S_=[(-1,-.45),(-1,.55),(-.55,1.),(.55,1.),(1,.55),(1,-.45)] if LV<2 else [(-1,-.45),(-.8,1),(.8,1),(1,-.45)];Q=np.stack([P+A([1.,0,0])*(a*w)[:,None]+o*(b*sg)[:,None] for a,b in S_],1);Q=np.concatenate([Q,Q[:,:1]],1);pelle(Q,c,m,posto,cu=1,verso=None,N=None if 0 else nz(np.stack([A([1.,0,0])*np.sign(a)*abs(a)**2*1.+o*(b if b>0 else -.2)*1.2 for a,b in S_+[S_[0]]],1)))
        if alto:q=Q[-1,:-1];add(np.r_[q.mean(0)[None]+D[-1]*.012,q],D[-1],[[0,1+i,1+(i+1)%len(q)] for i in range(len(q))],c,m,posto)
        return P
def spinta(n):return n
# ───────── pezzi di bordo
LEGNO,CHIARO,SCURO='#a9763f','#c89b5e','#5e4023'
INOX,NERO,GOMMA,BIANCO='#c3c8ca','#1c1f21','#1d1f20','#ece9df'
def remo(a,b,c=CHIARO,cp=None,pala=.62):
    """remo dal girone a (impugnatura) alla pala b"""
    a,b=A(a,float),A(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;n=[7,5,3][LV];z=lambda q:a+d*q;tubo([z(0),z(.13),z(.15),z(.55),z(L-pala)],[.0165,.0165,.024,.025,.019],col(c),'assi',0,n,t=.5)
    if LV==0:tubo([z(.62),z(.86)],.028,col('#3a2415'),LISCIO,0,7)
    up=nz(np.cross(np.cross(d,[0,1.,0]),d));la=np.cross(d,up);k=[8,4,2][LV];Q=[]
    for i in range(k+1):
        u=i/k;w=.019+.052*float(ss(0,.55,u));w*=1-.25*float(ss(.93,1,u));sp=lerp(.019,.006,float(ss(0,.5,u)));p=z(L-pala*(1-u));Q.append([p+la*w*math.cos(q)+up*sp*math.sin(q) for q in np.linspace(0,2*pi,(8 if LV==0 else 4)+1)])
    pelle(Q,col(c),'assi',0,uv=[[(j*.02,i*.09) for j in range(len(Q[0]))] for i in range(k+1)],cu=1,verso=None);q=A(Q[-1][:-1]);add(np.r_[q.mean(0)[None],q],d,[[0,1+i,1+(i+1)%len(q)] for i in range(len(q))],col(cp or c),'assi',0)
def cartoccio(p,r,h,c,s=0,dir=(0,1,0),n=None):pass
def parabordo(p,h=.46,r=.085,c='#e9e6da',cima=None,ct='#24418a',s=0):
    """parabordo gonfiabile appeso alla sua cima: p = occhiello in alto"""
    p=A(p,float);n=[10,7,5][LV];k=[1.,.92,.55]
    with fr(p[0],p[1]-h,p[2]):
        pr=[(.0,0),(.018,.0),(.022,.03),(r*.55,.055),(r*.92,.10),(r,.15),(r,h-.15),(r*.92,h-.10),(r*.55,h-.055)] if LV==0 else [(.0,.02),(r*.8,.07),(r,.14),(r,h-.14),(r*.8,h-.07)];giro(pr,col(c),LUCIDO,s,n);giro([(r*.55,h-.055),(.024,h-.03),(.020,h),(.0,h)],col(ct),LUCIDO,0,n)
    if cima is not None:corda([p-[0,.01,0],*cima],.007,'#d8d2bf')
def rete_mucchio(p,rx,h,rz,seme=1,s=RETE,sug=1,n=None,csug='#d9682a',piano=None):
    """rete raccolta: cumulo a pieghe con la lima dei sugheri sopra"""
    rg=np.random.default_rng(seme);nu,nv=[(22,8),(12,4),(8,2)][LV];a=np.linspace(0,2*pi,nu+1);ph=rg.uniform(0,6.28,8)
    def z(u,a):
        f=1+.10*np.sin(a*3+ph[0])+.07*np.sin(a*5+ph[1])+.05*np.sin(a*8+ph[2]+u*5);y=h*(np.cos(u*pi/2)**.75)*(1+.16*np.sin(a*4+ph[3]+u*3)+.12*np.sin(a*7+ph[4]-u*5)+.10*np.sin(u*13+a*2));return A([p[0]+rx*f*u*np.cos(a),p[1]+np.maximum(y,0),p[2]+rz*f*u*np.sin(a)])
    Q=np.stack([np.stack([z(np.float64(u),q) for q in a]) for u in np.linspace(.02,1,nv+1)**.85]);d=Q-A(p);cc=.72+.5*ss(-.3,1,np.sin(np.arctan2(d[...,2]/rz,d[...,0]/rx)*7+ph[4]))[...,None]*U1;pelle(Q,cc.reshape(-1,3),'rete',s,uv=np.stack([Q[...,0]/.8,Q[...,2]/.8+Q[...,1]/.8],-1),cu=1,verso=A(p)-[0,.3,0])
    if sug and LV<2:
        m=11 if LV==0 else 6;t=np.linspace(0,1,m*3);q=[z(np.float64(.25+.58*abs(math.sin(u*4.4+.4))),u*2*pi*1.45+ph[5])+[0,.018,0] for u in t]
        if LV==0:corda(q,.006,'#6d6a5c',lati=3)
        for i in range(1,len(q)-1,3 if LV==0 else 3):
            e=nz(q[i+1]-q[i-1])*.042;tubo([q[i]-e,q[i]-e*.7,q[i]+e*.7,q[i]+e],[.012,.030,.030,.012],col(csug),LISCIO,0,6 if LV==0 else 4)
def cassetta(p,c='#e9e7e0',ry=0,pesce=0,s=0):
    """cassetta di plastica per il pesce"""
    with fr(*p,ry=ry):
        w,h,d=.40,.14,.60;c=col(c)
        if LV:cassa((0,h/2,0),(w,h,d),0,c,LISCIO,s,senza=(3,) if LV==0 else ());return
        for e in(-1,1):cassa((e*(w/2-.008),h/2,0),(.016,h,d),.004,c,LISCIO,s);cassa((0,h/2,e*(d/2-.008)),(w-.03,h,.016),.004,c*.95,LISCIO,s);cassa((0,h-.008,e*(d/2+.006)),(w*.6,.016,.03),.004,c,LISCIO,s)
        cassa((0,.008,0),(w-.03,.016,d-.03),0,c*.8,LISCIO,s)
        if pesce:
            rg=np.random.default_rng(int(abs(p[0])*100)+7)
            for i in range(9):x,z,a=rg.uniform(-.10,.10),rg.uniform(-.17,.17),rg.uniform(-.6,.6);e=A([math.sin(a)*.11,0,math.cos(a)*.11]);q=A([x,.075+.03*rg.random(),z]);tubo([q-e,q-e*.6,q+e*.1,q+e*.8,q+e*1.05],[.004,.019,.022,.007,.016],col('#8fa0ab') if i%2 else col('#5f7486'),LUCIDO,0,5,0)
def secchio(p,c='#2b5fa8',s=0,h=.24,r=.125):
    with fr(*p):
        n=[12,8,5][LV];giro([(0,.0),(r*.78,.0),(r*.78,.0),(r,h),(r*1.06,h),(r*1.06,h-.012)],col(c),LISCIO,s,n)
        if LV<2:giro([(r*.96,h),(r*.76,.012),(0,.012)],col(c,.55),LISCIO,s,n)
        if LV==0:corda([[r*1.04,h-.02,0],[r*.8,h-.10,.09],[0,h-.13,.115],[-r*.8,h-.10,.09],[-r*1.04,h-.02,0]],.004,'#9aa0a2',8)
def galloccia(p,ry=0,l=.16,c=INOX):
    if LV>1:return
    with fr(*p,ry=ry):
        tubo([[0,.045,-l/2],[0,.052,-l/4],[0,.052,l/4],[0,.045,l/2]],[.008,.013,.013,.008],col(c),LUCIDO,0,6 if LV==0 else 4)
        for e in(-1,1) if LV==0 else ():cassa((0,.022,e*l*.17),(.02,.045,.026),.003,col(c),LUCIDO)
def fuoribordo(p,su=0.,cv=0,c='#20262b',cb='#b9bec0'):
    """motore fuoribordo appeso allo specchio di poppa in p (spigolo alto), inclinato di 'su' radianti"""
    k=1.+.22*cv
    with fr(*p,s=k):
        cassa((0,-.05,.035),(.20,.17,.035),.005,col(NERO));cassa((0,-.05,-.055),(.18,.20,.035),.005,col('#3a4044'))
        if LV==0:
            for e in(-1,1):tubo([[e*.07,-.09,.05],[e*.07,-.09,.12]],.008,col(INOX),LUCIDO,0,6);cassa((e*.07,-.09,.125),(.055,.012,.010),.002,col(NERO))
        with fr(0,.02,-.09,rx=su):
            sz=[(-.16,.075,.10,-.02),(-.03,.105,.15,-.03),(.02,.125,.185,-.045),(.16,.128,.20,-.055),(.27,.118,.185,-.06),(.335,.085,.14,-.06),(.352,.03,.05,-.06)];n=[16,8,5][LV];sz=sz if LV==0 else sz[1::2]
            Q=[[A([math.copysign(abs(math.cos(q))**.62,math.cos(q))*a,y,z+math.copysign(abs(math.sin(q))**.62,math.sin(q))*b]) for q in np.linspace(0,2*pi,n+1)] for y,a,b,z in sz];pelle(Q,lambda P:np.where(((P[:,1]>.055)&(P[:,1]<.085))[:,None] if LV==9 else np.zeros((len(P),1),bool),col('#c9ced0'),col(c)),LUCIDO,0,cu=1,verso=A([0,.1,-.05]))
            if LV<2:
                for e in(-1,1):cassa((e*.128,.155,-.055),(.006,.045,.22),.002,col('#d8dcdc'),LUCIDO)
            sz=[(-.14,.05,.075,-.02),(-.40,.032,.060,-.02),(-.56,.026,.075,-.03),(-.60,.030,.085,-.035)];pelle([[A([math.cos(q)*a,y,z+math.sin(q)*b]) for q in np.linspace(0,2*pi,(8 if LV==0 else 4)+1)] for y,a,b,z in sz],col(cb if cv else '#2b3136'),LUCIDO,0,cu=1,verso=A([0,-.4,-.02]))
            if LV==0:
                lastra([(-.075,-.02),(.075,-.02),(.055,-.17),(-.055,-.17)],.008,col('#2b3136'),LUCIDO) if 0 else None
                with fr(0,-.55,-.06,rx=pi/2):lastra([(-.03,.10),(.03,.10),(.075,-.02),(.065,-.16),(-.065,-.16),(-.075,-.02)],.008,col('#2b3136'),LUCIDO)
            if LV<2:
                tubo([[0,-.655,.075],[0,-.655,.03],[0,-.655,-.09],[0,-.655,-.15]],[.006,.036,.036,.028],col('#2b3136'),LUCIDO,0,8 if LV==0 else 5)
                with fr(0,-.72,.0,ry=pi/2):lastra([(-.05,.05),(.07,.05),(.035,-.10),(.0,-.09)],.012,col('#2b3136'),LUCIDO)
                for i in range(3):
                    with fr(0,-.655,-.165,rz=i*2.094):
                        with fr(0,.055,0,ry=.55):lastra([(-.022,-.04),(.022,-.04),(.042,.03),(.01,.065),(-.035,.04)],.004,col('#8c9294'),LUCIDO)
            if cv==0:tubo([[.0,.02,.12],[.02,.03,.30],[.03,.035,.44]],[.014,.013,.013],col(NERO),LISCIO,0,6);tubo([[.03,.035,.44],[.037,.037,.56]],.017,col(GOMMA),LISCIO,0,7)
def timone_poppa(sc,alto,lung,posto,barra=.95,m=LISCIO,cb=LEGNO,su=.02):
    """pala appesa al dritto di poppa e barra"""
    v=np.linspace(.08,1,6);p=sc.P(np.full_like(v,-1.),v);y=p[:,1];z=p[:,2]-.055;y=np.r_[y,y[-1]+alto];z=np.r_[z,z[-1]-.0];L=np.interp(y,[y[0],0.,y[-2],y[-1]],[lung,lung*.96,.13,.10]);C=[(-a,b) for a,b in zip(z,y)]+[(-a+l,b) for a,b,l in list(zip(z,y,L))[::-1]]
    with fr(0,0,0,ry=pi/2):lastra(C,.034,U1,m,posto)
    if LV==0:
        for q in(.35,.8):w=float(np.interp(q,[0,1],[y[1],y[-2]]));zz=float(np.interp(w,y,z));cassa((0,w,zz+.02),(.046,.035,.12),.003,col('#4a4038'),LUCIDO)
    e=A([0,y[-1]-.03,z[-1]-.05]);a=e+[0,su,barra+.05];tubo(liscia_c([e,e+[0,.015,.3],a],[8,4,2][LV]),np.linspace(.024,.017,[9,5,3][LV]),col(cb),'assi',0,[7,5,3][LV],t=.4);return a
def attacchi(sc,dp=.05,xs=None,zs=None):
    """dove passano le cime: in punta a prua e sul bordo di poppa"""
    p=sc.P(1.,1.);q=sc.P(-1.,1.) if xs is None else sc.P(float(sc.tz(zs,1.)),1.);return dict(prua=[0,round(float(p[1])+dp,3),round(float(p[2])+.05,3)],poppa=[round(float(q[0]) if xs is None else xs,3),round(float(q[1])+dp,3),round(float(q[2])-(.06 if xs is None else 0),3)])
def invasatura(sc,zz,yt,larg,c='#8d6a44',alti=()):
    """selle di legno e puntelli per una barca a terra: yt quota del suolo"""
    for z in zz:
        t=float(sc.tz(z,.3));yk=float(sc.chiglia(np.float64(t)))-.02;cassa((0,(yk+yt)/2,z),(larg*.5,yk-yt,.16),.01,col(c),'assi',t=.8)
        for e in(-1,1):
            x=larg*.30;v=np.linspace(.05,.9,18);q=sc.P(np.full(18,t),v);yy=float(np.interp(x,q[:,0],q[:,1]));esa([[e*(x+a*.09),y if y==yt else yy-.01+(a*.03),z+b*.07] for a in(-1,1) for y in(yt,0) for b in(-1,1)],.008,col(c,.85),'assi',t=.8)
    for z,y in alti:
        for e in(-1,1):
            t=float(sc.tz(z,.6));v=float(sc.vy(t,y));p=sc.P(t,v)*[e,1,1];n=sc.N(t,v)*[e,1,1];a=p+n*.05;tubo([a,[p[0]+e*.55,yt,z]],.055,col(c),'assi',0,[7,5,3][LV],t=.5);cassa(p+n*.03,(.10,.26,.30),.01,col(c,.8),'assi',rz=-e*.35)
def ancora(p,ry=0,c='#5a5f60'):
    """ancorotto a quattro marre (grappino)"""
    if LV>1:return
    with fr(*p,ry=ry):
        tubo([[0,.02,-.20],[0,.05,.16]],.011,col(c),LISCIO,0,6)
        for i in range(4):a=i*pi/2+.785;tubo([[0,.02,-.20],[math.cos(a)*.07,.02+math.sin(a)*.05+.03,-.215],[math.cos(a)*.13,.05+math.sin(a)*.09,-.14]],[.009,.009,.005],col(c),LISCIO,0,5)
def boa_segnale(p,c='#d8412a',band='#1b1b1b',h=1.5,incl=.25,ry=0):
    """segnale da rete: asta con galleggiante e bandierina"""
    with fr(*p,ry=ry,rx=incl):
        tubo([[0,-.35,0],[0,h,0]],.010,col('#c9b27c'),'assi',0,[5,4,3][LV]);sfera((0,.18,0),.085,col(c),LISCIO,0,[10,7,5][LV],[7,5,3][LV],(1,1.25,1))
        if LV<2:Q=[[[0,h-.03-.26*j,0.+.32*i/3+0*j] for i in range(4)] for j in(0,1)];Q=A(Q);Q[...,0]+=.03*np.sin(Q[...,2]*16);Q[...,1]-=Q[...,2]*.12;pelle(Q,col(band),'tessuto',0,verso=('+',(1,0,0)))
# ───────── scritte a tratti sullo scafo
ALF={'A':'00 26 40|12 32','B':'00 06 36 45 44 33 03|33 42 41 30 00','C':'41 30 10 01 05 16 36 45','D':'00 06 26 44 42 20 00','E':'40 00 06 46|03 33','F':'00 06 46|03 33','G':'45 36 16 05 01 10 30 41 43 23','H':'00 06|40 46|03 43','I':'00 06','L':'06 00 40','M':'00 06 23 46 40','N':'00 06 40 46','O':'10 01 05 16 36 45 41 30 10','P':'00 06 36 45 44 33 03','Q':'10 01 05 16 36 45 41 30 10|22 40','R':'00 06 36 45 44 33 03|23 40','S':'01 10 30 41 42 33 13 04 05 16 36 45','T':'20 26|06 46','U':'06 01 10 30 41 46','V':'06 20 46','Z':'06 46 00 40',
 '0':'10 01 05 16 36 45 41 30 10','1':'05 16 10','2':'05 16 36 45 44 00 40','3':'06 46 23 33 42 41 30 10 01','4':'30 36 02 42','5':'46 06 03 33 42 41 30 10 01','6':'36 16 05 01 10 30 41 42 33 03','7':'06 46 10','8':'13 04 05 16 36 45 44 33 13 02 01 10 30 41 42 33','9':'10 30 41 45 36 16 05 04 13 43',' ':'','-':'13 33'}
def tratti(txt,h):
    """tratti della scritta: elenco di segmenti (x0,y0,x1,y1) e larghezza totale"""
    x=0;o=[]
    for ch in txt:
        for pl in ALF[ch].split('|'):
            q=[(x+int(a[0])*h/6*.92,int(a[1])*h/6) for a in pl.split()];o+=[(*a,*b) for a,b in zip(q,q[1:])]
        x+=h*(.34 if ch=='I' else .42 if ch in' 1' else .84)
    return o,x-h*.2
def scritta(sc,txt,z0,y0,h,c,off=.004,lati=(1,-1),w=.15,s=0,segue=1):
    """z0: estremo verso prua; la scritta segue lo scafo e l'insellatura: y0 e' la distanza dal bordo"""
    T,L=tratti(txt,h);w*=h
    for e in lati:
        P=[];N=[];F=[]
        for a,b,d,f in T:
            u=nz(A([d-a,f-b]));v=A([-u[1],u[0]])*w/2;k=u*w*.42;q=[A([a,b])-k-v,A([a,b])-k+v,A([d,f])+k+v,A([d,f])+k-v];i=len(P);F+=[(i,i+1,i+2),(i,i+2,i+3)]
            for g in q:
                z=z0-g[0] if e>0 else z0-L+g[0];y=(float(sc.orlo(np.float64(sc.tz(z,1.))))-y0 if segue else y0)+g[1];t=0.
                for _ in range(4):vv=float(sc.vy(sc.tz(z,.8),y));t=float(sc.tz(z,vv))
                n=sc.N(t,vv);p=sc.P(t,vv)+n*off;P.append(p*[e,1,1]);N.append(n*[e,1,1])
        P,N,F=A(P),A(N),A(F);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);r=(f*N[F[:,0]]).sum(1)<0;F[r]=F[r][:,::-1];add(P,N,F,col(c),LUCIDO,s)
def targa(p,txt,h,c,ry=0,rx=0,s=0,w=.15):
    """scritta piana centrata in p, rivolta verso +z locale"""
    T,L=tratti(txt,h);w*=h;P=[];F=[]
    for a,b,d,f in T:
        u=nz(A([d-a,f-b]));v=A([-u[1],u[0]])*w/2;k=u*w*.42;i=len(P);F+=[(i,i+1,i+2),(i,i+2,i+3)];P+=[[*g,0.] for g in(A([a,b])-k-v,A([d,f])+k-v,A([d,f])+k+v,A([a,b])-k+v)]
    P=A(P)-[L/2,h/2,0]
    with fr(*p,ry=ry,rx=rx):add(P,[0,0,1],F,col(c),LUCIDO,s)
# ───────── parti comuni agli scafi
INFO={}
def guscio(sc,nt,y0=.05,yf=.10,ds=.12,scafo=(SCAFO,FASCIAME),fini=(FINI,LUCIDO),nv=((5,1,6,2),(2,1,3,1),(1,0,1,1)),carena=LUCIDO,filo=FILO):
    """opera viva, filetto, murata, fascia di cinta: strisce separate, colori netti"""
    a,b,c,d=nv[LV];lin=lambda y:(lambda t:np.minimum(sc.vy(t,y),.97));cin=lambda t:sc.vy(t,sc.orlo(t)-ds);y1=yf if b else y0
    sc.fascia(0,lin(y0),a,nt,CARENA,carena)
    if b:sc.fascia(lin(y0),lin(yf),b,nt,filo,LUCIDO)
    sc.fascia(lin(y1),cin,c,nt,scafo[0],scafo[1])
    if d:sc.fascia(cin,1,d,nt,fini[0],fini[1])
def tondino(r,n,sx=1.,sy=1.,dx=0,dy=0):return [(dx+math.cos(a)*r*sx,dy+math.sin(a)*r*sy) for a in np.linspace(0,2*pi,n,endpoint=False)]
def banco(sc,z,y,d,sp=.035,c=CHIARO,s=0,gin=1,m='assi',lato=None):
    """panca da murata a murata, tagliata a misura dello scafo"""
    w=[float(sc.largo(z+e*d/2,y))-.004 for e in(-1,1)];x0,x1=(-1,1) if lato is None else lato
    esa([[x*w[k],y+h,z+(-1,1)[k]*d/2] for x in(x0,x1) for h in(-sp/2,sp/2) for k in(0,1)],.005,col(c) if isinstance(c,str) else c,m,s,t=.8)
    if gin and LV==0:
        for e in(-1,1):
            w0=float(sc.largo(z,y))
            for k in(-1,1):
                with fr(e*(float(sc.largo(z+k*d*.33,y+.10))-.02),y+sp/2,z+k*d*.33,ry=0 if e<0 else pi):lastra([(0,0),(.15,0),(.05,.05),(.012,.15)],.028,col('#8d6236'),'assi',t=.8)
def coperta_punta(sc,z0,prua,dy=.03,sp=.03,c=CHIARO,s=0,m='assi',bagl=.03,par=1):
    """ponticello a prua o a poppa con la sua paratia"""
    e=1 if prua else -1;t0=float(sc.tz(z0,.95));n=[9,5,3][LV];tt=np.linspace(t0,e*.985,n+1);v=sc.vy(tt,sc.orlo(tt)-dy);p=sc.D(tt,v);k=[6,4,2][LV];u=np.linspace(-1,1,k+1);w=np.maximum(p[:,0]-.002,.004);Q=np.stack([w[:,None]*u,p[:,1:2]+bagl*(1-u**2)*np.minimum(1,w[:,None]/w[0]),np.repeat(p[:,2:],k+1,1)],-1);pelle(Q,col(c) if isinstance(c,str) else c,m,s,np.stack([Q[...,0]/.8,Q[...,2]/.8],-1),verso=('+',(0,1,0)))
    if par:
        yb=float(sc.fondo);ys=np.linspace(float(p[0,1]),yb,[7,4,2][LV]);W=[max(float(sc.largo(z0,q))-.002,.02) for q in ys];P=[(a,b) for a,b in zip(W,ys)]+[(-a,b) for a,b in list(zip(W,ys))[::-1]]
        with fr(0,0,z0):lastra(P,sp,col(c,.9) if isinstance(c,str) else c*.9,m,s,t=.8)
        Q=np.stack([[w[0]*q,p[0,1]+bagl*(1-q*q)-.045*h,z0-e*(sp/2+.002)] for h in(0,1) for q in np.linspace(-1,1,k+1)]).reshape(2,k+1,3);pelle(Q,col(c,.8) if isinstance(c,str) else c*.8,m,s,verso=('+',(0,0,-e)))
def ponte(sc,z,x=0.,z0=.98,dy=.05,bagl=.05):
    """quota del ponticello di coperta_punta"""
    t=float(sc.tz(z,.97));t0=float(sc.tz(z0,.95));w=float(sc.P(t,.97)[0]);w0=float(sc.P(t0,.95)[0]);return float(sc.orlo(np.float64(t)))-dy+bagl*(1-min(1,abs(x)/max(w,.01))**2)*min(1,w/w0)
def paiolo(sc,y,z0,z1,n=7,c='#9b7348',s=0,m='assi'):
    """tavole del fondo con le fughe, sagomate sullo scafo"""
    k=[14,7,3][LV];Z=np.linspace(z0,z1,k+1);W=A([float(sc.largo(z,y)) for z in Z])-.004;D_=max(W)
    Q=np.stack([np.stack([-W,np.full(k+1,y-.03),Z],1),np.stack([W,np.full(k+1,y-.03),Z],1)],1);pelle(Q,col('#2a2119') if LV==0 else col(c,.8),m if LV else LISCIO,0 if LV==0 else s,np.stack([Q[...,0]/.8,Q[...,2]/1.6],-1),verso=('+',(0,1,0)))
    if LV:return
    x=np.linspace(-D_*.96,D_*.96,n+1);cc=col(c) if isinstance(c,str) else c
    for j in range(n):
        a,b=np.clip(x[j]+.005,-W,W),np.clip(x[j+1]-.005,-W,W);g=(b-a)>.02
        if g.sum()<2:continue
        a,b,zz=a[g],b[g],Z[g];Q=np.stack([np.stack([a,np.full(len(a),y-.02),zz],1),np.stack([a,np.full(len(a),y),zz],1),np.stack([b,np.full(len(a),y),zz],1),np.stack([b,np.full(len(a),y-.02),zz],1)],1)
        pelle(Q[:,1:3],cc*(.86+.28*((j*37)%10)/10),m,s,np.stack([Q[:,1:3,0]/.8+j*.37,Q[:,1:3,2]/1.6+j*.21],-1),verso=('+',(0,1,0)))
def ordinate(sc,zz,r=.017,c=DENTRO,cc=U1*.92,v1=.97,m=LISCIO):
    if LV:return
    for z in zz:
        t=float(sc.tz(z,.9));v0=float(sc.vy(t,sc.fondo-.01));v=np.linspace(v0,v1,8);p=sc.D(np.full(8,t),v);n=sc.N(np.full(8,t),v)
        for e in(-1,1):tubo((p-n*r*.4)*[e,1,1],r*1.25,cc,m,c,4,0)
def scalmo(sc,z,c='#6b4a2a',s=0):
    """scalmo con stroppo sul bordo; ritorna il punto dove lavora il remo"""
    t=float(sc.tz(z,1));p=sc.P(t,1.)
    for e in(-1,1):
        q=p*[e,1,1]+[-e*.012,.028,0]
        if LV==0:cassa(q+[0,.008,0],(.05,.032,.26),.005,col(LEGNO),'assi')
        if LV<2:tubo([q+[0,0,0],q+[0,.15,0]],[.0125,.010],col(c),LISCIO,s,6 if LV==0 else 4)
        if LV==0:
            with fr(*(q+[0,.075,.012]),rx=.25):giro([(.024+.006*math.cos(a),.006*math.sin(a)) for a in np.linspace(0,2*pi,6)],col('#c9b68c'),'tessuto',0,9)
    return (p+[-.012,.10,0]).tolist()
def pernaccia(sc,P,h,r=.034,c=BIANCO,cp=None):
    """testa alta della ruota di prua, con la cima dipinta"""
    return
def orlo_meta(sc,dy=.0,n=11,ta=-.985,tb=.985):
    """contorno interno del bordo: serve a coprire l'acqua dentro lo scafo"""
    t=np.sin(np.linspace(-1,1,n)*pi/2);t=lerp(ta,tb,(t+1)/2);v=np.full(n,.985);p=sc.D(t,v);p[:,1]+=dy;return [[round(float(a),3) for a in q] for q in p]
def specchio(sc,sp,posto,dentro=DENTRO,m=LUCIDO,alza=0.,c=U1):
    """specchio di poppa piano"""
    n=[14,8,4][LV];v=np.linspace(0,1,n+1);p=sc.P(np.full(n+1,-1.),v)
    ce=A([0,float(p[:,1].mean()),float(p[:,2].mean())]);o=np.r_[p,(p*[-1,1,1])[::-1]]
    if alza:pass
    nn=nz(np.cross(p[-1]-p[0],[1.,0,0]));nn=nn if nn[2]<0 else -nn;k=len(o);F=[[i,i+1,k-1-i] for i in range(n)]+[[i+1,k-2-i,k-1-i] for i in range(n)]
    def tr(q,nn,s,m,c):
        F_=A(F);f=np.cross(q[F_[:,1]]-q[F_[:,0]],q[F_[:,2]]-q[F_[:,0]]);r=(f@nn)<0;F_[r]=F_[r][:,::-1];add(q,nn,F_,c,m,s,q[:,:2]/1.6)
    tr(o,nn,posto,m,c);q=o-nn*sp;q[:,0]*=.985;tr(q,-nn,dentro,LISCIO,c*.95 if not isinstance(c,str) else c)
    # bordo superiore
    a,b=o[n],q[n];pelle(A([[a*[1,1,1],a*[-1,1,1]],[b*[1,1,1],b*[-1,1,1]]]),U1,m,FINI,verso=('+',(0,1,0)));return nn
def cavo(a,b,r=.004,c=INOX,n=3,pancia=0.,m=LUCIDO,s=0):
    a,b=A(a,float),A(b,float)
    if LV and r<.006:r=.006*(1+LV*.4)
    k=1 if not pancia else [8,4,2][LV];t=np.linspace(0,1,k+1)[:,None];P=a+(b-a)*t;P[:,1]-=pancia*4*t[:,0]*(1-t[:,0]);tubo(P,r,col(c),m,s,n,0)
def candeliere(p,h=.60,r=.0125,c=INOX):
    p=A(p,float);tubo([p,p+[0,h,0]],r,col(c),LUCIDO,0,[6,4,3][LV],LV==0)
    if LV==0:giro_a(p,[(.03,0),(.03,.006),(.016,.012),(.015,.03)],c)
def giro_a(p,prof,c,m=LUCIDO,s=0,n=9,**k):
    with fr(*p,**k):giro(prof,col(c) if isinstance(c,str) else c,m,s,n)
def salvagente(p,R=.30,r=.055,ry=0,rx=0,c='#e2622a'):
    """anello con le fasce bianche"""
    n=[24,12,8][LV];k=[8,6,4][LV];q=np.linspace(0,2*pi,n+1);a=np.linspace(0,2*pi,k+1);Q=np.stack([np.stack([(R+r*np.cos(b))*np.cos(q),(R+r*np.cos(b))*np.sin(q),np.full(n+1,r*math.sin(b))],-1) for b in a])
    f=(np.floor(q/(2*pi)*8+.5)%2==0);C=np.where(f[None,:,None],col('#f2f0ea'),col(c))
    with fr(*p,ry=ry,rx=rx):pelle(Q,np.broadcast_to(C,Q.shape).reshape(-1,3),LUCIDO,0,cu=1,cv=1,verso=None,N=nz(np.stack([np.stack([math.cos(b)*np.cos(q),math.cos(b)*np.sin(q),np.full(n+1,math.sin(b))],-1) for b in a])))
def oblo_tondo(p,r=.11,ry=0,rx=0,c='#c9a24a',x=.35):
    """portello tondo d'ottone"""
    n=[16,8,5][LV]
    with fr(*p,ry=ry):
        with fr(rx=pi/2+rx):
            giro([(0,.004),(r,.004)],U1*.02,OBLO,0,n)
            if LV<2:giro([(r*.97,.0),(r*.97,.016),(r*1.12,.022),(r*1.24,.012),(r*1.26,0)] if LV==0 else [(r*.97,.014),(r*1.25,.004)],col(c),LUCIDO,0,n)
def finestra(M,w,h,r=.05,c=U1,s=0,x=.5,sp=.018,fw=.035,mt=0,vis=1):
    """vetro con cornice sul piano locale xy rivolto a +z: M = matrice del centro"""
    with fr(M=M):
        P=tondo(-w/2,w/2,-h/2,h/2,r,3 if LV==0 else 1);lastra(P,0,U1*.02,OBLO,0,x=x,facce='a',t=1.) if not LV==9 else None
        if LV==0:
            O=tondo(-w/2-fw,w/2+fw,-h/2-fw,h/2+fw,r+fw*.7,3)
            with fr(0,0,sp/2+.002):lastra(O,sp,c,LUCIDO,s,buchi=[P[::-1]],facce='a')
            for i in range(mt):cassa((lerp(-w/2,w/2,(i+1)/(mt+1)),0,.008),(.03,h,.014),.003,c,LUCIDO,s)
        elif LV==1:
            with fr(0,0,.001):lastra(tondo(-w/2-fw,w/2+fw,-h/2-fw,h/2+fw,r,1),0,c,LUCIDO,s,buchi=[P[::-1]],facce='a')
def piano_m(p,n,su=(0,1,0),off=.006):
    n=nz(A(n,float));x=nz(np.cross(su,n));y=np.cross(n,x);M=np.eye(4);M[:3,0]=x;M[:3,1]=y;M[:3,2]=n;M[:3,3]=A(p,float)+n*off;return M
def cabina(pianta,y0,y1,posto,rast=0.,c=U1,m=LUCIDO,r=.12,porta=None):
    """pareti di una timoneria: pianta [(x,z)] antioraria vista dall'alto, spigoli arrotondati, inclinate di rast; ritorna i pannelli (centro,normale,larghezza)"""
    P=A(pianta,float);n=len(P);k=[4,2,1][LV];C=[];pan=[]
    for i in range(n):
        a,b,d=P[i-1],P[i],P[(i+1)%n];u,v=nz(a-b),nz(d-b);q=min(r,np.linalg.norm(a-b)*.45,np.linalg.norm(d-b)*.45);A0,B0=b+u*q,b+v*q
        for j in range(k+1):w=j/k;C.append((1-w)**2*A0+2*w*(1-w)*b+w*w*B0)
        g=d-b;L=np.linalg.norm(g);pan.append((b+g/2,A([g[1],-g[0]])/L,L))
    C=A(C+[C[0]]);ce=P.mean(0);d=np.roll(C[:-1],-1,0)-np.roll(C[:-1],1,0);nn=nz(np.stack([d[:,1],-d[:,0]],1));nn=nn*np.sign(((C[:-1]-ce)*nn).sum(1)).sum().clip(-1,1);nn=np.r_[nn,nn[:1]];h=y1-y0;Q=np.stack([np.stack([C[:,0]-nn[:,0]*rast*w,np.full(len(C),y0+h*w),C[:,1]-nn[:,1]*rast*w],1) for w in(0,1)]);N=nz(np.stack([nn[:,0],np.full(len(C),rast/h),nn[:,1]],1));pelle(Q,c,m,posto,N=np.stack([N,N]));o=[]
    for (ce_,no,L) in pan:
        no=no if (ce_-ce)@no>0 else -no;o.append((A([ce_[0],y0,ce_[1]]),nz(A([no[0],rast/h,no[1]])),L))
    return C,o
def tetto(C,y,sporge=.12,sp=.07,posto=FINI,bomb=.06,c=U1,m=LUCIDO,scala=None):
    """tettuccio bombato con bordo tondo, da una pianta C chiusa (x,z)"""
    P=A(C[:-1],float);ce=P.mean(0);d=np.roll(P,-1,0)-np.roll(P,1,0);n=nz(np.stack([d[:,1],-d[:,0]],1));n=n*np.sign(((P-ce)*n).sum()).clip(-1,1);O=P+n*sporge;O=np.r_[O,O[:1]];nn=np.r_[n,n[:1]];r=[(0,1.,bomb),(.5,1.,bomb*.78),(.88,1.,bomb*.18),(1.,1.,-.004),(1.,1.,-sp*.5),(.985,1.,-sp),(.80,1.,-sp)] if LV==0 else [(0,1.,bomb),(.9,1.,bomb*.15),(1.,1.,-.02),(.98,1.,-sp),(.8,1,-sp)]
    Q=np.stack([np.stack([ce[0]+(O[:,0]-ce[0])*q,np.full(len(O),y+sp+b),ce[1]+(O[:,1]-ce[1])*q],1) for q,_,b in r]);N=[]
    for i,(q,_,b) in enumerate(r):
        a_=r[max(i-1,0)];b_=r[min(i+1,len(r)-1)];dr,dy=(b_[0]-a_[0])*max(np.ptp(O[:,1]),np.ptp(O[:,0]))/2,b_[2]-a_[2];v=np.stack([nn[:,0]*(-dy),np.full(len(O),dr),nn[:,1]*(-dy)],1);N.append(nz(v))
    pelle(Q,c,m,posto,N=np.stack(N));return O
def riflettore(p,dir=(0,-1,0),r=.17,c='#d8d4c8',luce=1.):
    """lampara: padella smaltata con la lampada dentro"""
    d=nz(A(dir,float));x=nz(np.cross(d,[0,0,1.]) if abs(d[2])<.9 else np.cross(d,[1.,0,0]));M=np.eye(4);M[:3,0]=x;M[:3,1]=-d;M[:3,2]=np.cross(x,-d);M[:3,3]=p;n=[14,8,5][LV]
    with fr(M=M):
        giro([(.0,.17),(.035,.17),(.05,.13),(.05,.08),(.05,.08),(r*.6,.055),(r,-.02),(r*1.04,-.03)] if LV==0 else [(0,.16),(.05,.14),(.05,.08),(r,-.02)],col(c),LUCIDO,0,n)
        if LV<2:giro([(r*1.03,-.03),(r*.93,-.018),(r*.55,.045),(0,.05)],col('#f3efe2'),LISCIO,0,n)
        sfera((0,-.005,0),.055 if LV==0 else .07,A([1.,.93,.76])*luce,LUCE,0,[9,6,4][LV],[6,4,3][LV],(1,1.25,1))
def bitta(p,h=.16,r=.05,c='#3a3f42'):giro_a(p,[(r*1.5,0),(r*1.5,.012),(r,.02),(r,h*.8),(r*1.35,h*.86),(r*1.35,h),(0,h)] if LV==0 else [(r,0),(r,h),(0,h)],c,n=[10,6,4][LV])
def telo_orlo(sc,z0,z1,alto,s=TELO,cade=.16,colmo=None,m='tessuto',seme=0):
    """telone teso sull'orlo con colmo centrale, grinze e bordo che ricade fuori, legato con la cima"""
    nz_,nu=[(26,16),(12,8),(5,4)][LV];Z=np.linspace(z0,z1,nz_+1);t=np.clip(sc.tz(Z,1.),-.985,.985);p=sc.P(t,1.);n=sc.N(t,np.full_like(t,1.));w=p[:,0]+.035;y=p[:,1]+.045;u=np.linspace(-1,1,nu+1);Q=[]
    rg=np.random.default_rng(seme+3);f=rg.uniform(0,6,6)
    for i,z in enumerate(Z):
        k=math.sin(pi*np.clip((i+.35)/(nz_+.7),0,1))**.45;r=[]
        for a in u:
            x=a*1.16
            if abs(x)<=1:h=alto*k*(1-abs(x)**1.35)*(1.+.10*math.sin(z*5+f[0]))+.012*math.sin(z*9+x*5+f[1])*(1-x*x);r.append([x*w[i],y[i]+h-.04*(1-abs(x))*math.sin(z*6.+f[2])**2,z])
            else:q=(abs(x)-1)/.16;r.append([math.copysign(w[i]+.02*q+.008*math.sin(z*14+f[3]),x),y[i]-cade*q*(1+.18*math.sin(z*8+f[4])),z])
        Q.append(r)
    Q=A(Q);pelle(Q,U1,m,s,np.stack([Q[...,0]/.9,Q[...,2]/.9],-1),verso=('+',(0,1,0)))
    if LV==0:
        e=[Q[:,0],Q[:,-1]]
        for q in e:
            c=q+[0,.012,0];c[:,0]*=1.004;corda(c[::1],.006,'#e4ddc8',lati=4)
# ───────── i tipi. Ognuno riempie INFO: L B orlo fondo gall scalmi panche barra luci albero
def linee(L,zp,zs,b0,b1,mid,prua,poppa,k0,kp,ks,a0=1.6,a1=2.5,s0=None,s1=None,punta=0.):
    """linee di un gozzo: doppia punta, bordo insellato"""
    s0,s1=s0 or a0,s1 or a1
    return dict(orlo=lambda t:mid+np.where(t>0,prua,poppa)*np.abs(t)**2.3,chiglia=lambda t:-k0+np.where(t>0,kp,ks)*np.abs(t)**3.2,pp=lambda v:zp[0]+(zp[1]-zp[0])*np.asarray(v)**.8,ps=lambda v:-(zs[0]+(zs[1]-zs[0])*np.asarray(v)**.8),forma=lambda t,v:1-np.abs(t)**np.where(t>0,b0+(b1-b0)*v,s0+(s1-s0)*v))
SEZG=[(0,0),(.13,.015),(.40,.08),(.70,.22),(.89,.42),(.975,.68),(1.,1.)]
def gozzetto():
    """gozzo a remi da 4,6 m"""
    nt=[34,16,7][LV];sc=Scafo(4.6,1.74,SEZG,sp=.024,**linee(4.6,(1.98,2.26),(1.95,2.20),1.55,2.45,.47,.30,.20,.26,.16,.14))
    sc.fondo=-.09;guscio(sc,nt,.045,.075,.10,nv=((5,1,5,2),(2,1,2,1),(1,0,1,1)));tv=float(sc.vy(np.float64(0),-.12))
    sc.fascia(tv if LV<2 else .4,1.,[8,4,1][LV],nt,DENTRO,LISCIO,dentro=1)
    sc.bordo([(-.032,-.014),(.024,-.014),(.030,.004),(.022,.020),(-.028,.020)] if LV==0 else [(-.032,-.012),(.028,-.012),(.028,.018),(-.032,.018)],nt,0,'assi',col(LEGNO),t=.5)
    if LV<2:sc.bordo([(0,-.016),(.020,-.012),(.026,0),(.020,.012),(0,.016)] if LV==0 else [(0,-.014),(.024,0),(0,.014)],nt,0,LISCIO,col(LEGNO,.8),v=lambda t:sc.vy(t,sc.orlo(t)-.10))
    P=sc.ruota(1,.058,.030,.8,FINI,LUCIDO,alto=.34,avanti=.045,v0=.02);sc.ruota(0,.055,.028,.85,FINI,LUCIDO,alto=.17,avanti=-.02,v0=.02);pernaccia(sc,P,0)
    ordinate(sc,np.arange(-1.65,1.75,.33));paiolo(sc,-.07,-1.55,1.55,7)
    if LV<2:
        for e in(-1,1):t=np.linspace(-.93,.93,[24,10][LV]+1);v=sc.vy(t,np.full_like(t,.27)+(sc.orlo(t)-.47)*.8);p=(sc.D(t,v)+sc.N(t,v)*-.012)*[e,1,1];tubo(p,.020,U1*.9,LISCIO,DENTRO,4,0)
    for z in(-.92,.12,1.08):banco(sc,z,.315,.24,c=CHIARO)
    coperta_punta(sc,1.62,1,.045);coperta_punta(sc,-1.72,0,.05)
    sm=scalmo(sc,-.30);scalmo(sc,.62)
    with gruppo('remi'):
        for e in(-1,1):remo((e*.30,.375,-1.62),(e*.42,.365,1.42))
        if LV==0:cassa((.36,.345,.12),(.32,.02,.05),.004,col('#6b4a2a'),'assi')
    with gruppo('cose'):
        secchio((.22,-.07,-.55),'#d8c23a');duglia((-.03,ponte(sc,1.82,0,1.62,.045,.03),1.82),.12,.010);ancora((-.22,-.06,.62),.4)
        if LV<2:cassetta((-.02,-.07,-1.28),'#3f6fa8',0.);0
    with gruppo('invaso'):invasatura(sc,(-1.05,1.05),-.42,1.5)
    INFO[TIPO]=dict(**attacchi(sc),L=4.6,B=1.74,fondo=-.07,orlo=orlo_meta(sc),gall=[[0,round(P[-3][1]+.06,3),round(P[-3][2]+.02,3)],[0,.70,-2.2]],scalmi=[sm],panche=[[-.92,.333],[.12,.333],[1.08,.333]],barra=None);nomi_su(sc,1.66,.265,.115,1)
NOMI_={}
def nomi_su(sc,z0,y,h,pos=1,y2=None):
    """un gruppo per ogni nome: la pagina sceglie quale montare"""
    if LV>1:return
    for i,(n,c) in enumerate(NOMI_.get(TIPO,[])):
        with gruppo('n%d'%i):
            a=n.split('|');h0=h;h=h0*min(1,10.5/len(a[0]));scritta(sc,a[0],z0,y,h,c)
            if len(a)>1:
                T,L=tratti(a[1],h*.62);scritta(sc,a[1],z0,y+h*1.02 if y2 is None else y2,h*.66,c,w=.16)
            h=h0
def gozzo():
    """gozzo a motore da 5,9 m: ponte a prua, cassone del motore, barra e timone"""
    nt=[36,17,7][LV];sc=Scafo(5.9,2.22,SEZG,sp=.028,**linee(5.9,(2.52,2.90),(2.42,2.78),1.65,2.65,.60,.40,.22,.38,.24,.20,s0=1.75,s1=2.9))
    sc.fondo=-.06;guscio(sc,nt,.055,.095,.15,nv=((5,1,6,2),(2,1,2,1),(1,0,1,1)))
    sc.fascia(.42 if LV<2 else .45,1.,[8,4,1][LV],nt,DENTRO,LISCIO,dentro=1)
    sc.bordo([(-.045,-.016),(.030,-.016),(.038,.004),(.028,.024),(-.040,.024)] if LV==0 else [(-.045,-.012),(.035,-.012),(.035,.022),(-.045,.022)],nt,0,'assi',col(LEGNO),t=.5)
    if LV<2:sc.bordo([(0,-.024),(.026,-.018),(.034,0),(.026,.018),(0,.024)] if LV==0 else [(0,-.02),(.032,0),(0,.02)],nt,0,LISCIO,col(LEGNO,.8),v=lambda t:sc.vy(t,sc.orlo(t)-.15))
    P=sc.ruota(1,.075,.036,.8,FINI,LUCIDO,alto=.42,avanti=.06,v0=.02);sc.ruota(0,.070,.034,.85,FINI,LUCIDO,alto=.10,avanti=-.01,v0=.02);pernaccia(sc,P,0,.042)
    ordinate(sc,np.arange(-2.1,1.1,.36),.02);paiolo(sc,-.04,-2.05,1.2,8)
    coperta_punta(sc,.98,1,.05,c=CHIARO,bagl=.05);coperta_punta(sc,-2.28,0,.06)
    banco(sc,-1.92,.36,.42,c=CHIARO);banco(sc,.62,.36,.28,c=CHIARO)
    # panche laterali a poppa
    for e in(-1,1):
        Z=np.linspace(-1.72,-.98,[5,3,2][LV]);w=A([float(sc.largo(z,.36)) for z in Z])-.004;Q=np.stack([np.stack([e*w,np.full(len(Z),.377),Z],1),np.stack([e*(w-.27),np.full(len(Z),.377),Z],1),np.stack([e*(w-.27),np.full(len(Z),.342),Z],1)],1);pelle(Q[:,:2],col(CHIARO),'assi',0,np.stack([Q[:,:2,0]/.8,Q[:,:2,2]/.8],-1),verso=('+',(0,1,0)));pelle(Q[:,1:],col(CHIARO,.85),'assi',0,verso=('+',(-e,0,0)))
        if LV==0:cassa((e*(float(w[1])-.24),.15,-1.30),(.03,.40,.04),.003,col('#8d6236'),'assi')
    # cassone del motore
    esa([[x*(.34 if y<.2 else .31),y,z] for x in(-1,1) for y in(-.04,.44) for z in(-.58,.18)],.02,U1*.96,LISCIO,DENTRO);esa([[x*.345,y,z] for x in(-1,1) for y in(.44,.475) for z in(-.62,.22)],.008,col(CHIARO),'assi',t=.8)
    if LV==0:
        for z in(-.45,-.35,-.25):cassa((.335,.26,z+.02),(.014,.12,.03),.002,col('#2b2f31'))
        for x in(-.18,.18):cassa((x,.487,-.62),(.07,.012,.05),.002,col('#b99a4a'),LUCIDO)
        tubo([[.20,.475,.05],[.20,.62,.05],[.20,.66,.02]],.022,col('#4a4f52'),LUCIDO,0,7);tubo([[-.22,.475,-.05],[-.22,.62,-.12]],.009,col(INOX),LUCIDO,0,5);sfera((-.22,.64,-.13),.024,col('#a3241c'),LUCIDO,0,8,6)
    ba=timone_poppa(sc,.18,.42,FINI,.98,LUCIDO)
    if LV<2:
        for z in(1.35,):
            galloccia((0,ponte(sc,1.52),1.52),0,.2,'#8a8f91');bitta((0,ponte(sc,2.05),2.05),.17,.045,'#6b4a2a')
        for e in(-1,1):t=float(sc.tz(2.35,1.));p=sc.P(t,1.);cassa((p+[-.012,.034,0])*[e,1,1],(.045,.03,.12),.006,col('#8a8f91'),LUCIDO,ry=-e*.55)
    sm=scalmo(sc,.35)
    with gruppo('cose'):
        duglia((-.42,ponte(sc,1.28,.42),1.28),.17,.013,'#d9d4c2');duglia((.35,.385,-1.98),.14,.011,'#4a7fb0');ancora((.36,ponte(sc,1.38,.36)-.01,1.38),.3)
        for e,z,cc in((-1,-1.1,'#e9e6da'),(-1,.25,'#e9e6da'),(1,-.55,'#e9e6da'),(1,.8,'#e9e6da')):
            t=float(sc.tz(z,1.));p=sc.P(t,1.);n=sc.N(t,1.);q=(p+n*.105+[0,-.02,0])*[e,1,1];parabordo(q,.42,.08,cc,[(p+[0,.03,0]+n*.03)*[e,1,1],(p+[-.05,.035,0])*[e,1,1],(p+[-.09,-.06,0])*[e,1,1]])
        secchio((.62,-.04,.38),'#d9d9d2');cassetta((-.55,-.04,.32),'#e9e7e0',.1)
    with gruppo('rete'):
        rete_mucchio((.02,.36,.60),.55,.30,.32,3);cassetta((.45,-.04,.32),'#3f6fa8',.05,1)
        boa_segnale((-.70,.34,.3),h=1.35,incl=-.2);boa_segnale((-.62,.36,.36),'#e8b52a','#a3241c',1.2,-.16)
    with gruppo('tuga'): # cabinetta bassa di prua
        z0,z1=.16,1.75;n=[14,7,4][LV];k=[12,8,5][LV];Z=np.linspace(z0,z1,n+1);Q=[]
        for z in Z:
            u=(z-z0)/(z1-z0);w=min(.80-.10*u**2,float(sc.largo(z,.82 if z>.98 else .60))-.12);y0=.34 if z<.99 else float(sc.orlo(sc.tz(z,1.)))-.08;h=(1.22-.02*u)*float(1-ss(.62,1.,u))+(y0 if z>=.99 else 0)*float(ss(.62,1.,u));w*=1-.25*float(ss(.6,1.,u));r=[]
            for a in np.linspace(0,pi,k+1):c,s=math.cos(a),math.sin(a);r.append([w*math.copysign(abs(c)**.42,c),y0+(h-y0)*abs(s)**.42,z])
            Q.append(r)
        Q=A(Q);pelle(Q,U1,LUCIDO,DENTRO,cu=0,verso=A([0,.5,.8]))
        C=Q[0];W=[(float(p[0]),float(p[1])) for p in C]+[(-float(C[0][0]),-.03),(float(C[0][0]),-.03)]
        with fr(0,0,z0):lastra(W,.04,U1*.97,LUCIDO,DENTRO)
        if LV<2:
            with fr(0,0,z0-.024):lastra(tondo(-.27,.27,0.,1.02,.05,2),.02,col('#7a5230'),'assi',0,facce='b',t=.8)
            if LV==0:sfera((.2,.55,z0-.05),.018,col('#b99a4a'),LUCIDO,0,7,5)
            tubo([[-.72,1.235,z0+.1],[-.72,1.27,z0+.14],[-.72,1.27,z0+.8],[-.70,1.225,z0+.86]],.013,col('#b99a4a'),LUCIDO,0,5) if 0 else None
            for e in(-1,1):
                for z in(.48,.90):i=int(np.argmin(abs(Z-z)));oblo_tondo((e*(float(Q[i][0][0])-.004),.93,z),.085,0 if 0 else (pi/2 if e>0 else -pi/2))
            cassa((0,1.245,.72),(.42,.05,.42),.012,U1*.9,LUCIDO,DENTRO)
        tubo([[0,1.2,.36],[0,2.05,.36]],[.028,.018],col(CHIARO),'assi',0,[7,5,3][LV]);sfera((0,2.07,.36),.035,A([1.,.96,.86])*.5,LISCIO,0,7,5)
    with gruppo('tenda'): # tendalino
        z0,z1=-2.0,.15;w=.92;y=1.92;n=[10,6,3][LV];k=[8,4,2][LV];Z=np.linspace(z0,z1,n+1);u=np.linspace(-1,1,k+1);Q=A([[[x*w,y+.16*(1-x*x)-.03*math.sin((z-z0)/(z1-z0)*pi*2)**2,z] for x in u] for z in Z]);pelle(Q,U1,'tessuto',TELO,np.stack([Q[...,0],Q[...,2]],-1),verso=('+',(0,1,0)))
        for f,g in((Q[0],-1),(Q[-1],1)):pelle(np.stack([f,f-[0,.12,0]]),U1*.92,'tessuto',TELO,verso=('+',(0,0,g)))
        for e in(-1,1):
            pelle(np.stack([Q[:,0 if e<0 else -1],Q[:,0 if e<0 else -1]-[0,.12,0]]),U1*.92,'tessuto',TELO,verso=('+',(e,0,0)))
            for z in(z0+.04,-.92,z1-.04):t=float(sc.tz(z,1.));p=sc.P(t,1.)*[e,1,1];tubo([p-[e*.02,0,0],[e*(w-.02),y,z]],.014,col(INOX),LUCIDO,0,[6,4,3][LV],0)
    with gruppo('telo'):telo_orlo(sc,-2.35,1.15,.34,colmo=None,seme=1)
    INFO[TIPO]=dict(**attacchi(sc),L=5.9,B=2.22,fondo=-.04,orlo=orlo_meta(sc),gall=[[0,round(ponte(sc,2.05)+.12,3),2.05],[0,.84,-2.76]],panche=[[-1.92,.378],[.62,.378]],lato=[.80,.378,-1.35],barra=[round(float(q),3) for q in ba],scalmi=[sm]);nomi_su(sc,2.20,.325,.125,1)
def lancia():
    """lancia di vetroresina con specchio e fuoribordo, 4,7 m"""
    nt=[30,14,7][LV];sez=[(0,0),(.30,.05),(.66,.17),(.88,.32),(.935,.44),(.96,.62),(1.,1.)]
    sc=Scafo(4.7,1.86,sez,sp=.05,orlo=lambda t:.50+.22*np.maximum(t+.2,0)**2.2,chiglia=lambda t:-.20+.24*np.maximum(t-.1,0)**2.6/.76,pp=lambda v:1.86+.62*np.asarray(v)**.9,ps=lambda v:-2.10-.06*np.asarray(v),forma=lambda t,v:np.where(t>-.1,1-np.maximum((t+.1)/1.1,0)**(1.75+1.0*v),1.)*(1-.10*np.maximum(-t-.1,0)**2/.81))
    sc.fondo=-.04;guscio(sc,nt,.04,.085,.12,scafo=(SCAFO,LUCIDO),nv=((5,1,4,2),(2,1,2,1),(1,0,1,1)))
    sc.fascia(.40,1.,[7,3,1][LV],nt,DENTRO,LUCIDO,dentro=1)
    sc.bordo([(-.10,-.02),(.01,-.03),(.034,-.022),(.040,.004),(.026,.026),(-.02,.034),(-.10,.030)] if LV==0 else [(-.10,-.02),(.035,-.02),(.035,.024),(-.10,.028)],nt,FINI,LUCIDO)
    if LV<2:sc.bordo([(.028,-.018),(.050,-.012),(.050,.008),(.028,.014)],nt,0,LISCIO,col('#24282b'))
    specchio(sc,.05,SCAFO);ys=float(sc.orlo(np.float64(-1)));z1=-2.15
    # paiolo e panche stampate
    k=[12,6,3][LV];Z=np.linspace(-2.08,1.5,k+1);W=A([float(sc.largo(z,-.03)) for z in Z]);Q=np.stack([np.stack([-W,np.full(k+1,-.03),Z],1),np.stack([W,np.full(k+1,-.03),Z],1)],1);pelle(Q,U1*.86,LISCIO,DENTRO,verso=('+',(0,1,0)))
    for z,d in((-.55,.34),(.55,.32)):
        banco(sc,z,.30,d,.04,U1*.98,DENTRO,0,LUCIDO)
        w=float(sc.largo(z,.12))-.0;esa([[x*.30,y,z+q*(d/2-.04)] for x in(-1,1) for y in(-.04,.29) for q in(-1,1)],.01,U1*.92,LUCIDO,DENTRO)
    banco(sc,-1.88,.30,.40,.04,U1*.98,DENTRO,0,LUCIDO);coperta_punta(sc,1.18,1,.05,c=U1*.97,s=DENTRO,m=LUCIDO,bagl=.03)
    if LV<2:
        yp=lambda x,z:ponte(sc,z,x,1.18,.05,.03);galloccia((0,yp(0,1.72),1.72),0,.16);p=sc.P(1.,1.);cassa(p+[0,.004,-.045],(.10,.066,.15),.012,U1,LUCIDO,FINI);[galloccia((e*.78,.555,-1.9),0,.13) for e in(-1,1)]
        for e in(-1,1):tubo([[e*.44,yp(.44,1.30)-.005,1.30],[e*.44,yp(.44,1.30)+.06,1.33],[e*.25,yp(.25,1.72)+.06,1.70],[e*.25,yp(.25,1.72)-.005,1.73]],.011,col(INOX),LUCIDO,0,[6,4][LV],0)
    with gruppo('motore'):fuoribordo((0,ys+.035,z1),0.,0)
    with gruppo('alzato'):fuoribordo((0,ys+.035,z1),-.95,0)
    with gruppo('cose'):
        esa([[-.14+x*.14,y,-1.72+q*.18+.02] for x in(0,1) for y in(-.03,.20) for q in(0,1)],.03,col('#c2281e'),LUCIDO);duglia((.30,-.03,.95),.14,.010,'#d9d4c2');secchio((-.42,-.03,.05),'#2b5fa8')
        remo((.72,.10,-1.45),(.50,.16,1.05),'#c9b27c',pala=.5);remo((.62,.03,-1.45),(.40,.10,1.05),'#c9b27c',pala=.5)
        for e,z in((1,-1.0),(-1,.2)):t=float(sc.tz(z,1.));p=sc.P(t,1.);n=sc.N(t,1.);parabordo((p+n*.13+[0,-.03,0])*[e,1,1],.40,.075,'#e9e6da',[(p+n*.05+[0,.02,0])*[e,1,1],(p+[-.06,.04,0])*[e,1,1]])
    with gruppo('telo'):telo_orlo(sc,-1.7,1.25,.22,seme=5,cade=.12)
    INFO[TIPO]=dict(**attacchi(sc,.04,.80,-1.95),L=4.7,B=1.86,fondo=-.03,orlo=orlo_meta(sc,ta=-.995),gall=[[0,round(yp(0,1.72)+.04,3) if LV<2 else .7,1.72],[.78,.59,-1.9]],panche=[[-1.88,.32],[-.55,.32],[.55,.32]],barra=[.037,ys+.09,z1+.44],scafo=0);nomi_su(sc,1.40,.30,.105,1)
def gommone():
    """gommone con consolle, 5,4 m"""
    k=[40,20,10][LV];n=[14,8,5][LV];r=.235
    C=[(.80,.36,-2.55),(.80,.36,-1.6),(.80,.36,-.2),(.77,.40,.8),(.60,.50,1.75),(.27,.60,2.38),(0,.62,2.52)];C=C+[(-x,y,z) for x,y,z in C[-2::-1]];P=liscia_c(C,k);R_=np.full(k+1,r);tubo(P,R_,U1,LISCIO,SCAFO,n,0)
    for e in(-1,1):
        with fr(e*.80,.36,-2.55,rx=-pi/2):giro([(r,0),(r*.96,.10),(r*.62,.30),(r*.30,.42),(0,.43)] if LV==0 else [(r,0),(r*.7,.26),(0,.42)],U1,LISCIO,FINI,n)
    # bottazzo e cimetta
    if LV<2:
        D=nz(np.gradient(P,axis=0));o=nz(np.cross([0,1.,0],D));o=o*np.sign((o*P).sum(1,keepdims=True)+1e-6);tubo(P+o*(r-.004),.030,U1*.9,LISCIO,FINI,6 if LV==0 else 4);q=P+o*r*.72+A([0,r*.72,0])
        if LV==0:
            for i in range(3,k-3,4):
                m=liscia_c([q[i],(q[i]+q[i+3])/2+o[i]*.05-[0,.05,0],q[i+3]],5) if i+3<k-2 else None
                if m is not None:corda(m,.008,'#e4e0d2',lati=4);cassa(q[i],(.05,.02,.07),.004,U1*.8,LISCIO,FINI)
    # carena rigida e pagliolo
    t=np.linspace(0,1,[14,7,4][LV]+1);Q=[]
    for u in t:z=lerp(-2.45,2.05,u);w=.74*(1-u**4.2)+.02;kk=-.30+.62*max(u-.45,0)**2.2*3.2;y=.22+.30*u**4;Q.append([[-w,y,z],[-w*.92,y-.12*(1-u),z],[0,min(kk,y-.02),z],[w*.92,y-.12*(1-u),z],[w,y,z]])
    Q=A(Q);pelle(np.repeat(Q,1,0)[:,:3],U1,LUCIDO,CARENA,verso=('+',(-.6,-1,0)));pelle(Q[:,2:],U1,LUCIDO,CARENA,verso=('+',(.6,-1,0)))
    with fr(0,0,-2.45):lastra([(Q[0][i][0],Q[0][i][1]) for i in(0,1,2,3,4)]+[(.74,.60),(.45,.66),(-.45,.66),(-.74,.60)],.06,U1,LUCIDO,CARENA)
    Z=np.linspace(-2.42,1.95,[10,5,3][LV]+1);W=.66*(1-np.clip((Z-.6)/1.9,0,1)**2.4)+.02;Q=np.stack([np.stack([-W,.17+.18*np.clip((Z-1.)/1.,0,1)**2,Z],1),np.stack([W,.17+.18*np.clip((Z-1.)/1.,0,1)**2,Z],1)],1);pelle(Q,U1*.85,LISCIO,DENTRO,verso=('+',(0,1,0)))
    # consolle, volante, sedile, roll-bar
    esa([[x*(.34 if y<.5 else .30),y,z] for x in(-1,1) for y,z in((.17,-.30),(.17,.38),(.92,-.22),(.92,.12))],.035,U1,LUCIDO,DENTRO);esa([[x*.27,y,z] for x in(-1,1) for y,z in((.90,.02),(.90,.10),(1.20,-.10),(1.20,-.075))],.004,U1*.05,OBLO) if LV<2 else None
    with fr(0,.86,-.30,rx=-.5):
        with fr(rx=pi/2):giro([(.165+.014*math.cos(a),.014*math.sin(a)) for a in np.linspace(0,2*pi,[8,5,4][LV])],col(NERO),LISCIO,0,[20,10,6][LV])
        if LV==0:
            for i in range(3):a=i*2.094+.5;tubo([[0,0,0],[math.cos(a)*.16,math.sin(a)*.16,0]],.009,col(INOX),LUCIDO,0,5)
            tubo([[0,0,0],[0,-.0,.12]],.022,col(NERO),LISCIO,0,7)
    esa([[x*.36,y,z] for x in(-1,1) for y in(.17,.50) for z in(-1.30,-.78)],.03,U1*.97,LUCIDO,DENTRO);esa([[x*.37,y,z] for x in(-1,1) for y in(.50,.59) for z in(-1.32,-.76)],.03,U1,'tessuto',TELO);esa([[x*.34,y,z] for x in(-1,1) for y,z in((.62,-1.33),(.62,-1.25),(.95,-1.40),(.95,-1.33))],.025,U1,'tessuto',TELO)
    esa([[x*.46,y,z] for x in(-1,1) for y in(.17,.42) for z in(.95,1.45)],.03,U1,'tessuto',TELO)
    if LV<2:
        for e in(-1,1):tubo([[e*.55,.42,-2.25],[e*.52,1.25,-2.32],[e*.44,1.42,-2.33],[0,1.46,-2.33]],.022,col(INOX),LUCIDO,0,[7,4][LV],0)
        sfera((0,1.52,-2.33),.045,col('#f4f4f0'),LUCIDO,0,8,6)
    fuoribordo((0,.67,-2.48),0.,1,'#e9ebeb','#d9dcdc')
    with gruppo('cose'):duglia((.0,.36,1.72),.14,.010,'#2b5fa8');esa([[-.55+x*.24,y,-1.95+q*.38] for x in(0,1) for y in(.17,.40) for q in(0,1)],.03,col('#c2281e'),LUCIDO)
    if LV<2:
        for i,(nm,cc) in enumerate(NOMI_.get(TIPO,[])):
            with gruppo('n%d'%i):
                for e in(-1,1):targa((e*(.80+r*.93+.012),.44,-1.0),nm,.12,cc,e*pi/2,-.36)
    O=[];[O.append([round(abs(float(p[0])),3),round(float(p[1])+.12,3),round(float(p[2]),3)]) for p in P[:k//2+1:max(1,k//16)]]
    INFO[TIPO]=dict(prua=[0,.80,2.60],poppa=[.80,.62,-2.4],L=5.6,B=2.07,fondo=.17,orlo=O,gall=[[0,.83,2.45],[.80,.60,-2.3]],panche=[[-1.04,.60]],barra=[0,.99,-.30])
# ───────── barche pontate
def bagliolo(sc,z0,z1,n,buco=None,dy=.03,bomb=.06,c='#b08a5a',m='assi',s=0,z_=None):
    """coperta bombata fra z0 e z1 con un'apertura centrale larga buco(z); ritorna la quota al centro"""
    Z=np.linspace(z0,z1,n+1) if z_ is None else A(z_,float);t=np.clip(sc.tz(Z,.98),-.995,.99);v=sc.vy(t,sc.orlo(t)-dy);p=sc.D(t,v);W=np.maximum(p[:,0]-.002,.004);k=[8,4,2][LV];cc=col(c) if isinstance(c,str) else c
    y=lambda x,i:p[i,1]+bomb*(1-(x/W[i])**2)*min(1,W[i]/W.max())
    def striscia(a,b,k):
        Q=A([[[x,y(x,i),Z[i]] for x in np.linspace(a[i],b[i],k+1)] for i in range(len(Z))]);pelle(Q,cc,m,s,np.stack([Q[...,0]/.8,Q[...,2]/.8],-1),verso=('+',(0,1,0)))
    if buco is None:striscia(-W,W,k)
    else:g=A([buco(z) for z in Z]);striscia(-W,-g,max(1,k//3));striscia(g,W,max(1,k//3))
    return lambda z,x=0.:float(np.interp(z,Z,p[:,1])+bomb*(1-(x/np.interp(z,Z,W))**2)*min(1,np.interp(z,Z,W)/W.max()))
def draglie(sc,zz,h=.62,dy=0.,c=INOX,capi=(None,None),x_=.07):
    """candelieri e draglie lungo il bordo"""
    for e in(-1,1):
        P=[]
        for z in zz:t=float(sc.tz(z,1.));p=sc.P(t,1.);q=[e*(p[0]-x_),p[1]+dy,z];P.append(q);candeliere(q,h,c=c)
        a=[capi[0](e)] if capi[0] else [];b=[capi[1](e)] if capi[1] else []
        for f in(.52,.97) if LV==0 else (.97,):cavo_n([*[[q[0],q[1]+(q[3] if len(q)>3 else h)*f,q[2]] for q in a+P+b]],.0035)
def cavo_n(P,r=.004,c=INOX,n=3):tubo(P,max(r,.006*(1+LV*.4)) if LV else r,col(c),LUCIDO,0,n,0)
def verricello_v(p,k=1.):giro_a(p,[(.062*k,0),(.062*k,.02),(.046*k,.035),(.038*k,.075),(.046*k,.10),(.050*k,.108),(.050*k,.12),(.02*k,.125),(0,.125)] if LV==0 else [(.06*k,0),(.045*k,.12),(0,.12)],INOX,n=[14,6,4][LV])
def ruota_t(p,R=.42,rx=0.,c=INOX,r=.014,raggi=6,cr=None):
    with fr(*p,rx=rx):
        with fr(rx=pi/2):giro([(R+r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,2*pi,[8,5,4][LV])],col(cr or c),LUCIDO,0,[28,12,8][LV])
        if LV<2:
            for i in range(raggi if LV==0 else 3):a=i*2*pi/(raggi if LV==0 else 3);cavo([0,0,0],[math.cos(a)*R,math.sin(a)*R,0],.006,c,4)
            with fr(rx=pi/2):giro([(0,-.03),(.035,-.03),(.035,.03),(0,.03)],col(c),LUCIDO,0,8)
def vela_gonfia(A_,B_,C_,fr_=.10,lato=1,c='#f1ede0',n=None,stecche=0,s=0):
    """vela triangolare: A mura, B penna, C bugna; pancia verso il lato dato, bordi a filo dritto"""
    n=n or [14,8,4][LV];A_,B_,C_=(A(q,float) for q in(A_,B_,C_));Q=[];U=[]
    for i in range(n+1):
        u=i/n;a=A_+(B_-A_)*u;b=C_+(B_-C_)*u;L=np.linalg.norm(b-a);r=[]
        rr=[]
        for j in range(n+1):
            w=j/n;x=w**.9;p=a+(b-a)*x;p=p+A([lato,0,0])*L*fr_*4*x**.75*(1-x)*1.05*(.55+.45*math.sin(pi*min(1,u*1.2+.1)));p=p+(b-a)*(.03*math.sin(pi*u)*x*x if stecche else -.02*math.sin(pi*u)*x);r.append(p);rr.append((x*L/1.2,(a+(b-a)*x)[1]/1.2))
        Q.append(r);U.append(rr)
    Q=A(Q);pelle(Q,col(c),'tessuto',s,A(U),verso=('+',(lato,0,0)))
    if LV==0:
        for i in range(1,1+(stecche or 6)):
            k=i/(1+(stecche or 6))*n;i0=int(k);f=k-i0;q=Q[i0]*(1-f)+Q[min(i0+1,n)]*f
            for e in(-1,1):pelle(np.stack([q+[e*.004,-.012,0],q+[e*.004,.012,0]]),col(c,.80),LISCIO,s,verso=('+',(e,0,0)))
    return Q
def sartie(alb,yt,zc,xc,yc,yb,c=INOX,croc=()):
    """sartie dalle lande alla testa d'albero passando per le crocette"""
    for e in(-1,1):
        P=[[e*xc,yc,zc]]+[[e*w,y,alb[2]-.06*w] for y,w in croc]+[[e*.04,yt,alb[2]]]
        cavo_n(P,.0045,c)
        if croc:cavo([e*(xc-.02),yc,zc+.18],[e*.06,croc[0][0]-.08,alb[2]],.0045,c)
        if LV==0:
            d=nz(A(P[1])-A(P[0]));tubo([A(P[0])+d*.10,A(P[0])+d*.12,A(P[0])+d*.32,A(P[0])+d*.34],[.006,.012,.012,.006],col(c),LUCIDO,0,6)
        for y,w in croc:tubo([[e*.04,y-.03,alb[2]],[e*w,y,alb[2]-.06*w]],[.026,.016],col('#cfd3d4'),LUCIDO,0,[6,4,3][LV])
def sloop():
    """barca a vela di vetroresina, 9,8 m, ruota e tuga stampata"""
    nt=[36,17,8][LV];sez=[(0,0),(.22,.03),(.52,.12),(.78,.27),(.92,.45),(.975,.68),(1.,1.)]
    sc=Scafo(9.8,3.2,sez,sp=.05,orlo=lambda t:1.02+.36*np.maximum(t,0)**1.7+.05*np.maximum(-t,0)**2,chiglia=lambda t:-.46+.50*np.maximum(t,0)**2.6+.56*np.maximum(-t,0)**2.4,pp=lambda v:4.15+.85*np.asarray(v)**.9,ps=lambda v:-4.45-.34*(1-np.asarray(v)),forma=lambda t,v:np.where(t>-.08,1-np.maximum((t+.08)/1.08,0)**(1.55+.65*v),1-(.24+.14*(1-v))*np.maximum((-t-.08)/.92,0)**1.9))
    sc.fondo=.5;guscio(sc,nt,.05,.15,.19,scafo=(SCAFO,LUCIDO),fini=(SCAFO,LUCIDO),nv=((5,1,7,2),(2,1,3,1),(1,0,1,1)));specchio(sc,.05,SCAFO,dentro=SCAFO)
    if LV<2:
        ya=lambda d:(lambda t:sc.vy(t,sc.orlo(t)-d));sc.fascia(ya(.165),ya(.125),1,nt,FINI,LUCIDO,off=.003)
    sc.bordo([(-.055,-.012),(.012,-.026),(.020,0),(.010,.030),(-.050,.032)] if LV==0 else [(-.05,-.01),(.015,-.02),(.015,.03),(-.05,.03)],nt,0,LUCIDO,col('#c9cdce') if LV else col('#b7bcbe'))
    W=lambda z:.84 if z<-1.45 else 0.
    Y0=bagliolo(sc,-4.42,-1.45,[8,4,2][LV],lambda z:.84,.02,.05,U1*.95,LUCIDO,DENTRO);Y=bagliolo(sc,-1.45,4.9,[18,8,4][LV],None,.02,.07,U1*.95,LUCIDO,DENTRO)
    # pozzetto: panche, fondo, mastra
    zc0,zc1=-4.36,-1.45;yb,yf=.95,.52
    for e in(-1,1):
        P=[[e*.86,Y0(-3,.84)+.18],[e*.80,Y0(-3,.84)+.19],[e*.74,yb+.02],[e*.42,yb],[e*.40,yb-.05],[e*.40,yf]];P=[[e*.93,Y0(-3,.84)-.02]]+P;Q=np.stack([[[*q,z] for q in P] for z in(zc0,zc1)])
        N=[nz(A([e*.6,1,0])),nz(A([e*.6,1,0])),A([0,1.,0]),nz(A([-e,.2,0])),A([0,1.,0]),nz(A([-e,.3,0])),A([-e,0,0.])]
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];d=nz(A([-(b[1]-a[1]),b[0]-a[0],0.]));d=d if (d@A([-e*.5,1.,0]))>0 or i==0 else -d
            if i==0:d=nz(A([e,.4,0]))
            pelle(Q[:,i:i+2],U1*(.97 if i<4 else .92),LUCIDO,DENTRO,verso=('+',d))
        if LV==0:pelle([[[e*.72,yb+.012,z],[e*.46,yb+.012,z]] for z in np.linspace(-4.2,-1.6,3)],col('#b08a5a'),'assi',0,[[(j*.33,z) for j in(0,1)] for z in(0,1.6,3.2)],verso=('+',(0,1,0)))
        cassa((e*.86,Y0(-3,.84)+.09,zc0-.0),(.14,.22,.03),.004,U1,LUCIDO,DENTRO)
    pelle([[[-.42,yf,zc0],[.42,yf,zc0]],[[-.42,yf,zc1],[.42,yf,zc1]]],col('#a98457'),'assi',0,[[(0,0),(1,0)],[(0,3.6),(1,3.6)]],verso=('+',(0,1,0)));pelle([[[-.86,yf,zc0],[.86,yf,zc0]],[[-.86,1.10,zc0],[.86,1.10,zc0]]],U1*.93,LUCIDO,DENTRO,verso=('+',(0,0,1)))
    # tuga
    z0,z1=-1.45,2.75;n=[22,11,5][LV];k=[14,9,6][LV];Z=np.linspace(z0,z1,n+1);Q=[];wr=[];hr=[]
    for z in Z:
        u=(z-z0)/(z1-z0);w=lerp(1.02,.52,u**1.6);h=(.50-.17*u)*float(1-ss(.72,1.,u)**1.0)+.001;yb_=Y(z,w)-.012;hr.append(h);wr.append(w);r=[]
        for a in np.linspace(0,pi,k+1):c,s=math.cos(a),math.sin(a);r.append([w*math.copysign(abs(c)**.50,c)*(1-.10*abs(s)),yb_+h*abs(s)**.55+.05*abs(s)**2*min(1,h/.2),z])
        Q.append(r)
    Q=A(Q);pelle(Q,U1,LUCIDO,DENTRO,verso=A([0,.9,.5]))
    with fr(0,0,z0):lastra([(p[0],p[1]) for p in Q[0]]+[(-.84,.52),(.84,.52)],.04,U1*.98,LUCIDO,DENTRO,buchi=[[(.31,.95),(.31,1.52),(-.31,1.52),(-.31,.95)]] if LV==0 else ())
    if LV<2:
        with fr(0,0,z0+.06 if LV==0 else z0-.03):lastra([(-.32,.93),(.32,.93),(.32,1.54),(-.32,1.54)],.0,col('#7a4f2c'),'assi',facce='b',t=.8)
        cassa((0,float(Q[0].max(0)[1])+.018,z0+.42),(.72,.045,.86),.012,U1*.95,LUCIDO,DENTRO)
        # vetri laterali: una fascia scura per lato
        for e in(-1,1):
            for a,b in((-1.05,-.20),(-.08,.85),(1.0,1.75)):
                m=[14,5][LV];R=[]
                for z in np.linspace(a,b,m+1):
                    i=np.interp(z,Z,np.arange(n+1));i0=min(int(i),n-1);f=i-i0;p=Q[i0]*(1-f)+Q[i0+1]*f;p=p if e>0 else p[::-1];L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:k//2+1],axis=0),axis=1))];u=float((z-a)/(b-a));kk=math.sin(pi*np.clip(u,.0,1.))**.22;h=float(np.interp(z,Z,hr));lo,hi=h*(.50-.22*kk),h*(.50+.24*kk)
                    R.append([[np.interp(q,L_,p[:k//2+1,j])+(e*.010 if j==0 else .003 if j==1 else 0) for j in range(3)] for q in np.linspace(lo,hi,5 if LV==0 else 2)])
                pelle(R,U1*.02,OBLO,0,verso=('+',(e,.1,0)))
            # tientibene
            if LV==0:
                for i in range(4):z=-.9+i*.62;q=[e*(float(np.interp(z,Z,wr))-.26),float(np.interp(z,Z,Q[:,k//2,1]))-.03,z];cassa((q[0],q[1]+.005,z),(.03,.05,.05),.004,col('#8d6236'),'assi');tubo([[q[0],q[1]+.03,z],[e*(float(np.interp(z+.62,Z,wr))-.26),float(np.interp(z+.62,Z,Q[:,k//2,1])),z+.62]],.014,col('#8d6236'),'assi',0,6) if i<3 else None
        yh=float(np.interp(1.55,Z,Q[:,k//2,1]));cassa((0,yh+.012,1.55),(.52,.035,.52),.014,U1*.05,OBLO);cassa((0,Y(3.35)+.01,3.35),(.48,.035,.48),.014,U1*.05,OBLO)
    # albero, boma, sartiame
    zA=.72;yA=float(np.interp(zA,Z,Q[:,k//2,1]))-.02;yt=13.1;al=col('#d6d9da')
    with fr(0,0,zA,s=(1,1,1.45)):tubo([[0,yA,0],[0,yA+6,0],[0,yt,0]],[.062,.060,.045],al,LUCIDO,0,[10,7,4][LV])
    lz=float(sc.P(float(sc.tz(zA-.25,1.)),1.)[0])-.09;yl=float(sc.orlo(np.float64(sc.tz(zA-.25,1.))));sartie((0,0,zA),yt-.25,zA-.25,lz,yl,yA,croc=((6.0,1.02),(9.6,.72)))
    zp=float(sc.P(1.,1.)[2]);cavo([0,yt-.05,zA-.05],[0,1.32,-4.42],.0045)
    if LV<2:tubo([[0,yt,zA-.02],[0,yt+.32,zA-.02]],.008,col('#e9e9e4'),LUCIDO,0,4);cassa((0,yt+.02,zA),(.09,.05,.12),.004,col('#5a6063'),LUCIDO)
    def boma(ang):
        d=A([math.sin(ang),0.0,-math.cos(ang)]);a=A([0,2.42,zA-.10]);return a,a+d*3.75+A([0,-.06,0])
    with gruppo('chiuse'):
        a,b=boma(0);tubo([a,b],.058,al,LUCIDO,0,[9,6,4][LV]);t=np.linspace(0,1,[11,6,4][LV]);P=a+(b-a)*(t*.96+.01)[:,None];rr=lerp(.20,.115,t**.8)*(1+.05*np.sin(t*23));rr[-1]*=.6;P[:,1]+=.06+rr*.55
        with fr(s=(.72,1,1)):tubo(P,rr,U1,'tessuto',TELO,[12,8,5][LV],t=.9)
        tubo([[0,2.55,zA+.0],[0,3.1,zA+.0],[0,3.65,zA-.02]],[.20,.17,.09],U1,'tessuto',TELO,[10,7,4][LV])
        s0=A([0,1.43,zp-.10]);s1=A([0,yt-.3,zA+.08]);t=np.linspace(0,1,[24,10,5][LV]);P=s0+(s1-s0)*(.03+.93*t)[:,None];rr=np.interp(t,[0,.05,.3,.75,1],[.03,.085,.098,.066,.025])*(1+.045*np.sin(t*70));tubo(P,rr,col('#efece2'),'tessuto',0,[10,7,4][LV],t=.5);cavo(s0,s1,.005)
        if LV<2:giro_a(s0+[0,-.02,0],[(0,0),(.085,0),(.085,.015),(.05,.02),(.05,.07),(.085,.075),(.085,.09),(0,.09)],'#22272a',n=[14,7][LV],rx=-.30)
        if LV==0:
            # filo colorato della protezione anti sole
            i=np.linspace(.05,.9,60);c=s0+(s1-s0)*(.03+.93*i)[:,None];q=i*2*pi*11;r_=np.interp(i,t,rr)+.004;tubo(c+np.stack([np.cos(q)*r_,0*q,np.sin(q)*r_],1),.013,U1,'tessuto',TELO,4,0)
        cavo_n([b+[0,-.05,.7],[0,1.62,-2.35]],.007,'#e3ddc9',4);cavo_n([b+[0,-.05,.75],[.05,1.62,-2.30]],.007,'#e3ddc9',4);cavo([0,yt-.1,zA-.09],b+[0,.05,.05],.004)
    with gruppo('vele'):
        g=.30;a,b=boma(g);tubo([a,b],.058,al,LUCIDO,0,[9,6,4][LV]);vela_gonfia(a+[0,.10,-.02],[0,yt-.35,zA-.10],b+[0,.10,.10],.085,1,stecche=4)
        s0=A([0,1.55,zp-.10]);s1=A([0,yt-.45,zA+.12]);vela_gonfia(s0,s1,[1.05,1.72,-.15],.12,1);cavo_n([b+[0,-.05,.7],[.25,1.62,-2.35]],.007,'#e3ddc9',4);cavo_n([[1.05,1.72,-.15],[1.18,1.16,-1.75]],.007,'#d0563c',4)
    # pulpiti, candelieri, winch, ruota
    yr=lambda z:float(sc.orlo(np.float64(sc.tz(z,1.))));xr=lambda z:float(sc.P(float(sc.tz(z,1.)),1.)[0])-.07;h=.62;r=.0135;nn=[7,4,3][LV]
    for y in(1.,.52) if LV==0 else (1.,):
        P=[[-xr(3.55),yr(3.55)+h*y,3.55],[-xr(4.3),yr(4.3)+h*y,4.3],[-.13,yr(4.8)+h*y+.02,4.98],[.13,yr(4.8)+h*y+.02,4.98],[xr(4.3),yr(4.3)+h*y,4.3],[xr(3.55),yr(3.55)+h*y,3.55]];tubo(liscia_c(P,[16,8,5][LV]),r,col(INOX),LUCIDO,0,nn)
        P=[[-xr(-3.5),yr(-3.5)+h*y,-3.5],[-xr(-4.3)+.02,yr(-4.3)+h*y,-4.3],[-.45,yr(-4.3)+h*y,-4.42]];[tubo(liscia_c(A(P)*[e,1,1],[8,4,3][LV]),r,col(INOX),LUCIDO,0,nn) for e in(-1,1)]
    for e in(-1,1):
        for z in(3.55,4.3):tubo([[e*xr(z),yr(z),z],[e*xr(z),yr(z)+h,z]],r,col(INOX),LUCIDO,0,nn,0)
        for x,z in((xr(-3.5),-3.5),(xr(-4.3)-.02,-4.3),(.45,-4.40)):tubo([[e*x,yr(z)-.02,z],[e*x,yr(z)+h,z]],r,col(INOX),LUCIDO,0,nn,0)
    draglie(sc,(-2.2,-.7,.9,2.35),h,capi=(lambda e:[e*xr(-3.5),yr(-3.5),-3.5],lambda e:[e*xr(3.55),yr(3.55),3.55]))
    zr=-3.62;giro_a((0,yf,zr+.10),[(.13,0),(.10,.05),(.065,.35),(.075,.62),(.12,.70),(.12,.78),(0,.80)],'#eceae2',n=[12,7,4][LV]);ruota_t((0,1.18,zr-.06),.43)
    if LV<2:
        for e in(-1,1):verricello_v((e*.93,Y0(-2.6,.93)+.17,-2.55));verricello_v((e*.42,float(np.interp(-1.05,Z,Q[:,k//2,1]))-.03,-1.12),.85)
        for e in(-1,1):galloccia((e*.42,Y(4.35,.42),4.35),e*.25,.22);galloccia((e*1.08,Y0(-4.2,1.08),-4.18),0,.22)
        tubo([[-.1,Y(4.7)+.05,5.12],[.1,Y(4.7)+.05,5.12]],.035,col(INOX),LUCIDO,0,7);tubo([[0,Y(4.5)+.06,4.35],[0,Y(4.7)+.10,5.1]],.018,col('#8f9698'),LUCIDO,0,6);tubo([[.0,Y(4.7)+.09,5.08],[0,Y(4.7)-.10,5.20],[0,Y(4.7)-.16,5.08]],[.02,.035,.012],col('#8f9698'),LUCIDO,0,6)
        for e in(-1,1):
            P=A([[e*(xr(z)-.30),Y(z,xr(z)-.3)+.02,z] for z in(-1.2,0,1.2)]);tubo(P,.012,col('#8a9093'),LUCIDO,0,4)
    if LV==0:
        with fr(0,1.45,-4.47,rx=.05):targa((0,0,0),'GENOVA',.09,'#23405e',pi) if 0 else None
    with gruppo('cose'):
        for e,z,cc in((-1,-1.9,TELO),(-1,.2,TELO),(-1,2.0,TELO),(1,-1.9,TELO),(1,.2,TELO),(1,2.0,TELO)):
            t=float(sc.tz(z,1.));p=sc.P(t,.8);n_=sc.N(t,.8);q=p+n_*.13;q[1]=yr(z)-.05;parabordo(q*[e,1,1],.62,.115,'#23405e',[(sc.P(t,1.)+[.035,.05,0])*[e,1,1],[e*xr(z),yr(z)+.32,z]],'#1b2a3c')
        duglia((-.62,yb,-1.9),.15,.012,'#d9d4c2');salvagente((-xr(-3.9)-.02,yr(-3.9)+.33,-3.9),.27,.05,pi/2)
        # bandiera
        tubo([[.55,yr(-4.3)+.55,-4.42],[.55,yr(-4.3)+1.35,-4.62]],.010,col('#c9b27c'),'assi',0,4)
        for i,cc in enumerate(('#1f7a45','#f2f0ea','#b8262a')):
            j=np.linspace(i/3,(i+1)/3,3);Q_=A([[[.55+.03*math.sin(u*7),yr(-4.3)+1.33-.30*w-.10*u-.02*math.sin(u*5),-4.62-.46*u] for u in j] for w in(0,.5,1)]);pelle(Q_,col(cc),'tessuto',0,verso=('+',(1,0,0)))
    with gruppo('capote'):
        n1=[8,5,3][LV];Q_=[]
        for u in np.linspace(0,1,n1+1):
            z=lerp(-1.62,-.55,u);h_=.62*math.cos(u*pi/2*.93)**.55;w=lerp(.86,.80,u);Q_.append([[w*math.copysign(abs(math.cos(a))**.55,math.cos(a)),Y(z if z>-1.45 else -1.45,.8)+(.36 if u>.2 else .30)*0+.02+max(h_,.02)*abs(math.sin(a))**.5+.30*abs(math.sin(a))**.3,z] for a in np.linspace(0,pi,[12,8,5][LV]+1)])
        pelle(Q_,U1,'tessuto',TELO,verso=A([0,1.2,-1.2]))
        if LV==0:tubo(A(Q_[0])*[1.0,1.0,1.]+[0,-.0,0],.013,col(INOX),LUCIDO,0,5,0)
    INFO[TIPO]=dict(**attacchi(sc,.05,1.18,-4.3),L=9.8,B=3.2,fondo=yf,gall=[[.42,round(Y(4.35,.42)+.05,3),4.35],[1.08,round(Y0(-4.2,1.08)+.05,3),-4.18]],panche=[[-2.6,yb]],lato=[.58,yb,-2.9],barra=[0,1.18,zr-.06],albero=[0,yt+.1,zA],su=1.5);nomi_su(sc,3.95,.42,.17,1)
def latina():
    """barca a vela latina di legno, 7,4 m: albero corto e lunga antenna"""
    nt=[36,17,8][LV];sc=Scafo(7.4,2.55,SEZG,sp=.03,**linee(7.4,(3.15,3.62),(3.0,3.42),1.6,2.6,.72,.46,.28,.46,.30,.24,s0=1.8,s1=3.0))
    sc.fondo=.02;guscio(sc,nt,.055,.10,.17,nv=((5,1,6,2),(2,1,2,1),(1,0,1,1)));sc.fascia(.45,1.,[7,3,1][LV],nt,DENTRO,LISCIO,dentro=1)
    sc.bordo([(-.05,-.016),(.032,-.016),(.040,.004),(.030,.026),(-.045,.026)] if LV==0 else [(-.05,-.012),(.036,-.012),(.036,.024),(-.05,.024)],nt,0,'assi',col(LEGNO),t=.5)
    if LV<2:sc.bordo([(0,-.026),(.028,-.018),(.036,0),(.028,.018),(0,.026)] if LV==0 else [(0,-.02),(.034,0),(0,.02)],nt,0,LISCIO,col(LEGNO,.8),v=lambda t:sc.vy(t,sc.orlo(t)-.17))
    P=sc.ruota(1,.085,.040,.75,FINI,LUCIDO,alto=.34,avanti=.05,v0=.02);sc.ruota(0,.080,.036,.85,FINI,LUCIDO,alto=.12,avanti=-.01,v0=.02);pernaccia(sc,P,0,.046)
    ordinate(sc,np.arange(-2.2,1.0,.38),.02);paiolo(sc,.04,-2.2,1.2,8);z0=.95;cv='#b98a52'
    Yp=lambda z,x=0:ponte(sc,z,x,z0,.05,.06);coperta_punta(sc,z0,1,.05,c=cv,bagl=.06);coperta_punta(sc,-2.35,0,.06,c=cv,bagl=.04)
    banco(sc,-2.1,.46,.40);banco(sc,-.75,.46,.28);banco(sc,.55,.46,.28)
    if LV<2:
        esa([[x*.32,y,z] for x in(-1,1) for y in(Yp(1.5)-.04,Yp(1.5)+.13) for z in(1.75,2.35)],.02,col('#8a5a2e'),'assi',t=.8);galloccia((0,Yp(2.75),2.75),0,.2,'#8a8f91')
        for e in(-1,1):galloccia((e*.95,.80,-1.6),0,.2,'#6b4a2a')
    ba=timone_poppa(sc,.22,.50,FINI,1.1,LUCIDO)
    # asta di fiocco
    pz=sc.P(1.,1.);tubo([[.09,Yp(2.6)+.10,2.45],[.09,pz[1]+.16,pz[2]+.1],[.09,pz[1]+.42,pz[2]+1.35]],[.045,.045,.028],col(CHIARO),'assi',0,[8,6,4][LV],t=.5);cavo([.09,pz[1]+.40,pz[2]+1.3],[0,.16,pz[2]-.18],.006,'#6d6a5c')
    # albero corto inclinato a prua e antenna
    zA=.78;yt=4.75;at=A([0,yt,zA+.42]);tubo([[0,.1,zA],at],[.075,.052],col(CHIARO),'assi',0,[9,6,4][LV],t=.5)
    if LV<2:cassa(at+[0,-.06,0],(.10,.18,.10),.01,col('#6b4a2a'),'assi')
    for e in(-1,1):
        for z in(-.15,-.62):t=float(sc.tz(z,1.));p=sc.P(t,1.);cavo_n([[e*(p[0]-.02),p[1]+.02,z],[e*.03,yt-.10,zA+.40]],.006,'#8b8471',4)
        if LV==0:
            for z in(-.15,-.62):t=float(sc.tz(z,1.));p=sc.P(t,1.);a=A([e*(p[0]-.02),p[1]+.05,z]);d=nz(A([e*.03,yt-.1,zA+.4])-a);[sfera(a+d*q,.034,col('#4a3420'),LISCIO,0,7,5,(1,1.2,1)) for q in(.05,.30)]
    a0,a1=A([.10,1.42,3.55]),A([.10,6.25,-3.05]);t=np.linspace(0,1,[14,8,5][LV]);an=a0+(a1-a0)*t[:,None];an[:,1]+=-.10*np.sin(t*pi);an+=0
    def antenna():tubo(an,np.interp(t,[0,.4,1],[.040,.060,.028]),col(CHIARO,.9),'assi',0,[8,6,4][LV],t=.5)
    with gruppo('chiuse'):
        antenna();u=np.linspace(.02,.97,[46,14,6][LV]);q=np.stack([np.interp(u,t,an[:,j]) for j in range(3)],1);r=np.interp(u,[0,.15,.6,1],[.045,.095,.105,.03])*(1+.16*np.abs(np.sin(u*pi*13)));q[:,1]-=r*.9;tubo(q,r,col('#e6dcc2'),'tessuto',0,[10,6,4][LV],t=.6)
        if LV==0:
            for i in range(13):k=(i+1)/14;c=A([np.interp(k,t,an[:,j]) for j in range(3)]);d=nz(a1-a0);r_=.085*(1 if .1<k<.85 else .8);e1=nz(np.cross(d,[1.,0,0]));tubo([c+[0,-.045,0]+(A([1.,0,0])*math.cos(w)*r_+e1*math.sin(w)*r_*1.35) for w in np.linspace(0,2*pi,10)],.007,col('#9c8a5e'),'tessuto',0,4,0)
        cavo_n([a1+[0,-.05,.1],[.25,1.0,-2.6]],.007,'#c9b68c',4);cavo_n([a0+[0,.05,-.1],[.2,Yp(2.3),2.3]],.007,'#c9b68c',4)
    with gruppo('vele'):antenna();vela_gonfia(an[0]+[0,-.05,0],an[-1]+[0,-.03,0],[.75,1.15,-2.45],.10,1,'#ecdfc0');cavo_n([[.75,1.15,-2.45],[.55,.85,-2.75]],.008,'#c9b68c',4)
    with gruppo('cose'):
        duglia((-.38,Yp(1.35,.38),1.35),.17,.013,'#cbb78c');duglia((.42,.48,-2.1),.13,.011);secchio((.5,.04,-.2),'#8a6236')
        for e in(-1,1):remo((e*.42,.52,-1.9),(e*.50,.52,.9),pala=.6)
        for e,z in((-1,-1.2),(1,-1.2),(-1,.4),(1,.4)):t=float(sc.tz(z,1.));p=sc.P(t,1.);n=sc.N(t,1.);tubo([(p+n*.13+[0,-.12,0])*[e,1,1],(p+n*.13+[0,-.18,0])*[e,1,1],(p+n*.13+[0,-.52,0])*[e,1,1],(p+n*.13+[0,-.58,0])*[e,1,1]],[.03,.085,.085,.03],col('#8a7a5a'),'tessuto',0,[9,6,4][LV],t=.3);corda([(p+n*.13+[0,-.12,0])*[e,1,1],(p+[0,.03,0])*[e,1,1],(p+[-.08,-.05,0])*[e,1,1]],.008)
    INFO[TIPO]=dict(**attacchi(sc),L=7.4,B=2.55,fondo=.04,orlo=orlo_meta(sc),gall=[[0,round(Yp(2.75)+.05,3),2.75],[.95,.86,-1.6]],panche=[[-2.1,.48],[-.75,.48]],barra=[round(float(q),3) for q in ba],albero=[0,yt+.1,zA+.42],su=2.5);nomi_su(sc,2.8,.375,.15,1)
def murata_interna(sc,nt,y0,nv,z0=-.99,z1=.985,s=DENTRO):sc.fascia(lambda t:sc.vy(t,y0(t)),1.,nv,nt,s,LUCIDO,dentro=1,ta=z0,tb=z1)
def gomma(p,R=.27,r=.085,ry=0,cima=None):
    """copertone appeso come parabordo"""
    p=A(p,float);n=[16,9,6][LV];k=[8,5,4][LV]
    with fr(*p,ry=ry):
        with fr(rx=pi/2):giro([(R+r*math.cos(a)*.9,r*math.sin(a)*1.05) for a in np.linspace(0,2*pi,k+1)],col(GOMMA,1.6),LISCIO,0,n)
    if cima is not None:corda([p+[0,R*.8,0],*cima],.012,'#b7ab86')
def radar(p):
    giro_a(p,[(.06,-.12),(.06,0),(.06,0),(.24,.01),(.27,.05),(.27,.13),(.22,.18),(0,.19)] if LV==0 else [(.2,0),(.27,.05),(.25,.16),(0,.19)],'#eceae4',n=[16,8,5][LV])
def fanale(p,c,r=.035):sfera(p,r,A(c),LUCE,0,[7,5,3][LV],[5,3,2][LV],(1,1.2,1))
def lampara():
    """lampara da 10,6 m: timoneria a poppa, ponte di lavoro a prua, rastrelliera di lampade"""
    nt=[38,18,8][LV];L=10.6;sc=Scafo(L,3.5,SEZG,sp=.06,**linee(L,(4.55,5.30),(4.35,5.05),1.55,2.55,1.18,.80,.30,.62,.44,.36,s0=2.0,s1=4.4))
    yp=lambda t:.60+.26*np.maximum(t,0)**2.2+.05*np.maximum(-t,0)**2;sc.fondo=.6;guscio(sc,nt,.08,.16,.30,nv=((5,1,7,2),(2,1,3,1),(1,0,1,1)));murata_interna(sc,nt,yp,[5,2,1][LV])
    sc.bordo([(-.11,-.02),(.045,-.02),(.055,.006),(.042,.036),(-.10,.036)] if LV==0 else [(-.11,-.02),(.05,-.02),(.05,.034),(-.11,.034)],nt,0,'assi',col('#8f6236'),t=.6)
    for d,w in((.30,.05),(.62,.045)) if LV<2 else ():sc.bordo([(0,-w*.8),(w,-w*.45),(w*1.15,0),(w,w*.45),(0,w*.8)] if LV==0 else [(0,-w*.8),(w,0),(0,w*.8)],nt,0,LISCIO,col('#6d4726'),v=lambda t:sc.vy(t,sc.orlo(t)-d))
    P=sc.ruota(1,.13,.06,.8,FINI,LUCIDO,alto=.30,avanti=.05,v0=.02);sc.ruota(0,.12,.05,.85,FINI,LUCIDO,alto=.0,v0=.02)
    Z=np.linspace(-4.75,4.85,[24,12,6][LV]+1);t=np.clip(sc.tz(Z,.75),-.985,.985);Y=np.asarray(yp(t));W=A([float(sc.largo(z,y+.01)) for z,y in zip(Z,Y)]);k=[8,4,2][LV];u=np.linspace(-1,1,k+1);Q=np.stack([W[:,None]*u,Y[:,None]+.04*(1-u**2),np.repeat(Z[:,None],k+1,1)],-1);pelle(Q,col('#a58a62'),'assi',0,np.stack([Q[...,0]/.8,Q[...,2]/.8],-1),verso=('+',(0,1,0)));yd=lambda z:float(np.interp(z,Z,Y))+.04
    if LV==0:
        for z in np.arange(-4.0,4.3,.62): # scalmotti
            t_=float(sc.tz(z,.95));q=sc.D(np.full(3,t_),A([float(sc.vy(np.float64(t_),yd(z)-.03)),.85,.985]));n_=sc.N(np.full(3,t_),A([.6,.8,.95]))
            for e in(-1,1):tubo((q-n_*.03)*[e,1,1],.040,U1*.94,LUCIDO,DENTRO,4,0)
    # timoneria
    za,zb=-3.15,-1.05;w=.98;y0=yd(-2)-.04;y1=y0+2.12;C,pan=cabina([(w,za),(w,zb+.12),(w*.62,zb+.42),(-w*.62,zb+.42),(-w,zb+.12),(-w,za)],y0,y1,DENTRO,.05,r=.16)
    # fascia colorata in basso
    cabina([(w+.006,za-.006),(w+.006,zb+.12),(w*.62,zb+.426),(-w*.62,zb+.426),(-w-.006,zb+.12),(-w-.006,za-.006)],y0,y0+.42,FINI,.01,r=.16)
    for i,(ce,no,Lp) in enumerate(pan):
        q=lambda h,s=0.:piano_m(ce+[0,h,0]-no*[1,0,1]*(.05*h/2.12)+nz(np.cross([0,1.,0],no))*s,no,off=.004)
        if abs(no[0])<.3 and no[2]>0:finestra(q(1.52),Lp-.30,.62,.07,U1,DENTRO,.55,mt=1)
        elif no[2]>.3:finestra(q(1.52),Lp-.10,.62,.07,U1,DENTRO,.55)
        elif abs(no[0])>.8:finestra(q(1.50,-no[0]*.50),.66,.58,.07,U1,DENTRO,.55);por=q(1.0,no[0]*.42);
        else:finestra(q(1.55,.42),.56,.52,.07,U1,DENTRO,.55);finestra(q(1.55,-.42),.0001,.0001) if 0 else None
        if abs(no[0])>.8 and LV<2:
            with fr(M=por):
                O=tondo(-.33,.33,-.95,.86,.07,2);lastra(O,.03,col('#8a5a2e'),'assi',0,facce='a',t=.8)
                with fr(0,.45,.018):lastra(tondo(-.20,.20,-.24,.26,.05,2),0,U1*.02,OBLO,x=.55,facce='a')
                if LV==0:cassa((-.24*no[0],-.02,.035),(.03,.10,.03),.004,col('#c9b27c'),LUCIDO);tubo([[.36*no[0],-.1,.02],[.36*no[0],-.1,.07],[.36*no[0],.5,.07],[.36*no[0],.5,.02]],.013,col(INOX),LUCIDO,0,6)
        elif no[2]<-.8 and LV<2:
            with fr(M=q(.55,-.42)):
                salvagente((0,.98,.05),.26,.055)
    T=tetto(C,y1,.17,.075,FINI,.07,scala=None)
    # albero sul tetto, radar, fanali, antenne
    yt=y1+.13;tubo([[0,yt-.05,-2.35],[0,yt+2.5,-2.42]],[.055,.035],U1,LUCIDO,FINI,[9,6,4][LV]);tubo([[-.55,yt+1.35,-2.39],[.55,yt+1.35,-2.39]],.024,U1,LUCIDO,FINI,[7,4,3][LV]);radar((0,yt+.02,-1.62))
    fanale((0,yt+2.56,-2.42),[1.,.96,.86]);fanale((1.06,y1-.12,-1.2),[.05,.9,.25]);fanale((-1.06,y1-.12,-1.2),[1.,.08,.05])
    if LV<2:
        for x,h in((-.7,1.9),(.72,1.5)):tubo([[x,yt-.04,-2.85],[x,yt+h,-3.0]],[.012,.004],col('#f2f2ee'),LUCIDO,0,4)
        for x in(-.45,.45):tubo([[x,yt+.02,-1.12],[x,yt+.10,-1.12]],.02,col(INOX),LUCIDO,0,5);sfera((x,yt+.17,-1.10),.085,col('#d9dcdc'),LUCIDO,0,9,6,(1,1,.8))
        for e in(-1,1):cavo([0,yt+2.4,-2.42],[e*1.55,float(sc.orlo(sc.tz(-3.6,1.)))+.03,-3.6],.006,'#8d9294')
        cavo([0,yt+2.4,-2.42],[0,float(P[-1][1])-.03,float(P[-1][2])-.03],.006,'#8d9294')
    # rastrelliera delle lampade: due montanti a prua della timoneria con bracci sui due bordi
    luci=[]
    for z,yy in((-.38,2.95),):
        for e in(-1,1):tubo([[e*1.35,yd(z)-.02,z],[e*1.35,yy,z]],.038,U1,LUCIDO,FINI,[8,5,4][LV])
        tubo([[-1.95,yy,z],[1.95,yy,z]],.036,U1,LUCIDO,FINI,[8,5,4][LV])
        for x in(-1.75,-1.05,-.35,.35,1.05,1.75):
            tubo([[x,yy,z],[x,yy-.16,z]],.012,col('#3a3f42'),LISCIO,0,[5,4,3][LV]);riflettore((x,yy-.34,z),(0,-1,0.),.19);luci.append([x,yy-.36,z])
        if LV==0:
            for e in(-1,1):tubo([[e*1.35,yy-.5,z],[e*.95,yy,z]],.02,U1,LUCIDO,FINI,5,0)
            corda([[1.35,yy+.03,z],[1.2,yy+.05,z-.35],[1.0,y1+.12,-.95]],.012,'#2a2c2d',8)
    for e in(-1,1): # fari sui bracci di prua, bassi sull'acqua
        z=3.05;t_=float(sc.tz(z,1.));p=sc.P(t_,1.)*[e,1,1];tubo([p+[-e*.06,0,0],p+[-e*.02,1.05,0],p+[e*.30,1.30,0],p+[e*.62,1.28,0]],.026,U1,LUCIDO,FINI,[7,5,3][LV]);riflettore(p+[e*.62,1.06,0],(0,-1,0),.21);luci.append((p+[e*.62,1.02,0]).tolist())
    # verricello, boccaporto, bitte
    zc=.55
    if LV<2:
        for e in(-1,1):esa([[e*.42+x*.05,y,zc+z] for x in(-1,1) for y in(yd(zc)-.02,yd(zc)+.62) for z in(-.20,.20)],.012,col('#4f6f86'),LUCIDO)
        tubo([[-.72,yd(zc)+.46,zc],[.72,yd(zc)+.46,zc]],.032,col(INOX),LUCIDO,0,7)
        with fr(0,yd(zc)+.46,zc,rz=pi/2):giro([(.10,-.36),(.20,-.36),(.20,-.33),(.10,-.32),(.10,.32),(.20,.33),(.20,.36),(.10,.36)] if LV==0 else [(.2,-.36),(.11,-.3),(.11,.3),(.2,.36)],col('#5d6466'),LUCIDO,0,[16,8][LV]);giro([(.06,.50),(.12,.50),(.085,.62),(.12,.74),(.06,.74)],col('#6d7476'),LUCIDO,0,[12,6][LV]);giro([(.06,-.50),(.12,-.50),(.085,-.62),(.12,-.74),(.06,-.74)],col('#6d7476'),LUCIDO,0,[12,6][LV])
        if LV==0:giro_a((0,yd(zc)+.46,zc),[(.105+.012*abs(math.sin(i*1.05)),-.31+i*.031) for i in range(21)],'#a89a72','tessuto',n=14,rz=pi/2)
        bitta((0,yd(4.0),3.95),.42,.075,'#6b4a2a');tubo([[-.22,yd(4)+.30,3.95],[.22,yd(4)+.30,3.95]],.032,col('#6b4a2a'),LISCIO,0,6)
        for e in(-1,1):bitta((e*.72,yd(-3.75),-3.72),.62,.055,'#3a3f42')
    with gruppo('cose'):
        for e in(-1,1):
            for z in(-2.6,.2,2.6):t_=float(sc.tz(z,1.));p=sc.P(t_,1.);n_=sc.N(t_,.8);gomma((p+n_*.15+[0,-.62,0])*[e,1,1],.24,.075,e*(pi/2-math.atan2(n_[2],n_[0])),[(p+[.03,.03,0])*[e,1,1],(p+[-.12,-.02,0])*[e,1,1]])
        for i in range(3):cassetta((.52,yd(-.3)+.0+i*.145,-.32),['#e9e7e0','#3f6fa8','#e9e7e0'][i],.05*i,i==2)
        for i in range(2):cassetta((-.55,yd(-.3)+i*.145,-.35),['#d9d9d2','#e9e7e0'][i],-.08,i==1)
        duglia((-.62,yd(3.3),3.35),.24,.018,'#cbb78c');duglia((.65,yd(-4.1),-3.9),.22,.016,'#d9d4c2');secchio((.75,yd(3.2),3.15),'#2b5fa8')
        for i,(x,z) in enumerate(((-.55,-3.80),(-.36,-4.05))):boa_segnale((x,1.10,z),['#d8412a','#e8b52a'][i],'#1b1b1b',1.6,-.10+i*.05)
    with gruppo('rete'):rete_mucchio((-.05,yd(2.1),2.15),.95,.62,.82,11,csug='#c9a24a')
    with gruppo('invaso'):invasatura(sc,(-2.6,0,2.6),-.62-.02,2.0,alti=((-2.9,.45),(0.,.40),(2.9,.50))) if 0 else [invasatura(sc,(),-1.17,2.,alti=((-2.9,.45),(0.,.40),(2.9,.50))),[cassa((0,-.60+.10*abs(z/2.6)*.4,z),(.5,.10,.30),.01,col('#7a5a3a'),'assi') for z in(-2.6,0,2.6)]]
    INFO[TIPO]=dict(**attacchi(sc),L=L,B=3.5,fondo=round(yd(1.),3),gall=[[0,round(yd(4)+.34,3),3.95],[.72,round(yd(-3.7)+.52,3),-3.72]],bordo=[[round(float(sc.P(float(sc.tz(z,1.)),1.)[0]),3),round(float(sc.orlo(np.float64(sc.tz(z,1.))))+.036,3),z] for z in(1.2,1.9,2.6)],barra=[0,1.75,-1.35],luci=luci,albero=[0,yt+2.6,-2.42]);nomi_su(sc,4.25,.575,.19,1)
def pesca():
    """peschereccio da 13 m: timoneria a prua, coperta libera, salpareti e arcone a poppa"""
    nt=[38,18,8][LV];L=13.;sez=[(0,0),(.20,.03),(.55,.11),(.82,.25),(.94,.44),(.98,.68),(1.,1.)]
    sc=Scafo(L,4.2,sez,sp=.07,orlo=lambda t:1.35+1.05*np.maximum(t-.05,0)**1.9,chiglia=lambda t:-.80+.62*np.maximum(t,0)**3+.40*np.maximum(-t,0)**2.6,pp=lambda v:5.45+1.05*np.asarray(v)**1.1,ps=lambda v:-6.3-.12*np.asarray(v),forma=lambda t,v:np.where(t>.0,1-np.maximum(t,0)**(1.75+1.05*v),1-(.10+.25*(1-v))*np.maximum(-t,0)**2.6))
    yp=lambda t:.72+.0*t+.55*ss(.38,.40,t)+.35*np.maximum(t-.4,0);sc.fondo=.7;guscio(sc,nt,.10,.20,.34,nv=((5,1,7,2),(2,1,3,1),(1,0,1,1)));specchio(sc,.07,SCAFO,dentro=DENTRO);murata_interna(sc,nt,lambda t:np.full_like(t,.72),[5,2,1][LV],-1.)
    sc.bordo([(-.12,-.02),(.05,-.02),(.06,.01),(.045,.045),(-.11,.045)] if LV==0 else [(-.12,-.02),(.055,-.02),(.055,.04),(-.12,.04)],nt,FINI,LUCIDO)
    if LV<2:
        for d,w in((.36,.06),(.80,.055)):sc.bordo([(0,-w*.9),(w,-w*.5),(w*1.1,0),(w,w*.5),(0,w*.9)] if LV==0 else [(0,-w*.8),(w,0),(0,w*.8)],nt,0,LISCIO,col('#2a2d2f'),v=lambda t:sc.vy(t,sc.orlo(t)-d))
    pz=sc.P(1.,1.);sc.ruota(1,.12,.05,.8,FINI,LUCIDO,alto=.0,v0=.02)
    def ponte_(z0,z1,yy,n):
        Z=np.linspace(z0,z1,n+1);W=A([float(sc.largo(z,yy+.01)) for z in Z]);k=[6,3,2][LV];u=np.linspace(-1,1,k+1);Q=np.stack([W[:,None]*u,yy+.05*(1-u**2)+0*W[:,None],np.repeat(Z[:,None],k+1,1)],-1);pelle(Q,col('#7f8a84'),LISCIO,0,np.stack([Q[...,0]/.8,Q[...,2]/.8],-1),verso=('+',(0,1,0)));return W
    ponte_(-6.32,2.4,.72,[14,7,3][LV]);y2=1.55;W2=ponte_(2.1,6.1,y2,[9,5,3][LV])
    ys=np.linspace(.72,y2+.05,4);W=[float(sc.largo(2.1,q))-.0 for q in ys]
    with fr(0,0,2.1):lastra([(a,b) for a,b in zip(W,ys)]+[(-a,b) for a,b in list(zip(W,ys))[::-1]],.04,U1*.95,LUCIDO,DENTRO)
    # timoneria su due livelli
    w=1.32;za,zb=.55,2.9;y0=.72;y1=y0+2.05;C0,p0=cabina([(w,za),(w,zb),(w*.7,zb+.45),(-w*.7,zb+.45),(-w,zb),(-w,za)],y0,y1,DENTRO,.02,r=.2);O=tetto(C0,y1-.02,.10,.06,DENTRO,.03)
    w=1.16;zc,zd=.85,2.65;y3=y1+.05;y4=y3+1.62;C1,p1=cabina([(w,zc),(w,zd),(w*.62,zd+.50),(-w*.62,zd+.50),(-w,zd),(-w,zc)],y3,y4,DENTRO,-.10,r=.16);tetto(C1,y4,.22,.08,FINI,.07);cabina([(w+.008,zc-.008),(w+.008,zd),(w*.62,zd+.508),(-w*.62,zd+.508),(-w-.008,zd),(-w-.008,zc-.008)],y3,y3+.30,FINI,-.02,r=.16)
    for ce,no,Lp in p1:
        q=lambda h,s=0.:piano_m(ce+[0,h,0]+no*[1,0,1]*(.10*h/1.62)+nz(np.cross([0,1.,0],no))*s,no,off=.004)
        if no[2]>.9:finestra(q(1.02,-.36),.62,.66,.08,U1,DENTRO,.6);finestra(q(1.02,.36),.62,.66,.08,U1,DENTRO,.6)
        elif no[2]>.2:finestra(q(1.02),Lp-.14,.66,.08,U1,DENTRO,.6)
        elif abs(no[0])>.8:finestra(q(1.02,-no[0]*.42),.70,.62,.08,U1,DENTRO,.6);finestra(q(1.02,no[0]*.42),.62,.62,.08,U1,DENTRO,.6)
        else:finestra(q(.98,0),.9,.56,.08,U1,DENTRO,.6)
    for ce,no,Lp in p0:
        q=lambda h,s=0.:piano_m(ce+[0,h,0]-no*[1,0,1]*(.02*h/2.05)+nz(np.cross([0,1.,0],no))*s,no,off=.004)
        if abs(no[0])>.8 and LV<2:
            for s in(-.55,.25,.85):c_=q(1.42,s);oblo_tondo(c_[:3,3],.13,0 if 0 else (pi/2 if no[0]>0 else -pi/2),c='#d9dcdc',x=.5)
        elif no[2]<-.8 and LV<2:
            for s in(-.62,.62) if 0 else (.55,):
                with fr(M=q(.98,s)):
                    lastra(tondo(-.36,.36,-.92,.88,.08,3 if LV==0 else 1),.035,U1*.86,LUCIDO,DENTRO,facce='a')
                    with fr(0,.42,.02):lastra(tondo(-.18,.18,-.2,.2,.06,2),0,U1*.02,OBLO,x=.6,facce='a')
                    if LV==0:tubo([[.26,-.05,.02],[.26,-.05,.07],[.26,.18,.07],[.26,.18,.02]],.013,col(INOX),LUCIDO,0,6);[cassa((-.36,h,.02),(.05,.10,.05),.006,col('#8d9294'),LUCIDO) for h in(-.6,.6)]
            finestra(q(1.35,-.55),.6,.5,.07,U1,DENTRO,.6)
            if LV==0: # scaletta
                with fr(M=q(0,-1.12)):
                    for e in(-.17,.17):tubo([[e,.1,.14],[e,2.75,.14],[e,2.85,.02]],.016,col('#e9e9e4'),LUCIDO,0,6)
                    for i in range(8):tubo([[-.17,.30+i*.29,.14],[.17,.30+i*.29,.14]],.013,col('#e9e9e4'),LUCIDO,0,5,0)
    # albero, radar, antenne, fumaiolo
    yt=y4+.15;al=U1;tubo([[0,yt-.05,1.15],[0,yt+2.9,1.05]],[.07,.045],al,LUCIDO,FINI,[9,6,4][LV])
    for y,w_ in((1.2,.65),(2.0,.45)):tubo([[-w_,yt+y,1.1],[w_,yt+y,1.1]],.026,al,LUCIDO,FINI,[6,4,3][LV])
    cassa((0,yt+.72,1.42),(.10,.05,.55),.01,U1,LUCIDO,FINI);radar((0,yt+.78,1.55));fanale((0,yt+2.96,1.05),[1.,.96,.86]);fanale((0,yt+2.3,1.14),[.1,.9,.3]);fanale((1.27,y4-.2,2.2),[.05,.9,.25]);fanale((-1.27,y4-.2,2.2),[1.,.08,.05])
    if LV<2:
        for x,z,h in((-.9,1.1,2.4),(.9,1.1,2.),(-.6,1.0,1.4)):tubo([[x,yt-.05,z],[x*1.05,yt+h,z-.1]],[.013,.004],col('#f2f2ee'),LUCIDO,0,4)
        for e in(-1,1):cavo([0,yt+2.7,1.05],[e*1.95,1.40,-1.2],.007,'#8d9294')
        cavo([0,yt+2.7,1.05],[0,pz[1]+.6,pz[2]-.25],.007,'#8d9294')
        for x in(-.6,.0,.6):sfera((x,yt+.10,2.75),.09,col('#d9dcdc'),LUCIDO,0,9,6,(1,1,.8))
    tubo([[-.95,y1,.72],[-.95,y1+2.05,.66],[-.95,y1+2.2,.55]],[.085,.085,.08],col('#3a3f42'),LISCIO,0,[9,6,4][LV])
    # arcone di poppa con bozzelli, salpareti, divergenti
    zg=-5.55;xg=1.55
    for e in(-1,1):tubo([[e*(xg+.18),.75,zg],[e*xg,3.35,zg],[e*(xg-.25),3.62,zg]],.075,U1,LUCIDO,FINI,[9,6,4][LV]);tubo([[e*xg,3.2,zg],[e*xg,.85,zg+1.9]],.04,U1,LUCIDO,FINI,[7,4,3][LV])
    tubo([[-xg+.24,3.62,zg],[xg-.24,3.62,zg]],.075,U1,LUCIDO,FINI,[9,6,4][LV]);tubo([[-xg,2.3,zg],[xg,2.3,zg]],.035,U1,LUCIDO,FINI,[7,4,3][LV])
    if LV<2:
        for x in(-.9,.9):
            cavo([x,3.56,zg],[x,3.32,zg],.012,'#5a6063',4)
            with fr(x,3.18,zg,rz=pi/2):giro([(.03,-.05),(.13,-.05),(.10,0),(.13,.05),(.03,.05)],col('#5a6063'),LUCIDO,0,[14,7][LV])
        for e in(-1,1): # divergenti
            with fr(e*1.88,1.35,zg-.15,ry=pi/2,rz=.0):lastra(tondo(-.62,.62,-.42,.42,.16,3),.05,col('#8a4a2e'),'assi',0,t=.8);lastra(tondo(-.64,.64,-.46,-.36,.05,1),.075,col('#5a5f60'),LUCIDO)
    zt=-3.9 # tamburo
    for e in(-1,1):
        esa([[e*.98+x*.06,y,zt+z*(1.0 if y<1 else .3)] for x in(-1,1) for y in(.75,1.42) for z in(-.42,.42)],.012,col('#4f6f86'),LUCIDO)
    with fr(0,1.42,zt,rz=pi/2):giro([(.12,-.90),(.58,-.90),(.60,-.88),(.58,-.86),(.14,-.85),(.14,.85),(.58,.86),(.60,.88),(.58,.90),(.12,.90)] if LV==0 else [(.1,-.9),(.6,-.88),(.14,-.84),(.14,.84),(.6,.88),(.1,.9)],col('#5d6466'),LUCIDO,0,[22,12,7][LV])
    n=[26,12,6][LV];kk=[18,9,5][LV];q=np.linspace(0,2*pi,n+1);Q=[]
    for i in range(kk+1):x=lerp(-.84,.84,i/kk);r=.44+.035*np.sin(i*2.1)+.03*np.sin(q*5+i*1.3)*(np.abs(np.sin(q))+.2);r[-1]=r[0];Q.append(np.stack([np.full(n+1,x),1.42+np.cos(q)*r,zt+np.sin(q)*r],1))
    pelle(Q,(U1*.8),'rete',RETE,uv=[[(a*2.6/6.28*1.3,i*.1) for a in q] for i in range(kk+1)],cu=1,verso=A([0,1.42,zt]))
    # ringhiera di prua e della plancia
    yr=lambda z:float(sc.orlo(np.float64(sc.tz(z,1.))));xr=lambda z:float(sc.P(float(sc.tz(z,1.)),1.)[0])-.06
    zz=[2.6,3.5,4.4,5.3]
    for y in(.55,.28) if LV==0 else (.55,):Pn=[[xr(z),yr(z)+y,z] for z in zz]+[[.22,yr(6.1)+y+.02,6.28]];Pn=Pn+[[-a,b,c_] for a,b,c_ in Pn[::-1]];tubo(liscia_c(Pn,[24,11,6][LV]),.018,col('#e9e9e4'),LUCIDO,0,[6,4,3][LV])
    for z in zz+[6.1]:
        for e in(-1,1):x=xr(z) if z<6 else .26;tubo([[e*x,yr(z),z],[e*x,yr(z)+.56,z]],.016,col('#e9e9e4'),LUCIDO,0,[6,4,3][LV],0)
    if LV<2:
        esa([[x*.42,y,4.3+z*.32] for x in(-1,1) for y in(y2,y2+.42) for z in(-1,1)],.03,col('#4f6f86'),LUCIDO);tubo([[-.55,y2+.30,4.3],[.55,y2+.30,4.3]],.10,col('#6d7476'),LUCIDO,0,[10,6][LV])
        for e in(-1,1):bitta((e*.75,y2+.04,5.05),.30,.06);bitta((e*1.62,.75,-5.95),.45,.06)
        for e in(-1,1):
            p=sc.P(float(sc.tz(5.35,.72)),.72);n_=sc.N(float(sc.tz(5.35,.72)),.72)
            with fr(*((p+n_*.03)*[e,1,1]),ry=e*math.atan2(n_[0],n_[2])):tubo([[0,.34,.05],[0,-.30,.06]],.035,col('#3a3f42'),LISCIO,0,6);tubo([[-.26,-.10,.06],[-.13,-.28,.08],[0,-.34,.08],[.13,-.28,.08],[.26,-.10,.06]],[.02,.04,.05,.04,.02],col('#3a3f42'),LISCIO,0,6)
    with gruppo('cose'):
        for e in(-1,1):
            for z in(-4.6,-1.6,1.2):t_=float(sc.tz(z,1.));p=sc.P(t_,1.);n_=sc.N(t_,.8);gomma((p+n_*.17+[0,-.72,0])*[e,1,1],.28,.09,e*(pi/2-math.atan2(n_[2],n_[0])),[(p+[.03,.03,0])*[e,1,1],(p+[-.12,-.02,0])*[e,1,1]])
        for i in range(4):cassetta((1.15,.76+i*.145,-.35),['#e9e7e0','#3f6fa8','#e9e7e0','#d9682a'][i],.04*i,i==3);cassetta((.66,.76+i*.145,-.30),['#3f6fa8','#e9e7e0','#e9e7e0','#e9e7e0'][i],-.05*i,0)
        esa([[-1.05+x*.42,y,-.55+z*.52] for x in(-1,1) for y in(.76,1.28) for z in(-1,1)],.03,col('#e9ebe8'),LUCIDO);esa([[-1.05+x*.44,y,-.55+z*.54] for x in(-1,1) for y in(1.28,1.35) for z in(-1,1)],.02,col('#d9dcda'),LUCIDO)
        duglia((1.25,.77,-2.2),.26,.02,'#4a7fb0');duglia((-1.3,.77,-1.9),.24,.018,'#cbb78c');salvagente((1.345,2.25,1.35),.28,.055,pi/2);salvagente((-1.345,2.25,1.35),.28,.055,pi/2)
        for i in range(3):sfera((-1.35+.22*i,.98-.02*i,-2.75-.18*(i%2)),.17,col('#e2622a'),LUCIDO,0,[12,8,5][LV],[8,5,3][LV])
    with gruppo('rete'):rete_mucchio((.05,.76,-2.15),.85,.55,.62,21)
    INFO[TIPO]=dict(**attacchi(sc,.05,1.75,-6.15),L=L,B=4.2,fondo=.76,gall=[[.75,round(y2+.28,3),5.05],[1.62,1.14,-5.95]],barra=[0,y3+1.,2.4],albero=[0,yt+3.,1.05]);nomi_su(sc,5.45,.715,.25,1,1.02)
def traghetto():
    """traghetto passeggeri da 32 m: due ponti, plancia, fumaiolo"""
    nt=[34,17,8][LV];L=32.;sez=[(0,0),(.35,.03),(.70,.10),(.88,.22),(.95,.42),(.98,.70),(1.,1.)]
    sc=Scafo(L,7.4,sez,sp=.12,orlo=lambda t:2.05+1.25*np.maximum(t-.30,0)**1.6,chiglia=lambda t:-1.3+.9*np.maximum(t-.2,0)**3+.7*np.maximum(-t-.2,0)**2.2,pp=lambda v:12.8+3.4*np.asarray(v)**1.05,ps=lambda v:-15.6-.2*np.asarray(v),forma=lambda t,v:np.where(t>.1,1-np.maximum((t-.1)/.9,0)**(1.8+1.1*v),1-(.05+.22*(1-v))*np.maximum(-t,0)**3))
    sc.fondo=1.6;guscio(sc,nt,.18,.42,.55,scafo=(SCAFO,LUCIDO),nv=((3,1,6,2),(2,1,3,1),(1,0,1,1)));specchio(sc,.1,SCAFO);murata_interna(sc,nt,lambda t:np.full_like(t,1.45),[2,1,1][LV],-1.)
    sc.bordo([(-.14,-.04),(.10,-.05),(.12,0),(.10,.06),(-.12,.06)],nt,FINI,LUCIDO)
    if LV<2:sc.bordo([(0,-.14),(.12,-.10),(.14,0),(.12,.10),(0,.14)] if LV==0 else [(0,-.12),(.13,0),(0,.12)],nt,0,LISCIO,col('#23282b'),v=lambda t:sc.vy(t,np.full_like(t,1.32)))
    def pl(z0,z1,yy,n,w=None,c='#7f9a8c'):
        Z=np.linspace(z0,z1,n+1);W=A([float(sc.largo(min(z,15.6),min(yy+.01,float(sc.orlo(np.float64(sc.tz(z,1.))))-.02))) for z in Z]) if w is None else np.full(n+1,w);Q=np.stack([np.stack([x*W,np.full(n+1,yy),Z],1) for x in(-1,0,1)],1);pelle(Q,col(c),LISCIO,0,verso=('+',(0,1,0)))
    pl(-15.7,15.4,1.45,[16,8,4][LV])
    # casa del ponte principale: fiancate che seguono lo scafo, finestre grandi
    fl=2;y0,y1=1.45,3.75;w=3.02;C,pn=cabina([(w,-11.6),(w,7.6),(w*.55,10.2),(-w*.55,10.2),(-w,7.6),(-w,-11.6)],y0,y1,DENTRO,.0,r=.5);cabina([(w+.012,-11.612),(w+.012,7.6),(w*.55,10.212),(-w*.55,10.212),(-w-.012,7.6),(-w-.012,-11.612)],2.28,2.44,FINI,0.,r=.5)
    def riga(x0,yy,za,zb,n,wv,hv,x=.8,sal=()):
        for e in(-1,1):
            for i in range(n):
                if i in sal:continue
                z=lerp(za,zb,(i+.5)/n);finestra(piano_m((e*x0,yy,z),(e,0,0),off=.008),wv,hv,.12,U1*.9,DENTRO,x,.03,.06)
    riga(w,3.0,-11.2,7.4,13 if LV<2 else 7,1.02 if LV<2 else 2.1,.88,sal=(3,) if LV<2 else ())
    for ce,no,Lp in pn:
        if no[2]>.9:[finestra(piano_m(ce+[s,1.55,0],no,off=.008),1.0,.86,.12,U1*.9,DENTRO,.8,.03,.06) for s in(-.75,.75)]
        elif .2<no[2]<=.9:[finestra(piano_m(ce+[0,1.55,0]+nz(np.cross([0,1.,0],no))*s,no,off=.008),1.0,.86,.12,U1*.9,DENTRO,.8,.03,.06) for s in(-.62,.62)]
    if LV<2:
        for e in(-1,1):
            with fr(M=piano_m((e*w,2.55,lerp(-11.2,7.4,3.5/13)),(e,0,0),off=.02)):lastra(tondo(-.52,.52,-1.05,1.0,.1,2),.05,U1,LUCIDO,FINI,facce='a');[lastra([(a+s,b+.35) for a,b in tondo(-.18,.18,-.3,.3,.06,2)],.055,U1*.02,OBLO,x=.8,facce='a') for s in(-.24,.24)]
    # ponte superiore aperto con ringhiera e panche, tendalino
    y2=y1;sp_=lambda:0
    lastra_o=[(3.45,-13.6),(3.45,7.2),(2.2,10.6),(-2.2,10.6),(-3.45,7.2),(-3.45,-13.6)]
    with fr(0,y2+.06,0,rx=pi/2):lastra([(x,z) for x,z in lastra_o],.12,U1,LUCIDO,DENTRO)
    pelle([[[x,y2+.125,z] for x in(-3.4,0,3.4)] for z in(-13.5,-3,7.1)],col('#7f9a8c'),LISCIO,verso=('+',(0,1,0)))
    for e in(-1,1): # puntelli della tettoia di poppa
        for z in(-13.2,-12.4):tubo([[e*3.3,1.5,z],[e*3.3,y2,z]],.05,U1,LUCIDO,DENTRO,[7,4,3][LV],0)
    y3=y2+.12
    def ringhiera(P,h=1.05,n=3,passo=1.4,chiusa=0):
        P=A(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];k=max(1,int(round(l[-1]/passo)))
        for y in np.linspace(h,h/n,n) if LV==0 else (h,h*.45) if LV==1 else (h,):cavo_n(P+[0,y,0],.022 if y==h else .012,'#eceae4',5 if LV==0 else 3)
        if LV<2:
            for s in np.linspace(0,l[-1],k+1):q=A([np.interp(s,l,P[:,j]) for j in range(3)]);tubo([q,q+[0,h,0]],.018,col('#eceae4'),LUCIDO,0,4 if LV==0 else 3,0)
    ringhiera([[3.35,y3,1.2],[3.35,y3,-13.5],[-3.35,y3,-13.5],[-3.35,y3,1.2]])
    for z in np.linspace(-11.2,-2.4,7 if LV<2 else 4): # panche doppie
        for e in(-1,1):
            esa([[e*1.55+x*1.05,y,z+q*.24] for x in(-1,1) for y in(y3+.40,y3+.46) for q in(-1,1)],.01,col('#3f7fa8'),LUCIDO);esa([[e*1.55+x*1.05,y,z-.26-(y-y3-.5)*.25+q*.02] for x in(-1,1) for y in(y3+.50,y3+.92) for q in(-1,1)],.008,col('#3f7fa8'),LUCIDO) if LV<2 else None
            if LV==0:[cassa((e*1.55+x,y3+.2,z),(.05,.40,.36),.005,col('#d9dcda'),LUCIDO) for x in(-.9,.9)]
    # tendalino sul ponte
    for e in(-1,1):
        for z in(-11.9,-8.4,-4.9,-1.4):tubo([[e*3.1,y3,z],[e*3.1,y3+2.25,z]],.032,U1,LUCIDO,DENTRO,[6,4,3][LV],0)
    Z=np.linspace(-12.3,-1.,[12,6,3][LV]+1);u=np.linspace(-1,1,[6,4,2][LV]+1);Q=A([[[x*3.25,y3+2.25+.26*(1-x*x)-.05*math.sin((z+12.3)/3.5*pi)**2*(1),z] for x in u] for z in Z]);pelle(Q,U1,'tessuto',TELO,np.stack([Q[...,0]/1.2,Q[...,2]/1.2],-1),verso=('+',(0,1,0)))
    for i,g in((0,-1),(-1,1)):pelle(np.stack([Q[:,i],Q[:,i]-[0,.22,0]]),U1*.9,'tessuto',TELO,verso=('+',(g,0,0)))
    # plancia
    wb=2.35;yb0,yb1=y3,y3+2.25;Cb,pb=cabina([(wb,1.6),(wb,5.6),(wb*.66,7.1),(-wb*.66,7.1),(-wb,5.6),(-wb,1.6)],yb0,yb1,DENTRO,-.16,r=.3);tetto(Cb,yb1,.35,.12,FINI,.10)
    for ce,no,Lp in pb:
        q=lambda h,s=0.:piano_m(ce+[0,h,0]+no*[1,0,1]*(.16*h/2.25)+nz(np.cross([0,1.,0],no))*s,no,off=.008)
        if no[2]>.9:[finestra(q(1.45,s),.88,.86,.1,U1,DENTRO,.35,.03,.05) for s in(-1.02,0,1.02)]
        elif no[2]>.2:[finestra(q(1.45,s),.70,.86,.1,U1,DENTRO,.35,.03,.05) for s in(-.42,.42)]
        elif abs(no[0])>.8:[finestra(q(1.45,s),.95,.80,.1,U1,DENTRO,.35,.03,.05) for s in(-1.25,-.05,1.15)]
        else:finestra(q(1.4,0),1.3,.8,.1,U1,DENTRO,.6,.03,.05)
    for e in(-1,1): # alette di plancia
        with fr(e*2.85,yb0+.06,5.0,rx=pi/2):lastra(tondo(-.6,.6,-.8,.8,.1,2),.10,U1,LUCIDO,DENTRO)
        esa([[e*3.40+x*.03,y,5.0+z*.8] for x in(-1,1) for y in(yb0+.1,yb0+1.05) for z in(-1,1)],.01,U1,LUCIDO,DENTRO);fanale((e*3.47,yb0+.85,5.2),[.05,.9,.25] if e>0 else [1.,.08,.05],.09)
    # fumaiolo, albero, radar, zattere, salvagenti
    yy=y3;sz=[(0,1.0,1.5),(1.6,.92,1.38),(2.6,.84,1.2)];k=[18,10,6][LV];q=np.linspace(0,2*pi,k+1);R=lambda h,a,b,z:np.stack([a*np.sign(np.cos(q))*np.abs(np.cos(q))**.6*.62,np.full(k+1,yy+h),z+b*np.sign(np.sin(q))*np.abs(np.sin(q))**.6*.62],1)
    f=lambda h:(np.interp(h,[0,3.2],[1.15,.98]),np.interp(h,[0,3.2],[1.7,1.45]),-.05-h*.10)
    for a,b,s in((0,1.5,DENTRO),(1.5,2.4,FINI),(2.4,3.2,SCAFO)):pelle([R(h,*f(h)) for h in(a,b)],U1,LUCIDO,s,cu=1,verso=A([0,yy+(a+b)/2,-.1]))
    o=R(3.2,*f(3.2));add(np.r_[o.mean(0)[None],o[:-1]],[0,1,0],[[0,1+i,1+(i+1)%k] for i in range(k)],col('#1d2022'),LISCIO);[tubo([[x,yy+3.1,-.4],[x,yy+3.65,-.5]],.12,col('#2a2d2f'),LISCIO,0,[8,5,4][LV]) for x in(-.25,.25)]
    ym=yb1+.2;tubo([[0,ym,3.0],[0,ym+4.2,2.8]],[.13,.06],U1,LUCIDO,DENTRO,[8,5,4][LV]);tubo([[-1.2,ym+2.6,2.9],[1.2,ym+2.6,2.9]],.04,U1,LUCIDO,DENTRO,[6,4,3][LV]);cassa((0,ym+1.7,3.35),(.3,.06,.8),.01,U1,LUCIDO,DENTRO);cassa((0,ym+1.92,3.5),(1.9,.14,.16),.03,col('#eceae4'),LUCIDO);cassa((0,ym+1.78,3.5),(.24,.16,.24),.02,col('#c9cdce'),LUCIDO)
    fanale((0,ym+4.3,2.8),[1.,.96,.86],.09);fanale((0,ym+2.0,3.9) if 0 else (0,3.0,-15.75),[1.,.96,.86],.09)
    if LV<2:
        for x,h in((-1.6,2.6),(1.6,2.2),(.9,1.4)):tubo([[x,ym-.1,2.1],[x,ym+h,2.0]],[.022,.006],col('#f2f2ee'),LUCIDO,0,4)
        for e in(-1,1):
            for z in(-12.9,-6.6,.4):salvagente((e*3.42,y3+.62,z),.34,.065,pi/2)
            for z in(-13.0,):
                with fr(e*2.2,y3+.42,z,rz=pi/2):giro([(0,-.62),(.30,-.60),(.36,-.50),(.36,.50),(.30,.60),(0,.62)],col('#f2f0ea'),LUCIDO,0,[12,7][LV])
            for z in(12.6,-14.9):bitta((e*(1.25 if z>0 else 2.6),1.45,z),.55,.12)
        P=[[float(sc.P(float(sc.tz(z,1.)),1.)[0])-.1,float(sc.orlo(np.float64(sc.tz(z,1.))))+.05,z] for z in(8.6,10.5,12.4,14.2,15.4)];P=P+[[-a,b,c_] for a,b,c_ in P[::-1]];ringhiera(P,.85,2,1.6)
        P=[[3.25,2.1,-11.8],[3.25,2.1,-15.5],[-3.25,2.1,-15.5],[-3.25,2.1,-11.8]];ringhiera(P,.75,2,1.5)
        # bandiera a poppa
        tubo([[0,2.1,-15.6],[0,4.3,-16.1]],.03,col('#e9e9e4'),LUCIDO,0,5)
        for i,cc in enumerate(('#1f7a45','#f2f0ea','#b8262a')):
            j=np.linspace(i/3,(i+1)/3,4);Q_=A([[[.10*math.sin(u*7+w),4.2-.75*w-.22*u,-16.1-1.15*u] for u in j] for w in(0,.5,1)]);pelle(Q_,col(cc),'tessuto',0,verso=('+',(1,0,0)))
    if LV<2:
        nm,cc=NOMI_[TIPO][0] if NOMI_.get(TIPO) else ('PROVA','#f2f0ea')
        for e in(-1,1):targa((e*3.262 if 0 else e*(3.45+.012),y2+.06,-.5),'MOTONAVE '+nm,.085,'#23405e',e*pi/2)
    INFO[TIPO]=dict(L=L,B=7.4,fondo=y3,panche=[[round(float(z),2),round(y3+.46,3)] for z in np.linspace(-11.2,-2.4,7)],barra=[0,yb0+1.05,6.2],albero=[0,ym+4.3,2.8]);nomi_su(sc,13.6,.80,.42,1)
def remo_solo():
    """il remo di chi voga: impugnatura in 0, pala verso +z"""
    remo((0,0,0),(0,0,3.05),pala=.66);INFO[TIPO]=dict(L=3.05,B=.1)
TIPI=dict(remo=remo_solo,gozzetto=gozzetto,gozzo=gozzo,lancia=lancia,gommone=gommone,sloop=sloop,latina=latina,lampara=lampara,pesca=pesca,traghetto=traghetto)
NB='#23303a';CR='#f2eee0'
NOMI_.update(gozzetto=[('GIGIA',CR),('LUCCIOLA',NB),('TEA',CR),('ONDINA',NB),('PINUCCIA',CR),('NINETTA',NB),('ROSETTA',CR)],gozzo=[('ANNAMARIA|GE 4127',CR),('NETTUNO|GE 2216',NB),('TRE FRATELLI|GE 3084',CR),('STELLA|GE 1960',NB),('GABBIANO|GE 5218',CR),('FRANCA|GE 4406',NB),('COSTANZA|GE 3651',CR),('IRMA|GE 2790',CR)],lancia=[('GE 5512 D',NB),('PATELLA',NB)],gommone=[('GE 7730 D',CR),('GE 6402 D',NB)],
 sloop=[('SCIROCCO',NB),('GRECALE',CR),('ZEFIRO',NB),('LIBECCIO',NB)],latina=[('AURORA',CR),('MADONNINA',NB),('CORSARA',CR)],lampara=[('SAN GIORGIO|GE 1874',CR),('NUOVA ESTER|GE 2051',NB),('STELLA MARIS|GE 2340',NB),('SACRO CUORE|GE 1127',CR)],pesca=[('SANTA CHIARA|GE 1532',CR)],traghetto=[('RIVA AZZURRA',CR)])
# ───────── uscita
def luce_cielo(P,N,X,F,n,dm):
    """cielo visibile per vertice, con raggi sulla barca intera"""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    T=BVHTree.FromPolygons([Vector(p) for p in X],[tuple(int(i) for i in f) for f in F]);k=np.arange(n)+.5;z=1-k/n;r=np.sqrt(1-z*z);a=k*2.399963;H=np.stack([r*np.cos(a),r*np.sin(a),z],1)**1;o=np.empty(len(P));H=nz(H+[0,0,.25])
    t=nz(np.cross(N,np.where(np.abs(N[:,:1])<.8,[[1.,0,0]],[[0,1.,0]])));b=np.cross(N,t)
    for i in range(len(P)):
        D=H[:,:1]*t[i]+H[:,1:2]*b[i]+H[:,2:]*N[i];p=Vector(P[i]+N[i]*.012);s=0.
        for d in D:
            q=T.ray_cast(p,Vector(d),dm)
            s+=1. if q[0] is None else min(1.,(q[3]/dm)**.6)*.85
        o[i]=s/n
    return o
def planes(a):
    a=a.astype('i4');d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i4'));z=((d<<1)^(d>>31)).astype('u4');nb=max(1,(int(z.max()).bit_length()+7)//8);return nb,b''.join(((z>>(8*i))&255).astype('u1').T.tobytes() for i in range(nb))
def pack(a):b,s=planes(np.asarray(a).reshape(len(a),-1));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=np.asarray(a).reshape(len(a),-1).shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def tutto(out,scelti):
    global LV,TIPO
    rec=[]
    for t in scelti:
        for l in(0,1,2):TIPO=t;LV=l;TIPI[t]()
        for l in(0,1,2):
            G={g:o for (a,b,g),o in OGG.items() if a==t and b==l};V=[];I=[];gr={};nv=ni=0;D={g:(np.concatenate(o['P']),np.concatenate(o['I']),o) for g,o in G.items()};pr=['base']+[g for g in('cose','rete','remi') if g in D];dm=.8 if INFO[t]['L']<8 else 1.3 if INFO[t]['L']<20 else 2.
            for g,(P,F,o) in D.items():
                X=[];Y=[];m=0
                for h in(['base',g] if g not in pr else [q for q in pr if q=='base' or q==g or (g=='base' and t in('gozzetto','lampara','pesca','lancia'))] if g!='base' else pr[:2] if l<2 else ['base']):
                    if h in D and h not in Y:X.append(D[h][0]);Y.append(h)
                Fz=[];m=0
                for h in Y:Fz.append(D[h][1]+m);m+=len(D[h][0])
                N=nz(np.concatenate(o['N']));ao=luce_cielo(P,N,np.concatenate(X),np.concatenate(Fz),[22,16,12][l],dm);ao=np.where(np.concatenate(o['K'])==LUCE,1.,np.clip(.10+.95*ao,0,1))
                A_=np.c_[P,N*127,np.concatenate(o['U'])*1024,np.concatenate(o['C']),np.concatenate(o['K']),np.concatenate(o['X']),np.concatenate(o['S']),ao]
                q=np.c_[np.round(A_[:,:3]*4000),np.round(A_[:,3:6]),np.round(A_[:,6:8]),np.round(np.sqrt(np.clip(A_[:,8:11]/1.4,0,1))*255),np.round(A_[:,11]),np.round(A_[:,12]*255),A_[:,13],np.round(ao*63)*4]
                u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.reshape(-1)
                # ordine di primo uso: comprime meglio e scorre meglio nella scheda grafica
                f=inv[F].reshape(-1);z,pr1=np.unique(f,return_index=True);od=z[np.argsort(pr1)];mp=np.zeros(len(u),int);mp[od]=np.arange(len(od));V.append(u[od]);I.append(mp[f]+nv);gr[g]=[ni,len(f),nv,len(od)];nv+=len(od);ni+=len(f)
            V=np.concatenate(V);I=np.concatenate(I);p=V[:,:3]/4000;lo,hi=p.min(0),p.max(0);r=dict(m=t,l=l,lo=lo.round(4).tolist(),hi=hi.round(4).tolist(),p=pack(np.round((p-lo)/(hi-lo)*65535)),q=pack(V[:,3:6]),u=pack(V[:,6:8]),c=pack(V[:,8:11]),a=pack(V[:,[14,11,12,13]]),i=pack(I),gr=gr)
            if l==0:r['info']=INFO[t]
            rec.append(r);print(t,l,'vertici',len(V),'triangoli',len(I)//3,{g:q[1]//3 for g,q in gr.items()} if l<9 else '',round(time.time()-t0,1),'s',flush=True)
    s='[\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in rec)+'\n]';open(out,'w').write(s);print(out,len(s)//1024,'KB')
if __name__=='__main__':tutto(sys.argv[2],sys.argv[3:] or list(TIPI))
