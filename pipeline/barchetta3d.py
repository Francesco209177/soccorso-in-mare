"""La prima barca: motobarca aperta di 6,3 metri con consolle e fuoribordo, tutta modellata qui. Scrive barchetta.json (stesso archivio della canna).
La pelle dello scafo e' quella del peschereccio rimpicciolita (KX KY KZ OY): cosi' il mare la buca e la bagna con le stesse formule.
uso: python barchetta3d.py cartella_uscita cartella_tmp python_con_bpy meshoptimizer [veloce]"""
import sys,os,json,zlib,base64,subprocess,math
import numpy as np
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
from sub_kit import *
OUT,TMP,BPY,MESHOPT=sys.argv[1:5];VEL='veloce' in sys.argv;os.makedirs(TMP,exist_ok=True)
MAT='pelle occhio muta testa mano luce scafo fondo riga coperta gomma acciaio allu motore motgri cuscino vetro schermo strum corda cima parab plastica legno accento rosso verde bianco rete frigo targa tanica blu sughero ottone'.split();MI={m:i for i,m in enumerate(MAT)}
sg_=lambda v,e:np.sign(v)*abs(v)**e
KX,KY,KZ,OY=.358,.27,.285,.10
PZ=[]
def ar_(nome,q,mat,ang=38,tono=1.):
    P,F,u=q;P=np.asarray(P,float);P2,Tr,u2,Nn,o=spigoli(P,F,np.asarray(u,float),ang);PZ.append(dict(n=nome,P=P2,T=Tr,u=u2,N=Nn,W=None,m=np.full(len(P2),MI[mat]),t=np.broadcast_to(tono,(len(P),))[o]))
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------- forma dello scafo, come in index.src.html
HL,KE=11,-1.9
zBow=lambda y:8.3+2.9*np.clip((y-KE)/5.8,0,1)**.8
sheer_=lambda t:1.65+2.25*np.clip((t-.35)/.65,0,1)**2+.3*(1-t)**2
def halfW(t,y):v=np.clip((y-KE)/(sheer_(t)-KE),0,1);b=np.clip((t-.45)/.55,0,1);return 3.3*(.84+.16*sst(0,.35,t))*np.maximum(0,1-b**2.6)**.75*v**(.26+(.8-.26)*b**1.3)
Yk=lambda y:(y-OY)/KY   # quota barchetta -> quota del modello grande
def fianco(t,y,s=1,e=0.):  # punto della pelle a frazione t, quota vera y; e verso fuori
    Y=Yk(np.asarray(y,float));t=np.asarray(t,float);return np.stack([s*(halfW(t,Y)*KX+e),np.broadcast_to(y,Y.shape)+0*t,(-HL+(zBow(Y)+HL)*t)*KZ],-1)
orlo=lambda t:sheer_(np.asarray(t,float))*KY+OY     # quota del bordo
KEEL=KE*KY+OY
def tz(z,y):Y=Yk(y);return np.clip((z/KZ+HL)/(zBow(Y)+HL),0,1)
def maglia(P,uv=None,inv=False,sc=.3):
    P=np.asarray(P,float);n,m=P.shape[:2]
    if uv is None:
        a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2).mean(1))];b=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2).mean(0))];uv=np.stack(np.meshgrid((a-a[-1]/2)*sc,(b-b[-1]/2)*sc,indexing='ij'),-1)
    return P.reshape(-1,3),griglia(n-1,m-1,inv=inv),np.asarray(uv,float).reshape(-1,2)
def doppia(n,f,mat,**k):  # stessa pezza a destra e a sinistra
    for s in(1,-1):ar_(n,maglia(f(s),inv=s>0),mat,**k)
def tubi(n,C,r,mat,k=8,N=None,**q):C=np.asarray(C,float);C=curva(C,N) if N else C;ar_(n,tubo(C,r,k,**q),mat,ang=70)
def box(n,o,h,mat,r=.012,seg=2,ax=None,ang=50):q=scatola(*h,min(r,min(h)*.95),seg);q=(q[0],q[1],q[2]*.3);ar_(n,tra(q,o,*(ax or((1,0,0),(0,1,0),(0,0,1)))),mat,ang=ang)
def torn(n,pr,mat,o=(0,0,0),A=None,seg=24,ang=40,cap=(1,1)):ar_(n,tra(lathe(pr,seg,cap),o,*(A or((1,0,0),(0,1,0),(0,0,1)))),mat,ang=ang)
SU_=((1,0,0),(0,0,-1),(0,1,0)) # asse del tornio in alto
VX=((0,1,0),(0,0,1),(1,0,0))
def anello(n,R,r,mat,o,A,seg=36,m=8,sx=1.,sy=1.,a0=0.,a1=2*PI):
    a=np.linspace(a0,a1,seg+1);b=np.arange(m)/m*2*PI;S=np.stack([np.stack([np.cos(a)*(R+math.cos(q)*r)*sx,np.sin(a)*(R+math.cos(q)*r)*sy,a*0+math.sin(q)*r],-1) for q in b],1);ar_(n,tra(loft(S,None,(0,0) if a1-a0>6.28 else(1,1)),o,*A),mat,ang=70)
def vitesu(n,P,mat='acciaio',r=.006):
    for p in P:torn(n,[(r,-.002),(r,.0012),(r*.7,.0022),(r*.35,.0022),(r*.3,.0008)],mat,p,SU_,10,35,(0,1))
B='bar'
# ---------- pelle esterna: antivegetativa, bianco, riga
T=np.r_[np.linspace(0,.5,22),np.linspace(.52,.9,24),np.linspace(.91,1,16)];LG=.005  # linea di galleggiamento dipinta
def pezza(y0,y1,m,e=0.):
    def f(s):
        a,b=[(q(T) if callable(q) else np.full(len(T),q)) for q in(y0,y1)];b=np.maximum(b,a);v=np.linspace(0,1,m)
        return np.stack([fianco(T,a+(b-a)*w,s,e) for w in v],1)
    return f
doppia(B,pezza(KEEL+.0015,LG,9),'fondo');doppia(B,pezza(LG,LG+.045,2,.0008),'riga');doppia(B,pezza(LG+.045,lambda t:orlo(t)-.150,7),'scafo');doppia(B,pezza(lambda t:orlo(t)-.150,lambda t:orlo(t)-.085,3,.0008),'riga');doppia(B,pezza(lambda t:orlo(t)-.085,lambda t:orlo(t),3),'scafo')
# pattini longitudinali sotto e uno spigolo sopra l'acqua che butta fuori gli spruzzi
for y0,w,t1 in((-.16,.022,.93),(.085,.034,.975)):
    for s in(1,-1):
        t=np.linspace(.0,t1,70);P=fianco(t,y0+.16*sst(.5,1,t)*(1 if y0>0 else .8),s,.0);k=np.r_[np.ones(60),np.linspace(1,.05,10)]
        S=np.stack([np.stack([P[:,0]+s*a*w*k,P[:,1]+b*k,P[:,2]],-1) for a,b in((-.4,.030),(.9,.004),(1.,-.004),(.9,-.010),(-.4,-.012))],1);ar_(B,loft(S,None,(1,1)),'scafo' if y0>0 else 'fondo',ang=32)
