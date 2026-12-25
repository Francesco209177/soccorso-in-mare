# seconda parte di sub.py: pezzi vestiti addosso, attrezzatura, armi, occlusione ed esportazione (gira nello stesso ambito)
BON=OSSA+[a+b for b in'SD' for a in('pa1','pa2','pa3','pa4')]+['man_'];PAD=[int(a) for a in PADRI];nb=len(BON);BI={b:i for i,b in enumerate(BON)};J=[np.array(a) for a in J]
CORPI,ARMI=[],[];bS,aS,mS,cS,gS,pS=(Jb(k) for k in('braS','avaS','manS','cosS','gamS','pieS'))
def peso(w):
    """osso, elenco [(osso,peso)] oppure matrice gia' pronta"""
    def f(P):
        if isinstance(w,np.ndarray):return w
        a=np.zeros((len(P),nb))
        for b,q in([(w,1.)] if isinstance(w,str) else w):a[:,BI[b]]+=q
        return a
    return f
def metti_(L,nome,q,mat,w=None,ang=38,tono=1.,n=None):
    P,F,u=q;P=np.asarray(P,float);o=None;W=None
    if w is not None:W=peso(w)(P)
    if n is None:P2,Tr,u2,Nn,o=spigoli(P,F,np.asarray(u,float),ang)
    else:P2,Tr,u2,Nn,o=P,tri(F),np.asarray(u,float),n,np.arange(len(P))
    t=np.broadcast_to(tono,(len(P),))[o];L.append(dict(n=nome,P=P2,T=Tr,u=u2,N=Nn,W=None if W is None else W[o],m=np.full(len(P2),MI[mat]) if isinstance(mat,str) else mat[o],t=t))
def ad(nome,q,mat,w='torace',**k):metti_(CORPI,nome,q,mat,w,**k)
def ar_(nome,q,mat,**k):metti_(ARMI,nome,q,mat,None,**k)
W1=np.c_[W0,np.zeros((n0,nb-W0.shape[1]))]
def pelle_w(i,b):return (W1[T0[i]]*b[:,None]).sum(0)
def spec(q):P,F,u=q;return P*[-1,1,1],[f[::-1] for f in F],u
def lati(nome,q,mat,w,**k):  # sinistra e destra
    ad(nome,q,mat,[(b+'S' if b[:3] in('cla','bra','ava','man','cos','gam','pie','pa1','pa2','pa3','pa4') else b,v) for b,v in w] if not isinstance(w,np.ndarray) else w,**k);w2=[(b+'D' if b[:3] in('cla','bra','ava','man','cos','gam','pie','pa1','pa2','pa3','pa4') else b,v) for b,v in w] if not isinstance(w,np.ndarray) else np.stack([w[:,BI[b[:-1]+'D'] if b[-1:]=='S' else BI[b[:-1]+'S'] if b[-1:]=='D' and b[:-1]+'S' in BI else i] for i,b in enumerate(BON)],1);ad(nome,spec(q),mat,w2,**k)
# ---------- corpo: una maglia sola, i materiali cambiano per pixel con le maschere dell'atlante
fm=np.array([MI['testa'] if (te+co)[f].mean()>.5 else MI['mano'] if (ma[f].mean()>.5 or (br[f].mean()>.5 and tb[f].mean()>1.60)) else MI['gomma'] if P1[f][:,1].mean()<.150 else MI['muta'] for f in map(list,Fl)]);key={};oP,oU,oM,oV=[],[],[],[];FF=[]
for i,f in enumerate(Fl):
    r=[]
    for a,l in zip(f,L0[i]):
        u=U[l]/AT;h_=(a,int(u[0]*8192),int(u[1]*8192),fm[i]);j=key.get(h_)
        if j is None:j=key[h_]=len(oV);oV.append(a);oU.append(u);oM.append(fm[i])
        r.append(j)
    FF.append(tuple(r))
oV=np.array(oV);cal=ss(.17,.155,P1[:,1])*.0028;P1b=P1+N1*cal[:,None];metti_(CORPI,'corpo',(P1b[oV],FF,np.array(oU)),np.array(oM),W1[oV],n=N1[oV])
# occhi con iride
for s in(1,-1):
    P,F,u=lathe([(math.sin(t)*.0121,math.cos(t)*.0124) for t in np.linspace(.62*PI,0.02,12)],18,(0,1));c=ar(s*.0329,1.5737,.1218-.0009);r=np.hypot(P[:,0],P[:,1])*np.where(P[:,2]>0,1,9);ad('corpo',tra((P,F,P[:,:2].copy()*np.where(P[:,2:]>0,1,9)),c),'occhio','testa',ang=80)
# ---------- raggi dal centro del busto o di un arto verso fuori
def fuori(c,d,off=0.):r=RB(np.asarray(c,float),d);return (r[0]+nor(d)*off,r[1],pelle_w(r[2],r[3])) if r else None
def busto(a,yy,off=0.):
    """a=0 schiena, +-pi davanti"""
    d=ar(math.sin(a),0,-math.cos(a));return fuori((0,yy,.02),d,off)
def liscio(P,n=3):
    P=np.asarray(P,float).copy()
    for _ in range(n):P[1:-1]=P[1:-1]*.5+(P[:-2]+P[2:])*.25
    return P
def fascia(R,w,sp,off=.001,n=3,chiusa=False):
    """nastro lungo una fila di (punto,normale,pesi)"""
    P=np.array([r[0] for r in R]);N=np.array([r[1] for r in R]);P=liscio(P,n);N=nor(liscio(N,n));W=np.array([r[2] for r in R]);W=liscio(W,n);q=nastro(P+N*off,N,w,sp);k=len(q[0]);m=8;ww=np.repeat(W,m,0);ww=np.r_[ww,np.repeat(W[:1],7+1,0),np.repeat(W[-1:],7+1,0)][:k];return q,ww/ww.sum(1,keepdims=True)
