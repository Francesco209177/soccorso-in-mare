"""Alberi del Nord visti da otto lati: abeti rossi carichi di neve, betulle spoglie, arbusti gelati, erica e ciuffi secchi. Usa le funzioni di verde.py; le betulle sono fatte qui, ramo per ramo.
uso: python verde_nord.py <modelli> <uscita> tipo...   Poi: python3 verde_nord.py atlante <viste> <cartella del gioco>"""
import sys,os
QUI=os.path.dirname(os.path.abspath(__file__));TIPI=['abete','abete2','abetino','betulla','betulla2','salice','erica','ciuffo','pinetto','betnana']
if sys.argv[1]=='atlante':  # stesso montaggio di verde_atlante.py, coi nostri nomi
    S_,G_=sys.argv[2:4];s=open(QUI+'/verde_atlante.py').read();s=s.replace("T=['ombrello','cipresso','palma','ulivo','leccio','albero','macchia','macchia2','cespo','oleandro']",'T='+repr(TIPI)).replace("sys.argv[1:3]",repr([S_,S_]))
    exec(compile(s,'verde_atlante.py','exec'));import shutil
    shutil.copy(S_+'/alb_c.webp',G_+'/alb_nord_c.webp');shutil.copy(S_+'/alb_n.webp',G_+'/alb_nord_n.webp');shutil.copy(S_+'/alberi.json',QUI+'/alberi_nord.json');sys.exit(0)
