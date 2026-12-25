"""Il borgo ligure: palazzata sul porto con la sottoripa, piazza, chiesa, creuze, file di case sulla collina, fasce coltivate, villaggi lontani.
Gira nello stesso ambito di porto_crea.py e ne ridefinisce fronte_mare, scalinata, chiesa, collina, strada, villaggio, terreno, verde.
Pezzi: case_kit.py (muri, aperture, tetti), case_case.py (la casa), case_file.py (strade e file), case_chiesa.py (piazza, scalinata, chiesa)."""
DIR_CASE=os.path.dirname(os.path.abspath(__file__))
for _q in('case_kit.py','case_case.py','case_file.py','case_chiesa.py'):_w=os.path.join(DIR_CASE,_q);exec(compile(open(_w).read(),_w,'exec'),globals())
# ───────── fronte del porto
def bot(_t,cx,hw,h=2.9,**q):return (_t,cx,hw,h,q)
def fronte(xa,xb,d=10.4,dz=0.,**o):x=(xa+xb)/2;r=math.atan2(-(zf(x+1)-zf(x-1))/2,1);CASE.append((x,zf(x)-d/2,8.));return casal(x+dz*math.sin(r),zf(x)+dz*math.cos(r),QY,(xb-xa)/math.cos(r)+.04,d,r,**o)
def fronte_mare():
    municipio();pescatori();mercato();palazzata();destra()
    for x,n,c in((-24.4,3,'#a8483a'),(-13.4,2,'#5a7f8f'),(-3.6,2,'#c9803e'),(37.6,2,'#3d6d5a'),(51.4,2,'#b98a3c')):tavoli(x,zf(x)+2.7,n,c)  # dehors
def palazzata():
    C=fronte  # sei case sulla sottoripa, sei altezze, sei caratteri
    C(-26.,-20.2,dz=.25,tinta='#b5533f',pal=0,verde='#24473a',dec='ricca',cor=([1,2],[0],[0]),h0=4.5,piani=[3.5,3.1,3.0,2.6],assi=2,marca='greca',fregio='girali',tetto='due',tegole=teg(4),lati='s',fianco0=0.,lat_terra=[],cant=.56,balconi=[(0,0,1,'balaustra'),(2,1,1,'ghisa')],
      portico=dict(archi=[(-1.38,1.12),(1.38,1.12)],luci=[-1.4,1.4],tende=[(-1.38,1.02,'#a8483a'),(1.38,1.02,'#a8483a')],apre='s',bot=[bot('b',-1.35,1.15,2.95,k='porta',ins=1),bot('b',1.45,1.0,2.95,k='bar')]))
    C(-20.2,-15.5,dz=-.30,tinta='#e3b055',pal=1,verde='#2e5c44',dec='media',cor=([4],[0],[0]),h0=4.6,piani=[3.2,3.0,2.9,2.9,2.5],assi=2,marca='marca',fregio=0,tetto='arretrato',pt=3.0,h2=2.7,parap='ghisa',pergola=True,tegole=teg(0),balconi=[(1,0,0,'ghisa'),(3,1,1,'ringhiera')],
      portico=dict(archi=[(0,1.55)],luci=[0],bot=[bot('p',-1.35,.62,2.75),bot('b',.7,1.15,2.95,k='vetrina',ins='oliva')]))
    C(-15.5,-8.4,dz=.45,tinta='#dc9a86',pal=0,verde='#31594f',dec='ricca',cor=([2],[4,0,4],[0]),h0=4.5,piani=[3.6,3.1,3.0,3.1],assi=3,marca='onda',fregio='festoni',cima='loggia',nl=4,tetto='pad',tegole=teg(1),lati='d',balconi=[(0,1,1,'balaustra'),(1,0,0,'ghisa'),(2,2,2,'ghisa')],
      portico=dict(archi=[(-2.32,1.0),(0,1.0),(2.32,1.0)],tende=[(0,.92,'#3d6d5a'),(2.32,.92,'#3d6d5a')],luci=[-2.3,2.3],bot=[bot('b',-2.2,1.1,2.95,k='bar',ins=4),bot('p',-.45,.55,2.7),bot('b',1.75,1.4,2.95,k='porta')]))
    # la porta del paese: torre stretta a cavallo della creuza
    C(-8.4,-4.6,d=4.8,dz=-.10,tinta='#a9b38e',pal=0,verde='#24473a',dec='media',cor=([1],[0],[0]),h0=5.2,piani=[3.2,2.9,2.9,2.8,2.4],assi=[-.95,.95],hw=.44,marca='marca',fregio=0,cima='oblo',tetto='capanna',tegole=teg(5),cant=0,balconi=[(2,0,0,'ghisa')],
      retro0=5.2,portico=dict(archi=[(0,1.45)],luci=[0],p=4.8,base='pietra',bot=[bot('v',0,1.5,4.75,a=1)]),extra=[lambda st,R:(cart('stemma',[-.42,5.35,.05],[.84,0,0],[0,1.05,0]),cart('vico',[1.0,2.7,.05],[.72,0,0],[0,.40,0]))])
    C(-4.6,1.5,dz=.20,tinta='#ecce8c',pal=6,verde='#3d6a45',dec='bugne',cor=([6],[4,0],[0]),h0=4.4,piani=[3.4,3.0,3.0,2.6],assi=2,marca='marca',tetto='terrazza',parap='balaustra',pergola=True,lati='s',balconi=[(0,0,0,'ghisa'),(1,1,1,'ghisa')],
      portico=dict(archi=[(-1.5,1.15),(1.5,1.15)],luci=[-1.5,1.5],tende=[(1.5,1.05,'#c9803e')],bot=[bot('b',-1.4,1.2,2.95,k='porta',ins=3),bot('b',1.6,1.1,2.95,k='vetrina')]))
    C(1.5,8.2,dz=-.15,tinta='#cb7a52',pal=5,verde='#2f5a5c',dec='ricca',cor=([3],[1,0],[0]),h0=4.6,piani=[3.6,3.2,3.0,2.9,2.6],assi=3,marca='greca',fregio='dentelli',tetto='due',tegole=teg(4),lati='d',lat_det=1,fianco0=0.,cant=.56,balconi=[(0,1,1,'balaustra'),(2,0,0,'ghisa'),(3,2,2,'ghisa')],
      lat_terra=[bot('b',-1.2,1.1,2.95,k='porta',ins='osteria',tenda='#a8483a'),bot('p',2.6,.6,2.75)],portico=dict(archi=[(-1.65,1.25),(1.65,1.25)],luci=[-1.6,1.6],tende=[(-1.65,1.15,'#3f5f7a')],apre='d',bot=[bot('b',-1.9,1.1,2.95,k='vetrina',ins='farmacia'),bot('p',-.2,.6,2.75),bot('b',1.7,1.05,2.95,k='bar')]))
    # creuza grande: parte da dentro la porta e sale fino alla prima strada della collina
    x,za=-6.5,-65.2;y2=quota(2,x);zb_=zfila(2,x)+LARG;r=za-zb_;n=round((y2-QY)/.195);VARCHI.setdefault(2,[]).append((x-1.5,x+1.5));creuza_(x-1.9,x+1.9,QY,za,n,(y2-QY)/n,r/n)
    for t,s in((.16,1),(.42,-1),(.70,1)):fanale([x+s*1.86,lerp(QY,y2,t)+3.,lerp(za,zb_,t)],ry=-s*math.pi/2,k=.8)
    with fr(x,0,0):[arcone(3.9,lerp(QY,y2,t)+4.6,lerp(za,zb_,t),.6,1.3,col('#dccba8')) for t in(.62,.9)]
