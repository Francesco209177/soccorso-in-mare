"""Pezzi del paese ligure: muri a cornici dipinte, finestre con persiane alla genovese, balconi, cornicioni, tetti, comignoli, scale, botteghe.
Lo esegue porto_case.py nello stesso ambito di porto_crea.py: qui ci sono solo mattoni da costruzione, nessuna casa."""
exec(open(os.path.join(DIR_CASE,'case_fogli.py')).read(),globals())
ZC=np.random.default_rng(4711)  # dado di questo filone: gli altri non si accorgono di quanti tiri facciamo
zr=lambda a=1.,b=0.:float(ZC.uniform(min(a,b),max(a,b)));zp=lambda l:l[int(ZC.integers(len(l)))];zb=lambda p:float(ZC.random())<p
PAL=['#f3ead6','#f1efe8','#cfc6b4','#b9bdb8','#ecc9b4','#efd9a0','#d9a95a','#b4583f','#8e3b30','#a9b794','#6d8a6c','#6f7a7c','#a9693c','#b9cbd0','#8a7358','#55534e']  # le stesse, nello stesso ordine, stanno nello shader
PN=dict(crema=0,bianco=1,pietra=2,grigio=3,rosa=4,paglia=5,ocra=6,mattone=7,bordo=8,salvia=9,verde=10,lavagna=11,siena=12,cielo=13,terra=14,scuro=15)
RAME,LAV,MARMO=col('#7d5a44'),col('#7f868c'),col('#d9d3c6')
def trasf(P):A=MX[-1];return np.asarray(P,float).reshape(-1,3)@A[:3,:3].T+A[:3,3]
def uvm(P,n=(0,0,1),t=3.2):  # intonaco legato al mondo: il muro liscio e la pittura finta combaciano
    q=trasf(P);a=MX[-1][:3,:3]@np.asarray(n,float);u=q[:,2] if abs(a[0])>abs(a[2]) else q[:,0];U=np.stack([u,q[:,1]],1)/t;return U-np.floor(U.mean(0))
def pez(P,N,U,F,c,m,x=0.):  # come add, senza i vertici che nessuna faccia usa
    P=np.asarray(P,float).reshape(-1,3);F=np.asarray(F,int).reshape(-1,3)
    if not len(F):return
    u,i=np.unique(F,return_inverse=True)
    if len(u)<len(P):g=lambda a,k:np.broadcast_to(np.asarray(a,float),(len(P),k) if k else (len(P),))[u];add(P[u],g(N,3),g(U,2),i.reshape(-1,3),g(c,3),m,g(x,0))
    else:add(P,N,U,F,c,m,x)
def pw(o,a,b,m='intonaco2',c=G,x=0.,nu=1,nv=1):  # parallelogramma d'intonaco con il disegno legato al mondo
    o,a,b=np.array(o,float),np.array(a,float),np.array(b,float);u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));P=o+u.reshape(-1,1)*a+v.reshape(-1,1)*b;n=np.cross(a,b);pez(P,n,uvm(P,n,TS.get(m,3.2)),griglia(nu,nv),c,m,x(P) if callable(x) else x)
def qua(a,b,c_,d,m,c=G,uv=None,x=0.,dop=False):  # quattro punti qualunque; uv=(u0,v0,u1,v1)
    P=np.array([a,b,c_,d],float);n=np.cross(P[1]-P[0],P[3]-P[0]);t=TS.get(m,1.) if isinstance(m,str) else 1.;L=np.linalg.norm(P[1]-P[0]);H_=np.linalg.norm(P[3]-P[0]);u=uv or (0,0,L/t,H_/t);U=[[u[0],u[1]],[u[2],u[1]],[u[2],u[3]],[u[0],u[3]]];add(P,n,U,[[0,1,2],[0,2,3]],c,m,x)
    if dop:add(P,-n,U,[[0,2,1],[0,3,2]],c,m,x)
# ── foglio dei ritagli e dei cartelli
RI_M=dict(balaustra=5.2,ghisa=4.4,foglie=3.4)
def ruv(q,T=None):x0,y0,x1,y1=(T or RI)[q];return (x0+.8)/512,1-(y1-.8)/512,(x1-.8)/512,1-(y0+.8)/512
def rit(q,o,a,b,c=G,dop=True,rep=None,sp=False,x=0.):  # ritaglio col contorno: o origine, a base, b altezza; rep = metri di fascia da ripetere
    o,a,b=(np.array(v,float) for v in(o,a,b));L=np.linalg.norm(a);m='ritagli'
    if q=='ringhiera':u=[0,0,max(1,round(L)),1];m=q  # i ferri semplici stanno nel loro strato
    else:u=list(ruv(q))
    if q in RI_M:L=np.linalg.norm(a) if rep is None else rep;f=zr(1.);u[0],u[2]=f,f+L/RI_M[q]
    if sp:u[0],u[2]=u[2],u[0]
    n=np.cross(a,b);P=np.array([o,o+a,o+a+b,o+b]);U=[[u[0],u[1]],[u[2],u[1]],[u[2],u[3]],[u[0],u[3]]];add(P,n,U,[[0,1,2],[0,2,3]],c,m,x)
    if dop:add(P,-n,U,[[0,2,1],[0,3,2]],np.asarray(c)*.92,m,x)
def cart(q,o,a,b,c=G,k=None):  # cartello, targa, figura
    u=list(ruv(q,CA))
    if q=='numeri':k=int(ZC.integers(6)) if k is None else k;w=(u[2]-u[0])/6;u[0],u[2]=u[0]+k*w,u[0]+(k+1)*w
    pian(o,a,b,'cartelli',c,nu=max(1,round(np.linalg.norm(a)/2.4)),nv=1,uv=tuple(u))
def tavola(q,xc,yc,w,h,z=.05,c=G,bo='#4a3a2c',sp=.05,ry=0):  # insegna su tavola: cornice sottile e faccia dipinta
    with fr(xc,yc,z,ry=ry):
        box([0,0,-sp/2],[w+.06,h+.06,sp],'assi',col(bo),f='xXyYZ' if ry==0 else 'xXyYZz');pian_ins(q,w,h,.012,c)
        if ry:
            with fr(0,0,-sp-.012,ry=math.pi):pian_ins(q,w,h,0,c)
def pian_ins(q,w,h,z,c):
    if isinstance(q,int):pian([-w/2,-h/2,z],[w,0,0],[0,h,0],'insegne',c,nu=2,nv=1,uv=(.004,1-(q*102+100.5)/1024,.996,1-(q*102+.8)/1024))
    else:cart(q,[-w/2,-h/2,z],[w,0,0],[0,h,0],c)
# ── muri
def codice(p,x):return (np.asarray(p)*16+np.round(np.clip(x,0,1)*15))/255.  # tinta della pittura e sporco nello stesso numero
def stile(c,pal=0,verde='#2e5c44',dec='media',tel='#efeae0',h=12.,det=2,m='intonaco2',sporco=1.):
    q=zr(9.);s=dict(c=col(c) if isinstance(c,str) else np.array(c,float),pal=pal,verde=verde,dec=dec,tel=tel,h=h,det=det,m=m);s['cor']=col(PAL[pal])
    def sp(X,Y):X,Y=np.asarray(X,float),np.asarray(Y,float);n=vn(X*.9+q,Y*.35+q);return np.clip(sporco*(.95*np.exp(-np.maximum(Y,0)/.9)*(.5+.8*n)+.55*np.exp(-np.maximum(s['h']-Y,0)/.8)*n+.20*n),0,1)
    s['sp']=sp;return s
def griglia_muro(xs,ys,k,st,m,c):  # celle lisce di un muro sul piano z=0
    nu,nv=len(xs)-1,len(ys)-1;X,Y=np.meshgrid(xs,ys);P=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1);F=griglia(nu,nv)[np.repeat(k.ravel(),2)];pez(P,[0,0,1],uvm(P,t=TS.get(m,3.2)),F,sbiadi(c,P,st),m,st['sp'](P[:,0],P[:,1]))
def sbiadi(c,P,st):  # il sole e il sale schiariscono in alto, l'umido scurisce in basso
    q=np.clip(P[:,1]/max(st['h'],1.),0,1)[:,None];return c*(.90+.13*q)+.012*q
def banda(w,y0,y1,F,st,m=None,c=None,cw=0.,passo=2.6):
    """un piano di muro, largo w, da y0 a y1, coi suoi fori: F = elenco di dict(cx,hw,c0,d0,k,f) con k = riquadro dipinto (o None) e f = forma ('r' retta, 'a' arco, 'o' tondo).
    La cornice dipinta e il muro liscio stanno sullo stesso piano e si dividono le celle: niente sovrapposizioni."""
    m=m or st['m'];c=st['c'] if c is None else c;xs={-w/2,w/2};ys={y0,y1};L=w/2-cw
    if cw:xs|={-L,L}
    F=sorted(F,key=lambda f:f['cx'])
    for i,f in enumerate(F):
        a=f['cx']-F[i-1]['cx'] if i else 9.;b=F[i+1]['cx']-f['cx'] if i+1<len(F) else 9.;xs|={f['cx']-f['hw'],f['cx']+f['hw']};ys|={f['c0'],f['d0']}
        if f.get('k') is not None:f['_a']=max(-L,f['cx']-min(2*f['hw'],a/2));f['_b']=min(L,f['cx']+min(2*f['hw'],b/2));xs|={f['cx'],f['_a'],f['_b']}
    xs=sorted({round(v,4) for v in xs});ys=np.array(sorted({round(v,4) for v in ys}));r=[xs[0]]
    for u,v in zip(xs,xs[1:]):
        if v-u<.004:r[-1]=v if v==xs[-1] else r[-1];continue
        n=max(1,math.ceil((v-u)/passo-.02));r+=[u+(v-u)*(i+1)/n for i in range(n)]
    xs=np.array(r);mx,my=(xs[1:]+xs[:-1])/2,(ys[1:]+ys[:-1])/2;CX,CY=np.meshgrid(mx,my);T=np.zeros(CX.shape,int)
    if cw:T[np.abs(CX)>L]=-1
    for i,f in enumerate(F):
        if f.get('k') is not None:T[(CX>f['_a'])&(CX<f['_b'])]=i+1
    for f in F:T[(np.abs(CX-f['cx'])<f['hw'])&(CY>f['c0'])&(CY<f['d0'])]=-9
    griglia_muro(xs,ys,T==0,st,m,c)
    def dip(f):
        s=2*f['hw'];ty=lambda y:np.interp(y,[y0,f['c0'],f['d0'],y1],[max(0,CO_V0-(f['c0']-y0)/.8),CO_V0,CO_V1,CO_V1+min(CO_H-CO_V1,(y1-f['d0'])/.8)]);p=f.get('pal',st['pal'])
        def U(X,Y):return np.array([[co_u(f['k'],abs(a-f['cx'])/s),co_v(f['k'],b)] for a,b in zip(X,ty(Y))])
        return U,lambda X,Y:codice(p,.75*st['sp'](X,Y))
    for i,f in enumerate(F):
        fm=f.get('f','r')
        if f.get('k') is not None:
            U,XX=dip(f);f['_U']=(U,XX)
            for s in(-1,1):
                j=np.nonzero((mx>f['_a'])&(mx<f['_b'])&((mx-f['cx'])*s>0))[0]
                if not len(j):continue
                x_=xs[j[0]:j[-1]+2];k=(T[:,j[0]:j[-1]+1]==i+1);X,Y=np.meshgrid(x_,ys);X,Y=X.ravel(),Y.ravel();P=np.stack([X,Y,0*X],1);pez(P,[0,0,1],U(X,Y),griglia(len(x_)-1,len(ys)-1)[np.repeat(k.ravel(),2)],sbiadi(c,P,st),'dipinti',XX(X,Y))
        if fm!='r':rinfianchi(f,st,m,c)
    if cw:
        a,b=FA['cantone'];v0,v1=1-(b-1)/512,1-(a+1)/512
        for s in(-1,1):
            x_=np.array([-w/2,-L] if s<0 else [L,w/2]);X,Y=np.meshgrid(x_,ys);X,Y=X.ravel(),Y.ravel();P=np.stack([X,Y,0*X],1);yo=float(np.floor(y0/FA_M));pez(P,[0,0,1],np.stack([Y/FA_M-yo,lerp(v0,v1,(w/2-np.abs(X))/cw)],1),griglia(1,len(ys)-1),sbiadi(c,P,st),'fasce',codice(st['pal'],.8*st['sp'](X,Y)))
