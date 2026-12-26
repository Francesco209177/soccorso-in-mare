"""Plancia della «Procella»: si esegue dentro motovedetta3d.py dopo la tuga. Pezzi: inp pareti, cielo e pagliolo; int tutto l'arredo; vol ruota, maS maD manette, ap1.. oggetti appesi.
Prepara SCH (schermi e strumenti vivi), LAMPA LAMPB (lampade per la luce cotta), APP (perni degli oggetti appesi).
Restano fermi: ruota (0,1.66,1.60) raggio .19, perni delle manette, sedili SED, occhio di chi guida (0,2.44,1.02)."""
PV=1.02;IP='inp';IQ='int#g';n='int';SCH=[];LAMPA=[];LAMPB=[];APP=[]
# ---------- pianta della tuga alle varie quote (fuori), e terne appoggiate alle pareti viste da dentro
def frV(x,y):
    w,f,p_,e=[float(np.interp(y,RG[:,0],RG[:,j])) for j in range(1,5)];a,b=(f+p_)/2,f
    for _ in range(40):
        c=(a+b)/2
        if laV(c,y)>abs(x):a=c
        else:b=c
    return a
def telV(z,y,s,off=.052):  # fiancata: Z verso il centro
    e=.02;gy=(laV(z,y+e)-laV(z,y-e))/(2*e);gz=(laV(z+e,y)-laV(z-e,y))/(2*e);N_=nor((s,-gy,-gz));return _terna(np.array((s*laV(z,y),y,z))-N_*off,-N_)
def telF(x,y,off=.052):e=.02;gx=(frV(x+e,y)-frV(x-e,y))/(2*e);gy=(frV(x,y+e)-frV(x,y-e))/(2*e);N_=nor((-gx,-gy,1));return _terna(np.array((x,y,frV(x,y)))-N_*off,-N_)
telA=lambda x,y,off=.052:_terna((x,y,float(np.interp(y,RG[:,0],RG[:,3]))+off),(0,0,1))
cielo=lambda z,x=0.,h=0.:Piano((x,3.080-h,z),(-1,0,0),(0,0,-1))          # soffitto, visto da sotto
# ---------- pelle interna con le stesse finestre, cornici imbullonate
ci=tuga([tuple(q) for q in RG],'interno',96 if VEL else 140,passi=14 if VEL else 22,uv=1);nci=lambda:ci.N[ci.T].mean(1)
for nome,f,sel in FINV:d=ci.taglia(f(ci),sel(nci())&(ci.gr==0),nome);ci.gr[d]=1
ci.esce(IP,ci.gr==0,dentro=True,mat='interno');fin_b=[b for b in ci.loops]
def giro_viti(b,dist,passo,r=.0085,h=.008,mat='acciaio'):
    for c,ch in ci.loops[b]:
        P=ci.Q[c];N=-ci.N[c]
        if ch:P=np.r_[P,P[:1]];N=np.r_[N,N[:1]]
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];k=int(l[-1]/passo);q=(np.arange(k)+.5)*l[-1]/k;u=np.r_[True,np.diff(l)>1e-7];P2=np.stack([np.interp(q,l[u],P[u,j]) for j in range(3)],1);N2=nor(np.stack([np.interp(q,l[u],N[u,j]) for j in range(3)],1));P3=np.stack([np.interp(np.clip(q+.01,0,l[-1]),l[u],P[u,j]) for j in range(3)],1);B=nor(np.cross(N2,P3-P2));ce=P.mean(0);B=B*np.sign(((P2-ce)*B).sum(1))[:,None]
        for p_,nn,bb in zip(P2,N2,B):bullone(n+'#g',p_+bb*dist+nn*.004,verso(nn),r,h,mat)
for b in fin_b:ci.cornice(IQ,b,.105,.006,'chiaro',True,passo=.05);ci.cornice(IQ,b,.040,.016,'gomma',True,passo=.05);giro_viti(b,.034,.135)
# ---------- pannelli che seguono la parete
ZF=lambda:np.abs(nci()[:,0])
def pan(f,sel,o1,mat,e=.008,o0=.049):ci.pannello(n,f(),sel&(ci.gr==0),o0,o1,mat,e)
la=lambda s:nci()[:,0]*s>.45
re_=lambda c,h,yc,hy,r=.03:(lambda:drett(ci.z,ci.y,c,yc,h,hy,r))
for s in(1,-1):
    for a,b in((-1.465,-.425),(-.335,.815),(.905,1.34)):pan(re_((a+b)/2,(b-a)/2,1.90,.165),la(s),.082,'imbott');pan(re_((a+b)/2,(b-a)/2,1.385,.310),la(s),.066,'crusc')
    pan(re_(-2.21,.62,1.36,.285),la(s),.066,'crusc')
    pan(re_(-.05,1.44,3.005,.050,.02),la(s),.066,'forato')
    for z in(-.38,.86,-1.545):ci.taglia(ci.z-z,la(s));pan(lambda z=z:smax(.004,np.abs(ci.z-z)-.030,1.06-ci.y,ci.y-2.140),la(s),.094,'chiaro',.012)
# montanti di prua imbottiti, parete di poppa
for x in(-.47,.47):pan(lambda x=x:drett(ci.x,ci.y,x,2.57,.012,.30,.01),nci()[:,2]>.3,.070,'nero',.006)
pan(lambda:drett(ci.x,ci.y,.17,2.24,.26,.62,.03),nci()[:,2]<-.5,.064,'forato');pan(lambda:drett(ci.x,ci.y,-1.17,2.02,.20,.84,.03),nci()[:,2]<-.5,.064,'forato')
# ---------- cielo: pannelli forati, listelli, plafoniere a led, corrimano
r=np.array([[(x*(laV(z,3.08)-.045),3.080,z) for x in np.linspace(-1,1,13)] for z in np.linspace(-2.93,1.80,22)]);q=maglia(r,r[...,[0,2]]);t_=tri(q[1]);g=np.cross(q[0][t_[:,1]]-q[0][t_[:,0]],q[0][t_[:,2]]-q[0][t_[:,0]]).sum(0);ar_(IP,q if g[1]<0 else (q[0],[f[::-1] for f in q[1]],q[2]),'interno',ang=30)
for z in(.86,-.02,-.90,-1.78,-2.56):
    for x in(-1.0,0,1.0):h=.42 if z>-2.3 else .33;w=.475 if x==0 else min(.475,laV(z+h,3.08)-.07-.50 if z>0 else .475)/1.;xc=x if x==0 else math.copysign(.51+min(.47,(min(laV(z+h,3.08),laV(z-h,3.08))-.10-.51)/2),x);w=.475 if x==0 else abs(xc)-.51;prisma(n,cielo(z),rett(w,h,.03,3),.012,'forato',-xc,0,0,.004)
for z in(.86,-.90,-2.56):
    q=cielo(z,0,.012);prisma(n,q,rett(.31,.058,.014,3),.014,'grigio',0,0,0,.004);box(n,q.p(0,0,.0145),(.285,.036,.002),'luce',.001,1,q.A);LAMPA.append(((0,3.02,z),(0,-1,0),.16,1.15))
for x in(-.62,.62):
    tubi(n,[(x,3.07,1.12),(x,2.985,1.04),(x,2.980,.2),(x,2.980,-1.6),(x,2.985,-2.36),(x,3.07,-2.44)],.0145,'giallo',9,34)
    for z in(.30,-.62,-1.55):tubi(n,[(x,2.98,z),(x,3.075,z)],.009,'giallo',7);torn(n,[(.024,0),(.024,.004),(0,.005)],'giallo',(x,3.074,z),((1,0,0),(0,0,1),(0,-1,0)),12)