def guscio(f,nu,nv,sp):
    """foglio spesso e sfumato ai bordi: f(u,v)->(punto,normale,pesi), sp(u,v) spessore"""
    R=[[f(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)];P=np.array([[r[0] for r in q] for q in R]);N=np.array([[r[1] for r in q] for q in R]);W=np.array([[r[2] for r in q] for q in R])
    for _ in range(2):
        for X_ in(P,N,W):X_[1:-1]=X_[1:-1]*.5+(X_[:-2]+X_[2:])*.25;X_[:,1:-1]=X_[:,1:-1]*.5+(X_[:,:-2]+X_[:,2:])*.25
    N=nor(N);T_=np.array([[sp(i/nu,j/nv) for j in range(nv+1)] for i in range(nu+1)]);Pf=(P+N*T_[...,None]).reshape(-1,3);Pd=(P+N*.0015).reshape(-1,3);F=griglia(nu,nv);k=nv+1;l1=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,nv//2],axis=0),axis=1))];l2=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[nu//2],axis=0),axis=1))];uv=np.stack([np.tile(l2,(nu+1,1)),np.tile(l1[:,None],(1,nv+1))],-1).reshape(-1,2)
    g=sum(np.cross(Pf[f[2]]-Pf[f[0]],Pf[f[3]]-Pf[f[1]])@N.reshape(-1,3)[f[0]] for f in F)
    if g<0:F=[f[::-1] for f in F]
    n=len(Pf);per=[j for j in range(k)]+[i*k+nv for i in range(1,nu+1)]+[nu*k+j for j in range(nv-1,-1,-1)]+[i*k for i in range(nu-1,0,-1)];FB=[(a,b,b+n,a+n) for a,b in zip(per,per[1:]+per[:1])];q=FB[0];c=np.cross(Pf[q[1]]-Pf[q[0]],Pd[q[1]]-Pf[q[0]]);
    if c@(Pf[q[0]]-Pf.mean(0))<0:FB=[f[::-1] for f in FB]
    W=W.reshape(-1,W.shape[-1]);return (np.r_[Pf,Pd],F+FB,np.r_[uv,uv]),np.r_[W,W]
def al(seg_,t,off=0.):return seg_[0]+(seg_[1]-seg_[0])*t
# ---------- gav: schienale imbottito, spallacci, cinture
AM=2.05
def gf(u,v):a=lerp(-AM,AM,v);k=abs(a)/AM;yb=1.005+.02*ss(.3,1,k);yt=lerp(1.385,1.175,ss(.28,.74,k));return busto(a,lerp(yb,yt,u))
def gs(u,v):
    a=abs(lerp(-AM,AM,v));e=min(u*.40,(1-u)*.40,(AM-a)*.15);t=.010+.026*ss(.42,.78,a)*ss(2.02,1.45,a)+.010*ss(.34,.20,a);sol=.0065*math.exp(-((a-.42)/.06)**2)+.007*max(0,math.cos(u*2*PI*2.5))**14*ss(.42,.62,a);return .0015+(t-sol)*ss(0,.034,e)**.55
q,w=guscio(gf,26,44,gs);ad('gav',q,'gav',w,ang=70)
for s in(1,-1):
    def bf(u,v=0):
        a=lerp(.35,2.72,u);c=ar(s*(.086+.022*math.sin(a*1.05)-.004*u),1.330,.0);return fuori(c,(0,math.sin(a)*1.0,-math.cos(a)))
    R=[bf(i/22) for i in range(23)];q,w=fascia(R,.050,[.011*ss(-.03,.12,i/22)*ss(1.05,.88,i/22)+.002 for i in range(23)],.0015,4);ad('gav',q,'gav',w,ang=60)
    R2=[bf(i/22) for i in range(1,23)];q,w=fascia(R2,.022,.0022,.0122,4);ad('gav',q,'nylon',w)
    # dallo spallaccio alla cintura
    p0=bf(1.);R=[p0]+[fuori((s*lerp(.095,.120,t),lerp(1.24,1.07,t),0),(s*lerp(.05,.45,t),0,1)) for t in np.linspace(0,1,9)];q,w=fascia(R,.030,.0024,.003,4);ad('gav',q,'nylon',w)
    r=R[2];X_,Y_,Z_=base(r[1],(0,1,0));ad('gav',tra(sagoma(arro([(-.021,-.016),(.021,-.016),(.021,.016),(-.021,.016)],2),.007,.0015),r[0]+r[1]*.009,X_,Y_,Z_),'plastica',r[2][None].repeat(200,0)[:0] if 0 else 'torace')
    for yy in(1.30,1.20): # anelli a D
        r=fuori((s*.104,yy,0),(s*.05,0,1));X_,Y_,Z_=base(r[1],(0,1,0));t=np.linspace(0,2*PI,17);ad('gav',tra(tubo(np.c_[np.cos(t)*.016,np.maximum(np.sin(t),-.45)*.016,t*0],.0024,6,chiuso=True),r[0]+r[1]*.0165-Y_*.010,X_,Y_,nor(Z_+Y_*.35)),'acciaio','torace',ang=70)
R=[busto(a,1.045) for a in np.linspace(1.75,2*PI-1.75,30)];q,w=fascia(R,.070,.0055,.002,4);ad('gav',q,'gav',w,ang=60);R=[busto(a,1.045) for a in np.linspace(1.75,2*PI-1.75,30)];q,w=fascia(R,.040,.0022,.0078,4);ad('gav',q,'nylon',w)
r=busto(PI,1.045);X_,Y_,Z_=base(r[1]);ad('gav',tra(scatola(.030,.026,.0075,.005),r[0]+r[1]*.015,X_,Y_,Z_),'plastica',[('vita',.6),('torace',.4)]);ad('gav',tra(scatola(.016,.010,.0045,.003),r[0]+r[1]*.0235,X_,Y_,Z_),'accento',[('vita',.6),('torace',.4)])
R=[busto(a,1.262) for a in np.linspace(PI-.80,PI+.80,14)];q,w=fascia(R,.024,.0022,.010,5);ad('gav',q,'nylon',w);r=busto(PI,1.262);X_,Y_,Z_=base(r[1]);ad('gav',tra(scatola(.021,.015,.0065,.004),r[0]+r[1]*.016,X_,Y_,Z_),'plastica','torace')
for s in(1,-1): # tasche
    a0=s*1.93;r=busto(a0,1.085);X_,Y_,Z_=base(r[1]);ad('gav',tra(scatola(.052,.050,.017,.014,2),r[0]+r[1]*.024,X_,Y_,Z_),'gav',r[2][None].repeat(1,0).repeat(216,0),ang=70);ad('gav',tra(scatola(.054,.018,.004,.003),r[0]+r[1]*.0415+Y_*.030,X_,Y_,nor(Z_+Y_*.05)),'gav',r[2][None].repeat(96,0),ang=60);ad('gav',tra(scatola(.010,.010,.003,.002),r[0]+r[1]*.0465+Y_*.022,X_,Y_,Z_),'accento',r[2][None].repeat(96,0))
# corrugato del gav sulla spalla sinistra
C=curva([bf_ for bf_ in[(.075,1.375,-.125),(.090,1.432,-.060),(.098,1.440,.015),(.108,1.395,.095),(.112,1.305,.135),(.108,1.215,.146)]],64);rr=.0115+.0016*np.sign(np.sin(np.arange(64)*PI*.5+.8));ad('gav',tubo(C,rr,10),'gomma',[('torace',.8),('claS',.2)],ang=50);ad('gav',tra(lathe([(.0125,0),(.0145,.004),(.0145,.030),(.012,.036),(.012,.044),(.006,.046)],14),C[-1]+[0,.004,0],(1,0,0),(0,0,1),(0,-1,.05)),'plastica','torace');ad('gav',tra(lathe([(.007,0),(.007,.010),(.005,.012)],10),C[-1]+[0,-.018,.012],(1,0,0),(0,-1,0),(0,0,1)),'accento','torace')
# ---------- cintura dei piombi
HP=[('bacino',1.)];R=[busto(a,.968) for a in np.linspace(-PI,PI,56)];q,w=fascia(R,.050,.0032,.002,3);ad('gav',q,'nylon',w)
for a in(1.05,1.42,1.80,-1.05,-1.42,-1.80):r=busto(a,.968);X_,Y_,Z_=base(r[1]);ad('gav',tra(scatola(.021,.033,.0095,.006),r[0]+r[1]*.0125,X_,Y_,Z_),'piombo',r[2][None].repeat(96,0),ang=50)
r=busto(PI,.968);X_,Y_,Z_=base(r[1]);ad('gav',tra(scatola(.030,.030,.004,.003),r[0]+r[1]*.009,X_,Y_,Z_),'acciaio',HP);ad('gav',tra(scatola(.012,.032,.003,.002),r[0]+r[1]*.0145,X_,Y_,nor(Z_+X_*.1)),'acciaio',HP)
# ---------- bombole
zb=lambda yy:busto(0,yy)[0][2];zz=(zb(1.05)*.3+zb(1.32)*.7);TW=[('torace',.92),('vita',.08)];BO={}
def bombola(n,r,L,xs,yt,ogiva=.9):
    zc_=zz-.030-r*(1 if len(xs)==1 else .93);BO[n]=dict(r=r,z=zc_,y=yt,x=xs)
    for xx in xs:
        o=ar(xx,yt-L,zc_);t=np.linspace(0,1,9);pr=[(r*.55,.0),(r*.86,.004),(r*.985,.018),(r,.040)]+[(r,L*.25),(r,L*.5),(r,L-r*1.02)]+[(r*math.cos(a)**.85,L-r*1.02+math.sin(a)*r*1.0) for a in np.linspace(.18,1.36,8)]+[(.0165,L+.004),(.0165,L+.016)];M=((1,0,0),(0,0,-1),(0,1,0))
        P,F,u=tra(lathe(pr,28),o,*M);ad(n,(P,F,u),np.where(P[:,1]>yt-r*1.02,MI['ogiva'],MI['bombola']),TW,ang=50);ad(n,tra(lathe([(r*.93,-.008),(r*1.035,-.004),(r*1.045,.010),(r*1.045,.062),(r*1.005,.066)],28,(1,0)),o,*M),'gomma',TW,ang=40)
        u0,v0,uw,vh=DEC['etichetta'];nn=9;G=[];Uu=[]
        for i in range(3):
            for j in range(nn):a=lerp(-.95,.95,j/(nn-1));G.append((xx+math.sin(a)*(r+.0006),yt-L+lerp(.235,.235+r*1.9*.52,i/2),zc_-math.cos(a)*(r+.0006)));Uu.append((u0+uw*(j/(nn-1)),v0+vh*(1-i/2)))
        if n!='b2':ad(n,(np.array(G),griglia(2,nn-1),np.array(Uu)),'spugna',TW,ang=80)
    # fascia e fibbia
    for yy in((yt-L*.30,yt-L*.66) if n!='b0' else (yt-L*.42,)):
        if len(xs)==1:t=np.linspace(0,2*PI,33);C=np.c_[np.sin(t)*r,t*0+yy,zc_-np.cos(t)*r];Nn_=np.c_[np.sin(t),t*0,-np.cos(t)]
        else:
            t=np.linspace(-PI/2,PI/2,14);a1=np.c_[xs[0]+np.sin(t-PI/2+PI/2)*0-np.cos(t)*r,t*0,np.sin(t)*r];a1=np.c_[xs[0]-np.cos(t)*r,t*0,-np.sin(t)*r];a2=np.c_[xs[1]+np.cos(t)*r,t*0,np.sin(t)*r];xs_s=sorted(xs);a1[:,0]=xs_s[0]-np.cos(t)*r;a2[:,0]=xs_s[1]+np.cos(t)*r;C=np.r_[a1,a2,a1[:1]]+[0,yy,zc_];Nn_=nor(C-ar(0,yy,zc_))
        q=nastro(C,Nn_,.046,.0028);ad(n,q,'nylon',TW);
        ad(n,tra(scatola(.030,.026,.0055,.004),(xs[0]+r*.72 if len(xs)==1 else .02,yy,zc_-r*(.76 if len(xs)==1 else 1.03)-.002),*base((.72 if len(xs)==1 else 0,0,-.72))),'plastica',TW)
    # rubinetteria
    for k,xx in enumerate(xs):
        o=ar(xx,yt+.014,zc_);ad(n,tra(lathe([(.0165,0),(.0185,.003),(.0185,.016),(.014,.020),(.014,.050),(.0095,.056)],16),o,*M),'acciaio',TW);sd=-1 if k==0 else 1
        ad(n,tra(lathe([(.0105,-.034),(.0115,-.030),(.0115,.026),(.0085,.030),(.0075,.046)],14),o+[0,.034,0],(0,1,0),(0,0,1),(sd,0,0)),'acciaio',TW);t=np.arange(14)/14*2*PI;ad(n,tra(sagoma(np.c_[np.cos(t),np.sin(t)]*(.0205+.0018*np.sign(np.sin(t*3.5)))[:,None],.017,.003),o+[sd*.054,.034,0],(0,1,0),(0,0,1),(sd,0,0)),'gomma',TW)
        # primo stadio con staffa
        if k==0 or n=='b2':
            e=o+[0,.034,-.030];ad(n,tra(lathe([(.011,0),(.0165,.003),(.0165,.013),(.021,.016),(.0225,.020),(.0225,.034),(.019,.038),(.0165,.048),(.012,.051)],20),e+[0,0,.012],(1,0,0),(0,1,0),(0,.12,-1)),'acciaio',TW,ang=30);ad(n,tra(lathe([(.0165,0),(.0165,.018),(.013,.022)],16),e+[0,.004,-.020],(0,0,1),(0,1,0),(-1,.1,0)),'acciaio',TW,ang=30);ad(n,tra(lathe([(.0168,.0055),(.0172,.006),(.0172,.012),(.0168,.0125)],16,(0,0)),e+[0,.004,-.020],(0,0,1),(0,1,0),(-1,.1,0)),'accento',TW)
    if len(xs)==2:ad(n,tubo(curva([(xs[0],yt+.050,zc_),(0,yt+.056,zc_-.006),(xs[1],yt+.050,zc_)],14),.0085,10),'acciaio',TW);ad(n,tra(lathe([(.012,-.02),(.014,-.016),(.014,.016),(.012,.02)],12),(0,yt+.056,zc_-.006),(0,1,0),(0,0,1),(1,0,0)),'acciaio',TW)
bombola('b0',.0855,.53,(0.,),1.375);bombola('b1',.101,.585,(0.,),1.385);bombola('b2',.0745,.555,(-.078,.078),1.380)
# rebreather: guscio con bombolini laterali
r3=.0;zc_=zz-.030-.075;BO['b3']=dict(r=.075,z=zc_,y=1.40,x=(0.,));S3=[]
for yy,wx,wz in((.895,.115,.050),(.905,.135,.066),(.95,.148,.076),(1.08,.152,.082),(1.22,.150,.082),(1.32,.142,.076),(1.385,.122,.062),(1.41,.095,.045)):
    t=np.arange(28)/28*2*PI;c,s=np.cos(t),np.sin(t);S3.append(np.c_[np.sign(c)*abs(c)**.55*wx,t*0+yy,zc_+np.sign(s)*abs(s)**.62*wz])
ad('b3',loft(S3,None,(1,1)),'bombola',TW,ang=45)
for xx in(-.075,0,.075):ad('b3',tra(scatola(.022,.19,.004,.0035),(xx,1.15,zc_-.0815)),'plastica',TW)
ad('b3',tra(scatola(.034,.020,.004,.003),(0,1.375,zc_-.062),(1,0,0),(0,1,.35),(0,.35,-1)),'accento',TW)
for s in(1,-1):
    o=ar(s*.182,.96,zc_+.012);M=((1,0,0),(0,0,-1),(0,1,0));ad('b3',tra(lathe([(.020,0),(.036,.006),(.040,.022),(.040,.27),(.034,.295),(.020,.312),(.011,.316),(.011,.335)],20),o,*M),'ogiva',TW,ang=45);ad('b3',tra(lathe([(.017,.0),(.018,.002),(.018,.020),(.015,.022)],12),o+[0,.335,0],*M),'gomma',TW)
    for yy in(1.02,1.16):t=np.linspace(0,2*PI,19);ad('b3',nastro(np.c_[o[0]+np.sin(t)*.0405,t*0+yy,o[2]-np.cos(t)*.0405],np.c_[np.sin(t),t*0,-np.cos(t)],.022,.0025),'nylon',TW)
    ad('b3',tra(lathe([(.024,0),(.026,.004),(.026,.016),(.0205,.020),(.0205,.030)],18),(s*.075,1.40,zc_+.018),(1,0,0),(0,0,-1),(0,1,.35)),'plastica',TW);ad('b3',tra(scatola(.010,.018,.003,.002),(s*.112,1.33,zc_-.071)),'luce',TW)
# ---------- maschera, cinghiolo, erogatore
HE='testa';rz=lambda xx,yy:(lambda r:r[0][2] if r else .06)(RB(ar(xx,yy,.5),ar(0,0,-1)));nt=48;t=np.linspace(0,2*PI,nt+1);ct,st=np.cos(t),np.sin(t);sg_=lambda v,e:np.sign(v)*abs(v)**e
fx=.0800*sg_(ct,.62);fy=np.where(st>0,.0350*sg_(st,.66),.0330*sg_(st,.70));gy=.013*np.exp(-(fx/.017)**2)*(st<0);CF=np.c_[fx,1.5765+fy+gy,.1630-3.1*fx**2]
hx_=.0700*sg_(ct,.70);hy=np.where(st>0,.0375*sg_(st,.75),-.0265*abs(st)**.8-.027*np.exp(-(hx_/.019)**2)*abs(st)**2);CV=np.array([(a,1.5750+b,rz(a,1.5750+b)+.0006) for a,b in zip(hx_,hy)]);CV[:,2]=np.convolve(np.r_[CV[-4:-1,2],CV[:,2],CV[1:4,2]],np.ones(7)/7,'valid')
nas=np.exp(-(fx/.025)**2)*(st<0);bl=lambda k,o:lerp(CV,CF,k)+np.c_[fx*0+ct*o,-nas*.008*math.sin(k*PI)+st*o*.5,nas*.0155*math.sin(k*PI)]
SK=np.stack([CV+np.c_[ct*.007,st*.006,-.0010+0*ct],CV+np.c_[ct*.002,st*.002,.0012+0*ct],bl(.35,.001),bl(.7,.0025),bl(1,.001)+[0,0,-.004]])[:,:-1];ad('maschera',loft(SK),'gomma',HE,ang=70);P,F,u=loft(SK);P2_,T2_,_,N2_,o2_=spigoli(P,F,np.asarray(u,float),180);nn_=np.zeros_like(P);np.add.at(nn_,o2_,N2_);ad('maschera',(P-nor(nn_)*.0011,[f[::-1] for f in F],u),'gomma',HE,ang=70)
sz=np.array([(-.0035,-.0075),(.0045,-.0075),(.0062,-.004),(.0062,.004),(.0035,.0070),(-.0030,.0070)]);RN=nor(np.c_[ct*.6,st,ct*0]);SF=np.stack([CF+RN*a+np.c_[ct*0,ct*0,ct*0+b] for a,b in sz],1);ad('maschera',loft(SF,None),'plastica',HE,ang=35)
SA=np.stack([CF+RN*a+np.c_[ct*0,ct*0,ct*0+b] for a,b in((.0050,.0035),(.0068,.0030),(.0068,-.0010),(.0050,-.0015))],1);ad('maschera',loft(SA,None),'accento',HE)
rg_=[1.,.8,.55,.3,.02];cg=ar(0,1.578,.1630);ve=[];
for k in rg_:p=cg+(CF[:-1]-cg)*k*[.985,.985,1];p[:,2]=.1660-3.1*(p[:,0])**2+.0025*(1-k**2);ve.append(p)
P,F,u=loft(np.stack(ve));u=P[:,:2]-[0,1.576];F=[f if np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])[2]>0 else f[::-1] for f in F];ad('vetro',(P,F,u),'vetro',HE,ang=80)
for s in(1,-1):ad('maschera',tra(scatola(.005,.013,.010,.004),(s*.0855,1.580,.134),(1,0,s*-.3),(0,1,0),(s*.3,0,1)),'plastica',HE)
R=[(ar(.0870,1.580,.128),nor(ar(1,0,.1)),None)]+[fuori((0,1.580+.006*math.cos(a*2),.02),(math.sin(a),0,-math.cos(a)),.001) for a in np.linspace(1.75,-1.75,30)]+[(ar(-.0870,1.580,.128),nor(ar(-1,0,.1)),None)];P=liscio([r[0] for r in R],2);Nn_=nor(liscio([r[1] for r in R],2));ww=[lerp(.018,.040,ss(1.2,.4,abs(a))) for a in np.r_[2,np.linspace(1.75,-1.75,30),-2]];ad('maschera',nastro(P+Nn_*.0012,Nn_,ww,.0026),'gomma',HE,ang=50)
zl=.1535;E0=ar(0,1.5005,zl+.017);M=(nor(ar(-1,0,0)),nor(ar(0,1,.20)),nor(ar(0,-.20,1)))
ad('erog',tra(loft([np.c_[np.cos(a_)*rx,np.sin(a_)*ry,a_*0+h_] for a_ in[np.arange(20)/20*2*PI] for rx,ry,h_ in((.022,.010,-.022),(.023,.011,-.012),(.018,.013,-.002),(.024,.022,.004))]),E0,*M),'gomma',HE,ang=60)
ad('erog',tra(lathe([(.024,.0),(.0325,.004),(.0340,.008),(.0340,.022),(.0318,.026),(.0310,.0265),(.0310,.030),(.0290,.0325)],28,(1,0)),E0,*M),'plastica',HE,ang=28)
ad('erog',tra(lathe([(.0290,.0325),(.0262,.0322),(.0250,.0335),(.0225,.0332),(.0215,.0348),(.0180,.0346),(.0170,.0360),(.0120,.0362),(.004,.0366)],28,(0,1)),E0,*M),'accento',HE,ang=25)
C=curva([(-.036,-.0335,-.004),(-.024,-.0305,.006),(0,-.028,.011),(.024,-.0305,.006),(.036,-.0335,-.004)],13);ad('erog',tra(tubo(C,[.0082,.0092,.0098,.0104,.0110,.0114,.0116,.0114,.0110,.0104,.0098,.0092,.0082],10),E0,*M),'plastica',HE,ang=50)
ad('erog',tra(lathe([(.0095,0),(.0095,.012),(.0078,.014),(.0078,.022)],12),E0+[-.031,.001,.012],(0,1,0),(0,0,1),(-1,0,0)),'acciaio',HE)
# bocchello del rebreather
ad('bocc',tra(lathe([(.021,-.030),(.023,-.027),(.023,.027),(.021,.030)],20),E0+[0,0,.012],(0,1,0),(0,0,1),(1,0,0)),'plastica',HE,ang=35);ad('bocc',tra(loft([np.c_[np.cos(a_)*rx,np.sin(a_)*ry,a_*0+h_] for a_ in[np.arange(20)/20*2*PI] for rx,ry,h_ in((.022,.010,-.022),(.023,.011,-.012),(.018,.013,-.002),(.018,.016,.006))]),E0,*M),'gomma',HE,ang=60);ad('bocc',tra(lathe([(.010,0),(.013,.002),(.013,.012),(.008,.014)],14),E0+[0,0,.034],(1,0,0),(0,1,0),(0,0,1)),'accento',HE)
for s in(1,-1):ad('bocc',tra(lathe([(.0225,0),(.0245,.002),(.0245,.012),(.0215,.014)],18),E0+[s*.028,0,.012],(0,1,0),(0,0,s),(s,0,0)),'acciaio',HE)
# ---------- computer al polso sinistro, coltello al polpaccio destro
ax_=nor(mS-aS);cp=lerp(aS,mS,.80);dn=nor(ar(.85,.32,-.25)-ax_*(ar(.85,.32,-.25)@ax_));sd_=np.cross(ax_,dn)
R=[fuori(cp,dn*math.cos(a)+sd_*math.sin(a)) for a in np.linspace(-PI,PI,22)];q,w=fascia(R,.022,.0032,.0008,2);ad('gav',q,'gomma',w);r=fuori(cp,dn);AV=r[2];ad('gav',tra(scatola(.030,.024,.0085,.006,2),r[0]+dn*.0085,ax_,sd_,dn),'plastica',AV[None].repeat(216,0),ang=50);u0,v0,uw,vh=DEC['schermo'];P=ar((-.021,-.0145,0),(.021,-.0145,0),(.021,.0145,0),(-.021,.0145,0)) if 0 else np.array([(-.022,-.0165,0),(.022,-.0165,0),(.022,.0165,0),(-.022,.0165,0)],float)
ad('gav',tra((P,[(0,1,2,3)],np.array([(u0,v0),(u0+uw,v0),(u0+uw,v0+vh),(u0,v0+vh)])),r[0]+dn*.0173,ax_*-1,-sd_,dn),'schermo',AV[None].repeat(4,0))
gl,pl=Jb('gamD'),Jb('pieD');lx=nor(pl-gl);dn=nor(ar(-1,0,-.10)-lx*(ar(-1,0,-.10)@lx));sd_=np.cross(lx,dn)
for t_ in(.27,.60):R=[fuori(lerp(gl,pl,t_),dn*math.cos(a)+sd_*math.sin(a)) for a in np.linspace(-PI,PI,26)];q,w=fascia(R,.026,.0030,.0010,3);ad('gav',q,'gomma',w)
r=fuori(lerp(gl,pl,.40),dn);_a,_b=fuori(lerp(gl,pl,.30),dn)[0],fuori(lerp(gl,pl,.74),dn)[0];lx=nor(_b-_a);dn=nor(dn-lx*(dn@lx));sd_=np.cross(lx,dn);o=r[0]+dn*.0135;GW=[('gamD',1.)]
def lama(o,w,k=1.):
    pr=[(0,.0215,.0115),(.012,.0225,.0125),(.10,.0195,.0105),(.17,.0150,.0085),(.196,.0070,.0050)];S=[]
    for h_,a_,b_ in pr:t=np.arange(12)/12*2*PI;S.append(np.c_[sg_(np.cos(t),.6)*a_,sg_(np.sin(t),.6)*b_,t*0+h_])
    return loft(S,None,(1,1))
