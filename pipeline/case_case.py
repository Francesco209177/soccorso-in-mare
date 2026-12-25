"""La casa ligure: un solo costruttore con tanti caratteri combinabili (torre, loggia, altana, terrazza, aggetto, scala esterna, portico, capanna, arretrato...)."""
TINTE_L=['#dd9a55','#cf6f52','#e0a48e','#ecce8c','#ecdcb4','#bb5a42','#d8a862','#b3bb94','#efe4cc','#cb8560','#e2bd82','#c97a5e','#e8c0a4','#d5895c','#e6b56a','#c4a98a','#d9b0a0','#efd9a0']
VERDI_L=['#2e5c44','#31594f','#3d6a45','#24473a','#4b6f4f','#2f5a5c','#5a4a33','#40586a']
# tipi di cornice per piano nobile, piani di mezzo, ultimo (indici del foglio 'dipinti')
DECO=dict(ricca=[([1,2],[0],[0]),([3],[4],[0]),([2],[4,0],[0]),([1],[0],[0]),([3,3],[1],[0]),([5],[4],[0])],media=[([4],[0],[0]),([1],[0],[0]),([5],[0],[0]),([2],[0],[7])],povera=[([7],[7],[7]),([0],[0],[7]),([0],[7],[None])],bugne=[([6],[0],[0]),([6],[4],[0])],nuda=[([None],[None],[None])],pietra=[([None],[None],[None])])
def bande(w,B,F,st,cw=0.,passo=2.6):  # piu' strisce di muro sovrapposte: ogni vano viene diviso fra le strisce che attraversa
    for y0,y1,m,c in B:
        G_=[]
        for f in F:
            if f['c0']<y1-.01 and f['d0']>y0+.01:
                g={**f,'c0':max(y0,f['c0']),'d0':min(y1,f['d0'])};r=f.get('fr',f['hw'])
                if f.get('f')=='a' and not(f['d0']<=y1+.01 and f['d0']-r>=y0-.01):g['f']='r'
                G_.append(g)
        if m=='bugne':bugnato(w,y0,y1,G_,st,c=c)
        else:banda(w,y0,y1,G_,st,m,c,cw,passo)
def pianterreno(w,h0,T,st,base='liscio',cw=0.,y0=0.,cb=None):
    """T = [(tipo,cx,hw,h,opzioni)]: p portone, f finestra con inferriata, b bottega, s serranda, a cantina ad arco, F fondaco profondo, o tondo, m murata, n finestra normale"""
    F=[]
    for t,cx,hw,h,q in T:
        c0=q.get('c0',{'f':1.15,'n':1.0,'o':1.7,'m':1.1}.get(t,0.02 if t!='p' else .02));fm='o' if t=='o' else 'a' if q.get('a') or t=='a' else 'r';F.append(foro(cx,hw,c0,h if t!='o' else c0+2*hw,None,fm,t=t,q=q))
    c=st['c'];k=st['cor']
    if base=='bugne':B=[(y0,h0,'bugne',c)]
    elif base=='pietra':B=[(y0,h0,'blocchi',col('#c2b69e')*.92 if cb is None else cb)]
    elif base=='zoccolo':B=[(y0,.95,'scrostato',col('#b9ad98')*.9 if cb is None else cb),(.95,h0,st['m'],c)]
    elif base=='bugnozoc':B=[(y0,.80,'bugne',c),(.80,h0,st['m'],c)]
    elif base=='fascia':B=[(y0,h0,'intonaco2',k*.93 if cb is None else cb)]
    elif base=='rotto':B=[(y0,h0,'mattoni',c*1.02)]
    else:B=[(y0,h0,st['m'],c if cb is None else cb)]
    bande(w,B,F,st,cw if base not in('bugne','pietra') else 0.)
    for f in F:
        t,q=f['t'],f['q']
        if t=='p':portone_(f,st,q.get('p',.32),q.get('c'),numero=st['det']>1)
        elif t=='b':bottega_(f,st,q.get('k','porta'),q.get('ins'),q.get('tenda'),q.get('leg'))
        elif t=='s':bottega_(f,st,'serranda',q.get('ins'),q.get('tenda'))
        elif t=='f':spallette(f,.2,c*.9);vetrata(f['cx']-f['hw'],f['cx']+f['hw'],f['c0'],f['d0'],-.18,0,st['tel']);inferriata(f);davanzale(f,min(st['det'],1))
        elif t=='n':finestr(f,st,q.get('s'),fiori=q.get('g'))
        elif t=='o':spallette(f,.2,c*.9);vetrata(f['cx']-f['hw'],f['cx']+f['hw'],f['c0'],f['d0'],-.18,0,st['tel']);inferriata(f)
        elif t=='m':murata(f,st)
        elif t=='a':
            spallette(f,.35,col('#b5a890')*.9,'pietra',False);r=f['hw'];pian([f['cx']-r,f['c0'],-.33],[2*r,0,0],[0,f['d0'],0],'portone' if q.get('k')!='s' else 'serranda',col(q.get('c') or zp(['#4f6b5a','#6a4630','#3f5a6a','#7a3a2c','#5c5648']))*1.1,nu=1,nv=1,uv=(0,0,1,1.1) if q.get('k')!='s' else None);mostra(f,col('#bdb19a'),.2,.05,m='blocchi') if st['det']>1 else None
        elif t=='F':spallette(f,.45,col('#b5a890')*.9,'pietra',False);stanza(f,q.get('p',4.4),col('#b9a88a')*.75,alta=f['d0'],m='scrostato',lum=q.get('l',.5));mostra(f,col('#bdb19a'),.24,.06,m='blocchi') if st['det']>1 else None
        elif t=='v':pass  # vano aperto: androne, portico
    return F
