"""Foglio dei materiali di Skarvoy (512, 6 colonne): legno dipinto, neve, granito, stoccafisso... Parte dalle funzioni e dagli strati di porto_tex.py; restano ai loro numeri gli strati che lo shader chiama per indice.
uso: python3 tex_nord.py <materiali t> <modelli m> <cartella di lavoro> <cartella del gioco>. Scrive mat_nord_c.webp, mat_nord_n.webp, monti_nord.webp (da carta.rgb di nord_monti.mjs) e src/strati_nord.json."""
import sys,os,json,tempfile,pickle
import numpy as np
TX,MD,LAV,GIOCO=sys.argv[1:5];QUI=os.path.dirname(os.path.abspath(__file__));_t=tempfile.mkdtemp();sys.argv=[sys.argv[0],TX,MD,_t];__file__=QUI+'/porto_tex.py'
exec(compile(open(QUI+'/porto_tex.py').read(),'porto_tex.py','exec'),globals())
VEC=dict(L=L,NOMI=dict(NOMI),OGG=dict(OGG));V_=lambda n:VEC['L'][VEC['NOMI'][n]]
L=[];NOMI={};OGG={};rng=np.random.default_rng(12)
def tieni(n,da=None):add(n,*V_(da or n))
def tmp(f,*a,**k):  # fotografia senza metterla nel foglio
    global L,NOMI
    q=(L,NOMI);L=[];NOMI={};foto('x',f,*a,**k);r=L[0];L,NOMI=q;return r
def neutra(c,sat):l=lin(c);y=(l@np.array([.2126,.7152,.0722]))[...,None];return y+(l-y)*sat
def norm3(n):x=n[...,:2]*2-1;return x
def fondi(a,b,m):m=m[...,None];return a*(1-m)+b*m
lum=lambda c:lin(c)@np.array([.2126,.7152,.0722])
# 0-2 superfici lisce
tieni('intonaco');tieni('intonaco2');tieni('scrostato')
# 3-5 case: tavole verticali dipinte, vecchie, doghe orizzontali
foto('doghe','white_planks_clean',1,.5,1,1.5)
foto('doghe_v','distressed_painted_planks',.72,.46,.8,1.4)
def listelli():
    c,n=tmp('green_rough_planks',1,.5,1,1.3);y=lum(c);y=y/y.mean();y=np.clip(y,.42,1.14)*.55+.48;return srgb(np.stack([.5*y]*3,-1)),n
add('listelli',*listelli())
foto('ardesia','grey_roof_tiles_02',.75,.30,.6,1.3);tieni('pietra')
foto('blocchi','rustic_stone_wall',.85,.36,.4,1.2);foto('cemento','gravel_concrete_03',.75,.45,.5,1.2);foto('lamiera','corrugated_iron_03',.9,.46,.5,1.6);foto('lamiera_r','worn_corrugated_iron',.45,.40,.8,1.4)
# 12 granito, 13 parete lontana: il verde della fotografia diventa il posto della neve (terzo canale)
def granito():
    a,na=tmp('dark_rock_02',.92,.42,.5,1.35);b,nb=tmp('rock_boulder_dry',.80,.42,.5,1.0);y=lum(a)/.42;z=lum(b)/.42;c=lin(b)*(.35+.65*np.clip(y,.3,1.7))[...,None];n=np.stack([.5+(na[...,0]-.5)+(nb[...,0]-.5)*.55,.5+(na[...,1]-.5)+(nb[...,1]-.5)*.55,np.clip(nb[...,2]*1.05,.5,.95)],-1);return srgb(c*.42/c.mean()),n
add('roccia',*granito())
def monte():
    c=lin(img(f'{TX}/aerial_rocks_02_Diffuse.jpg'));N=img(f'{TX}/aerial_rocks_02_nor_gl.jpg');g=np.clip((c[...,1]*2-c[...,0]-c[...,2]*1.1)*9-.10,0,1);g=np.asarray(Image.fromarray((g*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.6)),'f4')/255
    y=c@np.array([.2126,.7152,.0722]);r=y*(1-g)+.55*y.mean()*g;r=np.clip(r/r.mean(),.25,2.2);al=.42*r[...,None]*np.array([1.03,1.,.96]);return srgb(al),np.stack([.5+(N[...,0]-.5)*1.3,.5+(N[...,1]-.5)*1.3,g],-1)