def rinfianchi(f,st,m,c,n=None):  # il muro fra il vano quadrato e il suo arco (o il suo tondo)
    n=n or (8 if st['det']>1 else 6);cx,hw,d0=f['cx'],f['hw'],f['d0'];r=f.get('fr',hw);q=np.linspace(math.pi,0,n+1)
    for v in((1,) if f['f']=='a' else (1,-1)):
        yt=d0 if v>0 else f['c0'];X=cx+np.cos(q)*hw;Y=yt-v*r+v*np.sin(q)*r;X[0],X[-1]=cx-hw,cx+hw;P=np.r_[np.stack([X,Y,0*X],1),np.stack([X,0*X+yt,0*X],1)];Fc=griglia(n,1);Fc=Fc if v>0 else Fc[:,::-1]
        if f.get('_U'):U,XX=f['_U'];pez(P,[0,0,1],U(P[:,0],P[:,1]),Fc,sbiadi(c,P,st),'dipinti',XX(P[:,0],P[:,1]))
        else:pez(P,[0,0,1],uvm(P,t=TS.get(m,3.2)),Fc,sbiadi(c,P,st),m,st['sp'](P[:,0],P[:,1]))
def fregio(w,y,n,st,h=None,pal=None,c=None,passo=3.):  # striscia dipinta o bugnata, ripetuta per tutta la larghezza
    a,b=FA[n];h=h or (b-a)*FA_M/512;k=max(1,math.ceil(w/passo));xs=np.linspace(-w/2,w/2,k+1);X=np.r_[xs,xs];Y=np.r_[0*xs+y,0*xs+y+h];P=np.stack([X,Y,0*X],1);c=st['c'] if c is None else c;o=zr(1.);pez(P,[0,0,1],np.stack([X/FA_M+o,np.r_[0*xs+1-(b-1)/512,0*xs+1-(a+1)/512]],1),griglia(k,1),sbiadi(c,P,st),'fasce',codice(st['pal'] if pal is None else pal,.7*st['sp'](X,Y)));return y+h
def bugnato(w,y0,y1,F,st,pal=None,c=None):  # zoccolo a finte bugne: corsi di 40 cm attorno ai vani
    a,b=FA['bugne'];h=(b-a)*FA_M/512;c=st['c'] if c is None else c;p=st['pal'] if pal is None else pal;n=max(1,round((y1-y0)/h));H_=(y1-y0)/n;xs={-w/2,w/2}
    for f in F:xs|={f['cx']-f['hw'],f['cx']+f['hw']}
    xs=sorted(xs);r=[xs[0]]
    for u,v in zip(xs,xs[1:]):k=max(1,math.ceil((v-u)/2.4-.02));r+=[u+(v-u)*(i+1)/k for i in range(k)]
    xs=np.array(r);mx=(xs[1:]+xs[:-1])/2;o=zr(1.)
    for j in range(n):
        ya=y0+j*H_;ys=np.array(sorted({ya,ya+H_,*[v for f in F for v in(f['c0'],f['d0']) if ya+.01<v<ya+H_-.01]}));my=(ys[1:]+ys[:-1])/2;CX,CY=np.meshgrid(mx,my);k=np.ones(CX.shape,bool)
        for f in F:k&=~((np.abs(CX-f['cx'])<f['hw'])&(CY>f['c0'])&(CY<f['d0']))
        X,Y=np.meshgrid(xs,ys);X,Y=X.ravel(),Y.ravel();P=np.stack([X,Y,0*X],1);v0,v1=1-(b-1)/512,1-(a+1)/512;pez(P,[0,0,1],np.stack([X/FA_M+o,lerp(v0,v1,(Y-ya)/H_)],1),griglia(len(xs)-1,len(ys)-1)[np.repeat(k.ravel(),2)],sbiadi(c,P,st),'fasce',codice(p,st['sp'](X,Y)))
    for f in F:
        if f.get('f','r')!='r':rinfianchi({**f,'_U':None},st,'intonaco2',col(PAL[p])*.92)
def modan(pl,prof,m='intonaco',c=G,y=0.,chiusa=False,passo=2.6,t=None,x=0.):
    """modanatura: profilo [(sporgenza,altezza)...] dal basso in alto, trascinato lungo la spezzata in pianta [(x,z)...]; sporge a sinistra di chi cammina verso x con il mare davanti; angoli a quarantacinque"""
    p=np.array(pl,float);n=len(p);t=t or TS.get(m,1.);seg=[(i,(i+1)%n) for i in range(n if chiusa else n-1)];d=np.array([(p[b]-p[a])/np.linalg.norm(p[b]-p[a]) for a,b in seg]);no=np.stack([-d[:,1],d[:,0]],1);M=np.zeros((n,2))
    for i in range(n):
        a=no[i-1] if (chiusa or i>0) else no[0];b=no[i%len(no)] if (chiusa or i<n-1) else no[-1];M[i]=(a+b)/(1+a@b+1e-9)
    pr=np.array(prof,float)
    for (a,b),q in zip(seg,no):
        L=np.linalg.norm(p[b]-p[a]);k=max(1,math.ceil(L/passo-.02));u=np.linspace(0,1,k+1);v=0.
        for (s0,h0),(s1,h1) in zip(pr,pr[1:]):
            l=math.hypot(s1-s0,h1-h0)
            if l<1e-5:continue
            A0,B0=p[a]+M[a]*s0,p[b]+M[b]*s0;A1,B1=p[a]+M[a]*s1,p[b]+M[b]*s1;f=lambda A,B,h:np.stack([lerp(A[0],B[0],u),0*u+y+h,lerp(A[1],B[1],u)],1);N=np.array([q[0]*(h1-h0),-(s1-s0),q[1]*(h1-h0)])/l;add(np.r_[f(A0,B0,h0),f(A1,B1,h1)],N,np.r_[np.stack([u*L/t,0*u+v/t],1),np.stack([u*L/t,0*u+(v+l)/t],1)],griglia(k,1),c,m,x);v+=l
        if not chiusa:pass
GIRO=lambda w,d,z=0.:[(-w/2,-d),(-w/2,z),(w/2,z),(w/2,-d)]  # fianco sinistro, fronte, fianco destro
P_FILO=[(0,0),(.05,.0),(.07,.05),(.07,.10),(0,.13)]
P_MARCA=[(0,0),(.05,.02),(.09,.10),(.09,.17),(0,.21)]
P_GUSCIO=[(0,0),(.05,0),(.05,.06),(.10,.16),(.22,.27),(.40,.33),(.40,.42)]
P_RICCO=[(0,0),(.05,0),(.05,.10),(.10,.14),(.10,.24),(.18,.32),(.32,.38),(.32,.46),(.38,.52),(.38,.57)]
P_LASTRA=[(0,0),(.07,0),(.07,.07),(0,.07)]
def dentelli(w,y,z,c,s=.11,p=.10,h=.12,passo=.26):  # dadi sotto il cornicione, solo sul fronte
    n=int(w/passo)
    for i in range(n):x=-w/2+(i+.5)*w/n;pian([x-s/2,y,z+p],[s,0,0],[0,h,0],'intonaco',c,nu=1,nv=1);pian([x-s/2,y,z],[0,0,p],[0,h,0],'intonaco',c,nu=1,nv=1);pian([x-s/2,y,z],[s,0,0],[0,0,p],'intonaco',c*.8,nu=1,nv=1)
# ── fori: spallette, vetri, persiane, davanzali
def foro(cx,hw,c0,d0,k=None,f='r',**o):return dict(cx=cx,hw=hw,c0=c0,d0=d0,k=k,f=f,**o)
def spallette(f,p,c,m='intonaco2',sotto=True,n=8):
    a,b,c0,d0=f['cx']-f['hw'],f['cx']+f['hw'],f['c0'],f['d0'];fm=f.get('f','r');r=f.get('fr',f['hw'])
    if fm=='o':
        q=np.linspace(0,2*math.pi,2*n+1);X,Y=f['cx']+np.cos(q)*f['hw'],(c0+d0)/2+np.sin(q)*(d0-c0)/2;P=np.r_[np.stack([X,Y,0*X],1),np.stack([X,Y,0*X-p],1)];N=np.stack([-np.cos(q),-np.sin(q),0*q],1);add(P,np.r_[N,N],np.r_[np.stack([q*.2,0*q],1),np.stack([q*.2,0*q+p/3],1)],griglia(2*n,1),c,m);return
    yt=d0-(r if fm=='a' else 0);pw([a,c0,0],[0,0,-p],[0,yt-c0,0],m,c);pw([b,c0,-p],[0,0,p],[0,yt-c0,0],m,c)
    if fm=='a':q=np.linspace(math.pi,0,n+1);X,Y=f['cx']+np.cos(q)*f['hw'],yt+np.sin(q)*r;P=np.r_[np.stack([X,Y,0*X-p],1),np.stack([X,Y,0*X],1)];N=np.stack([-np.cos(q),-np.sin(q),0*q],1);add(P,np.r_[N,N],np.r_[np.stack([q*.2,0*q],1),np.stack([q*.2,0*q+p/3],1)],griglia(n,1),c,m)
    else:pw([a,d0,-p],[0,0,p],[b-a,0,0],m,c)
    if sotto:pw([a,c0,0],[0,0,-p],[b-a,0,0],m,c)
