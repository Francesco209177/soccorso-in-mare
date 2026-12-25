# ───────── rocche, mura, faro, fanali e viadotto: gira nello stesso ambito di porto_crea.py (dopo le sue funzioni, prima di tutto())
# I pezzi grossi nascono in dopo_rocche(), quando il terreno vero c'e' gia': cosi' muri e torri si appoggiano alla superficie disegnata e non alla formula.
TS.update(mura=5.,conci=4.6,particolari=1.)
_rr=np.random.default_rng(7411)
def _mio(f):  # numeri a caso tutti miei: gli altri moduli non cambiano se cambio io
    def g(*a,**k):
        global rng;v=rng;rng=_rr
        try:return f(*a,**k)
        finally:rng=v
    return g
@contextmanager
def gruppo(n):
    global GR;v=GR;GR=n
    try:yield
    finally:GR=v
def _h3(i,j,k):s=np.sin(i*127.1+j*311.7+k*74.7)*43758.5453;return s-np.floor(s)
def vn3(x,y,z):
    i,j,k=np.floor(x),np.floor(y),np.floor(z);u,v,w=x-i,y-j,z-k;u,v,w=(q*q*(3-2*q) for q in(u,v,w));f=lambda c:lerp(lerp(_h3(i,j,k+c),_h3(i+1,j,k+c),u),lerp(_h3(i,j+1,k+c),_h3(i+1,j+1,k+c),u),v);return lerp(f(0),f(1),w)
def fb3(x,y,z,o=3):
    s=0;a=.5;n=0
    for _ in range(o):s=s+a*vn3(x,y,z);n+=a;x,y,z=x*2.03+7.1,y*2.03+3.7,z*2.03+1.9;a*=.5
    return s/n
# ── suolo vero: raggio verticale sulla maglia gia' costruita
_suo={}
def _bvh(nome,sel):
    if nome not in _suo:
        import bpy
        from mathutils.bvhtree import BVHTree as Bv
        Q=[];F=[];n=0
        for g in('colline','porto'):
            b=0  # gli indici sono globali per gruppo: si rifanno da capo
            for p,k,i in zip(GRP[g]['P'],GRP[g]['K'],GRP[g]['I']):
                if int(k[0]) in sel:Q.append(p);F.append(i-b+n);n+=len(p)
                b+=len(p)
        _suo[nome]=Bv.FromPolygons(np.concatenate(Q).tolist(),np.concatenate(F).tolist())
    return _suo[nome]
def suolo(x,z,rocce=False):  # quota del terreno disegnato (con le falesie, se servono)
    import bpy
    from mathutils import Vector
    b=_bvh('t',{TERRA});x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float));o=np.empty(x.size);c=_bvh('f',{S[n] for n in('falesia1','falesia2','falesia4')}) if rocce else None
    for i,(a,q) in enumerate(zip(x.ravel().tolist(),z.ravel().tolist())):
        h=b.ray_cast(Vector((a,400.,q)),Vector((0,-1,0)))[0];y=h[1] if h else float(H(a,q))
        if c:h=c.ray_cast(Vector((a,400.,q)),Vector((0,-1,0)))[0];y=max(y,h[1]) if h else y
        o[i]=y
    return o.reshape(x.shape) if x.ndim else float(o[0])
# ── esaedri a mazzi: angoli 0-3 sotto (davanti sinistra, davanti destra, dietro destra, dietro sinistra), 4-7 sopra
_FE=dict(f=(0,1,5,4),d=(1,2,6,5),r=(2,3,7,6),s=(3,0,4,7),a=(4,5,6,7),b=(3,2,1,0))
def esa(V,m,c=G,facce='fdrsa',t=None,x=0.):
    V=np.asarray(V,float).reshape(-1,8,3);n=len(V)
    if not n:return
    t=t or (TS.get(m,1.) if isinstance(m,str) else 1.);c=np.broadcast_to(np.asarray(c,float),(n,3));uo=_rr.random((n,2))*7;P=[];N=[];U=[];C=[]
    for k in facce:
        q=V[:,_FE[k]];nn=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]);l=np.linalg.norm(nn,axis=1,keepdims=True);nn=nn/np.maximum(l,1e-9);a=q[:,1]-q[:,0];a=a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-9);b=np.cross(nn,a);d=q-q[:,:1];P.append(q);N.append(np.repeat(nn[:,None],4,1));U.append(np.stack([(d*a[:,None]).sum(-1)/t+uo[:,:1],(d*b[:,None]).sum(-1)/t+uo[:,1:]],-1));C.append(np.repeat(c[:,None],4,1))
    P,N,U,C=(np.concatenate(q).reshape(-1,w) for q,w in((P,3),(N,3),(U,2),(C,3)));i=np.arange(len(P)//4)[:,None]*4;add(P,N,U,np.concatenate([i+[0,1,2],i+[0,2,3]]),C,m,x)
def scat(l,m,c=G,facce='fdrsa',**k):  # scatole dritte: elenco di (centro, misure, rotazione)
    V=[]
    for (x,y,z),(w,h,d),r in l:
        q=np.array([[sx*w/2,sy*h/2,sz*d/2] for sy in(-1,1) for sx,sz in((-1,1),(1,1),(1,-1),(-1,-1))]);cs,sn=math.cos(r),math.sin(r);V.append(np.stack([q[:,0]*cs+q[:,2]*sn,q[:,1],-q[:,0]*sn+q[:,2]*cs],1)+[x,y,z])
    esa(V,m,c,facce,**k)
# ── un muro e' un giro in pianta (fuori = a destra di chi cammina... verso il mare andando a +X) e un profilo fatto di (sporgenza, quota)
class Giro:
    def __init__(s,p,chiuso=True,tondo=False):
        s.p=np.array(p,float);s.ch=chiuso;s.to=tondo;s.q=q=np.r_[s.p,s.p[:1]] if chiuso else s.p;d=np.diff(q,axis=0);s.l=np.hypot(d[:,0],d[:,1]);s.d=d/s.l[:,None];s.n=np.stack([-s.d[:,1],s.d[:,0]],1);s.k=len(s.l);s.s=np.r_[0,np.cumsum(s.l)];s.L=s.s[-1];s.m=[]
        for i in range(len(q)):
            a=s.n[(i-1)%s.k] if chiuso or i>0 else s.n[0];b=s.n[i%s.k] if chiuso or i<s.k else s.n[-1];s.m.append((a+b)/max(.3,1+float(a@b)))
        s.m=np.array(s.m)
    def at(s,t,o=0.):  # punto (x,z) alla distanza t lungo il giro, spostato in fuori di o
        t=np.asarray(t,float);t=t%s.L if s.ch else np.clip(t,0,s.L);i=np.clip(np.searchsorted(s.s,t,'right')-1,0,s.k-1);f=((t-s.s[i])/s.l[i])[...,None];o=np.asarray(o,float)[...,None];A=s.q[i]+s.m[i]*o;B=s.q[i+1]+s.m[i+1]*o;return A+(B-A)*f
    def no(s,t):
        t=float(t)%s.L if s.ch else min(max(float(t),0),s.L-1e-6);i=min(int(np.searchsorted(s.s,t,'right'))-1,s.k-1)
        if s.to:f=(t-s.s[i])/s.l[i];v=s.m[i]*(1-f)+s.m[i+1]*f;return v/np.hypot(*v)
        return s.n[i]
    def su(s,t,y,o=0.):p=s.at(t,o);n=s.no(t);return fr(float(p[0]),y,float(p[1]),ry=math.atan2(n[0],n[1]))  # riferimento appoggiato al muro: X lungo, Z in fuori
def cerchio(x,z,r,n=24,a0=math.pi/2):return Giro([(x+r*math.cos(a0-2*math.pi*i/n),z+r*math.sin(a0-2*math.pi*i/n)) for i in range(n)],True,True)
def quadro(x,z,a,b=None,ry=0.):b=b or a;c,q=math.cos(ry),math.sin(ry);return Giro([(x+u*c+v*q,z-u*q+v*c) for u,v in((-a/2,b/2),(a/2,b/2),(a/2,-b/2),(-a/2,-b/2))])
def giro_di(g,prof,m,c=G,du=1.2,dv=1.2,t=None,x=0.,gobbe=0.,lati=None,s0=None,s1=None):
    """passa il profilo lungo il giro; quota numero o funzione della distanza lungo il giro; gobbe = quanto il muro fa pancia"""
    t=t or TS.get(m,1.);vv=0.
    for (o0,y0),(o1,y1) in zip(prof,prof[1:]):
        Y0=y0 if callable(y0) else (lambda s,q=y0:np.full_like(s,q));Y1=y1 if callable(y1) else (lambda s,q=y1:np.full_like(s,q));tr=[]
        if g.to:tr=[(g.s if s0 is None else np.r_[s0,g.s[(g.s>s0)&(g.s<s1)],s1])]
        else:
            for i in range(g.k):
                a,b=g.s[i],g.s[i+1]
                if lati is not None and i not in lati:continue
                if s0 is not None:a,b=max(a,s0),min(b,s1)
                if b-a>1e-3:tr.append(np.linspace(a+1e-6,b-1e-6,max(1,math.ceil((b-a)/du-.02))+1))
        for s in tr:
            ya,yb=Y0(s),Y1(s);ln=float(np.hypot(o1-o0,np.abs(yb-ya)).max());nv=max(1,math.ceil(ln/dv-.02));v=np.linspace(0,1,nv+1)[:,None];o=lerp(o0,o1,v)+0*s;Y=lerp(ya,yb,v);ss_=np.where(s>=g.L,g.L-1e-6,s);q=g.at(ss_+0*o,o);P=np.stack([q[...,0],Y,q[...,1]],-1)
            if gobbe:
                k=(fb3(P[...,0]*.23+3,P[...,1]*.21,P[...,2]*.23,3)-.5)*2*gobbe;mi=np.stack([np.interp(s,g.s,g.m[:,0]),np.interp(s,g.s,g.m[:,1])],1);P[...,0]+=k*mi[:,0];P[...,2]+=k*mi[:,1]
            dU=np.gradient(P,axis=1);dV=np.gradient(P,axis=0);N=np.cross(dU.reshape(-1,3),dV.reshape(-1,3))
            if g.to and not gobbe:
                r=np.stack([np.interp(s,g.s,g.m[:,0]),np.interp(s,g.s,g.m[:,1])],1);r/=np.hypot(r[:,0],r[:,1])[:,None];dy=float((yb-ya).mean());N=np.broadcast_to(np.stack([r[:,0]*dy,0*s-(o1-o0),r[:,1]*dy],1),P.shape).reshape(-1,3)
            U=np.stack([np.broadcast_to(s/t,o.shape),(Y if float(np.abs(yb-ya).mean())>abs(o1-o0) else vv+v*ln)/t+0*s],-1).reshape(-1,2);add(P.reshape(-1,3),N,U,griglia(len(s)-1,nv),c,m,x)
        vv+=float(np.hypot(o1-o0,(y1-y0) if not(callable(y0) or callable(y1)) else 1.))
def piano(g,y,m,c,o=0.,sub=0):  # pavimento a ventaglio dentro il giro
    p=g.p+g.m[:len(g.p)]*o;k=p.mean(0);n=len(p);P=np.r_[[[k[0],y,k[1]]],np.stack([p[:,0],np.full(n,y),p[:,1]],1)];add(P,[0,1,0],P[:,[0,2]]/TS.get(m,1.),[[0,1+i,1+(i+1)%n] for i in range(n)],c,m)
def cordone(g,y,r=.26,m='conci',c=G,o=0.,du=3.,n=4,**k):q=np.linspace(-math.pi/2,math.pi/2,n+1);giro_di(g,[(o+r*math.cos(a),y+r*math.sin(a)) for a in q],m,c,du=du,dv=9.,**k)
def _tratti(g,w,q,s0=None,s1=None):  # divide i lati in pieni larghi w e vuoti q, con un pieno a ogni angolo: (inizio, fine, primo, ultimo)
    r=[]
    if g.to and s0 is None:n=max(4,round(g.L/(w+q)));p=g.L/n;return[(i*p,i*p+p*w/(w+q),0,0) for i in range(n)]
    for i in range(g.k) if not g.to else [None]:
        a,b=(g.s[i],g.s[i+1]) if i is not None else (s0,s1)
        if s0 is not None:a,b=max(a,s0),min(b,s1)
        if b-a<w*.8:continue
        n=max(2,round((b-a+q)/(w+q)));p=(b-a-w)/(n-1);r+=[(a+j*p,a+j*p+w,j==0,j==n-1) for j in range(n)]
    return r
def _pt(g,s,o,y):q=g.at(np.clip(s,0,g.L-1e-6) if not g.to else s,o);return[float(q[0]),float(y),float(q[1])]
def merli(g,y,o=0.,w=1.4,q=.95,h=1.4,sp=.6,m='mura',c=G,rotti=.08,tipo='piano',s0=None,s1=None,fessure=.5):
    """merli diversi fra loro: tipo piano, tetto (a due spioventi) o coda (a coda di rondine); y numero o funzione della distanza"""
    A=[];B=[];CA=[];F=[];yf=y if callable(y) else (lambda s:y)
    for a,b,p,u in _tratti(g,w,q,s0,s1):
        r=_rr.random();hh_=h*(1+.10*(_rr.random()-.5));a+=0 if p else .10*_rr.random();b-=0 if u else .10*_rr.random();ya=float(yf((a+b)/2));k=.86+.28*_rr.random();ha=hb=hh_
        if r<rotti*.45:continue
        if r<rotti:ha=hh_*(.25+.5*_rr.random());hb=hh_*(.2+.6*_rr.random())
        P0=[_pt(g,a,o,ya),_pt(g,b,o,ya),_pt(g,b,o-sp,ya),_pt(g,a,o-sp,ya)];T=lambda ea,eb,oo=0.:[_pt(g,a,o+oo,ya+ea),_pt(g,b,o+oo,ya+eb),_pt(g,b,o-sp-oo,ya+eb),_pt(g,a,o-sp-oo,ya+ea)];CA.append(np.asarray(c)*k)
        if tipo=='coda' and r>=rotti:
            s=(a+b)/2;A.append(P0+T(ha*.62,hb*.62));A.append([_pt(g,a,o,ya+ha*.6),_pt(g,s-.10,o,ya+ha*.6),_pt(g,s-.10,o-sp,ya+ha*.6),_pt(g,a,o-sp,ya+ha*.6),_pt(g,a-.02,o,ya+ha*1.12),_pt(g,s-.28,o,ya+ha*.98),_pt(g,s-.28,o-sp,ya+ha*.98),_pt(g,a-.02,o-sp,ya+ha*1.12)]);A.append([_pt(g,s+.10,o,ya+ha*.6),_pt(g,b,o,ya+ha*.6),_pt(g,b,o-sp,ya+ha*.6),_pt(g,s+.10,o-sp,ya+ha*.6),_pt(g,s+.28,o,ya+ha*.98),_pt(g,b+.02,o,ya+ha*1.12),_pt(g,b+.02,o-sp,ya+ha*1.12),_pt(g,s+.28,o-sp,ya+ha*.98)]);CA+=[CA[-1]]*2
        elif tipo=='tetto' and r>=rotti:
            A.append(P0+T(ha*.80,hb*.80));B.append([_pt(g,a-.05,o+.07,ya+ha*.80),_pt(g,b+.05,o+.07,ya+ha*.80),_pt(g,b+.05,o-sp-.07,ya+ha*.80),_pt(g,a-.05,o-sp-.07,ya+ha*.80),_pt(g,a,o-sp*.42,ya+ha),_pt(g,b,o-sp*.42,ya+ha),_pt(g,b,o-sp*.58,ya+ha),_pt(g,a,o-sp*.58,ya+ha)])
        else:
            A.append(P0+T(ha,hb))
            if r>=rotti:B.append([_pt(g,a-.04,o+.06,ya+ha),_pt(g,b+.04,o+.06,ya+ha),_pt(g,b+.04,o-sp-.06,ya+ha),_pt(g,a-.04,o-sp-.06,ya+ha),_pt(g,a-.02,o+.03,ya+ha+.13),_pt(g,b+.02,o+.03,ya+ha+.13),_pt(g,b+.02,o-sp-.03,ya+ha+.13),_pt(g,a-.02,o-sp-.03,ya+ha+.13)])
        if r>=rotti and _rr.random()<fessure:
            s=(a+b)/2;F.append([_pt(g,s-.07,o+.012,ya+ha*.22),_pt(g,s+.07,o+.012,ya+ha*.22),_pt(g,s+.07,o+.012,ya+ha*.74),_pt(g,s-.07,o+.012,ya+ha*.74)])
    esa(A,m,CA,'fdrsa');esa(B,'conci',np.asarray(c)*1.12,'fdrsa')
    if F:nero(F)
def nero(F,c=(.012,.011,.010)):  # buchi: rettangoli scuri appoggiati al muro
    F=np.asarray(F,float).reshape(-1,4,3);n=np.cross(F[:,1]-F[:,0],F[:,3]-F[:,0]);i=np.arange(len(F))[:,None]*4;add(F.reshape(-1,3),np.repeat(n,4,0),np.tile([[0,0],[.1,0],[.1,.1],[0,.1]],(len(F),1)),np.concatenate([i+[0,1,2],i+[0,2,3]]),c,'intonaco')
def beccatelli(g,y,sp=.8,h=1.7,p=1.5,w=.44,m='conci',c=G,ha=.75,gr=2,s0=None,s1=None):
    """mensole con archetti: y = quota d'appoggio del parapetto sporgente, h = altezza della mensola, ha = altezza della fascia degli archetti"""
    if s0 is None and g.to:n=max(6,round(g.L/p));S_=[(i*g.L/n) for i in range(n+1)];B=[(S_,True)]
    else:
        B=[]
        for i in range(g.k) if not g.to else [None]:
            a,b=(g.s[i],g.s[i+1]) if i is not None else (s0,s1)
            if s0 is not None:a,b=max(a,s0),min(b,s1)
            if b-a<p*.6:continue
            n=max(1,round((b-a)/p));B.append(([a+(b-a)*j/n for j in range(n+1)],False))
    V=[]
    for S_,ch in B:
        n=len(S_)-1;a0,b0=S_[0],S_[-1]
        for j,s in enumerate(S_[:-1] if ch else S_):
            sa,sb=s-w/2,s+w/2
            if not ch:sa,sb=max(sa,a0),min(sb,b0)
            for k in range(gr):
                ya,yb=y-ha-h+h*k/gr,y-ha-h+h*(k+1)/gr;o0,o1=sp*(k/gr+.12),sp*(k+1)/gr;V.append([_pt(g,sa,o0,ya),_pt(g,sb,o0,ya),_pt(g,sb,-.05,ya),_pt(g,sa,-.05,ya),_pt(g,sa,o1,yb),_pt(g,sb,o1,yb),_pt(g,sb,-.05,yb),_pt(g,sa,-.05,yb)])
        s=[];yy=[]  # filo degli archetti
        for j in range(n):
            a,b=S_[j]+w/2,S_[j+1]-w/2;q=np.linspace(0,math.pi,6);s+=[S_[j]]+list((a+b)/2-np.cos(q)*(b-a)/2);yy+=[y-ha]+list(y-ha+np.sin(q)*min(ha*.72,(b-a)/2))
        s.append(S_[-1]);yy.append(y-ha);s=np.clip(np.array(s),0,g.L-1e-6) if not g.to else np.array(s);yy=np.array(yy);q=g.at(s,np.full(len(s),sp));q0=g.at(s,np.zeros(len(s)));P=np.r_[np.stack([q[:,0],yy,q[:,1]],1),np.stack([q[:,0],0*yy+y,q[:,1]],1)];k=len(s)-1;t=TS[m];nn=np.array([g.no(v) for v in s]);add(P,np.tile(np.stack([nn[:,0],0*s,nn[:,1]],1),(2,1)),np.stack([np.r_[s,s]/t,P[:,1]/t],1),griglia(k,1),c,m)
        P=np.r_[np.stack([q0[:,0],yy,q0[:,1]],1),np.stack([q[:,0],yy,q[:,1]],1)];dU=np.gradient(P.reshape(2,-1,3),axis=1).reshape(-1,3);dV=np.tile(np.stack([q[:,0]-q0[:,0],0*s,q[:,1]-q0[:,1]],1),(2,1));add(P,np.cross(dU,dV),np.stack([np.r_[s,s]/t,np.r_[0*s,0*s+sp]/t],1),griglia(k,1),np.asarray(c)*.8,m)
    esa(V,m,c,'fdsb')
def cantoni(g,y0,y1,o0=0.,o1=0.,l=(1.05,.62),h=.56,e=.05,m='conci',c=G,quali=None,rz=.06):  # pietre d'angolo alternate, un filo sporgenti
    F=[];C=[]
    for i in range(len(g.p)):
        if quali is not None and i not in quali:continue
        if not g.ch and i in(0,len(g.p)-1):continue
        y=y0+.02;k=i%2
        while y<y1-.12:
            b=min(y+h*(1+.24*(_rr.random()-.5)),y1);cc=np.asarray(c)*(.86+.28*_rr.random())
            for lato in(0,1):
                j=i if lato else (i-1)%g.k;L=g.l[j];w=l[(k+lato)%2]*(1+.2*(_rr.random()-.5));sa,sb=(g.s[j]+1e-6,g.s[j]+min(w,L*.4)) if lato else (g.s[j+1]-min(w,L*.4),g.s[j+1]-1e-6);oo=lambda v:lerp(o0,o1,(v-y0)/(y1-y0))+e;F.append([_pt(g,sa,oo(y),y),_pt(g,sb,oo(y),y),_pt(g,sb,oo(b-.03),b-.03),_pt(g,sa,oo(b-.03),b-.03)]);C.append(cc)
            y=b;k+=1
    if not F:return
    F=np.array(F);n=np.cross(F[:,1]-F[:,0],F[:,3]-F[:,0]);i=np.arange(len(F))[:,None]*4;uo=_rr.random((len(F),1,2))*5;L=np.linalg.norm(F[:,1]-F[:,0],axis=1);Hh=np.linalg.norm(F[:,3]-F[:,0],axis=1);U=np.stack([np.stack([0*L,0*L],1),np.stack([L,0*L],1),np.stack([L,Hh],1),np.stack([0*L,Hh],1)],1)/TS[m]+uo;add(F.reshape(-1,3),np.repeat(n,4,0),U.reshape(-1,2),np.concatenate([i+[0,1,2],i+[0,2,3]]),np.repeat(np.array(C),4,0),m)
def feritoia(w=.16,h=1.5,m='conci',c=G,croce=False,b=.30,e=.09):  # da usare dentro g.su(...): cornice di pietra e taglio scuro
    scat([((s*(w/2+b/2),h/2,e/2),(b,h+.04,e),0) for s in(-1,1)]+[((0,h+b*.42,e/2),(w+2*b+.12,b*.84,e*1.2),0),((0,-b*.36,e/2),(w+2*b,b*.72,e),0)],m,np.asarray(c)*1.1,'fdsab');nero([[[-w/2,0,.012],[w/2,0,.012],[w/2,h,.012],[-w/2,h,.012]]]+([[[-.36,h*.56,e+.006],[.36,h*.56,e+.006],[.36,h*.56+.15,e+.006],[-.36,h*.56+.15,e+.006]]] if croce else []))
def cannoniera(w=1.1,h=.95,m='conci',c=G,e=.14):  # bocca da fuoco svasata con archetto
    n=8;q=np.linspace(0,math.pi,n+1);xs=-np.cos(q)*w/2;ys=h*.45+np.sin(q)*h*.55;F=[[[-w/2,0,.012],[w/2,0,.012],[w/2,h*.45,.012],[-w/2,h*.45,.012]]];nero(F);P=np.r_[[[0,h*.45,.012]],np.stack([xs,ys,0*xs+.012],1)];add(P,[0,0,1],P[:,:2]*.1,[[0,i+2,i+1] for i in range(n)],(.012,.011,.010),'intonaco');V=[]
    for i in range(n):a,b=q[i],q[i+1];f=lambda t,r:np.array([-math.cos(t)*(w/2+r),h*.45+math.sin(t)*(h*.55+r)]);A,B,D,E=f(b,0),f(a,0),f(a,.34),f(b,.34);V.append([[*B,e],[*A,e],[*A,0],[*B,0],[*D,e],[*E,e],[*E,0],[*D,0]])
    esa(V,m,[np.asarray(c)*(.9+.3*_rr.random()) for _ in V],'fab');scat([((s*(w/2+.2),h*.22,e/2),(.4,h*.46,e),0) for s in(-1,1)]+[((0,-.13,e/2),(w+.9,.26,e*1.3),0)],m,np.asarray(c)*1.05,'fdsa')
# ── pietra vecchia: tinte, fasi di costruzione, colate, umido al piede, licheni; tutto nel colore dei vertici, in coordinate del mondo
_PIE=None
@contextmanager
def patina(f):
    n0={k:len(g['P']) for k,g in GRP.items()}
    yield
    for k,g in GRP.items():
        for j in range(n0.get(k,0),len(g['P'])):
            C=f(g['P'][j],g['N'][j],g['C'][j],int(g['K'][j][0]))
            if C is not None:g['C'][j]=np.clip(C,0,1.4)
def vecchia(piede=None,forza=1.,seme=0.,colate=1.,verde_=1.,fasi=1.):
    """piede(x,z) = quota del suolo per l'umido alla base"""
    def f(P,N,C,K):
        global _PIE
        if _PIE is None:_PIE={S[n]:n for n in('mura','conci','pietra','blocchi','cemento','lastre','intonaco','intonaco2','scrostato','mattoni','ardesia','coppi','coppi2')}
        nm=_PIE.get(K)
        if nm is None or C.max()<.03:return None
        x,y,z=P.T+0.;x=x+seme*37.;tet=nm in('ardesia','coppi','coppi2');v=1-np.clip(np.abs(N[:,1])*1.4-.2,0,1);A=fb3(x*.045,y*.06,z*.045,3);B=fb3(x*.24+5,y*.26,z*.24,3);D=vn3(x*1.15,y*1.3,z*1.15);k=1+forza*((A-.5)*.75+(B-.5)*.62+(D-.5)*.22);T=np.ones((len(P),3))
        if not tet:
            w=vn(y*.17+2.2*A+seme*3,0*y+seme);r=(ss(.30,.70,w)-.5)*fasi;T*=np.stack([1+.085*r,1+0*r,1-.115*r],1)*(1+.10*r)[:,None]   # fasi: corsi piu' caldi e piu' grigi
            st=ss(.50,.78,fb3(x*.62+9,y*.055,z*.62,2))*v*colate;T*=(1-st[:,None]*np.array([.36,.34,.31])*forza)                             # colate scure
            sb=ss(.60,.80,fb3(x*.55+31,y*.07,z*.55,2))*v*colate;T*=(1+sb[:,None]*np.array([.16,.15,.12]))                                      # calce che cola, piu' chiara
        if piede is not None:
            e=np.maximum(y-piede(P[:,0],P[:,2]),0);u=np.exp(-e/(1.3+2.2*B))*verde_;T*=1-u[:,None]*np.array([.46,.36,.52])
        su=np.clip(N[:,1]*1.6-.5,0,1);li=su*ss(.42,.66,vn3(x*.8+3,y*.8,z*.8+7))*verde_;T=T*(1-.55*li[:,None])+.55*li[:,None]*np.array([.62,.66,.40])
        if tet:mu=ss(.55,.72,fb3(x*.35+8,y*.35,z*.35,3));T*=1-mu[:,None]*np.array([.34,.26,.42])
        return C*T*k[:,None]
    return f
# ── roccia scansionata avvolta lungo un giro: yt e yb funzioni della distanza (testa e piede), da fin sporge
def rupe(g,s0,s1,tag,yt,yb,davanti=4.5,dietro=-4.,spec=False,c=(.50,.475,.44),capi=5.,smussa=.10):
    o=np.load(f'{OBJ}/{tag}.npz');P=o['P'].astype(float);x0,x1=P[:,0].min(),P[:,0].max();z0,z1=P[:,2].min(),P[:,2].max();y0=P[:,1].min();u=(P[:,0]-x0)/(x1-x0);u=1-u if spec else u;nb=26;q=np.clip((u*nb).astype(int),0,nb-1);top=np.array([P[q==j,1].max() if (q==j).any() else np.nan for j in range(nb)]);top=np.where(np.isnan(top),np.nanmean(top),top);top=np.convolve(np.pad(top,1,'edge'),[.25,.5,.25],'valid');tp=np.interp(u*nb-.5,np.arange(nb),top)
    a=s0+u*(s1-s0);e=np.minimum(u,1-u);off=lerp(dietro,davanti,(P[:,2]-z0)/(z1-z0))-capi*(1-ss(0,smussa,e));q=g.at(a,off);yn=(P[:,1]-y0)/(tp-y0);A,B=yb(a),yt(a);W=np.stack([q[:,0],A+yn*(B-A),q[:,1]],1);I=o['I'].reshape(-1,3);I=I[:,::-1] if spec else I;f=np.cross(W[I[:,1]]-W[I[:,0]],W[I[:,2]]-W[I[:,0]]);_,inv=np.unique(np.round(P,2),axis=0,return_inverse=True);inv=inv.reshape(-1);N=np.zeros((inv.max()+1,3));[np.add.at(N,inv[I[:,j]],f) for j in range(3)];col_=np.array(c)*np.array([.90,1.02,1.12] if tag=='falesia1' else [1,1,1])*rnd(1.06,.94);add(W,N[inv]+1e-9,np.clip(o['U'],.003,.997),I,col_*(.72+.62*fb3(W[:,0]*.13,W[:,1]*.19,W[:,2]*.13,3))[:,None]*np.array([1.,.98,.95]),tag)
def albero(x,y,z,t,h):ALB.append([x,y,z,h/AL[t][2],AL[t][0]])
# ───────── pezzi composti
PC,CQ=np.array([.375,.332,.262]),np.array([.47,.425,.345])   # pietra da muro e conci chiari
def cinta(g,yb,ys,yt,sc=1.3,c=PC,cq=CQ,mat='mura',becc=0.,hb=1.5,pb=1.5,hp=.95,hm=1.35,wm=1.35,qm=.9,tm='piano',rotti=.08,gob=.07,du=1.3,cant=True,s0=None,s1=None,cord=True,sp=.6,ronda=1.9,ha=.75,fess=.5):
    """muro intero: scarpa, cordone, parete, beccatelli, parapetto, merli e cammino di ronda; vale per torri (giro chiuso) e cortine"""
    k=dict(s0=s0,s1=s1);giro_di(g,[(sc,yb),(0,ys)],mat,c*.97,du=du,dv=du,gobbe=gob,**k);cordone(g,ys,.27,c=cq,**k) if cord else None;giro_di(g,[(0,ys),(0,yt-(.02 if becc else 0))],mat,c,du=du,dv=du,gobbe=gob,**k)
    if becc:beccatelli(g,yt,becc,hb,pb,c=cq,ha=ha,**k)
    giro_di(g,[(becc,yt),(becc,yt+hp)],mat,c*1.03,du=du,dv=1.,**k);giro_di(g,[(becc,yt+hp),(becc-sp,yt+hp)],'conci',cq,du=2.6,**k);giro_di(g,[(becc-sp,yt+hp),(becc-sp,yt),(becc-sp-ronda,yt)],'lastre',cq*.8,du=2.6,dv=2.,**k);merli(g,yt+hp,becc,wm,qm,hm,sp,mat,c*1.05,rotti,tm,fessure=fess,**k)
    if cant and not g.to:cantoni(g,yb,ys-.2,sc,0.,c=cq);cantoni(g,ys+.3,yt-((hb+ha) if becc else .1),c=cq)
    if g.ch:piano(g,yt+.02,'lastre',cq*.8,-sp+.1)
def bifora(w=1.7,h=2.7,c=CQ,luce=True,tel='#6b5a45',m='conci',b=.30,e=.20,archi=2):  # finestra ad archetti con colonnina, in rilievo sul muro: da usare dentro g.su(...)
    pian([-w/2,0,.02],[w,0,0],[0,h,0],VETRO,col(tel),nu=1,nv=1,uv=(0,0,1,1),x=rnd(.02,.98)) if luce else nero([[[-w/2,0,.02],[w/2,0,.02],[w/2,h,.02],[-w/2,h,.02]]])
    with fr(0,0,e):
        for i in range(archi):a=-w/2+i*w/archi;arco(a,a+w/archi,h,w/archi*.52,e,m,c,6)
    scat([((s*(w/2+b/2),h/2+.02,e/2),(b,h+.04,e),0) for s in(-1,1)]+[((0,h+.16,e*.6),(w+2*b+.1,.30,e*1.2),0),((0,-.14,e*.75),(w+2*b+.2,.26,e*1.5),0)],m,c*1.04,'fdsab')
    for i in range(1,archi):q=-w/2+i*w/archi;tubo([[q,0,e*.5],[q,h-w/archi*.56,e*.5]],.075,m,c*1.1,6);box([q,h-w/archi*.5,e*.5],[.24,.16,.22],m,c*1.1,f='xXyZ')
def garitta(x,y,z,r=.95,h=2.5,ry=0.,c=PC,cq=CQ,men=1.6):  # casotto della sentinella, tondo, su mensola rovescia e con cupolino
    g=cerchio(x,z,r,12);giro_di(g,[(-r*.82,y-men),(-r*.45,y-men*.55),(-.12,y-.25),(0,y)],'conci',cq*.92,dv=9);cordone(g,y,.10,c=cq,n=3);giro_di(g,[(0,y),(0,y+h)],'mura',c*1.05,dv=1.3);cordone(g,y+h,.12,c=cq,n=3);giro_di(g,[(.10,y+h+.1),(-r*.35,y+h+r*.62),(-r*.92,y+h+r*.98)],'conci',cq,dv=.8);sfera([x,y+h+r*1.08,z],.14,'conci',cq,6,4)
    for k in range(3):
        with g.su(g.L*(k/3-.17+ry/6.283),y+1.05):nero([[[-.10,0,.02],[.10,0,.02],[.10,.85,.02],[-.10,.85,.02]]])
def edera(g,s0,s1,y0,y1,o=0.,sc=0.,ys=None,den=1.):  # rampicante: macchia scura aderente al muro e, sopra, ciuffi veri che ne strappano il bordo
    nu,nv=max(4,round((s1-s0)/.5)),max(4,round((y1-y0)/.55));s=np.linspace(s0,s1,nu+1);v=np.linspace(0,1,nv+1)[:,None];Y=y0+(y1-y0)*v+0*s;T=lambda s:np.clip(s,0,g.L-1e-6) if not g.to else s
    def fitto(s,Y):  # quanto e' fitta la foglia: piena in basso al centro, a lingue verso l'alto
        a=np.abs((s-(s0+s1)/2)/((s1-s0)/2));v=(Y-y0)/(y1-y0);return den*1.0-a**2*.75-v*.72+(vn3(s*.55,Y*.16,0*s+s0)-.5)*1.25+(vn3(s*1.5,Y*1.1,0*s+s0)-.5)*.75
    of=lambda Yy:o+(sc*np.clip((ys-Yy)/max(ys-y0,.1),0,1) if ys else 0.);k=fitto(s,Y);ks,ky=(fitto(s+.05,Y)-k)/.05,(fitto(s,Y+.05)-k)/.05;z_=np.where(k<.16,(.16-k)/np.maximum(ks*ks+ky*ky,.05),0);s=s+np.clip(z_*ks,-.27,.27);Y=Y+np.clip(z_*ky,-.3,.3);pr=np.clip(k*1.6,0,1)**.5;n1=vn3(s*2.3,Y*2.3,0*Y+3);q=g.at(T(s),of(Y)+.02+pr*(.10+.26*n1));P=np.stack([q[...,0],Y,q[...,1]],-1);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3));kk=(k[:-1,:-1]+k[1:,1:]+k[1:,:-1]+k[:-1,1:]).ravel()/4>.16
    if kk.any():add(P.reshape(-1,3),N,np.stack([s/2.2,Y/2.2],-1).reshape(-1,2),griglia(nu,nv)[np.repeat(kk,2)],(np.array([.050,.078,.030])*(.55+.7*n1[...,None])).reshape(-1,3),'sottobosco')
    for i in range(int((s1-s0)*(y1-y0)*.55)):
        a,y=rnd(s1,s0),rnd(y1,y0);f=float(fitto(np.array(a),np.array(y)))
        if f>.02:h=rnd(1.5,.7)*(.8+.5*min(f,1));p=g.at(T(np.array(a)),of(y)+.12+.15*min(f,1));albero(float(p[0]),y-h*.45,float(p[1]),pick(['macchia','macchia2','cespo','macchia2']),h)