ad('gav',tra(lama(0,0),o+lx*-.045,sd_,dn,lx),'plastica',GW,ang=45);t=np.arange(12)/12*2*PI;H=[]
for h_,a_,b_ in((.0,.0135,.0085),(-.010,.0160,.0105),(-.030,.0140,.0100),(-.050,.0155,.0108),(-.070,.0140,.0100),(-.092,.0165,.0112),(-.104,.0130,.0090)):H.append(np.c_[sg_(np.cos(t),.8)*a_,sg_(np.sin(t),.8)*b_,t*0+h_])
ad('gav',tra(loft(H,None,(1,1)),o+lx*-.050,sd_,dn,lx),'accento',GW,ang=45);ad('gav',tra(scatola(.030,.012,.004,.003),o+lx*-.049,sd_,dn,lx),'acciaio',GW)
# ---------- manometro appeso: osso suo, centro nel quadrante, faccia +z, frusta verso +y
MA='man_';ad('mano',lathe([(.024,-.012),(.030,-.009),(.0325,-.003),(.0325,.006),(.0300,.010),(.0275,.0085)],24,(1,0)),'gomma',MA,ang=40);u0,v0,uw,vh=DEC['quadrante'];t=np.arange(24)/24*2*PI;P=np.r_[np.c_[np.cos(t),np.sin(t),t*0+.0086]*[.0278,.0278,1],[[0,0,.0086]]];ad('mano',(P,[(i,(i+1)%24,24) for i in range(24)],np.c_[u0+uw*(.5+P[:,0]/.0556*.98),v0+vh*(.5-P[:,1]/.0556*.98)]),'schermo',MA);ad('mano',tra(lathe([(.012,0),(.010,.016),(.0062,.030),(.0058,.040)],12),(0,.029,-.001),(1,0,0),(0,0,-1),(0,1,0)),'gomma',MA)
# ---------- pinne: calzata, pala che si piega su quattro ossa, stecche
tal=ar(pS[0],0,pS[2]-.062);D=nor(ar(.0415,0,.165));Rr=nor(np.cross((0,1,0),D));Lp=.262;Yp=ar(0,1,0);piega=math.radians(14);toe=tal+D*(Lp*.80)+Yp*.022;Db=nor(D*math.cos(piega)-Yp*math.sin(piega));Nb=np.cross(Db,Rr);Nb=Nb*np.sign(Nb[1]);SB=[0.,.14,.28,.43]
for s in'SD':
    k=1 if s=='S' else -1
    for i,b in enumerate(SB):PAD.append(BI['pie'+s] if i==0 else BI['pa%d'%i+s]);J.append((toe+Db*b)*[k,1,1])
