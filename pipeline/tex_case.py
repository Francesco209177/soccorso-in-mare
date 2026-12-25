"""Fogli dipinti del paese ligure, disegnati qui: cornici finte attorno alle finestre, fasce e bugnati, ritagli (balaustre, ferri, fiori), risseu e creuza, cartelli e figure.
Gira in fondo a porto_tex.py, nello stesso ambito. Nei primi due fogli il secondo atlante tiene la sagoma della pittura (1 = tinta della cornice, 0 = tinta del muro); nei ritagli il contorno."""
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'case_fogli.py')).read(),globals())
_r=np.random.default_rng(77);_s=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def _rm(w,h,f,o=4,a=1.,sd=None):  # rumore morbido qualunque misura
    g_=np.random.default_rng(sd if sd is not None else int(_r.integers(1<<30)));r=np.zeros((h,w),'f4');k=1.;t=0
    for i in range(o):
        n=max(2,int(f*2**i));m=max(2,int(n*a*w/h));g=g_.random((n,m)).astype('f4');g=np.pad(g,((0,1),(0,1)),'wrap');r+=k*np.asarray(Image.fromarray(g).resize((w,h),Image.BICUBIC,box=(0,0,m,n)));t+=k;k*=.5
    return r/t
def _tela(wm,hm,pw,ph,S=4):W,H_=pw*S,ph*S;return (*np.meshgrid((np.arange(W)+.5)/W*wm,hm-(np.arange(H_)+.5)/H_*hm),wm/W,hm/H_)
def _ret(X,Y,x0,x1,y0,y1):return np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))
def _seg(X,Y,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=np.clip(((X-a[0])*dx+(Y-a[1])*dy)/(dx*dx+dy*dy+1e-12),0,1);return np.hypot(X-a[0]-t*dx,Y-a[1]-t*dy)
def _curva(X,Y,P):
    d=np.full(X.shape,9.,'f4')
    for a,b in zip(P,P[1:]):d=np.minimum(d,_seg(X,Y,a,b))
    return d
def _conv(X,Y,P):  # distanza interna da un poligono convesso in senso antiorario
    d=np.full(X.shape,9.,'f4')
    for a,b in zip(P,P[1:]+P[:1]):l=math.hypot(b[0]-a[0],b[1]-a[1]);d=np.minimum(d,((b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]))/l)
    return d
def _spira(cx,cy,r,g=1.6,a0=0.,s=1,n=40,k=.85):return [(cx+r*(1-k*t/n)*math.cos(a0+s*t/n*g*2*math.pi),cy+r*(1-k*t/n)*math.sin(a0+s*t/n*g*2*math.pi)) for t in range(n+1)]
class _Dip:  # pittura a finto rilievo: H altezza finta in metri, M sagoma dipinta
    def __init__(s,wm,hm,pw,ph,S=4):s.S=S;s.pw,s.ph=pw,ph;s.X,s.Y,s.ex,s.ey=_tela(wm,hm,pw,ph,S);s.H=np.zeros(s.X.shape,'f4');s.M=np.zeros(s.X.shape,'f4');s.T=np.ones((*s.X.shape,3),'f4')
    def metti(s,d,h,r=.012,m=1.,su=False,tin=None):  # d distanza interna (positiva dentro), h altezza, r smusso
        q=_s(0,r,d);k=np.clip(d/.004+.5,0,1);s.H=np.where(d>0,(np.maximum(s.H,h*q) if not su else s.H+h*q),s.H);s.M=np.maximum(s.M,k*m)
        if tin is not None:s.T=s.T*(1-k[...,None])+k[...,None]*np.array(tin,'f4')
        return s
    def tondo(s,d,r,h,tin=None):s.H=np.where(d<r,np.maximum(s.H,h*np.sqrt(np.clip(1-(d/r)**2,0,1))),s.H);k=np.clip((r-d)/.004+.5,0,1);s.M=np.maximum(s.M,k);s.T=s.T if tin is None else s.T*(1-k[...,None])+k[...,None]*np.array(tin,'f4');return s
    def scava(s,d,h,r=.01):s.H=np.where(d>0,s.H-h*_s(0,r,d),s.H);return s
    def fine(s,usura=.10,om=.50,sd=1,giro=False,colate=0.,L=(-.22,.80,.60)):
        H,ex,ey=s.H,s.ex,s.ey;pad=(lambda a,k:np.roll(a,k,0));gx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*ex);gy=(np.roll(H,1,0)-np.roll(H,-1,0))/(2*ey)
        if not giro:gx[:,0]=gx[:,-1]=0
        gy[0]=gy[-1]=0;l=np.array(L)/np.linalg.norm(L);nz=1/np.sqrt(1+gx*gx+gy*gy);sh=(-gx*l[0]-gy*l[1]+l[2])*nz/l[2];o=np.zeros_like(H);q=l[2]/math.hypot(l[0],l[1])
        for t in np.arange(1,46)*max(ey,.003):  # ombra portata, dipinta anche lei
            iy=int(round(t*l[1]/math.hypot(l[0],l[1])/ey));ix=int(round(t*l[0]/math.hypot(l[0],l[1])/ex));Z=np.roll(np.roll(H,iy,0),-ix,1)
            if iy:Z[:iy]=0
            if not giro and ix:
                if ix>0:Z[:,-ix:]=0
                else:Z[:,:-ix]=0
            o=np.maximum(o,np.clip((Z-t*q-H)/.006,0,1))
        a=np.clip(.42+.58*np.clip(sh,.25,1.75),.3,1.55)*(1-om*o);n=_rm(H.shape[1],H.shape[0],7,4,1,sd);u=_rm(H.shape[1],H.shape[0],26,3,1,sd+9);M=s.M*(1-usura*2.2*_s(.56,.72,n))*(1-usura*3*_s(.66,.74,u));a=a*(.93+.14*n)
        if colate:
            X,Y=s.X,s.Y;v=_rm(H.shape[1],H.shape[0],4,2,14,sd+21);w=_rm(H.shape[1],H.shape[0],2,2,5,sd+22);b=np.clip((CO_V0-.02-Y)/.9,0,1);c=(Y<CO_V0-.02)*np.exp(-b*2.1)*(_s(.42,.72,v)*.75+.45*np.exp(-((X-.56)/.05)**2))*_s(.72,.55,X)*(.6+.8*w);a=a*(1-colate*np.clip(c,0,1))
        S=s.S;f=lambda z:z.reshape(s.ph,S,s.pw,S,-1).mean((1,3));A=f(a)*f(s.T)*.5;return A,f(M)[...,0]
