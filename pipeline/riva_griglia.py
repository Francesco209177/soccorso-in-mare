"""Dove si cammina nel porto: legge porto.json, segue il pavimento dalla banchina e scrive riva.json (quota per cella, acqua, muri).
Uso: python riva_griglia.py <porto.json> <riva.json> [immagine di prova]"""
import sys,json,zlib,base64,math
import numpy as np
from collections import deque
X0,X1,Z0,Z1,P=-96.,96.,-70.,66.,.25
NX,NZ=int((X1-X0)/P),int((Z1-Z0)/P);DY,Y0,NY=.1,-.6,130
def unpack(o):
    B=np.frombuffer(zlib.decompress(base64.b64decode(o['d']),-15),np.uint8);n,c,b=o['n'],o['c'],o['b'];R=np.zeros((n,c),np.int64)
    for k in range(c):
        z=np.zeros(n,np.int64)
        for q in range(b):z|=B[(q*c+k)*n:(q*c+k)*n+n].astype(np.int64)<<(8*q)
        R[:,k]=np.cumsum((z>>1)^-(z&1))
    return R
J=json.load(open(sys.argv[1]));V=np.zeros((NY,NZ,NX),bool);FL=[] # pieno a voxel; pavimenti (cella, quota)
def campioni(T,passo):
    a=np.linalg.norm(T-np.roll(T,1,1),axis=2).max(1);out=[]
    for lo,hi in((0,passo),(passo,2*passo),(2*passo,4*passo),(4*passo,8*passo),(8*passo,16*passo),(16*passo,40*passo),(40*passo,120*passo)):
        t=T[(a>lo)&(a<=hi)]
        if not len(t):continue
        n=max(1,int(math.ceil(hi/passo)));u,v=np.meshgrid(np.arange(n+1)/n,np.arange(n+1)/n);k=u+v<=1.0001;u,v=u[k],v[k]
        for i in range(0,len(t),max(1,400000//len(u))):
            q=t[i:i+max(1,400000//len(u))];yield (q[:,None,0]*(1-u-v)[None,:,None]+q[:,None,1]*u[None,:,None]+q[:,None,2]*v[None,:,None]).reshape(-1,3),np.repeat(np.arange(len(q)),len(u)),q
for o in J[1:]:
    if o['m'] not in('porto','minuto','colline'):continue
    lo,hi=np.array(o['lo']),np.array(o['hi']);p=lo+(hi-lo)*unpack(o['p'])/65535.;I=unpack(o['i'])[:,0].reshape(-1,3);T=p[I]
    a,b=T.min(1),T.max(1);T=T[(b[:,0]>X0)&(a[:,0]<X1)&(b[:,2]>Z0)&(a[:,2]<Z1)&(a[:,1]<Y0+NY*DY)&(b[:,1]>Y0)]
    for Q,ti,q in campioni(T,.09):
        i=((Q[:,0]-X0)/P).astype(int);j=((Q[:,2]-Z0)/P).astype(int);k=((Q[:,1]-Y0)/DY).astype(int);ok=(Q[:,0]>X0)&(Q[:,2]>Z0)&(i<NX)&(j<NZ)&(k>=0)&(k<NY);V[k[ok],j[ok],i[ok]]=True
        n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12);su=(np.abs(n[:,1])>.62)[ti]&ok;FL.append(np.c_[j[su]*NX+i[su],Q[su,1]])
F=np.concatenate(FL);F=F[np.lexsort((F[:,1],F[:,0]))];c=F[:,0].astype(int);st=np.searchsorted(c,np.arange(NX*NZ+1))
print('celle',NX,NZ,'pavimenti',len(F))
H=np.full(NX*NZ,np.nan);S=[]
def pav(cella,h,su=.34,giu=.42):  # la quota piu' alta raggiungibile da h, con spazio per una persona sopra
    f=F[st[cella]:st[cella+1],1];f=f[(f<h+su)&(f>h-giu)]
    if not len(f):return None
    y=f.max();j,i=divmod(cella,NX);k0=int((y+.42-Y0)/DY);k1=int((y+1.75-Y0)/DY)
    return None if V[k0:k1,j,i].any() else float(y)
sj,si=int((-49-Z0)/P),int((0-X0)/P);d=deque()
for dx in range(-60,60):
    q=sj*NX+si+dx;y=pav(q,1.6)
    if y is not None and np.isnan(H[q]):H[q]=y;d.append(q)
if '-v' in sys.argv:
    for x,z in((0,-49),(0,-52),(20,-50),(-40,-50),(-78,-46)):
        q=int((z-Z0)/P)*NX+int((x-X0)/P);print(x,z,'pav',np.unique(np.round(F[st[q]:st[q+1],1],2))[:14],'pieno',np.round(np.where(V[:,q//NX,q%NX])[0]*DY+Y0,1)[:14])
print('partenza',len(d),H[sj*NX+si])
while d:
    q=d.popleft();j,i=divmod(q,NX)
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        if 0<=i+a<NX and 0<=j+b<NZ:
            r=(j+b)*NX+i+a
            if np.isnan(H[r]):
                y=pav(r,H[q])
                if y is not None:H[r]=y;d.append(r)
H=H.reshape(NZ,NX);lib=~np.isnan(H)
mur=~lib;D=mur.copy()   # chi cammina ha una larghezza: si toglie una cella attorno a muri e bordi
for a in(-1,0,1):
    for b in(-1,0,1):
        if a or b:D|=np.roll(np.roll(mur,a,0),b,1)
OK=~D
# resta solo quello collegato alla banchina
G=np.zeros_like(OK);d=deque((sj,si+k) for k in range(-60,60) if OK[sj,si+k])
for q in d:G[q]=True
while d:
    j,i=d.popleft()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        if 0<=i+a<NX and 0<=j+b<NZ and OK[j+b,i+a] and not G[j+b,i+a] and abs(H[j+b,i+a]-H[j,i])<.45:G[j+b,i+a]=True;d.append((j+b,i+a))
alto=np.where(V.any(0),NY-1-np.argmax(V[::-1],0),-1)*DY+Y0;acqua=~V[int((-.25-Y0)/DY):].any(0)
E=np.zeros((NZ,NX),np.uint8);E[G]=np.clip(np.round(H[G]/.04)+1,1,253).astype(np.uint8);E[acqua]=255
# dove la vista da dietro sbatte: qualcosa fra 1,3 e 2,5 m sopra il suolo piu' vicino, a celle di mezzo metro
gr=np.where(G,H,np.nan);
for _ in range(60):
    if not np.isnan(gr).any():break
    q=np.stack([np.roll(gr,a,b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]);m=np.nanmin(np.where(np.isnan(q),9e9,q),0);gr=np.where(np.isnan(gr)&(m<9e8),m,gr)
gr=np.nan_to_num(gr,nan=1.68);k0=np.clip(((gr+1.3-Y0)/DY).astype(int),0,NY-1);k1=np.clip(((gr+2.5-Y0)/DY).astype(int),0,NY-1);cs=np.concatenate([np.zeros((1,NZ,NX),np.int32),np.cumsum(V.reshape(NY,NZ,NX),0,dtype=np.int32)]);J_,I_=np.meshgrid(np.arange(NZ),np.arange(NX),indexing='ij');A_=(cs[k1+1,J_,I_]-cs[k0,J_,I_])>0
A_=A_[:NZ//2*2,:NX//2*2].reshape(NZ//2,2,NX//2,2).any((1,3));mu=np.packbits(A_,axis=1);b=zlib.compressobj(9,zlib.DEFLATED,-15);zm=b.compress(mu.tobytes())+b.flush()
b=zlib.compressobj(9,zlib.DEFLATED,-15);z=b.compress(np.diff(E.astype(np.int16),axis=1,prepend=0).astype(np.uint8).tobytes())+b.flush()
json.dump(dict(x0=X0,z0=Z0,p=P,nx=NX,nz=NZ,q=.04,d=base64.b64encode(z).decode(),mx=NX//2,mz=NZ//2,m=base64.b64encode(zm).decode()),open(sys.argv[2],'w'),separators=(',',':'));print('riva.json',len(z)//1024,'KB; si cammina su',int(G.sum())*P*P,'m2; quote',np.nanmin(H[G]),np.nanmax(H[G]))
if len(sys.argv)>3:
    from PIL import Image
    Image.fromarray((A_*255).astype(np.uint8)).resize((NX*2,NZ*2),0).save(sys.argv[3].replace('.png','_m.png'));im=np.zeros((NZ,NX,3),np.uint8);im[...]=(60,55,50);im[acqua]=(30,70,110);im[lib&~G]=(120,90,40);t=np.clip((H-.5)/7,0,1);im[G]=np.stack([90+165*t[G],200-60*t[G],110+0*t[G]],-1).astype(np.uint8);Image.fromarray(im).resize((NX*2,NZ*2),0).save(sys.argv[3])
