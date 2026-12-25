"""Sommozzatore: muta sul corpo, atlante cucito (pieghe, cuciture, pannelli), attrezzatura, pinne e armi.
uso: python3 sub.py corpo.npz CARTELLA_USCITA CARTELLA_TMP PYTHON_CON_BPY CARTELLA_MESHOPT [veloce]
corpo.npz viene da sub_corpo.py. Scrive sub.json, sub_n.webp (normali + ombra), sub_m.webp (maschere dei pannelli)."""
import sys,os,json,zlib,base64,subprocess,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sub_kit import *
SRC,OUT,TMP,BPY,MESHOPT=sys.argv[1:6];VEL='veloce' in sys.argv
d=np.load(SRC);V0,F0,L0,UV0,W0,OSSA,PADRI,J=(d[k] for k in('V','F','L','uv','W','ossa','padri','giunti'));OSSA=[str(b) for b in OSSA];BI={b:i for i,b in enumerate(OSSA)}
# calzari: le dita dei piedi spariscono in una punta arrotondata (lisciatura locale, poi si ridà lo spessore)
_E=np.unique(np.sort(np.concatenate([np.asarray(F0)[:,[i,(i+1)%4]] for i in range(4)]),1),axis=0);_E=_E[(_E[:,0]!=_E[:,1])&(_E[:,0]>=0)];_kt=(np.clip((V0[:,2]-.045)/.03,0,1)*(V0[:,1]<.09))[:,None];_dg=np.bincount(_E.ravel(),minlength=len(V0))[:,None];V0=V0.copy();_V1=V0.copy()
for _i in range(26):
    _S=np.zeros_like(V0);np.add.at(_S,_E[:,0],V0[_E[:,1]]);np.add.at(_S,_E[:,1],V0[_E[:,0]]);V0=V0+(_S/np.maximum(_dg,1)-V0)*_kt*.6
for _k in(1,-1):
    _m=(_kt[:,0]>0)&(V0[:,0]*_k>0);_a,_b=_V1[_m],V0[_m];_c=(_a.min(0)+_a.max(0))/2;_d=(_b.min(0)+_b.max(0))/2;_r=(_a.max(0)-_a.min(0))/(_b.max(0)-_b.min(0));V0[_m]=_b+(_d+0*_b*0+(_b-_d)*np.array([_r[0]*.97,min(1.35,_r[1]),_r[2]])-_b+(_c-_d))*_kt[_m]
# dita raccolte: a riposo il modello le tiene a ventaglio, qui medio, anulare e mignolo si riaccostano ruotando attorno alla loro nocca
V0=V0.copy()
for _s,_k in(('S',1.),('D',-1.)):
    _a=np.asarray(d['asse'],float)*[_k,1,1];_o=J[BI['di1'+_s]];_f=J[BI['di3'+_s]]-_o;_f/=np.linalg.norm(_f);_a=_a-_f*(_a@_f);_a/=np.linalg.norm(_a);_n=np.cross(_f,_a)
    _w=W0[:,[BI['di1'+_s],BI['di2'+_s],BI['di3'+_s]]].sum(1);_q=V0-_o;_x,_y=_q@_a,_q@_f;_z=W0[:,[BI['di2'+_s],BI['di3'+_s]]].sum(1)>.6;_c=[]
    for _lo,_hi in((.010,.06),(-.022,.010),(-.08,-.028)):
        _m=_z&(_x>_lo)&(_x<_hi);_p=np.polyfit(_y[_m],_x[_m],1);_c.append(_p)
    _d=np.stack([abs(_x-np.polyval(p,_y)) for p in _c]);_g=_d.argmin(0);_dx=np.zeros(len(V0))
    for _j,_t in enumerate((.0205,.0,-.0205)):
        _p=_c[_j];_y1=_y[_z&(_g==_j)].max();_yb=(_y1-(.092,.086,.066)[_j]);_xb=np.polyval(_p,_yb);_tx=np.polyval(_p,_yb)*.80+_t*.20
        _dx=np.where(_g==_j,(_t*1.02-_xb)*np.clip((_y-_yb)/(_y1-_yb),0,1)**.9-(_p[0]*np.clip(_y-_yb,0,1)),_dx)
    V0+=(_dx*np.clip(_w*1.6-.3,0,1))[:,None]*_a
