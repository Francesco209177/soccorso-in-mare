# ───────── banchina, spiaggia e cala vive: tavolini, ombrelloni di foglie, amache, canoe in secca, reti stese, carretti di frutta, bandierine, galline. Gira nell'ambito di mondo_tropici.py
V['spiaggia']=[]   # gente fuori dalla banchina: [tipo, clip, x, y, z, giro, quota del sedile, oggetto]
def gente(t,cl,x,z,h,sed=None,y=None,og=0):V['spiaggia'].append([t,cl,*r2([x,hh(x,z) if y is None else y,z]),round(h,2),sed if sed is None else round(sed,2),og])
def ombrellone_p(x,z,y,r=1.35,h=2.35):  # palo di palma e cappello di foglie
    with fr(x,y,z,rz=rnd(.05,-.05)):
        tubo([[0,-.3,0],[.03,h*.6,0],[0,h,0]],[.055,.05,.045],'palma',col('#a89070'),6);n=11;q=np.arange(n+1)/n*2*np.pi;c=PAGLIA[1]*rnd(1.08,.88)
        for y0,r0,y1,r1 in((h-.42,r,h+.10,r*.42),(h+.02,r*.52,h+.42,.05)):P=np.r_[np.stack([np.cos(q)*r0,0*q+y0+.05*np.sin(q*4),-np.sin(q)*r0],1),np.stack([np.cos(q)*r1,0*q+y1,-np.sin(q)*r1],1)];N=np.stack([np.cos(q)*.6,0*q+.8,-np.sin(q)*.6],1);U=np.r_[np.stack([q/6.28*3,0*q],1),np.stack([q/6.28*3*.4,0*q+.55],1)];add(P,np.r_[N,N],U,griglia(n,1),c,'paglia');add(P-[0,.02,0],-np.r_[N,N],U,griglia(n,1)[:,::-1],c*.55,'paglia')
        fr_=np.r_[np.stack([np.cos(q)*r*1.0,0*q+h-.64+.05*np.sin(q*7),-np.sin(q)*r],1),np.stack([np.cos(q)*r,0*q+h-.42+.05*np.sin(q*4),-np.sin(q)*r],1)];add(fr_,np.r_[N,N],np.r_[np.stack([q/6.28*3,0*q],1),np.stack([q/6.28*3,0*q+.12],1)],griglia(n,1),c*.9,'paglia');add(fr_,-np.r_[N,N],np.r_[np.stack([q/6.28*3,0*q],1),np.stack([q/6.28*3,0*q+.12],1)],griglia(n,1)[:,::-1],c*.5,'paglia')
def lettino(x,z,ry,y=None,c=None):
    y=hh(x,z) if y is None else y;c=col(c or pick(['#f3eee0','#d8503a','#2f8fa0','#e9b43a']))
    with fr(x,y,z,ry=ry):
        l=col('#b8956a');[box([s*.32,.30,0],[.06,.07,1.9],'assi',l,f='xXYZ',sub=9) for s in(-1,1)];[box([s*.32,.14,q],[.06,.30,.06],'assi',l,f='xXzZ',sub=9) for s in(-1,1) for q in(-.8,.75)];pian([-.30,.36,.95],[.6,0,0],[0,0,-1.15],'tessuto',c,nu=1,nv=2);pian([-.30,.36,-.20],[.6,0,0],[0,.46,-.62],'tessuto',c,nu=1,nv=1);pian([.30,.36,-.20],[-.6,0,0],[0,.46,-.62],'tessuto',c*.7,nu=1,nv=1);box([0,.74,-.70],[.46,.09,.22],'tessuto',BIANCO,rx=.93,sub=9)
def telo(x,z,ry,c1,c2):
    y=hh(x,z)+.03
    with fr(x,y,z,ry=ry):
        for i in range(6):pian([-.45,0,.9-i*.3],[.9,0,0],[0,.0,-.3],'tessuto',col(c1 if i%2 else c2),nu=1,nv=1)
def tavola_surf(p,ry,rz,rx,c1,c2,L=2.1):
    with fr(*p,ry=ry,rx=rx,rz=rz):
        n=12;t=np.linspace(0,1,n+1);w=.27*np.sin(np.clip(t*.94+.03,0,1)*math.pi)**.55;y=t*L
        for s in(-1,1):
            P=np.r_[np.stack([-w,y,0*t+.03*s],1),np.stack([w,y,0*t+.03*s],1)];F=griglia(n,1);c=np.where((np.abs(np.r_[t,t]-.62)<.10)[:,None],col(c2),col(c1));add(P,[0,0,s],[0,0],F[:,::-1] if s>0 else F,c,246)
        for s in(-1,1):add(np.r_[np.stack([s*w,y,0*t-.03],1),np.stack([s*w,y,0*t+.03],1)],[s,0,0],[0,0],griglia(n,1) if s<0 else griglia(n,1)[:,::-1],col(c2),246)
