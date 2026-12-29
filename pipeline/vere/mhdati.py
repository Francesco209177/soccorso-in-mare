"""Dati liberi di MakeHuman letti cosi' come arrivano: maglia base, forme, scheletro e pesi da MPFB (CC0), vestiti capelli e pelli dai pacchetti della comunita' (CC0 e CC-BY).
Unita' di MakeHuman: decimetri, y in alto, z avanti. MPFB = cartella 'data' del componente, MHA = cartella con un pacchetto per cartella."""
import os,re,gzip,json,glob,numpy as np
MP=os.environ.get('MPFB','/home/user/gioco/mh/mpfb/data');MHA=os.environ.get('MHA','/home/user/gioco/mh/a')
def leggi_obj(f):
    V,U,F,FU,G,N=[],[],[],[],[],[];g=0
    for l in open(f,errors='replace'):
        q=l.split()
        if not q:continue
        if q[0]=='v':V.append([float(x) for x in q[1:4]])
        elif q[0]=='vt':U.append([float(x) for x in q[1:3]])
        elif q[0]=='g':
            n=q[1] if len(q)>1 else ''
            if n not in N:N.append(n)
            g=N.index(n)
        elif q[0]=='f':
            a=[x.split('/') for x in q[1:]];i=[int(x[0]) for x in a];t=[int(x[1]) if len(x)>1 and x[1] else 1 for x in a];i=[x-1 if x>0 else len(V)+x for x in i];t=[x-1 if x>0 else len(U)+x for x in t]
            for k in range(1,len(i)-1,2):  # quadrati; un triangolo ripete l'ultimo vertice
                j=[0,k,k+1,min(k+2,len(i)-1)];F.append([i[z] for z in j]);FU.append([t[z] for z in j]);G.append(g)
    U=np.array(U or [[0,0]],float);FU=np.array(FU);_,a,b=np.unique(U.round(5),axis=0,return_index=True,return_inverse=True);return np.array(V,float),np.array(F),U[a],b.ravel()[FU],np.array(G),N  # le coordinate uguali contano una volta sola
_t={}
def forma(k):  # spostamenti di una forma: indici e vettori
    if k not in _t:
        f=f'{MP}/targets/{k}.target.gz'
        if not os.path.exists(f):raise SystemExit('forma ignota: '+k+' '+' '.join(os.path.basename(x)[:-10] for x in glob.glob(os.path.dirname(f)+'/*'))[:1500])
        q=[l.split() for l in gzip.open(f,'rt') if l.strip() and l[0]!='#'];_t[k]=(np.array([int(x[0]) for x in q],int),np.array([[float(y) for y in x[1:4]] for x in q],float).reshape(-1,3))
    return _t[k]
due=lambda k,w:{f'{k.replace("/","/l-",1)}':w,f'{k.replace("/","/r-",1)}':w}
def trova(nome,est,tipi='clothes hair eyebrows eyelashes eyes teeth skins'):  # cerca una cosa per nome in tutti i pacchetti
    for t in tipi.split():
        for f in sorted(glob.glob(f'{MHA}/*/{t}/{nome}/*.{est}')):return f
    raise SystemExit(f'non trovo {nome}.{est}')
def materiale(f):  # il .mhmat nominato dal vestito: colore, rilievo, trasparenza
    D={}
    for l in open(f,errors='replace'):
        q=l.split(None,1)
        if len(q)==2:D[q[0]]=q[1].strip()
    d=os.path.dirname(f);return {k:os.path.join(d,os.path.basename(v)) for k,v in D.items() if k.endswith('Texture') and os.path.exists(os.path.join(d,os.path.basename(v)))},D
def mhclo(f):
    R=[];D=set();sc={};st='';ob=mat=None
    for l in open(f,errors='replace'):
        q=l.split('#')[0].split()
        if not q:continue
        if q[0] in('x_scale','y_scale','z_scale'):sc['xyz'.index(q[0][0])]=(int(q[1]),int(q[2]),float(q[3]))
        elif q[0]=='verts':st='v'
        elif q[0]=='delete_verts':st='d'
        elif q[0]=='obj_file':ob=' '.join(q[1:])
        elif q[0]=='material':mat=' '.join(q[1:])
        elif st=='v' and re.match(r'^\d+$',q[0]):R.append([int(q[0]),0,1,1,0,0,0,0,0] if len(q)==1 else [int(q[0]),int(q[1]),int(q[2])]+[float(x) for x in q[3:9]])
        elif st=='d' and re.match(r'^\d+$',q[0]):
            p=l.replace('-',' - ').split();i=0
            while i<len(p):
                if i+2<len(p) and p[i+1]=='-':D|=set(range(int(p[i]),int(p[i+2])+1));i+=3
                else:D.add(int(p[i]));i+=1
        elif not re.match(r'^-?\d',q[0]):st=''
    d=os.path.dirname(f);o=os.path.join(d,os.path.basename(ob)) if ob else None
    if not o or not os.path.exists(o):o=sorted(glob.glob(d+'/*.obj'))[0]
    m=os.path.join(d,os.path.basename(mat)) if mat else None
    if not m or not os.path.exists(m):q=glob.glob(d+'/*.mhmat');m=q[0] if q else None
    return np.array(R),D,sc,o,m
