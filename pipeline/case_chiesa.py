"""Piazza col risseu e la fontana, scalinata a tenaglia, chiesa barocca con cupola e campanile, oratorio."""
XS=19.6   # asse della piazza, della scalinata e della chiesa
YS=16.4   # quota del sagrato
def sagoma(Q,z,sp,m='intonaco2',c=G,cen=None,x=.1):  # lastra ritagliata: poligono (x,y) antiorario, stellato attorno a cen, spessa sp verso -z
    Q=np.array(Q,float);n=len(Q);cen=Q.mean(0) if cen is None else np.array(cen,float);P=np.c_[np.r_[[cen],Q],np.full(n+1,z)];F=[[0,1+i,1+(i+1)%n] for i in range(n)];pez(P,[0,0,1],uvm(P,t=TS.get(m,3.2)),F,c,m,x)
    for i in range(n):
        a,b=Q[i],Q[(i+1)%n];l=np.linalg.norm(b-a)
        if l>.01:add([[a[0],a[1],z],[a[0],a[1],z-sp],[b[0],b[1],z-sp],[b[0],b[1],z]],[(b-a)[1],-(b-a)[0],0],[[0,0],[0,sp/3],[l/3,sp/3],[l/3,0]],[[0,1,2],[0,2,3]],c*.97,m,x)
def tornito(prof,m='cemento',c=MARMO,n=10,p=(0,0,0),x=0.):  # solido di rotazione da un profilo [(raggio,quota)...]
    R=np.array(prof,float);k=len(R);q=np.arange(n+1)/n*2*np.pi;d=np.gradient(R,axis=0);N2=np.stack([d[:,1],-d[:,0]],1);N2/=np.maximum(np.linalg.norm(N2,axis=1,keepdims=True),1e-6);P=np.stack([np.outer(R[:,0],np.cos(q)),np.repeat(R[:,1:2],n+1,1),-np.outer(R[:,0],np.sin(q))],-1).reshape(-1,3)+np.array(p);N=np.stack([np.outer(N2[:,0],np.cos(q)),np.repeat(N2[:,1:2],n+1,1),-np.outer(N2[:,0],np.sin(q))],-1).reshape(-1,3);L=np.r_[0,np.cumsum(np.hypot(*np.diff(R,axis=0).T))];t=TS.get(m,1.);U=np.stack([np.tile(q*max(R[:,0].max(),.2)/t,k),np.repeat(L/t,n+1)],1);add(P,N,U,griglia(n,k-1),c,m,x)
def urna(x,y,z,s=1.,c=None,n=8):tornito([(.20*s,0),(.20*s,.12*s),(.09*s,.18*s),(.10*s,.28*s),(.24*s,.45*s),(.26*s,.62*s),(.16*s,.72*s),(.18*s,.80*s),(.11*s,1.0*s),(.02*s,1.35*s)],'cemento',MARMO if c is None else c,n,(x,y,z))
def lesena(x,y0,y1,l,p,c,det=1,z=0.):  # pilastro addossato con base e capitello
    box([x,(y0+y1)/2,z+p/2],[l,y1-y0,p],'intonaco2',c,f='xXZ',sub=3.);box([x,y0+.22,z+p/2+.03],[l+.14,.44,p+.08],'cemento',c*.95,f='xXYZ',sub=9)
    for h,e,k in((y1-.14,.20,.28),(y1-.42,.10,.10)):box([x,h,z+p/2+.04],[l+e,k,p+.10],'cemento',c*1.02,f='xXyYZ',sub=9)
    if det:
        for s in(-1,1):tubo([[x+s*(l/2+.02),y1-.36,z+p*.4],[x+s*(l/2+.02),y1-.36,z+p+.10]],.10,'cemento',c,6);disco_fr([x+s*(l/2+.02),y1-.36,z+p+.10],.10,c,6)
def disco_fr(p,r,c,n=12,m='cemento'):q=np.arange(n)/n*2*np.pi;P=np.r_[[[0,0,0]],np.stack([np.cos(q)*r,np.sin(q)*r,0*q],1)]+np.array(p);add(P,[0,0,1],P[:,:2]/2.,[[0,1+i,1+(i+1)%n] for i in range(n)],c,m)
def orologio_(p,r,c=G):  # quadrante tondo ritagliato dal foglio
    u=ruv('orologio',CA);n=20;q=np.arange(n)/n*2*np.pi;P=np.r_[[[0,0,0]],np.stack([np.cos(q)*r,np.sin(q)*r,0*q],1)]+np.array(p);e=.985;cu,cv,ru,rv=(u[0]+u[2])/2,(u[1]+u[3])/2,(u[2]-u[0])/2*e,(u[3]-u[1])/2*e;add(P,[0,0,1],np.r_[[[cu,cv]],np.stack([cu+np.cos(q)*ru,cv+np.sin(q)*rv],1)],[[0,1+i,1+(i+1)%n] for i in range(n)],c*1.25,'cartelli')
