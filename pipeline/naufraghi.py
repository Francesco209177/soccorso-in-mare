"""Naufraghi: tre persone vere (uomo di 58 anni, donna di 33, ragazzo di 11) ricavate dal corpo base e dai vestiti CC0 di MakeHuman,
con giubbotto salvagente CC0 di Poly Haven, scheletro con gli stessi nomi di ossa di persone.js, pesi, occlusione cotta e un solo foglio di immagini.
uso: python3 -I naufraghi.py CARTELLA_DATI uscita.json uscita.webp
CARTELLA_DATI contiene rete/mpfb.zip (corpo e forme), mh/ (vestiti, capelli, pelli) e life_jacket/ (giubbotto): si leggono solo come dati"""
import sys,os,json,gzip,zipfile,math,re
import numpy as np
D=sys.argv[1]
Z=zipfile.ZipFile(D+'/rete/mpfb.zip');T0='data/targets/'
OSSA=[('bacino',None),('vita','bacino'),('torace','vita'),('collo','torace'),('testa','collo')]
for s in'SD':OSSA+=[('cla'+s,'torace'),('bra'+s,'cla'+s),('ava'+s,'bra'+s),('man'+s,'ava'+s),('dit'+s,'man'+s),('fal'+s,'dit'+s),('pol'+s,'man'+s)]
for s in'SD':OSSA+=[('cos'+s,'bacino'),('gam'+s,'cos'+s),('pie'+s,'gam'+s)]
BI={b:i for i,(b,_) in enumerate(OSSA)}
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))

def obj(t):
    """legge un .obj: vertici, uv, facce come liste di (v,vt), gruppo di ogni faccia"""
    V,U,F,G=[],[],[],[];g=''
    for l in t.splitlines():
        p=l.split()
        if not p:continue
        if p[0]=='v':V.append([float(x) for x in p[1:4]])
        elif p[0]=='vt':U.append([float(x) for x in p[1:3]])
        elif p[0] in'go' and len(p)>1:g=p[1]
        elif p[0]=='f':F.append([(int(a.split('/')[0])-1,(int(a.split('/')[1])-1 if '/' in a and a.split('/')[1] else 0)) for a in p[1:]]);G.append(g)
    return np.array(V),np.array(U if U else [[0,0]]),F,G
BV,BU,BF,BG=obj(Z.read('data/3dobjs/base.obj').decode())
def target(n):
    i,d=[],[]
    for l in gzip.decompress(Z.read(T0+n+'.target.gz')).decode().splitlines():
        p=l.split()
        if len(p)==4 and p[0][0]!='#':i.append(int(p[0]));d.append([float(x) for x in p[1:]])
    return np.array(i,int),np.array(d).reshape(-1,3)
NOMI=set(Z.namelist())
def parti(v,g):
    if g=='eta':
        return {'baby':1-v/.1875,'child':v/.1875} if v<.1875 else {'child':(.5-v)/.3125,'young':(v-.1875)/.3125} if v<.5 else {'young':2-2*v,'old':2*v-1}
    a,b,c=g;return {a:1-2*v,b:2*v} if v<.5 else {b:2-2*v,c:2*v-1}
def corpo(sesso,eta,musc,peso,alt,prop,det={}):
    """forma del corpo: miscela delle forme principali piu' i particolari di viso e busto"""
    V=BV.copy();E=parti(eta,'eta');M=parti(musc,('minmuscle','averagemuscle','maxmuscle'));W=parti(peso,('minweight','averageweight','maxweight'));H=parti(alt,('minheight','','maxheight'));P=parti(prop,('uncommonproportions','','idealproportions'));S={'male':sesso,'female':1-sesso}
    def piu(n,k):
        if abs(k)<1e-4:return
        if 'data/targets/'+n+'.target.gz' not in NOMI:print('manca',n);return
        i,d=target(n);V[i]+=d*k
    for s,a in S.items():
        for e,b in E.items():
            piu(f'macrodetails/caucasian-{s}-{e}',a*b)
            for m,c in M.items():
                for w,f in W.items():
                    k=a*b*c*f;piu(f'macrodetails/universal-{s}-{e}-{m}-{w}',k)
                    for h,q in H.items():
                        if h:piu(f'macrodetails/height/{s}-{e}-{m}-{w}-{h}',k*q)
                    for p,q in P.items():
                        if p:piu(f'macrodetails/proportions/{s}-{e}-{m}-{w}-{p}',k*q)
    for n,k in det.items():
        d,x=n.rsplit('/',1)
        for y in([x] if x[:2]!='*-' else['l'+x[1:],'r'+x[1:]]):
            for z in([y] if '@' not in y else[y.replace('@','left'),y.replace('@','right')]):piu(d+'/'+z,k)
    return V
def cubi():
    c={}
    for f,g in zip(BF,BG):
        if g.startswith('joint-'):c.setdefault(g,set()).update(i for i,_ in f)
    return {g:np.array(sorted(s)) for g,s in c.items()}
CUB=cubi()
def giunti(V):
    c=lambda g:V[CUB['joint-'+g]].mean(0);J={}
    J['bacino']=c('pelvis');J['vita']=c('spine-3');J['torace']=c('spine-2');J['collo']=c('neck');J['testa']=c('head');J['testa_su']=c('head-2')
    for s,k in(('S','l'),('D','r')):
        J['cla'+s]=c(k+'-clavicle');J['bra'+s]=c(k+'-shoulder');J['ava'+s]=c(k+'-elbow');J['man'+s]=c(k+'-hand')
        J['dit'+s]=np.mean([c(f'{k}-finger-{f}-1') for f in(2,3,4,5)],0);J['fal'+s]=np.mean([c(f'{k}-finger-{f}-2') for f in(2,3,4,5)],0);J['pol'+s]=c(k+'-finger-1-1')
        J['cos'+s]=c(k+'-upper-leg');J['gam'+s]=c(k+'-knee');J['pie'+s]=c(k+'-ankle')
        J['oc'+s]=c(k+'-eye')
    J['asse']=c('l-finger-2-1')-c('l-finger-5-1');J['punta']=np.mean([c(f'l-finger-{f}-4') for f in(2,3,4,5)],0);J['punta_pie']=c('l-foot-1');return J
def pesi():
    """pesi del telaio completo riportati alle nostre 25 ossa"""
    r=json.loads(Z.read('data/rigs/standard/weights.default.json'))['weights'];W=np.zeros((len(BV),len(OSSA)))
    def nome(b):
        s='S' if b.endswith('.L') else 'D' if b.endswith('.R') else '';n=b[:-2] if s else b
        if n in('root','spine05') or n=='pelvis':return 'bacino'
        if n in('spine04','spine03'):return 'vita'
        if n in('spine02','spine01','breast'):return 'torace'
        if n in('clavicle','shoulder01'):return 'cla'+s
        if n.startswith('upperarm'):return 'bra'+s
        if n.startswith('lowerarm'):return 'ava'+s
        if n=='wrist' or n.startswith('metacarpal'):return 'man'+s
        if n.startswith('finger1'):return 'pol'+s
        if n.startswith('finger'):return ('dit' if n.endswith('-1') else 'fal')+s
        if n.startswith('upperleg'):return 'cos'+s
        if n.startswith('lowerleg'):return 'gam'+s
        if n=='foot' or n.startswith('toe'):return 'pie'+s
        if n.startswith('neck'):return 'collo'
        return 'testa'
    for b,l in r.items():
        j=BI[nome(b)]
        for i,w in l:W[int(i),j]+=w
    s=W.sum(1);W[s<1e-6,0]=1;return W/W.sum(1,keepdims=True)
BW=pesi()
class Veste:
    """un oggetto di MakeHuman (.mhclo): ogni suo vertice sta su tre vertici del corpo con uno scarto"""
    def __init__(s,cart):
        d=D+'/mh/'+cart;m=[f for f in os.listdir(d) if f.endswith('.mhclo')][0];s.sc={};R=[];s.via=[];st='';o=None;s.dir=d;s.nome=os.path.basename(cart)
        for l in open(d+'/'+m,encoding='utf8',errors='replace'):
            p=l.split()
            if not p or p[0][0]=='#':continue
            if p[0]=='obj_file':o=p[1]
            elif p[0] in('x_scale','y_scale','z_scale'):s.sc[p[0][0]]=(int(p[1]),int(p[2]),float(p[3]))
            elif p[0]=='verts':st='v'
            elif p[0]=='delete_verts':st='d'
            elif st=='v' and re.match(r'^-?\d',p[0]):R.append([int(p[0]),0,1,1,0,0,0,0,0] if len(p)==1 else [int(x) for x in p[:3]]+[float(x) for x in p[3:9]])
            elif st=='d':
                q=[x for x in p];k=0
                while k<len(q):
                    if k+2<len(q) and q[k+1]=='-':s.via+=range(int(q[k]),int(q[k+2])+1);k+=3
                    elif q[k].isdigit():s.via.append(int(q[k]));k+=1
                    else:st='';break
        R=np.array(R);s.i=R[:,:3].astype(int);s.w=R[:,3:6];s.o=R[:,6:9];s.V0,s.U,s.F,s.G=obj(open(d+'/'+o,encoding='utf8',errors='replace').read());assert len(s.V0)==len(s.i),(s.nome,len(s.V0),len(s.i))
    def su(s,V):
        k=[abs(V[a][j]-V[b][j])/q for j,(a,b,q) in enumerate([s.sc.get(c,(0,0,1)) for c in'xyz'])]if len(s.sc)==3 else[1,1,1]
        return (V[s.i]*s.w[...,None]).sum(1)+s.o*np.array(k)
    def pesi(s):
        w=(BW[s.i]*np.maximum(s.w,0)[...,None]).sum(1);return w/np.maximum(w.sum(1,keepdims=True),1e-9)
