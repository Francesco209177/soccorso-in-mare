"""Persone: dai corpi CC0 'Human Base Meshes' di Blender ricava uomo e donna vestiti da pescatori, con scheletro, pesi, colori e ombre di contatto cotte.
uso: python persone.py bundle.blend uscita.json cartella_npz [figura.png]   (python con bpy)"""
import bpy,sys,math,json,base64,heapq,zlib
import numpy as np
from mathutils import Vector,noise
from mathutils.bvhtree import BVHTree
BL,OUT,NPZ=sys.argv[1:4];FIG=sys.argv[4] if len(sys.argv)>4 else None
bpy.ops.wm.open_mainfile(filepath=BL)
MAT=dict(pelle=0,mano=1,occhio=2,capelli=3,barba=4,berretto=5,maglia=6,calzoni=7,stivali=8,giubbotto=9,strisce=10,cinghie=11,manoh=12)
BONES=[('bacino',None),('vita','bacino'),('torace','vita'),('collo','torace'),('testa','collo')]
for s in'SD':BONES+=[('cla'+s,'torace'),('bra'+s,'cla'+s),('ava'+s,'bra'+s),('man'+s,'ava'+s),('dit'+s,'man'+s),('fal'+s,'dit'+s),('pol'+s,'man'+s)]
for s in'SD':BONES+=[('cos'+s,'bacino'),('gam'+s,'cos'+s),('pie'+s,'gam'+s)]
for s in'SD': # in coda: tre falangi per dito e il pollice intero, per le mani nuove
    for d in('ind','med','anu','mig'):BONES+=[(d+'1'+s,'man'+s),(d+'2'+s,d+'1'+s),(d+'3'+s,d+'2'+s)]
    BONES+=[('pol0'+s,'man'+s),('pol1'+s,'pol0'+s),('pol2'+s,'pol1'+s)]
BI={b:i for i,(b,_) in enumerate(BONES)}
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def rumore(P,f,s=0):return np.array([noise.noise(Vector((p[0]*f+s,p[1]*f-s,p[2]*f+s*.7))) for p in P])
def maglia(o):
    m=o.data;n=len(m.vertices);V=np.empty(n*3);m.vertices.foreach_get('co',V);F=[tuple(p.vertices) for p in m.polygons];return V.reshape(-1,3).copy(),F
def adiac(F,n):
    A=[set() for _ in range(n)]
    for f in F:
        for i in range(len(f)):a,b=f[i],f[(i+1)%len(f)];A[a].add(b);A[b].add(a)
    return [np.array(sorted(a),int) for a in A]
def normali(V,F):
    T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V)
    for k in range(3):np.add.at(N,T[:,k],c)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
def liscia(X,A,n,k=.5,m=None):
    for _ in range(n):
        Y=np.array([X[a].mean(0) if len(a) else X[i] for i,a in enumerate(A)]);w=k if m is None else k*(m if X.ndim==1 else m[:,None]);X=X+(Y-X)*w
    return X
def orli(P,ff,n):
    """liscia solo il contorno aperto di una veste: gli orli diventano linee pulite"""
    cnt={}
    for f in ff:
        for i in range(len(f)):e=tuple(sorted((f[i],f[(i+1)%len(f)])));cnt[e]=cnt.get(e,0)+1
    vic={}
    for (a,b),c in cnt.items():
        if c==1:vic.setdefault(a,[]).append(b);vic.setdefault(b,[]).append(a)
    k=[i for i,v in vic.items() if len(v)==2]
    if not k:return P
    k=np.array(k);a=np.array([vic[i][0] for i in k]);b=np.array([vic[i][1] for i in k]);P=P.copy()
    for _ in range(n):P[k]=P[k]*.4+(P[a]+P[b])*.3
    return P
OCCHI=dict(uomo=(.0329,-.1218,1.5737),donna=(.0329,-.1216,1.5344))
def geod(V,A,src,lim=1e9):
    D=np.full(len(V),1e9);q=[(0.,int(s)) for s in src];[D.__setitem__(s,0.) for _,s in q];heapq.heapify(q)
    while q:
        d,a=heapq.heappop(q)
        if d>D[a] or d>lim:continue
        for b in A[a]:
            e=d+np.linalg.norm(V[a]-V[b])
            if e<D[b]:D[b]=e;heapq.heappush(q,(e,int(b)))
    return D
# --- giunti: misurati sull'uomo come medie di gruppi di vertici, valgono per la donna con gli stessi indici
VM,F0=maglia(bpy.data.objects['GEO-body_male_realistic']);VF,_=maglia(bpy.data.objects['GEO-body_female_realistic']);n0=len(VM);A0=adiac(F0,n0)
def fetta(x,z,r,f=None):
    k=np.hypot(VM[:,0]-x,VM[:,2]-z)<r
    if f is not None:k&=f
    i=np.flatnonzero(k);return i
G={}
def anello(p,d,r,lim):  # vertici di una fetta spessa attorno al punto p, perpendicolare a d
    d=np.array(d,float);d/=np.linalg.norm(d);q=VM-np.array(p);h=q@d;rr=np.linalg.norm(q-h[:,None]*d,axis=1);return np.flatnonzero((abs(h)<lim)&(rr<r))
G['bacino']=anello((0,0,.93),(0,0,1),.25,.02);G['vita']=anello((0,0,1.04),(0,0,1),.25,.02);G['torace']=anello((0,0,1.18),(0,0,1),.17,.02);G['collo']=anello((0,0,1.435),(0,0,1),.09,.015);G['testa']=anello((0,-.02,1.50),(0,0,1),.095,.012)
G['claS']=anello((.03,0,1.385),(1,0,0),.07,.02);G['braS']=anello((.185,0,1.335),(.8,0,-.6),.085,.02);G['avaS']=anello((.322,0,1.095),(.5,0,-.85),.075,.015);G['manS']=anello((.388,-.055,.885),(.25,-.2,-.93),.05,.008)
G['cosS']=anello((.100,0,.865),(0,0,1),.10,.02);G['gamS']=anello((.135,0,.468),(0,0,1),.09,.015);G['pieS']=anello((.186,0,.085),(0,0,1),.07,.012)
tips={'ind':9873,'med':9887,'anu':9682,'mig':9903,'pol':9921};DG={k:geod(VM,A0,[t],.2) for k,t in tips.items()};LEN=dict(ind=(.084,.044,.022),med=(.092,.048,.024),anu=(.086,.045,.022),mig=(.068,.034,.018),pol=(.070,.034,.034))
near=np.argmin(np.stack([DG[k] for k in tips]),0)
def nocca(k,d):
    i=list(tips).index(k);return np.flatnonzero((abs(DG[k]-d)<.0055)&(near==i))
def giunti(V):
    J={k:(V[i].min(0)+V[i].max(0))/2 for k,i in G.items()};J['claS']=np.array([.03,J['claS'][1],J['claS'][2]])
    for k,(a,b,c) in LEN.items():J[k+'1']=V[nocca(k,a)].mean(0);J[k+'2']=V[nocca(k,b)].mean(0);J[k+'3']=V[tips[k]]
    for k,(a,b,c) in LEN.items():J[k+'d']=V[nocca(k,c)].mean(0)
    J['pol0']=J['manS']+(J['pol1']-J['manS'])*.36
    J['ditS']=np.mean([J[k+'1'] for k in('ind','med','anu','mig')],0);J['falS']=np.mean([J[k+'2'] for k in('ind','med','anu','mig')],0);J['polS']=J['pol1']
    for k in('ind','med','anu','mig'):J[k+'1S'],J[k+'2S'],J[k+'3S']=J[k+'1'],J[k+'2'],J[k+'d']
    J['pol0S'],J['pol1S'],J['pol2S']=J['pol0'],J['pol1'],J['pol2']
    for k in list(J):
        if k.endswith('S'):J[k[:-1]+'D']=J[k]*[-1,1,1]
    J['asse']=J['ind1']-J['mig1'];J['punta']=np.mean([J[k+'3'] for k in('ind','med','anu','mig')],0);J['testa_su']=np.array([0,J['testa'][1],V[:,2].max()]);J['piede']=J['pieS']+[.02,-.16,-.06];return J