def vetrata(a,b,y0,y1,z,tipo=0,tel='#e9e4d8',spenta=False):  # il numero della stanza decide se e come e' accesa
    pian([a,y0,z],[b-a,0,0],[0,y1-y0,0],VETRO,col(tel),nu=1,nv=1,uv=(tipo*2,0,tipo*2+1,1),x=zr(.02,.98))
def battente(x,y0,y1,w,ang,verde,z=.045,det=2,lum=0.,giu=0.):
    """mezza persiana col cardine in x, larga |w| nel verso di w, girata di ang; giu = quanto e' ribaltata in fuori la meta' bassa (alla genovese); lum = luce dietro le stecche"""
    a,b=(0,w) if w>0 else (w,0);c=col(verde) if isinstance(verde,str) else verde;H_=y1-y0;X=.5+.5*lum if lum else 0.
    def foglio(ya,yb,v0,v1,q=0.):
        with fr(0,yb,0,rx=-q):
            h=yb-ya;pian([a,-h,.02],[b-a,0,0],[0,h,0],'persiana',c,nu=1,nv=1,uv=(0,v0,1,v1),x=X)
            if det>1 or q or abs(ang)>.3:pian([b,-h,-.015],[a-b,0,0],[0,h,0],'persiana',c*.85,nu=1,nv=1,uv=(1,v0,0,v1))
            if det>1:
                for q_,s in((b,1),(a,-1)):pian([q_,-h,.02 if s>0 else -.015],[0,0,-.035*s],[0,h,0],'intonaco',c*.8,nu=1,nv=1)
                pian([a,0,.02],[b-a,0,0],[0,0,-.035],'intonaco',c*.8,nu=1,nv=1)
    with fr(x,y0,z,ry=ang):
        if giu:ym=H_*.475;foglio(ym,H_,.475,1.);foglio(0,ym,0,.475,giu)
        else:foglio(0,H_,0,1)
STATI=['aperta']*9+['chiusa']*5+['ribalta']*4+['mezza']*3+['una']*2+['accosta']*2+['nuda']
def persiane(f,st,stato=None,posto=9.):  # posto = muro libero a fianco del vano
    a,b,y0,y1,hw,det=f['cx']-f['hw'],f['cx']+f['hw'],f['c0']+.01,f['d0']-.01,f['hw'],st['det'];s=stato or zp(STATI);v=col(st['verde'])*zr(1.12,.88);B=battente
    if posto<hw*1.02 and s in('aperta','una'):s=zp(['ribalta','chiusa','mezza','chiusa'])
    lum=zr(.9,.3) if zb(.42) else 0.
    if s=='aperta':B(a,y0,y1,-hw,zr(.12,.01),v,.03,det);B(b,y0,y1,hw,-zr(.12,.01),v,.03,det)
    elif s=='chiusa':B(a,y0,y1,hw,0,v,-.05,det if det<2 else 1,lum);B(b,y0,y1,-hw,0,v,-.05,det if det<2 else 1,lum)
    elif s=='ribalta':g=zr(.75,.35);B(a,y0,y1,hw,0,v,-.03,det,lum,g if zb(.85) else 0);B(b,y0,y1,-hw,0,v,-.03,det,lum,g*zr(1.1,.6) if zb(.75) else 0)
    elif s=='mezza':B(a,y0,y1,hw,-zr(1.9,1.1),v,.0,det);B(b,y0,y1,-hw,zr(1.9,1.),v,.0,det)
    elif s=='accosta':B(a,y0,y1,hw,-zr(.5,.2),v,.0,det);B(b,y0,y1,-hw,zr(.45,.15),v,.0,det)
    elif s=='una':q=zb(.5);B(a,y0,y1,-hw if q else hw,zr(.1) if q else 0,v,.03 if q else -.05,det);B(b,y0,y1,-hw if q else hw,0 if q else -zr(.1),v,-.05 if q else .03,det)
    return s
def davanzale(f,det=2,c=None,p=.12,z=0.):
    w=2*f['hw']+.22;c=zp([LAV,MARMO,col('#c3bcae')]) if c is None else c;box([f['cx'],f['c0']-.03,z+p/2-.03],[w,.06,p+.06],'cemento',c,f='xXyYZ' if det>1 else 'YZ',sub=9)
def gerani(cx,y,w,z=.1,det=2,c=None):  # cassetta di gerani: terracotta e fiori a ritaglio
    box([cx,y+.08,z],[w,.16,.18],'intonaco2',col(c or zp(['#a8593a','#b5673f','#7c8a76','#d9d2c2'])),f='xXYZ' if det>1 else 'YZ',sub=9);h=w*.5 if w<1.2 else .55;t=G*zr(1.25,.95)
    rit('gerani',[cx-w*.56,y+.06,z+.10],[w*1.12,0,0],[0,h*.92,.07],t,dop=False);rit('gerani',[cx-w*.52,y+.10,z-.02],[w*1.04,0,.03],[0,h,-.03],t*.85,dop=False,sp=True)
    if det>1:rit('gerani',[cx-w*.5,y+.16,z+.09],[w,0,.02],[0,-h*.62,.10],t*.9,dop=False,sp=zb(.5))
def finestr(f,st,stato=None,p=.22,posto=9.,fiori=None,tipo=0,sill=True):
    """finestra completa dentro il suo foro"""
    det=st['det'];cs=(st['cor'] if f.get('k') is not None else st['c'])*.93;spallette(f,p,cs,sotto=det>1);a,b=f['cx']-f['hw'],f['cx']+f['hw'];vetrata(a,b,f['c0'],f['d0'],-p+.02,tipo,st['tel'])
    pf=f.get('pf');s=None
    if f.get('f','r')=='r' and stato!='mai':s=persiane(f,st,stato,posto)
    if sill and not pf:davanzale(f,det)
    if not pf and s!='ribalta' and (fiori if fiori is not None else zb(.16 if det>1 else .07)):gerani(f['cx'],f['c0'],2*f['hw']*zr(1.05,.8),.10,det)
    return s
def inferriata(f,z=-.06,c=None):rit('grata',[f['cx']-f['hw'],f['c0'],z],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0],col(c or '#2a2c2d'),dop=False)
def zanzariera(f,p=.16):q=zr(.9,.3);a,b=f['cx']-f['hw']+.03,f['cx']+f['hw']-.03;y=lerp(f['d0'],f['c0'],q);pian([a,y,-p],[b-a,0,0],[0,f['d0']-y,0],'tessuto',col('#4a4f50'),nu=1,nv=1);box([f['cx'],f['d0']-.05,-p+.02],[b-a,.10,.08],'intonaco',col('#d8d4c8'),f='yZ')
def tapparella_tenda(f,z,c,p=.95):  # tenda da sole a caduta
    a,b=f['cx']-f['hw']-.2,f['cx']+f['hw']+.2;y=f['d0']+.12;n=max(3,round((b-a)/.3))
    for i in range(n):
        u,v=lerp(a,b,i/n),lerp(a,b,(i+1)/n);k=col(c if i%2 else '#efe9da');qua([u,y-p*.75,z+p],[v,y-p*.75,z+p],[v,y,z],[u,y,z],'tessuto',k);qua([u,y,z-.01],[v,y,z-.01],[v,y-p*.75,z+p-.01],[u,y-p*.75,z+p-.01],'tessuto',k*.6);pian([u,y-p*.75-.16,z+p],[v-u,0,0],[0,.16,0],'tessuto',k,nu=1,nv=1)
def tenda_arco(xc,hw,y,c,p=1.55,g=.72):  # tenda a righe tesa davanti a un arco del portico, con la balza a festoni
    c1=col(c);c2=col('#efe6d2');n=max(6,round(2*hw/.34));n+=1-n%2;w=(2*hw+.5)/n;x0=xc-hw-.25;v=np.array([0,-g,p]);y1,z1=y-g,p+.05
    for i in range(n):
        k=c1 if i%2==0 else c2;a=x0+i*w;pian([a,y1,z1],[w,0,0],-v,'tessuto',k,nu=1,nv=1,x=.12);pian([a,y,.05],[w,0,0],v,'tessuto',k*.62,nu=1,nv=1);P=np.array([[a,y1,z1],[a,y1-.20,z1+.01],[a+w*.25,y1-.27,z1+.01],[a+w*.75,y1-.27,z1+.01],[a+w,y1-.20,z1+.01],[a+w,y1,z1]]);F=[[0,1,2],[0,2,3],[0,3,4],[0,4,5]];add(P,[0,0,1],P[:,:2],F,k,'tessuto',.1);add(P,[0,0,-1],P[:,:2],[q[::-1] for q in F],k*.6,'tessuto')
    for s in(-1,1):xx=xc+s*(hw+.25);P=np.array([[xx,y,.05],[xx,y1,z1],[xx,y1,.05]]);add(P,[1,0,0],P[:,[2,1]],[[0,1,2]],c1*.8,'tessuto');add(P,[-1,0,0],P[:,[2,1]],[[0,2,1]],c1*.8,'tessuto')
    rod([x0,y+.03,.07],[x0+n*w,y+.03,.07],.05,'intonaco',col('#d9d2c2'),5)
def finta(f,st):  # finta finestra: persiane chiuse dipinte sul muro, fra le vere
    v=col(st['verde'])*.95;a,b=f['cx']-f['hw'],f['cx']+f['hw']
    for u0,u1 in((a,f['cx']),(f['cx'],b)):pian([u0,f['c0'],0],[u1-u0,0,0],[0,f['d0']-f['c0'],0],'persiana',v,nu=1,nv=1,uv=(0,0,1,1),x=.3)
def murata(f,st,p=.10):  # finestra murata: vano tamponato, intonaco di un altro impasto
    spallette(f,p,st['c']*.85,sotto=False);pw([f['cx']-f['hw'],f['c0'],-p],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0],'scrostato',lerp(st['c'],col('#cbbda4'),.45),.35);davanzale(f,1)