# chiglia
tubi(B,[(0,KEEL-.004,z) for z in np.linspace(-3.10,2.25,30)]+[(0,KEEL+.02,2.40)],.022,'fondo',8)
# ---------- specchio di poppa, con lo scalino per il motore
ZP=-HL*KZ;yo=float(orlo(0))
v=np.linspace(KEEL+.002,yo,14)
S=[];
for y in v:w=float(halfW(0.,Yk(y))*KX);S.append([(x*w,y,ZP) for x in np.linspace(-1,1,13)])
ar_(B,maglia(np.array(S)),'scafo')   # guarda verso poppa
box(B,(0,.30,ZP-.018),(.21,.20,.018),'plastica',.01)       # piastra del motore
for s in(1,-1):
    box(B,(s*.72,-.06,ZP-.045),(.15,.006,.055),'acciaio',.004);tubi(B,[(s*.72,.05,ZP-.02),(s*.72,-.05,ZP-.075)],.011,'acciaio',8)  # flap
    box(B,(s*.62,.40,ZP-.012),(.055,.035,.012),'plastica',.008)
torn(B,[(.030,0),(.030,.010),(.020,.013),(.018,-.01)],'acciaio',(.45,.13,ZP),((1,0,0),(0,-1,0),(0,0,-1)),18);torn(B,[(.022,0),(.022,.008),(.014,.010),(.012,-.01)],'plastica',(-.45,.16,ZP),((1,0,0),(0,-1,0),(0,0,-1)),16)
# scaletta da bagno ripiegata, a sinistra
for d in(-.13,.13):tubi(B,[(.80+d,.44,ZP-.03),(.80+d,.42,ZP-.09),(.80+d,.10,ZP-.10),(.80+d,.05,ZP-.09)],.0125,'acciaio',8,16)
for y in(.14,.25,.36):tubi(B,[(.67,y,ZP-.10),(.93,y,ZP-.10)],.0125,'acciaio',8);box(B,(.80,y+.012,ZP-.10),(.11,.005,.028),'gomma',.004)
# ---------- bordo: bottazzo di gomma con filetto inox, piatto di coperta, murata interna
Tb=np.linspace(0,.995,90);LAR=lambda t:.165-.055*sst(.55,.95,t)
for s in(1,-1):
    P=fianco(Tb,orlo(Tb),s);P[:,1]-=.018;P[:,0]+=s*.004;c=np.array([(math.cos(a)*.024,math.sin(a)*.021) for a in np.linspace(0,2*PI,12,False)])
    ar_(B,tubo(P,1.,12,sez=c,su=(0,1,0)),'gomma',ang=70);Q=P.copy();Q[:,0]+=s*.0215;ar_(B,tubo(Q,1.,8,sez=c[::2][:,::1]*[.30,.34] if 0 else np.array([(math.cos(a)*.0065,math.sin(a)*.0085) for a in np.linspace(0,2*PI,8,False)]),su=(0,1,0)),'acciaio',ang=70)
def inte(t,y,s,e=0.):  # murata interna
    p=fianco(t,y,s);w=np.maximum(np.abs(p[...,0])-LAR(np.asarray(t))-e,.015);p[...,0]=s*w;return p
DEN=lambda z,y,m=.035:float(halfW(tz(z,y),Yk(y))*KX)-m   # mezza larghezza utile dentro la pelle, a quota y
ZG0,ZG1=-2.52,1.62;t0,t1=float(tz(ZG0,.5)),float(tz(ZG1,.65));PAV=.05
Tc=np.linspace(t0,t1,44)
for s in(1,-1):
    o=orlo(Tc);A=fianco(Tc,o,s);D=inte(Tc,o,s);r=[]
    for k,(a,dy) in enumerate(((0,0),(.06,.010),(.5,.018),(.92,.013),(1,.002),(1.0,-.012),(.93,-.034))):q=A+(D-A)*a;q=q.copy();q[:,1]+=dy;r.append(q)
    ar_(B,maglia(np.stack(r,1),inv=s>0),'scafo',ang=50)
    # murata con la tasca porta oggetti
    ys=[lambda t:orlo(t)-.034,lambda t:orlo(t)-.12,lambda t:np.full(len(t),.30),lambda t:np.full(len(t),.12),lambda t:np.full(len(t),PAV+.03),lambda t:np.full(len(t),PAV)];es=[.012,.004,.004,.012,.03,.07]
    def strato(y,e):
        a=inte(Tc,orlo(Tc),s,e);yy=y(Tc);z=inte(Tc,orlo(Tc),s)[:,2];x=np.minimum(np.abs(a[:,0]),[DEN(q,w) for q,w in zip(z,yy)]);return np.stack([s*np.maximum(x,.02),yy,z],-1)
    ar_(B,maglia(np.stack([strato(y,e) for y,e in zip(ys,es)],1),inv=s>0),'scafo',ang=60)
    zz=np.linspace(-1.75,.95,28);X=np.array([min(abs(inte(tz(z,.55),orlo(tz(z,.55)),1)[0]),DEN(z,.18,.02)) for z in zz]);  # mensola con sponda
    for a,b,m in((-.012,.0,'scafo'),):
        S=np.stack([np.stack([s*(X-dx),np.full(28,y),zz],-1) for dx,y in((.0,.20),(.085,.20),(.095,.21),(.095,.255),(.085,.262),(.075,.255),(.075,.222),(.0,.222))],1);ar_(B,loft(S,None,(1,1)),m,ang=40)
    # canna di scorta e mezzo marinaio nella mensola
    if s>0:
        tubi(B,[(s*(X[3]-.045),.245,-1.45),(s*(X[14]-.045),.262,-.1),(s*(X[-3]-.05),.30,.86)],.011,'allu',8,20);C=curva([(s*(X[-3]-.05),.30,.86),(s*(X[-3]-.05),.31,.92),(s*(X[-3]-.02),.335,.945),(s*(X[-3]-.05),.36,.93)],14);tubi(B,C,.007,'accento',8)
    # portacanne a incasso e bitte
    for z in(-1.95,-.95,.55):
        t=float(tz(z,.6));p=fianco(t,float(orlo(t)),s);q=(p[0]-s*LAR(t)*.52,p[1]+.017,z);a=nor(np.array([s*.24,1.,-.20]));x,y,_=base(a);torn(B,[(.036,-.004),(.036,.003),(.030,.007),(.0235,.007),(.0220,-.12),(0,-.12)],'acciaio',q,(x,y,a),22,40,(0,0))
    for z in(-2.30,1.30):
        t=float(tz(z,.6));p=fianco(t,float(orlo(t)),s);q=np.array([p[0]-s*LAR(t)*.50,p[1]+.018,z]);
        for d in(-.030,.030):torn(B,[(.014,0),(.010,.006),(.010,.030)],'acciaio',q+[0,0,d],SU_,12)
        tubi(B,[q+[0,.030,-.095],q+[0,.036,-.05],q+[0,.034,0],q+[0,.036,.05],q+[0,.030,.095]],np.interp(np.arange(16),[0,2,8,13,15],[.004,.010,.0125,.010,.004]),'acciaio',10,16)
