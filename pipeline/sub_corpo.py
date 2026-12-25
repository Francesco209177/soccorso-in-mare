"""Sommozzatore, primo passo (Blender): dal corpo CC0 'Human Base Meshes' ricava vertici, uv, scheletro e pesi e li mette in un npz.
uso: python sub_corpo.py bundle.blend corpo.npz   (python con bpy). Dopo: sub.py"""
import bpy,sys,heapq
import numpy as np
from mathutils import Vector
BL,OUT=sys.argv[1],sys.argv[2];bpy.ops.wm.open_mainfile(filepath=BL)
BONES=[('bacino',None),('vita','bacino'),('torace','vita'),('collo','torace'),('testa','collo')]
for s in'SD':BONES+=[('cla'+s,'torace'),('bra'+s,'cla'+s),('ava'+s,'bra'+s),('man'+s,'ava'+s),('in1'+s,'man'+s),('in2'+s,'in1'+s),('in3'+s,'in2'+s),('di1'+s,'man'+s),('di2'+s,'di1'+s),('di3'+s,'di2'+s),('po1'+s,'man'+s),('po2'+s,'po1'+s)]
for s in'SD':BONES+=[('cos'+s,'bacino'),('gam'+s,'cos'+s),('pie'+s,'gam'+s)]
BI={b:i for i,(b,_) in enumerate(BONES)}
o=bpy.data.objects['GEO-body_male_realistic'];m=o.data;n0=len(m.vertices);V=np.empty(n0*3);m.vertices.foreach_get('co',V);VM=V.reshape(-1,3);F0=[tuple(p.vertices) for p in m.polygons]
u=np.empty(len(m.loops)*2);m.uv_layers[0].data.foreach_get('uv',u);u=u.reshape(-1,2);UF=[tuple(p.loop_indices) for p in m.polygons]
A=[set() for _ in range(n0)]
for f in F0:
    for i in range(len(f)):a,b=f[i],f[(i+1)%len(f)];A[a].add(b);A[b].add(a)
A0=[np.array(sorted(a),int) for a in A]
def liscia(X,n,k=.5):
    for _ in range(n):X=X+(np.array([X[a].mean(0) for a in A0])-X)*k
    return X
def geod(src,lim):
    D=np.full(n0,1e9);D[src]=0;q=[(0.,src)]
    while q:
        d,a=heapq.heappop(q)
        if d>D[a] or d>lim:continue
        for b in A0[a]:
            e=d+np.linalg.norm(VM[a]-VM[b])
            if e<D[b]:D[b]=e;heapq.heappush(q,(e,int(b)))
    return D
G={}
def anello(p,d,r,lim):d=np.array(d,float);d/=np.linalg.norm(d);q=VM-np.array(p);h=q@d;rr=np.linalg.norm(q-h[:,None]*d,axis=1);return np.flatnonzero((abs(h)<lim)&(rr<r))
G['bacino']=anello((0,0,.93),(0,0,1),.25,.02);G['vita']=anello((0,0,1.04),(0,0,1),.25,.02);G['torace']=anello((0,0,1.18),(0,0,1),.17,.02);G['collo']=anello((0,0,1.435),(0,0,1),.09,.015);G['testa']=anello((0,-.02,1.50),(0,0,1),.095,.012)
G['claS']=anello((.03,0,1.385),(1,0,0),.07,.02);G['braS']=anello((.185,0,1.335),(.8,0,-.6),.085,.02);G['avaS']=anello((.322,0,1.095),(.5,0,-.85),.075,.015);G['manS']=anello((.388,-.055,.885),(.25,-.2,-.93),.05,.008)
G['cosS']=anello((.100,0,.865),(0,0,1),.10,.02);G['gamS']=anello((.135,0,.468),(0,0,1),.09,.015);G['pieS']=anello((.186,0,.085),(0,0,1),.07,.012)
tips={'ind':9873,'med':9887,'anu':9682,'mig':9903,'pol':9921};DG={k:geod(t,.2) for k,t in tips.items()};LEN=dict(ind=(.084,.044,.022),med=(.092,.048,.024),anu=(.086,.045,.022),mig=(.068,.034,.018),pol=(.070,.034,.034))
near=np.argmin(np.stack([DG[k] for k in tips]),0)
J={k:(VM[i].min(0)+VM[i].max(0))/2 for k,i in G.items()};J['claS']=np.array([.03,J['claS'][1],J['claS'][2]])
for k,l in LEN.items():
    for q,d in enumerate(l):i=list(tips).index(k);J[k+str(q+1)]=VM[np.flatnonzero((abs(DG[k]-d)<.0055)&(near==i))].mean(0)
    J[k+'4']=VM[tips[k]]