PAD.append(BI['torace']);J.append(ar(.0,1.0,.2))
def wpala(P):
    q=(P-toe)@Db;w=np.zeros((len(P),nb));f=np.interp(q,[-.06,.03]+[SB[i]+.06 for i in(1,2,3)]+[9],[0,1,2,3,4,4]);i=np.floor(f).astype(int).clip(0,3);f=f-i;ch=['pieS','pa1S','pa2S','pa3S','pa4S']
    for a in range(len(P)):w[a,BI[ch[i[a]]]]+=1-f[a];w[a,BI[ch[i[a]+1]]]+=f[a]
    return w
def calzata(n,mat,apre=.30,al_=1.):
    S=[];t=np.arange(24)/24*2*PI;c,s_=np.cos(t),np.sin(t)
    for f,h_,wd in((apre-.03,.108,.050),(apre,.108,.0545),(.42,.100,.0545),(.52,.090,.0555),(.64,.076,.0570),(.76,.066,.0580),(.88,.054,.0560),(.96,.044,.0500),(1.03,.032,.0420)):S.append(tal+D*(f*Lp)+Rr*(sg_(c,.78)*wd)[:,None]+Yp*((h_*.5-.004+np.where(s_>0,sg_(s_,.85)*(h_*.5+.006),sg_(s_,.40)*(h_*.5+.008)))*1.)[:,None])
    S[0]=S[1]+(S[1].mean(0)-S[1])*.09;P,F,u=loft(np.stack(S),None,(0,1));lati(n,(P,F,u),mat,wpala(P)*0+peso([('pieS',1.)])(P),ang=50)
    # bordo rialzato e cinturino al tallone
    C=np.r_[S[1],S[1][:1]];lati(n,tubo(C,.0036,6,chiuso=True),mat,[('pie',1.)],ang=70);tt=np.linspace(-1,1,15);C=np.array([tal+D*(lerp(apre*Lp+.012,-.010,(1-abs(v)**2.6)))+Rr*(math.copysign(min(1,abs(v)*1.9)**.6,v)*.0535)+Yp*(.052+.010*(1-v*v)) for v in tt]);Nn_=nor(C-(tal+D*.06+Yp*.055))*[1,.2,1];lati(n,nastro(liscio(C,1),Nn_,.021,.005),'gomma',[('pie',1.)],ang=60)
    for v in(-1,1):lati(n,tra(scatola(.011,.013,.005,.003),tal+D*(apre*Lp+.016)+Rr*(v*.0585)+Yp*.052,D,Yp,Rr*v),'plastica',[('pie',1.)])