s=open(QUI+'/verde.py').read();exec(compile(s[:s.index('for tag in sys.argv[3:]:')],'verde.py','exec'))
rng=np.random.default_rng(8)
def innevata(o,q=.55,sog=(.30,.62),brina=0.,dist=1.1):  # neve dove il cielo si vede dall'alto; brina = velo chiaro su tutto
    for sl in o.material_slots:
        nt=sl.material.node_tree;N=nt.nodes;L=nt.links;em=[x for x in N if x.type=='EMISSION'][0];src=em.inputs['Color'].links[0].from_socket
        ao=N.new('ShaderNodeAmbientOcclusion');ao.samples=10;ao.only_local=True;ao.inputs['Distance'].default_value=dist;cv=N.new('ShaderNodeCombineXYZ');cv.inputs[2].default_value=1.;L.new(cv.outputs[0],ao.inputs['Normal']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=sog[0];r.inputs['From Max'].default_value=sog[1];r.inputs['To Min'].default_value=brina;r.inputs['To Max'].default_value=max(q,brina);g_=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(g_.outputs['Normal'],sp.inputs[0]);ab=N.new('ShaderNodeMath');ab.operation='ABSOLUTE';L.new(sp.outputs[2],ab.inputs[0]);r2=N.new('ShaderNodeMapRange');r2.inputs['From Min'].default_value=.12;r2.inputs['From Max'].default_value=.5;L.new(ab.outputs[0],r2.inputs['Value']);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(ao.outputs['AO'],mu.inputs[0]);L.new(r2.outputs[0],mu.inputs[1]);L.new(mu.outputs[0],r.inputs['Value']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs[0]);L.new(src,mx.inputs[6]);mx.inputs[7].default_value=(.78,.81,.86,1);L.new(mx.outputs[2],em.inputs['Color'])
def betulla(alt=8.,ceppi=1,ap=.42,livelli=5,seme=2,fitto=1.):  # tronco bianco, rami sottili violacei che ricadono
    g=np.random.default_rng(seme);V=[];F=[];M=[];UV=[]
    def tubo(P,r0,r1,m,n):
        b=len(V);k=len(P)
        for i,p in enumerate(P):
            d=np.array(P[min(i+1,k-1)])-np.array(P[max(i-1,0)]);d/=np.linalg.norm(d)+1e-9;a=np.cross(d,[.31,.17,.93]);a/=np.linalg.norm(a)+1e-9;e=np.cross(d,a);r=r0+(r1-r0)*i/(k-1)
            for j in range(n):q=j/n*2*math.pi;V.append((np.array(p)+(a*math.cos(q)+e*math.sin(q))*r).tolist())
        for i in range(k-1):
            for j in range(n):F.append([b+i*n+j,b+i*n+(j+1)%n,b+(i+1)*n+(j+1)%n,b+(i+1)*n+j]);M.append(m)
    def ramo(p,d,l,r,lv):
        k=9 if lv==0 else 6 if lv<3 else 4;P=[p];q=p.copy();dd=d.copy();gi=g.normal(0,.09+.05*lv,3)
        for i in range(k):dd=dd+gi*.35+g.normal(0,.10,3)+np.array([0,0,(.05 if lv<2 else -.11 if lv>2 else 0.)]);dd/=np.linalg.norm(dd);q=q+dd*l/k;P.append(q.copy())
        tubo(P,r,r*(.42 if lv else .30),0 if lv==0 else 1 if r>.012 else 2,9 if lv==0 else 5 if lv<3 else 3)
        if lv>=livelli-1:return
        nb=int(({0:19,1:7,2:6,3:4}.get(lv,3))*fitto)
        for i in range(nb):
            t=(.22 if lv==0 else .18)+(.78 if lv==0 else .80)*(i+g.random())/nb;j=min(k-1,int(t*k));u=t*k-j;o=P[j]*(1-u)+P[j+1]*u;ax=P[min(k,j+1)]-P[j];ax/=np.linalg.norm(ax);az=i*2.4+g.random();pe=np.cross(ax,[math.cos(az),math.sin(az),.2]);pe/=np.linalg.norm(pe)+1e-9;an=ap*(1.35 if lv==0 else 1.1)*(1.15-.35*t)+g.normal(0,.1);n=ax*math.cos(an)+pe*math.sin(an);ll=l*(.52*(1.12-t)**.7 if lv==0 else .50*(1.1-.5*t))*g.uniform(.75,1.15);ramo(o,n,ll,max(.0035,r*(1-.65*t)*(.42 if lv==0 else .50)),lv+1)
    for c in range(ceppi):a=c*2.1+.4;ramo(np.array([.10*c*math.cos(a),.10*c*math.sin(a),-.1]),np.array([(.16+.2*(ceppi>2))*math.cos(a)*(ceppi>1),(.16+.2*(ceppi>2))*math.sin(a)*(ceppi>1),1.])/1.03,alt*g.uniform(.85,1.) if ceppi>1 else alt,.0135*alt*(1 if ceppi==1 else .62),0)
    me=bpy.data.meshes.new('betulla');me.from_pydata(V,[],F);T_=col('tronco',(.50,.48,.45));me.materials.append(T_);me.materials.append(col('ramo',(.19,.145,.125)));me.materials.append(col('rametto',(.155,.095,.095)));me.polygons.foreach_set('material_index',np.array(M,'i4'));me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();o=bpy.data.objects.new('betulla',me);bpy.context.scene.collection.objects.link(o);return o
def macchie(o):  # segni neri orizzontali sulla corteccia bianca
    nt=o.material_slots[0].material.node_tree;N=nt.nodes;L=nt.links;em=[x for x in N if x.type=='EMISSION'][0];src=em.inputs['Color'].links[0].from_socket;tc=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3,3,16);L.new(tc.outputs['Position'],mp.inputs[0]);nz=N.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.3;L.new(mp.outputs[0],nz.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=.56;r.inputs['From Max'].default_value=.64;L.new(nz.outputs[0],r.inputs['Value']);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(r.outputs[0],mx.inputs[0]);L.new(src,mx.inputs[6]);mx.inputs[7].default_value=(.05,.045,.04,1);L.new(mx.outputs[2],em.inputs['Color'])
def rada(o,k):  # toglie facce per alleggerire (gli abeti hanno milioni di aghi)
    import bmesh
    d=o.modifiers.new('d','DECIMATE');d.ratio=k;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
for tag in sys.argv[3:]:
    s=nuovo();t=(.5,1,1);f=None;neve=None;px=320;copie=()
    if tag=='abete':o=importa('fir_sapling_medium','fir_sapling_medium_a_LOD0');t=(.52,.85,.42);neve=dict(q=.88,sog=(.42,.72),dist=.45);copie=((120,.94,.86),(240,.88,.93),(60,.72,.98))
    if tag=='abete2':o=importa('fir_sapling_medium','fir_sapling_medium_a_LOD0');P=pos(o);P[:,:2]*=.72;rimetti(o,P);t=(.515,.8,.36);neve=dict(q=.95,sog=(.24,.52),dist=.45);copie=((100,.96,.90),(215,.90,.95),(310,.75,.98))
    if tag=='abetino':o=importa('fir_sapling_medium','fir_sapling_medium_b_LOD0');t=(.51,.8,.45);neve=dict(q=.9,sog=(.32,.62),dist=.4);copie=((130,.92,.9),(250,.85,.95))
    if tag=='pinetto':o=importa('fir_sapling_medium','fir_sapling_medium_c_LOD0');t=(.51,.75,.42);neve=dict(q=.97,sog=(.15,.42),dist=.4);copie=((110,.95,.9),(230,.9,.95))
    if tag=='betulla':o=betulla(8.5,1,.46,5,2);neve=dict(q=.55,sog=(.70,.98),dist=.25)
    if tag=='betulla2':o=betulla(6.2,3,.44,5,9,.8);neve=dict(q=.55,sog=(.70,.98),dist=.25)
    if tag=='salice':o=betulla(2.3,6,.5,4,4,.62);neve=dict(q=.72,sog=(.65,1.),dist=.2,brina=.03)
    if tag=='betnana':o=betulla(1.5,7,.62,4,14,.62);neve=dict(q=.65,sog=(.6,1.),dist=.2,brina=.08)
    if tag=='erica':o=importa('wild_rooibos_bush','wild_rooibos_bush_a');t=(.475,.85,2.1);neve=dict(q=.85,sog=(.62,.95),dist=.25)
    if tag=='ciuffo':o=importa('grass_medium_01','grass_medium_01_large_a_LOD0');t=(.40,.62,1.7);neve=dict(q=.5,sog=(.75,1.),dist=.1,brina=.10)
    P=pos(o);lo,hi=centro(P,.0005);P[:,0]-=(lo[0]+hi[0])/2;P[:,1]-=(lo[1]+hi[1])/2;P[:,2]-=max(0.,P[:,2].min());rimetti(o,P);r=max(abs(P[:,0]).max(),abs(P[:,1]).max());rq=np.quantile(np.hypot(P[:,0],P[:,1]),.999);W=2*min(r*1.05,rq*1.06);H=float(P[:,2].max()*1.02);ch=P[P[:,2]>np.quantile(P[:,2],.10)];l2,h2=centro(ch,.03);C=((l2+h2)/2).tolist();C[2]=C[2]*.8+l2[2]*.2;R=((h2-l2)/2*1.1+.05).tolist()
    for a,k,h in copie:  # chioma piu' fitta: la stessa pianta girata su se stessa
        x=bpy.data.objects.new('c',o.data);s.collection.objects.link(x);x.matrix_world=Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Diagonal((k,k,h,1))
    if tag=='ciuffo' or tag=='erica':
        for m in o.material_slots:m.material.name='foglia_'+m.material.name
    prepara(o,C,R,t,f)
    if tag.startswith('bet') and tag!='betnana':macchie(o)
    innevata(o,**neve);rendi(tag,o,float(W),H,px=px)
