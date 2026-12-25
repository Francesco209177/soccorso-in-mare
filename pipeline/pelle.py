"""Pelle: dipinge colore, rughe, pori, unghie, vene, sopracciglia sulle mappe di pelle_base.py e scrive i due atlanti (mano | volto uomo | volto donna).
uso: python pelle.py cartella_cotto giunti.json uscita_colore.webp uscita_rilievo.webp [q_colore q_rilievo]
colore: radice di (moltiplicatore/2). rilievo, grigio, 4 fasce una sotto l'altra: pendenza lungo u, lungo v, ruvidita', peli (volto) o ascissa lungo il dito (mano)"""
import numpy as np,json,sys
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as gf,label,binary_fill_holes,binary_dilation,distance_transform_edt,zoom,map_coordinates
from scipy.spatial import cKDTree
DIR,GJ,OC,OR=sys.argv[1:5];QC=int(sys.argv[5]) if len(sys.argv)>5 else 82;QR=int(sys.argv[6]) if len(sys.argv)>6 else 84;N=1024;PEN=1.4
JJ=[{k:np.array(v) for k,v in j.items()} for j in json.load(open(GJ))];rg=np.random.default_rng(7)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));g1=lambda x,s:np.exp(-(x/s)**2)
def rumore3(P,f,seme):  # rumore dolce nello spazio dell'oggetto: niente cuciture fra le isole
    r=np.random.default_rng(seme);G=r.normal(size=(48,48,48));c=((P*f)%1.)*48;return map_coordinates(G,np.moveaxis(c,-1,0),order=1,mode='grid-wrap')
def pori(seme,s1,s2):r=np.random.default_rng(seme).normal(size=(N,N));a=gf(r,s1,mode='wrap')-gf(r,s2,mode='wrap');return a/a.std()
def cellule(P,M,d,seme):  # celle di Voronoi larghe d metri: distanza dal bordo in frazione di cella
    r=np.random.default_rng(seme);k=M>.02;p=P[k];n=min(int(.5*k.sum()*(.00041/d)**2*1.6)+50,k.sum());q=p[r.choice(len(p),n,replace=False)];D,_=cKDTree(q).query(p,2);e=np.zeros((N,N));e[k]=np.clip((D[:,1]-D[:,0])/d,0,1);return e
class Tela:
    def __init__(s,nome):
        D=np.load(f'{DIR}/{nome}.npz');s.P,s.n3,s.n1,s.Gu,s.Gv,s.M,s.K=[D[k].astype(float) for k in('P','n3','n1','Gu','Gv','M','K')];s.C=np.ones((N,N,3));s.h=np.zeros((N,N));s.R=np.full((N,N),.52);s.E=np.zeros((N,N));s.k=s.M>.02;s.Kl=np.clip(gf(s.K*s.k,1.),-1500,1500)
    def tinta(s,w,c):s.C*=1-w[...,None]*(1-np.array(c))
    def fine(s):
        du=np.gradient(s.h,axis=1)*N;dv=-np.gradient(s.h,axis=0)*N;n=s.n3-du[...,None]*s.Gu-dv[...,None]*s.Gv;mx=np.sqrt(np.maximum((s.Gu**2).sum(-1),(s.Gv**2).sum(-1)))+1e-9;T,B=s.Gu/mx[...,None],s.Gv/mx[...,None]
        c=np.maximum((n*s.n1).sum(-1),.12);t=n-c[...,None]*s.n1;tt,tb,bb=(T*T).sum(-1),(T*B).sum(-1),(B*B).sum(-1);x,y=(t*T).sum(-1),(t*B).sum(-1);d=np.maximum(tt*bb-tb*tb,1e-3);a,b=(x*bb-y*tb)/d/c,(y*tt-x*tb)/d/c
        # fuori dalle isole: il valore del bordo, cosi' le mip non sbavano
        k=s.M>.92;i=distance_transform_edt(~k,return_distances=False,return_indices=True);q=lambda A:A[i[0],i[1]]
        z=distance_transform_edt(~k)>26;C,a,b,R,E=[q(A).copy() for A in(s.C,a,b,s.R,s.E)];C[z]=1;a[z]=b[z]=0;R[z]=.52;E[z]=0
        C[-12:,:12]=1;a[-12:,:12]=b[-12:,:12]=0;R[-12:,:12]=.52;E[-12:,:12]=0  # angolo neutro
        return C,np.clip(.5+a/PEN/2,0,1),np.clip(.5+b/PEN/2,0,1),R,E
