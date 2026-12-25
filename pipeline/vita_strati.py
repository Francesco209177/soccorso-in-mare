"""Tre strati di materiale per la banchina: pesce sul ghiaccio (dalle tavole di pesci.webp), cartelli e manifesti disegnati qui, quattro oggetti di Poly Haven (CC0).
uso: python3 vita_strati.py pesci.webp cartella_modelli obj_vita  -> strati_c.webp, strati_n.webp (512x1536), letti da tex_vita.py"""
import sys,os,glob,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
PES,MD,OUT=sys.argv[1:4];Q=512;rg=np.random.default_rng(9)
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
FN=glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)
def font(s,k=''):
    for q in(k,'LiberationSansNarrow-Bold','LiberationSans-Bold','Bold',''):
        p=[f for f in FN if q in f]
        if p and q:return ImageFont.truetype(p[0],s)
    return ImageFont.load_default()
def rilievo(h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(dx*dx+dy*dy+1);return -dx/l*.5+.5,dy/l*.5+.5
def rum(f,o=4,q=Q):
    r=np.zeros((q,q),'f4');w=1;t=0
    for i in range(o):n=int(f*2**i);g=rg.random((n+1,n+1)).astype('f4');r+=w*np.asarray(Image.fromarray(g).resize((q,q),Image.BICUBIC));t+=w;w*=.5
    return r/t
# ── 1. quattro cassette di pesce viste dall'alto
AT=Image.open(PES).convert('RGBA');cw,ch=AT.size[0]//4,AT.size[1]//5;cel=lambda i:AT.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch))
def ghiaccio(q):
    n=900;P=rg.random((n,2))*q;t=rg.random(n);yy,xx=np.mgrid[0:q,0:q];d1=np.full((q,q),1e9);d2=d1.copy();v=np.zeros((q,q))
    for p,a in zip(P,t):
        r=26;x0,x1,y0,y1=max(0,int(p[0])-r),min(q,int(p[0])+r),max(0,int(p[1])-r),min(q,int(p[1])+r);d=np.hypot(xx[y0:y1,x0:x1]-p[0],yy[y0:y1,x0:x1]-p[1]);a1,a2=d1[y0:y1,x0:x1],d2[y0:y1,x0:x1];m=d<a1;a2[:]=np.where(m,a1,np.minimum(a2,d));a1[:]=np.where(m,d,a1);v[y0:y1,x0:x1]=np.where(m,a,v[y0:y1,x0:x1])
    e=np.clip((d2-d1)/5,0,1);h=.5+.5*v*e;a=.50+.34*v*e+.10*e;return np.stack([a*.93,a*.99,a*1.04],-1),h
def vasca(righe):
    q=256;s=2;W=q*s;c,h=ghiaccio(W);im=Image.fromarray((np.clip(c,0,1)*255).astype('u1')).convert('RGBA');hh=Image.fromarray((h*150).astype('u1'))
    for tipi,y,n,L,x0,g in righe:
        for i in range(n):
            f=cel(tipi[i%len(tipi)]);w=int(L*W);f=f.resize((w,int(w*ch/cw)),Image.LANCZOS);a=g+rg.uniform(-7,7);f=f.rotate(a,Image.BICUBIC,expand=True);X=int((x0+i*(1-2*x0+.02)/max(1,n))*W+rg.uniform(-.01,.01)*W);Y=int((y+rg.uniform(-.012,.012))*W)-f.size[1]//2;al=f.split()[3];om=Image.new('RGBA',f.size,(8,14,20,0));om.putalpha(al.filter(ImageFilter.GaussianBlur(5)).point(lambda v:int(v*.62)));im.alpha_composite(om,(max(0,X+4),max(0,Y+7)));im.alpha_composite(f,(max(0,X),max(0,Y)));hh.paste(Image.new('L',f.size,215),(max(0,X),max(0,Y)),al.filter(ImageFilter.GaussianBlur(3)))
    im=im.convert('RGB').resize((q,q),Image.LANCZOS);hh=hh.resize((q,q),Image.LANCZOS);return np.asarray(im,'f4')/255,np.asarray(hh,'f4')/255
C=[np.zeros((Q,Q,3),'f4') for _ in range(3)];N=[np.full((Q,Q,3),.5,'f4') for _ in range(3)]
VA=[vasca([([2],.09+.115*i,3,.44,-.05+.03*(i%2),0) for i in range(8)]),vasca([([7,8],.12+.19*i,2,.56,-.03+.06*(i%2),(-6,8)[i%2]) for i in range(5)]),vasca([([9,17],.14+.24*i,3,.40,-.02,24) for i in range(2)]+[([12],.60+.15*i,4,.29,-.02+.03*(i%2),-10) for i in range(3)]),vasca([([0,1],.055+.075*i,4,.32,-.06+.04*(i%2),(5,-5)[i%2]) for i in range(13)])]
for i,(c,h) in enumerate(VA):
    x,y=(i%2)*256,(i//2)*256;C[0][y:y+256,x:x+256]=c;a,b=rilievo(h,2.2);N[0][y:y+256,x:x+256]=np.stack([a,b,np.where(h>.7,.22,.30)],-1)
# ── 2. cartelli: insegne, manifesti, giornali, lavagna del menu
im=Image.new('RGB',(Q*2,Q*2),'#d8d2c2');d=ImageDraw.Draw(im)
def testo(x,y,w,h,t,f,c,k='',sp=0):
    s=f;F=font(s,k)
    while d.textlength(t,F)>w*.94 and s>6:s-=1;F=font(s,k)
    b=d.textbbox((0,0),t,F);d.text((x+(w-(b[2]-b[0]))/2-b[0],y+(h-(b[3]-b[1]))/2-b[1]),t,c,F)
R=lambda x,y,w,h,c:d.rectangle([x,y,x+w-1,y+h-1],fill=c)
R(0,0,1024,128,'#14406e');R(0,100,1024,28,'#f2c21a');testo(0,2,1024,98,'GASOLIO NAUTICO',88,'#ffffff')
R(0,128,1024,128,'#e9f1f3')
for i in range(26):R(i*40,232,20,24,'#2b7f9e')
testo(0,130,1024,100,'PESCE FRESCO DEL GIORNO',82,'#0e4c66')
R(0,256,512,128,'#1f5a37');R(8,264,496,112,'#26693f');testo(0,256,512,128,'EDICOLA',92,'#f6efd8')
R(512,256,512,128,'#f4f0e4');R(512,256,512,16,'#c5402c');R(512,368,512,16,'#c5402c');testo(512,272,512,60,'NOLEGGIO BARCHE',54,'#23405c');testo(512,326,512,42,'gite alle grotte e alla cala',34,'#c5402c','LiberationSerif-BoldItalic')
def manif(x,fondo,righe,dis):
    R(x,384,256,384,'#efe9da');R(x+8,392,240,368,fondo);dis(x+8,392);
    for y,h,t,f,c,k in righe:testo(x+12,384+y,232,h,t,f,c,k)
def pesce(x,y,w,c,e='#fff'):
    d.ellipse([x,y,x+w*.8,y+w*.36],fill=c);d.polygon([(x+w*.72,y+w*.18),(x+w,y),(x+w*.94,y+w*.18),(x+w,y+w*.36)],fill=c);d.ellipse([x+w*.10,y+w*.11,x+w*.16,y+w*.17],fill=e)
def d1(x,y):
    for i in range(5):d.arc([x+i*48-10,y+250,x+i*48+58,y+300],0,180,fill='#ffffff',width=5)
    pesce(x+30,y+130,180,'#f5b52c','#123');pesce(x+60,y+205,140,'#e9e4d4','#123')
def d2(x,y):
    d.rectangle([x,y+230,x+240,y+368],fill='#1b6f93');d.polygon([(x+120,y+90),(x+120,y+245),(x+50,y+245)],fill='#ffffff');d.polygon([(x+128,y+110),(x+128,y+245),(x+190,y+245)],fill='#e24a34');d.polygon([(x+48,y+252),(x+196,y+252),(x+170,y+276),(x+76,y+276)],fill='#20262c')
def d3(x,y):
    for i,(a,b,c) in enumerate(((60,150,'#f7d64a'),(150,130,'#f08a3c'),(110,200,'#e9e4d4'))):d.ellipse([x+a-26,y+b-30,x+a+26,y+b+30],fill=c);d.line([x+a,y+b+30,x+a,y+b+46],fill='#e9e4d4',width=3)
    d.line([x,y+92,x+240,y+110],fill='#e9e4d4',width=3)
def d4(x,y):d.polygon([(x+30,y+240),(x+120,y+120),(x+210,y+240)],fill='#f3e3b0');d.ellipse([x+70,y+140,x+170,y+240],fill='#c9352b');d.ellipse([x+92,y+162,x+148,y+218],fill='#f3e3b0')
manif(0,'#1d5f8a',[(12,60,'SAGRA DEL PESCE',50,'#ffffff',''),(66,34,'AZZURRO',44,'#f5b52c',''),(312,34,'sabato e domenica',30,'#ffffff','Italic'),(338,26,'dal tramonto, in banchina',22,'#ffffff','')],d1)
manif(256,'#cfe6ec',[(12,50,'REGATA',56,'#1b3f5a',''),(56,34,'di San Giovanni',32,'#c5402c','BoldItalic'),(300,40,'GOZZI A REMI',38,'#ffffff',''),(338,26,'partenza dal molo grande',22,'#ffffff','')],d2)
manif(512,'#4a1f4f',[(12,54,'BALLO IN PIAZZA',46,'#f7d64a',''),(286,40,'orchestra Riviera',34,'#ffffff','BoldItalic'),(330,30,'ore 21, ingresso libero',24,'#ffffff','')],d3)
manif(768,'#d9a52c',[(12,50,'IL PORTO CANTA',46,'#5a1c14',''),(56,30,'cori della costa',28,'#ffffff','BoldItalic'),(300,50,'CONCERTO',50,'#5a1c14',''),(338,26,'sulla scalinata',24,'#5a1c14','')],d4)
R(0,768,256,256,'#23282a');testo(0,772,256,44,'MENU',40,'#f4f1e6','BoldItalic')
for i,t in enumerate(('acciughe ripiene','trofie al pesto','fritto misto','polpo e patate','vino della casa')):testo(6,818+i*38,244,36,t,27,('#f4f1e6','#f1d98a','#f4f1e6','#f0b7a0','#bfe0ea')[i],'Italic')
T=('IL CORRIERE DEL MARE','GAZZETTA','LA RIVIERA','NAUTICA')
for i in range(4):
    x,y=256+(i%2)*128,768+(i//2)*128;R(x,y,128,128,'#ece8dc');testo(x+4,y+2,120,24,T[i],22,('#1a1a1a','#a8281e','#1a1a1a','#164a7a')[i],'LiberationSerif-Bold')
    R(x+6,y+30,64 if i%2 else 116,50,('#7f8c92','#5a7f6a','#8c7a60','#4c7f9c')[i])
    for j in range(5):
        for k in range(3):R(x+6+k*40,y+86+j*8,34,3,'#8a867c')
    if i%2:
        for j in range(6):R(x+76,y+32+j*8,44,3,'#8a867c')
R(512,768,256,128,'#f7f4ea');d.rectangle([516,772,763,891],outline='#b3261d',width=6);testo(512,776,256,56,'DIVIETO DI PESCA',40,'#b3261d');testo(512,828,256,32,'nello specchio del porto',26,'#23262a');testo(512,858,256,28,'Ordinanza n. 14',22,'#23262a')
R(512,896,256,64,'#f1f1ec');testo(512,896,256,64,'GE 48213',54,'#15181a');R(512,960,256,64,'#f1f1ec');testo(512,960,256,64,'SP 10764',54,'#15181a')
for i,(a,b,c) in enumerate((('ACCIUGHE','4,50','#f4d23c'),('TRIGLIE','14,00','#ffffff'),('CALAMARI','12,00','#ffffff'),('GAMBERI','18,00','#f4d23c'))):x,y=768+(i%2)*128,768+(i//2)*64;R(x,y,128,64,'#2a2f33');R(x+3,y+3,122,58,c);testo(x+4,y+4,120,26,a,24,'#15181a');testo(x+4,y+28,120,34,b,34,'#b3261d')
R(768,896,256,128,'#e8dcc0');testo(768,900,256,60,'GELATI',56,'#c23b4a');testo(768,956,256,60,'artigianali',44,'#5a2320','BoldItalic')
c=np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255;C[1][:]=c*(.90+.14*rum(5,5)[...,None]);N[1][...,2]=.62
# ── 3. quattro oggetti
def modello(n,pre,s):
    d_=f'{MD}/{n}/textures/';F=os.listdir(d_);g=lambda k:np.asarray(Image.open(d_+[x for x in F if x.startswith(pre+'_'+k)][0]).convert('RGB').resize((s,s),Image.LANCZOS),'f4')/255;A=g('arm');return srgb(lin(g('diff'))*(.3+.7*A[...,:1])),np.stack([g('nor_gl')[...,0],g('nor_gl')[...,1],A[...,1]],-1)
for i,(n,p) in enumerate((('plastic_monobloc_chair_01',)*2,('covered_car',)*2,('wooden_ladder_02',)*2,('standing_chalkboard_01','standing_chalkboard_01_frame'))):
    x,y=(i%2)*256,(i//2)*256;a,b=modello(n,p,256)
    if i==1:a=srgb(lin(a)*3.4)
    C[2][y:y+256,x:x+256]=a;N[2][y:y+256,x:x+256]=b
u8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'))
u8(np.concatenate(C)).save(OUT+'/strati_c.webp',quality=92,method=6);u8(np.concatenate(N)).save(OUT+'/strati_n.webp',quality=90,method=6);u8(np.concatenate(C,1)).save('.jpg',quality=88);print(os.path.getsize(OUT+'/strati_c.webp')//1024,os.path.getsize(OUT+'/strati_n.webp')//1024,'KB')
