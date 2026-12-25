"""Baia Coralina, porto tropicale (mondo 2). Gira nello stesso ambito di porto_crea.py al posto dei moduli liguri. Qui: foglio dei materiali, isola, costa, banchina, pontili, moli, vegetazione.
Il paese sta in tropici_case.py, forte, faro, mulino, scogliere e isolotti in tropici_forte.py, attrezzi e gente in tropici_vita.py: girano tutti in questo ambito."""
_D=os.path.dirname(os.path.abspath(globals().get('_f',__file__)))
J_=json.load(open(_D+'/strati_tropici.json'));S=J_['strati'];OG=J_['ogg'];RIT=J_['rit'];CAR=J_['car'];FOG=J_['fog'];AL={a[0]:(i,a[1],a[2]) for i,a in enumerate(json.load(open(_D+'/alberi_tropici.json')))}
TS.update(tavole=1.7,lamiera=2.3,lamiera2=2.3,paglia=2.3,blocchi=3.2,pietra=2.4,lastre=3.6,ciottoli=4.,conci=2.7,palma=.9,intreccio=1.5,sabbia=3.,doghe=np.array([3.3,1.28]),doghe2=np.array([3.3,1.28]),fronde=1.,foglie=1.,foglie2=1.,ritagli=1.,cartelli=1.,frutta=.62,pesce_ghiaccio=1.)
S.update(coppi=S['lamiera'],coppi2=S['lamiera2'],ardesia=S['lamiera'],mattoni=S['tavole']);TS['roccia']=5.
_pian0=pian
def pian(o,a,b,m,c=G,sub=1.6,t=None,uv=None,x=0.,nu=None,nv=None,uo=(0,0)):  # le doghe hanno due passi diversi: lunghezza della tavola e altezza del corso
    q=TS.get(m) if isinstance(m,str) else None
    if t is None and uv is None and isinstance(q,np.ndarray):uv=(uo[0],0.,uo[0]+float(np.linalg.norm(a))/q[0],float(np.linalg.norm(b))/q[1])
    return _pian0(o,a,b,m,c,sub,t,uv,x,nu,nv,uo)
_ob_npz=lambda t:next(p for p in(f'{_D}/obj_tropici/{t}.npz',f'{_D}/obj_vita/{t}.npz',f'{OBJ}/{t}.npz') if os.path.exists(p))
def ogt(tag,p,**k):  # oggetti di questo mondo (obj_tropici) o del filone vita
    if tag not in _ob:z=np.load(_ob_npz(tag));_ob[tag]={q:z[q] for q in z}
    ogg(tag,p,**k)
exec(compile(open(_D+'/porto_vita.py').read(),_D+'/porto_vita.py','exec'),globals())   # attrezzi, tele al vento, griglia di chi cammina
BIANCO,CORDA=col('#f3eee0'),col('#c8b083')
def esegui(n):
    global _f
    v=_f;_f=f'{_D}/{n}';exec(compile(open(_f).read(),_f,'exec'),globals());_f=v
# ───────── isola
PICCO=(230.,-1130.,455.)
def coste_alte(x):  # dove la riva e' roccia: promontorio del forte a sinistra, punta a destra
    return ss(-101,-116,x)*(1-ss(-330,-400,x))+ss(292,330,x)*(1-ss(470,540,x))
def monte(x,z):
    dx,dz=x-PICCO[0],z-PICCO[1];r=np.hypot(dx,dz);a=np.arctan2(dx,dz);co=1-np.abs(2*fbm(a*5.2+11+.0011*r,r*.0016+4,4)-1);c2=1-np.abs(2*fbm(a*15+3,r*.004+1,3)-1);h=PICCO[2]*np.exp(-(r/355)**1.22);h=h*(1-.44*(1-co)*ss(70,300,r))-26*(1-c2)*ss(150,420,r)*np.exp(-r/500)+16*(fbm(x*.021,z*.021,3)-.5)*np.exp(-r/220);h=h-46*np.exp(-(np.hypot(dx+14,dz-26)/46)**2)
    d3,d4=x+520,z+900;r2_=np.hypot(d3,d4);return np.maximum(h,235*np.exp(-(r2_/260)**1.3)*(1-.3*(1-co)))
def H(x,z):
    x,z=np.asarray(x,float),np.asarray(z,float);d=coast(x)-z;a=np.abs(x);town=1-ss(82,112,a);tw2=1-ss(82,190,a);dd=np.maximum(0,d-lerp(36,46,tw2));cl=coste_alte(x);n1=fbm(x*.03+4,z*.03,3)
    riva=.82*ss(0,8,d)+.62*ss(8,26,d)+(1-town)*(1.5*np.exp(-((d-34)/11)**2)*(.4+1.1*n1))
    piano_=1.30+.33*ss(13.5,16.5,d);riva=lerp(riva,piano_,town)
    coll=128*(1-np.exp(-dd/250))*(.30+1.06*fbm(x*.0046+3,z*.0046+8,3))+22*(1-np.abs(2*fbm(x*.011+2,z*.011+5,3)-1))*ss(30,200,dd)+5*(fbm(x*.05,z*.05,3)-.5)*ss(0,40,dd);coll=coll*(1-.42*tw2*np.exp(-dd/95))
    sc=cl*(7.5+7*fbm(x*.017+7,z*.012+1,3))*ss(1.5,9,d+5*(fbm(x*.08,z*.08,2)-.5))*np.exp(-np.maximum(0,d-40)/140);sc=sc*(1-.35*np.exp(-((x+148)/40)**2)*ss(-40,-10,z))
    h=riva+coll+sc+monte(x,z)*ss(120,420,d)
    pp=np.exp(-((x+148)/27)**4)*np.exp(-((z+13)/27)**4);h=lerp(h,np.maximum(h*.10,0)+5.2,pp*ss(2,10,d))   # spianata del forte
    pm=np.exp(-(np.hypot(x-118,z+128)/15)**4);h=lerp(h,21.5,pm)   # poggio del mulino
    pv=np.exp(-(np.hypot((x+44)/1.35,z+158)/17)**4);h=lerp(h,19.,pv)   # terrazza della villa
    pc=np.exp(-((x-4.5)/17)**6)*np.exp(-((z+94)/14)**6);h=lerp(h,3.05,pc)   # sagrato
    return np.where(d<0,-3.6*ss(0,-16,d)-.25*ss(0,-2,d)-2.6*town*ss(.0,-.4,d),h)
