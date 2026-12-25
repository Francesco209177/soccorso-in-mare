"""Costruisce il porto e la costa (assi locali: X lungo la banchina, Z verso il largo, Y in alto, acqua a 0) e ne calcola la luce.
   uso: python porto_crea.py <materiali (strati.json, alberi.json)> <oggetti .npz> <porto.json> [svelto]. Serve bpy (per mathutils) e numpy."""
import sys,json,math,os,base64,zlib,time
from contextlib import contextmanager
import numpy as np
MAT,OBJ,OUT=sys.argv[1:4];SV='svelto' in sys.argv;MONDO=next((a[6:] for a in sys.argv if a.startswith('mondo=')),'liguria');t0=time.time()
J_=json.load(open(MAT+'/strati.json'));S=J_['strati'];OG=J_['ogg'];AL={a[0]:(i,a[1],a[2]) for i,a in enumerate(json.load(open(MAT+'/alberi.json')))}
rng=np.random.default_rng(20261);rnd=lambda a=1,b=0:float(rng.uniform(min(a,b),max(a,b)));pick=lambda l:l[int(rng.integers(len(l)))]
VETRO,LAMPA,TERRA,LONTANO=240,241,242,243
lerp=lambda a,b,t:a+(b-a)*t
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def hsh(x,y):s=np.sin(x*127.1+y*311.7)*43758.5453;return s-np.floor(s)
def vn(x,y):i,j=np.floor(x),np.floor(y);u,v=x-i,y-j;a,b=u*u*(3-2*u),v*v*(3-2*v);return lerp(lerp(hsh(i,j),hsh(i+1,j),a),lerp(hsh(i,j+1),hsh(i+1,j+1),a),b)
def fbm(x,y,o=4):
    s=0;a=.5;n=0
    for _ in range(o):s=s+a*vn(x,y);n+=a;x=x*2.03+7.1;y=y*2.03+3.7;a*=.5
    return s/n
def col(h,k=1.):
    if not isinstance(h,str):return np.array(h,float)*k
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k
G=.5*np.ones(3)   # tinta neutra: il materiale resta com'e'
TS=dict(intonaco=2.6,intonaco2=3.2,scrostato=3.2,mattoni=3.4,coppi=2.3,coppi2=2.6,ardesia=3.0,pietra=2.6,blocchi=2.4,cemento=3.6,lastre=2.4,ciottoli=1.8,roccia=5.,scoglio=4.,terra=3.,prato=6.,sottobosco=3.,assi=1.6,ruggine=1.5,serranda=1.6,rete=1.4,tessuto=2.,persiana=1.,portone=1.,ringhiera=1.,insegne=1.)
# ───────── raccolta della geometria
GRP={};GR='porto';MX=[np.eye(4)];LAMPS=[]
def add(P,N,U,F,c,m,x=0.):
    P=np.asarray(P,float).reshape(-1,3);N=np.broadcast_to(np.asarray(N,float),P.shape);A=MX[-1];P=P@A[:3,:3].T+A[:3,3];N=N@np.linalg.inv(A[:3,:3]);N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
    gr='minuto' if GR=='porto' and np.linalg.norm(P.max(0)-P.min(0))<1.3 else GR  # i pezzi piccoli stanno a parte: da lontano non si disegnano
    g=GRP.setdefault(gr,dict(P=[],N=[],U=[],C=[],K=[],X=[],I=[],n=0));k=m if isinstance(m,int) else S[m];n=len(P)
    g['P'].append(P);g['N'].append(N);g['U'].append(np.broadcast_to(np.asarray(U,float),(n,2)));g['C'].append(np.broadcast_to(np.asarray(c,float),(n,3)));g['K'].append(np.full(n,k));g['X'].append(np.broadcast_to(np.asarray(x,float),(n,)));g['I'].append(np.asarray(F,int).reshape(-1,3)+g['n']);g['n']+=n
@contextmanager
def fr(x=0,y=0,z=0,ry=0,s=1,rx=0,rz=0):
    def R(a,i):
        c,q=math.cos(a),math.sin(a);M=np.eye(4);j,k=[(1,2),(2,0),(0,1)][i];M[j,j]=c;M[j,k]=-q;M[k,j]=q;M[k,k]=c;return M
    T=np.eye(4);T[:3,3]=[x,y,z];D=np.diag([*(s if hasattr(s,'__len__') else (s,s,s)),1.]);MX.append(MX[-1]@T@R(ry,1)@R(rx,0)@R(rz,2)@D)
    try:yield
    finally:MX.pop()
def mondo(p):return (MX[-1]@np.array([*p,1.]))[:3]
def lampada(p,k=1.):q=mondo(p);LAMPS.append([*q.tolist(),k])
_g={}
def griglia(nu,nv):
    if (nu,nv) not in _g:
        i,j=np.meshgrid(np.arange(nu),np.arange(nv));a=(j*(nu+1)+i).ravel();_g[nu,nv]=np.stack([np.stack([a,a+1,a+nu+2],1),np.stack([a,a+nu+2,a+nu+1],1)],1).reshape(-1,3)
    return _g[nu,nv]
def pian(o,a,b,m,c=G,sub=1.6,t=None,uv=None,x=0.,nu=None,nv=None,uo=(0,0)):
    o,a,b=np.array(o,float),np.array(a,float),np.array(b,float);la,lb=np.linalg.norm(a),np.linalg.norm(b)
    if la<1e-6 or lb<1e-6:return
    nu=nu or max(1,math.ceil(la/sub));nv=nv or max(1,math.ceil(lb/sub));uu,vv=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));uu,vv=uu.ravel(),vv.ravel();t=t or (TS.get(m,1.) if isinstance(m,str) else 1.)
    U=np.stack([uv[0]+(uv[2]-uv[0])*uu,uv[1]+(uv[3]-uv[1])*vv],1) if uv else np.stack([uu*la/t+uo[0],vv*lb/t+uo[1]],1);add(o+uu[:,None]*a+vv[:,None]*b,np.cross(a,b),U,griglia(nu,nv),c,m,x)
def quadr(a,b,d,e,m,c=G,sub=1.6):  # quadrilatero qualunque a,b,d,e in senso antiorario
    a,b,d,e=(np.array(q,float) for q in(a,b,d,e));la,lb=np.linalg.norm(b-a),np.linalg.norm(e-a);nu,nv=max(1,math.ceil(la/sub)),max(1,math.ceil(lb/sub));u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));u,v=u.ravel()[:,None],v.ravel()[:,None];t=TS.get(m,1.)
    add((a*(1-u)+b*u)*(1-v)+(e*(1-u)+d*u)*v,np.cross(b-a,e-a),np.c_[(u-.5)*(la*(1-v)+np.linalg.norm(d-e)*v)/t,v*lb/t],griglia(nu,nv),c,m)
def box(p,s,m,c=G,ry=0,sub=2.,t=None,f='xXyYzZ',rx=0,rz=0,x=0.,uv=None):
    w,h,d=s;uo=(rnd(7),rnd(7))
    with fr(*p,ry=ry,rx=rx,rz=rz):
        k=dict(m=m,c=c,sub=sub,t=t,x=x,uo=uo,uv=uv)
        if 'Z' in f:pian([-w/2,-h/2,d/2],[w,0,0],[0,h,0],**k)
        if 'z' in f:pian([w/2,-h/2,-d/2],[-w,0,0],[0,h,0],**k)
        if 'X' in f:pian([w/2,-h/2,d/2],[0,0,-d],[0,h,0],**k)
        if 'x' in f:pian([-w/2,-h/2,-d/2],[0,0,d],[0,h,0],**k)
        if 'Y' in f:pian([-w/2,h/2,d/2],[w,0,0],[0,0,-d],**k)
        if 'y' in f:pian([-w/2,-h/2,-d/2],[w,0,0],[0,0,d],**k)
def tubo(pts,r,m,c=G,n=8,t=None,cap=False,x=0.,fin=1.):
    P=np.array(pts,float);k=len(P);r=np.broadcast_to(np.asarray(r,float),(k,));D=np.gradient(P,axis=0) if k>2 else np.repeat((P[1]-P[0])[None],2,0);D/=np.linalg.norm(D,axis=1,keepdims=True);up=np.array([0,1.,0]) if abs(D[0,1])<.9 else np.array([1.,0,0]);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];t=t or (TS.get(m,1.) if isinstance(m,str) else 1.)
    a=np.cross(up,D);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(D,a);q=np.arange(n+1)/n*2*np.pi*fin;R=a[:,None]*np.cos(q)[None,:,None]+b[:,None]*np.sin(q)[None,:,None];V=P[:,None]+R*r[:,None,None];rep=max(1,round(2*np.pi*r.max()/t)) if t else 1
    U=np.stack([np.broadcast_to(np.arange(n+1)/n*rep,(k,n+1)),np.broadcast_to(L[:,None]/t,(k,n+1))],-1);dr=np.gradient(r)/np.maximum(np.gradient(L),1e-6) if k>1 else 0*r;N=R-D[:,None]*dr[:,None,None];add(V.reshape(-1,3),N.reshape(-1,3),U.reshape(-1,2),griglia(n,k-1),c,m,x)
    if cap:
        for e,s in((0,-1),(k-1,1)):
            add(np.r_[P[e][None],V[e][:-1]],D[e]*s,np.r_[[[0,0]],np.stack([np.cos(q[:-1]),np.sin(q[:-1])],1)*r[e]/t],[[0,1+(i if s>0 else (i+1)%n),1+((i+1)%n if s>0 else i)] for i in range(n)],c,m,x)
rod=lambda a,b,r,m='ruggine',c=col('#20272a'),n=5,**k:tubo([a,b],r,m,c,n,**k)
def disco(p,r,m,c=G,n=20,ny=1,t=None,x=0.,uv01=False):
    q=np.arange(n)/n*2*np.pi;t=t or (TS.get(m,1.) if isinstance(m,str) else 1.);C=np.stack([np.cos(q),np.sin(q)],1);P=np.r_[[[0,0,0]],np.stack([C[:,0]*r,0*q,-C[:,1]*r],1)]+np.array(p);add(P,[0,ny,0],np.r_[[[.5,.5]],C*.5+.5] if uv01 else np.r_[[[0,0]],C*r/t],[[0,1+i,1+(i+1)%n] if ny>0 else [0,1+(i+1)%n,1+i] for i in range(n)],c,m,x)
def tri(a,b,c,m,co=G,t=None,x=0.):
    a,b,c=(np.array(q,float) for q in(a,b,c));n=np.cross(b-a,c-a);t=t or TS.get(m,1.);h=np.abs(n);u=(b-a)/np.linalg.norm(b-a);v=np.cross(n/np.linalg.norm(n),u);add([a,b,c],n,[[(q-a)@u/t,(q-a)@v/t] for q in(a,b,c)],[[0,1,2]],co,m,x)
_ob={}
def ogg(tag,p,ry=0,s=1.,c=G,rx=0,rz=0,sel=None,come=None,lum=None):
    if tag not in _ob:z=np.load(f'{OBJ}/{tag}.npz');_ob[tag]={k:z[k] for k in z}
    o=_ob[tag];l=OG.get(come or tag);I=o['I'].reshape(-1,3);M=o['M'][I[:,0]]
    for k in np.unique(M):
        k=int(k)
        if sel is not None and k not in sel:continue
        J=I[M==k];u,inv=np.unique(J,return_inverse=True);J=inv.reshape(-1,3);q=l if not isinstance(sel,dict) else OG[sel[k]]
        with fr(*p,ry=ry,rx=rx,rz=rz,s=s):
            if lum is not None and k in lum:add(o['P'][u],o['N'][u],[0,0],J,lum[k],LAMPA)
            else:add(o['P'][u],o['N'][u],np.clip(o['U'][u],.004,.996)*q[3]+[q[1],q[2]],J,c,q[0])
# ───────── costa e colline
def coast(x):a=np.abs(x);return -46+ss(72,112,a)*(14*np.sin(x*.021+1.3)+9*np.sin(x*.047+.4)+5*np.sin(x*.11))+64*np.exp(-((x+130)/30)**2)+38*np.exp(-((x-185)/46)**2)-120*ss(200,900,a)
def H(x,z):
    x,z=np.asarray(x,float),np.asarray(z,float);d=coast(x)-z;town=np.exp(-(x/100)**2);pr=np.exp(-((x+130)/40)**2)*ss(-90,-30,z);dd=np.maximum(0,d-lerp(0,25,town))*(1-.86*pr);cl=lerp(6,22,fbm(x*.012+3,1.7+0*x,2));k=1-ss(.45,.9,town)
    r=1-np.abs(2*fbm(x*.0062+5,z*.0062+2,3)-1);h=1.35*ss(0,2.5,d)+k*cl*ss(4,15,d+4*(fbm(x*.09,z*.09,2)-.5))+165*(1-np.exp(-dd/235))*(.55+.80*fbm(x*.0042+9,z*.0042,3))+town*20*(1-np.exp(-dd/42))+(16*(fbm(x*.021,z*.021,4)-.5)+4*(fbm(x*.09,z*.09,3)-.5))*ss(0,70,dd)+46*(r-.6)*ss(60,330,dd)
    return np.where(d<0,-5*ss(0,-5,d)+.5*ss(-5,0,d),h)
hh=lambda x,z:float(H(x,z))
# ───────── case liguri
TINTE=['#dcb67e','#d09a80','#e6d3a6','#bd7760','#dcc39a','#d6a68f','#ebe1c8','#cfa368','#dcb083','#cb8f7b','#dfc791','#be946c','#dcc0ae','#bbbf9f']
VERDI=['#2e5c44','#31594f','#3d6a45','#2a4c40','#4b6f4f','#5a4a33']
def tagli(a,b,l,passo):
    q=sorted({round(v,4) for v in [a,b,*l] if a-1e-6<=v<=b+1e-6});r=[q[0]]
    for u,v in zip(q,q[1:]):n=max(1,math.ceil((v-u)/passo-.02));r+=[u+(v-u)*(i+1)/n for i in range(n)]
    return np.array(r)
def muro(w,h,fori,m,c,passo=1.3,y0=0.,sp=None,righe=None,t=None,uo=None):  # parete nel piano z=0 verso +z, con buchi; sp = sporco(x,y)
    xs=tagli(-w/2,w/2,[f[0] for f in fori]+[f[1] for f in fori],passo);ys=tagli(y0,h,[f[2] for f in fori]+[f[3] for f in fori],righe or passo);t=t or TS.get(m,1.);uo=uo or (rnd(9),0)
    cx,cy=np.meshgrid((xs[1:]+xs[:-1])/2,(ys[1:]+ys[:-1])/2);k=np.ones(cx.shape,bool)
    for f in fori:k&=~((cx>f[0])&(cx<f[1])&(cy>f[2])&(cy<f[3]))
    k=k.ravel();nu,nv=len(xs)-1,len(ys)-1;X,Y=np.meshgrid(xs,ys)
    if righe:  # fasce alterne: ogni riga ha i suoi vertici
        for j in range(nv):
            q=k[j*nu:(j+1)*nu]
            if q.any():P=np.stack([np.r_[xs,xs],np.r_[0*xs+ys[j],0*xs+ys[j+1]],np.zeros(2*len(xs))],1);add(P,[0,0,1],P[:,:2]/t+uo,griglia(nu,1)[np.repeat(q,2)],c(j) if callable(c) else c,m,0. if sp is None else sp(P[:,0],P[:,1]))
        return
    P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1);add(P,[0,0,1],P[:,:2]/t+uo,griglia(nu,nv)[np.repeat(k,2)],c,m,0. if sp is None else sp(P[:,0],P[:,1]))
def vetro(x0,x1,y0,y1,z,tipo,tel='#e9e4d8'):  # tipo 0 finestra, 1 bottega, 2 lucernario; x tiene il numero della stanza
    pian([x0,y0,z],[x1-x0,0,0],[0,y1-y0,0],VETRO,col(tel),nu=1,nv=1,uv=(tipo*2,0,tipo*2+1,1),x=rnd(.02,.98))
def spalle(x0,x1,y0,y1,p,m,c,sotto=True):
    pian([x0,y0,0],[0,0,-p],[0,y1-y0,0],m,c,sub=9);pian([x1,y0,-p],[0,0,p],[0,y1-y0,0],m,c,sub=9);pian([x0,y1,-p],[0,0,p],[x1-x0,0,0],m,c,sub=9)
    if sotto:pian([x0,y0,0],[0,0,-p],[x1-x0,0,0],m,c,sub=9)
