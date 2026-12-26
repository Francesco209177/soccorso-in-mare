"""Attrezzi per gli interni dei mezzi (elicottero, motovedetta): si usa con exec() dopo mezzi_kit.py.
Piano: un piano di lavoro con X a destra, Y in alto e Z verso chi guarda; tutto (tasti, leve, strumenti, piastre) si posa li' sopra in metri.
Etichette: ogni riquadro ha un nome («t|TESTO|colore|fondo», «radio|VHF 1|156.800», ...); qui si prenota il posto sul foglio, il gioco ci disegna dentro (src/quadri.js).
Materiali richiesti in MAT: qua (etichetta di carta o plastica), qual (retroilluminata), quas (display acceso)."""
FOGLIO=2048;FOG={};QUA=[]          # nome -> [larghezza, altezza] in punti; elenco (indice in PZ, nome)
class Piano:
    def __init__(s,o,X=(1,0,0),Y=(0,1,0)):s.o=np.asarray(o,float);s.X=nor(X);s.Y=nor(np.asarray(Y,float)-s.X*(np.asarray(Y,float)@s.X));s.Z=np.cross(s.X,s.Y);s.A=(s.X,s.Y,s.Z)
    def p(s,x=0.,y=0.,z=0.):return s.o+s.X*x+s.Y*y+s.Z*z
    def sub(s,x=0.,y=0.,z=0.,rot=0.,pic=0.,imb=0.):
        """piano figlio: spostato, ruotato nel piano (rot), inclinato attorno a X (pic, il lato alto viene verso chi guarda) e attorno a Y (imb)"""
        X,Y,Z=s.A;c,q=math.cos(rot),math.sin(rot);X,Y=X*c+Y*q,Y*c-X*q
        c,q=math.cos(pic),math.sin(pic);Y,Z=Y*c+Z*q,Z*c-Y*q
        c,q=math.cos(imb),math.sin(imb);X=X*c-Z*q
        return Piano(s.p(x,y,z),X,Y)
def rett(hx,hy,r=.004,k=4):
    """contorno di un rettangolo con gli angoli tondi, antiorario"""
    r=min(r,hx*.999,hy*.999);a=np.linspace(0,PI/2,k+1);o=[]
    for i,(sx_,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):o.append(np.c_[sx_*(hx-r)+r*np.cos(a+i*PI/2),sy*(hy-r)+r*np.sin(a+i*PI/2)])
    return np.concatenate(o)
def cerchio(r,n=24,a0=0.):a=a0+np.arange(n)/n*2*PI;return np.c_[np.cos(a)*r,np.sin(a)*r]
def anelli_(n,pi,L,mat,x=0.,y=0.,ang=38,tappo=0):
    """pila di contorni [(contorno, z)]: pareti fra l'uno e l'altro; tappo 1 chiude l'ultimo"""
    S=np.stack([np.stack([pi.p(x+a,y+b,z) for a,b in C],0) for C,z in L]);k=S.shape[1];Q=np.concatenate([S,S[:,:1]],1);q=maglia(Q,sc=.3)
    # verso: le facce dell'ultimo gradino devono guardare fuori; si decide sul primo gradino rispetto al centro
    P=q[0];f=q[1][0];g=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);c=S[0].mean(0);w=P[f[0]]-c;zz=S[1].mean(0)-S[0].mean(0)
    fuori=w-(w@pi.Z)*pi.Z if abs(zz@pi.Z)>1e-9 else pi.Z
    F=q[1] if g@fuori>0 else [h[::-1] for h in q[1]]
    ar_(n,(q[0],F,q[2]),mat,ang=ang)
    if tappo:
        m=len(L[-1][0]);P=np.r_[S[-1],[S[-1].mean(0)]];F=[(i,(i+1)%m,m) for i in range(m)];g=np.cross(P[1]-P[0],P[m]-P[0]);F=F if g@pi.Z>0 else [h[::-1] for h in F];ar_(n,(P,F,np.c_[(P-pi.o)@pi.X,(P-pi.o)@pi.Y]),mat,ang=ang)
def prisma(n,pi,C,h,mat,x=0.,y=0.,z=0.,sm=.0015,ang=38):
    """sagoma alta h con lo spigolo smussato e il fondo aperto (sta posata)"""
    C=np.asarray(C,float);c=C.mean(0);k=np.maximum(np.abs(C-c).max(),1e-6);I=c+(C-c)*(1-sm/k)
    anelli_(n,pi,[(C,z),(C,z+h-sm*.7),(I,z+h)],mat,x,y,ang,1)