add('monte',*monte())
foto('terra','snow_03',.4,.55,.7,1.2)
foto('prato','withered_grass',.2,.42,.9,1.);foto('sottobosco','sparse_grass',.35,.36,.8,1.2)
foto('assi','wood_planks_grey',.55,.42,.7,1.4);tieni('ruggine')
def legna():  # testate della catasta
    im=Image.new('RGB',(1024,1024),(40,30,22));h=Image.new('L',(1024,1024),0);d=ImageDraw.Draw(im);e=ImageDraw.Draw(h);P=[]
    for t in range(9000):
        r=float(rng.uniform(24,58))*(1 if t<1500 else .62 if t<4000 else .36);x,y=rng.uniform(0,1024,2)
        if any((min(abs(x-a),1024-abs(x-a)))**2+(min(abs(y-b),1024-abs(y-b)))**2<(r+q)**2*.94 for a,b,q in P):continue
        P.append((x,y,r));k=rng.uniform(.75,1.15);sp=rng.random()<.45;a0=rng.uniform(0,360)
        for ox in(-1024,0,1024):
            for oy in(-1024,0,1024):
                X,Y=x+ox,y+oy
                if X<-60 or Y<-60 or X>1084 or Y>1084:continue
                b=(X-r,Y-r,X+r,Y+r);f=(lambda *q:tuple(int(v*k) for v in q));bark=f(74,58,44);col_=f(206,168,118)
                if sp:d.pieslice(b,a0,a0+200,fill=bark);d.pieslice((X-r+5,Y-r+5,X+r-5,Y+r-5),a0+3,a0+197,fill=col_);e.pieslice(b,a0,a0+200,fill=200)
                else:
                    d.ellipse(b,fill=bark);d.ellipse((X-r+5,Y-r+5,X+r-5,Y+r-5),fill=col_);e.ellipse(b,fill=205)
                    for q in np.arange(r-10,3,-6):d.ellipse((X-q,Y-q,X+q,Y+q),outline=f(176,134,88))
                for _ in range(2):a=rng.uniform(0,6.28);d.line((X,Y,X+np.cos(a)*r*.7,Y+np.sin(a)*r*.7),fill=f(120,86,54),width=2)
    c=lin(np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255);H=np.asarray(h.resize((Q,Q),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5)),'f4')/255;n=rilievo(H+.12*rum(40,3),5.);return srgb(c*(.7+.5*rum(9,4))[...,None]*1.5),np.stack([n[0],n[1],.85+0*xx],-1)
add('legna',*legna())
def porta_n():  # porta di tavole con specchio di vetro finto, cerniere lunghe e chiavistello
    c,n=V_('portone');a=lum(tmp('white_planks_clean',1,.5)[0]);a=a[:, (np.arange(Q)*.42).astype(int)%Q];h=.7+.3*np.clip(a/a.mean(),.4,1.1);al=.5*np.clip(a/a.mean(),.55,1.15)
    for y0 in(.12,.80):
        m=(np.abs(yy-y0)<.045)&(xx>.04)&(xx<.96);al=np.where(m,.47,al);h=np.where(m,1.05,h);e=(np.abs(np.abs(yy-y0)-.045)<.006)&(xx>.04)&(xx<.96);al=np.where(e,.24,al)
    d=np.abs((yy-.12)/(.68)*.9+.05-xx)*.7;m=(d<.035)&(yy>.165)&(yy<.755);al=np.where(m,.47,al);h=np.where(m,1.02,h);al=np.where((np.abs(d-.035)<.006)&(yy>.165)&(yy<.755),.25,al)
    m=(np.hypot(xx-.88,(yy-.52)*1.9)<.022);al=np.where(m,.05,al);al=np.where((np.minimum(xx,1-xx)<.02)|(yy<.012),.16,al);al=al*(.85+.3*rum(6,5));return tinto(al,h,5.,.78+.1*rum(8))