def anta(x,y0,y1,w,ang,verde,z=.045):  # persiana col cardine in x: w col segno (verso in cui si stende aperta)
    h=y1-y0
    if DET<2:
        with fr(x,y0,z,ry=ang):a,b=(0,w) if w>0 else (w,0);pian([a,0,.02],[b-a,0,0],[0,h,0],'persiana',col(verde),nu=1,nv=1,uv=(0,0,1,1))
        return
    with fr(x,y0,z,ry=ang):
        a,b=(0,w) if w>0 else (w,0);c=col(verde);pian([a,0,.02],[b-a,0,0],[0,h,0],'persiana',c,nu=1,nv=1,uv=(0,0,1,1));pian([b,0,-.02],[a-b,0,0],[0,h,0],'persiana',c,nu=1,nv=1,uv=(0,0,1,1))
        for q,s in((b,1),(a,-1)):pian([q,0,.02*s],[0,0,-.04*s],[0,h,0],'intonaco',c*.8,nu=1,nv=1)
        pian([a,h,.02],[b-a,0,0],[0,0,-.04],'intonaco',c*.8,nu=1,nv=1)
DET=2
def finestra(x0,x1,y0,y1,cor,verde,st,tel,dett=2,p=.2):
    global DET;DET=dett
    w=x1-x0;spalle(x0,x1,y0,y1,p,'intonaco',cor*.92,dett>1);vetro(x0,x1,y0,y1,-p+.02,0,tel)
    if dett>1: # cornice dipinta e davanzale
        q=.13;e=.03
        for a,b,c,d in((x0-q,x0,y0,y1),(x1,x1+q,y0,y1),(x0-q,x1+q,y1,y1+q)):pian([a,c,e],[b-a,0,0],[0,d-c,0],'intonaco',cor,sub=9)
        pian([x0-q,y0,0],[0,0,e],[0,y1+q-y0,0],'intonaco',cor,sub=9);pian([x1+q,y0,e],[0,0,-e],[0,y1+q-y0,0],'intonaco',cor,sub=9)
    if dett:box([(x0+x1)/2,y0-.04,.03],[w+.34,.08,.2],'cemento',col('#cfcabd'),sub=9,f='xXyYZ' if dett>1 else 'YZ')
    if st=='chiusa' :anta(x0,y0+.02,y1-.01,w/2,0,verde,-.03);anta(x1,y0+.02,y1-.01,-w/2,0,verde,-.03)
    elif st=='mezza':anta(x0,y0+.02,y1-.01,w/2,-rnd(.5,1.1),verde,0.);anta(x1,y0+.02,y1-.01,-w/2,rnd(.4,1.),verde,0.)
    elif st=='aperta':anta(x0,y0,y1,-w/2,rnd(.10,.0),verde);anta(x1,y0,y1,w/2,-rnd(.10,.0),verde)
    elif st=='una':anta(x0,y0,y1,-w/2,rnd(.1),verde);anta(x1,y0+.02,y1-.01,-w/2,0,verde,-.03)
def arco(x0,x1,y1,s,p,m,c,n=9):  # riempie sopra l'arco un vano rettangolare: s = freccia
    xs=np.linspace(x0,x1,n+1);xc,r=(x0+x1)/2,(x1-x0)/2;ys=y1-s+s*np.sqrt(np.clip(1-((xs-xc)/r)**2,0,1));P=np.r_[np.stack([xs,ys,0*xs],1),np.stack([xs,0*xs+y1,0*xs],1)];add(P,[0,0,1],P[:,:2]/TS.get(m,1.),griglia(n,1),c,m)
    nx=-(xs-xc)/r;ny=-np.sqrt(np.clip(1-nx**2,0,1))*r/max(s,.05);N=np.stack([nx,ny,0*xs],1);Q=np.r_[np.stack([xs,ys,0*xs-p],1),np.stack([xs,ys,0*xs],1)];add(Q,np.r_[N,N],np.stack([np.r_[xs,xs],Q[:,2]],1)/TS.get(m,1.),griglia(n,1),c,m)
def ringhiera(a,b,y,h=.95,c=col('#1d2427')):
    a,b=np.array([a[0],y,a[1]]),np.array([b[0],y,b[1]]);L=np.linalg.norm(b-a);pian(a,b-a,[0,h,0],'ringhiera',c,nu=max(1,round(L/1.5)),nv=1,uv=(0,0,max(1,round(L)),1));rod(a+[0,h,0],b+[0,h,0],.028,c=c,n=5)
def vaso(p,s=1.,fiore=True):
    tubo([[p[0],p[1],p[2]],[p[0],p[1]+.24*s,p[2]]],[.11*s,.16*s],'intonaco2',col('#b5633c'),7);disco([p[0],p[1]+.22*s,p[2]],.15*s,'terra',col('#3a2c1e'),7);PIANTE.append([*mondo([p[0],p[1]+.2*s,p[2]]),rnd(.75,.5)*s,'oleandro' if fiore else 'cespo'])
PIANTE=[]
def panni(x0,x1,y,z):
    rod([x0,y,z],[x1,y-.03,z],.006,c=col('#d9d6cc'),n=3);x=x0+.15
    while x<x1-.45:
        w=rnd(.62,.32);h=rnd(.85,.4);c=col(pick(['#f1efe8','#e9e4da','#8fb0c9','#c9574a','#e6c469','#5b7f9b','#d9d9d4','#a4c0a0']));t=rnd(.12,-.05);n=3;u=np.linspace(0,1,n+1);P=np.r_[np.stack([x+w*u,0*u+y-h,z+t+.05*np.sin(u*5+x)],1),np.stack([x+w*u,0*u+y,0*u+z],1)];U=np.r_[np.stack([u*.5,0*u],1),np.stack([u*.5,0*u+.5],1)];add(P,[0,.05,1],U,griglia(n,1),c,'tessuto');add(P+[0,0,-.006],[0,.05,-1],U,griglia(n,1)[:,::-1],c,'tessuto');x+=w+rnd(.16,.04)
def balcone(x0,x1,y,p=.95,ver=None):
    w=x1-x0;xc=(x0+x1)/2;box([xc,y-.07,p/2],[w,.14,p],'cemento',col('#cdc6b6'),sub=1.5,f='xXyYZ')
    for q in(x0+.25,x1-.25):box([q,y-.27,.22],[.12,.28,.44],'cemento',col('#bdb6a6'),f='xXyZ')
    ringhiera((x0+.03,p-.05),(x1-.03,p-.05),y);ringhiera((x0+.03,0),(x0+.03,p-.05),y);ringhiera((x1-.03,p-.05),(x1-.03,0),y)
    for _ in range(int(rng.integers(0,4))):vaso([rnd(x0+.25,x1-.25),y,p-.24],rnd(1.1,.8),rnd()<.6)
def scala_tetto(w):return max(1,round(w/1.7))
def tegole():
    r=rnd();return('coppi',col('#d8b79a',.72)) if r<.5 else ('coppi2',col('#e2c3a8',.85)) if r<.72 else ('ardesia',col('#b9bcc0',.62))
def tetto(w,d,Hh,h,tg,ov=.42,dett=2,cor=None):  # due falde, colmo parallelo al fronte
    m,c=tg;D=d/2;e=h/D*ov;L=math.hypot(D+ov,h+e);nx=scala_tetto(w)
    pian([-w/2-ov*.4,Hh-e,ov],[w+ov*.8,0,0],[0,h+e,-(D+ov)],m,c,nu=nx,nv=4 if dett else 1);pian([w/2+ov*.4,Hh-e,-d-ov],[-(w+ov*.8),0,0],[0,h+e,D+ov],m,c,nu=nx,nv=2 if dett else 1)
    if dett:
        for s in(-1,1): # spessore della falda e sottogronda
            pian([s*(-w/2-ov*.4),Hh-e-.09,ov] if s>0 else [w/2+ov*.4,Hh-e-.09,-d-ov],[s*(w+ov*.8),0,0],[0,.09,0],'cemento',col('#b7a58f'),nu=nx,nv=1)
            zf=ov if s>0 else -d-ov;zw=0 if s>0 else -d;pian([-w/2,Hh-.09-(e if s>0 else 0),zf] if s<0 else [-w/2,Hh-.09,zw],[0,-e if s>0 else e,ov] if s>0 else [0,e,ov],[w,0,0],'assi',col('#9a7a5a'),nu=1,nv=nx)
            x=s*(w/2+ov*.4)
            for a,b in(([x,Hh-e,ov],[x,Hh+h,-D]),([x,Hh+h,-D],[x,Hh-e,-d-ov])):
                A,B=np.array(a),np.array(b);pian((A if s>0 else B)-[0,.13,0],(B-A) if s>0 else (A-B),[0,.13,0],'cemento',col('#b0977e'),nu=4,nv=1)
        tubo([[-w/2-ov*.4,Hh+h-.02,-D],[w/2+ov*.4,Hh+h-.02,-D]],.13,m if m!='ardesia' else 'cemento',c*.95,7);tubo(np.linspace([-w/2-ov*.4,Hh-e-.05,ov+.06],[w/2+ov*.4,Hh-e-.05,ov+.06],nx+1),.07,'ruggine',col('#6d5a49'),6)
    k=cor if cor is not None else G
    for s in(-1,1):x=s*w/2;tri([x,Hh,0],[x,Hh,-d],[x,Hh+h,-D],'intonaco',k) if s>0 else tri([x,Hh,-d],[x,Hh,0],[x,Hh+h,-D],'intonaco',k)
def padiglione(w,d,Hh,h,tg,ov=.42):
    m,c=tg;W,D=w/2+ov,d/2+ov;r=max(.15,W-D);e=.0;zc=-d/2;t=TS[m]
    for ax in range(4):
        with fr(0,0,zc,ry=ax*math.pi/2):
            A,B=(W,D) if ax%2==0 else (D,W);top=(r if ax%2==0 else 0.);n=max(2,round(A/1.2));k=4;P=[];U=[]
            for j in range(k+1):
                v=j/k;hw=lerp(A,top,v)
                for i in range(n+1):x=lerp(-hw,hw,i/n);P.append([x,Hh+h*v,lerp(B,0,v) if ax%2==0 else lerp(B,r,v)]);U.append([x/t,v*math.hypot(h,B-(0 if ax%2==0 else r))/t])
            b2=B if ax%2==0 else B-r;add(P,[0,b2,h],U,griglia(n,k),c,m);pian([-A,Hh-.1,B],[2*A,0,0],[0,.1,0],'cemento',col('#b7a58f'),nu=n,nv=1);pian([-A+ov,Hh-.1,B-ov],[0,0,ov],[2*A-2*ov,0,0],'cemento',col('#c9bda6'),nu=1,nv=1)
def camino(x,z,y,h=1.5):
    box([x,y+h/2,z],[.62,h,.5],'intonaco2',col('#cbb497'),f='xXzZ',sub=2);box([x,y+h+.05,z],[.8,.1,.66],'cemento',col('#8d857a'))
    for s in(-.2,.2):box([x+s,y+h+.24,z],[.1,.28,.4],'mattoni',col('#b56a4c'),f='xXzZ')
    box([x,y+h+.42,z],[.74,.08,.58],'coppi',col('#b98a6c'),f='xXyYzZ')
def antenna(x,z,y,h=2.6):
    c=col('#7d8486');rod([x,y,z],[x,y+h,z],.022,c=c,n=4);rod([x-.5,y+h-.15,z],[x+.5,y+h-.15,z],.012,c=c,n=3)
    for i in range(6):q=.42-i*.03;rod([x-.45+i*.18,y+h-.15,z-q],[x-.45+i*.18,y+h-.15,z+q],.007,c=c,n=3)
def parabola(x,z,y):
    with fr(x,y,z,ry=.5,rx=-.5):disco([0,0,0],.4,'intonaco',col('#d5d5d0'),12);disco([0,-.02,0],.4,'intonaco',col('#8e8e8a'),12,-1)
def tenda(x0,x1,y,p,c1,c2='#efe9da'):
    n=max(4,round((x1-x0)/.42));xs=np.linspace(x0,x1,n+1);dy=p*.36
    for i in range(n):
        c=col(c1 if i%2 else c2);a,b=xs[i],xs[i+1];pian([a,y-dy,p],[b-a,0,0],[0,dy,-p],'tessuto',c,nu=1,nv=2);pian([a,y,-.0],[b-a,0,0],[0,-dy,p],'tessuto',c*.7,nu=1,nv=1);pian([a,y-dy-.22,p],[b-a,0,0],[0,.22,0],'tessuto',c,nu=1,nv=1);pian([b,y-dy-.22,p-.004],[a-b,0,0],[0,.22,0],'tessuto',c*.7,nu=1,nv=1)
    for x in(x0,x1):rod([x,y-dy,p],[x,y-.35,.02],.014,c=col('#9aa0a0'),n=4)
def insegna(xc,y,w,k,z=.07,h=None):
    h=h or w/10*1.02;box([xc,y,z-.03],[w+.08,h+.08,.06],'cemento',col('#3a3a38'),f='xXyY');pian([xc-w/2,y-h/2,z],[w,0,0],[0,h,0],'insegne',G,nu=2,nv=1,uv=(.004,1-(k*102+100.5)/1024,.996,1-(k*102+.8)/1024))
def negozio(x0,x1,h,k,cor):
    spalle(x0,x1,0,h,.3,'cemento',col('#8b8375'),False);z=-.28
    if k=='giu':pian([x0,0,z],[x1-x0,0,0],[0,h,0],'serranda',col(pick(['#8a9294','#6f7f86','#8b7f6a'])),nu=1,nv=1)
    else:vetro(x0,x1,0.35,h,z,1,pick(['#3b2a1c','#1f3a33','#2b2f33','#5a1e18']));box([(x0+x1)/2,.17,z+.02],[x1-x0,.35,.1],'assi',col('#4a3a2c'),f='YZ')
def porta(x0,x1,h,p=.3,c=None):
    c=col(c or pick(['#5a3a22','#2f4a3c','#6b2f22','#3a2a1e','#30465a']));spalle(x0,x1,0,h,p,'cemento',col('#c9c1b0'),False);pian([x0,0,-p+.03],[x1-x0,0,0],[0,h,0],'portone',c*1.1,nu=1,nv=1,uv=(0,0,1,1));box([(x0+x1)/2,.06,.12],[x1-x0+.3,.12,.42],'lastre',col('#a39b8d'),f='xXYZ')
