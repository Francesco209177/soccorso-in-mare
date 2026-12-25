"""I personaggi realistici del gioco: bpy umani.py USCITA foto|esporta NOME [vista]
Corpo, pelle, vestiti e capelli: MakeHuman (CC0). Barba, grembiule, occhiali e tinte: fatti qui."""
import sys,os,math,json,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from umani_base import *
OUT,FASE,NOME=sys.argv[1:4];VISTE=(sys.argv[4] if len(sys.argv)>4 else 'volto').split(',')
M='macrodetails/';rng=np.random.default_rng(7)
due=lambda k,w:{f'{k.replace("/","/l-",1)}':w,f'{k.replace("/","/r-",1)}':w}
GENTE={'bottegaio':dict(alt=1.72,forme={M+'caucasian-male-old':.70,M+'caucasian-male-young':.30,M+'universal-male-old-averagemuscle-maxweight':.42,M+'universal-male-old-averagemuscle-averageweight':.58,'head/head-fat-incr':.30,'head/head-round':.25,'nose/nose-volume-incr':.45,'nose/nose-hump-incr':.25,'nose/nose-point-width-incr':.30,**due('cheek/cheek-volume-incr',.35),**due('cheek/cheek-bones-incr',.25),**due('ears/ear-scale-incr',.35),'mouth/mouth-angles-up':.35,'forehead/forehead-temple-decr':.2,'eyebrows/eyebrows-trans-down':.15,'neck/neck-double-incr':.3},
  pelle='old_lightskinned_male_diffuse2',vesti=['clothes/male_casualsuit03/male_casualsuit03','clothes/shoes01/shoes01'],capelli='hair/short04/short04',ciglia='eyebrows/eyebrow009/eyebrow009',iride='blue',barba=dict(l=1.0,n=2300),grembiule=1,occhiali=1,tinte={'male_casualsuit03':(.42,1.15,(.86,.93,1.10))},sorriso={'MouthLeftPullUp':.22,'MouthRightPullUp':.24,'LeftCheekUp':.25,'RightCheekUp':.25,'MouthLeftPullSide':.12,'MouthRightPullSide':.12,'LeftUpperLidOpen':.30,'RightUpperLidOpen':.30,'LeftOuterBrowUp':.15,'RightOuterBrowUp':.15})}
GENTE['capitano']=dict(alt=1.77,forme={M+'caucasian-male-young':.55,M+'caucasian-male-old':.45,M+'universal-male-young-maxmuscle-averageweight':.45,M+'universal-male-old-averagemuscle-averageweight':.55,'head/head-square':.35,'nose/nose-volume-incr':.25,'nose/nose-hump-incr':.15,**due('cheek/cheek-bones-incr',.35),'chin/chin-width-incr':.3,'forehead/forehead-temple-decr':.15,'neck/neck-scale-horiz-incr':.25},
  pelle='middleage_lightskinned_male_diffuse2',vesti=['clothes/male_casualsuit02/male_casualsuit02','clothes/male_worksuit01/male_worksuit01','clothes/shoes03/shoes03'],capelli='hair/short04/short04',ciglia='eyebrows/eyebrow009/eyebrow009',iride='grey',barba=dict(l=.62,n=2300),berretto=1,neutri=1,satp=1.0,tpel=(.93,.80,.70),tinte={},tcap=(.9,1.9,(1.0,.82,.66)),tbarba=(.52,.38,.27),csop=(.20,.14,.10),
  # del completo di jeans si tiene il maglione, della tuta la salopette
  isole={'male_casualsuit02':lambda a,b:not(b[1]<.6 and b[0]<.78),'male_worksuit01':lambda a,b:not(a[0]>.3 and b[0]<.7 and a[1]>.6)},
  sorriso={'MouthLeftPullUp':.10,'MouthRightPullUp':.12,'LeftUpperLidOpen':.18,'RightUpperLidOpen':.18,'LeftBrowDown':.12,'RightBrowDown':.12})
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'umani_gente.py')).read(),'umani_gente.py','exec'));exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'umani_folla.py')).read(),'umani_folla.py','exec'))
C=GENTE[NOME];u=Uomo(C['forme'])
def foglio_capelli(h):  # quasi tutti si chiamano come la cartella, l'afro no
    f=DATI+'/'+h+'_diffuse.png';d=os.path.dirname(f);return f if os.path.exists(f) else d+'/'+[x for x in os.listdir(d) if x.endswith('_diffuse.png')][0]
# un'espressione di fondo: il viso neutro sembra di cera
base=u.smorfia(C['sorriso']);u.V0+=base;u.scheletro(C['alt'])
P={}
ves=[u.proxy(f,1.) for f in C['vesti']];via=set().union(*[v.via for v in ves]) if ves else set()
if C.get('corti'):  # calzoncini: la gamba dei calzoni finisce sopra il ginocchio e sotto si rivede la pelle
    yk=u.osso['lowerleg01.L'][0][1]+.45;m=ves[0];y_=m.V[:,1];q=(y_[m.F]>yk).any(1);m.F,m.FU=m.F[q],m.FU[q];g_=np.unique(m.F);b_=y_[g_]<yk;m.V[g_[b_],1]=yk;sc_=set().union(*[v.via for v in ves[1:]]) if len(ves)>1 else set();via={i for i in via if u.V0[i,1]>yk+.05 or i in sc_}