def foro(n,pi,C0,C1,prof,mat,x=0.,y=0.,ang=38):
    """cornice fra due contorni con lo stesso numero di punti: prof = [(t da fuori 0 a dentro 1, z)]"""
    C0,C1=np.asarray(C0,float),np.asarray(C1,float);S=np.stack([np.stack([pi.p(x+a,y+b,z) for a,b in C0*(1-t)+C1*t],0) for t,z in prof]);Q=np.concatenate([S,S[:,:1]],1);q=maglia(Q,sc=.3)
    i=int(np.argmax([z for _,z in prof]));i=min(i,len(prof)-2);f=q[1][i*len(C0)] ;P=q[0];g=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]);t0,t1=prof[i],prof[i+1];a=np.array([t1[0]-t0[0],t1[1]-t0[1]]);w=P[f[0]]-pi.p(x,y);w=w-(w@pi.Z)*pi.Z;w=nor(w);fu=pi.Z*a[0]+w*a[1]
    F=q[1] if g@fu>0 else [h[::-1] for h in q[1]];ar_(n,(q[0],F,q[2]),mat,ang=ang)
# ---------- etichette
def _pren(nome,hx,hy,ris):
    w,h=max(8,int(round(2*hx*ris))),max(8,int(round(2*hy*ris)))
    if nome not in FOG or FOG[nome][0]*FOG[nome][1]<w*h:FOG[nome]=[w,h]
def eti(n,pi,x,y,hx,hy,nome,mat='qua',z=.0005,ris=1300,C=None,rot=0.):
    """riquadro stampato. C: contorno (tondo, smussato); se manca e' un rettangolo"""
    _pren(nome,hx,hy,ris);C=np.array([(hx,hy),(-hx,hy),(-hx,-hy),(hx,-hy)]) if C is None else np.asarray(C,float);u=np.c_[.5+C[:,0]/(2*hx),.5+C[:,1]/(2*hy)];c,s=math.cos(rot),math.sin(rot);D=np.c_[C[:,0]*c-C[:,1]*s,C[:,0]*s+C[:,1]*c];P=np.array([pi.p(x+a,y+b,z) for a,b in D]);m=len(C)
    T_=[(0,i,i+1) for i in range(1,m-1)];QUA.append((len(PZ),nome));PZ.append(dict(n=n,P=P,T=np.array(T_),u=u,N=np.tile(pi.Z,(m,1)),W=None,m=np.full(m,MI[mat]),t=np.ones(m)))
def etiG(n,P,u,F,nome,mat='qua',hx=.1,hy=.1,ris=1300,N=None):
    """etichetta su una superficie qualunque: P punti, u 0..1, F triangoli o quadrilateri"""
    _pren(nome,hx,hy,ris);P=np.asarray(P,float);T_=tri(F);N=normali(P,T_) if N is None else N;QUA.append((len(PZ),nome));PZ.append(dict(n=n,P=P,T=T_,u=np.asarray(u,float),N=N,W=None,m=np.full(len(P),MI[mat]),t=np.ones(len(P))))
def etiTubo(n,o,A,r,h,a0,a1,nome,mat='qua',seg=10,ris=1300,alz=.0006):
    """fascia stampata attorno a un cilindro d'asse A[2], fra gli angoli a0 e a1"""
    a=np.linspace(a0,a1,seg+1);X,Y,Z=[np.asarray(v,float) for v in A];o=np.asarray(o,float);P=[];u=[];N=[]
    for j in(0,1):
        for i,q in enumerate(a):d=X*math.cos(q)+Y*math.sin(q);P.append(o+d*(r+alz)+Z*(h*(2*j-1)));N.append(d);u.append((i/seg,j))
    k=seg+1;F=[(i,i+1,k+i+1,k+i) for i in range(seg)];P=np.array(P);g=np.cross(P[1]-P[0],P[k]-P[0]);F=F if g@N[0]>0 else [f[::-1] for f in F]
    if a1<a0:u=[(1-x,y) for x,y in u]
    etiG(n,P,u,F,nome,mat,abs(a1-a0)*r/2,h,ris,np.array(N))
def fogli(F=None,Q=None,lato=2048):
    """impacchetta i riquadri a scaffali e scrive le uv vere. Torna nome -> [x,y,w,h]"""
    F=FOG if F is None else F;Q=QUA if Q is None else Q;k=1.
    while 1:
        L=sorted(F.items(),key=lambda q:-q[1][1]);R={};x=y=2;alt=0;ok=1
        for nm,(w,h) in L:
            w,h=max(6,int(w*k)),max(6,int(h*k))
            if x+w+3>lato:x=2;y+=alt+3;alt=0
            if y+h+3>lato or w+5>lato:ok=0;break
            R[nm]=[x,y,w,h];x+=w+3;alt=max(alt,h)
        if ok:break
        k*=.96
    pieno=sum(w*h for _,_,w,h in R.values())/lato**2;print('foglio etichette:',len(R),'riquadri, scala %.2f, pieno %.0f%%'%(k,pieno*100))
    for i,nm in Q:
        x,y,w,h=R[nm];u=PZ[i]['u'];PZ[i]['u']=np.c_[(x+.5+u[:,0]*(w-1))/lato,1-(y+.5+(1-u[:,1])*(h-1))/lato]
    return R
