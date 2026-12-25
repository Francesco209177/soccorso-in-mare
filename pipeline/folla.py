"""Folla del porto: otto figure vestite leggere e tre lontane, dai corpi CC0 'Human Base Meshes' di Blender, con i movimenti di moti.py (CC0, Mesh2Motion).
uso: python folla.py bundle.blend cartella_glb uscita.json [figura.png]   (python con bpy)
Riusa la prima parte di persone.py (corpi, giunti, pesi) e la riduzione dei pezzi."""
import sys,os,math,json
QUI=os.path.dirname(os.path.abspath(__file__));BL,ANI,USC=sys.argv[1:4];FIGU=sys.argv[4] if len(sys.argv)>4 else None
_s=open(QUI+'/persone.py').read();sys.argv=['persone.py',BL,'/dev/null'];exec(compile(_s[:_s.index('def fai(')],'persone.py','exec'),globals());exec(compile(_s[_s.index('def lerp('):_s.index("R={'ossa'")],'persone.py','exec'),globals())
sys.path.insert(0,QUI);import moti
from moti import OSSA,OI,PADRE
# posti dei colori: quelli da 2 a 5, 10 e 11 si possono togliere figura per figura
MAT=dict(pelle=0,occhio=1,capelli=2,barba=3,berretto=4,paglia=5,maglia=6,giacca=7,calzoni=8,scarpe=9,grembiule=10,borsa=11)
OPZ=('capelli','barba','berretto','paglia','grembiule','borsa')
TT=lambda P:np.stack([P[...,0],P[...,2],-P[...,1]],-1)
# pesi: 25 ossa di persone.py -> 23 della folla
def pesi(w):
    o=np.zeros((len(w),len(OSSA)))
    for b,i in BI.items():
        c='dit'+b[3:] if b[:3]=='fal' else 'man'+b[3:] if b[:3]=='pol' else b;o[:,OI[c]]+=w[:,i]
    return o
def piega_dita(V,J,k=1.):
    """mani rilassate: dita un poco chiuse"""
    V=V.copy()
    for s,e in(('S',1),('D',-1)):
        ax=np.array(J['asse'])*[1,e,e];ax=ax/np.linalg.norm(ax)
        for b,a in(('fal',.55*k),('dit',.40*k)):
            w=W[:,BI[b+s]]+(W[:,BI['fal'+s]] if b=='dit' else 0);p=np.array(J[b+s]);R=np.array(moti.asse(ax,a*e));V+=((V-p)@R.T+p-V)*w[:,None]
    return V
def corpo(donna,bimbo=0,pancia=0.,magro=0.):
    V=(VF if donna else VM).copy();J=JF if donna else JM;V=piega_dita(V,J);N=normali(V,F0)
    if pancia:
        d=np.exp(-((V[:,2]-1.06)/.13)**2-(V[:,0]/.19)**2)*np.clip(-N[:,1]+.35,0,1.2)*(W[:,[BI[a+s] for a in('bra','ava','man','dit','fal','pol') for s in'SD']].sum(1)<.4);V+=np.array([0,-1.,-.10])*(pancia*d)[:,None];V[:,0]*=1+pancia*.55*np.exp(-((V[:,2]-1.04)/.15)**2)*(abs(V[:,0])<.21)
    if bimbo: # testa piu' grande, busto piu' stretto
        p=np.array(J['collo']);w=W[:,BI['testa']]+.6*W[:,BI['collo']];V+=(V-p)*(w*.30)[:,None]
    return V,J