add('portone',*porta_n());tieni('serranda');tieni('ringhiera')
SIGN=[('GUARDIA COSTIERA','#f2f2ec','#17325a',1),('STOCCAFISSO DI SKARVØY','#7c1f18','#f2ead6',1),('Locanda del Merluzzo','#1d2a30','#e9c77a',0),('BOTTEGA DEL PORTO','#26493c','#f4ecd6',2),('SCUOLA','#f0ece0','#3a2a20',2),('RIMESSA BARCHE','#e9e4d6','#7c1f18',1),('FALEGNAMERIA','#3a2c20','#ecdcb4',1),('CAPITANERIA','#17325a','#f2f2ec',2),('MERLUZZO FRESCO','#f2f2ec','#7c1f18',1),('Camere sul mare','#8a2a20','#f6eedc',0)]
add('insegne',*(lambda a:(a[0],a[1]*[1,1,0]+[0,0,.8]))(insegne()));tieni('rete');tieni('tessuto');pieno('lampione','street_lamp_01','street_lamp_01')
def neve(f,forza,r=None):
    c,n=tmp(f,.9,.80,1.,forza);y=lum(c);y=y/y.mean();c=.80*(1+(np.clip(y,.72,1.10)-1)*.55)[...,None]*np.array([.985,1.,1.02]);return srgb(c),np.stack([n[...,0],n[...,1],np.clip(n[...,2],.55,.9)],-1)
add('neve',*neve('snow_02',1.5))
def copia(tag,da):OGG[tag]=[len(L)-1,*VEC['OGG'][da][1:]]
tieni('q_masso1');[copia(t,t) for t in('masso1','masso2','masso3','masso5')]
tieni('q_lampada');[copia(t,t) for t in('lampada','salvagente','fusto1','fusto2')]
tieni('q_barile');[copia(t,t) for t in('barile','cassetta','cassone','gomma')]
tieni('q_cassa1');[copia(t,t) for t in('cassa1','cassa2','panchina','sedia')]
tieni('q_tavolo');[copia(t,t) for t in('tavolo','fioriera','carrello','bidone')]
quattro([('botte','wine_barrel_01','wine_barrel_01'),('secchio','wooden_bucket_02','wooden_bucket_02'),('ascia','wooden_axe','wooden_axe'),('lanternal','wooden_lantern_01','wooden_lantern_01')])
def scoglio_(n,da):  # le falesie diventano granito: grigio, con licheni scuri
    c,m=V_(da);l=neutra(c,.28);return srgb(l*.40/l.mean()),m
