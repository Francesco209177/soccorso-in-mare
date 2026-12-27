"""Attrezzatura di coperta, pontile, albero e scritte della «Procella»: si esegue dentro motovedetta3d.py dopo le forme grandi.
Pezzi: det tutto quello che si vede da vicino, dec le scritte, ane le coppette dell'anemometro (girano). Restano liberi: varco di recupero z -2.75..-.85 sui due lati,
i passaggi dei marinai (-.55,-3.45) (+-1.25,-3.95) (+-2.05,-3.55) e quello con la barella fino alla panca."""
DT='det'
def larg(z,y):  # fiancata dello scafo, a mezza larghezza
    t=np.clip((np.asarray(z,float)/KZ+HL)/(zBow(Yk(y))+HL),0,1);return halfW(t,Yk(y))*KX
coY=lambda z,x=0.:ybordo(z)+.045*(1-(x/max(wb(z),.1))**2)                    # quota della coperta
def dck(x,z,rot=0.):return Piano((x,coY(z,x),z),(-math.cos(rot),0,math.sin(rot)),(math.sin(rot),0,math.cos(rot)))      # piano di coperta: Y verso prua
def skh(zc,dy,s,off=.004):  # scritta che segue l'insellatura
    def f(a,b):q=fuo(zc-s*a,ybordo(zc-s*a)-dy+b,s,off,larg);return q.o,q.Z
    return f
cab=lambda z,y,s,off=0.:fuo(z,y,s,off,laV)                                    # fianco della tuga, da fuori
def tet(x,z):  # tetto della tuga
    a=abs(x);return float(np.interp(a,[0,.4,1.1,1.5,1.60,1.62],[3.253,3.250,3.236,3.202,3.17,3.12]))
rof=lambda x,z,rot=0.:Piano((x,tet(x,z),z),(-math.cos(rot),0,math.sin(rot)),(math.sin(rot),0,math.cos(rot)))
# ---------- scritte
for s in(1,-1):
    stampa(skh(-5.45,.355,s),1.75,.165,'gr|SOCCORSO|#f3f2ec',30,4,330);stampa(skh(5.30,.350,s),.80,.125,'gr|PROCELLA|#f3f2ec',16,4,420);stampa(skh(6.02,.93,s),.40,.145,'gr|S-17|#f3f2ec',10,4,420)
    for zc in(-7.92,6.72):stampa((lambda zc,s:lambda a,b:(lambda q:(q.o,q.Z))(fuo(zc-s*a+(b*.28 if zc>0 else 0),.30+b,s,.004,larg)))(zc,s),.055,.60,'scala|6|24|#f2f1ea',2,10,420)
    stampa(lambda a,b:(lambda q:(q.o,q.Z))(cab(-2.22-s*a,2.46+b,s,.005)),.40,.40,'stE',10,10,560);stampa(lambda a,b:(lambda q:(q.o,q.Z))(cab(.12-s*a,2.075+b,s,.004)),.60,.040,'st|SOCCORSO DEL CORVO|#0b3c48',8,2,620)
    stampa(skh(-1.80,.085+.27,s),.42,.035,'st|VARCO DI RECUPERO|#f3f2ec',6,1,520);stampa(lambda a,b,s=s:((s*1.70-a,.62+b,ZP-.004),(0,0,-1)),.30,.42,'fuli|',1,1,150)
    q=dck(s*(wb(-4.2)-.42),-4.2);torn(DT,[(.050,0),(.050,.006),(.042,.010),(0,.010)],'ottone',q.o,q.A,18);box(DT,q.p(0,0,.012),(.030,.005,.004),'ottone',.002,1,q.A);stampa(piana_(q,0,-.095,.004),.10,.020,'st|'+('GASOLIO' if s>0 else 'ACQUA DOLCE')+'|#c81a0e',ris=800)
pop=Piano((0,yo-.30,ZP-.004),(-1,0,0),(0,1,0));stampa(piana_(pop),1.18,.105,'gr|COSTA DEL CORVO|#f3f2ec',ris=460);stampa(piana_(pop,0,-.62),.52,.105,'gr|PROCELLA|#f3f2ec',ris=460)
stampa(lambda a,b:((-a,tet(a,.95+b)+.006,.95+b),(0,1,0)),.62,.27,'gr|S-17|#f3f2ec',10,2,330)
# ---------- tuga: bulloni sulle cornici, gocciolatoio, motorini dei tergicristalli, sfoghi, mezzi marinai, manichetta, luci
for b in cs.loops:
    if b.startswith(('f','l','r')):
        for c,ch in cs.loops[b]:
            P=cs.P[c];N=cs.N[c]
            if ch:P=np.r_[P,P[:1]];N=np.r_[N,N[:1]]
            l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];k=max(6,int(l[-1]/.17));q=(np.arange(k)+.5)*l[-1]/k;u=np.r_[True,np.diff(l)>1e-7];f_=lambda A,w:np.stack([np.interp(w,l[u],A[u,j]) for j in range(3)],1);P2,N2,P3=f_(P,q),nor(f_(N,q)),f_(P,np.clip(q+.01,0,l[-1]));B_=nor(np.cross(N2,P3-P2));B_=B_*np.sign(((P2-P.mean(0))*B_).sum(1))[:,None]
            for p_,nn,bb in zip(P2,N2,B_):bullone(DT,p_+bb*.034+nn*.002,verso(nn),.0085,.007)
        cs.cornice(DT,b,.092,.005,'allu',passo=.06)
