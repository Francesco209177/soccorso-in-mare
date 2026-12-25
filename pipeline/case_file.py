"""Le file di case sulla collina: strade in piano lungo le curve di livello, creuze che le uniscono, muri di sostegno, giardini, fasce coltivate."""
LARG=2.7  # strada davanti alle case, dal filo delle facciate al parapetto
ZR={2:([-76,-60,-47,-36,-20,-5,5,34,46,60,74],[-73.2,-72.8,-73.6,-75.2,-78.2,-80,-80.2,-79.4,-77.2,-74.6,-73.4]),
    3:([-76,-60,-40,-20,0,6,33,46,60,74],[-83.4,-83.6,-86.2,-89,-90.6,-90.8,-90.4,-87.6,-84.8,-83.6]),
    4:([-70,-50,-30,-10,6,32,46,64],[-93.8,-95,-98,-100.6,-101.2,-101,-98.4,-95.6]),
    5:([-62,-40,-20,0,20,40,60],[-105,-108.4,-111.6,-113.4,-114.4,-112.8,-108.4]),
    6:([-40,-10,20,50],[-125,-127,-127.6,-125])}
VIE=[(2,12.0,-72.,-51.),(2,9.7,-51.,-25.4),(2,11.3,-25.4,5.4),(2,11.5,33.4,48.6),(2,10.4,48.6,71.),(3,22.2,-72.,-49.),(3,20.4,-49.,-21.),(3,21.6,-21.,5.4),(3,21.3,32.4,50.6),(3,20.8,50.6,71.),(4,31.6,-67.,-41.),(4,30.4,-41.,-12.),(4,32.,-12.,5.6),(4,31.,32.4,62.),(5,41.4,-60.,-32.),(5,40.2,-32.,-4.),(5,40.8,-4.,34.),(5,40.2,34.,58.),(6,48.,-32.,40.)]
VARCHI,VISTE,TERR,RIEMPI={},{},[],[]   # interruzioni del parapetto, muri a vista da curare, ripiani che tagliano il terreno
zfila=lambda k,x:float(np.interp(x,*ZR[k]))
def quota(k,x):
    for a,y,x0,x1 in VIE:
        if a==k and x0-.01<=x<=x1+.01:return y
    return None
def via_(k,y,xa,xb,giu=9.5,par='muro',pav=None,c=None,ck=None,ends='sd'):  # strada in piano: selciato, parapetto con le aperture delle creuze, muro di sostegno
    c=col('#ab9f8a')*zr(1.05,.92) if c is None else c;ck=col(zp(['#e2d2ae','#dcc39a','#d9b795','#e6dcc4'])) if ck is None else ck;pav=pav or zp(['lastre','ciottoli','mattoni']);n=max(2,round((xb-xa)/3.2));X=np.linspace(xa,xb,n+1);f=lambda q,o=0.:(q,zfila(k,q)+LARG+o);pt=lambda a,b:[f(a)]+[f(q) for q in X if a+.6<q<b-.6]+[f(b)];V=sorted((max(a,xa),min(b,xb)) for a,b in VARCHI.get(k,[]) if a<xb and b>xa);W=sorted((max(a,xa),min(b,xb)) for a,b in VISTE.get(k,[]) if a<xb-.3 and b>xa+.3)
    def vuoti(L):
        r=[];q=xa
        for a,b in L:
            if a>q+.05:r.append((q,a))
            q=max(q,b)
        return r+([(q,xb)] if xb>q+.05 else [])
    for a,b in vuoti(sorted(W+V)):modan(pt(a,b),[(0,-giu),(0,-giu*.45),(0,0)],'pietra',c,y,passo=4.2,x=.25)
    for a,b in W:  # tratto scoperto: archi ciechi, contrafforti e rampicanti
        for u,v in[(p,q) for p,q in vuoti(V) if p<b and q>a]:
            u,v=max(u,a),min(v,b)
            if v-u<.4:continue
            p,q=f(u),f(v);L=math.hypot(q[0]-p[0],q[1]-p[1])
            with fr((p[0]+q[0])/2,y-giu,(p[1]+q[1])/2,ry=math.atan2(p[1]-q[1],q[0]-p[0])):
                m=int(L//3.4);F=[foro(-L/2+(i+.5)*L/m,1.05,giu-6.4,giu-2.1,None,'a',p=.45) for i in range(m)] if m and zb(.65) else [];muraglia(L,0,giu,F,'pietra',c,cima=False,contr=0 if F else int(L//4))
                for _ in range(1+int(L//4)):cascata(zr(-L/2+.9,L/2-.9),giu+.95,.02,zr(2.6,1.5),zr(3.4,2.))
    for a,b in vuoti(V):
        p=pt(a,b);parapetto_(p,y,.92,par,ck if par=='muro' else None,None,sp=.24,passo=3.4)
        if par=='muro':
            for (px,pz),s,e in((p[0],1,a>xa+.1),(p[-1],-1,b<xb-.1)):
                if e:box([px+s*.02,y+.62,pz-.13],[.42,1.24,.42],'intonaco2',ck*1.02,f='xXzZ',sub=9);box([px+s*.02,y+1.28,pz-.13],[.54,.10,.54],'cemento',MARMO,f='xXzZY',sub=9)
    A=np.array([f(q,-.2) for q in X]);B=np.array([f(q,-LARG-1.3) for q in X]);s=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))];t=TS[pav];P=np.r_[np.c_[A[:,0],0*s+y,A[:,1]],np.c_[(A+B)[:,0]/2,0*s+y,(A+B)[:,1]/2],np.c_[B[:,0],0*s+y,B[:,1]]];l=(LARG+1.1)/t;add(P,[0,1,0],np.r_[np.c_[s/t,0*s],np.c_[s/t,0*s+l/2],np.c_[s/t,0*s+l]],griglia(n,2),{'lastre':col('#b9b1a4')*.72,'ciottoli':col('#c0b6a4')*.7,'mattoni':col('#b98d70')*.7}[pav],pav,.15)
    for q,s in((xa,-1),(xb,1)):
        if ('s' if s<0 else 'd') in ends:z=f(q)[1];pian([q,y-giu,z if s>0 else z-11.],[0,0,-11.*s],[0,giu,0],'pietra',c*.95,sub=4.2)
    TERR.append((xa,xb,min(f(xa)[1],f(xb)[1])-11.,max(f(xa)[1],f(xb)[1]),y));l_=np.array([f(q) for q in X]);RIEMPI.append((float(xa),float(xb),float(y),l_[:,0],l_[:,1]))  # e sotto le sue case la terra c'e'