FOGE={};QUAE=[]                    # scritte dell'esterno (fondo trasparente), pezzo «dec»
def stampa(f,hx,hy,nome,nx=1,ny=1,ris=500,n='dec',mat='dec',rot=0.):
    """scritta che segue una superficie: f(x,y) -> (punto, normale), x verso destra e y in alto di chi guarda, in metri dal centro"""
    w,h=max(8,int(round(2*hx*ris))),max(8,int(round(2*hy*ris)))
    if nome not in FOGE or FOGE[nome][0]*FOGE[nome][1]<w*h:FOGE[nome]=[w,h]
    P,N,u=[],[],[];c,s=math.cos(rot),math.sin(rot)
    for j in range(ny+1):
        for i in range(nx+1):a,b=i/nx,j/ny;x,y=(a*2-1)*hx,(b*2-1)*hy;p,q=f(x*c-y*s,x*s+y*c);P.append(p);N.append(q);u.append((a,b))
    k=nx+1;F=[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(ny) for i in range(nx)];P=np.array(P,float);N=nor(np.array(N,float));T_=tri(F);g=np.cross(P[T_[:,1]]-P[T_[:,0]],P[T_[:,2]]-P[T_[:,0]])
    if (g*N[T_[:,0]]).sum()<0:T_=T_[:,::-1]
    QUAE.append((len(PZ),nome));PZ.append(dict(n=n,P=P,T=T_,u=np.array(u,float),N=N,W=None,m=np.full(len(P),MI[mat]),t=np.ones(len(P))))
piana_=lambda pi,x=0.,y=0.,z=.0015:(lambda a,b:(pi.p(x+a,y+b,z),pi.Z))      # la superficie piu' semplice: un piano
# ---------- minuteria da pannello
def vite(n,pi,x,y,r=.0038,z=.0008,nome='vite'):eti(n,pi,x,y,r,r,nome,'qua',z,6500,cerchio(r,8,PI/8))
def viti4(n,pi,x,y,hx,hy,r=.0036,z=.0008):
    for a in(-1,1):
        for b in(-1,1):vite(n,pi,x+a*hx,y+b*hy,r,z)
def tasto(n,pi,x,y,hx,hy,h=.005,mat='nero',nome=None,lum='qual',z=0.,sm=.0016,ris=2600):
    C=np.array([(hx,hy),(-hx,hy),(-hx,-hy),(hx,-hy)]);I=C*(1-sm/np.array([hx,hy]));anelli_(n,pi,[(C,z),(C,z+h*.72),(I,z+h)],mat,x,y,50,0 if nome else 1)
    if nome:eti(n,pi,x,y,hx-sm,hy-sm,nome,lum,z+h,ris)
def leva(n,pi,x,y,su=1,mat='allu',r=.0036,l=.017,z=0.,punta=None):
    """interruttore a levetta con il dado"""
    anelli_(n,pi,[(cerchio(r*1.75,6),z),(cerchio(r*1.75,6),z+.0028),(cerchio(r*1.1,6),z+.0030)],'acciaio',x,y,30,1);a=.42*su;d=pi.Y*math.sin(a)+pi.Z*math.cos(a);o=pi.p(x,y,z+.002);tubi(n,[o,o+d*l*.6,o+d*l],[r*.55,r*.66,r*.95],punta or mat,6)
def protetta(n,pi,x,y,mat='rosso',su=0,z=0.,h=.013,w=.0085):
    """interruttore sotto lo sportellino"""
    leva(n,pi,x,y,-1,z=z);q=pi.sub(x,y+w*1.45,z,pic=0 if not su else 1.75);prisma(n,q,rett(w,w*1.55,.002,2),h,mat,0,-w*1.45,0,.0025);
    for s in(-1,1):box(n,pi.p(x+s*(w+.0016),y,z+.003),(.0014,w*1.5,.0034),'nero',.0008,1,pi.A)
