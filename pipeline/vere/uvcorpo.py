import sys;sys.path.insert(0,'.')
from corpo import *;from PIL import Image,ImageDraw
from prova_veste import CORPI
f,h=CORPI['u'];c=Corpo(f).scheletro(h);V=c.metri(c.riposo(c.V0,c.W,c.F));L=1400
sk=Image.open(materiale(trova('toigo_light_skin_male_freckles','mhmat','skins'))[0]['diffuseTexture']).convert('RGB').resize((L,L));d=ImageDraw.Draw(sk)
im=np.argmax(c.W,1);col={}
for q,t in zip(c.F,c.FU):
    b=OSSA[np.bincount(im[q]).argmax()];y=V[q][:,1].mean();k=(255,60,60) if b=='testa' else (60,200,60) if b=='collo' else (60,120,255) if b.startswith(('man','ind','med','anu','mig','pol')) else (240,200,40) if y>1.36 else (150,150,150) if b.startswith('ava') else None
    if k:p=[(float(c.U[i,0])*L,float(1-c.U[i,1])*L) for i in t];d.line(p+[p[0]],fill=k)
for i in range(1,10):d.line([(0,i*L/10),(L,i*L/10)],fill=(0,0,0));d.line([(i*L/10,0),(i*L/10,L)],fill=(0,0,0))
sk.save('/home/user/gioco/soccorso/strumenti/foto/uvC.jpg',quality=85)
# riquadri uv per parte
def rq(k):t=np.unique(c.FU[k]);u=c.U[t];return u.min(0).round(4),u.max(0).round(4)
te=(c.W[c.F][:,:,[OSSA.index('testa'),OSSA.index('collo')]].sum(2)>.5).all(1);print('testa+collo',rq(te),te.sum())
for q in 'SD':
    m=[OSSA.index(b+q) for b in('man','ind1','ind2','ind3','med1','med2','med3','anu1','anu2','anu3','mig1','mig2','mig3','pol0','pol1','pol2')];k=(c.W[c.F][:,:,m].sum(2)>.5).all(1);print('mano',q,rq(k),k.sum())