for x,y,z in TG:
    box(DT,(x,y+.025,z-.010),(.050,.039,.037),'nero',.012,2)
    torn(DT,[(.014,-.03),(.014,.012),(0,.014)],'acciaio',
         (x,y,z),verso((0,.55,.83)),10)
for s in(1,-1):
    griglia_v(DT,cab(-2.40,1.52,s),0,0,.24,.115,6,'bianco');griglia_v(DT,cab(1.80,1.50,s),0,0,.15,.080,4,'bianco')
    q=cab(-1.62,1.50,s);prisma(DT,q,rett(.20,.115,.02,3),.10,'rosso',0,0,0,.010) if 0 else None
    # mezzi marinai nelle loro staffe sotto il corrimano
    for y,l0,l1 in((1.500,-.80,1.55),(1.585,-.62,1.38)):
        P=[cab(z,y,s,.050).o for z in np.linspace(l0,l1,10)];tubi(DT,P,.0155,'legno' if y<1.55 else 'arancio',8);e=P[-1];d=nor(P[-1]-P[-2]);torn(DT,[(.018,-.06),(.018,.02),(.010,.07),(0,.10)],'ottone',e,verso(d),10);U_=cab(l1,y,s).Y;tubi(DT,[e,e+U_*.045+d*.02,e+U_*.060+d*.075,e+U_*.030+d*.10],[.010,.010,.009,.006],'ottone',7,10)
    for z in(-.45,.40,1.20):q=cab(z,1.542,s);prisma(DT,q,rett(.018,.085,.006,2),.030,'allu',0,0,0,.003);cinghia(DT,[q.p(0,-.085,.03),q.p(0,-.07,.072),q.p(0,.0,.076),q.p(0,.07,.072),q.p(0,.085,.03)],q.Z,.030,.003,'cinghia',10)
    # lampade di servizio in gabbia ai lati
    for z in(1.50,-2.72):
        q=cab(z,2.985 if z>0 else 2.94,s);torn(DT,[(.050,0),(.050,.018),(.040,.026),(.036,.055),(.020,.075),(0,.078)],'lente',q.o,q.A,16);[tubi(DT,[q.p(math.cos(a)*.052,math.sin(a)*.052,.014),q.p(math.cos(a)*.052,math.sin(a)*.052,.060),q.p(math.cos(a)*.018,math.sin(a)*.018,.088)],.0035,'acciaio',5,8) for a in np.arange(4)*PI/2+.4]
# porta di poppa: cerniere, chiavistelli, targa; cassetta della manichetta e altoparlante sulla parete
q=Piano((-.55,2.10,-3.055),(-1,0,0),(0,1,0))
for y in(-.52,.0,.52):cerniera(DT,q.sub(.375,y,.0,rot=PI/2),0,0,.055,'acciaio')
for y in(-.62,-.10,.62):prisma(DT,q,rett(.045,.018,.006,2),.022,'acciaio',-.372,y,0,.004)
stampa(piana_(q,0,-.30,.004),.17,.040,'st|CHIUDERE SEMPRE/IN NAVIGAZIONE|#c81a0e|b',ris=700);q=Piano((-1.15,2.02,-3.035),(-1,0,0),(0,1,0));prisma(DT,q,rett(.20,.26,.02,3),.105,'rosso',0,0,0,.010);stampa(piana_(q,0,.10,.108),.15,.050,'st|MANICHETTA/ANTINCENDIO|#f2f1ea',ris=620);torn(DT,[(.014,0),(.014,.010),(0,.011)],'acciaio',q.p(-.15,-.05,.105),q.A,12);torn(DT,[(.052,0),(.052,.05),(.040,.055),(.040,.080),(0,.082)],'ottone',q.p(0,-.42,0),q.A,18);torn(DT,[(.060,.030),(.060,.042)],'rosso',q.p(0,-.42,.04),q.A,18)
q=Piano((-1.15,2.62,-3.000),(-1,0,0),(0,1,0));torn(DT,[(.03,0),(.05,.05),(.115,.13),(.122,.135),(.110,.128),(.030,.05),(0,.05)],'bianco',q.o,verso((.15,-.25,-1)),20)
# ---------- coperta: cavi di sicurezza, golfari, boccaporti, prese d'aria, gavone di poppa, parabordi, cime
for s in(1,-1):
    P=[(s*(laV(z,1.25)+.16),coY(z,s*(laV(z,1.25)+.16))+.010,z) for z in np.linspace(-2.95,2.6,18)];ar_(DT,nastro(np.array(P),np.tile((0,1.,0),(18,1)),.030,.004),'giallo',ang=60)
    P=[(s*(.95-.62*float(sst(3.6,6.0,z))),coY(z,s*.6)+.010,z) for z in np.linspace(3.35,6.05,10)];ar_(DT,nastro(np.array(P),np.tile((0,1.,0),(10,1)),.030,.004),'giallo',ang=60)
    for x,z in((laV(-2.95,1.25)+.16,-2.95),(laV(0,1.25)+.16,0.),(laV(2.6,1.25)+.16,2.6),(.95,3.35),(.33,6.05),(1.30,-6.05),(1.30,-4.35)):
        q=dck(s*x,z);prisma(DT,q,rett(.045,.030,.008,2),.007,'acciaio',0,0,0,.002);anello(DT,.024,.0062,'acciaio',q.p(0,0,.026),(q.Y,q.Z,q.X),14,6)
    # parabordi appesi alla battagliola, cime raccolte
    for z,m in((-5.78,'nero'),(-6.08,'nero'),(3.35,'nero'),(3.75,'nero')):
        x=s*(wb(z)-.235);y=ybordo(z)+.40;torn(DT,[(.0,-.34),(.030,-.335),(.060,-.30),(.105,-.24),(.110,.0),(.105,.24),(.060,.30),(.030,.335),(.028,.38),(0,.38)],m,(x,y,z),SU_,16);torn(DT,[(.0615,-.302),(.032,-.338)],'blu',(x,y,z),SU_,16,40,(0,0));torn(DT,[(.0615,.302),(.032,.338)],'blu',(x,y,z),SU_,16,40,(0,0));tubi(DT,[(x,y+.37,z),(x+s*.03,y+.47,z),(s*(wb(z)-.13),ybordo(z)+.985,z),(s*(wb(z)-.10),ybordo(z)+.93,z)],.007,'cima',6,10)
    q=dck(s*(wb(-7.95)-.60),-7.95);rotolo(DT,q.p(0,0,.014),q.A,.17,.013,5,'cima',3);q=dck(s*.86,5.10);rotolo(DT,q.p(0,0,.014),q.A,.16,.013,5,'cima',3)
    # ombrinali di gomma lungo la falchetta
    for z in(-6.6,-3.9,.6,2.2):q=fuo(z,ybordo(z)+.035,s,-.055,larg);q=Piano(q.o-q.Z*0,-q.X,q.Y);prisma(DT,q,rett(.10,.026,.02,3),.006,'nero',0,0,0,.002)
