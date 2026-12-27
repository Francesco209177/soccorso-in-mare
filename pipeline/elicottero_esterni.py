"""Minuteria e scritte dell'esterno dell'«Albatro»: si esegue dentro elicottero3d.py, dopo le forme grandi.
Pezzi: det tutto quello che si vede solo da vicino, dec e dep le scritte (fusoliera e portellone), por quello che si muove col portellone, moz e gan arricchiti."""
DT='det'
# ---------- terne appoggiate alle superfici, viste da fuori: X a destra di chi guarda, Y in alto, Z verso chi guarda
def cof(z,y):  # carenatura dei motori: mezza larghezza alla quota y
    w,t=float(interp(z,CS[:,0],CS[:,1])),float(interp(z,CS[:,0],CS[:,2]));u=np.clip((np.asarray(y,float)-2.38)/(t-2.38),0,1);return w*(1-u**2.9)**(1/2.9)
def cot(z,x):  # carenatura: quota del tetto
    w,t=float(interp(z,CS[:,0],CS[:,1])),float(interp(z,CS[:,0],CS[:,2]));return 2.38+(t-2.38)*(1-min(1,abs(x)/w)**2.9)**(1/2.9)
def tef(z,x):w,t,b,c,a1,a2=[float(S_(z,k)) for k in range(1,7)];return c+(t-c)*(1-min(1,abs(x)/w)**a1)**(1/a1)       # tetto della fusoliera
def paf(z,x):w,t,b,c,a1,a2=[float(S_(z,k)) for k in range(1,7)];return c-(c-b)*(1-min(1,abs(x)/w)**a2)**(1/a2)       # pancia
def sopra(H,z,x,off=0.,giu=0):  # terna su un tetto (o una pancia): Y verso prua
    e=.02;gx=(H(z,x+e)-H(z,x-e))/(2*e);gz=(H(z+e,x)-H(z-e,x))/(2*e);N=nor((-gx,1,-gz) if not giu else (gx,-1,gz));P=np.array((x,H(z,x),z))+N*off;Y=nor(np.array((0,0,1.))-N*N[2]);return Piano(P,np.cross(Y,N),Y)
SPc=lambda z:.94+.05*float(sst(-1.5,-3.2,z))
def gon(z,q,s,off=0.):  # gondola: z e angolo
    def P_(z,q):w,h=float(interp(z,SP_[:,0],SP_[:,1])),float(interp(z,SP_[:,0],SP_[:,2]));c,d=math.cos(q),math.sin(q);return np.array((s*(1.16+w*np.sign(c)*abs(c)**(2/2.6)),SPc(z)+h*np.sign(d)*abs(d)**(2/2.6),z))
    p0=P_(z,q);a=P_(z+.02,q)-P_(z-.02,q);b=P_(z,q+.03)-P_(z,q-.03);N=nor(np.cross(b,a));N=N if N@(p0-np.array((s*1.16,SPc(z),z)))>0 else -N;return p0+N*off,N
def skg(z,q,s,off=.003,k=.36):
    def f(a,b):return gon(z-s*a,q+b/k,s,off)
    return f
# ---------- minuteria ricorrente
# ---------- muso: pitot, prese statiche, sportello dell'avionica, golfare, luci
for s in(1,-1):
    q=fuo(4.14,1.50,s);prisma(DT,q,rett(.045,.030,.012,3),.004,'allu',0,0,0,.0015);viti4(DT,q,0,0,.034,.020,.0035,.0045) if 0 else None;a=q.p(0,0,.003);b=a+np.array((s*.070,.012,.030));tubi(DT,[a,(a+b)/2+np.array((s*.010,0,0)),b+np.array((0,0,.02)),b+np.array((0,0,.085)),b+np.array((0,0,.185))],[.0125,.0120,.0110,.0100,.0085],'inox',10,20);torn(DT,[(.0085,0),(.0055,.012),(.0028,.012)],'nero',b+np.array((0,0,.183)),None,10)
    q=fuo(3.86,1.44,s);torn(DT,[(.020,0),(.020,.0012),(0,.0014)],'inox',q.o,q.A,16);
    for k in range(6):torn(DT,[(.0022,0),(0,.0004)],'nero',q.p(math.cos(k*PI/3)*.011,math.sin(k*PI/3)*.011,.0016),q.A,6)
    stampa(sk(3.86,1.408,s),.055,.0075,'st|PRESA STATICA, NON OSTRUIRE|#c81a0e',ris=1500)
    for y in(1.66,1.34):chiusura(DT,fuo(4.20,y,s),0,0,0.) if y>1.5 else cerniera(DT,fuo(4.20,y,s),0,0,.035,'bianco',PI/2)
    # molla del tergicristallo, spruzzatore
    c=np.array((s*.44,1.838,3.935));torn(DT,[(.040,-.012),(.040,.008),(.032,.020),(.016,.026),(0,.027)],'nero',c,verso((0,.86,.50)),16);torn(DT,[(.010,-.004),(.010,.006),(.004,.009),(0,.009)],'nero',(s*.22,1.800,4.07),verso((0,.86,.50)),10)
    # luci di atterraggio: corpo e griglia davanti alla lente
    o=np.array((s*.34,.655,3.72));A=((1,0,0),(0,.35,1),(0,-1,.35));torn(DT,[(.086,-.03),(.096,-.02),(.100,.026),(.092,.034),(.084,.030)],'allu',o,A,24,40,(0,0));tubi(DT,[o+np.array((0,.03,-.06)),o+np.array((0,.09,-.10))],.016,'nero',8)
