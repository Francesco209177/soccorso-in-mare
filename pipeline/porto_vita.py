"""La banchina che lavora: cantierino con la barca in secca, reti e nasse, bancarelle, gasolio, mezzi, biciclette, luminarie.
Gira nello stesso ambito di porto_crea.py dopo gli altri moduli. Quello che si muove (panni, tende, ombrelloni, bandierine, reti stese) qui non si disegna:
finisce in vita_punti.json, accanto a porto.json, insieme ai punti per fumo, porte, balconi, tavoli, strade, moli e alla griglia dove si cammina."""
_VD=os.path.dirname(os.path.abspath(globals().get('_f',__file__)));_VO=os.path.join(_VD,'obj_vita')
vr=np.random.default_rng(77);vz=lambda a=1.,b=0.:b+(a-b)*vr.random();vp=lambda l:l[int(vr.integers(len(l)))]
V={k:[] for k in('fumo','tele','tavoli','porte','balconi','finestre','fontane','strade','moli','sedili','lavoro','barche','insegne')}
VERN=244;NERO_=col('#15181a');CROMO=col('#c9ced0');GOMMA_=col('#191a1b');LEGNO=col('#8a6f50')
def verso():A=MX[-1];return math.atan2(-A[2,0],A[0,0])
def r2(q):return [round(float(x),2) for x in q]
@contextmanager
def _muto():  # fa girare una funzione senza tenerne la geometria (i numeri a caso degli altri restano gli stessi)
    global GRP
    g=GRP;GRP={}
    try:yield
    finally:GRP=g
@contextmanager
def _nuovi():  # raccoglie i vertici aggiunti dentro
    n={k:len(g['P']) for k,g in GRP.items()};r=[]
    yield r
    for k,g in GRP.items():r.extend(g['P'][n.get(k,0):])
def tela(tipo,p,w,h,ry=0.,q=0.,c1='#f1efe8',c2='#f1efe8',s=None):  # stoffa mossa dal vento: p = punto d'attacco nel riferimento corrente
    m=mondo(p);V['tele'].append([tipo,*r2(m),round(verso()+ry,3),round(w,2),round(h,2),round(q,2),c1,c2,int(vr.integers(256)) if s is None else s])
# ───────── funzioni degli altri, avvolte: si prende il punto e si lascia (o si toglie) il disegno
def _avvolgi(n,f):
    if n in globals():
        o=globals()[n]
        def g(*a,**k):return f(o,*a,**k)
        g.__name__=n;globals()[n]=g
def _fumo(o,*a,**k):
    with _nuovi() as r:v=o(*a,**k)
    if r:
        P=np.concatenate(r);t=P[:,1].max();q=P[P[:,1]>t-.25].mean(0)
        if q[2]>-190 and abs(q[0])<130:V['fumo'].append(r2([q[0],t,q[2]]))
    return v
_avvolgi('camino',_fumo);_avvolgi('comignolo',_fumo)
def _panni(o,x0,x1,y,z,*a,**k):
    m=mondo([(x0+x1)/2,y,z])
    if m[2]<-84 or abs(m[0])>76:return o(x0,x1,y,z,*a,**k)
    with _muto():o(x0,x1,y,z,*a,**k)
    rod([x0,y,z],[x1,y-.03,z],.007,c=col('#d9d6cc'),n=3);x=x0+vz(.22,.08)
    while x<x1-.3:
        t=vp('llmmcaam');w,h={'l':(vz(1.5,1.),vz(1.05,.8)),'m':(vz(.62,.5),vz(.66,.54)),'c':(vz(.42,.34),vz(.9,.68)),'a':(vz(.55,.38),vz(.8,.5))}[t]
        if x+w>x1-.04:
            if x1-x<.42:break
            t,w,h='a',min(vz(.5,.34),x1-x-.05),vz(.7,.45)
        c=vp(['#f1efe8','#efe8d8','#8fb0c9','#c9574a','#e6c469','#5b7f9b','#d9d9d4','#a4c0a0','#d98f86','#f4f2ec']);tela({'a':'l'}.get(t,t),[x+w/2,y-.015,z],w,h,0,0,c,vp([c,c,'#f1efe8','#3f6f96']));x+=w+vz(.14,.04)
_avvolgi('panni',_panni)
def _tenda(o,x0,x1,y,p,c1,c2='#efe9da',*a,**k):
    m=mondo([(x0+x1)/2,y,0])
    if m[2]<-72:return o(x0,x1,y,p,c1,c2,*a,**k)
    with _muto():o(x0,x1,y,p,c1,c2,*a,**k)
    tela('t',[(x0+x1)/2,y,.03],x1-x0,p*.36,0,p,c1 if isinstance(c1,str) else '#8c2f24',c2 if isinstance(c2,str) else '#efe9da')
    for x in(x0,x1):rod([x,y-p*.36,p],[x,y-.35-p*.2,.02],.014,c=col('#9aa0a0'),n=4)
_avvolgi('tenda',_tenda)
def ombrellone(x,z,y,c,r=1.45):
    rod([x,y,z],[x,y+2.56,z],.028,'assi',col('#c9b48e'),6);tubo([[x,y,z],[x,y+.07,z]],[.26,.24],'cemento',col('#8d8a84'),8,cap=True);tela('o',[x,y+2.6,z],r,.48,vz(.4),0,c,c if c[1]=='f' else '#efe9da')
def _tavoli(o,x,z,n,c,y=QY,ob=True,*a,**k):
    for i in range(n):
        X=x+i*2.6+vz(.15,-.15);Z=z+vz(.2,-.2);r=vz(6.28);tavolo(X,Z,r,y,c if ob else None)
def tavolo(X,Z,r,y=QY,c=None):  # tavolino con due sedie, stoviglie, ombrellone
    with fr(X,y,Z,ry=r):
        ogg('outdoor_table_chair_set_01',[0,0,0],sel={0:'sedia',1:'tavolo'});m=mondo([.0,0,0]);V['tavoli'].append([*r2(m),round(verso(),2)])
        for q in(-.12,.14):tubo([[q-.08,.72,.07+q*.5],[q-.08,.80,.07+q*.5]],[.022,.028],VERN,col('#dfe6e2'),6);disco([q-.06,.727,.07-q],.095,VERN,col('#eceae2'),10)
        tubo([[-.1,.72,.1],[-.1,.90,.1],[-.1,.95,.1],[-.1,1.0,.1]],[.036,.036,.014,.014],VERN,col('#2c4a2c'),7)
        # posti a sedere: guardano il tavolo
        for px,pz,v in((-.02,-.52,0.),(-.02,.60,math.pi)):q=mondo([px,0,pz]);V['sedili'].append([*r2(q),round(verso()+v,2),.42,'t'])
    if c:ombrellone(X+.0,Z+.0,y,c)
_avvolgi('tavoli',_tavoli)
def _balc(o,*a,**k):
    v=o(*a,**k)
    try:
        if len(a)>=4 and o.__code__.co_varnames[0]=='cx':cx,hw,y,p=a[0],a[1],a[2],k.get('p',a[4] if len(a)>4 else .95)
        else:cx,hw,y,p=(a[0]+a[1])/2,(a[1]-a[0])/2,a[2],k.get('p',a[3] if len(a)>3 else .95)
        m=mondo([cx,y,p])
        if m[2]>-74 and m[1]<QY+16:V['balconi'].append([*r2(m),round(verso(),2),round(hw,2),round(p,2)])
    except Exception:pass
    return v
_avvolgi('balcone',_balc);_avvolgi('balcone_',_balc)
def _fin(o,*a,**k):
    v=o(*a,**k)
    try:
        if o.__code__.co_varnames[0]=='x0':x,y,ok=(a[0]+a[1])/2,a[2],a[6]=='aperta' and a[3]-a[2]<1.8
        else:f=a[0];s=a[2] if len(a)>2 else k.get('stato');x,y,ok=f['cx'],f['c0'],s in('aperta','nuda') and f['d0']-f['c0']<1.9
        m=mondo([x,y,0])
        if ok and m[2]>-70 and QY+3<m[1]<QY+14:V['finestre'].append([*r2(m),round(verso(),2)])
    except Exception:pass
    return v
_avvolgi('finestra',_fin);_avvolgi('finestr',_fin)
def _port(o,*a,**k):
    v=o(*a,**k)
    try:
        x=a[0]['cx'] if isinstance(a[0],dict) else (a[0]+a[1])/2;m=mondo([x,0,.45])
        if m[2]>-66 and abs(m[1]-QY)<.6:V['porte'].append([*r2(m),round(verso(),2)])
    except Exception:pass
    return v
for _q in('porta','portone_','bottega_','negozio'):_avvolgi(_q,_port)
def _font(o,x,z,y=QY,*a,**k):
    with _nuovi() as r:v=o(x,z,y,*a,**k)
    P=np.concatenate(r) if r else np.array([[x,y+1.,z]]);m=mondo([x,y,z]);V['fontane'].append([*r2(m),round(float(P[:,1].max()-m[1]),2),round(float(np.abs(P[:,0]-m[0]).max()),2)]);return v
_avvolgi('fontana',_font)
_STR=[]
def _strada(o,xa,xb,d,*a,**k):_STR.append((xa,xb,d));return o(xa,xb,d,*a,**k)
_avvolgi('strada',_strada)
# ───────── aiuti di forma
def anello(w,h,yc,z,p=4.,n=20,sotto=None):  # sezione a rettangolo stondato
    a=np.arange(n)/n*2*np.pi+np.pi/n;c,s=np.cos(a),np.sin(a);y=yc+h*np.sign(s)*np.abs(s)**(2/p);return np.stack([w*np.sign(c)*np.abs(c)**(2/p),y if sotto is None else np.maximum(y,sotto),0*a+z],1)
