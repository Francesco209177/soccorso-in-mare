"""Interno dell'elicottero «Albatro»: si esegue dentro elicottero3d.py, dopo la fusoliera. Pezzi: inp pelle interna e pavimento, int tutto l'arredo, poi rivestimento del portellone,
cic col comandi, ap1.. oggetti appesi che dondolano. Prepara anche SCH (schermi vivi), LAMPA LAMPB (lampade per la luce cotta), APP (perni degli oggetti appesi)."""
PV=.95;IP='inp';IQ='int#g';SCH=[];LAMPA=[];LAMPB=[];APP=[]
AX=((1,0,0),(0,0,1),(0,1,0))                       # cuscino orizzontale: spessore in alto
# ---------- pelle interna: griglia sua, piu' rada, con le stesse aperture
zi=np.linspace(4.36,-1.70,84 if VEL else 128);mi_=30 if VEL else 44;Gi=np.stack([np.c_[anelloF(z,mi_),np.full(2*mi_+1,z)] for z in zi]);arc=np.concatenate([np.zeros((len(zi),1)),np.cumsum(np.linalg.norm(np.diff(Gi,axis=1),axis=2),1)],1);arc=np.minimum(arc,arc[:,-1:]-arc)
di=Pelle(Gi,uv=np.stack([Gi[...,2],arc],-1),sp=.045,chiusa=True,mat='interno');SEP=1.84;cxi=lambda:di.x[di.T].mean(1);yi=lambda:di.y[di.T].mean(1);zmi=lambda:di.z[di.T].mean(1);altoi=lambda:di.N[di.T][:,:,1].mean(1)>.05
def fini(fun,sel,nome,gr):d=di.taglia(fun(di),sel(),nome);di.gr[d]=gr
fini(parab,altoi,'par',1);fini(tetto_,altoi,'tet',1)
for nome,s in(('S',1),('D',-1)):
    la=lambda s=s:(cxi()>0)==(s>0)
    for nn,ff in FINL:fini(ff,la,nn+nome,2 if nn in('cab0','cab1') and s<0 else 1)
d=di.taglia(PORT(di),cxi()<0,'portaD');di.gr[d&(di.gr==0)]=3
di.taglia(di.z-SEP);di.taglia(smax(.01,di.y-(PV-.05),di.z-3.40));ok=lambda:(yi()>PV-.052)|(zmi()>3.38)   # tagli netti: confine fra cabina e posto di pilotaggio, e sotto il pavimento
di.esce(IP,(di.gr==0)&ok()&(zmi()<=SEP),dentro=True,mat='interno');di.esce(IP,(di.gr==0)&ok()&(zmi()>SEP),dentro=True,mat='grigio');di.esce('poi',di.gr==3,dentro=True,mat='interno')
for b in di.loops:
    if b=='_riga':continue
    if b=='portaD':di.cornice(IQ,b,.060,.030,'chiaro',True,passo=.05);continue
    di.cornice('poi#g' if b in('cab0D','cab1D') else IQ,b,.036,.013,'gomma',True,passo=.05)
U1=lambda:di.U[:,1]                                # strada lungo l'ordinata, dal colmo
def pan(f,s,o1,mat,n='int',gr=0,e=.008,o0=.044):di.pannello(n,f(),((cxi()*s>0) if s else np.ones(len(di.T),bool))&(di.gr==gr),o0,o1,mat,e)
rt=lambda c,h,yc,hy,r=.03:(lambda:drett(di.z,di.y,c,yc,h,hy,r))
for s in(1,-1):
    # zoccolo, fascia sotto i finestrini, montanti imbottiti, fascia alta forata
    for a,b in(((-1.60,1.76),) if s>0 else ((-1.60,-.36),(1.50,1.76))):
        pan(rt((a+b)/2,(b-a)/2,1.13,.150),s,.064,'grigio')
    for a,b in(((-1.60,-1.14),(-1.08,-.385),(-.305,.54),(.60,1.30),(1.38,1.78)) if s>0 else ((-1.60,-1.14),(-1.08,-.385),(1.52,1.78))):pan(rt((a+b)/2,(b-a)/2,1.415,.105,.025),s,.076,'imbott')
    for a,b in(((-1.60,-1.14),(-.530,-.385),(-.305,-.165),(1.38,1.78)) if s>0 else ((-1.60,-1.14),(-.530,-.385),(1.52,1.78))):pan(rt((a+b)/2,(b-a)/2,1.86,.295,.025),s,.072,'imbott')
    for a,b in(((-1.60,-1.14),(-1.08,-.385),(-.305,.54),(.60,1.30),(1.38,1.80)) if s>0 else ((-1.60,-1.14),(-1.08,-.385),(1.52,1.80))):pan(lambda a=a,b=b:drett(di.z,U1(),(a+b)/2,.93,(b-a)/2,.075,.02),s,.066,'forato')
    # imbottitura del cielo, ai lati del condotto centrale
    for a,b in((-1.60,-1.14),(-1.08,-.385),(-.305,.54),(.60,1.30),(1.38,1.80)):pan(lambda a=a,b=b:drett(di.z,U1(),(a+b)/2,.525,(b-a)/2,.285,.03),s,.070,'imbott')
    # ordinate in vista
    for z0 in(-1.11,-.345,.57,1.34 if s>0 else 1.475):di.taglia(di.z-z0,(cxi()*s>0));pan(lambda z0=z0:smax(.004,np.abs(di.z-z0)-.024,PV+.02-di.y,.21-U1()),s,.092,'chiaro',e=.010)
for s in(1,-1):pan(lambda:smax(.004,np.abs(di.z-SEP)-.030,PV+.02-di.y,.24-U1()),s,.094,'grigio',e=.012)
# rivestimento del portellone: sotto i finestrini, fra i due e sopra
for f in(rt(.57,.79,1.225,.235),rt(.57,.055,1.86,.27,.02),rt(.57,.79,2.235,.050,.02)):pan(f,-1,.074,'imbott','poi',3)
# ---------- pavimento, binari, anelli di ancoraggio
lf=lambda z:float(larg(z,PV))-.046
piana(IP,-1.1,1.1,-1.70,1.74,PV,'tappeto',28 if not VEL else 18,46 if not VEL else 26,lf);piana(IP,-1.1,1.1,1.74,3.62,PV,'grigio',20,26,lf)
for s in(1,-1):piana(IP,s*.52-.24,s*.52+.24,2.42,3.16,PV+.005,'tappeto',4,5);box('int',(s*.52,PV+.004,3.27),(.215,.006,.085),'antis',.004);[box('int',(s*.52+t,PV+.0045,3.27),(.006,.008,.090),'allu',.003) for t in(-.215,.215)]
for x in(-.80,-.34,.34,.785):binario(x,-1.62,1.62 if x!=-.80 else .0)
for z in(-1.05,-.45,.25,.95,1.5):
    for x in(-.57,.0,):torn('int',[(.030,0),(.030,.003),(.024,.0045),(.021,-.004),(0,-.004)],'acciaio',(x,PV+.0005,z),SU_,14);anello('int',.0165,.0030,'acciaio',(x,PV+.0045,z),((1,0,0),(0,0,1),(0,-1,0)),14,5)
box('int',(-1.005,PV+.010,.57),(.030,.012,.84),'allu',.006);q=Piano((-.955,PV+.012,.57),(0,0,-1),(-1,0,0));eti('int',q,0,0,.40,.022,'strisce|#e8b90c|#15181b|22','qua',.0008,700);eti('int',q,-.60,0,.17,.022,'t|ATTENZIONE AL GRADINO|n|g','qua',.0008,1100)
# ---------- paratia di fondo: pannello imbottito, sportello del bagagliaio, rete con l'attrezzatura
w=np.array(anelloF(-1.70,26))[:-1];C=np.array([(x*.968,1.62+(y-1.62)*.968) for x,y in w]);C[:,1]=np.maximum(C[:,1],PV);pr=Piano((0,0,-1.700),(1,0,0),(0,1,0));prisma(IP,pr,C,.006,'interno',sm=.002)
pr=pr.sub(0,0,.006)
for C_,m,h in((rett(.44,.265,.03,3),'imbott',.034),):
    for x in(-.47,.47):prisma('int',pr,C_,h,m,x,1.29,0,.010)
