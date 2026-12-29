"""Un corpo di MakeHuman portato nello scheletro e nella posa di riposo del gioco. Solo numeri: forma, cose addosso, pesi, smorfie. Uscita in metri, y in alto, z avanti."""
import json,os,numpy as np
from mhdati import *
PERS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','persone.json')));OSSA,PADRI=PERS['ossa'],PERS['padri'];GIU={k:np.array(v) for k,v in PERS['uomo']['giunti'].items()}
# osso del gioco <- ossa di MakeHuman (senza lato)
MAPPA={'bacino':['root','spine05','pelvis'],'vita':['spine04','spine03'],'torace':['spine02','spine01','breast'],'collo':['neck01','neck02','neck03'],'testa':['head'],'cla':['clavicle','shoulder01'],'bra':['upperarm01','upperarm02'],'ava':['lowerarm01','lowerarm02'],
 'man':['wrist','metacarpal1','metacarpal2','metacarpal3','metacarpal4'],'cos':['upperleg01','upperleg02'],'gam':['lowerleg01','lowerleg02'],'pie':['foot','toe1-1','toe1-2','toe2-1','toe2-2','toe2-3','toe3-1','toe3-2','toe3-3','toe4-1','toe4-2','toe4-3','toe5-1','toe5-2','toe5-3'],
 'pol0':['finger1-1'],'pol1':['finger1-2'],'pol2':['finger1-3'],**{f'{d}{k}':[f'finger{n}-{k}'] for d,n in(('ind',2),('med',3),('anu',4),('mig',5)) for k in(1,2,3)}}
nor=lambda v:v/np.linalg.norm(v)
def ruota(a,b):
    a,b=nor(a),nor(b);v=np.cross(a,b);c=a@b
    if c>1-1e-9:return np.eye(3)
    k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+k+k@k/(1+c)
def asse(ax,an):
    ax=nor(np.asarray(ax,float));k=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*k+(1-np.cos(an))*k@k
def normali(V,F):
    a,b,c,d=(V[F[:,i]] for i in range(4));n=np.cross(c-a,d-b);N=np.zeros_like(V);[np.add.at(N,F[:,i],n) for i in range(4)];return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def spigoli(F):
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]);E=E[E[:,0]!=E[:,1]];return np.unique(np.sort(E,1),axis=0)
def media(X,E,n,it=1,k=1.,m=None):  # media coi vicini lungo gli spigoli
    X=X.astype(float).copy();c=np.bincount(E.ravel(),minlength=n).astype(float)
    for _ in range(it):
        Y=np.zeros_like(X);np.add.at(Y,E[:,0],X[E[:,1]]);np.add.at(Y,E[:,1],X[E[:,0]]);q=c>0;Y[q]/=c[q].reshape(-1,*([1]*(X.ndim-1)));Y[~q]=X[~q];w=k if m is None else (k*m).reshape(-1,*([1]*(X.ndim-1)));X=X+(Y-X)*w
    return X
class Pezzo:  # V vertici F quadrati U uv FU quadrati uv W pesi
    def __init__(s,V,F,U,FU,W,nome=''):s.V,s.F,s.U,s.FU,s.W,s.nome=V,F,U,FU,W,nome;s.ref=None;s.via=set();s.mat=None
