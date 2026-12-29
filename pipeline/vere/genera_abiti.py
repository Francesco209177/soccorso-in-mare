"""genera_abiti.py NOME[,NOME] : gli abiti su misura dei due corpi. Scrive vp_a_NOME_u.json, vp_a_NOME_d.json, vp_a_NOME_c.webp, vp_a_NOME_n.webp"""
from comune import *;from stoffa import *
from scipy.ndimage import distance_transform_edt as dist,zoom
import bpy;from mathutils import Vector;from mathutils.bvhtree import BVHTree
rng=np.random.default_rng(11);BIA,NOK='mindfront_shoes_biker_boots_male',None
def rumore(w,h,r,seme=1):q=sfo(np.random.default_rng(seme).random((h,w)).astype('f4'),r,mode='wrap');return (q-q.mean())/max(q.std(),1e-6)
# ── come si dipingono le stoffe: ricevono il pezzo e il suo riquadro, danno zone, chiaroscuro, rilievo, ruvidita'
ZON={'A':(1,0,0),'B':(0,1,0),'C':(0,0,1),'N':(0,0,0),'R':(1,1,1)}
def tessuto(z,r,p):
    x,y,w,h=r;f=p.get('foto') or z.mat[0].get('diffuseTexture');a=foto(f,w,h,p.get('src'));L=chiaro(a,p.get('med',.5),p.get('con',1.));Z=np.zeros((h,w,3),'f4')+np.array(ZON[p.get('zona','A')],'f4');n=z.mat[0].get('normalmapTexture');N=None
    if n and p.get('kn',1):b=foto(n,w,h,p.get('src'));N=np.stack([(b[...,0]-.5)*2,-(b[...,1]-.5)*2],2)*p.get('kn',1.)
    elif p.get('kf'):q=sfo(L,.8)-sfo(L,7);N=np.stack([-np.gradient(q,axis=1),-np.gradient(q,axis=0)],2)*p['kf']
    if p.get('grigi'):  # le parti senza colore della foto (metallo, suole, cuciture) restano grigie
        c=a[...,:3];s=c.max(2)-c.min(2);k=(s<p['grigi'])[...,None];Z=np.where(k,0,Z);g=c@np.array([.30,.59,.11],'f4');L=np.where(k[...,0],g,L)
    return Z,L,N,p.get('ru',.85)
def posizioni(z,V,N,r,p):
    """per ogni punto del riquadro: posizione e normale sul corpo a riposo"""
    x,y,w,h=r;s=p.get('src',(0,0,1,1));T,TU=tri(z.F),tri(z.FU);U=np.stack([(z.U[:,0]-s[0])/(s[2]-s[0])*w,((1-z.U[:,1])-s[1])/(s[3]-s[1])*h],1);iv=np.full(len(U),-1);iv[z.FU.ravel()]=z.F.ravel();X=np.concatenate([V,N],1)[np.maximum(iv,0)]
    O,M=raster(U,TU,X,w,h);a=np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1)/2;b=np.abs((U[TU[:,1],0]-U[TU[:,0],0])*(U[TU[:,2],1]-U[TU[:,0],1])-(U[TU[:,2],0]-U[TU[:,0],0])*(U[TU[:,1],1]-U[TU[:,0],1]))/2;return O,M,float(np.sqrt(b.sum()/a.sum()))
class Arti:
    """coordinate comode sul corpo: lungo le gambe e le braccia, in metri, uguali per uomo e donna"""
    def __init__(s,g,X):
        P=X[...,:3];ax=np.abs(P[...,0]);y=P[...,1];z=P[...,2];s.y=y;s.ax=ax;s.x=P[...,0];s.z=z;s.n=X[...,3:6];J=lambda k:np.array([abs(g[k+'S'][0]),g[k+'S'][1],g[k+'S'][2]]);s.J=J;H,K,A=J('cos'),J('gam'),J('pie');yy=[A[1],K[1],H[1]]
        cx=np.interp(y,yy,[A[0],K[0],H[0]]);cz=np.interp(y,yy,[A[2],K[2],H[2]]);s.an=np.arctan2(z-cz,ax-cx);s.rg=np.hypot(z-cz,ax-cx)   # 0 fuori, +90 davanti
        B,E,M=J('bra'),J('ava'),J('man');Q=np.stack([ax,y,z],-1)
        def lungo(a,b):d=(b-a)/np.linalg.norm(b-a);v=Q-a;t=v@d;o=np.array([1.,0,0]);o=o-d*(o@d);o/=np.linalg.norm(o);f=np.cross(d,o);f*=np.sign(f[2]) or 1;return t,np.arctan2(v@f,v@o),np.linalg.norm(b-a)
        s.t1,s.a1,s.l1=lungo(B,E);s.t2,s.a2,s.l2=lungo(E,M);s.ginocchio,s.caviglia,s.anca=K[1],A[1],H[1]
