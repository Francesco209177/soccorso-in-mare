"""Il foglio di un abito. Colore: R G B = quanto conta la tinta A, B, C (tutte insieme = nastro rifrangente, nessuna = grigio), trasparenza = chiaroscuro. Rilievo: pendenze e ruvidita'."""
import numpy as np;from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as sfo
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def raster(P,T,X,w,h):
    """disegna i triangoli T (vertici in punti P) portandosi dietro i valori X: serve a sapere dove sta sul corpo ogni punto del foglio"""
    O=np.zeros((h,w,X.shape[1]),'f4');M=np.zeros((h,w),bool);A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]];de=(B[:,0]-A[:,0])*(C[:,1]-A[:,1])-(C[:,0]-A[:,0])*(B[:,1]-A[:,1]);lo=np.floor(np.minimum(np.minimum(A,B),C)-1).astype(int);hi=np.ceil(np.maximum(np.maximum(A,B),C)+1).astype(int)
    for i in np.nonzero(np.abs(de)>1e-9)[0]:
        x0,y0=max(0,lo[i,0]),max(0,lo[i,1]);x1,y1=min(w,hi[i,0]+1),min(h,hi[i,1]+1)
        if x1<=x0 or y1<=y0:continue
        yy,xx=np.mgrid[y0:y1,x0:x1]+.5;a,b,c=A[i],B[i],C[i];u=((b[0]-xx)*(c[1]-yy)-(c[0]-xx)*(b[1]-yy))/de[i];v=((c[0]-xx)*(a[1]-yy)-(a[0]-xx)*(c[1]-yy))/de[i];q=1-u-v;k=(u>-.02)&(v>-.02)&(q>-.02)
        if k.any():O[y0:y1,x0:x1][k]=(u[k][:,None]*X[T[i,0]]+v[k][:,None]*X[T[i,1]]+q[k][:,None]*X[T[i,2]]);M[y0:y1,x0:x1]|=k
    return O,M
def spandi(X,M,n=6):  # allarga di qualche punto oltre il bordo
    X=X.copy();M=M.copy()
    for _ in range(n):
        S=np.zeros_like(X);C=np.zeros(M.shape,'f4')
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):m=np.roll(M,(dy,dx),(0,1));S+=np.roll(X,(dy,dx),(0,1))*m[...,None];C+=m
        k=(~M)&(C>0);X[k]=S[k]/C[k][:,None];M|=k
    return X,M
def pendenze(h,pxm):  # altezza in metri -> pendenze nel foglio (pxm punti per metro)
    return -np.gradient(h,axis=1)*pxm,-np.gradient(h,axis=0)*pxm
class Foglio:
    def __init__(s,w,h):s.w,s.h=w,h;s.Z=np.zeros((h,w,3),'f4');s.L=np.full((h,w),.5,'f4');s.N=np.zeros((h,w,2),'f4');s.R=np.full((h,w),.8,'f4');s.M=np.zeros((h,w),bool)
    def mette(s,r,Z=None,L=None,N=None,R=None):
        x,y,w,h=r;k=np.s_[y:y+h,x:x+w]
        if Z is not None:s.Z[k]=Z
        if L is not None:s.L[k]=L
        if N is not None:s.N[k]=N
        if R is not None:s.R[k]=R
        s.M[k]=1
    def scrivi(s,nome,webp,lato_n=1):
        a=np.dstack([s.Z*255,np.clip(s.L,0,1)*255]);webp(a,nome+'_c',84,alpha_quality=62,exact=True);n=np.clip(s.N*.5,-.5,.5)+.5;b=np.dstack([n,np.clip(s.R,0,1)])*255
        if lato_n!=1:b=np.asarray(Image.fromarray(np.clip(b,0,255).astype('u1')).resize((int(s.w*lato_n),int(s.h*lato_n)),Image.LANCZOS)).astype('f4')
        webp(b,nome+'_n',82)
def foto(f,w,h,riq=None):  # una fotografia ridotta alla misura del riquadro
    im=Image.open(f)
    if riq:W,H=im.size;im=im.crop((int(riq[0]*W),int(riq[1]*H),int(riq[2]*W),int(riq[3]*H)))
    return np.asarray(im.convert('RGBA').resize((w,h),Image.LANCZOS)).astype('f4')/255
def chiaro(a,med=.5,con=1.,m=None):
    """chiaroscuro di una fotografia di stoffa, con la meta' della scala sul suo grigio medio"""
    g=a[...,:3]@np.array([.30,.59,.11],'f4');k=a[...,3]>.5 if a.shape[2]>3 else np.ones(g.shape,bool)
    if m is not None:k&=m
    v=np.median(g[k]) if k.any() else .5;return np.clip(med*(g/max(v,.02))**con,0,1)
def corvo(n):
    """lo stemma inventato: un corvo ad ali aperte sull'onda, dentro un salvagente. Chiaroscuro e tinta C"""
    k=4;S=n*k;im=Image.new('L',(S,S),0);d=ImageDraw.Draw(im);c=S/2;r=S*.485;d.ellipse((c-r,c-r,c+r,c+r),fill=235)
    for i in range(4):d.pieslice((c-r,c-r,c+r,c+r),i*90+24,i*90+66,fill=128)
    q=r*.72;d.ellipse((c-q,c-q,c+q,c+q),fill=36);P=lambda L:[(c+x*r/100,c+y*r/100) for x,y in L]
    ala=[(0,-6),(10,-20),(26,-34),(46,-42),(62,-40),(52,-30),(58,-24),(46,-20),(50,-12),(36,-10),(38,-2),(22,0),(10,8)]
    d.polygon(P([(x,y-4) for x,y in ala]+[(6,22),(0,30),(-6,22)]+[(-x,y-4) for x,y in ala[::-1]]),fill=240);d.polygon(P([(-6,-14),(-4,-26),(4,-28),(15,-22),(5,-19),(6,-10)]),fill=240)
    o=[(x,38+6*np.sin(x*.13)) for x in range(-58,59,3)];d.line(P(o),fill=240,width=int(r*.07));return np.asarray(im.resize((n,n),Image.LANCZOS)).astype('f4')/255
