"""Case di legno del Nord: pareti a doghe dipinte, spigoli e finestre bianche, tetti ripidi con la neve vera sopra (spessa, coi bordi tondi e i buchi dove e' scivolata), ghiaccioli, palafitte, pontili, cumuli contro i muri.
Riferimento di ogni casa: colmo lungo x; lati f (+z) e b (-z) sotto le gronde, r (+x) e l (-x) sotto i timpani. fronte='t' gira il timpano verso il mare."""
RN=np.random.default_rng(909);nz=lambda a=1.,b=0.:b+(a-b)*RN.random();sc=lambda l:l[int(RN.integers(len(l)))]
BIA=col('#dedbd0');BIAS=col('#cfcabb');NERON=col('#23262a');LEG=col('#6d655a');LEGS=col('#4a433a');GRA=col('#8f9092');SAS=col('#85868a')
ROSSI=['#7c2318','#862a1c','#6f2016','#8a3323','#752519'];OCRE=['#b27a26','#bf8c36','#a87022'];VARI=['#d8d4c6','#5b6b70','#3d5348','#c7a85a','#7d8a8c','#4a3a30']
FUM_=[]  # comignoli accesi
def tv(x0,x1,y0,y1,z=0.,s=.045,c=BIA,m='intonaco',sn=0.,lati=True):  # tavola applicata al muro
    pian([x0,y0,z+s],[x1-x0,0,0],[0,y1-y0,0],m,c,nu=1,nv=1)
    if lati:
        pian([x1,y0,z+s],[0,0,-s],[0,y1-y0,0],m,c*.92,nu=1,nv=1);pian([x0,y0,z],[0,0,s],[0,y1-y0,0],m,c*.92,nu=1,nv=1);pian([x0,y1,z+s],[x1-x0,0,0],[0,0,-s],m,c,nu=1,nv=1,x=sn);pian([x0,y0,z],[x1-x0,0,0],[0,0,s],m,c*.7,nu=1,nv=1)
def parete(w,y0,h,g,m,c,passo=1.7,neve=.0,spo=.34):  # muro liscio sul piano z=0, col triangolo del timpano; scuro in basso, neve soffiata al piede
    t=TS[m];xs=tagli(-w/2,w/2,[],passo);uo=nz(9)
    def met(X,Y,nu,nv):
        P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1);b=np.exp(-np.maximum(P[:,1]-y0,0)/.55);r=vn(P[:,0]*.9+uo,P[:,1]*.7);k=(1-spo*b)*(.90+.16*r);x=neve*np.clip(1.1*np.exp(-np.maximum(P[:,1]-y0,0)/.24)*(.25+1.1*vn(P[:,0]*.8+uo,P[:,0]*0)),0,1);add(P,[0,0,1],P[:,:2]/t+[uo,0],griglia(nu,nv),k[:,None]*c,m,x)
    ys=np.r_[y0,y0+.35,tagli(y0+.9,h,[],passo+.4)];X,Y=np.meshgrid(xs,ys);met(X,Y,len(xs)-1,len(ys)-1)
    if g>0:
        nv=max(2,round(g/1.6));v=np.linspace(0,1,nv+1);X,V=np.meshgrid(xs,v);met(X*(1-V),h+g*V,len(xs)-1,nv)
def fin(xc,y0,w=.95,h=1.25,c=BIA,det=2,tel=None,z=0.,tipo=0,arc=False):  # finestra a filo di muro con la mostra bianca, davanzale con la neve
    a,b,s=xc-w/2,xc+w/2,.11;tel=tel or sc(['#e9e6da','#e4e0d2','#f0ece2'])
    vetro(a,b,y0,y0+h,z+.018,tipo,tel)
    if det<1:tv(a-s,b+s,y0-s,y0+h+s,z-.028,.03,c,lati=False);return
    tv(a-s,a,y0-.02,y0+h,z,.05,c,lati=det>1);tv(b,b+s,y0-.02,y0+h,z,.05,c,lati=det>1);tv(a-s-.05,b+s+.05,y0+h,y0+h+s*1.2,z,.075 if det>1 else .05,c,sn=.8,lati=det>1);tv(a-s-.03,b+s+.03,y0-.09,y0-.02,z,.10 if det>1 else .05,c,sn=.9,lati=det>1)
    if det>1 and nz()<.8:h_=nz(.09,.04);tubo([[a-s,y0-.02+h_*.35,z+.045],[xc+nz(.2,-.2),y0-.02+h_*.45,z+.05],[b+s,y0-.02+h_*.3,z+.045]],[h_*.5,h_,h_*.6],'neve',NEVE,5)