# ---------- le tre persone
CHI={
 'uomo':dict(forma=(1,.76,.52,.66,.46,.35),det={'head/head-square':.45,'nose/nose-hump-incr':.45,'nose/nose-scale-horiz-incr':.35,'nose/nose-volume-incr':.3,'chin/chin-width-incr':.35,'neck/neck-double-incr':.25,'forehead/forehead-scale-vert-incr':.25,'ears/*-ear-scale-incr':.35,'mouth/mouth-scale-horiz-incr':.2,'eyebrows/eyebrows-trans-forward':.35,'asym/asym-nose-1-l':.5,'asym/asym-mouth-1-r':.5},
  vesti=['clothes/toigo_fisherman_sweater','clothes/toigo_wool_pants','clothes/scailman_semitransparent_water_boots'],capelli='hair/short02',pelle='old_caucasian_male/old_lightskinned_male_diffuse.png',occhi='grey',giub=(.74,.84,.56)),
 'donna':dict(forma=(0,.55,.48,.44,.50,.62),det={'head/head-oval':.5,'nose/nose-curve-convex':.25,'nose/nose-scale-horiz-decr':.4,'nose/nose-volume-decr':.3,'nose/nose-point-up':.25,'cheek/*-cheek-bones-incr':.4,'chin/chin-width-decr':.5,'chin/chin-bones-decr':.3,'mouth/mouth-upperlip-volume-incr':.45,'mouth/mouth-lowerlip-volume-incr':.5,'mouth/mouth-scale-horiz-decr':.12,'eyes/*-eye-scale-incr':.30,'eyebrows/eyebrows-trans-up':.3,'eyebrows/eyebrows-trans-backward':.4,'expression/units/caucasian/eyebrows-left-inner-up':.35,'expression/units/caucasian/eyebrows-right-inner-up':.45,'asym/asym-brown-1-l':.4,'asym/asym-nose-2-r':.3},
  vesti=['clothes/male_casualsuit05','clothes/shoes04'],capelli='hair/ponytail01',pelle='young_caucasian_female2/young_lightskinned_female_diffuse2.png',occhi='green',giub=(.70,.78,.54)),
 'ragazzo':dict(forma=(1,.215,.45,.42,.55,.55),det={'head/head-round':.3,'nose/nose-point-up':.35,'nose/nose-scale-vert-decr':.2,'ears/*-ear-wing-incr':.45,'cheek/*-cheek-volume-incr':.25,'asym/asym-mouth-2-l':.3,'eyes/*-eye-scale-incr':.2,'expression/units/caucasian/eyebrows-left-inner-up':.4,'expression/units/caucasian/eyebrows-right-inner-up':.35},
  vesti=['clothes/male_casualsuit03','clothes/shoes06'],capelli='hair/culturalibre_hair_02',pelle='toigo_light_skin_male_freckles/young_lightskinned_male_diffuse_Freckles.png',occhi='blue',giub=(.58,.65,.46))}
def monta(n):
    """corpo, giunti e vesti in metri, suola a zero, guarda +z"""
    c=CHI[n];V=corpo(*c['forma'],c['det']);J=giunti(V);P=[];via=set()
    for v in c['vesti']+[c['capelli']]:
        o=Veste(v);P.append((o,o.su(V)));via|=set(o.via)
    y0=min(p[:,1].min() for o,p in P if 'shoes' in o.nome or 'boots' in o.nome);x0=0
    f=lambda A:(A-[x0,y0,0])*.1
    return dict(V=f(V),J={k:(a*.1 if k in('asse',) else f(a)) for k,a in J.items()},P=[(o,f(p)) for o,p in P],via=via)
