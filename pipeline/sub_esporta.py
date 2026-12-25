# ---------- occlusione: raggi con il BVH di Blender
def chiudi(L):
    off=0;R=dict(P=[],T=[],u=[],N=[],W=[],m=[],t=[]);pz=[]
    for q in L:
        n=len(q['P']);R['T'].append(q['T']+off);[R[k].append(q[k]) for k in('P','u','N','m','t')]
        if q['W'] is not None:R['W'].append(q['W'])
        pz.append((q['n'],len(q['T'])));off+=n
    return {k:np.concatenate(v) if v else None for k,v in R.items()},pz
def ao(P,N,T,na,gruppi_,dist):
    """gruppi_: elenco di (pezzi visti insieme, pezzi da misurare)"""
    A=np.full(len(P),np.nan);np.savez(TMP+'/ao.npz',P=P,N=N,**{f'T{i}':T[np.isin(na,v)] for i,(v,_) in enumerate(gruppi_)},**{f'v{i}':np.unique(T[np.isin(na,m)]) for i,(_,m) in enumerate(gruppi_)},k=len(gruppi_),dist=dist)
    subprocess.run([BPY,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sub_raggi.py'),TMP+'/ao.npz',TMP+'/ao_o.npy','10' if VEL else '28'],check=True,stdout=subprocess.DEVNULL);return np.nan_to_num(np.load(TMP+'/ao_o.npy'),nan=1.)
# ---------- livelli semplificati: stessi vertici, indici ridotti con meshoptimizer
def sempl(R,pz,quote):
    """quote: nome -> [triangoli lod 0, lod 1]; restituisce due elenchi (nome, triangoli)"""
    J_=[];a=0
    for n,c in fondi(pz):T_=R['T'][a:a+c];a+=c;us,inv=np.unique(T_,return_inverse=True);J_.append(dict(p=R['P'][us].round(5).ravel().tolist(),a=np.c_[R['N'][us]].round(3).ravel().tolist(),k=3,w=[.25]*3,i=inv.ravel().tolist(),n=[max(24,int(q*c if q<=1 else q)) for q in quote.get(n,(.8,.32))],err=.05,f=[]))
    json.dump(J_,open(TMP+'/s.json','w'));r=subprocess.run(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'naufraghi_sempl.mjs'),os.path.abspath(MESHOPT),TMP+'/s.json',TMP+'/t.json'],capture_output=True,text=True)
    if r.returncode:print(r.stderr[:600]);return None
    o=[[],[]];a=0
    for (n,c),l in zip(fondi(pz),json.load(open(TMP+'/t.json'))):
        T_=R['T'][a:a+c];a+=c;us=np.unique(T_)
        for k in(0,1):o[k].append((n,us[np.array(l[k],int)].reshape(-1,3)))
    return o
def compatta(R,pz,LL,AO_): # via i vertici che nessun livello usa
    L0_,L1_=LL;us=np.unique(np.concatenate([t.ravel() for _,t in L0_+L1_]));mp=np.full(len(R['P']),-1);mp[us]=np.arange(len(us));R2={k:(None if v is None else v if k=='T' else v[us]) for k,v in R.items()};R2['T']=np.concatenate([mp[t] for _,t in L0_]);return R2,[(n,len(t)) for n,t in L0_],[(n,mp[t]) for n,t in L1_],AO_[us]
def fondi(pz):
    o=[]
    for n,c in pz:
        if o and o[-1][0]==n:o[-1][1]+=c
        else:o.append([n,c])
    return o
def raggruppa(R,pz): # pezzi con lo stesso nome tutti vicini
    na=nome_t(pz);ns=list(dict.fromkeys(na));o=np.argsort([ns.index(a) for a in na],kind='stable');R['T']=R['T'][o];return [(n,int((na==n).sum())) for n in ns]
def pacco(a):
    a=np.asarray(a).astype(np.int64);a=a if a.ndim>1 else a[:,None];d_=np.diff(a,axis=0,prepend=0);z_=np.where(d_>=0,d_*2,-d_*2-1);b=1
    while z_.max()>=256**b:b+=1
    s=b''.join(((z_[:,k]>>(8*q))&255).astype(np.uint8).tobytes() for q in range(b) for k in range(a.shape[1]));c=zlib.compressobj(9,zlib.DEFLATED,-15);return dict(n=len(a),c=a.shape[1],b=b,d=base64.b64encode(c.compress(s)+c.flush()).decode())
def esporta(R,pz,L1,AO_):
    P=R['P'];lo,hi=P.min(0),P.max(0);o=dict(n=len(P),lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((P-lo)/(hi-lo)*65535)),q=pacco(np.round(nor(R['N'])*127)),u=pacco(np.round((R['u']/4+.5).clip(0,1)*65535)),t=pacco(np.c_[np.round(AO_*255),R['m'],np.round(np.clip(R['t']*128,0,255))]))
    if R['W'] is not None:w=R['W'];i4=np.argsort(-w,1)[:,:4];w4=np.take_along_axis(w,i4,1);w4/=w4.sum(1,keepdims=True);q4=np.round(w4*255).astype(int);q4[:,0]+=255-q4.sum(1);i4=np.where(q4>0,i4,0);o['b'],o['w']=pacco(i4),pacco(q4)
    a=0;g={}
    for n,c in pz:g[n]=[a*3,c*3];a+=c
    o['i']=pacco(R['T'].reshape(-1,1));o['g']=g
    if L1:
        a=0;g={}
        for n,T_ in L1:g[n]=[a*3,len(T_)*3];a+=len(T_)
        o['i1']=pacco(np.concatenate([T_ for _,T_ in L1]).reshape(-1,1));o['g1']=g
    return o
rd=lambda v:np.round(np.asarray(v,float),4).tolist()
