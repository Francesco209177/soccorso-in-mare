# ───────── il paese di Baia Coralina: case creole di doghe con verande, ballatoi e lamiera; mercato, dogana, chiesa, bar di foglie, palafitte. Gira nell'ambito di mondo_tropici.py
ROSSO,VERDE_T,AZZ_T,ZINCO,RUGG,VINO=('lamiera',col('#b23a28')),('lamiera',col('#2f7d5b')),('lamiera',col('#5f93a3')),('lamiera2',col('#b9bdb8')),('lamiera2',col('#a8603c')),('lamiera',col('#7d2f2a'))
PAGLIA=('paglia',col('#d9b878')*1.25)
def parete(w,h,fori,c,m='doghe',y0=0.,passo=1.5,sp=None):muro(w,h,fori,m,c,passo=passo,y0=y0,sp=sp or (lambda X,Y:np.clip(.75*np.exp(-np.maximum(Y-y0,0)/.45),0,1)),uo=(rnd(9),0.))
def tim(a,b,c,k,m='doghe'):  # triangolo di doghe sul piano xy
    P=np.array([a,b,c],float);t=TS[m];n=np.cross(P[1]-P[0],P[2]-P[0]);add(P,n,P[:,:2]/t,[[0,1,2]],k,m)
def rita(q,o,a,b,c=BIANCO,dop=True,sp=False,rep=True):  # ritaglio di legno: fasce che si ripetono (merletto, cresta, amaca) o pezzo intero
    x0,y0,x1,y1=RIT[q];o,a,b=(np.array(v,float) for v in(o,a,b));L=np.linalg.norm(a);v0,v1=1-(y1-.6)/512,1-(y0+.6)/512;u0,u1=(x0+.8)/512,(x1-.8)/512
    if x1-x0>500:u0,u1=0.,max(1,round(L/2.56*10))/10 if rep else 1.
    if sp:u0,u1=u1,u0
    P=np.array([o,o+a,o+a+b,o+b]);n=np.cross(a,b);U=[[u0,v0],[u1,v0],[u1,v1],[u0,v1]];add(P,n,U,[[0,1,2],[0,2,3]],c,'ritagli')
    if dop:add(P,-n,U,[[0,2,1],[0,3,2]],np.asarray(c)*.86,'ritagli')
def cartello(q,o,a,b,c=G*1.05,dop=False,bordo=None):
    x0,y0,x1,y1=CAR[q];u=((x0+.8)/512,1-(y1-.8)/512,(x1-.8)/512,1-(y0+.8)/512);pian(o,a,b,'cartelli',c,nu=1,nv=1,uv=u)
    if dop:o,a,b=(np.array(v,float) for v in(o,a,b));n=np.cross(a,b);n=n/np.linalg.norm(n)*.02;pian(o+a-n,-a,b,'cartelli',c,nu=1,nv=1,uv=u)
def frutti(i,o,a,b,c=G*1.05):x,y=(i%2)*.5,.5-(i//2)*.5;pian(o,a,b,'frutta',c,nu=1,nv=1,uv=(x+.02,y+.02,x+.48,y+.48))
def asta(a,b,s,c=BIANCO,m='intonaco'):  # trave squadrata fra due punti
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);r=math.atan2(-d[2],d[0]);e=math.asin(max(-1,min(1,d[1]/L)));q=(a+b)/2
    with fr(*q,ry=r,rz=e):box([0,0,0],[L,s if not hasattr(s,'__len__') else s[0],s if not hasattr(s,'__len__') else s[1]],m,c,sub=2.6)
def balaustra(a,b,y,h=.92,c=BIANCO):
    a,b=np.array([a[0],y,a[1]],float),np.array([b[0],y,b[1]],float);d=b-a;L=np.linalg.norm(d);n=np.array([-d[2],0,d[0]])/L;u=max(1,round(L));P=np.array([a,b,b+[0,h,0],a+[0,h,0]]);U=[[0,.004],[u,.004],[u,.996],[0,.996]]
    for s in(1,-1):add(P,n*-s,U,[[0,1,2],[0,2,3]] if s<0 else [[0,2,1],[0,3,2]],c,'ringhiera')
    asta(a+[0,h+.02,0],b+[0,h+.02,0],(.05,.10),c)
# ── tetti ad anelli: ogni anello e' un rettangolo (x0,x1,z0,z1,y) dal basso in alto; l'ultimo e' il colmo
def tetto_a(R,tg,cr=BIANCO,fascia=.17,colmi=True,sotto=None,cresta=None,det=2):
    m,c=tg;n4=lambda r:[np.array([r[0],r[4],r[3]]),np.array([r[1],r[4],r[3]]),np.array([r[1],r[4],r[2]]),np.array([r[0],r[4],r[2]])]
    for a,b in zip(R,R[1:]):
        A,B=n4(a),n4(b)
        for i in range(4):
            j=(i+1)%4;p,q,r,s=A[i],A[j],B[j],B[i]
            if np.linalg.norm(q-p)<.05:continue
            if np.linalg.norm(r-s)<.05:r=s+(q-p)*1e-3
            quadr(p,q,r,s,m,c*rnd(1.05,.95),sub=1.9 if det>1 else 4.)
            if colmi and det:tubo([p,s],.075 if m!='paglia' else .13,m if m!='paglia' else 'paglia',c*.86,5)
    t=R[-1];p,q=np.array([t[0],t[4]+.02,(t[2]+t[3])/2]),np.array([t[1],t[4]+.02,(t[2]+t[3])/2])
    if abs(t[1]-t[0])<abs(t[3]-t[2]):p,q=np.array([(t[0]+t[1])/2,t[4]+.02,t[2]]),np.array([(t[0]+t[1])/2,t[4]+.02,t[3]])
    if np.linalg.norm(q-p)>.3 and det:
        tubo([p,q],.09 if m!='paglia' else .20,m,c*.84,6)
        if cresta is not None:rita('cresta',p+[0,.05,0],q-p,[0,.34,0],cresta)
    e=R[0];A=n4(e)
    for i in range(4):  # tavola di gronda e sottogronda
        j=(i+1)%4;p,q=A[i],A[j];L=np.linalg.norm(q-p)
        if m=='paglia':
            k=max(2,round(L/.55));u=np.linspace(0,1,k+1);bb=np.array([.34+.10*math.sin(v*37+i)+rnd(.06) for v in u]);T=p+u[:,None]*(q-p);P=np.r_[T-np.c_[0*u,bb,0*u],T+[0,.03,0]];nn=np.cross(q-p,[0,1,0]);add(P,nn,np.r_[np.c_[u*L/2.3,0*u],np.c_[u*L/2.3,bb/2.3]],griglia(k,1),c*.9,m)
        else:pian(p-[0,fascia,0],q-p,[0,fascia,0],'intonaco',cr,nu=max(1,round(L/3)),nv=1)
    if sotto:
        B=n4((*sotto[:4],sotto[4] if len(sotto)>4 else e[4]));y=e[4]-(fascia if m!='paglia' else .1)
        for i in range(4):j=(i+1)%4;p,q,r,s=A[i].copy(),A[j].copy(),B[j].copy(),B[i].copy();p[1]=q[1]=y;r[1]=s[1]=y+.06;quadr(q,p,s,r,'assi',cr*.62 if m!='paglia' else col('#6a5638'),sub=3.)
def finitura(rif,yt,x0,x1,z=.0):pass
def porta_l(a,b,h,c,aperta=True,sopra=True,ext=True,rif=BIANCO,luce=True):  # porta finestra a due ante di persiana, con sopraluce
    w=b-a;spalle(a,b,0,h+(.42 if sopra else 0),.16,'intonaco',rif*.9)
    if sopra:vetro(a,b,h+.02,h+.40,-.13,0,'#efe6cf');box([(a+b)/2,h,-.08],[w,.06,.12],'intonaco',rif,sub=9)
    if aperta:vetro(a,b,0,h,-.13,0,'#efe6cf');anta(a,0.02,h,-w/2,rnd(.16,.02),c);anta(b,0.02,h,w/2,-rnd(.16,.02),c)
    else:anta(a,.02,h-.01,w/2,0,c,-.03);anta(b,.02,h-.01,-w/2,0,c,-.03)
    H1=h+(.42 if sopra else 0);[pian([q,0,.025],[.12,0,0],[0,H1+.12,0],'intonaco',rif,nu=1,nv=1) for q in(a-.12,b)];pian([a-.2,H1,.03],[w+.4,0,0],[0,.16,0],'intonaco',rif,nu=1,nv=1);pian([a-.2,H1+.16,.03],[w+.4,0,0],[0,0,-.03],'intonaco',rif,nu=1,nv=1)
    if ext:
        m=mondo([(a+b)/2,0,.45])
        if m[2]>-66 and abs(m[1]-QY)<1.3:V['porte'].append([*r2(m),round(verso(),2)])
def finestra_l(a,b,c0,d0,rif,ver,st=None,det=2):finestra(a,b,c0,d0,rif,ver,st or pick(['aperta']*5+['mezza','chiusa']),pick(['#f0ead8','#e8efe9','#f3e2c0']),det,.10)
def scalini(xc,w,z,y0,y1,c=col('#cfc4ab'),m='lastre',al=.17,pe=.29):  # gradini verso +z, dal piano y1 giu' a y0
    n=max(1,round((y1-y0)/al));dy=(y1-y0)/n
    for i in range(n-1):box([xc,(y0-.3+y0+(i+1)*dy)/2+.0,z+(n-1-i-.5)*pe],[w,(i+1)*dy+.3,pe],m,c*rnd(1.05,.95),f='xXYZ',sub=2)
def fronte_v(P,y,h,c,merl='merletto',mens=0,ring=True,vani=(),passo=2.3,det=2,trave=True,palo_=.13):
    """sostegni di una veranda lungo la spezzata P (x,z): pali, trave, merletto, mensole, balaustra; vani = tratti (lato, a, b in metri) senza balaustra"""
    for l,(p,q) in enumerate(zip(P,P[1:])):
        p,q=np.array([p[0],y,p[1]],float),np.array([q[0],y,q[1]],float);d=q-p;L=np.linalg.norm(d);d=d/L;n=max(1,round(L/passo));s=L/n
        if trave:asta(p+[0,h-.08,0],q+[0,h-.08,0],(.18,.12),c)
        for i in range(n+1):
            if i==0 and l>0:continue
            b=p+d*s*i;box([b[0],y+h/2,b[2]],[palo_,h,palo_],'intonaco',c,f='xXzZ',sub=3)
            if det>1:box([b[0],y+.10,b[2]],[palo_+.07,.20,palo_+.07],'intonaco',c,f='xXzZY',sub=9);box([b[0],y+h-.62,b[2]],[palo_+.06,.05,palo_+.06],'intonaco',c,sub=9)
        for i in range(n):
            a,b=p+d*(s*i+palo_/2),p+d*(s*(i+1)-palo_/2);v=b-a
            if merl and det:rita(merl,a+[0,h-.17-.34,0],v,[0,.34,0],c)
            if det>1 and mens is not None:rita('mensola%d'%mens,a+[0,h-.17-.55,0],d*.55,[0,.55,0],c);rita('mensola%d'%mens,b+[0,h-.17-.55,0],-d*.55,[0,.55,0],c)
            m_=(s*(i+.5));ap=any(k==l and u<m_<w for k,u,w in vani)
            if ring and not ap:balaustra((a[0],a[2]),(b[0],b[2]),y+.02,.90,c)