def croce(x,y,z,h=1.8):c=col('#2a2d2e');rod([x,y,z],[x,y+h,z],.045,c=c,n=4);rod([x-h*.26,y+h*.68,z],[x+h*.26,y+h*.68,z],.04,c=c,n=4)
def balaustrata(pl,y,h=.95):parapetto_(pl,y,h,'balaustra')
# ───────── piazza
def risseu(xc,zc,y,R):  # mosaico di ciottoli bianchi e neri: la stella dei venti, onde e cornici, un colore per tessera
    bi,ne,ro=G*1.55,G*.30,col('#b0705a')*.9;u0,v0,u1,v1=ruv('risseu',SU);n=32
    def tono(k,i):
        a=(i%n)
        if k==0:return bi
        if k in(1,2,3):return ne if (a%8<4)==(k!=3) else bi  # punte lunghe e corte
        if k==4:return ro if a%2 else ne
        if k==5:return bi
        if k in(6,7):return ne if (a+ (k-6)*2)%4<2 else bi  # onda
        if k==8:return bi
        return ne
    r=np.array([0,.10,.26,.42,.50,.56,.62,.74,.86,.93,1.])*R;P,U,C,F=[],[],[],[]
    for k in range(len(r)-1):
        for i in range(n):
            a,b=i/n*2*math.pi,(i+1)/n*2*math.pi;w=.5*(i%2) if k in(1,2,3) else 0;f=lambda q,s:[xc+math.cos(q)*s,y,zc-math.sin(q)*s];e=len(P);r0,r1=r[k],r[k+1];P+=[f(a,r0),f(a,r1),f(b,r1),f(b,r0)];U+=[[u0+((p[0]-xc)/4.)%1,v0+(v1-v0)*(((p[2]-zc)/2.)%1*.98)] for p in P[-4:]];q=U[-4:];s=U[-4]
            for j in range(4):U[len(U)-4+j]=[(P[len(P)-4+j][0]-xc)/4.,v0+(v1-v0)*min(1,max(0,.5+(P[len(P)-4+j][2]-(zc-math.sin((a+b)/2)*(r0+r1)/2))/2.))]
            C+=[tono(k,i)]*4;F+=[[e,e+1,e+2],[e,e+2,e+3]]
    add(P,[0,1,0],U,F,np.array(C),'suoli',.12)
def fontana(x,z,y):
    c=col('#d2ccbe')*.95
    with fr(x,y,z):
        q=[(math.cos(a)*1.9,-math.sin(a)*1.9) for a in (np.arange(8)+.5)/8*2*math.pi];q=q[::-1];modan(q[::-1],[(0,0),(.34,0),(.34,.16),(0,.18),(0,.20)],'lastre',c*.85,0,chiusa=True);modan(q[::-1],[(-.02,.18),(.02,.30),(-.03,.60),(.09,.68),(.09,.80),(-.22,.80),(-.22,.34)],'cemento',c,0,chiusa=True)
        P=np.array([[a*.90,.66,b*.90] for a,b in q]);add(np.r_[[[0,.66,0]],P],[0,1,0],np.r_[[[0,0]],P[:,[0,2]]],[[0,1+(i+1)%8,1+i] for i in range(8)],col('#24505a')*.6,244);add(np.r_[[[0,.66,0]],P],[0,1,0],np.r_[[[0,0]],P[:,[0,2]]],[[0,1+i,1+(i+1)%8] for i in range(8)],col('#24505a')*.6,244)
        tornito([(.46,.2),(.46,.62),(.30,.72),(.20,1.0),(.24,1.35),(.20,1.42),(.40,1.52),(.92,1.70),(.98,1.80),(.86,1.80),(.30,1.72)],'cemento',c,14);tornito([(.17,1.70),(.12,1.95),(.19,2.15),(.14,2.3),(.46,2.46),(.50,2.53),(.40,2.53),(.12,2.48)],'cemento',c,12)
        with fr(0,2.48,0):  # delfino di bronzo
            b=col('#5d7f72');tubo([[0,0,.02],[.05,.22,.06],[.02,.46,.0],[-.10,.66,-.05],[-.04,.84,-.02]],[.16,.15,.12,.07,.03],'ruggine',b,8);[pian([-.04,.80,-.02],[.0,.10*s+.02,.18*s],[-.16,.12,0],'ruggine',b,nu=1,nv=1) for s in(-1,1)];sfera([.04,.05,.06],.18,'ruggine',b,8,6)
        w=col('#dfeaec')
        for i in range(8):a=(i+.5)*math.pi/4;tubo([[math.cos(a)*r_,h,math.sin(a)*r_] for r_,h in((.95,1.79),(1.06,1.66),(1.14,1.30),(1.18,.68))],[.012,.014,.018,.022],244,w*.8,3)
def aiuola_albero(x,z,y,sp,h):  # albero nella sua tazza di pietra, col sedile
    modan([(x-1.1,z+1.1),(x+1.1,z+1.1),(x+1.1,z-1.1),(x-1.1,z-1.1)],[(0,0),(0,.38),(.10,.40),(.10,.50),(-.28,.50),(-.28,.30)],'cemento',col('#c9c2b2'),y,chiusa=True);pian([x-.85,y+.34,z+.85],[1.7,0,0],[0,0,-1.7],'terra',col('#6b523a'),nu=1,nv=1);PIANTE.append([x,y+.3,z,h,sp])
