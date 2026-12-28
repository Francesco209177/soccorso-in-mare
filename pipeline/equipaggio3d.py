"""L'equipaggiamento dei soccorritori: giubbotto galleggiante con radio e tasche, gile' ad alta visibilita', casco da mare, casco da volo, stivali, ginocchiere, cintura con moschettone, cosciali. Scrive equipaggio.json.
Tutto per formule, su misura del corpo di persone.json (uomo in piedi, metri; sinistra = +x, davanti = +z). Ogni pezzo ha l'origine sull'osso che lo porta: lo attacca MEZ.indossa.
uso: python equipaggio3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='giubba giubba2 cordnera fettnera strisce guscio guscio2 bordo visiera imbott plastica nero gomma suola suola2 acciaio lente luce schermo tasto cima arancio giallo rosso dec qua qual quas chioma fascia'.split()
exec(open(QUI+'/mezzi_kit.py').read());exec(open(QUI+'/interni_kit.py').read())
from scipy.interpolate import RectBivariateSpline
OSSO=dict(torace=(0,1.181,.0212),testa=(0,1.4999,.0365),bacino=(0,.9315,.0209),gam=(.1311,.4676,-.0111),pie=(.1748,.0848,-.0298),cos=(.1343,.8631,0.))
R_=math.radians
# ---------- torace: raggio attorno all'asse (x 0, z .022) per angolo dal davanti (0..180 gradi, passo 15) e quota. Misurato dal corpo vestito; dove attacca il braccio e' completato a mano
YB=[1.00,1.04,1.08,1.12,1.16,1.20,1.24,1.28,1.32,1.36,1.40,1.44]
RB=[[.125,.126,.132,.145,.155,.161,.164,.160,.153,.147,.135,.119,.112],
 [.138,.142,.150,.156,.162,.162,.163,.161,.162,.150,.135,.122,.119],
 [.140,.145,.153,.161,.160,.166,.170,.169,.162,.157,.141,.127,.122],
 [.140,.147,.157,.167,.169,.175,.181,.183,.175,.161,.150,.134,.128],
 [.139,.146,.160,.174,.175,.181,.184,.186,.183,.167,.156,.139,.133],
 [.137,.144,.163,.170,.179,.184,.186,.188,.185,.173,.153,.143,.137],
 [.131,.139,.157,.165,.177,.184,.187,.188,.184,.173,.156,.147,.140],
 [.119,.126,.141,.149,.170,.183,.188,.190,.186,.174,.158,.146,.128],
 [.093,.098,.110,.136,.152,.178,.190,.194,.190,.178,.155,.140,.119],
 [.078,.083,.092,.111,.129,.172,.190,.196,.190,.163,.150,.120,.110],
 [.074,.075,.079,.086,.104,.128,.160,.168,.158,.141,.130,.104,.099],
 [.076,.077,.077,.078,.082,.095,.109,.114,.116,.114,.096,.087,.084]]
RS=RectBivariateSpline(YB,np.arange(0,181,15),RB,kx=2,ky=3,s=.00035);Z0=.022;K_=.165    # K_: metri di stoffa per radiante, un valore solo cosi' i disegni sul petto sono rettangoli veri
def rag(a,y):a=np.degrees(np.abs((np.asarray(a,float)+PI)%(2*PI)-PI));return RS.ev(np.clip(y,1.,1.44),a)
def cus(d,h,rb=.022):t=np.clip(-np.asarray(d,float)/rb,0,1);return h*np.sqrt(np.maximum(0,1-(1-t)**2))          # cuscino: spessore h, spigolo tondo largo rb
def gobba(sb,y,h=.017):return h*np.exp(-(sb/.17)**4)*sst(1.13,1.27,y)           # posto per le scapole quando ci si china
def lato(a):a=(np.asarray(a,float)+PI)%(2*PI)-PI;return np.abs(a)*K_,(PI-np.abs(a))*K_,np.sign(a)
O=np.array(OSSO['torace'])
def punto(H,a,y,e=0.):r=rag(a,y)+H(a,y)+e;return np.stack([r*np.sin(a),np.broadcast_to(y,np.shape(r))+0*r,Z0+r*np.cos(a)],-1)-O
def telaio(H,a,y,e=0.):
    """piano appoggiato al giubbotto nel punto (a,y): X verso la sinistra di chi lo indossa, Y in su, Z fuori"""
    d=.004;p=punto(H,np.float64(a),np.float64(y),e);X=punto(H,a+d/K_,y,e)-punto(H,a-d/K_,y,e);Y=punto(H,a,y+d,e)-punto(H,a,y-d,e);return Piano(p,X,Y)
def salsicciotto(n,C,Nn,w,h,mat,k=16,e=.55,N=None):
    """fascia imbottita lungo una curva: larga w, spessa h, spigoli tondi"""
    C=np.asarray(C,float);Nn=nor(np.asarray(Nn,float));m=N or len(C);t0=np.linspace(0,1,len(C));C2=curva(C,m) if N else C;t1=np.linspace(0,1,len(C2));Nn=nor(np.stack([np.interp(t1,t0,Nn[:,j]) for j in range(3)],1));T_=nor(np.gradient(C2,axis=0));B=nor(np.cross(T_,Nn));Nn=np.cross(B,T_);w=np.interp(t1,np.linspace(0,1,np.size(w)),np.ravel(w)) if np.size(w)>1 else np.full(len(C2),w);a=np.arange(k)/k*2*PI;c,s=np.cos(a),np.sin(a);cx,sx=np.sign(c)*np.abs(c)**e,np.sign(s)*np.abs(s)**.8
    ar_(n,loft(np.stack([C2+B*(w/2*x)[:,None]+Nn*(h/2*y) for x,y in zip(cx,sx)],1),None,(1,1)),mat,ang=60)
def cinghia(n,H,A,Y,w=.038,e=.0015,mat='fettnera',m=40,sp=.0022):
    """nastro di fettuccia steso sul giubbotto fra gli angoli A[0]..A[1] alla quota Y (numero o funzione)"""
    a=np.linspace(A[0],A[1],m);y=np.full(m,Y) if np.isscalar(Y) else Y(a);C=punto(H,a,y,e);U_=punto(H,a,y+.012,e)-punto(H,a,y-.012,e);T_=np.gradient(C,axis=0);Nn=nor(np.cross(U_,T_));Nn*=np.sign((Nn*(C-np.array((0,0,Z0))+O*0)).sum(1)).mean()
    ar_(n,nastro(C,Nn,np.full(m,w),np.full(m,sp)),mat,ang=50)
def fibbia(n,pi,s=1.,mat='nero'):
    """fibbia a sgancio: due corpi, due denti che si vedono dalle finestre"""
    prisma(n,pi,rett(.030*s,.021*s,.006*s,4),.0085*s,mat,0,0,0,.003*s);prisma(n,pi,rett(.012*s,.017*s,.004*s,3),.011*s,mat,-.004*s,0,0,.002*s)
    for k in(1,-1):box(n,pi.p(.010*s,k*.0165*s,.0055*s),(.013*s,.0042*s,.0035*s),'plastica',.002*s,1,pi.A)
    box(n,pi.p(.033*s,0,.004*s),(.004*s,.0215*s,.0042*s),mat,.002*s,1,pi.A)
stp=lambda capo,f,hx,hy,nome,nx,ny,ris:stampa(f,hx,hy,nome,nx,ny,ris*3.4,n='dec_'+capo)     # scritte: un pezzo per ogni capo, perche' ognuno sta su un osso diverso
G='giub'
# ========== GIUBBOTTO: davanti due pannelli imbottiti divisi dalla lampo, dietro uno, fianchi in rete con le cinghie
FR=[(.011,1.052),(.166,1.052),(.176,1.11),(.163,1.19),(.160,1.245),(.172,1.300),(.170,1.342),(.094,1.342),(.066,1.300),(.011,1.250)]
BK=[(-.166,1.056),(.166,1.056),(.174,1.12),(.158,1.20),(.156,1.285),(.166,1.356),(.072,1.356),(.040,1.340),(-.040,1.340),(-.072,1.356),(-.166,1.356),(-.156,1.285),(-.158,1.20),(-.174,1.12)]
def smussa(C,r=.016):
    """arrotonda gli angoli di una sagoma qualsiasi, rientranze comprese: ogni angolo diventa un archetto che parte a distanza r (o a meta' lato)"""
    C=np.asarray(C,float);o=[]
    for i in range(len(C)):
        a,b,c=C[i-1],C[i],C[(i+1)%len(C)];p=b+(a-b)*min(.5,r/np.linalg.norm(a-b));q=b+(c-b)*min(.5,r/np.linalg.norm(c-b));o+=[(1-k)**2*p+2*k*(1-k)*b+k*k*q for k in np.linspace(0,1,6)]
    return np.array(o)
def dsag(u,v,C):
    """distanza con segno da una sagoma qualsiasi (dentro negativa): conta gli attraversamenti, quindi regge anche gli scolli, che dpoli non sa fare"""
    u,v=np.asarray(u,float),np.asarray(v,float);d=np.full(u.shape,1e9);s=np.zeros(u.shape,bool)
    for i in range(len(C)):
        a,b=C[i],C[(i+1)%len(C)];ex,ey=b-a;px,py=u-a[0],v-a[1];t=np.clip((px*ex+py*ey)/(ex*ex+ey*ey+1e-18),0,1);d=np.minimum(d,np.hypot(px-ex*t,py-ey*t));k=(a[1]>v)!=(b[1]>v);s^=k&(u<ex*(v-a[1])/(ey if abs(ey)>1e-12 else 1e-12)+a[0])
    return np.where(s,-d,d)
FR,BK=smussa(FR),smussa(BK)
def dfr(sf,y):return dsag(sf,y,FR)
def dbk(sb,y):return dsag(sb,y,BK)
def Hg(a,y):
    a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float));sf,sb,s=lato(a);sh=a.shape;f=lambda F,*q:F(*[np.ravel(v) for v in q]).reshape(sh);h=.009+0*a
    d=f(dfr,sf,y);h=h+cus(d,.033)-.013*np.exp(-((y-1.196)/.0055)**2)*(d<-.004)
    d2=f(dbk,sb,y);h=h+gobba(sb,y)+cus(d2,.026)-.010*np.exp(-((y-1.150)/.0055)**2)*(d2<-.004)
    # tasca in basso a destra con la patta, taschino sopra la lampo a sinistra
    t=f(drett,sf*(s<0)+9*(s>=0),y,.092,1.103,.062,.040,.010);h=h+cus(t,.013,.008);p=f(drett,sf*(s<0)+9*(s>=0),y,.092,1.137,.065,.013,.005);h=h+cus(p,.0045,.004)
    t=f(drett,sf*(s>0)+9*(s<=0),y,.090,1.100,.056,.036,.010);h=h+cus(t,.009,.008);return h
