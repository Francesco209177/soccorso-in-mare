"""La base operativa del soccorso: terrapieno attaccato al molo di levante con piazzola, hangar, palazzina con torre di controllo, traliccio, mezzi, deposito, pontile della motovedetta. Scrive base.json.
Origine sotto il centro della H, a livello del mare. x verso il largo, z lungo il molo verso la bocca del porto, y in alto. Piano della base a Y0.
Pezzi: bas edifici e piazzale, arr arredi che si vedono da vicino, hin interno dell'hangar e della torre, pon pontile (galleggia), rab antenna radar (gira), man manica a vento, ane anemometro,
n1 solo Nord (neve, slitta), n2 solo Tropici (palme in vaso, tettoia di foglie), n0 solo Riviera (oleandri), dec scritte trasparenti.
uso: python base3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER [veloce]"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='cemento asfalto muro fascia lamiera lamtet doghe vetroc finA finS bianco arancio petrolio giallo nero grigio acciaio allu gomma rosso verde blu luce led legno interno crusc cuscino telo cima ottone inox rete antis coperta scuro qua qual quas dec strisce neve verdes blus oliva giubba plastica terra foglia paglia pav lente tappeto chiaro imbott scarico rosa calce zocc parq piastr divano crema trasp vetro fume tasto cinghia tavola'.split()
exec(open(QUI+'/mezzi_kit.py').read());exec(open(QUI+'/interni_kit.py').read())
rg=np.random.default_rng(11);Y0=3.60;B='bas';D='arr';H='hin';LAMPA=[];LAMPB=[];SCH=[]
XA,XB,ZA,ZB=-18.5,17.5,-44.,16.        # bordo del terrapieno
su=lambda x,z,y=0.,rot=0.:Piano((x,Y0+y,z),(math.cos(rot),0,-math.sin(rot)),(-math.sin(rot),0,-math.cos(rot)))      # piano per terra: Z in alto; con rot 0 X e' il largo, Y va verso terra
def par(x,y,z,vers):  # piano verticale visto da fuori: vers '+z' '-z' '+x' '-x' e' da che parte guarda
    N={'+z':(0,0,1),'-z':(0,0,-1),'+x':(1,0,0),'-x':(-1,0,0)}[vers];return _terna((x,Y0+y,z),N)
def quad(n,P,mat):P=np.asarray(P,float);ar_(n,(P,[tuple(range(len(P)))],np.zeros((len(P),2))),mat,ang=30)
def facce(n,P,F,mat,ang=30):P=np.asarray(P,float);ar_(n,(P,F,np.zeros((len(P),2))),mat,ang=ang)
def blocco(n,x0,x1,y0,y1,z0,z1,mat,r=.03,seg=1):box(n,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),mat,min(r,(x1-x0)/2.1,(y1-y0)/2.1,(z1-z0)/2.1),seg)
def mura(n,pi,L,h,sp,mat,fori=(),dentro=None,ql=2.2):
    """parete larga 2L alta h nel piano pi (origine a terra, al centro), con buchi [(x0,x1,y0,y1)]: facce fuori e dentro, spallette. Suddivisa, cosi' la luce cotta e' morbida"""
    xs=sorted({-L,L,*[a for f in fori for a in f[:2]]});ys=sorted({0,h,*[a for f in fori for a in f[2:]]});P,F=[],[]
    fit=lambda v:[a for i in range(len(v)-1) for a in np.linspace(v[i],v[i+1],max(2,int((v[i+1]-v[i])/ql)+2))[:-1]]+[v[-1]];X=fit(xs);Y=fit(ys);bu=lambda x,y:any(a<x<b and c<y<e for a,b,c,e in fori)
    for fac,zz,m in((1,0,mat),(-1,-sp,dentro or mat)):
        P=[pi.p(x,y,zz) for x in X for y in Y];k=len(Y);F=[]
        for i in range(len(X)-1):
            for j in range(k-1):
                if bu((X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2):continue
                f=(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1);F.append(f if fac>0 else f[::-1])
        facce(n,P,F,m)
    for a,b,c,e in fori:
        for p,q in(((a,c),(b,c)),((b,c),(b,e)),((b,e),(a,e)),((a,e),(a,c))):quad(n,[pi.p(*p,0),pi.p(*p,-sp),pi.p(*q,-sp),pi.p(*q,0)][::-1],mat) if 0 else quad(n,[pi.p(*p,0),pi.p(*q,0),pi.p(*q,-sp),pi.p(*p,-sp)][::-1],mat)
    quad(n,[pi.p(-L,h,0),pi.p(L,h,0),pi.p(L,h,-sp),pi.p(-L,h,-sp)],mat);quad(n,[pi.p(-L,0,0),pi.p(-L,h,0),pi.p(-L,h,-sp),pi.p(-L,0,-sp)],mat);quad(n,[pi.p(L,h,0),pi.p(L,0,0),pi.p(L,0,-sp),pi.p(L,h,-sp)],mat)
def finestra(n,pi,x,y,hx,hy,acc=1,cam=(1,1),mat='bianco',sp=.12,dav=1,vet=0):
    """infisso con vetro arretrato, traversi e davanzale. acc 1: di notte e' accesa"""
    foro(n,pi,rett(hx,hy,.01,1),rett(hx-.055,hy-.055,.01,1),[(0,-sp*.7),(0,-sp*.25),(1,-sp*.25),(1,-sp*.7)],mat,x,y);quad('vet' if vet else n,[pi.p(x-hx,y-hy,-sp*.55),pi.p(x+hx,y-hy,-sp*.55),pi.p(x+hx,y+hy,-sp*.55),pi.p(x-hx,y+hy,-sp*.55)],'vetro' if vet else 'finA' if acc else 'finS')
    for i in range(1,cam[0]+1):box(n,pi.p(x-hx+2*hx*i/(cam[0]+1),y,-sp*.42),(.022,hy-.05,.022),mat,.004,1,pi.A)
    for j in range(1,cam[1]):box(n,pi.p(x,y-hy+2*hy*j/cam[1],-sp*.42),(hx-.05,.018,.020),mat,.004,1,pi.A)
    if dav:box(n,pi.p(x,y-hy-.03,.03),(hx+.09,.030,.075),'cemento',.008,1,pi.A)
def ringhiera(n,P,h=1.05,passo=1.6,mat='giallo',r=.021,rz=2):
    P=[np.asarray(p,float) for p in P]
    for a,b in zip(P,P[1:]):
        l=np.linalg.norm(b-a);k=max(1,int(round(l/passo)))
        for i in range(k+1):p=a+(b-a)*i/k;tubi(n,[p,p+(0,h,0)],r,mat,6)
        for j in range(rz):tubi(n,[a+(0,h*(j+1)/rz,0),b+(0,h*(j+1)/rz,0)],r*(1. if j==rz-1 else .7),mat,6)
def scritta(pi,x,y,hx,hy,nome,ris=260,z=.006):stampa(piana_(pi,x,y,z),hx,hy,nome,ris=ris)
def cartello(n,pi,x,y,hx,hy,nome,mat='qua',ris=320,cor='grigio',z=.0):prisma(n,pi,rett(hx+.03,hy+.03,.02,2),.035,cor,x,y,z,.006);eti(n,pi,x,y,hx,hy,nome,mat,z+.0362,ris)
def lampara(n,p,d,A=LAMPB,f=26.,r=.12,mat='luce'):  # proiettore: corpo, vetro acceso, luce cotta
    p=np.asarray(p,float);d=nor(d);q=_terna(p,d);box(n,p-d*.07,(.20,.15,.075),'nero',.02,1,q.A);[box(n,p-d*.155+q.X*x,(.006,.13,.022),'nero',.002,1,q.A) for x in np.linspace(-.15,.15,6)];prisma(n,q,rett(.18,.13,.02,2),.008,mat,0,0,.003,.002);tubi(n,[p-q.X*.215+(0,0,0),p-q.X*.215-d*.05-q.Y*.17,p+q.X*.215-d*.05-q.Y*.17,p+q.X*.215],.012,'grigio',6,10);A.append((tuple(p+d*.12),tuple(d),r,f))
def foglie_(n,o,d,su,l,w,mat,piega=.06):   # una foglia: punta, base, costa un po' incavata, due facce
    d=nor(d);k=nor(np.cross(d,su));u=np.cross(k,d);P=np.array([o,o+d*l*.42+k*w-u*l*piega*.2,o+d*l*.45-u*l*piega*.45-u*w*.35,o+d*l*.42-k*w-u*l*piega*.2,o+d*l-u*l*piega*1.6]);F=[(0,2,1),(0,3,2),(1,2,4),(2,3,4)];F=np.array(F+[f[::-1] for f in F]);ar_(n,(np.r_[P,P],np.r_[F[:4],F[4:]+5],np.zeros((10,2))),mat,ang=80)
# ---------- terrapieno: massicciata, banchina, cordoli, pozzetti, scale, parabordi
co=2.6;PT=[(XA,ZA),(XB-co,ZA),(XB,ZA+co),(XB,ZB-co),(XB-co,ZB),(XA,ZB)]
nx_,nz_=(26,42) if VEL else (44,72);g=np.array([[(x,Y0,z) for z in np.linspace(ZA,ZB,nz_)] for x in np.linspace(XA,XB,nx_)]);p=Pelle(g,sp=.05,mat='asfalto');p.N[:]=(0,1,0);a=p.P[p.T[0]];p.T=p.T if np.cross(a[1]-a[0],a[2]-a[0])[1]>0 else p.T[:,::-1]
d=p.taglia(np.maximum(p.x+p.z-(XB+ZB-co),p.x-p.z-(XB-ZA-co)));p.gr[~d]=9;zp=lambda:p.gr==0
def segno(cx,cz,hx,hz,mat):   # rettangolo dipinto per terra: quattro tagli dritti, spigoli netti anche se e' piu' stretto dei triangoli
    s=zp()&(np.abs(p.x[p.T].mean(1)-cx)<hx+2.2)&(np.abs(p.z[p.T].mean(1)-cz)<hz+2.2)
    for f in(lambda:p.x-cx-hx,lambda:cx-hx-p.x,lambda:p.z-cz-hz,lambda:cz-hz-p.z):s=p.taglia(f(),s)
    p.mt[s]=MI[mat]
dentro_r=lambda x0,x1,z0,z1:zp()&(p.x[p.T].mean(1)>x0)&(p.x[p.T].mean(1)<x1)&(p.z[p.T].mean(1)>z0)&(p.z[p.T].mean(1)<z1)
R=10.6;ot=lambda k=0.:np.maximum(np.maximum(np.abs(p.x),np.abs(p.z)),(np.abs(p.x)+np.abs(p.z))*.7071)-R*.96+k
p.dipingi(ot(-.55),'cemento',zp());p.dipingi(ot(0),'pav',zp())
p.riga(ot(.28),.14,'bianco',sel=zp());p.riga(np.hypot(p.x,p.z)-5.6,.30,'giallo',sel=zp())
for a in((-1.05,0,.22,1.75),(1.05,0,.22,1.75),(0,0,.83,.22)):segno(*a,'bianco')
p.dipingi(np.maximum(np.abs(p.x-6.5)-10.2,np.abs(p.z+19.2)-1.5),'cemento',zp())                                    # soglia dell'hangar
p.riga(p.x-3.2*sst(-12,-20,p.z),.075,'giallo',sel=dentro_r(-1,5,-20.9,-10.8))                 # linea di traino verso l'hangar
for x in(-15.8,-12.9,-10.0,-7.1):segno(x,-17.9,.055,2.7,'bianco')        # posti dei mezzi
segno(-5.3,-23.2,1.0,1.75,'giallo');segno(-5.3,-23.2,.90,1.65,'asfalto')
for k in range(5):p.riga(p.x+p.z*.7+23.6-1.0*k,.085,'giallo',sel=dentro_r(-6.2,-4.4,-24.85,-21.55))      # zona da tenere libera
for k in range(6):segno(-16.9+.62*k,-11.4,.17,1.25,'bianco')   # strisce pedonali
p.dipingi(np.maximum(np.abs(p.x-(XA+XB)/2)-30,-(np.minimum(np.minimum(p.x-XA,XB-p.x),np.minimum(p.z-ZA,ZB-p.z))-.55)),'cemento',zp()) if 0 else p.dipingi(np.minimum(np.minimum(np.minimum(p.x-XA,XB-p.x),np.minimum(p.z-ZA,ZB-p.z)),np.minimum(XB+ZB-co-p.x-p.z,XB-ZA-co-p.x+p.z)*.7071)-.55,'cemento',zp())
p.esce(B,p.gr==0)
yy=[Y0,Y0-.04,Y0-.55,Y0-.60,2.2,1.2,.5,-.2,-1.2,-7.];of=[-.0,.10,.10,.0,.0,.0,.0,.0,.0,.0]
for (a,b) in zip(PT,PT[1:]+PT[:1]):
    a,b=np.array(a),np.array(b);l=np.linalg.norm(b-a);t=(b-a)/l;nn=np.array((t[1],-t[0]));c=np.array(((XA+XB)/2,(ZA+ZB)/2));nn=nn if nn@((a+b)/2-c)>0 else -nn;k=max(2,int(l/3.0));P=np.array([[((a+(b-a)*i/k)+nn*o_).tolist()+[y] for y,o_ in zip(yy,of)] for i in range(k+1)])[:,:,[0,2,1]];g_=maglia(P);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(B,g_ if c_@np.array((nn[0],0,nn[1]))>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'cemento',ang=30)
    q=_terna((*(((a+b)/2)[:1]),Y0,((a+b)/2)[1]),(nn[0],0,nn[1]))
    if l>8:
        for i in range(int(l/6)):    # parabordi di gomma e catene
            x=-l/2+l*(i+.5)/int(l/6);torn(D,[(.16,-.75),(.24,-.75),(.24,.75),(.16,.75)],'gomma',q.p(x,-1.45,.26),(q.X,q.Z,-np.array((0,1.,0))),14);tubi(D,[q.p(x,-.7,.26),q.p(x-.12,-.35,.12),q.p(x-.16,-.12,.06)],.016,'acciaio',5,6)
def tetrapodo(n,o,s,seme):
    r=np.random.default_rng(seme);M=np.linalg.qr(r.normal(size=(3,3)))[0]
    for v in np.array([(0,1,0),(.943,-.333,0),(-.471,-.333,.816),(-.471,-.333,-.816)]):
        d=v@M;torn(n,[(.46*s,-.05*s),(.40*s,.35*s),(.27*s,1.10*s),(.20*s,1.16*s),(0,1.17*s)],'cemento',o,verso(d,(.3,1,.2)),9,50,(0,1))
k=0
for zz_ in np.arange(ZA-1.5,ZB+2.6,2.15):
    for j,(dx,y) in enumerate(((1.6,1.25),(3.5,.15),(5.3,-.9))):
        if rg.random()<.93:tetrapodo(B if j<2 else B,(XB+dx+rg.normal()*.25,y+rg.normal()*.25,zz_+j*.9+rg.normal()*.3),1.25+rg.random()*.25,k);k+=1