# ── balconi, parapetti, ringhiere
def mensola(x,y,p=.55,h=.42,s=.14,c=MARMO,det=2):  # mensola a voluta, vista di fianco
    if det<2:box([x,y-h*.5,p*.4],[s,h,p*.8],'cemento',c*.9,f='xXyZ',sub=9);return
    Q=[(0,-h),(p*.20,-h*.94),(p*.36,-h*.62),(p*.62,-h*.36),(p,-h*.24),(p,0),(0,0)];n=len(Q)
    for s_ in(-1,1):P=np.array([[x+s_*s/2,y+b,a] for a,b in Q]);F=np.array([[0,i,i+1] for i in range(1,n-1)]);add(P,[s_,0,0],P[:,[2,1]],F if s_<0 else F[:,::-1],c,'cemento')
    for (a0,b0),(a1,b1) in zip(Q[:5],Q[1:6]):pian([x-s/2,y+b0,a0],[s,0,0],[0,b1-b0,a1-a0],'cemento',c*.95,nu=1,nv=1)
def ferro_(a,b,y,h=1.,tipo='ghisa',c=None):  # ringhiera a ritaglio fra due punti in pianta
    c=col('#23292b') if c is None else c;a,b=np.array([a[0],y,a[1]],float),np.array([b[0],y,b[1]],float);L=np.linalg.norm(b-a);n=max(1,round(L/2.4))
    for i in range(n):rit(tipo,a+(b-a)*i/n,(b-a)/n,[0,h,0],c)
def balcone_(cx,hw,y,st,p=.95,tipo='ghisa',mens=None,c=MARMO,fiori=True):
    det=st['det'];w=2*hw;pl=[(cx-hw,0),(cx-hw,p),(cx+hw,p),(cx+hw,0)]
    if det>1:modan(pl,[(-.03,-.16),(-.03,-.10),(.03,-.07),(.03,0),(-.05,0)],'cemento',c,y)
    else:box([cx,y-.08,p/2],[w,.16,p],'cemento',c,f='xXZ',sub=9)
    pian([cx-hw,y,p],[w,0,0],[0,0,-p],'lastre',c*.8,sub=2.);pian([cx-hw,y-.16,0],[w,0,0],[0,0,p],'cemento',c*.75,sub=2.)
    n=mens or max(2,round(w/1.3)+1)
    for i in range(n):mensola(cx-hw+.22+(w-.44)*i/(n-1),y-.15,p*.72,.42,.15,c,det)
    e=.05
    if tipo=='balaustra':
        k=c*1.02;z=p-.12
        for a,b in(((cx-hw+.08,0),(cx-hw+.08,z)),((cx-hw+.08,z),(cx+hw-.08,z)),((cx+hw-.08,z),(cx+hw-.08,0))):A,B=np.array([a[0],y,a[1]]),np.array([b[0],y,b[1]]);rit('balaustra',A,B-A,[0,.86,0],k)
        modan([(cx-hw+.0,0),(cx-hw+.0,p-.04),(cx+hw-.0,p-.04),(cx+hw-.0,0)],[(0,.80),(.03,.83),(.03,.92),(-.2,.92),(-.2,.80)],'cemento',c,y)
        for s in(-1,1):box([cx+s*(hw-.09),y+.43,z],[.2,.86,.2],'cemento',c,f='xXzZ',sub=9)
    else:
        for a,b in(((cx-hw+e,0),(cx-hw+e,p-e)),((cx-hw+e,p-e),(cx+hw-e,p-e)),((cx+hw-e,p-e),(cx+hw-e,0))):ferro_(a,b,y,1.,tipo)
        if det>1:
            r=col('#23292b');tubo([[cx-hw+e,y+1.,0],[cx-hw+e,y+1.,p-e],[cx+hw-e,y+1.,p-e],[cx+hw-e,y+1.,0]],.022,'ruggine',r,4)
    if fiori and det>1:
        for i in range(int(ZC.integers(0,4))):vaso([zr(cx-hw+.25,cx+hw-.25),y,p-.26],zr(1.15,.8),zb(.6))
        if zb(.35):gerani(cx+zr(hw*.4,-hw*.4),y+.80,zr(1.3,.8),p+.10,det)
def parapetto_(pl,y,h=.95,tipo='muro',c=None,st=None,sp=.22,passo=2.6,m='intonaco2'):  # lungo una spezzata in pianta
    c=col('#d8c8a6') if c is None else c;k=MARMO
    if tipo=='muro':modan(pl,[(0,0),(0,h),(.05,h),(.05,h+.08),(-sp-.05,h+.08),(-sp-.05,h),(-sp,h),(-sp,0)],m,c,y,passo=passo);return
    p=np.array(pl,float)
    for a,b in zip(p,p[1:]):
        L=np.linalg.norm(b-a);n=max(1,round(L/2.7));d=(b-a)/n;q=np.array([d[1],-d[0]])/np.linalg.norm(d)*.12
        for i in range(n):
            A=a+d*i+q
            if tipo=='balaustra':rit('balaustra',[A[0],y,A[1]],[d[0],0,d[1]],[0,h-.06,0],k,rep=L/n)
            else:rit(tipo,[A[0],y,A[1]],[d[0],0,d[1]],[0,h,0],col('#23292b'))
            if tipo=='balaustra':box([A[0],y+h/2,A[1]],[.26,h,.26],'cemento',k,f='xXzZ',sub=9)
        if tipo=='balaustra':A=a+d*n+q;box([A[0],y+h/2,A[1]],[.26,h,.26],'cemento',k,f='xXzZ',sub=9)
    if tipo=='balaustra':modan(pl,[(.02,h-.08),(.02,h+.04),(-.26,h+.04),(-.26,h-.08),(.02,h-.08)],'cemento',k,y,passo=passo)
# ── tetti
TEGOLE=[('coppi','#d8b79a',.74),('coppi','#cfa98c',.66),('coppi','#e0c4a0',.80),('coppi2','#e2c3a8',.88),('ardesia','#b9bcc4',.60),('ardesia','#aeb6ba',.70),('ardesia','#c2bdc0',.54)]
def teg(i=None):m,c,k=TEGOLE[i] if i is not None else zp(TEGOLE);return m,col(c,k)
def falda(o,a,b,tg,nu,nv,x=0.):  # una falda con coppi piu' chiari, piu' scuri e licheni
    m,c=tg;o,a,b=(np.array(v,float) for v in(o,a,b));u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));u,v=u.ravel(),v.ravel();P=o+u[:,None]*a+v[:,None]*b;q=trasf(P);n=vn(q[:,0]*.55+3,q[:,2]*.55+q[:,1]*.4);l=ss(.62,.85,vn(q[:,0]*.9+9,q[:,2]*.8));t=TS[m];U=np.stack([u*np.linalg.norm(a)/t+zr(3.),v*np.linalg.norm(b)/t],1);add(P,np.cross(a,b),U,griglia(nu,nv),c*(.78+.42*n)[:,None]*(1-l[:,None]*.35)+l[:,None]*col('#a9a27c')*.10,m,x)
def gronda(a,b,r=.075,c=None):tubo([a,b],r,'ruggine',RAME if c is None else c,6)
def pluviale(x,y0,y1,z=.09,c=None,det=2):
    c=RAME*zr(1.15,.85) if c is None else c;tubo([[x,y1,z+.30],[x,y1-.22,z+.22],[x,y1-.5,z],[x,y0+1.9,z]],.048,'ruggine',c,5);tubo([[x,y0+1.9,z],[x,y0+.15,z]],.056,'ruggine',col('#5b5550'),5)
    if det>1:
        for y in np.arange(y0+1.9,y1-.8,2.7):box([x,y,z-.02],[.15,.05,.10],'ruggine',col('#5b5550'),f='xXyYZ',sub=9)
