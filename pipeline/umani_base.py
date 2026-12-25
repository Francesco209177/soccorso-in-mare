"""Corpi umani realistici da MakeHuman (materiali CC0: maglia, forme, pelli, vestiti, capelli).
Qui solo numeri: forma, vestiti addosso, scheletro del gioco, espressioni del viso. Unita' finali: metri, y in alto, z avanti.
    from umani_base import Uomo; u=Uomo({...forme...}); p=u.vesti('clothes/male_casualsuit03/male_casualsuit03')"""
import json,re,os,numpy as np
DATI=os.environ.get('MH','/usr/share/makehuman/data')
PERS=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','persone.json')))
OSSA,PADRI,GIU=PERS['ossa'],PERS['padri'],{k:np.array(v) for k,v in PERS['uomo']['giunti'].items()}
# osso del gioco <- ossa di MakeHuman (senza lato)
MAPPA={'bacino':['root','spine05','pelvis'],'vita':['spine04','spine03'],'torace':['spine02','spine01','breast'],'collo':['neck01','neck02','neck03'],'testa':['head'],'cla':['clavicle','shoulder01'],'bra':['upperarm01','upperarm02'],'ava':['lowerarm01','lowerarm02'],
 'man':['wrist','metacarpal1','metacarpal2','metacarpal3','metacarpal4'],'cos':['upperleg01','upperleg02'],'gam':['lowerleg01','lowerleg02'],'pie':['foot','toe1-1','toe1-2','toe2-1','toe2-2','toe2-3','toe3-1','toe3-2','toe3-3','toe4-1','toe4-2','toe4-3','toe5-1','toe5-2','toe5-3'],
 'pol0':['finger1-1'],'pol1':['finger1-2'],'pol2':['finger1-3'],**{f'{d}{k}':[f'finger{n}-{k}'] for d,n in(('ind',2),('med',3),('anu',4),('mig',5)) for k in(1,2,3)}}
TESTA=('jaw','levator','oculi','orbicularis','oris','risorius','special','temporalis','tongue','eye')
nor=lambda v:v/np.linalg.norm(v)
def ruota(a,b):  # matrice che porta a su b
    a,b=nor(a),nor(b);v=np.cross(a,b);c=a@b
    if c>1-1e-9:return np.eye(3)
    k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+k+k@k/(1+c)
def asse(ax,an):
    ax=nor(np.asarray(ax,float));k=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(an)*k+(1-np.cos(an))*k@k
class Maglia:
    def __init__(s,V,F,U,FU,W,nome=''):s.V,s.F,s.U,s.FU,s.W,s.nome=V,F,U,FU,W,nome
def leggi(f):
    z=np.load(f);g=z['fgstr'].tobytes().decode();ix=list(z['fgidx'])+[len(g)];return z['coord'].astype(float),z['fvert'].astype(int),z['texco'].astype(float),z['fuvs'].astype(int),z['group'].astype(int),[g[a:b] for a,b in zip(ix,ix[1:])]