def fai(tipo):
    """compone una figura. tipo: dizionario di scelte"""
    g=lambda k,d=None:tipo.get(k,d);donna=g('donna',0);V,J=corpo(donna,g('bimbo',0),g('pancia',0.));PZ=[];N=normali(V,F0);A=A0;x,y,z=V.T;ax=abs(x);sg=np.sign(x)+(x==0);Vs=V*np.c_[sg,np.ones(n0),np.ones(n0)];q=lambda k:J[k+'S']
    tb=np.where(seg(Vs,q('bra'),q('ava'))<1,seg(Vs,q('bra'),q('ava')),1+np.maximum(seg(Vs,q('ava'),q('man')),0));tg=np.where(seg(Vs,q('cos'),q('gam'))<1,seg(Vs,q('cos'),q('gam')),1+np.maximum(seg(Vs,q('gam'),q('pie')),0))
    B=lambda *k:W[:,[BI[a+b] if a+b in BI else BI[a] for a in k for b in(('S','D') if a not in BI else('',))]].sum(1)
    br=B('bra','ava');ma=B('man','dit','fal','pol');gb=B('cos','gam');pi=B('pie');te=B('testa');co=B('collo');tr=np.clip(1-br-ma-gb-pi-te-co,0,1);zc,zt=J['collo'][2],J['testa'][2]
    def pezzo(k,off,mat,colf=None,lisc=0,bordo=.006,pieghe=0,fp=9.,post=None,orlo=0,fondo=None,cima=None):
        if orlo>9:k=liscia(k.astype(float),A0,4,.6)>.5
        fk=[f for f in F0 if all(k[i] for i in f)]
        for _ in range(8 if orlo else 0):
            cc={}
            for f in fk:
                for i in range(len(f)):e=tuple(sorted((f[i],f[(i+1)%len(f)])));cc[e]=cc.get(e,0)+1
            h={}
            for e,c in cc.items():
                if c==1:
                    for i in e:h[i]=h.get(i,0)+1
            ma_={i for i,c in h.items() if c!=2}|{i for f in fk for i in f if sum(1 for j in range(len(f)) if cc[tuple(sorted((f[j],f[(j+1)%len(f)])))]==1)>=3}
            if not ma_:break
            fk=[f for f in fk if not any(i in ma_ for i in f)]
        use=np.unique([i for f in fk for i in f]);inv=np.full(n0,-1);inv[use]=np.arange(len(use));ff=[tuple(int(inv[i]) for i in f) for f in fk];o=np.asarray(off,float);P=V[use]+N[use]*(o[use][:,None] if o.ndim else o)
        ad=adiac(ff,len(use));cnt={}
        for f in ff:
            for i in range(len(f)):e=tuple(sorted((f[i],f[(i+1)%len(f)])));cnt[e]=cnt.get(e,0)+1
        be=[e for e,c in cnt.items() if c==1];bv=np.zeros(len(use),bool);bv[[i for e in be for i in e]]=True
        if orlo:P=orli(P,ff,orlo)
        if lisc:P=liscia(P,ad,lisc,.5,np.where(bv,.0 if orlo else .25,1.))
        if post is not None:P=post(P,use)
        if pieghe:nn=normali(P,ff);r=rumore(P*[1,1,2.2],fp,3)+.5*rumore(P*[1,1,1.6],fp*2.3,9);P=P+nn*(pieghe*(r-.1))[:,None]
        if fondo is not None: # orlo diritto: i vertici del bordo in basso vanno alla stessa quota
            m=bv&(P[:,2]<fondo+.10)&(br[use]+ma[use]<.35);P[m,2]=fondo
        if cima is not None:m=bv&(P[:,2]>cima-.11)&(br[use]+ma[use]<.35);P[m,2]=cima
        nn=normali(P,ff);C=np.ones((len(use),3)) if colf is None else colf(P,use)
        if colf is None:C[:,1]=np.clip(tb[use],0,2)/2*(br[use]+ma[use]>.35);C[:,2]=np.clip(tg[use],0,2)/2
        if bordo:
            ob={i:len(use)+j for j,i in enumerate(np.flatnonzero(bv))};bi=np.array(sorted(ob,key=ob.get),int);P2=P[bi]-(N[use][bi]*.8+nn[bi]*.2)*bordo;P=np.r_[P,P2];Cb=C[bi].copy();Cb[:,0]*=.55;C=np.r_[C,Cb];use=np.r_[use,use[bi]];dire={}
            for f in ff:
                for i in range(len(f)):dire[(f[i],f[(i+1)%len(f)])]=1
            ff=ff+[(b,a,ob[a],ob[b]) if (a,b) in dire else (a,b,ob[b],ob[a]) for a,b in be]
        PZ.append([P,ff,pesi(W[use]),C,np.full(len(P),MAT[mat])]);return P,ff,use
    def mette(P,ff,w,mat,c=None,doppio=0):
        P=np.asarray(P,float);C=np.ones((len(P),3)) if c is None else np.asarray(c,float)
        if C.ndim==1:C=np.repeat(C[:,None],3,1) if MAT[mat]<=5 else np.c_[C,np.zeros(len(P)),np.zeros(len(P))]
        PZ.append([P,[tuple(int(i) for i in f) for f in ff],w,C,np.full(len(P),MAT[mat])])
    PES=lambda n,**k:np.stack([np.broadcast_to(np.asarray(k.get(b,0.),float),(n,)) for b,_ in OSSA],1)
    def loft(R,chiuso=1):  # anelli di uguale numero -> quadrilateri rivolti in fuori
        n=len(R[0]);m=n if chiuso else n-1;P=np.concatenate(R);f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(m)];nn=normali(P,f);c=np.concatenate([np.repeat(np.mean(r,0)[None],n,0) for r in R]);return P,(f if (nn*(P-c)).sum()>0 else [a[::-1] for a in f])
    # ── testa
    yf=y[te>.8].min();eyez=OCCHI['donna' if donna else 'uomo'][2];bk=g('bimbo',0)
    if bk:eyez=zc+(eyez-zc)*1.30
    zn=z[(te>.8)&(y<yf+.0015)].mean();zb=zn-.040*(1.3 if bk else 1);oc=OCCHI['donna' if donna else 'uomo'];S_=1.3 if bk else 1.;yo=J['collo'][1]+(oc[1]-J['collo'][1])*S_
    def pel(P,use):
        p=V[use];C=np.ones((len(use),3));a=lambda c,r:np.exp(-(((p-np.array(c))/(np.array(r)*S_))**2).sum(1));m=lambda w,k:C.__imul__(1-w[:,None]*(1-np.array(k)));f=te[use]
        m(a((0,yf+.012,zb),(.024,.03,.0095))*f,(.93,.66,.62));m((a((.05,yf+.045,zn-.006),(.024,.05,.022))+a((-.05,yf+.045,zn-.006),(.024,.05,.022)))*f*.8,(1.02,.84,.79));m(a((0,yf+.006,zn),(.016,.02,.014))*f*.7,(1.0,.78,.72))
        for s in(-1,1):b=np.exp(-((p[:,0]*s-.030*S_)/(.0165*S_))**2)*np.exp(-((p[:,2]-eyez-.0135*S_)/(.0055*S_))**2)*ss(yf+.06,yf+.03,p[:,1])*f;m(np.clip(b*1.5,0,1)*(.6 if donna or bk else .9),(.34,.26,.21));m(a((s*.031*S_,yf+.035,eyez-.002),(.019,.02,.010))*f*.45,(.70,.58,.55))
        if not donna and not bk:m(ss(zn-.012,zn-.03,p[:,2])*ss(zt-.03,zt+.0,p[:,2])*ss(yf+.10,yf+.06,p[:,1])*f*.45,(.66,.62,.60))
        return C
    pezzo((te+co>.25)&(z>zc-.045),0.,'pelle',pel,bordo=0)
    for s in(-1,1):
        cx,cy,cz=s*oc[0]*S_,yo,eyez;P=[];FF=[];nu,nv,r=6,2,.0119*S_
        for i in range(nv+1):
            t=math.pi*i/nv*.5
            for j in range(nu):a=2*math.pi*j/nu;P.append([cx+math.sin(t)*math.cos(a)*r,cy-math.cos(t)*r*1.03,cz+math.sin(t)*math.sin(a)*r])
        for i in range(nv):
            for j in range(nu):FF.append((i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu))
        P=np.array(P);rr=np.hypot(P[:,0]-cx,P[:,2]-cz)/S_;C=np.where((rr<.0064)[:,None],[.03,.022,.018],[.34,.31,.29]);mette(P,FF,PES(len(P),testa=1.),'occhio',C)
    pia=eyez+.034*S_+np.clip((y-yf)*-.32,-.055,0);oe=(te>.7)&(ax>.076*S_)
    dc=np.minimum(np.maximum(z-(pia-.004),np.minimum(y-(yf+.112*S_),z-(zt-.014-(.06 if donna else 0)))),np.maximum.reduce([.060*S_-ax,z-(eyez+.018),(eyez-.075)-z,y-(yf+.135*S_)]));kc=(te+co>.6)&(dc>-.012)
    cap=lambda P,u:np.repeat((.75+.5*(.5+.5*np.sin(np.arctan2(P[:,0],P[:,1]-yf-.1)*46+rumore(P,30)*5)))[:,None],3,1)
    ch=g('capelli','corti')
    if ch:pezzo(kc,lerp(-.005,(.0105+.004*rumore(V,26))*(1.5 if ch!='corti' else 1.),ss(-.004,.012,dc)),'capelli',cap,lisc=1,bordo=.004,orlo=4)
    ce=np.array([0,yf+.098*S_,eyez+.020]);top=z[te>.8].max()
    if ch=='lunghi': # tenda di capelli dalle tempie alle spalle
        R=[];w=[];nv=9;nu=14
        for i in range(nv):
            t=i/(nv-1);zz=lerp(top-.045,zc-.075,t);am=lerp(1.75,2.05,min(1,t*2));r=lerp(.083,.100,ss(0,.35,t))*(1+.05*ss(.6,1,t))*S_;c=np.array([0,ce[1]+.012+.012*t,zz])
            aa=np.linspace(-am,am,nu);R.append(np.stack([np.sin(aa)*r*(.93+.05*np.cos(aa*7+i)),c[1]+np.cos(aa)*r*1.10,np.full(nu,zz)+.012*np.cos(aa*5)*(t>.9)],1));k=ss(.35,1,t);w.append(PES(nu,testa=1-k*.75,collo=k*.35,torace=k*.40))
        P,f=loft(R,0);mette(P,f,np.concatenate(w),'capelli',.85+.25*np.sin(np.arange(len(P))*2.3))
    if ch in('coda','chignon'):
        R=[];nu=8;L=9 if ch=='coda' else 6
        for i in range(L):
            t=i/(L-1)
            if ch=='coda':c=np.array([0,ce[1]+.098*S_+.030*math.sin(t*2.6),eyez+.052-.21*t*t-.03*t]);r=.030*math.sin(min(1,.25+t*1.0)*math.pi*.93)+.006
            else:c=np.array([0,ce[1]+.090+.030*math.sin(t*math.pi),eyez+.075-.07*t]);r=.036*math.sin(math.pi*(.12+.80*t))
            a=np.linspace(0,2*math.pi,nu,endpoint=False);R.append(np.stack([np.cos(a)*r*(1.15 if ch!='coda' else 1),c[1]+np.sin(a)*r*.8,np.full(nu,c[2])+np.sin(a)*r*.45],1))
        P,f=loft(R);mette(P,f,PES(len(P),testa=1.),'capelli',.9+.2*np.sin(np.arange(len(P))*1.7))
    kb=(te>.6)&(z>pia-.006)
    def ber(P,u):h=(P[:,2]-pia[u]);P=P.copy();c=P-[0,ce[1],0];c[:,2]=0;P+=c/np.maximum(np.linalg.norm(c,axis=1,keepdims=True),1e-6)*(ss(.045,.030,h)*.0055)[:,None];P[:,2]+=ss(.06,.13,h)*.012;return P
    cp=g('berretto')
    if cp=='lana':pezzo(kb,.0145,'berretto',lambda P,u:np.repeat((.72+.42*(.5+.5*np.sin(np.arctan2(P[:,0],P[:,1]-ce[1])*64)))[:,None]*np.where(ss(.034,.030,P[:,2]-pia[u])>.5,.88,1.)[:,None],3,1),lisc=5,bordo=.010,post=ber,orlo=10)
    def cupola(mat,rx,ry,h,z0,prof,vis=0.,tesa=0.,cy=0.,c=1.,giro=20):  # cappelli: calotta a giri, visiera o tesa
        R=[];w=[]
        for r,k in prof:a=np.linspace(0,2*math.pi,giro,endpoint=False);R.append(np.stack([np.sin(a)*rx*r,ce[1]+cy-np.cos(a)*ry*r,np.full(giro,z0+h*k)-.02*np.cos(a)*(-1)*0-(.018*(-np.cos(a)*r))*0],1))
        P,f=loft(R);n=len(P);f=f+[tuple(range(n-giro,n))];f[-1]=f[-1] if normali(P,[f[-1]])[n-1][2]>0 else f[-1][::-1];P=np.asarray(P);incl=.16;d=P-[0,ce[1],z0];P[:,2]=z0+d[:,2]*math.cos(incl)-d[:,1]*math.sin(incl)*-1*-1*.9;P[:,1]=ce[1]+d[:,1]+d[:,2]*math.sin(incl)*.6;mette(P,f,PES(n,testa=1.),mat,np.full(n,c))
        if vis:
            a=np.linspace(-1.12,1.12,11);R=[np.stack([np.sin(a)*rx*q0*.98,ce[1]+cy-np.cos(a)*(ry*.98+vis*q1*np.cos(a*1.25).clip(0)),z0+.012-(q1*.020)-.0*a+ry*.16*np.cos(a)*-.9*.0-.10*np.cos(a)*.16*.9],1) for q0,q1 in((1.,-.12),(1.03,.45),(.99,1.))];P,f=loft(R,0);nn=normali(P,f);f=f if nn[:,2].mean()>0 else [q[::-1] for q in f];mette(P,f,PES(len(P),testa=1.),mat,np.full(len(P),c*.8))
        if tesa:
            a=np.linspace(0,2*math.pi,24,endpoint=False);R=[np.stack([np.sin(a)*(rx+tesa*q),ce[1]+cy-np.cos(a)*(ry+tesa*q),z0+.008-.012*q*0+.012*np.cos(a*2)*q-.020*q*q-(-np.cos(a)*(ry+tesa*q))*.145],1) for q in(-.05,.35,.7,1.)];P,f=loft(R);nn=normali(P,f);f=f if nn[:,2].mean()>0 else [q[::-1] for q in f];mette(P,f,PES(len(P),testa=1.),mat,np.tile([.80,.95,1.,.92],(24,1)).T.ravel()*c)
    if cp=='coppola':cupola('berretto',.098,.120,.050,eyez+.043,[(.86,-.30),(1.,.0),(1.08,.38),(1.00,.75),(.72,.98),(.35,1.05)],vis=.050,cy=-.006)
    if cp=='visiera':cupola('berretto',.092*S_,.110*S_,.085*S_,eyez+.040*S_,[(1.,-.10),(1.02,.2),(.97,.55),(.78,.85),(.45,1.0)],vis=.070*S_)
    if g('paglia'):cupola('paglia',.096,.116,.095,eyez+.046,[(1.,-.05),(1.0,.25),(.97,.72),(.86,.96),(.5,1.0)],tesa=.066 if g('paglia')==1 else .092)
    if g('barba') and not donna:
        db=np.minimum.reduce([zn-.012+ss(.034,.072,ax)*.050-z,z-(zt-.040),yf+.100-y,np.where(y<yf+.035,np.hypot(x/1.7,(z-zb)*1.15)-.0125,1)]);kb2=(te+co>.6)&(db>-.010);b0=.0115*ss(zn+.03,zn-.03,z)*(1+.9*ss(zb,zb-.03,z));pezzo(kb2,lerp(-.0035,.0015+b0*(1+.5*rumore(V,60)),ss(-.001,.011,db)),'barba',lambda P,u:np.repeat((.75+.5*(.5+.5*rumore(P*[1,1,.35],210)))[:,None],3,1),lisc=1,bordo=.003,orlo=3)
    # ── busto
    vit=J['vita'][2];man=g('maniche','lunghe');sopra=g('sopra');lim=.62 if man=='corte' else .30 if man=='cortissime' else 1.93
    pezzo((ma>.35)&(tb>1.55)|((tb>1.80)&(br+ma>.8)) if man=='lunghe' else (br+ma>.55)&(tb>lim-.14),.0012,'pelle',lambda P,u:np.ones((len(u),3)),bordo=0)
    if sopra:
        zh=J['bacino'][2]-(.10 if sopra=='giacca' else .02);k=((tr+br+ma+co+gb)>.55)&(z>zh)&(z<zc+.030-(y-J['collo'][1])*-.10)&((tb<1.90)|(br+ma<.35))&(te<.3)&~((gb>.2)&(z<zh))
        s2=.019+.012*tr*ss(vit+.12,vit+.02,z)+.020*ss(zh+.14,zh,z)+.009*ss(1.7,1.9,tb)+.006*ss(.8,1.,tb)*ss(1.25,1.05,tb);PM,FM,UM=pezzo(k,s2,'giacca',lisc=7,bordo=.014,pieghe=.0075,fp=11,orlo=10,fondo=zh-.012)
        a=np.linspace(-2.72,2.72,17);col_=[np.stack([np.sin(a)*(.066+q*.030)*(1.05 if not donna else .92),J['collo'][1]+.012+np.cos(a)*(.062+q*.026)-.012*q*(np.cos(a)<-.5),zc+.020+h-(1-np.cos(a))*.030],1) for q,h in((.1,.0),(.15,.034),(.75,.028),(1.0,-.006))];P,f=loft(col_,0);mette(P,f,PES(len(P),collo=.45,torace=.55),'giacca',np.c_[np.full(len(P),.85),np.zeros(len(P)),np.zeros(len(P))])
    else:
        zh=vit-(.012 if g('dentro',1) else .13);k=((tr+br+ma+co+gb*(z>zh))>.55)&((z>zh)|(br+ma>.6))&(z<zc+(.028 if man=='lunghe' else .004)-(y-J['collo'][1])*-.10)&((tb<lim)|(br+ma<.35))&(te<.3)
        s2=(.012 if donna else .014)-(.007*ss(vit+.07,vit+.03,z) if g('dentro',1) and not g('gonna') else 0)+.010*tr*ss(vit+.05,vit+.14,z)*(.4 if donna else 1)+.008*ss(lim-.18,lim-.02,tb)+.006*ss(.8,1.,tb)*ss(1.25,1.05,tb)+(.026 if not g('dentro',1) else 0)*ss(vit+.10,vit-.02,z);PM,FM,UM=pezzo(k,s2,'maglia',lisc=7 if donna else 5,bordo=.012,pieghe=.0060,fp=13,orlo=8,fondo=zh-.012)
    # ── gambe
    gam=g('gambe','lunghe');gh=g('gonna')
    if gh or gam=='corte':
        zg=.40 if gam=='corte' else 9;pezzo((gb+pi>.55)&(z<(J['gamS'][2]+.12 if gam=='corte' else (gh or .5)+.10))&(z>.035),.0,'pelle',lambda P,u:np.ones((len(u),3)),bordo=0)
    if not gh:
        lg=1.93 if gam=='lunghe' else .86;larga=g('larghi',0.);k=((gb+tr+pi)>.6)&(z<vit+.055)&(tg<(lg if gam=='lunghe' else .86))&(br<.2)
        def tubo(P,u):
            if gam!='lunghe':return P
            P=P.copy();ra=.057+.013*larga
            for s in'SD':
                a0,a1=J['gam'+s],J['pie'+s];t=np.clip((P[:,2]-a0[2])/(a1[2]-a0[2]),0,1.2);c=a0+(a1-a0)*t[:,None]+[0,.007,0];m=(P[:,0]*(1 if a0[0]>0 else -1)>0)&(tg[u]>1.1);d=P[:,:2]-c[:,:2];r=np.hypot(d[:,0]/ra,d[:,1]/(ra+.006));kk=ss(1.20,1.6,tg[u])*m;w=np.maximum(r,1.)*.45+.55*(1.+.05*np.sin(np.arctan2(d[:,1],d[:,0])*5));r2=r+(w-r)*kk;P[:,:2]=c[:,:2]*(m[:,None])+P[:,:2]*(~m[:,None])+d*(r2/np.maximum(r,1e-6))[:,None]*m[:,None]
            return P
        o0=.014+.010*ss(.5,1.1,tg)*(1+larga)+.012*(1+larga)*ss(1.12,1.75,tg)+.008*ss(J['bacino'][2]-.04,vit,z)+(.012*ss(.4,.8,tg) if gam=='corte' else 0);pezzo(k,o0,'calzoni',lisc=6,bordo=.012,pieghe=.0065,fp=10,orlo=10,post=tubo,fondo=J['gamS'][2]+.035 if gam=='corte' else None,cima=vit+.05)
    else: # gonna: anelli dalla vita all'orlo, pesi divisi fra le due cosce
        z0,z1=vit+.02,gh;nv,nu=9,22;R=[];w=[];C=[];apre=g('apre',.09);bw=lambda zz,s:np.percentile(abs(V[(abs(z-zz)<.02)&(br+ma<.3),s]-(0 if s==0 else J['bacino'][1])),97)
        for i in range(nv):
            t=i/(nv-1);zz=lerp(z0,z1,t);zq=max(zz,.80);rx=max(bw(zq,0)+.014,0)+apre*ss(.90,z1,zz)*(z0-zz)/.5;ry=max(bw(zq,1)+.016,0)+apre*.8*ss(.92,z1,zz)*(z0-zz)/.5;a=np.linspace(0,2*math.pi,nu,endpoint=False);on=1+.035*np.cos(a*7+.7)*ss(.88,z1,zz);X=np.sin(a)*rx*on;Y=J['bacino'][1]-np.cos(a)*ry*on-.004;R.append(np.stack([X,Y,np.full(nu,zz)],1))
            kk=ss(.93,.74,zz)*.94;s_=ss(-.085,.085,X);cal=ss(.52,.28,zz)*.40;w.append(PES(nu,bacino=(1-kk)*ss(1.03,.95,zz),vita=(1-kk)*(1-ss(1.03,.95,zz)),cosS=kk*s_*(1-cal),cosD=kk*(1-s_)*(1-cal),gamS=kk*s_*cal,gamD=kk*(1-s_)*cal));C.append(np.stack([.80+.22*np.cos(a*7+.7),0*a,np.full(nu,t)],1))
        P,f=loft(R);mette(P,f,np.concatenate(w),'calzoni' if not g('abito') else 'maglia',np.concatenate(C))
    # ── scarpe, stivali
    st=g('scarpe','basse')
    for s in(-1,1):
        P,FF,Wg,C=[],[],[],[];S=np.array([s,1,1]);a,gg,t=J['pieS']*S,J['gamS']*S,np.array([J['pieS'][0]*s+s*.020,J['pieS'][1]-.150,.030]);D=(t-a)*[1,1,0];D/=np.linalg.norm(D);Rr=np.cross(D,[0,0,1]);nu=8;Lp=(.262 if not donna else .238)*(1.03 if st!='basse' else .98);tal=np.array([a[0],a[1]+.062*(1 if st!='basse' else .94),0])
        sez=[(gg*.40+a*.60+[0,.006,0],.060,.064),(gg*.20+a*.80+[0,.008,0],.054,.059),(a+[0,.004,-.035],.046,.058)] if st=='stivali' else [(a+[0,.006,.012],.043,.050),(a+[0,.004,-.030],.043,.055)]
        for c,r0,r1 in sez:
            for j in range(nu):qq=2*math.pi*j/nu;P.append(c+Rr*math.cos(qq)*r0+D*math.sin(qq)*r1);Wg.append(('g',c[2]));C.append(1.)
        k_=.82 if st=='basse' else 1.;prof=[(.02,.108,.036),(.14,.104*k_,.043),(.36,.096*k_,.045),(.62,.070,.051),(.84,.055,.047),(.98,.036,.027)];n1=len(P)
        for f_,h,wd in prof:
            c=tal+D*(-.012+f_*Lp);wd=wd*(.90 if donna and st=='basse' else 1.)
            for j in range(nu):qq=2*math.pi*j/nu;cx_,sy=math.cos(qq),math.sin(qq);P.append(c+Rr*(np.sign(cx_)*abs(cx_)**.75*wd)+np.array([0,0,1.])*(h*.5+(np.sign(sy)*abs(sy)**(.8 if sy>0 else .45))*h*.5));Wg.append(('p',f_));C.append(.45 if sy<-.75 else 1.)
        nr=len(sez);m=len(prof)
        for i in range(nr-1):
            for j in range(nu):k2=(j+1)%nu;FF.append((i*nu+j,i*nu+k2,(i+1)*nu+k2,(i+1)*nu+j))
        for i in range(m-1):
            for j in range(nu):k2=(j+1)%nu;FF.append((n1+i*nu+j,n1+i*nu+k2,n1+(i+1)*nu+k2,n1+(i+1)*nu+j))
        FF.append(tuple(n1+j for j in range(nu))[::-1]);FF.append(tuple(n1+(m-1)*nu+j for j in range(nu)));P=np.array(P);ce_=P[n1:].mean(0);out=[]
        for f in FF:p=P[list(f)];nn=np.cross(p[1]-p[0],p[2]-p[0]);c=p.mean(0);cc=ce_ if min(f)>=n1 else np.array([(gg*.3+a*.7)[0],(gg*.3+a*.7)[1],c[2]]);out.append(f if nn@(c-cc)>0 else f[::-1])
        sd='S' if s>0 else'D';w=np.zeros((len(P),len(OSSA)))
        for i,(q_,v) in enumerate(Wg):
            if q_=='g':kk=float(ss(a[2]+.0,a[2]+.09,P[i,2]));w[i,OI['gam'+sd]]=kk;w[i,OI['pie'+sd]]=1-kk
            else:kk=float(ss(.62,.78,v));w[i,OI['pun'+sd]]=kk;w[i,OI['pie'+sd]]=1-kk
        mette(P,out,w,'scarpe',np.array(C))
    # ── grembiule davanti alle gambe (la pettorina e' un disegno nella pagina)
    if g('grembiule'):
        z0,z1=vit+.035,g('grembiule');nv,nu=7,9;R=[];w=[];C=[];fr=lambda zz:-y[(abs(z-zz)<.03)&(br+ma<.3)&(ax<.16)].min()
        for i in range(nv):
            t=i/(nv-1);zz=lerp(z0,z1,t);a=np.linspace(-1,1,nu);rx=lerp(.165,.200,ss(0,.4,t));ry=max(fr(max(zz,.55)),fr(.95)*.92)+.052+.02*t;X=a*rx;Y=-ry+.10*abs(a)**2.4;R.append(np.stack([X,Y,np.full(nu,zz)],1));kk=ss(.95,.74,zz)*.92;s_=ss(-.10,.10,X);w.append(PES(nu,bacino=(1-kk)*.6,vita=(1-kk)*.4,cosS=kk*s_,cosD=kk*(1-s_)));C.append(np.stack([.9+.1*np.cos(a*6+t*2),0*a,np.full(nu,t)],1))
        P=np.concatenate(R);f=[(i*nu+j,i*nu+j+1,(i+1)*nu+j+1,(i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)];nn=normali(P,f);f=f if nn[:,1].mean()<0 else [q_[::-1] for q_ in f];mette(P,f,np.concatenate(w),'grembiule',np.concatenate(C))
    if g('borsa'): # borsa a tracolla sul fianco sinistro
        c=np.array([.215,.03,.80]);P=[];f=[]
        for dz,sx,sy in((-.13,.045,.13),(-.10,.055,.15),(.07,.05,.145),(.10,.02,.13)):
            for j in range(10):a=2*math.pi*j/10;P.append(c+[np.cos(a)*sx,np.sign(np.sin(a))*abs(np.sin(a))**.6*sy,dz])
        f=[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(3) for j in range(10)]+[tuple(range(10))[::-1],tuple(range(30,40))];mette(P,f,PES(40,bacino=.75,cosS=.25),'borsa')
    return PZ,V,J
LIM=dict(pelle=300,capelli=150,barba=80,berretto=130,paglia=9e9,maglia=400,giacca=460,calzoni=320,scarpe=9e9,occhio=9e9,grembiule=9e9,borsa=9e9)
FIGURE=dict(
 pesca=dict(berretto='lana',barba=1,scarpe='stivali',larghi=1.),
 uomo=dict(sopra='giacca',berretto='coppola',barba=1,pancia=.035),
 estate=dict(maniche='corte',paglia=1,dentro=0,grembiule=.45,pancia=.02),
 donna=dict(donna=1,capelli='lunghi',dentro=0,borsa=1),
 abito=dict(donna=1,capelli='chignon',maniche='cortissime',gonna=.50,abito=1,paglia=2),
 nonna=dict(donna=1,capelli='chignon',sopra='golf',gonna=.30,apre=.05,pancia=.055,borsa=1),
 bimbo=dict(bimbo=1,maniche='corte',gambe='corte',dentro=0,berretto='visiera'),
 bimba=dict(donna=1,bimbo=1,capelli='coda',maniche='cortissime',gonna=.56,abito=1,apre=.12))
LONTANE=dict(uomo_l=('uomo',.30),abito_l=('abito',.34),bimbo_l=('bimbo',.30))
def scala_lim(k):return {a:(b*k if b<1e9 else b) for a,b in LIM0.items()}
LIM0=dict(LIM);RIS={};PROVA=[]
def impacca(nome,PZ,donna,kr):
    global LIM
    LIM=LIM0;Z=[p for p in PZ if not(kr<1 and p[4][0] in(MAT['occhio'],MAT['barba'],MAT['borsa'],MAT['paglia'],MAT['berretto'],MAT['grembiule']))];Z=riduci(Z,kr);V,F,w,C,K=unisci(Z);N=normali(V,F);AO=ombra2(V,N,F,K);C=C.copy();C[:,0]*=np.where(K==MAT['occhio'],1,.35+.65*AO)
    for j in(1,2):C[:,j]*=np.where(K<=5,np.where(K==MAT['occhio'],1,.35+.65*AO),1)
    o=np.lexsort((np.round(V[:,2],2),K));inv=np.empty(len(V),int);inv[o]=np.arange(len(V));V,N,C,K,w=V[o],N[o],np.clip(C[o],0,1.6),K[o],w[o];T=np.array([(int(inv[f[0]]),int(inv[f[i]]),int(inv[f[i+1]])) for f in F for i in range(1,len(f)-1)]);T=T[np.argsort(K[T[:,0]],kind='stable')]
    i4=np.argsort(-w,1)[:,:4];w4=np.take_along_axis(w,i4,1);w4/=np.maximum(w4.sum(1,keepdims=True),1e-9);q4=np.round(w4*255).astype(int);q4[:,0]+=255-q4.sum(1);P3,N3=TT(V),TT(N);lo,hi=P3.min(0),P3.max(0)
    RIS[nome]=dict(n=len(V),t=len(T),s='F' if donna else'M',lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((P3-lo)/(hi-lo)*65535)),q=pacco(np.round(N3*127)),c=pacco(np.c_[np.round(np.sqrt(C/1.6)*255),K]),b=pacco(i4),w=pacco(q4),i=pacco(T.reshape(-1,1)))
    print(nome,'vertici',len(V),'triangoli',len(T),{a:int((K[T[:,0]]==b).sum()) for a,b in MAT.items() if (K==b).any()},'KB',sum(len(RIS[nome][k]['d']) for k in'pqcbwi')//1024,flush=True);PROVA.append((nome,V,T,C,K,w))
def riduci(PZ,kr=1.):
    """come semplifica() di persone.py, ma viso e orli restano piu' fitti e le mani hanno un limite loro"""
    out=[]
    for P,f,w,c,k in PZ:
        nome=[a for a,b in MAT.items() if b==k[0]][0];t=sum(len(q)-2 for q in f);testa=nome=='pelle' and w[:,OI['testa']].sum()>.3*len(P);L=LIM[nome] if LIM[nome]<1e9 else 9e9
        if nome=='pelle' and not testa:L=200 if w[:,[OI['gamS'],OI['gamD']]].sum()<1 else 220
        L=L*kr if L<1e9 else (9e9 if kr==1 else t*.45)
        if t>L*1.1:
            m=bpy.data.meshes.new('t');m.from_pydata([tuple(p) for p in P],[],f);b=bpy.data.objects.new('t',m);bpy.context.scene.collection.objects.link(b);at=m.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[c,np.ones(len(c))].ravel().astype(np.float32))
            for i in range(w.shape[1]):
                j=np.flatnonzero(w[:,i]>.004)
                if len(j):
                    g=b.vertex_groups.new(name=str(i))
                    for q in j:g.add([int(q)],float(w[q,i]),'REPLACE')
            if testa:dens=.9*np.exp(-((P[:,1]-P[:,1].min())/.055)**2)
            else: # gli orli: vertici sul contorno aperto
                cn={}
                for q in f:
                    for i in range(len(q)):e=tuple(sorted((q[i],q[(i+1)%len(q)])));cn[e]=cn.get(e,0)+1
                dens=np.zeros(len(P));dens[[i for e,n in cn.items() if n==1 for i in e]]=.75 if kr==1 else .4
                if nome in('maglia','giacca','calzoni'):dens[:]=np.maximum(dens,0)
            g=b.vertex_groups.new(name='den');[g.add([i],float(1-dens[i]),'REPLACE') for i in range(len(P))]
            d=b.modifiers.new('d','DECIMATE');d.ratio=L/t;d.vertex_group='den';d.vertex_group_factor=1.
            bpy.context.view_layer.objects.active=b;bpy.ops.object.select_all(action='DESELECT');b.select_set(True);bpy.ops.object.modifier_apply(modifier='d');m=b.data;n=len(m.vertices);P=np.empty(n*3);m.vertices.foreach_get('co',P);P=P.reshape(-1,3);f=[tuple(q.vertices) for q in m.polygons];cc=np.empty(n*4,np.float32);m.color_attributes['c'].data.foreach_get('color',cc);c=cc.reshape(-1,4)[:,:3].astype(float);w2=np.zeros((n,w.shape[1]));gg=[g.name for g in b.vertex_groups]
            for v in m.vertices:
                for q in v.groups:
                    if gg[q.group]!='den':w2[v.index,int(gg[q.group])]=q.weight
            w2/=np.maximum(w2.sum(1,keepdims=True),1e-9);w=w2;k=np.full(n,k[0]);bpy.data.objects.remove(b)
        out.append([P,f,w,c,k])
    return out
