# Piano terra della palazzina, con le stanze vere: ingresso, sala pronti (tute, caschi, salotto, cucina), infermeria, garage dell'ambulanza. Gira nell'ambito di base3d.py, dopo la palazzina.
# Misure del mondo della base (x verso il largo, z verso la bocca del porto). Pezzo 'sed'; vetri 'vet'; ante della porta 'an1' 'an2' (telaio) e 'av1' 'av2' (vetro)
S='sed';HS=3.18            # altezza dei soffitti
def fodera(n,pi,L,h,mat,fori=(),ql=1.5,y0=0.):   # una faccia sola, suddivisa, coi buchi
    xs=sorted({-L,L,*[a for f in fori for a in f[:2]]});ys=sorted({y0,h,*[min(h,max(y0,a)) for f in fori for a in f[2:]]});fit=lambda v:[a for i in range(len(v)-1) for a in np.linspace(v[i],v[i+1],max(2,int((v[i+1]-v[i])/ql)+2))[:-1]]+[v[-1]];X=fit(xs);Y=fit(ys);k=len(Y);P=[pi.p(x,y,0) for x in X for y in Y]
    facce(n,P,[(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1) for i in range(len(X)-1) for j in range(k-1) if not any(a<(X[i]+X[i+1])/2<b and c<(Y[j]+Y[j+1])/2<e for a,b,c,e in fori)],mat)
def muro2(pi,L,h=HS,fori=(),sp=0.,m1='calce',m2='zocc',zoc=1.06):   # parete a due colori con la cornice di legno e il battiscopa
    fodera(S,pi,L,zoc,m2,fori,ql=.62);fodera(S,pi,L,h,m1,fori,y0=zoc);a_=-L
    for f in sorted([f for f in fori if f[2]<=zoc])+[(L,L,0,0)]:
        if f[0]-a_>.04:
            box(S,pi.p((a_+f[0])/2,.05,.006),((f[0]-a_)/2,.05,.008),'legno',.003,1,pi.A)
        a_=f[1]
    a_=-L
    for f in sorted([f for f in fori if f[2]<zoc+.02 and f[3]>zoc])+[(L,L,0,0)]:
        if f[0]-a_>.04:box(S,pi.p((a_+f[0])/2,zoc,.010),((f[0]-a_)/2,.028,.012),'legno',.004,1,pi.A)
        a_=f[1]
def tramezza(x0,z0,x1,z1,fori=(),sp=.12,**k):   # muro sottile fra due stanze: dritto lungo x o lungo z, due facce, spallette, architravi. fori in metri dal primo capo
    a,b=np.array((x0,z0)),np.array((x1,z1));L=np.linalg.norm(b-a)/2;t=(b-a)/(2*L);c=(a+b)/2
    for s in(1,-1):
        N=np.array((-t[1],t[0]))*s;q=_terna((c[0]+N[0]*sp/2,Y0,c[1]+N[1]*sp/2),(N[0],0,N[1]));k_=1 if q.X[0]*t[0]+q.X[2]*t[1]>0 else -1;muro2(q,L,fori=[tuple(sorted(((f[0]-L)*k_,(f[1]-L)*k_)))+tuple(f[2:]) for f in fori],**k)
    for f in fori:
        m=a+t*(f[0]+f[1])/2;hx=(f[1]-f[0])/2;q=_terna((m[0],Y0,m[1]),(-t[1],0,t[0]))
        for s in(-1,1):box(S,q.p(s*(hx+.03),(f[3]+.05)/2,0),(.045,(f[3]+.05)/2,sp/2+.022),'legno',.006,1,q.A)
        box(S,q.p(0,f[3]+.03,0),(hx+.075,.045,sp/2+.022),'legno',.006,1,q.A)
def anta(x,z,rot,hx,h,mat='petrolio',vet=0,cern=1,n=S):   # porta gia' aperta o chiusa: cardine in (x,z), si stende verso rot
    d=np.array((math.cos(rot),0,-math.sin(rot)));q=Piano((x,Y0,z),d,(0,1,0));box(n,q.p(hx,h/2+.01,0),(hx,h/2,.020),mat,.006,1,q.A)
    if vet:prisma(n,q.sub(hx,h*.70,.020),rett(hx*.42,.26,.03,2),.004,'vetroc')
    for s in(-1,1):tubi(n,[q.p(2*hx-.09,1.02,s*.02),q.p(2*hx-.09,1.02,s*.065),q.p(2*hx-.21,1.02,s*.065)],.0095,'inox',7,8)
def quadretto(pi,x,y,hx,hy,nome,mat='legno',lab='qua',ris=700,b=.022):cornicetta(S,pi,x,y,hx,hy,hx+b,hy+b,.020,mat,0,.004,.002,.006);eti(S,pi,x,y,hx,hy,nome,lab,.012,ris)
def plafoniera(x,z,hx=.30,hz=.60,f=5.6,r=.18):box(S,(x,Y0+HS-.035,z),(hx+.02,.035,hz+.02),'bianco',.01,1);box(S,(x,Y0+HS-.072,z),(hx,.004,hz),'luce',.002,1);LAMPA.append(((x,Y0+HS-.10,z),(0,-1,0),r,f*.62))
def seggiola(x,z,rot,mat='legno',sed='legno'):
    q=su(x,z,0,rot);box(S,q.p(0,0,.45),(.205,.205,.016),sed,.012,2,q.A)
    for a in(-1,1):tubi(S,[q.p(a*.17,.17,0),q.p(a*.175,.18,.45),q.p(a*.17,.225,.86)],.014,mat,6,8);tubi(S,[q.p(a*.17,-.17,0),q.p(a*.165,-.165,.45)],.014,mat,6)
    for h in(.62,.74,.84):box(S,q.p(0,.215,h),(.155,.008,.026),mat,.005,1,q.A)
def tavolo(x,z,hx,hy,h,rot=0.,mat='legno',ga='grigio'):
    q=su(x,z,0,rot);box(S,q.p(0,0,h-.018),(hx,hy,.018),mat,.008,2,q.A);[tubi(S,[q.p(a*(hx-.07),b*(hy-.07),0),q.p(a*(hx-.07),b*(hy-.07),h-.03)],.022,ga,8) for a in(-1,1) for b in(-1,1)];return q
