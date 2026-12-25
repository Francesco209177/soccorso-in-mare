"""Banchina, moli, fari, rastrelliere dello stoccafisso, attrezzi e punti della gente di Skarvoy."""
_F0=globals()['_f'];_f=_Q+'/porto_vita.py';exec(compile(open(_f).read(),_f,'exec'),globals());_f=_F0  # reti, nasse, cassette, bilancia, muletto, auto
def cart_(q,o,a,b,c=G,dop=False):pian(o,a,b,VERN,col('#e2dfd4'),nu=1,nv=1)  # targhe lisce: qui il foglio dei cartelli non c'e'
def sedia(x,z,ry=0,s=1.,uso='s',y=QY):  # cassetta rovesciata per chi rammenda le reti
    with fr(x,y,z,ry=ry):box([0,.21,0],[.46,.42,.36],'assi',col('#8a7452'),sub=3);V['sedili'].append([*r2(mondo([0,0,.02])),round(verso(),2),.44,uso])
def camino(*a,**k):pass
def cassa_p(x,y,z,ry,t=None,c=None):  # cassetta del pesce di plastica liscia: nervature, bordo, maniglie; in cima il pesce sul ghiaccio
    c=col(c or sc(['#b9bdba','#46667e','#c9ccc6']))*nz(1.06,.9);w,h,d=.60,.20,.40
    with fr(x,y,z,ry=ry):
        for ax,(a,b) in enumerate(((w,d),(d,w),(w,d),(d,w))):
            with fr(0,0,0,ry=ax*math.pi/2):
                pian([-a/2+.014,.0,b/2-.022],[a-.028,0,0],[0,h-.03,.018],'intonaco',c,nu=1,nv=1);box([0,h-.015,b/2-.008],[a,.03,.03],VERN,c*1.06,f='zZYy',sub=9);box([0,.085,b/2-.008],[a-.02,.018,.012],VERN,c*.9,f='ZYy',sub=9);pian([-.055,.125,b/2-.001],[.11,0,0],[0,.03,.002],VERN,NERON*1.2,nu=1,nv=1)
                if t is not None:pian([a/2-.02,h-.055,b/2-.03],[-a+.04,0,0],[0,.055,0],VERN,c*.7,nu=1,nv=1)
        if t is not None:pesci(t,[-w/2+.02,h-.045,d/2-.02],[w-.04,0,0],[0,0,-d+.04])
def pila(x,z,n,ry=0,y=QY,t=None):  # cassette del pesce: grigie, azzurre, qualcuna arancio
    for i in range(n):cassa_p(x+vz(.025,-.025),y+i*.196,z+vz(.025,-.025),ry+vz(.06,-.06),(int(vr.integers(4)) if t is None else t) if i==n-1 else None,sc(['#b9bdba','#46667e','#b9bdba','#8d969a','#a34d28','#c9ccc6']))
    return y+n*.196
def vasca(x,z,ry=0,y=QY,c='#8d9aa0',piena=1):  # vasca isolata da pesce, col ghiaccio e i merluzzi
    c=col(c)
    with fr(x,y,z,ry=ry):
        [box([a,.07,0],[.18,.14,1.0],VERN,c*.8,f='xXzZ',sub=9) for a in(-.5,0,.5)];quadr([-.6,.14,.5],[.6,.14,.5],[.66,.78,.56],[-.66,.78,.56],VERN,c);quadr([.6,.14,-.5],[-.6,.14,-.5],[-.66,.78,-.56],[.66,.78,-.56],VERN,c);quadr([.6,.14,.5],[.6,.14,-.5],[.66,.78,-.56],[.66,.78,.56],VERN,c);quadr([-.6,.14,-.5],[-.6,.14,.5],[-.66,.78,.56],[-.66,.78,-.56],VERN,c)
        for q in range(4):
            with fr(0,0,0,ry=q*math.pi/2):a,b=((.66,.56),(.56,.66))[q%2];box([0,.80,b-.035],[a*2,.06,.07],VERN,c*1.05,f='zZY',sub=9);pian([a-.07,.62,b-.07],[-2*a+.14,0,0],[0,.18,0],VERN,c*.7,nu=1,nv=1)
        pesci(sc((0,3)),[-.59,.70,.49],[1.18,0,0],[0,0,-.98]) if piena else nevefalda([-.6,.70,.5],[1.2,0,0],[0,.02,-1.],.09,4,4,nz(20),0.,.01)