# pavimento antisdrucciolo, a due pannelli, con canaletta
zz=np.linspace(ZG0,ZG1,40);W=np.array([min(abs(inte(tz(z,.55),orlo(tz(z,.55)),1)[0])-.07,DEN(z,PAV)) for z in zz]);W=np.maximum(W,.02)
ar_(B,maglia(np.stack([np.stack([W*a,np.full(40,PAV-(.012 if abs(a)>.96 else 0)),zz],-1) for a in(-1,-.955,-.95,-.5,0,.5,.95,.955,1)],1),sc=.5),'coperta',ang=30)
for z0,z1 in((-2.25,-1.35),(.75,1.45)):  # botole
    w=.26;anello(B,1,.004,'plastica',(0,PAV+.002,(z0+z1)/2),((1,0,0),(0,0,1),(0,1,0)),4,6,w*1.414,(z1-z0)/2*1.414) if 0 else None
    for a,b in(((-w,z0),(w,z0)),((w,z0),(w,z1)),((w,z1),(-w,z1)),((-w,z1),(-w,z0))):box(B,((a[0]+b[0])/2,PAV+.001,(a[1]+b[1])/2),(abs(a[0]-b[0])/2+.005,.0022,abs(a[1]-b[1])/2+.005),'plastica',.002)
    torn(B,[(.032,0),(.032,.003),(.024,.004),(.022,.001),(0,.001)],'acciaio',(w-.07,PAV+.001,z1-.07),SU_,20)
# ---------- poppa: gavone con cuscino, davanti al motore
yb=yo-.16;wb=float(abs(inte(tz(-2.6,.5),orlo(tz(-2.6,.5)),1)[0]))
def paratia(z,y0,y1,s0=1,mat='scafo',inv=False,m=13):
    r=[]
    for y in np.linspace(y0,y1,6):w=float(halfW(tz(z,y),Yk(y))*KX)-.02;r.append([(x*w,y,z) for x in np.linspace(-1,1,m)])
    ar_(B,maglia(np.array(r),inv=inv),mat)
paratia(-2.52,PAV-.01,yb,mat='scafo',inv=True)   # guarda verso prua
r=[];
for z in np.linspace(-2.54,ZP+.03,8):w=float(halfW(tz(z,yb),Yk(yb))*KX)-.015;r.append([(x*w,yb,z) for x in np.linspace(-1,1,15)])
ar_(B,maglia(np.array(r),inv=True),'scafo')
for x in(-.62,.62):box(B,(x,yb+.030,-2.71),(.29,.030,.155),'cuscino',.028,4);tubi(B,[(x-.27,yb+.050,-2.565),(x+.27,yb+.050,-2.565)],.004,'riga',6)
box(B,(0,yb+.012,-2.72),(.27,.012,.17),'coperta',.01)
r=[];  # interno dello specchio
for y in np.linspace(yb,yo,3):w=float(halfW(0,Yk(y))*KX)-.01;r.append([(x*w,y,ZP+.045) for x in np.linspace(-1,1,13)])
ar_(B,maglia(np.array(r),inv=True),'scafo')
w=float(halfW(0,Yk(yo))*KX);S=np.array([[(x*w,yo+dy,ZP+dz) for x in np.linspace(-1,1,15)] for dz,dy in((0,0),(.006,.012),(.024,.016),(.040,.012),(.046,0))]);ar_(B,maglia(S),'scafo',ang=50)
# ---------- prua: ponte rialzato, gavone dell'ancora, musone
zf=np.r_[np.linspace(ZG1,2.4,14),np.linspace(2.5,3.17,14)];r=[]
for z in zf:
    t=float(tz(z,.9));y=float(orlo(t));t=float(tz(z,y));y=float(orlo(t));w=max(float(abs(fianco(t,y)[0]))-.004,.004);r.append([(x*w,y+.018*(1-x*x)+.004,z) for x in np.linspace(-1,1,15)])
r=np.array(r);ar_(B,maglia(r),'scafo',ang=50);R2=r[1:-7]*[.80,1,1]+[0,.0035,0];ar_(B,maglia(R2,sc=.5),'coperta',ang=50)
yf=float(r[0][7][1]);Zr=[];
for y in np.linspace(PAV-.01,yf-.004,6):w=float(halfW(tz(ZG1,y),Yk(y))*KX)-.02;Zr.append([(x*w,y+(.0 if y<yf-.02 else .0),ZG1) for x in np.linspace(-1,1,13)])
Zr=np.array(Zr);Zr[-1]=r[0][np.linspace(0,14,13).round().astype(int)];ar_(B,maglia(Zr),'scafo')   # guarda verso poppa
box(B,(0,.36,ZG1-.006),(.25,.17,.008),'plastica',.01);box(B,(0,.36,ZG1-.014),(.23,.15,.006),'scafo',.008);torn(B,[(.020,0),(.020,.006),(.012,.010),(0,.010)],'acciaio',(.18,.36,ZG1-.018),((1,0,0),(0,1,0),(0,0,-1)),16)
yh=lambda z:float(np.interp(z,zf,r[:,7,1]))
anh=[(x,yh(z)+.006,z) for x,z in((-.20,2.18),(.20,2.18),(.13,2.62),(-.13,2.62),(-.20,2.18))];tubi(B,anh,.0045,'plastica',6);torn(B,[(.026,0),(.026,.004),(.016,.005),(0,.004)],'acciaio',(0,yh(2.27)+.006,2.27),SU_,18)
box(B,(0,yh(3.0)+.018,3.06),(.045,.012,.17),'acciaio',.006);
for s in(1,-1):box(B,(s*.040,yh(3.05)+.040,3.12),(.004,.032,.10),'acciaio',.003)
torn(B,[(.012,-.034),(.024,-.030),(.014,0),(.024,.030),(.012,.034)],'gomma',(0,yh(3.1)+.030,3.20),VX,16)
# ancora a delta sul musone
q=np.array([0,yh(3.1)+.052,3.10]);tubi(B,[q+[0,.012,-.34],q+[0,.010,-.1],q+[0,.0,.09],q+[0,-.03,.17]],.0125,'allu',8,12)
for s in(1,-1):ar_(B,loft(np.array([[q+[s*.010,-.045,.175],q+[s*.014,-.012,.165],q+[s*.012,-.02,.13]],[q+[s*.075,-.095,.135],q+[s*.080,-.068,.128],q+[s*.074,-.075,.10]],[q+[s*.115,-.16,.03],q+[s*.118,-.150,.028],q+[s*.112,-.152,.02]]]),None,(1,1)),'allu',ang=30)
tubi(B,[q+[0,.012,-.34],q+[.03,-.002,-.42],q+[-.02,-.004,-.50],q+[0,-.010,-.62]],.008,'acciaio',7,18)
torn(B,[(.030,0),(.030,.010),(.012,.016),(.012,.045),(.026,.050),(.026,.058),(0,.060)],'acciaio',(0,yh(2.0)+.004,1.98),SU_,18)
# tubo di prua (battagliola)
tr=np.linspace(.60,.965,15);
for s in(1,-1):
    P=fianco(tr,orlo(tr),s);P[:,0]-=s*np.minimum(.055,np.abs(P[:,0])*.5);h=.20*sst(.60,.70,tr)+.02;h[0]=.0;Pa=P+np.c_[0*h,h,0*h];tubi(B,np.r_[Pa,[[0,Pa[-1,1]+.012,3.235]]] if s>0 else np.r_[Pa,[[0,Pa[-1,1]+.012,3.235]]],.0130,'acciaio',10,70)
    for i in(3,7,11):tubi(B,[P[i]+[0,.010,0],P[i]+[0,h[i],0]],.0105,'acciaio',8);torn(B,[(.026,0),(.026,.005),(.014,.010)],'acciaio',P[i]+[0,.012,0],SU_,14)
