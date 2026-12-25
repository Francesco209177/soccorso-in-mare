"""Materiali del porto: due atlanti di riquadri 512 (colore; forma xy + ruvidita') presi da fotografie CC0 (Poly Haven) o disegnati qui.
uso: python3 porto_tex.py <materiali t> <modelli m> <uscita>. Scrive mat_c.webp, mat_n.webp e strati.json (nome -> strato)"""
import sys,json,os,glob,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
TX,MD,OUT=sys.argv[1:4];Q=512;rng=np.random.default_rng(5)
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
def img(p,s=Q,m='RGB'):return np.asarray(Image.open(p).convert(m).resize((s,s),Image.LANCZOS),'f4')/255
L=[];NOMI={}
def add(n,c,nx):NOMI[n]=len(L);L.append((np.clip(c,0,1),np.clip(nx,0,1)))
def foto(n,f,neutro=0.,media=None,sat=1.,forza=1.,ruv=None,crop=1.):
    def g(k):
        im=Image.open(f'{TX}/{f}_{k}.jpg').convert('RGB')
        if crop<1:w=int(im.size[0]*crop);im=im.crop((0,0,w,w))
        return np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255
    c=lin(g('Diffuse'));m=c.reshape(-1,3).mean(0);y=c@[.2126,.7152,.0722]
    if neutro:c=c*(1-neutro)+neutro*(c/m*m.mean())
    if sat!=1:y=c@np.array([.2126,.7152,.0722]);c=y[...,None]+(c-y[...,None])*sat
    if media:c=c*(media/c.mean())
    N=g('nor_gl');ar=g('arm') if os.path.exists(f'{TX}/{f}_arm.jpg') else np.stack([g('AO')[...,0],g('Rough')[...,0],0*y],-1);ao=ar[...,0:1];c=c*(.35+.65*ao);r=ar[...,1] if ruv is None else np.full((Q,Q),ruv,'f4');add(n,srgb(c),np.stack([.5+(N[...,0]-.5)*forza,.5+(N[...,1]-.5)*forza,r],-1))
def rilievo(h,k):  # altezza (0..1) -> forma, tangente ripetibile
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;l=np.sqrt(dx*dx+dy*dy+1);return -dx/l*.5+.5,dy/l*.5+.5
def rum(f,o=4,a=1):
    r=np.zeros((Q,Q),'f4');w=1;t=0
    for i in range(o):
        n=int(f*2**i);g=rng.random((n,max(1,int(n*a)))).astype('f4');g=np.pad(g,((0,1),(0,1)),'wrap');r+=w*np.asarray(Image.fromarray(g).resize((Q,Q),Image.BICUBIC,box=(0,0,g.shape[1]-1,g.shape[0]-1)));t+=w;w*=.5
    return r/t