def botte(x,z,y=QY,s=1.,ry=0,giu=False,neve=True):
    with fr(x,y,z,ry=ry,s=s):
        P=np.array([[0,0],[.06,0],[.30,.10],[.42,.16],[.60,.16],[.78,.10],[.90,0]],float);r=[.27,.30,.335,.345,.345,.335,.27];H_=[0,.02,.22,.36,.54,.68,.88]
        with fr(0,.29 if giu else 0,0,rx=math.pi/2 if giu else 0):
            tubo([[0,h,0] for h in H_],r,'assi',col('#8a6236'),12,t=.9);disco([0,.86,0],.27,'assi',col('#7a5a36'),12);[tubo([[0,h,0],[0,h+.05,0]],q,'ruggine',col('#3c3a38'),12) for h,q in((.05,.312),(.24,.346),(.60,.346),(.79,.312))]
        if neve and not giu:sfera([0,.87,0],.27,'neve',NEVE,9,3,.42,giu=1e-6)
def nassaG(x,z,y=QY,ry=0,s=1.65,h=.72,c='#d9782a'):  # gabbia da granchio reale: telaio di tondino, rete, bocca, galleggianti
    with fr(x,y,z,ry=ry):
        a=s/2;K=col('#6a4a36')
        for yy_ in(.03,h):[rod(p,q,.022,'ruggine',K,4) for p,q in(([-a,yy_,-a],[a,yy_,-a]),([a,yy_,-a],[a,yy_,a]),([a,yy_,a],[-a,yy_,a]),([-a,yy_,a],[-a,yy_,-a]))]
        [rod([i*a,.03,j*a],[i*a,h,j*a],.022,'ruggine',K,4) for i in(-1,1) for j in(-1,1)]
        for q in range(4):
            with fr(0,0,0,ry=q*math.pi/2):frangia([-a,h,a],[a,h,a],h-.03,'rete',1.5,col(c)*1.6)
        rod([-a,h,0],[a,h,0],.015,'ruggine',K,4);[sfera([nz(a*.6,-a*.6),h*.35,nz(a*.6,-a*.6)],.13,VERN,col(sc(['#d2512a','#e0b428','#e8e4da'])),7,5) for _ in range(2)]
def pilanasse(x,z,y=QY,ry=0,n=3,k=2):
    for i in range(k):
        for j in range(n):nassaG(x+math.cos(ry)*i*1.75+nz(.06,-.06),z-math.sin(ry)*i*1.75+nz(.06,-.06),y+j*.75,ry+nz(.05,-.05),c=sc(['#d9782a','#3f7f6a','#2f6d99','#c9b04a']))
def slitta(x,z,y=QY,ry=0,carico=1):  # slitta da carico con pattini di legno
    with fr(x,y,z,ry=ry):
        for s in(-1,1):tubo([[s*.32,.04,-.9],[s*.32,.03,.6],[s*.32,.12,.95],[s*.32,.34,1.12]],.03,'assi',col('#a07a48'),5);[rod([s*.32,.05,q],[s*.30,.30,q],.022,'assi',col('#8a6a40'),4) for q in(-.7,0,.6)]
        [box([0,.32,q],[.78,.03,.16],'assi',col('#a07a48'),sub=3,x=.55) for q in np.linspace(-.85,.7,8)];tubo([[-.30,.34,1.1],[0,.36,1.15],[.30,.34,1.1]],.022,'assi',col('#a07a48'),5)
        if carico==1:cassa_p(0,.34,-.4,.1,0);cassa_p(.05,.34,.15,-.1,2)
        elif carico==2:[tubo([[a,.42+b,-.8],[a,.42+b,.6]],.075,'assi',col('#8c7250')*nz(1.1,.8),6,cap=True) for a,b in((-.2,0),(0,0),(.2,0),(-.1,.14),(.1,.14))]
def pala(x,z,y=QY,ry=0,inc=.22,c='#c23327'):  # pala da neve appoggiata
    with fr(x,y,z,ry=ry,rx=-inc):rod([0,.32,0],[0,1.45,0],.017,'assi',col('#c4a06a'),6);rod([-.08,1.45,0],[.08,1.45,0],.018,'assi',col('#c4a06a'),5);pian([-.24,0,.02],[.48,0,0],[0,.38,.05],VERN,col(c),nu=1,nv=1);pian([.24,0,.012],[-.48,0,0],[0,.38,.05],VERN,col(c)*.6,nu=1,nv=1)
def lampioneN(x,z,y=QY,k=1.,ry=0,h=4.7,q=1):  # palo di legno con braccio e piatto smaltato
    with fr(x,y,z,ry=ry):
        tubo([[0,-.4,0],[0,h*.5,0],[0,h,0]],[.095,.085,.07],'assi',col('#5a4c3c'),7);sfera([0,h,0],.10,'neve',NEVE,6,3,.7,giu=1e-6)
        for s in([1] if q==1 else [1,-1]):
            tubo([[0,h-.5,0],[s*.35,h-.12,0],[s*.75,h-.10,0],[s*.80,h-.28,0]],.02,'ruggine',NERON,5);tubo([[s*.80,h-.24,0],[s*.80,h-.34,0],[s*.80,h-.40,0]],[.05,.12,.25],VERN,col('#35564a'),10);tubo([[s*.80,h-.40,0],[s*.80,h-.35,0]],[.24,.06],VERN,col('#e8e4d8'),10);sfera([s*.80,h-.42,0],.075,LAMPA,col([1.,.70,.38]),7,5);lampada([s*.80,h-.62,0],k)
        box([.0,1.0,.09],[.22,.30,.12],VERN,col('#6a7276'),sub=9)
