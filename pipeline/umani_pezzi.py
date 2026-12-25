"""Cappelli, cuffie, colli e sciarpe costruiti sulle misure vere della testa (letto da umani.py, in metri). Riempie X[nome]=(V,F,UV,osso)."""
VP=u.metri(VB[np.unique(u.F)]);oc_=u.metri(np.array([u.osso['eye.L'][0],u.osso['eye.R'][0]])).mean(0);T_=VP[(VP[:,1]>oc_[1]-.03)];ce=np.array([0,oc_[1]+.032,(T_[:,2].max()+T_[:,2].min())/2]);D_=T_-ce;rd=np.linalg.norm(D_,axis=1);D_/=rd[:,None]
sm=lambda a,b,t:(lambda q:q*q*(3-2*q))(np.clip((t-a)/(b-a),0,1));wr=lambda az:np.abs(((az+math.pi)%(2*math.pi))-math.pi)
def anello(A,uv=None,u1=1.,rib=0):  # A (na,m,3) chiuso in tondo -> maglia con la cucitura delle uv; rib=1 gira le facce
    na,m=A.shape[:2];V=np.concatenate([A.reshape(-1,3),A[0]]);t=np.linspace(0,1,m) if uv is None else uv;Uv=np.array([[i/na*u1,t[j]] for i in range(na+1) for j in range(m)]);F=np.array([[i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1] for i in range(na) for j in range(m-1)]);return V,(F[:,::-1] if rib else F),Uv
def calotta(tagli,na=72,nt=30,piena=1):  # raggio della testa dal taglio alla cima, lisciato; tagli = altezze a [0,.7,1.45,2.2,pi]
    yc=lambda az:np.interp(wr(az),[0,.7,1.45,2.2,math.pi],tagli);R=np.zeros((na,nt+1));D=np.zeros((na,nt+1,3))
    for i in range(na):
        az=2*math.pi*i/na;e0=math.atan2(yc(az)+oc_[1]-ce[1],.095)
        for j in range(nt+1):el=e0+(math.pi/2-e0)*j/nt;d=np.array([math.sin(az)*math.cos(el),math.sin(el),math.cos(az)*math.cos(el)]);k=D_@d;m=k>math.cos(.16);R[i,j]=(rd[m]*k[m]).max() if m.any() else .11;D[i,j]=d
    for _ in range(4):R=(np.roll(R,1,0)+2*R+np.roll(R,-1,0))/4;R[:,1:-1]=(R[:,:-2]+2*R[:,1:-1]+R[:,2:])/4
    t=np.linspace(0,1,nt+1)[None];w=sm(.50,.88,t);kk=int(nt*.55);R=R*(1-w)+(R[:,kk].mean()+.004*w)*w;return R,D,t,yc
def spoglia(yc,dp=.012,dc=.010):  # sotto il cappello niente pelle e niente capelli
    def sotto(V_,d):q=u.metri(V_)-[0,oc_[1],ce[2]];az=np.arctan2(q[:,0],q[:,2]);return q[:,1]>yc(az)+d
    for k,d in(('pelle',dp),('capelli',dc)):
        if k not in P:continue
        m=P[k];h=(m.W[:,OSSA.index('testa')]>.5)&sotto(m.V,d);v=~h[m.F].all(1);m.F,m.FU=m.F[v],m.FU[v]
        if k=='capelli':  # sotto il bordo i capelli si schiacciano sulla testa
            Q=u.metri(m.V)-ce;r=np.linalg.norm(Q,axis=1);dr=Q/np.maximum(r[:,None],1e-9);s=np.where((m.W[:,OSSA.index('testa')]>.5)&sotto(m.V,-.030))[0]
            for i in s:
                q=D_@dr[i];z=q>math.cos(.12);rs=(rd[z]*q[z]).max() if z.any() else r[i];l=rs+.0035
                if r[i]>l:m.V[i]=m.V[i]+dr[i]*(l-r[i])/u.k