na,ny=(96,30) if VEL else (150,46);aa=np.linspace(-PI,PI,na+1);yy=np.linspace(1.04,1.366,ny+1);A,Y=np.meshgrid(aa,yy,indexing='ij')
p=Pelle(punto(Hg,A,Y),sp=.008,mat='giubba',chiusa=False);Pw=p.P+O;ang=np.arctan2(Pw[:,0],Pw[:,2]-Z0)
def coord():w=p.P+O;a=np.arctan2(w[:,0],w[:,2]-Z0);sf,sb,s=lato(a);return a,sf,sb,s,w[:,1]
a,sf,sb,s,y=coord();fi=smax(.004,np.abs(sf-.255)-.115,np.abs(y-1.118)-.066);lam=smax(.003,sf-.014,np.abs(y-1.152)-.099);tut=np.minimum(np.minimum(dfr(sf,y),dbk(sb,y)),np.minimum(fi,lam));dn=p.taglia(tut,None,'orlo');p.gr[dn]=1
a,sf,sb,s,y=coord();k=p.taglia(np.minimum(dfr(sf,y),dbk(sb,y)),p.gr==1);p.mt[(p.gr==1)&~k]=MI['cordnera']
# nastro rifrangente: fascia bassa tutto attorno ai pannelli, due bretelle davanti
for q in(1.079,):
    a,sf,sb,s,y=coord();b=p.taglia(np.abs(y-q)-.0135,p.gr==1);a,sf,sb,s,y=coord();b=p.taglia(np.minimum(dfr(sf,y),dbk(sb,y))+.004,b);p.mt[b]=MI['strisce']
