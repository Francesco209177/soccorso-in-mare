"""Gli edifici di Skarvoy, uno per uno. In ogni funzione il fronte guarda +z (il mare); y = quota del pavimento."""
import contextlib
def T_():return fr(0,0,0,ry=-math.pi/2)  # gira il corpo: il timpano r va sul fronte
def ingombro(x,z,r):CASE.append((x,z,r))
def rorbu(x,z,y,ry=0,tin=None,w=6.2,p=8.4,h=2.75,g=2.75,m='doghe',tg='ardesia',tim=True,palco=2.4,stilt=True,v=0,det=2,cor=BIA,T=.2,buchi=0.,lum=True,reg=True,zolle=False,dx=1,cum=True,ct=None):
    """casetta dei pescatori: w fronte, p profondita'; tim timpano verso il mare; palco = pontile davanti; v variante di porte e finestre"""
    tin=tin or sc(ROSSI);ingombro(x,z,max(w,p)*.62)
    with fr(x,y,z,ry=ry):
        zf_=p/2
        if tim:
            with T_():c=corpo(p,w,h,g,tin,m,cor,tg=tg,T=T,det=det,buchi=buchi,zolle=zolle,ct=ct)
        else:c=corpo(w,p,h,g,tin,m,cor,tg=tg,T=T,det=det,buchi=buchi,zolle=zolle,ct=ct)
        pc=sc(['#d8d4c6','#2f4a3c','#26415a','#7a1f16','#3a2c22']) if m!='assi' else '#7a1f16'
        with fr(0,0,zf_):
            if v==0:portaN(-w*.22*dx,.02,pc,det=det,lum=lum,reg=reg);fin(w*.20*dx,.95,1.15,1.15,cor,det)
            elif v==1:portaN(0,.02,pc,det=det,lum=lum,reg=reg,vet=True);[fin(s*w*.31,.95,.85,1.15,cor,det) for s in(-1,1)]
            elif v==2:portaN(w*.30*dx,.02,pc,det=det,lum=lum,reg=reg);[fin(q*dx,.95,.80,1.1,cor,det) for q in(-w*.32,-w*.05)]
            else:portoneC(-w*.18*dx,.02,2.1,2.15,pc,cor,det);fin(w*.31*dx,1.0,.8,1.0,cor,det)
            if tim:
                if v%2:fin(0,h+.35,.82,1.05,cor,det)
                else:[fin(s*.55,h+.30,.68,.95,cor,det) for s in(-1,1)]
        for q in'rl' if tim or True else'fb':
            X,Z,r=lato('r' if q=='r' else 'l',w,p)
            with fr(X,0,Z,ry=r):n=2 if p<8 else 3;fila(p,n,.95,.85,1.1,sk=(1,) if nz()<.25 else (),m=1.4,c=cor,det=det if det<2 else 1.5)
        cz=nz(-.6,-p*.28);cam(nz(.35,-.35) if tim else nz(w*.25,-w*.25),cz if tim else 0.,h+g-.15,nz(1.15,.85),.55)
        if palco:
            L_=palco;tavolato(-w/2-.35,w/2+.35,zf_-.05,zf_+L_,0,neve=.62);ringN([[-w/2-.3,0,zf_+.4],[-w/2-.3,0,zf_+L_-.06],[-w*.12 if dx>0 else -w/2-.3,0,zf_+L_-.06]],.95,cor if nz()<.7 else BIAS,1.6);ringN([[w/2+.3,0,zf_+.4],[w/2+.3,0,zf_+L_-.06],[w*.28,0,zf_+L_-.06]],.95,cor,1.6)
            if stilt:palafitta(-w/2-.2,w/2+.2,-p/2+.4,zf_+L_-.2,-.08,2.5)
        elif cum:piede(w,p,salta='f' if nz()<.5 else '')
        if stilt and not palco:palafitta(-w/2+.15,w/2-.15,-p/2+.3,zf_-.2,-.02,2.4)
    return c