# ── 1. cornici
def _cornice(k):
    D=_Dip(CO_L,CO_H,128,256);X,Y=D.X,D.Y;vx,v0,v1=CO_VX,CO_V0,CO_V1;fuori=lambda:np.maximum(X-vx,np.maximum(v0-Y,Y-v1))  # distanza dal vano
    def telaio(l=.14,h=.022,filo=True,y0=v0):
        d=np.maximum(X-vx,Y-v1);d=np.where(Y<y0-.0,-1,d);D.metti(np.where((d>0)&(d<l),np.minimum(d,l-d),-1),h,.012)
        if filo:D.metti(np.where((d>l-.045)&(d<l),np.minimum(d-l+.045,l-d),-1),h+.016,.014);D.scava(np.where((d>.018)&(d<.036),.02,-1),.012)
    if k==0:
        telaio();D.metti(_ret(X,Y,-1,vx+.21,v1+.15,v1+.20),.045,.012);D.metti(_ret(X,Y,-1,vx+.25,v1+.20,v1+.25),.075,.016);D.metti(_ret(X,Y,-1,vx+.17,v0-.13,v0-.05),.025,.012)
        for q in(.44,):D.metti(_ret(X,Y,q-.045,q+.045,v0-.30,v0-.12),.045,.02)
    if k==1:
        telaio(.13);D.metti(_ret(X,Y,-1,vx+.20,v1+.14,v1+.21),.05,.014);a=(.80,v1+.21);b=(0,v1+.60);c=_conv(X,Y,[(-.80,v1+.21),(.80,v1+.21),(0,v1+.60)]);D.metti(c,.02,.01);D.metti(np.where(c<.075,c,-1),.075,.02);D.tondo(np.hypot(X,Y-v1-.345),.055,.04)
        D.metti(_ret(X,Y,-1,.50,.26,.80),.018,.012);D.scava(_ret(X,Y,-1,.42,.34,.72),.016,.02);D.metti(_ret(X,Y,-1,.60,.80,.90),.035,.012)
    if k==2:
        telaio(.13);D.metti(_ret(X,Y,-1,vx+.20,v1+.13,v1+.20),.05,.014);R_=(.72**2+.36**2)/(2*.36);cy=v1+.20+.36-R_;r=np.hypot(X,Y-cy);c=np.minimum(R_-r,Y-(v1+.20));D.metti(c,.02,.01);D.metti(np.where(c<.07,c,-1),.075,.02)
        a=np.arctan2(X,Y-(v1+.25));q=np.hypot(X,Y-(v1+.25));D.metti(np.where((q<.21)&(Y>v1+.25),(.21-q),-1),.035,.05);D.H-=np.where((q<.20)&(Y>v1+.26),.014*(.5+.5*np.cos(a*18)),0)
        D.metti(_ret(X,Y,-1,.60,.80,.89),.045,.014);D.metti(_ret(X,Y,-1,.56,.16,.25),.045,.014)
        for q in np.arange(.065,.52,.13):f=.022+.026*np.clip(np.sin((Y-.25)/.55*math.pi*1.0)**2*1.2-.35*np.sin((Y-.25)/.55*math.pi*3)**2,0,1);D.metti(np.where((Y>.25)&(Y<.80),f-np.abs(X-q),-1),.035,.03)
    if k==3:
        telaio(.12);o=_ret(X,Y,vx,vx+.21,v1-.24,v1+.12);D.metti(np.where(o>0,o,-1),.030,.012);D.metti(_ret(X,Y,vx,vx+.19,v0-.02,v0+.16),.030,.012)
        for P,h in(([(vx+.20,v1+.12),(vx+.17,v1+.22),(vx+.02,v1+.27),(.30,v1+.32),(.17,v1+.43),(0,v1+.47)],.045),):
            n=60;Q=[];t=np.linspace(0,len(P)-1.001,n)
            for z in t:i=int(z);f=z-i;p=[P[max(i-1,0)],P[i],P[i+1],P[min(i+2,len(P)-1)]];Q.append(tuple(.5*(2*p[1][j]+(p[2][j]-p[0][j])*f+(2*p[0][j]-5*p[1][j]+4*p[2][j]-p[3][j])*f*f+(3*p[1][j]-p[0][j]-3*p[2][j]+p[3][j])*f**3) for j in(0,1)))
            d=_curva(X,Y,Q);D.tondo(d,.042,h)
        D.tondo(_curva(X,Y,_spira(vx+.20,v1+.20,.085,1.4,-1.5,1)),.022,.05);D.tondo(_curva(X,Y,_spira(.20,v1+.30,.075,1.3,.6,-1)),.018,.04)
        e=1-np.hypot(X/.15,(Y-(v1+.30))/.13);D.metti(np.where(e>0,e*.13,-1),.055,.05);e=1-np.hypot(X/.09,(Y-(v1+.30))/.08);D.scava(np.where(e>0,e*.08,-1),.02,.02);D.tondo(np.hypot(X,Y-v1-.50),.055,.05)
        yb=.60+.18*np.cos(X/.62*math.pi)*(X<.62);D.metti(np.where((X<.62)&(Y<.86),np.minimum(np.minimum(Y-yb+.10,.86-Y),.62-X),-1),.022,.012);D.tondo(_curva(X,Y,_spira(.42,.64,.075,1.3,1.2,1)),.018,.03);D.tondo(np.hypot(X,Y-.46),.05,.035)
    if k==4:
        D.metti(_ret(X,Y,vx+.02,vx+.17,v0-.10,v1),.022,.01);D.scava(_ret(X,Y,vx+.055,vx+.135,v0+.05,v1-.10),.013,.012);D.metti(_ret(X,Y,vx,vx+.20,v1,v1+.09),.045,.014);D.metti(_ret(X,Y,vx,vx+.20,v0-.14,v0-.02),.04,.014)
        D.metti(_ret(X,Y,-1,vx+.17,v1+.09,v1+.24),.022,.01);D.metti(_ret(X,Y,-1,vx+.21,v1+.24,v1+.29),.055,.014);D.metti(_ret(X,Y,-1,vx+.26,v1+.29,v1+.36),.090,.018);D.metti(_conv(X,Y,[(-.085,v1),(.085,v1),(.12,v1+.24),(-.12,v1+.24)]),.055,.02);D.metti(_conv(X,Y,[(-.05,v1+.04),(.05,v1+.04),(.075,v1+.20),(-.075,v1+.20)]),.07,.012)
        for q in np.arange(.23,.62,.10):D.metti(_ret(X,Y,q-.028,q+.028,v1+.20,v1+.24),.04,.01)
        for q in(vx+.10,):D.metti(_ret(X,Y,q-.055,q+.055,v0-.42,v0-.14),.05,.03);D.tondo(np.hypot(X-q,Y-(v0-.40)),.05,.055)
        D.metti(_ret(X,Y,-1,vx-.02,.30,.78),.014,.01);D.scava(_ret(X,Y,-1,vx-.09,.37,.71),.014,.012)
    if k==5:
        yc=v1-vx;r=np.hypot(X,np.maximum(Y-yc,0));d=np.where(Y>yc,r,X)-vx;d=np.where(Y<v0-.1,-1,d);D.metti(np.where((d>0)&(d<.17),np.minimum(d,.17-d),-1),.022,.012);D.metti(np.where((d>.115)&(d<.17),np.minimum(d-.115,.17-d),-1),.045,.014);D.scava(np.where((d>.02)&(d<.04)&(Y>yc),.02,-1),.012)
        D.metti(_ret(X,Y,vx,vx+.21,yc-.07,yc+.03),.05,.014);D.metti(_ret(X,Y,vx,vx+.20,v0-.14,v0+.02),.04,.014);D.metti(_conv(X,Y,[(-.075,v1-.03),(.075,v1-.03),(.12,v1+.24),(-.12,v1+.24)]),.06,.02);D.metti(_ret(X,Y,-1,.80,v1+.26,v1+.31),.045,.014);D.metti(_ret(X,Y,-1,.84,v1+.31,v1+.37),.075,.018)
        D.tondo(np.abs(np.hypot(X-.72,Y-(v1+.06))-.085),.02,.02);D.tondo(np.hypot(X-.72,Y-(v1+.06)),.04,.025)
    if k==6:
        for i in range(-1,8):
            y0=v0-.12+i*.235;l=.33 if i%2 else .20;e=.007
            if y0<v1+.05:D.metti(_ret(X,Y,vx,vx+l,y0+e,y0+.235-e),.030,.028)
        for i in range(-3,4):
            a0,a1=(i-.5)*.155,(i+.5)*.155;f=lambda a,h:(math.tan(a)*(h-(v1-1.35)),h);h1=v1+(.42 if i==0 else .30);p=[f(a0+.005,v1),f(a1-.005,v1),f(a1-.005,h1),f(a0+.005,h1)];D.metti(_conv(X,Y,p),.05 if i==0 else .032,.025)
        D.metti(_ret(X,Y,-1,vx+.30,v1+.44,v1+.50),.06,.016);D.metti(_ret(X,Y,-1,vx+.33,.80-.05,.80+.02),.045,.014)
    if k==7:
        n=_rm(512,1024,9,4,1,5)-.5;b=_rm(512,1024,3,2,8,6);d=np.maximum(X-vx,np.maximum(v0-.10-Y,Y-v1));w=.15+.16*n+.03*np.sin(Y*5);k_=_s(-.01,.012,w-d)*(d>-.02);D.M=k_*(.80+.35*b).clip(0,1);D.T*=(.94+.12*b)[...,None]
    A,M=D.fine(.10 if k<7 else .14,.52 if k<7 else 0,31+k,colate=(.40,.34,.30,.36,.34,.30,.38,.46)[k]);e=_s(1,.95,D.X)*_s(0,.05,D.Y)*_s(CO_H,CO_H-.04,D.Y) if k<7 else _s(1,.95,D.X);e=e.reshape(256,4,128,4).mean((1,3));return .5+(A-.5)*e[...,None],M*e