# fanali di via e fanale bianco a poppa
for s,m in((1,'rosso'),(-1,'verde')):
    t=.93;p=fianco(t,float(orlo(t)),s);box(B,(p[0]*.62,p[1]+.034,p[2]-.02),(.020,.018,.034),'plastica',.008);box(B,(p[0]*.62+s*.012,p[1]+.036,p[2]-.004),(.014,.012,.026),m,.008,3)
tubi(B,[(-.98,yo-.02,ZP+.10),(-.98,yo+.62,ZP+.02)],.010,'acciaio',8);torn(B,[(.020,0),(.020,.012),(.016,.016),(.016,.045)],'plastica',(-.98,yo+.61,ZP+.02),SU_,14);torn(B,[(.015,0),(.0155,.022),(.010,.030),(0,.032)],'bianco',(-.98,yo+.655,ZP+.02),SU_,14);torn(B,[(.019,0),(.019,.006),(0,.012)],'plastica',(-.98,yo+.687,ZP+.02),SU_,14)
# ---------- consolle
CX,CZ=0.,.42;wC,hC=.36,1.02
S=[]
for y,z0,z1,w in((PAV,-.22,.36,.365),(.10,-.22,.36,.36),(.40,-.205,.345,.355),(.78,-.185,.30,.35),(.86,-.180,.28,.345)):
    c=arro([(-w,z0),(w,z0),(w,z1-.10),(w*.72,z1),(-w*.72,z1),(-w,z1-.10)],3,.22);S.append(np.c_[c[:,0]+CX,np.full(len(c),y),c[:,1]+CZ])
ar_(B,loft(S,None,(0,0)),'scafo',ang=50)
S=[]  # cruscotto inclinato
for f,(y,z0,z1,w) in enumerate(((.86,-.180,.28,.345),(.93,-.165,.255,.340),(1.02,-.03,.225,.330),(1.045,.05,.205,.32))):
    c=arro([(-w,z0),(w,z0),(w,z1-.08),(w*.72,z1),(-w*.72,z1),(-w,z1-.08)],3,.22);S.append(np.c_[c[:,0]+CX,np.full(len(c),y),c[:,1]+CZ])
ar_(B,loft(S,None,(0,1)),'scafo',ang=40)
box(B,(CX,.46,CZ-.222),(.24,.28,.008),'plastica',.012);box(B,(CX,.46,CZ-.231),(.225,.265,.006),'scafo',.010);torn(B,[(.018,0),(.018,.006),(.010,.010),(0,.010)],'acciaio',(CX+.17,.46,CZ-.236),((1,0,0),(0,1,0),(0,0,-1)),16)
nd=nor(np.array([0,.135,-.09]));xd=np.array([1.,0,0]);yd=np.cross(nd,xd);DC=np.array([CX,.978,CZ-.095]);cr=lambda a,b,c=0.:DC+xd*a+yd*b+nd*c;AD=(xd,yd,nd)
if yd[1]<0:yd=-yd;AD=(xd,yd,nd)
AD=(np.cross(yd,nd),yd,nd)
box(B,cr(.150,.018,.008),(.125,.075,.014),'plastica',.010,2,AD);box(B,cr(.150,.018,.020),(.108,.060,.003),'schermo',.002,1,AD);
for i in range(5):box(B,cr(.052+i*.0,-.0,.02),(.001,.001,.001),'plastica',.0005,1,AD) if 0 else None
for a,b,rr in((-.045,.030,.034),(-.125,.030,.034),(-.205,.034,.026)):torn(B,[(rr+.006,-.004),(rr+.006,.005),(rr+.002,.009),(rr-.001,.009),(rr-.002,.004)],'acciaio',cr(a,b,.0),AD,26,40,(0,0));torn(B,[(rr-.001,.0035),(0,.0035)],'strum',cr(a,b,.0),AD,26,40,(0,0));torn(B,[(rr-.0015,.0055),(rr*.6,.0070),(0,.0075)],'vetro',cr(a,b,.0),AD,22,80,(0,0)) if 0 else None;box(B,cr(a+rr*.25,b+rr*.12,.0050),(rr*.42,.0016,.0008),'accento',.0006,1,AD)
for i in range(6):box(B,cr(-.235+i*.034,-.045,.004),(.011,.017,.006),'plastica',.004,2,AD);box(B,cr(-.235+i*.034,-.035,.0105),(.003,.0022,.0010),'verde' if i%3 else 'rosso',.0008,1,AD)
# bussola sul cielo della consolle
torn(B,[(.050,0),(.050,.012),(.040,.020)],'plastica',(CX,1.046,CZ+.12),SU_,24);torn(B,[(.036,.018),(.036,.034),(.028,.052),(.014,.062),(0,.064)],'vetro',(CX,1.046,CZ+.12),SU_,22,70)
# parabrezza: lastra curva in cornice
a=np.linspace(-1,1,25);zv=lambda q:CZ+.215-.16*np.abs(q)**2.6;bs=np.stack([a*.335,np.full(25,1.035),zv(a)],-1);tp=np.stack([a*.275,1.38-.055*a**2,zv(a)-.135+.02*a**2],-1)
g=np.stack([bs+(tp-bs)*w for w in np.linspace(0,1,9)],1);ar_('vet',maglia(g),'vetro',ang=80);tubi(B,np.r_[bs[:1],tp,bs[-1:]],.0075,'acciaio',8);tubi(B,bs,.010,'gomma',8)
# tubolare attorno alla consolle
for s in(1,-1):tubi(B,[(s*.385,PAV,CZ+.10),(s*.395,.55,CZ+.09),(s*.385,1.02,CZ+.05),(s*.34,1.36,CZ-.03),(s*.27,1.47,CZ-.02),(0,1.50,CZ+.0)],.0150,'acciaio',10,46);torn(B,[(.034,0),(.034,.006),(.018,.012)],'acciaio',(s*.385,PAV,CZ+.10),SU_,16)
# telecomando del gas (la leva e' un pezzo a parte)
box(B,(CX-.300,1.000,CZ-.075),(.030,.045,.060),'plastica',.014,3);torn(B,[(.026,0),(.026,.010),(.018,.014)],'motgri',(CX-.330,1.005,CZ-.075),((0,1,0),(0,0,-1),(-1,0,0)),20)
n='gas';tubi(n,[(0,0,0),(-.006,.05,0),(-.006,.13,.0)],np.interp(np.arange(12),[0,11],[.011,.0085]),'motgri',10,12);torn(n,[(.010,-.036),(.0165,-.028),(.0175,0),(.0165,.028),(.010,.036)],'plastica',(-.004,.142,0),VX,16)
# timone a razze: gira attorno al suo asse z locale
n='vol';anello(n,.172,.0125,'plastica',(0,0,0),((1,0,0),(0,1,0),(0,0,1)),56,12)
for i in range(3):
    a=PI/2+i*2*PI/3;d=np.array([math.cos(a),math.sin(a),0]);e=np.array([-d[1],d[0],0]);tubi(n,[d*.030+[0,0,.030],d*.09+[0,0,.020],d*.165+[0,0,.002]],np.array([(1.,)]*10)[:,0],'acciaio',10,10,sez=np.array([(math.cos(q)*.011,math.sin(q)*.0045) for q in np.linspace(0,2*PI,10,False)]),su=(0,0,1))