def gallina(x,z,ry,y=None,c=None,becca=False,s=1.):
    c=col(c or pick(['#8a3f1c','#e9e2d0','#2c2620','#b0662c']));y=hh(x,z) if y is None else y
    with fr(x,y,z,ry=ry,s=s):
        with fr(0,.21,0,rx=.42 if becca else -.05):
            sfera([0,0,0],.115,VERN,c,8,6,.95);sfera([0,.03,-.10],.075,VERN,c*.9,7,5);a=[0,.05,.08];b=[0,.20,.14] if not becca else [0,.02,.22];tubo([a,b],[.055,.035],VERN,c,6);sfera(b,.036,VERN,c,6,5);tri([b[0]-.0,b[1]+.02,b[2]+.02],[b[0]+.004,b[1]+.065,b[2]],[b[0],b[1]+.03,b[2]-.04],VERN,col('#c8281c'));tri([b[0],b[1]+.03,b[2]-.04],[b[0]+.004,b[1]+.065,b[2]],[b[0]-.0,b[1]+.02,b[2]+.02],VERN,col('#c8281c'));tubo([[b[0],b[1]-.005,b[2]+.03],[b[0],b[1]-.012,b[2]+.065]],[.012,.002],VERN,col('#e0a02c'),4)
            for q in(-1,0,1):A,B,C=[q*.02,.02,-.12],[q*.05-.02,.17,-.24],[q*.05+.03,.13,-.26];tri(A,B,C,VERN,c*.8);tri(C,B,A,VERN,c*.8)
        for q in(-.035,.035):rod([q,.13,0],[q,.0,.01],.007,VERN,col('#d8a040'),3);[rod([q,.005,.01],[q+e,.004,.05],.005,VERN,col('#d8a040'),3) for e in(-.02,0,.02)]
def carretto(x,z,ry,k=(0,3)):  # carretto di frutta a due ruote con la tenda a righe
    with fr(x,QY,z,ry=ry):
        box([0,.72,0],[1.9,.08,.95],'assi',col('#c9a062'));[box([0,.86,q],[1.9,.22,.04],'doghe',col('#2f8fa0')) for q in(-.46,.46)];[box([q,.86,0],[.04,.22,.95],'doghe',col('#2f8fa0')) for q in(-.94,.94)];ruota(-.25-.0,.36,.55,.36,.07,col('#c9482f'),14) if 0 else None
        for q in(-.56,.56):
            with fr(0,.42,q,ry=math.pi/2):tubo([[math.cos(t)*.40 if 0 else 0,math.sin(t)*.40,math.cos(t)*.40] for t in np.linspace(0,2*math.pi,15)],.035,'assi',col('#c9482f'),5);[rod([0,0,0],[0,math.sin(t)*.38,math.cos(t)*.38],.016,'assi',col('#c9482f'),4) for t in np.arange(6)*math.pi/3]
        [rod([.9,.70,q],[1.75,.86,q],.025,'assi',col('#8d6d45'),5) for q in(-.36,.36)];rod([-.85,.7,.3],[-.85,.0,.3],.03,'assi',col('#8d6d45'),5)
        for i,j in enumerate(k):frutti(j,[-.9+i*.9,.93,.42],[.88,0,0],[0,.04,-.84])
        [rod([a,.75,b],[a,2.05,b],.022,'assi',BIANCO,5) for a in(-.88,.88) for b in(-.42,.42)];ogt('casco',[-.6,1.72,.1],s=2.6);ogt('casco',[.5,1.70,-.1],s=2.6,ry=2.)
    q=[x,QY+2.12,z];n=6;w=2.2
    with fr(x,QY+2.05,z,ry=ry):
        for i in range(n):
            a=-w/2+i*w/n;cc=BIANCO if i%2 else col('#d8503a')
            for s in(-1,1):pian([a if s>0 else a+w/n,0,s*.72],[s*w/n,0,0],[0,.32,-s*.72],'tessuto',cc,nu=1,nv=1);pian([a if s>0 else a+w/n,-.14,s*.72],[s*w/n,0,0],[0,.14,0],'tessuto',cc,nu=1,nv=1);pian([a if s<0 else a+w/n,0,s*.72],[-s*w/n,0,0],[0,.32,-s*.72],'tessuto',cc*.6,nu=1,nv=1)