ret=lambda dx,dy,hx,hy,r:np.minimum(np.maximum(np.abs(dx)-hx+r,np.abs(dy)-hy+r),0)+np.hypot(np.maximum(np.abs(dx)-hx+r,0),np.maximum(np.abs(dy)-hy+r,0))-r   # distanza con segno da un rettangolo tondo, in metri
def scritta(t,w,h):
    from PIL import ImageFont
    im=Image.new('L',(w*2,h*2),0);d=ImageDraw.Draw(im);F=[x for x in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(x)];s=h*2
    while F:
        f=ImageFont.truetype(F[0],s);b=d.textbbox((0,0),t,font=f)
        if b[2]-b[0]<w*1.96 and b[3]-b[1]<h*1.8:break
        s-=2
    d.text((w-(b[0]+b[2])/2,h-(b[1]+b[3])/2),t,font=f,fill=255);return np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4')/255
def appoggia(im,u,v):  # legge un disegno nelle coordinate u v (0..1), zero fuori
    h,w=im.shape;k=(u>=0)&(u<1)&(v>=0)&(v<1);o=np.zeros(u.shape,'f4');o[k]=im[(v[k]*h).astype(int),(u[k]*w).astype(int)];return o
def dipingi_tuta(z,r,p,V,N,g,stagna=True):
    x,y,w,h=r;X,M,pm=posizioni(z,V,N,r,p);X,M2=spandi(X,M,8);q=Arti(g,X);s=p.get('src',(0,0,1,1));u_=(np.arange(w)+.5)/w*(s[2]-s[0])+s[0];v_=1-((np.arange(h)+.5)/h*(s[3]-s[1])+s[1]);u_,v_=np.meshgrid(u_,v_);man=(u_>.575)&(v_>.735)&(v_<.975);gam=(~man)&(u_>.425)&(u_<.92)&(v_<.725);lam=(u_>.935)&(v_<.66);coll=(v_>.715)&(v_<.86)&(u_<.36)&(u_>.10);cin=(v_>.855)&(v_<.905)&(u_<.47)
    P=dict(ago=.0011);Z=np.zeros((h,w,3),'f4');A=np.ones((h,w),bool);H=np.zeros((h,w),'f4');fine=rumore(w,h,.8,3);mez=rumore(w,h,5,4);lar=rumore(w,h,46,5);L=.5*(1+.030*fine+.014*mez+.018*lar)
    tr=(np.sin(np.arange(w)*2*np.pi/3.)[None]*np.sin(np.arange(h)*2*np.pi/3.)[:,None]).astype('f4');L=L+.018*tr;H=H+.00006*tr+.00008*fine
    yv=g['vita'][1]+(.055 if stagna else 9);busto=~(man|gam|lam);su=man|(busto&(q.y>yv+.05*np.clip((q.ax-.05)/.12,0,1)));zb=(~su) if stagna else np.zeros((h,w),bool);Z[...,0]=~zb;Z[...,1]=zb;R=np.full((h,w),.86 if not stagna else .74,'f4')
    def cuci(d,a,k=1.):  # doppia cucitura appena dentro il bordo d=0, a = ascissa lungo il bordo in metri
        nonlocal L,H
        for e in(.0032,.0078):m=(np.abs(d+e)<.00075)&(np.mod(a,.0042)<.0030);L=np.where(m,np.clip(L+.17*k,0,1),L);H=np.where(np.abs(d+e)<.0013,H-.00035,H)
    def pezza(d,zona,lu,alt=.0011,ru=.88,cu=1,a=None):
        nonlocal L,H,R,Z
        m=d<0;Z[m]=ZON[zona];L=np.where(m,lu*(1+.07*fine+.03*mez),L);H=H+alt*ss(.0012,-.0012,d);R=np.where(m,ru,R);L=np.where((d>=0)&(d<.0035),L*.80,L)
        if cu and a is not None:cuci(d,a,.9)
    def nastro(d,a):  # fascia rifrangente: d distanza dal centro, larga 26 mm
        nonlocal L,H,R,Z
        b=np.abs(d);m=b<.0165;Z[m]=ZON['N'];L=np.where(m,.20,L);k=b<.0125;Z[k]=ZON['R'];es=.5+.5*np.sin(a*2*np.pi/.0042)*np.sin(d*2*np.pi/.0042);L=np.where(k,.70+.12*es,L);H=H+.0006*ss(.0170,.0160,b);R=np.where(k,.34,np.where(m,.8,R))
    lg=q.rg*q.an
    if stagna:
        # filetto sul fianco delle gambe e sulla manica, bordo fra le due stoffe
        d=np.abs(q.an)*np.maximum(q.rg,.03)-.017;m=gam&(q.y<q.anca+.06);dd=np.where(m,d,9);Z[dd<0]=ZON['C'];L=np.where((dd>-.0)&(dd<.0028),.30*(1+.1*fine),L);H=H+.0007*ss(.001,-.001,dd);cuci(np.where(m,d+.0,9),q.y,.8)
        d=np.where(man,np.abs(np.where(q.t1<q.l1,q.a1,q.a2))*.055-.0085,9);Z[d<0]=ZON['C'];L=np.where((d>0)&(d<.0026),.32,L);H=H+.0006*ss(.001,-.001,d)
        d=np.where(busto,np.abs(q.y-(yv+.05*np.clip((q.ax-.05)/.12,0,1)))-.0045,9);Z[d<0]=ZON['C'];L=np.where((d>0)&(d<.0022),.30,L);H=H+.0009*ss(.001,-.001,d)
    # tasconi sulle cosce
    d=np.where(gam,ret((q.an-.42)*np.maximum(q.rg,.04),q.y-(q.anca-.155),.066,.088,.010),9);L=np.where(d<0,L*.95,L);H=H+.0017*ss(.0018,-.0030,d);L=np.where((d>0)&(d<.004),L*.72,L);cuci(d,lg+q.y);d2=np.where(gam,ret((q.an-.42)*np.maximum(q.rg,.04),q.y-(q.anca-.083),.069,.024,.006),9);L=np.where(d2<0,L*1.03,L);H=H+.0016*ss(.0016,-.0020,d2);L=np.where((d2>0)&(d2<.005)&(q.y<q.anca-.09),L*.66,L);cuci(d2,lg+q.y)
    if stagna:
        # rinforzi: ginocchia, gomiti, spalle, sedere; polsini e caviglie di neoprene
        k=q.ginocchio;pezza(np.where(gam,ret((q.an-1.50)*np.maximum(q.rg,.04),q.y-(k-.012),.075,.128,.030),9),'N',.225,.0016,.90,1,lg+q.y)
        for e in(-.055,-.018,.020,.058):b=np.where(gam&(np.abs((q.an-1.5)*np.maximum(q.rg,.04))<.062),np.abs(q.y-(k-.012)-e),9);H=H-.0011*ss(.0026,.0,b);L=np.where(b<.0022,L*.62,L)
        ta=np.where(q.t1<q.l1,q.t1-q.l1,q.t2);pezza(np.where(man,ret((np.mod(np.where(q.t1<q.l1,q.a1,q.a2)+1.55+np.pi,2*np.pi)-np.pi)*.052,ta-.005,.050,.090,.026),9),'N',.225,.0013,.9,1,ta)
        pezza(np.where(busto,np.where(q.n[...,1]>.35,ret(q.ax-.155,q.z+.005,.052,.070,.020),9),9),'N',.225,.0012,.9,1,q.z)
        pezza(np.where(gam&(q.z<g['cosS'][2]),ret(q.ax-.055,q.y-(q.anca+.005),.062,.075,.030),9),'N',.225,.0010,.9,1,q.y)
        for m,t in((man,q.l2-.030-q.t2),(gam,q.y-(q.caviglia+.050))):d=np.where(m,t,9);Z[d<0]=ZON['N'];L=np.where(d<0,.17*(1+.10*fine+.22*np.sin(t*2*np.pi/.0030)),L);H=np.where(d<0,H-.0006+.00018*np.sin(t*2*np.pi/.0030),H);R=np.where(d<0,.72,R)
        for t,a in((q.t1-q.l1*.60,q.a1*.055),(q.t2-q.l2*.56,q.a2*.045)):nastro(np.where(man,t,9),a)
        for t in(q.caviglia+.150,q.caviglia+.205):nastro(np.where(gam,q.y-t,9),lg)
    else:
        # carre' sulle spalle, colletto, patte e fianchi nella seconda tinta; nastri a polpacci e maniche; nome sulla schiena
        ysp=g['braS'][1];Z[(busto&(q.y>ysp-.045))|coll]=ZON['B'];d=np.where(busto,np.abs(q.y-(ysp-.045))-.0010,9);L=np.where(d<0,L*.55,L);H=H-.0008*ss(.0015,0,d);cuci(np.where(busto,-(q.y-(ysp-.045)),9),q.x)
        lato=busto&(((u_>.335)&(u_<.425)&(v_<.25))|((u_<.115)&(v_<.25)));Z[lato]=ZON['B']
        for t in(q.caviglia+.17,q.caviglia+.225):nastro(np.where(gam,q.y-t,9),lg)
        nastro(np.where(man,q.t1-q.l1*.62,9),q.a1*.055)
        die=busto&(q.n[...,2]<-.2);yb=ysp-.135;s1=scritta('SOCCORSO',900,170);t1=appoggia(s1,(.105-q.x)/.21,(yb+.0205-q.y)/.041)*die;s2=scritta('DEL CORVO',900,130);t2=appoggia(s2,(.066-q.x)/.132,(yb-.030+.0115-q.y)/.023)*die
        for t in(t1,t2):Z=np.where((t>.5)[...,None],0,Z);L=np.where(t>.5,.86*(1+.06*fine),L);H=H+.0004*t
    # toppa col corvo sulla spalla
    im=corvo(420);d=np.hypot(q.a1*.055,q.t1-.112)-.035;m=man&(d<0);t=appoggia(im,(q.a1*.055+.035)/.07,(q.t1-.112+.035)/.07);c=m&(t>.38)&(t<.66);Z[m]=0;Z[c]=ZON['C'];L=np.where(m,np.where(c,.5,np.clip(t,.12,.88))*(1+.10*fine),L);H=H+.0011*ss(.0012,-.0012,np.where(man,d,9));R=np.where(m,.85,R);L=np.where(man&(d>0)&(d<.003),L*.7,L)
    # la lampo davanti e i risvolti
    de=lam&(np.abs(q.x+.002)<.0042);la=lam&~de;Z[de]=ZON['N'];Z[la&(q.y>yv)|(la&(not stagna))]=ZON['A'];Z[la&(q.y<=yv)&bool(stagna)]=ZON['B'];L=np.where(la,.30,L);L=np.where(de,.045+.11*(np.mod(q.y,.0034)<.0016),L);H=np.where(de,.0005*(np.mod(q.y,.0034)<.0016),H);R=np.where(de,.5,R);d=np.where(busto|gam,q.ax-.0125,9)*np.where(q.n[...,2]>.2,1,9);L=np.where((d<0)&~lam,L*.86,L);cuci(np.where(q.n[...,2]>.2,np.where(busto|(gam&(q.y>q.anca-.03)),q.ax-.021,9),9),q.y,.8)
    # cuciture dove finiscono i pezzi di stoffa, usura: lembi piu' chiari, sporco verso il fondo
    e=dist(M)/pm;L=np.where(M&(e<.0022),L*.70,L);H=H-.0010*ss(.0030,.0,e);cuci(np.where(M,-e,9),q.y+q.x,.55);ba=ss(q.ginocchio-.05,q.caviglia,q.y)*gam;L=L*(1-.10*ba*np.clip(.6+.4*lar+.15*mez,0,1));us=gam*np.exp(-((q.y-q.ginocchio)/.10)**2)+man*np.exp(-(np.minimum(np.abs(q.t1-q.l1),np.abs(q.t2))/.05)**2);L=L*(1+.03*us*np.clip(mez,-1,1.5));L=np.clip(L,.03,.97)
    nx,ny=pendenze(sfo(H,.6),pm);return Z,L,np.stack([nx,ny],2)*.75,R
