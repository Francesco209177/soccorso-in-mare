"""Movimenti dei pescatori che si vedono in giro: canna e mulinello (in piedi e seduti), voga, timone, rete a bordo. Scrive pescatori.json
Le mani seguono l'attrezzo (canna, remo, barra), non il contrario: cosi' restano chiuse sull'impugnatura e i polsi stanno dritti.
Pose di partenza: cicli CC0 di Mesh2Motion (https://mesh2motion.org).
uso: python3 pescatori_giro.py cartella_glb uscita.json [foglio.png]"""
import sys,os,json,math,zlib,base64
import numpy as np
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
import moti
from moti import OSSA,nz,asse,telaio,porta,lerpR,RX,RY,RZ,ss
G=json.load(open(QUI+'/../persone.json'))['uomo']['giunti'];A=lambda *v:np.array(v[0] if len(v)==1 else v,float);J={}
for b,_ in OSSA:
    if b[:3]!='pun':J[b]=A(G[b])
for s,e in(('S',1),('D',-1)):
    for a in('med','ind','mig'):J[a+s]=A(G[a+'1'+s])
    J['punta'+s]=A(G['punta'])*[e,1,1];J['pun'+s]=J['pie'+s]+A([e*.016,-J['pie'+s][1]+.028,.128])
M=moti.Moti(sys.argv[1],J);sin,cos,pi=math.sin,math.cos,math.pi;B2=2*pi
# --- mano: dove passa l'asse dell'attrezzo nel pugno, a riposo (f polso-nocche, l mignolo-indice, n palmo)
PR={};ASSE={}
for q,e in(('S',1),('D',-1)):
    f=nz(J['med'+q]-J['man'+q]);l=J['ind'+q]-J['mig'+q];l=nz(l-f*(l@f));n=np.cross(f,l)*(1 if np.cross(f,l)[0]*-e>0 else -1);PR[q]=f*.082+n*.026;ASSE[q]=(f,l,n)