def portaN(xc,y0,c,w=.98,h=2.08,cor=BIA,z=0.,lum=True,det=2,vet=False,reg=True):
    a,b=xc-w/2,xc+w/2;c=col(c) if isinstance(c,str) else c;pian([a,y0,z+.02],[w,0,0],[0,h,0],'portone',c,nu=1,nv=1,uv=(0,0,1,1))
    if vet:vetro(a+.2,b-.2,y0+h*.56,y0+h*.90,z+.03,0,'#e9e6da')
    for p,q in((a-.13,a),(b,b+.13)):tv(p,q,y0,y0+h,z,.055,cor,lati=det>1)
    tv(a-.18,b+.18,y0+h,y0+h+.16,z,.09,cor,sn=.8);box([xc,y0-.05,z+.22],[w+.5,.1,.5],'assi',LEG,f='xXYZ',sub=3,x=.62)
    if reg:q=mondo([xc,y0,z]);r=math.atan2(-MX[-1][2,0],MX[-1][0,0]);V['porte'].append([round(float(q[0]),2),round(float(q[1]),2),round(float(q[2]),2),round(r,2)])
    if lum:luceM(b+.38,y0+2.02,z)
def luceM(x,y,z=0.,k=.55,c=(1.,.70,.38)):  # lampada da muro: braccio, piattello di ghisa, bulbo
    rod([x,y+.16,z],[x,y+.20,z+.22],.014,c=NERON,n=4);tubo([[x,y+.20,z+.22],[x,y+.13,z+.22],[x,y+.10,z+.22]],[.03,.07,.13],'ruggine',NERON*1.4,8);sfera([x,y+.075,z+.22],.055,LAMPA,col(c),6,4);lampada([x,y-.02,z+.34],k)
def nevefalda(o,a,b,T,nu,nv,seme=0.,buchi=.0,lab=.12):  # coltre di neve su una falda: o angolo della gronda, a lungo la gronda, b verso il colmo
    o,a,b=np.array(o,float),np.array(a,float),np.array(b,float);n=np.cross(a,b);n/=np.linalg.norm(n);la,lb=np.linalg.norm(a),np.linalg.norm(b);ub=b/lb;ua=a/la
    u=np.r_[0,.006,np.linspace(.03,.97,nu-1),.994,1];v=np.r_[-lab/lb,-lab/lb+.01,np.linspace(.03,1,nv)];U,W=np.meshgrid(u,v);X,Y=U*la,W*lb
    f=fbm(X*.55+seme*3.1,Y*.75+seme,3);t=T*(.62+.75*f);eu=np.minimum(U,1-U)*la;ev=(W-v[0])*lb;t=t*np.clip(eu/.16,0,1)**.45*np.clip(ev/.20,0,1)**.45
    if buchi>0:m=fbm(X*.33+seme*7,Y*.42+3,2)+.10*np.exp(-(W*lb)/1.2)*0;t=np.where(True,t*ss(buchi,buchi+.09,m)-.05*(1-ss(buchi,buchi+.09,m)),t)
    gi=np.where(W<0,-.05*np.clip((-W*lb)/lab,0,1),0.);P=o+U[...,None]*a+W[...,None]*b+(t+.012)[...,None]*n+gi[...,None]*np.array([0,1.,0]);d1=np.gradient(P,axis=1);d0=np.gradient(P,axis=0);N=np.cross(d1.reshape(-1,3),d0.reshape(-1,3));l=np.linalg.norm(N,axis=1,keepdims=True);N=np.where(l>1e-7,N/np.maximum(l,1e-9),n);N[(N@n)<0]*=-1
    add(P.reshape(-1,3),N,np.stack([X.ravel(),Y.ravel()],1)/TS['neve'],griglia(len(u)-1,len(v)-1),NEVE,'neve')