def loggia_(w,y,hf,n,st,p=2.3,cw=0.,tipo='balaustra',archi=True):  # ultimo piano ad archi: parapetto, pilastri, stanza aperta dietro
    m=.32;q=(w-2*cw-2*m-(n-1)*m*.9)/n;F=[];c=st['c'];hw=q/2;par=.92;fr_=hw if archi and hw<hf-1.9 else .45
    for i in range(n):F.append(foro(-w/2+cw+m+hw+i*(q+m*.9),hw,y+(.10 if tipo!='muro' else par),y+hf-.34,None,'a' if archi else 'r',fr=min(fr_,hw)))
    banda(w,y,y+hf,F,st,cw=cw)
    for f in F:
        spallette(f,.34,st['cor'],sotto=True)
        if tipo!='muro':A=[f['cx']-hw,y+.10,-.12];rit(tipo,A,[2*hw,0,0],[0,.86,0],MARMO if tipo=='balaustra' else col('#23292b'));box([f['cx'],y+.99,-.12],[2*hw,.08,.24],'cemento',MARMO,f='YyzZ',sub=9)
        else:box([f['cx'],y+par+.02,-.10],[2*hw+.1,.07,.36],'cemento',MARMO,f='yYZ',sub=9)
        if st['det']>1:
            for s in(-1,1):box([f['cx']+s*(hw+m*.22),y+hf-.34-min(fr_,hw)-.05,.03],[m*.5+.06,.13,.12],'cemento',st['cor'],f='xXyYZ',sub=9)
    W=w-.5;k=lerp(c,G*1.4,.35);s2={**st,'c':k,'det':1,'sp':lambda X,Y:.15+0*np.asarray(X,float)}
    with fr(0,0,-p):
        G_=[foro(x,.45,y+(.08 if i%2==0 else .95),y+2.15,None,pf=i%2==0) for i,x in enumerate(np.linspace(-W/2+1.,W/2-1.,max(2,n)))];banda(W,y,y+hf,G_,s2);[finestr(f,s2,'nuda' if i%2==0 else 'chiusa',p=.12,fiori=False,sill=False) for i,f in enumerate(G_)]
    for s in(-1,1):pw([s*W/2,y,-p] if s<0 else [W/2,y,-.3],[0,0,(p-.3)*(1 if s<0 else -1)],[0,hf,0],'intonaco2',k*.95)
    pian([-W/2,y+.03,-.30],[W,0,0],[0,0,-p+.3],'mattoni',col('#c79a7c')*.8,sub=2.4);pw([-W/2,y+hf-.02,-p],[W,0,0],[0,0,p-.3],'intonaco2',k*.95,nu=2);lampada([0,y+hf-.5,-p*.55],.42)
    if st['det']>1:[vaso([zr(-W/2+.4,W/2-.4),y+.03,-.75],zr(1.2,.9),True) for _ in range(2)];(panni_(-W/2+.4,W/2-.4,y+hf-.55,-.9) if zb(.4) else None)
