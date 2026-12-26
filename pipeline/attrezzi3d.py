"""Attrezzi del soccorritore, aereo da turismo ammarato. Scrive attrezzi.json, aereo.json (la base con la piazzola sta in base3d.py).
uso: python attrezzi3d.py USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER quale [veloce]      quale: attrezzi | aereo"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
OUT,TMP,BPY,MESHOPT,COSA=sys.argv[1:6];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='bianco arancio petrolio giunto gomma nero acciaio allu grigio interno cuscino schermo tasto cinghia rosso verde lente antis luce giallo telo plastica ottone coperta cima vetro dec blu crema rete'.split()
exec(open(QUI+'/mezzi_kit.py').read())
if COSA=='attrezzi':
    # casco del soccorritore: origine all'osso della testa (0,1.50,.036) riportato a zero; testa: centro circa y+.13, z+.03
    def calotta(n,mat,g=1.,fronte=.060,basso=-.035):
        r=[]
        for a in np.linspace(0,PI*.62,16):
            r.append([(math.sin(a)*math.sin(b)*.103*g,.130+math.cos(a)*.128*g,.022+math.sin(a)*math.cos(b)*(.128 if math.cos(b)>0 else .122)*g) for b in np.linspace(0,2*PI,41)])
        p=Pelle(np.array(r),sp=.010,mat=mat,chiusa=True);d=p.taglia(np.maximum(-(p.y-.128+.03*np.clip(-p.z*8,-1,1)),-(p.z+.40)) if 0 else .118-.105*sst(.05,-.02,p.z)-p.y);p.gr[~d]=0;p.gr[d]=1;return p
    p=calotta('casco','arancio');p.riga(p.x,.012,'bianco',sel=p.gr==1);p.riga(np.abs(p.x)-.045,.004,'petrolio',sel=p.gr==1);p.esce('casco',p.gr==1);p.esce('casco',p.gr==1,dentro=True,mat='nero')
    for y in(.18,.205,.23):
        for z in(-.02,.035):box('casco',(0,y+.028 if y<.2 else y+.02,z),(.0,.0,.0),'nero') if 0 else None
    for s in(1,-1):
        tubi('casco',[(s*.100,.115,.03),(s*.088,.03,.055),(s*.05,-.035,.095),(0,-.05,.108)],.006,'cinghia',6,12);tubi('casco',[(s*.100,.09,-.05),(s*.092,.03,.03),(s*.085,.02,.055)],.006,'cinghia',6,10);torn('casco',[(.030,0),(.032,.012),(.024,.020),(0,.022)],'nero',(s*.102,.118,.02),verso((s,0,0)),16)
    box('casco',(.0,.262,.02),(.018,.012,.045),'nero',.006);torn('casco',[(.011,0),(.011,.02),(0,.026)],'luce',(0,.262,.066),None,12)
    # occhialoni alzati sulla fronte
    r=[[(math.sin(b)*(.108 if k else .100),.190+(-.028 if j in(0,3) else .028)*(1 if j<2 else -1)*(1),.030+math.cos(b)*(.140 if k else .128)) for b in np.linspace(-.95,.95,15)] for j,k in((0,0),(0,1),(1,1),(1,0))];q=maglia(np.array(r));ar_('casco',q,'nero',ang=30);ar_('casco',(q[0],[f[::-1] for f in q[1]],q[2]),'nero',ang=30)
    r=[[(math.sin(b)*.1085,y,.030+math.cos(b)*.1412) for b in np.linspace(-.82,.82,15)] for y in(.170,.211)];q=maglia(np.array(r));ar_('casco',q,'lente');ar_('casco',(q[0],[f[::-1] for f in q[1]],q[2]),'lente')
    # casco da pilota: guscio, visiera, cuffie, microfono
    p=calotta('cascop','bianco',1.09);p.riga(p.x,.020,'arancio',sel=p.gr==1);p.esce('cascop',p.gr==1);p.esce('cascop',p.gr==1,dentro=True,mat='nero')
    r=[[(math.sin(b)*(.121),y,.026+math.cos(b)*(.146-.35*(y-.18)**2*8)) for b in np.linspace(-1.25,1.25,19)] for y in np.linspace(.135,.225,6)];q=maglia(np.array(r));ar_('cascop',q,'schermo');ar_('cascop',(q[0],[f[::-1] for f in q[1]],q[2]),'schermo')
    for s in(1,-1):torn('cascop',[(.050,0),(.052,.018),(.040,.032),(0,.034)],'nero',(s*.088,.100,.005),verso((s,0,0)),20);tubi('cascop',[(s*.10,.05,.03),(s*.07,-.02,.075),(0,-.045,.10)],.006,'cinghia',6,10)
    tubi('cascop',[(-.118,.085,.03),(-.105,.045,.095),(-.05,.022,.132),(-.012,.022,.138)],.004,'nero',6,14);box('cascop',(-.004,.024,.137),(.012,.008,.008),'nero',.005)
    # pinne: origine alla caviglia, punta in avanti (z)
    for n,s in(('pinS',1),('pinD',-1)):
        r=[]
        for z,w,h,y in((.02,.050,.040,-.035),(.10,.052,.036,-.045),(.17,.056,.026,-.052),(.24,.072,.012,-.060),(.34,.088,.008,-.070),(.46,.100,.006,-.085),(.55,.104,.004,-.100),(.575,.085,.003,-.104)):r.append([(w*math.cos(a)*(1 if abs(math.cos(a))<.9 else 1),y+h*math.sin(a),z) for a in np.linspace(0,2*PI,20,False)])
        ar_(n,loft(np.array(r),None,(0,1)),'nero',ang=50)
        for x in(-.095,.095):tubi(n,[(x*.55,-.045,.16),(x*.78,-.060,.26),(x*.98,-.078,.42),(x*1.06,-.096,.55)],[.010,.012,.009,.005],'giallo',8,16)
        tubi(n,[(.052,-.020,.04),(.045,.0,-.045),(0,.005,-.075),(-.045,.0,-.045),(-.052,-.020,.04)],.007,'gomma',8,18)
    # imbracatura del soccorritore: cosciali, cintura, bretelle, anello sul petto. Coordinate del corpo in piedi (bacino .93, torace 1.18)
    for s in(1,-1):
        pass
    # braca di salvataggio: anello imbottito che passa sotto le braccia; origine dove le due cinghie si uniscono al gancio, il torace sta 42 cm sotto
    C=curva([(0,0,0),(-.05,-.10,.07),(-.15,-.25,.12),(-.235,-.40,.05),(-.22,-.46,-.08),(-.10,-.475,-.165),(0,-.475,-.18),(.10,-.475,-.165),(.22,-.46,-.08),(.235,-.40,.05),(.15,-.25,.12),(.05,-.10,.07),(0,0,0)],60)
    k=np.clip(1-np.abs(np.linspace(-1,1,60))**6*1.0,0,1);w=np.interp(np.linspace(0,1,60),[0,.16,.30,.70,.84,1],[.020,.022,.050,.050,.022,.020]);sp=np.interp(np.linspace(0,1,60),[0,.18,.30,.70,.82,1],[.004,.005,.020,.020,.005,.004])
    for s_ in(1,-1):
        c0=np.array((0,-.36,0));N=C-np.c_[np.zeros(60),C[:,1],np.zeros(60)];N[:6]=(0,0,1);N[-6:]=(0,0,1);ar_('braca',nastro(C,nor(N)*s_,w*2,sp),'arancio',ang=60)
    anello('braca',.030,.006,'acciaio',(0,.02,0),((1,0,0),(0,1,0),(0,0,1)),20,8);box('braca',(.0,-.02,.0),(.03,.02,.012),'nero',.008)
    # lucetta stroboscopica da giubbotto e boa luminosa da lanciare
    torn('luc',[(.0,-.03),(.012,-.03),(.013,.0),(.016,.004),(.016,.020),(.010,.030),(0,.032)],'lente',(0,0,0),SU_,12)
    torn('boa',[(0,-.55),(.055,-.55),(.06,-.50),(.06,-.05),(.13,-.02),(.15,.03),(.13,.09),(.06,.12),(.055,.36),(.075,.38),(.075,.47),(.05,.52),(0,.53)],'arancio',(0,0,0),SU_,22);torn('boa',[(.076,.385),(.079,.39),(.079,.46),(.076,.465)],'lente',(0,0,0),SU_,22,40,(0,0));torn('boa',[(.151,.02),(.153,.025),(.153,.045),(.150,.05)],'bianco',(0,0,0),SU_,22,40,(0,0))
    # salvagente anulare con cima, da lanciare a mano
    anello('anu',.27,.055,'arancio',(0,0,0),SU_,36,12)
    for a in(.785,2.356,3.927,5.498):anello('anu',.27,.0575,'bianco',(0,0,0),SU_,5,12,1,1,a-.14,a+.14)
    P=[(math.cos(a)*(.335+.02*math.cos(4*a)),-.01*math.cos(8*a),math.sin(a)*(.335+.02*math.cos(4*a))) for a in np.linspace(0,2*PI,41)];tubi('anu',P,.008,'cima',6)
    # attrezzo che stringe attorno al petto (bretella rifrangente dell'equipaggio)
    Q={k:(1.,.3) for k in('casco','cascop','pinS','pinD','braca','luc','boa','anu')};scrivi('attrezzi.json',Q,{},dist=.12)
elif COSA=='aereo':
    A='aer';ST=np.array([(3.02,.10,-.10,.50),(2.98,.30,-.32,.52),(2.80,.46,-.46,.62),(2.40,.54,-.56,.72),(1.80,.56,-.62,.80),(1.45,.57,-.64,.86),(1.05,.575,-.66,1.28),(.70,.575,-.66,1.44),(.0,.57,-.66,1.46),(-.80,.55,-.62,1.44),(-1.40,.49,-.52,1.34),(-2.2,.38,-.34,1.02),(-3.2,.26,-.12,.80),(-4.3,.15,.08,.68),(-5.05,.06,.18,.60),(-5.12,.01,.30,.44)])[::-1]
    S_=lambda z,k:interp(z,ST[:,0],ST[:,k])
    def an(z,n=50):
        w,b,t=[float(S_(z,k)) for k in(1,2,3)];c=(b+t)/2;a=np.linspace(0,2*PI,2*n+1);e=2.7;return np.c_[w*np.sign(np.sin(a))*np.abs(np.sin(a))**(2/e),c+(t-c)*np.sign(np.cos(a))*np.abs(np.cos(a))**(2/e)]
    Z=np.r_[np.linspace(3.02,2.7,14,False),np.linspace(2.7,-5.12,110 if not VEL else 60)];p=Pelle(np.stack([np.c_[an(z),np.full(101,z)] for z in Z]),sp=.03,mat='crema',chiusa=True)
    L=lambda:p.y-(.18+.05*p.z*0+.30*sst(-1.,-4.8,p.z));p.dipingi(L(),'blu');p.riga(L()-.075,.022,'rosso')
    for zc in(2.35,1.50,-1.45,-2.6,-3.8):p.riga(p.z-zc,.003)
    nx=lambda:p.N[p.T].mean(1);p.riga(dpoli(p.z,p.y,[(1.02,-.42),(1.02,1.22),(.02,1.32),(.02,-.42)],.08),.004,sel=np.abs(nx()[:,0])>.3)
    def f(fun,sel,n):d=p.taglia(fun,sel&(p.gr==0),n);p.gr[d]=1
    f(smax(.05,.74-p.z,p.z-1.42+.10*np.abs(p.x),np.abs(p.x)-.49),nx()[:,1]>.12,'par')
    for s in(1,-1):
        f(dpoli(p.z,p.y,[(1.16,.72),(.80,1.20),(.12,1.24),(.12,.70)],.07),nx()[:,0]*s>.3,f'a{s}');f(dpoli(p.z,p.y,[(-.02,.70),(-.02,1.24),(-.80,1.20),(-.72,.70)],.07),nx()[:,0]*s>.3,f'b{s}');f(dpoli(p.z,p.y,[(-.92,.72),(-.92,1.14),(-1.35,1.06),(-1.62,.78)],.06),nx()[:,0]*s>.3,f'c{s}')
    p.esce(A,p.gr==0);p.esce('vtr',p.gr==1,mat='vetro');zm=p.z[p.T].mean(1);p.esce(A,(p.gr==0)&(zm<1.5)&(zm>-1.8),dentro=True,mat='grigio')
    for b in p.loops:p.spalletta(A,b,'grigio');p.cornice(A+'#g',b,.03,.006,'gomma',passo=.06)
    # presa d'aria del motore, scarico
    for s in(1,-1):box(A,(s*.24,.28,2.985),(.13,.075,.03),'nero',.03,3)
    tubi(A,[(-.2,-.42,2.2),(-.2,-.62,2.1),(-.2,-.70,1.95)],.035,'grigio',10,8)
    def ala(cor,sp,n=11):t=np.linspace(0,1,n)**1.6;y=sp*5*(.2969*np.sqrt(t)-.126*t-.3516*t**2+.2843*t**3-.1036*t**4);s=np.r_[np.c_[t,y],np.c_[t[-2:0:-1],-y[-2:0:-1]*.55]];return np.c_[(.25-s[:,0])*cor,s[:,1]*cor]
    sup=lambda S,m,cap=(1,1):ar_(A,loft(np.array(S),None,cap),m,ang=42)
    for s in(1,-1):  # ali alte con diedro, estremita' rosse, alettoni segnati, montanti
        fa=lambda x,c,sp=.13:np.c_[np.full(20,s*x),1.47+.030*x+ala(c,sp)[:,1],.45+ala(c,sp)[:,0]]
        sup([fa(0,1.62),fa(2.6,1.62)],'crema',(0,0));sup([fa(2.6,1.62),fa(4.9,1.18)],'crema',(0,0));sup([fa(4.9,1.18),fa(5.25,1.10,.12),fa(5.42,.90,.10),fa(5.50,.55,.06)],'rosso',(0,1))
        tubi(A,[(s*.52,-.36,.62),(s*2.55,1.50,.50)],.034,'crema',10,sez=np.c_[np.cos(np.arange(10)/10*2*PI)*.45,np.sin(np.arange(10)/10*2*PI)*1.6]);
        for a,b in((.62,2.5),(2.7,4.8)):tubi(A,[(s*a,1.47+.03*a+.012,-.50 if a<1 else -.48),(s*b,1.47+.03*b+.012,-.50 if a<1 else -.30)],.007,'giunto',5)
        sup([np.c_[np.full(20,s*x),.52+ala(c,.10)[:,1],-4.55+ala(c,.10)[:,0]] for x,c in((.05,1.05),(1.45,.78),(1.62,.60))],'crema');torn(A,[(.03,-.03),(.035,0),(.025,.05),(0,.06)],'rosso' if s>0 else 'verde',(s*5.50,1.64,.50),verso((s,0,.3)),12)
        torn(A,[(.05,-.05),(.15,-.055),(.185,-.03),(.19,0),(.185,.03),(.15,.055),(.05,.05)],'gomma',(s*1.08,-1.02,.10),VX,22);tubi(A,[(s*.40,-.60,.12),(s*1.02,-1.0,.10)],.025,'crema',8)
    sup([np.c_[ala(c,.10)[:,1],np.full(20,y),z+ala(c,.10)[:,0]] for y,z,c in((.55,-4.35,1.45),(1.0,-4.62,1.05),(1.85,-4.98,.72),(1.95,-5.05,.5))],'blu');sup([np.c_[ala(c,.10)[:,1],np.full(20,y),z+ala(c,.10)[:,0]] for y,z,c in((.62,-3.55,.6),(.80,-4.2,.5))],'crema')
    torn(A,[(.04,-.04),(.11,-.045),(.14,0),(.11,.045),(.04,.04)],'gomma',(0,-.98,2.2),VX,18);tubi(A,[(0,-.5,2.15),(0,-.98,2.2)],.03,'allu',8);torn(A,[(.035,0),(.03,.05),(0,.06)],'rosso',(0,1.95,-5.1),SU_,12)
    # marca sulla fiancata: spazio per la scritta
    for s in(1,-1):
        d=p.taglia(drett(p.z,p.y,-2.55,.60,.80,.125,.01),(nx()[:,0]*s>.2)&(p.gr==0));T_=p.T[d];us,inv=np.unique(T_,return_inverse=True);P=p.P[us]+p.N[us]*.003;PZ.append(dict(n='dec',P=P,T=inv.reshape(-1,3),u=np.c_[.5+(P[:,2]+2.55)*(-s)/1.6,.875+(P[:,1]-.60)/.25*.25],N=p.N[us],W=None,m=np.full(len(us),MI['dec']),t=np.ones(len(us))))
    # interni: cruscotto e quattro sedili
    box(A,(0,.62,1.10),(.50,.17,.05),'nero',.03);box(A,(0,-.48,-.1),(.50,.02,1.4),'grigio',.01)
    for x in(-.26,.26):
        for z in(.35,-.62):box(A,(x,-.10,z),(.21,.06,.22),'cuscino',.04,3);box(A,(x,.32,z-.24),(.20,.36,.05),'cuscino',.04,3,rx(-.15));box(A,(x,.78,z-.31),(.10,.08,.04),'cuscino',.03,3)
    # elica a due pale, piegata dall'ammaraggio, e ogiva
    torn('eli',[(.13,0),(.12,.10),(.07,.21),(0,.26)],'rosso',(0,0,0),None,22)
    for s in(1,-1):
        L_=[]
        for r_,c,tw,b in((.08,.10,1.0,0),(.30,.17,.75,0),(.62,.16,.50,-.03 if s>0 else -.02),(.85,.12,.42,-.10 if s>0 else -.05),(1.0,.05,.5,-.22 if s>0 else -.08)):q=ala(c,.10,7);L_.append([(s*r_,u*math.sin(tw)*s+v*math.cos(tw),.05+b+u*math.cos(tw)*0+v*math.sin(tw)+u*.35*0) for u,v in q])
        ar_('eli',loft(np.array(L_),None,(1,1)),'nero',ang=50)
    scrivi('aereo.json',{'aer':(.62,.12),'vtr':(.7,.2),'eli':(1.,.3),'dec':(.6,.2)},dict(eli=[0,.12,3.04]),dist=.4)
