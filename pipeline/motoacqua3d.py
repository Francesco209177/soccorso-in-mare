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
def ytop(t,u):
    z=zs_(t);a=abs(u);sh=float(orlo(t))
    y_st=sh-.012*sst(.93,.86,a)
    y_mi=sh-.17*sst(.90,.80,a)+.39*sst(.47,.33,a)
    hh=.42*sst(.0,.50,z)*(1-.86*sst(.58,1.62,z)**1.2);y_co=sh+hh*(1-min(a/.93,1)**2.3)**.75
    w1=1-sst(-1.25,-1.02,z);w3=sst(.12,.42,z);return w1*y_st+(1-w1-w3)*y_mi+w3*y_co
TD=np.r_[np.linspace(0,.60,40 if VEL else 62,False),np.linspace(.60,.97,24 if VEL else 38,False),np.linspace(.97,1,6)];UD=np.r_[-1,-.97,np.linspace(-.93,-.76,6),np.linspace(-.70,-.52,4),np.linspace(-.47,-.33,6),np.linspace(-.27,.27,7),np.linspace(.33,.47,6),np.linspace(.52,.70,4),np.linspace(.76,.93,6),.97,1]
GD=np.array([[(u*float(ws_(t)),ytop(t,u),float(zs_(t))) for u in UD] for t in TD]);dk=Pelle(GD,sp=.01,mat='arancio')
if dk.N[:,1].sum()<0:dk.N=-dk.N;dk.T=dk.T[:,::-1]
shv=np.interp(dk.z,[float(zs_(t)) for t in TD],[float(orlo(t)) for t in TD]);dk.dipingi(np.where((dk.z>-1.0)&(dk.z<.10),dk.y-shv+.12,1.),'antis');dk.dipingi(np.where(dk.z<-1.12,np.abs(dk.x)-.40,1.),'antis');dk.esce(B,dk.gr==0)
# parabordo di gomma tutto intorno
for s in(1,-1):t=np.linspace(0,.995,70);P=fianco(t,orlo(t)-.012,s,.006);ar_(B,tubo(P,1.,10,(1,1),sez=np.array([(math.cos(a)*.020,math.sin(a)*.034) for a in np.linspace(0,2*PI,10,False)]),su=(0,1,0)),'gomma',ang=70)
torn(DT,[(.022,0),(.022,.010),(.012,.014)],'inox',(0,.31,1.705),((1,0,0),(0,.4,-.92),(0,.92,.4)),12);anello(DT,.024,.006,'inox',(0,.33,1.735),((0,0,1),(0,1,0),(1,0,0)),14,5)
# sella lunga a due posti con lo scalino, maniglione dietro
def fs(a,b):return .020*(1-np.abs(a)**2.5)+.035*sst(-.05,-.35,b)+.02*sst(.7,1.,b)
cuscino_(B,(0,.585,-.42),(.185,.66,.055),'cuscino',AX,fs,.36,.42,40,16)
tubi(B,[(-.17,.52,-1.00),(-.19,.58,-1.15),(-.12,.69,-1.19),(.12,.69,-1.19),(.19,.58,-1.15),(.17,.52,-1.00)],.014,'inox',8,26)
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
FAR=[0,.60,1.34];torn(B,[(.060,-.02),(.066,0),(.060,.012),(0,.014)],'lente',FAR,((1,0,0),(0,.93,-.36),(0,.36,.93)),18,45,(0,0));torn(B,[(.074,-.03),(.078,0),(.070,.012)],'nero',FAR,((1,0,0),(0,.93,-.36),(0,.36,.93)),18,45,(0,0))
for s,c in((1,'rosso'),(-1,'verde')):box(B,(s*.235,.70,.93),(.008,.018,.035),c,.004)
LAMP=[-.33,1.33,-1.52];tubi(B,[(LAMP[0],.33,-1.52),(LAMP[0],1.24,-1.52)],.011,'inox',8);torn(B,[(.022,0),(.022,.015),(.030,.019),(.030,.065),(.018,.075),(0,.075)],'lente',(LAMP[0],1.25,-1.52),SU_,14,45,(0,0));torn(B,[(.030,0),(.030,.006),(.014,.012)],'inox',(LAMP[0],.335,-1.52),SU_,12,40,(0,0))
for s in(-1,1):tubi(B,[(s*.20,.70,.74),(s*.30,.80,.70)],.008,'nero',7);cuscino_(B,(s*.325,.83,.69),(.050,.032,.012),'nero',((1,0,0),(0,1,0),(0,0,1)),None,.4,.4,18,6)
# gavone davanti: chiusura e cerniere; tappo della benzina; bocchette
box(DT,(0,.855,.98),(.035,.010,.02),'nero',.005);tubi(DT,[(-.24,.63,.70),(-.20,.74,.96),(-.12,.74,1.18),(0,.70,1.30),(.12,.74,1.18),(.20,.74,.96),(.24,.63,.70)],.0045,'giunto',5,40)
torn(DT,[(.034,0),(.034,.010),(.026,.016),(0,.016)],'nero',(.13,.905,.30),SU_,14,45,(0,0))
# ---------- scritte sulle fiancate
def lato_(z0,y0,s):
    def f(a,b):
        z=z0-s*a;y=y0+b;P=fianco(tz(z,y),y,s,.003);P1=fianco(tz(z+.01,y),y,s,.003);P2=fianco(tz(z,y+.01),y+.01,s,.003);N_=nor(np.cross(P1-P,P2-P));return P,(N_ if N_[0]*s>0 else -N_)
    return f
