"""Il guardaroba rifatto sulle misure dei corpi veri: riusa le forme di equipaggio3d.py cambiando misure, quote e appoggi. Scrive equipaggio_u.json (uomo, con i caschi) e equipaggio_d.json (donna).
uso: python equipaggio_vero.py u|d USCITA LAVORO PYTHON_CON_BPY CARTELLA_MESHOPTIMIZER   (prima: genera_abiti.py tuta e misure.py)"""
import sys,os,json
import numpy as np
VQ=os.path.dirname(os.path.abspath(__file__));SE=sys.argv[1];sys.argv=[sys.argv[0]]+sys.argv[2:];LAV=os.environ.get('LAV','/home/user/gioco/lavoro/vere')
MI_=json.load(open(LAV+'/misure.json'))[SE];g_=MI_['g'];z_=np.load(f'{LAV}/abito_tuta_{SE}.npz');SV,SN=z_['V'],z_['N']
from scipy.spatial import cKDTree
KD=cKDTree(SV)
# quote: vita, bordo del giubbotto, spalla, base del collo -> le stesse sul corpo nuovo
v,b,c_=g_['vita'][1],g_['braS'][1],g_['collo'][1];YO=[.93,.985,1.052,1.3387,1.400,1.460];YN=[v-.055,v-.012,v+.052,b,b+.062,b+.112]
mq=lambda y:np.interp(y,YO,YN)+np.where(np.asarray(y)>YO[-1],np.asarray(y)-YO[-1],0)+np.where(np.asarray(y)<YO[0],np.asarray(y)-YO[0],0)
SX=g_['braS'][0]/.1939
def appoggio(P,off):
    """punti del corpo vecchio portati sulla stoffa nuova, staccati di off"""
    P=np.atleast_2d(np.asarray(P,float));Q=np.c_[P[:,0]*SX,mq(P[:,1]),MI_['Z0']+(P[:,2]-.022)*1.0];O_,N_=[],[]
    for p,o in zip(Q,np.broadcast_to(off,len(Q))):
        for _ in range(3):
            d,i=KD.query(p,k=24);w=1/(d+.004);w/=w.sum();s=(SV[i]*w[:,None]).sum(0);n=(SN[i]*w[:,None]).sum(0);n/=np.linalg.norm(n);h=(p-s)@n;p=p-n*h
        O_.append(p+n*o);N_.append(n)
    return np.array(O_),np.array(N_)
def spa(C,k=1.):
    P,N=appoggio(C,np.array([.030,.019,.0135,.0125,.0125,.0135,.019,.030])*k);P[1:-1]=P[1:-1]*.6+(P[:-2]+P[2:])*.2;return P,N
t=open(VQ+'/../equipaggio3d.py').read()
def cambia(a,b,n=1):
    global t
    if t.count(a)<1:raise SystemExit('non trovo: '+a[:80])
    t=t.replace(a,b) if n==0 else t.replace(a,b,n)
