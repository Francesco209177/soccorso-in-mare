# ── materiali delle rocche: gira in fondo a porto_tex.py, nello stesso ambito. Tre strati: muratura antica a corsi irregolari, conci grossi, particolari (stemma, quadrante, porte, targhe)
from PIL import ImageDraw as _ID
_rgv=rng;rng=np.random.default_rng(718)  # macchie sempre uguali, qualunque cosa disegnino gli altri moduli
def _foto1(f,k,s):return np.asarray(Image.open(f'{TX}/{f}_{k}.jpg').convert('RGB').resize((s,s),Image.LANCZOS),'f4')/255
def _sfoca(a,r):  # sfocatura che si richiude sui bordi
    F=np.fft.rfft2(a,axes=(0,1));h,w=a.shape[:2];fy=np.fft.fftfreq(h)[:,None];fx=np.fft.rfftfreq(w)[None];g=np.exp(-2*(np.pi*r)**2*(fx*fx+fy*fy));return np.fft.irfft2(F*(g[...,None] if a.ndim==3 else g),s=(h,w),axes=(0,1)).astype('f4')
def _muro(f,s,sat,piano=.75,r=.16,righe=0.):  # foto -> colore neutro (media 1) senza macchie larghe, che da lontano tradirebbero la ripetizione, piu' forma e ruvidita'
    c=lin(_foto1(f,'Diffuse',s));N=_foto1(f,'nor_gl',s);A=_foto1(f,'arm',s);y=c@np.array([.2126,.7152,.0722],'f4');c=y[...,None]+(c-y[...,None])*sat;c*=.30+.70*A[...,:1];b=_sfoca(c,s*r);c=c/np.maximum(b,1e-3)**piano;c/=c.reshape(-1,3).mean(0)
    if righe:m=c.mean((1,2));m=np.convolve(np.r_[m,m,m],np.ones(9)/9,'same')[s:2*s];c/=(m[:,None,None])**righe
    y=c.mean(-1);p=_sfoca(y,s*.012);c*=(np.where(p>1.22,1.22+.30*(p-1.22),p)/p)[...,None];return c/c.reshape(-1,3).mean(0),N,A[...,1]  # le poche pietre chiarissime si spengono
