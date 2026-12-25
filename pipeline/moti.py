"""Movimenti della folla: dai cicli CC0 di Mesh2Motion (https://mesh2motion.org, licenza CC0) allo scheletro leggero delle figure del porto.
Solo numpy. Si usa da folla.py; da solo disegna le prove: python3 moti.py cartella_glb foglio.png [nome...]"""
import sys,os,math,json,struct
import numpy as np
OSSA=[('bacino',None),('vita','bacino'),('torace','vita'),('collo','torace'),('testa','collo')]
for s in'SD':OSSA+=[('cla'+s,'torace'),('bra'+s,'cla'+s),('ava'+s,'bra'+s),('man'+s,'ava'+s),('dit'+s,'man'+s)]
for s in'SD':OSSA+=[('cos'+s,'bacino'),('gam'+s,'cos'+s),('pie'+s,'gam'+s),('pun'+s,'pie'+s)]
OI={b:i for i,(b,_) in enumerate(OSSA)};PADRE=[-1 if p is None else OI[p] for _,p in OSSA];NO=len(OSSA)
SORG=dict(bacino='pelvis',vita='spine_01',torace='spine_03',collo='neck_01',testa='head')
for s,q in(('S','l'),('D','r')):SORG.update({'cla'+s:'clavicle_'+q,'bra'+s:'upperarm_'+q,'ava'+s:'lowerarm_'+q,'man'+s:'hand_'+q,'dit'+s:'middle_02_'+q,'cos'+s:'thigh_'+q,'gam'+s:'calf_'+q,'pie'+s:'foot_'+q,'pun'+s:'ball_'+q})
# --- algebra: matrici 3x3 e quaternioni xyzw
def nz(v):v=np.asarray(v,float);return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def q2m(q):
    x,y,z,w=np.moveaxis(np.asarray(q,float),-1,0);return np.stack([np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],-1),np.stack([2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],-1),np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1)],-2)
def m2q(m):
    m=np.asarray(m,float);t=np.trace(m)
    if t>0:s=math.sqrt(t+1)*2;q=[(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s,s/4]
    else:
        i=int(np.argmax(np.diag(m)));j,k=(i+1)%3,(i+2)%3;s=math.sqrt(max(m[i,i]-m[j,j]-m[k,k]+1,1e-12))*2;q=[0]*4;q[i]=s/4;q[3]=(m[k,j]-m[j,k])/s;q[j]=(m[j,i]+m[i,j])/s;q[k]=(m[k,i]+m[i,k])/s
    q=np.array(q);q/=np.linalg.norm(q);return q if q[3]>=0 else -q
def asse(a,t):
    a=nz(a);c,s=math.cos(t),math.sin(t);x,y,z=a;K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+s*K+(1-c)*K@K
RX=lambda t:asse([1,0,0],t);RY=lambda t:asse([0,1,0],t);RZ=lambda t:asse([0,0,1],t)
def porta(a,b):  # rotazione minima da a verso b
    a,b=nz(a),nz(b);v=np.cross(a,b);s=np.linalg.norm(v);c=float(a@b)
    if s<1e-9:return np.eye(3) if c>0 else asse(np.cross(a,[1,0,0]) if abs(a[0])<.9 else np.cross(a,[0,1,0]),math.pi)
    return asse(v/s,math.atan2(s,c))
def telaio(f,l):f=nz(f);l=nz(np.asarray(l)-f*np.dot(l,f));return np.stack([f,l,np.cross(f,l)],1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def lerpR(A,B,t):  # miscela di due rotazioni
    D=A.T@B;c=max(-1,min(1,(np.trace(D)-1)/2));a=math.acos(c)
    if a<1e-6:return A
    v=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]]);return A@asse(v,a*t) if np.linalg.norm(v)>1e-9 else (A if t<.5 else B)