JM,JF=giunti(VM),giunti(VF)
for k in('bacino','torace','collo','testa','braS','avaS','manS','ditS','falS','polS','cosS','gamS','pieS'):print(k,JM[k].round(3),JF[k].round(3))
# --- pesi automatici sull'uomo (calore delle ossa), poi le falangi si sommano
o=bpy.data.objects['GEO-body_male_realistic']
for c in list(bpy.data.objects):
    if c is not o:bpy.data.objects.remove(c)
bpy.context.scene.collection.objects.link(o) if o.name not in bpy.context.scene.collection.all_objects else None
o.modifiers.clear();o.parent=None;o.location=(0,0,0);o.hide_viewport=False;o.hide_set(False);o.hide_select=False
arm=bpy.data.armatures.new('a');ao=bpy.data.objects.new('a',arm);bpy.context.scene.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT')
def osso(n,a,b,p=None):
    e=arm.edit_bones.new(n);e.head=Vector(a);e.tail=Vector(b)
    if p:e.parent=arm.edit_bones[p]
J=JM;osso('bacino',J['bacino'],J['vita']);osso('vita',J['vita'],J['torace'],'bacino');osso('torace',J['torace'],J['collo'],'vita');osso('collo',J['collo'],J['testa'],'torace');osso('testa',J['testa'],J['testa_su'],'collo')
for s,k in(('S',1),('D',-1)):
    q=lambda p:np.array(p)*[k,1,1];osso('cla'+s,q(J['claS']),q(J['braS']),'torace');osso('bra'+s,q(J['braS']),q(J['avaS']),'cla'+s);osso('ava'+s,q(J['avaS']),q(J['manS']),'bra'+s);osso('man'+s,q(J['manS']),q(J['ditS']),'ava'+s)
    for d in('ind','med','anu','mig'):osso(d+'1'+s,q(J[d+'1']),q(J[d+'2']),'man'+s);osso(d+'2'+s,q(J[d+'2']),q(J[d+'d']),d+'1'+s);osso(d+'3'+s,q(J[d+'d']),q(J[d+'3']),d+'2'+s)
    osso('pol0'+s,q(J['pol0']),q(J['pol1']),'man'+s);osso('pol1'+s,q(J['pol1']),q(J['pol2']),'pol0'+s);osso('pol2'+s,q(J['pol2']),q(J['pol3']),'pol1'+s);osso('cos'+s,q(J['cosS']),q(J['gamS']),'bacino');osso('gam'+s,q(J['gamS']),q(J['pieS']),'cos'+s);osso('pie'+s,q(J['pieS']),q(J['piede']),'gam'+s)
bpy.ops.object.mode_set(mode='OBJECT');bpy.ops.object.select_all(action='DESELECT');o.select_set(True);ao.select_set(True);bpy.context.view_layer.objects.active=ao;bpy.ops.object.parent_set(type='ARMATURE_AUTO')
W=np.zeros((n0,len(BONES)));gn=[g.name for g in o.vertex_groups]
for v in o.data.vertices:
    for g in v.groups:
        n=gn[g.group]
        if n in BI:W[v.index,BI[n]]+=g.weight
print('senza peso',int((W.sum(1)<.01).sum()));W[W.sum(1)<.01,0]=1;W/=W.sum(1,keepdims=True);W=liscia(W,A0,2,.5);W/=W.sum(1,keepdims=True);dom=W.argmax(1)
DITA=[a+k+s for s in'SD' for a in('ind','med','anu','mig','pol') for k in'0123' if a+k+s in BI]
# livello 1 e UV delle isole di mano e volto
def carica(g):
    D=np.load(f'{NPZ}/{g}.npz');V1,L1,U1=D['V1'].astype(float),D['L1'],D['U1'];pad=np.repeat(np.arange(len(D['t0'])),D['t0']);assert len(pad)==len(L1);n1=len(V1)
    N1=np.zeros_like(V1);c=np.cross(V1[L1[:,2]]-V1[L1[:,0]],V1[L1[:,3]]-V1[L1[:,1]])
    for k in range(4):np.add.at(N1,L1[:,k],c)
    N1/=np.maximum(np.linalg.norm(N1,axis=1,keepdims=True),1e-12)
    # pesi ai vertici nuovi: medi fra i vicini del livello sotto
    W1=np.zeros((n1,len(BONES)));W1[:n0]=W;e=np.r_[L1[:,[0,1]],L1[:,[1,2]],L1[:,[2,3]],L1[:,[3,0]]];e=np.r_[e,e[:,::-1]];spig=np.zeros(n1,bool)
    k=(e[:,0]>=n0)&(e[:,1]<n0);np.add.at(W1,e[k,0],W[e[k,1]]);spig[e[k,0]]=True;ct=W1[n0:].sum(1);cent=np.arange(n1)>=n0;cent&=~spig;W1[spig]/=W1[spig].sum(1,keepdims=True)
    k=cent[e[:,0]]&spig[e[:,1]];Wc=np.zeros_like(W1);np.add.at(Wc,e[k,0],W1[e[k,1]]);W1[cent]=Wc[cent]/np.maximum(Wc[cent].sum(1,keepdims=True),1e-9)
    U0=[]  # nella donna molte facce partono da un altro vertice: si riallineano alle nostre
    for i,(a,b) in enumerate(zip(D['s0'],D['t0'])):
        L=D['L0'][a:a+b].tolist();f=F0[i];j=L.index(f[0]);o=[(j+q)%b for q in range(b)]
        if L[o[1]]!=f[1]:o=[(j-q)%b for q in range(b)]
        assert [L[q] for q in o]==list(f);U0.append(D['U0'][a:a+b][o])
    return dict(V1=V1,L1=L1,U1=U1,pad=pad,N1=N1,W1=W1,U0=U0)