def linee(tr,sfuma=0,ss_=2):  # tratti [(punti uv in texel, larghezza, valore)] su una tela grande il doppio
    im=Image.new('L',(N*ss_,N*ss_));d=ImageDraw.Draw(im)
    for p,w,v in tr:d.line([(x*ss_,y*ss_) for x,y in p],fill=int(v*255),width=max(1,round(w*ss_)),joint='curve')
    a=np.asarray(im.resize((N,N),Image.BOX)).astype(float)/255;return gf(a,sfuma) if sfuma else a
def mano():
    s=Tela('mano');J=JJ[0];P,K=s.P,s.Kl;lab,n=label(s.M>.3);cen=[(lab==i).nonzero() for i in range(1,n+1)];L={}
    for i,c in enumerate(cen,1):
        if len(c[0])<3000:continue
        y,x=c[0].mean()/N,c[1].mean()/N;L['dorso' if y<.5 and x<.5 else 'palmo' if x>.5 or y<.72 and x>.45 else 'polso']=lab==i
    do,pa,po=L['dorso'],L['palmo'],L['polso']
    # ascissa lungo ogni dito
    best=np.full((N,N),1e9);dito=np.zeros((N,N),int);asc=np.zeros((N,N));lun={};lato=np.zeros((N,N))
    for q,d in enumerate(('ind','med','anu','mig','pol')):
        A,B,T=J[d+'1'],J[d+'2'],J[d+'3']
        D=B+(T-B)*(.52 if d!='pol' else .5) if d!='pol' else None;pt=[A,B,D,T] if D is not None else [A,B,T];l0=0.
        for a,b in zip(pt[:-1],pt[1:]):
            v=b-a;l=np.linalg.norm(v);t=np.clip(((P-a)@v)/l/l,-.5 if a is A else 0,1.2 if b is T else 1);r=np.linalg.norm(P-a-t[...,None]*v,axis=-1);u=r<best;best[u]=r[u];dito[u]=q;asc[u]=(l0+t*l)[u];l0+=l
        lun[q]=(l0,np.linalg.norm(B-A),np.linalg.norm((D if D is not None else T)-A) if D is not None else None)
    ltot=np.array([lun[q][0] for q in range(5)])[dito];lp=np.array([lun[q][1] for q in range(5)])[dito];ld=np.array([lun[q][1]+(lun[q][0]-lun[q][1])*.52 if q<4 else 9 for q in range(5)])[dito];f=asc/ltot;fuori=best>.017
    # unghie: la zona chiusa dal solco scolpito
    solco=(s.K<-230)&do&(asc>ltot-.024)&(~fuori);gr=binary_dilation(solco,iterations=3);pieno=binary_fill_holes(gr);un=np.zeros((N,N),bool);lb,m=label(pieno&~gr)
    for i in range(1,m+1):
        k=lb==i
        if 60<k.sum()<2500:un|=k
    un=binary_dilation(un,iterations=3);print('unghie texel',un.sum(),[int((un&(dito==q)).sum()) for q in range(5)]);U=gf(un.astype(float),.8)
    # colore
    r1,r2,r3=rumore3(P,2.1,1),rumore3(P,5.3,2),rumore3(P,11.,3);s.C*=(1+.045*r1+.03*r2)[...,None];s.tinta(np.clip(.5*r1+.4*r2,0,1)*.30,(1.02,.84,.80))
    s.tinta((do|po)*1.,(.95,.89,.84));s.tinta(pa*1.,(1.10,.93,.89))
    no=sum(g1(asc-l,w) for l,w in((0*lp,.0075),(lp,.0065),(ld,.0045)))*(~fuori)*do;s.tinta(np.clip(no,0,1)*.75,(1.03,.80,.75));s.tinta(ss(.80,1.,f)*~fuori*.75,(1.07,.80,.75))
    s.tinta(pa*ss(.0,.0009,-K/1e6*1.)*0,(1,1,1));s.tinta(np.clip(-K/520,0,1)*(~un)*.85*(do|pa),(.70,.52,.46));s.tinta(np.clip(K/700,0,1)*.35*(do|pa),(1.10,1.05,1.0))
    s.tinta(pa*g1(asc+.006,.012)*(~fuori)*.35,(1.05,.86,.80))
    # vene sul dorso: linee nello spazio uv, azzurre e appena in rilievo
    def curva(p,n=24):
        p=np.array(p,float);t=np.linspace(0,1,n);k=np.linspace(0,1,len(p));from numpy import interp;x=np.interp(t,k,p[:,0]);y=np.interp(t,k,p[:,1]);x=gf(x,2,mode='nearest');y=gf(y,2,mode='nearest');return [(a*N,b*N) for a,b in zip(x,y)]
    VE=[[(.300,.300),(.325,.350),(.330,.420),(.350,.500),(.345,.560)],[(.385,.300),(.372,.360),(.385,.430),(.352,.500)],[(.440,.320),(.425,.390),(.405,.450),(.400,.520)],[(.325,.350),(.372,.362)],[(.240,.400),(.290,.440),(.330,.470),(.350,.500)],[(.425,.390),(.470,.440),(.475,.500)]];VE=[[(x*.98+.0,y) for x,y in v] for v in VE]
    ve=linee([(curva(v),5.5,1.) for v in VE],2.6)*do;ve=ve/max(ve.max(),1e-6);s.h+=ve*.00042;s.tinta(ve*.55,(.84,.93,.98))
    vp=linee([(curva(v),5,1.) for v in[[(.10,.72),(.13,.80),(.12,.92)],[(.30,.72),(.28,.80),(.32,.91)],[(.40,.72),(.42,.80),(.40,.90)]]],3)*po;s.tinta(vp/max(vp.max(),1e-6)*.4,(.84,.93,.98))
    # solchi fini: celle romboidali sul dorso, creste sul palmo, pieghe alle nocche
    c1=cellule(P,s.M,.0017,4);c2=cellule(P,s.M,.0010,5);s.h+=-(1-ss(0,.30,c1))*.000050*(do|po)*(1-U)-(1-ss(0,.35,c2))*.000018*(1-U);s.h+=pori(8,.8,2.5)*.0000045
    w=asc+.0010*rumore3(P,9,6)
    for l0,a,wd in((lp,1.,.0085),(ld,.7,.0052)):e=w-l0;s.h+=-(np.abs(np.sin(e*2*np.pi/.0050+.8*rumore3(P,6,9)))**4)*.00022*a*g1(e,wd)*do*(~fuori);s.tinta((np.abs(np.sin(e*2*np.pi/.0050+.8*rumore3(P,6,9)))**4)*g1(e,wd)*do*(~fuori)*.35*a,(.76,.60,.54))
    s.h+=pa*np.sin(np.linalg.norm(P-np.where(fuori[...,None],J['med1'],0)[...,:]-(~fuori)[...,None]*np.array([J[d+'3'] for d in('ind','med','anu','mig','pol')])[dito],axis=-1)*2*np.pi/.00095)*.000010
    # macchie, graffi, calli
    kd=np.argwhere(do&(asc<ltot*.5));mc=np.zeros((N,N))
    for y,x in kd[rg.choice(len(kd),26,replace=False)]:r=rg.uniform(1.3,4.2);yy,xx=np.ogrid[-12:13,-12:13];a,b=max(0,y-12),max(0,x-12);q=np.exp(-(yy**2*rg.uniform(.7,1.4)+xx**2)/r**2);e=mc[a:y+13,b:x+13];e[:]=np.maximum(e,q[12-(y-a):12-(y-a)+e.shape[0],12-(x-b):12-(x-b)+e.shape[1]]*rg.uniform(.3,.9))
    s.tinta(mc*.55,(.74,.62,.54))
    # unghie: rosa, lunula chiara, bordo bianco, lucide; un filo di sporco nel solco
    s.tinta(gf(solco.astype(float),.8)*.75,(.52,.42,.36));T=ltot-asc
    for q in range(5):
        k=un&(dito==q)
        if not k.any():continue
        t=T[k];lo,hi=np.percentile(t,2),np.percentile(t,98);u=(T-lo)/(hi-lo);s.C[k]=np.array([1.10,.90,.86])*(1+.03*r2[k])[:,None];z=k&(u<.17);s.C[z]=np.array([1.22,1.14,1.04]);lu=(ss(.80,.95,u)*k)[...,None];s.C=s.C*(1-lu)+lu*np.array([1.18,1.03,.98])
    s.h=np.where(un,0,s.h);s.h+=U*np.sin(np.arange(N)[None,:]*1.9)*.0000015;s.R=.56+.05*r3*.3-.06*pa;s.R=s.R*(1-U)+.24*U;s.R+=np.clip(-K/900,0,.12)
    s.E=np.clip(np.where(fuori,0.,f),0,1)*.8+.2;s.E[po]=.05;s.E[(do|pa)&fuori]=.2;s.E=gf(s.E,1.);return s.fine()