def dipingi_giacca(z,r,p,V,N,g):
    """giubbotto da soccorso: la stoffa del pacchetto, senza lo stemma vero che c'era sopra"""
    x,y,w,h=r;a=foto(z.mat[0]['diffuseTexture'],w,h);c=a[...,:3];ros=(c[...,0]>.5)&(c[...,1]<.35);u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);g_=c@np.array([.30,.59,.11],'f4');Z=np.zeros((h,w,3),'f4');Z[ros]=ZON['A'];L=np.where(ros,.5,g_);f=rumore(w,h,.9,7);b=rumore(w,h,9,8);L=np.where(ros,L*(1+.03*f+.015*b),L);R=np.where(ros,.72,.85)
    st=(u>.525)&(v>.100)&(v<.158);Z[st]=ZON['R'];L=np.where(st,.72+.2*(g_-.8),L);R=np.where(st,.33,R)
    q=(u>.565)&(v>.583);Z[q]=ZON['A'];L=np.where(q,.5*(1+.05*f),L);im=corvo(512);t=appoggia(im,(u-.606)/.350,(v-.604)/.350);m=t>.02;k=m&(t>.38)&(t<.66);Z[m]=0;Z[k]=ZON['C'];L=np.where(m,np.where(k,.5,np.clip(t,.12,.90)),L);grigio=(~ros)&(~st)&(~q)&(g_>.35);Z[grigio]=ZON['B'];L=np.where(grigio,.5*g_/max(np.median(g_[grigio]) if grigio.any() else .5,.05),L)
    return Z,L,None,R