def faretti(l,k=3.2):  # luce calda dal basso sulle mura
    for x,y,z in l:lampada([x,y,z],k)
# ───────── castello grande sopra il paese
ALTO=[(-88,-169),(-68,-150),(-43,-153),(-37,-176),(-48,-198),(-80,-198)];BASSO=[(-43,-153),(-20,-160),(-16,-180),(-34,-197),(-48,-198)];CC0=(-52.,-175.)
def _pol(P,x,z):  # distanza con segno da un poligono (negativa dentro)
    P=np.array(P,float);d=np.full(np.shape(x),1e9);s=np.ones(np.shape(x));n=len(P)
    for i in range(n):
        a,b=P[i],P[(i+1)%n];ex,ez=b-a;wx,wz=x-a[0],z-a[1];t=np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez),0,1);d=np.minimum(d,np.hypot(wx-ex*t,wz-ez*t));c=(z>=a[1])!=(z>=b[1]);xi=a[0]+(z-a[1])/np.where(ez==0,1e-9,ez)*ex;s=np.where(c&(x<xi),-s,s)
    return d*s
def _dcast(x,z):
    d=np.minimum(_pol(ALTO,x,z),_pol(BASSO,x,z))
    for a,b,r in((-88,-169,5.2),(-68,-150,6.6),(-43,-153,5.2),(-20,-160,7.2),(-16,-180,4.)):d=np.minimum(d,np.hypot(x-a,z-b)-r)
    return d
def _iso(d,th):  # curva a distanza d dalle mura, per angolo visto dal centro
    lo,hi=np.zeros_like(th),np.full_like(th,90.);d=np.broadcast_to(np.asarray(d,float),th.shape)
    for _ in range(40):m=(lo+hi)/2;f=_dcast(CC0[0]+np.cos(th)*m,CC0[1]+np.sin(th)*m)>d;hi=np.where(f,m,hi);lo=np.where(f,lo,m)
    return CC0[0]+np.cos(th)*hi,CC0[1]+np.sin(th)*hi
ANC=[(-90,-172,80.),(-84,-160,80.5),(-68,-145,81.),(-55,-150,81.5),(-44,-150,79.),(-36,-154,73.5),(-20,-154,71.5),(-13,-164,70.5),(-12,-181,71.),(-32,-199,74.),(-48,-202,77.),(-80,-202,86.),(-92,-186,85.)]
def _ypiede(x,z):A=np.array(ANC);w=1/(np.hypot(np.asarray(x,float)[...,None]-A[:,0],np.asarray(z,float)[...,None]-A[:,1])**2+6)**1.6;return (w*A[:,2]).sum(-1)/w.sum(-1)
def sperone():  # la rocca nasce da uno sperone: gonna di terreno e roccia attorno alle mura, poi scansioni di falesia sul davanti
    n=112;th=np.linspace(0,2*math.pi,n+1);D=[-3.,-.4,.9,2.1,3.5,5.1,7.,9.2,12.,15.5,20.,25.];fx,fz=_iso(9.,th);yf=_ypiede(*_iso(.5,th));dy=np.maximum(yf-suolo(fx,fz),0);W_=np.clip(2.6+.62*dy,3.,17.);X=[];Y=[];Z=[]
    for d in D:
        x,z=_iso(d,th);h=suolo(x,z);u=np.clip(d/W_,0,1);k=1-u**.82;y=h+(yf-h)*k+(fb3(x*.21,0*x+2,z*.21,3)-.5)*3.2*np.clip(dy/6,0,1)*np.clip(d/2.5,0,1)*np.clip((D[-1]-d)/9,0,1);y=np.where(yf>h+.3,np.maximum(y,h+.15 if d<19 else h-9),h-.8);X.append(x);Y.append(y);Z.append(z)
    X,Y,Z=map(np.array,(X,Y,Z));P=np.stack([X,Y,Z],-1);P[:,-1]=P[:,0];dU=np.gradient(P,axis=1);dV=np.gradient(P,axis=0);N=np.cross(dU.reshape(-1,3),dV.reshape(-1,3));N*=np.sign(N[:,1:2]+1e-9);F=griglia(n,len(D)-1);p=P.reshape(-1,3);f=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]).sum(0);S_=np.r_[0,np.cumsum(np.hypot(np.diff(X[5]),np.diff(Z[5])))];V=np.cumsum(np.r_[np.zeros((1,n+1)),np.linalg.norm(np.diff(P,axis=0),axis=2)],0);V=sum(np.c_[np.roll(V[:,:-1],k,1),np.roll(V[:,:-1],k,1)[:,:1]]*w for k,w in((-9,.08),(-6,.13),(-3,.18),(0,.22),(3,.18),(6,.13),(9,.08)))
    with gruppo('colline'):add(p,N,np.stack([np.broadcast_to(S_,X.shape),V],-1).reshape(-1,2)/8.,F if f[1]>0 else F[:,::-1],[.5,.5,.5],TERRA)
    _suo.clear();t=np.radians(np.linspace(214,-34,72));g=Giro(np.stack(_iso(1.4,t),1),False,True);q=g.at(g.s,0*g.s);yt=lambda s:_ypiede(*g.at(s,0*s).T)+.3+2.0*(vn(s*.16,0*s+3)-.5)+1.3*(vn(s*.5,0*s+9)-.5);L=g.L
    yb=lambda s,o=7.:suolo(*g.at(s,0*s+o).T)-2.6
    for a,b,tag,dav,die,sp in((.10,.42,'falesia2',5.2,-2.4,False),(.36,.80,'falesia1',5.0,-2.2,True),(.74,1.,'falesia2',4.6,-2.6,True)):rupe(g,a*L,b*L,tag,yt,yb,dav,die,sp,capi=4.)
    for a,b,tag,dav,die,sp,k in((.24,.44,'falesia2',9.4,2.2,True,.55),(.47,.64,'falesia2',8.6,1.6,False,.50)):rupe(g,a*L,b*L,tag,lambda s:lerp(yb(s,8.),yt(s),k)+1.6*(vn(s*.22,0*s+5)-.5),lambda s:yb(s,11.),dav,die,sp,capi=5.)
    return g
def castello_grande():
    gs=sperone();c,cq=PC,CQ;A,B,C_,D,E,F_=ALTO;_,G_,H_,I_,_=BASSO
    with patina(vecchia(lambda x,z:_ypiede(x,z)-.5,1.,1.)):
        # cortine del recinto alto
        g=Giro([A,B],False);cinta(g,70,87.5,96.,2.4,c,cq,becc=.7,s0=4.,s1=g.L-5.);[_su(g,s,90.4,lambda:feritoia(c=cq,croce=i%2==0)) for i,s in enumerate((8.6,13.2,18.))]
        with g.su(13.4,96.5,.75): # bertesca: cassetta sporgente sopra la porticina di soccorso
            _bertesca(c,cq)
        for p,q in((D,E),(E,F_),(F_,A)):g=Giro([p,q],False);cinta(g,70 if p is D else 78,87.,95.6,1.4,c,cq,s0=0.,s1=g.L,du=2.6,cant=False,gob=0.)
        g=Giro([C_,D],False);cinta(g,70,87.,96.,1.6,c,cq,s0=3.,s1=g.L,du=2.);[_su(g,s,90,lambda:feritoia(c=cq)) for s in(8,13.5,19)]
        palazzo_alto(B,C_,c,cq)
        # recinto basso
        g=Giro([C_,G_],False);cinta(g,60,76.6,85.4,2.2,c*1.02,cq,s0=3.4,s1=g.L-5.5,rotti=.16,wm=1.5);portone_alto(g,12.6,c,cq)
        g=Giro([G_,H_],False);cinta(g,58,76.,84.8,2.2,c*.98,cq,s0=5.5,s1=g.L-2.4,rotti=.25,wm=1.5);[_su(g,s,79.2,lambda:feritoia(c=cq)) for s in(9.,14.)]
        for p,q in((H_,I_),(I_,E)):g=Giro([p,q],False);cinta(g,62,76.,84.6,1.2,c,cq,s0=0.,s1=g.L,du=2.8,cant=False,gob=0.)
        # torri
        g=quadro(-88,-169,8.6,8.6,.38);cinta(g,66,87.5,103.4,2.0,c*.95,cq,becc=.85,pb=1.45,hm=1.5,wm=1.45,qm=.95);[_su(g,g.s[k]+4.3,y,f) for k,y,f in((0,91.,lambda:feritoia(c=cq)),(0,97.4,lambda:bifora(1.3,2.1,cq)),(1,90.4,lambda:feritoia(c=cq)),(1,96.6,lambda:feritoia(c=cq)),(3,92.,lambda:feritoia(c=cq)))]
        g=cerchio(-68,-150,6.2,28);cinta(g,58,87.5,102.6,3.0,c*1.04,cq,becc=.95,pb=1.42,hm=1.55,wm=1.5,qm=.95,hb=1.8,rotti=.05);[_su(g,g.L*f,y,q) for f,y,q in((.97,92.,lambda:feritoia(c=cq,croce=True)),(.13,93.4,lambda:feritoia(c=cq)),(.03,96.2,lambda:bifora(1.2,2.,cq)),(.85,94.6,lambda:feritoia(c=cq)),(.02,88.9,lambda:cannoniera(1.,.95,c=cq)),(.17,88.9,lambda:cannoniera(1.,.95,c=cq)),(.86,88.9,lambda:cannoniera(1.,.95,c=cq)))]
        torre_tetto(-43,-153,c,cq)
        g=cerchio(-20,-160,6.8,28);cinta(g,56,77.2,83.,2.6,c,cq,hp=1.2,hm=1.05,wm=2.5,qm=1.1,sp=1.5,ronda=5.,rotti=.1,fess=0.);cordone(g,82.6,.2,c=cq);[_su(g,g.L*f,78.6,lambda:cannoniera(1.15,1.,c=cq)) for f in(.93,.06,.19,.31)];garitta(-20+6.8*math.cos(-.35),83.4,-160+6.8*math.sin(1.1)*.9,1.05,2.7)
        torre_rotta(-16,-180,c,cq)
        mastio(-66,-182,c,cq);cappella(-29.5,-178.5,75.,c,cq)
        # cortili
        for p,y,m,k in((ALTO,85.,'ciottoli',.36),(BASSO,74.6,'terra',.30)):piano(Giro(p),y,m,[k,k*.93,k*.8])
    _suo.clear()
    with patina(vecchia(lambda x,z:suolo(x,z,True)-.3,1.,2.)):scala_castello(c,cq)
    for i in range(70):  # massi caduti e affioranti sullo scoscendimento
        a=math.radians(rnd(205,-25));d=rnd(22.,5.);x,z=_iso(d,np.array([a]));x,z=float(x[0]),float(z[0]);r=rnd(1.,.35)**2*2.4+.35
        if not(-33<x<-13 and -150<z<-140):ROCCE.append([x,float(suolo(x,z,True))-r*.25,z,r])
    # verde: cipressi e pini nei cortili, cespugli e macchia fra le rocce, rampicanti
    g=cerchio(-68,-150,6.2,28);edera(g,g.L*.10,g.L*.30,77.5,90,0.,3.0*.36,87.5);g=Giro([C_,G_],False);edera(g,17.5,24.,70,83.4,.0,.8,76.6);g=Giro([A,B],False);edera(g,5.,9.6,78.5,91.,.0,1.15,87.5)
    for x,z,y,t,h in((-33.4,-164.,74.8,'cipresso',14.5),(-36.4,-166.5,74.8,'cipresso',16.),(-24.6,-187.,74.8,'cipresso',13.),(-24.5,-168.5,74.8,'ombrello',13.5),(-37.,-188.,74.8,'ombrello',15.),(-52.,-168.,85.,'cipresso',13.),(-49.4,-170.,85.,'cipresso',15.),(-44.,-190.,85.,'ombrello',14.),(-79.,-192.,85.,'leccio',9.),(-55.,-163.6,85.,'ulivo',5.)):albero(x,y,z,t,h)
    for i in range(96):
        a=math.radians(rnd(222,-42));d=rnd(11.5,1.2);x,z=_iso(d,np.array([a]));x,z=float(x[0]),float(z[0]);t=pick(['macchia','macchia2','cespo','cespo','macchia']);h=rnd(3.,1.3);albero(x,max(float(suolo(x,z)),0)-h*.30,z,t,h)
    faretti([(-80.5,80.5,-155.),(-73.,82.,-143.4),(-62.,82.4,-143.8),(-55.5,82.4,-146.),(-49.,81.8,-146.6),(-38.5,75.,-147.5),(-27.4,73.4,-150.4),(-15.,73.,-152.6)],3.6)
    faretti([(-72.,86.6,-172.5),(-59.4,86.6,-172.6)],4.2);faretti([(-66.,104.6,-171.5)],3.)