# ── fotografie
foto('intonaco','painted_plaster_wall',1,.5,1,1.2)
foto('intonaco2','plastered_wall_03',1,.5,1,1.3)
foto('scrostato','white_rough_plaster',.55,.5,.8,1.2)
foto('mattoni','damaged_plaster',.35,.42,.8,1.)
foto('coppi','clay_roof_tiles_02',0,.40,.62,1.1)
foto('coppi2','ceramic_roof_01',0,.36,.75,1.1)
foto('ardesia','roof_slates_02',.6,.36,.7,1.1)
foto('pietra','old_stone_wall',.25,.42,.8,1.1)
foto('blocchi','rustic_stone_wall',.3,.42,.7,1.1)
foto('cemento','plaster_grey_04',.6,.5,.7,1.2)
foto('lastre','stone_pavers',.5,.42,.6,1.2)
foto('ciottoli','cobblestone_floor_04',.2,.40,.7,1.)
foto('roccia','rock_face_03',.35,.42,.62,1.2)
foto('scoglio','coast_land_rocks_01',.55,.42,.6,1.2)
foto('terra','grass_path_2',.15,.42,.85,1.)
foto('prato','aerial_grass_rock',.2,.42,.8,1.)
foto('sottobosco','leafy_grass',.1,.42,.9,1.)
foto('assi','weathered_planks',.5,.42,.6,1.)
foto('ruggine','rusty_metal_02',.25,.5,.7,1.,.55)
# ── disegnati
yy,xx=np.mgrid[0:Q,0:Q].astype('f4')/Q
def tinto(alb,h,k,r):n=rilievo(h,k);add_=np.stack([alb]*3,-1) if alb.ndim==2 else alb;return srgb(np.clip(add_,0,1)),np.stack([n[0],n[1],r],-1)
# persiana: telaio, stecche, traversa
def persiana():
    h=np.full((Q,Q),.85,'f4');a=np.full((Q,Q),.5,'f4');bx,by=.13,.055
    for y0,y1 in((by,.50),(.55,1-by)):
        m=(xx>bx)&(xx<1-bx)&(yy>y0)&(yy<y1);n=round((y1-y0)*46);t=((yy-y0)/(y1-y0)*n)%1;h=np.where(m,.25+.55*t,h);a=np.where(m,.5*(.34+.66*np.clip(t*2.4,0,1)),a)
        e=np.minimum.reduce([np.abs(xx-bx),np.abs(xx-1+bx)]);a=np.where(m&(e<.018),a*.55,a)
    u=rum(6,5);v=rum(3,5,.12);a=a*(.82+.36*u)*(.9+.2*v);sc=(rum(24,3)>.66)&(rum(7,2)>.52);a=np.where(sc,a*1.5+.05,a);bd=np.minimum(xx,1-xx);a=np.where(bd<.012,a*.45,a);h=h+.03*rum(40,2);return tinto(a,h,5.,.52+.2*u)
add('persiana',*persiana())
def portone():
    base=lin(img(f'{TX}/wood_shutter_Diffuse.jpg'));y=base@[.2126,.7152,.0722];y=y/y.mean();h=np.full((Q,Q),.6,'f4');X=np.where(xx<.5,xx*2,(1-xx)*2)
    for y0,y1 in((.05,.30),(.34,.62),(.67,.95)):
        d=np.minimum.reduce([(X-.16)*.7,(.88-X)*.7,yy-y0,y1-yy]);h=np.where(d>0,.6-.35*np.clip(d/.018,0,1)+.35*np.clip((d-.03)/.03,0,1),h)
    a=.42*y*(.55+.75*h);a=np.where(np.abs(xx-.5)<.005,a*.2,a);d=np.hypot((np.abs(xx-.5)-.06),(yy-.53)*1.9);a=np.where(d<.016,.85,a);return tinto(a,h+.02*rum(60,2),6.,.55+.15*rum(8))
add('portone',*portone())
def serranda():t=(yy*26)%1;h=.5+.5*np.sin(t*2*np.pi);a=.5*(.62+.5*h)*(.8+.4*rum(5,5))*(.85+.3*rum(3,4,.15));a=np.where((rum(9,4)>.64),a*.72,a);return tinto(a,h,4.,.45+.2*rum(6))
add('serranda',*serranda())
def ringhiera():  # il terzo canale taglia: 0 vuoto, 1 ferro
    S=1024;im=Image.new('L',(S,S),0);d=ImageDraw.Draw(im);d.rectangle((0,0,S,44),fill=255);d.rectangle((0,150,S,172),fill=255);d.rectangle((0,900,S,930),fill=255);n=8
    for i in range(n):
        x=(i+.5)*S/n;d.rectangle((x-9,30,x+9,S),fill=255);d.ellipse((x-24,470,x+24,540),fill=255)
        c=i*S/n;d.ellipse((c+20,58,c+S/n-20,138),outline=255,width=13)
        for s in(-1,1):d.arc((x+s*30-26,610,x+s*30+26,690),0,360,fill=255,width=11)
    m=np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255;a=.5*np.ones((Q,Q),'f4')*(.8+.4*rum(12));c,n=tinto(a,np.asarray(im.resize((Q,Q)).filter(ImageFilter.GaussianBlur(2)),'f4')/255,3.,m);return c,n