def magazzino(x,z,y=QY,w=12.6,p=17.,ry=0):  # il magazzino del pesce: tre piani di porte di carico sotto l'argano
    h,g=9.2,5.9;ingombro(x,z,11)
    with fr(x,y,z,ry=ry):
        with T_():c=corpo(p,w,h,g,'#b7802c','listelli',BIA,tg='ardesia',T=.24,passo=1.8)
        with fr(0,0,p/2):
            for i,yy_ in enumerate((3.35,6.15,h+.55)):portoneC(0,yy_,1.9 if i<2 else 1.5,2.05 if i<2 else 1.9,'#7a1f16',BIA,2,1 if i==1 else 0)
            portoneC(-3.35,.02,2.9,2.75,'#7a1f16',BIA,2,1);portoneC(3.35,.02,2.9,2.75,'#7a1f16',BIA,2,0);portaN(0,.02,'#2f4a3c',1.0,2.1,det=2)
            for yy_ in(4.0,6.75):[fin(s*4.1,yy_,.95,1.35) for s in(-1,1)]
            [fin(s*2.35,h+.7,.8,1.15) for s in(-1,1)];tv(-w/2,w/2,2.98,3.18,0,.06,BIA,sn=.9);insegnaN(0,9.02,6.6,1,.08);argano(h+g-1.5,1.9);box([0,6.05,.45],[2.3,.10,.9],'assi',LEG,f='xXyYZ',sub=3,x=.7);[rod([s*1.05,6.0,.85],[s*1.05,5.2,.05],.05,'assi',LEGS,4) for s in(-1,1)]
            luceM(-1.75,2.35,0,.7);luceM(5.2,2.6,0,.6);lampada([0,h+1.6,1.6],.4)
            tavolato(-w/2-.4,w/2+.4,0.0,3.4,.22,neve=.50);[box([q,.11,1.7],[.16,.22,3.3],'assi',LEGS,f='xXzZ',sub=9) for q in np.linspace(-w/2,w/2,6)]
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):[fila(p,5,yy_,.8,1.15,sk=(0,) if yy_<2 else (),m=1.8,det=1.5) for yy_ in(1.1,4.0,6.7)];tv(-p/2,p/2,2.98,3.18,0,.05,BIA,lati=False)
        cam(1.6,-3.5,h+g-.9,1.6,.7,col('#8c5644'));piede(w,p,salta='f',hc=.6)
def bottega(x,z,y=QY,w=10.4,p=9.,ry=0):
    h,g=5.3,3.3;ingombro(x,z,7)
    with fr(x,y,z,ry=ry):
        corpo(w,p,h,g,'#d3cdb9','listelli',col('#35564a'),tg='ardesia',buchi=.40);V2=col('#35564a')
        with fr(0,0,p/2):
            for s in(-1,1):a,b=sorted((s*1.0,s*4.6));vetro(a,b,.75,2.55,.03,1,'#27443a');[tv(q-.06,q+.06,.7,2.6,0,.07,V2) for q in(a,(a+b)/2,b)];tv(a-.1,b+.1,2.55,2.75,0,.09,V2,sn=.9);tv(a-.1,b+.1,.60,.75,0,.12,V2,sn=.9);tv(a,b,.18,.6,0,.03,V2*.8)
            portaN(0,.12,'#7a1f16',1.05,2.15,V2,vet=True);insegnaN(0,3.02,6.,3,.08)
            veranda(-4.9,4.9,.10,2.95,1.5,V2,5,'lamiera',ring=False);[fin(q,3.62,.9,1.35,BIA) for q in(-3.8,-1.3,1.3,3.8)]
            [lampada([q,2.5,1.2],.5) for q in(-2.6,2.6)];[luceM(q,2.55,.02,.3) for q in(-4.85,)]
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,2,1.0,.9,1.2,m=2.);fila(p,2,3.6,.9,1.3,m=2.);fin(0,h+.7,.8,1.1)
        cam(2.4,-.6,h+g-.3,1.2);cam(-3.,.4,h+g-.4,1.1);piede(w,p,salta='f')
