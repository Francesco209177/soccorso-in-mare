"""La bottega nuova: chiara, marinara, col mare fuori dalla finestra. Usa le funzioni di bottega.py (scat, giro, corda, modello, mat, sfuso...).
Chi guarda sta davanti al banco (y negative). Pezzo in vendita su un piedistallo a sinistra, bottegaio a destra: il resto fa da cornice."""
FONT='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
PX,PY,BZ=-.42,.62,1.0275            # piedistallo e piano del banco
FIN=(-1.72,-.42,1.34,2.36)          # finestra nella parete di fondo: x0,x1,z0,z1
def scritta(t,p,h,m,rot=(math.pi/2,0,0),sp=.006,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(FONT,check_existing=True);c.size=h;c.extrude=sp;c.bevel_depth=.0012;c.resolution_u=4;c.align_x=al;c.align_y='CENTER';o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    if not me.uv_layers:me.uv_layers.new(name='UVMap')
    me.materials.clear();return ogg('scritta',me,m,p,rot)
def piatto(P,sp,m,p,rot=(0,0,0),sc_=1):  # sagoma piana estrusa
    bm=bmesh.new();L=bm.loops.layers.uv.new('UVMap');v=[bm.verts.new((x,y,0)) for x,y in P];f=bm.faces.new(v);r=bmesh.ops.extrude_face_region(bm,geom=[f]);[setattr(q.co,'z',sp) for q in r['geom'] if isinstance(q,bmesh.types.BMVert)];bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for f in bm.faces:
        for l in f.loops:l[L].uv=(l.vert.co.x,l.vert.co.y)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]);me=bpy.data.meshes.new('pi');bm.to_mesh(me);bm.free();return ogg('pi',me,m,p,rot,sc_)
