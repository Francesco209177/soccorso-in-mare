# forme comuni di armi, mulinelli e attrezzi: impugnature, viti, collarini, grilletti, bobine (gira nell'ambito di chi lo chiama)
def ob(rx,ry,n=16,e=1.):t=np.arange(n)/n*2*PI;return np.c_[sg_(np.cos(t),e)*rx,sg_(np.sin(t),e)*ry]
def lz(S,cap=(1,1)):return loft([np.c_[c[:,0]+ox,c[:,1]+oy,np.full(len(c),z_)] for c,ox,oy,z_ in S],None,cap)
def impugna(n,mat,y0=.030,incl=.30,L=.115,k=1.,mat2=None):
    S=[];t=np.linspace(0,1,9)
    for a in t:
        rx=.0150*k*(1+.10*math.sin(a*PI*3.2+.3)*(a>.12)-.12*(a>.93));ry=.0215*k*(1+.16*ss(.75,1,a)+.12*ss(.25,0,a)-.05*math.sin(a*PI*3)**2);c=ob(rx,ry,18,.85);S.append(np.c_[c[:,0],np.full(18,y0-L*a),c[:,1]-.012-incl*L*a])
    ar_(n,loft(S,None,(1,1)),mat,ang=50)
def grilletto(n,z=.040,y=.030,mat='plastica',mg='acciaio'):
    C=curva([(0,y,z-.028),(0,y-.030,z-.022),(0,y-.036,z+.006),(0,y-.026,z+.026),(0,y+.004,z+.032)],18);ar_(n,tubo(C,1.,10,sez=ob(.0058,.0026,10,.6),su=(1,0,0)),mat,ang=60);C=curva([(0,y+.004,z),(0,y-.010,z+.003),(0,y-.024,z-.004)],9);ar_(n,tubo(C,1.,8,sez=ob(.0036,.0022,8,.7),su=(1,0,0)),mg,ang=60)
def cil(n,z0,z1,r,mat,x_=0,y_=0,seg=18,sm=.0015,**k):ar_(n,tra(lathe([(r-sm,z0),(r,z0+sm),(r,z1-sm),(r-sm,z1)],seg),(x_,y_,0)),mat,ang=40,**k)
def mulinello(n,o,r,w,mat,matf='spugna'):
    M=((0,1,0),(0,0,1),(1,0,0));ar_(n,tra(lathe([(r*.30,-w*.5-.003),(r*.92,-w*.5-.003),(r,-w*.5),(r,-w*.40),(r*.66,-w*.36),(r*.60,-w*.30)],26,(1,0)),o,*M),mat,ang=35);ar_(n,tra(lathe([(r*.60,w*.30),(r*.66,w*.36),(r,w*.40),(r,w*.5),(r*.92,w*.5+.003),(r*.30,w*.5+.003)],26,(0,1)),o,*M),mat,ang=35)
    q=lathe([(r*.60,-w*.36),(r*.82,-w*.33),(r*.84,0),(r*.82,w*.33),(r*.60,w*.36)],26,(0,0));ar_(n,tra(q,o,*M),matf,ang=80);o=np.array(o,float)
    ar_(n,tra(scatola(.0045,r*.52,.0025,.002),o+[w*.5+.007,r*.30,0],(0,0,1),(0,1,0),(1,0,0)),'acciaio');ar_(n,tra(lathe([(.0045,0),(.0062,.002),(.0062,.016),(.004,.019)],12),o+[w*.5+.008,r*.74,0],(0,1,0),(0,0,1),(1,0,0)),'plastica')
    ar_(n,tra(lathe([(r*.16,0),(r*.16,.006),(r*.10,.009)],12),o+[w*.5+.003,0,0],(0,1,0),(0,0,1),(1,0,0)),'acciaio')
# ---------- pezzi ricorrenti
VX=((0,1,0),(0,0,1),(1,0,0));MX=((0,1,0),(0,0,1),(-1,0,0)) # asse del tornio verso +x e verso -x
def lato(s):return VX if s>0 else MX
def vite(n,o,s=1,r=.0036,mat='acciaio'): # vite a brugola su un fianco
    ar_(n,tra(lathe([(r,-.002),(r,.0006),(r*.82,.0012),(r*.52,.0012),(r*.46,.0002)],12,(0,1)),o,*lato(s)),mat,ang=35)
def vitesu(n,o,r=.003,mat='acciaio',g=1):ar_(n,tra(lathe([(r,-.002),(r,.0006),(r*.82,.0012),(r*.52,.0012),(r*.46,.0002)],12,(0,1)),o,(1,0,0),(0,0,-g),(0,g,0)),mat,ang=35)
def anelli(n,zz,r,sp,al,mat,x_=0,y_=0,seg=22): # collarini bombati attorno all'asse z
    for z_ in zz:ar_(n,tra(lathe([(r-.0004,-sp),(r+al*.7,-sp*.72),(r+al,0),(r+al*.7,sp*.72),(r-.0004,sp)],seg,(0,0)),(x_,y_,z_)),mat,ang=60)