def casa_c(x,z,y,w,d,fl=1,ry=0.,c='#3fb5ab',rif=BIANCO,imp='#f3ecd8',tg=ROSSO,ver='f',vp=1.9,pend=.60,hb=.42,hf=2.95,m='doghe',det=2,ab=0,merl='merletto',mens=0,terra=None,forma='pad',cresta=False,insegna_=None,base=3.,gal=True,scala_=None,luci=1,tende=None,dietro=True,ring0=None):
    """casa creola: fronte nel piano z=0 verso il mare, dentro fino a -d; ver: lati con veranda (f fronte, l r fianchi, b dietro); gal: il ballatoio segue anche ai piani alti"""
    ring0=hb>=.3 if ring0 is None else ring0;c=col(c) if isinstance(c,str) else c;nb=max(2,round(w/2.35));bw=w/nb;bx=[-w/2+(i+.5)*bw for i in range(nb)];terra=terra or ''.join('p' if i==nb//2 else pick('ffp') for i in range(nb));vf,vl,vr_,vb=(vp if q in ver else 0 for q in'flrb');yt=hb+fl*hf
    with fr(x,y,z,ry=ry):
        # zoccolo
        for ax,(a,b,o) in enumerate(((w,d,0),(d,w,0),(w,d,0),(d,w,0))):
            with fr(0,0,-d/2,ry=ax*math.pi/2):pian([-a/2,-base,b/2],[a,0,0],[0,base+hb,0],'pietra',col('#cfc4ac'),sub=2.4)
        for f in range(fl):
            y0=hb+f*hf;bal=(f==0 or gal)
            fo=[]
            for i,cx in enumerate(bx):
                t=terra[i%len(terra)] if f==0 else ('p' if gal and vf and (i%2==nb%2 or nb<4) else 'f')
                if t=='p':fo.append((cx-.52,cx+.52,0,2.06+.42,'p'))
                elif t=='P':fo.append((cx-.86,cx+.86,0,2.10+.42,'P'))
                elif t=='f':fo.append((cx-.46,cx+.46,.78,2.22,'f'))
                elif t=='v':fo.append((cx-min(.95,bw*.42),cx+min(.95,bw*.42),.70,2.28,'v'))
            with fr(0,y0,0):
                parete(w,hf,[q[:4] for q in fo],c,m,passo=1.5 if det>1 else 3.)
                for a,b,e,g,t in fo:
                    if t in'pP':porta_l(a,b,g-.42,imp,rnd()<.72,ext=f==0,rif=rif)
                    elif t=='f':finestra_l(a,b,e,g,rif,imp,None,min(det,2 if f==0 or det>1 else 1))
                    else:spalle(a,b,e,g,.18,'intonaco',rif*.9);vetro(a,b,e,g,-.15,1,imp);[pian([q,e,.02],[.11,0,0],[0,g-e,0],'intonaco',rif,nu=1,nv=1) for q in(a-.11,b)];box([(a+b)/2,e-.05,.08],[b-a+.3,.09,.24],'intonaco',rif,f='xXyYZ',sub=9);pian([a-.15,g,.03],[b-a+.3,0,0],[0,.14,0],'intonaco',rif,nu=1,nv=1)
                for s in(-1,1):
                    with fr(s*w/2,0,-d/2,ry=s*math.pi/2):
                        n=max(1,round(d/3.1));lv=(vl if s<0 else vr_);sf=[((i+.5-n/2)*d/n-.45,(i+.5-n/2)*d/n+.45,.78 if not lv or i%2 else 0.,2.22 if not lv or i%2 else 2.48) for i in range(n)] if det else []
                        parete(d,hf,sf,c,m,passo=2.2 if det>1 else 4.);[finestra_l(*q,rif,imp,None,min(det,1)) if q[2]>0 else porta_l(q[0],q[1],2.06,imp,False,ext=False,rif=rif) for q in sf]
                        if det:[pian([q,0,.03],[.14,0,0],[0,hf,0],'intonaco',rif,nu=1,nv=2) for q in(-d/2,d/2-.14)]
                with fr(0,0,-d,ry=math.pi):
                    n=max(2,round(w/2.6)) if det>1 else 0;sf=[((i+.5-n/2)*w/n-.45,(i+.5-n/2)*w/n+.45,.78 if i!=n//2 or f else 0.,2.22 if i!=n//2 or f else 2.48) for i in range(n)];parete(w,hf,sf,c,m,passo=2.2 if sf else 3.)
                    [finestra_l(*q,rif,imp,None,1) if q[2]>0 else (porta_l(q[0],q[1],2.06,imp,False,ext=False,rif=rif),box([(q[0]+q[1])/2,hb/2-hb-.15,.45],[1.5,hb+.3,.9],'lastre',col('#cfc4ab'),f='xXYZ',sub=9)) for q in sf]
                if det:[pian([q,0,.03],[.14,0,0],[0,hf,0],'intonaco',rif,nu=1,nv=2) for q in(-w/2,w/2-.14)];box([0,hf-.10,.02],[w+.02,.20,.07],'intonaco',rif,f='yZ',sub=3);box([0,.06,.02],[w+.02,.14,.07],'intonaco',rif,f='YZ',sub=3)
        # verande e ballatoi: pavimento, pali, balaustre
        xl,xr,zf_,zb=-w/2-vl,w/2+vr_,vf,-d-vb
        if ver:
            for f in range(fl if gal else 1):
                y0=hb+f*hf;sp_=.16
                for a,b,e,g in([(xl,xr,vf,0.)] if vf else [])+([(xl,-w/2,0.,-d)] if vl else [])+([(w/2,xr,0.,-d)] if vr_ else [])+([(xl,xr,-d,zb)] if vb else []):
                    assito([a,y0,e],[b-a,0,0],[0,0,g-e],col('#b0a086') if f==0 else col('#9f9078'),sub=2.4)
                    if f:pian([a,y0-sp_,g],[b-a,0,0],[0,0,e-g],'assi',rif*.80,sub=3.)
                P=[]
                if vl:P=[(xl,(-d-vb if vb else -d)),(xl,vf if vf else 0.)]
                elif vf:P=[(xl,0.),(xl,vf)]
                if vf:P+=[(xr,vf)]
                if vr_:P+=[(xr,(-d-vb if vb else -d))]
                elif vf:P+=[(xr,0.)]
                if vb:P+=[(xl,-d-vb)]
                Q=[P[0]]
                for q in P[1:]:
                    if math.hypot(q[0]-Q[-1][0],q[1]-Q[-1][1])>.05:Q.append(q)
                P=Q;lf=next((i for i,(p,q) in enumerate(zip(P,P[1:])) if vf and abs(p[1]-vf)<.01 and abs(q[1]-vf)<.01),-1);va=[]
                if f==0 and lf>=0:
                    for i,cx in enumerate(bx):
                        if terra[i%len(terra)] in'pPv':va.append((lf,cx-xl-bw*.62,cx-xl+bw*.62))
                hh_=hf-(.18 if f<fl-1 and gal else .24);fronte_v(P,y0,hh_,rif,merl if det else None,mens if det>1 else None,ring=(ring0 or f>0) and det>0,vani=va,det=det,passo=2.35 if det>1 else 3.4)
                if f==0:  # gonna di grata o di pietra sotto il tavolato
                    for p,q in zip(P,P[1:]):
                        p,q=np.array(p),np.array(q);L=np.linalg.norm(q-p);o=[p[0],hb-.18,p[1]];pian(o,[q[0]-p[0],0,q[1]-p[1]],[0,.18,0],'intonaco',rif,nu=max(1,round(L/3)),nv=1)
                        pian([p[0],-base,p[1]],[q[0]-p[0],0,q[1]-p[1]],[0,base+hb-.18,0],'pietra',col('#bfb49c'),sub=2.8)
                elif det:
                    for p,q in zip(P,P[1:]):box_=np.array([q[0]-p[0],q[1]-p[1]]);L=np.linalg.norm(box_);pian([p[0],y0-.18,p[1]],[box_[0],0,box_[1]],[0,.20,0],'intonaco',rif,nu=max(1,round(L/3)),nv=1)
            if vf and hb>.25:
                for i,cx in enumerate(bx):
                    if terra[i%len(terra)] in'pP' and (scala_ is None or i in scala_):scalini(cx,1.5 if terra[i%len(terra)]=='p' else 2.2,vf,0,hb)
        elif hb>.25:
            for i,cx in enumerate(bx):
                if terra[i%len(terra)] in'pP':box([cx,hb/2-.15,.42],[1.5,hb+.3,.84],'lastre',col('#cfc4ab'),f='xXYZ',sub=2);scalini(cx,1.5,.84,0,hb)
        # tetto
        ov=.42;ex=lambda v:(v+.32) if v else ov
        if forma=='pad':
            y1=yt+.40 if ver and gal or fl==1 and ver else yt+.02;ye=yt-.20 if ver else yt-.14;R0=(-w/2-ex(vl if gal or fl==1 else 0),w/2+ex(vr_ if gal or fl==1 else 0),-d-ex(vb if gal or fl==1 else 0),ex(vf if gal or fl==1 else 0),ye);e=.0;R1=(-w/2-e,w/2+e,-d-e,e,y1);W,D=w/2,d/2;hr=pend*min(W,D);r=abs(W-D);R2=(-r,r,-D,-D,y1+hr) if W>=D else (0,0,-D-r,-D+r,y1+hr)
            if not ver:R0=(-w/2-ov,w/2+ov,-d-ov,ov,yt-.02-ov*pend*.5);R1=(-w/2+.0,w/2-.0,-d,0,yt+.10)
            tetto_a([R0,R1,R2],tg,rif,cresta=rif if cresta else None,sotto=(-w/2,w/2,-d,0),det=det);col_=R2;ym=R1[4]
        else:  # capanna col timpano verso il mare
            hr=pend*w/2;m_,ct=tg;L=math.hypot(w/2+ov,hr*(1+ov/(w/2)));dy=hr*ov/(w/2);zo=.55
            for s in(-1,1):
                A=np.array([s*(w/2+ov),yt-dy,zo]);B=np.array([0,yt+hr,zo]);D_=np.array([0,0,-d-zo-ov]);pian(A if s>0 else A+D_,D_ if s>0 else -D_,B-A,m_,ct*rnd(1.04,.96),sub=1.9 if det>1 else 4.);pian(A+D_ if s>0 else A,-D_ if s>0 else D_,B-A,'assi',rif*.6,sub=3.4) if 0 else None
                pian((A if s>0 else B)-[0,.20,0],(B-A) if s>0 else (A-B),[0,.20,0],'intonaco',rif,nu=2,nv=1);pian(A+(D_ if s<0 else 0)-[0,.16,0],-D_ if s<0 else D_,[0,.16,0],'intonaco',rif,nu=3,nv=1)
                quadr(*(([s*w/2,yt-.02,0],[s*(w/2+ov),yt-dy-.16,zo],[s*(w/2+ov),yt-dy-.16,-d-ov],[s*w/2,yt-.02,-d]) if s<0 else ([s*(w/2+ov),yt-dy-.16,zo],[s*w/2,yt-.02,0],[s*w/2,yt-.02,-d],[s*(w/2+ov),yt-dy-.16,-d-ov])),'assi',rif*.6,sub=4.)
                quadr(*(([s*(w/2+ov),yt-dy-.2,zo],[0,yt+hr-.2,zo],[0,yt+hr-.2,0],[s*w/2,yt-.05,0]) if s<0 else ([0,yt+hr-.2,zo],[s*(w/2+ov),yt-dy-.2,zo],[s*w/2,yt-.05,0],[0,yt+hr-.2,0])),'assi',rif*.6,sub=4.)
            tim([-w/2,yt-.02,0],[w/2,yt-.02,0],[0,yt+hr,0],c,m)
            with fr(0,0,-d,ry=math.pi):tim([-w/2,yt-.02,0],[w/2,yt-.02,0],[0,yt+hr,0],c,m)
            tubo([[0,yt+hr+.03,zo],[0,yt+hr+.03,-d-ov]],.09,m_,ct*.84,6)
            if det:q=min(1.5,w*.2);rita('ventaglio',[-q,yt+hr-.16-q*1.0-.35,zo-.08],[2*q,0,0],[0,q,0],rif) if 0 else None;rita('ventaglio',[-q*.8,yt+.25,.05],[q*1.6,0,0],[0,q*.8,0],rif);vetro(-.0001,.0001,0,.0001,0,0) if 0 else None;[rita('mensola2',[s*(w/2+ov)*.0,yt+hr-.25-.8,zo-.03],[s*.8,0,0],[0,.8,0],rif) for s in(-1,1)]
            if ver and vf:  # falda della veranda appoggiata al muro
                A=[xl-.15,yt-.42,vf+.35];pian(A,[xr-xl+.3,0,0],[0,.62,-vf-.35],m_,ct*.98,sub=1.9);pian([xl-.15,yt-.42-.15,vf+.35],[xr-xl+.3,0,0],[0,.15,0],'intonaco',rif,nu=3,nv=1);pian([xl,yt-.40,0],[xr-xl,0,0],[0,-.0,vf],'assi',rif*.62,sub=3.)
            col_=(0,0,-d,0,yt+hr);ym=yt
        if fl>1 and ver and not gal and vf:  # tettoia sopra il pianterreno
            m_,ct=tg;ya=hb+hf-.10;pian([xl-.2,ya-.12,vf+.38],[xr-xl+.4,0,0],[0,.72,-vf-.38],m_,ct,sub=1.9);pian([xl-.2,ya-.28,vf+.38],[xr-xl+.4,0,0],[0,.16,0],'intonaco',rif,nu=3,nv=1);pian([xl,ya-.10,0],[xr-xl,0,0],[0,0,vf],'assi',rif*.62,sub=3.);[tri(*(([q,ya-.12,vf+.38],[q,ya-.12,0],[q,ya+.60,0]) if q>0 else ([q,ya-.12,0],[q,ya-.12,vf+.38],[q,ya+.60,0])),'intonaco',rif) for q in(xl-.2,xr+.2)]
        for i in range(ab):  # abbaini
            xa=(i+.5-ab/2)*w/(ab+.4);abbaino_c(xa,ym+.10,-.62,1.25,c,rif,imp,tg,pend)
        if luci:
            for i in range(luci):q=(i+.5-luci/2)*w/luci+(.6 if luci==1 else 0);lume_(q,hb+hf-.62,(vf-.35) if vf else .28,.75);[lume_(q+w/luci*.3,hb+hf*2-.62,vf-.35,.45)] if fl>1 and gal and vf else None
        if insegna_ is not None:
            k,wi=insegna_;insegna(0,hb+hf+.18 if fl>1 or forma=='cap' else yt-.10,wi,k,z=(vf+.42) if vf else .1,h=wi/9.4)
        if tende:
            for i,cx in enumerate(bx):
                if terra[i%len(terra)] in'vP':tenda(cx-1.2,cx+1.2,hb+2.75,1.3,tende)
        if det>1 and dietro:tubo([[w/2+vr_+.25 if vr_ else w/2+.32,yt-.3,-d*.30],[w/2+vr_+.25 if vr_ else w/2+.32,1.35,-d*.30]],.04,'ruggine',col('#8d8f8a'),5) if not vr_ else None;botte_acqua(w/2+.62 if not vr_ else w/2+vr_+.6,-d*.30)
    CASE.append((x,z-d/2 if abs(ry)<.5 else z,max(w+vl+vr_,d+vf+vb)*.56));return y+yt
def abbaino_c(x,y,z,w,c,rif,imp,tg,pend):
    with fr(x,y,z):
        h=1.05;parete(w,h,[(-.34,.34,.18,.98)],c);finestra_l(-.34,.34,.18,.98,rif,imp,'chiusa' if rnd()<.4 else 'nuda',1);hr=.55;tim([-w/2,h,0],[w/2,h,0],[0,h+hr,0],c);L=(h+hr)/max(pend,.35)+.2;m,ct=tg
        for s in(-1,1):add([[s*w/2,0,0],[s*w/2,h,0],[s*w/2,h,-h/max(pend,.35)]],[s,0,0],[[0,0],[0,.8],[.6,.8]],[[0,1,2] if s<0 else [0,2,1]],c,'doghe');A=np.array([s*(w/2+.16),h-.12,.22]);B=np.array([0,h+hr+.02,.22]);D_=np.array([0,0,-L]);pian(A if s>0 else A+D_,D_ if s>0 else -D_,B-A,m,ct,nu=2,nv=1);pian((A if s>0 else B)-[0,.12,0],(B-A) if s>0 else (A-B),[0,.12,0],'intonaco',rif,nu=1,nv=1)
def botte_acqua(x,z):  # la cisterna sotto la grondaia
    with fr(x,0,z):tubo([[0,.0,0],[0,.35,0],[0,.95,0],[0,1.3,0]],[.38,.46,.46,.38],'tavole',col('#8d7350'),10,t=1.);disco([0,1.24,0],.38,VERN,col('#17302f'),10);[tubo([[0,yy,0],[0,yy+.05,0]],.475,'ruggine',col('#4a4744'),10) for yy in(.28,.95)]
# ───────── edifici del lungomare
def rimessa(x,z,ry=0):  # capannone delle barche: capriate a vista, barche sui cavalletti, scivolo
    w,d,h=9.4,9.6,3.7;c=col('#8fb6b4')
    with fr(x,QY,z,ry=ry):
        pian([-w/2,.02,0],[w,0,0],[0,0,-d],'cemento',col('#a49a88'),sub=2.2);hr=2.5
        for s in(-1,1):
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):parete(d,h,[(-2.9,-1.7,1.2,2.3),(1.7,2.9,1.2,2.3)],c,'doghe2');[finestra_l(a,a+1.2,1.2,2.3,BIANCO,'#e9e2cf','aperta',1) for a in(-2.9,1.7)]
            with fr(s*(w/2-.02),0,-d/2,ry=-s*math.pi/2):pian([-d/2,0,0],[d,0,0],[0,h,0],'assi',col('#7a6a54'),sub=2.6)
            A=np.array([s*(w/2+.6),h-.30,.9]);B=np.array([0,h+hr,.9]);D_=np.array([0,0,-d-1.5]);pian(A if s>0 else A+D_,D_ if s>0 else -D_,B-A,'lamiera2',col('#a9b0ab'),sub=1.8);A2,B2=A-[0,.06,0],B-[0,.06,0];pian(B2 if s>0 else B2+D_,D_ if s>0 else -D_,A2-B2,'assi',col('#6a5a45'),sub=2.6);pian((A if s>0 else B)-[0,.24,0],(B-A) if s>0 else (A-B),[0,.24,0],'intonaco',BIANCO,nu=3,nv=1)
        with fr(0,0,-d,ry=math.pi):parete(w,h,[],c,'doghe2',passo=3);tim([-w/2,h,0],[w/2,h,0],[0,h+hr,0],c,'doghe2')
        with fr(0,0,-d+.05):pian([-w/2,0,0],[w,0,0],[0,h,0],'assi',col('#75654f'),sub=2.6);tim([-w/2,h,0],[w/2,h,0],[0,h+hr,0],col('#75654f'),'doghe2')
        for zz in(-.1,-3.3,-6.4):asta([-w/2,h,zz],[w/2,h,zz],.2,col('#8d7b60'),'assi');asta([0,h,zz],[0,h+hr-.1,zz],.16,col('#8d7b60'),'assi');[asta([s*w/2*.96,h,zz],[0,h+hr-.12,zz],.16,col('#8d7b60'),'assi') for s in(-1,1)];[asta([s*w/4,h,zz],[0,h+hr*.62,zz],.10,col('#8d7b60'),'assi') for s in(-1,1)]
        for s in(-1,1):box([s*(w/2-.1),h/2,.02],[.28,h,.28],'intonaco',BIANCO,f='xXzZ');box([s*w*.30,h-.02,.02],[w*.4,.10,.05],'intonaco',BIANCO,sub=9) if 0 else None
        with fr(0,h+.55,.14):insegna(0,0,4.4,7,z=.04,h=.62) if 0 else None
        lampada([0,h-.2,-2.5],1.1);lampada([0,h-.3,-6.5],.9);box([0,h-.12,-2.5],[.16,.22,.16],LAMPA,col([1.,.74,.42]),sub=9);box([0,h-.12,-6.5],[.16,.22,.16],LAMPA,col([1.,.74,.42]),sub=9)
        canoa(-3.3,1.05,-4.6,.02,'#d8503a');canoa(-3.3,1.75,-4.6,.02,'#e9b43a');canoa(-3.3,2.45,-4.6,.02,'#2f8fa0')
        for zz in(-2.6,-6.6):[rod([-3.75,yy,zz],[-2.8,yy,zz],.04,'assi',col('#8d7b60')) for yy in(.82,1.52,2.22)];rod([-3.78,0,zz],[-3.78,2.8,zz],.05,'assi',col('#8d7b60'))
        with fr(1.6,0,-4.6):barca('gozzo',4,(0,.62,0),.05);[box([0,.2,q],[1.5,.4,.18],'assi',col('#7a6a50')) for q in(-1.4,1.4)]
        for i in range(5):remo([w/2-.35-i*.07,.02,-1.2-i*.35],.10+.02*i)
        cavalletti(3.4,-1.4,1.4) if 0 else None
    CASE.append((x,z-d/2,7.))
def remo(p,t):
    with fr(*p,rz=t):rod([0,0,0],[0,2.0,0],.024,'assi',col('#c9a76f'),5);box([0,2.3,0],[.16,.62,.025],'assi',col('#d8b57c'),sub=9)
def canoa(x,y,z,ry,c,L=4.6):
    with fr(x,y,z,ry=ry):
        n=10;t=np.linspace(-1,1,n+1);W=.36*np.clip(1-np.abs(t)**2.4,0.02,1)**.7;S_=.26+.16*np.abs(t)**3
        for s in(-1,1):
            P=[];[P.extend([[0,.02+.12*abs(q)**4,q*L/2],[s*a*.8,.06+.10*abs(q)**4,q*L/2],[s*a,b,q*L/2]]) for q,a,b in zip(t,W,S_)];P=np.array(P);F=griglia(2,n);f=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);Nn=np.zeros_like(P);[np.add.at(Nn,F[:,q],f) for q in range(3)];k=Nn[len(P)//2+1][0]*s>0;add(P,Nn if k else -Nn,[0,0],F if k else F[:,::-1],col(c),VERN);add(P*[.93,1,1]+[0,.03,0],-Nn if k else Nn,[0,0],F[:,::-1] if k else F,col('#cdb68a'),VERN);tubo(np.stack([s*W,S_,t*L/2],1),.018,VERN,col('#6a4a2c'),4)
        [box([0,.26,q],[.6,.03,.16],'assi',col('#b98a55'),sub=9) for q in(-.9,.7)]
def officina(x,z,ry=0):  # lamiera ondulata, tettoia, banco, bidoni, motore appeso
    w,d,h=9.2,8.2,3.3;q=[col('#9fb0ac'),col('#b26a45'),col('#7f9a8c'),col('#a9a69a')]
    with fr(x,QY,z,ry=ry):
        pian([-w/2,.02,2.6],[w,0,0],[0,0,-d-2.6],'cemento',col('#8f8778'),sub=2.2)
        for i in range(8):a=-w/2+i*w/8;(pian([a,0 if not 2<=i<=5 else 2.7,0],[w/8,0,0],[0,h-(0 if not 2<=i<=5 else 2.7),0],'lamiera2',pick(q),nu=1,nv=2))
        for s in(-1,1):
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):[pian([-d/2+i*d/7,0,0],[d/7,0,0],[0,h+(.9 if (i>3)==(s>0) else .0)*0,0],'lamiera2',pick(q),nu=1,nv=2) for i in range(7)]
        with fr(0,0,-d,ry=math.pi):[pian([-w/2+i*w/7,0,0],[w/7,0,0],[0,h+1.2,0],'lamiera2',pick(q),nu=1,nv=2) for i in range(7)]
        for s in(-1,1):tri(*(([s*w/2,h,0],[s*w/2,h,-d],[s*w/2,h+1.2,-d]) if s>0 else ([s*w/2,h,-d],[s*w/2,h,0],[s*w/2,h+1.2,-d])),'lamiera2',q[0])
        [pian([-w/2-.3+i*(w+.6)/6,h-.05,.4],[(w+.6)/6,0,0],[0,1.35,-d-.8],'lamiera2',pick([q[1],q[3],q[0],q[1]]),nu=1,nv=5) for i in range(6)]
        [pian([-w/2-.2+i*(w+.4)/5,2.55,3.0],[(w+.4)/5,0,0],[0,.55,-3.05],'lamiera2',pick(q),nu=1,nv=2) for i in range(5)];pian([-w/2-.2,2.50,-.02],[w+.4,0,0],[0,.0,3.0],'assi',col('#5a4c3a'),sub=3.);[rod([a,0,2.8],[a,2.62,2.8],.07,'assi',col('#7a6a50'),6) for a in(-w/2,-1.6,1.6,w/2)]
        pian([-2.3,0,-.9],[4.6,0,0],[0,2.7,0],VETRO,col('#54432e'),nu=1,nv=1,uv=(2,0,3,1),x=.31);spalle(-w/8*2,w/8*2,0,2.7,.9,'lamiera2',q[3]*.6,False)
        insegna(0,2.86,4.6,7,z=3.12,h=.50);[rod([q,2.55,3.05],[q,3.1,3.05],.03,'assi',col('#6a543c'),4) for q in(-1.9,1.9)];box([-3.3,.82,1.0],[1.8,.09,.7],'assi',col('#7a6246'));[box([-3.3+a,.4,1.0+b],[.09,.8,.09],'assi',col('#6a543c')) for a in(-.8,.8) for b in(-.28,.28)];box([-3.0,.98,1.0],[.30,.22,.22],'ruggine',col('#3f5f74'))
        for a,b,t in((3.4,1.4,'fusto1'),(4.0,1.0,'fusto2'),(3.9,1.8,'fusto2')):ogg({'fusto1':'Barrel_01','fusto2':'Barrel_02'}[t],[a,0,b],ry=rnd(6),come=t)
        [ogg('old_tyre',[2.4,.12+i*.21,2.1],s=1.1,rx=math.pi/2,come='gomma',c=G) for i in range(3)]
        rod([0.9,2.5,1.6],[.9,1.45,1.6],.015);box([.9,1.15,1.6],[.42,.5,.34],'ruggine',col('#8fa3a0'));tubo([[.9,.9,1.6],[.9,.25,1.62]],[.12,.05],'ruggine',col('#3a4144'),7);lampada([0,2.4,1.4],1.);box([0,2.42,1.4],[.2,.12,.2],LAMPA,col([1.,.80,.52]),sub=9);V['lavoro'].append(['aggiusta',*r2(mondo([-2.0,0,1.7])),round(verso()+math.pi+.4,2)])
    CASE.append((x,z-d/2,6.6))
def mercato_t(x,z,w=18.,d=10.5):  # tettoia di ghisa e legno: colonne verdi, merletti bianchi, lanternino, banchi di frutta e pesce
    v=col('#1f7a66');h=3.9
    with fr(x,QY,z):
        box([0,.03,-d/2],[w+.6,.12,d+.6],'cemento',col('#c9bda2'),f='xXzZY',sub=2.4);nx,nz=6,3
        for i in range(nx):
            for j in range(nz):
                X,Z=-w/2+.4+i*(w-.8)/(nx-1),-.4-j*(d-.8)/(nz-1);tubo([[X,.09,Z],[X,.30,Z],[X,.34,Z],[X,.9,Z],[X,.95,Z],[X,h-.7,Z],[X,h-.6,Z]],[.17,.17,.11,.10,.12,.075,.13],'ruggine',v,8)
                for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                    if -w/2<X+a*.6<w/2 and -d<Z+b*.6<0:rita('mensola1',[X+a*.07,h-1.05,Z+b*.07],[a*.85,0,b*.85],[0,.85,0],BIANCO)
        for j in range(nz):Z=-.4-j*(d-.8)/(nz-1);asta([-w/2,h-.10,Z],[w/2,h-.10,Z],(.2,.16),v)
        for i in range(nx):X=-w/2+.4+i*(w-.8)/(nx-1);asta([X,h-.10,0],[X,h-.10,-d],(.2,.14),v)
        for a,b,o in(([-w/2-.7,h-.42,.72],[w+1.4,0,0],0),([w/2+.7,h-.42,.72],[0,0,-d-1.44],0),([w/2+.7,h-.42,-d-.72],[-w-1.4,0,0],0),([-w/2-.7,h-.42,-d-.72],[0,0,d+1.44],0)):rita('merletto2',a,b,[0,.42,0],BIANCO)
        R=[(-w/2-.75,w/2+.75,-d-.75,.75,h),(-w/2+2.6,w/2-2.6,-d+2.6,-2.6,h+1.55)];tetto_a(R+[(-w/2+2.6,w/2-2.6,-d+2.6,-2.6,h+1.56)],('lamiera',col('#2f8567')),BIANCO,sotto=None,colmi=True)
        # lanternino: fascia di persiane e secondo tetto
        a,b,yl=w/2-2.7,d/2-2.7,h+1.5
        for ax,(p,q) in enumerate(((a,b),(b,a),(a,b),(b,a))):
            with fr(0,yl,-d/2,ry=ax*math.pi/2):n=max(2,round(2*p/1.0));[pian([-p+i*2*p/n,0,q],[2*p/n,0,0],[0,.85,0],'persiana',BIANCO*.95,nu=1,nv=1,uv=(0,0,1,1)) for i in range(n)]
        tetto_a([(-a-.5,a+.5,-d/2-b-.5,-d/2+b+.5,yl+.80),(-a+b,a-b,-d/2,-d/2,yl+.80+b*.72)],('lamiera',col('#2f8567')),BIANCO,cresta=BIANCO,sotto=(-a,a,-d/2-b,-d/2+b))
        pian([-w/2-.7,h-.02,-d-.7],[w+1.4,0,0],[0,0,d+1.4],'assi',col('#b8ab90')*.75,sub=3.)
        insegna(0,h+.38,6.6,0,z=.86,h=.72);box([0,h+.38,.80],[6.9,.92,.05],'intonaco',v,sub=3)
        for i in range(5):X=-w/2+.4+(i+.5)*(w-.8)/5;lume_(X,h-.75,-.5,.62);lume_(X,h-.75,-d/2,.62)
        # banchi
        T=['#d8503a','#e9b43a','#2f8fa0','#6aa84f','#d8503a']
        for i in range(5):
            X=-w/2+.4+(i+.5)*(w-.8)/5;banco_f(X,-1.5,0.,i,T[i]);banco_f(X,-d+2.0,math.pi if i%2 else 0,(i+2)%5,T[(i+2)%5]) if i!=2 else None
            if i<4:V['lavoro'].append(['banco',*r2(mondo([X,.09,-2.45])),0.]);V['lavoro'].append(['cliente',*r2(mondo([X,.0,.55])),3.14])
        for i in range(12):cesta_(rnd(w/2,-w/2),.09,rnd(-3.2,-d+3.4))
        for X in(-w/2+1.4,w/2-1.6):[ogt('casco',[X+q*.34,h-1.25-.1*(q%2),-.35],s=3.,ry=rnd(6)) for q in range(3)];rod([X-.2,h-.7,-.35],[X+1.,h-.7,-.35],.02)
        cartello('cocco',[w/2-3.6,1.2,.02],[1.5,0,0],[0,.42,0]);sacco(-w/2+.9,-.2);sacco(-w/2+1.5,.05);sacco(w/2-.8,-.1)
    CASE.append((x,z-d/2,11.));CASE.append((x-5,z-d/2,6.));CASE.append((x+5,z-d/2,6.))
def sacco(x,z,y=0.,c='#b8a37a'):tubo([[x,y,z],[x,y+.20,z],[x,y+.48,z],[x,y+.60,z]],[.22,.27,.22,.13],'tessuto',col(c),8);disco([x,y+.56,z],.17,VERN,col(pick(['#e6d6ac','#7a3f26','#c9a24a'])),8)
def cesta_(x,y,z,s=1.):
    with fr(x,y,z,ry=rnd(3),s=s):k=int(rng.integers(4));tubo([[0,0,0],[0,.30,0]],[.24,.33],'intreccio',G*.9,9,t=.6);disco([0,.27,0],.31,VERN,col('#3a2c1c'),9);frutti(k,[-.21,.30,.21],[.42,0,0],[0,0,-.42])
def banco_f(x,z,ry,k,c):  # banco inclinato con quattro cassette di frutta (k=1: pesce sul ghiaccio)
    with fr(x,.09,z,ry=ry):
        w=2.7;box([0,.42,0],[w,.84,.9],'doghe',col(c),f='xXzZ',sub=2.);box([0,.86,0],[w+.1,.05,1.02],'assi',col('#c9b48e'))
        for i in range(4):
            X=-w/2+(i+.5)*w/4
            with fr(X,.90,.02,rx=.24):
                box([0,.05,0],[w/4-.06,.16,.84],'assi',col('#b89a6a'),f='xXzZ',sub=9);a,b=w/4-.08,.80
                if k==1:pian([-a/2,.125,b/2],[a,0,0],[0,0,-b],'pesce_ghiaccio',G*1.2,nu=1,nv=1,uv=((i%2)*.5+.02,.5-(i//2)*.5+.02,(i%2)*.5+.48,.5-(i//2)*.5+.48))
                else:frutti((i+k)%4,[-a/2,.13,b/2],[a,0,0],[0,0,-b])
def dogana(x,z,w=16.6,d=10.5):  # pietra corallina: cinque archi di portico, piano nobile con balcone, orologio, bandiera
    c=col('#e9cf92')*.96;cn=col('#dccfae');h0,h1=4.5,4.2;n=5;s=(w-1.4)/n;ri='#2f6f8f'
    with fr(x,QY,z):
        fo=[(-w/2+.7+i*s+.34,-w/2+.7+(i+1)*s-.34,0,3.72) for i in range(n)];muro(w,h0,fo,'conci',cn,passo=1.3)
        for a,b,_,e in fo:r=(b-a)/2;arco(a,b,e,r,.62,'conci',cn);spalle(a,b,0,e,.62,'conci',cn*.92,False);box([a-.0,e-r-.06,-.31],[.16,.16,.74],'cemento',cn,f='xXyYZ',sub=9) if 0 else None
        p=3.0;pian([-w/2,.05,0],[w,0,0],[0,0,-p],'lastre',LAS*1.05,sub=2.);pian([-w/2,h0-.1,-p],[w,0,0],[0,0,p-.3],'assi',col('#8d7452'),sub=2.4)
        with fr(0,0,-p):
            fi=[(-w/2+.7+(i+.5)*s-.62,-w/2+.7+(i+.5)*s+.62,0 if i%2==0 else .8,2.55) for i in range(n)];muro(w,h0,fi,'intonaco2',c,passo=1.6)
            for i,f in enumerate(fi):
                if i%2==0:spalle(*f,.3,'conci',cn,False);porta(f[0],f[1],2.55,.24,'#2f5f6f')
                else:finestra(*f,cn,ri,'aperta','#efe6cf',1)
        for i in range(n):lume_(-w/2+.7+(i+.5)*s,3.05,-1.5,.72);rod([-w/2+.7+(i+.5)*s,3.3,-1.5],[-w/2+.7+(i+.5)*s,h0,-1.5],.012)
        with fr(0,h0,0):
            fo=[(-w/2+.7+(i+.5)*s-.60,-w/2+.7+(i+.5)*s+.60,.10,2.75) for i in range(n)];muro(w,h1,fo,'intonaco2',c,passo=1.4,sp=lambda X,Y:np.clip(.55*np.exp(-Y/.6)+.4*np.exp(-(h1-Y)/.5),0,1))
            for f in fo:
                spalle(*f,.22,'conci',cn);vetro(*f,-.18,0,'#efe6cf');anta(f[0],.12,2.72,-.60,.10,ri);anta(f[1],.12,2.72,.60,-.10,ri);[pian([q,.0,.04],[.17,0,0],[0,2.95,0],'conci',cn,nu=1,nv=2) for q in(f[0]-.17,f[1])];box([(f[0]+f[1])/2,3.02,.08],[1.9,.20,.22],'cemento',cn,f='xXyYZ',sub=9);tri([f[0]-.3,3.12,.10],[f[1]+.3,3.12,.10],[(f[0]+f[1])/2,3.55,.10],'intonaco',cn)
            box([0,-.02,.55],[w-.6,.16,1.3],'cemento',cn,f='xXyYZ',sub=2.4);[rita('mensola3',[-w/2+.7+i*s,-1.0,.02],[0,0,1.05],[0,.92,0],cn) for i in range(n+1)];balaustra((-w/2+.35,1.12),(w/2-.35,1.12),.06,1.,BIANCO);[balaustra((q,0.02),(q,1.12),.06,1.,BIANCO) if q>0 else balaustra((q,1.12),(q,.02),.06,1.,BIANCO) for q in(-w/2+.35,w/2-.35)]
            V['balconi'].append([*r2(mondo([-3.,.08,1.1])),0.,2.5,1.1]);V['balconi'].append([*r2(mondo([3.4,.08,1.1])),0.,2.5,1.1])
            for sx in(-1,1):
                with fr(sx*w/2,-h0,-d/2,ry=sx*math.pi/2):
                    fs=[(a-.55,a+.55,h0+.85,h0+2.6) for a in(-2.9,0,2.9)]+[(a-.5,a+.5,1.2,2.7) for a in(-2.2,.9)];muro(d,h0+h1,fs,'intonaco2',c,passo=1.8);[finestra(*f,cn,ri,pick(['aperta','chiusa']),'#efe6cf',1) for f in fs]
                    for yy in np.arange(.3,h0+h1-.3,.62):[pian([a,yy,.03],[.62 if int(yy/.62)%2 else .42,0,0],[0,.52,0],'conci',cn,nu=1,nv=1) for a in(-d/2,)];[pian([d/2-(.62 if int(yy/.62)%2 else .42),yy,.03],[.62 if int(yy/.62)%2 else .42,0,0],[0,.52,0],'conci',cn,nu=1,nv=1)]
            for yy in np.arange(.2,h1-.3,.62):[pian([-w/2 if q<0 else w/2-(.62 if int(yy/.62)%2 else .42),yy,.03],[.62 if int(yy/.62)%2 else .42,0,0],[0,.52,0],'conci',cn,nu=1,nv=1) for q in(-1,1)]
            with fr(0,-h0,-d,ry=math.pi):muro(w,h0+h1,[],'intonaco2',c,passo=3.)
            # cornicione, attico con vasi, frontone con l'orologio
            box([0,h1+.02,-d/2+.0],[w+.7,.26,d+.7],'cemento',cn,sub=2.4);box([0,h1-.22,-d/2],[w+.4,.24,d+.4],'cemento',cn*.95,f='xXzZy',sub=2.4);pian([-w/2,h1+.16,0],[w,0,0],[0,0,-d],'cemento',col('#b9ad95'),sub=2.6)
            for ax,(a,b) in enumerate(((w,d),(d,w),(w,d),(d,w))):
                with fr(0,h1+.15,-d/2,ry=ax*math.pi/2):
                    k=round(a/2.8)
                    for i in range(k):L=a/k-.42;q=-a/2+(i+.5)*a/k;balaustra((q-L/2,b/2-.12),(q+L/2,b/2-.12),0,.74,cn)
                    for i in range(k+1):q=-a/2+i*a/k;box([q,.42,b/2-.12],[.42,.84,.42],'conci',cn,f='xXzZY',sub=9);(tubo([[q,.84,b/2-.12],[q,.95,b/2-.12],[q,1.15,b/2-.12],[q,1.32,b/2-.12]],[.10,.15,.19,.10],'cemento',cn,7) if ax==0 else None)
            P=[(-2.7,0),(2.7,0),(2.5,.7),(1.7,1.0),(1.3,1.9),(.6,2.3),(0,2.42),(-.6,2.3),(-1.3,1.9),(-1.7,1.0),(-2.5,.7)];P3=np.array([[a,h1+.15+b,.10] for a,b in P]);add(np.r_[[[0,h1+1.2,.10]],P3],[0,0,1],np.r_[[[0,1.2]],np.array(P)]/2.7,[[0,1+i,1+(i+1)%len(P)] for i in range(len(P))],cn,'conci');add(np.r_[[[0,h1+1.2,-.25]],P3-[0,0,.35]],[0,0,-1],np.r_[[[0,1.2]],np.array(P)]/2.7,[[0,1+(i+1)%len(P),1+i] for i in range(len(P))],cn,'conci')
            for i in range(1,len(P)):a,b=P3[i],P3[(i+1)%len(P)];pian(b,a-b,[0,0,-.35],'cemento',cn,nu=1,nv=1) if 0 else quadr(a,b,b-[0,0,.35],a-[0,0,.35],'cemento',cn)
            q=np.linspace(0,2*math.pi,21)[:-1];add(np.r_[[[0,0,0]],np.stack([np.cos(q)*.62,np.sin(q)*.62,0*q],1)]+[0,h1+1.35,.13],[0,0,1],[0,0],[[0,1+i,1+(i+1)%20] for i in range(20)],col('#f7f1df'),VERN);rod([0,h1+1.35,.15],[0,h1+1.80,.15],.025,c=col('#15181a'));rod([0,h1+1.35,.15],[.30,h1+1.20,.15],.03,c=col('#15181a'));tubo([[math.cos(a)*.66,h1+1.35+math.sin(a)*.66,.13] for a in np.linspace(0,2*math.pi,21)],.045,'ruggine',col('#8a6a34'),4)
            rod([0,h1+2.4,-.1],[0,h1+7.2,-.1],.05,'assi',BIANCO,6);bandiera(0.05,h1+7.1,-.1,2.3,1.35)
        box([0,h0+.62,1.19],[4.9,.60,.05],'intonaco',cn,f='xXyYZ');insegna(0,h0+.62,4.7,2,z=1.24,h=.48);box([0,h0+.02,.06],[w+.1,.24,.16],'cemento',cn,f='xXyYZ',sub=2.4)
    CASE.append((x,z-d/2,9.6))
def bandiera(x,y,z,w,h,q='bandiera'):  # drappo gonfio di vento
    n=8;u=np.linspace(0,1,n+1);x0,y0,x1,y1=CAR[q];zz=z+.22*np.sin(u*7.)*u;P=np.r_[np.stack([x+w*u,y-h-.10*u+0*u,zz],1),np.stack([x+w*u,y-.10*u,zz+.05*np.sin(u*9)],1)];U=np.r_[np.stack([(x0+(x1-x0)*u)/512,0*u+1-(y1-1)/512],1),np.stack([(x0+(x1-x0)*u)/512,0*u+1-(y0+1)/512],1)];F=griglia(n,1);add(P,[0,.1,1],U,F,G*1.1,'cartelli');add(P,[0,.1,-1],U,F[:,::-1],G*1.0,'cartelli')
def chiesa_t(x=4.5,z=-84.,y=3.05):  # bianca di calce, facciata mossa alla spagnola, campanile con cupolino azzurro
    b=col('#f7f3e8');cn=col('#e2d5b6');az=col('#2f7fa0');W,Hh,L=11.6,8.2,20.
    with fr(x,y,z):
        pf=lambda t:Hh+3.6*np.where(np.abs(t)<.36,np.sqrt(np.clip(1-(t/.36)**2,0,1))*.42+.58,np.where(np.abs(t)<.70,.18+.40*((.70-np.abs(t))/.34)**1.6,.18*np.sqrt(np.clip(1-((np.abs(t)-.70)/.30)**2,0,1))))
        fo=[(-1.15,1.15,0,3.9),(-.85,.85,5.2,7.4),(-4.1,-3.2,2.2,4.6),(3.2,4.1,2.2,4.6)];muro(W,Hh,fo,'intonaco2',b,passo=1.3,sp=lambda X,Y:np.clip(.7*np.exp(-Y/.7)+.35*np.exp(-(Hh-Y)/.6),0,1));t=np.linspace(-1,1,29);X=t*W/2;P=np.r_[np.stack([X,0*X+Hh,0*X],1),np.stack([X,pf(t),0*X],1)];add(P,[0,0,1],P[:,:2]/3.2,griglia(28,1),b,'intonaco2',np.r_[0*X,.35+0*X])
        with fr(0,0,-.55,ry=math.pi):Q=P*[-1,1,1];add(Q,[0,0,1],Q[:,:2]/3.2,griglia(28,1)[:,::-1],b,'intonaco2')
        T_=np.stack([X,pf(t)+.02,0*X],1)
        for i in range(28):quadr(T_[i]+[0,0,.14],T_[i+1]+[0,0,.14],T_[i+1]-[0,0,.7],T_[i]-[0,0,.7],'cemento',cn);pian(T_[i]+[0,-.24,.14],T_[i+1]-T_[i],[0,.24,0],'cemento',cn,nu=1,nv=1)
        spalle(-1.15,1.15,0,3.9,.6,'conci',cn,False);arco(-1.15,1.15,3.9,1.15,.6,'intonaco2',b);pian([-1.15,0,-.5],[2.3,0,0],[0,3.9,0],'portone',col('#4a6f78'),nu=1,nv=2,uv=(0,0,1,1));[box([q*1.45,2.0,.10],[.5,4.0,.32],'conci',cn,f='xXzZ',sub=2) for q in(-1,1)];box([0,4.2,.14],[3.6,.42,.42],'conci',cn,sub=2);tri([-1.7,4.42,.2],[1.7,4.42,.2],[0,5.0,.2],'intonaco',cn)
        spalle(-.85,.85,5.2,7.4,.4,'intonaco',cn);arco(-.85,.85,7.4,.85,.4,'intonaco2',b);vetro(-.85,.85,5.2,7.4,-.34,2,'#d9d2c0')
        for a in(-4.1,3.2):spalle(a,a+.9,2.2,4.6,.35,'intonaco',cn);arco(a,a+.9,4.6,.45,.35,'intonaco2',b);vetro(a,a+.9,2.2,4.6,-.30,2,'#d9d2c0');box([a+.45,2.1,.06],[1.3,.14,.22],'cemento',cn,f='xXyYZ',sub=9)
        for a in(-W/2+.4,-2.35,2.35,W/2-.4):box([a,Hh/2,.10],[.62,Hh,.26],'intonaco',cn*1.06,f='xXZ',sub=2)
        box([0,Hh-.05,.16],[W+.3,.30,.40],'cemento',cn,f='xXyYZ',sub=2);box([0,Hh+2.35,.10],[.9,1.2,.12],'conci',cn);box([0,Hh+4.5,-.25],[.14,1.5,.14],'intonaco',cn);box([0,Hh+4.7,-.25],[.8,.14,.14],'intonaco',cn)
        for s in(-1,1):  # navata, contrafforti
            with fr(s*(W/2-.15),0,-L/2,ry=s*math.pi/2):
                fo=[(q-.5,q+.5,3.6,6.0) for q in(-7.,-2.4,2.4,7.)];muro(L,6.9,fo,'intonaco2',b,passo=2.);[(spalle(*f,.35,'intonaco',cn),arco(f[0],f[1],f[3],.5,.35,'intonaco2',b),vetro(*f,-.3,2,'#d9d2c0')) for f in fo]
                for q in(-9.6,-4.7,0,4.7,9.6):quadr([q-.4,-1,1.3],[q+.4,-1,1.3],[q+.4,5.6,.05],[q-.4,5.6,.05],'intonaco2',b,sub=3);[tri(*(([q+e*.4,-1,1.3],[q+e*.4,-1,0],[q+e*.4,5.6,.05]) if e>0 else ([q+e*.4,-1,0],[q+e*.4,-1,1.3],[q+e*.4,5.6,.05])),'intonaco2',b) for e in(-1,1)]
            A=np.array([s*(W/2+.35),6.75,-.5]);B=np.array([0,9.9,-.5]);D_=np.array([0,0,-L+.1]);pian(A if s>0 else A+D_,D_ if s>0 else -D_,B-A,'lamiera',col('#b0432f'),sub=2.)
        tubo([[0,9.95,-.5],[0,9.95,-L-.4]],.10,'lamiera',col('#8f3526'),6)
        with fr(0,0,-L,ry=math.pi):muro(W-.3,6.9,[],'intonaco2',b,passo=3.);tri([-W/2,6.9,0],[W/2,6.9,0],[0,9.9,0],'intonaco2',b)
        with fr(W/2+2.0,0,-2.1):  # campanile
            a=4.;ht=[0,9.4,14.2,17.6]
            for ax in range(4):
                with fr(0,0,0,ry=ax*math.pi/2):
                    with fr(0,0,a/2):
                        f=(-.35,.35,5.6,7.2);muro(a,9.4,[f],'intonaco2',b,y0=-2.,passo=1.4,sp=lambda X,Y:np.clip(.7*np.exp(-np.maximum(Y,0)/.7),0,1));spalle(*f,.4,'intonaco',cn);vetro(*f,-.35,2,'#d9d2c0');[box([q*(a/2-.24),3.7,.05],[.48,11.4,.14],'intonaco',cn*1.06,f='xXZ',sub=3) for q in(-1,1)]
                    with fr(0,0,a/2-.18):
                        q=a-.36;muro(q,14.2,[(-.82,.82,10.2,13.2)],'intonaco2',b,y0=9.4,passo=1.2);arco(-.82,.82,13.2,.82,.5,'intonaco2',b);spalle(-.82,.82,10.2,13.2,.5,'intonaco',cn);balaustra((-.82,-.1),(.82,-.1),10.2,.7,cn);[box([e*(q/2-.18),11.8,.05],[.36,4.7,.12],'intonaco',cn*1.06,f='xXZ',sub=3) for e in(-1,1)]
            for hh_,k in((9.4,.55),(14.2,.6)):box([0,hh_,0],[a+k,.34,a+k],'cemento',cn,sub=2)
            pian([-1.7,10.1,1.7],[3.4,0,0],[0,0,-3.4],'cemento',cn);tubo([[0,13.3,0],[0,12.9,0],[0,12.3,0],[0,12.05,0]],[.14,.36,.44,.60],'ruggine',col('#8a7440'),12);asta([-1.6,13.4,0],[1.6,13.4,0],.16,col('#6a5238'),'assi')
            for i in range(8):
                with fr(0,14.36,0,ry=i*math.pi/4):pian([-.62,0,1.48],[1.24,0,0],[0,1.1,0],'intonaco2',b,nu=1,nv=1)
            sfera([0,15.45,0],1.62,'lamiera',az*.95,16,7,1.12,giu=1e-6);[tubo([[math.cos(t)*1.64*math.cos(u),15.45+1.84*math.sin(u),math.sin(t)*1.64*math.cos(u)] for u in np.linspace(0,1.45,7)],.05,'intonaco',cn,4) for t in np.arange(8)*math.pi/4];tubo([[0,17.2,0],[0,17.9,0]],[.32,.26],'intonaco',cn,8);sfera([0,17.95,0],.32,'lamiera',az,8,4,giu=1e-6);rod([0,18.2,0],[0,19.9,0],.045);rod([-.38,19.35,0],[.38,19.35,0],.04)
            [(tubo([[q,.0+14.4,e],[q,14.9,e],[q,15.2,e]],[.16,.2,.02],'cemento',cn,6)) for q in(-1.9,1.9) for e in(-1.9,1.9)];lampada([0,11.6,0],1.1);lampada([0,10.6,3.],.7)
        pian([-W/2-6,.02,6.],[W+15.,0,0],[0,0,-7.],'lastre',LAS,sub=2.2);[lampione(q,4.6,0,1.) for q in(-5.2,5.2)]
        V['porte'].append([*r2(mondo([0,0,.5])),0.])
    n=8;zz=z+6.;CASE.extend([(x,z-5,8.),(x,z-15,8.),(x+7,z-2,5.),(x,z+6,6.)])   # gradinata verso la piazza
    for i in range(n):h=(y-1.62)/n;box([x,1.62+(i+.5)*h-.3,zz+(n-i-.5)*.42],[11.,h+.6,.42],'conci',cn*.92,f='xXYZ',sub=2.4)
    pian([x-13,1.0,zz],[26.,0,0],[0,y-1.0,0],'pietra',col('#cfc4ac'),sub=2.4)
    for s in(-1,1):balaustra((x+s*5.8,zz-.05),(x+s*13,zz-.05),y,.95,cn) if s>0 else balaustra((x-13,zz-.05),(x-5.8,zz-.05),y,.95,cn);box([x+s*5.65,y-.3,zz+1.6],[.36,2.6,3.6],'conci',cn,f='xXYZz',sub=2.);tubo([[x+s*5.65,y+1.0,zz+3.1],[x+s*5.65,y+1.15,zz+3.1],[x+s*5.65,y+1.5,zz+3.1],[x+s*5.65,y+1.7,zz+3.1]],[.14,.2,.32,.24],'coppi' if 0 else 'cemento',col('#c98a62'),8);PIANTE.append([x+s*5.65,y+1.65,zz+3.1,1.2,'oleandro'])
def fontana_t(x,z,y=QY):  # vasca ottagonale di corallo con la conchiglia
    cn=col('#ddcfac')
    with fr(x,y,z):
        tubo([[0,0,0],[0,.12,0],[0,.14,0],[0,.62,0],[0,.70,0],[0,.72,0]],[1.95,1.95,1.75,1.70,1.85,1.60],'conci',cn,8,t=2.7);disco([0,.56,0],1.62,247,G,16);tubo([[0,.5,0],[0,.9,0],[0,1.2,0],[0,1.45,0],[0,1.62,0],[0,1.66,0]],[.34,.22,.20,.30,.78,.62],'cemento',cn,14);disco([0,1.60,0],.66,247,G,14);tubo([[0,1.6,0],[0,1.9,0],[0,2.05,0],[0,2.15,0]],[.12,.10,.20,.02],'cemento',cn,8)
    V['fontane'].append([*r2([x,y,z]),2.15,.75]);CASE.append((x,z,3.))
def bottega_rum(x,z):
    casa_c(x,z,QY,8.2,8.,1,0,'#eebb3f',imp='#7a2418',tg=VINO,ver='fr',terra='vPv',hb=.06,ring0=True,ab=1,merl='merletto2',mens=1,insegna_=(3,4.6),luci=2,pend=.74)
    for i,(a,b) in enumerate(((-3.5,2.7),(-2.75,2.95),(-3.1,2.8))):
        if i<2:ogg('barile',[x+a-1.48,QY,z+b+1.56])
        else:ogg('barile',[x+a-1.48,QY+.86,z+b+1.56])
    with fr(x+5.2,QY,z-2.):  # alambicco di rame sotto la tettoia
        r=col('#c06a35');tubo([[0,0,0],[0,.5,0]],[.7,.7],'mattoni',col('#b98a6a'),12);sfera([0,1.05,0],.62,'ruggine',r,12,8);tubo([[0,1.6,0],[0,2.0,0],[.25,2.25,0],[.9,2.1,0],[1.1,1.5,0]],[.16,.12,.09,.07,.05],'ruggine',r,8);tubo([[1.15,0,0],[1.15,1.35,0]],.36,'tavole',col('#8d7350'),10)
def bar_spiaggia(x=70.,z=-57.5,y=QY):  # tettoia tonda di foglie, bancone, sgabelli, lampadine
    c=col('#8a7152')
    with fr(x,y,z):
        a,b,h=5.4,3.9,2.7;tetto_a([(-a-1.,a+1.,-b-1.,b+1.,h),(-a+1.4,a-1.4,-b+1.6,b-1.6,h+2.0),(-1.6,1.6,0,0,h+3.6)],PAGLIA,sotto=(-a+1.4,a-1.4,-b+1.6,b-1.6,h+1.5))
        for X in(-a,-a/3,a/3,a):
            for Z in(-b,b):
                if Z>0 or abs(X)>a*.9 or 1:tubo([[X,-.1,Z],[X+.05,1.4,Z],[X,h+.3,Z]],[.13,.11,.12],'palma',col('#a89070'),7)
        for Z in(-b,b):asta([-a-.3,h+.02,Z],[a+.3,h+.02,Z],.16,c,'assi')
        for X in(-a,a):asta([X,h+.02,-b-.3],[X,h+.02,b+.3],.16,c,'assi')
        for i in range(-3,4):asta([i*1.6,h+.1,-b],[i*1.1,h+1.9,-b+1.7],.08,c,'assi');asta([i*1.6,h+.1,b],[i*1.1,h+1.9,b-1.7],.08,c,'assi')
        # bancone a elle: bambu e piano di legno
        for p,q in(((-3.4,1.2),(2.6,1.2)),((2.6,1.2),(2.6,-2.4))):
            p,q=np.array(p),np.array(q);d=q-p;L=np.linalg.norm(d);r=math.atan2(-d[1],d[0]);m=(p+q)/2
            with fr(m[0],0,m[1],ry=r):box([0,.52,0],[L,1.04,.5],'intreccio',G*1.05,f='xXzZ',sub=2.);box([0,1.08,.04],[L+.5,.08,.82],'tavole',col('#c79a62'),sub=2.)
        for i in range(5):X=-3.+i*1.25;tubo([[X,0,2.15],[X,.70,2.15]],[.17,.15],'palma',col('#a08860'),7);disco([X,.72,2.15],.21,'tavole',col('#b98f5a'),9)
        with fr(-.3,0,-3.5):pian([-3.,0,-.2],[6.,0,0],[0,2.5,0],'intreccio',G*.95,sub=2.);pian([3.,0,-.24],[-6.,0,0],[0,2.5,0],'intreccio',G*.9,sub=2.);[box([0,yy,0],[5.6,.05,.34],'tavole',col('#8d6d45')) for yy in(1.05,1.55,2.05)];[tubo([[-2.6+i*.21,yy,.02],[-2.6+i*.21,yy+.20,.02],[-2.6+i*.21,yy+.24,.02],[-2.6+i*.21,yy+.33,.02]],[.036,.036,.013,.013],VERN,col(pick(['#3a6a3a','#8a4a1c','#c9b06a','#7a2418','#2f5f7a','#e8e2d0'])),5) for yy in(1.08,1.58) for i in range(25) if rnd()<.86]
        insegna(0,h-.12,4.2,1,z=b+1.06,h=.50);[lume_(q,h-.55,b-.2,.6) for q in(-3.6,0,3.6)];lampada([0,2.2,-1.2],1.);cartello('menu',[-a-.02+.2,1.0,b+.02],[.75,0,0],[0,1.0,0]);frutti(2,[-3.2,1.125,1.45],[.7,0,0],[0,0,-.5]);[sfera([-2.2+i*.24,1.22,1.2],.10,'intonaco',col(pick(['#8fa64a','#a8762f'])),7,5) for i in range(4)]
        V['lavoro'].append(['banco',*r2(mondo([-.6,0,.35])),0.]);V['lavoro'].append(['cliente',*r2(mondo([-1.8,0,2.75])),3.14])
        V['porte'].append([*r2(mondo([-4.6,0,-2.6])),0.])
    CASE.append((x,z,6.4))
def capanna_p(x,z,ry=0,w=4.4,d=3.8,y=None,c=None,aperta=False):  # capanna di paglia
    y=hh(x,z)+.02 if y is None else y
    with fr(x,y,z,ry=ry):
        h=2.05;box([0,.02,-d/2],[w+.5,.24,d+.5],'tavole',col('#b09268'),sub=2.);
        if not aperta:
            muro(w,h,[(-.45,.45,0,1.85),(1.0,1.7,.9,1.6)],'intreccio',G*1.02,passo=1.6,y0=.1);pian([-.45,.1,-.7],[.9,0,0],[0,1.8,0],VETRO,col('#5a4428'),nu=1,nv=1,uv=(0,0,1,1),x=rnd(.98,.02));pian([1.0,.9,-.05],[.7,0,0],[0,.7,0],VETRO,col('#5a4428'),nu=1,nv=1,uv=(0,0,1,1),x=rnd(.98,.02));spalle(-.45,.45,.1,1.85,.7,'intreccio',G*.6,False)
            for s in(-1,1):
                with fr(s*w/2,0,-d/2,ry=s*math.pi/2):pian([-d/2,.1,0],[d,0,0],[0,h-.1,0],'intreccio',G,sub=1.8)
            with fr(0,0,-d,ry=math.pi):pian([-w/2,.1,0],[w,0,0],[0,h-.1,0],'intreccio',G*.95,sub=1.8)
        for a in(-w/2,w/2):[tubo([[a,-.5,b],[a,h+.1,b]],.075,'palma',col('#9a8260'),6) for b in(0,-d)]
        for a in(-w/2,w/2):tubo([[a,-.5,1.3],[a*1.02,h-.15,1.3]],.07,'palma',col('#9a8260'),6)
        r=max(.1,w/2-d/2);tetto_a([(-w/2-.55,w/2+.55,-d-.55,1.65,h-.25),(-w/2+.5,w/2-.5,-d+.5,-.3,h+.95),(-r,r,-d/2,-d/2,h+2.1)],(PAGLIA[0],PAGLIA[1]*rnd(1.06,.86)),sotto=(-w/2,w/2,-d,0,h+.3));lampada([.8,1.7,.5],.5);box([.8,1.7,.12],[.12,.18,.12],LAMPA,col([1.,.70,.38]),sub=9)
    CASE.append((x,z-d/2*math.cos(ry),3.6))
def palafitta(x,z,ry,c,tg,w=6.2,d=5.6,y=1.35,ver='f',imp='#f4efe0'):  # casa su pali sull'acqua, col tavolato attorno
    with fr(x,0,z,ry=ry):
        a0,a1,b0,b1=-w/2-1.,w/2+1.,-d-.6,2.6;assito([a0,y,b1],[a1-a0,0,0],[0,0,b0-b1],col('#a08e72'),sub=2.2)
        for p,q in(((a0,b1),(a1,b1)),((a1,b1),(a1,b0)),((a1,b0),(a0,b0)),((a0,b0),(a0,b1))):pian([p[0],y-.26,p[1]],[q[0]-p[0],0,q[1]-p[1]],[0,.27,0],'assi',col('#7a6a52'),sub=3.)
        for X in np.linspace(a0+.15,a1-.15,4):
            for Z in np.linspace(b0+.15,b1-.15,4):palo(X,Z,-3.4,y-.02+(.95 if Z>2 and X in(a0+.15,) else 0),.13,col('#6f604c'),6)
        for X in np.linspace(a0+.15,a1-.15,4)[:-1]:rod([X,-.3,b1-.15],[X+(a1-a0-.3)/3,y-.3,b1-.15],.05,'assi',col('#665741'),5)
        for zz in(-.6,-2.8):rod([a1-.6,-1.,b1+.1],[a1-.6,y+.8,b1+.1],.03,'assi',BIANCO,5)
        [rod([a1-1.,yy,b1+.1],[a1-.6,yy,b1+.1],.022,'assi',BIANCO,5) for yy in np.arange(-.8,y,.3)];rod([a1-1.,-1.,b1+.1],[a1-1.,y+.8,b1+.1],.03,'assi',BIANCO,5)
        n0=len(CASE)
        with fr(0,y,0):v=len(V['porte']);casa_c(0,0,0,w,d,1,0,c,imp=imp,tg=tg,ver=ver,vp=1.5,hb=.10,base=.0,terra='fpf' if w>6 else 'fp',det=2,merl=pick(['merletto','merletto2']),mens=pick([0,1,3]),dietro=False,m=pick(['doghe','doghe2']));del V['porte'][v:]
        del CASE[n0:];amaca((a0+.3,1.9),(a0+2.3,2.2),y+1.35) if rnd()<.6 else None
def amaca(p,q,y,c=None):  # rete da riposo fra due punti
    c=col(c or pick(['#e6d9b8','#d8503a','#2f8fa0','#e9b43a']));a,b=np.array([p[0],y,p[1]],float),np.array([q[0],y,q[1]],float);d=b-a;L=np.linalg.norm(d);n=np.array([-d[2],0,d[0]])/L;k=10;t=np.linspace(0,1,k+1);C=a+t[:,None]*d;C[:,1]-=.62*np.sin(t*math.pi)**.8;w=.44*np.sin(np.clip(t,0.02,.98)*math.pi)**.6;P=np.concatenate([C-n*w[:,None]+[0,.16,0]*np.sin(t*math.pi)[:,None],C,C+n*w[:,None]+[0,.16,0]*np.sin(t*math.pi)[:,None]]);x0,y0,x1,y1=RIT['amaca'];U=np.concatenate([np.stack([t*1.2,0*t+1-(y1-1)/512],1),np.stack([t*1.2,0*t+1-(y0+y1)/1024],1),np.stack([t*1.2,0*t+1-(y0+1)/512],1)]);F=griglia(k,2);add(P,[0,1,0],U,F[:,::-1] if np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])[1]<0 else F,c,'ritagli');add(P-[0,.004,0],[0,-1,0],U,F if np.cross(P[F[0,1]]-P[F[0,0]],P[F[0,2]]-P[F[0,0]])[1]<0 else F[:,::-1],c*.8,'ritagli')
    for e,s in((a,.16),(b,-.16)):rod(e,e+d*s-[0,.20,0],.012,'assi',CORDA,3)
def torretta(x,z,ry=0):  # bagnino
    y=hh(x,z)
    with fr(x,y,z,ry=ry):
        g=1.9
        for a in(-1.1,1.1):
            for b in(-1.1,1.1):asta([a*1.25,-.4,b*1.25],[a,g,b],.14,BIANCO)
            asta([a*1.2,.2,-1.3],[a,g-.1,1.1],.08,BIANCO)
        assito([-1.5,g+.05,1.9],[3.0,0,0],[0,0,-3.3],col('#b8a583'));pian([-1.5,g-.12,1.9],[3.,0,0],[0,.17,0],'intonaco',BIANCO)
        with fr(0,g+.05,.35):
            c=col('#e8b93a');w,d,h=2.3,1.75,2.0;parete(w,h,[(-.75,.75,.85,1.6)],c);spalle(-.75,.75,.85,1.6,.08,'intonaco',BIANCO);vetro(-.75,.75,.85,1.6,-.07,0,'#efe6cf');[pian([-1.0+0*q,.0,0],[0,0,0],[0,1,0],'intonaco',c) for q in()]
            for s in(-1,1):
                with fr(s*w/2,0,-d/2,ry=s*math.pi/2):parete(d,h,[],col('#d8402f') if s>0 else c)
            with fr(0,0,-d,ry=math.pi):parete(w,h,[(-.4,.4,0,1.8)],c);pian([-.4,0,-.05],[.8,0,0],[0,1.8,0],'portone',col('#2f7f9a'),nu=1,nv=1,uv=(0,0,1,1))
            tetto_a([(-w/2-.4,w/2+.4,-d-.4,.55,h-.05),(-.3,.3,-d/2,-d/2,h+.75)],('lamiera',col('#d8402f')),BIANCO,sotto=(-w/2,w/2,-d,0));cartello('bagnino',[-.72,.22,.03],[1.44,0,0],[0,.46,0])
        fronte_v([(-1.45,-1.35),(-1.45,1.85),(1.45,1.85),(1.45,-1.35)],g+.05,.95,BIANCO,None,None,True,(),1.5,1,False,.08);rod([1.5,g,1.9],[1.5,g+4.6,1.9],.035,'assi',BIANCO,6);tri([1.5,g+4.5,1.9],[1.5,g+3.9,1.9],[2.5,g+4.2,1.85],'tessuto',col('#2f9a55'));tri([1.5,g+3.9,1.9],[1.5,g+4.5,1.9],[2.5,g+4.2,1.85],'tessuto',col('#2f9a55'))
        with fr(0,g+.02,-1.4,rx=math.atan2(g,3.4)):assito([-.45,0,0],[.9,0,0],[0,0,-3.9],col('#b8a583')) if 0 else None
        quadr([.45,g+.03,-1.4],[-.45,g+.03,-1.4],[-.45,-.05,-4.9],[.45,-.05,-4.9],'assi',col('#b8a583'));ogg('lifebuoy',[-1.55,g+.62,.6],ry=-math.pi/2,s=.9,come='salvagente',c=G*1.25)
    CASE.append((x,z,3.4))
def villa(x=-44.,z=-150.,y=19.):  # casa padronale: doppio ballatoio tutt'attorno, belvedere sul tetto
    casa_c(x,z,y,15.5,10.5,2,0,'#f3eee0',imp='#2f6f58',tg=VERDE_T,ver='flrb',vp=2.4,hb=1.1,hf=3.4,terra='fpfPfpf',merl='merletto2',mens=1,pend=.55,cresta=False,luci=3,base=4.,scala_=[3],dietro=False);yt=y+1.1+6.8+.4+.55*5.25
    with fr(x,yt-1.6,z-5.25):
        for ax in range(4):
            with fr(0,0,0,ry=ax*math.pi/2):
                with fr(0,0,1.6):parete(3.2,2.9,[(-1.1,-.3,1.3,2.4),(.3,1.1,1.3,2.4)],col('#f3eee0'));[finestra_l(a,a+.8,1.3,2.4,BIANCO,'#2f6f58','nuda',1) for a in(-1.1,.3)]
        tetto_a([(-2.1,2.1,-2.1,2.1,2.85),(0,0,0,0,4.3)],VERDE_T,BIANCO,sotto=(-1.6,1.6,-1.6,1.6));rod([0,4.2,0],[0,6.,0],.03);lampada([0,1.8,2.4],.8)
    for i in range(6):pianta('reale',x-8.5 if i%2 else x+8.5,z+7+i//2*8,rnd(1.05,.9))
    for s in(-1,1):
        for i in range(5):pianta(pick(['ibisco','buganvillea','croton']),x+s*(3.+i*2.2),z+6.,rnd(1.1,.7))
# ───────── fronte del porto e strade dietro
def paese():
    zf_=-60.6
    rimessa(-71.6,zf_-.4);officina(-60.6,zf_-1.)
    casa_c(-50.4,zf_,QY,8.2,8.2,1,0,'#ef7f68',imp='#2f8f8a',tg=ZINCO,ver='f',terra='vPv',hb=.06,ab=2,insegna_=(6,3.6),mens=0,luci=2,pend=.72,tende='#2f8fa0');banco_f(-52.6,zf_+3.1-.09*0,0,1,'#e8efe9') if 0 else None
    mercato_t(-35.2,zf_+1.2)
    casa_c(-19.2,zf_-.2,QY,10.8,9.2,2,0,'#2fb0a8',imp='#f6f0de',tg=ROSSO,ver='fl',vp=2.1,terra='fpPpf',hb=.06,ring0=True,hf=3.05,ab=3,merl='merletto',mens=1,insegna_=(5,5.2),luci=2,cresta=True,pend=.66)
    bottega_rum(-8.6,zf_-.2)
    fontana_t(4.5,-66.5);chiesa_t()
    dogana(23.6,zf_-.2)
    casa_c(36.9,zf_-.4,QY,6.9,8.6,2,0,'#b79bd0',imp='#5a3f7a',tg=ZINCO,ver='f',vp=1.8,terra='fpf',hb=.06,ring0=True,merl='merletto2',mens=2,forma='cap',pend=.95,luci=1)
    casa_c(45.6,zf_,QY,8.0,8.2,1,0,'#8fd0a4',imp='#c9482f',tg=ROSSO,ver='f',terra='vPv',hb=.06,insegna_=(9,3.2),mens=3,merl='merletto',forma='cap',pend=.80,luci=2,tende='#c9482f')
    casa_c(55.6,zf_-.4,QY,9.4,8.4,2,0,'#f6f4ec',rif=col('#2a74ad'),imp='#2a74ad',tg=AZZ_T,ver='f',vp=2.2,terra='PvP',hb=.06,gal=True,merl=None,mens=None,insegna_=(4,4.4),luci=2,pend=.45)
    bar_spiaggia()
    # seconda fila e case sul pendio
    P=['#f2c14e','#5fb7c9','#ef8f7a','#9ad0b0','#c9a6d8','#f4e3b0','#e0605a','#4fa3a0','#f3a65a','#7fb2e0','#f0eee4','#d6d86a'];I=['#f4efe0','#2f7a6a','#8a3a2c','#2f5f8f','#f4efe0','#5a4a7a'];T=[ROSSO,ZINCO,VERDE_T,RUGG,AZZ_T,VINO,ROSSO,ZINCO];k=0
    for x,z,w,d,fl,ry,ver,fo in((-71.5,-80.5,7.6,7.2,1,.05,'f','pad'),(-60.5,-82,8.4,7.4,2,-.03,'f','cap'),(-49.5,-80.5,7.4,7.,1,.04,'f','pad'),(-37.5,-83,9.,8.,2,0,'fr','pad'),(-14.5,-82,7.8,7.6,1,-.04,'f','cap'),(23.,-83,8.,7.6,1,.03,'f','cap'),(37.5,-82,8.6,7.6,2,-.04,'fl','pad'),(48.5,-81,7.2,7.,1,.05,'f','cap'),(59.5,-83,8.,7.4,2,.02,'f','pad'),(71.5,-80,7.4,7.,1,-.06,'fr','pad')):
        casa_c(x,z,max(1.62,hh(x,z)+.05,hh(x,z-d)-.3),w,d,fl,ry,P[k%12],imp=I[k%6],tg=T[(k*3+1)%8],ver=ver,vp=1.7,hb=.45,forma=fo,pend=[.6,.8,.7][k%3] if fo=='pad' else .85,m=['doghe','doghe2'][k%2],merl=['merletto','merletto2',None][k%3],mens=[0,1,3,2][k%4],ab=[0,0,1][k%3] if fo=='pad' else 0,det=2 if k%2==0 else 1,luci=1);k+=1
    n=0
    for x,z in((-74,-101),(-52,-101),(-37,-104),(-12,-106),(21,-101),(38,-99),(52,-101),(66,-100),(79,-97),(-66,-121),(-25,-122),(-8,-128),(14,-122),(29,-121),(45,-119),(58,-118),(75,-116),(-84,-113),(-78,-138),(-18,-146),(2,-148),(20,-141),(40,-139),(61,-138),(82,-136),(-64,-160),(10,-168),(34,-161),(56,-159),(92,-118),(-98,-96),(-104,-118),(-92,-142),(100,-96),(130,-104),(150,-116),(172,-104),(196,-112),(224,-98)):
        x+=rnd(1.5,-1.5);z+=rnd(1.5,-1.5);w,d=rnd(8.4,6.2),rnd(7.2,5.8);y=max(hh(x,z),hh(x,z-d)-1.2)+.1;sl=y-hh(x,z+1.6);casa_c(x,z,y,w,d,2 if rnd()<.28 else 1,rnd(.16,-.16)-x*.0012,P[int(rng.integers(12))],imp=pick(I),tg=pick(T),ver=pick(['f','f','fr','fl','']),vp=1.6,hb=.5,forma=pick(['pad','pad','cap']),pend=rnd(.85,.58),m=pick(['doghe','doghe2']),merl=pick(['merletto','merletto2',None]),mens=None,det=1,luci=1 if rnd()<.8 else 0,base=5.,dietro=False);n+=1
    villa()
    # palafitte a levante della spiaggia di casa, coi passaggi di legno
    for x,z,ry,c,t in((113,-10.5,.25,'#f0b13a',ROSSO),(125,-14.5,.02,'#2fa9a3',ZINCO),(137.5,-11.5,-.20,'#ef6f5a',VERDE_T),(119.5,6.5,.10,'#8a7fd0',ZINCO),(133,7.5,-.12,'#7cc47a',ROSSO)):palafitta(x,z,ry,c,t);
    for a,b in(((125.5,-34.),(125.5,-22.5)),((113.,-23.5),(138.,-23.5)),((113,-23.5),(113,-17.)),((137.5,-23.5),(137.5,-18.)),((131.2,-23.5),(131.2,.8)),((121.,.2),(134.,.2))):passerella(a,b)
    for x,z,r in((-89.5,-66,.5),(-97.5,-72,.35),(-93,-82,.2),(94,-62,-.25),(164,-52,-.2),(178,-49,-.25)):capanna_p(x,z,r)
    [torretta(x,float(coast(x))-7.2,r) for x,r in((105.5,.05),(208.,-.12))]
def passerella(a,b,y=1.33,w=1.5):
    a,b=np.array(a,float),np.array(b,float);d=b-a;L=np.linalg.norm(d);d/=L;n=np.array([-d[1],d[0]]);k=max(1,round(L/2.6));o=a-n*w/2
    r=math.atan2(-d[1],d[0]);m=(a+b)/2
    with fr(m[0],0,m[1],ry=r):
        u=L/TS['assi'];pian([-L/2,y,w/2],[L,0,0],[0,0,-w],'assi',col('#a08e72'),sub=2.4,uv=(0,0,w/TS['assi'],u)) if 0 else [assito([-L/2+i*L/k,y+rnd(.01),w/2],[0,0,-w],[L/k,0,0] if 0 else [L/k,0,0],col('#a08e72')*rnd(1.08,.9)) if 0 else pian([-L/2+i*L/k,y+rnd(.012),w/2],[L/k,0,0],[0,0,-w],'assi',col('#a08e72')*rnd(1.1,.88),nu=1,nv=1,uv=(0,rnd(4),0+w/1.6,0)) for i in range(k)]
        for s in(-1,1):pian([-L/2 if s>0 else L/2,y-.2,s*w/2],[L*s,0,0],[0,.21,0],'assi',col('#7a6a52'),sub=3.)
        for i in range(k+1):
            for s in(-1,1):palo(-L/2+i*L/k,s*(w/2+.08),-3.,y+(.85 if i%2==0 else .0),.09,col('#6f604c'),5)