def maschere(x,z,h):  # nel terreno dei tropici il colore del vertice dice allo shader dove va la sabbia (r), la terra battuta (g), la giungla (b)
    d=coast(x)-z;a=np.abs(x);town=1-ss(80,104,a);cl=coste_alte(x);sa=(1-ss(26,46,d+10*(fbm(x*.05,z*.05,2)-.5)))*(1-cl*ss(1.2,4,h))*(1-.75*town*ss(20,40,d));te=town*(1-ss(38,62,d))*ss(6,14,d)*.9
    for x0,z0,x1,z1,w in SENTIERI:
        L2=(x1-x0)**2+(z1-z0)**2;t=np.clip(((x-x0)*(x1-x0)+(z-z0)*(z1-z0))/L2,0,1);te=np.maximum(te,1-ss(w*.5,w*1.0,np.hypot(x-x0-t*(x1-x0),z-z0-t*(z1-z0))))
    gi=ss(46,110,d+30*(fbm(x*.02+2,z*.02,2)-.5));return np.stack([np.clip(sa,0,1),np.clip(te,0,1),gi],-1)
SENTIERI=[(-22,-70,-24,-100,2.6),(-24,-100,-44,-140,2.2),(30,-72,30,-104,2.6),(30,-104,62,-122,2.),(62,-122,112,-120,2.),(-70,-72,70,-72,6.),(84,-60,150,-72,2.6),(-84,-66,-128,-30,2.6),(-60,-72,-66,-112,2.2),(-66,-112,-44,-140,2.2),(150,-72,260,-58,2.4)]
def terreno():
    global GR
    GR='colline';nu,nv=(190,86) if not SV else (120,56);q=np.linspace(-1,1,nu+1);X=np.sign(q)*(np.abs(q)*205+np.abs(q)**3.0*1200);v=np.linspace(0,1,nv+1);D=np.where(v<.06,lerp(-16,0,v/.06),(np.maximum(v-.06,0)/.94)**2.15*1750);XX,DD=np.meshgrid(X,D);ZZ=coast(XX)-DD;YY=H(XX,ZZ)
    e=.7;gx=(H(XX+e,ZZ)-H(XX-e,ZZ))/(2*e);gz=(H(XX,ZZ+e)-H(XX,ZZ-e))/(2*e);P=np.stack([XX,YY,ZZ],-1).reshape(-1,3);N=np.stack([-gx,1+0*gx,-gz],-1).reshape(-1,3)
    Xl=np.zeros_like(DD);Xl[:,1:]=np.cumsum(np.sqrt(np.diff(XX,axis=1)**2+.5*np.diff(YY,axis=1)**2+.25*np.diff(ZZ,axis=1)**2),1);Vl=np.zeros_like(DD);Vl[1:]=np.cumsum(np.sqrt(np.diff(XX,axis=0)**2+np.diff(YY,axis=0)**2+np.diff(ZZ,axis=0)**2),0);add(P,N,np.stack([Xl,Vl],-1).reshape(-1,2)/8.,griglia(nu,nv),maschere(XX.ravel(),ZZ.ravel(),YY.ravel()),TERRA)
    GR='lontano'
    def isola(cx,cz,L,h,sd):  # isole basse all'orizzonte
        n,m=40,8;u,w=np.meshgrid(np.linspace(-1,1,n+1),np.linspace(-1,1,m+1));k=(1-np.abs(u)**2.2)*(.45+.9*fbm(u*3+sd,0*u+sd,4));Y=-6+(h*k+6)*np.clip(1-np.abs(w)**1.6,0,1)**.8;a=math.atan2(cx,-cz);X=cx+math.cos(a)*u*L-math.sin(a)*w*L*.22;Z=cz+math.sin(a)*u*L+math.cos(a)*w*L*.22;P=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3));N*=np.sign(N[:,1:2]+1e-9);p=P.reshape(-1,3);F=griglia(n,m);f=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]).sum(0);add(p,N,p[:,[0,1]]/60.,F if f[1]>0 else F[:,::-1],col('#4f7a3a')*.55,LONTANO)
    isola(-2300,300,620,150,2.2);isola(2600,-300,820,240,5.4);isola(-3600,-1400,900,330,8.1);isola(1500,2600,500,60,3.3);isola(-900,3300,420,38,6.1);GR='porto'
# ───────── banchina: a ponente pietra corallina, a levante tavolato su pali
XL=15.;LAS=col('#cdbf9f')*.80;CON=col('#d8ccb2')*.80
def assito(o,a,b,c=col('#a08e74'),sub=1.8,m='assi'):  # tavole che corrono lungo a
    a,b=np.array(a,float),np.array(b,float);la,lb=np.linalg.norm(a),np.linalg.norm(b);t=TS[m];u0,v0=rnd(7),rnd(7);pian(o,a,b,m,c,sub=sub,uv=(u0,v0,u0+la/t,v0+lb/t))