# --- lettura glb gia' scompattati
CT={5120:'i1',5121:'u1',5122:'i2',5123:'u2',5125:'u4',5126:'f4'};NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
class Glb:
    def __init__(s,p):
        b=open(p,'rb').read();o=12;s.B=b''
        while o<len(b):
            n,t=struct.unpack('<II',b[o:o+8]);d=b[o+8:o+8+n];o+=8+n
            if t==0x4E4F534A:s.J=json.loads(d)
            elif t==0x004E4942:s.B=d
        s.N=s.J['nodes'];s.pa=[-1]*len(s.N)
        for i,n in enumerate(s.N):
            for c in n.get('children',[]):s.pa[c]=i
        s.nome={n.get('name'):i for i,n in enumerate(s.N)};s.ord=[];
        def giu(i):
            s.ord.append(i);[giu(c) for c in s.N[i].get('children',[])]
        [giu(i) for i,p in enumerate(s.pa) if p<0]
    def acc(s,i):
        a=s.J['accessors'][i];n=NC[a['type']];dt=np.dtype('<'+CT[a['componentType']]);v=s.J['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',0) or n*dt.itemsize;c=a['count']
        x=np.frombuffer(s.B,dt,c*n,o).reshape(c,n) if st==n*dt.itemsize else np.stack([np.frombuffer(s.B,dt,n,o+k*st) for k in range(c)])
        return x.astype(float)/np.iinfo(dt).max if a.get('normalized') else x.astype(float)
    def mondo(s,tt):
        """rotazioni e posizioni nel mondo di ogni nodo agli istanti tt (senza animazione se tt=None)"""
        n=1 if tt is None else len(tt);T=[np.repeat(np.array(q.get('translation',[0,0,0]),float)[None],n,0) for q in s.N];Q=[np.repeat(np.array(q.get('rotation',[0,0,0,1]),float)[None],n,0) for q in s.N]
        if tt is not None:
            a=s.J['animations'][0]
            for c in a['channels']:
                q=a['samplers'][c['sampler']];t=s.acc(q['input'])[:,0];v=s.acc(q['output']);i=c['target']['node'];p=c['target']['path']
                if p=='scale':continue
                k=np.clip(np.searchsorted(t,tt,side='right')-1,0,len(t)-1);k2=np.minimum(k+1,len(t)-1);f=np.where(t[k2]>t[k],(tt-t[k])/np.maximum(t[k2]-t[k],1e-9),0).clip(0,1)[:,None]
                if q.get('interpolation')=='STEP':f=f*0
                A,B=v[k],v[k2]
                if p=='rotation':B=B*np.where((A*B).sum(1,keepdims=True)<0,-1,1);Q[i]=nz(A+(B-A)*f)
                else:T[i]=A+(B-A)*f
        R=[None]*len(s.N);P=[None]*len(s.N)
        for i in s.ord:
            m=q2m(Q[i]);p=s.pa[i]
            if p<0:R[i],P[i]=m,T[i]
            else:R[i]=R[p]@m;P[i]=P[p]+(R[p]@T[i][:,:,None])[:,:,0]
        return R,P
    def durata(s):return max(s.acc(q['input']).max() for q in s.J['animations'][0]['samplers'])