prisma('int',pr,rett(.95,.045,.02,3),.020,'grigio',0,1.605,0,.006);prisma('int',pr,rett(.36,.29,.05,4),.018,'chiaro',-.02,1.98,0,.005)
for x in(-.30,.26):prisma('int',pr.sub(-.02,1.98,.018),rett(.018,.030,.004,2),.012,'nero',x,-.10,0,.002);box('int',pr.p(-.02+x,1.89,.034),(.006,.026,.004),'acciaio',.002,1)
eti('int',pr,-.02,2.17,.17,.028,'t|BAGAGLIAIO/MAX 90 kg|n|b','qua',.0195,1500);eti('int',pr,-.02,1.76,.24,.026,'t|ZATTERA E SEGNALI|b|r','qua',.0195,1300)
# ---------- sedili dei piloti
def sedile_p(x,z,io):
    b=1.235;n='int'
    for t in(-.17,.17):
        binario(x+t,z-.36,z+.42);tubi(n,[(x+t,PV+.012,z+.27),(x+t,PV+.05,z+.25),(x+t,b-.035,z+.17)],.015,'allu',8,8);tubi(n,[(x+t,PV+.012,z-.22),(x+t,b-.02,z-.16),(x+t*.97,b+.40,z-.315),(x+t*.94,b+.70,z-.375)],.017,'allu',8,16);tubi(n,[(x+t*1.0,PV+.05,z+.24),(x+t,b+.05,z-.19)],.011,'acciaio',7)
        for zz in(z+.27,z-.22):prisma(n,Piano((x+t,PV+.0065,zz),(1,0,0),(0,0,-1)),rett(.026,.040,.006,2),.016,'grigio',0,0,0,.003)
        torn(n,[(.024,0),(.024,.20),(.014,.205),(.014,.34)],'nero',(x+t*.72,b+.02,z-.262),verso((0,.96,-.28)),12)
    tubi(n,[(x-.20,b-.03,z+.20),(x+.20,b-.03,z+.20)],.013,'allu',8)
    # guscio: vasca, schiena nervata, fianchi blindati
    box(n,(x,b+.010,z+.02),(.218,.026,.225),'grigio',.02);A=rx(-.20);ps=Piano((x,b+.40,z-.250),(1,0,0),A[1]);prisma(n,ps,rett(.225,.345,.07,4),.024,'grigio',0,0,-.024,.006);pd=Piano((x,b+.40,z-.274),(-1,0,0),A[1]);prisma(n,pd,rett(.215,.335,.07,4),.012,'grigio',0,0,0,.006)
    for t in(-.145,.0,.145):prisma(n,pd,rett(.010,.27,.006,2),.014,'grigio',t,.02,.010,.004)
    for s in(1,-1):
        X=(0,0,1);piatto(n,[(z+.245,b-.03),(z+.25,b+.055),(z+.10,b+.095),(z-.06,b+.16),(z-.14,b+.36),(z-.205,b+.62),(z-.32,b+.64),(z-.31,b+.30),(z-.26,b+.06),(z-.22,b-.03)],(x+s*.236,0,0),X,(0,1,0),.018,'grigio',.005)
        cuscino_(n,(x+s*.222,b+.27,z-.115),(.020,.17,.052),'cuscino',rx(-.24),None,.4,.4,18,8)
    # cuscini cuciti
    g=lambda a,b_:solchi((-.58,.58),(-.30,.34),.010,.045,.010)(a,b_)+.020*sst(.60,.95,np.abs(a))*(1-sst(.7,1.,np.abs(b_)));cuscino_(n,(x,b+.062,z+.028),(.206,.214,.052),'cuscino',AX,g,.34,.28,44,14)
    g=lambda a,b_:solchi((-.60,.60),(-.45,.05,.52),.011,.040,.012)(a,b_)+.030*sst(.62,.96,np.abs(a))*(1-sst(.72,1.,np.abs(b_)));cuscino_(n,(x,b+.385,z-.205),(.205,.300,.048),'cuscino',A,g,.34,.26,44,18)
    cuscino_(n,(x,b+.795,z-.300),(.128,.098,.044),'cuscino',A,solchi((0,),(),.006,.05,.012),.36,.34,30,12)
    for t in(-.06,.06):tubi(n,[(x+t,b+.66,z-.325),(x+t,b+.76,z-.340)],.008,'acciaio',8)
    # cinture a cinque punti con la fibbia a rotella
    f0=np.array((x,b+.145,z-.045))
    for t in(-1,1):
        cinghia(n,[(x+t*.075,b+.715,z-.285),(x+t*.090,b+.62,z-.205),(x+t*.092,b+.45,z-.155),(x+t*.070,b+.27,z-.118),(x+t*.022,b+.165,z-.055)],(0,.35,1.),.046,.0030,'cinghia',18);cinghia(n,[(x+t*.215,b+.04,z-.13),(x+t*.205,b+.13,z-.09),(x+t*.12,b+.155,z-.055),(x+t*.030,b+.150,z-.042)],[(t*.9,.5,.2),(t*.6,.8,.3),(0,.9,.45),(0,.8,.6)],.046,.0030,'cinghia',12)
        fibbia(n,Piano((x+t*.088,b+.40,z-.139),(1,0,0),(0,.94,-.30)),0,0,.028,.018)
    cinghia(n,[(x,b+.105,z+.16),(x,b+.118,z+.08),(x,b+.140,z-.025)],(0,1,.2),.040,.0028,'cinghia',8);A2=verso((0,.75,.66));torn(n,[(.034,-.004),(.036,.004),(.034,.013),(.024,.016)],'acciaio',f0,A2,18);torn(n,[(.024,.016),(.022,.020),(0,.021)],'rosso',f0,A2,18,40,(0,1))
    # leve, tasca con le carte, giubbotto sotto, avvolgitore
    tubi(n,[(x+.13,b-.05,z+.22),(x+.13,b-.06,z+.30)],.006,'acciaio',6);torn(n,[(0,0),(.011,.002),(.011,.035),(0,.038)],'giallo',(x+.13,b-.06,z+.295),None,10);tubi(n,[(x-.245,b+.02,z+.10),(x-.250,b+.05,z+.19)],.006,'acciaio',6);torn(n,[(0,0),(.011,.002),(.011,.035),(0,.038)],'nero',(x-.250,b+.05,z+.185),verso((0,.3,1)),10)
    q=pd.sub(0,-.13,.012);cuscino_(n,q.p(0,0,.018),(.155,.115,.020),'cuscino',q.A,None,.3,.2,26,8);tubi(n,[q.p(-.15,.112,.030),q.p(0,.106,.036),q.p(.15,.112,.030)],.005,'cinghia',6);prisma(n,q,[(-.10,-.05),(.09,-.05),(.10,.155),(-.09,.165)],.012,'carta',0,0,.012,.001);eti(n,q.sub(.0,.112,.0245),0,0,.075,.042,'check|LISTA DECOLLO' if io else 'nautica|2','qua',.0,1400)
    box(n,pd.p(0,.235,.020),(.075,.030,.018),'nero',.008);eti(n,pd,0,.235,.066,.021,'t|GIUBBOTTO/SOTTO IL SEDILE|n|g','qua',.0385,1700);box(n,(x,b-.045,z+.03),(.16,.030,.15),'giallo',.02,3)
    LAMPA.append(((x,2.50,z-.05),(0,-1,.15),.04,.16))
for i,s in enumerate((1,-1)):sedile_p(s*.52,2.13,i)
# ---------- cruscotto
CR=dict(o=(0,1.598,3.300),inc=.30);pc=Piano(CR['o'],(-1,0,0),(0,math.cos(CR['inc']),math.sin(CR['inc'])));n='int'
C=np.array([(.835,.10),(.82,.165),(.765,.215),(-.765,.215),(-.82,.165),(-.835,.10),(-.815,-.17),(-.76,-.238),(.76,-.238),(.815,-.17)]);prisma(n,pc,C,.055,'crusc',0,0,-.055,.006);C2=C*1.0
for s in(1,-1):prisma(n,pc,np.array([(.84,.05),(.93,.02),(.90,-.30),(.80,-.34),(.78,-.22)])*(s,1),.03,'nero',0,0,-.075,.004)
SX,SY=.1125,.0885
for k,x in enumerate((-.622,-.338,.338,.622)):       # quattro schermi grandi coi tasti attorno
    y=.050;cornicetta(n,pc,x,y,SX,SY,.139,.120,.020,'nero',0,.012,.004,.007);SCH.append([pc.p(x,y,.0135),pc.X,pc.Y,SX,SY]);LAMPB.append((pc.p(x,y,.03),pc.Z,.07,.55))
    for i in range(5):
        for s in(-1,1):tasto(n,pc,x+s*.1262,y-.062+.031*i,.0072,.0088,.0045,'grigio',None,z=.0200)
        if 0<i<4:tasto(n,pc,x-.062+.031*i,y-.1045,.0110,.0062,.0040,'grigio','ta|3|1|CARTA,RADAR,MOT|#23282b' if i==2 else None,z=.0200)
    for s in(-1,1):doppia(n,pc,x+s*.100,y-.1035,.0098,s*.6,.0195)
    viti4(n,pc,x,y,.1315,.1135,.0030,.0204)