P['pelle']=u.pelle(via);
def isole_(m,ok):  # tiene solo i pezzi di stoffa voluti, riconosciuti dal riquadro nel foglio
    p=list(range(len(m.U)))
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for q in m.FU:
        for b in q[1:]:p[f(b)]=f(q[0])
    L=np.array([f(q[0]) for q in m.FU]);k=np.zeros(len(L),bool)
    for i in np.unique(L):s=L==i;w=m.U[np.unique(m.FU[s])];k|=s&bool(ok(w.min(0),w.max(0)))
    m.F,m.FU=m.F[k],m.FU[k]
for m in ves:
    if m.nome in C.get('isole',{}):isole_(m,C['isole'][m.nome])
for m in ves:P[m.nome]=m
P['occhi']=u.proxy('eyes/high-poly/high-poly')
if not C.get('folla'):P['denti']=u.proxy('teeth/teeth_base/teeth_base');P['ciglia']=u.proxy('eyelashes/eyelashes02/eyelashes02')
P['sopracciglia']=u.proxy(C['ciglia'])
if C['capelli']:P['capelli']=u.proxy(C['capelli'])
if C.get('cappello'):P['fedora']=u.proxy('clothes/fedora01/fedora')
def normali(V,F):
    a,b,c,d=(V[F[:,i]] for i in range(4));n=np.cross(c-a,d-b);N=np.zeros_like(V);[np.add.at(N,F[:,i],n) for i in range(4)];return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
VB=u.V0;NB=normali(VB,u.F)
if 'male_worksuit01' in P:  # la salopette sta sopra il maglione: lei un po' in fuori, lui un po' in dentro dove e' coperto
    a,b=P['male_worksuit01'],P['male_casualsuit02'];nn=normali(a.V,a.F)*.105
    # fibbie e bottoni sono scatolette sottili: si spostano intere, come la stoffa che hanno sotto (spinte per normali si aprirebbero)
    q_=a.U[a.FU];fi_=np.unique(a.F[((q_[...,0]<.29)&(q_[...,1]>.80)).all(1)]);bt_=np.unique(a.F[((q_[...,0]>.40)&(q_[...,0]<.55)&(q_[...,1]<.175)).all(1)]);altri=np.setdiff1d(np.unique(a.F),np.concatenate([fi_,bt_]));gr=[fi_[a.V[fi_][:,0]>0],fi_[a.V[fi_][:,0]<=0]]
    r_=bt_.copy()
    while len(r_):  # un bottone per volta
        n_=np.zeros(len(r_),bool);n_[0]=1
        while 1:
            m_=(((a.V[r_][:,None]-a.V[r_[n_]][None])**2).sum(2).min(1)<.012)
            if (m_&~n_).sum()==0:break
            n_|=m_
        gr.append(r_[n_]);r_=r_[~n_]
    for v in gr:
        if not len(v):continue
        c_=a.V[v].mean(0);j_=np.argsort(((a.V[altri]-c_)**2).sum(1))[:16];k_=nn[altri[j_]].mean(0);nn[v]=k_/max(np.linalg.norm(k_),1e-9)*.118
    print('fibbie e bottoni',[len(v) for v in gr],flush=True)
    a.V=a.V+nn;ub=np.unique(b.F);ua=np.unique(a.F);nb=normali(b.V,b.F)
    for i in range(0,len(ub),400):
        q=ub[i:i+400];d=np.sqrt(((b.V[q][:,None]-a.V[ua][None])**2).sum(2)).min(1);b.V[q]-=nb[q]*(.10*np.clip((.62-d)/.25,0,1))[:,None]