DIAG=math.radians(62)  # l'attrezzo attraversa il pugno in diagonale: angolo con la direzione delle nocche
class Posa:
    """fotogramma in costruzione"""
    def __init__(s,base):s.R=dict(base[0]);s.p=A(base[1]);s.F=base[2]
    def bacino(s,dx=0,dy=0,dz=0,rz=0,ry=0,rx=0):s.p=s.p+[dx,dy,dz];s.R['bacino']=RY(ry)@RX(rx)@RZ(rz)@s.R['bacino']
    def busto(s,av=0,la=0,gi=0,te=0,vo=0,spD=0,spS=0):
        """av avanti, la verso sinistra, gi torsione, te testa in giu', vo testa verso sinistra, sp spalle su"""
        R=s.R
        for b,k in(('vita',.35),('torace',.75),('collo',.9),('testa',1.)):R[b]=RY(gi*k)@RX(av*k)@RZ(la*k)@R[b]
        for q,h in(('S',spS),('D',spD)):
            for b in('cla','bra','ava','man','dit'):R[b+q]=RY(gi*.75)@RX(av*.75)@RZ(la*.75)@R[b+q]
            R['cla'+q]=RZ((1 if q=='S' else -1)*h)@R['cla'+q]
        R['collo']=RY(vo*.45)@RX(te*.4)@R['collo'];R['testa']=RY(vo)@RX(te)@R['testa']
    def piedi(s):
        if s.F:
            X=M.pos(s.R,s.p)
            for q in'SD':
                if q in s.F:M.ik(s.R,X,'cos'+q,'gam'+q,'pie'+q,s.F[q][0],s.F[q][1]);s.R['pie'+q]=s.F[q][2];s.R['pun'+q]=s.F[q][2]
    def presa(s,q,T,d,u,roll=0.,polo=None,pugno=1.75,diag=DIAG):
        """chiude la mano q attorno a un asse d che passa per T; u: verso il dorso dell'attrezzo; il polso cede al massimo quanto serve"""
        d=nz(d);u=nz(u-d*(u@d))
        def prova(x):
            U=asse(d,roll+x[0])@u;g=diag+x[1];s.mano(q,T,cos(g)*d-sin(g)*U,sin(g)*d+cos(g)*U,polo,pugno)
        s.cerca(q,prova,(.9,.42))
    def cerca(s,q,prova,lim):
        """gira la mano sull'attrezzo quanto basta per tenere il polso dritto (discesa liscia: niente scatti tra un fotogramma e l'altro)"""
        R0=dict(s.R);lim=A(lim)
        def costo(y):
            s.R=dict(R0);prova(lim*np.tanh(y));w=s.polso(q);return (w/22)**2+(max(0,w-24)/7)**2+.10*float(y@y)
        y=np.zeros(len(lim));c=costo(y);h=.25
        for _ in range(26):
            g=A([(costo(y+e)-costo(y-e))/(2e-3) for e in np.eye(len(lim))*1e-3]);n=np.linalg.norm(g)
            if n<1e-3:break
            while h>1e-3:
                z=y-g/n*h;k=costo(z)
                if k<c:y,c=z,k;h*=1.5;break
                h*=.5
            else:break
        s.R=dict(R0);prova(lim*np.tanh(y))
    def mano(s,q,T,f,l,polo=None,pugno=.6,p=None):
        e=1 if q=='S' else -1;f=nz(f);F=telaio(f,l)@telaio(*ASSE[q][:2]).T;o=PR[q] if p is None else p;X=M.pos(s.R,s.p);polo=(e*.55,-.75,-.45) if polo is None else polo
        M.ik(s.R,X,'bra'+q,'ava'+q,'man'+q,A(T)-F@o,polo);s.R['man'+q]=F;s.R['dit'+q]=F@asse(ASSE[q][1],-e*pugno);s.q=q
    def libera(s,q,T,f,l,polo=None,pugno=.6,p=None,lim=(.6,.6,.5)):
        """come mano, ma f e l sono solo una preferenza"""
        s.cerca(q,lambda x:(lambda K:s.mano(q,T,K@nz(f),K@nz(l),polo,pugno,p))(asse(A(0,1,0),x[0])@asse(A(1,0,0),x[1])@asse(A(0,0,1),x[2])),lim)
    def polso(s,q):
        """piega del polso in gradi"""
        a=s.R['ava'+q]@nz(J['man'+q]-J['ava'+q]);b=s.R['man'+q]@ASSE[q][0];return math.degrees(math.acos(max(-1,min(1,a@b))))
    def fine(s):return s.R,s.p
# --- pose di partenza
NE=M.clip('pick-up',12,0,.2)['f'][0]
def ritto(pS,pD,aS,aD,dx=0.,giu=.012,dz=0.):
    """in piedi: caviglie in pS e pD (x,z), punte aperte di aS e aD"""
    R=dict(NE[0]);p=A(NE[1]);p[0]=dx;p[2]=J['bacino'][2]+dz;p[1]=J['bacino'][1]-giu;y=J['pieS'][1];F={}
    for q,(x,z),a in(('S',pS,aS),('D',pD,-aD)):F[q]=(A(x,y,z),(math.sin(a)*.6,0,1),RY(a))
    P=Posa((R,p,F));P.piedi();return P.R,P.p,F
SIT=M.clip('sitting-idle',8)['f'][0];S0=(SIT[0],SIT[1],None);SEDH=float(SIT[1][1])-.10
X0=M.pos(*SIT);XN=M.pos(NE[0],NE[1])
STAN=ritto((.125,.10),(-.125,-.11),.30,.42)
def clip(durata,fps,fun,una=0):
    n=round(durata*fps);o=[]
    tr=[]
    for i in range(n+(1 if una else 0)):P=fun(i/n*durata,i/n);o.append(P.fine());tr.append(getattr(P,'tr',None))
    return dict(f=o,tr=tr if tr[0] else None,fps=n/durata,d=durata,n=len(o),v=0,una=una)