def tetto_due(w,d,y,st,tg,pend=.40,ov=.5,sl=.18,det=2,lati=(1,1)):
    """due falde, colmo parallelo al fronte. Rende yt(x,z)"""
    D=d/2;h=D*pend;e=ov*pend;nu=max(1,round(w/(1.7 if det>1 else 3.4)));nv=3 if det>1 else 2;W=w+2*sl;m,c=tg;s_=.10
    falda([-W/2,y-e,ov],[W,0,0],[0,h+e,-D-ov],tg,nu,nv);falda([W/2,y-e,-d-ov*.6],[-W,0,0],[0,h+e*.6,D+ov*.6],tg,max(1,nu//2),1)
    pian([-W/2,y-e-s_,ov],[W,0,0],[0,s_,0],'cemento',c*.8+.04,nu=nu,nv=1);pian([-W/2,y-e-s_,0],[W,0,0],[0,0,ov],'intonaco2',st['cor']*.85,nu=nu,nv=1)
    for s in(-1,1):
        x=s*W/2;xx=s*w/2;A,B,C=[xx,y-.02,0],[xx,y-.02,-d],[xx,y+h,-D]
        P=np.array([A,B,C] if s>0 else [B,A,C]);pez(P,[s,0,0],uvm(P,(s,0,0)),[[0,1,2]],st['c']*.98,st['m'],.15)
        for a,b in(([x,y-e,ov],[x,y+h,-D]),([x,y+h,-D],[x,y-e*.6,-d-ov*.6])):A,B=np.array(a),np.array(b);A,B=(A,B) if s>0 else (B,A);pian(A-[0,s_,0],B-A,[0,s_,0],'cemento',c*.8+.04,nu=1 if det<2 else 2,nv=1)
    tubo([[-W/2,y+h,-D],[W/2,y+h,-D]],.12,m if m!='ardesia' else 'cemento',c*.92,5 if det<2 else 6);gronda([-W/2,y-e-.05,ov+.06],[W/2,y-e-.05,ov+.06])
    return lambda x_,z_:y+h-abs(z_+D)*pend
def tetto_capanna(w,d,y,st,tg,pend=.45,ov=.35,sl=.40,det=2,punta=None):
    """colmo perpendicolare al mare: il timpano e' in facciata"""
    W=w/2;h=W*pend;e=sl*pend;m,c=tg;nu=max(2,round(d/(2.2 if det>1 else 4)));nv=3 if det>1 else 2;s_=.10
    for s in(-1,1):
        o=[s*(W+sl),y-e,ov] if s>0 else [-(W+sl),y-e,-d-.2];falda(o,[0,0,-(d+ov+.2)*s],[-s*(W+sl),h+e,0],tg,nu,nv)
        A,B=np.array([-(W+sl),y-e,ov]),np.array([0,y+h,ov]);A,B=(A,B) if s<0 else (np.array([0,y+h,ov]),np.array([W+sl,y-e,ov]));pian(A-[0,s_*1.3,0],B-A,[0,s_*1.3,0],'cemento',c*.8+.04,nu=2,nv=1)
        a=np.array([-(W+sl),y-e-s_*1.3,ov]);b=np.array([0,y+h-s_*1.3,ov]);a,b=(a,b) if s<0 else (b*1.,np.array([W+sl,y-e-s_*1.3,ov]));pian(a-[0,0,ov],b-a,[0,0,ov],'intonaco2',st['cor']*.8,nu=2,nv=1)
        x=s*(W+sl);pian([x,y-e-s_,ov if s>0 else -d],[0,0,-(d+ov)*s],[0,s_,0],'cemento',c*.8+.04,nu=nu,nv=1);gronda([x+s*.05,y-e-.06,ov],[x+s*.05,y-e-.06,-d])
    tubo([[0,y+h,ov],[0,y+h,-d-.2]],.12,m if m!='ardesia' else 'cemento',c*.92,6)
    for z,s in((0,1),(-d,-1)):
        P=np.array([[-W,y-.02,z],[W,y-.02,z],[0,y+h,z]]);P=P if s>0 else P[[1,0,2]]
        if s>0 and punta:punta(h)
        else:pez(P,[0,0,s],uvm(P,(0,0,s)),[[0,1,2]],st['c']*1.0,st['m'],.15)
    return lambda x_,z_:y+h-abs(x_)*pend
def tetto_pad(w,d,y,st,tg,pend=.42,ov=.5,det=2):
    m,c=tg;W,D=w/2+ov,d/2+ov;q=min(W,D);h=(q-0)*pend;e=ov*pend;y0=y-e;r=W-q;rz=D-q;zc=-d/2;s_=.10;C=[np.array(v,float) for v in((-W,y0,zc+D),(W,y0,zc+D),(W,y0,zc-D),(-W,y0,zc-D))];T=[np.array([-r,y0+h,zc+rz]),np.array([r,y0+h,zc+rz]),np.array([r,y0+h,zc-rz]),np.array([-r,y0+h,zc-rz])]
    for i in range(4):
        a,b,t1,t0=C[i],C[(i+1)%4],T[(i+1)%4],T[i];nu=max(2,round(np.linalg.norm(b-a)/(1.8 if det>1 else 3.6)));nv=3 if det>1 else 2;u,v=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));u,v=u.ravel()[:,None],v.ravel()[:,None];P=(a*(1-u)+b*u)*(1-v)+(t0*(1-u)+t1*u)*v;N=np.cross(b-a,(t0+t1)/2-(a+b)/2);t=TS[m];g=(b-a)/np.linalg.norm(b-a);U=np.stack([(P-a)@g/t,(v[:,0])*math.hypot(q,h)/t],1);k=trasf(P);n=vn(k[:,0]*.55+3,k[:,2]*.55+k[:,1]*.4)
        add(P,N,U,griglia(nu,nv),c*(.78+.42*n)[:,None],m);pian(a-[0,s_,0],b-a,[0,s_,0],'cemento',c*.8+.04,nu=nu,nv=1);tubo([a,t0],.10,m if m!='ardesia' else 'cemento',c*.9,5)
        
        if i!=2:gronda(a-[0,.06,0],b-[0,.06,0])
    P=np.array([[-W,y0-s_,zc-D],[W,y0-s_,zc-D],[W,y0-s_,zc+D],[-W,y0-s_,zc+D]]);add(P,[0,-1,0],P[:,[0,2]]/3.2,[[0,1,2],[0,2,3]],st['cor']*.8,'intonaco2')
    if max(r,rz)>.2:tubo([T[0] if r>=rz else T[0],T[1] if r>=rz else T[3]],.12,m if m!='ardesia' else 'cemento',c*.92,6)
    return lambda x_,z_:y0+min(W-abs(x_),D-abs(z_-zc))*pend
def tetto_falda(w,d,y,st,tg,pend=.30,ov=.5,sl=.12,det=2):  # una falda sola che scende verso il mare
    W=w+2*sl;e=ov*pend;h=d*pend;m,c=tg;nu=max(1,round(w/(1.7 if det>1 else 3.4)));s_=.10;falda([-W/2,y-e,ov],[W,0,0],[0,h+e,-d-ov],tg,nu,3);pian([-W/2,y-e-s_,ov],[W,0,0],[0,s_,0],'cemento',c*.8+.04,nu=nu,nv=1);pian([-W/2,y-e-s_,0],[W,0,0],[0,0,ov],'intonaco2',st['cor']*.85,nu=nu,nv=1);gronda([-W/2,y-e-.05,ov+.06],[W/2,y-e-.05,ov+.06])
    for s in(-1,1):
        x=s*w/2;P=np.array([[x,y-.02,0],[x,y-.02,-d],[x,y+h,-d]]);P=P if s>0 else P[[1,0,2]];pez(P,[s,0,0],uvm(P,(s,0,0)),[[0,1,2]],st['c']*.98,st['m'],.15);x=s*W/2;A,B=np.array([x,y-e,ov]),np.array([x,y+h,-d]);A,B=(A,B) if s>0 else (B,A);pian(A-[0,s_,0],B-A,[0,s_,0],'cemento',c*.8+.04,nu=2,nv=1)
    with fr(0,0,-d,ry=math.pi):pw([-w/2,y-.02,0],[w,0,0],[0,h,0],st['m'],st['c'])
    return lambda x_,z_:y-z_*pend
def terrazza_(w,d,y,st,tipo='muro',retro=True,c=None):  # tetto piano praticabile
    pian([-w/2,y+.02,0],[w,0,0],[0,0,-d],zp(['lastre','mattoni','cemento']),(col('#c79a7c')*.75 if c is None else c),sub=2.6);pl=GIRO(w,d) if not retro else [(-w/2,-d),(-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d)];parapetto_(pl,y,.95,tipo,st['c']*1.02 if tipo=='muro' else None,st);return lambda x_,z_:y
# ── comignoli: sei fogge
NERO=col('#0d0c0b')
def comignolo(x,z,y,t,tipo=None,s=1.,det=2):
    """canna da y a t (cima del cappello)"""
    tipo=int(ZC.integers(6)) if tipo is None else tipo;c=col(zp(['#cbb497','#d8c5a4','#c9a284','#bfae96','#d3b48c']));ml=col(zp(['#b56a4c','#a8604a','#8d857a']));a,b=.62*s,.5*s;f='xXzZ'
    with fr(x,0,z,ry=0):
        if tipo==0:  # lastra su quattro mattoni
            box([0,(y+t-.42)/2,0],[a,t-.42-y,b],'intonaco2',c,f=f,sub=3);box([0,t-.38,0],[a+.16,.09,b+.16],'cemento',LAV,sub=9)
            for q in(-1,1):box([q*(a/2-.08),t-.20,0],[.12,.27,b*.9],'mattoni',ml,f=f,sub=9)
            box([0,t-.03,0],[a+.24,.07,b+.24],'cemento',LAV*.9,sub=9)
        elif tipo==1:  # ad archetti, con tettuccio di coppi
            box([0,(y+t-.85)/2,0],[a,t-.85-y,b],'intonaco2',c,f=f,sub=3);modan([(-a/2,b/2),(a/2,b/2),(a/2,-b/2),(-a/2,-b/2)],P_LASTRA,'cemento',c*1.05,t-.88,chiusa=True)
            for q in(-1,0,1):box([q*(a/2-.06),t-.62,0],[.11,.42,b*.96],'mattoni',ml,f=f,sub=9)
            box([0,t-.62,0],[a*.8,.42,b*.7],'intonaco',NERO,f='zZ',sub=9);box([0,t-.38,0],[a+.12,.10,b+.12],'mattoni',ml,sub=9)
            for q in(-1,1):A=np.array([q*(a/2+.14),t-.32,b/2+.12]);pian(A if q>0 else A-[0,0,b+.24],[0,0,-(b+.24)*q],[-q*(a/2+.14),.30,0],'coppi',col('#d8b79a',.8),nu=1,nv=1)
            for q in(-1,1):P=np.array([[-a/2-.1,t-.32,q*(b/2+.06)],[a/2+.1,t-.32,q*(b/2+.06)],[0,t-.05,q*(b/2+.06)]]);add(P,[0,0,q],P[:,:2],[[0,1,2]] if q>0 else [[0,2,1]],c,'intonaco2')
        elif tipo==2:  # due lastre d'ardesia a capanna
            box([0,(y+t-.5)/2,0],[a,t-.5-y,b],'intonaco2',c,f=f,sub=3);box([0,t-.46,0],[a+.12,.07,b+.12],'cemento',LAV,sub=9)
            for q in(-1,1):box([q*(a/2-.10),t-.26,0],[.72*s,.05,b+.16],'ardesia',col('#b9bcc4',.6),rz=-q*.95,sub=9)
            box([0,t-.36,0],[a*.5,.2,b*.8],'intonaco',NERO,f='zZ',sub=9)
        elif tipo==3:  # canna tonda col cappello a cono
            m=RAME*zr(1.2,.9) if zb(.5) else col('#8b8f90');tubo([[0,y,0],[0,t-.40,0]],.17*s,'ruggine',m,8);tubo([[0,t-.42,0],[0,t-.36,0]],[.21*s,.21*s],'ruggine',m,8)
            for i in range(3):q=i*2.09;rod([math.cos(q)*.15*s,t-.4,math.sin(q)*.15*s],[math.cos(q)*.15*s,t-.2,math.sin(q)*.15*s],.012,n=3)
            tubo([[0,t-.22,0],[0,t,0]],[.32*s,.02],'ruggine',m,8);disco([0,t-.215,0],.32*s,'ruggine',m*.5,8,-1)
        elif tipo==4:  # largo, con le teste di terracotta
            w=a*1.75;box([0,(y+t-.45)/2,0],[w,t-.45-y,b],'intonaco2',c,f=f,sub=3);modan([(-w/2,b/2),(w/2,b/2),(w/2,-b/2),(-w/2,-b/2)],P_MARCA,'intonaco2',c*1.05,t-.68,chiusa=True);pian([-w/2,t-.45,b/2],[w,0,0],[0,0,-b],'cemento',LAV,nu=1,nv=1)
            for q in(-.33,0,.33) if s>.9 else (-.25,.25):tubo([[q*w,t-.47,0],[q*w,t-.12,0],[q*w,t-.08,0],[q*w,t,0]],[.13,.10,.13,.13],'intonaco2',col('#b5633c'),7);disco([q*w,t-.03,0],.11,'intonaco',NERO,7)
        else:  # torretta con feritoie e piramide
            box([0,(y+t-.75)/2,0],[a*.92,t-.75-y,a*.92],'intonaco2',c,f=f,sub=3);q=[(-a/2,a/2),(a/2,a/2),(a/2,-a/2),(-a/2,-a/2)];modan(q,[(-.03,0),(.05,.08),(.05,.52),(.10,.56),(.10,.62)],'intonaco2',c*1.06,t-.98,chiusa=True)
            for i in range(4):
                with fr(0,0,0,ry=i*math.pi/2):
                    for k in(-.14,.14):pian([k*s-.055,t-.86,a/2+.056],[.11,0,0],[0,.36,0],'intonaco',NERO,nu=1,nv=1)
                    P=np.array([[-a/2-.12,t-.36,a/2+.12],[a/2+.12,t-.36,a/2+.12],[0,t,0]]);add(P,[0,.8,.6],P[:,:2],[[0,1,2]],col('#b9bcc4',.6) if tipo==5 and s<1 else col('#d8b79a',.8),'ardesia' if s<1 else 'coppi')