def divano(x,z,rot,L=1.0,mat='divano',posti=3):
    q=su(x,z,0,rot);box(S,q.p(0,.02,.20),(L,.40,.11),mat,.04,2,q.A);[box(S,q.p(a*(L-.08),b*.32,.05),(.03,.03,.05),'legno',.006,1,q.A) for a in(-1,1) for b in(-1,1)]
    w=(L-.12)/posti
    for i in range(posti):x_=-L+.12+w*(2*i+1);cuscino_(S,q.p(x_,-.03,.375),(w*.97,.36,.085),mat,q.A,None,.30,.30,22,10);cuscino_(S,q.sub(x_,.33,.62,pic=.18).o,(w*.96,.095,.23),mat,q.sub(0,0,0,pic=-.16).A,None,.32,.30,22,10)
    for a in(-1,1):cuscino_(S,q.p(a*(L-.02),.0,.42),(.095,.41,.17),mat,q.A,None,.30,.30,18,10)
    return q
def tuta(n,q,mat='telo',ma2='gomma',lab=None):   # muta stagna appesa: q origine al gancio, X di lato, Y in alto, Z verso chi guarda
    c=lambda x,y,h,A=None,m=mat,nu=16,nv=9:cuscino_(n,q.p(x,y,.0),h,m,A or q.A,None,.42,.42,nu,nv)
    tubi(n,[q.p(0,.02,0),q.p(0,-.03,0)],.004,'acciaio',4);tubi(n,[q.p(-.21,-.13,0),q.p(0,-.04,0),q.p(.21,-.13,0)],.007,'legno',5,8);c(0,-.38,(.225,.30,.075));c(0,-.70,(.185,.15,.075));torn(n,[(.075,-.05),(.062,0),(.055,.035),(.05,.035)],ma2,q.p(0,-.10,0),(q.X,-q.Z,q.Y),14,40,(0,0))
    for s in(-1,1):
        p1=q.sub(s*.105,-1.10,0,rot=s*.03);c(s*.105,-1.10,(.088,.38,.055),p1.A);c(s*.118,-1.50,(.070,.085,.075),None,ma2,12,7);p2=q.sub(s*.275,-.46,0,rot=s*.13);c(s*.275,-.46,(.058,.31,.045),p2.A);c(s*.315,-.80,(.040,.055,.030),None,ma2,10,6)
        for y in(-.62,):box(n,q.p(s*.295,y,.0),(.066,.020,.052),'strisce',.01,1,p2.A)
        box(n,q.p(s*.112,-1.22,0),(.094,.022,.062),'strisce',.01,1,p1.A)
    box(n,q.p(0,-.44,0),(.232,.022,.082),'strisce',.01,1,q.A);tubi(n,[q.p(-.17,-.20,.070),q.p(.02,-.42,.082),q.p(.16,-.66,.074)],.006,'nero',4,8)
    if lab:eti(n,q.sub(-.10,-.30,.079),0,0,.075,.030,'t|'+lab+'|n|b','qua',.0,700)
def casco(n,o,rot,mat='bianco',vis=1):
    d=np.array((math.cos(rot),0,-math.sin(rot)));A=(nor(np.cross((0,1,0),d)),(0,1.,0),d);o=np.asarray(o,float);cuscino_(n,o+(0,.115,0),(.108,.118,.138),mat,A,None,.95,.95,18,12);[torn(n,[(.050,0),(.052,.018),(.040,.026),(0,.028)],'nero',o+np.array(A[0])*s*.096+(0,.085,0),verso(np.array(A[0])*s),12) for s in(-1,1)]
    if vis:cuscino_(n,o+d*.045+(0,.135,0),(.100,.060,.105),'vetroc',A,None,.9,.9,14,8)
    box(n,o+d*.112+(0,.055,0),(.014,.010,.020),'nero',.004,1,A)
def armadio(pi,x,hx,h,z,mat,nome=None,gambe=1):
    box(S,pi.p(x,h/2+.05,z/2),(hx-.004,h/2,z/2),mat,.006,1,pi.A);p2=pi.sub(x,0,z);prisma(S,p2,rett(hx-.012,h/2-.012,.006,1),.010,mat,0,h/2+.05,0,.003);[box(S,p2.p(0,h-.10-.028*i,.0115),(hx*.55,.006,.002),'nero',.001,1,p2.A) for i in range(5)];box(S,p2.p(hx-.05,h*.55,.020),(.008,.045,.012),'inox',.003,1,p2.A)
    if nome:eti(S,p2,0,h-.32,hx*.62,.030,'t|'+nome+'|n|b','qua',.0106,700)
def lattina_(o,r,h,mat,n=S):torn(n,[(0,0),(r*.94,0),(r,.004),(r,h-.004),(r*.90,h),(0,h)],mat,o,SU_,12)
def piantana(x,z,h=1.2,m='terra',sem=3):   # pianta in vaso da interno, foglie larghe
    g=np.random.default_rng(sem);torn(S,[(0,0),(.15,0),(.20,.32),(.215,.33),(.215,.37),(.185,.37),(.175,.32),(0,.32)],m,(x,Y0,z),SU_,18)
    for i in range(11 if not VEL else 5):a=i*2.4+g.random()*.4;t=.35+.65*g.random();e=np.array((x+math.cos(a)*.30*t,Y0+.40+h*(.45+.45*g.random()),z+math.sin(a)*.30*t));C=curva([(x+math.cos(a)*.03,Y0+.32,z+math.sin(a)*.03),(np.array((x,Y0+.32,z))+e)/2+np.array((0,.12,0)),e],7);tubi(S,C,[.008,.004],'foglia',4);foglie_(S,e,nor(np.array((math.cos(a),.35-.5*g.random(),math.sin(a)))),(0,1,0),.30+.10*g.random(),.062,'foglia',.16)
