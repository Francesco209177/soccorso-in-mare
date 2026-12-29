"""Attrezzi comuni ai generatori delle persone vere: foglio della pelle, impacchettamento, versioni leggere, ombre di contatto."""
import sys,os,json,base64,zlib,subprocess,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np;from PIL import Image
from corpo import *;from volti import *
QUI=os.path.dirname(os.path.abspath(__file__));GIOCO=os.path.abspath(QUI+'/../..');LAV=os.environ.get('LAV','/home/user/gioco/lavoro/vere');MESHOPT=os.environ.get('MESHOPT','/home/user/gioco/meshopt');os.makedirs(LAV,exist_ok=True)
SUOLA=.022;Image.MAX_IMAGE_PIXELS=None
def corpo(se,viso=None):  # il corpo comune, con i piedi alzati dello spessore della suola
    f,h=CORPI[se];c=Corpo(f,viso).scheletro(h);c.y0-=SUOLA/c.k;return c
def pacco(a):
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d=np.diff(a,axis=0,prepend=0);v=np.where(d>=0,d*2,-d*2-1);b=1
    while len(v) and v.max()>=256**b:b+=1
    s=b''.join(((v[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def quattro(W):o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=np.maximum(w.sum(1,keepdims=True),1e-9);q=np.floor(w*255+.5).astype(int);q[:,0]+=255-q.sum(1);return o,q
def tri(F):T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]);return T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]
def saldati(F,FU):  # un vertice per ogni coppia (vertice, uv)
    K=np.stack([F.ravel(),FU.ravel()],1);q,ix=np.unique(K,axis=0,return_inverse=True);return q[:,0],q[:,1],ix.reshape(-1,4)
def ordina(T,n):  # triangoli e vertici nell'ordine in cui servono: file piu' piccoli e scheda piu' contenta
    o=np.lexsort((T.max(1),T.min(1)));return T[o]
def leggere(T,V,N,U,quote,pesi=(.5,.5,.5,1.,1.),blocca=None):
    X=np.concatenate([N,U],1).astype('f4');b=blocca if blocca is not None else np.zeros(len(V));A,B=f'{LAV}/l{os.getpid()}.bin',f'{LAV}/o{os.getpid()}.bin'
    with open(A,'wb') as f:f.write(struct.pack('<3i',len(V),T.size,5));[f.write(np.asarray(z).astype(t).tobytes()) for z,t in((T,'<u4'),(V,'<f4'),(X,'<f4'),(np.array(pesi),'<f4'),(b,'u1'))]
    r=subprocess.run(['node',QUI+'/lod.mjs',MESHOPT,A,B]+[f'{q}:{e}' for q,e in quote],capture_output=True,text=True)
    if r.returncode:raise SystemExit(r.stderr[-1500:])
    print(r.stdout.strip().replace('\n',' | '),flush=True);u=np.fromfile(B,'<u4');k=int(u[0]);p=1+k;L=[]
    for i in range(k):n=int(u[1+i]);L.append(u[p:p+n].reshape(-1,3).astype(int));p+=n
    os.remove(A);os.remove(B);return L
def geometria(V,N,U,W,T,ao=None,leg=(),mor=None,extra=None):
    lo,hi=V.min(0),V.max(0);b,w=quattro(W);J=dict(lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((V-lo)/np.maximum(hi-lo,1e-9)*65535)),q=pacco(np.round(np.clip(N,-1,1)*127)),u=pacco(np.round(np.clip(U,0,1)*65535)),b=pacco(b),w=pacco(w),i=pacco(T.ravel()),l=[pacco(t.ravel()) for t in leg])
    if ao is not None:J['a']=pacco(np.round(np.clip(ao,0,1)*255))
    if mor:
        J['m']={}
        for k,d in mor.items():j=np.nonzero(np.abs(d).max(1)>4e-5)[0];J['m'][k]=dict(j=pacco(j),d=pacco(np.round(d[j]*20000)))
    if extra:J.update(extra)
    return J
