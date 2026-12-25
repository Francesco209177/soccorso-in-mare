# oggetti tenuti in mano dalle figure della folla (eseguito da folla.py): forme semplici messe nella posa del movimento e riportate all'osso che le regge
OG_P,OG_F,OG_C,OG_K,OG_B,OG_I=[],[],[],[],[],[]
def _agg(id_,osso,A,X,P,F,c,k=12):
    """P nel mondo della figura -> scarto dall'osso; k 12 colore proprio, 13 colore dell'esemplare"""
    P=np.asarray(P,float);n0_=sum(map(len,OG_P));Q=(P-X)@A.T if osso!='radice' else P;OG_P.append(Q);C=np.broadcast_to(np.asarray(c,float),(len(P),3)) if np.ndim(c)==1 else np.asarray(c,float);OG_C.append(C);OG_K.append(np.full(len(P),k));OG_B.append(np.full(len(P),23 if osso=='radice' else OI[osso]));OG_I.append(np.full(len(P),id_))
    for f in F:
        for i in range(1,len(f)-1):OG_F.append((n0_+f[0],n0_+f[i],n0_+f[i+1]))
def _tubo(pts,r,n=6,tappi=1):
    pts=np.array(pts,float);r=np.broadcast_to(r,(len(pts),));P=[];F=[];d0=None
    for i,p in enumerate(pts):
        d=moti.nz(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]);a=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]) if d0 is None else d0-d*(d0@d);a=moti.nz(a);d0=a;b=np.cross(d,a)
        for j in range(n):q=2*math.pi*j/n;P.append(p+(a*math.cos(q)+b*math.sin(q))*r[i])
    for i in range(len(pts)-1):
        for j in range(n):k=(j+1)%n;F.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j))
    if tappi:F.append(tuple(range(n))[::-1]);F.append(tuple((len(pts)-1)*n+j for j in range(n)))
    return np.array(P),F
def _scat(c,s,R=np.eye(3),senza=()):
    """scatola: centro, lati (x,y,z), giro"""
    P=[];F=[]
    for ax in range(3):
        for e in(1,-1):
            if (ax,e) in senza:continue
            u,v=(ax+1)%3,(ax+2)%3;q=len(P)
            for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):p=[0,0,0];p[ax]=e*s[ax]/2;p[u]=a*s[u]/2*e;p[v]=b*s[v]/2;P.append(p)
            F.append((q,q+1,q+2,q+3))
    return np.array(P)@np.asarray(R).T+c,F
def _giro(c,prof,n=12,R=np.eye(3)):
    """solido di rotazione attorno a y: profilo (raggio, quota)"""
    P=[];F=[]
    for r,h in prof:
        for j in range(n):q=2*math.pi*j/n;P.append([math.cos(q)*r,h,math.sin(q)*r])
    for i in range(len(prof)-1):
        for j in range(n):k=(j+1)%n;F.append((i*n+j,(i+1)*n+j,(i+1)*n+k,i*n+k))
    return np.array(P)@np.asarray(R).T+c,F