def palo(x,z,y0,y1,r=.17,c=col('#6f604c'),n=7):tubo([[x,y0,z],[x,.1,z],[x,y1,z]],[r*1.08,r*1.04,r],'assi',c,n);disco([x,y1,z],r,'assi',c*1.1,n)
def banchina():
    xa=-79.;pian([xa,QY,QZ-.60],[XL-xa,0,0],[0,0,-16.4],'lastre',LAS,sub=2.0);pian([xa,-3.4,QZ],[XL-xa,0,0],[0,QY+3.1,0],'conci',CON,sub=2.0)
    n=int((XL-xa)/1.82);L=(XL-xa)/n
    for i in range(n):box([xa+(i+.5)*L,QY-.13,QZ-.26],[L-.03,.38,.74],'cemento',col(pick(['#d9cfb8','#cfc3aa','#e0d8c4','#c8bda6']))*.92,f='xXYZ',sub=3)
    # tavolato di levante
    w=79.-XL;zi=-62.8;[assito([XL+i*w/16,QY,zi],[0,0,-(zi-QZ)],[-0.,0,0] if 0 else [w/16,0,0],col(pick(['#a8957a','#9c8a70','#b3a084','#a59278']))*.95) for i in range(16)]
    box([(XL+79)/2,QY-.20,QZ-.09],[w,.30,.18],'assi',col('#8a7759'),f='yYZ',sub=2.4);box([(XL+79)/2,QY-.75,QZ-.42],[w,.26,.22],'assi',col('#6d5d48'),f='yZ',sub=3)
    pian([XL,-3.4,-51.4],[w,0,0],[0,QY+3.3,0],'pietra',col('#8f866f')*.6,sub=3);pian([XL,-3.4,QZ],[0,0,-5.4],[0,QY+3.3,0],'conci',CON*.8,sub=2.4);pian([XL,QY-.05,-51.4],[w,0,0],[0,0,5.3],'assi',col('#5a4c3a')*.8,sub=3) if 0 else None
    for i,x in enumerate(np.arange(XL+1.2,79,3.05)):
        palo(x,QZ-.10,-3.4,QY+(.62 if i%3==1 else -.04),.18);palo(x,QZ-3.1,-3.4,QY-.1,.16);rod([x,-1.2,QZ-.3],[x,QY-.4,QZ-3.0],.07,'assi',col('#665741'),5)
        if i%2==0:rod([x,-.4,QZ-.12],[x+3.05,QY-.5,QZ-.12],.065,'assi',col('#665741'),5)
        if i%3==1:tubo([[x,QY+.28,QZ-.10],[x,QY+.42,QZ-.10]],.205,'rete',CORDA*.9,8)
    for x in np.arange(-72,73,9.):tubo([[x,QY+.02,QZ-.85],[x,QY+.42,QZ-.85],[x,QY+.52,QZ-.85],[x,QY+.62,QZ-.85],[x,QY+.70,QZ-.85]],[.20,.17,.30,.31,.18],'ruggine',col('#33413f'),12,cap=True)
    for x in np.arange(-67.5,68,9.):ogg('old_tyre',[x,.72,QZ+.10],s=1.45,come='gomma',c=G*1.2);rod([x,1.1,QZ+.10],[x,1.72,QZ-.05],.022,'assi',CORDA)
    for x in(-40.5,8.6,40.):  # scalette
        for s in(-1,1):rod([x+s*.24,-1.2,QZ+.14],[x+s*.24,2.5,QZ+.14],.035,'assi',col('#d8cfb8'),6);rod([x+s*.24,2.5,QZ+.14],[x+s*.24,2.45,QZ-.35],.035,'assi',col('#d8cfb8'),6)
        for y in np.arange(-1,2.4,.34):rod([x-.24,y,QZ+.14],[x+.24,y,QZ+.14],.024,'assi',col('#d8cfb8'),n=5)
# ───────── pontili: x fisso, dalla banchina verso il largo
PONTILI=[(-62.,-46.,-20.,2.5,-1),(62.,-46.,-18.,2.5,1)]
def pontile(x,z0,z1,w,s,y=1.52):
    n=round((z1-z0)/2.4);dz=(z1-z0)/n;c=col('#a8967a')
    for i in range(n):assito([x-w/2,y+rnd(.012,-.012),z0+(i+1)*dz],[w,0,0],[0,0,-dz],c*rnd(1.08,.88),sub=2.5)
    for q in(-1,1):box([x+q*(w/2-.05),y-.16,(z0+z1)/2],[.12,.28,z1-z0],'assi',col('#7d6c54'),f='xXyZ',sub=2.4)
    for i in range(n+1):
        z=z0+i*dz
        for q in(-1,1):palo(x+q*(w/2+.10),z-.1,-3.4,y+(.95 if i%2==0 else .35),.13,col('#75664f'),6)
        rod([x-w/2-.1,.35,z-.1],[x+w/2+.1,1.15,z-.1],.055,'assi',col('#665741'),5)
        if i%2==0 and i<n:
            for q in(-1,1):P=filo([x+q*(w/2+.10),y+.82,z-.1],[x+q*(w/2+.10),y+.82,min(z+2*dz,z1)-.1],.16,6,.018,CORDA)
    # testata a T
    a,b=x-4.4 if s<0 else x-3.0,x+3.0 if s<0 else x+4.4;assito([a,y,z1+3.2],[b-a,0,0],[0,0,-3.2],c*1.02,sub=2.2);[box([(a+b)/2,y-.16,zz],[b-a,.28,.12],'assi',col('#7d6c54'),f='xXyZz',sub=2.4) for zz in(z1+3.14,z1+.05)];[box([q,y-.16,z1+1.6],[.12,.28,3.2],'assi',col('#7d6c54'),f='xXy') for q in(a+.05,b-.05)]
    for q in np.linspace(a+.1,b-.1,4):[palo(q,zz,-3.4,y+h,.14,col('#75664f'),6) for zz,h in((z1+3.25,.9),(z1+.2,.0))]
    for zz in(z0+6.,(z0+z1)/2+4,z1+1.4):lanternino(x+w/2-.06 if zz<z1 else (a+b)/2,y,zz,2.5,.7)
    with fr(b-.8,0,z1+3.28):[rod([q,-1.,0],[q,y+.9,0],.03,'assi',BIANCO*.9,5) for q in(-.22,.22)];[rod([-.22,yy,0],[.22,yy,0],.022,'assi',BIANCO*.9,5) for yy in np.arange(-.8,y,.32)]
def lanternino(x,y,z,h=2.6,k=.7,ry=0.):  # palo di legno con la lanterna appesa
    with fr(x,y,z,ry=ry):
        tubo([[0,0,0],[0,h,0]],[.07,.055],'assi',col('#7a6850'),7);rod([0,h-.12,0],[.42,h-.04,0],.03,'assi',col('#7a6850'),5);lume_(.40,h-.34,0,k)
def lume_(x,y,z,k=.6,c='#ffb765',s=1.):  # lanterna a quattro vetri
    with fr(x,y,z,s=s):
        box([0,.0,0],[.13,.20,.13],LAMPA,col([1.,.70,.38]),sub=9);box([0,-.125,0],[.19,.04,.19],'ruggine',col('#23302f'),sub=9);box([0,.125,0],[.20,.04,.20],'ruggine',col('#23302f'),sub=9);tubo([[0,.14,0],[0,.24,0]],[.10,.02],'ruggine',col('#23302f'),4);[rod([a*.085,-.11,b*.085],[a*.085,.12,b*.085],.011,c=col('#23302f'),n=3) for a in(-1,1) for b in(-1,1)];lampada([0,-.02,0],k)