class Moti:
    """J: giunti a riposo (Y in alto, guarda verso +Z) dello scheletro leggero"""
    def __init__(s,dir_,J):
        s.dir=dir_;s.J={k:np.asarray(v,float) for k,v in J.items()};s.A={};g=Glb(dir_+'/human_animations_rest-pose.glb');R,P=g.mondo(np.array([0.]));s.R0={b:R[g.nome[n]][0] for b,n in SORG.items()};s.P0={n:P[i][0] for n,i in g.nome.items() if n}
        p=s.P0;J=s.J
        for b,_ in OSSA:s.A[b]=np.eye(3)
        for q,l in(('S','l'),('D','r')):
            s.A['bra'+q]=porta(J['ava'+q]-J['bra'+q],p['lowerarm_'+l]-p['upperarm_'+l]);s.A['ava'+q]=porta(J['man'+q]-J['ava'+q],p['hand_'+l]-p['lowerarm_'+l])
            s.A['man'+q]=telaio(p['middle_01_'+l]-p['hand_'+l],p['index_01_'+l]-p['pinky_01_'+l])@telaio(J['med'+q]-J['man'+q],J['ind'+q]-J['mig'+q]).T;s.A['dit'+q]=s.A['man'+q]
            s.A['cos'+q]=porta(J['gam'+q]-J['cos'+q],p['calf_'+l]-p['thigh_'+l]);s.A['gam'+q]=porta(J['pie'+q]-J['gam'+q],p['foot_'+l]-p['calf_'+l])
        s.k=(J['cosS'][1]-J['pieS'][1])/(p['thigh_l'][1]-p['foot_l'][1]);s.L={q:(np.linalg.norm(J['gam'+q]-J['cos'+q]),np.linalg.norm(J['pie'+q]-J['gam'+q]),np.linalg.norm(J['ava'+q]-J['bra'+q]),np.linalg.norm(J['man'+q]-J['ava'+q])) for q in'SD'}
    def pos(s,R,p):
        """posizioni dei giunti date le rotazioni nel mondo e la posizione del bacino"""
        X={'bacino':np.asarray(p,float)}
        for b,q in OSSA[1:]:X[b]=X[q]+R[q]@(s.J[b]-s.J[q])
        return X
    def ik(s,R,X,rad,mid,fin,T,polo=None):
        """porta l'estremita' fin in T piegando rad e mid; polo: verso del gomito o del ginocchio (mondo)"""
        H=X[rad];q=rad[-1];L1,L2=(s.L[q][:2] if rad[:3]=='cos' else s.L[q][2:]);d=np.asarray(T,float)-H;n=np.linalg.norm(d);n=min(max(n,abs(L1-L2)+.005),(L1+L2)*.9995);u=nz(d);K=X[mid]-H;h=(np.asarray(polo,float) if polo is not None else K);h=h-u*(h@u)
        if np.linalg.norm(h)<1e-5:h=np.cross(u,[1,0,0]);
        h=nz(h);a=(L1*L1+n*n-L2*L2)/(2*n);k=H+u*a+h*math.sqrt(max(L1*L1-a*a,0));T=H+u*n
        R[rad]=porta(R[rad]@(s.J[mid]-s.J[rad]),k-H)@R[rad];R[mid]=porta(R[mid]@(s.J[fin]-s.J[mid]),T-k)@R[mid]
    def clip(s,f,fps=16,t0=0.,t1=None,piedi=True,largo=.022,giro=True):
        """riporta una animazione: elenco di fotogrammi (R per osso, posizione del bacino)"""
        g=Glb(f'{s.dir}/human_animations_{f}.glb');D=g.durata();t1=D if t1 is None else t1;n=max(2,round((t1-t0)*fps));tt=t0+(t1-t0)*np.arange(n+(0 if giro else 1))/n;R,P=g.mondo(tt);o=[]
        for i in range(len(tt)):
            Rt={b:R[g.nome[m]][i]@s.R0[b].T@s.A[b] for b,m in SORG.items()};pb=s.J['bacino']+s.k*(P[g.nome['pelvis']][i]-s.P0['pelvis']);X=s.pos(Rt,pb)
            if piedi:
                for q,l in(('S','l'),('D','r')):
                    e=1 if q=='S' else -1;a=P[g.nome['foot_'+l]][i]*s.k+[e*largo,s.J['pieS'][1]-s.k*s.P0['foot_l'][1],s.J['pieS'][2]-s.k*s.P0['foot_l'][2]];s.ik(Rt,X,'cos'+q,'gam'+q,'pie'+q,a)
            o.append((Rt,pb))
        return dict(f=o,fps=n/(t1-t0),d=t1-t0,n=len(o))
    def velocita(s,c):
        """velocita' di avanzamento che tiene fermi i piedi in appoggio (m/s, a scala 1)"""
        v=[];X=[s.pos(*q) for q in c['f']];n=len(X)
        for q in'SD':
            P=np.array([x['pun'+q] for x in X]);y=P[:,1];z=np.roll(P[:,2],-1)-np.roll(P[:,2],1);k=y<y.min()+.018;v+=list(-z[k]*c['fps']/2)
        return float(np.median(v))
    def pacco(s,c):
        """quaternioni locali (x,y,z con w>=0) e bacino, pronti per il file"""
        o=[]
        for R,p in c['f']:
            r=[]
            for i,(b,q) in enumerate(OSSA):r+=list(m2q(R[b] if q is None else R[q].T@R[b])[:3])
            o.append(r+list(p-s.J['bacino']))
        return np.array(o)