def _cornici():
    C=np.full((Q,Q,3),.5,'f4');N=np.zeros((Q,Q,3),'f4')
    for k in range(8):
        A,M=_cornice(k)
        if k%4%2:A,M=A[:,::-1],M[:,::-1]
        x,y=(k%4)*128,(k//4)*256;C[y:y+256,x:x+128]=A;N[y:y+256,x:x+128]=M[...,None]
    return srgb(C),N
add('dipinti',*_cornici())
# ── 2. fasce
def _fascia(n):
    a,b=FA[n];h=b-a;hm=h*FA_M/512;D=_Dip(FA_M,hm,512,h);X,Y=D.X,D.Y;P=FA_M;us=.10;om=.5
    if n=='marca':D.metti(_ret(X,Y,-9,99,.055,hm-.012),.03,.02);D.metti(_ret(X,Y,-9,99,.105,hm-.012),.055,.035)
    if n in('greca','onda'):
        D.metti(_ret(X,Y,-9,99,.012,.045),.02,.012);D.metti(_ret(X,Y,-9,99,hm-.045,hm-.012),.02,.012);y0,y1=.085,hm-.085;H_=y1-y0
        if n=='greca':
            p=P/16;u=(X%p)/p*7;v=(Y-y0)/H_*5;t=.5;c=[((0,0),(0,5)),((0,5),(5,5)),((5,5),(5,1.6)),((5,1.6),(2.2,1.6)),((2.2,1.6),(2.2,3.3)),((2.2,3.3),(3.4,3.3)),((0,0),(7,0))];d=np.full(X.shape,9.,'f4')
            for q in c:
                for o in(-7,0,7):d=np.minimum(d,_seg(u,v*1.,(q[0][0]+o,q[0][1]),(q[1][0]+o,q[1][1])))
            D.metti((.42-d)*H_/5,.016,.01)
        else:
            p=P/14;u=(X%p)/p;d=np.full(X.shape,9.,'f4')
            for o in(-1,0,1):
                cx=(o+.56)*p;S_=_spira(cx,y0+H_*.52,H_*.40,1.35,math.pi*.95,-1,34,.80);d=np.minimum(d,_curva(X%p,Y,S_)-.004);d=np.minimum(d,_curva(X%p,Y,[(cx-H_*.42,y0+H_*.52),(cx-p*.42,y0+H_*.16),(cx-p*.60,y0+.0)]))
            D.metti(np.maximum(.024-d,np.minimum(y0+.030-Y,Y-y0+.004)),.018,.012)
    if n=='dentelli':
        D.metti(_ret(X,Y,-9,99,.02,hm-.01),.012,.01);D.metti(_ret(X,Y,-9,99,hm-.09,hm-.01),.085,.03);D.metti(_ret(X,Y,-9,99,.05,.085),.03,.015);p=P/32;u=np.abs((X%p)-p/2);D.metti(np.minimum(p*.30-u,np.minimum(Y-.17,hm-.10-Y)),.055,.012);e=np.hypot(u/(p*.40),(Y-.125)/.040);D.metti(np.where(e<1,(1-e)*.04,-1),.035,.03)
    if n=='girali':
        D.metti(_ret(X,Y,-9,99,.010,.036),.02,.01);D.metti(_ret(X,Y,-9,99,hm-.036,hm-.010),.02,.01);p=P/6;yc=hm/2;A=hm*.24;d=np.full(X.shape,9.,'f4');x_=X%p;f=np.full(X.shape,9.,'f4')
        d=np.minimum(d,_curva(x_,Y,[(t*p,yc+A*math.sin(t*2*math.pi)) for t in np.linspace(-.05,1.05,46)]))
        for o in(-1,0,1):
            for s,c in((1,.25),(-1,.75)):
                cx=(o+c)*p;d=np.minimum(d,_curva(x_,Y,_spira(cx,yc-s*A*.10,hm*.27,1.25,s*math.pi*.5,-1 if s>0 else 1,34,.80)));f=np.minimum(f,np.hypot(x_-cx,Y-yc+s*A*.10)-.022)
                for j in range(5):a=s*(.2+j*1.15);bx,by=cx+math.cos(a)*hm*.33,yc-s*A*.10+math.sin(a)*hm*.30;q=.6*a;ux=(x_-bx)*math.cos(q)+(Y-by)*math.sin(q);uy=-(x_-bx)*math.sin(q)+(Y-by)*math.cos(q);f=np.minimum(f,(np.hypot(ux/.058,uy/.024)-1)*.024)
        D.metti(np.maximum(.014-d,-f),.022,.014)
    if n=='festoni':
        p=P/5;x_=X%p;d=_curva(x_,Y,[(t*p,hm-.10-.30*math.sin(t*math.pi)**.9) for t in np.linspace(0,1,40)]);w=.030+.030*np.sin(np.clip(x_/p,0,1)*math.pi);n_=_rm(X.shape[1],X.shape[0],14,2,1,8);n_=np.minimum(n_,1);t=np.array([.86,.96,.66]);D.metti(w-d+.025*(n_-.5),.04,.035,tin=t)
        for i in range(60):
            q=_r.random();cx=q*p;cy=hm-.10-.30*math.sin(q*math.pi)**.9+_r.uniform(-.02,.02);D.tondo(np.hypot(x_-cx,Y-cy),.013,.05,tin=[[1.0,.55,.42],[1.0,.86,.45],[.62,.86,.46]][i%3])
        for o in(0,1):
            D.tondo(np.hypot(x_-o*p,Y-(hm-.095)),.040,.045);D.tondo(np.abs(np.hypot(x_-o*p,Y-(hm-.095))-.055),.010,.02)
            for s in(-1,1):D.tondo(_curva(x_,Y,[(o*p+s*.02,hm-.13),(o*p+s*.045,hm-.22),(o*p+s*.02,hm-.30),(o*p+s*.05,hm-.40)]),.013,.015)
        D.metti(_ret(X,Y,-9,99,hm-.030,hm-.008),.02,.01)
    if n=='bugne':
        for j in range(2):
            p=P/6;o=(j%2)*p/2;u=(X+o)%p;D.metti(np.minimum(np.minimum(u,p-u),np.minimum(Y-j*hm/2,(j+1)*hm/2-Y))-.010,.035,.030)
        D.M[:]=1
    if n=='punte':
        p=P/8;u=np.minimum(X%p,p-X%p)-.012;v=np.minimum(Y,hm-Y)-.012;D.metti(np.minimum(u,v),.002,.004);D.H=np.where(np.minimum(u,v)>0,np.minimum(u/(p/2),v/(hm/2))*.13,0);D.M[:]=1
    if n=='cantone':
        p=P/5
        for o in(0,1):
            for j,l in((0,.50),(1,.33)):x0=(j*.5)*p;D.metti(np.minimum(np.minimum(X%p-x0,x0+p/2-X%p),np.minimum(Y+9,l-Y))-.010,.032,.026)
    return D.fine(.05 if n in('bugne','punte','cantone') else us,om,51+list(FA).index(n),giro=True,L=(.80,.22,.60) if n=='cantone' else (-.22,.80,.60))
def _fasce():
    C=np.full((Q,Q,3),.5,'f4');N=np.zeros((Q,Q,3),'f4')
    for n,(a,b) in FA.items():A,M=_fascia(n);C[a:b]=A;N[a:b]=M[...,None];C[b]=A[-1];N[b]=M[-1][:,None]
    return srgb(C),N
add('fasce',*_fasce())
# ── 3. ritagli: ferri, balaustre, foglie e fiori (il secondo atlante tiene il contorno)
def _campo(q,wm,S=4):x0,y0,x1,y1=RI[q];w,h=x1-x0,y1-y0;return (*_tela(wm,wm*h/w,w,h,S),w,h,S)
def _giu(a,w,h,S):a=np.asarray(a,'f4');return a.reshape(h,S,w,S,-1).mean((1,3))
def _balaustra():
    X,Y,ex,ey,w,h,S=_campo('balaustra',5.2);H=.894;p=5.2/22;u=(X%p)-p/2;t=np.clip((Y-.10)/(H-.23),0,1);r=np.interp(t,[0,.06,.08,.20,.32,.45,.62,.72,.76,.80,.92,.94,1],[.062,.062,.036,.062,.076,.056,.033,.031,.047,.031,.040,.060,.060]);m=(np.abs(u)<r)&(Y>.09)&(Y<H-.12);nx=np.clip(u/r,-1,1);dr=np.gradient(r,axis=0)/ey;c=np.where(m,.30+.42*np.sqrt(np.clip(1-nx*nx,0,1))-.16*nx+.10*np.clip(dr,-1.5,1.5),.5)
    for a,b,k in((0,.055,.50),(.055,.10,.60),(H-.125,H-.085,.42),(H-.085,H-.02,.56),(H-.02,H,.72)):q=(Y>=a)&(Y<b);m=m|q;c=np.where(q,k,c)
    c=c*(.82+.3*_rm(X.shape[1],X.shape[0],9,4,1,3));return _giu(np.stack([c]*3,-1),w,h,S),_giu(m,w,h,S)
def _righe(X,Y,L,r):  # ferri: elenco di curve
    d=np.full(X.shape,9.,'f4')
    for P in L:d=np.minimum(d,_curva(X,Y,P))
    return d<r,d
def _ghisa():
    X,Y,ex,ey,w,h,S=_campo('ghisa',4.4);H=4.4*h/w;p=1.1;x=X%p;L=[];m=np.zeros(X.shape,bool)
    for a,b in((0,.035),(.125,.145),(H-.235,H-.215),(H-.045,H)):m|=(Y>=a)&(Y<b)
    y0,y1=.145,H-.235
    for i in range(8):
        q=(i+.5)*p/8
        if i not in(3,4):L.append([(q,y0),(q,y1)])
    c,k=p/2,(y0+y1)/2;L+=[_spira(c+s*.075,k+v*.15,.085,1.3,math.pi*(0 if s<0 else 1),s*v,30,.8) for s in(-1,1) for v in(-1,1)]
    for i in range(8):q=(i+.5)*p/8;L.append([(q+.034*math.cos(a),H-.13+.042*math.sin(a)) for a in np.linspace(0,2*math.pi,18)])
    for i in range(8):q=i*p/8;L+=[[(q,.035),(q+p/16,.125)],[(q+p/8,.035),(q+p/16,.125)]]
    a,d=_righe(x,Y,L,.0085);m|=a|(np.hypot(x-c,Y-k)<.040)|(np.abs(x-0)<.012)|(np.abs(x-p)<.012);c_=np.where(m,.5,.5)*(.85+.3*_rm(X.shape[1],X.shape[0],12,3,1,4));return _giu(np.stack([c_]*3,-1),w,h,S),_giu(m,w,h,S)
def _foglia(I,M,cx,cy,r,a,c,lob=5,S=4,wrap=0):  # una foglia lobata sul campo I (colore) e M (contorno)
    h,w=M.shape;R=int(r*S*1.15)+2;x0,y0=int(cx*S),int(cy*S);ys=np.arange(max(0,y0-R),min(h,y0+R));xs=np.arange(x0-R,x0+R)
    if wrap:xi=xs%w
    else:k=(xs>=0)&(xs<w);xs=xs[k];xi=xs
    if not len(ys) or not len(xs):return
    X,Y=np.meshgrid((xs-cx*S)/(r*S),(ys-cy*S)/(r*S));t=np.arctan2(Y,X)-a;q=np.hypot(X,Y);f=(.74+.26*np.cos(lob*t)) if lob>1 else 1/np.sqrt(np.cos(t)**2+(np.sin(t)/.46)**2);k=q<f;b=1.-.30*np.clip(1-np.abs(np.sin(t*(lob if lob>1 else 1)/2))*6*q,0,1)*.7;z=(b*(.72+.42*np.clip(.5-.5*Y-.2*X,0,1)))[...,None]*c;I[np.ix_(ys,xi)]=np.where(k[...,None],z,I[np.ix_(ys,xi)]);M[np.ix_(ys,xi)]|=k
def _lc(h):return lin(np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]))
VE=[_lc(q) for q in('#5b7a34','#48682a','#6f8d40','#3b5723','#84994a','#52702f')]
def _foglie():
    x0,y0,x1,y1=RI['foglie'];w,h=x1-x0,y1-y0;S=4;I=np.ones((h*S,w*S,3),'f4')*VE[3]*.6;M=np.zeros((h*S,w*S),bool)
    for z in range(1500):
        y=_r.random()**1.35*h*1.02
        if y>h*.50 and math.sin(_r.random()*6.28)+.6*math.sin(z*.37)<(y/h-.55)*2.2:continue
        x=_r.random()*w;y=min(y,h*(.80+.16*math.sin(x/w*2*math.pi*7+1)*math.sin(x/w*2*math.pi*3)));_foglia(I,M,x,y,_r.uniform(5.5,9.),_r.random()*6.3,VE[int(_r.integers(6))]*_r.uniform(.6,1.25),5,S,1)
    for z in range(26):
        x,y=_r.random()*w,_r.uniform(.45,.72)*h
        for q in range(16):_foglia(I,M,x+_r.normal()*2.2*(1-q/20),y+q*.75,1.9,0,_lc('#4a2a4f' if z%3 else '#a7b45a')*_r.uniform(.7,1.4),1,S,1)
    return _giu(I,w,h,S),_giu(M,w,h,S)
