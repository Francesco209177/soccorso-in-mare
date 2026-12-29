import sys;sys.path.insert(0,'.')
from corpo import *
M='macrodetails/'
for n,f,h in(('uomo',{M+'caucasian-male-young':.8,M+'caucasian-male-old':.2,M+'universal-male-young-averagemuscle-averageweight':.5,M+'universal-male-young-maxmuscle-averageweight':.5},1.75),('donna',{M+'caucasian-female-young':.85,M+'caucasian-female-old':.15,M+'universal-female-young-averagemuscle-averageweight':1.},1.66)):
    c=Corpo(f).scheletro(h);g=c.giunti();print(n,round(c.k,4),{k:g[k].round(3).tolist() for k in('bacino','torace','collo','testa','braS','avaS','manS','cosS','gamS','pieS')},'occhi',c.metri(c.osso['eye.L'][0]).round(4))
print({k:np.round(GIU[k],3).tolist() for k in('bacino','torace','collo','testa','braS','avaS','manS','cosS','gamS','pieS')})