def manopola(n,pi,x,y,r=.010,h=.013,mat='nero',ang=0.,z=0.,seg=18,cima='tasto'):
    """manopola zigrinata con la tacca"""
    a=np.arange(seg*2)/(seg*2)*2*PI;k=np.where(np.arange(seg*2)%2,1.,.93);C=np.c_[np.cos(a)*r*k,np.sin(a)*r*k];anelli_(n,pi,[(C*1.16,z),(C*1.14,z+h*.16),(C,z+h*.24),(C*.94,z+h*.88),(C*.80,z+h)],mat,x,y,32,1);c,s=math.cos(ang+PI/2),math.sin(ang+PI/2);q=pi.sub(x,y,z,rot=ang);box(n,q.p(0,r*.45,h),(r*.075,r*.34,.0008),cima,.0004,1,q.A)
def doppia(n,pi,x,y,r=.012,ang=0.,z=0.):manopola(n,pi,x,y,r,.010,'nero',ang,z);manopola(n,pi,x,y,r*.58,.012,'grigio',ang+1.,z+.010,12)
def spia(n,pi,x,y,hx,hy,nome,acceso=1,z=0.,mat='quas'):anelli_(n,pi,[(rett(hx+.0022,hy+.0022,.0015,1),z),(rett(hx+.0022,hy+.0022,.0015,1),z+.0030),(rett(hx,hy,.0008,1),z+.0034),(rett(hx,hy,.0008,1),z+.0018)],'nero',x,y,40);eti(n,pi,x,y,hx,hy,nome,mat if acceso else 'qua',z+.0020,2600)
def strum(n,pi,x,y,r,nome,mat='nero',z=0.,vit=1,seg=28,lum='qual',ris=1900):
    """strumento tondo: flangia quadra con quattro viti, ghiera, quadrante incassato"""
    if vit:prisma(n,pi,rett(r*1.16,r*1.16,r*.42,3),.0030,mat,x,y,z,.0012);viti4(n,pi,x,y,r*1.0,r*1.0,.0030,z+.0033)
    C=cerchio(1,seg);z+=.003 if vit else 0;anelli_(n,pi,[(C*r*1.10,z),(C*r*1.10,z+.004),(C*r*1.04,z+.0062),(C*r*.985,z+.0055),(C*r*.96,z+.0012)],mat,x,y,34);
    if nome:eti(n,pi,x,y,r*.97,r*.97,nome,lum,z+.0012,ris,C*r*.97)
def piastra(n,pi,x,y,hx,hy,nome,h=.0035,lum='qual',z=0.,ris=1300,r=.003,mat='nero',vit=1):
    """piastra incisa con il suo disegno, fissata con quattro viti"""
    prisma(n,pi,rett(hx,hy,r,2),h,mat,x,y,z,.0012);e=.0018;eti(n,pi,x,y,hx-e,hy-e,nome,lum,z+h+.0003,ris)
    if vit:viti4(n,pi,x,y,hx-.0065,hy-.0065,.0030,z+h+.0006)
def cornicetta(n,pi,x,y,hx,hy,ex,ey,h,mat='nero',z=0.,r=.006,ri=.004,prof=.004):
    """bordo di uno schermo: fuori ex ey, dentro hx hy, lo schermo sta prof sotto la faccia"""
    foro(n,pi,rett(ex,ey,r,3),rett(hx,hy,ri,3),[(0,z),(0,z+h-.002),(.10,z+h),(.86,z+h),(1,z+h-.0015),(1,z+h-prof)],mat,x,y,34)
def tubetto(n,P,r,mat,N=16,k=6):tubi(n,P,r,mat,k,N)
def spirale(n,C,R,r,giri,mat='gomma',k=5,ps=9):
    """cordone a molla lungo la curva C"""
    m=int(giri*ps)+1;C=curva(C,m) if len(C)!=m else np.asarray(C,float);X,Y,_=assi(C);a=np.linspace(0,giri*2*PI,m);e=np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/ps/1.2)[:,None];P=C+(X*np.cos(a)[:,None]+Y*np.sin(a)[:,None])*R*e;ar_(n,tubo(P,r,k),mat,ang=70)
def cinghia(n,C,Nn,w,sp=.0025,mat='cinghia',m=14):
    C=curva(C,m) if len(C)<m else np.asarray(C,float);N_=np.asarray(Nn,float);N_=np.tile(N_,(len(C),1)) if N_.ndim==1 else curva(N_,len(C));ar_(n,nastro(C,N_,w,sp),mat,ang=60)