SC=dict(uomo=carica('male'),donna=carica('female'));NEU=(.0012,.005)
def atl(u,don):  # dalle isole del modello all'atlante mano | uomo | donna
    c=u.mean(0);t=int(c[0]//1);r=int(c[1]//1);o=np.array([t,r])
    if r not in(0,2):return np.full((len(u),2),NEU)
    if t==2:return (u-o)*[1/3,1]
    if t==0:return (u-o+[2 if don else 1,0])*[1/3,1]
    return np.full((len(u),2),NEU)
def atv(u):  # vesti: otto riquadri nella striscia alta della mappa del rilievo; le v partono da 2 per riconoscerle
    u=np.array(u);c=u.mean(0);t,r=int(c[0]//1),int(c[1]//1);k=VES.get((t,r%2))
    return np.full((len(u),2),NEU) if k is None else (u-[t,r]+[k,0])/[8,1]*[1,.9]+[0,.08]
VES={(0,1):0,(1,1):1,(3,0):2,(2,1):3,(5,0):4,(6,0):5,(7,0):6,(8,0):7}
def seg(V,a,b):d=b-a;return ((V-a)@d)/(d@d)
def stoffa(P,ff,use,collidi,pin,nome,allarga=.05,rig=(10,4,.35),fot=45,liv=1):
    """la stoffa cade sul corpo: simulazione, poi la forma larga resta nella maglia e le pieghe fini vanno nella mappa (gente/veste_<nome>.npz)"""
    n=len(np.unique(use));fb=[f for f in ff if max(f)<n];U0=SC['uomo']['U0'];fid={tuple(sorted(f)):i for i,f in enumerate(F0)};uu=[]
    for f in fb:
        i=fid[tuple(sorted(int(use[a]) for a in f))];g=list(F0[i]);uu.append([U0[i][g.index(int(use[a]))] for a in f])
    sc=bpy.context.scene;m=bpy.data.meshes.new('s');m.from_pydata([tuple(p) for p in P[:n]],[],fb);m.uv_layers.new(name='uv').data.foreach_set('uv',np.concatenate(uu).ravel().astype(np.float32));b=bpy.data.objects.new('s',m);sc.collection.objects.link(b);bpy.context.view_layer.objects.active=b;bpy.ops.object.select_all(action='DESELECT');b.select_set(True)
    g=b.vertex_groups.new(name='pin');[g.add([i],float(pin[i]),'REPLACE') for i in range(n) if pin[i]>.01]
    q=b.modifiers.new('u','SUBSURF');q.levels=liv;bpy.ops.object.modifier_apply(modifier='u')
    co=[]
    for CV,CF in collidi:
        cm=bpy.data.meshes.new('c');cm.from_pydata([tuple(p) for p in CV],[],[f for f in CF]);c=bpy.data.objects.new('c',cm);sc.collection.objects.link(c);k=c.modifiers.new('k','COLLISION');c.collision.thickness_outer=.004;c.collision.cloth_friction=12;co.append(c)
    k=b.modifiers.new('t','CLOTH');t=k.settings;t.quality=6;t.mass=.22;t.air_damping=2.;t.tension_stiffness=t.compression_stiffness=rig[0];t.shear_stiffness=rig[1];t.bending_stiffness=rig[2];t.tension_damping=t.compression_damping=8;t.shrink_min=-allarga;t.vertex_group_mass='pin';k.collision_settings.distance_min=.003;k.collision_settings.collision_quality=3;k.point_cache.frame_start=1;k.point_cache.frame_end=fot;sc.frame_start=1;sc.frame_end=fot
    for i in range(1,fot+1):sc.frame_set(i)
    e=b.evaluated_get(bpy.context.evaluated_depsgraph_get());em=e.to_mesh();N_=len(em.vertices);Q=np.empty(N_*3);em.vertices.foreach_get('co',Q);Q=Q.reshape(-1,3);L=np.empty(len(em.loops),int);em.loops.foreach_get('vertex_index',L);L=L.reshape(-1,4);u=np.empty(len(L)*8,np.float32);em.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,4,2);e.to_mesh_clear();sp=np.linalg.norm(Q[:n]-P[:n],axis=1);print('stoffa',nome,N_,'spostamento mm medio e massimo',(sp.mean()*1000).round(1),(sp.max()*1000).round(1),flush=True)
    for c in [b]+co:bpy.data.objects.remove(c)
    # forma larga: la stoffa appena lisciata sulla rete originale; il resto e' piega
    A=adiac([tuple(f) for f in L],N_);B_=liscia(Q,A,3,.6);Pn=P.copy();Pn[:n]=B_[:n];rim={int(a):i for i,a in enumerate(use[:n])}
    for j in range(n,len(P)):i=rim[int(use[j])];Pn[j]=P[j]+Pn[i]-P[i]
    np.savez(f'{NPZ}/veste_{nome}.npz',Q=Q,B=B_,L=L,U=u);return Pn,[np.array([a]) if 0 else a for a in uu]
def fai(V,J,donna,ferma=False):
    """compone il personaggio: elenco di pezzi (V,F,W,colore,materiale)"""
    PZ=[];N=normali(V,F0);A=A0;x,y,z=V.T;ax=abs(x);sg=np.sign(x)+(x==0)
    q=lambda k:J[k+'S'];Vs=V*np.c_[sg,np.ones(n0),np.ones(n0)]
    tb=np.where(seg(Vs,q('bra'),q('ava'))<1,seg(Vs,q('bra'),q('ava')),1+np.maximum(seg(Vs,q('ava'),q('man')),0));tg=np.where(seg(Vs,q('cos'),q('gam'))<1,seg(Vs,q('cos'),q('gam')),1+np.maximum(seg(Vs,q('gam'),q('pie')),0))
    B=lambda *k:W[:,[BI[a+b] if a+b in BI else BI[a] for a in k for b in(('S','D') if a not in BI else('',))]].sum(1)
    br=B('bra','ava');ma=B('man','dit','fal','pol')+W[:,[BI[d] for d in DITA]].sum(1);gb=B('cos','gam');pi=B('pie');te=B('testa');co=B('collo');tr=np.clip(1-br-ma-gb-pi-te-co,0,1)
    def pezzo(k,off,mat,colf=None,lisc=0,bordo=.006,pieghe=0,fp=9.,post=None,orlo=0,piano=None):
        """veste ricavata dalle facce con maschera k: scostata, lisciata, con pieghe e orlo rivoltato"""
        if orlo>9:k=liscia(k.astype(float),A0,4,.6)>.5
        fk=[f for f in F0 if all(k[i] for i in f)]
        for _ in range(8 if orlo else 0): # niente punte: via le facce attaccate per un solo vertice
            cc={}
            for f in fk:
                for i in range(len(f)):e=tuple(sorted((f[i],f[(i+1)%len(f)])));cc[e]=cc.get(e,0)+1
            g={}
            for e,c in cc.items():
                if c==1:
                    for i in e:g[i]=g.get(i,0)+1
            ma_={i for i,c in g.items() if c!=2}|{i for f in fk for i in f if sum(1 for j in range(len(f)) if cc[tuple(sorted((f[j],f[(j+1)%len(f)])))]==1)>=3}
            if not ma_:break
            fk=[f for f in fk if not any(i in ma_ for i in f)]
        use=np.unique([i for f in fk for i in f]);inv=np.full(n0,-1);inv[use]=np.arange(len(use));ff=[tuple(int(inv[i]) for i in f) for f in fk];P=V[use]+N[use]*(off[use] if hasattr(off,'__len__') else off)[...,None] if hasattr(off,'__len__') else V[use]+N[use]*off
        ad=adiac(ff,len(use));cnt={}
        for f in ff:
            for i in range(len(f)):e=tuple(sorted((f[i],f[(i+1)%len(f)])));cnt[e]=cnt.get(e,0)+1
        be=[e for e,c in cnt.items() if c==1];bv=np.zeros(len(use),bool);bv[[i for e in be for i in e]]=True
        if orlo:P=orli(P,ff,orlo)
        if lisc:P=liscia(P,ad,lisc,.5,np.where(bv,.0 if orlo else .25,1.))
        if post is not None:P=post(P,use)
        if piano is not None:  # orlo in piano: niente denti
            t=piano(P);m_=bv&(abs(P[:,2]-t)<(.085 if donna else .105));P=P.copy();dz=np.where(m_,t-P[:,2],0.);P[:,2]+=dz;h_=np.zeros(len(P));h_[m_]=1
            for i in np.flatnonzero(m_):
                for j in ad[i]:
                    if not bv[j]:h_[j]+=1;dz[j]+=dz[i]
            q_=(~bv)&(h_>0);P[q_,2]+=dz[q_]/h_[q_]*.5
        if pieghe:
            nn=normali(P,ff);r=rumore(P*[1,1,2.2],fp,3)+.5*rumore(P*[1,1,1.6],fp*2.3,9);P=P+nn*(pieghe*(r-.1))[:,None]
        nn=normali(P,ff);C=np.ones((len(use),3)) if colf is None else colf(P,use)
        if bordo: # orlo: i bordi rientrano verso il corpo
            ob={i:len(use)+j for j,i in enumerate(np.flatnonzero(bv))};bi=np.array(sorted(ob,key=ob.get),int);P2=P[bi]-(N[use][bi]*.8+nn[bi]*.2)*bordo;P=np.r_[P,P2];C=np.r_[C,C[bi]*.55];use=np.r_[use,use[bi]];dire={}
            for f in ff:
                for i in range(len(f)):dire[(f[i],f[(i+1)%len(f)])]=1
            ff=ff+[(b,a,ob[a],ob[b]) if (a,b) in dire else (a,b,ob[b],ob[a]) for a,b in be]
        PZ.append([P,ff,W[use],C,np.full(len(P),MAT[mat])]);return P,ff,use
    def veste(P,ff,use,nome,coll,pin,*a):
        n=len(np.unique(use));Pn,uu=stoffa(P,ff,use,coll,pin(use[:n]),nome+('_d' if donna else ''),*a);z=PZ[-1];z[0]=Pn;it=iter(uu);z.append(dict(uv=[atv(next(it)) if max(f)<n else np.full((len(f),2),NEU) for f in ff],n=None,vis=None));return Pn
    zc,zt=J['collo'][2],J['testa'][2];top=V[:,2].max();ht=top-zt;fz=(z-zt)/ht;front=-N[:,1]
    # volto: labbra, guance, naso, orecchie, ombra della barba
    yf=y[te>.8].min();nas=np.flatnonzero((te>.8)&(y<yf+.004)).mean() if 0 else np.array([0,yf,z[(te>.8)&(y<yf+.0015)].mean()]);oc=OCCHI['donna' if donna else 'uomo'];eyez=oc[2];zn=nas[2];zb=zn-.040;print('naso',zn.round(4),'occhi',eyez,'punta',yf.round(4))
    def pel(P,use):
        p=V[use];C=np.ones((len(use),3));a=lambda c,r:np.exp(-(((p-np.array(c))/np.array(r))**2).sum(1));m=lambda w,k:C.__imul__(1-w[:,None]*(1-np.array(k)))
        f=te[use]
        m(a((0,yf+.012,zb),(.024,.03,.0085))*f,(.90,.56,.52));m((a((.05,yf+.045,zn-.006),(.024,.05,.022))+a((-.05,yf+.045,zn-.006),(.024,.05,.022)))*f*.8,(1.02,.74,.68));m(a((0,yf+.006,zn),(.016,.02,.014))*f*.8,(1.0,.74,.68));m(ss(.062,.072,abs(p[:,0]))*ss(.05,.0,abs(p[:,2]-eyez+.02))*f*.55,(1.0,.72,.66))
        for s in(-1,1):b=np.exp(-((p[:,0]*s-.030)/.0155)**2)*np.exp(-((p[:,2]-eyez-.0135+abs(p[:,0]*s-.026)*.18)/.0042)**2)*ss(yf+.06,yf+.03,p[:,1])*f;m(np.clip(b*1.5,0,1)*(.7 if donna else .95),(.20,.14,.10));m(a((s*.031,yf+.035,eyez-.002),(.017,.02,.008))*f*.45,(.70,.55,.52))
        if not donna:m(ss(zn-.012,zn-.03,p[:,2])*ss(zt-.03,zt+.0,p[:,2])*ss(yf+.10,yf+.06,p[:,1])*f*.45,(.66,.62,.60))
        return C
    PZ.clear();S=SC['donna' if donna else 'uomo'];U0=S['U0'];ce=np.array([u.mean(0) for u in U0]);tl,rg_=np.floor(ce[:,0]).astype(int),np.floor(ce[:,1]).astype(int);loc=ce-np.c_[tl,rg_]
    borsa=np.isin(rg_,(0,2))&(((tl==0)&(loc[:,0]>.755)&(loc[:,1]<.42)))  # tasche dell'occhio e della bocca: chiuse, non servono
    BO_=np.zeros(n0,bool);BO_[[j for i in np.flatnonzero(np.isin(rg_,(0,2))&(tl==1)) for j in F0[i]]]=True;BO_[[j for i in np.flatnonzero(np.isin(rg_,(0,2))&(tl==0)&~borsa) for j in F0[i]]]=False
    def vero(k,mat,liv):
        fi=np.array([i for i,f in enumerate(F0) if all(k[j] for j in f) and not borsa[i]])
        if liv:q=np.flatnonzero(np.isin(S['pad'],fi));ff=[tuple(f) for f in S['L1'][q]];uu=[atl(u,donna) for u in S['U1'][q]];VV,NN,WW=S['V1'],S['N1'],S['W1']
        else:ff=[F0[i] for i in fi];uu=[atl(U0[i],donna) for i in fi];VV,NN,WW=V,S['N1'][:n0],W
        use=np.unique(np.concatenate([np.array(f) for f in ff]));inv=np.full(len(VV),-1);inv[use]=np.arange(len(use));P=VV[use];vis=np.zeros((len(use),4))
        if mat=='pelle':
            e=np.array(oc);X=abs(P[:,0])-e[0];Yl=-(P[:,1]-e[1]);Zl=P[:,2]-e[2];cnt={}
            for f in ff:
                for i in range(len(f)):a,b=int(inv[f[i]]),int(inv[f[(i+1)%len(f)]]);c=(min(a,b),max(a,b));cnt[c]=cnt.get(c,0)+1
            bv=np.unique([i for c,n in cnt.items() if n==1 for i in c]);bv=bv[(np.hypot(X[bv],Zl[bv])<.022)&(Yl[bv]>0)];th=np.arctan2(Zl,Yl);up=bv[Zl[bv]>-.0005];gi=bv[Zl[bv]<=-.0005];xs=np.linspace(-.017,.017,35)
            def cur(i,fn):o=np.argsort(X[i]);return np.interp(xs,X[i][o],liscia_(fn[i][o]))
            liscia_=lambda a:np.convolve(np.r_[a[0],a,a[-1]],[.25,.5,.25],'valid');tu,tg_=cur(up,th),cur(gi,th);zu=cur(up,Zl);need=np.clip(np.interp(X,xs,tu-tg_),0,1.2);can=ss(.0175,.0135,abs(X));zU=np.interp(X,xs,zu)-.0025
            vic_=(Yl>-.002)&(abs(X)<.019)&(abs(Zl)<.022);su=(1-ss(0,.0125,Zl-zU))*(Zl>zU-.0022);lo=np.interp(X,xs,cur(gi,Zl));giu_=(Zl<=zU-.0022)*ss(lo-.009,lo+.001,Zl);w=np.where(su>0,su*np.minimum(need*1.02,1.047)/1.047,-giu_*.07)*can*vic_;vis[:,0]=np.clip(w,-1,1);print('palpebre',len(bv),'apertura gradi',np.degrees(need[vic_].max()).round(1),'vertici',int((abs(w)>.02).sum()))
        PZ.append([P,[tuple(int(inv[i]) for i in f) for f in ff],WW[use],np.where(BO_[use][:,None],[.16,.05,.045],1.) if not liv else np.ones((len(use),3)),np.full(len(use),MAT[mat]),dict(uv=uu,n=NN[use],vis=vis)])
    vero((te+co>.25)&(z>zc-.045),'pelle',0);k=((ma>.35)&(tb>1.55))|((tb>1.80)&(br+ma>.8));vero(k,'mano',0);vero(k,'manoh',1)
    # occhi
    for s in(-1,1):
        cx,cy,cz=s*oc[0],oc[1],oc[2];P=[];FF=[];nu,nv,r=14,9,.0119
        for i in range(nv+1):
            t=math.pi*i/nv*.62
            for j in range(nu):a=2*math.pi*j/nu;P.append([cx+math.sin(t)*math.cos(a)*r,cy-math.cos(t)*r*1.03,cz+math.sin(t)*math.sin(a)*r])
        for i in range(nv):
            for j in range(nu):FF.append((i*nu+j,(i+1)*nu+j,(i+1)*nu+(j+1)%nu,i*nu+(j+1)%nu))
        P=np.array(P);rr=np.hypot(P[:,0]-cx,P[:,2]-cz);C=np.ones((len(P),3));w=np.zeros((len(P),len(BONES)));w[:,BI['testa']]=1;PZ.append([P,FF,w,C,np.full(len(P),MAT['occhio'])])
    # capelli e berretto
    pia=eyez+.034+np.clip((y-yf)*-.32,-.055,0);sopra=(te>.6)&(z>pia)
    oe=(te>.7)&(ax>.076);print('orecchie x',ax[oe].max().round(3),'y',y[oe].min().round(3),y[oe].max().round(3),'z',z[oe].min().round(3),z[oe].max().round(3))
    U0_=SC['donna' if donna else 'uomo']['U0'];ORE=np.unique([j for i,u in enumerate(U0_) for c in [u.mean(0)] if int(c[0])==0 and int(c[1]) in(0,2) and c[0]%1>.74 and c[1]%1>.68 for j in F0[i]]);print('orecchie vertici',len(ORE))
    yd=y-yf;hl=eyez+np.interp(yd,[0,.045,.062,.074,.086,.094,.2],[.066,.062,.057,.046,.020,-.014,-.022])-(.004 if donna else 0)+.006*ss(.016,.034,ax)*ss(.060,.044,ax)*(0 if donna else 1)
    dc=np.minimum(np.maximum(z-hl,np.minimum(y-(yf+.118),z-(zt-.006-(.05 if donna else 0)))),geod(V,A0,ORE)-.0095);kc=(te+co>.6)&(dc>-.012)
    def cap(P,u):r=.75+.5*(.5+.5*np.sin(np.arctan2(P[:,0],P[:,1]-yf-.1)*46+rumore(P,30)*5));return np.repeat(r[:,None],3,1)
    def coda(P,u):
        if not donna:return P
        d=ss(zt+.05,zt-.05,P[:,2])*ss(yf+.08,yf+.13,P[:,1]);P=P.copy();P[:,1]+=d*.020;P[:,0]*=1-.12*d;return P
    pezzo(kc,lerp(-.004,.0045+.0085*ss(eyez+.02,eyez+.085,z)*ss(.002,.034,dc)+.003*rumore(V,26),ss(-.003,.014,dc)),'capelli',cap,lisc=1,bordo=.004,post=coda,orlo=4)
    kb=(te>.6)&(z>pia-.006)
    def ber(P,u):
        h=(P[:,2]-pia[u]);P=P.copy();c=P-[0,yf+.095,0];c[:,2]=0;P+=c/np.maximum(np.linalg.norm(c,axis=1,keepdims=True),1e-6)*(ss(.045,.030,h)*.0055)[:,None];P[:,2]+=ss(.06,.13,h)*.012;return P
    pezzo(kb,.0135,'berretto',lambda P,u:np.repeat((.72+.42*(.5+.5*np.sin(np.arctan2(P[:,0],P[:,1]-yf-.095)*64)))[:,None]*np.where(ss(.034,.030,P[:,2]-pia[u])>.5,.88,1.)[:,None],3,1),lisc=5,bordo=.010,post=ber,orlo=10)
    if not donna:
        db=np.minimum.reduce([zn-.014+ss(.036,.074,ax)*.034-z,z-(zt-.040),yf+.100-y,np.where(y<yf+.035,np.hypot(x/1.7,(z-zb)*1.15)-.0125,1)]);kb=(te+co>.6)&(db>-.010);b0=.0080*ss(zn+.03,zn-.03,z)*(1+.9*ss(zb,zb-.03,z))
        pezzo(kb,lerp(-.0035,.0015+b0*(1+.5*rumore(V,60)),ss(-.001,.011,db)),'barba',lambda P,u:np.repeat((.75+.5*(.5+.5*rumore(P*[1,1,.35],210)))[:,None],3,1),lisc=1,bordo=.003,orlo=3)
    # maglia o cerata: busto e maniche
    k=((tr+br+ma+co)>.55)&((z>J['vita'][2]-.012)|(br+ma>.6))&(z<zc+.028-(y-J['collo'][1])*-.10)&(tb<1.93)&(te<.3)
    sci=.014+.010*tr*ss(J['vita'][2]+.05,J['vita'][2]+.12,z)+.008*ss(1.75,1.9,tb)+.006*ss(.8,1.0,tb)*ss(1.25,1.05,tb)+.004*ss(zc-.02,zc+.012,z)*(br<.2)
    PM,FM,UM=pezzo(k,sci,'maglia',lambda P,u:np.ones((len(u),3)),lisc=7 if donna else 5,bordo=.012,pieghe=.0065 if ferma else .001,fp=13,orlo=8,piano=lambda P:np.where(P[:,2]>zc-.03,zc+.022+(P[:,1]-J['collo'][1])*.12,-9))
    if not ferma:PM=veste(PM,FM,UM,'maglia',[(V,F0)],lambda u:np.clip(ss(1.80,1.90,tb[u])*(br[u]+ma[u]>.5)+ss(zc-.030,zc-.008,z[u])*(br[u]<.2)+.35*ss(J['vita'][2]+.02,J['vita'][2]-.005,z[u])*(br[u]+ma[u]<.3),0,1))
    # calzoni
    vz=J['vita'][2]+.055;k=((gb+tr+pi)>.6)&(z<vz)&(tg<1.86)&(br<.2)
    def gamba(P,u): # in fondo il calzone e' un tubo largo che copre il gambale dello stivale
        P=P.copy()
        for s in'SD':
            g,a=J['gam'+s],J['pie'+s];t=np.clip((P[:,2]-g[2])/(a[2]-g[2]),0,1.2);c=g+(a-g)*t[:,None]+[0,.007,0];m=(P[:,0]*(1 if g[0]>0 else -1)>0)&(tg[u]>1.2);d=P[:,:2]-c[:,:2];r=np.hypot(d[:,0]/.070,d[:,1]/.075);k=ss(1.30,1.62,tg[u])*m;w=np.maximum(r,1.)*.45+.55*(1.+.05*np.sin(np.arctan2(d[:,1],d[:,0])*5+3*s.__eq__('S')));r2=r+(w-r)*k;P[:,:2]=c[:,:2]*(m[:,None])+P[:,:2]*(~m[:,None])+d*(r2/np.maximum(r,1e-6))[:,None]*m[:,None]
        return P
    PC,FC,UC=pezzo(k,(.021+.010*ss(.6,1.1,tg)+.024*ss(1.12,1.75,tg))+.003*ss(J['bacino'][2]-.04,J['vita'][2],z),'calzoni',lambda P,u:np.ones((len(u),3)),lisc=6,bordo=.012,pieghe=.0065 if ferma else .001,fp=10,orlo=10,post=gamba,piano=lambda P:np.where(P[:,2]>(J['vita'][2] if donna else vz-.10),vz+.006,-9))
    if not ferma:PC=veste(PC,FC,UC,'calzoni',[(V,F0)],lambda u:np.clip(ss(vz-.03,vz-.008,z[u])+ss(1.70,1.80,tg[u]),0,1),.05,(16,7,1.1))
    # pettorina e bretelle: strisce appoggiate sul busto vestito
    tri=[(f[0],f[i],f[i+1]) for f in FM for i in range(1,len(f)-1)];bv=BVHTree.FromPolygons([tuple(p) for p in PM],tri);wm=W[UM]
    def appoggia(p,d,off):
        h=bv.ray_cast(Vector(p),Vector(d));r=(h[0],h[1],h[2]) if h[0] else None
        if r is None:h=bv.find_nearest(Vector(p));r=(h[0],h[1],h[2])
        w=wm[list(tri[r[2]])].mean(0);return np.array(r[0])+np.array(r[1])*off,np.array(r[1]),w
    def foglio(f,nu,nv,off,mat,c=1.,sp=.004,tesa=0):
        P,Q,Wg=[],[],[]
        for i in range(nu+1):
            for j in range(nv+1):p,d=f(i/nu,j/nv);dz=max(0.,vz-.030-p[2]) if tesa else 0.;a,b,w=appoggia((p[0],p[1],p[2]+dz),d,off);a=a-[0,0,dz];P.append(a);Q.append(b);Wg.append(w)
        P=np.array(P);Q=np.array(Q);k=nv+1
        if tesa: # stoffa tesa: scavalca le conche invece di seguirle
            Y=P.reshape(nu+1,k,3)[:,:,1].copy();s=np.sign(-Q[:,1].mean())
            for _ in range(60):
                M=Y.copy();M[1:-1]=(Y[:-2]+Y[2:])/2;L=Y.copy();L[:,1:-1]=(Y[:,:-2]+Y[:,2:])/2;Z=(M+L)/2;Y=np.where(s>0,np.minimum(Y,Z),np.maximum(Y,Z))
            P[:,1]=Y.ravel()
        P=np.r_[P,P-Q*(off+sp)];n=len(Q);ff=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(nu) for j in range(nv)]
        if (normali(P[:n],ff)*Q).sum()<0:ff=[f[::-1] for f in ff];ori=-1
        else:ori=1
        bd=[(j,j+1) for j in range(nv)]+[(i*k+nv,(i+1)*k+nv) for i in range(nu)]+[(nu*k+j+1,nu*k+j) for j in range(nv)]+[((i+1)*k,i*k) for i in range(nu)];ff+=[(b,a,a+n,b+n) if ori>0 else (a,b,b+n,a+n) for a,b in bd];PZ.append([P,ff,np.r_[Wg,Wg],np.full((len(P),3),c),np.full(len(P),MAT[mat])])
    tors=wm[:,[BI[a+s] for a in('bra','ava','man','dit','fal','pol') for s in'SD']].sum(1)<.3
    def larg(q):q=max(q,vz-.030);k=tors&(abs(PM[:,2]-q)<.025);return abs(PM[k,0]).max() if k.any() else .15
    zb0,zb1=vz-.062,J['torace'][2]+.105;foglio(lambda u,v:((lerp(-1,1,v)*min(lerp(.150,.098,u),.80*larg(lerp(zb0,zb1,u))),-.6,lerp(zb0,zb1,u)),(0,1,0)),12,12,.013,'calzoni',1.,.004,1)
    foglio(lambda u,v:((lerp(-1,1,v)*min(lerp(.150,.050,u),.80*larg(lerp(zb0,zb1-.03,u))),.6,lerp(zb0,zb1-.03,u)),(0,-1,0)),10,10,.013,'calzoni',1.,.004,1)
    for s in(-1,1):
        def bret(u,v,s=s):
            a=u*math.pi;xx=s*(.082+.028*math.sin(a)+(-.045*u))+(v-.5)*.036;c=np.array([xx,J['collo'][1],zb1-.03]);r=np.array([0,-math.cos(a),math.sin(a)*1.25]);r/=np.linalg.norm(r);return c+r*.6,-r
        foglio(bret,18,2,.011,'calzoni',.8,.003)
        foglio(lambda u,v,s=s:((s*.082+(v-.5)*.034,-.6,zb1-.026+u*.020),(0,1,0)),2,2,.0165,'strisce',.45,.003)
    # giubbotto di salvataggio: gonfio, a settori, con strisce e cinghie
    k=((tr+br+co)>.5)&(z>J['vita'][2]+.035)&(z<zc-.012)&(ax<.158)&(br<.5)&~((y<J['collo'][1])&(z>zc-.115+ax*.9)&(ax<.075))
    def gon(P,u):
        h=(P[:,2]-(J['vita'][2]+.035))/.40;g=abs(np.sin(h*math.pi*2.5));nn=np.c_[P[:,0]*.35,P[:,1]-J['torace'][1],0*h];nn/=np.linalg.norm(nn,axis=1,keepdims=True);s=np.where((P[:,1]<J['torace'][1])&(abs(P[:,0])<.009),-.022,0);return P+nn*(.030+.018*g**.4+s)[:,None]
    pezzo(k,.030,'giubbotto',lambda P,u:np.ones((len(u),3))*(.70+.30*np.abs(np.sin((P[:,2]-(J['vita'][2]+.035))/.40*math.pi*2.5))**.35)[:,None],lisc=8,bordo=.035,post=gon,pieghe=.003,fp=20,orlo=26)
    PG,FG=PZ[-1][0],PZ[-1][1];tri=[(f[0],f[i],f[i+1]) for f in FG for i in range(1,len(f)-1)];bv=BVHTree.FromPolygons([tuple(p) for p in PG],tri);wm=PZ[-1][2]
    for s in(-1,1):foglio(lambda u,v,s=s:((s*.092+(v-.5)*.06,-.6,J['torace'][2]+.105+u*.035),(0,1,0)),2,3,.004,'strisce',1.6,.003)
    foglio(lambda u,v:((lerp(-.10,.10,v),.6,J['torace'][2]+.12+u*.04),(0,-1,0)),2,5,.004,'strisce',1.6,.003)
    for zz in(J['torace'][2]-.015,J['torace'][2]+.075):
        def cin(u,v,zz=zz):a=u*2*math.pi;return ((math.sin(a)*.6,J['torace'][1]-math.cos(a)*.6,zz+(v-.5)*.026),(-math.sin(a),math.cos(a),0))
        foglio(cin,30,1,.005,'cinghie',1.,.003)
    # stivali: gambale e piede a sezioni ovali
    for s in(-1,1):
        P,FF,Wg,C=[],[],[],[];S=np.array([s,1,1]);a,g,t=J['pieS']*S,J['gamS']*S,np.array([J['pieS'][0]*s+s*.020,J['pieS'][1]-.150,.030]);al=J['pieS'][1]+.062;D=(t-a)*[1,1,0];D/=np.linalg.norm(D);R=np.cross(D,[0,0,1]);nu=16
        tal=np.array([a[0],0,0])+[0,al,0];tal[2]=0;Lp=.262 if not donna else .245
        sez=[(g*.40+a*.60+[0,.006,0],.060,.064,0),(g*.30+a*.70+[0,.008,0],.057,.061,0),(g*.20+a*.80+[0,.008,0],.054,.059,0),(g*.08+a*.92+[0,.006,0],.050,.057,0),(a+[0,.004,-.035],.046,.058,0)]
        for c,r0,r1,_ in sez:
            for j in range(nu):q=2*math.pi*j/nu;P.append(c+R*math.cos(q)*r0+D*math.sin(q)*r1);Wg.append((a[2]+.10,c[2]));C.append(1.)
        prof=[(.02,.118,.036),(.10,.118,.043),(.22,.104,.045),(.36,.100,.044),(.50,.086,.046),(.64,.070,.050),(.78,.060,.051),(.90,.050,.045),(.975,.036,.030)] # lungo il piede: quota del dorso, mezza larghezza
        n1=len(P)
        for f,h,wd in prof:
            c=tal+D*(-.012+f*Lp)
            for j in range(nu):q=2*math.pi*j/nu;cx_,sy=math.cos(q),math.sin(q);P.append(c+R*(np.sign(cx_)*abs(cx_)**.75*wd)+np.array([0,0,1.])*(h*.5+(np.sign(sy)*abs(sy)**(.8 if sy>0 else .45))*h*.5));Wg.append((9,0));C.append(.55 if sy<-.75 else 1.)
        nr=5;m=len(prof)
        for i in range(nr-1):
            for j in range(nu):k2=(j+1)%nu;FF.append((i*nu+j,i*nu+k2,(i+1)*nu+k2,(i+1)*nu+j))
        for i in range(m-1):
            for j in range(nu):k2=(j+1)%nu;FF.append((n1+i*nu+j,n1+i*nu+k2,n1+(i+1)*nu+k2,n1+(i+1)*nu+j))
        FF.append(tuple(n1+j for j in range(nu))[::-1]);FF.append(tuple(n1+(m-1)*nu+j for j in range(nu)));P=np.array(P)
        ce=P[n1:].mean(0);
        def orient(fs):
            out=[]
            for f in fs:
                p=P[list(f)];nn=np.cross(p[1]-p[0],p[2]-p[0]);c=p.mean(0);cc=ce if min(f)>=n1 else np.array([(g*.3+a*.7)[0],(g*.3+a*.7)[1],c[2]]);out.append(f if nn@(c-cc)>0 else f[::-1])
            return out
        FF=orient(FF);w=np.zeros((len(P),len(BONES)));sd='S' if s>0 else'D';kk=np.array([ss(a[2]+.02,a[2]+.10,p[2]) if i<n1 else ss(.07,.115,p[2])*ss(-.03,.02,(p-a)@(-D))*.7 for i,p in enumerate(P)]);w[:,BI['gam'+sd]]=kk;w[:,BI['pie'+sd]]=1-kk;PZ.append([P,FF,w,np.repeat(np.array(C)[:,None],3,1),np.full(len(P),MAT['stivali'])])
    return PZ