def abbaino_(x,z,yt,tg,st,tipo=0,w=1.35,h=1.35,fuori=.0):  # yt(x,z) = tetto; abbaino a capanna, a falda, o tondo
    y=yt(x,z)-.12;hw=.36;m,c=tg;D=h+.9
    with fr(x,y,z+fuori):
        s2={**st,'det':1};f=foro(0,hw,.38,.38+.92,None)
        with fr(0,0,0):banda(w,0,h,[f],{**st,'h':h,'sp':lambda X,Y:.2+0*np.asarray(X,float)});finestr(f,s2,zp(['nuda','aperta','nuda','chiusa']) if w>1.5 else 'nuda',p=.12,fiori=False)
        L=D/.42
        for s in(-1,1):P=np.array([[s*w/2,h,0],[s*w/2,-.1,0],[s*w/2,h,-L]]);pez(P,[s,0,0],uvm(P,(s,0,0)),[[0,2,1]] if s<0 else [[0,1,2]],st['c'],st['m'],.2)
        if tipo==0:
            P=np.array([[-w/2,h,0],[w/2,h,0],[0,h+.42,0]]);pez(P,[0,0,1],uvm(P),[[0,1,2]],st['c'],st['m'],.2)
            for s in(-1,1):A=np.array([s*(w/2+.16),h-.10,.18]);falda(A if s>0 else A-[0,0,L+.5],[0,0,-(L+.5)*s],[-s*(w/2+.16),.54,0],tg,1,1);pian([-(w/2+.16),h-.18,.18] if s<0 else [0,h+.36,.18],[(w/2+.16),.54*(-s),0],[0,.08,0],'cemento',c*.8+.04,nu=1,nv=1)
        else:falda([-w/2-.14,h+.02,.24],[w+.28,0,0],[0,.30,-2.2],tg,1,1);pian([-w/2-.14,h-.06,.24],[w+.28,0,0],[0,.08,0],'cemento',c*.8+.04,nu=1,nv=1)
def lucernario(x,z,yt,pend,w=.7,l=1.):
    y=yt(x,z)+.05;c=col('#6d7376');n=np.array([0,1,pend])/math.hypot(1,pend);b=np.array([0,pend,-1])/math.hypot(1,pend)*l;o=np.array([x-w/2,y,z]);pian(o+n*.07,[w,0,0],b,VETRO,col('#d8dadb'),nu=1,nv=1,uv=(0,0,1,1),x=zr(.02,.98))
    pian(o-n*.05,[w,0,0],n*.12,'ruggine',c,nu=1,nv=1);pian(o-n*.05+b,[0,0,0]-b,n*.12,'ruggine',c,nu=1,nv=1);pian(o-n*.05+[w,0,0],b,n*.12,'ruggine',c,nu=1,nv=1)
def pergola(x0,x1,z0,z1,y,h=2.3,foglie=1.,c=None):  # pali, correnti e vite: z0 davanti (verso il mare)
    c=col('#9a8468') if c is None else c;nx=max(1,round((x1-x0)/2.4))
    for i in range(nx+1):
        x=lerp(x0,x1,i/nx)
        for z in(z0,z1):rod([x,y,z],[x,y+h,z],.05,'assi',c,4)
        rod([x,y+h+.05,z0+.25],[x,y+h+.05,z1-.2],.045,'assi',c,4)
    for z in(z0,(z0+z1)/2,z1):rod([x0-.25,y+h,z],[x1+.25,y+h,z],.045,'assi',c,4)
    if not foglie:return
    W=x1-x0+.5;D=z0-z1+.5;tipo=zp(['vite','vite','vite','rada','canne','telo','glicine']) if foglie>=1 else 'vite'
    if tipo in('canne','telo'):  # stuoia di canne o teli tesi fra i correnti
        n=max(2,round(W/1.7));tinte=[col('#cdb583')]*3 if tipo=='canne' else [col(q) for q in zp([['#e6dcc4','#e6dcc4'],['#c98a5a','#e6dcc4'],['#d9c08a','#d9c08a'],['#7f9a9a','#e6dcc4']])]
        for i in range(n):
            a,b=x0-.25+W*i/n+.03,x0-.25+W*(i+1)/n-.03
            if tipo=='canne' and zb(.12):continue
            q=[np.array([[a,y+h+.09-s_,z],[b,y+h+.09-s_,z]]) for z,s_ in((z0+.25,.02),((3*z0+z1)/4,.02 if tipo=='canne' else .16),((z0+z1)/2,.0),((z0+3*z1)/4,.02 if tipo=='canne' else .15),(z1-.25,.0))];P=np.concatenate(q);U=P[:,[0,2]]/(.9 if tipo=='canne' else 2.);F=griglia(1,4)[:,::-1] if False else griglia(1,4);m='assi' if tipo=='canne' else 'tessuto';c1=tinte[i%len(tinte)]*zr(1.08,.9)
            f=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]);F=F if f[1]>0 else F[:,::-1];add(P,[0,1,0],U,F,c1,m,.15);add(P,[0,-1,0],U,F[:,::-1],c1*.8,m,.1)
        if zb(.6):rit('foglie',[x0-.25,y+h-.40,z0+.2],[zr(W*.6,1.2),0,0],[0,.62,-.04],G*zr(1.,.7))
        return
    g=(G*np.array([1.05,.85,1.35]) if tipo=='glicine' else G*np.array([1.,1.,.85]))*zr(1.0,.66);vu=.42 if tipo=='rada' else .14
    for z,e in((z0+.18,1),((z0+z1)/2,.5),(z1,.6)):  # tralci: tratti di lunghezza e fitto diversi, che pendono dai correnti
        q=x0-.3
        while q<x1+.2:
            l=min(zr(2.2,.8),x1+.35-q)
            if l<.3:break
            if not zb(vu):k=zr(1.05,.40)*e;rit('foglie',[q,y+h+.16-k+zr(.06,-.06),z+zr(.12,-.05)],[l,zr(.10,-.10),zr(.12,-.12)],[0,k,-.06],g*zr(1.12,.85))
            q+=l*zr(1.,.85)
    for x in(x0-.2,x1+.2):
        q=z0+.2
        while q>z1+.2:l=min(zr(2.,.9),q-z1);k=zr(.85,.4);zb(vu) or rit('foglie',[x+zr(.06,-.06),y+h+.14-k,q],[0,zr(.1,-.1),-l],[0,k,0],g*zr(1.1,.85));q-=l
    n=max(2,round(D/.8));k=max(1,round(W/2.6))
    for i in range(n):
        z=lerp(z0+.25,z1-.2,(i+.5)/n)
        for j in range(k):
            if zb(vu*1.4):continue
            rit_v([x0-.25+W*j/k+zr(.1,-.2),y+h+.06+zr(.16,0),z+.5],[W/k*zr(1.12,.9),zr(.12,-.12),zr(.1,-.1)],[0,zr(.16,-.10),-1.05],g*zr(1.15,.8),zr(.5,.36))
    if zb(.45):rit('foglie',[x0-.1,y+.1,z0+.05],[.9,0,.1],[0,h*.98,0],g*.9)  # il ceppo che sale al palo
def rit_v(o,a,b,c,q):  # solo la parte fitta della fascia di foglie, per coprire in piano
    u=list(ruv('foglie'));L=np.linalg.norm(a);f=zr(1.);u0,u1=f,f+L/RI_M['foglie'];v1=u[3];v0=v1-(u[3]-u[1])*q;o,a,b=(np.array(k,float) for k in(o,a,b));P=np.array([o,o+a,o+a+b,o+b]);n=np.cross(a,b);U=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]];add(P,n,U,[[0,1,2],[0,2,3]],c,'ritagli');add(P,-n,U,[[0,2,1],[0,3,2]],c*.7,'ritagli')
def altana_(xc,zc,w,d,y,st,tg=None,h=2.4,muri=False):  # loggetta sul tetto: quattro pilastri e un tettuccio
    c=st['c']*1.02
    for sx in(-1,1):
        for sz in(-1,1):box([xc+sx*(w/2-.13),y+h/2,zc+sz*(d/2-.13)],[.26,h,.26],'intonaco2',c,f='xXzZ',sub=9)
    pian([xc-w/2,y+.02,zc+d/2],[w,0,0],[0,0,-d],'mattoni',col('#c79a7c')*.8,sub=2.6)
    with fr(xc,0,zc+d/2):
        modan([(-w/2,-d),(-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d)],P_MARCA,'intonaco2',st['cor'],y+h-.12);parapetto_([(-w/2,-d),(-w/2,0),(w/2,0),(w/2,-d),(-w/2,-d)],y,.9,zp(['ghisa','balaustra','muro']),c,st);return tetto_pad(w,d,y+h+.08,st,tg or teg(),.45,.28,1)
def torrino(xc,zc,w,d,y,h,st,tg,porta_=True):  # casotto della scala sul terrazzo
    s={**st,'h':h,'det':1}
    for i in range(4):
        a,b=(w,d) if i%2==0 else (d,w)
        with fr(xc,y,zc,ry=i*math.pi/2):
            with fr(0,0,b/2):
                F=[foro(0 if a<2.4 else -.4,.42,.02,2.05)] if i==0 and porta_ else [foro(0,.35,1.,1.8)] if i in(1,3) else [];banda(a,0,h,F,s)
                if i==0 and porta_:f=F[0];spallette(f,.16,s['c'],sotto=False);pian([f['cx']-.42,0,-.14],[.84,0,0],[0,2.05,0],'portone',col(st['verde'])*1.1,nu=1,nv=1,uv=(.06,0,.48,1))
                elif F:finestr(F[0],s,'nuda',p=.14,fiori=False)
    with fr(xc,0,zc+d/2):return tetto_falda(w,d,y+h,st,tg,.22,.25,.15,1)