q=sopra(paf,4.30,0,0,1);anello(DT,.028,.007,'acciaio',q.p(0,0,.030),(q.Y,q.Z,q.X),16,6);prisma(DT,q,rett(.040,.026,.006,2),.006,'allu',0,0,0,.002)
stampa(lambda a,b:(lambda q:(q.o,q.Z))(sopra(tef,4.28+b,-a,.003)),.17,.030,'st|NON SPINGERE QUI|#8b9296',5,2,600)
# ---------- tagliacavi: lame seghettate con la loro staffa, prima del parabrezza e sotto la pancia; deflettore sul montante centrale
def tagliacavi(o,A,h=.30,av=1.):
    o=np.asarray(o,float);A=nor(A);Z=np.array((0,0,1.));K=lambda a,b:o+Z*a*av+A*b;P=[(-.13,0),(.12,0),(.055,h*.38),(.115,h*.60),(.18,h*.86),(.165,h),(.10,h*.94),(-.03,h*.62)];piatto(DT,P,o,Z*av,A,.013,'nero',.003);P2=[(.060,h*.40),(.118,h*.61),(.175,h*.85),(.150,h*.80),(.095,h*.60),(.045,h*.43)];piatto(DT,P2,o,Z*av,A,.018,'inox',.003)
    for i in range(6):t=i/5;a,b=.066+t*.105,h*(.43+t*.41);box(DT,K(a,b),(.010,.004,.007),'acciaio',.001,1,(np.cross(A,Z*av),A,Z*av))
    prisma(DT,Piano(o,np.cross(A,Z),Z),rett(.030,.15,.015,3),.008,'nero',0,0,-.003,.003)
    for a in(-.11,-.04,.04,.11):
        for t in(-.018,.018):bullone(DT,o+Z*a+np.cross(A,Z)*t+A*.005,verso(A,Z),.0055,.005)
tagliacavi((0,tef(2.62,0)-.002,2.62),(0,1,0),.30);tagliacavi((0,paf(3.40,0)+.004,3.40),(0,-1,0),.24)
r_=[]
for z in np.linspace(2.80,3.92,16):y=tef(z,0);r_.append([(a*.017,y+b*.011,z) for a,b in((-1,-.3),(-.8,.6),(0,1),(.8,.6),(1,-.3))])
ar_(DT,maglia(np.array(r_)[:,::-1]),'inox',ang=60)
# ---------- tetto: antenne, prese d'aria della cabina, luce rossa, dischi GPS
lama_(DT,(0,tef(1.98,0),1.98) if 0 else (.0,2.70,1.60),.26,.15,'bianco',.30);lama_(DT,(.34,tef(2.02,.34),2.02),.13,.10,'nero',.30)
for x,z in((-.36,1.78),(.30,1.78)):torn(DT,[(.066,-.01),(.066,.012),(.052,.026),(0,.031)],'bianco',(x,tef(z,x),z),SU_,20)
for s in(1,-1):
    q=sopra(tef,1.62,s*.78);S=[]
    for t,hh,w in((0,.045,.050),(.35,.043,.050),(.8,.018,.046),(1.,.002,.040)):S.append([q.p(a*w,.10-.24*t,b*hh) for a,b in((-1,-.2),(-1,.7),(-.6,1),(.6,1),(1,.7),(1,-.2))])
    ar_(DT,loft(np.array(S),None,(0,1)),'bianco',ang=50);box(DT,q.p(0,.094,.020),(.044,.002,.018),'scuro',.001,1,q.A)
# ---------- pancia: antenne, scarichi, disco del radioaltimetro, gancio baricentrico, luce
lama_(DT,(.0,paf(1.55,0),1.55),.24,.14,'nero',.28,(0,-1,0));lama_(DT,(.28,paf(-.75,.28),-.75),.18,.11,'bianco',.28,(0,-1,0))
for z in(2.10,2.45):q=sopra(paf,z,0,0,1);prisma(DT,q,rett(.075,.075,.012,2),.010,'bianco',0,0,0,.004);viti4(DT,q,0,0,.060,.060,.004,.0105)
for x,z in((.36,.9),(-.36,-.5),(.10,-1.95)):tubi(DT,[(x,paf(z,x)+.01,z),(x,paf(z,x)-.05,z-.01),(x,paf(z,x)-.085,z-.045)],.010,'allu',8,8)
q=sopra(paf,.15,0,0,1);prisma(DT,q,rett(.16,.12,.03,3),.010,'grigio',0,0,0,.004);tubi(DT,[q.p(-.07,0,.01),q.p(-.05,0,.075),q.p(.05,0,.075),q.p(.07,0,.01)],.013,'acciaio',8,14);torn(DT,[(.030,-.02),(.034,0),(.030,.02)],'rosso',q.p(0,0,.080),(q.Y,q.Z,q.X),14);tubi(DT,[q.p(0,0,.10),q.p(0,.028,.125),q.p(0,.030,.160),q.p(0,0,.180),q.p(0,-.028,.160),q.p(0,-.024,.140)],[.012,.013,.014,.014,.011,.008],'acciaio',8,18);tubo_(DT,[q.p(.03,0,.07),q.p(.12,.05,.05),q.p(.18,.10,.0)],.006,'gomma',10,6,2)
stampa(lambda a,b:(lambda q:(q.o,q.Z))(sopra(paf,1.10-a,-b,.004,1)),.62,.19,'gr|A-04|#f3f2ec',14,4,260)
# ---------- portelli dei piloti e della cabina: cerniere, maniglie incassate, sgancio, corrimano, soglia, predellino
def maniglia_f(n,pi,dn,lab=1,rot=0.):
    prisma(n,pi,rett(.092,.034,.014,3),.0030,'nero',0,0,0,.001);foro(n,pi,rett(.100,.042,.018,3),rett(.088,.030,.012,3),[(0,0),(0,.004),(.4,.0055),(1,.004),(1,0)],'allu',0,0);tubi(n,[pi.p(-.068,0,.004),pi.p(-.060,0,.022),pi.p(.050,0,.024),pi.p(.066,0,.012)],[.008,.0085,.0085,.007],'inox',8,16);torn(n,[(.013,0),(.013,.006),(0,.007)],'acciaio',pi.p(.068,.0,.003),pi.A,12)
    if lab:stampa(piana_(pi,0,.054,.003),.075,.0095,'st|APRE',ris=1300,n=dn);stampa(piana_(pi,-.108 if 0 else 0,-.053,.003),.034,.012,'freccia|#c81a0e|d',ris=1000,n=dn)