for z,hx,hz in((-6.65,.42,.34),(5.62,.30,.30)):    # boccaporti alti, con vetro e galletti
    q=dck(0,z);prisma(DT,q,rett(hx+.03,hz+.03,.07,4),.050,'allu',0,0,0,.006);prisma(DT,q,rett(hx,hz,.06,4),.030,'bianco' if z<0 else 'allu',0,0,.048,.008)
    if z>0:prisma(DT,q,rett(hx-.05,hz-.05,.05,4),.004,'fume',0,0,.078,.001)
    else:prisma(DT,q,rett(hx-.05,hz-.05,.04,3),.004,'antis',0,0,.078,.001);stampa(piana_(q,0,-.18,.083),.24,.030,'st|SALA MACCHINE|#f2f1ea',ris=520)
    for x in(-hx*.55,hx*.55):cerniera(DT,q.sub(x,hz+.012,.040),0,0,.045,'acciaio');torn(DT,[(.012,.04),(.012,.095),(.030,.098),(.030,.108),(0,.112)],'acciaio',q.p(x,-hz-.004,0),q.A,10)
    tubi(DT,[q.p(-.07,-hz*.62,.082),q.p(-.06,-hz*.62,.115),q.p(.06,-hz*.62,.115),q.p(.07,-hz*.62,.082)],.0085,'acciaio',7,12)
for x,z in((.62,3.05),(-.62,3.05)):torn(DT,[(.070,0),(.070,.05),(.050,.06),(.050,.13),(.105,.14),(.110,.165),(.085,.20),(.04,.215),(0,.217)],'inox',(x,1.905,z),SU_,22)
q=dck(0,-7.60);box(DT,q.p(0,0,.165),(.86,.205,.155),'bianco',.025,3,q.A);prisma(DT,q,rett(.875,.220,.04,4),.040,'arancio',0,0,.315,.010);[chiusura(DT,Piano(q.p(x,-.215,.300),(-1,0,0),(0,1,0)),0,0,PI/2) for x in(-.55,.55)];stampa(piana_(Piano(q.p(0,-.2065,.165),(-1,0,0),(0,1,0)),0,0,.002),.60,.055,'st|GIUBBOTTI  20|#c81a0e|b',ris=420);[cerniera(DT,Piano(q.p(x,.216,.315),(1,0,0),(0,1,0)),0,0,.05,'acciaio') for x in(-.5,.5)]
# asta e pomolo della bandiera (la bandiera la muove il gioco)
AST=np.array((.0,coY(-8.18)+.02,-8.18));ab=np.array((0,1.55,-.42));tubi(DT,[AST,AST+ab],[.017,.012],'legno',9);torn(DT,[(.012,-.01),(.022,.004),(.024,.018),(.014,.034),(0,.038)],'ottone',AST+ab,verso(ab),12);torn(DT,[(.034,-.01),(.034,.10),(.028,.11)],'acciaio',AST,verso(ab),14)
# ---------- zattere: selle, sganci idrostatici, scritte; salvagenti con lucetta e sagola
for s in(1,-1):
    z=-7.05;y=ybordo(z);x=s*1.78
    for dz in(-.36,.36):
        tubi(DT,[(x-.27,y+.02,z+dz),(x-.24,y+.16,z+dz),(x-.12,y+.12,z+dz),(x,y+.10,z+dz),(x+.12,y+.12,z+dz),(x+.24,y+.16,z+dz),(x+.27,y+.02,z+dz)],.017,'allu',8,24);fibbia(DT,Piano((x-s*.05,y+.715,z+dz),(1,0,0),(0,0,-1)),0,0,.034,.026)
    torn(DT,[(.055,0),(.055,.05),(.040,.07),(0,.075)],'bianco',(x-s*.34,y+.06,z),SU_,16);torn(DT,[(.057,.018),(.057,.032)],'rosso',(x-s*.34,y+.06,z),SU_,16);tubi(DT,[(x-s*.34,y+.13,z),(x-s*.31,y+.30,z+.05),(x-s*.27,y+.40,z+.36)],.006,'cima',6,12)
    f=lambda a,b,s=s,x=x,y=y,z=z:((x-s*(.2885*math.cos(b/.2885+.55)),y+.42+.2885*math.sin(b/.2885+.55),z+s*a),(-s*math.cos(b/.2885+.55),math.sin(b/.2885+.55),0));stampa(f,.27,.085,'st|ZATTERA/12 PERSONE|#c81a0e',2,6,520)
    z=-5.0;y=ybordo(z)+.55;x=s*(wb(z)-.16);tubi(DT,[(x-s*.04,y+.29*math.cos(a)*1.08,z+.29*math.sin(a)*1.08) for a in np.linspace(.2,5.9,24)],.006,'cima',5);torn(DT,[(.030,0),(.034,.05),(.034,.13),(.026,.16),(0,.165)],'giallo',(x-s*.05,y-.44,z+.10),SU_,14);torn(DT,[(.022,.16),(.020,.20),(0,.215)],'lente',(x-s*.05,y-.44,z+.10),SU_,12);tubi(DT,[(x-s*.05,y-.28,z+.10),(x-s*.02,y-.2,z+.05),(x,y-.29,z)],.005,'cima',5,8)
    for dz in(-.30,.30):tubi(DT,[(x+s*.03,y-.42,z+dz),(x-s*.07,y-.40,z+dz),(x-s*.09,y-.26,z+dz)],.008,'acciaio',6,8)
    # galloccie e passacavi sulla falchetta
    for z in(-6.35,1.6,5.6):
        q=fuo(z,ybordo(z)+.095,s,-.030,larg);q=Piano(q.o,(0,0,-s),(-s,0,0));q=q if q.Z[1]>0 else Piano(q.o,(0,0,s),(-s,0,0));tubi(DT,[q.p(-.12,0,.030),q.p(-.06,0,.022),q.p(.06,0,.022),q.p(.12,0,.030)],[.009,.013,.013,.009],'inox',8,12);[torn(DT,[(.022,0),(.013,.010),(.013,.024)],'inox',q.p(x_,0,0),q.A,10) for x_ in(-.035,.035)]