def panni_(x0,x1,y,z):panni(x0,x1,y,z)
# ── pianterreno: mostre di pietra, portoni, botteghe, fondaci
def mostra(f,c,l=.16,sp=.07,n=8,m='cemento',chiave=False,base=True):  # cornice di pietra attorno a un vano (retto o ad arco)
    a,b,c0,d0=f['cx']-f['hw'],f['cx']+f['hw'],f['c0'],f['d0'];ar=f.get('f','r')=='a';r=f.get('fr',f['hw']);yt=d0-(r if ar else 0)
    for s,x in((-1,a),(1,b)):
        box([x+s*l/2,(c0+yt)/2,sp/2],[l,yt-c0,sp],m,c,f='xXZ',sub=9)
        if base:box([x+s*l/2,c0+.14,sp/2+.02],[l+.05,.28,sp+.05],m,c*.94,f='xXYZ',sub=9)
    if ar:
        q=np.linspace(math.pi,0,n+1);C,S_=np.cos(q),np.sin(q);I=np.stack([f['cx']+C*f['hw'],yt+S_*r,0*q+sp],1);O=np.stack([f['cx']+C*(f['hw']+l),yt+S_*(r+l),0*q+sp],1);add(np.r_[I,O],[0,0,1],np.r_[np.stack([q*.3,0*q],1),np.stack([q*.3,0*q+l/3],1)],griglia(n,1),c,m);N=np.stack([C,S_,0*q],1);add(np.r_[O,O-[0,0,sp]],np.r_[N,N],np.r_[np.stack([q*.3,0*q],1),np.stack([q*.3,0*q+.03],1)],griglia(n,1),c,m)
        if chiave:box([f['cx'],yt+r+l*.5,sp*.8],[.24,l+.22,sp*1.7],m,c*1.04,f='xXyYZ',sub=9)
    else:
        box([(a+b)/2,d0+l/2,sp/2],[b-a+2*l,l,sp],m,c,f='xXyYZ',sub=9)
        if chiave:box([f['cx'],d0+l*.5,sp*.8],[.22,l+.12,sp*1.7],m,c*1.04,f='xXyYZ',sub=9)
def portone_(f,st,p=.32,c=None,pietra=None,sopra=True,numero=True):
    """portone di casa: soglia, ante, sopraluce con la rosta, numero, campanelli, cassetta"""
    c=col(c or zp(['#5a3a22','#2f4a3c','#6b2f22','#3a2a1e','#30465a','#7a5a34']));k=col(zp(['#cfc8b8','#b9b2a4','#8f9498'])) if pietra is None else pietra;a,b,d0=f['cx']-f['hw'],f['cx']+f['hw'],f['d0'];ar=f.get('f')=='a';spallette(f,p,k*.95,'cemento',False);h=min(2.25,d0-(f['hw'] if ar else .0)-(.45 if sopra and not ar else 0));h=max(h,1.95)
    pian([a,f['c0'],-p+.02],[b-a,0,0],[0,h-f['c0'],0],'portone',c*1.15,nu=1,nv=1,uv=(0,0,1,1))
    if d0-h>.12:box([f['cx'],h+.04,-p+.06],[b-a,.09,.10],'assi',c*.9,f='yYZ',sub=9);vetrata(a,b,h+.08,d0,-p+.02,0,'#3a2d22');rit('grata',[a,h+.08,-p+.07],[b-a,0,0],[0,d0-h-.08,0],col('#22272a'),dop=False)
    mostra(f,k,.15 if ar else .16,.07,chiave=zb(.4))
    if st['det']>1:
        box([f['cx'],f['c0']+.06,.16],[b-a+.40,.13,.46],'lastre',k*.9,f='xXYZ',sub=9);x=b+.42
        if numero:cart('numeri',[x-.11,2.05,.015],[.22,0,0],[0,.26,0])
        if zb(.6):cart('campanelli' if zb(.6) else 'citofono',[x-.08,1.32,.02],[.16,0,0],[0,.26,0])
        if zb(.55):box([x+.02,1.02,.07],[.26,.34,.14],'intonaco',col('#8f2a22'),f='xXyY',sub=9);cart('lettere',[x-.11,.85,.142],[.26,0,0],[0,.34,0])
def bottega_(f,st,k='vetrina',ins=None,tenda_=None,leg=None,p=.34):
    """bottega: k = vetrina, porta (vetrina e porta), serranda, bar (aperta)"""
    leg=col(leg or zp(['#4a3222','#23463c','#6a2a22','#2c4a66','#7a5a34','#3c3f42','#8a7a4a']));a,b,d0=f['cx']-f['hw'],f['cx']+f['hw'],f['d0'];ar=f.get('f')=='a';k_=col('#c3bcae');spallette(f,p,k_,'cemento',False);z=-p+.04;w=b-a;pian([a,.02,0],[w,0,0],[0,0,-p],'lastre',k_*.8,nu=1,nv=1)
    if k=='serranda':pian([a,0,z],[w,0,0],[0,d0,0],'serranda',col(zp(['#8a9294','#6f7f86','#8b7f6a','#5d7a72','#7a8a94'])),nu=1,nv=1)
    else:
        yb=.62 if k!='bar' else .12;x=lerp(a,b,.62) if zb(.5) else None;x=x or lerp(a,b,.38);L_,R_=((a,x),(x,b)) if x>f['cx'] else ((x,b),(a,x))
        if w<1.9 or k=='vetrina':vetrata(a,b,yb,d0,z,1,'#2b2119');box([f['cx'],yb/2,z+.03],[w,yb,.09],'assi',leg,f='YZ',sub=9)
        else:
            vetrata(*L_,yb,d0,z,1,'#2b2119');box([sum(L_)/2,yb/2,z+.03],[L_[1]-L_[0],yb,.09],'assi',leg,f='YZ',sub=9);vetrata(*R_,.24,2.2,z,1,'#2b2119');vetrata(*R_,2.24,d0,z,0,'#2b2119');box([sum(R_)/2,.12,z+.03],[R_[1]-R_[0],.24,.09],'assi',leg,f='YZ',sub=9);box([x,d0/2,z+.05],[.10,d0,.10],'assi',leg,f='xXZ',sub=9);box([sum(R_)/2,2.22,z+.05],[R_[1]-R_[0],.10,.10],'assi',leg,f='yYZ',sub=9)
        for s,q in((-1,a),(1,b)):box([q-s*.05,(d0-(f['hw'] if ar else 0))/2,z+.05],[.10,d0-(f['hw'] if ar else 0),.10],'assi',leg,f='xXZ',sub=9)
        if not ar:box([f['cx'],d0-.05,z+.05],[w,.10,.10],'assi',leg,f='yZ',sub=9)
    if ins is not None:
        w_=min(2*f['hw']+.5,4.6);r=ins if isinstance(ins,int) else CA[ins];h=w_*(.1 if isinstance(ins,int) else (r[3]-r[1])/(r[2]-r[0]));h=min(h,.62);w_=min(w_,h/(.1 if isinstance(ins,int) else (r[3]-r[1])/(r[2]-r[0])));tavola(ins,f['cx'],d0+.20+h/2,w_,h,.09)
    if tenda_:
        c1=col(tenda_);y=d0+.16;x0,x1=a-.25,b+.25;n=max(4,round((x1-x0)/.38));p_=1.35;dy=.50
        for i in range(n):
            u,v=lerp(x0,x1,i/n),lerp(x0,x1,(i+1)/n);c=c1 if i%2 else col('#efe9da');qua([u,y-dy,p_],[v,y-dy,p_],[v,y,.02],[u,y,.02],'tessuto',c);qua([u,y,.0],[v,y,.0],[v,y-dy,p_-.02],[u,y-dy,p_-.02],'tessuto',c*.62);pian([u,y-dy-.2,p_],[v-u,0,0],[0,.2,0],'tessuto',c,nu=1,nv=1);pian([v,y-dy-.2,p_-.004],[u-v,0,0],[0,.2,0],'tessuto',c*.6,nu=1,nv=1)
def stanza(f,p,c,y=0.,pav='lastre',alta=None,m='intonaco2',lum=.0):  # vano profondo vero, con pavimento, pareti e soffitto: fondaci, androni, portici
    a,b=f['cx']-f['hw'],f['cx']+f['hw'];h=alta or f['d0'];e=.25;pw([a-e,y,-p],[b-a+2*e,0,0],[0,h+e-y,0],m,c);pw([a-e,y,-.3],[0,0,-p+.3],[0,h+e-y,0],m,c*.9);pw([b+e,y,-p],[0,0,p-.3],[0,h+e-y,0],m,c*.9);pian([a-e,y+.02,0],[b-a+2*e,0,0],[0,0,-p],pav,col('#a89f90')*.8,sub=2.);pw([a-e,h+e,-p],[b-a+2*e,0,0],[0,0,p-.3],m,c*.8)
    if lum:lampada([f['cx'],h-.5,-p*.45],lum);sfera([f['cx'],h-.35,-p*.45],.07,LAMPA,col([1,.74,.42]),6,4);rod([f['cx'],h-.3,-p*.45],[f['cx'],h+e,-p*.45],.01,n=3)
# ── scale, muri, strade
def gradini(x0,x1,y0,z0,n,al,pe,m='lastre',c=None,cr_=None):  # salgono verso -z, partendo da z0
    c=col('#b7ab98')*.72 if c is None else c;i=np.arange(n);w=x1-x0;t=TS.get(m,1.);P=[];U=[];N=[]
    for k,(dy0,dy1,dz0,dz1,nn) in enumerate(((0,al,0,0,[0,0,1]),(al,al,0,-pe,[0,1,0]))):
        A=np.stack([0*i+x0,y0+i*al+dy0,z0-i*pe+dz0],1);B=A+[w,0,0];C_=np.stack([0*i+x1,y0+i*al+dy1,z0-i*pe+dz1],1);D=C_-[w,0,0];P.append(np.stack([A,B,C_,D],1).reshape(-1,3));N.append(np.tile(nn,(4*n,1)));q=(i*.37)%1;l=(al if k==0 else pe)/t;U.append(np.stack([np.stack([q,q],1),np.stack([q+w/t,q],1),np.stack([q+w/t,q+l],1),np.stack([q,q+l],1)],1).reshape(-1,2))
    F=np.concatenate([np.stack([np.stack([4*i+o,4*i+1+o,4*i+2+o],1),np.stack([4*i+o,4*i+2+o,4*i+3+o],1)],1).reshape(-1,3) for o in(0,4*n)]);cc=np.r_[np.broadcast_to(c*.78,(4*n,3)),np.broadcast_to(c*1.15,(4*n,3))]*(1+.12*np.sin(np.r_[np.repeat(i,4),np.repeat(i,4)]*2.4))[:,None];add(np.concatenate(P),np.concatenate(N),np.concatenate(U),F,cc,m,.25)