torn(n,[(.034,.012),(.036,.026),(.026,.040),(0,.043)],'acciaio',(0,0,0),None,24);torn(n,[(.018,-.0),(.018,.02)],'plastica',(0,0,0),None,16);torn(n,[(.0125,-.07),(.0125,.02)],'acciaio',(0,0,0),None,14)
# pomello del timone
torn(n,[(.006,0),(.006,.018),(.015,.024),(.0175,.036),(.013,.047),(0,.050)],'plastica',(.150,.085,-.010),((1,0,0),(0,-1,0),(0,0,-1)),14)
# ---------- seduta: panca con schienale e portacanne
SZ=-.62
for s in(1,-1):
    tubi(B,[(s*.30,PAV,SZ+.17),(s*.30,.60,SZ+.13)],.0165,'allu',10);tubi(B,[(s*.30,PAV,SZ-.17),(s*.30,.60,SZ-.13)],.0165,'allu',10);tubi(B,[(s*.30,.32,SZ+.15),(s*.30,.32,SZ-.15)],.011,'allu',8)
    tubi(B,[(s*.33,.60,SZ-.14),(s*.33,.85,SZ-.17),(s*.33,1.06,SZ-.22)],.0150,'allu',10,12)
    for z in(.17,-.17):torn(B,[(.034,0),(.034,.006),(.019,.012)],'allu',(s*.30,PAV,SZ+z),SU_,14)
tubi(B,[(-.30,.16,SZ+.165),(.30,.16,SZ+.165)],.0165,'allu',10);box(B,(0,.60,SZ),(.36,.014,.185),'allu',.01);box(B,(0,.655,SZ),(.36,.045,.19),'cuscino',.040,5);box(B,(0,.94,SZ-.205),(.35,.085,.030),'cuscino',.028,5,((1,0,0),(0,math.cos(.2),-math.sin(.2)),(0,math.sin(.2),math.cos(.2))))
for z in(.08,-.08):tubi(B,[(-.35,.699,SZ+z),(.35,.699,SZ+z)],.0028,'riga',6)
tubi(B,[(-.33,1.06,SZ-.22),(.33,1.06,SZ-.22)],.0150,'allu',10)
for x in(-.24,-.08,.08,.24):q=np.array([x,1.02,SZ-.255]);a=nor(np.array([0,1.,-.12]));u,v_,_=base(a);torn(B,[(.0245,-.10),(.0245,.12),(.0215,.12),(.0215,-.09)],'allu',q,(u,v_,a),18,40,(1,0))
# ghiacciaia per il pesce sotto la seduta, col coperchio (pezzo a parte)
box(B,(0,.235,SZ),(.27,.165,.15),'frigo',.03,3)
for s in(1,-1):box(B,(s*.275,.30,SZ),(.012,.018,.06),'gomma',.006)
n='cop';box(n,(0,.016,.155),(.28,.022,.158),'frigo',.014,3);box(n,(0,.030,.155),(.21,.012,.10),'frigo',.010,3)
box(B,(0,.36,SZ+.155),(.03,.035,.008),'gomma',.005)
# ---------- roba di bordo: cime colate, parabordi, secchio, salvagente
def matassa(o,R,k=4,r=.0062,mat='cima',sd=1):
    g=np.random.default_rng(sd);a=np.linspace(0,2*PI*k,k*30);q=R*(1+.05*np.sin(a*1.7+sd)+.04*np.sin(a*.37));P=np.stack([np.cos(a)*q,.007+.0105*(a/(2*PI)%2)+.004*np.sin(a*3.1),np.sin(a)*q],-1)+o;e=np.array(o)+[R*1.5,.007,R*.4];tubi(B,np.r_[P,[(P[-1]+e)/2+[0,.003,0],e]],r,mat,7)
matassa((.60,yb+.004+.06,-2.72),.10,4,sd=2) if 0 else None
matassa((0,yb+.026,-2.72),.12,4,sd=3);matassa((.30,yh(1.9)+.020,1.86),.10,3,.0055,sd=5)
for s,z in((1,-.55),(1,.75),(-1,-1.55)):  # parabordi legati dentro il bordo
    t=float(tz(z,.6));p=inte(t,float(orlo(t)),s);c=np.array([p[0]-s*.095,p[1]-.20,z]);torn(B,[(0,-.200),(.030,-.195),(.062,-.165),(.072,-.12),(.072,.12),(.062,.165),(.030,.195),(.018,.215),(.018,.235),(0,.237)],'parab',c,SU_,20,60);torn(B,[(.0735,.135),(.0735,.150),(.066,.165)],'riga',c,SU_,20,60,(0,0));tubi(B,[c+[0,.235,0],c+[s*.05,.262,0],(p[0]+s*LAR(t)*.5,p[1]+.035,z),(p[0]+s*LAR(t)*.5,p[1]+.030,z+.06)],.0045,'cima',6,16)