def fibbia(n,pi,x,y,hx=.030,hy=.024,mat='acciaio'):foro(n,pi,rett(hx,hy,.005,2),rett(hx*.72,hy*.62,.003,2),[(0,0),(0,.004),(.2,.0055),(.8,.0055),(1,.004),(1,0)],mat,x,y);box(n,pi.p(x,y,.003),(hx*.75,.003,.0022),mat,.001,1,pi.A)
def superell(hx,hy,hz,e1=.32,e2=.30,nu=36,nv=18,f=None):
    """cuscino: superellissoide appiattito. f(a,b)-> spostamento di z sulla faccia alta, a b fra -1 e 1"""
    u=np.arange(nu)/nu*2*PI;v=np.linspace(-PI/2,PI/2,nv+1);c=lambda t,e:np.sign(np.cos(t))*np.abs(np.cos(t))**e;s=lambda t,e:np.sign(np.sin(t))*np.abs(np.sin(t))**e;S=[]
    for q in v:
        k=max(c(q,e1),.0);a,b=k*c(u,e2),k*s(u,e2);z=np.full(nu,s(q,e1)*hz)
        if f is not None:z=z+f(a,b)*(1 if q>0 else 0)*np.clip(s(q,e1)*2,0,1)
        S.append(np.c_[a*hx,b*hy,z])
    S=np.array(S);S[0,:,:2]=0;S[-1,:,:2]*=1;return loft(S,None,(0,1))
def cuscino_(n,o,h,mat='cuscino',A=None,f=None,e1=.32,e2=.30,nu=36,nv=16,ang=70):q=superell(*h,e1,e2,nu,nv,f);ar_(n,tra(q,o,*(A or((1,0,0),(0,1,0),(0,0,1)))),mat,ang=ang)
def solchi(xs=(),ys=(),p=.006,w=.05,gon=.0):
    """cuciture: solchi a x e y fissi (coordinate -1..1) e un poco di gonfio fra l'uno e l'altro"""
    def f(a,b):
        z=gon*(1-np.abs(a)**3)*(1-np.abs(b)**3)
        for x in xs:z=z-p*np.exp(-((a-x)/w)**2)
        for y in ys:z=z-p*np.exp(-((b-y)/w)**2)
        return z
    return f
def rete_(n,f,nu,nv,mat='cinghia',r=.0028,k=4,m=18):
    """rete a maglie: f(u,v) punto della superficie"""
    for i in range(nu+1):tubi(n,[f(i/nu,t) for t in np.linspace(0,1,m)],r,mat,k)
    for j in range(nv+1):tubi(n,[f(t,j/nv) for t in np.linspace(0,1,m)],r,mat,k)
def estintore(n,o,h=.34,r=.055,mat='rosso',su=(0,1,0),av=(0,0,1),lab='estintore'):
    X,Y,Z=verso(su,av);A=(X,Y,Z);torn(n,[(0,0),(r*.86,0),(r,.012),(r,h*.78),(r*.80,h*.88),(r*.36,h*.94),(r*.36,h*.99)],mat,o,A,20,40);o=np.asarray(o,float);torn(n,[(r*.42,h*.985),(r*.42,h*1.05),(r*.2,h*1.07)],'nero',o,A,12)
    box(n,o+Z*(h*1.10)+Y*(.022),(.010,.034,.006),'nero',.003,1,A);box(n,o+Z*(h*1.145)+Y*(.022),(.009,.040,.005),mat,.003,1,A);torn(n,[(.012,0),(.012,.007),(.0,.008)],'ottone',o+Z*(h*1.03)-Y*(r*.4),verso(-Y,Z),10)
    tubi(n,[o+Z*(h*1.03)+X*(r*.3),o+Z*(h*1.0)+X*(r*1.15),o+Z*(h*.62)+X*(r*1.18),o+Z*(h*.36)+X*(r*1.10)],.0065,'gomma',7,14);etiTubo(n,o+Z*(h*.42),A,r,h*.22,PI/2-1.1,PI/2+1.1,lab,'qua',10,1300)
    for q in(.22,.66):anello(n,r+.002,.0035,'acciaio',o+Z*(h*q),A,20,5)
def scatola_c(n,pi,x,y,hx,hy,hz,mat='grigio',r=.006,seg=2):box(n,pi.p(x,y,hz),(hx,hy,hz),mat,r,seg,pi.A)
def cornetta(n,pi,x,y,mat='nero',cavo=None,rot=0.,l=.085):
    """microtelefono con la culla; cavo: punto d'arrivo del cordone a molla"""
    q=pi.sub(x,y,0,rot=rot);scatola_c(n,q,0,0,.022,l*.55,.010,'grigio',.005);P=[(0,-l,.030),(0,-l*.55,.034),(0,0,.037),(0,l*.55,.034),(0,l,.030)];C=curva([q.p(*p) for p in P],14);sz=np.array([(math.cos(a)*1.15,math.sin(a)*.72) for a in np.linspace(0,2*PI,10,False)]);ar_(n,tubo(C,np.interp(np.linspace(0,1,14),[0,.12,.3,.7,.88,1],[.014,.021,.014,.014,.021,.014]),10,sez=sz,su=q.X),mat,ang=70)
    for b in(-1,1):torn(n,[(.021,-.012),(.022,0),(.018,.004),(0,.004)],mat,q.p(0,b*l*.93,.022),(q.X,-q.Y,-q.Z),14)
    if cavo is not None:a=q.p(0,-l*1.05,.028);b=np.asarray(cavo,float);c=(a+b)/2;d=np.linalg.norm(a-b);spirale(n,[a,a+(0,-.03,0),c+np.array((0,-.07-d*.25,0)),b+np.array((0,-.03,0)),b],.0060,.0020,26,'gomma')