def frangia(a,b,h,q='ghiaccio',rep=2.2,c=G*1.5,dop=True,giu=True):  # striscia a ritaglio appesa fra due punti: ghiaccioli, stoccafisso, erba, rete
    y0,y1={'pesce':(2,388),'ghiaccio':(400,572),'erba':(592,800),'rete':(812,1022)}[q];a,b=np.array(a,float),np.array(b,float);L_=np.linalg.norm(b-a);u0=nz(1);v0,v1=1-y1/1024,1-y0/1024;h=np.array([0,-h,0.]) if np.isscalar(h) else np.array(h,float);uv=(u0,v0,u0+L_/rep,v1);k=max(1,round(L_/4))
    pian(a+h,b-a,-h,'ritagli',c,nu=k,nv=1,uv=uv)
    if dop:pian(b+h,a-b,-h,'ritagli',c,nu=k,nv=1,uv=(uv[2],v0,uv[0],v1))
def tettoN(w,d,h,g,tg='ardesia',c=None,ov=.38,ox=.32,T=.20,buchi=.0,det=2,cor=BIA,seme=None,ghi=True,zolle=False):  # due falde ripide, spessore, assi di vento bianche, coltre di neve, ghiaccioli
    D=d/2;e=g/D*ov;c=c if c is not None else col({'ardesia':'#6d7276','lamiera':'#5d6468','lamiera_r':'#6a5a52','zolle':'#8a7a5a','assi':'#6d655a'}[tg]);seme=nz(50) if seme is None else seme;W=w+2*ox;nu=max(3,round(W/1.5));L_=math.hypot(D+ov,g+e);nv=max(2,round(L_/1.4));s_=.11
    for s in(1,-1):
        with fr(0,0,0,ry=0 if s>0 else math.pi):
            o=np.array([-W/2,h-e+s_,D+ov]);a=np.array([W,0,0]);b=np.array([0,g+e,-(D+ov)]);pian(o,a,b,tg,c,nu=nu if det else 2,nv=nv if det else 1)
            pian([W/2,h-e-.02,D+ov],[-W,0,0],b,'assi',cor*.55,nu=max(1,nu//2),nv=1) if det else None
            pian(o-[0,s_+.06,0],a,[0,s_+.06,0],'intonaco',cor,nu=max(1,nu//2),nv=1)
            for q in(-1,1):  # assi di vento
                x=q*W/2;A=np.array([x,h-e-.10,D+ov]);u=np.array([0,.24,0]);F=(A,b) if q>0 else (A+b,-b);pian(F[0],F[1],u,'intonaco',cor,nu=2 if det else 1,nv=1)
                if det>1:F=(A+b,-b) if q>0 else (A,b);pian(F[0]-[q*.05,0,0],F[1],u,'intonaco',cor*.7,nu=1,nv=1);pian(A+u-[.05 if q>0 else 0,0,0],[.05,0,0],b,'intonaco',cor,nu=1,nv=1,x=.7)
            if T>0:nevefalda(o,a,b,T,max(3,round(W/(.95 if det>1 else 1.8))),max(3,round(L_/(.8 if det>1 else 1.6))),seme+s,buchi if not zolle else .40)
            if ghi and det>0:frangia([-W/2+.1,h-e-.05,D+ov+.02],[W/2-.1,h-e-.05,D+ov+.02],nz(.42,.26),dop=det>1)
            if zolle:frangia([W/2,h-e+s_+.02,D+ov-.05],[-W/2,h-e+s_+.02,D+ov-.05],[0,-.24,.02],'erba',1.6,G*.9);frangia([-W/2,h-e+.30,D+ov-.02],[W/2,h-e+.30,D+ov-.02],.28,'erba',1.6,G*.9)
    if T>0:n=max(3,nu);tubo([[x,h+g+s_+T*(.42+.35*vn(np.float64(x*.7+seme),np.float64(2.))),nz(.04,-.04)] for x in np.linspace(-W/2+.03,W/2-.03,n+1)],[.05]+[T*.95]*(n-1)+[.05],'neve',NEVE,8)
def cam(x,z,y,h=1.3,s=.56,c=None,m='blocchi',fumo=.8):  # comignolo con la lastra, la neve e il fumo
    c=c if c is not None else sc([col('#b7b3a8'),col('#8c5644'),col('#c9c5ba'),col('#77787a')]);box([x,y+h/2-.4,z],[s,h+.8,s],m,c,f='xXzZ',sub=3,t=1.1);box([x,y+h+.05,z],[s+.16,.10,s+.16],'cemento',SAS)
    for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):box([x+a*s*.32,y+h+.18,z+b*s*.32],[.09,.17,.09],'cemento',SAS,f='xXzZ')
    box([x,y+h+.30,z],[s+.10,.07,s+.10],'cemento',SAS);sfera([x,y+h+.33,z],s*.55,'neve',NEVE,8,3,.42,giu=1e-6)
    if nz()<fumo:V['fumo'].append([round(float(v),2) for v in mondo([x,y+h+.4,z])])
def cumulo(a,b,h=.5,l=.9,suolo=None,n=None):  # neve ammucchiata contro un muro, da a a b (coordinate correnti, la parete sta alla sinistra di a->b)
    a,b=np.array(a,float),np.array(b,float);L_=np.linalg.norm(b-a);n=n or max(3,round(L_/.8));t=np.linspace(0,1,n+1);d=(b-a)/L_;o=np.array([-d[2],0,d[0]]) if True else 0;P=[];r0=nz(40)
    for k,(f,q) in enumerate(((0,1.),(.30,.72),(.66,.26),(1,-.12))):
        for i in range(n+1):
            v=vn(np.float64(i*.62+r0),np.float64(k*.1));e=min(1,min(i,n-i)*.5+.12);p=a+(b-a)*t[i]+o*l*f*(.55+.75*v)*(.5+.5*e);y=p[1] if suolo is None else suolo(p);P.append([p[0],y+h*q*(.35+1.0*v)*e,p[2]])
    P=np.array(P);F=griglia(n,3);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);F=np.where((f[:,1]<0)[:,None],F[:,::-1],F);f=np.where((f[:,1]<0)[:,None],-f,f);N=np.zeros_like(P);[np.add.at(N,F[:,q],f) for q in range(3)];add(P,N+[0,1e-6,0],P[:,[0,2]]/TS['neve'],F,NEVE,'neve')
def suoloM(p):  # quota vera del terreno (o della banchina) sotto un punto del riferimento corrente, riportata nel riferimento
    m=mondo(p);y=max(float(H(m[0],m[2])),QY if (abs(m[0])<79 and -62<m[2]<QZ) else -9);return y-MX[-1][1,3]
def palo(x,z,y1,y0,r=.11,c=LEGS):tubo([[x,y0,z],[x,(y0+y1)/2,z],[x,y1,z]],[r*1.08,r,r*.95],'assi',c,7)
def palafitta(x0,x1,z0,z1,y,passo=2.6,fondo=None,croci=True,c=LEGS):  # pali fin sotto terra o acqua, correnti, croci di sant'Andrea
    nx=max(1,round((x1-x0)/passo));nz_=max(1,round((z1-z0)/passo));X=np.linspace(x0,x1,nx+1);Z=np.linspace(z0,z1,nz_+1)
    for z in Z:
        box([(x0+x1)/2,y-.14,z],[x1-x0+.5,.22,.18],'assi',c,f='xXyzZ',sub=4)
    for i,x in enumerate(X):
        for j,z in enumerate(Z):
            g=suoloM([x,0,z]);b=max(g-.5,-3.4-MX[-1][1,3]) if fondo is None else fondo;palo(x,z,y-.2,b)
            if croci and j==len(Z)-1 and i<len(X)-1 and y-.2-g>1.3:rod([x,max(g,.2-MX[-1][1,3])+.15,z+.1],[X[i+1],y-.35,z+.1],.05,'assi',c,4);rod([X[i+1],max(g,.2-MX[-1][1,3])+.15,z+.12],[x,y-.35,z+.12],.05,'assi',c,4)
def tavolato(x0,x1,z0,z1,y,c=LEG,neve=.55,verso='z',sp=.10,bordo=True):  # ponte di tavole con la neve a chiazze, piu' fitta ai bordi
    w,d=x1-x0,z1-z0;nu,nv=max(2,round(w/.9)),max(2,round(d/.9));u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));P=np.stack([x0+u*w,0*u+y,z1-v*d],-1).reshape(-1,3);e=np.minimum(np.minimum(u*w,w-u*w),np.minimum(v*d,d-v*d)).ravel();r0=nz(60);x=np.clip(neve*(.55+.9*fbm(P[:,0]*.35+r0,P[:,2]*.35,3)-.35)+.55*np.exp(-e/.45)*neve,0,1);t=TS['assi'];U=P[:,[0,2]] if verso=='z' else P[:,[2,0]]
    add(P,[0,1,0],U/t+r0,griglia(nu,nv),c,'assi',x)
    if bordo:box([(x0+x1)/2,y-sp/2-.002,(z0+z1)/2],[w,sp,d],'assi',c*.7,f='xXyzZ',sub=4)
