"""Mette a bordo gli oggetti scansionati (CC0, Poly Haven, gia' alleggeriti da oggetti.py): posizione, giro, misura, nome di movimento, uv sul foglio di cabina_tex.py.
Come modulo: pezzi(modello, cartella npz, cabina.json) -> lista di {m,t,P,N,U,I}, perni. Da riga di comando scrive un json per l'anteprima (vedi_geo.cjs)."""
import sys,json,math,base64,os
import numpy as np
def rot(rx,ry,rz):  # gradi, ordine YXZ come nella pagina
    a,b,c=(math.radians(v) for v in(rx,ry,rz));X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Y@X@Z
W=lambda *c:np.array(c,float).T      # base esplicita: colonne = assi x,y,z del modello
IN='in ';                            # davanti al nome: pezzo che sta dentro la cabina
# nome, movimento, posizione, giro o base, scala, opzioni: s = riquadro da tenere (x0,x1,y0,y1,z0,z1), c = punto del modello portato nell'origine, perno = (punto, asse), m = solo questo materiale
def lista(MOD):
    L=[('book_encyclopedia_set_01','',(-.330+.015,4.511,-.579),(0,0,0),.80,{}),
     ('power_box_01','',(-1.600,4.985,-.5955),(0,0,0),.72,{}),
     ('pot_enamel_01','fornel',(1.030,4.294,-.44),(0,22,0),.78,{}),
     ('boombox','boom',(-.98,4.273,-.42),(0,5,0),.52,dict(perno=((-.98,4.273,-.42),(0,1,0)))),
     ('postcard_set_01','',(-1.1075,4.005,-.2880),(0,0,0),.50,{}),
     ('long_life_food','',(1.143,4.361,-.583),(0,0,0),.62,{}),
     ('lemon','frut',(.985,4.2125+.030,-.315),(10,40,70),.62,dict(perno=((1.0,4.24,-.32),(0,1,0)))),('lemon','frut',(1.040,4.2125+.030,-.300),(-20,140,80),.58,{}),
     ('fish_knife','colt',(.905,4.2165,-.330),(90,0,24),.95,dict(perno=((.905,4.216,-.33),(0,1,0)))),
     ('vintage_binocular','binoc',(1.655,4.1735+.028,1.400),(0,112,0),.98,dict(perno=((1.655,4.1735,1.40),(0,1,0)))),
     ('seadogs_compass','busol',(1.270,4.1740,.560),(0,-72,0),1.0,dict(perno=((1.27,4.174,.56),(0,1,0)))),
     ('round_spectacles','occh',(1.560,4.1745+.0225,1.020),(0,-64,0),.92,dict(perno=((1.56,4.1745,1.02),(0,1,0)))),
     ('modified_thermos','term',(1.715,4.1705,.468),(0,205,0),.92,dict(perno=((1.715,4.1705,.468),(0,1,0)))),
     ('stationery_supplies','penne',(1.735,4.1705,.628),(0,30,0),.95,dict(s=(.05,.2,-.1,.012,-.1,.1),c=(.097,-.074,0),perno=((1.735,4.1705,.628),(0,1,0)))),
     ('stationery_supplies','penne',(1.728,4.176,.622),(9,10,82),.95,dict(s=(-.2,.05,-.047,-.035,-.1,.1),c=(-.15,-.041,0))),
     ('stationery_supplies','penne',(1.745,4.176,.634),(-8,120,99),.95,dict(s=(-.2,.05,-.023,-.010,-.1,.1),c=(-.163,-.017,0))),
     ('stationery_supplies','penne',(1.738,4.176,.640),(6,220,84),.95,dict(s=(-.2,.05,.080,.095,-.1,.1),c=(-.107,.087,0))),
     ('stationery_supplies','matit',(1.300,4.1790,.700),(90,0,-38),.95,dict(s=(-.2,.05,.027,.041,-.1,.1),c=(-.065,.034,0))),
     # panca
     ('life_jacket','giuC',(-1.560,3.992,.505),(-64,84,0),.50,dict(perno=((-1.56,3.88,.505),(0,1,0)))),
     ('throw_pillows_01','cusc',(-1.640,3.878,1.795),(-6,90,0),.60,dict(perno=((-1.64,3.88,1.795),(0,1,0)))),
     ('fishermans_hat','cappe',(-1.425,3.893+.033,.880),(0,48,0),.95,dict(perno=((-1.425,3.893,.88),(0,1,0)))),
     # mensola sopra i vetri di sinistra
     ('medical_box','psocc',(1.8125,5.507,.735),W((0,0,-1),(-1,0,0),(0,1,0)),.52,dict(perno=((1.76,5.416,.735),(0,0,1)))),
     ('signal_flashlight','torci',(1.745,5.4165,1.335),(0,-90,0),1.0,dict(perno=((1.745,5.4165,1.335),(0,0,1)))),
     ('wicker_basket_01','cesto',(1.739,5.4185,1.760),(0,90,0),.42,dict(perno=((1.739,5.4185,1.76),(0,0,1)))),
     ('lemon','cesto',(1.738,5.452,1.722),(0,20,80),.66,{}),('lemon','cesto',(1.722,5.451,1.770),(30,100,60),.62,{}),('yellow_onion','cesto',(1.762,5.436,1.795),(20,50,70),.70,{}),('lemon','cesto',(1.745,5.478,1.752),(60,150,20),.60,{}),
     ('cassette_player','',(-1.8205,4.915,1.500),(0,90,0),.84,{}),
     # piano della consolle
     ('vintage_radio_transceiver','',(1.330,4.3525,3.430),(0,180,0),.95,dict(m='vintage_radio_transceiver')),
     ('portable_searchlight','proie',(-1.330,4.3525+.079,3.425),(0,8,0),.95,dict(perno=((-1.33,4.3525,3.425),(0,1,0)))),
     ('rubber_duck_toy','pupo',(-.400,4.3525,3.425),(0,172,0),.42,dict(perno=((-.40,4.3525,3.425),(0,0,1)))),
     ('bronze_whale_statue','',(.420,4.3525,3.425),(0,150,0),.135,{}),
     ('garden_gloves_01','guant',(.985,4.3525,3.395),(0,35,0),.92,dict(perno=((.985,4.3525,3.395),(0,1,0)))),
     ('potted_plant_04','',(1.670,4.3525,3.360),(0,70,0),.72,{}),
     # angoli di prua e fianchi
     ('life_jacket','giub',(1.756,3.944,2.140),(0,-90,0),.60,dict(perno=((1.790,4.262,2.14),(0,0,1)))),
     ('rubber_boots','stivS',(1.470,3.4015,2.445),(0,196,0),.86,dict(s=(.3,.5,0,1,-1,1),c=(.40,0,0),perno=((1.47,3.4015,2.445),(0,0,1)))),
     ('rubber_boots','stivD',(1.595,3.4015,2.425),(0,170,0),.86,dict(s=(.1,.3,0,1,-1,1),c=(.20,0,0),perno=((1.595,3.4015,2.425),(0,0,1)))),
     ('metal_toolbox','attrI',(-1.520,3.4015,2.480),(0,90,0),.95,dict(perno=((-1.52,3.4015,2.48),(0,1,0))))]
    for i in range(6):s=1 if i%2 else -1;L.append(('yellow_onion','aglio',(-.440-s*.027,5.205-i*.066,-.572),(14,i*77,s*24),.72,{}))
    # carattere del modello: la Tramontana e' sgombra e moderna, la Levante ha la balena di bronzo grande e un secondo cestino
    if MOD==1:L=[q for q in L if q[0] not in('bronze_whale_statue','potted_plant_04','yellow_onion')]
    if MOD==2:L=[(q[0],q[1],q[2],q[3],.185,q[5]) if q[0]=='bronze_whale_statue' else q for q in L]+[('wicker_basket_01','cesto',(1.739,5.4185,2.060),(0,70,0),.36,{}),('yellow_onion','cesto',(1.735,5.440,2.060),(20,50,70),.62,{})]
    L=[(n,IN+t,*r) for n,t,*r in L]
    # coperta
    L+=[('small_lpg_tank','gas0',(-1.560,1.012,-3.735),(0,35,0),.92,dict(perno=((-1.56,1.012,-3.735),(0,1,0)))),
     ('plastic_jerrycan','tan0',(2.190,1.012,-3.790),(0,-62,0),1.02,dict(perno=((2.19,1.012,-3.79),(0,1,0)))),
     ('wooden_bucket_01','secl',(1.660,1.012,-4.900),(0,20,0),.74,dict(perno=((1.66,1.012,-4.90),(0,1,0)))),
     ('wooden_stool_01','sgab',(-1.800,1.012,-7.230),(0,15,0),.92,dict(perno=((-1.80,1.012,-7.23),(0,1,0)))),
     ('life_jacket','giuE',(1.725,2.550,-3.565),(0,180,0),.62,dict(perno=((1.725,2.880,-3.50),(1,0,0)))),
     ('garden_gloves_01','attr',(1.750,1.203,-6.100),(0,70,0),.95,{})]
    return L