# ---------- pavimenti, soffitti, muri
gx0,gx1,hx0,hx1,rx0,rx1=-17.302,-14.0,-13.88,-11.42,-11.30,-6.298;fz=-25.298
piana(S,gx0,gx1,-31.5,fz,Y0+.026,'pav',6,10);piana(S,gx0,gx1,-37.2,-31.62,Y0+.026,'piastr',6,9);piana(S,hx0,hx1,-36.9,fz,Y0+.026,'piastr',5,18);piana(S,rx0,rx1,-34.2,fz,Y0+.026,'parq',9,15)
for a,b,c,d_ in((gx0,gx1,-31.5,fz),(gx0,gx1,-37.2,-31.62),(hx0,hx1,-36.9,fz),(rx0,rx1,-34.2,fz)):
    n0=len(PZ);piana(S,a,b,c,d_,Y0+HS,'chiaro',max(3,int((b-a)/1.0)),max(4,int((d_-c)/1.0)));q_=PZ[n0];q_['T']=q_['T'][:,::-1];q_['N']=-q_['N']
quad(S,[(hx1,Y0+.027,-28.98),(rx0,Y0+.027,-28.98),(rx0,Y0+.027,-27.42),(hx1,Y0+.027,-27.42)],'legno');quad(S,[(gx1,Y0+.027,-29.06),(hx0,Y0+.027,-29.06),(hx0,Y0+.027,-28.14),(gx1,Y0+.027,-28.14)],'cemento');quad(S,[(gx1,Y0+.027,-34.06),(hx0,Y0+.027,-34.06),(hx0,Y0+.027,-33.14),(gx1,Y0+.027,-33.14)],'cemento')
quad(S,[(-17.1,Y0+.026,-25.30),(-14.3,Y0+.026,-25.30),(-14.3,Y0+.026,-24.99),(-17.1,Y0+.026,-24.99)][::1],'cemento');quad(S,[(-13.55,Y0+.026,-25.30),(-12.25,Y0+.026,-25.30),(-12.25,Y0+.026,-24.99),(-13.55,Y0+.026,-24.99)],'cemento')
tramezza(-13.94,fz,-13.94,-37.2,[(-(-28.14-fz),-(-29.06-fz),0,2.10),(-(-33.14-fz),-(-34.06-fz),0,2.10)])
tramezza(-11.36,fz,-11.36,-36.9,[(-(-27.42-fz),-(-28.98-fz),0,2.20)]);tramezza(gx0,-31.56,gx1,-31.56);tramezza(rx0,-34.26,rx1,-34.26)
muro2(par((hx0+hx1)/2,0,-36.9,'+z'),(hx1-hx0)/2);muro2(par((gx0+gx1)/2,0,-37.2,'+z'),(gx1-gx0)/2)
FO_=lambda c,L,fori:[tuple(sorted((c-a,c-b)))+(e,f) for a,b,e,f in fori]      # x del mondo -> x locale del muro visto da dentro (specchiato)
c_=(gx0+gx1)/2;muro2(par(c_,0,fz,'-z'),(gx1-gx0)/2,fori=FO_(c_,0,[(-17.1,-14.3,0,2.75)]));c_=(hx0+hx1)/2;muro2(par(c_,0,fz,'-z'),(hx1-hx0)/2,fori=FO_(c_,0,[(-13.55,-12.25,0,2.35)]));c_=(rx0+rx1)/2;muro2(par(c_,0,fz,'-z'),(rx1-rx0)/2,fori=FO_(c_,0,[(-11.25,-9.9,1.,2.35),(-8.9,-7.5,1.,2.35)]))
c_=(fz-34.2)/2;muro2(par(rx1,0,c_,'-x'),(fz+34.2)/2,fori=[(z-.70-c_,z+.70-c_,1.,2.35) for z in(-26.62,-29.86)]+[(-33.8-c_,-32.4-c_,1.,2.35)])
c_=(fz-31.5)/2;muro2(par(gx0,0,c_,'+x'),(fz+31.5)/2,fori=[(c_-z-.75,c_-z+.75,1.,2.35) for z in(-26.62,-29.86)]);c_=(-37.2-31.62)/2;muro2(par(gx0,0,c_,'+x'),(37.2-31.62)/2,fori=[(c_+36.34-.75,c_+36.34+.75,1.,2.35),(c_+33.1-.62,c_+33.1+.62,0,2.35)])
# davanzali interni
for v,x,z,h in(('-z',-10.575,fz,.70),('-z',-8.2,fz,.73),('-x',rx1,-26.62,.74),('-x',rx1,-29.86,.74),('-x',rx1,-33.1,.74),('+x',gx0,-26.62,.79),('+x',gx0,-29.86,.79),('+x',gx0,-36.34,.79)):q=par(x,.985,z,v);box(S,q.p(0,0,.05),(h,.016,.075),'legno',.006,1,q.A)
# ---------- ingresso: banco, chiavi, bacheca, trofei, stemma, porta della torre
for z in(-27.2,-30.2,-33.2,-35.8):plafoniera(-12.65,z,.22,.52,4.6)
q=par(-12.65,0,-36.9,'+z');box(S,q.p(0,1.06,.02),(.46,1.05,.028),'petrolio',.008,1,q.A);prisma(S,q.sub(0,1.55,.048),rett(.16,.30,.03,2),.004,'vetroc');tubi(S,[q.p(.34,1.02,.04),q.p(.34,1.02,.10),q.p(.20,1.02,.10)],.010,'inox',7,8);eti(S,q,0,2.36,.55,.10,'insegna|TORRE DI CONTROLLO|#f3f2ec|#0b3c48','qual',.012,420);[box(S,q.p(s*.50,1.09,.02),(.035,1.10,.035),'legno',.005,1,q.A) for s in(-1,1)];box(S,q.p(0,2.18,.02),(.535,.035,.035),'legno',.005,1,q.A)
q=par(hx1,0,-31.6,'-x');quadretto(q,.0,1.80,.90,.62,'bacheca|1','legno','qua',420,.035);quadretto(q,-2.15,1.72,.75,.52,'nautica|5','legno','qua',430,.03);eti(S,q,3.4,2.38,.42,.075,'insegna|SALA PRONTI|#f3f2ec|#0b3c48','qual',.012,420)
q=par(hx0,0,-31.2,'+x');quadretto(q,-.45,1.62,.44,.32,'chiavi|1','grigio','qua',620,.02);[tubi(S,[q.p(-.45-.36+.12*i,1.70-.20*j,.014),q.p(-.45-.36+.12*i,1.60-.20*j,.018)],.004,('ottone','acciaio')[(i+j)%2],4) for i in range(7) for j in range(2) if (i*3+j*5)%7!=2]
eti(S,q,-2.60,2.24,.40,.07,'insegna|GARAGE|#f3f2ec|#0b3c48','qual',.012,420);eti(S,q,2.40,2.24,.40,.07,'insegna|INFERMERIA|#f3f2ec|#1f7d43','qual',.012,420);quadretto(q,.60,1.72,.42,.42,'stemma','ottone','qua',420,.02);quadretto(q,4.2,1.65,.36,.48,'turni','legno','qua',520)
anta(-13.90,-29.06,.08,.44,2.06,'petrolio',1);anta(-14.02,-34.06,PI*.5+.25,.44,2.06,'bianco',1)
bx,bz=-12.02,-30.9;blocco(S,bx-.10,bx+.56,Y0,Y0+1.04,bz-.95,bz+.95,'legno',.02,2);blocco(S,bx-.16,bx+.58,Y0+1.04,Y0+1.09,bz-1.0,bz+1.0,'crusc',.012,2);eti(S,par(bx-.105,.58,bz,'-x'),0,0,.34,.34,'stemma','qua',.0,420,cerchio(.34,32))
q=su(bx+.22,bz-.25,1.09,-PI/2);qs=q.sub(0,.02,.30);qs=Piano(q.p(0,.05,.34),q.X,nor(q.Z*.97+q.Y*.22));cornicetta(S,qs,0,0,.27,.165,.285,.18,.024,'nero',0,.008,.003,.006);SCH.append([qs.p(0,0,.018),qs.X,qs.Y,.27,.165]);tubi(S,[qs.p(0,-.17,-.01),q.p(0,.09,.0)],.018,'nero',7);box(S,q.p(0,.09,.008),(.12,.08,.008),'nero',.004,1,q.A);prisma(S,Piano(q.p(0,-.20,0),q.X,q.Y),rett(.20,.065,.01,1),.012,'nero');cornetta(S,Piano(q.p(.62,-.05,0),q.X,q.Y),0,0,'nero',None,.4,.075);tazza(S,q.p(-.48,-.12,0),.036,.085,'rosso');eti(S,Piano(q.p(-.62,.10,0),q.X,q.Y),0,0,.15,.105,'quaderno','qua',.004,700,None,.2)
o_=None
# vetrina dei trofei: nave in miniatura, coppe, medaglie
q=par(hx0,0,-35.1,'+x');z_=.34;box(S,q.p(0,.42,z_/2),(.62,.42,z_/2),'legno',.008,1,q.A);[box(S,q.p(0,y,z_/2),(.60,.006,z_/2-.01),'trasp',.002,1,q.A) for y in(1.22,1.56)];[box(S,q.p(s*.61,1.36,z_-.012),(.012,.52,.012),'ottone',.003,1,q.A) for s in(-1,1)];box(S,q.p(0,1.89,z_/2),(.62,.02,z_/2),'legno',.006,1,q.A);LAMPA.append((q.p(0,1.84,z_/2),(0,-1,0),.06,.8))
for x,y,r in((-.40,.845,.075),(-.10,1.23,.055),(.42,1.23,.065),(.10,1.57,.05),(-.42,1.57,.045)):torn(S,[(r*.7,0),(r*.7,.018),(r*.16,.03),(r*.14,.10),(r*.5,.13),(r,.20),(r*1.05,.27),(r*.96,.27),(r*.4,.15),(0,.14)],'ottone' if x<.2 else 'acciaio',q.p(x,y,z_*.5),SU_,16)
qm=q.sub(.18,.86,z_*.52);P=[];[P.append([qm.p(t_*.27,.02+.018*abs(t_)**2-.05*(k_==0),(.0 if k_==1 else (k_-1)*.055*(1-abs(t_)**2.4)))-qm.Y*(.0 if k_!=1 else .055*(1-abs(t_)**3)) for k_ in(2,1,0)]) for t_ in np.linspace(-1,1,11)];g_=maglia(np.array(P));ar_(S,g_,'petrolio',ang=60);ar_(S,(g_[0],[f[::-1] for f in g_[1]],g_[2]),'petrolio',ang=60);box(S,qm.p(-.02,.045,0),(.085,.022,.026),'bianco',.004,1,qm.A);tubi(S,[qm.p(-.05,.06,0),qm.p(-.05,.17,0)],.003,'acciaio',4);box(S,qm.p(0,.018,0),(.24,.003,.045),'legno',.001,1,qm.A)
estintore(S,(hx0+.14,Y0,-30.4),.42,.072,'rosso',(0,1,0),(1,0,0));q=par(hx0,0,-26.0,'+x');box(S,q.p(0,1.15,.07),(.30,.34,.07),'rosso',.01,1,q.A);eti(S,q,0,1.15,.26,.30,'insegna|IDRANTE|#ffffff|#c81a0e','qua',.1405,360);eti(S,par(-12.9,0,fz,'-z'),0,2.62,.26,.13,'uscita','qual',.012,520);piantana(-13.45,-36.3,1.25,'terra',5);piantana(-11.85,-26.0,1.0,'bianco',9)
torn(S,[(0,0),(.12,0),(.135,.50),(.125,.50),(.11,.02),(0,.02)],'ottone',(-13.62,Y0,-27.5),SU_,16);[tubi(S,[(-13.62+.03*i,Y0+.04,-27.5+.02*i),(-13.66+.05*i,Y0+.78,-27.55+.06*i),(-13.62+.05*i,Y0+.84,-27.5+.06*i)],[.018,.022,.010],('nero','blus','rosso')[i],6,8) for i in range(3)]
prisma(S,su(-12.9,-26.3,.026),rett(.62,.42,.02,1),.010,'tappeto',0,0,0,.003);eti(S,su(-12.9,-26.3,.026),0,0,.40,.11,'t|BENTORNATI|#c9cdca|#2a3034','qua',.0106,420)
# ---------- sala pronti: tute sull'asta, caschi, stivali, armadietti, panca
for x,z in((-10.2,-26.9),(-7.4,-26.9),(-10.2,-30.0),(-7.4,-30.0),(-8.8,-32.7)):plafoniera(x,z,.28,.52,4.4)
q=par((rx0+rx1)/2,0,-34.2,'+z')
for i,nm in enumerate(('FERRO','LUNA','BRUNO','STELLA','MARIS','COSTA','VENTO','SOLE')):armadio(q,-2.18+.45*i,.225,1.88,.46,'petrolio' if i%4 in(0,3) else 'grigio' if 0 else 'petrolio',nm)
box(S,q.p(-.60,2.02,.23),(1.80,.02,.24),'grigio',.006,1,q.A);[borsa(S,Piano(q.p(-1.75+.92*i,2.04,.24),q.X,-q.Z),0,0,.26,.14,.12,('telo','petrolio','oliva')[i%3],('SOCCORSO','LUNA','GUARDIA')[i%3],1,0) for i in range(3)]
box(S,q.p(1.96,1.05,.02),(.44,1.04,.024),'legno',.006,1,q.A);eti(S,q,1.96,2.26,.36,.065,'insegna|DORMITORI|#f3f2ec|#0b3c48','qual',.012,420);tubi(S,[q.p(1.62,1.02,.04),q.p(1.62,1.02,.09),q.p(1.75,1.02,.09)],.010,'inox',7,8)
q=par(rx1,0,-31.45,'-x');tubi(S,[q.p(-1.42,1.86,.34),q.p(1.42,1.86,.34)],.020,'inox',10);[tubi(S,[q.p(x,1.86,.34),q.p(x,1.96,.17),q.p(x,1.98,0)],.014,'inox',7,8) for x in(-1.35,0,1.35)];box(S,q.p(0,2.10,.17),(1.46,.016,.17),'legno',.006,1,q.A)
for i in range(6):
    x=-1.16+.465*i;tuta(S,q.sub(x,1.85,.34),('telo','telo','giallo','telo','telo','giallo')[i],'gomma',('FERRO','LUNA','BRUNO','STELLA','MARIS','COSTA')[i]);casco(S,q.p(x,2.116,.17),PI,('bianco','arancio','bianco','giallo','bianco','arancio')[i])
    for s in(-1,1):o=q.p(x+s*.065,0,.42);cuscino_(S,o+(0,.045,0)+q.Z*.05,(.046,.045,.13),'giallo' if i%3==1 else 'nero',q.A,None,.6,.6,12,7);torn(S,[(.044,.06),(.050,.20),(.054,.36),(.050,.36),(.042,.10)],'giallo' if i%3==1 else 'nero',o,SU_,12,40,(0,0))