c=np.array([-(DEN(1.02,PAV)-.17),PAV,1.02]);torn(B,[(0,.004),(.098,.004),(.105,.012),(.132,.235),(.140,.240),(.140,.250),(.131,.250),(.126,.243),(.101,.016),(0,.012)],'accento',c,SU_,28,50,(0,0));tubi(B,[c+[.134,.225,0],c+[.10,.18,.12],c+[0,.155,.168],c+[-.10,.18,.12],c+[-.134,.225,0]],.0035,'acciaio',6,18)
# salvagente anulare appeso alla consolle
o=np.array([0,.52,CZ+.375]);anello(B,.205,.045,'accento',o,((1,0,0),(0,1,0),(0,0,1)),44,14)
for i in range(4):a=PI/4+i*PI/2;anello(B,.0485,.0015,'bianco',o+np.array([math.cos(a),math.sin(a),0])*.205,((math.cos(a),math.sin(a),0),(0,0,1),(-math.sin(a),math.cos(a),0)),20,6) if 0 else None;ar_(B,tubo(np.stack([np.cos(np.linspace(a-.16,a+.16,8))*.205+o[0],np.sin(np.linspace(a-.16,a+.16,8))*.205+o[1],np.full(8,o[2])],-1),.0465,14,(0,0)),'targa',ang=70)
a=np.linspace(0,2*PI,60);tubi(B,np.stack([np.cos(a)*(.262+.014*np.abs(np.sin(2*a))),np.sin(a)*(.262+.014*np.abs(np.sin(2*a))),0*a+.0],-1)+o,.0042,'cima',6,cap=(0,0))
# guadino nel portacanne di poppa
q=np.array([-.98,yo+.02,-1.95]);
# tanica rossa col tubo che va al motore e la pompetta
c=np.array([.55,PAV+.125,-2.26]);box(B,c,(.205,.115,.140),'tanica',.045,4);box(B,c+[0,.120,0],(.120,.016,.075),'tanica',.014,3)
tubi(B,[c+[-.10,.125,0],c+[-.09,.175,0],c+[0,.190,0],c+[.09,.175,0],c+[.10,.125,0]],.0125,'tanica',10,18)
torn(B,[(.034,0),(.034,.020),(.030,.026),(0,.026)],'plastica',c+[.145,.112,.06],SU_,20,40,(0,1));torn(B,[(.016,0),(.016,.024),(.010,.030)],'ottone',c+[-.150,.112,.05],SU_,14)
for k in range(3):box(B,c+[0,-.060+.05*k,.1405],(.165,.006,.0025),'tanica',.002)
tb_=curva([c+[-.150,.140,.05],c+[-.165,.200,.02],c+[-.20,.215,-.10],(.33,yb+.030,-2.50),(.29,yb+.026,-2.62),(.20,yb+.024,-2.78),(.11,yb+.045,-2.93),(.07,yo+.045,-3.09),(.05,yo+.07,-3.20)],46);tubi(B,tb_,.0062,'gomma',8)
p0,p1=tb_[20],tb_[24];tubi(B,curva([p0,(p0+p1)/2,p1],12),np.interp(np.arange(12),[0,2,6,9,11],[.008,.017,.0215,.017,.008]),'plastica',14)
# cassetta degli attrezzi da pesca, con manico e chiusure
c=np.array([-.56,PAV+.095,-1.22]);box(B,c,(.105,.090,.185),'blu',.016,3);box(B,c+[0,.103,0],(.110,.018,.190),'plastica',.012,3);tubi(B,[c+[0,.118,-.075],c+[0,.150,-.066],c+[0,.156,0],c+[0,.150,.066],c+[0,.118,.075]],.0085,'plastica',10,20)
for z in(-.09,.09):box(B,c+[.110,.080,z],(.005,.026,.019),'acciaio',.003)
# guadino appoggiato lungo la murata di dritta: manico, cerchio, rete a sacco
a_,b_=np.array([-.735,.300,-1.55]),np.array([-.700,.330,-.42]);tubi(B,[a_,b_],.0115,'allu',12,14);tubi(B,[a_-[0,.0005,.0],a_+(b_-a_)*.20],.0155,'gomma',12,8)
hd_=nor(b_-a_);cx_=b_+hd_*.235;ux=nor(np.array([.55,.85,0.])-hd_*(np.array([.55,.85,0.])@hd_));vv=np.cross(hd_,ux);vv=vv if vv[1]<0 else -vv
an=np.linspace(0,2*PI,40);ce=lambda r,h:np.stack([cx_+hd_*math.cos(t)*.240*r+ux*math.sin(t)*.185*r+vv*h for t in an]);tubi(B,ce(1.,0),.0055,'allu',8,cap=(0,0))
for r,h in((.96,.05),(.88,.10),(.74,.15),(.55,.185),(.32,.205)):tubi(B,ce(r,h),.0012,'rete',4,cap=(0,0))
for k in range(26):
    t=k/26*2*PI;tubi(B,[cx_+hd_*math.cos(t+w*.5)*.240*r+ux*math.sin(t+w*.5)*.185*r+vv*h for r,h,w in((1.,0,0),(.96,.05,.12),(.88,.10,.25),(.74,.15,.38),(.55,.185,.5),(.10,.212,.7))],.0011,'rete',4)