def lampione(x,z,y,k=1.,ry=0,s=1.,braccio=False):  # palo di ferro verde con due lanterne: stesso posto di quello ligure, altra forma
    v=col('#1f5a50')
    with fr(x,y,z,ry=ry,s=s):
        tubo([[0,0,0],[0,.10,0],[0,.12,0],[0,.55,0],[0,.62,0],[0,.66,0],[0,3.3,0]],[.19,.19,.13,.10,.12,.07,.05],'ruggine',v,8);sfera([0,3.36,0],.075,'ruggine',v,7,5);tubo([[-.52,3.02,0],[-.30,3.16,0],[0,3.08,0],[.30,3.16,0],[.52,3.02,0]],.024,'ruggine',v,5)
        for q in(-1,1):lume_(q*.52,2.80,0,k*.55,s=1.25)
# ───────── moli: massicciata bassa di corallo e passerella di legno
def asse(mi):
    c=catmull(MOLE[mi],60);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];Lt=float(L[-1])
    def at(d,o=0.):
        d=min(max(d,0),Lt);f=lambda q:np.array([np.interp(min(max(q,0),Lt),L,c[:,j]) for j in(0,1)]);q=f(d+.5)-f(d-.5);q/=np.linalg.norm(q);n=np.array([-q[1],q[0]]);p=f(d);n=n if np.linalg.norm(p+n*3)>np.linalg.norm(p-n*3) else -n;return p+n*o,math.atan2(-n[0],-n[1])
    return at,Lt
def nastro(at,Lt,pr,m,c,d0=0.,d1=None,passo=2.4,vt=None):  # profilo (o,y) trascinato lungo il molo
    d1=Lt if d1 is None else d1;n=max(1,round((d1-d0)/passo));k=len(pr);P=[];U=[];t=TS.get(m,1.);l=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pr,pr[1:])])]
    for i in range(n+1):
        d=lerp(d0,d1,i/n)
        for j,(o,y) in enumerate(pr):p,_=at(d,o);P.append([p[0],y+(.10*math.sin(d*1.7+j*2.1)*(j<k) if m=='scoglio' else 0),p[1]]);U.append([d/t,l[j]/t] if vt!='trav' else [l[j]/t,d/t])
    P=np.array(P);F=griglia(k-1,n);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);Nn=np.zeros_like(P);[np.add.at(Nn,F[:,q],f) for q in range(3)];s=1 if Nn[:,1].sum()>0 or (abs(Nn[:,1].sum())<1e-6) else -1;add(P,Nn*s,U,F if s>0 else F[:,::-1],c,m)
def molo(mi):
    at,Lt=asse(mi);le=col('#a3917a');scu=col('#6f604b');nastro(at,Lt,[(-5.6,-3.),(-4.4,-.2),(-3.4,1.15),(1.6,1.35),(3.6,.7),(6.,-2.8)],'scoglio',col('#c9bda4')*.80)
    n=round((Lt-5.35)/2.1)
    for i in range(n):  # tavolato a campate, appena sfalsate
        a,b=(Lt-5.35)*i/n,(Lt-5.35)*(i+1)/n;nastro(at,Lt,[(-3.05,1.95),(1.05,1.95)] if 1 else 0,'assi',le*rnd(1.08,.86),a,b,1.1,'trav')
    for o in(-3.05,1.05):nastro(at,Lt,[(o-(.0 if o<0 else -.0),1.60),(o,1.945)] if o>0 else [(o,1.945),(o,1.60)],'assi',scu,0,Lt-6)
    nastro(at,Lt,[(-3.12,1.60),(-3.12,1.96),(-2.9,1.98)],'assi',scu*1.15,0,Lt-6);nastro(at,Lt,[(.86,1.98),(1.12,1.96),(1.12,1.60)],'assi',scu*1.15,0,Lt-6)
    k=round((Lt-8)/3.);P0=None
    for i in range(k+1):  # paletti e corda dal lato del mare; ogni tanto un palo a filo d'acqua dal lato del porto
        d=1.5+(Lt-9)*i/k;p,r=at(d,1.0);tubo([[p[0],.4,p[1]],[p[0],2.86,p[1]]],[.085,.07],'assi',col('#8a7a62'),6);sfera([p[0],2.88,p[1]],.085,'assi',BIANCO*.85,6,4)
        if P0 is not None:filo([P0[0],2.74,P0[1]],[p[0],2.74,p[1]],.14,6,.02,CORDA);filo([P0[0],2.38,P0[1]],[p[0],2.38,p[1]],.12,6,.016,CORDA)
        P0=p;q,_=at(d,-3.2);palo(q[0],q[1],-3.,1.98 if i%2 else 2.5,.13,col('#75664f'),6)
    nr=int(Lt/1.42)
    for i in range(nr):
        d=(i+.5)*Lt/nr
        if d>Lt-5.4:continue
        for j in range(4):q,_=at(d+rnd(.5,-.5),2.3+j*1.55+rnd(.5,-.5));ROCCE.append([q[0],lerp(1.05,-1.35,j/3)+rnd(.3,-.25),q[1],rnd(1.25,.62)])
        if i%2:q,_=at(d,-4.1-rnd(.8));ROCCE.append([q[0],-.35+rnd(.35),q[1],rnd(.95,.5)])
    for d in np.arange(13,Lt-10,17):p,r=at(d,.80);lanternino(p[0],1.95,p[1],2.7,.75,r+math.pi/2)
    e=MOLE[mi][4]
    for i in range(46):t,r=rnd(6.28),rnd(8.2,5.7);ROCCE.append([e[0]+math.cos(t)*r,lerp(.75,-1.3,(r-5.7)/2.5)+rnd(.2,-.2),e[1]+math.sin(t)*r,rnd(1.25,.65)])
    fanale_t(mi)