def municipio():  # comune e capitaneria: portico, balcone d'onore, orologio, bandiera
    x0,x1=-71.6,-61.;w=x1-x0
    def cima(st,R):
        y=R['top'];c=st['cor'];sagoma([(-2.3,0),(2.3,0),(2.3,.5),(1.75,.75),(1.5,1.9),(1.15,2.55),(.6,2.95),(0,3.1),(-.6,2.95),(-1.15,2.55),(-1.5,1.9),(-1.75,.75),(-2.3,.5)],.10,.7,'intonaco2',c,(0,1.2)) if 0 else None
        with fr(0,y-.35,0):
            sagoma([(-2.2,0),(2.2,0),(2.2,.9),(1.7,1.1),(1.5,2.2),(1.05,2.8),(0,3.15),(-1.05,2.8),(-1.5,2.2),(-1.7,1.1),(-2.2,.9)],.42,.8,'intonaco2',st['c'],(0,1.3));disco_fr([0,1.75,.43],1.0,c,18,'intonaco');orologio_([0,1.75,.45],.88)
            for a,b in(((2.2,.9),(1.7,1.1)),((1.7,1.1),(1.5,2.2)),((1.5,2.2),(1.05,2.8)),((1.05,2.8),(0,3.15))):
                for s in(-1,1):A,B=np.array([s*a[0],a[1],.5]),np.array([s*b[0],b[1],.5]);A,B=(A,B) if s>0 else (B,A);pian(B+[0,.05,0],A-B,[0,0,-.95],'ardesia',LAV,nu=1,nv=1) if s<0 and 0 else add(np.array([A,B,B-[0,0,.95],A-[0,0,.95]])+[0,.06,0],[(B-A)[1],-(B-A)[0],0],[[0,0],[.3,0],[.3,.3],[0,.3]],[[0,1,2],[0,2,3]],LAV,'ardesia');box((A+B)/2+[0,.02,-.02],[np.linalg.norm(B-A)+.1,.14,.10],'cemento',c,rz=math.atan2((B-A)[1],(B-A)[0]),f='xXyYZ',sub=9)
            rod([0,3.1,-.1],[0,3.9,-.1],.03,n=4);[urna(s*2.0,.9,.05,.7,c,6) for s in(-1,1)]
        cart('stemma',[-.62,R['liv'][1]+1.05,.03],[1.24,0,0],[0,1.55,0]);cart('municipio',[-1.7,R['liv'][0]-.62,.03],[3.4,0,0],[0,.44,0])
        for s in(-1,1):rod([s*1.35,R['liv'][0]+1.2,1.15],[s*1.9,R['liv'][0]+3.6,2.6],.03,'assi',col('#d8d2c4'),5);A=np.array([s*1.9,R['liv'][0]+3.5,2.55]);P=[A,A+[s*-.12,-1.15,-.55],A+[s*.85,-1.45,-.35],A+[s*.92,-.28,.12]];qua(P[0],P[1],P[2],P[3],'cartelli',G*1.2,uv=ruv('bandiera',CA)[0:1]+ruv('bandiera',CA)[1:2]+ruv('bandiera',CA)[2:4],dop=True) if 0 else bandiera(A,s)
        lampada([0,y+1.6,2.6],.75);lampada([-3.4,3.2,1.6],.6);lampada([3.4,3.2,1.6],.6)
    fronte(x0,x1,d=9.6,dz=.1,tinta='#e9d3a4',pal=7,verde='#31594f',dec='ricca',cor=([1,5,1],[4],[4]),h0=4.6,piani=[4.1,3.3],assi=[-3.9,-1.9,0,1.9,3.9],hw=.5,marca='marca',fregio='girali',cant=.56,tetto='pad',tegole=teg(4),lati='sd',lat_det=1,balconi=[(0,1,3,'balaustra')],salta={(1,2):'niente'},abb=0,extra=[cima],lat_terra=[bot('f',-2.4,.45,2.5),bot('p',.4,.6,2.6),bot('f',2.8,.45,2.5)],
      portico=dict(archi=[(-3.65,1.25),(0,1.45),(3.65,1.25)],p=2.8,luci=[-3.6,0,3.6],k=.8,base='bugne',bot=[bot('b',-3.5,1.0,2.9,k='porta',ins='posta'),bot('p',0,.95,3.0,c='#3a2a1e'),bot('f',3.6,.6,2.8)]))
    # testata del porto: muraglione con la rampa che sale verso le mura
    with fr(-75.35,QY,-61.6):muraglia(7.5,-.3,6.4,[foro(-1.9,1.05,.02,3.1,None,'a',dentro='porta',p=.6),foro(1.5,1.05,.02,3.1,None,'a',p=.5)],c=col('#a99d88'));cascata(3.0,6.6,.02,2.4,3.);cascata(-.4,6.5,.02,1.7,2.2)
    TERR.append((-79.1,-71.6,-69.,-61.6,QY+6.2))
def bandiera(A,s):  # tricolore che pende dall'asta
    n=6;u0,v0,u1,v1=ruv('bandiera',CA);P,U=[],[]
    for i in range(n+1):
        t=i/n;o=A+np.array([s*.95*t,-.28*t-.10*math.sin(t*5.),.16*math.sin(t*6.)]);P+=[o+[-.10*s*(1-t),-.98+.12*t,-.18],o];U+=[[lerp(u0,u1,t),v0],[lerp(u0,u1,t),v1]]
    F=[];[F.extend([[2*i,2*i+2,2*i+3],[2*i,2*i+3,2*i+1]]) for i in range(n)];F=np.array(F);F=F if s>0 else F[:,::-1];add(P,[0,.1,1],U,F,G*1.25,'cartelli');add(P,[0,.1,-1],U,F[:,::-1],G*1.1,'cartelli')
def pescatori():  # case basse di chi va per mare, la cooperativa coi fondaci, il vicolo
    C=fronte
    C(-61.,-56.3,d=7.4,dz=.35,tinta='#dd9a7c',pal=1,dec='povera',verde='#2f5a5c',h0=3.3,piani=[2.8,2.6,2.4],assi=2,extra=[lambda st,R:edicola(0,R['liv'][0]+.95,.03,.62)],terra=[bot('a',-.75,1.15,2.75,c='#4a6f86'),bot('p',1.35,.5,2.4)],base='zoccolo',tetto='due',tegole=teg(0),balconi=[(1,0,0,'ringhiera')],lati='d',fregio=0,cant=0)
    C(-56.3,-50.4,d=6.6,dz=-.9,tinta='#efe4cc',pal=13,dec='media',cor=([0],[0],[0]),verde='#40586a',h0=3.1,piani=[3.0],assi=2,cant=0,marca=0,fregio=0,scala=dict(v=1,x0=-2.85),terra=[bot('a',-1.9,.0,1.)][:0]+[bot('f',-.3,.4,2.2)],base='pietra',tetto='capanna',tegole=teg(2),balconi=[],lati='d',pend=.42,salta={(0,1):'niente'},extra=[lambda st,R:(portone_(foro(1.55,.5,R['liv'][0]+.03,R['liv'][0]+2.25),st,.1,numero=False) if 0 else None)])
    def coop(st,R):
        tavola('pesca',0,4.0,3.6,.62,.10);cart('calata',[2.55,2.2,.03],[.6,0,0],[0,.4,0]);rod([0,6.9,.0],[0,7.1,1.1],.05,'assi',col('#7a5a3a'),5);rod([0,7.08,1.05],[0,5.4,1.05],.012,'assi',col('#c8b083'),3)
        for cx in(-1.62,1.62):
            with fr(cx,0,-1.9):barca('gozzo',0 if cx<0 else 2,(0,.62,-.5),0.,.03)
        cassette(2.2 if 0 else -.05,-1.2,3,.3,y=0.)
    C(-48.1,-41.4,d=8.2,dz=.15,tinta='#c97a5e',pal=0,dec='media',cor=([5],[0],[0]),verde='#24473a',h0=3.8,piani=[3.1],assi=[-2.0,0,2.0],cant=.56,marca='marca',fregio=0,terra=[bot('F',-1.62,1.28,3.15,p=5.6,l=.85),bot('F',1.62,1.28,3.15,p=5.6,l=.85)],base='pietra',tetto='capanna',pend=.62,tegole=teg(1),balconi=[],lati='sd',extra=[coop])
    # vicolo del pescatore: creuza stretta con gli archi
    x,za=-49.25,-62.4;y2=quota(2,x);zb_=zfila(2,x)+LARG;n=round((y2-QY)/.2);VARCHI.setdefault(2,[]).append((x-1.2,x+1.2));creuza_(x-1.15,x+1.15,QY,za,n,(y2-QY)/n,(za-zb_)/n)
    with fr(x,0,0):[arcone(2.4,lerp(QY,y2,t)+3.3,lerp(za,zb_,t),.55,1.1,col('#dccba8')) for t in(.10,.50)]
    fanale([x+1.1,QY+3.4,za+.2],ry=-math.pi/2,k=.7);fanale([x-1.1,lerp(QY,y2,.55)+2.9,lerp(za,zb_,.55)],ry=math.pi/2,k=.7)