def locanda(x,z,y=QY,w=14.5,p=10.,ry=0):  # locanda del merluzzo: rosso scuro, balcone, tre abbaini, filo di lanterne
    h,g=5.6,4.1;ingombro(x,z,9)
    with fr(x,y,z,ry=ry):
        c=corpo(w,p,h,g,'#6f1d15','doghe',BIA,tg='ardesia',T=.22)
        with fr(0,0,p/2):
            veranda(-w/2+.3,w/2-.3,.35,2.75,2.3,BIA,7,'lamiera');portaN(0,.35,'#2f4a3c',1.25,2.2,vet=True);[fin(s*q,1.15,1.35,1.45) for s in(-1,1) for q in(2.2,4.1,6.0)]
            for i in range(6):fin((i-2.5)*2.35,4.05,.95,1.25)
            insegnaN(0,3.92,0.01,2,.05) if False else None
            for q in np.linspace(-w/2+1.0,w/2-1.0,6):  # lanterne sotto il portico
                with fr(q,2.62,1.6):rod([0,.42,0],[0,.26,0],.008,c=NERON,n=3);box([0,.10,0],[.17,.26,.17],LAMPA,col([1.,.66,.32]),f='xXzZ');box([0,.245,0],[.22,.04,.22],'ruggine',NERON);box([0,-.05,0],[.22,.04,.22],'ruggine',NERON);lampada([0,-.05,.15],.42)
        for s in(-4.6,0,4.6):abbN(s,h+.35,p/2-.62,1.9,1.45,.85,2.9,col('#6f1d15'),det=2)
        with fr(0,0,p/2):
            box([0,6.0,1.05],[.10,.10,1.5],'ruggine',NERON);  # insegna a bandiera sul portico
        with fr(w/2-1.1,3.55,p/2+2.45):insegnaN(-w/2+1.1,.05,5.2,2,.05)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,3,1.15,.95,1.3,m=1.8);fila(p,3,4.0,.95,1.25,m=1.8);[fin(s*.8,h+.9,.8,1.2) for s in(-1,1)]
        cam(-3.4,-.8,h+g-.4,1.4,.66,col('#8c5644'));cam(3.6,-1.1,h+g-.5,1.3,.6,col('#8c5644'));piede(w,p,.35,salta='f',hc=.55);scalaN(-1.1,1.1,0,.35,p/2+2.3+.54,.27,LEG,False)
def falegnameria(x,z,y=QY,w=9.6,p=12.,ry=0):  # catramata, col portone aperto, i tronchi e le tavole fuori
    h,g=4.2,3.5;ingombro(x,z,8);nero='#33291f'
    with fr(x,y,z,ry=ry):
        with T_():corpo(p,w,h,g,'#3b2f24','doghe_v',col('#5a4a38'),tg='lamiera_r',T=.19,buchi=.47,ct=col('#6a4438'))
        with fr(0,0,p/2):portoneC(-1.6,.02,3.6,3.1,'#4a3826',col('#5a4a38'),2,1);portaN(2.6,.02,'#7a1f16',1.,2.05,col('#8a7a62'));insegnaN(0,3.78,5.2,6);[fin(s*1.3,h+.6,.9,1.1,col('#8a7a62')) for s in(-1,1)];luceM(-3.75,2.9,0,.7);lampada([-1.6,2.2,-1.5],.8)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,4,1.1,1.0,1.1,m=1.8,c=col('#8a7a62'),det=1.5)
        cam(1.8,-2.5,h+g-1.4,2.2,.5,col('#8c5644'));piede(w,p,salta='f')