def fanale_t(mi):  # torretta di legno su tamburo di corallo: rossa a ponente, verde a levante
    e=MOLE[mi][4];cc=col('#1f8f58' if mi else '#c8301f');sx=-1 if mi else 1;ve=math.atan2(-sx*.95,-.31)
    with fr(e[0],0,e[1]):
        tubo([[0,-3.4,0],[0,1.2,0],[0,1.80,0]],[5.7,5.45,5.35],'conci',CON*.92,30,t=2.7);tubo([[0,1.80,0],[0,1.97,0]],[5.5,5.5],'cemento',col('#d9cfb8'),30);disco([0,1.97,0],5.5,'lastre',LAS,30);tubo([[0,1.97,0],[0,2.75,0],[0,2.78,0]],[2.0,1.85,1.7],'conci',CON,16,t=2.7);disco([0,2.78,0],1.86,'lastre',LAS,16)
        y=2.78;h=6.1;n=8
        for j,(a,b,c_) in enumerate(((0,.34,cc),(.34,.66,BIANCO),(.66,1.,cc))):
            R=lambda t:lerp(1.28,.86,t);q=np.arange(n+1)/n*2*np.pi+math.pi/8
            for i in range(n):  # otto facce a doghe
                A,B=q[i],q[i+1];f=lambda t,g:np.array([math.sin(g)*R(t),y+t*h,math.cos(g)*R(t)]);P=[f(a,A),f(a,B),f(b,B),f(b,A)];w0,w1=2*R(a)*math.sin(math.pi/8),2*R(b)*math.sin(math.pi/8);add(P,np.cross(P[1]-P[0],P[3]-P[0]),[[-w0/2/3.3,a*h/1.28],[w0/2/3.3,a*h/1.28],[w1/2/3.3,b*h/1.28],[-w1/2/3.3,b*h/1.28]],[[0,1,2],[0,2,3]],c_,'doghe')
        for i in range(n):A=i/n*2*math.pi+math.pi/8;rod([math.sin(A)*1.29,y,math.cos(A)*1.29],[math.sin(A)*.87,y+h,math.cos(A)*.87],.045,'assi',BIANCO*.95,4)
        with fr(0,y,0,ry=ve+math.pi*0):pian([-.36,0,1.24],[.72,0,0],[0,1.75,-.10],'portone',cc*.75,nu=1,nv=1,uv=(0,0,1,1))
        v=y+h;tubo([[0,v,0],[0,v+.10,0]],1.42,'assi',BIANCO*.92,8,cap=True)
        for i in range(8):a=2*math.pi*i/8;rod([math.sin(a)*1.32,v+.1,math.cos(a)*1.32],[math.sin(a)*1.32,v+.92,math.cos(a)*1.32],.024,'assi',BIANCO,n=4)
        for q in(.50,.92):tubo([[math.sin(t)*1.32,v+q,math.cos(t)*1.32] for t in np.linspace(0,2*math.pi,17)],.022,'assi',BIANCO,4)
        tubo([[0,v+.1,0],[0,v+.70,0]],[.52,.52],'intonaco',cc,8);tubo([[0,v+.70,0],[0,v+.86,0],[0,v+1.62,0],[0,v+1.76,0]],[.16,.26,.26,.12],LAMPA,col([.05,1.15,.28] if mi else [1.25,.06,.035]),10)
        for i in range(8):a=2*math.pi*i/8;rod([math.sin(a)*.48,v+.70,math.cos(a)*.48],[math.sin(a)*.48,v+1.80,math.cos(a)*.48],.022,c=cc,n=4)
        tubo([[0,v+1.78,0],[0,v+1.86,0],[0,v+2.5,0]],[.72,.70,.05],'lamiera',cc*.9,8,t=2.3);sfera([0,v+2.55,0],.09,'ruggine',BIANCO,7,5);rod([0,v+2.55,0],[0,v+3.3,0],.018,c=BIANCO,n=4);lampada([0,v+1.2,0],.05);lampada([math.sin(ve)*2.2,4.4,math.cos(ve)*2.2],.7)
        with fr(math.sin(ve)*1.33,4.75,math.cos(ve)*1.33,ry=ve):lume_(0,0,.1,.0)
        for i in range(12):  # parapetto di corda verso il mare
            a=math.pi/2-1.5+3.0*i/11+(0 if 1 else 0);p=[math.sin(a-math.pi/2)*5.15,1.97,math.cos(a-math.pi/2)*5.15];tubo([p,[p[0],2.85,p[2]]],[.07,.06],'assi',col('#8a7a62'),6)
            if i:filo([o_[0],2.72,o_[2]],[p[0],2.72,p[2]],.10,4,.018,CORDA)
            o_=p
# ───────── vegetazione: palme e cespugli veri a istanze (vicino) e alberi a otto viste (dal bordo del paese in su)
PX=[];VEG={}   # VEG[tipo]=[x,y,z,scala,giro]
def carta(P,U,F,N,c,m,x=0.):add(P,N,U,F,c,m,x)
def fronda3(p0,az,el,L,wm,riga,giu,ns,c=G,rol=0.,sec=False):  # due lembi piegati lungo il rachide; l'aux x dice quanto si muove al vento
    d0=np.array([math.cos(az)*math.cos(el),math.sin(el),math.sin(az)*math.cos(el)]);sd=np.array([-math.sin(az),0,math.cos(az)]);p=np.array(p0,float);C=[p.copy()];T_=[]
    for q in range(ns):u=q/ns;d=d0.copy();d[1]-=giu*u*u+.25*u+(.75 if sec else 0);d/=np.linalg.norm(d);p=p+d*L/ns;C.append(p.copy());T_.append(d)
    T_.append(T_[-1]);C=np.array(C);T_=np.array(T_);u=np.linspace(0,1,ns+1);Sd=np.broadcast_to(sd,C.shape);Up=np.cross(T_,Sd);Up*=np.sign(Up[:,1:2]+1e-9);w=wm*np.ones(ns+1);dr=.42+.35*u;P=np.concatenate([C-Sd*w[:,None]*np.cos(dr)[:,None]-Up*(w*np.sin(dr))[:,None],C,C+Sd*w[:,None]*np.cos(dr)[:,None]-Up*(w*np.sin(dr))[:,None]]);v0=1-(riga+1)/4+.004;v1=1-riga/4-.004;U=np.concatenate([np.stack([u*.985+.005,0*u+v0],1),np.stack([u*.985+.005,0*u+(v0+v1)/2],1),np.stack([u*.985+.005,0*u+v1],1)]);n=ns+1;F=[]
    for i in range(ns):
        for a,b in((0,n),(n,2*n)):F+=[[a+i,b+i,b+i+1],[a+i,b+i+1,a+i+1]]
    ou=C-np.array(p0)+[0,.8,0];ou/=np.linalg.norm(ou,axis=1,keepdims=True)+1e-9;Nn=np.concatenate([Up*.75-Sd*.42+ou*.45,Up*.9+ou*.45,Up*.75+Sd*.42+ou*.45]);add(P,Nn,U,F,c,'fronde',np.tile(u,3)*.999)