def _su(g,s,y,f,o=0.):
    with g.su(s,y,o):f()
def _bertesca(c,cq,w=2.2,h=2.6,sp=1.1):
    scat([((s*w*.36,-.55,sp*.42),(.3,.5,sp*.84),0) for s in(-1,0,1)]+[((s*w*.36,-1.,sp*.25),(.3,.42,sp*.5),0) for s in(-1,0,1)],'conci',cq,'fdsb');scat([((0,h/2-.3,sp/2),(w,h,sp),0)],'mura',c*1.06,'fdsb');scat([((0,h-.26,sp/2),(w+.24,.16,sp+.24),0)],'conci',cq,'fdsab');esa([[[-w/2-.1,h-.18,sp+.1],[w/2+.1,h-.18,sp+.1],[w/2+.1,h-.18,0],[-w/2-.1,h-.18,0],[-w/2-.1,h+.1,sp*.6],[w/2+.1,h+.1,sp*.6],[w/2+.1,h+.7,0],[-w/2-.1,h+.7,0]]],'ardesia',col('#8b9096'),'fads');nero([[[-.08,.4,sp+.012],[.08,.4,sp+.012],[.08,1.5,sp+.012],[-.08,1.5,sp+.012]]])
def palazzo_alto(B,C_,c,cq):  # corpo residenziale a filo delle mura: contrafforti, bifore, loggia, cornicione, tetto d'ardesia
    g=Giro([B,C_],False);L=g.L;s0,s1=5.2,L-3.6;giro_di(g,[(2.8,62),(0,88.)],'mura',c*.98,du=1.3,dv=1.3,gobbe=.08,s0=s0-1,s1=s1+1);cordone(g,88.,.30,c=cq,s0=s0-1,s1=s1+1);giro_di(g,[(0,88.),(0,92.)],'mura',c*1.03,du=1.3,dv=1.3,gobbe=.05,s0=s0-1,s1=s1+1)
    V=[]
    for s in np.linspace(s0+1.2,s1-1.2,4): # contrafforti
        o=lambda y:2.8*(88-y)/26;V.append([_pt(g,s-.95,o(74)+2.4,74),_pt(g,s+.95,o(74)+2.4,74),_pt(g,s+.95,o(74)-.4,74),_pt(g,s-.95,o(74)-.4,74),_pt(g,s-.75,o(86.6)+.75,86.6),_pt(g,s+.75,o(86.6)+.75,86.6),_pt(g,s+.75,-.3,86.6),_pt(g,s-.75,-.3,86.6)]);V.append([*V[-1][4:],_pt(g,s-.75,.10,87.6),_pt(g,s+.75,.10,87.6),_pt(g,s+.75,-.3,87.6),_pt(g,s-.75,-.3,87.6)])
    esa(V,'conci',cq*.82,'fdsa');w=s1-s0;sm=(s0+s1)/2;ci=np.array([.52,.40,.265])
    with g.su(sm,0.):
        x0=-w/2;lo=(x0+1.3,x0+1.3+4*2.05);fi=[(x0+w*(i+.5)/5-.85,x0+w*(i+.5)/5+.85,93.3,96.2) for i in range(5)];al=[(q-.6,q+.6,99.,101.2) for q in(lo[1]+1.9,lo[1]+4.3)]
        muro(w,103.6,[(*lo,98.3,101.9)]+fi+al,'scrostato',ci,passo=1.15,y0=92.,sp=lambda X,Y:np.clip(.55*np.exp(-(103.6-Y)/.8)+.5*np.exp(-(Y-92)/.9),0,1))
        for a,b,p,q in fi:
            spalle(a,b,p,q,.42,'conci',cq);vetro(a,b,p,q,-.36,0,'#5b4a36');arco(a,(a+b)/2,q,.55,.30,'conci',cq,6);arco((a+b)/2,b,q,.55,.30,'conci',cq,6);tubo([[(a+b)/2,p,-.14],[(a+b)/2,q-.6,-.14]],.085,'conci',cq*1.1,7);box([(a+b)/2,q-.55,-.14],[.28,.16,.28],'conci',cq*1.1,f='xXyZ');scat([((s*.5*(b-a)+s*.15+(a+b)/2,(p+q)/2,.05),(.30,q-p,.10),0) for s in(-1,1)]+[(((a+b)/2,q+.17,.07),(b-a+.7,.34,.14),0),(((a+b)/2,p-.12,.10),(b-a+.7,.24,.2),0)],'conci',cq*1.05,'fdsab')
        for a,b,p,q in al:spalle(a,b,p,q,.3,'conci',cq);vetro(a,b,p,q,-.26,0,'#5b4a36');scat([(((a+b)/2,q+.12,.04),(b-a+.5,.24,.1),0),(((a+b)/2,p-.10,.08),(b-a+.5,.2,.18),0)],'conci',cq,'fdsab');anta(a,p,q,-.6,.1,'#3d5a44');anta(b,p,q,.6,-.1,'#3d5a44')
        a,b=lo;spalle(a,b,98.3,101.9,2.6,'intonaco',ci*1.1);pian([a,98.3,-2.6],[b-a,0,0],[0,3.6,0],'intonaco',ci*1.15,sub=1.2)
        for i in range(4):arco(a+i*2.05,a+(i+1)*2.05,101.9,.92,.34,'conci',cq*1.05,8)
        for i in range(5):q=a+i*2.05;tubo([[q,98.3,-.17],[q,98.55,-.17],[q,98.6,-.17],[q,100.75,-.17],[q,100.8,-.17],[q,101.05,-.17]],[.24,.24,.15,.135,.22,.25],'conci',cq*1.15,9)
        for i in range(3):box([a+(i+.5)*(b-a)/3,98.75,-.17],[(b-a)/3-.02,.12,.18],'conci',cq*1.1)
        scat([((a+(i+.5)*.41,98.5,-.17),(.12,.42,.12),0) for i in range(int((b-a)/.41))],'conci',cq*1.1,'fds')
        for y,h,o in((97.6,.34,.12),(92.05,.22,.08)):box([0,y,o/2],[w+.1,h,o],'conci',cq*1.05,f='xXyYZ',sub=3)
        scat([((x0+(i+.5)*w/19,103.25,.28),(.26,.5,.56),0) for i in range(19)],'conci',cq,'fdsb');box([0,103.7,.34],[w+.7,.34,.78],'conci',cq*1.05,f='xXyYZ',sub=3)
        for s,m_ in((-1,None),(1,None)):
            with fr(s*w/2,0,-4.9,ry=s*math.pi/2):muro(9.8,103.6,[(-.5,.5,99.,101.)],'scrostato',ci,passo=2.,y0=86.);vetro(-.5,.5,99.,101.,-.1,0,'#5b4a36')
        with fr(0,0,-9.8,ry=math.pi):muro(w,103.6,[],'scrostato',ci,passo=3.,y0=85.)
        padiglione(w,9.8,103.85,4.7,('ardesia',col('#a9afb4',.62)),.62);camino(-w*.26,-3.2,105.4,2.6);camino(w*.30,-5.6,105.2,2.4)
        lampada([(a+b)/2,101.2,-1.3],1.5);lampada([a+1.2,101.2,-1.3],.9);lampada([b-1.2,101.2,-1.3],.9)
def torre_tetto(x,z,c,cq):  # torre quadra abitata, col tetto a padiglione in ardesia
    g=quadro(x,z,8.2,8.2,-.12);cinta_=dict(c=c*.98,cq=cq);giro_di(g,[(2.6,56),(0,86.5)],'mura',c*.97,gobbe=.08);cordone(g,86.5,.3,c=cq);giro_di(g,[(0,86.5),(0,103.)],'mura',c,gobbe=.06);cantoni(g,56,86.3,2.6,0,c=cq);cantoni(g,86.8,103.,c=cq);cordone(g,97.6,.18,c=cq);beccatelli(g,104.3,.6,1.1,1.3,c=cq,ha=.6);giro_di(g,[(.6,104.3),(.6,106.4)],'mura',c*1.05,du=1.4,dv=1.1)
    for k in range(4):
        for q in(1.7,4.1,6.5):_su(g,g.s[k]+q,104.75,lambda:_oculo(.62,1.15)) if k!=2 else None
        for y,f in((90.5,lambda:feritoia(c=cq)),(98.8,lambda:bifora(1.5,2.3,cq))):_su(g,g.s[k]+4.1,y,f) if k!=2 else None
    n=g.p-np.array([x,z]);e=1.32
    for i in range(4):
        a,b=np.array([x,z])+n[i]*e,np.array([x,z])+n[(i+1)%4]*e;tri([a[0],106.3,a[1]],[b[0],106.3,b[1]],[x,111.2,z],'ardesia',col('#a4aab0',.62));giro_di(Giro([a,b],False),[(0,106.05),(0,106.34)],'conci',cq*.8,du=9)
    rod([x,111.,z],[x,113.4,z],.05);sfera([x,111.4,z],.2,'ruggine',col('#7d6a40'),7,5)
def _oculo(w,h,luce=True):pian([-w/2,0,.02],[w,0,0],[0,h,0],VETRO,col('#4b3d2e'),nu=1,nv=1,uv=(0,0,1,1),x=rnd(.02,.98));scat([((s*(w/2+.1),h/2,.06),(.2,h,.12),0) for s in(-1,1)]+[((0,h+.1,.06),(w+.4,.2,.14),0),((0,-.08,.08),(w+.4,.16,.18),0)],'conci',CQ,'fdsab')
def torre_rotta(x,z,c,cq,a=6.6,ry=-.25,yg=71.,h=10.,su=6.):  # torre in rovina: la cima e' crollata a scalare, dentro si vede il vuoto
    yb=yg-su-9.;ys=yg+su;yc=yg+h+4.6;g=quadro(x,z,a,a,ry);giro_di(g,[(1.9,yb),(0,ys)],'mura',c*.92,gobbe=.12);cordone(g,ys,.24,c=cq*.9);cima=lambda s:yc+3.6*np.abs(np.sin(s/g.L*math.pi+.5))+2.1*(vn(s*.55,0*s+4)-.5)+1.4*(vn(s*1.7,0*s+8)-.5);giro_di(g,[(0,ys),(0,cima)],'mura',c*.92,du=.7,gobbe=.12);giro_di(g,[(0,cima),(-1.1,lambda s:cima(s)-.35)],'mura',c*.8,du=.7);gi=Giro(quadro(x,z,a-2.2,a-2.2,ry).p[::-1]);giro_di(gi,[(0,yc-7.),(0,lambda s:cima(np.interp((gi.L-s)/gi.L*4,[0,1,2,3,4],[g.s[k] for k in(3,2,1,0,0)]) if False else 0*s)-.3-.6*vn(s*.9,0*s+2))],'mura',c*.62,du=1.);cantoni(g,yb,ys-.2,1.9,0,c=cq*.95);cantoni(g,ys+.3,yc-.4,c=cq*.95);piano(gi,yc-6.,'terra',[.2,.19,.15])
    for k,y in((0,ys+3.),(1,ys+2.6)):_su(g,g.s[k]+a/2,y,lambda:feritoia(c=cq*.9))
    edera(g,g.s[0]+.2,g.s[0]+a*.75,yg-2.,yc-1.4,0.,.9,ys);edera(g,g.s[1]+a*.15,g.s[1]+a-.1,yg-2.,yc-.2,0.,.9,ys);albero(x+.6,yc-1.,z+.4,'cespo',2.4);albero(x-1.4,yc+.6,z-.6,'macchia',2.)