# estintore sul fianco della consolle, borraccia, chiave col galleggiante e cordino di sicurezza a molla
c=np.array([.392,.30,CZ+.03]);torn(B,[(0,-.005),(.034,0),(.041,.012),(.041,.225),(.034,.250),(.016,.262),(.016,.272),(0,.272)],'tanica',c,SU_,24,50,(1,1));box(B,c+[0,.292,.004],(.014,.018,.026),'plastica',.006);tubi(B,[c+[0,.296,.02],c+[.004,.290,.060],c+[.030,.20,.062],c+[.044,.09,.030]],.0062,'gomma',8,18);box(B,c+[-.012,.12,0],(.034,.012,.050),'acciaio',.004);torn(B,[(.0415,.10),(.0415,.165)],'targa',c,SU_,24,60,(0,0))
c=np.array([.235,1.044,CZ+.115]);torn(B,[(.0385,0),(.0385,.010),(.034,.012)],'acciaio',c,SU_,24);torn(B,[(0,.004),(.030,.004),(.032,.010),(.032,.130),(.026,.150),(.0135,.160),(.0135,.170)],'blu',c,SU_,22,50);torn(B,[(.0165,.168),(.0165,.190),(.014,.194),(0,.194)],'plastica',c,SU_,18)
c=cr(-.262,.0,.006);torn(B,[(.011,0),(.011,.010),(.006,.013),(.004,.030)],'acciaio',c,AD,14);k_=c+nd*.028;tubi(B,curva([k_,k_+[-.012,-.03,-.012],k_+[-.010,-.075,-.012]],12),.0016,'cima',5);torn(B,[(0,-.036),(.014,-.032),(.0195,-.016),(.0195,.016),(.014,.032),(0,.036)],'tanica',k_+[-.010,-.110,-.012],SU_,18,60)
t=np.linspace(0,1,150);C=curva([(-.330,.985,CZ-.10),(-.355,.90,CZ-.15),(-.350,.78,CZ-.20),(-.300,.70,CZ-.26)],150);g_=t*2*PI*15;tubi(B,C+np.stack([np.cos(g_)*.0115,g_*0,np.sin(g_)*.0115],-1)*np.minimum(1,np.minimum(t,1-t)*14)[:,None],.0021,'tanica',6)
torn(B,[(.012,-.012),(.012,.012),(.007,.016),(0,.016)],'plastica',C[-1],SU_,12)
# tagliere per le esche col coltello, sul gavone di poppa a dritta; spugna
c=np.array([-.16,yb+.026+.012,-2.70]) if 0 else np.array([-.30,yb+.068,-2.71]);box(B,c,(.115,.007,.075),'bianco',.004,2);tubi(B,[c+[-.05,.016,.02],c+[.035,.016,.005]],np.interp(np.arange(10),[0,4,9],[.0095,.0085,.0075]),'legno',10,10);ar_(B,tra(sagoma(np.array([(0,-.008),(0,.009),(.09,.009),(.115,-.002),(.10,-.008)]),.0009,.0004),c+[.035,.015,.005],nor(np.array([.95,0,-.17])),nor(np.array([.17,0,.95])),(0,1,0)),'acciaio',ang=25)
# ---------- pezzi che oscillano: due canne nei portacanne (origine in fondo al portacanne, y in alto) e l'antenna del VHF
def canna_(n,mc,mr,H):
    tubi(n,[(0,-.09,0),(0,.13,0)],.0135,'gomma',12,6);tubi(n,[(0,.13,0),(0,.235,0)],np.interp(np.arange(8),[0,2,7],[.0140,.0120,.0110]),'sughero',14,8);tubi(n,[(0,.235,0),(0,.345,0)],.0100,mc,14,6);torn(n,[(.0135,.236),(.0135,.252),(.011,.256)],'acciaio',(0,0,0),SU_,16,40,(0,0));torn(n,[(.011,.324),(.0135,.328),(.0135,.346),(.0105,.350)],'acciaio',(0,0,0),SU_,16,40,(0,0));tubi(n,[(0,.350,0),(0,.455,0)],np.interp(np.arange(8),[0,5,7],[.0125,.0110,.0085]),'sughero',14,8)
    Y=np.linspace(.455,H,26);tubi(n,np.stack([Y*0,Y,Y*0],-1),np.interp(Y,[.455,H],[.0062,.0011]),'plastica',9)
    for y,r in zip((.72,1.00,1.25,1.47,1.66,1.82,1.95,H-.004),(.0150,.0120,.0095,.0075,.0060,.0050,.0045,.0040)):
        e=.004+np.interp(y,[.455,H],[.0062,.0011]);anello(n,r,.0011,'acciaio',(0,y,-(e+r+.004)),((1,0,0),(0,0,1),(0,1,0)),18,5);tubi(n,[(0,y-.018,-e+.002),(0,y-.002,-e-.004)],.0012,'acciaio',5);tubi(n,[(0,y+.018,-e+.002),(0,y+.002,-e-.004)],.0012,'acciaio',5);tubi(n,[(0,y-.020,0),(0,y+.020,0)],np.interp(y,[.455,H],[.0070,.0018]),mc,9,4)
    # mulinello a tamburo fisso, appeso davanti
    box(n,(0,.290,-.016),(.0060,.0320,.0035),mr,.003,2);tubi(n,[(0,.290,-.018),(0,.284,-.050)],np.interp(np.arange(8),[0,7],[.0062,.0085]),mr,10,8);box(n,(0,.272,-.070),(.0175,.0260,.0230),mr,.012,4)
    c=(0,.300,-.070);torn(n,[(.0265,-.004),(.0275,.006),(.0275,.012),(.0205,.013),(.0205,.034),(.0262,.036),(.0240,.043),(.0100,.046),(.0100,.052),(0,.053)],'acciaio',c,SU_,28,38);torn(n,[(.0212,.0135),(.0236,.018),(.0236,.030),(.0212,.0335)],'accento' if mc!='accento' else 'bianco',c,SU_,24,60,(0,0))
    a=np.linspace(-.35,PI+.35,20);tubi(n,np.stack([np.cos(a)*.0315,.300+.024+.016*np.sin(a),-.070-np.sin(a)*.026],-1),.0011,'acciaio',6)
    tubi(n,[(.0165,.268,-.070),(.034,.266,-.070),(.040,.262,-.070),(.043,.232,-.070)],.0032,mr,8,14);torn(n,[(.0055,0),(.0078,.006),(.0078,.018),(.0055,.024),(0,.024)],'plastica',(.043,.230,-.070),((0,1,0),(0,0,1),(1,0,0)),12)
    q=[(0,.300+.026,-.0935)]+[(0,y,-(.004+np.interp(y,[.455,H],[.0062,.0011])+r+.004)) for y,r in zip((.72,1.00,1.25,1.47,1.66,1.82,1.95,H-.004),(.0150,.0120,.0095,.0075,.0060,.0050,.0045,.0040))]
    for a,b in zip(q[:-1],q[1:]):tubi(n,[a,b],.00045,'bianco',4,cap=(0,0))
    tubi(n,[q[-1],(0,H-.10,-.030),(0,1.35,-.050),(0,.50,-.030)],.00045,'bianco',4,20)
canna_('ca1','accento','acciaio',2.06);canna_('ca2','riga','plastica',1.94)
n='ant';torn(n,[(.020,0),(.020,.010),(.014,.016),(.014,.060),(.011,.068),(.011,.16),(.008,.17)],'acciaio',(0,0,0),SU_,18);tubi(n,[(0,.16,0),(0,.62,0),(0,.66,0),(0,1.42,0)],np.interp(np.arange(24),[0,8,9,23],[.0088,.0080,.0052,.0022]),'bianco',9,24);torn(n,[(.0042,1.415),(.0042,1.432),(0,1.436)],'plastica',(0,0,0),SU_,10)
# ---------- fuoribordo: origine sull'asse di sterzo, z avanti; 'mot' gira col timone, 'eli' gira col motore
n='mot';S=[]
for y,z0,z1,w,e in((.24,-.235,.085,.120,.55),(.27,-.275,.115,.150,.6),(.34,-.310,.135,.172,.62),(.46,-.325,.140,.180,.62),(.58,-.310,.128,.176,.62),(.66,-.270,.105,.158,.66),(.71,-.205,.060,.122,.74),(.728,-.14,.01,.075,.85)):
    t=np.linspace(0,2*PI,40,False);S.append(np.c_[sg_(np.cos(t),e)*w,np.full(40,y)+.020*np.sin(t)*(y>.6),(z0+z1)/2+sg_(np.sin(t),e)*(z1-z0)/2])
