# ───────── forte spagnolo di pietra corallina col faro, mulino da zucchero, scogliere di calcare scavate dal mare, isolotti. Gira nell'ambito di mondo_tropici.py
FC=(-148.,-13.,.12);PB,PC_=col('#cdbd98')*1.02,col('#dccda8')
def _poli(a=12.5,b=17.,f=5.2,s=8.):  # quadrato coi bastioni a punta agli angoli, in senso antiorario visto dall'alto (x, z verso il mare)
    P=[]
    for k in range(4):
        r=math.pi/4+k*math.pi/2;R=lambda x,z:(x*math.cos(k*math.pi/2)-z*math.sin(k*math.pi/2),x*math.sin(k*math.pi/2)+z*math.cos(k*math.pi/2));P+=[R(a,s-.4),R(b,s-1.2),R(b+2.2,b+2.2),R(s-1.2,b),R(s-.4,a)]
    return P
def _fuori(P,o):  # poligono spostato in fuori di o
    n=len(P);R=[]
    for i in range(n):
        a,b,c=(np.array(P[(i+j)%n]) for j in(-1,0,1));u,v=b-a,c-b;u/=np.linalg.norm(u);v/=np.linalg.norm(v);nu,nv=np.array([u[1],-u[0]]),np.array([v[1],-v[0]]);k=nu+nv;k/=max(np.linalg.norm(k),1e-6);R.append(b+k*o/max(.35,float(k@nu)))
    return R
def muro_p(P0,P1,y0,y1,m,c,sub=2.4,chi=None):  # parete fra due poligoni a due quote
    n=len(P0)
    for i in range(n):
        if chi is not None and i not in chi:continue
        j=(i+1)%n;quadr([P0[j][0],y0,P0[j][1]],[P0[i][0],y0,P0[i][1]],[P1[i][0],y1,P1[i][1]],[P1[j][0],y1,P1[j][1]],m,c,sub=sub)
def garitta(x,z,y):  # torretta della sentinella, a sbalzo sulla punta
    with fr(x,y,z):
        tubo([[0,-2.0,0],[0,-1.2,0],[0,-.35,0],[0,0,0]],[.12,.55,1.0,1.12],'conci',PC_,12,t=2.7);tubo([[0,-.05,0],[0,.14,0]],1.20,'cemento',PC_,12)
        n=12;q=np.arange(n)/n*2*np.pi
        for i in range(n):
            a,b=q[i],q[i]+2*np.pi/n;f=lambda t,yy:[math.sin(t)*1.0,yy,math.cos(t)*1.0];buco=i%3==0
            for y0,y1 in(((.12,2.25),) if not buco else((.12,1.05),(1.75,2.25))):quadr(f(a,y0),f(b,y0),f(b,y1),f(a,y1),'blocchi',PB*1.05,sub=2.)
            if buco:m=(a+b)/2;pian([math.sin(a)*.86,1.05,math.cos(a)*.86],[(math.sin(b)-math.sin(a))*.86,0,(math.cos(b)-math.cos(a))*.86],[0,.7,0],VETRO,col('#1c1a16'),nu=1,nv=1,uv=(0,0,1,1),x=.98)
        tubo([[0,2.22,0],[0,2.36,0],[0,2.42,0]],[1.16,1.22,1.10],'cemento',PC_,12);sfera([0,2.40,0],1.08,'intonaco2',col('#efe6cf'),12,6,1.05,giu=1e-6);tubo([[0,3.45,0],[0,3.65,0]],[.16,.10],'cemento',PC_,7);sfera([0,3.78,0],.17,'cemento',PC_,7,5)
