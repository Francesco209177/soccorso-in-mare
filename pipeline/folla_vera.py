"""La gente del porto vista da vicino: dai pezzi di umani.py (CARTELLA/NOME_parti.npz) a una maglia leggera sullo scheletro della folla e un solo foglio.
bpy folla_vera.py CARTELLA NOME...   -> gente/NOME.json e gente/NOME.webp nella cartella del gioco"""
import sys,os,json,base64,zlib,numpy as np;from PIL import Image,ImageFilter,ImageDraw
QUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,QUI);CA=sys.argv[1];D=os.environ.get('MH','/usr/share/makehuman/data')+'/'
import bpy,bmesh;from mathutils import kdtree
M='macrodetails/';due=lambda k,w:{f'{k.replace("/","/l-",1)}':w,f'{k.replace("/","/r-",1)}':w};GENTE={}
for f in('umani_gente.py','umani_folla.py'):exec(compile(open(QUI+'/'+f).read(),f,'exec'))
VITA=json.load(open(QUI+'/../vita.json'));PERS=json.load(open(QUI+'/../persone.json'));O55=PERS['ossa'];O23=VITA['ossa'];I23={b:i for i,b in enumerate(O23)};PADRI=VITA['padri']
KI=dict(pelle=0,occhi=1,capelli=2,sopracciglia=2,barba=3,berretto=4,fedora=5,scarpe=9,grembiule=10,lacci=10,tasca=10)
FIGLIO=dict(bacino='vita',vita='torace',torace='collo',collo='testa');[FIGLIO.update({a+q:b+q}) for q in'SD' for a,b in(('cla','bra'),('bra','ava'),('ava','man'),('man','dit'),('cos','gam'),('gam','pie'),('pie','pun'))]
nor=lambda v:v/max(np.linalg.norm(v),1e-9);ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ruota(a,b):
    a,b=nor(a),nor(b);v=np.cross(a,b);c=a@b;k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+k+k@k/(1+c)