B0=None
class Corpo:
    def __init__(s,forme,viso=None):
        global B0
        if B0 is None:B0=leggi_obj(MP+'/3dobjs/base.obj')
        V,F,U,FU,G,N=B0;V=V.copy()
        for k,w in forme.items():i,d=forma(k);V[i]+=d*w
        s.N=N;s.G=G;s.rig={k:b for k,b in json.load(open(MP+'/rigs/standard/rig.default.json')).items()};gv={n:np.unique(F[G==i]) for i,n in enumerate(N)}
        s.PM=json.load(open(MP+'/rigs/standard/weights.default.json'))['weights'];s.nV=len(V);s.F0,s.FU0,s.U=F,FU,U;b=G==N.index('body');s.F,s.FU=F[b],FU[b]
        def punto(e):
            t=e['strategy'];return V[gv[e['cube_name']]].mean(0) if t=='CUBE' else V[e['vertex_index']] if t=='VERTEX' else V[e['vertex_indices']].mean(0)
        s.osso={k:(punto(v['head']),v['parent'] or None) for k,v in s.rig.items()};s.coda={k:punto(v['tail']) for k,v in s.rig.items()}
        inv={}
        for k,l in MAPPA.items():
            for m in l:
                for a,q in(('.L','S'),('.R','D')):
                    if m+a in s.rig:inv[m+a]=k+q if k+q in OSSA else k
                if m in s.rig:inv[m]=k
        for m in s.rig:inv.setdefault(m,'testa')
        s.inv=inv;W=np.zeros((len(V),len(OSSA)))
        for m,l in s.PM.items():
            if len(l):a=np.array(l);np.add.at(W,(a[:,0].astype(int),OSSA.index(inv[m])),a[:,1])
        s.W=W/np.maximum(W.sum(1,keepdims=True),1e-9)
        # la faccia: altre forme solo sul viso, col cranio e il collo di tutti (cosi' capelli, casco e colletto vanno bene a ognuno)
        s.V0=V
        if viso:
            D=np.zeros_like(V)
            for k,w in viso.items():i,d=forma(k);D[i]+=d*w
            # le forme di eta' e origine spostano e ingrandiscono tutta la testa: si riporta il cranio sul cranio comune, poi si tiene solo il viso
            m=s.maschera_viso();q=(m<.08)&(s.W[:,OSSA.index('testa')]>.95)&(np.arange(len(V))<13380);A,B=V[q]+D[q],V[q];a,b=A.mean(0),B.mean(0);S=((A-a)*(B-b)).sum(0)/((A-a)**2).sum(0);D=(V+D-a)*S+b-V;s.V0=V+D*m[:,None]
    def maschera_viso(s):
        V=s.V0;te=s.W[:,OSSA.index('testa')];ey=(s.osso['eye.L'][0]+s.osso['eye.R'][0])/2;or_=.5*(s.osso['eye.L'][0][1]+s.osso['eye.R'][0][1]);z=V[:,2]-ey[2];y=V[:,1]-ey[1]
        ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
        # 1 sul viso e sulla mandibola, 0 sopra la fronte e dietro le orecchie
        m=ss(-1.35,-.75,z+.25*np.clip(-y,0,1.2))*ss(.95,.45,y);return m*np.clip(te*1.4-.2,0,1)
    def pezzo(s,nome,tipi='clothes hair eyebrows eyelashes eyes teeth',scala=1.):
        f=trova(nome,'mhclo',tipi);R,D,sc,o,m=mhclo(f);V,F,U,FU,_,_=leggi_obj(o);S=np.array([abs(s.V0[sc[k][0],k]-s.V0[sc[k][1],k])/sc[k][2] if k in sc else .1 for k in range(3)])
        if len(R)!=len(V):raise SystemExit(f'{nome}: {len(R)} riferimenti per {len(V)} vertici')
        I=R[:,:3].astype(int);w=R[:,3:6];p=Pezzo((s.V0[I]*w[...,None]).sum(1)+R[:,6:9]*S*scala,F,U,FU,s.nW((s.W[I]*w[...,None]).sum(1)),nome);p.ref=(I,w);p.off=R[:,6:9]*S*scala;p.via=D;p.mat=materiale(m) if m else ({},{});return p
    @staticmethod
    def nW(W):W=np.maximum(W,0);return W/np.maximum(W.sum(1,keepdims=True),1e-9)
    def scheletro(s,altezza):
        h=lambda m:s.osso[m][0];J={'bacino':h('spine05'),'vita':h('spine04'),'torace':h('spine02'),'collo':h('neck01'),'testa':h('head')}
        for q,a in(('S','.L'),('D','.R')):
            for k,m in dict(cla='clavicle',bra='upperarm01',ava='lowerarm01',man='wrist',cos='upperleg01',gam='lowerleg01',pie='foot',pol0='finger1-1',pol1='finger1-2',pol2='finger1-3').items():J[k+q]=h(m+a)
            for d,n in(('ind',2),('med',3),('anu',4),('mig',5)):
                for k in(1,2,3):J[f'{d}{k}{q}']=h(f'finger{n}-{k}{a}')
            J['dit'+q]=np.mean([J[f'{d}1{q}'] for d in('ind','med','anu','mig')],0);J['fal'+q]=np.mean([J[f'{d}2{q}'] for d in('ind','med','anu','mig')],0);J['pol'+q]=J['pol1'+q].copy()
        P={d+'pu':s.coda[f'finger{n}-3.L'] for d,n in(('pol',1),('ind',2),('med',3),('anu',4),('mig',5))};s.J,s.P,s.alt=J,P,altezza
        RG={b:np.eye(3) for b in OSSA};TG={b:np.zeros(3) for b in OSSA};fatti=set();J2={k:v.copy() for k,v in J.items()}
        figli=lambda i:[k for k,p in enumerate(PADRI) if p==i]
        def giro(b,R):
            c=J2[b].copy();st=[OSSA.index(b)]
            while st:
                i=st.pop();n=OSSA[i];J2[n]=c+R@(J2[n]-c);RG[n]=R@RG[n];TG[n]=c+R@(TG[n]-c) if n in fatti else c+R@(-c);fatti.add(n);st+=figli(i)
        for q in'SD':
            for a,b in(('bra','ava'),('ava','man')):giro(a+q,ruota(J2[b+q]-J2[a+q],GIU[b+q]-GIU[a+q]))
            f=lambda D:nor(D['med1'+q]-D['man'+q]);k=lambda D:nor(D['ind1'+q]-D['mig1'+q]);giro('man'+q,ruota(f(J2),f(GIU)));a=f(J2);p,r=k(J2),k(GIU);p=nor(p-a*(p@a));r=nor(r-a*(r@a));giro('man'+q,asse(a,np.arctan2(np.cross(p,r)@a,p@r)))
        s.RG,s.TG,s.J2=RG,TG,J2;s.k=1.;s.y0=0;s.PP={}
        for k,v in P.items():i=OSSA.index(k[:3]+('2' if k[:3]=='pol' else '3')+'S');s.PP[k]=s.muovi(v[None],np.eye(len(OSSA))[i][None])[0]
        v=s.muovi(s.V0[np.unique(s.F)],s.W[np.unique(s.F)]);s.y0=v[:,1].min();s.k=altezza/(v[:,1].max()-s.y0);return s
    def muovi(s,V,W):
        O=np.zeros_like(V)
        for i,b in enumerate(OSSA):
            w=W[:,i:i+1]
            if w.any():O+=w*(V@s.RG[b].T+s.TG[b])
        return O
    def riposo(s,V,W,F=None,molle=8):  # posa di riposo; con F le ascelle non si schiacciano: si muove la forma liscia e si riappoggiano i dettagli
        P=s.muovi(V,W)
        if F is None or not molle:return P
        E=spigoli(F);n=len(V);A=media(V,E,n,molle);B=media(P,E,n,molle)
        def base(X):  # terna locale sulla forma liscia
            N=normali(X,F);t=np.zeros_like(X);a,b=E[:,0],E[:,1];pr=np.full(n,-1);pr[b]=a;pr[a]=b;q=pr>=0;t[q]=X[pr[q]]-X[q];t-=N*(t*N).sum(1,keepdims=True);t/=np.maximum(np.linalg.norm(t,axis=1,keepdims=True),1e-12);return np.stack([t,np.cross(N,t),N],2)
        d=np.einsum('nji,nj->ni',base(A),V-A);return B+np.einsum('nij,nj->ni',base(B),d)
    def metri(s,V):return (V-[0,s.y0,0])*s.k
    def giunti(s):
        g={k:s.metri(v) for k,v in s.J2.items()};g.update({k:s.metri(v) for k,v in s.PP.items()});a=g['ind1S']-g['mig1S'];g['asse']=nor(a);g['punta']=np.mean([g[d+'3S'] for d in('ind','med','anu','mig')],0);return g
    def espressione(s,mix):  # {unita' del viso: peso} -> spostamenti (forme di MPFB)
        D=np.zeros((s.nV,3))
        for k,w in mix.items():i,d=forma('expression/units/caucasian/'+k);D[i]+=d*w
        return D
