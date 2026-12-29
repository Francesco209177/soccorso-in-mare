import sys;sys.path.insert(0,'.')
from comune import *
def isole(z,V):
    p=np.arange(len(z.U))
    def f(a):
        while p[a]!=a:p[a]=p[p[a]];a=p[a]
        return a
    for q in z.FU:
        for b in q[1:]:p[f(b)]=f(q[0])
    L=np.array([f(q[0]) for q in z.FU]);O=[]
    for i in np.unique(L):k=L==i;u=z.U[np.unique(z.FU[k])];v=V[np.unique(z.F[k])];O.append((k.sum(),u.min(0),u.max(0),v.min(0),v.max(0),i))
    return L,sorted(O,key=lambda o:-o[0])
if __name__=='__main__':
    for n in sys.argv[2:]:
        c=corpo(sys.argv[1]);z=c.pezzo(n);V=c.metri(c.riposo(z.V,z.W,z.F));L,O=isole(z,V);print('==',n,len(V),len(z.F),'isole',len(O))
        for k,a,b,lo,hi,i in O[:26]:print(k,'uv',a.round(2),b.round(2),'|',lo.round(3),hi.round(3))
