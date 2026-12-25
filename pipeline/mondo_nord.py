"""Mondo del Nord: Skarvoy, isola di granito e neve. Gira nello stesso ambito di porto_crea.py al posto dei moduli liguri.
Pezzi: qui terreno, moli, fari, strade e disposizione del paese; nord_case.py le case di legno; nord_vita.py attrezzi, stoccafisso, punti della gente. Montagne da nord_monti.mjs, materiali da tex_nord.py, alberi da verde_nord.py."""
import subprocess
_Q=os.path.dirname(os.path.abspath(_f));_N=os.path.join(os.path.dirname(os.path.abspath(OUT)),'..','nord')
if not os.path.exists(_N+'/maglia.bin'):os.makedirs(_N,exist_ok=True);subprocess.run(['node',_Q+'/nord_monti.mjs',_Q+'/mondi_dati.json',_N],check=True)
_J=json.load(open(_Q+'/strati_nord.json'));J_.clear();J_.update(_J);S.clear();S.update(_J['strati']);OG.clear();OG.update(_J['ogg'])
if os.path.exists(_Q+'/alberi_nord.json'):AL.clear();AL.update({a[0]:(i,a[1],a[2]) for i,a in enumerate(json.load(open(_Q+'/alberi_nord.json')))})
TS.update(doghe=2.4,doghe_v=1.9,listelli=1.15,ardesia=2.4,pietra=2.6,blocchi=2.2,cemento=3.,lamiera=2.4,lamiera_r=2.,roccia=4.,monte=9.,terra=2.4,assi=1.35,legna=1.9,neve=2.4,pesta=3.2,zolle=2.2,ghiaccio=3.,ritagli=1.,lastre=2.)
for a,b in(('lastre','blocchi'),('coppi','ardesia'),('coppi2','ardesia'),('mattoni','blocchi'),('ciottoli','pesta'),('scoglio','roccia'),('persiana','portone')):S[a]=S[b]
NEVE=col('#ffffff',.64) # con lo strato neve (0,80) da' il bianco vero
# ───────── quota del terreno dalla carta di nord_monti.mjs
HQ=np.fromfile(_N+'/quota.f32','f4').reshape(1024,2048).astype(float)
def H(x,z):
    x,z=np.asarray(x,float),np.asarray(z,float);u=np.clip((x+2048)/2-.5,0,2046.999);v=np.clip((z+1748)/2-.5,0,1022.999);i,j=u.astype(int),v.astype(int);a,b=u-i,v-j;h=(HQ[j,i]*(1-a)+HQ[j,i+1]*a)*(1-b)+(HQ[j+1,i]*(1-a)+HQ[j+1,i+1]*a)*b;return h
ISOL=[(-1500,-1440,'a'),(-440,-1450,'b'),(560,-1440,'c'),(1540,-1445,'d')]
def terreno():
    global GR
    b=open(_N+'/maglia.bin','rb').read();nv,ni=np.frombuffer(b[:8],'u4');V=np.frombuffer(b[8:8+nv*12],'f4').reshape(-1,3).astype(float);I=np.frombuffer(b[8+nv*12:],'u4').reshape(-1,3).astype(int)
    e=1.5;P=V;gx=(H(P[:,0]+e,P[:,2])-H(P[:,0]-e,P[:,2]))/(2*e);gz=(H(P[:,0],P[:,2]+e)-H(P[:,0],P[:,2]-e))/(2*e);N=np.stack([-gx,1+0*gx,-gz],1)
    f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);I=np.where((f[:,1]<0)[:,None],I[:,::-1],I)
    # via cio' che sta sott'acqua lontano dalla riva
    zc=P[I][:,:,2].mean(1);sotto=P[I][:,:,1].max(1)<-1.6;T=(zc>-1130)&~sotto
    def metti(F,o=(0,0,0),s=1.,m=TERRA,c=(.5,.5,.5)):u,inv=np.unique(F,return_inverse=True);Q=P[u];add((Q-[o[0],0,o[1]])*s+[o[2],0,o[3]] if len(o)>3 else Q,N[u],Q[:,[0,2]]/8.,inv.reshape(-1,3),c,m)
    GR='colline';metti(I[T])
    GR='lontano';C=P[I].mean(1)
    # isole all'orizzonte: le quattro di scorta, ingrandite e ripetute; si tengono solo le facce rivolte verso il porto o verso l'alto
    for k,x,z,s in((0,-3350,-700,1.75),(1,-2700,1500,1.15),(2,-4700,900,2.3),(3,3300,-500,1.8),(0,3000,1750,1.2),(1,4900,1000,2.4),(2,-1700,4600,1.9),(3,1300,5400,1.7),(1,3300,4300,1.5),(0,-4300,3700,2.0)):
        cx,cz,_=ISOL[k];q=(np.abs(C[:,0]-cx)<600)&(C[:,2]<-1130)&(np.abs(C[:,2]-cz)<310)&~sotto;F=I[q];ce=(P[F].mean(1)-[cx,0,cz])*s+[x,0,z];n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;v=np.array([0,60,200.])-ce;v/=np.linalg.norm(v,axis=1,keepdims=True);metti(F[(n*v).sum(1)>-.12],(cx,cz,x,z),s,LONTANO)
    GR='porto'
_add0=add
def add(P,N,U,F,c,m,x=0.):  # niente numeri rotti nel porto
    if not (np.isfinite(np.asarray(P,float)).all() and np.isfinite(np.asarray(N,float)).all()):import traceback;print('NUMERO ROTTO',[q.name+':'+str(q.lineno) for q in traceback.extract_stack()[-7:-1]],flush=True);return
    _add0(P,N,U,F,c,m,x)