def pala(n,L,larg,taglio,nerv,mat,mats,sp=(.0050,.0016),canali=0.,ns=18,nv=12,alt=(.017,.004)):
    """larg(t) mezza larghezza; taglio(v) quanto manca in punta; nerv posizioni delle stecche"""
    P=[];U_=[];mt=[];vs=np.linspace(-1,1,nv+1)
    for lato in(1,-1):
        for i in range(ns+1):
            t_=i/ns
            for v in vs:
                l=(L-taglio(abs(v)))*t_;s_=l/L;th=lerp(sp[0],sp[1],s_);c=canali*math.cos(v*PI*3)*math.sin(PI*min(1,s_*1.1))**.5;p=toe+Db*(l-.012)+Rr*(larg(s_)*v)+Nb*(c+lato*th*.5*(1-.25*abs(v)**6));P.append(p);U_.append((larg(s_)*v,l))
    P=np.array(P);g=griglia(ns,nv);n1=(ns+1)*(nv+1);f0=g[0];q=np.cross(P[f0[2]]-P[f0[0]],P[f0[3]]-P[f0[1]]);g=g if q@Nb>0 else [f[::-1] for f in g];F=g+[tuple(a+n1 for a in f[::-1]) for f in g];k=nv+1;per=[j for j in range(k)]+[i*k+nv for i in range(1,ns+1)]+[ns*k+j for j in range(nv-1,-1,-1)]+[i*k for i in range(ns-1,0,-1)];E_=[(a,b,b+n1,a+n1) for a,b in zip(per,per[1:]+per[:1])];q=E_[0];c=np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]]);E_=E_ if c@(P[q[0]]-P.mean(0))>0 else [f[::-1] for f in E_];lati(n,(P,F+E_,np.array(U_)),mat,wpala(P),ang=50)
    for v in nerv:
        lv=(L-taglio(abs(v)))*(.97 if abs(v)>.9 else .72);i_=np.linspace(0,1,10);C=np.array([toe+Db*(lv*a-.05*(1-a)**3)+Rr*(larg(lv*a/L)*v) for a in i_]);a=np.arange(6)/6*2*PI;X_=np.stack([C+Rr*(math.cos(q)*lerp(.0062,.0030,i_)[:,None])+Nb*(math.sin(q)*lerp(alt[0],alt[1],i_**.7)[:,None]) for q in a],1);q=loft(X_,None,(1,1));lati(n,q,mats,wpala(q[0]),ang=60)