# ---------- rimorchio: tamburo con telaio, freno e motore; gancio e bitta imbullonati; motopompa con le sue tubazioni
z=-4.55;y=coY(z);yt_=y+.36
for s in(1,-1):piatto(DT,[(z-.34,y),(z+.34,y),(z+.13,yt_+.10),(z-.13,yt_+.10)],(s*.655,0,0),(0,0,1),(0,1,0),.022,'grigio',.006);[bullone(DT,(s*.655+t,y+.012,z+dz),SU_,.012,.010) for t in(-.05,.05) for dz in(-.28,.28)];box(DT,(s*.655,y+.006,z),(.085,.008,.36),'grigio',.004);torn(DT,[(.060,-.04),(.060,.04)],'acciaio',(s*.655,yt_-.02,z),VX,18)
torn(DT,[(.085,0),(.110,.012),(.110,.17),(.080,.20),(0,.20)],'grigio',(.67,yt_-.02,z),VX,22);[anello(DT,.112,.006,'grigio',(.70+.03*k,yt_-.02,z),((0,1,0),(0,0,1),(1,0,0)),22,4) for k in range(5)];tubo_(DT,[(.80,yt_-.10,z),(.88,y+.12,z-.12),(.86,y+.03,z-.34),(.70,y+.02,z-.5)],.013,'gomma',16,7,2)
tubi(DT,[(-.70,yt_-.02,z),(-.76,yt_-.02,z),(-.78,yt_+.12,z-.10),(-.78,yt_+.30,z-.16)],.013,'acciaio',8,14);torn(DT,[(.020,-.05),(.022,0),(.020,.05)],'rosso',(-.78,yt_+.32,z-.165),verso((0,.9,-.3)),12);anello(DT,.275,.012,'acciaio',(-.625,yt_-.02,z),((0,1,0),(0,0,1),(1,0,0)),34,6)
tubi(DT,[(-.55,y+.10,z+.40),(-.55,y+.60,z+.36),(.55,y+.60,z+.36),(.55,y+.10,z+.40)],.018,'giallo',9,34)
z=-5.3;y=coY(z)
for s in(1,-1):torn(DT,[(.150,0),(.150,.016),(.085,.024),(.082,.10)],'giallo',(s*.34,y,z),SU_,24,40,(0,0));[bullone(DT,(s*.34+math.cos(a)*.122,y+.015,z+math.sin(a)*.122),SU_,.013,.011) for a in np.arange(6)*PI/3];torn(DT,[(.082,-.004),(.086,.004),(.078,.020),(0,.024)],'giallo',(s*.302,y+.915,z),SU_,20)
for x in(-.24,.24):anello(DT,.058,.010,'nero',(x,y+.72,z),((0,1,0),(0,0,1),(1,0,0)),18,6)
stampa(lambda a,b:((-a,y+.72+.056*math.sin(b/.056),z-.056*math.cos(b/.056)-.002),(0,math.sin(b/.056),-math.cos(b/.056))),.17,.030,'st|PERICOLO: CAVO IN TENSIONE|#23282b',1,4,620)
o=np.array((-1.60,yp+.02,-3.75))   # motopompa
for x in(-.20,.20):tubi(DT,[o+(x,.02,-.30),o+(x,.54,-.30),o+(x,.54,.28),o+(x,.02,.28),o+(x,.02,-.30)],.015,'nero',8,40)
for z_,y_ in((-.30,.54),(.28,.54),(-.30,.02),(.28,.02)):tubi(DT,[o+(-.20,y_,z_),o+(.20,y_,z_)],.013,'nero',7)
box(DT,o+(0,.13,.10),(.15,.10,.13),'grigio',.02,3);torn(DT,[(.10,0),(.115,.02),(.115,.09),(.09,.11),(0,.115)],'rosso',o+(0,.24,.12),SU_,20);[box(DT,o+(0,.075+.026*k,.10),(.158,.0045,.138),'grigio',.002,1) for k in range(5)];torn(DT,[(.105,0),(.125,.03),(.125,.09),(.07,.12),(.05,.16)],'rosso',o+(0,.17,-.09),((1,0,0),(0,1,0),(0,0,-1)),22);torn(DT,[(.060,0),(.060,.02),(.050,.03),(.050,.075),(.042,.075)],'ottone',o+(0,.17,-.25),((1,0,0),(0,1,0),(0,0,-1)),18);tubi(DT,[o+(.0,.29,-.13),o+(.0,.40,-.13),o+(.0,.43,-.19),o+(.0,.43,-.27)],.040,'ottone',12,12);tubi(DT,[o+(.10,.20,.20),o+(.16,.30,.22),o+(.16,.42,.18)],.018,'scarico' if 'scarico' in MI else 'nero',8,10)
box(DT,o+(-.06,.43,.12),(.105,.050,.10),'rosso',.03,4);torn(DT,[(.022,0),(.022,.012),(0,.014)],'nero',o+(-.06,.48,.12),SU_,12)
rotolo(DT,o+np.array((.03,.565,.0)),((1,0,0),(0,0,-1),(0,1,0)),.175,.019,4,'rosso',2)
# ---------- prua: salpancora completo, catena, ancora, fermacatena, idrante a cannone, luce
z=6.55;y=coY(z)
prisma(DT,dck(0,6.50),rett(.21,.24,.04,4),.018,'allu',0,0,0,.005);[bullone(DT,dck(0,6.50).p(a,b,.018),SU_,.011,.009) for a in(-.17,.17) for b in(-.20,.20)];torn(DT,[(.055,.0),(.055,.045),(.082,.055),(.082,.075),(.050,.085),(.050,.115),(.080,.125),(.080,.14),(0,.145)],'inox',(.245,y+.17,z),VX,20);box(DT,(-.21,y+.17,z),(.060,.085,.095),'grigio',.02,3);torn(DT,[(.125,-.012),(.135,0),(.125,.012)],'inox',(0,y+.17,z),VX,24);[box(DT,(0,y+.17+math.sin(a)*.115,z+math.cos(a)*.115),(.030,.016,.016),'inox',.004,1) for a in np.arange(6)*PI/3]
P=curva([(0,y+.295,z),(0,y+.27,z+.14),(0,coY(7.2)+.085,7.05),(0,coY(7.7)+.11,7.60),(0,coY(8)+.185,7.98)],30)
for i in range(29):  # maglie della catena, una dritta e una di taglio
    a,b=P[i],P[i+1];d=nor(b-a);l=np.linalg.norm(b-a);X_,Y_,_=base(d);u,v=(X_,Y_) if i%2 else(Y_,X_);C_=[(a+b)/2+d*math.cos(t)*l*.72+u*math.sin(t)*.0165 for t in np.linspace(0,2*PI,11)[:-1]];ar_(DT,tubo(np.array(C_+C_[:1]),.0055,5,(0,0)),'acciaio',ang=70)