def palma3(H_,pend,nf,L,wm,giu,lod,tipo='cocco',sd=1):
    r=np.random.default_rng(sd);n=(9,8) if lod==0 else (4,5);t=np.linspace(0,1,n[0]+1);P=np.stack([pend*t**1.75,H_*t,.06*pend*np.sin(t*3)],1);top=P[-1]
    if tipo=='reale':
        rr=[.33,.27,.25,.27,.29,.27,.23,.20,.19,.18] if lod==0 else [.33,.25,.29,.22,.18];tubo(P,rr,'cemento',col('#d8d2c4'),n[1]);tubo([top,top+[0,1.5,0]],[.17,.10],'intonaco',col('#6fa33a'),n[1]);top=top+np.array([0,1.45,0])
    else:
        rr=np.r_[.34,.215,np.linspace(.19,.125,n[0]-1)] if lod==0 else np.linspace(.26,.125,n[0]+1);tubo(P,rr,'palma',col('#c9b69a')*.9,n[1],t=.9)
    N0=nf if lod==0 else round(nf*.62);se=0 if tipo=='reale' else (5 if lod==0 else 3)
    for k in range(N0):
        e=k/N0;az=k*2.399963+r.uniform(-.15,.15);el=1.28-1.85*e**.9+r.uniform(-.07,.07);s_=k>=N0-se;fronda3(top+np.array([math.cos(az)*.10,.0,math.sin(az)*.10]),az,el,L*r.uniform(.9,1.08)*(.8+.2*min(1,k/6))*(.8 if s_ else 1),wm*(1.18 if lod else 1.)*(.7 if s_ else 1),2 if s_ else int(r.random()<.35),giu,7 if lod==0 else 4,G*r.uniform(.86,1.12),sec=s_)
    if lod==0 and tipo!='reale':
        for k in range(7):a=k*2.4;sfera((top+[math.cos(a)*.27,-.30-.09*(k%3),math.sin(a)*.27]).tolist(),.145,'intonaco',col(pick(['#7f9a3a','#8fa64a','#a8762f'])),6,5,1.12)
def banano3(lod,sd=2):
    r=np.random.default_rng(sd)
    for x,z,h in((0,0,2.7),(.75,.35,2.1),(-.6,.5,2.3),(.1,-.75,1.5)) if lod==0 else ((0,0,2.6),(.7,.35,2.1),(-.6,.2,2.2)):
        tubo([[x,-.1,z],[x+.05,h*.5,z],[x+.12,h,z]],[.14,.12,.07],'palma',col('#8f9a4a'),6 if lod==0 else 4);nf=9 if lod==0 else 6
        for k in range(nf):az=k*2.4+x*3;fronda3([x+.12,h-.05,z],az,1.30-1.30*k/nf+r.uniform(-.1,.1),r.uniform(1.9,2.4),.40,3,1.5,5 if lod==0 else 3,G*r.uniform(.85,1.15) if k<nf-1 or h<2 else np.array([.62,.42,.2]),sec=k==nf-1 and h>2)
        if lod==0 and h>2.5:ogt('casco',[x-.12,h-.75,z+.30],s=2.6,ry=1.,rx=.3)
def cespuglio3(tag,R,h,n,lod,sd=3,su=.25,piedi=True,w=None):  # carte di foglie attorno a una cupola
    m,i,j=FOG[tag];r=np.random.default_rng(sd);n=n if lod==0 else max(4,round(n*.45));U=[[i*.5+.004,.5-j*.5+.004],[i*.5+.496,.5-j*.5+.004],[i*.5+.496,1-j*.5-.004],[i*.5+.004,1-j*.5-.004]]
    for k in range(n):
        a=k*2.399963;q=math.sqrt((k+.3)/n);v=np.array([math.cos(a)*q,su+(1-q*q)*.9,math.sin(a)*q]);v/=np.linalg.norm(v);c=np.array([math.cos(a)*q*R*.62,h*(.40+.30*(1-q*q)),math.sin(a)*q*R*.62]);s_=(w or R*.72)*r.uniform(.85,1.15)*(1.3 if lod else 1);t=np.cross([0,1,0] if abs(v[1])<.95 else [1,0,0],v);t/=np.linalg.norm(t);b=np.cross(v,t);ro=r.uniform(-.5,.5);t,b=t*math.cos(ro)+b*math.sin(ro),b*math.cos(ro)-t*math.sin(ro);P=[c-t*s_-b*s_,c+t*s_-b*s_,c+t*s_+b*s_,c-t*s_+b*s_];Nn=[(p-np.array([0,h*.25,0]))/[R,h,R]+v*.4 for p in P];add(P,Nn,U,[[0,1,2],[0,2,3]],G*r.uniform(.82,1.15),m,[.25,.25,.8,.8])
def ciuffo3(tag,R,h,n,lod,sd=4):  # felci ed erbe: carte in piedi a raggiera, un poco inclinate in fuori
    m,i,j=FOG[tag];r=np.random.default_rng(sd);n=n if lod==0 else 3;U=[[i*.5+.004,.5-j*.5+.006],[i*.5+.496,.5-j*.5+.006],[i*.5+.496,1-j*.5-.004],[i*.5+.004,1-j*.5-.004]]
    for k in range(n):a=k*math.pi/n+r.uniform(-.2,.2);t=np.array([math.cos(a),0,math.sin(a)]);o=np.array([-math.sin(a),0,math.cos(a)])*r.uniform(-.3,.3)*R;P=[-t*R,t*R,t*R+[0,h,0]+o,-t*R+[0,h,0]+o];add(P,[[-t[0]*.4,1,-t[2]*.4],[t[0]*.4,1,t[2]*.4],[t[0]*.4,1,t[2]*.4],[-t[0]*.4,1,-t[2]*.4]],U,[[0,1,2],[0,2,3]],G*r.uniform(.85,1.12),m,[0,0,.9,.9])