def _cancello():
    X,Y,ex,ey,w,h,S=_campo('cancello',1.2);H=1.2*h/w;L=[];top=lambda x:1.72+.26*math.sin(math.pi*x/1.2*.5)
    for x in np.linspace(.06,1.14,10):L+=[[(x,.06),(x,top(x))],[(x-.018,top(x)-.05),(x,top(x)+.06),(x+.018,top(x)-.05)]]
    L+=[[(0,.10),(1.2,.10)],[(0,.62),(1.2,.62)],[(0,.74),(1.2,.74)],[(x,top(x)-.14) for x in np.linspace(0,1.2,16)],[(.012,0),(.012,1.8)],[(1.188,0),(1.188,2.02)]]
    for x in np.arange(.12,1.2,.24):L+=[_spira(x+s*.045,.36+v*.11,.06,1.2,math.pi*(0 if s<0 else 1),s*v,20,.8) for s in(-1,1) for v in(-1,1)];L.append([(x+.045*math.cos(a),.68+.045*math.sin(a)) for a in np.linspace(0,6.283,14)])
    m,_=_righe(X,Y,L,.0095);return np.full((h,w,3),.5,'f4')*(.9+.2*_rm(w,h,9,2,1,2))[...,None],_giu(m,w,h,S)
def _cascata():
    x0,y0,x1,y1=RI['cascata'];w,h=x1-x0,y1-y0;S=4;I=np.ones((h*S,w*S,3),'f4')*VE[3]*.7;M=np.zeros((h*S,w*S),bool);F=[_lc(q) for q in('#c42f86','#d9499b','#a82474','#e06ab0','#b52c6a')]
    lar=lambda y:np.interp(y/h,[0,.12,.45,.8,1],[.44,.50,.42,.24,.06])
    for z in range(1500):
        y=_r.random()**.9*h;q=_r.normal()*.42;q=max(-1,min(1,q+.28*math.sin(y*.09)));x=w*(.5+q*lar(y))
        if _r.random()<.40:_foglia(I,M,x,y,_r.uniform(3,5),_r.random()*6.3,VE[int(_r.integers(6))]*_r.uniform(.6,1.2),1,S)
        else:
            for j in range(3):_foglia(I,M,x+_r.normal()*2.2,y+_r.normal()*2.2,_r.uniform(2.4,3.8),_r.random()*6.3,F[int(_r.integers(5))]*_r.uniform(.6,1.2),3,S)
    return _giu(I,w,h,S),_giu(M,w,h,S)