def pelle(S,m,c,t=1.,chiusa=True,tappi='',dentro=False,x=0.):  # superficie liscia per anelli
    S=np.asarray(S,float);k=len(S)
    if chiusa:S=np.concatenate([S,S[:,:1]],1)
    n=S.shape[1];F=griglia(n-1,k-1);p=S.reshape(-1,3);f=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]);N=np.zeros_like(p);[np.add.at(N,F[:,i],f) for i in range(3)];N=N.reshape(k,n,3)
    if chiusa:s=N[:,0]+N[:,-1];N[:,0]=N[:,-1]=s
    ce=S.mean(1,keepdims=True);g=((S-ce)*N).sum()>0
    if dentro:g=not g
    lu=np.concatenate([np.zeros((k,1)),np.cumsum(np.linalg.norm(np.diff(S,axis=1),axis=2),1)],1);lv=np.concatenate([np.zeros((1,n)),np.cumsum(np.linalg.norm(np.diff(S,axis=0),axis=2),0)],0);U=np.stack([lu,lv],-1)/t
    c=np.asarray(c(S.reshape(-1,3)) if callable(c) else c,float);add(p,(N if g else -N).reshape(-1,3),U.reshape(-1,2),F if g else F[:,::-1],c,m,x)
    for e in tappi:
        i=0 if e=='a' else -1;q=S[i][:-1] if chiusa else S[i];o=q.mean(0);d=o-S[1 if e=='a' else -2].mean(0);T=np.array([[0,1+j,1+(j+1)%len(q)] for j in range(len(q))]);n_=np.cross(q[0]-o,q[1]-o);T=T if n_@d>0 else T[:,::-1];cc=c if c.ndim==1 else c[0 if e=='a' else -1];add(np.r_[o[None],q],d,np.r_[[[.5,.5]],(q[:,:2]-o[:2])/t+.5],T,cc,m,x)
def ruota(x,y,z,r,w,c=None,n=14):
    with fr(x,y,z):tubo([[-w/2,0,0],[-w*.3,0,0],[w*.3,0,0],[w/2,0,0]],[r*.90,r,r,r*.90],VERN,GOMMA_,n);[(tubo([[s*w*.5,0,0],[s*(w*.5+.004),0,0]],[r*.90,.02],VERN,GOMMA_*1.2,n),disco_x(s*(w*.5+.008),r*.56,c if c is not None else CROMO*.7,s,10)) for s in(-1,1)]
def disco_x(x,r,c,s,n=10):
    q=np.arange(n)/n*2*np.pi;P=np.r_[[[x,0,0]],np.stack([0*q+x,np.sin(q)*r,np.cos(q)*r],1)];F=np.array([[0,1+i,1+(i+1)%n] for i in range(n)]);g=np.cross(P[F[0,1]]-P[0],P[F[0,2]]-P[0])[0]*s>0;add(P,[s,0,0],[0,0],F if g else F[:,::-1],c,VERN)
def cart_(q,o,a,b,c=G*1.15,dop=False):  # riquadro del foglio dei cartelli: q=(x,y,w,h) in 1024esimi
    x,y,w,h=q;uv=((x+3)/1024,1-(y+h-3)/1024,(x+w-3)/1024,1-(y+3)/1024);pian(o,a,b,'cartelli',c,nu=1,nv=1,uv=uv)
    if dop:pian(np.array(o)+np.array(a),-np.array(a),b,'cartelli',c,nu=1,nv=1,uv=uv)
CRT=dict(gasolio=(0,0,1024,128),pesce=(0,128,1024,128),edicola=(0,256,512,128),noleggio=(512,256,512,128),m0=(0,384,256,384),m1=(256,384,256,384),m2=(512,384,256,384),m3=(768,384,256,384),menu=(0,768,256,256),g0=(256,768,128,128),g1=(384,768,128,128),g2=(256,896,128,128),g3=(384,896,128,128),divieto=(512,768,256,128),ge=(512,896,256,64),sp=(512,960,256,64),p0=(768,768,128,64),p1=(896,768,128,64),p2=(768,832,128,64),p3=(896,832,128,64),gelati=(768,896,256,128))
def pesci(i,o,a,b,c=G*1.25):x,y=(i%2)*.5,.5-(i//2)*.5;pian(o,a,b,'pesce_ghiaccio',c,nu=1,nv=1,uv=(x+.012,y+.012,x+.488,y+.488))
def bulbo(p,r=.045,c='#ffc070'):  # lampadina: otto facce
    p=np.array(p,float);d=np.array([[1,0,0],[0,0,1],[-1,0,0],[0,0,-1]])*r;t=p+[0,r,0];b=p-[0,r*1.3,0];P=np.r_[[t],p+d,[b]];F=[[0,1+(i+1)%4,1+i] for i in range(4)]+[[5,1+i,1+(i+1)%4] for i in range(4)];add(P,P-p,[0,0],F,col(c),LAMPA)
def filo(a,b,g,n=10,r=.01,c=NERO_):t=np.linspace(0,1,n+1)[:,None];P=np.array(a,float)*(1-t)+np.array(b,float)*t;P[:,1]-=(4*g*t*(1-t))[:,0];tubo(P,r,'ruggine',c,3);return P
def anellone(c,r,s,asse='y',n=12,m='assi',co=G,k=4,ry=0.):  # cerchio di tubo
    # anello a sezione tonda: la terna gira attorno all'asse, cosi' non ci sono punti in cui la direzione degenera
    a,b=np.meshgrid(np.linspace(0,2*np.pi,n+1),np.linspace(0,2*np.pi,k+1));a,b=a.ravel(),b.ravel();q=lambda A,H,B:{'y':np.stack([A,H,B],1),'z':np.stack([A,B,H],1),'x':np.stack([H,A,B],1)}[asse]
    N=q(np.cos(a)*np.cos(b),np.sin(b),np.sin(a)*np.cos(b));F=griglia(n,k);P=q(np.cos(a)*(r+s*np.cos(b)),s*np.sin(b),np.sin(a)*(r+s*np.cos(b)))
    f=F[0];F=F if np.dot(np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]),N[f[0]])>0 else F[:,::-1];add(P+np.array(c,float),N,np.stack([a*r/.5,b*.1],1),F,co,m)
# ───────── reti, nasse, cassette
def mucchio(x,z,c,w=2.,h=1.,d=1.3,ry=0,y=QY):  # reti ammucchiate: pieghe, cima col sughero sopra, bordo sfrangiato
    gr=w>1.;n,k=(34,11) if gr else (15,5);C=col(c);A=np.linspace(0,2*np.pi,n+1);s0=vz(50);P=[];Cc=[]
    def alt(X,Z):  # mucchi piu' piccoli fusi insieme, solcati dalle pieghe
        q=0*X
        for a,b,r,u in gob:q=np.maximum(q,u*np.clip(1-((X-a)**2+(Z-b)**2)/r**2,0,1)**.62)
        return q
    gob=[(0,0,1.,1.)]+[(math.cos(t)*vz(.62,.4),math.sin(t)*vz(.62,.4),vz(.62,.45),vz(.85,.5)) for t in np.arange(5)*1.256+vz(1)]
    for j in range(k+1):
        e=(j/k)**.85;R=e*(1+.10*np.sin(A*3+s0)+.07*np.sin(A*7+s0*2)*e);X,Z=np.cos(A)*R,-np.sin(A)*R;f=alt(X*.98,Z*.98);pg=np.sin(A*9+6*vn(X*2.3+s0,Z*2.3)+e*5)*.5+np.sin(X*17+Z*11+s0+4*vn(X*3.,Z*3.+s0))*.5;Y=f*h*(1+.07*pg*min(1,e*3))+.035*(e<1)*(1+pg);Y[-1]=Y[0]
        if j==k:Y=0*Y-.01
        P.append(np.stack([X*w*(1+.03*pg),Y,Z*d*(1+.03*pg)],1));P[-1][-1]=P[-1][0];Cc.append(C*(.74+.34*np.clip(pg*.5+.5,0,1)+.2*np.clip(f-.4,0,1))[:,None])
    with fr(x,y,z,ry=ry):
        S=np.array(P);Cc=np.array(Cc).reshape(-1,3);pelle(S[1:],'rete',Cc[n+1:],TS['rete']*.62,chiusa=False);T=S[1];add(np.r_[[S[0].mean(0)],T],[0,1,0],np.r_[[[0,0]],T[:,[0,2]]]/.87,[[0,1+i,2+i] for i in range(n)],C*.95,'rete')
        def sup(a,e):  # punto sulla superficie
            q=e**(1/.85)*k;j=min(int(q),k-1);i=(a%(2*np.pi))/(2*np.pi)*n;i0=int(i)%n;u,v=q-j,i-int(i);return (S[j,i0]*(1-u)+S[j+1,i0]*u)*(1-v)+(S[j,i0+1]*(1-u)+S[j+1,i0+1]*u)*v
        for g in range(3 if gr else 1):  # la lima dei sugheri gira sul mucchio
            m_=22 if gr else 9;a0=vz(6.28);R=[sup(a0+t*vz(1.1,.9)*(3.4-g*.7),.30+.5*t+.13*math.sin(t*9+g))+[0,.022,0] for t in np.linspace(0,1,m_)];tubo(R,.013,'assi',col('#d9c9a0'),3)
            for i in range(1,m_-1,2 if gr else 3):
                q,b=np.array(R[i]),np.array(R[i+1]);D=(b-q)/max(1e-6,np.linalg.norm(b-q))*.085;tubo([q-D,q-D*.6,q+D*.6,q+D],[.018,.05,.05,.018],VERN,col(('#cf6a2b','#d9d2bd','#c8a060')[g])*vz(1.1,.8),6)
        if gr:
            for i in range(2):a=vz(6.28);t=np.linspace(0,5.5,18);o=sup(a,.98)*[1.12,0,1.12];tubo(np.stack([o[0]+np.cos(t+a)*(.30-.02*t),.03+.012*t,o[2]+np.sin(t+a)*(.30-.02*t)],1),.018,'assi',col('#c8b083'),4)
def nassa(x,y,z,ry=0,s=1.,rz=0):  # telaio; la rete la stende vita.js
    with fr(x,y,z,ry=ry,rz=rz,s=s):
        c=col('#6b5a45');n=9;t=np.linspace(0,np.pi,n)
        for q in(-.42,0,.42):P=np.stack([np.cos(t)*.30,.04+np.sin(t)*.44,0*t+q],1);[rod(P[i],P[(i+1)%n],.013,c=c,n=3) for i in range(n)]
        for a in(0,.8,1.57,2.34,math.pi):rod([math.cos(a)*.30,.04+math.sin(a)*.44,-.42],[math.cos(a)*.30,.04+math.sin(a)*.44,.42],.010,c=c,n=3)
        box([0,.02,0],[.64,.035,.9],'assi',LEGNO,f='xXYzZ');tela('n',[0,.04,0],.30*s,.44*s,0,.42*s,vp(['#3f7f6a','#2f6d99','#c46a34','#7c8a86']),'#000000')