for z,x in((.42,.82),(-1.34,-.82)):q=cielo(z,x,.012);torn(n,[(.055,0),(.055,.010),(.040,.026),(.018,.030),(0,.030)],'bianco',q.o,q.A,20);torn(n,[(.004,.030),(0,.033)],'rosso',q.p(.022,0,-.004),q.A,6)      # rivelatori di fumo
for x in(-.95,.95):q=cielo(-.46,x,.012);torn(n,[(.080,0),(.080,.006),(.070,.009)],'grigio',q.o,q.A,22);eti(n,q,0,0,.070,.070,'griglia','qua',.0070,1200,cerchio(.070,20))
# ---------- pagliolo: tappeto di gomma, boccaporti, binari
lf=lambda z:laV(z,1.10)-.045
piana(IP,-1.8,1.8,-2.99,2.60,PV,'tappeto',30 if not VEL else 20,44 if not VEL else 26,lf)
for z,h,t in((-.10,.36,'VANO MACCHINE'),(-1.95,.30,'GAVONE')):
    q=Piano((0,PV,z),(-1,0,0),(0,0,1));prisma(n,q,rett(.40,h,.05,4),.006,'allu',0,0,0,.003);prisma(n,q,rett(.355,h-.045,.03,3),.0085,'tappeto',0,0,0,.002);eti(n,q,0,h-.095,.15,.022,f't|{t}|n|g','qua',.0090,900)
    for x,y in((-.31,-h+.09),(.31,-h+.09),(-.31,h-.09),(.31,h-.09)):torn(n,[(.034,0),(.034,.010),(.028,.012),(.024,.006),(0,.006)],'acciaio',q.p(x,y,0),q.A,16);anello(n,.019,.0035,'acciaio',q.p(x,y,.0095),q.A,14,5)
for x in(-1.42,1.42):binario(x,-1.45,1.15)
# ---------- consolle: parte centrale e due ali girate verso chi guida
IN=.62;FI=.45;pcn=Piano((0,1.86,1.98),(-1,0,0),(0,math.cos(IN),math.sin(IN)))
def ala_(s):d=np.array((s*math.cos(FI),0,-math.sin(FI)));Zh=np.array((-s*math.sin(FI),0,-math.cos(FI)));o=np.array((s*.64,1.86,1.98))+d*.47;return Piano(o,-d if s>0 else d,np.array((0,math.cos(IN),0))-Zh*math.sin(IN))
pwS,pwD=ala_(1),ala_(-1)
YB,YT=-.27,.245
prisma(n,pcn,np.array([(.640,YB+.02),(.625,YB),(-.625,YB),(-.640,YB+.02),(-.640,YT),(.640,YT)]),.030,'crusc',0,0,-.030,.004)
for pw in(pwS,pwD):prisma(n,pw,np.array([(.470,YB+.02),(.455,YB),(-.440,YB),(-.470,YB+.06),(-.470,YT),(.470,YT)]),.030,'crusc',0,0,-.030,.004)
for s,pw in((1,pwS),(-1,pwD)):  # cunei fra il centro e le ali
    yy=np.linspace(YB,YT,8);A=np.array([pcn.p(-s*.640,y,-.002) for y in yy]);Bb=np.array([pw.p((.470 if s>0 else -.470),y,-.002) for y in yy]);g_=maglia(np.stack([A,(A+Bb)/2+(0,.002,0),Bb],1));t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(n,g_ if c_[2]<0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'nero',ang=60)