def lerp(a,b,t):return a+(b-a)*t
LIM=dict(pelle=2600,mano=1500,capelli=900,barba=700,berretto=700,maglia=1900,calzoni=1700,giubbotto=1500,stivali=9e9,occhio=9e9,strisce=9e9,cinghie=9e9,manoh=9e9);NOME={b:a for a,b in MAT.items()}
def semplifica(PZ,kr=1.):  # riduzione dei pezzi densi: pesi, colori e UV seguono i vertici
    out=[]
    for z in PZ:
        P,f,w,c,k=z[:5];X=z[5] if len(z)>5 else None;nome=NOME[k[0]]
        if nome=='manoh' and kr<1:continue
        t=sum(len(q)-2 for q in f);L=LIM[nome]*kr if LIM[nome]<1e9 else (9e9 if kr==1 else t*.4)
        if nome=='occhio' and kr<1:L=60
        if nome in('capelli','barba','berretto') and kr<1:L=LIM[nome]*kr*.6
        if t>L*1.1 and not(X and kr==1):
            m=bpy.data.meshes.new('t');m.from_pydata([tuple(p) for p in P],[],f);b=bpy.data.objects.new('t',m);bpy.context.scene.collection.objects.link(b);at=m.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[c,np.ones(len(c))].ravel().astype(np.float32))
            if X:m.uv_layers.new(name='uv').data.foreach_set('uv',np.concatenate(X['uv']).ravel().astype(np.float32));av=m.color_attributes.new('v','FLOAT_COLOR','POINT');av.data.foreach_set('color',((np.zeros((len(P),4)) if X['vis'] is None else X['vis'])*.5+.5).ravel().astype(np.float32))
            for i in range(w.shape[1]):
                j=np.flatnonzero(w[:,i]>.004)
                if len(j):
                    g=b.vertex_groups.new(name=str(i))
                    for q in j:g.add([int(q)],float(w[q,i]),'REPLACE')
            if nome=='pelle': # il viso resta piu' fitto del cranio e del collo
                g=b.vertex_groups.new(name='den');dens=np.exp(-((P[:,1]-P[:,1].min())/.055)**2);[g.add([i],float(1-.9*dens[i]),'REPLACE') for i in range(len(P))]
            d=b.modifiers.new('d','DECIMATE');d.ratio=L/t
            if nome=='pelle':d.vertex_group='den';d.vertex_group_factor=1.
            bpy.context.view_layer.objects.active=b;bpy.ops.object.select_all(action='DESELECT');b.select_set(True);bpy.ops.object.modifier_apply(modifier='d');m=b.data;n=len(m.vertices);P=np.empty(n*3);m.vertices.foreach_get('co',P);P=P.reshape(-1,3);f=[tuple(q.vertices) for q in m.polygons]
            def pren(a):cc=np.empty(n*4,np.float32);m.color_attributes[a].data.foreach_get('color',cc);return cc.reshape(-1,4)
            c=pren('c')[:,:3];w2=np.zeros((n,w.shape[1]));gg={g.index:g.name for g in b.vertex_groups}
            if X:uu=np.empty(len(m.loops)*2,np.float32);m.uv_layers['uv'].data.foreach_get('uv',uu);uu=uu.reshape(-1,2);X=dict(uv=[uu[list(q.loop_indices)] for q in m.polygons],n=None,vis=np.where(abs(pren('v')*2-1)<.01,0,pren('v')*2-1))
            for v in m.vertices:
                for q in v.groups:
                    if gg[q.group]!='den':w2[v.index,int(gg[q.group])]=q.weight
            w2/=np.maximum(w2.sum(1,keepdims=True),1e-9);w=w2;k=np.full(n,k[0]);bpy.data.objects.remove(b)
        out.append([P,f,w,c,k,X])
    return out