if len(sys.argv)>2 and sys.argv[2]=='anteprima':
    # solo per guardare: parti separate con le loro immagini originali
    out={}
    for n in CHI:
        m=monta(n);parti_=[];bf=[(f,g) for f,g in zip(BF,BG) if g=='body' and not any(i in m['via'] for i,_ in f)]
        def agg(V,U,F,tex,k):
            idx={};vv=[];tt=[]
            for f in F:
                q=[]
                for a in f:
                    if a not in idx:idx[a]=len(vv);vv.append([*V[a[0]],*U[a[1]]])
                    q.append(idx[a])
                for i in range(1,len(q)-1):tt+=[q[0],q[i],q[i+1]]
            parti_.append(dict(k=k,tex=tex,v=np.round(np.array(vv),5).ravel().tolist(),i=tt))
        agg(m['V'],BU,[f for f,_ in bf],'mh/skins/'+CHI[n]['pelle'],'pelle')
        for o,p in m['P']:
            t=[f for f in os.listdir(o.dir) if f.lower().endswith('.png') and not re.search(r'(norm|_ao|NORM|spec|objnorm|nrm)',f,re.I)];agg(p,o.U,o.F,(o.dir[len(D)+1:]+'/'+t[0]) if t else '',o.nome)
        out[n]=dict(parti=parti_,giunti={k:np.round(a,4).tolist() for k,a in m['J'].items()});print(n,'altezza',round(float(m['V'][:13380,1].max()),3),{p['k']:len(p['i'])//3 for p in parti_})
    json.dump(out,open(sys.argv[3],'w'));sys.exit()
# ---------- strumenti esterni: raggi (bpy) e semplificazione (meshoptimizer)
import subprocess,tempfile
from PIL import Image,ImageDraw,ImageFilter
QUI=os.path.dirname(os.path.abspath(__file__));BPY=os.environ.get('BPY',QUI+'/../strumenti/bl/env/bin/python');MESHOPT=os.path.abspath(D+'/meshopt');TMP=tempfile.mkdtemp()
def raggi(**k):
    np.savez(TMP+'/a.npz',**k);r=subprocess.run([BPY,QUI+'/naufraghi_raggi.py',TMP+'/a.npz',TMP+'/b.npz'],capture_output=True,text=True)
    if r.returncode:raise SystemExit(r.stdout[-1500:]+r.stderr[-1500:])
    return np.load(TMP+'/b.npz')
def sempl(q):
    json.dump(q,open(TMP+'/s.json','w'));r=subprocess.run(['node',QUI+'/naufraghi_sempl.mjs',MESHOPT,TMP+'/s.json',TMP+'/t.json'],capture_output=True,text=True)
    if r.returncode:raise SystemExit(r.stderr[-2000:])
    return json.load(open(TMP+'/t.json'))
def norm(V,T):
    c=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);N=np.zeros_like(V)
    for k in range(3):np.add.at(N,T[:,k],c)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
class Pezzo:
    """parte pronta: posizioni, triangoli sui vertici (T) e sulle uv (Tu), pesi, immagine, tipo di superficie"""
    def __init__(s,nome,V,U,F,W,img,tipo,dens,n):
        s.nome,s.V,s.U,s.W,s.img,s.tipo,s.dens,s.n=nome,np.array(V,float),np.array(U,float),W,img,tipo,dens,n
        if isinstance(F,list):
            a=[];b=[]
            for f in F:
                for i in range(1,len(f)-1):a.append([f[0][0],f[i][0],f[i+1][0]]);b.append([f[0][1],f[i][1],f[i+1][1]])
            s.T,s.Tu=np.array(a,int).reshape(-1,3),np.array(b,int).reshape(-1,3)
        else:s.T,s.Tu=F
        s.m1=s.m2=None
    def tieni(s,k):s.T,s.Tu=s.T[k],s.Tu[k]
TIPI=dict(pelle=0,occhio=1,capelli=2,lana=3,tela=4,cerata=5,gomma=6,nylon=7,cinghie=8,cuoio=9,denti=10,plastica=11,luce=12)
# giubbotto di Poly Haven: corpo e laccio sul petto (la cintura bassa si rifa' attorno alla vita)
def giubbotto():
    b=open(D+'/life_jacket/life_jacket.bin','rb').read();n=6284;P=np.frombuffer(b,'<f4',n*3,0).reshape(-1,3).astype(float);U=np.frombuffer(b,'<f4',n*2,150816).reshape(-1,2).astype(float);I=np.frombuffer(b,'<u2',26904,201088).reshape(-1,3).astype(int)
    im=np.asarray(Image.open(D+'/life_jacket/textures/life_jacket_diff_1k.jpg').convert('RGB')).astype(int);col=lambda u:im[np.clip((u[:,1]*1024).astype(int),0,1023),np.clip((u[:,0]*1024).astype(int),0,1023)]
    c=(col(U[I].mean(1))+col(U[I[:,0]]*.5+U[I[:,1]]*.5)+col(U[I[:,2]]*.6+U[I[:,1]]*.4))/3;s=(c[:,0]-c[:,2])<55;y=P[I].mean(1)[:,1]
    k={};w=np.array([k.setdefault(tuple(np.round(p,5)),i) for i,p in enumerate(P)]);g1=I[~s];U=U*[1,-1]+[0,1]
    # tappa i fori lasciati dalle cinghie tolte: un ventaglio per ogni bordo aperto
    c={}
    for t in g1.tolist():
        for a,b in((0,1),(1,2),(2,0)):q=(int(w[t[a]]),int(w[t[b]]));c.setdefault(tuple(sorted(q)),[]).append((t[a],t[b]))
    pa={}
    def f(a):
        pa.setdefault(a,a)
        while pa[a]!=a:pa[a]=pa[pa[a]];a=pa[a]
        return a
    E=[(k,v[0]) for k,v in c.items() if len(v)==1];G={}
    for (a,b),_ in E:pa[f(a)]=f(b)
    for (a,b),v in E:G.setdefault(f(a),[]).append(v)
    nuovi=[];tr=[]
    for e in G.values():
        q=P[np.unique(np.array(e))]
        if len(e)<4 or np.linalg.norm(q.max(0)-q.min(0))>.12:continue
        j=len(P)+len(nuovi);nuovi.append((q.mean(0),U[e[0][0]]));tr+=[(b,a,j) for a,b in e]
    P=np.r_[P,[a for a,_ in nuovi]];U=np.r_[U,[b for _,b in nuovi]];w=np.r_[w,np.arange(len(P)-len(nuovi),len(P))];return P,U,w,np.r_[g1,tr],I[s&(y>-.2)]
def raster(U,A,w,h):
    """attributi interpolati per pixel: U angoli dei triangoli in pixel (n,3,2), A valori (n,3,k)"""
    out=np.full((h,w,A.shape[2]),np.nan,np.float32)
    for u,a in zip(U,A):
        x0,y0=np.floor(u.min(0)).astype(int)-1;x1,y1=np.ceil(u.max(0)).astype(int)+1;x0=max(x0,0);y0=max(y0,0);x1=min(x1,w-1);y1=min(y1,h-1)
        if x1<x0 or y1<y0:continue
        d=(u[1,0]-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(u[1,1]-u[0,1])
        if abs(d)<1e-9:continue
        X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);b=((X-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(Y-u[0,1]))/d;c=((u[1,0]-u[0,0])*(Y-u[0,1])-(X-u[0,0])*(u[1,1]-u[0,1]))/d;k=(b>=-.06)&(c>=-.06)&(b+c<=1.06)
        out[y0:y1+1,x0:x1+1][k]=(a[0]+b[...,None]*(a[1]-a[0])+c[...,None]*(a[2]-a[0]))[k]
    return out
GX=np.array([-.36,-.30,-.24,-.18,-.12,-.065,0,.065,.12,.18,.24,.30,.36]);GY=np.linspace(-.47,.535,26);TAGLIO=.30
def indossa(P,J,Vb,Tb,sx,sy,th,agg):
    """stende il giubbotto (piatto nel modello) sul busto e ritorna i vertici in posizione, piu' la cintura"""
    nx,ny=len(GX),len(GY);ok=np.array([[abs(x)>.05 or y>TAGLIO for x in GX] for y in GY]);idx=np.arange(nx*ny).reshape(ny,nx)
    half=np.zeros((ny,nx))
    for j in range(ny):
        for i in range(nx):
            k=(abs(P[:,0]-GX[i])<.035)&(abs(P[:,1]-GY[j])<.03);half[j,i]=-P[k,2].min() if k.any() else .02
    c=(np.clip(half,0,.09)*th+agg).ravel()
    zc=(J['braS'][2]+J['collo'][2])/2;ys=J['braS'][1];g=(abs(Vb[:,0])<.12)&(abs(Vb[:,1]-ys+.12)<.05);zf=Vb[g,2].max();zb=Vb[g,2].min();k=(abs(abs(Vb[:,0])-.11)<.02)&(Vb[:,1]<J['collo'][1]+.03);yt=Vb[k,1].max()
    X=np.zeros((ny,nx,3));r=.12
    for j,y in enumerate(GY):
        s=(y-.155)*sy;a=math.radians(62)+s/r
        for i,x in enumerate(GX):
            if a<0:q=(yt-.03+a*r,zf+.09)
            elif a>math.pi:q=(yt-.03-(a-math.pi)*r,zb-.09)
            else:q=(yt-.03+.15*math.sin(a),zc+(.5*(zf-zb)+.09)*math.cos(a)+.5*(zf+zb)-zc)
            X[j,i]=(x*sx*1.05,*q)
    E=[];L=[];K=[]
    def m(a,b,k,dx,dy):
        if ok[a] and ok[b]:E.append((idx[a],idx[b]));L.append(math.hypot((GX[b[1]]-GX[a[1]])*sx,(GY[b[0]]-GY[a[0]])*sy));K.append(k)
    for j in range(ny):
        for i in range(nx):
            for dj,di,k in((0,1,1),(1,0,1),(1,1,.6),(1,-1,.6),(0,2,.18),(2,0,.22)):
                if j+dj<ny and 0<=i+di<nx and not(dj==0 and GX[i]<0<GX[i+di] and GY[j]<=TAGLIO):m((j,i),(j+dj,i+di),k,di,dj)
    jb=int(np.argmin(abs(GY+.31)));tira=np.full((ny,nx),.015);tira[jb-1:jb+2]=.25;tira[int(np.argmin(abs(GY+.01)))]=.08;tira[-7:]=.05
    use=ok.ravel();mp=np.full(nx*ny,-1);mp[use]=np.arange(use.sum());E=mp[np.array(E)]
    R=raggi(V=Vb,T=Tb,G=X.reshape(-1,3)[use],maglie=E,luce=np.array(L),forza=np.array(K,float),distacco=c[use],tira=tira.ravel()[use],peso=np.array([0,-1.,0]),passi=260)['X']
    X=np.full((ny*nx,3),np.nan);X[use]=R;X=X.reshape(ny,nx,3);ic=nx//2
    for j in range(ny):
        if not ok[j,ic]:X[j,ic]=(X[j,ic-1]+X[j,ic+1])/2+[0,0,.012]
    du=np.gradient(X,axis=1);dv=np.gradient(X,axis=0);n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2,keepdims=True)
    def bil(A,x,y):
        i=np.clip(np.searchsorted(GX,x)-1,0,nx-2);j=np.clip(np.searchsorted(GY,y)-1,0,ny-2);u=((x-GX[i])/(GX[i+1]-GX[i]))[:,None];v=((y-GY[j])/(GY[j+1]-GY[j]))[:,None];return (A[j,i]*(1-u)+A[j,i+1]*u)*(1-v)+(A[j+1,i]*(1-u)+A[j+1,i+1]*u)*v
    # il punto medio dello spessore cambia da zona a zona: lo scarto si misura dalla faccia interna
    out=bil(X,P[:,0],P[:,1])+bil(n,P[:,0],P[:,1])*(P[:,2]*th)[:,None];return out,X,n
def cintura(Vj,Vb,y0,alt=.052,n=44):
    """nastro attorno a busto e giubbotto alla quota y0: involucro convesso della fetta"""
    q=np.r_[Vj[abs(Vj[:,1]-y0)<.03],Vb[abs(Vb[:,1]-y0)<.03]][:,[0,2]];c=q.mean(0);a=np.linspace(0,2*np.pi,n,endpoint=False);d=np.c_[np.sin(a),np.cos(a)];h=(q@d.T).max(0)
    # dall'appoggio al contorno: per ogni direzione il punto dell'involucro
    pts=[]
    for k in range(n):
        e=d[k];s=np.array([(h[m]-c@d[m])/max(d[m]@e,1e-6) if d[m]@e>.05 else 9 for m in range(n)]);pts.append(c+e*(s.min()+.007))
    pts=np.array(pts);V=[];F=[]
    for k in range(n):
        x,z=pts[k];V+=[(x,y0-alt/2,z),(x,y0+alt/2,z)]
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[pts,pts[:1]],axis=0),axis=1))]
    U=[];
    for k in range(n+1):U+=[(L[k],0),(L[k],alt)]
    for k in range(n):a_,b_=2*k,2*((k+1)%n);F.append([(a_,2*k),(b_,2*k+2),(b_+1,2*k+3),(a_+1,2*k+1)])
    return np.array(V),np.array(U),F
