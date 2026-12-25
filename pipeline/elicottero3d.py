"""L'elicottero di soccorso «Albatro»: bimotore medio di 13 metri, cinque pale, verricello a destra. Disegno inventato, tutto per formule. Scrive elicottero.json.
Origine a terra sotto l'albero del rotore: y=0 suolo, z avanti, x sinistra.
uso: python elicottero3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='bianco arancio petrolio giunto gomma nero acciaio allu grigio interno tessuto cuscino schermo tasto cinghia pala palag rosso verde lente scarico antis luce giallo telo rete plastica ottone vetro dec'.split()
exec(open(QUI+'/mezzi_kit.py').read())
F_='fus';I_='int'
# ---------- fusoliera: sezioni a superellisse. z: mezza larghezza, alto, basso, quota del punto piu' largo, pienezza sopra e sotto
ST=np.array([
 (4.66,.015,1.305,1.285,1.295,2.0,2.0),(4.62,.16,1.40,1.17,1.29,2.0,2.0),(4.50,.34,1.52,1.04,1.28,2.1,2.1),(4.28,.54,1.67,.90,1.28,2.2,2.2),(4.00,.71,1.82,.79,1.29,2.25,2.3),(3.65,.86,2.02,.71,1.31,2.25,2.5),(3.25,.97,2.26,.665,1.34,2.3,2.7),
 (2.85,1.045,2.47,.64,1.38,2.45,2.9),(2.45,1.085,2.59,.625,1.42,2.7,3.0),(1.90,1.10,2.64,.62,1.45,3.0,3.1),(.60,1.10,2.655,.62,1.46,3.1,3.1),(-1.20,1.10,2.655,.62,1.46,3.1,3.1),(-1.90,1.08,2.65,.65,1.48,3.0,3.0),
 (-2.60,.96,2.63,.80,1.58,2.7,2.7),(-3.30,.75,2.60,1.07,1.76,2.4,2.4),(-4.10,.54,2.57,1.37,1.94,2.2,2.2),(-5.10,.405,2.55,1.62,2.07,2.1,2.1),(-6.10,.325,2.54,1.79,2.16,2.05,2.05),(-7.10,.26,2.55,1.93,2.24,2.0,2.0),(-7.75,.19,2.55,2.05,2.30,2.0,2.0),(-7.95,.02,2.36,2.26,2.31,2.0,2.0)])[::-1]
S_=lambda z,k:interp(z,ST[:,0],ST[:,k])
def anelloF(z,n):
    w,t,b,c,a1,a2=[float(S_(z,k)) for k in range(1,7)];q=np.linspace(0,PI,241);sn,cs=np.sin(q),np.cos(q);e=np.where(cs<0,a2,a1);h=np.where(cs<0,c-b,t-c)
    x=w*np.abs(sn)**(2/e);y=c-(-np.sign(cs))*h*np.abs(cs)**(2/e);l=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];s=np.linspace(0,l[-1],n+1);x,y=np.interp(s,l,x),np.interp(s,l,y)  # dall'alto al basso
    return np.r_[np.c_[x,y],np.c_[-x[-2::-1],y[-2::-1]]]
def larg(z,y):  # mezza larghezza alla quota y
    w,t,b,c,a1,a2=[S_(z,k) for k in range(1,7)];h=np.where(y>c,t-c,c-b);e=np.where(y>c,a1,a2);return w*np.maximum(0,1-np.minimum(1,np.abs(y-c)/np.maximum(h,1e-6))**e)**(1/e)
nz=96 if VEL else 214;na_=36 if VEL else 58
Z=np.r_[np.linspace(4.66,4.3,int(nz*.09),False),np.linspace(4.3,-3.2,int(nz*.62),False),np.linspace(-3.2,-7.95,int(nz*.29))]
G=np.stack([np.c_[anelloF(z,na_),np.full(2*na_+1,z)] for z in Z]);p=Pelle(G,sp=.045,mat='bianco',chiusa=True)
sx=lambda:p.x[p.T].mean(1)>0
alto=lambda:p.N[p.T][:,:,1].mean(1)>.05
# ---------- livrea: sopra bianco, sotto e coda arancio, onda petrolio in mezzo
onda=lambda z:1.235+.10*sst(3.4,4.6,z)+1.55*sst(-.9,-4.0,z)-.10*np.exp(-((z-.8)/1.3)**2)
f=p.y-onda(p.z);p.dipingi(f,'arancio');p.riga(p.y-onda(p.z)-.085,.048,'petrolio')
# pannello antiriflesso nero davanti al parabrezza
p.dipingi(smax(.05,np.abs(p.x)-.50*np.clip((4.75-p.z)/.8,.3,1),3.6-p.z,p.z-4.40),'nero',alto())
# ---------- finestrini
FP=[(3.40,1.60),(2.76,2.33),(1.98,2.42),(1.90,1.58)]                                   # porta dei piloti
def parab():return smax(.07,2.74-p.z,p.z-(4.00-.34*(p.x/.75)**2),np.abs(p.x)-(.835*S_(p.z,1)-.02),.040-np.abs(p.x))
W=np.zeros(len(p.T),bool)
def finestra(fun,sel,nome,gr):
    d=p.taglia(fun(),sel(),nome);p.gr[d]=gr
VP,VD=1,2  # 1 vetro fisso, 2 vetro del portellone, 3 portellone, 4 buco
PORT=lambda:drett(p.z,p.y,.57,1.625,.86,.715,.14)
finestra(parab,alto,'par',VP)
finestra(lambda:smax(.05,1.98-p.z,p.z-2.46,.13-np.abs(p.x),np.abs(p.x)-.62),alto,'tet',VP)
for nome,s in(('S',1),('D',-1)):
    lato=lambda s=s:sx()==(s>0)
    finestra(lambda:dpoli(p.z,p.y,FP,.10),lato,'pil'+nome,VP)
    finestra(lambda:dpoli(p.z,p.y,[(4.27,1.02),(3.72,1.30),(3.50,1.01),(3.86,.84)],.06),lato,'men'+nome,VP)
    finestra(lambda:drett(p.z,p.y,-.80,1.86,.25,.285,.12),lato,'cod'+nome,VP)
    for i,c in enumerate((.98,.16)):finestra(lambda:drett(p.z,p.y,c,1.86,.30,.29,.12),lato,f'cab{i}'+nome,VD if s<0 else VP)
# portellone destro: tutto quello che sta nel suo contorno si stacca; a sinistra resta la linea
d=p.taglia(PORT(),~sx(),'portaD');p.gr[d&(p.gr==0)]=3
for q in(p.gr==0,):p.riga(PORT(),.0045,sel=sx()&(p.gr==0));
PIL=[(3.50,1.02),(3.50,1.60),(2.80,2.41),(1.84,2.50),(1.80,.90),(3.10,.84)]
p.riga(dpoli(p.z,p.y,PIL,.13),.0040,sel=p.gr==0)
# linee dei pannelli: ordinate, corrente, muso, pancia
for zc in(4.20,1.62,-1.42,-2.55,-3.62,-5.0,-6.35,-7.35):p.riga(p.z-zc,.0028,sel=(p.gr==0))
p.riga(p.y-2.20-.05*np.clip(-p.z-3,0,5),.0022,sel=(p.gr==0)&(p.z[p.T].mean(1)<-1.42))
for u,v,a,b,r in((-1.95,1.55,.30,.22,.05),(-3.0,2.0,.22,.16,.04),(-4.4,2.05,.26,.14,.04),(3.95,1.18,.16,.0,.02)):
    if b:p.riga(drett(p.z,p.y,u,v,a,b,r),.0025,sel=p.gr==0)
# griglie di sfogo in coda
for k in range(5):p.dipingi(drett(p.z,p.y,-3.02+.0*k,1.92+.036*k,.15,.009,.008),'nero',(p.gr==0))
for g,n in((0,F_),(3,'por')):p.esce(n,p.gr==g)
p.esce('vtr',p.gr==VP,mat='vetro');p.esce('vtp',p.gr==VD,mat='vetro')
# dentro: rivestimento chiaro in cabina, scuro davanti
zm=p.z[p.T].mean(1);ok=(zm>-1.72)&(zm<4.40)&((p.y[p.T].mean(1)>.80)|(zm>3.2))
p.esce(I_,(p.gr==0)&ok&(zm<=1.90),dentro=True,mat='interno');p.esce(I_,(p.gr==0)&ok&(zm>1.90),dentro=True,mat='grigio');p.esce('por',p.gr==3,dentro=True,mat='interno')
for b in p.loops:
    pz_='por' if b in('cab0D','cab1D') else F_;p.spalletta(pz_,b,'interno' if 'cab' in b or 'cod' in b else 'grigio')
    if b!='portaD':p.cornice(pz_+'#g',b,.030,.007,'gomma',passo=.05);p.cornice((pz_ if pz_=='por' else I_)+'#g',b,.028,.008,'gomma',True,passo=.06)
    else:p.cornice(F_+'#g',b,.020,.006,'gomma',passo=.05);p.spalletta('por',b,'bianco')
# ---------- scritte: ritagli di pelle rialzati di tre millimetri, uv nel foglio delle scritte (u,v 0..1)
def ritaglio(fun,s,uv):
    d=p.taglia(fun(),(sx()==(s>0))&(p.gr==0));T_=p.T[d];us,inv=np.unique(T_,return_inverse=True);P=p.P[us]+p.N[us]*.003;PZ.append(dict(n='dec',P=P,T=inv.reshape(-1,3),u=uv(P),N=p.N[us],W=None,m=np.full(len(us),MI['dec']),t=np.ones(len(us))))
def foglio(c,hu,cv_,hv,s,R_):  # rettangolo della pelle (z,y) -> riquadro del foglio
    a,b,e,g=R_;return lambda P:np.c_[a+(e-a)*(.5+(P[:,2]-c)*(-s)/(2*hu)),b+(g-b)*(.5+(P[:,1]-cv_)/(2*hv))]
for s in(1,-1):
    c,hu,cv_,hv=-4.85,1.40,2.10,.20;ritaglio(lambda:drett(p.z,p.y,c,cv_,hu,hv,.01),s,foglio(c,hu,cv_,hv,s,(0,.75,1,1)))
    c,hu,cv_,hv=-1.62,.52,1.17,.105;
    c,hu,cv_,hv=2.42,.30,1.16,.27;ritaglio(lambda:drett(p.z,p.y,c,cv_,hu,hv,.01),s,foglio(c,hu,cv_,hv,s,(0,.25,.5,.75)))
    c,hu,cv_,hv=3.62,.24,1.60,.10;
# ---------- carenatura di motori e trasmissione
CS=np.array([(2.02,.05,2.60),(1.95,.26,2.655),(1.70,.50,2.77),(1.30,.68,2.93),(.80,.79,3.10),(.30,.84,3.22),(-.40,.85,3.27),(-1.30,.84,3.24),(-2.00,.77,3.14),(-2.70,.62,2.99),(-3.40,.42,2.83),(-4.10,.25,2.70),(-4.70,.10,2.60),(-4.85,.02,2.55)])[::-1]
zc=np.linspace(2.02,-4.85,60 if VEL else 120);n=30 if VEL else 46;r=[]
for z in zc:
    w,t=float(interp(z,CS[:,0],CS[:,1])),float(interp(z,CS[:,0],CS[:,2]));q=np.linspace(-PI/2,PI/2,n+1);e=2.9;b=2.38;y=b+(t-b)*np.abs(np.cos(q))**(2/e);x=w*np.sign(np.sin(q))*np.abs(np.sin(q))**(2/e);r.append(np.c_[x,y,np.full(n+1,z)])
c=Pelle(np.array(r),sp=.16,mat='bianco');f=c.y-(onda(c.z)+.62*sst(0,-3,c.z));o2=lambda:c.y-2.60-1.05*(-2.62-c.z);c.dipingi(o2(),'arancio');c.riga(o2()-.11,.060,'petrolio')
pr=c.taglia(((c.z-1.02)/.30)**2+((c.y-2.90)/.125)**2-1,None,'pr');c.gr[pr]=1
for zz in(1.55,.42,-.62,-1.62,-2.45):c.riga(c.z-zz,.0028,sel=c.gr==0)
c.riga(np.abs(c.x)-.40,.0024,sel=(c.gr==0)&(c.y[c.T].mean(1)>2.9)&(c.z[c.T].mean(1)<1.55)&(c.z[c.T].mean(1)>-2.45))
for k in range(6):c.dipingi(drett(c.z,c.y,-.12,2.72+.045*k,.24,.012,.01),'nero',c.gr==0)
for k in range(4):c.dipingi(drett(c.z,c.y,-1.12,2.76+.05*k,.20,.013,.01),'nero',c.gr==0)
c.esce(F_,c.gr==0);c.spalletta(F_,'pr','nero');c.cornice(F_+'#g','pr',.05,.022,'bianco');c.esce(F_,c.gr==1,mat='rete');
# le prese d'aria si vedono fonde: la griglia sta all'interno
q=PZ[-1];q['P']=q['P']-q['N']*.09
# scarichi: tubi schiacciati, bruniti, con la bocca aperta
for s in(1,-1):
    C=curva([(s*.45,2.98,-1.62),(s*.62,3.01,-1.86),(s*.77,3.03,-2.08),(s*.93,3.03,-2.26)],16);a=np.arange(24)/24*2*PI;sez=np.c_[np.cos(a),np.sin(a)*.82];R_=np.interp(np.linspace(0,1,16),[0,.5,1],[.165,.155,.165])
    for k,m,cp in((1.,'scarico',0),(.90,'nero',0)):
        q=tubo(C,R_*k,24,(0,0),sez,su=(0,1,0));ar_(F_,(q[0],q[1] if k==1 else [f_[::-1] for f_ in q[1]],q[2]),m,ang=70)
    X,Y,t=assi(C,(0,1,0));o=C[-1];q=[[o+X[-1]*math.cos(b)*r_*.165+Y[-1]*math.sin(b)*r_*.165*.82 for r_ in(1.,.90)] for b in np.linspace(0,2*PI,25)];ar_(F_,maglia(np.array(q)),'scarico',ang=70);ar_(F_,maglia(np.array(q),inv=True),'scarico',ang=70)
# ---------- albero, piatto oscillante, mozzo a cinque bracci
ZM=0.;HM=3.86
torn(F_,[(.30,3.18),(.29,3.26),(.22,3.30),(.17,3.32),(.17,3.42)],'nero',(0,0,ZM),SU_,30,40,(0,0));torn(F_,[(.215,3.42),(.235,3.43),(.235,3.47),(.215,3.48),(.12,3.485)],'acciaio',(0,0,ZM),SU_,30,40,(1,0))
M_='moz'
torn(M_,[(.075,-.40),(.075,.05)],'acciaio',(0,0,0),SU_,20);torn(M_,[(.21,-.345),(.225,-.335),(.225,-.30),(.20,-.29),(.08,-.285)],'allu',(0,0,0),SU_,30);torn(M_,[(.10,-.07),(.20,-.06),(.24,-.03),(.24,.03),(.20,.06),(.13,.075),(.11,.13),(.07,.16),(.0,.165)],'grigio',(0,0,0),SU_,30)
for i in range(5):
    a=i*2*PI/5;c_,s_=math.cos(a),math.sin(a);X=np.array((c_,0,-s_));Zb=np.array((s_,0,c_));Y=np.array((0,1.,0));L=lambda r,y=0.,t=0.:X*r+Y*y+Zb*t
    # braccio, cerniera elastomerica, forcella della pala, smorzatore, asta del passo
    for t in(-.055,.055):box(M_,L(.36,.0,t),(.16,.045,.012),'acciaio',.008,2,(X,Y,Zb))
    torn(M_,[(.055,-.09),(.062,-.07),(.062,.07),(.055,.09)],'gomma',L(.30),SU_,16);torn(M_,[(.026,-.10),(.026,.10)],'acciaio',L(.46),SU_,12)
    tubi(M_,[L(.16,.05,.12),L(.30,.055,.16),L(.44,.05,.13)],.028,'gomma',10,8);tubi(M_,[L(.215,-.315,.09),L(.40,-.03,.14)],.012,'acciaio',8);torn(M_,[(.022,-.02),(.022,.02)],'ottone',L(.40,-.03,.14),verso(Zb),10)
# pala: profilo alare con svergolamento, punta a freccia. Asse x = raggio (dalla cerniera, r=0,46), z = corda (+ verso il bordo d'attacco)
def ala(cor,sp,n=11):t=np.linspace(0,1,n)**1.6;y=sp*5*(.2969*np.sqrt(t)-.126*t-.3516*t**2+.2843*t**3-.1036*t**4);s=np.r_[np.c_[t,y],np.c_[t[-2:0:-1],-y[-2:0:-1]*.72]];return np.c_[(.25-s[:,0])*cor,s[:,1]*cor]
RR=6.70;NP_=[(.0,.17,.05,.42,0),(.18,.17,.05,.42,0),(.42,.22,.036,.30,.01),(.80,.36,.040,.14,.0),(1.10,.40,.043,.12,.0),(3.0,.40,.045,.11,.0),(5.3,.40,.045,.10,.0),(5.80,.41,.045,.095,-.01),(6.02,.38,.042,.09,-.05),(6.18,.29,.030,.085,-.13),(6.24,.17,.016,.08,-.20)]
r_=[];
for x,cor,sp,tk,sw in NP_:
    a=ala(cor,tk);tw=math.radians(9-1.75*x);r_.append(np.c_[np.full(len(a),x),a[:,1]*math.cos(tw)+a[:,0]*math.sin(tw),a[:,0]*math.cos(tw)-a[:,1]*math.sin(tw)+sw])
def pezzoPala(i,j,m):ar_('pal',loft(np.array(r_[i:j+1]),None,(1 if i==0 else 0,1 if j==len(r_)-1 else 0)),m,ang=45)
pezzoPala(0,6,'pala');pezzoPala(6,7,'palag');pezzoPala(7,10,'pala')
for x in(.06,.14):torn('pal',[(.022,-.055),(.022,.055)],'acciaio',(x,0,0),SU_,10)
for x in(.62,.66):box('pal',(x,.035,0),(.008,.004,.10),'acciaio',.002,1)
# rotore di coda: quattro pale, sta a sinistra della deriva; asse x
def palaC(n,a):
    Y=np.array((0,math.cos(a),math.sin(a)));Zb=np.array((0,-math.sin(a),math.cos(a)));X=np.array((1.,0,0));L=[]
    for r,cor,tw in((.16,.09,14),(.26,.17,14),(.42,.21,12),(1.10,.21,8),(1.27,.20,7),(1.31,.14,7)):q=ala(cor,.12,8);t=math.radians(tw);L.append(np.stack([X*(b*math.cos(t)+c_*math.sin(t))+Zb*(c_*math.cos(t)-b*math.sin(t))+Y*r for c_,b in q]))
    ar_(n,loft(np.array(L[:4]),None,(1,0)),'pala',ang=45);ar_(n,loft(np.array(L[3:5]),None,(0,0)),'palag',ang=45);ar_(n,loft(np.array(L[4:]),None,(0,1)),'rosso',ang=45);tubi(n,[Y*.02,Y*.20],.032,'acciaio',8)
for i in range(4):palaC('cod',i*PI/2+(.0 if i%2==0 else .0))
torn('cod',[(.07,-.16),(.09,-.12),(.09,.05),(.06,.08),(0,.085)],'grigio',(0,0,0),VX,18);torn('cod',[(.13,-.10),(.13,-.08),(.05,-.075)],'allu',(0,0,0),VX,18)
# ---------- coda: deriva a freccia, pinna sotto, piano orizzontale, pattino
def superf(n,sez,mat,cap=(1,1)):ar_(n,loft(np.array(sez),None,cap),mat,ang=45)
def derS(y,z0,cor,sp):q=ala(cor,sp,12);return np.c_[q[:,1],np.full(len(q),y),z0+q[:,0]-.25*cor]
DE=[(2.20,-6.55,1.45,.10),(2.55,-6.72,1.28,.12),(2.95,-7.10,1.06,.13),(3.45,-7.55,.90,.13),(3.80,-7.86,.80,.12),(3.90,-7.98,.62,.10),(3.94,-8.10,.38,.06)]
superf(F_,[derS(*q) for q in DE[:3]],'arancio',(1,0));superf(F_,[derS(*q) for q in DE[2:4]],'petrolio',(0,0));superf(F_,[derS(*q) for q in DE[3:]],'arancio',(0,1))
superf(F_,[derS(*q) for q in((2.10,-6.80,.95,.09),(1.70,-7.12,.70,.10),(1.42,-7.36,.46,.10),(1.38,-7.44,.28,.06))],'arancio');tubi(F_,[(0,1.45,-7.45),(0,1.30,-7.60),(0,1.24,-7.82)],.017,'acciaio',8,10)
def pianS(x,z0,cor,sp):q=ala(cor,sp,10);return np.c_[np.full(len(q),x),2.30+q[:,1]*-1,z0+q[:,0]-.25*cor]
for s in(1,-1):
    superf(F_,[pianS(s*x,z,co,sp) for x,z,co,sp in((.12,-6.02,.66,.12),(1.15,-6.10,.60,.12),(1.48,-6.13,.56,.12))],'arancio',(1,0));superf(F_,[pianS(s*x,z,co,sp) for x,z,co,sp in((1.48,-6.13,.56,.12),(1.62,-6.16,.50,.12),(1.66,-6.20,.36,.07))],'petrolio',(0,1))
    q=ala(.62,.07,9);superf(F_,[np.c_[s*1.60+q[:,1],np.full(len(q),y),-6.22+q[:,0]*k-.25*.62-dz] for y,k,dz in((2.02,.6,.10),(2.10,.9,.02),(2.30,1.,0),(2.52,.9,.04),(2.62,.6,.14))],'arancio')
# scatola del rotore di coda
tubi(F_,[(.0,3.36,-7.95),(.12,3.36,-7.95),(.22,3.36,-7.95)],[.17,.13,.085],'arancio',16);
# ---------- gondole laterali con carrello e galleggianti
SP_=np.array([(.55,.02,.02),(.48,.16,.10),(.25,.29,.20),(-.20,.37,.28),(-.90,.40,.31),(-1.90,.40,.31),(-2.45,.34,.26),(-2.95,.20,.16),(-3.22,.05,.05),(-3.26,.01,.01)])[::-1]
for s in(1,-1):
    r=[]
    for z in np.linspace(.55,-3.26,46):
        w,h=float(interp(z,SP_[:,0],SP_[:,1])),float(interp(z,SP_[:,0],SP_[:,2]));q=np.linspace(0,2*PI,37);e=2.6;r.append(np.c_[s*1.16+w*np.sign(np.cos(q))*np.abs(np.cos(q))**(2/e),.94+.05*sst(-1.5,-3.2,z)+h*np.sign(np.sin(q))*np.abs(np.sin(q))**(2/e),np.full(37,z)])
    g=Pelle(np.array(r),mat='arancio',chiusa=True);
    for zz in(.12,-.55,-2.35):g.riga(g.z-zz,.003)
    g.riga(drett(g.z,g.y,-1.45,.66,.42,.10,.04),.003,sel=g.y[g.T].mean(1)<.8);g.dipingi(smax(.02,np.abs(g.z+.22)-.26,.98-g.y),'antis',g.N[g.T][:,:,1].mean(1)>.5);g.esce(F_,g.gr==0)
    # galleggiante ripiegato e tappo del carburante
    tubi(F_,[(s*1.50,.88,-.62),(s*1.555,.88,-.75),(s*1.555,.88,-2.05),(s*1.50,.88,-2.18)],[.05,.085,.085,.05],'grigio',12);
    for z in(-.95,-1.4,-1.85):anello(F_,.088,.006,'cinghia',(s*1.555,.88,z),((1,0,0),(0,1,0),(0,0,1)),20,6)
    # gradino sotto il portellone
    tubi(F_,[(s*1.02,.72,1.30),(s*1.24,.60,1.26),(s*1.24,.60,.62),(s*1.02,.72,.58)],.018,'acciaio',8,20);box(F_,(s*1.235,.618,.94),(.05,.006,.30),'antis',.004)
    # carrello principale: gamba, braccio, ruota (pezzo a parte: rientra)
    n='caS' if s>0 else 'caD';o=np.array((s*1.18,.0,-1.45))
    torn(n,[(.045,.42),(.050,.80)],'allu',(s*1.16,0,-1.30),SU_,14);tubi(n,[(s*1.16,.45,-1.30),(s*1.16,.34,-1.40),(s*1.17,.29,-1.46)],.036,'allu',10,8);tubi(n,[(s*1.12,.70,-1.22),(s*1.13,.44,-1.33)],.018,'acciaio',8)
    torn(n,[(.10,-.075),(.20,-.085),(.255,-.070),(.283,-.035),(.288,0),(.283,.035),(.255,.070),(.20,.085),(.10,.075)],'gomma',(s*1.28,.288,-1.46),VX,28,50,(0,0));torn(n,[(.0,-.06),(.12,-.06),(.155,-.082),(.17,-.082),(.17,.082),(.155,.082),(.12,.05),(.05,.045),(.045,.07),(0,.07)],'allu',(s*1.28,.288,-1.46),VX if s>0 else VX,20)
n='caN';torn(n,[(.040,.32),(.048,.75)],'allu',(0,0,3.10),SU_,14);tubi(n,[(0,.62,3.13),(0,.40,3.10)],.016,'acciaio',8);tubi(n,[(-.20,.215,3.04),(.20,.215,3.04)],.022,'acciaio',8);tubi(n,[(0,.34,3.10),(0,.215,3.04)],.034,'allu',10)
for s in(1,-1):torn(n,[(.06,-.05),(.15,-.058),(.195,-.045),(.213,-.018),(.215,0),(.213,.018),(.195,.045),(.15,.058),(.06,.05)],'gomma',(s*.135,.215,3.04),VX,24,50,(0,0));torn(n,[(0,-.04),(.09,-.04),(.12,-.055),(.12,.055),(.09,.04),(0,.045)],'allu',(s*.135,.215,3.04),VX,18)
box(F_,(0,.635,3.10),(.24,.012,.30),'nero',.01)
# ---------- verricello: braccio, tamburo, motore, guida del cavo; esce il gancio (pezzo «gan», origine all'occhiello)
HX,HY,HZ=-1.52,2.60,.60
tubi(F_,[(-.70,2.92,.78),(-1.05,2.98,.72),(-1.38,2.95,.62)],[.055,.05,.045],'allu',12,12);tubi(F_,[(-.74,2.78,.30),(-1.10,2.86,.46),(-1.38,2.90,.58)],[.04,.035,.035],'allu',10,12);box(F_,(-.74,2.90,.56),(.03,.09,.32),'allu',.01)
torn(F_,[(.0,-.27),(.10,-.27),(.125,-.24),(.125,.10),(.145,.11),(.145,.24),(.12,.27),(0,.27)],'bianco',(-1.42,2.86,.56),((1,0,0),(0,1,0),(0,0,1)),26,35);torn(F_,[(.128,-.12),(.132,-.115),(.132,-.06),(.128,-.055)],'arancio',(-1.42,2.86,.56),((1,0,0),(0,1,0),(0,0,1)),26,35,(0,0))
box(F_,(HX,HY+.12,HZ),(.055,.085,.075),'grigio',.02);torn(F_,[(.022,0),(.034,.012),(.034,.05),(.022,.06)],'acciaio',(HX,HY-.01,HZ),SU_,16);tubi(F_,[(-1.30,2.90,.76),(-1.02,2.80,.95),(-.80,2.72,1.0)],.012,'gomma',8,12)
n='gan';torn(n,[(.0,.12),(.016,.12),(.022,.10),(.022,.02),(.05,.0),(.055,-.03),(.05,-.06),(.02,-.075)],'arancio',(0,0,0),SU_,16);tubi(n,[(0,-.07,0),(.0,-.10,0),(.035,-.135,0),(.035,-.18,0),(0,-.212,0),(-.035,-.18,0),(-.030,-.15,0)],[.011,.012,.013,.014,.014,.012,.008],'acciaio',10,26)
# ---------- esterno: antenne, tagliacavi, pitot, tergicristalli, luci, maniglie, telecamera, faro
def lama(o,h,co,mat='nero',inc=.25,A=(0,1,0),spa=.018):A=nor(A);X=np.array((0,0,1.));Y=nor(np.cross(X,A));ar_(F_,loft(np.array([np.stack([np.asarray(o)+A*h*t+X*(a*co*k-inc*h*t)+Y*b*k for a,b in((.5,0),(.2,spa/2),(-.3,spa/2),(-.5,0),(-.3,-spa/2),(.2,-spa/2))]) for t,k in((0,1),(.7,.75),(1,.45))]),None,(0,1)),mat,ang=40)
lama((0,2.62,1.92+.1),.30,.16,'bianco');lama((.0,.63,1.2),.26,.15,'nero',.25,(0,-1,0));lama((.0,.63,-.9),.22,.13,'nero',.25,(0,-1,0));lama((0,2.56,-5.4),.28,.15,'nero');torn(F_,[(.09,0),(.088,.02),(.06,.045),(0,.055)],'bianco',(0,2.545,-4.95),SU_,20);torn(F_,[(.075,0),(.072,.018),(.045,.035),(0,.042)],'bianco',(.22,2.60,2.05),SU_,18)
tubi(F_,[(.05,2.50,-4.4),(.05,2.78,-4.65),(.0,3.05,-6.9)],.0035,'nero',5,14)
piatto(F_,[(3.02,2.42),(3.12,2.36),(3.02,2.80),(2.90,2.86),(2.86,2.60),(2.74,2.50)],(0,0,0),(0,0,1),(0,1,0),.012,'nero',.003);piatto(F_,[(3.95,.80),(3.70,.72),(3.76,.40),(3.88,.36),(3.92,.56)],(.0,.0,.0),(0,0,1),(0,1,0),.012,'nero',.003)
for s in(1,-1):
    tubi(F_,[(s*.40,1.60,4.33),(s*.43,1.66,4.42),(s*.43,1.665,4.66)],[.012,.011,.009],'acciaio',8,12)
    # maniglie incassate
    for z,y,k in((1.96,1.42,1),(-.10,1.46,1) if s>0 else (1.96,1.42,0)):
        if k:x=float(larg(z,y));box(F_,(s*(x+.004),y,z),(.006,.022,.06),'nero',.004);tubi(F_,[(s*(x+.008),y,z-.045),(s*(x+.022),y,z-.03),(s*(x+.022),y,z+.03),(s*(x+.008),y,z+.045)],.006,'acciaio',6,10)
    # binario del portellone
    P=[(s*(float(larg(z,2.40))+.012),2.40,z) for z in np.linspace(1.42,-2.15,30)];tubi(F_,P,.012,'grigio',6)
    P=[(s*(float(larg(z,.90))+.010),.90,z) for z in np.linspace(1.42,-1.75 if s<0 else .0,24)];tubi(F_,P,.010,'grigio',6)
    # luci di via sulle gondole
    torn(F_,[(.045,0),(.045,.02),(.035,.045),(.015,.058),(0,.060)],'rosso' if s>0 else 'verde',(s*1.52,.98,-.18),verso((s,0.2,.5)),16)
x=float(larg(1.96,1.42));box('por',(-(float(larg(1.22,1.42))+.004),1.42,1.22),(.006,.022,.06),'nero',.004);tubi('por',[(-(float(larg(1.2,1.42))+.008),1.42,1.17),(-(float(larg(1.2,1.42))+.024),1.42,1.19),(-(float(larg(1.2,1.42))+.024),1.42,1.25),(-(float(larg(1.2,1.42))+.008),1.42,1.27)],.006,'acciaio',6,10)
torn(F_,[(.040,0),(.040,.02),(.032,.05),(0,.066)],'rosso',(0,3.93,-8.12),SU_,16);torn(F_,[(.045,0),(.045,.02),(.035,.05),(0,.062)],'rosso',(0,.63,-.25),((1,0,0),(0,0,1),(0,-1,0)),16);torn(F_,[(.03,0),(.03,.02),(0,.04)],'lente',(0,2.32,-7.95),((-1,0,0),(0,1,0),(0,0,-1)),14)
for s in(1,-1):torn(F_,[(.0,.030),(.075,.030),(.085,.0),(.085,-.03)],'lente',(s*.34,.655,3.72),((1,0,0),(0,.35,1),(0,-1,.35)),18)
n='far';torn(n,[(.0,-.13),(.06,-.125),(.105,-.08),(.118,0),(.118,.10),(.110,.105),(.104,.085)],'nero',(0,0,0),None,24,40,(1,0));torn(n,[(.104,.085),(.0,.075)],'lente',(0,0,0),None,24,40,(0,1));
for s in(1,-1):box(n,(s*.128,.03,0),(.010,.10,.030),'grigio',.006)
box(F_,(-.62,.80,3.18),(.10,.03,.08),'grigio',.015);torn(F_,[(.05,0),(.05,.07)],'grigio',(-.62,.70,3.18),SU_,16)
n='fli';torn(n,[(.0,-.165),(.06,-.155),(.12,-.115),(.155,-.055),(.165,0),(.155,.055),(.12,.115),(.09,.135)],'grigio',(0,0,0),VX,26,60);
for a,b,r in((.0,.05,.052),(-.075,-.045,.030),(.075,-.045,.030)):torn(n,[(r,.0),(r,.02),(r*.85,.022),(r*.8,.008),(0,.010)],'schermo',(a,b,.142),None,16)
torn(F_,[(.10,0),(.115,.03),(.115,.12),(.15,.14)],'grigio',(0,.70,4.05-.09),SU_,22)
for i,s in enumerate((1,-1)):  # tergicristalli: origine al perno
    n='tg'+str(i+1);tubi(n,[(0,0,0),(0,.018,-.10),(0,.012,-.44)],.008,'nero',6,8);box(n,(0,.004,-.46),(.007,.010,.24),'gomma',.003)
# ---------- INTERNO: pavimento, paratia, cruscotto, pedana, sedili, comandi, barella, attrezzi
PV=.95
zz=np.linspace(3.62,-1.72,60);Wp=np.array([float(larg(z,PV))-.05 for z in zz]);ar_(I_,maglia(np.stack([np.c_[Wp*a,np.full(60,PV),zz] for a in np.linspace(-1,1,9)],1),sc=.5),'antis',ang=30);ar_(I_,maglia(np.stack([np.c_[Wp*a,np.full(60,PV-.012),zz] for a in np.linspace(-1,1,5)],1),inv=True),'grigio',ang=30)
for z in(-1.2,-.4,.4,1.2):
    for x in(-.62,-.2,.2,.62):torn(I_,[(.026,0),(.026,.003),(.018,.004),(.016,-.006),(0,-.006)],'acciaio',(x,PV+.001,z),SU_,14)
r=[]
for y in np.linspace(PV,2.60,16):w=max(.02,float(larg(-1.70,min(y,2.60)))-.047);r.append([(x*w,min(y,2.60),-1.70) for x in np.linspace(-1,1,13)])
ar_(I_,maglia(np.array(r),inv=False),'interno');ar_(I_,maglia(np.array(r),inv=True),'interno')
w=np.array(anelloF(4.36,20));w=w[:-1];ar_(I_,maglia(np.stack([np.c_[w[:,0]*k,1.29+(w[:,1]-1.29)*k,np.full(len(w),4.33)] for k in(1.0,.5,.02)],1),inv=True),'nero');ar_(I_,maglia(np.stack([np.c_[w[:,0]*k,1.29+(w[:,1]-1.29)*k,np.full(len(w),4.33)] for k in(1.0,.5,.02)],1)),'nero')
# imbottitura a rombi della paratia e del cielo
for y in(1.45,1.95,2.35):tubi(I_,[(-.85,y,-1.685),(.85,y,-1.685)],.006,'cinghia',6)
# palpebra, cruscotto e schermi (gli schermi veri li disegna il gioco: qui le cornici)
CR=dict(o=(0,1.62,3.34),inc=.30);cX,cY,cZ=np.array((1.,0,0)),np.array((0,math.cos(CR['inc']),math.sin(CR['inc']))),np.array((0,math.sin(CR['inc']),-math.cos(CR['inc'])))  # cZ verso i piloti
Lc=lambda x,y,z=0.:np.array(CR['o'])+cX*x+cY*y+cZ*z
def lastra(n,x,y,hx,hy,hz,m,r=.01,z=0.):box(n,Lc(x,y,z),(hx,hy,hz),m,r,2,(-cX,cY,cZ))
lastra(I_,0,-.02,.80,.195,.030,'grigio',.03);S_c=[(.62,.02),(.355,.02),(-.355,.02),(-.62,.02)]
for x,y in S_c:
    lastra(I_,x,y,.127,.112,.010,'nero',.008,.032)
    for k in range(5):
        for t in(-1,1):lastra(I_,x+(k-2)*.044,y+t*.101,.012,.006,.006,'grigio',.003,.044)
lastra(I_,0,.03,.10,.12,.010,'nero',.008,.032)
for i in range(3):torn(I_,[(.034,0),(.034,.012),(.028,.014),(.027,.008),(0,.008)],'nero',Lc((i-1)*.0,.105-.075*i,.042),(cX,cY,cZ),18)
for i in range(9):torn(I_,[(.010,0),(.010,.014),(.007,.018),(0,.018)],'tasto' if i%4==0 else 'grigio',Lc(-.40+.1*i,-.165,.030),(cX,cY,cZ),10)
r=[]
for z,y in((3.62,1.835),(3.50,1.862),(3.30,1.870),(3.08,1.862),(3.03,1.850),(3.035,1.835),(3.10,1.832),(3.35,1.838)):w=min(.86,float(larg(min(z,3.6),y))-.05);r.append([(x*w,y+.012*(1-x*x)-.05*max(0,abs(x)-.75),z-.08*x*x) for x in np.linspace(-1,1,17)])
ar_(I_,maglia(np.array(r)),'nero',ang=60);ar_(I_,maglia(np.array(r),inv=True),'nero',ang=60)
torn(I_,[(.03,0),(.045,.01),(.05,.035),(.045,.06),(.02,.072),(0,.074)],'nero',(0,1.885,3.36),SU_,18)  # bussola
box(I_,(0,1.20,2.78),(.165,.25,.46),'grigio',.03);  # pedana centrale
for i in range(4):
    for j in range(2):
        z=3.08-.17*i;x=(j*2-1)*.075;box(I_,(x,1.455,z),(.066,.006,.072),'nero',.005)
        for k in range(6):box(I_,(x-.04+.027*(k%4),1.464,z-.035+.035*(k//4)),(.009,.004,.010),'tasto' if (i+j+k)%5==0 else 'grigio',.003,1)
        if i%2==0:torn(I_,[(.013,0),(.013,.018),(.010,.021),(0,.021)],'grigio',(x+.035,1.46,z+.035),SU_,12)
for x in(-.055,.055):box(I_,(x,1.50,2.42),(.013,.045,.015),'giallo' if x<0 else 'rosso',.006);  # manette motori
# quadro sopra la testa
box(I_,(0,2.495,2.35-.12),(.17,.025,.24),'nero',.012)
for i in range(6):
    for j in range(5):box(I_,(-.12+.06*j,2.463,2.42-.075*i),(.008,.012,.008),'tasto' if (i*j)%7==3 else 'grigio',.003,1)
def sedile(x,z,pil=1):
    b=1.235 if pil else 1.24
    if pil:
        for t in(-.17,.17):tubi(I_,[(x+t,PV,z+.24),(x+t,PV+.02,z-.24)],.012,'allu',8);tubi(I_,[(x+t,PV,z+.16),(x+t,b-.02,z+.02),(x+t*.95,b+.55,z-.27)],.016,'allu',8,16)
    else:tubi(I_,[(x-.2,b,z+.02),(x-.2,b+.5,z-.14),(x+.2,b+.5,z-.14),(x+.2,b,z+.02)],.012,'allu',8,16)
    box(I_,(x,b+.015,z+.02),(.225,.030,.225),'grigio',.02);box(I_,(x,b+.065,z+.03),(.215,.045,.215),'cuscino',.035,4)
    A=rx(-.20);box(I_,(x,b+.40,z-.245),(.225,.33,.030),'grigio',.025,3,A);box(I_,(x,b+.385,z-.200),(.205,.30,.040),'cuscino',.035,4,A);
    for t in(-1,1):box(I_,(x+t*.20,b+.36,z-.185),(.030,.25,.055),'cuscino',.025,3,A);box(I_,(x+t*.215,b+.085,z+.03),(.028,.050,.20),'cuscino',.022,3)
    box(I_,(x,b+.80,z-.300),(.125,.095,.040),'cuscino',.035,3,A)
    for t in(-1,1):nst=nastro(curva([(x+t*.075,b+.72,z-.27),(x+t*.085,b+.58,z-.185),(x+t*.08,b+.30,z-.135),(x+t*.05,b+.12,z-.06)],14),np.tile((0,.25,1.),(14,1)),.045,.003);ar_(I_,nst,'cinghia',ang=60)
    torn(I_,[(.032,0),(.032,.014),(.022,.018),(0,.018)],'acciaio',(x,b+.155,z+.02),verso((0,.8,.6)),14)
for s in(1,-1):sedile(s*.52,2.13)
for x in(-.30,.22):sedile(x,-1.36,0)
# pedaliere
for s in(1,-1):
    for t in(-.09,.09):tubi(I_,[(s*.52+t,1.0,3.42),(s*.52+t,1.10,3.32)],.010,'allu',6);box(I_,(s*.52+t,1.135,3.30),(.045,.05,.008),'antis',.006,2,rx(-.5))
# ciclico e collettivo: origine allo snodo
for n in('cic',):
    tubi(n,[(0,0,0),(0,.16,.05),(0,.34,.02),(0,.46,-.05),(0,.52,-.06)],[.016,.014,.013,.014,.016],'nero',10,20);box(n,(0,.575,-.055),(.019,.062,.024),'nero',.016,3,rx(.12));box(n,(0,.640,-.050),(.026,.020,.028),'nero',.014,3);torn(n,[(.007,0),(.007,.012),(0,.014)],'rosso',(.010,.655,-.045),SU_,8);torn(n,[(.006,0),(.006,.010),(0,.012)],'grigio',(-.012,.655,-.045),SU_,8);torn(n,[(.035,-.02),(.045,0),(.040,.03),(.02,.05)],'gomma',(0,0,0),SU_,16)
n='col';tubi(n,[(0,0,0),(0,.10,.20),(0,.17,.36)],.013,'nero',10,10);torn(n,[(.0,0),(.018,0),(.020,.02),(.020,.12),(.017,.125)],'gomma',(0,.165,.35),verso((0,.4,1)),14);box(n,(0,.232,.505),(.032,.022,.034),'nero',.012,2,rx(-.38));torn(n,[(.006,0),(.006,.010),(0,.011)],'giallo',(.012,.256,.505),SU_,8)
# cabina: barella a sinistra, zaini, bombola d'ossigeno, estintore, corrimano, comando del verricello, plafoniere
BX=.56
for t in(-.22,.22):tubi(I_,[(BX+t,1.16,.98),(BX+t,1.16,-1.02)],.016,'allu',8)
for z in(.85,.2,-.5,-.95):tubi(I_,[(BX-.22,1.155,z),(BX+.22,1.155,z)],.010,'allu',6);
for z in(.8,-.85):
    for t in(-.2,.2):tubi(I_,[(BX+t,PV,z),(BX+t,1.15,z)],.013,'allu',8)
box(I_,(BX,1.205,-.02),(.235,.032,.93),'telo',.028,4)
for z in(.5,-.1,-.62):ar_(I_,nastro([(BX-.245,1.19,z),(BX-.22,1.243,z),(BX,1.246,z),(BX+.22,1.243,z),(BX+.245,1.19,z)],[(-1,.2,0),(-.4,1,0),(0,1,0),(.4,1,0),(1,.2,0)],.05,.004),'cinghia',ang=60);box(I_,(BX-.06,1.252,z),(.03,.006,.03),'acciaio',.004)
box(I_,(.62,1.55,-1.45),(.20,.26,.17),'telo',.05,4);box(I_,(.62,1.62,-1.275),(.14,.12,.022),'cinghia',.02,3);box(I_,(-.70,1.10,-1.46),(.17,.14,.18),'rosso',.05,4)
torn(I_,[(.0,0),(.05,.0),(.06,.02),(.06,.42),(.045,.47),(.02,.49),(.02,.54),(0,.54)],'verde',(.88,1.42,-1.0),SU_,18);torn(I_,[(.0,0),(.045,.0),(.05,.02),(.05,.30),(.03,.34),(.02,.38),(0,.38)],'rosso',(.93,1.20,1.62),SU_,16)
for y in(1.50,1.80):anello(I_,.064,.006,'cinghia',(.88,y,-1.0),SU_,18,6)
tubi(I_,[(-.86,2.48,1.36),(-.80,2.44,1.30),(-.80,2.44,-.20),(-.86,2.48,-.26)],.014,'giallo',8,20)
for z in(1.50,-.36):tubi(I_,[(-(float(larg(z,1.35))-.06),1.35,z),(-(float(larg(z,1.6))-.10),1.42,z),(-(float(larg(z,1.6))-.10),1.78,z),(-(float(larg(z,1.85))-.06),1.86,z)],.012,'giallo',8,14)
box(I_,(-.92,1.62,-.46),(.02,.09,.06),'grigio',.012);tubi(I_,[(-.90,1.55,-.44),(-.86,1.42,-.40),(-.90,1.30,-.42),(-.95,1.40,-.46)],.006,'gomma',6,20)
for z in(1.0,-.2,-1.1):box(I_,(0,2.585,z),(.10,.012,.055),'luce',.010)
tubi(I_,[(-.30,2.55,1.5),(-.30,2.56,-1.5)],.008,'acciaio',6);tubi(I_,[(.30,2.55,1.5),(.30,2.56,-1.5)],.008,'acciaio',6)
Q={'fus':(.50,.09),'int':(.46,.05),'por':(.62,.10),'vtr':(.55,.12),'vtp':(.6,.15),'moz':(.7,.12),'pal':(1.,.35),'cod':(.9,.25),'dec':(.6,.25),'caS':(.8,.2),'caD':(.8,.2),'caN':(.8,.2),'far':(.9,.25),'fli':(.8,.2),'gan':(1.,.3),'tg1':(1.,.4),'tg2':(1.,.4),'cic':(1.,.2),'col':(1.,.2)}
scrivi('elicottero.json',Q,dict(moz=[0,HM,ZM],rp=.46,rr=RR+.46-.46,cod=[.30,3.36,-7.95],ver=[HX,HY-.02,HZ],far=[-.62,.60,3.18],fli=[0,.66,3.96],cru=dict(o=list(CR['o']),inc=CR['inc'],s=S_c),cic=[[.52,PV+.04,2.70],[-.52,PV+.04,2.70]],col=[[.80,1.16,2.02],[-.24,1.16,2.02]],tg=[[.44,float(1.845),3.93],[-.44,1.845,3.93]],pav=PV,gondola=[1.52,.98,-.18]),dist=.45,insieme=[(['fus','int','por','moz'],['fus']),(['fus','int'],['int']),(['por'],['por']),(['vtr'],['vtr']),(['fus','caS','caD','caN'],['caS','caD','caN'])])