def mercato(x=None):  # loggia del pesce: quattro archi, banchi di marmo, terrazza coi limoni sopra
    x0,x1=-41.4,-26.05;w=x1-x0;xc=(x0+x1)/2;z=zf(xc)+.1;h=5.5;d=8.4;c=col('#ead9b0');st=stile(c,7,dec='ricca',h=h);b=[(i-1.5)*w/4*.985 for i in range(4)];CASE.append((xc,z-4,8.))
    with fr(xc,QY,z):
        F=[foro(q,1.42,.02,4.0,None,'a') for q in b];bande(w,[(0,.95,'blocchi',col('#c2b69e')*.92),(.95,2.55,'intonaco2',c),(2.55,h,'intonaco2',c)],F,st);k=col('#cfc6b4')
        for f in F:spallette(f,.6,col('#c9bda6')*.9,'blocchi',False,n=10);mostra(f,k,.24,.06,m='cemento',chiave=True)
        for q in np.linspace(-w/2+.3,w/2-.3,5):lesena(float(q),.02,h-.55 if abs(q)>.1 else 4.5,.52,.12,st['cor']*1.0,0)
        fregio(w,4.55,'onda',{**st,'c':c});modan([(-w/2,0),(w/2,0)],P_RICCO,'intonaco',k,h-.42);tavola(0,0,4.98,7.4,.74,.16) if 0 else insegna(0,4.92,7.2,0,h=.74,z=.12)
        pr=5.2;kk=lerp(c,G*1.5,.4);pw([-w/2,h-.35,-pr],[w,0,0],[0,0,pr-.6],'intonaco2',kk,nu=4,nv=2);pw([-w/2,0,-pr],[w,0,0],[0,h-.3,0],'intonaco2',kk,nu=5,nv=2);pian([-w/2,.02,0],[w,0,0],[0,0,-pr],'lastre',col('#b5ac9e')*.75,sub=2.)
        for s in(-1,1):pw([s*w/2,0,-pr] if s<0 else [w/2,0,-.6],[0,0,(pr-.6)*(1 if s<0 else -1)],[0,h-.3,0],'intonaco2',kk)
        for q in b:  # banchi di marmo col ghiaccio e le cassette; la bilancia; le lampade col piatto smaltato
            box([q,.45,-2.4],[2.3,.9,1.0],'cemento',col('#dfe3e2'),f='xXZ',sub=9);box([q,.93,-2.35],[2.5,.08,1.2],'cemento',col('#eef0ee'),sub=9)
            for e in(-.75,0,.75):
                cassa(q+e,.97,-2.3,zr(.1,-.1),True)
            rod([q,h-.35,-2.0],[q,3.0,-2.0],.012,n=3);tubo([[q,2.98,-2.0],[q,2.86,-2.0],[q,2.78,-2.0]],[.04,.16,.24],'ruggine',col('#dfe5e2'),8);sfera([q,2.78,-2.0],.07,LAMPA,col([1,.86,.62]),6,4);lampada([q,2.6,-1.9],.95)
            pian([q-1.1,1.2,-pr+.03],[2.2,0,0],[0,1.5,0],'cartelli',G,nu=1,nv=1,uv=ruv(zp(['avvisi','manifesto','manifesto2','menu']),CA)) if zb(.0) else None
        for q,n in((b[0]-.4,'manifesto'),(b[1]+.6,'avvisi'),(b[3],'manifesto2')):cart(n,[q-.5,1.3,-pr+.03],[1.,0,0],[0,1.4,0])
        portone_({'cx':b[2],'hw':.7,'c0':0.,'d0':2.6,'f':'r'},{**st,'det':1},.02) if 0 else None
        # fianchi e terrazza
        for s in(-1,1):
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):banda(d,0,h,[],st,passo=3.4)
        pian([-w/2,h+.03,0],[w,0,0],[0,0,-d-1.6],'mattoni',col('#c79a7c')*.75,sub=2.6);parapetto_([(-w/2,-d),(-w/2,0),(w/2,0),(w/2,-d)],h,.95,'balaustra');pergola(-w/2+1.,-w/2+7.6,-1.,-5.6,h,2.4,1.1);vaso_=lambda q,zz:PIANTE.append([*mondo([q,h+.55,zz]).tolist(),zr(1.9,1.5),'cespo'])
        for q in(-.4,2.4,5.2):tornito([(.30,0),(.42,.30),(.46,.55),(.50,.62),(.40,.62)],'cemento',col('#b9785a'),10,(q,h+.02,-1.));vaso_(q,-1.)
        for q in(1.,4.):ogg('outdoor_table_chair_set_01',[q,h+.03,-3.1],ry=zr(6.),sel={0:'sedia',1:'tavolo'});ombrellone(q,-3.1,h+.03,'#c9803e')
        lampioncino(-w/2+.8,h,-.6,2.4,.6);lampioncino(w/2-.8,h,-.6,2.4,.6)
    for i in range(7):cassette(xc+zr(6.8,-6.8),z+zr(2.6,1.0),1+int(ZC.integers(4)),zr(1.5))
    ogg('hand_truck',[xc+2.0,QY,z+1.3],ry=2.8,come='carrello',c=G*1.6)
    y2=quota(2,xc)  # muro fra la terrazza e la strada di sopra
def destra():  # dalla piazza al fondo della calata, a destra
    C=fronte
    def palazzo(st,R):
        cart('stemma',[-.7,R['liv'][1]+.55,.04],[1.4,0,0],[0,1.8,0]);y=R['liv'][0];[lesena(s*(R['w']/2-.42),y,R['top']-.6,.6,.10,st['cor'],1) for s in(-1,1)]
        for s in(-1,1):lampada([s*2.4,3.4,2.2],.6)
        cart('meridiana',[-.80,R['liv'][2]+.42,.035],[1.6,0,0],[0,1.88,0])
    C(31.,40.2,dz=.25,tinta='#d8a862',pal=0,verde='#2e5c44',dec='ricca',cor=([1,2,1,2],[4],[0]),h0=4.9,piani=[4.0,3.4,3.0],assi=[-3.3,-1.75,1.75,3.3],hw=.52,marca='marca',fregio='festoni',cant=0,tetto='pad',tegole=teg(5),altana=(1.6,-5.2,3.2,3.),lati='s',lat_det=1,fianco0=0.,balconi=[(0,1,2,'balaustra')],base='bugne',extra=[palazzo],salta={(1,9):0},
      terra=[bot('b',-3.0,.95,3.0,k='vetrina',a=1),bot('p',0,1.05,3.7,a=1,c='#4a3222'),bot('b',3.0,.95,3.0,k='porta',a=1,ins='libreria')],lat_terra=[bot('b',-2.4,1.05,2.95,k='porta',tenda='#3d6d5a',ins='menu' if 0 else None),bot('f',.4,.42,2.5),bot('b',2.9,1.05,2.95,k='vetrina',ins='barbiere')])
    C(40.2,45.6,dz=-.35,d=9.4,tinta='#b85a45',pal=5,verde='#3d6a45',dec='media',cor=([4],[0],[0]),h0=4.1,piani=[3.1,3.0,2.9,2.8,2.5],assi=2,marca='greca',fregio=0,tetto='due',tegole=teg(0),cant=0,lati='d',balconi=[(1,0,0,'ghisa'),(2,1,1,'ghisa')],aggetto=None,terra=[bot('b',-1.1,1.05,2.9,k='bar',ins='osteria',tenda='#c9803e'),bot('p',1.6,.55,2.6)],base='bugnozoc')
    # vicolo con gli archi
    x,za=47.,-62.6;y2=quota(2,x);zb_=zfila(2,x)+LARG;n=round((y2-QY)/.2);VARCHI.setdefault(2,[]).append((x-1.45,x+1.45));creuza_(x-1.4,x+1.4,QY,za,n,(y2-QY)/n,(za-zb_)/n)
    with fr(x,0,0):[arcone(2.9,lerp(QY,y2,t)+3.6,lerp(za,zb_,t),.6,1.2,col('#e2cfa8')) for t in(.04,.34,.66)]
    fanale([x-1.38,QY+3.3,za+.1],ry=math.pi/2,k=.75);fanale([x+1.38,lerp(QY,y2,.5)+3.,lerp(za,zb_,.5)],ry=-math.pi/2,k=.7)
    C(48.4,54.6,dz=.1,d=8.6,tinta='#e8c0a4',pal=7,verde='#31594f',dec='ricca',cor=([3],[0],[7]),h0=4.0,piani=[3.4,3.0,2.7],assi=2,marca='onda',fregio='greca',tetto='pad',tegole=teg(3),cant=0,lati='s',lat_det=1,balconi=[(0,1,1,'ghisa')],terra=[bot('b',-.9,1.1,2.8,k='porta',ins='barbiere' if 0 else 'vino'),bot('f',1.7,.42,2.4)],base='zoccolo')
    C(54.6,59.6,dz=-.4,d=8.,tinta='#efe4cc',pal=3,verde='#40586a',dec='media',cor=([5],[0],[0]),h0=3.8,piani=[3.0,2.8,2.6,2.4],assi=2,marca=0,fregio=0,cant=.56,tetto='terrazza',parap='muro',pergola=False,torrino=2.4,balconi=[(1,0,1,'ringhiera')],terra=[bot('s',-1.1,1.1,2.8,ins='marinai'),bot('p',1.5,.5,2.5)],base='fascia')
    C(59.6,66.,dz=.3,d=8.2,tinta='#bb5a42',pal=0,verde='#2f5a5c',dec='bugne',cor=([6],[0],[0]),h0=4.0,piani=[3.2,3.1],assi=3,cima='loggia',nl=3,marca='marca',fregio=0,cant=.56,tetto='capanna',pend=.42,tegole=teg(1),balconi=[(0,1,1,'balaustra')],terra=[bot('a',-1.9,1.05,2.9,c='#5c5648'),bot('p',.2,.6,2.6),bot('a',2.1,.95,2.7,k='s')],base='bugnozoc')
    C(66.,70.6,dz=-.6,d=6.8,tinta='#b3bb94',pal=1,verde='#24473a',dec='povera',cor=([7],[7],[7]),h0=3.1,piani=[2.7],assi=2,fregio=0,cant=0,tetto='due',tegole=teg(2),lati='d',fianco0=0.,balconi=[],terra=[bot('a',-.8,1.05,2.5,c='#3f6f8a'),bot('p',1.3,.48,2.25)],base='pietra',lat_terra=[bot('f',0,.4,2.1)])
    with fr(74.75,QY,-62.3):muraglia(8.5,-.3,7.2,[foro(-2.4,1.1,.02,3.3,None,'a',dentro='porta',p=.6),foro(.5,1.1,.02,3.3,None,'a',p=.5),foro(3.1,.9,.02,2.9,None,'a',p=.5)],c=col('#a99d88'));cascata(-3.6,7.4,.02,2.2,3.);cascata(2.,7.3,.02,2.6,2.4)
    TERR.append((70.6,79.1,-70.,-62.3,QY+7.))