MAT='pelle occhio muta testa mano gomma plastica accento nylon gav acciaio ottone bombola ogiva piombo pinna pala stecca luce schermo legno carbonio brunito elastico vetro spugna incisione'.split();MI={m:i for i,m in enumerate(MAT)}
q3=F0[:,3]<0;Fl=[tuple(int(a) for a in f if a>=0) for f in F0];n0=len(V0);A0=adiac(Fl,n0);T0=tri(Fl);N0=normali(V0,T0);B=lambda *k:W0[:,[BI[b] for b in OSSA if b[:3] in k or b in k]].sum(1)
te,co,br,ma,ga,pi=B('testa'),B('collo'),B('bra','ava'),B('man','in1','in2','in3','di1','di2','di3','po1','po2'),B('cos','gam'),B('pie')
Jb=lambda b:J[BI[b]];seg=lambda P,a,b:((P-a)@(b-a))/((b-a)@(b-a))
def liscia(X,m,n,k=.5,tau=1):
    m=np.asarray(m,float)[:,None]
    for i in range(n):
        for q in((k,-k*1.04) if tau else (k,)):X=X+(np.array([X[a].mean(0) for a in A0])-X)*m*q
    return X
# ---------- la muta: anatomia attenuata, orecchie e dita dei piedi coperte
x,y,z=V0.T;ax=abs(x);OV=lambda p:1-np.sqrt((p[...,0]/.0600)**2+((p[...,1]-1.5400)/np.where(p[...,1]>1.54,.0600,.0740))**2)-np.maximum(.055-p[...,2],0)*14  # ovale del viso: >0 dentro
viso=ss(-.10,.12,OV(V0))*(te+co>.3);mm=(1-ma)*(1-viso)
S=liscia(V0,mm*(1-te)*(1-ga*.3),14);S=liscia(S,mm*np.exp(-((y-.86)/.07)**2)*ss(.02,.06,z)*(ax<.10),50,.5,0);S=liscia(S,(te>.3)*ss(.052,.066,ax)*ss(1.47,1.49,y)*ss(1.64,1.62,y)*(abs(z-.02)<.07),70,.5,0);S=liscia(S,mm*te,10);S=liscia(S,ss(.02,-.01,y-.07)*(pi>.4)*ss(.04,.07,z),30,.5,0)
N=normali(S,T0);tb=np.where(seg(V0*np.c_[np.sign(x)+(x==0),np.ones(n0),np.ones(n0)],Jb('avaS'),Jb('manS'))>0,1+seg(V0*np.c_[np.sign(x)+(x==0),np.ones(n0),np.ones(n0)],Jb('avaS'),Jb('manS')),0)
cuff=ss(.70,.735,tb-1)*(br+ma>.6);off=lerp(.0042,.0016,ma*ss(1.95,2.05,tb))+.0016*cuff*(1-ss(1.02,1.10,tb))+.0022*te*(1-viso);off=off*(1-viso)
P1=S+N*off[:,None];N1=normali(P1,T0);RB=Rag(P1,T0)
# ---------- uv: mezzo corpo, l'altra meta' riusa lo stesso disegno
cx=V0[np.maximum(F0,0)].mean(1)[:,0];uv=UV0.copy();neg=np.flatnonzero(cx<0);k=L0[neg];uv[k[k>=0],1]+=2
half=np.flatnonzero(cx>0);UVk=[tuple(np.round(uv[l]*4096).astype(int)) for l in range(len(uv))]
par={}
def tr(a):
    while par.setdefault(a,a)!=a:par[a]=par[par[a]];a=par[a]
    return a