def merluzzo(p,ry=0,l=.72,k=1.):  # stoccafisso vero, a testa in giu': corpo schiacciato che si allarga verso la pancia aperta
    c=col('#83704f')*nz(1.1,.62)*k;n=7;Y=np.array([0,-.10,-.30,-.55,-.80,-.97])*l;W=np.array([.045,.030,.062,.090,.072,.012])*l/.72;D=np.array([.012,.020,.034,.044,.040,.010])*l/.72;b=nz(.06,-.06);S_=[]
    for y,w,d in zip(Y,W,D):t=np.linspace(0,2*np.pi,n+1)[:-1];S_.append(np.stack([np.cos(t)*w+b*(y/l)**2,0*t+y,np.sin(t)*d],1))
    with fr(*p,ry=ry):pelle(S_,VERN,lambda P:c*(.72+.55*np.clip(P[:,0:1]*9+.5,0,1)),tappi='')
def hjell(x,z,ry=0,L_=15.,A=4.6,piani=4,campi=5,y=None,k=1.,vicino=False,vuoto=.08):  # rastrelliera: capriate ad A, pertiche, migliaia di merluzzi appesi a coppie
    CASE.append((x,z,max(L_,A)*.55));y=max(hh(x+a*math.cos(ry),z-a*math.sin(ry)) for a in(-L_*.4,0,L_*.4))+.1 if y is None else y;c=col('#6a5e4e');H_=1.95+piani*.98
    with fr(x,y,z,ry=ry):
        T_c=np.linspace(-L_/2,L_/2,campi+1)
        for t in T_c:
            for s in(-1,1):
                q=s*(A/2+.5);g=min(suoloM([t,0,q]),0)-.4;tubo([[t+.06*s,g,q],[t+.06*s,H_+.5,-s*.28]],[.075,.06],'assi',c*nz(1.15,.85),6)
            for i in range(piani):
                yy_=1.95+i*.98;w=(A/2+.35)*(1-(yy_/(H_+.6))*.80);rod([t,yy_-.07,-w-.2],[t,yy_-.07,w+.2],.05,'assi',c,5)
        rod([-L_/2-.5,H_+.42,0],[L_/2+.5,H_+.42,0],.06,'assi',c,6);tubo([[q,H_+.50,0] for q in np.linspace(-L_/2-.4,L_/2+.4,9)],[.02]+[.075]*7+[.02],'neve',NEVE,6)
        for i in range(piani):
            yy_=1.95+i*.98;w=(A/2+.35)*(1-(yy_/(H_+.6))*.80);n=max(1,round(2*w/.62))
            for j in range(n+1):
                q=-w+2*w*j/max(1,n);rod([-L_/2-.35,yy_,q],[L_/2+.35,yy_,q],.032,'assi',c*1.1,4)
                for m in range(campi):
                    if nz()<vuoto:continue
                    a,b=T_c[m]+.12,T_c[m+1]-.12
                    if vicino and i==0:
                        for u in np.arange(a+.08,b,.135):[merluzzo([u+nz(.015,-.015),yy_-.02,q+s*.055],nz(.5,-.5)+(0 if s>0 else math.pi),nz(.80,.62),k) for s in(-1,1)]
                    else:
                        with fr(0,0,0):frangia([a,yy_-.01,q+.02],[b,yy_-.01,q-.02],nz(.66,.52),'pesce',1.95,np.array([.56,.535,.49])*k*nz(1.12,.72))
def bancaneve(P,h=.7,l=1.1,s=1):  # cumulo lungo lasciato dallo spalaneve, su una spezzata in pianta
    for a,b in zip(P[:-1],P[1:]):
        if s<0:a,b=b,a
        with fr():cumulo([a[0],a[1] if len(a)>2 else 0,a[-1]],[b[0],b[1] if len(b)>2 else 0,b[-1]],h,l)
