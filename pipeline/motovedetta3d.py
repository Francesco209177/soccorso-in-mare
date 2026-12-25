"""La motovedetta autoraddrizzante «Procella»: 17 metri, tuga stagna, pontile di comando sul tetto, varco di recupero sui due fianchi. Disegno inventato, tutto per formule. Scrive motovedetta.json.
La pelle dello scafo segue la formula di index.src.html (HUL[3]) scalata KX KY KZ OY: cosi' il mare la buca e la bagna con le stesse misure.
uso: python motovedetta3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='bianco arancio petrolio scafo fondo giunto gomma nero acciaio allu grigio interno cuscino schermo tasto cinghia rosso verde lente antis luce giallo telo plastica ottone coperta cima vetro dec blu'.split()
exec(open(QUI+'/mezzi_kit.py').read())
B='bar';I_='int';g_='bar#g'
HU=dict(b0=8.75,b1=2.45,be=.85,wd=3.3,ps=.90,e0=.27,e1=.80,pf=2.7,s1=1.80,se=1.9);HL,KE=11,-1.9
KX,KY,KZ,OY=.818,.685,.766,.05
zBow=lambda y:HU['b0']+HU['b1']*np.clip((y-KE)/5.8,0,1)**HU['be'];sheer_=lambda t:1.65+HU['s1']*np.clip((t-.35)/.65,0,1)**HU['se']+.3*(1-t)**2
def halfW(t,y):v=np.clip((y-KE)/(sheer_(t)-KE),0,1);b=np.clip((t-.45)/.55,0,1);return HU['wd']*(HU['ps']+(1-HU['ps'])*sst(0,.35,t))*np.maximum(0,1-b**HU['pf'])**.75*v**(HU['e0']+(HU['e1']-HU['e0'])*b**1.3)
Yk=lambda y:(y-OY)/KY
def fianco(t,y,s=1,e=0.):Y=Yk(np.asarray(y,float));t=np.asarray(t,float);return np.stack([s*(halfW(t,Y)*KX+e),np.broadcast_to(y,np.broadcast(Y,t).shape)+0*t,(-HL+(zBow(Y)+HL)*t)*KZ],-1)
orlo=lambda t:sheer_(np.asarray(t,float))*KY+OY;KEEL=KE*KY+OY
def tz(z,y):Y=Yk(y);return np.clip((z/KZ+HL)/(zBow(Y)+HL),0,1)
def ybordo(z):
    y=1.3
    for _ in range(8):y=float(orlo(tz(z,y)))
    return y
wb=lambda z,y=None:float(halfW(tz(z,ybordo(z) if y is None else y),Yk(ybordo(z) if y is None else y))*KX)
ZP=-HL*KZ;ZR0,ZR1=-2.75,-.85      # varco di recupero
# ---------- scafo: una pelle per lato, tagliata a fasce
Tt=np.r_[np.linspace(0,.5,40 if VEL else 70,False),np.linspace(.5,.93,40 if VEL else 74,False),np.linspace(.93,1,22)];nv=26 if VEL else 44;vv=np.linspace(0,1,nv)**1.25
for s in(1,-1):
    G=np.stack([fianco(Tt,KEEL+.001+(orlo(Tt)-KEEL-.001)*v,s) for v in vv],1);p=Pelle(G,sp=.03,mat='scafo')
    o=p.x*s; k=np.sign((p.N[:,0]*s).sum());
    if k<0:p.N=-p.N;p.T=p.T[:,::-1]
    ys=lambda:np.interp(p.z,np.linspace(ZP,8.7,160),[ybordo(z) for z in np.linspace(ZP,8.7,160)])
    p.dipingi(p.y-.10-.05*sst(4,8.5,p.z),'fondo');p.riga(p.y-.145-.05*sst(4,8.5,p.z),.030,'bianco')
    # fascia arancio che sale verso prua, bordata di bianco
    a=lambda:p.y-(ys()-.60+.10*sst(1,8,p.z));p.dipingi(-a(),'arancio');p.riga(a(),.032,'bianco')
    for zc in(-5.6,-3.0,-.2,2.6,5.0):p.riga(p.z-zc-.10*p.y,.003,sel=p.y[p.T].mean(1)>.2)
    # oblo' di prua
    for zc in(3.5,4.35):
        y0=ybordo(zc)-.90;d=p.taglia(np.hypot(p.z-zc,p.y-y0)-.13,None,'ob%g'%zc);p.gr[d]=1
    p.esce(B,p.gr==0);p.esce(B,p.gr==1,mat='vetro');
    for b in p.loops:p.cornice(g_,b,.04,.016,'acciaio')
    # nome a prua, numero, scritta a mezza nave
    def rit(zc,hu,dy,hv,R_):
        y0=ybordo(zc)-dy;sl=(ybordo(zc+hu)-ybordo(zc-hu))/(2*hu);fv=lambda P:P[:,1]-y0-sl*(P[:,2]-zc);d=p.taglia(smax(.005,np.abs(p.z-zc)-hu,np.abs(p.y-y0-sl*(p.z-zc))-hv));T_=p.T[d];us,inv=np.unique(T_,return_inverse=True);P=p.P[us]+p.N[us]*.003;a_,b_,e,h=R_
        PZ.append(dict(n='dec',P=P,T=inv.reshape(-1,3),u=np.c_[a_+(e-a_)*(.5+(P[:,2]-zc)*(-s)/(2*hu)),b_+(h-b_)*(.5+fv(P)/(2*hv))],N=p.N[us],W=None,m=np.full(len(us),MI['dec']),t=np.ones(len(us))))
    rit(-5.55,1.70,.355,.17,(0,.75,1,1));rit(5.35,.72,.36,.155,(.5,.375,1,.5));
# specchio di poppa e piattaforma
yo=float(orlo(0));r=[]
for y in np.linspace(KEEL+.002,yo,18):w=float(halfW(0.,Yk(y))*KX);r.append([(x*w,y,ZP) for x in np.linspace(-1,1,21)])
q=Pelle(np.array(r),mat='scafo');q.N[:]=(0,0,-1);q.T=q.T if np.cross(q.P[q.T[0,1]]-q.P[q.T[0,0]],q.P[q.T[0,2]]-q.P[q.T[0,0]])[2]<0 else q.T[:,::-1];q.dipingi(q.y-.10,'fondo');q.riga(q.y-.145,.03,'bianco');q.dipingi(yo-.60-q.y,'arancio');q.riga(q.y-yo+.60,.032,'bianco')
d=q.taglia(drett(q.x,q.y,0,yo-.30,1.35,.16,.01));T_=q.T[d];us,inv=np.unique(T_,return_inverse=True);P=q.P[us]+(0,0,-.003);PZ.append(dict(n='dec',P=P,T=inv.reshape(-1,3),u=np.c_[.5-P[:,0]/2.7,.125+(P[:,1]-yo+.30)/.32*.115],N=q.N[us],W=None,m=np.full(len(us),MI['dec']),t=np.ones(len(us))))
q.esce(B,q.gr==0)
box(B,(0,.18,ZP-.34),(1.75,.035,.34),'coperta',.02);
for x in(-1.4,-.5,.5,1.4):tubi(B,[(x,.15,ZP-.60),(x,-.18,ZP-.02)],.022,'acciaio',8)
for s in(1,-1):
    torn(B,[(.085,0),(.085,.03),(.068,.035),(.062,-.10),(0,-.10)],'nero',(s*1.70,.42,ZP),((1,0,0),(0,-1,0),(0,0,-1)),20)
    for y in(.32,.58,.84,1.08):tubi(B,[(s*.35-.22,y,ZP-.02),(s*.35-.22,y,ZP-.10),(s*.35+.22,y,ZP-.10),(s*.35+.22,y,ZP-.02)],.014,'acciaio',8,20) if s>0 else None
    # eliche, assi, timoni, pinne di protezione
    tubi(B,[(s*1.0,-.62,-4.3),(s*1.0,-1.02,-6.9)],.045,'acciaio',10);piatto(B,[(-6.55,-.55),(-6.95,-.55),(-6.98,-1.0),(-6.80,-1.06)],(s*1.0,0,0),(0,0,1),(0,1,0),.05,'fondo');piatto(B,[(-7.45,-.50),(-7.98,-.50),(-7.92,-1.28),(-7.55,-1.30)],(s*1.0,0,0),(0,0,1),(0,1,0),.055,'fondo',.02)
    piatto(B,[(-2.2,-.70),(-6.7,-.62),(-6.7,-1.36),(-5.9,-1.40),(-3.4,-1.22)],(s*1.45,0,0),(0,0,1),(0,1,0),.10,'fondo',.03)
    n='elS' if s>0 else 'elD'
    for i in range(5):
        a=i*2*PI/5;Y=np.array((math.cos(a),math.sin(a),0));X=np.array((-math.sin(a),math.cos(a),0));Zb=np.array((0,0,1.));L=[]
        for r_,c_,tw in((.07,.10,1.1),(.16,.19,.95),(.26,.25,.72),(.36,.22,.55),(.43,.10,.48)):L.append([Y*r_+X*(u*c_*math.cos(tw)*s)+Zb*(u*c_*math.sin(tw)+h) for u,h in((-.5,0),(0,.012),(.5,0),(0,-.004))])
        ar_(n,loft(np.array(L),None,(1,1)),'ottone',ang=60)
    torn(n,[(0,-.16),(.05,-.12),(.075,0),(.07,.12),(.05,.14)],'ottone',(0,0,0),None,16)
tubi(B,[(0,KEEL-.012,z) for z in np.linspace(ZP+.1,4.6,30)]+[(0,-1.05,5.6),(0,-.72,6.3),(0,-.2,6.95),(0,.5,7.45),(0,1.3,7.95)],.034,'fondo',8)
# pattini paraspruzzi
for y0,w,t1,m in((-.42,.05,.92,'fondo'),(.34,.07,.985,'scafo')):
    for s in(1,-1):
        t=np.linspace(.0,t1,90);P=fianco(t,y0+(.95 if y0>0 else .55)*sst(.45,1,t),s,.0);k=np.r_[np.ones(74),np.linspace(1,.05,16)];S=np.stack([np.stack([P[:,0]+s*a*w*k,P[:,1]+b*k,P[:,2]],-1) for a,b in((-.4,.055),(.85,.008),(1.,-.006),(.9,-.016),(-.4,-.018))],1);ar_(B,loft(S,None,(1,1)),m,ang=32)
# ---------- bottazzo: grosso profilo di gomma tutto intorno, con cima salvagente a festoni
Tb=np.linspace(0,.992,130);c=np.array([(math.cos(a)*.105,math.sin(a)*.115) for a in np.linspace(0,2*PI,14,False)])
for s in(1,-1):
    P=fianco(Tb,orlo(Tb),s);P[:,1]-=.085;P[:,0]+=s*.02;ar_(B,tubo(P,1.,14,sez=c,su=(0,1,0)),'gomma',ang=70);Q=P.copy();Q[:,0]+=s*.098;ar_(B,tubo(Q,1.,8,sez=np.array([(math.cos(a)*.016,math.sin(a)*.030) for a in np.linspace(0,2*PI,8,False)]),su=(0,1,0)),'arancio',ang=70)
P=np.stack([np.linspace(-1,1,21)*float(halfW(0.,Yk(yo))*KX),np.full(21,yo-.085),np.full(21,ZP-.02)],1);ar_(B,tubo(P,1.,14,sez=c,su=(0,1,0)),'gomma',ang=70)
# ---------- coperta: bolzone leggero, antisdrucciolo, battagliola bassa di bordo
CASA=lambda z,y:None
zz=np.r_[np.linspace(ZP,6.5,90),np.linspace(6.6,8.18,18)];r=[]
for z in zz:y=ybordo(z);w=max(wb(z,y)-.01,.01);r.append([(x*w,y+.045*(1-x*x)+(-.0 if abs(x)<.97 else -.01),z) for x in np.linspace(-1,1,25)])
r=np.array(r);dk=Pelle(r,mat='bianco');dk.N[:,1]=np.abs(dk.N[:,1]);wbz=np.array([max(wb(z)-.16,.0) for z in zz])
if np.cross(dk.P[dk.T[0,1]]-dk.P[dk.T[0,0]],dk.P[dk.T[0,2]]-dk.P[dk.T[0,0]])[1]<0:dk.T=dk.T[:,::-1]
dk.dipingi(np.abs(dk.x)-np.interp(dk.z,zz,wbz),'coperta')
for z in(-7.3,-6.0,-4.6,3.3,4.9,6.3):dk.riga(dk.z-z,.012,'bianco')
for u,v,a,b in((0,-6.65,.42,.34),(0,5.62,.30,.30)):dk.riga(drett(dk.x,dk.z,u,v,a,b,.08),.018,'nero')
for s in(1,-1):dk.dipingi(drett(dk.x,dk.z,s*2.15,(ZR0+ZR1)/2,.62,.95,.05),'arancio');dk.dipingi(drett(dk.x,dk.z,s*2.15,(ZR0+ZR1)/2,.50,.83,.05),'coperta')
dk.esce(B,dk.gr==0);yc=lambda z,x=0.:ybordo(z)+.045*(1-(x/max(wb(z),.1))**2)
for s in(1,-1):  # falchetta
    for a,b in((0,float(tz(ZR0,1.4))),(float(tz(ZR1,1.4)),.985)):
        t=np.linspace(a,b,70);P=fianco(t,orlo(t),s,-.03);S=np.stack([P+np.array((s*x,y,0)) for x,y in((.02,-.01),(.022,.085),(.0,.10),(-.022,.085),(-.024,-.01))],1);ar_(B,loft(S,None,(1,1)),'bianco',ang=40)
# ---------- tuga: anelli in pianta che salgono e rientrano. Ogni anello: quota, mezza larghezza, z di prua, z di poppa, tondo degli angoli
def tuga(L,mat,n=150,stretto=.16,sp=.05,passi=40):
    L=np.array(L,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L[:,:4],axis=0),axis=1))];u=np.linspace(0,k[-1],passi);u=np.unique(np.r_[u,k]);C=[np.interp(u,k,L[:,j]) for j in range(5)];r=[]
    for y,w,f,p_,e in zip(*C):
        q=np.linspace(0,2*PI,1441);x=np.sign(np.cos(q))*np.abs(np.cos(q))**(2/e);v=np.sign(np.sin(q))*np.abs(np.sin(q))**(2/e);z=(f+p_)/2+(f-p_)/2*v;x=x*w*(1-stretto*sst(-.1,1,v));l=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))];g=np.linspace(0,l[-1],n+1);r.append(np.c_[np.interp(g,l,x),np.full(n+1,y),np.interp(g,l,z)])
    return Pelle(np.array(r),sp=sp,mat=mat,chiusa=True)
Y0=1.22;YT=3.12
cs=tuga([(Y0,1.80,3.10,-3.05,6.5),(1.75,1.79,2.98,-3.05,6.5),(2.18,1.75,2.72,-3.04,6.5),(2.95,1.62,1.92,-2.98,6.5),(3.06,1.60,1.86,-2.97,6.5),(YT,1.62,1.98,-3.10,6.5),(3.17,1.60,1.97,-3.10,6.2),(3.20,1.50,1.86,-3.0,6.),(3.235,1.1,1.4,-2.55,5.),(3.25,.4,.4,-1.5,3.),(3.252,.02,-.4,-.45,2.)],'bianco',170 if not VEL else 110,passi=64 if not VEL else 40)
nzm=lambda:cs.N[cs.T].mean(1)
cs.dipingi(3.065-cs.y,'arancio');cs.riga(cs.y-1.72-.0*cs.z,.045,'petrolio');cs.dipingi(cs.y-1.62,'bianco')
W_=1
def fin(f,sel,nome,g=1):d=cs.taglia(f,sel&(cs.gr==0),nome);cs.gr[d]=g
for i,(a,b) in enumerate(((-1.40,-.50),(-.44,.44),(.50,1.40))):fin(dpoli(cs.x,cs.y,[(a,2.24),(b,2.24),(b*.96,2.90),(a*.96,2.90)],.07),nzm()[:,2]>.30,f'f{i}')
for s in(1,-1):
    for i,C in enumerate(([(2.26,2.28),(1.70,2.88),(.92,2.90),(.92,2.24)],[(.80,2.24),(.80,2.90),(-.32,2.90),(-.32,2.24)],[(-.44,2.24),(-.44,2.90),(-1.45,2.90),(-1.45,2.24)])):fin(dpoli(cs.z,cs.y,C,.08),(nzm()[:,0]*s>.5),f'l{i}{s}')
fin(drett(cs.x,cs.y,.92,2.52,.40,.33,.08),nzm()[:,2]<-.5,'r0');
PO=lambda:drett(cs.x,cs.y,-.55,2.10,.36,.82,.10);cs.riga(PO(),.010,'gomma',sel=nzm()[:,2]<-.5);fin(drett(cs.x,cs.y,-.55,2.52,.24,.28,.08),nzm()[:,2]<-.5,'r1')
for zc in(1.2,-1.2):cs.riga(cs.z-zc,.003,sel=(cs.gr==0)&(np.abs(nzm()[:,0])>.5))
for s in(1,-1):  # stemma grande sulla tuga
    d=cs.taglia(drett(cs.z,cs.y,-2.22,2.46,.40,.40,.01),(nzm()[:,0]*s>.5)&(cs.gr==0));T_=cs.T[d];us,inv=np.unique(T_,return_inverse=True);P=cs.P[us]+cs.N[us]*.004;PZ.append(dict(n='dec',P=P,T=inv.reshape(-1,3),u=np.c_[.25+(P[:,2]+2.22)*(-s)/.80*.5,.5+(P[:,1]-2.46)/.80*.5],N=cs.N[us],W=None,m=np.full(len(us),MI['dec']),t=np.ones(len(us))))
cs.esce(B,cs.gr==0);cs.esce('vtr',cs.gr==1,mat='vetro')
ym=cs.y[cs.T].mean(1);cs.esce(I_,(cs.gr==0)&(ym<3.19),dentro=True,mat='interno')
for b in cs.loops:cs.spalletta(B,b,'grigio');cs.cornice(g_,b,.045,.010,'gomma',passo=.06);cs.cornice(I_+'#g',b,.035,.010,'gomma',True,passo=.08)
# porta di poppa: volantino, maniglie, soglia
anello(B,.11,.012,'acciaio',(-.55,1.92,-3.13),((1,0,0),(0,1,0),(0,0,1)),24,8);tubi(B,[(-.55,1.92,-3.02),(-.55,1.92,-3.14)],.018,'acciaio',8);
for a in range(3):q=a*2*PI/3;tubi(B,[(-.55,1.92,-3.13),(-.55+.11*math.cos(q),1.92+.11*math.sin(q),-3.13)],.008,'acciaio',6)
for x in(-.98,-.12):tubi(B,[(x,1.55,-3.04),(x,1.57,-3.13),(x,2.55,-3.12),(x,2.57,-3.03)],.014,'acciaio',8,20)
# corrimano sui fianchi e sul tetto
for s in(1,-1):
    tubi(B,[(s*1.80,1.98,2.2),(s*1.90,2.0,2.1),(s*1.90,2.0,-2.6),(s*1.80,1.98,-2.7)],.016,'acciaio',8,26)
    for z in(1.2,.2,-.8,-1.8):tubi(B,[(s*1.76,1.96,z),(s*1.90,2.0,z)],.010,'acciaio',6)
    tubi(B,[(s*1.42,3.2,1.5),(s*1.46,3.33,1.4),(s*1.46,3.33,-.2),(s*1.42,3.2,-.3)],.014,'acciaio',8,22)
# ---------- casetta di prua
ca=tuga([(1.30,1.22,5.35,2.5,4.5),(1.62,1.20,5.25,2.5,4.5),(1.84,1.12,5.0,2.5,4.5),(1.90,1.02,4.85,2.6,4.),(1.93,.7,4.5,2.9,3.),(1.94,.05,3.8,3.6,2.)],'bianco',120,.42,passi=26);ca.riga(ca.y-1.72,.0,'giunto') if 0 else None
nm=lambda:ca.N[ca.T].mean(1);ca.dipingi(drett(ca.x,ca.z,0,3.75,.66,.78,.1),'coperta',nm()[:,1]>.8)
for s in(1,-1):
    for zc in(3.35,4.15):d=ca.taglia(drett(ca.z,ca.y,zc,1.66,.26,.085,.08),(nm()[:,0]*s>.4)&(ca.gr==0),f'c{zc}{s}');ca.gr[d]=1
ca.esce(B,ca.gr==0);ca.esce(B,ca.gr==1,mat='vetro')
for b in ca.loops:ca.cornice(g_,b,.035,.012,'acciaio',passo=.05)
torn(B,[(.30,-.02),(.30,.035),(.285,.05),(.0,.062)],'allu',(0,1.93,3.75),SU_,30);tubi(B,[(-.09,2.0,3.75),(-.06,2.03,3.75),(.06,2.03,3.75),(.09,2.0,3.75)],.010,'acciaio',6,10)
# ---------- battagliola: candelieri, due cavi tesi, pulpito di prua. Il varco di recupero resta aperto
def cand(z,s,h=.98):y=ybordo(z);x=s*(wb(z)-.10);tubi(B,[(x,y,z),(x-s*.02,y+h,z)],.015,'acciaio',8);torn(B,[(.035,0),(.035,.012),(.018,.03)],'acciaio',(x,y,z),SU_,12);return np.array((x-s*.02,y+h,z))
for s in(1,-1):
    for zs in(np.linspace(-8.1,ZR0-.02,6),np.linspace(ZR1+.02,5.2,6)):
        C=[cand(z,s) for z in zs];tubi(B,C,.014,'acciaio',8,40)
        for k in(.34,.66):tubi(B,[np.array((c_[0]+s*.02*(1-k),ybordo(c_[2])+k*.98,c_[2])) for c_ in C],.005,'acciaio',6,30)
    C=[(s*(wb(z)-.12),ybordo(z)+.98,z) for z in(5.2,6.0,6.8,7.5)]+[(s*.14,ybordo(8.1)+.98,8.05)];tubi(B,C+([(0,ybordo(8.1)+.98,8.10)]),.016,'acciaio',8,40)
    for z in(6.3,7.35):cand(z,s)
    C=[(s*(wb(z)-.11),ybordo(z)+.50,z) for z in(5.2,6.0,6.8,7.5)]+[(s*.14,ybordo(8.1)+.50,8.10)];tubi(B,C,.010,'acciaio',6,30)
    # montanti gialli del varco e catenella
    for z in(ZR0,ZR1):y=ybordo(z);x=s*(wb(z)-.10);tubi(B,[(x,y,z),(x,y+1.0,z),(x-s*.10,y+1.10,z),(x-s*.42,y+1.10,z),(x-s*.50,y+1.0,z),(x-s*.50,y,z)],.021,'giallo',10,34)
    # salvagenti ad anello sulla battagliola di poppa
    z=-5.0;y=ybordo(z)+.55;x=s*(wb(z)-.16);anello(B,.29,.062,'arancio',(x,y,z),((0,0,1),(0,1,0),(-1,0,0)),34,12)
    for a in(.785,2.356,3.927,5.498):anello(B,.29,.0645,'bianco',(x,y,z),((0,0,1),(0,1,0),(-1,0,0)),5,12,1,1,a-.13,a+.13)
    # zattere autogonfiabili nei contenitori, sulle selle
    z=-7.05;y=ybordo(z);x=s*1.78;torn(B,[(0,-.62),(.20,-.61),(.27,-.55),(.285,-.02),(.30,-.015),(.30,.015),(.285,.02),(.27,.55),(.20,.61),(0,.62)],'bianco',(x,y+.42,z),None,28,40);
    for dz in(-.36,.36):anello(B,.288,.010,'cinghia',(x,y+.42,z+dz),((1,0,0),(0,1,0),(0,0,1)),28,6);box(B,(x,y+.10,z+dz),(.30,.10,.035),'allu',.015)
    # bitte
    for z in(-7.95,2.9,6.9):
        y=ybordo(z);x=s*(wb(z)-.24)
        for dz in(-.09,.09):torn(B,[(.045,0),(.032,.02),(.032,.13),(.045,.145),(.045,.16),(0,.165)],'acciaio',(x,y,z+dz),SU_,14)
        tubi(B,[(x,y+.10,z-.17),(x,y+.10,z+.17)],.018,'acciaio',8)
    # prese d'aria della sala macchine, sotto il corrimano
    box(B,(s*1.50,3.0,-3.20),(.0,.0,.0),'nero') if 0 else None
# ---------- pozzetto di poppa: panca dei naufraghi contro la tuga, gancio di rimorchio, boccaporto, motopompa
yp=ybordo(-3.4)+.04
box(B,(.62,yp+.40,-3.42),(.86,.035,.24),'arancio',.02,3);box(B,(.62,yp+.19,-3.40),(.80,.18,.20),'bianco',.02);box(B,(.62,yp+.455,-3.42),(.84,.030,.22),'cuscino',.025,4);box(B,(.62,yp+.86,-3.20),(.84,.20,.030),'cuscino',.028,4)
for x in(.10,.62,1.14):box(B,(x,yp+.50,-3.40),(.028,.004,.20),'cinghia',.003);
z=-5.3;y=ybordo(z)+.04;
for s in(1,-1):tubi(B,[(s*.34,y,z),(s*.30,y+.92,z)],.075,'giallo',14)
tubi(B,[(-.42,y+.72,z),(.42,y+.72,z)],.055,'giallo',12);torn(B,[(.10,0),(.10,.05),(.06,.07)],'acciaio',(0,y+.72,z-.07),((1,0,0),(0,1,0),(0,0,-1)),16);tubi(B,[(0,y+.72,z-.12),(0,y+.80,z-.24),(0,y+.72,z-.34),(0,y+.62,z-.28)],[.03,.032,.028,.015],'acciaio',10,14)
torn(B,[(.24,-.62),(.26,-.60),(.26,-.56),(.13,-.54),(.13,.54),(.26,.56),(.26,.60),(.24,.62)],'allu',(.0,y+.34,-4.55),VX,24,40);
for k in range(9):anello(B,.165+.012*(k%2),.028,'cima',(-.44+.11*k,y+.34,-4.55),((0,1,0),(0,0,1),(1,0,0)),22,8)
box(B,(0,ybordo(-6.65)+.075,-6.65),(.40,.035,.32),'bianco',.03,3);tubi(B,[(-.1,ybordo(-6.65)+.12,-6.45),(-.08,ybordo(-6.65)+.15,-6.45),(.08,ybordo(-6.65)+.15,-6.45),(.1,ybordo(-6.65)+.12,-6.45)],.010,'acciaio',6,10)
box(B,(-1.55,yp+.27,-3.75),(.22,.22,.30),'rosso',.05,4);torn(B,[(.09,0),(.11,.03),(.11,.10),(.06,.12)],'acciaio',(-1.55,yp+.30,-4.04),((1,0,0),(0,1,0),(0,0,-1)),18);tubi(B,[(-1.72,yp+.10,-3.5),(-1.72,yp+.60,-3.5),(-1.72,yp+.60,-4.0),(-1.72,yp+.10,-4.0)],.014,'nero',8,24)
# ancora, verricello salpancora, musone
z=6.55;y=ybordo(z)+.04;torn(B,[(.12,-.16),(.12,-.12),(.075,-.10),(.075,.10),(.12,.12),(.12,.16)],'acciaio',(0,y+.17,z),VX,20);box(B,(0,y+.10,z-.12),(.13,.10,.12),'allu',.02);box(B,(0,ybordo(8.0)+.06,8.05),(.09,.05,.30),'acciaio',.02);tubi(B,[(0,ybordo(7.6)+.14,7.35),(0,ybordo(8)+.14,8.1)],.03,'acciaio',8);piatto(B,[(7.95,2.05),(8.42,2.02),(8.38,1.70),(8.20,1.62),(8.0,1.85)],(0,.25,0),(0,0,1),(0,1,0),.05,'acciaio',.015)
# ---------- pontile di comando sul tetto
yt=3.22
r=[]
for h,k in((0,1.),(.42,1.02),(.62,.98)):r.append([(1.16*k*math.sin(a)*(1 if abs(math.sin(a))<.8 else 1),yt+h,-.62+(.62-.10*h)*math.cos(a)) for a in np.linspace(-1.75,1.75,40)])
fb=Pelle(np.array(r[:2]),sp=.03,mat='arancio');fb.esce(B,fb.gr==0);fb.esce(B,fb.gr==0,dentro=True,mat='nero');fb2=Pelle(np.array(r[1:]),sp=.01,mat='vetro');fb2.esce('vtr',fb2.gr==0,mat='vetro');tubi(B,r[2],.012,'acciaio',8);tubi(B,r[1],.014,'gomma',8)
box(B,(0,yt+.30,-.36),(.62,.30,.16),'bianco',.05,4);box(B,(0,yt+.63,-.40),(.60,.012,.15),'nero',.010);
for x in(-.32,.10):box(B,(x,yt+.70,-.32),(.15,.085,.02),'schermo',.01,2,rx(.5))
VO=dict(o=(-.36,yt+.52,-.60));anello(B,.17,.014,'nero',VO['o'],((1,0,0),(0,.94,.34),(0,-.34,.94)),28,8);
for a in range(3):q=a*2*PI/3+.5;o=np.array(VO['o']);tubi(B,[o,o+np.array((math.cos(q),math.sin(q)*.94,math.sin(q)*.34))*.17],.009,'nero',6)
for x in(-.36,.36):box(B,(x,yt+.48,-1.32),(.23,.05,.22),'cuscino',.04,4);box(B,(x,yt+.80,-1.54),(.23,.28,.05),'cuscino',.04,4);torn(B,[(.13,0),(.13,.02),(.05,.04),(.05,.44)],'allu',(x,yt,-1.32),SU_,16)
for s in(1,-1):tubi(B,[(s*1.14,yt,-.95),(s*1.14,yt+.86,-.98),(s*1.14,yt+.86,-2.0),(s*1.14,yt,-2.05)],.017,'acciaio',8,30);tubi(B,[(s*1.14,yt+.45,-.96),(s*1.14,yt+.45,-2.02)],.010,'acciaio',6)
# scaletta di poppa per salire al pontile
for x in(1.30,1.62):tubi(B,[(x,1.35,-3.16),(x,3.3,-3.14),(x,3.95,-2.95),(x,3.98,-2.7),(x,3.25,-2.6)],.016,'acciaio',8,34)
for k in range(7):tubi(B,[(1.30,1.62+.27*k,-3.155),(1.62,1.62+.27*k,-3.155)],.013,'acciaio',8)
# ---------- albero a portale con radar, antenne, fanali; fari orientabili
for s in(1,-1):tubi(B,[(s*1.02,yt-.02,-2.38),(s*.92,yt+1.0,-2.50),(s*.52,yt+1.62,-2.58),(s*.20,yt+1.72,-2.60)],.060,'bianco',14,26)
box(B,(0,yt+1.72,-2.60),(.36,.05,.24),'bianco',.03,3);tubi(B,[(0,yt+1.72,-2.72),(0,yt+2.9,-2.78)],[.045,.028],'bianco',12);torn(B,[(.16,0),(.17,.03),(.17,.12),(.12,.17),(.05,.19)],'bianco',(0,yt+1.77,-2.50),SU_,26)
RA=[0,yt+1.99,-2.50];n='rad';box(n,(0,.03,0),(.95,.055,.075),'bianco',.03,3);box(n,(0,.03,.078),(.92,.040,.004),'petrolio',.002)
for x,h in((-.80,2.6),(.80,2.2),(.34,1.5)):tubi(B,[(x,yt+1.30 if abs(x)>.5 else yt+1.75,-2.56),(x*1.02,yt+1.30+h,-2.66)],[.014,.005],'bianco',8,10);torn(B,[(.022,0),(.022,.16),(.014,.18)],'nero',(x,yt+1.30 if abs(x)>.5 else yt+1.75,-2.56),SU_,12)
torn(B,[(.17,0),(.185,.05),(.18,.16),(.13,.27),(.06,.315),(0,.32)],'bianco',(-.62,yt+1.36,-2.36),SU_,24);torn(B,[(.10,0),(.105,.04),(.08,.11),(0,.135)],'bianco',(.60,yt+1.40,-2.38),SU_,20)
for y in(2.35,2.62):torn(B,[(.045,-.05),(.05,-.045),(.05,.045),(.045,.05)],'lente',(0,yt+y,-2.70),SU_,16);torn(B,[(.055,.05),(.055,.06),(0,.075)],'nero',(0,yt+y,-2.70),SU_,16)
torn(B,[(.075,0),(.08,.02),(.078,.10),(.05,.14),(0,.15)],'blu',(.27,yt+1.77,-2.60),SU_,20);torn(B,[(.075,0),(.08,.02),(.078,.10),(.05,.14),(0,.15)],'blu',(-.27,yt+1.77,-2.60),SU_,20)
for s in(1,-1):
    box(B,(s*1.52,3.30,1.02),(.05,.075,.12),'nero',.015);torn(B,[(.05,-.05),(.05,.05)],'rosso' if s>0 else 'verde',(s*1.555,3.30,1.05),SU_,14)
    torn(B,[(.10,0),(.10,.03),(.045,.05),(.045,.16)],'bianco',(s*1.12,3.22,1.25),SU_,18)
    for z,a in((-2.95,-1),(1.72,1)):box(B,(s*.95,3.30,z),(.16,.055,.045),'nero',.015);box(B,(s*.95,3.30,z+a*.047),(.145,.042,.004),'lente',.003)
torn(B,[(.045,0),(.05,.10),(.09,.22),(.11,.26),(.105,.262),(.04,.12),(0,.12)],'acciaio',(.45,3.28,1.45),None,18)
n='far';torn(n,[(0,-.16),(.10,-.15),(.165,-.08),(.18,.0),(.18,.12),(.172,.125),(.165,.10)],'bianco',(0,0,0),None,28,40,(1,0));torn(n,[(.165,.10),(.10,.092),(0,.088)],'lente',(0,0,0),None,28,40,(0,1));
for s in(1,-1):tubi(n,[(s*.195,0,0),(s*.195,-.14,0),(0,-.23,0)],.014,'nero',8,12)
# telecamera termica sull'albero
torn(B,[(.09,0),(.10,.02),(.10,.08),(.06,.10)],'grigio',(0,yt+1.40,-2.40),SU_,18);torn(B,[(0,-.12),(.08,-.09),(.115,0),(.08,.09),(0,.12)],'grigio',(0,yt+1.33,-2.36),SU_,22)
# tergicristalli delle tre finestre di prua: perno in alto
for i in range(3):tubi('tg%d'%(i+1),[(0,0,0),(0,-.20,.18),(0,-.36,.36)],.007,'nero',6,6);box('tg%d'%(i+1),(0,-.27,.268),(.006,.17,.012),'gomma',.003,2,rx(-.80))
# ---------- INTERNO: pagliolo, plancia con schermi, timone, manette, sedili ammortizzati, luci
PV=1.02;zz=np.linspace(2.62,-2.98,40);wi=lambda z:1.72*(1-.16*sst(-.1,1,(z-.0)/3.05));ar_(I_,maglia(np.array([[(x*wi(z),PV,z) for x in np.linspace(-1,1,11)] for z in zz]),sc=.5),'antis',ang=30)
r=[];
for y in(PV-.02,Y0+.12):r.append([(1.735*(1-.16*sst(-.1,1,z/3.05)) if k==0 else -1.735*(1-.16*sst(-.1,1,z/3.05)),y,z) for k,zl in((0,np.linspace(-3.0,2.75,30)),(1,np.linspace(2.75,-3.0,30))) for z in zl])
q=maglia(np.array(r));ar_(I_,q,'interno');ar_(I_,(q[0],[f[::-1] for f in q[1]],q[2]),'interno')
CR=dict(o=(0,1.86,1.98),inc=.62);cX,cY,cZ=np.array((1.,0,0)),np.array((0,math.cos(CR['inc']),math.sin(CR['inc']))),np.array((0,math.sin(CR['inc']),-math.cos(CR['inc'])));Lc=lambda x,y,z=0.:np.array(CR['o'])+cX*x+cY*y+cZ*z
lastra=lambda x,y,hx,hy,hz,m,r=.01,z=0.:box(I_,Lc(x,y,z),(hx,hy,hz),m,r,2,(-cX,cY,cZ))
lastra(0,0,1.36,.25,.03,'grigio',.03);box(I_,(0,1.40,2.02),(1.34,.40,.18),'grigio',.05,3);r=[]
for z,y in((2.60,2.12),(2.35,2.15),(2.14,2.135),(2.10,2.115),(2.13,2.10),(2.4,2.10)):r.append([(x*1.42,y-.04*x**4,z-.06*x*x) for x in np.linspace(-1,1,15)])
ar_(I_,maglia(np.array(r)),'nero',ang=60);ar_(I_,maglia(np.array(r),inv=True),'nero',ang=60)
S_c=[(.86,.04),(.29,.04),(-.29,.04),(-.86,.04)]
for x,y in S_c:
    lastra(x,y,.265,.175,.012,'nero',.012,.034)
    for k in range(6):lastra(x+(k-2.5)*.07,y-.150,.018,.008,.006,'grigio',.003,.048)
for i in range(16):torn(I_,[(.012,0),(.012,.016),(.008,.020),(0,.020)],'tasto' if i%5==0 else 'grigio',Lc(-1.05+.14*i,-.195,.030),(cX,cY,cZ),10)
VOL=[0,1.66,1.60];AV=((1,0,0),(0,math.cos(.75),math.sin(.75)),(0,-math.sin(.75),math.cos(.75)))
n='vol';anello(n,.19,.0155,'nero',(0,0,0),((1,0,0),(0,1,0),(0,0,1)),40,10);torn(n,[(.05,-.02),(.06,0),(.05,.02),(0,.026)],'grigio',(0,0,0),None,18)
for a in(PI/2,PI/2+2*PI/3,PI/2-2*PI/3):tubi(n,[(math.cos(a)*.04,math.sin(a)*.04,0),(math.cos(a)*.185,math.sin(a)*.185,0)],[.014,.010],'allu',8)
tubi(I_,[(0,1.58,1.78),(0,1.665,1.605)],.028,'grigio',10)
box(I_,(-.42,1.60,1.62),(.10,.07,.14),'nero',.03,3)
for s in(1,-1):n='maS' if s>0 else 'maD';tubi(n,[(0,0,0),(0,.13,0)],.008,'acciaio',8);tubi(n,[(-.022,.135,0),(.022,.135,0)],.013,'rosso' if s>0 else 'nero',10)
def sedile(x,z,mir=1):
    torn(I_,[(.17,0),(.17,.02),(.08,.05),(.07,.30)],'allu',(x,PV,z),SU_,18);torn(I_,[(.045,.28),(.045,.46)],'acciaio',(x,PV,z),SU_,14)
    for k in range(5):anello(I_,.075,.010,'nero',(x,PV+.31+.028*k,z),SU_,20,6)
    b=PV+.50;box(I_,(x,b,z),(.25,.05,.24),'cuscino',.045,4);A=rx(-.16);box(I_,(x,b+.42,z-.27),(.23,.36,.055),'cuscino',.05,4,A);box(I_,(x,b+.42,z-.325),(.24,.38,.02),'grigio',.02,2,A);box(I_,(x,b+.86,z-.345),(.13,.09,.045),'cuscino',.04,3,A)
    for t in(-1,1):box(I_,(x+t*.285,b+.21,z-.02),(.035,.022,.17),'gomma',.02,3);tubi(I_,[(x+t*.285,b+.19,z-.14),(x+t*.27,b+.05,z-.18)],.014,'allu',8);box(I_,(x+t*.20,b+.42,z-.225),(.04,.28,.055),'cuscino',.035,3,A)
    torn(I_,[(.03,0),(.03,.014),(.02,.018),(0,.018)],'acciaio',(x,b+.09,z+.02),verso((0,.8,.6)),14)
    for t in(-1,1):ar_(I_,nastro(curva([(x+t*.08,b+.76,z-.30),(x+t*.09,b+.55,z-.21),(x+t*.08,b+.28,z-.16),(x+t*.05,b+.07,z-.04)],14),np.tile((0,.25,1.),(14,1)),.05,.003),'cinghia',ang=60)
SED=[(0,.88),(1.0,.78),(-1.0,.78),(1.0,-1.0),(-1.0,-1.0)]
for x,z in SED:sedile(x,z)
box(I_,(1.05,1.42,-2.35),(.52,.40,.40),'interno',.03);box(I_,(-1.35,1.75,-2.35),(.22,.50,.35),'telo',.05,3)
for z in(1.1,-.2,-1.6):
    for x in(-.7,.7):box(I_,(x,3.12,z),(.16,.012,.045),'luce',.010)
tubi(I_,[(-.55,3.10,1.2),(-.55,3.04,1.1),(-.55,3.04,-2.2),(-.55,3.10,-2.3)],.015,'giallo',8,30);tubi(I_,[(.55,3.10,1.2),(.55,3.04,1.1),(.55,3.04,-2.2),(.55,3.10,-2.3)],.015,'giallo',8,30)
box(I_,(0,3.07,1.45),(.55,.05,.14),'nero',.02)
for i in range(3):box(I_,(-.34+.34*i,3.02,1.44),(.12,.02,.07),'grigio',.01)
# ---------- culla di recupero: una stecca di tubo imbottito (il gioco ne mette dieci in fila, legate da cinghie)
n='sta';tubi(n,[(0,0,-.86),(0,0,.86)],.030,'arancio',10,20)
for z in(-.80,-.27,.27,.80):torn(n,[(.036,-.035),(.036,.035)],'nero',(0,0,z),None,12)
for s in(1,-1):torn(n,[(.031,0),(.031,.02),(0,.03)],'nero',(0,0,s*.86),((1,0,0),(0,s,0),(0,0,s)),12)
Q={'bar':(.52,.10),'int':(.50,.05),'vtr':(.7,.2),'dec':(.5,.2),'far':(.9,.25),'rad':(1.,.4),'elS':(.8,.2),'elD':(.8,.2),'vol':(1.,.2),'maS':(1.,.3),'maD':(1.,.3),'sta':(.9,.3),'tg1':(1.,.4),'tg2':(1.,.4),'tg3':(1.,.4)}
scrivi('motovedetta.json',Q,dict(k=[KX,KY,KZ,OY],hu=[HU[k] for k in('b0','b1','be','wd','ps','e0','e1','pf','s1','se')],pav=PV,cru=dict(o=list(CR['o']),inc=CR['inc'],s=S_c),vol=VOL,avol=[list(v) for v in AV],man=[[-.39,1.67,1.62],[-.45,1.67,1.62]],rad=RA,eli=[[1.0,-1.02,-7.02],[-1.0,-1.02,-7.02]],far=[[1.12,3.60,1.25],[-1.12,3.60,1.25]],tg=[[-.93,2.93,1.98],[0,2.93,2.02],[.93,2.93,1.98]],varco=[ZR0,ZR1,round(wb(-1.8),4),round(ybordo(-1.8),4)],ponte=[round(ybordo(z),4) for z in np.linspace(ZP,8,33)],largo=[round(wb(z),4) for z in np.linspace(ZP,8,33)],panca=[.62,round(yp+.485,4),-3.42],sed=SED,albero=[0,yt+2.62,-2.70],lamp=[.27,yt+1.86,-2.60]),dist=.5,insieme=[(['bar','int'],['bar']),(['bar','int'],['int'])])