for s in(1,-1):
    maniglia_f(DT,fuo(2.02,1.44,s,.002),'dec')
    for y in(1.16,1.50):q=fuo(3.505,y,s);box(DT,q.p(0,0,.006),(.020,.034,.012),'bianco' if y>1.3 else 'arancio',.006,2,q.A);torn(DT,[(0,-.040),(.0085,-.040),(.0085,.040),(0,.040)],'acciaio',q.p(-.020*s*(1 if s>0 else 1),0,.012),(q.Z,q.X,q.Y),8)
    q=fuo(1.93,1.76,s,.002);maniglione(DT,q,-.0,.0,.115,.040,.0095,'nero') if 0 else None
    # grondaia sopra le porte
    P=[fuo(z,2.455-.02*(z>2.3)*(z-2.3),s,.006).o for z in np.linspace(3.02,1.86,14)];tubi(DT,P,.0065,'bianco',5)
    # gradini a molla per salire sul tetto
    for z,y in((1.72,1.12),(1.72,1.66),(1.72,2.16)):q=fuo(z,y,s);prisma(DT,q,rett(.062,.038,.012,3),.0016,'scuro',0,0,0,.0004);foro(DT,q,rett(.070,.046,.016,3),rett(.060,.036,.010,3),[(0,0),(0,.0035),(.4,.005),(1,.0035),(1,0)],'allu',0,0);q2=q.sub(0,.034,.003,pic=.16);box(DT,q2.p(0,-.030,.001),(.056,.030,.0015),'allu',.001,1,q2.A)
    stampa(sk(1.72,1.725,s),.045,.0085,'st|GRADINO',ris=1400)
    # predellino sotto la porta di cabina, attaccato alla pancia
    a=lambda z,y:np.array((s*(float(larg(z,y))-.03),y,z));P=[a(1.34,.84),(s*1.08,.665,1.31),(s*1.25,.600,1.25),(s*1.25,.600,.63),(s*1.08,.665,.57),a(.54,.84)];tubi(DT,P,.0185,'allu',9,34);tubi(DT,[(s*1.10,.655,1.30),(s*1.16,.628,1.10),(s*1.16,.628,.78),(s*1.10,.655,.58)],.0125,'allu',7,16);box(DT,(s*1.215,.621,.94),(.058,.006,.300),'antis',.004)
    for z in(1.34,.54):
        q=fuo(z,.84,s);prisma(DT,q,rett(.045,.036,.010,2),.007,'allu',0,0,0,.002)
        for t in(-.028,.028):bullone(DT,q.p(t,0,.007),q.A,.006,.005)
    # angoli e scritte d'uscita attorno ai finestrini di cabina
    for z,dn in((.98,'dep' if s<0 else 'dec'),(.16,'dep' if s<0 else 'dec'),(-.80,'dec')):
        h=(.345,.335) if z>-.5 else (.295,.330);stampa(sk(z,1.86,s),*h,'angolo|#c81a0e',8,8,420,dn);stampa(sk(z,1.545,s),.155,.0125,'st|USCITA DI EMERGENZA|#c81a0e',4,1,900,dn)
    # freccia e scritta di sgancio
    stampa(sk(3.30,1.235,s) if 0 else sk(1.93,1.86,s),.052,.026,'st|SGANCIO/PORTA|#c81a0e|b',2,2,900)