def bancale(x,y,z,ry=0,c=None):
    c=(LEGNO if c is None else c)*vz(1.15,.85)
    with fr(x,y,z,ry=ry):
        for q in(-.42,0,.42):box([0,.055,q],[1.2,.09,.09],'assi',c*.8,f='xXzZ')
        for q in np.linspace(-.54,.54,6):box([q,.115,0],[.11,.022,.92],'assi',c*vz(1.1,.9),f='xXYzZ')
    return y+.127
def cassa_p(x,y,z,ry,t=None,c=None):  # cassetta bassa di plastica: chiusa (sotto le altre) o col pesce sul ghiaccio
    c=col(c or vp(['#e6e8e4','#3f86b4','#e6e8e4','#d9dcd6','#cf6a2b','#4c8f5e']));w,h,d=.60,.20,.40
    with fr(x,y,z,ry=ry):
        for ax,(a,b) in enumerate(((w,d),(d,w),(w,d),(d,w))):
            with fr(0,0,0,ry=ax*math.pi/2):
                pian([-a/2+.012,.0,b/2-.02],[a-.024,0,0],[0,h,.02],'serranda',c,nu=1,nv=1,t=.55)
                if t is not None:pian([a/2-.02,h-.055,b/2-.03],[-a+.04,0,0],[0,.055,0],VERN,c*.7,nu=1,nv=1);pian([-a/2,h,b/2],[a,0,0],[0,0,-.03],VERN,c,nu=1,nv=1)
        if t is not None:pesci(t,[-w/2+.02,h-.045,d/2-.02],[w-.04,0,0],[0,0,-d+.04])
def pila(x,z,n,ry=0,y=QY,t=None):  # cassette una sull'altra: in cima il pesce
    for i in range(n):cassa_p(x+vz(.025,-.025),y+i*.196,z+vz(.025,-.025),ry+vz(.06,-.06),(int(vr.integers(4)) if t is None else t) if i==n-1 else None)
    return y+n*.196
def gavitello(p,r,c,n=8):
    with fr(*p,ry=vz(6),rx=vz(.5,-.5)):tubo([[0,-r,0],[0,-r*.72,0],[0,0,0],[0,r*.72,0],[0,r,0],[0,r*1.25,0]],[r*.05,r*.70,r,r*.70,r*.22,r*.16],VERN,col(c),n)
def cima(x,z,r=.42,g=3,y=QY,c='#c8b083'):
    t=np.linspace(0,6.283*g,13*g);R=r*(1-.10*t/6.283);tubo(np.stack([x+np.cos(t)*R,y+.035+.028*t/6.283,z+np.sin(t)*R],1),.030,'assi',col(c),4)
def ancora(x,z,ry=0,s=1.,rx=.0,y=QY):
    c=col('#4a4640')
    with fr(x,y,z,ry=ry,s=s,rx=rx):
        tubo([[0,.07,0],[0,.07,1.5]],[.05,.036],'ruggine',c,6);anellone([0,.08,1.62],.10,.02,'y',9,'ruggine',c);rod([-.62,.10,1.36],[.62,.10,1.36],.028,'ruggine',c,6);[sfera([q,.10,1.36],.055,'ruggine',c,6,4) for q in(-.62,.62)]
        t=np.linspace(-1.05,1.05,9);tubo(np.stack([np.sin(t)*.60,0*t+.07,.52-np.cos(t)*.58],1),[.02,.04,.05,.055,.06,.055,.05,.04,.02],'ruggine',c,6)
        for q in(-1,1):a=[q*.42,.10,.10];tri([q*.60,.10,.42],[q*.30,.19,.14],[q*.60,.12,.02],'ruggine',c);tri([q*.60,.10,.42],[q*.60,.12,.02],[q*.30,.19,.14],'ruggine',c)