def mastio(x,z,c,cq):  # la torre maestra: 34 metri, due ordini di bifore, beccatelli profondi, torretta della scala e bandiera
    cc=c*np.array([1.05,1.02,.97]);g=quadro(x,z,12.4,12.4,.14);cinta(g,80,91.,123.,1.3,cc,cq,becc=1.15,hb=2.3,pb=1.62,ha=.95,hp=1.15,hm=1.75,wm=1.62,qm=1.05,sp=.75,tm='coda',rotti=.03,gob=.08,du=1.25);cordone(g,101.2,.2,c=cq);cordone(g,112.6,.2,c=cq)
    for k in(0,1,3):
        a=g.s[k];_su(g,a+3.7,106.4,lambda:bifora(1.9,3.,cq));_su(g,a+8.7,106.4,lambda:bifora(1.9,3.,cq));_su(g,a+6.2,102.6,lambda:feritoia(c=cq,croce=True));_su(g,a+6.2,96.4,lambda:bifora(1.7,2.6,cq));_su(g,a+2.6,94.6,lambda:feritoia(c=cq));_su(g,a+9.8,94.6,lambda:feritoia(c=cq));_su(g,a+6.2,115.,lambda:_oculo(.8,1.3));_su(g,a+2.6,114.8,lambda:feritoia(c=cq,h=1.2));_su(g,a+9.8,114.8,lambda:feritoia(c=cq,h=1.2));_buche(g,a,a+g.l[k],92.4,118.,c)
    with g.su(g.s[0]+6.2,110.1,0.):pian([-.95,0,.10],[1.9,0,0],[0,2.2,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=(0,.5,.5,1)) if 'particolari' in S else None
    t=cerchio(x-3.6,z-3.4,2.5,16);cinta(t,122.,124.4,130.6,.2,cc,cq,becc=.45,hb=.9,pb=1.1,ha=.5,hp=.7,hm=1.,wm=.95,qm=.7,sp=.4,cord=False,rotti=0.);_su(t,t.L*.95,126.4,lambda:feritoia(c=cq,h=1.2));_su(t,t.L*.2,127.,lambda:feritoia(c=cq,h=1.2));_su(t,t.L*.75,127.,lambda:feritoia(c=cq,h=1.2))
    rod([x-3.6,130.4,z-3.4],[x-3.6,140.6,z-3.4],.085,'assi',col('#cfc8b8'),6);sfera([x-3.6,140.7,z-3.4],.18,'ruggine',col('#a08038'),7,5);BANDIERE.append((x-3.6,140.2,z-3.4,3.6,0))
def _buche(g,s0,s1,y0,y1,c,p=(2.3,1.9)):  # buche pontaie: i fori lasciati dalle impalcature
    F=[]
    for j,y in enumerate(np.arange(y0,y1,p[1])):
        for s in np.arange(s0+1.1+(j%2)*.7,s1-.8,p[0]):
            if _rr.random()<.22:continue
            s=s+rnd(.15,-.15);w=.11;F.append([_pt(g,s-w,.02,y),_pt(g,s+w,.02,y),_pt(g,s+w,.02,y+.24),_pt(g,s-w,.02,y+.24)])
    if F:nero(F,(.03,.027,.022))
BANDIERE=[]  # x, y della cima, z, altezza del telo, tipo (0 croce di Genova, 1 tricolore, 2 fiamma rossa)
def cappella(x,z,y,c,cq):  # cappella del castello col campaniletto a vela
    w,L,h=7.4,11.5,10.2;k=np.array([.56,.50,.40]);t=('ardesia',col('#a9afb4',.62))
    with fr(x,y,z,ry=.16):
        with fr(0,0,L/2):
            muro(w,h,[(-1.,1.,0,3.2)],'scrostato',k,passo=1.4);pian([-1.,0,-.3],[2.,0,0],[0,3.2,0],'portone',col('#6a4528'),nu=1,nv=1,uv=(0,0,1,1));spalle(-1.,1.,0,3.2,.3,'conci',cq,False);arco(-1.,1.,3.2,1.,.3,'conci',cq);tri([-w/2,h,0],[w/2,h,0],[0,h+2.9,0],'scrostato',k)
            q=np.linspace(0,2*math.pi,15)[:-1];add(np.r_[[[0,h-2.2,.02]],np.stack([np.cos(q)*.95,h-2.2+np.sin(q)*.95,0*q+.02],1)],[0,0,1],np.r_[[[4.5,.5]],np.stack([4.5+np.cos(q)*.5,.5+np.sin(q)*.5],1)],[[0,1+i,1+(i+1)%14] for i in range(14)],col('#6b5a45'),VETRO,.4);esa([[[*(np.array([math.cos(a),math.sin(a)])*.95+[0,h-2.2]),.14],[*(np.array([math.cos(b),math.sin(b)])*.95+[0,h-2.2]),.14],[*(np.array([math.cos(b),math.sin(b)])*.95+[0,h-2.2]),0],[*(np.array([math.cos(a),math.sin(a)])*.95+[0,h-2.2]),0],[*(np.array([math.cos(a),math.sin(a)])*1.25+[0,h-2.2]),.14],[*(np.array([math.cos(b),math.sin(b)])*1.25+[0,h-2.2]),.14],[*(np.array([math.cos(b),math.sin(b)])*1.25+[0,h-2.2]),0],[*(np.array([math.cos(a),math.sin(a)])*1.25+[0,h-2.2]),0]] for a,b in zip(q,np.r_[q[1:],q[:1]+2*math.pi])],'conci',cq*1.1,'fab')
            for s in(-1,1):A=np.array([s*(w/2+.3),h-.24,.12]);d=np.array([0,h+2.9,.12])-A;pian(A if s<0 else A+d,d if s<0 else -d,[0,.34,0],'conci',cq,sub=9)
            # vela con due campane
            b=3.5;hv=5.4
            with fr(0,h+1.9,0):
                for zz,ry in((.0,0),(-.7,math.pi)):
                    with fr(0,0,zz,ry=ry):muro(b,hv-1.2,[(-1.25,-.2,1.5,3.6),(.2,1.25,1.5,3.6)],'scrostato',k,passo=1.4);[arco(u,v,3.6,.52,.35,'conci',cq,6) for u,v in((-1.25,-.2),(.2,1.25))];tri([-b/2,hv-1.2,0],[b/2,hv-1.2,0],[0,hv,0],'scrostato',k)
                for s in(-1,1):box([s*b/2,(hv-1.2)/2,-.35],[.02,hv-1.2,.7],'scrostato',k,f='X' if s>0 else 'x');A=np.array([s*(b/2+.16),hv-1.28,.14]);d=np.array([0,hv+.06,.14])-A;pian(A if s<0 else A+d,d if s<0 else -d,[0,0,-.98],'ardesia',t[1],sub=9)
                for u in(-.72,.72):tubo([[u,3.0,-.35],[u,2.72,-.35],[u,2.35,-.35],[u,2.2,-.35]],[.10,.22,.30,.36],'ruggine',col('#8a7440'),9)
                rod([0,hv,-.35],[0,hv+1.5,-.35],.045);rod([-.38,hv+1.02,-.35],[.38,hv+1.02,-.35],.04)
        for s in(-1,1):
            with fr(s*w/2,0,0,ry=s*math.pi/2):
                muro(L,h,[(q-.4,q+.4,5.4,7.6) for q in(-3.2,0,3.2)],'scrostato',k,passo=2.2);[(vetro(q-.4,q+.4,5.4,7.6,-.12,2,'#6b5a45'),spalle(q-.4,q+.4,5.4,7.6,.14,'conci',cq)) for q in(-3.2,0,3.2)]
            A=[s*(w/2+.35),h-.28,L/2+.2];pian(A if s>0 else [A[0],A[1],-L/2-.2],[0,0,-(L+.4)*s],[-s*(w/2+.35),3.2,0],'ardesia',t[1],sub=1.6)
        with fr(0,0,-L/2,ry=math.pi):muro(w,h,[],'scrostato',k,passo=3.);tri([-w/2,h,0],[w/2,h,0],[0,h+2.9,0],'scrostato',k)
def porta_arco(w,y,yt,yb,hw,hp,c,cq,prof=3.2,stemma=True,catene=True,sar=.32):
    """parete con porta ad arco nel piano z=0: conci a raggiera, saracinesca mezza calata, stemma e feritoie per le catene del ponte"""
    muro(w,yt,[(-hw,hw,y,y+hp)],'conci',np.asarray(c)*.9,passo=1.3,y0=yb);arco(-hw,hw,y+hp,hw,1.1,'conci',cq,10);spalle(-hw,hw,y,y+hp,prof,'conci',c*.8,False);nero([[[-hw,y,-prof],[hw,y,-prof],[hw,y+hp,-prof],[-hw,y+hp,-prof]]]);b=y+hp*sar;scat([((q,(b+y+hp)/2,-1.),(.09,y+hp-b,.09),0) for q in np.linspace(-hw+.25,hw-.25,7)]+[((0,q,-1.),(2*hw,.09,.09),0) for q in np.arange(b+.3,y+hp,.75)],'ruggine',col('#2a2723'),'fdsa');V=[];ys=y+hp-hw
    esa([[[q-.05,b-.28,-.98],[q+.05,b-.28,-.98],[q+.05,b-.28,-1.02],[q-.05,b-.28,-1.02],[q-.05,b,-.95],[q+.05,b,-.95],[q+.05,b,-1.05],[q-.05,b,-1.05]] for q in np.linspace(-hw+.25,hw-.25,7)],'ruggine',col('#2a2723'),'fds')
    for i in range(11):
        a,b_=math.pi*i/11,math.pi*(i+1)/11;f=lambda t,r:[-math.cos(t)*r,ys+math.sin(t)*r];h=.10 if i!=5 else .2;e=hw+.65;V.append([[*f(a,hw),h],[*f(b_,hw),h],[*f(b_,hw),0],[*f(a,hw),0],[*f(a,e),h],[*f(b_,e),h],[*f(b_,e),0],[*f(a,e),0]])
    esa(V,'conci',[cq*(.95+.25*_rr.random()) for _ in V],'fdsa');k=int((ys-y)/.57);h=(ys-y)/k;scat([((s_*(hw+(.33 if i%2 else .25)),y+(i+.5)*h,.05),(.66 if i%2 else .5,h-.02,.10),0) for s_ in(-1,1) for i in range(k)],'conci',cq*1.08,'fdsa')
    if catene:
        for s_ in(-1,1):nero([[[s_*(hw+1.15)-.12,y+hp+.6,.02],[s_*(hw+1.15)+.12,y+hp+.6,.02],[s_*(hw+1.15)+.12,y+hp+5.6,.02],[s_*(hw+1.15)-.12,y+hp+5.6,.02]]])
    if stemma:
        if 'particolari' in S:pian([-1.05,y+hp+1.4,.09],[2.1,0,0],[0,2.2,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=(0,.5,.5,1))
        scat([((0,y+hp+2.5,.03),(2.5,2.6,.10),0)],'conci',cq*1.1,'fdsa')
def scalata(P,w=1.7,m='conci',c=CQ,mp='mura',cp=PC,lati=(-1,1),base=None,ah=.25,par=.9,sp=.34,sc=.25,gob=.06,cop=True,corpo=None):
    """scala di pietra lungo una spezzata di punti (x,y,z): tratti in piano = pianerottoli; muri pieni sui lati voluti (1 = destra di chi cammina) fino al suolo"""
    P=np.array(P,float);T=[];Rr=[];base=base or (lambda x,z:suolo(x,z,True)-1.4)
    for a,b in zip(P,P[1:]):
        d=b[[0,2]]-a[[0,2]];l=float(np.hypot(*d));d/=l;n=np.array([-d[1],d[0]])*w/2;dy=b[1]-a[1];q=lambda t,s,y:[a[0]+d[0]*t+n[0]*s,y,a[2]+d[1]*t+n[1]*s]
        if abs(dy)<.05:T.append([q(-w/2,-1,a[1]),q(l+w/2,-1,a[1]),q(l+w/2,1,a[1]),q(-w/2,1,a[1])]);continue
        k=max(1,math.ceil(abs(dy)/ah));r=l/k
        for i in range(k):
            y0,y1=a[1]+dy*i/k,a[1]+dy*(i+1)/k;T.append([q(i*r,-1,y1),q((i+1)*r,-1,y1),q((i+1)*r,1,y1),q(i*r,1,y1)]);Rr.append([q(i*r,1,min(y0,y1)),q(i*r,-1,min(y0,y1)),q(i*r,-1,max(y0,y1)),q(i*r,1,max(y0,y1))] if dy>0 else [q(i*r,-1,min(y0,y1)),q(i*r,1,min(y0,y1)),q(i*r,1,max(y0,y1)),q(i*r,-1,max(y0,y1))])
    for F,k in((T,.86),(Rr,.62)):
        F=np.array(F);n=np.cross(F[:,1]-F[:,0],F[:,3]-F[:,0])
        if k>.8:F=F[:,::-1] if n[0,1]<0 else F;n=np.abs(n)
        i=np.arange(len(F))[:,None]*4;L=np.linalg.norm(F[:,1]-F[:,0],axis=1);H_=np.linalg.norm(F[:,3]-F[:,0],axis=1);U=np.stack([np.stack([0*L,0*L],1),np.stack([L,0*L],1),np.stack([L,H_],1),np.stack([0*L,H_],1)],1)/TS[m]+_rr.random((len(F),1,2))*5;add(F.reshape(-1,3),np.repeat(n,4,0),U.reshape(-1,2),np.concatenate([i+[0,1,2],i+[0,2,3]]),np.repeat(np.asarray(c)*k*(.86+.28*_rr.random((len(F),1))),4,0),m)
    for s_ in lati:
        Q=P if s_>0 else P[::-1];g=Giro(Q[:,[0,2]],False);Y=lambda s:np.interp(s,g.s,Q[:,1])+par;o=w/2;b=lambda s:np.minimum(base(*g.at(s,0*s+o+sc).T),Y(s)-par-.3);giro_di(g,[(o+sc,b),(o,Y)],mp,cp,du=1.25,dv=1.3,gobbe=gob);giro_di(g,[(o+sc+.5,b),(o+.22,lambda s:Y(s)-par-.55),(o-.1,lambda s:Y(s)-par-.35)],corpo[0],corpo[1],du=.8,dv=.8,gobbe=.42) if corpo else None;giro_di(g,[(o,Y),(o-sp,Y)],'conci',np.asarray(c)*1.05,du=2.4);giro_di(g,[(o-sp,Y),(o-sp,lambda s:Y(s)-par-.12)],mp,np.asarray(cp)*.95,du=2.4,dv=2.)
        if cop:
            for e in(0,-1):
                p=g.at(np.array(0. if e==0 else g.L-1e-4),o-sp/2);scat([((float(p[0]),float(Y(np.array(0. if e==0 else g.L)))+.18,float(p[1])),(sp+.16,.55,sp+.16),0)],'conci',np.asarray(c)*1.08)
def portone_alto(g,s,c,cq):  # corpo di guardia del castello: arco, stemma, piombatoio, ponticello sul salto
    with g.su(s,0.,0.):
        w,sp,y=8.6,3.0,73.2
        with fr(0,0,sp):porta_arco(w,y,89.4,60.,1.75,4.6,cq*.86,cq)
        gg=Giro([(-w/2,0),(-w/2,sp),(w/2,sp),(w/2,0)],False);giro_di(gg,[(1.4,60),(0,76.6)],'mura',c*.96,lati=[0,2]);giro_di(gg,[(0,76.6),(0,89.4)],'mura',c,lati=[0,2]);cantoni(gg,60,89.2,c=cq);beccatelli(gg,90.6,.8,1.5,1.45,c=cq);giro_di(gg,[(.8,90.6),(.8,91.5)],'mura',c*1.05);merli(gg,91.5,.8,1.4,.9,1.4,.6,'mura',c*1.05,.05,'tetto');pian([-w/2,90.4,sp],[w,0,0],[0,0,-sp-2],'lastre',cq*.8)
        for s_ in(-1,1):  # ponticello: due spallette con l'arcata
            x=s_*2.3
            with fr(x,0,sp+3.2,ry=s_*math.pi/2):muro(6.4,y+1.,[(-2.4,2.4,60.,y-.9)],'mura',c,passo=1.4,y0=62.);arco(-2.4,2.4,y-.9,2.3,4.6,'conci',cq*.9,9);scat([((0,y+1.05,-.2),(6.5,.14,.5),0)],'conci',cq*1.05,'fdsra')
            with fr(x-s_*.4,0,sp+3.2,ry=-s_*math.pi/2):pian([-3.2,y,0],[6.4,0,0],[0,1.,0],'mura',c)
        pian([-2.3,y,sp+6.4],[4.6,0,0],[0,0,-6.6],'lastre',cq*.8)
        lampada([0,y+3.6,1.2],1.2);lampada([-2.9,y+3.4,sp+1.1],.6);lampada([2.9,y+3.4,sp+1.1],.6)
def scala_castello(c,cq):  # dal ponticello si scende in due rampe lungo la roccia
    scalata([(-28.4,73.2,-148.6),(-28.1,73.2,-146.4),(-17.6,66.6,-146.6),(-16.4,66.6,-143.9),(-30.4,58.2,-143.6)],2.,c=cq,cp=c,sc=.8);scat([((-30.4,59.6,-142.4),(.8,2.8,.8),0),((-30.4,61.1,-142.4),(1.,.22,1.),0)],'conci',cq*1.05);lampada([-15.6,68.6,-145.2],.7);lampada([-30.6,61.6,-142.4],.6)
# ───────── mura che scendono al paese, con torri e porta
MURA_=[(-87.,-163.),(-83.6,-150.),(-82.,-132.),(-84.,-114.),(-84.,-97.),(-87.6,-83.)]
def mura_paese():
    c,cq=PC*np.array([1.03,1.,.95]),CQ;tw=[(-82.,-132.),(-84.,-114.),(-84.,-97.)];g=Giro(MURA_,False);gi=Giro(MURA_[::-1],False);n=round(g.L/2.35);p=g.L/n;sm=(np.arange(n)+.5)*p;q=g.at(sm,0*sm);gl=suolo(q[:,0],q[:,1]);w=np.convolve(np.pad(gl,2,'edge'),[.1,.2,.4,.2,.1],'valid')+5.5+.35*(vn(sm*.31,0*sm+2)-.5);w=np.minimum.accumulate(w);t_=1.25;yk=lambda s:np.interp(s,sm,w)-2.3;h=.95
    vicino=lambda x,z:min(math.hypot(x-a,z-b) for a,b in tw)
    giro_di(g,[(t_+.9,lambda s:suolo(*g.at(s,0*s+t_+.9).T)-1.6),(t_,yk)],'mura',c,du=p/2,dv=1.4,gobbe=.09);giro_di(gi,[(t_+.5,lambda s:suolo(*gi.at(s,0*s+t_+.5).T)-1.6),(t_,lambda s:yk(g.L-s))],'mura',c,du=p/2,dv=1.4,gobbe=.09);A=[];C=[];B=[];T=[];F=[]
    for i in range(n):
        a,b,y=i*p,(i+1)*p,float(w[i]);giro_di(g,[(t_,yk),(t_,y+h)],'mura',c,du=p/2,dv=1.4,gobbe=.09,s0=a+1e-4,s1=b-1e-4);giro_di(gi,[(t_,lambda s:yk(g.L-s)),(t_,y+h)],'mura',c,du=p/2,dv=1.4,gobbe=.09,s0=g.L-b+1e-4,s1=g.L-a-1e-4)
        for lato in(1,-1):  # parapetto e merlo: verso fuori e verso il paese
            o0,o1=t_*lato,(t_-.52)*lato;u,v=(a,b) if lato>0 else (b,a);e0,e1=o0+.02*lato,o1;K=lambda u,v,y0,y1,oa=e0,ob=e1:[_pt(g,u,oa,y0),_pt(g,v,oa,y0),_pt(g,v,ob,y0),_pt(g,u,ob,y0),_pt(g,u,oa,y1),_pt(g,v,oa,y1),_pt(g,v,ob,y1),_pt(g,u,ob,y1)];A.append(K(u,v,y-.7,y+h));C.append(c);r=_rr.random();hm=(1.35 if lato>0 else 1.15)*(1+.12*(_rr.random()-.5));lw=1.36+.12*(_rr.random()-.5);u,v=((a+b-lw)/2,(a+b+lw)/2) if lato>0 else ((a+b+lw)/2,(a+b-lw)/2);k=.88+.26*_rr.random()
            if r<.05:continue
            if r<.15:hm*=.35+.4*_rr.random()
            A.append(K(u,v,y+h-.05,y+h+hm,o0+.03*lato));C.append(c*k)
            if r>=.15:m=.05*lato*(1 if u<v else -1)*lato;B.append(K(u-m,v+m,y+h+hm,y+h+hm+.13,o0+.08*lato,o1-.05*lato))
            if r>.5:s=(a+b)/2;F.append([_pt(g,s-.07*(1 if u<v else -1),o0+.045*lato,y+h+.3),_pt(g,s+.07*(1 if u<v else -1),o0+.045*lato,y+h+.3),_pt(g,s+.07*(1 if u<v else -1),o0+.045*lato,y+h+hm*.78),_pt(g,s-.07*(1 if u<v else -1),o0+.045*lato,y+h+hm*.78)])
        dy=float(w[i]-w[i+1]) if i<n-1 else 0.;k=max(1,math.ceil(dy/.24));r=.30;e=b-(k-1)*r;L_=[(a,e,y)]+[(e+j*r,e+(j+1)*r,y-dy*(j+1)/k) for j in range(k-1)]
        for a0,b0,yy in L_:T.append([_pt(g,a0,-t_+.5,yy-1.),_pt(g,b0,-t_+.5,yy-1.),_pt(g,b0,t_-.5,yy-1.),_pt(g,a0,t_-.5,yy-1.),_pt(g,a0,-t_+.5,yy),_pt(g,b0,-t_+.5,yy),_pt(g,b0,t_-.5,yy),_pt(g,a0,t_-.5,yy)])
    T=np.array(T)[:,[3,2,1,0,7,6,5,4]];esa(A,'mura',C,'fdrsa');esa(B,'conci',cq,'fdrsa');esa(T,'lastre',cq*.8,'da');nero(F)
    for i in range(1,len(MURA_)-1):cordone(Giro([MURA_[i-1],MURA_[i]],False),0.,.01) if False else None
    # torri lungo la discesa: una coi beccatelli, una in rovina, una col tetto
    x,z=tw[0];gx=quadro(x,z,6.9,6.9,.05);y=float(suolo(x,z));yb=float(suolo(*gx.at(gx.s[:-1],0*gx.s[:-1]+1.).T).min())-2.;cinta(gx,yb,y+3.4,y+14.6,1.15,c*.97,cq,becc=.62,hb=1.25,pb=1.2,ha=.62,hm=1.35,wm=1.25,qm=.85,du=1.5,gob=.08,rotti=.1);[_su(gx,gx.s[k]+q,y+e,f) for k,q,e,f in((0,3.45,5.2,lambda:feritoia(c=cq)),(0,3.45,8.9,lambda:bifora(1.15,1.9,cq)),(1,2.1,6.4,lambda:feritoia(c=cq)),(1,4.8,9.2,lambda:bifora(1.05,1.7,cq,archi=1)))]
    torre_rotta(*tw[1],c*.96,cq,a=6.4,ry=-.08,yg=float(suolo(*tw[1])),h=9.6,su=5.)
    torre_colma(*tw[2],c,cq,ry=.03)
    porta_paese(c,cq)
def torre_colma(x,z,c,cq,a=6.8,ry=0.):  # torre di cinta coperta: tetto di coppi, finestrelle sotto la gronda
    g=quadro(x,z,a,a,ry);y=float(suolo(x,z));yb=float(suolo(*g.at(g.s[:-1],0*g.s[:-1]+1.).T).min())-2.;ys,yt=y+3.2,y+13.2;giro_di(g,[(1.1,yb),(0,ys)],'mura',c*.97,du=1.5,dv=1.4,gobbe=.08);cordone(g,ys,.24,c=cq);giro_di(g,[(0,ys),(0,yt)],'mura',c,du=1.5,dv=1.4,gobbe=.07);cantoni(g,yb,ys-.2,1.1,0,c=cq);cantoni(g,ys+.3,yt,c=cq);cordone(g,yt-2.7,.15,c=cq);cordone(g,yt,.2,c=cq,o=.05)
    for k in range(4):
        for q in(.24,.5,.76):_su(g,g.s[k]+a*q,yt-2.1,lambda:_oculo(.62,1.15)) if k!=2 else None
        _su(g,g.s[k]+a*.5,y+6.4,lambda:feritoia(c=cq)) if k!=2 else None
    n=(g.p-np.array([x,z]))*1.17;e=yt+.2
    for i in range(4):A,B=n[i]+[x,z],n[(i+1)%4]+[x,z];m_=(A+B)/2;tri([A[0],e,A[1]],[B[0],e,B[1]],[x,e+3.1,z],'coppi',col('#d8b79a',.72));giro_di(Giro([A,B],False),[(0,e-.22),(0,e+.02)],'assi',col('#5a4632'),du=9)
    pian([x-a*.6,e-.2,z+a*.6],[a*1.2,0,0],[0,0,-a*1.2],'assi',col('#5a4632'));sfera([x,e+3.2,z],.17,'coppi',col('#c79a78'),6,4);rod([x,e+3.2,z],[x,e+4.6,z],.04)
def porta_paese(c,cq):  # in basso: torrione tondo, cortina e porta ad arco verso il mare, terrazzino e scala che scende alle case
    a,b=np.array([-87.6,-82.2]),np.array([-75.4,-82.6]);y=35.4;g=Giro([a,b],False);cinta(g,28.,37.4,44.4,1.2,c,cq,s0=3.4,s1=g.L-1.2,du=1.5,cant=False,rotti=.12,gob=.08,wm=1.3,qm=.9)
    t=cerchio(*a,4.3,20);yg=float(suolo(*a));cinta(t,yg-5.5,yg+2.4,yg+9.8,1.3,c*.98,cq,becc=.6,hb=1.2,pb=1.2,ha=.6,hm=1.35,wm=1.25,qm=.85,du=1.4,gob=.07);[_su(t,t.L*f,yg+e,q) for f,e,q in((.02,5.,lambda:feritoia(c=cq,croce=True)),(.2,4.4,lambda:feritoia(c=cq)),(.13,3.,lambda:cannoniera(.9,.85,c=cq)),(.9,3.,lambda:cannoniera(.9,.85,c=cq)))]
    r=quadro(b[0]+.4,b[1]-.2,2.9,3.2,.08);yr=float(suolo(b[0],b[1]));cima=lambda s:44.2+1.7*np.abs(np.sin(s/r.L*math.pi*1.5+.3))+.8*(vn(s*1.3,0*s+8)-.5);giro_di(r,[(.7,yr-3.),(0,37.4),(0,cima)],'mura',c*.94,du=.8,gobbe=.1);giro_di(r,[(0,cima),(-1.4,lambda s:cima(s)-.2)],'mura',c*.8,du=.8);cantoni(r,yr-3.,43.4,.7,0.,c=cq*.95)
    with g.su(6.6,0.):  # torre portaia
        w,sp=8.,3.3;yt=49.6
        with fr(0,0,sp):
            porta_arco(w,y,yt-1.6,27.,1.7,4.5,cq*.84,cq,prof=5.6,catene=False,sar=.62);pian([-1.25,y+9.1,.10],[2.5,0,0],[0,1.9*.44,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=(.5,.5,.875,.625)) if False else None
            for q in(-2.6,2.6):
                with fr(q,y+6.2,0):feritoia(c=cq)
            with fr(0,y+9.6,0):bifora(1.3,2.,cq)
        gg=Giro([(-w/2,-3.4),(-w/2,sp),(w/2,sp),(w/2,-3.4)],False);giro_di(gg,[(1.1,27.),(0,38.)],'mura',c*.96,lati=[0,2],gobbe=.07);giro_di(gg,[(0,38.),(0,yt-1.6)],'mura',c,lati=[0,2],gobbe=.07);cantoni(gg,27.,yt-1.9,c=cq);beccatelli(gg,yt,.7,1.4,1.33,c=cq,ha=.7);giro_di(gg,[(.7,yt),(.7,yt+.9)],'mura',c*1.05);merli(gg,yt+.9,.7,1.35,.88,1.35,.58,'mura',c*1.05,.06,'coda');pian([-w/2-.2,yt-.05,sp+.2],[w+.4,0,0],[0,0,-sp-4.],'lastre',cq*.8)
        # terrazzino davanti alla porta, muretto, lanterne
        th=Giro([(-4.6,sp-.4),(-4.6,sp+4.8),(4.9,sp+4.8),(4.9,sp-.4)],False);bt=lambda s:suolo(*np.array([mondo([p[0],0,p[1]])[[0,2]] for p in th.at(s,0*s+.9)]).T)-1.5;giro_di(th,[(.9,bt),(0,y+.95)],'mura',c*.97,gobbe=.08,s0=0,s1=th.L-3.2);giro_di(th,[(.05,y+.95),(-.45,y+.95)],'conci',cq*1.05,du=2.2,s0=0,s1=th.L-3.2);giro_di(th,[(-.4,y+.95),(-.4,y)],'mura',c,du=2.2,s0=0,s1=th.L-3.2);pian([-4.6,y,sp+4.8],[9.5,0,0],[0,0,-9.],'lastre',cq*.78,sub=2.2);pp=[mondo([q[0],q[1],q[2]]) for q in((3.9,y,sp+3.2),(6.2,y,sp+3.2),(12.6,y-4.4,sp+3.4),(14.6,y-4.4,sp+3.6),(14.8,y-4.4,sp+6.4),(8.2,y-8.4,sp+6.6))]
        lampada([-2.5,y+4.2,sp+.6],1.3);lampada([2.5,y+4.2,sp+.6],1.3);lampada([0,y+3.2,.6],1.1)
        for q in(-2.5,2.5):rod([q,y+4.7,sp],[q,y+4.7,sp+.6],.03);box([q,y+4.35,sp+.6],[.26,.42,.26],LAMPA,col([1.,.72,.36]));box([q,y+4.62,sp+.6],[.36,.08,.36],'ruggine',col('#20272a'))
    scalata(pp,1.9,c=cq,cp=c,sc=.5)

# ───────── faro: basamento bugnato, fusto a otto facce con costole di pietra, ballatoio su mensole, camera della lanterna; attorno la casa del guardiano e la scala dell'approdo
FY=19.6;FT=[(-139.6,-4.6),(-136.4,-.4),(-131.,1.3),(-125.4,.6),(-120.,-1.6),(-116.4,-4.4),(-110.6,-7.8),(-106.,-7.8),(-105.6,-20.4),(-124.,-20.8),(-143.,-19.6),(-143.4,-11.8)]
AVO=col('#ece6d6')*.94;RAME_F=col('#5f8a7e');FERRO=col('#20272a')
def faro():
    LH[:]=[-131.,FY,-6.,FY+33.7];CASE.extend([(-131.,-6.,7.4),(-122.,-14.,7.4),(-113.,-14.,7.4),(-137.,-14.,7.4),(-107.,-14.,6.),(-137.,-4.,5.)])
def _lung(g,s,y,f,o0,o1,y0,y1,sp=0.):  # appoggia un pezzo a una parete rastremata, inclinandolo come lei
    o=lerp(o0,o1,(y-y0)/(y1-y0));p=g.at(s,o+sp);n=g.no(s)
    with fr(float(p[0]),y,float(p[1]),ry=math.atan2(n[0],n[1]),rx=-math.atan2(o0-o1,y1-y0)):f()
def _finestrina(w=.72,h=1.4,c=CQ,timpano=True,croce=True):  # finestra di pietra: mostre, davanzale, cimasa
    vetro(-w/2,w/2,0,h,.03,0,'#4d6b60');scat([((s_*(w/2+.13),h/2,.07),(.26,h,.14),0) for s_ in(-1,1)]+[((0,h+.14,.08),(w+.52,.28,.16),0),((0,-.10,.13),(w+.66,.20,.26),0)],'conci',c,'fdsab')
    for s_ in(-1,1):box([s_*(w/2+.13),-.29,.10],[.18,.2,.18],'conci',c*.95,f='xXyZ')
    if timpano:esa([[[-w/2-.36,h+.28,.24],[w/2+.36,h+.28,.24],[w/2+.36,h+.28,0],[-w/2-.36,h+.28,0],[-w/2-.36,h+.40,.24],[w/2+.36,h+.40,.24],[w/2+.36,h+.40,0],[-w/2-.36,h+.40,0]],[[-w/2-.2,h+.40,.16],[w/2+.2,h+.40,.16],[w/2+.2,h+.40,0],[-w/2-.2,h+.40,0],[-.02,h+.76,.16],[.02,h+.76,.16],[.02,h+.76,0],[-.02,h+.76,0]]],'conci',c*1.05,'fdsab')
def _targa(w,h,uv,e=.06,cornice=True,c=CQ):
    if 'particolari' in S:pian([-w/2,0,e+.012],[w,0,0],[0,h,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=uv)
    if cornice:scat([((0,h/2,e/2),(w+.2,h+.2,e),0)],'conci',np.asarray(c)*1.05,'fdsab')
def _anello(r,y,rr=.03,n=24,m='ruggine',c=FERRO,k=5):tubo([[math.cos(t)*r,y,math.sin(t)*r] for t in np.linspace(0,2*math.pi,n+1)],rr,m,c,k)
def _faro():
    x,z=LH[0],LH[2];y=LH[1];c,cq=PC*1.02,CQ*1.04;base=lambda x,z:np.minimum(suolo(x,z,True)-1.6,FY-1.2)
    # terrazza sul ciglio: muraglione, parapetto, selciato
    T_=Giro(FT);n=len(FT);gate=(T_.s[5]+.9,T_.s[6]+2.2)
    with patina(vecchia(lambda x,z:suolo(x,z,True)-.5,.9,7.)):
        for a,b in((0.,gate[0]),(gate[1],T_.L-1e-4)):giro_di(T_,[(.8,lambda s:base(*T_.at(s,0*s+.8).T)),(0,FY+1.05)],'mura',c,du=1.7,dv=1.6,gobbe=.12,s0=a,s1=b);giro_di(T_,[(.07,FY+1.05),(.07,FY+1.17),(-.5,FY+1.17),(-.5,FY+1.05)],'conci',cq,du=2.6,dv=2.,s0=a,s1=b);giro_di(T_,[(-.43,FY+1.05),(-.43,FY)],'scrostato',AVO*.8,du=2.6,dv=2.,s0=a,s1=b)
        giro_di(T_,[(.8,lambda s:base(*T_.at(s,0*s+.8).T)),(0,FY)],'mura',c,du=1.7,dv=1.6,gobbe=.12,s0=gate[0],s1=gate[1])
        for s_ in gate:
            with T_.su(s_,FY,-.2):scat([((0,1.05,0),(.62,2.1,.62),0),((0,2.18,0),(.8,.18,.8),0)],'conci',cq);sfera([0,2.5,0],.26,'conci',cq*1.05,8,6)
    P=np.array(FT);k=P.mean(0);piano(T_,FY,'lastre',cq*.60,-.4)
    with fr(x,y,z):
        with patina(vecchia(None,.62,3.,1.5,.7,.6)):
            # basamento a bugne
            g=quadro(0,0,9.7,9.7);giro_di(g,[(.62,-1.),(.62,.42),(.5,.52),(.12,.60)],'conci',cq*.9,du=2.4);pr=[(.12,.60)];k=7;h=.62
            for i in range(k):a=.60+i*h;pr+=[(.12-.02*i,a+.05),(.12-.02*i,a+h-.05),(.03-.02*i,a+h-.02)]+([(.03-.02*i,a+h+.01)] if i<k-1 else [])
            for (o0,y0),(o1,y1) in zip(pr,pr[1:]):giro_di(g,[(o0,y0),(o1,y1)],'conci',cq*(.98 if y1-y0>.3 else .62),du=2.45)
            yb=.60+k*h;giro_di(g,[(0,yb),(.10,yb+.05),(.10,yb+.22),(.42,yb+.42),(.42,yb+.60),(-3.4,yb+.60)],'conci',cq*1.04,du=2.45);yt=yb+.60   # cornicione del basamento: 5.54
            for i in range(4):
                a=g.s[i];_su(g,a+1.05,yt,lambda:None)
                for q in(0.,.5):p=g.at(a+9.7*q+1e-4,.12);scat([((float(p[0]),yt+.55,float(p[1])),(.44,1.1,.44),0),((float(p[0]),yt+1.15,float(p[1])),(.58,.12,.58),0)],'conci',cq*1.05)
                for q in(0.,.5):
                    A,B=g.at(a+9.7*q+.25,.12),g.at(a+9.7*(q+.5)-.25,.12)
                    if not(i==1 and q==.5):ringhiera(A,B,yt,1.02)
            with g.su(g.s[1]+4.85,0.,.06):  # portale verso il porto: gradini, stipiti, timpano, targa
                scat([((0,.1+.19*j,1.35-.36*j),(3.1-.3*j,.2,.9),0) for j in range(3)],'conci',cq*.95,'fdsa');pian([-.72,.56,.03],[1.44,0,0],[0,2.62,0],'portone',col('#31584d')*1.1,nu=1,nv=1,uv=(0,0,1,1));scat([((s_*.98,1.9,.13),(.5,2.68,.26),0) for s_ in(-1,1)]+[((0,3.42,.15),(2.7,.42,.30),0)],'conci',cq*1.12,'fdsab');esa([[[-1.5,3.63,.42],[1.5,3.63,.42],[1.5,3.63,0],[-1.5,3.63,0],[-1.5,3.78,.42],[1.5,3.78,.42],[1.5,3.78,0],[-1.5,3.78,0]],[[-1.4,3.78,.3],[1.4,3.78,.3],[1.4,3.78,0],[-1.4,3.78,0],[-.05,4.46,.3],[.05,4.46,.3],[.05,4.46,0],[-.05,4.46,0]]],'conci',cq*1.12,'fdsab')
            for i,q in((0,2.5),(0,7.2),(1,1.5),(1,8.2)):
                with g.su(g.s[i]+q,1.7,.10):
                    if 'particolari' in S:pian([-.5,0,.02],[1.,0,0],[0,1.6,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=(.2656,.332,.359,.484))
                    scat([((s_*.66,.8,.06),(.32,1.62,.14),0) for s_ in(-1,1)]+[((0,1.8,.08),(1.66,.4,.18),0),((0,-.14,.08),(1.66,.28,.2),0)],'conci',cq*1.1,'fdsab')
            with g.su(g.s[0]+4.85,2.05,.08):_targa(1.9,1.9,(.625,0.,.875,.25),.07)
            # fusto
            ri=2.72;R8=ri/math.cos(math.pi/8);f8=Giro([(R8*math.cos(math.pi/2+math.pi/8-i*math.pi/4),R8*math.sin(math.pi/2+math.pi/8-i*math.pi/4)) for i in range(8)]);ya,yz=yt,27.4;of=lambda v:1.16*(1-(v-ya)/(yz-ya))
            giro_di(f8,[(of(ya)+.28,ya),(of(ya)+.28,ya+.5),(of(ya)+.05,ya+.62)],'conci',cq*.95,du=9);giro_di(f8,[(of(ya),ya+.5),(of(10.2),10.2)],'conci',cq*.93,du=1.3,dv=1.4);giro_di(f8,[(of(10.2),10.2),(0,yz)],'scrostato',AVO,du=1.3,dv=1.5)
            for v,r in((10.2,.20),(15.9,.13),(21.6,.13),(26.5,.16)):cordone(f8,v,r,c=cq*1.05,o=of(v))
            for a,b in((10.45,15.7),(16.1,21.4),(21.8,26.3)):cantoni(f8,a,b,of(a),of(b),(.60,.36),.46,.045,c=cq*1.06)
            L8=f8.l[0]
            for i,v in((0,7.4),(2,7.2),(1,11.9),(7,12.7),(3,13.4),(2,14.6),(0,17.2),(3,18.4),(6,18.),(1,19.8),(2,20.2),(7,22.6),(5,20.),(4,15.),(0,23.4),(2,24.),(4,23.)):_lung(f8,f8.s[i]+L8/2,v,lambda:_finestrina(.70,1.32,cq*1.05,v<20),of(ya),0,ya,yz)
            # quadrante delle maree sulla faccia che guarda il porto
            def quadrante():
                r=1.02;q=np.linspace(0,2*math.pi,25)[:-1];P=np.r_[[[0,0,.10]],np.stack([np.cos(q)*r,np.sin(q)*r,0*q+.10],1)]
                if 'particolari' in S:add(P,[0,0,1],np.r_[[[.6875,.8125]],np.stack([.6875+np.cos(q)*.17,.8125+np.sin(q)*.17],1)],[[0,1+j,1+(j+1)%24] for j in range(24)],[.55,.55,.55],'particolari')
                esa([[[math.cos(a)*r,math.sin(a)*r,.20],[math.cos(b)*r,math.sin(b)*r,.20],[math.cos(b)*r,math.sin(b)*r,0],[math.cos(a)*r,math.sin(a)*r,0],[math.cos(a)*(r+.2),math.sin(a)*(r+.2),.16],[math.cos(b)*(r+.2),math.sin(b)*(r+.2),.16],[math.cos(b)*(r+.2),math.sin(b)*(r+.2),0],[math.cos(a)*(r+.2),math.sin(a)*(r+.2),0]] for a,b in zip(np.r_[q[1:],q[:1]],q)],'conci',cq*1.12,'fab')
                for a,l,w in((-.9,.62,.07),(1.95,.44,.09)):esa([[[-w*math.cos(a)/2*1+0*l,w*math.sin(a)/2,.125],[w*math.cos(a)/2,-w*math.sin(a)/2,.125],[w*math.cos(a)/2,-w*math.sin(a)/2,.11],[-w*math.cos(a)/2,w*math.sin(a)/2,.11],[-w*math.cos(a)/4+math.sin(a)*l,w*math.sin(a)/4+math.cos(a)*l,.125],[w*math.cos(a)/4+math.sin(a)*l,-w*math.sin(a)/4+math.cos(a)*l,.125],[w*math.cos(a)/4+math.sin(a)*l,-w*math.sin(a)/4+math.cos(a)*l,.11],[-w*math.cos(a)/4+math.sin(a)*l,w*math.sin(a)/4+math.cos(a)*l,.11]]],'ruggine',col('#1a1d1f'),'fds')
            _lung(f8,f8.s[1]+L8/2,17.,quadrante,of(ya),0,ya,yz)
            _lung(f8,f8.s[1]+L8/2,8.2,lambda:_targa(2.1,.7,(.5,.5,.875,.625),.08),of(ya),0,ya,yz)
            # ballatoio
            g=cerchio(0,0,2.93,32);beccatelli(g,28.1,1.5,1.75,1.15,.34,c=cq*1.06,ha=.55,gr=3);giro_di(g,[(1.5,28.1),(1.68,28.18),(1.68,28.40),(1.58,28.48),(-1.2,28.48)],'conci',cq*1.05,dv=1.4);yg=28.48;m_=18
            for i in range(m_):a,b=2*math.pi*i/m_,2*math.pi*(i+1)/m_;ringhiera((math.sin(a)*4.44,math.cos(a)*4.44),(math.sin(b)*4.44,math.cos(b)*4.44),yg,1.08);rod([math.sin(a)*4.44,yg,math.cos(a)*4.44],[math.sin(a)*4.44,yg+1.16,math.cos(a)*4.44],.035,c=FERRO,n=4)
            g=cerchio(0,0,2.5,28);giro_di(g,[(.14,yg),(.14,yg+.5),(0,yg+.6)],'conci',cq);giro_di(g,[(0,yg+.6),(0,yg+2.5)],'scrostato',AVO*1.03,dv=1.);giro_di(g,[(0,yg+2.5),(.10,yg+2.56),(.62,yg+2.78),(.70,yg+2.84),(.70,yg+3.02),(-1.2,yg+3.02)],'conci',cq*1.06,dv=1.2)
            for a in(.45,1.35,-.5,2.6,-1.6):
                with g.su(g.L*a/6.283,yg+1.05,.02):
                    if 'particolari' in S:q=np.linspace(0,2*math.pi,15)[:-1];add(np.r_[[[0,.35,.05]],np.stack([np.cos(q)*.38,.35+np.sin(q)*.38,0*q+.05],1)],[0,0,1],np.r_[[[.5625,.1875]],np.stack([.5625+np.cos(q)*.058,.1875+np.sin(q)*.058],1)],[[0,1+j,1+(j+1)%14] for j in range(14)],[.5,.5,.5],'particolari')
                    tubo([[.38*math.cos(t),.35+.38*math.sin(t),.05] for t in np.linspace(0,2*math.pi,13)],.05,'ruggine',col('#8a6f3c'),5)
            with g.su(g.L*.25,yg,.03):pian([-.42,.02,.02],[.84,0,0],[0,2.0,0],'portone',col('#31584d'),nu=1,nv=1,uv=(0,0,1,1));scat([((s_*.52,1.05,.05),(.2,2.1,.12),0) for s_ in(-1,1)]+[((0,2.15,.05),(1.24,.16,.14),0)],'conci',cq*1.1,'fdsab')
        # nautofono, bandierine di segnalazione e parabola sul ballatoio
        with fr(math.sin(.95)*4.1,yg+.95,math.cos(.95)*4.1,ry=.95):tubo([[0,0,-.5],[0,0,0],[0,0,.55]],[.09,.12,.36],'ruggine',col('#b3271d'),12);rod([0,-.95,-.2],[0,0,-.2],.05)
        # camera della lanterna
        y0=yg+3.02;g=cerchio(0,0,2.02,28);gr=col('#d9dbd6')*.8
        for i in range(14):a,b=2*math.pi*i/14,2*math.pi*(i+1)/14;q=3.02;rod([math.sin(a)*q,y0,math.cos(a)*q],[math.sin(a)*q,y0+.92,math.cos(a)*q],.026,c=FERRO,n=4)
        for v in(.34,.64,.92):_anello(3.02,y0+v,.022,28)
        giro_di(g,[(.05,y0),(.05,y0+.08),(0,y0+.12),(0,y0+.62),(.07,y0+.66),(.07,y0+.78),(-.1,y0+.78)],'ruggine',gr,dv=1.);v0,v1=y0+.78,y0+4.0;nn=11;vm=(v0+v1)/2
        for i in range(nn):
            for (a0,a1,p,q) in((i,i+1,v0,vm),(i+1,i,v0,vm),(i,i+1,vm,v1),(i+1,i,vm,v1)):t0,t1=2*math.pi*a0/nn,2*math.pi*a1/nn;A,B=[math.sin(t0)*2.,p,math.cos(t0)*2.],[math.sin(t1)*2.,q,math.cos(t1)*2.];rod(A,B,.034,'ruggine',gr*.8,4)
        for v in(vm,):_anello(2.,v,.035,22,'ruggine',gr*.8)
        tubo([[0,y0+.1,0],[0,y0+1.35,0]],[.55,.42],'ruggine',col('#3f5f55'),12);disco([0,y0+.1,0],2.,'ruggine',gr*.6,22);disco([0,v1+.02,0],2.02,'ruggine',gr*.35,22,-1)
        # cupola di rame
        g=cerchio(0,0,2.02,28);kr=lambda P:None;pr=[(0,v1),(.44,v1+.05),(.48,v1+.12),(.48,v1+.26),(.36,v1+.34),(.26,v1+.40)];giro_di(g,pr,'ruggine',RAME_F*.9,dv=1.);cu=[(2.28,v1+.40),(2.24,v1+.72),(2.05,v1+1.12),(1.70,v1+1.52),(1.22,v1+1.86),(.72,v1+2.06),(.40,v1+2.16)];n0=len(GRP[GR]['P']);tubo([[0,b,0] for a,b in cu],[a for a,b in cu],'ruggine',RAME_F,28)
        for q in range(n0,len(GRP[GR]['P'])):P=GRP[GR]['P'][q];GRP[GR]['C'][q]=GRP[GR]['C'][q]*(.72+.6*fb3(P[:,0]*1.7,P[:,1]*.35,P[:,2]*1.7,3))[:,None]
        for i in range(12):a=2*math.pi*(i+.5)/12;tubo([[math.sin(a)*(q+.02),b,math.cos(a)*(q+.02)] for q,b in cu],.045,'ruggine',RAME_F*1.25,4)
        t=v1+2.16;tubo([[0,t,0],[0,t+.22,0],[0,t+.30,0],[0,t+.36,0]],[.42,.36,.50,.50],'ruggine',RAME_F*1.1,14);sfera([0,t+.66,0],.44,'ruggine',RAME_F,14,9);tubo([[0,t+1.05,0],[0,t+1.3,0]],[.16,.07],'ruggine',RAME_F,8);rod([0,t+1.2,0],[0,t+4.4,0],.035,c=col('#8f8a78'),n=5);sfera([0,t+4.4,0],.07,'ruggine',col('#c9a860'),6,4)
        with fr(0,t+2.6,0,ry=.7):  # banderuola: freccia e gozzetto
            rod([-1.,0,0],[1.05,0,0],.028,c=col('#8f8a78'),n=4);tri([1.05,.16,0],[1.05,-.16,0],[1.42,0,0],'ruggine',col('#c9a860'));tri([1.05,-.16,0],[1.05,.16,0],[1.42,0,0],'ruggine',col('#c9a860'))
            for r_ in(0,math.pi):
                with fr(0,0,0,ry=r_):quadr([-.95,.06,.012],[-.5,.06,.012],[-.42,.42,.012],[-1.15,.42,.012],'ruggine',col('#c9a860'));quadr([-.36,.10,.012],[.36,.10,.012],[.5,.30,.012],[-.5,.30,.012],'ruggine',col('#c9a860'));tri([.02,.34,.012],[.4,.34,.012],[.02,.95,.012],'ruggine',col('#c9a860'));tri([-.32,.34,.012],[-.04,.34,.012],[-.04,.85,.012],'ruggine',col('#c9a860'))
        for i in range(12):  # scaletta sulla cupola
            a,b=cu[min(i//2,5)],cu[min(i//2+1,6)];f=(i%2)/2;q,w_=lerp(a[0],b[0],f)+.09,lerp(a[1],b[1],f);rod([-.18,w_,-q],[.18,w_,-q],.014,n=3)
        # luci: lanterne del ballatoio di servizio e fari caldi ai piedi del fusto
        for a,b in((-3.7,3.7),(3.7,3.7),(3.7,-3.7),(-3.7,-3.7)):lampada([a,yt+.35,b],2.1)
        lampada([5.7,3.2,0.],1.1);lampada([2.9,yg+2.2,2.9],.5);lampada([math.sin(.785)*3.9,19.6,math.cos(.785)*3.9],.9)
    _casa_guardiano();_approdo()
def _casa_guardiano():
    c,cq=PC,CQ*1.04;oc=col('#e3bd84')*.92;ox,oz=-119.4,-10.7
    with fr(ox+5.,FY,oz,ry=0.):  # casa: due piani, tetto a padiglione
        with patina(vecchia(None,.7,5.,1.2,.6,.4)):
            w,d,h=10.,7.6,6.9;F=[(-3.9,-2.9,.9,2.5),(3.,4.,.9,2.5),(-.62,.62,.12,2.5),(1.2,2.,.9,2.2),(-3.9,-2.9,4.2,5.8),(-1.3+.8,.5,4.2,5.8),(3.,4.,4.2,5.8)]
            with fr(0,0,0):
                muro(w,h,F,'intonaco2',oc,passo=1.4,y0=.9 if False else 0.)
                for a,b,p,q in F:
                    if p<.2:
                        with fr(0,.12,0):porta(a,b,q-.12,.22,'#31584d')
                        continue
                    finestra(a,b,p,q,AVO,'#3d6d5a','aperta' if b-a>.9 and _rr.random()<.8 else 'chiusa','#efeae0')
                scat([((0,3.55,.05),(w+.1,.22,.12),0),((0,h-.12,.09),(w+.2,.26,.2),0)],'cemento',AVO*.9,'fdsab')
                # pergola sopra la porta
                for q in(-1.5,1.5):rod([q,0,2.2],[q,2.7,2.2],.06,'assi',col('#8a6a48'),5);rod([q,2.75,0],[q,2.75,2.7],.05,'assi',col('#8a6a48'),4)
                for q in np.arange(.4,2.7,.45):rod([-1.9,2.84,q],[1.9,2.84,q],.03,'assi',col('#8a6a48'),4)
                pian([-1.8,2.92,2.6],[3.6,0,0],[0,.12,-2.4],'sottobosco',np.array([.10,.17,.06]),sub=.7);lampada([0,2.4,1.2],.9)
            for sx in(1,-1):
                with fr(sx*w/2,0,-d/2,ry=sx*math.pi/2):
                    G_=[(-2.4,-1.5,4.2,5.8),(1.2,2.1,4.2,5.8)]+([(-2.4,-1.5,.9,2.5),(1.2,2.1,.9,2.5)] if sx>0 else []);muro(d,h,G_,'intonaco2',oc,passo=1.6);[finestra(*f,AVO,'#3d6d5a','aperta','#efeae0') for f in G_]
            with fr(0,0,-d,ry=math.pi):muro(w,h,[(-2.,-1.1,4.2,5.8),(1.1,2.,4.2,5.8)],'intonaco2',oc,passo=2.);[finestra(*f,AVO,'#3d6d5a','chiusa','#efeae0',1) for f in((-2.,-1.1,4.2,5.8),(1.1,2.,4.2,5.8))]
            g=Giro([(-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d)]);cantoni(g,0,h-.3,0,0,(.62,.40),.42,.05,c=cq*1.05);giro_di(g,[(.10,0),(.10,.62),(0,.70)],'conci',cq*.85,du=2.4)
            padiglione(w,d,h,2.5,('coppi',col('#d8b79a',.72)),.5);camino(-2.6,-2.6,h+.5,1.7);camino(3.,-5.2,h+.5,1.6);antenna(3.6,-3.2,h+1.4,2.4);parabola(-4.2,-6.4,h+1.1)
            # corpo basso con la terrazza e la passerella verso la torre
            wx,ww,wd=-w/2-2.1,4.2,8.;hh_=5.54
            with fr(wx,0,1.4):muro(ww,hh_,[(-1.3,-.2,0,2.3),(.6,1.4,1.1,2.4)],'scrostato',AVO*.95,passo=1.4);spalle(-1.3,-.2,0,2.3,.3,'conci',cq);pian([-1.3,0,-.28],[1.1,0,0],[0,2.3,0],'portone',col('#5a3f2a'),nu=1,nv=1,uv=(0,0,1,1));finestra(.6,1.4,1.1,2.4,AVO,'#3d6d5a','nuda','#efeae0');box([0,hh_-.1,.1],[ww+.3,.24,.24],'conci',cq)
            with fr(wx-ww/2,0,1.4-wd/2,ry=-math.pi/2):muro(wd,hh_,[(-1.4,-.7,1.6,2.8),(1.,1.7,1.6,2.8)],'scrostato',AVO*.95,passo=1.6);[finestra(*f,AVO,'#3d6d5a','nuda','#efeae0',1) for f in((-1.4,-.7,1.6,2.8),(1.,1.7,1.6,2.8))]
            with fr(wx+ww/2,0,.7,ry=math.pi/2):muro(1.4,hh_,[],'scrostato',AVO*.95)
            pian([wx-ww/2,hh_,1.4],[ww,0,0],[0,0,-wd],'lastre',cq*.8)
        for a,b in(((wx-ww/2,1.3),(wx+ww/2,1.3)),((wx+ww/2-.1,1.3),(wx+ww/2-.1,.1)),((wx-ww/2,-2.9),(wx-ww/2,1.3)),((wx-ww/2,-6.6),(wx-ww/2,-4.3))):ringhiera(a,b,hh_,1.02)
        for i in range(3):  # pannelli solari inclinati
            with fr(wx-1.1+i*1.12,hh_+.75,-5.6,rx=-1.0):
                pian([-.52,-.9,.03],[1.04,0,0],[0,1.8,0],'particolari',[.62,.62,.66],nu=1,nv=1,uv=(.377,.316,.498,.498)) if 'particolari' in S else None;box([0,0,0],[1.08,1.84,.05],'ruggine',col('#c9ccce'),f='xXyYz')
            rod([wx-1.1+i*1.12,hh_,-6.1],[wx-1.1+i*1.12,hh_+1.4,-6.1],.03)
        tavolo_=[wx+.9,hh_,-.6];tubo([[tavolo_[0],hh_,tavolo_[2]],[tavolo_[0],hh_+.72,tavolo_[2]]],.05,'ruggine',col('#d9dbd6'),5);disco([tavolo_[0],hh_+.74,tavolo_[2]],.5,'ruggine',col('#d9dbd6'),12)
        # traliccio delle antenne
        q=np.array([[-.3,-.3],[.3,-.3],[.3,.3],[-.3,.3]]);X,Z=-2.4,-9.4
        for i in range(4):a,b=q[i],q[(i+1)%4];rod([X+a[0],0,Z+a[1]],[X+a[0]*.5,11.5,Z+a[1]*.5],.03,c=col('#b9bfc1'),n=4);[rod([X+a[0]*(1-j*.055),j*1.27,Z+a[1]*(1-j*.055)],[X+b[0]*(1-j*.055-.055),(j+1)*1.27,Z+b[1]*(1-j*.055-.055)],.015,c=col('#b9bfc1'),n=3) for j in range(9)]
        for a,v,l in((.3,11.2,3.2),(-.3,10.4,2.6),(0.,11.5,4.)):rod([X+a,v,Z],[X+a,v+l,Z],.022,c=col('#e8e8e2'),n=4)
        for v,a in((8.6,.9),(6.9,.2)):
            with fr(X+math.sin(a)*.3,v,Z+math.cos(a)*.3,ry=a):tubo([[0,0,0],[0,0,.24],[0,0,.26]],[.1,.42,.40],'intonaco',col('#d5d5d0'),12);disco([0,0,.2],.01,'intonaco',G,5)
    # cisterna a botte col pozzo, orto, pini e palma, asta della bandiera
    with patina(vecchia(None,.9,6.,1.2,.8,.8)):
        with fr(-138.2,FY,-15.4,ry=.15):
            a=np.linspace(0,math.pi,11);r,l,h=1.9,6.2,1.1;P=[];N=[];U=[]
            for zz in np.linspace(l/2,-l/2,5):
                for t in a:P.append([-math.cos(t)*r,h+math.sin(t)*r*.72,zz]);N.append([-math.cos(t),math.sin(t),0]);U.append([t*r/3.2,zz/3.2])
            add(P,N,U,griglia(10,4)[:,::-1] if False else griglia(10,4),AVO*.82,'scrostato')
            for s_,ry in((1,0),(-1,math.pi)):
                with fr(0,0,s_*l/2,ry=ry):muro(2*r,h,[],'mura',c,passo=1.4);P=np.r_[[[0,h,0]],np.stack([-np.cos(a)*r,h+np.sin(a)*r*.72,0*a],1)];add(P,[0,0,1],P[:,:2]/5,[[0,i+2,i+1] for i in range(10)],AVO*.8,'scrostato')
            for s_ in(-1,1):
                with fr(s_*r,0,0,ry=s_*math.pi/2):muro(l,h,[],'mura',c,passo=1.6)
        with fr(-134.6,FY,-14.2):
            g=cerchio(0,0,.85,14);giro_di(g,[(.12,0),(.12,.14),(0,.2),(0,.86),(.12,.92),(.12,1.06),(-.28,1.06),(-.28,.3)],'conci',cq);disco([0,.35,0],.58,'intonaco',(.01,.012,.014),14);tubo([[0,1.,-.74],[0,2.3,-.74],[0,2.75,-.5],[0,2.92,0],[0,2.75,.5],[0,2.3,.74],[0,1.,.74]],.03,'ruggine',FERRO,5);rod([0,2.88,0],[0,2.62,0],.02,n=4);disco([0,2.55,0],.12,'ruggine',FERRO,8);rod([0,2.5,0],[0,1.5,0],.012,'assi',col('#b59a68'),3);tubo([[0,1.2,0],[0,1.5,0]],[.12,.16],'ruggine',col('#8a8f92'),8,cap=True)
    for i in range(4):box([-117.8+i*1.5,FY+.07,-7.2-.9*(i>1)],[1.1,.16,2.3],'terra',col('#4a3826'),f='xXYZz');[albero(-117.8+i*1.5+.28*k,FY+.05,-7.2-.9*(i>1)+q,'cespo',.62) for k in(-1,1) for q in(-.8,-.2,.4,1.)]
    for x_,z_,t,h in((-140.4,-9.2,'palma',7.4),(-141.2,-17.8,'ombrello',9.5),(-108.6,-17.8,'cipresso',8.6),(-107.6,-15.4,'cipresso',7.6),(-124.6,-19.2,'ulivo',4.4),(-137.4,-3.8,'oleandro',2.3),(-134.8,-1.6,'oleandro',2.),(-122.6,-2.2,'oleandro',2.2),(-119.4,-3.6,'oleandro',1.9),(-142.2,-14.2,'macchia',2.6),(-112.4,-19.4,'oleandro',2.6),(-128.,-19.4,'macchia2',2.4)):albero(x_,FY-.1-(h*.3 if t in('macchia','macchia2') else 0),z_,t,h)
    X,Z=-139.,-7.4;rod([X,FY,Z],[X,FY+9.4,Z],.06,'assi',col('#e8e4d8'),6);sfera([X,FY+9.45,Z],.11,'ruggine',col('#a08038'),6,4);BANDIERE.append((X,FY+9.2,Z,1.7,1));box([X,FY+.2,Z],[.7,.4,.7],'conci',cq,f='xXYzZ')
    # passerella di ferro fra il basamento e la terrazza della casa
    a,b=np.array([-126.1,-9.3]),np.array([-123.5,-9.3]);v=FY+5.54
    for s_ in(-.62,.62):box([(a[0]+b[0])/2,v-.12,a[1]+s_],[3.2,.22,.10],'ruggine',col('#3a4245'));ringhiera((a[0]-.3,a[1]+s_),(b[0]+.3,b[1]+s_),v,1.02);tubo([[a[0],v-.2,a[1]+s_],[(a[0]+b[0])/2,v-.95,a[1]+s_],[b[0],v-.2,b[1]+s_]],.045,'ruggine',col('#3a4245'),4)
    scat([((a[0]-.2+i*.24,v-.01,a[1]),(.2,.05,1.3),0) for i in range(13)],'assi',col('#9b8a72'),'fdsa')
_FAL=lambda:{S[n] for n in('falesia1','falesia2','falesia4')}
def _roccia(p,yt,yb,tag,dav=2.,die=-1.,spec=False,c=(.47,.45,.42)):g=Giro(p,False);rupe(g,0.,g.L,tag,yt,yb,dav,die,spec,c,capi=min(1.2,dav+.6),smussa=.12)   # roccia viva davanti a un muro
def scarico(g,s,y,w,h,o=0.,c=None,cq=None):  # grande arco tompagnato in rilievo: spezza i muri ciechi, come si usa nei contrafforti
    r=w/2;c=PC if c is None else c;cq=CQ if cq is None else cq;V=[];n=max(9,int(r*4.2)|1)
    with g.su(s,y,o):
        for j in range(n):
            a,b=(j+.04)*math.pi/n,(j+.96)*math.pi/n;e=.26 if j==n//2 else .19;t=.72 if j==n//2 else .56;W=lambda u,q,z:[-math.cos(u)*(r+q),h+math.sin(u)*(r+q),z];V.append([W(a,0,e),W(b,0,e),W(b,0,-.3),W(a,0,-.3),W(a,t,e),W(b,t,e),W(b,t,-.3),W(a,t,-.3)])
        esa(V,'conci',[cq*(.86+.28*_rr.random()) for _ in V],'fdsab');m=max(1,round(h/.62));q=h/m
        scat([((s_*(r+(.36 if (i+(s_>0))%2 else .27)),(i+.5)*q,-.05),((.72 if (i+(s_>0))%2 else .54),q*.95,.46),0) for s_ in(-1,1) for i in range(m)],'conci',cq*.96,'fdsab')
        t=np.linspace(0,math.pi,13);P=np.array([[-r,0,.09],[r,0,.09]]+[[math.cos(a)*r,h+math.sin(a)*r,.09] for a in t]+[[0,h,.09]]);k=len(P)-1;add(P,np.tile([0.,0,1],(len(P),1)),P[:,:2]/TS.get('mura',1.),np.array([[0,1,2],[0,2,k-1]]+[[k,2+i,3+i] for i in range(12)]),c*.70,'mura')
def _approdo():  # scala a rampe sul ciglio e banchinetta con la lancia appesa alle gruette
    c,cq=PC,CQ;y=FY;b=lambda x,z:0*np.asarray(x)-2.5
    for gr_ in GRP.values():  # le scansioni di falesia che spuntavano nella scala si accostano al suo fianco; i triangoli che resterebbero tesi da un fianco all'altro si tolgono
        b_=0
        for j,(P,K) in enumerate(zip(gr_['P'],gr_['K'])):
            if int(K[0]) in _FAL():
                m_=(P[:,0]>-121.2)&(P[:,0]<-104.4)&(P[:,2]>-9.)
                if m_.any():
                    Q=np.where(m_[:,None],np.stack([np.where(P[:,0]<-111.,-121.2+.05*(P[:,0]+121.2),-104.2),P[:,1],P[:,2]],1),P);F=gr_['I'][j]-b_;x_=Q[F][:,:,0];x0_=P[F][:,:,0];gr_['P'][j]=Q;gr_['I'][j]=gr_['I'][j][~(m_[F].any(1)&(np.ptp(x_,1)>np.maximum(3.5,np.ptp(x0_,1)*1.6)))]
            b_+=len(P)
    _suo.clear()
    with patina(vecchia(lambda x,z:0*x+.8,1.05,8.,1.3,.5)):
        for z0,z1,v in((-5.5,-7.9,y),(-.7,-5.5,y-12.4)):w_=Giro([(-104.7,z0),(-104.7,z1)],False);giro_di(w_,[(.7*(v+3.4)/(y+3.4),-2.5),(0,v+.9)],'mura',c,du=1.2,dv=1.5,gobbe=.12);giro_di(w_,[(.06,v+.9),(.06,v+1.02),(-.42,v+1.02),(-.42,v)],'conci',cq,du=2.4,dv=1.)
        w_=Giro([(-105.6,-5.5),(-104.7,-5.5)],False);giro_di(w_,[(0,y-12.4),(0,y+.9)],'mura',c,dv=1.5)
        scalata([(-105.8,y,-6.6),(-107.4,y,-6.6),(-117.2,y-6.3,-6.6),(-119.6,y-6.3,-6.6)],2.3,c=cq,cp=c,lati=(-1,),base=b,sc=.1)
        scalata([(-119.6,y-6.3,-4.5),(-117.6,y-6.3,-4.5),(-107.4,y-12.4,-4.5),(-105.6,y-12.4,-4.5)],2.3,c=cq,cp=c,lati=(1,),base=b,sc=.1)
        scalata([(-105.6,y-12.4,-2.4),(-107.,y-12.4,-2.4),(-115.6,1.6,-2.4),(-119.,1.6,-2.4)],2.3,c=cq,cp=c,lati=(-1,),base=b,sc=.1)
        _roccia([(-104.6,-.9),(-104.6,-9.2)],lambda s:12.5-.85*s+1.6*(vn(s*.6,0*s+4)-.5),lambda s:0*s-2.8,'falesia2',2.6,-1.1);_roccia([(-109.6,-1.15),(-104.,-1.15)],lambda s:4.6+.55*s,lambda s:0*s-2.8,'falesia4',2.2,-1.)
        w_=Giro([(-119.6,-5.45),(-105.6,-5.45)],False);[scarico(w_,a_,y_,3.0,h_,.1,c) for a_,y_,h_ in((6.6,y-10.6,3.2),(11.2,y-12.4,7.6))];edera(w_,1.2,5.4,y-9.4,y-4.6,.1);w_=Giro([(-119.,-3.35),(-105.6,-3.35)],False);scarico(w_,3.4,2.6,3.2,2.9,.1,c);edera(w_,6.6,10.6,3.,8.6,.1);_roccia([(-120.95,-7.),(-120.95,-2.4)],lambda s:9.+.5*s,lambda s:0*s-2.8,'falesia4',1.8,-.9)
        w_=Giro([(-104.7,-5.5),(-104.7,-7.9)],False);edera(w_,.1,2.3,7.,18.6,.12)
        g=Giro([(-121.,4.6),(-109.4,4.6),(-109.4,-1.),(-121.,-1.)]);giro_di(g,[(.35,-3.2),(0,1.25)],'blocchi',c*1.1,du=1.6,dv=1.5,gobbe=.06);giro_di(g,[(.08,1.25),(.08,1.62),(-.75,1.62)],'conci',cq*.95,du=1.7);piano(g,1.61,'lastre',cq*.7,-.7)
    with gruppo('minuto'):
        for x_,z_ in((-119.6,4.),(-111.,4.)):tubo([[x_,1.6,z_],[x_,1.95,z_],[x_,2.02,z_]],[.13,.10,.19],'ruggine',col('#23282a'),9,cap=True)
        for s_ in(-.2,.2):rod([-114.2+s_,-1.,4.66],[-114.2+s_,2.4,4.66],.025)
        for i in range(9):rod([-114.4,-.6+i*.28,4.66],[-114.,-.6+i*.28,4.66],.016,n=4)
        [ogg('old_tyre',[q,.72,4.72],s=1.3,come='gomma',c=G*1.2) for q in(-117.2,-112.6)]
        with fr(-119.6,1.62,.4,ry=.2):box([0,.5,0],[1.1,1.,.7],'assi',col('#7d8f86'))
    for q in(-118.2,-114.6):tubo([[q,1.6,3.2],[q,4.2,3.2],[q,4.95,3.5],[q,5.25,4.1],[q,5.2,4.8],[q,5.05,5.2]],[.11,.10,.09,.08,.07,.06],'ruggine',col('#d9dbd6')*.85,7);rod([q,5.05,5.2],[q,3.5,5.2],.02,'assi',col('#cfc3a4'),3);rod([q,2.2,3.2],[q,4.6,4.2],.03,'ruggine',col('#d9dbd6')*.8,4)
    with fr(-116.4,2.85,5.2,ry=math.pi/2):scafo(4.3,1.65,.85,col('#f1ede0'),col('#c23327'),col('#9a6b3c')*.75);[box([0,.40,q],[1.35,.05,.24],'assi',col('#b98a55')) for q in(-1.1,0.,1.05)]
    lampada([-110.2,4.4,1.6],.8);rod([-110.2,1.6,1.6],[-110.2,4.5,1.6],.05);box([-110.2,4.5,1.6],[.24,.34,.24],LAMPA,col([1.,.74,.40]));box([-110.2,4.72,1.6],[.34,.08,.34],'ruggine',FERRO)
    for i in range(34):
        t=_rr.random();q=np.array([(-126.,3.4),(-122.6,5.4),(-120.,7.4),(-112.,7.6),(-107.6,4.6),(-103.6,.6),(-102.6,-6.),(-101.,-14.)]);k=t*(len(q)-1);j=int(k);p=lerp(q[j],q[min(j+1,len(q)-1)],k-j)+np.array([rnd(1.5,-1.5),rnd(1.5,-1.)]);ROCCE.append([float(p[0]),rnd(.5,-1.1),float(p[1]),rnd(1.9,.8)])
# ───────── rocca costiera a levante e torre saracena
RC=[(164.5,-37.5),(173.,-26.6),(187.,-25.6),(196.6,-33.),(193.5,-47.5),(168.,-50.5)]
def toppa(g,s0,s1,y0,y1,m='mattoni',c=G,of=None,th=.30):  # rattoppo di altra muratura, dai bordi irregolari, a filo del muro
    nu,nv=max(4,round((s1-s0)/.6)),max(4,round((y1-y0)/.6));s=np.linspace(s0,s1,nu+1);v=np.linspace(0,1,nv+1)[:,None];Y=y0+(y1-y0)*v+0*s;s=s+0*v;f=lambda s,Y:1-((s-(s0+s1)/2)/((s1-s0)/2))**2*.75-((Y-(y0+y1)/2)/((y1-y0)/2))**2*.75+(vn3(s*.9,Y*.9,0*s+s0)-.5)*.9;k=f(s,Y);ks,ky=(f(s+.05,Y)-k)/.05,(f(s,Y+.05)-k)/.05;z_=np.where(k<th,(th-k)/np.maximum(ks*ks+ky*ky,.05),0);s=s+np.clip(z_*ks,-.32,.32);Y=Y+np.clip(z_*ky,-.32,.32);kk=(k[:-1,:-1]+k[1:,1:]+k[1:,:-1]+k[:-1,1:]).ravel()/4>th;o=(of(Y) if of else 0*Y)+.035;q=g.at(np.clip(s,1e-4,g.L-1e-4) if not g.to else s,o);P=np.stack([q[...,0],Y,q[...,1]],-1);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3))
    if kk.any():add(P.reshape(-1,3),N,np.stack([s/TS.get(m,1.),Y/TS.get(m,1.)],-1).reshape(-1,2),griglia(nu,nv)[np.repeat(kk,2)],c,m)
def cannone(x,z,y,ry,k=1.):
    fe=col('#1e2225');le=col('#5e4128')
    with fr(x,y,z,ry=ry,s=k):
        tubo([[0,.80,-1.18],[0,.81,-1.02],[0,.83,-.55],[0,.835,-.5],[0,.86,.15],[0,.865,.2],[0,.90,1.15],[0,.905,1.28],[0,.91,1.36]],[.09,.21,.205,.18,.165,.145,.125,.165,.15],'ruggine',fe,10);sfera([0,.79,-1.26],.085,'ruggine',fe,6,4);disco([0,.91,1.365],.01,'ruggine',fe,4);nero([[[-.07,.84,1.37],[.07,.84,1.37],[.07,.98,1.37],[-.07,.98,1.37]]])
        scat([((s_*.25,.52,.05),(.11,.46,1.0),0) for s_ in(-1,1)]+[((s_*.25,.40,-.72),(.11,.26,.62),0) for s_ in(-1,1)]+[((0,.34,.3),(.5,.12,.14),0),((0,.34,-.7),(.5,.12,.14),0)],'assi',le,'fdrsa')
        for s_ in(-1,1):
            for q in(.38,-.62):tubo([[s_*.32,.2,q],[s_*.44,.2,q]] if s_>0 else [[s_*.44,.2,q],[s_*.32,.2,q]],.2,'assi',le*.8,9,cap=True)
def _rocca_mare():
    c,cq=PC*np.array([.97,.95,.92]),CQ*.96;fo=lambda x,z:suolo(x,z,True);y0=33.5
    with patina(vecchia(lambda x,z:fo(x,z)-.4,1.1,11.,1.25,1.1)):
        # corpo principale: cinque lati bastionati che escono dalla roccia
        g=Giro(RC);base=lambda s:np.minimum(fo(*g.at(s,0*s+2.).T)-2.4,31.);giro_di(g,[(2.,base),(0,31.8)],'mura',c,du=1.6,dv=1.6,gobbe=.13,lati=[0,1,2,3]);giro_di(g,[(.7,base),(0,31.8)],'mura',c,du=2.2,dv=2.,gobbe=.1,lati=[4,5]);cordone(g,31.8,.28,c=cq);cantoni(g,21.,31.5,2.05,0,c=cq,quali=[1,2,3,4])
        a,b=g.s[0],g.s[3];giro_di(g,[(0,31.8),(0,34.9)],'mura',c*1.02,du=1.6,dv=1.6,gobbe=.08,s0=a+5.,s1=b);giro_di(g,[(0,34.9),(-1.5,34.9)],'conci',cq*.95,du=2.2,s0=a+5.,s1=b);giro_di(g,[(-1.5,34.9),(-1.5,y0)],'mura',c*.9,du=2.4,dv=2.,s0=a+5.,s1=b);merli(g,34.9,0.,2.5,1.05,1.05,1.4,'mura',c*1.04,.12,'piano',a+6.,b,0.)
        ci=lambda s:33.4+1.9*vn(s*.42,0*s+6)*np.clip((g.s[4]-s)/6,.2,1)+.9*(vn(s*1.6,0*s+2)-.5);giro_di(g,[(0,31.8),(0,ci)],'mura',c*.96,du=.8,dv=1.2,gobbe=.12,lati=[3]);giro_di(g,[(0,ci),(-1.2,lambda s:ci(s)-.3),(-1.2,y0-.2)],'mura',c*.8,du=.8,dv=1.2,lati=[3])   # lato diroccato
        giro_di(g,[(0,31.8),(0,35.6)],'mura',c,du=2.4,dv=2.,lati=[4,5]);giro_di(g,[(0,35.6),(-.6,35.6),(-.6,y0)],'conci',cq*.9,du=2.6,dv=2.,lati=[4,5]);merli(g,35.6,0,1.4,.95,1.2,.6,'mura',c*1.04,.1,'piano',g.s[4],g.L,.6);piano(g,y0,'ciottoli',[.34,.31,.26],-.3)
        toppa(g,g.s[1]+1.2,g.s[1]+5.4,27.2,31.2,'mattoni',np.array([.50,.36,.27]),lambda Y:2.*np.clip((31.8-Y)/9.,0,1)*.98);toppa(g,g.s[2]+3.,g.s[2]+9.,28.4,33.6,'scrostato',np.array([.50,.45,.36]),lambda Y:2.*np.clip((31.8-Y)/7.4,0,1));toppa(g,g.s[1]+9.6,g.s[1]+13.6,31.6,34.7,'scrostato',np.array([.52,.46,.37]))
        for q in(2.4,7.,11.6):
            with g.su(g.s[1]+q,28.3,.86):cannoniera(1.25,1.05,c=cq,e=.2)
        for q in(3.2,8.6):
            with g.su(g.s[2]+q,29.2,.62):cannoniera(1.15,1.,c=cq,e=.2)
        # bastione tondo sul ciglio, due ordini di bocche da fuoco
        t=cerchio(164.5,-37.5,6.3,30);tb=lambda s:np.minimum(fo(*t.at(s,0*s+2.6).T)-2.6,25.);cinta(t,tb,31.8,35.1,2.7,c*1.03,cq,hp=1.2,hm=1.05,wm=2.3,qm=1.05,sp=1.4,ronda=4.9,rotti=.12,fess=0.,gob=.10,du=1.4);cordone(t,35.0,.2,c=cq)
        for f,v,o in((.96,28.2,.83),(.10,28.2,.83),(.83,28.2,.83),(.90,33.,0.),(.03,33.,0.),(.17,33.,0.),(.77,33.,0.)):_su(t,t.L*f,v,lambda:cannoniera(1.05,.95,c=cq,e=.2),o)
        toppa(t,t.L*.86,t.L*.985,29.6,33.8,'mattoni',np.array([.48,.35,.27]))
        # batteria bassa a mezzaluna, sul ciglio
        C=(179.5,-27.4);r=9.2;an=np.linspace(math.pi,0,25);h=Giro([(C[0]+r*math.cos(q),C[1]+r*math.sin(q)) for q in an],False,True);hb=lambda s:np.minimum(fo(*h.at(s,0*s+1.7).T)-2.8,22.8);yf=25.2;giro_di(h,[(1.6,hb),(0,24.6)],'mura',c*.98,du=1.4,dv=1.6,gobbe=.14);cordone(h,24.6,.25,c=cq);giro_di(h,[(0,24.6),(0,26.1)],'mura',c*1.03,dv=1.5);giro_di(h,[(0,26.1),(-1.4,26.1)],'conci',cq*.95);giro_di(h,[(-1.4,26.1),(-1.4,yf)],'mura',c*.9);merli(h,26.1,0.,2.5,1.1,1.05,1.35,'mura',c*1.04,.10,'piano',.05,h.L-.05,0.);piano(Giro([*h.p.tolist(),(188.4,-30.),(170.6,-30.)]),yf,'lastre',cq*.72)
        n=max(2,round((h.L-.1+1.1)/3.6));pp=(h.L-.1-2.5)/(n-1)
        for j in range(n-1):
            if j in(1,5) and n>7:continue
            q=.05+j*pp+2.5+(pp-2.5)/2;w=h.at(q,-1.75);v=h.no(q);cannone(float(w[0]),float(w[1]),yf,math.atan2(v[0],v[1]),1.12)
        for x,z in((174.2,-24.6),(185.,-24.4)):sf=[(0,0,0),(.26,0,0),(.13,0,.22),(.13,.2,.08)];[sfera([x+a_,yf+.13+b_,z+c_],.13,'ruggine',col('#1e2225'),6,4) for a_,b_,c_ in sf]
        # torre vecchia, caserma, polveriera, garitte
        q=quadro(181.5,-40.5,8.2,8.2,.1);cinta(q,30.,37.,48.6,1.1,c*.94,cq,becc=.8,hb=1.5,pb=1.35,ha=.7,hm=1.4,wm=1.4,qm=.92,du=1.5,rotti=.12,gob=.09)
        for k in(0,1,3):_su(q,q.s[k]+4.1,42.6,lambda:bifora(1.3,2.1,cq));_su(q,q.s[k]+2.,39.4,lambda:feritoia(c=cq));_su(q,q.s[k]+6.2,39.4,lambda:feritoia(c=cq))
        with fr(173.6,y0,-42.6,ry=.10):
            F=[(-4.6,-3.7,1.,2.4),(-2.3,-1.4,1.,2.4),(1.4,2.3,1.,2.4),(3.7,4.6,1.,2.4),(-.65,.65,0,2.5)];muro(11.4,4.6,F,'scrostato',np.array([.55,.44,.31]),passo=1.4);[(finestra(*f,cq,'#4a3a2c','aperta','#6b5a45') if f[2]>.1 else (spalle(*f,.3,'conci',cq,False),pian([-.65,0,-.28],[1.3,0,0],[0,2.5,0],'portone',col('#4a3524'),nu=1,nv=1,uv=(0,0,1,1)))) for f in F]
            for s_ in(-1,1):
                with fr(s_*5.7,0,-2.9,ry=s_*math.pi/2):muro(5.8,4.6,[],'scrostato',np.array([.55,.44,.31]))
            with fr(0,0,-5.8,ry=math.pi):muro(11.4,4.6,[],'scrostato',np.array([.55,.44,.31]))
            padiglione(11.4,5.8,4.6,2.,('coppi2',col('#d8b79a',.8)),.45);camino(-3.2,-2.,5.4,1.6);lampada([0,2.9,.5],.9)
        garitta(197.1,35.3,-33.3,1.,2.5,.9,c*1.05,cq,2.4);garitta(159.1,35.9,-33.6,.95,2.4,-.6,c*1.05,cq,2.2);garitta(187.6,35.3,-25.1,.85,2.2,.2,c*1.05,cq,2.)
        # porta di terra sul lato del paese
        with g.su(g.s[5]+6.2,0.):porta_arco(5.4,y0-3.3,y0+3.6,24.,1.25,3.3,c*1.05,cq,1.6,stemma=False,catene=False,sar=.0);box([0,y0-3.6,1.6],[2.8,.5,3.4],'assi',col('#6a5238'));lampada([0,y0+.9,.9],.9)
    # scala intagliata nella roccia fino all'approdo, tre rampe
    ro=None;bs=lambda x,z:0*np.asarray(x)-2.5
    with patina(vecchia(lambda x,z:0*x+.9,1.05,13.,1.3,.5)):
        scalata([(170.6,yf,-24.9),(168.8,yf,-24.9),(157.6,17.2,-24.9),(156.2,17.2,-24.9)],2.2,c=cq,cp=c,lati=(-1,),base=bs,sc=.4,corpo=ro);scalata([(156.2,17.2,-22.7),(157.6,17.2,-22.7),(166.6,10.4,-22.7),(168.4,10.4,-22.7)],2.2,c=cq,cp=c,lati=(1,),base=bs,sc=.4,corpo=ro);scalata([(168.2,10.4,-20.5),(166.6,10.4,-20.5),(156.4,1.7,-20.5),(153.6,1.7,-20.5)],2.2,c=cq,cp=c,lati=(-1,),base=bs,sc=.4,corpo=ro)
        for a,b,v in(((155.2,-27.5),(155.2,-21.7),17.2),):w=Giro([a,b],False);giro_di(w,[(1.2,-2.5),(0,v+.9)],'mura',c,du=1.3,dv=1.4,gobbe=.12);giro_di(w,[(0,v+.9),(-.4,v+.9),(-.4,v)],'conci',cq)
        _roccia([(157.8,-19.35),(170.4,-19.35)],lambda s:np.minimum(2.6+.853*s,10.2)-.3,lambda s:0*s-2.8,'falesia2',2.6,-1.2);w_=Giro([(156.4,-21.6),(168.2,-21.6)],False);scarico(w_,3.,4.4,3.4,5.6,.12,c,cq);edera(w_,5.8,9.4,6.4,11.6,.1);w_=Giro([(156.4,-23.8),(170.2,-23.8)],False);scarico(w_,9.6,12.2,3.2,4.2,.12,c,cq);_roccia([(155.1,-29.5),(155.1,-21.9)],lambda s:14.6+1.4*(vn(s*.5,0*s+2)-.5)-.35*s*0,lambda s:0*s-2.8,'falesia4',2.7,-1.1)
        w=Giro([(149.6,-15.6),(157.4,-15.6),(157.4,-22.),(149.6,-22.)]);giro_di(w,[(.35,-3.2),(0,1.3)],'blocchi',c*1.1,du=1.6,dv=1.5,gobbe=.08);giro_di(w,[(.06,1.3),(.06,1.7),(-.7,1.7)],'conci',cq*.95,du=1.7);piano(w,1.69,'lastre',cq*.7,-.65)
    for x,z in((150.6,-16.3),(156.4,-16.3)):tubo([[x,1.7,z],[x,2.05,z],[x,2.12,z]],[.13,.10,.19],'ruggine',col('#23282a'),9,cap=True)
    lampada([156.6,4.6,-18.8],.8);rod([156.6,1.7,-18.8],[156.6,4.7,-18.8],.05);box([156.6,4.7,-18.8],[.24,.34,.24],LAMPA,col([1.,.74,.40]))
    # asta e bandiera, verde fra le pietre, luci
    rod([183.6,48.4,-42.4],[183.6,58.4,-42.4],.08,'assi',col('#cfc8b8'),6);sfera([183.6,58.5,-42.4],.16,'ruggine',col('#a08038'),6,4);BANDIERE.append((183.6,58.1,-42.4,2.6,1))
    edera(g,g.s[1]+4.6,g.s[1]+8.8,25.5,33.4,0.,1.6,31.8);edera(t,t.L*.01,t.L*.09,20.,31.,0.,2.,31.8);edera(g,g.s[3]+4.,g.s[3]+11.,27.,33.5,0.,1.2,31.8)
    for x,z,yv,t_,h_ in((171.4,-46.8,y0,'ombrello',9.),(190.4,-44.6,y0,'leccio',5.6),(177.,-33.,y0,'ulivo',4.2),(190.,-35.6,y0,'palma',7.2)):albero(x,yv-.1,z,t_,h_)
    for i in range(46):
        x,z=rnd(200.,153.),rnd(-13.,-34.);v=float(fo(x,z))
        if v>6. and not(168.<x<191. and z>-31. and math.hypot(x-C[0],z-C[1])<r+1.) and v<30.:h_=rnd(1.9,.8);albero(x,v-h_*.3,z,pick(['macchia','macchia2','cespo','macchia2']),h_)
    for i in range(30):x=rnd(172.,146.);z=rnd(-13.,-20.) if x>158 else rnd(-11.,-27.);z=max(z,-15.) if 148<x<159 and z<-13 else z;ROCCE.append([x,rnd(.4,-1.2),z,rnd(2.1,.8)])
    faretti([(170.,26.6,-24.4),(178.,26.2,-23.),(186.4,26.2,-23.4),(161.,20.5,-27.4),(196.8,float(fo(198.4,-30.))+.6,-29.4)],3.2);faretti([(177.6,34.4,-35.2),(186.,34.4,-35.4)],2.8)
ISO=(-205.,40.,14.)  # scoglio della torre: x, z e raggio d'ingombro in acqua
def _torre_saracena():
    x,z,_=ISO;c,cq=PC*np.array([1.05,.99,.90]),CQ;g=cerchio(x,z,9.,40);L=g.L;yt=lambda s:7.6+2.2*(vn(np.sin(s/L*6.283)*1.6+3,np.cos(s/L*6.283)*1.6)-.5)+.8*(vn(s*.5,0*s)-.5);yb=lambda s:0*s-3.6
    for a,b,tag,dav,die,sp in((-.05,.38,'falesia2',4.6,-4.,False),(.30,.74,'falesia4',4.4,-4.4,True),(.66,1.02,'falesia2',4.8,-4.2,True)):rupe(g,a*L,b*L,tag,yt,yb,dav,die,sp,capi=1.5,smussa=.06,c=(.52,.49,.44))
    n=30;R_=[0.,2.5,5.,6.8,7.9,8.6];th=np.linspace(0,2*math.pi,n+1);X=np.array([[x+q*math.cos(t) for t in th] for q in R_]);Z=np.array([[z+q*math.sin(t) for t in th] for q in R_]);Y=np.array([[9.4-1.9*(q/9.8)**2+0*t for t in th] for q in R_])+1.1*(vn(X*.33,Z*.33)-.5)*np.clip(np.array(R_)/5,0,1)[:,None];Y[-1]-=3.4;P=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3));N[:n+1]=[0,1,0];N*=np.sign(N[:,1:2]+1e-9);F=griglia(n,len(R_)-1);p=P.reshape(-1,3);f=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]).sum(0)
    with gruppo('colline'):add(p,N,p[:,[0,2]]/8.,F if f[1]>0 else F[:,::-1],[.5,.5,.5],TERRA)
    with patina(vecchia(lambda a,b:0*a+8.6,1.15,17.,1.4,1.)):
        g=cerchio(x,z,4.7,28);giro_di(g,[(1.7,6.),(0,15.4)],'mura',c,dv=1.3,gobbe=.10);cordone(g,15.4,.24,c=cq);giro_di(g,[(0,15.4),(-.35,22.)],'mura',c*1.02,dv=1.3,gobbe=.08);g2=cerchio(x,z,4.36,28);giro_di(g2,[(-.02,21.7),(-.02,23.66)],'mura',c*.9,dv=1.3);beccatelli(g2,23.6,.8,1.5,1.2,.4,c=cq,ha=.62);giro_di(g2,[(.8,23.6),(.8,24.6)],'mura',c*1.05);merli(g2,24.6,.8,1.5,1.,1.3,.6,'mura',c*1.05,.28);giro_di(g2,[(.2,24.6),(.2,23.7),(-4.,23.7)],'lastre',cq*.7,dv=2.)
        for f,v,q in((.02,18.4,lambda:bifora(1.05,1.7,cq,archi=1)),(.13,17.,lambda:feritoia(c=cq)),(.9,16.8,lambda:feritoia(c=cq,croce=True)),(.77,18.6,lambda:bifora(1.,1.6,cq,archi=1)),(.62,17.2,lambda:feritoia(c=cq)),(.38,18.,lambda:feritoia(c=cq)),(.96,12.2,lambda:cannoniera(.9,.85,c=cq)),(.2,12.4,lambda:cannoniera(.9,.85,c=cq))):_su(g,g.L*f,v,q,-.1 if v>15 else .68)
        t=cerchio(x-1.6,z-1.5,1.55,14);giro_di(t,[(0,23.6),(0,27.2)],'mura',c*1.02,dv=1.4);cordone(t,27.2,.13,c=cq,n=3);giro_di(t,[(.14,27.3),(-.5,28.2),(-1.42,28.7)],'conci',cq,dv=.8);_su(t,t.L*.95,25.,lambda:feritoia(c=cq,h=1.2));_su(t,t.L*.2,25.,lambda:feritoia(c=cq,h=1.2))
        # porta alta, scala di pietra staccata e ponticello di legno
        with g.su(g.L*.27,15.7,-.05):scat([((s_*.78,1.05,.08),(.4,2.1,.2),0) for s_ in(-1,1)]+[((0,2.3,.1),(2.,.42,.24),0)],'conci',cq*1.1,'fdsab');pian([-.58,0,.05],[1.16,0,0],[0,2.1,0],'particolari',[.5,.5,.5],nu=1,nv=1,uv=(.002,.127,.248,.498)) if 'particolari' in S else None
        scalata([(x+7.8,8.4,z+7.),(x+8.3,8.4,z+6.),(x+8.3,15.6,z-2.4),(x+8.3,15.6,z-4.)],1.7,c=cq,cp=c,base=lambda a,b:0*np.asarray(a)+5.5,sc=.4)
    a=np.array([x+7.5,z-1.9]);b=np.array([x+4.5,z-.9]);d=(b-a)/np.hypot(*(b-a));scat([((float(a[0]+d[0]*(.2+i*.34)),15.62,float(a[1]+d[1]*(.2+i*.34))),(.28,.08,1.5),math.atan2(-d[1],d[0])) for i in range(9)],'assi',col('#7a5f42'),'fdsab')
    for s_ in(-1,1):rod([a[0],15.5,a[1]+s_*.55],[b[0],15.5,b[1]+s_*.55],.07,'assi',col('#5a4632'),5);rod([a[0],16.5,a[1]+s_*.68],[b[0],16.6,b[1]+s_*.68],.03,'assi',col('#5a4632'),4)
    # braciere di guardia in cima
    fx,fz=x+1.9,z+1.7;[rod([fx+math.cos(q)*.42,23.7,fz+math.sin(q)*.42],[fx+math.cos(q)*.30,25.3,fz+math.sin(q)*.30],.035) for q in(0,2.09,4.19)];tubo([[fx,25.2,fz],[fx,25.6,fz]],[.26,.46],'ruggine',FERRO,9);tubo([[fx,25.45,fz],[fx,25.75,fz],[fx,26.15,fz]],[.36,.30,.03],LAMPA,col([1.3,.50,.12]),7);lampada([fx,26.,fz],1.5);lampada([x+6.4,18.2,z-1.4],.6)
    for i in range(20):q,r=rnd(6.28),rnd(7.8,5.8);a,b=x+math.cos(q)*r,z+math.sin(q)*r;h=rnd(1.8,.8);albero(a,9.-1.9*(r/9.8)**2-h*.3,b,pick(['macchia','macchia2','cespo']),h) if not(a>x+6.4 and abs(b-z)<8) else None
    for i in range(52):q,r=rnd(6.28),rnd(15.4,11.);ROCCE.append([x+math.cos(q)*r,lerp(1.,-1.6,(r-11.)/4.4)+rnd(.3,-.3),z+math.sin(q)*r,rnd(2.3,.8)])
    faretti([(x+6.4,10.4,z+7.4),(x-5.6,10.4,z+7.2)],2.2)
# ───────── testate dei moli: torretta a fasce col portoncino, scala con gabbia, ballatoio, lanterna; attorno quel che serve a chi ci lavora
_uv=lambda a,b,c,d:(a/512+.002,1-d/512+.002,c/512-.002,1-b/512-.002)
def _quad(w,h,uv,z=.02,k=.5):pian([-w/2,0,z],[w,0,0],[0,h,0],'particolari',[k,k,k],nu=1,nv=1,uv=uv) if 'particolari' in S else None
def testata(mi):
    e=MOLE[mi][4];sx=-1 if mi else 1;cc=col('#2f8a52' if mi else '#c23327');bi=col('#efeae0');cq=CQ*1.02;y0=2.02;av=math.atan2(sx*.62,.78);dt=math.atan2(-sx*.95,-.31)  # av: verso chi arriva dal largo; dt: verso il molo
    with fr(e[0],0,e[1]):
        with patina(vecchia(lambda x,z:0*x+.3,1.,20.+mi,1.2,.35)):
            g=cerchio(0,0,5.3,36);giro_di(g,[(.62,-3.3),(.18,.5),(.06,1.45)],'conci',cq*.72,du=1.4,dv=.9);cordone(g,1.62,.17,c=cq*.95,n=4);giro_di(g,[(.06,1.78),(.06,y0),(-.62,y0)],'conci',cq*.92,dv=1.);piano(g,y0-.004,'lastre',cq*.66,-.6)
            q0=av-1.75;h=Giro([(5.2*math.sin(q0+3.5*j/18),5.2*math.cos(q0+3.5*j/18)) for j in range(19)],False,True);h=Giro(h.p[::-1],False,True) if h.no(1.)@np.array([math.sin(q0+.2),math.cos(q0+.2)])<0 else h
            giro_di(h,[(.02,y0),(0,y0+.86),(.07,y0+.88),(.07,y0+1.02),(-.52,y0+1.02),(-.52,y0+.88),(-.45,y0+.86),(-.45,y0)],'conci',cq*.98,du=1.5,dv=1.)   # parapetto dal lato del mare
            for r,a,b in((2.45,y0,y0+.26),(2.05,y0+.26,y0+.52)):g=cerchio(0,0,r,8,math.pi/8);g.to=False;giro_di(g,[(.05,a),(.05,b-.06),(0,b),(-.6,b)],'conci',cq*1.05,du=2.)
            b=y0+.52;g=cerchio(0,0,1.34,24)
            for j in range(4):a=b+j*.42;giro_di(g,[(.10-.02*j,a+.03),(.10-.02*j,a+.39),(.04-.02*j,a+.42)],'conci',cq*(1.06 if j%2 else .98),dv=1.)
            cordone(g,b+1.80,.12,c=cq*1.08,n=3,o=.0)
        t=b+1.9;prof=[(1.24,t),(1.15,t+1.5),(1.08,t+3.0),(1.02,t+4.5),(1.00,t+4.9)]
        with patina(vecchia(None,.55,20.+mi,1.5,.5,.3)):
            for j,(c_) in enumerate((cc,bi,cc)):
                a,b_=t+j*1.633,t+(j+1)*1.633;R=lambda v:lerp(1.24,1.0,(v-t)/4.9);tubo([[0,a,0],[0,(a+b_)/2,0],[0,b_,0]],[R(a),R((a+b_)/2),R(b_)],'intonaco',c_,24);v=t+4.9
            g=cerchio(0,0,1.0,24);giro_di(g,[(0,v-.42),(.10,v-.36),(.20,v-.16),(.52,v+.02),(.60,v+.06),(.60,v+.24),(-.7,v+.24)],'conci',cq*1.12,dv=1.)
        v+=.24
        for j in range(12):a=2*math.pi*j/12;rod([math.sin(a)*1.5,v,math.cos(a)*1.5],[math.sin(a)*1.5,v+.98,math.cos(a)*1.5],.022,c=bi,n=4)
        for q in(.36,.68,.98):_anello(1.5,v+q,.018 if q<.9 else .028,20,'ruggine',bi,4)
        # lanterna: tamburo, vetri coi montanti, lampada, cupolino, parafulmine, pannello
        tubo([[0,v,0],[0,v+.42,0],[0,v+.46,0],[0,v+.52,0]],[.62,.60,.70,.70],'intonaco',cc,18);disco([0,v+.52,0],.70,'intonaco',cc,18);tubo([[0,v+.52,0],[0,v+.70,0],[0,v+1.10,0],[0,v+1.24,0]],[.16,.24,.24,.12],LAMPA,col([.05,1.15,.28] if mi else [1.25,.06,.035]),12)
        for j in range(8):a=2*math.pi*j/8;rod([math.sin(a)*.54,v+.52,math.cos(a)*.54],[math.sin(a)*.54,v+1.34,math.cos(a)*.54],.022,c=cc,n=4)
        _anello(.54,v+.93,.014,16,'ruggine',cc,3);tubo([[0,v+1.32,0],[0,v+1.38,0],[0,v+1.44,0],[0,v+1.62,0],[0,v+1.80,0],[0,v+1.90,0]],[.60,.76,.74,.58,.28,.10],'intonaco',cc,18);disco([0,v+1.33,0],.6,'ruggine',bi*.6,18,-1);sfera([0,v+1.96,0],.10,'ruggine',bi,8,5);rod([0,v+2.,0],[0,v+3.3,0],.018,c=bi,n=4)
        with fr(0,v+2.7,0,ry=.5+mi):rod([-.42,0,0],[.42,0,0],.012,c=FERRO,n=3);tri([.40,.10,0],[.40,-.10,0],[.62,0,0],'ruggine',FERRO);tri([.40,-.10,0],[.40,.10,0],[.62,0,0],'ruggine',FERRO)
        with fr(math.sin(dt+1.2)*1.5,v+.98,math.cos(dt+1.2)*1.5,ry=2.6 if mi else -2.6):
            with fr(0,.45,0,rx=-.75):_quad(.95,.62,_uv(192,256,256,352),.03,.62);box([0,.31,0],[1.,.66,.05],'ruggine',bi*.8,f='xXyYz')
            rod([0,0,0],[0,.5,0],.025,c=bi,n=4)
        lampada([0,v+.95,0],.05);lampada([math.sin(dt)*1.9,y0+2.95,math.cos(dt)*1.9],.75)
        # portoncino verso il molo, targa, oblo', numero
        with fr(0,0,0,ry=dt):
            for j,(z_,w_) in enumerate(((2.35,1.5),(1.98,1.3))):box([0,y0+.13+.26*j,z_],[w_,.26,.5],'conci',cq,f='xXYZ')
            scat([((q*.56,y0+1.50,1.26),(.26,2.02,.42),0) for q in(-1,1)]+[((0,y0+2.62,1.26),(1.56,.28,.50),0),((0,y0+2.80,1.24),(1.74,.10,.62),0)],'conci',cq*1.14,'fdsab');pian([-.43,y0+.5,1.40],[.86,0,0],[0,1.98,0],'portone',cc*.8,nu=1,nv=1,uv=(0,0,1,1))
            box([0,y0+3.02,1.5],[.16,.22,.22],LAMPA,col([1.,.74,.40]));box([0,y0+3.16,1.5],[.26,.06,.30],'ruggine',FERRO)
            with fr(0,t+3.55,1.09):_oculo(.30,.46)
        with fr(0,0,0,ry=av):
            with fr(0,y0+1.05,1.46):_quad(1.9,.24,_uv(256,256+mi*32,512,288+mi*32),.03,.55);box([0,.12,0],[2.0,.32,.05],'ruggine',FERRO,f='xXyYz')
            with fr(0,t+1.95,1.14):_quad(.86,.86,_uv(256+mi*64,320,320+mi*64,384),.05,.52);box([0,.43,.02],[.94,.94,.05],'ruggine',bi*.7,f='xXyYz')
            with fr(0,t+3.75,1.07):_oculo(.30,.46)
        # scala a pioli con la gabbia, sul fianco riparato
        with fr(0,0,0,ry=dt+1.25):
            z_=lambda q:lerp(1.62,1.55,(q-y0)/(v-y0));[rod([q,y0+.5,1.60],[q,v+1.0,1.60],.022,c=bi,n=4) for q in(-.24,.24)];n=int((v-y0-.4)/.32);[rod([-.24,y0+.7+j*.32,1.60],[.24,y0+.7+j*.32,1.60],.014,c=bi,n=3) for j in range(n)]
            for j in range(6):tubo([[-.24,y0+2.7+j*.88,1.60],[-.40,y0+2.7+j*.88,1.86],[-.24,y0+2.7+j*.88,2.16],[0,y0+2.7+j*.88,2.26],[.24,y0+2.7+j*.88,2.16],[.40,y0+2.7+j*.88,1.86],[.24,y0+2.7+j*.88,1.60]],.013,'ruggine',bi,3)
            for q,w_ in((-.40,1.86),(0,2.26),(.40,1.86)):rod([q,y0+2.7,w_],[q,y0+2.7+5*.88,w_],.011,c=bi,n=3)
        # arredo del piazzale: bitte, salvagente, cartello, panchina, asta di marea, scaletta in acqua, lapide, parabordi
        P=lambda a,r:(math.sin(a)*r,math.cos(a)*r);ba=dt-sx*1.25
        for a in(ba,ba+sx*.75):x,z=P(a,4.35);tubo([[x,y0,z],[x,y0+.36,z],[x,y0+.44,z],[x,y0+.52,z]],[.17,.13,.24,.20],'ruggine',col('#23282a'),10,cap=True)
        x,z=P(av-sx*.95,4.15);rod([x,y0,z],[x,y0+1.9,z],.04,c=bi,n=6)
        with fr(x,y0,z,ry=av-sx*.95+math.pi):box([0,1.42,0],[.92,1.0,.06],'assi',bi*.95);ogg('lifebuoy',[0,1.45,.10],s=.95,come='salvagente',c=G*1.25)
        x,z=P(dt+sx*.62,4.2);rod([x,y0,z],[x,y0+2.3,z],.03,c=col('#9aa0a0'),n=5)
        with fr(x,y0+1.62,z,ry=dt+sx*.2):_quad(1.15,.575,_uv(384,320,512,384),.035,.55);box([0,.29,0],[1.17,.6,.03],'ruggine',col('#9aa0a0'),f='xXyYz')
        if mi:
            q=np.linspace(0,2*math.pi,25)[:-1];x,z=P(av,3.5);add(np.r_[[[x,y0+.012,z]],np.stack([x+np.sin(q)*.95,0*q+y0+.012,z+np.cos(q)*.95],1)],[0,1,0],np.r_[[[.75,.125]],np.stack([.75+np.sin(q)*.112,.125-np.cos(q)*.112],1)],[[0,1+j,1+(j+1)%24] for j in range(24)],[.42,.42,.42],'particolari') if 'particolari' in S else None
        else:
            with fr(*[P(av,4.3)[0],y0,P(av,4.3)[1]],ry=av+math.pi):box([0,.62,0],[1.05,1.24,.26],'conci',cq*1.05,f='xXyYzZ');box([0,.08,0],[1.4,.16,.5],'conci',cq*.95,f='xXYzZ') 
            with fr(*[P(av,4.3)[0],y0+.36,P(av,4.3)[1]],ry=av+math.pi):_quad(.9,.70,_uv(128,352,256,448),.14,.55)
        with fr(*[P(av+sx*.75,3.9)[0],y0,P(av+sx*.75,3.9)[1]],ry=av+sx*.75+math.pi):ogg('painted_wooden_bench',[0,0,0],s=1.,come='painted_wooden_bench') if 'painted_wooden_bench' in OG else (box([0,.44,0],[1.6,.08,.42],'assi',col('#6d8f86')),scat([((q,.2,0),(.10,.4,.36),0) for q in(-.62,.62)],'conci',cq,'fdrs'))
        a=ba+sx*.38;n_=np.array([math.sin(a),0,math.cos(a)]);d_=np.array([math.cos(a),0,-math.sin(a)]);
        for q in(-.22,.22):rod((n_*5.62+d_*q+[0,-1.6,0]).tolist(),(n_*5.50+d_*q+[0,y0+.75,0]).tolist(),.024,c=col('#9aa0a0'),n=5);tubo([(n_*5.50+d_*q+[0,y0+.75,0]).tolist(),(n_*5.3+d_*q+[0,y0+.92,0]).tolist(),(n_*4.9+d_*q+[0,y0+.75,0]).tolist(),(n_*4.8+d_*q+[0,y0,0]).tolist()],.024,'ruggine',col('#9aa0a0'),5)
        for j in range(11):rod((n_*5.6+d_*-.22+[0,-1.2+j*.3,0]).tolist(),(n_*5.6+d_*.22+[0,-1.2+j*.3,0]).tolist(),.016,c=col('#9aa0a0'),n=4)
        with fr(*(n_*5.52+d_*1.2+[0,0,0]).tolist(),ry=a):_quad(.34,2.1,_uv(448,0,512,256),.05,.5) if 'particolari' in S else None
        for q in(-1.2,-.4,.5,1.1):b2=a+q*.42;ogg('old_tyre',[math.sin(b2)*5.62,.78,math.cos(b2)*5.62],ry=b2,s=1.35,come='gomma',c=G*1.2) if abs(q)>.3 else None
    for i in range(44):
        t_,r=rnd(6.28),rnd(8.6,6.2);d=(t_-a+math.pi)%(2*math.pi)-math.pi
        if abs(d)<.62:continue
        ROCCE.append([e[0]+math.sin(t_)*r,lerp(.85,-1.5,(r-6.2)/2.4)+rnd(.25,-.25),e[1]+math.cos(t_)*r,rnd(1.6,.85)])
_molo0=molo
def molo(mi):  # il corpo del molo resta quello; la testata vecchia si scarta e si rifa'
    n0={k:(len(g['P']),g['n']) for k,g in GRP.items()};r0=len(ROCCE);_molo0(mi);e=MOLE[mi][4]
    for k,g in GRP.items():
        a=n0.get(k,(0,0))[0]
        for j in range(a,len(g['P'])):
            p=g['P'][j];d=np.hypot(p[:,0]-e[0],p[:,2]-e[1])
            if d.max()<5.75:g['P'][j]=p*0.+[e[0],-30.,e[1]];g['I'][j]=g['I'][j][:0]   # i vertici restano per non spostare gli indici, i triangoli no
    ROCCE[r0:]=[q for q in ROCCE[r0:] if math.hypot(q[0]-e[0],q[2]-e[1])>8.6];_mio(testata)(mi)
# ───────── viadotto: sei arcate in curva sopra la cala a levante del paese, fra due bocche di galleria
VY=34.;_vc=np.array([118.6,-107.7]);_vr=43.4;_va=math.radians(155.6);VL=79.6;_vo=14.
def _via():  # asse del binario: s=0 all'imbocco di ponente; fuori = verso il mare
    return Giro([(_vc[0]+_vr*math.cos(_va-q/_vr),_vc[1]+_vr*math.sin(_va-q/_vr)) for q in np.linspace(-_vo,VL+8.,64)],False,True)
def viadotto(*a,**k):
    global TRENO;g=_via();p,q=g.at(np.array(_vo+15.),0.),g.at(np.array(_vo+64.),0.);TRENO=[float(p[0]),VY+.475,float(p[1]),float(q[0]),float(q[1]),*_vc.tolist(),_vr,_va,15.25,62.75]  # i primi cinque come prima, poi centro e raggio della curva, angolo di partenza, imbocchi delle gallerie
    for s_ in np.arange(_vo+7.,g.L,5.):x,z=g.at(np.array(s_),0.);CASE.append((float(x),float(z),5.2))
def _casello(g,s,y,o):  # casa cantoniera rossa sopra l'imbocco di ponente, col terrazzino e l'orto del casellante
    w,d,h=5.4,4.3,3.75;oc=col('#a5432f')*.95;cq=CQ*1.1;ve='#3a5a4a'
    with g.su(s,y,o),patina(vecchia(None,.7,4.,1.2,.5,.3)):
        F=[(-2.15,-1.2,1.,2.5),(-.52,.52,.12,2.45),(1.2,2.15,1.,2.5)];muro(w,h,F,'intonaco2',oc,passo=1.2,y0=-.6)
        with fr(0,.12,0):porta(-.52,.52,2.33,.22,ve)
        [finestra(*F[i],AVO,ve,'aperta','#efeae0') for i in(0,2)]
        for sx in(1,-1):
            with fr(sx*w/2,0,-d/2,ry=sx*math.pi/2):f=(-.5,.5,1.,2.5);muro(d,h,[f],'intonaco2',oc,passo=1.4,y0=-.6);finestra(*f,AVO,ve,'aperta' if sx>0 else 'chiusa','#efeae0')
        with fr(0,0,-d,ry=math.pi):muro(w,h,[],'intonaco2',oc,passo=1.8,y0=-.6)
        q=Giro([(-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d)]);cantoni(q,0,h-.35,0,0,(.52,.34),.38,.04,c=cq);giro_di(q,[(.08,-.6),(.08,.55),(0,.62)],'conci',cq*.85,du=2.2);giro_di(q,[(.02,h-.42),(.12,h-.34),(.12,h-.05)],'cemento',AVO*.9,du=2.4)
        padiglione(w,d,h,1.35,('coppi',col('#d8b79a',.72)),.38);camino(1.5,-2.9,h+.3,1.3);lampada([0,2.75,.7],.8);box([0,2.75,.16],[.14,.22,.22],LAMPA,col([1.,.74,.40]))
    with gruppo('minuto'),g.su(s,y,o):
        ringhiera((-3.4,2.1),(3.4,2.1),.12,1.0);box([-2.9,.42,.75],[1.2,.09,.4],'assi',col('#8a6a48'));[box([-2.9+q,.2,.75],[.1,.4,.36],'assi',col('#6d5238')) for q in(-.45,.45)]
        for q in(-1.05,1.05,2.6):tubo([[q,.06,.55],[q,.5,.55]],[.17,.23],'coppi',col('#c98a62'),9);albero(*mondo([q,.42,.55]).tolist(),pick(['oleandro','cespo']),rnd(1.1,.7))
def _viadotto():
    g=_via();gi=Giro(g.p[::-1],False,True);c,cq=PC*np.array([1.03,.98,.93]),CQ*1.02;w=4.7;pa=9.5;s0=_vo+15.25;n=5;pw=1.9;r=(pa-pw)/2;yc=VY-1.75;ys=yc-r-.55;M=lambda s,y,o:[*(lambda p:(float(p[0]),float(y),float(p[1])))(g.at(np.array(float(s)),float(o)))];S0,S1=s0-.4,s0+n*pa+.4
    with patina(vecchia(lambda x,z:suolo(x,z)-.4,1.05,24.,1.4,1.)):
        for i in range(n+1):
            s=s0+i*pa;q=np.array([M(s+a*pw/2,0,b*w/2) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))])[:,[0,2]];yb=float(np.min(suolo(q[:,0],q[:,1])))-1.6
            if 0<i<n and yb<ys-1:
                k=Giro(q);sc=(ys-yb)*.034;giro_di(k,[(sc,yb),(0,ys)],'mura',c,du=1.2,dv=1.5,gobbe=.03);cantoni(k,yb+1.2,ys-.5,sc*.95,0,(.75,.45),.5,.04,c=cq);giro_di(k,[(0,ys-.42),(.20,ys-.26),(.20,ys),(-.9,ys)],'conci',cq*1.05,dv=1.)
                if ys-yb>13:giro_di(k,[(sc*.52,yb+(ys-yb)*.48-.2),(sc*.52+.13,yb+(ys-yb)*.48-.1),(sc*.52+.13,yb+(ys-yb)*.48+.22),(sc*.48-.05,yb+(ys-yb)*.48+.32)],'conci',cq,dv=1.)
            for f in(1,-1):  # lesene sopra le pile, fino alla cornice
                A,B=s-f*pw*.36,s+f*pw*.36;esa([[M(A,ys if 0<i<n else yb,f*(w/2+.20)),M(B,ys if 0<i<n else yb,f*(w/2+.20)),M(B,ys if 0<i<n else yb,f*w/2),M(A,ys if 0<i<n else yb,f*w/2),M(A,VY-.95,f*(w/2+.20)),M(B,VY-.95,f*(w/2+.20)),M(B,VY-.95,f*w/2),M(A,VY-.95,f*w/2)]],'conci',cq*.98,'fds')
        t=np.linspace(0,math.pi,15)
        for i in range(n):
            sm=s0+(i+.5)*pa;ax=sm-np.cos(t)*r;ay=ys+.55+np.sin(t)*r
            for f in(1,-1):
                sx=np.r_[sm-pa/2,sm-r,ax,sm+r,sm+pa/2];yy=np.r_[ys,ys,ay,ys,ys];q=np.array([M(a,b,f*w/2) for a,b in zip(sx,yy)]);u=np.array([M(a,VY-.9,f*w/2) for a in sx]);nn=np.array([[*(lambda v:(v[0]*f,0.,v[1]*f))(g.no(a))] for a in sx]);F=griglia(len(sx)-1,1);add(np.r_[q,u],np.r_[nn,nn],np.r_[np.stack([sx/5.,yy/5.],1),np.stack([sx/5.,0*sx+(VY-.9)/5.],1)],F if f>0 else F[:,::-1],c,'mura')
                V=[];K=13
                for j in range(K):
                    a,b=(j+.04)*math.pi/K,(j+.96)*math.pi/K;a,b=(a,b) if f>0 else (math.pi-a,math.pi-b);th=.62 if j==K//2 else .50;e=.13 if j==K//2 else .07;W=lambda t_,q_,o_:M(sm-math.cos(t_)*(r+q_),ys+.55+math.sin(t_)*(r+q_),f*(w/2+o_));V.append([W(a,-.03,e),W(b,-.03,e),W(b,-.03,-.3),W(a,-.03,-.3),W(a,th,e),W(b,th,e),W(b,th,0),W(a,th,0)])
                esa(V,'conci',[cq*(.88+.30*_rr.random()) for _ in V],'fdsab')
            q=np.array([M(a,b,-w/2) for a,b in zip(ax,ay)]);u=np.array([M(a,b,w/2) for a,b in zip(ax,ay)]);nn=np.array([(lambda d:[d[0]*math.cos(a),-math.sin(a),d[1]*math.cos(a)])((lambda v:(v[1],-v[0]))(g.no(sm))) for a in t]);add(np.r_[q,u],np.r_[nn,nn],np.stack([np.r_[t,t]*r/5.,np.r_[0*t,0*t+w]/5.],1),griglia(14,1),c*.86,'mura')
        # cornice su mensoline, parapetto, massicciata
        V=[]
        for f,st in((1,.95),(-1,1.9)):
            for a in np.arange(S0+.3,S1-.3,st):V.append([M(a-f*.14,VY-.92,f*(w/2+.10)),M(a+f*.14,VY-.92,f*(w/2+.10)),M(a+f*.14,VY-.92,f*w/2),M(a-f*.14,VY-.92,f*w/2),M(a-f*.14,VY-.50,f*(w/2+.38)),M(a+f*.14,VY-.50,f*(w/2+.38)),M(a+f*.14,VY-.50,f*w/2),M(a-f*.14,VY-.50,f*w/2)])
        esa(V,'conci',cq,'fdsb')
        for k,a,b in((g,S0,S1),(gi,g.L-S1,g.L-S0)):
            h=w/2;P_=dict(s0=a,s1=b,du=1.6);giro_di(k,[(h,VY-.95),(h,VY-.50),(h+.44,VY-.50),(h+.48,VY-.22),(h+.30,VY-.20)],'conci',cq*1.03,dv=1.2,**P_);giro_di(k,[(h+.30,VY-.20),(h+.28,VY+.82)],'mura',c*1.06,dv=1.2,**P_);giro_di(k,[(h+.36,VY+.82),(h+.36,VY+.98),(h-.10,VY+.98),(h-.10,VY+.82)],'conci',cq*1.1,dv=1.,**P_);giro_di(k,[(h-.04,VY+.82),(h-.04,VY)],'mura',c*.9,dv=1.2,**P_)
    for k,a,b in((g,S0-5,S1+5),(gi,g.L-S1-5,g.L-S0+5)):giro_di(k,[(w/2,VY),(1.55,VY),(1.2,VY+.26),(0,VY+.26)],'ciottoli',np.array([.30,.28,.26]),s0=a,s1=b,du=2.4,dv=1.2)
    with gruppo('minuto'):
        V=[]
        for a in np.arange(S0-4,S1+4,.72):V.append([M(a-.12,VY+.2,1.05),M(a+.12,VY+.2,1.05),M(a+.12,VY+.2,-1.05),M(a-.12,VY+.2,-1.05),M(a-.12,VY+.34,1.05),M(a+.12,VY+.34,1.05),M(a+.12,VY+.34,-1.05),M(a-.12,VY+.34,-1.05)])
        esa(V,'assi',col('#5e4f41')*.9,'fdsa');q=np.linspace(S0-4,S1+4,44)
        for o in(-.72,.72):tubo([M(a,VY+.42,o) for a in q],.055,'ruggine',col('#8b7766'),4)
        # linea aerea: pali, mensole, corda portante e filo di contatto
        pl=[s0+i*pa for i in(0,2,4,5)]
        for a in pl:
            tubo([M(a,VY-.1,-w/2-.05),M(a,VY+6.9,-w/2-.05)],[.13,.09],'ruggine',col('#7f8a86'),6);rod(M(a,VY+6.5,-w/2),M(a,VY+5.75,.1),.035,c=col('#7f8a86'),n=4);rod(M(a,VY+5.45,-w/2),M(a,VY+5.5,.35),.03,c=col('#7f8a86'),n=4);rod(M(a,VY+5.75,0),M(a,VY+6.4,0),.05,c=col('#6b3a2a'),n=5)
        for a,b in zip([pl[0]-8.,*pl],[*pl,pl[-1]+8.]):
            t_=np.linspace(0,1,9);tubo([M(a+(b-a)*u,VY+6.35-2.*u*(1-u)*(b-a)/19.,0) for u in t_],.018,'ruggine',col('#3a3a36'),3);[rod(M(a+(b-a)*u,VY+6.35-2.*u*(1-u)*(b-a)/19.,0),M(a+(b-a)*u,VY+5.45,0),.010,c=col('#3a3a36'),n=3) for u in t_[1:-1]]
        tubo([M(a,VY+5.45,0) for a in np.linspace(pl[0]-8,pl[-1]+8,30)],.018,'ruggine',col('#5a4a3a'),3)
        for i in(1,3):  # piazzole di rifugio, a sbalzo dal parapetto
            with g.su(s0+i*pa,VY-.08,w/2+.36):
                box([0,-.08,.5],[1.9,.16,1.1],'lastre',cq*.8,f='xXyYZ')
                for q_ in(-.7,.7):tubo([[q_,-.14,.95],[q_,-.75,.05]],.05,'ruggine',FERRO,5)
                ringhiera((-.95,1.02),(.95,1.02),0,1.05);ringhiera((-.95,0),(-.95,1.02),0,1.05);ringhiera((.95,1.02),(.95,0),0,1.05)
    # bocche di galleria con la volta in pietra e i muri d'ala; verso monte la galleria artificiale coperta di terra
    for se,vs,ln in((s0-.1,1,7.6),(s0+n*pa+.1,-1,20.)):
        p=g.at(np.array(se),0.);nn=g.no(se);d=np.array([nn[1],-nn[0]])*vs;a,b=(max(se-ln,.1),se) if vs>0 else (se,min(se+ln,g.L-.1));H_=7.9
        with patina(vecchia(lambda x,z:suolo(x,z)-.4,1.05,27.,1.5,1.)):
            for k,u,v in((g,a,b),(gi,g.L-b,g.L-a)):giro_di(k,[(4.6,lambda s,k=k:np.minimum(suolo(*k.at(s,0*s+4.8).T)-1.5,VY+2)),(4.2,VY+H_-1.)],'mura',c*.98,s0=u,s1=v,du=1.6,dv=1.6,gobbe=.06);giro_di(k,[(4.32,VY+H_-1.),(4.32,VY+H_-.75),(3.7,VY+H_-.75)],'conci',cq,s0=u,s1=v,du=2.)
            with fr(float(p[0]),VY,float(p[1]),ry=math.atan2(d[0],d[1])):
                muro(9.2,H_,[(-2.6,2.6,-.4,5.9)],'mura',c*1.02,passo=1.4,y0=-4.);arco(-2.6,2.6,5.9,2.6,1.6,'mura',c*.9,12);spalle(-2.6,2.6,-.4,3.4,1.6,'mura',c*.8,False);nero([[[-2.7,-.4,-1.5],[2.7,-.4,-1.5],[2.7,6.,-1.5],[-2.7,6.,-1.5]]],(.006,.006,.007));V=[]
                for j in range(15):a_,b_=(j+.03)*math.pi/15,(j+.97)*math.pi/15;W=lambda t_,q_,o_:[-math.cos(t_)*(2.6+q_),3.3+math.sin(t_)*(2.6+q_),o_];e=.24 if j==7 else .14;h_=.95 if j==7 else .72;V.append([W(a_,-.02,e),W(b_,-.02,e),W(b_,-.02,-.4),W(a_,-.02,-.4),W(a_,h_,e),W(b_,h_,e),W(b_,h_,0),W(a_,h_,0)])
                esa(V,'conci',[cq*(.9+.28*_rr.random()) for _ in V],'fdsab');box([0,H_-.55,.12],[9.7,.34,.5],'conci',cq*1.06,sub=3);scat([((q_*3.05,1.45,.07),(.62,3.7,.2),0) for q_ in(-1,1)]+[((q_*4.3,1.7,.12),(.9,11.2,.34),0) for q_ in(-1,1)],'conci',cq,'fdsa');cap=np.array([[-4.6,H_,.0],[4.6,H_,.0]]);esa([[[-4.9,H_-.02,.34],[4.9,H_-.02,.34],[4.9,H_-.02,-.5],[-4.9,H_-.02,-.5],[-4.9,H_+.24,.34],[4.9,H_+.24,.34],[4.9,H_+.24,-.5],[-4.9,H_+.24,-.5]]],'conci',cq*1.05,'fdrsa')
                box([-3.9,3.3,.4],[.16,.26,.26],LAMPA,col([1.,.74,.40]));lampada([-3.7,3.2,.9],.7)
            if vs>0:  # chiusura verso monte e terrapieno
                with g.su(a,0.):
                    with fr(0,0,0,ry=-math.pi/2):muro(8.6,VY+H_-.8,[],'mura',c*.96,passo=1.8,y0=VY-7.)
            if vs>0:
                q=np.array([M(u,0,o) for u,o in((a,4.2),(b,4.2),(b,-4.2),(a,-4.2))])[:,[0,2]];k=Giro(q);yb=[float(suolo(*k.at(k.s[i]+k.l[i]/2,1.).tolist())) for i in range(4)];y0=min(float(np.min(suolo(q[:,0],q[:,1]))),*yb)
                cantoni(k,y0+.4,VY+H_-1.4,.40,0.,(1.15,.68),.56,.06,c=cq)
                for y_ in(VY-1.1,VY-11.6):cordone(k,y_,.22,c=cq,o=.07)
                for i in range(4):
                    sm=float(k.s[i]+k.l[i]/2)
                    for lo,hi in((VY-10.6,VY-2.),(yb[i]+1.2,VY-12.6)):
                        if i!=1 and hi-lo>6. and lo>yb[i]+.6:w_=min(4.4,float(k.l[i])-3.4);scarico(k,sm,lo,w_,hi-lo-w_/2-.8,.2,c,cq)
                    if yb[i]<VY-9:edera(k,k.s[i]+.4,k.s[i]+k.l[i]*.5,yb[i]-.5,yb[i]+9.5,.3)
            for q in((a+b)/2-3.2,(a+b)/2,(a+b)/2+3.2) if vs<0 else ((a+b)/2,):
                if float(suolo(*g.at(np.array(q),5.).tolist()))<VY+1.2:_su(g,q,VY+1.6,lambda:cannoniera(1.7,2.5,c=cq),4.33)
        for k,u,v in((g,a,b),(gi,g.L-b,g.L-a)):giro_di(k,[(3.9,VY+H_-.8),(2.6,VY+H_-.45),(0,VY+H_-.2)] if vs<0 else [(3.9,VY+H_-.85),(0,VY+H_-.85)],'sottobosco' if vs<0 else 'lastre',np.array([.16,.20,.11]) if vs<0 else cq*.7,s0=u,s1=v,du=1.6,dv=1.6)
        if vs>0:_casello(g,(a+b)/2,VY+H_-.95,1.7)
        for _ in range(16 if vs<0 else 0):q=rnd(b,a);o=rnd(3.4,-3.4);x,z=g.at(np.array(q),o);h=rnd(2.2,.9);albero(float(x),VY+H_-.7-h*.2,float(z),pick(['macchia','macchia2','cespo','oleandro']),h)
    # segnale di protezione
    q=g.at(np.array(s0+n*pa-1.2),-1.9);rod([float(q[0]),VY,float(q[1])],[float(q[0]),VY+3.7,float(q[1])],.05,c=bi_,n=5);box([float(q[0]),VY+3.6,float(q[1])],[.34,.9,.26],'ruggine',FERRO)
    dd=g.no(s0+n*pa-1.2);a=math.atan2(dd[0],dd[1])-math.pi/2
    with fr(float(q[0]),VY+3.6,float(q[1]),ry=a):disco([0,0,0],.01,'ruggine',FERRO,4);sfera([0,.24,.14],.09,LAMPA,col([1.2,.06,.03]),8,5)