def cannone(x,z,y,ry):ogt('cannone',[x,y,z],ry=ry,s=1.35,c=G*1.35)
def forte():
    x,z,ry=FC;P=_poli();y0=1.0;y1=15.4;yt=y1-1.35;c=PB
    CASE.extend([(x,z,21.),(x+15,z+14,8.),(x-15,z+14,8.),(x+15,z-14,8.),(x-15,z-14,8.)])
    with fr(x,0,z,ry=ry):
        A=_fuori(P,2.3);B=_fuori(P,.35);n=len(P);muro_p(A,B,y0,12.6,'blocchi',c,2.6);muro_p(_fuori(P,.62),_fuori(P,.62),12.55,12.95,'cemento',PC_,4.);muro_p(_fuori(P,.35),_fuori(P,.62),12.35,12.55,'cemento',PC_*.8,4.);muro_p(_fuori(P,.62),_fuori(P,.18),12.95,13.1,'cemento',PC_,4.)
        # parapetto: pieno, con le bocche dei cannoni sui lati verso il mare
        V0=[np.array(q) for q in _fuori(P,.18)];cann=[]
        for i in range(n):
            j=(i+1)%n;a,b=V0[i],V0[j];d=b-a;L=np.linalg.norm(d);d=d/L;nn=np.array([d[1],-d[0]]);r=math.atan2(nn[0],nn[1]);mare=nn[1]>-.25;k=0 if L<4 or not mare else max(1,int(L//4.4));t=[(q+.5)*L/k for q in range(k)] if k else [];s=0.
            for q in t+[None]:
                e=(q-.62) if q is not None else L;m=(a+d*(s+e)/2)-nn*.55;box([m[0],(13.1+y1)/2,m[1]],[e-s,y1-13.1,1.1],'blocchi',c*1.03,ry=r,f='xXYzZ',sub=2.4)
                box([m[0],y1+.06,m[1]],[e-s+.04,.14,1.24],'cemento',PC_,ry=r,f='xXYzZ',sub=3.)
                if q is not None:p=a+d*q-nn*.55;box([p[0],13.1+.35,p[1]],[1.26,.70,1.1],'blocchi',c*1.03,ry=r,f='YzZ',sub=9);cann.append((a+d*q-nn*1.55,r));s=q+.62
        for p,r in cann:cannone(p[0],p[1],yt-.55,r)
        # terrapieno
        I=np.array(_fuori(P,-.8));K=[[0,1+(i+1)%n,1+i] if I[(i+1)%n][1]*I[i][0]-I[(i+1)%n][0]*I[i][1]>0 else [0,1+i,1+(i+1)%n] for i in range(n)];PT_=np.r_[[[0,yt-.55,0]],np.stack([I[:,0],0*I[:,0]+yt-.55,I[:,1]],1)];K=[q if np.cross(PT_[q[1]]-PT_[q[0]],PT_[q[2]]-PT_[q[0]])[1]>0 else [q[0],q[2],q[1]] for q in K];add(PT_,[0,1,0],np.r_[[[0,0]],I]/3.,K,LAS*.95,'lastre')
        yy=yt-.55
        for k in range(4):q=P[k*5+2];garitta(q[0]*.985,q[1]*.985,13.1)
        # corpo di guardia: basso, bianco, col portico; pozzo; palle di cannone
        with fr(-1.5,yy,-5.2):
            w,d,h=13.,5.2,3.5;fo=[(q-.55,q+.55,0,2.4) for q in(-4.8,0,4.8)]+[(q-.42,q+.42,1.,2.2) for q in(-2.4,2.4)];muro(w,h,fo,'intonaco2',col('#f1e9d4'),passo=1.8,sp=lambda X,Y:np.clip(.8*np.exp(-Y/.6),0,1));[porta(f[0],f[1],2.4,.25,'#5a3f28') if f[2]==0 else finestra(*f,PC_*1.1,'#5a4a33','aperta','#efe6cf',1) for f in fo]
            for s in(-1,1):
                with fr(s*w/2,0,-d/2,ry=s*math.pi/2):muro(d,h,[],'intonaco2',col('#f1e9d4'),passo=2.4)
            with fr(0,0,-d,ry=math.pi):muro(w,h,[],'intonaco2',col('#f1e9d4'),passo=3.)
            tetto_a([(-w/2-.45,w/2+.45,-d-.45,.45,h-.05),(-w/2+d/2,w/2-d/2,-d/2,-d/2,h+1.7)],('lamiera',col('#a8412f')),BIANCO,sotto=(-w/2,w/2,-d,0));[lume_(q,2.75,.3,.7) for q in(-2.4,2.4)]
        with fr(7.4,yy,-2.):tubo([[0,0,0],[0,.8,0],[0,.9,0]],[.85,.85,.95],'pietra',PC_,12);disco([0,.7,0],.8,VERN,col('#10201f'),12);[rod([s*.8,.8,0],[s*.8,2.2,0],.05,'assi',col('#6a543c')) for s in(-1,1)];rod([-.95,2.2,0],[.95,2.2,0],.05,'assi',col('#6a543c'))
        for a,b in((3.6,5.),(-8.2,3.)):[sfera([a+(i-(3-j)/2)*.27+.0,yy+.12+j*.20,b+(k-(3-j)/2)*.27],.13,'ruggine',col('#2a2c2c'),6,4) for j in range(3) for i in range(4-j) for k in range(4-j)]
        rod([-9.6,yy,9.6],[-9.6,yy+11.,9.6],.09,'assi',BIANCO,7)
        with fr(0,0,0,ry=0):bandiera(-9.5,yy+10.9,9.6,3.8,2.2)
        # porta verso il paese, con la rampa
        with fr(12.85 if 0 else 0,0,-12.9-0,ry=math.pi):
            muro(6.6,6.2,[(-1.5,1.5,0,3.6)],'conci',PC_,y0=0.,passo=1.6) if 0 else None
        for q in((0,8),(-7,12),(9,9),(-12,-3),(12,-8)):lampada([q[0],yy+3.,q[1]],.7)
        for a,b in((-14.,17.4),(0.,15.6),(14.,17.4)):lampada([a,6.5,b+3.],1.0)
    global YF;YF=yt-.55
    # banano e palme nel cortile
    for a,b in((-6,6.5),(8,-7)):q=(x+a*math.cos(ry)+b*math.sin(ry),z-a*math.sin(ry)+b*math.cos(ry));pianta('cocco2',q[0],q[1],.8,y=YF)
def faro_t():  # torre tonda bianca a fasce rosse sul terrapieno del forte
    x,z=FC[0]+2.2,FC[1]+4.2;y=YF;LH[:]=[x,y,z,y+17.95];ro,bi=col('#c93a28'),col('#f6f1e3')
    with fr(x,y,z):
        tubo([[0,0,0],[0,1.5,0],[0,1.6,0],[0,1.9,0]],[3.1,2.95,3.15,2.7],'conci',PC_,24,t=2.7)
        Y=np.linspace(1.9,14.6,8);R=np.array([2.55-1.05*((q-1.9)/12.7)**.8 for q in Y])
        for i in range(7):tubo([[0,Y[i],0],[0,(Y[i]+Y[i+1])/2,0],[0,Y[i+1],0]],[R[i],(R[i]+R[i+1])/2,R[i+1]],'intonaco',ro if i%2 else bi,24)
        for h_,a in((4.6,.2),(8.2,.2+math.pi),(11.6,.2)):
            r=float(np.interp(h_,Y,R))
            with fr(math.sin(a)*(r-.02),h_,math.cos(a)*(r-.02),ry=a):box([0,0,0],[.95,1.5,.22],'cemento',PC_*1.08,f='xXyYZ');vetro(-.30,.30,-.55,.55,.125,0,'#efe6cf')
        with fr(0,1.55,2.62,ry=0):porta(-.55,.55,2.1,.05,'#2f6f8f');box([0,2.2,.06],[1.5,.18,.3],'cemento',PC_)
        for i in range(4):box([0,1.5-.36*i-.18,3.1+.32*i],[1.6,.38,.34],'conci',PC_,f='xXYZ')
        tubo([[0,14.4,0],[0,14.7,0],[0,15.1,0],[0,15.15,0]],[1.55,1.75,2.45,2.5],'cemento',PC_*1.08,24);tubo([[0,15.15,0],[0,15.42,0]],2.5,'cemento',PC_*1.08,24);disco([0,15.42,0],2.5,'cemento',PC_,24)
        for i in range(16):a=i*math.pi/8;rod([math.sin(a)*2.36,15.42,math.cos(a)*2.36],[math.sin(a)*2.36,16.45,math.cos(a)*2.36],.028,c=bi,n=4)
        for q in(15.78,16.12,16.45):tubo([[math.cos(t)*2.36,q,math.sin(t)*2.36] for t in np.linspace(0,2*math.pi,25)],.026,'ruggine',bi,4)
        tubo([[0,15.42,0],[0,16.35,0],[0,16.42,0]],[1.55,1.55,1.68],'intonaco',ro,16);disco([0,16.42,0],1.68,'cemento',bi,16)
        for i in range(8):a=i*math.pi/4+.2;rod([math.sin(a)*1.5,16.4,math.cos(a)*1.5],[math.sin(a)*1.5,19.55,math.cos(a)*1.5],.045,c=ro,n=5)
        for q in(17.45,18.5):tubo([[math.cos(t)*1.5,q,math.sin(t)*1.5] for t in np.linspace(0,2*math.pi,25)],.025,'ruggine',ro,4)
        tubo([[0,16.42,0],[0,16.6,0]],[.6,.45],'ruggine',col('#8a7440'),10);tubo([[0,19.5,0],[0,19.62,0],[0,19.7,0]],[1.75,1.85,1.70],'ruggine',ro,16);sfera([0,19.68,0],1.66,'lamiera',ro,16,6,.72,giu=1e-6);disco([0,19.52,0],1.7,'ruggine',bi*.7,16,-1);tubo([[0,20.8,0],[0,21.2,0]],[.28,.16],'ruggine',ro,8);sfera([0,21.3,0],.2,'ruggine',ro,7,5);rod([0,21.4,0],[0,23.2,0],.03);lampada([0,14.,4.5],.8);lampada([0,3.6,3.9],.8)
def mulino(x=118.,z=-128.):  # torre da zucchero: cono di corallo, cappuccio di legno, quattro pale; accanto la casa delle caldaie col camino
    y=hh(x,z)-.4;c=PB
    with fr(x,y,z,ry=.22):
        Y=np.linspace(0,9.2,6);tubo([[0,q,0] for q in np.r_[-2,Y]],np.r_[4.35,np.interp(Y,[0,9.2],[4.1,2.75])],'pietra',c,22);tubo([[0,9.1,0],[0,9.5,0]],[2.95,2.95],'cemento',PC_,22)
        for a in(0,math.pi*.55,-math.pi*.6):
            with fr(math.sin(a)*3.9,0,math.cos(a)*3.9,ry=a):box([0,1.3,.0],[1.9,2.9,.6],'conci',PC_,f='xXyYZ');pian([-.6,0,.32],[1.2,0,0],[0,2.3,0],'portone' if a==0 else VETRO,col('#6a4a30') if a==0 else col('#241d14'),nu=1,nv=1,uv=(0,0,1,1),x=.97)
        for a,h_ in((.9,5.4),(-1.,6.2),(2.6,5.8)):
            r=float(np.interp(h_,Y,np.interp(Y,[0,9.2],[4.1,2.75])))
            with fr(math.sin(a)*r,h_,math.cos(a)*r,ry=a):box([0,0,0],[1.0,1.3,.3],'conci',PC_,f='xXyYZ');pian([-.3,-.45,.16],[.6,0,0],[0,.9,0],VETRO,col('#241d14'),nu=1,nv=1,uv=(0,0,1,1),x=.97)
        tubo([[0,9.5,0],[0,10.1,0],[0,11.6,0],[0,12.9,0]],[3.15,2.9,1.7,.15],'tavole',col('#8d7355'),16,t=1.7);sfera([0,12.95,0],.22,'assi',col('#6a543c'),7,5)
        J=np.array([0,10.5,3.6]);rod([0,10.4,0],J+[0,.05,.35],.20,'assi',col('#6a543c'),8);sfera(J+[0,.05,.3],.34,'assi',col('#5a4632'),8,6)
        for k in range(4):
            with fr(*J,rz=.45+k*math.pi/2):
                asta([0,0,.2],[0,7.2,.2],.17,col('#7a6248'),'assi');asta([.95,1.5,.12],[.95,7.0,.12],.07,col('#8d7558'),'assi');[asta([-.05,q,.18],[.98,q,.12],.055,col('#8d7558'),'assi') for q in np.arange(1.5,7.1,.55)]
                if k!=2:
                    for s in(1,-1):n=5;u=np.linspace(0,1,n+1);P=np.r_[np.stack([0*u+.06,1.6+5.3*u,.24+0*u],1),np.stack([0*u+.92,1.6+5.3*u,.20+.10*np.sin(u*9)],1)];F=griglia(n,1);add(P,[0,0,s],np.stack([P[:,0],P[:,1]],1)/2,F[:,::-1] if s>0 else F,col('#e2d6ba'),'tessuto')
        # casa delle caldaie e camino
        with fr(8.6,0,-4.):
            w,d,h=8.,5.4,3.4;fo=[(q-.7,q+.7,0,2.2) for q in(-2.3,2.3)]+[(-.5,.5,1.,2.2)];muro(w,h,fo,'pietra',c,y0=-2.,passo=1.8);[(arco(f[0],f[1],f[3],.6,.4,'conci',PC_),spalle(*f,.4,'conci',PC_),pian([f[0],f[2],-.38],[f[1]-f[0],0,0],[0,f[3]-f[2],0],VETRO,col('#241d14'),nu=1,nv=1,uv=(0,0,1,1),x=.97)) for f in fo]
            for s in(-1,1):
                with fr(s*w/2,0,-d/2,ry=s*math.pi/2):muro(d,h,[],'pietra',c,y0=-2.,passo=2.2)
            with fr(0,0,-d,ry=math.pi):muro(w,h,[],'pietra',c,y0=-2.,passo=2.6)
            tetto_a([(-w/2-.4,w/2+.4,-d-.4,.4,h-.05),(-w/2+d/2,w/2-d/2,-d/2,-d/2,h+1.8)],RUGG,col('#8d7a60'),sotto=(-w/2,w/2,-d,0));tubo([[w/2+1.6,-2,-d/2],[w/2+1.6,3.,-d/2],[w/2+1.6,9.6,-d/2],[w/2+1.6,9.9,-d/2]],[1.0,.85,.58,.72],'mattoni',col('#b08468'),8,t=1.7)
            V['fumo'].append(r2(mondo([w/2+1.6,10.,-d/2])));lampada([0,2.6,1.2],.8)
        for i in range(3):ogg('barile',[3.6+i*.8-1.48,.4,3.4+1.56])
    CASE.extend([(x,z,6.5),(x+8.5,z-7,6.5)])
# ───────── scogliere: le scansioni di falesia piegate lungo la costa, con la grotta di battente a filo d'acqua
def scogliere():
    for lato,xa,xb in((-1,-101.,-402.),(1,292.,545.)):
        X=np.linspace(xa,xb,1700);Z=coast(X);s=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Z)))];tx=np.gradient(X,s);tz=np.gradient(Z,s);p=0.;i=0 if lato>0 else 2
        while p<s[-1]-24:
            tag,sc=[('falesia2',.95),('falesia4',.62),('falesia2',.80),('falesia1',.62)][i%4];sp=(i//2)%2;i+=1;sc*=rnd(1.12,.92);o=np.load(f'{OBJ}/{tag}.npz');P=o['P'].astype(float);x0,x1=P[:,0].min(),P[:,0].max();z0,z1=P[:,2].min(),P[:,2].max();y0=P[:,1].min();Lp=(x1-x0)*sc;u=(P[:,0]-x0)*sc;u=Lp-u if (lato<0)!=bool(sp) else u
            nb=26;q=np.clip((u/Lp*nb).astype(int),0,nb-1);top=np.array([P[q==j,1].max() if (q==j).any() else np.nan for j in range(nb)]);top=np.where(np.isnan(top),np.nanmean(top),top);top=np.convolve(np.pad(top,1,'edge'),[.25,.5,.25],'valid');tp=np.interp(u/Lp*nb-.5,np.arange(nb),top)
            a=p+u;cx,cz=np.interp(a,s,X),np.interp(a,s,Z);nx=-np.interp(a,s,tz)*lato;nz=np.interp(a,s,tx)*lato;l=np.hypot(nx,nz);nx/=l;nz/=l;e=np.minimum(u,Lp-u)/Lp;yn=(P[:,1]-y0)/(tp-y0);ht=np.maximum(H(cx-nx*11,cz-nz*11),2.2);Y=-1.6+yn*(ht+1.8)
            din=-2.2+(z1-P[:,2])*(11./(z1-z0))+6.*(1-ss(0,.13,e));din=din+3.1*np.exp(-((Y-.75)/1.05)**2)*(.55+.6*fbm(a*.11,a*0+2.,2))   # il mare ha scavato sotto
            W=np.stack([cx-nx*din,Y,cz-nz*din],1);I=o['I'].reshape(-1,3);I=I[:,::-1] if sp else I;f=np.cross(W[I[:,1]]-W[I[:,0]],W[I[:,2]]-W[I[:,0]]);_,inv=np.unique(np.round(P,2),axis=0,return_inverse=True);inv=inv.reshape(-1);N=np.zeros((inv.max()+1,3));[np.add.at(N,inv[I[:,j]],f) for j in range(3)];add(W,N[inv]+1e-9,np.clip(o['U'],.003,.997),I,np.array([.50,.465,.385])*rnd(1.08,.90),tag);p+=Lp*.84
    for i in range(150 if not SV else 80):
        x=rnd(-104,-330) if i%3 else rnd(290,520);z=float(coast(x))+rnd(5.,-2.5);s=rnd(1,.0)**2.4
        if any(math.hypot(p[0]-x,p[1]-z)<9 for m in MOLE for p in m[:3]):continue
        ROCCE.append([x,rnd(.7,-1.0)-s*.5,z,lerp(.8,3.4,s)])
def isola_p(cx,cz,R,f,m=TERRA,nr=9,na=30,masc=None):  # isolotto a raggiera: f(r,a) da' la quota
    r=np.linspace(0,1,nr+1)**.8*1.25;a=np.linspace(0,2*math.pi,na+1);RR,AA=np.meshgrid(r,a,indexing='ij');gx=lambda q,w:(cx+np.cos(w)*q*R*(1+.16*np.sin(w*3+cx)+.09*np.sin(w*5+cz)),cz-np.sin(w)*q*R*(1+.16*np.sin(w*3+cx)+.09*np.sin(w*5+cz)));X,Z=gx(RR,AA);Y=f(RR,AA,X,Z);P=np.stack([X,Y,Z],-1);N=np.cross(np.gradient(P,axis=0).reshape(-1,3),np.gradient(P,axis=1).reshape(-1,3));N*=np.sign(N[:,1:2]+1e-9);F=griglia(na,nr);p=P.reshape(-1,3);g=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]).sum(0);N[:na+1]=[0,1,0];c=masc(RR.ravel(),Y.ravel()) if masc else G;add(p,N,np.stack([X.ravel(),Z.ravel()],1)/8.,F if g[1]>0 else F[:,::-1],c,m);return gx