qb=su(-7.45,-31.45,0,PI/2);[box(S,qb.p(0,-.12+.12*i,.44),(1.25,.050,.016),'legno',.006,1,qb.A) for i in range(3)];[tubi(S,[qb.p(a,-.17,0),qb.p(a,-.17,.42),qb.p(a,.17,.42),qb.p(a,.17,0)],.017,'grigio',7,14) for a in(-1.0,0,1.0)]
# ---------- salotto: divano, poltrona, televisore, tavolino, calcio balilla
prisma(S,su(-8.35,-27.35,.026),rett(1.35,1.02,.03,1),.012,'tappeto',0,0,0,.004);divano(-8.2,-28.65,0,1.02);divano(-6.92,-27.1,-PI/2,.52,'divano',1);qt=tavolo(-8.35,-27.35,.48,.28,.40,0,'legno','nero')
tazza(S,qt.p(-.22,.05,.40),.036,.085,'bianco');tazza(S,qt.p(.10,-.12,.40),.036,.085,'petrolio');eti(S,Piano(qt.p(.24,.08,.40),qt.X,qt.Y),0,0,.13,.17,'copertina|1','qua',.006,700,None,.3);eti(S,Piano(qt.p(.20,.04,.40),qt.X,qt.Y),0,0,.13,.17,'copertina|2','qua',.003,700,None,-.2);[eti(S,Piano(qt.p(-.05+.04*i,.14-.02*i,.40),qt.X,qt.Y),0,0,.030,.044,'carta_|'+str(i),'qua',.002+.0008*i,1100,None,.3*i-.5) for i in range(4)]
q=par(-8.2 if 0 else -9.42,0,fz,'-z');q=par(-9.40,0,fz,'-z');cornicetta(S,q,0,1.72,.36,.215,.385,.24,.050,'nero',0,.008,.004,.010);SCH.append([q.p(0,1.72,.044),q.X,q.Y,.36,.215]);LAMPA.append((q.p(0,1.72,.15),tuple(q.Z),.2,.5))
torn(S,[(.15,0),(.15,.02),(.02,.03),(.016,1.52),(0,1.53)],'ottone',(-6.62,Y0,-28.55),SU_,16);torn(S,[(.10,.22),(.19,0),(.185,0),(.095,.215)],'crema',(-6.62,Y0+1.42,-28.55),SU_,20,50,(0,0));lattina_((-6.62,Y0+1.47,-28.55),.032,.09,'luce');LAMPA.append(((-6.62,Y0+1.50,-28.55),None,.05,1.5))
q=su(-10.35,-26.75,0,PI/2);box(S,q.p(0,0,.80),(.62,.34,.085),'legno',.012,2,q.A);[box(S,q.p(a*.54,b*.28,.36),(.035,.035,.36),'legno',.006,1,q.A) for a in(-1,1) for b in(-1,1)];eti(S,Piano(q.p(0,0,.80),q.X,q.Y),0,0,.56,.28,'campo','qua',.030,420);[box(S,q.p(0,s*.325,.915),(.62,.022,.035),'legno',.006,1,q.A) for s in(-1,1)];[box(S,q.p(s*.60,0,.915),(.022,.34,.035),'legno',.006,1,q.A) for s in(-1,1)]
for i,(k_,m) in enumerate(((1,'rosso'),(2,'rosso'),(3,'blus'),(5,'rosso'),(5,'blus'),(3,'rosso'),(2,'blus'),(1,'blus'))):
    x=-.49+.14*i;s=1 if m=='rosso' else -1;tubi(S,[q.p(x,-.50 if s>0 else -.40,.925),q.p(x,.40 if s>0 else .50,.925)],.0075,'inox',6);tubi(S,[q.p(x,s*-.48,.925),q.p(x,s*-.58,.925)],.014,'nero',7)
    for j in range(k_):y=(j-(k_-1)/2)*(.54/max(k_,2.2));box(S,q.p(x,y,.905),(.010,.014,.044),m,.004,1,q.A);torn(S,[(0,-.012),(.011,0),(0,.012)],'crema',q.p(x,y,.962),SU_,7)