# ── movimenti composti qui: gambe da un ciclo, braccia portate a bersaglio
def copia(c):return dict(c,f=[(dict(R),np.array(p)) for R,p in c['f']])
class Scena:
    """tutti i movimenti delle figure, con i nomi usati da vita.js"""
    def __init__(s,M):s.M=M;s.C={};s.OGG={};s.neutro=s.ritto(*M.clip('pick-up',12,0,.2)['f'][0]);s.tutti()
    def mano(s,R,X,q,T,f=None,l=None,polo=None,pugno=None):
        M=s.M;e=1 if q=='S' else -1;M.ik(R,X,'bra'+q,'ava'+q,'man'+q,np.asarray(T,float),(e*.5,-.6,-.6) if polo is None else polo)
        if f is not None:R['man'+q]=telaio(f,l)@telaio(M.J['med'+q]-M.J['man'+q],M.J['ind'+q]-M.J['mig'+q]).T
        if pugno is not None:R['dit'+q]=R['man'+q]@asse(M.J['ind'+q]-M.J['mig'+q],-e*pugno)
    def ritto(s,R,p):
        """posa di partenza: gambe quasi tese, piedi vicini, un poco aperti, peso su una gamba"""
        R=dict(R);p=np.array(p);p[0]=.018;p[1]=s.M.J['bacino'][1]-.007;R['bacino']=RZ(-.03)@R['bacino'];y=s.M.J['pieS'][1]
        for q,e,z,a in(('S',1,.045,.24),('D',-1,-.035,.16)):
            b=RY(e*a);R['pie'+q]=b;R['pun'+q]=b;X=s.M.pos(R,p);s.M.ik(R,X,'cos'+q,'gam'+q,'pie'+q,np.array([e*.098,y,z]),(e*.22,0,1));R['pie'+q]=b;R['pun'+q]=b
        return R,p
    def busto(s,R,avanti=0.,lato=0.,gira=0.,testa=0.,volta=0.):
        """piega il busto rispetto al bacino (radianti); la testa ha la sua inclinazione in piu'"""
        for b,k in(('vita',.4),('torace',1.),('collo',1.),('testa',1.)):R[b]=RY(gira*k)@RX(avanti*k)@RZ(lato*k)@R[b]
        for q in'SD':
            for b in('cla','bra','ava','man','dit'):R[b+q]=RY(gira)@RX(avanti)@RZ(lato)@R[b+q]
        R['collo']=RY(volta*.4)@RX(testa*.4)@R['collo'];R['testa']=RY(volta)@RX(testa)@R['testa']
    def gambe_di(s,c,base):
        """tiene il busto del movimento c e mette sotto bacino e gambe della posa base"""
        o=[]
        for i,(R,p) in enumerate(c['f']):
            B,pb=base if isinstance(base,tuple) else base[i%len(base)];D=B['bacino']@R['bacino'].T;N={}
            for b,_ in OSSA:N[b]=B[b] if b[:3] in('bac','cos','gam','pie','pun') else D@R[b]
            o.append((N,np.array(pb)))
        return dict(c,f=o)
    def lavora(s,base,durata,fps,fun,giro=True):
        """nuovo movimento: base = fotogrammi di partenza (posa o ciclo), fun(R,p,t,u) modifica e rende il bacino"""
        n=round(durata*fps);o=[]
        for i in range(n):
            u=i/n;B,p=base if isinstance(base,tuple) else base[int(u*len(base))%len(base)];R=dict(B);q=fun(R,np.array(p),u*durata,u);o.append((R,np.array(p) if q is None else q))
        return dict(f=o,fps=n/durata,d=durata,n=n)
    def piedi(s,R,p,F):
        """riporta le caviglie dove stavano (posizioni F) dopo aver mosso il bacino"""
        X=s.M.pos(R,p)
        for q in'SD':s.M.ik(R,X,'cos'+q,'gam'+q,'pie'+q,F[q])
    def attrezzo(s,nome,clip,osso,fr=0):
        """riferimento per gli oggetti in mano: porta un punto dal mondo (a fotogramma fr) alla posa di riposo dell'osso"""
        R,p=s.C[clip]['f'][fr];X=s.M.pos(R,p);A=R[osso].T;s.OGG[nome]=(osso,A,s.M.J[osso]-A@X[osso]);return R,X
    def metti(s,n,c,**k):c.update(k);s.C[n]=c
    def tutti(s):
        M=s.M;N=s.neutro;sin,cos,pi=math.sin,math.cos,math.pi;X0=M.pos(*N);F0={q:X0['pie'+q].copy() for q in'SD'};cl=lambda n,f=10,a=0.,b=None,**k:M.clip(n,f,a,b,**k);B2=2*pi
        # in piedi
        def fermo(R,p,t,u):
            a=B2*u;p=p+[.022*sin(a),-.003+.003*cos(2*a),0];R['bacino']=RZ(-.035*sin(a))@R['bacino'];s.busto(R,.02+.012*sin(a*2),.03*sin(a),.05*sin(a+.6),.04*sin(a*2+1),.30*sin(a+1.2)*abs(sin(a*.5+.4)));s.piedi(R,p,F0);return p
        s.metti('fermo',s.lavora(N,6.4,7,fermo));fb=s.C['fermo']['f']
        for n,o in(('parla','idle-talking'),('conserte','idle-foldarms'),('ascolta','idle-listening'),('telefono','idle-talkingphone')):
            c=cl(o,10);k=max(1,round(6.4/c['d']));c=dict(c,f=[c['f'][i%c['n']] for i in range(c['n']*(k if n!='parla' else 1))]);c['n']=len(c['f']);c['d']=c['n']/c['fps'];s.metti(n,s.gambe_di(c,[fb[int(i/c['n']*len(fb))] for i in range(c['n'])]))
        s.metti('ringhiera',cl('idle-rail',8));s.metti('saluta',s.gambe_di(cl('cheer-one-arms',12),N));s.metti('cenno',cl('greeting',10,.4,4.5),una=1)
        def dietro(R,p,t,u):  # mani dietro la schiena, a guardare i lavori
            q=fermo(R,p,t,u);X=M.pos(R,q)
            for h,e in(('S',1),('D',-1)):s.mano(R,X,h,(e*.035+.022*sin(B2*u),.955+.02*e,-.165),(-e*.8,-.6,-.1),(-e*.2,.3,-.9),(e*.8,0,-.6),.5)
            return q
        s.metti('dietro',s.lavora(N,6.4,6,dietro))
        # in cammino
        for n,o,f in(('cammina','walk',14),('camminaD','walk-female',14),('calmo','walk-relaxed',14),('porta','walk-carry',12),('messaggia','texting-walk',14),('corre','jog',16),('correD','run-female',16)):c=cl(o,f);s.metti(n,c,v=M.velocita(c))
        def sopra(base,fun,n=None):  # aggiunge braccia a un ciclo di cammino
            c=copia(s.C[base]);
            for i,(R,p) in enumerate(c['f']):q=fun(R,p,i/c['n']);c['f'][i]=(R,p if q is None else q)
            return c
        def spinge(R,p,u):
            s.busto(R,.16,testa=-.12);X=M.pos(R,p)
            for q,e in(('S',1),('D',-1)):s.mano(R,X,q,(e*.235,1.00+.008*sin(u*2*B2),.44),(0,-.25,1),(-e*.9,.3,0),(e*.8,-.6,-.4),1.0)
        s.metti('spinge',sopra('cammina',spinge),v=s.C['cammina']['v'])
        def bastone(R,p,u):
            s.busto(R,.20,testa=-.10);f=(u+.55)%1;f=f/.62 if f<.62 else 1-(f-.62)/.38;alza=0 if (u+.55)%1<.62 else sin(((u+.55)%1-.62)/.38*pi);v=.16;X=M.pos(R,p);T=np.array([-.31,.84+.05*alza,.30-.36*f]);giu=nz([-.04,-1,(.18-.40*f)*.35+.12*alza]);s.mano(R,X,'D',T,nz([.05,-.35,1.]),(.15,.9,.35),(-.5,-.5,-.7),1.1);R['manD']=porta(R['manD']@np.array([0.,0,0])+giu,giu)@R['manD']
        s.metti('bastone',sopra('calmo',bastone),v=s.C['calmo']['v'])
        def ombrello(R,p,u):X=M.pos(R,p);s.mano(R,X,'D',(-.17,1.12+.012*sin(u*2*B2),.21),(.35,.25,.9),(0,.95,-.2),(-.6,-.7,-.2),1.3)
        s.metti('ombrello',sopra('cammina',ombrello),v=s.C['cammina']['v'])
        def vassoio(R,p,u):X=M.pos(R,p);s.mano(R,X,'D',(-.27,1.27+.006*sin(u*2*B2),.13),(.15,.05,1),(1,0,-.1),(-.6,-.8,-.3),.1);R['manD']=porta(R['manD']@(M.J['med'+'D']-M.J['manD']),(.35,-.12,.93))@R['manD'];n=R['manD']@nz(np.cross(M.J['medD']-M.J['manD'],M.J['indD']-M.J['migD']));R['manD']=porta(n*(1 if n[1]>0 else -1),(0,1,0))@R['manD'];R['ditD']=R['manD']
        s.metti('vassoio',sopra('cammina',vassoio),v=s.C['cammina']['v'])
        def ripara(R,p,u):s.busto(R,.10);X=M.pos(R,p);s.mano(R,X,'D',(-.13,1.60,.17),(.85,.25,.2),(.1,.2,1),(-1,.2,.1),.3)
        s.metti('ripara',sopra('corre',ripara),v=s.C['corre']['v'])
        # seduti
        se=cl('sitting-idle',8);s.metti('siede',se);s.metti('siedep',cl('sitting-talking',10));s.metti('siedi',cl('sitting-enter',14,giro=False),una=1);s.metti('alzati',cl('sitting-exit',14,giro=False),una=1);S0=se['f'][0]
        def rete(R,p,t,u):
            a=B2*u*2;s.busto(R,.36+.03*sin(a),0,.07*sin(a+.5),.40,.10*sin(a*.5));X=M.pos(R,p);k=.5-.5*cos(a);h=ss(.15,.75,k);s.mano(R,X,'S',(.15+.012*sin(a),.735,.30+.01*cos(a)),(-.6,-.35,.6),(.2,.6,.6),(.8,-.5,-.3),1.15);s.mano(R,X,'D',(-.03-.29*h,.775+.17*h,.33-.05*h),(.7,-.25+.2*h,.55),(.1,.8,.5),(-.8,-.5,-.3),1.25)
        s.metti('rete',s.lavora(S0,5.2,10,rete))
        def beve(R,p,t,u):
            k=float(ss(.30,.42,u)*(1-ss(.56,.70,u)));s.busto(R,.10-.10*k,0,.05*sin(B2*u),-.02-.16*k,.25*sin(B2*u)*(1-k));X=M.pos(R,p);s.mano(R,X,'S',(.17,.80,.33),(-.55,-.12,.8),(-.1,.5,.4),(.9,-.4,-.2),.5);B=np.array([-.055,1.165,.215]);T=np.array([-.15,.82,.40]);s.mano(R,X,'D',T+(B-T)*k+[-.05*sin(pi*k),0,.06*sin(pi*k)],nz(np.array([.55,-.05,.85])*(1-k)+np.array([.75,.35,-.35])*k),(-.1,1,.1),(-.9,-.6,-.1),1.0)
        s.metti('beve',s.lavora(S0,6.,9,beve))
        def legge(R,p,t,u):
            s.busto(R,.06,0,0,.26,.16*sin(B2*u));X=M.pos(R,p)
            for q,e in(('S',1),('D',-1)):s.mano(R,X,q,(e*.20,.87+.006*sin(B2*u*2),.33),(-e*.35,.75,.45),(-e*.7,.1,-.5),(e*.7,-.8,-.1),1.0)
        s.metti('legge',s.lavora(S0,5.,6,legge))
        def bordo(R,p,t,u):  # seduti sul ciglio, gambe a penzoloni
            a=B2*u;s.busto(R,.05+.03*sin(a),0,.10*sin(a),.10,.35*sin(a+.8))
            for q,e,f in(('S',1,0),('D',-1,1.9)):R['cos'+q]=RY(e*.05)@porta(R['cos'+q]@(M.J['gam'+q]-M.J['cos'+q]),(e*.10,-.06,1))@R['cos'+q];g=.05+.20*sin(a*2+f);R['gam'+q]=porta(R['gam'+q]@(M.J['pie'+q]-M.J['gam'+q]),(e*.02,-1,g))@R['gam'+q];R['pie'+q]=RX(.35+.1*sin(a*2+f));R['pun'+q]=R['pie'+q]
            X=M.pos(R,p)
            for q,e in(('S',1),('D',-1)):s.mano(R,X,q,(e*.30,p[1]-.035,-.05),(e*.3,-.15,.9),(-e*.9,.2,.2),(e*.6,0,-.9),.3)
        s.metti('bordo',s.lavora(S0,5.,8,bordo))
        def timone(R,p,t,u):
            a=B2*u;s.busto(R,.02,0,-.18+.04*sin(a),0,.42+.30*sin(a));X=M.pos(R,p);s.mano(R,X,'D',(-.33+.03*sin(a*2),.74,-.16),(-.45,-.1,-.8),(.1,1,0),(-.8,-.2,.3),1.2);s.mano(R,X,'S',(.17,.63,.33),(-.25,-.45,.85),(-.8,.4,0),(.9,-.3,-.2),.5)
        s.metti('timone',s.lavora(S0,6.,7,timone))
        def rema(R,p,t,u):  # voga: phi=0 presa, mezzo giro in acqua, poi ritorno (stessi conti in vita.js per i remi)
            f=REMO(u);s.busto(R,.10+.42*f[2],0,0,-.05-.25*f[2],0);X=M.pos(R,p)
            for q,e in(('S',1),('D',-1)):s.mano(R,X,q,(e*(.16+.05*f[2]),f[1],f[0]),(-e*.55,-.15,.8),(-e*.85,.35,-.3),(e*.75,-.65,-.2),1.35)
        s.metti('rema',s.lavora(S0,2.9,14,rema))
        g=cl('guitar-playing',10);s.metti('chitarra',s.gambe_di(g,S0));s.metti('guida',cl('driving',5))
        # lavori in piedi o in ginocchio
        def canna(R,p,t,u):
            a=B2*u;p=p+[.012*sin(a),0,.008*cos(a)];s.busto(R,.05+.015*sin(a),0,-.12,.10,.12*sin(a+.5));s.piedi(R,p,F0);X=M.pos(R,p);k=.02*sin(a*3)*float(ss(.55,.6,u)*(1-ss(.72,.8,u)));s.mano(R,X,'D',(-.17,.95+k,.17),nz([.25,.35,.9]),(.35,.8,-.45),(-.7,-.6,-.4),1.4);s.mano(R,X,'S',(.03,1.115+k*2,.41),nz([-.75,.25,.6]),(.1,.9,-.35),(.7,-.7,-.1),1.4);return p
        s.metti('canna',s.lavora(N,7.,7,canna))
        def dipinge(R,p,t,u):
            a=B2*u*3;b=.5+.5*sin(a);s.busto(R,.06+.05*(1-b),0,.10+.06*sin(B2*u),.02-.12*b,-.1);p=p+[.03*sin(B2*u),0,0];s.piedi(R,p,F0);X=M.pos(R,p);s.mano(R,X,'D',(-.13-.10*sin(B2*u),1.02+.34*b,.47),nz([.1,.45,.9]),(.6,.6,-.3),(-.8,-.6,0),1.1);s.mano(R,X,'S',(.27,.93,.20),(-.1,-.2,1),(-.3,.9,.2),(.6,-.5,-.6),1.4);return p
        s.metti('dipinge',s.lavora(N,5.4,11,dipinge))
        def scopa(R,p,t,u):
            a=B2*u;s.busto(R,.20,0,.16*sin(a),.12,.05*sin(a));p=p+[.02*sin(a),-.01,0];s.piedi(R,p,F0);X=M.pos(R,p);T1=np.array([.02+.05*sin(a),1.17,.24]);T2=np.array([-.13+.16*sin(a),.86,.36+.02*cos(a)]);d=nz(T2-T1);s.mano(R,X,'S',T1,nz([-.8,-.1,.5]),-d,(.8,-.3,-.1),1.4);s.mano(R,X,'D',T2,nz([.75,-.25,.5]),-d,(-.8,-.5,-.3),1.4);return p
        s.metti('scopa',s.lavora(N,2.6,11,scopa))
        s.metti('aggiusta',cl('fixing-kneeling',10,1.45,5.1));s.metti('raccogli',cl('pick-up',12,giro=False),una=1);s.metti('tira',cl('rope-pull',12));s.metti('batte',cl('hammering',14))
        def tiene(R,p,t,u):  # fermo con le braccia della cassetta
            a=B2*u;P=s.C['porta']['f'][0];D=R['bacino']@P[0]['bacino'].T
            for b in('vita','torace','collo','testa')+tuple(x+q for q in'SD' for x in('cla','bra','ava','man','dit')):R[b]=D@P[0][b]
            s.busto(R,.02*sin(a),0,.03*sin(a),0,.2*sin(a));p=p+[.015*sin(a),0,0];s.piedi(R,p,F0);return p
        s.metti('tiene',s.lavora(N,4.,6,tiene))