def guardacoste(x,z,y=QY,w=11.5,p=9.5,ry=0):  # stazione della guardia costiera: bianca e blu, torretta vetrata, antenne
    BL=col('#1b3a63');ingombro(x,z,8);h=5.4
    with fr(x,y,z,ry=ry):
        corpo(w,p,h,2.3,'#dedcd2','listelli',BL,tg='lamiera',T=.18,ct=col('#31465c'),fas=BL)
        with fr(0,0,p/2):
            portaN(-1.2,.02,'#1b3a63',1.05,2.15,vet=True);insegnaN(1.6,3.02,6.2,0,.07);[fin(q,.95,1.2,1.3,BL) for q in(1.4,3.6)];fin(-3.9,.95,1.1,1.3,BL);[fin(q,3.65,1.0,1.25,BL) for q in(-4.1,-1.5,1.1,3.7)];[tv(-w/2,w/2,yy_,yy_+s,0,.02,col('#b3261d') if k else BL,lati=False) for k,(yy_,s) in enumerate(((3.36,.16),))]
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,2,1.,1.,1.25,m=2.,c=BL);fila(p,2,3.65,1.,1.25,m=2.,c=BL)
        # torretta
        with fr(3.4,h-.5,-.4):
            for q in'frbl':
                X,Z,r=lato(q,3.6,3.6)
                with fr(X,0,Z,ry=r):parete(3.6,0,3.4,0,'listelli',col('#dedcd2'),1.8,0);[vetro(a,a+1.0,3.55,4.75,.0,0,'#c9ccd0') for a in(-1.6,-.5,.6)];tv(-1.8,1.8,3.38,3.55,0,.05,BL,sn=.9);tv(-1.8,1.8,4.75,5.0,0,.05,BL);[tv(a-.06,a+.06,3.5,4.8,0,.04,BL) for a in(-1.72,-.55,.55,1.72)]
            box([0,5.05,0],[4.4,.16,4.4],'cemento',col('#31465c'),sub=3);nevefalda([-2.2,5.13,2.2],[4.4,0,0],[0,.02,-4.4],.2,6,6,3.,0.,.02);ringN([[-2.0,5.15,2.0],[2.0,5.15,2.0]],.8,BIAS,1.4)
            rod([-1.2,5.1,-1.],[-1.2,10.4,-1.],.05,'intonaco',BIAS,6);[rod([-1.2-a,yy_,-1],[-1.2+a,yy_,-1],.02,c=BIAS,n=4) for a,yy_ in((.7,8.6),(.5,9.4))];box([.9,5.75,0],[1.7,.16,.12],'intonaco',BIA);tubo([[.9,5.1,0],[.9,5.7,0]],.07,'intonaco',NERON*2,6);sfera([-1.2,10.45,-1],.09,LAMPA,col([1.3,.1,.05]),6,4)
            [disco([1.3,5.5,-1.3],.01,'intonaco')] if False else None
        parabola(-4.2,-1.5,h+1.2);piede(w,p,salta='f');rod([-6.9,-.02,4.],[-6.9,8.6,4.],.055,'intonaco',BIA,7);bandiera([-6.9,8.4,4.])
def bandiera(p,w=2.0,h=1.45,ry=0.):  # croce nordica: rosso, bianco, blu
    R_=col('#a5181f');B_=col('#14305e')
    with fr(*p,ry=ry+.6):
        for z,s in((.0,1),(-.004,-1)):
            def q(x0,x1,y0,y1,c,e):
                a,b=[x0*w,-h+y0*h,z+e*s],[(x1-x0)*w,0,0];pian(a if s>0 else [x1*w,-h+y0*h,z+e*s],b if s>0 else [-(x1-x0)*w,0,0],[0,(y1-y0)*h,0],'tessuto',c,nu=1,nv=1)
            q(0,1,0,1,R_,0);q(.27,.45,0,1,BIA,.003);q(0,1,.375,.625,BIA,.003);q(.315,.405,0,1,B_,.006);q(0,1,.44,.56,B_,.006)
def capitano(x,z,ry=0):  # la casa del capitano: villa bianca con veranda, torretta d'angolo e intagli
    y=max(hh(x+a,z+b) for a in(-5,0,5) for b in(-4,0,4))+.55;w,p,h,g=12.,8.4,5.9,3.7;ingombro(x,z,9)
    with fr(x,y,z,ry=ry):
        corpo(w,p,h,g,'#dcd9cd','listelli',col('#e8e6de'),tg='ardesia',T=.22);GR=col('#e8e6de')
        with fr(-1.8,0,p/2+.75):  # avancorpo a timpano
            with T_():corpo(1.6,4.4,h,2.9,'#dcd9cd','listelli',GR,tg='ardesia',T=.2)
            with fr(0,0,.8):portaN(0,.02,'#26415a',1.15,2.2,GR,vet=True);[fin(s*.95,3.6,.85,1.35,GR) for s in(-1,1)];fin(0,h+.5,.8,1.05,GR);[rod([s*.1,h+2.5,.42],[s*1.6,h+.35,.42],.05,'intonaco',GR,4) for s in(-1,1)]
        with fr(0,0,p/2):veranda(.6,w/2-.1,0,2.7,1.9,GR,4,scale=False);[fin(q,.85,.95,1.45,GR) for q in(1.7,3.3,4.9)];[fin(q,3.6,.95,1.35,GR) for q in(1.5,3.2,4.9,-5.)];fin(-5.,.85,.95,1.45,GR)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,2,.85,.95,1.45,m=2.);fila(p,2,3.6,.95,1.35,m=2.);fin(0,h+.7,.95,1.3)
        cam(2.8,0,h+g-.3,1.3,.62,col('#8c5644'));cam(-4.4,-.2,h+g-.3,1.2,.62,col('#8c5644'));piede(w,p,.0,hc=.6);scalaN(-2.7,-.9,min(-.3,suoloM([-1.8,0,p/2+3.2])),0,p/2+1.55+1.2,.3)
        rod([-8.2,suoloM([-8.2,0,5])-.2,5.],[-8.2,9.5,5.],.06,'intonaco',BIA,7);bandiera([-8.2,9.3,5.])