a,sf,sb,s,y=coord();b=p.taglia(smax(.002,np.abs(sf-.133)-.013,1.262-y,y-1.330),p.gr==1);p.mt[b]=MI['strisce']
a,sf,sb,s,y=coord();b=p.taglia(np.where(s<0,drett(sf,y,.074,1.278,.036,.014,.004),9.),p.gr==1);p.mt[b]=MI['cordnera']                      # toppa del nome
a,sf,sb,s,y=coord();b=p.taglia(drett(sb,y,0,1.292,.104,.027,.005),p.gr==1);p.mt[b]=MI['strisce']                                          # toppa grande sulla schiena
a,sf,sb,s,y=coord();b=p.taglia(np.where(s<0,drett(sf,y,.092,1.137,.063,.011,.004),9.),p.gr==1);p.mt[b]=MI['giubba2']
p.esce(G,p.gr==1);p.esce(G,p.gr==1,dentro=True,mat='cordnera');p.cornice(G,'orlo',.009,.0045,'fettnera',passo=.014)
# lampo
z_=np.linspace(1.062,1.246,30);C=punto(Hg,np.zeros(30),z_,.0015);ar_(G,nastro(C,np.tile((0,.0,1.),(30,1)),np.full(30,.0075),np.full(30,.0022)),'nero',ang=40);q=telaio(Hg,0.,1.236,.004);box(G,q.p(0,0,.002),(.0042,.008,.0022),'acciaio',.0015,1,q.A);tubi(G,[q.p(0,-.006,.003),q.p(.002,-.016,.006),q.p(.001,-.030,.004)],.0016,'arancio',5,6)
# due cinghie davanti con fibbia, che girano sui fianchi e finiscono sulla schiena
for q in(1.158,1.232):
    for k in(1,-1):cinghia(G,Hg,(k*.012/K_,k*(PI-.150/K_)),(lambda q:lambda a:q+(-.030 if q>1.2 else .0)*sst(1.0,1.9,np.abs(a)))(q),.034)
    fibbia(G,telaio(Hg,.0,q,.0065),.92)
    for k in(1,-1):t=telaio(Hg,k*1.62,q-(.028 if q>1.2 else 0),.003);prisma(G,t,rett(.016,.020,.003,3),.004,'nero',0,0,0,.0015);box(G,t.p(0,0,.004),(.003,.019,.002),'plastica',.001,1,t.A)
# spallacci
for k in(1,-1):
    C=np.array([(k*.108,1.318,.150),(k*.104,1.362,.121),(k*.102,1.402,.086),(k*.102,1.438,.046),(k*.103,1.459,.004),(k*.104,1.452,-.049),(k*.107,1.410,-.103),(k*.110,1.345,-.135)]);N_=np.array([(k*.18,.30,1),(k*.15,.55,.85),(k*.12,.80,.60),(k*.10,.96,.30),(k*.08,1,-.02),(k*.08,.90,-.42),(k*.1,.5,-.85),(k*.15,.2,-1)]);salsicciotto(G,C-O,N_,.066,.021,'giubba',18,.5,26)
    # nastro rifrangente e cinghia sopra lo spallaccio
    Ns=nor(N_);C2=C+Ns*.0118;m=30;t0=np.linspace(0,1,8);t1=np.linspace(0,1,m);Cc=curva(C2-O,m);Nn=nor(np.stack([np.interp(t1,t0,Ns[:,j]) for j in range(3)],1));ar_(G,nastro(Cc,Nn,np.full(m,.030),np.full(m,.0014)),'strisce',ang=50)
# ---------- radio sul petto a sinistra, col microfono allo spallaccio e il cavo a spirale
q=telaio(Hg,.62,1.262,.001);prisma(G,q,rett(.0265,.040,.006,4),.030,'cordnera',0,0,0,.004);prisma(G,q,rett(.0225,.034,.005,4),.034,'plastica',0,.016,0,.003);box(G,q.p(0,.030,.0345),(.0135,.008,.0006),'schermo',.0004,1,q.A)
for i in range(3):box(G,q.p(-.010+.010*i,.013,.0345),(.0035,.0025,.0009),'tasto',.0006,1,q.A)
top=q.p(.012,.050,.016);tubi(G,[top,top+q.Y*.018,top+q.Y*.07+q.Z*.004,top+q.Y*.125+q.Z*.010],[.0062,.0050,.0042,.0030],'gomma',8,14);torn(G,[(.0062,0),(.0066,.010),(.0050,.012),(0,.012)],'arancio',q.p(-.010,.050,.016),(q.X,-q.Z,q.Y),12);cinghia_=q.p(0,-.004,.0315);box(G,cinghia_,(.0275,.006,.0014),'fettnera',.001,1,q.A)
M=np.array((.101,1.398,.101))-O;pm=Piano(M,(1,0,-.10),(0,.80,-.60));prisma(G,pm,rett(.0185,.026,.006,4),.021,'plastica',0,0,0,.004);
for i in range(4):box(G,pm.p(0,-.012+.005*i,.0212),(.010,.0011,.0008),'nero',.0004,1,pm.A)
torn(G,[(.0055,0),(.0055,.003),(0,.0036)],'arancio',pm.p(.0,.014,.020),pm.A,12)
A0=q.p(-.012,.048,.016);A1=pm.p(0,-.026,.010);C=curva([A0,A0+q.Y*.018+q.Z*.018,(A0+A1)/2+q.Z*.034+q.X*.016,A1-pm.Y*.022+q.Z*.012,A1],150);t=np.linspace(0,1,150);T_=nor(np.gradient(C,axis=0));B1=nor(np.cross(T_,(0,1,.3)));B2=np.cross(T_,B1);f=np.clip(np.minimum(t,1-t)*9,0,1)*.0052;w=t*2*PI*15;C=C+B1*(f*np.cos(w))[:,None]+B2*(f*np.sin(w))[:,None];tubi(G,C,.0017,'gomma',4)
# lampeggiante sullo spallaccio destro, fischietto, anello di acciaio al petto, coltello
M=np.array((-.101,1.400,.103))-O;pl=Piano(M,(1,0,.1),(0,.80,-.60));prisma(G,pl,rett(.013,.022,.005,4),.012,'nero',0,0,0,.003);torn(G,[(.0105,0),(.0105,.012),(.0075,.018),(0,.020)],'lente',pl.p(0,.004,.012),pl.A,14)
q=telaio(Hg,-.68,1.238,.004);C=[q.p(0,.012,.002),q.p(.004,-.004,.008),q.p(.010,-.020,.006)];tubi(G,C,.0014,'cima',4,8);box(G,q.p(.012,-.034,.006),(.0065,.0145,.0050),'arancio',.003,2,q.A);torn(G,[(.0066,-.0052),(.0066,.0052),(0,.0054)],'arancio',q.p(.016,-.042,.006),q.A,12)
q=telaio(Hg,.30,1.196,.006);anello(G,.0155,.0030,'acciaio',q.p(0,-.006,.006),(q.X,nor(q.Y+q.Z*.5),nor(q.Z-q.Y*.5)),26,8)
q=telaio(Hg,-.93,1.196,.003);prisma(G,q,rett(.013,.046,.005,4),.011,'nero',0,.0,0,.003);prisma(G,q,rett(.0085,.020,.004,4),.020,'arancio',0,.054,0,.003);box(G,q.p(0,.020,.012),(.0145,.0045,.0014),'fettnera',.001,1,q.A)
# scritte
stp('giub',lambda x,z:(lambda t:(t.o,t.Z))(telaio(Hg,-.074/K_+x/K_,1.278+z,.0016)),.031,.0085,'st|SOCCORSO|#f3f2ec|b',6,2,2400)
stp('giub',lambda x,z:(lambda t:(t.o,t.Z))(telaio(Hg,PI+x/K_,1.292+z,.0016)),.094,.0205,'st|SOCCORSO|#0c2a33|b',14,3,1500)
stp('giub',lambda x,z:(lambda t:(t.o,t.Z))(telaio(Hg,PI+x/K_,1.212+z,.0018)),.036,.036,'stE',6,6,2000)
# ========== GILE': una pettorina leggera ad alta visibilita', per chi lavora alla base
G='gile'
FG=[(.004,1.002),(.255,1.002),(.255,1.150),(.176,1.215),(.166,1.300),(.170,1.342),(.094,1.342),(.060,1.270),(.004,1.200)];BG=[(-.264,1.002),(.264,1.002),(.264,1.150),(.168,1.225),(.160,1.300),(.166,1.356),(.072,1.356),(.036,1.338),(-.036,1.338),(-.072,1.356),(-.166,1.356),(-.160,1.300),(-.168,1.225),(-.264,1.150)];FG,BG=smussa(FG,.014),smussa(BG,.014)
def Hl(a,y):
    a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float));sf,sb,s=lato(a);return .013+.0028*np.sin(a*9+y*31)*np.sin(y*44+a*5)*sst(1.30,1.10,y)+.004*sst(1.10,1.0,y)+gobba(sb,y,.019)