def mucchioneve(x,z,r=1.6,h=1.,y=QY):
    n,k=20,7;s0=nz(60);P=[];
    for j in range(k+1):
        for i in range(n+1):a=i/n*2*math.pi;e=j/k;v=.72+.55*vn(np.float64(math.cos(a)*1.4+s0+e*2),np.float64(math.sin(a)*1.4+s0));P.append([math.cos(a)*r*(1-e)*v,h*(e*e*(3-2*e))**.80*v-.06*(j==0),-math.sin(a)*r*(1-e)*v])
    P=np.array(P);F=griglia(n,k);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P);[np.add.at(N,F[:,q],f) for q in range(3)];N[-(n+1):]=[0,1,0]
    for j in range(k+1):m=N[j*(n+1)]+N[j*(n+1)+n];N[j*(n+1)]=m;N[j*(n+1)+n]=m
    with fr(x,y,z):add(P,N+[0,1e-6,0],P[:,[0,2]]/TS['neve'],F,NEVE,'neve')
def rovesciata(x,z,y=QY,ry=0,c='#d8d4c6',c2='#7a1f16',L_=4.6,B_=1.55):  # barchetta capovolta per l'inverno, con la neve sulla chiglia
    c,c2=col(c),col(c2);nt,ns=15,9;t=np.linspace(-1,1,nt);W=B_/2*np.clip(1-np.abs(t)**2.3,0,1)**.62+.02;Hq_=.62+.16*np.abs(t)**2
    with fr(x,y+.12,z,ry=ry):
        S_=[[ [math.cos(a)*w, h_*math.sin(a)**.8 if 0<a<math.pi else 0., q*L_/2] for a in np.linspace(0,math.pi,ns)] for w,h_,q in zip(W,Hq_,t)];S_=np.array(S_);pelle(S_[:,1:-1],245,c,1.1,chiusa=False);[pelle(np.stack([S_[:,i],S_[:,i]*[1,0,1]+[0,.16,0],S_[:,i+(1 if i==0 else -1)]],1) if False else np.stack([S_[:,i]*[1.01,1,1]+[0,-.02,0],S_[:,i]*[1.0,1,1]+[0,.12,0]],1),VERN,c2,chiusa=False) for i in(0,-1)];tubo([[0,h_+.02,q*L_/2] for h_,q in zip(Hq_,t)],.03,'assi',c2,5)
        P=[];ii=range(2,ns-2);sn=S_[1:-1,2:-2]*[1.,1.,1.];d=np.array([0,1.,0]);w=(np.linspace(-1,1,sn.shape[1])**2)[None,:,None];u=(np.linspace(-1,1,sn.shape[0])**4)[:,None,None];pelle(sn+d*(.13*(1-w)*(1-u)+.004),'neve',NEVE,TS['neve'],chiusa=False)
        [box([0,-.06,q],[1.7,.14,.12],'assi',LEG,sub=3) for q in(-1.2,1.2)]
def remi(x,z,y=QY,ry=0):
    with fr(x,y,z,ry=ry,rx=-.16):[(rod([q,.05,0],[q,2.9,0],.022,'assi',col('#b98f58'),6),box([q,.4,0],[.13,.75,.02],'assi',col('#d8d4c6'),sub=3)) for q in(0,.2)]