def pelo(PZ,donna):  # capelli e barba: sopra il guscio pieno altri gusci sempre piu' radi, il disegno dei peli lo fa lo shader
    out=[]
    for z in PZ:
        out.append(z);P,f,w,c,k,X=z;nome=NOME[k[0]]
        if nome not in('capelli','barba'):continue
        N=normali(P,f);A=adiac(f,len(P));cnt={}
        for q in f:
            for i in range(len(q)):e=tuple(sorted((q[i],q[(i+1)%len(q)])));cnt[e]=cnt.get(e,0)+1
        bv=np.unique([i for e,n in cnt.items() if n==1 for i in e]);D=geod(P,A,bv);bo=np.zeros(len(P),bool);bo[bv]=True;f0=f;f=[q for q in f if not any(bo[i] for i in q)];z[3]=c=np.ones_like(c);den=np.clip((D-.004)/.013,0,1);vis=np.zeros((len(P),4));vis[:,3]=den;z[5]=dict(uv=None,n=None,vis=vis)
        L=.0075 if nome=='capelli' else .0058;ns=4;giu=np.array([0,-.12,-1.]) if nome=='barba' else np.array([0,.95,-.30])
        for i in range(1,ns+1):
            h=i/ns;Q=P+N*(L*h*(.35+.65*den))[:,None]+giu*(L*.55*h*h*(.3+.7*den))[:,None];v2=vis.copy();v2[:,2]=h;out.append([Q,f,w,c*(.80+.35*h),k,dict(uv=None,n=N,vis=v2)])
    return out
