"""Foglio delle immagini di bordo: carte, foto, quadranti e scritte disegnati qui (parte alta), texture degli oggetti CC0 di Poly Haven (parte bassa).
Scrive cab_c.webp (colore, 2048x4096), cab_n.webp (rilievo, 1024x2048) e cabina.json (celle in pixel: nome -> x,y,w,h).
uso: python cabina_tex.py <cartella modelli> <cartella caratteri> <cartella foto> <uscita> [anteprima]"""
import sys,os,json,math,random
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
MOD,FNT,FOT,OUT=sys.argv[1:5];QUI=os.path.dirname(os.path.abspath(__file__));W,H2,HT=2048,1792,4096
rnd=random.Random(5);C={}
def F(n,s,w=None):
    f=ImageFont.truetype(f'{FNT}/{n}.ttf',s)
    if w:
        try:f.set_variation_by_axes([w])
        except Exception:pass
    return f
BC=lambda s:F('BarlowCondensed-SemiBold',s);BR=lambda s:F('BarlowCondensed-Regular',s);BB=lambda s:F('BarlowCondensed-Bold',s);MA=lambda s,w=600:F('Caveat',s,w);PF=lambda s,w=600:F('PlayfairDisplay',s,w);PI=lambda s,w=500:F('PlayfairDisplay-Italic',s,w);MO=lambda s:F('ShareTechMono-Regular',s);LO=lambda s:F('Lobster-Regular',s)
A=Image.new('RGB',(W,HT),(90,84,74))
def cel(n,x,y,im):C[n]=[x,y,im.size[0],im.size[1]];A.paste(im,(x,y))
def rumore(w,h,s,seed):
    r=np.random.default_rng(seed);a=Image.fromarray((r.random((max(2,h//s),max(2,w//s)))*255).astype('u1')).resize((w,h),Image.BICUBIC);return np.asarray(a,'f4')/255
def carta(im,seed,forza=.10,giallo=(1,.97,.88)):  # carta invecchiata: macchie, fibre, bordi piu' scuri
    a=np.asarray(im,'f4');h,w=a.shape[:2];n=rumore(w,h,90,seed)*.6+rumore(w,h,23,seed+1)*.3+rumore(w,h,3,seed+2)*.25;y,x=np.mgrid[0:h,0:w];b=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y));e=np.exp(-b/14.)*.10
    return Image.fromarray(np.clip(a*np.array(giallo)*(1-forza*(n-.45)[...,None]*1.6-e[...,None]),0,255).astype('u1'))
def testo(d,p,t,f,c,a='mm',**k):d.text(p,t,font=f,fill=c,anchor=a,**k)
def foto(n):
    for e in('.png','.jpg'):
        if os.path.exists(f'{FOT}/{n}{e}'):return Image.open(f'{FOT}/{n}{e}').convert('RGB')
def taglia(im,w,h,r=None):  # r = riquadro 0..1
    if r:X,Y=im.size;im=im.crop((int(r[0]*X),int(r[1]*Y),int(r[2]*X),int(r[3]*Y)))
    X,Y=im.size;k=max(w/X,h/Y);im=im.resize((math.ceil(X*k),math.ceil(Y*k)),Image.LANCZOS);X,Y=im.size;return im.crop(((X-w)//2,(Y-h)//2,(X-w)//2+w,(Y-h)//2+h))
def scolora(im,k=.25,cal=(1.06,1.0,.86)):
    a=np.asarray(im,'f4');g=a.mean(2,keepdims=True);return Image.fromarray(np.clip((a*(1-k)+g*k)*np.array(cal)*.92+18,0,255).astype('u1'))

# ───── carta nautica: la costa vera del gioco, nord in alto ─────
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def costa(x):a=np.abs(x);return -46+ss(72,112,a)*(14*np.sin(x*.021+1.3)+9*np.sin(x*.047+.4)+5*np.sin(x*.11))+64*np.exp(-((x+130)/30)**2)+38*np.exp(-((x-185)/46)**2)-120*ss(200,900,a)
MOLE=[[(-77,-52),(-88,-14),(-82,20),(-60,45),(-26,57)],[(77,-52),(89,-20),(85,12),(63,38),(26,57)]];ZONE=[('Secca del Faro',123,338,38),('Banco di Fuori',-243,504,85),('Fossa del Corvo',117,771,420)]
def fondo(X,Z,w,h):
    d=np.maximum(0,Z-costa(X));n=rumore(w,h,150,11)-.5;m=rumore(w,h,60,12)-.5
    p=np.interp(d,[0,20,90,200,330,480,620,780,1200],[0,6,17,28,44,82,170,390,640])*(1+.35*n+.16*m)
    p-=30*np.exp(-(((X-123)/70)**2+((Z-338)/46)**2));p-=52*np.exp(-(((X+243)/120)**2+((Z-504)/70)**2));p+=170*np.exp(-(((X-117)/150)**2+((Z-771)/80)**2));return np.maximum(p,1.5)*(d>0),d
def nautica(w,h,x0,z0,k,titolo,sotto,grande=True,seme=3):
    X=x0+np.arange(w)[None]/k+0*np.arange(h)[:,None];Z=z0+np.arange(h)[:,None]/k+0*np.arange(w)[None];P,d=fondo(X,Z,w,h);terra=Z<costa(X)
    a=np.ones((h,w,3))*np.array([243,241,230.]);a[(P<20)&~terra]=[190,219,226];a[(P>=20)&(P<50)&~terra]=[216,232,231];a[terra]=[236,214,160]
    for q in(10,20,50,100,200,300,400):
        s=P>q;e=np.zeros_like(s);e[:,1:]|=s[:,1:]!=s[:,:-1];e[1:]|=s[1:]!=s[:-1];a[e&~terra]=[96,132,150] if q not in(50,200) else [62,100,122]
    # rilievi di terra
    t=np.maximum(0,costa(X)-Z)*(.6+.8*rumore(w,h,70,21));q=np.floor(t/26);e=np.zeros_like(terra);e[:,1:]|=q[:,1:]!=q[:,:-1];e[1:]|=q[1:]!=q[:-1];a[e&terra&(t>8)]=[196,164,104]
    im=Image.fromarray(a.astype('u1'));dr=ImageDraw.Draw(im);px=lambda X,Z:((X-x0)*k,(Z-z0)*k)
    xs=np.arange(w)/k+x0;dr.line([px(x,z) for x,z in zip(xs,costa(xs))],fill=(52,46,34),width=3)
    for m in MOLE:dr.line([px(*p) for p in m],fill=(52,46,34),width=max(3,int(4*k)))
    # paese: isolati
    for _ in range(int(150*k*k+60)):
        x=rnd.gauss(0,42);z=rnd.uniform(-60,-140);
        if abs(x)<96 and z<costa(np.array(x))-6:q=px(x,z);s=rnd.uniform(3,7)*k;dr.rectangle((q[0]-s,q[1]-s*.6,q[0]+s,q[1]+s*.6),fill=(186,146,96),outline=(120,86,50))
    # scandagli
    f=BR(15 if grande else 12);st=46 if grande else 40
    for j in range(st//2,h,st):
        for i in range(st//2,w,st):
            x=int(min(w-1,max(0,i+rnd.uniform(-13,13))));y=int(min(h-1,max(0,j+rnd.uniform(-13,13))))
            if not terra[y,x] and P[y,x]>2 and d[y,x]>10:testo(dr,(x,y),str(int(round(P[y,x]))),f,(58,64,74))
    # faro, castello, settori
    lx,lz=px(-131,-6);
    for r0,c in((62,(178,40,120)),(58,(178,40,120))):dr.arc((lx-r0,lz-r0,lx+r0,lz+r0),20,250,fill=c,width=1)
    dr.polygon([(lx+math.cos(t)*(11 if i%2==0 else 4.4),lz+math.sin(t)*(11 if i%2==0 else 4.4)) for i in range(10) for t in[i*math.pi/5-math.pi/2]],fill=(30,30,34));dr.ellipse((lx+4,lz-20,lx+15,lz-9),fill=(196,40,130))
    testo(dr,(lx-14,lz+20),'Lam. 5s 42m 18M',BC(15),(150,26,96),'rm');cx,cz=px(176,-52);dr.rectangle((cx-7,cz-7,cx+7,cz+7),outline=(40,34,30),width=2);testo(dr,(cx+13,cz-2),'Forte (rov.)',PI(16),(60,46,34),'lm')
    for n,x,z,p in ZONE:
        q=px(x,z)
        if 0<q[0]<w and 0<q[1]<h:testo(dr,q,n,PI(27 if grande else 18,600),(44,56,92))
    # rosa dei venti
    if grande:
        cx,cy,R=w*.155,h*.70,104;M=(170,44,122)
        for r in(R,R*.80,R*.58):dr.ellipse((cx-r,cy-r,cx+r,cy+r),outline=M,width=1)
        for i in range(360):
            if i%2==0:
                t=math.radians(i);l=9 if i%10==0 else 4;dr.line((cx+math.sin(t)*R,cy-math.cos(t)*R,cx+math.sin(t)*(R-l),cy-math.cos(t)*(R-l)),fill=M)
        for i in range(8):
            t=i*math.pi/4;L=R*.56 if i%2==0 else R*.36
            for s in(-1,1):dr.polygon([(cx,cy),(cx+math.sin(t)*L,cy-math.cos(t)*L),(cx+math.sin(t+s*.30)*L*.26,cy-math.cos(t+s*.30)*L*.26)],fill=M if s>0 else (250,246,238),outline=M)
        for i,n in enumerate('NESO'):t=i*math.pi/2;testo(dr,(cx+math.sin(t)*R*.70,cy-math.cos(t)*R*.70),n,PF(17,700),M)
        for i in range(0,360,30):t=math.radians(i);testo(dr,(cx+math.sin(t)*(R+11),cy-math.cos(t)*(R+11)),f'{i:03d}',BR(12),M)
    # cartiglio e cornice graduata
    q=(w*.955,h*.80) if grande else (w*.95,h*.72);l=dr.textlength(titolo,font=PF(34 if grande else 22,700));dr.rectangle((q[0]-l-16,q[1]-(26 if grande else 17),q[0]+16,q[1]+(72 if grande else 50)),fill=(246,243,232),outline=(60,56,62),width=2);testo(dr,q,titolo,PF(34 if grande else 22,700),(34,32,38),'rm');testo(dr,(q[0],q[1]+(32 if grande else 22)),sotto,PI(18 if grande else 13),(60,56,62),'rm');testo(dr,(q[0],q[1]+(56 if grande else 38)),'Scala 1:5 000   Fondali in metri',BR(16 if grande else 12),(60,56,62),'rm')
    b=20 if grande else 12;dr.rectangle((0,0,w-1,h-1),outline=(244,240,226),width=b);dr.rectangle((b,b,w-1-b,h-1-b),outline=(30,30,34),width=2);dr.rectangle((b-7,b-7,w-b+6,h-b+6),outline=(30,30,34),width=1)
    for i in range(b,w-b,24):
        if (i//24)%2:dr.rectangle((i,b-6,i+24,b-1),fill=(30,30,34));dr.rectangle((i,h-b,i+24,h-b+5),fill=(30,30,34))
    for i in range(b,h-b,24):
        if (i//24)%2:dr.rectangle((b-6,i,b-1,i+24),fill=(30,30,34));dr.rectangle((w-b,i,w-b+5,i+24),fill=(30,30,34))
    if grande:  # appunti a matita: rotte, rilevamenti, cerchi di tazza, pieghe
        L=Image.new('RGBA',(w,h));l=ImageDraw.Draw(L);g=(46,46,58,215);po=px(0,58);s1,b1,f1=(px(z[1],z[2]) for z in ZONE)
        for p,q,t in((po,s1,'160° 0,18 M'),(po,b1,'206° 0,30 M'),(s1,f1,'180°'),(b1,f1,'126°')):l.line((*p,*q),fill=g,width=2);m=((p[0]+q[0])/2+9,(p[1]+q[1])/2-9);l.text(m,t,font=MA(25),fill=g)
        for q in(po,s1,b1,f1):l.ellipse((q[0]-9,q[1]-9,q[0]+9,q[1]+9),outline=g,width=2)
        for q,t in(((s1[0]+70,s1[1]+40),'sgombri all\'alba!'),((b1[0]-150,b1[1]+52),'naselli, 85 m'),((f1[0]+60,f1[1]-44),'ASTICI (non dirlo)'),((px(-430,250)),'qui si perde la rete')):l.text(q,t,font=MA(30),fill=(30,52,120,225))
        l.ellipse((*(np.array(px(330,560))-26),*(np.array(px(330,560))+26)),outline=(190,30,30,220),width=4);l.text(px(358,530),'relitto',font=MA(28),fill=(190,30,30,225))
        for r0,al in((49,120),(46,70),(43,110)):l.ellipse((w*.80-r0,h*.40-r0,w*.80+r0,h*.40+r0),outline=(104,62,24,al),width=3)
        im.paste(L,(0,0),L);im=carta(im,seme,.12);a=np.asarray(im,'f4').copy()
        for x in(w//4,w//2,3*w//4):a[:,x-1:x+1]*=.86;a[:,x+1:x+3]*=1.05
        a[h//2-1:h//2+1]*=.86;a[h//2+1:h//2+3]*=1.05;return Image.fromarray(np.clip(a,0,255).astype('u1'))
    return carta(im,seme,.12)
cel('carta1',0,0,nautica(1152,752,-738,-130,.78,'GOLFO DEL CORVO','dal Porto alla Fossa',True,3))
cel('carta2',960,752,nautica(640,448,-300,-150,1.07,'PORTO E RADA','piano nautico',False,8))

# ───── manifesto dei pesci con le specie del gioco ─────
def manifesto():
    w,h=512,720;im=Image.new('RGB',(w,h),(222,232,228));d=ImageDraw.Draw(im);g=np.linspace(0,1,h)[:,None,None];im=Image.fromarray((np.array([206,226,228])*(1-g)+np.array([236,232,214])*g+0*np.zeros((h,w,3))).astype('u1'));d=ImageDraw.Draw(im)
    testo(d,(w/2,38),'PESCI DEL MAR LIGURE',BB(47),(22,52,82));testo(d,(w/2,71),'Cooperativa Pescatori · tavola delle specie',PI(18),(60,84,100))
    at=Image.open(QUI+'/../pesci.webp').convert('RGBA');cw=at.size[0]//4;ch=cw//2;nomi=[l.split('"')[1] for l in open(QUI+'/pesci_dati.js').read().split('[')[2:] if l.startswith('"')][:18]
    for i in range(18):
        f=at.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch));f=f.resize((150,75),Image.LANCZOS);x=14+(i%3)*164;y=92+(i//3)*102;im.paste(f,(x+6,y+4),f);testo(d,(x+81,y+88),nomi[i][0].upper()+nomi[i][1:],BC(19),(24,46,66))
    d.rectangle((6,6,w-7,h-7),outline=(22,52,82),width=3);return carta(im,31,.12)
cel('pesci',1152,0,manifesto())
# ───── calendario ─────
def calendario():
    w,h=256,384;im=Image.new('RGB',(w,h),(246,243,232));d=ImageDraw.Draw(im);im.paste(scolora(taglia(foto('q3'),w,160,(.05,.0,1,.95)),.1),(0,0));d.rectangle((0,160,w,192),fill=(168,34,26));testo(d,(w/2,176),'DICEMBRE 2026',BB(27),(250,244,230))
    for i,g in enumerate('LMMGVSD'):testo(d,(20+i*36,207),g,BC(18),(168,34,26) if i==6 else (50,50,60))
    for n in range(1,32):
        k=n;i=k%7;j=k//7;x,y=20+i*36,230+j*27  # il primo dicembre 2026 e' martedi'
        testo(d,(x,y),str(n),BC(20),(168,34,26) if i==6 or n in(8,25,26) else (40,42,52))
        if n<22:d.line((x-9,y+8,x+9,y-8),fill=(40,60,150),width=1)
    d.ellipse((20+3*36-14,230+3*27-13,20+3*36+14,230+3*27+13),outline=(190,30,30),width=2);d.text((150,360),'reti nuove!',font=MA(22),fill=(30,50,140));testo(d,(64,372),'Ferramenta del Porto',BR(13),(90,90,100));return carta(im,41,.08)
cel('calend',1664,0,calendario())
# ───── immagine votiva: Stella Maris ─────
def santo():
    w,h=512,640;im=Image.new('RGB',(w,h),(196,148,52));d=ImageDraw.Draw(im,'RGBA')
    for i in range(72):
        t=i*math.pi/36;d.polygon([(w/2,190),(w/2+math.cos(t)*700,190+math.sin(t)*700),(w/2+math.cos(t+.04)*700,190+math.sin(t+.04)*700)],fill=(255,226,140,70))
    d.ellipse((w/2-112,86,w/2+112,310),fill=(250,214,110,255),outline=(150,96,20,255),width=5);d.ellipse((w/2-98,100,w/2+98,296),outline=(170,112,30,255),width=2)
    d.polygon([(w/2-60,150),(w/2+60,150),(w/2+118,300),(w/2+170,560),(w/2-170,560),(w/2-118,300)],fill=(28,62,132,255));d.ellipse((w/2-74,116,w/2+74,290),fill=(28,62,132,255));d.polygon([(w/2-40,290),(w/2+40,290),(w/2+66,560),(w/2-66,560)],fill=(150,34,40,255))
    d.ellipse((w/2-44,148,w/2+44,264),fill=(226,178,140,255));d.pieslice((w/2-50,136,w/2+50,220),180,360,fill=(238,232,220,255))
    for s in(-1,1):d.arc((w/2+s*18-9,192,w/2+s*18+9,204),200,340,fill=(80,46,30,255),width=3)
    d.line((w/2,200,w/2-3,222),fill=(170,116,84,255),width=3);d.arc((w/2-11,226,w/2+11,240),20,160,fill=(150,60,50,255),width=3)
    for s in(-1,1):d.polygon([(w/2,430),(w/2+s*10,360),(w/2+s*30,376),(w/2+s*22,430)],fill=(226,178,140,255))
    for k in range(5):
        y=560+k*18
        d.polygon([(0,h)]+[(x,y+9*math.sin(x*.045+k*1.7)) for x in range(0,w+8,8)]+[(w,h)],fill=((30,78,110),(44,104,136),(24,66,98),(52,118,148),(20,56,84))[k]+(255,))
    q=(w/2,54);d.polygon([(q[0]+math.sin(i*math.pi/8)*(44 if i%4==0 else 24 if i%2==0 else 8),q[1]-math.cos(i*math.pi/8)*(44 if i%4==0 else 24 if i%2==0 else 8)) for i in range(16)],fill=(255,246,214,255))
    d.rectangle((0,0,w-1,h-1),outline=(120,74,20,255),width=12);testo(d,(w/2,608),'STELLA MARIS',PF(40,700),(250,236,190));return carta(im.resize((256,320),Image.LANCZOS),51,.10)
cel('santo',1664,384,santo())
# ───── foglietti ─────
for i,(c,r) in enumerate([((250,232,120),['Gasolio','400 litri','VENERDÌ']),((252,206,220),['Radio 16','sempre','accesa']),((198,232,186),['Pompa','sentina:','filtro!']),((250,246,232),['Burrasca:','rientrare','PRIMA'])]):
    im=Image.new('RGB',(128,128),c);d=ImageDraw.Draw(im)
    for k,t in enumerate(r):testo(d,(64,28+k*35),t,MA(33 if len(t)<8 else 30,700),(36,46,120) if i!=3 else (170,24,24))
    cel(f'nota{i}',1920,i*128,carta(im,60+i,.08,(1,1,.97)))
im=Image.new('RGB',(128,128),(238,236,228));d=ImageDraw.Draw(im);d.ellipse((8,8,120,120),fill=(196,34,28));d.rectangle((52,26,76,102),fill=(250,250,246));d.rectangle((26,52,102,76),fill=(250,250,246));cel('croce',1920,512,im)
im=Image.new('RGB',(128,64),(232,230,222));d=ImageDraw.Draw(im);[d.rectangle((0,y,128,y+5),fill=(30,70,140)) for y in(6,50)];testo(d,(64,32),'BUONGIORNO',BB(26),(30,70,140));cel('tazza',1920,640,im)
# ───── fotografie: il porto, la barca, il pescato ─────
FO=[('q2',(.12,.05,.95,.92)),('q3',(.0,.0,1,1)),('dp1',(.2,.05,.9,.95)),('r3',(.22,.22,.72,.95)),('u3',(.28,.22,1,.98)),('q4',(.05,.0,.95,1))]
for i,(n,r) in enumerate(FO):
    p=taglia(foto(n),304,208,r);p=scolora(p,.18+.12*(i%3),(1.07,1.0,.84) if i%2 else (1.03,1,.93)).filter(ImageFilter.UnsharpMask(1.2,60,2));im=Image.new('RGB',(320,224),(244,240,228));im.paste(p,(8,8));cel(f'foto{i}',(i%3)*320,752+(i//3)*224,im)
# ───── giornale ─────
def giornale():
    w,h=320,448;im=Image.new('RGB',(w,h),(232,227,212));d=ImageDraw.Draw(im);k=(38,36,36);testo(d,(w/2,26),'La Gazzetta del Mare',PF(31,800),k);d.line((10,48,w-10,48),fill=k,width=2);testo(d,(w/2,57),'Anno LXXIV · martedì 22 dicembre 2026 · notizie dai porti',BR(12),k);d.line((10,66,w-10,66),fill=k)
    testo(d,(12,88),'Mareggiata in arrivo',PF(30,800),k,'lm');testo(d,(12,116),'«Rientrate prima di notte»',PI(22,600),k,'lm');im.paste(scolora(taglia(foto('q2'),188,122),1,(1,1,.95)),(12,134))
    def colonna(x,y,l,r):
        for j in range(r):d.line((x,y+j*6,x+l*(1 if j%7<6 else .55)-rnd.uniform(0,6),y+j*6),fill=(98,94,90),width=2)
    colonna(210,136,98,20);colonna(12,268,88,28);colonna(112,268,88,28);testo(d,(212,272),'Naselli,',PF(22,700),k,'lm');testo(d,(212,294),'prezzi su',PF(22,700),k,'lm');colonna(212,312,96,20);return carta(im,71,.12)
cel('giorn',1600,752,giornale())
# ───── tappeto, plaid, tendina ─────
def tessuto(w,h,f,seed):  # f(x,y)->colore, con trama
    y,x=np.mgrid[0:h,0:w];a=f(x,y).astype('f4');t=.90+.10*((x+y)%2)+.06*(x%3==0)-.05*(y%4==0);return Image.fromarray(np.clip(a*t[...,None]*(.86+.28*rumore(w,h,40,seed))[...,None],0,255).astype('u1'))
def _tap(x,y):
    w,h=448,336;a=np.zeros((h,w,3));bl,cr,ro,oc=(np.array(c) for c in((30,52,92),(222,208,176),(150,36,30),(196,146,60)));a[:]=bl;b=np.minimum(np.minimum(x-18,w-19-x),np.minimum(y,h-1-y));a[(b>8)&(b<=16)]=cr;a[(b>16)&(b<=40)]=ro;m=(b>22)&(b<34)&(((x+y)//9)%2==0);a[m]=oc;a[(b>40)&(b<=47)]=cr
    u,v=np.abs(((x-w/2)/52)%2-1),np.abs(((y-h/2)/52)%2-1);r=u+v;i=b>47;a[i&(r<.55)]=ro;a[i&(r<.34)]=cr;a[i&(r<.18)]=bl;a[i&(np.abs(r-1.)<.10)]=oc;f=(x<18)|(x>w-19);a[f]=np.where(((y//3)%2==0)[...,None],cr,cr*.55)[f];return a
cel('tappeto',0,1200,tessuto(448,336,_tap,81))
def _pla(x,y):
    s=84;a=np.zeros((*x.shape,3));a[:]=(142,28,28)
    for q,c,k in((x%s,(22,60,44),.75),(y%s,(22,60,44),.75)):a=np.where(((q>18)&(q<44))[...,None],a*(1-k*.6)+np.array(c)*k*.6,a)
    for q in(x%s,y%s):a=np.where(((q>62)&(q<65))[...,None],a*.35+np.array((230,196,80))*.65,a);a=np.where(((q>29)&(q<32))[...,None],a*.4+np.array((232,228,214))*.6,a)
    return a
cel('plaid',448,1200,tessuto(336,336,_pla,82))
def _ten(x,y):
    a=np.zeros((*x.shape,3));a[:]=(236,232,220);u,v=((x//12)%2==0),((y//12)%2==0);a[u^v]=(150,176,204);a[u&v]=(58,98,150);a[(y>300)]=(58,98,150);a[(y>306)&(y<318)]=(236,232,220);return a
cel('tenda',784,1200,tessuto(256,336,_ten,83))
# ───── giornale di bordo aperto ─────
def libro():
    w,h=400,280;im=Image.new('RGB',(w,h),(240,234,214));d=ImageDraw.Draw(im)
    for s in(0,200):
        for i in range(11):d.line((s+12,46+i*21,s+188,46+i*21),fill=(150,176,196))
        for x,t in((8,'ORA'),(42,'ROTTA'),(76,'NODI'),(104,'MARE'),(146,'NOTE')):d.line((s+x,28,s+x,256),fill=(200,120,120));d.text((s+x+4,30),t,font=BC(12),fill=(120,60,60))
    testo(d,(100,16),'GIORNALE DI BORDO',BB(18),(60,56,52));testo(d,(300,16),'22 dicembre',MA(24,700),(30,46,120))
    R=[('5.40','158','7','calmo','via'),('6.15','160','6','poco','cala'),('7.20','164','4','mosso','320 kg'),('8.05','190','5','agit.','SO 6'),('8.50','206','3','grosso','2 casse'),('9.30','020','8','grosso','casa')]
    for s in(0,200):
        for i,r in enumerate(R if s==0 else R[1:5][::-1]):
            for x,t in zip((9,44,82,106,148),r):d.text((s+x,48+i*21),t,font=MA(17,600),fill=(28,44,116))
    a=np.asarray(im,'f4').copy();x=np.abs(np.arange(w)-200);a*=(1-.38*np.exp(-x/9.))[None,:,None];return carta(Image.fromarray(a.astype('u1')),91,.08)
cel('libro',1040,1200,libro())
# ───── quadranti ─────
def quadrante(tit,uni,v0,v1,n,rosso=None,s=2,sub=5,fmt=str):
    w=144*s;im=Image.new('RGB',(w,w),(16,17,18));d=ImageDraw.Draw(im);c=w/2;R=w*.46;d.ellipse((c-R,c-R,c+R,c+R),fill=(26,27,28));A0,A1=-225,45
    if rosso:d.arc((c-R*.92,c-R*.92,c+R*.92,c+R*.92),A0+(A1-A0)*rosso[0],A0+(A1-A0)*rosso[1],fill=(206,34,22),width=int(R*.10))
    for i in range(n*sub+1):
        t=math.radians(A0+(A1-A0)*i/(n*sub));b=i%sub==0;l=R*(.20 if b else .11);d.line((c+math.cos(t)*R*.93,c+math.sin(t)*R*.93,c+math.cos(t)*(R*.93-l),c+math.sin(t)*(R*.93-l)),fill=(240,238,226),width=5 if b else 2)
        if b:testo(d,(c+math.cos(t)*R*.58,c+math.sin(t)*R*.58),fmt(round(v0+(v1-v0)*i/(n*sub))),BC(int(R*.24)),(240,238,226))
    testo(d,(c,c+R*.72),tit,BC(int(R*.21)),(240,238,226));testo(d,(c,c-R*.28),uni,BR(int(R*.18)),(190,188,176));return im.resize((144,144),Image.LANCZOS)
for i,q in enumerate([('GIRI','x100/min',0,20,5,(.80,1)),('ACQUA','°C',40,120,4,(.72,1)),('OLIO','bar',0,8,4,(0,.18)),('BATTERIA','volt',20,32,4,(.0,.2)),('GASOLIO','quarti',0,4,4,(0,.14))]):cel(f'q{i}',1440+(i%4)*144,1200+(i//4)*144,quadrante(*q))
def faccia(k):
    w=432;im=Image.new('RGB',(w,w),(236,230,208));d=ImageDraw.Draw(im);c=w/2;R=w*.47;K=(34,30,28)
    if k==0:
        for i in range(60):t=i*math.pi/30;l=.12 if i%5==0 else .05;d.line((c+math.sin(t)*R*.95,c-math.cos(t)*R*.95,c+math.sin(t)*R*(.95-l),c-math.cos(t)*R*(.95-l)),fill=K,width=7 if i%5==0 else 3)
        for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):a=i*math.pi/6;testo(d,(c+math.sin(a)*R*.70,c-math.cos(a)*R*.70),t,PF(38,700),K)
        testo(d,(c,c-R*.32),'Marina',PI(28),K);testo(d,(c,c+R*.34),'GENOVA',BC(24),K)
    elif k==1:
        for i in range(51):t=math.radians(-125+250*i/50);l=.13 if i%5==0 else .06;d.line((c+math.sin(t)*R*.95,c-math.cos(t)*R*.95,c+math.sin(t)*R*(.95-l),c-math.cos(t)*R*(.95-l)),fill=K,width=5 if i%5==0 else 2)
        for i in range(6):t=math.radians(-125+50*i);testo(d,(c+math.sin(t)*R*.70,c-math.cos(t)*R*.70),str(960+20*i),BC(30),K)
        for n,g in(('TEMPESTA',-104),('PIOGGIA',-56),('VARIABILE',0),('BELLO',56),('SECCO',104)):
            t=math.radians(g);L=Image.new('L',(200,40));testo(ImageDraw.Draw(L),(100,20),n,BB(27),255);L=L.rotate(-g if abs(g)<90 else -g,expand=True,resample=Image.BICUBIC);im.paste((150,26,20) if g<-90 else K,(int(c+math.sin(t)*R*.46-L.size[0]/2),int(c-math.cos(t)*R*.46-L.size[1]/2)),L)
        testo(d,(c,c+R*.52),'BAROMETRO',BC(28),K)
    else:
        d.rectangle((0,0,w,w),fill=(14,16,18));d.ellipse((c-R,c-R,c+R,c+R),fill=(18,20,24),outline=(230,226,210),width=5);k=(238,234,216)
        for i in range(72):t=i*math.pi/36;l=.13 if i%2==0 else .07;d.line((c+math.sin(t)*R*.97,c-math.cos(t)*R*.97,c+math.sin(t)*R*(.97-l),c-math.cos(t)*R*(.97-l)),fill=k,width=5 if i%2==0 else 2)
        for i in range(12):
            t=i*math.pi/6;s={0:'N',3:'E',6:'S',9:'O'}.get(i,str(i*3));L=Image.new('L',(90,60));testo(ImageDraw.Draw(L),(45,30),s,BB(50 if i%3==0 else 30),255);L=L.rotate(-i*30,expand=True,resample=Image.BICUBIC);im.paste((230,60,40) if i==0 else k,(int(c+math.sin(t)*R*.68-L.size[0]/2),int(c-math.cos(t)*R*.68-L.size[1]/2)),L)
        for i in range(8):
            t=i*math.pi/4;L=R*.46 if i%2==0 else R*.28
            for s in(-1,1):d.polygon([(c,c),(c+math.sin(t)*L,c-math.cos(t)*L),(c+math.sin(t+s*.36)*L*.24,c-math.cos(t+s*.36)*L*.24)],fill=k if s>0 else (90,92,96))
    return im.resize((144,144),Image.LANCZOS)
for i,n in enumerate(('orol','barom','rosa')):cel(n,1584+i*144,1344,faccia(i))
# ───── targhe d'ottone, etichette, schermetti ─────
for i,n in enumerate(('MAESTRALE','TRAMONTANA','LEVANTE')):
    a=np.zeros((72,448,3),'f4');a[:]=(176,136,58);a*=(.86+.30*rumore(448,72,60,100+i)+.10*rumore(448,2,2,120+i).mean(0)[None])[...,None];im=Image.fromarray(np.clip(a,0,255).astype('u1'));d=ImageDraw.Draw(im);d.rounded_rectangle((5,5,442,66),8,outline=(70,46,14),width=3);testo(d,(225,38),n,PF(43,800),(246,214,130));testo(d,(224,37),n,PF(43,800),(46,28,8))
    for x in(18,430):d.ellipse((x-6,30,x+6,42),fill=(226,190,104),outline=(70,46,14))
    cel(f'nome{i}',i*448,1536,im)
def striscia(voci,w=1024,h=56,n=None):
    im=Image.new('RGB',(w,h),(20,21,22));d=ImageDraw.Draw(im);k=w/len(voci)
    for i,t in enumerate(voci):x=(i+.5)*k;f=BC(20);l=d.textlength(t,font=f);d.rounded_rectangle((x-l/2-6,h/2-13,x+l/2+6,h/2+13),4,fill=(228,226,214));testo(d,(x,h/2),t,f,(20,22,24))
    return im
cel('etic',0,1608,striscia(['LUCI VIA','FONDA','PESCA','COPERTA','RADAR','ECO','SENTINA','TERGI','SFORZO','VERRICELLO']));cel('interr',0,1664,striscia(['VHF 1','VHF 2','SSB','FARO','SIRENA','CARTE','NOTTE','CABINA','ALLARME','INTERFONO']))
def lcd(t,u,c,f=42):
    im=Image.new('RGB',(224,72),tuple(int(q*.10) for q in c));d=ImageDraw.Draw(im)
    for y in range(0,72,3):d.line((0,y,224,y),fill=tuple(int(q*.07) for q in c))
    testo(d,(10,40),t,MO(f),c,'lm');testo(d,(214,20),u,BC(17),tuple(int(q*.75) for q in c),'rm');testo(d,(214,54),'TX  25W',BC(15),tuple(int(q*.6) for q in c),'rm');return im
for i,(t,u,c,f) in enumerate([('16','VHF',(255,150,40),58),('72','VHF',(255,150,40),58),('2182.0','SSB',(90,235,190),44),("44°18.2N",'GPS',(120,205,255),36)]):cel(f'lcd{i}',1344+(i%3)*224,1536+(i//3)*72,lcd(t,u,c,f))
for i,c in enumerate(((60,255,110),(255,50,30),(255,176,40),(90,150,255))):
    y,x=np.mgrid[0:48,0:48];r=np.hypot(x-23.5,y-23.5)/22;a=np.clip(1.25-r*r,0,1)[...,None]*np.array(c)*1.0+np.clip(1-r*2.2,0,1)[...,None]*140;cel(f'spia{i}',1568+i*48,1608,Image.fromarray(np.clip(a,0,255).astype('u1')))
for i,(t,s,c,k) in enumerate([('CAFFÈ','miscela del porto',(96,44,22),(244,226,190)),('ZUCCHERO','semolato',(222,226,232),(28,70,132)),('GALLETTE','del marinaio',(206,160,84),(110,34,20)),('OLIO','di oliva taggiasca',(66,86,34),(240,226,160))]):
    im=Image.new('RGB',(320,56),c);d=ImageDraw.Draw(im);d.rectangle((0,0,320,4),fill=k);d.rectangle((0,51,320,56),fill=k)
    for x in(80,240):testo(d,(x,24),t,LO(29),k);testo(d,(x,44),s,BR(12),k)
    cel(f'latta{i}',1024+(i%2)*0,1608+i*46 if False else 1608+i*56 if i<3 else 1720+0,im) if i<2 else cel(f'latta{i}',1344+(i-2)*320,1720,im)
y,x=np.mgrid[0:112,0:112];g=np.full((112,112,3),(30,31,32),'f4');q=((x%9-4)**2+(y%9-4)**2<6)&(np.hypot(x-55.5,y-55.5)<50);g[q]=(6,6,6);g[(np.hypot(x-55.5,y-55.5)>50)&(np.hypot(x-55.5,y-55.5)<54)]=(70,72,74);cel('griglia',1760,1608,Image.fromarray(g.astype('u1')))
im=Image.new('RGB',(112,112),(236,196,24));d=ImageDraw.Draw(im);d.polygon([(56,8),(106,98),(6,98)],outline=(20,20,20),width=7);d.polygon([(62,30),(42,62),(56,62),(48,90),(74,54),(58,54),(68,30)],fill=(20,20,20));cel('avviso',1872,1608,im)
def bandiere():
    w,h=1024,64;im=Image.new('RGB',(w,h),(238,236,226));d=ImageDraw.Draw(im);R,B,G,K,Wi=(186,30,26),(28,64,140),(232,190,30),(20,20,22),(238,236,226)
    P=[lambda x:(d.rectangle((x,0,x+63,64),fill=B),d.rectangle((x+16,16,x+48,48),fill=Wi)),lambda x:(d.rectangle((x,0,x+63,64),fill=Wi),d.line((x,0,x+63,64),fill=R,width=15),d.line((x+63,0,x,64),fill=R,width=15)),lambda x:(d.rectangle((x,0,x+31,64),fill=G),d.rectangle((x+32,0,x+63,64),fill=B)),lambda x:(d.rectangle((x,0,x+63,64),fill=R),d.polygon([(x+32,6),(x+58,32),(x+32,58),(x+6,32)],fill=Wi)),
       lambda x:(d.rectangle((x,0,x+63,64),fill=G),d.ellipse((x+17,17,x+47,47),fill=K)),lambda x:(d.rectangle((x,0,x+31,31),fill=B),d.rectangle((x+32,0,x+63,31),fill=Wi),d.rectangle((x,32,x+31,64),fill=Wi),d.rectangle((x+32,32,x+63,64),fill=B)),lambda x:(d.rectangle((x,0,x+63,21),fill=B),d.rectangle((x,22,x+63,42),fill=Wi),d.rectangle((x,43,x+63,64),fill=R)),lambda x:(d.rectangle((x,0,x+63,64),fill=Wi),d.rectangle((x+24,0,x+40,64),fill=B),d.rectangle((x,24,x+63,40),fill=B))]
    for i in range(16):P[(i*3+i//8)%8](i*64)
    return im
cel('bandiere',0,1726,bandiere())

# ───── texture degli oggetti ─────
G5=['life_jacket','lifebuoy','old_tyre','Barrel_02','vintage_radio_transceiver','boombox','book_encyclopedia_set_01:book_encyclopedia_set_01_cover','rubber_boots:rubber_boots_dirty','throw_pillows_01','postcard_set_01']
G2=['fishermans_hat','garden_gloves_01','modified_thermos','portable_searchlight','fish_knife','seadogs_compass','vintage_binocular','pot_enamel_01','korean_fire_extinguisher_01:korean_fire_extinguisher_01_body','long_life_food','plastic_jerrycan','potted_plant_04','rubber_duck_toy','signal_flashlight','small_lpg_tank','stationery_supplies','wooden_stool_01','yellow_onion','lemon','bananas:Material.008','clipboard','garden_hose_wall_mounted_01','bronze_whale_statue','medical_box','metal_toolbox','wicker_basket_01','power_box_01','round_spectacles','book_encyclopedia_set_01:book_encyclopedia_set_01_paper','cassette_player:cassette_player_body','wooden_bucket_01','korean_fire_extinguisher_01:korean_fire_extinguisher_01_paper']
NA=Image.new('RGB',(W//2,HT//2),(128,128,150))   # rosso e verde: normale; blu: ruvidezza
def trova(n,f):
    for r in(f'{MOD}/{n}/textures/{f}',f'{MOD}/{n}/{f}'):
        if os.path.exists(r):return r
def ogg(e,x,y,s):
    n,m=(e.split(':')+[None])[:2];J=json.load(open(f'{MOD}/../../mob/{n}.json'));im=dict((a,b) for a,b in J)[m] if m else J[0][1];k=(m or n);p=trova(n,im['c']);a=Image.open(p).convert('RGB').resize((s,s),Image.LANCZOS);cel(k,x,y,a);h=s//2
    b=np.asarray(Image.open(trova(n,im['n'])).convert('RGB').resize((h,h),Image.LANCZOS)).copy() if 'n' in im else np.full((h,h,3),128,'u1')
    r=np.asarray(Image.open(trova(n,im['a'])).convert('RGB').resize((h,h),Image.LANCZOS))[...,1] if 'a' in im else np.full((h,h),150,'u1');b[...,2]=r;NA.paste(Image.fromarray(b),(x//2,y//2))
for i,e in enumerate(G5):ogg(e,(i%4)*512,H2+(i//4)*512,512)
# i pezzi da 256 riempiono il resto: due celle grandi libere nella terza riga, poi le righe sotto
P2=[(1024+(i%4)*256,H2+1024+(i//4)*256) for i in range(8)]+[((i%8)*256,H2+1536+(i//8)*256) for i in range(24)]
for e,(x,y) in zip(G2,P2):ogg(e,x,y,256)
print('oggetti',len(G5)+len(G2),'posti',len(G5)+len(P2),'fondo',max(c[1]+c[3] for c in C.values()))
json.dump(dict(w=W,h=HT,c=C),open(QUI+'/cabina.json','w'),separators=(',',':'))
A.save(OUT+'/cab_c.webp',quality=84,method=5);NA.save(OUT+'/cab_n.webp',quality=80,method=5);print('KB',os.path.getsize(OUT+'/cab_c.webp')//1024,os.path.getsize(OUT+'/cab_n.webp')//1024)
if len(sys.argv)>5:A.crop((0,0,W,H2)).save(sys.argv[5]+'_alto.jpg',quality=88);A.crop((0,H2,W,HT)).resize((1024,1152)).save(sys.argv[5]+'_basso.jpg',quality=80)