def schermo_(pi,x,y,hx=.262,hy=.168,tasti=6):
    cornicetta(n,pi,x,y,hx,hy,hx+.026,hy+.030,.020,'nero',0,.012,.004,.007);SCH.append([pi.p(x,y,.0135),pi.X,pi.Y,hx,hy]);LAMPB.append((pi.p(x,y,.05),pi.Z,.12,.85))
    for i in range(tasti):tasto(n,pi,x-hx*.80+hx*1.6*i/(tasti-1),y-hy-.0135,.0165,.0060,.0040,'grigio','ta|3|1|GIORNO,MENU,NOTTE|#23282b' if i==tasti//2 else None,z=.0200)
    viti4(n,pi,x,y,hx+.019,hy+.022,.0036,.0204)
schermo_(pwS,.165,.035);schermo_(pcn,-.312,.035);schermo_(pcn,.312,.035);schermo_(pwD,-.165,.035)
# striscia bassa: giri, timone, sbandamento, avviamento dei motori
for i,x in enumerate((-.575,-.475,-.375,-.275)):strum(n,pcn,x,-.212,.0400,None);SCH.append([pcn.p(x,-.212,.0043),pcn.X,pcn.Y,.0388,.0388,1])
for x,t in((-.525,'GIRI x 100'),(-.375,'TIMONE'),(-.275,'SBAND.')):eti(n,pcn,x,-.2645,.040,.0055,f't|{t}|b|#454d52','qual',.0006,1900)
pannellino(pcn,.300,-.212,.095,.044,'MOTORI',[('k',150,330,'AVVIO 1','ta|1|1|I|#1d6a3a'),('k',330,330,'AVVIO 2','ta|1|1|I|#1d6a3a'),('l',520,330,'CHIAVE'),('l',680,330,'POMPE'),('l',850,330,'SENTINA')])
for x,t in((.440,'1'),(.525,'2')):torn(n,[(.031,0),(.031,.004),(.026,.006)],'giallo',pcn.p(x,-.206,0),pcn.A,20,40,(0,0));torn(n,[(.012,.004),(.012,.016),(.021,.018),(.022,.026),(.015,.032),(0,.033)],'rosso',pcn.p(x,-.206,0),pcn.A,20);eti(n,pcn,x,-.2520,.034,.0065,f't|ARRESTO {t}|b|r','qual',.0006,1900)
eti(n,pcn,.590,-.212,.028,.036,'stemma','qua',.0006,1500)
# fra i due schermi: avvisatore e pulsanti
for i,(t,a) in enumerate((('UOMO A MARE|r',0),('INCENDIO|r',0),('SENTINA|a',0),('OLIO|a',0),('RADIO|v',1))):spia(n,pcn,0,.150-.052*i,.0160,.0170,'sp|'+t.replace('UOMO A MARE','UOMO/A MARE')+('|1' if a else ''),a)
# ala di sinistra: radio
def cornetta_(pi,x,y,cavo,l=.070,rot=0.):cornetta(n,pi,x,y,'nero',cavo,rot,l)
for y,a in((.135,'vhf|VHF 1|16'),(-.005,'vhf|VHF 2|67')):
    prisma(n,pwS,rett(.142,.064,.008,3),.016,'nero',-.300,y,0,.003);eti(n,pwS,-.300,y,.138,.060,a,'quas',.0163,1300);manopola(n,pwS,-.300+.104,y+.026,.0125,.016,'nero',.5,.016);manopola(n,pwS,-.300+.104,y-.014,.0095,.013,'nero',-.7,.016)
    for i in range(4):tasto(n,pwS,-.300-.108+.026*i+.075,y-.046,.0098,.0060,.004,'grigio',None,z=.016)
prisma(n,pwS,rett(.050,.026,.005,2),.010,'nero',-.392,-.105,0,.002);eti(n,pwS,-.392,-.105,.046,.022,'dsc','qual',.0103,1500);pannellino(pwS,-.250,-.105,.078,.026,'',[('l',170,360,'25 W'),('m',460,360,'SILENZ.',.3),('m',800,360,'VOLUME',.8)])
pannellino(pwS,-.175,-.212,.190,.040,'LUCI',[('l',70,340,'VIA'),('l',180,340,'TESTA'),('l',290,340,'BLU'),('l',400,340,'PONTE'),('l',510,340,'POPPA'),('l',620,340,'ROSSE',-1),('m',760,340,'QUADRI',.6),('m',910,340,'FARO',-.3)]);pannellino(pwS,.270,-.212,.165,.040,'TERGICRISTALLI',[('m',130,340,'SINISTRA',.6),('m',360,340,'CENTRO',.6),('m',590,340,'DESTRA',.6),('l',800,340,'LAVA',-1)])
# ala di destra: AIS, antincendio, fusibili
prisma(n,pwD,rett(.142,.070,.008,3),.014,'nero',.300,.130,0,.003);eti(n,pwD,.300,.130,.124,.060,'ais','quas',.0143,1500);manopola(n,pwD,.300+.128,.130,.0085,.012,'nero',.4,.014)
pannellino(pwD,.300,-.008,.142,.056,'ANTINCENDIO',[('g',140,330,'MACCHINA 1'),('g',360,330,'MACCHINA 2'),('l',590,330,'VENTOLE'),('l',800,330,'SERRANDE',-1),('b',140,760,''),('b',290,760,''),('b',440,760,''),('b',590,760,''),('b',740,760,''),('b',890,760,'')])
for i,(t,a) in enumerate((('CARICA 1|v',1),('CARICA 2|v',1),('ACQUA|a',0),('GASOLIO|a',0),('PORTA|a',0),('GAS|r',0))):spia(n,pwD,.300-.115+.046*i,-.105,.0195,.0110,'sp|'+t+('|1' if a else ''),a)
pannellino(pwD,.175,-.212,.190,.040,'POMPE E TIMONERIA',[('l',80,340,'SENT. 1'),('l',200,340,'SENT. 2'),('l',320,340,'MARE'),('g',460,340,'TRAVASO'),('l',600,340,'TIMONE 1'),('l',730,340,'TIMONE 2'),('m',890,340,'FLAPS',.0)]);pannellino(pwD,-.270,-.212,.165,.040,'AUTOPILOTA',[('k',150,340,'- 10','ta|1|1|-10|#23282b'),('k',320,340,'- 1','ta|1|1|-1|#23282b'),('m',500,340,'PRUA',.2),('k',680,340,'+ 1','ta|1|1|+1|#23282b'),('k',850,340,'+ 10','ta|1|1|+10|#23282b')])
# schienale verso il parabrezza, palpebra con la cucitura, piano morbido fino al vetro
def bordo_(t):  # t 0..1 lungo il bordo alto delle tre parti, da sinistra a destra: punto e asse verso chi guarda
    if t<.36:return pwS.p(-.470+.940*t/.36,YT,.002),pwS
    if t<.64:return pcn.p(-.640+1.280*(t-.36)/.28,YT,.002),pcn
    return pwD.p(-.470+.940*(t-.64)/.36,YT,.002),pwD
def vetro_(p):  # dal bordo verso fuori, fino alla parete
    d=np.array((p[0],0,p[2]-.35));d=d/np.linalg.norm(d);a,b=0.,3.
    for _ in range(40):
        c=(a+b)/2;q=p+d*c
        if abs(q[0])<laV(q[2],2.18)-.050 and q[2]<3.0:a=c
        else:b=c
    return p+d*a
r=[]
for t in np.r_[np.linspace(0,.352,9),np.linspace(.366,.634,11),np.linspace(.648,1,9)]:
    p,pi=bordo_(t);Zh=nor(pi.Z*(1,0,1));f_=vetro_(p);d=f_-p;L=[p+Zh*.004+(0,-.006,0),p+Zh*.052+(0,.012,0),p+Zh*.060+(0,.030,0),p+Zh*.045+(0,.043,0)]
    for k,y in((.10,.046),(.34,.050),(.70,.056),(.97,.062),(1.,.110)):L.append(p+d*k*(1,0,1)+(0,(2.108-p[1])+y-.046 if 0 else y+(0*k),0))
    r.append(L)
r=np.array(r);g_=maglia(r);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(n,g_ if c_[1]>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'crosta',ang=60);tubi(n,r[:,3]+(0,.0012,0),.0016,'cucito',4);tubi(n,r[:,4]*.55+r[:,3]*.45+(0,.0016,0),.0016,'cucito',4)
YD=2.110                                               # quota del piano morbido al centro
# sotto la consolle: fronti rientrati con sportelli, vano per le ginocchia di chi guida
def fronte(pi,x0,x1,ind,sp_=.0):
    Zh=nor(pi.Z*(1,0,1));A=[pi.p(x,YB+.004,-.028) for x in np.linspace(x0,x1,5)];r=np.array([[a,a-Zh*ind*.5+(0,-.05,0),np.array((a[0],PV+.10,a[2]))-Zh*ind,np.array((a[0],PV+.10,a[2]))-Zh*(ind+.05),np.array((a[0],PV,a[2]))-Zh*(ind+.05)] for a in A]);g_=maglia(r);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(n,g_ if c_@Zh>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'crusc',ang=30)
    m=(A[0]+A[-1])/2;a=m-Zh*ind*.5+(0,-.05,0);b=np.array((m[0],PV+.10,m[2]))-Zh*ind;Y=nor(a-b);return Piano((a+b)/2+Zh*.0005,pi.X,Y),np.linalg.norm(a-b)/2
qc,hc=fronte(pcn,-.33,.33,.30);qS,hS=fronte(pwS,-.470,.470,.08);qD,hD=fronte(pwD,-.470,.470,.08);qA,hA=fronte(pcn,-.640,-.33,.08);qB,hB=fronte(pcn,.33,.640,.08)
for x in(-.33,.33):piatto(n,[(1.80,PV),(1.80,1.60),(1.88,1.66),(2.22,1.66),(2.22,PV)],(x,0,0),(0,0,1),(0,1,0),.018,'crusc',.003)
def sportello(q,x,w,h,mat='grigio',grata=0,nome=None,yy=0.):
    prisma(n,q,rett(w,h,.015,3),.014,mat,x,yy,0,.004)
    if grata:griglia_v(n,q.sub(0,0,.014),x,yy,w*.70,h*.50,6,'grigio')
    torn(n,[(.017,0),(.017,.008),(.012,.012),(0,.012)],'acciaio',q.p(x+w-.045,yy+(h*.72 if grata else h*.55),.014),q.A,14);cerniera(n,q.sub(x-w+.012,yy+h*.6,.012),0,0,.030,'allu',PI/2);cerniera(n,q.sub(x-w+.012,yy-h*.6,.012),0,0,.030,'allu',PI/2)
    if nome:eti(n,q,x-.02,yy+h*.52,w*.46,.014,nome,'qua',.0146,1300)
sportello(qS,-.225,.205,hS*.86,'grigio',1);sportello(qS,.225,.205,hS*.86,'grigio',0,'t|RADIO E BATTERIE|b|n|b');sportello(qD,-.225,.205,hD*.86,'grigio',0,'t|QUADRO ELETTRICO|n|g|b');sportello(qD,.225,.205,hD*.86,'grigio',1);sportello(qA,.0,.130,hA*.86,'grigio',0,'t|ATTREZZI|b|n|b');sportello(qB,.0,.130,hB*.86,'grigio',1)
eti(n,qD,-.245,.09,.060,.020,'pericolo|ALTA TENSIONE','qua',.0146,1500);tubi(n,[(-.32,PV+.20,2.02),(.32,PV+.20,2.02)],.016,'acciaio',9);prisma(n,qc,rett(.26,.12,.02,3),.010,'nero',0,.10,0,.003);griglia_v(n,qc.sub(0,0,.0),0,-.20,.22,.06,5,'grigio')
# ---------- ruota, piantone, manette con la loro colonnina, leva del faro, microfono
VOL=[0,1.66,1.60];AV=((1,0,0),(0,math.cos(.75),math.sin(.75)),(0,-math.sin(.75),math.cos(.75)));m='vol'
anello(m,.19,.0155,'crosta',(0,0,0),((1,0,0),(0,1,0),(0,0,1)),56,12);anello(m,.1748,.0016,'cucito',(0,0,-.0015),((1,0,0),(0,1,0),(0,0,1)),56,4)
for k in range(12):a=k*PI/6;torn(m,[(.0172,-.010),(.0180,0),(.0172,.010)],'nero',(math.cos(a)*.19,math.sin(a)*.19,0),((math.cos(a),math.sin(a),0),(0,0,1),(math.sin(a),-math.cos(a),0)),12,60,(0,0))
for a in(PI/2,PI/2+2*PI/3,PI/2-2*PI/3):
    for t in(-.011,.011):x,y=math.cos(a),math.sin(a);tubi(m,[(x*.045-y*t,y*.045+x*t,.004),(x*.12-y*t*1.2,y*.12+x*t*1.2,.012),(x*.186-y*t*1.5,y*.186+x*t*1.5,.001)],.0055,'inox',7,8)
torn(m,[(.050,-.030),(.058,-.012),(.058,.004),(.048,.010)],'nero',(0,0,0),None,24,40,(1,0));q=Piano((0,0,-.0305),(-1,0,0),(0,1,0));torn(m,[(.050,0),(.050,.003),(.044,.005)],'inox',q.o,q.A,24,40,(0,0));eti(m,q,0,0,.044,.044,'stemma|#0b3c48','qua',.0035,2200,cerchio(.044,20))
a=np.array(VOL)+np.array(AV[2])*.02;b=np.array((0,1.735,1.880));tubi(n,[a,(a+b)/2+(0,-.012,0),b],[.030,.034,.044],'nero',14,8);torn(n,[(.060,-.02),(.066,0),(.058,.012),(.040,.016)],'nero',a,verso(AV[2]),18,40,(0,0));leva(n,Piano(a+np.array((-.03,.03,.04)),(0,0,-1),(0,1,0)),0,0,1,l=.03);tubi(n,[a+np.array((.02,.02,.05)),a+np.array((.09,.03,.045)),a+np.array((.135,.035,.04))],[.005,.005,.008],'nero',7,8)
# colonnina
piatto(n,[(1.98,PV),(1.98,1.70),(1.80,1.700),(1.70,1.690),(1.49,1.652),(1.455,1.615),(1.475,1.55),(1.60,1.20),(1.62,PV)],(-.425,0,0),(0,0,1),(0,1,0),.250,'crusc',.014);pma=Piano((-.425,1.6745,1.600),(-1,0,0),(0,.178,.984))
prisma(n,pma,rett(.085,.092,.012,3),.004,'nero',0,.012,0,.002)
for x in(-.035,.025):box(n,pma.p(x,.012,.0045),(.0075,.072,.0014),'gomma',.001,1,pma.A)
eti(n,pma,.066,.012,.016,.070,'t|AVANTI/-/FOLLE/-/INDIETRO|b|n','qual',.0043,2000);eti(n,pma,-.004,-.088,.060,.0075,'t|SINISTRA      DRITTA|b|n','qual',.0043,1700) if 0 else None
pannellino(pma,0,-.108,.105,.024,'',[('l',120,330,'PRUA S',-1),('l',300,330,'PRUA D'),('b',480,330,'SINCRO'),('m',680,330,'FARO',.2),('b',870,330,'TROMBA')])
q=pma.sub(.0,.150,.0);torn(n,[(.024,0),(.026,.005),(.018,.014),(.009,.020),(.0075,.050)],'gomma',q.p(-.055,0,0),q.A,16);torn(n,[(.0075,.050),(.013,.056),(.014,.068),(.009,.077),(0,.078)],'nero',q.p(-.055,0,0),q.A,14);eti(n,q,-.055,.034,.030,.006,'t|FARO|b|#454d52','qual',.0006,2000)
cornetta(n,Piano((-.5535,1.44,1.70),(0,0,1),(0,1,0)),0,.0,'nero',(-.555,1.20,1.78),0.,.060)
for i,m in enumerate(('maS','maD')):
    x0=-.006 if i==0 else .006;tubi(m,[(0,-.012,0),(0,.05,.0),(0,.115,0)],[.0075,.0070,.0085],'inox',9,8);torn(m,[(.0145,-.030),(.0170,-.022),(.0170,.022),(.0145,.030),(0,.031)],'rosso' if i==0 else 'nero',(0,.135,0),VX,16);torn(m,[(.0062,0),(.0062,.003),(0,.0036)],'giallo',(.031 if i==0 else -.031,.135,0),VX if i==0 else ((0,1,0),(0,0,-1),(-1,0,0)),8);torn(m,[(.017,-.006),(.014,.004),(.010,.012)],'gomma',(0,0,0),SU_,12,60,(0,0))
# ---------- sul piano davanti ai vetri: bussola, ripetitore, binocolo, radio portatile, matita e taccuino, tazza
q=Piano((0,YD+.050,2.150),(-1,0,0),(0,math.cos(.72),math.sin(.72)));prisma(n,q,rett(.255,.044,.010,3),.040,'nero',0,0,-.040,.004);cornicetta(n,q,0,0,.235,.0290,.247,.040,.006,'nero',0,.006,.003,.004);SCH.append([q.p(0,0,.0030),q.X,q.Y,.235,.029]);LAMPB.append((q.p(0,0,.03),q.Z,.05,.12))
o=np.array((0,YD+.052,2.345));torn(n,[(.085,0),(.088,.006),(.078,.020),(.074,.052),(.078,.058)],'nero',o,SU_,26);q=Piano(o+np.array((0,.066,0)),(-1,0,0),(0,math.sin(.70),math.cos(.70)));torn(n,[(.080,-.022),(.080,.008),(.072,.014),(.068,.010)],'ottone',q.o,q.A,28,40,(0,0));SCH.append([q.p(0,0,.004),q.X,q.Y,.068,.068,1])
for s in(1,-1):tubi(n,[o+np.array((s*.078,.012,0)),o+np.array((s*.094,.045,0)),o+np.array((s*.084,.066,0))],.0060,'ottone',7,10)
o=np.array((.46,YD+.090,2.300))   # binocolo coricato
for t in(-.036,.036):A_=verso((.25,.0,1));torn(n,[(.021,-.080),(.024,-.076),(.024,-.052),(.020,-.040),(.029,.010),(.031,.070),(.028,.074)],'nero',o+np.array((t,0,-t*.25)),A_,16);torn(n,[(.027,.070),(0,.068)],'lente',o+np.array((t,0,-t*.25)),A_,16,40,(0,1))
box(n,o+np.array((0,.012,.0)),(.020,.010,.030),'nero',.005);tubi(n,[o+np.array((-.05,0,-.05)),o+np.array((-.13,-.024,-.02)),o+np.array((-.10,-.027,.07)),o+np.array((.02,-.027,.10)),o+np.array((.10,-.024,.04)),o+np.array((.055,0,-.05))],.0040,'cinghia',5,24)
o=np.array((-.50,YD+.052,2.300));box(n,o+np.array((0,.012,0)),(.034,.014,.030),'nero',.006);box(n,o+np.array((0,.085,.004)),(.026,.064,.017),'giallo',.007,3);tubi(n,[o+np.array((.016,.148,.004)),o+np.array((.016,.215,.004))],[.006,.0045],'nero',7);torn(n,[(.007,0),(.007,.014),(0,.016)],'nero',o+np.array((-.012,.148,.004)),SU_,10);q=Piano(o+np.array((0,.085,-.0135)),(-1,0,0),(0,1,0));eti(n,q,0,.030,.018,.014,'t|16|#9cf7c0|#10231d','quas',.0006,2600);eti(n,q,0,-.016,.018,.022,'griglia','qua',.0006,2200)
q=Piano((-.86,YD+.044,2.115),(-.96,0,-.28),(-.28,0,.96));prisma(n,q,rett(.075,.105,.004,2),.010,'blus',0,0,0,.002);prisma(n,q,rett(.071,.101,.003,2),.006,'carta',.002,0,.009,.001);eti(n,q,.002,0,.069,.098,'quaderno','qua',.0153,1300);tubi(n,[q.p(-.02,.09,.021),q.p(.06,-.07,.021)],.0036,'giallo',6)
prisma(n,Piano((.90,YD+.046,2.10),(-1,0,0),(0,0,1)),cerchio(.052,20),.030,'nero',0,0,0,.004);tazza(n,(.90,YD+.052,2.10),.038,.092,'arancio')
# ---------- quadretto alto sopra il parabrezza: vento, orologio, altoparlanti, interruttori
pov=Piano((0,2.988,1.545),(-1,0,0),(0,.66,-.75));prisma(n,pov,rett(.72,.088,.02,3),.060,'crusc',0,0,-.060,.005)
strum(n,pov,-.10,.0,.060,None);SCH.append([pov.p(-.10,0,.0043),pov.X,pov.Y,.0582,.0582,1]);strum(n,pov,.10,.0,.060,None);SCH.append([pov.p(.10,0,.0043),pov.X,pov.Y,.0582,.0582,1])
for x in(-.62,.62):eti(n,pov,x,0,.070,.070,'griglia','qua',.0006,1300,cerchio(.070,20));torn(n,[(.078,0),(.078,.004),(.070,.006)],'nero',pov.p(x,0,0),pov.A,22,40,(0,0))
pannellino(pov,-.365,0,.150,.060,'CIELO',[('l',120,330,'LAMPADE'),('l',300,330,'ROSSE',-1),('l',480,330,'CARTE'),('m',680,330,'VENTOLA',.4),('m',880,330,'CALDO',.8),('g',180,760,'SIRENA'),('g',420,760,'RAZZI'),('l',640,760,'TELECAM.'),('l',840,760,'RADAR')]);prisma(n,pov,rett(.150,.060,.006,2),.016,'nero',.365,0,0,.003);eti(n,pov,.365,0,.146,.056,'radio|VHF 3|CH 09|CH 72|c','quas',.0163,1300);manopola(n,pov,.365-.120,0,.013,.015,'nero',.3,.016);manopola(n,pov,.365+.120,0,.013,.015,'nero',-.8,.016)
for x in(-.93,0,.93):   # tendine parasole arrotolate
    if x:q=telF(x,2.955,.075);torn(n,[(.017,-.34),(.017,.34)],'grigio',q.o,(q.Y,q.Z,q.X),12);tubi(n,[q.p(-.30,-.017,.004),q.p(-.30,-.060,.006)],.0016,'cima',4);torn(n,[(0,-.012),(.008,-.008),(.008,.008),(0,.012)],'ottone',q.p(-.30,-.070,.006),q.A,8)
# ---------- sedili ammortizzati
def sedile(x,z,capo=0):
    b=PV+.50;q=Piano((x,PV,z),(-1,0,0),(0,0,1));prisma(n,q,rett(.20,.24,.04,4),.014,'allu',0,0,0,.005);[bullone(n,q.p(a,c_,.014),q.A,.010,.008) for a in(-.16,.16) for c_ in(-.20,.20)]
    torn(n,[(.085,.012),(.075,.03),(.058,.05),(.058,.17)],'allu',(x,PV,z),SU_,20);torn(n,[(.036,.15),(.036,.45)],'inox',(x,PV,z),SU_,16)
    for k in range(6):anello(n,.062+.010*(k%2),.0085,'nero',(x,PV+.225+.022*k,z),SU_,22,6)
    for t in(-.085,.085):    # molle a balestra e ammortizzatori ai lati
        C_=[(x+t+math.cos(a)*.020,PV+.10+.30*i/40,z+.07+math.sin(a)*.020) for i,a in enumerate(np.linspace(0,10*PI,41))];tubi(n,C_,.0036,'rosso',5);tubi(n,[(x+t,PV+.05,z+.07),(x+t,PV+.24,z+.07)],.0115,'nero',8);tubi(n,[(x+t,PV+.24,z+.07),(x+t,PV+.45,z+.07)],.0065,'inox',7)
    box(n,(x,b-.045,z),(.205,.022,.215),'grigio',.012);torn(n,[(.10,0),(.10,.02),(.07,.026)],'nero',(x,b-.088,z),SU_,20)
    g=lambda a,b_:solchi((-.60,.60),(-.36,.30),.010,.045,.012)(a,b_)+.026*sst(.60,.95,np.abs(a))*(1-sst(.7,1.,np.abs(b_)));cuscino_(n,(x,b+.005,z+.010),(.240,.235,.050),'cuscino',AX,g,.34,.27,44,14)
    A=rx(-.16);g=lambda a,b_:solchi((-.60,.60),(-.50,-.05,.40),.011,.040,.012)(a,b_)+.040*sst(.60,.95,np.abs(a))*(1-sst(.72,1.,np.abs(b_)));cuscino_(n,(x,b+.425,z-.265),(.235,.365,.056),'cuscino',A,g,.34,.24,44,18);pd=Piano((x,b+.42,z-.322),(1,0,0),A[1]);prisma(n,pd,rett(.225,.365,.08,4),.018,'grigio',0,0,-.004,.006);cuscino_(n,(x,b+.855,z-.340),(.135,.092,.048),'cuscino',A,solchi((0,),(),.006,.05,.012),.36,.32,30,12)
    for t in(-.235,.235):tubi(n,[(x+t,b+.10,z-.215),(x+t*1.0,b+.42,z-.262),(x+t*.93,b+.74,z-.318)],.0068,'arancio',6,12)
    tubi(n,[(x+t,b+.055,z+.215) for t in np.linspace(-.20,.20,9)],.0062,'arancio',6)
    for t in(-1,1):
        tubi(n,[(x+t*.262,b+.03,z-.20),(x+t*.292,b+.12,z-.205),(x+t*.292,b+.185,z-.15)],.013,'allu',8,12);cuscino_(n,(x+t*.292,b+.212,z-.02),(.036,.180,.022),'gomma',AX,None,.4,.25,22,8)
        cinghia(n,[(x+t*.085,b+.775,z-.292),(x+t*.095,b+.60,z-.205),(x+t*.092,b+.35,z-.150),(x+t*.060,b+.15,z-.085),(x+t*.022,b+.088,z-.01)],(0,.3,1.),.050,.0032,'cinghia',18);cinghia(n,[(x+t*.235,b+.03,z-.13),(x+t*.18,b+.078,z-.06),(x+t*.034,b+.080,z-.002)],[(t*.6,.8,.1),(t*.2,1,.2),(0,1,.3)],.050,.0032,'cinghia',10);fibbia(n,Piano((x+t*.094,b+.46,z-.166),(1,0,0),(0,.96,-.26)),0,0,.030,.019)
    torn(n,[(.034,-.004),(.036,.006),(.024,.013),(0,.014)],'acciaio',(x,b+.085,z+.002),verso((0,.92,.35)),16);torn(n,[(.022,.012),(.020,.017),(0,.018)],'rosso',(x,b+.085,z+.002),verso((0,.92,.35)),14,40,(0,1))
    # tasca dietro lo schienale con una carta, etichetta
    cuscino_(n,pd.p(0,-.12,.030),(.165,.120,.018),'cuscino',pd.A,None,.3,.18,24,8);tubi(n,[pd.p(-.16,-.005,.040),pd.p(0,-.012,.046),pd.p(.16,-.005,.040)],.0045,'cinghia',6);prisma(n,pd,[(-.10,-.05),(.07,-.06),(.08,.11),(-.09,.12)],.008,'carta',0,0,.018,.001);eti(n,pd,0,.250,.085,.022,'t|ALLACCIARE SEMPRE|n|g','qua',.0146,1300)
    if capo:  # comandi sul bracciolo destro
        q=Piano((x-.292,b+.236,z+.10),(-1,0,0),(0,0,1));prisma(n,q,rett(.040,.070,.012,3),.014,'nero',0,0,0,.003);torn(n,[(.013,.014),(.009,.022),(.0065,.026),(.0065,.052),(.012,.057),(.012,.070),(0,.072)],'gomma',q.p(0,.020,0),q.A,12);[tasto(n,q,-.018+.018*i,-.034,.0070,.0070,.004,'rosso' if i==0 else 'grigio',None,z=.014) for i in range(3)]
    LAMPA.append(((x,3.0,z+.3),(0,-1,0),.05,.06))
SED=[(0,.88),(1.0,.78),(-1.0,.78),(1.0,-1.0),(-1.0,-1.0)]
for i,(x,z) in enumerate(SED):sedile(x,z,i==0)
# ---------- fianchi: maniglie, tasche, scatola dei razzi, defibrillatore, barella piegata, estintori
for s in(1,-1):
    for z in(-.02,.92):q=telV(z,2.135,s,.066);tubi(n,[q.p(-.30,0,0),q.p(-.29,0,.045),q.p(.29,0,.045),q.p(.30,0,0)],.0125,'giallo',9,26)
    q=telV(-1.02,1.40,s,.070);cuscino_(n,q.p(0,-.04,.020),(.250,.130,.024),'cuscino',q.A,None,.3,.18,28,8);tubi(n,[q.p(-.245,.085,.034),q.p(0,.076,.046),q.p(.245,.085,.034)],.006,'cinghia',6);prisma(n,q,[(-.19,-.06),(-.02,-.07),(-.01,.17),(-.18,.175)],.012,'carta',0,0,.006,.001);eti(n,q,-.10,.128,.078,.040,'testo|MANUALE' if s>0 else 'check|PARTENZA','qua',.0186,1200);torcia(n,q.p(.09,-.02,.036),q.Y,.19,.016,'giallo')
q=telV(-.02,1.46,1,.072);prisma(n,q,rett(.21,.150,.02,3),.085,'arancio',0,-.02,0,.010);eti(n,q,0,.040,.150,.034,'t|RAZZI E FUMOGENI|b|r','qua',.0855,1000);eti(n,q,0,-.075,.150,.050,'strisce|#e8b90c|#15181b|10','qua',.0855,600);[chiusura(n,q.sub(x,.135-.02,.070,pic=0),0,0,PI/2) for x in(-.13,.13)]
q=telV(-.02,1.46,-1,.072);prisma(n,q,rett(.170,.150,.03,4),.090,'verdes',0,0,0,.012);eti(n,q,0,.012,.130,.095,'croce|DEFIBRILLATORE','qua',.0905,1100);tubi(n,[q.p(-.07,.150,.05),q.p(-.05,.185,.05),q.p(.05,.185,.05),q.p(.07,.150,.05)],.008,'nero',7,12)
q=telV(.92,1.42,-1,.070);prisma(n,q,rett(.28,.200,.02,3),.010,'chiaro',0,0,0,.003);eti(n,q,0,0,.265,.185,'piano|PIANO DI SICUREZZA','qua',.0103,900);q=telV(.92,1.42,1,.070);prisma(n,q,rett(.26,.200,.02,3),.010,'chiaro',0,0,0,.003);eti(n,q,-.135,0,.115,.180,'rubrica','qua',.0103,1000);eti(n,q,.115,0,.115,.180,'testo|UOMO A MARE|#f1efe4|#c81a0e|10','qua',.0103,1000)
estintore(n,(1.50,PV+.02,1.30),.38,.060,'rosso',(0,1,0),(-1,0,-.2));estintore(n,(-1.50,PV+.02,1.30),.38,.060,'rosso',(0,1,0),(1,0,-.2))
# ---------- in fondo a sinistra: tavolo da carteggio, libri, barometro, orologio, bacheca
box(n,(1.115,1.400,-2.36),(.480,.360,.375),'crusc',.010,2);tp=Piano((1.095,1.762,-2.36),(0,0,1),(1,0,0));prisma(n,tp,rett(.400,.500,.02,3),.030,'legno',0,0,0,.006)
for a,b,l,v in((-.392,0,.500,1),(.392,0,.500,1),(0,-.492,.400,0)):prisma(n,tp,rett(.008,l,.004,2) if v else rett(l,.008,.004,2),.022,'legno',a,b,.028,.004)
eti(n,tp,-.02,.02,.330,.430,'nautica|1','qua',.0306,1300);eti(n,tp.sub(.24,-.18,.0,rot=-.22),0,0,.110,.150,'quaderno','qua',.0318,1200)
q=tp.sub(-.08,.12,.032,rot=.5)
for y in(-.022,.022):prisma(n,q,rett(.150,.016,.003,2),.003,'trasp',0,y,0,.001)
for x in(-.09,.09):tubi(n,[q.p(x-.012,-.022,.005),q.p(x+.012,.022,.005)],.0040,'ottone',6)
for a in(-.13,.13):o=tp.p(-.12,-.12,.036);tubi(n,[o,o+tp.X*math.sin(a+.6)*.15+tp.Y*math.cos(a+.6)*.15],[.0042,.0016],'acciaio',6)
torn(n,[(.009,0),(.009,.008),(0,.010)],'ottone',tp.p(-.12,-.12,.032),tp.A,10);tubi(n,[tp.p(.05,-.22,.036),tp.p(.17,-.30,.036)],.0036,'giallo',6);tubi(n,[tp.p(.02,-.27,.036),tp.p(.10,-.36,.036)],.0036,'rosso',6);thermos(n,tp.p(.33,.40,.030),.043,.27);tazza(n,tp.p(.31,.27,.030),.036,.085,'bianco')
qf=Piano((.634,1.400,-2.36),(0,0,1),(0,1,0))   # cassetti verso il centro
for j,y in enumerate((.270,.150)):prisma(n,qf,rett(.350,.052,.008,2),.014,'legno',0,y,0,.004);[tubi(n,[qf.p(x-.045,y,.014),qf.p(x-.040,y,.034),qf.p(x+.040,y,.034),qf.p(x+.045,y,.014)],.0052,'ottone',7,12) for x in(-.17,.17)];eti(n,qf,0,y,.050,.015,'t|CARTE '+('NORD' if j==0 else 'SUD')+'|n|#e9e4d2|b','qua',.0144,1500)
for x in(-.180,.180):sportello(qf,x,.165,.190,'legno',0,None,-.135)
# lampada a collo d'oca sopra la carta
q=telV(-2.10,2.02,1,.052);torn(n,[(.030,0),(.030,.010),(.012,.014)],'nero',q.o,q.A,14);L=[q.p(0,0,.01),q.p(0,.05,.09),q.p(-.03,.10,.24),q.p(-.05,.03,.36)];tubi(n,L,.0065,'nero',7,24);d=nor(np.array((-.15,-1,-.15)));torn(n,[(.012,-.03),(.016,-.02),(.042,.035),(.044,.042),(.040,.040)],'verdes',L[-1],verso(d),18,40,(1,0));torn(n,[(.024,.022),(0,.020)],'led',L[-1],verso(d),14,40,(0,1));LAMPA.append((L[-1]+d*.06,d,.03,.14))
# mensola coi libri
q=telV(-2.36,2.06,1,.050);prisma(n,Piano(q.p(0,.0,.085),q.X,-q.Z),rett(.37,.085,.006,2),.014,'legno',0,0,0,.004);x=-.335
for i,(w,h,m,t) in enumerate(((.020,.115,'blus','PORTOLANO'),(.028,.125,'rosso','FARI E SEGNALI'),(.018,.110,'verdes','MAREE'),(.024,.120,'legno','CODICE'),(.030,.128,'oliva','PRIMO SOCCORSO'),(.016,.108,'blus','VENTI'),(.026,.118,'nero','GIORNALE'),(.022,.112,'rosso','MOTORI'),(.030,.126,'petrolio','CARTE'),(.020,.116,'legno','NODI'),(.024,.122,'verdes','RADIO'))):
    box(n,q.p(x+w,.014+h,.085),(w*.94,h,.062),m,.003,1,q.A);qq=Piano(q.p(x+w,.014+h,.1475),q.Y*1.,-q.X);eti(n,qq,0,0,h*.72,w*.62,f't|{t}|#f0e6c4|'+dict(blus='#23507e',rosso='#a81a10',verdes='#1f7d43',legno='#6a3f1f',oliva='#565c44',nero='#1a1d20',petrolio='#0b3c48')[m],'qua',.0,1100);x+=2*w+.0025
tubi(n,[q.p(-.35,.085,.158),q.p(.35,.085,.158)],.006,'ottone',7);[tubi(n,[q.p(x,.085,.158),q.p(x,.02,.158)],.005,'ottone',6) for x in(-.35,.35)]
for z,t in((-1.86,'baro'),(-1.86,None)):
    y=2.47 if t else 2.70;q=telV(z,y,1,.052);torn(n,[(.084,0),(.088,.006),(.088,.030),(.078,.040),(.074,.034)],'ottone',q.o,q.A,30,40,(0,0))
    if t:eti(n,q,0,0,.074,.074,t,'qua',.0300,1300,cerchio(.074,26))
    else:SCH.append([q.p(0,0,.030),q.X,q.Y,.074,.074,1])
q=telV(-2.36,2.66,1,.056);prisma(n,q,rett(.36,.200,.008,2),.012,'legno',0,.0,0,.004);prisma(n,q,rett(.340,.180,.004,2),.0135,'crosta',0,0,0,.001)   # bacheca
for x,y,hx,hy,t,ro in((-.235,.02,.085,.120,'turni',.03),(-.055,.03,.080,.105,'maree',-.04),(.105,.055,.070,.095,'nodi',.02),(.255,.045,.070,.100,'meteo',-.03),(.030,-.120,.062,.046,'foto|1',.05),(.190,-.115,.062,.046,'foto|2',-.06)):eti(n,q.sub(x,y,.0140,rot=ro),0,0,hx,hy,t,'qua',.0,1500);torn(n,[(.0045,0),(.0045,.003),(0,.005)],('rosso','giallo','verdes')[int(abs(x)*100)%3],q.p(x,y+hy*.88,.0145),q.A,8)
# parete di poppa: avvisi fra la porta e la finestra, codice delle bandiere, targa con il nome
q=telA(.17,2.50,.072);eti(n,q,0,0,.170,.250,'bandiere','qua',.0,1100);viti4(n,q,0,0,.160,.240,.004,.0004);q=telA(.17,1.96,.072);eti(n,q,0,.0,.200,.080,'nome|PROCELLA|SOCCORSO DEL CORVO','qua',.004,1300);prisma(n,q,rett(.206,.086,.008,2),.0036,'ottone',0,0,0,.001)
# ---------- porta stagna di poppa, da dentro: telaio, volantino coi chiavistelli, gradino, segnale d'uscita
q=telA(-.55,2.10,.052);foro(n,q,rett(.400,.855,.14,5),rett(.345,.800,.11,5),[(0,0),(0,.020),(.15,.026),(.85,.026),(1,.020),(1,.004)],'chiaro',0,0);C_=rett(.340,.795,.105,5)
q2=q.sub(0,0,.010);torn(n,[(.100,-.004),(.100,.012),(.085,.016),(0,.016)],'grigio',q2.p(0,-.14,0),q.A,24);anello(n,.120,.0115,'rosso',q2.p(0,-.14,.075),q.A,30,8);tubi(n,[q2.p(0,-.14,.010),q2.p(0,-.14,.078)],.016,'acciaio',10)
for k in range(4):a=k*PI/2+PI/4;tubi(n,[q2.p(math.cos(a)*.015,-.14+math.sin(a)*.015,.075),q2.p(math.cos(a)*.118,-.14+math.sin(a)*.118,.075)],.0072,'rosso',7)
for x0,y0,x1,y1 in((0,-.14,-.33,.38),(0,-.14,.33,.38),(0,-.14,-.33,-.56),(0,-.14,.33,-.56)):tubi(n,[q2.p(x0+(x1-x0)*.28,y0+(y1-y0)*.17,.010),q2.p(x1*.93,y1,.010)],.0085,'acciaio',7);box(n,q2.p(x1*1.03,y1,.018),(.030,.022,.014),'acciaio',.005,1,q.A)
eti(n,q2,0,-.420,.150,.034,'t|CHIUDERE SEMPRE/IN NAVIGAZIONE|n|g|b','qua',.0010,1100);q=telA(-.55,2.995,.052);prisma(n,q,rett(.150,.040,.006,2),.010,'nero',0,0,0,.002);eti(n,q,0,0,.145,.036,'uscita|USCITA','quas',.0103,1200)
box(n,(-.55,PV+.070,-2.80),(.36,.070,.16),'allu',.010,2);box(n,(-.55,PV+.1425,-2.80),(.33,.004,.135),'antis',.002,1);[box(n,(-.55,PV+.1445,-2.655),(.33,.0030,.010),'giallo',.001,1)]
# ---------- in fondo a destra: armadietto basso, attaccapanni con cerate e giubbotti appesi, cassetta medica, caschi, coperte
q=Piano((-1.12,1.27,-2.16),(0,0,-1),(0,1,0));box(n,(-1.365,1.270,-2.16),(.235,.250,.640),'crusc',.010,2)
for x in(-.42,0,.42):sportello(q,x,.195,.215,'grigio',0,{-.42:'t|IMBRACATURE|b|n|b',0:'t|COPERTE|b|n|b',.42:'t|TUTE STAGNE|b|n|b'}[x])
cuscino_(n,(-1.355,1.548,-2.16),(.225,.620,.036),'telo',AX,solchi((-.86,.86),(-.33,.33),.008,.03,.0),.34,.16,36,10)
q=telV(-2.16,2.72,-1,.052);prisma(n,q,rett(.56,.034,.008,2),.018,'legno',0,0,0,.005)
for x in(-.45,-.23,0,.23,.45):tubi(n,[q.p(x,-.004,.016),q.p(x,-.018,.060),q.p(x,.004,.078),q.p(x,.024,.076)],[.0062,.0060,.0060,.0075],'ottone',7,12)
GA=lambda x:tuple(q.p(x,-.006,.074));ga=[GA(x) for x in(-.45,-.23,0,.23,.45)]
q=telA(-1.10,2.42,.100);prisma(n,q,rett(.150,.180,.02,3),.060,'chiaro',0,0,-.045,.004);prisma(n,q,rett(.185,.215,.02,3),.115,'bianco',0,0,0,.008);prisma(n,q,rett(.175,.205,.016,3),.008,'bianco',0,0,.112,.003);eti(n,q,0,.0,.130,.150,'croce|PRIMO SOCCORSO','qua',.1206,1000);torn(n,[(.012,0),(.012,.010),(0,.011)],'acciaio',q.p(.150,-.02,.118),q.A,12);prisma(n,Piano(q.p(0,.222,.06),q.X,q.Z*-1.),rett(.16,.05,.01,2),.001,'bianco',0,0,0,.0004) if 0 else None
for k in range(3):cuscino_(n,q.p(0,.245+.050*k,.062),(.150,.056,.027),('blus','oliva','telo')[k],(q.X,q.Z*-1.,q.Y),solchi((-.35,.35),(),.004,.05,.0),.4,.24,24,8)
q=telA(-1.10,1.92,.085);prisma(n,q,rett(.166,.126,.01,2),.012,'chiaro',0,.03,-.0125,.003);eti(n,q,0,.03,.160,.120,'testo|CAPOVOLGIMENTO|#f6d9d3|#c81a0e|7','qua',.0010,1000);estintore(n,(-1.02,PV+.02,-2.86),.36,.056,'rosso',(0,1,0),(.3,0,1))
# ---------- oggetti appesi: due cerate, due giubbotti, cuffie (origine al gancio)
def appeso(nome,p,l):APP.append([nome,[round(float(v),4) for v in p],l])
def cerata(m,mat,cap=1):
    """giacca impermeabile appesa: pieghe verticali, maniche, cappuccio, fasce riflettenti. Asse x lungo la parete e' z del mezzo"""
    S=[]
    for y,w,d,f in((-.030,.050,.030,0),(-.070,.110,.055,.0),(-.115,.205,.070,.05),(-.22,.215,.085,.10),(-.42,.220,.090,.16),(-.62,.235,.095,.22),(-.80,.250,.100,.26),(-.86,.252,.100,.28)):
        a=np.linspace(0,2*PI,37)[:-1];k=1+f*(.5*np.sin(a*7+y*3)+.35*np.sin(a*11+1.3));S.append(np.c_[np.cos(a)*d*k*.9+.02,np.full(36,y),np.sin(a)*w*(1+f*.12*np.sin(a*9+y*5))])
    ar_(m,loft(np.array(S),None,(1,1)),mat,ang=70)
    for s in(1,-1):tubi(m,[(.015,-.115,s*.165),(.03,-.20,s*.245),(.045,-.42,s*.275),(.05,-.66,s*.268),(.055,-.76,s*.262)],[.052,.062,.056,.050,.054],mat,12,18);torn(m,[(.057,-.018),(.057,.018)],'strisce',(.050,-.60,s*.269),SU_,16,60,(0,0))
    if cap:cuscino_(m,(.060,-.095,0),(.050,.090,.120),mat,None,None,.7,.7,20,10)
    for y in(-.40,-.62):
        a=np.linspace(-1.25,1.25,16);P=np.c_[np.cos(a)*(.100)+.020,np.full(16,y),np.sin(a)*.228];ar_(m,nastro(P,np.c_[np.cos(a),a*0,np.sin(a)],.044,.003),'strisce',ang=60)
    tubi(m,[(.107,-.13,0),(.122,-.40,0),(.127,-.84,0)],.0045,'nero',5,10)
def giubbotto(m,mat='arancio'):
    for s in(1,-1):cuscino_(m,(.045,-.30,s*.088),(.075,.225,.052),mat,((0,0,1),(0,1,0),(-1,0,0)) if 0 else ((0,0,1.),(0,1.,0),(1.,0,0)),solchi((),(-.3,.3),.008,.05,.01),.45,.35,26,12);cinghia(m,[(.100,-.24,s*.160),(.106,-.24,s*.09),(.104,-.24,s*.012)],(1,0,0),.030,.0025,'cinghia',8);cinghia(m,[(.100,-.40,s*.160),(.106,-.40,s*.09),(.104,-.40,s*.012)],(1,0,0),.030,.0025,'cinghia',8);box(m,(.103,-.155,s*.088),(.003,.022,.045),'strisce',.002,1)
    cuscino_(m,(.025,-.075,0),(.135,.052,.045),mat,((0,0,1.),(0,1.,0),(1.,0,0)),None,.6,.6,24,10);fibbia(m,Piano((.107,-.24,0),(0,0,-1),(0,1,0)),0,0,.026,.018);fibbia(m,Piano((.107,-.40,0),(0,0,-1),(0,1,0)),0,0,.026,.018);tubi(m,[(0,0,0),(.012,-.03,.0),(.02,-.05,0)],.005,'cinghia',5)
for i,(nm,f,a) in enumerate((('ap1',cerata,'giallo'),('ap2',giubbotto,'arancio'),('ap3',cerata,'arancio'),('ap4',giubbotto,'arancio'))):appeso(nm,ga[(0,1,3,4)[i]],(.55,.32,.55,.32)[i]);f(nm,a)
m='ap5';q=telF(1.30,2.955,.075) if 0 else telV(1.42,2.96,1,.070);torn(n,[(.012,0),(.012,.02),(.018,.028),(.010,.034),(0,.034)],'nero',q.o,q.A,10);appeso(m,q.p(0,-.012,.024),.20);C=curva([(-.012,-.165,-.078),(0,-.070,-.070),(0,-.012,0),(0,-.070,.070),(-.012,-.165,.078)],20);ar_(m,nastro(C,np.array([(0,c[1]+.10,c[2]) for c in C]),.026,.006),'nero',ang=60)
for s in(1,-1):torn(m,[(.030,-.014),(.040,-.006),(.040,.010),(.034,.018),(0,.020)],'giallo',(-.012,-.180,s*.086),verso((0,0,s)),16);torn(m,[(.036,0),(.040,.010),(.030,.018),(0,.012)],'nero',(-.012,-.180,s*.080),verso((0,0,-s)),16)
tubi(m,[(-.012,-.205,.086),(-.05,-.238,.066),(-.085,-.240,.030)],.0025,'nero',5,10);cuscino_(m,(-.088,-.240,.020),(.009,.009,.014),'nero',None,None,.8,.8,10,6);spirale(m,[(-.012,-.215,-.090),(-.02,-.34,-.09),(-.01,-.43,-.02),(.0,-.30,.03),(.01,-.03,.02)],.006,.0019,26,'gomma')