def catena(P,passo=.13,s=.017,c='#5a4a3c'):  # anelli alternati lungo una linea
    P=np.array(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(L[-1]/passo)
    for i in range(n):
        q=np.array([np.interp((i+.5)*passo,L,P[:,j]) for j in range(3)]);b=np.array([np.interp((i+.9)*passo,L,P[:,j]) for j in range(3)]);D=(b-q);D/=np.linalg.norm(D);u=np.cross(D,[0,1,0]);u/=max(1e-6,np.linalg.norm(u));w=np.cross(D,u)
        if i%2:u=w
        t=np.linspace(0,2*np.pi,7);tubo(q+np.outer(np.cos(t)*passo*.72,D)+np.outer(np.sin(t)*passo*.40,u),s,'ruggine',col(c),3)
def cestino(x,z):
    c=col('#2c4a3c');rod([x,QY,z],[x,QY+1.05,z],.03,c=c,n=5);tubo([[x,QY+.42,z+.19],[x,QY+.88,z+.19]],[.14,.18],'serranda',c,9,t=.4);disco([x,QY+.80,z+.19],.16,VERN,NERO_,9);anellone([x,QY+.88,z+.19],.18,.012,'y',9,VERN,c,3)
PANCA=(1.42,.70,1.15)  # il modello e' alto e corto: qui torna una panchina a misura di persona
def panca(x,z,ry=0):
    with fr(x,QY,z,ry=ry,s=PANCA):ogg('painted_wooden_bench',[0,0,0],come='panchina',c=G*1.2)
    with fr(x,QY,z,ry=ry):[V['sedili'].append([*r2(mondo([q,0,.10])),round(verso(),2),.46,'p']) for q in(-.40,.38)]
def sedia(x,z,ry=0,s=1.,uso='s'):
    ogv('monobloc',[x,QY,z],ry=ry,s=s,c=G*1.5)
    with fr(x,QY,z,ry=ry):V['sedili'].append([*r2(mondo([0,0,.02])),round(verso(),2),.44,uso])
def ogv(tag,p,**k):  # oggetti che stanno in src/obj_vita
    if tag not in _ob:z=np.load(f'{_VO}/{tag}.npz');_ob[tag]={q:z[q] for q in z}
    ogg(tag,p,**k)
# ───────── mezzi
def bici(x,z,ry=0,c='#2f6d99',cesto=False,incl=.10,y=QY):
    c=col(c);N=NERO_
    with fr(x,y,z,ry=ry,rz=incl):
        R=.33;A,B=[0,R,-.52],[0,R,.52]
        for q in(A,B):
            anellone(q,R,.017,'x',14,VERN,GOMMA_,4);anellone(q,R-.022,.010,'x',12,VERN,CROMO*.8,3);tubo([[-.04,R,q[2]],[.04,R,q[2]]],.024,VERN,CROMO*.6,5)
            for i in range(5):a=i*math.pi/5+.2;rod([0,R+math.sin(a)*(R-.02),q[2]+math.cos(a)*(R-.02)],[0,R-math.sin(a)*(R-.02),q[2]-math.cos(a)*(R-.02)],.0035,VERN,CROMO*.7,3)
        M=[0,.28,-.06];S=[0,.80,-.20];H=[0,.86,.33];h=[0,.70,.37];k=dict(m=VERN,c=c,n=5)
        for a,b,r in((M,S,.017),(S,H,.016),(M,h,.018),(h,[0,.96,.30],.018),(S,A,.010),(M,A,.011),(h,B,.013)):rod(a,b,r,**k)
        rod(S,[0,.90,-.225],.013,VERN,CROMO,5);pelle([anello(w_,.028,.925,z_,3,8) for w_,z_ in((.02,-.02),(.045,-.12),(.09,-.26),(.085,-.32),(.03,-.35))],VERN,N*1.6,tappi='ab')
        tubo([[-.27,.98,.20],[-.24,1.0,.30],[0,1.01,.31],[.24,1.0,.30],[.27,.98,.20]],.012,VERN,CROMO,5);[rod([s*.275,.98,.205],[s*.27,.975,.11],.017,VERN,N*1.5,5) for s in(-1,1)]
        tubo([[-.045,.28,-.06],[-.05,.28,-.06]],.09,VERN,CROMO*.6,9);disco_x(-.052,.09,CROMO*.5,-1,9);[rod([s*.05,.28,-.06],[s*.05,.28-s*.16,-.02],.011,VERN,CROMO*.6,4) for s in(-1,1)];[box([s*.09,.28-s*.16,-.02],[.09,.02,.06],VERN,N) for s in(-1,1)]
        for q,a0,a1 in((A,.3,2.9),(B,.5,2.5)):t=np.linspace(a0,a1,7);tubo(np.stack([0*t,R+np.sin(t)*(R+.035),q[2]-np.cos(t)*(R+.035)],1),.018,VERN,c,3)
        if cesto:tubo([[0,.80,.52],[0,1.0,.54]],[.12,.17],'serranda',col('#a07a4a'),8,t=.3)
        rod([-.05,.28,-.10],[-.20,.0,-.16],.010,VERN,CROMO*.5,4)
def motorino(x=0,z=0,ry=0,c='#8fb5a8',incl=.0,y=QY,sella='#4a2f22'):  # scooter anni sessanta
    c=col(c);N=NERO_
    with fr(x,y,z,ry=ry,rz=incl):
        ruota(0,.215,-.52,.215,.09,CROMO*.8,12);ruota(0,.215,.66,.215,.09,CROMO*.8,12)
        pelle([anello(w,h,yc,q,2.6,14) for w,h,yc,q in((.03,.04,.50,-.84),(.09,.13,.49,-.78),(.135,.21,.50,-.62),(.145,.24,.50,-.42),(.13,.22,.50,-.22),(.12,.13,.42,-.08),(.13,.035,.30,.02))],VERN,c,tappi='a')
        for s in(-1,1):
            with fr(s*.145,.43,-.50):sfera([0,0,0],1.,VERN,c,10,7) if False else pelle([np.stack([s*w*np.abs(np.cos(a))**.8*np.sign(np.cos(a)),h*np.sin(a),0*a+q],1) for w,h,q in((.01,.01,-.30),(.06,.10,-.25),(.085,.155,-.08),(.085,.15,.08),(.055,.09,.22),(.01,.01,.27)) for a in [np.linspace(0,2*np.pi,11)[:-1]]],VERN,c)
        box([0,.27,.20],[.36,.035,.46],VERN,c);[box([s*.06,.293,.20],[.03,.012,.42],VERN,N) for s in(-1,1)]
        u=np.linspace(-1,1,7);S=[np.stack([u*w,0*u+yy,q-.10*u*u],1) for w,yy,q in((.20,.28,.44),(.235,.42,.50),(.245,.60,.515),(.225,.78,.50),(.16,.92,.47),(.09,.97,.45))];pelle(S,VERN,c,chiusa=False);pelle([q-[0,0,.012] for q in S],VERN,c*.85,chiusa=False,dentro=True)
        tubo([[0,.24,.665],[0,.55,.60],[0,.98,.46]],[.035,.045,.035],VERN,c,7);pelle([anello(w,h,yc,q,2.4,10,sotto=.26) for w,h,yc,q in((.03,.03,.36,.42),(.065,.10,.37,.50),(.075,.14,.36,.64),(.065,.11,.33,.80),(.02,.03,.29,.88))],VERN,c)
        tubo([[-.33,1.0,.36],[-.20,1.02,.43],[0,1.03,.46],[.20,1.02,.43],[.33,1.0,.36]],[.014,.02,.035,.02,.014],VERN,c,6);[rod([s*.33,1.0,.36],[s*.40,.985,.30],.02,VERN,N,6) for s in(-1,1)];pelle([anello(w,w,1.045,q,2,9) for w,q in((.045,.40),(.075,.47),(.075,.52),(.064,.53))],VERN,c);disco_z([0,1.045,.532],.062,col('#e9e6d6'),9)
        pelle([anello(w,h,yc,q,3,10) for w,h,yc,q in((.05,.02,.79,-.76),(.13,.045,.79,-.70),(.14,.05,.785,-.45),(.11,.045,.775,-.15),(.04,.02,.765,-.06))],VERN,col(sella),tappi='ab');box([0,.56,-.85],[.05,.05,.03],VERN,col('#b3261d'));cart_(CRT['sp'],[.09,.36,-.845],[-.18,0,0],[0,.10,.0]);[rod([s*.36,1.0,.40],[s*.40,1.20,.42],.006,VERN,CROMO,3) for s in(-1,)];sfera([-.40,1.22,.42],.045,VERN,CROMO*.8,6,4);rod([-.05,.26,-.1],[-.16,.0,-.02],.012,VERN,CROMO*.4,4)
def disco_z(p,r,c,n=9,m=VERN):q=np.arange(n)/n*2*np.pi;add(np.r_[[[0,0,0]],np.stack([np.cos(q)*r,np.sin(q)*r,0*q],1)]+np.array(p,float),[0,0,1],[0,0],[[0,1+i,1+(i+1)%n] for i in range(n)],c,m)
def vetri(P,c=None):  # quadrilateri scuri e lucidi
    for q in P:a,b,d,e=(np.array(k,float) for k in q);add([a,b,d,e],np.cross(b-a,e-a),[0,0],[[0,1,2],[0,2,3]],col('#1b2428') if c is None else c,VERN)
def furgone(x,z,ry=0,c='#e9e4d6',c2='#3c6f8f',aperto=True,y=QY,scritta=None):  # furgoncino col muso tondo, porte dietro aperte
    A,B=col(c),col(c2)
    with fr(x,y,z,ry=ry):
        f=lambda P:np.where(P[:,1:2]>1.02,A,B);Z=[(-1.95,.735,1.79,.40),(-1.90,.765,1.84,.36),(-1.1,.785,1.87,.34),(.7,.785,1.87,.34),(1.30,.78,1.84,.34),(1.52,.765,1.70,.34),(1.70,.755,1.36,.34),(1.83,.74,1.12,.35),(1.92,.70,.98,.40),(1.96,.60,.86,.46)]
        n=28;pelle([anello(w,(t-b)/2,(t+b)/2,q,6.5 if q<1.6 else 5,n) for q,w,t,b in Z],VERN,f,tappi='b' if aperto else 'ab')
        s_=lambda s,a:[p if s>0 else p for p in(a if s>0 else a[::-1])]
        for s in(-1,1):X=s*.789;vetri([s_(s,[[X,1.16,1.40],[X,1.16,.72],[X*.985,1.60,.72],[X*.985,1.60,1.22]])]);box([s*.786,1.02,-.1],[.012,.03,3.2],VERN,CROMO*.9);box([s*.787,.95,.60],[.012,.03,.12],VERN,CROMO);ruota(s*.70,.29,1.14,.29,.17,col('#e8e4d8'));ruota(s*.70,.29,-1.12,.29,.17,col('#e8e4d8'));[arco_scuro(s*.7885,.33,q,.35,s) for q in(1.14,-1.12)];sfera([s*.50,.74,1.885],.115,VERN,col('#efeee6'),10,6);box([s*.62,.52,1.93],[.14,.07,.03],VERN,col('#d9822b'));rod([s*.80,1.25,1.42],[s*.98,1.38,1.50],.008,VERN,CROMO,3);box([s*.99,1.36,1.50],[.10,.15,.03],VERN,CROMO*.5)
        q=lambda t:(1.80-.44*t,1.565+.185*t);y0,z0=1.70,1.535;y1,z1=1.33,1.725;[vetri([[[a,y1,z1],[b,y1,z1],[b*.97,y0,z0],[a*.97,y0,z0]]]) for a,b in((-.66,-.02),(.02,.66))]
        tubo([[-.76,.46,1.80],[-.60,.45,1.97],[0,.45,2.01],[.60,.45,1.97],[.76,.46,1.80]],.045,VERN,CROMO,6);cart_(CRT['ge'],[-.21,.52,1.985],[.42,0,0],[0,.10,-.005]);box([0,.36,-1.98],[1.4,.10,.08],VERN,CROMO)
        if scritta:[cart_(CRT[scritta],[s*.796,1.12,.45*s],[0,0,-1.9*s],[0,.38,0]) for s in(-1,1)]
        if aperto:
            pian([.70,.48,-1.93],[-1.40,0,0],[0,1.26,0],VERN,NERO_*.5,nu=1,nv=1) if False else None
            pelle([anello(.745,.68,1.12,q,6.5,16) for q in(-1.94,-.2)],VERN,A*.45,dentro=True);pian([-.72,.47,-1.94],[1.44,0,0],[0,0,1.7],'assi',LEGNO*.7,nu=1,nv=1) if False else quadr([-.72,.47,-1.93],[-.72,.47,-.2],[.72,.47,-.2],[.72,.47,-1.93],'assi',LEGNO*.8);pian([.72,.45,-.21],[-1.44,0,0],[0,1.35,0],VERN,A*.35,nu=1,nv=1)
            for i,(a,b) in enumerate(((-.38,-1.45),(.30,-1.45),(-.38,-.95),(.30,-.95))):pila(a,b,3-i%2,math.pi/2,.47)
            for s in(-1,1):
                with fr(s*.745,0,-1.93,ry=s*2.0):w_=.72;pan=[[0,.45,0],[-s*w_,.45,0],[-s*w_,1.74,0],[0,1.74,0]];vetri([pan,pan[::-1]],A);vetri([[[p[0]*.8-s*.07,1.22+(p[1]-.45)*.30,.006*k] for p in(pan if k*s<0 else pan[::-1])] for k in(-1,1)])
        else:vetri([[[a,1.25,-1.962],[b,1.25,-1.962],[b,1.62,-1.957],[a,1.62,-1.957]] for a,b in((.62,.05),(-.05,-.62))])
def arco_scuro(x,y,z,r,s,n=9):t=np.linspace(0,np.pi,n);P=np.r_[[[x,y-.05,z]],np.stack([0*t+x,y+np.sin(t)*r*.93,z+np.cos(t)*r],1)];F=np.array([[0,1+i,2+i] for i in range(n-1)]);g=np.cross(P[F[0,1]]-P[0],P[F[0,2]]-P[0])[0]*s>0;add(P,[s,0,0],[0,0],F if g else F[:,::-1],NERO_,VERN)
def auto(x=0,z=0,ry=0,c='#c9d2c4',y=QY,det=True):  # utilitaria tonda
    C=col(c)
    with fr(x,y,z,ry=ry):
        n=22 if det else 14;Z=[(-1.52,.50,.64,.36),(-1.46,.60,.74,.30),(-1.25,.655,.84,.26),(-.85,.67,.88,.24),(0,.675,.86,.22),(.75,.67,.84,.24),(1.15,.645,.76,.26),(1.40,.58,.66,.30),(1.50,.46,.56,.36)]
        pelle([anello(w,(t-b)/2,(t+b)/2,q,3.6,n) for q,w,t,b in Z],VERN,C,tappi='ab')
        K=[(-1.22,.40,.84),(-1.02,.56,1.10),(-.62,.60,1.30),(-.05,.60,1.335),(.32,.575,1.27),(.62,.55,1.06),(.86,.50,.82)]
        def cab(w,t,q,g=0.):a=np.linspace(0,np.pi,11);e=np.sign(np.cos(a))*np.abs(np.cos(a))**.5;s=np.abs(np.sin(a))**.5;return np.stack([e*(w+g)*(1-.10*s)+0*a,.80+(t+g-.80)*s,0*a+q],1)
        pelle([cab(w,t,q) for q,w,t in K],VERN,col('#1a2226'),chiusa=False);pelle([cab(w,t,q,.012)[3:8] for q,w,t in K[1:6]],VERN,C,chiusa=False)
        for q,w,t in(K[2],K[4],K[3]):P=cab(w,t,q,.008);[tubo(P[i],.024,VERN,C,4) for i in(slice(0,4),slice(7,11))]
        for s in(-1,1):
            for q in(.92,-.92):ruota(s*.57,.25,q,.25,.13,CROMO,12 if det else 8);arco_scuro(s*.678,.27,q,.30,s)
            sfera([s*.42,.60,1.405],.10,VERN,col('#f2f0e6'),9,5);sfera([s*.44,.56,-1.46],.05,VERN,col('#b3261d'),6,4);box([s*.679,.72,-.12],[.01,.02,.12],VERN,CROMO)
        for q,e in((1.50,1),(-1.53,-1)):tubo([[-.58,.40,q-e*.16],[-.42,.40,q],[.42,.40,q],[.58,.40,q-e*.16]],.028,VERN,CROMO,5)
        cart_(CRT['ge'],[-.18,.42,1.525],[.36,0,0],[0,.09,0]);cart_(CRT['ge'],[.18,.45,-1.55],[-.36,0,0],[0,.09,0])
def muletto():  # attorno all'origine, forche verso +z
    C=col('#d99a1c');N=NERO_
    pelle([anello(w,(t-b)/2,(t+b)/2,q,5,18) for q,w,t,b in((-1.0,.40,.86,.26),(-.95,.50,.96,.20),(-.55,.52,.98,.18),(-.30,.52,.94,.18),(-.28,.50,.50,.18),(.45,.50,.48,.18),(.50,.46,.44,.20))],VERN,C,tappi='ab')
    box([0,1.0,-.42],[.46,.09,.44],VERN,N*1.4);box([0,1.22,-.62],[.44,.40,.07],VERN,N*1.4,rx=-.15);rod([0,.48,.30],[0,1.02,.12],.02,VERN,N,5);anellone([0,1.03,.11],.17,.014,'y',10,VERN,N,4)
    for s in(-1,1):
        rod([s*.46,.92,-.82],[s*.44,2.05,-.62],.025,VERN,N,5);rod([s*.46,.45,.42],[s*.44,2.05,.22],.025,VERN,N,5);rod([s*.44,2.05,-.62],[s*.44,2.05,.22],.025,VERN,N,5);box([s*.27,1.12,.64],[.07,2.1,.12],VERN,N*1.6);box([s*.24,.10,1.22],[.11,.045,1.10],VERN,N*1.8);box([s*.24,.36,.72],[.11,.52,.05],VERN,N*1.8);ruota(s*.45,.25,.50,.25,.17,C*.9);ruota(s*.42,.20,-.72,.20,.14,C*.9);sfera([s*.36,.62,.52],.05,VERN,col('#efeee6'),6,4)
    [rod([-.44,2.06,q],[.44,2.06,q],.016,VERN,N,4) for q in np.linspace(-.62,.22,5)];[box([0,q,.64],[.5,.06,.08],VERN,N*1.6) for q in(.3,1.2,2.12)];rod([0,.2,.64],[0,1.9,.64],.035,VERN,CROMO*.6,6);sfera([.38,2.13,-.55],.06,LAMPA,col('#ff8a1c'),7,4)
    yb=bancale(0,.13,1.28,math.pi/2);[pila(a,1.28+b,3,0,yb) for a in(-.0,) for b in(-.24,.22)]
# ───────── pezzi grandi della banchina
def bancarella(x,z,ry,c1,t):  # t = quattro specie; telo sopra mosso dal vento
    with fr(x,QY,z,ry=ry):
        w=2.5;L_=LEGNO*1.1;[rod([s*w/2,0,q],[s*w/2,h,q],.028,'assi',L_,5) for s in(-1,1) for q,h in((-.55,2.45),(.62,2.16))];[rod([-w/2,h,q],[w/2,h,q],.022,'assi',L_,4) for q,h in((-.55,2.42),(.62,2.14))]
        ang=.20;box([0,.80,.10],[w-.1,.05,1.02],'assi',L_*.9,rx=ang);[rod([s*(w/2-.15),0,q],[s*(w/2-.15),.78+(.10-q)*ang,q],.03,'assi',L_,4) for s in(-1,1) for q in(-.3,.5)]
        with fr(0,.835,.10,rx=ang):
            for j,q in enumerate((-.26,.20)):
                for i in range(4):
                    k=t[(i//2+j*2)%4] if i%2==0 else t[(i//2+j*2)%4];cassa_p(-w/2+.36+i*.60,0,q,0,k,'#e6e8e4')
                    if i%2==0:p=CRT['p%d'%{0:0,1:1,2:2,3:0}[k]] if k!=2 else CRT['p%d'%(2+j)];cart_(p,[-w/2+.55+i*.60,.20,q+.22],[.26,0,0],[0,.13,-.02],G*1.2)
        pelle([np.stack([np.linspace(-w/2+.03,w/2-.03,17),0*np.arange(17)+yy,.63+.018*np.sin(np.arange(17)*2.1)*(1.4 if yy<.4 else .5)],1) for yy in(.74,.42,.10)],'tessuto',col(c1),chiusa=False)
        cart_(CRT['pesce'],[-1.05,2.18,.66],[2.1,0,0],[0,.27,.0]);tela('t',[0,2.52,-.72],w+.34,.36,0,1.62,c1,'#f1ece0')
        rod([.70,2.38,-.1],[.70,1.72,-.1],.006,c=CROMO,n=3);tubo([[.70,1.66,-.13],[.70,1.66,-.02]],.10,VERN,col('#dfe3e0'),12,cap=True);[rod([.70+a,1.60,-.1],[.70+a*1.6,1.36,-.1],.004,c=CROMO,n=3) for a in(-.08,.08)];tubo([[.70,1.33,-.1],[.70,1.36,-.1]],[.10,.17],VERN,CROMO*.8,10)
        for a in(-.7,.55):rod([a,2.4,.05],[a,2.12,.05],.005,n=3);bulbo([a,2.06,.05],.06)
        lampada([0,2.0,.25],.32);m=mondo([0,0,-.62]);V['lavoro'].append(['banco',*r2(m),round(verso(),2)]);q=mondo([0,0,1.35]);V['lavoro'].append(['cliente',*r2(q),round(verso()+math.pi,2)])
def bilancia(x,z,ry=0):  # basculla da pesce col quadrante
    with fr(x,QY,z,ry=ry):
        c=col('#3f5f6b');box([0,.09,.15],[.75,.10,.95],VERN,c);box([0,.15,.15],[.68,.02,.88],'serranda',CROMO*.8,f='Y');box([0,.70,-.40],[.12,1.1,.10],VERN,c);tubo([[0,1.42,-.44],[0,1.42,-.30]],.27,VERN,c,16,cap=True);disco_z([0,1.42,-.294],.235,col('#f1efe6'),16);[box([math.sin(a)*.20,1.42+math.cos(a)*.20,-.290],[.012,.045,.004],VERN,NERO_,rz=-a,f='Z') for a in np.arange(12)*math.pi/6];box([.05,1.47,-.286],[.012,.19,.004],VERN,col('#b3261d'),rz=-.6,f='Z')
        pila(0,.18,2,math.pi/2,.17)
def gasolio(x,z):  # pensilina, due colonnine, manichetta
    with fr(x,QY,z):
        B=col('#e4e6e2');box([0,.09,0],[4.4,.18,1.5],'cemento',col('#b9b5aa'),f='xXYzZ')
        for s in(-1,1):box([s*1.85,1.6,-.1],[.16,3.05,.16],VERN,B*.9);tubo([[s*2.05,.18,.62],[s*2.05,.95,.62]],.075,VERN,col('#e2b21c'),8,cap=True)
        box([0,3.24,.15],[5.0,.34,2.7],VERN,B);cart_(CRT['gasolio'],[-2.1,3.08,1.505],[4.2,0,0],[0,.33,0]);cart_(CRT['gasolio'],[2.1,3.08,-1.205],[-4.2,0,0],[0,.33,0]);[box([s*1.2,3.06,.15],[1.1,.02,.22],LAMPA,col('#ffe2b0'),f='y') for s in(-1,1)];lampada([-1.2,2.95,.3],.5);lampada([1.2,2.95,.3],.5)
        for q,c in((-.75,'#c23327'),(.65,'#1d5f8a')):
            c=col(c);pelle([anello(.31,.21,0,yy,5,16)[:,[0,2,1]]*[1,1,-1] for yy in(.18,.24,1.52,1.60)],VERN,c,tappi='b');a=lambda x0,y0,w,h,k,e=.214:pian([q+x0,y0,e],[w,0,0],[0,h,0],VERN,k,nu=1,nv=1)
            with fr(0,0,0):
                a(-.24,1.10,.48,.36,NERO_*2);a(-.19,1.27,.38,.13,col('#d8e6d0'),.218);a(-.19,1.13,.38,.09,col('#d8e6d0'),.218);a(-.22,.42,.44,.52,col('#eceae0'));box([q+.33,1.02,.02],[.05,.16,.10],VERN,NERO_)
                t=np.linspace(0,1,9);tubo(np.stack([q+.34+.10*np.sin(t*3.1),.98-1.5*t*(1-t)*1.6-.1*t,.05+.12*np.sin(t*3.1)],1),.018,VERN,GOMMA_,5)
        # manichetta srotolata verso il ciglio
        t=np.linspace(0,1,26);tubo(np.stack([1.75+.5*np.sin(t*5.2),.03+.0*t,.5+t*5.2],1),.028,VERN,GOMMA_*1.4,5);cima(x*0+2.6,1.6,.36,3,0.,'#1c1e20');box([-1.45,.62,.3],[.34,.5,.30],VERN,col('#b3261d'));cart_(CRT['divieto'],[1.95,1.2,.70],[.0001-.5,0,0],[0,.25,0],dop=True) if False else None
def chiosco(x,z,ry=0):  # edicola verde coi giornali fuori
    with fr(x,QY,z,ry=ry):
        c=col('#24553b');w,d,h=2.5,1.9,2.35
        box([0,.06,0],[w+.2,.12,d+.2],'cemento',col('#a9a498'),f='xXYzZ');box([0,h/2+.1,-d/2],[w,h,.07],VERN,c);[box([s*w/2,h/2+.1,0],[.07,h,d],VERN,c) for s in(-1,1)]
        box([0,.56,d/2],[w,.92,.07],VERN,c);box([0,1.04,d/2+.10],[w,.045,.40],'assi',LEGNO*1.2);box([0,h-.16,d/2],[w,.52,.07],VERN,c);[box([s*(w/2-.12),1.5,d/2],[.24,1.0,.07],VERN,c) for s in(-1,1)];pian([-w/2+.05,.14,-d/2+.05],[w-.1,0,0],[0,h,0],VERN,col('#6d6658'),nu=1,nv=1)
        for i in range(6):cart_(CRT['g%d'%(i%4)],[-w/2+.12+i*.38,1.18,-d/2+.06],[.34,0,0],[0,.46,0],G*1.05);cart_(CRT['g%d'%((i+2)%4)],[-w/2+.12+i*.38,1.68,-d/2+.06],[.34,0,0],[0,.46,0],G)
        pelle([np.array([[a,yy,b] for a,b in((-w/2-g,-d/2-g),(w/2+g,-d/2-g),(w/2+g,d/2+g),(-w/2-g,d/2+g)) for _ in(0,1)])[1:].tolist()+[[-w/2-g,yy,-d/2-g]] for yy,g in((h+.08,.30),(h+.20,.30),(h+.42,-.10),(h+.62,-.62))],VERN,c*.9,tappi='b');sfera([0,h+.70,0],.10,VERN,col('#c9a24a'),8,5)
        cart_(CRT['edicola'],[-.95,h-.36,d/2+.04],[1.9,0,0],[0,.42,0]);[cart_(CRT['edicola'],[s*(w/2+.04),h-.36,.75*s],[0,0,-1.5*s],[0,.38,0]) for s in(-1,1)]
        for i in range(5):cart_(CRT['g%d'%(i%4)],[-1.05+i*.43,1.068,d/2+.27],[.36,0,0],[0,0,-.30],G*1.1)
        for s in(-1,1):
            for j in range(3):
                for i in range(3):cart_(CRT['g%d'%((i+j+(s>0))%4)],[s*(w/2+.05),.50+j*.52,(.80-i*.52)*s],[0,0,-.44*s],[0,.46,0],G)
        for i in range(2):cart_(CRT['m%d'%(i*3)],[-1.12+i*1.62,.14,d/2+.045],[.62,0,0],[0,.86,0],G)
        bulbo([0,2.1,.2],.07);lampada([0,2.0,1.15],.55);m=mondo([0,0,.22]);V['lavoro'].append(['edicola',*r2(m),round(verso(),2)]);q=mondo([.3,0,1.9]);V['lavoro'].append(['cliente',*r2(q),round(verso()+math.pi,2)])
def bacheca(x,z,ry=0,q=('m0','m1','m2')):
    with fr(x,QY,z,ry=ry):
        n=len(q);w=n*.72+.12;[rod([s*w/2,0,0],[s*w/2,2.15,0],.035,c=col('#2c3a36'),n=6) for s in(-1,1)];box([0,1.42,0],[w,1.18,.05],'assi',LEGNO*.9);box([0,2.08,.06],[w+.2,.05,.34],VERN,col('#2c3a36'),rx=.25)
        for i,k in enumerate(q):cart_(CRT[k],[-w/2+.10+i*.72,.90,.03],[.64,0,0],[0,.98,0],G*1.05)
        cart_(CRT[q[0]],[w/2-.10,.90,-.03],[-.64,0,0],[0,.98,0],G*.95)
def lavagna(x,z,ry=0):
    ogv('lavagna',[x,QY,z],ry=ry,s=.80,c=G*1.4)
    with fr(x,QY,z,ry=ry,s=.80):cart_(CRT['menu'],[-.33,.38,.315],[.70,0,0],[0,.98,-.25],G*1.1)
def fioriera(x,z,s=1.25):ogg('planter_box_01',[x,QY,z],s=s,come='fioriera',c=G*1.3);[PIANTE.append([x+q,QY+.45,z,vz(1.,.7),vp(['oleandro','cespo'])]) for q in(-.35,.0,.35)]
def rete_stesa(x0,z0,x1,z1,c,h=2.2,n=3):  # pali e corda; la rete appesa la muove il vento
    a,b=np.array([x0,QY,z0]),np.array([x1,QY,z1]);L=np.linalg.norm(b-a);ry=math.atan2(-(z1-z0),x1-x0)
    for i in range(n+1):p=lerp(a,b,i/n);rod(p,p+[0,h+.12,0],.045,'assi',LEGNO*vz(1.1,.8),6)
    for i in range(n):
        p,q=lerp(a,b,i/n)+[0,h,0],lerp(a,b,(i+1)/n)+[0,h,0];tubo([p,(p+q)/2-[0,.10,0],q],.018,'assi',col('#c8b083'),4);m=(p+q)/2-[0,.05,0]
        with fr(*m):tela('r',[0,0,0],L/n*.96,h*vz(.88,.74),ry,0,c,vp([c,'#a86c34','#3d6f95']))
        for j in range(5):s=lerp(p,q,(j+.5)/5)-[0,.09,0];d=(q-p)/L*n*.07;tubo([s-d,s+d],.045,VERN,col('#cf6a2b')*vz(1.1,.8),6,cap=True)
def invaso(x,z,ry,v=0):  # barca da pesca in secca: selle, puntelli, trabattello, barattoli
    with fr(x,QY,z,ry=ry):
        L_=LEGNO*.95
        for q in(-2.6,0,2.6):
            box([0,.16,q],[2.9,.30,.30],'assi',L_);box([0,.42,q],[.42,.26,.30],'assi',L_*.9)
            for s in(-1,1):rod([s*1.30,.28,q],[s*(1.30-.10*abs(q)/2.6),1.34,q],.075,'assi',L_*1.1,6);rod([s*1.36,.30,q],[s*.72,.95,q],.05,'assi',L_,5);box([s*(1.12-.10*abs(q)/2.6),1.10,q],[.10,.34,.34],'assi',L_*.8,rz=s*.35)
    with fr(x,QY+.94,z,ry=ry):barca('lampara',v,(0,0,0),0)
def scivolo(x,z0=-56.,zw=-37.4):  # rotaie a filo di banchina, poi rampa di legno fin sott'acqua, col gozzo sul carrello e l'argano
    L_=LEGNO*.8;yw=-1.05;ze=QZ+.10;pe=math.atan2(QY-yw,abs(zw-ze))
    for s in(-1,1):box([x+s*.62,QY+.035,(z0+ze)/2],[.10,.07,ze-z0],'ruggine',col('#6a4a38'),sub=4,f='xXYz')
    at=lambda z:lerp(QY+.02,yw,(z-ze)/(zw-ze))
    for s in(-1,1):
        rod([x+s*.95,at(ze)-.14,ze],[x+s*.95,at(zw)-.14,zw],.12,'assi',L_,6);a,b=[x+s*.62,at(ze)+.06,ze],[x+s*.62,at(zw)+.06,zw];rod(a,b,.055,'ruggine',col('#6a4a38'),4)
        for z in(-43.8,-41.3,-38.9):tubo([[x+s*1.05,-3.,z],[x+s*1.05,at(z)+(.55 if s<0 else .1),z]],[.15,.13],'assi',L_*.8,7,cap=True)
    for z in np.arange(ze+.35,zw,.62):box([x,at(z)-.03,z],[2.3,.09,.24],'assi',L_*vz(1.15,.85),rx=pe)
    zc=-42.3;yc=at(zc)+.12
    with fr(x,yc,zc,rx=pe):
        for q in(-1.2,1.2):box([0,.12,q],[1.7,.12,.14],'assi',LEGNO);[ruota(s*.62,.08,q,.10,.07,None,8) for s in(-1,1)];[rod([s*.80,.14,q],[s*.92,.78,q],.04,'assi',LEGNO,5) for s in(-1,1)]
    V['barche'].append(['scivolo',*r2([x,yc+.50,zc]),0.,round(pe,3)])
    # argano in cima e cavo
    with fr(x,QY,z0-.9):
        c=col('#4a6a74')
        for s in(-1,1):box([s*.55,.42,0],[.08,.84,.62],VERN,c);disco_x(s*.60,.30,c*.8,s,12)
        tubo([[-.52,.62,0],[-.48,.62,0],[-.48,.62,0],[.48,.62,0],[.48,.62,0],[.52,.62,0]],[.30,.30,.17,.17,.30,.30],'ruggine',col('#7a6a58'),12);box([0,.06,0],[1.4,.12,.9],'cemento',col('#a9a498'));rod([.62,.62,0],[.86,.62,0],.02,VERN,c,5);rod([.86,.62,0],[.86,1.0,.12],.02,VERN,c,5);rod([0,.62,.17],[0,.10,3.5],.012,c=col('#8a8f90'),n=3)
    rod([x,QY+.10,z0+2.6],[x,QY+.09,ze],.012,c=col('#8a8f90'),n=3);rod([x,QY+.09,ze],[x,yc+.42,zc-2.1],.012,c=col('#8a8f90'),n=3)
def cavalletti(x,z,ry=0):  # asse su due cavalletti coi barattoli di vernice
    with fr(x,QY,z,ry=ry):
        L_=LEGNO*1.05
        for q in(-.75,.75):
            box([q,.72,0],[.08,.08,.7],'assi',L_)
            for s in(-1,1):rod([q,.70,s*.28],[q-.14,.0,s*.33],.025,'assi',L_,4);rod([q,.70,s*.28],[q+.14,.0,s*.33],.025,'assi',L_,4)
        box([0,.785,0],[2.1,.04,.42],'assi',L_*1.1)
        for q,c,h in((-.7,'#2f6f8f',.2),(-.35,'#e8e4d8',.16),(.1,'#b8452f',.2),(.55,'#2f7a63',.13)):tubo([[q,.805,.04],[q,.805+h,.04]],.085,VERN,CROMO*.8,9);disco([q,.80+h*.93,.04],.078,VERN,col(c),9);tubo([[q,.815,.04],[q,.80+h*.6,.04]],.088,VERN,col(c),9)
def pila_nasse(x,z,ry=0):
    for i,(a,b,q) in enumerate(((-.68,0,0),(0,0,0),(.68,0,0),(-.34,.46,0),(.34,.46,0),(.02,.92,0))):
        with fr(x,QY,z,ry=ry):nassa(a+vz(.04,-.04),b,q+vz(.05,-.05),vz(.12,-.12))
def argine(x,z):pass
# ───────── luminarie e bandierine
def festoni():
    X=[x for x in np.arange(-63,64,18.)];y=QY+3.30;z=QZ-2.7;TAV=['#c9352b','#f1ece0','#2f6d99','#e2b21c','#3d7a4a']
    for i in range(len(X)-1):
        a,b=[X[i]+.10,y,z],[X[i+1]-.10,y,z];P=filo(a,b,.72,16)
        for t in(np.arange(23)+.5)/23:q=lerp(np.array(a),np.array(b),t);q[1]-=4*.72*t*(1-t)+.07;bulbo(q,.05)
        LAMPS.append([(X[i]+X[i+1])/2,y-.75,z,.42]);LAMPS.append([X[i]+4.6,y-.6,z,.25]);LAMPS.append([X[i]+13.4,y-.6,z,.25])
    # bandierine a zig zag fra i lampioni e i pali verso le case
    pali=[(-36,-55.0),(-9,-55.2),(9.5,-52.9),(27,-54.6),(45,-55.0)]
    for x,z1 in pali:rod([x,QY,z1],[x,QY+4.3,z1],.05,'assi',col('#d9d6cc'),7);sfera([x,QY+4.34,z1],.08,VERN,col('#c9a24a'),7,5);tubo([[x,QY,z1],[x,QY+.35,z1]],.12,VERN,col('#2c3a36'),8)
    for x,z1 in pali:
        k=[a for a in X if abs(a-x)<13.6]
        for a in k:
            p,q=np.array([a,y+.12,z]),np.array([x,QY+4.2,z1]);L=np.linalg.norm(q-p);g=.05*L;filo(p,q,g,12,.007,col('#cfcabd'));n=int(L/.62);ry=math.atan2(-(q[2]-p[2]),q[0]-p[0])
            for i in range(1,n):t=i/n;m=lerp(p,q,t);m[1]-=4*g*t*(1-t);V['tele'].append(['p',*r2(m),round(ry,3),.34,.42,round(math.atan2(q[1]-p[1]-4*g*(1-2*t),L),2),TAV[i%5],TAV[i%5],i%256])
# ───────── tutto quello che c'era in attrezzi, rimesso per zone
def attrezzi():
    for x in np.arange(-63,64,18.):lampione(x,QZ-2.7,QY,1.)
    for a,b,h in(((-26,-53.),(-9,-53.),3.7),((-9,-53.),(5.6,-53.4),3.7)):
        P=filo([a[0],QY+h,a[1]],[b[0],QY+h,b[1]],.75,14,.012)
        for t in(np.arange(21)+.5)/21:bulbo([lerp(a[0],b[0],t),QY+h-3*t*(1-t)-.08,lerp(a[1],b[1],t)],.048)
        for t in(.2,.5,.8):LAMPS.append([lerp(a[0],b[0],t),QY+h-.75,a[1],.35])
    for x,z in((-26,-53.),(-9,-53.),(5.6,-53.4)):rod([x,QY,z],[x,QY+3.8,z],.045,'assi',col('#8a7a66'),6)
    # Z1 cantierino
    invaso(-65.6,-53.2,math.pi/2,0);scivolo(-73.4);cavalletti(-66.6,-50.3,.12);ogv('scala',[-62.8,QY,-51.0],ry=.5,s=1.15,c=G*1.7);cima(-60.4,-52.3)
    for x,z,c in((-64.2,-50.7,'#2f6f8f'),(-63.9,-50.45,'#b8452f'),(-68.6,-50.6,'#e8e4d8')):tubo([[x,QY,z],[x,QY+.24,z]],.13,VERN,CROMO*.7,10);disco([x,QY+.22,z],.122,VERN,col(c),10)
    V['lavoro']+=[['dipinge',-67.9,QY,-51.05,round(math.pi,2)],['aggiusta',-63.6,QY,-51.2,round(math.pi,2)]]
    # Z2 reti e nasse
    mucchio(-55.6,-51.6,'#2f7a63',1.9,.72,1.35,.4);mucchio(-51.6,-52.4,'#8a3b2c',1.35,.62,1.05,1.9);pila_nasse(-59.3,-50.9,.25);rete_stesa(-58.6,-56.6,-49.4,-56.9,'#2f7a63')
    for x,z,r in((-55.0,-49.75,math.pi),(-53.3,-50.1,-2.6),(-57.7,-50.9,1.9)):sedia(x,z,r,1.,'rete')
    cima(-48.2,-49.3);pila(-50.2,-50.6,3,.4);pila(-49.7,-51.2,2,.1)
    for x,z,r,c in((-52.6,-48.2,.13,'#cf4a2b'),(-52.2,-48.35,.15,'#e2b21c'),(-52.45,-48.6,.13,'#cf4a2b')):gavitello([x,QY+r,z],r,c)
    # Z3 scarico del pesce, bancarelle, mezzi
    y=bancale(-31.2,QY,-49.9,.05);[pila(-31.2+a,-49.9+b,n,r,y) for a,b,n,r in((-.3,-.22,5,0),(.32,-.22,4,.03),(-.3,.22,4,0),(.32,.22,6,-.03))]
    y=bancale(-29.4,QY,-50.2,-.08);[pila(-29.4+a,-50.2+b,n,r,y) for a,b,n,r in((-.3,-.2,3,0),(.32,.2,2,.02),(-.3,.24,3,0))]
    for i in range(3):bancale(-44.3,QY+i*.135,-50.6,vz(.08,-.08)+.3)
    bilancia(-34.6,-50.3,.15);ogg('hand_truck',[-36.3,QY,-50.9],ry=2.2,come='carrello',c=G*1.6);furgone(-39.4,-51.6,-1.38);V['lavoro']+=[['pesa',-34.4,QY,-49.1,round(math.pi+.15,2)]]
    for x,z,r,c,t in((-44.6,-55.6,.05,'#2f6d99',(0,1,2,3)),(-40.4,-55.9,-.04,'#b3402f',(3,0,1,2)),(-33.0,-55.8,.03,'#3d7a4a',(1,2,3,0))):bancarella(x,z,r,c,t)
    for x,z,n,r in((-42.5,-56.7,4,.2),(-38.2,-56.9,3,1.4),(-35.3,-56.8,5,.1),(-30.9,-56.6,3,.5)):pila(x,z,n,r)
    ape(-47.6,-58.2,1.3,'#7fa7a0');cestino(-36.9,-49.4)
    # Z4 passeggio davanti ai tavoli
    if sum(1 for t in V['tavoli'] if -27<t[0]<0)<5:tavoli(-24.6,-56.9,3,'#b3402f');tavoli(-13.6,-57.2,4,'#2f5f56')
    for x,z in((-23.6,-51.6),(-15.4,-51.6)):panca(x,z)
    cestino(-20.2,-51.6);lavagna(-18.6,-54.9,.3);lavagna(-1.4,-56.9,-.35);[fioriera(x,z) for x,z in((-27.2,-55.2),(-3.4,-54.8),(1.2,-57.4))]
    # Z5 davanti all'ormeggio: libero il ciglio, un mucchio e le cassette del giocatore
    mucchio(-7.4,-51.2,'#2f7a63',1.9,.66,1.15,.2);mucchio(8.2,-51.1,'#3d6f95',1.55,.60,1.05,2.6);y=bancale(4.6,QY,-50.6,.1);[pila(4.6+a,-50.6+b,n,r,y,t) for a,b,n,r,t in((-.3,-.2,3,0,0),(.32,-.2,2,.02,3),(-.3,.24,2,0,1),(.32,.22,4,0,2))]
    cima(2,-48.4);cima(-3.1,-48.3,.36);panca(1.2,-53.9);cestino(3.1,-53.9);chiosco(9.4,-56.4,.02)
    # Z6 gelateria, biciclette, motorini
    for x,r,c in((29.3,.16,'#5b8fa8'),(30.2,.10,'#b3402f'),(31.1,.2,'#e9e4d6')):motorino(x,-52.2,r+math.pi,c,.10)
    motorino(41.6,-56.4,-1.2,'#8fb5a8',.10)
    with fr(35.6,QY,-55.2):  # rastrelliera
        [rod([a,0,.0],[a,.75,.0],.022,c=col('#5a6468'),n=5) for a in np.linspace(-1.5,1.5,6)];rod([-1.5,.75,0],[1.5,.75,0],.022,c=col('#5a6468'),n=5);rod([-1.5,.06,0],[1.5,.06,0],.022,c=col('#5a6468'),n=5)
    for i,(a,c,k) in enumerate(((-1.2,'#2f6d99',0),(-.6,'#8a2f24',1),(.0,'#24473a',0),(.6,'#1c1f22',1),(1.2,'#d9a52c',0))):bici(35.6+a,-54.75,vz(.10,-.10),c,k,.05)
    bici(24.6,-52.7,1.45,'#6a8f74',True,.12);panca(37.8,-51.7);panca(23.0,-51.6);cestino(39.4,-51.7);bacheca(32.8,-56.6,.0,('m0','m1','m3'));bacheca(-28.9,-58.2,.1,('m2','m1','m0'));mucchio(43.4,-51.4,'#2f7a63',1.8,.7,1.2,.9);lavagna(26.9,-55.3,.2);[fioriera(x,z) for x,z in((28.2,-57.6),(39.8,-58.2),(-61.4,-58.6))]
    y=bancale(18.0,QY,-50.4,.1);[pila(18.+a,-50.4+b,n,r,y) for a,b,n,r in((-.3,-.2,3,0),(.32,.2,2,.02))]
    # Z7 gasolio e gru
    gasolio(55.4,-52.4)
    for x,z,t in((59.6,-53.4,'Barrel_01'),(60.3,-53.1,'Barrel_02'),(60.0,-52.5,'Barrel_02')):ogg(t,[x,QY,z],ry=vz(6),come={'Barrel_01':'fusto1','Barrel_02':'fusto2'}[t])
    x,z=63.4,-50.2;c=col('#d1a41e');tubo([[x,QY,z],[x,QY+.3,z],[x,QY+.31,z],[x,QY+4.8,z]],[.7,.7,.36,.30],VERN,c,14);J=[x-1.5,QY+7.4,z+5.6];rod([x,QY+4.4,z],J,.17,VERN,c,8);rod([x,QY+2.6,z],[x-.75,QY+5.9,z+2.8],.09,n=6);box([x+.55,QY+1.2,z],[.6,1.1,.7],VERN,col('#7d8789'));rod([x-.1,QY+4.9,z-.2],[J[0],J[1]+.12,J[2]],.02,c=col('#8a8f90'),n=4);tubo([[J[0]-.05,J[1]-.02,J[2]],[J[0]+.05,J[1]-.02,J[2]]],.20,VERN,NERO_,10,cap=True);V['barche'].append(['gru',*r2([J[0],J[1]-.15,J[2]]),0.,0.])
    furgone(49.6,-56.2,1.75,'#d8d2bf','#b3402f',False)
    # Z8 deposito: ancore, catene, gavitelli, reti ad asciugare
    ancora(69.0,-49.9,.7,1.05,.0);ancora(70.9,-50.5,-.9,.85);t=np.linspace(0,1,60);catena(np.stack([69.8+1.5*np.cos(t*11)*(1-.62*t),QY+.05+.22*t,-52.4+.85*np.sin(t*11)*(1-.62*t)],1),.15,.020)
    for i,(a,b,c_,r,q) in enumerate(((0,0,0,.24,'#cf4a2b'),(.50,0,.10,.26,'#e2b21c'),(.24,0,.48,.24,'#cf4a2b'),(-.32,0,.42,.22,'#e9e4d6'),(.22,.38,.20,.23,'#cf4a2b'),(.80,0,.52,.22,'#2f6d99'),(-.12,.36,.40,.18,'#e2b21c'))):gavitello([72.6+a,QY+r*.96+b,-51.6+c_],r,q)
    rete_stesa(66.2,-57.6,74.8,-57.0,'#3d6f95',2.3);mucchio(66.6,-52.6,'#a86c34',1.6,.66,1.1,.3);y=QY
    for i in range(5):y=bancale(72.4,y,-55.2,vz(.1,-.1))
    ogv('auto_telo',[-55.8,QY,-59.0],ry=1.60,s=.86,c=G*1.5) if False else None
    # salvagenti, cartelli, bidoni, casse sparse
    for x in(-54.,-19.,18.,49.):rod([x,QY,-48.4],[x,QY+1.75,-48.4],.05,c=col('#c9c4b6'),n=7);box([x,QY+1.35,-48.36],[.95,1.05,.05],'assi',col('#e8e4d8'));ogg('lifebuoy',[x,QY+1.38,-48.27],s=.95,come='salvagente',c=G*1.25)
    for x in(-45.6,27.6):rod([x,QY,-48.0],[x,QY+2.2,-48.0],.03,c=CROMO*.7,n=5);cart_(CRT['divieto'],[x-.36,QY+1.72,-47.965],[.72,0,0],[0,.36,0]);cart_(CRT['divieto'],[x+.36,QY+1.72,-48.035],[-.72,0,0],[0,.36,0])
    rod([20.9,QY,-48.6],[20.9,QY+2.3,-48.6],.035,c=CROMO*.7,n=5);cart_(CRT['noleggio'],[20.1,QY+1.7,-48.56],[1.6,0,0],[0,.42,0]);cart_(CRT['noleggio'],[21.7,QY+1.7,-48.64],[-1.6,0,0],[0,.42,0])
    for x,z in((-6.3,-58.4),(53,-58.6)):ogg('barile',[x-1.48,QY,z+1.56])
    for x,z in((39.9,-53.9),(-60.6,-55.6)):ogg('metal_trash_can',[x,QY,z],s=1.,come='bidone',sel=[0])
    for x,z,t,r in((-47.4,-52.4,'wooden_crate_01',.4),(-46.9,-51.6,'wooden_crate_02',1.3),(47.2,-51.6,'wooden_crate_02',.6),(47.9,-52.3,'wooden_crate_01',.1)):ogg(t,[x,QY,z],ry=r,s=1.15,come='cassa1' if t.endswith('1') else 'cassa2',c=G*1.4)
    for x,z in((33,-48.5),(-36,-48.4),(51.,-48.5)):cima(x,z)
    panca(60.6,-55.6);festoni()
def _molo_vita(mi):  # corsia per camminare e attrezzi sul lato del porto
    c=catmull(MOLE[mi],60);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];Lt=L[-1];s=-1 if mi==0 else 1
    def at(d,o):
        d=min(max(d,0),Lt);f=lambda q:np.array([np.interp(min(max(q,0),Lt),L,c[:,j]) for j in(0,1)]);q=f(d+.5)-f(d-.5);q/=np.linalg.norm(q);n=np.array([-q[1],q[0]]);p=f(d);n=n if np.linalg.norm(p+n*3)>np.linalg.norm(p-n*3) else -n;return p+n*o,math.atan2(-n[0],-n[1])
    for y_,o in((1.72,-3.39),(1.84,-3.03)):  # due gradini per salirci dalla banchina
        P=[at(d,o)[0] for d in(1.2,2.4,3.6,4.8)]
        for a,b in zip(P[:-1],P[1:]):e=np.linalg.norm(b-a);box([(a[0]+b[0])/2,(y_+QY)/2,(a[1]+b[1])/2],[.36,y_-QY,e+.02],'lastre',col('#b9b1a4')*.7,ry=math.atan2(b[0]-a[0],b[1]-a[1]),f='xXYzZ')
    V['moli'].append([[*r2(at(d,-1.0)[0])] for d in np.arange(1.5,Lt-4,4.)]+[[*r2(at(Lt-1.,-1.)[0])]])
    for d in np.arange(9,Lt-8,11.5):p,r=at(d,-2.62);tubo([[p[0],1.95,p[1]],[p[0],2.30,p[1]],[p[0],2.38,p[1]],[p[0],2.46,p[1]],[p[0],2.52,p[1]]],[.15,.13,.23,.24,.13],'ruggine',col('#343a3c'),10,cap=True)
    for k,d in enumerate(np.arange(20,Lt-14,23.)):
        p,r=at(d,.55)
        if k%4==0:
            with fr(p[0],1.96,p[1],ry=r,s=PANCA):ogg('painted_wooden_bench',[0,0,0],come='panchina',c=G*1.2)
            [V['sedili'].append([*r2([p[0]+math.cos(r)*q+math.sin(r)*.1,1.96,p[1]-math.sin(r)*q+math.cos(r)*.1]),round(r,2),.46,'m%d'%mi]) for q in(-.40,.38)]
        elif k%4==1:
            with fr(p[0],1.96,p[1],ry=r):[nassa(a,b,0,vz(.1,-.1)) for a,b in((-.36,0),(.36,0),(0,.46))]
        elif k%4==2:mucchio(p[0],p[1],vp(['#2f7a63','#a86c34']),1.15,.5,.42,r,1.96)
        else:pila(p[0],p[1],3,r,1.96);cima(p[0]+math.cos(r)*1.1,p[1]-math.sin(r)*1.1,.3,3,1.96)
# ───────── griglia dove si cammina e consegna dei punti
def _tri(x0,x1,y0,y1,z0,z1):  # triangoli dei gruppi disegnati nel porto dentro un parallelepipedo
    R=[]
    for k,g in GRP.items():
        if k not in('porto','minuto') or not g['n']:continue
        P=np.concatenate(g['P']);T=P[np.concatenate(g['I'])];lo,hi=T.min(1),T.max(1);q=(hi[:,0]>x0)&(lo[:,0]<x1)&(hi[:,2]>z0)&(lo[:,2]<z1)&(hi[:,1]>y0)&(lo[:,1]<y1);R.append(T[q])
    return np.concatenate(R) if R else np.zeros((0,3,3))
def griglia_libera(x0=-80.,x1=80.,z0=-63.,z1=-45.5,p=.5,m=.22):
    nx,nz=int((x1-x0)/p),int((z1-z0)/p);s=4;M=np.zeros((nz*s,nx*s),bool);T=_tri(x0,x1,QY+.14,QY+1.85,z0,z1)
    lato=np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1)
    for a in(.25,.6,1.5,4.,99.):
        b={.25:0,.6:.25,1.5:.6,4.:1.5,99.:4.}[a];t=T[(lato<=a)&(lato>b)]
        if not len(t):continue
        n=min(60,max(2,int(math.ceil(min(a,9.)/(p/s)))));u,v=np.meshgrid(np.arange(n+1)/n,np.arange(n+1)/n);k=u+v<=1.0001;u,v=u[k],v[k];Q=t[:,None,0]*(1-u-v)[None,:,None]+t[:,None,1]*u[None,:,None]+t[:,None,2]*v[None,:,None];Q=Q.reshape(-1,3);Q=Q[(Q[:,1]>QY+.14)&(Q[:,1]<QY+1.85)];i=((Q[:,0]-x0)/p*s).astype(int);j=((Q[:,2]-z0)/p*s).astype(int);o=(i>=0)&(i<nx*s)&(j>=0)&(j<nz*s);M[j[o],i[o]]=True
    k=int(math.ceil(m/(p/s)));D=M.copy()
    for a in range(-k,k+1):
        for b in range(-k,k+1):
            if a*a+b*b<=k*k+1:D|=np.roll(np.roll(M,a,0),b,1)
    O=D.reshape(nz,s,nx,s).any((1,3));zc=z0+(np.arange(nz)+.5)*p;O[zc>QZ-.45]=True
    return dict(x0=x0,z0=z0,p=p,nx=nx,nz=nz,o=O)
def _strade():  # mezzeria della strada costiera, con la quota vera dell'asfalto
    for xa,xb,d in _STR:
        n=max(4,round(abs(xb-xa)/6));X=np.linspace(xa,xb,n+1);Z=coast(X)-d;k=np.array([1,4,7,8,7,4,1])/32.;Z=np.convolve(np.pad(Z,3,'edge'),k,'valid');T=_tri(min(xa,xb)-6,max(xa,xb)+6,0.,99.,Z.min()-8,Z.max()+8);P=[]
        nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9);T=T[nn[:,1]>.8]
        for x,z in zip(X,Z):
            a,b,c=T[:,0],T[:,1],T[:,2];D=(b[:,2]-c[:,2])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,2]-c[:,2]);D=np.where(np.abs(D)<1e-9,1e-9,D);u=((b[:,2]-c[:,2])*(x-c[:,0])+(c[:,0]-b[:,0])*(z-c[:,2]))/D;v=((c[:,2]-a[:,2])*(x-c[:,0])+(a[:,0]-c[:,0])*(z-c[:,2]))/D;o=(u>=-.001)&(v>=-.001)&(u+v<=1.001);e=float(max(H(x,z),H(x,z-2))+.35);y=u*a[:,1]+v*b[:,1]+(1-u-v)*c[:,1];y=y[o&(np.abs(y-e)<4.5)];P.append(r2([x,y.max() if len(y) else e,z]))
        V['strade'].append(P)