def scuola(x,z,ry=0):
    y=max(hh(x+a,z+b) for a in(-6,0,6) for b in(-3,0,3))+.5;w,p,h,g=14.5,7.6,3.9,3.4;ingombro(x,z,9);OC=col('#b98a34')
    with fr(x,y,z,ry=ry):
        corpo(w,p,h,g,'#c39a48','doghe',BIA,tg='ardesia',buchi=.36)
        with fr(0,0,p/2):[fin(q,.95,1.3,1.75) for q in(-6.,-4.,-2.,2.,4.,6.)];insegnaN(0,3.32,2.8,4)
        with fr(0,0,p/2+.8):
            with T_():corpo(1.7,2.6,2.7,1.2,'#c39a48','doghe',BIA,tg='ardesia',T=.17)
            with fr(0,0,.85):portaN(0,.02,'#2f4a3c',1.2,2.1)
        with fr(0,h+g-.2,0):  # campanella
            [box([a,.75,b],[.10,1.7,.10],'intonaco',BIA,f='xXzZ') for a in(-.5,.5) for b in(-.5,.5)];tubo([[0,1.15,0],[0,1.05,0],[0,.8,0],[0,.62,0]],[.08,.2,.26,.36],'ruggine',col('#8a7440'),10)
            for q in range(4):
                with fr(0,1.55,0,ry=q*math.pi/2):tri([-.8,0,.8],[.8,0,.8],[0,1.1,0],'neve',NEVE)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,2,1.,1.1,1.6,m=2.);fin(0,h+.6,.9,1.2)
        cam(-4.6,-.5,h+g-.3,1.2);piede(w,p);scalaN(-1.,1.,min(-.3,suoloM([0,0,p/2+2.8])),0,p/2+1.7+.9,.3)
def casaerba(x,z,ry=0,w=8.4,p=6.,det=2):  # casa di tronchi col tetto d'erba, la piu' vecchia
    y=max(hh(x+a,z+b) for a in(-3,3) for b in(-2.5,2.5))+.45;h,g=2.45,1.9;ingombro(x,z,6.5);c=col('#5b4a38')
    with fr(x,y,z,ry=ry):
        n=round(h/.26)
        for q in'frbl':
            X,Z,r=lato(q,w,p);L_=w if q in'fb' else p
            with fr(X,0,Z,ry=r):
                for i in range(n):yy_=.14+i*.262+(.13 if q in'rl' else 0);k=nz(1.12,.86);tubo([[-L_/2-.32,yy_,-.02],[0,yy_,nz(.02,-.02)],[L_/2+.32,yy_,-.02]],.142,'assi',c*k,7,cap=True)
                parete(L_,0,h+.1,g if q in'rl' else 0,'doghe_v',c*.75,2.5,0.) if q in'rl' else None
        with fr(0,0,p/2+.13):portaN(-1.1,.02,'#7a1f16',.95,1.9,col('#8a7a62'));fin(1.4,.85,1.0,1.0);fin(3.0,.85,.8,1.0);fin(-3.0,.85,.8,1.0)
        for q in'rl':
            X,Z,r=lato(q,w+.26,p+.26)
            with fr(X,0,Z,ry=r):fin(0,.9,.9,1.);fin(0,h+.35,.7,.7)
        tettoN(w,p,h,g,'zolle',None,.45,.40,.16,0.,2,col('#6d5d49'),zolle=True);cam(1.2,0,h+g-.2,1.1,.7,col('#8f9092'),'pietra');piede(w,p,hc=.6);catasta(-w/2-.8,-.3,suoloM([-w/2-.8,0,-.3]),2.6,1.2,.5,math.pi/2)