def casa(x,z,y,w,d,fl,ry=0,tinta=None,terra=None,lati='',dett=2,tg=None,hf=3.05,h0=3.5,stile=None,verde=None,tipo=None,base=4.):
    """fronte nel piano z verso il mare; terra = lista per campata del pianterreno (b bottega, g serranda, p porta, a arco, f finestra, - muro)"""
    c=col(tinta or pick(TINTE))*rnd(1.04,.94);cor=col(pick(['#f3ead6','#efe0c2','#e9dcc6','#f5efe2']));verde=verde or pick(VERDI);stile=int(rng.integers(4)) if stile is None else stile;tel=pick(['#efeae0','#e9e4d8','#5b3d27','#dfe5e2']);m=pick(['intonaco','intonaco','intonaco2','scrostato']) if dett else 'intonaco2'
    nb=max(2,round(w/2.6));hh_=h0+(fl-1)*hf+.45;bx=[-w/2+(i+.5)*w/nb for i in range(nb)];stp=['aperta']*6+['chiusa']*2+['mezza']*2+['una','nuda'];terra=terra or ''.join(pick('ffp-') for _ in range(nb));fo=[];su=[]
    with fr(x,y,z,ry=ry):
        bal=set()
        if dett>1:
            for f in range(1,min(fl,5)):
                r=rnd()
                if r<.30:bal.add((f,int(rng.integers(nb)),1))
                elif r<.42 and nb>2:bal.add((f,int(rng.integers(nb-1)),2))
        for f in range(1,fl):
            yf=h0+(f-1)*hf;att=f==fl-1 and stile in(1,3)
            for i,cx in enumerate(bx):
                pf=any(b[0]==f and b[1]<=i<b[1]+b[2] for b in bal);ww=.52 if not att else .46;a,b=(yf+.08,yf+2.45) if pf else (yf+.95,yf+2.02) if att else (yf+.92,yf+2.48);su.append((cx-ww,cx+ww,a,b,pf,att,f))
        gi=[]
        for i,t in enumerate(terra[:nb]):
            cx=bx[i];hw={'b':min(1.25,w/nb*.42),'g':min(1.2,w/nb*.42),'p':.62,'a':min(1.2,w/nb*.42),'f':.5}.get(t)
            if hw:gi.append((cx-hw,cx+hw,1.15 if t=='f' else 0.,{'b':2.75,'g':2.75,'p':2.55,'a':2.95,'f':2.6}[t],t))
        fo=[q[:4] for q in su];sp=lambda X,Y:np.clip(.9*np.exp(-(Y-h0)/.6)*0+.42*np.exp(-(hh_-Y)/.55)+.30*sum((np.abs(X-(q[0]+q[1])/2)<.62)*np.exp(-np.maximum(q[2]-Y,0)/.7)*(Y<=q[2]+.01) for q in su[:0]),0,1)
        cb=c if stile in(0,2) else (cor*.92 if stile==1 else c*.72);mb='blocchi' if stile==3 and dett>1 else m
        muro(w,h0,[q[:4] for q in gi],mb,cb if mb!='blocchi' else col('#cfc3ad')*.9,sp=lambda X,Y:np.clip(.95*np.exp(-Y/.75),0,1),passo=1.3 if dett>1 else 3.2);muro(w,hh_,fo,m,c,y0=h0,sp=sp,passo=1.3 if dett>1 else 3.2)
        if dett>1: # zoccolo, marcapiano, cantonali, cornicione
            box([0,h0-.02,.03],[w+.02,.2,.1],'intonaco',cor,f='xXyYZ',sub=2.6);box([0,hh_-.14,.08],[w+.06,.28,.2],'intonaco',cor,f='xXyZ',sub=2.6);box([0,hh_-.34,.03],[w+.02,.12,.08],'intonaco',cor,f='xXyZ',sub=2.6)
            if stile==2:
                for f in range(2,fl):box([0,h0+(f-1)*hf+.62,.015],[w,.14,.04],'intonaco',cor,f='yYZ',sub=2.6)
            if stile!=1:
                for s in(-1,1):
                    q=0;Y=h0+.12
                    while Y<hh_-.45:l=.52 if q%2 else .34;pian([s*w/2-(l if s>0 else 0),Y,.018],[l,0,0],[0,.36,0],'intonaco',cor*.96,nu=1,nv=1);Y+=.42;q+=1
        elif dett:box([0,hh_-.12,.05],[w+.04,.24,.12],'intonaco',cor,f='xXyZ',sub=4)
        for a,b,c0,d0,pf,att,f in su:
            finestra(a,b,c0,d0,cor,verde,'nuda' if att and rnd()<.3 else pick(stp),tel,dett)
            if dett>1 and stile==2 and f==1:tri([a-.25,d0+.2,.05],[b+.25,d0+.2,.05],[(a+b)/2,d0+.62,.05],'intonaco',cor)
            if dett>1 and not pf and not att and rnd()<.12:panni(a-.35,b+.35,c0-.22,.32)
            elif dett>1 and not pf and rnd()<.16:box([(a+b)/2,c0+.10,.16],[.9,.2,.2],'assi',col('#7a4a2e'),f='xXyYZ');[PIANTE.append([*mondo([lerp(a,b,q),c0+.14,.17]),rnd(.5,.34),'oleandro']) for q in(.15,.5,.85)]
            if dett>1 and rnd()<.05:ogg('exterior_aircon_unit',[(a+b)/2+1.1,c0+.1,.24],s=.8,sel=[0],come='clima')
        for f,i,n in bal:yb=h0+(f-1)*hf+.06;balcone(bx[i]-.95,bx[i+n-1]+.95,yb)
        prim=True
        for a,b,c0,d0,t in gi:
            if t=='f':
                finestra(a,b,c0,d0,cor,verde,'nuda',tel,min(dett,1))
                for q in np.linspace(a+.12,b-.12,6):rod([q,c0,-.05],[q,d0,-.05],.011,n=3)
            elif t=='p':porta(a,b,d0);arco(a,b,d0,.5,.3,mb,cb if mb!='blocchi' else col('#cfc3ad')*.9) if stile in(1,2) else None;LAMPE.append([*mondo([b+.55,2.7,0]),ry]) if dett>1 and rnd()<.75 else None
            elif t=='a':arco(a,b,d0,(b-a)/2,.32,mb,cb if mb!='blocchi' else col('#cfc3ad')*.9);negozio(a,b,d0,'su',cor)
            else:negozio(a,b,d0,'giu' if t=='g' else 'su',cor)
        for s in(-1,1): # fianchi
            L='sd'[s>0] in lati;sf=[]
            if L:
                for f in range(1,fl):
                    for i in range(max(1,round(d/3.6))):q=-d/2+(i+.5)*d/max(1,round(d/3.6));sf.append((q-.5,q+.5,h0+(f-1)*hf+.95,h0+(f-1)*hf+2.45))
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):
                muro(d,hh_,sf,m,c,sp=lambda X,Y:np.clip(.9*np.exp(-Y/.8),0,1),passo=2.2 if dett>1 else 4)
                for q in sf:finestra(*q,cor,verde,pick(stp),tel,min(dett,1))
        with fr(0,0,-d,ry=math.pi):muro(w,hh_,[],m,c,passo=3)
        box([0,-base/2,-d/2],[w,base,d],'pietra',col('#a79c88'),f='xXzZ',sub=3)
        tg=tg or tegole();hr=(d/2)*rnd(.42,.33)*(1.25 if tg[0]=='ardesia' else 1.);tipo=tipo or ('pad' if rnd()<.22 and w<d*1.3 else 'due')
        padiglione(w,d,hh_,hr,tg) if tipo=='pad' else tetto(w,d,hh_,hr,tg,dett=dett,cor=c)
        if dett:
            camino(rnd(-w*.35,w*.35),-d*rnd(.36,.24),hh_+hr*.45,rnd(1.7,1.2)) if dett>1 else box([rnd(-w*.35,w*.35),hh_+hr*.45+.8,-d*.3],[.62,1.7,.5],'intonaco2',col('#cbb497'),f='xXYzZ',sub=3)
            if dett>1:
                camino(rnd(-w*.35,w*.35),-d*rnd(.76,.64),hh_+hr*.45,1.5);antenna(rnd(-w*.3,w*.3),-d/2,hh_+hr) if rnd()<.7 else None;parabola(rnd(-w*.3,w*.3),-.6,hh_+.7) if rnd()<.45 else None;sg=pick([-1,1]);tubo([[sg*(w/2-.1),hh_-.1,.10],[sg*(w/2-.1),.1,.10]],.05,'ruggine',col('#6d5a49'),5)
                if tipo!='pad' and rnd()<.34:abbaino(rnd(-w*.25,w*.25),hh_+hr*.30,-d*.17,tg,c,verde,tel)
    return hh_+hr
def abbaino(x,y,z,tg,c,verde,tel):
    with fr(x,y,z):
        w,h=1.7,1.5;muro(w,h,[(-.42,.42,.35,1.3)],'intonaco',c);finestra(-.42,.42,.35,1.3,G*1.5,verde,'nuda',tel,1,.12)
        for s in(-1,1):tri([s*w/2,h,-3.2],[s*w/2,-.1,0],[s*w/2,h,0],'intonaco',c) if s>0 else tri([s*w/2,-.1,0],[s*w/2,h,-3.2],[s*w/2,h,0],'intonaco',c)
        tri([-w/2,h,0],[w/2,h,0],[0,h+.55,0],'intonaco',c);m,k=tg
        for s in(-1,1):A=[s*(w/2+.18),h-.12,.2];pian(A if s>0 else [A[0],A[1],-3.4],[0,0,-3.6*s],[-s*(w/2+.18),.67,0],m,k,sub=1.2)
LAMPE=[]
# ───────── banchina
QZ,QY=-46.,1.6
def zf(x):return -60-2.6*(1-min(1,(x/72)**2))
def banchina():
    pian([-79,QY,QZ-.55],[158,0,0],[0,0,-30],'lastre',col('#b9b1a4')*.62,sub=2.2);pian([-79,-3.4,QZ],[158,0,0],[0,QY+3.4,0],'blocchi',col('#b8ad9c')*.62,sub=2.2)
    for i in range(73):box([-77.8+i*2.16,QY-.10,QZ-.26],[2.12,.36,.66],'cemento',col(pick(['#b9b3a4','#aaa497','#c3bcae']))*.85,f='xXYZ',sub=3)
    for x in np.arange(-72,73,9.):tubo([[x,QY+.05,QZ-.85],[x,QY+.42,QZ-.85],[x,QY+.52,QZ-.85],[x,QY+.62,QZ-.85],[x,QY+.70,QZ-.85]],[.19,.17,.30,.31,.18],'ruggine',col('#343a3c'),12,cap=True)
    for x in np.arange(-67.5,68,4.5):ogg('old_tyre',[x,.72,QZ+.10],ry=0,s=1.45,come='gomma',c=G*1.2);rod([x,1.1,QZ+.10],[x,1.72,QZ-.05],.022,'assi',col('#9b8a68'))
    for x in(-40.5,13.5,49.5):
        for s in(-1,1):rod([x+s*.24,-1.2,QZ+.1],[x+s*.24,2.5,QZ+.1],.03,c=col('#a3602c'));rod([x+s*.24,2.5,QZ+.1],[x+s*.24,2.45,QZ-.35],.03,c=col('#a3602c'))
        for y in np.arange(-1,2.4,.34):rod([x-.24,y,QZ+.1],[x+.24,y,QZ+.1],.02,c=col('#a3602c'),n=4)
def lampione(x,z,y,k=1.,ry=0,s=1.,braccio=False):
    with fr(x,y,z,ry=ry):ogg('street_lamp_01',[0,0,0],s=s,come='lampione',c=G*1.5,lum={1:col([1,.66,.34]),2:col([1,.72,.40])});lampada([0,3.45*s,0],k)
def lanterna(x,y,z,ry=0,k=.55):
    with fr(x,y,z,ry=ry):ogg('street_lamp_02',[0,0,0],s=.72,come='lampada',c=G*1.5,lum={1:col([1,.70,.38]),2:col([1,.75,.42])});lampada([0,-.05,.62],k)
def ombrellone(x,z,y,c,r=1.45):
    rod([x,y,z],[x,y+2.5,z],.028,'assi',col('#c9b48e'));n=8
    for i in range(n):
        a,b=i/n*2*math.pi,(i+1)/n*2*math.pi;A=[x+math.cos(a)*r,y+2.12,z-math.sin(a)*r];B=[x+math.cos(b)*r,y+2.12,z-math.sin(b)*r];T=[x,y+2.62,z];k=col(c if i%2 or c[1]=='f' else '#efe9da');tri(A,B,T,'tessuto',k);tri(B,A,T,'tessuto',k*.62);v=np.array([0,-.17,0]);pian(np.array(A)+v,np.array(B)-A,-v,'tessuto',k,nu=1,nv=1)
def tavoli(x,z,n,c,y=QY,ob=True):
    for i in range(n):
        X=x+i*2.5+rnd(.2,-.2);Z=z+rnd(.3,-.3);r=rnd(6.28)
        with fr(X,y,Z,ry=r):ogg('outdoor_table_chair_set_01',[0,0,0],sel={0:'sedia',1:'tavolo'})
        if ob:ombrellone(X,Z,y,c)
def cassette(x,z,n,ry,tag='cassetta',y=QY):
    for i in range(n):cassa(x+rnd(.04,-.04),y+i*.25,z,ry+rnd(.08,-.08),i==n-1)
def cassa(x,y,z,ry,aperta=True):  # cassetta da pesce in plastica, con ghiaccio
    c=col(pick(['#e6e8e4','#3f86b4','#e6e8e4','#cf6a2b','#dfe3dc']));w,h,d=.62,.24,.42
    with fr(x,y,z,ry=ry):
        for ax,(a,b) in enumerate(((w,d),(d,w),(w,d),(d,w))):
            with fr(0,0,0,ry=ax*math.pi/2):
                pian([-a/2,.01,b/2-.015],[a,0,0],[0,h-.05,.0],'serranda',c,nu=1,nv=1,t=.62);pian([-a/2-.01,h-.045,b/2+.012],[a+.02,0,0],[0,.045,0],'intonaco',c,nu=1,nv=1)
                if aperta:pian([-a/2,h,b/2+.012],[a,0,0],[0,0,-.04],'intonaco',c,nu=1,nv=1);pian([a/2-.02,h-.09,b/2-.03],[-a+.04,0,0],[0,.09,0],'intonaco',c*.7,nu=1,nv=1)
        if aperta:pian([-w/2+.02,h-.075,d/2-.02],[w-.04,0,0],[0,0,-d+.04],'scrostato',col('#e8f0f4'),nu=1,nv=1,t=1.1)
def mucchio(x,z,c,w=2.,h=1.,d=1.3,ry=0,y=QY):  # reti ammucchiate, con sugheri
    n,k=16,7;P=[];U=[]
    for j in range(k+1):
        for i in range(n+1):a=i/n*2*math.pi;e=j/k*math.pi/2;q=.78+.5*vn(np.float64(math.cos(a)*1.7+x+e*2),np.float64(math.sin(a)*1.7+e*3+z));r=math.cos(e)**.55;P.append([math.cos(a)*r*w*q,math.sin(e)*h*q,-math.sin(a)*r*d*q]);U.append([i/n*5,j/k*2])
    P=np.array(P);F=griglia(n,k);Nn=np.zeros_like(P);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);[np.add.at(Nn,F[:,q],f) for q in range(3)]
    for j in range(k+1):m=Nn[j*(n+1)]+Nn[j*(n+1)+n];Nn[j*(n+1)]=m;Nn[j*(n+1)+n]=m
    Nn[-(n+1):]=[0,1,0]
    with fr(x,y,z,ry=ry):
        add(P,Nn,U,F,col(c),'rete');q=P[(n+1)*2:]
        for i in range(9):p=q[int(rng.integers(len(q)))];sfera(p*1.02,.11,'intonaco',col('#d4682a'),7,5)
def sfera(p,r,m,c,a=12,b=8,sy=1.,giu=0.):
    th=np.linspace(giu*math.pi/2 if giu else -math.pi/2,math.pi/2,b+1);ph=np.linspace(0,2*math.pi,a+1);T,F=np.meshgrid(th,ph,indexing='ij');N=np.stack([np.cos(T)*np.cos(F),np.sin(T),-np.cos(T)*np.sin(F)],-1).reshape(-1,3);add(np.array(p)+N*[r,r*sy,r],N/[1,sy,1],np.stack([F.ravel()/math.pi*r*2,T.ravel()*r],1),griglia(a,b),c,m)
def fronte_mare():
    # w, piani, tinta, pianterreno, stile, insegna, tende
    R=[(8.4,4,'#e6d2a6','fpf',3,2,0),(7.2,5,'#c98a72','bpb',0,6,0),(9.4,3,'#dcb884','gpg',2,9,0),'M',(8.,5,'#b8705c','bpb',1,1,'#8c2f24'),(6.6,6,'#e4d2a4','fp',0,None,0),(9.6,4,'#d8a890','bpbb',2,4,'#2f5f56'),(7.4,5,'#d4ae72','bpb',3,3,'#3d6d43'),(8.8,4,'#efe0bd','apa',1,5,0),(6.8,6,'#c28872','fp',2,None,0),(7.6,4,'#e0c096','bpb',0,7,'#c98a8a'),'G',(8.2,5,'#bf7a66','bpg',2,8,0),(7.,4,'#e8dab6','fpf',1,None,0),(9.2,3,'#d4a070','gpgf',0,None,0),(9.6,4,'#c08c78','fpff',3,None,0)]
    x=-72.
    for i,r in enumerate(R):
        if r=='M':mercato(x);x+=21.05;continue
        if r=='G':x+=5.4;continue
        w,fl,t,te,st,ins,tn=r;xc=x+w/2;z=zf(xc)+rnd(.35,-.35);li='s' if i in(0,12) else 'd' if i in(11,15) else '';ry=math.atan2(-(zf(xc+1)-zf(xc-1))/2,1);tg=[('coppi',col('#d8b79a',.72)),('ardesia',col('#b9bcc0',.62)),('coppi2',col('#e2c3a8',.85))][[0,0,1,0,0,1,2,0,0,1,0,0,2,0,0,2][i]]
        casa(xc,z,QY,w,10.2,fl,ry,t,te,li,2,tg,stile=st,h0=3.7,tipo='pad' if i in(9,) else 'due');nb=max(2,round(w/2.6))
        with fr(xc,QY,z,ry=ry):
            if ins is not None:insegna(0,3.24,min(w*.62,5.),ins)
            for k,ch in enumerate(te[:nb]):
                cx=-w/2+(k+.5)*w/nb
                if tn and ch=='b':tenda(cx-1.3,cx+1.3,3.05,1.6,tn);lampada([cx,2.5,1.1],.45)
            for q in LAMPE[-1:]:pass
        if ins==1:tavoli(xc-2.6,z+4.0,3,'#ffffff');tavoli(xc-1.6,z+6.6,2,'#ffffff')
        if ins==4:tavoli(xc-3.4,z+4.2,4,'#2f5f56')
        if ins==7:tavoli(xc-1.2,z+3.6,2,'#c98a8a',ob=False)
        x+=w+.05