def gavi(x,z,y=QY,n=7):[gavitello([x+nz(.5,-.5),y+r*.9+(.28 if i>4 else 0),z+nz(.4,-.4)],r,sc(['#d2512a','#e0b428','#e8e4da','#d2512a','#2f6d99'])) for i,r in((i,nz(.24,.17)) for i in range(n))]
# ───────── banchina di tavole e cemento
def banchina():
    X=np.linspace(-79,79,177);
    def lastra(x0,x1,z0,z1,m,c,nx,nz_,neve,uv=1):  # piano con la neve pestata al centro e intatta ai bordi
        u,v=np.meshgrid(np.linspace(x0,x1,nx+1),np.linspace(z1,z0,nz_+1));P=np.stack([u,0*u+QY,v],-1).reshape(-1,3);t=TS[m];x=np.clip(neve(P[:,0],P[:,2]),0,1);k=.86+.24*fbm(P[:,0]*.21,P[:,2]*.3,3);add(P,[0,1,0],(P[:,[0,2]] if uv else P[:,[2,0]])/t,griglia(nx,nz_),k[:,None]*c,m,x)
    # passaggi puliti: lungo il ciglio e davanti ai portoni; neve alta contro le case e negli angoli
    def nv(x,z):return .16+.62*fbm(x*.16+3,z*.34,3)-.20+.42*ss(-55.5,-58.6,z)-.34*np.exp(-((z+51.3+.9*np.sin(x*.11))/1.7)**2)+.30*np.exp(-((z+46.6)/.55)**2)+.25*np.exp(-((z+54.8+.7*np.sin(x*.17+1))/.8)**2)
    CEM=[(-40.,-19.),(27.,46.)];xs=[-79.]+[v for c in CEM for v in c]+[79.]
    for i,(a,b) in enumerate(zip(xs[:-1],xs[1:])):
        cem=i%2==1;lastra(a,b,-58.6,QZ-.45,'cemento' if cem else 'assi',col('#9a9d9f' if cem else '#a89c8a'),round((b-a)/.85),15,(lambda x,z:nv(x,z)-.04) if cem else nv)
    lastra(-79,79,-81.,-58.6,'pesta',NEVE,60,9,lambda x,z:0*x)
    for a,b in((-79.5,-12.6),(-6.4,69.),(76.5,79.5)):  # muretto a secco dietro la prima fila, contro il poggio
        n=max(1,round((b-a)/2.2));P=[[lerp(a,b,i/n),nz(3.1,2.55),-81.2+nz(.12,-.12)] for i in range(n+1)];[quadr([p[0],1.1,p[2]],[q[0],1.1,q[2]],[q[0],q[1],q[2]],[p[0],p[1],p[2]],'blocchi',SAS) for p,q in zip(P[:-1],P[1:])];[pian([p[0],p[1],p[2]],np.array(q)-p,[0,.10,-.9],'neve',NEVE,sub=2) for p,q in zip(P[:-1],P[1:])];tubo([[p[0],p[1]+.02,p[2]-.12] for p in P],[nz(.24,.13) for _ in P],'neve',NEVE,6);cumulo([b,1.6,-81.2],[a,1.6,-81.2],.55,1.1) if False else [cumulo([p[0],QY-.02,p[2]],[q[0],QY-.02,q[2]],nz(.7,.25),nz(1.2,.6)) for p,q in zip(P[:-1],P[1:]) if nz()<.7]
    pian([-79,-3.4,QZ],[158,0,0],[0,QY+3.3,0],'cemento',col('#7d7f80'),sub=2.2)
    for i in range(66):box([-77.8+i*2.394,QY+.02,QZ-.22],[2.37,.30,.44],'assi',LEGS*nz(1.2,.9),f='xXyYZz',sub=2.5,x=nz(.75,.35))  # trave del ciglio
    for x in np.arange(-76.5,77,3.):box([x,-.55,QZ+.13],[.26,4.1,.24],'assi',LEGS*nz(1.05,.75),f='xXyYZ',sub=2);box([x,-.2+nz(.1),QZ+.02],[.34,.12,.30],'ruggine',NERON,f='xXyYZ',sub=9) if False else None
    for y_ in(.35,1.15):box([0,y_,QZ+.06],[156,.20,.12],'assi',LEGS*.9,f='yYZ',sub=4)
    for x in np.arange(-72,73,9.):  # bitte: due pali di ghisa rossi e neri con la calotta di neve
        tubo([[x,QY+.05,QZ-.85],[x,QY+.42,QZ-.85],[x,QY+.52,QZ-.85],[x,QY+.62,QZ-.85],[x,QY+.70,QZ-.85]],[.19,.17,.30,.31,.18],'ruggine',col('#3a3f42'),12,cap=True);sfera([x,QY+.69,QZ-.85],.20,'neve',NEVE,8,3,.45,giu=1e-6)
    for x in np.arange(-69.,70,6.):ogg('old_tyre',[x,.62,QZ+.27],ry=0,s=1.45,come='gomma',c=G*1.2);rod([x,1.0,QZ+.27],[x,1.75,QZ+.02],.022,'assi',col('#9b8a68'))
    for x in(-40.5,13.5,49.5):
        for s in(-1,1):rod([x+s*.24,-1.2,QZ+.30],[x+s*.24,2.5,QZ+.30],.03,c=col('#c23327'));rod([x+s*.24,2.5,QZ+.30],[x+s*.24,2.45,QZ-.35],.03,c=col('#c23327'))
        for y in np.arange(-1,2.4,.34):rod([x-.24,y,QZ+.30],[x+.24,y,QZ+.30],.02,c=col('#c23327'),n=4)
    frangia([-79,QY-.12,QZ+.02],[79,QY-.12,QZ+.02],.32,dop=False)