def _sm(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def _mura():  # riquadro di 5 metri: tre murature vere mescolate a chiazze che seguono le pietre
    q=Q//2;T=lambda t:tuple(np.tile(x,(2,2,1) if x.ndim==3 else (2,2)) for x in t);a,b,d=T(_muro('castle_wall_slates',q,.75)),T(_muro('castle_wall_varriation',q,.42)),T(_muro('rock_wall_04',q,.45))
    lu=lambda t:_sfoca(t[0].mean(-1),2.);m=_sm(.47,.53,rum(3,4)*1.0+.10*(lu(b)-lu(a)));k=_sm(.60,.645,rum(4,4)+.06*(lu(d)-lu(a)))*.9
    c=a[0]*(1-m[...,None])+b[0]*m[...,None];c=c*(1-k[...,None])+d[0]*k[...,None];n=a[1]*(1-m[...,None])+b[1]*m[...,None];n=n*(1-k[...,None])+d[1]*k[...,None];r=a[2]*(1-m)+b[2]*m
    c*=(.93+.14*rum(5,3))[...,None];c=.5*c/c.mean();return srgb(np.clip(c,0,1)),np.stack([.5+(n[...,0]-.5)*1.25,.5+(n[...,1]-.5)*1.25,np.clip(r,.55,1)],-1)
add('mura',*_mura())
def _conci():c,n,r=_muro('sandstone_blocks_05',Q,.55,.85,.12,.7);c=.5*c/c.mean();return srgb(np.clip(c,0,1)),np.stack([.5+(n[...,0]-.5)*1.15,.5+(n[...,1]-.5)*1.15,np.clip(r,.5,1)],-1)
add('conci',*_conci())
# foglio dei particolari, 512 x 512 (coordinate in pixel, y in giu'): stemma 0,0-256,256; quadrante 256,0-448,192; asta di marea 448,0-512,256; portone borchiato 0,256-128,448; grata 128,256-192,352; pannello 192,256-256,352;
# nomi dei moli 256,256-512,320; numeri 256,320-384,384; cartello 384,320-512,384; lapide 256,192-448,256; lapide grande 128,352-256,448; oblo' 256,384-320,448; rosa dei venti 320,384-448,512; fascia rossa e bianca 0,448-256,512
def _particolari():
    K=2;W_=Q*K;im=Image.new('RGB',(W_,W_),'#8f8b84');h=Image.new('L',(W_,W_),110);r=Image.new('L',(W_,W_),215);d,e,q=_ID.Draw(im),_ID.Draw(h),_ID.Draw(r);R_=lambda x0,y0,x1,y1:(x0*K,y0*K,x1*K-1,y1*K-1)
    def testo(xy,t,s,c,k=2,al=None,an='mm'):
        d.text((xy[0]*K,xy[1]*K),t,fill=c,font=font(int(s*K),k),anchor=an)
        if al is not None:e.text((xy[0]*K,xy[1]*K),t,fill=al,font=font(int(s*K),k),anchor=an)
    # stemma: lastra di marmo, scudo con la croce, corona, grifoni stilizzati e cartiglio
    d.rectangle(R_(0,0,256,256),fill='#c9c2b2');e.rectangle(R_(0,0,256,256),fill=90);d.rectangle(R_(8,8,248,248),outline='#9c9484',width=5*K);e.rectangle(R_(8,8,248,248),outline=170,width=6*K)
    sc=[(76,66),(180,66),(180,150),(170,176),(150,196),(128,208),(106,196),(86,176),(76,150)];P=lambda l,o=0:[(x*K+o,y*K+o) for x,y in l];d.polygon(P(sc,5),fill='#8d8676');d.polygon(P(sc),fill='#e9e4d6');e.polygon(P(sc),fill=205)
    for b in((118,66,138,206),(76,116,180,136)):d.rectangle(R_(*b),fill='#a8352b');e.rectangle(R_(*b),fill=240)
    d.line(P(sc+[sc[0]]),fill='#7d7666',width=4*K);e.line(P(sc+[sc[0]]),fill=250,width=5*K)
    d.rectangle(R_(88,50,168,62),fill='#b9a36a');e.rectangle(R_(88,50,168,62),fill=230)
    for i in range(5):x=92+i*18;d.polygon(P([(x-8,50),(x,24 if i%2==0 else 32),(x+8,50)]),fill='#b9a36a');e.polygon(P([(x-8,50),(x,24 if i%2==0 else 32),(x+8,50)]),fill=225);d.ellipse(R_(x-4,20 if i%2==0 else 28,x+4,28 if i%2==0 else 36),fill='#cdb878')
    for s_ in(-1,1):
        X=lambda x:128+s_*x;G_=[(X(66),200),(X(62),150),(X(70),110),(X(64),92),(X(74),78),(X(86),84),(X(90),104),(X(104),96),(X(100),130),(X(88),150),(X(92),182),(X(104),204)];d.polygon(P(G_,3),fill='#8f8878');d.polygon(P(G_),fill='#bdb5a3');e.polygon(P(G_),fill=200);d.line(P([(X(72),150),(X(92),128),(X(100),108)]),fill='#8f8878',width=3*K);e.line(P([(X(72),150),(X(92),128),(X(100),108)]),fill=120,width=3*K)
    d.rectangle(R_(40,216,216,238),fill='#d9d2c1');e.rectangle(R_(40,216,216,238),fill=190);testo((128,227),'LIBERTAS',17,'#5b5344',2,110)
    # quadrante dell'orologio di marea
    d.rectangle(R_(256,0,448,192),fill='#b9b2a3');cx,cy=352,96
    for a,b,c in((94,'#7c7466',235),(86,'#ede7d6',160),(60,'#e3dcc8',150)):d.ellipse(R_(cx-a,cy-a,cx+a,cy+a),fill=b);e.ellipse(R_(cx-a,cy-a,cx+a,cy+a),fill=c)
    for i in range(60):
        a=i*math.pi/30;ra=78 if i%5 else 74;d.line([((cx+math.sin(a)*ra)*K,(cy-math.cos(a)*ra)*K),((cx+math.sin(a)*83)*K,(cy-math.cos(a)*83)*K)],fill='#1c2024',width=(1 if i%5 else 3)*K)
    for i,t in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')):a=i*math.pi/6;testo((cx+math.sin(a)*66,cy-math.cos(a)*66),t,14,'#1c2024')
    testo((cx,cy-30),'MAREA',10,'#7a2a22',1);testo((cx,cy+32),'ALTA  BASSA',9,'#24466e',1);d.arc(R_(cx-48,cy-48,cx+48,cy+48),200,340,fill='#24466e',width=3*K);d.arc(R_(cx-48,cy-48,cx+48,cy+48),20,160,fill='#7a2a22',width=3*K)
    # asta idrometrica
    d.rectangle(R_(448,0,512,256),fill='#ece8dc');q.rectangle(R_(448,0,512,256),fill=120)
    for i in range(25):
        y=4+i*10;d.rectangle(R_(448 if i%2 else 480,y,480 if i%2 else 512,y+10),fill='#b3271d' if (i//5)%2 else '#15181a')
    for i in range(0,25,5):y=4+i*10;d.rectangle(R_(462,y+1,502,y+23),fill='#ece8dc');testo((482,y+12),str(25-i),21,'#15181a',1)
    # portone borchiato a doghe
    d.rectangle(R_(0,256,128,448),fill='#4a3320');e.rectangle(R_(0,256,128,448),fill=150);q.rectangle(R_(0,256,128,448),fill=190)
    for i in range(9):
        x=i*14.2;c=int(52+rng.random()*26);d.rectangle(R_(x+1,256,x+13.4,448),fill=(c+16,int(c*.86),int(c*.60)));e.rectangle(R_(x-.6,256,x+.6,448),fill=20);d.rectangle(R_(x-.6,256,x+.6,448),fill='#140d08')
    for y in(276,318,360,402,434):
        d.rectangle(R_(0,y,128,y+9),fill='#2c2a28');e.rectangle(R_(0,y,128,y+9),fill=200)
        for x in range(7,128,14):d.ellipse(R_(x-3,y+1.5,x+3,y+7.5),fill='#6a645c');e.ellipse(R_(x-3,y+1.5,x+3,y+7.5),fill=255)
    d.rectangle(R_(63,256,65,448),fill='#0d0906');e.rectangle(R_(62.4,256,65.6,448),fill=0);d.ellipse(R_(74,344,88,358),outline='#8d8474',width=3*K)
    # grata di finestra sul buio
    d.rectangle(R_(128,256,192,352),fill='#a59c8a');d.rectangle(R_(136,264,184,344),fill='#0b0a09');e.rectangle(R_(136,264,184,344),fill=10)
    for x in(146,160,174):d.rectangle(R_(x-1.6,264,x+1.6,344),fill='#4a433b');e.rectangle(R_(x-1.6,264,x+1.6,344),fill=170)
    for y in(280,296,312,328):d.rectangle(R_(136,y-1.6,184,y+1.6),fill='#4a433b');e.rectangle(R_(136,y-1.6,184,y+1.6),fill=170)
    # pannello solare
    d.rectangle(R_(192,256,256,352),fill='#b9bec0');q.rectangle(R_(192,256,256,352),fill=60)
    for i in range(4):
        for j in range(6):d.rectangle(R_(195+i*15,259+j*15.2,208+i*15,272.4+j*15.2),fill=['#122447','#16294d','#0f203f'][(i+j)%3])
    # nomi dei moli, numeri, cartello, lapidi
    for i,t in enumerate(('MOLO DI PONENTE','MOLO DI LEVANTE')):y=256+i*32;d.rectangle(R_(256,y,512,y+32),fill='#e8e2d2');testo((384,y+17),t,24,'#1d3a55',2);d.rectangle(R_(258,y+2,510,y+30),outline='#1d3a55',width=K)
    for i,(t,b) in enumerate((('1','#efeae0'),('2','#efeae0'))):x=256+i*64;d.rectangle(R_(x,320,x+64,384),fill=b);testo((x+32,353),t,58,'#15181a',1)
    d.rectangle(R_(384,320,512,384),fill='#f1c232');d.rectangle(R_(387,323,509,381),outline='#15181a',width=2*K);testo((448,336),'PERICOLO',19,'#15181a',1);testo((448,353),'ONDE ANOMALE',14,'#15181a',1);testo((448,369),'NON SOSTARE',14,'#15181a',1)
    d.rectangle(R_(256,192,448,256),fill='#ddd7c9');e.rectangle(R_(256,192,448,256),fill=150);d.rectangle(R_(261,197,443,251),outline='#9c9484',width=2*K);testo((352,214),'FARO',24,'#3a3428',2,60);testo((352,238),'MDCCCLXXXIV',16,'#3a3428',2,60)
    d.rectangle(R_(128,352,256,448),fill='#d5cebe');e.rectangle(R_(128,352,256,448),fill=150);d.rectangle(R_(133,357,251,443),outline='#978f7e',width=2*K)
    for i,(t,s_) in enumerate((('AI PESCATORI',15),('CHE IL MARE',15),('NON HA RESO',15),('IL PAESE POSE',12),('MCMXXI',12))):testo((192,370+i*15.4),t,s_,'#4a4335',2,70)
    # oblo'
    d.rectangle(R_(256,384,320,448),fill='#8f8b84')
    for a,b,c in((30,'#8a6f3c',220),(23,'#5c4a28',250),(20,'#141b20',20)):d.ellipse(R_(288-a,416-a,288+a,416+a),fill=b);e.ellipse(R_(288-a,416-a,288+a,416+a),fill=c);q.ellipse(R_(288-a,416-a,288+a,416+a),fill=70)
    for i in range(8):a=i*math.pi/4;d.ellipse(R_(288+math.cos(a)*26.5-2,416+math.sin(a)*26.5-2,288+math.cos(a)*26.5+2,416+math.sin(a)*26.5+2),fill='#c9a860')
    # rosa dei venti
    d.rectangle(R_(320,384,448,512),fill='#cfc8b8');cx,cy=384,448;d.ellipse(R_(cx-58,cy-58,cx+58,cy+58),outline='#5b5344',width=3*K)
    for k,(n_,l,w,c1,c2) in enumerate(((4,34,9,'#8f8878','#b5ad9b'),(4,54,11,'#24466e','#dfd8c6'))):
        for i in range(n_):
            a=i*math.pi/2+(math.pi/4 if k==0 else 0);t=(cx+math.sin(a)*l,cy-math.cos(a)*l)
            for s_,c in((1,c1),(-1,c2)):b=(cx+math.sin(a+s_*math.pi/4)*w,cy-math.cos(a+s_*math.pi/4)*w);d.polygon(P([(cx,cy),t,b]),fill=c)
    # fascia obliqua bianca e rossa, lamiera grigia rivettata
    d.rectangle(R_(0,448,256,512),fill='#efeae0')
    for i in range(-2,10):x=i*32;d.polygon(P([(x,512),(x+16,512),(x+48,448),(x+32,448)]),fill='#b3271d')
    d.rectangle(R_(448,384,512,512),fill='#9aa0a2');e.rectangle(R_(448,384,512,512),fill=140);q.rectangle(R_(448,384,512,512),fill=110)
    for y in range(390,512,16):
        for x in(453,480,507):d.ellipse(R_(x-1.6,y-1.6,x+1.6,y+1.6),fill='#6b7072');e.ellipse(R_(x-1.6,y-1.6,x+1.6,y+1.6),fill=230)
    f=lambda i:np.asarray(i.resize((Q,Q),Image.LANCZOS),'f4')/255
    c=lin(f(im))*(.80+.40*rum(9,5))[...,None];sp=(rum(5,4)>.60)*.16;c=c*(1-sp)[...,None];H_=f(h.filter(ImageFilter.GaussianBlur(1.4*K)));n=rilievo(H_+.05*rum(40,3),4.);return srgb(np.clip(c,0,1)),np.stack([n[0],n[1],f(r)],-1)
add('particolari',*_particolari())
rng=_rgv