def dondolo(x,z,ry,y):ogt('dondolo',[x,y-.1,z],ry=ry,s=1.05,c=G*1.6)
def bandierine(a,b,g=.05,passo=.55):  # filo di bandierine mosse dal vento
    TAV=['#e2553a','#f6efdc','#1f8fa3','#f2c230','#3f9a5a','#d94f8a'];p,q=np.array(a,float),np.array(b,float);L=np.linalg.norm(q-p);g=g*L;filo(p,q,g,10,.007,col('#cfcabd'));n=int(L/passo);ry=math.atan2(-(q[2]-p[2]),q[0]-p[0])
    for i in range(1,n):t=i/n;m=lerp(p,q,t);m[1]-=4*g*t*(1-t);V['tele'].append(['p',*r2(m),round(ry,3),.32,.40,round(math.atan2(q[1]-p[1]-4*g*(1-2*t),L),2),TAV[i%6],TAV[i%6],i%256])
def lucine(a,b,g,n=14,k=.3,cc=True):  # lampadine colorate
    P=filo(a,b,g,12,.011);C=['#ffc070','#ff7a5a','#6fd0c0','#ffd070','#ff9ac0']
    for i in range(1,n):t=i/n;m=lerp(np.array(a,float),np.array(b,float),t);m[1]-=4*g*t*(1-t)+.07;bulbo(m,.055,C[i%5] if cc else '#ffc070')
    for t in(.25,.75):m=lerp(np.array(a,float),np.array(b,float),t);LAMPS.append([float(m[0]),float(m[1]-g),float(m[2]),k])