STR=json.load(open(_N+'/strade.json'))
CASE=[]
for _n in('nord_vita.py','nord_case.py','nord_paese.py'):exec(compile(open(_Q+'/'+_n).read(),_Q+'/'+_n,'exec'),globals())
# ───────── strade, ponte, cascata, scogli
def stradaN(L_,larg=4.6,muro=True,pali=True,lampi=26,seme=0.):  # striscia battuta con la neve accumulata ai lati, paletti rossi, muretto verso il mare
    P=np.array(L_,float);T=np.gradient(P[:,[0,2]],axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);Nn=np.stack([-T[:,1],T[:,0]],1);Nn*=np.where(Nn[:,1:]>0,1,-1) if abs(P[0,0]-P[-1,0])>abs(P[0,2]-P[-1,2])*1.2 else 1;s=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,[0,2]],axis=0).T))];n=len(P)-1;o=lambda a,y:np.stack([P[:,0]+Nn[:,0]*a,P[:,1]+y,P[:,2]+Nn[:,1]*a],1)
    A=np.linspace(-larg/2,larg/2,5);G_=np.stack([o(a,.05+.03*(abs(a)<.9)) for a in A],1);add(G_.reshape(-1,3),[0,1,0],np.stack([np.tile(A,n+1)/2.4,np.repeat(s,5)/2.4],1),(lambda F:F if np.cross(G_.reshape(-1,3)[F[0,1]]-G_.reshape(-1,3)[F[0,0]],G_.reshape(-1,3)[F[0,2]]-G_.reshape(-1,3)[F[0,0]])[1]>0 else F[:,::-1])(griglia(4,n)),NEVE*.86,'pesta')
    for q in(-1,1):  # cumuli dello spalaneve
        pr=[(larg/2-.35,.03),(larg/2+.10,.40),(larg/2+.55,.66),(larg/2+1.15,.50),(larg/2+1.9,-.55)];R=[]
        for i in range(n+1):
            for j,(a,y) in enumerate(pr):v=vn(np.float64(s[i]*.30+j*.4+seme+q*7),np.float64(j*.8));k=.55+.95*v;b=q*(a+(v-.5)*.35);p=[P[i,0]+Nn[i,0]*b,P[i,1]+y*k if y>0 else P[i,1]+y,P[i,2]+Nn[i,1]*b];R.append(p)
        R=np.array(R);F=griglia(4,n);f=np.cross(R[F[:,1]]-R[F[:,0]],R[F[:,2]]-R[F[:,0]]);g=f[:,1]<0;F=np.where(g[:,None],F[:,::-1],F);f=np.where(g[:,None],-f,f);N=np.zeros_like(R);[np.add.at(N,F[:,k],f) for k in range(3)];add(R,N,R[:,[0,2]]/TS['neve'],F,NEVE,'neve')
    if muro:  # muretto di granito e guardavia dalla parte del mare
        for i in range(n):
            a,b=P[i],P[i+1];q=max(1,1);A_=[a[0]+Nn[i,0]*(larg/2+1.25),a[1],a[2]+Nn[i,1]*(larg/2+1.25)];B_=[b[0]+Nn[i+1,0]*(larg/2+1.25),b[1],b[2]+Nn[i+1,1]*(larg/2+1.25)];g=min(hh(A_[0]+Nn[i,0]*1.5,A_[2]+Nn[i,1]*1.5),A_[1])-1.;A_,B_=np.array(A_),np.array(B_)
            if B_[0]<A_[0]:A_,B_=B_,A_
            z=np.array([Nn[i,0],0,Nn[i,1]])*.22;h=np.array([0,.78,0]);lo=np.array([0,g-A_[1],0]);pian(A_+z+lo,B_-A_,h-lo,'blocchi',SAS,sub=3);pian(B_-z,A_-B_,h,'blocchi',SAS,sub=3);pian(A_+z+h,B_-A_,-2*z,'neve',NEVE,sub=3) if i%5 else pian(A_+z+h,B_-A_,-2*z,'blocchi',SAS*1.1,sub=3)
    for i in range(1,n,3 if pali else 9999):
        for q in(-1,1):p=[P[i,0]+Nn[i,0]*q*(larg/2+.75),P[i,1],P[i,2]+Nn[i,1]*q*(larg/2+.75)];rod(p,[p[0],p[1]+1.75,p[2]],.022,VERN,col('#c8371f'),4);rod([p[0],p[1]+1.35,p[2]],[p[0],p[1]+1.5,p[2]],.025,VERN,col('#e8e6de'),4)
    d=lampi*.5
    while d<s[-1]-4:
        i=int(np.searchsorted(s,d));p=o(-larg/2-1.1,0)[i];lampioneN(p[0],p[2],p[1],1.,math.atan2(-Nn[i,1],Nn[i,0]),5.6);d+=lampi
    for i in range(0,n+1):CASE.append((P[i,0],P[i,2],larg/2+2.2))
    return P