for xx_ in np.arange(-9.5,XB+1,2.15):
    for j,(dz,y) in enumerate(((1.6,1.0),(3.5,.05),(5.2,-.95))):
        if rg.random()<.93:tetrapodo(B,(xx_+j*.9+rg.normal()*.3,y+rg.normal()*.25,ZB+dz+rg.normal()*.25),1.25+rg.random()*.25,k);k+=1
for xx_ in np.arange(-13,XB+2,2.3):
    for j,(dz,y) in enumerate(((1.6,1.1),(3.4,.0))):
        if rg.random()<.93:tetrapodo(B,(xx_+j+rg.normal()*.3,y+rg.normal()*.25,ZA-dz+rg.normal()*.25),1.25+rg.random()*.25,k);k+=1
print('tetrapodi',k)
# muretto paraonde a mare, con la scritta che si legge dal largo; rete di sicurezza davanti alla piazzola
mura(B,par(XB-.10,0,-29,'+x'),14.4,1.35,.34,'muro');blocco(B,XB-.52,XB-.02,Y0+1.35,Y0+1.45,-43.4,-14.6,'fascia',.03)
mura(B,par((XA+XB)/2-1.2,0,ZA+.12,'-z'),16.8,1.35,.34,'muro');blocco(B,XA+.05,XB-2.4,Y0+1.35,Y0+1.45,ZA+.04,ZA+.54,'fascia',.03)
scritta(par(XB-.10,.72,-29,'+x'),0,0,11.5,.46,'gr|SOCCORSO DEL CORVO|#f3f2ec',90,.012)
def rete_s(a,b,nn):
    a,b,nn=[np.asarray(v,float) for v in(a,b,nn)];l=np.linalg.norm(b-a);k=int(round(l/2.2));up=np.array((0,1.,0))
    for i in range(k+1):p_=a+(b-a)*i/k;tubi(D,[p_-up*.40,p_+nn*1.45+up*.05],.035,'grigio',6)
    tubi(D,[a+nn*1.45+up*.05,b+nn*1.45+up*.05],.032,'giallo',7)
    for i in range(k*3+1):p_=a+(b-a)*i/(k*3);tubi(D,[p_-up*.32,p_+nn*.75-up*.22,p_+nn*1.45+up*.05],.008,'rete',4)
    for t in(.25,.5,.75):tubi(D,[a+nn*1.45*t+up*(-.34+.32*t*t),b+nn*1.45*t+up*(-.34+.32*t*t)],.008,'rete',4)
rete_s((XB,Y0,-14.0),(XB,Y0,ZB-co),(1,0,0));rete_s((XB-co,Y0,ZB),(-12.,Y0,ZB),(0,0,1));rete_s((XB,Y0,ZB-co),(XB-co,Y0,ZB),(.7071,0,.7071))
# caditoie, tombini, golfari di rizzaggio
for x,z in((-6.2,-12.4),(4,-12.4),(-14.5,-14.0),(12.6,-12.6)):q=su(x,z,.002);prisma(D,q,rett(.55,.22,.02,1),.006,'nero',0,0,0,.002);[box(D,q.p(-.48+.096*i,0,.007),(.016,.19,.004),'acciaio',.002,1,q.A) for i in range(11)]
for x,z in((-9,-22.8),(-2.6,-13.6),(15.2,-15.4)):q=su(x,z,.002);torn(D,[(.36,0),(.36,.008),(.31,.010),(.31,.006),(0,.006)],'grigio',q.o,q.A,26)
for a in np.arange(8)*PI/4+PI/8:q=su(math.cos(a)*7.6,math.sin(a)*7.6,.002);torn(D,[(.12,0),(.12,.006),(.09,.010),(.075,-.01),(0,-.01)],'acciaio',q.o,q.A,16);anello(D,.055,.010,'acciaio',q.p(0,0,.012),q.A,14,5)
# luci di bordo della piazzola e faretti bassi
LUP=[]
for i in range(8):
    a0,a1=i*PI/4+PI/8,(i+1)*PI/4+PI/8;R_=R*.96/math.cos(PI/8)*1.03
    for k_ in(0,.5):x=(math.cos(a0)*(1-k_)+math.cos(a1)*k_)*R_;z=(math.sin(a0)*(1-k_)+math.sin(a1)*k_)*R_;torn(D,[(.11,0),(.11,.02),(.075,.05),(.075,.10),(.045,.15),(0,.16)],'verde',(x,Y0,z),SU_,14);LUP.append([x,Y0+.16,z])
for x,z in((13.2,-13.0),(-13.2,12.2),(13.6,11.6),(-9.8,-10.6)):   # l'ultimo sta oltre la catena, fuori dalla corsia dell'ambulanza e dalla ripresa dell'arrivo
    tubi(D,[(x,Y0,z),(x,Y0+1.05,z)],.05,'giallo',8);d=nor(np.array((-x,-1.1,-z)));lampara(D,(x,Y0+1.18,z),d,LAMPB,30.,.12)
# ---------- hangar: portali d'acciaio, lamiera grecata, tetto a due falde coi lucernari, portoni scorrevoli mezzi aperti
HX0,HX1,HZ0,HZ1=-3.,16.,-41.,-20.5;HXC=(HX0+HX1)/2;HW=(HX1-HX0)/2;HE,HR=6.2,8.0;zc_=(HZ0+HZ1)/2;hl=(HZ1-HZ0)/2
for v,x in(('-x',HX0),('+x',HX1)):
    q=par(x,0,zc_,v);FF=[(a-1.35,a+1.35,3.7,5.2) for a in(-7.0,-2.4,2.4,7.0)]+([(-9.4,-8.2,0,2.15)] if v=='-x' else [])
    mura(B,q,hl,1.15,.30,'cemento',[(f[0],f[1],0,1.15) for f in FF if f[2]==0]);q2=par(x,1.15,zc_,v);mura(B,q2,hl,HE-1.15,.16,'lamiera',[(f[0],f[1],max(0,f[2]-1.15),f[3]-1.15) for f in FF],'chiaro')
    for f in FF:
        if f[2]>0:finestra(B,q,(f[0]+f[1])/2,(f[2]+f[3])/2,(f[1]-f[0])/2,(f[3]-f[2])/2,1,(3,1),'bianco',.16,0)
        else:prisma(B,q,rett(.60,1.075,.02,1),.06,'petrolio',(f[0]+f[1])/2,1.075,-.12,.008);quad(B,[q.p((f[0]+f[1])/2+a,1.55+b,-.055) for a,b in((-.2,-.25),(.2,-.25),(.2,.25),(-.2,.25))],'finA');tubi(D,[q.p((f[0]+f[1])/2+.45,1.0,-.05),q.p((f[0]+f[1])/2+.45,1.0,.01),q.p((f[0]+f[1])/2+.33,1.0,.01)],.012,'inox',6);LAMPA.append((q.p((f[0]+f[1])/2,2.55,.25),(0,-1,0),.06,2.4));box(D,q.p((f[0]+f[1])/2,2.6,.10),(.14,.05,.10),'luce',.02,1,q.A)
OV=6.75      # mezza apertura
for zz_,v in((HZ1,'+z'),(HZ0,'-z')):
    q=par(HXC,0,zz_,v);y=np.array;ap=[(-OV,OV,0,5.55)] if v=='+z' else [(-1.,1.,0,2.2)]
    mura(B,q,HW,HE,.18,'lamiera',ap,'chiaro');P=[q.p(-HW,HE,0),q.p(HW,HE,0),q.p(0,HR,0)];quad(B,P,'lamiera');quad(B,[a-q.Z*.18 for a in P][::-1],'chiaro')
    box(B,q.p(0,HE-.0,.06),(HW,.14,.05),'fascia',.02,1,q.A)
    if v=='-z':prisma(B,q,rett(.98,1.08,.02,1),.06,'petrolio',0,1.09,-.12,.008)
q=par(HXC,0,HZ1,'+z')
for s in(-1,1):   # due ante per lato, una dietro l'altra, sul binario
    for k_,(xa,xb) in enumerate(((OV-.75,OV+2.55),(OV-.35,OV+2.95))):
        xm=s*(xa+xb)/2;hw=(xb-xa)/2;zz_=.10+.14*k_;prisma(B,q,rett(hw,2.86,.01,1),.09,'lamiera' if k_==0 else 'petrolio',xm,2.90,zz_,.012)
        for y in(.35,2.0,3.9,5.4):box(B,q.p(xm,y,zz_+.10),(hw,.05,.022),'fascia',.01,1,q.A)
        finestra(B,q.sub(0,0,zz_+.095),xm,4.7,hw*.62,.36,1,(2,1),'bianco',.04,0)
        for x in(-hw*.7,hw*.7):torn(D,[(.10,-.03),(.10,.03)],'nero',q.p(xm+x,.10,zz_+.05),(q.Y,q.Z,q.X),14)
    box(B,q.p(s*(OV+1.4),5.92,.20),(3.1,.10,.18),'grigio',.02,1,q.A)
for z_ in(.10,.24):box(B,q.p(0,.004,z_+.05),(HW+.1,.006,.03),'acciaio',.002,1,q.A)
box(B,q.p(0,5.78,.20),(HW,.06,.16),'grigio',.02,1,q.A)
# insegna grande sul frontone, stemma, orologio, luci
prisma(B,q,rett(4.9,.50,.05,2),.10,'petrolio',0,6.55,0,.015);eti(B,q,0,6.55,4.75,.42,'insegna|HANGAR  A-04|#f3f2ec|#0b3c48','qual',.1015,190);eti(B,q,0,7.42,.42,.42,'stemma','qual',.012,420,cerchio(.42,28))
for x in(-5.2,-1.75,1.75,5.2):
    p_=q.p(x,6.12,.75);tubi(D,[q.p(x,6.30,.0),q.p(x,6.42,.35),p_+(0,.10,0)],.025,'grigio',7,10);torn(D,[(.04,.10),(.09,.06),(.21,-.05),(.205,-.055),(0,.0)],'petrolio',p_,SU_,18,50,(0,0));torn(D,[(.17,-.035),(0,-.045)],'luce',p_,SU_,14,40,(0,1));LAMPA.append((tuple(p_-(0,.10,0)),(0,-1,.10),.12,15.))
# tetto: falde, lucernari, colmo, gronde, sfiati, scritta per chi vola
for s in(-1,1):
    a=np.array((HXC,Y0+HR+.05,0.));b=np.array((HXC+s*(HW+.35),Y0+HE-.06,0.));Zt=np.linspace(HZ0-.35,HZ1+.75,12);r=np.array([[a+(b-a)*t+(0,0,z) for z in Zt] for t in np.linspace(0,1,6)]);nn=nor(np.array((s*(HR-HE),HW,0)))
    for o_,rv,m in((0,0,'lamtet'),(-.10,1,'chiaro')):g_=maglia(r+nn*o_);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ok=(c_[1]>0)!=bool(rv);ar_(B,g_ if ok else (g_[0],[f[::-1] for f in g_[1]],g_[2]),m,ang=30)
    for zz_ in(HZ0-.35,HZ1+.75):box(B,(a+b)/2+nn*-.05+(0,0,zz_),(np.linalg.norm(b-a)/2,.11,.035),'fascia',.01,1,(nor(b-a),nn,(0,0,1)))
    tubi(B,[(b[0]+s*.06,b[1]-.02,z) for z in(HZ0-.35,HZ1+.75)],.085,'grigio',10);[tubi(B,[(b[0]+s*.06,b[1]-.06,z),(b[0]-s*.22,b[1]-.40,z),(b[0]-s*.22,Y0+.15,z)],.055,'grigio',8,12) for z in(HZ0+.4,HZ1-.5)]
    for zz_ in(-37.,-31.,-25.):q2=Piano(a+(b-a)*.52+(0,0,zz_)+nn*.01,(0,0,-s) if 0 else np.cross(nn,(0,0,1))*0+(0,0,1.),nor(a-b));q2=q2 if q2.Z@nn>0 else Piano(q2.o,-q2.X,q2.Y);foro(B,q2,rett(1.15,.95,.04,2),rett(1.02,.82,.03,2),[(0,0),(0,.12),(.4,.15),(1,.13),(1,.04)],'bianco');quad(B,[q2.p(x,y,.07) for x,y in((-1.03,-.83),(1.03,-.83),(1.03,.83),(-1.03,.83))],'finA')
box(B,(HXC,Y0+HR+.09,zc_+.2),(.24,.05,hl+.55),'fascia',.03)
for zz_ in(-34.,-28.):torn(B,[(.26,-.1),(.26,.25),(.18,.30),(.18,.50),(.36,.54),(.38,.66),(.22,.78),(0,.80)],'grigio',(HXC,Y0+HR+.10,zz_),SU_,20)
for s_ in(-1,1):stampa(lambda a,b,s_=s_:((HXC+s_*(4.9-b*.98),Y0+HR+.05-(HR-HE+.11)*(4.9-b*.98)/(HW+.35)+.06,zc_-s_*a),nor(np.array((s_*(HR-HE),HW,0)))),6.6,1.35,'gr|SOCCORSO|#f3f2ec',2,1,75)
# interno: pavimento verniciato, portali, travi, lampade a campana, scaffali, banchi, paranco, motore sul cavalletto
piana(H,HX0+.2,HX1-.2,HZ0+.2,HZ1+.1,Y0+.012,'pav',12 if VEL else 18,12 if VEL else 20)
for zz_ in np.linspace(HZ0+.35,HZ1-.35,6):
    for s in(-1,1):blocco(H,HXC+s*(HW-.22)-.11,HXC+s*(HW-.22)+.11,Y0,Y0+HE-.15,zz_-.10,zz_+.10,'grigio',.01);a=np.array((HXC+s*(HW-.22),Y0+HE-.25,zz_));b=np.array((HXC,Y0+HR-.28,zz_));box(H,(a+b)/2,(np.linalg.norm(b-a)/2,.15,.09),'grigio',.01,1,(nor(b-a),np.cross((0,0,1),nor(b-a)),(0,0,1)))
for zz_ in(-37.5,-31.,-24.5):
    for x in(HXC-4.6,HXC+4.6):p_=np.array((x,Y0+5.7,zz_));tubi(H,[p_+(0,.25,0),p_+(0,1.1,0)],.008,'nero',5);torn(H,[(.05,.25),(.10,.20),(.34,-.05),(.335,-.06),(0,.0)],'petrolio',p_,SU_,20,50,(0,0));torn(H,[(.29,-.03),(0,-.045)],'luce',p_,SU_,16,40,(0,1));LAMPA.append((tuple(p_-(0,.10,0)),(0,-1,0),.20,21.))