q=fuo(1.50,1.60,-1,.002);maniglione(DT,q,0,0,.200,.050,.0130,'giallo');q=fuo(1.50,1.60,1,.002);maniglione(DT,q,0,0,.200,.050,.0130,'giallo')
maniglia_f('por',fuo(1.19,1.42,-1,.003),'dep');maniglia_f(DT,fuo(-.18,1.42,1,.003),'dec')
for z in(1.25,.57,-.10):q=fuo(z,2.40,-1);box('por',q.p(0,-.010,.012),(.030,.018,.012),'allu',.005,1,q.A);torn('por',[(.012,-.008),(.012,.008)],'nero',q.p(0,.004,.024),q.A,10)
P=np.array([[fuo(z,y,-1,.0035).o for y in(.888,.925)] for z in np.linspace(1.38,-.24,14)]);g_=maglia(P);ar_(DT,g_ if np.cross(g_[0][g_[1][0][1]]-g_[0][g_[1][0][0]],g_[0][g_[1][0][2]]-g_[0][g_[1][0][0]])[0]<0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'inox',ang=40)
# ---------- fiancate e coda: sportelli, tappo del carburante, prese, bande luminose, feritoie
q=fuo(-1.95,1.62,1);
for x in(-.20,.20):cerniera(DT,q.sub(x,.305,.0),0,0,.045,'bianco');chiusura(DT,q,x,-.275)
stampa(sk(-1.95,1.80,1),.150,.020,'st|BAGAGLIAIO',3,1,800);stampa(sk(-1.95,1.745,1),.110,.0105,'st|CARICO MASSIMO 90 kg',3,1,1100)
q=fuo(-1.95,1.55,-1)
for x in(-.17,.17):cerniera(DT,q.sub(x,.205),0,0,.040,'bianco');chiusura(DT,q,x,-.180)
stampa(sk(-1.95,1.62,-1),.120,.0125,'st|QUADRO ELETTRICO',3,1,1000);stampa(sk(-1.95,1.565,-1),.150,.0095,'st|PRESA ESTERNA 28 V DENTRO|#c81a0e',3,1,1200)
q=fuo(-2.62,1.62,1,.0);torn(DT,[(.078,0),(.078,.004),(.070,.006),(.060,.004),(0,.004)],'allu',q.o,q.A,26);torn(DT,[(.050,.004),(.050,.010),(.044,.013),(0,.013)],'rosso',q.o,q.A,22);box(DT,q.p(0,0,.015),(.036,.007,.004),'inox',.003,1,q.A);stampa(sk(-2.62,1.735,1),.125,.026,'st|CARBURANTE/JET A-1   820 L',3,1,900);stampa(sk(-2.62,1.505,1),.080,.011,'st|MASSA A TERRA|#23282b',3,1,1100);torn(DT,[(.010,0),(.010,.004),(.005,.005),(0,.002)],'ottone',fuo(-2.50,1.505,1).o,fuo(-2.50,1.505,1).A,10)
for s in(1,-1):
    griglia_v(DT,fuo(-3.02,2.02,s),0,0,.155,.085,6,'bianco')
    for z,y,h in((-2.30,2.33,.17),(-5.55,2.32,.17)):q=fuo(z,y,s);prisma(DT,q,rett(h,.017,.006,2),.0040,'stris',0,0,0,.0015)
    q=fuo(3.30,1.44,s);prisma(DT,q,rett(.13,.0135,.005,2),.0040,'stris',0,0,0,.0015)
    # presa NACA disegnata, prese statiche, punto di sollevamento
    stampa(sk(-1.70,2.36,s),.075,.034,'naca|',2,1,700);stampa(sk(1.62,.86,s),.060,.020,'st|MARTINETTO/QUI|#f2f1ea|b',2,1,900);lente_(DT,fuo(-2.05,2.05,s),0,0,.018)
    stampa(sk(-6.62,2.17,s),.36,.050,'st|PERICOLO: ROTORE DI CODA|#f2f1ea',6,2,520);stampa(sk(-7.12,2.21,s),.085,.045,'freccia|#f2f1ea|'+('d' if s>0 else 's'),2,2,520)
    stampa(sk(-4.615,2.10,s),1.18,.182,'gr|SOCCORSO|#f3f2ec',26,5,330)
    stampa(sk(2.42,1.16,s),.30,.30,'stE',10,10,640);stampa(sk(.57,1.435,s),.62,.046,'st|SOCCORSO DEL CORVO|#0b3c48',12,2,640,'dep' if s<0 else 'dec');stampa(sk(3.83,1.575,s),.215,.050,'st|ALBATRO|#0b3c48',6,2,700)
# albero di trasmissione del rotore di coda: gobba lungo il trave con fasce e chiusure
r_=[];zz=np.linspace(-4.50,-6.72,24)
for z in zz:k=float(sst(-4.50,-4.85,z)*(1-.35*sst(-6.3,-6.72,z)));y=tef(z,0);r_.append([(math.cos(a)*.092*(.6+.4*k),y-.030+(math.sin(a)*.098+.012)*k,z) for a in np.linspace(-.18,PI+.18,15)])
gb=Pelle(np.array(r_),mat='arancio');
for z in(-4.92,-5.42,-5.92,-6.42):gb.riga(gb.z-z,.0028)
gb.esce(F_,np.ones(len(gb.T),bool))
for z in(-4.92,-5.42,-5.92,-6.42):
    for s in(1,-1):q=_terna((s*.088,tef(z,0)+.012,z-.11),(s,.10,0));chiusura(DT,q,0,0,PI/2*0);q=_terna((s*.088,tef(z,0)+.012,z+.11),(s,.10,0));cerniera(DT,q,0,0,.026,'arancio')
YB=lambda z:tef(z,0)+.080
torn(DT,[(.080,0),(.078,.018),(.052,.040),(0,.048)],'bianco',(0,YB(-5.10)-.004,-5.10),SU_,20);lama_(DT,(0,YB(-5.70),-5.70),.26,.14,'nero',.28);tubi(DT,[(0,YB(-6.18)-.01,-6.18),(0,YB(-6.18)+.05,-6.19),(0,YB(-6.18)+.33,-6.30)],[.014,.006,.0022],'nero',7,8)
# antenna a filo coi suoi sostegni
for z,x in((-3.55,.36),(-4.95,.30),(-6.35,.24)):y=2.32;x0=float(larg(z,y));tubi(DT,[(x0-.01,y,z),(x0+.075,y+.02,z)],[.010,.0055],'bianco',7);torn(DT,[(.010,-.010),(.013,0),(.010,.010)],'nero',(x0+.078,y+.02,z),None,8)
tubi(DT,[(float(larg(z,2.32))+.078,2.34,z) for z in(-3.55,-4.25,-4.95,-5.65,-6.35)],.0022,'nero',5,20)
# ---------- deriva, piani, scatola del rotore di coda
def pinx(z,y):
    A=np.array(DE);c,sp,z0=np.interp(y,A[:,0],A[:,2]),np.interp(y,A[:,0],A[:,3]),np.interp(y,A[:,0],A[:,1]);t=np.clip((z0-z)/c,0,1);return sp*5*(.2969*np.sqrt(t)-.126*t-.3516*t**2+.2843*t**3-.1036*t**4)*c