for s in(1,-1):
    stampa(lato_(-.30,.185,s),.50,.070,'st|SOCCORSO|#0b3c48',16,3,620);stampa(lato_(.62,.225,s),.15,.060,'st|M-03|#dd3d0c',6,3,640);stampa(lato_(-1.20,.185,s),.075,.075,'stE',4,4,640)
# ---------- barella galleggiante a rimorchio: l'origine e' l'attacco a poppa
ZS0,ZS1,WS=-.16,-1.94,.53;YS=-.19
def fb(a,b):return -.012*(np.abs(a)**3)+.075*sst(.62,1.,b)**1.6
cuscino_(SL,(0,YS,(ZS0+ZS1)/2),(WS,(ZS0-ZS1)/2,.060),'giallo',AX,fb,.22,.30,44,14)
cuscino_(SL,(0,YS+.058,(ZS0+ZS1)/2-.06),(WS-.10,(ZS0-ZS1)/2-.16,.012),'antis',AX,lambda a,b:-.012*(np.abs(a)**3),.2,.25,36,6)
for s in(-1,1):
    for z in(-.50,-.90,-1.30,-1.70):tubi(SL,[(s*(WS-.07),YS+.05,z+.11),(s*(WS-.05),YS+.105,z+.06),(s*(WS-.05),YS+.105,z-.06),(s*(WS-.07),YS+.05,z-.11)],.011,'cinghia',7,14)
    tubi(SL,[(s*.30,.0,.04),(s*.30,-.03,-.05),(s*.27,YS+.07,ZS0-.10)],.010,'cinghia',7,12);torn(SL,[(.022,-.004),(.022,.004)],'inox',(s*.30,.0,.03),VX,10,50)
for x in(-.26,0,.26):tubi(SL,[(x-.09,YS+.085,ZS0-.26),(x-.06,YS+.14,ZS0-.24),(x+.06,YS+.14,ZS0-.24),(x+.09,YS+.085,ZS0-.26)],.011,'cinghia',7,14)
for s in(-1,1):box(SL,(s*(WS-.012),YS,(ZS0+ZS1)/2-.1),(.012,.03,.62),'nero',.01)
pS=Piano((0,YS+.0705,-1.55),(-1,0,0),(0,0,1));stampa(piana_(pS,0,0,.001),.26,.055,'st|SOCCORSO|#f3f2ec',1,1,640)
Q={'bar':(.62,.12),'det':(.9,.12),'dec':(.6,.25),'man':(1.,.4),'sli':(.8,.2)}
FO=fogli();FE=fogli(FOGE,QUAE,2048)
scrivi('motoacqua.json',Q,dict(k=[KX,KY,KZ,OY],hu=[HU[k] for k in('b0','b1','be','wd','ps','e0','e1','pf','s1','se')],sch=[[rd(a) for a in q[:3]]+list(q[3:]) for q in SCH],fo=FO,fe=FE,man=[0,YM,ZM],aman=[list(v) for v in AM],far=FAR,lamp=LAMP,sli=[0,.23,round(ZP-.012,3)],sella=[0,.655,-.42],slit=[YS+.07,ZS0,ZS1,WS],poppa=round(ZP,4)),dist=.3,mobili=())