def REMO(u):
    """mani del rematore nel giro u (0..1): distanza in avanti, quota, quanto e' proteso il busto"""
    a=u*2*math.pi;return .385+.215*math.cos(a),.905+.060*math.sin(a),.5+.5*math.cos(a+.25)
def disegna(M,clips,out,k=8,W=150,H=210,sc=92,ry=.6):
    """foglio di figurine a stecco: una riga per movimento, k istanti"""
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(W*k+90,H*len(clips)),'#fff');d=ImageDraw.Draw(im);V=RX(.18)@RY(ry)
    for r,(n,c) in enumerate(clips):
        d.text((4,r*H+6),f'{n}\n{c["d"]:.2f}s\n{c["n"]} f\n{c.get("v",0):.2f} m/s',fill='#000')
        for j in range(k):
            R,p=c['f'][min(int(j*c['n']/k),c['n']-1)];X=M.pos(R,p);cx,cy=90+W*(j+.5),(r+1)*H-24;f=lambda q:(cx+(V@q)[0]*sc,cy-(V@q)[1]*sc)
            for a in(-.5,0,.5):d.line([f(np.array([-.5,0,a])),f(np.array([.5,0,a]))],fill='#ddd');d.line([f(np.array([a,0,-.5])),f(np.array([a,0,.5]))],fill='#ddd')
            for b,q in OSSA:
                if q:d.line([f(X[q]),f(X[b])],fill='#c33' if b[-1]=='S' and b[:3] in('cla','bra','ava','man','dit','cos','gam','pie','pun') else '#36c' if b[-1]=='D' else '#222',width=3)
            for q in'SD':d.line([f(X['dit'+q]),f(X['dit'+q]+R['dit'+q]@(M.J['punta'+q]-M.J['dit'+q]))],fill='#a0a',width=2);d.line([f(X['pun'+q]),f(X['pun'+q]+R['pun'+q]@np.array([0,0,.08]))],fill='#0a0',width=3)
            t=X['testa']+R['testa']@np.array([0,.10,.02]);u=f(t);d.ellipse((u[0]-9,u[1]-11,u[0]+9,u[1]+11),outline='#222');a=f(t+R['testa']@np.array([0,0,.13]));d.line([u,a],fill='#f80',width=2)
    im.save(out)
def giunti(z,q='M'):
    """giunti dello scheletro leggero (Y in alto) da quelli misurati in persone.py"""
    J=z;TT=lambda p:np.array([p[0],p[2],-p[1]],float);o={}
    for b,_ in OSSA:
        if b[:3]!='pun':o[b]=TT(J[b])
    for s,e in(('S',1),('D',-1)):
        for a,b in(('med','med1'),('ind','ind1'),('mig','mig1')):o[a+s]=TT(np.array(J[b])*[e,1,1])
        o['punta'+s]=TT(np.array(J['punta'])*[e,1,1]);o['pun'+s]=o['pie'+s]+np.array([e*.016,-o['pie'+s][1]+.028,.128])
    return o