yl=np.linspace(.992,1.366,(24 if VEL else 34)+1);A,Y=np.meshgrid(np.linspace(-PI,PI,(72 if VEL else 104)+1),yl,indexing='ij');p=Pelle(punto(Hl,A,Y),sp=.003,mat='giubba')
a,sf,sb,s,y=coord();dn=p.taglia(np.minimum(dsag(sf,y,FG),dsag(sb,y,BG)),None,'orlo');p.gr[dn]=1
for q in(1.045,1.128):a,sf,sb,s,y=coord();b=p.taglia(np.abs(y-q)-.0215,p.gr==1);p.mt[b]=MI['giubba2'];a,sf,sb,s,y=coord();b=p.taglia(np.abs(y-q)-.0150,p.gr==1);p.mt[b]=MI['strisce']
a,sf,sb,s,y=coord();b=p.taglia(smax(.002,np.abs(np.where(np.abs(a)<PI/2,sf-.133,sb-.120))-.0150,1.150-y),p.gr==1);p.mt[b]=MI['strisce']
p.esce(G,p.gr==1);p.esce(G,p.gr==1,dentro=True,mat='giubba');p.cornice(G,'orlo',.006,.0022,'giubba2',passo=.016)
for k in(1,-1):
    C=np.array([(k*.108,1.326,.136),(k*.104,1.366,.108),(k*.102,1.404,.075),(k*.102,1.438,.038),(k*.103,1.455,.000),(k*.104,1.448,-.046),(k*.107,1.407,-.096),(k*.110,1.345,-.125)]);N_=np.array([(k*.18,.30,1),(k*.15,.55,.85),(k*.12,.80,.60),(k*.10,.96,.30),(k*.08,1,-.02),(k*.08,.90,-.42),(k*.1,.5,-.85),(k*.15,.2,-1)]);salsicciotto(G,C-O,N_,.074,.0050,'giubba',12,.35,22);Ns=nor(N_);m=26;t0=np.linspace(0,1,8);t1=np.linspace(0,1,m);Cc=curva(C+Ns*.0030-O,m);Nn=nor(np.stack([np.interp(t1,t0,Ns[:,j]) for j in range(3)],1));ar_(G,nastro(Cc,Nn,np.full(m,.030),np.full(m,.0010)),'strisce',ang=50)
z_=np.linspace(1.008,1.196,16);C=punto(Hl,np.zeros(16),z_,.0012);ar_(G,nastro(C,np.tile((0,0,1.),(16,1)),np.full(16,.010),np.full(16,.0016)),'giubba2',ang=40)
stp('gile',lambda x,z:(lambda t:(t.o,t.Z))(telaio(Hl,PI+x/K_,1.268+z,.0016)),.100,.0215,'st|SOCCORSO|#f3f2ec|b',14,3,1500)
stp('gile',lambda x,z:(lambda t:(t.o,t.Z))(telaio(Hl,.105/K_+x/K_,1.222+z,.0016)),.022,.022,'stE',4,4,2000)
# ========== CASCHI. Coordinate dall'osso della testa: fronte z .107, sommita' y .19, orecchie x .09
def guscio(n,rim,ay=.128,ax=.1085,zf=.127,zb=.117,yc=.084,e1=138,rilievo=None,sp=.011,mat='guscio'):
    ne,nb=(26,56) if VEL else (40,88);E=np.radians(np.linspace(0,e1,ne+1));B=np.linspace(-PI,PI,nb+1);E,B=np.meshgrid(E,B,indexing='ij');s=np.where(E<PI/2,np.sin(E),1-.30*(1-np.sin(E)));z=np.where(np.cos(B)>0,zf,zb);h=0*E if rilievo is None else rilievo(E,B)
    f=lambda k:np.stack([s*np.sin(B)*(ax+k),yc+np.cos(E)*(ay+k),-.003+s*np.cos(B)*(z+k)],-1);p=Pelle(f(h),sp=sp,mat=mat,chiusa=True);p.b=lambda:np.arctan2(p.x,p.z+.003);p.rim=lambda:interp(np.degrees(np.abs(p.b())),*rim)-p.y;return p,f