OCCHI=dict(uomo=(.0329,-.1218,1.5737),donna=(.0329,-.1216,1.5344))
def volto(nome):
    s=Tela(nome);don=nome=='donna';P,K=s.P,s.Kl;x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];oc=OCCHI[nome];Z=z-oc[2];k=s.k;nas=k&(x<.02)&(Z<-.01)&(Z>-.06);yf=y[nas].min();zn=z[nas][y[nas]<yf+.0012].mean()-oc[2];print(nome,'punta naso',yf.round(4),zn.round(4));Y=y-yf
    lab,_=label(s.M>.3);ore=np.zeros((N,N),bool);ore[:N//3,int(N*.736):]=True;ore&=k;vis=k&~ore&(Y<.10)
    a=lambda c,r:np.exp(-((x-c[0])/r[0])**2-((Y-c[1])/r[1])**2-((Z-c[2])/r[2])**2)
    r1,r2,r3=rumore3(P,1.6,11),rumore3(P,4.3,12),rumore3(P,9.,13);s.C*=(1+.04*r1+.03*r2)[...,None];s.tinta(np.clip(.5*r1+.5*r2,0,1)*.28,(1.03,.84,.80))
    f=.7 if don else 1.
    s.tinta(a((.048,.040,zn-.002),(.022,.05,.020))*.95*f,(1.06,.74,.70));s.tinta(a((0,.004,zn),(.017,.020,.014))*.95*f,(1.06,.72,.68));s.tinta(ore*.75,(1.06,.74,.69));s.tinta(a((0,.035,.058),(.05,.04,.022))*.45,(1.05,.88,.84));s.tinta(a((0,.018,zn-.066),(.018,.025,.014))*.45*f,(1.05,.82,.78))
    s.tinta(a((.032,.038,-.013),(.016,.03,.0065))*.60,(.82,.68,.70));s.tinta(a((.019,.036,.001),(.007,.02,.012))*.5,(.86,.74,.72));s.tinta(a((.034,.036,.0085),(.017,.03,.005))*.35,(.88,.74,.70))
    # labbra: tra bocca e pelle il taglio dello scolpito; qui un'ellisse che segue il profilo
    zb=zn-.040 if not don else zn-.037
    lp=np.exp(-((Z-zb-.0010+.10*x)/(.0088 if don else .0078))**4)*ss(.0275,.021,x)*ss(.040,.024,Y)*vis;s.tinta(lp*.95,(1.02,.60,.58) if don else (.96,.62,.57));s.h+=-np.abs(np.sin(x*2*np.pi/.0032+r2*.5))**3*.00012*lp;s.tinta(np.exp(-((Z-zb)/.0016)**2)*ss(.028,.022,x)*vis*(Y<.03)*.6,(.55,.38,.36))
    # rilievo: rughe della fronte, zampe di gallina, borse, solco del naso, collo
    e=.35 if don else 1.;sol=lambda d,w,p:-np.exp(-(d/w)**2)*p;tot=np.zeros((N,N))
    for z0,am in((.036,1.),(.0455,.95),(.055,.8),(.064,.5)):d=Z-z0-.0035*np.cos(x*52)-.0011*r1;tot+=np.exp(-(d/.00135)**2)*am*ss(.056,.030,x)*vis*(.65+.35*np.clip(r2+.5,0,1))
    for q in(-1,0,1,2):d=(Z+.0015)-(x-.049)*(.42*q+.04)-q*.0021-.0004*r3;tot+=np.exp(-(d/.00085)**2)*ss(.0480,.0515,x)*ss(.068,.058,x)*vis*.75
    dz=np.hypot((x-.033)/1.18,(Z+.0005));tot+=np.exp(-((dz-.0195-.0008*r2)/.0012)**2)*ss(-.004,-.012,Z)*ss(.050,.043,x)*ss(.016,.021,x)*vis*.8
    xn=.0205+(-.036-Z)*.42+18*np.clip(-.036-Z,0,1)**2*0;tot+=np.exp(-((x-xn-.0006*r2)/.0019)**2)*ss(-.034,-.041,Z)*ss(-.086,-.070,Z)*vis*1.35;tot+=np.exp(-((x-.0065-.0012*np.clip(Z-.008,0,1)*60)/.0011)**2)*ss(.004,.010,Z)*ss(.028,.020,Z)*vis*.6
    for z0 in(-.150,-.166):tot+=np.exp(-((Z-z0+.012*np.cos(x*22)-.0015*r1)/.0014)**2)*k*(~ore)*(Y<.11)*.7
    tot=np.clip(tot,0,1.4);s.h-=tot*.00034*e;s.tinta(np.clip(tot,0,1)*.45*e,(.76,.60,.55))
    # pori e trama
    g=a((0,.012,zn+.008),(.022,.03,.022))+a((.036,.035,zn+.004),(.026,.05,.022))+.6*a((0,.03,.045),(.05,.04,.03));g=np.clip(g,0,1);pp=pori(21,.75,2.2);s.h-=np.clip(pp-.6,0,3)*.000035*(.25+g)*(.6 if don else 1);c1=cellule(P,s.M,.0019,22);s.h+=-(1-ss(0,.32,c1))*.000026*k;s.tinta(np.clip(pp-1.,0,1)*g*.30,(.82,.68,.62))
    s.h+=gf(rg.normal(size=(N,N)),5,mode='wrap')*18*.00005*(1-lp)*(.5 if don else 1)
    # nei e lentiggini
    kd=np.argwhere(vis&(Z>-.09)&(Z<.05))
    for y_,x_ in kd[rg.choice(len(kd),34,replace=False)]:
        r=rg.uniform(.9,2.0);yy,xx=np.ogrid[-7:8,-7:8];q=np.exp(-(yy**2+xx**2)/r**2)*rg.uniform(.25,.7);A=s.C[y_-7:y_+8,x_-7:x_+8]
        if A.shape[:2]==(15,15):A*=1-q[...,None]*(1-np.array([.66,.52,.44]))
    # palpebre: orlo umido rosa e ciglia scure
    ap=k&~ore&(np.hypot(x-.033,(Z)*1.6)<.021)&(Y<.06)&(Y>.02);bu=distance_transform_edt(k|~binary_dilation(k,iterations=40));
    occ=label(~(s.M>.5))[0];lb=0
    yy,xx=np.nonzero(ap)
    if len(yy):cy,cx=int(yy.mean()),int(xx.mean());lb=occ[cy,cx]
    if lb:
        foro=occ==lb;d=distance_transform_edt(~foro);su=ss(-.001,.0015,Z);s.tinta(ss(10,6,d)*ap*1.,(1.0,.66,.62));s.tinta(np.exp(-((d-11.0)/2.6)**2)*ap*su*(1. if don else .85),(.16,.12,.11));s.tinta(np.exp(-((d-8.5)/2.0)**2)*ap*(1-su)*.45,(.45,.34,.30));print('foro occhio',foro.sum())
    s.tinta(np.clip(-K/650,0,1)*k*.55,(.72,.54,.48));s.tinta(np.clip(K/800,0,1)*k*.2,(1.08,1.04,1.))
    # sopracciglia: peli uno per uno; barba corta: punti
    fr=vis&(Y<.075)&(np.abs(Z-.02)<.03);yy,xx=np.nonzero(fr);tr=cKDTree(np.c_[x[fr],z[fr]-oc[2]]);uv=lambda p:(lambda i:list(zip(xx[i]+.5,yy[i]+.5)))(tr.query(p)[1]);T=[];n=330 if don else 520
    for i in range(n):
        t=rg.beta(1.05,1.25);x0=.0105+t*.0445;zc=.0148+.0068*np.sin(min(t/.62,1)*np.pi/2)-.0088*max(0,(t-.55)/.45)**1.4+(.0025 if don else 0);sp=(.0040 if don else .0056)*(1-.62*t)*ss(0,.10,t+.03);q=np.array([x0,zc+rg.uniform(-1,1)*sp*.75]);an=np.interp(t,[0,.15,.45,.75,1],[1.35,.85,.30,-.10,-.42])+rg.normal()*.16;l=rg.uniform(.0050,.0092)*(1-.25*t);kk=np.linspace(0,1,7)[:,None];p=q+np.c_[np.cos(an-.25*kk[:,0]),np.sin(an-.25*kk[:,0])]*l*kk;T.append((uv(p),rg.uniform(.75,1.25),rg.uniform(.5,1.)))
    s.E=np.clip(linee(T,.35)*1.35,0,1)
    if not don:
        zt=ss(zn-.008,zn-.020,Z)*ss(-.165,-.135,Z)*ss(.115,.075,Y)*(1-ss(.35,.1,1-lp))*(~ore)*k*np.where(np.abs(Z-zb)<.02,ss(.0,.006,np.abs(Z-zb-.001)-.006+ss(.024,.032,x)*.02),1);kd=np.argwhere(zt>.1);q=np.zeros((N,N));i=kd[rg.choice(len(kd),min(9000,len(kd)//9),replace=False)];q[i[:,0],i[:,1]]=1;s.E=np.maximum(s.E,np.clip(gf(q,.6)*2.2,0,1)*zt*.8+zt*.12)
    s.R=.50+.035*r3*.3-.10*a((0,.01,.0),(.02,.05,.045))-.07*a((0,.03,.05),(.045,.04,.025))+.06*ore-.10*lp;return s.fine()
def vesti():
    """striscia alta: pieghe della stoffa simulata (persone.py, stoffa), otto riquadri 384x512"""
    from scipy.interpolate import LinearNDInterpolator
    from scipy.spatial import Delaunay
    W,H=384,512;F=[np.full((H,3072),.5),np.full((H,3072),.5),np.full((H,3072),.5),np.zeros((H,3072))];VES={(0,3):0,(1,3):1,(3,2):2,(2,3):3,(5,2):4,(6,2):5,(7,2):6,(8,2):7};y,x=np.mgrid[0:H,0:W];uu=(x+.5)/W;vv=(1-(y+.5)/H-.08)/.9
    def nv(V,L):
        c=np.cross(V[L[:,2]]-V[L[:,0]],V[L[:,3]]-V[L[:,1]]);n=np.zeros_like(V)
        for k in range(4):
            for j in range(3):n[:,j]+=np.bincount(L[:,k],c[:,j],len(V))
        return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    for nome in('maglia','calzoni'):
        D=np.load(f'{DIR}/../veste_{nome}.npz');Q,B,L_,U=D['Q'],D['B'],D['L'],D['U'].astype(float);A=np.c_[B,nv(Q,L_),nv(B,L_)];c=U.mean(1)
        for (t,r),k in VES.items():
            m=(np.floor(c[:,0])==t)&(np.floor(c[:,1])==r)
            if m.sum()<20:continue
            u=(U[m]-[t,r]).reshape(-1,2);v=L_[m].reshape(-1);_,i=np.unique(np.round(u*2e5).astype(int)@[1,400009],return_index=True);G=LinearNDInterpolator(Delaunay(u[i]),A[v[i]],fill_value=np.nan)(np.stack([uu,vv],-1))
            im=Image.new('L',(W,H));d=ImageDraw.Draw(im);[d.polygon([(a*W,(1-(b*.9+.08))*H) for a,b in q],fill=1) for q in U[m]-[t,r]];ok=(np.asarray(im)>0)&np.isfinite(G[...,0]);i=distance_transform_edt(~ok,return_distances=False,return_indices=True);G=G[i[0],i[1]]
            P,n3,n1=G[...,:3],G[...,3:6],G[...,6:];n1=n1/np.linalg.norm(n1,axis=-1,keepdims=True);Pu=np.gradient(gf(P,(2,2,0)),axis=1)*W;Pv=-np.gradient(gf(P,(2,2,0)),axis=0)*H/.9;g11,g12,g22=(Pu*Pu).sum(-1),(Pu*Pv).sum(-1),(Pv*Pv).sum(-1);dt=np.maximum(g11*g22-g12**2,1e-9);Gu=(Pu*g22[...,None]-Pv*g12[...,None])/dt[...,None];Gv=(Pv*g11[...,None]-Pu*g12[...,None])/dt[...,None];mx=np.maximum(np.linalg.norm(Gu,axis=-1),np.linalg.norm(Gv,axis=-1))[...,None]+1e-9;T,Bt=Gu/mx,Gv/mx
            cz=np.maximum((n3*n1).sum(-1),.2);tt_=n3-cz[...,None]*n1;a11,a12,a22=(T*T).sum(-1),(T*Bt).sum(-1),(Bt*Bt).sum(-1);px,py=(tt_*T).sum(-1),(tt_*Bt).sum(-1);d=np.maximum(a11*a22-a12**2,1e-2);a,b=(px*a22-py*a12)/d/cz,(py*a11-px*a12)/d/cz
            K=-(np.gradient(n3,axis=1)*W*Gu).sum(-1)+(np.gradient(n3,axis=0)*H/.9*Gv).sum(-1);K=-K;sp=distance_transform_edt(~ok);f=np.clip(1-(sp-14)/10,0,1);print(nome,(t,r),'pendenza media',np.abs(a[ok]).mean().round(3),'curv',np.percentile(K[ok],[5,95]).round(0))
            for z,val,ne in((0,.5+a/PEN/2,.5),(1,.5+b/PEN/2,.5),(2,.5+gf(K,1.2)/260,.5)):F[z][:,k*W:(k+1)*W]=np.clip(val,0,1)*f+ne*(1-f)
    for z in(0,1,2):F[z][-14:,:14]=.5
    return F
L=[mano(),volto('uomo'),volto('donna')];C=np.concatenate([l[0] for l in L],1);enc=np.sqrt(np.clip(C/2,0,1));Image.fromarray((enc*255+.5).astype(np.uint8)).save(OC,quality=QC,method=6)
VE=vesti();G=np.concatenate([np.concatenate([VE[i-1],np.concatenate([l[i] for l in L],1)],0) for i in(1,2,3,4)],0);Image.fromarray((np.clip(G,0,1)*255+.5).astype(np.uint8),'L').save(OR,quality=QR,method=6)
import os;print(OC,os.path.getsize(OC)//1024,'KB',OR,os.path.getsize(OR)//1024,'KB')
# figura di controllo
if len(sys.argv)>7:
    I=Image.new('RGB',(3072,2048));base=np.array([.53,.27,.16]);sh=[]
    for i,l in enumerate(L):
        c=l[0]*base;c=np.where((l[4]>.5)[...,None]&(i>0),c*.3,c);nx,ny=(l[1]-.5)*2*PEN,(l[2]-.5)*2*PEN;li=np.clip((1-.7*nx+.7*ny)/np.sqrt(1+nx**2+ny**2)/1.2,0,1.4);sh.append(np.clip(c*li[...,None],0,1)**(1/2.2))
    I.paste(Image.fromarray((np.concatenate(sh,1)*255).astype(np.uint8)),(0,0));I.paste(Image.fromarray((np.clip(np.concatenate([l[0] for l in L],1)*base,0,1)**(1/2.2)*255).astype(np.uint8)),(0,1024));I.save(sys.argv[7])