class Uomo:
    def __init__(s,forme,altezza=None):
        V,F,U,FU,G,N=leggi(DATI+'/3dobjs/base.npz');T=np.load(DATI+'/targets.npz')
        for k,w in forme.items():
            n='targets/'+k
            if n+'.index' not in T.files:raise SystemExit('forma ignota: '+k+'\n'+'\n'.join(x[8:-6] for x in T.files if x.endswith('.index') and k.split('/')[-1].split('-')[0] in x)[:3000])
            V[T[n+'.index']]+=T[n+'.vector'].astype(float)*w*(1e-3 if T[n+'.vector'].dtype.kind=='i' else 1)
        s.V0=V;s.N=N;b=G==N.index('body');s.F,s.FU,s.U=F[b],FU[b],U;s.rig=json.load(open(DATI+'/rigs/default.mhskel'));J=s.rig['joints'];s.j=lambda n:V[J[n]].mean(0)
        s.osso={k:(s.j(v['head']),v['parent']) for k,v in s.rig['bones'].items()};s.coda={k:s.j(v['tail']) for k,v in s.rig['bones'].items()}
        s.PM=json.load(open(DATI+'/rigs/default_weights.mhw'))['weights'];s.nV=len(V)
        # pesi sulle ossa del gioco
        inv={}
        for k,l in MAPPA.items():
            for m in l:
                for a,q in(('.L','S'),('.R','D')):
                    if m+a in s.rig['bones']:inv[m+a]=k+q if k+q in OSSA else k
                if m in s.rig['bones']:inv[m]=k
        for m in s.rig['bones']:
            if m not in inv:inv[m]='testa';assert m.startswith(TESTA),m
        s.inv=inv;W=np.zeros((len(V),len(OSSA)))
        for m,l in s.PM.items():
            if not l:continue
            a=np.array(l);W[a[:,0].astype(int),OSSA.index(inv[m])]+=a[:,1]
        s.W=W/np.maximum(W.sum(1,keepdims=True),1e-9);s.sc=1
    def proxy(s,f,scala=1.):
        V,F,U,FU,_,_=leggi(DATI+'/'+f+'.npz');T=open(DATI+'/'+f+'.mhclo').read().split('\n');sc=np.ones(3);R=[];D=set();st='';mat=None;zd=0
        for l in T:
            q=l.split('#')[0].split()
            if not q:continue
            if q[0] in('x_scale','y_scale','z_scale'):a,b,d=int(q[1]),int(q[2]),float(q[3]);k='xyz'.index(q[0][0]);sc[k]=abs(s.V0[a,k]-s.V0[b,k])/d
            elif q[0]=='verts':st='v'
            elif q[0]=='delete_verts':st='d'
            elif q[0]=='material':mat=q[1]
            elif q[0]=='vertexboneweights_file':continue
            elif st=='v' and re.match(r'^\d+$',q[0]):R.append([int(q[0]),0,1,1,0,0,0,0,0] if len(q)==1 else [int(q[0]),int(q[1]),int(q[2])]+[float(x) for x in q[3:9]])
            elif st=='d' and re.match(r'^\d+$',q[0]):
                p=l.replace('-',' - ').split();i=0
                while i<len(p):
                    if i+2<len(p) and p[i+1]=='-':D|=set(range(int(p[i]),int(p[i+2])+1));i+=3
                    else:D.add(int(p[i]));i+=1
            elif not re.match(r'^-?\d',q[0]):st=''
        R=np.array(R);I=R[:,:3].astype(int);w=R[:,3:6];o=R[:,6:9]*sc*scala;assert len(R)==len(V),(len(R),len(V))
        m=Maglia((s.V0[I]*w[...,None]).sum(1)+o,F,U,FU,s.nW((s.W[I]*w[...,None]).sum(1)),f.split('/')[-1]);m.ref=(I,w);m.via=D;m.mat=mat;return m
    @staticmethod
    def nW(W):W=np.maximum(W,0);return W/np.maximum(W.sum(1,keepdims=True),1e-9)
    def pelle(s,via=()):  # la pelle senza cio' che sta sotto i vestiti
        v=np.zeros(s.nV,bool);v[list(via)]=1;k=~v[s.F].all(1);return Maglia(s.V0.copy(),s.F[k],s.U,s.FU[k],s.W.copy(),'pelle')
    # ── espressioni: pose del viso di MakeHuman, un fotogramma per unita'
    def unita(s):
        if hasattr(s,'_u'):return s._u
        t=open(DATI+'/poseunits/face-poseunits.bvh').read();h,m=t.split('MOTION');N=[];st=[]
        for l in h.split('\n'):
            q=l.split()
            if not q:continue
            if q[0] in('ROOT','JOINT'):N.append([q[1],None,None]);st.append(q[1])
            elif q[0]=='CHANNELS':N[-1][1]=q[2:]
            elif q[0]=='OFFSET' and N[-1][2] is None and st[-1]==N[-1][0]:N[-1][2]=[float(x) for x in q[1:4]]
        L=[l.split() for l in m.strip().split('\n')[2:] if l.strip()];L=np.array(L,float);D={};c=0
        for n,ch,_ in N:
            for k in ch or[]:D.setdefault(n,[]).append((k,L[:,c]));c+=1
        s._u=(json.load(open(DATI+'/poseunits/face-poseunits.json'))['framemapping'],D);return s._u
    def smorfia(s,mix):  # {unita':peso} -> spostamento di ogni vertice della base (unita' originali)
        nm,D=s.unita();RL={}
        for b,ch in D.items():
            M=np.eye(3)
            for k,v in ch:
                if not k.endswith('rotation'):continue
                a=sum(w*(v[nm.index(u)]-v[0]) for u,w in mix.items());M=M@asse({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[k[0]],np.radians(a))
            RL[b]=M
        GR,GT={},{};
        def glob(b):
            if b in GR:return
            h,p=s.osso[b]
            if p is None:GR[b]=RL.get(b,np.eye(3));GT[b]=h;return
            glob(p);GR[b]=GR[p]@RL.get(b,np.eye(3));GT[b]=GT[p]+GR[p]@(h-s.osso[p][0])
        for b in s.osso:glob(b)
        O=np.zeros_like(s.V0);S=np.zeros(s.nV)
        for b,l in s.PM.items():
            if not l:continue
            a=np.array(l);i=a[:,0].astype(int);O[i]+=a[:,1:2]*((s.V0[i]-s.osso[b][0])@GR[b].T+GT[b]);S[i]+=a[:,1]
        k=S>.5;R=np.zeros_like(O);R[k]=O[k]/S[k,None]-s.V0[k];return R
    # ── scheletro del gioco: giunti, posa di riposo con le braccia lungo i fianchi, metri
    def scheletro(s,altezza=1.74):
        h=lambda m:s.osso[m][0];J={'bacino':h('spine05'),'vita':h('spine04'),'torace':h('spine02'),'collo':h('neck01'),'testa':h('head')}
        for q,a in(('S','.L'),('D','.R')):
            for k,m in dict(cla='clavicle',bra='upperarm01',ava='lowerarm01',man='wrist',cos='upperleg01',gam='lowerleg01',pie='foot',pol0='finger1-1',pol1='finger1-2',pol2='finger1-3').items():J[k+q]=h(m+a)
            for d,n in(('ind',2),('med',3),('anu',4),('mig',5)):
                for k in(1,2,3):J[f'{d}{k}{q}']=h(f'finger{n}-{k}{a}')
            J['dit'+q]=np.mean([J[f'{d}1{q}'] for d in('ind','med','anu','mig')],0);J['fal'+q]=np.mean([J[f'{d}2{q}'] for d in('ind','med','anu','mig')],0);J['pol'+q]=J['pol1'+q].copy()
        P={d+'pu':s.coda[f'finger{n}-3.L'] for d,n in(('pol',1),('ind',2),('med',3),('anu',4),('mig',5))};s.J,s.P=J,P;s.alt=altezza
        # braccia: dalla posa a V del modello a quella di riposo del gioco, un osso alla volta
        RG={b:np.eye(3) for b in OSSA};TG={b:np.zeros(3) for b in OSSA}
        def figli(i):return [k for k,p in enumerate(PADRI) if p==i]
        def giro(b,R):  # ruota b e tutto quello che ne discende attorno al suo giunto
            c=J2[b].copy();st=[OSSA.index(b)]
            while st:
                i=st.pop();n=OSSA[i];J2[n]=c+R@(J2[n]-c);RG[n]=R@RG[n];TG[n]=c+R@(TG[n]-c) if n in fatti else c+R@(-c);fatti.add(n);st+=figli(i)
        J2={k:v.copy() for k,v in J.items()};fatti=set()
        PP={}
        for q in'SD':
            for a,b in(('bra','ava'),('ava','man')):giro(a+q,ruota(J2[b+q]-J2[a+q],GIU[b+q]-GIU[a+q]))
            # mano: dita nella direzione di riposo e nocche girate come nel modello del gioco
            f=lambda D:nor(D['med1'+q]-D['man'+q]);k=lambda D:nor(D['ind1'+q]-D['mig1'+q])
            giro('man'+q,ruota(f(J2),f(GIU)));a=f(J2);p,r=k(J2),k(GIU);p=nor(p-a*(p@a));r=nor(r-a*(r@a));an=np.arctan2(np.cross(p,r)@a,p@r);giro('man'+q,asse(a,an));s.torc=an
        s.RG,s.TG,s.J2=RG,TG,J2;s.k=1.;s.y0=0
        for k,v in P.items():i=OSSA.index(k[:3]+('2' if k[:3]=='pol' else '3')+'S');PP[k]=s.muovi(v[None],np.eye(len(OSSA))[i][None])[0]
        s.PP=PP
    def muovi(s,V,W):
        O=np.zeros_like(V)
        for i,b in enumerate(OSSA):
            w=W[:,i:i+1]
            if w.any():O+=w*(V@s.RG[b].T+s.TG[b])
        return O
    def fissa(s,y0,altezza_testa):  # scala in metri: y0 la suola, altezza della cima della testa
        s.k=s.alt/(altezza_testa-y0);s.y0=y0
    def metri(s,V):return (V-[0,s.y0,0])*s.k
    def giunti(s):
        g={k:s.metri(v) for k,v in s.J2.items()};g.update({k:s.metri(v) for k,v in s.PP.items()});a=g['ind1S']-g['mig1S'];g['asse']=nor(a);g['punta']=np.mean([g[d+'3S'] for d in('ind','med','anu','mig')],0);return g
