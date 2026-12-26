# Piazzale, facciate, tetti e pontile: la roba di tutti i giorni. Pezzo 'cor' (dettagli che si vedono da vicino). Gira nell'ambito di base3d.py
K='cor'
def paletto(x,z,h=.95,m='bianco'):torn(K,[(.15,0),(.15,.03),(.05,.05)],'nero',(x,Y0,z),SU_,14);torn(K,[(.032,.04),(.032,h),(.045,h+.01),(.045,h+.06),(0,h+.075)],m,(x,Y0,z),SU_,10)
def catena(a,b,f=.20):a,b=np.asarray(a,float),np.asarray(b,float);m=(a+b)/2-np.array((0,f*2,0));C=curva([a,(a+m)/2-np.array((0,f*.15,0)),(a+b)/2-np.array((0,f,0)),(b+m)/2-np.array((0,f*.15,0)),b],13);[tubi(K,[p_,q_],.011 if i%2 else .015,'rosso' if (i//2)%2 else 'bianco',5) for i,(p_,q_) in enumerate(zip(C,C[1:]))]
for L_ in([(-13.0,-12.15),(-11.2,-12.15),(-9.4,-12.15),(-7.6,-12.15)],[(7.4,-12.2),(9.2,-12.2),(11.0,-12.2)],[(-12.3,-9.2),(-12.3,-7.9)] if 0 else [(-15.2,2.4),(-15.2,4.2),(-15.2,6.0)]):
    [paletto(*a) for a in L_];[catena((a[0],Y0+.93,a[1]),(b[0],Y0+.93,b[1])) for a,b in zip(L_,L_[1:])]
# segnali: piazzola, divieti, direzioni
def palo_seg(x,z,rot,L):   # palo con uno o piu' cartelli [(y, hx, hy, etichetta, tondo)]
    q=su(x,z,0,rot);tubi(K,[q.o,q.p(0,0,2.45)],.028,'grigio',9);torn(K,[(.12,0),(.12,.02),(.05,.04)],'grigio',q.o,SU_,14);q2=Piano(q.p(0,-.045,0),q.X,q.Z)
    for y,hx,hy,nm,to in L:
        C=cerchio(hx,26) if to else rett(hx,hy,.02,2);prisma(K,q2.sub(0,0,.010),C,.006,'grigio',0,y,0,.002);prisma(K,Piano(q2.p(0,y,.0105),-q2.X,q2.Y),C,.0025,'grigio',0,0,0,.001);eti(K,q2,0,y,hx*.985,hy*.985,nm,'qua',.0165,420,cerchio(hx*.985,26) if to else None)
palo_seg(-15.6,-12.6,0,[(2.12,.30,.30,'divieto|10',1),(1.62,.36,.14,'t|SOLO MEZZI/DI SOCCORSO|n|b',0)]);palo_seg(11.9,12.7,-2.3,[(2.05,.34,.30,'attenti|ELICA',0),(1.60,.38,.14,'t|NON OLTREPASSARE/CON ROTORE ACCESO|b|#c81a0e',0)]);palo_seg(-12.6,-9.9,PI*.5+.0,[(2.25,.55,.11,'direz|HANGAR|d','' and 1),(1.99,.55,.11,'direz|SEDE E TORRE|d',0),(1.73,.55,.11,'direz|PONTILE|s',0)])
palo_seg(-6.75,-20.6,PI,[(2.05,.24,.32,'raduno',0)])
# stendino delle mute, davanti al deposito: le mute le fa dondolare il gioco (pezzo tut)
SX,SZ=-16.75,3.6
for z in(SZ-1.5,SZ+1.5):tubi(K,[(SX-.45,Y0,z),(SX,Y0+2.05,z),(SX+.45,Y0,z)],.026,'inox',8);tubi(K,[(SX-.24,Y0+1.0,z),(SX+.24,Y0+1.0,z)],.016,'inox',6)
tubi(K,[(SX,Y0+2.05,SZ-1.62),(SX,Y0+2.05,SZ+1.62)],.024,'inox',9);TUT=[[SX,Y0+2.05,SZ-1.15+.77*i] for i in range(4)];tuta('tut',Piano((0,-.03,0),(0,0,1.),(0,1.,0)),'telo','gomma');prisma(K,su(SX,SZ,.0),rett(.55,1.65,.05,2),.018,'antis')
torn(K,[(0,0),(.17,0),(.20,.30),(.19,.30),(.16,.02),(0,.02)],'nero',(SX+.62,Y0,SZ-1.35),SU_,16)
# gruppo elettrogeno su carrello col cavo per l'elicottero
q=su(14.6,2.4,0,PI/2+.12);box(K,q.p(0,0,.86),(.62,1.05,.42),'giallo',.05,3,q.A);box(K,q.p(0,0,.38),(.55,1.15,.05),'nero',.01,1,q.A);[box(K,q.p(s*.625,-.45+.10*i,.86),(.006,.035,.26),'nero',.002,1,q.A) for s in(-1,1) for i in range(6)];[ruota(K,q.p(s*.66,-.1,.26),.26,.085,(q.Y,q.Z,q.X)) for s in(-1,1)];tubi(K,[q.p(0,1.1,.40),q.p(0,1.9,.44)],.035,'nero',8);tubi(K,[q.p(0,1.75,.44),q.p(0,1.75,.05)],.022,'acciaio',7);tubi(K,[q.p(-.35,-.70,1.28),q.p(-.35,-.70,1.62),q.p(-.35,-.80,1.70)],.035,'scarico',8,8);eti(K,Piano(q.p(.626,.42,.92),q.Y,q.Z),0,0,.42,.10,'t|28 VOLT|n|g','qua',.002,360);eti(K,Piano(q.p(-.626,.42,.92),-q.Y,q.Z),0,0,.42,.10,'t|28 VOLT|n|g','qua',.002,360);box(K,q.p(.632,-.72,1.02),(.012,.16,.12),'nero',.004,1,q.A)
tubo_(K,[q.p(.62,-.72,.95),q.p(1.0,-.85,.35),q.p(1.3,-1.0,.04),q.p(1.9,-.6,.03),q.p(2.3,-1.2,.03),q.p(1.7,-1.7,.03),q.p(1.2,-1.4,.03),q.p(1.6,-.9,.03),q.p(2.4,-1.9,.03),q.p(3.2,-1.7,.03)],.022,'nero',52,6);box(K,q.p(3.32,-1.68,.05),(.10,.05,.045),'arancio',.015,2,q.A)
# muletto davanti ai pallet
q=su(10.6,-17.3,0,-PI/2);box(K,q.p(0,-.10,.52),(.46,.80,.22),'arancio',.06,3,q.A);cuscino_(K,q.p(0,-.72,.72),(.45,.22,.26),'arancio',q.A,None,.4,.35,20,10);cuscino_(K,q.p(0,-.18,.82),(.24,.24,.06),'cuscino',q.A);cuscino_(K,q.p(0,-.42,1.06),(.24,.06,.22),'cuscino',q.A);tubi(K,[q.p(0,.42,.72),q.p(0,.20,1.02)],.02,'nero',6);anello(K,.15,.014,'nero',q.p(0,.18,1.04),verso(q.p(0,.18,1.04)-q.p(0,.42,.72)),20,6)
[tubi(K,[q.p(s*.42,.52,.70),q.p(s*.40,.30,2.02),q.p(s*.40,-.62,2.02),q.p(s*.42,-.80,.95)],.028,'nero',7,18) for s in(-1,1)];box(K,q.p(0,-.16,2.04),(.42,.48,.018),'nero',.006,1,q.A);[box(K,q.p(s*.24,.78,1.12),(.045,.055,1.05),'grigio',.01,1,q.A) for s in(-1,1)];[box(K,q.p(0,.78,y),(.27,.03,.045),'grigio',.006,1,q.A) for y in(.3,1.2,2.12)];box(K,q.p(0,.86,.42),(.44,.025,.20),'nero',.006,1,q.A);[box(K,q.p(s*.24,1.42,.13),(.055,.56,.018),'nero',.006,1,q.A) for s in(-1,1)];[box(K,q.p(s*.24,.875,.26),(.055,.02,.15),'nero',.005,1,q.A) for s in(-1,1)]
[ruota(K,q.p(s*.46,y,r_),r_,.09,(q.Y,q.Z,q.X)) for s in(-1,1) for y,r_ in((.46,.26),(-.62,.21))];torn(K,[(.05,0),(.055,.04),(.035,.10),(0,.11)],'arancio',q.p(.30,-.55,2.06),SU_,12)
# ancora su un basamento, con la targa
o=np.array((-17.0,Y0,-16.4));blocco(K,o[0]-.62,o[0]+.62,Y0,Y0+.42,o[2]-.62,o[2]+.62,'cemento',.04,2);tubi(K,[o+(0,.55,0),o+(-.10,1.95,0)],[.055,.045],'nero',10);C=[o+(.02,.62,0)+np.array((0,.62*(1-math.cos(a)),.62*math.sin(a))) for a in np.linspace(-1.12,1.12,17)];tubi(K,C,[.03,.06,.075,.06,.03],'nero',10);[box(K,C[i]+(0,.03,0),(.012,.14,.085),'nero',.008,1,rx(s*.75)) for i,s in((0,1),(-1,-1))];tubi(K,[o+(-.08,1.72,-.55),o+(-.08,1.72,.55)],.035,'nero',8);[cuscino_(K,o+(-.08,1.72,s*.56),(.05,.05,.05),'nero',None,None,1,1,10,6) for s in(-1,1)];anello(K,.10,.022,'nero',o+(-.11,2.06,0),((0,0,1.),(0,1.,0),(-1.,0,0)),18,7)
for i in range(11):t=i/10;p_=o+np.array((-.11+.55*t,1.96-1.50*t**.7,.05+.42*math.sin(t*2.6)));anello(K,.050,.014,'nero',p_,verso((math.sin(i*1.6),.35,math.cos(i*1.6))),10,5)
eti(K,_terna((o[0]+.63,Y0+.22,o[2]),(1,0,0)),0,0,.50,.13,'t|A CHI ESCE/QUANDO GLI ALTRI RIENTRANO|#e8d9a8|#3a2f1c','qua',.0,420)
# ---------- facciata: pluviali, lampade, citofono, cassetta della posta, defibrillatore, sirena, trombe, telecamere
q=par(OXC,0,OZ1,'+z')
for x in(-5.62,5.62):tubi(K,[q.p(x,6.95,.05),q.p(x,6.75,.13),q.p(x,.22,.13),q.p(x+(.0),.10,.24)],.045,'grigio',9,20);[torn(K,[(.056,-.02),(.056,.02)],'nero',q.p(x,y,.13),SU_,10) for y in(.9,2.7,4.6,6.2)]
def tartaruga(pi,x,y,f=1.4):   # lampada da esterni con la gabbia
    cuscino_(K,pi.p(x,y,.045),(.085,.055,.045),'luce',pi.A,None,.8,.8,14,8);foro(K,pi,rett(.115,.080,.05,4),rett(.088,.055,.04,4),[(0,0),(0,.05),(1,.055),(1,.02)],'nero',x,y);[tubi(K,[pi.p(x+a,y-.06,.05),pi.p(x+a,y,.105),pi.p(x+a,y+.06,.05)],.005,'nero',5,8) for a in(-.04,.04)];LAMPA.append((pi.p(x,y-.02,.16),tuple(nor(pi.Z*.6-pi.Y)),.05,f))
for x,y in((-5.42 if 0 else -2.12,2.45),(.28 if 0 else 2.42,2.62),(5.05,2.62),(-3.25,5.95)):tartaruga(q,x,y)
box(K,q.p(-.20,1.42,.02),(.075,.12,.018),'inox',.006,1,q.A);eti(K,q,-.20,1.42,.060,.100,'citofono','qua',.0385,900);box(K,q.p(.14,1.30,.06),(.14,.10,.06),'rosso',.012,1,q.A);eti(K,q,.14,1.30,.11,.04,'t|POSTA|b|#c81a0e','qua',.1205,520);box(K,q.p(2.42,1.55,.08),(.20,.24,.08),'bianco',.02,2,q.A);eti(K,q,2.42,1.55,.17,.20,'dae','qua',.1605,520);eti(K,q,-2.12,1.95,.16,.10,'t|17|#0b3c48|b','qua',.004,420)
for x,y,s in((5.25,6.05,1),(4.62,6.05,-1)):o=q.p(x,y,.16);d=nor(q.Z+q.X*s*.45-q.Y*.12);torn(K,[(.045,-.16),(.055,-.05),(.075,.05),(.15,.17),(.155,.175),(.145,.17),(.06,.04),(0,.03)],'crema',o,verso(d),18,50,(1,1));tubi(K,[o-d*.05,q.p(x,y,.0)],.014,'grigio',6)
torn(K,[(.12,0),(.13,.03),(.12,.09),(.06,.13),(0,.13)],'rosso',q.p(4.94,5.62,0),q.A,20)
def telecam(n,p_,d):p_=np.asarray(p_,float);d=nor(d);A=verso(d);box(n,p_,(.045,.045,.13),'bianco',.012,2,A);torn(n,[(.034,.13),(.036,.15),(.030,.15),(0,.142)],'vetroc',p_,A,14);tubi(n,[p_-d*.04,p_-d*.10+(0,.09,0),p_-d*.10+(0,.16,0)],.012,'grigio',6)
telecam(K,q.p(-5.3,3.05,.35),(.5,-.45,1));telecam(K,(HXC-6.9,Y0+5.6,HZ1+.45),(.3,-.5,1.));telecam(K,(-17.4,Y0+4.6,-12.2),(1.,-.5,.4))
tubi(K,[q.p(-5.30,3.0,.03),q.p(-5.30,3.28,.03),q.p(4.94,3.28,.03),q.p(4.94,5.5,.03)],.014,'grigio',6,None)
# fianco verso l'hangar: condizionatori con le ventole (le fa girare il gioco), tubi, contatori, bici della squadra
VEN=[];q=par(OX1,0,OZC,'+x')
for x,y in((-7.35,2.62 if 0 else 4.1),(-1.6,2.75),(4.95,2.75)):
    if y<P1:x=x
    o=q.p(x,y,.30);box(K,o,(.44,.33,.17),'crema',.02,2,q.A);foro(K,q.sub(x,y,.47),cerchio(.27,26),cerchio(.24,26),[(0,0),(0,.012),(1,.012),(1,-.05)],'nero',-.10,0);[tubi(K,[q.p(x-.10+math.cos(a)*.03,y+math.sin(a)*.03,.485),q.p(x-.10+math.cos(a)*.25,y+math.sin(a)*.25,.485)],.004,'grigio',4) for a in np.arange(12)*PI/6];[anello(K,r_,.004,'grigio',q.p(x-.10,y,.485),q.A,26,4) for r_ in(.09,.16)];VEN.append(list(q.p(x-.10,y,.455)));[box(K,q.p(x+s*.34,y-.36,.18),(.02,.03,.19),'grigio',.004,1,q.A) for s in(-1,1)];tubi(K,[q.p(x+.40,y-.10,.20),q.p(x+.52,y-.10,.10),q.p(x+.52,y+.55,.04)],.022,'bianco',7,10);box(K,q.p(x-.10,y,.42),(.25,.25,.004),'nero',.001,1,q.A)
c=Piano((0,0,0),q.X,q.Y);[lama_('ven',c.p(0,0,0),.21,.09,'nero',.5,tuple(c.Z)) if 0 else box('ven',c.p(math.cos(a)*.12,math.sin(a)*.12,0),(.10,.045,.006),'nero',.004,1,(np.array(c.X)*math.cos(a)+np.array(c.Y)*math.sin(a),nor(-np.array(c.X)*math.sin(a)+np.array(c.Y)*math.cos(a)+np.array(c.Z)*.5),np.cross(np.array(c.X)*math.cos(a)+np.array(c.Y)*math.sin(a),nor(-np.array(c.X)*math.sin(a)+np.array(c.Y)*math.cos(a)+np.array(c.Z)*.5)))) for a in np.arange(3)*2.0944];torn('ven',[(.045,-.02),(.045,.02),(0,.03)],'nero',(0,0,0),c.A,12)
for i in range(3):box(K,q.p(-4.75+.42*i,1.35,.09),(.17,.24,.09),'grigio',.01,1,q.A);tubi(K,[q.p(-4.75+.42*i,1.59,.06),q.p(-4.75+.42*i,3.1,.06)],.016,'grigio',6);eti(K,q,-4.75+.42*i,1.40,.07,.06,'orologio|'+str(2+i*3),'qua',.1805,520,cerchio(.06,16))
[tubi(K,[q.p(x,.02,.12),q.p(x,6.7,.12)],.045,'grigio',9) for x in(-7.9,7.9)];tartaruga(q,-3.9 if 0 else -5.6,2.75);tartaruga(q,2.2,2.75)
q=par(HX0,0,(HZ0+HZ1)/2,'-x');tartaruga(q,8.8 if 0 else 7.9,2.8,1.8);tartaruga(q,-2.,2.8,1.8);[tubi(K,[q.p(-9.6+.0,y,.06),q.p(8.9,y,.06)],.018,'grigio',6) for y in(3.2,3.3)]
# tetti: cupola del satellitare, stazione meteo (le coppe girano: pezzo cop), cassoni d'aria, botola, passerella
y=Y0+P2+.02;torn(K,[(.42,0),(.42,.10),(.30,.14),(.30,.55),(.52,.60),(.62,.85),(.60,1.12),(.45,1.36),(.22,1.48),(0,1.50)],'crema',(-15.4,y,-34.2),SU_,26,60);blocco(K,-13.2,-11.6,y,y+.62,-37.2,-35.9,'allu',.03);[box(K,(-12.4,y+.12+.09*i,-35.89),(.70,.018,.012),'grigio',.004,1) for i in range(6)];tubi(K,[(-11.6,y+.35,-36.5),(-10.3,y+.35,-36.5),(-10.3,y+.02,-36.5)],.18,'allu',14,14);blocco(K,-16.9,-16.0,y,y+.30,-37.4,-36.5,'grigio',.03);tubi(K,[(-16.8,y+.30,-37.0),(-16.3,y+.42,-37.0)],.012,'inox',6)
o=np.array((-8.0,y,-40.2));[tubi(K,[o+(0,1.3,0),o+(math.cos(a)*.6,0,math.sin(a)*.6)],.016,'bianco',6) for a in(.5,2.6,4.7)];tubi(K,[o+(0,.9,0),o+(0,2.6,0)],.022,'bianco',7);box(K,o+(0,1.45,0),(.17,.20,.17),'bianco',.02,1);[box(K,o+(0,1.30+.06*i,.175),(.15,.012,.02),'crema',.003,1) for i in range(6)];tubi(K,[o+(-.45,2.45,0),o+(.45,2.45,0)],.012,'bianco',6);box(K,o+(.45,2.62,.0),(.006,.07,.20),'nero',.002,1);tubi(K,[o+(.45,2.45,0),o+(.45,2.60,0)],.008,'nero',5);COP=list(o+(-.45,2.60,0))
torn('cop',[(.018,-.12),(.018,.02),(0,.03)],'nero',(0,0,0),SU_,10);[(tubi('cop',[(0,0,0),(math.cos(a)*.15,0,math.sin(a)*.15)],.005,'nero',5),torn('cop',[(.045,0),(.040,.022),(.024,.038),(0,.045)],'nero',(math.cos(a)*.15,0,math.sin(a)*.15),verso((-math.sin(a),0,math.cos(a))),12,60,(0,0)),torn('cop',[(0,.043),(.022,.036),(.038,.020),(.045,0)],'nero',(math.cos(a)*.15,0,math.sin(a)*.15),verso((-math.sin(a),0,math.cos(a))),12,60,(0,0))) for a in np.arange(3)*2.0944]
# indicatori del sentiero d'avvicinamento, tacchi e cavo di massa dell'elicottero fermo (pezzo tac), idrante con la manichetta stesa
for x in(-3.4,3.4):box(K,(x,Y0+.34,13.1),(.30,.16,.22),'arancio',.03,2);[tubi(K,[(x+a*.22,Y0,13.1+b*.14),(x+a*.22,Y0+.2,13.1+b*.14)],.014,'nero',6) for a in(-1,1) for b in(-1,1)];[lente_(K,_terna((x+a*.13,Y0+.35,13.32),(0,0,1)),0,0,.055,('verde','rosso')[(a>0)*1]) for a in(-1,1)]
eti(K,su(-11.6,14.9 if 0 else 13.9,.003),0,0,.01,.01,'t|.|n|n','qua',.0,100) if 0 else None
for s in(-1,1):   # misure dell'elicottero: ruote principali a +-1,28 e z -1,46, ruotino a z 3,04
    for b in(-1,1):box('tac',(s*1.28,.055,-1.46+b*.33),(.15,.055,.055),'giallo',.02,1)
    tubi('tac',[(s*1.44,.06,-1.79),(s*1.50,.02,-1.46),(s*1.44,.06,-1.13)],.007,'cima',5,10)
for b in(-1,1):box('tac',(0,.05,3.04+b*.27),(.20,.05,.05),'giallo',.02,1)
tubi('tac',[(1.0,.62,.2),(1.5,.25,.35),(2.4,.012,.8),(3.6,.012,.6),(4.6,.012,1.1)],.007,'giallo',5,24);torn('tac',[(.05,0),(.05,.03),(.02,.05),(0,.05)],'acciaio',(4.65,0,1.12),SU_,12)
# ---------- pontile: pedana di cubi per le moto d'acqua, passerella per salire a bordo (pezzo pas), cartello, casse
n='pon';PZ2=PZ1+.25
for i in range(6):
    for j in range(8):box(n,(PX-1.27+.508*i,PY-.40,PZ2+.26+.508*j),(.245,.20,.245),'blus' if (i+j)%2 else 'nero',.05,2)
# le moto d'acqua sulla pedana sono quelle vere (motoacqua.json), posate da leggeri.js: qui i due scivoli di gomma su cui poggia la carena, il fermo di prua e l'anello
MOTO=[[PX+s*.72,PY-.20+.265,PZ2+2.05] for s in(-1,1)]
for s in(-1,1):
    for a_ in(-.30,.30):box(n,(PX+s*.72+a_,PY-.20+.068,PZ2+2.20),(.050,.068,1.45),'gomma',.03,2)
    box(n,(PX+s*.72,PY-.20+.09,PZ2+.20),(.20,.09,.06),'gomma',.04,2);torn(n,[(.030,0),(.030,.012),(.012,.02),(.010,.06)],'inox',(PX+s*.72,PY-.20+.18,PZ2+.20),SU_,10);anello(n,.035,.007,'inox',(PX+s*.72,PY-.20+.27,PZ2+.20),((1,0,0),(0,1,0),(0,0,1)),14,5)
# ---------- barella con le ruote (pezzo brl, la muove il gioco): origine a terra sotto il centro, testa verso +z, schienale alzato
n='brl';BH=.84;BRL=[-14.35,Y0,-14.1];ct,st_=math.cos(.66),math.sin(.66);AB=((1,0,0),(0,ct,-st_),(0,st_,ct));hb=np.array((0,BH+.03,.08));bz=np.array(AB[2]);by=np.array(AB[1])
for s in(-1,1):
    tubi(n,[(s*.27,BH-.03,-.99),(s*.27,BH,-.90),(s*.27,BH,.86),(s*.27,BH-.03,.97)],.017,'allu',10,26)
    for z in(-.48,.48):
        for u_ in(-1,1):tubi(n,[(s*.255,BH-.02,z+u_*.27),(s*.255,.18,z-u_*.27)],.013,'allu',8)
        torn(n,[(.020,-.022),(.020,.022)],'acciaio',(s*.255,(BH+.16)/2,z),VX,10)
    tubi(n,[(s*.255,.18,-.82),(s*.255,.18,.82)],.014,'allu',8)
    for z in(-.76,.76):ruota(n,(s*.255,.075,z),.075,.024,VX,'grigio');tubi(n,[(s*.255,.18,z),(s*.255,.085,z)],.011,'acciaio',6);box(n,(s*.255,.135,z),(.030,.012,.045),'acciaio',.006,1)
    tubi(n,[(s*.29,BH+.01,-.72),(s*.305,BH+.19,-.68),(s*.305,BH+.19,-.14),(s*.29,BH+.01,-.10)],.010,'acciaio',7,18)
    tubi(n,[hb+(s*.25,0,0),hb+(s*.25,0,0)+bz*.80],.013,'allu',8);tubi(n,[hb+(s*.25,-.03,.42),hb+(s*.25,0,0)+bz*.50-by*.02],.011,'acciaio',7)
    for z in(-.52,-.30):box(n,(s*.288,BH-.10,z),(.004,.10,.021),'cinghia',.002,1);box(n,(s*.292,BH-.21,z),(.008,.018,.026),'acciaio',.004,1)
for z,r_,m_ in((-.99,.017,'gomma'),(.97,.017,'gomma'),(-.84,.012,'allu'),(.82,.012,'allu')):tubi(n,[(-.27,BH-.03 if abs(z)>.9 else BH,z),(.27,BH-.03 if abs(z)>.9 else BH,z)],r_,m_,8)
for z in(-.76,.76):tubi(n,[(-.255,.18,z),(.255,.18,z)],.012,'allu',7)
box(n,(0,BH+.012,-.42),(.262,.010,.50),'allu',.006,1);box(n,tuple(hb+bz*.40-by*.004),(.262,.010,.40),'allu',.006,1,AB)
cuscino_(n,(0,BH+.058,-.43),(.250,.040,.50),'telo');cuscino_(n,tuple(hb+bz*.41+by*.042),(.250,.040,.40),'telo',AB);cuscino_(n,tuple(hb+bz*.66+by*.105),(.165,.034,.105),'bianco',AB)
box(n,(0,BH+.125,-.80),(.19,.030,.105),'imbott',.022,2);box(n,(0,BH+.118,-.80),(.194,.004,.030),'cinghia',.002,1)
tubi(n,[hb+(-.25,0,0)+bz*.80,hb+(-.25,0,0)+bz*.86+by*-.03,hb+(.25,0,0)+bz*.86+by*-.03,hb+(.25,0,0)+bz*.80],.013,'allu',8,16)
n='pon'
q=su(PX+1.25,-8.2,PY-Y0,PI);[tubi(n,[q.p(a*.52,0,0),q.p(a*.52,0,1.55)],.022,'inox',7) for a in(-1,1)];cornicetta(n,Piano(q.p(0,-.02,1.18),q.X,q.Z),0,0,.55,.30,.58,.33,.025,'petrolio',0,.01,.004,.008);eti(n,Piano(q.p(0,-.02,1.18),q.X,q.Z),0,0,.55,.30,'pontile','qua',.018,420);box(n,q.p(0,-.012,1.18),(.575,.004,.325),'petrolio',.002,1,q.A)
[box(n,(PX+1.05,PY+.22,z),(.30,.22,.38),m,.03,2) for z,m in((-2.4,'verdes'),(1.2,'blus'))];rotolo(n,(PX-.95,PY+.01,12.6),SU_,.30,.018,5,'cima',2);rotolo(n,(PX+.95,PY+.01,9.0),SU_,.24,.016,5,'arancio',2)
A_=np.array((PX-1.35,PY+.06,2.2));B_=np.array((PX-2.85,PY+.98,2.2));d=nor(B_-A_);quad('pas',[A_+(0,0,.28),B_+(0,0,.28),B_-(0,0,.28),A_-(0,0,.28)],'allu');quad('pas',[A_-(0,.03,.28),B_-(0,.03,.28),B_+(0,-.03,.28),A_+(0,-.03,.28)],'allu');[box('pas',A_+(B_-A_)*t+(0,.012,0),(.012,.010,.27),'grigio',.003,1,(d,np.cross((0,0,1),d),(0,0,1))) for t in np.linspace(.06,.94,9)];[tubi('pas',[A_+(0,0,.28),B_+(0,0,.28)],.02,'allu',7) for _ in(0,)];tubi('pas',[A_-(0,0,.28),B_-(0,0,.28)],.02,'allu',7);tubi('pas',[A_+(.05,0,-.28),A_+(.05,.95,-.28),B_+(0,.95,-.28),B_+(0,.0,-.28)],.014,'inox',6)
# ---------- segni sul piazzale: gomme, olio, crepe, toppe (foglio trasparente)
for x,z,hx,hy,rot,nm in((3.6,-15.8,1.6,3.4,.25,'gomme|1'),(-9.6,-14.6,1.5,2.8,-.7,'gomme|2'),(8.8,-15.6,1.3,2.6,1.1,'gomme|1'),(-14.4,-13.6,1.2,2.4,.1,'gomme|2'),(-4.4,-16.4,1.4,2.6,1.35,'gomme|1'),(-11.4,-20.7,.55,.42,.4,'olio|1'),(-14.3,-20.4,.42,.36,1.9,'olio|2'),(10.9,-15.9,.50,.40,.9,'olio|1'),(14.3,.6,.45,.36,.2,'olio|2'),(-15.0,-10.6,1.1,.85,.3,'crepe|1'),(13.6,8.8,1.2,.9,1.7,'crepe|2'),(-9.2,13.6,1.2,.9,.8,'crepe|1'),(5.4,13.8,1.0,.8,2.6,'crepe|2'),(15.2,-11.4,.95,.7,.05,'toppa'),(-7.4,-17.6 if 0 else -21.0,.8,.6,-.1,'toppa')):
    stampa(piana_(su(x,z,.0,rot),0,0,.0042),hx,hy,nm,ris=120)
eti(K,su(-14.35,-13.9,.0035,PI),0,0,.01,.01,'t|.|n|n','qua',.0,100) if 0 else None