for s in(1,-1):
    L=lambda z,y:pinx(z,y);stampa(sk(-7.62,3.20,s,.004,L),.26,.115,'gr|A-04|#f3f2ec',8,4,460);stampa(sk(-7.33,2.60,s,.004,L),.17,.17,'stE',6,6,500)
    for z,y in((-6.98,2.42),(-7.55,2.42),(-7.28,2.88),(-7.80,2.88)):q=fuo(z,y,s,0,L);vite(DT,q,0,0,.006,.0008);chiusura(DT,q,.05,0)
    # scaricatori di elettricita' statica
    for x in(.55,.95,1.35):tubi(DT,[(s*x,2.30,-6.02-.50-.03*x),(s*x,2.295,-6.70-.03*x)],[.0032,.0014],'nero',5)
    for y in(2.12,2.36,2.58):tubi(DT,[(s*1.60,y,-6.74),(s*1.60,y-.004,-6.88)],[.0030,.0014],'nero',5)
    # collare del piano orizzontale
    q=fuo(-6.20,2.30,s);prisma(DT,q,[(math.cos(a)*.36,math.sin(a)*.070) for a in np.linspace(0,2*PI,26,False)],.014,'arancio',0,0,0,.006)
    for x in(-.28,-.14,0,.14,.28):
        for t in(-.050,.050):
            if abs(x)<.2:bullone(DT,q.p(x,t,.014),q.A,.0045,.004)
for y in(3.10,3.35,3.60,3.84):zb=float(np.interp(y,np.array(DE)[:,0],np.array(DE)[:,1]-np.array(DE)[:,2]));tubi(DT,[(0,y,zb+.01),(0,y-.01,zb-.13)],[.0030,.0014],'nero',5)
for x,rr in((.05,.176),(.085,.166),(.12,.150),(.155,.132)):anello(DT,rr*.93,.010,'arancio',(x,3.36,-7.95),(( 0,1,0),(0,0,1),(1,0,0)),24,5)
for k in range(8):a=k*PI/4+.2;bullone(DT,(.205,3.36+math.cos(a)*.074,-7.95+math.sin(a)*.074),VX,.007,.006)
torn(DT,[(.034,-.10),(.050,-.085),(.050,.06),(.030,.10)],'allu',(-.055,3.36,-7.95),VX,16);tubo_(DT,[(-.05,3.30,-7.92),(-.075,3.05,-7.70),(-.075,2.78,-7.52),(-.06,2.58,-7.30)],.008,'nero',20,6,4)
torn(DT,[(.030,0),(.042,.010),(.042,.024),(.022,.034),(0,.036)],'gomma',(0,1.235,-7.83),verso((0,-.5,-1)),14);q=_terna((0,1.62,-6.86),(0,.25,1))
# ---------- carenatura dei motori: chiusure, cerniere, feritoie vere, griglia dell'olio, scarichi con lo scudo termico
for s in(1,-1):
    for z in(1.36,.90,.10,-.40,-.86,-1.40,-1.86,-2.24):q=fuo(z,2.665,s,0,cof);chiusura(DT,q,0,0,PI/2)
    for z in(1.30,.66,.16,-.36,-.88,-1.36,-1.90,-2.20):q=sopra(cot,z,s*.40);cerniera(DT,q,0,0,.040,'bianco',PI/2)
    griglia_v(DT,fuo(-.13,2.845,s,0,cof),0,0,.200,.095,7);griglia_v(DT,fuo(-1.06,2.845,s,0,cof),0,0,.165,.085,6)
    stampa(sk(.68,2.735,s,.003,cof),.135,.0125,'st|OLIO TRASMISSIONE',3,1,950);stampa(sk(-1.94,2.74,s,.003,cof),.120,.0125,'st|SCARICO CALDO|#c81a0e',3,1,950);stampa(sk(1.42,2.72,s,.003,cof) if 0 else sk(-.60,2.735,s,.003,cof),.130,.0125,'st|NON CALPESTARE|#c81a0e',3,1,950)
    lente_(DT,fuo(.66,2.835,s,0,cof),0,0,.016,'luce')
    # scudo termico attorno allo scarico, flangia, fascetta, fuliggine
    q=fuo(-1.74,2.985,s,0,cof);C_=[(math.cos(a)*.235,math.sin(a)*.205) for a in np.linspace(0,2*PI,30,False)];prisma(DT,q,C_,.010,'inox',.02,-.005,0,.004)
    for k in range(12):a=k*PI/6;bullone(DT,q.p(.02+math.cos(a)*.215,-.005+math.sin(a)*.187,.009),q.A,.0055,.004)
    C_=curva([(s*.45,2.98,-1.62),(s*.62,3.01,-1.86),(s*.77,3.03,-2.08),(s*.93,3.03,-2.26)],16);X_,Y_,t_=assi(C_,(0,1,0))
    for i,m in((9,'acciaio'),(14,'scarico')):anello(DT,.166,.0085,m,C_[i],(X_[i],Y_[i],t_[i]),28,5,1.,.82)
    box(DT,C_[9]+Y_[9]*.150,(.018,.012,.022),'acciaio',.004,1,(X_[9],Y_[9],t_[9]))
    stampa(sk(-2.72,2.70,s,.004,cof),.50,.20,'fuli|',8,5,120);stampa(sk(-3.85,2.28,s,.0035),.70,.17,'fuli|',8,5,90)
    # corrimano per la manutenzione e pedana
    q=fuo(1.10,2.80,s,0,cof) if 0 else None;P=[sopra(cot,z,s*.52,h).o for z,h in((.62,0),(.60,.05),(.20,.055),(-.20,.05),(-.22,0))];tubi(DT,P,.0095,'allu',7,22)