# ---------- montaggio di una persona: parti con immagine propria
def img(rel):return D+'/mh/'+rel
def png(cart):
    d=D+'/mh/'+cart;t=[f for f in os.listdir(d) if f.lower().endswith('.png') and not re.search(r'(norm|_ao|spec|nrm)',f,re.I)];return d+'/'+t[0]
GIUB=None
def assembla(n):
    global GIUB
    c=CHI[n];m=monta(n);V=m['V'];J=m['J'];P=[];ve={o.nome:(o,p) for o,p in m['P']}
    # bocca e occhi: spostamenti per aprire la bocca e chiudere le palpebre
    def spost(l):
        d=np.zeros_like(BV)
        for t,k in l:
            i,x=target('expression/units/caucasian/'+t);d[i]+=x*k
        return d*.1*(1 if n!='ragazzo' else .85)
    m1=spost([('mouth-open',.62),('mouth-upward-retraction',.25)]);m2=spost([('eye-left-closure',1),('eye-right-closure',1)])
    corpoF=[f for f,g in zip(BF,BG) if g=='body'];pe=Pezzo('pelle',V,BU,corpoF,BW,img('skins/'+c['pelle']),'pelle',1.,0);pe.m1,pe.m2=m1,m2;pe.Tn=pe.T
    den=Pezzo('denti',V,BU,[f for f,g in zip(BF,BG) if g in('helper-upper-teeth','helper-lower-teeth')],BW,None,'denti',.1,60);den.m1=m1;den.m2=np.zeros_like(m2)
    oc=Veste('eyes/low-poly');P+=[pe,den,Pezzo('occhi',oc.su(V/.1)*.1 if 0 else oc.su(V),oc.U,oc.F,oc.pesi(),img('eyes/materials/'+c['occhi']+'_eye.png'),'occhio',1.,260)]
    ci=Veste('eyelashes/eyelashes02');pc=Pezzo('ciglia',ci.su(V),ci.U,ci.F,ci.pesi(),png('eyelashes/eyelashes02'),'capelli',2.6,120);pc.m1=np.zeros((len(ci.i),3));pc.m2=(m2[ci.i]*ci.w[...,None]).sum(1);P.append(pc)
    for nome,(o,p) in ve.items():
        if nome==os.path.basename(c['capelli']):P.append(Pezzo('capelli',p,o.U,o.F,o.pesi(),png(c['capelli']),'capelli',.8,c.get('nc',1700)));continue
        t,den_,nt=VESTI[nome];im=png('clothes/'+nome);F=o.F
        if isinstance(t,dict): # vestito a piu' stoffe: separa per isola uv
            for tp,(sel,d2,n2) in t.items():P.append(Pezzo(nome+'_'+tp,p,o.U,[f for f in F if sel(np.mean([o.U[a[1]] for a in f],0))],o.pesi(),im,tp.split('-')[0],d2,n2))
        else:P.append(Pezzo(nome,p,o.U,F,o.pesi(),im,t,den_,nt))
    N={p.nome:p for p in P}
    if n=='donna': # capelli un po' piu' pieni e ciocche bagnate che cadono sul viso
        ca=N['capelli'];ca.V=ca.V+norm(ca.V,ca.T)*.004;c0=np.array([0,J['ocS'][1]+.012,J['ocS'][2]-.075]);LV=[];LU=[];LF=[];o_=0
        CI=[(34,50,64,-30,.013),(46,44,76,-40,.016),(27,53,50,-12,.009),(58,36,92,-40,.015),(-33,51,-60,-24,.013),(-47,43,-77,-42,.016),(-24,54,-44,-2,.009),(-60,35,-94,-40,.015),(9,53,22,20,.007),(-12,54,-17,16,.007),(40,48,60,-46,.010),(-41,47,-66,-46,.010)]
        ns=9;Oo=[];Ee=[]
        for a0,e0,a1,e1,wd in CI:
            for i in range(ns+1):t=i/ns;a=math.radians(a0+(a1-a0)*ss(0,1,t**.8)+3*math.sin(t*7+a0));e=math.radians(e0+(e1-e0)*t);Oo.append(c0);Ee.append([math.sin(a)*math.cos(e),math.sin(e),math.cos(a)*math.cos(e)])
        r=raggi(V=np.r_[V,ca.V],T=np.r_[N['pelle'].T,ca.T+len(V)],O=np.array(Oo),E=np.array(Ee));H=r['H'].reshape(len(CI),ns+1,3);Q=np.array(Ee).reshape(len(CI),ns+1,3)
        for k,(a0,e0,a1,e1,wd) in enumerate(CI):
            h=H[k].copy()
            for i in range(1,ns+1): # non rientra sotto la mandibola: cade dritta
                if h[i,1]<c0[1]-.085 or np.isnan(h[i]).any():h[i]=h[i-1]+[0,-.017,.0005]
            for _ in range(3):h[1:-1]=(h[:-2]+2*h[1:-1]+h[2:])/4
            t=np.linspace(0,1,ns+1);h=h+Q[k]*(.0035+.004*np.sin(t*3.1)+.0015*(k%3))[:,None];d=np.gradient(h,axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);s_=np.cross(Q[k],d);s_/=np.linalg.norm(s_,axis=1,keepdims=True);w_=wd*.5*(1.-.55*t)*ss(-.25,.12,t)
            u0=.030+.0*(k%2);LV+=list(np.stack([h-s_*w_[:,None],h+s_*w_[:,None]],1).reshape(-1,3));LU+=[(u0+(.065 if j else 0),1-(.515+.445*x)) for x in t for j in(0,1)]
            for i in range(ns):a_=o_+2*i;LF+=[[(a_,a_),(a_+1,a_+1),(a_+3,a_+3),(a_+2,a_+2)]]
            o_+=2*(ns+1)
        LV=np.array(LV);wt=np.zeros((len(LV),len(OSSA)));wt[:,BI['testa']]=1;cc=Pezzo('ciocche',LV,np.array(LU),LF,wt,png(c['capelli']),'capelli',.9,0);cc.n=len(cc.T);P.append(cc)
    if n=='uomo':
        # calzoni infilati negli stivali, orlo della maglia sopra i calzoni
        w,s,b=N['toigo_wool_pants'],N['toigo_fisherman_sweater'],N['scailman_semitransparent_water_boots']
        for k in(1,-1):
            jb=np.flatnonzero(b.V[:,0]*k>0);B=b.V[jb];top=B[:,1].max();r=B[(B[:,1]>top-.03)];cx=(r[:,[0,2]].min(0)+r[:,[0,2]].max(0))/2;e=1+.17*ss(.16,top-.02,B[:,1]);b.V[jb[:,None],[0,2]]=cx+(B[:,[0,2]]-cx)*e[:,None] # gambale piu' largo
            R=np.linalg.norm(b.V[jb][B[:,1]>top-.03][:,[0,2]]-cx,axis=1).mean();i=np.flatnonzero((w.V[:,0]*k>0)&(w.V[:,1]<top+.10));q=w.V[i][:,[0,2]]-cx;l=np.linalg.norm(q,axis=1);lim=(R-.020)+ss(top-.012,top+.10,w.V[i][:,1])*.09;f=np.minimum(1,lim/np.maximum(l,1e-6));w.V[i[:,None],[0,2]]=cx+q*f[:,None]
        q=b.V[b.T];c0=q.mean(1);nb=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);nb/=np.maximum(np.linalg.norm(nb,axis=1,keepdims=True),1e-12)
        for k in(1,-1):
            B=b.V[b.V[:,0]*k>0];cx=np.array([(B[abs(B[:,1]-yy)<.02][:,[0,2]].min(0)+B[abs(B[:,1]-yy)<.02][:,[0,2]].max(0))/2 for yy in np.linspace(.12,top-.01,12)]);m0=(c0[:,0]*k>0)&(c0[:,1]>.12)&(c0[:,1]<top-.05);ax=np.stack([np.interp(c0[:,1],np.linspace(.12,top-.01,12),cx[:,j]) for j in(0,1)],1);r_=c0[:,[0,2]]-ax;dentro=m0&((nb[:,[0,2]]*r_).sum(1)<0);b.tieni(~dentro);c0=c0[~dentro];nb=nb[~dentro]
        w.tieni((w.V[w.T][:,:,1]>top-.03).any(1));orlo=np.percentile(s.V[:,1],2);nw=norm(w.V,w.T);w.V-=nw*(.016*ss(orlo-.03,orlo+.03,w.V[:,1]))[:,None]
    # ---- giubbotto
    if GIUB is None:GIUB=giubbotto()
    GP,GU,gw,g1,g2=GIUB;BB=[];BT=[];k0=0
    for p in P:
        if p.nome in('denti','occhi','capelli','ciglia','ciocche'):continue
        br=p.W[:,[BI[a+s] for a in('ava','man','dit','fal','pol') for s in'SD']].sum(1)+p.W[:,[BI['bra'+s] for s in'SD']].sum(1)*.8+p.W[:,BI['testa']];k=(br[p.T]<.45).all(1);BB.append(p.V);BT.append(p.T[k]+k0);k0+=len(p.V)
    BB=np.concatenate(BB);BT=np.concatenate(BT);BU_=BB[np.unique(BT)];sx,sy,th=c['giub'];Vj,X,nn=indossa(GP,J,BB,BT,sx,sy,th,.010)
    # pesi: dal busto piu' vicino, senza braccia ne' collo
    q=raggi(V=BB,T=BT,Q=Vj);WW=np.concatenate([p.W for p in P if p.nome not in('denti','occhi','capelli','ciglia','ciocche')]);wj=WW[BT[q['qi']]].mean(1);w2=np.zeros_like(wj)
    for a in('bacino','vita','torace'):w2[:,BI[a]]=wj[:,BI[a]]
    w2[:,BI['bacino']]*=.35;w2[:,BI['torace']]+=1-w2.sum(1);y=Vj[:,1];k=ss(J['torace'][1]-.06,J['torace'][1]+.10,y);w2[:,BI['torace']]+=k*w2[:,BI['vita']];w2[:,BI['vita']]*=1-k
    for s_,sg in(('S',1),('D',-1)):e=.35*ss(.07,.17,Vj[:,0]*sg)*ss(J['bra'+s_][1]-.10,J['bra'+s_][1]+.02,y);w2[:,BI['cla'+s_]]+=e;w2[:,BI['torace']]-=e
    w2=np.clip(w2,0,1);w2/=w2.sum(1,keepdims=True)
    gi=Pezzo('giubbotto',Vj[np.unique(gw,return_index=True)[0]] if 0 else Vj,GU,(gw[g1],g1),w2,D+'/life_jacket/textures/life_jacket_diff_1k.jpg','nylon',.9,c.get('ng',1500));la=Pezzo('laccio',Vj,GU,(gw[g2],g2),w2,gi.img,'cinghie',.9,200);P+=[gi,la]
    y0=float(np.median(Vj[(abs(GP[:,1]+.310)<.02)&(GP[:,2]>0),1]));VB,UB,FB=cintura(Vj,BU_,y0);qb=raggi(V=BB,T=BT,Q=VB);wb=WW[BT[qb['qi']]].mean(1);e=np.zeros_like(wb)
    for a in('bacino','vita','torace'):e[:,BI[a]]=wb[:,BI[a]]
    e/=np.maximum(e.sum(1,keepdims=True),1e-9);P.append(Pezzo('cintura',VB,UB,FB,e,None,'cinghie',1.,176))
    def su_gb(x,y,alza): # punto sulla faccia esterna del giubbotto, con normale
        i=int(np.argmin((GP[:,0]-x)**2+(GP[:,1]-y)**2+(GP[:,2]<0)*9));nx=norm(Vj,gw[g1])[gw[i]];return Vj[i]+nx*alza,nx,w2[i]
    def tubo(pts,r,lat=5,cap=True):
        pts=np.array(pts,float);V=[];F=[];n=len(pts);r=np.broadcast_to(r,(n,))
        for i in range(n):
            d=pts[min(i+1,n-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d);a=np.cross(d,[.31,.2,.9]);a/=np.linalg.norm(a);b=np.cross(d,a)
            for k in range(lat):t=2*np.pi*k/lat;V.append(pts[i]+(a*math.cos(t)+b*math.sin(t))*r[i])
        for i in range(n-1):
            for k in range(lat):a0,a1=i*lat+k,i*lat+(k+1)%lat;F+=[(a0,a1,a1+lat),(a0,a1+lat,a0+lat)]
        if cap:
            for i,s0 in((0,-1),(n-1,1)):c0=len(V);V.append(pts[i]);F+=[((c0,i*lat+(k+1)%lat,i*lat+k) if s0<0 else (c0,i*lat+k,i*lat+(k+1)%lat)) for k in range(lat)]
        return np.array(V),np.array(F)
    a0,na,wa_=su_gb(-.13,-.02,.004);a1,_,_=su_gb(-.115,-.075,.010);a2,nb,wb_=su_gb(-.12,-.145,.013);lat_=np.cross(nb,[0,1.,0]);lat_/=np.linalg.norm(lat_);VV=[];FF=[];o_=0
    for v,f in(tubo([a0,(a0+a1)/2+na*.004,a1,a2+[0,.012,0]],.0016,4,False),tubo([a2+[0,.014,0],a2+[0,.002,0],a2-[0,.020,0]],[.0042,.0062,.0050],6),tubo([a2+lat_*.0085-[0,.022,0]+nb*.001,a2-lat_*.0085-[0,.022,0]+nb*.001],.0092,8)):VV.append(v);FF.append(f+o_);o_+=len(v)
    VV=np.concatenate(VV);FF=np.concatenate(FF);P.append(Pezzo('fischietto',VV,np.zeros((len(VV),2)),(FF,FF*0),np.repeat(wb_[None],len(VV),0),None,'plastica',1.,len(FF)))
    b0,nc,wc=su_gb(.15,.115,.0);VV,FF=tubo([b0-nc*.002,b0+nc*.006,b0+nc*.0065,b0+nc*.014,b0+nc*.018],[.0115,.0115,.0085,.0078,.004],8);P.append(Pezzo('lucina',VV,np.zeros((len(VV),2)),(FF,FF*0),np.repeat(wc[None],len(VV),0),None,'luce',1.,len(FF)));m['pezzi']=P;return m
def stoffe(quale):
    """divide i completi interi in jeans, camicia, giacca guardando l'immagine nel centro di ogni faccia"""
    im=np.asarray(Image.open(png('clothes/'+quale)).convert('RGB').resize((1024,1024))).astype(int)
    def cl(u):
        x,y=u[0],1-u[1];c=im[max(0,int(y*1024)-6):int(y*1024)+7,max(0,int(x*1024)-6):int(x*1024)+7].reshape(-1,3).mean(0)
        if c[2]-c[0]>15:return 'j'
        if quale.endswith('03'):return 'c'
        return 'c' if (x<.17 and .12<y<.17) or (x<.215 and .18<y<.22) or (.585<x<.69 and y<.30) or (.835<x<.96 and .25<y<.55) or (.61<x<.80 and .555<y<.63) else 'g'
    return cl
S3,S5=stoffe('male_casualsuit03'),stoffe('male_casualsuit05')
VESTI={'toigo_fisherman_sweater':('lana',.8,1300),'toigo_wool_pants':('tela',.45,650),'scailman_semitransparent_water_boots':('gomma',.10,1000),
 'male_casualsuit05':({'cerata':(lambda u:S5(u)=='g',.62,1500),'tela-camicia':(lambda u:S5(u)=='c',.6,260),'tela-jeans':(lambda u:S5(u)=='j',.5,600)},1,1),'male_casualsuit03':({'tela-camicia':(lambda u:S3(u)=='c',.75,900),'tela-jeans':(lambda u:S3(u)=='j',.55,600)},1,1),'shoes04':('cuoio',.5,500),'shoes06':('cuoio',.6,500)}

# ---------- atlante, taglio del nascosto, semplificazione, occlusione
AW,AH=2048,1024
def visibili(m):
    """toglie le facce che da fuori non si vedono (corpo sotto i vestiti, camicia sotto la giacca), con due anelli di margine per le pose"""
    P=m['pezzi'];V=[];T=[];O=[];k=0
    for p in P:
        V.append(p.V);T.append(p.T+k);O.append(np.full(len(p.T),p.nome in('capelli','laccio','ciglia','ciocche')));k+=len(p.V)
    V=np.concatenate(V);T=np.concatenate(T);O=np.concatenate(O);To=T[~O];k=0
    for p in P:
        p.N=norm(p.V,p.T);u=np.unique(p.T)
        if p.nome in('ciocche','capelli','laccio','cintura','occhi','ciglia','denti','giubbotto','fischietto','lucina'):continue
        r=raggi(V=V,T=To,P=p.V[u],N=p.N[u],raggi=np.array(26),lung=np.array(.3));vis=np.zeros(len(p.V),bool);vis[u]=r['vis']>.04
        if p.nome=='pelle':
            b=m['bocca'];vis|=(np.linalg.norm((p.V-b)*[1,1.1,.8],axis=1)<.042) # cavo della bocca: si vede quando si apre
            vis&=~((p.W[:,[BI[a+s] for a in('cos','gam','pie') for s in'SD']+[BI['bacino'],BI['vita']]].sum(1)>.5)) # gambe e pancia mai
        for _ in range(p.anelli):
            f=vis[p.T].any(1);vis[np.unique(p.T[f])]=True
        n0=len(p.T);p.tieni(vis[p.T].all(1));print('  ',p.nome,n0,'->',len(p.T))
def isole(p):
    """isole uv: insiemi di triangoli attaccati"""
    pa=np.arange(len(p.U))
    def f(a):
        while pa[a]!=a:pa[a]=pa[pa[a]];a=pa[a]
        return a
    for t in p.Tu.tolist():
        a=f(t[0])
        for x in t[1:]:
            b=f(x)
            if b!=a:pa[b]=a
    r=np.array([f(t[0]) for t in p.Tu]);return [np.flatnonzero(r==q) for q in np.unique(r)]
def pacchi(R,W,H):
    """impacca rettangoli (w,h) a profilo: ritorna posizioni e giri, o None"""
    prof=[[0,0,W]];out=[None]*len(R)
    for i in sorted(range(len(R)),key=lambda i:-max(R[i])):
        best=None
        for g in(0,1):
            w,h=R[i] if not g else R[i][::-1]
            for k in range(len(prof)):
                x=prof[k][0]
                if x+w>W:break
                y=0;l=w;j=k
                while l>0:y=max(y,prof[j][1]);l-=prof[j][2]-(max(0,x-prof[j][0]) if j==k else 0);j+=1
                if y+h<=H and (best is None or (y+h,x)<best[0]):best=((y+h,x),x,y,w,h,g)
        if best is None:return None
        _,x,y,w,h,g=best;out[i]=(x,y,g);np_=[]
        for a,b,c in prof:
            if a+c<=x or a>=x+w:np_.append([a,b,c]);continue
            if a<x:np_.append([a,b,x-a])
            if a+c>x+w:np_.append([x+w,b,a+c-x-w])
        np_.append([x,y+h,w]);prof=sorted(np_)
    return out
IMG={}
def immagine(p):
    if p.img not in IMG:
        a=np.asarray(Image.open(p.img).convert('RGBA')).astype(np.float32)/255;a=a.copy()
        if 'shoes06' in p.img: # via marchio ed etichetta: tela uguale a quella accanto
            h,w=a.shape[:2];f=lambda v,k:int(v*k)
            for x0,x1,y0,y1,dx,dy in((.44,.54,.775,.855,0,-.09),(.42,.60,.375,.475,0,-.11)):a[f(y0,h):f(y1,h),f(x0,w):f(x1,w)]=a[f(y0+dy,h):f(y0+dy,h)+f(y1,h)-f(y0,h),f(x0+dx,w):f(x0+dx,w)+f(x1,w)-f(x0,w)]
        IMG[p.img]=a
    return IMG[p.img]
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055)
def esad(h):return np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def tinta(rgb,col,forza=1.,gamma=1.,media=None):
    """ricolora tenendo le sole ombre e trame dell'immagine"""
    l=(lin(rgb)*[.30,.59,.11]).sum(-1);md=media or max(np.median(l[l>.004]),1e-4);k=np.clip((l/md)**gamma,.05,2.6);return rgb*(1-forza)+srgb(np.clip(lin(esad(col))*k[...,None],0,1))*forza