def scala_est(w,h,st,verso=1,x0=None,larg=1.15,m='pietra'):
    """scala di pietra addossata al fronte, dal piano della strada al primo piano, con ballatoio e porta-cantina sotto"""
    c=col('#b3a792');n=max(8,round(h/.19));al=h/n;pe=.27;L=n*pe;xb=x0 if x0 is not None else -w/2+.2;s=verso;xe=xb+s*L;xl=xe+s*1.5  # parte in xb, arriva in xe, ballatoio fino a xl
    with fr(xb,0,larg/2+.02,ry=-s*math.pi/2):gradini(-larg/2,larg/2,0,0,n,al,pe,'lastre',c*.8)
    # fianco verso il mare: scalettato chiuso da un parapetto pieno
    A=lambda x,y,z=larg+.04:[x,y,z];k=st['c']*1.0;P=np.array([A(xb,-1.),A(xe,-1.),A(xe,h+.05),A(xb,.0)] if s>0 else [A(xe,-1.),A(xb,-1.),A(xb,.0),A(xe,h+.05)]);pez(P,[0,0,1],uvm(P,t=2.6),[[0,1,2],[0,2,3]],c,m,.4)
    u=.92
    for z,sg in((larg+.20,1),(larg+.02,-1)):
        P=np.array([[xb,0,z],[xe,h,z],[xe,h+u,z],[xb,u,z]]);P=P if (s>0)==(sg>0) else P[[1,0,3,2]];pez(P,[0,0,sg],uvm(P,(0,0,sg)),[[0,1,2],[0,2,3]],k,'intonaco2',.2)
    d=np.array([xe-xb,h,0.]);o=np.array([xb,u,larg+.23]);t=np.array([0,0,-.24]);pian(o,d,t,'cemento',MARMO,nu=2,nv=1) if s>0 else pian(o+t,d,-t,'cemento',MARMO,nu=2,nv=1)
    P=np.array([[xb,0,larg+.02],[xb,0,larg+.20],[xb,u,larg+.20],[xb,u,larg+.02]]);P=P if s<0 else P;pez(P,[-s,0,0],uvm(P,(-s,0,0)),[[0,1,2],[0,2,3]] if s<0 else [[0,1,2],[0,2,3]],k,'intonaco2',.2)
    # ballatoio su arco
    xa,xz=min(xe,xl),max(xe,xl)
    with fr((xa+xz)/2,0,larg+.20):
        W=xz-xa+.24;f=foro(0,.52,0.02,h-.45,None,'a');bande(W,[(-1.,h-.02,m,c)],[f],st);spallette(f,1.,c*.85,m,False);pian([-.52,0,-1.],[1.04,0,0],[0,h-.4,0],'portone',col(zp(['#4f6b5a','#6a4630','#3f5a6a']))*1.1,nu=1,nv=1,uv=(0,0,1,1.1))
        for sx in(-1,1):P=np.array([[sx*W/2,-1,0],[sx*W/2,-1,-larg-.2],[sx*W/2,h,-larg-.2],[sx*W/2,h,0]]);P=P if sx>0 else P[[1,0,3,2]];pez(P,[sx,0,0],uvm(P,(sx,0,0),2.6),[[0,1,2],[0,2,3]],c*.95,m,.3)
        pian([-W/2,h,0.],[W,0,0],[0,0,-larg-.2],'lastre',c*.8,nu=1,nv=1);parapetto_([(-W/2,0),(W/2,0),(W/2,-larg-.2)] if s>0 else [(-W/2,-larg-.2),(-W/2,0),(W/2,0)],h,.95,'ghisa' if zb(.5) else 'muro',k,st)
        if zb(.6):vaso([W/2*.6*s,h,-.35],1.2,True)
    return (xa+xz)/2
def tettoia(xc,w,y,p,tg,det=1):  # tettuccio di coppi sopra una porta o un aggetto
    falda([xc-w/2,y,p],[w,0,0],[0,.42*p,-p],tg,max(1,round(w/1.6)),1);pian([xc-w/2,y-.08,p],[w,0,0],[0,.08,0],'cemento',tg[1]*.8+.04,nu=1,nv=1);pian([xc-w/2,y-.08,0],[w,0,0],[0,0,p],'assi',col('#8a7258'),nu=1,nv=1)
    for s in(-1,1):P=np.array([[xc+s*w/2,y-.08,p],[xc+s*w/2,y-.08,0],[xc+s*w/2,y+.42*p,0]]);add(P if s>0 else P[[1,0,2]],[s,0,0],P[:,[2,1]],[[0,1,2]],tg[1]*.8+.04,'cemento')
def assi_(w,n,cw=0.,jit=.0):  # assi delle finestre: passo quasi regolare
    L=w-2*cw;return [-w/2+cw+(i+.5)*L/n+(zr(jit,-jit) if n>1 else 0) for i in range(n)]