box(H,(HXC,Y0+5.85,-33.),(HW-.35,.13,.10),'giallo',.02);box(H,(HXC-2.5,Y0+5.62,-33.),(.30,.14,.20),'rosso',.03);tubi(H,[(HXC-2.5,Y0+5.5,-33.),(HXC-2.5,Y0+3.5,-33.)],.012,'acciaio',5);tubi(H,[(HXC-2.5,Y0+3.5,-33.),(HXC-2.42,Y0+3.35,-33.),(HXC-2.5,Y0+3.22,-33.),(HXC-2.58,Y0+3.30,-33.)],.022,'giallo',7,10)
q=par(HXC,0,HZ0+.19,'+z')     # parete di fondo: stemma grande, scritte, bacheche
eti(H,q,-4.6,4.2,1.30,1.30,'stemma','qua',.004,240,cerchio(1.30,40));eti(H,q,2.4,4.55,4.3,.36,'insegna|QUALCUNO CI ASPETTA|#0b3c48|#c9cdca','qua',.004,150);eti(H,q,2.4,3.75,3.4,.22,'insegna|SOCCORSO DEL CORVO, SQUADRA ALBATRO|#dd3d0c|#c9cdca','qua',.004,150)
def banco(n,x,z,vers,L=1.5):
    q=par(x,0,z,vers);box(n,q.p(0,.88,.38),(L,.035,.38),'legno',.01,1,q.A);[box(n,q.p(a,.43,.38),(.03,.43,.34),'grigio',.01,1,q.A) for a in(-L+.05,0,L-.05)];[prisma(n,Piano(q.p(a,.60-.20*j,.70),q.X,q.Y),rett(L*.42,.085,.01,1),.02,'rosso' if a<0 else 'petrolio',0,0,0,.005) for a in(-L*.5,L*.5) for j in range(3)]
    prisma(n,q,rett(L,.55,.02,1),.03,'grigio',0,1.75,0,.006);torn(n,[(.10,0),(.10,.05),(.05,.07),(.05,.14)],'blus',q.p(-L*.72,.915,.40),SU_,14);box(n,q.p(-L*.72,1.10,.40),(.05,.045,.14),'blus',.01,1,q.A)
    for i in range(9):x_=-L*.8+L*1.6*i/8;tubi(n,[q.p(x_,1.55+.05*(i%3),.04),q.p(x_,1.95+.06*(i%2),.04)],.012+.005*(i%2),('acciaio','rosso','acciaio','giallo')[i%4],5);box(n,q.p(x_,1.98+.06*(i%2),.045),(.022,.04,.014),'acciaio',.004,1,q.A)
    LAMPA.append((q.p(0,2.35,.40),(0,-1,0),.10,3.2));box(n,q.p(0,2.40,.40),(.60,.025,.06),'luce',.01,1,q.A);tubi(n,[q.p(0,2.42,.40),q.p(0,2.44,0)],.012,'nero',5)
banco(H,HX0+.32,-27.5,'+x');banco(H,HX0+.32,-32.0,'+x');banco(H,HXC+4.6,HZ0+.34,'+z',1.8)
for x in(HX1-.75,):    # scaffali con le casse
    for zz_ in(-37.5,-34.2):
        for y in(.15,1.05,1.95,2.85):box(H,(x,Y0+y,zz_),(.42,.025,1.35),'grigio',.006)
        for a in(-.40,.40):
            for b in(-1.33,1.33):box(H,(x+a,Y0+1.5,zz_+b),(.025,1.5,.025),'arancio',.004)
        for y in(.18,1.08,1.98):
            for i in range(4):
                if rg.random()<.86:h=.16+.18*rg.random();box(H,(x+rg.normal()*.03,Y0+y+h,zz_-.98+.65*i),(.32,h,.26),('telo','petrolio','grigio','legno','blus','giallo')[int(rg.random()*6)],.02)
        [rotolo(H,(x,Y0+2.95+.05*i,zz_-.6+1.2*(i%2)),SU_,.30,.022,5,'cima',2) for i in range(2)]
for i in range(3):  # pale di ricambio alla parete, bombole, estintori carrellati, armadi degli attrezzi
    box(H,(HX1-.36-.0,Y0+3.95+.40*i,-29.0),(.05,.16,4.3),'nero',.03,2);box(H,(HX1-.36,Y0+3.95+.40*i,-25.0),(.052,.162,.25),'giallo',.03,2)
for zz_ in(-32.2,-26.):box(H,(HX1-.30,Y0+4.3,zz_),(.12,.72,.05),'grigio',.01)
for i in range(5):torn(H,[(0,0),(.115,0),(.115,1.15),(.08,1.27),(.03,1.32),(.03,1.42),(0,1.42)],('verdes','blus','grigio','verdes','nero')[i],(HX0+.55,Y0,-35.3-.27*i),SU_,14)
box(H,(HX0+.42,Y0+1.05,-35.85),(.02,.03,.80),'giallo',.004)
for i,zz_ in enumerate((-38.2,-39.2)):blocco(H,HX0+.3,HX0+.95,Y0+.05,Y0+1.95,zz_-.46,zz_+.46,'petrolio' if i else 'grigio',.02);eti(H,par(HX0+.955,1.55,zz_,'+x'),0,0,.36,.10,'t|'+('IMBRACATURE' if i else 'RICAMBI')+'|b|n','qua',.002,420)
# trattorino da traino, carrello degli attrezzi, scaletta di manutenzione, motore sul cavalletto
def ruota(n,p_,r,w,A=VX,cer='bianco'):torn(n,[(r*.55,-w),(r*.92,-w),(r,-w*.7),(r,w*.7),(r*.92,w),(r*.55,w)],'gomma',p_,A,20,45,(0,0));torn(n,[(0,-w*.7),(r*.56,-w*.8),(r*.56,w*.8),(r*.42,w*.5),(r*.18,w*.6),(r*.15,w*.85),(0,w*.9)],cer,p_,A,16)
def trattorino(n,x,z,rot):
    q=su(x,z,0,rot);A=q.A;box(n,q.p(0,0,.52),(.62,1.25,.22),'giallo',.08,3,A);box(n,q.p(0,.55,.86),(.55,.62,.16),'giallo',.10,3,A);box(n,q.p(0,-.45,.80),(.50,.10,.12),'nero',.03,2,A);cuscino_(n,q.p(0,-.55,.92),(.42,.24,.08),'cuscino',A);cuscino_(n,q.p(0,-.80,1.18),(.42,.07,.24),'cuscino',A);tubi(n,[q.p(0,.02,.95),q.p(0,-.14,1.22)],.022,'nero',7);anello(n,.17,.015,'nero',q.p(0,-.16,1.24),(q.X,nor(q.Z*.9+q.Y*.35),nor(q.Y*-.9+q.Z*.35)),20,6)
    for a in(-1,1):
        for b in(-1,1):ruota(n,q.p(a*.58,b*.82,.30),.30,.11,(q.Y,q.Z,q.X))
        torn(n,[(.07,0),(.07,.03),(0,.04)],'luce',q.p(a*.38,1.27,.66),(q.X,q.Z,-np.cross(q.X,q.Z)*-1) if 0 else verso(q.Y),12)
    torn(n,[(.07,0),(.075,.05),(.05,.13),(0,.14)],'arancio',q.p(.35,-1.0,1.40),SU_,12);tubi(n,[q.p(.35,-1.0,.7),q.p(.35,-1.0,1.4)],.015,'nero',5);box(n,q.p(0,-1.35,.42),(.10,.14,.06),'nero',.02,1,A);eti(n,Piano(q.p(.625,.0,.55),q.Y,q.Z),0,0,.40,.09,'t|TRAINO|n|g','qua',.002,380)
trattorino(H,12.3,-22.9,-1.15)
q=su(HXC+3.6,-36.4,0,.5)
for a in(-1,1):tubi(H,[q.p(a*.45,-.7,.08),q.p(a*.45,.7,.08)],.035,'giallo',7);tubi(H,[q.p(a*.45,-.45,.08),q.p(a*.28,-.35,.85)],.03,'giallo',7);tubi(H,[q.p(a*.45,.45,.08),q.p(a*.28,.35,.85)],.03,'giallo',7);[torn(H,[(.07,-.03),(.07,.03)],'nero',q.p(a*.45,b,.05),VX,12) for b in(-.7,.7)]
torn(H,[(.16,-.85),(.22,-.80),(.24,-.45),(.30,-.40),(.30,-.05),(.24,.0),(.24,.35),(.20,.42),(.20,.80),(.14,.85)],'inox',q.p(0,0,1.05),(q.X,-q.Z,q.Y),24,40);[tubi(H,[q.p(.22*math.cos(a),-.35,1.05+.22*math.sin(a)),q.p(.32*math.cos(a+.3),0,1.05+.32*math.sin(a+.3)),q.p(.24*math.cos(a+.2),.5,1.05+.24*math.sin(a+.2))],.016,('nero','rosso','acciaio')[i%3],5,12) for i,a in enumerate(np.linspace(0,5.4,7))]
for x,zz_,rot in((HXC-1.8,-38.6,0.),):   # scala con pianerottolo
    q=su(x,zz_,0,rot)
    for a in(-1,1):
        for b in(-1,1):tubi(H,[q.p(a*.75,b*.8,0),q.p(a*.60,b*.65,2.1)],.03,'giallo',7)
        tubi(H,[q.p(a*.6,-.65,2.1),q.p(a*.6,-.65,3.05),q.p(a*.6,.65,3.05),q.p(a*.6,.65,2.1)],.022,'giallo',7);tubi(H,[q.p(a*.38,.70,0),q.p(a*.38,.70,2.12)] if 0 else [q.p(a*.38,1.55,0),q.p(a*.38,.68,2.1)],.025,'giallo',7)
    box(H,q.p(0,0,2.1),(.65,.70,.03),'antis',.01,1,q.A);[box(H,q.p(0,1.55-.87*k_/8,2.1*k_/8),(.38,.09,.015),'allu',.005,1,q.A) for k_ in range(1,8)]