giu=lambda n:u.osso[n][0]
# ── barba: ciocche vere che nascono dalla pelle, piegate dal peso
def barba(n,l,solo=None,largo=1.,seg=5):
    bo=giu('oris01') if 'oris01' in u.osso else None;T=np.concatenate([u.F[:,[0,1,2]],u.F[:,[0,2,3]]]);Q=np.concatenate([u.FU[:,[0,1,2]],u.FU[:,[0,2,3]]]);uv=u.U[Q].mean(1);k=(uv[:,0]>.60)&(uv[:,1]>.12)&(uv[:,1]<.85);T=T[k];c=VB[T].mean(1);N=np.cross(VB[T[:,1]]-VB[T[:,0]],VB[T[:,2]]-VB[T[:,0]]);A=np.linalg.norm(N,axis=1)/2;N/=2*A[:,None]+1e-12
    oc=u.V0[P['occhi'].ref[0].ravel()].mean(0);oy=(u.osso['eye.L'][0]+u.osso['eye.R'][0])/2
    # riferimenti del viso: labbra e naso presi dai vertici della bocca
    lab=np.mean([giu('oris03.L'),giu('oris03.R'),giu('oris07.L') if 'oris07.L' in u.osso else giu('oris03.L'),giu('oris07.R') if 'oris07.R' in u.osso else giu('oris03.R')],0);zf=VB[(np.abs(VB[:,0])<.05)&(np.abs(VB[:,1]-lab[1])<.25)][:,2].max();by=lab[1];h=oy[1]-by  # distanza occhi-bocca: misura di tutto
    x,y,z=c[:,0],c[:,1],c[:,2];ax=np.abs(x);an=np.degrees(np.arctan2(ax,z-oy[2]+1.05*h));yr=(y-by)/h
    sup=np.interp(an,[0,14,22,32,45,60,75,86,100],[.36,.34,.16,.12,.17,.34,.62,.86,.86]);inf=np.interp(an,[0,40,70,95],[-1.30,-1.18,-.80,-.35])
    ok=(yr<sup)&(yr>inf)&(an<92)&~((an<17.5)&(yr<.135)&(yr>-.20))&(N[:,2]+.9*np.abs(N[:,0])-.2*N[:,1]>-.35)&~((an<6)&(yr>.12)&(yr<.0))
    if solo:ok&=(an<19)&(yr>.10)&(yr<.36)
    w=A*ok*np.interp(an,[0,60,80,92],[1,1,.7,.35]);i=rng.choice(len(T),n,p=w/w.sum());r=np.sqrt(rng.random((n,1)));s=rng.random((n,1));b=np.c_[1-r,r*(1-s),r*s];p=(VB[T[i]]*b[...,None]).sum(1);m=(N[i]);an,yr,x=an[i],yr[i],p[:,0]
    baf=(an<19)&(yr>.10);g=np.zeros((n,3));g[:,1]=-1;g[baf,0]=np.sign(x[baf])*(.55+1.1*np.minimum(1,np.abs(x[baf])/.35));g[~baf,0]=-x[~baf]*.10;g[~baf,2]=np.where(an[~baf]>40,.35,.05)
    d=g-m*(g*m).sum(1,keepdims=True);d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
    L=l*np.interp(yr,[-1.3,-.95,-.45,0,.3,.8],[.10,.24,.30,.20,.13,.06])*np.interp(an,[0,30,60,90],[1.1,1,.75,.45])*h/ .62*rng.uniform(.75,1.2,n);L[baf]=(.165 if not solo else .165*l)*h/.62*rng.uniform(.8,1.15,baf.sum())
    V=[];F=[];U=[];FU=[];W=[];c1=Uomo.nW((u.W[T[i]]*b[...,None]).sum(1));REF=[]
    for q in range(n):
        lt=np.cross(m[q],d[q]);lt=lt*math.cos(a:=rng.normal(0,.35))+m[q]*math.sin(a);lt/=np.linalg.norm(lt);t=d[q]*.80+m[q]*(.46 if not baf[q] else .30);t/=np.linalg.norm(t);x0=p[q]-m[q]*.012;la=(.030 if baf[q] else .040)*largo*h/.62*rng.uniform(.8,1.3);o=len(V);k0=rng.integers(4)/4;ri=rng.normal(0,.10,3)
        for j in range(seg+1):
            f=j/seg;wl=la*(1-.55*f**2.2);V+=[x0-lt*wl,x0+lt*wl];U+=[[k0+.005,1-f],[k0+.245,1-f]];W+=[c1[q]]*2;REF+=[(q)]*2
            t=t+np.array([ri[0],-.34-.10*f,ri[2]])*(1/seg)*1.4;t/=np.linalg.norm(t);x0=x0+t*L[q]/seg
            if j<seg:F.append([o+2*j,o+2*j+1,o+2*j+3,o+2*j+2])
    b_=Maglia(np.array(V),np.array(F),np.array(U),np.array(F),np.array(W),'barba');b_.ref=(T[i][REF],b[REF]);b_.h=h;b_.by=by;print('barba',n,'ciocche, h',round(h,3),flush=True);return b_
if C.get('barba'):P['barba']=barba(**C['barba'])
HV=VB[np.unique(u.F)][:,1].max()+.06;y0=min((P[m.nome].V[:,1].min() for m in ves),default=VB[:,1].min());u.fissa(y0,HV-.05)
print('scala',u.k,'suola',y0,{k:len(m.F) for k,m in P.items()},flush=True)
import bpy,bmesh;from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'))
if 'male_worksuit01' in P:  # il maglione coperto dalla salopette si toglie: cosi' non puo' bucarla
    from mathutils.bvhtree import BVHTree
    a,b=P['male_worksuit01'],P['male_casualsuit02'];t_=BVHTree.FromPolygons(a.V.tolist(),a.F.tolist());nb=normali(b.V,b.F);cop=np.zeros(len(b.V),bool)
    for i in np.unique(b.F):v,n=Vector(b.V[i]),Vector(nb[i]);h=t_.ray_cast(v-n*.35,n,1.3);cop[i]=h[0] is not None
    giu_=cop.astype(float)
    for _ in range(2):  # dove e' coperto rientra di un centimetro e mezzo, sfumando verso i bordi: non puo' spuntare dai fianchi
        m_=np.zeros(len(cop));n_=np.zeros(len(cop));q_=giu_[b.F].mean(1);[np.add.at(m_,b.F[:,i],q_) for i in range(4)];[np.add.at(n_,b.F[:,i],1) for i in range(4)];giu_=np.minimum(giu_,m_/np.maximum(n_,1))
    b.V=b.V-nb*(giu_*.155)[:,None]
    for _ in range(3):cop[np.unique(b.F[(~cop)[b.F].any(1)])]=False  # si toglie solo il coperto lontano dai bordi: sotto le bretelle il maglione resta, se no si vede la pelle
    k=~cop[b.F].all(1);print('maglione',len(k),'->',int(k.sum()));b.F,b.FU=b.F[k],b.FU[k]
SU=lambda V:np.c_[V[:,0],-V[:,2],V[:,1]]  # gioco -> Blender
def ogg(nome,V,F,U=None,FU=None,mat=None,liscio=1):
    me=bpy.data.meshes.new(nome);fl=[tuple(dict.fromkeys(f)) for f in F.tolist()];me.from_pydata(SU(V).tolist(),[],fl);o=bpy.data.objects.new(nome,me);sc.collection.objects.link(o)
    if U is not None:
        l=me.uv_layers.new(name='uv');q=[]
        for f,g in zip(F.tolist(),FU.tolist()):
            v=[]
            for a,b in zip(f,g):
                if a not in v:v.append(a);q.append(b)
        l.data.foreach_set('uv',U[q].astype('f4').ravel())
    if liscio:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if mat:me.materials.append(mat)
    me.update();return o