def salita(k,xc,w,ry,y,zc,archi=1,lum=True,y2=None):
    """creuza a gradoni dal filo della fila k fino alla strada della fila sopra"""
    k2=k+1;r=5.
    for _ in range(8):x_=xc-r*math.sin(ry);r=(zc-(zfila(k2,x_)+LARG))/math.cos(ry)
    y2=quota(k2,x_) if y2 is None else y2
    if y2 is None:return
    n=max(3,round((y2-y)/.205));VARCHI.setdefault(k2,[]).append((x_-w/2-.05,x_+w/2+.05))
    with fr(xc,y,zc,ry=ry):
        creuza_(-w/2,w/2,0,.0,n,(y2-y)/n,r/n);ck=col('#dccba8')
        for i in range(archi):  # archi di sostegno fra i muri delle case
            z=-r*(.16+.34*i)-.3;h=3.1+(y2-y)*(-z/r);arcone(w+.5,h,z,.55,1.25,ck*zr(1.05,.85))
        if lum:fanale([w/2-.02,3.4+(y2-y)*.45,-r*.45],ry=-math.pi/2,k=.6);fanale([-w/2+.02,2.9,-.5],ry=math.pi/2,k=.5)
        for i in range(2):vaso([zp([-1,1])*(w/2-.28),(y2-y)*(i*.4+.1)+.15,-r*(i*.4+.1)],zr(1.2,.9),True)
def arcone(w,h,z,d,alt,c,m='intonaco2'):  # arco rampante fra due case: h = chiave dell'intradosso
    r=min(w/2,1.0);n=8;q=np.linspace(math.pi,0,n+1);X=np.cos(q)*w/2;Y=h-r+np.sin(q)*r;ct=np.full(n+1,h+alt-.35)+.18*(1-np.abs(X)/(w/2));P=lambda y,zz:np.stack([X,y,0*X+zz],1)
    for s,zz in((1,z),(-1,z-d)):A=np.r_[P(Y,zz),P(ct,zz)];pez(A,[0,0,s],uvm(A,(0,0,s)),griglia(n,1) if s>0 else griglia(n,1)[:,::-1],c*.95,m,.3)
    N=np.stack([-np.cos(q),-np.sin(q),0*q],1);l=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Y)))]/2.4;add(np.r_[P(Y,z),P(Y,z-d)],np.r_[N,N],np.r_[np.c_[l,0*l],np.c_[l,0*l+d/2.4]],griglia(n,1)[:,::-1],c*.8,'mattoni',.2);add(np.r_[P(ct,z+.06),P(ct,z-d-.06)],[0,1,0],np.r_[np.c_[l,0*l],np.c_[l,0*l+.3]],griglia(n,1),LAV,'ardesia');add(np.r_[P(ct-.08,z+.06),P(ct,z+.06)],[0,0,1],np.r_[np.c_[l,0*l],np.c_[l,0*l+.05]],griglia(n,1),LAV,'ardesia')
