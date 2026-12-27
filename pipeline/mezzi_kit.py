"""Attrezzi comuni per i mezzi di soccorso (elicottero, motovedetta, aereo): si usa con exec() dopo aver definito OUT TMP BPY MESHOPT VEL MAT.
Oltre alle forme di sub_kit.py c'e' la PELLE: una superficie a griglia fitta che si taglia con funzioni di distanza. Finestrini, porte, strisce di vernice e linee dei pannelli
nascono tutti cosi', con bordi netti, senza operazioni booleane. Assi: x sinistra, y alto, z avanti."""
import json,zlib,base64,subprocess,math,os,sys
import numpy as np
from sub_kit import *
MI={m:i for i,m in enumerate(MAT)};PZ=[]
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def ar_(nome,q,mat,ang=38,tono=1.):
    P,F,u=q;P=np.asarray(P,float);P2,Tr,u2,Nn,o=spigoli(P,F,np.asarray(u,float),ang);PZ.append(dict(n=nome,P=P2,T=Tr,u=u2,N=Nn,W=None,m=np.full(len(P2),MI[mat]),t=np.broadcast_to(tono,(len(P),))[o]))
def maglia(P,uv=None,inv=False,sc=.3):
    P=np.asarray(P,float);n,m=P.shape[:2]
    if uv is None:
        a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1))];b=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2).mean(0))];uv=np.stack(np.meshgrid((a-a[-1]/2)*sc,(b-b[-1]/2)*sc,indexing='ij'),-1)
    return P.reshape(-1,3),griglia(n-1,m-1,inv=inv),np.asarray(uv,float).reshape(-1,2)
def tubi(n,C,r,mat,k=8,N=None,**q):
    C=np.asarray(C,float);C=curva(C,N) if N else C;r=np.interp(np.linspace(0,1,len(C)),np.linspace(0,1,len(r)),r) if np.ndim(r)==1 and len(r)!=len(C) else r;ar_(n,tubo(C,r,k,**q),mat,ang=70)
def box(n,o,h,mat,r=.012,seg=2,ax=None,ang=50):q=scatola(*h,min(r,min(h)*.95),seg);q=(q[0],q[1],q[2]*.3);ar_(n,tra(q,o,*(ax or((1,0,0),(0,1,0),(0,0,1)))),mat,ang=ang)
def torn(n,pr,mat,o=(0,0,0),A=None,seg=24,ang=40,cap=(1,1)):ar_(n,tra(lathe(pr,seg,cap),o,*(A or((1,0,0),(0,1,0),(0,0,1)))),mat,ang=ang)
SU_=((1,0,0),(0,0,-1),(0,1,0));VX=((0,1,0),(0,0,1),(1,0,0)) # asse del tornio in alto; asse di lato
def verso(a,su=(0,1,0)):x,y,z=base(a,su);return x,y,z
def rx(a):c,s=math.cos(a),math.sin(a);return (1,0,0),(0,c,s),(0,-s,c)
def ry(a):c,s=math.cos(a),math.sin(a);return (c,0,-s),(0,1,0),(s,0,c)
def rz(a):c,s=math.cos(a),math.sin(a);return (c,s,0),(-s,c,0),(0,0,1)
def anello(n,R,r,mat,o,A,seg=36,m=8,sx=1.,sy=1.,a0=0.,a1=2*PI):
    a=np.linspace(a0,a1,seg+1);b=np.arange(m)/m*2*PI;S=np.stack([np.stack([np.cos(a)*(R+math.cos(q)*r)*sx,np.sin(a)*(R+math.cos(q)*r)*sy,a*0+math.sin(q)*r],-1) for q in b],1);ar_(n,tra(loft(S,None,(0,0) if a1-a0>6.28 else(1,1)),o,*A),mat,ang=70)
def viti(n,P,mat='acciaio',r=.006,A=SU_):
    for p in P:torn(n,[(r,-.002),(r,.0012),(r*.7,.0022),(r*.35,.0022),(r*.3,.0008)],mat,p,A,8,35,(0,1))
def piatto(n,C,o,X,Y,sp,mat,sm=.004,ang=40):  # sagoma piana spessa sp nel piano X,Y
    q=sagoma(C,sp,sm);q=(q[0],q[1],q[2]*.3);ar_(n,tra(q,o,X,Y,nor(np.cross(X,Y))),mat,ang=ang)