calzata('p0','gomma',.34);pala('p0',.36,lambda s:lerp(.066,.098,ss(0,.8,s)),lambda v:.030*(v**3)+.0,(-1,-.36,.36,1),'pinna','stecca',(.0060,.0026),.0022)
calzata('p1','pinna',.30);pala('p1',.47,lambda s:lerp(.062,.104,ss(0,.85,s))-.004*ss(.9,1,s),lambda v:.055*(1-v)**1.2+.018*max(0,v-.8)*5*.2,(-1,-.42,.42,1),'pala','stecca',(.0048,.0020),.0034,20)
calzata('p2','gomma',.30);pala('p2',.68,lambda s:lerp(.060,.096,ss(0,.55,s))-.004*ss(.8,1,s),lambda v:.050*(1-v)**1.1,(-1,1),'pala','stecca',(.0036,.0012),0.,24,10,(.012,.0045))
calzata('p3','pinna',.30);pala('p3',.60,lambda s:.060+.022*math.sin(min(1,s/.55)*PI*.5)+.070*ss(.50,1,s)**1.4,lambda v:.120*(1-v)**1.35-.0+.035*ss(.86,1,v),(-1,-.5,0,.5,1),'pala','stecca',(.0050,.0014),.0030,24,14,(.015,.0035))
for v in(-.5,.5):C=np.array([toe+Db*a+Rr*(v*(.060+.022*math.sin(min(1,a/.6/.55)*PI*.5)))+Nb*.0155*(1-a) for a in np.linspace(.02,.20,7)]);q=tubo(C,.0022,6);lati('p3',q,'luce',wpala(q[0]))
# ---------- torce sullo spallaccio (puntano verso +y: in nuoto e' avanti)
TO={}
def torcia(n,s,r,L,tr=1.35):
    b=fuori((s*.108,1.265,0),(s*.05,0,1));o=b[0]+b[1]*(r+.018);ax_=nor(ar(0,1,.10));M=(ar(1,0,0),nor(np.cross(ax_,(1,0,0))),ax_);pr=[(r*.80,-L*.55),(r*.98,-L*.53),(r,-L*.50),(r,-L*.30),(r*.90,-L*.29),(r*.90,-L*.02),(r,0),(r*tr,L*.14),(r*tr,L*.34),(r*tr*1.05,L*.35),(r*tr*1.05,L*.44),(r*tr*.92,L*.45),(r*tr*.88,L*.41)]
    ad(n,tra(lathe(pr,20,(1,0)),o,*M),'brunito' if n!='t0' else 'accento','torace',ang=30);P,F,u=tra(lathe([(r*tr*.88,L*.405),(r*tr*.4,L*.40),(.0005,L*.40)],20,(0,0)),o,*M);ad(n,(P,[f[::-1] for f in F],u),'luce','torace',ang=80);TO.setdefault(n,[]).append((o+ax_*L*.45).round(4).tolist())
    for q in(-.40,-.14):t=np.linspace(0,2*PI,17);C=np.c_[np.cos(t)*r*1.03,np.sin(t)*r*1.03,t*0+q*L];ad(n,tra(nastro(C,np.c_[np.cos(t),np.sin(t),t*0],.013,.0024),o,*M),'gomma','torace')
    if n in('t2','t3'):
        for k in range(6):ad(n,tra(lathe([(r*.98,0),(r*tr*1.02,.0008),(r*tr*1.02,.0022),(r*.98,.003)],20,(0,0)),o+ax_*(L*.15+k*.0055),*M),'brunito','torace')