def giardino(w,d,tipo='limoni',c=None):
    """giardino fra due case, su due ripiani; il mare e' davanti (z=0), il muro della strada di sopra dietro"""
    c=col('#b0a48e') if c is None else c;ck=col(zp(['#e2d2ae','#dcc39a','#e6dcc4']));g=.62;h1,h2=.35,1.55;z2=-d*.46;T=lambda y,z0,z1,m='terra',k=col('#8a7355')*.8:pian([-w/2,y,z0],[w,0,0],[0,0,z1-z0],m,k,sub=2.4)
    for a,b in((-w/2,-g),(g,w/2)):modan([(a,0),(b,0)],[(0,0),(0,1.25),(.05,1.25),(.05,1.34),(-.33,1.34),(-.33,1.25),(-.28,1.25),(-.28,0)],'intonaco2',ck,0.,x=.4)
    for s in(-1,1):box([s*(g+.2),.95,-.12],[.44,1.9,.44],'intonaco2',ck*1.03,f='xXzZ',sub=9);box([s*(g+.2),1.95,-.12],[.56,.10,.56],'cemento',MARMO,sub=9);urna(s*(g+.2),2.0,-.12,.5,n=6)
    rit('cancello',[-g,0,-.12],[2*g,0,0],[0,1.85,0],col('#2b3234'));prato=tipo in('palma','fiori','fichi');T(h1,-.28,z2,'prato' if prato else 'terra',G*.9 if prato else col('#8a7355')*.8);modan([(-w/2,z2),(w/2,z2)],[(0,h1),(0,h2+.12),(-.35,h2+.12),(-.35,h2)],'pietra',c,0.);T(h2,z2-.3,-d-.3,'prato' if prato else 'terra',G*.9 if prato else col('#8a7355')*.8);P=lambda x,y,z,h,t:PIANTE.append([*mondo([x,y,z]).tolist(),h,t])
    if tipo=='limoni':
        for z,y in((z2*.5,h1),((z2-d)*.5,h2)):
            for q in assi_(w-.8,max(1,round((w-.8)/2.2)),0,.25):P(q,y,z,zr(2.9,2.2),'oleandro' if zb(.25) else 'cespo')
        pergola(-w/2+.3,w/2-.3,z2-.5,-d+.1,h2,2.3,1.)
    elif tipo=='orto':orto(-w/2+.2,w/2-.2,h1,-.6,z2+.2,0);orto(-w/2+.2,w/2-.2,h2,z2-.6,-d+.3,1)
    elif tipo=='vigna':pergola(-w/2+.3,w/2-.3,-.6,z2+.2,h1,2.4,1.1);orto(-w/2+.2,w/2-.2,h2,z2-.6,-d+.3,1)
    elif tipo=='palma':P(zr(-w*.15,w*.15),h1,z2*.5,zr(8.2,6.6),'palma');[P(q,h2,(z2-d)*.5,zr(2.4,1.7),'oleandro') for q in assi_(w-.8,max(2,round(w/2.)),0,.2)];agave(-w/2+.8,h1,-.9,.9)
    elif tipo=='fichi':[agave(q,h1,z2*.5+zr(.4,-.4),zr(1.9,1.3),'fico') for q in assi_(w-1,2)];[agave(q,h2,(z2-d)*.5,zr(1.3,.9)) for q in assi_(w-1,3)];P(w*.2,h2,-d+1.1,zr(4.2,3.4),'ulivo')
    else:[P(q,h1,z2*.5,zr(2.4,1.6),zp(['oleandro','cespo'])) for q in assi_(w-.8,max(2,round(w/1.8)),0,.2)];P(0,h2,(z2-d)*.5,zr(6.,4.6),'cipresso');panni_(-w/2+.5,w/2-.5,h2+1.8,(z2-d)*.5+1.);[rod([q,h2,(z2-d)*.5+1.],[q,h2+1.9,(z2-d)*.5+1.],.03,'assi',col('#8a7a66'),4) for q in(-w/2+.5,w/2-.5)]
    if tipo in('orto','limoni','vigna','fichi') and w>3.9:P(zr(-1,1)*(w/2-1.1),h2,-d+1.2,*zp([(zr(11.5,9.5),'ombrello'),(zr(10.5,8.),'cipresso'),(zr(9.5,7.5),'palma'),(zr(11.,9.),'ombrello')]))
    cascata(zr(-w/2+1.,-g-.5) if w>4 else -w/2+.9,1.75,.04,zr(1.9,1.4),zr(1.9,1.4))