def stanza():
    G=globals();pav=mat('pav','plank_flooring_04',2.4,'#e8cfa8');bia=mat('bia','white_planks_clean',1.5,'#ffffff',sat=.35);sof=mat('sof','white_planks_clean',1.8,'#e9e4d6');rov=mat('rov','oak_wood_planks',1.9,'#ffdcae');pia=mat('pia','kitchen_wood',1.5,'#ffe0b4');noce=mat('noce','european_walnut_veneer_05',1.2,'#ffcf9c');blu=mat('blu','blue_painted_planks',1.5,'#d2ecf6',sat=.85);blus=mat('blus',tinta='#17394f',ru=.42);te=mat('te',tinta='#f4f0e4',ru=.5);ott=mat('ott',tinta='#d9a54a',ru=.24,met=1.);fer=mat('fer',tinta='#2a2c2e',ru=.45,met=.8)
    scat((0,(Y0+Y1)/2,-.05),(X1-X0,Y1-Y0,.1),pav,sm=0);scat((X1+.05,(Y0+Y1)/2,H/2),(.1,Y1-Y0,H),bia,sm=0,ori=1);scat((X0-.05,(Y0+Y1)/2,H/2),(.1,Y1-Y0,H),bia,sm=0,ori=1);scat((0,Y0-.05,H/2),(X1-X0,.1,H),bia,sm=0,ori=1);scat((0,(Y0+Y1)/2,H+.05),(X1-X0,Y1-Y0,.1),sof,sm=0)
    x0,x1,z0,z1=FIN
    for a,b,c,d in((X0,x0,0,H),(x1,X1,0,H),(x0,x1,0,z0),(x0,x1,z1,H)):scat(((a+b)/2,Y1+.05,(c+d)/2),(b-a,.1,d-c),bia,sm=0,ori=1)
    for x in(x0+.022,(x0+x1)/2,x1-.022):scat((x,Y1+.045,(z0+z1)/2),(.044,.06,z1-z0),te)
    for z in(z0+.022,z0+(z1-z0)*.62,z1-.022):scat(((x0+x1)/2,Y1+.045,z),(x1-x0,.05,.040),te)
    for x in(x0-.045,x1+.045):scat((x,Y1-.014,(z0+z1)/2),(.09,.03,z1-z0+.16),te)
    scat(((x0+x1)/2,Y1-.014,z1+.045),(x1-x0+.26,.034,.10),te);scat(((x0+x1)/2,Y1-.075,z0-.02),(x1-x0+.24,.19,.036),pia,sm=.008)
    for x in np.linspace(X0+.5,X1-.5,5):scat((x,(Y0+Y1)/2,H-.075),(.13,Y1-Y0,.15),pia,sm=.01)
    for z in(.07,):[scat(((X0+X1)/2,Y1-.012,z),(X1-X0,.026,.14),te),scat((X1-.012,(Y0+Y1)/2,z),(.026,Y1-Y0,.14),te),scat((X0+.012,(Y0+Y1)/2,z),(.026,Y1-Y0,.14),te)]
    # banco: piano di rovere, fronte blu a specchi bianchi, cima di canapa e ancora
    scat((0,.70,1.0),(4.7,.78,.055),pia,sm=.016);scat((0,.42,.50),(4.5,.05,.94),blu,sm=.004,ori=1);scat((0,.98,.50),(4.5,.04,.94),pia,sm=.004,ori=1)
    for x in(-2.22,2.22):scat((x,.70,.50),(.06,.60,.94),blu,ori=1)
    for x in np.linspace(-2.22,2.22,6):scat((x,.385,.50),(.075,.03,.94),te,sm=.006,ori=1)
    for z in(.08,.925):scat((0,.385,z),(4.54,.034,.10),te)
    can=mat('can',tinta='#cfae74',ru=.95);X=np.linspace(-2.22,2.22,6)
    for a,b in zip(X,X[1:]):corda([(a+(b-a)*t,.352,.90-.11*math.sin(math.pi*t)) for t in np.linspace(0,1,9)],.015,can)
    for x in X:giro([(.0,0),(.030,0),(.026,.016),(.010,.026),(.010,.05),(.02,.055),(0,.06)],ott,(x,.372,.90),14,rot=(math.pi/2,0,0))
    # ancora di ottone nel riquadro di mezzo
    A=[(0,.17),(.012,.165),(.012,.105),(.06,.105),(.06,.085),(.012,.085),(.014,-.10),(.05,-.085),(.085,-.045),(.075,-.03),(.115,-.015),(.118,-.06),(.105,-.052),(.065,-.115),(0,-.15)];A=A+[(-x,y) for x,y in A[-2:0:-1]]
    piatto(A,.012,ott,(0,.392,.47),(math.pi/2,0,0),1.05);t=[(math.cos(a)*.026,.386,.47+.200+math.sin(a)*.026) for a in np.linspace(0,2*math.pi,18)];corda(t,.006,ott)
    # piedistallo tornito col filo d'ottone: qui sta il pezzo in vendita
    giro([(0,0),(.205,0),(.212,.006),(.212,.030),(.205,.040),(.196,.044),(0,.044)],noce,(PX,PY,BZ),56,t=3);giro([(.2125,.012),(.2150,.014),(.2150,.022),(.2125,.024)],ott,(PX,PY,BZ),56)
    # scaffali: a destra dietro il bottegaio, stretti a sinistra della finestra; schienale celeste
    for a,b in((-.22,3.45),(-3.45,-1.92)):
        scat(((a+b)/2,Y1-.010,1.31),(b-a,.02,1.56),blu,sm=0,ori=1)
        for z in(.54,1.04,1.54,2.08):scat(((a+b)/2,Y1-.17,z),(b-a+.03,.32,.032),pia,sm=.006)
        n=max(1,round((b-a)/1.22))
        for x in np.linspace(a,b,n+1):scat((x,Y1-.17,1.31),(.034,.32,1.60),te,ori=1,sm=.005)
        scat(((a+b)/2,Y1-.16,.29),(b-a,.30,.46),blu,sm=.004,ori=1)
        for x in np.linspace(a,b,2*n+1)[:-1]+ (b-a)/(4*n):scat((x,Y1-.318,.29),((b-a)/(2*n)-.05,.016,.38),te,sm=.005,ori=1);giro([(0,0),(.012,0),(.016,.012),(0,.02)],ott,(x+.0,Y1-.326,.40),10,rot=(math.pi/2,0,0))
    # insegna appesa
    piatto([(x,y) for x,y in((-.98,-.13),(-.90,-.155),(.90,-.155),(.98,-.13),(.98,.13),(.90,.155),(-.90,.155),(-.98,.13))],.03,blus,(.30,1.12,2.42),(math.pi/2,0,0));scritta('BOTTEGA DEL PORTO',(.30,1.088,2.415),.165,ott)
    for x in(-.80,.84):corda([(x+.28,1.105,2.59),(x+.28,1.105,H-.02)],.006,can)
    for y,s in((.122,1),(-.122,-1)):corda([(-.58,1.086,2.42+y),(1.18,1.086,2.42+y)],.0035,ott)
    m=mat('fuori',em=('#cfe6f5',1.2));scat((-1.07,Y1+.9,1.7),(3.4,.01,2.4),m,sm=0);FU=bpy.context.collection.objects[-1];FU.name='fuori'
    return FU,ott,pia,noce,te,fer