def sulguscio(f,ax=.1085,zf=.127,zb=.117,ay=.128,yc=.084):
    """punto e normale sul guscio dati altezza y e angolo b dal davanti, sporgenza k"""
    def g(b,y,k=0.):
        c=np.clip((y-yc)/(ay+k),-1,1);s=math.sqrt(max(0.,1-c*c));s=s if y>=yc else 1-.30*(1-s);z=zf if math.cos(b)>0 else zb;P=np.array((s*math.sin(b)*(ax+k),y,-.003+s*math.cos(b)*(z+k)));N=nor(np.array((s*math.sin(b)/ax,max(c,-.35)/ay,s*math.cos(b)/z)));return P,N
    return g
def sottogola(n,x=.099,y0=.040):
    for k in(1,-1):
        for C,w in(([(k*x,y0,.040),(k*.094,.012,.056),(k*.078,-.022,.078)],.013),([(k*(x-.002),y0-.022,-.030),(k*.094,-.004,.018),(k*.078,-.022,.078)],.012),([(k*.078,-.022,.078),(k*.052,-.046,.096),(k*.022,-.0585,.106),(0,-.0600,.108)],.015)):
            C=curva(C,14);ar_(n,nastro(C,nor(C*np.array((1,.15,1))),np.full(14,w),np.full(14,.0024)),'fettnera',ang=50)
    box(n,(0,-.0605,.1085),(.021,.0045,.0075),'imbott',.003,2);box(n,(.060,-.038,.092),(.010,.008,.0035),'nero',.002,1,(nor((.8,-.35,-.5)),nor((.35,.9,-.1)),nor((.5,-.1,.8))))
def cuffia(n,k,y=.050,z=.004,r=.036,mat='nero'):
    A=verso((k,-.06,.04));torn(n,[(r*.92,-.014),(r*1.06,-.008),(r*1.06,.002),(r*.98,.004)],'imbott',(k*.092,y,z),A,26);torn(n,[(r,.0),(r*1.03,.008),(r*.94,.018),(r*.62,.0225),(0,.0235)],mat,(k*.096,y,z),A,26);torn(n,[(r*.55,.021),(r*.52,.0255),(0,.0262)],'plastica',(k*.096,y,z),A,20)
def boccaglio(n,k=1):
    tubi(n,[(k*.112,.036,.022),(k*.112,.014,.060),(k*.088,-.006,.104),(k*.050,-.010,.132),(k*.020,-.008,.141)],[.0036,.0030,.0028,.0026,.0024],'nero',6,20);box(n,(k*.014,-.007,.1425),(.0095,.0065,.0062),'imbott',.004,2)
# ---------- casco da mare: guscio arancio con la striscia, bordo di gomma, visiera fume' alzata, cuffie, torcia
n='casco';RI=([0,35,58,78,95,120,150,180],[.110,.107,.086,.040,.016,.000,-.010,-.012])
def ril(E,B):x=np.sin(E)*np.sin(B)*.1085;return .0045*np.exp(-(x/.020)**4)*sst(R_(12),R_(30),E)*sst(R_(118),R_(92),E)+.0030*sst(.020,.028,np.abs(np.abs(B)-PI/2)*0+np.abs(x)*0)*0
p,fg=guscio(n,RI,rilievo=ril);gs=sulguscio(fg);d=p.taglia(p.rim(),None,'orlo');p.gr[d]=1
p.riga(p.x,.0165,'guscio2',sel=p.gr==1);p.riga(np.abs(p.x)-.0215,.0022,'nero',sel=p.gr==1)
for k in(1,-1):
    # feritoie e toppe rifrangenti sui fianchi
    for i in range(3):b=p.taglia(np.where(p.x*k>0,drett(p.z,p.y,-.030-.030*i,.150-.012*i,.011,.0032,.0030),9.),p.gr==1);p.mt[b]=MI['nero']
    b=p.taglia(np.where(p.x*k>0,drett(p.z+.25*(p.y-.1),p.y,-.012,.118,.026,.0085,.002),9.),p.gr==1);p.mt[b]=MI['strisce']
b=p.taglia(np.where(p.z<0,drett(p.x,p.y,0,.050,.030,.011,.003),9.),p.gr==1);p.mt[b]=MI['strisce']
p.esce(n,p.gr==1);p.esce(n,p.gr==1,dentro=True,mat='imbott');p.cornice(n,'orlo',.0125,.0042,'bordo',passo=.012)
# visiera alzata sopra la fronte: una lama curva staccata dal guscio, coi suoi bracci e i perni
bb=np.linspace(-R_(66),R_(66),33);yy_=np.linspace(.112,.176,11);V_=np.array([[gs(b,y,.0150+.004*math.sin((y-.112)/.064*PI))[0] for y in yy_] for b in bb]);p=Pelle(V_,sp=.0024,mat='visiera');bv=np.arctan2(p.x,p.z+.003);dn=p.taglia(drett(bv*.125,p.y,0,.144,.128,.0255,.018),None,'vis');p.esce(n,dn);p.esce(n,dn,dentro=True,mat='visiera');p.cornice(n,'vis',.0050,.0024,'nero',passo=.012)
for k in(1,-1):
    P0,N0=gs(k*R_(82),.098,.006);torn(n,[(.0135,-.004),(.0135,.005),(.0105,.008),(0,.0088)],'nero',P0,verso(N0),18);torn(n,[(.0052,.008),(.0048,.0100),(0,.0102)],'acciaio',P0,verso(N0),10);C=np.array([gs(k*R_(b),y,.0165)[0] for b,y in((82,.098),(72,.112),(60,.132))]);salsicciotto(n,C,[gs(k*R_(b),y)[1] for b,y in((82,.098),(72,.112),(60,.132))],.015,.0045,'nero',8,.4,8);cuffia(n,k)
    # guida laterale con le viti
    C=np.array([gs(k*R_(b),y,.004)[0] for b,y in((70,.083),(85,.080),(105,.078),(125,.078))]);N_=[gs(k*R_(b),y)[1] for b,y in((70,.083),(85,.080),(105,.078),(125,.078))];salsicciotto(n,C,N_,.012,.0075,'nero',10,.35,18);viti(n,[gs(k*R_(b),.078,.0085)[0] for b in(100,120)],'acciaio',.0028,verso(gs(k*R_(110),.078)[1]))
