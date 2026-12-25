"""Alberi e cespugli visti da otto lati: rende con Cycles colore, forma e ombra propria di modelli CC0 (Poly Haven) e di una palma fatta qui.
uso: python verde.py <cartella modelli> <uscita> tipo...   Poi verde_atlante.py li mette insieme."""
import bpy,sys,os,json,math,numpy as np
from mathutils import Matrix,Vector
SRC,OUT=sys.argv[1:3];TH=int(os.environ.get('TH','2'))
def nuovo():
    bpy.ops.wm.read_factory_settings(use_empty=True);import addon_utils;addon_utils.enable('cycles');s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.render.threads_mode='FIXED';s.render.threads=TH;s.cycles.samples=12;s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=False
    s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.transparent_max_bounces=48;s.render.film_transparent=True;s.render.use_persistent_data=True;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.image_settings.color_depth='8'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;return s
def importa(n,ogg):
    J=json.load(open(f'{SRC}/{n}/{n}.gltf'));q=[x for x in J['nodes'] if x['name']==ogg][0];J['nodes']=[q];J['scenes']=[{'nodes':[0]}];J['scene']=0;f=f'{SRC}/{n}/_{ogg}_{os.getpid()}.gltf';json.dump(J,open(f,'w'));bpy.ops.import_scene.gltf(filepath=f);os.remove(f)
    o=[x for x in bpy.context.scene.objects if x.type=='MESH'][0];o.data.transform(o.matrix_world);o.parent=None;o.matrix_world=Matrix();return o
def pos(o):
    P=np.empty(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',P);return P.reshape(-1,3)
def rimetti(o,P):o.data.vertices.foreach_set('co',P.astype('f4').ravel());o.data.update()
def solo(o,keep):  # tiene solo le facce con tutti i vertici scelti
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v,k in zip(bm.verts,keep) if not k],context='VERTS');bm.to_mesh(o.data);bm.free()
def palma():
    rng=np.random.default_rng(4);V=[];F=[];M=[];UV=[]
    def add(v,f,m):b=len(V);V.extend(v);F.extend([[b+i for i in q] for q in f]);M.extend([m]*len(f))
    H=6.6;n=30
    for i in range(n+1):
        t=i/n;r=.26*(1-.35*t)+.035*(i%2);cx=.35*t*t
        for j in range(12):a=j/12*2*math.pi;V.append([cx+r*math.cos(a),r*math.sin(a),t*H])
    for i in range(n):
        for j in range(12):a=i*12+j;b=i*12+(j+1)%12;F.append([a,b,b+12,a+12]);M.append(0)
    top=np.array([.35,0,H])
    for k in range(46):
        az=k*2.399963;el=1.25-1.75*(k/46)+rng.uniform(-.1,.1);L=rng.uniform(2.5,3.2)*(1-.25*(k<8));d=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);p=top.copy()+d*.15;side=np.array([-math.sin(az),math.cos(az),0]);ns=34;pr=p.copy()
        for s in range(ns):
            u=s/ns;dd=d.copy();dd[2]-=1.35*u*u+.25*u;dd/=np.linalg.norm(dd);q=p+dd*L/ns;up=np.cross(dd,side);up/=np.linalg.norm(up);w=.016*(1-u)+.004
            add([p-side*w,p+side*w,q+side*w,q-side*w],[[0,1,2,3]],1)
            if s>3:
                ll=.62*math.sin(math.pi*min(1,(u*.92+.10)))**.7*(1-.25*u)
                for sg in(-1,1):
                    lf=side*sg*.80+dd*.62-np.array([0,0,.30+.35*rng.random()])+up*.12;lf/=np.linalg.norm(lf);wv=np.cross(lf,up);wv/=np.linalg.norm(wv)+1e-9;e=q+lf*ll*rng.uniform(.85,1.1);m=q+lf*ll*.45;add([q-wv*.007,m-wv*.019,e,m+wv*.019],[[0,1,2,3]],2 if k<34 else 3)
            p=q
    me=bpy.data.meshes.new('palma');me.from_pydata([list(map(float,v)) for v in V],[],F);me.materials.append(col('tronco',(.13,.095,.062)));me.materials.append(col('rachide',(.17,.20,.06)));me.materials.append(col('foglia',(.070,.125,.028)));me.materials.append(col('secca',(.20,.145,.07)));me.polygons.foreach_set('material_index',np.array(M,'i4'));me.update();o=bpy.data.objects.new('palma',me);bpy.context.scene.collection.objects.link(o);return o
