"""misure.py : le misure dei corpi vestiti per il guardaroba: raggi del torace, quote, testa. Scrive LAV/misure.json"""
from comune import *
from scipy.spatial import cKDTree
O={}
for se in 'ud':
    c=corpo(se);g=c.giunti();z=np.load(f'{LAV}/abito_tuta_{se}.npz');V,N=z['V'],z['N'];b=np.load(f'{LAV}/testa_{se}.npz');H=b['V'][:int(b['n0'])];R=b['reg'];te=g['testa'];ey=c.metri(c.osso['eye.L'][0]);h=H[(R=='testa')&(H[:,1]>ey[1]-.03)]
    fr=h[(np.abs(h[:,0])<.02)&(np.abs(h[:,1]-ey[1]-.045)<.012)][:,2].max();di=h[(np.abs(h[:,0])<.03)&(np.abs(h[:,1]-ey[1]-.02)<.03)][:,2].min();la=np.abs(h[(np.abs(h[:,1]-ey[1]-.05)<.012)][:,0]).max();tp=h[:,1].max()
    # torace: raggio attorno all'asse per angolo e quota, solo tronco (via le braccia)
    y0,y1=g['vita'][1]-.06,g['collo'][1]+.02;Z0=float((V[(np.abs(V[:,1]-g['torace'][1])<.03)&(np.abs(V[:,0])<.05)][:,2].max()+V[(np.abs(V[:,1]-g['torace'][1])<.03)&(np.abs(V[:,0])<.05)][:,2].min())/2)
    br,av=g['braS'],g['avaS'];d=nor(av-br);q=np.c_[np.abs(V[:,0]),V[:,1:]]-br;t=q@d;out=np.linalg.norm(q-t[:,None]*d,axis=1);braccio=(t>.015)&(out<.10)&(np.abs(V[:,0])>.175);T=V[~braccio]
    YB=np.linspace(y0,y1,13);AB=np.arange(0,181,15);RB=[]
    for y in YB:
        r=[]
        for a in AB:
            an=np.degrees(np.arctan2(np.abs(T[:,0]),T[:,2]-Z0));k=(np.abs(T[:,1]-y)<.018)&(np.abs(an-a)<8);rr=np.hypot(T[k,0],T[k,2]-Z0);r.append(float(np.percentile(rr,96)) if k.any() else np.nan)
        r=np.array(r);w=np.isnan(r);r[w]=np.interp(AB[w],AB[~w],r[~w]) if (~w).any() else .12;RB.append(np.minimum(r,.225).round(4).tolist())
    O[se]=dict(g={k:g[k].round(4).tolist() for k in('bacino','vita','torace','collo','testa','braS','cosS','gamS','pieS')},occhio=ey.round(4).tolist(),testa=dict(fronte=round(float(fr-te[2]),4),dietro=round(float(di-te[2]),4),lato=round(float(la),4),cima=round(float(tp-te[1]),4)),Z0=round(Z0,4),YB=YB.round(4).tolist(),RB=RB)
json.dump(O,open(LAV+'/misure.json','w'));print({k:(v['g'],v['occhio'],v['testa'],v['Z0']) for k,v in O.items()});[print([round(x,3) for x in r]) for r in O['u']['RB']]