for i in range(6):torn(H,[(0,0),(.29,0),(.30,.02),(.30,.28),(.31,.30),(.30,.32),(.30,.58),(.31,.60),(.30,.62),(.30,.86),(.29,.88),(0,.87)],('petrolio','rosso','petrolio','giallo','petrolio','rosso')[i],(HX1-1.0-.65*(i%2),Y0+.0,-22.0-.68*(i//2)),SU_,22)
box(H,(2.2,Y0+.45,-39.6),(.62,.45,.40),'rosso',.03,2);torn(H,[(.26,-.55),(.28,-.5),(.28,.5),(.26,.55)],'rosso',(2.2,Y0+1.18,-39.6),VX,20);ruota(H,(1.7,Y0+.18,-39.1),.18,.05);ruota(H,(2.7,Y0+.18,-39.1),.18,.05)   # compressore
exec(open(QUI+'/base_hangar.py').read())
# ---------- palazzina: due piani, balcone, scala esterna; torre con la sala di controllo a vetri inclinati
OX0,OX1,OZ0,OZ1=-17.6,-6.0,-41.2,-25.0;OXC,OZC=(OX0+OX1)/2,(OZ0+OZ1)/2;OW,OL=(OX1-OX0)/2,(OZ1-OZ0)/2;P1,P2=3.35,6.60
fin=lambda L,y0,y1,w,k,salta=():[(-L+2*L*(i+.5)/k-w,-L+2*L*(i+.5)/k+w,y0,y1) for i in range(k) if i not in salta]
FA={'+z':(OXC,OZ1,OW,[(-5.3,-2.5,0,2.75),(-1.75,-.45,0,2.35),(.55,1.9,1.0,2.35),(2.9,4.3,1.0,2.35)]),'-z':(OXC,OZ0,OW,fin(OW,1.0,2.35,.65,4)),'-x':(OX0,OZC,OL,fin(OL,1.0,2.35,.75,5,(2,))+[(-.62,.62,0,2.35)]),'+x':(OX1,OZC,OL,fin(OL,1.0,2.35,.70,5))}
for v,(x,z,L,F1) in FA.items():
    cx,cz=(x,z);q=par(cx,0,cz,v);F2=fin(L,P1+.95,P1+2.35,.70,4 if L<7 else 6)
    if v=='+z':F2=[(-5.0,-3.6,P1+.95,P1+2.35),(-2.9,-1.5,P1+.05,P1+2.35),(-.9,.5,P1+.95,P1+2.35)]
    mura(B,q,L,P1,.28,'muro',F1,'interno');mura(B,par(cx,P1,cz,v),L,P2-P1,.28,'doghe',[(a,b,c-P1,e-P1) for a,b,c,e in F2],'interno')
    box(B,q.p(0,P1,.03),(L+.03,.10,.05),'fascia',.015,1,q.A);a_=-L-.02
    for f in sorted([f for f in F1 if f[2]<.1 and v in('+z','-x')])+[(L+.02,L+.02,0,0)]:box(B,q.p((a_+f[0])/2,.16,.025),((f[0]-a_)/2,.16,.03),'cemento',.01,1,q.A);a_=f[1]
    for f in F1+F2:
        a,b,c,e=f;xm,ym,hx,hy=(a+b)/2,(c+e)/2,(b-a)/2,(e-c)/2
        ve=c<P1 and(v=='+z' or v=='+x' and xm<1. or v=='-x' and xm>-4.)     # le stanze vere hanno vetri veri
        if c>0 and c!=P1+.05:finestra(B,q,xm,ym,hx,hy,int(rg.random()<.72),(1,1),'bianco',.24,1,ve)
        elif hx>1:  # portone del garage dell'ambulanza, mezzo alzato
            [box(B,q.p(xm,2.42+.30*k_,-.14),(hx,.145,.03),'bianco',.01,1,q.A) for k_ in range(2)];box(B,q.p(xm,2.26,-.13),(hx,.03,.045),'nero',.01,1,q.A);foro(B,q,rett(hx+.12,hy+.06,.01,1),rett(hx,hy,.01,1),[(0,0),(0,.04),(1,.04),(1,0)],'fascia',xm,ym);pass
        elif v=='+z' and c<.1:   # ingresso: le ante di vetro stanno in base_sede.py
            box(B,q.p(xm,2.62,.55),(1.05,.05,.60),'petrolio',.02,1,q.A);[tubi(D,[q.p(xm+t*.95,2.66,1.05),q.p(xm+t*.95,3.25,.02)],.012,'inox',5) for t in(-1,1)];LAMPA.append((q.p(xm,2.50,.55),(0,-1,0),.08,4.5));box(D,q.p(xm,2.555,.55),(.30,.012,.10),'luce',.004,1,q.A)
        else:
            foro(B,q,rett(hx,hy,.01,1),rett(hx-.07,hy-.06,.01,1),[(0,-.18),(0,.02),(1,.02),(1,-.18)],'bianco',xm,ym);quad(B,[q.p(xm+a_,ym+b_,-.12) for a_,b_ in((-hx,-hy),(hx,-hy),(hx,hy),(-hx,hy))],'finA');box(B,q.p(xm,ym,-.10),(.03,hy-.05,.02),'bianco',.005,1,q.A);[tubi(D,[q.p(xm+t*.09,ym-.25,-.09),q.p(xm+t*.09,ym-.25,-.03),q.p(xm+t*.09,ym+.25,-.03),q.p(xm+t*.09,ym+.25,-.09)],.013,'inox',6,10) for t in(-1,1)]
            if c<.1:box(B,q.p(xm,2.62,.55),(1.05,.05,.60),'petrolio',.02,1,q.A);[tubi(D,[q.p(xm+t*.95,2.66,1.05),q.p(xm+t*.95,3.25,.02)],.012,'inox',5) for t in(-1,1)];LAMPA.append((q.p(xm,2.50,.55),(0,-1,0),.08,4.5));box(D,q.p(xm,2.555,.55),(.30,.012,.10),'luce',.004,1,q.A)
# solai e tetto piano con parapetto, pannelli solari, condizionatori, antenne paraboliche
for y in(.02,P1,P2):r=np.array([[(x,Y0+y,z) for z in np.linspace(OZ0+.05,OZ1-.05,8)] for x in np.linspace(OX0+.05,OX1-.05,6)]);g_=maglia(r);[ar_(B,g_ if (np.cross(g_[0][g_[1][0][1]]-g_[0][g_[1][0][0]],g_[0][g_[1][0][2]]-g_[0][g_[1][0][0]])[1]>0)==bool(k_) else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'cemento' if y>4 else 'interno') for k_ in(1,)]
for v,(x,z,L,_) in FA.items():mura(B,par(x,P2,z,v),L,.62,.24,'doghe');box(B,par(x,P2,z,v).p(0,.66,-.10),(L+.06,.045,.19),'fascia',.015,1,par(x,0,z,v).A)
for i in range(3):
    for j in range(2):q=Piano((-15.6+2.2*i,Y0+P2+.62,-38.8+2.7*j),(1,0,0),(0,.50,-.866) if 0 else (0,.50,.866)*np.array((1,1,-1)));prisma(D,q,rett(1.02,.86,.01,1),.04,'allu',0,0,0,.004);prisma(D,q,rett(.98,.82,.005,1),.006,'blus',0,0,.038,.001);[box(D,q.p(-.98+.327*k_,0,.0455),(.006,.82,.001),'allu',.0005,1,q.A) for k_ in range(1,6)];[tubi(D,[q.p(a,-.7,0),q.p(a,-.7,0)*np.array((1,0,1))+np.array((0,Y0+P2+.02,0))],.02,'allu',5) for a in(-.8,.8)];[tubi(D,[q.p(a,.7,0),q.p(a,.7,0)*np.array((1,0,1))+np.array((0,Y0+P2+.02,0))],.02,'allu',5) for a in(-.8,.8)]
for i in range(2):x,z=-8.2,-38.8+1.9*i;blocco(D,x-.55,x+.55,Y0+P2+.12,Y0+P2+1.0,z-.42,z+.42,'chiaro',.03);q=par(x+.55,P2+.56,z,'+x');torn(D,[(.34,0),(.34,.03),(.30,.04)],'nero',q.o,q.A,22,40,(0,0));[tubi(D,[q.p(math.cos(a)*.06,math.sin(a)*.06,.03),q.p(math.cos(a)*.31,math.sin(a)*.31,.03)],.006,'acciaio',4) for a in np.arange(10)*PI/5];torn(D,[(.30,.004),(0,.004)],'nero',q.o,q.A,18,40,(0,1))
def parabola(n,p_,d,r):d=nor(d);A=verso(d);torn(n,[(r*t,-r*.28*(1-t*t)) for t in(1,.86,.6,.3,0)],'bianco',p_,A,24,60,(0,0));torn(n,[(r*t,-r*.28*(1-t*t)-.02) for t in(0,.3,.6,.86,1.01)],'bianco',p_,A,24,60,(0,0));f=np.asarray(p_,float)+d*r*.75;[tubi(n,[np.asarray(p_)+(np.asarray(A[0])*math.cos(a)+np.asarray(A[1])*math.sin(a))*r*.95,f],.010,'acciaio',5) for a in(PI/2,PI/2+2.1,PI/2-2.1)];torn(n,[(.05,-.06),(.06,.04),(0,.06)],'grigio',f,verso(-d),10)
for x,z,r_ in((-14.6,-27.2,.75),(-16.3,-29.6,.55)):tubi(D,[(x,Y0+P2,z),(x,Y0+P2+1.1,z)],.05,'grigio',8);parabola(D,np.array((x,Y0+P2+1.25,z)),(-.35,.75,.55),r_)
# balcone sul davanti, scala esterna sul fianco di levante
q=par(-13.9,P1,OZ1,'+z');box(B,q.p(.2,-.06,.70),(2.6,.08,.70),'cemento',.02,1,q.A);ringhiera(D,[q.p(-2.35,.02,0),q.p(-2.35,.02,1.35),q.p(2.75,.02,1.35),q.p(2.75,.02,0)],1.05,.85,'bianco',.018,3)
for i in range(18):y=P1*(i+1)/18;x=OX1+.62;z=-38.6+.30*i;box(D,(x,Y0+y-.03,z),(.52,.022,.155),'allu',.005)
for s in(.08,1.16):tubi(D,[(OX1+s,Y0-.1+.12,-38.9),(OX1+s,Y0+P1,-33.35),(OX1+s,Y0+P1,-32.2)],.045,'petrolio',7);ringhiera(D,[(OX1+s,Y0+.05,-38.8),(OX1+s,Y0+P1,-33.4),(OX1+s,Y0+P1,-32.2)],1.0,1.5,'petrolio',.018,2) if s>1 else None
box(D,(OX1+.62,Y0+P1-.03,-32.75),(.56,.03,.62),'allu',.006)
# insegne della palazzina
q=par(OXC,0,OZ1,'+z');prisma(B,q,rett(2.9,.36,.04,2),.08,'petrolio',1.05+1.2,5.55,0,.012);eti(B,q,2.25,5.55,2.8,.30,'dove|#f3f2ec|#0b3c48','qual',.0815,260);eti(B,q,-3.9,3.02,1.35,.20,'insegna|AMBULANZA|#c81a0e|#f3f2ec','qua',.004,260);eti(B,q,-1.1,2.85,.60,.12,'insegna|SALA OPERATIVA|#f3f2ec|#0b3c48','qual',.004,420)
for v in('-x',):q=par(OX0,0,OZC,v);prisma(B,q,rett(1.25,1.25,.0,1) if 0 else cerchio(1.15,36),.06,'bianco',5.6,5.0,0,.012);eti(B,q,5.6,5.0,1.10,1.10,'stemma','qual',.0615,240,cerchio(1.10,36));prisma(B,q,rett(3.6,.42,.04,2),.08,'petrolio',-1.0,5.95,0,.012);eti(B,q,-1.0,5.95,3.5,.36,'dove|#f3f2ec|#0b3c48','qual',.0815,230)
# torre
H='tor'
TX0,TX1,TZ0,TZ1=-12.4,-6.0,-31.4,-25.0;TC=np.array(((TX0+TX1)/2,(TZ0+TZ1)/2));TW=(TX1-TX0)/2;T1=8.6;T2=11.35
for v,(x,z) in {'+z':(TC[0],TZ1+.02),'-z':(TC[0],TZ0),'+x':(TX1+.02,TC[1]),'-x':(TX0,TC[1])}.items():
    q=par(x,P2-.3,z,v);mura(B,q,TW,T1-P2+.3,.22,'muro',[(-.45,.45,.75,1.85)] if v in('+z','+x') else ())
    if v in('+z','+x'):finestra(B,q,0,1.30,.45,.55,1,(1,1),'bianco',.2)
def anq(y,w):return [(TC[0]+a*w,Y0+y,TC[1]+b*w) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
cb=.72;ot8=lambda y,w:[(TC[0]+a*w,Y0+y,TC[1]+b*w) for a,b in((-1,-cb),(-cb,-1),(cb,-1),(1,-cb),(1,cb),(cb,1),(-cb,1),(-1,cb))]
def fascia8(y0,w0,y1,w1,mat,n=B,inv=0):
    a,b=ot8(y0,w0),ot8(y1,w1)
    for i in range(8):P=[a[i],b[i],b[(i+1)%8],a[(i+1)%8]];quad(n,P if not inv else P[::-1],mat)
for y0,w0,y1,w1,m in((T1-.25,TW+.0,T1-.25,TW+1.10,'cemento'),(T1-.25,TW+1.10,T1,TW+1.10,'fascia')):fascia8(y0,w0,y1,w1,m)
quad(B,[tuple(p_) for p_ in ot8(T1,TW+1.10)][::-1],'antis') if 0 else facce(B,ot8(T1,TW+1.10),[tuple(range(8))[::-1]],'antis')
ringhiera(D,[p_ for p_ in ot8(T1,TW+1.02)]+[ot8(T1,TW+1.02)[0]],1.0,1.3,'bianco',.018,3)
W0,W1=TW-.35,TW+.12     # vetri inclinati in fuori
fascia8(T1,W0,T1+.72,W0+.02,'muro');fascia8(T1,W0-.15,T1+.72,W0-.13,'crusc',H,1);fascia8(T1+.72,W0+.02,T2,W1+.10,'vetroc',B)
a,b=ot8(T1+.72,W0+.02),ot8(T2,W1+.10)
for i in range(8):
    tubi(B,[a[i],b[i]],.055,'fascia',7);p_,q_,r_,s_=[np.array(v_) for v_ in(a[i],a[(i+1)%8],b[i],b[(i+1)%8])];l=np.linalg.norm(q_-p_);k_=max(1,int(round(l/1.35)));[tubi(B,[p_+(q_-p_)*j/k_,r_+(s_-r_)*j/k_],.028,'fascia',6) for j in range(1,k_)];tubi(B,[p_,q_],.045,'fascia',7)
fascia8(T2,W1+.10,T2,W1+.75,'bianco');fascia8(T2,W1+.75,T2+.32,W1+.75,'fascia');facce(B,ot8(T2+.32,W1+.75),[tuple(range(8))[::-1]],'cemento');facce(H,ot8(T2-.02,W1+.08),[tuple(range(8))],'chiaro');facce(H,ot8(T1+.012,W0-.14),[tuple(range(8))[::-1]],'tappeto')
LAMPA.append(((TC[0],Y0+T2-.15,TC[1]),(0,-1,0),.5,7.));torn(H,[(.30,0),(.30,.03),(0,.035)],'luce',(TC[0],Y0+T2-.06,TC[1]),((1,0,0),(0,0,1),(0,-1,0)),20)

# dentro la sala: consolle ad arco verso la piazzola e il mare, schermi vivi, sedie, carta alla parete
for i,(v,off) in enumerate((('-z',-2.05),('-x',-2.05))):    # consolle lungo i lati +z e +x: chi ci lavora guarda fuori
    for k_ in range(3):
        c_=-1.45+1.45*k_;p_=(TC[0]+c_,T1,TC[1]-off) if v=='-z' else (TC[0]-off,T1,TC[1]+c_);q=par(*p_,v);box(H,q.p(0,.72,.34),(.72,.03,.36),'legno' if 0 else 'crusc',.01,1,q.A);box(H,q.p(0,.36,.20),(.70,.36,.16),'crusc',.01,1,q.A)
        qs=q.sub(0,1.00,.16,pic=-.22);cornicetta(H,qs,0,0,.40,.235,.425,.262,.030,'nero',0,.01,.004,.008);SCH.append([qs.p(0,0,.023),qs.X,qs.Y,.40,.235]);box(H,qs.p(0,0,-.012),(.41,.25,.014),'nero',.01,1,qs.A);LAMPA.append((qs.p(0,0,.12),tuple(qs.Z),.15,.35))
        prisma(H,Piano(q.p(0,.752,.50),q.X,-q.Z),rett(.24,.085,.01,1),.014,'nero',0,0,0,.004);cornetta(H,Piano(q.p(.50,.752,.44),q.X,-q.Z),0,0,'nero',None,.3,.075) if k_%2==0 else tazza(H,q.p(.48,.752,.46),.038,.09,'bianco')
        o_=q.p(0,0,1.05);torn(H,[(.27,0),(.27,.03),(.04,.06),(.04,.40)],'nero',o_,SU_,14);cuscino_(H,o_+np.array((0,.45,0)),(.24,.24,.05),'cuscino',AX);n_=q.Z;cuscino_(H,o_+n_*.24+np.array((0,.80,0)),(.22,.27,.045),'cuscino',(q.X,q.Y,q.Z))
q=par(TC[0],T1,TC[1]-2.18,'+z');prisma(H,q,rett(1.35,.62,.02,1),.03,'nero',0,1.50,0,.006);eti(H,q,0,1.50,1.30,.58,'nautica|2','qual',.038,420)
torn(H,[(.12,0),(.145,.34),(.155,.35),(.150,.36),(.140,.345),(.118,.02),(0,.02)],'grigio',(TC[0]+1.75,Y0+T1,TC[1]-2.05),SU_,20)
# mobile basso coi raccoglitori sotto la carta, stampante, pianta; cuffie, lampade da tavolo, binocolo grande, botola della scala col parapetto
YT=Y0+T1+.012;q=Piano((TC[0],YT,TC[1]-2.10),(1,0,0),(0,1,0));box(H,q.p(0,.40,.16),(1.20,.40,.17),'crusc',.01,1,q.A);box(H,q.p(0,.815,.16),(1.23,.016,.19),'legno',.006,1,q.A);box(H,q.p(0,.42,.326),(1.14,.34,.004),'nero',.002,1,q.A)
for i in range(19):h_=.13+.012*((i*7)%3);box(H,q.p(-1.06+.075*i,.16+h_,.30),(.031,h_,.035),('petrolio','telo','grigio','crema','blus','petrolio','giallo')[(i*3)%7],.006,1,q.A);box(H,q.p(-1.06+.075*i,.16+h_*1.25,.3365),(.019,.040,.002),'chiaro',.001,1,q.A)
[box(H,q.p(.62+.0,.16+.045*j,.30),(.36,.018,.035),('chiaro','crema')[j%2],.004,1,q.A) for j in range(7)];blocco(H,TC[0]+.30,TC[0]+.78,YT+.83,YT+1.04,TC[1]-2.10,TC[1]-1.78,'crema',.03,2);box(H,q.p(.54,1.045,.16),(.17,.006,.10),'chiaro',.002,1,q.A)
g_=np.random.default_rng(4);torn(H,[(0,0),(.075,0),(.095,.13),(.10,.14),(.085,.14),(0,.12)],'terra',q.p(-.95,.83,.16),SU_,14);[foglie_(H,q.p(-.95,.95,.16),nor(np.array((math.cos(a_),.9+.8*g_.random(),math.sin(a_)))),(0,1,0),.22+.10*g_.random(),.026,'foglia',.35) for a_ in np.arange(12)*.55]
for v,off in(('-z',-2.05),('-x',-2.05)):
    for k_ in range(3):
        c_=-1.45+1.45*k_;p_=(TC[0]+c_,T1,TC[1]-off) if v=='-z' else (TC[0]-off,T1,TC[1]+c_);qd=par(*p_,v);o=qd.p(-.52,.755,.40);tubi(H,[o+qd.X*-.075+(0,.02,0),o+qd.X*-.07+(0,.02,0)+qd.Z*.09,o+(0,.02,0)+qd.Z*.15,o+qd.X*.07+(0,.02,0)+qd.Z*.09,o+qd.X*.075+(0,.02,0)],.006,'nero',6,14);[torn(H,[(.034,0),(.036,.02),(.024,.030),(0,.030)],'nero',o+qd.X*s*.075,SU_,12) for s in(-1,1)]
        if k_!=1:o=qd.p(.60,.755,.16);torn(H,[(.055,0),(.055,.012),(.012,.02)],'nero',o,SU_,14);tubi(H,[o+(0,.01,0),o+(0,.30,0)+qd.X*-.02,o+(0,.40,0)+qd.X*-.10+qd.Z*.08,o+(0,.36,0)+qd.X*-.17+qd.Z*.14],.006,'nero',6,14);torn(H,[(.018,-.05),(.050,.03),(.048,.03),(.015,-.045)],'nero',o+(0,.35,0)+qd.X*-.175+qd.Z*.145,verso((-.2,-1,0)),14,50,(0,0));LAMPA.append((tuple(o+(0,.31,0)+qd.X*-.18+qd.Z*.15),(0,-1,0),.03,.22))
o=np.array((TC[0]+2.25,YT,TC[1]+2.25));torn(H,[(.22,0),(.22,.03),(.06,.06),(.05,1.18),(.075,1.20),(.075,1.25),(0,1.26)],'grigio',o,SU_,18);d_=nor(np.array((1,-.05,1)));A_=verso(d_);[torn(H,[(.040,-.20),(.046,-.12),(.058,.02),(.072,.14),(.075,.24),(.066,.24),(.060,.18),(0,.18)],'nero',o+(0,1.36,0)+np.array(A_[0])*s*.085,A_,18) for s in(-1,1)];box(H,o+(0,1.36,0),(.085,.028,.07),'nero',.01,1,A_);tubi(H,[o+(0,1.24,0),o+(0,1.34,0)],.02,'grigio',8)
sx_,sz_=TC[0]-2.35,TC[1]-1.75;quad(H,[(sx_-.42,YT+.004,sz_+.50),(sx_+.42,YT+.004,sz_+.50),(sx_+.42,YT+.004,sz_-.50),(sx_-.42,YT+.004,sz_-.50)],'scuro');[box(H,(sx_,YT+.010-.0*i,sz_+.40-.16*i),(.40,.006,.05),'allu',.002,1) for i in range(3)];tubi(H,[(sx_+.45,YT,sz_+.52),(sx_+.45,YT+1.0,sz_+.52),(sx_+.45,YT+1.0,sz_-.52),(sx_+.45,YT,sz_-.52)],.020,'giallo',8);tubi(H,[(sx_+.45,YT+.5,sz_+.52),(sx_+.45,YT+.5,sz_-.52)],.014,'giallo',7);tubi(H,[(sx_+.45,YT+1.0,sz_-.52),(sx_-.45,YT+1.0,sz_-.52),(sx_-.45,YT,sz_-.52)],.020,'giallo',8);eti(H,Piano((sx_+.475,YT+.75,sz_),(0,0,-1.),(0,1.,0)),0,0,.26,.055,'insegna|SCALA|#f3f2ec|#0b3c48','qual',.004,420)
# tetto della torre: radar, faro a lampi, antenne, aria condizionata
ty=Y0+T2+.32;torn(B,[(.36,0),(.36,.25),(.22,.40),(.20,1.35),(.30,1.42),(.30,1.55),(0,1.56)],'bianco',(TC[0],ty,TC[1]),SU_,22);RAB=[float(TC[0]),float(ty+1.72),float(TC[1])];n='rab';torn(n,[(.16,-.16),(.18,-.10),(.16,.02),(0,.04)],'grigio',(0,0,0),SU_,16);box(n,(0,.12,0),(1.55,.11,.13),'bianco',.05,3);box(n,(0,.12,.132),(1.50,.085,.006),'arancio',.003)
for a,b,h in((-2.2,-2.2,3.4),(2.2,-2.1,2.6),(-2.3,2.0,2.2),(2.2,2.2,1.5)):x,z=TC[0]+a,TC[1]+b;torn(D,[(.05,0),(.05,.22),(.03,.26)],'nero',(x,ty,z),SU_,10);tubi(D,[(x,ty+.2,z),(x,ty+h,z)],[.020,.007],'bianco',6)
LAP=[float(TC[0]-1.1),float(ty+.55),float(TC[1]+1.6)];torn(D,[(.12,0),(.13,.12),(.10,.16)],'grigio',(LAP[0],ty,LAP[2]),SU_,16);torn(D,[(.10,.16),(.11,.42),(.07,.52),(0,.54)],'verde',(LAP[0],ty,LAP[2]),SU_,16)
q=par(TC[0],T1-.16,TZ1+1.14,'+z')
exec(open(QUI+'/base_sede.py').read())
# ---------- traliccio radio con le scale, le parabole, le luci rosse e gli stralli
MX,MZ_,MHt=-16.4,-42.7,24.;lt=lambda y:.62-.42*y/MHt;cn=lambda y:[np.array((MX+a*lt(y),Y0+y,MZ_+b*lt(y))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
for i in range(4):tubi(B,[cn(y)[i] for y in(0,MHt)],[.060,.035],'arancio',7)
yy_=np.linspace(0,MHt,17)
for j,(a,b) in enumerate(zip(yy_,yy_[1:])):
    A_,B_=cn(a),cn(b);m='bianco' if (j//2)%2 else 'arancio'
    for i in range(4):tubi(B,[A_[i],B_[(i+1)%4]],.020,m,5);tubi(B,[B_[i],A_[(i+1)%4]],.020,m,5) if j<12 else None;tubi(B,[B_[i],B_[(i+1)%4]],.020,m,5)
tubi(B,[(MX,Y0+MHt,MZ_),(MX,Y0+MHt+2.8,MZ_)],[.035,.012],'bianco',6)
for y,d,r_ in((15.5,(-1,.0,.2),.55),(18.0,(.4,0,1),.45),(20.4,(1,0,-.2),.38)):p_=np.array((MX,Y0+y,MZ_))+nor(d)*(lt(y)+.45);tubi(D,[np.array((MX,Y0+y,MZ_)),p_],.035,'grigio',6);parabola(D,p_,d,r_)
for y,a in((21.6,.3),(22.4,2.2),(21.9,4.3)):d=np.array((math.cos(a),0,math.sin(a)));tubi(D,[np.array((MX,Y0+y,MZ_))+d*.2,np.array((MX,Y0+y,MZ_))+d*.75],.018,'grigio',5);tubi(D,[np.array((MX,Y0+y-.5,MZ_))+d*.75,np.array((MX,Y0+y+1.1,MZ_))+d*.75],.022,'bianco',6)
LUR=[[MX,Y0+MHt+.1,MZ_],[MX,Y0+MHt*.52,MZ_]];blocco(B,MX-1.0,MX+1.0,Y0,Y0+.35,MZ_-1.0,MZ_+1.0,'cemento',.05)
# ---------- mezzi: ambulanza e fuoristrada (scocca a sezioni, vetri e porte tagliati), gommone sul carrello
def scocca(n,pi,PR,mat,vetri,linee=(),fasce=(),e=5.5,L=None,strisce_=None):
    """PR: [(y, mezza larghezza, tetto, pancia)] lungo l'asse; pi piano per terra, Y in avanti. vetri: contorni di lato (y,z) o frontali"""
    PR=np.array(PR,float);yy=np.unique(np.r_[np.linspace(PR[0,0],PR[-1,0],22 if VEL else 34),PR[:,0]]);r=[];m=22 if VEL else 30
    for y in yy:
        w,t,b=[float(np.interp(y,PR[:,0],PR[:,k])) for k in(1,2,3)];q=np.linspace(0,2*PI,2*m+1);x=np.sign(np.cos(q))*np.abs(np.cos(q))**(2/e)*w;v=np.sign(np.sin(q))*np.abs(np.sin(q))**(2/e);z=(t+b)/2+(t-b)/2*v;x=x*(1-.12*sst(.15,1,v));r.append(np.c_[x,np.full(len(q),y),z])
    c=Pelle(np.array(r),mat=mat,chiusa=True)
    for f,m_ in fasce:c.dipingi(f(c),m_)
    for f in vetri:c.dipingi(f(c)-.030,'gomma');c.dipingi(f(c),'vetroc')
    for f in linee:c.riga(f(c),.012,'nero')
    M=np.stack(pi.A);c.P=pi.o+c.P@M;c.N=c.N@M;c.esce(n,c.gr==0)
    for i,s in((0,-1),(-1,1)):R_=np.array(r[i]);P=[pi.p(*a) for a in R_[:-1]]+[pi.p(*R_[:-1].mean(0))];k=len(P)-1;F=[(j,(j+1)%k,k) for j in range(k)];g=np.cross(np.array(P[1])-P[0],np.array(P[k])-P[0])@pi.Y;facce(n,P,F if g*s>0 else [f[::-1] for f in F],mat)
def ambulanza(n,x,z,rot):
    q=su(x,z,0,rot);PR=[(-2.75,.98,2.55,.42),(-2.70,1.02,2.62,.36),(-1.0,1.03,2.64,.36),(.75,1.03,2.62,.36),(1.05,1.02,2.45,.36),(1.75,.99,1.50,.36),(2.55,.92,1.18,.38),(2.72,.84,.98,.42)]
    scocca(n,q,PR,'bianco',[lambda c:np.maximum(dpoli(c.y,c.z,[(.18,1.42),(1.55,1.46),(1.02,2.20),(.18,2.22)],.06),.55-np.abs(c.x)),lambda c:np.maximum(np.maximum(c.y-1.72,1.06-c.y),np.maximum(np.abs(c.x)-.80,1.56-c.z)),lambda c:np.maximum(drett(c.y,c.z,-1.35,1.95,.55,.26,.08),.55-np.abs(c.x))],[lambda c:np.maximum(dpoli(c.y,c.z,[(.06,.55),(1.62,.55),(1.70,1.35),(1.08,2.30),(.06,2.30)],.08),.4-np.abs(c.x)),lambda c:np.maximum(drett(c.y,c.z,-.75,1.42,.72,.92,.05),.4-np.abs(c.x))],[(lambda c:np.abs(c.z-1.16)-.17,'arancio'),(lambda c:np.abs(c.z-.93)-.035,'petrolio')])
    for a in(-1,1):
        for b in(-1.72,1.72):ruota(n,q.p(a*.90,b,.36),.36,.12,(q.Y,q.Z,q.X),'grigio');torn(n,[(.42,-.01),(.42,.03),(.36,.03)],'nero',q.p(a*1.00,b,.37),(q.Y,q.Z,q.X*a) if a>0 else (q.Y,-q.Z,-q.X),20,40,(0,0))
        box(n,q.p(a*.64,2.70,.87),(.205,.055,.120),'nero',.04,2,q.A);box(n,q.p(a*.64,2.735,.87),(.175,.040,.095),'lente',.035,2,q.A);box(n,q.p(a*.80,2.70,.66),(.07,.05,.045),'arancio',.02,1,q.A);box(n,q.p(a*.93,-2.74,1.05),(.07,.03,.28),'rosso',.02,1,q.A);box(n,q.p(a*1.03,-.02,1.20),(.012,.09,.018),'nero',.006,1,q.A);box(n,q.p(a*.99,0,.47),(.05,1.25,.06),'nero',.03,2,q.A);tubi(n,[q.p(a*.12,1.78,1.50),q.p(a*.58,1.34,1.95)],.010,'nero',5);box(n,q.p(a*1.17,1.30,1.50),(.10,.05,.14),'nero',.03,2,q.A)
        eti(n,Piano(q.p(a*1.036,-1.95,1.62),q.Y*a,q.Z),0,0,.0,.0,'vite') if 0 else None;eti(n,Piano(q.p(a*1.040,-.40,1.655),q.Y*a,q.Z),-0.35*a,.0,.95,.10,'insegna|AMBULANZA|#c81a0e|#dfe2dd','qua',.004,240);eti(n,Piano(q.p(a*1.040,-2.2,1.98),q.Y*a,q.Z),0,0,.26,.26,'croce|','qua',.004,300)
    box(n,q.p(0,.55,2.70),(.72,.14,.055),'blu',.03,2,q.A);box(n,q.p(0,-2.3,2.70),(.30,.09,.05),'blu',.03,2,q.A);box(n,q.p(0,2.74,.50),(.88,.07,.13),'nero',.05,2,q.A);box(n,q.p(0,2.735,.87),(.36,.03,.085),'nero',.02,1,q.A);[box(n,q.p(0,2.768,.82+.035*k_),(.33,.006,.008),'acciaio',.002,1,q.A) for k_ in range(4)];eti(n,Piano(q.p(0,2.815,.50),-q.X,q.Z),0,0,.26,.055,'t|SC 017|n|b','qua',.0,420);tubi(n,[q.p(.5,.95,2.45),q.p(.52,.70,3.15)],[.010,.004],'nero',5);box(n,q.p(0,-2.80,.46),(.95,.10,.08),'nero',.03,2,q.A);eti(n,Piano(q.p(0,2.03,1.505),-q.X,nor(q.Z*.5-q.Y)),0,0,.55,.10,'insegna|AMBULANZA|#c81a0e|#dfe2dd','qua',.06,240) if 0 else None
    q3=Piano(q.p(0,-2.765,1.55),-q.X,q.Z) if (np.cross(-q.X,q.Z)@q.Y)<0 else Piano(q.p(0,-2.765,1.55),q.X,q.Z)
    for a in(-1,1):prisma(n,q3,rett(.44,.86,.05,2),.012,'bianco',a*.46,-.05,0,.004);quad(n,[q3.p(a*.46+x_,.42+y_,.014) for x_,y_ in((-.30,-.24),(.30,-.24),(.30,.24),(-.30,.24))],'vetroc');eti(n,q3,a*.46,-.30,.36,.09,'strisce|#c81a0e|#f2f1ea|6','qua',.013,240)
def fuoristrada(n,x,z,rot,mat='arancio'):
    q=su(x,z,0,rot);PR=[(-2.45,.84,1.10,.56),(-2.38,.90,1.16,.50),(-1.0,.92,1.17,.48),(-.92,.90,1.78,.48),(.55,.90,1.80,.48),(1.02,.91,1.26,.48),(2.10,.88,1.12,.50),(2.32,.80,.98,.56)]
    scocca(n,q,PR,mat,[lambda c:np.maximum(dpoli(c.y,c.z,[(-.80,1.26),(.92,1.28),(.50,1.70),(-.80,1.70)],.05),.5-np.abs(c.x)),lambda c:np.maximum(np.maximum(c.y-1.0,.58-c.y),np.maximum(np.abs(c.x)-.70,1.32-c.z)),lambda c:np.maximum(np.maximum(c.y+.915,-.99-c.y),np.maximum(np.abs(c.x)-.66,np.abs(c.z-1.50)-.18))],[lambda c:np.maximum(dpoli(c.y,c.z,[(-.10,.60),(.98,.60),(1.0,1.25),(.55,1.74),(-.10,1.74)],.06),.4-np.abs(c.x))],[(lambda c:np.abs(c.z-.98)-.06,'bianco')])
    box(n,q.p(0,-1.70,1.19),(.74,.62,.02),'nero',.01,1,q.A);
    for a in(-1,1):
        for b in(-1.45,1.45):ruota(n,q.p(a*.84,b,.42),.42,.14,(q.Y,q.Z,q.X),'nero')
        box(n,q.p(a*.84,-1.70,1.25),(.045,.68,.06),mat,.02,1,q.A);box(n,q.p(a*.60,2.30,.90),(.180,.055,.115),'nero',.04,2,q.A);box(n,q.p(a*.60,2.335,.90),(.150,.040,.090),'lente',.035,2,q.A);box(n,q.p(a*.955,.15,1.12),(.012,.08,.016),'nero',.005,1,q.A);box(n,q.p(a*.90,0,.50),(.09,.80,.035),'nero',.02,1,q.A);[torn(n,[(.50,-.03),(.50,.05),(.43,.06)],'nero',q.p(a*.88,b_,.42),(q.Y,q.Z,q.X) if a>0 else (q.Y,-q.Z,-q.X),20,40,(0,0)) for b_ in(-1.45,1.45)];box(n,q.p(a*.80,-2.44,.92),(.06,.03,.15),'rosso',.02,1,q.A);tubi(n,[q.p(a*.80,-1.05,1.20),q.p(a*.74,-1.05,1.92),q.p(0,-1.05,1.94)],.030,'nero',7);box(n,q.p(a*1.02,.62,1.32),(.09,.05,.08),'nero',.03,2,q.A);eti(n,Piano(q.p(a*.925,.05,1.10),q.Y*a,q.Z),.45*a,0,.42,.055,'insegna|SOCCORSO|#f3f2ec|#dd3d0c','qua',.004,300)
    box(n,q.p(0,-1.05,2.00),(.55,.09,.05),'blu',.03,2,q.A);box(n,q.p(0,2.40,.62),(.86,.09,.12),'nero',.04,2,q.A);box(n,q.p(0,2.335,.92),(.36,.03,.10),'nero',.02,1,q.A);[box(n,q.p(-.30+.12*k_,2.368,.92),(.012,.006,.085),'acciaio',.002,1,q.A) for k_ in range(6)];eti(n,Piano(q.p(0,2.495,.62),-q.X,q.Z),0,0,.24,.050,'t|SC 022|n|b','qua',.0,420);tubi(n,[q.p(.62,.95,1.30),q.p(.64,.80,2.30)],[.010,.004],'nero',5);tubi(n,[q.p(-.55,2.46,.55),q.p(-.50,2.50,1.02),q.p(.50,2.50,1.02),q.p(.55,2.46,.55)],.032,'nero',7,14);[lampara(n,q.p(a,-1.02,2.10),q.Y,[],0,.05) for a in()];rotolo(n,q.p(-.35,-1.75,1.22),q.A,.22,.02,4,'cima',2);box(n,q.p(.32,-1.55,1.36),(.26,.36,.15),'giallo',.04,2,q.A);box(n,q.p(.05,-2.10,1.32),(.55,.20,.11),'rosso',.04,2,q.A)
def gommone_c(n,x,z,rot):
    q=su(x,z,0,rot)      # tubolari, chiglia, consolle, motore, rollbar; sul carrello
    C=[q.p(-.88,-2.6,1.10),q.p(-.92,-1.0,1.10),q.p(-.88,.9,1.13),q.p(-.55,2.1,1.24),q.p(0,2.75,1.36),q.p(.55,2.1,1.24),q.p(.88,.9,1.13),q.p(.92,-1.0,1.10),q.p(.88,-2.6,1.10)];P=curva(C,44);tubi(n,P,[.15,.26,.265,.265,.265,.26,.15],'arancio',14);tubi(n,[p_+np.array((0,.20,0)) for p_ in P[4:-4]],.016,'nero',5)
    r=np.array([[q.p(t*.78*(1-.75*max(0,(y-.4)/2.1)**2),y,.94-.36*(1-abs(t))*(1-.55*max(0,(y-.2)/2.4)**2)+.10*max(0,(y-.8)/1.8)) for t in np.linspace(-1,1,7)] for y in np.linspace(-2.45,2.45,12)]);g_=maglia(r);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(n,g_ if c_[1]<0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'petrolio',ang=50);box(n,q.p(0,-.35,.97),(.72,1.95,.02),'antis',.01,1,q.A)
    box(n,q.p(0,.25,1.35),(.28,.22,.38),'bianco',.05,3,q.A);prisma(n,Piano(q.p(0,.36,1.78),q.X,nor(q.Z*.8+q.Y*.35)),rett(.26,.17,.05,3),.012,'fume' if 'fume' in MI else 'vetroc',0,0,0,.002);anello(n,.14,.014,'nero',q.p(0,-.02,1.58),(q.X,nor(q.Z*.8+q.Y*.5),nor(q.Z*.5-q.Y*.8)),18,6);[cuscino_(n,q.p(0,-.55-.62*k_,1.28),(.17,.28,.09),'cuscino',q.A) for k_ in(0,1)];[box(n,q.p(0,-.55-.62*k_,1.10),(.13,.24,.14),'nero',.03,1,q.A) for k_ in(0,1)]
    for a in(-1,1):tubi(n,[q.p(a*.70,-2.05,1.05),q.p(a*.62,-2.15,2.05),q.p(0,-2.15,2.10)],.024,'inox',8,12);torn(n,[(.0,-.0),(.20,.02),(.24,.10),(.24,.42),(.18,.55),(0,.58)],'nero',q.p(a*.27,-2.72,1.42),SU_,16);box(n,q.p(a*.27,-2.72,1.10),(.10,.12,.36),'nero',.03,2,q.A);torn(n,[(.0,-.03),(.13,-.02),(.13,.02),(0,.03)],'inox',q.p(a*.27,-2.88,.80),verso(-q.Y),8)
    torn(n,[(.05,0),(.06,.05),(.04,.10),(0,.11)],'blu',q.p(0,-2.15,2.12),SU_,12);eti(n,Piano(q.p(1.165,-.4,1.12),q.Y,q.Z),0,0,.75,.075,'insegna|SOCCORSO|#f3f2ec|#dd3d0c','qua',.012,260);eti(n,Piano(q.p(-1.165,-.4,1.12),-q.Y,q.Z),0,0,.75,.075,'insegna|SOCCORSO|#f3f2ec|#dd3d0c','qua',.012,260)
    for a in(-1,1):tubi(n,[q.p(a*.55,-2.4,.55),q.p(a*.55,1.5,.55)],.034,'acciaio',7);tubi(n,[q.p(a*.55,1.5,.55),q.p(a*.05,3.55,.52)],.034,'acciaio',7);ruota(n,q.p(a*.95,-1.0,.33),.33,.10,(q.Y,q.Z,q.X),'grigio');box(n,q.p(a*.95,-1.0,.70),(.14,.42,.025),'nero',.02,1,q.A);tubi(n,[q.p(a*.55,-1.6,.56),q.p(a*.42,-1.6,.80)],.03,'acciaio',6);tubi(n,[q.p(a*.55,.6,.56),q.p(a*.40,.6,.78)],.03,'acciaio',6)
    tubi(n,[q.p(-.95,-1.0,.40),q.p(.95,-1.0,.40)],.035,'acciaio',7);tubi(n,[q.p(0,3.1,.56),q.p(0,3.1,.06)],.022,'acciaio',6);torn(n,[(.08,-.03),(.08,.03)],'gomma',q.p(0,3.1,.08),VX,12)
ambulanza(D,-14.35,-18.1,0);   # di muso verso la sede: il portellone guarda il piazzale, dove arriva la barella
fuoristrada(D,-11.4,-18.0,PI);gommone_c(D,-8.5,-17.6,PI)
q=su(-14.35,-13.0,.003);scritta(q,0,0,.95,.20,'gr|AMBULANZA|#f2f1ea',120,.004)
# ---------- deposito carburante: vasca, due cisterne, pompa con la manichetta, cartelli, estintore carrellato
FX,FZ=-15.1,9.6
for v,x,z,L in(('+z',FX,FZ+3.1,2.7),('-z',FX,FZ-3.1,2.7),('+x',FX+2.7,FZ,3.1),('-x',FX-2.7,FZ,3.1)):mura(D,par(x,0,z,v),L,.62,.16,'cemento');q=par(x,0,z,v);eti(D,q,0,.31,L*.96,.07,'strisce|#e8b90c|#15181b|26','qua',.004,120)
for s in(-1,1):
    c_=np.array((FX+s*1.15,Y0+1.62,FZ));torn(D,[(0,-2.30),(.45,-2.22),(.78,-2.02),(.86,-1.80),(.86,1.80),(.78,2.02),(.45,2.22),(0,2.30)],'bianco',c_,None,30,40);[box(D,c_+(0,-1.15,z_),(.70,.36,.12),'cemento',.03) for z_ in(-1.3,1.3)];[anello(D,.868,.012,'grigio',c_+(0,0,z_),((1,0,0),(0,1,0),(0,0,1)),32,5) for z_ in(-1.3,0,1.3)];torn(D,[(.16,0),(.16,.12),(.20,.13),(.20,.17),(0,.18)],'grigio',c_+(0,.85,.5),SU_,16);tubi(D,[c_+(0,.85,-.9),c_+(0,1.30,-.9),c_+(0,1.36,-.80),c_+(0,1.30,-.70)],.03,'grigio',7,10)
    eti(D,_terna(c_+np.array((s*.862,0,0)),(s,0,0)),0,.0,1.05,.17,'insegna|CARBURANTE JET A-1|#23282b|#dfe2dd','qua',.006,220);eti(D,_terna(c_+np.array((s*.862,-.36,0)),(s,0,0)),0,0,.62,.10,'insegna|VIETATO FUMARE|#ffffff|#c81a0e','qua',.03,260)
blocco(D,FX+2.95,FX+3.65,Y0+.02,Y0+1.35,FZ-1.9,FZ-1.2,'arancio',.05,2);q=par(FX+3.65,.95,FZ-1.55,'+x');eti(D,q,0,.12,.26,.12,'pompa|0820','quas',.004,520);torn(D,[(.34,-.10),(.40,-.10),(.40,.10),(.34,.10)],'nero',(FX+3.3,Y0+1.85,FZ-1.55),VX,24);[torn(D,[(.42,-.01),(.42,.01)],'giallo',(FX+3.3+t,Y0+1.85,FZ-1.55),VX,24) for t in(-.12,.12)];tubo_(D,[(FX+3.3,Y0+1.5,FZ-1.2),(FX+3.55,Y0+.35,FZ-.7),(FX+3.8,Y0+.05,FZ-.1),(FX+4.4,Y0+.05,FZ+.7),(FX+3.7,Y0+.05,FZ+1.5),(FX+4.3,Y0+.05,FZ+2.2)],.030,'nero',34,7);torn(D,[(.035,-.12),(.045,0),(.03,.14)],'ottone',(FX+4.4,Y0+.07,FZ+2.32),verso((.4,0,1)),10)
def estcar(n,x,z,rot=0.):q=su(x,z,0,rot);estintore(n,q.p(0,0,.12),.95,.17,'rosso',(0,1,0),tuple(-q.Y));[ruota(n,q.p(a*.25,.12,.16),.16,.04,(q.Y,q.Z,q.X),'nero') for a in(-1,1)];tubi(n,[q.p(-.16,.20,.2),q.p(-.16,.24,1.15),q.p(.16,.24,1.15),q.p(.16,.20,.2)],.018,'nero',6,12)
estcar(D,-11.9,12.6,.4);estcar(D,14.6,-6.2,1.9);estcar(D,13.7,-19.75,0.);estcar(D,-10.3,-12.55,-.7)
# cannoncini a schiuma ai lati della piazzola
for x,z in((-12.4,-6.6),(13.6,-8.6)):
    o=np.array((x,Y0,z));d=nor(np.array((-x,0,-z)));torn(D,[(.30,0),(.30,.04),(.12,.08),(.11,.70),(.17,.74),(.17,.86),(.10,.92)],'rosso',o,SU_,18,40,(0,0));tubi(D,[o+(0,.9,0),o+(0,1.12,0),o+d*.25+(0,1.22,0),o+d*1.0+(0,1.42,0),o+d*1.35+(0,1.50,0)],[.09,.09,.08,.06,.085],'rosso',12,18);tubi(D,[o+(0,1.10,0),o-d*.55+(0,1.25,0)],.02,'nero',6);anello(D,.16,.014,'nero',o+np.array((d[2],0,-d[0]))*.22+(0,.62,0),verso((d[2],0,-d[0])),20,6)
    blocco(D,x-.9+(1.5 if x<0 else 0) if 0 else x-1.25*np.sign(-x)*-1-.35,x-1.25*np.sign(-x)*-1+.35,Y0,Y0+.62,z-.55,z+.55,'giallo',.03) if 0 else None
# manica a vento sul palo a bande, anemometro
WX,WZ=14.6,13.0
for i in range(5):tubi(D,[(WX,Y0+1.1*i,WZ),(WX,Y0+1.1*(i+1),WZ)],[.065-.006*i,.059-.006*i],'arancio' if i%2==0 else 'bianco',10)
MAN=[WX,Y0+5.45,WZ];LAMPB.append(((WX-.6,Y0+4.4,WZ),(.55,.8,0),.05,1.2));r=[]
for i,z in enumerate(np.linspace(0,2.4,16)):w=.32-.17*z/2.4;r.append([(math.cos(a)*w,math.sin(a)*w,z) for a in np.linspace(0,2*PI,17)])
for k_ in range(5):q=np.array(r[k_*3:k_*3+4]);ar_('man',maglia(q),'arancio' if k_%2==0 else 'bianco',ang=70);ar_('man',maglia(q,inv=True),'arancio' if k_%2==0 else 'bianco',ang=70)
anello('man',.32,.013,'acciaio',(0,0,0),((1,0,0),(0,1,0),(0,0,1)),20,6)
# ---------- pali con le torri faro, bandiere, varco d'ingresso con sbarra e garitta, rampa verso il molo
for x,z,d1,d2 in((-17.4,-17.6,(1,-1.5,-.9),(.9,-1.4,.9)),(16.4,-18.2,(-1,-1.5,.6),(-.7,-1.5,1.)),(-17.4,13.4,(1,-1.3,-1.15),(1.,-1.3,-.5))):
    blocco(B,x-.28,x+.28,Y0,Y0+.45,z-.28,z+.28,'cemento',.03);tubi(B,[(x,Y0+.4,z),(x,Y0+8.6,z)],[.105,.065],'grigio',10);tubi(D,[(x-.55,Y0+8.55,z),(x+.55,Y0+8.55,z)] if abs(x)>17 and 0 else [(x,Y0+8.55,z-.6),(x,Y0+8.55,z+.6)],.035,'grigio',7);[lampara(D,(x,Y0+8.72,z+a),d_,LAMPB,150.,.16) for a,d_ in((-.45,d1),(.45,d2))]
BAN=[]
for i in range(3):x,z=-3.6-1.15*i,-19.4 if 0 else -20.0;x=-4.2-.95*i;z=-26.0+.0;x,z=(-16.9+1.1*i,-23.2);torn(D,[(.16,0),(.16,.05),(.07,.10)],'cemento',(x,Y0,z),SU_,14);tubi(D,[(x,Y0+.05,z),(x,Y0+7.4,z)],[.045,.028],'bianco',9);torn(D,[(.03,0),(.05,.03),(.05,.07),(0,.11)],'ottone',(x,Y0+7.38,z),SU_,12);BAN.append([[x+.03,Y0+7.25,z],[x+.03,Y0+6.15,z]])
RZ0,RZ1=-9.0,-3.4     # rampa: dal piazzale (x=-18.5) al piano del molo
zz_=np.linspace(RZ0,RZ1,5);xr=[-18.5,-20.5,-23.,-25.5,-27.2];yr=[Y0,Y0,3.05,2.35,2.06];r=np.array([[(x,y,z) for z in zz_] for x,y in zip(xr,yr)]);g_=maglia(r);t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(B,g_ if c_[1]>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),'cemento',ang=30)
for z,s in((RZ0,-1),(RZ1,1)):quad(B,([(x,y,z) for x,y in zip(xr,yr)]+[(-27.2,1.,z),(-18.5,-3.,z)])[::(1 if s<0 else -1)],'cemento');quad(B,([(x,y,z) for x,y in zip(xr,yr)]+[(-27.2,1.,z),(-18.5,-3.,z)])[::(-1 if s<0 else 1)],'cemento');ringhiera(D,[(x,y,z-s*.12) for x,y in zip(xr[:-1],yr[:-1])],1.05,1.6,'bianco',.022,2)
for k_ in range(4):q=su(-21.2-1.25*k_,(RZ0+RZ1)/2);
ringhiera(D,[(XA+.12,Y0,ZB-.12),(XA+.12,Y0,RZ1+.1)],1.05,1.6,'bianco',.022,2);ringhiera(D,[(XA+.12,Y0,RZ0-.1),(XA+.12,Y0,-24.6)],1.05,1.6,'bianco',.022,2);ringhiera(D,[(XA+.12,Y0,ZB-.12),(-12.2,Y0,ZB-.12)],1.05,1.6,'bianco',.022,2)
o=np.array((-17.7,Y0,RZ0-.75));blocco(D,o[0]-.22,o[0]+.22,Y0,Y0+1.05,o[2]-.16,o[2]+.16,'giallo',.03);tubi(D,[(o[0],Y0+.92,o[2]+.10),(o[0],Y0+4.6,o[2]+2.6)],[.05,.032],'bianco',8);[torn(D,[(.056,-.16),(.050,.16)],'rosso',np.array((o[0],Y0+.92,o[2]+.10))+(np.array((0,3.68,2.5)))*t,verso((0,3.68,2.5)),8,40,(0,0)) for t in(.2,.4,.6,.8,.96)]
gx,gz=-16.7,-1.9;blocco(D,gx-.95,gx+.95,Y0,Y0+.12,gz-.95,gz+.95,'cemento',.02)     # garitta
for v,x,z in(('+x',gx+.8,gz),('-x',gx-.8,gz),('+z',gx,gz+.8),('-z',gx,gz-.8)):q=par(x,.12,z,v);mura(D,q,.8,2.3,.08,'muro',[(-.62,.62,1.0,2.05)] if v!='+x' else [(-.40,.40,.0,2.05)],'interno');quad(D,[q.p(a,b,-.04) for a,b in(((-.62,1.0),(.62,1.0),(.62,2.05),(-.62,2.05)) if v!='+x' else ((-.40,.95),(.40,.95),(.40,2.05),(-.40,2.05)))],'finA');prisma(D,q,rett(.40,.46,.01,1),.03,'petrolio',0,.47,-.06,.005) if v=='+x' else None
blocco(D,gx-1.05,gx+1.05,Y0+2.42,Y0+2.56,gz-1.05,gz+1.05,'fascia',.03);LAMPA.append(((gx,Y0+2.2,gz),(0,-1,0),.1,1.6));LAMPA.append(((gx+.2,Y0+2.35,gz-1.1),(0,-1,-.2),.06,2.5))
q=par(-18.0,0,RZ0-2.6,'-x');[tubi(D,[q.p(a,0,-.05),q.p(a,2.75,-.05)],.045,'grigio',8) for a in(-1.35,1.35)];cartello(D,q,0,2.0,1.55,.62,'targa|','qual',240,'petrolio');box(D,q.p(0,2.0,-.006),(1.575,.645,.005),'petrolio',.002,1,q.A);eti(D,par(-18.0+.0115,0,RZ0-2.6,'+x'),0,2.0,1.26,.56,'retro|','qua',.0005,200)   # il retro, verso il piazzale: quello che legge chi scende al pontile
# contenitori, boe di scorta, corpi morti, pallet, bidoni, panchina, fioriere, bicicletta: la roba di tutti i giorni
def container(n,x,z,rot,mat,nome,y=0.):
    q=su(x,z,y,rot);L,W_,Hc=3.03,1.22,1.29
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):box(n,q.p(a*(L-.06),b*(W_-.06),Hc),(.06,.06,Hc),mat,.01,1,q.A)
    for s in(-1,1):
        q2=Piano(q.p(0,s*(W_-.03),Hc),q.X*-s if 0 else q.X*(1 if s<0 else -1),q.Z);xs=np.linspace(-L+.1,L-.1,46 if not VEL else 30);P=[];
        for i,x_ in enumerate(xs):o_=-.035 if (i//2)%2 else 0.;P.append([q2.p(x_,-Hc+.12,o_),q2.p(x_,Hc-.12,o_)])
        g_=maglia(np.array(P));t_=tri(g_[1]);c_=np.cross(g_[0][t_[:,1]]-g_[0][t_[:,0]],g_[0][t_[:,2]]-g_[0][t_[:,0]]).sum(0);ar_(n,g_ if c_@q2.Z>0 else (g_[0],[f[::-1] for f in g_[1]],g_[2]),mat,ang=20);[box(n,q2.p(0,b*(Hc-.06),0),(L,.06,.04),mat,.01,1,q2.A) for b in(-1,1)];eti(n,q2,0,.25,1.9,.24,nome,'qua',.012,200)
    box(n,q.p(0,0,2*Hc-.02),(L,W_,.03),mat,.01,1,q.A)
    for s in(-1,1):q3=_terna(q.p(s*(L-.02),0,Hc),q.X*s);prisma(n,q3,rett(W_-.05,Hc-.08,.01,1),.03,mat,0,0,-.02,.005);[tubi(n,[q3.p(a,-Hc+.12,.035),q3.p(a,Hc-.12,.035)],.018,'acciaio',6) for a in(-.75,-.28,.28,.75)] if s>0 else None
container(D,.6,-42.5,0,'arancio','insegna|ANTINQUINAMENTO|#f3f2ec|#dd3d0c');container(D,7.1,-42.5,0,'petrolio','insegna|SOCCORSO 02|#f3f2ec|#0b3c48');container(D,7.2,-42.5,0,'bianco','insegna|RICAMBI|#0b3c48|#dfe2dd',2.60)
def boa(n,x,z,mat,s=1.):o=np.array((x,Y0,z));torn(n,[(0,0),(.40*s,0),(.62*s,.12*s),(.62*s,.50*s),(.40*s,.66*s),(.16*s,.74*s),(.10*s,1.60*s),(.16*s,1.62*s),(.14*s,1.86*s),(0,1.90*s)],mat,o,SU_,22);torn(n,[(.625*s,.24*s),(.625*s,.38*s)],'bianco',o,SU_,22,40,(0,0));torn(n,[(.13*s,1.86*s),(.11*s,2.05*s),(0,2.08*s)],'lente',o,SU_,12);[tubi(n,[o+(math.cos(a)*.42*s,.64*s,math.sin(a)*.42*s),o+(math.cos(a)*.12*s,1.62*s,math.sin(a)*.12*s)],.02*s,'grigio',5) for a in(0,2.1,4.2)]
boa(D,-16.4,-21.6,'giallo');boa(D,-15.0,-21.9,'rosso');boa(D,-13.6,-21.7,'verdes',.9);[blocco(D,-12.4+.75*i-.32,-12.4+.75*i+.32,Y0,Y0+.45,-22.2,-21.55,'cemento',.05) for i in range(2)];[anello(D,.13,.022,'acciaio',(-12.4+.75*i,Y0+.52,-21.87),((1,0,0),(0,1,0),(0,0,1)),16,6) for i in range(2)]
for i,(x,z,k_) in enumerate(((14.4,-19.0,3),(12.9,-19.2,2))):
    for j in range(k_):[box(D,(x,Y0+.07+.15*j+.055*(a!=0),z+b),(.55,.012,.055),'legno',.004) if a else box(D,(x+b,Y0+.055+.15*j,z),(.05,.045,.50),'legno',.004) for a,b in((0,-.45),(0,0),(0,.45),(1,-.42),(1,-.21),(1,0),(1,.21),(1,.42))]
box(D,(12.9,Y0+.62,-19.2),(.46,.26,.42),'telo',.05,3);rotolo(D,(14.4,Y0+.50,-19.0),SU_,.42,.028,6,'cima',4)
q=par(-9.4,0,OZ1,'+z')
for a,b in((-.0,0),):
    q=su(-8.6,-24.0);[box(D,q.p(0,-.18+.12*k_,.45),(.80,.05,.02),'legno',.008,1,q.A) for k_ in range(4)];[box(D,q.p(0,.27,.62+.13*k_),(.80,.015,.05),'legno',.008,1,q.A) for k_ in range(2)];[tubi(D,[q.p(s*.65,-.22,0),q.p(s*.65,-.20,.43),q.p(s*.65,.22,.43),q.p(s*.65,.30,.85)],.022,'nero',7,12) for s in(-1,1)]
def cestino(n,x,z,m='verdes'):torn(n,[(0,.02),(.20,.02),(.24,.70),(.26,.72),(.26,.76),(.22,.76),(.20,.70)],m,(x,Y0,z),SU_,18)
cestino(D,-7.3,-24.2);cestino(D,-6.9,-24.6,'giallo')
q=su(-10.5,-24.15,0,.15)      # bicicletta appoggiata
for y in(-.52,.52):anello(D,.31,.017,'nero',q.p(y,0,.33),(q.X,q.Z,q.Y),26,6);[tubi(D,[q.p(y,0,.33),q.p(y+math.cos(a)*.30,0,.33+math.sin(a)*.30)],.0025,'acciaio',3) for a in np.arange(10)*PI/5]
for P in(((-.52,.33),(-.18,.85),(.38,.82),(.52,.33)),((-.52,.33),(-.08,.33),(.36,.74)),((-.08,.33),(-.20,.92)),((.36,.95),(.40,.80),(.52,.33))):tubi(D,[q.p(a,0,b) for a,b in P],.015,'rosso',6)
cuscino_(D,q.p(-.21,0,.96),(.12,.06,.03),'nero',q.A);tubi(D,[q.p(.30,-.22,1.0),q.p(.36,0,.97),q.p(.30,.22,1.0)],.011,'inox',6,8)
# salvagenti nelle cassette lungo i bordi, scale alla marinara, bitte
for x,y_,z,v in((XB-.62,.9,-16.,'-x'),(XA+.35,.9,6.,'+x'),(-11.2,.9,ZB-.35,'-z')):q=par(x,y_-.9,z,v);[tubi(D,[q.p(a,0,-.04),q.p(a,1.55,-.04)],.03,'grigio',6) for a in(-.30,.30)];box(D,q.p(0,1.10,-.03),(.42,.42,.02),'bianco',.02,1,q.A);anello(D,.29,.062,'arancio',q.p(0,1.10,.05),q.A,30,10);[anello(D,.29,.0645,'bianco',q.p(0,1.10,.05),q.A,5,10,1,1,a-.14,a+.14) for a in(.785,2.356,3.927,5.498)];box(D,q.p(0,1.60,.03),(.46,.03,.14),'petrolio',.01,1,q.A)
# ---------- pontile galleggiante della motovedetta, dentro il porto: cassoni, doghe, pali, passerella, colonnine, gru per il gommone
n='pon';PX,PZ0,PZ1,PY=-32.2,-9.5,15.5,.62;pm=(PZ0+PZ1)/2;pl=(PZ1-PZ0)/2
for k_ in range(5):zq=PZ0+2.5+5.0*k_;blocco(n,PX-1.42,PX+1.42,-.55,PY-.14,zq-2.42,zq+2.42,'cemento',.05)
r_=np.linspace(PZ0,PZ1,int((PZ1-PZ0)/.19));[box(n,(PX,PY-.045,z+.09),(1.55,.028,.083),'tavola',.006) for z in r_[:-1]] if not VEL else blocco(n,PX-1.55,PX+1.55,PY-.08,PY-.015,PZ0,PZ1,'tavola',.01)
for s in(-1,1):box(n,(PX+s*1.55,PY-.12,pm),(.05,.12,pl),'grigio',.01);torn(n,[(.10,-pl),(.10,pl)],'gomma',(PX+s*1.66,PY-.16,pm),None,10)
for z in np.arange(PZ0+1.3,PZ1,3.7):
    for s in(-1,1):q=Piano((PX+s*1.28,PY-.01,z),(1,0,0),(0,0,-1));tubi(n,[q.p(0,-.16,.075),q.p(0,-.07,.06),q.p(0,.07,.06),q.p(0,.16,.075)],[.016,.022,.022,.016],'inox',8,10);[torn(n,[(.035,0),(.022,.012),(.022,.06)],'inox',q.p(0,b,0),q.A,10) for b in(-.05,.05)]
for z in(PZ0+.6,PZ1-.6):
    for s in(1,):torn(B,[(.21,-7.),(.21,3.3),(.24,3.32),(.24,3.40),(.05,3.62),(0,3.63)],'grigio',(PX+s*1.95,0,z),SU_,18);torn(n,[(.27,-.09),(.31,-.09),(.31,.05),(.27,.05)],'nero',(PX+s*1.95,PY-.10,z),SU_,18)
for z in(-4.6,3.4,11.4):   # colonnine con acqua, corrente e luce
    q=su(PX+1.0,z,PY-Y0-.01);blocco(n,PX+.86,PX+1.14,PY-.01,PY+1.0,z-.12,z+.12,'bianco',.04,2);box(n,(PX+1.0,PY+1.03,z),(.16,.05,.14),'luce',.03,2);LAMPA.append(((PX+1.0-.35,PY+1.15,z),(-.4,-1,0),.05,2.6));q=par(PX+.86,PY-Y0+.55,z,'-x');eti(n,q,0,.18,.08,.10,'pericolo|230 V','qua',.003,900);[torn(n,[(.045,0),(.045,.04),(0,.045)],'blus',q.p(a,-.10,0),q.A,12) for a in(-.05,.05)];rotolo(n,(PX+1.0,PY+.01,z+.42),SU_,.17,.018,4,'giallo',2)
box(n,(PX+.95,PY+.33,7.2),(.36,.33,.75),'arancio',.05,3);eti(n,par(PX+.585,PY-Y0+.36,7.2,'-x'),0,0,.62,.10,'insegna|DOTAZIONI|#f3f2ec|#dd3d0c','qua',.004,300);estintore(n,(PX+1.15,PY,5.9),.42,.075,'rosso',(0,1,0),(-1,0,0));rotolo(n,(PX-.9,PY+.01,-7.6),SU_,.26,.022,5,'cima',3);rotolo(n,(PX-1.0,PY+.01,13.6),SU_,.26,.022,5,'cima',3)
o=np.array((PX+1.05,PY,-6.6));torn(n,[(.20,0),(.20,.05),(.10,.08),(.09,1.85),(0,1.86)],'giallo',o,SU_,16);tubi(n,[o+(0,1.75,0),o+(-.7,2.5,0),o+(-2.35,2.75,0)],[.075,.065,.045],'giallo',9,14);tubi(n,[o+(-2.32,2.72,0),o+(-2.32,1.35,0)],.008,'acciaio',4);torn(n,[(.05,-.05),(.05,.05)],'nero',o+(-2.32,1.32,0),None,10);tubi(n,[o+(-.09,.9,0),o+(-.95,2.52,0)],.045,'acciaio',8)
for a,b in(((-30.2,2.05,-6.0),(-31.2,PY,-2.6)),):   # passerella dal molo
    a=np.array((-28.4,2.12,-5.4));b=np.array((PX+.7,PY+.03,-1.2));u=nor(b-a);w=nor(np.cross((0,1,0),u))*.55;quad(D,[a-w,b-w,b+w,a+w],'allu');quad(D,[a+w,b+w,b-w,a-w],'allu');[box(D,a+(b-a)*t+(0,.012,0),(.54,.010,.02),'grigio',.003,1,(nor(w),(0,1,0),nor(np.cross(nor(w),(0,1,0))))) for t in np.linspace(.04,.96,12)]
    for s in(-1,1):ringhiera(D,[a+w*s,b+w*s],1.0,1.3,'inox',.018,2)
ORM=dict(x=PX-1.55-.45-2.72,z=3.2)     # dove sta la motovedetta (mezzeria)
_pia_moto=lambda x,y,z:su(x,z,y-Y0,PI)
exec(open(QUI+'/base_fuori.py').read())
# ---------- solo per una mappa: neve ammucchiata e motoslitta al Nord, palme in vaso e tettoia di foglie ai Tropici, oleandri in Riviera
def mucchio(n,x,z,r_,h,mat='neve',sem=0):
    g=np.random.default_rng(sem);S=[];m=20
    for t in np.linspace(0,1,7):rr=r_*math.sqrt(max(0,1-t**1.6))+.02;S.append([(x+math.cos(a)*rr*(1+.16*math.sin(a*3+sem)+.10*math.sin(a*5+1)),Y0+h*t,z+math.sin(a)*rr*(1+.12*math.cos(a*2+sem))*.8) for a in np.linspace(0,2*PI,m,False)])
    ar_(n,loft(np.array(S),None,(0,1)),mat,ang=80)
for i,(x,z,r_,h) in enumerate(((-17.0,-10.6,1.2,.62),(16.2,-13.0,1.0,.55),(15.8,-20.2,1.1,.8),(-5.0,-41.0,1.3,1.0),(-4.4,-27.,.9,.5),(-16.7,14.4,1.1,.6),(-11.2,14.8,.9,.45),(-5.2,-24.8,.8,.45),(16.6,8.0,.7,.35))):mucchio('n1',x,z,r_,h,'neve',i)
q=su(-6.0,-20.0,0,.9);box('n1',q.p(0,0,.42),(.26,1.0,.16),'rosso',.08,3,q.A);box('n1',q.p(0,.75,.58),(.28,.42,.14),'rosso',.10,3,q.A);prisma('n1',Piano(q.p(0,.55,.85),q.X,nor(q.Z*.8+q.Y*-.5)),rett(.26,.20,.06,3),.012,'vetroc',0,0,0,.002);cuscino_('n1',q.p(0,-.35,.66),(.20,.55,.08),'cuscino',q.A);tubi('n1',[q.p(-.32,.25,.92),q.p(0,.32,.86),q.p(.32,.25,.92)],.016,'nero',6,8);box('n1',q.p(0,-.35,.15),(.20,.85,.13),'gomma',.10,3,q.A);[tubi('n1',[q.p(s*.42,.35,.06),q.p(s*.42,1.25,.05),q.p(s*.42,1.50,.18)],[.035,.035,.02],'nero',7,12) for s in(-1,1)];[tubi('n1',[q.p(s*.42,.85,.08),q.p(s*.22,.80,.42)],.022,'grigio',6) for s in(-1,1)]
def palma(n,x,z,h,sem):
    g=np.random.default_rng(sem);torn(n,[(.0,0),(.42,0),(.52,.55),(.55,.58),(.50,.62),(.46,.56),(0,.56)],'terra',(x,Y0,z),SU_,20);C=curva([(x,Y0+.5,z),(x+.12,Y0+h*.5,z+.05),(x+.38,Y0+h,z+.12)],12);tubi(n,C,np.linspace(.13,.085,12),'legno',9);c_=C[-1]
    for i in range(13):
        a=i*2*PI/13+g.random()*.3;e_=.75-.6*(i%3)*.5;d=np.array((math.cos(a),0,math.sin(a)));w=np.array((-d[2],0,d[0]));L=1.55+.35*g.random();f_=lambda t:c_+d*L*t+np.array((0,L*(e_*t-1.05*t*t),0));tubi(n,[f_(t) for t in np.linspace(0,1,8)],[.020,.014,.004],'foglia',4)
        for t in np.linspace(.12,1.,17 if not VEL else 6):
            p_=f_(t);v=nor(f_(min(1.02,t+.02))-f_(t-.02));l=.50*math.sin(PI*min(1,.16+.84*t))**.7*(1. if t<.97 else .55)
            for s_ in(-1,1):foglie_(n,p_,nor(w*s_*(.95-.45*t)+v*(.35+.75*t)+np.array((0,-.28-.25*g.random(),0))),nor(np.cross(v,w)),l*(.9+.2*g.random()),.026,'foglia',.10)
for i,(x,z,h) in enumerate(((-17.3,-24.2,3.2),(-5.4,-24.9,2.8),(-17.2,1.2,3.4),(15.6,-20.0,2.7))):palma('n2',x,z,h,i)
q=su(-9.6,-23.6);  # tettoia di foglie con le tavole
for a in(-1,1):
    for b in(-1,1):tubi('n2',[(-7.9+a*1.5,Y0,-22.6+b*1.1),(-7.9+a*1.5,Y0+2.3,-22.6+b*1.1)],.06,'legno',8)
for k_ in range(3):S=[[(-7.9+a*(2.0-1.9*t)*(1+.03*k_),Y0+2.2+1.25*t-.10*k_,-22.6+b*(1.6-1.5*t)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))] for t in(k_/3,(k_+1.25)/3 if k_<2 else 1.)];ar_('n2',loft(np.array(S),None,(0,1 if k_==2 else 0)),'paglia',ang=20)
[box('n2',(-9.9+.12*i,Y0+1.15,-22.2+.35*i),(.03,1.1,.26),('arancio','giallo')[i%2],.03,3,rx(.05)) for i in range(2)]
def vaso(n,x,z,sem):
    g=np.random.default_rng(sem);torn(n,[(0,0),(.24,0),(.34,.50),(.37,.52),(.37,.58),(.31,.58),(.29,.50),(0,.50)],'terra',(x,Y0,z),SU_,18)
    for i in range(15 if not VEL else 5):   # rami che si aprono, foglie strette a mazzetti, fiori in cima
        a=i*2.4+g.random()*.5;r_=.10+.40*math.sqrt((i+.5)/15);h=1.45-.55*(r_/.5)**2+.15*g.random();b=np.array((x+math.cos(a)*r_*.25,Y0+.50,z+math.sin(a)*r_*.25));e=np.array((x+math.cos(a)*r_,Y0+.52+h*.62,z+math.sin(a)*r_));C=curva([b,(b+e)/2+np.array((0,.10,0)),e],10);tubi(n,C,[.011,.005],'legno',5)
        for t in np.linspace(.22,1.,11):
            o=C[min(9,int(t*9))]+g.normal(size=3)*.006
            for j_ in range(3):q_=a+j_*2.09+t*7+g.random()*.6;foglie_(n,o,nor(np.array((math.cos(q_),.75+.5*t-.6*g.random(),math.sin(q_)))),(0,1,0),.115+.045*g.random(),.0125,'foglia',.10)
        if i%5<3:
            for m_ in range(6):   # fiore: cinque petali
                f_=nor(np.array((math.cos(a+m_*1.05)*.8,.7,math.sin(a+m_*1.05)*.8)));c_=C[-1]+f_*(.035+.03*g.random())+np.array((0,.02,0));u_=nor(np.cross(f_,(0,1,.1)));v_=np.cross(f_,u_)
                for y_ in range(5):e_=u_*math.cos(y_*1.2566)+v_*math.sin(y_*1.2566);foglie_(n,c_,nor(e_+f_*.35),f_,.030,.0105,('rosa','bianco')[sem%2],.04)
for i,(x,z) in enumerate(((-11.4,-24.4),(-9.9,-24.4),(-17.2,-24.3),(-17.2,1.0))):vaso('n0',x,z,i)
# ---------- dove si puo' camminare: celle occupate fra il ginocchio e la testa, gia' allargate del raggio di chi cammina
def impronta(nomi,x0,x1,z0,z1,y0,y1,p_=.1,r_=.23):
    from scipy.ndimage import binary_dilation
    nx,nz=int(round((x1-x0)/p_)),int(round((z1-z0)/p_));G=np.zeros((nx,nz),bool)
    for o in PZ:
        if o['n'].split('#')[0] not in nomi:continue
        T_=np.asarray(o['T']);A=o['P'][T_.reshape(-1,3)] if T_.ndim==2 else o['P'][T_];A=A[(A[:,:,1].min(1)<y1)&(A[:,:,1].max(1)>y0)]
        if not len(A):continue
        k=np.maximum(1,np.ceil(np.linalg.norm(A-np.roll(A,1,1),axis=2).max(1)/(p_*.5)).astype(int))
        for m in np.unique(k):
            B_=A[k==m];u,v=np.meshgrid(np.arange(m+1)/m,np.arange(m+1)/m,indexing='ij');w=u+v<=1.0001;u,v=u[w],v[w]
            for a in range(0,len(B_),4000):
                C_=B_[a:a+4000];Q_=C_[:,None,0]+(C_[:,None,1]-C_[:,None,0])*u[None,:,None]+(C_[:,None,2]-C_[:,None,0])*v[None,:,None];Q_=Q_.reshape(-1,3);Q_=Q_[(Q_[:,1]>y0)&(Q_[:,1]<y1)];a_=((Q_[:,0]-x0)/p_).astype(int);b_=((Q_[:,2]-z0)/p_).astype(int);ok=(Q_[:,0]>=x0)&(Q_[:,2]>=z0)&(a_<nx)&(b_<nz);G[a_[ok],b_[ok]]=1
    k=int(math.ceil(r_/p_));yy_,xx_=np.mgrid[-k:k+1,-k:k+1];G=binary_dilation(G,(yy_**2+xx_**2)*p_*p_<=r_*r_+1e-6)
    import base64
    return dict(x=x0,z=z0,p=p_,nx=nx,nz=nz,b=base64.b64encode(np.packbits(G.ravel()).tobytes()).decode())
FISSI=('bas','arr','hin','sed','cor')
GRI=dict(piano=impronta(FISSI,-18.5,17.5,-44.,16.,Y0+.30,Y0+1.72),torre=impronta(('bas','tor'),float(TC[0]-4.6),float(TC[0]+4.6),float(TC[1]-4.6),float(TC[1]+4.6),Y0+T1+.30,Y0+T1+1.72),pont=impronta(('pon',),-34.2,-30.2,-9.8,20.4,PY+.30,PY+1.72))
OST=[[[-11.4,-24.4,.40],[-9.9,-24.4,.40],[-17.2,-24.3,.40],[-17.2,1.0,.40]],[[-17.,-10.6,1.1],[16.2,-13.,.9],[15.8,-20.2,1.],[-5.,-41.,1.2],[-16.7,14.4,1.],[-6.0,-20.0,.9]],[[-17.3,-24.2,.55],[-5.4,-24.9,.55],[-17.2,1.2,.55],[15.6,-20.,.55]]+[[-7.9+a*1.5,-22.6+b*1.1,.12] for a in(-1,1) for b in(-1,1)]]
# due fogli di etichette: uno per i pezzi di fuori, uno per gli interni; le piu' grandi non oltre 210 mila punti
for k_,v_ in FOG.items():
    if v_[0]*v_[1]>210e3:t_=math.sqrt(210e3/(v_[0]*v_[1]));FOG[k_]=[int(v_[0]*t_),int(v_[1]*t_)]
GB=('hin','tor','sed');QA=[(i,n) for i,n in QUA if PZ[i]['n'] not in GB];QB=[(i,n) for i,n in QUA if PZ[i]['n'] in GB];FO=fogli({n:list(FOG[n]) for _,n in QA},QA);FO2=fogli({n:list(FOG[n]) for _,n in QB},QB);FE=fogli(FOGE,QUAE,2048)
Q={'bas':(.72,-.045),'arr':(.80,-.040),'hin':(.80,-.025),'tor':(.80,-.025),'sed':(.80,-.020),'cor':(.80,-.025),'vet':(1.,1.),'tut':(.8,.2),'ven':(1.,.4),'cop':(1.,.4),'pas':(1.,.4),'brl':(1.,.4),'tac':(1.,.4),'an1':(1.,.3),'an2':(1.,.3),'av1':(1.,1.),'av2':(1.,1.),'pon':(.80,-.020),'rab':(1.,.3),'man':(1.,.4),'n0':(.8,.2),'n1':(.9,.3),'n2':(.9,.3),'dec':(1.,1.)}
SOL=('bas','arr','hin','tor','sed','cor','pon','n0','n1','n2');T_B=('bas','arr','hin','tor','sed','cor')
scrivi('base.json',Q,dict(y=Y0,sch=[[rd(a) for a in q[:3]]+list(q[3:]) for q in SCH],fo=FO,fo2=FO2,fe=FE,rab=rd(RAB),man=rd(MAN),ban=[[rd(a) for a in b] for b in BAN],lup=[rd(a) for a in LUP],lur=[rd(a) for a in LUR],lap=rd(LAP),far=[rd(q[0]) for q in LAMPB if q[3]>20],pon=[PX,PY,(PZ0+PZ1)/2,(PZ1-PZ0)/2],orm=[ORM['x'],ORM['z']],bordo=[XA,XB,ZA,ZB,co],
    case=[[HX0,HX1,HZ0,HZ1,Y0+HR+.9],[OX0,OX1,OZ0,OZ1,Y0+P2+1.6],[TX0-1,TX1+1,TZ0-1,TZ1+1,Y0+T2+3.2],[MX-.8,MX+.8,MZ_-.8,MZ_+.8,Y0+MHt+3]],torre=rd([TC[0],Y0+T1,TC[1]]),porta=[rd(a) for a in PORTA],ven=[rd(a) for a in VEN],cop=rd(COP),tut=[rd(a) for a in TUT],moto=[rd(a) for a in MOTO],brl=rd(BRL),all=rd(ALL),aer=[AEX,Y0,AEZ],gri=GRI,ost=OST,rampa=[[float(a) for a in xr],[float(a) for a in yr],RZ0,RZ1],passo=[[-28.4,2.12,-5.4],[PX+.7,PY+.03,-1.2]]),
    dist=2.6,insieme=[(list(T_B),['bas','arr'],2.6),(['bas','hin'],['hin'],2.6),(['bas','tor'],['tor'],2.6),(['bas','sed'],['sed'],1.9),(['bas','arr','cor'],['cor'],1.8),(['bas','arr','cor','pon'],['pon'],1.6),(['bas','arr','cor','n0'],['n0'],1.2),(['bas','arr','n1'],['n1'],1.2),(['bas','arr','n2'],['n2'],1.2)],luci=dict(A=LAMPA,B=LAMPB,su=SOL,perc=95.5,ris=('sed','hin','tor','cor'),amb=dict(sed=.17,tor=.15,hin=.06),medie=dict(tut=.20)),mobili=('an1','an2','tut'),sottili=('pon',))