# ---------- oggetti
def tazza(n,o,r=.040,h=.09,mat='bianco'):torn(n,[(r*.80,0),(r*.92,.004),(r,.02),(r,h),(r*.93,h),(r*.92,.012),(0,.010)],mat,o,SU_,18,40,(1,1));tubi(n,[np.asarray(o)+(r*.96,h*.80,0),np.asarray(o)+(r*1.55,h*.72,0),np.asarray(o)+(r*1.55,h*.34,0),np.asarray(o)+(r*.96,h*.24,0)],.0052,mat,6,12)
def thermos(n,o,r=.043,h=.27,mat='petrolio'):torn(n,[(r*.92,0),(r,.006),(r,h*.74),(r*.90,h*.77),(r*.90,h*.80)],mat,o,SU_,20,40);torn(n,[(r*.96,h*.80),(r*.96,h*.97),(r*.80,h),(0,h)],'acciaio',o,SU_,20,40,(0,1))
def torcia(n,o,d,l=.19,r=.017,mat='giallo'):torn(n,[(0,0),(r,.002),(r,l*.66),(r*1.35,l*.80),(r*1.45,l*.97),(r*1.30,l)],mat,o,verso(d),14,40);torn(n,[(r*1.30,l*.985),(0,l*.98)],'lente',o,verso(d),14,40,(0,1));anello(n,r*1.42,.0022,'nero',np.asarray(o,float)+nor(d)*l*.90,verso(d),14,5)
def rotolo(n,o,A,R=.13,r=.011,giri=5,mat='cima',strati=2):
    """cima raccolta a matassa"""
    for s in range(strati):
        for i in range(giri):anello(n,R-i*r*1.7+(s%2)*r*.6,r,mat,np.asarray(o,float)+np.asarray(A[2],float)*(s*r*1.6+(i%2)*.002),A,26,6)
def borsa(n,pi,x,y,hx,hy,hz,mat='telo',nome=None,maniglia=1,tasca=1):
    """borsa morbida con cerniera, tasca, cinghie e maniglia"""
    A=pi.A;f=lambda a,b:.10*hz*(1-np.abs(a)**4)*(1-np.abs(b)**4);cuscino_(n,pi.p(x,y,hz),(hx,hy,hz),mat,A,f,.28,.26,34,14)
    for s in(-1,1):cinghia(n,[pi.p(x+s*hx*.52,y-hy*1.0,hz*.7),pi.p(x+s*hx*.52,y-hy*.90,hz*1.94),pi.p(x+s*hx*.52,y,hz*2.13),pi.p(x+s*hx*.52,y+hy*.90,hz*1.94),pi.p(x+s*hx*.52,y+hy*1.0,hz*.7)],[-pi.Y,pi.Z-pi.Y*.4,pi.Z,pi.Z+pi.Y*.4,pi.Y],.024,.0022,'cinghia',16)
    if tasca:cuscino_(n,pi.p(x,y-hy*.30,hz*2.02),(hx*.44,hy*.46,hz*.16),mat,A,None,.3,.25,26,8);tubi(n,[pi.p(x-hx*.40,y+hy*.13,hz*2.20),pi.p(x+hx*.40,y+hy*.13,hz*2.20)],.0030,'nero',5)
    if maniglia:tubi(n,[pi.p(x-hx*.3,y+hy*.98,hz),pi.p(x-hx*.22,y+hy*1.22,hz),pi.p(x+hx*.22,y+hy*1.22,hz),pi.p(x+hx*.3,y+hy*.98,hz)],.0080,'cinghia',7,14)
    if nome:eti(n,pi,x,y+hy*.52,hx*.40,hy*.20,nome,'qua',hz*2.115,1100)