# ───────── collina
def T_(w,**o):return ('C',w,o)
def file_del_paese():
    S_=lambda w,**o:('S',w,o);G_=lambda w,t='limoni':('G',w,dict(tipo=t));V_=lambda w:('V',w,{})
    # prima strada, sopra il mercato e i pescatori: tutta a vista
    fila(2,12.0,-72.,[T_(6.6,tinta='#ecce8c',pal=7,dec='ricca',piani=[3.2,3.1],cima='loggia',nl=4,h0=3.3,tetto='pad',tegole=teg(4),terra='fpf'),T_(4.6,tinta='#c97a5e',pal=0,dec='media',piani=[2.9,2.9,2.8,2.4],h0=3.2,tetto='due',cima='oblo',dz=.5),G_(4.2,'palma'),T_(5.6,tinta='#e8c0a4',pal=1,dec='media',piani=[2.9,2.6],h0=3.1,tetto='falda',dz=-.4)],det=2)
    fila(2,9.7,-51.,[S_(2.6,archi=2),T_(7.4,tinta='#efd9a0',pal=6,dec='bugne',h0=3.4,piani=[3.4,3.2],assi=3,cima='loggia',nl=5,tetto='terrazza',parap='balaustra',pergola=True,balconi=[(0,1,1,'balaustra')],terra='apa'),G_(5.6,'limoni'),T_(5.0,tinta='#cf6f52',pal=5,dec='ricca',h0=3.2,piani=[3.2,3.0,2.9,2.5],tetto='due',altana=(0,-3.7,2.8,2.6),balconi=[(1,1,1,'ghisa')],dz=.45),T_(5.0,tinta='#d9b0a0',pal=1,dec='povera',h0=3.2,piani=[2.9,2.8],tetto='arretrato',pt=2.6,scala=dict(v=1,x0=-2.4) if 0 else None,aggetto=dict(f0=0,f1=0,x0=-2.2,x1=.3,p=.8))],det=2)
    fila(2,11.3,-25.4,[T_(6.2,tinta='#e6b56a',piani=[3.,2.9,2.7]),T_(5.,tinta='#e0a48e',piani=[3.,3.,2.8,2.5],tetto='capanna'),T_(5.7,tinta='#efe4cc',piani=[3.,2.8],tetto='terrazza'),S_(2.6,archi=1),T_(5.6,tinta='#cb8560',piani=[3.,3.,2.6],tetto='pad'),T_(5.7,tinta='#ecce8c',pal=7,dec='bugne',piani=[3.2,3.,2.8,2.6],tetto='due',lati='d')],det=1)
    fila(2,11.5,33.4,[T_(6.6,tinta='#efe4cc',piani=[3.,3.,2.8,2.6],lati='s'),T_(5.6,tinta='#d5895c',piani=[3.,2.9,2.7],tetto='pad'),S_(3.0)],det=1)
    fila(2,10.4,48.6,[T_(5.6,tinta='#d8a862',piani=[3.,2.9,2.8],dec='bugne',pal=0),G_(4.6,'vigna'),T_(6.4,tinta='#e0a48e',piani=[3.1,2.9,2.7],cima='loggia',nl=4,tetto='pad',dec='ricca',pal=1),T_(5.8,tinta='#ecdcb4',pal=9,piani=[2.9,2.7],tetto='capanna',dec='media')],det=2)
    # seconda strada
    fila(3,22.2,-72.,[T_(5.6,tinta='#efe4cc',dec='nuda',piani=[2.8,2.6],tetto='falda',dz=-.6),G_(5.4,'orto'),T_(6.4,tinta='#cf6f52',pal=0,dec='bugne',piani=[3.1,2.9,2.6],tetto='due'),T_(5.6,tinta='#ecce8c',pal=4,piani=[2.9,2.8,2.7],tetto='arretrato')],det=1)
    fila(3,20.4,-49.,[S_(2.5,archi=2),T_(6.6,tinta='#e0a48e',pal=1,dec='ricca',cor=([2],[0],[0]),piani=[3.2,3.,2.7],tetto='pad',det=2),T_(5.,tinta='#b3bb94',pal=0,dec='media',piani=[3.,2.9,2.8,2.5],tetto='due',cima='oblo',det=2),G_(4.7,'fichi'),T_(5.4,tinta='#e3b055',pal=1,dec='media',piani=[3.,2.9,2.6],tetto='terrazza',parap='ghisa',pergola=True,det=2),T_(3.8,dec='pietra',piani=[2.8,2.5],tetto='due')],det=1)
    fila(3,21.6,-21.,[T_(5.6,tinta='#c97a5e',piani=[3.,2.9,2.8]),T_(6.,tinta='#ecdcb4',dec='bugne',pal=7,piani=[3.1,3.,2.8],cima='loggia',nl=4,tetto='pad'),S_(2.5,archi=2),T_(5.3,tinta='#e6b56a',piani=[3.,3.,2.8,2.5],tetto='capanna'),T_(7.,tinta='#d9b0a0',dec='ricca',pal=0,piani=[3.2,3.,2.7],tetto='terrazza',parap='balaustra',lati='d')],det=1)
    fila(3,21.3,32.4,[T_(6.2,tinta='#e8c0a4',piani=[3.,2.9,2.7],lati='s',dec='media',tetto='due'),T_(5.4,tinta='#bb5a42',pal=5,piani=[3.,2.9,2.8,2.4],tetto='pad',dec='media'),S_(2.6),T_(4.,tinta='#efe4cc',piani=[2.9,2.6],tetto='falda')],det=1)
    villa()
    # terza
    fila(4,31.6,-67.,[T_(6.,dec='pietra',piani=[2.8],tetto='due',lati='s'),G_(4.6,'vigna'),T_(5.2,tinta='#dd9a55',pal=1,piani=[2.9,2.8,2.5],tetto='due'),G_(3.8,'fiori'),T_(6.4,tinta='#efe4cc',pal=9,piani=[2.9,2.7],tetto='terrazza',pergola=True)],det=1)
    fila(4,30.4,-41.,[T_(6.,tinta='#d5895c',piani=[3.,2.8,2.6],tetto='pad'),T_(4.8,tinta='#ecce8c',piani=[2.9,2.8,2.7,2.4],tetto='due',altana=(0,-3.6,2.5,2.4)),S_(2.4),T_(5.6,tinta='#c97a5e',pal=5,piani=[3.,2.7],tetto='capanna'),G_(4.2,'limoni'),T_(6.,tinta='#e8c0a4',piani=[3.,2.8,2.6],cima='loggia',nl=3,tetto='pad')],det=1)
    fila(4,32.,-12.,[S_(2.4),T_(5.,tinta='#efd9a0',piani=[2.9,2.8,2.6],tetto='due'),T_(4.6,tinta='#cf6f52',pal=1,piani=[2.9,2.9,2.7,2.4],tetto='capanna',cima='oblo'),T_(5.6,tinta='#efe4cc',piani=[2.9,2.7],tetto='due',lati='d')],det=1)
    fila(4,31.,32.4,[T_(5.4,tinta='#e6b56a',piani=[2.9,2.8,2.6],lati='s',tetto='pad'),T_(5.6,tinta='#efe4cc',dec='nuda',piani=[2.8,2.6],tetto='terrazza'),S_(2.4),G_(4.6,'palma'),T_(5.6,tinta='#e0a48e',piani=[2.9,2.8,2.5],tetto='due'),T_(6.,dec='pietra',piani=[2.7],tetto='falda',lati='d')],det=1)
    # quarta: passa dietro la chiesa
    fila(5,41.4,-60.,[T_(5.4,tinta='#efe4cc',dec='povera',piani=[2.7,2.4],tetto='due',lati='s'),G_(5.4,'orto'),T_(5.6,tinta='#dd9a55',piani=[2.8,2.6],tetto='falda'),G_(5.,'vigna'),T_(6.6,tinta='#d9b0a0',piani=[2.9,2.7],tetto='due')],det=1)
    fila(5,40.2,-32.,[S_(2.4),T_(5.6,tinta='#ecce8c',piani=[2.9,2.7,2.5],tetto='pad'),T_(5.,tinta='#c97a5e',piani=[2.8,2.7],tetto='due'),G_(4.6,'limoni'),T_(5.4,tinta='#efe4cc',piani=[2.8,2.7,2.5],tetto='terrazza'),T_(5.,tinta='#e0a48e',piani=[2.8,2.6],tetto='capanna')],det=1)
    fila(5,40.8,-4.,[T_(5.6,tinta='#d8a862',piani=[2.9,2.7],tetto='due'),S_(2.4),T_(5.2,tinta='#efd9a0',piani=[2.8,2.7,2.5],tetto='pad'),T_(5.4,tinta='#cb8560',piani=[2.8,2.7],tetto='due'),G_(4.6,'fichi'),T_(5.4,tinta='#efe4cc',piani=[2.8,2.6],tetto='falda'),T_(5.,tinta='#e8c0a4',piani=[2.8,2.7,2.5],tetto='due'),V_(4.4)],det=1)
    fila(5,40.2,34.,[T_(5.4,tinta='#c97a5e',piani=[2.8,2.6],tetto='pad'),V_(13.2),T_(5.4,tinta='#ecdcb4',piani=[2.7,2.4],tetto='due',lati='d')],det=1)
    oratorio(46.,zfila(5,46.)-1.2,40.2+.1,math.atan2(zfila(5,40)-zfila(5,52),12.));CASE.append((46.,-117.,9.))
    fila(6,48.,-32.,[T_(5.4,dec='pietra',piani=[2.6],tetto='due',lati='sd'),G_(7.,'vigna'),T_(5.4,tinta='#efe4cc',dec='povera',piani=[2.7,2.4],tetto='falda',lati='sd'),V_(4.),T_(5.6,tinta='#dd9a55',dec='povera',piani=[2.8,2.5],tetto='due',lati='sd'),G_(6.6,'orto'),T_(5.2,tinta='#e8c0a4',dec='povera',piani=[2.7,2.4],tetto='due',lati='sd'),G_(6.,'limoni'),T_(5.6,dec='pietra',piani=[2.7],tetto='due',lati='sd'),G_(7.,'orto'),T_(5.2,tinta='#ecce8c',dec='povera',piani=[2.7],tetto='falda',lati='sd'),V_(3.)],det=1)