def colora(n,p,a):
    """tinte e correzioni di ogni ritaglio (a: rgba)"""
    c=a[...,:3]
    if p.nome=='occhi':l=c.mean(-1,keepdims=True);c=(c*.62+l*.38)*1.04
    elif p.nome=='toigo_fisherman_sweater':c=tinta(c,'#c9bfa6',1,.62)
    elif p.nome=='toigo_wool_pants':c=tinta(c,'#3a4048',1,1.1)
    elif p.tipo=='gomma':c=tinta(c,'#24352c',.92,.8)
    elif p.tipo=='cerata':c=tinta(c,'#d9a010',1,.85)
    elif p.nome.endswith('jeans'):c=tinta(c,'#2f4560' if n=='donna' else '#48678c',.55,1.)*(.8 if n=='donna' else .95)
    elif p.nome=='male_casualsuit03_tela-camicia':l=c.mean(-1,keepdims=True);r=np.clip((c[...,:1]-c[...,2:3])*3,0,1);c=srgb(lin(esad('#8fb0c8'))*(1-r)*(.35+1.1*np.clip(l*2.2,0,1))+lin(esad('#a83226'))*r*1.1)
    elif p.nome=='male_casualsuit05_tela-camicia':c=tinta(c,'#6b6f78',.75,.8)
    elif p.nome=='ciglia':c=c*.0+esad('#1c1410' if n!='uomo' else '#4a443e')
    elif p.tipo=='capelli':c={'uomo':lambda:tinta(c,'#6f6a64',.85,1.05),'donna':lambda:tinta(c,'#4a2f1f',.75,1.),'ragazzo':lambda:tinta(c,'#7a5430',.85,.95)}[n]()
    a=a.copy();a[...,:3]=np.clip(c,0,1);return a
