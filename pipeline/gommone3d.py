"""Il gommone di soccorso «Sterna» G-02: 6,8 metri, carena rigida a V, tubolari arancio, consolle centrale, due fuoribordo. Disegno inventato, tutto per formule. Scrive gommone.json.
La carena segue la formula di index.src.html (halfW, zBow) con i numeri HU scalati KX KY KZ OY: il gioco li legge dal file (J.hu, J.k) e cosi' il mare la buca con le stesse misure.
uso: python gommone3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='bianco arancio petrolio scafo fondo giunto gomma nero acciaio allu grigio cuscino schermo tasto cinghia rosso verde lente antis luce giallo telo plastica cima vetro dec qua qual quas crosta cucito chiaro led inox scuro strisce tubo coperta fume ottone'.split()
exec(open(QUI+'/mezzi_kit.py').read());exec(open(QUI+'/interni_kit.py').read())
B='bar';DT='det';SCH=[]
HU=dict(b0=8.75,b1=2.45,be=.85,wd=3.3,ps=.94,e0=.62,e1=.95,pf=2.5,s1=1.55,se=1.9);HL,KE=11,-1.9
KX,KY,KZ,OY=.379,.237,.307,.05
zBow=lambda y:HU['b0']+HU['b1']*np.clip((y-KE)/5.8,0,1)**HU['be'];sheer_=lambda t:1.65+HU['s1']*np.clip((t-.35)/.65,0,1)**HU['se']+.3*(1-t)**2
def halfW(t,y):v=np.clip((y-KE)/(sheer_(t)-KE),0,1);b=np.clip((t-.45)/.55,0,1);return HU['wd']*(HU['ps']+(1-HU['ps'])*sst(0,.35,t))*np.maximum(0,1-b**HU['pf'])**.75*v**(HU['e0']+(HU['e1']-HU['e0'])*b**1.3)
Yk=lambda y:(y-OY)/KY
def fianco(t,y,s=1,e=0.):Y=Yk(np.asarray(y,float));t=np.asarray(t,float);return np.stack([s*(halfW(t,Y)*KX+e),np.broadcast_to(y,np.broadcast(Y,t).shape)+0*t,(-HL+(zBow(Y)+HL)*t)*KZ],-1)
orlo=lambda t:sheer_(np.asarray(t,float))*KY+OY;KEEL=KE*KY+OY
def tz(z,y):Y=Yk(y);return np.clip((z/KZ+HL)/(zBow(Y)+HL),0,1)
def larg(z,y):return float(halfW(tz(z,y),Yk(y))*KX)
ZP=-HL*KZ;YD=.30;RT=.255          # poppa, pagliolo, raggio del tubolare
def volta(q,ref):  # gira le facce se la prima non guarda dalla parte di ref
    P,F,u=q;f=F[len(F)//2];g=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);return q if g@np.asarray(ref,float)>0 else (P,[h[::-1] for h in F],u)
# ---------- carena: una pelle per lato, antivegetativa sotto, riga bianca al galleggiamento
Tt=np.r_[np.linspace(0,.5,22 if VEL else 34,False),np.linspace(.5,.93,26 if VEL else 44,False),np.linspace(.93,1,14)];nv=16 if VEL else 26;vv=np.linspace(0,1,nv)**1.2
for s in(1,-1):
    G=np.stack([fianco(Tt,KEEL+.001+(orlo(Tt)-KEEL-.001)*v,s) for v in vv],1);p=Pelle(G,sp=.02,mat='scafo')
    if np.sign((p.N[:,0]*s).sum())<0:p.N=-p.N;p.T=p.T[:,::-1]
    p.dipingi(p.y-.03-.03*sst(1.5,3.2,p.z),'fondo');p.riga(p.y-.062-.03*sst(1.5,3.2,p.z),.016,'bianco');p.esce(B,p.gr==0)
    # pattini: uno sotto, uno allo spigolo
    for y0,w,t1,m in((-.20,.026,.90,'fondo'),(.13,.034,.975,'scafo')):
        t=np.linspace(.0,t1,70);P=fianco(t,y0+(.50 if y0>0 else .30)*sst(.45,1,t),s,.0);k=np.r_[np.ones(56),np.linspace(1,.05,14)];S=np.stack([np.stack([P[:,0]+s*a*w*k,P[:,1]+b*k,P[:,2]],-1) for a,b in((-.4,.030),(.85,.005),(1.,-.004),(.9,-.010),(-.4,-.012))],1);ar_(B,loft(S,None,(1,1)),m,ang=32)
# specchio di poppa: sale fino al piano dei motori
YT=.56;r=[]
for y in np.linspace(KEEL+.002,YT,16):w=float(halfW(0.,Yk(min(y,float(orlo(0)))))*KX);r.append([(x*w,y,ZP) for x in np.linspace(-1,1,19)])
q=Pelle(np.array(r),mat='scafo');q.N[:]=(0,0,-1);q.T=q.T if np.cross(q.P[q.T[0,1]]-q.P[q.T[0,0]],q.P[q.T[0,2]]-q.P[q.T[0,0]])[2]<0 else q.T[:,::-1];q.dipingi(q.y-.03,'fondo');q.riga(q.y-.062,.016,'bianco');q.esce(B,q.gr==0)
tubi(B,[(0,KEEL-.006,z) for z in np.linspace(ZP+.05,1.5,16)]+[(0,-.30,2.2),(0,-.12,2.72),(0,.20,3.08),(0,.52,3.28)],.016,'fondo',8)
torn(DT,[(.030,0),(.030,.012),(.018,.016)],'inox',(0,.30,3.165),((1,0,0),(0,.5,-.87),(0,.87,.5)),14);anello(DT,.034,.008,'inox',(0,.325,3.21),((0,0,1),(0,1,0),(1,0,0)),18,6)
# ---------- tubolare: un solo tubo da poppa a prua e ritorno, coni in coda
ts=np.r_[0,np.linspace(.05,.88,18)];L=fianco(ts,orlo(ts),1);L[:,0]-=.085;L[:,1]+=.07;yb=L[-1,1]
C=np.r_[[[L[0,0],L[0,1]-.02,ZP-.56],[L[0,0],L[0,1],ZP-.28]],L,[[.41,yb+.03,L[-1,2]+.42],[0,yb+.045,L[-1,2]+.63]]];C=np.r_[C,(C[:-1]*[-1,1,1])[::-1]]
NA=160 if VEL else 280;AS=curva(C,NA);sa=np.r_[0,np.cumsum(np.linalg.norm(np.diff(AS,axis=0),axis=1))];LT=sa[-1];rr=RT*(.40+.60*sst(0,.34,np.minimum(sa,LT-sa)))
ar_(B,tubo(AS,rr,22,(1,1),su=(0,1,0)),'tubo',ang=70)
TG=nor(np.gradient(AS,axis=0));SU=np.array((0,1.,0));FU=nor(np.cross(SU,TG))          # fuori: lontano dalla mezzeria
def sul(i,phi,e=0.):return AS[i]+(FU[i]*math.cos(phi)+SU*math.sin(phi))*(rr[i]+e)
pieno=np.where(np.minimum(sa,LT-sa)>.36)[0]
for i in(0,NA-1):torn(B,[(rr[i]*1.02,-.004),(rr[i]*1.02,.012),(rr[i]*.80,.04),(rr[i]*.3,.062),(0,.066)],'grigio',AS[i],verso(-TG[i] if i==0 else TG[i]),18,50,(0,0))
# bottazzo di gomma all'equatore, cordone sopra
ar_(B,tubo(AS[pieno]+FU[pieno]*(RT+.004),1.,10,sez=np.array([(math.cos(a)*.024,math.sin(a)*.040) for a in np.linspace(0,2*PI,10,False)]),su=(0,1,0)),'gomma',ang=70)
ar_(B,tubo(np.array([sul(i,1.02,.004) for i in pieno]),1.,8,sez=np.array([(math.cos(a)*.012,math.sin(a)*.018) for a in np.linspace(0,2*PI,8,False)]),su=(0,1,0)),'grigio',ang=70)
# giunte fra le camere d'aria, valvole, toppe con anello e tientibene a festoni
for k in range(9):
    i=int(np.argmin(np.abs(sa-LT*(k+.5)/9)));anello(DT,rr[i]+.0015,.0045,'grigio',AS[i],verso(TG[i]),26,5)
    j=min(NA-1,i+5);o=sul(j,2.3,.0);torn(DT,[(.030,-.004),(.030,.004),(.022,.009),(.012,.010),(.012,.018),(0,.019)],'nero',o,verso(nor(o-AS[j])),12,45,(0,0))
PAS=.56;np_=int((LT-.9)/PAS);cima_=[]
for k in range(np_+1):
    s0=.45+k*(LT-.9)/np_;i=int(np.argmin(np.abs(sa-s0)));o=sul(i,.80,.0);N_=nor(o-AS[i]);A_=(TG[i],np.cross(N_,TG[i]),N_)
    torn(DT,[(.052,-.006),(.052,.003),(.040,.009),(.020,.011),(0,.011)],'grigio',o,A_,16,45,(0,0));anello(DT,.017,.0045,'inox',o+N_*.024,(TG[i],N_,np.cross(TG[i],N_)),12,5)
    if k<np_:
        for u in np.linspace(0,1,9)[:-1]:
            j=int(np.argmin(np.abs(sa-(s0+u*(LT-.9)/np_))));cima_.append(sul(j,.80-.30*math.sin(PI*u),.022+.012*math.sin(PI*u)))
cima_.append(sul(int(np.argmin(np.abs(sa-(LT-.45)))),.80,.022));tubi(DT,cima_,.0085,'cima',6)
# maniglie di gomma sul dorso, verso l'interno
for s0 in(1.05,2.05,3.05,LT-1.05,LT-2.05,LT-3.05):
    i=int(np.argmin(np.abs(sa-s0)));j=int(np.argmin(np.abs(sa-s0-.20)));a,b=sul(i,1.95,.0),sul(j,1.95,.0);n_=nor((a+b)/2-(AS[i]+AS[j])/2)
    tubi(DT,[a,a+n_*.045,(a+b)/2+n_*.062,b+n_*.045,b],.013,'nero',7,14)
    for o,k_ in((a,i),(b,j)):torn(DT,[(.034,-.004),(.034,.004),(.020,.009),(0,.009)],'nero',o,verso(n_),12,45,(0,0))
# ---------- la vasca: pagliolo antisdrucciolo e fianchi interni fino sotto i tubolari
half=AS[:NA//2+1];oz=np.argsort(half[:,2]);cxz=lambda z:float(np.interp(z,half[oz,2],half[oz,0]));cyz=lambda z:float(np.interp(z,half[oz,2],half[oz,1]))
ZB=float(half[:,2].max())-RT-.02;zs=np.r_[np.linspace(ZP+.03,2.0,26),np.linspace(2.08,ZB,12)]
def xpav(z):return max(.03,min(larg(z,YD)-.03,cxz(z)-.06))
PV=np.array([[(x*(xpav(z)-.05),YD+.012*(1-x*x),z) for x in np.linspace(1,-1,9)] for z in zs]);ar_(B,volta(maglia(PV,sc=.6),(0,1,0)),'coperta',ang=50)
for s in(1,-1):
    Sd=np.array([[(s*(xpav(z)-.05),YD,z),(s*xpav(z),YD+.014,z),(s*(xpav(z)+.03),YD+.09,z),(s*max(.05,cxz(z)-.04),max(YD+.12,cyz(z)-.10),z)] for z in zs]);ar_(B,volta(maglia(Sd,sc=.6),(-s,.3,0)),'chiaro',ang=50)
box(B,(0,(YD+YT)/2-.02,ZP+.052),(larg(ZP,.5)-.03,(YT-YD)/2+.02,.04),'chiaro',.012);box(B,(0,YT+.004,ZP+.045),(larg(ZP,.5)-.01,.012,.05),'grigio',.008)                   # faccia interna dello specchio
for x in(-.42,.42):torn(DT,[(.030,0),(.030,.004),(.024,.007),(0,.007)],'inox',(x,YD+.012,ZP+.14),SU_,14,40,(0,0))       # ombrinali
# gavone di prua con piano antisdrucciolo, bitta e cima
zg=ZB-.62;pg=Piano((0,YD,0),(-1,0,0),(0,0,1));w1,w2=xpav(zg)-.04,.11;CG=arro([(-w1,zg),(w1,zg),(w2,ZB-.07),(-w2,ZB-.07)],2,.2)
prisma(B,pg,CG,.25,'chiaro',0,0,0,.02);prisma(B,pg,CG*np.array((.9,1))+np.array((0,.02)),.008,'antis',0,0,.25,.004)
tubi(B,[(0,YD+.24,ZB-.16),(0,YD+.47,ZB-.14)],.022,'inox',10);tubi(B,[(-.085,YD+.42,ZB-.142),(.085,YD+.42,ZB-.142)],.013,'inox',8)
rotolo(DT,(.0,YD+.268,zg+.22),((1,0,0),(0,0,-1),(0,1,0)),.11,.009,5,'cima',2)
# ---------- consolle di guida
ZC=.22;YC=YD+.86
def scocca(n,x,z,sezioni,mat,r=.041):
    """Stampato a sezioni arrotondate, con quote relative al pagliolo."""
    profili=[]
    for h,w,d,offset,raggio in sezioni:
        c=rett(w,d,min(r,raggio),6)
        profili.append([(x+a,YD+h,z+b+offset) for a,b in c])
    ar_(n,loft(profili,None,(1,1)),mat,ang=59)

scocca(B,0,ZC,[(.008,.343,.267,.016,.04),(.028,.351,.275,.016,.04),
               (.065,.342,.265,.017,.04)],'grigio')
scocca(B,0,ZC,[(.063,.327,.256,.013,.04),(.093,.311,.253,.010,.038),
               (.218,.273,.250,.014,.036),(.465,.289,.252,.007,.039),
               (.655,.333,.261,.001,.04),(.738,.334,.260,.010,.04),
               (.806,.311,.231,.031,.04),(.873,.283,.187,.055,.04)],'bianco')
box(B,(0,YD+.20,ZC+.42),(.26,.20,.16),'bianco',.03,2);cuscino_(B,(0,YD+.425,ZC+.42),(.25,.15,.035),'cuscino',AX,None,.3,.3,30,10)       # sedile davanti alla consolle
pd=Piano((0,YC+.03,ZC-.14),(-1,0,0),(0,math.cos(.58),math.sin(.58)))
prisma('con',pd,rett(.330,.166,.032,5),.045,'grigio',0,0,-.038,.014)
prisma('con',pd,rett(.305,.142,.017,4),.004,'nero',0,0,.008,.0015)
prisma('con',pd,rett(.321,.020,.013,4),.047,'nero',0,.148,-.021,.008)
cornicetta('con',pd,-.105,.005,.118,.080,.136,.098,.016,'nero',.012,.010,.004,.005);SCH.append([pd.p(-.105,.005,.0232),pd.X,pd.Y,.118,.080])
for x in(.085,.205):strum('con',pd,x,.062,.046,None,z=.012);SCH.append([pd.p(x,.062,.0193),pd.X,pd.Y,.0446,.0446,1])
piastra('con',pd,.145,-.055,.105,.038,'vhf|VHF 1|16',.012,'qual',.012,1300,.005)
for i,x in enumerate((-.24,-.20,-.16,-.12,-.08)):tasto('con',pd,x,-.112,.014,.010,.006,'nero' if i%2 else 'grigio',None,'qual',.012)
pf=Piano((0,YD+.62,ZC-.262),(-1,0,0),(0,1,0))                    # faccia di poppa della consolle
piastra('con',pf,-.215,.05,.085,.030,'t|ARRESTO MOTORI|b|r',.004,'qua',0,1300,.004);torn('con',[(.016,0),(.016,.012),(.022,.014),(.022,.028),(.012,.032),(0,.032)],'rosso',pf.p(-.215,-.02,0),pf.A,14,45,(0,0))
spirale(DT,[pf.p(-.215,-.03,.034),pf.p(-.225,-.14,.06),pf.p(-.18,-.25,.05)],.011,.0032,16,'rosso')
piastra('con',pf,.20,.02,.10,.05,'t|SOCCORSO DEL CORVO/G-02 STERNA|b|#0b3c48',.004,'qua',0,1300,.005)
box('con',pf.p(0,-.30,.035),(.26,.035,.035),'bianco',.012,2,pf.A);maniglione(B,Piano((0,YC+.02,ZC-.262),(0,.87,.5),(1,0,0)),0,0,.20,.05,.011,'inox')      # poggiapiedi e tientibene
# volante, manetta
VOL=[0,YD+.66,ZC-.335];AV=((1,0,0),(0,math.cos(.42),math.sin(.42)),(0,-math.sin(.42),math.cos(.42)))   # asse verso prua, appena in giu': il volante guarda chi governa
tubi(B,[np.array(VOL)+np.array(AV[2])*.02,np.array(VOL)+np.array(AV[2])*.10],.020,'nero',10);m='vol'
anello(m,.165,.0145,'crosta',(0,0,0),((1,0,0),(0,1,0),(0,0,1)),48,10)
for a in(PI/2,PI/2+2*PI/3,PI/2-2*PI/3):
    x,y=math.cos(a),math.sin(a);tubi(m,[(x*.03,y*.03,.016),(x*.10,y*.10,.012),(x*.162,y*.162,.0)],.0075,'inox',7,8)
torn(m,[(0,-.004),(.034,-.004),(.040,.002),(.040,.030)],'nero',(0,0,0),None,18,45,(0,0))
MAN=[-.375,YC-.10,ZC-.12];box(B,(MAN[0]+.022,MAN[1]-.02,MAN[2]),(.022,.055,.07),'nero',.012,2);m='man'
for x in(-.02,.02):tubi(m,[(x,0,0),(x,.10,.0),(x,.135,.0)],[.008,.008,.011],'inox',8);torn(m,[(.017,-.017),(.019,0),(.017,.017)],'nero',(x,.148,0),VX,10,50)
torn(m,[(.030,-.035),(.030,.035)],'nero',(0,0,0),VX,14,50)
# parabrezza avvolgente e tientibene d'acciaio
ang_=np.linspace(-1.25,1.25,21);hh=np.linspace(0,1,7);PVt=np.array([[(math.sin(a)*(.335-.03*h),YC+.02+.36*h,ZC+.05+math.cos(a)*(.24-.03*h)-.16*h) for h in hh] for a in ang_])
ar_('vtr',volta(maglia(PVt,sc=1.),(0,.2,1)),'vetro',ang=60)
tubi(B,[PVt[i,-1]+np.array((0,.012,0)) for i in range(21)],.012,'inox',8,30);tubi(B,[PVt[i,0] for i in range(21)],.010,'nero',6,30)
for i in(0,20):tubi(B,[PVt[i,-1]+np.array((0,.012,0)),PVt[i,3],PVt[i,0]+np.array((0,-.02,0))],.011,'inox',8,10)
# fanali di via sui fianchi della consolle, estintore, zaino del pronto soccorso
for s,c in((1,'rosso'),(-1,'verde')):box(B,(s*.345,YC-.10,ZC+.12),(.014,.030,.040),'nero',.006);box(B,(s*.357,YC-.10,ZC+.12),(.006,.020,.028),c,.004)
estintore('con',(.185,YD+.04,-.50),.30,.045,'rosso',(0,1,0),(1,0,0));borsa('con',Piano((-.60,YD+.012,ZP+.30),(-1,0,0),(0,0,1)),0,0,.17,.13,.045,'rosso','croce')
# sedile in sella per chi governa, due per l'equipaggio
SED=[]
def sella(x,z,l=.30):
    scocca(B,x,z,[(.010,.149,l*.70,-.012,.03),(.026,.154,l*.70,-.012,.03),
                  (.055,.145,l*.67,-.013,.028)],'grigio')
    scocca(B,x,z,[(.050,.136,l*.63,-.014,.038),(.083,.121,l*.59,-.009,.034),
                  (.183,.098,l*.52,.019,.036),(.318,.108,l*.57,.025,.038),
                  (.455,.141,l*.74,.016,.044),(.502,.148,l*.80,.005,.044)],'bianco',r=.044)
    f=lambda a,b:.012*(1-np.abs(a)**3)+.03*np.clip(-b-.55,0,1)
    cuscino_(B,(x,YD+.535,z),(.155,l,.045),'cuscino',AX,f,.35,.32,34,12)
    # Schienale avvolgente su due montanti corti con sedi integrate.
    for s in (-1,1):
        tubi(B,[(x+s*.108,YD+.463,z-l*.70),(x+s*.127,YD+.548,z-l*.91),
                 (x+s*.132,YD+.685,z-l-.040)],.014,'inox',10,16)
        tubi(B,[(x+s*.119,YD+.314,z+l*.25),(x+s*.154,YD+.322,z+l*.21),
                 (x+s*.157,YD+.319,z-l*.21),(x+s*.115,YD+.305,z-l*.25)],.010,'inox',8,18)
    cuscino_(B,(x,YD+.693,z-l-.030),(.149,.111,.030),'grigio',rx(-.18),None,.44,.36,30,12)
    cuscino_(B,(x,YD+.691,z-l+.005),(.136,.102,.033),'cuscino',rx(-.18),None,.44,.36,30,12)
    SED.append([x,round(YD+.58,3),z])
sella(0,-.58);sella(.34,-1.42,.27);sella(-.34,-1.42,.27)
# ---------- roll-bar di poppa: arco d'acciaio con fanale, lampeggiante, antenne, faro e sacco di raddrizzamento
ZA=ZP+.42;xa=min(.95,xpav(ZA)-.05);ya=YD;YA=YD+1.72;AR=[(xa,ya,ZA+.06),(xa-.02,ya+1.0,ZA-.08),(xa-.21,ya+1.62,ZA-.16),(0,YA,ZA-.16),(-xa+.21,ya+1.62,ZA-.16),(-xa+.02,ya+1.0,ZA-.08),(-xa,ya,ZA+.06)]
tubi(B,AR,.024,'inox',10,60)
for s in(1,-1):
    tubi(B,[(s*(xa-.02),ya+1.0,ZA-.08),(s*xa,ya+.02,ZA+.66)],.017,'inox',8);torn(B,[(.050,0),(.050,.008),(.030,.014)],'inox',(s*xa,ya+.008,ZA+.06),SU_,14,40,(0,0));torn(B,[(.040,0),(.040,.008),(.024,.014)],'inox',(s*xa,ya+.008,ZA+.66),SU_,12,40,(0,0))
    box(B,(s*.26,YA+.03,ZA-.16),(.05,.006,.045),'inox',.003)
box(B,(0,YA+.028,ZA-.16),(.17,.006,.06),'inox',.003)
torn(B,[(.085,0),(.085,.05),(.07,.085),(.03,.10),(0,.10)],'bianco',(0,YA+.034,ZA-.16),SU_,22,45,(0,0))                   # antenna del radar
LAMP=[.26,round(YA+.115,3),round(ZA-.16,3)];torn(B,[(.028,0),(.028,.022),(.036,.026),(.036,.072),(.022,.082),(0,.082)],'lente',(LAMP[0],YA+.036,ZA-.16),SU_,14,45,(0,0))
FAN=[-.26,round(YA+.10,3),round(ZA-.16,3)];torn(B,[(.020,0),(.020,.03),(.026,.034),(.026,.066),(0,.07)],'luce',(FAN[0],YA+.036,ZA-.16),SU_,12,45,(0,0))
ANT=[round(xa-.19,3),round(ya+1.60,3),round(ZA-.16,3)];torn(B,[(.016,0),(.016,.05),(.008,.06)],'nero',ANT,SU_,10,45,(0,0));tubi('ant',[(0,0,0),(0,.75,0),(0,1.55,0)],[.0045,.0035,.002],'nero',6)
FAR=[round(-(xa-.24),3),round(ya+1.50,3),round(ZA+.0,3)];tubi(B,[(FAR[0],ya+1.60,ZA-.15),(FAR[0],FAR[1]+.03,ZA-.05),(FAR[0],FAR[1],ZA-.02)],.012,'inox',8,10)
m='far';torn(m,[(.045,-.07),(.062,-.05),(.068,.03),(.060,.045)],'nero',(0,0,0),None,20,45,(1,0));torn(m,[(.058,.036),(.058,.044),(0,.046)],'lente',(0,0,0),None,20,45,(0,0));tubi(m,[(-.07,0,-.01),(-.07,-.05,-.01),(.07,-.05,-.01),(.07,0,-.01)],.007,'inox',6,12)
ar_(B,tra(lathe([(0,-.50),(.085,-.49),(.105,-.42),(.105,.42),(.085,.49),(0,.50)],18),(0,YA-.135,ZA-.19),*VX),'telo',ang=60)                                   # sacco arrotolato
for x in(-.30,0,.30):anello(DT,.107,.007,'cinghia',(x,YA-.135,ZA-.19),((0,0,1),(0,1,0),(1,0,0)),20,5);tubi(DT,[(x,YA-.03,ZA-.19),(x,YA+.0,ZA-.165)],.008,'cinghia',6)
# salvagente anulare sul tirante di sinistra, mezzo marinaio lungo il tubolare di dritta
cs=np.array((xa-.10,ya+.52,ZA+.30));X_=nor((0,.55,-.84));Y_=nor((0,.84,.55));anello(DT,.25,.055,'arancio',cs,(X_,Y_,np.array((1.,0,0))),30,10)
for a in range(4):q=a*PI/2+.4;torn(DT,[(.058,-.05),(.058,.05)],'bianco',cs+(X_*math.cos(q)+Y_*math.sin(q))*.25,verso(-X_*math.sin(q)+Y_*math.cos(q)),12,60,(0,0))
i=int(np.argmin(np.abs(sa-(LT-2.6))));j=int(np.argmin(np.abs(sa-(LT-4.3))));tubi(DT,[sul(i,2.55,.02),sul(j,2.55,.02)],.013,'allu',8);o=sul(j,2.55,.02);tubi(DT,[o,o+np.array((0,.0,.06)),o+np.array((.05,.03,.10)),o+np.array((.06,.0,.04))],.006,'inox',6,10)
# I motori ruotano intorno ai perni originali. Le selle restano sullo specchio.
MOT=[[.34,YT,round(ZP-.085,3)],[-.34,YT,round(ZP-.085,3)]]
m='mot'
from scipy.interpolate import PchipInterpolator

def profilo_sezioni(sezioni, n=48, esponente=.70):
    """Genera sezioni trasversali da quota, semilarghezza e limiti longitudinali."""
    profilo=np.asarray(sezioni,float)
    forma=PchipInterpolator(profilo[:,0],profilo[:,1:],axis=0)
    def superficie(y,a):
        w,davanti,dietro=np.moveaxis(forma(y),-1,0)
        c,s=np.cos(a),np.sin(a)
        return np.stack((w*np.sign(c)*abs(c)**esponente,
                         np.broadcast_to(y,np.broadcast(y,a).shape),
                         (davanti+dietro)/2+(davanti-dietro)/2*np.sign(s)*abs(s)**esponente),axis=-1)
    return superficie,np.linspace(0,2*PI,n,endpoint=False)

# Calandra monoscocca: naso largo, coda stretta e di baglio inclinato.
calandra,angoli=profilo_sezioni([
    (.092,.136,.139,-.308),(.122,.182,.183,-.370),(.163,.195,.205,-.408),
    (.217,.204,.221,-.451),(.290,.209,.223,-.469),(.403,.201,.210,-.444),
    (.483,.184,.177,-.394),(.531,.149,.124,-.327),(.557,.089,.056,-.252),
    (.566,.022,-.043,-.119)])
def guscio(y,a):
    p=calandra(y,a)
    # I due fianchi convergono nella parte posteriore.
    p[...,0]*=1-.19*sst(-.14,-.43,p[...,2])
    return p

def fascia_calandra(y0,y1,mat,passo,cap=(0,0),rientro=0.):
    y=np.linspace(y0,y1,passo)
    sezione=guscio(y[:,None],angoli)
    sezione[...,0]*=1-rientro
    sezione[...,2]=-.12+(sezione[...,2]+.12)*(1-rientro)
    ar_(m,loft(sezione,None,cap),mat,ang=72)

fascia_calandra(.092,.210,'nero',11,(1,0))
fascia_calandra(.210,.219,'gomma',3)
fascia_calandra(.219,.489,'petrolio',24)
fascia_calandra(.489,.493,'allu',3)
fascia_calandra(.493,.566,'petrolio',14,(0,1))
# Prese d'aria sagomate sui due quarti posteriori, con lamelle sulla pelle.
for a0 in (4.02,5.40):
    def feritoia(a,b,spessore):
        a,b=np.broadcast_arrays(a,b)
        p=guscio(.397+b,a0+a)
        p[...,0]+=np.cos(a0+a)*spessore
        p[...,2]+=np.sin(a0+a)*spessore
        return p
    for j in range(5):
        h=.034-j*.018
        x=.275-.019*j
        griglia_aria=np.array([feritoia(np.linspace(-x,x,19),h+d,.0025) for d in (-.005,.005)])
        ar_(m,volta(maglia(griglia_aria),(math.cos(a0),0,math.sin(a0))),'scuro',ang=70)
    for h in (.050,-.054):
        x=.275 if h>0 else .19
        tubi(m,feritoia(np.linspace(-x,x,18),h,.002),.0035,'grigio',6)
# Serratura incassata sul bordo inferiore.
q=Piano((0,.241,-.454),(-1,0,0),(0,1,0))
prisma(m,q,rett(.053,.018,.013,4),.010,'nero',0,0,0,.002)
prisma(m,q,rett(.031,.006,.004,3),.007,'allu',0,-.002,.010,.001)

# Gamba carenata e riduttore a siluro. Le quote si raccordano alla calandra e
# all'asse dell'elica, con una piastra anticavitazione passante.
gamba,angoli_gamba=profilo_sezioni([
    (-.958,.043,.071,-.194),(-.895,.049,.097,-.227),(-.775,.063,.133,-.223),
    (-.679,.064,.149,-.221),(-.516,.074,.148,-.244),(-.324,.092,.146,-.267),
    (-.175,.113,.154,-.290),(-.028,.138,.176,-.319),(.112,.147,.175,-.312),
    (.148,.158,.164,-.310)],40,.91)
for y0,y1,mat,cap in ((-.958,-.757,'grigio',(1,0)),(-.757,-.748,'allu',(0,0)),
                     (-.748,.148,'nero',(0,1))):
    ar_(m,loft(gamba(np.linspace(y0,y1,19)[:,None],angoli_gamba),None,cap),mat,ang=67)
piatto(m,arro([(-.33,-.073),(-.265,-.127),(-.15,-.146),(.11,-.115),(.17,-.057),
                (.17,.057),(.11,.115),(-.15,.146),(-.265,.127),(-.33,.073)],3,.20),
       (0,-.748,0),(0,0,1),(1,0,0),.017,'grigio',.006)
piatto(m,arro([(-.25,-.07),(-.18,-.099),(.106,-.077),(.15,0),(.106,.077),(-.18,.099)],3,.18),
       (0,-.562,0),(0,0,1),(1,0,0),.012,'nero',.004)
torn(m,[(.013,-.273),(.048,-.264),(.063,-.216),(.064,-.09),(.062,.025),
        (.046,.117),(.026,.173),(.005,.202)],'grigio',(0,-.94,0),None,36,65)
piatto(m,arro([(.087,-.955),(-.165,-.950),(-.232,-1.177),(-.188,-1.198),
               (-.119,-1.17),(-.013,-1.004)],3,.17),
       (0,0,0),(0,0,1),(0,1,0),.023,'grigio',.007)
for s in (-1,1):
    for j in range(4):
        y=-.842-j*.017
        # Cavità di presa acqua orientate lungo il piede.
        p=gamba(y,0 if s==1 else PI)
        box(m,(p[0],y,p[2]+.006),(.003,.004,.024),'scuro',.002,1)
    tubi(m,[(s*.067,-.24,.104),(s*.070,-.14,.122),(s*.073,-.049,.139)],.016,'inox',10)
    torn(m,[(.027,0),(.027,.104),(.020,.120)],'grigio',(s*.067,-.267,.101),verso((s*.024,1,.17)),16)
for x,y,z in MOT:
    box(B,(x,YT-.104,ZP-.012),(.136,.129,.014),'grigio',.013,3)
    for s in (-1,1):
        a=x+s*.109
        piatto(B,arro([(0,YT+.042),(-.17,YT+.054),(-.216,YT+.008),
                       (-.163,YT-.19),(-.013,YT-.215)],3,.17),(a,0,ZP),
                (0,0,1),(0,1,0),.028,'allu',.007)
        for h in (-.041,-.149):
            bullone(DT,(a,YT+h,ZP-.034),verso((0,0,-1)),.013,.011)
    tubi(DT,[(x+.124,YT+.04,ZP+.137),(x+.125,YT+.14,ZP+.12),
             (x+.09,YT+.19,ZP+.00),(x+.086,YT+.13,ZP-.041)],.017,'gomma',10,24)
    torn(DT,[(.029,0),(.029,.012),(.021,.017)],'grigio',(x+.124,YT+.04,ZP+.136),SU_,16)
# Elica a tre pale svergolate, montata sul pezzo mobile già letto dal gioco.
ELI=[0,-.94,-.295]
n='eli'
for i in range(3):
    a=i*2*PI/3
    raggio=np.array((math.cos(a),math.sin(a),0))
    tangente=np.array((-math.sin(a),math.cos(a),0))
    asse=np.array((0,0,1))
    sezioni=[]
    for r,l,t,s in ((.029,.048,1.18,0),(.056,.076,1.0,.008),(.09,.101,.81,.018),
                    (.117,.096,.69,.026),(.138,.067,.57,.033),(.151,.035,.50,.037),
                    (.157,.007,.47,.038)):
        sezione=[]
        for u in np.linspace(0,2*PI,18,endpoint=False):
            c=.5*l*math.cos(u)
            h=(.0045*(1-.5*r/.157))*math.sin(u)
            sezione.append(raggio*r+tangente*(s+c*math.cos(t)-h*math.sin(t))
                           +asse*(c*math.sin(t)+h*math.cos(t)))
        sezioni.append(sezione)
    ar_(n,loft(sezioni,None,(1,1)),'inox',ang=76)
torn(n,[(.052,.038),(.053,.025),(.045,-.012),(.042,-.056),(.031,-.072),
        (.030,-.081),(.017,-.089)],'inox',seg=30,ang=60)
torn(n,[(.018,-.089),(.018,-.097),(.013,-.100)],'grigio',seg=8)

# ---------- scritte sui tubolari e sulla consolle
def tub_(s0,phi0,lato):   # superficie del tubolare per stampa(): a lungo il tubo verso destra di chi guarda, b in su
    def f(a,b):
        sx=s0+a if lato>0 else LT-s0-a;i=int(np.clip(np.searchsorted(sa,sx),1,NA-1));u=(sx-sa[i-1])/max(sa[i]-sa[i-1],1e-9);c=AS[i-1]*(1-u)+AS[i]*u;fu=nor(FU[i-1]*(1-u)+FU[i]*u);ph=phi0+b/RT;N_=fu*math.cos(ph)+SU*math.sin(ph);return c+N_*(RT+.006),N_
    return f
# lato>0: fianco di sinistra (x>0), chi guarda da fuori ha la prua a sinistra: la scritta corre verso poppa, cioe' verso l'inizio del tubo
for lato in(1,-1):
    def gira(f,lato=lato):return (lambda a,b:f(-a,b)) if lato>0 else f
    stampa(gira(tub_(2.45,.58,lato)),.95,.125,'st|SOCCORSO|#f3f2ec',30,6,520);stampa(gira(tub_(4.45,.60,lato)),.26,.10,'st|G-02|#f3f2ec',10,5,620);stampa(gira(tub_(1.02,.58,lato)),.11,.11,'stE',6,6,640)
for s in(1,-1):
    pl=Piano((s*.314,YD+.591,ZC),(0,0,-s),(0,1,0));stampa(piana_(pl,0,0,.003),.084,.062,'stE',1,1,700)
# Bandelle termosaldate, con la stessa inclinazione su entrambe le murate
for lato in (-1,1):
    for centro,larghezza,col in [(1.02,.198,'petrolio'),(3.66,.102,'bianco'),(3.87,.052,'bianco'),(4.44,.45,'petrolio'),(5.04,.062,'bianco'),(6.43,.31,'grigio')]:
        def fascia(u,a):
            d=centro+u-.134*(a-.60)
            i=np.interp(d if lato==1 else LT-d,sa,np.arange(NA))
            j=int(i)
            return sul(j,a,.003)*(1-i+j)+sul(j+1,a,.003)*(i-j)
        S=np.array([[fascia(u,a) for a in np.linspace(.09,2.52,16)] for u in np.linspace(-larghezza,larghezza,max(3,int(larghezza*38)))])
        ar_(B,volta(maglia(S),S[len(S)//2,8]-AS[np.argmin(abs(sa-(centro if lato==1 else LT-centro)))]),col,ang=70)
    for z in (-1.9,-.35,1.14):
        # bordi dei tappeti di passaggio
        x=lato*.58
        box(DT,(x,YD+.011,z),(.145,.004,.60),'antis',.003,1)
        for dx in (-.11,.11):
            tubi(DT,[(x+dx,YD+.015,z-.53),(x+dx,YD+.015,z+.53)],.003,'grigio',5)
# stivaggio stagno a poppa
z=-2.77
box(DT,(0,.453,z),(.365,.145,.22),'petrolio',.036,3)
box(DT,(0,.568,z),(.372,.014,.225),'gomma',.010)
box(DT,(0,.612,z),(.374,.036,.225),'arancio',.027,3)
for x in (-.255,.255):
    box(DT,(x,.65,z),(.024,.005,.208),'cinghia',.004)
    for s in (-1,1):
        box(DT,(x,.498,z+s*.224),(.024,.14,.006),'cinghia',.004)
        box(DT,(x,.56,z+s*.234),(.034,.033,.009),'inox',.005)
        box(DT,(x,.56,z+s*.244),(.022,.02,.004),'nero',.002)
stampa(piana_(Piano((0,.650,z),(-1,0,0),(0,0,1)),0,0,.001),.18,.047,'st|EMERGENZA|#fff|b',ris=850)
# Mozzo, indice e viti sul volante
torn('vol',[(.032,-.005),(.032,.006),(.024,.007)],'inox',seg=24)
torn('vol',[(.021,-.007),(.023,-.004)],'petrolio',seg=20)
for a in np.arange(6)*PI/3:
    torn('vol',[(.003,-.008),(.003,-.005)],'nero',(.027*math.cos(a),.027*math.sin(a),0),None,6)
torn('vol',[(.015,-.012),(.016,0),(.015,.012)],'arancio',(0,.165,0),VX,14)
for i in range(5):
    box('con',pd.p(-.24+.04*i,-.112,.022),(.008,.002,.002),'verde' if i<2 else 'rosso',.001,1,pd.A)
Q={'bar':(.62,.12),'con':(.9,.15),'det':(.9,.10),'vtr':(.7,.3),'dec':(.6,.25),'vol':(1.,.3),'man':(1.,.4),'mot':(.94,.16),'eli':(.9,.3),'ant':(1.,.5),'far':(1.,.4)}
FO=fogli();FE=fogli(FOGE,QUAE,2048)
TUB=[[round(float(v),4) for v in AS[i]] for i in np.linspace(0,NA-1,41).astype(int)]
scrivi('gommone.json',Q,dict(yt=YT,k=[KX,KY,KZ,OY],hu=[HU[k] for k in('b0','b1','be','wd','ps','e0','e1','pf','s1','se')],pav=YD,rt=RT,tub=TUB,sch=[[rd(a) for a in q[:3]]+list(q[3:]) for q in SCH],fo=FO,fe=FE,vol=VOL,avol=[list(v) for v in AV],man=MAN,mot=MOT,eli=ELI,sed=SED,lamp=LAMP,fan=FAN,ant=ANT,far=FAR,con=[0,round(YC,3),ZC],arco=[round(xa,3),round(ya,3),round(ZA,3),round(YA,3)],poppa=round(ZP,4),prua=round(float(half[:,2].max())+RT,3)),dist=.3,mobili=())