q=dck(0,7.22);prisma(DT,q,rett(.055,.10,.01,2),.012,'acciaio',0,0,0,.003);[box(DT,q.p(x,0,.045),(.010,.070,.036),'acciaio',.004,1,q.A) for x in(-.034,.034)];tubi(DT,[q.p(-.05,.03,.075),q.p(.05,.03,.075)],.008,'inox',7);tubi(DT,[q.p(.05,.03,.075),q.p(.085,.03,.12)],.007,'rosso',7)
yb_=coY(8.0);tubi(DT,[(0,yb_+.17,7.55),(0,yb_+.17,8.10),(0,yb_+.10,8.34)],.024,'inox',10,12)      # ancora ad aratro nel musone
piatto(DT,[(8.30,yb_+.12),(8.42,yb_+.02),(8.40,yb_-.30),(8.28,yb_-.40),(8.22,yb_-.10)],(0,0,0),(0,0,1),(0,1,0),.026,'inox',.008)
for s in(1,-1):ar_(DT,maglia(np.array([[(0,yb_+.02,8.415),(s*.10,yb_-.10,8.33),(s*.185,yb_-.26,8.20)],[(0,yb_-.30,8.405),(s*.085,yb_-.31,8.32),(s*.150,yb_-.33,8.19)],[(0,yb_-.42,8.27),(s*.03,yb_-.41,8.25),(s*.06,yb_-.40,8.21)]])),'inox',ang=30);ar_(DT,maglia(np.array([[(0,yb_+.02,8.415),(s*.10,yb_-.10,8.33),(s*.185,yb_-.26,8.20)],[(0,yb_-.30,8.405),(s*.085,yb_-.31,8.32),(s*.150,yb_-.33,8.19)],[(0,yb_-.42,8.27),(s*.03,yb_-.41,8.25),(s*.06,yb_-.40,8.21)]]),inv=True),'inox',ang=30);piatto(DT,[(7.86,yb_+.02),(8.28,yb_+.02),(8.30,yb_+.17),(8.18,yb_+.23),(7.86,yb_+.20)],(s*.060,0,0),(0,0,1),(0,1,0),.012,'acciaio',.004)
tubi(DT,[(-.075,yb_+.085,8.20),(.075,yb_+.085,8.20)],.030,'gomma',12)
o=np.array((0,1.935,4.42));torn(DT,[(.115,0),(.115,.016),(.070,.024),(.062,.05),(.062,.13)],'rosso',o,SU_,22,40,(0,0));[bullone(DT,o+(math.cos(a)*.094,.015,math.sin(a)*.094),SU_,.009,.008) for a in np.arange(8)*PI/4];torn(DT,[(.080,.13),(.080,.17)],'ottone',o,SU_,22)      # cannone ad acqua
tubi(DT,[o+(0,.16,0),o+(0,.24,0),o+(.10,.30,-.03),o+(.12,.36,-.03),o+(.06,.42,-.01),o+(0,.42,.05)],.052,'rosso',14,22);d=nor(np.array((0,.24,1)));torn(DT,[(.058,0),(.062,.02),(.050,.05),(.046,.34),(.036,.52),(.042,.54),(.048,.60),(.044,.62),(.030,.61)],'rosso',o+(0,.42,.03),verso(d),20,40,(1,0));torn(DT,[(.052,.30),(.054,.31),(.054,.345),(.052,.355)],'ottone',o+(0,.42,.03),verso(d),20,40,(0,0));tubi(DT,[o+(0,.43,-.02),o+(0,.42,-.26),o+(0,.38,-.36)],[.012,.011,.013],'acciaio',8,10);anello(DT,.070,.008,'nero',o+(.20,.33,-.03),((0,1,0),(0,0,1),(1,0,0)),20,6);tubi(DT,[o+(.11,.33,-.03),o+(.20,.33,-.03)],.010,'acciaio',7)
# ---------- specchio e piattaforma di poppa: grigliato, scaletta, flaps coi pistoni, flange degli scarichi
for k in range(15):box(DT,(-1.62+.2315*k,.220,ZP-.34),(.018,.006,.315),'allu',.003,1)
for z_ in(-.10,-.34,-.58):box(DT,(0,.2195,ZP+z_),(1.70,.005,.012),'allu',.002,1)
for s in(1,-1):
    torn(DT,[(.112,0),(.112,.008),(.088,.012)],'inox',(s*1.70,.42,ZP),((1,0,0),(0,-1,0),(0,0,-1)),22,40,(0,0));[bullone(DT,(s*1.70+math.cos(a)*.100,.42+math.sin(a)*.100,ZP-.007),((1,0,0),(0,-1,0),(0,0,-1)),.007,.006) for a in np.arange(6)*PI/3]
    ar_(DT,maglia(np.array([[(s*x,-.40-.05*k,ZP-.02-.42*k) for x in np.linspace(.75,1.62,5)] for k in(0,1)])),'inox',ang=30);ar_(DT,maglia(np.array([[(s*x,-.40-.05*k,ZP-.02-.42*k) for x in np.linspace(.75,1.62,5)] for k in(0,1)]),inv=True),'inox',ang=30);tubi(DT,[(s*1.18,-.02,ZP-.02),(s*1.18,-.26,ZP-.18)],.024,'grigio',9);tubi(DT,[(s*1.18,-.26,ZP-.18),(s*1.18,-.43,ZP-.31)],.012,'inox',7)
    for z_ in(-6.9,-5.6,3.2):piatto(DT,arro([(z_-.13,-.40),(z_+.13,-.40),(z_+.13,-.32),(z_-.13,-.32)],2),(s*(float(larg(z_,-.36))+.004),0,0),(0,0,1),(0,1,0),.030,'allu',.010)
    tubi(DT,[(s*1.62,yo-.02,ZP-.02),(s*1.62,yo+.02,ZP-.14),(s*1.62,yo-.52,ZP-.16),(s*1.62,yo-.60,ZP-.02)],.014,'inox',8,20)