def _grata():
    X,Y,ex,ey,w,h,S=_campo('grata',.95);H=.95*h/w;L=[[(x,0),(x,H)] for x in np.linspace(.02,.93,7)]+[[(0,y),(.95,y)] for y in(.02,H*.33,H*.67,H-.02)]+[[(x+.035*math.cos(a),y+.035*math.sin(a)) for a in np.linspace(0,6.283,12)] for x in np.linspace(.096,.854,6) for y in(H*.33+.05,H*.67-.05)];m,_=_righe(X,Y,L,.0085);return np.full((h,w,3),.5,'f4'),_giu(m,w,h,S)
def _antenna():
    X,Y,ex,ey,w,h,S=_campo('antenna',1.6);H=1.6*h/w;L=[[(.05,H*.55),(1.55,H*.55)]]+[[(x,H*.55-q),(x,H*.55+q)] for x,q in((.12,.46),(.30,.40),(.48,.36),(.66,.33),(.84,.30),(1.02,.27),(1.20,.25),(1.38,.22),(1.52,.20))];m,_=_righe(X,Y,L,.012);return np.full((h,w,3),.5,'f4'),_giu(m,w,h,S)
def _gerani():
    x0,y0,x1,y1=RI['gerani'];w,h=x1-x0,y1-y0;S=4;I=np.ones((h*S,w*S,3),'f4')*VE[3]*.6;M=np.zeros((h*S,w*S),bool);F=[_lc(q) for q in('#cf2a1f','#d8402c','#e0607e','#efe3dc','#c21f3a')]
    prof=lambda x:h*(.36+.10*math.sin(x*.075)+.07*math.sin(x*.21+1))
    for z in range(620):x=_r.uniform(5,w-5);y=_r.uniform(prof(x),h*1.0);_foglia(I,M,x,y,_r.uniform(4,6.5),_r.random()*6.3,VE[int(_r.integers(6))]*_r.uniform(.65,1.25),7,S)
    for z in range(34):
        x=_r.uniform(8,w-8);y=_r.uniform(prof(x)-8,h*.74);c=F[int(x/w*3.2+_r.random()*1.6)%5]
        for q in range(11):_foglia(I,M,x+_r.normal()*3.2,y+_r.normal()*2.4,_r.uniform(1.8,2.8),_r.random()*6.3,c*_r.uniform(.65,1.25),5,S)
    return _giu(I,w,h,S),_giu(M,w,h,S)
def _pale(q,W):
    X,Y,ex,ey,w,h,S=_campo(q,W);H=W*h/w;I=np.ones((*X.shape,3),'f4')*.2;M=np.zeros(X.shape,bool)
    def pala(cx,cy,a,l,b,c,bordo=.80):
        nonlocal I,M;u=(X-cx)*math.cos(a)+(Y-cy)*math.sin(a);v=-(X-cx)*math.sin(a)+(Y-cy)*math.cos(a);t=u/l;k=(t>0)&(t<1)
        g=(np.abs(v)/np.maximum(b*np.where(k,np.sin(np.clip(t,0,1)**(.72 if q=='fico' else .55)*math.pi)**(.62 if q=='fico' else .9)+(0 if q=='fico' else .10*(1-t)),1),1e-4));k&=g<1;sh=.62+.34*np.clip(1-g,0,1)**.5+.22*(Y/H)-.10*v/b
        if q=='fico':sh=sh-.12*((np.abs((u*22)%1-.5)<.12)&(np.abs((v*22)%1-.5)<.12))
        I=np.where(k[...,None],(sh*np.where(g>bordo,1.25,1))[...,None]*c,I);M|=k
    if q=='fico':
        c=[_lc('#6f8f5a'),_lc('#5f8350'),_lc('#7d9a62')];st=[(W*.5,.0,math.pi/2,.46,.15,0)]
        for z in range(4):
            nu=[]
            for cx,cy,a,l,b,g in st:
                pala(cx,cy,a,l,b,c[int(_r.integers(3))]*_r.uniform(.8,1.1))
                if g<4:
                    for s in(-1,1):a2=a+s*_r.uniform(.42,.75);nu.append((cx+math.cos(a)*l*.90,cy+math.sin(a)*l*.90,min(max(a2,.35),2.8),l*.84,b*.90,g+1))
                if g>1:
                    for s in(-.5,0,.5):e=(cx+math.cos(a+s*.3)*l*1.02,cy+math.sin(a+s*.3)*l*1.02);d=np.hypot(X-e[0],(Y-e[1])*.75)<.028;I=np.where(d[...,None],_lc('#c8603a'),I);M|=d
            st=nu[:6]
    else:
        for i in range(17):t=(i*7)%17/16;a=.12+t*(math.pi-.24);pala(W*.5,.02,a,(.62+.36*math.sin(a))*W*.62,.085,_lc('#8ba08e')*_r.uniform(.7,1.12),.78)
    return _giu(I,w,h,S),_giu(M,w,h,S)
def _ritagli():
    C=np.full((Q,Q,3),.5,'f4');N=np.zeros((Q,Q,3),'f4')
    for q,f in(('balaustra',_balaustra),('ghisa',_ghisa),('foglie',_foglie),('cancello',_cancello),('cascata',_cascata),('grata',_grata),('antenna',_antenna),('gerani',_gerani),('fico',lambda:_pale('fico',1.6)),('agave',lambda:_pale('agave',1.5))):
        x0,y0,x1,y1=RI[q];c,m=f();C[y0:y1,x0:x1]=c;N[y0:y1,x0:x1]=m
    return srgb(np.clip(C,0,1)),N
add('ritagli',*_ritagli())
# ── 4. suoli: risseu di ciottoli neutro, creuza con la guida di mattoni
def _ciotti(w,h,S,c,sd,wrap=True):  # ciottoli accostati: altezza, tono per ciottolo
    g=np.random.default_rng(sd);W,H=w*S,h*S;n,m=round(w/c),round(h/c);px=g.random((m,n))*.78+.11;py=g.random((m,n))*.78+.11;an=g.random((m,n))*math.pi;el=g.uniform(.66,1.,(m,n));to=g.random((m,n));X,Y=np.meshgrid((np.arange(W)+.5)/W*n,(np.arange(H)+.5)/H*m);i,j=X.astype(int),Y.astype(int);d1=np.full(X.shape,9.);d2=d1.copy();T=np.zeros(X.shape)
    for a in(-1,0,1):
        for b in(-1,0,1):
            ii=(i+a)%n;jj=(j+b)%m;dx=X-(i+a+px[jj,ii]);dy=Y-(j+b+py[jj,ii]);A=an[jj,ii];u=dx*np.cos(A)+dy*np.sin(A);v=(-dx*np.sin(A)+dy*np.cos(A))/el[jj,ii];d=np.hypot(u,v);k=d<d1;d2=np.where(k,d1,np.minimum(d2,d));T=np.where(k,to[jj,ii],T);d1=np.where(k,d,d1)
    e=np.clip((d2-d1)/.42,0,1);return np.sqrt(np.clip(e,0,1))*(1-.35*np.clip(d1,0,1)),T,e
