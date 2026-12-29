"""prova_veste.py USCITA.jpg sesso vista  capo1,capo2,...  pelle  capelli : un corpo vestito, in posa di riposo"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from corpo import *;from foto import *
M='macrodetails/'
CORPI={'u':({M+'caucasian-male-young':.8,M+'caucasian-male-old':.2,M+'universal-male-young-averagemuscle-averageweight':.5,M+'universal-male-young-maxmuscle-averageweight':.5},1.74),'d':({M+'caucasian-female-young':.85,M+'caucasian-female-old':.15,M+'universal-female-young-averagemuscle-averageweight':1.},1.65)}
VI={'intero':((.9,1.25,3.4),(0,.88,0),50,600,1000),'dietro':((-.9,1.25,-3.4),(0,.88,0),50,600,1000),'busto':((.35,1.45,1.55),(0,1.30,0),50,760,800),'volto':((.14,1.62,.72),(0,1.59,.02),52,700,760),'volto_d':((.14,1.54,.72),(0,1.51,.02),52,700,760)}
def vesti(st,sesso,capi,pelle,capelli=None,viso=None,dx=0,nudo=0,tinte={}):
    f,h=CORPI[sesso];c=Corpo(f,viso).scheletro(h);via=set();P=[c.pezzo(n) for n in capi if n]
    for p in P:via|=p.via
    k=np.zeros(c.nV,bool);k[list(via)]=1;q=~k[c.F].all(1) if not nudo else np.ones(len(c.F),bool);ns=0
    V=c.riposo(c.V0,c.W,c.F);y0=min([c.riposo(p.V,p.W,p.F)[:,1].min() for p in P]+[c.y0])
    c.y0=y0;pe=trova(pelle,'mhmat','skins') if pelle else None;t=materiale(pe)[0]['diffuseTexture'] if pe else None
    st.ogg('pelle',c.metri(V),c.F[q],c.U,c.FU[q],st.mat('pelle',t,ru=.5,sss=.2,col=(.6,.4,.3)),dx)
    for p in P:
        d=p.mat[0].get('diffuseTexture');n=p.mat[0].get('normalmapTexture') or p.mat[0].get('bumpmapTexture');st.ogg(p.nome,c.metri(c.riposo(p.V,p.W,p.F)),p.F,p.U,p.FU,st.mat(p.nome,d,alfa=1 if d and d.lower().endswith('png') else 0,ru=.8,nor=n if 'normalmapTexture' in p.mat[0] else None,tinta=tinte.get(p.nome)),dx)
    if capelli:p=c.pezzo(capelli,'hair');st.ogg('cap',c.metri(c.riposo(p.V,p.W,p.F,0)),p.F,p.U,p.FU,st.mat('cap',p.mat[0].get('diffuseTexture'),1,ru=.5),dx)
    return c,P
if __name__=='__main__':
    OUT,se,vi,ca,pe=sys.argv[1:6];cp=sys.argv[6] if len(sys.argv)>6 else None;st=Studio(int(os.environ.get('CA','16')));c,P=vesti(st,se,ca.split(','),pe or None,cp)
    print(se,{p.nome:(len(p.V),len(p.F),list(p.mat[0])) for p in P},flush=True)
    for v in vi.split(','):
        e,a,l,w,h=VI[v];st.scatta(OUT.replace('.jpg',f'_{v}.jpg'),e,a,l,w,h)