def dipingi_muta(z,r,p,V,N,g):
    X,M,pm=posizioni(z,V,N,r,p);X,_=spandi(X,M,8);q=Arti(g,X);h,w=M.shape;f=rumore(w,h,.8,5);L=.5*(1+.05*f);L=np.where(M&(dist(M)/pm<.0018),L*.72,L);Z=np.zeros((h,w,3),'f4')+np.array(ZON['A'],'f4');H=np.zeros((h,w),'f4')
    # pannelli colorati sui fianchi e sulle spalle, ginocchia rinforzate, cuciture piatte: nessun marchio
    fi=(q.ax>.105)&(q.y<g['braS'][1]-.06)&(q.y>g['cosS'][1]-.02)&(np.abs(q.z-g['torace'][2])<.055);sp=(q.y>g['braS'][1]+.005)&(q.t1<.10);man_=q.t1>-.02;br=man_&(q.ax>.20)&(np.abs(np.where(q.t1<q.l1,q.a1,q.a2))<.42)
    for m in(fi&~(q.ax>.20),sp,br):Z[m]=ZON['B']
    d=ret((q.an-1.5)*np.maximum(q.rg,.04),q.y-(q.ginocchio-.01),.062,.095,.025);d=np.where(q.y<g['cosS'][1],d,9);Z[d<0]=ZON['N'];L=np.where(d<0,.20*(1+.08*f),L);H=H+.0010*ss(.001,-.001,d)
    bo=np.abs(np.gradient(Z[...,0],axis=0))+np.abs(np.gradient(Z[...,0],axis=1));bo=sfo((bo>0).astype('f4'),1.)*2;L=L*(1-.35*np.clip(bo,0,1));nx,ny=pendenze(sfo(H,.6),pm);return Z,np.clip(L,.04,.95),np.stack([nx,ny],2)*.7,.62