def mangrovia3(lod):
    r=np.random.default_rng(8);k=16 if lod==0 else 7
    for i in range(k):a=i*2.4;R=r.uniform(.7,1.7);h=r.uniform(.9,1.9);tubo([[R*math.cos(a)*q,h*(1-q**1.8)-.9*q,R*math.sin(a)*q] for q in np.linspace(0,1,5 if lod==0 else 3)],[.05]*(5 if lod==0 else 3),'palma',col('#8a7458'),4)
    tubo([[0,.9,0],[.1,1.9,0],[.3,3.,.2]],[.12,.10,.05],'palma',col('#8a7458'),5);tubo([[0,1.4,0],[-.5,2.2,.4],[-.9,2.9,.6]],[.08,.06,.03],'palma',col('#8a7458'),5)
    with fr(0,1.5,0):cespuglio3('mangrovia',2.2,2.4,18,lod,9,w=1.15)
TIPI3=dict(cocco0=lambda l:palma3(11.5,2.6,28,4.5,.74,1.35,l,sd=1),cocco1=lambda l:palma3(9.2,4.6,26,4.4,.74,1.35,l,sd=2),cocco2=lambda l:palma3(6.2,.9,26,4.3,.76,1.2,l,sd=3),reale=lambda l:palma3(11.,.15,20,3.7,.62,1.5,l,'reale',4),banano=banano3,buganvillea=lambda l:cespuglio3('buganvillea',1.25,2.0,15,l,3,w=.78),ibisco=lambda l:cespuglio3('ibisco',1.05,1.6,14,l,5,w=.70),pane=lambda l:cespuglio3('monstera',1.0,1.2,11,l,6,w=.66),croton=lambda l:cespuglio3('croton',.8,1.1,10,l,7,w=.55),felce=lambda l:ciuffo3('felce',.85,.95,5,l),erba=lambda l:ciuffo3('erba',.55,.8,4,l),mangrovia=mangrovia3)
def pianta(t,x,z,s=1.,ry=None,y=None):VEG.setdefault(t,[]).append([float(x),float(hh(x,z) if y is None else y),float(z),float(s),float(rnd(6.28) if ry is None else ry)])
def fai_piante3():
    global GR
    for t,f in TIPI3.items():
        for l,q in((0,'v'),(1,'l')):GR=f'px_{t}_{q}';f(l)
    GR='porto'