torcia('t0',1,.0125,.105);torcia('t1',1,.0165,.135);torcia('t2',1,.0185,.150,1.45);torcia('t2',-1,.0185,.150,1.45);torcia('t3',1,.0230,.160,1.5);torcia('t3',-1,.0230,.160,1.5)
C=curva([(.108,1.17,.150),(.135,1.10,.120),(.150,1.03,.06)],14);ad('t3',tubo(C,.004,6),'gomma','torace');ad('t3',tra(scatola(.026,.055,.020,.010),(.168,.99,.015)),'brunito',[('vita',.5),('bacino',.5)])
# ---------- particolari delle mute: 2 stagna (valvole), 3 abisso (piastre in bronzo e luci)
for yy,xx in((1.215,.052),):r=fuori((xx,yy,0),(.1,0,1));ad('m2',tra(lathe([(.026,0),(.027,.004),(.022,.007),(.020,.016),(.017,.019),(.008,.020),(.008,.023)],24),r[0],*base(r[1])),'plastica','torace',ang=28)
r=fuori(lerp(bS,aS,.36),(1,.35,0));ad('m2',tra(lathe([(.024,0),(.025,.004),(.021,.007),(.020,.014),(.018,.016)],24),r[0],*base(r[1])),'plastica',[('braS',1.)],ang=28)
def placca(n,a,b,t0,t1,cen,ape,sp,mat,W_,nu=10,nv=12,lat=True):
    D_=nor(b-a);c0=nor(np.array(cen,float)-D_*(np.array(cen,float)@D_));s0=np.cross(D_,c0)
    def f(u,v):ang_=lerp(-ape,ape,v)*(1-.25*(2*u-1)**2);return fuori(lerp(a,b,lerp(t0,t1,u)),c0*math.cos(ang_)+s0*math.sin(ang_))
    q,w=guscio(f,nu,nv,lambda u,v:.0012+(sp+.0022*math.exp(-((v-.5)/.05)**2))*ss(0,.10,min(u,1-u,v,1-v))**.4);(lati if lat else ad)(n,q,mat,w,ang=60);return f