def fila(k,y,xa,lotti,det=1,luci=.5,**v):
    """lotti = [(tipo,larghezza,opzioni)]: C casa, S creuza che sale, G giardino, V vuoto"""
    x=xa
    for i,(t,w,o) in enumerate(lotti):
        x0,x1=x,x+w;x=x1;z0,z1=zfila(k,x0),zfila(k,x1);xc,zc=(x0+x1)/2,(z0+z1)/2;ry=math.atan2(z0-z1,w);W=math.hypot(w,z1-z0);o=dict(o);dt=o.pop('det',det)
        if t=='C':
            f=o.pop('f',None);dz=o.pop('dz',zr(.25,-.35));d=o.pop('d',7.4);lt=''.join(s for s,j in(('s',i-1),('d',i+1)) if not(0<=j<len(lotti)) or lotti[j][0]!='C');o.setdefault('lati',lt);casal(xc+dz*math.sin(ry),zc+dz*math.cos(ry),y,W+.06,d,ry,det=dt,**o)
            if zb(luci):s=zp([-1,1]);
            else:s=0
            if s:
                with fr(xc,y,zc+dz,ry=ry):fanale([s*(W/2-.35),3.15,.0],k=.62)
        elif t=='S':salita(k,xc,w,ry,y,zc,**o)
        elif t=='G':
            VISTE.setdefault(k+1,[]).append((x0-.6,x1+.6))
            with fr(xc,y,zc,ry=ry):giardino(W,7.3,**o)
        elif t=='V':VISTE.setdefault(k+1,[]).append((x0-.6,x1+.6))
    via_(k,y,xa,x,**v);return x
# ───────── fasce: muri a secco sulle curve di livello, con olivi, viti e orti
def livello(y,X,d1=260.,ini=0.):  # z della curva di quota y, per ogni x (nan se non c'e')
    D=np.arange(ini,d1,.5);Z=coast(X)[:,None]-D[None];Y=H(np.broadcast_to(X[:,None],Z.shape),Z);k=Y>=y;j=k.argmax(1);return np.where(k.any(1)&(Y[:,0]<y+.8),coast(X)-D[j],np.nan)
def fascia(y,x0,x1,h=1.7,ini=0.,ok=lambda x,z:True,piante=('ulivo',.30),d1=260.,c=None,passo=3.):
    """un muro a secco lungo la curva di livello, col suo ripiano dietro; si interrompe dove ok(x,z) dice di no"""
    n=max(2,round((x1-x0)/passo));X=np.linspace(x0,x1,n+1);Z=livello(y,X,d1,ini);k=np.array([1,2,3,2,1])/9.;m=np.isnan(Z)
    if m.all():return
    Z=np.where(m,np.interp(X,X[~m],Z[~m]),Z);Z=np.convolve(np.pad(Z,2,'edge'),k,'valid');c=col(zp(['#8d8371','#9a8e78','#857d70']))*zr(.95,.72) if c is None else c;buono=np.array([(not a) and ok(float(x),float(z)) for a,x,z in zip(m,X,Z)]);i=0
    while i<=n:
        if not buono[i]:i+=1;continue
        j=i
        while j+1<=n and buono[j+1] and abs(Z[j+1]-Z[j])<passo*1.6:j+=1
        if j-i>=2:
            p=[(float(a),float(b)) for a,b in zip(X[i:j+1],Z[i:j+1])];g=[float(H(a,b-1.)-H(a,b)) for a,b in p];q=min(3.6,h*.62/max(.25,np.mean(g)));modan(p,[(0,-2.4),(0,h*.55),(-.35,h*.55)],'pietra',c,y,x=.35);modan(p,[(-.35,h*.52),(-.35-q,h*.60)],TERRA,G*.9,y,t=8.)
            for (a,b),(a2,b2) in zip(p,p[1:]):
                if piante[0]=='vite':
                    if zb(piante[1]):
                        for e in(.9,2.1):
                            if e<q:rit('foglie',[a,y+h*.55+zr(1.0,.7),b-.35-e],[a2-a,0,b2-b],[0,.75,0],G*zr(1.1,.75));rod([a,y+h*.5,b-.35-e],[a,y+h*.5+1.7,b-.35-e],.04,'assi',col('#8a7a5e'),3)
                    if zb(.16):PIANTE.append([a,y+h*.5,b-.8,zr(8.,5.5) if zb(.5) else zr(3.6,2.6),zp(['cipresso','ulivo'])])
                    elif zb(.3):cascata((a+a2)/2,y+h*.55,(b+b2)/2,zr(2.6,1.6),1.4,VERDI_ED)
                elif zb(piante[1]):u=zr(1.);PIANTE.append([lerp(a,a2,u),y+h*.5,lerp(b,b2,u)-.35-q*.5,zr(4.2,2.8) if piante[0]=='ulivo' else zr(2.6,1.8),piante[0]]);CASE.append((lerp(a,a2,u),lerp(b,b2,u)-q*.5,1.2))
        i=j+1
