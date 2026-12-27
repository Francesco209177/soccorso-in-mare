"""La moto d'acqua di soccorso «Guizzo» M-03 con la sua barella galleggiante a rimorchio. Disegno inventato, tutto per formule. Scrive motoacqua.json.
La carena segue la formula di index.src.html con i numeri HU scalati KX KY KZ OY: il gioco li legge dal file (J.hu, J.k) e il mare la buca con le stesse misure.
uso: python motoacqua3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='bianco arancio petrolio scafo fondo giunto gomma nero acciaio allu grigio cuscino schermo tasto cinghia rosso verde lente antis luce giallo telo plastica cima vetro dec qua qual quas crosta cucito chiaro led inox scuro strisce tubo coperta fume ottone'.split()
exec(open(QUI+'/mezzi_kit.py').read());exec(open(QUI+'/interni_kit.py').read())
B='bar';DT='det';SL='sli';SCH=[]
HU=dict(b0=8.75,b1=2.45,be=.85,wd=3.3,ps=.84,e0=.50,e1=.92,pf=2.3,s1=1.15,se=1.9);HL,KE=11,-1.9
KX,KY,KZ,OY=.188,.158,.159,.04
zBow=lambda y:HU['b0']+HU['b1']*np.clip((y-KE)/5.8,0,1)**HU['be'];sheer_=lambda t:1.65+HU['s1']*np.clip((t-.35)/.65,0,1)**HU['se']+.3*(1-t)**2
def halfW(t,y):v=np.clip((y-KE)/(sheer_(t)-KE),0,1);b=np.clip((t-.45)/.55,0,1);return HU['wd']*(HU['ps']+(1-HU['ps'])*sst(0,.35,t))*np.maximum(0,1-b**HU['pf'])**.75*v**(HU['e0']+(HU['e1']-HU['e0'])*b**1.3)
Yk=lambda y:(y-OY)/KY
def fianco(t,y,s=1,e=0.):Y=Yk(np.asarray(y,float));t=np.asarray(t,float);return np.stack([s*(halfW(t,Y)*KX+e),np.broadcast_to(y,np.broadcast(Y,t).shape)+0*t,(-HL+(zBow(Y)+HL)*t)*KZ],-1)
orlo=lambda t:sheer_(np.asarray(t,float))*KY+OY;KEEL=KE*KY+OY
def tz(z,y):Y=Yk(y);return np.clip((z/KZ+HL)/(zBow(Y)+HL),0,1)
def larg(z,y):return float(halfW(tz(z,y),Yk(y))*KX)
ZP=-HL*KZ
def volta(q,ref):
    P,F,u=q;f=F[len(F)//2];g=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);return q if g@np.asarray(ref,float)>0 else (P,[h[::-1] for h in F],u)
# ---------- carena: bianca sopra, scura sotto
Tt=np.r_[np.linspace(0,.5,20 if VEL else 30,False),np.linspace(.5,.93,24 if VEL else 40,False),np.linspace(.93,1,12)];nv=14 if VEL else 22;vv=np.linspace(0,1,nv)**1.15
for s in(1,-1):
    G=np.stack([fianco(Tt,KEEL+.001+(orlo(Tt)-KEEL-.001)*v,s) for v in vv],1);p=Pelle(G,sp=.012,mat='bianco')
    if np.sign((p.N[:,0]*s).sum())<0:p.N=-p.N;p.T=p.T[:,::-1]
    p.dipingi(p.y-.035-.05*sst(.6,1.6,p.z),'grigio');p.riga(p.y-.075-.05*sst(.6,1.6,p.z),.014,'arancio');p.esce(B,p.gr==0)
    t=np.linspace(.02,.80,50);P=fianco(t,-.10+.16*sst(.45,1,t),s,.0);k=np.r_[np.ones(38),np.linspace(1,.05,12)];S=np.stack([np.stack([P[:,0]+s*a*.022*k,P[:,1]+b*k,P[:,2]],-1) for a,b in((-.4,.022),(.85,.004),(1.,-.004),(.9,-.008),(-.4,-.010))],1);ar_(B,loft(S,None,(1,1)),'grigio',ang=32)     # pattino
    t=np.linspace(.03,.30,16);P=fianco(t,.13,s,.0);S=np.stack([np.stack([P[:,0]+s*a,P[:,1]+b,P[:,2]],-1) for a,b in((-.01,.05),(.040,.04),(.052,.0),(.040,-.045),(-.01,-.05))],1);ar_(B,loft(S,None,(1,1)),'nero',ang=40)                              # aletta laterale di poppa
r=[]
for y in np.linspace(KEEL+.002,float(orlo(0)),12):w=float(halfW(0.,Yk(y))*KX);r.append([(x*w,y,ZP) for x in np.linspace(-1,1,15)])
q=Pelle(np.array(r),mat='bianco');q.N[:]=(0,0,-1);q.T=q.T if np.cross(q.P[q.T[0,1]]-q.P[q.T[0,0]],q.P[q.T[0,2]]-q.P[q.T[0,0]])[2]<0 else q.T[:,::-1];q.dipingi(q.y-.035,'grigio');q.esce(B,q.gr==0)
tubi(B,[(0,KEEL-.004,z) for z in np.linspace(ZP+.04,.7,12)]+[(0,-.17,1.15),(0,.02,1.50),(0,.26,1.69)],.010,'grigio',8)
# idrogetto: ugello, piastra e deflettore della retromarcia
torn(B,[(.085,0),(.085,.05),(.072,.13),(.060,.15),(.052,.15),(.052,.02),(0,.02)],'nero',(0,-.07,ZP+.01),((1,0,0),(0,1,0),(0,0,-1)),20,40,(0,0));box(B,(0,-.185,ZP-.05),(.13,.008,.07),'nero',.004);box(B,(0,.03,ZP-.07),(.10,.012,.07),'nero',.006)
for x in(-.30,.30):anello(DT,.020,.006,'inox',(x,.23,ZP-.012),((1,0,0),(0,1,0),(0,0,1)),12,5);torn(DT,[(.020,0),(.020,.006),(0,.006)],'inox',(x,.23,ZP-.001),((1,0,0),(0,1,0),(0,0,-1)),10,40,(0,0))
# ---------- coperta chiusa: bordo, piattaforma di poppa, pozzetti dei piedi, sella, cofano
zs_=lambda t:(-HL+(zBow(sheer_(t))+HL)*t)*KZ;ws_=lambda t:halfW(t,sheer_(t))*KX
from scipy.interpolate import PchipInterpolator

# Il muso ha un dorso centrale stretto, due spalle e un canale per lato.
# Le sezioni si chiudono esattamente sul bottazzo.
profilo_muso=PchipInterpolator(
    [.10,.40,.66,.92,1.18,1.37,1.56,1.76],
    [[.32,.19,.05],[.394,.24,.14],[.417,.30,.17],[.382,.34,.155],
     [.303,.29,.098],[.187,.22,.059],[.092,.15,.035],[.015,.035,0]],axis=0)

def ytop(t,u):
    z=zs_(t);a=abs(u);sh=float(orlo(t))
    y_st=sh-.012*sst(.93,.86,a)
    y_mi=sh-.17*sst(.90,.77,a)+.33*sst(.43,.29,a)
    dorsale,cresta,spalla=profilo_muso(np.clip(z,.10,1.76))
    nucleo=1-sst(.13,.74,a)
    nervatura=spalla*(sst(.23,.48,a)-sst(.64,1,a))
    canale=.030*np.exp(-((a-.585)/.09)**2)*sst(.36,.67,z)*sst(1.48,1.14,z)
    y_co=sh+dorsale*nucleo+cresta*.12*(1-sst(.07,.31,a))+nervatura-canale
    w1=1-sst(-1.25,-1.02,z)
    w3=sst(.055,.47,z)
    return w1*y_st+(1-w1-w3)*y_mi+w3*y_co
TD=np.r_[np.linspace(0,.60,40 if VEL else 62,False),np.linspace(.60,.97,24 if VEL else 38,False),np.linspace(.97,1,6)];UD=np.r_[-1,-.97,np.linspace(-.93,-.76,6),np.linspace(-.70,-.52,4),np.linspace(-.47,-.33,6),np.linspace(-.27,.27,7),np.linspace(.33,.47,6),np.linspace(.52,.70,4),np.linspace(.76,.93,6),.97,1]
GD=np.array([[(u*float(ws_(t)),ytop(t,u),float(zs_(t))) for u in UD] for t in TD]);dk=Pelle(GD,sp=.01,mat='arancio')
if dk.N[:,1].sum()<0:dk.N=-dk.N;dk.T=dk.T[:,::-1]
shv=np.interp(dk.z,[float(zs_(t)) for t in TD],[float(orlo(t)) for t in TD]);dk.dipingi(np.where((dk.z>-1.0)&(dk.z<.10),dk.y-shv+.12,1.),'antis');dk.dipingi(np.where(dk.z<-1.12,np.abs(dk.x)-.40,1.),'antis')
# Materiali sagomati sul cofano e sui fianchi della sella
def punta():
    return np.maximum.reduce([.32-dk.z,dk.z-1.59,np.abs(dk.x)-.27+.11*(dk.z-.57)**2+.13*sst(1.,1.61,dk.z)])
dk.dipingi(punta(),'petrolio')
dk.riga(punta()+.016,.005,'giunto')
dk.dipingi(np.maximum.reduce([np.abs(dk.z+.445)-.63,.37-dk.y,dk.y-.48-.125*sst(-.5,.25,dk.z)]),'grigio')
for z0,w,col in ((-.86,.055,'bianco'),(-.71,.026,'bianco'),(-.55,.064,'petrolio')):
    dk.dipingi(np.maximum.reduce([np.abs(dk.z-z0+.55*(dk.y-.4))-w,.175-dk.y,dk.y-.55]),col)
dk.esce(B,dk.gr==0)
# Appoggi sulla coperta, con inclinazione locale
def tolda(x,z):
    t=float(np.interp(z,zs_(TD),TD))
    return np.array((x,float(ytop(t,x/ws_(t))),z))
def piano_cof(x,z):
    return Piano(tolda(x,z),nor(tolda(x-.01,z)-tolda(x+.01,z)),nor(tolda(x,z+.01)-tolda(x,z-.01)))

# parabordo di gomma tutto intorno
for s in(1,-1):t=np.linspace(0,.995,70);P=fianco(t,orlo(t)-.012,s,.006);ar_(B,tubo(P,1.,10,(1,1),sez=np.array([(math.cos(a)*.020,math.sin(a)*.034) for a in np.linspace(0,2*PI,10,False)]),su=(0,1,0)),'gomma',ang=70)
# La protezione di gomma si chiude sotto alla punta al centro.
q_prua=fianco(.995,orlo(.995)-.012,1,.006)
tubi(B,[q_prua*[-1,1,1],(0,q_prua[1]-.001,q_prua[2]+.021),q_prua],
     .022,'gomma',10,12)
# Golfare alloggiato direttamente sullo scafo, con flangia e due steli.
y_occhio=.228
z_occhio=float(zBow(Yk(y_occhio))*KZ)
torn(DT,[(.022,-.005),(.022,.009),(.017,.014)],'inox',(0,y_occhio,z_occhio),seg=18)
tubi(DT,[(-.013,y_occhio,z_occhio+.008),(-.012,y_occhio,z_occhio+.034),
         (0,y_occhio,z_occhio+.049),(.012,y_occhio,z_occhio+.034),
         (.013,y_occhio,z_occhio+.008)],.0055,'inox',9,20)
# Due appoggi ricavati nello stesso stampo, con dorso rialzato per il passeggero.
quote_sella=PchipInterpolator(
    [-1.17,-1.12,-1.00,-.92,-.80,-.70,-.60,-.42,-.22,.04,.18,.23],
    [[.024,.524,.536],[.142,.508,.577],[.200,.497,.700],[.203,.495,.730],
     [.197,.485,.711],[.180,.479,.695],[.164,.476,.657],[.155,.475,.653],
     [.150,.477,.656],[.121,.483,.654],[.094,.496,.636],[.027,.509,.557]],axis=0)
angoli_sella=np.linspace(0,2*PI,48,endpoint=False)
def pelle_sella(z,a,offset=0):
    w,basso,alto=np.moveaxis(quote_sella(z),-1,0)
    seno,coseno=np.sin(a),np.cos(a)
    x=(w+offset)*np.sign(coseno)*abs(coseno)**.72
    y=(alto+basso)*.5+((alto-basso)*.5+offset)*np.sign(seno)*abs(seno)**.54
    return np.stack((x,y,np.broadcast_to(z,np.broadcast(z,a).shape)),axis=-1)
z_sella=np.unique(np.r_[np.linspace(-1.17,.23,64),-.706,-.647])
superficie_sella=pelle_sella(z_sella[:,None],angoli_sella)
P,F,U=loft(superficie_sella,None,(1,1))
facce_superiori=[]
facce_laterali=[]
for f in F:
    # La giunta fra rivestimento e fianchi segue la fascia mediana.
    (facce_superiori if np.mean(P[list(f),1]-(quote_sella(P[list(f),2])[:,1:]).mean(1))>0
     else facce_laterali).append(f)
for mat,facce in [('cuscino',facce_superiori),('crosta',facce_laterali)]:
    ar_(B,(P,facce,U),mat,ang=74)
for a in (0,PI):
    tubi(DT,pelle_sella(z_sella,np.full(len(z_sella),a),.001),.0032,'cucito',6)
# Cinghia trasversale aderente, fra i due posti.
sezioni=np.array([pelle_sella(z,np.linspace(-.025,PI+.025,37),.003) for z in (-.706,-.676,-.647)])
ar_(DT,volta(maglia(sezioni),(0,1,0)),'cinghia',ang=70)
maniglione_poppa=[(-.182,.480,-1.076),(-.222,.530,-1.146),(-.190,.594,-1.226),
                   (-.096,.619,-1.255),(.096,.619,-1.255),(.190,.594,-1.226),
                   (.222,.530,-1.146),(.182,.480,-1.076)]
for x,y,z in (maniglione_poppa[0],maniglione_poppa[-1]):
    base_maniglia=piano_cof(x,z+.075)
    prisma(DT,base_maniglia,rett(.033,.065,.014,4),.018,'grigio',sm=.005)
    tubi(B,[base_maniglia.p(0,0,.007),(x,y,z)],.017,'grigio',10)
tubi(B,maniglione_poppa,.016,'nero',12,48)
tubi(DT,[(-.095,.622,-1.255),(0,.625,-1.260),(.095,.622,-1.255)],.017,'gomma',12,18)
# ---------- cruscotto e manubrio: «man» gira attorno al suo asse
YM=.97;ZM=.40;AM=((1,0,0),(0,math.cos(.42),-math.sin(.42)),(0,math.sin(.42),math.cos(.42)))        # asse dello sterzo: in su e indietro
AC=verso(AM[1]);oc=np.array((0,YM,ZM))-np.array(AM[1])*.27
torn(B,[(.105,0),(.095,.06),(.066,.19),(.056,.255),(.030,.262),(0,.262)],'nero',oc,AC,22,45,(0,0));torn(B,[(.118,-.01),(.118,.012),(.100,.02)],'giunto',oc,AC,22,45,(0,0))
cuscino_(B,(0,.772,.715),(.135,.095,.040),'nero',((1,0,0),(0,math.sin(.35),math.cos(.35)),(0,math.cos(.35),-math.sin(.35))),None,.4,.4,28,10)
pd=Piano((0,.806,.700),(-1,0,0),(0,math.cos(1.22),math.sin(1.22)));cornicetta(B,pd,0,0,.080,.046,.094,.060,.010,'nero',.0,.008,.004,.004);SCH.append([pd.p(0,0,.0065),pd.X,pd.Y,.080,.046])
m='man'
tubi(m,[(-.36,.0,-.045),(-.24,.012,-.015),(-.08,.03,0),(.08,.03,0),(.24,.012,-.015),(.36,.0,-.045)],.013,'inox',10,30)
for s in(-1,1):
    tubi(m,[(s*.245,.012,-.016),(s*.365,.0,-.046)],.018,'gomma',10);torn(m,[(.022,-.006),(.024,0),(.022,.006)],'gomma',(s*.37,.0,-.047),VX,10,50)
    box(m,(s*.20,.02,.012),(.022,.016,.020),'nero',.006)
tubi(m,[(-.215,.03,.03),(-.30,.02,.045),(-.335,.012,.040)],.005,'inox',6,8);tubi(m,[(.215,.03,.03),(.30,.02,.045),(.335,.012,.040)],.005,'inox',6,8)
cuscino_(m,(0,.03,.0),(.075,.040,.030),'nero',AX,None,.4,.4,24,10);spirale(DT,[(.07,YM-.02,ZM+.02),(.15,YM-.12,ZM+.12),(.11,.80,.66)],.010,.003,12,'rosso')
# faro nel muso, luci di via, lampeggiante su un'astina a poppa
q=piano_cof(0,1.385)
FAR=[float(v) for v in q.p(0,0,.031)]
prisma(B,q,arro([(-.131,.031),(-.108,-.052),(-.037,-.063),(0,-.048),
                 (.037,-.063),(.108,-.052),(.131,.031),(0,.065)],4,.19),
       .040,'nero',z=-.012,sm=.011)
for s in (-1,1):
    prisma(B,q,arro([(-.059,.028),(-.046,-.032),(.044,-.035),(.059,.026)],4,.18),
           .009,'allu',s*.062,0,.027,.003)
    prisma(B,q,arro([(-.056,.023),(-.043,-.027),(.040,-.030),(.055,.022)],4,.18),
           .007,'fume',s*.062,0,.035,.002)
    for x in (-.018,.018):
        torn(B,[(.014,0),(.014,.004),(.010,.006),(0,.006)],'lente',q.p(s*.062+x,-.003,.042),q.A,16)
FAN=[]
for s,c in ((1,'rosso'),(-1,'verde')):
    q=piano_cof(s*.235,.93)
    box(B,q.p(0,0,.002),(.024,.052,.016),'nero',.012,2,q.A)
    box(B,q.p(0,0,.019),(.015,.039,.009),c,.008,2,q.A)
    FAN.append(rd(q.p(0,0,.029)))
LAMP=[-.33,1.33,-1.52];tubi(B,[(LAMP[0],.33,-1.52),(LAMP[0],1.24,-1.52)],.011,'inox',8);torn(B,[(.022,0),(.022,.015),(.030,.019),(.030,.065),(.018,.075),(0,.075)],'lente',(LAMP[0],1.25,-1.52),SU_,14,45,(0,0));torn(B,[(.030,0),(.030,.006),(.014,.012)],'inox',(LAMP[0],.335,-1.52),SU_,12,40,(0,0))
for s in(-1,1):tubi(B,[(s*.20,.70,.74),(s*.30,.80,.70)],.008,'nero',7);cuscino_(B,(s*.325,.83,.69),(.050,.032,.012),'nero',((1,0,0),(0,1,0),(0,0,1)),None,.4,.4,18,6)
# gavone davanti: chiusura e cerniere; tappo della benzina; bocchette
ZS0,ZS1,WS=-.16,-1.94,.53;YS=-.19
# Cornice delle prese d'aria, lamelle, chiusure e tappo incassato
for s in (-1,1):
    for j in range(6):
        q=piano_cof(s*.348,.61+j*.049)
        box(DT,q.p(0,0,.005),(.043,.016,.009),'nero',.007,2,q.A)
        box(DT,q.p(0,.01,.015),(.038,.004,.004),'grigio',.003,1,q.A)
    q=piano_cof(s*.201,1.08)
    box(DT,q.p(0,0,.005),(.021,.053,.009),'gomma',.006,2,q.A)
    box(DT,q.p(0,.002,.017),(.014,.033,.005),'inox',.004,2,q.A)
    for j in range(10):
        z=-.94+j*.102
        tubi(DT,[tolda(s*x,z+.04*abs(x-.37)/.08) for x in (.31,.37,.45)],.005,'gomma',6)
    for j in range(6):
        z=-1.66+j*.063
        tubi(DT,[tolda(s*x,z) for x in (.035,.18,.35)],.005,'grigio',6)
    for j in range(7):
        a=.021+j*.013
        anello('man',.018,.0014,'giunto',(s*(.245+a),.012-.10*a,-.016-.25*a),verso((s,-.1,-.25)),12,4)
    for j,c in enumerate(('rosso','verde')):
        torn('man',[(.008,0),(.008,.007),(.006,.009)],c,(s*.201,.035,.002+.019*j),SU_,10)
q=piano_cof(0,1.06)
torn(DT,[(.052,-.015),(.054,.006),(.046,.016)],'nero',q.o,q.A,24)
torn(DT,[(.042,.016),(.040,.02)],'allu',q.o,q.A,22)
box(DT,q.p(0,0,.024),(.031,.006,.005),'nero',.004,1,q.A)
for j in range(3):
    anello(DT,.011,.002,'inox',(-.33,.37+.017*j,-1.52),SU_,12,5)
# Leveraggi dell'idrogetto
for s in (-1,1):
    tubi(DT,[(s*.104,-.055,ZP),(s*.113,-.054,ZP-.095),(s*.083,.028,ZP-.12)],.011,'allu',8,9)
    torn(DT,[(.019,-.015),(.019,.015)],'inox',(s*.11,-.052,ZP-.094),VX,10)
for j in range(3):anello(DT,.074-j*.004,.004,'grigio',(0,-.07,ZP-.106-j*.014),rx(0),20,5)
# ---------- scritte sulle fiancate
def lato_(z0,y0,s):
    def f(a,b):
        z=z0-s*a;y=y0+b;P=fianco(tz(z,y),y,s,.003);P1=fianco(tz(z+.01,y),y,s,.003);P2=fianco(tz(z,y+.01),y+.01,s,.003);N_=nor(np.cross(P1-P,P2-P));return P,(N_ if N_[0]*s>0 else -N_)
    return f
for s in(1,-1):
    stampa(lato_(-.30,.185,s),.50,.070,'st|SOCCORSO|#0b3c48',16,3,620);stampa(lato_(.62,.225,s),.15,.060,'st|M-03|#dd3d0c',6,3,640);stampa(lato_(-1.20,.185,s),.075,.075,'stE',4,4,640)
# ---------- barella galleggiante a rimorchio: l'origine e' l'attacco a poppa
# Barella con due galleggianti strutturali e un piano piatto fra loro.
# Il piano rimane alla quota slit usata per l'appoggio di paziente e soccorritore.
quote_slitta=PchipInterpolator(
    [-1.94,-1.90,-1.80,-1.63,-1.36,-1.00,-.66,-.42,-.27,-.16],
    [[.202,.019,-.128,.014],[.246,.069,-.177,.066],[.340,.116,-.202,.092],
     [.398,.126,-.215,.103],[.404,.125,-.217,.106],[.406,.124,-.217,.102],
     [.391,.124,-.200,.100],[.356,.126,-.171,.099],[.294,.112,-.127,.078],
     [.214,.034,-.093,.031]],axis=0)
z_slitta=np.linspace(ZS1,ZS0,45)
def sezione_galleggiante(s,z,a):
    x,w,y,h=np.moveaxis(quote_slitta(z),-1,0)
    c,si=np.cos(a),np.sin(a)
    return np.stack((s*(x+w*np.sign(c)*abs(c)**.75),
                     y+h*np.sign(si)*abs(si)**.78,
                     np.broadcast_to(z,np.broadcast(z,a).shape)),axis=-1)
for s in (-1,1):
    a=np.linspace(0,2*PI,32,endpoint=False)
    scocca=sezione_galleggiante(s,z_slitta[:,None],a)
    P,F,U=loft(scocca,None,(1,1))
    sopra=[];sotto=[]
    for f in F:
        C=P[list(f)].mean(0)
        (sotto if C[1]<quote_slitta(C[2])[2]-.037 else sopra).append(f)
    ar_(SL,(P,sopra,U),'giallo',ang=72)
    ar_(SL,(P,sotto,U),'grigio',ang=72)
    tubi(SL,sezione_galleggiante(s,z_slitta,np.full(len(z_slitta),.22)),.012,'gomma',8)
    for z in (-.44,-.80,-1.20,-1.60):
        piedini=[sezione_galleggiante(s,z+d,PI*.49) for d in (-.096,.096)]
        punti=[]
        for p in piedini:
            o=p+np.array((0,-.013,0))
            box(SL,o,(.036,.022,.033),'grigio',.009,3)
            bullone(SL,o+(s*.02,.021,0),SU_,.005,.004)
            punti.append(o)
        a,b=punti
        tubi(SL,[a,a+(0,.032,.006),a+(0,.062,.025),b+(0,.062,-.025),
                 b+(0,.032,-.006),b],.012,'gomma',10,24)
        tubi(SL,[a+(0,.061,.038),b+(0,.061,-.038)],.013,'arancio',10)
    # Briglia a Y, con attacco fisso e raccordo tessile su entrambe le punte.
    tubi(SL,[(0,.0,.013),(s*.074,-.021,-.085),(s*.147,-.046,-.175),
             (s*.212,-.069,-.223)],.012,'cinghia',9,20)
    anello(SL,.025,.005,'inox',(s*.213,-.069,-.225),SU_,16,6)

# Piano di appoggio con griglia regolare per distribuire ombre e luce.
larghezza_piano=PchipInterpolator(
    [-1.89,-1.858,-1.75,-1.61,-1.25,-.81,-.55,-.36,-.23],
    [.088,.184,.284,.329,.347,.342,.308,.259,.095])
z_piano=np.linspace(-1.89,-.23,37)
def tavola_slitta(t,altezza):
    return np.array([[(u*larghezza_piano(z),YS+altezza,z)
                      for u in np.linspace(-t,t,17)] for z in z_piano])
superiore=tavola_slitta(1,.069)
inferiore=tavola_slitta(.97,.029)
for superficie,verso_piano,mat in [(superiore,(0,1,0),'antis'),(inferiore,(0,-1,0),'grigio')]:
    ar_(SL,volta(maglia(superficie),verso_piano),mat,ang=54)
def perimetro(S):
    return np.concatenate([S[:,0],S[-1,1:],S[-2::-1,-1],S[0,-2:0:-1]],axis=0)
ar_(SL,loft([perimetro(inferiore),perimetro(superiore)],None,(0,0)),'grigio',ang=56)
bordo_piano=perimetro(superiore)
tubi(SL,np.r_[bordo_piano,bordo_piano[:1]],.009,'gomma',6)
# Piastra del puntale fissata al piano con quattro bulloni.
piastra_puntale=np.array([[(x*w,YS+.076+.006*(1-x*x),z) for x in np.linspace(-1,1,11)]
                         for z,w in [(-.45,.287),(-.42,.278),(-.36,.259),
                                     (-.30,.202),(-.25,.148),(-.23,.095)]])
ar_(SL,volta(maglia(piastra_puntale),(0,1,0)),'arancio',ang=56)
for x,z in [(-.16,-.409),(.16,-.409),(-.090,-.282),(.090,-.282)]:
    bullone(SL,(x,YS+.079,z),SU_,.006,.005)
anello(SL,.027,.006,'inox',(0,0,.018),VX,20,7)
# Appoggi per mani e ginocchia sui lati, senza ingombrare il lungo piano di recupero.
for s in (-1,1):
    for z in (-.67,-1.39):
        box(SL,(s*.304,YS+.074,z),(.031,.005,.056),'gomma',.004,2)
        box(SL,(s*.325,YS+.082,z),(.019,.007,.031),'inox',.005,2)
    for z in (-1.68,-.52):
        box(SL,(s*.14,YS-.028,z),(.104,.033,.057),'grigio',.015,2)
for z in (-1.53,-1.46):
    for x in (-.14,0,.14):
        box(SL,(x,YS+.071,z),(.056,.002,.006),'grigio',.001,1)
Q={'bar':(.75,.12),'det':(.9,.075),'dec':(.6,.25),'man':(1.,.4),'sli':(.75,.135)}
FO=fogli();FE=fogli(FOGE,QUAE,2048)
scrivi('motoacqua.json',Q,dict(k=[KX,KY,KZ,OY],hu=[HU[k] for k in('b0','b1','be','wd','ps','e0','e1','pf','s1','se')],sch=[[rd(a) for a in q[:3]]+list(q[3:]) for q in SCH],fo=FO,fe=FE,man=[0,YM,ZM],aman=[list(v) for v in AM],far=FAR,fan=FAN,lamp=LAMP,sli=[0,.23,round(ZP-.012,3)],sella=[0,.655,-.42],slit=[YS+.07,ZS0,ZS1,WS],poppa=round(ZP,4)),dist=.3,mobili=())