AL=('med','anu','mig')
for q in'1234':J['di'+q]=np.mean([J[k+q] for k in AL],0);J['in'+q]=J['ind'+q]
J['po1'],J['po2'],J['po3']=J['pol1'],J['pol2'],J['pol4']
for q in('in1','in2','in3','di1','di2','di3','po1','po2'):J[q+'S']=J[q]
asse=J['ind1']-J['mig1'];pu=np.mean([J[k+'4'] for k in('ind',)+AL],0)
for k in list(J):
    if k.endswith('S'):J[k[:-1]+'D']=J[k]*[-1,1,1]
for c in list(bpy.data.objects):
    if c is not o:bpy.data.objects.remove(c)
if o.name not in bpy.context.scene.collection.all_objects:bpy.context.scene.collection.objects.link(o)
o.modifiers.clear();o.parent=None;o.location=(0,0,0);o.hide_viewport=False;o.hide_set(False);o.hide_select=False
arm=bpy.data.armatures.new('a');ao=bpy.data.objects.new('a',arm);bpy.context.scene.collection.objects.link(ao);bpy.context.view_layer.objects.active=ao;bpy.ops.object.mode_set(mode='EDIT')
def osso(n,a,b,p=None):
    e=arm.edit_bones.new(n);e.head=Vector(a);e.tail=Vector(b)
    if p:e.parent=arm.edit_bones[p]
osso('bacino',J['bacino'],J['vita']);osso('vita',J['vita'],J['torace'],'bacino');osso('torace',J['torace'],J['collo'],'vita');osso('collo',J['collo'],J['testa'],'torace');osso('testa',J['testa'],[0,J['testa'][1],VM[:,2].max()],'collo')
MAP={}
for s,k in(('S',1),('D',-1)):
    q=lambda p:np.array(p)*[k,1,1];osso('cla'+s,q(J['claS']),q(J['braS']),'torace');osso('bra'+s,q(J['braS']),q(J['avaS']),'cla'+s);osso('ava'+s,q(J['avaS']),q(J['manS']),'bra'+s);osso('man'+s,q(J['manS']),q(J['di1S']),'ava'+s)
    for d in('ind',)+AL:
        for i in'123':osso(d+i+s,q(J[d+i]),q(J[d+str(int(i)+1)]),('man' if i=='1' else d+str(int(i)-1))+s);MAP[d+i+s]=('in' if d=='ind' else 'di')+i+s
    osso('po1'+s,q(J['po1']),q(J['po2']),'man'+s);osso('po2'+s,q(J['po2']),q(J['po3']),'po1'+s);osso('cos'+s,q(J['cosS']),q(J['gamS']),'bacino');osso('gam'+s,q(J['gamS']),q(J['pieS']),'cos'+s);osso('pie'+s,q(J['pieS']),q(J['pieS']+[.02,-.16,-.06]),'gam'+s)
bpy.ops.object.mode_set(mode='OBJECT');bpy.ops.object.select_all(action='DESELECT');o.select_set(True);ao.select_set(True);bpy.context.view_layer.objects.active=ao;bpy.ops.object.parent_set(type='ARMATURE_AUTO')
W=np.zeros((n0,len(BONES)));gn=[g.name for g in o.vertex_groups]
for v in o.data.vertices:
    for g in v.groups:
        n=MAP.get(gn[g.group],gn[g.group])
        if n in BI:W[v.index,BI[n]]+=g.weight
print('senza peso',int((W.sum(1)<.01).sum()));W[W.sum(1)<.01,0]=1;W/=W.sum(1,keepdims=True);W=liscia(W,2);W/=W.sum(1,keepdims=True)
T=lambda P:np.stack([P[...,0],P[...,2],-P[...,1]],-1)  # assi del gioco: x sinistra, y alto, z avanti
q4=lambda L:np.array([list(f)+[-1]*(4-len(f)) for f in L])
np.savez_compressed(OUT,V=T(VM),F=q4(F0),L=q4(UF),uv=u,W=W,ossa=[b for b,_ in BONES],padri=[-1 if p is None else BI[p] for _,p in BONES],giunti=np.array([T(J[b]) for b,_ in BONES]),asse=T(asse/np.linalg.norm(asse)),punta=T(pu));print('ok',OUT)