for i in half:
    l=[a for a in L0[i] if a>=0]
    for a in l[1:]:par[tr(UVk[l[0]])]=tr(UVk[a])
isl={}
for i in half:isl.setdefault(tr(UVk[L0[i][0]]),[]).append(i)
isl=sorted(isl.values(),key=len,reverse=True);AT=2048;ALT=AT-300;boxes=[]
def area2(q):return abs(sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q))))/2
pie_i=[]
for il in isl:
    a3=sum(np.linalg.norm(np.cross(P1[F0[i][2]]-P1[F0[i][0]],P1[F0[i][3 if F0[i][3]>=0 else 1]]-P1[F0[i][1]]))/2 for i in il);l=np.unique(L0[il]);l=l[l>=0];a2=sum(area2([uv[a] for a in L0[i] if a>=0]) for i in il);c=P1[F0[il].clip(0)].mean((0,1));k=math.sqrt(a3/a2);foot=c[1]<.07 or (len(il)<130 and c[1]>1.40);boxes.append(dict(f=il,l=l,k=k*(.35 if foot else 1.),u0=uv[l].min(0),wh=np.ptp(uv[l],axis=0)*k*(.35 if foot else 1.),c=c,n=len(il)))
# impacchettamento: maschere grosse a passo di 8 pixel, dal piu' alto al piu' basso
G8=AT//8;H8=ALT//8
def metti(sc):
    occ=np.zeros((H8,G8),bool);pos=[]
    for b in sorted(boxes,key=lambda b:-max(b['wh'])):
        im=Image.new('L',(int(b['wh'][0]*sc/8)+3,int(b['wh'][1]*sc/8)+3));D=ImageDraw.Draw(im)
        for i in b['f']:D.polygon([tuple((uv[a]-b['u0'])*b['k']*sc/8+1) for a in L0[i] if a>=0],fill=1,outline=1)
        m=np.array(im)>0;m[1:]|=m[:-1].copy();m[:,1:]|=m[:,:-1].copy();h,w=m.shape;ok=None
        if h>H8 or w>G8:return None
        ys,xs=np.nonzero(m)
        for r in range(0,H8-h+1):
            free=np.ones(G8-w+1,bool);
            for s in range(0,G8-w+1,64):
                q=np.arange(s,min(s+64,G8-w+1));free[q]=~occ[(ys+r)[None,:],xs[None,:]+q[:,None]].any(1)
            c=np.flatnonzero(free)
            if len(c):ok=(r,c[0]);break
        if ok is None:return None
        occ[ok[0]:ok[0]+h,ok[1]:ok[1]+w]|=m;pos.append((b,ok))
    return pos
sc=1750.
while True:
    pos=metti(sc)
    if pos:break
    sc*=.96
print('atlante',round(sc),'pixel al metro, isole',len(boxes))
U=np.zeros_like(uv);fatto=np.zeros(len(uv),bool)
for b,(r,c) in pos:U[b['l']]=(uv[b['l']]-b['u0'])*b['k']*sc+[c*8+8,r*8+8]
km={UVk[l]:U[l] for i in half for l in L0[i] if l>=0}
for i in range(len(F0)):
    if cx[i]<=0:
        for l in L0[i]:
            if l>=0:U[l]=km.get(UVk[l],min(((abs(a[0]-UVk[l][0])+abs(a[1]-UVk[l][1])),v[0],v[1]) for a,v in km.items())[1:]) if UVk[l] not in km else km[UVk[l]]
QUI=os.path.dirname(os.path.abspath(__file__));DEC={n:(a/AT,(ALT+16)/AT,w/AT,h_/AT) for n,a,w,h_ in(('quadrante',8,264,264),('schermo',290,256,176),('etichetta',564,480,264),('incisione',1060,980,200))}
if 'pezzi' not in sys.argv:exec(open(QUI+'/sub_atlante.py').read())
exec(open(QUI+'/sub_pezzi.py').read())