# ───────── moli di massi con la passerella
def molo(mi):
    c=catmull(MOLE[mi],60);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];Lt=L[-1]
    def at(d,o,y=0.):
        d=min(max(d,0),Lt);f=lambda q:np.array([np.interp(min(max(q,0),Lt),L,c[:,j]) for j in(0,1)]);q=f(d+.5)-f(d-.5);q/=np.linalg.norm(q);n=np.array([-q[1],q[0]]);p=f(d);n=n if np.linalg.norm(p+n*3)>np.linalg.norm(p-n*3) else -n;return np.array([p[0]+n[0]*o,y,p[1]+n[1]*o]),math.atan2(-n[0],-n[1])
    n=round(Lt/1.6)
    def striscia(pr,m,cc,neve=None):  # profilo (o,y) estruso lungo il molo; il visibile guarda in alto o in fuori
        P=[];U=[];Xs=[];s_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pr[:-1],pr[1:])])]
        for i in range(n+1):
            d=i/n*Lt
            for (o,y),v in zip(pr,s_):P.append(at(d,o,y)[0]);U.append([v/TS[m],d/TS[m]] if m=='assi' else [d/TS[m],v/TS[m]]);Xs.append(0 if neve is None else neve(d,o))
        P=np.array(P);k=len(pr)-1;F=griglia(k,n);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);ce=P[F].mean(1);j=np.argmin(np.hypot(ce[:,None,0]-c[None,::6,0],ce[:,None,2]-c[None,::6,1]),1);fu=ce-np.stack([c[::6][j][:,0],0*j-1.5,c[::6][j][:,1]],1);g=(f*fu).sum(1)<0;F=np.where(g[:,None],F[:,::-1],F);f=np.where(g[:,None],-f,f);N=np.zeros_like(P);[np.add.at(N,F[:,q],f) for q in range(3)];add(P,N,U,F,cc,m,np.array(Xs))
    r0=nz(40);sn=lambda d,o:float(np.clip(.10+.75*fbm(np.float64(d*.16+r0),np.float64(o*.5),3)-.12+.45*ss(-1.9,-2.9,np.float64(o))+.45*ss(-.2,.95,np.float64(o)),0,1))
    striscia([(-3.0,1.90),(-2.4,1.96),(-1.6,1.97),(-.8,1.97),(0,1.97),(.6,1.96),(1.0,1.94)],'assi',col('#a89c8a'),sn);striscia([(-3.05,-3.2),(-3.02,1.62),(-3.0,1.90)],'roccia',SAS*.8);striscia([(1.0,1.90),(1.08,2.60),(1.9,2.72),(2.9,1.7),(4.7,-1.2),(6.6,-3.4)],'roccia',SAS*.7,lambda d,o:.8 if 1.05<o<3 else 0)
    [striscia([(o,1.60),(o+.12,1.60),(o+.12,1.995),(o-.10,1.995)],'assi',LEGS,lambda d,o:.55) for o in(-3.05,)]
    nr=int(Lt/1.45)
    for i in range(nr):
        d=(i+.5)*Lt/nr
        for j in range(4):q=at(d+nz(.5,-.5),2.55+j*1.75+nz(.5,-.5),lerp(2.25,-1.5,j/3)+nz(.35,-.25))[0];ROCCE.append([*q,nz(1.55,.85)])
        if i%3:q=at(d,1.85+nz(.3),2.62+nz(.25,-.1))[0];ROCCE.append([*q,nz(.80,.5)])
        for j in range(2):q=at(d+nz(.6,-.6),-3.75-j*1.0-nz(.4),lerp(.55,-1.0,j)+nz(.3,-.2))[0];ROCCE.append([*q,nz(1.0,.6)])
    for y_,o in((1.72,-3.39),(1.84,-3.03)):  # gradini dalla banchina
        P=[at(d,o)[0] for d in(1.2,2.4,3.6,4.8)]
        for a,b in zip(P[:-1],P[1:]):e=np.linalg.norm(b-a);box([(a[0]+b[0])/2,(y_+QY)/2,(a[2]+b[2])/2],[.36,y_-QY,e+.02],'assi',LEG,ry=math.atan2(b[0]-a[0],b[2]-a[2]),f='xXYzZ',x=.4)
    V['moli'].append([[*r2(at(d,-1.0)[0][[0,2]])] for d in np.arange(1.5,Lt-4,4.)]+[[*r2(at(Lt-1.,-1.)[0][[0,2]])]])
    for d in np.arange(12,Lt-9,21):p,r=at(d,.82);lampioneN(p[0],p[2],1.95,.8,r-math.pi/2,4.3)
    for d in np.arange(9,Lt-8,11.5):p,r=at(d,-2.62);tubo([[p[0],1.92,p[2]],[p[0],2.30,p[2]],[p[0],2.38,p[2]],[p[0],2.46,p[2]],[p[0],2.52,p[2]]],[.15,.13,.23,.24,.13],'ruggine',col('#343a3c'),10,cap=True);sfera([p[0],2.51,p[2]],.15,'neve',NEVE,7,3,.45,giu=1e-6)
    for k,d in enumerate(np.arange(20,Lt-14,17.)):
        p,r=at(d,.45)
        if k%5==0:
            with fr(p[0],1.97,p[2],ry=r,s=PANCA):ogg('painted_wooden_bench',[0,0,0],come='panchina',c=G*1.2)
            [V['sedili'].append([*r2([p[0]+math.cos(r)*q+math.sin(r)*.1,1.96,p[2]-math.sin(r)*q+math.cos(r)*.1]),round(r,2),.46,'m%d'%mi]) for q in(-.40,.38)]
        elif k%5==1:nassaG(p[0],p[2],1.97,r,1.3,.6)
        elif k%5==2:mucchio(p[0],p[2],vp(['#2f7a63','#a86c34']),1.1,.5,.42,r,1.96)
        elif k%5==3:mucchioneve(p[0],p[2],.9,.5,1.95)
        else:pila(p[0],p[2],3,r,1.97);cima(p[0]+math.cos(r)*1.1,p[2]-math.sin(r)*1.1,.3,3,1.96)
    e=MOLE[mi][4];CC=col('#1f7a4a' if mi else '#a5231a')  # testata: tamburo di granito e fanale di ghisa
    with fr(e[0],0,e[1]):
        tubo([[0,-3.3,0],[0,1.55,0],[0,1.86,0]],[5.7,5.3,5.1],'blocchi',SAS*.95,28);R_=np.linspace(0,5.1,7);A_=np.linspace(0,2*np.pi,29);r_,a_=np.meshgrid(R_,A_);P=np.stack([np.cos(a_)*r_,0*r_+1.88,-np.sin(a_)*r_],-1).reshape(-1,3);x=np.clip(.1+.8*vn(P[:,0]*.7+mi*9,P[:,2]*.7)+.5*ss(4.2,5.1,r_.ravel())-.25,0,1);add(P,[0,1,0],P[:,[0,2]]/TS['cemento'],griglia(6,28),SAS,'cemento',x)
        tubo([[0,1.8,0],[0,2.7,0],[0,2.9,0]],[1.75,1.62,1.5],'cemento',SAS*1.2,18);disco([0,2.9,0],1.5,'cemento',SAS*1.2,18)
        fanale_ghisa(CC)
    for i in range(44):t,r=nz(6.28),nz(8.0,5.7);ROCCE.append([e[0]+math.cos(t)*r,lerp(.8,-1.5,(r-5.7)/2.3)+nz(.2,-.2),e[1]+math.sin(t)*r,nz(1.45,.8)])