bi_=col('#dcdcd4')
RISERVE.extend([(-24.,-145.,8.),(-72.,-142.,8.),(-76.,-75.,7.)]+[(float(x),float(z),5.) for x,z in _via().p[14::5]])
if 'casa_sola' in globals():  # due case del margine starebbero sull'imbocco del viadotto: si scostano di qualche metro
    _cs0=casa_sola
    def casa_sola(x,z,*a,**k):
        for u,v,p,q in((78.6,-79.4,75.4,-78.6),(86.4,-86.6,92.4,-91.4)):
            if math.hypot(x-u,z-v)<2.5:x,z=p,q;break
        return _cs0(x,z,*a,**k)  # scala del castello, piede dello sperone, scala della porta: niente case
# ───────── si parte: gli ingombri si dichiarano subito (alberi e case li rispettano), la geometria si costruisce a terreno fatto
def castello(*a,**k):  # la rocca vecchia non serve piu': qui solo gli ingombri
    CASE.extend([(164.,-38.,7.5),(174.,-32.,7.4),(182.,-32.,7.4),(190.,-34.,7.4),(174.,-44.,7.4),(184.,-44.,7.4),(192.,-44.,7.),(179.,-24.,7.4),(171.,-24.,6.),(161.,-24.,7.4),(162.,-31.,6.),(-205.,40.,14.)])
    for x in np.arange(-96,-4,8.):
        for z in np.arange(-206,-134,8.):
            if float(_dcast(np.array(x),np.array(z)))<5.:CASE.append((float(x),float(z),7.))
    CASE.extend([(x,z,6.) for x,z in((-84.5,-155),(-83,-146),(-82,-138),(-82,-130),(-83,-121),(-84,-112),(-84,-103),(-85,-94),(-86,-86),(-80,-82),(-76,-76),(-24,-144))])