def villa():  # villa padronale col giardino all'italiana, sopra la fine della calata
    k,y,xa,xb=3,20.8,50.6,71.;xc,z0=61.2,zfila(3,61.2)-3.6
    VISTE.setdefault(3,[]).append((50.6,71.));via_(3,y,xa,xb,10.5,'balaustra','ciottoli');pian([xa,y+.02,z0+1.2],[xb-xa,0,0],[0,0,-13.],'prato',G*.85,sub=2.6)
    casal(xc,z0-1.2,y,11.4,8.6,.10,det=2,tinta='#e9b58e',pal=0,verde='#31594f',dec='ricca',cor=([2,1,2,1,2],[4],[0]),h0=4.0,piani=[3.6,2.7],assi=[-4.5,-2.25,0,2.25,4.5],marca='greca',fregio='festoni',cant=.56,base='bugne',tetto='pad',tegole=teg(4),altana=(0,-4.3,4.2,3.6),lati='sd',lat_det=1,balconi=[(0,2,2,'balaustra')],terra=[bot('f',-4.5,.5,2.9),bot('f',-2.25,.5,2.9),bot('p',0,.8,3.1,a=1),bot('f',2.25,.5,2.9),bot('f',4.5,.5,2.9)]);CASE.append((xc,z0-5.,11.))
    P=lambda x,z,h,t:PIANTE.append([x,y,z,h,t]);P(53.0,z0+.4,9.6,'palma');P(69.4,z0+.1,8.4,'palma');[P(x,z0-7.6,zr(9.5,7.8),'cipresso') for x in(52.,54.4)];[P(x,z0+1.3,zr(1.5,1.1),'cespo') for x in(55.4,57.6,64.8,67.)];P(70.,z0-6.,6.,'ombrello')
    for x in(56.4,58.6,63.8,66.):tornito([(.30,0),(.42,.30),(.46,.55),(.50,.62),(.40,.62)],'cemento',col('#b9785a'),9,(x,y+.02,z0+2.2));PIANTE.append([x,y+.55,z0+2.2,1.7,'cespo'])
    for x in(55.,67.6):lampioncino(x,y,z0+2.6,2.6,.7)
    cascata(52.4,y+.9,zfila(3,52.4)+LARG+.05,2.6,4.);cascata(68.,y+.9,zfila(3,68.)+LARG+.05,3.,4.6)
def collina():
    file_del_paese()
    # salita di fianco alla chiesa, dal sagrato alla seconda strada
    x0,x1=28.9,31.7;n=25;gradini(x0,x1,YS,-88.2,n,4.9/n,.27);z1=-88.2-n*.27;pian([x0,21.3,z1],[x1-x0+.7,0,0],[0,0,-4.4],'lastre',col('#b9b1a4')*.72,sub=2.4)
    with fr((x0+x1)/2+.2,21.3,z1-4.4):muraglia(x1-x0+1.4,-2.,9.7,[foro(0,.95,.02,2.9,None,'a',dentro='porta',p=.5)],c=col('#ab9f8a'));cascata(.4,9.9,.02,2.2,3.2)
    for s,xx in((-1,x0),(1,x1)):P=np.array([[xx,YS,-88.2],[xx,YS,z1],[xx,22.2,z1],[xx,YS+.9,-88.2]]);pez(P if s<0 else P[[1,0,3,2]],[s,0,0],uvm(P if s<0 else P[[1,0,3,2]],(s,0,0)),[[0,1,2],[0,2,3]],col('#dccba8'),'intonaco2',.3) if s<0 else None
    fanale([x1-.05,20.6,-91.],ry=-math.pi/2,k=.8);TERR.append((6.4,32.6,-109.,-80.5,YS));TERR.append((8.,31.2,-80.6,-60.,QY));TERR.append((-70,70,-66.5,-44.,QY));TERR.append((-80,-70,-60.5,-44.,QY));TERR.append((70,80,-60.5,-44.,QY));ripiani_strada();TERR.append((-72.,71.,-73.,-60.,QY))
    muri_chiesa()
    for _ in range(95):
        z=zr(-50.,-75.5);t=zr(1.);x=lerp(-85.5,-76.2,t);a=hh(-85.5,z);y=lerp(a,min(a,QY+(6.2 if z<-64 else 0.)),t**1.2)
        if x>-79.5 and z>-61.:continue
        PIANTE.append([x,y-.4,z,*zp([(zr(3.6,2.2),'macchia'),(zr(3.2,1.9),'macchia2'),(zr(2.6,1.5),'cespo'),(zr(3.8,2.6),'ulivo'),(zr(2.4,1.6),'oleandro')])])
    global H
    H0=H;H=tagliata(H0)  # a destra il paese si dirada: case fra gli orti e fasce sul pendio gia' tagliato
    try:
        margine_destro()
        for i,y in enumerate(np.arange(6.,46.,2.9)):fascia(float(y)+zr(.5,-.5),73.+zr(3.),97.-zr(7.),1.9,ini=30.,ok=lambda x,z:x>72.4 and not(x>88 and z<-94) and fuori(x,z,1.5),piante=[('ulivo',.55),('vite',.8),('cespo',.6),('ulivo',.7)][i%4])
    finally:H=H0
    case_sparse();H=tagliata(H0)
    try:
        for i,y in enumerate(np.arange(50.,92.,3.6)):fascia(float(y),-14.,92.,1.9,ini=70.,ok=lambda x,z:z<-134 and libero(x,z,2.) and fuori(x,z,3.) and abs(hh(x,z+1.5)-hh(x,z-1.5))<3.6,piante=[('ulivo',.45),('vite',.75),('ulivo',.55)][i%3],passo=3.4)
    finally:H=H0