def rimessa(x,z,y=QY,w=8.6,p=12.5,ry=0):  # rimessa delle barche: due portoni ad arco basso, una barca dentro
    h,g=4.4,3.6;ingombro(x,z,8)
    with fr(x,y,z,ry=ry):
        with T_():corpo(p,w,h,g,'#7c2318','doghe_v',BIA,tg='lamiera',T=.2,buchi=.42,ct=col('#4d5a5e'))
        with fr(0,0,p/2):portoneC(0,.02,4.6,3.5,'#d0ccbe',BIA,2,1);insegnaN(0,4.1,4.8,5);fin(0,h+.9,1.0,1.2);[fin(s*3.45,1.2,.8,1.1) for s in(-1,1)];luceM(2.7,3.0,0,.7);lampada([0,2.4,-1.8],.9)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,4,1.2,.85,1.0,m=1.8,det=1.5)
        piede(w,p,salta='f')
def ghiacciaia(x,z,y=QY,w=9.5,p=10.,ry=0):  # fabbrica del ghiaccio in lamiera, con lo scivolo che porta il ghiaccio alle barche
    h=6.6;ingombro(x,z,7.5);c=col('#7e9096')
    with fr(x,y,z,ry=ry):
        corpo(w,p,h,1.5,'#7e9096','lamiera',col('#c9ccc8'),tg='lamiera',T=.2,ct=col('#6a7478'),neve=.9)
        with fr(0,0,p/2):portoneC(-2.3,.02,2.6,2.8,'#26415a',col('#c9ccc8'),2,0);portaN(1.2,.02,'#26415a');[fin(q,3.9,1.2,1.0) for q in(-3.,0.,3.)];luceM(-.5,3.0,0,.7)
        with fr(3.6,0,p/2):  # tramoggia e scivolo
            box([0,5.1,.7],[1.5,2.2,1.4],'lamiera',c*.9);tubo([[0,4.0,.8],[0,3.7,1.1],[-.2,3.1,3.2],[-.3,2.75,4.6]],.24,'intonaco',col('#d9a12a'),10);tubo([[-.3,2.75,4.6],[-.3,2.0,4.7]],.27,'tessuto',NERON*2,8);[rod([s*.6,0,2.4],[0,3.25,2.4],.06,'ruggine',col('#8a3a24'),5) for s in(-1,1)]
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):fila(p,3,3.9,1.,.9,m=2.,det=1.5)
        piede(w,p,salta='f')