def dipingi_camicia(z,r,p,V,N,g):
    Z,L,N_,R=tessuto(z,r,dict(p,zona='A'));x,y,w,h=r;u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);t=(u>.60)&(u<.97)&(v>.09)&(v<.245);t|=(u>.825)&(v<.105);Z[t]=ZON['C'];s=.5+.5*np.sign(np.sin((u*w+v*h)*2*np.pi/34));L=np.where(t,.42+.16*s+.03*rumore(w,h,.8,4),L);return Z,L,N_,np.where(t,.5,.82)
def dipingi_calzoni(z,r,p,V,N,g):
    x,y,w,h=r;a=foto(z.mat[0]['diffuseTexture'],w,h);g_=a[...,:3]@np.array([.30,.59,.11],'f4');u,v=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h);Z=np.zeros((h,w,3),'f4');t=(g_>.25)&(v>.23);Z[t]=ZON['B'];f=rumore(w,h,.9,9);L=np.where(t,.5*(g_/.47)*(1+.04*f),g_);st=(u>.46)&(v>.05)&(v<.115);Z[st]=ZON['R'];L=np.where(st,.74,L);return Z,L,None,np.where(st,.33,.82)
def via_cursore(z,V,uv):  # la lampo del pacchetto ha un cursore di ottomila triangoli e i bottoni ai polsi: via
    u=z.U[z.FU].mean(1);k=(u[:,0]>.60)&(u[:,0]<.72)&(u[:,1]>.60)&(u[:,1]<.72);m=V[z.F].mean(1);piccolo=(k&(m[:,1]>1.2)&(np.abs(m[:,0])<.02))|((u[:,0]>.48)&(u[:,0]<.56)&(u[:,1]>.82)&(u[:,1]<.90));return piccolo
via_colletto=lambda z,V,uv:via_cursore(z,V,uv)|((lambda u:(u[:,0]>.10)&(u[:,0]<.36)&(u[:,1]>.715)&(u[:,1]<.86))(z.U[z.FU].mean(1)))
basso=lambda z,V,uv:V[z.F].mean(1)[:,1]>.215
STIV=dict(n=BIA,ru=.50,zona='N',kn=.8,foto=None,med=.27,con=.7)
def cerniera(V,z):  # sotto la cintura fra la lampo e i due lembi restava uno spiraglio: la striscia si allarga e passa dietro i lembi
    u=z.U[z.FU].mean(1);iv=np.unique(z.F[(u[:,0]>.935)&(u[:,1]<.66)]);V=V.copy();k=ss(1.09,1.03,V[iv,1]);x=V[iv,0];V[iv,0]=x+np.where(x<-.0025,-.013,.014)*k;V[iv,2]-=.0030*k
    # mezza striscia nel pacchetto guarda all'indietro, e da davanti non si vedeva: si gira
    f=np.where((u[:,0]>.935)&(u[:,1]<.66))[0];q=V[z.F[f]];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])+np.cross(q[:,2]-q[:,0],q[:,3]-q[:,0]);g_=f[n[:,2]<0];z.F,z.FU=z.F.copy(),z.FU.copy();z.F[g_]=z.F[g_][:,::-1];z.FU[g_]=z.FU[g_][:,::-1];return V
def dentro_stivali(V,N,c,g):  # il gambale stretto dentro lo stivale
    V=V.copy();ya=g['pieS'][1];y=V[:,1];k=ss(ya+.275,ya+.205,y)
    for q in(1,-1):
        s=(V[:,0]*q>0)&(y<ya+.32);A,K=g['pieS'],g['gamS'];t=(y-A[1])/(K[1]-A[1]);ax=q*(A[0]+(K[0]-A[0])*t);az=A[2]+(K[2]-A[2])*t;dx,dz=V[:,0]-ax,V[:,2]-az;r=np.hypot(dx,dz);rm=np.interp(y,[ya,ya+.08,ya+.18,ya+.30],[.036,.040,.050,.060]);f=np.where(r>rm,1-(1-rm/np.maximum(r,1e-6))*k,1);V[s,0]=(ax+dx*f)[s];V[s,2]=(az+dz*f)[s]
    return V