ar_(n,loft(S,None,(1,1)),'motore',ang=60)
for s in(1,-1):
    C=[(s*.181,.44,-.24),(s*.184,.46,-.10),(s*.183,.50,.05)];ar_(n,tubo(curva(C,16),1.,8,sez=np.array([(math.cos(q)*.0025,math.sin(q)*.016) for q in np.linspace(0,2*PI,8,False)]),su=(1,0,0)),'riga',ang=60);C=[(s*.180,.40,-.22),(s*.183,.415,-.10),(s*.181,.445,.03)];ar_(n,tubo(curva(C,16),1.,8,sez=np.array([(math.cos(q)*.0022,math.sin(q)*.006) for q in np.linspace(0,2*PI,8,False)]),su=(1,0,0)),'targa',ang=60)
    box(n,(s*.10,.690,-.215),(.040,.012,.030),'plastica',.008)
anello(n,1,.006,'gomma',(0,.262,-.080),((1,0,0),(0,0,1),(0,1,0)),40,8,.150,.196)
S=[]
for y,z0,z1,w in((.25,-.20,.06,.095),(.12,-.17,.05,.070),(-.10,-.15,.045,.052),(-.30,-.15,.050,.046),(-.40,-.17,.055,.042),(-.52,-.155,.050,.036)):t=np.linspace(0,2*PI,28,False);S.append(np.c_[np.cos(t)*w,np.full(28,y),(z0+z1)/2+sg_(np.sin(t),.8)*(z1-z0)/2])
ar_(n,loft(S,None,(1,1)),'motgri',ang=50)
ar_(n,tra(sagoma(arro([(-.085,-.30),(.085,-.30),(.105,.0),(.075,.10),(-.075,.10),(-.105,.0)],2,.25),.010,.003),(0,-.375,-.10),(1,0,0),(0,0,1),(0,-1,0)),'motgri',ang=35)  # piastra anticavitazione
S=[];
for z,q in((-.235,.030),(-.20,.046),(-.10,.055),(.02,.052),(.09,.036),(.125,.012)):t=np.linspace(0,2*PI,22,False);S.append(np.c_[np.cos(t)*q,-.565+np.sin(t)*q,np.full(22,z)])
ar_(n,loft(S,None,(1,1)),'motgri',ang=60)
ar_(n,tra(sagoma(np.array([(.045,-.60),(-.085,-.60),(-.075,-.76),(-.045,-.775),(.0,-.70)]),.012,.004),(0,0,0),(0,0,1),(0,1,0),(-1,0,0)),'motgri',ang=30)
for s in(1,-1):
    for y in(.21,-.02):box(n,(s*.0,y,.075),(.075,.022,.035),'motgri',.010)
    for i in range(4):box(n,(s*.044,-.44-.022*i,-.02),(.006,.004,.030),'plastica',.002)
# staffa a morsetto (ferma sullo specchio)
n='sta'
for s in(1,-1):box(n,(s*.115,.13,.060),(.014,.19,.045),'motgri',.010);box(n,(s*.115,.30,.100),(.014,.020,.085),'motgri',.008);torn(n,[(.012,0),(.012,.05),(.030,.052),(.030,.060),(0,.062)],'acciaio',(s*.115,.25,.155),((1,0,0),(0,1,0),(0,0,1)),14)
torn(n,[(.022,-.13),(.022,.13)],'acciaio',(0,.26,.045),VX,16);torn(n,[(.028,-.15),(.028,.17)],'motgri',(0,.05,.035),SU_,16)
tubi(n,[(.0,.24,.05),(.10,.36,.16),(.22,.33,.28),(.24,.18,.50),(.20,.10,.72)],.024,'gomma',10,26)
# elica a tre pale
n='eli';torn(n,[(.030,.0),(.040,-.012),(.042,-.075),(.034,-.115),(.010,-.125)],'motgri',(0,0,0),None,22,50)
for i in range(3):
    a0=i*2*PI/3;S=[]
    for q,c,p,sw in((.036,.075,1.0,0),(.07,.105,.86,.05),(.11,.120,.66,.14),(.145,.095,.52,.26),(.168,.030,.46,.36)):
        r=[]
        for u,h in((-.5,0),(-.2,.0042),(.2,.0042),(.5,0),(.2,-.0022),(-.2,-.0022)):l=u*c;a=a0+sw+l*math.cos(p)/q;r.append((math.cos(a)*q,math.sin(a)*q,-.045+l*math.sin(p)+h))
        S.append(r)
    ar_(n,loft(np.array(S),None,(1,1)),'acciaio',ang=50)
exec(open(QUI+'/sub_esporta.py').read())
nome_t=lambda pz:np.concatenate([[n]*c for n,c in pz])
AR,pz=chiudi(PZ);na=nome_t(pz);AO=ao(AR['P'],AR['N'],AR['T'],na,[(['bar'],['bar']),(['mot'],['mot']),(['sta'],['sta']),(['eli'],['eli']),(['vol'],['vol']),(['gas'],['gas']),(['cop'],['cop']),(['vet'],['vet']),(['ca1'],['ca1']),(['ca2'],['ca2']),(['ant'],['ant'])],.30);pz=raggruppa(AR,pz)
nt=dict(pz);Q={'bar':(1.,.40),'mot':(1.,.5),'sta':(1.,.6),'eli':(1.,.7),'vol':(1.,.5),'gas':(1.,.6),'cop':(1.,.6),'vet':(1.,1.),'ca1':(1.,.45),'ca2':(1.,.45),'ant':(1.,.6)}
AR,pz,L1,AO=compatta(AR,pz,sempl(AR,pz,Q),AO)
json.dump(dict(mat=MAT,k=[KX,KY,KZ,OY],pav=PAV,vol=rd(cr(-.0,-.055,.075)),asv=[rd(v) for v in AD],gas=[CX-.334,1.005,CZ-.075],mot=[0,.17,ZP-.115],eli=[0,-.565,-.235],cop=[0,.405,SZ-.155],ca=[[-.24,1.02,SZ-.255],[.24,1.02,SZ-.255]],ant=[-.372,1.075,CZ+.045],pezzi=esporta(AR,pz,L1,AO)),open(OUT+'/barchetta.json','w'),separators=(',',':'))
print('barchetta.json',os.path.getsize(OUT+'/barchetta.json')//1024,'KB; vertici',len(AR['P']),'triangoli',{n:c for n,c in pz},'lontano',{n:len(t) for n,t in L1})