def img(f,srgb=1):i=bpy.data.images.load(f);i.colorspace_settings.name='sRGB' if srgb else 'Non-Color';return i
def mat(nome,f=None,alfa=0,ru=.6,nor=None,tinta=None,sss=0,met=0,col=None,fisso=None):
    m=bpy.data.materials.new(nome);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=met
    if col:b.inputs['Base Color'].default_value=(*col,1)
    if f:
        t=n.nodes.new('ShaderNodeTexImage');t.image=img(f);o=t.outputs[0]
        if tinta:
            h=n.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=tinta[0];h.inputs['Value'].default_value=tinta[1];n.links.new(o,h.inputs['Color']);o=h.outputs[0]
            if len(tinta)>2:x=n.nodes.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[2].default_value=(*tinta[2],1);n.links.new(o,x.inputs[1]);o=x.outputs[0]
        if fisso:b.inputs['Base Color'].default_value=(*fisso,1)
        else:n.links.new(o,b.inputs['Base Color'])
        if alfa:n.links.new(t.outputs[1],b.inputs['Alpha'])
    if nor:
        t=n.nodes.new('ShaderNodeTexImage');t.image=img(nor,0);k=n.nodes.new('ShaderNodeNormalMap');n.links.new(t.outputs[0],k.inputs['Color']);n.links.new(k.outputs[0],b.inputs['Normal'])
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.008
    return m
D=DATI+'/';MT={'pelle':mat('pelle',D+f'skins/textures/{C["pelle"]}.png',ru=.55,sss=.25),'occhi':mat('occhi',D+f'eyes/materials/{C["iride"]}_eye.png',1,ru=.06),'denti':mat('denti',D+'teeth/materials/teeth_diffuse.png' if os.path.exists(D+'teeth/materials/teeth_diffuse.png') else None,ru=.3,col=(.7,.66,.58)),'ciglia':mat('ciglia',D+'eyelashes/eyelashes02/eyelashes02.png',1),'sopracciglia':mat('sop',D+C['ciglia']+'.png',1,fisso=(.16,.145,.125)),**({'capelli':mat('capelli',foglio_capelli(C['capelli']),1,ru=.5,tinta=C.get('tcap',(.06,11.,(.97,.97,.95))))} if C['capelli'] else {})}
MT['fedora']=mat('fedora',D+'clothes/fedora01/materials/fedora_texture.png',ru=.9)
for m in ves:f=D+'clothes/'+m.nome+'/'+m.nome;MT[m.nome]=mat(m.nome,f+'_diffuse.png',alfa=1,ru=.85,nor=f+'_normal.png' if os.path.exists(f+'_normal.png') else None,tinta=C.get('tinte',{}).get(m.nome))
def ciocche(f,W_=1024,H_=512):  # quattro ciocche disegnate pelo per pelo
    im=np.zeros((H_,W_,4),'f4');c=W_//4
    for k in range(4):
        for q in range(58):
            x0=c*(k+.5)+rng.normal(0,c*.17);x1=c*(k+.5)+rng.normal(0,c*.13)+(x0-c*(k+.5))*.6;l=rng.uniform(.55,1.);am=rng.uniform(-9,9);v=np.clip(rng.normal(.62,.14),.22,.92);w0=rng.uniform(2.0,3.6)
            for y in range(int(H_*l)):
                t=y/H_;x=x0+(x1-x0)*t+am*math.sin(t*3.3+q);wd=w0*(1-.75*(t/l)**2);a=max(0,int(x-3));b=min(W_,int(x+4));xs=np.arange(a,b);cov=np.clip(wd*.5+.5-np.abs(xs-x),0,1)
                g=v*(.72+.5*t)*(1+.12*math.sin(y*.05+q));r=im[y,a:b];r[:,:3]=r[:,:3]*(1-cov[:,None])+cov[:,None]*np.array([g,g*.965,g*.90]);r[:,3]=np.maximum(r[:,3],cov)
    m=im[...,3]>.05;im[~m,:3]=(.55,.53,.49);i=bpy.data.images.new('ciocche',W_,H_,alpha=True);i.alpha_mode='STRAIGHT';i.pixels.foreach_set(im[::-1].ravel());i.filepath_raw=f;i.file_format='PNG';i.save();return f