q=sopra(cot,-2.18,0);griglia_v(DT,q,0,0,.235,.150,7);q=sopra(cot,-3.05,0);torn(DT,[(.052,0),(.052,.018),(.040,.050),(.018,.066),(0,.068)],'rosso',q.o,q.A,18);torn(DT,[(.062,0),(.062,.008),(.052,.012)],'nero',q.o,q.A,18,40,(0,0))
q=sopra(cot,1.42,0);torn(DT,[(.050,0),(.050,.006),(.044,.010),(0,.011)],'allu',q.o,q.A,18);stampa(lambda a,b:(lambda q:(q.o,q.Z))(sopra(cot,1.56+b,-a,.003)),.12,.014,'st|OLIO IDRAULICO',3,1,900)
# ---------- piatto oscillante e testa del rotore
for k in range(3):   # servocomandi fissi
    a=k*2*PI/3+.5;c,d=math.cos(a),math.sin(a);b=np.array((c*.30,3.12,d*.30));t=np.array((c*.205,3.445,d*.205));v=nor(t-b);tubi(DT,[b-v*.06,b+v*.17],.030,'grigio',12);tubi(DT,[b+v*.16,t],.014,'inox',10);torn(DT,[(.033,-.008),(.036,0),(.033,.008)],'acciaio',b+v*.165,verso(v),12);torn(DT,[(0,-.024),(.018,-.018),(.018,.018),(0,.024)],'acciaio',t,verso((-d,0,c)),10);tubo_(DT,[b+v*.04+np.array((c*.03,0,d*.03)),b+np.array((c*.10,.0,d*.10)),b+np.array((c*.12,-.10,d*.12))],.0075,'nero',10,6,1);tubo_(DT,[b+v*.12+np.array((c*.03,0,d*.03)),b+np.array((c*.09,.08,d*.05)),b+np.array((c*.14,-.09,d*.05))],.0060,'gomma',10,6)
a=.5+PI/3;c,d=math.cos(a),math.sin(a);tubi(DT,[(c*.22,3.20,d*.22),(c*.40,3.30,d*.40)],.016,'allu',8);tubi(DT,[(c*.40,3.30,d*.40),(c*.215,3.445,d*.215)],.014,'allu',8);torn(DT,[(.020,-.030),(.020,.030)],'acciaio',(c*.40,3.30,d*.40),verso((-d,0,c)),10)
for k in range(14):a=k*2*PI/14;bullone(DT,(math.cos(a)*.262,3.272,math.sin(a)*.262),SU_,.008,.007)
CI=('rosso','giallo','verdes','blus','bianco')
st=[]
for k in range(5):
    a=k*2*PI/5
    for da,rr in((-.42,.155),(-.16,.375),(.16,.375),(.42,.155)):st.append((math.cos(a+da*(1 if rr<.3 else .75))*rr,math.sin(a+da*(1 if rr<.3 else .75))*rr))
st=np.array(st);
for y in(.066,-.066):piatto(M_,st,(0,y,0),(1,0,0),(0,0,-1),.022,'allu',.005)
torn(M_,[(.118,.078),(.118,.092),(.100,.100),(.060,.104),(.060,.150),(.050,.158),(0,.160)],'grigio',(0,0,0),SU_,24)
for i in range(5):
    a=i*2*PI/5;c_,s_=math.cos(a),math.sin(a);X=np.array((c_,0,-s_));Zb=np.array((s_,0,c_));Y=np.array((0,1.,0));L=lambda r,y=0.,t=0.:X*r+Y*y+Zb*t
    for r,t in((.300,0),(.345,.030),(.345,-.030)):bullone(M_,L(r,.077,t),SU_,.012 if t==0 else .008,.012);bullone(M_,L(r,-.077,t),((1,0,0),(0,0,1),(0,-1,0)),.012 if t==0 else .008,.010)
    for r in(.415,.460,.505):
        for t in(-.055,.055):torn(M_,[(.013,-.055),(.013,.055)],'acciaio',L(r,0,t),SU_,8)
    # manicotto della pala con i due perni e la fascia colorata che dice quale pala e'
    box(M_,L(.485,0,0),(.055,.030,.044),'grigio',.012,2,(X,Y,Zb));anello(M_,.0165,.0052,CI[i],L(.305,-.176,.115),verso(nor(L(.40,-.03,.14)-L(.215,-.315,.09))),12,5)
    torn(M_,[(.018,-.026),(.020,0),(.018,.026)],'acciaio',L(.215,-.315,.09),verso(Zb),10);box(M_,L(.225,-.315,.05),(.030,.012,.045),'allu',.005,1,(X,Y,Zb))
    # leva del passo, smorzatore: corpo, stelo e snodi
    tubi(M_,[L(.40,-.03,.14),L(.445,-.012,.10),L(.480,.0,.045)],[.015,.018,.022],'allu',8,8);torn(M_,[(.021,-.024),(.021,.024)],'acciaio',L(.16,.05,.12),SU_,10);torn(M_,[(.021,-.024),(.021,.024)],'acciaio',L(.44,.05,.13),SU_,10);tubi(M_,[L(.20,.052,.133),L(.27,.055,.152)],.0335,'inox',12)
    # tubicino flessibile lungo il braccio
    tubi(M_,[L(.10,.112,0),L(.20,.125,-.03),L(.36,.095,-.045),L(.47,.040,-.035)],.0050,'nero',5,12);torn(M_,[(.024,0),(.030,.008),(.030,.022),(.020,.030),(0,.031)],'nero',L(.235,.090,0),SU_,12)