def interp(z,zs,vs):
    """interpolazione liscia monotona (Hermite di Fritsch-Carlson)"""
    zs=np.asarray(zs,float);vs=np.asarray(vs,float);h=np.diff(zs);d=np.diff(vs)/h;m=np.r_[d[0],np.where(d[:-1]*d[1:]>0,2*d[:-1]*d[1:]/np.where(d[:-1]+d[1:]==0,1,d[:-1]+d[1:]),0),d[-1]];z=np.clip(z,zs[0],zs[-1]);i=np.clip(np.searchsorted(zs,z)-1,0,len(h)-1);t=(z-zs[i])/h[i]
    return (2*t**3-3*t**2+1)*vs[i]+(t**3-2*t**2+t)*h[i]*m[i]+(-2*t**3+3*t**2)*vs[i+1]+(t**3-t**2)*h[i]*m[i+1]
# ---------- distanze con segno (negative dentro), per i tagli
def dpoli(u,v,C,r=0.):
    """distanza da un poligono con gli angoli arrotondati di raggio r (il contorno resta dove sono i lati)"""
    C=np.asarray(C,float);A=(C[:,0]*np.roll(C[:,1],-1)-C[:,1]*np.roll(C[:,0],-1)).sum()
    if A<0:C=C[::-1]
    if r:  # rientra i lati di r, poi gonfia
        e=np.roll(C,-1,0)-C;n=nor(np.c_[-e[:,1],e[:,0]]);L=[(n[i],C[i]@n[i]+r) for i in range(len(C))];K=[]
        for i in range(len(C)):
            (a,p),(b,q)=L[i-1],L[i];K.append(np.linalg.solve(np.array([a,b]),np.array([p,q])))
        C=np.array(K)
    d=np.full(np.shape(u),1e9);s=np.ones(np.shape(u),bool)
    for i in range(len(C)):
        a,b=C[i],C[(i+1)%len(C)];ex,ey=b-a;px,py=u-a[0],v-a[1];t=np.clip((px*ex+py*ey)/(ex*ex+ey*ey),0,1);d=np.minimum(d,np.hypot(px-ex*t,py-ey*t));s&=(ex*py-ey*px)>=0
    return np.where(s,-d,d)-r
def drett(u,v,cu,cv,hu,hv,r):a,b=np.abs(u-cu)-hu+r,np.abs(v-cv)-hv+r;return np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r
def smax(k,*f):  # intersezione con gli spigoli arrotondati
    r=f[0]
    for g in f[1:]:h=np.clip(.5+.5*(r-g)/k,0,1);r=g*(1-h)+r*h+k*h*(1-h)
    return r