def piazza():
    y=QY+.03;risseu(XS,-60.6,y,5.4);fontana(XS,-60.6,QY)
    # corsie di lastre chiare che portano alla scalinata e ai due lati
    for a,b in((XS-3.9,XS-3.1),(XS+3.1,XS+3.9)):pian([a,y,-66.1],[b-a,0,0],[0,0,-.02],'lastre',MARMO*.8)
    for x,z,s,h in((10.9,-68.8,'leccio',5.6),(28.6,-68.6,'leccio',5.9)):aiuola_albero(x,z,QY,s,h)
    for x,z,r in((14.4,-63.6,.9),(24.8,-63.6,-.9),(27.4,-61.5,-1.3)):ogg('painted_wooden_bench',[x,QY,z],ry=r,s=1.25,come='panchina',c=G*1.2)
    for x,z in((12.6,-65.6),(26.7,-65.4)):lampione(x,z,QY,1.)
    tavoli(9.9,-64.2,2,'#5a7f8f');lapide()
def lapide():  # cippo ai naviganti e rosa dei cartelli
    with fr(29.3,QY,-64.,ry=-.7):box([0,.2,0],[1.1,.4,.8],'lastre',MARMO*.8);box([0,1.15,0],[.85,1.5,.42],'cemento',MARMO);box([0,1.95,0],[1.,.12,.56],'cemento',MARMO);cart('lapide',[-.38,.75,.215],[.76,0,0],[0,.62,0]);tubo([[0,2.0,0],[0,2.5,0]],[.04,.03],'ruggine',col('#4a4f50'),6);[box([0,2.45-.0*i,0],[.5,.07,.07],'ruggine',col('#4a4f50'),ry=i*math.pi/2,rz=.5,sub=9) for i in range(2)]
# ───────── scalinata a tenaglia
def rampa_x(xa,xb,ya,yb,z,larg,y0,c,bal=True,lam=True):
    """rampa che sale lungo x da (xa,ya) a (xb,yb), col fronte nel piano z e larga verso monte; sotto, il muro scende fino a y0"""
    s=1 if xb>xa else -1;n=round((yb-ya)/.18);al,pe=(yb-ya)/n,abs(xb-xa)/n
    with fr(xa,0,z-larg/2,ry=-s*math.pi/2):gradini(-larg/2,larg/2,ya,0,n,al,pe,'lastre',col('#b7ab98')*.72)
    k=max(2,round(abs(xb-xa)/2.));xs=np.linspace(xa,xb,k+1);ys=np.linspace(ya,yb,k+1);P=np.r_[np.stack([xs,0*xs+y0,0*xs+z],1),np.stack([xs,ys,0*xs+z],1)];F=griglia(k,1);pez(P,[0,0,1],uvm(P,t=2.6),F if s>0 else F[:,::-1],c,'pietra',.3)
    d=np.array([xb-xa,yb-ya,0.]);
    if bal:
        L=np.linalg.norm(d);m=max(1,round(L/2.5))
        for i in range(m):A=np.array([xa,ya+.12,z-.10])+d*i/m;rit('balaustra',A if s>0 else A+d/m,d/m*s,[0,.86,0],MARMO,rep=L/m)
        for i in range(m+1):q=np.array([xa,ya,z-.11])+d*i/m;box([q[0],q[1]+.52,q[2]],[.28,1.04,.28],'cemento',MARMO,f='xXzZ',sub=9);box([q[0],q[1]+1.09,q[2]],[.36,.10,.36],'cemento',MARMO,sub=9)
        for h,t in((.90,.14),(.02,.12)):
            o=np.array([xa,ya+h,z+.02]);b=d if s>0 else -d;o=o if s>0 else o+d;pian(o,b,[0,t,0],'cemento',MARMO,nu=k,nv=1);pian(o+[0,t,0],b,[0,0,-.26],'cemento',MARMO*1.03,nu=k,nv=1);pian(o+[0,0,-.26]+b,-b,[0,t,0],'cemento',MARMO*.9,nu=k,nv=1)
def scalinata():
    piazza();scalinata_()