def peli(a,m):
    """barba corta sale e pepe: migliaia di tratti lungo la discesa del viso"""
    h,w=m.shape[:2];b=m[...,0];gy,gx=np.gradient(sfoca(m[...,1],6));rg=np.random.default_rng(11);k=3;im=Image.new('RGBA',(w,h),(0,0,0,0));dr=ImageDraw.Draw(im,'RGBA');ys,xs=np.nonzero(b>.06);n=len(ys)//7;i=rg.integers(0,len(ys),n)
    base=a.copy();base[...,:3]*=(1-.34*np.clip(b,0,1)[...,None]*np.array([.8,1.,1.1]))
    for x,y in zip(xs[i],ys[i]):
        if rg.random()>b[y,x]*1.25:continue
        g=np.array([-gx[y,x],-gy[y,x]]);g/=max(np.linalg.norm(g),1e-9);t=rg.normal(0,.42);g=np.array([g[0]*math.cos(t)-g[1]*math.sin(t),g[0]*math.sin(t)+g[1]*math.cos(t)]);l=rg.uniform(5,13);v=rg.choice([.86,.74,.60,.42,.26],p=[.30,.28,.2,.13,.09])*rg.uniform(.85,1.1);c=(int(255*min(1,v*1.0)),int(255*min(1,v*.97)),int(255*min(1,v*.92)),int(rg.uniform(120,235)));dr.line((x,y,x+g[0]*l,y+g[1]*l),fill=c,width=1 if rg.random()<.7 else 2)
    t=np.asarray(im).astype(np.float32)/255;al=t[...,3:]*np.clip(b*1.4,0,1)[...,None];base[...,:3]=base[...,:3]*(1-al)+t[...,:3]*al;return base