def ombra2(V,N,F,K):
    T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);opt=np.isin(K,[MAT[a] for a in OPZ if a!='capelli']);ko=opt[T[:,0]];b1=BVHTree.FromPolygons([tuple(p) for p in V],[tuple(int(i) for i in t) for t in T[~ko]]);rg=np.random.default_rng(3);D=rg.normal(size=(40,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.empty(len(V))
    for i,(p,n) in enumerate(zip(V,N)):
        d=D*np.sign(D@n)[:,None];w=(d@n);o=Vector(p+n*.006);h=0.
        for e,q in zip(d,w):
            r=b1.ray_cast(o,Vector(e),.32)
            if r[0] is not None:h+=q*(1-r[3]/.32*.6)
        A[i]=1-h/w.sum()
    return np.clip(A,.12,1)
SOLO=os.environ.get('SOLO','').split(',') if os.environ.get('SOLO') else None
for nome,t in FIGURE.items():
    if SOLO and nome not in SOLO:continue
    PZ,V_,J_=fai(t);impacca(nome,PZ,t.get('donna',0),1.)
    for l,(da,kr) in LONTANE.items():
        if da==nome:impacca(l,PZ,t.get('donna',0),kr)
if FIGU:
    exec(open(QUI+'/folla_fig.py').read()) if os.path.exists(QUI+'/folla_fig.py') else None
# ── movimenti sui due scheletri e oggetti in mano
SOLO_M={'canna','dipinge','rema','timone','guida','batte','tira','aggiusta','spinge','chitarra','rete','raccogli','porta','tiene','vassoio','dietro','cammina','corre'};SOLO_F={'camminaD','correD'}
CLIP={};DATI={}
for se,J_ in(('M',JM),('F',JF)):
    SC_=moti.Scena(moti.Moti(ANI,moti.giunti(J_)));righe=[];riga=0;CLIP[se]={}
    if se=='M':SM=SC_
    for n,c in SC_.C.items():
        if n in(SOLO_M if se=='F' else SOLO_F):continue
        a=SC_.M.pacco(c);righe.append(a);CLIP[se][n]=[riga,len(a),round(float(c['fps']),3),round(float(c.get('v',0)),3),int(c.get('una',0))];riga+=len(a)
    a=np.concatenate(righe);nq=len(OSSA)*3;DATI[se]=dict(q=pacco(np.round(a[:,:nq]*4095)),b=pacco(np.round(a[:,nq:]*4000)),j=[[round(float(v),4) for v in SC_.M.J[b]] for b,_ in OSSA],n=riga);print('movimenti',se,len(CLIP[se]),'fotogrammi',riga,'KB',(len(DATI[se]['q']['d'])+len(DATI[se]['b']['d']))//1024)
exec(open(QUI+'/folla_ogg.py').read());P_,F_,C_,K_,B_,I_,N_=oggetti(SM);lo,hi=P_.min(0),P_.max(0)
OGG_=dict(n=len(P_),t=len(F_),lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((P_-lo)/(hi-lo)*65535)),q=pacco(np.round(N_*127)),c=pacco(np.c_[np.round(np.sqrt(np.clip(C_,0,1.6)/1.6)*255),K_]),b=pacco(np.c_[B_,I_]),i=pacco(F_.reshape(-1,1)));print('oggetti in mano',len(P_),'vertici',len(F_),'triangoli')
json.dump(dict(ossa=[b for b,_ in OSSA],padri=PADRE,mat=MAT,fig=RIS,clip=CLIP,moti=DATI,ogg=OGG_),open(USC,'w'),separators=(',',':'));print(USC,os.path.getsize(USC)//1024,'KB')