def scalinata_():
    c=col('#c2b49a')*.92;x0,x1=8.3,30.9;y1,y2=5.9,11.15;zA,zB,zC,zD=-72.9,-76.1,-78.3,-80.5;w=4.2;L=9.0
    # rampa bassa, larga, dal selciato alla prima terrazza
    n=24;al=(y1-QY)/n;pe=(abs(zA)-66.2)/n;gradini(XS-w,XS+w,QY,-66.2,n,al,pe,'lastre',col('#b7ab98')*.74)
    for s in(-1,1):  # fianchi e balaustra della rampa bassa
        x=XS+s*w;P=np.array([[x+s*.34,QY,-66.0],[x+s*.34,QY,zA],[x+s*.34,y1+.3,zA],[x+s*.34,QY+.3,-66.0]]);P=P if s>0 else P[[1,0,3,2]];pez(P,[s,0,0],uvm(P,(s,0,0),2.6),[[0,1,2],[0,2,3]],c,'pietra',.4)
        d=np.array([0,y1-QY,zA+66.2]);m=3
        for i in range(m):A=np.array([x+s*.17,QY+.30,-66.2])+d*i/m;rit('balaustra',A,d/m,[0,.86,0],MARMO)
        for i in range(m+1):q=np.array([x+s*.17,QY,-66.2])+d*i/m;box([q[0],q[1]+.62,q[2]],[.40,1.24,.40],'cemento',MARMO,sub=9);urna(q[0],q[1]+1.24,q[2],.62) if i in(0,m) else None
        for h,t in((1.10,.14),(.16,.14)):o=np.array([x+s*.36,QY+h,-66.2]);pian(o if s>0 else o,d,[0,t,0],'cemento',MARMO,nu=3,nv=1) if s>0 else pian(o+d,-d,[0,t,0],'cemento',MARMO,nu=3,nv=1);o2=np.array([x-s*.02,QY+h,-66.2]);pian(o2+d,-d,[0,t,0],'cemento',MARMO,nu=3,nv=1) if s>0 else pian(o2,d,[0,t,0],'cemento',MARMO,nu=3,nv=1);o3=np.array([x-.02*s,QY+h+t,-66.2]);v=np.array([.38*s,0,0]);pian(o3,v,d,'cemento',MARMO*1.03,nu=1,nv=3) if s>0 else pian(o3+v,-v,d,'cemento',MARMO*1.03,nu=1,nv=3)
        box([x+s*.17,(QY+QY+.30)/2,-66.1],[.34,.3,.4],'cemento',MARMO,sub=9)
    # muro della prima terrazza: archi ciechi, porte dei magazzini
    for a,b in((x0,XS-w-.34),(XS+w+.34,x1)):
        W=b-a;F=[foro(-W/4,.95,0.02,3.0,None,'a',dentro='porta',p=.5),foro(W/4,.95,0.02,3.0,None,'a',p=.5)]
        with fr((a+b)/2,QY,zA):muraglia(W,-.5,y1-QY,F,'pietra',c,cima=False);modan([(-W/2,0),(W/2,0)],[(0,-.35),(.14,-.25),(.14,-.05),(0,0)],'cemento',MARMO,y1-QY)
        balaustrata([(a,zA),(b,zA)],y1)
    pian([x0,y1,zA],[x1-x0,0,0],[0,0,zB-zA],'lastre',col('#b9b1a4')*.75,sub=2.4)
    for s in(-1,1):
        rampa_x(XS+s*1.7,XS+s*L,y1,y2,zB,2.2,y1,c);rampa_x(XS+s*L,XS+s*1.7,y2,YS,zC,2.2,y1,c)
        a,b=sorted((XS+s*L,x0 if s<0 else x1));  # ripiano di volta
        with fr((a+b)/2,y1,zB):muraglia(b-a,0,y2-y1,[foro(0,.62,1.3,3.4,None,'a',p=.4)],'pietra',c,cima=False)
        pian([a,y2,zB],[b-a,0,0],[0,0,zD-zB],'lastre',col('#b9b1a4')*.75,sub=2.4);balaustrata([(a,zB),(b,zB)],y2)
        lampione(XS+s*(L+.9),zB-.9,y2,.85,s=.85);urna(XS+s*1.7,y1+1.1,zB-.11,.55)
        with fr((a+b)/2,y2,zD):muraglia(b-a,0,YS-y2,[],'pietra',c,cima=False)
        cascata(XS+s*7.4,YS+.5,zD+.05,2.6,3.6)
    # testata di mezzo: ninfeo con l'edicola, e il muro del sagrato
    with fr(XS,y1,zC+2.2):
        f=foro(0,1.02,.0,3.9,None,'a',p=1.3,dentro='vuoto');muraglia(3.4,0,YS-y1,[f],'pietra',c*1.04,cima=False);pw([-1.02,0,-1.3],[2.04,0,0],[0,3.95,0],'intonaco2',col('#7fa3b0'));edicola(0,1.75,-1.25,1.15);box([0,.45,-.75],[1.5,.9,.9],'cemento',MARMO);box([0,.92,-.7],[1.7,.10,1.1],'cemento',MARMO)
        stm=lambda:cart('stemma',[-.62,5.6,.03],[1.24,0,0],[0,1.6,0]);box([0,6.4,.0],[1.5,1.9,.05],'cemento',MARMO);stm();lampada([0,3.,.9],.7)
    with fr(XS,y1,zD):muraglia(2*L,0,YS-y1,[],'pietra',c,cima=False)
    pian([XS-1.7,YS,zC+2.2],[3.4,0,0],[0,0,-4.4],'lastre',col('#b9b1a4')*.78,sub=2.);balaustrata([(XS-1.7,zC+2.2),(XS+1.7,zC+2.2)],YS)
    # sagrato
    pian([x0-1.4,YS+.01,zD],[x1-x0+2.8,0,0],[0,0,-7.6],'ciottoli',col('#c6bba8')*.8,sub=2.4);balaustrata([(x0-1.2,zD),(XS-1.7,zD)],YS);balaustrata([(XS+1.7,zD),(x1+1.2,zD)],YS);risseu(XS,-84.3,YS+.04,3.1)
    for s in(-1,1):lampione(XS+s*7.6,-82.,YS,.95,s=.95);PIANTE.append([XS+s*10.6,YS,-82.4,8.5,'cipresso'])
    for t in(.12,.88):lampada([lerp(XS-w,XS+w,t),lerp(QY,y1,.6)+2.2,-70.4],.45)