def ringN(P,h=.98,c=BIAS,passo=1.7,pic=False):  # ringhiera di legno lungo una spezzata: pali, corrente, traversa, neve sul corrente
    P=[np.array(p,float) for p in P]
    for a,b in zip(P[:-1],P[1:]):
        L_=np.linalg.norm(b-a)
        if L_<.05:continue
        n=max(1,round(L_/passo));d=(b-a)/L_;r=math.atan2(-d[2],d[0])
        for i in range(n+1):p=a+(b-a)*i/n;box([p[0],p[1]+h/2,p[2]],[.08,h,.08],'intonaco',c,ry=r,f='xXzZ',sub=9)
        for y,s in((h,.10),(h*.52,.07)):
            m=(a+b)/2;q=[m[0],m[1]+y,m[2]];pi=math.atan2(b[1]-a[1],math.hypot(b[0]-a[0],b[2]-a[2]))
            with fr(*q,ry=r,rz=pi):box([0,0,0],[L_+.06,.045 if y==h else .07,s],'intonaco',c,f='xXyYzZ' if y==h else 'zZYy',sub=9,x=0.)
        if nz()<.75:k=max(2,round(L_/.9));tubo([a+(b-a)*t+[0,h+.03,0] for t in np.linspace(.02,.98,k+1)],[.02]+[nz(.075,.03) for _ in range(k-1)]+[.02],'neve',NEVE,5)
        if pic:
            for i in range(round(L_/.17)):p=a+(b-a)*(i+.5)/round(L_/.17);box([p[0],p[1]+.46,p[2]],[.075,.84,.02],'intonaco',c,ry=r,f='zZ',sub=9)