# ---------- cucina e tavola
q=par(rx0,0,-31.75,'+x');L=1.62;box(S,q.p(0,.44,.29),(L,.44,.28),'bianco',.008,1,q.A);box(S,q.p(0,.90,.31),(L+.02,.020,.31),'crusc',.008,1,q.A);box(S,q.p(0,.05,.24),(L,.05,.24),'nero',.004,1,q.A)
for i in range(5):x=-L+.324*(2*i+1);prisma(S,q.sub(x,.49,.57),rett(.31,.355,.006,1),.014,'calce',0,0,0,.004);tubi(S,[q.p(x-.10,.79,.60),q.p(x+.10,.79,.60)],.006,'inox',5)
foro(S,Piano(q.p(-.85,.92,.31),q.X,-q.Z),rett(.24,.19,.03,2),rett(.20,.15,.03,2),[(0,0),(0,.004),(1,.004),(1,-.11)],'inox');quad(S,[q.p(-.85+a*.20,.80,.31+b*.15) for a,b in((-1,1),(1,1),(1,-1),(-1,-1))],'inox');tubi(S,[q.p(-.85,.92,.10),q.p(-.85,1.16,.10),q.p(-.85,1.22,.20),q.p(-.85,1.14,.27)],.011,'inox',7,10);prisma(S,Piano(q.p(.05,.92,.31),q.X,-q.Z),rett(.27,.23,.02,2),.006,'nero');[torn(S,[(.075,0),(.075,.012),(.05,.014)],'nero',q.p(.05+a,.926,.31+b),SU_,16,40,(0,1)) for a,b in((-.13,-.10),(.13,-.10),(-.13,.11),(.13,.11))]
o=q.p(-.08,.94,.21);torn(S,[(.050,0),(.052,.005),(.040,.075),(.036,.082),(.036,.088),(.048,.17),(.050,.175),(.020,.195),(.012,.20),(.014,.215),(0,.22)],'allu',o,SU_,8,20);tubi(S,[o+q.X*.045+(0,.155,0),o+q.X*.095+(0,.15,0),o+q.X*.085+(0,.09,0)],.008,'nero',5,8)      # la moka
blocco(S,rx0+.10,rx0+.44,Y0+.92,Y0+1.30,-32.62,-32.30,'nero',.02,2);box(S,(rx0+.30,Y0+1.02,-32.46),(.15,.02,.13),'inox',.004,1);tazza(S,(rx0+.36,Y0+1.04,-32.46),.030,.06,'bianco');blocco(S,rx0+.06,rx0+.42,Y0+.92,Y0+1.20,-33.30,-32.80,'bianco',.012,2);prisma(S,par(rx0+.42,1.06,-32.98,'+x'),rett(.17,.10,.01,1),.006,'vetroc')
fodera(S,q.sub(0,0,.004),L,1.46,'piastr',y0=.92);[armadio_ for armadio_ in ()];[box(S,q.p(-L+.405*(2*i+1),1.90,.17),(.40,.36,.165),'bianco',.006,1,q.A) for i in range(3)];[tubi(S,[q.p(-L+.405*(2*i+1)+.30,1.62,.35),q.p(-L+.405*(2*i+1)+.30,1.76,.35)],.006,'inox',5) for i in range(3)];[tazza(S,q.p(.98+.13*i,1.30,.09),.034,.075,('rosso','bianco','petrolio','giallo')[i]) for i in range(4)];box(S,q.p(1.17,1.28,.09),(.28,.010,.07),'legno',.004,1,q.A);eti(S,q,1.35,2.04,.17,.17,'orologio|7.35','qua',.012,520,cerchio(.17,28))
[torn(S,[(.040,0),(.043,.10),(.036,.12),(.036,.135),(0,.137)],m_,q.p(.42+.10*i,.92,.12),SU_,12) for i,m_ in enumerate(('legno','bianco','rosso'))];eti(S,Piano(q.p(-.40,.92,.34),q.X,-q.Z),0,0,.14,.10,'t|TAGLIERE|#a9763f|#c08d55','qua',.012,300);box(S,q.p(-.40,.926,.34),(.145,.006,.105),'legno',.003,1,q.A)
blocco(S,rx0+.04,rx0+.66,Y0+.02,Y0+1.86,-34.12,-33.46,'calce',.03,2);p2=par(rx0+.66,0,-33.79,'+x');box(S,p2.p(0,1.22,.004),(.31,.006,.004),'nero',.002,1,p2.A);tubi(S,[p2.p(-.25,.72,.03),p2.p(-.25,1.14,.03)],.009,'inox',6);tubi(S,[p2.p(-.25,1.30,.03),p2.p(-.25,1.62,.03)],.009,'inox',6);[eti(S,p2,x,y,hx,hy,nm,'qua',.004,700,None,r) for x,y,hx,hy,nm,r in((.06,1.62,.055,.075,'foto|1',.06),(.17,1.50,.05,.065,'testo|SPESA|#fff6c8|#1d3a8a|6',-.08),(-.06,1.44,.045,.045,'orologio|3',0),(.10,.96,.075,.055,'foto|2',-.05))]
qt=tavolo(-8.95,-31.2,.46,.86,.75,0,'legno','legno');[seggiola(-8.95+s*.74,-31.2+b,(-PI/2 if s>0 else PI/2)+(.25 if b<0 and s>0 else 0),'legno') for s in(-1,1) for b in(-.48,.42)];[torn(S,[(.0,.004),(.07,.004),(.115,.018),(.112,.020),(.07,.008),(0,.008)],'bianco',qt.p(a,b,.75),SU_,20) for a,b in((.22,-.45),(-.22,-.40),(.22,.45))];torn(S,[(0,0),(.036,0),(.038,.17),(.014,.24),(.014,.30),(0,.30)],'verdes',qt.p(-.05,.10,.75),SU_,14);[lattina_(qt.p(a,b,.75),.030,.10,'trasp') for a,b in((.12,-.18),(-.12,-.16),(.10,.20))];torn(S,[(0,.0),(.10,.0),(.15,.06),(.145,.06),(.09,.01),(0,.01)],'paglia',qt.p(.02,.52,.75),SU_,18);[cuscino_(S,qt.p(.02+.04*a,.52+.03*b,.80),(.045,.035,.030),'legno',qt.A,None,.9,.9,10,6) for a,b in((-1,0),(1,.5),(0,-1))]
plafoniera(-10.6,-32.9,.20,.40,2.6)
# pareti della sala: fotografie dei salvataggi, turni, meteo, carta, lavagna
q=par(rx0,0,-27.0 if 0 else -26.35,'+x');[quadretto(q,-.55+.62*i,1.70+.06*(i%2),.24,.18,'foto|'+str(1+i%2),'legno','qua',620) for i in range(2)];q=par(-7.0,0,fz,'-z');quadretto(q,-.05,1.70,.20,.28,'meteo','legno','qua',620);q=par(rx1,0,-28.24,'-x');quadretto(q,0,1.66,.44,.32,'lavagna|1','allu','qua',620,.018)
# ---------- infermeria
for z in(-33.2,-35.9):plafoniera(-15.66,z,.26,.52,5.2)
q=su(-16.35,-35.35,0,PI/2);box(S,q.p(0,0,.52),(.98,.40,.030),'inox',.01,1,q.A);cuscino_(S,q.p(0,0,.62),(.97,.39,.075),'bianco',q.A,None,.20,.22,30,10);cuscino_(S,q.p(-.70,0,.72),(.22,.30,.060),'calce',q.A,None,.55,.5,20,10);cuscino_(S,q.p(.35,0,.69),(.60,.405,.030),'petrolio',q.A,None,.25,.25,24,8);[tubi(S,[q.p(a*.80,b*.34,.08),q.p(a*.80,b*.34,.50)],.020,'inox',7) for a in(-1,1) for b in(-1,1)];[torn(S,[(.06,-.016),(.06,.016)],'nero',q.p(a*.80,b*.34,.06),(q.Y,q.Z,q.X),12) for a in(-1,1) for b in(-1,1)];[tubi(S,[q.p(-.35,s*.42,.62),q.p(-.35,s*.42,.88),q.p(.30,s*.42,.88),q.p(.30,s*.42,.62)],.011,'inox',6,14) for s in(-1,1)]
tubi(S,[(-17.05,Y0+.02,-34.1),(-17.05,Y0+1.95,-34.1)],.012,'inox',7);tubi(S,[(-17.17,Y0+1.93,-34.1),(-16.93,Y0+1.93,-34.1)],.008,'inox',6);cuscino_(S,(-16.96,Y0+1.74,-34.1),(.055,.10,.022),'trasp',None,None,.5,.5,12,8);tubi(S,[(-16.96,Y0+1.64,-34.1),(-16.95,Y0+1.2,-34.05),(-16.7,Y0+.85,-34.5)],.0035,'trasp',4,12);torn(S,[(.20,.0),(.20,.03),(.02,.05)],'inox',(-17.05,Y0,-34.1),SU_,14)
q=par(-15.66,0,-37.2,'+z');box(S,q.p(-.55,.45,.24),(1.05,.45,.23),'bianco',.008,1,q.A);box(S,q.p(-.55,.92,.25),(1.07,.018,.25),'inox',.006,1,q.A);[prisma(S,q.sub(-1.25+.70*i,.48,.47),rett(.335,.38,.006,1),.012,'calce',0,0,0,.004) for i in range(3)];[box(S,q.p(-1.25+.70*i,1.82,.15),(.34,.34,.145),'bianco',.006,1,q.A) for i in range(3)];prisma(S,q.sub(-1.25,1.82,.295),rett(.30,.30,.01,1),.004,'trasp');eti(S,q,-.55,1.82,.13,.13,'croce','qua',.297,520);eti(S,q,1.02,1.72,.30,.42,'testo|IPOTERMIA|#f1efe4|#1f7d43|11','qua',.006,520)
[lattina_(q.p(-1.35+.11*i,.94,.20+.05*(i%2)),.028+.006*(i%3),.10+.05*(i%2),('bianco','ottone','bianco','blus','trasp','rosso')[i]) for i in range(6)];foro(S,Piano(q.p(.12,.94,.26),q.X,-q.Z),rett(.20,.16,.03,2),rett(.17,.13,.03,2),[(0,0),(0,.003),(1,.003),(1,-.10)],'inox');tubi(S,[q.p(.12,.94,.08),q.p(.12,1.18,.08),q.p(.12,1.22,.18),q.p(.12,1.15,.24)],.010,'inox',7,10)
q=par(gx1,0,-35.9,'-x');qs=q.sub(-.10,1.55,.10,pic=0);cornicetta(S,qs,0,0,.21,.15,.235,.175,.05,'bianco',0,.01,.004,.006);SCH.append([qs.p(0,0,.045),qs.X,qs.Y,.21,.15]);tubi(S,[qs.p(0,0,0),q.p(-.10,1.55,0)],.02,'grigio',7);[torn(S,[(0,0),(.085,0),(.085,.62),(.05,.72),(.022,.75),(.022,.82),(0,.82)],m_,(gx1-.22,Y0,-36.72+.22*i),SU_,16) for i,m_ in enumerate(('verdes','bianco'))];box(S,(gx1-.22,Y0+.45,-36.61),(.10,.015,.24),'acciaio',.004,1)
q=su(-14.85,-35.0,0,.4);torn(S,[(.20,0),(.20,.02),(.03,.05),(.03,.44)],'inox',q.o,SU_,16);torn(S,[(.0,.0),(.17,0),(.18,.03),(.17,.06),(0,.065)],'nero',q.p(0,0,.44),SU_,20);q=par(gx0,0,-32.35,'+x');[box(S,q.p(0,.30+.42*i,.17),(.50,.012,.17),'inox',.004,1,q.A) for i in range(4)];[tubi(S,[q.p(a*.49,0,b),q.p(a*.49,1.75,b)],.012,'inox',6) for a in(-1,1) for b in(.02,.32)]
for i in range(4):
    for j in range(3):box(S,q.p(-.32+.32*j,.36+.42*i+.0,.17),(.135,.050+.012*((i+j)%2),.13),('telo','bianco','ottone','petrolio')[(i+j)%4],.03,2,q.A)