CASE=[]
def libero_(x,z,r=0.):return all(math.hypot(a-x,b-z)>c+r for a,b,c in CASE)
def verde():
    qx=np.array([c[0] for c in CASE]);qz=np.array([c[1] for c in CASE]);qr=np.array([c[2] for c in CASE])
    def lib(x,z,r=0):return not len(qx) or bool(np.all(np.hypot(qx-x,qz-z)>qr+r))
    def fuori_sent(x,z,m=2.2):
        for x0,z0,x1,z1,w in SENTIERI:
            t=min(1,max(0,((x-x0)*(x1-x0)+(z-z0)*(z1-z0))/((x1-x0)**2+(z1-z0)**2)))
            if math.hypot(x-x0-t*(x1-x0),z-z0-t*(z1-z0))<w*.5+m:return False
        return True
    cel={}
    def vicino(x,z,r):
        i,j=int(x//4),int(z//4);n=int(r//4)+1;return any((a-x)**2+(b-z)**2<r*r for p in range(i-n,i+n+1) for q in range(j-n,j+n+1) for a,b in cel.get((p,q),()))
    def segna(x,z):cel.setdefault((int(x//4),int(z//4)),[]).append((x,z))
    def metti(x,z,t,h,r,dy=-.2):
        if vicino(x,z,r):return False
        segna(x,z);ALB.append([x,hh(x,z)+dy,z,h/AL[t][2],AL[t][0]]);return True
    def ban(x,z):return abs(x)<80 and z>-73 or 0<x<9.5 and -108<z<-60 or -8<x<18 and z>-80
    # palme vere lungo la spiaggia, in paese e sul promontorio
    n=0;t=0
    while n<(70 if SV else 150) and t<6000:
        t+=1;x=rnd(330,84) if rnd()<.68 else rnd(-84,-122);d=6+rnd()**1.4*46;z=float(coast(x))-d
        if vicino(x,z,3.4) or not lib(x,z,1.) or not fuori_sent(x,z,.6) or hh(x,z)>14:continue
        ti=pick(['cocco0','cocco0','cocco1','cocco1','cocco2']);v=math.atan2(-(rnd(.9,-.9)),1.)-math.pi/2 if d<22 else None;pianta(ti,x,z,rnd(1.16,.78),(-math.pi/2+rnd(.9,-.9)) if d<24 else None);segna(x,z);n+=1
    n=0;t=0
    while n<(24 if SV else 46) and t<4000:
        t+=1;x=rnd(82,-82);z=rnd(-72,-150)
        if ban(x,z) or vicino(x,z,3.2) or not lib(x,z,.4) or not fuori_sent(x,z,.8):continue
        pianta(pick(['cocco0','cocco1','cocco2','cocco0']),x,z,rnd(1.15,.8));segna(x,z);n+=1
    # giardini fra le case
    n=0;t=0
    while n<(80 if SV else 210) and t<9000:
        t+=1;x=rnd(92,-92);z=rnd(-70,-172)
        if ban(x,z) or vicino(x,z,1.7) or not lib(x,z,-.8) or not fuori_sent(x,z,.2):continue
        ti=pick(['banano','banano','buganvillea','ibisco','ibisco','croton','pane','felce','pane']);pianta(ti,x,z,rnd(1.25,.75));segna(x,z);n+=1
    for i in range(120 if SV else 330):  # erbe delle dune, felci e uva di mare
        x=rnd(300,84) if rnd()<.75 else rnd(-84,-118);d=rnd(52,18);z=float(coast(x))-d
        if lib(x,z,.3) and fuori_sent(x,z,.1) and not vicino(x,z,.9):pianta('erba' if d<38 or rnd()<.4 else pick(['felce','pane','ibisco']),x,z,rnd(1.3,.7));segna(x,z)
    for i in range(60 if SV else 130):  # mangrovie coi piedi nell'acqua nella cala di ponente e in fondo alla spiaggia
        x=rnd(-86,-110) if i%3 else rnd(306,262);z=float(coast(x))+rnd(3.5,-5.)
        if lib(x,z,0) and not vicino(x,z,2.6) and not any(math.hypot(p[0]-x,p[1]-z)<9 for p in MOLE[0]):pianta('mangrovia',x,z,rnd(1.15,.7),y=-.15+max(0,hh(x,z)));segna(x,z)
    for i in range(60 if SV else 170):  # campo di canna da zucchero accanto al mulino
        a,b=i%17,i//17;x,z=88+a*1.35+rnd(.4,-.4)+b*.5,-137-b*2.1+rnd(.4,-.4);pianta('erba',x,z,rnd(3.4,2.5));segna(x,z)
    # giungla a otto viste
    M=5000 if SV else 8600;n0=len(ALB);X=rng.uniform(-1,1,M*8);X=np.sign(X)*(np.abs(X)**1.35)*860;d=30+rng.random(M*8)**1.45*520;Z=coast(X)-d;Y=H(X,Z);g=4.;sl=np.hypot(H(X+g,Z)-H(X-g,Z),H(X,Z+g)-H(X,Z-g))/(2*g);u=rng.random(M*8);w=rng.random(M*8);dn=fbm(X*.012+4,Z*.012,3)
    for i in range(len(X)):
        if len(ALB)-n0>=M:break
        x,z,a=float(X[i]),float(Z[i]),abs(float(X[i]));dt_=float(d[i]);paese=a<92 and z>-176
        if Y[i]<1.7 or ban(x,z) or sl[i]>1.7 or dt_<48 and u[i]>.25 or paese and u[i]>.13 or not lib(x,z,1.2) or not fuori_sent(x,z,2.4):continue
        if dn[i]<.34 and u[i]>.45:continue
        k=w[i];lon=dt_>260 or a>420
        if sl[i]>1.0:t_,h,r=('uva',rnd(3.4,1.8),1.8) if k<.35 else ('giungla2',rnd(7,4.5),2.6)
        elif paese:t_,h,r=('pane',rnd(9.5,6),4.) if k<.48 else ('banano',rnd(4.6,3.2),2.4) if k<.70 else ('fiamma',rnd(8.5,6),4.) if k<.86 else ('giungla2',rnd(9,6),4.)
        elif dt_<70:t_,h,r=('uva',rnd(3.6,2.),2.2) if k<.3 else ('cocco',rnd(13,8.5),3.) if k<.58 else ('cocco2',rnd(8,5.5),3.) if k<.72 else ('fiamma',rnd(8,5.5),4.) if k<.79 else ('giungla2',rnd(8,5),3.4)
        elif lon:t_,h,r=('giungla',rnd(20,7.5),4.2) if k<.36 else ('giungla2',rnd(15,6),3.8) if k<.64 else ('ceiba',rnd(27,14),6.2) if k<.75 else ('pane',rnd(15,7),4.) if k<.88 else ('cocco',rnd(19,11),3.4) if k<.96 else ('fiamma',rnd(11,7),4.4)
        else:t_,h,r=('giungla',rnd(16,5.5),3.1) if k<.27 else ('giungla2',rnd(12,4),2.9) if k<.52 else ('pane',rnd(12,4.5),3.) if k<.65 else ('cocco',rnd(17,8),2.6) if k<.79 else ('cocco2',rnd(9.5,5),2.4) if k<.85 else ('banano',rnd(5.6,3.2),2.1) if k<.90 else ('uva',rnd(3.4,1.6),1.8) if k<.935 else ('fiamma',rnd(9.5,5.5),3.6) if k<.955 else ('ceiba',rnd(26,13),5.8)
        metti(x,z,t_,h,r)
    for p in PIANTE:t={'oleandro':'ibisco','cespo':'croton'}.get(p[4],p[4]);VEG.setdefault(t,[]).append([p[0],p[1]-.05,p[2],p[3]/1.7,rnd(6.28)])
def meta_mondo(meta):  # le piante vere: per ogni tipo posto, scala, giro e luce dei lampioni
    o={}
    for t,l in VEG.items():
        a=np.array(l);g=luci_su(a[:,:3]+[0,2.,0]);o[t]=pack(np.round(np.c_[a[:,:3]*50,a[:,3]*400,(a[:,4]%6.2831853)*40,lu(g)]))
    meta['piante3']=o;print('piante vere',{k:len(v) for k,v in VEG.items()},flush=True)
for _n2 in('tropici_case.py','tropici_forte.py','tropici_vita.py'):
    if os.path.exists(f'{_D}/{_n2}'):esegui(_n2)
def tutto_mondo():
    global GR
    T_={};tri_=lambda:sum(len(i) for g in GRP.values() for i in g['I'])
    def fa(n,f,*a):
        global GR
        q=tri_();f(*a);GR='porto';T_[n]=T_.get(n,0)+tri_()-q
    fa('banchina',banchina);[fa('pontili',pontile,*p) for p in PONTILI];fa('moli',molo,0);fa('moli',molo,1)
    for n in('paese','forte','faro_t','mulino','spiaggia','attrezzi_t'):fa(n,globals()[n])
    fa('terreno',terreno);fa('scogliere',scogliere);fa('isolotti',isolotti);verde();fa('piante vere',fai_piante3);print('triangoli per parte',T_,flush=True)
    for n,t,v in(('gozzo0','gozzo',0),('gozzo1','gozzo',1),('gozzo2','gozzo',2),('gozzo3','gozzo',3),('gozzo4','gozzo',4),('vela0','vela',0),('vela1','vela',1),('lampara0','lampara',0),('lampara1','lampara',1)):GR=n;barca(t,v,(0,0,0),0)
    for j in(1,2,3,5):
        for q in'vl':GR=f'masso{j}{q}';o=np.load(f'{OBJ}/masso{j}{q}.npz');r=1/float(np.abs(o['P'][:,[0,2]]).max());ogg(f'masso{j}{q}',(np.array([-(o['P'][:,0].max()+o['P'][:,0].min())/2,-(o['P'][:,1].max()+o['P'][:,1].min())/2,-(o['P'][:,2].max()+o['P'][:,2].min())/2])*r).tolist(),s=r,come=f'masso{j}')
    GR='porto';dopo_vita()
