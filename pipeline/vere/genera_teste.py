"""genera_teste.py base|volti [nomi] : la parte di pelle comune (viso, collo, mani, occhi, denti) e le facce. Scrive vp_base.json, vp_t_NOME.json, vp_t_NOME.webp (colore), vp_n_NOME.webp (rilievo, ruvidita', capelli rasati), vp_ciglia.webp"""
from comune import *
from scipy.spatial import cKDTree
FASE=sys.argv[1];NOMI=sys.argv[2].split(',') if len(sys.argv)>2 else list(VOLTI)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
RAZZA={'u3':'african','d2':'african','u5':'asian','d5':'asian'}
SMORFIE={'ride':{'mouth-corner-puller':.95,'eye-left-slit':.22,'eye-right-slit':.22},'palpebre':{'eye-left-closure':1.,'eye-right-closure':1.},'bocca':{'mouth-open':.85},
 'pena':{'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.,'mouth-depression':.55,'mouth-retraction':.35,'eye-left-slit':.35,'eye-right-slit':.35},'sforzo':{'eyebrows-left-down':1.,'eyebrows-right-down':1.,'mouth-compression':.7,'eye-left-slit':.40,'eye-right-slit':.40,'nose-compression':.4}}
def smorfie(c,ra):
    O={}
    for k,mix in SMORFIE.items():
        D=np.zeros((c.nV,3))
        for n,w in mix.items():
            f=f'expression/units/{ra}/{n}'
            if not os.path.exists(f'{MP}/targets/{f}.target.gz'):f='expression/units/caucasian/'+n
            i,d=forma(f);D[i]+=d*w
        O[k]=D*c.k
    return O
def topologia(se):
    """indici di pelle, occhi e denti messi insieme: uguali per tutte le facce dello stesso corpo"""
    c=corpo(se);R,V=pelle_facce(c);k=R!='';F,FU,Rk=c.F[k],c.FU[k],R[k];iv,iu,f=saldati(F,FU);reg=np.full(len(iv),'',dtype=object);reg[f.ravel()]=np.repeat(Rk,4);x,y=c.U[iu,0],1-c.U[iu,1];uv=np.zeros((len(iv),2))
    for r in RIQ:q=reg==r;uv[q]=np.stack(nel_foglio(r,x[q],y[q]),1)
    P=[dict(I=np.repeat(iv[:,None],3,1),w=np.tile([1.,0,0],(len(iv),1)),off=np.zeros((len(iv),3)),uv=uv,F=f,W=c.W[iv],tipo=0,N=None,reg=reg,iv=iv)]
    for n,(p,q,r,s),t in(('high-poly',IRIDE,1.),('teeth_base',DENTI,.5)):
        z=c.pezzo(n)
        if n=='high-poly':  # via il guscio trasparente davanti all'iride
            al=np.asarray(Image.open(os.path.dirname(trova('high-poly','mhclo'))+'/../materials/brown_eye.png').convert('RGBA'))[...,3];cu=z.U[z.FU].mean(1);ok=al[np.clip(((1-cu[:,1])*al.shape[0]).astype(int),0,al.shape[0]-1),np.clip((cu[:,0]*al.shape[1]).astype(int),0,al.shape[1]-1)]>128;z.F,z.FU=z.F[ok],z.FU[ok]
        iv2,iu2,f2=saldati(z.F,z.FU);u=np.stack([p+z.U[iu2,0]*(r-p),q+(1-z.U[iu2,1])*(s-q)],1);W=np.zeros((len(iv2),len(OSSA)));W[:,OSSA.index('testa')]=1;P.append(dict(I=z.ref[0][iv2],w=z.ref[1][iv2],off=z.off[iv2],uv=u,F=f2,W=W,tipo=t,nome=n,iv=iv2,Fp=z.F))
    return c,P
def posa(c,P):
    """posizioni e normali di una faccia (in metri, riposo)"""
    VV=c.metri(c.riposo(c.V0,c.W,c.F));NN=normali(VV,c.F);V,N=[VV[P[0]['iv']]],[NN[P[0]['iv']]]
    for p in P[1:]:z=c.pezzo(p['nome']);v=c.metri(c.muovi(z.V,z.W));n=normali(v,z.F);V.append(v[p['iv']]);N.append(n[p['iv']])
    return np.concatenate(V),np.concatenate(N),VV,NN
def barba_dove(c,V):
    """dove cresce la barba: 0..1 per vertice, dal profilo del viso"""
    oy=c.metri((c.osso['eye.L'][0]+c.osso['eye.R'][0])/2);zf=V[(np.abs(V[:,0])<.006)&(np.abs(V[:,1]-oy[1]+.062)<.02)][:,2].max();lab=[i for i,d in enumerate(forma('mouth/mouth-lowerlip-middle-up')[0])];by=c.metri(c.V0[forma('mouth/mouth-lowerlip-middle-up')[0]].mean(0))[1];h=oy[1]-by
    x,y,z=V.T;ax=np.abs(x);an=np.degrees(np.arctan2(ax,z-oy[2]+1.05*h));yr=(y-by)/h;sup=np.interp(an,[0,14,22,32,45,60,75,86,100],[.36,.34,.18,.14,.19,.36,.64,.86,.86]);inf=np.interp(an,[0,40,70,95],[-1.12,-1.02,-.74,-.35]);m=ss(0,.10,sup-yr)*ss(0,.30,yr-inf)*ss(84,72,an);boc=(an<16.5)&(yr<.125)&(yr>-.17);m[boc]=0;return m*(np.abs(z-oy[2])<.2),h,by
if FASE=='base':
    import bpy;J=dict(ossa=OSSA,corpi={})
    for se in'ud':
        c,P=topologia(se);V,N,VV,NN=posa(c,P);U=np.concatenate([p['uv'] for p in P])/FO;W=np.concatenate([p['W'] for p in P]);o=0;T=[];tip=[]
        for p in P:T.append(tri(p['F'])+o);tip+=[p['tipo']]*len(p['iv']);o+=len(p['iv'])
        Tt=np.concatenate(T);tip=np.array(tip);bl=np.zeros(len(V))
        # ombre di contatto: raggi con tutto il corpo in scena
        bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=48;sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.10;sc.render.bake.target='VERTEX_COLORS';SU=lambda v:np.c_[v[:,0],-v[:,2],v[:,1]]
        me=bpy.data.meshes.new('t');me.from_pydata(SU(V).tolist(),[],Tt.tolist());ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);me.color_attributes.new('ao','FLOAT_COLOR','POINT');me.materials.append(bpy.data.materials.new('m'));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.bake(type='AO');a=np.empty(len(V)*4,'f4');me.color_attributes['ao'].data.foreach_get('color',a);ao=a.reshape(-1,4)[:,0]
        _,inv=np.unique(V.round(5),axis=0,return_inverse=True);inv=inv.ravel();nn=inv.max()+1
        for _ in range(3):
            s=np.zeros(nn);q=np.zeros(nn);np.add.at(s,inv,ao);np.add.at(q,inv,1);v=s/q;s=v*2;q=np.full(nn,2.)
            for x,y in((0,1),(1,2),(2,0)):np.add.at(s,inv[Tt[:,x]],v[inv[Tt[:,y]]]);np.add.at(q,inv[Tt[:,x]],1);np.add.at(s,inv[Tt[:,y]],v[inv[Tt[:,x]]]);np.add.at(q,inv[Tt[:,y]],1)
            ao=(s/q)[inv]
        ba=np.zeros(len(V));n0=len(P[0]['iv']);b_,h,by=barba_dove(c,VV);ba[:n0]=b_[P[0]['iv']]*(P[0]['reg']!='bocca');bocca=np.zeros(len(V),bool);bocca[:n0]=P[0]['reg']=='bocca'
        # lontano: niente interno della bocca ne' denti
        Tl=Tt[~(bocca[Tt].any(1)|(tip[Tt]==.5).any(1))];oc=(tip==1)&(N[:,2]>.25);Tl=Tl[~((tip[Tl]==1).any(1)&~oc[Tl].any(1))]  # degli occhi serve solo il davanti, e non si semplifica: se no da lontano sembrano buchi
        L=leggere(Tl,V,N,U,((.30,.03),),blocca=oc.astype('u1'))+leggere(Tl,V,N,U,((.15,.05),),blocca=oc.astype('u1'));b,w=quattro(W);g=c.giunti()
        ordn={k:v.round(5).tolist() for k,v in g.items()};mani=np.isin(np.r_[P[0]['reg'],[''.ljust(1)]*(len(V)-n0)],['mani','avaS','avaD'])
        J['corpi'][se]=dict(n=len(V),n0=n0,giunti=ordn,occhio=c.metri(c.osso['eye.L'][0]).round(5).tolist(),bocca=round(float(by),5),alt=round(float(V[:,1].max()),4),u=pacco(np.round(U*65535)),b=pacco(b),w=pacco(w),a=pacco(np.round(np.stack([np.clip(ao,0,1),ba,tip],1)*255)),i=pacco(Tt.ravel()),l=[pacco(t.ravel()) for t in L],mani=pacco(mani.astype(int)));print(se,'vertici',len(V),'triangoli',len(Tt),[len(t) for t in L],'mani',mani.sum(),flush=True)
        np.savez(f'{LAV}/testa_{se}.npz',V=V,N=N,T=Tt,U=U,reg=np.array(P[0]['reg'],dtype=str),n0=n0,VV=VV)
    scrivi('vp_base',J)
def lum(a):return a@np.array([.30,.59,.11],'f4')
from scipy.ndimage import gaussian_filter as sfo,zoom
if FASE=='volti':
    SOPR=sorted({VOLTI[n]['sop'] for n in VOLTI});CEL={s:(512*(i%2),128*(i//2)) for i,s in enumerate(SOPR)}
    def riq_carta(nome):  # riquadro usato del foglio di sopracciglia e ciglia
        z=corpo('u').pezzo(nome);return z.U.min(0),z.U.max(0),z.mat[0]['diffuseTexture']
    RC={s:riq_carta(s) for s in SOPR+['eyelashes02']};CC=(1024,128*((len(SOPR)+1)//2)+192)
    if len(sys.argv)<3 or 'carte' in sys.argv:
        A=np.zeros((CC[1],CC[0]),'f4')
        for s in SOPR+['eyelashes02']:
            a,b,f=RC[s];im=np.asarray(Image.open(f).convert('RGBA'))[...,3];h,w=im.shape;x0,x1,y0,y1=int(a[0]*w),int(np.ceil(b[0]*w)),int((1-b[1])*h),int(np.ceil((1-a[1])*h));q=Image.fromarray(im[max(0,y0):y1,max(0,x0):x1]);X,Y=CEL.get(s,(0,CC[1]-192));dw,dh=(512,128) if s in CEL else (1024,192);A[Y:Y+dh,X:X+dw]=np.asarray(q.resize((dw,dh),Image.LANCZOS))
        g=np.random.default_rng(3).normal(.8,.12,A.shape)*255;Z=np.dstack([g,g,g,A]);webp(np.asarray(Image.fromarray(np.clip(Z,0,255).astype('u1')).resize((CC[0]*3//4,CC[1]*3//4),Image.LANCZOS)),'vp_ciglia',70,alpha_quality=40)
    for n in NOMI:
        if n not in VOLTI:continue
        v=VOLTI[n];se=n[0];c=corpo(se,v['viso']);_,P=topologia(se);V,N,VV,NN=posa(c,P);mo=smorfie(c,RAZZA.get(n,'caucasian'));n0=len(P[0]['iv']);U=np.concatenate([p['uv'] for p in P]);reg=P[0]['reg']
        M={k:np.concatenate([(D[p['I']]*p['w'][...,None]).sum(1)*(0 if p['tipo']==1 else 1) for p in P]) for k,D in mo.items()}
        lo,hi=V.min(0),V.max(0);J=dict(se=se,lo=lo.round(5).tolist(),hi=hi.round(5).tolist(),p=pacco(np.round((V-lo)/(hi-lo)*65535)),q=pacco(np.round(np.clip(N,-1,1)*127)),occhi=[c.metri(c.osso[f'eye.{q}'][0]).round(5).tolist() for q in'LR'],m={k:(lambda j:dict(j=pacco(j),d=pacco(np.round(d[j]*20000))))(np.nonzero(np.abs(d).max(1)>4e-5)[0]) for k,d in M.items()},cap=v['cap'],ccap=v['ccap'],csop=v['csop'])
        # ciglia e sopracciglia: cartoncini col pelo disegnato, seguono le smorfie
        cv,cf,cu,cm,cn,o=[],[],[],{k:[] for k in mo},[],0;tipo=[]
        for s in('eyelashes02',v['sop']):
            z=c.pezzo(s);iv,iu,f=saldati(z.F,z.FU);p=c.metri(c.muovi(z.V,z.W));a,b,_=RC[s];X,Y=CEL.get(s,(0,CC[1]-192));dw,dh=(512,128) if s in CEL else (1024,192);u=z.U[iu];cu.append(np.stack([(X+(u[:,0]-a[0])/(b[0]-a[0])*dw)/CC[0],(Y+(b[1]-u[:,1])/(b[1]-a[1])*dh)/CC[1]],1));I,w=z.ref;nz=(NN[I]*w[...,None]).sum(1);nu=np.linalg.norm(nz,axis=1)<.3;nz[nu]=[0,.25,1];nz/=np.linalg.norm(nz,axis=1,keepdims=True)+1e-9  # le ciglia sono legate a vertici di servizio, senza normale
            if s in CEL:p=p+nz*.0009
            cv.append(p[iv]);cn.append(nz[iv]);cf.append(tri(f)+o);tipo+=[0 if s in CEL else 1]*len(iv);[cm[k].append((D[I]*w[...,None]).sum(1)[iv]) for k,D in mo.items()];o+=len(iv)
        cv,cn,cu,cf=map(np.concatenate,(cv,cn,cu,cf));W=np.zeros((len(cv),len(OSSA)));W[:,OSSA.index('testa')]=1;J['ciglia']=geometria(cv,cn,cu,W,cf,ao=np.array(tipo),mor={k:np.concatenate(x) for k,x in cm.items()})
        # ── fogli
        S=0
        for s,w in v['pelli']:S=S+np.asarray(Image.open(materiale(trova(s,'mhmat','skins'))[0]['diffuseTexture']).convert('RGB').resize((2048,2048),Image.LANCZOS)).astype('f4')*w
        A=np.zeros((FO[1],FO[0],3),'f4');m=np.zeros((FO[1],FO[0]),'f4');src=Image.fromarray(np.clip(S,0,255).astype('u1'))
        for r,((a,b,cc,d),(p,q,x,y),g) in RIQ.items():
            t=src.crop((round(a*2048),round(cc*2048),round(b*2048),round(d*2048)))
            if g:t=t.transpose(Image.ROTATE_270)
            A[q:y,p:x]=np.asarray(t.resize((x-p,y-q),Image.LANCZOS))
        from PIL import ImageDraw
        im=Image.new('L',FO,0);dr=ImageDraw.Draw(im);[dr.polygon([tuple(U[i]) for i in t],fill=255,outline=255) for t in P[0]['F']];m=np.asarray(im).astype('f4')/255;zo=np.zeros(m.shape,bool);[zo.__setitem__((slice(q,y),slice(p,x)),True) for r,(_,(p,q,x,y),g) in RIQ.items()];m=m*zo;pi=riempi(A,m);A=np.where(m[...,None]>0,A,pi)
        A*=np.array(v['tinta'],'f4');L=lum(A)/255
        # cuoio capelluto: dove la foto mostra i capelli rasati si toglie il colore e si tiene il disegno; il colore lo da' il gioco
        yy,xx=np.mgrid[0:FO[1],0:FO[0]].astype('f4');te=(xx<1403)&(yy<738);vt=cKDTree(U[:n0][reg=='testa']);j=np.nonzero(reg=='testa')[0];px=np.stack([xx[te][::1],yy[te][::1]],1);d3,ix=vt.query(px[::1],k=3);wi=1/(d3+.5);wi/=wi.sum(1,keepdims=True);p3=(V[j][ix]*wi[...,None]).sum(1);oy=np.array(J['occhi']).mean(0);dy=p3[:,1]-oy[1];dz=p3[:,2]-oy[2]
        # attaccatura: alta sulla fronte, scende alle basette e dietro le orecchie fino alla nuca
        ax=np.abs(p3[:,0]);hl=np.interp(ax,[0,.030,.052,.066,.080],[.066,.064,.050,.024,.010]);fr=ss(0,.016,dy-hl)*(dz>-.075);nu=ss(-.095,-.125,dz)*ss(-.075,-.045,dy);la=ss(-.052,-.070,dz)*ss(-.018,.004,dy);sc=np.maximum(np.maximum(fr,la),nu);SC=np.zeros(L.shape,'f4');SC[te]=sc;Lm=sfo(L*(1-SC),22)/np.maximum(sfo((1-SC),22),1e-3);viso=float(np.median(L[te&(SC<.02)&(m>0)]));mis=np.clip((viso*.97-sfo(L,5))/(viso*.22),0,1);SC=np.clip(SC*(.35+.75*mis),0,1);SC=sfo(SC,2.)
        pel=np.median(A[te&(SC<.02)&(m>0)].reshape(-1,3),0);de=np.clip(L/np.maximum(sfo(L,9),.02),.55,1.5);A=A*(1-SC[...,None])+SC[...,None]*pel*(.45+.55*de[...,None])
        # sopracciglia anche dipinte sulla pelle: da lontano restano, da vicino infittiscono
        z=c.pezzo(v['sop']);t=np.asarray(Image.open(z.mat[0]['diffuseTexture']).convert('RGBA')).astype('f4')/255;PT=c.metri(c.muovi(z.V,z.W));kd=cKDTree(VV[P[0]['iv']]);sp=np.zeros(L.shape,'f4');gr=[(a/16,b/16) for a in range(17) for b in range(17-a)];gr=np.array([(1-a-b,a,b) for a,b in gr]);TT,TU=tri(z.F),tri(z.FU)
        if len(TT)==len(TU):
            pp=(PT[TT][:,None]*gr[None,...,None]).sum(2).reshape(-1,3);uu=(z.U[TU][:,None]*gr[None,...,None]).sum(2).reshape(-1,2);al=t[np.clip(((1-uu[:,1])*t.shape[0]).astype(int),0,t.shape[0]-1),np.clip((uu[:,0]*t.shape[1]).astype(int),0,t.shape[1]-1),3];d3,ix=kd.query(pp,k=4);wi=1/(d3+.0006)**2;wi/=wi.sum(1,keepdims=True);q=(U[:n0][ix]*wi[...,None]).sum(1);ok=(np.ptp(U[:n0][ix],axis=1).max(1)<60);S_=np.zeros(L.shape,'f4');C_=np.zeros(L.shape,'f4');np.add.at(S_,(q[ok,1].astype(int),q[ok,0].astype(int)),al[ok]);np.add.at(C_,(q[ok,1].astype(int),q[ok,0].astype(int)),1);sp=np.clip(sfo(S_,1.3)/np.maximum(sfo(C_,1.3),.02),0,1)*np.clip(sfo(C_,2.)*3,0,1)
        cs=np.array([255*(x**(1/2.2)) for x in v['csop']],'f4');A=A*(1-.55*sp[...,None])+cs*.55*sp[...,None]
        # interno della bocca piu' scuro, iride e denti
        p,q,x,y=RIQ['bocca'][1];A[q:y,p:x]*=.62
        for f,(p,q,x,y) in((f"{os.path.dirname(trova('high-poly','mhclo'))}/../materials/{v['iride']}_eye.png",IRIDE),(trova('teeth_base','png'),DENTI)):
            e=Image.open(f).convert('RGBA');e=np.asarray(e.resize((x-p,y-q),Image.LANCZOS)).astype('f4');al=e[...,3:]/255;b=e[...,:3]*al+np.array([225,212,205],'f4')*(1-al)
            if v['iride']=='brown' and f.endswith('eye.png'):q_=np.clip((b[...,0]-b[...,2])/60-.25,0,1)[...,None];g_=(b@np.array([.55,.30,.15],'f4'))[...,None];b=b*(1-q_)+q_*np.clip(g_*np.array([1.30,.86,.55],'f4'),0,255)
            if f.endswith('eye.png'):l_=(b@np.array([.3,.59,.11],'f4'))[...,None];b=l_+(b-l_)*.62
            A[q:y,p:x]=b*(np.array([.90,.86,.84],'f4') if f.endswith('eye.png') else np.array([.86,.82,.74],'f4'))
        webp(A,'vp_t_'+n,86);J['pel']=[round(float(x)) for x in pel];scrivi('vp_t_'+n,J)
        L=lum(A)/255;h=sfo(L,.7)-sfo(L,8.);K=6.5;nx=.5-np.gradient(h,axis=1)*K;ny=.5+np.gradient(h,axis=0)*K;ru=np.clip(.55-(L-sfo(L,14))*1.7,.2,.95);p,q,x,y=IRIDE;nx[q-2:y+2,p-2:x+2]=ny[q-2:y+2,p-2:x+2]=.5;ru[q:y,p:x]=.06;p,q,x,y=DENTI;nx[q:y,p:x]=ny[q:y,p:x]=.5;ru[q:y,p:x]=.22;Z=np.dstack([nx,ny,ru,SC])*255;webp(zoom(Z,(.5,.5,1),order=1),'vp_n_'+n,84,alpha_quality=70,exact=True)