# ---------- pontile di comando: consolle con strumenti, ruota, manette, sedili cuciti, corrimano, bussola
yt=3.22;q=Piano((0,yt+.655,-.415),(-1,0,0),(0,math.cos(1.05),math.sin(1.05)));prisma(DT,q,rett(.60,.150,.03,3),.020,'nero',0,0,-.012,.004)
for x,nm in((-.27,'nautica|3'),(.14,'ais')):cornicetta(DT,q,x,.012,.150,.105,.172,.128,.022,'nero',.008,.012,.004,.006);stampa(piana_(q,x,.012,.024),.150,.105,'scher|'+nm.split('|')[0],ris=560)
for i,x in enumerate((-.50,-.50,.38,.47,.56)):torn(DT,[(.034,0),(.034,.012),(.029,.015)],'inox',q.p(x,(.055,-.045,.06,.06,.06)[i],.008),q.A,18,40,(0,0));stampa(piana_(q,x,(.055,-.045,.06,.06,.06)[i],.012),.029,.029,'qdr|'+('GIRI','GIRI','OLIO','ACQUA','CARICA')[i],ris=1100)
for i in range(6):leva(DT,q,.36+.045*i,-.045,1 if i%3 else -1,z=.008)
box(DT,(.50,yt+.70,-.50),(.030,.012,.050),'nero',.006);[tubi(DT,[(.50+t,yt+.705,-.50),(.50+t,yt+.82,-.545)],.0065,'inox',7) for t in(-.012,.012)];[torn(DT,[(.013,-.014),(.015,0),(.013,.014)],'rosso' if t>0 else 'nero',(.50+t,yt+.83,-.55),VX,10) for t in(-.015,.015)]
o=np.array(VO['o']);A_=((1,0,0),(0,.94,.34),(0,-.34,.94));anello(DT,.17,.0165,'crosta',o,A_,40,8);torn(DT,[(.042,-.02),(.046,0),(.034,.014),(0,.018)],'nero',o,(A_[0],(0,-.94,-.34),(0,.34,-.94)),16);tubi(DT,[o,o+(0,-.02,.14)],.022,'grigio',10)
torn(DT,[(.070,0),(.072,.010),(.060,.03),(.058,.052)],'nero',(-.0,yt+.725,-.27),SU_,20,40,(0,0));torn(DT,[(.057,.050),(.050,.082),(.028,.102),(0,.108)],'fume',(-.0,yt+.725,-.27),SU_,20,60,(0,1))
for x in(-.36,.36):
    A=rx(-.10);g=solchi((-.5,0,.5),(),.010,.045,.010);cuscino_(DT,(x,yt+.525,-1.31),(.235,.225,.052),'cuscino',AX,g,.34,.26,34,10);cuscino_(DT,(x,yt+.82,-1.525),(.235,.285,.050),'cuscino',A,solchi((-.5,0,.5),(.35,),.010,.04,.010),.34,.24,34,12);tubi(DT,[(x+t,yt+.565,-1.10) for t in np.linspace(-.20,.20,7)],.0062,'arancio',6)
    for t in(-1,1):cuscino_(DT,(x+t*.262,yt+.68,-1.34),(.028,.150,.020),'gomma',AX,None,.4,.25,18,7);tubi(DT,[(x+t*.262,yt+.665,-1.44),(x+t*.255,yt+.50,-1.46)],.011,'allu',7);cinghia(DT,[(x+t*.075,yt+1.08,-1.545),(x+t*.085,yt+.95,-1.485),(x+t*.07,yt+.72,-1.455),(x+t*.02,yt+.585,-1.36)],(0,.25,1.),.044,.003,'cinghia',12)
    [torn(DT,[(.135,.02),(.135,.032),(.12,.036)],'gomma',(x,yt,-1.32),SU_,20,40,(0,0))]