def chiavi(t,K):
    """valori ai tempi dati, raccordati senza spigoli (Hermite con pendenze limitate). K: [(t,dict)]"""
    T=[k[0] for k in K];o={}
    for c in K[0][1]:
        y=[];v=K[0][1][c]
        for k in K:v=k[1].get(c,v);y.append(v)
        m=[0.]*len(T);D=[(y[i+1]-y[i])/(T[i+1]-T[i]) for i in range(len(T)-1)]
        for i in range(1,len(T)-1):m[i]=0. if D[i-1]*D[i]<=0 else 2*D[i-1]*D[i]/(D[i-1]+D[i])
        i=max(0,min(len(T)-2,int(np.searchsorted(T,t,side='right'))-1));h=T[i+1]-T[i];x=min(1,max(0,(t-T[i])/h));o[c]=y[i]*(2*x**3-3*x*x+1)+h*m[i]*(x**3-2*x*x+x)+y[i+1]*(3*x*x-2*x**3)+h*m[i+1]*(x**3-x*x)
    return o
# --- canna: impugnatura in g, elevazione el e direzione az (gradi), mulinello sotto, manovella a sinistra
RM=.050;OFFM=(.015,-.085,.085)  # raggio della manovella; centro del mulinello: lungo la canna, sotto, a sinistra
def canna(el,az):
    el,az=math.radians(el),math.radians(az);d=A(cos(el)*sin(az),sin(el),cos(el)*cos(az));s=A(cos(az),0,-sin(az));u=np.cross(d,s);return d,u*(1 if u[1]*cos(el)-u[2]*sin(el)>=0 else -1),s
def pomello(g,d,u,s,fi):return g+d*(OFFM[0]+RM*cos(fi))+u*(OFFM[1]+RM*sin(fi))+s*OFFM[2]
P0=dict(gx=-.105,gy=1.075,gz=.275,el=36.,az=4.,roll=.32,bx=.0,by=0.,bz=0.,rz=0.,av=.05,la=0.,gi=-.10,te=.10,vo=.10,fi=.6,sin=0.,tx=0.,ty=0.,tz=0.,pu=1.35)
def costruisci(base,K,sed=0):
    """K: parametri; sin: 0 mano sinistra sulla manovella, 1 sul calcio, 2 libera in (tx,ty,tz)"""
    k=dict(P0);k.update(K);P=Posa(base);dp=A(0,0,0)
    if sed:dp=(X0['braS']+X0['braD']-XN['braS']-XN['braD'])/2+[0,.055,.03]
    P.bacino(k['bx']*(.4 if sed else 1),k['by']*(0 if sed else 1),k['bz']*(.4 if sed else 1),k['rz']*(.4 if sed else 1));P.busto(k['av']+(.02 if sed else 0),k['la'],k['gi'],k['te'],k['vo'],k.get('spD',0),k.get('spS',0));P.piedi()
    d,u,s=canna(k['el'],k['az']);g=A(k['gx'],k['gy'],k['gz'])+dp;P.tr=[*(g*1000),k['el']*10,k['az']*10,k['fi']*100];P.presa('D',g,d,u,k['roll'],polo=(-.45,-.9,-.35) if k['el']<100 else (-.75,-.5,.35))
    # sinistra
    m=k['sin'];q=[]
    def su_manovella(Q):Q.libera('S',pomello(g,d,u,s,k['fi']),nz(-s*.72+d*.62-u*.12),nz(u*.9+d*.25),(.75,-.7,-.15),1.7,p=PR['S']+ASSE['S'][0]*.018)
    def sul_calcio(Q):Q.presa('S',g-d*.27,d,u,-.45,polo=(.8,-.6,-.1),pugno=1.75,diag=math.radians(70))
    def libera(Q):
        T=A(k['tx'],k['ty'],k['tz'])+dp;f=nz(A(-.45,.10,.9) if T[1]>.75*(.7 if sed else 1) else A(.05,-.75,.65));Q.libera('S',T,f,A(-.15,.75,.2) if f[1]>-.5 else A(-.2,.5,.85),(.8,-.6,-.2),k['pu'])
    M3=[su_manovella,sul_calcio,libera];i=int(math.floor(m+1e-9));x=m-i
    if x<1e-6:M3[i](P)
    else:
        a,b=Posa((P.R,P.p,None)),Posa((P.R,P.p,None));M3[i](a);M3[i+1](b);Xa,Xb=M.pos(a.R,a.p),M.pos(b.R,b.p);Rm=lerpR(a.R['manS'],b.R['manS'],x);X=M.pos(P.R,P.p);T=Xa['manS']*(1-x)+Xb['manS']*x+A(.04,0,.02)*sin(pi*x);M.ik(P.R,X,'braS','avaS','manS',T,(.8,-.65,-.2));P.R['manS']=Rm;P.R['ditS']=lerpR(a.R['ditS'],b.R['ditS'],x)
    return P