ABITI={
 'tuta':dict(foglio=(2048,1792),pezzi=[dict(n='elvs_male_coveralls_1',scala=1.18,gap=.0092,r=(0,0,1536,1792),dip=lambda *a:dipingi_tuta(*a,True),togli=via_colletto,mod=lambda V,z,c,g:dentro_stivali(cerniera(V,z),z,c,g)),dict(STIV,r=(1536,0,512,640)),dict(anello='collo',r=(1536,650,512,150)),dict(anello='polsi',r=(1536,810,512,110))]),
 'lavoro':dict(foglio=(2048,1792),pezzi=[dict(n='elvs_male_coveralls_1',scala=1.05,r=(0,0,1536,1792),dip=lambda *a:dipingi_tuta(*a,False),togli=via_cursore,mod=lambda V,z,c,g:cerniera(V,z)),dict(STIV,r=(1536,0,512,640),togli=basso)]),
 'medico':dict(foglio=(1536,1024),pezzi=[dict(n={'u':'elvs_emt_uniform_jacket_male','d':'elvs_emt_uniform_jacket_female'},scala=.70,r=(0,0,1024,1024),dip=dipingi_giacca),dict(n={'u':'elvs_emt_uniform_pants_male','d':'elvs_emt_uniform_pants_female'},scala=.82,r=(1024,0,512,512),dip=dipingi_calzoni),dict(STIV,r=(1024,512,512,512),togli=basso)]),
 'marinaio':dict(se='u',foglio=(1536,1024),pezzi=[dict(n='mindfront_knitted_sweater_02',r=(0,0,1024,1024),zona='A',con=.9,ru=.95,kn=1.2),dict(n='mindfront_male_trousers_1',r=(1024,0,512,620),zona='B',con=.75,ru=.9),dict(STIV,r=(1024,620,404,404),zona='C',con=.7,med=.5,togli=basso)]),
 'giacca':dict(se='u',foglio=(1536,1024),pezzi=[dict(n='elvs_hooded_sweat_jacket1',r=(0,0,1024,1024),zona='A',ru=.92),dict(n='punkduck_male_classic_jeans',r=(1024,0,512,620),zona='B',con=.8,ru=.9),dict(n='punkduck_comfortable_sneakers',r=(1024,620,404,404),zona='N',ru=.8)]),
 'viaggio':dict(se='u',foglio=(1536,1024),pezzi=[dict(n='mindfront_male_trousers_1',r=(1024,0,512,620),zona='B',con=.55,ru=.9),dict(n='elvs_male_shirt_tie_tucked1',r=(0,0,1024,1024),dip=dipingi_camicia),dict(n='mindfront_shoes_oxford_male',r=(1024,620,404,404),zona='N',ru=.35)]),
 'maglione':dict(se='d',foglio=(1536,1024),pezzi=[dict(n='mindfront_knitted_sweater_01',r=(0,0,1024,1024),zona='A',con=1.1,ru=.95,kn=1.2),dict(n='punkduck_female_tight_jeans',r=(1024,0,512,620),zona='B',con=.8,ru=.9),dict(n='punkduck_comfortable_sneakers',r=(1024,620,404,404),zona='N',ru=.8)]),
 'felpa':dict(se='d',foglio=(1536,1024),pezzi=[dict(n='elvs_hooded_sweat_jacket1',r=(0,0,1024,1024),zona='A',ru=.92),dict(n='mindfront_female_trousers_1',r=(1024,0,512,620),zona='B',con=.8,ru=.9),dict(n='punkduck_comfortable_sneakers',r=(1024,620,404,404),zona='N',ru=.8)]),
 'muta':dict(foglio=(1024,1152),pezzi=[dict(n='punkduck_wetsuit',r=(0,0,1024,1024),dip=dipingi_muta),dict(anello='calzari',r=(0,1026,1024,126))])}