def casal(x,z,y,w,d,ry=0.,**o):
    """casa ligure con il fronte nel piano z e il mare davanti. Restituisce quota di gronda, tetto yt(x,z) e stile.
    piani = [altezze dei piani sopra il pianterreno]; assi = posizioni o numero; terra = pianterreno (vedi pianterreno); tetto = due, capanna, pad, falda, terrazza, arretrato;
    dec = ricca, media, povera, bugne, nuda, pietra; lati = 's','d' coi fori; cima = loggia, attico, oblo"""
    g=o.get;det=g('det',2);h0=g('h0',3.6);P_=list(g('piani',[3.4,3.0,2.7]));n=len(P_);dec=g('dec') or zp(['ricca','media','media','povera','bugne']);tinta=g('tinta') or zp(TINTE_L);c=(col(tinta) if isinstance(tinta,str) else np.array(tinta))*zr(1.04,.92)
    pal=g('pal');pal=pal if pal is not None else zp([0,0,0,1,1,2,5,4,3]);st=stile(c,pal,g('verde') or zp(VERDI_L),dec,g('tel') or zp(['#efeae0','#e9e4d8','#5b3d27','#dfe5e2','#efeae0']),det=det,m='pietra' if dec=='pietra' else g('m','intonaco2'),sporco=g('sporco',1.))
    if dec=='pietra':st['c']=c=col(zp(['#c4b79e','#b8a98e','#cabfa8']))
    liv=[h0];[liv.append(liv[-1]+v) for v in P_];top=liv[-1];st['h']=top;cw=g('cant',.56 if dec in('ricca','bugne') and zb(.75) or (dec=='media' and zb(.45)) else 0.);cw=0. if dec in('nuda','pietra','povera') else cw
    nx=g('assi') or max(2,round((w-2*cw)/2.5));bx=nx if isinstance(nx,(list,tuple)) else assi_(w,nx,cw,g('jit',.0));sp_=min([b-a for a,b in zip(bx,bx[1:])]+[9.]);D=zp(DECO[dec]) if g('cor') is None else g('cor');hw=g('hw',.5 if sp_>=1.95 else sp_*.255);cima=g('cima');sal={**(g('salta') or {})}
    st['sfondo']=c;tg=g('tegole') or teg();ov=g('ov',.5);R=dict(st=st,w=w,d=d,top=top,liv=liv,bx=bx,tg=tg)
    mp=g('marca');mp=mp if mp is not None else (zp(['marca','marca','greca','onda',None]) if dec=='ricca' else zp(['marca',None,None]) if dec in('media','bugne') else None);frg=g('fregio');frg=frg if frg is not None else (zp(['girali','festoni','onda','greca','dentelli']) if dec=='ricca' else zp([None,None,'dentelli','greca']) if dec=='media' else None)
    with fr(x,y,z,ry=ry):
        ag=g('aggetto');por=g('portico');B=set();bal=g('balconi')
        if bal is None:
            bal=[]
            for f in range(n-(1 if cima else 0)):
                if zb(.34 if det>1 else .20) and P_[f]>2.6:
                    i=int(ZC.integers(len(bx)));j=min(len(bx)-1,i+(1 if zb(.3) else 0));bal.append((f,i,j,zp(['ghisa','ghisa','ringhiera','balaustra']) if dec in('ricca','bugne') else zp(['ghisa','ringhiera'])))
        for f,i,j,t in bal:B|={(f,q) for q in range(i,j+1)}
        # piani sopra il pianterreno
        for f in range(n):
            y0,hf=liv[f],P_[f];ul=f==n-1;y1=y0+hf;ya=y0
            if ul and cima=='loggia':
                loggia_(w,y0,hf,g('nl',max(2,round(w/1.9))),st,cw=cw,tipo=g('logt','balaustra'),archi=g('loga',True));continue
            if mp and det>0 and (f==0 or mp=='marca' and zb(.8)):ya=fregio(w,y0,mp if f==0 else 'marca',st)
            fz=0.
            if ul and frg and hf>2.55 and cima!='oblo':fz=(FA[frg][1]-FA[frg][0])*FA_M/512
            alt=(f==0 and hf>=3.2);at=ul and (hf<2.75 or cima=='attico');L=D[0] if f==0 else D[2] if at else D[1];F=[]
            for i,cx in enumerate(bx):
                if ag and ag['f0']<=f<=ag['f1'] and ag['x0']<cx<ag['x1']:continue
                k=L[i%len(L)];q=sal.get((f,i));q=q or ('finta' if det>0 and k is not None and zb(.045) and (f,i) not in B else 'murata' if zb(.022) and (f,i) not in B else None)
                if q=='niente':continue
                hw_=hw*(1.1 if alt and sp_>2.3 else .92 if at else 1.);pf=(f,i) in B
                if ul and cima=='oblo':r=.34;F.append(foro(cx,r,y0+hf*.52-r,y0+hf*.52+r,None,'o',i=i,q=q));continue
                if at:c0=ya+(.78 if hf>2.3 else .60);d0=min(c0+1.05,y1-fz-.42)
                else:c0=y0+(.92 if not alt else .85);d0=min(c0+(1.52 if not alt else 1.95),y1-fz-.62)
                if pf:c0=ya+.05
                F.append(foro(cx,hw_,c0,d0,k,pf=pf,i=i,q=q))
            y2=y1-fz;banda(w,ya,y2,F,st,cw=cw)
            if fz:fregio(w,y2,frg,st)
            for f_ in F:
                po=(sp_-2*f_['hw'])/2;po=min(po,w/2-abs(f_['cx'])-f_['hw'])
                if f_.get('q')=='finta':finta(f_,st);davanzale(f_,min(det,1));continue
                if f_.get('q')=='murata' and f_['f']=='r':murata(f_,st);continue
                stt='nuda' if (at and zb(.3)) or f_['f']=='o' else (g('stati') and zp(g('stati')));s=finestr(f_,st,stt or None,posto=po,fiori=False if f_.get('pf') else None)
                if det>1 and not f_.get('pf') and f_['f']=='r':
                    r=zb(.06)
                    if r and f<n-1:climatizzatore(f_['cx']+f_['hw']+.62,f_['c0']-.35)
                    elif s in('nuda','aperta') and zb(.10):zanzariera(f_)
                    elif s in('aperta','nuda','mezza') and zb(.09):panni_(f_['cx']-f_['hw']-.35,f_['cx']+f_['hw']+.35,f_['c0']-.20,.34)
                    elif s=='nuda' and zb(.25):tapparella_tenda(f_,.05,zp(['#3d6d43','#b8553c','#c9a24a','#4a6f8a']))
        for f,i,j,t in bal:
            yb=liv[f]+(.27 if mp and f==0 else .05);yb=min([yb]+[yb]);hb=(bx[j]-bx[i])/2+hw+zr(.55,.32);hb=min(hb,w/2-abs((bx[i]+bx[j])/2)-.1);balcone_((bx[i]+bx[j])/2,hb,yb,st,zr(1.05,.75),t)
        # pianterreno
        T=g('terra')
        if T is None or isinstance(T,str):
            S_=T or ''.join(zp('pfbafsf-' if det>1 else 'pffafo-') for _ in bx);S_=S_ if 'p' in S_ or por else S_[:len(S_)//2]+'p'+S_[len(S_)//2+1:];T=[]
            for i,t in enumerate(S_[:len(bx)]):
                hm=min(sp_*.42,1.2)
                if t=='-':continue
                T.append((t,bx[i],{'p':.58,'f':.42,'n':hw,'o':.3,'m':.45}.get(t,hm),{'p':min(2.75,h0-.5),'f':min(2.35,h0-.7),'n':min(2.5,h0-.6),'m':2.3}.get(t,min(2.8,h0-.55)),{'a':zb(.35)} if t in 'pb' else {}))
        base=g('base') or (zp(['bugne','bugne','bugnozoc','fascia']) if dec in('ricca','bugne') else zp(['liscio','zoccolo','zoccolo','fascia','pietra','rotto']) if dec!='pietra' else 'liscio')
        if por:
            pr=por.get('p',3.4);F=pianterreno(w,h0,[('v',cx,q,h0-por.get('su',.5),{'a':por.get('a',1)}) for cx,q in por['archi']],st,por.get('base','pietra'),cb=por.get('cb'));k_=lerp(c,G*1.5,.4)
            for f in F:spallette(f,.62,col('#c9bda6')*.9,'blocchi',False,n=10);mostra(f,col('#cfc6b4'),.22,.04,m='blocchi',base=False)
            for a,b in zip([-w/2]+[f['cx']+f['hw'] for f in F],[f['cx']-f['hw'] for f in F]+[w/2]):  # pilastri visti da dentro
                if b-a>.05:pw([b,0,-.62],[a-b,0,0],[0,h0,0],'blocchi',col('#c9bda6')*.8)
            for f in F:
                r=f['hw'];q=np.linspace(0,math.pi,9);X,Y=f['cx']+np.cos(q)*r,f['d0']-r+np.sin(q)*r;P=np.r_[np.stack([X,Y,0*X-.62],1),np.stack([X,0*X+h0,0*X-.62],1)];pez(P,[0,0,-1],uvm(P,(0,0,-1),2.4),griglia(8,1),col('#c9bda6')*.8,'blocchi')
            hv=h0-.12;pw([-w/2,hv,-pr],[w,0,0],[0,0,pr-.62],'intonaco2',k_,nu=3,nv=2);pian([-w/2,.025,0],[w,0,0],[0,0,-pr],'lastre',col('#b5ac9e')*.7,sub=2.)
            with fr(0,0,-pr):pianterreno(w,h0,por['bot'],{**st,'c':k_,'cor':k_},'zoccolo')
            for a in por.get('luci',[0]):lampada([a,hv-.6,-pr*.5],por.get('k',.95));fz_=[a,hv-.45,-pr*.5];rod([a,hv,-pr*.5],fz_,.012,n=3);tubo([[a,hv-.72,-pr*.5],[a,hv-.45,-pr*.5]],[.09,.13],LAMPA,col([1,.74,.42]),5);tubo([[a,hv-.45,-pr*.5],[a,hv-.36,-pr*.5]],[.17,.03],'ruggine',NERO*2,5)
            for cx,q,k_t in por.get('tende',()):tenda_arco(cx,q,h0-.40,k_t)
        else:pianterreno(w,h0,T,st,base,y0=-g('sotto',1.2),cb=g('cb'))
        if g('sotto_muro'):pass
        # fianchi e retro
        for s in(-1,1):
            L='sd'[s>0] in g('lati','');dd=d
            with fr(s*w/2,0,-d/2,ry=s*math.pi/2):
                y0=g('fianco0',-1.2)
                if por and L and ('s' if s<0 else 'd') in por.get('apre',''):  # il portico gira l'angolo
                    pr=por.get('p',3.4);xq=(d/2-pr/2-.05)*(1 if s<0 else -1);f=foro(xq,pr/2-.55,.02,h0-.5,None,'a');bande(d,[(0,h0,'blocchi',col('#c2b69e')*.92)],[f],st);spallette(f,.62,col('#c9bda6')*.9,'blocchi',False);y0=h0
                elif L and base in('bugne','pietra','zoccolo') and y0<0:
                    nn=max(1,round(d/3.2));T2=[(zp('ffpo'),a,.42 if q_ else .42,2.3,{}) for q_,a in enumerate(assi_(d,nn))] if g('lat_terra') is None else g('lat_terra');T2=[(t,a,.55 if t=='p' else .3 if t=='o' else q_,2.4,r) for t,a,q_,_,r in T2] if g('lat_terra') is None else T2;pianterreno(d,h0,T2,st,base,y0=y0);y0=h0
                if por and y0<h0-.1:  # la galleria passa da una casa all'altra: il muro di sotto comincia dietro
                    pr=por.get('p',3.4)
                    if d-pr>.3:
                        with fr(-pr/2*(1 if s<0 else -1)*1.,0,0):banda(d-pr,y0,h0,[],st,passo=3.4)
                    y0=h0
                if not L:banda(d,y0,top,[],st,passo=3.4 if det>1 else 5.)
                else:
                    if y0<h0-.1:bande(d,[(y0,h0,st['m'],c)],[],st)
                    nn=g('assi_l') or max(1,round(d/3.0));bl=assi_(d,nn,cw)
                    for f in range(n):
                        ya,hf=liv[f],P_[f];ul=f==n-1;at=ul and (hf<2.75 or cima=='attico' or cima=='oblo');Lk=D[0] if f==0 else D[2] if at else D[1];F=[]
                        if mp and f==0:ya=fregio(d,ya,mp,st)
                        fz=(FA[frg][1]-FA[frg][0])*FA_M/512 if ul and frg and hf>2.55 and cima not in('oblo','loggia') else 0.
                        for i,cx in enumerate(bl):
                            if zb(.10):continue
                            c0=ya+(.70 if at else .80);d0=min(c0+(1.0 if at else 1.55),liv[f+1]-fz-(.42 if at else .62));F.append(foro(cx,hw,c0,d0,Lk[i%len(Lk)]))
                        banda(d,ya,liv[f+1]-fz,F,st,cw=cw)
                        if fz:fregio(d,liv[f+1]-fz,frg,st)
                        for f_ in F:finestr(f_,{**st,'det':min(det,2 if g('lat_det') else 1)},posto=(d/nn-2*hw)/2)
        with fr(0,0,-d,ry=math.pi):banda(w,min(top-3,g('retro0',2.)),top,[],st,passo=5.)
        # cornicione
        cr=g('corn');cr=cr or ('ricco' if dec in('ricca','bugne') else zp(['guscio','guscio','filo']));tt=g('tetto') or zp(['due','due','due','pad','capanna','falda','terrazza']);R['tetto']=tt
        prof={'guscio':P_GUSCIO,'ricco':P_RICCO,'filo':P_FILO}[cr];hc=prof[-1][1];kc=st['cor'] if dec!='povera' else c*1.05
        if tt in('due','pad','falda') and det>0:ov=max(ov,prof[-1][0]+.10);modan(GIRO(w,d) if det>1 or 's' in g('lati','') or 'd' in g('lati','') else [(-w/2,-.6),(-w/2,0),(w/2,0),(w/2,-.6)],prof if det>1 else [prof[0],prof[len(prof)//2],prof[-1]],'intonaco',kc,top-hc-.02)
        elif det>0:modan(GIRO(w,d) if tt!='capanna' else [(-w/2,-d),(-w/2,0),(-w/2+.35,0)],P_FILO if tt=='capanna' else P_MARCA,'intonaco',kc,top-.20) if tt!='capanna' else None
        if cr=='ricco' and tt!='capanna' and det>1:dentelli(w,top-hc-.14,.0,kc)
        pend=g('pend',zr(.44,.36)*(1.1 if tg[0]=='ardesia' else 1.));yt=None;st2=st
        if tt=='due':yt=tetto_due(w,d,top,st,tg,pend,ov,g('sl',.10),det)
        elif tt=='pad':yt=tetto_pad(w,d,top,st,tg,pend,ov,det)
        elif tt=='falda':yt=tetto_falda(w,d,top,st,tg,g('pend',.28),ov,.10,det)
        elif tt=='capanna':
            def punta(h):
                P=np.array([[-w/2,top-.02,0],[w/2,top-.02,0],[0,top+h,0]]);r=.36;yc=top+h*.40
                if h<1.5:pez(P,[0,0,1],uvm(P),[[0,1,2]],c,st['m'],.15);return
                X=[-w/2,-r,r,w/2];q=lambda x_:top+h*(1-abs(x_)/(w/2));f=foro(0,r,yc-r,yc+r,None,'o')
                for a,b in((-w/2,-r),(r,w/2)):Q=np.array([[a,top-.02,0],[b,top-.02,0],[b,q(b),0],[a,q(a),0]]);pez(Q,[0,0,1],uvm(Q),[[0,1,2],[0,2,3]],c,st['m'],.15)
                for a,b in((top-.02,yc-r),(yc+r,None)):Q=np.array([[-r,a,0],[r,a,0],[r,b if b else q(r),0],[0,b if b else top+h,0],[-r,b if b else q(r),0]]);pez(Q,[0,0,1],uvm(Q),[[0,1,2],[0,2,3],[0,3,4]],c,st['m'],.15)
                rinfianchi(f,st,st['m'],c);spallette(f,.2,st['cor']);vetrata(-r,r,yc-r,yc+r,-.18,0,st['tel'])
            yt=tetto_capanna(w,d,top,st,tg,g('pend',.46),.35,.38,det,punta)
        elif tt in('terrazza','arretrato'):
            pt=d if tt=='terrazza' else g('pt',3.2);yt=lambda x_,z_:top;pr_=g('parap') or zp(['muro','muro','balaustra','ghisa']);pl=GIRO(w,d) if tt=='terrazza' else [(-w/2,-pt),(-w/2,0),(w/2,0),(w/2,-pt)]
            pian([-w/2,top+.02,0],[w,0,0],[0,0,-pt],zp(['mattoni','lastre']),col('#c79a7c')*.75,sub=2.6);parapetto_(pl+([(-w/2,-d)] if tt=='terrazza' else []),top,.92,pr_,c*1.02 if pr_=='muro' else None,st)
            if tt=='arretrato':
                h2=g('h2',2.8);w2=w-g('stretto',0.);s2={**st,'h':h2,'det':min(det,1) if det<2 else 2}
                with fr(g('sposta',0.),top,-pt):
                    F=[foro(cx,hw,.08 if i%2==0 else .9,2.25,None if D[2][0] is None else 0,pf=i%2==0) for i,cx in enumerate(assi_(w2,max(2,round(w2/2.6))))];banda(w2,0,h2,F,s2);[finestr(f,s2,'nuda' if f['pf'] else None,fiori=False,sill=False,posto=.6) for f in F]
                    for s in(-1,1):
                        with fr(s*w2/2,0,-(d-pt)/2,ry=s*math.pi/2):banda(d-pt,0,h2,[],s2,passo=3.)
                    with fr(0,0,-(d-pt),ry=math.pi):banda(w2,0,h2,[],s2,passo=5.)
                    modan(GIRO(w2,d-pt),P_FILO,'intonaco',kc,h2-.15);y2=zp([tetto_due,tetto_pad,tetto_falda] if d-pt>4 else [tetto_falda])(w2,d-pt,h2,st,tg,det=min(det,2))
                yt=lambda x_,z_,y2=y2,a=pt,b=g('sposta',0.),t=top:t+y2(x_-b,z_+a) if z_<-a else t
            else:
                hz=g('torrino',zp([2.4,2.5]));wt=min(2.8,w*.5);yq=torrino(zr(-1,1)*(w-wt)/2*.8,-d+1.5,wt,2.6,top+.02,hz,st,tg)
            if g('pergola',zb(.6)):pergola(-w/2+.5,w/2-.5-(0 if w<6 else zr(2.,0)),-.55,-min(pt,4.)+.5,top,2.3)
            elif zb(.7):panni_(-w/2+.5,w/2-.5,top+1.9,-min(pt,2.6)*.6);[rod([q,top,-min(pt,2.6)*.6],[q,top+2.,-min(pt,2.6)*.6],.03,'assi',col('#8a7a66'),4) for q in(-w/2+.5,w/2-.5)]
            for _ in range(int(ZC.integers(1,5)) if det>0 else 1):vaso([zr(-w/2+.5,w/2-.5),top+.02,-zr(.75,.5)],zr(1.6,1.),zb(.6))
        R['yt']=yt
        # sul tetto
        if tt in('due','pad','falda','capanna') and det>0:
            ck=g('comignoli',(1 if w<5 else 2) if det>1 else 1);bi=yt(0,-d/2)
            for i in range(ck):
                cx=zr(.34,.12)*w*(1 if (i+zr(1.))%2<1 else -1) if ck>1 else zr(-.3,.3)*w;cz=-d*(zr(.36,.22) if i==0 else zr(.80,.62));yb=yt(cx,cz)-.35;comignolo(cx,cz,yb,max(yb+1.5,min(bi+zr(1.1,.5),yb+3.)),det=det)
            if tt in('due','falda') and zb(g('abb',.42 if det>1 else .16)) and w>4.4:
                m_=zp([0,0,1])
                for a in([zr(-w*.24,w*.24)] if w<7.5 or zb(.5) else [-w*.24,w*.24]):abbaino_(a,-zr(.9,.5),yt,tg,st,m_)
            elif det>1 and tt in('due','falda') and zb(.6):lucernario(zr(-w*.3,w*.3),-d*zr(.3,.18),yt,pend)
            if det>1 or zb(.4):
                X,Z=zr(-w*.35,w*.35),-d*zr(.62,.4);yy=yt(X,Z)-.1;rod([X,yy,Z],[X,yy+2.9,Z],.028,c=col('#7d8486'),n=4)
                for q in((2.75,1.3),(2.1,1.)):rit('antenna',[X-q[1]/2,yy+q[0]-.30,Z],[q[1]*.96,0,q[1]*.28],[0,.72*q[1],0],col('#8d9496'))
            if det>1 and zb(.35):parabola(zr(-w*.35,w*.35),-.9,yt(0,-.9)+.55)
        if g('altana') and tt in('due','pad','falda'):q=g('altana');altana_(q[0],q[1],q[2],q[3],yt(q[0],q[1])+.1,st)
        if det>1:
            s=zp([-1,1]);pluviale(s*(w/2-.13),-.2,top-hc,.08,det=det)
            for f in range(1,n):
                if zb(.22):cavo([-w/2,liv[f]-.12,.03],[w/2,liv[f]-.12+zr(.25,-.25),.03],.05,.012,3)
        elif zb(.5):s=zp([-1,1]);pluviale(s*(w/2-.12),0,top-.3,.08,det=1)
        if ag:  # corpo che sporge su mensole
            wa=ag['x1']-ag['x0'];xa=(ag['x0']+ag['x1'])/2;p=ag.get('p',.9);ya,yb=liv[ag['f0']],liv[ag['f1']+1]+ag.get('su',0.);ca=c if ag.get('c') is None else col(ag['c']);s3={**st,'c':ca,'h':yb}
            with fr(xa,0,p):
                for f in range(ag['f0'],ag['f1']+1):
                    F=[foro(cx-xa,hw,liv[f]+.9,min(liv[f]+2.4,liv[f+1]-.6),D[1][0]) for cx in bx if ag['x0']<cx<ag['x1']];y1=liv[f+1] if f<ag['f1'] else yb;banda(wa,liv[f],y1,F,s3);[finestr(f_,s3) for f_ in F]
                for s in(-1,1):
                    with fr(s*wa/2,0,-p/2,ry=s*math.pi/2):banda(p,ya,yb,[],s3)
                pw([-wa/2,ya,-p],[wa,0,0],[0,0,p],'intonaco2',ca*.8);modan([(-wa/2,-p),(-wa/2,0),(wa/2,0),(wa/2,-p)],P_LASTRA,'cemento',st['cor'],ya-.04);nm=max(2,round(wa/1.1)+1)
            for i in range(nm):mensola(xa-wa/2+.15+(wa-.3)*i/(nm-1),ya-.04,p*.95,.7,.18,MARMO,det)
            if ag.get('tet',1):tettoia(xa,wa+.5,yb-.02,p+.35,tg)
            else:pian([xa-wa/2,yb,p],[wa,0,0],[0,0,-p],'lastre',MARMO*.7,nu=1,nv=1);parapetto_([(xa-wa/2,0),(xa-wa/2,p),(xa+wa/2,p),(xa+wa/2,0)],yb,.95,'ghisa',None,st)
        if g('scala'):q=g('scala');scala_est(w,liv[0]+.02,st,q.get('v',1),q.get('x0'))
        for q in g('extra',()):q(st,R)
    return R