if 'barba' in P:MT['barba']=mat('barba',ciocche(OUT+f'/{NOME}_ciocche.png'),1,ru=.55)
# ── grembiule: tela che cade davvero addosso (simulazione di stoffa sul corpo vestito)
def grembiule():
    corpo=[ogg('c_'+k,u.metri(P[k].V),P[k].F) for k in [m.nome for m in ves[:1]]+['pelle']]
    for o in corpo:o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.006;o.collision.cloth_friction=18
    cam=u.metri(P[ves[0].nome].V);pet=cam[(np.abs(cam[:,0])<.12)];yT=u.metri(giu('spine01')[None])[0,1]+.055;yV=u.metri(giu('spine04')[None])[0,1]+.01;yB=u.metri(giu('lowerleg01.L')[None])[0,1]+.10
    nx,ny=44,72;bm=bmesh.new();V=[];zf=lambda y,x:(lambda q:q.max() if len(q) else cam[:,2].max())(cam[(np.abs(cam[:,1]-y)<.03)&(np.abs(cam[:,0]-x)<.035)][:,2])
    for j in range(ny+1):
        y=yT+(yB-yT)*j/ny;w=.135 if y>yV+.10 else .135+(.34-.135)*min(1,((yV+.10-y)/.13)**.7)
        for i in range(nx+1):
            s=2*i/nx-1;an=s*w/.20;R=.205;x=R*math.sin(an) if abs(an)<1.9 else R*math.sin(1.9)*np.sign(an);z=cam[:,2].max()+.018-R*(1-math.cos(an));V.append(bm.verts.new((x,-(z),y)))
    for j in range(ny):
        for i in range(nx):bm.faces.new((V[j*(nx+1)+i],V[(j+1)*(nx+1)+i],V[(j+1)*(nx+1)+i+1],V[j*(nx+1)+i+1]))
    me=bpy.data.meshes.new('g');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('grembiule',me);sc.collection.objects.link(o)
    g=o.vertex_groups.new(name='pin');jv=int((yT-yV)/(yT-yB)*ny);pin=[(0,i) for i in range(0,7)]+[(0,nx-i) for i in range(0,7)]
    for j,i in pin:g.add([j*(nx+1)+i],1,'REPLACE')
    for j in range(jv-1,jv+2):
        for i in(0,1,nx-1,nx):g.add([j*(nx+1)+i],1,'REPLACE')
    # le cocche tirate verso il corpo mentre la stoffa si assesta
    c=o.modifiers.new('stoffa','CLOTH');s=c.settings;s.quality=10;s.mass=.35;s.tension_stiffness=s.compression_stiffness=28;s.shear_stiffness=16;s.bending_stiffness=1.6;s.tension_damping=8;s.air_damping=2;s.vertex_group_mass='pin';s.pin_stiffness=1;c.collision_settings.distance_min=.004;c.collision_settings.collision_quality=4;c.collision_settings.use_self_collision=False
    o.shape_key_add(name='b');k=o.shape_key_add(name='su')
    sp=lambda x,y:(cam[(np.abs(cam[:,1]-y)<.025)]);
    for j,i in pin:v=k.data[j*(nx+1)+i];x=v.co.x;v.co.y=-(zf(yT,x)+.010)
    for j in range(jv-1,jv+2):
        y=yT+(yB-yT)*j/ny;q=cam[np.abs(cam[:,1]-y)<.03];xm=np.abs(q[np.abs(q[:,0])<.30][:,0]).max();zc=q[:,2].mean()
        for i in(0,1,nx-1,nx):v=k.data[j*(nx+1)+i];v.co.x=np.sign(v.co.x)*(xm+.008-.004*(i in(1,nx-1)));v.co.y=-(zc-.02+(.02 if i in(1,nx-1) else 0))
    k.value=0;k.keyframe_insert('value',frame=1);k.value=1;k.keyframe_insert('value',frame=30);sc.frame_end=80
    c.point_cache.frame_end=80
    for f in range(1,81):sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m=e.to_mesh();R=np.empty(len(m.vertices)*3);m.vertices.foreach_get('co',R);R=R.reshape(-1,3);R=np.c_[R[:,0],R[:,2],-R[:,1]]
    for q in corpo+[o]:bpy.data.objects.remove(q)
    F=np.array([[j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1] for j in range(ny) for i in range(nx)]);UV=np.array([[i/nx,1-j/ny] for j in range(ny+1) for i in range(nx+1)]);lato=R[[jv*(nx+1),jv*(nx+1)+nx]];alto=R[[2,nx-2]];print('grembiule',R.min(0).round(3),R.max(0).round(3),flush=True);return R,F,UV,lato,alto,(yT,yV,yB)
def tubo(P_,r,n=8,chiuso=0,piatto=None):  # filo lungo i punti; piatto=(largo,spesso) per i nastri
    P_=np.asarray(P_,float);m=len(P_);T_=np.gradient(P_,axis=0) if not chiuso else np.roll(P_,-1,0)-np.roll(P_,1,0);T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-12;up=np.array([0,1.,.13]);V=[];F=[];U=[]
    for i in range(m):
        a=np.cross(T_[i],up);a/=np.linalg.norm(a)+1e-9;b=np.cross(T_[i],a)
        for k in range(n):q=2*math.pi*k/n;ca,sa=math.cos(q),math.sin(q);V.append(P_[i]+(a*ca*piatto[0]+b*sa*piatto[1] if piatto else (a*ca+b*sa)*r));U.append([k/n,i*.2])
    for i in range(m if chiuso else m-1):
        for k in range(n):F.append([i*n+k,i*n+(k+1)%n,((i+1)%m)*n+(k+1)%n,((i+1)%m)*n+k])
    return np.array(V),np.array(F),np.array(U)
def unisci_(L):
    V,F,U=[],[],[];o=0
    for v,f,w in L:V.append(v);F.append(f+o);U.append(w);o+=len(v)
    return np.concatenate(V),np.concatenate(F),np.concatenate(U)
