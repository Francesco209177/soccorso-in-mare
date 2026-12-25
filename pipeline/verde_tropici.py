"""Alberi dei tropici visti da otto lati, tutti fatti qui (nessun modello di fuori): palme da cocco, banani, albero del pane, ceiba, due masse di giungla, mangrovia, albero di fuoco, uva di mare.
Usa la resa di verde.py (colore, forma, ombra propria con Cycles). uso: python verde_tropici.py <modelli> <viste> tipo...   poi: python3 verde_tropici.py atlante <viste> <uscita>"""
import sys,os
D_=os.path.dirname(os.path.abspath(__file__));SPECIE=['cocco','cocco2','banano','pane','ceiba','giungla','mangrovia','giungla2','fiamma','uva']
if sys.argv[1]=='atlante':
    s=open(D_+'/verde_atlante.py').read();s=s[:s.index("T=['ombrello'")]+f"T={SPECIE};Q=256;M=5\n"+s[s.index('C=np.zeros'):];s=s.replace("/alb_c.webp","/alb_tropici_c.webp").replace("/alb_n.webp","/alb_tropici_n.webp").replace("f'{OUT}/alberi.json'",f"'{D_}/alberi_tropici.json'").replace('quality=80','quality=78').replace('quality=82','quality=74').replace("_ac.png","_tac.png").replace("_an.png","_tan.png")
    sys.argv=sys.argv[:1]+sys.argv[2:];exec(compile(s,'atlante','exec'));sys.exit()
_v=sys.argv;TIPI_=_v[3:];sys.argv=_v[:3];exec(compile(open(D_+'/verde.py').read(),'verde','exec'),globals())
class Pianta:
    def __init__(s,sd):s.V=[];s.F=[];s.M=[];s.m=[];s.r=np.random.default_rng(sd)
    def mat(s,n,c):
        s.m.append((n,c));return len(s.m)-1
    def add(s,v,f,m):b=len(s.V);s.V.extend(v);s.F.extend([[b+i for i in q] for q in f]);s.M.extend([m]*len(f))
    def tubo(s,P,r0,r1,m,n=8,anelli=0.):
        P=np.array(P,float);k=len(P);D=np.gradient(P,axis=0);D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-9;b=len(s.V)
        for i in range(k):
            d=D[i];a=np.cross(d,[.31,.92,.13]);a/=np.linalg.norm(a);e=np.cross(d,a);r=r0+(r1-r0)*i/(k-1)+anelli*(i%2)
            for j in range(n):q=j/n*2*math.pi;s.V.append((P[i]+(a*math.cos(q)+e*math.sin(q))*r).tolist())
        for i in range(k-1):
            for j in range(n):s.F.append([b+i*n+j,b+i*n+(j+1)%n,b+(i+1)*n+(j+1)%n,b+(i+1)*n+j]);s.M.append(m)
    def foglia(s,p,d,up,L,w,m,giu=.25):  # quattro punte piegate lungo la nervatura
        d=np.array(d,float);d/=np.linalg.norm(d)+1e-9;sd=np.cross(d,up);sd/=np.linalg.norm(sd)+1e-9;n=np.cross(sd,d);a=np.array(p,float);e=a+d*L-np.array([0,0,giu*L]);c=a+d*L*.48;s.add([a.tolist(),(c-sd*w-n*w*.25).tolist(),e.tolist(),(c+sd*w-n*w*.25).tolist(),(c+n*w*.10).tolist()],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],m)
    def chioma(s,c,R,n,L,w,ms,dens=.55,su=.25):  # foglie sulla scorza di un ellissoide, rivolte in fuori
        c=np.array(c,float);R=np.array(R,float)
        for _ in range(n):
            v=s.r.normal(size=3);v/=np.linalg.norm(v);v[2]=abs(v[2])*1. if s.r.random()<.72 else v[2];p=c+v*R*(dens+(1-dens)*s.r.random()**.5);d=v+s.r.normal(size=3)*.55+[0,0,su];q=.75+.5*s.r.random();s.foglia(p,d,s.r.normal(size=3)*.35+[0,0,1.],L*q,w*q,ms[int(s.r.integers(len(ms)))])
    def ogg(s,nome):
        me=bpy.data.meshes.new(nome);me.from_pydata([list(map(float,v)) for v in s.V],[],s.F)
        for n,c in s.m:me.materials.append(col(n,c))
        me.polygons.foreach_set('material_index',np.array(s.M,'i4'));me.update();o=bpy.data.objects.new(nome,me);bpy.context.scene.collection.objects.link(o);return o