# ───────── chiesa
def chiesa(x=XS,z=-88.,y=YS):
    gi=col('#e7ba78');cr_=col('#f3ead6');az=col('#a9bfc6');st=stile(gi,0,dec='ricca',h=17.,det=2);st['cor']=cr_
    with fr(x,y,z):
        W,H1,W2,H2=15.6,8.8,8.8,6.4;P_=[-7.2,-4.75,-2.45,2.45,4.75,7.2]
        # ordine di sotto: portale, nicchie coi santi, porticine
        F=[foro(0,1.25,.36,4.7,None,p=.7),foro(-3.6,.72,2.7,5.3,None,'a'),foro(3.6,.72,2.7,5.3,None,'a'),foro(-6.0,.55,.36,2.7,None),foro(6.0,.55,.36,2.7,None),foro(-6.0,.45,4.3,5.9,None,'a'),foro(6.0,.45,4.3,5.9,None,'a')]
        bande(W,[(-1.,1.1,'blocchi',MARMO*.8),(1.1,3.9,'intonaco2',gi),(3.9,6.6,'intonaco2',gi),(6.6,H1,'intonaco2',gi)],F,st)
        for f in F[:1]+F[3:5]:spallette(f,.6 if f is F[0] else .3,cr_,'cemento',False);pian([f['cx']-f['hw'],f['c0'],-.45 if f is F[0] else -.28],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0],'portone',col('#5f3d24')*1.1,nu=1,nv=1,uv=(0,0,1,1));mostra(f,cr_,.24 if f is F[0] else .14,.10)
        for f,q in((F[1],'santo'),(F[2],'santa')):spallette(f,.34,az*.9);cart(q,[f['cx']-f['hw'],f['c0'],-.32],[2*f['hw'],0,0],[0,f['d0']-f['c0'],0]);mostra(f,cr_,.15,.09,chiave=True);box([f['cx'],f['c0']-.12,.12],[1.8,.18,.36],'cemento',cr_,sub=9)
        for f in F[5:]:spallette(f,.25,cr_);vetrata(f['cx']-f['hw'],f['cx']+f['hw'],f['c0'],f['d0'],-.2,2,'#d9d2c0');mostra(f,cr_,.13,.07,base=False)
        for p in P_:lesena(p,.36,H1-1.05,.74,.24,cr_)
        for s in(-1,1):lesena(s*1.72,.36,4.75,.34,.42,cr_);box([s*1.72,4.95,.32],[.62,.3,.8],'cemento',cr_,sub=9)
        # timpano spezzato sul portale con la conchiglia
        for s in(-1,1):sagoma([(s*2.2,5.1),(s*2.2,5.3),(s*1.9,5.55),(s*.95,6.15),(s*.62,6.1),(s*.72,5.9),(s*1.2,5.45),(s*1.4,5.1)][::1 if s>0 else -1],.62,.5,'cemento',cr_,(s*1.5,5.42))
        tornito([(.30,0),(.42,.1),(.30,.24),(.2,.7),(.30,.8),(.12,1.0),(.02,1.2)],'cemento',cr_,8,(0,5.12,.45));box([0,5.02,.32],[4.6,.22,.9],'cemento',cr_,sub=2.4);cart('stemma',[-.55,6.35,.05],[1.1,0,0],[0,1.35,0])
        T=[(0,0),(.10,.0),(.10,.30),(.16,.34),(.16,.72),(.30,.80),(.52,.88),(.52,1.02),(.60,1.08)];G1=[(-W/2,-3.),(-W/2,.18),(W/2,.18),(W/2,-3.)];modan(G1,T,'intonaco',cr_,H1-1.05);dentelli(W+.3,H1-.40,.34,cr_,.14,.14,.14,.34);pian([-W/2-.6,H1+.03,.78],[W+1.2,0,0],[0,0,-1.2],'ardesia',LAV,sub=2.6)
        # ordine di sopra, col finestrone e le volute ai lati
        with fr(0,H1,-.35):
            F2=[foro(0,1.02,1.2,4.6,None,'a'),foro(-2.62,.42,1.7,3.7,None,'a'),foro(2.62,.42,1.7,3.7,None,'a')];bande(W2,[(0,H2,'intonaco2',gi)],F2,st);f=F2[0];spallette(f,.4,cr_);vetrata(-1.02,1.02,1.2,4.6,-.35,2,'#d9d2c0');mostra(f,cr_,.22,.10,chiave=True,base=False);box([0,1.08,.2],[2.9,.18,.5],'cemento',cr_,sub=9);rit('balaustra',[-1.25,.32,.36],[2.5,0,0],[0,.72,0],cr_,dop=False)
            for f in F2[1:]:spallette(f,.3,az*.9);pw([f['cx']-.42,f['c0'],-.28],[.84,0,0],[0,2.,0],'intonaco2',az);mostra(f,cr_,.12,.07,base=False)
            for p in(-4.02,-1.82,1.82,4.02):lesena(p,.0,H2-.75,.60,.20,cr_)
            modan([(-W2/2,-2.),(-W2/2,.14),(W2/2,.14),(W2/2,-2.)],[(0,0),(.08,0),(.08,.22),(.14,.26),(.14,.44),(.34,.56),(.42,.64),(.42,.78)],'intonaco',cr_,H2-.76)
            for s in(-1,1):  # volute
                Q=[(4.4,0),(7.5,0),(7.62,.35),(7.5,.8),(7.12,1.02),(6.72,.92),(6.6,.62)];t=np.linspace(0,1,8);Q+=[(lerp(6.5,4.75,a)-.55*math.sin(a*math.pi)*(1-a),lerp(.75,4.9,a**1.3)) for a in t]+[(4.4,5.0)];Q=[(s*a,b) for a,b in Q];sagoma(Q if s>0 else Q[::-1],-.05,.45,'intonaco',cr_,(s*5.1,1.0));sagoma([(a*.985+s*.02,b*.94+.05) for a,b in (Q if s>0 else Q[::-1])],.0,.06,'intonaco2',gi,(s*5.1,1.0));disco_fr([s*7.02,.55,.04],.34,cr_,12);tubo([[s*7.02,.55,-.5],[s*7.02,.55,.06]],.34,'intonaco',cr_,12);urna(s*7.2,1.05,-.3,1.05,cr_)
            # fastigio curvo con l'occhio e la croce
            t=np.linspace(-1,1,15);Q=[(-4.5,0),(4.5,0),(4.5,.3)]+[(-a*3.9*(1 if abs(a)<.99 else 1.05),.35+2.15*(math.cos(a*math.pi/2)**.75)+.25*(1-abs(a))) for a in t]+[(-4.5,.3)]
            with fr(0,H2,0):
                sagoma(Q,.12,.6,'intonaco2',gi,(0,.9));P=[(a,b) for a,b in Q[3:-1]]
                for (a0,b0),(a1,b1) in zip(P,P[1:]):n=np.array([-(b1-b0),(a1-a0)]);n=-n/np.linalg.norm(n);o=np.array([a1,b1,.32]);d=np.array([a0-a1,b0-b1,0]);v=np.array([*(-n if n[1]<0 else n),0])*.22;pian(o,d,v,'intonaco',cr_,nu=1,nv=1);pian(o+v,d,[0,0,-.9],'ardesia',LAV,nu=1,nv=1);pian(o-[0,0,.2],d,[0,0,.2],'intonaco',cr_*.8,nu=1,nv=1)
                spallette({'cx':0,'hw':.62,'c0':.75,'d0':1.99,'f':'o'},-.06,cr_);disco_fr([0,1.37,.145],.74,cr_,18);cart('madonna',[-.42,.82,.17],[.84,0,0],[0,1.1,0]);[urna(s*4.3,.35,-.12,.95,cr_) for s in(-1,1)];tornito([(.42,0),(.42,.2),(.22,.3),(.26,.6),(.1,.75)],'cemento',cr_,8,(0,2.75,-.15));croce(0,3.4,-.15,2.)
        # navata, cappelle laterali, finestroni
        L=19.;hn=10.6
        for s in(-1,1):
            with fr(s*5.6,0,-L/2-.4,ry=s*math.pi/2):
                F=[foro(q,.75,7.0,9.4,None,'a') for q in(-6.2,-2.1,2.1)];banda(L,5.4,hn,F,st,passo=3.2)
                for f in F:spallette(f,.3,cr_);vetrata(f['cx']-.75,f['cx']+.75,7.0,9.4,-.26,2,'#d9d2c0');mostra(f,cr_,.14,.06,base=False)
                modan([(-L/2,0),(L/2,0)],P_GUSCIO,'intonaco',cr_,hn-.42)
            with fr(s*7.6,0,-L/2-.6,ry=s*math.pi/2):  # cappelle basse
                F=[foro(q,.5,3.2,4.6,None,'o') for q in(-6.6,-2.2,2.2,6.6)];[f.update(d0=4.2,c0=3.2) for f in F];banda(L-1,-1,5.6,F,st,passo=3.4);[(spallette(f,.25,cr_),vetrata(f['cx']-.5,f['cx']+.5,3.2,4.2,-.22,2)) for f in F];[box([q,2.7,.18],[.6,5.4,.5],'intonaco2',gi*.95,f='xXYZ',sub=3) for q in(-8.8,-4.4,0,4.4,8.8)]
            A=[s*8.1,5.5,-.4];pian(A if s>0 else [A[0],A[1],-L-.4],[0,0,-L*s],[-s*2.6,1.5,0],'ardesia',col('#b9bcc4',.6),sub=2.4)
            A=[s*6.1,hn-.1,-.35];pian(A if s>0 else [A[0],A[1],-L-.6],[0,0,-(L+.2)*s],[-s*6.1,3.3,0],'ardesia',col('#b9bcc4',.6),sub=2.4)
        with fr(0,0,-L-.6,ry=math.pi):banda(15.2,0,hn+2,[],st,passo=5)
        # cupola su tamburo ottagonale
        with fr(0,hn-.4,-13.4):
            r=4.5;a=2*r*math.tan(math.pi/8);hd=5.6
            for i in range(8):
                with fr(0,0,0,ry=i*math.pi/4+1e-3):
                    with fr(0,0,r):
                        f=foro(0,.62,2.0,4.4,None,'a');banda(a,0,hd,[f],{**st,'det':1});spallette(f,.3,cr_);vetrata(-.62,.62,2.,4.4,-.26,2,'#d9d2c0');mostra(f,cr_,.16,.07,base=False,n=6);box([-a/2,hd/2,.02],[.62,hd,.24],'intonaco2',cr_,f='xXZ',sub=3)
            q=[(math.cos(t)*r/math.cos(math.pi/8),-math.sin(t)*r/math.cos(math.pi/8)) for t in (np.arange(8)+.5)*math.pi/4];modan(q,[(0,0),(.10,.05),(.10,.25),(.40,.42),(.46,.60)],'intonaco',cr_,hd-.5,chiusa=True)
            n=16;R=[(r+.42,0),(r+.28,.9),(r-.10,2.1),(r-.9,3.4),(r-1.95,4.5),(r-3.2,5.3),(.9,5.55)]
            tornito(R,'ardesia',col('#aeb6ba',.72),n,(0,hd+.05,0))
            for i in range(8):t=(i+.5)*math.pi/4;tubo([[math.cos(t)*(b+.03),hd+.05+h,-math.sin(t)*(b+.03)] for b,h in R],.10,'ardesia',col('#c9ccc8',.8),4)
            with fr(0,hd+5.5,0):  # lanternino
                tornito([(1.05,0),(1.05,.25),(.8,.3)],'cemento',cr_,12)
                for i in range(8):t=i*math.pi/4;box([math.cos(t)*.72,1.15,math.sin(t)*.72],[.2,1.9,.2],'cemento',cr_,ry=-t,f='xXzZ',sub=9)
                tornito([(.5,.3),(.5,2.1)],LAMPA,col([1,.8,.5])*.5,8);tornito([(.95,2.05),(1.0,2.25),(.85,2.3),(.72,2.8),(.35,3.25),(.10,3.4)],'ardesia',col('#aeb6ba',.72),12);sfera([0,3.55,0],.17,'ruggine',col('#b8923c'),8,6);croce(0,3.6,0,1.5)
            lampada([0,4.,r+3.],.8);lampada([-r-3.,4.,0],.6);lampada([r+3.,4.,0],.6)
        campanile(-10.7,-3.4,gi,cr_,st)
        for q in(-3.6,3.6):lampada([q,1.2,2.6],.95)  # facciata illuminata dal basso
        lampada([0,H1+.8,2.4],1.0);lampada([0,5.,3.],.5)
        box([0,.18,1.1],[6.4,.36,2.4],'lastre',MARMO*.8,sub=2.4);box([0,.09,1.9],[7.6,.18,2.8],'lastre',MARMO*.75,sub=2.4);box([0,.0,-.2],[W+.8,.72,1.2],'lastre',MARMO*.72,f='xXYZ',sub=2.4)