def pezzi(MOD,MOB,CEL):
    J=json.load(open(CEL));C,w,h=J['c'],J['w'],J['h'];out,per={},{}
    ALTRI={'boombox_speakers':('carta','griglia')}
    for n,t,p,r,s,o in lista(MOD):
        z=np.load(f'{MOB}/{n}.npz');P,N,U,M,I=z['P'].astype(float),z['N'].astype(float),z['U'].astype(float),z['M'],z['I'].reshape(-1,3);mats=json.load(open(f'{MOB}/{n}.json'));R=r if isinstance(r,np.ndarray) else rot(*r)
        if 's' in o:a=o['s'];c=P[I].mean(1);I=I[(c[:,0]>a[0])&(c[:,0]<a[1])&(c[:,1]>a[2])&(c[:,1]<a[3])&(c[:,2]>a[4])&(c[:,2]<a[5])];assert len(I),(n,t)
        Q=((P-np.array(o.get('c',(0,0,0))))*s)@R.T+np.array(p,float);K=N@R.T;K/=np.maximum(1e-9,np.linalg.norm(K,axis=1,keepdims=True));dentro=t.startswith(IN);tg=t[len(IN):] if dentro else t
        if 'perno' in o:per[tg]=dict(p=list(o['perno'][0]),a=list(o['perno'][1]))
        for k,(mn,_) in enumerate(mats):
            if 'm' in o and mn!=o['m']:continue
            q=I[M[I[:,0]]==k]
            if not len(q):continue
            v,inv=np.unique(q,return_inverse=True);inv=inv.reshape(-1,3);u=np.clip(U[v],.003,.997)
            if 'glass' in mn:m,cel='vetro',None
            elif mn in ALTRI:m,cel=ALTRI[mn]
            elif mn in C:m,cel='foto',mn
            elif len(mats)==1 or k==0 and n in C:m,cel='foto',n
            else:m,cel='white',None
            if cel:x,y,a,b=C[cel];u=np.c_[(x+u[:,0]*a)/w,1-(y+(1-u[:,1])*b)/h]
            key=(m,tg,dentro);d=out.setdefault(key,[[],[],[],[],0]);d[0].append(Q[v]);d[1].append(K[v]);d[2].append(u);d[3].append(inv+d[4]);d[4]+=len(v)
    return [dict(m=m,t=t,dentro=e,P=np.concatenate(d[0]).astype('f4'),N=np.concatenate(d[1]).astype('f4'),U=np.concatenate(d[2]).astype('f4'),I=np.concatenate(d[3]).astype('u4')) for (m,t,e),d in out.items()],per
if __name__=='__main__':
    MOD,MOB,OUT=int(sys.argv[1]),sys.argv[2],sys.argv[3];L,per=pezzi(MOD,MOB,os.path.dirname(os.path.abspath(__file__))+'/cabina.json');b=lambda a:base64.b64encode(a.tobytes()).decode()
    json.dump(dict(per=per,l=[dict(m=d['m'],t=d['t'],i=d['dentro'],P=b(d['P']),N=b(d['N']),U=b(d['U']),I=b(d['I'])) for d in L]),open(OUT,'w'));print(len(L),'gruppi',sum(len(d['I']) for d in L),'triangoli')