C={}
def canneggia(suf,base,sed):
    f=lambda **k:costruisci(base,k,sed)
    def attesa(t,u):
        a=B2*u;g=lambda c,w:math.exp(-((t-c)/w)**2);tw=g(4.6,.16)+.8*g(5.25,.16);return f(bx=.016*sin(a),by=-.002*(1-cos(2*a)),rz=-.025*sin(a),av=.05+.010*(1-cos(a)),la=.02*sin(a),gi=-.10+.02*sin(a),te=.10+.02*sin(2*a),vo=.10*cos(a)+.03*sin(2*a),gy=P0['gy']+.004*sin(2*a)+.012*tw,el=36+.8*sin(2*a)+5.5*tw,fi=.6)
    C['p_attesa'+suf]=clip(8.,8,attesa)
    def guarda(t,u):
        k=chiavi(t,[(0,dict(vo=.10,te=.10,gi=-.10,el=36.)),(.7,dict(vo=.10)),(1.7,dict(vo=1.0,te=.0,gi=.03,el=33.)),(3.,dict(vo=1.08,te=.02)),(4.2,dict(vo=-.62,te=.03,gi=-.20,el=34.)),(5.3,dict(vo=-.68)),(6.4,dict(vo=.10,te=.10,gi=-.10,el=36.)),(7.,dict())]);return f(bx=.02*sin(B2*u),rz=-.03*sin(B2*u),**k)
    C['p_guarda'+suf]=clip(7.,9,guarda)
    def recupera(t,u):
        a=B2*u;return f(fi=.6-a*3,av=.08+.01*sin(a),la=.015*sin(3*a),te=.08,vo=.08+.05*sin(a),el=27+1.5*sin(3*a+1)+2.*sin(a),gy=P0['gy']+.006*sin(3*a),bx=.006*sin(a))
    C['p_recupera'+suf]=clip(1.8,16,recupera)
    hi=0. if not sed else -.04
    L=[(0,dict(P0)),(.55,dict(gx=-.17,gy=1.13,gz=.25,el=78.,az=-6.,gi=-.30,av=-.02,sin=1.,te=.0,vo=.22,bz=-.02,bx=-.02,roll=.45)),(1.05,dict(gx=-.285,gy=1.47+hi,gz=.10,el=158.,az=-12.,gi=-.42,av=-.12,te=.02,vo=.34,bz=-.055,bx=-.03,roll=.9)),(1.17,dict(gx=-.27,gy=1.51+hi,gz=.17,el=140.,gi=-.34,av=-.09,bz=-.035)),(1.30,dict(gx=-.17,gy=1.50+hi,gz=.40,el=72.,az=0.,gi=-.06,av=.08,vo=.12,bz=.03,bx=.01,roll=.45)),(1.44,dict(gx=-.10,gy=1.30,gz=.49,el=26.,gi=.02,av=.15,te=-.05,vo=.02,bz=.05,roll=.30)),(2.15,dict(gx=-.10,gy=1.24,gz=.47,el=33.,az=3.,av=.11,te=-.08,vo=.04,bz=.04,sin=1.)),(3.1,dict(P0))]
    C['p_lancia'+suf]=clip(3.1,20,lambda t,u:f(**chiavi(t,L)),1)
    L0=dict(P0,gx=-.10,gy=1.12,gz=.27,el=64.,az=2.,av=-.07,gi=-.06,te=.10,vo=.06,bz=-.045,by=-.035,roll=.42)
    C['p_ferra'+suf]=clip(1.,18,lambda t,u:f(**chiavi(t,[(0,dict(P0)),(.10,dict(el=30.,gy=1.06,gz=.32)),(.32,dict(L0,el=84.,gy=1.24,gz=.20,av=-.15,bz=-.07)),(.55,dict(L0,el=74.,gy=1.18)),(1.,dict(L0))])),1)
    def lotta(t,u):
        a=B2*u;k=.5-.5*cos(a);v=dict(L0);v.update(el=64+15*(sin(a)*.65+.10*sin(3*a)),gy=1.12+.05*sin(a),gz=.27-.03*sin(a),av=-.07-.05*sin(a),bz=-.045-.012*sin(a),la=.03*sin(2*a),az=2+5*sin(a+.7)-5*sin(.7),fi=.6-B2*3*float(ss(.42,.98,u)),gi=-.06+.03*sin(a));return f(**v)
    C['p_lotta'+suf]=clip(2.6,15,lotta)
    H=[(0,dict(L0,tx=.24,ty=1.10,tz=.34)),(.8,dict(el=78.,gy=1.20,gz=.24,gx=-.16,az=10.,sin=0.)),(1.55,dict(el=80.,az=14.,gy=1.22,sin=2.,tx=.20,ty=1.20,tz=.37,te=.0,vo=.20,av=-.02,bz=-.02,pu=.5)),(1.9,dict(tx=.16,ty=1.19,tz=.35,pu=1.25)),(2.6,dict(el=68.,gy=1.12,tx=.12,ty=1.12,tz=.32,te=.28,vo=.16,av=.03)),(3.5,dict(tx=.12,ty=1.13,tz=.33,te=.30)),(4.35,dict(el=52.,az=2.,gx=-.20,gy=1.02 if not sed else 1.05,tx=.40,ty=.62 if not sed else .74,tz=.30,av=.34,la=.20,gi=.22,te=.24,vo=.36,by=-.05,bx=.03)),(4.6,dict(pu=.3)),(5.3,dict(P0,tx=.40,ty=.80,tz=.30,pu=.6)),(5.9,dict(P0))]
    # la mano sinistra passa da libera (2) a manovella (0) senza toccare il calcio
    def salpa(t,u):
        k=chiavi(t,H);s=k['sin']
        if t<1.6:s=2*float(ss(.75,1.45,t))
        elif t>4.6:s=2*(1-float(ss(4.75,5.7,t)))
        else:s=2.
        return passaggio(base,k,s/2,sed)
    C['p_salpa'+suf]=clip(5.9,15,salpa,1)