for a in np.linspace(-1.55,1.55,7):x,z=1.16*math.sin(a)*1.01,-.62+.60*math.cos(a);tubi(DT,[(x,yt+.02,z),(x*1.0,yt+.44,z),(x*.985,yt+.62,z-.05*math.cos(a))],.010,'inox',7,8)
tubi(DT,[(-.62,yt+.66,-.52),(-.60,yt+.74,-.52),(.60,yt+.74,-.52),(.62,yt+.66,-.52)],.012,'inox',8,16) if 0 else None
# ---------- tetto: tappetini antisdrucciolo, golfari, radioboe, tromba doppia, passacavi
for s in(1,-1):
    for z,hx,hz in((.92,.30,.62),(-2.35,.34,.36)):
        x=s*(1.06 if z>0 else 1.0);C_=rett(hx,hz,.08,4);P=np.array([(x-a,tet(x-a,z+b)+.0055,z+b) for a,b in C_]);c_=np.array((x,tet(x,z)+.0055,z));m_=len(P);ar_(DT,(np.r_[P,[c_]],[(i,(i+1)%m_,m_) if 0 else((i+1)%m_,i,m_) for i in range(m_)],np.r_[P,[c_]][:,[0,2]]),'antis',ang=60)
    for z in(1.55,-2.75):q=rof(s*1.36,z);anello(DT,.030,.0085,'inox',q.p(0,0,.030),(q.Y,q.Z,q.X),16,6);torn(DT,[(.040,0),(.040,.006),(.020,.010)],'inox',q.o,q.A,14)
q=rof(1.22,-.55);box(DT,q.p(0,0,.045),(.060,.060,.045),'nero',.012,2,q.A);torn(DT,[(.050,.06),(.058,.075),(.058,.20),(.046,.235),(.016,.25)],'giallo',q.o,q.A,18);torn(DT,[(.016,.25),(.014,.28),(0,.29)],'lente',q.o,q.A,10);tubi(DT,[q.p(0,.03,.24),q.p(0,.03,.48)],.0035,'nero',5);stampa(lambda a,b:(q.p(math.sin(a/.0585)*.0592,-math.cos(a/.0585)*.0592,.138+b),q.X*math.sin(a/.0585)-q.Y*math.cos(a/.0585)),.055,.028,'st|RADIOBOA|#c81a0e',6,1,900)
# ---------- albero: pioli, scatola del radar, telecamera con gli occhi, guardie delle luci blu, anemometro, sagole e cavi
RAZ=np.array(RA);torn(DT,[(.105,-.17),(.120,-.16),(.120,-.07),(.090,-.05),(.060,-.02)],'bianco',RAZ,SU_,22,40,(1,0));box(DT,(0,yt+1.735,-2.60),(.40,.010,.28),'allu',.004)
for s in(1,-1):
    P=curva([(s*1.02,yt-.02,-2.38),(s*.92,yt+1.0,-2.50),(s*.52,yt+1.62,-2.58),(s*.20,yt+1.72,-2.60)],26)
    for i in(4,8,12,15):a=P[i];tubi(DT,[a+(0,0,.055),a+(0,-.005,.13),a+(-s*.13,-.005,.13),a+(-s*.13,0,.05)],.010,'inox',7,12) if s>0 else None
    tubo_(DT,[P[1]+(-s*.066,0,-.02),P[8]+(-s*.066,0,-.02),P[15]+(-s*.055,-.045,-.02),P[22]+(0,-.066,-.02)],.012,'nero',22,6,4);q=rof(s*1.02,-2.38);torn(DT,[(.125,-.02),(.125,.018),(.085,.028),(.068,.06)],'bianco',q.o,q.A,22,40,(0,0));[bullone(DT,q.p(math.cos(a)*.104,math.sin(a)*.104,.016),q.A,.010,.009) for a in np.arange(6)*PI/3]
    tubi(DT,[(s*.54,yt+1.60,-2.60),(s*1.36,tet(1.36,1.5)+.03,1.50)],.0045,'acciaio',5,8);torn(DT,[(.012,-.09),(.012,.09)],'inox',np.array((s*1.36,tet(1.36,1.5)+.03,1.50))+nor(np.array((-s*.82,1.55,-4.1)))*.18,verso((-s*.82,1.55,-4.1)),8)
    for t in(-.27*s,):[tubi(DT,[(t+math.cos(a)*.088,yt+1.775,-2.60+math.sin(a)*.088),(t+math.cos(a)*.090,yt+1.90,-2.60+math.sin(a)*.090),(t+math.cos(a)*.030,yt+1.945,-2.60+math.sin(a)*.030)],.0042,'acciaio',5,8) for a in np.arange(5)*2*PI/5]
    tubi(DT,[(s*.26,yt+2.05,-2.735),(s*.50,yt+2.05,-2.735)],.012,'bianco',7);torn(DT,[(.045,-.05),(.05,-.045),(.05,.045),(.045,.05)],'rosso' if s>0 else 'verde',(s*.50,yt+2.11,-2.735),SU_,14)