def casaN(x,z,ry=0,tin=None,w=8.4,p=7.2,fl=2,m=None,det=1,tg=None,tim=None,stile=None,y=None,terra=True):  # casa qualunque del paese: volume, tetto, finestre, annessi scelti dal caso
    tin=tin or sc(ROSSI*2+OCRE*2+VARI+['#dcd9cd']*4);m=m or sc(['doghe','doghe','listelli']);tg=tg or sc(['ardesia','ardesia','ardesia','lamiera','lamiera_r']);tim=nz()<.45 if tim is None else tim;h=.25+2.65*fl-(1.0 if fl==2 and nz()<.5 else 0);g=(p if not tim else w)*nz(.52,.40);ingombro(x,z,max(w,p)*.64)
    if y is None:y=max(hh(x+a*w*.45,z+b*p*.45) for a in(-1,1) for b in(-1,1))+nz(.65,.35)
    cor=BIA if tin!='#dcd9cd' else sc([BIA,col('#35564a'),col('#26415a'),col('#5a2018')]);lu=1.9
    with fr(x,y,z,ry=ry):
        if tim:
            with T_():corpo(p,w,h,g,tin,m,cor,tg=tg,det=det,buchi=sc([0,0,.36,.42]))
        else:corpo(w,p,h,g,tin,m,cor,tg=tg,det=det,buchi=sc([0,0,.36,.42]))
        with fr(0,0,p/2):
            n=max(2,round(w/2.7));q0=int(RN.integers(n))
            for i in range(n):
                X=(i-(n-1)/2)*(w-2.2)/max(1,n-1)
                if i==q0:portaN(X,.02,sc(['#d8d4c6','#2f4a3c','#26415a','#7a1f16','#3a2c22']),det=det,lum=nz()<.7,reg=False)
                else:fin(X,.95,1.0,1.25,cor,det)
                if h>4.4:fin(X,3.55,.95,1.2,cor,det)
            if tim:[fin(s,h+.35,.8,1.05,cor,det) for s in((-.9,.9) if w>7.5 else (0,))]
        for q in'rlb' if det>1 else'rl':
            X,Z,r=lato(q,w,p);L_=w if q=='b' else p
            with fr(X,0,Z,ry=r):
                fila(L_,2,.95,.9,1.2,m=1.8,c=cor,det=det)
                if h>4.4:fila(L_,2,3.55,.9,1.2,m=1.8,c=cor,det=det)
                if not tim and q!='b':fin(0,h+.4,.8,1.0,cor,det)
        k=nz()
        if not tim and k<.55:abbN(nz(w*.2,-w*.2),h+.25,p/2-.55,1.8,1.4,.8,2.4,col(tin),m if m!='listelli' else 'doghe',cor,tg if tg!='lamiera_r' else 'ardesia',det=1)
        if .45<k<.8 and w>7:  # aggiunta bassa di lato
            s=sc((-1,1));ww=nz(4.2,3.);pp=p*nz(.8,.6)
            with fr(s*(w/2+ww/2-.05),0,-nz(.6,-.4)):corpo(ww,pp,2.5,pp*.42,sc([tin,tin,'#7c2318','#dcd9cd']),m,cor,tg=tg,T=.17,det=1);box([0,-1.2,0],[ww,2.4,pp],'blocchi',GRA,f='xXzZ',sub=3);[fin(0,.95,.9,1.1,cor,1) for _ in(0,) if not MX.append(MX[-1]@np.array([[1,0,0,0],[0,1,0,0],[0,0,1,pp/2],[0,0,0,1.]])) and True];MX.pop()
        cam(nz(w*.25,-w*.25) if not tim else 0.,0. if not tim else nz(1,-1.5),h+g-.25,nz(1.3,1.),.58);piede(w,p,hc=.55)
        s0=min(-.2,suoloM([0,0,p/2+1.6]));q0x=(q0-(n-1)/2)*(w-2.2)/max(1,n-1)
        if s0<-.25:tavolato(q0x-1.1,q0x+1.1,p/2,p/2+1.3,0.,neve=.6);scalaN(q0x-.6,q0x+.6,max(s0,-2.6),0.,p/2+1.3+.27*round(-max(s0,-2.6)/.18),.27,LEG,True);[palo(q0x+a,p/2+1.2,-.1,s0-.6,.07) for a in(-1,1)]