def creuza_(x0,x1,y0,z0,n,al,pe):  # gradoni di ciottoli con la guida di mattoni in mezzo
    i=np.arange(n);w=x1-x0;u0,v0,u1,v1=ruv('creuza',SU);c=G*.86;P,U,F,N=[],[],[],[]
    for k in range(n):
        y,z=y0+k*al,z0-k*pe;P+=[[x0,y+al,z],[x1,y+al,z],[x1,y+al+.02,z-pe],[x0,y+al+.02,z-pe]];q=k*pe/4.;U+=[[q,v0],[q,v1],[q+pe/4.,v1],[q+pe/4.,v0]];b=4*k;F+=[[b,b+1,b+2],[b,b+2,b+3]];N+=[[0,1,0]]*4
    add(P,N,U,F,c,'suoli',.0);A=np.stack([0*i+x0,y0+i*al,z0-i*pe],1);P=np.stack([A,A+[w,0,0],A+[w,al,0],A+[0,al,0]],1).reshape(-1,3);add(P,[0,0,1],np.tile([[0,0],[w/2.4,0],[w/2.4,.1],[0,.1]],(n,1)),np.stack([np.stack([4*i,4*i+1,4*i+2],1),np.stack([4*i,4*i+2,4*i+3],1)],1).reshape(-1,3),col('#a79c88')*.7,'lastre',.3)
def muraglia(w,y0,y1,fori=(),m='pietra',c=None,st=None,cima=True,sp=.4,passo=2.2,contr=0):
    """muro di sostegno diritto nel piano z=0, con archi ciechi o vani, contrafforti e cimasa"""
    c=col('#a99d88')*zr(1.04,.94) if c is None else c;st=st or stile(c,2,h=y1-y0,m=m,sporco=1.2);st={**st,'c':c,'m':m,'h':y1,'sp':(lambda X,Y,q=zr(9.):np.clip(.75*vn(np.asarray(X)*.8+q,np.asarray(Y)*.3)+.4*np.exp(-np.maximum(np.asarray(Y)-y0,0)/1.5)-.05,0,1))}
    ys=np.arange(y0,y1-.6,1.9).tolist()[1:];F=[dict(f) for f in fori];b=[y0]+[v for v in ys if not any(f['c0']-.3<v<f['d0']+.3 for f in F)]+[y1]
    for a,e in zip(b,b[1:]):banda(w,a,e,[f for f in F if a-.01<=f['c0'] and f['d0']<=e+.01],st,m,c,passo=passo)
    for f in F:
        q=f.get('p',.35);spallette(f,q,c*.8,m,f['c0']>y0+.05)
        if f.get('dentro')=='porta':
            pian([f['cx']-f['hw'],f['c0'],-q+.02],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0],'portone',col(zp(['#5a3a22','#2f4a3c','#6b2f22','#3f5a6a']))*1.1,nu=1,nv=1,uv=(0,0,1,1))
        elif f.get('dentro')!='vuoto':pw([f['cx']-f['hw'],f['c0'],-q],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0],'blocchi',c*.7,.5)
        if f.get('ghiera',1) and st['det']>1:mostra(f,c*1.12,.22,.05,m='blocchi',base=False)
    for i in range(contr):x=-w/2+(i+.5)*w/contr;quadr([x-.45,y0,.95],[x+.45,y0,.95],[x+.35,y1-.7,.18],[x-.35,y1-.7,.18],m,c*.95,sub=2.4);[quadr(*([x+s*.45,y0,0],[x+s*.45,y0,.95],[x+s*.35,y1-.7,.18],[x+s*.35,y1-.7,0])[::1] if s<0 else ([x+.45,y0,.95],[x+.45,y0,0],[x+.35,y1-.7,0],[x+.35,y1-.7,.18]),m,c*.9,sub=2.6) for s in(-1,1)];quadr([x-.35,y1-.7,.18],[x+.35,y1-.7,.18],[x+.35,y1-.45,0],[x-.35,y1-.45,0],m,c)
    if cima:box([0,y1+.05,-sp/2+.05],[w,.12,sp+.12],'cemento',c*1.15,f='xXYZ',sub=2.6)
def fanale(p,ry=0,k=.6,s=1.,c=None):  # lanterna a braccio, leggera: vicoli e facciate in alto
    c=col('#1f2628') if c is None else c
    with fr(*p,ry=ry,s=s):
        rod([0,.10,0],[0,.10,.55],.016,c=c,n=3);rod([0,-.22,0],[0,.10,.40],.012,c=c,n=3);tubo([[0,-.30,.55],[0,.02,.55]],[.07,.13],LAMPA,col([1,.72,.40]),4);tubo([[0,.02,.55],[0,.14,.55]],[.17,.03],'ruggine',c,4);lampada([0,-.15,.62],k)
def lampioncino(x,y,z,h=2.6,k=.75,ry=0.):  # palo con lanterna per creuze e terrazze
    c=col('#23292b')
    with fr(x,y,z,ry=ry):tubo([[0,0,0],[0,.5,0],[0,.52,0],[0,h,0]],[.07,.06,.035,.028],'ruggine',c,5);tubo([[0,h,0],[0,h+.34,0]],[.08,.15],LAMPA,col([1,.72,.40]),4);tubo([[0,h+.34,0],[0,h+.50,0]],[.20,.03],'ruggine',c,4);lampada([0,h+.1,0],k)
def cavo(a,b,g=.35,r=.011,n=6,c=NERO*2):t=np.linspace(0,1,n+1)[:,None];P=np.array(a,float)*(1-t)+np.array(b,float)*t;P[:,1]-=g*4*(t*(1-t))[:,0];tubo(P,r,'ruggine',c,3)
def edicola(xc,y,z=.0,s=1.,lum=True):  # Madonnina in facciata: nicchia, tettuccio, lume, fiori
    with fr(xc,y,z,s=s):
        box([0,.5,.05],[.86,1.16,.10],'cemento',MARMO,f='xXyYZ',sub=9);cart('madonna',[-.34,.02,.112],[.68,0,0],[0,.97,0]);box([0,-.10,.13],[.98,.08,.26],'cemento',MARMO,f='xXyYZ',sub=9)
        for q in(-1,1):A=np.array([q*.60,1.06,.28]);pian(A if q>0 else [A[0],A[1],-.02],[0,0,-.30*q],[-q*.60,.26,0],'ardesia',col('#b9bcc4',.7),nu=1,nv=1)
        P=np.array([[-.55,1.08,.20],[.55,1.08,.20],[0,1.31,.20]]);add(P,[0,0,1],P[:,:2],[[0,1,2]],MARMO,'cemento');rit('gerani',[-.40,-.08,.22],[.80,0,0],[0,.26,.04],G*1.1,dop=False)
    if lum:lampada([xc,y+.75*s,z+.55],.28);sfera([xc-.36*s,y+.34*s,z+.18],.035,LAMPA,col([1,.45,.2]),5,3)
def climatizzatore(x,y,z=.0):
    with fr(x,y,z):box([0,.28,.18],[.78,.55,.30],'intonaco',col('#d9dad4'),f='xXyYZ',sub=9);cart('sfiato',[-.30,.08,.333],[.42,0,0],[0,.42,0],G*1.2);[box([s*.28,-.03,.16],[.04,.06,.34],'ruggine',col('#6b6f70'),f='xXyZ',sub=9) for s in(-1,1)]
def agave(x,y,z,s=1.,q='agave'):  # tre sagome incrociate
    h=(100/84 if q=='agave' else 100/84)*s;v=G*zr(1.1,.85)
    for i in range(3):a=i*1.047+zr(.5);d=np.array([math.cos(a),0,math.sin(a)])*s;rit(q,np.array([x,y-.05,z])-d/2,d,[0,h,0],v)
def cascata(x,y,z,w=1.5,h=2.2,c=None,ry=0.):  # bouganville che scende da un muro: y e' in alto
    with fr(x,y,z,ry=ry):rit('cascata',[-w/2,-h,.10],[w,0,0],[0,h+.15,.12],G*zr(1.15,.85) if c is None else c);rit('cascata',[-w*.42,-h*.75,.24],[w*.8,0,0],[0,h*.86,-.06],G*zr(1.05,.8) if c is None else c,dop=False,sp=True)
VERDI_ED=G*np.array([.45,.95,.40])
def orto(x0,x1,y,z0,z1,tipo=0):  # filari d'orto su un ripiano
    pian([x0,y+.02,z0],[x1-x0,0,0],[0,0,z1-z0],'terra',col('#8a6f54')*.75,sub=2.4);n=max(1,int(abs(z1-z0)/.8))
    for i in range(n):
        z=lerp(z0,z1,(i+.5)/n);h=zr(.75,.35)
        if tipo==0:rit('gerani',[x0+.2,y,z],[min(x1-x0-.4,zr(6,3)),0,0],[0,h,0],G*np.array([.55,.8,.45])*zr(1.2,.8))
        else:rit('foglie',[x0+.2,y+zr(1.1,.7),z],[x1-x0-.4,0,0],[0,.6,0],G*zr(1.1,.8));[rod([q,y,z],[q,y+1.7,z],.03,'assi',col('#8a7a5e'),3) for q in np.arange(x0+.3,x1,2.2)]
def baracca(x,y,z,ry=0.):  # capanno per gli attrezzi
    with fr(x,y,z,ry=ry):
        w,d,h=2.6,2.2,2.1;c=col(zp(['#9a8870','#7f8f86','#a89a80']));box([0,h/2,-d/2],[w,h,d],'assi',c,f='xXzZ',sub=3);pian([-.55,0,.03],[.9,0,0],[0,1.8,0],'portone',col('#6a5238'),nu=1,nv=1,uv=(.06,0,.48,1));pian([-w/2-.2,h-.05,.35],[w+.4,0,0],[0,.45,-d-.6],'ruggine',col('#a9785a'),nu=2,nv=1);pian([-w/2-.2,h-.10,.35],[w+.4,0,0],[0,.05,0],'ruggine',col('#7a5a48'),nu=1,nv=1)