for q in'12':add('falesia'+q,*scoglio_('f','falesia'+q))
add('falesiaN',*(lambda a:(srgb(neutra(a[0],.32)*1.0),a[1]))(modello('namaqualand_cliff_01','namaqualand_cliff_01',Q,.5,1.2)))
def ritagli():  # strisce che si ripetono in largo: stoccafisso appeso, ghiaccioli, erba secca, rete. Terzo canale: sagoma
    S=1024;im=Image.new('RGB',(S,S),(120,96,62));m=Image.new('L',(S,S),0);d=ImageDraw.Draw(im);e=ImageDraw.Draw(m);n=19
    for i in range(n*2):  # pesci senza testa legati a coppie per la coda
        x=(i+.5)*S/(n*2)+rng.uniform(-3,3);l=rng.uniform(300,372);w=rng.uniform(19,26);k=rng.uniform(.62,1.08);c=lambda *q:tuple(int(min(255,v*k)) for v in q);y0=6+rng.uniform(0,8);b=rng.uniform(-9,9)
        for ox in(-S,0,S):
            X=x+ox;L_=[(X-9,y0),(X+9,y0),(X+5,y0+26),(X+w*.42,y0+l*.30),(X+w*.55+b*.3,y0+l*.62),(X+w*.40+b,y0+l*.93),(X+b,y0+l),(X-w*.46+b,y0+l*.95),(X-w*.62+b*.3,y0+l*.66),(X-w*.40,y0+l*.30),(X-5,y0+26)];d.polygon(L_,fill=c(150,128,96));e.polygon(L_,fill=255)
            d.polygon([(X-3,y0+20),(X+4,y0+24),(X+w*.20+b*.3,y0+l*.6),(X+b,y0+l*.97),(X-w*.20+b*.3,y0+l*.62)],fill=c(186,164,128));d.line([(X-w*.40,y0+l*.30),(X-w*.60+b*.3,y0+l*.66),(X-w*.40+b,y0+l*.94)],fill=c(74,60,44),width=6);d.line([(X,y0+24),(X+b*.3,y0+l*.6),(X+b,y0+l*.95)],fill=c(150,116,72),width=2)
            for q in range(5):Y=y0+l*(.3+.13*q);d.line([(X-w*.4,Y),(X+w*.35,Y+rng.uniform(-9,9))],fill=c(150,120,78),width=2)
        d.rectangle((x-12,0,x+12,9),fill=(92,82,66));e.rectangle((x-12,0,x+12,9),fill=255)
    y0=400;d.rectangle((0,y0,S,y0+170),fill=(214,228,236));e.rectangle((0,y0,S,y0+9),fill=255);x=0.
    while x<S:
        w=rng.uniform(5,13);l=rng.uniform(.12,1)**1.6*150
        for ox in(-S,0,S):e.polygon([(x+ox-w,y0),(x+ox+w,y0),(x+ox+w*.3,y0+l*.7),(x+ox,y0+l),(x+ox-w*.35,y0+l*.65)],fill=255)
        x+=rng.uniform(9,26)
    y0=590;y1=800;d.rectangle((0,y0-6,S,y1+4),fill=(150,122,74))
    for i in range(520):
        x=rng.uniform(0,S);l=rng.uniform(40,195);a=rng.normal(0,.28);k=rng.uniform(.6,1.25);c=tuple(int(v*k) for v in(156,124,74));P=[(x+np.sin(a*t)*l*t,y1-l*t*np.cos(a*t*.6)) for t in np.linspace(0,1,6)]
        for ox in(-S,0,S):Q_=[(p[0]+ox,p[1]) for p in P];d.line(Q_,fill=c,width=6);e.line(Q_,fill=255,width=4)
    y0=812;d.rectangle((0,y0,S,S),fill=(96,120,104));g=26.947
    for i in range(int(S/g)+1):
        for s in(-1,1):
            for ox in(-S,0,S):x=i*g+ox;e.line([(x,y0),(x+s*(S-y0),S)],fill=255,width=5)
    e.rectangle((0,y0-0,S,y0+10),fill=255)
    a=np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255;A=np.asarray(m.resize((Q,Q),Image.LANCZOS),'f4')/255;return srgb(lin(a)*(.8+.4*rum(30,3))[...,None]),np.stack([.5+0*A,.5+0*A,A],-1)
add('ritagli',*ritagli());tieni('pesce_ghiaccio')
def zolle():  # tetto d'erba: ciuffi secchi e neve fra i ciuffi
    c,n=tmp('withered_grass',.2,.40,.95,1.3);s,ns=neve('snow_03',1.3);k=np.clip((rum(5,5)-.47)*7,0,1);return fondi(c,s,k),fondi(n,ns,k)
add('zolle',*zolle())
def ghiaccio():
    c,n=tmp('snow_01',.9,.6,1.,1.8);y=lum(c);y=y/y.mean();v=rum(24,4,.10);t=np.clip(y*.7+v*.6,.3,1.35);c=np.stack([.46*t,.62*t,.72*t],-1);h=rilievo(v,3.);return srgb(np.clip(c,0,.86)),np.stack([np.clip(n[...,0]+(h[0]-.5)*1.2,0,1),np.clip(n[...,1]+(h[1]-.5)*.5,0,1),.22+.3*rum(12,4)],-1)