def dopo_vita():
    global GR
    for mi in(0,1):_molo_vita(mi)
    g=griglia_libera();O=g.pop('o');b=np.packbits(O.ravel());import base64;g['b']=base64.b64encode(b.tobytes()).decode();V['griglia']=g;_strade()
    for n,f in(('vita_muletto',muletto),('vita_motorino',lambda:motorino(0,0,0,'#c9574a',0.,0.)),('vita_auto',lambda:auto(0,0,0,'#cfd6cf',0.,False)),('vita_ape',lambda:_ape0('#7fa7a0'))):GR=n;f()
    GR='porto'
    f=V['fumo'];f.sort(key=lambda q:-q[2]);V['fumo']=f[:90]
    J=json.dumps(V,separators=(',',':'),ensure_ascii=False);open(os.path.join(os.path.dirname(os.path.abspath(OUT)),'vita_punti.json'),'w').write(J)
    print('vita:',{k:len(v) for k,v in V.items()},len(J)//1024,'KB','libere',int((~O).sum()),'celle')
    im=np.where(O,40,230).astype('u1')
    try:
        from PIL import Image;Image.fromarray(im).resize((g['nx']*5,g['nz']*5),0).save(os.path.join(os.path.dirname(os.path.abspath(OUT)),'sc','griglia.png'))
    except Exception:pass
def _ape0(c):
    global QY
    q=QY;QY=0.
    try:ape(0,0,0,c)
    finally:QY=q