def atlante(persone):
    """un foglio solo per tutti: ritaglia ogni isola con densita' propria, la ricolora e la incolla"""
    C=[]
    for n,m in persone.items():
        for p in m['pezzi']:
            if p.img is None:continue
            if p.nome in('giubbotto','laccio') and n!='uomo':continue # uguale per tutti
            sz=immagine(p).shape[0]
            for q in isole(p):
                for q in divide(p,q):
                    t=p.Tu[q];u=p.U[t];e1=u[:,1]-u[:,0];e2=u[:,2]-u[:,0];d1=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];A2=abs(d1).sum()/2
                    if A2<1e-9:continue
                    v=p.V[p.T[q]];A3=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1).sum()/2;lo=u.reshape(-1,2).min(0);hi=u.reshape(-1,2).max(0);C.append(dict(n=n,p=p,q=q,lo=lo,hi=hi,s=math.sqrt(A3/A2)*p.dens*p.dq(q) if hasattr(p,'dq') else math.sqrt(A3/A2)*p.dens))
    a,b=80,1400;best=None
    for _ in range(18):
        k=(a+b)/2;R=[]
        for c in C:w,h=(c['hi']-c['lo'])*c['s']*k;R.append((int(math.ceil(max(3,w)))+6,int(math.ceil(max(3,h)))+6))
        r=pacchi(R,AW,AH)
        if r:a=k;best=(k,R,r)
        else:b=k
    k,R,r=best;print('densita',round(k),'px/m a densita 1; isole',len(C),'pieno',round(sum(w*h for w,h in R)/AW/AH,2));F=np.zeros((AH,AW,4),np.float32);F[...,:3]=.35;F[...,3]=1
    for c,(w,h),(x,y,g) in zip(C,R,r):
        p=c['p'];im=immagine(p);S=im.shape[0];lo,hi=c['lo'],c['hi'];W0=w-6;H0=h-6;mu=(hi-lo)/np.array([W0,H0]);x0=lo[0]-3*mu[0];x1=hi[0]+3*mu[0];y0=lo[1]-3*mu[1];y1=hi[1]+3*mu[1]
        S2=im.shape[1];bx=(x0*S2,(1-y1)*S,x1*S2,(1-y0)*S);X0,Y0,X1,Y1=int(math.floor(bx[0]))-2,int(math.floor(bx[1]))-2,int(math.ceil(bx[2]))+2,int(math.ceil(bx[3]))+2
        cut=im[np.clip(np.arange(Y0,Y1),0,S-1)][:,np.clip(np.arange(X0,X1),0,S2-1)];M=Image.new('L',(X1-X0,Y1-Y0),0);dr=ImageDraw.Draw(M)
        for t in p.U[p.Tu[c['q']]]:dr.polygon([(a_*S2-X0,(1-b_)*S-Y0) for a_,b_ in t.tolist()],fill=255)
        mk=np.asarray(M.filter(ImageFilter.MaxFilter(3))).astype(np.float32)/255;cut=colora(c['n'],p,cut);st=None
        def per_pixel(att):return raster(np.stack([p.U[p.Tu[c['q']]][...,0]*S2-X0,(1-p.U[p.Tu[c['q']]][...,1])*S-Y0],-1),att[p.T[c['q']]],X1-X0,Y1-Y0)
        if p.nome=='giubbotto': # nastro rifrangente cucito davanti, sulle spalle e dietro: l'alfa lo dice allo shader
            q=np.nan_to_num(per_pixel(GIUB[0]),nan=9);xg,yg,zg=abs(q[...,0]),q[...,1],q[...,2];st=np.zeros(xg.shape,bool)
            for a0,a1,b0,b1,l in((.085,.235,.055,.105,1),(.085,.235,-.205,-.155,1),(.06,.20,.415,.465,-1),(.075,.175,.245,.295,0)):st|=(xg>a0)&(xg<a1)&(yg>b0)&(yg<b1)&((zg*l>0) if l else (zg>0))
            gx,gy=np.meshgrid(np.arange(X1-X0),np.arange(Y1-Y0));tr=.5+.5*np.cos((gx+gy)*.9)*np.cos((gx-gy)*.9);cut[st,:3]=(esad('#b9c0c4')*(.86+.14*tr[...,None]))[st]
        if getattr(p,'barba',None) is not None and p.U[p.Tu[c['q']]][...,0].mean()>.6 and len(c['q'])>800:cut=peli(cut,np.nan_to_num(per_pixel(np.c_[p.barba,p.V[:,1]]),nan=0))
        if p.tipo=='capelli':rgb=cut[...,:3];al=cut[...,3];mk2=mk*(al>.35)
        else:mk2=mk;al=np.ones(mk.shape,np.float32) if st is None else np.where(st,.0,1.).astype(np.float32)
        # riempie fuori dall'isola con i colori vicini, cosi' riduzione e compressione non sporcano i bordi
        rgb=cut[...,:3]*mk2[...,None];ww=mk2.copy();acc=rgb.copy();wa=ww.copy()
        for rr in(2,5,12,30):
            f=lambda z:np.asarray(Image.fromarray(z,'F').filter(ImageFilter.BoxBlur(rr)) if 0 else sfoca(z,rr));wb=f(ww);ab=np.stack([f(rgb[...,i]) for i in range(3)],-1);e=(wa<.5)&(wb>.004);acc[e]=ab[e]/wb[e][:,None];wa[e]=1
        e=wa<.5;acc[e]=(rgb.sum((0,1))/max(ww.sum(),1e-6))
        box=(bx[0]-X0,bx[1]-Y0,bx[2]-X0,bx[3]-Y0);out=np.stack([np.asarray(Image.fromarray(z.astype(np.float32),'F').resize((w,h),Image.LANCZOS if (bx[2]-bx[0])>w else Image.BICUBIC,box)) for z in(*[acc[...,i] for i in range(3)],al)],-1)
        if g:out=np.rot90(out,1)
        F[y:y+out.shape[0],x:x+out.shape[1]]=np.clip(out,0,1);c['m']=(lo,hi,x,y,w,h,g)
    return C,F
def sfoca(z,r):
    """media mobile quadrata, senza scipy"""
    def u(a):
        b=np.pad(a,((r+1,r),(0,0)),mode='edge') if 0 else np.pad(a,((r+1,r),(0,0)));c=np.cumsum(b,0);return (c[2*r+1:]-c[:-2*r-1])/(2*r+1)
    return u(u(z).T).T
def uvat(c,U):
    lo,hi,x,y,w,h,g=c['m'];a=(U-lo)/np.maximum(hi-lo,1e-9);px=3+a[:,0]*(w-6);py=3+(1-a[:,1])*(h-6)
    if g:px,py=py,w-px
    return np.c_[(x+px)/AW,(y+py)/AH]
def divide(p,q):
    """il cuoio capelluto sta sotto i capelli: ritaglio a parte con poca risoluzione"""
    if p.nome!='pelle':return [q]
    te=p.W[p.T[q]].mean(1)[:,BI['testa']]>.5
    if not te.any():return [q]
    k=te&p.sotto[p.T[q]].all(1);return [x for x in(q[~k],q[k]) if len(x)]
def prepara(n):
    """aggiunte dopo il montaggio: cuoio capelluto coperto, barba, densita' del foglio, taglio del nascosto"""
    m=assembla(n);P={p.nome:p for p in m['pezzi']};J=m['J'];pe=P['pelle'];ca=P['capelli'];den=P['denti'];m['bocca']=den.V[np.unique(den.T)].mean(0)+[0,0,.012]
    N=norm(pe.V,pe.T);W=pe.W;oc=(J['ocS']+J['ocD'])/2;te=np.flatnonzero((W[:,BI['testa']]>.5)&~((pe.V[:,2]>oc[2]-.045)&(pe.V[:,1]<oc[1]+.075)))
    r=raggi(V=ca.V,T=ca.T,O=pe.V[te]-N[te]*.012,E=N[te]);pe.sotto=np.zeros(len(pe.V),bool);pe.sotto[te]=np.nan_to_num(np.linalg.norm(r['H']-pe.V[te],axis=1),nan=9)<.06
    for p in m['pezzi']:p.anelli=2 if p.nome=='pelle' else 1
    if n=='uomo': # barba corta: la pelle si gonfia di qualche millimetro e il foglio prende i peli
        b=m['bocca'];q=pe.V-b;x=abs(q[:,0]);gu=ss(.078,.052,x)*0+1;f=ss(.030,.004,q[:,1]-.62*np.maximum(x-.018,0))*ss(-.080,-.052,q[:,2]);bocca=np.exp(-((q[:,0]/.024)**2+((q[:,1]+.001)/.0085)**2)**2);naso=ss(.013,.024,q[:,1])*ss(.022,.010,x);gola=ss(-.085,-.052,q[:,1]);f=f*(1-bocca)*(1-naso)*gola*(W[:,BI['testa']]>.35);pe.barba=np.clip(f,0,1)
        rg=np.random.default_rng(5);h=(.0022+.0050*ss(-.012,-.045,q[:,1]))*(.75+.5*rg.random(len(f)));pe.V=pe.V+N*(h*pe.barba)[:,None]+np.c_[0*h,-.35*h*pe.barba,0*h]
    def dq(q,p=pe):
        w=p.W[p.T[q]].mean((0,1));t=w[BI['testa']];ma=sum(w[BI[a+s]] for a in('man','dit','fal','pol') for s in'SD');u=p.U[p.Tu[q]].mean((0,1));c=immagine(p)[int((1-u[1])*2047),int(u[0]*2047)]
        if c[0]>.7 and c[1]<.45 and len(q)<1500:return .28 # interno della bocca
        return (.30 if p.sotto[p.T[q]].mean()>.95 else 2.1) if t>.4 else 1.15 if ma>.4 else .45
    pe.dq=dq;visibili(m);return m