for a,b,t0,t1,cen,ape in((aS,mS,.12,.62,(1,.2,-.35),1.25),(gS,pS,.10,.62,(.1,0,1),1.05),(bS,aS,.02,.34,(1,.4,.0),1.15)):
    f=placca('m3',a,b,t0,t1,cen,ape,.0050,'ottone',0)
    for u in(.18,.82):
        p_,n_,w_=f(u,.5);q=tra(scatola(.0022,.009,.0020,.0016),p_+n_*.0085,*base(n_,nor(b-a)));lati('m3',q,'luce',w_[None].repeat(len(q[0]),0))
for s in(1,-1):
    p_,n_,w_=busto(s*.62,1.375);X_,Y_,Z_=base(n_)
R=[fuori((0,1.418,.01),(math.sin(a),.25,-math.cos(a))) for a in np.linspace(-PI,PI,40)];q,w=fascia(R,.016,.006,.001,3);ad('m3',q,'ottone',w,ang=60)
# ---------- lenza a mano
ad_l=lambda q,m,**k:ar_('lenza',q,m,**k);ad_l(tra(lathe([(.024,-.055),(.030,-.052),(.030,-.044),(.0215,-.038),(.0205,0),(.0215,.038),(.030,.044),(.030,.052),(.024,.055)],24),(0,0,0)),'legno',ang=35);ad_l(tra(lathe([(.0225,-.036),(.0255,-.028),(.0262,0),(.0255,.028),(.0225,.036)],24,(0,0)),(0,0,0)),'spugna',ang=80,tono=.9)
ar_('esca',loft([np.c_[np.cos(a_)*rx,np.sin(a_)*ry,a_*0+h_] for a_ in[np.arange(14)/14*2*PI] for rx,ry,h_ in((.001,.001,.062),(.0065,.0075,.056),(.0095,.0120,.040),(.0100,.0135,.015),(.0078,.0105,-.020),(.0040,.0055,-.048),(.0015,.0022,-.060))],None,(1,1)),'accento',ang=60)
for h_ in(.02,-.055):t=np.linspace(-.3,3.9,16);ar_('esca',tubo(np.c_[t*0,-.013-.010-np.cos(t)*-.010*-1,h_-np.sin(t)*.009],np.linspace(.0010,.0004,16),5),'acciaio',ang=80)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/sub_armi.py').read())