def merce(ott,pia,noce,te,fer):
    Z=[.556,1.056,1.556,2.096];ys=Y1-.17;R=random.uniform;can=mat('can',tinta='#cfae74',ru=.95)
    cor=[can,mat('cor2',tinta='#2c6f9e',ru=.8),mat('cor3',tinta='#c4472a',ru=.8),mat('cor4',tinta='#efe9d8',ru=.85)];sto=[mat('sto%d'%i,'rough_linen',.35,h) for i,h in enumerate(('#ffc21a','#23425e','#c23a26','#f0ead8','#5c8a7a'))]
    def rotolo(p,r,m,giri=5,sp=.018,rot=(0,0,0)):
        P=[(math.cos(a)*(r+.006*math.sin(a*2.3)),math.sin(a)*(r+.006*math.cos(a*1.7)),i*sp*2/28*1.02) for i,a in enumerate(np.arange(0,giri*2*math.pi,2*math.pi/28))];o=corda(P,sp,m);o.location=p;o.rotation_euler=rot;return o
    def pila(x,z,l,y=ys):  # cerate e maglie piegate
        for i,k in enumerate(l):scat((x+R(-.008,.008),y+R(-.008,.008),z+.026+i*.050),(.30+R(-.01,.01),.235,.050),sto[k],rot=(0,0,R(-.05,.05)),sm=.022)
    ve=mat('ve',tinta='#8fc4b0',ru=.05);N=ve.node_tree.nodes['Principled BSDF'];N.inputs['Transmission Weight'].default_value=.0;vb=mat('vb',tinta='#4f8fb8',ru=.05);va=mat('va',tinta='#d59a45',ru=.05)
    def boccia(p,r,m):  # galleggiante di vetro nella sua rete
        giro([(0,-r),*[(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(.15,math.pi-.15,14)],(0,r)],m,p,26)
        for k in range(5):a=k*math.pi/5;corda([(p[0]+math.cos(a)*math.sin(t)*r*1.03,p[1]+math.sin(a)*math.sin(t)*r*1.03,p[2]-math.cos(t)*r*1.03) for t in np.linspace(0,2*math.pi,17)],.0028,can,5)
        for f in(-.45,.1,.6):q=r*1.03*math.sqrt(1-f*f);corda([(p[0]+q*math.cos(t),p[1]+q*math.sin(t),p[2]+f*r*1.03) for t in np.linspace(0,2*math.pi,17)],.0028,can,5)
    M=modello;v=lambda k:-.22+k*3.67/3
    # campata dietro il bottegaio (x -.2..1.0): il meglio, ben distanziato
    M('dutch_ship_large_01',(.46,ys+.0,Z[3]),rz=0,tri=16000,alt=.42)
    M('vintage_oil_lamp',(-.05,ys,Z[2]),tri=3500,alt=.33);M('mantel_clock_01',(.30,ys,Z[2]),tri=3500,alt=.27);M('seadogs_compass',(.86,ys-.04,Z[2]),rz=.5,tri=5000,alt=.12)
    M('book_encyclopedia_set_01',(.10,ys,Z[1]),rz=0,tri=3500,alt=.25);M('wicker_basket_01',(.72,ys,Z[1]),tri=4500,alt=.13)
    pila(.02,Z[0],[1,3,1,0]);pila(.42,Z[0],[0,0,0]);pila(.80,Z[0],[2,3,1])
    # campata 2
    x=v(1);rotolo((x+.22,ys,Z[1]),.13,cor[1],5,.017);M('metal_toolbox',(x+.64,ys,Z[1]),rz=.1,tri=3500,alt=.17);M('plastic_thermos',(x+1.02,ys,Z[1]),tri=2500,alt=.29)
    M('bronze_shark_statue',(x+.34,ys,Z[2]),rz=.25,tri=5000,alt=.21);M('wooden_lantern_01',(x+.90,ys,Z[2]),tri=3500,alt=.38);boccia((x+.62,ys-.02,Z[2]+.082),.08,vb)
    pila(x+.20,Z[0],[4,4,3]);M('wooden_crate_01',(x+.72,ys,Z[0]),rz=.05,tri=1200,alt=.29);boccia((x+.62,ys-.02,Z[0]+.27),.07,ve)
    rotolo((x+.25,ys,Z[3]),.15,cor[0],6,.020);rotolo((x+.68,ys,Z[3]),.14,cor[3],4,.018);rotolo((x+1.05,ys,Z[3]),.13,cor[2],5,.017)
    x=v(2);M('russian_food_cans_01',(x+.30,ys,Z[1]),tri=3000,alt=.14);M('jug_01',(x+.80,ys,Z[1]),tri=2500,alt=.26);M('brass_vase_02',(x+.30,ys,Z[2]),tri=2500,alt=.28);M('binoculars',(x+.78,ys,Z[2]),rz=.6,tri=3500,alt=.12);M('wicker_basket_02',(x+.40,ys,Z[0]),tri=3500,alt=.25);rotolo((x+.95,ys,Z[0]),.13,cor[1],5,.018);M('vintage_suitcase',(x+.62,ys,Z[3]),rz=.0,tri=2500,alt=.24)
    # scaffale a sinistra della finestra
    x=-3.45;M('wine_bottles_01',(x+.32,ys,Z[1]),tri=3000,alt=.30);M('brass_pot_01',(x+.90,ys,Z[1]),tri=3000,alt=.22);M('lambis_shell',(x+.36,ys,Z[2]),rz=.4,tri=3500,alt=.15);M('vintage_oil_lamp',(x+.95,ys,Z[2]),tri=3500,alt=.33);pila(x+.30,Z[0],[0,1,2]);M('oil_tin',(x+.80,ys,Z[0]),tri=1500,alt=.26);M('oil_tin',(x+1.12,ys,Z[0]),rz=.5,tri=1500,alt=.22);rotolo((x+.40,ys,Z[3]),.15,cor[1],6,.020);rotolo((x+1.0,ys,Z[3]),.14,cor[0],5,.019)
    # davanzale e finestra
    M('potted_plant_04',(-1.52,Y1-.09,FIN[2]),tri=5000,alt=.24);boccia((-.62,Y1-.085,FIN[2]+.066),.066,va);boccia((-.79,Y1-.08,FIN[2]+.050),.050,ve)
    # banco: cassa a destra, campanello, taccuino, cima, barattolo di esche
    M('CashRegister_01',(1.36,.78,BZ),rz=-.30,tri=9000,alt=.42);M('binder_notebook',(.86,.60,BZ),rz=.35,tri=1500)
    giro([(.0,0),(.045,0),(.045,.01),(.02,.014),(.036,.022),(.030,.040),(.012,.052),(.004,.056),(.006,.066),(0,.07)],ott,(.98,.47,BZ),26)
    rotolo((-1.12,.72,BZ),.115,cor[0],4,.012);M('vintage_binocular',(-.86,.84,BZ),rz=.5,tri=4000,alt=.09)
    M('wicker_basket_01',(-1.55,.72,BZ),tri=4500,alt=.12)
    for i in range(11):a=i*2.2;giro([(0,-.035),(.018,-.028),(.026,0),(.018,.028),(0,.035)],[cor[2],cor[3],sto[0]][i%3],(-1.55+.075*math.cos(a)*(.4+.6*(i%3)/2),.72+.075*math.sin(a)*(.4+.6*(i%3)/2),BZ+.11+.016*(i%2)),14,rot=(R(-1,1),R(-1,1),0))
    # rete coi galleggianti di vetro che scende dalle travi, luci a filo
    for k,(xa,xb,y,z,f) in enumerate(((-3.4,-1.2,.10,2.76,.42),(1.35,3.4,.10,2.76,.36))):
        n,mm=26,7;P=[[(xa+(xb-xa)*t,y+.05*math.sin(t*7+j)+.03*j,z-4*f*t*(1-t)*(.55+.45*j/mm)-j*.018) for t in np.linspace(0,1,n)] for j in range(mm+1)]
        for j in range(mm+1):corda(P[j],.0035 if j not in(0,mm) else .008,can,5)
        for i in range(0,n,1):corda([P[j][i] for j in range(mm+1)],.0025,can,4)
        for i,(t,r,m) in enumerate(((.24,.075,ve),(.40,.095,vb),(.58,.070,va),(.75,.085,ve))):q=P[mm][int(t*(n-1))];boccia((q[0],q[1],q[2]-r-.01),r,m)
    bu=mat('bu',em=('#ffd9a0',30.));bu2=mat('bu2',em=('#ffdca8',18.));lam=mat('lam',tinta='#1d5a66',ru=.28,met=.2)
    for x,y,z in((PX-.55,.42,2.16),(1.62,.42,2.16),(-2.7,.2,2.2),(2.9,.2,2.2)):
        giro([(.012,.52),(.012,.16),(.035,.14),(.05,.08),(.17,-.01),(.176,-.02),(.166,-.018),(.045,.07),(.0,.075)],lam,(x,y,z),32);giro([(.171,-.022),(.178,-.018),(.178,-.010),(.171,-.008)],ott,(x,y,z),32);giro([(0,-.035),(.022,-.028),(.033,0),(.026,.03),(.0,.05)],bu,(x,y,z+.005),16);corda([(x,y,z+.5),(x,y,H-.02)],.006,fer);sfuso((x,y,z-.06),'#ffdcb0',70,.06)
    for s in range(3):
        xa,xb=-3.4+s*2.27,-3.4+(s+1)*2.27;P=[(xa+(xb-xa)*t,1.62,2.80-.14*4*t*(1-t)) for t in np.linspace(0,1,13)];corda(P,.004,fer,5)
        for p in P[1:-1:2]:giro([(0,-.032),(.012,-.026),(.018,-.008),(.010,.010),(.008,.022),(0,.024)],bu2,(p[0],p[1],p[2]-.026),12)
    # parete destra: angolo delle cerate con specchio, remi, salvagente; a sinistra canne in rastrelliera
    M('ornate_mirror_01',(X1-.05,-.62,.62),rz=-math.pi/2,tri=5000,alt=1.30);M('lifebuoy',(X1-.09,.72,1.62),rz=-math.pi/2,tri=2500)
    for y,a in((.10,.05),(.26,.10)):corda([(X1-.42+a,y,.02),(X1-.08,y,2.35)],.021,pia);scat((X1-.40+a,y,.26),(.16,.025,.55),pia,rot=(0,.13,0))
    scat((X1-.02,-1.75,1.92),(.03,1.0,.11),pia)
    for i,y in enumerate((-1.42,-1.75,-2.08)):scat((X1-.07,y,1.90),(.10,.028,.028),ott);(M('fishermans_hat',(X1-.16,y,1.78),rz=-1.5,ry=-1.2,tri=2500) if i==1 else rotolo((X1-.11,y,1.74),.14,cor[1 if i else 2],4,.014,(0,math.pi/2,0)))
    M('rubber_boots',(X1-.42,-1.35,0),rz=-1.9,tri=3500);M('treasure_chest',(3.15,.40,0),rz=-1.45,tri=6000,alt=.50);M('wine_barrel_01',(3.12,1.20,0),rz=.3,tri=3000,alt=.80);M('ocean_buoy',(X0+.6,-1.4,0),rz=.6,tri=3000,alt=.85);M('wine_barrel_01',(X0+.55,1.2,0),rz=.4,tri=3000,alt=.90);M('wooden_crate_01',(X0+.6,.35,0),rz=.2,tri=1200,alt=.38);M('wooden_stool_01',(1.9,-1.4,0),rz=.5,tri=2500)
    su=mat('su',tinta='#c39a68',ru=.8);C=[mat('ca%d'%i,tinta=h,ru=.25) for i,h in enumerate(('#a3201a','#1b57a8','#15181d','#1c7a4a','#d9a02a'))]
    for z in(.75,1.75):scat((X0+.045,-.35,z),(.07,1.5,.07),pia)
    for i in range(8):y=-.98+i*.18;corda([(X0+.10,y,.10),(X0+.10,y,.95)],.014,su);corda([(X0+.10,y,.95),(X0+.10,y,2.62)],.0055,C[i%5]);giro([(0,0),(.022,0),(.026,.02),(.022,.04),(0,.04)],fer,(X0+.135,y,.78),12,rot=(0,math.pi/2,0))
    for i in range(6):a=i*1.05;x,y=3.12+.11*math.cos(a),1.20+.11*math.sin(a);dx,dy=.17*math.cos(a+.3),.12*math.sin(a+.3);corda([(x,y,.12),(x+dx*.35,y+dy*.35,.95)],.013,su);corda([(x+dx*.35,y+dy*.35,.95),(x+dx,y+dy,2.35)],.0052,C[i%5])
def luci():
    a=bpy.data.lights.new('fin','AREA');a.energy=95;a.size=1.25;a.color=(.86,.94,1);o=bpy.data.objects.new('fin',a);bpy.context.collection.objects.link(o);o.location=((FIN[0]+FIN[1])/2,Y1-.02,(FIN[2]+FIN[3])/2);o.rotation_euler=(-math.pi/2,0,0)
    # il giorno entra anche dalla vetrina alle spalle di chi guarda: luce larga e morbida su banco e scaffali
    a=bpy.data.lights.new('vet','AREA');a.energy=250;a.size=3.6;a.color=(1,.975,.94);o=bpy.data.objects.new('vet',a);bpy.context.collection.objects.link(o);o.location=(-1.2,Y0+.15,2.0);o.rotation_euler=Vector((.35,1,-.22)).to_track_quat('-Z','Y').to_euler()
    s=bpy.data.lights.new('sole','SUN');s.energy=0;o=bpy.data.objects.new('sole',s);bpy.context.collection.objects.link(o)
    l=bpy.data.lights.new('fa','SPOT');l.energy=120;l.spot_size=math.radians(42);l.spot_blend=.7;l.color=(1,.90,.74);l.shadow_soft_size=.05;o=bpy.data.objects.new('fa',l);bpy.context.collection.objects.link(o);o.location=(PX,-.35,2.75);o.rotation_euler=(Vector((PX,PY,1.05))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
W.node_tree.nodes['Background'].inputs[0].default_value=(.80,.86,.92,1);W.node_tree.nodes['Background'].inputs[1].default_value=.8