def mercato(x):
    w,h=21.,5.6;xc=x+w/2;z=zf(xc)+.2;c=col('#e4d6b4');b=[-7.9,-2.65,2.65,7.9]
    with fr(xc,QY,z):
        fo=[(q-1.95,q+1.95,0,3.7) for q in b];muro(w,h,fo,'intonaco2',c,sp=lambda X,Y:np.clip(.9*np.exp(-Y/.8)+.3*np.exp(-(h-Y)/.5),0,1),passo=1.2)
        for i,q in enumerate(b):
            arco(q-1.95,q+1.95,3.7,1.3,.45,'intonaco2',c);spalle(q-1.95,q+1.95,0,3.7,.45,'blocchi',col('#c9bba2')*.8,False)
            if i==1:pian([q-1.95,0,-.42],[3.9,0,0],[0,3.7,0],'serranda',col('#54777c'),nu=1,nv=1)
            else:vetro(q-1.95,q+1.95,0,3.7,-.42,1,'#2f555a')
        for q in(-10.4,-5.28,0,5.28,10.4):hp=h if q else 4.08;box([q,hp/2,.05],[.55,hp,.14],'intonaco',col('#f0e6cc'),f='xXyYZ')
        box([0,h-.1,.12],[w+.3,.34,.3],'intonaco',col('#f0e6cc'),f='xXyYZ');insegna(0,4.6,8.6,0,h=.86)
        for s in(-1,1):
            with fr(s*w/2,0,-5.6,ry=s*math.pi/2):muro(11.2,h,[],'intonaco2',c,passo=2.5)
        padiglione(w,11.2,h,2.5,('coppi',col('#d8b79a',.72)),.55)
        for s in(-6,0,6):lampada([s,3.5,1.],.7)
        for q in(-10.4+2.6,0.02,10.4-2.6):LAMPE.append([*mondo([q+2.62 if q<0 else q-2.6 if q>1 else 0,3.4,.12]),0]) if q!=.02 else None
    for i in range(16):cassette(xc+rnd(9,-9),z+rnd(4.4,1.4),1+int(rng.integers(5)),rnd(1.5))
    ogg('hand_truck',[xc+3.4,QY,z+1.3],ry=2.8,come='carrello',c=G*1.6);ogg('industrial_pastic_container',[xc-9.6,QY,z+1.6],s=1.6,ry=.2,come='cassone');ogg('industrial_pastic_container',[xc-8.6,QY,z+1.5],s=1.6,ry=.1,come='cassone')
def scalinata(xs=31.4,z0=-61.,z1=-84.2,y1=16.4,w=4.4):
    n=round((y1-QY)/.178);dy=(y1-QY)/n;dz=(z0-z1)/n;c=col('#b7ab98')*.72
    for i in range(n):
        z=z0-i*dz;y=QY+i*dy;pian([xs-w/2,y,z],[w,0,0],[0,dy,0],'lastre',c*.9,sub=2.3,nv=1);pian([xs-w/2,y+dy,z],[w,0,0],[0,0,-dz],'lastre',c*1.15,sub=2.3,nv=1)
    k=12
    for s in(-1,1): # parapetti
        for i in range(k):
            a,b=i/k,(i+1)/k;A=np.array([xs+s*w/2,lerp(QY,y1,a),lerp(z0,z1,a)]);B=np.array([xs+s*w/2,lerp(QY,y1,b),lerp(z0,z1,b)]);u=np.array([0,1.05,0]);t=np.array([s*.34,0,0]);cc=col('#cbb892')
            for o,d,v in((A,B-A,u),(A+t-[0,7,0],B-A,u+[0,7,0]),(A+u,B-A,t)):
                nrm=np.cross(d,v);good=(nrm[0]*(-s if o is A else s)>0) if v is not t else nrm[1]>0
                pian(o,d,v,'intonaco2',cc,sub=2.4) if good else pian(o+d,-d,v,'intonaco2',cc,sub=2.4)
    for t in(.02,.5,.98):lampione(xs+w/2+.2,lerp(z0,z1,t),lerp(QY,y1,t)+.95,.8,s=.62)
    pian([xs-9,y1,z1+.6],[18,0,0],[0,0,-9],'ciottoli',col('#c6bba8')*.8,sub=2.);box([xs-5.9,y1-4,z1+.55],[6.6,10.1,.4],'pietra',col('#b5a78f'),f='xXYZ',sub=2.4);box([xs+5.9,y1-4,z1+.55],[6.6,10.1,.4],'pietra',col('#b5a78f'),f='xXYZ',sub=2.4)
    for s in(-1,1):box([xs+s*9,y1-4,z1-3.9],[.4,10.1,8.8],'pietra',col('#b5a78f'),f='xXYZ',sub=2.4)
def chiesa(x=31.4,z=-88.,y=16.4):
    bianco,scuro=col('#ece4d2'),col('#5a6660');fas=lambda j:bianco if j%2 else scuro*1.2;cor=col('#efe6d0')
    with fr(x,y,z):
        W,Hh=13.6,11.6;fo=[(-1.35,1.35,0,4.4),(-4.9,-3.5,3.2,7.),(3.5,4.9,3.2,7.),(-1.5,1.5,7.2,10.2)];muro(W,Hh,fo,'intonaco2',fas,righe=.44,passo=1.4)
        # timpano a gradoni
        n=9
        for j in range(n):
            hw=W/2*(1-(j+.0)/n);h2=W/2*(1-(j+1)/n);P=[[-hw,Hh+j*.44,0],[hw,Hh+j*.44,0],[h2,Hh+(j+1)*.44,0],[-h2,Hh+(j+1)*.44,0]];add(P,[0,0,1],np.array(P)[:,:2]/3.2,[[0,1,2],[0,2,3]],fas(j),'intonaco2')
        for s in(-1,1):
            A=np.array([s*(W/2+.35),Hh-.15,.16]);B=np.array([0,Hh+n*.44+.05,.16]);d=B-A
            for o,v in((A+[0,0,0],[0,.36,0]),):pian(o,d,v,'intonaco',cor,sub=2) if s<0 else pian(o+d,-d,v,'intonaco',cor,sub=2)
            up=np.array([0,.36,0]);pian(A+up,d,[0,0,-.5],'ardesia',col('#b9bcc0',.7),sub=2) if s<0 else pian(B+up,-d,[0,0,-.5],'ardesia',col('#b9bcc0',.7),sub=2)
            for a in(W/2-.35,2.75):box([s*a,Hh/2,.10],[.62,Hh,.24],'intonaco',cor,f='xXyYZ',sub=1.8)
        box([0,Hh-.1,.16],[W+.7,.42,.42],'intonaco',cor,f='xXyYZ',sub=2);box([0,6.6,.12],[W+.2,.34,.32],'intonaco',cor,f='xXyYZ',sub=2)
        spalle(-1.35,1.35,0,4.4,.5,'intonaco',cor);arco(-1.35,1.35,4.4,1.35,.5,'intonaco2',cor);pian([-1.35,0,-.45],[2.7,0,0],[0,4.4,0],'portone',col('#6a4528'),nu=1,nv=1,uv=(0,0,1,1))
        for a in(-1.62,1.62):tubo([[a,.3,.42],[a,.5,.42],[a,3.7,.42],[a,3.9,.42]],[.24,.17,.15,.24],'intonaco',cor,10);box([a,.15,.42],[.56,.3,.56],'intonaco',cor)
        tri([-2.3,4.75,.5],[2.3,4.75,.5],[0,5.9,.5],'intonaco',cor);box([0,4.62,.3],[4.5,.26,.6],'intonaco',cor,f='xXyYZ')
        for a,b in((-4.9,-3.5),(3.5,4.9)):spalle(a,b,3.2,7.,.3,'intonaco',cor);arco(a,b,7.,.7,.3,'intonaco2',bianco);vetro(a,b,3.2,7.,-.26,2,'#d9d2c0');box([(a+b)/2,3.1,.05],[1.8,.16,.24],'cemento',col('#d5cdbb'),f='xXyYZ')
        # rosone
        n=20;q=np.linspace(0,2*math.pi,n+1);spalle(-1.5,1.5,7.2,10.2,.32,'intonaco',cor);vetro(-1.5,1.5,7.2,10.2,-.26,2,'#d9d2c0')
        for i in range(n):
            a,b=q[i],q[i+1];f=lambda t,r:np.array([math.cos(t)*r,8.7+math.sin(t)*r,.10]);A,B,C,D=f(a,1.18),f(a,1.72),f(b,1.72),f(b,1.18);add([A,B,C,D],[0,0,1],[[0,0],[.2,0],[.2,.2],[0,.2]],[[0,1,2],[0,2,3]],cor,'intonaco');e=lambda t:np.array([math.cos(t),math.sin(t)]);sq=lambda t:np.clip(e(t)*2.4,-1.5,1.5);P=[[*(e(a)*1.7),0],[*sq(a),0],[*sq(b),0],[*(e(b)*1.7),0]];add(np.array(P)+[0,8.7,.0],[0,0,1],np.array(P)[:,:2]/3,[[0,1,2],[0,2,3]],bianco,'intonaco2')
        for i in range(8):t=i*math.pi/4;rod([math.cos(t)*.35,8.7+math.sin(t)*.35,-.1],[math.cos(t)*1.3,8.7+math.sin(t)*1.3,-.1],.06,'intonaco',cor)
        # navata e absidi
        L=21.
        for s in(-1,1):
            with fr(s*6.2,0,-L/2,ry=s*math.pi/2):
                fo=[(q-.6,q+.6,6.,8.6) for q in(-7,-2.4,2.4,7)];muro(L,11.2,fo,'intonaco2',col('#e6cf9f'),passo=2.4)
                for f in fo:finestra(*f,G*1.4,'#333333','nuda','#d9d2c0',1)
                for q in(-10,-4.7,0,4.7,10):box([q,5.4,.2],[.7,10.8,.5],'intonaco2',col('#e6cf9f'),f='xXYZ',sub=3)
        with fr(0,0,-L,ry=math.pi):muro(12.4,11.2,[],'intonaco2',col('#e6cf9f'),passo=3)
        tetto(12.6,L,11.3,3.9,('ardesia',col('#b9bcc0',.62)),cor=None,dett=0) if False else None
        for s in(-1,1):A=[s*6.6,11.05,-.2];pian(A if s>0 else [A[0],A[1],-L-.2],[0,0,-L*s],[-s*6.6,3.9,0],'ardesia',col('#b9bcc0',.62),sub=2.2)
        # campanile
        with fr(10.6,0,-3.2):
            a=5.;hc=[(0,12.4,0),(12.8,17.2,1),(17.6,22.6,2)];k=col('#e2b98c')
            for ax in range(4):
                with fr(0,0,0,ry=ax*math.pi/2):
                    with fr(0,0,a/2):
                        muro(a,12.4,[(-.35,.35,8.2,9.8)],'intonaco2',k,passo=1.6,y0=-3);finestra(-.35,.35,8.2,9.8,cor,'#333333','nuda','#5b3d27',1)
                        muro(a,17.4,[],'intonaco2',k,passo=1.3,y0=12.4);muro(a,22.6,[(-1.05,1.05,18.4,21.7)],'intonaco2',k,passo=1.3,y0=17.4);arco(-1.05,1.05,21.7,1.05,.55,'intonaco2',k);spalle(-1.05,1.05,18.4,21.7,.55,'intonaco',cor)
                        if ax in(0,1,3):
                            q=np.linspace(0,2*math.pi,25)[:-1];P=np.r_[[[0,0,0]],np.stack([np.cos(q)*1.2,np.sin(q)*1.2,0*q],1)]+[0,15.1,.05];add(P,[0,0,1],P[:,:2],[[0,1+i,1+(i+1)%24] for i in range(24)],col('#f4eedd'),'intonaco');rod([0,15.1,.10],[0,15.95,.10],.035,c=col('#15181a'));rod([0,15.1,.10],[.52,14.8,.10],.045,c=col('#15181a'))
                            for i in range(12):t=i*math.pi/6;rod([math.cos(t)*.98,15.1+math.sin(t)*.98,.08],[math.cos(t)*1.12,15.1+math.sin(t)*1.12,.08],.028,c=col('#15181a'),n=4)
                        for s in(-1,1):box([s*(a/2-.3),8,.04],[.55,29,.12],'intonaco',cor,f='xXYZ',sub=3)
            for h in(12.4,17.4,22.7):box([0,h,0],[a+.7,.42,a+.7],'intonaco',cor,sub=2)
            pian([-2.4,18.3,2.4],[4.8,0,0],[0,0,-4.8],'cemento',G);tubo([[0,21.,0],[0,20.5,0],[0,19.7,0],[0,19.35,0]],[.16,.42,.52,.74],'ruggine',col('#8a7440'),12)
            for i in range(8):
                with fr(0,22.9,0,ry=i*math.pi/4):pian([-.93,0,2.2],[1.86,0,0],[0,2.,0],'intonaco2',k,nu=1,nv=1)
            sfera([0,24.9,0],2.35,'ruggine',col('#5f9484'),18,8,1.15,giu=1e-6);tubo([[0,27.4,0],[0,28.6,0]],[.5,.42],'intonaco',cor,8);sfera([0,28.7,0],.46,'ruggine',col('#5f9484'),8,4,giu=1e-6);rod([0,29,0],[0,31.4,0],.05);rod([-.5,30.6,0],[.5,30.6,0],.045);lampada([0,19.6,3.6],.9);lampada([0,20.,0],1.1)
        for q in(-4.4,4.4):lampione(q,4.4,0,1.)
LH=[-131.,0.,-6.,0.]
def faro():
    x,z=LH[0],LH[2];y=hh(x,z)-1;LH[1]=y;a=col('#ece5d3');b=col('#cfc6b0')
    with fr(x,y,z):
        box([0,1.2,0],[15,3.6,15],'pietra',col('#a89f8c'),sub=2.2);pian([-7.5,3.01,7.5],[15,0,0],[0,0,-15],'lastre',col('#b8b0a0')*.8)
        for w0,w1,h,y0,fi in((8.2,7.2,14,2.6,(6,11)),(6.1,5.4,12,17,(20.5,25.5))):
            for ax in range(4):
                with fr(0,y0,0,ry=ax*math.pi/2):
                    n,k=4,7;P=[];U=[]
                    for j in range(k+1):
                        w=lerp(w0,w1,j/k)/2
                        for i in range(n+1):P.append([lerp(-w,w,i/n),h*j/k,w]);U.append([lerp(-w,w,i/n)/3.2,h*j/k/3.2])
                    add(P,[0,(w0-w1)/2,h],U,griglia(n,k),a,'scrostato',[.7*math.exp(-(p[1])/2.5) for p in P])
                    if ax<2:
                        for f in fi:w=lerp(w0,w1,(f-y0)/h)/2;box([0,f-y0,w],[1.15,1.9,.12],'intonaco',b,f='xXyYZ');vetro(-.42,.42,f-y0-.75,f-y0+.75,w+.08,0,'#3f5f55')
        for w,yy in((9.6,16.8),(7.6,29.2)):
            box([0,yy,0],[w,.5,w],'cemento',b,sub=2);box([0,yy-.5,0],[w-.7,.5,w-.7],'cemento',b,sub=2)
            for s in range(4):
                with fr(0,yy+.25,0,ry=s*math.pi/2):e=w/2-.15;ringhiera((-e,e),(e,e),0,1.1)
        tubo([[0,29.4,0],[0,31.,0]],[2.1,1.9],'intonaco',a,18);tubo([[0,31,0],[0,33.4,0]],1.62,LAMPA,col([1,.86,.62]),18)
        for i in range(8):
            t=i*math.pi/4;rod([math.cos(t)*1.75,31,math.sin(t)*1.75],[math.cos(t)*1.75,33.5,math.sin(t)*1.75],.07)
        tubo([[0,33.4,0],[0,33.55,0]],2.05,'ruggine',col('#5b8076'),18);sfera([0,33.5,0],2.02,'ruggine',col('#5b8076'),18,7,.8,giu=1e-6);tubo([[0,35,0],[0,35.7,0]],[.3,.2],'ruggine',col('#5b8076'),8);rod([0,35.6,0],[0,38.2,0],.035)
        with fr(0,3,4.12):porta(-.7,.7,2.5,.06,'#3f6d5c');box([0,2.6,.1],[1.9,.22,.3],'cemento',b)
        with fr(-12,1.2,-2):casa(0,0,0,9,6.6,2,0,'#e2b985','fpf','sd',1,('coppi',col('#d8b79a',.72)),stile=0)
        lampada([0,4.9,7.2],1.1);lampada([-8,3.6,1.6],.8);LH[3]=y+32.2