def passaggio(base,k,x,sed):
    """dalla manovella (x=0) alla mano libera (x=1)"""
    if x<1e-6:return costruisci(base,dict(k,sin=0.),sed)
    if x>1-1e-6:return costruisci(base,dict(k,sin=2.),sed)
    a=costruisci(base,dict(k,sin=0.),sed);b=costruisci(base,dict(k,sin=2.),sed);Xa,Xb=M.pos(a.R,a.p),M.pos(b.R,b.p);Rm=lerpR(a.R['manS'],b.R['manS'],x);dt=lerpR(a.R['ditS'],b.R['ditS'],x);T=Xa['manS']*(1-x)+Xb['manS']*x+A(.05,0,.03)*sin(pi*x);X=M.pos(a.R,a.p);M.ik(a.R,X,'braS','avaS','manS',T,(.8,-.65,-.2));a.R['manS']=Rm;a.R['ditS']=dt;return a
canneggia('',STAN,0);canneggia('_s',S0,1)
# --- voga: chi rema siede col dorso alla prua; scalmi in (+-.851, SY, .42) dalla figura, 66 cm di remo dentro
SY=SEDH+.005+(.5725+.045-.333);AL=.66;FU=3.05-AL-.075;ACQ=SEDH+.005-.333+.05
def rema(t,u):
    a=B2*u;th=math.radians(3.5+19.5*cos(a));inn=max(0,sin(a));k=float(ss(-.25,.35,sin(a)));y=(-.11*k+.17*(1-k));fi=math.asin((SY-ACQ-y)/FU);P=Posa(S0);l=.5+.5*cos(a+.35);P.busto(-.20+.64*l,0,0,.10-.36*l,.10*sin(a*1.),spD=.05*(1-l),spS=.05*(1-l))
    for q,e in(('S',1),('D',-1)):
        g=A(e*(.851-AL*cos(th)*cos(fi)),SY+AL*sin(fi),.42+AL*sin(th)*cos(fi));d=nz(A(e*.851,SY,.42)-g);P.presa(q,g,-d*1.,A(0,1,.0),0.,polo=(e*.55,-.85,-.15),pugno=1.5,diag=math.radians(90)) if 0 else P.libera(q,g,nz(A(-e*.12,-.10+.10*l,1.)),A(-e*1.,.30,-.10),(e*.6,-.8,-.2),1.5,lim=(.4,.6,.15))
    return P
