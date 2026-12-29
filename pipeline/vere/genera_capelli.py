"""genera_capelli.py [nomi] : i tagli di capelli, grigi (il colore lo da' il gioco). Scrive vp_c_NOME.json e vp_c_NOME.webp"""
from comune import *
TAGLI={ # nome: (corpo, capelli del pacchetto, lato del foglio)
 'corti':('u','short04',768),'frangia':('u','short02',768),'mossi':('u','culturalibre_hair_05',768),'spettinati':('u','culturalibre_hair_06',768),'lisci':('u','short01',768),
 'coda':('d','ponytail01',768),'raccolti':('d','elvs_reverse_french_braid_bun',768),'caschetto':('d','toigo_inverted_bob',1024),'treccia':('d','braid01',768),'cortid':('d','short01',768),'lunghi':('d','long01',768)}
from scipy.ndimage import gaussian_filter as sfo
def fai(n):
    se,h,L=TAGLI[n];c=corpo(se);p=c.pezzo(h,'hair');V=c.metri(c.muovi(p.V,p.W));iv,iu,f=saldati(p.F,p.FU);T=tri(f);U=p.U[iu].copy();U[:,1]=1-U[:,1];mn,mx=U.min(0),U.max(0);fuori=(mn<-.01).any() or (mx>1.01).any()
    if fuori:U=U%1.
    # normali di una calotta liscia, mescolate a quelle vere: i capelli prendono luce come una massa, non come cartoncini
    N=normali(V,p.F)[iv];te=c.metri(c.osso['head'][0]);oy=c.metri(c.osso['eye.L'][0]);ce=np.array([0,oy[1]+.012,te[2]*.5+.02]);R=V[iv]-ce;R/=np.linalg.norm(R,axis=1,keepdims=True)+1e-9;s=np.sign((N*R).sum(1,keepdims=True));s[s==0]=1;N=N*s*.55+R*.65;N/=np.linalg.norm(N,axis=1,keepdims=True)
    W=np.zeros((len(iv),len(OSSA)));W[:]=p.W[iv];giu=W[:,OSSA.index('testa')]<.5;t=OSSA.index('testa')
    # seguono la testa; le punte lunghe un poco le spalle
    y=V[iv][:,1];k=np.clip((te[1]-.02-y)/.14,0,1)*.55;W*=0;W[:,t]=1-k;W[:,OSSA.index('collo')]=k*.6;W[:,OSSA.index('torace')]=k*.4
    mob=np.clip((te[1]+.03-y)/.22,0,1)  # quanto si muovono col vento
    im=np.asarray(Image.open(p.mat[0]['diffuseTexture']).convert('RGBA').resize((L,L),Image.LANCZOS)).astype('f4');al=im[...,3];g=im[...,:3]@np.array([.30,.59,.11],'f4');q=al>120;me=np.median(g[q]);lo=sfo(g*q,28)/np.maximum(sfo(q.astype('f4'),28),.02);d=np.clip(g/np.maximum(lo,6),.25,2.4);d=np.clip(.62*d**1.15*(.55+.45*lo/max(me,1)),0,1.35);G=d*128
    pieno=al.mean()>250;m=q.astype('f4');F=riempi(G[...,None],m);G=np.where(q,G,F[...,0]);webp(np.dstack([G,G,G,al]),'vp_c_'+n,80,alpha_quality=72,exact=True)
    X=V[iv];l=leggere(T,X,N,U,((.42,.05),(.15,.2)),pesi=(.2,.2,.2,.6,.6));J=geometria(X,N,U,W,T,ao=mob,leg=l,extra=dict(se=se,due=int(not pieno)));scrivi('vp_c_'+n,J);print(n,len(X),len(T),[len(z) for z in l],'pieno' if pieno else 'cartoncini',flush=True)
for n in (sys.argv[1].split(',') if len(sys.argv)>1 else TAGLI):fai(n)