a=.4;c,d=math.cos(a),math.sin(a);tubi(M_,[(c*.09,-.13,d*.09),(c*.25,-.20,d*.25)],.013,'allu',8);tubi(M_,[(c*.25,-.20,d*.25),(c*.205,-.30,d*.205)],.012,'allu',8);torn(M_,[(.017,-.026),(.017,.026)],'acciaio',(c*.25,-.20,d*.25),verso((-d,0,c)),8);torn(M_,[(.092,-.155),(.098,-.150),(.098,-.112),(.092,-.107)],'grigio',(0,0,0),SU_,20,40,(1,1))
# pala: bordo d'attacco d'acciaio, bulloni di radice, alette di compenso
for x0,x1 in((2.0,5.9),):
    r2=[]
    for x in np.linspace(x0,x1,7):
        i=max(1,min(len(NP_)-1,next(k for k in range(len(NP_)) if NP_[k][0]>=x)));t=(x-NP_[i-1][0])/(NP_[i][0]-NP_[i-1][0]);cor,sp,tk,sw=[NP_[i-1][k]*(1-t)+NP_[i][k]*t for k in(1,2,3,4)];q=ala(cor,tk);le=np.r_[q[-4:],q[:5]]*(1.0,1.0);tw=math.radians(9-1.75*x);le=le+nor((le-np.array((.16*cor,0)))*(.35,1.6))*.0032;r2.append([(x,b*math.cos(tw)+a*math.sin(tw),a*math.cos(tw)-b*math.sin(tw)+sw) for a,b in le])
    r2=np.array(r2);g_=maglia(r2);h_=np.cross(g_[0][g_[1][4][1]]-g_[0][g_[1][4][0]],g_[0][g_[1][4][2]]-g_[0][g_[1][4][0]]);ar_('pal',g_ if h_[2]>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'inox',ang=60)
for x in(.05,.11,.17):
    for z in(-.045,.030):torn('pal',[(.010,-.052),(.010,.052)],'acciaio',(x,0,z),SU_,8)
for x in(3.6,4.1,4.6):box('pal',(x,-.012,-.315),(.10,.0012,.022),'pala',.001,1)
# rotore di coda: aste del passo e crociera
torn('cod',[(.022,.085),(.022,.170),(.034,.175),(.034,.190),(0,.195)],'acciaio',(0,0,0),VX,12)
for i in range(4):
    a=i*PI/2;Y=np.array((0,math.cos(a),math.sin(a)));Zb=np.array((0,-math.sin(a),math.cos(a)));tubi('cod',[np.array((.182,0,0)),np.array((.182,0,0))+Y*.075+Zb*.03],.010,'acciaio',7);tubi('cod',[np.array((.182,0,0))+Y*.075+Zb*.03,np.array((.03,0,0))+Y*.185+Zb*.055],.0075,'inox',7);bullone('cod',np.array((.095,0,0))+Y*.060+Zb*.0,VX,.008,.007)
# ---------- verricello: tamburo con le alette, motore, braccio imbullonato, tubi, guida coi rulli, faretto, gancio con molla
c0=np.array((-1.42,2.86,.56))
for z in np.linspace(-.225,-.150,5):torn(DT,[(.128,z),(.137,z+.003),(.137,z+.009),(.128,z+.012)],'bianco',c0,None,26,35,(0,0))
for z,sg in((-.271,-1),(.271,1)):
    for k in range(8):a=k*PI/4;bullone(DT,c0+np.array((math.cos(a)*.092,math.sin(a)*.092,z-.002*sg)),((1,0,0),(0,sg,0),(0,0,sg)),.007,.006)
torn(DT,[(.055,0),(.060,.012),(.060,.070),(.050,.085),(.020,.092),(0,.092)],'grigio',c0+np.array((.02,.03,.265)),None,18);box(DT,c0+np.array((.075,-.085,.20)),(.040,.040,.055),'grigio',.012,2)
for k in range(3):anello(DT,.062,.004,'grigio',c0+np.array((.02,.03,.290+.018*k)),None or ((1,0,0),(0,1,0),(0,0,1)),18,4)
tubo_(DT,[c0+np.array((.10,-.09,.23)),c0+np.array((.22,-.11,.28)),c0+np.array((.44,.0,.30)),c0+np.array((.64,.06,.26))],.0125,'gomma',18,7,3);tubo_(DT,[c0+np.array((.06,.06,.33)),c0+np.array((.20,.07,.36)),c0+np.array((.46,.09,.33)),c0+np.array((.66,.10,.27))],.0085,'rosso',18,6,3);tubo_(DT,[c0+np.array((.04,.12,.24)),c0+np.array((.22,.18,.22)),c0+np.array((.50,.17,.20)),c0+np.array((.68,.10,.20))],.0070,'nero',18,6,3)
q=_terna((-.772,2.90,.56),(-1,.10,0));prisma(DT,q,rett(.30,.085,.02,3),.014,'allu',0,0,0,.004)
for x in(-.26,-.09,.09,.26):
    for y in(-.055,.055):bullone(DT,q.p(x,y,.014),q.A,.011,.009)
for a,b in(((-1.05,2.98,.72),(-1.10,2.86,.46)),((-1.24,2.965,.665),(-1.26,2.885,.53))):tubi(DT,[a,b],.018,'allu',8)
stampa(piana_(_terna(c0+np.array((-.1275,0,-.02)),(-1,0,0)),0,0,.018),.080,.026,'st|ATTENZIONE/CAVO IN MOVIMENTO|#c81a0e',ris=900)
# Collari di protezione, anelli di ritegno e raccordi del verricello
for z,r in ((-.238,.125),(.081,.125),(.135,.145),(.222,.145)):
    torn(DT,[(r,z-.009),(r+.004,z-.007),(r+.004,z+.007),(r,z+.009)],'grigio',c0,None,32,45,(0,0))
for a in np.arange(12)*PI/6:
    an=np.array((math.cos(a),math.sin(a),0))
    bullone(DT,c0+an*.148+(0,0,.135),verso(an),.005,.005)
for z in (.165,.194):
    anello(DT,.145,.0035,'giallo',c0+(0,0,z),rx(0),36,5)
# Piastrina per il cartello, altrimenti sospeso davanti al tamburo
box(DT,c0+(-.131,0,-.02),(.013,.035,.086),'bianco',.009,2)
for z in (-.115,.10):
    anello(DT,.128,.004,'inox',c0+(0,0,z),rx(0),30,5)