def scrivi(nome,J):f=f'{GIOCO}/{nome}.json';open(f,'w').write(json.dumps(J,separators=(',',':')));print('scritto',nome+'.json',os.path.getsize(f)//1024,'KB',flush=True)
def webp(a,nome,q=84,**k):f=f'{GIOCO}/{nome}.webp';Image.fromarray(np.clip(np.round(a),0,255).astype('u1')).save(f,quality=q,method=6,**k);print('scritto',nome+'.webp',a.shape,os.path.getsize(f)//1024,'KB',flush=True)
# ── il foglio della pelle: 1536x1024. Riquadri: [x0,x1,y0,y1 nel foglio di MakeHuman (y in giu')] -> [x0,y0,x1,y1 in punti], girato 1 = ruotato di un quarto
FO=(1536,1024)
RIQ={'testa':((.636,.996,.176,.862),(0,0,1403,737),1),'collo':((.176,.588,.012,.238),(0,745,560,1024),0),'mani':((.356,.768,.798,.995),(566,745,1156,1024),0),'avaS':((0,.125,.120,.245),(1162,745,1290,873),0),'avaD':((.640,.765,.120,.245),(1162,880,1290,1008),0),'bocca':((.750,.935,.855,.995),(1296,745,1410,825),0)}
IRIDE=(1296,832,1484,1020);DENTI=(1416,745,1536,825)
def nel_foglio(k,x,y):
    (a,b,c,d),(p,q,r,s),g=RIQ[k];u,v=(x-a)/(b-a),(y-c)/(d-c);u,v=((1-v),u) if g else (u,v);return p+u*(r-p),q+v*(s-q)
def pelle_facce(c):
    """facce del corpo che si possono vedere fuori dai vestiti, con il riquadro del foglio a cui appartengono"""
    u=c.U[c.FU].mean(1);x,y=u[:,0],1-u[:,1];V=c.metri(c.riposo(c.V0,c.W,c.F));m=V[c.F].mean(1);g=c.giunti();yc=g['collo'][1];R=np.full(len(c.F),'',dtype=object)
    R[(x>.63)&(y>.17)&(y<.865)]='testa';R[(x>.17)&(x<.59)&(y<.24)&(m[:,1]>yc-.115)&(np.abs(m[:,0])<.165)]='collo';R[(x>.355)&(x<.77)&(y>.795)]='mani';R[(x>.745)&(x<.937)&(y>.853)]='bocca'
    for q in'SD':
        d=np.linalg.norm(m-g['man'+q],axis=1);k=(R=='')&(d<.115)&(((x<.13)|((x>.638)&(x<.77)))&(y>.115)&(y<.25));R[k]=np.where(x[k]<.3,'avaS','avaD')
    return R,V
def riempi(a,m):  # spande i colori fuori dalle isole, cosi' a distanza i bordi non si sporcano
    a=a.astype('f4')*m[...,None];w=m.astype('f4');L=[(a,w)]
    while min(L[-1][1].shape)>1:
        a,w=L[-1];h,l=w.shape;h2,l2=(h+1)//2,(l+1)//2;A=np.zeros((h2,l2,a.shape[2]),'f4');W=np.zeros((h2,l2),'f4')
        for i in(0,1):
            for j in(0,1):s=a[i::2,j::2];A[:s.shape[0],:s.shape[1]]+=s;s=w[i::2,j::2];W[:s.shape[0],:s.shape[1]]+=s
        k=np.maximum(W,1);L.append((A/k[...,None]*(W>0)[...,None],W/k))
        if min(W.shape)<=2:break
    a,w=L[-1];p=a/np.maximum(w,1e-6)[...,None]
    for a,w in L[-2::-1]:
        h,l=w.shape;p=np.repeat(np.repeat(p,2,0),2,1)[:h,:l];q=np.pad(p,((1,1),(1,1),(0,0)),'edge');p=(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:]+2*q[1:-1,1:-1])/6;p=p*(1-np.clip(w,0,1))[...,None]+a
    return p