X={}  # pezzi in metri: nome -> (V,F,U,osso)
if C.get('occhiali'):
    ec=u.metri(np.array([u.osso['eye.L'][0],u.osso['eye.R'][0]]));VP=u.metri(VB[np.unique(u.F)]);nz=VP[(np.abs(VP[:,0])<.006)&(np.abs(VP[:,1]-(ec[0,1]-.020))<.006)][:,2].max();L=[];lenti=[];a_=[u.metri(VB[[i]])[0] for i in range(0)]
    ly=ec[0,1]-.0135;lz=nz+.004
    for s in(1,-1):
        cx=s*(abs(ec[0,0])+.0015);t=np.linspace(0,2*math.pi,40,endpoint=False);sx=.0225;sy=.0165;an=np.stack([cx+sx*np.sign(np.cos(t))*np.abs(np.cos(t))**.85,ly+sy*np.sign(np.sin(t))*np.abs(np.sin(t))**.85,lz-(np.abs(cx+sx*np.cos(t))-.030)*.16],1);L.append(tubo(an,.00095,8,1))
        cc=an.mean(0)[None];lenti.append((np.concatenate([an,cc+[0,0,.0012]]),np.array([[i,(i+1)%40,40,40] for i in range(40)]),np.concatenate([np.c_[np.cos(t),np.sin(t)]*.5+.5,[[.5,.5]]])))
        # stanghetta fin sopra l'orecchio, seguendo la tempia
        oh=VP[(s*VP[:,0]>.066)&(np.abs(VP[:,1]-(ly+.004))<.012)];xo=np.abs(oh[:,0]).max() if len(oh) else .078;zz=np.linspace(lz-.004,lz-.108,14);te=[]
        for z in zz:q=VP[(np.abs(VP[:,2]-z)<.008)&(np.abs(VP[:,1]-(ly+.010))<.012)&(s*VP[:,0]>0)];w=np.abs(q[:,0]).max() if len(q) else .07;te.append([s*max(w+.0022,abs(cx)+sx*.98-(lz-z)*.02 if z>lz-.03 else 0),ly+.0085-.0,z])
        te=np.array(te);te=np.concatenate([[[s*(abs(cx)+sx),ly+.006,an[0 if s>0 else 20,2]]],te]);te[-3:,1]-=np.array([.0,.006,.018]);L.append(tubo(te,.0011,6))
    t=np.linspace(-1,1,9);L.append(tubo(np.c_[t*(abs(ec[0,0])-.0205),ly+.0065+.0045*(1-t*t),np.full(9,lz+.0012)+.001*(1-t*t)],.0011,8));X['montatura']=(*unisci_(L),'testa');X['lenti']=(*unisci_(lenti),'testa')
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'umani_pezzi.py')).read(),'umani_pezzi.py','exec'))
G=None
if C.get('grembiule'):
    f=OUT+f'/{NOME}_grembiule.npz'
    if os.path.exists(f) and not os.environ.get('RIFAI'):G=[x for x in np.load(f,allow_pickle=True).values()]
    else:G=grembiule();np.savez(f,*[np.asarray(x) for x in G])
if G is not None:
    R_,F_,U_,lato,alto,(yT,yV,yB)=G;cam=u.metri(P[ves[0].nome].V);nx=44;L=[]
    # tracolla dietro il collo e lacci in vita, appoggiati alla camicia
    ck=u.metri(giu('neck01')[None])[0];q=[]
    for a in np.linspace(-1,1,33):
        an=a*math.pi*.97;x=.066*math.sin(an) if abs(a)<.55 else np.interp(abs(a),[.55,1],[.066,abs(alto[0][0])-.012])*np.sign(a);y=np.interp(abs(a),[0,.30,.55,.8,1],[ck[1]+.055,ck[1]+.050,ck[1]+.012,yT+.05,yT-.012])
        s=cam[(np.abs(cam[:,1]-y)<.03)&(np.abs(cam[:,0]-x)<.03)];z=(s[:,2].max() if abs(a)>.5 else s[:,2].min()) if len(s) else ck[2];q.append([x,y,z+(.007 if abs(a)>.5 else -.007)])
    q=np.array(q)
    for _ in range(3):q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
    L.append(tubo(q,0,8,0,(.0125,.0016)))
    c_=cam[np.abs(cam[:,1]-(yV))<.03];t=np.linspace(-1,1,31);w=np.array([np.abs(c_[:,0][np.abs(c_[:,0])<.30]).max(),0]);zc=(c_[:,2].max()+c_[:,2].min())/2;rz=(c_[:,2].max()-c_[:,2].min())/2;a0=math.asin(min(.98,abs(lato[0][0])/(w[0]+.012)));q=np.array([[(w[0]+.008)*math.sin(math.pi+k*(math.pi-a0*1.0)*.93),yV+.004*math.cos(k*5),zc+(rz+.008)*math.cos(math.pi+k*(math.pi-a0)*.93)] for k in t]);L.append(tubo(q,0,8,0,(.0016,.011)))
    X['lacci']=(*unisci_(L),None)
    # tasca doppia cucita davanti
    ny=72;j0,j1=int((yT-yV+.035)/(yT-yB)*ny),int((yT-yV+.215)/(yT-yB)*ny);i0,i1=12,32;Q=R_.reshape(ny+1,nx+1,3);N_=np.cross(np.gradient(Q,axis=0),np.gradient(Q,axis=1));N_/=np.linalg.norm(N_,axis=2,keepdims=True);N_*=np.sign(N_[...,2:3]);S=Q[j0:j1+1,i0:i1+1]+N_[j0:j1+1,i0:i1+1]*(.0035+.006*np.sin(np.linspace(math.pi*.5,math.pi,j1-j0+1))[:,None,None]*np.abs(np.sin(np.linspace(0,2*math.pi,i1-i0+1)))[None,:,None]);a,b=S.shape[:2];X['tasca']=(S.reshape(-1,3),np.array([[j*b+i,(j+1)*b+i,(j+1)*b+i+1,j*b+i+1] for j in range(a-1) for i in range(b-1)]),np.array([[i/(b-1),1-j/(a-1)] for j in range(a) for i in range(b)]),None)