def piastra(n,C,s,x0,sp,mat,sm=.0010): # sagoma (z,y) riportata su un fianco
    q=sagoma(np.array(C,float),sp,sm);ar_(n,tra(q,(s*x0,0,0),(0,0,1),(0,1,0),(s,0,0)),mat,ang=35)
def presa(n,mat,y0,incl,L,k=1.,zig='pinna',fondo='accento',ny=26,m=28): # impugnatura anatomica: solchi per le dita, rigonfio del palmo, pannelli zigrinati
    S=[];A=np.linspace(0,1,ny);f=np.arange(m)/m*2*PI
    for a in A:
        rx=.0150*k*(1+.13*math.exp(-((a-.42)/.26)**2)-.10*math.exp(-((a-.04)/.10)**2)+.10*ss(.86,1,a));ry=.0218*k*(1+.05*ss(.2,0,a)+.13*ss(.80,1,a))
        c=ob(rx,ry,m,.80);av=np.clip(np.sin(f),0,1)**.7;di=np.clip(-np.sin(f),0,1);g=sum(math.exp(-((a-q)/.085)**2) for q in(.22,.46,.70));c[:,1]+=av*(-.0036*g+.0020*(1-min(1,g)))*k-di*.0032*k*math.exp(-((a-.40)/.24)**2)+di*.0030*k*math.exp(-((a-.02)/.07)**2)
        S.append(np.c_[c[:,0],np.full(m,y0-L*a),c[:,1]-.012-incl*L*a])
    S=np.array(S);ar_(n,loft(S,None,(1,1)),mat,ang=50)
    if zig: # pannelli zigrinati sui due fianchi, in rilievo, col bordo a scalino
        for c0 in(0,m//2):
            I=[(c0+q)%m for q in range(-5,6)];R_=[i for i,a in enumerate(A) if .14<=a<=.84];P=S[R_][:,I];C0_=S[R_].mean(1)[:,None];d_=nor((P-C0_)*[1,0,1]);nu,nv=len(R_)-1,len(I)-1;e=np.full((nu+1,nv+1),.0013);e[0]=e[-1]=-.0006;e[:,0]=e[:,-1]=-.0006
            for q in range(nu+1):
                t=q/nu;w_=.52+.48*math.sin(PI*min(1,max(0,t*.94+.03)))**.6
                for h in range(nv+1):
                    if abs(h-nv/2)/(nv/2)>w_:e[q,h]=-.0006
            Q=P+d_*e[...,None];u=np.stack([np.cumsum(np.r_[0,[np.linalg.norm(P[0,b+1]-P[0,b]) for b in range(nv)]])[None].repeat(nu+1,0),-P[:,0,1][:,None].repeat(nv+1,1)],-1);F=griglia(nu,nv);q0=Q.reshape(-1,3);f0=F[len(F)//2];nn=np.cross(q0[f0[1]]-q0[f0[0]],q0[f0[2]]-q0[f0[0]]);F=F if nn@d_[nu//2,nv//2]>0 else [f_[::-1] for f_ in F];ar_(n,(q0,F,u.reshape(-1,2)),zig,ang=65)
    if fondo:
        b=S[-1].mean(0);T_=[]
        for g,h in((.98,-.0008),(1.07,.0),(1.10,.003),(1.08,.0062),(.96,.0080)):T_.append((S[-1]-b)*g+b-ar(0,h,incl*h))
        ar_(n,loft(T_,None,(1,1)),fondo,ang=45)
def ponte(n,z,y,mat,mg,l=.030,h=.036,due=0): # ponticello e grilletto (due=doppio)
    C=curva([(0,y+.002,z-l),(0,y-h*.55,z-l*1.02),(0,y-h*.92,z-l*.62),(0,y-h,z+.002),(0,y-h*.80,z+l*.72),(0,y-h*.30,z+l*1.04),(0,y+.004,z+l*1.10)],26);ar_(n,tubo(C,1.,10,sez=ob(.0062,.0021,10,.55),su=(1,0,0)),mat,ang=60)
    for q in((.0,.013) if due else (.004,)):
        C=curva([(0,y+.004,z+q-.004),(0,y-.007,z+q),(0,y-.016,z+q+.0008),(0,y-.0245,z+q-.0042),(0,y-.0275,z+q-.0088)],14);ar_(n,tubo(C,np.interp(np.arange(14),[0,9,13],[1.,1.,.72]),10,sez=ob(.0042,.0021,10,.75),su=(1,0,0)),mg,ang=60)
def mulinello(n,o,r,w,mat,matf='spugna',raggi_=5,manico='plastica',telaio='brunito'): # bobina con flange a razze, bordo zigrinato, filo avvolto, manovella e freno a stella
    o=np.array(o,float)
    for s in(1,-1):
        a=np.arange(60)/60*2*PI;z1=np.where(np.arange(60)%2==0,1.,.972);c=np.c_[np.cos(a),np.sin(a)]
        S=[np.c_[c*(r*.80),np.full(60,.0002)],np.c_[c*(r*.975*z1)[:,None],np.full(60,.0002)],np.c_[c*(r*1.0*z1)[:,None],np.full(60,.0012)],np.c_[c*(r*1.0*z1)[:,None],np.full(60,.0034)],np.c_[c*(r*.955),np.full(60,.0044)],np.c_[c*(r*.82),np.full(60,.0036)],np.c_[c*(r*.80),np.full(60,.0026)]]
        ar_(n,tra(loft(S,None,(0,0)),o+[s*w*.5,0,0],*lato(s)),mat,ang=32)
        ar_(n,tra(lathe([(r*.40,.0),(r*.40,.0036),(r*.33,.0050),(r*.20,.0056),(r*.12,.0056)],24,(0,1)),o+[s*w*.5,0,0],*lato(s)),mat,ang=35)
        for i in range(raggi_):
            a=i/raggi_*2*PI+.3;d_=ar(0,math.cos(a),math.sin(a));P=[o+[s*(w*.5+.0018),0,0]+d_*r*q for q in(.34,.5,.66,.83)];ar_(n,tubo(P,[1.35,1.0,1.0,1.5],8,sez=ob(.0036,.0015,8,.7),su=tuple(np.cross((1,0,0),d_))),mat,ang=50)
    q=lathe([(r*.28,-w*.5+.0002),(r*.74,-w*.5+.0002),(r*.79,-w*.36),(r*.81,-w*.12),(r*.80,w*.10),(r*.815,w*.28),(r*.75,w*.5-.0002),(r*.28,w*.5-.0002)],30,(0,0));ar_(n,tra(q,o,*VX),matf,ang=80)
    b=o+[w*.5+.0056,0,0];S=[]
    for h,g in((.0,.96),(.0012,1.),(.0040,1.),(.0052,.9)):a=np.arange(30)/30*2*PI;q=r*.30*g*(1+.16*np.cos(a*5));S.append(np.c_[np.cos(a)*q,np.sin(a)*q,np.full(30,h)])
    ar_(n,tra(loft(S,None,(0,1)),b,*VX),'accento' if mat!='accento' else 'acciaio',ang=40)
    d_=nor(ar(0,.80,-.60));e=np.cross((1,0,0),d_);P=[b+[.0060,0,0]-d_*r*.36,b+[.0062,0,0],b+[.0066,0,0]+d_*r*.45,b+[.0090,0,0]+d_*r*.86];ar_(n,tubo(P,[1.1,1.35,1.0,.9],10,sez=ob(.0046,.0016,10,.6),su=tuple(e)),'acciaio',ang=50);vite(n,b+[.0074,0,0],1,.0042)
    ar_(n,tra(lathe([(.0036,0),(.0066,.0015),(.0076,.006),(.0066,.012),(.0072,.017),(.0062,.0205),(.0030,.0218)],16),b+[.0100,0,0]+d_*r*.86,*VX),manico,ang=60)
    for s in(1,-1): # forcella che lo regge
        P=curva([o+[s*(w*.5+.0030),0,0],o+[s*(w*.5+.0044),r*.55,.002],o+[s*(w*.40),r*1.06,.002],o+[s*w*.12,r*1.20,.0]],10);ar_(n,tubo(P,np.interp(np.arange(10),[0,4,9],[1.2,1.,1.1]),10,sez=ob(.0062,.0018,10,.6),su=(0,0,1)),telaio,ang=50)
def tacche(n,z0,z1,k,hx,y,mat,h=.0016,lz_=.0016):
    for z_ in np.linspace(z0,z1,k):ar_(n,tra(scatola(hx,h,lz_,.0007),(0,y,z_)),mat)
def canna_(r,m=30,gola=.0042,al=.0032): # sezione tonda con due creste in cima che guidano l'asta
    f=np.arange(m)/m*2*PI+PI/2;d_=(f-PI/2+PI)%(2*PI)-PI;q=r+al*(np.exp(-((abs(d_)-gola/r*1.35)/.17)**2))-.0011*np.exp(-(d_/.13)**2);return np.c_[np.cos(f)*q,np.sin(f)*q]