def attrezzi():pass
def attrezzi_t():
    zl=QZ-2.7;XS=[-63.,-49.,-35.,-21.,-7.,7.,21.,35.,49.,63.]
    for x in XS:lampione(x,zl,QY,.95)
    for i,(a,b) in enumerate(zip(XS,XS[1:])):
        p,q=[a,QY+3.25,zl],[b,QY+3.25,zl]
        if i%2==0:lucine(p,q,.6,18,.32)
        else:bandierine(p,q)
    # pali verso le case e fili di traverso sulla piazza e davanti alla locanda
    for x,z in((-24.6,-57.6),(-13.4,-57.6),(-3.6,-60.),(13.2,-60.)):tubo([[x,QY,z],[x,QY+4.3,z]],[.07,.05],'assi',BIANCO*.9,7);sfera([x,QY+4.36,z],.08,VERN,col('#e9b43a'),7,5)
    bandierine([-21,QY+3.3,zl],[-24.6,QY+4.2,-57.6]);bandierine([-21,QY+3.3,zl],[-13.4,QY+4.2,-57.6]);bandierine([-7,QY+3.3,zl],[-13.4,QY+4.2,-57.6]);lucine([-24.6,QY+4.2,-57.6],[-13.4,QY+4.2,-57.6],.7,18,.35);lucine([-7,QY+3.3,zl],[-3.6,QY+4.2,-60.],.5,14,.3);lucine([7,QY+3.3,zl],[13.2,QY+4.2,-60.],.5,14,.3);bandierine([-3.6,QY+4.2,-60],[13.2,QY+4.2,-60.]);bandierine([7,QY+3.3,zl],[-3.6,QY+4.2,-60.])
    # tavolini della locanda e della bottega
    for x,z,c in((-23.2,-56.0,'#d8503a'),(-20.2,-55.2,'#2f8fa0'),(-17.0,-56.0,'#e9b43a'),(-14.2,-55.0,'#d8503a'),(-10.4,-56.2,None),(-6.4,-56.0,None)):tavolo(x,z,vz(6.28),QY,c)
    # bar: tavoli sotto gli ombrelloni di foglie, sul tavolato
    for x,z in((64.2,-51.9),(67.6,-50.6),(71.2,-51.8),(74.6,-50.4)):ombrellone_p(x,z,QY,1.45,2.45);tavolo(x+.0,z,vz(6.28),QY,None)
    lucine([63,QY+3.25,zl],[69.,QY+2.9,-53.0],.35,12,.3);lucine([69,QY+2.9,-53.0],[77.4,QY+3.2,-49.],.45,14,.3);tubo([[77.4,QY,-49.],[77.4,QY+3.3,-49.]],.05,'assi',BIANCO*.9,6)
    # panchine, vasi, cartelli
    for x in(-42.5,-28.,-1.8,10.8,28.2,41.8):panca(x,-50.4 if x not in(-1.8,10.8) else -58.4,0. if x not in(-1.8,10.8) else (.25 if x<0 else -.25))
    for x,z in((-3.,-63.4),(12.,-63.4),(-2.2,-69.),(11.2,-69.),(-13.,-58.2),(32.6,-59.4),(41.,-58.)):
        with fr(x,QY,z):tubo([[0,0,0],[0,.10,0],[0,.5,0],[0,.78,0],[0,.80,0],[0,.72,0]],[.26,.30,.44,.50,.42,.38],'intonaco2',col(pick(['#c9683f','#3f8f9a','#d98a4a'])),12);disco([0,.72,0],.42,'terra',col('#4a3626'),10)
        PIANTE.append([x,QY+.66,z,rnd(1.35,1.0),pick(['oleandro','buganvillea','cespo'])])
    for x,z in((-30.4,-49.6),(14.2,-49.3),(54.6,-49.4)):
        rod([x,QY,z],[x,QY+2.3,z],.05,'assi',BIANCO*.9,6);[(box([x+s*.42,QY+yy,z],[.84,.20,.04],'tavole',col(c)),) for s,yy,c in((1,2.1,'#3f8f9a'),(-1,1.86,'#e9b43a'),(1,1.62,'#d8603a'))]
    with fr(-1.2,QY,-49.):[rod([s*.62,0,0],[s*.62,2.25,0],.05,'assi',col('#8d6d45'),6) for s in(-1,1)];cartello('orari',[-.58,.95,.06],[1.16,0,0],[0,1.14,0],dop=True);cartello('moli',[-.6,2.12,.06],[1.2,0,0],[0,.30,0],dop=True)
    for (x,z,ry),(p,q) in zip(((-46.0,-58.6,.0),(33.2,-57.6,.0)),(('aragosta','festa'),('regata','barriera'))):
        with fr(x,QY,z,ry=ry):[rod([s*.95,0,0],[s*.95,2.2,0],.05,'assi',col('#8d6d45'),6) for s in(-1,1)];box([0,1.4,-.03],[1.95,1.36,.05],'tavole',col('#a98a5e'));cartello(p,[-.90,.78,.02],[.86,0,0],[0,1.22,0]);cartello(q,[.04,.78,.02],[.86,0,0],[0,1.22,0]);box([0,2.18,0],[2.2,.05,.34],'lamiera',col('#b23a28'))
    # reti, nasse, cassette, cime, ancore
    for x,z,c,w in((-57.5,-50.7,'#1f8f8a',2.0),(-46.5,-50.9,'#c9a24a',1.7),(17.2,-50.6,'#2f7a63',1.8),(46.,-50.8,'#1f8f8a',1.9)):mucchio(x,z,c,w,.85,1.2,vz(3))
    for x,z,r in((-54.,-50.4,.2),(51.6,-50.2,1.2)):pila_nasse(x,z,r)
    for x,z,n,r in((-49.6,-50.9,4,.2),(-48.9,-51.3,3,.5),(-39.5,-50.2,4,1.),(24.6,-50.0,3,.1),(43.6,-50.5,4,.8)):pila(x,z,n,r)
    for x,z in((-60.,-48.4),(-33.,-48.3),(2.,-48.3),(30.,-48.4),(57.,-48.4)):cima(x,z)
    ancora(-44.6,-53.8,.7,1.05);ancora(20.2,-55.4,-.6,.95);t=np.linspace(0,1,50);catena(np.stack([20.8+1.2*np.cos(t*11)*(1-.62*t),QY+.05+.18*t,-56.2+.7*np.sin(t*11)*(1-.62*t)],1),.15,.02)
    for a,b,c_,r,q in((-65.,0,-50.4,.24,'#e2553a'),(-64.5,0,-50.2,.26,'#f2c230'),(-64.75,0,-49.8,.22,'#f6efdc'),(-64.7,.36,-50.1,.22,'#1f8fa3')):gavitello([a,QY+r*.96+b,c_],r,q)
    carretto(-.2,-53.2,.35,(0,3));carretto(29.4,-53.4,-.3,(2,1));V['lavoro'].append(['banco',*r2([-.6,QY,-54.6]),.35]);V['lavoro'].append(['cliente',*r2([.7,QY,-51.6]),3.4]);V['lavoro'].append(['banco',*r2([29.8,QY,-54.8]),-.3]);V['lavoro'].append(['cliente',*r2([28.8,QY,-51.8]),2.9])
    for x,z,t_,r in((-41.6,-52.6,'wooden_crate_01',.4),(-41.,-52.,'wooden_crate_02',1.3),(26.6,-51.6,'wooden_crate_02',.6),(16.4,-55.2,'wooden_crate_01',.1),(-52.,-49.6,'wooden_crate_01',.9)):ogg(t_,[x,QY,z],ry=r,s=1.15,come='cassa1' if t_.endswith('1') else 'cassa2',c=G*1.5)
    for x,z in((-47.4,-49.6),(18.6,-53.6),(19.4,-53.9),(60.4,-49.8)):ogg('barile',[x-1.48,QY,z+1.56])
    for x,z in((-29.3,-52.),(22.4,-52.6),(23.,-52.2),(22.7,-51.8)):sacco(x,z,QY)
    ogg('hand_truck',[21.,QY,-52.6],ry=2.2,come='carrello',c=G*1.6);bici(-26.2,-57.6,1.45,'#2f8fa0',True,.12);bici(40.2,-56.,.2,'#d8503a',False,.10);motorino(34.4,-56.2,-.5,'#5fb7a8',.0) if 'motorino' in globals() else None
    for x in(-54.,-14.,14.,49.):rod([x,QY,-48.4],[x,QY+1.75,-48.4],.05,'assi',BIANCO*.95,7);box([x,QY+1.35,-48.36],[.95,1.05,.05],'doghe',col('#2f8fa0'));ogg('lifebuoy',[x,QY+1.38,-48.27],s=.95,come='salvagente',c=G*1.25)
    for x,z in((-37.8,-56.6),(39.,-59.4)):ogg('metal_trash_can',[x,QY,z],s=1.,come='bidone',sel=[0])
    # gru di legno da banchina
    x,z=58.4,-49.6;l=col('#8d7350');tubo([[x,QY,z],[x,QY+5.2,z]],[.19,.15],'assi',l,8);J=[x+1.4,QY+6.6,z+4.6];rod([x,QY+1.2,z],J,.12,'assi',l,7);rod([x,QY+5.1,z],J,.022,'assi',CORDA,4);rod(J,[J[0],J[1]-3.6,J[2]],.018,'assi',CORDA,4);sfera([J[0],J[1]-3.7,J[2]],.13,'ruggine',col('#3a4144'),7,5);[rod([x+a,QY,z+b],[x,QY+2.6,z],.08,'assi',l,6) for a,b in((-1.1,-.8),(1.1,-.8))]
    # reti ad asciugare e panni
    rete_stesa(-57.6,-56.4,-50.6,-55.8,'#c9a24a',2.2) if 0 else None
    for x0,x1,y,z in((-52.4,-48.6,4.4,-72.),(35.,39.,6.4,-71.6),(48.,52.,4.2,-72.4)):panni(x0,x1,y,z)
    # galline: davanti alla bottega, in piazza, nella cala
    for x,z in((-4.4,-57.8),(-3.6,-57.),(-5.2,-56.8),(12.2,-61.),(13.,-61.8),(-30.4,-57.9)):gallina(x,z,rnd(6.28),QY,becca=rnd()<.6)
    for i in range(9):x,z=rnd(-86.5,-99),rnd(-60,-76);libero_(x,z,-1.2) and gallina(x,z,rnd(6.28),becca=rnd()<.6)
    # la strada dietro: panni tesi, botti, banani in vaso, galline
    for x0,x1,y,z in((-46.5,-41.8,4.2,-75.4),(26.,30.5,4.2,-76.),(-66.,-61.5,4.,-76.),(54.,58.5,4.3,-75.8)):panni(x0,x1,y,z);[tubo([[q,1.4,z],[q,y+.1,z]],[.06,.05],'assi',col('#8d7b60'),6) for q in(x0,x1)]
    for x,z in((-31.2,-71.9),(-6.4,-71.8),(39.4,-71.8),(50.4,-71.6)):ogg('barile',[x-1.48,1.62,z+1.56])
    for i in range(9):x,z=rnd(62,-62),rnd(-72.4,-75.6);libero_(x,z,-1.) and gallina(x,z,rnd(6.28),1.64,becca=rnd()<.6)
    dondolo(-21.8,-59.7,.3,QY+.09);dondolo(-16.6,-59.7,-.3,QY+.09);dondolo(48.3,-59.6,.2,QY+.09)
    for x,z,ry in((-52.7,-62.2,0),):pass
    V['lavoro'].append(['dipinge',-66.6,QY,-54.2,3.3]);V['lavoro'].append(['aggiusta',-52.9,QY,-51.6,0.2]);V['lavoro'].append(['pesa',-34.4,QY,-49.4,3.2])
    V['sedili'].append([-58.6,QY,-51.9,.6,.36,'rete']);V['sedili'].append([44.4,QY,-51.6,-.4,.36,'rete']);[tubo([[x,QY,z],[x,QY+.34,z]],[.20,.22],'tavole',col('#a98a5e'),8,cap=True) for x,z in((-58.6,-51.9),(44.4,-51.6))]
    # barca in secca davanti alla rimessa, sulla sua invasatura
    with fr(-71.6,QY,-54.6,ry=1.45):barca('gozzo',3,(0,.62,0),0.);[box([0,.2,q],[1.6,.42,.18],'assi',col('#7a6a50')) for q in(-1.4,1.4)]
    for i,(c1,c2) in enumerate((('#f6efdc','#e2553a'),('#f2c230','#1f8fa3'),('#7fd0c0','#f6efdc'),('#e2553a','#f2c230'))):tavola_surf([61.4+i*.62,QY,-58.6],.0,.0,-.16,c1,c2,2.0+.12*(i%3))
    rod([60.9,QY+1.3,-58.95],[64.,QY+1.3,-58.95],.04,'assi',col('#8d6d45'),5);[rod([a,QY,-58.95],[a,QY+1.32,-58.95],.04,'assi',col('#8d6d45'),5) for a in(60.95,63.95)]