C=[(-15.35+.045*math.sin(i*1.05)*(1 if i%2 else 1),-34.35-.0-.118*i) for i in range(15)];P=np.array([[(x+.03*math.sin(i*1.9+y*2.),Y0+y,z) for y in(.35,1.2,2.25)] for i,(x,z) in enumerate(C)]);g_=maglia(P);ar_(S,g_,'calce',ang=70);ar_(S,(g_[0],[f[::-1] for f in g_[1]],g_[2]),'calce',ang=70);tubi(S,[(-15.35,Y0+2.27,-34.25),(-15.35,Y0+2.27,-36.05),(-17.3,Y0+2.27,-36.05)],.010,'inox',6)
# ---------- garage dell'ambulanza
for z in(-27.4,-30.2):plafoniera(-15.66,z,.12,.75,4.6)
q=par(-15.66,0,-31.5,'+z');[box(S,q.p(-.55,.25+.52*i,.22),(1.02,.014,.21),'grigio',.004,1,q.A) for i in range(4)];[tubi(S,[q.p(-.55+a*1.0,0,b),q.p(-.55+a*1.0,1.95,b)],.018,'arancio',6) for a in(-1,1) for b in(.03,.41)]
for i in range(4):
    for j in range(4):
        if (i*5+j*3)%7!=1:h=.13+.035*((i*3+j)%3);box(S,q.p(-1.30+.50*j,.264+.52*i+h,.22),(.20,h,.17),('telo','grigio','petrolio','bianco','giallo','blus')[(i*2+j)%6],.02,2,q.A);eti(S,q,-1.30+.50*j,.264+.52*i+h,.10,.035,'t|'+('BENDE','OSSIGENO','COPERTE','STECCHE','GUANTI','FLEBO')[(i*2+j)%6]+'|n|b','qua',.3915,420)