def bvh(V,F):return BVHTree.FromPolygons(V.tolist(),tri(F).tolist())
def anello(c,k,g,VS):  # guarnizioni di neoprene al collo e ai polsi: la pelle spostata in fuori, con l'orlo
    R,VV=pelle_facce(c);NN=normali(VV,c.F);u=[];m=VV[c.F].mean(1)
    if k=='collo':
        y=m[:,1];a=g['testa'][1]-.052;zc=m[:,2];alto=a+(g['collo'][2]+.02-zc)*.30;q=((R=='collo')|(R=='testa'))&(y<alto)&(y>g['collo'][1]-.082)&(np.abs(m[:,0])<.152)
        sp=.0042
    elif k=='calzari':q=(c.W[c.F][:,:,[OSSA.index('pieS'),OSSA.index('pieD')]].sum(2).mean(1)>.5)|((m[:,1]<g['pieS'][1]+.05)&(m[:,1]>0));sp=.0050
    else:q=np.zeros(len(c.F),bool);sp=.0032;[q.__ior__((np.abs((m-g['man'+s])@nor(g['man'+s]-g['ava'+s])+.014)<.030)&(np.linalg.norm(m-g['man'+s],axis=1)<.075)) for s in'SD']
    F=c.F[q];iv,f=np.unique(F,return_inverse=True);F=f.reshape(-1,4);V=VV[iv]+NN[iv]*sp;W=c.W[iv];E={}
    for a in F:
        for i in range(4):e=tuple(sorted((a[i],a[(i+1)%4])));E[e]=E.get(e,0)+1
    bo=np.array([e for e,n in E.items() if n==1])  # gli orli rientrano fino alla pelle: si vede lo spessore
    n0=len(V);ob=np.unique(bo);idx=np.full(n0,-1);idx[ob]=np.arange(len(ob))+n0;V=np.concatenate([V,VV[iv][ob]-NN[iv][ob]*.002]);W=np.concatenate([W,W[ob]]);or_=[]
    for a in F:
        for i in range(4):
            x,y=a[i],a[(i+1)%4]
            if E[tuple(sorted((x,y)))]==1:or_.append([y,x,idx[x],idx[y]])
    F=np.concatenate([F,np.array(or_)]);cz=V[:,2].mean()
    if k=='calzari':
        E_=spigoli(F);V=media(V,E_,len(V),26,.9,ss(.10,.06,V[:,1])*ss(g['pieS'][2]+.02,g['pieS'][2]+.07,V[:,2]))+np.concatenate([NN[iv],NN[iv][ob]])*.0025  # niente dita: e' un calzare
    if k=='calzari':U=np.stack([np.where(V[:,0]>0,0,.5)+.48*np.clip((V[:,2]-V[:,2].min())/np.ptp(V[:,2]),0,1),np.clip(V[:,1]/.16,0,1)],1);z=Pezzo(V,F,U,F.copy(),W,'calzari');z.finito=1;V[:,1]=np.maximum(V[:,1],0);return z
    if k=='collo':U=np.stack([np.arctan2(V[:,0],V[:,2]-cz)/(2*np.pi)+.5,(V[:,1]-V[:,1].min())/np.ptp(V[:,1])],1)
    else:
        U=np.zeros((len(V),2))
        for s,o in(('S',0),('D',.5)):t=(V[:,0]>0)==(s=='S');d=nor(g['man'+s]-g['ava'+s]);v=V[t]-g['man'+s];o1=nor(np.array([0,0,1.])-d*d[2]);o2=np.cross(d,o1);U[t]=np.stack([(np.arctan2(v@o1,v@o2)/(2*np.pi)+.5)*.48+o,np.clip((v@d+.05)/.075,0,1)],1)
    # cucitura verticale dove l'angolo si richiude: i vertici a cavallo si sdoppiano
    FU=F.copy();U=list(map(list,U));dd={}
    for i,a in enumerate(F):
        us=[U[j][0]%.5 if k!='collo' else U[j][0] for j in a];la=.48 if k!='collo' else 1.
        if max(us)-min(us)>la*.5:
            for h_,j in enumerate(a):
                if us[h_]<la*.5:
                    if j not in dd:dd[j]=len(U);U.append([U[j][0]+la,U[j][1]])
                    FU[i,h_]=dd[j]
    U=np.array(U);U[:,0]=np.minimum(U[:,0],1.) if k=='collo' else U[:,0];z=Pezzo(V,F,np.clip(U,0,1),FU,W,'anello_'+k);z.finito=1;return z
def dipingi_anello(z,r,p,*a):
    x,y,w,h=r;f=rumore(w,h,.8,21);v=np.arange(h)[:,None]/h;co=np.sin(np.arange(w)*2*np.pi/4.2)[None]*np.ones((h,1));L=.17*(1+.12*f+.20*co*(p['anello']=='collo'));L=np.where((v<.10)|(v>.93),.10,L);H=np.zeros((h,w),'f4')+.00022*co;nx,ny=pendenze(H,1300.);return np.zeros((h,w,3),'f4'),L.astype('f4'),np.stack([nx,ny],2),.70