def doppia(V,F,Uv,sp=.0022):  # stoffa con due facce
    a,b,c,d=(V[F[:,i]] for i in range(4));n=np.cross(c-a,d-b);N=np.zeros_like(V);[np.add.at(N,F[:,i],n) for i in range(4)];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12);return np.concatenate([V,V-N*sp]),np.concatenate([F,F[:,::-1]+len(V)]),np.concatenate([Uv,Uv])
TIN=lambda k:np.array([(k%8+.5)/8,(k//8+.5)/8]);SW_=lambda V,k:np.tile(TIN(k),(len(V),1))  # campioni di colore pieno nel foglio degli accessori
ACC=[]
if C.get('berretto'):  # lana a coste col risvolto; alto: berrettone da cuoco
    na,nt=72,30;R_1,D1,t,yc=calotta([.047,.040,.022,-.002,-.012],na,nt);al=C['berretto'].get('alto',0) if isinstance(C['berretto'],dict) else 0;ri=np.clip((.27-t)/.03,0,1)*np.clip((t+.004)/.02,0,1)
    fu=.0075+.0058*ri+.010*np.clip((t-.45)/.5,0,1)**1.5+.0012*np.sin(np.arange(na)*2*math.pi/na*3+1)[:,None]*np.clip((t-.3)/.3,0,1)*np.clip((1-t)/.3,0,1);A=D1*(R_1+fu)[...,None];A[:,:,2]-=.012*np.clip((t-.4)/.6,0,1)
    if al:  # la stoffa sale dritta e poi si affloscia da un lato
        A[:,:,1]+=al*sm(.16,.72,t);g=1+.16*sm(.25,.62,t)*sm(1.0,.80,t);A[:,:,0]*=g;A[:,:,2]*=g;az=np.arange(na)*2*math.pi/na;pi_=1+.022*np.sin(az*11)[:,None]*sm(.28,.5,t)*sm(1.02,.75,t);A[:,:,0]=A[:,:,0]*pi_+.010*sm(.4,1,t);A[:,:,2]*=pi_
    bo=A[:,:1]*np.array([.955,1,.955]);bo[...,1]=A[:,:1,1]+.006;A=np.concatenate([bo,A],1)+ce;V,F,Uv=anello(A,np.r_[0,np.linspace(0,1,nt+1)]);X['berretto']=(V,F,Uv,'testa')
    if not(isinstance(C['berretto'],dict) and C['berretto'].get('opz')):spoglia(yc)
if C.get('falda'):  # cappello da pioggia: cupola di tela e falda, larga dietro
    na,nt=72,22;R_1,D1,t,yc=calotta([.052,.047,.036,.022,.016],na,nt);A=D1*(R_1+.0105+.006*sm(.3,.9,t))[...,None];az=np.arange(na)*2*math.pi/na;q=wr(az);la=np.interp(q,[0,.8,1.6,2.4,math.pi],[.050,.052,.062,.090,.108]);sl=np.interp(q,[0,.8,1.6,2.4,math.pi],[.30,.38,.55,.85,.95]);B0=A[:,0];fuo=np.stack([np.sin(az),np.zeros(na),np.cos(az)],1);nb=8;br=[]
    for j in range(nb,0,-1):s=j/nb;br.append(B0+fuo*(la*s)[:,None]*np.array([1,0,1])-np.array([0,1,0])*(la*s*sl*(.75+.25*s)+.0025*np.sin(az*5+1)*s)[:,None])
    A=np.concatenate([np.stack(br,1),A],1)+ce;V,F,Uv=anello(A,np.r_[np.linspace(0,.26,nb,endpoint=False),np.linspace(.26,1,nt+1)]);X['berretto']=(*doppia(V,F,Uv),'testa');spoglia(yc)
if C.get('visiera'):  # berretto da marinaio: fascia, cupola morbida, visiera
    na,nt=72,26;R_1,D1,t,yc=calotta([.050,.044,.026,.004,-.004],na,nt);az=np.arange(na)*2*math.pi/na;fu=.0080+.0165*sm(.20,.42,t)*sm(1.05,.55,t)+.0014*np.sin(az*8)[:,None]*sm(.25,.45,t)*sm(.95,.6,t);A=D1*(R_1+fu)[...,None];A[:,:,1]-=.012*sm(.55,1,t);A[:,:,2]+=.006*sm(.2,.5,t)
    bo=A[:,:1]*np.array([.955,1,.955]);bo[...,1]=A[:,:1,1]+.006;A2=np.concatenate([bo,A],1)+ce;V,F,Uv=anello(A2,np.r_[0,np.linspace(0,1,nt+1)]);n,m=22,6;Q=[];U2=[]
    for i in range(n+1):
        a=(i/n-.5)*2.15;k=a/(2*math.pi)*na;i0=int(np.floor(k));f=k-i0;b=(A[i0%na,1]*(1-f)+A[(i0+1)%na,1]*f)+ce;l=.060*max(0,math.cos(a*1.36))**.55
        for j in range(m+1):s=j/m;Q.append(b+np.array([math.sin(a)*.55,0,math.cos(a)])*l*s-np.array([0,1,0])*(.022*s*s+.010*s)*(l/.06)-np.array([0,.0015,0]));U2.append([.05+.9*i/n,.02+.16*s])
    Fv=np.array([[i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j] for i in range(n) for j in range(m)]);v2=doppia(np.array(Q),Fv,np.array(U2),-.0030);X['berretto']=(*unisci_([(V,F,Uv),v2]),'testa');spoglia(yc)
if C.get('cuffie'):  # cuffie antirumore
    lat=VP[(np.abs(VP[:,1]-(oc_[1]-.012))<.03)&(np.abs(VP[:,2]-(ce[2]+.002))<.035)];xo=np.abs(lat[:,0]).max();yo=oc_[1]-.008;zo=ce[2]+.004;L=[]
    def disco(s,x0,prof,sx,sy,k,n=28):
        Pn=[];a=np.linspace(0,2*math.pi,n,endpoint=False)
        for r,x in prof:Pn.append(np.stack([np.full(n,s*(x0+x)),yo+np.cos(a)*r*sy,zo+np.sin(a)*r*sx],1))
        V,F,_=anello(np.stack(Pn,1),rib=s<0);return V,F,SW_(V,k)
    for s in(1,-1):L+=[disco(s,xo-.012,[(.026,0),(.036,.002),(.039,.008),(.037,.015),(.030,.017)],1.0,1.18,1),disco(s,xo+.003,[(.034,-.002),(.0375,.003),(.0375,.018),(.034,.026),(.026,.029),(.0001,.030)],1.0,1.18,0),disco(s,xo+.0325,[(.017,-.004),(.016,.001),(.0001,.0015)],1.0,1.18,2)]
    top=VP[:,1].max();a=np.linspace(-1,1,33);H=top+.016-yo;q=np.stack([np.sin(a*math.pi/2)*(xo+.020),yo+np.cos(a*math.pi/2)**.72*H,np.full(33,zo-.004)],1);V,F,_=tubo(q,0,10,0,(.0042,.0125));L.append((V,F,SW_(V,1)));V,F,_=tubo(q[8:25]-[0,.006,0],0,10,0,(.0065,.0150));L.append((V,F,SW_(V,3)));ACC+=[(*x,'testa') for x in L]
if C.get('matita'):
    lat=VP[(np.abs(VP[:,1]-(oc_[1]+.010))<.012)&(np.abs(VP[:,2]-(ce[2]+.01))<.03)];xo=np.abs(lat[:,0]).max()+.006;p0,p1=np.array([-xo-.003,oc_[1]+.000,ce[2]-.075]),np.array([-xo-.001,oc_[1]+.030,ce[2]+.050]);V,F,_=tubo(np.array([p0+(p1-p0)*t for t in np.linspace(0,.86,6)]),.0036,6);ACC.append((V,F,SW_(V,4),'testa'));V,F,_=tubo(np.array([p0+(p1-p0)*t for t in(.86,.93,.9999)]),.0034,6);k=np.repeat([1.,.6,.05],6)[:,None];c_=np.repeat(np.array([p0+(p1-p0)*t for t in(.86,.93,.9999)]),6,0);ACC.append((c_+(V-c_)*k,F,SW_(V,5),'testa'))
# ── collo: raggio della pelle e altezza dello scollo, direzione per direzione
a0c,a1c=u.metri(giu('neck01')[None])[0],u.metri(giu('head')[None])[0];SKc=u.metri(u.pelle(()).V[np.unique(u.F)]);SWc=u.metri(P[ves[0].nome].V[np.unique(P[ves[0].nome].F)]) if ves else SKc
def assec(y):c=a0c+(a1c-a0c)*np.clip((y-a0c[1])/(a1c[1]-a0c[1]),-.6,1);c=c.copy();c[0]=0;return c
def rcollo(y,na,larg=.012):
    c=assec(y);q=SKc[(np.abs(SKc[:,1]-y)<larg)&(np.hypot(SKc[:,0],SKc[:,2]-c[2])<.105)];an=np.arctan2(q[:,0],q[:,2]-c[2]);d=np.hypot(q[:,0],q[:,2]-c[2]);r=np.zeros(na)
    for i in range(na):m=wr(an-2*math.pi*i/na)<.32;r[i]=np.percentile(d[m],75) if m.any() else 0
    g=r>0;md=np.median(r[g]) if g.any() else .06;r[~g]=md;r=np.minimum(r,md*1.22)
    for _ in range(4):r=(np.roll(r,1)+2*r+np.roll(r,-1))/4
    return r,c
def scollo(na):  # bordo alto del maglione
    c=assec(a0c[1]);q=SWc[np.hypot(SWc[:,0],SWc[:,2]-c[2])<.118];an=np.arctan2(q[:,0],q[:,2]-c[2]);y=np.zeros(na)
    for i in range(na):m=wr(an-2*math.pi*i/na)<.30;y[i]=q[m][:,1].max() if m.any() else np.nan
    y=np.where(np.isnan(y),np.nanmedian(y),y)
    for _ in range(6):y=(np.roll(y,1)+2*y+np.roll(y,-1))/4
    return y
yb=scollo(60);yc0=float(yb.mean());WC={'collo':lambda V:.85*sm(yc0-.004,yc0+.040,V[:,1]),'torace':lambda V:1-.85*sm(yc0-.004,yc0+.040,V[:,1])}
def rag3(yy,na):  # raggio con altezza diversa per ogni direzione
    y0,y1=yy.min(),yy.max();L=np.linspace(y0,y1,5) if y1-y0>.004 else np.array([yy.mean()]);T3=np.stack([rcollo(y,na)[0] for y in L]);r=np.array([np.interp(yy[i],L,T3[:,i]) for i in range(na)]);return r,np.array([assec(y)[2] for y in yy])
if C.get('dolcevita'):  # collo alto ripiegato, stessa lana del maglione
    na=60;az=np.arange(na)*2*math.pi/na;A=[]
    for dy,o in [(-.016,.0125),(-.004,.0092),(.010,.0082),(.022,.0082),(.032,.0084),(.036,.0062),(.033,.0036),(.018,.0026)]:
        yy=yb+dy;r,cz=rag3(yy,na);A.append(np.stack([np.sin(az)*(r+o),yy,cz+np.cos(az)*(r+o)],1))
    V,F,Uv=anello(np.stack(A,1));X['collo_']=(V,F,np.c_[Uv[:,0],Uv[:,1]*.9+.05],WC)
if C.get('sciarpa') or C.get('fazzoletto'):  # stoffa arrotolata attorno al collo
    fa=bool(C.get('fazzoletto'));na,m=60,14;az=np.arange(na)*2*math.pi/na;G_=[];yq=yb+(.004 if fa else .014);r,cz=rag3(yq,na);a_,b_=(.0115,.0165) if fa else (.024,.032);rn=np.random.default_rng(4)
    for i in range(na):
        q=az[i];y=yq[i];c=[0,0,cz[i]];k=1+.10*math.sin(q*3+1)+.05*math.sin(q*7);th=np.linspace(0,2*math.pi,m,endpoint=False)
        G_.append([[math.sin(q)*(r[i]+a_*.80+a_*k*math.cos(h)*(1+.10*math.sin(3*h+q*4))),y+b_*k*math.sin(h)*(1+.08*math.sin(5*h-q*3)),c[2]+math.cos(q)*(r[i]+a_*.80+a_*k*math.cos(h)*(1+.10*math.sin(3*h+q*4)))] for h in th])
    A=np.array(G_);A=np.concatenate([A,A[:,:1]],1);L=[anello(A,rib=0)]
    if fa:  # nodo e due punte davanti
        i=int(np.argmin(np.abs(az)));p=A[0].mean(0)+[0,-.010,a_*1.25];t=np.linspace(0,math.pi,7);Vn=np.array([[p[0]+math.sin(h)*math.cos(g)*.0135,p[1]+math.cos(h)*.0115,p[2]+math.sin(h)*math.sin(g)*.0105] for g in np.linspace(0,2*math.pi,12,endpoint=False) for h in t]).reshape(12,7,3);v=anello(Vn);L.append((v[0],v[1][:,::-1],v[2]*.1+.4))
        for s in(1,-1):
            n1,m1=8,6;Q=[]
            for a in range(n1+1):
                f=a/n1;w=.006+.020*math.sin(min(1,f*1.25)*math.pi*.62)*(1-max(0,f-.80)*3.6)
                for b in range(m1+1):g=b/m1*2-1;x=s*(.010+.036*f)+g*w*.9;y=p[1]-.004-.066*f+s*g*w*.35;fr=u.metri(P[ves[0].nome].V);d=fr[(np.abs(fr[:,1]-y)<.02)&(np.abs(fr[:,0]-x)<.02)];z=max(p[2]-.012*f,(d[:,2].max() if len(d) else 0)+.006)+.003*math.cos(g*3);Q.append([x,y,z])
            Fq=np.array([[a*(m1+1)+b,(a+1)*(m1+1)+b,(a+1)*(m1+1)+b+1,a*(m1+1)+b+1] for a in range(n1) for b in range(m1)]);Fq=Fq if s>0 else Fq;L.append(doppia(np.array(Q),Fq,np.array([[.3+.3*b/m1,.2+.5*a/n1] for a in range(n1+1) for b in range(m1+1)]),.0016))
    else:  # un capo che ricade davanti
        p=A[3].mean(0);n1,m1=12,7;Q=[];fr=u.metri(P[ves[0].nome].V)
        for a in range(n1+1):
            f=a/n1
            for b in range(m1+1):g=b/m1*2-1;x=p[0]+.012+.022*f+g*(.026+.010*f);y=p[1]-.010-.155*f;d=fr[(np.abs(fr[:,1]-y)<.025)&(np.abs(fr[:,0]-x)<.025)];z=max(p[2]+.012*(1-f),(d[:,2].max() if len(d) else 0)+.012)+.004*math.cos(g*5+f*3);Q.append([x,y,z])
        Fq=np.array([[a*(m1+1)+b,(a+1)*(m1+1)+b,(a+1)*(m1+1)+b+1,a*(m1+1)+b+1] for a in range(n1) for b in range(m1)]);L.append(doppia(np.array(Q),Fq,np.array([[.3+.3*b/m1,.1+.8*a/n1] for a in range(n1+1) for b in range(m1+1)]),.004))
    X['sciarpa']=(*unisci_([(a,b,np.clip(c_,.01,.99)) for a,b,c_ in L]),{'collo':lambda V:.45*sm(yc0-.05,yc0+.02,V[:,1]),'torace':lambda V:1-.45*sm(yc0-.05,yc0+.02,V[:,1])})
if ACC:X['accessori']=(*unisci_([a[:3] for a in ACC]),'testa')
