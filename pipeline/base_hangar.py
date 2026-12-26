# Hangar vissuto: elicottero di riserva in manutenzione (lo mette il gioco, qui ci sono ponteggi e attrezzi), parete dei soccorsi, moto d'acqua, impianti, segnaletica. Gira nell'ambito di base3d.py, pezzo H
AEX,AEZ=8.2,-30.6       # dove sta l'A-05, muso verso il portone
def riga_p(x0,z0,x1,z1,w,mat,y=.020):d=np.array((x1-x0,z1-z0),float);l=np.linalg.norm(d);d/=l;t=np.array((-d[1],d[0]))*w;quad(H,[(x0+t[0],Y0+y,z0+t[1]),(x1+t[0],Y0+y,z1+t[1]),(x1-t[0],Y0+y,z1-t[1]),(x0-t[0],Y0+y,z0-t[1])],mat)
x0,x1,z0,z1=AEX-3.1,AEX+3.1,-39.6,-25.6
for a in((x0,z0,x1,z0),(x1,z0,x1,z1),(x1,z1,x0,z1),(x0,z1,x0,z0)):riga_p(*a,.05,'giallo')
for k in range(9):riga_p(x0+.62*k+.3,z1+.05,x0+.62*k+.75,z1+.55,.07,'giallo')
riga_p(-1.55,-40.2,-1.55,-21.4,.035,'bianco');riga_p(-.45,-40.2,-.45,-21.4,.035,'bianco');[eti(H,su(-1.0,z,.0215,PI/2),0,0,.42,.30,'freccia_p','qua',.0,180) for z in(-24.4,-29.8,-36.8)]
eti(H,su(AEX,-24.6,.0215),0,0,.62,.62,'numero|A-05','qua',.0,170,None,PI)
# ponteggi ai due lati, con scala, parapetto, ruote e cartello
for s in(-1,1):
    X0=AEX+s*2.28;q=Piano((X0,Y0,-31.4),(s,0,0),(0,0,s));box(H,(X0,Y0+2.02,-31.4),(.46,.03,1.75),'antis',.008,1);[box(H,(X0+a*.45,Y0+1.97,-31.4),(.025,.055,1.76),'giallo',.006,1) for a in(-1,1)]
    for a in(-1,1):
        for z in(-33.05,-29.75):tubi(H,[(X0+a*.45,Y0+.14,z),(X0+a*.45,Y0+1.95,z)],.028,'giallo',8);torn(H,[(.085,-.022),(.085,.022)],'nero',(X0+a*.45,Y0+.09,z),VX,14)
        tubi(H,[(X0+a*.45,Y0+.34,-33.05),(X0+a*.45,Y0+.34,-29.75)],.020,'giallo',6);tubi(H,[(X0+a*.45,Y0+.34,-33.05),(X0+a*.45,Y0+1.90,-31.4),(X0+a*.45,Y0+.34,-29.75)],.016,'giallo',6)
    for z in(-33.05,-29.75):tubi(H,[(X0-.45,Y0+.34,z),(X0+.45,Y0+.34,z)],.020,'giallo',6)
    e=X0+s*.45
    for y in(2.55,3.05):tubi(H,[(e,Y0+y,-33.05),(e,Y0+y,-29.68),(X0-s*.45,Y0+y,-29.68)],.021,'giallo',7)
    for x_,z in((e,-33.05),(e,-31.4),(e,-29.68),(X0-s*.45,-29.68)):tubi(H,[(x_,Y0+2.0,z),(x_,Y0+3.05,z)],.021,'giallo',7)
    for k_ in range(9):t=k_/9;box(H,(X0,Y0+2.02*(1-t)-.03,-33.12-1.55*t-.10),(.36,.012,.095),'allu',.004,1)
    for a in(-1,1):tubi(H,[(X0+a*.38,Y0+2.0,-33.12),(X0+a*.38,Y0+.05,-34.78)],.026,'giallo',7);tubi(H,[(X0+a*.38,Y0+3.0,-33.10),(X0+a*.38,Y0+1.05,-34.75),(X0+a*.38,Y0+.2,-34.70)],.018,'giallo',7,16)
    eti(H,par(e+s*.022,2.32,-31.4,'+x' if s>0 else '-x'),0,0,.60,.10,'t|NON SALIRE CON LE PALE MONTATE|n|g','qua',.002,300)