def spiaggia():
    co=lambda x,d:float(coast(x))-d
    # file di ombrelloni e lettini
    k=0
    for x in np.arange(90.,240.,8.2):
        for d in(9.5,16.5):
            X=x+rnd(1.2,-1.2)+(4 if d>12 else 0);Z=co(X,d+rnd(.8,-.8))
            if not libero_(X,Z,1.6) or 121<X<130 or rnd()<.16:continue
            y=hh(X,Z);ombrellone_p(X,Z,y);n=2 if rnd()<.7 else 1;c=pick(['#f3eee0','#d8503a','#2f8fa0','#e9b43a'])
            for s in(-1,1)[:n]:
                lettino(X+s*.95,Z+.35,rnd(.12,-.12),c=c)
                if rnd()<.42 and k<16:gente(pick(['estate','abito','donna','estate','bimba']),pick(['siede','siedep','legge','beve']) if s>0 else pick(['siede','siedep']),X+s*.95,Z+.15,rnd(.2,-.2),.36);k+=1
    for x,d,c1,c2 in((96,6.5,'#e2553a','#f6efdc'),(109,5.6,'#1f8fa3','#f2c230'),(148,6.4,'#f6efdc','#1f8fa3'),(171,5.8,'#e2553a','#f2c230'),(190,6.6,'#d94f8a','#f6efdc')):telo(x,co(x,d),rnd(.6,-.6),c1,c2)
    # canoe tirate in secca, chiosco del noleggio, pinne
    for i,c in enumerate(('#e2553a','#f2c230','#1f8fa3','#3f9a5a','#f07a3c','#7a5fc0')):
        x=89.6+i*1.15;z=co(x,5.6);canoa(x,hh(x,z)+.02,z,.12+rnd(.05,-.05),c)
    x,z=100.5,co(100.5,15.);y=hh(x,z)
    with fr(x,y,z,ry=-.1):
        w,d,h=3.6,2.6,2.3;c=col('#2fa9a3');parete(w,h,[(-1.35,1.35,.95,1.95)],c);spalle(-1.35,1.35,.95,1.95,.12,'intonaco',BIANCO);pian([-1.35,.95,-1.6],[2.7,0,0],[0,1.,0],'tavole',col('#8d6d45'),sub=9);box([0,.92,.16],[3.0,.07,.5],'tavole',col('#c9a062'))
        for s in(-1,1):
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):parete(d,h,[],c)
        with fr(0,0,-d,ry=math.pi):parete(w,h,[],c)
        tetto_a([(-w/2-.55,w/2+.55,-d-.5,.95,h-.02),(-.5,.5,-d/2,-d/2,h+1.35)],PAGLIA,sotto=(-w/2,w/2,-d,0));insegna(0,h-.10,3.0,8,z=.98,h=.36);cartello('pinne',[-1.35,.25,.03],[2.1,0,0],[0,.52,0]);lampada([0,2.,1.2],.8);lume_(1.5,1.95,.55,.4)
        [remo([w/2+.12,0,.1-i*.22],.06) for i in range(4)]
    CASE.append((x,z-1,3.4));gente('estate','fermo',x+.2,z-.75,-.1,y=y)
    # rete da pallavolo e chi gioca
    x,z=156.,co(156.,15.);[tubo([[x+s*4.2,hh(x,z)-.3,z],[x+s*4.2,hh(x,z)+2.45,z]],.055,'assi',col('#e9e2cf'),6) for s in(-1,1)];V['tele'].append(['r',*r2([x,hh(x,z)+2.45,z]),0.,8.2,.9,0,'#f6efdc','#f6efdc',9]);[gente(t,c,x+a,z+b,h) for t,c,a,b,h in(('estate','cenno',-2.,2.6,3.1),('estate','saluta',1.8,2.9,3.3),('donna','cenno',-1.4,-2.4,.1),('estate','fermo',2.2,-2.8,-.2))]
    # amache fra le palme, tronchi portati dal mare, catamarano
    for x,d in((93.,22.),(142.,20.),(176.,21.),(201.,19.)):
        z=co(x,d);y=hh(x,z);[pianta('cocco1' if s<0 else 'cocco0',x+s*2.1,z+.2*s,rnd(.95,.85),rnd(6.28),y-.1) for s in(-1,1)];amaca((x-2.0,z-.2),(x+2.0,z+.2),y+1.45);CASE.append((x,z,2.6))
    for x,d,ry in((118.,3.2,.5),(150.,2.8,-.3),(218.,3.4,.2),(240.,3.,-.6)):z=co(x,d);ogt('tronco',[x,hh(x,z)-.05,z],ry=ry,s=1.5,c=G*2.1)
    x=183.;z=co(x,4.6);y=hh(x,z)
    with fr(x,y+.05,z,ry=.35):
        for s in(-1,1):tubo([[s*1.1,.45,-2.4],[s*1.1,.22,-1.6],[s*1.1,.18,0],[s*1.1,.24,1.7],[s*1.1,.55,2.7]],[.12,.22,.24,.20,.04],VERN,BIANCO,8)
        [rod([-1.1,.42,q],[1.1,.42,q],.05,VERN,col('#aab0b0'),6) for q in(-1.1,.9)];pian([-1.05,.45,.9],[2.1,0,0],[0,0,-2.],'tessuto',col('#1f3a5c'),nu=1,nv=1);rod([0,.42,.9],[0,7.6,.7],.05,VERN,col('#c9cdce'),6)
        n=8
        for s in(1,-1):
            for i in range(n):
                a,b=i/n,(i+1)/n;w=lambda t:2.35*(1-t**1.7)+.12;z0=.62;P=[[.04*s,1.+6.4*a,z0-.1*a],[.04*s+.10,1.+6.4*a,z0-w(a)],[.04*s+.10,1.+6.4*b,z0-w(b)],[.04*s,1.+6.4*b,z0-.1*b]];add(P,[s,0,0],[[0,0],[1,0],[1,1],[0,1]],[[0,1,2],[0,2,3]] if s<0 else [[0,2,1],[0,3,2]],col(['#e2553a','#f2c230','#f6efdc','#1f8fa3','#f6efdc','#e2553a','#f2c230','#f6efdc'][i]),'tessuto')
    # chi passeggia a riva, bambini col secchiello, venditore di cocco
    for t,c,x,d,h in (('abito','fermo',98.,2.6,.1),('estate','dietro',99.,2.4,-.1),('bimbo','raccogli',114.,3.8,2.),('bimba','fermo',115.1,3.5,-1.8),('bimbo','saluta',116.2,4.6,.4),('donna','telefono',128.,12.,.2),('estate','conserte',166.,5.2,.2),('abito','parla',167.1,5.,-1.4),('estate','ascolta',195.,3.4,.3),('donna','cenno',196.,3.6,-1.2)):gente(t,c,x,co(x,d),h)
    # cala di ponente: reti stese, barche in secca, nasse
    x,z=-94.,-50.
    for xa,za,xb,zb,c in((-101.5,-60.5,-93.5,-58.,'#1f8f8a'),(-90.5,-57.4,-84.,-56.6,'#c9a24a')):
        L=math.hypot(xb-xa,zb-za);ry=math.atan2(-(zb-za),xb-xa);n=3
        for i in range(n+1):X,Z=lerp(xa,xb,i/n),lerp(za,zb,i/n);tubo([[X,hh(X,Z)-.4,Z],[X,hh(X,Z)+2.3,Z]],.055,'palma',col('#9a8260'),6)
        for i in range(n):X,Z=lerp(xa,xb,(i+.5)/n),lerp(za,zb,(i+.5)/n);V['tele'].append(['r',*r2([X,hh(X,Z)+2.25,Z]),round(ry,3),round(L/n,2),1.7,0,c,c,17*i]);filo([lerp(xa,xb,i/n),hh(X,Z)+2.25,lerp(za,zb,i/n)],[lerp(xa,xb,(i+1)/n),hh(X,Z)+2.25,lerp(za,zb,(i+1)/n)],.12,5,.014,CORDA)
    for i,(x,ry,v) in enumerate(((-92.5,.25,4),(-96.8,.15,1),(-101.2,-.1,2))):z=float(coast(x))-5.2;barca('gozzo',v,(x,hh(x,z)+.22,z),ry,.10 if i%2 else -.08)
    for x,d in((-89.,9.),(-99.,10.),(-104.,12.)):
        z=co(x,d);y=hh(x,z)
        for a,b,q in((-.34,0,0),(.34,0,.0),(0,.44,0)):
            with fr(x,y,z,ry=rnd(3)):nassa(a,b,q,0)
    gente('estate','rete',-95.6,-56.2,.4,.36);tubo([[-95.6,hh(-95.6,-56.2),-56.2],[-95.6,hh(-95.6,-56.2)+.34,-56.2]],[.2,.22],'tavole',col('#a98a5e'),8,cap=True);gente('estate','aggiusta',-93.4,float(coast(-93.4))-7.6,.2);gente('bimbo','fermo',-90.,-62.4,1.);gente('donna','conserte',-88.6,-63.2,.4)