cambia("QUI=os.path.dirname(os.path.abspath(__file__))","QUI=os.path.abspath(VQ+'/..')")
cambia("OSSO=dict(torace=(0,1.181,.0212),testa=(0,1.4999,.0365),bacino=(0,.9315,.0209),gam=(.1311,.4676,-.0111),pie=(.1748,.0848,-.0298),cos=(.1343,.8631,0.))","OSSO={k:tuple(g_[k+('S' if k in('gam','pie','cos') else '')]) for k in('torace','testa','bacino','gam','pie','cos')}")
cambia("RS=RectBivariateSpline(YB,np.arange(0,181,15),RB,kx=2,ky=3,s=.00035);Z0=.022;","RBn=np.array(MI_['RB']);RBn=np.minimum(RBn,np.median(RBn,1)[:,None]*1.45);RS=RectBivariateSpline(MI_['YB'],np.arange(0,181,15),RBn,kx=2,ky=3,s=.0010);Z0=MI_['Z0'];")
cambia("return RS.ev(np.clip(y,1.,1.44),a)","return np.clip(RS.ev(np.clip(mq(y),MI_['YB'][0],mq(1.40)),a),.075,.20)")
cambia("return np.stack([r*np.sin(a),np.broadcast_to(y,np.shape(r))+0*r,Z0+r*np.cos(a)],-1)-O\ndef telaio","return np.stack([r*np.sin(a),np.broadcast_to(mq(y),np.shape(r))+0*r,Z0+r*np.cos(a)],-1)-O\ndef telaio")
cambia("def coord():w=p.P+O;a=np.arctan2(w[:,0],w[:,2]-Z0);sf,sb,s=lato(a);return a,sf,sb,s,w[:,1]","def coord():w=p.P+O;a=np.arctan2(w[:,0],w[:,2]-Z0);sf,sb,s=lato(a);return a,sf,sb,s,np.interp(w[:,1],YN,YO)+np.where(w[:,1]<YN[0],w[:,1]-YN[0],0)")
cambia("salsicciotto(G,C-O,N_,.066","C,N_=spa(C);salsicciotto(G,C-O,N_,.066");cambia("salsicciotto(G,C-O,N_,.074","C,N_=spa(C,.72);salsicciotto(G,C-O,N_,.074")
cambia("M=np.array((.101,1.398,.101))-O","M=appoggio((.101,1.398,.101),.030)[0][0]-O");cambia("M=np.array((-.101,1.400,.103))-O","M=appoggio((-.101,1.400,.103),.028)[0][0]-O")
cambia("def pcint(a,y,e=0.):r=rag(a,1.0)+.013+e;return np.stack([r*np.sin(a),np.broadcast_to(y,np.shape(r))+0*r,","def pcint(a,y,e=0.):r=rag(a,.985)+.006+e;return np.stack([r*np.sin(a),np.broadcast_to(mq(y),np.shape(r))+0*r,")
# cosciali: la coscia misurata dove passa la cinghia
CO_Y=g_['cosS'][1]-.125;q_=SV[(np.abs(SV[:,1]-CO_Y)<.02)&(SV[:,0]>.004)];CO_X,CO_Z=(q_[:,0].max()+max(.012,q_[:,0].min()))/2,(q_[:,2].max()+q_[:,2].min())/2;CO_RX,CO_RZ=(q_[:,0].max()-max(.012,q_[:,0].min()))/2+.006,(q_[:,2].max()-q_[:,2].min())/2+.006
cambia("def pcos(a,y,e=0.):t=(y-.70)/.10;return np.stack([.104+.004*t+(.100+.004*t+e)*np.sin(a),np.full(np.shape(a),y)+.030*np.sin(np.asarray(a)-.3)*1.,.017+(.111+e)*np.cos(a)],-1)-O","def pcos(a,y,e=0.):return np.stack([CO_X+(CO_RX+e)*np.sin(a),np.full(np.shape(a),CO_Y+(y-.735))+.026*np.sin(np.asarray(a)-.3)*1.,CO_Z+(CO_RZ+e)*np.cos(a)],-1)-O")
cambia("(C+O-np.array((.104,0,.017)))","(C+O-np.array((CO_X,0,CO_Z)))")
# ── in piu': il giubbotto di salvataggio di chi viene salvato. Blocchi di schiuma davanti, cuscino dietro la nuca, due cinghie, lucetta, fischietto
SALV='''
O=np.array(OSSO['torace']);G='salv'
FS=[(.006,1.040),(.150,1.040),(.158,1.10),(.150,1.19),(.148,1.250),(.150,1.300),(.146,1.345),(.080,1.345),(.058,1.290),(.006,1.215)];BS=[(-.120,1.215),(.120,1.215),(.140,1.290),(.138,1.352),(-.138,1.352),(-.140,1.290)];FS,BS=smussa(FS,.020),smussa(BS,.022)
def Hs(a,y):
    a,y=np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float));sf,sb,s=lato(a);sh=a.shape;f=lambda F,*q:F(*[np.ravel(v) for v in q]).reshape(sh);h=.008+0*a
    d=f(lambda u,v:dsag(u,v,FS),sf,y);h=h+cus(d,.050,.026)-.016*np.exp(-((y-1.120)/.0065)**2)*(d<-.004)-.016*np.exp(-((y-1.232)/.0065)**2)*(d<-.004);d2=f(lambda u,v:dsag(u,v,BS),sb,y);return h+cus(d2,.030,.024)+gobba(sb,y,.010)
A,Y=np.meshgrid(np.linspace(-PI,PI,(90 if VEL else 132)+1),np.linspace(1.028,1.366,(28 if VEL else 42)+1),indexing='ij');p=Pelle(punto(Hs,A,Y),sp=.008,mat='giubba',chiusa=False);a,sf,sb,s,y=coord();dn=p.taglia(np.minimum(dsag(sf,y,FS),dsag(sb,y,BS)),None,'orlo');p.gr[dn]=1
for k in(1,-1):a,sf,sb,s,y=coord();b=p.taglia(np.where((s==k)|(s==0),drett(sf,y,.098,1.290,.034,.022,.004),9.),p.gr==1);p.mt[b]=MI['strisce']
a,sf,sb,s,y=coord();b=p.taglia(drett(sb,y,0,1.292,.062,.022,.004),p.gr==1);p.mt[b]=MI['strisce'];p.esce(G,p.gr==1);p.esce(G,p.gr==1,dentro=True,mat='giubba');p.cornice(G,'orlo',.008,.0035,'cordnera',passo=.014)
for q in(1.080,1.176):
    for k in(1,-1):cinghia(G,Hs,(k*.010/K_,k*(PI-.02)),(lambda q:lambda a:q+0*a)(q),.030)
    fibbia(G,telaio(Hs,.0,q,.0060),.85)
for k in(1,-1):
    C=np.array([(k*.100,1.318,.150),(k*.096,1.362,.121),(k*.092,1.402,.086),(k*.088,1.438,.046),(k*.086,1.459,.004),(k*.088,1.452,-.049),(k*.092,1.410,-.103),(k*.098,1.345,-.135)]);C,N_=spa(C,1.25);salsicciotto(G,C-O,N_,.072,.034,'giubba',18,.5,26)
C=np.array([(k*np.sin(t)*.098,1.452+.020*np.cos(t),-.030-.062*np.cos(t)) for k,t in [(np.sign(u) or 1,abs(u)) for u in np.linspace(-1.45,1.45,15)]]);P_,N_=appoggio(C,.030);N_=nor(N_*.5+np.array((0,.6,-.5)));salsicciotto(G,P_-O,N_,.085,.040,'giubba',18,.5,30)
q=telaio(Hs,.52,1.262,.002);prisma(G,q,rett(.011,.020,.005,4),.014,'nero',0,0,0,.003);torn(G,[(.0085,0),(.0085,.010),(.0060,.015),(0,.0165)],'lente',q.p(0,.004,.014),q.A,14)
q=telaio(Hs,-.55,1.250,.003);C=[q.p(0,.012,.002),q.p(.004,-.004,.008),q.p(.010,-.020,.006)];tubi(G,C,.0014,'cima',4,8);box(G,q.p(.012,-.034,.006),(.0065,.0145,.0050),'nero',.003,2,q.A)
'''
if SE=='d':cambia("return .013+.0028*np.sin(a*9+y*31)","return .011-np.maximum(0,rag(a,y)-rag(a,1.115)-.002)*sst(1.12,1.05,y)+.0028*np.sin(a*9+y*31)")  # il gile' della donna cade dritto dalla vita in giu', non segue i fianchi
i=t.index("Q=dict(fascia=");t=t[:i]+SALV+t[i:]
tieni=('giub','gile','salv','cint','cosc','dec_giub','dec_gile')+(('casco','cascop','dec_casco','dec_cascop') if SE=='u' else ())
cambia("FE=fogli(FOGE,QUAE,2048)","Q['salv']=(.62,.16);FE=fogli(FOGE,QUAE,2048);PZ[:]=[z for z in PZ if (z['n']).split('#')[0] in TIENI_]")
cambia("scrivi('equipaggio.json',Q,","scrivi('equipaggio_'+SE+'.json',Q,")
kit=open(VQ+'/../mezzi_kit.py').read()
__file__=os.path.abspath(VQ+'/../equipaggio3d.py');TIENI_=tieni;exec(compile(t,'equipaggio3d.py','exec'),globals())