def palma_(sd,H,pend,nf,LF,giu=1.3,cocchi=9,secche=6):
    T=Pianta(sd);r=T.r;tr=T.mat('tronco',(.20,.165,.125));ra=T.mat('rachide',(.24,.27,.08));f=[T.mat('foglia%d'%i,c) for i,c in enumerate(((.075,.145,.026),(.095,.175,.032),(.060,.120,.024)))];se=T.mat('secca',(.26,.185,.085));no=T.mat('noce',(.16,.19,.05))
    t=np.linspace(0,1,40);P=np.stack([pend*(t**1.7),.10*pend*np.sin(t*3),t*H],1);T.tubo(P[:3],.34,.20,tr,10);T.tubo(P[2:],.19,.125,tr,10,.012);top=P[-1]
    for k in range(nf):
        az=k*2.399963+r.uniform(-.15,.15);e=k/nf;el=1.30-1.95*e**.9+r.uniform(-.08,.08);L=LF*r.uniform(.88,1.08)*(.78+.22*min(1,k/6));d=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);p=top+d*.12;side=np.array([-math.sin(az),math.cos(az),0]);ns=38;sec=k>=nf-secche
        for q in range(ns):
            u=q/ns;dd=d.copy();dd[2]-=giu*u*u+.22*u+(.8 if sec else 0);dd/=np.linalg.norm(dd);z=p+dd*L/ns;up=np.cross(dd,side);up/=np.linalg.norm(up);w=.022*(1-u)+.006;T.add([p-side*w,p+side*w,z+side*w,z-side*w],[[0,1,2,3]],ra)
            if q>3:
                ll=LF*.24*math.sin(math.pi*min(1,(u*.90+.12)))**.6*(1-.2*u)
                for sg in(-1,1):lf=side*sg*.80+dd*.60-np.array([0,0,.28+.45*r.random()+(.5 if sec else 0)])+up*.14;lf/=np.linalg.norm(lf);wv=np.cross(lf,up);wv/=np.linalg.norm(wv)+1e-9;z2=p+lf*ll*r.uniform(.85,1.1);m=p+lf*ll*.45;T.add([p-wv*.010,m-wv*.028,z2,m+wv*.028],[[0,1,2,3]],se if sec else f[int(r.integers(3))])
            p=z
    for k in range(cocchi):
        a=k*2.4;c=top+np.array([math.cos(a)*.30,math.sin(a)*.30,-.28-.10*(k%3)]);V=[(c+np.array([math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),1.15*math.cos(th)])*.15).tolist() for th in np.linspace(.01,math.pi-.01,6) for ph in np.linspace(0,2*math.pi,8,endpoint=False)];T.add(V,[[i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j] for i in range(5) for j in range(8)],no)
    return T
def banano_():
    T=Pianta(5);r=T.r;tr=T.mat('tronco',(.20,.22,.09));f=[T.mat('foglia%d'%i,c) for i,c in enumerate(((.085,.19,.035),(.11,.23,.045),(.07,.155,.03)))];ne=T.mat('rachide',(.30,.36,.14));se=T.mat('secca',(.24,.17,.08))
    for x,y,h in((0,0,2.7),(.7,.35,2.2),(-.62,.45,2.4),(.15,-.72,1.7),(-.5,-.55,1.1)):
        T.tubo([[x+.12*t*t,y,t*h] for t in np.linspace(0,1,8)],.13,.075,tr,9);top=np.array([x+.12,y,h]);nf=int(r.integers(8,11))
        for k in range(nf):
            az=k*2.4+x*3;el=1.32-1.35*(k/nf)+r.uniform(-.1,.1);L=r.uniform(1.7,2.3)*(h/2.6)**.35;d=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);side=np.array([-math.sin(az),math.cos(az),0]);p=top.copy();ns=22;ms=se if k==nf-1 and h>2 else f[int(r.integers(3))];off=0.
            for q in range(ns):
                u=q/ns;dd=d.copy();dd[2]-=1.5*u*u+(.9 if ms==se else 0);dd/=np.linalg.norm(dd);z=p+dd*L/ns;up=np.cross(dd,side);up/=np.linalg.norm(up)
                if u>.13:
                    w=lambda v:.34*math.sin(math.pi*min(1,.05+.95*(v-.13)/.87))**.45 if v<1 else .02
                    for sg in(-1,1):
                        if r.random()<.22:off=r.uniform(.0,.16)
                        T.add([p,z,z+side*sg*w(u+1/ns)-up*(.10+off)*w(u)+dd*.02,p+side*sg*w(u)-up*(.10+off)*w(u)],[[0,1,2,3]],ms)
                T.add([p-side*.018,p+side*.018,z+side*.016,z-side*.016],[[0,1,2,3]],ne);p=z
    return T