MOLE=[[[-77,-52],[-88,-14],[-82,20],[-60,45],[-26,57]],[[77,-52],[89,-20],[85,12],[63,38],[26,57]]]
ROCCE=[]
def catmull(p,n):
    p=[np.array(q,float) for q in p];p=[2*p[0]-p[1],*p,2*p[-1]-p[-2]];r=[]
    for i in range(1,len(p)-2):
        a,b,c,d=p[i-1:i+3];t0,t1=0,np.linalg.norm(b-a)**.5;t2=t1+np.linalg.norm(c-b)**.5;t3=t2+np.linalg.norm(d-c)**.5
        for t in np.linspace(t1,t2,n,endpoint=False):A1=(t1-t)/(t1-t0)*a+(t-t0)/(t1-t0)*b;A2=(t2-t)/(t2-t1)*b+(t-t1)/(t2-t1)*c;A3=(t3-t)/(t3-t2)*c+(t-t2)/(t3-t2)*d;B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3;r.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    return np.array(r+[p[-2]])
def molo(mi):
    c=catmull(MOLE[mi],60);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];Lt=L[-1];s=-1 if mi==0 else 1
    def at(d,o,y):
        d=min(max(d,0),Lt);p=np.array([np.interp(d,L,c[:,0]),np.interp(d,L,c[:,1])]);e=.5;q=np.array([np.interp(min(d+e,Lt),L,c[:,0]),np.interp(min(d+e,Lt),L,c[:,1])])-np.array([np.interp(max(d-e,0),L,c[:,0]),np.interp(max(d-e,0),L,c[:,1])]);q/=np.linalg.norm(q);return np.array([p[0]+q[1]*o*-s*-1*(1 if True else 0),y,p[1]-q[0]*o*s])
    # verso l'esterno: o>0
    tst=at(30,3,0);cen=np.array([0,0,0]);sg=1 if np.linalg.norm(tst-cen)>np.linalg.norm(at(30,-3,0)-cen) else -1;A=lambda d,o,y:at(d,o*sg,y)
    n=round(Lt/2.4);pr=[(-3,-3.2),(-3,1.55),(-2.85,1.93),(.9,1.98),(1.0,3.35),(1.95,3.42),(2.05,1.8)];M=['blocchi','cemento','lastre','blocchi','cemento','blocchi'];C=[col('#b8ad9c')*.6,col('#c3bcae')*.8,col('#b9b1a4')*.62,col('#c6bca9')*.72,col('#c3bcae')*.8,col('#b8ad9c')*.6]
    for j in range(len(pr)-1):
        (o0,y0),(o1,y1)=pr[j],pr[j+1];ln=math.hypot(o1-o0,y1-y0);k=max(1,round(ln/1.9));P=[];U=[]
        for i in range(n+1):
            d=i/n*Lt
            for q in range(k+1):v=q/k;P.append(A(d,lerp(o0,o1,v),lerp(y0,y1,v)));U.append([d/TS[M[j]],v*ln/TS[M[j]]])
        P=np.array(P);F=griglia(k,n);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,q],f) for q in range(3)];tn=(P[k+1+0]-P[0]);want=np.cross(tn,P[1]-P[0]);
        # il lato visibile guarda fuori dal corpo del molo
        mid=P[(n//2)*(k+1)+k//2];body=A(Lt*(n//2)/n,-.5 if j<3 else 1.5,.5);sgn=1 if N[(n//2)*(k+1)+k//2]@(mid-body)>0 else -1;add(P,N*sgn,U,F if sgn>0 else F[:,::-1],C[j],M[j])
    nr=int(Lt/1.55)
    for i in range(nr):
        d=(i+.5)*Lt/nr
        for j in range(4):q=A(d+rnd(.5,-.5),2.7+j*2.0+rnd(.6,-.6),lerp(2.2,-1.5,j/3)+rnd(.35,-.25));ROCCE.append([*q,rnd(1.5,.85)])
        if i%2:q=A(d,-3.6-rnd(.5),-.85+rnd(.3));ROCCE.append([*q,rnd(.95,.55)])
    for d in np.arange(14,Lt-10,24):p=A(d,.45,1.96);lampione(p[0],p[2],1.96,.75,s=.86)
    e=MOLE[mi][4];cc=col('#2f8a52' if mi else '#c23327')
    with fr(e[0],0,e[1]):
        tubo([[0,-3.3,0],[0,1.6,0],[0,1.9,0]],[5.6,5.3,5.1],'blocchi',col('#b8ad9c')*.62,28,t=2.4);disco([0,1.9,0],5.1,'lastre',col('#b9b1a4')*.62,28);tubo([[0,1.9,0],[0,3.,0]],[1.35,1.15],'cemento',col('#d5cfbf'),16);disco([0,3.,0],1.15,'cemento',col('#d5cfbf'),16)
        tubo([[0,3,0],[0,4.6,0]],[.80,.75],'intonaco',cc,16);tubo([[0,4.6,0],[0,5.6,0]],[.75,.72],'intonaco',col('#efeae0'),16);tubo([[0,5.6,0],[0,7.5,0]],[.72,.64],'intonaco',cc,16);tubo([[0,7.45,0],[0,7.6,0]],1.05,'cemento',cc,16,cap=True)
        for i in range(10):t=i*math.pi/5;rod([math.cos(t),7.6,math.sin(t)],[math.cos(t),8.4,math.sin(t)],.022,c=col('#dcd8cc'),n=4)
        tubo([[math.cos(t)*1.,8.4,math.sin(t)*1.] for t in np.linspace(0,2*math.pi,17)],.025,'ruggine',col('#dcd8cc'),5);tubo([[0,7.6,0],[0,8.35,0]],[.34,.30],LAMPA,col([.05,1.2,.25] if mi else [1.3,.05,.03]),12);tubo([[0,8.35,0],[0,8.5,0]],[.42,.2],'intonaco',cc,12,cap=True);lampada([0,8.,0],.05)
    for i in range(38):t,r=rnd(6.28),rnd(7.7,5.6);ROCCE.append([e[0]+math.cos(t)*r,lerp(.6,-1.5,(r-5.6)/2.1)+rnd(.2,-.2),e[1]+math.sin(t)*r,rnd(1.35,.8)])
# ───────── dintorni
CASE=[]  # (x,z,raggio) di cio' che e' costruito: niente alberi dentro
def castello(x=176.,z=None):  # rocca costiera: basamento a scarpa, torri merlate su beccatelli, feritoie, cappella e bastione tondo
    z=z if z is not None else coast(x)-15;y=hh(x,z)-1.;c=col('#978c79')*.80;ch=c*1.12;CASE.append((x,z,15.));PT='blocchi'
    def merli(a,h,w=.5):
        n=max(3,int(a/1.3));[box([(i-(n-1)/2)*a/n,h+.62,-w/2+.02],[a/n*.56,1.25,w],PT,ch,f='xXYzZ',sub=2) for i in range(n)]
    def torre(X,Z,a,h,y0=-15.,ry=0.,fin=2):
        with fr(X,0,Z,ry=ry):
            for ax in range(4):
                with fr(0,0,0,ry=ax*math.pi/2):
                    s=.9 # scarpa
                    quadr([-a/2-s,y0,a/2+s],[a/2+s,y0,a/2+s],[a/2,1.6,a/2],[-a/2,1.6,a/2],PT,c*.92,sub=2.2);box([0,1.68,a/2+.04],[a+.16,.24,.16],PT,ch,f='xXyYZ',sub=3)
                    with fr(0,0,a/2):
                        fo=[(-.13,.13,h*.30,h*.30+1.4)]+([(-.55,-.0,h*.56,h*.56+1.35),(.12,.67,h*.56,h*.56+1.35)] if fin>1 and ax%2==0 else [(-.13,.13,h*.60,h*.60+1.3)])
                        muro(a,h,fo,PT,c,passo=1.6,y0=1.6)
                        for f in fo:spalle(*f,.55,PT,c*.75);vetro(*f,-.5,0,'#2a2a28')
                        n=max(4,int(a/.75))
                        for i in range(n):q=(i-(n-1)/2)*a/n;box([q,h-.20,.22],[.24,.62,.44],PT,ch,f='xXyZ');
                        box([0,h+.22,.22],[a+.9,.32,.46],PT,ch,f='xXyYZ',sub=2)
                        with fr(0,h+.36,.42):merli(a+.8,0.)
            pian([-a/2,h+.05,a/2],[a,0,0],[0,0,-a],'lastre',c*.8)
    def cortina(p,q,h):
        L=math.hypot(q[0]-p[0],q[1]-p[1]);r=math.atan2(-(q[1]-p[1]),q[0]-p[0])
        with fr((p[0]+q[0])/2,0,(p[1]+q[1])/2,ry=r):
            for sg in(0,math.pi):
                with fr(0,0,0,ry=sg):
                    quadr([-L/2,-13.,1.6],[L/2,-13.,1.6],[L/2,1.2,.55],[-L/2,1.2,.55],PT,c*.9,sub=2.4)
                    with fr(0,0,.55):fo=[(q-.11,q+.11,h*.5,h*.5+1.1) for q in np.arange(-L/2+2.2,L/2-1.5,3.4)];muro(L,h,fo,PT,c,passo=1.9,y0=1.2);[(spalle(*f,.4,PT,c*.75),vetro(*f,-.35,0,'#2a2a28')) for f in fo];box([0,h+.06,.08],[L,.2,.22],PT,ch,f='yYZ',sub=3);merli(L,h+.12)
            pian([-L/2,h+.02,.55],[L,0,0],[0,0,-1.1],'lastre',c*.8)
    with fr(x,y,z,ry=.25):
        torre(0,-1,8.4,18.);torre(-13,5,4.8,9.,ry=.2,fin=1);torre(12.4,6,5.,10.,ry=-.15,fin=1);torre(-10.5,-10,4.4,8.2,fin=1);torre(10.5,-10,4.4,8.2,fin=1)
        for p,q,h in(((-13,5),(12.4,6),6.),((-13,5),(-10.5,-10),5.6),((12.4,6),(10.5,-10),5.8),((-10.5,-10),(10.5,-10),5.6)):cortina(p,q,h)
        with fr(5.6,0,-3.4): # palazzetto con tetto di ardesia
            for ax,(a,b) in enumerate(((5.2,7.),(7.,5.2),(5.2,7.),(7.,5.2))):
                with fr(0,0,0,ry=ax*math.pi/2):
                    with fr(0,0,b/2):
                        fo=[(q-.42,q+.42,6.4,7.9) for q in((-1.2,1.2) if a<6 else (-2.1,0,2.1))];muro(a,9.4,fo,'intonaco2',col('#cdb892')*.9,passo=2.);[finestra(*f,ch,'#4a5a3a','aperta','#efeae0',1) for f in fo]
            with fr(0,0,3.5):padiglione(5.2,7.,9.4,2.1,('ardesia',col('#7e858c')),.35)
        for q in(-10.,-3.2,3.6,10.):lampada([q,3.3,8.4 if abs(q)>5 else 7.6],1.15)
        rod([0,18.4,-1],[0,26.,-1],.06,n=5);lampada([0,19.6,3.8],.9)
        for a,b in((0.05,1.),(2.05,-1.)):pian([a,24.,-1],[b*2.,0,0],[0,1.4,0],'tessuto',col('#c9463a'),sub=1.)
def viadotto(x0=96.,z0=-104.,x1=206.,z1=-126.,y=33.,n=9):  # ferrovia ad archi
    L=math.hypot(x1-x0,z1-z0);r=math.atan2(-(z1-z0),x1-x0);c=col('#c0ae90')*.95;s=L/n;pw=2.5;w=5.2;sg=(s-pw)/2
    with fr(x0,0,z0,ry=r):
        for i in range(n+1):
            X=i*s;m=mondo([X,0,0]);g=hh(m[0],m[2])-3
            if i<=n:
                if g<y-8.5:box([X,(g+y-3.2-sg)/2,0],[pw,y-3.2-sg-g,w],'pietra',c,f='xXzZ',sub=2.6);box([X,y-3.2-sg,0],[pw+.5,.4,w+.4],'blocchi',c)
            if i<n:
                k=12;t=np.linspace(0,math.pi,k+1);ax=X+s/2-np.cos(t)*sg;ay=y-3.2-sg+np.sin(t)*sg
                for f in(-1,1):
                    P=np.r_[np.stack([ax,ay,0*ax+f*w/2],1),np.stack([ax,0*ax+y,0*ax+f*w/2],1)];F=griglia(k,1);add(P,[0,0,f],P[:,:2]/TS['pietra'],F if f>0 else F[:,::-1],c,'pietra')
                P=np.r_[np.stack([ax,ay,0*ax-w/2],1),np.stack([ax,ay,0*ax+w/2],1)];N=np.stack([np.cos(t),-np.sin(t),0*t],1);add(P,np.r_[N,N],np.stack([np.r_[t,t]*sg/2.6,P[:,2]/2.6],1),griglia(k,1),c,'pietra')
            if i<=n:
                for f in(-1,1):yb=y-3.2-sg;pian([X-pw/2,yb,f*w/2] if f>0 else [X+pw/2,yb,-w/2],[pw*f,0,0],[0,y-yb,0],'pietra',c,sub=3)
        for f in(-1,1):box([L/2,y+.45,f*(w/2-.15)],[L+8,1.1,.42],'blocchi',c*1.05,sub=4);box([L/2,y-.05,f*(w/2+.1)],[L+8,.35,.5],'blocchi',c*1.1,sub=4)
        pian([-4,y,w/2],[L+8,0,0],[0,0,-w],'terra',col('#8d8478')*.7,sub=4)
        for q in(-.72,.72):box([L/2,y+.12,q],[L+8,.14,.09],'ruggine',col('#6a5d50'),sub=20)
        for i in range(0,n+1,2):rod([i*s,y,-1.9],[i*s,y+5.8,-1.9],.07);rod([i*s,y+5.4,-1.9],[i*s,y+5.6,.3],.04)
    global TRENO;a=[x0,y,z0];TRENO=[x0,y,z0,x1,z1]
    for i in range(12):X=x0+(x1-x0)*i/11;CASE.append((X,z0+(z1-z0)*i/11,5.))
RISERVE=[(-55,-170,40.),(-80,-150,9.),(-82,-132,8.),(-84,-114,8.),(-84,-96,8.),(-83,-80,8.)]  # x,z,raggio: qui stanno il castello grande e le mura che scendono al paese
libero=lambda x,z,m=0.:all(math.hypot(a-x,b-z)>r+m for a,b,r in RISERVE)
def collina():
    n=0;t=0;Q=[]
    # seconda e terza fila, appoggiate alla collina
    for zr,xs,dt in((-77.5,[-66,-55.5,-45.5,-35,-24.5,-14,-3.5,7.5,17,46.5,57,67],1),(-94,[-71,-59,-48,-36,-25.5,-13,-2,9.5,52,63,75],1),(-111,[-62,-50,-37.5,-24,-12,1,13,24,42,55,68],1),(-131,[-70,-52,-34,-19,-4,12,27,45,60],1)):
        for x in xs:
            x+=rnd(1.2,-1.2);z=zr+rnd(1.6,-1.6);w=rnd(9.6,7.2);d=rnd(10.5,8.5);y=max(hh(x,z),hh(x,z-d*.5)-2.4)+.3;fl=int(rng.integers(3,6)) if zr>-100 else int(rng.integers(2,5));casa(x,z,y,w,d,fl,rnd(.12,-.12)-x*.0012,lati='sd',dett=dt if zr>-80 else 1,h0=3.3,terra=''.join(pick('ffp-f') for _ in range(5)),base=7.);CASE.append((x,z-d/2,8.4));Q.append((x,z-d/2))
            if rnd()<.4:lanterna(x+w/2-.6,y+3.1,z+.02,0,.6)
    while n<46 and t<3000:
        t+=1;x=rnd(250,-112);d=rnd(235,30);z=float(coast(np.clip(x,-70,70)))-d if abs(x)<100 else float(coast(x))-d
        if (abs(x)<84 and z>-140) or (x<-96 and z>-60) or (abs(x-176)<26 and d<48) or (90<x<212 and -140<z<-92):continue
        if any(math.hypot(q[0]-x,q[1]-z)<17 for q in Q) or not libero(x,z,7.):continue
        sl=abs(hh(x+4,z)-hh(x-4,z))+abs(hh(x,z+4)-hh(x,z-4))
        if sl>9.5:continue
        y=hh(x,z);w=rnd(11.5,7.6);dd=rnd(10,7.6);casa(x,z+dd/2,y+.7,w,dd,2+int(rnd(2.5)),rnd(.3,-.3)-x*.0016,lati='sd',dett=1,base=6.);Q.append((x,z));CASE.append((x,z,8.6));n+=1
        if n%4==0:
            with fr(x,y,z+dd/2+2.5):lampada([0,3.4,0],.7)
    # muri a secco delle fasce
    for i in range(46):
        x0=rnd(230,-116);d=rnd(190,26);L=rnd(60,24);k=round(L/3);b=np.clip(x0,-70,70) if abs(x0)<100 else x0;z0=float(coast(b))-d
        if abs(x0+L/2)<80 and z0>-128 or (x0<-90 and z0>-70):continue
        X=np.linspace(x0,x0+L,k+1);Z=z0+2.6*np.sin(np.linspace(0,3.2,k+1)+i);Y=H(X,Z)
        if any(math.hypot(q[0]-x,q[1]-z)<9 for q in Q for x,z in((X[0],Z[0]),(X[k//2],Z[k//2]),(X[-1],Z[-1]))) or not all(libero(a,b) for a,b in zip(X,Z)):continue
        P=np.r_[np.stack([X,Y-1.2,Z],1),np.stack([X,Y+1.25,Z],1),np.stack([X,Y+1.25,Z-.6],1)];U=np.r_[np.stack([X/2.6,Y*0],1),np.stack([X/2.6,Y*0+.95],1),np.stack([X/2.6,Y*0+1.2],1)];add(P,np.r_[np.tile([0,.2,1.],(k+1,1)),np.tile([0,.75,.6],(k+1,1)),np.tile([0,1.,0],(k+1,1))],U,griglia(k,2),col('#b3a68e'),'pietra')
def strada(xa,xb,d,larg=5.,passo=4.):  # strada costiera con muretto e lampioni lontani
    n=round(abs(xb-xa)/passo);X=np.linspace(xa,xb,n+1);Z=coast(X)-d;k=np.array([1,4,7,8,7,4,1])/32.;Z=np.convolve(np.pad(Z,3,'edge'),k,'valid');Y=np.convolve(np.pad(np.maximum(H(X,Z),H(X,Z-2)),3,'edge'),k,'valid')+.35;T=np.gradient(np.stack([X,Z],1),axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);Nn=np.stack([-T[:,1],T[:,0]],1)*np.sign(T[:,:1]);o=lambda a,y:np.stack([X+Nn[:,0]*a,Y+y,Z+Nn[:,1]*a],1);s=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))]
    prof=[(-larg/2,0),(larg/2,0),(larg/2,.95),(larg/2+.4,.95),(larg/2+.4,-6)]
    for j,(m,c) in enumerate((('cemento',col('#6d6a66')),('intonaco2',col('#cfc4ab')),('cemento',col('#cfc7b6')),('blocchi',col('#6e6c66')*.62))):
        a,b=prof[j],prof[j+1];P=np.r_[o(*a),o(*b)];l=math.hypot(b[0]-a[0],b[1]-a[1]);nn=np.array([-(b[1]-a[1]),b[0]-a[0]])/l;NN=np.stack([Nn[:,0]*nn[0],0*X+nn[1],Nn[:,1]*nn[0]],1);U=np.r_[np.stack([s/3,0*s],1),np.stack([s/3,0*s+l/3],1)];F=griglia(n,1);f=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]]);add(P,np.r_[NN,NN],U,F if f@NN[0]>0 else F[:,::-1],c,m)
    for i in range(1,n,2):  # contrafforti del muraglione
        q=o(larg/2+.62,-4.2)[i];g=float(hh(q[0],q[2]));hb=Y[i]+.55-g
        if hb>1.6:box([q[0],g-.6+(hb+.6)/2,q[2]],[.95,hb+.6,.8],'blocchi',col('#77756f')*.62,ry=math.atan2(T[i,1]*-np.sign(T[i,0]),abs(T[i,0])),f='xXYZ',sub=3)
    P=o(-larg/2-3.5,5.);A=np.r_[o(-larg/2,0),P];NN=np.tile([0,.55,.8],(2*(n+1),1));F=griglia(n,1);f=np.cross(A[F[0,1]]-A[F[0,0]],A[F[0,2]]-A[F[0,0]]);add(A,NN,np.r_[np.stack([s/8,0*s],1),np.stack([s/8,0*s+.75],1)],F if f[2]>0 else F[:,::-1],[.5,.5,.5],TERRA)
    for i in range(3,n,6):
        p=o(-larg/2+.4,0)[i];rod(p,p+[0,5.2,0],.06,n=4);q=p+[Nn[i,0]*1.2,5.35,Nn[i,1]*1.2];rod(p+[0,5.2,0],q,.045,n=4);box(q,[.3,.12,.5],LAMPA,col([1,.70,.38]));LAMPS.append([*(q-[0,.3,0]).tolist(),1.])
    for i in range(0,n+1):CASE.append((X[i],Z[i],4.5))