def _suoli():
    C=np.full((Q,Q,3),.4,'f4');Hh=np.zeros((Q,Q),'f4');R_=np.full((Q,Q),.8,'f4');S=3
    x0,y0,x1,y1=SU['risseu'];w,h=x1-x0,y1-y0;H,T,e=_ciotti(w,h,S,5.6,11);a=(.16+.52*np.clip(H*1.25,0,1))*(.80+.36*T);C[y0:y1,x0:x1]=_giu(a,w,h,S)*np.array([1.,.985,.95]);Hh[y0:y1,x0:x1]=_giu(H,w,h,S)[...,0];R_[y0:y1,x0:x1]=.62
    x0,y0,x1,y1=SU['creuza'];w,h=x1-x0,y1-y0;H,T,e=_ciotti(w,h,S,10.5,12);a=(.10+.36*np.clip(H*1.2,0,1))[...,None]*(np.array([1.,.96,.88])*(.66+.6*T)[...,None]);X,Y=np.meshgrid((np.arange(w*S)+.5)/S,(np.arange(h*S)+.5)/S);g=np.random.default_rng(6);L_,l_=8.,31.;i=np.floor(X/L_).astype(int);o=(i%2)*.5;v=(Y-h/2+45)/30+o;j=np.floor(v).astype(int);bu=np.minimum(X%L_,L_-X%L_)/1.6;bv=np.minimum(v%1,1-v%1)*30/1.6;br=np.clip(np.minimum(bu,bv),0,1);k=np.abs(Y-h/2)<45;cb=g.random((64,8));z=cb[i%64,(j+3)%8];cc=(np.array(_lc('#9c4f36'))*(1-z[...,None])+_lc('#b9704c')*z[...,None])*(.75+.5*_rm(w*S,h*S,20,3,1,5))[...,None]*(.30+.70*br[...,None])
    n=_rm(w*S,h*S,6,4,1,8);cc=cc*(.72+.5*n)[...,None];bo=(np.abs(np.abs(Y-h/2)-48)<3.2);A=np.where(k[...,None],cc,np.where(bo[...,None],np.array([.30,.29,.27])*(.8+.4*n)[...,None],a));Z=np.where(k,br*.55+.35,np.where(bo,.95,H));C[y0:y1,x0:x1]=_giu(A,w,h,S);Hh[y0:y1,x0:x1]=_giu(Z,w,h,S)[...,0];nx,ny=rilievo(Hh,2.2);return srgb(C),np.stack([nx,ny,R_],-1)