def pacco(a):
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d=np.diff(a,axis=0,prepend=0);v=np.where(d>=0,d*2,-d*2-1);b=1
    while v.max()>=256**b:b+=1
    s=b''.join(((v[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def salda(V):q,inv=np.unique(np.round(V,5),axis=0,return_inverse=True);return q,inv.ravel()
def isole(n,T):  # componenti di una maglia
    p=np.arange(n)
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for t in T:
        a=f(t[0])
        for b in t[1:]:p[f(b)]=a
    return np.array([f(i) for i in range(n)])
def spacco(o,f=1.):  # il contrario di pacco
    B=np.frombuffer(zlib.decompress(base64.b64decode(o['d']),-15),np.uint8);n,c,b=o['n'],o['c'],o['b'];v=np.zeros((n,c),np.int64)
    for k in range(c):
        z=np.zeros(n,np.int64)
        for q in range(b):z|=B[(q*c+k)*n:(q*c+k+1)*n].astype(np.int64)<<(8*q)
        v[:,k]=np.cumsum(np.where(z&1,-(z>>1)-1,z>>1))
    return v*f
TRONCO=('bacino','vita','torace','collo','testa')
def mezzeria(V,ok,ys):  # meta' fra pancia e schiena alle altezze date
    r=[]
    for y,dy,x in ys:q=V[ok&(np.abs(V[:,1]-y)<dy)&(np.abs(V[:,0])<x)][:,2];r.append((q.min()+q.max())/2)
    return r
def vecchio_centro(S):  # dove sta il corpo della figura di prima attorno alle sue ossa
    f=VITA['fig']['uomo' if S=='M' else 'donna'];P=spacco(f['p'],1/65535)*(np.array(f['hi'])-f['lo'])+f['lo'];b=spacco(f['b']);w=spacco(f['w']);t=(np.isin(b,[I23[x] for x in TRONCO])*w).sum(1)>128;k=spacco(f['c'])[:,3];j=dict(zip(O23,VITA['moti'][S]['j']));return mezzeria(P,t&(k!=2)&(k!=4),[(j[x][1]+(.09 if x=='testa' else 0),.035,.10) for x in TRONCO])
SU=lambda V:np.c_[V[:,0],-V[:,2],V[:,1]];GI=lambda V:np.c_[V[:,0],V[:,2],-V[:,1]]
def riduci(V,T,U,quanti,V0=None,cuci=0):  # saldata per posizione, uv sugli spigoli; cuci: distanza a cui due orli di pezzi diversi diventano uno
    V0=V if V0 is None else V0;_,inv=salda(np.round(V0,4))
    if cuci:
        F=inv[T];E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);e,c=np.unique(E,axis=0,return_counts=True);bo=np.unique(e[c==1]);L=isole(inv.max()+1,F);p0=np.zeros((inv.max()+1,3));p0[inv]=V0;kd=kdtree.KDTree(len(bo));[kd.insert(p0[b],i) for i,b in enumerate(bo)];kd.balance();m=np.arange(inv.max()+1);n=0
        for b in bo:
            for _,i,d in kd.find_n(p0[b],6):
                a=bo[i]
                if L[a]!=L[b] and d<cuci and m[a]==a and m[b]==b and a<b:m[b]=a;n+=1;break
        inv=m[inv];print('  orli uniti',n,'su',len(bo),flush=True)
    q=np.zeros((inv.max()+1,3));q[inv]=V;F=inv[T];ok=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);F,T_=F[ok],T[ok];s_=np.sort(F,1);_,ui=np.unique(s_,axis=0,return_index=True);ui.sort();F,T_=F[ui],T_[ui]
    if len(F)<=quanti*1.05:P,FF,UU=q,F,U[T_]
    else:
        me=bpy.data.meshes.new('r');me.from_pydata(SU(q).tolist(),[],F.tolist());l=me.uv_layers.new(name='uv');l.data.foreach_set('uv',U[T_].reshape(-1,2).astype('f4').ravel());o=bpy.data.objects.new('r',me);bpy.context.scene.collection.objects.link(o)
        m=o.modifiers.new('d','DECIMATE');m.ratio=quanti/len(F);m.use_collapse_triangulate=True
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());x=e.to_mesh();x.calc_loop_triangles();P=np.empty(len(x.vertices)*3,'f4');x.vertices.foreach_get('co',P);P=GI(P.reshape(-1,3));n=len(x.loop_triangles);FF=np.empty(n*3,'i4');x.loop_triangles.foreach_get('vertices',FF);LL=np.empty(n*3,'i4');x.loop_triangles.foreach_get('loops',LL);UV=np.empty(len(x.loops)*2,'f4');x.uv_layers[0].data.foreach_get('uv',UV);FF=FF.reshape(-1,3);UU=UV.reshape(-1,2)[LL].reshape(-1,3,2);bpy.data.objects.remove(o)
    # un vertice per ogni coppia posizione e uv
    K=np.c_[FF.ravel(),np.round(UU.reshape(-1,2)*8192).astype(int)];k,ix=np.unique(K,axis=0,return_inverse=True);return P[k[:,0]],ix.reshape(-1,3),k[:,1:]/8192.,k[:,0],P,FF
def normali(P,F):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P,dtype=float);[np.add.at(N,F[:,i],n) for i in range(3)];return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
ap=lambda f:Image.open(D+f)
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);srg=lambda l:np.where(l<=.0031308,l*12.92,1.055*np.maximum(l,1e-6)**(1/2.4)-.055)
sfo=lambda a,r:np.asarray(Image.fromarray(np.clip(a*255,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype('f4')/255
ridim=lambda a,w,h:np.stack([np.asarray(Image.fromarray((np.clip(a[...,i],0,1)*255).astype('u1')).resize((w,h),Image.LANCZOS)).astype('f4')/255 for i in range(a.shape[2])],2)
def maschera(L,T,U):  # texel coperti da questi triangoli
    m=Image.new('L',(L,L),0);d=ImageDraw.Draw(m);[d.polygon([(float(U[i,0])*L,float(1-U[i,1])*L) for i in t],fill=255) for t in T];return np.asarray(m.filter(ImageFilter.MaxFilter(5))).astype('f4')/255
def fai(nome):
    C=GENTE[nome];z=np.load(f'{CA}/{nome}_parti.npz');gi={k:np.array(v) for k,v in json.loads(str(z['gi'])).items()};S=C['s'];Jd={b:np.array(j) for b,j in zip(O23,VITA['moti'][S]['j'])};parti=[str(x) for x in z['nomi'] if str(x) not in('ciglia','denti','lenti')];vesti=[v.split('/')[-1] for v in C['vesti']];sc=[p for p in parti if p.startswith('shoes')]
    # ── pesi e giunti
    MA=np.zeros((len(O55),len(O23)))
    for i,b in enumerate(O55):c='dit'+b[-1] if b[:3] in('ind','med','anu','mig','fal') else 'man'+b[-1] if b[:3]=='pol' else b;MA[i,I23[c]]=1
    Js={b:gi[b] for b in O23 if b in gi}
    if sc:
        P=z[sc[0]+'/V']
        for q,s in(('S',1),('D',-1)):p=P[P[:,0]*s>0];a,b=p[:,2].min(),p[:,2].max();h=a+.70*(b-a);Js['pun'+q]=np.array([p[abs(p[:,2]-h)<.02][:,0].mean(),.028,h])
    # il busto si allinea sul corpo, non sulle vertebre: le due ossature le tengono a profondita' diverse
    Vt=np.concatenate([z[p+'/V'] for p in parti if p=='pelle' or p in vesti and p not in sc]);Wt=[]
    for p in parti:
        if p=='pelle' or p in vesti and p not in sc:w_=np.zeros((len(z[p+'/V']),len(O55)));np.put_along_axis(w_,z[p+'/B'].astype(int),z[p+'/W'],1);Wt.append((w_@MA)[:,[I23[x] for x in TRONCO]].sum(1))
    zs=mezzeria(Vt,np.concatenate(Wt)>.5,[(Js[x][1]+(.09 if x=='testa' else 0),.035,.10) for x in TRONCO]);zd=vecchio_centro(S);Js={k:v.copy() for k,v in Js.items()};Jv=dict(Jd);Jd=dict(Jd)
    for x,a,b in zip(TRONCO,zs,zd):Js[x][2]=a;Jd[x]=np.array([Jd[x][0],Jd[x][1],b])
    print('  busto',np.round(np.array(zs)-[gi[x][2] for x in TRONCO],3),np.round(np.array(zd)-[Jv[x][2] for x in TRONCO],3))
    TR={}
    for b in O23:
        c=FIGLIO.get(b)
        if c:s,d=Js[c]-Js[b],Jd[c]-Jd[b];e=nor(s);R=ruota(s,d);TR[b]=R@(np.eye(3)+(np.clip(np.linalg.norm(d)/np.linalg.norm(s),.6,1.6)-1)*np.outer(e,e))
        elif b[:3]=='dit':TR[b]=ruota(Js[b]-Js['man'+b[-1]],Jd[b]-Jd['man'+b[-1]])
        else:TR[b]=np.eye(3)
    TR['collo']=np.eye(3)*1.+(TR['collo']-np.eye(3))*.6
    def conforma(V,W):
        O=np.zeros_like(V)
        for i,b in enumerate(O23):
            if W[:,i].any():O+=W[:,i:i+1]*((V-Js[b])@TR[b].T+Jd[b])
        return O
    pezzi=[];xs={}
    for p in parti:
        V,T,U,ao=z[p+'/V'],z[p+'/T'],z[p+'/U'],z[p+'/ao'];W=np.zeros((len(V),len(O55)));np.put_along_axis(W,z[p+'/B'].astype(int),z[p+'/W'],1);w=W@MA
        for q in'SD':  # punta del piede
            i,j=I23['pie'+q],I23['pun'+q];t=(V[:,2]-Js['pie'+q][2])/(Js['pun'+q][2]-Js['pie'+q][2]);k=ss(.55,1.25,t);w[:,j]=w[:,i]*k;w[:,i]*=1-k
        w/=np.maximum(w.sum(1,keepdims=True),1e-9)
        if p=='female_elegantsuit01':  # la gonna segue il bacino e, scendendo, tutte e due le gambe insieme; e si apre un poco verso l'orlo
            Y=conforma(V,w)[:,1];t=np.clip((.94-Y)/.40,0,1);t=t*(np.abs(V[:,0])<.36);k=ss(0,.35,t);sx=ss(-.15,.15,V[:,0]);n=np.zeros_like(w);n[:,I23['bacino']]=1-.62*k;n[:,I23['cosS']]=.62*k*sx;n[:,I23['cosD']]=.62*k*(1-sx);w=np.where((t>0)[:,None],w*(1-k[:,None])+n*k[:,None],w);X=conforma(V,w);cz=np.median(X[t>.3][:,2]) if (t>.3).any() else 0;f=1+.20*t[:,None]*np.array([.75,0,1.]);X=(X-[0,0,cz])*f+[0,0,cz]
        else:X=conforma(V,w)
        if p=='pelle' and 'female_elegantsuit01' in vesti:  # le cosce restano dentro la gonna
            for q in'SD':
                a_,b_=Jd['cos'+q],Jd['gam'+q];h=np.clip((a_[1]-X[:,1])/(a_[1]-b_[1]),0,1);c_=a_+(b_-a_)*h[:,None];g=(w[:,I23['cos'+q]]>.5)[:,None]*(.16*(1-ss(.75,1.0,h)))[:,None];X=X+(c_-X)*g*[1,0,1]
        if p=='occhi':  # solo il globo con l'iride, senza la cornea trasparente
            q,inv=salda(V);L=isole(len(q),inv[T])[inv];best={}
            for l in np.unique(L):
                g=np.where(L==l)[0];lato=V[g,0].mean()>0;r=(V[g]-V[g].mean(0));best.setdefault(lato,[]).append((np.linalg.norm(r,axis=1).mean(),l,len(g)))
            tieni=[min([x for x in v if x[2]>60] or v)[1] for v in best.values()];ok=np.isin(L[T[:,0]],tieni);T=T[ok]
        if p in vesti and p not in sc:  # sopra, sotto, giacca
            q,inv=salda(V);L=isole(len(q),inv[T])[inv];k=np.full(len(V),6)
            if p=='male_worksuit01':k[:]=8
            else:
                R=[(l,X[L==l]) for l in np.unique(L)];alt=[(l,x) for l,x in R if x[:,1].max()>1.18 and len(x)>25]
                for l,x in R:
                    a=x[:,1].max()>1.18 if len(x)>25 else x[:,1].mean()>1.02
                    k[L==l]=6 if a else 8
                    if len(x)>25 and x[:,1].max()>1.18 and x[:,1].min()<.55 and C['tipo'] not in('abito','bimba'):k[(L==l)&(X[:,1]<.985)&(w[:,[I23[b] for b in('avaS','avaD','manS','manD','braS','braD')]].sum(1)<.3)]=8  # camicia e calzoni cuciti insieme: si dividono alla cintura
                if p=='male_casualsuit05' and len(alt)>1:g=max(alt,key=lambda e:np.ptp(e[1][:,0]))[0];k[L==g]=7;[k.__setitem__(L==l,7) for l,x in R if len(x)<=25 and x[:,1].mean()>1.02 and abs(x[:,0]).mean()>.045]
                if C['tipo']=='nonna':k[k==6]=7
                if C['tipo'] in('abito','bimba'):k[k==8]=6
        else:k=np.full(len(V),KI.get('scarpe' if p in sc else p,9 if p in sc else 6))
        xs[p]=(X,T,U,ao,w,k)
    if 1:
        X,T,U,ao,w,k=xs['pelle'];N=normali(X,T);_,iv=salda(np.round(X,4));NM=np.zeros((iv.max()+1,3));np.add.at(NM,iv,N);N=NM[iv];N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9);S_=np.concatenate([xs[p][0][np.unique(xs[p][1])] for p in xs if p in vesti]);kd=kdtree.KDTree(len(S_));[kd.insert(x,i) for i,x in enumerate(S_.tolist())];kd.balance();d=np.array([kd.find(x)[2] for x in X.tolist()]);fu=w[:,[I23[b] for b in('testa','manS','manD','ditS','ditD')]].sum(1);X=X-N*(.011*np.clip((.030-d)/.018,0,1)*(fu<.3))[:,None];xs['pelle']=(X,T,U,ao,w,k)
    # ── foglio 1024: (x,y,l,h) in pixel
    A=np.zeros((1024,1024,4),'f4');A[...,:3]=.5;A[...,3]=1;UV={};L0=1024
    def posto(n,im,x,y,l,h,u0=0,v0=0,du=1,dv=1):A[y:y+h,x:x+l,:im.shape[2]]=ridim(im,l,h);UV[n]=((x+.5)/1024,1-(y+h-.5)/1024,(l-1)/1024,(h-1)/1024,u0,v0,du,dv)
    neu=lambda v:np.repeat(srg(np.clip(v,0,2)*.5)[...,None],3,2)
    def stoffa(p,l):
        f=f'clothes/{p}/{p}';di=lin(np.asarray(ap(f+'_diffuse.png').convert('RGB').resize((L0,L0))).astype('f4')/255)@np.array([.3,.59,.11]);aof=D+f+'_ao.png';ao=np.asarray(Image.open(aof).convert('L').resize((L0,L0))).astype('f4')/255 if os.path.exists(aof) else np.ones((L0,L0),'f4');no=np.asarray(ap(f+'_normal.png').convert('RGB').resize((L0,L0))).astype('f4')/255 if os.path.exists(D+f+'_normal.png') else np.zeros((L0,L0,3),'f4')+.5
        X,T,U,_,_,k=xs[p];ku=k[T[:,0]];liscia=np.clip(.40+.66*ao**1.15,0,1.2)*(1+.95*(no[...,1]-.5)+.35*(no[...,0]-.5));v=liscia.copy()
        for q in np.unique(ku):
            m=maschera(L0,T[ku==q],U)
            if q==8 or q==7 or p=='male_worksuit01':
                me=np.median(di[m>.5]);r=np.clip(di/max(me,1e-3),.08,2.4)**(.55 if q!=7 else .7)*(.55+.45*ao)*(1+.5*(no[...,1]-.5))*1.05;v=v*(1-m)+r*m
        return neu(v)
    gr=[v for v in vesti if v not in sc];su=gr[-1] if len(gr)>1 else gr[0];posto(su,stoffa(su,576),0,0,576,576)
    if len(gr)>1:posto(gr[0],stoffa(gr[0],224),320,736,224,224)
    pe=ap(f'skins/textures/{C["pelle"]}.png').convert('RGB');a=np.asarray(pe.resize((2048,2048),Image.LANCZOS)).astype('f4')/255;lu=(a@np.array([.3,.59,.11],'f4'))[...,None];a=np.clip((lu+(a-lu)*C['satp'])*np.array(C['tpel'],'f4'),0,1)
    # si tiene solo la pelle che si vede (viso, collo, braccia, gambe nude): il resto del foglio diventa tinta unita
    X,T,U,_,w,_=xs['pelle'];ma=np.asarray(Image.fromarray((maschera(1024,T,np.clip(U,0,1))*255).astype('u1')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2)).resize((2048,2048))).astype('f4')[...,None]/255;a=a*ma+(a*ma).sum((0,1))/ma.sum()*(1-ma)
    te=(w[:,I23['testa']]+w[:,I23['collo']]>.5);ut=U[te];te&=(U[:,0]>.55);bx=[max(0,U[te][:,0].min()-.004),max(0,U[te][:,1].min()-.004),min(1,U[te][:,0].max()+.004),min(1,U[te][:,1].max()+.004)];y0,y1,x0,x1=[int(round(v*2048)) for v in(1-bx[3],1-bx[1],bx[0],bx[2])]
    # cuoio capelluto del colore dei capelli: la calotta della foto e' gia' scura, si schiarisce appena
    posto('viso',a[y0:y1,x0:x1],576,0,448,640,bx[0],bx[1],bx[2]-bx[0],bx[3]-bx[1]);posto('pelle',a,0,896,128,128)
    if sc:
        im=np.asarray(ap(f'clothes/{sc[0]}/{sc[0]}_diffuse.png').convert('RGB').resize((512,512))).astype('f4')/255;l=lin(im)@np.array([.3,.59,.11]);posto(sc[0],neu(np.clip(l/np.median(l[l>.004]),.1,1.9)**.7),320,576,160,160)
    e=np.asarray(ap(f'eyes/materials/{C["iride"]}_eye.png').convert('RGB').resize((256,256))).astype('f4')/255;posto('occhi',e,128,896,96,96)
    def pelo(n,im,x,y,l,h):
        g=np.asarray(im.convert('RGBA')).astype('f4')/255;al=g[...,3];v=lin(g[...,:3])@np.array([.3,.59,.11]);me=np.median(v[al>.5]) if (al>.5).any() else .2;v=np.clip(v/max(me,1e-3),.15,2.4)**.8
        if n=='barba':al=np.clip(sfo(al,3)*2.1,0,1)
        q=v*al;r=v.copy()
        for s in(3,9,30):b=sfo(np.clip(q/2.4,0,1),s)*2.4;m=sfo(al,s);r=np.where(al>.35,r,np.where(m>.01,b/np.maximum(m,.01),r))
        posto(n,np.dstack([neu(r),al]),x,y,l,h)
    if C['capelli']:d_=os.path.dirname(D+C['capelli']);pelo('capelli',Image.open(d_+'/'+[x for x in os.listdir(d_) if x.endswith('_diffuse.png')][0]),0,576,320,320)
    s=ap(C['ciglia']+'.png');pelo('sopracciglia',Image.merge('RGBA',[*Image.new('RGB',s.size,(120,120,120)).split(),s.convert('RGBA').split()[3].point(lambda v:min(255,int((v/255)**.6*300)))]),224,960,128,64)
    if 'barba' in xs:pelo('barba',Image.open(f'{CA}/{nome}_ciocche.png'),576,640,192,192)
    if 'berretto' in xs:
        y,x=np.mgrid[0:256,0:256].astype('f4');c_=np.abs(((x*40/256)%1)-.5)*2;t=1-y/256;posto('berretto',neu((.62+.55*np.clip(1-c_**2,0,1))*(1-.42*np.exp(-((t-.27)/.02)**2))),768,640,128,128)
    if 'fedora' in xs:im=np.asarray(ap('clothes/fedora01/materials/fedora_texture.png').convert('RGB').resize((512,512))).astype('f4')/255;l=lin(im)@np.array([.3,.59,.11]);posto('fedora',neu(np.clip(l/np.median(l),.2,1.9)**.8),768,768,192,192)
    if 'grembiule' in xs:
        r=np.random.default_rng(3).random((256,256)).astype('f4');posto('grembiule',neu(1+(sfo(r,1.2)-.5)*.5+(sfo(r,9)-.5)*2.2),576,832,128,128);UV['lacci']=UV['tasca']=UV['grembiule']
    # ── maglia
    OUT={k:[] for k in('P','N','T','C','B','W')};IX=[];o=0;con={};bk=None
    if 'barba' in xs:Bv=xs['barba'][0];bk=kdtree.KDTree(len(Bv));[bk.insert(x,i) for i,x in enumerate(Bv.tolist())];bk.balance()
    lim=dict(pelle=4300,capelli=1700,barba=9e9,berretto=380,fedora=420,occhi=200,sopracciglia=120,scarpe=480,grembiule=420,lacci=160,tasca=60)
    for p,(X,T,U,ao,w,k) in xs.items():
        for q in np.unique(k[T[:,0]]):
            t=T[k[T[:,0]]==q];n=lim.get('scarpe' if p in sc else p,2300 if len(gr)<2 or p==su else 900)
            if p in vesti and p not in sc:tot=len(T);n=int(n*max(len(t)/tot,.04))
            P,F,UU,vi,PP,FF=riduci(X,t,U,n,z[p+'/V'],.004 if p in vesti and p not in sc else 0)
            if p=='barba' or p=='capelli' or p=='sopracciglia':
                NN=normali(PP,FF)
                ce=Jd['testa']+[0,.09,.01];r=PP-ce;r/=np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-9);sg=np.sign((NN*r).sum(1,keepdims=True));NN=NN*np.where(sg==0,1,sg)*.45+r*.75;NN/=np.linalg.norm(NN,axis=1,keepdims=True)
            else:NN=normali(PP,FF)
            kd=kdtree.KDTree(len(X));[kd.insert(x,i) for i,x in enumerate(X.tolist())];kd.balance();ne=np.array([kd.find(x)[1] for x in PP.tolist()]);W4=w[ne];b=np.argsort(-W4,1)[:,:4];ww=np.take_along_axis(W4,b,1);ww/=np.maximum(ww.sum(1,keepdims=True),1e-9)
            ur=np.clip(UU,0,1)
            if p=='pelle':
                x0,y0,l,h_,u0,v0,du,dv=UV['viso'];f_=((UU[:,0]>=u0-1e-4)&(UU[:,0]<=u0+du+1e-4)&(UU[:,1]>=v0-1e-4)&(UU[:,1]<=v0+dv+1e-4));f_&=(w[ne][vi][:,I23['testa']]+w[ne][vi][:,I23['collo']]+w[ne][vi][:,I23['torace']]>.4)
                # un triangolo sta tutto in un foglio o nell'altro
                ft=f_[F].all(1);tv=np.zeros(len(P),bool);tv[F[ft].ravel()]=1;sd=np.zeros(len(P),bool);sd[F[~ft].ravel()]=1;dup=np.where(tv&sd)[0];mp=np.arange(len(P));mp[dup]=len(P)+np.arange(len(dup));P=np.r_[P,P[dup]];vi=np.r_[vi,vi[dup]];UU=np.r_[UU,UU[dup]];F=np.where(ft[:,None],F,mp[F]);fv=np.zeros(len(P),bool);fv[F[ft].ravel()]=1
                x1,y1_,l1,h1,*_=UV['pelle'];ur=np.where(fv[:,None],np.c_[x0+l*np.clip((UU[:,0]-u0)/du,0,1),y0+h_*np.clip((UU[:,1]-v0)/dv,0,1)],np.c_[x1+l1*np.clip(UU[:,0],0,1),y1_+h1*np.clip(UU[:,1],0,1)])
            else:x0,y0,l,h_,*_=UV[p];ur=np.c_[x0+l*np.clip(UU[:,0]%1.0000001,0,1),y0+h_*np.clip(UU[:,1]%1.0000001,0,1)]
            OUT['P'].append(P);OUT['N'].append(NN[vi]);OUT['T'].append(ur);om=np.array([np.clip(1.25-bk.find(x)[2]/.011,0,1) for x in P.tolist()]) if p=='pelle' and bk else np.zeros(len(P));OUT['C'].append(np.c_[ao[ne][vi],np.full(len(P),q),om]);OUT['B'].append(b[vi]);OUT['W'].append(ww[vi]);IX.append(F+o);o+=len(P);con[f'{p}{q}']=len(F)
    Q={k:np.concatenate(v) for k,v in OUT.items()};I=np.concatenate(IX);lo,hi=Q['P'].min(0),Q['P'].max(0)
    # vertici nell'ordine in cui servono: si comprimono meglio
    _,pr=np.unique(I.ravel(),return_index=True);od=I.ravel()[np.sort(pr)];rm=np.full(len(Q['P']),-1);rm[od]=np.arange(len(od));I=rm[I];Q={k:v[od] for k,v in Q.items()}
    we=np.round(Q['W']*255).astype(int);we[:,0]+=255-we.sum(1);hl=float((xs['berretto'][0][:,1].min()+.020) if 'berretto' in xs else 9);fx=xs['fedora'][0] if 'fedora' in xs else None;hf=float(np.percentile(fx[:,1],12)+.004) if fx is not None else 9
    J=dict(n=len(od),s=S,tipo=C['tipo'],lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),hl=round(hl,4),hf=round(hf,4),vecchio=C.get('vecchio',0),grembiule=1 if 'grembiule' in xs else 0,barba=1 if 'barba' in xs else 0,p=pacco(np.round((Q['P']-lo)/(hi-lo)*16383)),q=pacco(np.round(Q['N']*127)),t=pacco(np.round(np.clip(Q['T'],0,1)*4095)),c=pacco(np.c_[np.round(np.clip(Q['C'][:,0],0,1)*255),Q['C'][:,1],np.round(Q['C'][:,2]*255)]),b=pacco(Q['B']),w=pacco(we),i=pacco(I.ravel()))
    os.makedirs(QUI+'/../gente',exist_ok=True);f=QUI+f'/../gente/{nome[2:]}';json.dump(J,open(f+'.json','w'),separators=(',',':'))
    x=(np.clip(A,0,1)*255).astype('u1');Image.fromarray(x,'RGBA').save(f+'.webp',quality=80,alpha_quality=70,method=6,exact=True);print(nome,len(od),'vertici',len(I),'triangoli',con,os.path.getsize(f+'.json')//1024,'+',os.path.getsize(f+'.webp')//1024,'KB',flush=True)
for n in sys.argv[2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    try:fai(n)
    except FileNotFoundError as e:print(n,'manca',e)