add('ghiaccio',*ghiaccio())
def pesta():  # neve battuta: orme, solchi di slitta, sporco
    c,n=neve('snow_02',1.2);h=.6*np.ones((Q,Q),'f4');im=Image.new('L',(1024,1024),150);d=ImageDraw.Draw(im)
    def orma(x,y,a,s=1.):
        for ox in(-1024,0,1024):
            for oy in(-1024,0,1024):
                for l,w,o in((36,17,0),(20,15,-42)):
                    q=Image.new('L',(150,150),0);e=ImageDraw.Draw(q);e.ellipse((75-w,75-l+o*.5,75+w,75+l+o*.5),fill=150);q=q.rotate(a);X,Y=int(x+ox-75),int(y+oy-75)
                    if -150<X<1024 and -150<Y<1024:im.paste(70,(X,Y),q)
    for k in range(6):
        x,y=rng.uniform(0,1024,2);a=rng.uniform(0,360);t=np.radians(a)
        for i in range(12):s=1 if i%2 else -1;orma((x+np.sin(t)*i*88+np.cos(t)*s*24)%1024,(y+np.cos(t)*i*88-np.sin(t)*s*24)%1024,a+rng.uniform(-9,9))
    H=np.asarray(im.filter(ImageFilter.GaussianBlur(5)).resize((Q,Q),Image.LANCZOS),'f4')/255;H=H+.10*rum(16,5);r=rilievo(H,9.);al=lin(c)*(.60+.62*np.clip(H,0,.75))[...,None];sp=np.clip((rum(6,6)-.5)*3.2,0,1)*.45;al=al*(1-sp[...,None]*np.array([.42,.46,.52]));return srgb(al),np.stack([np.clip(n[...,0]*.5+r[0]*.5+(r[0]-.5)*.5,0,1),np.clip(n[...,1]*.5+r[1]*.5+(r[1]-.5)*.5,0,1),.55+.3*rum(8)],-1)
add('pesta',*pesta())
def piatta(nome,r=46,k=.9):  # toglie le macchie larghe della fotografia: ripetuta su un ponte lungo farebbe la scacchiera
    c,m=L[NOMI[nome]];l=lin(c);y=l@np.array([.2126,.7152,.0722]);f=np.fft.rfft2(y);fy=np.fft.fftfreq(Q)[:,None]*Q;fx=np.fft.rfftfreq(Q)[None]*Q;b=np.fft.irfft2(f*np.exp(-(fx*fx+fy*fy)/(2*(Q/(2*np.pi*r))**2)),(Q,Q));L[NOMI[nome]]=(srgb(np.clip(l/(1+k*(b/y.mean()-1))[...,None],0,1)),m)
for n_ in('assi','cemento','pesta','neve','doghe','listelli','doghe_v'):piatta(n_)
n=len(L);co=6;ri=-(-n//co);C=np.zeros((ri*Q,co*Q,3),'f4');N=np.zeros((ri*Q,co*Q,3),'f4')
for i,(c,x) in enumerate(L):y0,x0=(i//co)*Q,(i%co)*Q;C[y0:y0+Q,x0:x0+Q]=c;N[y0:y0+Q,x0:x0+Q]=x
u8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));u8(C).save(f'{GIOCO}/mat_nord_c.webp',quality=66,method=6);u8(N).save(f'{GIOCO}/mat_nord_n.webp',quality=62,method=6)
T=np.fromfile(LAV+'/carta.rgb','u1').reshape(2048,2048,3);Image.fromarray(T).save(f'{GIOCO}/monti_nord.webp',quality=70,method=6)
json.dump({'n':n,'co':co,'strati':NOMI,'ogg':OGG},open(QUI+'/strati_nord.json','w'));u8(C).resize((co*256,ri*256)).save(f'{LAV}/_c.jpg',quality=85);u8(N).resize((co*256,ri*256)).save(f'{LAV}/_n.jpg',quality=85)
print(n,'strati',NOMI);print({f:os.path.getsize(f'{GIOCO}/{f}')//1024 for f in('mat_nord_c.webp','mat_nord_n.webp','monti_nord.webp')},'KB',{k:round(float(lin(L[v][0]).mean()),2) for k,v in NOMI.items()})