def anelli(P,c,m=VERN,n=20):  # torretta di lamiera a fasce: (y, raggio, colore)
    for (y0,r0,k),(y1,r1,_) in zip(P[:-1],P[1:]):tubo([[0,y0,0],[0,y1,0]],[r0,r1],m,k,n)
def fanale_ghisa(CC,y0=2.9,hl=9.35):  # base svasata, corpo a due colori, ballatoio, lanterna a 10,5 m
    W=BIA;anelli([(y0,1.18,CC),(y0+.5,1.0,CC),(y0+2.3,.92,W),(y0+4.0,.84,CC),(hl-.45,.76,CC),(hl-.2,.95,CC),(hl,1.32,CC)],None,VERN,18);[tubo([[0,y,0],[0,y+.07,0]],r+.025,VERN,NERON,18) for y,r in((y0+.5,1.0),(y0+2.3,.92),(y0+4.0,.84))];disco([0,hl,0],1.32,'cemento',SAS,18);tubo([[0,hl+.0,0],[0,hl+.07,0]],1.34,VERN,CC,18)
    for i in range(12):t=i*math.pi/6;rod([math.cos(t)*1.25,hl,math.sin(t)*1.25],[math.cos(t)*1.25,hl+.85,math.sin(t)*1.25],.018,VERN,W,4)
    [tubo([[math.cos(t)*1.25,hl+q,math.sin(t)*1.25] for t in np.linspace(0,2*math.pi,19)],.02,VERN,W,4) for q in(.45,.85)]
    tubo([[0,hl+.05,0],[0,hl+.5,0]],.62,VERN,CC,14);tubo([[0,hl+.5,0],[0,hl+1.75,0]],.42,LAMPA,col([.05,1.2,.25]) if CC[1]>CC[0] else col([1.3,.05,.03]),12);[rod([math.cos(t)*.60,hl+.5,math.sin(t)*.60],[math.cos(t)*.60,hl+1.8,math.sin(t)*.60],.025,VERN,CC,4) for t in np.arange(8)*math.pi/4]
    tubo([[0,hl+1.75,0],[0,hl+1.85,0],[0,hl+2.35,0],[0,hl+2.6,0]],[.70,.74,.22,.10],VERN,CC,14);sfera([0,hl+2.02,0],.50,'neve',NEVE,10,3,.75,giu=1e-6);sfera([0,hl+2.7,0],.12,VERN,CC,8,5);rod([0,hl+2.7,0],[0,hl+3.7,0],.02,VERN,NERON);lampada([0,hl+1.1,0],.05)
    with fr(0,y0,1.02):pian([-.38,.05,.06],[.76,0,0],[0,1.75,-.05],'portone',W*.8,nu=1,nv=1,uv=(0,0,1,1))
    for y,t in((y0+2.9,.6),(y0+4.9,2.4)):
        with fr(0,y,0,ry=t):vetro(-.17,.17,0,.5,.93 if y<y0+4 else .86,0,'#dedbd0')