add('ringhiera',*ringhiera())
FN=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];
def font(s,b=1):
    p=[f for f in FN if ('LiberationSerif-Bold.ttf' in f if b==2 else 'LiberationSansNarrow-Bold.ttf' in f if b else 'LiberationSerif-BoldItalic' in f)] or [f for f in FN if 'Bold' in f] or FN;return ImageFont.truetype(p[0],s)
SIGN=[('MERCATO DEL PESCE','#1d4a55','#efe5cb',1),('Trattoria del Molo','#5a1f1a','#f3e2b8',0),('CAPITANERIA DI PORTO','#e9e2d0','#1c3350',2),('ALIMENTARI','#2d5a3a','#f4ecd6',1),('Bar Centrale','#23282c','#e9c77a',0),('PANIFICIO','#a5672c','#fbf1da',2),('COOPERATIVA PESCATORI','#24466e','#f0ead8',1),('Gelateria','#d9a7a0','#5a2320',0),('TABACCHI','#1b1d20','#f2f2ee',1),('FERRAMENTA NAUTICA','#7a2c20','#f2e6cc',1)]
def insegne():
    im=Image.new('RGB',(1024,1024),'#777');d=ImageDraw.Draw(im)
    for i,(t,b,f,k) in enumerate(SIGN):
        y=i*102;d.rectangle((0,y,1024,y+101),fill=b);d.rectangle((9,y+8,1014,y+93),outline=f,width=3);s=74
        while d.textlength(t,font=font(s,k))>930:s-=2
        d.text((512,y+51),t,fill=f,font=font(s,k),anchor='mm')
    a=lin(np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255)*(.82+.3*rum(7,5))[...,None];return srgb(a),np.stack([np.full((Q,Q),.5),np.full((Q,Q),.5),np.full((Q,Q),.5)],-1)
add('insegne',*insegne())
def rete():
    w=.03*np.stack([rum(4,3)-.5,rum(4,3)-.5]);u,v=xx+w[0],yy+w[1];a=np.abs(((u+v)*38)%1-.5);b=np.abs(((u-v)*38)%1-.5);l=np.clip(1-np.minimum(a,b)/.17,0,1);f=rum(5,5);h=l*.6+f*1.4;al=.5*(.30+.95*l)*(.55+.9*f);return tinto(al,h,3.,.8+0*xx)
add('rete',*rete())
def tessuto():f=rum(4,4);h=.5+.5*np.sin(xx*2*np.pi*6+3*f);return tinto(.5*(.9+.2*rum(30,2))*(.86+.28*h),h*.7+.1*rum(80,1),2.2,.85+0*xx)
add('tessuto',*tessuto())
# ── oggetti: riquadri interi o quattro per strato
def modello(n,pre,s,sat=1,lu=1):
    d=f'{MD}/{n}/textures/';F=os.listdir(d);g=lambda k:[x for x in F if x.startswith(pre+'_'+k)]
    c=lin(img(d+g('diff')[0],s));y_=c@np.array([.2126,.7152,.0722]);c=(y_[...,None]+(c-y_[...,None])*sat)*lu;N=img(d+g('nor_gl')[0],s);a=g('arm');A=img(d+a[0],s) if a else np.stack([np.ones((s,s)),img(d+g('rough')[0],s)[...,0],0*c[...,0]],-1);met=A[...,2:3];return srgb(c*(.3+.7*A[...,0:1])*(1-.35*met)),np.stack([N[...,0],N[...,1],A[...,1]],-1)