for a,b,r_ in((-.045,.02,.040),(.045,.02,.030),(.0,-.055,.022)):torn(DT,[(r_,0),(r_,.018),(r_*.86,.020),(r_*.8,.008),(0,.010)],'schermo',(a,yt+1.335+b,-2.36+.100),None,14)
tubi(DT,[(0,yt+2.42,-2.76),(.30,yt+2.46,-2.76)],.010,'bianco',7);torn(DT,[(.016,-.05),(.018,.02),(.010,.03)],'nero',(.30,yt+2.48,-2.76),SU_,10);ANE=[.30,yt+2.52,-2.76];tubi(DT,[(0,yt+2.42,-2.76),(-.26,yt+2.46,-2.76)],.010,'bianco',7);torn(DT,[(.012,-.03),(.012,.03)],'nero',(-.26,yt+2.48,-2.76),SU_,8);piatto(DT,[(-2.62,yt+2.50),(-2.76,yt+2.515),(-2.98,yt+2.59),(-2.98,yt+2.44),(-2.76,yt+2.490)],(-.26,0,0),(0,0,1),(0,1,0),.006,'nero',.002)
n='ane';torn(n,[(.012,-.02),(.014,.0),(.008,.016),(0,.018)],'nero',(0,0,0),SU_,10)
for k in range(3):a=k*2*PI/3;d=np.array((math.cos(a),0,math.sin(a)));e=np.array((-math.sin(a),0,math.cos(a)));tubi(n,[d*.01,d*.085],.0032,'acciaio',5);torn(n,[(0,-.022),(.016,-.016),(.024,0),(.022,.001),(.013,-.013),(0,-.018)],'nero',d*.098,verso(e),12,60)
torn(DT,[(.05,0),(.055,.06),(.10,.15),(.125,.19),(.115,.185),(.045,.06),(0,.06)],'bianco',(-.42,yt+1.62,-2.44),verso((0,-.1,1)),18);torn(DT,[(.045,0),(.05,.05),(.08,.12),(.10,.15),(.09,.145),(.04,.05),(0,.05)],'inox',(-.45,tet(.45,1.45)+.055,1.42),None,18)

# Proiettori stagni sul pulpito e guaine dei montanti del varco
for s in (-1,1):
    z=6.30
    x=s*(wb(z)-.115)
    y=ybordo(z)+.76
    for h in (-.066,.066):
        torn(DT,[(.034,-.017),(.036,.017)],'grigio',(x,y+h,z),SU_,12)
        tubi(DT,[(x,y+h,z),(x-s*.135,y+h,z),(x-s*.16,y,z)],.013,'inox',8)
    q=Piano((x-s*.16,y,z+.035),(1,0,0),(0,.97,.24))
    box(DT,q.p(0,0,0),(.115,.075,.047),'grigio',.023,3,q.A)
    box(DT,q.p(0,0,.048),(.109,.068,.011),'nero',.01,2,q.A)
    for u in (-.067,0,.067):
        for v in (-.029,.029):
            torn(DT,[(.027,0),(.026,.006),(.021,.009)],'inox',q.p(u,v,.058),q.A,14)
            torn(DT,[(.021,0),(.019,.006),(.009,.009)],'lente',q.p(u,v,.066),q.A,14)
    for u in (-.094,.094):
        for v in (-.053,.053):bullone(DT,q.p(u,v,.057),q.A,.004,.004)
    tubi(DT,[q.p(0,0,-.045),(x-s*.11,y-.09,z-.105),(x,y-.16,z-.025),(x,y-.73,z-.017)],.008,'gomma',7,18)
    # Protezione avvolta attorno alla battagliola
    for h in (.15,.19,.23,.27,.31):
        anello(DT,.018,.004,'cima',(x+s*.011,y-.76+h,z),SU_,12,5)