def fune_mano(n,C,r=.012,mat='giallo'):tubi(n,C,r,mat,8,18)
def maniglione(n,pi,x,y,l,h=.045,r=.011,mat='giallo'):
    """maniglia dritta con i due piedi avvitati"""
    P=[pi.p(x,y-l,0),pi.p(x,y-l,h*.8),pi.p(x,y-l+.022,h),pi.p(x,y+l-.022,h),pi.p(x,y+l,h*.8),pi.p(x,y+l,0)];tubi(n,P,r,mat,8,22)
    for b in(-1,1):prisma(n,pi,rett(.017,.022,.006,2),.004,mat,x,y+b*l,0,.001);vite(n,pi,x,y+b*(l+.013),.0036,.0046)

# ---------- pavimenti, binari, pannelli di comandi, chiusure, cerniere, griglie
AX=((1,0,0),(0,0,1),(0,1,0))                       # cuscino orizzontale: spessore in alto
def _terna(P,N,su=(0,1,0)):N=nor(N);X=nor(np.cross(su,N));return Piano(P,X,np.cross(N,X))
def piana(n,x0,x1,z0,z1,y,mat,nx=20,nz_=40,lar=None):
    r=np.array([[((x if lar is None else np.clip(x,-lar(z),lar(z))),y,z) for x in np.linspace(x0,x1,nx+1)] for z in np.linspace(z0,z1,nz_+1)]);q=maglia(r,r[...,[0,2]]);t_=tri(q[1]);g=np.cross(q[0][t_[:,1]]-q[0][t_[:,0]],q[0][t_[:,2]]-q[0][t_[:,0]]).sum(0);ar_(n,q if g[1]>0 else (q[0],[f[::-1] for f in q[1]],q[2]),mat,ang=30)
def binario(x,z0,z1,y=None,w=.017,h=.0065,n='int'):
    y=PV if y is None else y
    P=[];Q=[(-w,0),(-w,h),(w,h),(w,0)];k=max(2,int((z1-z0)/.3))
    for z in np.linspace(z0,z1,k+1):P.append([(x+a,y+b,z) for a,b in Q])
    P=np.array(P);u=np.stack([np.stack([np.full(k+1,a),np.linspace(z0,z1,k+1)],-1) for a in(-.05,-w,w,.05)],1);u[:,1,0]=-w;u[:,2,0]=w;q=maglia(P,u);g=np.cross(q[0][q[1][1][1]]-q[0][q[1][1][0]],q[0][q[1][1][2]]-q[0][q[1][1][0]]);ar_(n,q if g[1]>0 else (q[0],[f[::-1] for f in q[1]],q[2]),'rotaia',ang=30)
def pannellino(pi,x,y,hx,hy,titolo,L,nome='int',h=.0040,fondo=None,z=0.,vit=1,mat='nero'):
    """piastra con comandi veri. L: elenco di (tipo, x, y, scritta sotto[, stato]) in millesimi della piastra (0 0 in alto a sinistra)"""
    s=';'.join(f'{int(a)},{int(b+(e[0] if e else 0))},{t}' for (_,a,b,t,*e) in [(q[0],q[1],q[2]+(0 if q[0] in('k','s') else SOTTO.get(q[0],0)/(2*hy)*1000),q[3]) for q in L] if t);piastra(nome,pi,x,y,hx,hy,'pl|'+titolo+'|'+s+('|'+fondo if fondo else ''),h,'qual',z,1700,.004,mat,vit)
    zt=z+h+.0003
    for q in L:
        a,b=x-hx+q[1]/1000*2*hx,y+hy-q[2]/1000*2*hy;st=q[4] if len(q)>4 else None
        if q[0]=='l':leva(nome,pi,a,b,1 if st is None else st,z=zt)
        elif q[0]=='g':protetta(nome,pi,a,b,'rosso' if st is None else st,0,zt,.010,.0070)
        elif q[0]=='m':manopola(nome,pi,a,b,.0092,.012,'nero',st or 0.,zt)
        elif q[0]=='M':manopola(nome,pi,a,b,.0130,.014,'nero',st or 0.,zt)
        elif q[0]=='d':doppia(nome,pi,a,b,.0115,st or 0.,zt)
        elif q[0]=='k':tasto(nome,pi,a,b,.0100,.0072,.0050,'nero',st,z=zt)
        elif q[0]=='b':torn(nome,[(.0058,0),(.0058,.002),(.0040,.0026),(.0040,.0085),(.0032,.0095),(0,.0098)],'nero',pi.p(a,b,zt),pi.A,8,40,(0,1));torn(nome,[(.0030,.0098),(0,.0101)],'cucito',pi.p(a,b,zt),pi.A,8,40,(0,1))