def muletto():  # qui la merce gira su un carrettino a motore col tettuccio a righe: stesso posto di guida del muletto ligure
    C=col('#1f9aa0');N=NERO_
    box([0,.42,.05],[1.10,.14,2.7],VERN,C*.8,sub=9);box([0,.72,.95],[1.08,.52,.16],VERN,C,sub=9);box([0,.62,.55],[1.0,.06,.75],VERN,N*1.6,sub=9);sfera([-.36,.78,1.05],.085,VERN,col('#f3eed8'),8,6);sfera([.36,.78,1.05],.085,VERN,col('#f3eed8'),8,6);box([0,.52,1.10],[1.1,.10,.10],VERN,BIANCO*.9,sub=9)
    box([0,.94,-.40],[.98,.12,.46],VERN,col('#e2553a'),sub=9);box([0,.70,-.40],[.92,.38,.42],VERN,C*.9,sub=9);box([0,1.14,-.63],[.96,.28,.08],VERN,col('#e2553a'),rx=-.12,sub=9);rod([0,.70,.86],[0,1.02,.12],.02,VERN,N,5);anellone([0,1.03,.11],.17,.014,'y',10,VERN,N,4)
    box([0,.62,-1.15],[1.14,.06,.92],'assi',col('#c9a062'),sub=9);[box([s*.56,.76,-1.15],[.04,.24,.92],'doghe',col('#e9b43a'),sub=9) for s in(-1,1)];box([0,.76,-1.60],[1.14,.24,.04],'doghe',col('#e9b43a'),sub=9)
    for s in(-1,1):
        ruota(s*.50,.25,.80,.25,.14,BIANCO);ruota(s*.50,.25,-1.0,.25,.14,BIANCO);rod([s*.50,.95,.95],[s*.50,2.02,.62],.022,VERN,BIANCO,5);rod([s*.50,.95,-.66],[s*.50,2.02,-.66],.022,VERN,BIANCO,5)
    for i in range(6):pian([-.62+i*1.24/6,2.03,.74],[1.24/6,0,0],[0,.10,-1.52],'tessuto',BIANCO if i%2 else col('#e2553a'),nu=1,nv=1);pian([-.62+(i+1)*1.24/6,2.02,.74],[-1.24/6,0,0],[0,.10,-1.52],'tessuto',(BIANCO if i%2 else col('#e2553a'))*.6,nu=1,nv=1);pian([-.62+i*1.24/6,1.89,.745],[1.24/6,0,0],[0,.14,0],'tessuto',BIANCO if i%2 else col('#e2553a'),nu=1,nv=1)
    for i,(a,b) in enumerate(((-.28,-.94),(.28,-.94),(-.28,-1.36),(.28,-1.36))):
        with fr(a,.66,b):box([0,.13,0],[.50,.26,.38],'assi',col('#c9a062'),f='xXzZ',sub=9);frutti(i,[-.23,.25,.17],[.46,0,0],[0,0,-.34])
    sfera([.38,2.13,-.55],.05,LAMPA,col('#ff8a1c'),6,4)