def oggetti(S):
    M=S.M;nz=moti.nz
    def posa(clip,osso,fr=0):R,p=S.C[clip]['f'][fr];X=M.pos(R,p);return R,X,(R[osso].T,X[osso])
    pugno=lambda X,R,q:X['man'+q]+R['man'+q]@(M.J['dit'+q]-M.J['man'+q])*.80
    LEG,SCU,MET,BIA=(.30,.17,.075),(.03,.03,.034),(.42,.44,.46),(.78,.78,.74)
    # 1 canna da pesca: calcio, mulinello, cima che si assottiglia
    R,X,(A,O)=posa('canna','manD');a,b=pugno(X,R,'D'),pugno(X,R,'S');d=nz(b-a);t=[-.38,0,.25,.9,1.9,3.0,4.3];cur=lambda q:a+d*q+np.array([0,-.018*max(0,q-.8)**2,0]);_agg(1,'manD',A,O,*_tubo([cur(q) for q in t],[.013,.013,.011,.009,.0075,.006,.0045],5),(.05,.045,.04));_agg(1,'manD',A,O,*_tubo([a-d*.36,a-d*.12],.017,6),(.32,.20,.10));c=a+d*.20-np.array([0,.07,0]);_agg(1,'manD',A,O,*_tubo([c-[.045,0,0],c+[.045,0,0]],.030,8),MET)
    tip=cur(4.3);_agg(1,'radice',None,None,*_tubo([tip,tip+[0,-3.0,.35],tip+[0,-5.4,.45]],.0045,3,0),(.55,.60,.62))
    # 2 cassetta col pesce, tenuta con due mani
    R,X,(A,O)=posa('porta','torace');m=(pugno(X,R,'S')+pugno(X,R,'D'))/2;w=abs(X['manS'][0]-X['manD'][0]);L=min(.56,max(.44,w-.03));c=m+[0,.045,.05]
    for dx,dz,sx,sz in((0,.165,L,.018),(0,-.165,L,.018),(L/2-.009,0,.018,.33),(-L/2+.009,0,.018,.33)):_agg(2,'torace',A,O,*_scat(c+[dx,0,dz],(sx,.16,sz)),(1,1,1),13)
    _agg(2,'torace',A,O,*_scat(c+[0,-.072,0],(L,.016,.33)),(.8,.8,.8),13);rg=np.random.default_rng(4)
    for i in range(9):q=c+[rg.uniform(-.38,.38)*L,.045+.012*rg.random(),rg.uniform(-.09,.09)];an=rg.uniform(-.5,.5);e=np.array([math.sin(an),0,math.cos(an)])*.12;P,F=_tubo([q-e,q-e*.55,q+e*.1,q+e*.8,q+e*1.05],[.004,.020,.024,.008,.018],5);_agg(2,'torace',A,O,P,F,np.where((P[:,1]>q[1])[:,None],(.10,.15,.20),(.55,.58,.60)))
    # 3 bastone da passeggio
    R,X,(A,O)=posa('bastone','manD',5);p=pugno(X,R,'D');giu=np.array([p[0]-.03,.0,p[2]+.02]);_agg(3,'manD',A,O,*_tubo([giu,p+[0,-.02,0],p+[0,.028,.004],p+[0,.034,.045],p+[0,.012,.075]],[.010,.012,.013,.013,.011],6),(.13,.07,.035))
    # 4 telefono all'orecchio, 5 telefono in mano mentre si cammina
    for id_,clip,q in((4,'telefono','D'),(5,'messaggia','D')):
        R,X,(A,O)=posa(clip,'man'+q);p=pugno(X,R,q);v=nz(X['dit'+q]-X['man'+q]);n_=nz(R['man'+q]@np.cross(M.J['med'+q]-M.J['man'+q],M.J['ind'+q]-M.J['mig'+q]));u=nz(np.cross(v,n_));_agg(id_,'man'+q,A,O,*_scat(p+n_*(.02 if id_==4 else -.02)+v*.02,(.072,.145,.010),np.stack([u,v,n_],1)),SCU)
    # 6 giornale aperto
    R,X,(A,O)=posa('legge','torace');s,dd=pugno(X,R,'S'),pugno(X,R,'D');m=(s+dd)/2;u=nz(s-dd);al=nz(np.array([0,1,.42]));n_=np.cross(u,al);P=[];F=[]
    for i,q in enumerate((-.30,-.15,0,.15,.30)):
        for h in(-.16,.02,.22):P.append(m+u*q+al*h+n_*(.035*abs(q)/.15*(-1))+n_*.03)
    F=[(i*3+j,(i+1)*3+j,(i+1)*3+j+1,i*3+j+1) for i in range(4) for j in range(2)];nv=len(P);_agg(6,'torace',A,O,P+[p+n_*.004 for p in P],F+[tuple(nv+q for q in f[::-1]) for f in F],(.62,.60,.54),14)
    # 7 bicchiere
    R,X,(A,O)=posa('beve','manD');p=pugno(X,R,'D');_agg(7,'manD',A,O,*_giro(p+[.0,-.02,.0],[(.001,-.045),(.026,-.045),(.033,.055),(.029,.055),(.024,.02),(.001,.02)],8),(.62,.40,.12))
    # 8 scopa di saggina
    R,X,(A,O)=posa('scopa','manS');a,b=pugno(X,R,'S'),pugno(X,R,'D');d=nz(b-a);fine=a+d*((a[1]-.17)/-d[1]);_agg(8,'manS',A,O,*_tubo([a-d*.16,fine],.012,5),LEG);P,F=_tubo([fine,fine+d*.05,fine+d*.17],[.025,.07,.12],8);c=P.mean(0);w_=nz(np.cross(d,[0,1,0]));q=nz(np.cross(w_,d));P=P-np.outer((P-c)@q,q)*.65;_agg(8,'manS',A,O,P,F,(.42,.31,.12))
    # 9 ombrello aperto, colore dell'esemplare
    R,X,(A,O)=posa('ombrello','manD');p=pugno(X,R,'D');d=nz([.06,1,-.10]);z=p+d*.78;_agg(9,'manD',A,O,*_tubo([p-d*.12,z+d*.07],.008,5),SCU);uu=nz(np.cross(d,[0,0,1]));vv=np.cross(d,uu);P=[];F=[];n=16
    for r,h in((0,.0),(.24,-.045),(.42,-.135),(.55,-.26)):
        for j in range(n):q=2*math.pi*j/n;k=1. if j%2==0 else .955;P.append(z+(uu*math.cos(q)+vv*math.sin(q))*r*k+d*(h+(0 if j%2==0 else .018*r/.55)))
    for i in range(3):
        for j in range(n):k=(j+1)%n;F.append((i*n+j,i*n+k,(i+1)*n+k,(i+1)*n+j))
    P=np.array(P);nn=normali(P,F);F=F if (nn@d).mean()>0 else [f[::-1] for f in F];_agg(9,'manD',A,O,P,F,np.tile([1.,.86],(len(P)//2))[:,None]*np.ones(3),13);_agg(9,'manD',A,O,P-d*.006,[f[::-1] for f in F],(.42,.42,.42),13)
    # 10 pennello e secchio
    R,X,(A,O)=posa('dipinge','manD');p=pugno(X,R,'D');v=nz(np.array([.05,.45,.9]));_agg(10,'manD',A,O,*_tubo([p-v*.10,p+v*.10],.010,5),LEG);_agg(10,'manD',A,O,*_scat(p+v*.15,(.075,.026,.10),np.stack([nz(np.cross([0,1,0],v)),np.cross(v,nz(np.cross([0,1,0],v))),v],1)),(1,1,1),13)
    R,X,(A,O)=posa('dipinge','manS');p=pugno(X,R,'S');_agg(10,'manS',A,O,*_giro(p+[0,-.22,0],[(.001,-.16),(.085,-.16),(.105,.06),(.092,.055),(.001,.02)],10),(1,1,1),13);_agg(10,'manS',A,O,*_tubo([p+[-.10,-.16,0],p+[-.07,-.03,0],p+[0,0,0],p+[.07,-.03,0],p+[.10,-.16,0]],.004,4,0),MET)
    # 11 chitarra
    R,X,(A,O)=posa('chitarra','torace');s,dd=pugno(X,R,'S'),pugno(X,R,'D');u=nz(s-dd);n_=nz(np.array([0,.10,1.])-u*(u@np.array([0,.10,1.])));w_=np.cross(n_,u);c=dd+u*.02-n_*.045-w_*.02;P=[];F=[];prof=[(-.27,.03),(-.24,.13),(-.15,.175),(-.05,.15),(.02,.115),(.09,.13),(.16,.125),(.20,.05)]
    for q,r in prof:
        for zz in(-.045,.045):
            for e in(-1,1):P.append(c+u*q+w_*r*e+n_*zz)
    for i in range(len(prof)-1):
        k=i*4;F+=[(k+2,k+6,k+7,k+3),(k+1,k+5,k+4,k),(k,k+4,k+6,k+2),(k+3,k+7,k+5,k+1)]
    _agg(11,'torace',A,O,P,F,(.50,.26,.08));_agg(11,'torace',A,O,*_scat(c+u*.40+n_*.03,(.50,.048,.022),np.stack([u,w_,n_],1)),(.10,.05,.025));_agg(11,'torace',A,O,*_scat(c+u*.70+n_*.02,(.13,.075,.018),np.stack([u,w_,n_],1)),(.12,.06,.03));_agg(11,'torace',A,O,*_tubo([c+u*.05+n_*.046,c+u*.05+n_*.049],.044,10),(.02,.015,.01))
    # 12 vassoio con bottiglia e bicchieri
    R,X,(A,O)=posa('vassoio','manD');p=X['ditD']+[0,.035,0];_agg(12,'manD',A,O,*_giro(p,[(.001,.0),(.18,.0),(.185,.014),(.18,.010),(.001,.008)],14),MET);_agg(12,'manD',A,O,*_giro(p+[-.05,.01,.03],[(.036,0),(.036,.16),(.013,.21),(.013,.27),(.001,.27)],7),(.03,.09,.04))
    for x_,z_ in((.07,.05),(.05,-.07),(-.05,-.09)):_agg(12,'manD',A,O,*_giro(p+[x_,.01,z_],[(.024,0),(.030,.095),(.001,.06)],7),(.55,.33,.10))
    # 13 carrello a mano con cassette (fermo rispetto alla figura che spinge)
    G_=lambda *a,**k:_agg(13,'radice',None,None,*a,**k);R,X,_=posa('spinge','manD');h=(pugno(X,R,'S')+pugno(X,R,'D'))/2
    for e in(-1,1):G_(*_tubo([[e*.21,h[1],h[2]],[e*.21,h[1]-.06,h[2]+.10],[e*.21,.20,h[2]+.42],[e*.21,.14,h[2]+.44]],.016,5),(.08,.22,.42));G_(*_tubo([[e*.235,.13,h[2]+.38],[e*.285,.13,h[2]+.38]],.13,12),SCU);G_(*_tubo([[e*.283,.13,h[2]+.38],[e*.290,.13,h[2]+.38]],.06,8),MET)
    G_(*_tubo([[-.21,h[1],h[2]],[.21,h[1],h[2]]],.017,6),SCU);G_(*_scat(np.array([0,.11,h[2]+.60]),(.46,.02,.36)),(.08,.22,.42));k=0
    for y_ in(.12,.29,.46,.63):
        c=np.array([.01*(k%2),y_+.085,h[2]+.63]);k+=1
        for dx,dz,sx,sz in((0,.165,.50,.018),(0,-.165,.50,.018),(.241,0,.018,.33),(-.241,0,.018,.33)):G_(*_scat(c+[dx,0,dz],(sx,.158,sz)),(1,1,1) if k%2 else (.75,.75,.75),13)
        if k==4:
            G_(*_scat(c+[0,.03,0],(.47,.02,.31)),(.40,.46,.50))
    # 14 sporta della spesa nella mano sinistra
    R,X,(A,O)=posa('camminaD' if 'camminaD' in S.C else 'cammina','manS');p=pugno(X,R,'S')
    P=[];F=[]
    for y_,sx,sz in((-.42,.055,.13),(-.36,.075,.16),(-.16,.06,.15)):
        for j in range(8):q=2*math.pi*j/8;P.append(p+[math.cos(q)*sx,y_,math.sin(q)*sz])
    F=[(i*8+j,(i+1)*8+j,(i+1)*8+(j+1)%8,i*8+(j+1)%8) for i in range(2) for j in range(8)]+[tuple(range(8))];_agg(14,'manS',A,O,P,F,(1,1,1),13);_agg(14,'manS',A,O,*_tubo([p+[0,-.16,-.12],p+[0,-.02,-.02],p+[0,-.02,.02],p+[0,-.16,.12]],.006,3,0),(.7,.7,.7),13);_agg(14,'manS',A,O,*_tubo([p+[0,-.20,.05],p+[.01,-.04,.12]],[.03,.045],6),(.10,.24,.05))
    # 15 palloncino col filo (fermo rispetto alla figura)
    q=np.array([.30,.95,.12]);t_=q+[.10,1.55,-.16];_agg(15,'radice',None,None,*_tubo([q,q+[.02,.7,-.02],t_],.004,3,0),(.7,.7,.7));_agg(15,'radice',None,None,*_giro(t_,[(.002,-.01),(.05,.05),(.125,.17),(.155,.29),(.135,.40),(.075,.475),(.002,.50)],12),(1,1,1),13)
    P,F,C,K,B,I=np.concatenate(OG_P),np.array(OG_F),np.concatenate(OG_C),np.concatenate(OG_K),np.concatenate(OG_B),np.concatenate(OG_I)
    N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);[np.add.at(N,F[:,i],fn) for i in range(3)];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
    return P,F,C,K,B,I,N