def fai(nome):
    A=ABITI[nome];SE=A.get('se','ud');W_,H_=A['foglio'];fo=Foglio(W_,H_)
    for se in SE:
        c=corpo(se);g=c.giunti();R,VS=pelle_facce(c);NS=normali(VS,c.F);kp=np.isin(R,['testa','collo','mani','avaS','avaD']);pelle=bvh(VS,c.F[kp]);Q=[]
        for p in A['pezzi']:
            if 'anello' in p:z=anello(c,p['anello'],g,VS);V=z.V
            else:
                n=p['n'][se] if isinstance(p['n'],dict) else p['n'];z=c.pezzo(n,scala=p.get('scala',1.));V=c.metri(c.riposo(z.V,z.W,z.F))
                if p.get('togli'):k=~p['togli'](z,V,None);z.F,z.FU=z.F[k],z.FU[k]
                if p.get('mod'):V=p['mod'](V,z,c,g)
            Q.append([p,z,V])
        # 1. la stoffa sta fuori dalla pelle che si vede (collo, polsi)
        for p,z,V in Q:
            if 'anello' in p:continue
            d=np.zeros(len(V));us=np.unique(z.F)
            for i in us:
                h=pelle.find_nearest(Vector(V[i]),.03)
                if h[0] is not None:s=(Vector(V[i])-h[0]).dot(h[1]);d[i]=max(0,min(.014,p.get('gap',.0036)-s)) if s>-.016 else 0
            E=spigoli(z.F);d=np.maximum(d,media(d,E,len(V),3));V+=normali(V,z.F)*d[:,None]
        # 2. ogni capo sta sotto quelli messi dopo di lui (giacca sopra i calzoni, calzoni sopra le scarpe): chi sta sotto rientra, e quello che non si vede mai si toglie
        ordine=[k for k in range(len(Q)) if 'anello' not in Q[k][0]]
        for a in ordine[1:]:
            pa,za,Va=Q[a]
            for b in ordine[:a]:
                pb,zb,Vb=Q[b]
                if nome=='tuta':continue
                B=bvh(Vb,zb.F);N=normali(Va,za.F);d=np.zeros(len(Va))
                for i in np.unique(za.F):
                    v,n=Vector(Va[i]),Vector(N[i]);h=B.ray_cast(v+n*.0005,-n,.035)
                    if h[0] is not None and h[1].dot(n)>.15:d[i]=h[3]+.004;continue
                    h=B.ray_cast(v,n,.004)
                    if h[0] is not None and h[1].dot(n)>.15:d[i]=.004-h[3]
                E=spigoli(za.F);d=np.maximum(d,media(d,E,len(Va),4,.8));Va-=N*d[:,None]
        tutti=[(bvh(V,z.F)) for p,z,V in Q];orig=[len(z.F) for _,z,_ in Q]
        for a,(p,z,V) in enumerate(Q):
            N=normali(V,z.F);cop=np.zeros(len(V),bool)
            for i in np.unique(z.F):
                v,n=Vector(V[i]),Vector(N[i])
                for b in range(len(Q)):
                    if b==a or cop[i]:continue
                    if nome=='tuta' and not((a==0 and b==1)):continue
                    if nome!='tuta' and b>a:continue
                    h=tutti[b].ray_cast(v+n*.0004,n,.05)
                    if h[0] is not None:cop[i]=True
            for _ in range(3 if len(V)>6000 else 2):cop[np.unique(z.F[(~cop)[z.F].any(1)])]=False
            k=~cop[z.F].all(1);z.F,z.FU=z.F[k],z.FU[k]
        print(nome,se,'facce',orig,'->',[len(z.F) for _,z,_ in Q],flush=True)
        # 3. il foglio, una volta sola: l'uomo e la donna hanno lo stesso
        if se==SE[0]:
            for p,z,V in Q:
                r=p['r'];N=normali(V,z.F);D=dipingi_anello(z,r,p) if 'anello' in p else p['dip'](z,r,p,V,N,g) if p.get('dip') else tessuto(z,r,p);fo.mette(r,*D)
        # 4. un'unica maglia, ombre di contatto, versioni leggere
        VV,NN,UU,WW,TT,o=[],[],[],[],[],0
        for p,z,V in Q:
            iv,iu,f=saldati(z.F,z.FU);N=normali(V,z.F);x,y,w,h=p['r'];s=p.get('src',(0,0,1,1));u=z.U[iu]%1.0001;UU.append(np.stack([(x+(u[:,0]-s[0])/(s[2]-s[0])*w)/W_,(y+((1-u[:,1])-s[1])/(s[3]-s[1])*h)/H_],1));VV.append(V[iv]);NN.append(N[iv]);WW.append(z.W[iv]);TT.append(tri(f)+o);o+=len(iv)
        VV,NN,UU,WW,TT=map(np.concatenate,(VV,NN,UU,WW,TT));bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=40;sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.13;sc.render.bake.target='VERTEX_COLORS';SU=lambda v:np.c_[v[:,0],-v[:,2],v[:,1]]
        def ogg(V,T):me=bpy.data.meshes.new('o');me.from_pydata(SU(V).tolist(),[],T.tolist());ob=bpy.data.objects.new('o',me);sc.collection.objects.link(ob);me.materials.append(bpy.data.materials.new('m'));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return ob
        ogg(VS,tri(c.F[kp]));ob=ogg(VV,TT);ob.data.color_attributes.new('ao','FLOAT_COLOR','POINT');bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.bake(type='AO');a=np.empty(len(VV)*4,'f4');ob.data.color_attributes['ao'].data.foreach_get('color',a);ao=a.reshape(-1,4)[:,0]
        _,inv=np.unique(VV.round(5),axis=0,return_inverse=True);inv=inv.ravel();nn=inv.max()+1;s=np.zeros(nn);q=np.zeros(nn);np.add.at(s,inv,ao);np.add.at(q,inv,1);v=s/q;s=v*2;q=np.full(nn,2.)
        for x,y in((0,1),(1,2),(2,0)):np.add.at(s,inv[TT[:,x]],v[inv[TT[:,y]]]);np.add.at(q,inv[TT[:,x]],1);np.add.at(s,inv[TT[:,y]],v[inv[TT[:,x]]]);np.add.at(q,inv[TT[:,y]],1)
        ao=(s/q)[inv];n=len(TT);l=leggere(TT,VV,NN,UU,((min(1.,9000/n),.02),(min(1.,3600/n),.03)),pesi=(.6,.6,.6,1.5,1.5));J=geometria(VV,NN,UU,WW,TT,ao=ao,leg=l,extra=dict(se=se,foglio=nome));scrivi(f'vp_a_{nome}_{se}',J);np.savez(f'{LAV}/abito_{nome}_{se}.npz',V=VV,N=NN,T=TT,U=UU);print('vertici',len(VV),'triangoli',n,[len(t) for t in l],flush=True)
    # fuori dai ritagli il foglio si riempie coi colori vicini
    fo.scrivi('vp_a_'+nome,webp,.5)
for n in filter(None,sys.argv[1].split(',')):fai(n)