def ponteN(a,b,fre=5.2,larg=4.2,npil=4):  # ponte ad arco di cemento su pile sottili, come quelli delle Lofoten
    a,b=np.array(a,float),np.array(b,float);L_=math.hypot(b[0]-a[0],b[2]-a[2]);r=math.atan2(-(b[2]-a[2]),b[0]-a[0]);n=22;t=np.linspace(0,1,n+1);Y=a[1]+(b[1]-a[1])*t+fre*(1-(2*t-1)**2);c=col('#8d9192');X=t*L_;pil=[(i+.5)/npil for i in range(npil)];S_=np.array([.62+.85*max(0,1-min(abs(q-p) for p in pil+[0,1])*npil*2.1)**2 for q in t])
    with fr(a[0],0,a[2],ry=r):
        def nas(pr,m,cc,x=0.,t_=3.):  # sezione che varia lungo il ponte: pr(i) -> elenco (z,y)
            Q=np.array([[[X[i],y,z] for z,y in pr(i)] for i in range(n+1)]);k=Q.shape[1]-1
            for j in range(k):
                P=Q[:,j:j+2].reshape(-1,3);F=griglia(1,n);f=np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]]);d=Q[n//2].mean(0);m_=P[n:n+2].mean(0)-d;g=f@m_<0;F=F[:,::-1] if g else F;f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]).mean(0);add(P,f,np.stack([P[:,0]/t_,(P[:,1]+P[:,2])/t_],1),F,cc,m,x)
        w=larg/2;nas(lambda i:[(w,Y[i]),(w,Y[i]-.28),(1.1,Y[i]-.45),(.95,Y[i]-.45-S_[i]),(-.95,Y[i]-.45-S_[i]),(-1.1,Y[i]-.45),(-w,Y[i]-.28),(-w,Y[i])],'cemento',c);P=np.array([[X[i],Y[i]+.02,z] for i in range(n+1) for z in(w,w*.5,0,-w*.5,-w)]);add(P,[0,1,0],P[:,[2,0]]/2.4,griglia(4,n) if np.cross(P[1]-P[0],P[6]-P[0])[1]>0 else griglia(4,n)[:,::-1],NEVE*.86,'pesta')
        for s in(-1,1):
            nas(lambda i:[(s*(w+.02),Y[i]),(s*(w+.02),Y[i]+.32),(s*(w-.28),Y[i]+.32),(s*(w-.28),Y[i])],'cemento',c*1.05,.55)
            for q in(.62,.98):tubo([[X[i],Y[i]+q,s*(w-.12)] for i in range(n+1)],.035,'intonaco',BIAS,5)
            [rod([X[i],Y[i]+.3,s*(w-.12)],[X[i],Y[i]+1.0,s*(w-.12)],.03,'intonaco',BIAS,4) for i in range(n+1)]
        for p in pil:
            q=p*L_;y=np.interp(q,X,Y)-.45-np.interp(p,t,S_)
            for z in(-.75,.75):tubo([[q,-6,z],[q,1.2,z],[q,y+.1,z]],[.62,.42,.36],'cemento',c,10)
            tubo([[q,-6,0],[q,.7,0],[q,.95,0]],[2.1,1.9,1.6],'cemento',c*.8,12)
        for i in(3,8,14,19):lampioneN(X[i],-w+.1,Y[i]+.1,.9,-math.pi/2,4.4)
    return [[a[0]+math.cos(r)*x,round(float(y)+.03,2),a[2]-math.sin(r)*x] for x,y in zip(X[::3],Y[::3])]
def portale():  # imbocco della galleria a ponente
    x,y,z=STR[0][0];d=np.array([STR[0][1][0]-x,STR[0][1][2]-z]);r=math.atan2(d[0],d[1]);c=col('#8a8d8e')
    with fr(x,y,z,ry=r):
        n=12;t=np.linspace(0,math.pi,n+1);Q=[[math.cos(a)*3.0,1.6+math.sin(a)*3.0] for a in t];Q=[[3.0,-.2]]+Q+[[-3.0,-.2]]
        for (a,b),(c_,d_) in zip(Q[:-1],Q[1:]):
            k=1.42;quadr([a,b,1.2],[a*k,b*k,1.2],[c_*k,d_*k,1.2],[c_,d_,1.2],'cemento',c);quadr([c_,d_,-9],[c_,d_,1.2],[a,b,1.2],[a,b,-9],'cemento',c*.5);quadr([a*k,b*k,1.2],[a*k,b*k,-7],[c_*k,d_*k,-7],[c_*k,d_*k,1.2],'cemento',c)
        pian([-3.,-.1,-8.8],[6.,0,0],[0,5,0],'intonaco',col('#040404'));lampada([0,3.9,0.],1.2);box([0,4.3,-.4],[.8,.10,.3],LAMPA,col([1.,.75,.45]));nevefalda([-4.3,5.6,1.25],[8.6,0,0],[0,.4,-6.],.5,9,5,3.);nevefalda([-4.6,3.9,1.3],[2.6,1.9,0],[0,.3,-5],.4,4,4,5.);nevefalda([2.,5.8,1.3],[2.6,-1.9,0],[0,.3,-5],.4,4,4,6.)
def cascata():  # cascate gelate: si parte dalla soglia e si segue la discesa piu' ripida; cortina di canne di ghiaccio spessa un paio di metri che si allarga ai piedi
    def nn(x,z,e=2.):gx=(H(x+e,z)-H(x-e,z))/(2*e);gz=(H(x,z+e)-H(x,z-e))/(2*e);return np.stack([-gx,1+0*gx,-gz],-1)/np.sqrt(1+gx*gx+gz*gz)[...,None]
    for x0,z0,L0,L1,seme in((-44.,-292.,3.4,12.,1.),(88.,-240.,2.6,9.,7.)):
        P=[np.array([x0,z0])]
        for _ in range(90):
            p=P[-1];n=nn(np.float64(p[0]),np.float64(p[1]));g=n[[0,2]];q=np.linalg.norm(g)
            if q<.42:break
            P.append(p+g/q*1.)
        n=nn(np.float64(x0),np.float64(z0));P=[P[0]-(P[3]-P[0])/3*k for k in(6,4,2)]+P;P=np.array(P);k=np.ones(9)/9;P=np.stack([np.convolve(np.pad(P[:,a],4,'edge'),k,'valid') for a in(0,1)],1);m=len(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);S_=np.stack([-T[:,1],T[:,0]],1);nu=30;A=np.linspace(-1,1,nu+1);Q=[];U=[];Y=H(P[:,0],P[:,1]);l=np.r_[0,np.cumsum(np.hypot(np.hypot(*np.diff(P,axis=0).T),np.diff(Y)))]
        for r in range(m):
            t=r/(m-1);w=lerp(L0,L1,t**.8)*(.80+.40*vn(np.float64(l[r]*.09+seme),np.float64(2.)))*.5
            for a in A:
                can=abs(math.sin(a*11+seme+1.6*vn(np.float64(a*3+seme),np.float64(l[r]*.03))))**.7;b=(1-abs(a)**3)*(.35+1.5*vn(np.float64(a*2.6+seme*3),np.float64(l[r]*.045)))*(.55+.75*can)*min(1,r/5+.15);x,z=P[r]+S_[r]*a*w*(1+.18*(vn(np.float64(l[r]*.2+seme),np.float64(a>0))-.5));N_=nn(np.float64(x),np.float64(z));Q.append(np.array([x,float(H(x,z)),z])+N_*(b*2.1*(.7+.6*t)+.10-.5*(abs(a)>.99)));U.append([a*w/6.,-l[r]/10.])
        Q=np.array(Q);F=griglia(nu,m-1);f=np.cross(Q[F[:,1]]-Q[F[:,0]],Q[F[:,2]]-Q[F[:,0]]);D=nn(Q[F].mean(1)[:,0],Q[F].mean(1)[:,2],4.);g=(f*D).sum(1)<0;F=np.where(g[:,None],F[:,::-1],F);f=np.where(g[:,None],-f,f);N=np.zeros_like(Q);[np.add.at(N,F[:,q],f) for q in range(3)];add(Q,N+1e-9,U,F,np.array([.74,.63,.60]),'ghiaccio')
def rupi():  # massi veri di granito a filo d'acqua lungo la costa e attorno agli isolotti
    o=np.load(f'{OBJ}/falesiaN.npz') if os.path.exists(f'{OBJ}/falesiaN.npz') else None
    def riva(x,z,s):ROCCE.append([x,nz(.5,-1.0)-s*.45,z,s])
    for i in range(420 if not SV else 200):
        x=nz(330,-330)
        if abs(x)<86:continue
        s=nz()**2.2;riva(x,float(coast(x))+nz(3.6,-2.6),lerp(.9,4.6,s))
    for a,b,r in _M['isole']:
        for i in range(int(r*2.6)):t=nz(6.283);q=r*nz(1.02,.80);x,z=a+math.cos(t)*q,b+math.sin(t)*q;s=nz()**2;ROCCE.append([x,max(-1.,hh(x,z))-.5+nz(.3,-.2),z,lerp(.9,3.2,s)])
    for i in range(170):  # massi caduti fra le case e ai piedi delle pareti
        x,z=nz(150,-140),nz(-84,-205)
        if all(math.hypot(a-x,b-z)>r+1.5 for a,b,r in CASE):s=nz()**2.6;ROCCE.append([x,hh(x,z)-.25-s,z,lerp(.7,3.4,s)])
def villaggioN(x0,x1,n,d0=7,d1=46):  # case lontane: due volumi, tetto con la neve, finestre accese
    Q=[]
    for _ in range(n*30):
        if len(Q)>=n:break
        x=nz(x1,x0);z=float(coast(x))-d0-(nz()**1.7)*(d1-d0);y=hh(x,z);sl=abs(hh(x+5,z)-hh(x-5,z))+abs(hh(x,z+5)-hh(x,z-5))
        if y<1. or y>24 or sl>7.5 or any(math.hypot(a-x,b-z)<12 for a,b in Q):continue
        Q.append((x,z));casetta0(x,z,y+.4)
    for x,z in Q[::3]:LAMPS.append([x+4,hh(x+4,z+4)+4.5,z+4,1.2])
def casetta0(x,z,y,ry=None,tin=None):
    w,p,h=nz(10,7),nz(8,6.4),nz(5.4,2.7);g=p*.48;c=col(tin or sc(ROSSI*2+OCRE+['#dcd9cd']*3+VARI));CASE.append((x,z,6.))
    with fr(x,y,z,ry=nz(.5,-.5) if ry is None else ry):
        corpo(w,p,h,g,c,'doghe',BIA,det=0,T=.2,y0=-1.6,neve=0)
        with fr(0,0,p/2):[fin(q,.9+k*2.7,1.0,1.25,BIA,0) for k in range(1 if h<4.2 else 2) for q in((-w*.3,0,w*.3) if w>8.4 else (-w*.25,w*.25))]
        for s in(-1,1):
            with fr(s*w/2,0,0,ry=s*math.pi/2):fin(0,.9,1.,1.2,BIA,0)
        box([w*.2,h+g+.3,0],[.6,1.2,.5],'blocchi',GRA,f='xXzZY',sub=3)
# ───────── dove sta ogni cosa
def paese():
    # prima fila sulla banchina
    rimessa(-68.6,-65.6);[rorbu(-57.4+i*7.6,-64.2,QY,0,t,6.3,9.2,2.75,g,tim=True,palco=0,stilt=False,v=v,buchi=bu) for i,(t,g,v,bu) in enumerate((('#7c2318',2.8,0,0.),('#b27a26',2.95,1,.38),('#862a1c',2.75,2,0.)))]
    magazzino(-30.2,-67.6);bottega(-17.4,-63.6);locanda(6.6,-64.6);falegnameria(21.8,-65.2);guardacoste(35.2,-63.9);ghiacciaia(48.4,-64.2);rorbu(58.4,-63.8,QY,0,'#dcd9cd',6.4,8.8,4.6,2.9,'listelli',palco=0,stilt=False,v=1,cor=col('#26415a'));rorbu(66.2,-64.4,QY,0,'#6f2016',6.2,9.4,2.8,2.8,palco=0,stilt=False,v=3)
    # poggi: chiesa, capitano, scuola, tetti d'erba
    chiesaN(10,-137.);capitano(-60,-124.,.10);scuola(56,-125.,-.12);casaerba(-84,-88,.35);casaerba(-36,-119,-.2,7.6,5.6);casaerba(88,-103,-.35,7.8,5.8)
    # fra la banchina e la strada
    for x,z,t,w,p,fl,tim,ry in((-66,-90,'#dcd9cd',9.4,7.4,2,False,.08),(-51.5,-91,'#7c2318',7.6,7.,1,True,-.05),(-38.5,-89.5,'#b27a26',8.6,7.2,2,False,.04),(-22.5,-91.5,'#862a1c',7.4,7.6,2,True,-.06),(9.5,-90.5,'#d8d4c6',8.8,7.4,2,False,0.),(23.5,-91,'#5b6b70',8.,7.4,2,True,.05),(37.5,-90,'#7c2318',9.,7.,1,False,-.05),(51,-91.5,'#c7a85a',8.2,7.6,2,True,-.08),(64,-88.5,'#dcd9cd',8.,7.,2,False,-.12)):casaN(x,z,ry,t,w,p,fl,det=1.5,tim=tim)
    # sopra la strada
    for x,z,t,fl,ry in((-112,-108,'#7c2318',1,.3),(-97,-112,'#dcd9cd',2,.25),(-81,-117,'#b27a26',2,.15),(-44,-137,'#7c2318',2,.1),(-27,-130,'#dcd9cd',2,.05),(-15,-121,'#3d5348',1,0.),(33,-121,'#862a1c',2,0.),(41,-141,'#dcd9cd',2,-.1),(74,-116,'#7c2318',2,-.2),(76,-137,'#bf8c36',1,-.2),(60,-150,'#7c2318',1,-.1),(-70,-146,'#dcd9cd',1,.1),(-98,-134,'#862a1c',1,.2),(-20,-152,'#7c2318',1,.05),(26,-158,'#d8d4c6',1,0.),(-52,-160,'#a87022',1,.1),(-121,-124,'#dcd9cd',1,.35)):casaN(x,z,ry,t,fl=fl,det=1,w=nz(9.4,7.6),p=nz(7.8,6.6))
    # rorbuer sulle palafitte, a ponente e a levante
    for x,dz,ry,t,v,w,p in((-99.5,2.6,.10,'#7c2318',0,6.2,8.2),(-108.6,3.0,.18,'#862a1c',1,6.,8.6),(-117.4,2.2,.10,'#b27a26',2,6.4,8.),(-126.6,2.8,.22,'#6f2016',0,6.2,8.4),(-136.2,1.4,.3,'#7c2318',1,6.,8.)):rorbu(x,float(coast(x))+dz,2.55,ry,t,w,p,palco=2.8,v=v,dx=sc((-1,1)),buchi=sc((0,0,.38)))
    for x,z,y,ry,t,v in((97.5,-41.,2.6,-.25,'#7c2318',1),(106.4,-31.5,2.8,-.55,'#b27a26',0),(114.6,-20.,3.0,-.62,'#862a1c',2),(124.,-8.5,3.3,-.60,'#7c2318',1)):rorbu(x,z,y,ry,t,6.2,8.4,palco=2.8,v=v,dx=sc((-1,1)))
    # isolotti: la casa del guardiano, il villaggetto oltre il ponte
    with fr():casaN(-152.5,15.8,.12,'#dcd9cd',7.6,6.2,2,det=1.5,tim=False);rorbu(-146.,42.,2.2,.1,'#a3241b',5.,6.6,2.4,2.2,palco=1.8,v=3)
    for x,z,ry,t,fl in((206,56,.4,'#7c2318',1),(217,50,.1,'#dcd9cd',2),(224,41,-.3,'#b27a26',1),(212,38,.8,'#862a1c',1)):casaN(x,z,ry,t,7.8,6.6,fl,det=1)
    rorbu(203.5,67.5,2.5,.2,'#7c2318',6.,7.6,palco=2.4,v=1);rorbu(193.,57.,2.5,-.9,'#862a1c',6.,7.6,palco=2.4,v=0)
def rastrelliere():
    hjell(-2.6,-73.6,0.,9.5,4.2,3,3,QY,vicino=False)
    for x,z,ry,L_,A in((-118,-78,.12,17.,5.2),(-100,-80,.10,14.,4.8),(96,-92,-.5,12.,4.6)):hjell(x,z,ry,L_,A,4,5)
    hjell(222,58,.3,13.,4.6,4,4);hjell(-88,-140,.2,15.,5.,4,5)
def arredo():
    for x in np.arange(-63,64,18.):lampioneN(x,QZ-2.7,QY,1.,math.pi/2,4.7)
    LV=V['lavoro']
    # ponente: rimessa, reti e nasse
    for q in(-1,1):box([-68.6+q*.75,QY+.05,-52.4],[.14,.10,13.],'ruggine',col('#5a4a40'),sub=4)
    with fr(-68.6,QY-.02,-46.2,rx=.19):[box([q*.75,0,3.6],[.16,.18,8.4],'assi',LEGS,sub=3) for q in(-1,1)];[box([0,-.06,q],[2.3,.10,.24],'assi',LEG,sub=3,x=.5) for q in np.arange(.2,7.6,.62)]
    rovesciata(-74.5,-57.2,ry=.12);rovesciata(-61.6,-55.9,ry=1.45,c='#26415a',c2='#dedbd0');remi(-64.1,-59.6);pilanasse(-58.6,-52.2,ry=.06,n=3,k=2);mucchio(-52.6,-51.9,'#2f7a63',1.8,.72,1.3,.4);mucchio(-49.2,-52.6,'#a86c34',1.3,.6,1.,1.9);sedia(-52.2,-50.1,math.pi,uso='rete');sedia(-50.6,-50.6,-2.6,uso='rete');gavi(-46.4,-52.2,n=9);LV.append(['aggiusta',-55.1,QY,-51.7,round(math.pi/2,2)])
    # magazzino: cassette, basculla, slitte, muletto
    y=bancale(-37.6,QY,-51.4,.05);[pila(-37.6+a,-51.4+b,n,r,y) for a,b,n,r in((-.3,-.22,5,0),(.32,-.22,4,.03),(-.3,.22,4,0),(.32,.22,6,-.03))];y=bancale(-35.6,QY,-51.8,-.08);[pila(-35.6+a,-51.8+b,n,r,y) for a,b,n,r in((-.3,-.2,3,0),(.32,.2,2,.02),(-.3,.24,3,0))]
    bilancia(-31.4,-51.2,.15);LV+=[['pesa',-31.2,QY,-50.,round(math.pi+.15,2)],['aggiusta',-26.6,QY,-55.9,0.]];slitta(-24.6,-51.4,ry=1.2,carico=1);slitta(-22.6,-53.6,ry=2.7,carico=0);[botte(-39.8+q*.72,-56.6+r,ry=q) for q,r in((0,0),(1,.1),(.45,.62),(2,.05))];[botte(-21.1,-56.6-.7*i,giu=True,ry=.1) for i in range(2)]
    for i in range(4):bancale(-41.9,QY+i*.135,-52.8,nz(.08,-.08)+.3)
    # banco del merluzzo fresco davanti alla bottega
    with fr(-14.2,QY,-55.2,ry=.03):
        [box([a,1.25,b],[.10,2.5,.10],'assi',LEGS,f='xXzZ') for a in(-1.7,1.7) for b in(-.7,.9)];box([0,.86,.75],[3.5,.07,.85],'assi',LEG,sub=3);box([0,.45,1.12],[3.5,.78,.05],'doghe',col('#7c2318'),f='zZxX');o=np.array([-2.0,2.35,1.35]);pian(o,[4.,0,0],[0,.55,-2.3],'assi',LEGS,sub=2);pian(o+[4.,-.05,0],[-4.,0,0],[0,.55,-2.3],'assi',LEGS*.6,sub=2);nevefalda(o,[4.,0,0],[0,.55,-2.3],.18,5,5,8.);frangia(o+[.05,-.03,.01],o+[3.95,-.03,.01],.28);[pesci(i,[-1.65+i*.83,.90,1.12],[.78,0,0],[0,.12,-.70]) for i in range(4)];insegnaN(0,2.12,2.6,8,1.28);lampada([0,2.1,.6],.6)
        for q in(-1.5,-.9,.9,1.5):[merluzzo([q+nz(.1,-.1),2.2,-.2],nz(.5,-.5)) for _ in range(2)]
    LV+=[['banco',-14.2,QY,-55.55,.03],['cliente',-14.0,QY,-53.3,3.17]]
    for x,z in((-21.8,-57.6),(-9.4,-57.4)):panca(x,z)
    LV+=[['spazza',8.6,QY,-57.2,.4],['spazza',-44.8,QY,-57.4,-.6],['spazza',33.6,QY,-57.4,.2],['appende',-4.6,QY,-70.3,round(math.pi,2)],['appende',-1.2,QY,-70.2,round(math.pi+.2,2)],['aggiusta',22.6,QY,-56.2,0.]]
    catasta(-10.9,-59.4,QY,2.6,1.4,.6,math.pi/2);pala(-11.4,-57.8);pala(12.6,-57.3,ry=.2,c='#2f6d99')
    # locanda: slittini, lanterne a terra, legna, vischio di luci
    slitta(1.6,-56.4,ry=.4,carico=2);catasta(15.0,-62.5,QY,3.4,1.5,.6,math.pi/2);panca(3.2,-56.6);panca(10.2,-56.6)
    for a,b in(((-8.6,-55.4),(3.4,-55.0)),((3.4,-55.0),(15.6,-55.6))):  # filo di lampadine fra i pali
        P=filo([a[0],QY+4.1,a[1]],[b[0],QY+4.1,b[1]],.7,14,.012);[bulbo([lerp(a[0],b[0],t),QY+4.1-2.8*t*(1-t)-.08,lerp(a[1],b[1],t)],.05) for t in(np.arange(17)+.5)/17];[LAMPS.append([lerp(a[0],b[0],t),QY+3.4,a[1],.35]) for t in(.2,.5,.8)]
    for x,z in((-8.6,-55.4),(3.4,-55.0),(15.6,-55.6)):tubo([[x,QY-.1,z],[x,QY+4.3,z]],[.08,.06],'assi',LEGS,7)
    # davanti all'ormeggio del giocatore: ciglio libero, poche cose
    y=bancale(6.4,QY,-50.9,.1);[pila(6.4+a,-50.9+b,n,r,y,t) for a,b,n,r,t in((-.3,-.2,3,0,0),(.32,-.2,2,.02,3),(-.3,.24,2,0,1),(.32,.22,4,0,2))];cima(2,-48.4);cima(-3.1,-48.3,.36);nassaG(-6.4,-51.2,ry=.2);nassaG(-4.5,-51.4,ry=-.1,c='#2f6d99')
    # falegnameria: tronchi, tavole, cavalletti
    for i,(a,b) in enumerate(((0,0),(.52,0),(1.04,0),(.26,.44),(.78,.44))):tubo([[17.4,QY+.27+b,-52.4+a],[23.2,QY+.27+b,-52.4+a+.05]],[.26,.22],'assi',col('#8a6f50')*nz(1.1,.85),9,cap=True)
    nevefalda([17.2,QY+.92,-51.1],[6.2,0,0],[0,.12,-1.1],.16,8,4,3.);cavalletti(25.6,-55.4,.2);LV.append(['aggiusta',25.4,QY,-54.4,round(math.pi,2)]);[box([28.6,QY+.10+i*.09,-57.2],[.9,.05,4.2],'assi',col('#a88a5e')*nz(1.1,.9),sub=3) for i in range(6)];nevefalda([28.1,QY+.66,-55.1],[1.,0,0],[0,.02,-4.2],.14,4,6,4.)
    # guardia costiera: ancora, boe grandi, salvagente
    ancora(40.4,-53.8,.5,1.25);t=np.linspace(0,1,60);catena(np.stack([41.8+1.3*np.cos(t*11)*(1-.62*t),QY+.05+.22*t,-54.6+.8*np.sin(t*11)*(1-.62*t)],1),.15,.020)
    for x,z,c in((31.2,-54.2,'#a5281d'),(32.6,-53.6,'#1c6a42')):  # boe del canale tirate a secco
        c=col(c);[tubo([[x,QY+a,z],[x,QY+b,z]],[r,s],m,k,16,t=1.) for a,b,r,s,m,k in((0,.30,.42,.60,'ruggine',col('#5a3c2c')),(.30,.50,.60,.62,'intonaco',c*.7),(.50,.86,.62,.55,'intonaco',c),(.86,1.02,.55,.51,'intonaco',BIA),(1.02,1.34,.51,.20,'intonaco',c),(1.34,2.05,.17,.10,'intonaco',c))];sfera([x,QY+2.12,z],.10,LAMPA,col([.05,.05,.05]),6,4);anellone([x,QY+1.36,z],.24,.02,'y',10,'ruggine',col('#5a4a40'));sfera([x,QY+.93,z],.46,'neve',NEVE,10,3,.40,giu=1e-6)
    for x,z,ry,p_ in((27.8,-53.2,.1,1),(29.3,-53.4,.06,0),(28.5,-51.9,.15,1),(44.6,-52.6,-.1,1),(46.,-52.4,-.05,1),(-23.6,-56.4,.05,1),(-32.6,-56.5,.02,1),(-34.,-56.4,.06,0),(49.8,-57.4,.3,0)):vasca(x,z,ry,piena=p_,c=sc(('#8d9aa0','#5f7f94','#a9adaa')))
    vasca(28.0,-53.3,.12,QY+.84,'#5f7f94',0);slitta(38.6,-56.6,ry=.5,carico=1);botte(43.2,-57.8);botte(42.5,-58.1);pala(30.6,-58.2,ry=.1)
    # levante: ghiaccio, gasolio, gru
    y=bancale(51.6,QY,-54.6,.1);[pila(51.6+a,-54.6+b,n,r,y,3) for a,b,n,r in((-.3,-.2,4,0),(.32,.2,3,.02),(-.3,.24,2,0))];pilanasse(57.6,-52.4,ry=-.1,n=4,k=1);pilanasse(60.6,-53.,ry=.2,n=2,k=2);LV.append(['pesa',54.6,QY,-53.2,round(math.pi,2)])
    x,z=66.4,-50.4;c=col('#c9a227');tubo([[x,QY,z],[x,QY+.3,z],[x,QY+.31,z],[x,QY+4.8,z]],[.7,.7,.36,.30],VERN,c,14);J=[x-1.5,QY+7.4,z+5.6];rod([x,QY+4.4,z],J,.17,VERN,c,8);rod([x,QY+2.6,z],[x-.75,QY+5.9,z+2.8],.09,n=6);box([x+.55,QY+1.2,z],[.6,1.1,.7],VERN,col('#7d8789'));rod([x-.1,QY+4.9,z-.2],[J[0],J[1]+.12,J[2]],.02,c=col('#8a8f90'),n=4);rod(J,[J[0],QY+3.6,J[2]],.016,c=NERON,n=4);tubo([[J[0]-.05,J[1]-.02,J[2]],[J[0]+.05,J[1]-.02,J[2]]],.20,VERN,NERON,10,cap=True)
    for q,k in((0,'#c23327'),(1.1,'#dedbd0')):box([70.4+q,QY+.85,-54.2],[.6,1.7,.5],VERN,col(k),sub=9);box([70.4+q,QY+1.35,-53.93],[.42,.34,.03],VETRO,col('#222222'),f='Z');sfera([70.4+q,QY+1.70,-54.2],.32,'neve',NEVE,8,3,.4,giu=1e-6)
    tubo([[75.4,QY+1.5,-58.4],[75.4,QY+1.5,-54.2]],1.15,VERN,col('#d8d6cc'),18,cap=True);[box([75.4,QY+.25,q],[1.8,.6,.25],'cemento',SAS) for q in(-57.6,-55.)];nevefalda([74.6,QY+2.58,-54.2],[1.6,0,0],[0,.01,-4.2],.22,4,6,2.)
    # mucchi di neve dello spalaneve, pale, colonnine col salvagente, cime
    for x,z,r,h in((-44.4,-56.6,1.7,1.1),(-19.4,-52.2,1.2,.7),(12.8,-52.,1.4,.8),(29.6,-51.2,1.1,.6),(44.6,-57.0,1.9,1.3),(63.0,-57.2,1.5,1.),(-72.6,-52.8,1.5,.9),(73.2,-50.8,1.7,1.1),(-1.4,-57.2,1.3,.7)):mucchioneve(x,z,r,h)
    pala(-43.4,-58.9,c='#e0a52c');pala(44.,-58.6,ry=-.2)
    for x in(-54.,-19.,18.,49.):rod([x,QY,-48.4],[x,QY+1.75,-48.4],.05,'assi',col('#c23327'),n=7);box([x,QY+1.35,-48.36],[.95,1.05,.05],'assi',col('#c23327'),x=0.);ogg('lifebuoy',[x,QY+1.38,-48.27],s=.95,come='salvagente',c=G*1.25);sfera([x,QY+1.88,-48.36],.3,'neve',NEVE,8,3,.3,giu=1e-6)
    for x,z in((33,-48.5),(-36,-48.4),(51.,-48.5),(-60.4,-48.6)):cima(x,z)
    for x,z,t in((-20.3,-49.9,'Barrel_01'),(52.6,-50.9,'Barrel_02'),(53.3,-50.6,'Barrel_02')):ogg(t,[x,QY,z],ry=nz(6),come={'Barrel_01':'fusto1','Barrel_02':'fusto2'}[t]);sfera([x,QY+.88,z],.27,'neve',NEVE,8,3,.4,giu=1e-6)
    for x,z,t,r in((-47.4,-56.2,'wooden_crate_01',.4),(-46.6,-55.8,'wooden_crate_02',1.3),(47.2,-52.6,'wooden_crate_02',.6),(16.,-57.0,'wooden_crate_01',.1)):ogg(t,[x,QY,z],ry=r,s=1.15,come='cassa1' if t.endswith('1') else 'cassa2',c=G*1.4)
    # cumuli contro la prima fila e scalinata verso la chiesa
    P=STR[2];n=len(P)-1;[mucchioneve(P[i][0]+s*2.2,P[i][2],nz(1.3,.9),nz(.8,.5),P[i][1]-.1) for i in range(0,n,2) for s in(-1,1)]
def tutto_mondo():
    global GR
    LH[:]=[-150.,0.,26.,0.];banchina();molo(0);molo(1);faro();CASE.append((-150,26,8))
    A=stradaN(STR[0]);stradaN(STR[1],3.8,False,False,99,3.);stradaN(STR[2],2.4,False,False,12,5.);portale();p=STR[0][-1];q=[200.,hh(200,42)+.5,42.];B_=ponteN([p[0],p[1]+.05,p[2]],q);V['strade']+=[[r2(v) for v in A[::2]]+[r2(v) for v in B_[1:]]]
    paese();rastrelliere();arredo();villaggioN(-430,-300,16);villaggioN(330,520,20);villaggioN(-900,-640,14,7,50)
    terreno();cascata();rupi();verdeN()
    for n,t,v in(('gozzo0','gozzo',0),('gozzo1','gozzo',1),('gozzo2','gozzo',2),('gozzo3','gozzo',3),('gozzo4','gozzo',4),('vela0','vela',0),('vela1','vela',1),('lampara0','lampara',0),('lampara1','lampara',1)):GR=n;barca(t,v,(0,0,0),0)
    for j in(1,2,3,5):
        for q in'vl':GR=f'masso{j}{q}';o=np.load(f'{OBJ}/masso{j}{q}.npz');r=1/float(np.abs(o['P'][:,[0,2]]).max());ogg(f'masso{j}{q}',(np.array([-(o['P'][:,0].max()+o['P'][:,0].min())/2,-(o['P'][:,1].max()+o['P'][:,1].min())/2,-(o['P'][:,2].max()+o['P'][:,2].min())/2])*r).tolist(),s=r,come=f'masso{j}')
    GR='porto';dopo_nord()
def verdeN():  # abeti a gruppi nei valloni riparati, betulle fra le case, arbusti gelati ed erica sui sassi, ciuffi secchi dal bordo delle strade
    G_=np.random.default_rng(41);C=np.array([c[:3] for c in CASE],float);cel={}
    def libero(x,z,r):return bool(np.all(np.hypot(C[:,0]-x,C[:,1]-z)>C[:,2]*.92+r))
    def vicino(x,z,r):
        i,j=int(x//5),int(z//5);n=int(r//5)+1
        return any((a-x)**2+(b-z)**2<r*r for p in range(i-n,i+n+1) for q in range(j-n,j+n+1) for a,b in cel.get((p,q),()))
    def metti(x,z,t,h,r):
        if vicino(x,z,r):return 0
        cel.setdefault((int(x//5),int(z//5)),[]).append((x,z));ALB.append([x,hh(x,z)-.06-h*.02,z,h/AL[t][2],AL[t][0]]);return 1
    n=dict(a=0,b=0,c=0,d=0);M=26000;X=G_.uniform(-430,430,M);X=np.where(G_.random(M)<.62,X*.42,X);Z=coast(X)-4-G_.random(M)**1.35*330;Y=H(X,Z);g=2.;sl=np.hypot(H(X+g,Z)-H(X-g,Z),H(X,Z+g)-H(X,Z-g))/(2*g);bo=fbm(X*.017+4,Z*.017+2,3);br=fbm(X*.05+9,Z*.05,2);u=G_.random(M);w=G_.random(M)
    for i in range(M):
        x,z,y,s=float(X[i]),float(Z[i]),float(Y[i]),float(sl[i])
        if y<1.9 or y>125 or s>1.25 or (abs(x)<79 and z>-81):continue
        q=u[i]
        if q<.13 and bo[i]>.52 and y<95 and n['a']<330:
            if libero(x,z,2.2):k=w[i];n['a']+=metti(x,z,*(('abete',4.5+6.5*k,2.6) if k<.4 else ('abete2',4.+5.5*k,2.3) if k<.8 else ('abetino',1.8+2.*k,1.4)))
        elif q<.34 and br[i]>.45 and y<80 and n['b']<420:
            if libero(x,z,1.4):k=w[i];n['b']+=metti(x,z,*(('betulla',4.2+4.2*k,2.4) if k<.6 else ('betulla2',2.8+2.6*k,2.)))
        elif q<.60 and n['c']<900:
            if libero(x,z,.6):k=w[i];n['c']+=metti(x,z,*(('salice',1.1+1.5*k,1.3) if k<.5 else ('betnana',.6+.8*k,1.) if k<.8 else ('pinetto',.8+1.4*k,1.2)))
        elif n['d']<1500 and libero(x,z,.2) and s<.9:k=w[i];n['d']+=metti(x,z,*(('erica',.35+.4*k,.7) if k<.6 else ('ciuffo',.30+.35*k,.5)))
    for x,z,h in((-4.5,-124,8.5),(24.5,-126,9.5),(25.5,-134,7.6),(-6.5,-140,8.),(-71,-114,7.),(-49,-113,8.4),(44,-114,7.8),(70,-133,8.6),(-90,-99,6.4),(16.4,-96.6,6.8),(-30.5,-97.,7.4)):ALB.append([x,hh(x,z)-.1,z,h/AL['abete'][2],AL['abete'][0]])
    for x,z,h in((-13.8,-86,6.2),(-45.4,-85.4,5.6),(30.4,-85.6,6.),(57.6,-85.,5.4),(-58.6,-86.,5.8)):ALB.append([x,hh(x,z)-.05,z,h/AL['betulla'][2],AL['betulla'][0]])
    print('verde',n)
def dopo_nord():  # consegna dei punti della gente
    global GR
    g=griglia_libera();O=g.pop('o');b=np.packbits(O.ravel());import base64;g['b']=base64.b64encode(b.tobytes()).decode();V['griglia']=g
    for n,f in(('vita_muletto',muletto),('vita_auto',lambda:auto(0,0,0,'#8c2a20',0.,False))):GR=n;f()
    GR='porto';f=V['fumo'];f.sort(key=lambda q:-q[2]);V['fumo']=f[:90];J=json.dumps(V,separators=(',',':'),ensure_ascii=False);open(os.path.join(os.path.dirname(os.path.abspath(OUT)),'vita_punti.json'),'w').write(J);print('vita:',{k:len(v) for k,v in V.items()},len(J)//1024,'KB','libere',int((~O).sum()),'celle')
    if os.environ.get('SOLO'):sys.exit(0)  # solo la geometria, per provare