SOTTO=dict(l=.0145,g=.0170,m=.0175,M=.0215,d=.0185,b=.0125)
def chiusura(n,pi,x,y,rot=0.):
    """chiusura a scatto delle carenature"""
    q=pi.sub(x,y,0,rot=rot);prisma(n,q,rett(.030,.011,.004,2),.0022,'allu',0,0,0,.0008);prisma(n,q,rett(.019,.0070,.003,2),.0042,'inox',-.004,0,.002,.0010);torn(n,[(.0032,0),(.0032,.003),(0,.0032)],'nero',q.p(.021,0,.002),q.A,6)
def cerniera(n,pi,x,y,l=.050,mat='allu',rot=0.):
    q=pi.sub(x,y,0,rot=rot);prisma(n,q,rett(l,.016,.003,1),.0022,mat,0,0,0,.0006);torn(n,[(0,-l*.92),(.0052,-l*.92),(.0052,l*.92),(0,l*.92)],mat,q.p(0,0,.0040),(q.Y,q.Z,q.X),8);
    for t in(-.6,0,.6):torn(n,[(.0030,0),(0,.0012)],'acciaio',q.p(l*t,-.011,.0022),q.A,6);torn(n,[(.0030,0),(0,.0012)],'acciaio',q.p(l*t,.011,.0022),q.A,6)
def griglia_v(n,pi,x,y,hx,hy,k=5,mat='bianco',prof=.014):
    """sfogo con le alette inclinate, dentro una cornice"""
    prisma(n,pi,rett(hx*.96,hy*.94,.006,2),.0015,'scuro',x,y,0,.0004);foro(n,pi,rett(hx+.012,hy+.012,.012,3),rett(hx,hy,.006,3),[(0,0),(0,.0035),(.25,.0060),(.8,.0060),(1,.0045),(1,0)],mat,x,y)
    for i in range(k):q=pi.sub(x,y-hy+hy*2*(i+.5)/k,.004,pic=-.75);box(n,q.o,(hx*.99,hy/k*.92,.0011),mat,.0008,1,q.A)
def bullone(n,P,A,r=.009,h=.007,mat='acciaio'):torn(n,[(r*1.25,0),(r*1.25,h*.25),(r,h*.3),(r,h),(r*.55,h*1.15),(0,h*1.15)],mat,P,A,6,30,(0,1))
def lente_(n,pi,x,y,r=.020,mat='lente'):torn(n,[(r*1.3,0),(r*1.3,.006),(r,.008)],'nero',pi.p(x,y,0),pi.A,12,40,(0,0));torn(n,[(r,.004),(r*.9,.012),(r*.5,.017),(0,.018)],mat,pi.p(x,y,0),pi.A,12,60,(0,1))
def lama_(n,o,h,co,mat='nero',inc=.25,A=(0,1,0),spa=.016,pun=.45):
    """antenna a lama, col suo piedino"""
    A=nor(A);X=np.array((0,0,1.));X=nor(X-A*(X@A));Y=np.cross(A,X);o=np.asarray(o,float);sz=[(math.cos(q)*.5,math.sin(q)*.5*(1-.35*math.cos(q))) for q in np.linspace(0,2*PI,14,False)];ar_(n,loft(np.array([np.stack([o+A*h*t+X*(a*co*k-inc*h*t)+Y*b*spa*2*k for a,b in sz]) for t,k in((0,1),(.5,.86),(.92,.62),(1,pun*.8))]),None,(0,1)),mat,ang=50)
    ar_(n,loft(np.array([np.stack([o+A*d+X*a*(co+.05)*k+Y*b*.075*k for a,b in sz]) for d,k in((-.004,1),(.006,1),(.010,.90))]),None,(0,1)),mat,ang=40)
def tubo_(n,P,r,mat,N=18,k=7,fas=0):
    """tubazione con le fascette"""
    C=curva(P,N);ar_(n,tubo(C,r,k),mat,ang=70)
    if fas:
        X,Y,t=assi(C)
        for i in np.linspace(2,N-3,fas).astype(int):anello(n,r*1.18,r*.32,'acciaio',C[i],(X[i],Y[i],t[i]),12,4)
# ---------- superfici laterali viste da fuori
def fuo(z,y,s,off=0.,L=None):  # terna su una fiancata x=L(z,y), vista da fuori. L: di solito larg, la mezza larghezza del mezzo
    L=L or larg;e=.02;x=float(L(z,y));gy=(float(L(z,y+e))-float(L(z,y-e)))/(2*e);gz=(float(L(z+e,y))-float(L(z-e,y)))/(2*e);N=nor((s,-gy,-gz));return _terna(np.array((s*x,y,z))+N*off,N)
def sk(z,y,s,off=.0028,L=None):  # superficie della fiancata per stampa()
    def f(a,b):q=fuo(z-s*a,y+b,s,off,L);return q.o,q.Z
    return f