# testa di guida: due rulli, tampone, faretto rivolto in basso
for t in(-.030,.030):torn(DT,[(.014,-.032),(.010,-.024),(.010,.024),(.014,.032)],'inox',(HX+t,HY+.022,HZ),None,10)
torn(DT,[(.026,-.012),(.044,-.008),(.046,.006),(.040,.012)],'gomma',(HX,HY-.018,HZ),SU_,18,40,(0,0));o=np.array((-1.30,2.695,.86));tubi(DT,[o+np.array((.03,.13,-.03)),o+np.array((.01,.05,0))],.010,'acciaio',7);torn(DT,[(0,-.055),(.030,-.052),(.046,-.020),(.050,.020),(.046,.024),(.044,.014)],'nero',o,verso((-.25,-1,.0)),18,40,(1,0));torn(DT,[(.044,.014),(0,.011)],'lente',o,verso((-.25,-1,0)),18,40,(0,1))
n='gan';torn(n,[(.020,.108),(.034,.104),(.036,.090),(.036,.060),(.030,.048)],'gomma',(0,0,0),SU_,18,40,(0,0));torn(n,[(.018,-.074),(.024,-.080),(.024,-.092),(.016,-.098)],'inox',(0,0,0),SU_,14)
tubi(n,[(-.030,-.150,.0),(-.004,-.128,.0),(.024,-.133,.0)],[.0055,.0075,.0055],'inox',7,8);torn(n,[(.0085,-.012),(.0085,.012)],'acciaio',(.026,-.133,0),None,8);torn(n,[(.050,-.034),(.0585,-.030),(.0585,-.020),(.050,-.016)],'nero',(0,0,0),SU_,22,40,(0,0))
# ---------- gondole: portelli, sacche dei galleggianti, zattera con maniglia, tappi, golfari
for s in(1,-1):
    for z in(-.72,-1.05,-1.55,-2.02):   # sacche allacciate: cuciture e asole
        for k in(-1,0,1):a=.35*k;torn(DT,[(.0075,0),(.0040,.003),(0,.0015)],'ottone',(s*(1.555+.086*math.cos(a)),.88+.086*math.sin(a),z),verso((s*math.cos(a),math.sin(a),0)),8)
    for t in(.45,-.45):tubi(DT,[(s*(1.555+.087*math.cos(t)),.88+.087*math.sin(t),z) for z in np.linspace(-.76,-2.04,20)],.0042,'cima',5)
    stampa(lambda a,b:((s*(1.555+.0875*math.cos(b/.0875)),.88+.0875*math.sin(b/.0875),-1.18-s*a),(s*math.cos(b/.0875),math.sin(b/.0875),0)),.165,.018,'st|GALLEGGIANTE|#f2c81a',2,3,600)
    tubo_(DT,[(s*1.50,.95,-.60),(s*1.47,1.03,-.42),(s*1.40,1.09,-.30)],.010,'nero',12,6,2)
    # contenitore della zattera sul dorso, con la maniglia rossa
    P0,N0=gon(-2.34,PI/2-.10,s);q=Piano(P0,np.cross((0,0,1),N0)*1.,(0,0,1));cuscino_(DT,q.p(0,0,.012),(.155,.300,.052),'bianco',q.A,None,.36,.26,34,12);
    for y in(-.18,.18):cinghia(DT,[q.p(-.150,y,.02),q.p(-.10,y,.062),q.p(0,y,.068),q.p(.10,y,.062),q.p(.150,y,.02)],q.Z,.034,.0025,'cinghia',12);fibbia(DT,q.sub(.04,y,.070),0,0,.022,.018)
    tubi(DT,[q.p(-.05,-.055,.066),q.p(-.05,-.055,.090),q.p(.05,-.055,.090),q.p(.05,-.055,.066)],.0070,'rosso',7,14);stampa(piana_(q,0,.045,.0685),.095,.036,'st|ZATTERA/TIRARE PER GONFIARE|#c81a0e',ris=800)
    for z,qa in((-.52,PI*.5),(-3.00,PI*.5)):p0,n0=gon(z,qa,s);anello(DT,.022,.0055,'acciaio',p0+n0*.020,(np.array((1.,0,0)),n0,np.array((0,0,1.))),14,5);torn(DT,[(.022,0),(.022,.004),(0,.005)],'allu',p0,verso(n0),14)
    stampa(skg(-.20,PI/2-.05,s,.0055),.20,.020,'st|NON CALPESTARE FUORI|#e8b90c',3,1,600);p0,n0=gon(-2.78,.45,s);torn(DT,[(.034,0),(.034,.004),(.028,.007),(0,.008)],'allu',p0,verso(n0),16)
    for z in(-1.12,-1.78):p0,n0=gon(z,-1.02,s);q=_terna(p0,n0);cerniera(DT,q,0,0,.040,'arancio')
    # lucciola di via col suo piedino
    p0=np.array((s*1.505,.972,-.18));torn(DT,[(.055,-.02),(.058,0),(.050,.006)],'nero',p0,verso((s,0.2,.5)),16,40,(0,0))
# ---------- telecamera e faro cercatore: forcelle, cavi, piastre
tubi(DT,[(-.45,.76,3.18),(-.62,.735,3.18)],.030,'grigio',10);tubo_(DT,[(-.56,.79,3.10),(-.60,.74,3.04),(-.63,.66,3.05),(-.62,.62,3.10)],.009,'gomma',14,6,1);tubi(DT,[(-.76,.60,3.18),(-.76,.70,3.18),(-.62,.730,3.18),(-.48,.70,3.18),(-.48,.60,3.18)],.014,'grigio',8,18)
for k in range(8):a=k*PI/4+.2;bullone(DT,(math.cos(a)*.130,.835,3.96+math.sin(a)*.130),((1,0,0),(0,0,1),(0,-1,0)),.007,.006)
tubo_(DT,[(.10,.80,3.90),(.16,.76,3.86),(.20,.82,3.80)],.010,'nero',10,6,1)