def rami(T,m,base,H,P,r0,n=9):
    for c in P:c=np.array(c,float);b=np.array([base[0],base[1],H*.42+.3*H*T.r.random()*.5]);q=[(1-t)**2*b+2*t*(1-t)*(b*.4+c*.6+[0,0,.15*H])+t*t*c for t in np.linspace(0,1,9)];T.tubo(q,r0*.5,r0*.12,m,6)
def alberone(sd,H,Hc,RX,RZ,ncl,rcl,L,w,tinte,r0=.3,fogl=260,piatto=.62,radici=0,liane=0,fuori=1.):
    T=Pianta(sd);r=T.r;tr=T.mat('tronco',(.17,.145,.115));ms=[T.mat('foglia%d'%i,c) for i,c in enumerate(tinte)];T.tubo([[.22*math.sin(t*3),.18*math.sin(t*4+1),t*Hc] for t in np.linspace(0,1,10)],r0,r0*.6,tr,10);C=[]
    for k in range(ncl):
        a=k*2.399963;q=math.sqrt((k+.4)/ncl);z=Hc+RZ*(1-q**2.2)*r.uniform(.75,1.1)-RZ*.12;C.append([RX*q*math.cos(a)*r.uniform(.85,1.1),RX*q*math.sin(a)*r.uniform(.85,1.1),z])
    rami(T,tr,(0,0),Hc,C[::2],r0)
    for c in C:q=rcl*r.uniform(.8,1.25);T.chioma(c,[q,q,q*piatto],int(fogl*q/rcl),L,w,ms)
    for k in range(radici):a=k*2.4+r.uniform(-.3,.3);R=r.uniform(.8,1.9);h=r.uniform(.7,1.7);T.tubo([[R*math.cos(a)*q,R*math.sin(a)*q,h*(1-q**1.8)-.05] for q in np.linspace(0,1,8)],.045,.028,tr,5)
    for k in range(liane):c=C[int(r.integers(len(C)))];x,y=c[0]*r.uniform(.6,1.),c[1]*r.uniform(.6,1.);T.tubo([[x,y,c[2]],[x+.2,y,c[2]*.6],[x+.1,y+.1,c[2]*.18]],.03,.02,tr,4);[T.foglia([x+.12,y,c[2]*u],r.normal(size=3),[0,0,1],L*.8,w*.8,ms[0]) for u in np.linspace(.2,.9,16)]
    return T