def unisci(PZ):
    """un solo elenco; i vertici si sdoppiano dove le UV hanno una cucitura"""
    V,F,w,C,K,N,U,Q=[],[],[],[],[],[],[],[];n=0
    for P,f,ww,c,k,X in PZ:
        X=X or {};nn=X.get('n');nn=normali(P,f) if nn is None else nn;vis=X.get('vis');vis=np.zeros((len(P),4)) if vis is None else vis
        if X.get('uv') is not None:
            fl=np.array([i for q in f for i in q]);uu=np.round(np.concatenate(X['uv'])*65535).astype(int);ch=np.c_[fl,uu];un,inv=np.unique(ch,axis=0,return_inverse=True);inv=inv.ravel();o=0;f2=[]
            for q in f:f2.append(tuple(int(a) for a in inv[o:o+len(q)]));o+=len(q)
            i=un[:,0];P,ww,c,k,nn,vis=P[i],ww[i],c[i],k[i],nn[i],vis[i];f=f2;u=un[:,1:]
        else:u=np.tile(np.round(np.array(NEU)*65535).astype(int),(len(P),1))
        V.append(P);F+=[tuple(i+n for i in q) for q in f];w.append(ww);C.append(c);K.append(k);N.append(nn);U.append(u);Q.append(vis);n+=len(P)
    return np.concatenate(V),F,np.concatenate(w),np.concatenate(C),np.concatenate(K),np.concatenate(N),np.concatenate(U),np.concatenate(Q)