if FASE=='foto':
    for k,mm in dict(montatura=mat('mo',col=(.55,.42,.20),ru=.25,met=1),lacci=mat('la',col=(.045,.06,.04),ru=.9),tasca=mat('ta',col=(.050,.068,.045),ru=.9),berretto=mat('be',col=(.25,.03,.02),ru=.95),collo_=mat('co',col=(.3,.3,.3),ru=.95),accessori=mat('ac',col=(.04,.04,.045),ru=.5)).items():
        if k in X:ogg(k,X[k][0],X[k][1],X[k][2],X[k][1],mm)
    for k,m in P.items():ogg(k,u.metri(m.V),m.F,m.U,m.FU,MT[k])
    if G is not None:
        o=ogg('grembiule',G[0],G[1],G[2],G[1],mat('gr',col=(.055,.075,.05) if NOME=='bottegaio' else (.6,.55,.42),ru=.9));x=o.modifiers.new('s','SOLIDIFY');x.thickness=.0022
    W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.30,.33,.38,1);W.node_tree.nodes['Background'].inputs[1].default_value=.7
    def luce(p,c,e,s):l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector((0,0,1.45))-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    luce((-1.3,-1.6,2.3),(1,.88,.74),70,.7);luce((1.7,-.6,1.7),(.75,.86,1),28,.9);luce((.4,1.4,2.2),(1,.9,.8),40,.5)
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;sc.cycles.samples=40;sc.cycles.use_denoising=False;sc.view_settings.view_transform='AgX';sc.cycles.transparent_max_bounces=24
    ty=u.metri(giu('head')[None])[0,1]
    VV={'volto':((.16,-.85,ty+.08),(0,-.02,ty+.055),45,(560,640)),'lato':((-.75,-.42,ty+.07),(0,-.02,ty+.05),45,(560,640)),'busto':((.35,-1.75,1.42),(0,0,1.20),45,(640,800)),'intero':((.6,-3.6,1.25),(0,0,.88),50,(560,900)),'mani':((.75,-.55,.85),(.38,-.06,.80),45,(600,600))}
    for v in VISTE:
        e,a,f,r=VV[v];co.location=e;co.rotation_euler=(Vector(a)-Vector(e)).to_track_quat('-Z','Y').to_euler();c.lens=f*1.1;sc.render.resolution_x,sc.render.resolution_y=r;sc.render.filepath=f'{OUT}/{NOME}_{v}.png';bpy.ops.render.render(write_still=True);print('foto',v,flush=True)