C['p_rema']=clip(3.,15,rema)
# --- timone: seduto di fianco sulla panca di poppa, mano destra sulla barra
def locale(p,pos,h):c,s=cos(-h),sin(-h);x,y,z=A(p)-A(pos);return A(x*c+z*s,y,-x*s+z*c)
POSTI=dict(p_timone=((.50,.378-SEDH-.005,-1.80),-pi/2+.60,(0,.99,-1.855)),p_barra=((.36,.04,-1.80),-1.10,(0,1.21,-2.375)))
def timone(base,nome,vis):
    pos,h,gr=POSTI[nome];g=locale(gr,pos,h);d=nz(locale(A(gr)+[0,-.06,-.5],pos,h)-g)
    def presa(P,g,e,rl):P.presa('D',g,d*e,A(0,1,0),rl,polo=(-.6,-.9,-.35),pugno=1.4,diag=math.radians(72))
    best=1e9
    for e in(1,-1):  # verso e giro del pugno sulla barra: si sceglie una volta sola quello che piega meno il polso
        for rl in np.arange(-3,3,.75):
            P=Posa(base);P.busto(.04,0,.10);P.piedi();presa(P,g,e,rl);w=P.polso('D')
            if w<best:best,sc=w,(e,rl)
    def fun(t,u):
        a=B2*u;P=Posa(base);w=chiavi(t,[(0,dict(v=vis,te=.0)),(2.4,dict(v=vis+.10)),(3.4,dict(v=vis-.75,te=.05)),(4.6,dict(v=vis-.8)),(5.6,dict(v=vis,te=.0)),(8.,dict())]);P.bacino(.008*sin(a),0,0,-.012*sin(a));P.busto(.04+.012*sin(a),-.03*sin(a),.10-.02*sin(a),w['te'],w['v'],spD=.03);P.piedi();g1=g+A(.012*sin(a*2),0,.008*sin(a));presa(P,g1,*sc)
        if base[2] is None:P.libera('S',(.165,P.p[1]+.135,.36),nz(A(-.22,-.28,.92)),A(-.95,.2,0),(.85,-.45,-.3),.55,p=PR['S']*.7+ASSE['S'][2]*.012)
        else:P.libera('S',(.235,P.p[1]-.07,.16),nz(A(-.10,-.80,.58)),A(-.35,.45,.8),(.8,-.1,-.6),.8)
        return P
    return fun
C['p_timone']=clip(8.,8,timone(S0,'p_timone',.55))
C['p_barra']=clip(8.,8,timone(ritto((.14,.03),(-.13,-.03),.25,.30),'p_barra',.62))
def ruota(t,u):  # in piedi alla ruota (centro 0,.66,.42 dai piedi, raggio .43)
    a=B2*u;P=Posa(ritto((.15,-.02),(-.15,-.03),.28,.28,giu=.02));ro=.10*sin(a)+.05*sin(2*a+1)-.05*sin(1);w=chiavi(t,[(0,dict(v=0.,te=.0)),(2.,dict(v=.05)),(3.2,dict(v=.7,te=-.18)),(4.6,dict(v=.6,te=-.25)),(5.8,dict(v=-.3,te=.02)),(7.,dict(v=0.,te=0.)),(9.,dict())]);P.bacino(.02*sin(a),0,-.02,-.03*sin(a));P.busto(.16,-.05*ro,.10*ro,w['te']-.10,w['v']);P.piedi()
    for q,e in(('S',1),('D',-1)):th=math.radians(46)*e-ro;c=A(sin(th)*.43,.66+cos(th)*.43,.40);tg=A(cos(th),-sin(th),0)*-e;P.presa(q,c,tg,A(0,.35,-1.),0.,polo=(e*.6,-.8,-.3),pugno=1.4,diag=math.radians(80))
    return P