def ombra(V,N,F,K,esclusi=()):  # occlusione: raggi corti, i pezzi facoltativi (giubbotto, berretto, barba) non oscurano gli altri
    T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);opt=np.isin(K,[MAT[a] for a in('giubbotto','berretto','barba','cinghie','strisce','capelli','manoh')]);ko=opt[T[:,0]];b1=BVHTree.FromPolygons([tuple(p) for p in V],[tuple(int(i) for i in t) for t in T[~ko]]);rg=np.random.default_rng(3);D=rg.normal(size=(40,3));D/=np.linalg.norm(D,axis=1,keepdims=True);A=np.empty(len(V))
    for i,(p,n) in enumerate(zip(V,N)):
        d=D*np.sign(D@n)[:,None];w=(d@n);o=Vector(p+n*.004);h=0.
        for e,q in zip(d,w):
            r=b1.ray_cast(o,Vector(e),.32)
            if r[0] is not None:h+=q*(1-r[3]/.32*.6)
        A[i]=1-h/max(w.sum(),1e-6)
    return np.nan_to_num(np.clip(A,.12,1),nan=1.)
def pacco(a):  # come per barca e porto: differenze, zigzag, piani di byte, deflate
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d=np.diff(a,axis=0,prepend=0);z=np.where(d>=0,d*2,-d*2-1);b=1
    while z.max()>=256**b:b+=1
    s=b''.join(((z[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
R={'ossa':[b for b,_ in BONES],'padri':[-1 if p is None else BI[p] for _,p in BONES],'mat':MAT};TT=lambda P:np.stack([P[...,0],P[...,2],-P[...,1]],-1)
FATTI={}
for nome,V0,J,kr in(('uomo',VM,JM,1.),('donna',VF,JF,1.),('uomo_l',VM,JM,.26),('donna_l',VF,JF,.26)):
    PZ=semplifica(FATTI.setdefault(nome[:4],fai(V0,J,nome[:5]=='donna') if nome[:4] not in FATTI else None),kr);PZ=pelo(PZ,nome[:5]=='donna') if kr==1 else PZ;V,F,w,C,K,N,U,Q=unisci(PZ);V,N=np.nan_to_num(V),np.nan_to_num(N);AO=ombra(V,N,F,K);AO=np.where(np.isin(K,(MAT['capelli'],MAT['barba'])),.62+.38*AO,AO);C=np.clip(C*np.where(K[:,None]==MAT['occhio'],1,(.30+.70*AO[:,None])),0,1.6);SH=K*(K!=MAT['manoh'])+MAT['mano']*(K==MAT['manoh'])
    ord_=np.lexsort((np.round(V[:,2],2),K));inv_=np.empty(len(V),int);inv_[ord_]=np.arange(len(V));V,N,C,K,w,U,Q,SH=V[ord_],N[ord_],C[ord_],K[ord_],w[ord_],U[ord_],Q[ord_],SH[ord_];F=[tuple(int(inv_[i]) for i in f) for f in F]
    i4=np.argsort(-w,1)[:,:4];w4=np.take_along_axis(w,i4,1);w4/=w4.sum(1,keepdims=True);q4=np.round(w4*255).astype(int);q4[:,0]+=255-q4.sum(1);T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);T=T[np.argsort(K[T[:,0]],kind='stable')];kt=K[T[:,0]];gruppi={a:[int((kt<b).sum()*3),int((kt==b).sum()*3)] for a,b in MAT.items()}
    P3,N3=TT(V),TT(N);lo,hi=P3.min(0),P3.max(0);js={b:[round(float(c),4) for c in TT(J[b])] for b,_ in BONES};js['asse']=[round(float(c),4) for c in TT(J['asse']/np.linalg.norm(J['asse']))];js['punta']=[round(float(c),4) for c in TT(J['punta'])];js['occhio']=[round(float(c),4) for c in TT(np.array(OCCHI[nome[:5] if nome[0]=='d' else 'uomo']))];js.update({d+'pu':[round(float(c),4) for c in TT(J[d+'3'])] for d in LEN})
    R[nome]=dict(n=len(V),lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((P3-lo)/(hi-lo)*65535)),q=pacco(np.round(N3*127)),c=pacco(np.c_[np.round(np.sqrt(C/1.6)*255),SH]),u=pacco(U),v=pacco(np.round(np.clip(Q,-1,1)*127)),b=pacco(i4),w=pacco(q4),i=pacco(T.reshape(-1,1)),gruppi=gruppi,giunti=js);print(nome,'vertici',len(V),'triangoli',len(T),{a:b[1]//3 for a,b in gruppi.items()})
    if FIG and kr==1: # controllo con Cycles: tre vestiti affiancati
        PAL=dict(pelle=(.52,.30,.21),mano=(.52,.30,.21),occhio=(1,1,1),capelli=(.07,.05,.035),barba=(.35,.33,.31),berretto=(.05,.08,.16),maglia=(.06,.09,.16),calzoni=(.75,.30,.03),stivali=(.03,.05,.035),giubbotto=(.85,.20,.02),strisce=(.6,.62,.6),cinghie=(.02,.02,.02))
        for q,(tog,ov) in enumerate(((('giubbotto','cinghie','barba0'),{}),(('berretto','barba','calzoni_no'),dict(maglia=(.25,.27,.30),calzoni=(.06,.08,.14),stivali=(.05,.04,.03))),(('giubbotto','cinghie','barba','capelli'),dict(maglia=(.72,.50,.03),calzoni=(.72,.50,.03),mano=(.65,.22,.02),berretto=(.45,.05,.03))))):
            kk=np.isin(kt,[MAT[a] for a in tog if a in MAT],invert=True);m=bpy.data.meshes.new('f');m.from_pydata([tuple(p) for p in V],[],[tuple(int(a) for a in t) for t in T[kk]]);m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool));pal={**PAL,**ov};cc=C*np.array([pal[a] for a in sorted(MAT,key=MAT.get)])[K];at=m.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[cc,np.ones(len(cc))].ravel().astype(np.float32));b=bpy.data.objects.new('f',m);b.location=(q*.98+(3. if nome=='donna' else 0),0,0);bpy.context.scene.collection.objects.link(b)
            mt=bpy.data.materials.new('m');mt.use_nodes=True;nt=mt.node_tree;vc=nt.nodes.new('ShaderNodeVertexColor');vc.layer_name='c';p=nt.nodes['Principled BSDF'];nt.links.new(vc.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.55;m.materials.append(mt)
json.dump(R,open(OUT,'w'),separators=(',',':'));import os;print(OUT,os.path.getsize(OUT)//1024,'KB')
if FIG:
    o.hide_render=True;s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9;l=bpy.data.lights.new('l','SUN');l.energy=3.2;L=bpy.data.objects.new('l',l);L.rotation_euler=(.9,.25,-.5);s.collection.objects.link(L);c=bpy.data.cameras.new('c');CC=bpy.data.objects.new('c',c);s.collection.objects.link(CC);s.camera=CC
    s.view_settings.view_transform='Standard'
    def sc(n,p,a,f,W,H):CC.location=p;CC.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=f;s.render.resolution_x=W;s.render.resolution_y=H;s.render.filepath=n;bpy.ops.render.render(write_still=True)
    sc(FIG,(2.5,-9,1.4),(2.5,0,.84),50,1500,560);sc(FIG[:-4]+'_v.png',(.0,-1.3,1.62),(.0,0,1.53),70,560,560);sc(FIG[:-4]+'_w.png',(.98+.75,-1.35,1.62),(.98,0,1.36),60,560,560)