def villaggio(x0,x1,n,d0=8,d1=90):  # paese lontano: case semplici
    Q=[]
    for _ in range(n*12):
        if len(Q)>=n:break
        x=rnd(x1,x0);z=float(coast(x))-d0-(rnd()**1.6)*(d1-d0);y=hh(x,z)
        if y<.8 or any(math.hypot(a-x,(b-z)*1.3)<8 for a,b in Q):continue
        Q.append((x,z));w,d,h=rnd(9,6.5),rnd(9,7),rnd(13,6.5);c=col(pick(TINTE));CASE.append((x,z,6.))
        with fr(x,y-1,z,ry=rnd(.4,-.4)):
            for ax,(a,b) in enumerate(((w,d),(d,w),(w,d),(d,w))):
                with fr(0,0,0,ry=ax*math.pi/2):pian([-a/2,0,b/2],[a,0,0],[0,h+1,0],'intonaco2',c,sub=6)
            nf=int((h-1)/3);nb=2 if w<8 else 3
            for f in range(nf):
                for i in range(nb):X=(i-(nb-1)/2)*w/nb;pian([X-.5,2.2+f*3,d/2+.04],[1.,0,0],[0,1.5,0],VETRO,col('#e9e4d8'),nu=1,nv=1,uv=(0,0,1,1),x=rnd(.02,.98))
            with fr(0,0,d/2):padiglione(w,d,h+1,rnd(2.4,1.6),tegole(),.3)
    for i in range(max(3,n//5)):x=lerp(x0,x1,(i+.5)/max(3,n//5));z=float(coast(x))-9;LAMPS.append([x,hh(x,z)+5,z,1.2])
def terreno():
    global GR
    GR='colline';nu,nv=(168,64) if not SV else (120,44);q=np.linspace(-1,1,nu+1);X=np.sign(q)*(np.abs(q)*205+np.abs(q)**3.2*1100);v=np.linspace(0,1,nv+1);D=np.where(v<.07,lerp(-7,0,v/.07),((np.maximum(v-.07,0))/.93)**1.9*720);XX,DD=np.meshgrid(X,D);ZZ=coast(XX)-DD;YY=H(XX,ZZ)
    e=.6;gx=(H(XX+e,ZZ)-H(XX-e,ZZ))/(2*e);gz=(H(XX,ZZ+e)-H(XX,ZZ-e))/(2*e);P=np.stack([XX,YY,ZZ],-1).reshape(-1,3);N=np.stack([-gx,1+0*gx,-gz],-1).reshape(-1,3);Vl=np.zeros_like(DD);Vl[1:]=np.cumsum(np.sqrt(np.diff(XX,axis=0)**2+np.diff(YY,axis=0)**2+np.diff(ZZ,axis=0)**2),0);Xl=np.zeros_like(DD);Xl[:,1:]=np.cumsum(np.sqrt(np.diff(XX,axis=1)**2+.5*np.diff(YY,axis=1)**2+.25*np.diff(ZZ,axis=1)**2),1);add(P,N,np.stack([Xl,Vl],-1).reshape(-1,2)/8.,griglia(nu,nv),[.5,.5,.5],TERRA)
    GR='lontano' # monti e capi all'orizzonte, dal mare fino a dietro il paese
    def catena(R,h,sd,n=150,m=9,a0=-1.35,a1=1.35,base=-30,sp=.42):
        a=np.linspace(a0,a1,n+1);env=np.clip(1.15-np.abs(a/a1)**3.2,0.02,1);r=1-np.abs(2*fbm(a*7+sd,0*a+sd*1.7,5)-1);k=env*(.35+.75*fbm(a*3.1+sd*2,0*a+sd,3))*(.62+.55*r)*h;v=np.linspace(0,1,m+1);A,V=np.meshgrid(a,v);K=np.broadcast_to(k,A.shape);rr=R*(1-sp*(1-V)**1.3);w=fbm(A*24+sd,V*5+sd,4)-.5;Y=base+(K-base)*V**.85+w*h*.22*np.sin(V*math.pi)**.8;X=np.sin(A)*(rr+w*R*.05);Z=-60-np.cos(A)*(rr+w*R*.05)
        P=np.stack([X,Y,Z],-1);du=np.gradient(P,axis=1);dv=np.gradient(P,axis=0);N=np.cross(du.reshape(-1,3),dv.reshape(-1,3));N*=np.sign(N[:,1:2]+1e-9);F=griglia(n,m);Pp=P.reshape(-1,3);f=np.cross(Pp[F[:,1]]-Pp[F[:,0]],Pp[F[:,2]]-Pp[F[:,0]]).mean(0);add(Pp,N,Pp[:,[0,1]]/60.,F if f@np.array([0,.4,1])>0 else F[:,::-1],col('#8f9a78')*.5+.25*V.reshape(-1,1)*col('#b8ab97'),LONTANO)
    catena(2300,330,1.3,150,9);catena(3900,620,4.1,150,8,-1.45,1.45);catena(6200,1080,7.7,150,7,-1.5,1.5);GR='porto'
    def capo(x0,z0,x1,z1,h,lar,sd):
        n,m=44,14;u=np.linspace(0,1,n+1);v=np.linspace(-1,1,m+1);U,W=np.meshgrid(u,v);e=(1-U**2.6)*(.72+.5*fbm(U*6+sd,0*U+sd,3));dx,dz=x1-x0,z1-z0;L=math.hypot(dx,dz);nx,nz=-dz/L,dx/L;k=lar*(1.05-U**2)*(1+.35*(fbm(U*9+sd,W*2+sd,3)-.5));X=x0+dx*U+nx*W*k;Z=z0+dz*U+nz*W*k;Y=-14+(h*e+14)*np.clip(1-np.abs(W)**1.7,0,1)**.8*(.8+.4*fbm(U*14+sd,W*4,4));P=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3));N*=np.sign(N[:,1:2]+1e-9);Pp=P.reshape(-1,3);F=griglia(n,m);f=np.cross(Pp[F[:,1]]-Pp[F[:,0]],Pp[F[:,2]]-Pp[F[:,0]]).sum(0);add(Pp,N,Pp[:,[0,1]]/60.,F if f[1]>0 else F[:,::-1],col('#8f9a78')*.6,LONTANO)
    global GR2;GR='lontano';capo(-1500,-900,-2350,60,250,330,2.2);capo(1550,-900,2650,-120,300,380,5.4);capo(-2600,-1700,-4600,-300,520,700,8.1);capo(2700,-1900,5200,-700,480,800,3.3);GR='porto'