def chiesaN(x,z,ry=0):  # chiesa di legno bianca sul poggio: navata, campanile col tetto a guglia, sagrestia, cimitero nella neve
    y=max(hh(x+a,z+b) for a in(-4,0,4) for b in(-9,0,8))+.5;w,p,h,g=8.8,16.5,5.2,5.4;ingombro(x,z,12);C=col('#e2dfd4');SC=col('#3e4a4c')
    with fr(x,y,z,ry=ry):
        with T_():corpo(p,w,h,g,C,'listelli',col('#ebe9e0'),tg='ardesia',T=.24,ov=.5,ct=col('#555c60'))
        def alta(X,y0,hw,hh_,det=2):  # finestra a sesto acuto
            vetro(X-hw,X+hw,y0,y0+hh_,.03,2,'#d9d2c0');n=7;t=np.linspace(0,1,n)
            for s in(-1,1):
                P=[[X+s*hw*(1-q**1.6),y0+hh_+q*hw*1.7] for q in t]
                for a,b in zip(P[:-1],P[1:]):rod([a[0],a[1],.05],[b[0],b[1],.05],.055,'intonaco',C,4)
                tri(*([[X,y0+hh_,.028],[X+hw,y0+hh_,.028],[X,y0+hh_+hw*1.7,.028]] if s>0 else [[X-hw,y0+hh_,.028],[X,y0+hh_,.028],[X,y0+hh_+hw*1.7,.028]]),'intonaco',col('#3a4a52'));tv(*sorted((X+s*hw,X+s*(hw+.12))),y0-.05,y0+hh_,0,.06,C)
            tv(X-hw-.2,X+hw+.2,y0-.16,y0-.04,0,.12,C,sn=.9)
        for q in'rl':
            X,Z,r=lato(q,w,p)
            with fr(X,0,Z,ry=r):[alta(a,1.5,.48,2.1) for a in(-5.6,-1.9,1.9,5.6)]
        # campanile
        with fr(0,0,p/2+1.5):
            a=4.1;H1,H2=9.6,13.4
            for q in range(4):
                with fr(0,0,0,ry=q*math.pi/2):
                    with fr(0,0,a/2):
                        parete(a,0,H1,0,'listelli',C,1.6,.8);[tv(*sorted((s*a/2,s*(a/2-.2))),0,H1,0,.06,col('#ebe9e0')) for s in(-1,1)];tv(-a/2-.12,a/2+.12,H1-.05,H1+.25,-.05,.28,col('#ebe9e0'),sn=.9)
                        if q==0:portaN(0,.05,'#6a2a1c',1.7,2.7,col('#ebe9e0'),lum=False);alta(0,4.6,.42,1.4);luceM(1.4,2.7,0,.8);luceM(-1.4,2.7,0,.8)
                        elif q!=2:alta(0,4.6,.38,1.3)
                    b=a-.5
                    with fr(0,0,b/2):
                        parete(b,H1,H2,0,'listelli',C,1.6,0.);alta(0,H1+1.0,.55,1.4);[tv(*sorted((s*b/2,s*(b/2-.16))),H1,H2,0,.05,col('#ebe9e0')) for s in(-1,1)];tv(-b/2-.15,b/2+.15,H2-.1,H2+.2,-.05,.3,col('#ebe9e0'),sn=.9)
                    with fr(0,H2+.15,0):  # guglia: raccordo svasato e piramide sottile
                        e=b/2+.32;P=[(e,0),(b/2*.62,1.35),(.42,6.4),(.06,10.4)]
                        for (r0,y0),(r1,y1) in zip(P[:-1],P[1:]):quadr([-r0,y0,r0],[r0,y0,r0],[r1,y1,r1],[-r1,y1,r1],'ardesia',SC,1.6)
                        nevefalda([-e,.02,e],[2*e,0,0],[0,1.35,-(e-b/2*.62)],.12,5,4,q*3.,.42)
            rod([0,H2+10.4,0],[0,H2+12.6,0],.045,'ruggine',col('#c9a24a'),5);rod([-.5,H2+11.9,0],[.5,H2+11.9,0],.045,'ruggine',col('#c9a24a'),5);sfera([0,H2+10.7,0],.2,'ruggine',col('#c9a24a'),8,6);lampada([0,2.6,4.4],1.1);lampada([0,H1+2.2,a/2+.9],.7)
        with fr(0,0,-p/2-1.9):
            with T_():corpo(4.,5.4,3.6,3.2,C,'listelli',col('#ebe9e0'),tg='ardesia',ct=col('#555c60'))
        cam(-2.2,-6.2,h+g-2.4,2.4,.55);piede(w,p,hc=.8);s0=min(-.3,suoloM([0,0,p/2+5.5]));scalaN(-1.5,1.5,s0,.05,p/2+3.55+.3*round((.05-s0)/.18)+.02,.3,SAS,True)
        for i in range(26):  # croci e lapidi
            s=sc((-1,1));X=s*nz(15,6.8);Z=nz(9,-10);yy_=suoloM([X,0,Z])
            if nz()<.6:box([X,yy_+.45,Z],[.10,1.1,.07],'intonaco',sc([BIA,NERON*2,BIAS]),ry=nz(.1,-.1),sub=9);box([X,yy_+.68,Z],[.55,.09,.07],'intonaco',BIA,sub=9,x=0.);sfera([X,yy_+1.0,Z],.09,'neve',NEVE,6,3,.6,giu=1e-6)
            else:box([X,yy_+.32,Z],[.55,.8,.14],'blocchi',SAS,ry=nz(.12,-.12),sub=9,x=.0);sfera([X,yy_+.72,Z],.27,'neve',NEVE,7,3,.35,giu=1e-6)
        q=[[-17,10],[17,10],[17,-12],[-17,-12],[-17,10]];  # steccato
        for (a,b),(c_,d_) in zip(q[:-1],q[1:]):
            n=round(math.hypot(c_-a,d_-b)/2.2);P=[[lerp(a,c_,i/n),0,lerp(b,d_,i/n)] for i in range(n+1)];P=[[u[0],suoloM(u)-.05,u[2]] for u in P]
            if b==d_==10:ringN(P[:n//2-1],.85,BIAS,9.);ringN(P[n//2+2:],.85,BIAS,9.)
            else:ringN(P,.85,BIAS,9.)
