"""Fogli e geometria di un personaggio: python3 umani_fogli.py CARTELLA NOME '{...}' (chiamato da umani.py). Scrive um_NOME.json, um_NOME_p.webp (pelle), _pn, _v (vestiti), _vn, _c (peli con trasparenza) nella cartella del gioco."""
import sys,json,base64,zlib,os,colorsys,numpy as np;from PIL import Image,ImageFilter
OUT,NOME,C=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]);D=os.environ.get('MH','/usr/share/makehuman/data')+'/';Q=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/um_'+NOME
z=np.load(OUT+f'/{NOME}_parti.npz');parti=[str(x) for x in z['nomi']]
def pacco(a):
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d=np.diff(a,axis=0,prepend=0);v=np.where(d>=0,d*2,-d*2-1);b=1
    while v.max()>=256**b:b+=1
    s=b''.join(((v[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
ap=lambda f:Image.open(D+f)
sfo=lambda a,r:np.asarray(Image.fromarray(np.clip(a*255,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(r))).astype('f4')/255
def sv(im,s,v,m=(1,1,1)):  # come il nodo Tinta/Saturazione di Blender, su valori lineari
    a=np.asarray(im.convert('RGB')).astype('f4')/255;l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);mx=l.max(2,keepdims=True);l=mx-(mx-l)*s;l=np.clip(l*v*np.array(m,'f4'),0,1);return np.where(l<=.0031308,l*12.92,1.055*l**(1/2.4)-.055)
def rilievo(a,k,r0,r1):  # pendenze dal chiaroscuro fine della foto
    g=a.mean(2);h=sfo(g,r0)-sfo(g,r1);return np.clip(.5-np.gradient(h,axis=1)*k,0,1),np.clip(.5+np.gradient(h,axis=0)*k,0,1)
# ── pelle
pe=ap(f'skins/textures/{C["pelle"]}.png').convert('RGB');a=np.asarray(pe).astype('f4')/255;nx,ny=rilievo(a,5.5,.7,9);ru=np.clip(.56-(a.mean(2)-sfo(a.mean(2),14))*1.6,0,1)
from PIL import ImageDraw
# si tiene solo la pelle che si vede (viso, collo, mani): il resto del foglio diventa tinta unita. Meno arancio, cuoio capelluto del colore dei capelli
L_=a.shape[0];ma=Image.new('L',(L_//2,L_//2),0);dr=ImageDraw.Draw(ma);U_=z['pelle/U'];[dr.polygon([(float(U_[i,0]%1.0000001)*L_/2,float(1-U_[i,1])*L_/2) for i in t],fill=255) for t in z['pelle/T']]
ma=np.asarray(ma.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3)).resize((L_,L_))).astype('f4')[...,None]/255;lu=(a@np.array([.3,.59,.11],'f4'))[...,None];xx=np.linspace(0,1,L_,dtype='f4')[None,:,None];yy=xx.transpose(1,0,2)
cu_=np.clip((.52-lu)/.16,0,1)*np.clip((.83+.11*(abs(yy-.515)>.165)-xx)/.04,0,1)*np.clip((xx-.62)/.02,0,1)*(yy>.17)*(yy<.855);a=a*(1-cu_)+(np.clip(lu*1.25+.10,0,1)*np.array([1,.95,.88],'f4') if not C.get('calvo') else np.array(np.median(a[int(L_*.40):int(L_*.46),int(L_*.77):int(L_*.80)].reshape(-1,3),0)*1.02,'f4')*(1+.05*(sfo(np.random.default_rng(2).random((L_,L_)).astype('f4'),9)-.5)[...,None]*6))*cu_
if C.get('lentiggini'):
    g=np.random.default_rng(8);k=np.zeros((L_,L_),'f4');n=1100;yy_=(.515+g.normal(0,.085,n))*L_;xx_=(.855+g.normal(0,.030,n))*L_
    for y,x in zip(yy_,xx_):
        r=g.uniform(.9,2.6)*L_/2048;y0,x0=int(y),int(x);w=int(r*2.5)+1;Y,X_=np.mgrid[y0-w:y0+w+1,x0-w:x0+w+1]
        if y0-w<0 or x0-w<0 or y0+w>=L_ or x0+w>=L_:continue
        k[y0-w:y0+w+1,x0-w:x0+w+1]=np.maximum(k[y0-w:y0+w+1,x0-w:x0+w+1],np.exp(-((Y-y)**2+(X_-x)**2)/(r*r))*g.uniform(.25,.75))
    a=a*(1-k[...,None]*np.array([.22,.42,.52],'f4'))
if 1:pass;lu=(a@np.array([.3,.59,.11],'f4'))[...,None]
a=np.clip((lu+(a-lu)*C.get('satp',.66))*np.array(C.get('tpel') or [1.045,1.055,1.07],'f4'),0,1);me=(a*ma).sum((0,1))/ma.sum();a=a*ma+me*(1-ma);pe=Image.fromarray((a*255).astype('u1'));H=pe.size[0];pe.resize((1536,1536),Image.LANCZOS).save(Q+'_p.webp',quality=86,method=6)
Image.fromarray((np.stack([nx,ny,ru],2)*255).astype('u1')).resize((1024,1024),Image.LANCZOS).save(Q+'_pn.webp',quality=84,method=6)
# ── vestiti: 2048 a quarti (maglia, grembiule, scarpe, occhi e denti)
V=np.zeros((2048,2048,3),'f4')+.3;N=np.zeros((1024,1024,3),'f4')+[.5,.5,.85];UV={}
def quarto(nome,im,nor,x,y,l,ru):
    V[y:y+l,x:x+l]=np.asarray(Image.fromarray((np.clip(im,0,1)*255).astype('u1')).resize((l,l),Image.LANCZOS)).astype('f4')/255;h=l//2;q=N[y//2:y//2+h,x//2:x//2+h]
    if nor is not None:n=np.asarray(nor.convert('RGB').resize((h,h),Image.LANCZOS)).astype('f4')/255;q[...,0]=n[...,0];q[...,1]=n[...,1]
    q[...,2]=ru;UV[nome]=(x/2048,1-(y+l)/2048,l/2048)
NE=C.get('neutri');Y_,X_=np.mgrid[0:1024,0:1024].astype('f4')
for k,n in enumerate(C['vesti']):
    f=f'clothes/{n}/{n}';t=C['tinte'].get(n,[1,1,[1,1,1]]);im=sv(ap(f+'_diffuse.png'),t[0],t[1],t[2] if len(t)>2 else (1,1,1));ao=f+'_ao.png'
    if os.path.exists(D+ao):im=im*(.35+.65*np.asarray(ap(ao).convert('L').resize(im.shape[1::-1])).astype('f4')/255)[...,None]
    if NE:  # stoffe grigie, tinte dal gioco: maglia a coste, tela, cuoio
        no=np.asarray(ap(f+'_normal.png').convert('RGB').resize((1024,1024))).astype('f4')/255 if os.path.exists(D+f+'_normal.png') else np.zeros((1024,1024,3),'f4')+[.5,.5,1]
        ao_=np.asarray(ap(ao).convert('L').resize((1024,1024))).astype('f4')/255 if os.path.exists(D+ao) else np.ones((1024,1024),'f4')
        if k==0:  # coste inglesi: colonne di maglie a V
            c_=np.abs(((X_/12)%1)-.5)*2;h=np.clip(1-c_**2.2,0,1)*(.80+.20*np.cos((Y_/6.5+c_*.55)*2*np.pi));g=(.60+.34*h)*(.50+.50*ao_)*(1+.05*(sfo(np.random.default_rng(5).random((1024,1024)).astype('f4'),14)-.5)*8)
            n0_=no;g0=g;no=np.stack([np.clip(no[...,0]-np.gradient(h,axis=1)*.95,0,1),np.clip(no[...,1]+np.gradient(h,axis=0)*.75,0,1),no[...,2]],2)
        if k or 'male_worksuit01' not in C['vesti']:
            l=np.asarray(ap(f+'_diffuse.png').convert('L').resize((1024,1024))).astype('f4')/255;m_=l[l>.12];q=l/max(.05,np.median(m_));g_=np.clip((.55 if n.startswith('shoes') else .70)*(1+(q-1)*(.7 if n.startswith('shoes') else 1.0)),.03,1)*(.55+.45*ao_)
            if k==0:mj=(np.arange(1024)[:,None]>1024*(1-.598))&(np.arange(1024)[None]<1024*.735);g=np.where(mj,g_,g0);no=np.where(mj[...,None],n0_,no)
            else:g=g_
        quarto(n,np.repeat(g[...,None],3,2),Image.fromarray((np.clip(no,0,1)*255).astype('u1')),*((0,1024,512) if n.startswith('shoes') else (0,0,1024) if k==0 else (1024,0,1024)),.42 if n.startswith('shoes') else .93 if k==0 else .80);continue
    quarto(n,im,ap(f+'_normal.png') if os.path.exists(D+f+'_normal.png') else None,0 if k==0 else 0,0 if k==0 else 1024,1024 if k==0 else 512,.88 if k==0 else .5)
def tela(col,L=1024,seme=3):  # tela di cotone cerata: trama, cuciture doppie, orli, macchie d'uso
    g=np.random.default_rng(seme);y,x=np.mgrid[0:L,0:L].astype('f4');tr=.5+.25*np.sin(x*2*np.pi/4)*np.sign(np.sin(y*2*np.pi/8+np.pi*(x//4)))+.25*np.sin(y*2*np.pi/4);f=sfo(g.random((L,L)),2);m=np.zeros((L,L),'f4')
    for s,k in((6,.2),(28,.5),(90,1.)):q=sfo(g.random((L,L)),min(s,60));q=(q-q.mean())/q.std();m+=k*q
    m/=1.3;h=tr*.35+f*.4;c=np.array(col,'f4')*(1+.10*m[...,None]+.16*(tr[...,None]-.5)+.12*(f[...,None]-f.mean())*4);c*=1-.22*np.clip(m[...,None]-.9,0,1)
    def cucitura(p,oriz,a,b):  # punti chiari
        for d in(0,9):
            q=int(p*L)+d
            for i in range(int(a*L),int(b*L),13):
                s=(slice(q,q+2),slice(i,i+8)) if oriz else (slice(i,i+8),slice(q,q+2));c[s]=np.array([.62,.58,.44]);h[s]+=1.1
    return c,h,cucitura
c,h,cu=tela((.205,.245,.175))
W=768
for r in((14/1024,1,0,.745),(1-26/1024,1,0,.745),(12/1024,0,0,1),(.745-26/1024,0,0,1)):cu(*r)
# tasca nel riquadro a destra: orlo in alto, cucitura al centro
for r in((1-(.47-.012),1,.76,.995),(1-(.02+.014),1,.76,.995),(.762,0,.53,.98),(.984,0,.53,.98),(.873,0,.53,.98)):cu(*r)
gx=np.clip(.5-np.gradient(h,axis=1)*.22,0,1);gy=np.clip(.5+np.gradient(h,axis=0)*.22,0,1);n_=0
if NE:  # berretto: coste fitte, risvolto con l'ombra della piega
    y,x=np.mgrid[0:512,0:512].astype('f4');c_=np.abs(((x*56/512)%1)-.5)*2;h=np.clip(1-c_**2,0,1)*(.82+.18*np.cos((y/5+c_*.5)*2*np.pi));t=1-y/512;g=(.56+.36*h)*(1-.45*np.exp(-((t-.27)/.012)**2))
    if C.get('tela'):f3=sfo(np.random.default_rng(9).random((512,512)).astype('f4'),6);h=.5+.5*np.sin(x*1.9)*np.sin(y*1.9)*.25+(f3-.5)*1.5;g=(.80+.06*(h-.5))*(1-.25*np.exp(-((t-.27)/.010)**2)*(C.get('tela')==2))
    quarto('berretto',np.repeat(g[...,None],3,2),Image.fromarray((np.stack([np.clip(.5-np.gradient(h,axis=1)*.8,0,1),np.clip(.5+np.gradient(h,axis=0)*.6,0,1),h*0+1],2)*255).astype('u1')),1024,1536,512,.95)
    # lana a coste per colli e sciarpe, campioni di colore pieno per gli accessori
    c2=np.abs(((x*30/512)%1)-.5)*2;h2=np.clip(1-c2**2.2,0,1)*(.80+.20*np.cos((y/7+c2*.55)*2*np.pi));quarto('collo_',np.repeat((.58+.36*h2)[...,None],3,2),Image.fromarray((np.stack([np.clip(.5-np.gradient(h2,axis=1)*.9,0,1),np.clip(.5+np.gradient(h2,axis=0)*.7,0,1),h2*0+1],2)*255).astype('u1')),1024,1024,512,.93)
    w3=np.sin(x*1.3)*np.sin(y*1.3);f3=sfo(np.random.default_rng(6).random((512,512)).astype('f4'),10);quarto('sciarpa',np.repeat((.72+.10*w3+(f3-.5)*1.2)[...,None],3,2),Image.fromarray((np.stack([.5+.10*np.cos(x*1.3)*np.sin(y*1.3),.5+.10*np.sin(x*1.3)*np.cos(y*1.3),x*0+1],2)*255).astype('u1')),512,1536,512,.95)
    SM=np.zeros((512,512,3),'f4')
    for k_,h_ in enumerate(('d8641e','121416','2a2f34','1b1e22','b8281a','d2ac7c')):r_=7-k_//8;SM[r_*64:r_*64+64,(k_%8)*64:(k_%8)*64+64]=[int(h_[i:i+2],16)/255 for i in(0,2,4)]
    quarto('accessori',SM,None,1536,1024,512,.42)
    if C.get('grembiule'):quarto('grembiule',c/c.mean()*.62,Image.fromarray((np.stack([gx,gy,gx*0+1],2)*255).astype('u1')),1024,0,1024,.88)
else:quarto('grembiule',c,Image.fromarray((np.stack([gx,gy,gx*0+1],2)*255).astype('u1')),1024,0,1024,.90)
e=ap(f'eyes/materials/{C["iride"]}_eye.png');ea=np.asarray(e.convert('RGBA')).astype('f4')/255;quarto('occhi',ea[...,:3],None,512,1024,512,.08)
t=[f for f in os.listdir(D+'teeth/materials') if f.endswith('.png')];quarto('denti',np.asarray(ap('teeth/materials/'+t[0]).convert('RGB').resize((512,512))).astype('f4')/255 if t else np.ones((8,8,3))*.8,None,0,1536,256,.3)
Image.fromarray((V*255).astype('u1')).save(Q+'_v.webp',quality=86,method=6);Image.fromarray((N*255).astype('u1')).save(Q+'_vn.webp',quality=86,method=6)
# ── peli: capelli, barba, ciglia, sopracciglia in un foglio con la trasparenza
P=np.zeros((1024,1024,4),'f4')
def pelo(nome,im,x,y,w,h_,col=None,sv_=None):
    al=np.asarray(im.convert('RGBA'))[...,3].astype('f4')/255
    if nome=='sopracciglia':al=np.clip(al*1.25,0,1)**.62
    if sv_:r=sv(im,*sv_)
    elif col:r=np.zeros((*al.shape,3),'f4')+np.array(col,'f4')
    else:r=np.asarray(im.convert('RGB')).astype('f4')/255
    # il colore si allarga dove e' trasparente, se no i bordi vengono neri
    q=r*al[...,None];m=al.copy()
    for s in(2,6,20):b=np.stack([sfo(q[...,k],s) for k in range(3)],2);w_=sfo(m,s)[...,None];r=np.where((al>.35)[...,None],r,np.where(w_>.01,b/np.maximum(w_,.01),r))
    k=np.dstack([r,al]);k=np.stack([np.asarray(Image.fromarray(np.clip(k[...,i]*255,0,255).astype('u1')).resize((w,h_),Image.LANCZOS)) for i in range(4)],2).astype('f4')/255;P[y:y+h_,x:x+w]=k;UV[nome]=(x/1024,1-(y+h_)/1024,w/1024,h_/1024)
pelo('barba',Image.open(OUT+f'/{NOME}_ciocche.png') if os.path.exists(OUT+f'/{NOME}_ciocche.png') else Image.new('RGBA',(8,8)),0,512,1024,512)
if C.get('tbarba'):q=P[512:1024,:,:3];q[:]=np.clip((q/.50)*np.array(C['tbarba'],'f4'),0,1)
if C['capelli']:pelo('capelli',ap(C['capelli']+'_diffuse.png'),0,0,512,512,sv_=C['tcap'])
pelo('sopracciglia',ap(C['ciglia']+'.png'),512,0,256,256,col=C.get('csop',(.47,.45,.42)));pelo('ciglia',ap('eyelashes/eyelashes02/eyelashes02.png'),768,0,256,256,col=(.12,.09,.07))
Image.fromarray((np.clip(P,0,1)*255).astype('u1'),'RGBA').save(Q+'_c.webp',quality=86,method=6,exact=True)
# ── geometria: gruppi per materiale
GR={'pelle':['pelle'],'vesti':[n for n in C['vesti']]+['grembiule','lacci','tasca','berretto','collo_','sciarpa','accessori','denti'],'peli':['capelli','barba','sopracciglia','ciglia'],'occhi':['occhi'],'montatura':['montatura'],'lenti':['lenti']};J={'giunti':json.loads(str(z['gi'])),'occhi':z['occhi'].round(5).tolist(),'g':{}}
for g,L in GR.items():
    L=[p for p in L if p in parti]
    if not L:continue
    o=0;A={k:[] for k in('V','N','U','B','W','T','ao')};M={}
    for p in L:
        q={k:z[f'{p}/{k}'] for k in A};u=q['U'].copy();r=UV.get('grembiule' if p in('lacci','tasca') else p)
        # peli: la radice in ombra, la punta in luce (i raggi fra le ciocche darebbero solo nero)
        if p=='barba':q['ao']=.50+.50*np.clip(1-u[:,1],0,1)**.7
        if p in('sopracciglia','ciglia','denti'):q['ao']=np.full(len(u),.9 if p!='denti' else .45)
        if r and g!='pelle':
            if p in('capelli','denti') :u=u%1.0000001
            if p in('capelli','sopracciglia','ciglia','barba') :u=np.clip(u,.002,.998)
            u=u*[r[2],r[3] if len(r)>3 else r[2]]+[r[0],r[1]]
        t_=q['T'];vm=q['V'][t_]
        if p=='capelli' and 'short04' in C['capelli']:f_=np.clip((q['V'][:,2]-.07)/.05,0,1)[:,None];q['V']=q['V']+q['N']*(.0012+.0042*f_)+np.array([0,.0022,.0012],'f4')*f_  # la fronte non deve bucare la calotta
        if p=='capelli' and 'short04' in C['capelli']:q['T']=t_[~((q['U'][t_][:,:,1].max(1)<.6)&(vm[:,:,2].max(1)>.112)&(vm[:,:,1].min(1)<1.705))]  # ciocche sciolte sulla fronte: farebbero una riga dura
        if p=='lacci':q['T']=t_[~((vm[:,:,1].min(1)>1.452)&(vm[:,:,2].max(1)<.10))]  # dietro il collo il laccio sta sotto il colletto
        if p=='occhi':  # via la cornea trasparente: il lucido lo fa il materiale
            al=ea[...,3];h=al.shape[0];s=lambda t:al[np.clip(((1-q['U'][t,1])*h).astype(int),0,h-1),np.clip((q['U'][t,0]*h).astype(int),0,h-1)];q['T']=q['T'][s(q['T'][:,0])+s(q['T'][:,1])+s(q['T'][:,2])>1.5]
        for k in A:A[k].append(u if k=='U' else q[k]+o if k=='T' else q[k])
        for f in z.files:
            if f.startswith(p+'/m/'):M.setdefault(f.split('/')[-1],[]).append((o,z[f]))
        o+=len(u)
    V_=np.concatenate(A['V']);lo,hi=V_.min(0),V_.max(0);w=np.round(np.concatenate(A['W'])*255)
    d=dict(lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((V_-lo)/(hi-lo)*65535)),q=pacco(np.round(np.concatenate(A['N'])*127)),u=pacco(np.round(np.clip(np.concatenate(A['U']),0,1)*65535)),b=pacco(np.concatenate(A['B'])),w=pacco(w),a=pacco(np.round(np.concatenate(A['ao'])*255)),i=pacco(np.concatenate(A['T']).ravel()))
    if M:
        d['m']={}
        for k,l in M.items():
            D_=np.zeros_like(V_)
            for o_,x in l:D_[o_:o_+len(x)]=x
            j=np.flatnonzero(np.abs(D_).max(1)>4e-5)
            if len(j):d['m'][k]=dict(j=pacco(j),d=pacco(np.round(D_[j]*20000)))
    J['g'][g]=d;print(g,len(V_),'vertici',len(d['i']['d'])//1024,'KB indici')
if NE:
    B=lambda n:[round(x,6) for x in(UV[n][0],UV[n][1],UV[n][2],UV[n][2])];s0=UV[C['vesti'][0]];T_=[['maglia',*B(C['vesti'][0])]]
    T_.append(['calzoni',*(B('male_worksuit01') if 'male_worksuit01' in C['vesti'] else [s0[0],s0[1],s0[2]*.735,s0[2]*.598])]);T_+=[['stivali',*B(C['vesti'][-1])],['berretto',*B('berretto')]]
    for n,k in(('collo_','collo'),('sciarpa','sciarpa'),('grembiule','grembiule')):
        if n in parti:T_.append([k,*B(n)])
    J['tinte']=T_
json.dump(J,open(Q+'.json','w'),separators=(',',':'));print({f:os.path.getsize(Q+f)//1024 for f in('.json','_p.webp','_pn.webp','_v.webp','_vn.webp','_c.webp')},'KB')