def scalaN(x0,x1,y0,y1,z0,p=.27,c=LEG,ring=True,neve=.6):  # gradini di legno che salgono verso -z da z0
    n=max(1,round((y1-y0)/.18));dy=(y1-y0)/n
    for i in range(n):box([(x0+x1)/2,y0+(i+1)*dy-.025,z0-(i+.5)*p],[x1-x0,.05,p+.03],'assi',c,f='xXYZ',sub=3,x=neve)
    for x in(x0,x1):
        L_=math.hypot(n*p,y1-y0);a=math.atan2(y1-y0,n*p)
        with fr(x,(y0+y1)/2-.10,z0-n*p/2,rx=a):box([0,0,0],[.06,.26,L_],'assi',c*.8,f='xXyY',sub=9)
        if ring and n>2:ringN([[x,y0,z0],[x,y1,z0-n*p]],.92,BIAS,1.9)
    return z0-n*p
def insegnaN(xc,y,w,k,z=.06):insegna(xc,y,w,k,z);tv(xc-w/2-.06,xc+w/2+.06,y+w/20+.03,y+w/20+.10,z-.04,.12,NERON,sn=.9)
V=globals().get('V') or {k:[] for k in('fumo','tele','tavoli','porte','balconi','finestre','fontane','strade','moli','sedili','lavoro','barche','insegne')}
def fila(L_,n,y,w=.95,h=1.25,sk=(),m=.9,**k):  # n finestre a passo regolare lungo un lato, saltando quelle in sk
    for i in range(n):
        if i not in sk:fin((i-(n-1)/2)*(L_-m*2)/max(1,n-1) if n>1 else 0.,y,w,h,**k)