[ruota(S,(-14.62,Y0+.12+.23*i,-31.05),.36,.11,SU_,'bianco') for i in range(3)];q=par(gx0,0,-28.24,'+x');prisma(S,q,rett(.52,.60,.02,1),.02,'grigio',0,1.62,0,.004);[tubi(S,[q.p(-.40+.13*i,1.30+.05*(i%3),.04),q.p(-.40+.13*i,1.78+.04*(i%2),.04)],.010+.004*(i%2),('acciaio','rosso','nero')[i%3],6) for i in range(7)];[torn(S,[(.028,0),(.15,.03),(.155,.05),(.10,.06),(.02,.48),(0,.48)],'arancio',(-17.0,Y0+.02+.06*i,-30.9),SU_,14) for i in range(3)]
q=su(-14.62,-29.75 if 0 else -26.6,0,PI/2);box(S,q.p(0,0,.62),(.92,.24,.030),'arancio',.02,2,q.A);cuscino_(S,q.p(0,0,.68),(.90,.22,.045),'nero',q.A,None,.25,.3,24,8);cuscino_(S,q.p(-.66,0,.76),(.20,.18,.05),'bianco',q.A,None,.6,.5,14,8);[tubi(S,[q.p(a*.72,b*.20,.10),q.p(-a*.55,b*.20,.60)],.014,'allu',6) for a in(-1,1) for b in(-1,1)];[torn(S,[(.075,-.02),(.075,.02)],'nero',q.p(a*.72,b*.22,.08),(q.Z,q.X,q.Y),12) for a in(-1,1) for b in(-1,1)];[box(S,q.p(x,0,.735),(.022,.235,.006),'rosso',.002,1,q.A) for x in(-.25,.20,.60)]
rotolo(S,(gx1-.10,Y0+1.55,-29.7),((0,0,1),(0,1,0),(-1,0,0)) if 0 else ((0,0,1.),(0,1.,0),(-1.,0,0)),.24,.020,6,'gomma',2);q=par(gx1,0,-29.7,'-x');box(S,q.p(0,1.55,.06),(.05,.30,.05),'rosso',.01,1,q.A);eti(S,q,0,1.98,.20,.05,'insegna|LAVAGGIO|#f3f2ec|#0b3c48','qua',.006,420);[box(S,(gx0+.45+.30*i,Y0+.20,-31.0 if 0 else -30.2),(.11,.17,.16),('rosso','verdes')[i],.03,2) for i in range(2)]
eti(S,su(-15.7,-28.4,.0262),0,0,.55,.42,'olio','dec' if 0 else 'qua',.0,10) if 0 else None
# ---------- porta d'ingresso scorrevole: due ante di vetro col telaio
q=par(-12.9,0,-25.14,'+z');foro(B,par(-12.9,0,-25.0,'+z'),rett(.65,1.175,.01,1),rett(.60,1.125,.01,1),[(0,-.28),(0,.02),(1,.02),(1,-.28)],'bianco',0,1.175);box(B,q.p(0,2.27,0),(.60,.06,.09),'grigio',.01,1,q.A)
for s,n_,v_ in((-1,'an1','av1'),(1,'an2','av2')):
    c=Piano((0,0,0),(1,0,0),(0,1,0));foro(n_,c,rett(.30,1.10,.006,1),rett(.268,1.05,.006,1),[(0,-.018),(0,.018),(1,.018),(1,-.018)],'inox',0,1.105);foro(n_,Piano((0,0,0),(-1,0,0),(0,1,0)),rett(.30,1.10,.006,1),rett(.268,1.05,.006,1),[(0,-.018),(0,.018),(1,.018),(1,-.018)],'inox',0,1.105);[tubi(n_,[c.p(-s*.21,.85,z_*.02),c.p(-s*.21,.85,z_*.05),c.p(-s*.21,1.35,z_*.05),c.p(-s*.21,1.35,z_*.02)],.011,'inox',7,10) for z_ in(-1,1)];quad(v_,[(a,b,0) for a,b in((-.268,.055),(.268,.055),(.268,2.155),(-.268,2.155))],'vetro');eti(n_,Piano((0,1.45,.0),(1,0,0),(0,1,0)),0,0,.10,.10,'stemma','qua',.003,420,cerchio(.10,24));eti(n_,Piano((0,1.45,.0),(-1,0,0),(0,1,0)),0,0,.10,.10,'stemma','qua',.003,420,cerchio(.10,24))
PORTA=[[-13.20,Y0+.02,-25.14],[-12.60,Y0+.02,-25.14]]