add('suoli',*_suoli())
# ── 5. cartelli, targhe, meridiana, edicola, orologio
_FN={k:[f for f in FN if v in f] for k,v in dict(s='Caladea-Bold.ttf',si='Caladea-BoldItalic.ttf',n='LiberationSans-Bold.ttf',g='Carlito-Bold.ttf').items()}
def _car(k,s):p=_FN.get(k) or [f for f in FN if 'Bold' in f] or FN;return ImageFont.truetype(p[0],int(s))
def _cartelli():
    S=4;I=Image.new('RGB',(Q*S,Q*S),(128,128,128));H=Image.new('L',(Q*S,Q*S),128);D=ImageDraw.Draw(I);E=ImageDraw.Draw(H);g=np.random.default_rng(9)
    def r(q):x0,y0,x1,y1=CA[q];return [x0*S,y0*S,x1*S-1,y1*S-1]
    def targa(q,t,f,c,k='s',bo=None,s=.62,al=.94,ombra=None):
        x0,y0,x1,y1=r(q);D.rectangle([x0,y0,x1,y1],fill=f);w,h=x1-x0,y1-y0;z=int(h*s)
        while D.textlength(t,font=_car(k,z))>w*al:z-=1
        if bo:b=int(h*.07);D.rectangle([x0+b,y0+b,x1-b,y1-b],outline=bo,width=max(3,int(h*.035)));E.rectangle([x0+b,y0+b,x1-b,y1-b],outline=190,width=max(3,int(h*.035)))
        p=((x0+x1)/2,(y0+y1)/2-h*.02)
        if ombra:D.text((p[0]+h*.035,p[1]+h*.035),t,fill=ombra,font=_car(k,z),anchor='mm')
        D.text(p,t,fill=c,font=_car(k,z),anchor='mm');E.text(p,t,fill=200,font=_car(k,z),anchor='mm')
    targa('osteria','OSTERIA DEL VICO','#5b2d1c','#efd9a6','s','#caa765',ombra='#2c140c');targa('barbiere','Barbiere','#e9e2d0','#a3302a','si','#274a6b');targa('farmacia','FARMACIA','#1f6a45','#f2efe2','g','#d8c98c');targa('libreria','LIBRERIA','#23364f','#ecd9a0','s','#b8923c')
    targa('posta','REGIE POSTE','#9a2a22','#f1e6c8','s','#e0c070');targa('municipio','MUNICIPIO','#d9d2c0','#54483a','s',s=.74,ombra='#efe9da');targa('fondaco','FONDACO DELLE RETI','#c9b78f','#3a2f22','n');targa('marinai','CASA DEL MARINAIO','#d8cdb2','#1f3e63','s','#1f3e63')
    targa('pesca','NASSE E LENZE','#3d6f7a','#f0e8d0','n','#d8c79a');targa('bagni','BAGNI','#f0ead8','#2f6fa3','s','#2f6fa3');targa('calata','CALATA DEI PESCATORI','#e7e2d4','#2b2b2b','n','#8d8878',.42);targa('vico','VICO DRITTO','#e7e2d4','#2b2b2b','n','#8d8878',.5)
    targa('pescatori','COOPERATIVA PESCATORI','#1f4d7a','#f4efe0','n','#e9dfc0');targa('oliva','OLIO  OLIVE','#4f5a2c','#efe2b0','s');targa('vino','VINI E ACCIUGHE','#6b2230','#f0dfb4','s')
    x0,y0,x1,y1=r('meridiana');D.rectangle([x0,y0,x1,y1],fill='#eadfc3');w,h=x1-x0,y1-y0  # meridiana
    for b,c,z in((.02,'#a8572f',10),(.05,'#c98b3c',6),(.075,'#8b4a2a',4)):D.rectangle([x0+w*b,y0+w*b,x1-w*b,y1-w*b],outline=c,width=z)
    cx,cy=(x0+x1)/2,y0+h*.27
    for i in range(24):a=i/24*2*math.pi;R_=w*(.135 if i%2 else .165);D.polygon([(cx+math.cos(a-.10)*w*.08,cy-h*.05+math.sin(a-.10)*w*.08),(cx+math.cos(a)*R_,cy-h*.05+math.sin(a)*R_),(cx+math.cos(a+.10)*w*.08,cy-h*.05+math.sin(a+.10)*w*.08)],fill='#cf8a2c')
    D.ellipse([cx-w*.085,cy-h*.05-w*.085,cx+w*.085,cy-h*.05+w*.085],fill='#e2a83e',outline='#8a4a1c',width=5)
    for s in(-1,1):D.ellipse([cx+s*w*.032-6,cy-h*.06-5,cx+s*w*.032+6,cy-h*.06+5],fill='#6b3414')
    D.arc([cx-w*.04,cy-h*.055,cx+w*.04,cy-h*.022],20,160,fill='#6b3414',width=5)
    for i,t in enumerate(('VI','VII','VIII','IX','X','XI','XII','I','II','III','IV','V','VI')):
        a=math.pi*(1-i/12.);R0,R1=w*.18,w*.335;yb=cy+h*.02;p=lambda R:(cx+math.cos(a)*R*.96,yb+math.sin(a)*R*1.30+h*.02);D.line([p(R0),p(R1)],fill='#7a3a22' if i!=6 else '#1f3e63',width=6 if i!=6 else 9);D.text(p(R1+w*.055),t,fill='#4a2a1c',font=_car('s',34),anchor='mm')
    D.arc([cx-w*.3216,cy+h*.04-w*.4355,cx+w*.3216,cy+h*.04+w*.4355],0,180,fill='#a8572f',width=5);D.line([(cx,cy+h*.04),(cx+w*.13,cy+h*.33)],fill='#2b241d',width=14);D.line([(cx,cy+h*.04),(cx+w*.05,cy+h*.30)],fill='#9b8f78',width=10);D.text((cx,y1-h*.125),'SINE SOLE SILEO',fill='#6b3414',font=_car('s',36),anchor='mm')
    x0,y0,x1,y1=r('madonna');w,h=x1-x0,y1-y0  # edicola votiva: la Madonna col bambino
    for y in range(int(h)):t=y/h;D.line([(x0,y0+y),(x1,y0+y)],fill=tuple(int(a*(1-t)+b*t) for a,b in zip((72,116,160),(176,200,206))))
    cx=(x0+x1)/2
    for i in range(18):a=i/18*2*math.pi;D.line([(cx,y0+h*.27),(cx+math.cos(a)*w*.46,y0+h*.27+math.sin(a)*w*.46)],fill='#d8c488',width=5)
    D.ellipse([cx-w*.20,y0+h*.27-w*.20,cx+w*.20,y0+h*.27+w*.20],fill='#e3b94c',outline='#a67a22',width=5);D.polygon([(cx-w*.13,y0+h*.24),(cx+w*.13,y0+h*.24),(cx+w*.36,y0+h*.90),(cx-w*.36,y0+h*.90)],fill='#24508c');D.polygon([(cx-w*.05,y0+h*.34),(cx+w*.09,y0+h*.34),(cx+w*.17,y0+h*.90),(cx-w*.12,y0+h*.90)],fill='#b03a3a')
    D.ellipse([cx-w*.15,y0+h*.155,cx+w*.15,y0+h*.37],fill='#24508c');D.ellipse([cx-w*.12,y0+h*.175,cx+w*.12,y0+h*.355],fill='#efe6d2');D.ellipse([cx-w*.082,y0+h*.195,cx+w*.082,y0+h*.335],fill='#e2b894');D.polygon([(cx+w*.05,y0+h*.44),(cx+w*.19,y0+h*.43),(cx+w*.27,y0+h*.62),(cx+w*.10,y0+h*.69),(cx-w*.02,y0+h*.60)],fill='#eadfc0');D.polygon([(cx-w*.22,y0+h*.44),(cx-w*.10,y0+h*.42),(cx+w*.16,y0+h*.60),(cx+w*.08,y0+h*.65),(cx-w*.14,y0+h*.58)],fill='#2f5f9e');D.ellipse([cx+w*.04,y0+h*.355,cx+w*.20,y0+h*.455],fill='#e3b94c');D.ellipse([cx+w*.06,y0+h*.365,cx+w*.18,y0+h*.455],fill='#e6be9c')
    for i in range(70):xx_,yy_=x0+g.random()*w,y0+h*(.90+.09*g.random());z=8+g.random()*7;D.ellipse([xx_-z,yy_-z,xx_+z,yy_+z],fill=['#c94f6d','#e8d9e0','#5d7f3a','#7fa04a','#d9902f'][int(g.integers(5))])
    D.rectangle([x0,y0,x1,y1],outline='#d6cbb2',width=int(w*.05))
    x0,y0,x1,y1=r('stemma');w,h=x1-x0,y1-y0;D.rectangle([x0,y0,x1,y1],fill='#cfc6b2');cx=(x0+x1)/2  # stemma: croce rossa e barca
    sc=lambda e:[(cx-w*e,y0+h*.24),(cx+w*e,y0+h*.24),(cx+w*e,y0+h*.58),(cx+w*e*.72,y0+h*(.58+.22*e/.34)),(cx,y0+h*(.58+.32*e/.34)),(cx-w*e*.72,y0+h*(.58+.22*e/.34)),(cx-w*e,y0+h*.58)]
    D.polygon(sc(.40),fill='#a89e88');D.polygon(sc(.37),fill='#e8e0cd');D.polygon(sc(.34),fill='#efe9da');E.polygon(sc(.40),fill=200);E.polygon(sc(.34),fill=170)
    D.rectangle([cx-w*.05,y0+h*.24,cx+w*.05,y0+h*.88],fill='#b5342c');D.rectangle([cx-w*.34,y0+h*.41,cx+w*.34,y0+h*.41+w*.10],fill='#b5342c')
    for i in range(5):xx_=cx+(i-2)*w*.13;D.polygon([(xx_-w*.06,y0+h*.20),(xx_,y0+h*(.07 if i==2 else .10)),(xx_+w*.06,y0+h*.20)],fill='#c9a24a');D.ellipse([xx_-11,y0+h*(.05 if i==2 else .08)-9,xx_+11,y0+h*(.05 if i==2 else .08)+13],fill='#e0bf62')
    D.rectangle([cx-w*.33,y0+h*.185,cx+w*.33,y0+h*.225],fill='#c9a24a')
    for s in(-1,1):
        for i in range(4):D.arc([cx+s*w*.40-w*.09,y0+h*(.30+.13*i)-w*.09,cx+s*w*.40+w*.09,y0+h*(.30+.13*i)+w*.09],0,360,fill='#9b917a',width=9)
    x0,y0,x1,y1=r('orologio');w=x1-x0;cx,cy=(x0+x1)/2,(y0+y1)/2;D.rectangle([x0,y0,x1,y1],fill='#b9ad93')  # quadrante
    for R_,c in((.49,'#8c7a55'),(.47,'#d3b873'),(.44,'#5b4a2f'),(.425,'#f3eedf')):D.ellipse([cx-w*R_,cy-w*R_,cx+w*R_,cy+w*R_],fill=c);E.ellipse([cx-w*R_,cy-w*R_,cx+w*R_,cy+w*R_],fill=int(128+140*(.5-R_)))
    for i in range(60):a=i/60*2*math.pi;R0=.405 if i%5 else .39;D.line([(cx+math.cos(a)*w*R0,cy+math.sin(a)*w*R0),(cx+math.cos(a)*w*.418,cy+math.sin(a)*w*.418)],fill='#2a2522',width=4 if i%5 else 9)
    for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):a=i/12*2*math.pi-math.pi/2;D.text((cx+math.cos(a)*w*.325,cy+math.sin(a)*w*.325),t,fill='#241f1c',font=_car('s',62),anchor='mm')
    for a,l,z in((math.radians(-60),.20,20),(math.radians(68),.31,13)):D.line([(cx-math.cos(a)*w*.06,cy-math.sin(a)*w*.06),(cx+math.cos(a)*w*l,cy+math.sin(a)*w*l)],fill='#191614',width=z)
    D.ellipse([cx-16,cy-16,cx+16,cy+16],fill='#191614')
    x0,y0,x1,y1=r('lapide');D.rectangle([x0,y0,x1,y1],fill='#dcd8ce');D.rectangle([x0+14,y0+14,x1-14,y1-14],outline='#a29c8e',width=5)
    for i,t in enumerate(('AI NAVIGANTI','CHE IL MARE NON RESE','IL BORGO RICONOSCENTE','MDCCCLXXXVIII')):D.text(((x0+x1)/2,y0+(y1-y0)*(.2+.2*i)),t,fill='#6a6358',font=_car('s',46 if i==0 else 33),anchor='mm')
    x0,y0,x1,y1=r('avvisi');D.rectangle([x0,y0,x1,y1],fill='#4b3423');D.rectangle([x0+18,y0+18,x1-18,y1-18],fill='#7a6a4c')  # bacheca
    for i in range(9):
        a,b=x0+40+(i%3)*142+g.integers(-8,8),y0+40+(i//3)*112+g.integers(-8,8);w,h=int(g.integers(92,124)),int(g.integers(76,100));D.rectangle([a,b,a+w,b+h],fill=['#efeadc','#e4dcc3','#dfe4e6','#e8d9a2','#d6e0cc'][int(g.integers(5))])
        for j in range(5):D.line([(a+12,b+18+j*14),(a+12+(w-24)*g.uniform(.5,1),b+18+j*14)],fill='#5b564c',width=4)
    def manif(q,f,c,t,u,k):
        x0,y0,x1,y1=r(q);w,h=x1-x0,y1-y0;D.rectangle([x0,y0,x1,y1],fill=f);cx=(x0+x1)/2
        if k:D.ellipse([cx-w*.30,y0+h*.16,cx+w*.30,y0+h*.16+w*.60],fill='#efb63c');D.polygon([(cx-w*.40,y0+h*.52),(cx+w*.30,y0+h*.47),(cx+w*.44,y0+h*.40),(cx+w*.40,y0+h*.56),(cx+w*.46,y0+h*.68),(cx+w*.28,y0+h*.60),(cx-w*.10,y0+h*.66)],fill=c)
        else:D.rectangle([x0,y0+h*.60,x1,y1],fill='#1f4d7a');D.polygon([(cx-w*.05,y0+h*.14),(cx-w*.05,y0+h*.58),(cx-w*.36,y0+h*.58)],fill='#f2ecdc');D.polygon([(cx,y0+h*.20),(cx,y0+h*.58),(cx+w*.32,y0+h*.58)],fill='#d8453a');D.polygon([(cx-w*.36,y0+h*.61),(cx+w*.36,y0+h*.61),(cx+w*.24,y0+h*.69),(cx-w*.26,y0+h*.69)],fill='#e8c26a')
        z=50
        while D.textlength(t,font=_car('n',z))>w*.90:z-=1
        D.text((cx,y0+h*.80),t,fill='#f4eddc' if not k else '#7a1f1a',font=_car('n',z),anchor='mm');D.text((cx,y0+h*.91),u,fill='#f4eddc' if not k else '#7a1f1a',font=_car('n',32),anchor='mm')
    manif('manifesto','#e9dcba','#2c6a86','SAGRA DEL PESCE','15 AGOSTO',1);manif('manifesto2','#c7dbe2','','REGATA','DEI GOZZI',0)
    x0,y0,x1,y1=r('menu');D.rectangle([x0,y0,x1,y1],fill='#5a3d28');D.rectangle([x0+12,y0+12,x1-12,y1-12],fill='#22262a')
    for i,t in enumerate(('OGGI','Acciughe','Pansoti','Buridda','Focaccia','Vermentino')):D.text(((x0+x1)/2,y0+38+i*39),t,fill='#e6e6df',font=_car('si',34 if i else 40),anchor='mm')
    x0,y0,x1,y1=r('contatore');D.rectangle([x0,y0,x1,y1],fill='#9a9c98');D.rectangle([x0+10,y0+10,x1-10,y1-10],outline='#6d706c',width=5);D.rectangle([x0+38,y0+36,x1-38,y0+84],fill='#2f3436');D.ellipse([x1-44,y1-60,x1-28,y1-44],fill='#3a3a3a')
    for i in range(3):D.line([(x0+30,y1-34+i*9),(x1-30,y1-34+i*9)],fill='#5d605d',width=4)
    x0,y0,x1,y1=r('lettere');D.rectangle([x0,y0,x1,y1],fill='#8f2a22');D.rectangle([x0+12,y0+30,x1-12,y0+48],fill='#1d1412');D.rectangle([x0+22,y0+72,x1-22,y0+112],fill='#efe6cf');D.text(((x0+x1)/2,y1-30),'POSTA',fill='#f1dca8',font=_car('n',32),anchor='mm')
    x0,y0,x1,y1=r('numeri')
    for i,t in enumerate(('3','7','12','15','21','28')):a=x0+i*(x1-x0+1)//6;b=a+(x1-x0+1)//6-1;c='#1d3f73' if i%2==0 else '#9a2a22';D.rectangle([a,y0,b,y1],fill='#f0eee4');D.rectangle([a+7,y0+7,b-7,y1-7],outline=c,width=5);D.text(((a+b)/2,(y0+y1)/2),t,fill=c,font=_car('s',62),anchor='mm')
    x0,y0,x1,y1=r('sfiato');D.rectangle([x0,y0,x1,y1],fill='#8f8d84')
    for i in range(7):D.rectangle([x0+14,y0+12+i*16,x1-14,y0+20+i*16],fill='#26251f')
    x0,y0,x1,y1=r('campanelli');D.rectangle([x0,y0,x1,y1],fill='#b08b45')
    for i in range(5):D.ellipse([x0+14,y0+12+i*22,x0+28,y0+26+i*22],fill='#efe3bd');D.rectangle([x0+36,y0+14+i*22,x1-10,y0+24+i*22],fill='#e9e2cc')
    x0,y0,x1,y1=r('citofono');D.rectangle([x0,y0,x1,y1],fill='#c3c5c6')
    for i in range(4):D.line([(x0+14,y0+16+i*9),(x1-14,y0+16+i*9)],fill='#444',width=4)
    for i in range(3):D.rectangle([x0+14,y0+62+i*20,x1-14,y0+74+i*20],fill='#eceadf')
    x0,y0,x1,y1=r('bandiera');w=(x1-x0)/3
    for i,c in enumerate(('#1f8a4c','#f2efe6','#c9302f')):D.rectangle([x0+i*w,y0,x0+(i+1)*w,y1],fill=c)
    for q,c,m in(('santo','#d9d0ba',0),('santa','#d4cab4',1)):  # statue nelle nicchie, a chiaroscuro
        x0,y0,x1,y1=r(q);w,h=x1-x0,y1-y0;cx=(x0+x1)/2
        for x in range(int(w)):t=abs((x-w*.5)/(w*.5));D.line([(x0+x,y0),(x0+x,y1)],fill=tuple(int(v*(.52+.18*(x/w)-.10*t)) for v in(200,188,164)))
        sh=lambda d:[(cx-w*(.12+d),y0+h*.28),(cx+w*(.12+d),y0+h*.28),(cx+w*(.21+d),y0+h*.45),(cx+w*(.17+d),y0+h*.62),(cx+w*(.24+d),y0+h*.90),(cx-w*(.24+d),y0+h*.90),(cx-w*(.17+d),y0+h*.62),(cx-w*(.21+d),y0+h*.45)]
        D.polygon([(x+w*.05,y+h*.01) for x,y in sh(.02)],fill='#6d6452');D.polygon(sh(0),fill=c);E.polygon(sh(0),fill=190);D.ellipse([cx-w*.095,y0+h*.13,cx+w*.095,y0+h*.29],fill=c)
        for i in range(-3,4):D.line([(cx+i*w*.05,y0+h*(.42+.03*abs(i))),(cx+i*w*.07,y0+h*.89)],fill='#a89d84',width=7)
        D.polygon([(cx+w*.05,y0+h*.28),(cx+w*.12,y0+h*.28),(cx+w*.24,y0+h*.90),(cx+w*.12,y0+h*.90)],fill='#b3a88f');D.line([(cx-w*.27,y0+h*.18),(cx-w*.24,y0+h*.90)] if not m else [(cx-w*.20,y0+h*.42),(cx+w*.16,y0+h*.50)],fill='#8e846d',width=11);D.rectangle([x0,y0+h*.90,x1,y1],fill='#bdb29a');D.arc([cx-w*.19,y0+h*.085,cx+w*.19,y0+h*.335],180,360,fill='#d6b45a',width=8)
    a=np.asarray(I.resize((Q,Q),Image.LANCZOS),'f4')/255;z=np.asarray(H.resize((Q,Q),Image.LANCZOS),'f4')/255;u=rum(5,5);v=rum(28,3);a=srgb(lin(a)*((.80+.34*u)*(.93+.14*v))[...,None]);nx,ny=rilievo(z+.02*v,3.5);return a,np.stack([nx,ny,.5+.25*u],-1)
add('cartelli',*_cartelli())