boccaglio(n,1);sottogola(n)
torn(n,[(0,-.032),(.0085,-.032),(.0092,-.026),(.0092,.020),(.0118,.026),(.0118,.036),(.0100,.037)],'nero',(-.1245,.090,.030),((1,0,0),(0,1,0),(0,0,1)),18);torn(n,[(.0100,.034),(0,.0345)],'luce',(-.1245,.090,.030),((1,0,0),(0,1,0),(0,0,1)),16);box(n,(-.1175,.084,.026),(.006,.006,.012),'plastica',.002,1)
for k in(1,-1):stp('casco',lambda x,z,k=k:(lambda q:(q[0],q[1]))(gs(k*(R_(118)-0*x)-x/.115,.142+z,.0011)),.0165,.0165,'stE',4,4,2600)
# ---------- casco da volo: guscio piu' largo che ingloba le cuffie, visiera scura abbassata sugli occhi
n='cascop';RI2=([0,40,62,80,100,125,150,180],[.112,.104,.060,-.004,-.016,-.010,-.006,-.006])
def ril2(E,B):b=np.abs(B);e=np.degrees(E);return .010*np.exp(-((np.degrees(b)-92)/22)**4)*np.exp(-((e-103)/26)**4)
p,fg=guscio(n,RI2,ay=.132,ax=.1125,zf=.131,zb=.121,rilievo=ril2);gp=sulguscio(fg,.1125,.131,.121,.132);d=p.taglia(p.rim(),None,'orlo');p.gr[d]=1
p.dipingi(np.where(p.z+.02<.6*np.abs(p.x)-.02,-1.,1.)*0+np.abs(p.x)-.030,'guscio2',p.gr==1);p.riga(np.abs(p.x)-.034,.0022,'nero',sel=p.gr==1)
for k in(1,-1):b=p.taglia(np.where(p.x*k>0,drett(p.z,p.y,-.048,.128,.030,.0085,.002),9.),p.gr==1);p.mt[b]=MI['strisce']
p.esce(n,p.gr==1);p.esce(n,p.gr==1,dentro=True,mat='imbott');p.cornice(n,'orlo',.0130,.0044,'bordo',passo=.012)
bb=np.linspace(-R_(84),R_(84),41);yy_=np.linspace(.030,.132,13);V_=np.array([[(math.sin(b)*(.119+.004*math.sin((y-.03)/.1*PI)),y,-.003+math.cos(b)*(.150-.20*max(0,.075-y)-.10*max(0,y-.095)))for y in yy_] for b in bb]);p=Pelle(V_,sp=.0026,mat='visiera');bv=np.arctan2(p.x,p.z+.003);f=smax(.006,p.y-.126,np.abs(bv)-R_(78),interp(np.degrees(np.abs(bv)),[0,8,18,34,60,84],[.060,.052,.040,.036,.050,.076])-p.y);dn=p.taglia(f,None,'vis');p.esce(n,dn);p.esce(n,dn,dentro=True,mat='visiera');p.cornice(n,'vis',.0042,.0020,'nero',passo=.012)
bb=np.linspace(-R_(80),R_(80),41);yy_=np.linspace(.112,.178,9);V_=np.array([[gp(b,y,.018-.010*sst(.140,.178,y))[0] for y in yy_] for b in bb]);p=Pelle(V_,sp=.006,mat='guscio');bv=np.arctan2(p.x,p.z+.003);dn=p.taglia(drett(bv*.13,p.y,0,.142,.172,.026,.018),None,'vis');p.gr[dn]=1;p.riga(p.y-.126,.0030,'guscio2',sel=p.gr==1);p.esce(n,p.gr==1);p.cornice(n,'vis',.0050,.0024,'nero',passo=.014)
for k in(1,-1):P0,N0=gp(k*R_(80),.100,.018);torn(n,[(.0150,-.008),(.0150,.004),(.0115,.0075),(0,.0082)],'nero',P0,verso(N0),18);torn(n,[(.030,0),(.030,.006),(.022,.010),(0,.0108)],'nero',(k*.1235,.046,.0),verso((k,-.05,.03)),24)
box(n,(0,.176,.114),(.016,.010,.007),'nero',.004,2,rx(-.75));boccaglio(n,1);sottogola(n,.101,.030)
for k in(1,-1):stp('cascop',lambda x,z,k=k:(lambda q:(q[0],q[1]))(gp(k*R_(128)-x/.115,.160+z,.0011)),.0165,.0165,'stE',4,4,2600)
# ========== STIVALI: piede (osso pie) e gambale (osso gam). Gomma nera, suola gialla, pieghe alla caviglia
O=np.array(OSSO['pie']);Rp=R_(11.5);cr,sr=math.cos(Rp),math.sin(Rp);ruo=lambda P:np.stack([P[...,0]*cr+P[...,2]*sr-.004,P[...,1],P[...,2]*cr-P[...,0]*sr],-1)
ZS=[-.084,-.076,-.055,-.020,.020,.060,.100,.140,.170,.188,.196];WS=[.016,.029,.0365,.0385,.0385,.0420,.0475,.0490,.0420,.026,.010];TS=[.060,.095,.128,.140,.128,.104,.084,.072,.060,.046,.034]
zz=np.linspace(-.084,.196,18 if VEL else 30);w=interp(zz,ZS,WS);t=interp(zz,ZS,TS);k=20 if VEL else 28;ph=np.linspace(-PI/2,1.5*PI,k,False)
def sez(w,b,t,e=.72):c,s=np.cos(ph),np.sin(ph);return np.stack([w[:,None]*np.sign(c)*np.abs(c)**e,b+(t[:,None]-b)*(.5+.5*np.sign(s)*np.abs(s)**(e+.15)),np.repeat(zz[:,None],k,1)],-1)
S=sez(w,.012,t);S[...,1]-=O[1];ar_('stiv',loft(ruo(S),None,(1,1)),'gomma',ang=70)
for y0,y1,g,m in((0,.013,.0045,'suola'),(.013,.0195,.0036,'suola2')):C=np.r_[np.c_[w+g,zz],np.c_[-(w+g),zz][::-1]];C[:,1]+=np.sign(C[:,1]-.05)*g*.6;S=np.stack([np.stack([C[:,0],np.full(len(C),y-O[1]),C[:,1]],-1) for y in(y0,y1)],0);S=np.stack([S[0],S[1]],0);ar_('stiv',loft(ruo(S),None,(1,1)),m,ang=40)
C=[ruo(np.array((x,y-O[1],z))) for x,y,z in((-.030,.050,.150),(-.018,.066,.168),(.0,.070,.174),(.018,.066,.168),(.030,.050,.150))];tubi('stiv',C,.0028,'gomma',6,14)
O=np.array(OSSO['gam']);yy_=np.linspace(.075,.335,(16 if VEL else 30));t=(.4676-yy_)/(.4676-.0848);cx=.0437*t;cz=-.0187*t-.010*sst(.12,.24,yy_)*sst(.36,.26,yy_);rx_=interp(yy_,[.075,.10,.14,.20,.26,.30,.335],[.043,.045,.047,.055,.062,.0645,.066]);rz_=interp(yy_,[.075,.10,.14,.20,.26,.30,.335],[.050,.053,.053,.060,.068,.070,.071]);k=22 if VEL else 32;ph=np.linspace(0,2*PI,k,False)
pg=lambda y:.0026*np.sin((y-.10)*150)*sst(.085,.11,y)*sst(.205,.150,y);S=np.stack([np.stack([cx+(rx_+pg(yy_+.006*math.sin(a*2)))*math.cos(a),yy_-O[1],cz+(rz_+pg(yy_+.006*math.sin(a*2))*1.3)*math.sin(a)],-1) for a in ph],1);ar_('gamb',loft(S,None,(0,0)),'gomma',ang=70)
i=len(yy_)-1;C=np.stack([cx[i]+(rx_[i]+.001)*np.cos(np.linspace(0,2*PI,33)),np.full(33,yy_[i]-O[1]),cz[i]+(rz_[i]+.001)*np.sin(np.linspace(0,2*PI,33))],-1);tubi('gamb',C,.0042,'gomma',7)
for yb,h in((.245,.012),):
    j=np.interp(yb,yy_,np.arange(len(yy_)));f=lambda v:np.interp(j,np.arange(len(yy_)),v);a=np.linspace(0,2*PI,37);ar_('gamb',maglia(np.stack([np.stack([f(cx)+(f(rx_)+.0016+e)*np.cos(a),np.full(37,yb+q-O[1]),f(cz)+(f(rz_)+.0016+e)*np.sin(a)],-1) for q,e in((h,.0010),(-h,-.0012))],1),inv=False),'strisce',ang=60)