class Pelle:
    """superficie a triangoli con quattro grandezze per vertice: P posizione, N normale, Q faccia interna, U uv. mt materiale e gr gruppo per triangolo"""
    def __init__(s,P,uv=None,sp=.04,chiusa=False,mat='bianco'):
        P=np.asarray(P,float);n,m=P.shape[:2];du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1)
        if chiusa:dv[:,0]=dv[:,-1]=(P[:,1]-P[:,-2])/2
        N=np.cross(du,dv);l=np.linalg.norm(N,axis=-1,keepdims=True);N=N/np.maximum(l,1e-9)
        # nelle punte la normale si prende dalla fila vicina
        for i,j in((0,1),(n-1,n-2)):
            if (l[i]<1e-7).any():N[i]=nor(N[j].mean(0))
        F=griglia(n-1,m-1);T_=tri(F);c=P.reshape(-1,3).mean(0);k=((P.reshape(-1,3)-c)*N.reshape(-1,3)).sum()
        if k<0:N=-N
        # verso dei triangoli concorde con le normali
        p=P.reshape(-1,3);g=np.cross(p[T_[:,1]]-p[T_[:,0]],p[T_[:,2]]-p[T_[:,0]]);nn=N.reshape(-1,3)[T_].sum(1);
        if (g*nn).sum()<0:T_=T_[:,::-1]
        ok=np.linalg.norm(g,axis=1)>1e-10;T_=T_[ok]
        s.P=p.copy();s.N=N.reshape(-1,3).copy();s.Q=s.P-s.N*sp;s.U=np.zeros((len(p),2)) if uv is None else np.asarray(uv,float).reshape(-1,2);s.T=T_;s.mt=np.full(len(T_),MI[mat]);s.gr=np.zeros(len(T_),int);s.loops={};s.F=np.zeros(len(p));s.righe=[]
    x=property(lambda s:s.P[:,0]);y=property(lambda s:s.P[:,1]);z=property(lambda s:s.P[:,2])
    def taglia(s,f,sel=None,bordo=None):
        """divide i triangoli lungo f=0 (f per vertice). sel: solo questi triangoli. Torna la maschera di quelli dentro (f<0). bordo: nome sotto cui ricordare il contorno"""
        f=np.asarray(f,float).copy();f[np.abs(f)<1e-7]=1e-7;T_=s.T;sel=np.ones(len(T_),bool) if sel is None else sel;q=f[T_]<0;c=q.sum(1);mx=sel&(c>0)&(c<3);I=np.flatnonzero(mx)
        if len(I):
            t=T_[I];w=q[I];solo=np.where(c[I]==1,w.argmax(1),(~w).argmax(1));r=np.arange(len(I));a,b,d=t[r,solo],t[r,(solo+1)%3],t[r,(solo+2)%3]
            E=np.sort(np.r_[np.c_[a,b],np.c_[a,d]],1);ue,inv=np.unique(E,axis=0,return_inverse=True);inv=inv.ravel();i,j=ue.T;k=(f[i]/(f[i]-f[j]))[:,None];n0=len(s.P)
            s.F=np.r_[s.F,s.F[i]*(1-k[:,0])+s.F[j]*k[:,0]]
            for g in('P','Q','U','N'):v=getattr(s,g);nv=v[i]*(1-k)+v[j]*k;setattr(s,g,np.r_[v,nor(nv) if g=='N' else nv])
            m1=inv[:len(I)]+n0;m2=inv[len(I):]+n0;nt=np.r_[np.c_[a,m1,m2],np.c_[m1,b,d],np.c_[m1,d,m2]];mt=np.tile(s.mt[I],3);gr=np.tile(s.gr[I],3);de=np.r_[c[I]==1,c[I]!=1,c[I]!=1]
            ke=~mx;s.T=np.r_[T_[ke],nt];s.mt=np.r_[s.mt[ke],mt];s.gr=np.r_[s.gr[ke],gr];din=np.r_[(c[ke]==3)&sel[ke],de]
            if bordo is not None:s.loops[bordo]=s._catene(np.c_[m1,m2])
            return din
        if bordo is not None:s.loops[bordo]=[]
        return (c==3)&sel
    def _catene(s,E):
        ad={}
        for a,b in E.tolist():ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
        L=[];v=set()
        for k in sorted(ad,key=lambda k:len(ad[k])):
            if k in v:continue
            c=[k];v.add(k);x=k
            while 1:
                n=[y for y in ad[x] if y not in v]
                if not n:break
                x=n[0];v.add(x);c.append(x)
            ch=len(c)>3 and c[0] in ad[c[-1]];L.append((np.array(c),ch))
        return L
    def dipingi(s,f,mat,sel=None):d=s.taglia(f,sel);s.mt[d]=MI[mat];return d
    def riga(s,f,w,mat='giunto',sel=None,riv=None):  # striscia larga 2w lungo f=0: due tagli, cosi' resta intera anche se e' piu' stretta dei triangoli. riv: tipo di fissaggi lungo la linea (1 rivetti, 2 galletti)
        s.F=np.asarray(f,float).copy();a=s.taglia(s.F-w,sel,'_riga' if riv else None)
        if riv:s.righe+=[(np.r_[s.P[c],s.P[c[:1]]] if ch else s.P[c],riv) for c,ch in s.loops.pop('_riga')]
        b=s.taglia(-s.F-w,a);s.mt[b]=MI[mat];return b
    def rivetta(s,banda=.026,sel=None):
        """scrive nelle uv la distanza dalla linea di pannello piu' vicina e la strada lungo la linea: i rivetti li disegna il gioco (trama rivetti)"""
        from scipy.spatial import cKDTree
        C,L_,K=[],[],[];s0=0.
        for P,t in s.righe:
            l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
            if l[-1]<.04:continue
            m=max(2,int(l[-1]/.006));q=np.linspace(0,l[-1],m);u=np.r_[True,np.diff(l)>1e-9];C.append(np.stack([np.interp(q,l[u],P[u,j]) for j in range(3)],1));L_.append(q-l[-1]/2);K.append(np.full(m,t))
        if not C:s.U[:]=(1.6,0);return
        T_=cKDTree(np.concatenate(C));L_=np.concatenate(L_);K=np.concatenate(K);d,_=T_.query(s.P);s.taglia(d-banda,sel);d,i=T_.query(s.P);v=d<banda*1.35;s.U=np.where(v[:,None],np.c_[np.where(K[i]==2,-d,d),np.clip(L_[i]/4,-1.95,1.95)],np.array((1.6,0.)))
        # materiale coi rivetti solo sui triangoli della banda dove la strada lungo la linea e' continua
        q=s.T;a=s.P[q];lm=np.linalg.norm(a-np.roll(a,1,1),axis=2).max(1);dv=np.ptp(s.U[q][:,:,1],axis=1)*4;b=(np.abs(s.U[q][:,:,0]).max(1)<banda*1.36)&(dv<lm*1.25+.004)&(np.sign(s.U[q][:,:,0]).min(1)==np.sign(s.U[q][:,:,0]).max(1))
        for m in('bianco','arancio','petrolio'):
            if m+'r' in MI:s.mt[b&(s.mt==MI[m])]=MI[m+'r']
    def pannello(s,n,f,sel,off0,off1,mat,e=.007,uv=None,bordo=None):
        """pannello che segue la curva, visto da dentro: sporge dalla pelle verso l'interno fra off0 e off1, con lo spigolo tondo"""
        d=s.taglia(f,sel,'_p');L=s.loops.pop('_p');T_=s.T[d]
        if not len(T_):return d
        us,inv=np.unique(T_,return_inverse=True);P=s.P[us]-s.N[us]*off1;PZ.append(dict(n=n,P=P,T=inv.reshape(-1,3)[:,::-1],u=s.U[us]-np.round(s.U[us].mean(0)/.368)*.368 if uv is None else uv(s.P[us]),N=-s.N[us],W=None,m=np.full(len(us),MI[mat]),t=np.ones(len(us))));ce=P.mean(0)
        for c,ch in L:
            if len(c)<4:continue
            Q=s.P[c];N=s.N[c]
            if ch:Q=np.r_[Q,Q[:1]];N=np.r_[N,N[:1]]
            l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];k=max(8,int(l[-1]/.022));q=np.linspace(0,l[-1],k+1);u=np.r_[True,np.diff(l)>1e-7];Q=np.stack([np.interp(q,l[u],Q[u,j]) for j in range(3)],1);N=nor(np.stack([np.interp(q,l[u],N[u,j]) for j in range(3)],1))
            t=nor(np.gradient(Q,axis=0))
            if ch:t[0]=t[-1]=nor(Q[1]-Q[-2])
            B=nor(np.cross(N,t));B=B if (B*(Q-ce)).sum()>0 else -B;R=np.stack([Q-N*off1,Q+B*e*.55-N*(off1-e*.30),Q+B*e-N*(off1-e),Q+B*e-N*off0]);g=maglia(R);h=g[1][k+1];w=np.cross(g[0][h[1]]-g[0][h[0]],g[0][h[2]]-g[0][h[0]]);ar_(n,(g[0],g[1] if w@(B[1]-N[1])>0 else [x[::-1] for x in g[1]],g[2]),bordo or mat,ang=60)
        return d
    def esce(s,n,sel,dentro=False,mat=None,inv=False,uv=None):
        """manda i triangoli scelti fra i pezzi. dentro: la faccia interna, rivoltata"""
        T_=s.T[sel];
        if not len(T_):return
        us,inv_=np.unique(T_,return_inverse=True);t=inv_.reshape(-1,3);P=(s.Q if dentro else s.P)[us];N=s.N[us]*(-1 if dentro else 1);m=s.mt[sel] if mat is None else np.full(len(t),MI[mat]);u=s.U[us] if uv is None else uv(P)
        if dentro:t=t[:,::-1]
        # un vertice per ogni materiale che lo usa
        for k in np.unique(m):
            q=t[m==k];w,i2=np.unique(q,return_inverse=True);PZ.append(dict(n=n,P=P[w],T=i2.reshape(-1,3),u=u[w],N=N[w],W=None,m=np.full(len(w),k),t=np.ones(len(w))))
    def spalletta(s,n,b,mat,verso=1):  # la parete fra faccia fuori e faccia dentro lungo un contorno
        for c,ch in s.loops[b]:
            c=np.r_[c,c[:1]] if ch else c
            if len(c)>2:P=np.stack([s.P[c],s.Q[c]],1);ar_(n,maglia(P,inv=verso<0),mat,ang=60);ar_(n,maglia(P,inv=verso>0),mat,ang=60)
    def cornice(s,n,b,w,sp,mat,dentro=False,passo=.03):  # guarnizione di gomma lungo il contorno
        for c,ch in s.loops[b]:
            P=(s.Q if dentro else s.P)[c];N=s.N[c]*(-1 if dentro else 1);
            if ch:P=np.r_[P,P[:1]];N=np.r_[N,N[:1]]
            l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
            if l[-1]<.05:continue
            k=max(8,int(l[-1]/passo));q=np.linspace(0,l[-1],k+1);u=np.r_[True,np.diff(l)>1e-7];P=np.stack([np.interp(q,l[u],P[u,j]) for j in range(3)],1);N=nor(np.stack([np.interp(q,l[u],N[u,j]) for j in range(3)],1))
            if ch:
                for _ in range(2):R_=P[:-1];P[:-1]=(np.roll(R_,1,0)+2*R_+np.roll(R_,-1,0))/4;P[-1]=P[0]
            t=nor(np.gradient(P,axis=0));
            if ch:t[0]=t[-1]=nor(P[1]-P[-2])
            B=nor(np.cross(N,t));sz=[(-.5,-.2),(-.5,.55),(-.3,1.),(.3,1.),(.5,.55),(.5,-.2)];S=np.stack([P+B*(a*w)+N*(h*sp) for a,h in sz],1);ar_(n,loft(S,None,(0,0) if ch else (1,1)),mat,ang=60)