C['p_ruota']=clip(9.,8,ruota)
# --- rete salpata a mano sopra il bordo (bordo a 62 cm davanti, 59 cm di quota): una mano tira mentre l'altra torna a prendere
def rete_bordo(t,u):
    a=B2*u;P=Posa(ritto((.15,.24),(-.15,.10),.20,.30,giu=.045,dz=.10));P.bacino(.02*sin(a),-.01*cos(2*a),.02*cos(2*a),-.03*sin(a));P.busto(.40+.05*cos(2*a),.05*sin(a),.16*cos(a),-.05,.05*sin(a),spS=.04*cos(a),spD=-.04*cos(a));P.piedi()
    for q,e,f in(('S',1,0.),('D',-1,.5)):
        w=(u+f)%1;T=w/.58 if w<.58 else 1-(w-.58)/.42;T=float(ss(0,1,T)) if w>=.58 else T*.6+.4*float(ss(0,1,T));al=sin(pi*(w-.58)/.42) if w>.58 else 0.;z=.76-.46*T;y=.80+.16*sin(pi*min(1,T*1.1))*.6-.02*T+.10*al;P.libera(q,A(e*(.12+.05*al),y,z),nz(A(-e*.25,-.38+.22*T,1.-.1*T)),nz(A(-e*.80,.45,.25)),(e*.7,-.65,-.3),1.65 if w<.60 or w>.96 else .55)
    return P
C['p_salpa_rete']=clip(1.8,14,rete_bordo)
# --- controlli: piega dei polsi e salto all'inizio e alla fine
for n,c in C.items():
    w={'S':[],'D':[]}
    for R,p in c['f']:
        P=Posa((R,p,None));[w[q].append(P.polso(q)) for q in'SD']
    print('%-14s %.1fs %3d f  polso S max %3.0f medio %3.0f  D max %3.0f medio %3.0f'%(n,c['d'],c['n'],max(w['S']),np.mean(w['S']),max(w['D']),np.mean(w['D'])))
def pacco(a,b=2):
    a=np.asarray(np.round(a),dtype=np.int64);n,c=a.shape;d=np.diff(a,axis=0,prepend=np.zeros((1,c),np.int64));z=((d<<1)^(d>>63)).astype(np.uint64);B=np.concatenate([((z[:,k]>>np.uint64(8*q))&np.uint64(255)).astype(np.uint8) for q in range(b) for k in range(c)]);k=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=n,c=c,b=b,d=base64.b64encode(k.compress(B.tobytes())+k.flush()).decode())
rg=[];cl={};r=0
for n,c in C.items():a=M.pacco(c);cl[n]=[r,len(a),round(c['fps'],3),0,c['una']];rg.append(a);r+=len(a)
a=np.concatenate(rg);k=len(OSSA)*3;v=lambda x:[round(float(y),4) for y in x]
json.dump(dict(clip=cl,n=r,q=pacco(a[:,:k]*4095),b=pacco(a[:,k:]*4000),presa={q:v(PR[q]) for q in'SD'},asse={q:[v(cos(DIAG)*ASSE[q][0]+sin(DIAG)*ASSE[q][1]),v(-sin(DIAG)*ASSE[q][0]+cos(DIAG)*ASSE[q][1])] for q in'SD'},
 canne={n:pacco(A(c['tr'])) for n,c in C.items() if c['tr']},posti={n:[v(p),round(h,4)] for n,(p,h,_) in POSTI.items()},rilascio=1.27,mulinello=[*OFFM,RM],sedh=round(SEDH,4)),open(sys.argv[2],'w'),separators=(',',':'));print(sys.argv[2],os.path.getsize(sys.argv[2])//1024,'KB',r,'righe')
if len(sys.argv)>3:
    sel=sys.argv[4:] or list(C);moti.disegna(M,[(n,C[n]) for n in sel],sys.argv[3],k=12,W=150,H=230,ry=1.0)