def unisci(n,m,C):
    """vertici finali: (posizione, uv, ritaglio) uno per uno, piu' i due livelli di triangoli"""
    R=[];giu={}
    for p in m['pezzi']:
        K={};pos=[];uv=[];q=[]
        if p.img is None:ch=[(None,np.arange(len(p.T)))]
        elif p.nome in('giubbotto','laccio'):
            r=np.full(len(p.U),-1);cc=[c for c in C if c['p'].nome==p.nome]
            for k,c in enumerate(cc):r[np.unique(c['p'].Tu[c['q']])]=k
            ch=[(c,np.flatnonzero(r[p.Tu[:,0]]==k)) for k,c in enumerate(cc)]
        else:ch=[(c,c['q']) for c in C if c['p'] is p]
        T=[];A=[];UV=[]
        for k,(c,q) in enumerate(ch):
            for t,u in zip(p.T[q].tolist(),p.Tu[q].tolist()):
                z=[]
                for a,b in zip(t,u):
                    if (a,b,k) not in K:K[(a,b,k)]=len(A);A.append(a);UV.append((k,b))
                    z.append(K[(a,b,k)])
                if len(set(z))==3:T.append(z)
        A=np.array(A,int);UV=np.array(UV,int).reshape(-1,2);uu=np.zeros((len(A),2))
        for k,(c,q) in enumerate(ch):
            i=UV[:,0]==k
            if c is None:
                xy=TOPPE[p.nome];u=p.U[UV[i,1]];uu[i]=(np.array(xy[:2])+[xy[2]/2,xy[3]/2])/[AW,AH] if p.nome!='cintura' else np.c_[(xy[0]+3+(u[:,0]*60)%(xy[2]-6))/AW,(xy[1]+2+u[:,1]/max(u[:,1].max(),1e-6)*(xy[3]-4))/AH]
            else:uu[i]=uvat(c,p.U[UV[i,1]])
        V=p.V[A];N=p.N[A];z=np.zeros((len(A),3));R.append(dict(p=p,V=V,N=N,U=uu,W=p.W[A],T=np.array(T,int),m1=p.m1[A] if p.m1 is not None else z,m2=p.m2[A] if p.m2 is not None else z,A=A))
    # livelli: numero di triangoli per parte
    J=[]
    for r in R:
        p=r['p'];e=float((r['V'].max(0)-r['V'].min(0)).max());n0=p.n if p.n else NPELLE[n];n1=max(int(n0*LONT.get(p.tipo,.22)),0 if p.tipo=='plastica' else 24)
        at=np.c_[r['U']*[AW,AH]/900/e,r['N']];lk=None
        if p.nome=='pelle':q=r['V']-m['bocca'];lk=(((q[:,0]/.036)**2+(q[:,1]/.017)**2<1)&(q[:,2]>-.02)|(np.linalg.norm(r['m2'],axis=1)>.0016)).astype(int).tolist()
        J.append(dict(lock=lk,p=r['V'].ravel().round(6).tolist(),a=at.ravel().round(5).tolist(),k=5,w=[.7,.7,.12,.12,.12],i=r['T'].ravel().tolist(),n=[n0,n1],err=.5))
    for r,l in zip(R,sempl(J)):r['L']=[np.array(x,int).reshape(-1,3) for x in l]
    return R
NPELLE=dict(uomo=4300,donna=4100,ragazzo=4100);LONT=dict(plastica=.01,luce=.4,pelle=.24,lana=.26,tela=.24,cerata=.24,gomma=.24,nylon=.20,cinghie=.3,capelli=.42,occhio=.2,cuoio=.2,denti=.4)
TOPPE={}
def pacco(a):
    import zlib,base64
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d=np.diff(a,axis=0,prepend=0);z=np.where(d>=0,d*2,-d*2-1);b=1
    while z.max()>=256**b:b+=1
    s=b''.join(((z[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def esporta(n,m,R):
    """tutti i pezzi in un solo elenco di vertici: usati dal livello vicino, poi occlusione e numeri interi"""
    V=[];N=[];U=[];W=[];M1=[];M2=[];K=[];L0=[];L1=[];gr={};o=0
    for r in R:
        us=np.unique(np.concatenate([x.ravel() for x in r['L']]));mp=np.full(len(r['V']),-1);
        # ordine di prima comparsa: differenze piccole, file piu' leggero
        _,i=np.unique(r['L'][0].ravel(),return_index=True);ordn=r['L'][0].ravel()[np.sort(i)];ordn=np.r_[ordn,np.setdiff1d(us,ordn)];mp[ordn]=np.arange(len(ordn))+o
        for k,Q in(('V',V),('N',N),('U',U),('W',W),('m1',M1),('m2',M2)):Q.append(r[k][ordn])
        K.append(np.full(len(ordn),TIPI[r['p'].tipo]));a0=sum(len(x) for x in L0);a1=sum(len(x) for x in L1);L0.append(mp[r['L'][0]]);L1.append(mp[r['L'][1]]);gr[r['p'].nome]=[a0*3,len(r['L'][0])*3,a1*3,len(r['L'][1])*3];o+=len(ordn)
    V,N,U,W,M1,M2,K=[np.concatenate(x) for x in(V,N,U,W,M1,M2,K)];L0=np.concatenate(L0);L1=np.concatenate(L1)
    op=np.isin(K[L0[:,0]],[TIPI['occhio']],invert=True);cg=gr['ciglia'];op[cg[0]//3:(cg[0]+cg[1])//3]=False;T0=L0[op] # i capelli fanno ombra come un guscio, occhi e ciglia no
    A=raggi(V=V,T=T0,P=V,N=N,raggi=np.array(72),lung=np.array(.28))['ao'];A=np.where(K==TIPI['occhio'],np.maximum(A,.62),np.where(K==TIPI['denti'],A*.7,A));A=np.where(K==TIPI['capelli'],.55+.45*A,np.where(K==TIPI['pelle'],.22+.78*A,A));A=np.clip((A-.12)/.80,.06,1)
    lo,hi=V.min(0),V.max(0);i4=np.argsort(-W,1)[:,:4];w4=np.take_along_axis(W,i4,1);w4[w4<.02]=0;w4/=w4.sum(1,keepdims=True);q4=np.round(w4*255).astype(int);q4[:,0]+=255-q4.sum(1);i4=np.where(q4>0,i4,0);J=m['J'];sm=max(abs(M1).max(),abs(M2).max())
    js={b:J[b].round(4).tolist() for b,_ in OSSA};js['asse']=(J['asse']/np.linalg.norm(J['asse'])).round(4).tolist()
    for a in('punta','ocS','ocD','testa_su','punta_pie'):js[a]=J[a].round(4).tolist()
    js['bocca']=m['bocca'].round(4).tolist()
    d=dict(n=len(V),lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),sm=round(float(sm),5),p=pacco(np.round((V-lo)/(hi-lo)*16383)),q=pacco(np.round(N*63)),u=pacco(np.round(U*[AW*4-1,AH*4-1])),c=pacco(np.c_[np.round(A*255),K]),b=pacco(i4),w=pacco(q4),m=pacco(np.round(np.c_[M1,M2]/sm*127)),i=pacco(L0.reshape(-1,1)),l=pacco(L1.reshape(-1,1)),gruppi=gr,giunti=js)
    print(n,'vertici',len(V),'triangoli',len(L0),len(L1),{a:(b[1]//3,b[3]//3) for a,b in gr.items()},'KB',{k:len(json.dumps(v))//1024 for k,v in d.items()});return d
if len(sys.argv)>2 and sys.argv[2]=='anteprima2':
    out={}
    for n in (sys.argv[4].split(',') if len(sys.argv)>4 else CHI):
        m=assembla(n);l=[]
        for p in m['pezzi']:
            idx={};vv=[];tt=[]
            for a,b in zip(p.T.ravel().tolist(),p.Tu.ravel().tolist()):
                if (a,b) not in idx:idx[(a,b)]=len(vv);vv.append([*p.V[a],*p.U[b]])
                tt.append(idx[(a,b)])
            l.append(dict(k=p.nome,tex=p.img[len(D)+1:] if p.img else '',v=np.round(np.array(vv),5).ravel().tolist(),i=tt))
        out[n]=dict(parti=l,giunti={k:np.round(a,4).tolist() for k,a in m['J'].items()});print(n,{p.nome:len(p.T) for p in m['pezzi']})
    json.dump(out,open(sys.argv[3],'w'));sys.exit()

def toppe(F):
    """angolo riservato del foglio: trama della cinghia e bianco dei denti"""
    x,y=0,AH-20;w,h=128,20;yy,xx=np.mgrid[0:h,0:w];t=.5+.5*np.sin(xx*1.57)*np.sin(yy*3.14*.9);b=np.clip(1-abs(yy-h/2+.5)/(h/2),0,1);c=esad('#d9d4c6')*(.70+.22*t[...,None]*.5+.22*ss(0,.25,b)[...,None]);F[y:y+h,x:x+w,:3]=c;F[y:y+h,x+w:x+w+16,:3]=esad('#cfc6b2');F[y:y+h,:x+w+16,3]=1;F[y:y+h,x+w+16:x+w+32,:3]=esad('#e8e4d8');F[y:y+h,x+w+32:x+w+48,:3]=esad('#f0f0ea');F[y:y+h,:x+w+48,3]=1;TOPPE.update(cintura=(x,y,w,h),denti=(x+w,y,16,h),fischietto=(x+w+16,y,16,h),lucina=(x+w+32,y,16,h))
if __name__=='__main__':
    AH_=AH;pr={n:prepara(n) for n in CHI};AH=AH_-20;C,F=atlante(pr);AH=AH_;F=np.r_[F,np.zeros((20,AW,4),np.float32)];F[...,3][AH-20:]=1;toppe(F)
    out={'ossa':[b for b,_ in OSSA],'tipi':TIPI};ov=[]
    for n,m in pr.items():out[n]=esporta(n,m,unisci(n,m,C))
    json.dump(out,open(sys.argv[2],'w'),separators=(',',':'));im=Image.fromarray(np.round(np.clip(F,0,1)*255).astype(np.uint8),'RGBA');im.save(D+'/foglio.png');im.save(sys.argv[3],quality=int(os.environ.get('Q','80')),alpha_quality=70,method=6);print(os.path.getsize(sys.argv[2])//1024,'KB dati',os.path.getsize(sys.argv[3])//1024,'KB foglio')