# ---------- ginocchiera sull'osso gam: guscio di gomma a tre scaglie
bb=np.linspace(-R_(62),R_(62),19);yy_=np.linspace(-.066,.070,23);A,Y=np.meshgrid(bb,yy_,indexing='ij');d=dpoli((A*.085).ravel(),Y.ravel(),[(-.040,-.060),(.040,-.060),(.062,-.010),(.055,.052),(.028,.066),(-.028,.066),(-.055,.052),(-.062,-.010)],.018).reshape(A.shape);h=cus(d,.012,.016)-.004*np.exp(-((Y-.022)/.004)**2)*(d<-.006)-.004*np.exp(-((Y+.024)/.004)**2)*(d<-.006);r=.083+h;p=Pelle(np.stack([.002+r*np.sin(A),Y,.008+r*np.cos(A)*(1.06-1.1*np.maximum(0,Y-.02)*0)],-1),sp=.004,mat='gomma');dn=p.taglia(np.r_[d.ravel()],None,'o');p.esce('gino',dn);p.cornice('gino','o',.0060,.0028,'fettnera',passo=.012)
# ========== CINTURA con fibbia, anelli, borsello, coltello (osso bacino) e COSCIALI (osso cos)
O=np.array(OSSO['bacino'])
def Hc(a,y):return .013+0*np.asarray(a,float)
def pcint(a,y,e=0.):r=rag(a,1.0)+.013+e;return np.stack([r*np.sin(a),np.broadcast_to(y,np.shape(r))+0*r,Z0+r*np.cos(a)],-1)-O
n='cint';a=np.linspace(-PI,PI,65);C=pcint(a,.985);ar_(n,nastro(C,nor(C*np.array((1,0,1))),np.full(65,.046),np.full(65,.0032)),'fettnera',ang=50)
def tc(a,y=.985,e=.004):d=.02;p=pcint(np.float64(a),y,e);X=pcint(a+d,y,e)-pcint(a-d,y,e);return Piano(p,X,(0,1,0))
fibbia(n,tc(0.,.985,.004),1.18)
for k in(1,-1):q=tc(k*.62);anello(n,.0115,.0024,'acciaio',q.p(0,-.012,.005),(q.X,nor(q.Y+q.Z*.35),nor(q.Z-q.Y*.35)),26,8);box(n,q.p(0,.004,.002),(.010,.022,.0024),'fettnera',.001,1,q.A)
q=tc(.62);C=[q.p(.0,-.022,.008),q.p(.009,-.029,.010),q.p(.0105,-.050,.011),q.p(.003,-.064,.011),q.p(-.007,-.056,.011),q.p(-.008,-.035,.010),q.p(.0,-.022,.008)];tubi(n,C,.0027,'acciaio',8,34);torn(n,[(.0042,-.008),(.0046,-.0065),(.0046,.0065),(.0042,.008)],'arancio',q.p(.0100,-.042,.0105),(q.X,-q.Z,q.Y),12)
q=tc(1.95,.968,.004);prisma(n,q,rett(.052,.052,.012,5),.040,'cordnera',0,0,0,.010);prisma(n,q,rett(.054,.020,.008,4),.044,'giubba2',0,.032,0,.004);box(n,q.p(0,.018,.044),(.012,.010,.002),'nero',.001,1,q.A)
q=tc(-1.75,.950,.004);prisma(n,q,rett(.016,.070,.006,4),.014,'nero',0,0,0,.004);prisma(n,q,rett(.011,.026,.005,4),.024,'arancio',0,.090,0,.004)
O=np.array(OSSO['cos'])
def pcos(a,y,e=0.):t=(y-.70)/.10;return np.stack([.104+.004*t+(.100+.004*t+e)*np.sin(a),np.full(np.shape(a),y)+.030*np.sin(np.asarray(a)-.3)*1.,.017+(.111+e)*np.cos(a)],-1)-O
n='cosc';a=np.linspace(-PI,PI,57);C=pcos(a,.735,.002);ar_(n,nastro(C,nor((C+O-np.array((.104,0,.017)))*np.array((1,0,1))),np.full(57,.046),np.full(57,.0034)),'fettnera',ang=50);p0=pcos(np.float64(.55),.735,.005);X=pcos(np.float64(.60),.735,.005)-pcos(np.float64(.50),.735,.005);fibbia(n,Piano(p0,X,(0,1,0)),.95)
# ========== CAPELLI DELLA DONNA: fascia sull'attaccatura e coda col suo elastico. Misurati sul corpo di donna, origine sul SUO osso della testa: non vanno stretti
TD=np.array((0,1.4653,.0446))
DF=[-.018,-.012,-.006,0,.006,.012,.018];RF=[[.0936,.0934,.0908,.0862,.0874,.0885,.0885,.0905,.0981,.1009,.1044,.1059,.1063],[.0920,.0919,.0891,.0853,.0878,.0882,.0884,.0908,.0979,.1013,.1050,.1064,.1075],[.0898,.0895,.0876,.0851,.0881,.0882,.0884,.0910,.0981,.1020,.1049,.1071,.1076],
 [.0893,.0889,.0873,.0852,.0878,.0878,.0888,.0918,.0978,.1017,.1048,.1066,.1077],[.0890,.0886,.0872,.0852,.0865,.0867,.0888,.0926,.0976,.1018,.1040,.1059,.1069],[.0877,.0870,.0861,.0845,.0851,.0847,.0878,.0929,.0973,.1017,.1038,.1050,.1056],[.0860,.0854,.0839,.0835,.0832,.0830,.0867,.0915,.0958,.1012,.1032,.1041,.1049]]