def muri_chiesa():  # il taglio nella collina attorno alla chiesa
    c=col('#a99d88')
    for x,s,z0,z1,h in((6.5,1,-80.5,-109.,13.),(32.5,-1,-94.,-109.,14.)):
        with fr(x,YS,(z0+z1)/2,ry=s*math.pi/2):
            muraglia(z0-z1,-1.,h,[foro(-8.2,.8,.02,2.5,None,'a',dentro='porta',p=.45)] if s>0 else [],'pietra',c)
            if s>0:edicola(-11.2,1.5,.02,1.05);cascata(-12.6,h+.1,.02,3.2,5.2);cascata(-9.2,h+.1,.02,2.6,3.4);cascata(-5.6,h+.1,.02,2.8,4.4,VERDI_ED)
    with fr(19.5,YS,-109.):muraglia(26.,-1.,22.,[],'pietra',c)
fuori=lambda x,z,m=0.:all(math.hypot(q[0]-x,q[1]-z)>q[2]*.72+m for q in CASE)
def casa_sola(x,z,n,w,dd,r,tt=None,piani=None,dec=None,**o):
    """casa di campagna infilata nel pendio: il retro entra nella terra, davanti un'aia bassa e sotto un secondo muretto con l'orto; (x,z) = centro"""
    sr,cr=math.sin(r),math.cos(r);t=1.9;P=lambda a,b:(x+cr*a+sr*b,z-sr*a+cr*b);y=np.mean([hh(*P(q,dd/2+t)) for q in(-w/2,0,w/2)])+1.35;pt=[P(q,g) for q in(-w/2,w/2) for g in(dd/2-1.,dd/2+t)];a=w/2+zr(2.4,1.0)
    TERR.append((min(q[0] for q in pt)+1.6,max(q[0] for q in pt)-1.6,min(q[1] for q in pt)+4.,max(q[1] for q in pt)-3.6,y,-1))
    pietra=dec=='pietra';casal(x+sr*dd/2,z+cr*dd/2,y,w,dd,r,det=o.pop('det',1),h0=o.pop('h0',3.1),piani=piani or [[2.9],[2.9,2.6],[2.8,2.5],[2.7]][n%4],tetto=tt or ['due','pad','falda','capanna','due','terrazza','arretrato'][n%7],dec=dec or zp(['povera','media','bugne','povera']),lati='sd',sotto=2.6,fianco0=-2.6,retro0=0.,sporco=1.1,**o);CASE.append((x,z,8.6))
    k=col(zp(['#8d8371','#9a8e78','#857d70']))*zr(.95,.75)
    with fr(x,y,z,ry=r):
        zz=dd/2+t;gd=zp([-1,1]);gi=max(-7.,min(-2.6,min(hh(*P(q,zz+.3)) for q in(-a,0,a))-y-1.6));modan([(-a,zz),(a,zz)],[(0,gi),(0,.05),(.04,.05),(.04,.62),(-.30,.62),(-.30,.0)],'pietra',k,0.,passo=4.,x=.35);pian([-a,.02,zz-.1],[2*a,0,0],[0,0,-t-1.],zp(['lastre','terra','ciottoli']),col('#b0a48e')*.6,sub=4.)
        for s in(-1,1):pian([s*a,gi,zz] if s>0 else [-a,gi,zz-6.],[0,0,-6.*s],[0,.5-gi,0],'pietra',k*.95,sub=6.,x=.35)
        yb=hh(*P(0,zz+3.))-y+1.0;yb=min(max(yb,-3.6),-1.3);a2=a+zr(1.5,-.8);q0=zr(1.2,-1.2);modan([(q0-a2,zz+2.6),(q0+a2,zz+2.6)],[(0,yb-4.2),(0,yb+.12),(-.35,yb+.12),(-.35,yb)],'pietra',k*zr(1.05,.85),0.,passo=4.,x=.35);pian([q0-a2,yb,zz+2.4],[2*a2,0,0],[0,.25,-2.4],'prato',G*.8,sub=4.)
        for q in assi_(2*a2-1.,max(3,int(a2)),0,.5):
            u=zr(1.);PIANTE.append([*mondo([q0+q,yb+.1,zz+zr(2.0,.7)]).tolist(),*((zr(3.4,2.3),'ulivo') if u<.35 else (zr(1.9,1.1),'cespo') if u<.8 else (zr(2.3,1.5),'oleandro'))])
        if n%2:cascata(zr(-a+1.2,a-1.2),.62,zz,zr(3.2,1.8),zr(2.4,1.6))
        if n%3==0:pergola(-w/2,w/2-1.,zz-.4,dd/2+.3,0.,2.3,1.)
        PIANTE.append([*mondo([gd*(a-.4),-.1,dd/2-1.2]).tolist(),*[(zr(10.,7.),'cipresso'),(zr(8.5,6.),'palma'),(zr(11.5,8.5),'ombrello'),(zr(6.,4.5),'albero')][n%4]])
        if n%3==2:baracca(gd*-(a-1.5),.02,dd/2-.6,0.);
        if n%2==0:lampada([0,3.,dd/2+1.6],.7);sfera([.9,2.6,dd/2+.12],.07,LAMPA,col([1,.72,.40]),5,3)
def margine_destro():  # oltre l'ultima creuza le case si staccano, fra ulivi e vigne
    for i,(x,z,w,d,r,o) in enumerate(((78.6,-79.4,6.4,7.4,-.10,dict(tinta='#e6b56a',pal=0,dec='media',tetto='due',piani=[2.9,2.8],det=2)),(86.4,-86.6,7.4,7.2,-.18,dict(tinta='#cf6f52',pal=1,dec='bugne',tetto='pad',piani=[3.,2.8],det=2)),(76.8,-91.4,5.6,7.2,.02,dict(tinta='#efe4cc',dec='povera',tetto='capanna',piani=[2.8,2.6,2.4],det=2)),(84.4,-99.4,6.6,7.,-.12,dict(dec='pietra',tetto='due',piani=[2.7])),(71.2,-103.4,6.2,7.4,.0,dict(tinta='#e0a48e',dec='media',tetto='falda',piani=[2.8,2.6])),(78.4,-112.6,6.8,7.2,-.10,dict(tinta='#ecce8c',dec='povera',tetto='arretrato',piani=[2.8])),(66.6,-117.4,6.,7.2,.05,dict(tinta='#c97a5e',dec='media',tetto='due',piani=[2.8,2.5])))):
        o=dict(o);casa_sola(x,z,i,w,d,r,o.pop('tetto'),o.pop('piani'),o.pop('dec'),**o)
def case_sparse():  # case di campagna sulla collina
    Q=[];t=0;T=tagliata(H)
    while len(Q)<38 and t<6000:
        t+=1;x=zr(250,-112);d=zr(240,34);z=float(coast(np.clip(x,-70,70)))-d if abs(x)<100 else float(coast(x))-d
        if (-100<x<95 and z>-145) or (x<-90 and z>-62) or (abs(x-176)<28 and d<52) or (90<x<214 and -142<z<-90):continue
        if any(math.hypot(q[0]-x,q[1]-z)<(13. if zb(.3) else 21.) for q in Q) or not libero(x,z,8.) or not fuori(x,z,7.):continue
        if abs(hh(x+4,z)-hh(x-4,z))>4. or abs(hh(x,z+4)-hh(x,z-4))>7.5 or any(float(T(x+i,z+j))<hh(x+i,z+j)-.7 for i in(-6,6) for j in(-6,7)):continue
        n=len(Q);casa_sola(x,z,n,zr(9.4,5.6),zr(8.4,6.6),zr(.28,-.28)-x*.0016,dec='pietra' if n%6==1 else None);Q.append((x,z))
