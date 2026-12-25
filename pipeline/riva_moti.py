"""I passi di chi gioca sul porto: dai cicli CC0 di Mesh2Motion (https://mesh2motion.org) allo scheletro di persone.json. Scrive passi.json
uso: python3 -I riva_moti.py cartella_glb uscita.json [misure]"""
import sys,os,json,zlib,base64
import numpy as np
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI)
import moti
from moti import OSSA
GI=json.load(open(QUI+'/../persone.json'))['uomo']['giunti'];A=np.array;J={}
for b,_ in OSSA:
    if b[:3]!='pun':J[b]=A(GI[b],float)
for s,e in(('S',1),('D',-1)):
    for a in('med','ind','mig'):J[a+s]=A(GI[a+'1'+s],float)
    J['punta'+s]=A(GI['punta'],float)*[e,1,1];J['pun'+s]=J['pie'+s]+A([e*.016,-J['pie'+s][1]+.028,.128])
M=moti.Moti(sys.argv[1],J)
if 'misure' in sys.argv:
    for n in'walk walk-formal walk-relaxed walk-happy walk-large jog sprint idle-a idle-subtle turn-left-90 turn-right-90 pick-up fishing-cast fishing-reel fishing-catch crouch-idle'.split():
        c=M.clip(n,30);X=[M.pos(*q) for q in c['f']];print(n,'durata %.2f'%c['d'],'velocita %.2f'%M.velocita(c),'bacino y',round(min(p[1] for _,p in c['f']),2),round(max(p[1] for _,p in c['f']),2),'z',round(min(p[2] for _,p in c['f']),2),round(max(p[2] for _,p in c['f']),2))
    sys.exit()
if 'disegna' in sys.argv:
    L=[]
    for n in sys.argv[4:]:c=M.clip(n,30);c['v']=M.velocita(c);L.append((n,c))
    moti.disegna(M,L,sys.argv[2],k=12,W=110,H=200,ry=1.2);sys.exit()

def passo(n,kz,ky=1.,kb=1.,kr=1.,kbr=1.,giu=0.):
    """ciclo di passo con la falcata allungata o accorciata: piedi rimessi al posto con la cinematica inversa; il primo fotogramma e' l'appoggio del tallone sinistro"""
    c=M.clip(n,30);F=c['f'];X=[M.pos(*q) for q in F];ym={q:min(x['pie'+q][1] for x in X) for q in'SD'};by=np.mean([p[1] for _,p in F]);o=[]
    media={b:R0_media([R[b] for R,_ in F]) for b in('braS','braD','avaS','avaD')}
    for (R,p),x in zip(F,X):
        R=dict(R);p=np.array(p);T={q:np.array([x['pie'+q][0],ym[q]+(x['pie'+q][1]-ym[q])*ky,p[2]+(x['pie'+q][2]-p[2])*kz]) for q in'SD'};p[1]=by+(p[1]-by)*kb-giu;Y=M.pos(R,p)
        for q in'SD':
            pr=R['pie'+q];pu=R['pun'+q];M.ik(R,Y,'cos'+q,'gam'+q,'pie'+q,T[q]);R['pie'+q]=moti.lerpR(np.eye(3),pr,kr);R['pun'+q]=moti.lerpR(np.eye(3),pu,kr)
            if kbr!=1:
                for b in('bra','ava'):A_=R[b+q];R[b+q]=moti.lerpR(media[b+q],A_,kbr)
        o.append((R,p))
    z=[M.pos(*q)['pieS'][2]-q[1][2] for q in o];i=int(np.argmax(z));o=o[i:]+o[:i];c=dict(c,f=o);c['v']=M.velocita(c);return c
def R0_media(L):
    U,_,V=np.linalg.svd(sum(L));return U@np.diag([1,1,np.linalg.det(U@V)])@V
def pacco(a,b=2):
    a=np.asarray(np.round(a),dtype=np.int64);n,c=a.shape;d=np.diff(a,axis=0,prepend=np.zeros((1,c),np.int64));z=((d<<1)^(d>>63)).astype(np.uint64);B=np.concatenate([((z[:,k]>>np.uint64(8*q))&np.uint64(255)).astype(np.uint8) for q in range(b) for k in range(c)]);k=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=n,c=c,b=b,d=base64.b64encode(k.compress(B.tobytes())+k.flush()).decode())
def fisso(n,f=20,a=0.,b=None,giro=True):c=M.clip(n,f,a,b,giro=giro);c['v']=0;return c
C=dict(fermo=fisso('idle-subtle',12),fermo2=fisso('idle-a',12),cammina=passo('walk-formal',1.24,1.0,1.25,1.,1.12,.012),corre=passo('jog',.56,.72,.42,.72,.82,.02),prende=fisso('pick-up',20,giro=False),lancia=fisso('fishing-cast',24,giro=False),accosciato=fisso('crouch-idle',10))
for n in C:c=C[n];print(n,'durata %.2f'%c['d'],'passo %.2f m'%(c['v']*c['d']),'velocita %.2f'%c['v'],c['n'])
if 'foglio' in sys.argv:moti.disegna(M,[(n,C[n]) for n in C],sys.argv[4],k=12,W=110,H=200,ry=1.2)
rg=[];cl={};r=0
for n,c in C.items():a=M.pacco(c);cl[n]=[r,len(a),round(c['fps'],3),round(c['v'],3)];rg.append(a);r+=len(a)
a=np.concatenate(rg);k=len(OSSA)*3;json.dump(dict(ossa=[b for b,_ in OSSA],clip=cl,q=pacco(a[:,:k]*16383),b=pacco(a[:,k:]*8000)),open(sys.argv[2],'w'),separators=(',',':'));print(sys.argv[2],os.path.getsize(sys.argv[2])//1024,'KB')