# colonna centrale: strumenti di riserva, spie, carrello
for x,y,q in((0,.118,.0440),(-.107,.125,.0330),(.107,.125,.0330)):strum(n,pc,x,y,q,None);SCH.append([pc.p(x,y,.0043),pc.X,pc.Y,q*.97,q*.97,1])
SP=['OLIO 1|a','CARB|a','IDR 1|a','PITOT|a','INCENDIO|r','OLIO 2|a','BATTERIA|a','IDR 2|a','PORTA|v|1','AIUTO|v|1'];prisma(n,pc,rett(.158,.028,.004,2),.004,'nero',0,.030,0,.0015)
for i,t in enumerate(SP):spia(n,pc,-.124+.062*(i%5),.042-.0245*(i//5),.0280,.0098,'sp|'+t,'|1' in t,.0040)
pannellino(pc,-.092,-.062,.064,.052,'CARRELLO',[('k',250,300,'','ta|1|1|GIU|#1d6a3a'),('k',500,300,'','ta|1|1|GIU|#1d6a3a'),('k',750,300,'','ta|1|1|GIU|#1d6a3a')]);o=pc.p(-.092,-.078,.004);tubi(n,[o,o+pc.Z*.030-pc.Y*.006],.0055,'acciaio',8);torn(n,[(.0165,-.007),(.0175,0),(.0165,.007)],'nero',o+pc.Z*.036-pc.Y*.007,(pc.Y,pc.Z,pc.X),16);torn(n,[(.008,-.0085),(.008,.0085)],'acciaio',o+pc.Z*.036-pc.Y*.007,(pc.Y,pc.Z,pc.X),12)
pannellino(pc,.062,-.062,.084,.052,'EMERGENZA',[('g',170,380,'GALLEGG.'),('g',420,380,'ZATTERA'),('g',670,380,'RADIOBOA'),('l',880,380,'PROVA')])
for x,t,L in((-.655,'LUCI',[('l',130,360,'VIA'),('l',320,360,'STROBO'),('l',510,360,'FORMAZ.',-1),('l',700,360,'ATTERR.'),('m',885,360,'QUADRI',.8)]),(-.350,'PARABREZZA',[('m',160,360,'TERGI',-.6),('l',380,360,'LAVA',-1),('l',590,360,'ANTIGHIACCIO'),('l',830,360,'PITOT')]),(-.0,'MOTORI',[('g',120,360,'AVVIO 1'),('g',290,360,'AVVIO 2'),('l',460,360,'POMPA 1'),('l',610,360,'POMPA 2'),('M',830,360,'REGIME',.4)]),(.350,'ARIA',[('m',160,360,'CALDO',.9),('m',400,360,'VENTOLA',-.4),('l',620,360,'SBRINA'),('l',840,360,'RICIRC.',-1)]),(.655,'ARMI DI SOCCORSO',[('g',150,360,'TAGLIACAVO'),('l',380,360,'VERRICELLO'),('l',600,360,'FARO'),('l',820,360,'SIRENA',-1)])):
    pannellino(pc,x,-.182,.146,.034,t if t!='ARMI DI SOCCORSO' else 'SOCCORSO',L)
# palpebra imbottita con la cucitura
pf=[(3.60,1.826),(3.52,1.848),(3.40,1.862),(3.27,1.866),(3.205,1.862),(3.172,1.852),(3.162,1.840),(3.170,1.829),(3.20,1.826),(3.36,1.826),(3.60,1.806)];r=[]
for x in np.linspace(-1,1,33):
    q=[]
    for z,y in pf:w=min(.885,float(larg(min(z,3.58),1.84))-.052);q.append((x*w,y+.012*(1-x*x)-.060*max(0,abs(x)-.74)**1.3/.19,z-.110*x*x*(1 if z<3.5 else 0)))
    r.append(q)
ar_(n,loft(np.array(r),None,(1,1)),'crosta',ang=60);r=np.array(r)
for k,o_ in((3,.0012),(4,.0014)):tubi(n,r[:,k]+np.array((0,o_,0)),.0014,'cucito',4)
for s in(1,-1):box(n,(s*.36,1.862,3.50),(.17,.006,.018),'nero',.004)
pa=Piano((0,1.900,3.178),(-1,0,0),(0,.985,.174));scatola_c(n,Piano((0,1.903,3.236),(-1,0,0),(0,.985,.174)),0,0,.205,.030,.024,'nero',.012,3)
for i,t in enumerate(('ROTTA','QUOTA','VELOC.','FERMO','PUNTO','DISCESA','RICERCA','OK')):tasto(n,pa,-.150+.0430*i,.010,.0185,.0085,.0042,'nero','sp|'+t+('|v|1' if t in('QUOTA','FERMO') else '|b'),'quas' if t in('QUOTA','FERMO') else 'qual',.0105)
for i in range(3):manopola(n,pa,-.110+.110*i,-.0135,.0085,.012,'nero',i*.7,.0105)
# bussola di riserva sul montante, tabella delle deviazioni
o=(0,2.095,3.300);box(n,o,(.040,.030,.034),'nero',.012,3);BUS=[np.array((0,2.096,3.2650)),np.array((-1.,0,0)),np.array((0,1.,0)),.031,.0165];tubi(n,[(0,2.125,3.30),(0,2.19,3.32)],.008,'nero',8);eti(n,Piano((0,2.045,3.262),(-1,0,0),(0,.9,.43)),0,0,.030,.012,'t|N 2  E 1  S 0  W 3|n|b','qua',.0,2400)
# ---------- piantana centrale
DP=(0,-.022,-.040);ps=[(3.36,1.00),(3.36,1.525),(3.215,1.523),(2.945,1.450),(2.310,1.430),(2.265,1.398),(2.265,1.00),(2.30,.98)];piatto(n,ps,(0,0,0),(0,0,1),(0,1,0),.330,'crusc',.012)
v=np.array((0,1.523-1.450,3.215-2.945));p1=Piano((0,1.4865+.001,3.080),(-1,0,0),v)                       # piano inclinato: due calcolatori di rotta
for i,x in enumerate((-.0785,.0785)):
    prisma(n,p1,rett(.0745,.130,.006,2),.007,'nero',x,0,0,.002);cornicetta(n,p1,x,.062,.052,.040,.060,.048,.006,'grigio',.007,.005,.003,.004);eti(n,p1,x,.062,.052,.040,'cdu|%d'%(i+1),'quas',.0095,2200);LAMPB.append((p1.p(x,.062,.03),p1.Z,.03,.10))
    for j in range(4):
        for s in(-1,1):tasto(n,p1,x+s*.0665,.034+.0190*j,.0052,.0058,.0040,'grigio',None,z=.007)
    K='A,B,C,1,2,3,D,E,F,4,5,6,G,H,I,7,8,9,L,M,N,+,0,.,VAI,DIR,CERCA,CAN,ESC,OK'.split(',')
    for j in range(5):
        for k in range(6):tasto(n,p1,x-.0525+.0210*k,-.012-.0230*j,.0086,.0084,.0045,'nero','ta|1|1|'+K[j*6+k]+('|#5a1d14' if K[j*6+k]=='CAN' else '|#23282b'),z=.007)
    viti4(n,p1,x,0,.0695,.125,.0028,.0074)
p2=Piano((0,1.4398,2.628),(-1,0,0),(0,.0315,1.));y0=.300                                               # piano orizzontale: radio e quadri
def radio(x,y,hy,nome):
    prisma(n,p2,rett(.0745,hy,.004,2),.006,'nero',x,y,0,.002);eti(n,p2,x,y,.0725,hy-.002,nome,'quas',.0062,1900)
    for s in(-1,1):doppia(n,p2,x+s*.0590,y-.002,.0100,s*.5,.0062);viti4(n,p2,x,y,.0690,hy-.006,.0028,.0066)
Y=y0
for a,b,h in(('radio|VHF 1|156.800|123.100','radio|VHF 2|121.500|118.700',.0310),('radio|MARINA|CH 16|CH 06|c','radio|ONDE CORTE|2182.0|5680.0|v',.0310),('xpdr|TRASPONDITORE|7700','xpdr|RADIOBOA|121.5',.0270)):
    Y-=h;radio(-.0785,Y,h-.0012,a);radio(.0785,Y,h-.0012,b);Y-=h
Y-=.040;pannellino(p2,-.0785,Y,.0745,.0385,'INTERFONO',[('m',150,340,'CABINA',.3),('m',385,340,'RADIO',-.5),('m',620,340,'GANCIO',.9),('l',850,340,'VOCE')]);pannellino(p2,.0785,Y,.0745,.0385,'FARO',[('l',150,340,'ACCESO'),('l',360,340,'LARGO',-1)])
q=p2.sub(.114,Y+.004,.0043);torn(n,[(.017,0),(.019,.004),(.012,.010),(.006,.014),(.0055,.034)],'gomma',q.o,q.A,14);torn(n,[(.0055,.034),(.009,.038),(.0095,.046),(.006,.052),(0,.053)],'nero',q.o,q.A,12)
Y-=.040+.036;pannellino(p2,-.0785,Y,.0745,.0345,'VERRICELLO',[('g',160,360,'TAGLIO'),('l',400,360,'PILOTA',-1),('m',640,360,'VELOC.',.2),('l',860,360,'LUCE')]);pannellino(p2,.0785,Y,.0745,.0345,'CARBURANTE',[('l',150,360,'TRAV. 1'),('l',380,360,'TRAV. 2'),('g',620,360,'CHIUDI 1'),('g',850,360,'CHIUDI 2')]);Y-=.036
prisma(n,p2,rett(.150,.052,.006,2),.010,'nero',0,Y-.060,0,.003);q=p2.sub(0,Y-.060,.010)                    # manette dei motori
for i,(x,m) in enumerate(((-.055,'giallo'),(.055,'rosso'))):box(n,q.p(x,0,.0015),(.0055,.040,.0012),'gomma',.001,1,q.A);o=q.p(x,.010,0);tubi(n,[o,o+q.Z*.055+q.Y*.012],.0062,'acciaio',8);box(n,o+q.Z*.075+q.Y*.017,(.0125,.0130,.026),m,.008,3,q.A);eti(n,q,x+.034,0,.013,.030,'t|VOLO/ATTESA/FERMO|b|n','qual',.0006,2600)
cuscino_(n,p2.p(0,Y-.205,.018),(.150,.080,.024),'cuscino',p2.A,solchi((0,),(),.006,.05,.006),.3,.22,34,10)          # bracciolo
for s in(1,-1):   # tasche ai lati: carte, lista, microfono col cordone
    q=Piano((s*.1655,1.22,2.68),(0,0,-s),(0,1,0));q=q if q.Z[0]*s>0 else Piano((s*.1655,1.22,2.68),(0,0,s),(0,1,0));cuscino_(n,q.p(0,-.02,.014),(.170,.110,.016),'cuscino',q.A,None,.3,.16,24,8);prisma(n,q,[(-.12,-.06),(.02,-.07),(.03,.16),(-.115,.165)],.012,'carta',0,0,.004,.001);eti(n,q,-.045,.115,.068,.044,'meteo' if s>0 else 'testo|RADIOFARI','qua',.0166,1200);prisma(n,q,[(.03,-.05),(.14,-.05),(.14,.135),(.03,.130)],.014,'blus',0,0,.002,.002);tubi(n,[q.p(-.165,.088,.024),q.p(0,.082,.030),q.p(.165,.088,.024)],.005,'cinghia',6)
    cornetta(n,Piano((s*.1655,1.31,2.40),q.X,q.Y),0,.02,'nero',(s*.170,1.10,2.38),.0,.055)
# ---------- quadro sopra la testa
z0,z1=2.60,1.80;yt=lambda z:float(S_(z,2))-.050;v=np.array((0,yt(z1)-yt(z0),z1-z0));pt=Piano((0,(yt(z0)+yt(z1))/2-.052,(z0+z1)/2),(-1,0,0),v);prisma(n,pt,rett(.190,.402,.03,3),.050,'nero',0,0,-.048,.006)
for i,x in enumerate((-.110,.110)):   # maniglie antincendio e manette del freno rotore
    piastra(n,pt,x,-.350,.066,.040,'t|INCENDIO/MOTORE %d|#ffffff|r'%(i+1),.003,'qual',.002,1700);o=pt.p(x,-.350,.005);tubi(n,[o,o+pt.Z*.030],.006,'rosso',8);tubi(n,[o+pt.Z*.034-pt.X*.036,o+pt.Z*.034+pt.X*.036],.0085,'rosso',10,6)
pannellino(pt,0,-.350,.040,.040,'ROTORE',[('M',500,420,'FRENO',.6)],z=.002)
pannellino(pt,0,-.255,.178,.044,'ELETTRICO',[('g',80,330,'BATT.'),('l',200,330,'GEN 1'),('l',310,330,'GEN 2'),('l',420,330,'INVERT.'),('l',530,330,'BARRA'),('l',640,330,'ESTERNA',-1),('m',780,330,'VOLT',.4),('l',920,330,'AVION.')],z=.002)
pannellino(pt,0,-.158,.178,.044,'IDRAULICO E CARBURANTE',[('l',90,330,'IDR 1'),('l',210,330,'IDR 2'),('l',330,330,'SERB. S'),('l',450,330,'SERB. D'),('l',570,330,'INCROCIO',-1),('g',700,330,'SCARICO'),('l',830,330,'RISC. 1'),('l',940,330,'RISC. 2')],z=.002)
prisma(n,pt,rett(.178,.128,.004,2),.0035,'nero',0,.022,.002,.0015);NB='AVION,PITOT,LUCI,RADIO,TERGI,FARO,VERR,MED'.split(',')
for j in range(6):
    for i in range(10):q=(j*7+i*3)%8;torn(n,[(.0062,0),(.0062,.002),(.0042,.0026),(.0042,.0085),(.0032,.0095),(0,.0098)],'nero',pt.p(-.153+.034*i,.118-.0385*j,.0055),pt.A,8,40,(0,1));eti(n,pt,-.153+.034*i,.1035-.0385*j,.0150,.0046,'t|'+NB[q]+'|b|n','qual',.0058,2400)
pannellino(pt,0,.205,.178,.044,'CABINA',[('m',100,330,'BIANCA',.5),('m',240,330,'NOTTE',-.7),('l',380,330,'LED'),('m',520,330,'CALDO',.2),('l',650,330,'APRE PORTA'),('l',780,330,'CICALINO'),('m',910,330,'VOLUME',.8)],z=.002)
for x in(-.11,.11):strum(n,pt,x,.305,.030,'ga|VOLT||16|32|27|30' if x<0 else 'ga|bar||0|210|150|200',z=.002)
eti(n,pt,0,.305,.070,.036,'check|AVVIO','qua',.0032,1700)
for s in(1,-1):   # lampade di lettura su stelo, maniglie d'appoggio
    o=pt.p(s*.165,.372,.0);tubi(n,[o,o+pt.Z*.040,o+pt.Z*.075-pt.Y*.050,o+pt.Z*.070-pt.Y*.095],.0050,'nero',7,14);torn(n,[(.010,-.022),(.014,-.018),(.017,.010),(.015,.011)],'nero',o+pt.Z*.066-pt.Y*.108,verso(-pt.Y+pt.Z*.35),12);torn(n,[(.0145,.009),(0,.008)],'led',o+pt.Z*.066-pt.Y*.108,verso(-pt.Y+pt.Z*.35),12,40,(0,1))
    x=s*.80;q=Piano((x,2.415,2.62),(0,0,-s),(0,0,1));tubi(n,[(s*.92,2.33,2.72),(s*.86,2.335,2.70),(s*.845,2.34,2.58),(s*.86,2.355,2.44),(s*.93,2.36,2.42)],.0105,'nero',8,18)
    # parasole ripiegato, bocchetta, altoparlante, termometro
    piatto(n,arro([(-.15,-.045),(.15,-.045),(.16,.02),(.14,.05),(-.14,.05),(-.16,.02)],2),(s*.45,2.375,2.80),(-1,0,0),(0,.45,-.89),.006,'fume',.002);tubi(n,[(s*.29,2.405,2.755),(s*.61,2.392,2.755)],.0052,'acciaio',6)
    for t in(.29,.61):tubi(n,[(s*t,2.405-.013*(t>.5),2.755),(s*t,2.455-.045*(t>.5),2.70)],.0065,'nero',7);torn(n,[(.012,-.008),(.012,.008)],'nero',(s*t,2.405-.013*(t>.5),2.755),VX,10)
    zf=2.66;xf=float(larg(zf,1.52))-.066
# ---------- porte dei piloti, da dentro
def telaio(z,y,s,off=.066):   # terna su una parete: X a destra di chi la guarda, Z verso la cabina
    e=.02;x=float(larg(z,y));gy=(float(larg(z,y+e))-float(larg(z,y-e)))/(2*e);gz=(float(larg(z+e,y))-float(larg(z-e,y)))/(2*e);N_=nor((s,-gy,-gz));P=np.array((s*x,y,z))-N_*off;X=nor(np.cross((0,1,0),-N_));return Piano(P,X,np.cross(-N_,X))
def controlla_t(q,s):assert q.Z[0]*s<0,('telaio',q.Z,s);return q
for s in(1,-1):
    pan(lambda:smax(.03,dpoli(di.z,di.y,[(3.26,1.02),(3.36,1.30),(3.27,1.50),(1.95,1.51),(1.95,1.00)],.05)),s,.070,'grigio');pan(lambda:dpoli(di.z,di.y,[(3.02,1.25),(3.06,1.46),(1.99,1.47),(1.99,1.25)],.03),s,.078,'imbscu')
    q=controlla_t(telaio(2.55,1.36,s,.079),s);sg=1 if q.X[2]>0 else -1
    # bracciolo, maniglia, sgancio d'emergenza, tasca, altoparlante, bocchetta
    P=[q.p(sg*-.34,-.085,.0),q.p(sg*-.30,-.080,.050),q.p(0,-.075,.058),q.p(sg*.24,-.080,.050),q.p(sg*.30,-.090,.0)];C=curva(P,18);ar_(n,tubo(C,1.,10,sez=np.array([(math.cos(a)*.017,math.sin(a)*.027) for a in np.linspace(0,2*PI,10,False)]),su=(0,1,0)),'cuscino',ang=70)
    prisma(n,q,rett(.052,.030,.008,3),.006,'nero',sg*.30,.045,0,.002);tubi(n,[q.p(sg*.27,.045,.006),q.p(sg*.27,.045,.030),q.p(sg*.335,.052,.032)],.0070,'acciaio',8,10);eti(n,q,sg*.36,.080,.034,.010,'t|APRE|b|n','qua',.0008,2200)
    q2=telaio(3.10,1.40,s,.079);prisma(n,q2,rett(.050,.034,.006,2),.005,'nero',0,.02,0,.002);eti(n,q2,0,.02,.046,.030,'strisce|#e8b90c|#15181b|7','qua',.0053,900);tubi(n,[q2.p(-.03,.02,.005),q2.p(-.03,.02,.026),q2.p(.03,.02,.026),q2.p(.03,.02,.005)],.0055,'giallo',8,14);eti(n,q2,0,-.030,.046,.0095,'t|SGANCIO PORTA|b|r','qua',.0008,2000)
    q3=telaio(2.30,1.13,s,.071);cuscino_(n,q3.p(0,-.01,.016),(.180,.082,.020),'cuscino',q3.A,None,.3,.18,24,8);prisma(n,q3,[(-.13,-.04),(.01,-.05),(.02,.130),(-.12,.135)],.010,'carta',0,0,.004,.001);eti(n,q3,-.055,.092,.062,.036,'check|EMERGENZE|#f6d9d3|#c81a0e','qua',.0146,1300);tubi(n,[q3.p(-.17,.074,.026),q3.p(0,.068,.034),q3.p(.17,.074,.026)],.005,'cinghia',6);torcia(n,q3.p(sg*.10,-.02,.030),q3.Y,.17,.014,'giallo')
    q4=telaio(2.86,1.13,s,.071);torn(n,[(.058,0),(.058,.004),(.050,.006),(.048,.003),(0,.003)],'nero',q4.o,q4.A,22);eti(n,q4,0,0,.047,.047,'griglia','qua',.0036,1400,cerchio(.047,18))
    q5=telaio(3.30,1.60,s,.060) if 0 else None
    # bocchetta orientabile e portabicchiere sulla spalla del cruscotto
    o=np.array((s*.875,1.715,3.09));A_=verso((-s*.55,.35,-1.));torn(n,[(.034,-.012),(.036,0),(.030,.004),(.028,.0)],'nero',o,A_,18);torn(n,[(.027,-.004),(.024,.008),(.012,.012),(.010,.004),(0,.004)],'grigio',o,A_,18)
# pedaliere: due piastre rigate per pilota, leve, cavi. Stanno a portata di gamba (ZP): chi pilota tiene le ginocchia piegate e larghe, con la barra del ciclico in mezzo
ZP=3.27
for s in(1,-1):
    for t in(-.115,.115):
        tubi(n,[(s*.52+t,1.10,ZP),(s*.52+t,1.05,ZP-.12),(s*.52+t,1.115,ZP-.185)],.0095,'allu',7,10);q=Piano((s*.52+t,1.135,ZP-.202),(-1,0,0),(0,.86,.50));prisma(n,q,rett(.048,.058,.010,3),.009,'allu',0,0,0,.003)
        for k in range(5):box(n,q.p(0,-.036+.018*k,.0105),(.040,.0032,.0016),'nero',.001,1,q.A)
    tubi(n,[(s*.52-.17,1.10,ZP),(s*.52+.17,1.10,ZP)],.013,'acciaio',8)
    for t in(-.17,.17):tubi(n,[(s*.52+t,PV+.004,ZP+.03),(s*.52+t,1.10,ZP)],.011,'allu',7);box(n,(s*.52+t,PV+.008,ZP+.03),(.022,.008,.030),'grigio',.003,2)
for k in range(5):tubi(n,[(-.70+.10*k,1.42-.02*k,3.42),(-.4+.12*k,1.30,3.50),(.05+.10*k,1.36,3.50),(.45+.07*k,1.44,3.42)],.0065+.001*(k%2),('nero','cinghia','gomma','nero','rosso')[k],6,20)
# ---------- ciclico e collettivo: impugnature vere, soffietto (origine allo snodo)
m='cic';tubi(m,[(0,0,0),(0,.16,.05),(0,.34,.02),(0,.46,-.05),(0,.52,-.06)],[.0155,.0135,.0125,.0135,.0155],'nero',12,22)
C=curva([(0,.505,-.058),(0,.545,-.060),(0,.590,-.055),(0,.630,-.049),(0,.656,-.046)],14);ar_(m,tubo(C,np.array([.016,.0185,.0195,.0190,.0180,.0178,.0182,.0188,.0190,.0192,.0205,.0225,.0220,.0170]),14,sez=np.array([(math.cos(a),math.sin(a)*1.18) for a in np.linspace(0,2*PI,14,False)]),su=(1,0,0)),'nero',ang=70)
for k in range(3):box(m,(0,.548+.018*k,-.0385-.0005*k),(.010,.0022,.0020),'gomma',.001,1)
box(m,(0,.650,-.050),(.024,.016,.024),'nero',.010,3);torn(m,[(.0065,0),(.0065,.009),(.0050,.011),(0,.0115)],'rosso',(.012,.662,-.052),verso((.15,1,-.35)),10);torn(m,[(.0075,0),(.0060,.004),(.0068,.010),(0,.011)],'grigio',(-.010,.662,-.054),verso((-.1,1,-.35)),10);box(m,(0,.622,-.030),(.0055,.011,.008),'rosso',.003,2,rx(.25));torn(m,[(.0050,0),(.0050,.006),(0,.007)],'giallo',(0,.640,-.074),verso((0,.4,-1)),8)
torn(m,[(.052,-.030),(.050,-.018),(.044,-.012),(.046,-.004),(.036,.004),(.038,.014),(.028,.022),(.029,.032),(.019,.042)],'gomma',(0,0,0),SU_,18);tubi(m,[(.014,.05,.018),(.019,.20,.045),(.017,.36,.012),(.018,.50,-.045)],.0032,'nero',5,14)
m='col';tubi(m,[(0,0,0),(0,.10,.20),(0,.17,.36)],.0135,'nero',10,10);torn(m,[(.0,0),(.018,0),(.0205,.015),(.0195,.040),(.0205,.065),(.0195,.090),(.0205,.112),(.017,.125)],'gomma',(0,.165,.35),verso((0,.4,1)),16);A_=rx(-.38);box(m,(0,.232,.505),(.034,.024,.036),'nero',.010,3,A_);q=Piano((0,.232,.505)+A_[1]*np.array(.0245),(1,0,0),A_[2]) if 0 else Piano(np.array((0,.232,.505))+np.asarray(A_[1])*.0243,(-1,0,0),np.asarray(A_[2]))
for a,b,t in((-.014,.012,'rosso'),(.014,.012,'grigio'),(-.014,-.014,'giallo')):torn(m,[(.0060,0),(.0060,.008),(0,.009)],t,q.p(a,b,0),q.A,8)
leva(m,q,.014,-.014,1,l=.013);torn(m,[(.045,-.020),(.040,-.010),(.042,0),(.030,.010),(.031,.020),(.018,.030)],'gomma',(0,0,0),verso((0,.5,1)),16)
# ---------- cielo della cabina: condotto centrale con luci a led, bocchette, altoparlanti, interfono con le cuffie
yc=2.6035;pz_=Piano((0,yc,.10),(-1,0,0),(0,0,-1));C=[(-.235,0),(-.205,-.046),(.205,-.046),(.235,0)];zz=np.linspace(1.74,-1.62,20);r=np.array([[(a,min(float(S_(z,2))-.047,yc)+b,z) for a,b in C] for z in zz]);q=maglia(r,np.stack([np.broadcast_to(zz[:,None],(20,4)),np.broadcast_to(np.array([0,.055,.465,.52]),(20,4))],-1));g=np.cross(q[0][q[1][1][1]]-q[0][q[1][1][0]],q[0][q[1][1][2]]-q[0][q[1][1][0]]);ar_(n,q if g[1]<0 else (q[0],[f[::-1] for f in q[1]],q[2]),'forato',ang=30)
yl=yc-.047
for z in(1.15,.10,-.95):
    prisma(n,Piano((0,yl,z),(-1,0,0),(0,0,-1)),rett(.105,.300,.02,3),.008,'grigio',0,0,0,.003);box(n,(0,yl-.0085,z),(.078,.0025,.270),'luce',.002,1);LAMPA.append(((0,yl-.03,z),(0,-1,0),.16,1.25))
    for s in(1,-1):
        torn(n,[(.031,0),(.031,.004),(.024,.007),(.021,.004),(.019,.009),(.007,.012),(0,.012)],'nero',(s*.165,yl,z+.40),((1,0,0),(0,0,1),(0,-1,0)),16)
for z in(.63,-.42):q=Piano((0,yl,z),(-1,0,0),(0,0,-1));torn(n,[(.075,0),(.075,.005),(.066,.007)],'grigio',q.o,q.A,22);eti(n,q,0,0,.066,.066,'griglia','qua',.0055,1300,cerchio(.066,20))
for i,(z,s) in enumerate(((1.42,-1),(-.60,-1),(-1.30,1))):
    q=Piano((s*.300,2.575,z),(-1,0,0),(0,0,-1));scatola_c(n,q,0,0,.050,.060,.016,'nero',.006);pannellino(q,0,0,.046,.055,'INTERFONO',[('m',280,300,'VOL',.3),('l',720,300,'VOCE'),('l',280,680,'CABINA'),('l',720,680,'RADIO',-1)],z=.031)
for s in(1,-1):   # corrimano gialli, binario delle flebo
    fune_mano(n,[(s*.63,2.565,1.42),(s*.625,2.510,1.36),(s*.625,2.505,.60),(s*.625,2.505,-.25),(s*.625,2.510,-.98),(s*.63,2.565,-1.04)],.0125)
    for z in(.57,-.345):tubi(n,[(s*.625,2.505,z),(s*.632,2.57,z)],.009,'giallo',6)
# ---------- parete medica a sinistra: rotaia coi suoi apparecchi, monitor vivo, prese dell'ossigeno
for z0_,z1_ in((-1.05,1.28),):
    for y in(1.500,):
        P=[telaio(z,y,1,.100).o for z in np.linspace(z0_,z1_,12)];tubi(n,P,.0085,'acciaio',8)
        for z in np.linspace(z0_+.04,z1_-.04,6):a=telaio(z,y,1,.074);tubi(n,[a.o,a.p(0,0,.027)],.008,'grigio',6)
def su_rotaia(z,y=1.50):return telaio(z,y,1,.108)
for z,v in((.82,'12,0'),(.98,'5,0')):   # pompe a siringa
    q=su_rotaia(z,1.44);scatola_c(n,q,0,0,.070,.050,.034,'chiaro',.008);piastra(n,q,-.012,.004,.050,.038,'pompa|'+v,.002,'quas',.068,1500,.004,'nero',0);torn(n,[(.011,-.045),(.011,.03),(.004,.032),(.004,.052)],'trasp',q.p(.054,.0,.074),(q.X,q.Z,-q.Y) if 0 else (q.Z,q.X,q.Y),10)
q=su_rotaia(.62,1.44);scatola_c(n,q,0,0,.055,.060,.040,'giallo',.010);piastra(n,q,0,.026,.044,.022,'t|ASPIRATORE|b|n',.002,'qua',.080,1500,.004,'nero',0);manopola(n,q,-.02,-.022,.011,.012,'nero',.5,.080);strum(n,q,.022,-.022,.013,'ga|bar||0|1|0.4|0.8',z=.080,vit=0,seg=14);torn(n,[(.034,-.075),(.036,-.07),(.036,.05),(.032,.056),(0,.058)],'trasp',q.p(-.098,-.01,.036),SU_,16);torn(n,[(.037,.045),(.037,.062),(0,.066)],'blus',q.p(-.098,-.01,.036),SU_,16)
q=su_rotaia(.30,1.46);scatola_c(n,q,0,0,.105,.036,.016,'verdes',.006);eti(n,q,0,.021,.095,.0105,'t|OSSIGENO|#ffffff|#1f7d43','qua',.0325,1700)
for i,x in enumerate((-.062,0,.062)):torn(n,[(.013,0),(.013,.010),(.009,.012),(.009,.022),(.012,.024),(.012,.030),(0,.031)],'ottone' if i else 'verdes',q.p(x,-.010,.032),q.A,12)
o=q.p(.062,-.010,.062);torn(n,[(.015,-.055),(.015,.070),(.010,.075)],'trasp',o,SU_,12);torn(n,[(.010,.070),(.014,.074),(.014,.090),(0,.092)],'verdes',o,SU_,12);torn(n,[(.024,-.130),(.026,-.125),(.026,-.070),(.017,-.060),(.017,-.052)],'trasp',o,SU_,14)
tubi(n,[tuple(o+np.array((0,-.12,0))),tuple(o+np.array((-.06,-.20,-.05))),(.80,1.30,-.10),(.72,1.275,-.40),(.62,1.30,-.62)],.0050,'verdes',6,30)
# monitor su braccio snodato
q=controlla_t(telaio(-.20,2.02,1,.074),1);prisma(n,q,rett(.040,.055,.008,2),.012,'grigio',0,0,0,.003);mo=np.array((.800,1.945,-.300));tubi(n,[q.p(0,0,.012),q.p(0,-.01,.050)],.012,'grigio',8);tubi(n,[q.p(0,-.01,.052),tuple((q.p(0,-.01,.052)+mo)/2+np.array((0,.02,.06))),tuple(mo+np.array((.045,.0,.02)))],.0135,'allu',8,10);torn(n,[(.019,-.024),(.019,.024)],'nero',tuple((q.p(0,-.01,.052)+mo)/2+np.array((0,.018,.058))),SU_,12)
pm=Piano(mo,nor(np.cross((0,1,0),(.93,.0,.36))),(0,1,0));pm=pm if pm.Z@np.array((-.93,0,-.36))>0 else Piano(mo,-pm.X,(0,1,0));pm=Piano(mo,pm.X,pm.Y*.985+pm.Z*.17);scatola_c(n,pm,0,0,.162,.122,.034,'chiaro',.014,3);cornicetta(n,pm,0,.014,.130,.088,.156,.108,.010,'nero',.068,.012,.004,.006);SCH.append([pm.p(0,.014,.0735),pm.X,pm.Y,.130,.088]);SCH.append(BUS);LAMPB.append((pm.p(0,.014,.10),pm.Z,.07,.55))
for i in range(5):tasto(n,pm,-.105+.036*i,-.106,.0135,.0068,.004,'grigio','ta|1|1|'+('ECG','SpO2','PRESS','TEMP','ALLARME')[i]+('|#5a1d14' if i==4 else '|#23282b'),z=.068)
manopola(n,pm,.112,-.104,.0115,.012,'verdes',.3,.068);tubi(n,[pm.p(-.10,.122,.030),pm.p(-.10,.158,.030),pm.p(.10,.158,.030),pm.p(.10,.122,.030)],.0095,'nero',8,16)
for k,cm in enumerate(('verdes','rosso','blus')):tubi(n,[pm.p(-.13+.03*k,-.115,.02),pm.p(-.13+.03*k,-.20,.06),(.70+.02*k,1.50,-.38-.03*k),(.64+.03*k,1.31,-.42-.05*k),(.60+.02*k,1.262,-.50-.04*k)],.0030,cm,5,26)
# armadietto dietro il sedile di sinistra: cassetti con etichette, sopra zaino e coperte
q=Piano((.70,1.36,1.38),(1,0,0),(0,1,0));scatola_c(n,Piano((.70,1.33,1.40),(1,0,0),(0,1,0)),0,0,.235,.355,.0,'chiaro',.0) if 0 else None
q=Piano((.735,1.30,1.470),(1,0,0),(0,1,0));q=Piano((.735,1.30,1.470),(-1,0,0),(0,1,0)) if q.Z[2]>0 else q;box(n,(.735,1.30,1.615),(.215,.335,.145),'chiaro',.012,2)
for j,(t,cm) in enumerate((('VIE AEREE','#23507e'),('MEDICAZIONI','#c81a0e'),('FARMACI','#e7b20a'),('IPOTERMIA','#dd6a3c'),('STECCHE','#1f7d43'))):
    y=.245-.120*j;prisma(n,q,rett(.198,.054,.008,2),.012,'interno',0,y,.0,.004);eti(n,q,-.065,y+.018,.115,.020,f'cassetto|{t}|{cm}','qua',.0125,1300);tubi(n,[q.p(.055,y-.012,.012),q.p(.055,y-.012,.030),q.p(.155,y-.012,.030),q.p(.155,y-.012,.012)],.0052,'acciaio',7,14);prisma(n,q,rett(.010,.014,.003,2),.010,'nero',-.170,y-.022,.012,.002)
borsa(n,Piano((.735,1.775,1.470),q.X,q.Y),0,0,.165,.110,.075,'giubba','croce|');eti(n,Piano((.735,1.775,1.470),q.X,q.Y),0,-.045,.045,.040,'croce|','qua',.176,1500)
# bombola grande dell'ossigeno nell'angolo di fondo, con riduttore e manometro
o=np.array((.905,1.02,-1.50));torn(n,[(0,0),(.066,.0),(.072,.015),(.072,.60),(.060,.655),(.026,.685),(.024,.70)],'chiaro',o,SU_,22);etiTubo(n,o+np.array((0,.33,0)),SU_,.072,.13,PI-1.15,PI+1.15,'ossigeno','qua',12,1100);torn(n,[(.027,.685),(.030,.695),(.030,.735),(.018,.745)],'ottone',o,SU_,14)
for y in(.12,.52):anello(n,.075,.007,'cinghia',o+np.array((0,y,0)),SU_,22,6);box(n,o+np.array((.075,y,0)),(.022,.014,.030),'grigio',.004)
strum(n,Piano(o+np.array((-.034,.725,.0)),(0,0,1),(0,1,0)) if Piano(o,(0,0,1),(0,1,0)).Z[0]<0 else Piano(o+np.array((-.034,.725,.0)),(0,0,-1),(0,1,0)),0,0,.024,'ga|bar||0|250|180|220',vit=0,seg=16);tubi(n,[tuple(o+np.array((0,.72,.03))),tuple(o+np.array((.02,.80,.10))),(.955,1.62,-1.10),(.965,1.52,-.60),(.955,1.47,.18)],.0055,'verdes',6,30)
# armadio dei teli e delle coperte fra bombola e sedili
q=Piano((.625,1.52,-1.505),(1,0,0),(0,1,0));q=q if q.Z[2]>0 else Piano(q.o,(-1,0,0),(0,1,0));box(n,(.625,1.30,-1.600),(.150,.345,.090),'chiaro',.010,2);prisma(n,Piano((.625,1.30,-1.510),q.X,q.Y),rett(.138,.330,.012,3),.010,'interno',0,0,0,.004);eti(n,Piano((.625,1.30,-1.510),q.X,q.Y),0,.20,.100,.075,'croce|PRIMO SOCCORSO','qua',.0105,1300);prisma(n,Piano((.625,1.30,-1.510),q.X,q.Y),rett(.012,.032,.004,2),.014,'nero',.110,-.02,.010,.003);eti(n,Piano((.625,1.30,-1.510),q.X,q.Y),0,-.17,.105,.090,'check|CONTROLLO','qua',.0105,1200)
for k in range(3):cuscino_(n,(.625,1.675+.052*k,-1.590),(.140,.085,.029),('telo','blus','oliva')[k],AX,solchi((-.35,.35),(),.004,.05,.0),.4,.24,26,8)
# ---------- barella: telaio, gambe a croce, materasso a sezioni, fermacapo, cinture
BX=.56
for t in(-.228,.228):
    tubi(n,[(BX+t,1.185,1.06),(BX+t,1.17,1.00),(BX+t,1.17,-1.02),(BX+t,1.185,-1.08)],.0165,'allu',10,30);binario(BX+t*.98,-1.06,1.04)
    for z in(.62,-.62):
        for u in(1,-1):tubi(n,[(BX+t*.97,1.155,z+u*.17),(BX+t*.97,PV+.022,z-u*.17)],.011,'allu',8);torn(n,[(.021,-.010),(.021,.010)],'nero',(BX+t*.97,PV+.020,z-u*.17),VX,12)
        torn(n,[(.015,-.016),(.015,.016)],'acciaio',(BX+t*.97,1.055,z),VX,10)
    for z in(.30,-.20):tubi(n,[(BX+t*1.05,1.18,z+.20),(BX+t*1.13,1.285,z+.18),(BX+t*1.13,1.285,z-.18),(BX+t*1.05,1.18,z-.20)],.0085,'acciaio',7,18) if t>0 else None
for z in(.95,.30,-.35,-.98):tubi(n,[(BX-.225,1.158,z),(BX+.225,1.158,z)],.010,'allu',7)
for z in(1.075,-1.095):tubi(n,[(BX-.17,1.19,z),(BX+.17,1.19,z)],.0175,'gomma',10,6)
for z0_,z1_ in((.94,.36),(.33,-.42),(-.45,-1.00)):c=(z0_+z1_)/2;h=(z0_-z1_)/2;cuscino_(n,(BX,1.2015,c),(.222,h,.036),'telo',AX,solchi((-.93,.93),(),.004,.03,.0),.30,.16,34,8)
cuscino_(n,(BX,1.246,-.80),(.150,.110,.020),'blus',AX,lambda a,b:-.010*np.exp(-(a**2+b**2)*3),.45,.35,26,8)
for s in(1,-1):cuscino_(n,(BX+s*.162,1.300,-.80),(.036,.095,.062),'giallo',AX,None,.35,.3,20,8)
for z in(.52,-.02,-.52):
    cinghia(n,[(BX-.250,1.165,z),(BX-.236,1.226,z),(BX-.12,1.2405,z),(BX+.12,1.2405,z),(BX+.236,1.226,z),(BX+.250,1.165,z)],[(-1,0,0),(-.7,.7,0),(0,1,0),(0,1,0),(.7,.7,0),(1,0,0)],.048,.0028,'cinghia',20);fibbia(n,Piano((BX-.05,1.2440,z),(1,0,0),(0,0,-1)),0,0,.030,.026)
eti(n,Piano((BX-.2445,1.172,.12),(0,0,-1),(0,1,0)) if Piano((0,0,0),(0,0,-1),(0,1,0)).Z[0]<0 else Piano((BX-.2445,1.172,.12),(0,0,1),(0,1,0)),0,0,.14,.0100,'t|BARELLA  MAX 180 kg|n|g','qua',.0,1600)
# ---------- sedili di fondo: telaio di tubo e tela
def sedile_c(x,z,mt='telo'):
    b=1.24
    for t in(-.215,.215):tubi(n,[(x+t,PV+.01,z+.20),(x+t,b,z+.22),(x+t,b+.012,z-.10),(x+t,b+.30,z-.20),(x+t,b+.80,z-.265)],.0115,'allu',8,30);tubi(n,[(x+t,PV+.01,z-.24),(x+t,b+.0,z-.02)],.0095,'allu',7);torn(n,[(.020,0),(.020,.006),(.012,.012)],'acciaio',(x+t,PV,z+.20),SU_,10)
    tubi(n,[(x-.215,b,z+.22),(x+.215,b,z+.22)],.0115,'allu',8);tubi(n,[(x-.215,b+.80,z-.265),(x+.215,b+.80,z-.265)],.0115,'allu',8)
    cuscino_(n,(x,b+.045,z+.055),(.205,.185,.045),mt,AX,solchi((-.5,0,.5),(),.008,.04,.004),.34,.24,40,12);A=rx(-.17);cuscino_(n,(x,b+.42,z-.205),(.200,.300,.034),mt,A,solchi((-.5,0,.5),(-.35,.30),.008,.035,.004),.34,.22,40,16);cuscino_(n,(x,b+.835,z-.250),(.115,.070,.034),mt,A,None,.36,.34,24,10)
    for t in(-1,1):cinghia(n,[(x+t*.075,b+.76,z-.245),(x+t*.085,b+.60,z-.205),(x+t*.082,b+.34,z-.155),(x+t*.05,b+.16,z-.085),(x+t*.018,b+.108,z-.02)],(0,.3,1.),.042,.0028,'cinghia',16);cinghia(n,[(x+t*.205,b+.03,z-.09),(x+t*.16,b+.098,z-.04),(x+t*.03,b+.100,z-.010)],[(t*.6,.8,.1),(t*.2,1,.2),(0,1,.3)],.042,.0028,'cinghia',10)
    torn(n,[(.030,0),(.032,.010),(.022,.014),(0,.015)],'acciaio',(x,b+.104,z-.008),verso((0,.92,.35)),14)
    LAMPA.append(((x,2.52,z+.25),(0,-1,0),.03,.05))
for x in(-.30,.22):sedile_c(x,-1.36)
# ---------- rete di fondo sopra i sedili: borse, coperte, caschi, rotolo di cima
yn0,yn1=2.175,2.500
def frete(u,v):x=-.62+u*1.06;return(x,yn0+v*(yn1-yn0)-.02*math.sin(u*PI)*(1-v),-1.505+.035*math.sin(v*PI)+.030*math.sin(u*PI)*math.sin(v*PI))
box(n,(-.09,yn0-.012,-1.600),(.54,.010,.100),'chiaro',.005)
borsa(n,Piano((-.40,2.300,-1.675),(1,0,0),(0,1,0)),0,0,.165,.095,.060,'giubba',None,0,0);rotolo(n,(-.115,2.295,-1.585),((1,0,0),(0,1,0),(0,0,1)),.100,.0085,4,'cima',2);cuscino_(n,(.165,2.235,-1.600),(.135,.075,.045),'blus',AX,solchi((-.4,.4),(),.004,.05),.4,.25,24,8);cuscino_(n,(.165,2.325,-1.600),(.125,.070,.042),'oliva',AX,solchi((-.4,.4),(),.004,.05),.4,.25,24,8)
rete_(n,frete,9,4,'cinghia',.0030,4,16);tubi(n,[frete(u,1) for u in np.linspace(0,1,14)],.007,'cinghia',6);tubi(n,[frete(u,0) for u in np.linspace(0,1,14)],.007,'cinghia',6)
# ---------- destra, dietro il portellone: postazione del verricellista
q=controlla_t(telaio(-.455,1.62,-1,.076),-1);prisma(n,q,rett(.062,.140,.010,3),.010,'grigio',0,.02,0,.004);pannellino(q,0,.085,.054,.062,'VERRICELLO',[('g',250,300,'TAGLIO'),('l',700,300,'ARMATO'),('m',250,700,'VELOC.',.4),('l',700,700,'LUCE')],z=.010)
o=q.p(0,-.060,.030);box(n,o,(.026,.052,.020),'nero',.010,3,q.A);torn(n,[(.013,0),(.013,.010),(0,.011)],'giallo',q.p(0,-.035,.050),q.A,12);box(n,q.p(0,-.072,.051),(.008,.012,.004),'rosso',.002,1,q.A);C_=[q.p(0,-.112,.030),q.p(-.01,-.20,.05),q.p(.03,-.29,.06),q.p(.06,-.20,.04),q.p(.05,-.06,.02)];spirale(n,C_,.0075,.0024,30,'gomma')
q=telaio(-.455,1.25,-1,.066);prisma(n,q,rett(.052,.078,.008,2),.040,'grigio',0,0,0,.006);eti(n,q,0,.028,.044,.024,'t|CAVO DI SICUREZZA/OPERATORE|n|g','qua',.0405,1700);cinghia(n,[q.p(0,-.078,.020),q.p(.01,-.13,.045),q.p(.05,-.20,.055),q.p(.09,-.24,.030)],q.Z,.030,.003,'giallo',12);fibbia(n,q.sub(.095,-.245,.030,rot=-.8),0,0,.020,.016)
q=telaio(-1.36,1.20,-1,.066);borsa(n,Piano((-.735,1.145,-1.545),(1,0,0),(0,1,0)),0,0,.165,.160,.085,'rosso','croce|',1,1);maniglione(n,telaio(-.455,1.98,-1,.074) if 0 else telaio(1.60,1.60,-1,.078),0,0,.190,.050,.0125);maniglione(n,telaio(-1.10,1.60,-1,.094),0,0,.170,.045,.0125)
estintore(n,(-.905,PV+.045,1.655),.34,.052,'rosso',(0,1,0),(1,0,-.2));q=Piano((-.905+.0,PV+.03,1.655),(1,0,0),(0,0,-1));box(n,(-.945,PV+.20,1.66),(.018,.10,.045),'grigio',.006)
# targhette sotto i finestrini e linguette d'uscita
for s in(1,-1):
    for z in((.98,.16,-.80) if s>0 else (-.80,)):q=telaio(z,1.535,s,.060);eti(n,q,0,.0,.105,.0135,'t|USCITA DI EMERGENZA: TIRA LA LINGUETTA|#ffffff|r','qua',.0,1500);q2=telaio(z+.20,1.585,s,.060);cinghia(n,[q2.p(0,0,.004),q2.p(0,-.02,.010),q2.p(.004,-.055,.012)],q2.Z,.020,.002,'rosso',6)
for z,s,t in((-.455,-1,'uscita|USCITA'),(1.60,1,'t|CINTURE/ALLACCIATE|g|n')):q=telaio(z,2.085,s,.074);prisma(n,q,rett(.075,.030,.004,2),.004,'nero',0,0,0,.0015);eti(n,q,0,0,.072,.027,t,'quas' if 'uscita' in t else 'qual',.0043,1600)
q=telaio(1.60,1.86,1,.074);eti(n,q,0,.0,.070,.095,'testo|IN CABINA|#f1efe4|#0b3c48|8','qua',.0008,1400);q=telaio(-1.36,1.88,-1,.074);eti(n,q,0,0,.115,.080,'piano|DOTAZIONI DI BORDO','qua',.0008,1400)
# ---------- portellone, faccia interna
q=controlla_t(telaio(.57,1.27,-1,.075),-1);sg=1 if q.X[2]>0 else -1;prisma('poi',q,rett(.075,.040,.008,3),.007,'nero',-sg*.66,.09,0,.002);tubi('poi',[q.p(-sg*.66,.09,.007),q.p(-sg*.66,.09,.036),q.p(-sg*.57,.098,.038)],.0085,'rosso',8,12);eti('poi',q,-sg*.66,.040,.070,.0100,'t|APRE  CHIUDE|b|n','qua',.0008,1700);maniglione('poi',q.sub(sg*.66,.0),0,.03,.13,.045,.0115);eti('poi',q,0,.115,.150,.016,'t|NON APRIRE SENZA CAVO DI SICUREZZA|n|g','qua',.0008,1300)
def ft(u,v):return tuple(q.p((u-.5)*.62,-.20+v*.19+.0*u,.010+.030*math.sin(v*PI*.9+.2)))
rete_('poi',ft,9,4,'cinghia',.0026,4,12);tubi('poi',[ft(u,1) for u in np.linspace(0,1,10)],.006,'cinghia',6);prisma('poi',q,[(-.22,-.18),(-.02,-.18),(-.02,.02),(-.21,.03)],.010,'giubba',0,0,.006,.003);cuscino_('poi',q.p(.13,-.115,.022),(.10,.06,.020),'blus',q.A,None,.4,.3,20,8)
# ---------- oggetti appesi: cuffie, flebo, casco (origine al gancio)
def appeso(nome,p,l):APP.append([nome,[round(float(v),4) for v in p],l])
m='ap1';appeso(m,(-.300,2.542,-.655),.20);tubi(m,[(0,0,0),(0,-.012,.010),(0,-.02,0)],.003,'acciaio',5,6);C=curva([(-.078,-.150,0),(-.070,-.060,0),(0,-.020,0),(.070,-.060,0),(.078,-.150,0)],20);ar_(m,nastro(C,np.array([(c[0],c[1]+.10,0) for c in C]),.026,.006),'nero',ang=60)
for s in(1,-1):torn(m,[(.030,-.014),(.040,-.006),(.040,.010),(.034,.018),(0,.020)],'verdes',(s*.086,-.165,0),verso((s,0,0)),16);torn(m,[(.036,0),(.040,.010),(.030,.018),(0,.012)],'nero',(s*.080,-.165,0),verso((-s,0,0)),16)
tubi(m,[(.086,-.190,.02),(.070,-.225,.075),(.030,-.228,.095)],.0025,'nero',5,10);cuscino_(m,(.018,-.228,.098),(.014,.009,.009),'nero',None,None,.8,.8,10,6);spirale(m,[(-.090,-.20,0),(-.10,-.30,.01),(-.05,-.40,.02),(.0,-.30,-.01),(.0,-.05,-.03)],.006,.0019,24,'gomma')
m='ap2';appeso(m,(.625,2.490,-.300),.24);tubi(m,[(0,0,0),(0,-.020,.0),(.008,-.032,0),(0,-.042,0)],.0028,'acciaio',5,8);cuscino_(m,(0,-.150,0),(.056,.098,.020),'trasp',((1,0,0),(0,1,0),(0,0,1)),None,.5,.28,22,12);
for s in(1,-1):eti(m,Piano((0,-.150,s*.0212),(s,0,0),(0,1,0)),0,0,.040,.070,'gocce','qua',.0,1400)
torn(m,[(.006,-.275),(.010,-.270),(.010,-.255),(.005,-.248)],'trasp',(0,0,0),SU_,10);tubi(m,[(0,-.272,0),(.01,-.42,.01),(-.02,-.62,.03),(.00,-.82,-.03),(-.03,-1.02,-.10),(-.05,-1.20,-.12)],.0030,'trasp',5,24)
m='ap3';appeso(m,(-.625,2.490,-1.00),.17);tubi(m,[(0,0,0),(0,-.030,0)],.004,'cinghia',5);cuscino_(m,(0,-.150,0),(.105,.115,.130),'arancio',((1,0,0),(0,1,0),(0,0,1)),None,.62,.62,26,16);box(m,(0,-.150,.118),(.080,.040,.020),'nero',.018,3);cinghia(m,[(-.10,-.19,.02),(-.06,-.27,.03),(.06,-.27,.03),(.10,-.19,.02)],(0,-1,0),.018,.002,'cinghia',10)