rf=RectBivariateSpline(DF,np.arange(0,181,15),RF,kx=2,ky=3,s=.000022);n='fascia';m=65 if VEL else 97;a=np.linspace(-PI,PI,m);g=np.degrees(np.abs(a))
def yfa(z):return 1.560+(z+.06)/.19*.040
def pfa(dy,e):r=rf.ev(np.full(m,dy),g)+.0010+e;z=.045+r*np.cos(a);return np.stack([r*np.sin(a),yfa(z)+dy,z],-1)-TD
hf=np.linspace(-.0160,.0160,9);sp=.0030*(1-np.abs(hf/.0160)**5)+.0003;S=np.stack([pfa(d,-.0012) for d in hf[::-1]]+[pfa(d,e) for d,e in zip(hf,sp)],1);ar_(n,loft(S,None,(1,1)),'fascia',ang=60)
for k in(1,-1):ar_(n,loft(np.stack([pfa(k*.0110+d,.0028*(1-abs((k*.0110+d)/.0160)**5)+.0003+e) for d,e in((-.0010,.0),(-.0008,.0007),(.0008,.0007),(.0010,.0))],1),None,(1,1)),'strisce',ang=60)
n='coda';M=26 if VEL else 44;K=36 if VEL else 72;C=curva(np.array([(0,1.572,-.046),(0,1.578,-.070),(0,1.574,-.092),(0,1.548,-.112),(0,1.502,-.121),(0,1.452,-.116),(.004,1.400,-.103),(.006,1.372,-.096)]),M)-TD
l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];q=l/l[-1];rr=interp(q,[0,.08,.15,.27,.45,.66,.85,1.],[.0150,.0128,.0110,.0195,.0232,.0212,.0140,.0028]);X_,Y_,_t=assi(C,(1,0,0));ph=np.linspace(0,2*PI,K,False)
rng=np.random.default_rng(5);fa=rng.uniform(0,2*PI,4);S=np.zeros((M,K,3))
for i in range(M):
    tw=ph+1.1*q[i];e=1+(.085*np.sin(6*tw+fa[0])+.055*np.sin(11*tw+fa[1]+q[i]*2)+.040*np.sin(19*tw+fa[2]-q[i]*3))*sst(.10,.24,q[i])+.05*math.sin(q[i]*9)*np.sin(2*tw);R_i=rr[i]*e;S[i]=C[i]+X_[i]*(R_i*np.cos(ph)*1.12)[:,None]+Y_[i]*(R_i*np.sin(ph)*.88)[:,None]
ar_(n,loft(S,None,(1,1)),'chioma',ang=75)
for j,(a0,b0,rc) in enumerate(((.7,.0,.0030),(2.3,.10,.0026),(3.9,-.06,.0028),(5.4,.04,.0024))):   # quattro ciocche che sfuggono alla coda
    s0=np.linspace(.20,.99-.05*j,16);i0=s0*(M-1);w=np.stack([np.interp(i0,np.arange(M),C[:,d]) for d in range(3)],1);xx=np.stack([np.interp(i0,np.arange(M),X_[:,d]) for d in range(3)],1);yy=np.stack([np.interp(i0,np.arange(M),Y_[:,d]) for d in range(3)],1);rk=np.interp(i0,np.arange(M),rr);b_=a0+1.3*s0+b0
    tubi(n,w+xx*((rk*1.10+.0012)*np.cos(b_))[:,None]+yy*((rk*.92+.0012)*np.sin(b_))[:,None],np.linspace(rc,.0007,16),'chioma',7)
i=int(round(.115*(M-1)));_a=(X_[i],Y_[i],nor(C[i+1]-C[i-1]))
for k in(-1,0,1):anello(n,.0132,.0030,'fascia',C[i]+_a[2]*k*.0044,_a,28,7)
Q=dict(fascia=(.6,.35),coda=(.8,.3),giub=(.54,.13),gile=(.60,.2),casco=(.58,.16),cascop=(.58,.16),stiv=(1.,.3),gamb=(1.,.3),gino=(.9,.3),cint=(1.,.25),cosc=(1.,.4),dec_giub=(1.,.5),dec_gile=(1.,.5),dec_casco=(1.,.5),dec_cascop=(1.,.5))
FE=fogli(FOGE,QUAE,2048)
scrivi('equipaggio.json',Q,dict(fe=FE,osso={k:list(v) for k,v in OSSO.items()}),dist=.10)
