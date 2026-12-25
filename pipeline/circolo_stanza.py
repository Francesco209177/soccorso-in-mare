"""Il circolo dei pescatori: a sinistra la lavagna dei prezzi col banco del pesce, in mezzo la parete dei trofei con la mensola delle coppe, a destra la bacheca della gara.
Usa le funzioni di bottega.py e bottega_stanza.py. Chi guarda sta a y negative; la parete buona e' quella di fondo (y=Y1)."""
NOME='circolo';FOTO_=os.environ.get('FOTI',OUT)+'/';X0,X1,Y0,Y1,H=-4.3,4.3,-3.3,1.9,3.28
LAV=(-2.62,1.66,1.62,1.36)          # lavagna: centro x, z, larghezza, altezza
BAC=(2.62,1.66,1.30,1.40)           # bacheca
COL,RIG,TAV_=(-.57,.57),(2.10,1.625,1.15),(1.04,.42)   # tavole dei trofei: centri x, centri z, misure
MENS=2.50                            # piano della mensola delle coppe
VISTE=(('a',(0,-1.55,1.62),(0,1.9,1.62),42),('b',(-2.55,-1.05,1.60),(-2.62,1.9,1.42),44),('c',(2.55,-1.05,1.62),(2.62,1.9,1.52),42),('d',(.2,-2.9,1.7),(0,1.9,1.45),50))
OCCHI_=[np.array(e) for e in((0,-1.55,1.62),(.25,-1.75,1.70),(-.25,-1.45,1.54),(-2.55,-1.05,1.60),(-2.75,-1.25,1.68),(-2.3,-.95,1.52),(2.55,-1.05,1.62),(2.75,-1.25,1.7),(2.3,-.95,1.54),(.2,-2.9,1.7),(-1.2,-2.2,1.66),(1.2,-2.2,1.66),(-.55,-.25,1.7),(.55,-.25,1.35))]
CAMB=((0,-2.2,1.66),(0,1.9,1.5),60)
def tavola(x,z,l,h,m,o):  # legno sagomato con gola, targhetta d'ottone
    def P(a,b,r=.07,n=7):
        L=[]
        for cx,cy,a0 in((a-r,b-r,0),(-a+r,b-r,90),(-a+r,-b+r,180),(a-r,-b+r,270)):L+=[(cx+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
        return L
    a,b=l/2,h/2;piatto(P(a,b),.018,m,(x,Y1,z),(math.pi/2,0,0));piatto(P(a-.012,b-.012,.062),.012,m,(x,Y1-.018,z),(math.pi/2,0,0));piatto(P(a-.030,b-.030,.050),.005,m,(x,Y1-.030,z),(math.pi/2,0,0));scat((x,Y1-.037,z-b+.055),(.34,.004,.054),o,sm=.0015)
    for s in(-1,1):giro([(0,0),(.004,0),(.003,.003),(0,.0035)],o,(x+s*.158,Y1-.039,z-b+.055),8,rot=(math.pi/2,0,0))
def cornice(x,z,l,h,m,b=.075,sp=.045):
    for s in(-1,1):scat((x+s*(l/2+b/2),Y1-sp/2,z),(b,sp,h+2*b),m,sm=.012,ori=1);scat((x,Y1-sp/2,z+s*(h/2+b/2)),(l,sp,b),m,sm=.012)
def stanza():
    pav=mat('pav','plank_flooring_04',2.4,'#e6c59a');par=mat('par','oak_wood_planks',1.7,'#e8c091',sat=.80);sof=mat('sof','white_planks_clean',1.8,'#efe9dc');tra=mat('tra','kitchen_wood',1.5,'#e0b98c');noce=mat('noce','european_walnut_veneer_05',1.2,'#e0a873');blu=mat('blu','blue_painted_planks',1.5,'#9fc4d4',sat=.85);te=mat('te',tinta='#efe7d4',ru=.5);ott=mat('ott',tinta='#d9a54a',ru=.24,met=1.);fer=mat('fer',tinta='#2a2c2e',ru=.45,met=.8);ros=mat('ros',tinta='#7f2118',ru=.6);can=mat('can',tinta='#cfae74',ru=.95)
    scat((0,(Y0+Y1)/2,-.05),(X1-X0,Y1-Y0,.1),pav,sm=0);scat((0,Y1+.05,H/2),(X1-X0,.1,H),par,sm=0,ori=1);scat((0,Y0-.05,H/2),(X1-X0,.1,H),par,sm=0,ori=1);scat((X1+.05,(Y0+Y1)/2,H/2),(.1,Y1-Y0,H),par,sm=0,ori=1);scat((0,(Y0+Y1)/2,H+.05),(X1-X0,Y1-Y0,.1),sof,sm=0)
    # parete sinistra con la finestra grande: la luce entra di lato e corre sul legno
    y0,y1,z0,z1=-1.7,.35,1.0,2.45
    for a,b,c,d in((Y0,y0,0,H),(y1,Y1,0,H),(y0,y1,0,z0),(y0,y1,z1,H)):scat((X0-.05,(a+b)/2,(c+d)/2),(.1,b-a,d-c),par,sm=0,ori=1)
    for y in(y0+.02,(y0+y1)/2,y1-.02):scat((X0-.045,y,(z0+z1)/2),(.05,.045,z1-z0),te)
    for z in(z0+.02,z0+(z1-z0)*.6,z1-.02):scat((X0-.045,(y0+y1)/2,z),(.045,y1-y0,.04),te)
    for y in(y0-.045,y1+.045):scat((X0+.014,y,(z0+z1)/2),(.03,.09,z1-z0+.16),te)
    scat((X0+.014,(y0+y1)/2,z1+.045),(.034,y1-y0+.26,.10),te);scat((X0+.07,(y0+y1)/2,z0-.02),(.18,y1-y0+.24,.036),noce,sm=.008)
    for x in (-3.7,-2.15,-.72,.72,2.15,3.7):scat((x,(Y0+Y1)/2,H-.085),(.15,Y1-Y0,.17),tra,sm=.012)
    # zoccolo di tavole dipinte, con cimasa
    scat((0,Y1-.012,.42),(X1-X0,.024,.84),blu,sm=0,ori=1);scat((0,Y1-.024,.855),(X1-X0,.05,.036),noce,sm=.010);scat((0,Y1-.022,.07),(X1-X0,.044,.14),noce,sm=.006)
    # lavagna: ardesia, cornice, portagessi
    x,z,l,h=LAV;ard=mat('ard',tinta='#1c2420',ru=.78);scat((x,Y1-.012,z),(l,.024,h),ard,sm=0);cornice(x,z,l,h,noce);scat((x,Y1-.075,z-h/2-.075),(l+.10,.09,.022),noce,sm=.005)
    for i,(dx,c) in enumerate(((-.5,'#f2efe6'),(-.43,'#f2efe6'),(-.35,'#e9c86a'),(.42,'#e79a8c'))):giro([(0,0),(.0055,0),(.0055,.062),(.004,.065),(0,.065)],mat('ge%d'%i,tinta=c,ru=.9),(x+dx,Y1-.085,z-h/2-.058),8,rot=(0,math.pi/2,.2*i))
    scat((x+.16,Y1-.082,z-h/2-.047),(.13,.045,.032),mat('can2',tinta='#8a4a32',ru=.9),rot=(0,0,.12),sm=.006)
    # bacheca di sughero
    x,z,l,h=BAC;sug=mat('sug','gravel_concrete_03',.45,'#ffe2ad',sat=1.35);scat((x,Y1-.012,z),(l,.024,h),sug,sm=0);cornice(x,z,l,h,noce)
    # parete dei trofei: tavole, mensola con filo d'ottone, scritta
    for a in COL:
        for b in RIG:tavola(a,b,*TAV_,mat('scu','european_walnut_veneer_05',1.2,'#b06a42'),ott)
    scat((0,Y1-.095,MENS-.016),(2.42,.19,.032),noce,sm=.008);corda([(-1.17,Y1-.183,MENS+.045),(1.17,Y1-.183,MENS+.045)],.0045,ott)
    for q in np.linspace(-1.17,1.17,7):giro([(0,0),(.006,0),(.004,.01),(.004,.040),(.007,.045),(0,.052)],ott,(q,Y1-.183,MENS),10)
    for q in(-1.05,-.35,.35,1.05):piatto([(0,0),(.13,0),(.12,-.02),(.05,-.05),(.022,-.13),(0,-.15)],.024,noce,(q-.012,Y1,MENS-.032),(math.pi/2,0,-math.pi/2))
    blus=mat('blus',tinta='#17394f',ru=.42);piatto([(x,y) for x,y in((-1.16,-.095),(-1.10,-.115),(1.10,-.115),(1.16,-.095),(1.16,.095),(1.10,.115),(-1.10,.115),(-1.16,.095))],.028,blus,(0,Y1,2.865),(math.pi/2,0,0));scritta('CIRCOLO DEI PESCATORI',(0,Y1-.030,2.862),.125,ott)
    for y in(.090,-.090):corda([(-1.08,Y1-.030,2.865+y),(1.08,Y1-.030,2.865+y)],.0030,ott)
    # panca imbottita sotto i trofei
    scat((0,Y1-.24,.40),(2.5,.44,.045),noce,sm=.010);cu=mat('cu','rough_linen',.35,'#8f2a1e')
    for i in range(3):scat((-.82+.82*i,Y1-.235,.468),(.80,.42,.095),cu,sm=.035)
    for q in(-1.2,-.4,.4,1.2):scat((q,Y1-.24,.19),(.06,.38,.38),noce,sm=.008,ori=1)
    m=mat('fuori',em=('#cfe6f5',1.0));scat((X0-1.2,(y0+y1)/2,1.7),(.01,3.4,2.6),m,sm=0);FU=bpy.context.collection.objects[-1];FU.name='fuori'
    return FU,ott,noce,te,fer,can,ros
def merce(ott,noce,te,fer,can,ros):
    M=modello;R=random.uniform;leg=mat('legc','raw_plank_wall',.9,'#e2c39a');ghi=mat('ghi',tinta='#e6f1f5',ru=.18);bu=mat('bu',em=('#ffd9a0',26.));lam=mat('lam',tinta='#1f3d34',ru=.32,met=.2)
    # lampade a collo di cigno sopra lavagna e bacheca
    def lampada(x,z,e=36):
        giro([(0,0),(.045,0),(.045,.012),(.02,.02),(0,.02)],ott,(x,Y1,z+.26),20,rot=(math.pi/2,0,0));corda([(x,Y1-.01,z+.26),(x,Y1-.12,z+.33),(x,Y1-.30,z+.34),(x,Y1-.40,z+.24),(x,Y1-.42,z+.16)],.009,ott)
        o=giro([(.012,.13),(.03,.12),(.045,.06),(.125,-.02),(.131,-.03),(.122,-.028),(.040,.05),(0,.055)],lam,(x,Y1-.42,z+.04),30,rot=(-.42,0,0));giro([(0,-.035),(.020,-.028),(.030,0),(.022,.03),(0,.045)],bu,(x,Y1-.42,z+.045),14)
        l=bpy.data.lights.new('sp','SPOT');l.energy=e;l.spot_size=math.radians(118);l.spot_blend=.85;l.color=(1,.84,.62);l.shadow_soft_size=.05;o=bpy.data.objects.new('sp',l);bpy.context.collection.objects.link(o);o.location=(x,Y1-.43,z+.0);o.rotation_euler=Vector((0,.42,-1)).to_track_quat('-Z','Y').to_euler()
    lampada(LAV[0],LAV[1]+LAV[3]/2+.13,62);lampada(BAC[0],BAC[1]+BAC[3]/2+.10,56)
    # faretti d'ottone sotto la mensola: ognuno illumina la sua colonna di trofei
    for q in(-.86,-.28,.28,.86):
        giro([(.0,.045),(.016,.045),(.021,.0),(.021,-.012),(.0175,-.012),(.0,.02)],ott,(q,Y1-.165,MENS-.058),18,rot=(.35,0,0));giro([(0,-.004),(.0165,-.004)],bu,(q,Y1-.160,MENS-.066),14,rot=(.35,0,0));l=bpy.data.lights.new('fa','SPOT');l.energy=34;l.spot_size=math.radians(96);l.spot_blend=.9;l.color=(1,.86,.66);l.shadow_soft_size=.03;o=bpy.data.objects.new('fa',l);bpy.context.collection.objects.link(o);o.location=(q,Y1-.30,MENS-.02);o.rotation_euler=Vector((0,.30,-1)).to_track_quat('-Z','Y').to_euler()
    # banco del pesce sotto la lavagna: cassette col ghiaccio, bilancia, limoni
    x=LAV[0];scat((x,Y1-.36,.70),(2.05,.62,.05),leg,sm=.010)
    for a in(-.95,.95):
        for b in(-.12,-.60):scat((x+a,Y1+b,.34),(.07,.07,.68),leg,sm=.008,ori=1)
    scat((x,Y1-.36,.20),(1.95,.50,.03),leg,sm=.006)
    for i,(cx,w) in enumerate(((x-.66,.58),(x-.02,.58))):
        for a,b,s in((0,-.20,(w,.016,.12)),(0,.20,(w,.016,.12)),(-w/2+.008,0,(.016,.40,.12)),(w/2-.008,0,(.016,.40,.12))):scat((cx+a,Y1-.37+b,.79),s,leg,sm=.004)
        scat((cx,Y1-.37,.78),(w-.03,.38,.07),ghi,sm=.02)
        for k in range(150):s=R(.014,.030);scat((cx+R(-w/2+.03,w/2-.03),Y1-.37+R(-.175,.175),.822+R(0,.020)),(s,s*R(.7,1),s*R(.6,1)),ghi,rot=(R(0,3),R(0,3),R(0,3)),sm=.003)
    # bilancia a piatto con quadrante
    bx,by=x+.66,Y1-.36;scat((bx,by,.755),(.24,.22,.05),ros,sm=.012);giro([(0,0),(.02,0),(.02,.10),(0,.10)],fer,(bx,by,.78),12);giro([(0,0),(.06,.002),(.14,.018),(.150,.030),(.146,.031),(.13,.022),(.06,.008),(0,.006)],mat('acc',tinta='#c8ccce',ru=.22,met=1.),(bx,by,.88),36);giro([(0,0),(.085,0),(.092,.008),(.092,.05),(.085,.056),(0,.056)],ros,(bx,by+.03,1.02),32,rot=(math.pi/2,0,0));giro([(0,0),(.080,0)],te,(bx,by-.0275,1.02),32,rot=(math.pi/2,0,0));giro([(.079,0),(.0865,0),(.0865,.006),(.079,.006)],ott,(bx,by-.026,1.02),32,rot=(math.pi/2,0,0));scat((bx+.012,by-.031,1.036),(.004,.003,.075),ros,rot=(0,.35,0),sm=.001);scat((bx,by+.06,.90),(.05,.03,.18),ros,sm=.008)
    M('lemon',(x+.93,Y1-.20,.725),tri=900,alt=.055);M('lemon',(x+.86,Y1-.14,.725),rz=1,tri=900,alt=.055);M('wooden_crate_01',(x-.55,Y1-.36,.215),rz=.05,tri=1200,alt=.30);M('wicker_basket_01',(x+.20,Y1-.36,.215),tri=4000,alt=.16);M('metal_jerrycan',(x+.72,Y1-.36,.215),rz=1.5,tri=1800,alt=.38)
    # vicino alla bacheca: barile con le canne, sgabello, salvagente, radio su mensolina
    bx=3.72;M('wine_barrel_01',(bx,Y1-.42,0),rz=.4,tri=3000,alt=.82);su=mat('su',tinta='#c39a68',ru=.8);C=[mat('ca%d'%i,tinta=h,ru=.25) for i,h in enumerate(('#a3201a','#1b57a8','#15181d','#1c7a4a','#d9a02a'))]
    for i in range(5):a=i*1.25+.3;px,py=bx+.10*math.cos(a),Y1-.42+.09*math.sin(a);dx,dy=.15*math.cos(a+.2),.08*math.sin(a+.2);corda([(px,py,.14),(px+dx*.35,py+dy*.35,.98)],.013,su);corda([(px+dx*.35,py+dy*.35,.98),(px+dx,py+dy,2.45)],.0052,C[i]);giro([(0,0),(.022,0),(.026,.02),(.022,.04),(0,.04)],fer,(px+dx*.3+.03,py+dy*.3,.86),12,rot=(0,math.pi/2,a))
    scat((2.55,Y1-.12,.80),(1.15,.22,.03),noce,sm=.006);M('vintage_radio_transceiver',(2.25,Y1-.14,.815),rz=.1,tri=5000,alt=.19) ;M('vintage_binocular',(2.72,Y1-.13,.815),rz=.5,tri=3000,alt=.085);M('brass_pot_01',(3.0,Y1-.12,.815),tri=2500,alt=.12)
    M('wooden_stool_01',(1.72,.95,0),rz=.5,tri=2500,alt=.46)
    # fra una zona e l'altra: ritratti di barche, ruota di corda, salvagente
    def foto(f,x,z,l,h,to,sat):
        k=bpy.data.materials.new('fo'+f);k.use_nodes=True;N=k.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.35;t=N.nodes.new('ShaderNodeTexImage');t.image=img(FOTO_+f);u=N.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap';N.links.new(u.outputs[0],t.inputs[0]);q=N.nodes.new('ShaderNodeHueSaturation');q.inputs['Saturation'].default_value=sat;N.links.new(t.outputs[0],q.inputs['Color']);v=N.nodes.new('ShaderNodeMix');v.data_type='RGBA';v.blend_type='MULTIPLY';v.inputs[0].default_value=1;N.links.new(q.outputs[0],v.inputs[6]);v.inputs[7].default_value=lin(to);N.links.new(v.outputs[2],b.inputs['Base Color'])
        W_,H_=t.image.size;a=(W_/H_)/(l/h);uu=min(1,1/a);vv=min(1,a);bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap');V=[bm.verts.new(c) for c in((-l/2,0,-h/2),(l/2,0,-h/2),(l/2,0,h/2),(-l/2,0,h/2))];fa=bm.faces.new(V)
        for lo,(p,r) in zip(fa.loops,((0,0),(1,0),(1,1),(0,1))):lo[L].uv=(.5+(p-.5)*uu,.5+(r-.5)*vv)
        me=bpy.data.meshes.new('f');bm.to_mesh(me);bm.free();ogg('f',me,k,(x,Y1-.022,z));scat((x,Y1-.010,z),(l+.05,.016,h+.05),te,sm=.002)
        for s_ in(-1,1):scat((x+s_*(l/2+.037),Y1-.017,z),(.026,.034,h+.10),noce,sm=.005,ori=1);scat((x,Y1-.017,z+s_*(h/2+.037)),(l+.10,.034,.026),noce,sm=.005)
    foto('ci_a.jpg',-1.50,2.02,.40,.28,'#f3dcb4',.12);foto('ci_b.jpg',-1.50,1.60,.40,.28,'#f3dcb4',.12);foto('ci_c.jpg',1.52,1.40,.34,.46,'#ffffff',.85);
    M('lifebuoy',(1.52,Y1-.07,1.86),tri=2500,alt=.52)
    P=[(math.cos(a)*(.115+.005*math.sin(a*2.3)),-.0+i*.0013,math.sin(a)*(.115+.005*math.cos(a*1.7))) for i,a in enumerate(np.arange(0,4*2*math.pi,2*math.pi/26))];o=corda(P,.013,can);o.location=(-1.50,Y1-.16,1.13);giro([(0,0),(.012,0),(.010,.05),(.018,.055),(.018,.066),(0,.07)],ott,(-1.50,Y1,1.24),10,rot=(math.pi/2,0,0))
    M('Rockingchair_01',(-3.75,.35,0),rz=2.3,tri=6000,alt=1.02)
    # rete coi galleggianti che scende dalle travi ai due lati
    vb=mat('vb',tinta='#4f8fb8',ru=.05);ve=mat('ve',tinta='#8fc4b0',ru=.05);va=mat('va',tinta='#d59a45',ru=.05)
    for k,(xa,xb,y,z,f) in enumerate(((-4.2,-1.55,1.1,3.05,.30),(1.55,4.2,1.1,3.05,.30))):
        n,mm=26,5;P=[[(xa+(xb-xa)*t,y+.05*math.sin(t*7+j)+.03*j,z-4*f*t*(1-t)*(.5+.5*j/mm)-j*.016) for t in np.linspace(0,1,n)] for j in range(mm+1)]
        for j in range(mm+1):corda(P[j],.0035 if j not in(0,mm) else .008,can,5)
        for i in range(n):corda([P[j][i] for j in range(mm+1)],.0025,can,4)
        for i,(t,r,m) in enumerate(((.24,.070,ve),(.42,.085,vb),(.60,.065,va),(.76,.078,ve))):q=P[mm][int(t*(n-1))];giro([(0,-r),*[(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(.15,math.pi-.15,14)],(0,r)],m,(q[0],q[1],q[2]-r-.01),26)
def luci():
    a=bpy.data.lights.new('fin','AREA');a.energy=420;a.shape='RECTANGLE';a.size=2.0;a.size_y=1.4;a.color=(.88,.95,1);o=bpy.data.objects.new('fin',a);bpy.context.collection.objects.link(o);o.location=(X0+.02,-.68,1.72);o.rotation_euler=Vector((1,.10,-.12)).to_track_quat('-Z','Y').to_euler()
    a=bpy.data.lights.new('vet','AREA');a.energy=390;a.size=3.2;a.color=(1,.95,.88);o=bpy.data.objects.new('vet',a);bpy.context.collection.objects.link(o);o.location=(.6,Y0+.15,2.3);o.rotation_euler=Vector((-.05,1,-.25)).to_track_quat('-Z','Y').to_euler()
W.node_tree.nodes['Background'].inputs[0].default_value=(.80,.86,.92,1);W.node_tree.nodes['Background'].inputs[1].default_value=.80