# faretti su treppiede puntati sul mozzo, prolunga gialla per terra
for x,z,h in((AEX-3.9,-28.6,2.3),(AEX+3.75,-34.2,2.5)):
    p_=np.array((x,Y0,z));[tubi(H,[p_+(0,.95,0),p_+(math.cos(a)*.55,.02,math.sin(a)*.55)],.014,'nero',6) for a in(.3,2.4,4.5)];tubi(H,[p_+(0,.35,0),p_+(0,h,0)],.018,'nero',7);d=nor(np.array((AEX,Y0+3.3,-31.))-(p_+(0,h,0)));A_=lambda:0
    for s in(-1,1):lampara(H,p_+np.cross(d,(0,1,0))*s*.24+(0,h+.12,0),d,LAMPA,13.,.10)
tubo_(H,[(AEX-3.9,Y0+.035,-28.6),(AEX-4.6,Y0+.035,-28.2),(AEX-5.6,Y0+.035,-29.3),(AEX-6.8,Y0+.035,-28.4),(AEX-8.2,Y0+.035,-27.9),(-2.1,Y0+.035,-27.7)],.011,'giallo',46,5)
# carrello degli attrezzi aperto, sgabello con le ruote, tavolo dei pezzi smontati
q=su(AEX-3.95,-32.2,0,PI/2-.2);box(H,q.p(0,0,.50),(.36,.23,.36),'rosso',.015,2,q.A);box(H,q.p(0,0,.885),(.375,.245,.022),'nero',.008,1,q.A);[torn(H,[(.05,-.018),(.05,.018)],'nero',q.p(a*.30,b*.18,.06),(q.Y,q.Z,q.X),12) for a in(-1,1) for b in(-1,1)]
for j,(y,o_) in enumerate(((.78,.30),(.62,.12),(.46,.0),(.28,.0))):box(H,q.p(0,-.02-o_,y),(.33,.21,.055),'rosso',.006,1,q.A) if o_==0 else (box(H,q.p(0,-.02-o_,y-.05),(.33,.21,.008),'nero',.003,1,q.A),[box(H,q.p(a*.325,-.02-o_,y),(.006,.21,.055),'rosso',.002,1,q.A) for a in(-1,1)],box(H,q.p(0,-.23-o_,y),(.335,.010,.062),'rosso',.004,1,q.A),[tubi(H,[q.p(-.26+.075*i,-.02-o_-.13,y-.035),q.p(-.26+.075*i,-.02-o_+.10,y-.035)],.007+.003*(i%3),'acciaio',5) for i in range(8)]);tubi(H,[q.p(-.24,-.255-o_,y+.02),q.p(.24,-.255-o_,y+.02)],.008,'inox',6)
[tubi(H,[q.p(-.25+.09*i,-.12,.915),q.p(-.22+.09*i,.12,.915)],.007+.004*(i%2),('acciaio','inox','rosso')[i%3],6) for i in range(6)]
q=su(AEX-3.4,-30.2,0,.3);torn(H,[(.17,0),(.18,.02),(.17,.05),(0,.055)],'nero',q.p(0,0,.42),SU_,20);tubi(H,[q.p(0,0,.08),q.p(0,0,.42)],.02,'inox',8);[tubi(H,[q.p(0,0,.09),q.p(math.cos(a)*.22,math.sin(a)*.22,.05)],.014,'nero',6) for a in np.arange(5)*1.2566]
q=su(12.6,-28.2,0,.12);box(H,q.p(0,0,.84),(.95,.42,.022),'blus',.008,1,q.A);[tubi(H,[q.p(a*.88,b*.36,0),q.p(a*.88,b*.36,.83)],.02,'grigio',7) for a in(-1,1) for b in(-1,1)]
torn(H,[(.05,0),(.15,0),(.15,.05),(.13,.06),(.13,.09),(.07,.10),(.05,.10)],'inox',q.p(-.55,.05,.865),SU_,30,30,(0,0));torn(H,[(.0,0),(.10,0),(.10,.13),(.06,.15),(.06,.20),(0,.20)],'acciaio',q.p(-.10,-.10,.865),SU_,20);[torn(H,[(.02,0),(.045,0),(.045,.03),(.02,.03)],'ottone',q.p(.18+.11*(i%3),-.20+.13*(i//3),.865),SU_,14,40,(0,0)) for i in range(6)];eti(H,Piano(q.p(.68,.02,.862),q.X,q.Y),0,0,.16,.22,'check|SMONTAGGIO MOZZO','qua',.003,620,None,.12)
torn(H,[(.32,-.03),(.36,-.02),(.36,.02),(.32,.03)],'inox',(12.2,Y0+.38,-28.3),VX,30,40,(0,0));torn(H,[(.05,-.05),(.09,-.04),(.09,.04),(.05,.05)],'acciaio',(12.2,Y0+.38,-28.3),VX,18);[box(H,np.array((12.2,Y0+.38,-28.3))+(0,.20*math.sin(a),.20*math.cos(a)),(.008,.13,.020),'inox',.003,1,((1,0,0),(0,math.sin(a),math.cos(a)),(0,-math.cos(a),math.sin(a)))) for a in np.arange(18)*PI/9]
# ---------- parete dei soccorsi: barelle, cestello, imbracature, caschi, cime, pinne
XP=HX1-.34
for z in(-31.9,-27.1):box(H,(XP,Y0+1.15,z),(.03,1.15,.05),'grigio',.006,1)
for y in(.95,1.62,2.25):box(H,(XP-.02,Y0+y,-29.5),(.022,.05,2.42),'grigio',.006,1)
box(H,(XP-.20,Y0+2.32,-29.5),(.20,.016,2.42),'legno',.006,1);eti(H,par(XP-.05,1.98,-29.5,'-x'),0,0,.95,.10,'insegna|MATERIALE DI SOCCORSO|#f3f2ec|#dd3d0c','qua',.0,300)
def barella_(n,q):   # barella a conchiglia: orlo di tubo, traverse, fondo. q: X lunga, Y larga, Z verso l'alto
    a=np.linspace(0,2*PI,29);C=np.array([q.p(.98*np.sign(math.cos(t))*abs(math.cos(t))**.55,.27*np.sign(math.sin(t))*abs(math.sin(t))**.75,.17) for t in a]);tubi(n,C,.016,'arancio',7);C2=np.array([q.p(.90*np.sign(math.cos(t))*abs(math.cos(t))**.55,.17*np.sign(math.sin(t))*abs(math.sin(t))**.75,.0) for t in a]);tubi(n,C2,.011,'arancio',6)
    for x in(-.75,-.45,-.15,.15,.45,.75):w=.27*max(.2,1-abs(x/.98)**3.6)**.6;tubi(n,[q.p(x,-w,.17),q.p(x,-w*.68,.02),q.p(x,0,-.005),q.p(x,w*.68,.02),q.p(x,w,.17)],.009,'arancio',5,12)
    [box(n,q.p(x,0,.075),(.028,.25,.006),'nero',.002,1,q.A) for x in(-.55,.02,.55)];cuscino_(n,q.p(0,0,.035),(.84,.17,.030),'petrolio',q.A,None,.3,.3,20,8)
for i,z in enumerate((-31.35,-30.62)):q=Piano((XP-.10,Y0+1.02,z),(0,1.,0),(0,0,1.));q=Piano(q.o,q.X,q.Y if np.cross(q.X,q.Y)[0]<0 else -q.Y);barella_(H,q)
def cestello(n,o,rot=0.):
    q=su(o[0],o[2],o[1],rot);L,W_,h=.52,.32,.44
    for y,m in((0,'inox'),(h*.5,'inox'),(h,'arancio')):tubi(n,[q.p(a*L,b*W_,y) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],.014,m,6)
    [tubi(n,[q.p(a,b*W_,0),q.p(a,b*W_,h)],.007,'inox',5) for a in np.linspace(-L,L,9) for b in(-1,1)];[tubi(n,[q.p(a*L,b,0),q.p(a*L,b,h)],.007,'inox',5) for a in(-1,1) for b in np.linspace(-W_,W_,6)[1:-1]];[tubi(n,[q.p(a,-W_,0),q.p(a,W_,0)],.007,'inox',5) for a in np.linspace(-L,L,9)[1:-1]]
    [tubi(n,[q.p(a*L,b*W_,h),q.p(0,0,h+.78)],.010,'inox',6) for a in(-1,1) for b in(-1,1)];anello(n,.040,.010,'acciaio',q.p(0,0,h+.82),(q.X,q.Z,q.Y),16,6);[torn(n,[(.0,-.30),(.075,-.28),(.085,-.20),(.085,.20),(.075,.28),(0,.30)],'arancio',q.p(a*(L+.09),0,h*.62),(q.X,q.Z,-q.Y),14) for a in(-1,1)]
cestello(H,(XP-.62,0.,-28.05),.25)
def imbraco(n,q,m='telo'):   # imbracatura appesa: spallacci, cosciali, fibbie
    for s in(-1,1):tubi(n,[q.p(0,0,.02),q.p(s*.12,-.10,.05),q.p(s*.15,-.32,.05),q.p(s*.10,-.50,.05),q.p(0,-.52,.06)],.016,m,6,16);tubi(n,[q.p(s*.02,-.52,.05),q.p(s*.16,-.62,.05),q.p(s*.15,-.84,.05),q.p(s*.04,-.80,.06),q.p(s*.02,-.52,.05)],.015,'nero',6,18)
    box(n,q.p(0,-.36,.06),(.145,.030,.010),m,.004,1,q.A);anello(n,.030,.007,'acciaio',q.p(0,-.40,.085),(q.X,q.Y,q.Z),14,5);box(n,q.p(.08,-.36,.075),(.022,.022,.008),'acciaio',.003,1,q.A)
q=par(XP-.04,0,-29.5,'-x')
for i in range(5):imbraco(H,q.sub(.35-.36*i if 0 else -1.05+.0-.0+.36*i-.55,1.62,.03),('telo','giallo','telo','rosso','telo')[i])
for i in range(6):casco(H,(XP-.20,Y0+2.335,-31.6+.40*i),PI,('bianco','arancio','bianco','giallo','rosso','bianco')[i]) if 0 else None
for i in range(4):rotolo(H,(XP-.07,Y0+1.30-.0*i,-28.95+.36*i),((0,0,1.),(0,1.,0),(-1.,0,0)),.13,.012,5,('cima','arancio','cima','giallo')[i],2)
[borsa(H,Piano((XP-.20,Y0+2.34,-31.3+.78*i),(0,0,1.),(-1.,0,0)),0,0,.30,.15,.14,('telo','oliva','petrolio','telo','giallo')[i],('MEDICO','CIME','VERRICELLO','TUFFO','RADIO')[i],1,0) for i in range(5)]
# ---------- moto d'acqua sul carrello
def motoacqua(n,q,m1='arancio',m2='bianco'):   # q: X di lato, Y avanti, Z in alto; lunga 3,0
    sec=[(-1.45,.40,.30,.16),(-1.1,.52,.44,.05),(-.5,.56,.48,.02),(.2,.55,.50,.02),(.8,.46,.50,.06),(1.2,.30,.52,.16),(1.48,.08,.54,.34)];P=[]
    for y,w,h,k in sec:P.append([q.p(x,y,z) for x,z in((-w,h),(-w*1.04,h*.86),(-w*.86,k+.10),(0,k-.02),(w*.86,k+.10),(w*1.04,h*.86),(w,h))])
    def due(P,m,ang=50):
        g_=maglia(np.array(P));t_=tri(g_[1]);c0=g_[0].mean(0);nn_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]);f=((g_[0][t_].mean(1)-c0)*nn_).sum()>0;ar_(n,g_ if f else (g_[0],[a[::-1] for a in g_[1]],g_[2]),m,ang=ang)
    due(P,m1);D_=[]
    for y,w,h,k in ((-1.45,.40,.30,.02),(-1.1,.52,.44,.0),(-.5,.56,.48,.02),(.1,.55,.50,.10),(.55,.50,.50,.26),(.95,.38,.52,.24),(1.25,.24,.53,.10),(1.48,.08,.54,.02)):D_.append([q.p(x,y,z) for x,z in((-w,h),(-w*.62,h+k*.7),(0,h+k),(w*.62,h+k*.7),(w,h))])
    due(D_,m2);quad(n,[q.p(x,-1.45,z) for x,z in((-.40,.30),(.40,.30),(.40,.26),(.30,.17),(0,.14),(-.30,.17),(-.40,.26))][::-1],'nero');quad(n,[q.p(x,-1.45,z) for x,z in((-.40,.30),(.40,.30),(.40,.26),(.30,.17),(0,.14),(-.30,.17),(-.40,.26))],'nero')
    cuscino_(n,q.p(0,-.42,.68),(.17,.72,.13),'nero',q.A,None,.45,.35,24,10);cuscino_(n,q.p(0,-.62,.80),(.155,.42,.07),'gomma',q.A,None,.5,.4,18,8);tubi(n,[q.p(0,.52,.72),q.p(0,.34,.96)],.045,'nero',8);tubi(n,[q.p(-.36,.24,1.02),q.p(-.18,.34,1.0),q.p(0,.36,.99),q.p(.18,.34,1.0),q.p(.36,.24,1.02)],.016,'nero',8,14);[tubi(n,[q.p(s*.27,.28,1.012),q.p(s*.39,.22,1.024)],.022,'gomma',8) for s in(-1,1)];cuscino_(n,q.p(0,.56,.86),(.16,.10,.05),'vetroc',q.A,None,.6,.6,14,8)
    [box(n,q.p(s*.565,-.15,.44),(.018,1.10,.030),'gomma',.01,1,q.A) for s in(-1,1)];[tubi(n,[q.p(s*.14,-1.20,.50),q.p(s*.14,-1.42,.66),q.p(0,-1.44,.70)],.014,'inox',6,10) for s in(-1,1)];[eti(n,Piano(q.p(s*.578,.42,.36),q.Y*s if s>0 else -q.Y,q.Z),0,0,.30,.065,'t|SOCCORSO|b|'+LIV_A,'qua',.002,380) for s in(-1,1)]
LIV_A='#dd3d0c'
q=su(.95,-35.9,0,.22);motoacqua(H,q.sub(0,0,.24));[box(H,q.p(s*.34,0,.24),(.035,1.15,.035),'inox',.008,1,q.A) for s in(-1,1)];[box(H,q.p(0,y,.20),(.42,.03,.03),'inox',.006,1,q.A) for y in(-.8,.7)];[torn(H,[(.13,-.05),(.15,-.03),(.15,.03),(.13,.05)],'gomma',q.p(s*.50,-.35,.15),(q.Y,q.Z,q.X),18) for s in(-1,1)];tubi(H,[q.p(0,1.1,.22),q.p(0,1.95,.34)],.025,'inox',7)
# ---------- impianti, bacheche, pulizia
box(H,(HX0+.14,Y0+1.62,-24.75),(.10,.52,.38),'grigio',.01,1);eti(H,par(HX0+.245,1.72,-24.75,'+x'),0,0,.12,.10,'pericolo|QUADRO ELETTRICO','qua',.002,560);[tubi(H,[(HX0+.10,Y0+2.14,-24.95+.12*i),(HX0+.10,Y0+HE-.4,-24.95+.12*i)],.014,'grigio',6) for i in range(4)]
q=par(HX0+.17,0,-29.75,'+x');quadretto_=lambda pi,x,y,hx,hy,nm,ris=520:(cornicetta(H,pi,x,y,hx,hy,hx+.022,hy+.022,.020,'allu',0,.004,.002,.006),eti(H,pi,x,y,hx,hy,nm,'qua',.012,ris));quadretto_(q,0,1.85,.62,.44,'lavagna|2');quadretto_(q,1.12,1.95,.22,.31,'testo|SICUREZZA|#f1efe4|#c81a0e|9');quadretto_(q,-1.10,1.95,.22,.31,'turni')
eti(H,par(HX0+.17,2.50,-22.35 if 0 else -21.94,'+x'),0,0,.26,.13,'uscita','qual',.004,460);eti(H,par(HXC-3.2,3.05,HZ0+.19,'+z'),0,0,.34,.34,'orologio|7.35','qua',.004,420,cerchio(.34,32));[estintore(H,p__,.46,.078,'rosso',(0,1,0),v_) for p__,v_ in(((HX0+.42,Y0+.0,-23.55),(1,0,0)),((HX1-.42,Y0,-25.9),(-1,0,0)))]
tubi(H,[(HX1-1.6,Y0+6.35,HZ0+.6),(HX1-1.6,Y0+6.35,HZ1-1.2)],.24,'allu',18);[torn(H,[(.25,-.02),(.265,0),(.25,.02)],'grigio',(HX1-1.6,Y0+6.35,z),None,18,40,(0,0)) for z in(-37.,-33.4,-29.8,-26.2,-22.6)];[box(H,(HX1-1.6,Y0+6.02,z),(.20,.10,.12),'grigio',.01,1) for z in(-35.2,-28.,-24.4)]
for z in(-27.6,-35.6):o=np.array((HX0+.95,Y0+4.75,z));box(H,o,(.40,.38,.42),'bianco',.03,2);torn(H,[(.30,0),(.31,.02),(.29,.02)],'nero',o+(.405,0,0),((0,0,1.),(0,1.,0),(1.,0,0)),22,40,(0,0));[box(H,o+(.41,-.26+.075*i,0),(.012,.006,.30),'grigio',.002,1) for i in range(8)];tubi(H,[o+(-.40,.2,0),o+(-.75,.2,0)],.05,'grigio',8)
[tubi(H,[(HX0+.42+.07*i,Y0+.02,-34.05-.10*i),(HX0+.24,Y0+1.45,-34.05-.10*i)],.012,('legno','giallo')[i],6) for i in range(2)];box(H,(HX0+.44,Y0+.06,-34.05),(.05,.05,.17),'cima',.02,1);torn(H,[(0,0),(.13,0),(.16,.28),(.15,.28),(.12,.02),(0,.02)],'blus',(HX0+.62,Y0,-33.55),SU_,18);torn(H,[(0,0),(.20,0),(.23,.62),(.24,.64),(.22,.66),(0,.70)],'rosso',(HX0+.55,Y0,-23.05 if 0 else -30.95-.0,),SU_,18)
torn(H,[(.10,0),(.10,.03),(.075,.06),(.07,.12),(0,.15)],'arancio',(HXC,Y0+5.62,HZ1-.30),((1,0,0),(0,0,1),(0,-1,0)),16)
# fuori dal portone: paracarri a strisce e lampeggiante d'allarme
for s in(-1,1):
    for x in(OV-.45,OV+3.35):
        o=np.array((HXC+s*x,Y0,HZ1+.95));[torn(D,[(.085,a),(.085,b)],m,o,SU_,14,40,(0,0)) for a,b,m in((0,.22,'giallo'),(.22,.44,'nero'),(.44,.66,'giallo'),(.66,.88,'nero'),(.88,1.05,'giallo'))];torn(D,[(.085,1.05),(.06,1.10),(0,1.12)],'giallo',o,SU_,14,40,(0,1)) if x<15.4 else None
ALL=[HXC,Y0+5.98,HZ1+.42];torn(D,[(.11,0),(.11,.03),(.08,.05)],'nero',ALL,SU_,16);torn(D,[(.075,.05),(.08,.14),(.05,.20),(0,.21)],'arancio',ALL,SU_,16)