# ───────── strada costiera, paesi lontani
_strada0=strada;SCESA=72.  # metri di discesa verso la calata
def _discesa(H0,x0):return lambda x,z:lerp(np.full(np.shape(np.asarray(x,float)),QY-.3),H0(x,z),ss(1.,SCESA,np.abs(np.asarray(x,float))-abs(x0)))
def strada(xa,xb,d,larg=5.,passo=4.):
    global H,add
    H0=H;A=add
    if xa==-78:xa=-97.;[PIANTE.append([xa+zr(3.,-2.),hh(xa,coast(xa)-d+q)-.2,float(coast(xa))-d+q,*t]) for q,t in((1.5,(9.5,'ombrello')),(-2.,(2.8,'macchia')),(3.6,(3.2,'macchia2')),(-4.5,(8.,'cipresso')))]
    if xa==80:
        H=_discesa(H0,xa);k=col('#8d8371')*.62
        def add(P,N,U,F,c,m,x=0.):  # la scarpata a monte diventa un muro a scarpa, col verde in cima
            if m!=TERRA:return A(P,N,U,F,c,m,x)
            P=np.array(P,float);n=len(P)//2;P[n:]=P[:n]+(P[n:]-P[:n])*[.34,1.06,.34];s_=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:n,[0,2]],axis=0).T))]
            for i in range(3):a,b=P[:n]+(P[n:]-P[:n])*i/3,P[:n]+(P[n:]-P[:n])*(i+1)/3;A(np.r_[a,b],[0,.22,.97],np.r_[np.c_[s_,0*s_+i*1.8],np.c_[s_,0*s_+(i+1)*1.8]]/2.6,F,k*(1.05,1.,.92)[i],'pietra',(.55,.3,.45)[i])
            for a,b in zip(P[n:],P[n+1:]):
                if zb(.8):u=zr(1.);q=a+(b-a)*u;PIANTE.append([q[0],q[1]-.5,q[2]-zr(1.4,.3),*zp([(zr(2.4,1.4),'cespo'),(zr(3.2,2.),'macchia'),(zr(2.6,1.7),'oleandro'),(zr(4.4,3.),'ulivo'),(zr(2.8,1.8),'macchia2')])])
                if zb(.22):q=(a+b)/2;cascata(q[0],q[1]+.1,q[2]+.25,zr(3.4,2.),zr(3.4,2.),VERDI_ED if zb(.6) else None)
    try:_strada0(xa,xb,d,larg,passo)
    finally:H=H0;add=A
def ripiani_strada():  # il terreno si apre dove passa la discesa di destra e riparte da sopra il muro
    X=np.arange(80.,80.+SCESA-20.,4.);d,l=22.,5.;Y=_discesa(H,80.)
    for a,b in zip(X,X[1:]):m=(a+b)/2;z=float(coast(m))-d;TERR.append((a,b,z-l/2+4.4,z+l/2-1.,float(Y(m,z))+.3,5.))
def casetta(w,d,h,c,tt,tg,lato=0):  # casa lontana: pochi triangoli, ma con finestre vere, persiane e un tetto suo
    st=dict(c=c,m='intonaco2',cor=c*1.1);nb=max(2,round(w/2.6));nf=max(1,int((h-.4)/2.9));v=col(zp(VERDI_L))
    for ax,(a,b) in enumerate(((w,d),(d,w),(d,w))):
        with fr(0,0,0,ry=(0,1,-1)[ax]*math.pi/2):
            pian([-a/2,-3.,b/2],[a,0,0],[0,h+3.,0],'intonaco2',c,nu=2 if ax==0 else 1,nv=2)
            if ax and zb(.4):continue
            for f in range(nf):
                for i in range(nb if ax==0 else 2):
                    if zb(.12):continue
                    X=(i-((nb if ax==0 else 2)-1)/2)*a/(nb if ax==0 else 2);y=1.0+f*2.95;pian([X-.42,y,b/2+.03],[.84,0,0],[0,1.35,0],VETRO,col('#e9e4d8'),nu=1,nv=1,uv=(0,0,1,1),x=zr(.98,.02))
                    if ax==0 and zb(.75):[pian([X+s*.72-.28,y,b/2+.05],[.56,0,0],[0,1.35,0],'persiana',v,nu=1,nv=1,uv=(0,0,1,1)) for s in(-1,1)]
    with fr(0,0,d/2):
        if tt=='due':tetto2(w,d,h,c,tg)
        elif tt=='capanna':
            with fr(-0.,0,-d/2,ry=math.pi/2):
                with fr(0,0,w/2):tetto2(d,w,h,c,tg)
        elif tt=='falda':pian([-w/2-.2,h-.12,.4],[w+.4,0,0],[0,d*.26+.2,-d-.6],*tg,nu=1,nv=1);[add(np.array([[s*w/2,h,0],[s*w/2,h,-d],[s*w/2,h+d*.26,-d]])[::1 if s>0 else -1],[s,0,0],[[0,0],[1,0],[1,.5]],[[0,1,2]],c,'intonaco2') for s in(-1,1)]
        elif tt=='terrazza':pian([-w/2,h-.02,0],[w,0,0],[0,0,-d],'mattoni',col('#c79a7c')*.75,nu=1,nv=1);modan(GIRO(w,d),[(0,0),(0,.9),(-.22,.9),(-.22,0)],'intonaco2',c,h,passo=9.);box([w*.2,h+1.1,-d*.6],[2.4,2.2,2.4],'intonaco2',c,f='xXYZ',sub=9)
        else:padiglione(w,d,h,zr(2.,1.4),tg,.3)
        if tt!='terrazza':box([zr(w*.3,-w*.3),h+1.6,-d*.5],[.5,1.6,.5],'intonaco2',c,f='xXYZ',sub=9)
def tetto2(w,d,h,c,tg):  # due falde semplici, timpani compresi
    t=d*.21;pian([-w/2-.15,h-.15,.4],[w+.3,0,0],[0,t+.15,-d/2-.4],*tg,nu=2,nv=1);pian([w/2+.15,h-.15,-d-.4],[-w-.3,0,0],[0,t+.15,d/2+.4],*tg,nu=1,nv=1);pian([-w/2-.15,h-.27,.4],[w+.3,0,0],[0,.12,0],'cemento',tg[1]*.8,nu=1,nv=1)
    for s in(-1,1):add(np.array([[s*w/2,h-.01,0],[s*w/2,h-.01,-d],[s*w/2,h+t,-d/2]])[::1 if s>0 else -1],[s,0,0],[[0,0],[d/3.2,0],[d/6.4,t/3.2]],[[0,1,2]],c,'intonaco2')
def villaggio(x0,x1,n,d0=8,d1=90):  # paese lontano: file accostate sul mare, case che salgono, chiesa col campanile, muri di fascia
    Q=[];xm=(x0+x1)/2;L=abs(x1-x0)
    def metti(x,z,w,d,h,r,tt=None):
        y=hh(x,z)
        if y<.8:return False
        Q.append((x,z));CASE.append((x,z,6.));c=col(zp(TINTE_L))*zr(1.04,.9)
        with fr(x,y-.4,z,ry=r):casetta(w,d,h,c,tt or zp(['due','due','pad','capanna','falda','terrazza']),teg())
        return True
    x=x0+L*.12
    while x<x1-L*.12 and len(Q)<n*.42:  # palazzata: case attaccate, altezze diverse
        w=zr(7.,4.6);z=float(coast(x))-d0-3.-zr(1.2);t=math.atan2(-float(coast(x+3)-coast(x-3))/6.,1);metti(x+w/2,z-4.,w+.1,8.,zr(14.,8.),t);x+=w*math.cos(t) if zb(.86) else w+3.
    k=0
    while len(Q)<n and k<n*16:
        k+=1;x=zr(x1,x0);z=float(coast(x))-d0-13-(zr()**1.5)*(d1-d0);
        if any(math.hypot(a-x,(b-z)*1.25)<8.4 for a,b in Q):continue
        metti(x,z,zr(8.6,5.6),zr(8.4,6.4),zr(11.5,5.6),zr(.25,-.25)-float(coast(x+4)-coast(x-4))/8.)
    x=xm+zr(L*.12,-L*.12);z=float(coast(x))-d0-30.;y=hh(x,z);c=col(zp(['#ecdcb4','#e8c0a4','#efe4cc']))  # chiesa
    with fr(x,y-.5,z,ry=-float(coast(x+4)-coast(x-4))/8.):
        with fr(0,0,0):casetta(9.,17.,9.,c,'capanna',teg(5))
        with fr(-7.2,0,3.):
            a=3.6;[pian([-a/2,-3.,a/2],[a,0,0],[0,23.,0],'intonaco2',c*.98,nu=1,nv=4) if 0 else None for _ in(0,)];box([0,8.5,0],[a,23.,a],'intonaco2',c,f='xXZ',sub=6.);box([0,20.3,0],[a+.5,.4,a+.5],'cemento',MARMO,sub=9);[box([sx*(a/2-.4),22.,sz*(a/2-.4)],[.8,3.2,.8],'intonaco2',c,f='xXZ',sub=9) for sx in(-1,1) for sz in(-1,1)];box([0,23.8,0],[a+.5,.5,a+.5],'cemento',MARMO,sub=9);tornito([(1.75,0),(1.5,1.1),(.8,2.),(.12,2.9)],'ruggine',col('#6f9c8c'),8,(0,24.,0));LAMPS.append([*mondo([0,22,3.4]).tolist(),1.])
    CASE.append((x,z,12.))
    for i in range(3 if L<120 else 7):
        a=lerp(x0-20,x1+20,zr());fascia(float(hh(a,float(coast(a))-d0-zr(d1,30.))),a-zr(34,18),a+zr(34,18),2.6,ini=14.,ok=lambda q,zz:libero(q,zz,1.5),piante=('ulivo',.2),passo=6.)
    for i in range(max(3,n//5)):x=lerp(x0,x1,(i+.5)/max(3,n//5));z=float(coast(x))-9;LAMPS.append([x,hh(x,z)+5,z,1.2])
# ───────── terreno: sotto il paese scende di quanto serve, le strade e i muri fanno il resto
_terreno0=terreno;_falesie0=falesie
def tagliata(H0):  # quota del terreno dopo gli sbancamenti; a destra del paese il taglio si raccorda con un pendio, non con una rupe
    T=sorted(TERR,key=lambda t:t[4])
    def giu(x,z):
        x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float));h=np.array(H0(x,z),float);v=x>68.
        for x0,x1,z0,z1,y,*j in T:
            dx=np.maximum(np.maximum(x0-2.4-x,x-x1-2.4),0);dz=np.maximum(np.maximum(z0-5.4-z,z-z1-4.6),0);e=np.hypot(dx,dz);k=(e<=0)|(v&(x0>-90)&(e<60)) if j!=[-1] else e<=0;h=np.where(k,np.minimum(h,y-.7+(j[0] if j else 0.)*(e>0)+e*(1.3 if j else 1.02)),h)
            for a,b,q,lx,lz in RIEMPI:  # la fila di sotto scava fin sotto le case di questa: si rimette la terra
                if q==y and not j:l=z-np.interp(x,lx,lz);h=np.where((x>a+.4)&(x<b-.4)&(l<-4.5)&(l>-21.),np.maximum(h,y-.7-np.maximum(0,-l-12.5)*.9),h)
        return h
    return giu