OGG={}
def pieno(tag,n,pre):OGG[tag]=[len(L),0,0,1];add('o_'+tag,*modello(n,pre,Q))
def quattro(l):
    c=np.zeros((Q,Q,3),'f4');n=np.zeros((Q,Q,3),'f4')
    for i,(tag,m,pre) in enumerate(l):
        x,y=(i%2)*256,(i//2)*256;a,b=modello(m,pre,256,*((.42,1.75) if tag.startswith('masso') else ()));c[y:y+256,x:x+256]=a;n[y:y+256,x:x+256]=b;OGG[tag]=[len(L),(i%2)*.5,.5-(i//2)*.5,.5]
    add('q_'+l[0][0],c,n)
pieno('lampione','street_lamp_01','street_lamp_01');pieno('boa','lateral_sea_marker','lateral_sea_marker')
quattro([('masso1','boulder_01','boulder_01'),('masso2','namaqualand_boulder_02','namaqualand_boulder_02'),('masso3','namaqualand_boulder_03','namaqualand_boulder_03'),('masso5','namaqualand_boulder_05','namaqualand_boulder_05')])
quattro([('lampada','street_lamp_02','street_lamp_02'),('salvagente','lifebuoy','lifebuoy'),('fusto1','Barrel_01','Barrel_01_explosive'),('fusto2','Barrel_02','Barrel_02')])
quattro([('barile','wooden_barrels_01','wooden_barrels_01_barrel01'),('cassetta','plastic_crate_02','plastic_crate_02'),('cassone','industrial_pastic_container','industrial_pastic_container'),('gomma','old_tyre','old_tyre')])
quattro([('cassa1','wooden_crate_01','wooden_crate_01'),('cassa2','wooden_crate_02','wooden_crate_02'),('panchina','painted_wooden_bench','painted_wooden_bench'),('sedia','outdoor_table_chair_set_01','outdoor_table_chair_set_01_chair')])
quattro([('tavolo','outdoor_table_chair_set_01','outdoor_table_chair_set_01_table'),('fioriera','planter_box_01','planter_box_01'),('carrello','hand_truck','hand_truck'),('bidone','metal_trash_can','metal_trash_can')])
quattro([('clima','exterior_aircon_unit','exterior_aircon_unit_01'),('vaso1','potted_plant_01','potted_plant_01_pot'),('vaso2','potted_plant_02','potted_plant_02_pot'),('cestino','wicker_basket_01','wicker_basket_01')])
for q in'124':add('falesia'+q,*modello('coastal_cliff_0'+q,'coastal_cliff_0'+q,Q,.75,1.5))
# ── strati in piu' dei moduli di dettaglio (dal 37 in poi): stesso ambito, si aggiungono con foto(), add(), modello(), quattro()
for _n in('tex_case.py','tex_rocche.py','tex_vita.py'):
    _f=os.path.join(os.path.dirname(os.path.abspath(__file__)),_n)
    if os.path.exists(_f):exec(compile(open(_f).read(),_f,'exec'),globals())
n=len(L);co=6;ri=-(-n//co);C=np.zeros((ri*Q,co*Q,3),'f4');N=np.zeros((ri*Q,co*Q,3),'f4')
for i,(c,x) in enumerate(L):y0,x0=(i//co)*Q,(i%co)*Q;C[y0:y0+Q,x0:x0+Q]=c;N[y0:y0+Q,x0:x0+Q]=x
u8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));u8(C).save(f'{OUT}/mat_c.webp',quality=82,method=5);u8(N).save(f'{OUT}/mat_n.webp',quality=80,method=5)
med=[float(lin(c).mean()) for c,_ in L];json.dump({'n':n,'co':co,'strati':NOMI,'ogg':OGG},open(f'{OUT}/strati.json','w'));print(n,'strati',ri,'righe',os.path.getsize(f'{OUT}/mat_c.webp')//1024,os.path.getsize(f'{OUT}/mat_n.webp')//1024,'KB',{k:round(med[v],2) for k,v in NOMI.items()});u8(C).resize((co*256,ri*256)).save(f'{OUT}/_c.jpg',quality=88);u8(N).resize((co*256,ri*256)).save(f'{OUT}/_n.jpg',quality=88)