def campanile(cx,cz,gi,cr_,st,a=4.9):
    k=col('#e2a888');s1={**st,'c':k,'h':30.,'pal':0}
    with fr(cx,0,cz):
        for ax in range(4):
            with fr(0,0,0,ry=ax*math.pi/2+1e-3):
                with fr(0,0,a/2):
                    F=[foro(0,.32,6.,7.6,None),foro(0,.32,12.,13.6,None)];bande(a,[(-3,1.2,'blocchi',MARMO*.8),(1.2,4.6,'intonaco2',k),(4.6,9.4,'intonaco2',k),(9.7,14.6,'intonaco2',k),(14.9,19.4,'intonaco2',k)],F,s1,cw=.62)
                    for f in F:spallette(f,.3,cr_);vetrata(-.32,.32,f['c0'],f['d0'],-.25,0,'#3a332c');mostra(f,cr_,.13,.06,base=False)
                    for h in(9.4,14.6):box([0,h+.15,.03],[a+.1,.3,.16],'intonaco',cr_,f='yYZ',sub=9)
                    disco_fr([0,17.1,.03],1.62,cr_,20,'intonaco');orologio_([0,17.1,.06],1.42)
                    b=foro(0,1.02,20.6,24.6,None,'a');bande(a,[(19.9,25.6,'intonaco2',gi)],[b],s1);spallette(b,.55,cr_);mostra(b,cr_,.2,.08,chiave=True);rit('balaustra',[-1.02,20.6,-.2],[2.04,0,0],[0,.8,0],cr_)
                    for s in(-1,1):lesena(s*(a/2-.42),20.,25.,.52,.14,cr_,0)
        q=[(-a/2,a/2),(a/2,a/2),(a/2,-a/2),(-a/2,-a/2)];modan(q,P_RICCO,'intonaco',cr_,19.4,chiusa=True);modan(q,P_RICCO,'intonaco',cr_,25.2,chiusa=True);pian([-a/2,20.4,a/2],[a,0,0],[0,0,-a],'lastre',MARMO*.7,nu=1,nv=1);pian([-a/2,19.98,a/2+.3],[a,0,0],[0,0,-.4],'ardesia',LAV,nu=1,nv=1)
        for h,r in((24.2,.62),):tornito([(.05,1.0),(.22,.98),(.34,.8),(.40,.4),(.56,.06),(.62,0),(.55,0)],'ruggine',col('#8a7440'),12,(0,22.6,0));rod([-1.4,23.7,0],[1.4,23.7,0],.07,'assi',col('#6a4a30'),4)
        with fr(0,25.77,0):  # tamburino ottagono, cupolino a bulbo, lanterna e croce
            [urna(sx*(a/2-.25),0,sz*(a/2-.25),1.15,cr_,6) for sx in(-1,1) for sz in(-1,1)];r=1.95;b=2*r*math.tan(math.pi/8)
            for i in range(8):
                with fr(0,0,0,ry=i*math.pi/4+1e-3):pian([-b/2,0,r],[b,0,0],[0,2.1,0],'intonaco2',gi,nu=1,nv=1);cart('sfiato',[-.3,.55,r+.02],[.6,0,0],[0,1.1,0],cr_*.6) if i%2==0 else None
            tornito([(r+.1,2.0),(r+.42,2.12),(r+.42,2.3),(r+.2,2.35)],'intonaco',cr_,16);tornito([(r+.25,2.32),(r+.38,2.9),(r+.18,3.7),(r-.5,4.5),(r-1.2,5.0),(.5,5.35),(.42,5.7)],'ruggine',col('#6f9c8c'),16);tornito([(.44,5.65),(.40,6.3),(.55,6.35),(.42,6.7),(.12,7.0),(.05,7.4)],'ruggine',col('#6f9c8c'),8);sfera([0,7.5,0],.2,'ruggine',col('#c39a3e'),8,6);croce(0,7.6,0,1.9)
        lampada([0,22.,3.9],.9);lampada([-3.9,22.,0],.7);lampada([3.9,22.,0],.7);lampada([0,22.4,0],.8);lampada([0,2.,5.],.8)