def isolotti():
    global GR
    x,z=-128.,212.;GR='colline';sa=lambda r,y:np.stack([np.clip(1.25-r*0-np.clip((y-1.35)/.8,0,1)*.9,0,1),0*r,0*r],1);fa=lambda r,a,X,Z:np.where(r<1,1.75*(1-r**2.2)*(.8+.4*fbm(X*.2,Z*.2,2))+.0,-2.4*ss(1.,1.25,r));isola_p(x,z,17.,fa,masc=sa)
    q=lambda px,pz,f_,R,cx,cz:float(f_(np.array(math.hypot(px-cx,pz-cz)/R),0.,np.array(px),np.array(pz)))
    for i in range(10):a=i*2.4;r=rnd(9,1.5);X,Z=x+math.cos(a)*r,z+math.sin(a)*r;pianta(pick(['cocco1','cocco0','cocco1','cocco2']),X,Z,rnd(1.05,.75),-a+rnd(.6,-.6),q(X,Z,fa,17.,x,z)-.1)
    for i in range(16):a=i*2.4;r=rnd(10,2);X,Z=x+math.cos(a)*r,z+math.sin(a)*r;pianta(pick(['erba','erba','felce','pane']),X,Z,rnd(1.2,.7),None,q(X,Z,fa,17.,x,z)-.05)
    GR='porto';capanna_p(x+2.5,z+4.5,.3,3.6,3.,q(x+2.5,z+3,fa,17.,x,z)-.05);GR='colline'
    x,z=146.,228.;fb=lambda r,a,X,Z:np.where(r<1,(1.7*(1-r**2.4)+7.5*np.exp(-(((X-x-5)/9)**2+((Z-z+3)/10)**2))*(.7+.6*fbm(X*.12,Z*.12,3))),-2.6*ss(1.,1.25,r));sb=lambda r,y:np.stack([np.clip(1.2-np.clip((y-1.5)/1.2,0,1)*1.3,0,1),0*r,np.clip((y-2.4)/2,0,1)],1);isola_p(x,z,23.,fb,nr=12,na=40,masc=sb)
    for i in range(13):a=i*2.4;r=rnd(16,4);X,Z=x+math.cos(a)*r,z+math.sin(a)*r;pianta(pick(['cocco1','cocco0','cocco2']),X,Z,rnd(1.1,.75),-a+rnd(.6,-.6),q(X,Z,fb,23.,x,z)-.1)
    for i in range(22):a=i*2.4;r=rnd(12,0);X,Z=x+4+math.cos(a)*r,z-2+math.sin(a)*r;ALB.append([X,q(X,Z,fb,23.,x,z)-.4,Z,*((lambda t,h:(h/AL[t][2],AL[t][0]))(*pick([('uva',rnd(3,1.8)),('giungla2',rnd(6.5,4.)),('pane',rnd(5.5,3.5)),('uva',2.4)])))])
    for i in range(26):a=rnd(6.28);X,Z=x+math.cos(a)*rnd(24.5,20),z+math.sin(a)*rnd(24.5,20);ROCCE.append([X,rnd(.4,-.8),Z,rnd(2.4,.7)])
    # fungo di calcare mangiato alla base
    def fungo(cx,cz,R,h,sd):
        n,m=54,22;t=np.linspace(0,1,m+1);a=np.linspace(0,2*math.pi,n+1);yy=np.interp(t,[0,.08,.16,.26,.40,.70,.90,1],[-3.,-.5,.8,2.3,h*.45,h*.80,h*.96,h]);rr=np.interp(t,[0,.08,.16,.26,.40,.70,.90,1],[.84,.74,.68,.96,1.02,.88,.60,.0]);ca,sa_=np.cos(a),np.sin(a);Rg=[]
        for j,(y,r) in enumerate(zip(yy,rr)):
            g=1+.20*(fbm(ca*1.6+sd*3,sa_*1.6+y*.10,2)-.5)*2;f1=fbm(ca*R*.30+sd,sa_*R*.30+y*.42,4)-.5;f2=1-np.abs(2*fbm(ca*R*.55+sd*2,sa_*R*.55+y*.16+7,3)-1);q=r*R*g*(1+.34*f1)-(.10*R*(f2**3))*(r>.3);dy=(.13*h*(fbm(ca*2+sd,sa_*2+j*.3,3)-.5)) if j>m*.55 else 0*a;Rg.append(np.stack([cx+ca*q,0*a+y+dy*(1-(j==m)),cz-sa_*q],1))
        P=np.stack(Rg);P[:,-1]=P[:,0];P[-1]=P[-1].mean(0);N=np.cross(np.gradient(P,axis=1).reshape(-1,3),np.gradient(P,axis=0).reshape(-1,3));p=P.reshape(-1,3);s=np.sign((N*(p-[cx,h*.45,cz])).sum(1).mean());N=N*s;N[-(n+1):]=[0,1,0];F=griglia(n,m);g=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]);o=((g*(p[F].mean(1)-[cx,h*.45,cz])).sum(1)).sum()>0;add(p,N,np.stack([np.tile(a,m+1)*R/4.,p[:,1]/4.],1),F if o else F[:,::-1],col('#c4b894')*(.80+.35*fbm(np.tile(a,m+1)*3+sd,p[:,1]*.6,3))[:,None],'roccia')
        def su(b,r):i=int(round((b%6.2832)/6.2832*n))%n;w=np.hypot(P[:,i,0]-cx,P[:,i,2]-cz);k=np.arange(m+1)>m*.5;return float(np.interp(-r,-w[k],P[k,i,1]))
        for i in range(int(R*2.2)):
            b=i*2.4;r=R*.74*math.sqrt((i+.4)/(R*2.2));ti,al=pick([('uva',rnd(2.8,1.5)),('uva',rnd(2.6,1.4)),('giungla2',rnd(5.2,3.)),('uva',rnd(3.,1.6)),('pane',rnd(3.6,2.4))]);al*=min(1.,R/8+.25);ALB.append([cx+math.cos(b)*r,su(b,r)-.35,cz-math.sin(b)*r,al/AL[ti][2],AL[ti][0]])
        for i in range(max(1,int(R/3))):b=i*2.1+sd;r=R*.35;pianta(pick(['cocco1','cocco2']),cx+math.cos(b)*r,cz-math.sin(b)*r,.62+.02*R,rnd(6.28),su(b,r)-.2)
    GR='porto';fungo(-238.,92.,10.,10.5,1.3);fungo(-259.,107.,5.2,7.,4.4);fungo(-226.,112.,3.6,4.6,7.7)
    for i in range(24):a=rnd(6.28);r=rnd(16,9);ROCCE.append([-240+math.cos(a)*r,rnd(.2,-1.),96+math.sin(a)*r*1.2,rnd(2.2,.7)])