def massa(sd,H,piani,L,w,tinte,r0=.28,fogl=230,liane=6,palme=0,fiori=None,nf=0,tronco=True):
    """massa di fronde fino a terra: piani = (quota, raggio, quanti ciuffi, raggio del ciuffo, schiacciamento)"""
    T=Pianta(sd);r=T.r;tr=T.mat('tronco',(.15,.125,.10));ms=[T.mat('foglia%d'%i,c) for i,c in enumerate(tinte)];C=[]
    if tronco:T.tubo([[.3*math.sin(t*2.6),.25*math.sin(t*3.4+1),t*H*.72] for t in np.linspace(0,1,10)],r0,r0*.4,tr,9)
    Z_,R_,N_,K_,S_=(np.array([p[i] for p in piani],float) for i in range(5));g=np.gradient(Z_)
    for k in range(int(N_.sum())):  # quote sparse fra un piano e l'altro: niente ripiani
        j=int(r.choice(len(piani),p=N_/N_.sum()));z=Z_[j]+r.uniform(-.62,.62)*g[j];f=lambda A:float(np.interp(z,Z_,A));a=k*2.399963+r.uniform(-.5,.5);q=math.sqrt(r.uniform(.12,1.))*f(R_)*r.uniform(.74,1.16);C.append(([q*math.cos(a),q*math.sin(a),max(.5,z-.16*q)],f(K_)*r.uniform(.66,1.36),f(S_)*r.uniform(.85,1.3)))
    for i,(c,q,sc) in enumerate(C):
        m=ms if r.random()<.75 else [ms[int(r.integers(len(ms)))]];T.chioma(c,[q*r.uniform(.85,1.2),q*r.uniform(.85,1.2),q*sc],int(fogl*q),L*r.uniform(.8,1.2),w,m,.40)
        if tronco and i%3==0:b=[c[0]*.12,c[1]*.12,c[2]*.55];T.tubo([[lerp_(b[k],c[k],t)+(.18*math.sin(t*3.1)*(k==2)) for k in range(3)] for t in np.linspace(0,1,6)],r0*.32,.035,tr,5)
    if fiori:
        mf=[T.mat('fiore%d'%i,c) for i,c in enumerate(fiori)]
        for c,q,sc in C:
            for _ in range(nf):v=r.normal(size=3);v/=np.linalg.norm(v);v[2]=abs(v[2])*1.1-.1;p=np.array(c)+v*[q,q,q*sc]*r.uniform(.95,1.12);T.foglia(p,v+r.normal(size=3)*.5,[0,0,1],.30,.13,mf[int(r.integers(len(mf)))],0)
    for k in range(liane):c=C[int(r.integers(len(C)))][0];x,y=c[0]*r.uniform(.7,1.05),c[1]*r.uniform(.7,1.05);T.tubo([[x,y,c[2]],[x+.2,y,c[2]*.6],[x+.1,y+.1,max(.2,c[2]-r.uniform(2.,4.5))]],.028,.018,tr,4);[T.foglia([x+.12,y,lerp_(max(.2,c[2]-3.6),c[2],u)],r.normal(size=3),[0,0,1],L*.7,w*.8,ms[0]) for u in np.linspace(.05,.95,14)]
    for k in range(palme):  # qualche palma che buca le chiome
        a=r.uniform(0,6.28);q=r.uniform(1.,3.);b=np.array([q*math.cos(a),q*math.sin(a),H*r.uniform(.70,.92)]);T.tubo([[b[0]*.7,b[1]*.7,0],[b[0]*.9,b[1]*.9,b[2]*.6],b.tolist()],.12,.09,tr,6);f=ms[-1]
        for j in range(16):
            az=j*2.4;el=1.1-1.5*j/16;d=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);p=b.copy();side=np.array([-math.sin(az),math.cos(az),0])
            for s in range(14):
                u=s/14;dd=d.copy();dd[2]-=1.4*u*u+.2*u;dd/=np.linalg.norm(dd);z=p+dd*2.7/14
                for sg in(-1,1):e=p+(side*sg*.85+dd*.5-np.array([0,0,.45]))*.62*math.sin(math.pi*min(1,u*.9+.12))**.6;T.add([(p-dd*.05).tolist(),(p+dd*.10).tolist(),e.tolist()],[[0,1,2]],f)
                p=z
    return T