def lato(q,w,d):return {'f':(0,d/2,0),'r':(w/2,0,math.pi/2),'b':(0,-d/2,math.pi),'l':(-w/2,0,-math.pi/2)}[q]
def corpo(w,d,h,g,tin,m='doghe',cor=BIA,y0=0.,tg='ardesia',T=.2,buchi=0.,det=2,fas=True,passo=1.7,neve=.8,ov=.38,tetto_=True,ct=None,zolle=False,ghi=True):  # scatola di legno: quattro pareti, spigoli, zoccolo e fascia bianchi, tetto
    c=col(tin) if isinstance(tin,str) else tin;c=c*nz(1.06,.94)
    for q in'frbl':
        X,Z,r=lato(q,w,d);L_=w if q in'fb' else d
        with fr(X,0,Z,ry=r):
            parete(L_,y0,h,g if q in'rl' else 0.,m,c,passo if det>1 else passo*1.8,neve)
            if det>0:
                for s in(-1,1):tv(*sorted((s*L_/2,s*(L_/2-.15))),y0,h+(.0 if q in'fb' else .1),0,.045,cor,lati=det>1);pian([s*L_/2+(0 if s<0 else 0),y0,.045] if s>0 else [-L_/2-.045,y0,.045],[.045,0,0],[0,h-y0,0],'intonaco',cor,nu=1,nv=1)
                if fas is not False:tv(-L_/2,L_/2,y0,y0+.16,0,.035,cor if fas is True else fas,lati=False)
    if tetto_:tettoN(w,d,h,g,tg,ct,ov,T=T,buchi=buchi,det=det,cor=cor,zolle=zolle,ghi=ghi)
    return c
def piede(w,d,y=0.,giu=None,m='blocchi',c=GRA,o=.05,cum=True,hc=.45,salta=''):  # basamento di granito fino al terreno e neve contro i muri
    giu=giu if giu is not None else max(.3,y-min(suoloM([a*w/2,0,b*d/2]) for a in(-1,1) for b in(-1,1))+.6);box([0,y-giu/2,0],[w+o*2,giu,d+o*2],m,c,f='xXzZY',sub=2.4)
    if cum:
        for q in'frbl':
            if q in salta:continue
            X,Z,r=lato(q,w+o*2,d+o*2);L_=(w if q in'fb' else d)+.5
            with fr(X,0,Z,ry=r):
                a,b=-L_/2,L_/2;n=max(1,round(L_/4.2))
                for i in range(n):
                    if nz()<.86:cumulo([lerp(a,b,i/n),0,0],[lerp(a,b,(i+1)/n+.04),0,0],nz(.62,.25)*hc/.45,nz(1.15,.6),lambda p:suoloM(p)-.04)
def abbN(x,z,y,w=1.7,h=1.35,g=.75,p=2.4,tin=BIA,m='doghe',c=BIA,tg='ardesia',T=.14,det=2):  # abbaino a capanna: x,z,y base del fronte; p quanto entra nel tetto
    with fr(x,y,z-p/2,ry=0):
        with fr(0,0,p/2):parete(w,-.3,h,0.,m,tin,1.6,0.,.1);fin(0,.28,.82,.95,c,det);[tv(*sorted((s*w/2,s*(w/2-.11))),-.2,h,0,.04,c) for s in(-1,1)];tri([-w/2,h,0],[w/2,h,0],[0,h+g,0],m,tin)
        for s in(-1,1):
            with fr(s*w/2,0,0,ry=s*math.pi/2):parete(p,-.3,h,0.,m,tin,2.4,0.,.1)
        with fr(0,0,0,ry=math.pi/2):tettoN(p,w,h,g,tg,None,.2,.16,T,0.,1 if det<2 else 2,c,ghi=False)
def argano(y,s=1.6,z=0.):  # trave con carrucola e gancio sotto il colmo
    box([0,y,z+s/2-.4],[.20,.24,s+.8],'assi',LEGS,sub=3,x=.0);tubo([[-.05,y-.32,z+s-.25],[.05,y-.32,z+s-.25]],.15,'ruggine',NERON*1.3,12,cap=True);rod([0,y-.12,z+s-.25],[0,y-.2,z+s-.25],.02);rod([.14,y-.32,z+s-.25],[.14,y-3.4,z+s-.25],.014,'assi',col('#b9a37a'),4);tubo([[.14,y-3.4,z+s-.25],[.14,y-3.55,z+s-.25],[.22,y-3.66,z+s-.25],[.30,y-3.56,z+s-.25]],.02,'ruggine',NERON,4);sfera([0,y+.14,z+s-.1],.14,'neve',NEVE,6,3,.5,giu=1e-6)