# ───────── esporta: NOME.json (parti sullo scheletro del gioco, smorfie del viso) e i fogli di colore e rilievo
if FASE=='esporta':
    import base64,zlib,subprocess
    ID=u.metri;GI=u.giunti();SM={'ride':{'MouthLeftPullUp':.75,'MouthRightPullUp':.75,'LeftCheekUp':.8,'RightCheekUp':.8,'MouthLeftPullSide':.35,'MouthRightPullSide':.35,'LeftLowerLidUp':.35,'RightLowerLidUp':.35},'palpebre':{'LeftUpperLidClosed':1.0,'RightUpperLidClosed':1.0,'LeftUpperLidOpen':-.30,'RightUpperLidOpen':-.30},'bocca':{'JawDrop':.42,'lowerLipDown':.15},'ciglia':{'LeftOuterBrowUp':.8,'RightOuterBrowUp':.8,'LeftInnerBrowUp':.8,'RightInnerBrowUp':.8}}
    SMV={k:u.smorfia(v)*u.k for k,v in SM.items()}
    parti={}
    def metti(nome,V,F,U,FU,W,mor=None,N=None,mt=None):
        # un vertice per ogni coppia (vertice, uv)
        K=np.stack([F.ravel(),FU.ravel()],1);q,ix=np.unique(K,axis=0,return_inverse=True);f=ix.reshape(-1,4)
        if N is None:N=normali(V,F)
        T=np.concatenate([f[:,[0,1,2]],f[:,[0,2,3]]]);T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])];w=W[q[:,0]];o=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,o,1);ww/=np.maximum(ww.sum(1,keepdims=True),1e-9)
        parti[nome]=dict(V=V[q[:,0]],N=N[q[:,0]],U=U[q[:,1]],B=o,W=ww,T=T,mor={k:v[q[:,0]] for k,v in (mor or{}).items()},src=q[:,0],mt=mt or nome)
    def daRef(m,D):I,w=m.ref;return (D[I]*w[...,None]).sum(1)
    for k,m in P.items():
        V=ID(u.muovi(m.V,m.W));mor=None
        if k=='pelle':mor=SMV
        elif k in('ciglia','sopracciglia','barba','denti'):mor={a:daRef(m,d) for a,d in SMV.items()}
        N=None
        if k=='barba':n0=normali(u.V0,u.F);r=daRef(m,n0);n1=normali(V,m.F);N=r*.8+np.c_[V[:,0]*0,np.zeros(len(V)),V[:,2]*0]+n1*np.sign((n1*r).sum(1,keepdims=True))*.35;N/=np.linalg.norm(N,axis=1,keepdims=True)
        metti(k,V,m.F,m.U,m.FU,m.W,mor,N)
    cz=ID(u.muovi(P[ves[0].nome].V,P[ves[0].nome].W)) if ves else None;tr=[OSSA.index(b) for b in('bacino','vita','torace','cosS','cosD','gamS','gamD')]
    def dalVicino(V):  # pesi presi dalla camicia piu' vicina, solo ossa del tronco
        A=ID(P[ves[0].nome].V);W0=P[ves[0].nome].W;W=np.zeros((len(V),len(OSSA)))
        for i in range(0,len(V),500):
            d=((V[i:i+500,None]-A[None])**2).sum(2);j=np.argsort(d,1)[:,:6];g=1/(np.take_along_axis(d,j,1)+1e-4);g/=g.sum(1,keepdims=True);W[i:i+500]=(W0[j]*g[...,None]).sum(1)
        Q=np.zeros_like(W);Q[:,tr]=W[:,tr]+1e-6;return Q/Q.sum(1,keepdims=True)
    if G is not None:
        jv=int((G[5][0]-G[5][1])/(G[5][0]-G[5][2])*72);W=dalVicino(G[0]);
        W=W.reshape(73,45,-1)
        for _ in range(10):W[1:-1]=(W[:-2]+2*W[1:-1]+W[2:])/4;W[:,1:-1]=(W[:,:-2]+2*W[:,1:-1]+W[:,2:])/4
        # sotto la vita la stoffa segue il bacino, non le singole gambe
        for j in range(jv,73):
            k=min(1,(j-jv)/14);w=W[j];g=w[:,tr[3:]].sum(1);w[:,tr[3:]]*=(1-k*.72);w[:,0]+=g*k*.72
        metti('grembiule',G[0],G[1],G[2]*[.75,1],G[1],W.reshape(-1,len(OSSA)))
    for k,(V,F,Uv,os_) in X.items():
        W=np.zeros((len(V),len(OSSA)))
        if isinstance(os_,str):W[:,OSSA.index(os_)]=1
        elif os_ is not None:
            for o_,w_ in os_.items():W[:,OSSA.index(o_)]=w_(V) if callable(w_) else w_
        else:W=dalVicino(V)
        if k in('tasca',):Uv=Uv*[.24,.45]+[.755,.02]
        if k=='berretto':Uv=np.clip(Uv,.002,.998)
        if k=='lacci':Uv=np.c_[.80+.15*(Uv[:,0]%1),.55+.4*(Uv[:,1]*.4%1)]
        metti(k,V,F,Uv,F,W)
    # ── ombre di contatto nei vertici: raggi sul personaggio intero, a braccia giu'
    sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.16;sc.cycles.samples=64;sc.render.bake.target='VERTEX_COLORS';OB={}
    for k,p in parti.items():
        me=bpy.data.meshes.new(k);me.from_pydata(SU(p['V']).tolist(),[],p['T'].tolist());o=bpy.data.objects.new(k,me);sc.collection.objects.link(o);me.color_attributes.new('ao','FLOAT_COLOR','POINT');me.materials.append(MT.get(k) or mat(k));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.update();OB[k]=o
        if k in('barba','ciglia','sopracciglia','lenti','montatura','capelli'):o.visible_shadow=o.visible_diffuse=k in('barba','capelli')
        if C.get('folla') and k in('berretto','fedora','grembiule','lacci','tasca','denti'):o.visible_shadow=o.visible_diffuse=False
        l=me.uv_layers.new(name='uv');l.data.foreach_set('uv',p['U'][p['T'].ravel()].astype('f4').ravel())
    for k,o in OB.items():
        a=np.ones(len(parti[k]['V']))
        if k not in('lenti','occhi','ciglia'):
            bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO');q=np.empty(len(a)*4,'f4');o.data.color_attributes['ao'].data.foreach_get('color',q);a=q.reshape(-1,4)[:,0]
            # media sui vicini: via il rumore dei raggi
            T=parti[k]['T'];_,inv=np.unique(parti[k]['V'].round(5),axis=0,return_inverse=True);inv=inv.ravel();nn=inv.max()+1
            for _ in range(3):
                s=np.zeros(nn);c=np.zeros(nn);np.add.at(s,inv,a);np.add.at(c,inv,1);v=s/c;s=v*2;c=np.full(nn,2.)
                for x,y in((0,1),(1,2),(2,0)):np.add.at(s,inv[T[:,x]],v[inv[T[:,y]]]);np.add.at(c,inv[T[:,x]],1);np.add.at(s,inv[T[:,y]],v[inv[T[:,x]]]);np.add.at(c,inv[T[:,y]],1)
                a=(s/c)[inv]
            print('ao',k,a.min().round(2),a.mean().round(2),flush=True)
        parti[k]['ao']=np.clip(a,0,1)
    oc=ID(np.array([u.osso['eye.L'][0],u.osso['eye.R'][0]]))
    np.savez(OUT+f'/{NOME}_parti.npz',gi=json.dumps({k:np.round(v,5).tolist() for k,v in GI.items()}),occhi=oc,nomi=list(parti),**{f'{k}/{a}':v for k,p in parti.items() for a,v in p.items() if a not in('mor','mt','src')},**{f'{k}/m/{a}':v for k,p in parti.items() for a,v in p['mor'].items()})
    print({k:(len(p['V']),len(p['T'])) for k,p in parti.items()})
    if C.get('folla'):sys.exit()
    r=subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'umani_fogli.py'),OUT,NOME,json.dumps(dict(pelle=C['pelle'],vesti=[m.nome for m in ves],capelli=C['capelli'],ciglia=C['ciglia'],iride=C['iride'],tinte=C.get('tinte',{}),neutri=C.get('neutri',0),grembiule=C.get('grembiule',0),tela=1 if C.get('falda') else 2 if C.get('visiera') else 0,calvo=C.get('calvo',0),lentiggini=C.get('lentiggini',0),satp=C.get('satp',.66),tpel=C.get('tpel'),tbarba=C.get('tbarba'),csop=C.get('csop',(.47,.45,.42)),tcap=C.get('tcap',(.06,11.,(.97,.97,.95)))))]);sys.exit(r.returncode)