_tolti=[0]
def _quote(P):  # quota del terreno sotto ogni vertice, a griglia di mezzo metro per non ripetere i raggi
    k=np.round(P[:,[0,2]]*2).astype(int);u,i=np.unique(k,axis=0,return_inverse=True);return suolo(u[:,0]/2.,u[:,1]/2.)[i.reshape(-1)]
def dopo_rocche():
    _rocche();n=len(ALB);ALB[:]=[a for a in ALB if a[1]>.5]  # niente piante radicate sott'acqua
    print('rocche: triangoli sotto terra tolti',_tolti[0],'piante in acqua tolte',n-len(ALB))
@_mio
def _rocche():
    n0={k:len(g['P']) for k,g in GRP.items()};_rocche1()
    for k,g in GRP.items():  # controllo: nessun numero rotto deve finire nel file
        b=sum(len(p) for p in g['P'][:n0.get(k,0)])
        for j in range(n0.get(k,0),len(g['P'])):
            K=int(g['K'][j][0]);P=g['P'][j];F=g['I'][j]-b;b+=len(P)
            if K!=TERRA and len(P)>8 and k in('porto','minuto') and len(F):  # quello che sta tutto sotto terra non si disegna: via dal file
                giu=P[:,1]<_quote(P)-1.1;t_=giu[F].all(1)
                if t_.any():g['I'][j]=g['I'][j][~t_];_tolti[0]+=int(t_.sum())
            if not(np.isfinite(g['P'][j]).all() and np.isfinite(g['U'][j]).all()):print('ROCCHE: numeri rotti',k,j,g['P'][j][:2].tolist(),'strato',int(g['K'][j][0]));g['P'][j]=np.nan_to_num(g['P'][j]);g['U'][j]=np.nan_to_num(g['U'][j])
def _rocche1():
    castello_grande()
    _suo.clear()
    with patina(vecchia(lambda x,z:suolo(x,z)-.4,1.05,3.)):mura_paese()
    faretti([(-79.2,float(suolo(-79.2,z))+.5,z) for z in(-146.,-138.,-124.,-107.,-90.)],3.)
    _faro();_rocca_mare();_torre_saracena();_viadotto()