lerp_=lambda a,b,t:a+(b-a)*t
def cespo_(sd,R,Hh,n,L,w,tinte,fiori=None,nf=0,lf=.12):
    T=Pianta(sd);r=T.r;tr=T.mat('tronco',(.16,.13,.10));ms=[T.mat('foglia%d'%i,c) for i,c in enumerate(tinte)];[T.tubo([[0,0,0],[.3*R*math.cos(a),.3*R*math.sin(a),Hh*.4],[.6*R*math.cos(a),.6*R*math.sin(a),Hh*.75]],.05,.02,tr,5) for a in(.3,1.5,2.8,4.1,5.4)]
    G_=[(np.array([R*.55*math.cos(k*2.4)*(k>0),R*.55*math.sin(k*2.4)*(k>0),Hh*r.uniform(.42,.66)]),R*r.uniform(.42,.6)) for k in range(8)]
    for c,q in G_:T.chioma(c,[q,q,Hh*.42],n//8,L,w,ms,.45)
    if fiori:
        mf=[T.mat('fiore%d'%i,c) for i,c in enumerate(fiori)]
        for c,q in G_:
            for _ in range(nf//8):v=r.normal(size=3);v/=np.linalg.norm(v);v[2]=abs(v[2]) if r.random()<.8 else v[2];p=c+v*[q,q,Hh*.42]*r.uniform(.92,1.08);m=mf[int(r.integers(len(mf)))];[T.foglia(p,np.array([math.cos(a),math.sin(a),.3])+v*.8,[0,0,1],lf,lf*.42,m,0) for a in(0,2.09,4.18)]
    return T
FA={'cocco':lambda:palma_(4,9.4,1.5,30,3.1,1.35,9,5),'cocco2':lambda:palma_(9,4.6,.5,28,3.2,1.15,7,4),'banano':banano_,
 'pane':lambda:massa(11,8.8,((2.6,2.2,9,1.05,.75),(4.6,3.1,16,1.2,.72),(6.4,2.5,12,1.15,.75),(7.7,1.2,5,.95,.8)),.50,.19,((.055,.130,.026),(.080,.175,.036),(.045,.105,.022),(.100,.190,.040)),.26,150,0),
 'ceiba':lambda:massa(12,17.5,((10.2,5.6,12,1.6,.46),(12.6,6.4,17,1.8,.44),(14.8,4.6,12,1.7,.46),(16.2,2.0,5,1.4,.5)),.42,.14,((.050,.100,.024),(.075,.135,.030),(.040,.080,.020),(.095,.150,.034)),.62,240,11),
 'giungla':lambda:massa(13,12.5,((1.4,3.6,13,1.25,.8),(3.8,4.0,17,1.45,.72),(6.4,3.8,16,1.5,.70),(9.0,2.9,11,1.45,.72),(11.0,1.4,5,1.15,.8)),.40,.14,((.042,.098,.020),(.066,.140,.028),(.092,.170,.034),(.034,.078,.018),(.110,.165,.040)),.30,185,9,1),
 'giungla2':lambda:massa(23,10.,((1.2,3.4,12,1.2,.8),(3.2,4.2,18,1.35,.62),(5.6,3.2,13,1.4,.66),(7.8,3.4,8,1.2,.6),(9.0,1.6,4,1.0,.7)),.36,.13,((.060,.120,.022),(.080,.150,.030),(.105,.180,.036),(.048,.100,.020),(.130,.175,.045)),.26,200,5,2),
 'fiamma':lambda:massa(24,7.6,((3.6,3.4,11,1.1,.42),(4.9,4.2,17,1.2,.42),(6.1,3.0,11,1.15,.44),(6.9,1.3,4,.9,.5)),.26,.075,((.075,.145,.030),(.095,.175,.036),(.060,.120,.026)),.26,190,0,0,((.80,.075,.018),(.86,.14,.022),(.70,.040,.015)),150),
 'mangrovia':lambda:alberone(14,4.4,2.5,2.5,1.4,24,.85,.21,.075,((.075,.135,.034),(.095,.165,.040),(.062,.110,.030)),.12,230,.7,46),
 'uva':lambda:cespo_(17,1.6,1.7,2300,.24,.12,((.095,.175,.050),(.120,.200,.055),(.075,.140,.042),(.20,.115,.045)))}
for tag in TIPI_:
    s=nuovo();T=FA[tag]();o=T.ogg(tag);P=pos(o);rq=np.quantile(np.hypot(P[:,0],P[:,1]),.9995);W=2*rq*1.04;H=float(P[:,2].max()*1.015);ch=P[P[:,2]>np.quantile(P[:,2],.12)];l2,h2=centro(ch,.03);C=((l2+h2)/2).tolist();C[2]=C[2]*.8+l2[2]*.2;R=((h2-l2)/2*1.1+.05).tolist();prepara(o,C,R,(.5,1.,1.));rendi(tag,o,float(W),H,px=300)