def saldatura(n,C,r,mat,k=6):tubi(n,C,r,mat,k)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sub_esporta.py')).read())
nome_t=lambda pz:np.concatenate([[n]*c for n,c in pz])
def assi_sottili(P,T,quali):
    """pezzi lunghi e sottili (tavole, correnti, tubi dritti) fra i triangoli scelti: per ogni vertice il vettore che, lungo l'asse del pezzo, porta alla sua mezzeria; zero per tutto il resto.
    Lo usa raggi_luce.py per i vertici finiti dentro un altro solido."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    V=np.zeros((len(P),3));Tq=T[quali]
    if not len(Tq):return V
    us,inv=np.unique(Tq,return_inverse=True);inv=inv.reshape(-1,3);Pq=P[us];U,w=np.unique(np.round(Pq,4),axis=0,return_inverse=True);w=w.ravel();t=w[inv];n=len(U)
    k,lab=connected_components(coo_matrix((np.ones(len(t)*2,bool),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(n,n)),directed=False);c=lab[w]
    m=np.stack([np.bincount(c,Pq[:,j],k) for j in range(3)],1)/np.bincount(c,minlength=k)[:,None];Q=Pq-m[c];S=np.zeros((k,3,3))
    for a in range(3):
        for b in range(a,3):S[:,a,b]=S[:,b,a]=np.bincount(c,Q[:,a]*Q[:,b],k)
    E=np.linalg.eigh(S)[1];q=np.einsum('ij,ijk->ik',Q,E[c]);lo=np.full((k,3),np.inf);hi=np.full((k,3),-np.inf);np.minimum.at(lo,c,q);np.maximum.at(hi,c,q);ext=hi-lo
    ok=(ext[:,2]>=.4)&(ext[:,1]<=.22);V[us]=np.where(ok[c][:,None],E[c][:,:,2]*((lo[c,2]+hi[c,2])/2-q[:,2])[:,None],0.);print('pezzi sottili:',int(ok.sum()),'su',k);return V
def raggi_par(P,N,T,na,gruppi_,dist,LU=None,su=(),sottili=()):
    """occlusione e, per i pezzi in su, luce delle lampade A e B: quattro processi insieme. gruppi_: (pezzi visti insieme, pezzi da misurare[, distanza])"""
    f=lambda L:np.array([[*o,*(n if n is not None else (0,0,0)),r,i] for o,n,r,i in L],float).reshape(-1,8);LU=LU or dict(A=[],B=[]);D_=dict(P=P,N=N,**{f'T{i}':T[np.isin(na,g[0])] for i,g in enumerate(gruppi_)},**{f'v{i}':np.unique(T[np.isin(na,g[1])]) for i,g in enumerate(gruppi_)},**{f'd{i}':(g[2] if len(g)>2 else dist) for i,g in enumerate(gruppi_)},**{f'L{i}':int(any(x in su for x in g[1])) for i,g in enumerate(gruppi_)},k=len(gruppi_),LA=f(LU['A']),LB=f(LU['B']),raggi=8 if VEL else 30,**(dict(Vs=assi_sottili(P,T,np.isin(na,list(sottili)+[x+'#g' for x in sottili]))) if sottili else {}));m=4
    # stessa geometria, stesse lampade, stessi raggi dell'ultima volta: le luci gia' calcolate vanno bene (cambiare solo le quote costa un minuto invece di sei)
    fatte=[TMP+f'/rl{i}.npy' for i in range(m)];uguali=False
    if os.path.exists(TMP+'/rl.npz') and all(map(os.path.exists,fatte)):
        with np.load(TMP+'/rl.npz') as V_:uguali=set(V_.files)|{'raggi'}==set(D_) and all(np.array_equal(V_[k],D_[k]) for k in V_.files) and ('raggi' in V_.files or not VEL)
        uguali=uguali and min(map(os.path.getmtime,fatte))>os.path.getmtime(TMP+'/rl.npz')
    if uguali:print('luci: riuso quelle di prima')
    else:
        np.savez(TMP+'/rl.npz',**D_);q=[subprocess.Popen([BPY,os.path.join(QUI,'raggi_luce.py'),TMP+'/rl.npz',TMP+f'/rl{i}.npy','8' if VEL else '30',str(i),str(m)],stdout=subprocess.DEVNULL) for i in range(m)]
        for x in q:
            if x.wait():raise SystemExit('raggi_luce.py non riuscito')
    A=np.full((len(P),3),np.nan)
    for i in range(m):a=np.load(TMP+f'/rl{i}.npy');A=np.where(np.isnan(a),A,a)
    return A
def sempl2(R,pz,quote,X,err=.02):
    """come sempl, ma tiene conto anche di ombre e luci: dove cambiano i triangoli restano. Una quota negativa e' uno scarto massimo in metri: -.025 = due centimetri e mezzo,
    e cosi' le cose piccole (ruote, gambe, ringhiere) non spariscono"""
    J_=[];a=0
    for n,c in fondi(pz):T_=R['T'][a:a+c];a+=c;us,inv=np.unique(T_,return_inverse=True);J_.append(dict(p=R['P'][us].round(5).ravel().tolist(),a=np.c_[R['N'][us],X[us]].round(3).ravel().tolist(),k=3+X.shape[1],w=[.25]*3+[.10]*X.shape[1],i=inv.ravel().tolist(),n=[[24,-q] if q<0 else max(24,int(q*c if q<=1 else q)) for q in quote.get(n,(.8,.32))],err=.05,f=[]))
    json.dump(J_,open(TMP+'/s.json','w'));r=subprocess.run(['node',os.path.join(QUI,'naufraghi_sempl.mjs'),os.path.abspath(MESHOPT),TMP+'/s.json',TMP+'/t.json'],capture_output=True,text=True)
    if r.returncode:raise SystemExit(r.stderr[:600])
    o=[[],[]];a=0
    for (n,c),l in zip(fondi(pz),json.load(open(TMP+'/t.json'))):
        T_=R['T'][a:a+c];a+=c;us=np.unique(T_)
        for k in(0,1):o[k].append((n,us[np.array(l[k],int)].reshape(-1,3)))
    return o