def oratorio(x,z,y,ry=0.):  # chiesetta in alto, con la facciata mossa e il campaniletto a vela
    c=col('#eadfca');k=col('#d58f78');st=stile(c,4,dec='ricca',h=9.,det=1);st['cor']=k
    with fr(x,y,z,ry=ry):
        W,Hh=7.4,6.4;F=[foro(0,.85,.05,3.2,None,'a'),foro(-2.3,.42,1.4,2.9,None),foro(2.3,.42,1.4,2.9,None),foro(0,.62,4.4,5.64,None,'o')];bande(W,[(-3.,.0,'pietra',col('#a99d88')),(.0,3.6,'intonaco2',c),(3.6,Hh,'intonaco2',c)],F,st);f=F[0];spallette(f,.4,k);pian([-.85,.05,-.35],[1.7,0,0],[0,3.2,0],'portone',col('#5d6f5a')*1.1,nu=1,nv=1,uv=(0,0,1,1));mostra(f,k,.18,.08)
        for f in F[1:3]:spallette(f,.25,k);vetrata(f['cx']-.42,f['cx']+.42,1.4,2.9,-.22,2);inferriata(f)
        f=F[3];spallette(f,.25,k);vetrata(-.62,.62,4.4,5.64,-.22,2);[lesena(p,0,Hh-.6,.5,.14,k,0) for p in(-3.4,-1.35,1.35,3.4)];modan([(-W/2,-1.),(-W/2,.08),(W/2,.08),(W/2,-1.)],P_RICCO,'intonaco',k,Hh-.6)
        t=np.linspace(-1,1,11);Q=[(-3.7,0),(3.7,0)]+[(-a*3.1,.3+1.9*(1-abs(a)**1.6)) for a in t];
        with fr(0,Hh,0):sagoma(Q,.05,.45,'intonaco2',c,(0,.8));sagoma([(-.2,1.9),(.2,1.9),(.2,2.0),(-.2,2.0)],.05,.4,'intonaco',k);croce(0,2.2,-.15,1.3);[urna(s*3.5,.05,-.15,.7,k,6) for s in(-1,1)]
        d=11.
        for s in(-1,1):
            with fr(s*W/2,0,-d/2,ry=s*math.pi/2):f=foro(0,.5,3.,4.6,None,'a');bande(d,[(-3,0,'pietra',col('#a99d88')),(0,Hh-.3,'intonaco2',c*.97)],[f],st);spallette(f,.25,k);vetrata(-.5,.5,3.,4.6,-.2,2)
            A=[s*(W/2+.3),Hh-.45,-.2];pian(A if s>0 else [A[0],A[1],-d],[0,0,-(d-.2)*s],[-s*(W/2+.3),2.2,0],'ardesia',col('#b9bcc4',.6),sub=2.6)
        with fr(-2.6,Hh+.2,-3.2):  # campanile a vela
            f=foro(0,.45,.9,2.3,None,'a');banda(1.9,-1.,3.,[f],st)
            with fr(0,0,-.5,ry=math.pi):banda(1.9,-1.,3.,[f],st)
            spallette(f,.5,k);[pian([s*.95,-1.,0 if s>0 else -.5],[0,0,-.5*s],[0,4.,0],'intonaco2',c,nu=1,nv=1) for s in(-1,1)];[pian([s*1.1,2.95,.1] if s>0 else [-1.1,2.95,-.6],[0,0,-.7*s],[-s*1.1,.6,0],'ardesia',LAV,nu=1,nv=1) for s in(-1,1)];tornito([(.05,.5),(.17,.45),(.22,.15),(.30,0)],'ruggine',col('#8a7440'),8,(0,1.35,-.25))
        lampada([0,3.2,2.6],.95);lampada([-3.,1.,2.],.4);box([0,.0,.9],[4.,.3,1.8],'lastre',MARMO*.8,sub=2.4)