def _col_taglio(f):
    def g():
        global H
        H0=H;H=tagliata(H0)
        try:f()
        finally:H=H0
    return g
def terreno():  # due passate: la prima, a colline intere, serve solo per la trama; cosi' dove il pendio e' tagliato l'erba non si pettina
    global add
    A=add;U_=[]
    def prova(P,N,U,F,c,m,x=0.):
        if m==TERRA and GR=='colline':U_.append(np.asarray(U,float))
    def vera(P,N,U,F,c,m,x=0.):
        if m==TERRA and GR=='colline' and U_:
            u=U_.pop(0)
            if len(u)==len(np.asarray(P)):U=u
            Q=np.asarray(P,float);I=np.asarray(F);f=np.cross(Q[I[:,1]]-Q[I[:,0]],Q[I[:,2]]-Q[I[:,0]]);f*=np.sign(f[:,1:2]+1e-12);M=np.zeros_like(Q);[np.add.at(M,I[:,k],f) for k in range(3)];M/=np.linalg.norm(M,axis=1,keepdims=True)+1e-9;N=np.asarray(N,float);N=N/np.linalg.norm(N,axis=1,keepdims=True);N=np.where(M[:,1:2]<N[:,1:2]-.12,M,N)
        A(P,N,U,F,c,m,x)
    try:add=prova;_terreno0();add=vera;_col_taglio(_terreno0)()
    finally:add=A
falesie=_col_taglio(_falesie0)
# ───────── verde
def verde():
    qx=np.array([c[0] for c in CASE]);qz=np.array([c[1] for c in CASE]);qr=np.array([c[2] for c in CASE])
    def libero(x,z,r=0):return not len(qx) or bool(np.all(np.hypot(qx-x,qz-z)>qr+r))
    cel={}
    def vicino(x,z,r):
        i,j=int(x//4),int(z//4);n=int(r//4)+1
        return any((a-x)**2+(b-z)**2<r*r for p in range(i-n,i+n+1) for q in range(j-n,j+n+1) for a,b in cel.get((p,q),()))
    def metti(x,z,t,h,r,dy=-.15):
        if vicino(x,z,r):return False
        cel.setdefault((int(x//4),int(z//4)),[]).append((x,z));dy=-h*.32 if t in('macchia','macchia2','cespo') else dy;ALB.append([x,hh(x,z)+dy,z,h/AL[t][2],AL[t][0]]);return True
    ban=lambda x,z:(-76.5<x<74.5 and z>-123.) or (-36<x<44 and z>-137.) or (abs(x)<100 and z>-66.)
    M=2600 if SV else 11000;n=0
    X=rng.uniform(-1,1,M*9);X=np.sign(X)*(np.abs(X)**1.25)*980;d=5+rng.random(M*9)**1.55*520;Z=coast(X)-d;Y=H(X,Z);g=4.;sl=np.hypot(H(X+g,Z)-H(X-g,Z),H(X,Z+g)-H(X,Z-g))/(2*g);dn=fbm(X*.012+4,Z*.012,3);d2=fbm(X*.05+9,Z*.05+2,2);u=rng.random(M*9);w=rng.random(M*9)
    for i in range(len(X)):
        if n>=M:break
        x,z,a=float(X[i]),float(Z[i]),abs(float(X[i]));bosco=max(ss(.36,.56,dn[i]),.80 if d[i]<230 and a<330 else 0);far=d[i]>300 or a>520;olivi=-20<x<96 and -205<z<-120
        if Y[i]<2.2 or ban(x,z) or u[i]>.10+.90*bosco*(.45+.8*d2[i])*(.45 if olivi else 1.) or sl[i]>1.5:continue
        if not libero(x,z,1.0):continue
        k=w[i]
        if sl[i]>.75 or d[i]<26:t,h,r=('macchia',rnd(3.4,1.8),1.9) if k<.42 else ('macchia2',rnd(2.8,1.5),1.7) if k<.72 else ('cespo',rnd(2.8,1.5),1.4) if k<.90 else ('ombrello',rnd(9.5,6.),4.)
        elif olivi or a<230 and d[i]<150 and k<.50:t,h,r=('ulivo',rnd(5.2,3.6),3.3) if k<.8 or not olivi else ('cipresso',rnd(10.,6.5),2.4)
        elif far:t,h,r=('leccio',rnd(9,5.5),3.8) if k<.55 else ('ombrello',rnd(13,8),5.) if k<.80 else ('albero',rnd(8,5),3.6)
        else:t,h,r=('leccio',rnd(7,4),3.) if k<.36 else ('ombrello',rnd(12.5,7.5),4.6) if k<.62 else ('albero',rnd(7,4.4),3.) if k<.76 else ('macchia',rnd(3.6,2.2),2.) if k<.92 else ('cipresso',rnd(11.5,7),2.4)
        n+=metti(x,z,t,h,r)
    for c in CASE:  # intorno alle case sparse e al faro
        if c[2]>7.5 and abs(c[0])<260 and rnd()<.75:
            for _ in range(int(rng.integers(1,4))):a=rnd(6.28);x,z=c[0]+math.cos(a)*(c[2]+1.4),c[1]+math.sin(a)*(c[2]+1.4);(libero(x,z,.3) and not ban(x,z)) and metti(x,z,*pick([('cipresso',rnd(10,6),1.6),('oleandro',rnd(2.8,1.8),1.3),('ulivo',rnd(4.6,3.4),2.4),('palma',rnd(8.5,6),2.),('cespo',rnd(2.2,1.4),1.2)]))
    for x,h in((-72.5,7.6),(-29.6,8.2),(-11.9,7.0),(43.,7.6),(57.4,7.0),(66.8,8.4)):z=-56.3;ALB.append([x,QY-.05,z,h/AL['palma'][2],AL['palma'][0]]);box([x,QY+.1,z],[1.5,.24,1.5],'cemento',col('#c3bcae'),f='xXYzZ')
    for x in(-128.,-139,-118.5,-122,-134,-145):z=rnd(-22,-34);metti(x,z,'ombrello',rnd(10.5,8),4.)
    for p in PIANTE:t=p[4];ALB.append([p[0],p[1]-(.05 if t not in('macchia','macchia2','cespo') else p[3]*.20),p[2],p[3]/AL[t][2],AL[t][0]])
verde=_col_taglio(verde)
def dopo_case():pass