def col(n,c):
    m=bpy.data.materials.new(n);m.use_nodes=True;m['tinta']=c;return m
# modo: 0 colore, 1 forma, 2 ombra. C centro e R raggi della chioma: le foglie prendono in parte la forma della chioma
def prepara(o,C,R,tinta,fiori=None):
    val=bpy.data.node_groups
    for sl in o.material_slots:
        m=sl.material;nt=m.node_tree;im=[q for q in nt.nodes if q.type=='TEX_IMAGE' and q.image and ('diff' in q.image.filepath or 'col' in q.image.filepath.lower())];op=[q for q in nt.nodes if q.type=='TEX_IMAGE' and q.image and ('alpha' in q.image.filepath or 'opac' in q.image.filepath)]
        L=nt.links;N=nt.nodes;src=None;alpha=None
        if im:src=im[0].outputs['Color'];alpha=None
        if any(k in m.name for k in('leaves','twig','lucida')) and im:
            d=os.path.dirname(bpy.path.abspath(im[0].image.filepath));A=[x for x in os.listdir(d) if 'alpha' in x];A=[x for x in A if ('twig' in x)==('pine' in m.name)] or A
            if A:q=N.new('ShaderNodeTexImage');q.image=bpy.data.images.load(d+'/'+A[0]);q.image.colorspace_settings.name='Non-Color';alpha=q.outputs['Color']
        out=[q for q in N if q.type=='OUTPUT_MATERIAL'];out=out[0] if out else N.new('ShaderNodeOutputMaterial')
        leaf=any(k in m.name for k in('leaves','twig','foglia','secca','rachide')) and 'burchellii_twigs' not in m.name
        hs=N.new('ShaderNodeHueSaturation');h,s,v=tinta if leaf else (.5,1,1);hs.inputs['Hue'].default_value=h;hs.inputs['Saturation'].default_value=s;hs.inputs['Value'].default_value=v
        if src:L.new(src,hs.inputs['Color'])
        else:hs.inputs['Color'].default_value=(*m.get('tinta',(.2,.2,.2)),1)
        cc=hs.outputs['Color']
        if fiori and leaf:
            g=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMath');mp.operation='GREATER_THAN';mp.inputs[1].default_value=1-fiori[1];L.new(g.outputs['Random Per Island'],mp.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mp.outputs[0],mx.inputs[0]);L.new(cc,mx.inputs[6]);mx.inputs[7].default_value=(*fiori[0],1);cc=mx.outputs[2]
        md=N.new('ShaderNodeValue');md.name='modo'
        em=N.new('ShaderNodeEmission');L.new(cc,em.inputs['Color'])
        g=N.new('ShaderNodeNewGeometry');vt=N.new('ShaderNodeVectorTransform');vt.vector_type='NORMAL';vt.convert_from='WORLD';vt.convert_to='CAMERA'
        sb=N.new('ShaderNodeVectorMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=C;L.new(g.outputs['Position'],sb.inputs[0]);dv=N.new('ShaderNodeVectorMath');dv.operation='DIVIDE';dv.inputs[1].default_value=[r*r for r in R];L.new(sb.outputs[0],dv.inputs[0]);nn=N.new('ShaderNodeVectorMath');nn.operation='NORMALIZE';L.new(dv.outputs[0],nn.inputs[0])
        mx=N.new('ShaderNodeMix');mx.data_type='VECTOR';mx.inputs[0].default_value=.62 if leaf else 0.;L.new(g.outputs['Normal'],mx.inputs[4]);L.new(nn.outputs[0],mx.inputs[5]);n2=N.new('ShaderNodeVectorMath');n2.operation='NORMALIZE';L.new(mx.outputs[1],n2.inputs[0]);L.new(n2.outputs[0],vt.inputs[0]);ma=N.new('ShaderNodeVectorMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=(.5,.5,-.5);ma.inputs[2].default_value=(.5,.5,.5);L.new(vt.outputs[0],ma.inputs[0]);e2=N.new('ShaderNodeEmission');L.new(ma.outputs[0],e2.inputs['Color'])
        df=N.new('ShaderNodeBsdfDiffuse');df.inputs['Color'].default_value=(.5,.5,.5,1)
        def swi(a,b,th):
            q=N.new('ShaderNodeMath');q.operation='GREATER_THAN';q.inputs[1].default_value=th;L.new(md.outputs[0],q.inputs[0]);x=N.new('ShaderNodeMixShader');L.new(q.outputs[0],x.inputs[0]);L.new(a,x.inputs[1]);L.new(b,x.inputs[2]);return x.outputs[0]
        sh=swi(swi(em.outputs[0],e2.outputs[0],.5),df.outputs[0],1.5)
        if alpha is not None:
            tr=N.new('ShaderNodeBsdfTransparent');gt=N.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.4;L.new(alpha,gt.inputs[0]);x=N.new('ShaderNodeMixShader');L.new(gt.outputs[0],x.inputs[0]);L.new(tr.outputs[0],x.inputs[1]);L.new(sh,x.inputs[2]);sh=x.outputs[0]
        L.new(sh,out.inputs['Surface'])
def rendi(tag,o,W,H,cx=0,cy=0,z0=0,px=300,py=None):
    s=bpy.context.scene;py=py or int(round(px*H/W));s.render.resolution_x=px;s.render.resolution_y=py;s.render.resolution_percentage=100
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(W,H);cam.clip_end=500;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,1,1,1)
    el=math.radians(5)
    for m in range(3):
        for sl in o.material_slots:sl.material.node_tree.nodes['modo'].outputs[0].default_value=m
        s.view_settings.view_transform='Raw' if m==1 else 'Standard';s.cycles.samples=[10,8,26][m];bg.inputs[1].default_value=1 if m==2 else 0
        for a in range(8):
            t=a*math.pi/4;d=Vector((math.sin(t)*math.cos(el),-math.cos(t)*math.cos(el),math.sin(el)));c=Vector((cx,cy,z0+H/2));co.location=c+d*120;co.rotation_euler=d.to_track_quat('Z','Y').to_euler();s.render.filepath=f'{OUT}/{tag}_{m}_{a}.png';bpy.ops.render.render(write_still=True)
    json.dump({'W':W,'H':H},open(f'{OUT}/{tag}.json','w'));print('#',tag,W,H,px,py,flush=True)
def centro(P,q=.02):return np.quantile(P,q,0),np.quantile(P,1-q,0)
for tag in sys.argv[3:]:
    s=nuovo();f=None;t=(.5,1,1)
    if tag=='pino':o=importa('pine_tree_01','pine_tree_01_b_LOD0');t=(.505,.95,.85)
    if tag in('pinod','pinod2'):
        o=importa('pine_tree_01','pine_tree_01_c_LOD0' if tag=='pinod' else 'pine_tree_01_b_LOD0');P=pos(o);c=np.median(P[P[:,2]<1.5],0);P[:,:2]-=c[:2];top=P[:,2].max();zb=top*(.50 if tag=='pinod' else .46);solo(o,(P[:,2]>zb)|(np.hypot(P[:,0],P[:,1])<.55));P=pos(o);k=np.clip((P[:,2]-zb)/(top-zb),0,1);r=np.hypot(P[:,0],P[:,1]);g=np.where(P[:,2]>zb,1+1.15*np.clip(r/.5-1,0,1)*np.sqrt(np.clip(k*3,0,1)),1);R=r.max();P[:,0]*=g;P[:,1]*=g;P[:,2]=np.where(P[:,2]>zb,zb+(P[:,2]-zb)*.50+.9*(1-np.clip(r/3.2,0,1)**2)*np.clip(k*2,0,1),P[:,2]);rimetti(o,P);t=(.51,1.0,.92)
    if tag=='ombrello': # pino domestico: tronco e rami fatti qui, chiome prese dalla cima del pino vero e ripetute sulla cupola
        o=importa('pine_tree_01','pine_tree_01_b_LOD0');P=pos(o);top=P[:,2].max();c=np.median(P[P[:,2]<1.5],0);zb=top*.70;solo(o,P[:,2]>zb);P=pos(o);c=np.median(P,0);P[:,0]-=c[0];P[:,1]-=c[1];P[:,2]-=zb;rq=np.quantile(np.hypot(P[:,0],P[:,1]),.97);P*=1.75/rq;rimetti(o,P);hc=P[:,2].max();rng=np.random.default_rng(6);bark=[m.material for m in o.material_slots if 'bark' in m.material.name or 'trunk' in m.material.name][0]
        V=[];F=[];UVs=[]
        def tubo(pts,r0,r1,n=10):
            b=len(V);L=0
            for i,p in enumerate(pts):
                t=i/(len(pts)-1);d=np.array(pts[min(i+1,len(pts)-1)])-np.array(pts[max(i-1,0)]);d/=np.linalg.norm(d);a=np.cross(d,[.3,.9,.1]);a/=np.linalg.norm(a);e=np.cross(d,a);r=r0+(r1-r0)*t;L+=0 if i==0 else np.linalg.norm(np.array(p)-np.array(pts[i-1]))
                for j in range(n):q=j/n*2*math.pi;V.append((np.array(p)+(a*math.cos(q)+e*math.sin(q))*r*(1+.10*math.sin(q*3+i))).tolist());UVs.append((j/n*2,L*.5))
            for i in range(len(pts)-1):
                for j in range(n):F.append([b+i*n+j,b+i*n+(j+1)%n,b+(i+1)*n+(j+1)%n,b+(i+1)*n+j])
        tubo([[.55*math.sin(t*2.1),.25*math.sin(t*3),t*5.6] for t in np.linspace(0,1,14)],.34,.23,14);T0=np.array([.55*math.sin(2.1),.25*math.sin(3),5.6]);inst=[]
        for k in range(17):
            q=k*2.399963;rr=4.15*math.sqrt((k+.35)/17);e=np.array([T0[0]+rr*math.cos(q),T0[1]+rr*math.sin(q),6.9+1.55*(1-(rr/4.6)**2)+rng.uniform(-.18,.18)]);m=T0+(e-T0)*[.45,.45,.62]+rng.uniform(-.15,.15,3);pts=[(1-t)**2*T0+2*t*(1-t)*m+t*t*e for t in np.linspace(0,1,9)];tubo([p.tolist() for p in pts],.11,.045,7);inst.append((e,rng.uniform(0,6.28),rr/4.6,rng.uniform(.85,1.12)))
        me=bpy.data.meshes.new('rami');me.from_pydata(V,[],F);uvl=me.uv_layers.new(name='UVMap');vi=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);uvl.data.foreach_set('uv',np.array(UVs,'f4')[vi].ravel());me.materials.append(bark);me.polygons.foreach_set('use_smooth',[True]*len(F));me.update();tr=bpy.data.objects.new('rami',me);s.collection.objects.link(tr);cl=[]
        for e,q,rk,sc in inst:x=bpy.data.objects.new('c',o.data);s.collection.objects.link(x);d=e-T0;x.matrix_world=Matrix.Translation(Vector(e-[0,0,.55]))@Matrix.Rotation(math.atan2(d[1],d[0]),4,'Z')@Matrix.Rotation(.62*rk,4,'Y')@Matrix.Rotation(q,4,'Z')@Matrix.Diagonal((sc,sc,sc*.62,1));cl.append(x)
        o.hide_render=True;t=(.51,1.05,.95);Pc=np.concatenate([np.array(x.matrix_world)[:3,:3]@pos(o)[::97].T+np.array(x.matrix_world)[:3,3:4] for x in cl],1).T;P=np.concatenate([Pc,np.array(V)]);r=np.abs(P[:,:2]).max();W=2*min(r*1.04,np.quantile(np.hypot(P[:,0],P[:,1]),.998)*1.05);H=float(P[:,2].max()*1.02);prepara(o,[float(Pc[:,0].mean()),float(Pc[:,1].mean()),6.3],[5.4,5.4,2.6],t);rendi(tag,o,float(W),H,px=320);continue
    if tag=='cipresso': # colonna fitta di ciuffi del pino vero
        o=importa('pine_tree_01','pine_tree_01_b_LOD0');P=pos(o);top=P[:,2].max();zb=top*.80;solo(o,P[:,2]>zb);P=pos(o);c=np.median(P,0);P[:,0]-=c[0];P[:,1]-=c[1];P[:,2]-=zb;rq=np.quantile(np.hypot(P[:,0],P[:,1]),.95);P*=.50/rq;P[:,2]*=1.25/P[:,2].max();rimetti(o,P);rng=np.random.default_rng(3);cl=[];n=150
        for k in range(n):
            h=(k+.5)/n;q=k*2.399963;RR=.80*math.sin(math.pi*min(1,h*.86+.13))**.75*(1-.25*h);r=RR*rng.uniform(.45,.85);x=bpy.data.objects.new('c',o.data);s.collection.objects.link(x);sc=rng.uniform(.85,1.2)*(1-.35*h);x.matrix_world=Matrix.Translation(Vector((r*math.cos(q),r*math.sin(q),.15+h*9.3)))@Matrix.Rotation(q,4,'Z')@Matrix.Rotation(.16,4,'Y')@Matrix.Rotation(rng.uniform(0,6.28),4,'Z')@Matrix.Diagonal((sc,sc,sc*1.15,1));cl.append(x)
        o.hide_render=True;P=np.concatenate([np.array(x.matrix_world)[:3,:3]@pos(o)[::37].T+np.array(x.matrix_world)[:3,3:4] for x in cl],1).T;W=2*float(np.quantile(np.hypot(P[:,0],P[:,1]),.999))*1.05;H=float(P[:,2].max()*1.02);prepara(o,[0,0,4.6],[.95,.95,6.],(.515,1.,.72));rendi(tag,o,W,H,px=96,py=int(96*H/W));continue
    if tag=='ulivo':o=importa('island_tree_01','island_tree_01_LOD0');t=(.51,.62,1.05)
    if tag=='leccio':o=importa('island_tree_02','island_tree_02_LOD0');t=(.52,.9,.62)
    if tag=='albero':o=importa('tree_small_02','tree_small_02_LOD0');t=(.505,.9,.8)
    if tag=='macchia':o=importa('searsia_burchellii','searsia_burchellii_large_LOD0');t=(.515,1.05,1.15)
    if tag=='macchia2':o=importa('searsia_burchellii','searsia_burchellii_medium_LOD0');t=(.49,1.1,1.5)
    if tag=='cespo':o=importa('searsia_lucida','searsia_lucida_a_LOD0');t=(.52,1.05,.9)
    if tag=='oleandro':o=importa('searsia_lucida','searsia_lucida_b_LOD0');t=(.51,1,.8);f=((.62,.10,.22),.13)
    if tag=='palma':o=palma()
    P=pos(o);lo,hi=centro(P,.0005);P[:,0]-=(lo[0]+hi[0])/2;P[:,1]-=(lo[1]+hi[1])/2;rimetti(o,P);r=max(abs(P[:,0]).max(),abs(P[:,1]).max());rq=np.quantile(np.hypot(P[:,0],P[:,1]),.999);W=2*min(r*1.05,rq*1.06);H=float(P[:,2].max()*1.02);ch=P[P[:,2]>np.quantile(P[:,2],.10)];l2,h2=centro(ch,.03);C=((l2+h2)/2).tolist();C[2]=C[2]*.8+l2[2]*.2;R=((h2-l2)/2*1.1+.05).tolist()
    prepara(o,C,R,t,f);rendi(tag,o,float(W),H,px=320)