def portoneC(xc,y0,w,h,c,cor=BIA,det=2,aperto=0):  # portone di magazzino a due battenti
    c=col(c) if isinstance(c,str) else c
    if aperto:pian([xc-w/2,y0,.012],[w,0,0],[0,h,0],'intonaco',col('#0b0a09'),nu=1,nv=1)
    for s in(-1,1):
        a=xc-w/2 if s<0 else xc
        if aperto:
            with fr(xc+s*w/2,y0,.04,ry=s*2.1):pian([-w/2 if s>0 else 0,0,.03],[w/2,0,0],[0,h,0],'portone',c,nu=1,nv=1,uv=(0,0,1,1));pian([w/2 if s<0 else 0,0,-.03],[-w/2,0,0],[0,h,0],'portone',c*.8,nu=1,nv=1,uv=(0,0,1,1))
        else:pian([a+.01,y0,.03],[w/2-.02,0,0],[0,h,0],'portone',c,nu=1,nv=1,uv=(0,0,1,1) if s<0 else (1,0,0,1))
    for p,q in((xc-w/2-.15,xc-w/2),(xc+w/2,xc+w/2+.15)):tv(p,q,y0,y0+h,0,.06,cor)
    tv(xc-w/2-.2,xc+w/2+.2,y0+h,y0+h+.18,0,.09,cor,sn=.8)
def veranda(x0,x1,y0,h,p,c=BIA,n=4,tg='lamiera',scale=True,ring=True):  # portico davanti alla parete: pavimento, colonnine, tettuccio con neve
    w=x1-x0;xc=(x0+x1)/2;box([xc,y0-.10,p/2],[w,.2,p],'assi',LEG,f='xXYZ',sub=1.2,x=.35);X=np.linspace(x0+.1,x1-.1,n)
    for x in X:box([x,y0+h/2,p-.12],[.13,h,.13],'intonaco',c,f='xXzZ',sub=9);[rod([x,y0+h-.45,p-.12],[x+s*.42,y0+h-.05,p-.12],.035,'intonaco',c,4) for s in(-1,1)]
    box([xc,y0+h,p-.12],[w,.18,.16],'intonaco',c,sub=4);D=p+.35;g=.62;o=np.array([x0-.2,y0+h+.06,D]);a=np.array([w+.4,0,0]);b=np.array([0,g,-D]);pian(o,a,b,tg,col('#5d6468'),sub=2);pian(o+[w+.4,-.05,0],-a,b,'assi',c*.6,sub=3);pian(o-[0,.14,0],a,[0,.15,0],'intonaco',c,sub=4);[tri(*( ([q,y0+h-.08,D],[q,y0+h-.08,0],[q,y0+h+g+.06,0]) if q>xc else ([q,y0+h-.08,0],[q,y0+h-.08,D],[q,y0+h+g+.06,0]) ),'intonaco',c) for q in(x0-.2,x1+.2)];nevefalda(o,a,b,.17,max(3,round(w/1.)),4,nz(30));frangia([x0-.1,y0+h-.08,D+.02],[x1+.1,y0+h-.08,D+.02],nz(.4,.25))
    if ring:
        for i in range(n-1):
            if scale and i==(n-1)//2:continue
            ringN([[X[i],y0,p-.12],[X[i+1],y0,p-.12]],.88,c,9.,pic=True)
        for x in(X[0],X[-1]):ringN([[x,y0,0.05],[x,y0,p-.12]],.88,c,9.,pic=True)
def catasta(x,z,y,w=2.4,h=1.3,d=.55,ry=0):  # legna spaccata sotto la sua neve
    with fr(x,y,z,ry=ry):
        pian([-w/2,.08,d/2],[w,0,0],[0,h,0],'legna',G*1.5,sub=1.2);pian([w/2,.08,-d/2],[-w,0,0],[0,h,0],'legna',G*1.5,sub=1.2);[box([s*w/2,.08+h/2,0],[.10,h+.2,d+.05],'assi',LEG,f='xXzZY',sub=3) for s in(-1,1)];box([0,.04,0],[w,.08,d],'assi',LEG,f='zZ');nevefalda([-w/2-.08,h+.10,d/2+.08],[w+.16,0,0],[0,.10,-d-.16],.17,max(3,round(w/.6)),4,nz(30),0.,.02)