ALB=[]
def verde():
    qx=np.array([c[0] for c in CASE]);qz=np.array([c[1] for c in CASE]);qr=np.array([c[2] for c in CASE])
    def libero(x,z,r=0):return not len(qx) or bool(np.all(np.hypot(qx-x,qz-z)>qr+r))
    cel={}
    def vicino(x,z,r):
        i,j=int(x//4),int(z//4);n=int(r//4)+1
        return any((a-x)**2+(b-z)**2<r*r for p in range(i-n,i+n+1) for q in range(j-n,j+n+1) for a,b in cel.get((p,q),()))
    def metti(x,z,t,h,r,dy=-.15):
        if vicino(x,z,r):return False
        cel.setdefault((int(x//4),int(z//4)),[]).append((x,z));dy=-h*.32 if t in('macchia','macchia2','cespo') else dy;ALB.append([x,hh(x,z)+dy,z,h/AL[t][2],AL[t][0]]);return True
    chiesa_ok=lambda x,z:not(18<x<48 and -122<z<-60);ban=lambda x,z:abs(x)<80 and z>-72
    M=2600 if SV else 11000;n=0
    X=rng.uniform(-1,1,M*9);X=np.sign(X)*(np.abs(X)**1.25)*980;d=5+rng.random(M*9)**1.55*520;Z=coast(X)-d;Y=H(X,Z);g=4.;sl=np.hypot(H(X+g,Z)-H(X-g,Z),H(X,Z+g)-H(X,Z-g))/(2*g);dn=fbm(X*.012+4,Z*.012,3);d2=fbm(X*.05+9,Z*.05+2,2);u=rng.random(M*9);w=rng.random(M*9)
    for i in range(len(X)):
        if n>=M:break
        x,z,a=float(X[i]),float(Z[i]),abs(float(X[i]));bosco=max(ss(.36,.56,dn[i]),.80 if d[i]<230 and a<330 else 0);far=d[i]>300 or a>520
        if Y[i]<2.2 or ban(x,z) or not chiesa_ok(x,z) or u[i]>.10+.90*bosco*(.45+.8*d2[i]) or sl[i]>1.5:continue
        if not libero(x,z,1.0):continue
        k=w[i]
        if sl[i]>.75 or d[i]<26:t,h,r=('macchia',rnd(3.4,1.8),1.9) if k<.42 else ('macchia2',rnd(2.8,1.5),1.7) if k<.72 else ('cespo',rnd(2.8,1.5),1.4) if k<.90 else ('ombrello',rnd(9.5,6.),4.)
        elif a<230 and d[i]<150 and k<.50:t,h,r=('ulivo',rnd(5.2,3.6),3.3)
        elif far:t,h,r=('leccio',rnd(9,5.5),3.8) if k<.55 else ('ombrello',rnd(13,8),5.) if k<.80 else ('albero',rnd(8,5),3.6)
        else:t,h,r=('leccio',rnd(7,4),3.) if k<.36 else ('ombrello',rnd(12.5,7.5),4.6) if k<.62 else ('albero',rnd(7,4.4),3.) if k<.76 else ('macchia',rnd(3.6,2.2),2.) if k<.92 else ('cipresso',rnd(11.5,7),2.4)
        n+=metti(x,z,t,h,r)
    # intorno alle case, al faro, alla chiesa
    for c in CASE:
        if c[2]>7.5 and abs(c[0])<260 and rnd()<.75:
            for _ in range(int(rng.integers(1,4))):a=rnd(6.28);x,z=c[0]+math.cos(a)*(c[2]+1.4),c[1]+math.sin(a)*(c[2]+1.4);(libero(x,z,.3) and not ban(x,z) and chiesa_ok(x,z)) and metti(x,z,*pick([('cipresso',rnd(10,6),1.6),('oleandro',rnd(2.8,1.8),1.3),('ulivo',rnd(4.6,3.4),2.4),('palma',rnd(8.5,6),2.),('cespo',rnd(2.2,1.4),1.2)]))
    for x,z,h in((19.5,-90,11.5),(20.4,-97,10),(48.6,-87.5,11.),(48.8,-95,9.5),(43.6,-84.4,8.5)):ALB.append([x,(16.4 if z>-93 and 22<x<41 else hh(x,z))-.2,z,h/AL['cipresso'][2],AL['cipresso'][0]])
    for x,h in((-69.5,7.6),(-29.6,8.2),(-15.2,7.2),(12.,8.),(46.,7.4),(66.8,8.4)):z=-56.3;ALB.append([x,QY-.05,z,h/AL['palma'][2],AL['palma'][0]]);box([x,QY+.1,z],[1.5,.24,1.5],'cemento',col('#c3bcae'),f='xXYzZ')
    for x in(-128.,-139,-118.5,-122,-134,-145):z=rnd(-22,-34);metti(x,z,'ombrello',rnd(10.5,8),4.)
    for p in PIANTE:t=p[4];ALB.append([p[0],p[1]-.05,p[2],p[3]/AL[t][2],AL[t][0]])
def falesie():  # scansioni di falesie vere piegate lungo la costa: il ciglio segue il terreno, il piede entra in acqua
    for lato in(-1,1):
        X=np.linspace(83*lato,700*lato,1600);Z=coast(X);s=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))];tx=np.gradient(X,s);tz=np.gradient(Z,s);p=0.;i=0 if lato>0 else 2
        while p<s[-1]-30:
            tag,sc=[('falesia2',1.5),('falesia4',.82),('falesia2',1.25),('falesia1',.8)][i%4];sp=(i//2)%2;i+=1;sc*=rnd(1.12,.92);o=np.load(f'{OBJ}/{tag}.npz');P=o['P'].astype(float);x0,x1=P[:,0].min(),P[:,0].max();z0,z1=P[:,2].min(),P[:,2].max();y0=P[:,1].min();Lp=(x1-x0)*sc;u=(P[:,0]-x0)*sc;u=Lp-u if (lato<0)!=bool(sp) else u
            nb=26;q=np.clip((u/Lp*nb).astype(int),0,nb-1);top=np.array([P[q==j,1].max() if (q==j).any() else np.nan for j in range(nb)]);top=np.where(np.isnan(top),np.nanmean(top),top);top=np.convolve(np.pad(top,1,'edge'),[.25,.5,.25],'valid');tp=np.interp(u/Lp*nb-.5,np.arange(nb),top)
            a=p+u;cx,cz=np.interp(a,s,X),np.interp(a,s,Z);nx=-np.interp(a,s,tz)*lato;nz=np.interp(a,s,tx)*lato;l=np.hypot(nx,nz);nx/=l;nz/=l;e=np.minimum(u,Lp-u)/Lp;din=-2.4+(z1-P[:,2])*(15.5/(z1-z0))+8.5*(1-ss(0,.13,e));ht=np.maximum(H(cx-nx*15,cz-nz*15),2.4);yn=(P[:,1]-y0)/(tp-y0);Y=-1.8+yn*(ht+2.1);W=np.stack([cx-nx*din,Y,cz-nz*din],1)
            I=o['I'].reshape(-1,3);I=I[:,::-1] if sp else I;f=np.cross(W[I[:,1]]-W[I[:,0]],W[I[:,2]]-W[I[:,0]]);_,inv=np.unique(np.round(P,2),axis=0,return_inverse=True);inv=inv.reshape(-1);N=np.zeros((inv.max()+1,3));[np.add.at(N,inv[I[:,j]],f) for j in range(3)];add(W,N[inv]+1e-9,np.clip(o['U'],.003,.997),I,np.array([.52,.49,.45])*rnd(1.08,.92),tag);p+=Lp*.84
def scogli():
    for i in range(330 if not SV else 120):
        x=rnd(420,-420)
        if abs(x)<84:x=x-92 if x<0 else x+92
        if i<80:x=-130+rnd(50,-50)
        elif i<130:x=176+rnd(46,-46)
        z=float(coast(x))+rnd(5.5,-3.5)
        if any(math.hypot(p[0]-x,p[1]-z)<8 for m in MOLE for p in m[:3]):continue
        s=rnd(1,.0)**2.4;ROCCE.append([x,rnd(.9,-1.1)-s*.6,z,lerp(1.,4.2,s)])
    for x,z,s in((-160,22,4.6),(-166,30,3.),(-152,33,3.6),(232,18,5.),(240,26,3.4),(226,29,2.8),(118,-14,3.2),(-101,-2,2.6)):ROCCE.append([x,-.8,z,s])
# ───────── attrezzi e vita in banchina
def attrezzi():
    for x in np.arange(-63,64,18.):lampione(x,QZ-2.7,QY,1.)
    for x,z,c,w in((-7.5,-51.2,'#2f7a63',2.1),(21.5,-51.,'#a86c34',1.7),(43.5,-51.4,'#2f7a63',2.2),(6.5,-51.4,'#3d6f95',1.8),(-50.5,-50.8,'#2f7a63',2.),(-38,-51.3,'#8a3b2c',1.6)):mucchio(x,z,c,w,.95,1.25,rnd(3))
    for x,z,n,r in((-31,-52,4,.2),(-30.2,-52.3,3,.5),(-33,-51.4,5,1.2),(9.6,-50.6,3,.3),(10.4,-51,5,.1),(-12.2,-50.4,4,1.),(40.2,-50.9,4,.2),(-54,-50.6,3,.4),(27,-52.2,5,.9),(26.2,-51.6,2,.2)):cassette(x,z,n,r)
    for x,z,t in((-20.3,-51,'Barrel_01'),(-19.6,-50.4,'Barrel_02'),(17,-50.2,'Barrel_02'),(51.6,-51,'Barrel_01'),(52.3,-50.7,'Barrel_02'),(52.,-50.1,'Barrel_02')):ogg(t,[x,QY,z],ry=rnd(6),come={'Barrel_01':'fusto1','Barrel_02':'fusto2'}[t])
    for x,z in((-6.3,-57.4),(-10.,-57.3),(55,-58.2)):ogg('barile',[x-1.48,QY,z+1.56])
    for x,z,r in((-24,-53.6,0),(1.5,-53.6,0),(37.5,-53.4,0),(-57.5,-54.2,0),(60,-54,0)):ogg('painted_wooden_bench',[x,QY,z],ry=r,s=1.25,come='panchina',c=G*1.2)
    for x,z in((-22.2,-53.7),(39.6,-53.5),(-60,-54.3)):ogg('metal_trash_can',[x,QY,z],s=1.,come='bidone',sel=[0])
    for x,z,t,r in((-34.6,-52.6,'wooden_crate_01',.4),(-35.4,-52.2,'wooden_crate_02',1.3),(-34.7,-52.5,None,0),(30,-52.8,'wooden_crate_02',.6),(-43.2,-51.,'wooden_crate_01',.1),(12.6,-52.,'wooden_crate_02',.2)):
        if t:ogg(t,[x,QY,z],ry=r,s=1.15,come='cassa1' if t.endswith('1') else 'cassa2',c=G*1.4)
    for x,z in((-5.6,-57.9),(0.,-57.9),(28.2,-58.6),(34.8,-58.6),(-64.4,-58.4)):ogg('planter_box_01',[x,QY,z],s=1.25,come='fioriera',c=G*1.3);[PIANTE.append([x+q,QY+.45,z,rnd(1.,.7),pick(['oleandro','cespo'])]) for q in(-.35,.0,.35)]
    ogg('hand_truck',[-28.6,QY,-53.],ry=2.2,come='carrello',c=G*1.6);pass
    for x in(-54.,18.,49.):  # colonnina col salvagente
        rod([x,QY,-48.4],[x,QY+1.75,-48.4],.05,c=col('#c9c4b6'),n=7);box([x,QY+1.35,-48.36],[.95,1.05,.05],'assi',col('#e8e4d8'));ogg('lifebuoy',[x,QY+1.38,-48.27],s=.95,come='salvagente',c=G*1.25)
    x,z=63.4,-50.2 # gru da banchina
    tubo([[x,QY,z],[x,QY+.3,z],[x,QY+.31,z],[x,QY+4.8,z]],[.7,.7,.36,.30],'intonaco',col('#d1a41e'),14);J=[x-1.5,QY+7.4,z+5.6];rod([x,QY+4.4,z],J,.17,'intonaco',col('#d1a41e'),8);rod([x,QY+2.6,z],[x-.75,QY+5.9,z+2.8],.09,n=6);rod(J,[J[0],QY+3.5,J[2]],.018);box([J[0],QY+3.3,J[2]],[.3,.4,.3],'intonaco',col('#b3261d'));box([x+.55,QY+1.2,z],[.6,1.1,.7],'intonaco',col('#7d8789'))
    # colonnine gasolio, cabina del ghiaccio, furgoncino a tre ruote
    for q in(0,1.1):box([56.4+q,QY+.85,-53.2],[.6,1.7,.5],'intonaco',col('#d9dcd8' if q else '#c23327'));box([56.4+q,QY+1.35,-52.93],[.42,.34,.03],VETRO,col('#222222'),f='Z')
    ape(-46.4,-54.6,.5,'#7fa7a0');ape(36.4,-55.6,-2.4,'#d8d2bf')
    # filo di lampadine davanti alla trattoria
    for a,b,h in(((-26,-53.),(-9,-53.),3.7),((-9,-53.),(5.6,-53.4),3.7)):
        n=22;P=[[lerp(a[0],b[0],t),QY+h-.75*math.sin(math.pi*t),lerp(a[1],b[1],t)] for t in np.linspace(0,1,n+1)];tubo(P,.012,'ruggine',col('#15181a'),3)
        for p in P[1:-1:1]:sfera([p[0],p[1]-.08,p[2]],.045,LAMPA,col([1,.74,.42]),6,4)
        for t in(.25,.75):LAMPS.append([lerp(a[0],b[0],t),QY+h-.7,a[1],.35])
    for x in(-26,-9,5.6):rod([x,QY,-53. if x<0 else -53.4],[x,QY+3.8,-53. if x<0 else -53.4],.045,'assi',col('#8a7a66'),6)
    for x,z in((-60,-48.6),(2,-48.4),(33,-48.5)):  # cime arrotolate
        for k in range(3):tubo([[x+math.cos(t)*(.42-.05*k),QY+.05+.07*k,z+math.sin(t)*(.42-.05*k)] for t in np.linspace(0,6.283,15)],.038,'assi',col('#c8b083'),5)
    for x,z,ry,v in((-49.2,-53.8,1.35,0),(14.6,-54.,1.9,1)):barca('gozzo',v,(x,QY+.62,z),ry,.10)
def ape(x,z,ry,c):
    c=col(c)
    with fr(x,QY,z,ry=ry):
        box([0,.62,-.55],[1.25,.10,1.6],'intonaco',c*.8)
        for s in(-1,1):box([s*.61,.84,-.55],[.05,.36,1.6],'intonaco',c)
        box([0,.84,-1.34],[1.25,.36,.05],'intonaco',c);box([0,.72,.62],[1.12,.72,.86],'intonaco',c);box([0,1.36,.52],[1.04,.58,.70],VETRO,col('#101416'),f='xXzZ',uv=(0,0,1,1));box([0,1.68,.50],[1.10,.09,.80],'intonaco',c*1.05);box([0,.70,1.12],[.46,.5,.26],'intonaco',c);sfera([0,.92,1.24],.09,'intonaco',col('#f3eed8'),8,6)
        for s,Z in((-1,-.7),(1,-.7),(0,1.05)):tubo([[s*.52-.07,.22,Z],[s*.52+.07,.22,Z]],.22,'ruggine',col('#191a1b'),12,cap=True)
        for i in range(2):cassa(-.24+i*.48,.68,-.6,math.pi/2)
# ───────── barche
def scafo(L,B,k,cA,cB,cI,poppa=0.,m='assi',ny=8,nx=22,sh=(.62,.30)):  # doppia prua (gozzo) o poppa piatta; ritorna funzione del bordo
    t=np.linspace(-1,1,nx+1);W=B/2*np.clip(1-np.abs(t)**2.5,0,1)**.60
    if poppa:W=np.where(t<0,np.maximum(W,B/2*(1-(1-poppa)*np.abs(t)**2.6)),W)
    top=sh[0]+sh[1]*np.where(t>0,t**2,.55*t**2);keel=-.30*k+(.24*k)*np.abs(t)**5;v=np.linspace(0,1,ny+1)
    def pan(q,dy,flip,c,u0=0.):
        P=[]
        for vv in v:a=vv*math.pi/2;x=np.sin(a)**.72*W*q;y=keel+dy+(top-keel-dy)*(1-np.cos(a))**.92;P.append(np.stack([x,y,t*L/2*(q if q<1 else 1)],1))
        P=np.array(P)
        for s in(-1,1):
            Q=P*[s,1,1];p=Q.reshape(-1,3);F=griglia(nx,ny);n=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]);N=np.zeros_like(p);[np.add.at(N,F[:,i],n) for i in range(3)];w=(s>0)==(not flip);g=N[(ny-2)*(nx+1)+nx//2][0]*s*(1 if not flip else -1)>0;U=np.stack([np.repeat(np.linspace(0,1.6,ny+1),nx+1),np.tile(t*L/2/1.6,ny+1)],1);add(p,N if g else -N,U,F if g else F[:,::-1],c(p) if callable(c) else c,m,u0)
        return P
    O=pan(1,0,False,lambda p:np.where((p[:,1:2]>np.interp(p[:,2],t*L/2,top)[:,None]-.13*k),cB,np.where(p[:,1:2]<.03,col('#8a2f24'),cA)));pan(.93,.10*k,True,cI)
    for s in(-1,1):tubo(np.stack([s*(W+.01),top+.015,t*L/2],1),.036*k,'assi',cB,6)
    return t*L/2,W,top
BARCHE={}
def barca(tipo,v,p,ry,rz=0.):
    with fr(*p,ry=ry,rz=rz):{'gozzo':gozzo,'vela':vela,'lampara':lampara}[tipo](v)
def gozzo(v):
    A=[('#ece8da','#2f6d99','#9a6b3c'),('#efeadc','#b8452f','#a87845'),('#3f8a7d','#efe6cc','#8a6238'),('#e8dcb4','#2f6a50','#9a6b3c'),('#5b9cc4','#f2efe4','#a87845')][v];z,W,top=scafo(5.4,1.95,1.,col(A[0]),col(A[1]),col(A[2])*.75)
    for q in(-1.45,-.1,1.25):w=np.interp(q,z,W)*1.84;box([0,.36,q],[w,.05,.26],'assi',col('#b98a55'))
    box([0,.02,0],[.9,.05,3.6],'assi',col('#8d6a44'));box([0,.30,-.75],[.62,.5,.8],'assi',col('#d8cfb8'));tubo([[0,.5,2.55],[0,1.05,2.72]],[.05,.04],'assi',col(A[1]),6);tubo([[0,.5,-2.55],[0,.98,-2.7]],[.05,.04],'assi',col(A[1]),6)
    for s in(-1,1):rod([s*.45,.45,-1.9],[s*.62,.55,1.6],.022,'assi',col('#d3b07a'),6);box([s*.63,.56,1.85],[.12,.02,.6],'assi',col('#d3b07a'));rod([s*.93,.72,-.3],[s*.93,.86,-.3],.02)
    if v in(1,3):
        for i in range(7): # telo
            a,b=-1.9+i*.55,-1.9+(i+1)*.55
            if b<2.2:
                wa,wb=np.interp(a,z,W),np.interp(b,z,W);ya,yb=np.interp(a,z,top)+.04,np.interp(b,z,top)+.04;P=[];n=6
                for q,wq,yq in((a,wa,ya),(b,wb,yb)):P+=[[lerp(-wq,wq,j/n),yq+.17*math.sin(math.pi*j/n)+.02*math.sin(q*7),q] for j in range(n+1)]
                add(P,[0,1,0],[[j/n,q] for q in(0,.3) for j in range(n+1)],griglia(n,1)[:,::-1],col('#5b7f95' if v==1 else '#7f8a6a'),'tessuto')
    else:mucchio(0,1.75,'#2f7a63',.42,.32,.42,0,.32);sfera([.35,.45,-1.8],.17,'intonaco',col('#d4582a'),10,7)
def vela(v):
    c=[('#f1f0ea','#23405e','#2f5f8a'),('#f3efe4','#7a2a22','#8a3a30')][v];z,W,top=scafo(8.8,2.9,1.5,col(c[0]),col(c[1]),col('#d9d4c6'),.72,'intonaco',sh=(.95,.32))
    n=16;Z=np.linspace(-3.4,4.2,n+1);P=[];[P.extend([[-np.interp(q,z,W)*.97,np.interp(q,z,top)-.02,q],[np.interp(q,z,W)*.97,np.interp(q,z,top)-.02,q]]) for q in Z];add(P,[0,1,0],[[p[0]/1.6,p[2]/1.6] for p in P],[f for i in range(n) for f in([2*i,2*i+2,2*i+1],[2*i+1,2*i+2,2*i+3])],col('#c39a6a'),'assi')
    box([0,1.35,.6],[1.7,.62,3.4],'intonaco',col('#f1f0ea'));[box([s*.856,1.42,.6+q],[.02,.24,.8],VETRO,col('#222222'),f='X' if s>0 else 'x') for s in(-1,1) for q in(-1.05,0,1.05)];box([0,1.15,-2.2],[1.5,.5,1.9],'assi',col('#8d6a44'),f='xXzZ');box([0,1.5,-1.2],[1.6,.5,.12],'intonaco',col('#f1f0ea'))
    al=col('#c9cdce');tubo([[0,1.2,1.1],[0,12.4,1.1]],[.075,.05],'intonaco',al,8);rod([0,2.3,1.05],[0,2.2,-3.],.055,'intonaco',al,7);tubo([[0,2.5,.95],[0,2.55,-.6],[0,2.4,-2.9]],[.17,.15,.07],'tessuto',col(c[2]),8);[rod([0,12.2,1.1],[s*1.38,1.2,.8],.008,c=al,n=3) for s in(-1,1)];rod([0,12.2,1.1],[0,1.3,4.35],.010,c=al,n=3);rod([0,12.2,1.1],[0,1.2,-4.2],.008,c=al,n=3);rod([-.75,7.2,1.1],[.75,7.2,1.1],.02,c=al)
    tubo([[0,1.9,4.05],[0,6.8,2.9],[0,11.4,1.4]],[.07,.10,.04],'tessuto',col('#efece2'),6)
    for s in(-1,1):tubo([[s*1.2,1.75,q] for q in np.linspace(-4,-1.5,6)],.014,c=al,m='intonaco',n=4);[rod([s*1.2,1.2,q],[s*1.2,1.75,q],.014,c=al,n=4) for q in(-4,-2.7,-1.5)];tubo([[s*1.5,.85,q] for q in(-1.2,-.7)],.13,'intonaco',col('#2f3b52'),8)
def lampara(v):
    c=[('#2f6f8f','#f0eee2','#b8452f'),('#efeadb','#2f7a63','#d1a41e')][v];z,W,top=scafo(9.4,3.2,1.7,col(c[0]),col(c[1]),col('#b9b4a2'),.80,'assi',sh=(1.05,.62))
    n=16;Z=np.linspace(-4.3,4.3,n+1);P=[];[P.extend([[-np.interp(q,z,W)*.95,.72,q],[np.interp(q,z,W)*.95,.72,q]]) for q in Z];add(P,[0,1,0],[[p[0]/1.6,p[2]/1.6] for p in P],[f for i in range(n) for f in([2*i,2*i+2,2*i+1],[2*i+1,2*i+2,2*i+3])],col('#8b7d68'),'assi')
    b=col('#f0eee6');w=1.72
    for ax,(a,d) in enumerate(((w,1.1),(2.2,w/2),(w,1.1),(2.2,w/2))):
        with fr(0,.7,.9,ry=ax*math.pi/2):
            with fr(0,0,d):fo=[(-a/2+.14,-.06,1.15,1.78),(.06,a/2-.14,1.15,1.78)];muro(a,2.15,fo,'intonaco',b);[vetro(*f,-.03,0,'#222222') for f in fo]
    box([0,2.92,.95],[2.05,.09,2.65],'intonaco',col(c[2]));tubo([[0,2.9,.4],[0,5.6,.4]],[.07,.045],'intonaco',b,7);rod([-.6,4.6,.4],[.6,4.6,.4],.025);[rod([0,5.4,.4],[s*1.3,1.5,-1.],.008,n=3) for s in(-1,1)];rod([0,5.4,.4],[0,1.7,4.4],.008,n=3)
    for s in(-1,1):rod([s*1.25,1.1,-3.7],[s*1.25,2.7,-3.7],.035,'intonaco',b,6)
    rod([-1.25,2.7,-3.7],[1.25,2.7,-3.7],.035,'intonaco',b,6)
    for q in(-.95,-.32,.32,.95):tubo([[q,2.66,-3.7],[q,2.5,-3.7],[q,2.42,-3.7]],[.05,.15,.17],'ruggine',col('#c9c4b4'),8);sfera([q,2.42,-3.7],.09,LAMPA,col([1.,.95,.8]),8,5)
    mucchio(0,-2.5,'#2f7a63' if v else '#a86c34',.95,.6,.85,0,.74);cassette(.75,-.9,3,.1,y=.74);[tubo([[s*1.62,.75,q-.25],[s*1.62,.75,q+.25]],.14,'intonaco',col('#d97a34'),8) for s in(-1,1) for q in(-1.8,.6)];rod([0,1.75,4.35],[0,2.35,4.35],.03)
# ───────── moduli di dettaglio: girano in questo stesso ambito e ridefiniscono o aggiungono pezzi (case, rocche e faro, vita in banchina)
# mondo=nord, mondo=tropici: al posto dei moduli liguri gira mondo_<nome>.py, che ridefinisce H(), tutto() e quello che gli serve (puo' eseguire da se' case_kit.py o porto_vita.py)
if MONDO!='liguria':
    _M=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mondi_dati.json')))[MONDO];MOLE[:]=_M['moli'];TRENO=[]
    def coast(x):  # la stessa costa di mondi.js e dello shader del mare
        c=_M['coast'];x=np.asarray(x,float);a=np.abs(x);r=sum(k*np.sin(x*f+p) for k,f,p in c['sin']);return c['b']+ss(*c['s'],a)*r+sum(k*np.exp(-((x-o)/w)**2) for k,o,w in c['g'])+c['t'][0]*ss(c['t'][1],c['t'][2],a)
for _n in(('porto_case.py','porto_rocche.py','porto_vita.py') if MONDO=='liguria' else (f'mondo_{MONDO}.py',)):
    _f=os.path.join(os.path.dirname(os.path.abspath(__file__)),_n)
    if os.path.exists(_f):exec(compile(open(_f).read(),_f,'exec'),globals())
# ───────── insieme
def tutto():
    global GR
    banchina();fronte_mare();scalinata();chiesa();faro();molo(0);molo(1);castello();viadotto();collina();strada(-78,-113,20.);strada(80,150,22.);strada(206,560,21.,passo=6.)
    for q in LAMPE:lanterna(q[0],q[1],q[2],q[3])
    attrezzi();villaggio(-620,-430,34);villaggio(470,690,40);villaggio(-900,-820,14,6,50);CASE.append((-131,-6,13));CASE.append((-143,-8,9))
    terreno();falesie();scogli();verde()
    for n,t,v in(('gozzo0','gozzo',0),('gozzo1','gozzo',1),('gozzo2','gozzo',2),('gozzo3','gozzo',3),('gozzo4','gozzo',4),('vela0','vela',0),('vela1','vela',1),('lampara0','lampara',0),('lampara1','lampara',1)):GR=n;barca(t,v,(0,0,0),0)
    for j in(1,2,3,5):
        for q in'vl':GR=f'masso{j}{q}';o=np.load(f'{OBJ}/masso{j}{q}.npz');r=1/float(np.abs(o['P'][:,[0,2]]).max());ogg(f'masso{j}{q}',(np.array([-(o['P'][:,0].max()+o['P'][:,0].min())/2,-(o['P'][:,1].max()+o['P'][:,1].min())/2,-(o['P'][:,2].max()+o['P'][:,2].min())/2])*r).tolist(),s=r,come=f'masso{j}')
    GR='porto'
    for f in('dopo_case','dopo_rocche','dopo_vita'):
        if f in globals():globals()[f]();GR='porto'
np.seterr(all='ignore');(tutto_mondo if MONDO!='liguria' else tutto)();N_={k:(g['n'],sum(len(i) for i in g['I'])) for k,g in GRP.items()};print('vertici, triangoli',N_,'lampade',len(LAMPS),'rocce',len(ROCCE),'alberi',len(ALB),round(time.time()-t0,1),'s',flush=True)
# ───────── luce: cielo visibile e lampioni, vertice per vertice
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
L=np.array(LAMPS);NR=int(os.environ.get('NR',14 if SV else 40));a=(np.arange(NR)*2.399963)%(2*np.pi);r=np.sqrt((np.arange(NR)+.5)/NR);HD=np.stack([np.cos(a)*r,np.sin(a)*r,np.sqrt(1-r*r)],1);T=np.array([q[:3]+[AL_h] for q,AL_h in((q,q[3]) for q in ALB)]);TT=np.array([q[4] for q in ALB]);WH=np.array([[v[1],v[2]] for v in sorted(AL.values())])
D_={}
for g,q in GRP.items():D_[g]={k:np.concatenate(q[k]) for k in('P','N','U','C','K','X','I')}
def bvh(l):
    P=[];I=[];b=0
    for g in l:d=D_[g];s=d['K'][d['I'][:,0]]!=LAMPA;P.append(d['P']);I.append(d['I'][s]+b);b+=len(d['P'])
    return BVHTree.FromPolygons(np.concatenate(P).tolist(),np.concatenate(I).tolist())
def luce(P,N,K,tree,lampi=True,far0=15.):
    n=len(P);A=np.ones((n,2));A[:,1]=0;LI=[[] for _ in range(0)];near=None
    if lampi:
        near=[None]*n
        for s in range(0,n,40000):
            d=P[s:s+40000,None]-L[None,:,:3];d2=(d*d).sum(-1);nl=-(d*N[s:s+40000,None]).sum(-1)/np.sqrt(d2+1e-9);w=L[None,:,3]*np.maximum(nl,0)*11/(d2+3);w[d2>800]=0;ii,jj=np.nonzero(w>.004)
            for i,j,v in zip((ii+s).tolist(),jj.tolist(),w[ii,jj].tolist()):
                if near[i] is None:near[i]=[]
                near[i].append((j,v))
    def work(ids):
        out=np.zeros((len(ids),2),'f4');rg=np.random.default_rng(int(ids[0])+1);W=rg.random(len(ids))*6.283
        for q,i in enumerate(ids):
            k=K[i]
            if k==LAMPA or k==LONTANO:out[q]=(1,0);continue
            n=N[i];p=P[i]+n*.03;up=np.array([0,0,1.]) if abs(n[1])>.9 else np.array([0,1.,0]);t=np.cross(up,n);t/=np.linalg.norm(t)+1e-9;b=np.cross(n,t);cs,sn=math.cos(W[q]),math.sin(W[q]);t,b=t*cs+b*sn,b*cs-t*sn;D=HD[:,:1]*t+HD[:,1:2]*b+HD[:,2:]*n;o=Vector(p);far=9. if k==TERRA else far0;s=0.
            for d in D.tolist():
                if d[1]<-.05:
                    h=tree.ray_cast(o,d,3.)[3];s+=.46 if h is None else .10+.36*h/3;continue
                h=tree.ray_cast(o,d,far)[3];s+=1. if h is None else .08+.55*(h/far)**1.25
            out[q,0]=s/NR
            if lampi and near[i]:
                g=0.
                for j,v in near[i]:
                    dv=L[j,:3]-p;d=float(np.sqrt(dv@dv));h=tree.ray_cast(o,dv/d,d-.5)[3] if d>.7 else None
                    if h is None:g+=v
                out[q,1]=g
        return out
    NP=os.cpu_count();sl=np.array_split(np.random.default_rng(3).permutation(n),NP);fs=[]
    for j,ids in enumerate(sl):
        pid=os.fork()
        if pid==0:np.save(f'{OUT}.l{j}.npy',work(ids));os._exit(0)
        fs.append(pid)
    for x in fs:os.waitpid(x,0)
    for j,ids in enumerate(sl):A[ids]=np.load(f'{OUT}.l{j}.npy');os.remove(f'{OUT}.l{j}.npy')
    return A
t1=time.time();mt=bvh(['porto','minuto','colline'])
for g in('porto','minuto','colline','lontano'):
    d=D_[g];d['A']=luce(d['P'],d['N'],d['K'],mt)
    if g=='colline': # ombra sotto gli alberi e quantita' di verde attorno
        R=WH[TT,0]*T[:,3]*.5;P=d['P'];o=np.zeros(len(P));dn=np.zeros(len(P))
        for s in range(0,len(P),1500):q=P[s:s+1500];dd=np.hypot(q[:,None,0]-T[None,:,0],q[:,None,2]-T[None,:,2]);o[s:s+1500]=(np.clip(1.25-dd/(R[None]+.6),0,1)).sum(1);dn[s:s+1500]=np.exp(-(dd/9)**2).sum(1)
        d['A'][:,0]*=1-.62*np.clip(o,0,1);d['X']=np.clip(dn/5,0,1)
for g in D_:
    if g not in('porto','minuto','colline','lontano'):d=D_[g];d['A']=luce(d['P'],d['N'],d['K'],bvh([g]),False,4.)
print('luce',round(time.time()-t1,1),'s  cielo medio',D_['porto']['A'][:,0].mean().round(3),'lampioni max',D_['porto']['A'][:,1].max().round(2),flush=True)
def planes(a):
    a=a.astype('i4');d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i4'));z=((d<<1)^(d>>31)).astype('u4');nb=max(1,(int(z.max()).bit_length()+7)//8);return nb,b''.join(((z>>(8*i))&255).astype('u1').T.tobytes() for i in range(nb))
def pack(a):
    if a.ndim==1:a=a.reshape(-1,1)
    b,s=planes(a);c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
lu=lambda q:np.round(np.clip(np.sqrt(q/4.),0,1)*255)
rec=[]
for g,d in D_.items():
    # ordina i vertici come li usano i triangoli, a gruppi vicini fra loro
    I=d['I'];gr=None
    if g in('porto','minuto','colline'):  # pezzi vicini insieme: la scheda grafica salta quelli fuori dallo sguardo
        ce=d['P'][I].mean(1);par=[np.arange(len(I))];LIM=dict(porto=7000,minuto=6000,colline=4500)[g]
        while max(map(len,par))>LIM:
            j=int(np.argmax([len(q) for q in par]));q=par.pop(j);e=ce[q];ax=int(np.argmax((e.max(0)-e.min(0))*[1,.0,1]));o=q[np.argsort(e[:,ax],kind='stable')];par[j:j]=[np.sort(o[:len(o)//2]),np.sort(o[len(o)//2:])]
        gr=[];b=0
        for q in par:v=d['P'][I[q].reshape(-1)];c=(v.max(0)+v.min(0))/2;gr.append([b*3,len(q)*3,*c.round(1).tolist(),round(float(np.linalg.norm(v-c,axis=1).max()),1)]);b+=len(q)
        I=I[np.concatenate(par)]
    J=I.reshape(-1);u,first=np.unique(J,return_index=True);o=J[np.sort(first)];inv=np.zeros(len(d['P']),'u4');inv[o]=np.arange(len(o));J=inv[J];p=d['P'][o];lo,hi=p.min(0),p.max(0);hi=np.maximum(hi,lo+1e-3);U=d['U'][o]
    K=d['K'][o];gl=K==VETRO
    rec.append(dict(m=g,**({'gr':gr} if gr else {}),lo=lo.round(4).tolist(),hi=hi.round(4).tolist(),p=pack(np.round((p-lo)/(hi-lo)*65535)),q=pack(np.round(d['N'][o]*127)),u=pack(np.round(U*1024)),c=pack(np.round(np.sqrt(np.clip(d['C'][o]/1.4,0,1))*255)),a=pack(np.stack([np.round(np.clip(d['A'][o,0],0,1)*255),K,lu(d['A'][o,1]),np.round(np.clip(d['X'][o],0,1)*255)],1)),i=pack(J.astype('i8'))));print(g,len(o),'vertici',len(J)//3,'triangoli',{k:len(rec[-1][k]['d'])//1024 for k in 'pqucai'},'KB')
def luci_su(P):
    d=((P[:,None]-L[None,:,:3])**2).sum(-1);return (L[None,:,3]*6./(d+4)*(d<900)).sum(1)
R_=np.array(ROCCE);gr=np.concatenate([luci_su(R_[s:s+500,:3]) for s in range(0,len(R_),500)]);ta=T.copy();ta[:,1]+=WH[TT,1]*T[:,3]*.6;gt=np.concatenate([luci_su(ta[s:s+500,:3]) for s in range(0,len(ta),500)])
o=np.random.default_rng(1).permutation(len(T));piccoli=T[:,3]*WH[TT,1]<1.3;o=np.r_[o[piccoli[o]],o[~piccoli[o]]] if False else o
meta=dict(lamps=[[round(float(v),2) for v in q] for q in LAMPS],lh=[round(v,2) for v in LH],mole=MOLE,treno=[round(v,2) for v in TRENO],alberi=[[k,v[1],v[2]] for k,v in sorted(AL.items(),key=lambda q:q[1][0])],strati=dict(n=J_['n'],co=J_['co'],nomi=S,ogg=OG),rocce=pack(np.round(np.c_[R_[:,:4]*50,lu(gr)])),verde=pack(np.round(np.c_[T[o,:3]*20,T[o,3]*200,TT[o],lu(gt)[o]])))
if 'meta_mondo' in globals():meta_mondo(meta)   # gli altri mondi aggiungono qui quello che serve solo a loro
s='[\n'+json.dumps(meta,separators=(',',':'))+',\n'+',\n'.join(json.dumps(r,separators=(',',':')) for r in rec)+'\n]';open(OUT,'w').write(s);print(os.path.basename(OUT),len(s)//1024,'KB',round(time.time()-t0,1),'s')