def scrivi(nome,quote,extra,dist=.35,insieme=None,luci=None,mobili=(),sottili=()):
    """occlusione, due livelli, compressione. quote: nome -> (parte dei triangoli da vicino, da lontano).
    luci: dict(A=[(punto, verso o None, raggio, forza)], B=[...], su=(pezzi interni illuminati)); mobili: pezzi interni che si muovono, con una luce media;
    sottili: pezzi dove tavole e correnti con le teste infilate in altri solidi prendono l'ombra da poco piu' in dentro (vedi raggi_luce.py)"""
    # nome#g: guarnizioni e minuterie, che ricevono ombra ma non ne fanno alla pelle su cui poggiano
    AR,pz=chiudi(PZ);na=nome_t(pz);ns=list(dict.fromkeys(na));g=insieme or [];base_=lambda n:n.split('#')[0];resto=[n for n in dict.fromkeys(map(base_,ns)) if not any(n in m[1] for m in g)];g=g+[([n],[n]) for n in resto]
    g=g+[(v[0],[x+'#g' for x in v[1]],*v[2:]) for v in g if any(x+'#g' in ns for x in v[1])];su=() if luci is None else tuple(luci['su'])
    A=raggi_par(AR['P'],AR['N'],AR['T'],na,g,dist,luci,su+tuple(x+'#g' for x in su),sottili);AO=np.nan_to_num(A[:,0],nan=1.);L=np.nan_to_num(A[:,1:],nan=0.);pz=raggruppa(AR,[(base_(n),c) for n,c in pz]);T2=nome_t(pz)
    if luci is not None:
        mx=[max(1e-6,float(np.percentile(L[:,k][L[:,k]>0],luci.get('perc',99.3)))) if (L[:,k]>0).any() else 1. for k in(0,1)];L=L/np.array(mx)
        # vertici finiti sotto cornici e battiscopa (ombra piena): prendono la luce dei vicini che guardano dalla stessa parte
        for nm in luci.get('ris',()):
            from scipy.spatial import cKDTree
            v_=np.unique(AR['T'][T2==nm]);hid=v_[AO[v_]<.12];ok=v_[AO[v_]>=.18]
            if len(hid) and len(ok)>24:d_,j_=cKDTree(AR['P'][ok]).query(AR['P'][hid],k=24);w_=(np.einsum('ij,ikj->ik',AR['N'][hid],AR['N'][ok][j_])>.6)/(d_+.03);s_=w_.sum(1);g_=s_>0;AO[hid[g_]]=((w_*AO[ok][j_]).sum(1)/np.maximum(s_,1e-9))[g_];L[hid[g_]]=((w_[:,:,None]*L[ok][j_]).sum(1)/np.maximum(s_,1e-9)[:,None])[g_]
        for nm,a_ in luci.get('amb',{}).items():v_=np.unique(AR['T'][T2==nm]);L[v_,0]+=a_*AO[v_]      # luce rimbalzata dalle pareti
        L=np.sqrt(np.clip(L,0,1));extra=dict(extra,luce=[round(x,4) for x in mx],interni=list(su)+list(mobili));vi=np.unique(AR['T'][np.isin(T2,su)]);vm=np.unique(AR['T'][np.isin(T2,mobili)]);L[vm]=.42;[L.__setitem__(np.unique(AR['T'][T2==k_]),v_) for k_,v_ in luci.get('medie',{}).items()];AR['t']=AR['t'].astype(float).copy();dentro=np.zeros(len(L),bool);dentro[vi]=1;dentro[vm]=1
    LL=sempl2(AR,pz,quote,np.c_[AO,L]);AR['L']=L
    if luci is not None:AR['d']=dentro
    AR,pz,L1,AO=compatta(AR,pz,LL,AO);J=esporta(AR,pz,L1,AO)
    if luci is not None:c=np.where(AR['d'],np.round(AR['L'][:,1]*255),np.round(np.clip(AR['t']*128,0,255)));J['t']=pacco(np.c_[np.round(AO*255),AR['m'],c,np.where(AR['d'],np.round(AR['L'][:,0]*255),0)])
    json.dump(dict(mat=MAT,**extra,pezzi=J),open(OUT+'/'+nome,'w'),separators=(',',':'))
    print(nome,os.path.getsize(OUT+'/'+nome)//1024,'KB; vertici',len(AR['P']),'triangoli',sum(c for _,c in pz),{n:c for n,c in pz},'lontano',sum(len(t) for _,t in L1))