def faro():  # Skarvoy fyr: torre di ghisa rossa e bianca alta 29 metri sullo scoglio
    x,z=LH[0],LH[2];y=hh(x,z)+.2;LH[1]=y;R_=col('#a3241b');CASE.append((x,z,9))
    with fr(x,y,z):
        tubo([[0,-5,0],[0,1.6,0],[0,1.9,0]],[5.6,5.0,4.8],'blocchi',SAS,26);disco([0,1.9,0],4.8,'cemento',SAS,26);[cumulo([math.cos(a)*4.9,0,-math.sin(a)*4.9],[math.cos(a+.5)*4.9,0,-math.sin(a+.5)*4.9],.6,1.2) for a in np.arange(0,6.2,.5)]
        rr=lambda h:3.05-1.12*(h/22.)**.85;B_=[(1.9,3.6),(2.5,3.15),(5.6,0),(5.6,0),(10.4,0),(14.4,0),(19.2,0),(23.4,0)];K=[R_,R_,BIA,BIA,R_,BIA,R_]
        P=[1.9,2.6,6.4,11.2,15.2,20.0,23.6]
        for i,(a,b) in enumerate(zip(P[:-1],P[1:])):k=[NERON*1.6,R_,BIA,R_,BIA,R_][i];tubo([[0,lerp(a,b,q),0] for q in np.linspace(0,1,4)],[3.55 if (i==0 and q==0) else rr(lerp(a,b,q)-1.9) for q in np.linspace(0,1,4)],VERN,k,26);tubo([[0,b-.04,0],[0,b+.05,0]],rr(b-1.9)+.045,VERN,k*.8,26)
        for a in np.arange(12)*math.pi/6:rod([math.cos(a)*(rr(.7)+.02),2.6,math.sin(a)*(rr(.7)+.02)],[math.cos(a)*(rr(21.7)+.02),23.6,math.sin(a)*(rr(21.7)+.02)],.035,VERN,R_*.7,4) if False else None
        for h,a in((4.4,.3),(8.6,1.2),(13.,.1),(17.4,-.8),(21.6,.5)):
            with fr(0,h,0,ry=a):vetro(-.36,.36,-.6,.6,rr(h-1.9)+.03,0,'#dedbd0');[tv(p,q,-.7,.7,rr(h-1.9)-.02,.10,BIA) for p,q in((-.46,-.36),(.36,.46))];tv(-.5,.5,.6,.74,rr(h-1.9)-.02,.14,BIA,sn=.9)
        with fr(0,1.9,3.1,ry=0):portaN(0,0,'#2f4a3c',1.0,2.1,reg=False)
        tubo([[0,23.1,0],[0,23.6,0],[0,23.75,0]],[rr(21.2),2.75,2.85],VERN,R_,26);disco([0,23.76,0],2.85,'cemento',SAS,26,x=.7);[tubo([[math.cos(t)*2.75,23.75+q,math.sin(t)*2.75] for t in np.linspace(0,2*math.pi,29)],.026,VERN,BIA,4) for q in(.35,.7,1.05)];[rod([math.cos(t)*2.75,23.7,math.sin(t)*2.75],[math.cos(t)*2.75,24.8,math.sin(t)*2.75],.03,VERN,BIA,4) for t in np.arange(20)*math.pi/10]
        tubo([[0,23.7,0],[0,24.9,0]],1.78,VERN,BIA,20);[rod([math.cos(t)*1.74,24.9,math.sin(t)*1.74],[math.cos(t)*1.74,27.6,math.sin(t)*1.74],.045,VERN,R_,4) for t in np.arange(12)*math.pi/6];tubo([[math.cos(t)*1.74,26.25,math.sin(t)*1.74] for t in np.linspace(0,2*math.pi,25)],.03,VERN,R_,4)
        tubo([[0,27.5,0],[0,27.7,0],[0,28.5,0],[0,29.1,0],[0,29.3,0]],[1.95,2.05,1.25,.32,.18],VERN,R_,20);nevefalda;sfera([0,27.95,0],1.5,'neve',NEVE,14,4,.62,giu=1e-6);sfera([0,29.45,0],.24,VERN,NERON*2,8,6);rod([0,29.4,0],[0,31.6,0],.03,VERN,NERON);tubo([[0,24.0,0],[0,24.9,0]],[.5,.6],VERN,NERON*2,12);LH[3]=y+26.25;lampada([0,3.9,4.4],.9)
