"""Materiali di Baia Coralina: stesso foglio a riquadri 512 di porto_tex.py (colore; forma xy + ruvidita'), con le fotografie dei tropici (Poly Haven, CC0) e il resto disegnato qui.
Gli strati 0-36 tengono i numeri del foglio ligure (lo shader ne usa alcuni per numero, le barche usano 17, 24, 25); da 37 in poi sono solo di questo mondo:
37 doghe, 38 doghe2 (vernice che si scrosta: ruvidita' alta = legno nudo), 39 ritagli, 40 fronde, 41 foglie, 42 sabbia, 43 conci di corallo, 44 scorza di palma, 45 intreccio, 46 cartelli.
uso: python3 tex_tropici.py <materiali t> <modelli m> <uscita>  ->  mat_tropici_c.webp, mat_tropici_n.webp nell'uscita; strati_tropici.json accanto a questo file"""
import sys,os,json,math
D_=os.path.dirname(os.path.abspath(__file__));_s=open(D_+'/porto_tex.py').read();_a=_s.index('# ── fotografie');_b=_s.index('# ── disegnati');_c0=_s.index('# ── oggetti');_d0=_s.index("pieno('lampione'")
exec(compile(_s[:_a],'porto_tex_1','exec'),globals())
_L,L=L,[];exec(compile(_s[_b:_c0],'porto_tex_2','exec'),globals());DIS={k:L[i] for k,i in NOMI.items()};L=_L;NOMI={}   # i disegni liguri: persiana, portone, serranda, rete, tessuto
exec(compile(_s[_c0:_d0],'porto_tex_3','exec'),globals())
from PIL import ImageFilter
rng=np.random.default_rng(91)
def disegno(n):add(n,*DIS[n])
def ritocca(k=1.,sat=None,tinta=None):  # cambia l'ultimo strato aggiunto (in lineare)
    c,n=L[-1];q=lin(c);y=(q@np.array([.2126,.7152,.0722]))[...,None]
    if sat is not None:q=y+(q-y)*sat
    if tinta:q=q*np.array(tinta)
    L[-1]=(np.clip(srgb(q*k),0,1),n)
def onde(f,o=4,a=1.):return rum(f,o,a)
yy,xx=np.mgrid[0:Q,0:Q].astype('f4')/Q
# ── 0-3 intonaci e tavole naturali
foto('intonaco','painted_plaster_wall',1,.5,1,1.2)
foto('intonaco2','plastered_wall_03',1,.5,1,1.3)
foto('scrostato','white_rough_plaster',.55,.5,.8,1.2)
foto('tavole','raw_plank_wall',.45,.42,.75,1.1)
# ── 4-5 lamiera ondulata: verniciata, e consumata con la ruggine che cola dai chiodi
def lamiera(vecchia):
    n=30;t=(xx*n)%1;h=.5+.5*np.cos(t*2*np.pi);a=.5*(.74+.34*h)*(.86+.28*rum(3,5))*(.90+.2*rum(4,4,.12));gi=(yy*2)%1
    a=np.where(gi<.012,a*.42,a);a=np.where((gi>.012)&(gi<.05),a*(.72+7*(gi-.012)),a)     # sormonto dei fogli
    ch=(np.abs((gi-.075))<.006)&((np.floor(xx*n)%4)==0)&(np.abs(t-.5)>.38);a=np.where(ch,a*.45,a)
    c=np.stack([a]*3,-1);r=.42+.22*rum(6,3)
    col_=np.clip(1-((gi-.05)%1)*(1.7 if not vecchia else .95),0,1)*np.clip((rum(26,3,1.)[Q//2][None,:]*np.ones((Q,1))-.52)*7,0,1);m=np.clip(rum(4,5)*1.9-1.02,0,1)*(1 if vecchia else .25)+col_*rum(9,4,.1)*(.85 if vecchia else .22);m=np.clip(m*(.8+.5*rum(40,2)),0,1)[...,None]
    c=c*(1-m)+m*np.stack([.33*(.6+.8*rum(30,3)),.155*(.6+.8*rum(30,3)),.075*(.6+.8*rum(30,3))],-1);r=r*(1-m[...,0])+.9*m[...,0];nx,ny=rilievo(h*.9+.05*rum(50,2),5.);return srgb(np.clip(c,0,1)),np.stack([nx,ny,r],-1)
add('lamiera',*lamiera(0));add('lamiera2',*lamiera(1))
# ── 6-18
_go=Image.open
class _tagl:  # la cima del tetto (muschio e colmo) resta fuori
    @staticmethod
    def open(p):im=_go(p);w,h=im.size;return im.crop((0,int(h*.13),w,int(h*.97)))
_I=Image;Image=type('I',(),{'open':_tagl.open,'LANCZOS':_I.LANCZOS})
foto('paglia','reed_roof_04',.35,.40,.85,1.5,.95)
Image=_I;c,n=L[-1];L[-1]=(np.clip(srgb(lin(c)*(.62+.62*np.clip(((yy*5+.10*(rum(18,3)-.5))%1)*1.3,0,1))[...,None]),0,1),n)   # corsi di foglie sovrapposti
foto('pietra','coral_stone_wall',.40,.44,.75,1.2)
foto('blocchi','coral_fort_wall_02',.42,.44,.62,1.15)
foto('cemento','plaster_grey_04',.6,.5,.7,1.2)
def lastricato():  # lastre di corallo squadrate a mano, di misure diverse, coi giunti di sabbia
    r=np.random.default_rng(17);a=np.full((Q,Q),.52,'f4');h=np.zeros((Q,Q),'f4');to=np.zeros((Q,Q),'f4');y=0;Y,X=np.mgrid[0:Q,0:Q].astype('f4');wx,wy=(rum(5,3)-.5)*9,(rum(5,3)-.5)*9;corsi=[]
    while y<Q:
        k=int(r.integers(58,96));k=Q-y if Q-y-k<50 else k;corsi.append((y,k));y+=k
    for y,k in corsi:
        x=int(r.integers(0,90));x0=x
        while x<x0+Q:
            w=int(r.integers(62,150));w=x0+Q-x if x0+Q-x-w<56 else w;dx=((X+wx-x)%Q);dy=Y+wy*(1 if 6<y<Q-90 else .4)-y;d=np.minimum(np.minimum(dx,w-dx),np.minimum(dy,k-dy));m=(dx<w)&(dy>=0)&(dy<k);t=r.uniform(.80,1.16);h=np.where(m,np.clip(d/7,0,1)*.8+r.uniform(0,.2),h);a=np.where(m,np.clip((d-1.2)/4,0,1)*(t-.52)+.52,a);to=np.where(m,r.uniform(-1,1),to);x+=w
    f=lin(np.asarray(Image.open(f'{TX}/coral_mud_01_Diffuse.jpg').convert('RGB').resize((Q,Q),Image.LANCZOS),'f4')/255);y_=(f@np.array([.2126,.7152,.0722]));y_=y_/y_.mean();a=a*.46*(.62+.38*y_)*(.84+.32*rum(4,5));pori=rum(70,2)>.70;a=np.where(pori,a*.72,a);h=h-.10*pori+.10*rum(22,3)
    c,n=tinto(a,h,3.6,.82-.25*np.clip(h,0,1)*rum(6,3));c=lin(c)*np.stack([1+.05*to,1+.01*to,.96-.05*to],-1);return srgb(np.clip(c,0,1)),n
add('lastre',*lastricato())
foto('ciottoli','coral_ground_02',.55,.46,.6,1.)
foto('roccia','rock_face_03',.72,.42,.4,1.3)
foto('scoglio','coast_land_rocks_01',.55,.42,.6,1.2)
foto('terra','red_laterite_soil_stones',.0,.40,.95,1.)
foto('prato','aerial_grass_rock',.2,.42,.8,1.)
foto('sottobosco','leafy_grass',.1,.42,.9,1.)
foto('assi','weathered_planks',.5,.42,.6,1.)
foto('ruggine','rusty_metal_02',.25,.5,.7,1.,.55)
for n in('persiana','portone','serranda'):disegno(n)
# ── 22 balaustra creola: listelli segati a disegno fra due correnti (un metro per un metro; il terzo canale taglia)
def balaustra():
    S=1024;im=Image.new('L',(S,S),0);d=ImageDraw.Draw(im);n=6;w=S/n
    d.rectangle((0,0,S,74),fill=255);d.rectangle((0,138,S,176),fill=255);d.rectangle((0,884,S,944),fill=255)
    for i in range(n):
        x=(i+.5)*w;P=[(0,.24),(.17,.40),(.22,.30),(.30,.18),(.42,.36),(.52,.42),(.62,.36),(.74,.18),(.82,.30),(.87,.40),(1,.24)];pts=[(x+w*b*1.0,170+a*720) for a,b in P]+[(x-w*b*1.0,170+a*720) for a,b in reversed(P)];d.polygon(pts,fill=255)
        for cy,r in((.52,.13),(.155,.075),(.885,.075)):d.ellipse((x-w*r,170+cy*720-w*r,x+w*r,170+cy*720+w*r),fill=0)
        d.ellipse((i*w-19,86,i*w+19,126),fill=255)
    m=np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255;a=.5*(.86+.26*rum(8,4))*np.ones((Q,Q),'f4');h=np.asarray(im.resize((Q,Q)).filter(ImageFilter.GaussianBlur(3)),'f4')/255;a=a*(.55+.45*h);return tinto(a,h,3.,m)
add('ringhiera',*balaustra())
# ── 23 insegne dipinte a mano
SIGN=[('MERCATO COPERTO','#1f6f6a','#f6ecd0',2),('Bar della Spiaggia','#e9b23a','#8a2a1c',0),('REGIA DOGANA','#ece4cf','#31424f',2),('Bottega del Rum','#7a2418','#f3d58a',0),('SCUOLA DI VELA','#f2efe4','#1f5c94',1),('Locanda Coralina','#d8604a','#fdf3da',0),('PESCHERIA','#1d6aa0','#f6f0dc',1),('OFFICINA NAVALE','#3a4146','#e8c14a',1),('Noleggio Canoe','#2f8f6a','#fbf3d8',0),('EMPORIO','#f0dfae','#a5402a',2)]
add('insegne',*insegne())
disegno('rete');disegno('tessuto')
# ── 26-36 oggetti e falesie: stessi posti del foglio ligure
exec(compile(_s[_d0:_s.index('# ── strati in piu')],'porto_tex_4','exec'),globals())
for k in(NOMI['q_masso1'],NOMI['falesia1'],NOMI['falesia2'],NOMI['falesia4']):  # calcare corallino: piu' chiaro e piu' caldo
    c,n=L[k];q=lin(c);y=(q@np.array([.2126,.7152,.0722]))[...,None];y=y/y.mean()*.40;L[k]=(np.clip(srgb((y**.86*.40**.14)*np.array([1.04,1.0,.90])),0,1),n)
# ── 37-38 doghe: tavole orizzontali sormontate, otto ogni 1,28 metri
def doghe(vecchia):
    n=8;v=yy*n;i=np.floor(v);f=v-i;h=f*.9;a=.5*np.ones((Q,Q),'f4');fi=np.concatenate([np.roll(rum(3,6,.08)[:64],int(rng.integers(Q)),1) for _ in range(n)],0) if 0 else rum(60,3,.05);g=rum(130,2,.03)
    a=a*(.90+.12*fi+.08*g)*(.93+.14*rng.random((n,))[i.astype(int)%n]);a=a*(1-.62*np.clip((.075-f)/.075,0,1)**.7)*(1-.18*np.clip((f-.93)/.07,0,1))
    for j in range(n):  # giunti di testa e chiodi
        x0=rng.random();m=(i==j)&(np.abs(xx-x0)<.0022);a=np.where(m,a*.5,a);h=np.where(m,h-.3,h)
        for k in(-.012,.012):m=(np.hypot(xx-(x0+k)%1,(f-.82)/n)<.0030)&(i==j);a=np.where(m,a*.62,a)
    r=.60+.16*rum(9,4);h=h+.05*fi
    if vecchia:
        p=np.clip((rum(5,5,.35)*.62+rum(22,4,.18)*.5+.12*f-.60)*7,0,1);bordo=np.clip((rum(5,5,.35)*.0+p)*(1-p)*4,0,1);lg=.50*(.42+.55*fi+.25*g);a=a*(1-p)+p*lg*.80;a=a*(1-.22*bordo);h=h-.10*p;r=np.where(p>.5,.97,np.minimum(r,.84));a=a*(.86+.24*rum(4,4))
    st=rum(26,4,8.)if 0 else rum(3,5,6.) if 0 else rum(4,4);a=a*(.92+.16*st);return tinto(a,h,4.2,r)
add('doghe',*doghe(0));add('doghe2',*doghe(1))
# ── 39 ritagli: merletti di legno, creste, mensole, ventaglio, amaca, festoni di conchiglie. Fasce che si ripetono in orizzontale (il foglio e' largo 2,56 metri)
RIT=dict(merletto=(0,0,512,72),merletto2=(0,76,512,132),cresta=(0,136,512,184),mensola0=(0,190,120,310),mensola1=(128,190,248,310),mensola2=(256,190,376,310),mensola3=(384,190,504,310),ventaglio=(0,318,256,446),pannello=(264,318,392,446),grata=(400,318,508,446),amaca=(0,452,512,508))
def ritagli():
    K=2;S=Q*K;im=Image.new('L',(S,S),0);d=ImageDraw.Draw(im);R=lambda q:[v*K for v in RIT[q]]
    E=lambda x,y,r,f=255,r2=None:d.ellipse((x-r,y-(r2 or r),x+r,y+(r2 or r)),fill=f)
    x0,y0,x1,y1=R('merletto');n=16;w=(x1-x0)/n;d.rectangle((x0,y0,x1,y0+26),fill=255)
    for i in range(n+1):
        x=i*w;E(x+w/2,y0+30,w*.50,255,w*.92);E(x+w/2,y0+44,w*.17,0);E(x+w/2-w*.20,y0+72,w*.09,0);E(x+w/2+w*.20,y0+72,w*.09,0);E(x+w/2,y0+92,w*.13,255);E(x,y0+44,w*.12,255);d.rectangle((x-3,y0+20,x+3,y0+50),fill=255)
    x0,y0,x1,y1=R('merletto2');n=10;w=(x1-x0)/n;d.rectangle((x0,y0,x1,y0+14),fill=255);d.rectangle((x0,y0+62,x1,y0+74),fill=255)
    for i in range(n+1):
        x=i*w;d.line([(x,y0+10),(x+w/2,y0+66)],fill=255,width=8);d.line([(x+w/2,y0+66),(x+w,y0+10)],fill=255,width=8);E(x+w/2,y0+30,13);E(x+w/2,y0+30,6,0);E(x,y0+52,10);d.polygon([(x+w/2-24,y0+74),(x+w/2+24,y0+74),(x+w/2,y0+108)],fill=255);E(x,y0+82,12)
    x0,y0,x1,y1=R('cresta');n=12;w=(x1-x0)/n;d.rectangle((x0,y1-14,x1,y1),fill=255)
    for i in range(n+1):x=i*w;d.polygon([(x,y0+2),(x+9,y0+34),(x+7,y1),(x-7,y1),(x-9,y0+34)],fill=255);E(x,y0+40,14);E(x+w/2,y1-22,w*.32);E(x+w/2,y1-24,w*.16,0)
    for q in range(4):  # mensole d'angolo: il legno segue l'alto e la sinistra
        x0,y0,x1,y1=R('mensola%d'%q);s=x1-x0;d.rectangle((x0,y0,x1,y0+18),fill=255);d.rectangle((x0,y0,x0+18,y1),fill=255);T=Image.new('L',(s,s),0);t=ImageDraw.Draw(T)
        if q==0:t.pieslice((-s,-s,s,s),0,90,fill=255);[t.ellipse((s*a-s*r,s*b-s*r,s*a+s*r,s*b+s*r),fill=0) for a,b,r in((.34,.34,.17),(.66,.24,.105),(.24,.66,.105),(.60,.52,.07))]
        if q==1:t.pieslice((-s*.98,-s*.98,s*.98,s*.98),0,90,fill=255);t.pieslice((-s*.80,-s*.80,s*.80,s*.80),0,90,fill=0);[t.line([(0,0),(s*math.cos(a),s*math.sin(a))],fill=255,width=11) for a in np.linspace(.25,1.32,5)];t.pieslice((-s*.34,-s*.34,s*.34,s*.34),0,90,fill=255);M=Image.new('L',(s,s),0);ImageDraw.Draw(M).pieslice((-s*.98,-s*.98,s*.98,s*.98),0,90,fill=255);T=Image.fromarray(np.minimum(np.asarray(T),np.asarray(M)));t=ImageDraw.Draw(T)
        if q==2:
            for j in range(260):a=j/260*4.6;r=s*(.40-.075*a);t.ellipse((s*.40+r*math.cos(a+2.6)-9,s*.40+r*math.sin(a+2.6)-9,s*.40+r*math.cos(a+2.6)+9,s*.40+r*math.sin(a+2.6)+9),fill=255)
            t.arc((s*.05,-s*.15,s*1.1,s*.8),40,150,fill=255,width=16);t.ellipse((s*.33,s*.33,s*.47,s*.47),fill=255)
        if q==3:t.polygon([(0,0),(s,0),(s*.86,s*.10),(s*.62,s*.16),(s*.50,s*.34),(s*.44,s*.50),(s*.22,s*.58),(s*.14,s*.82),(0,s)],fill=255);[t.ellipse((s*a-s*r,s*b-s*r,s*a+s*r,s*b+s*r),fill=0) for a,b,r in((.22,.22,.11),(.47,.17,.06),(.17,.47,.06))]
        A=np.maximum(np.asarray(im.crop((x0,y0,x0+s,y0+s))),np.asarray(T));im.paste(Image.fromarray(A),(x0,y0));d=ImageDraw.Draw(im)
    x0,y0,x1,y1=R('ventaglio');cx=(x0+x1)/2;r=(x1-x0)/2-4;d.pieslice((cx-r,y1-r,cx+r,y1+r),180,360,fill=255);d.pieslice((cx-r*.90,y1-r*.90,cx+r*.90,y1+r*.90),180,360,fill=0)
    for a in np.linspace(math.pi,2*math.pi,13):d.line([(cx,y1),(cx+r*.95*math.cos(a),y1+r*.95*math.sin(a))],fill=255,width=11);E(cx+r*.80*math.cos(a+.13),y1+r*.80*math.sin(a+.13),13)
    d.pieslice((cx-r*.30,y1-r*.30,cx+r*.30,y1+r*.30),180,360,fill=255);d.rectangle((x0,y1-10,x1,y1),fill=255)
    x0,y0,x1,y1=R('pannello');d.rectangle((x0,y0,x1,y1),fill=255);s=(x1-x0)/4
    for i in range(4):
        for j in range(4):x,y=x0+(i+.5)*s,y0+(j+.5)*s;[E(x+a*s*.21,y+b*s*.21,s*.16,0) for a,b in((1,1),(-1,1),(1,-1),(-1,-1))];E(x,y,s*.10,0)
    x0,y0,x1,y1=R('grata')
    for q in np.linspace(-1,1,15):d.line([(x0+(x1-x0)*(q),y0),(x0+(x1-x0)*(q+1),y1)],fill=255,width=9);d.line([(x0+(x1-x0)*(q+1),y0),(x0+(x1-x0)*q,y1)],fill=255,width=9)
    d.rectangle((x1+1,y0,x1+20,y1),fill=0);d.rectangle((x0-20,y0,x0-1,y1),fill=0)
    x0,y0,x1,y1=R('amaca')
    for q in range(-14,80):d.line([(q*16,y0),(q*16+(y1-y0),y1)],fill=255,width=5);d.line([(q*16+(y1-y0),y0),(q*16,y1)],fill=255,width=5)
    d.rectangle((x0,y0,x1,y0+7),fill=255);d.rectangle((x0,y1-7,x1,y1),fill=255);d.rectangle((0,y1+1,S,S),fill=0)
    m=np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255;h=np.asarray(im.resize((Q,Q),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)),'f4')/255;a=.5*(.62+.38*h)*(.90+.2*rum(9,4));return tinto(a,h,2.4,m)
add('ritagli',*ritagli())
# ── 40-41 foglie a ritaglio: colore in lineare, forma dipinta foglia per foglia
class Tela:
    def __init__(s,w,h,k=3):s.w,s.h,s.k=w,h,k;s.c=Image.new('RGB',(w*k,h*k),(0,0,0));s.n=Image.new('RGB',(w*k,h*k),(128,128,255));s.a=Image.new('L',(w*k,h*k),0);s.d=[ImageDraw.Draw(q) for q in(s.c,s.n,s.a)]
    def pol(s,P,c,n=(0,0)):
        k=s.k;q=[(float(x*k),float(y*k)) for x,y in P];s.d[0].polygon(q,fill=tuple(int(255*max(0,min(1,v))) for v in c));s.d[1].polygon(q,fill=(int(127.5+127*max(-1,min(1,n[0]))),int(127.5+127*max(-1,min(1,n[1]))),255));s.d[2].polygon(q,fill=255)
    def lin(s,P,c,w,n=(0,0)):
        k=s.k;q=[(float(x*k),float(y*k)) for x,y in P];W=max(1,int(round(w*k)));s.d[0].line(q,fill=tuple(int(255*max(0,min(1,v))) for v in c),width=W,joint='curve');s.d[1].line(q,fill=(int(127.5+127*n[0]),int(127.5+127*n[1]),255),width=W);s.d[2].line(q,fill=255,width=W)
    def esci(s):
        f=lambda q:np.asarray(q.resize((s.w,s.h),Image.LANCZOS),'f4')/255
        a=f(s.a);c=lin(f(s.c));n=f(s.n);p=np.maximum(a,1e-3)[...,None];m=(a>.35)[...,None].astype('f4');c=c/p;q=m.copy();c=c*m;n=(n-np.array([.5,.5,1]))/p*m
        for _ in range(14):  # allarga oltre la sagoma
            z=lambda v:sum(np.roll(np.roll(v,i,0),j,1) for i in(-1,0,1) for j in(-1,0,1));sq=z(q);nw=(q==0)&(sq>0);c=np.where(nw,z(c*q)/np.maximum(sq,1e-6),c);n=np.where(nw,z(n*q)/np.maximum(sq,1e-6),n);q=np.where(nw,1,q)
        me=(c*m).reshape(-1,3).sum(0)/m.sum();c=np.where(q==0,me,c);return srgb(np.clip(c,0,1)),np.stack([.5+n[...,0],.5-n[...,1],a],-1)
def vf(c,k):return tuple(v*k for v in c)
def fronda(T,y0,h,verde,secca=0.,sd=1):  # rachide in orizzontale: la base a sinistra; foglioline a pettine
    r=np.random.default_rng(sd);W=T.w;cy=y0+h/2;n=92
    for i in range(n):
        u=(i+.4)/n;x=6+u*(W-26);L=h*.49*min(1,(math.sin(math.pi*min(1,.10+.93*u))**.55))*(1.-.10*u)*r.uniform(.86,1.04)
        if u<.07:continue
        for sg in(-1,1):
            if secca and r.random()<.30*secca:continue
            a=r.uniform(.62,.80)*(1-.55*u)+.22;dx=L/math.tan(max(.35,a+.42))*1.05;w=r.uniform(2.1,3.0)*(1-.35*u);ex,ey=x+dx*.92+r.uniform(-3,3),cy+sg*L;mx,my=x+dx*.40,cy+sg*L*.52
            k=r.uniform(.72,1.22);c=vf(verde,k);c=tuple(v+.05*secca*r.random() for v in c)
            if r.random()<.10:c=vf((.62,.55,.20),k*.9)
            T.pol([(x-w*.6,cy),(mx-w*.8,my),(ex,ey),(mx+w*.8,my),(x+w*.7,cy)],c,(.42*r.choice([-1,1])*.6,sg*-.35))
            T.lin([(x,cy),(mx,my),(ex,ey)],vf(c,1.35),.55,(0,sg*-.2))
    T.lin([(0,cy),(W*.5,cy),(W-16,cy)],vf((.62,.60,.28) if not secca else (.50,.38,.22),1.),3.4);T.lin([(0,cy-1),(W*.5,cy-.6)],(.80,.78,.45) if not secca else (.62,.5,.32),1.2)
def fronde():
    T=Tela(Q,Q);fronda(T,0,128,(.33,.50,.13),0,3);fronda(T,128,128,(.42,.56,.16),0,8);fronda(T,256,128,(.60,.44,.22),1.,5)
    r=np.random.default_rng(12);cy=448;W=Q;up=[];dn=[]   # foglia di banano: lembo largo, strappi verso l'orlo
    f=lambda u:54*min(1,math.sin(math.pi*min(1,.04+.965*u))**.42)
    n=64
    for sg in(-1,1):
        i=0
        while i<n:
            m=int(r.integers(2,9));a,b=i/n,min(1,(i+m)/n);g=r.uniform(.002,.008);P=[(18+(W-26)*a,cy)]+[(18+(W-26)*(lerp_(a+g,b-g,t))+7+5*t,cy+sg*f(lerp_(a+g,b-g,t))*r.uniform(.95,1.02)) for t in np.linspace(0,1,5)]+[(18+(W-26)*b,cy)];k=r.uniform(.86,1.12);T.pol(P,vf((.36,.56,.14),k),(r.uniform(-.25,.25),sg*-.30))
            for t in np.linspace(a+g,b-g,m*3):x=18+(W-26)*t;T.lin([(x,cy),(x+9,cy+sg*f(t)*.97)],vf((.36,.56,.14),k*r.uniform(.80,1.2)),.7,(0,sg*-.30))
            i+=m
    T.lin([(0,cy),(W-10,cy)],(.62,.70,.32),4.2);T.lin([(0,cy-1.2),(W*.7,cy-.6)],(.80,.86,.5),1.4);return T.esci()
lerp_=lambda a,b,t:a+(b-a)*t
def foglia(T,x,y,a,L,w,c,piega=.3,punta=1.,nerv=0):
    ca,sa=math.cos(a),math.sin(a);R=lambda u,v:(x+ca*u-sa*v,y+sa*u+ca*v);t=np.linspace(0,1,9);b=[w*math.sin(math.pi*q**.75)**.9*(1 if q<.8 else punta) for q in t]
    for s in(-1,1):T.pol([R(L*q,0) for q in t]+[R(L*q,s*v) for q,v in zip(t[::-1],b[::-1])],vf(c,1.+.17*s),(-sa*s*piega,ca*s*piega))
    T.lin([R(0,0),R(L*.96,0)],vf(c,1.45),max(.5,w*.10))
    for q in range(nerv):u=(q+1)/(nerv+1)*.86;[T.lin([R(L*u,0),R(L*(u+.12),s*w*.78*math.sin(math.pi*u**.75))],vf(c,1.28),.5) for s in(-1,1)]
def macchia_(T,x0,y0,S,tipo,sd):
    r=np.random.default_rng(sd);cx,cy=x0+S/2,y0+S/2;RAG=S*.47;U=lambda:(lambda q,a:(q*math.cos(a),q*math.sin(a)))(math.sqrt(r.random()),r.uniform(0,6.283))
    def dentro(px,py):return max(-1,min(1,(px-cx)/RAG))*.55,max(-1,min(1,(py-cy)/RAG))*.55
    if tipo=='buganvillea':
        for i in range(150):u,v=U();x,y=cx+u*RAG*.92,cy+v*RAG*.92;foglia(T,x,y,r.uniform(0,6.28),S*r.uniform(.05,.08),S*.022,vf((.20,.36,.12),r.uniform(.5,1.1)))
        for i in range(330):
            u,v=U();k=.55+.60*(i/330)*r.uniform(.8,1.15);x,y=cx+u*RAG*.90,cy+v*RAG*.90;a0=r.uniform(0,6.28);co=[(.80,.07,.42),(.86,.12,.50),(.70,.05,.40),(.90,.20,.55)][int(r.integers(4))]
            for q in range(3):foglia(T,x,y,a0+q*2.094,S*.036,S*.017,vf(co,k),.5)
            T.pol([(x-1,y-1),(x+1,y-1),(x+1,y+1),(x-1,y+1)],(.95,.90,.70))
    if tipo=='ibisco':
        for i in range(260):u,v=U();k=.42+.75*i/260;foglia(T,cx+u*RAG*.86,cy+v*RAG*.86,r.uniform(0,6.28),S*r.uniform(.09,.14),S*.040,vf((.17,.36,.10),k*r.uniform(.8,1.2)),.35,1,3)
        for i in range(15):
            u,v=U();x,y=cx+u*RAG*.78,cy+v*RAG*.78;co=[(.86,.10,.07),(.90,.16,.10),(.93,.40,.10)][int(r.integers(3))];a0=r.uniform(0,6.28);[foglia(T,x,y,a0+q*1.2566,S*.075,S*.036,vf(co,r.uniform(.85,1.1)),.4) for q in range(5)];T.lin([(x,y),(x+S*.05*math.cos(a0),y-S*.05)],(.95,.82,.25),1.6)
    if tipo=='pane':  # albero del pane: foglie grandi lobate, lucide
        for i in range(46):
            u,v=U();k=.45+.72*i/46;x,y=cx+u*RAG*.62,cy+v*RAG*.62;a=math.atan2(v,u)+r.uniform(-.7,.7);L=S*r.uniform(.26,.36);c=vf((.16,.37,.09),k*r.uniform(.85,1.15))
            for q in range(6):t=(q+1)/7.2;[foglia(T,x+L*t*.8*math.cos(a),y+L*t*.8*math.sin(a),a+s*(.95-.45*t),L*(.42-.20*abs(t-.4)),S*.026,c,.3) for s in(-1,1)]
            foglia(T,x,y,a,L,S*.034,vf(c,1.08),.25)
    if tipo=='felce':
        for i in range(30):
            a=-math.pi/2+(i/29-.5)*3.0*(1 if i%2 else .72)+r.uniform(-.1,.1);L=S*r.uniform(.38,.56);x,y=cx,y0+S*.94;k=.55+.6*r.random();p=[(x+L*t*math.cos(a),y+L*t*math.sin(a)+S*.22*t*t*abs(math.cos(a))) for t in np.linspace(0,1,16)]
            for j in range(1,15):q=math.atan2(p[j+1][1]-p[j-1][1],p[j+1][0]-p[j-1][0]);w=S*.085*math.sin(math.pi*(j/15.5))**.7;[foglia(T,p[j][0],p[j][1],q+s*1.15,w,S*.0125,vf((.27,.48,.12),k),.3) for s in(-1,1)]
            T.lin(p,(.35,.45,.18),1.1)
    if tipo=='mangrovia':
        for i in range(330):u,v=U();k=.42+.74*i/330;foglia(T,cx+u*RAG*.88,cy+v*RAG*.88,r.uniform(0,6.28),S*r.uniform(.075,.11),S*.026,vf((.24,.42,.13) if r.random()<.93 else (.70,.62,.16),k*r.uniform(.85,1.2)),.35,1.25)
    if tipo=='croton':
        for i in range(120):u,v=U();k=.5+.6*i/120;co=[(.80,.55,.08),(.70,.16,.08),(.30,.42,.10),(.86,.36,.08),(.24,.38,.10)][int(r.integers(5))];foglia(T,cx+u*RAG*.68,cy+v*RAG*.68,math.atan2(v,u)+r.uniform(-.8,.8),S*r.uniform(.18,.27),S*.034,vf(co,k),.35,1,5)
    if tipo=='erba':
        for i in range(150):
            a=-math.pi/2+r.normal()*.34;L=S*r.uniform(.45,.92);x=cx+r.normal()*S*.12;b=S*.30*math.sin(a+math.pi/2);k=r.uniform(.55,1.2);co=(.52,.56,.24) if r.random()<.7 else (.70,.62,.36);p=[(x+L*t*math.cos(a)+b*t*t,y0+S*.98-L*t*abs(math.sin(a))+S*.12*t**3) for t in np.linspace(0,1,8)]
            for j in range(7):T.lin([p[j],p[j+1]],vf(co,k),2.0*(1-j/8.5))
    if tipo=='monstera':  # filodendri e orecchie d'elefante: foglie a cuore
        for i in range(24):
            u,v=U();k=.5+.62*i/24;x,y=cx+u*RAG*.5,cy+v*RAG*.45;a=math.atan2(v-.4,u)+r.uniform(-.5,.5);L=S*r.uniform(.28,.38);c=vf((.20,.44,.12),k);ca,sa=math.cos(a),math.sin(a);R_=lambda q,w:(x+ca*q-sa*w,y+sa*q+ca*w);t=np.linspace(0,1,12);b=[L*.42*(math.sin(math.pi*min(1,.18+.82*q))**.8) for q in t]
            for s in(-1,1):T.pol([R_(L*q-L*.10*(1-q),0) for q in t]+[R_(L*q-L*.22*(1-q)**2,s*w) for q,w in zip(t[::-1],b[::-1])],vf(c,1+.15*s),(-sa*s*.3,ca*s*.3))
            T.lin([R_(-L*.08,0),R_(L*.95,0)],vf(c,1.6),1.5);[T.lin([R_(L*q,0),R_(L*(q+.16),s*L*.30*(1-q*.6))],vf(c,1.35),.7) for q in(.1,.28,.46,.64) for s in(-1,1)]
FOG=dict(buganvillea=(0,0),ibisco=(1,0),pane=(0,1),monstera=(1,1))
FOG2=dict(mangrovia=(0,0),croton=(1,0),felce=(0,1),erba=(1,1))
def foglie(D,sd):
    T=Tela(Q,Q);[macchia_(T,i*256,j*256,256,k,sd+i+2*j) for k,(i,j) in D.items()];return T.esci()
add('fronde',*fronde());add('foglie',*foglie(FOG,40))
# ── 42-45
foto('sabbia','coast_sand_02',.62,.56,.55,1.)
c,n=L[-1];q=lin(c);q=q/q.reshape(-1,3).mean(0)*.56;L[-1]=(np.clip(srgb(.56+(q-.56)*.55),0,1),n)
foto('conci','white_sandstone_blocks_02',.55,.46,.7,1.2)
c,n=L[-1];q=lin(c);y=(q@np.array([.2126,.7152,.0722]))[...,None];k=np.clip(y/y.mean(),.05,3);L[-1]=(np.clip(srgb(q*(np.where(k<.85,.85*(k/.85)**.42,k)/k)),0,1),n)   # le fughe nere si ripetevano a vista
foto('palma','palm_tree_bark',.55,.42,.6,1.2)
foto('intreccio','bamboo_wall_02',.15,.46,.9,1.1)
# ── 46 cartelli e manifesti
CAR=dict(menu=(0,0,128,170),aragosta=(128,0,256,170),regata=(256,0,384,170),festa=(384,0,512,170),rum=(0,172,128,342),barriera=(128,172,256,342),cocco=(256,172,512,236),bagnino=(256,238,512,302),spiaggia=(256,304,384,342),gelati=(384,304,512,342),pinne=(0,344,256,408),orari=(256,344,384,470),bandiera=(384,344,512,428),moli=(0,410,256,470),vele=(0,472,512,512))
def cartelli_():
    K=3;S=Q*K;im=Image.new('RGB',(S,S),'#6b5a44');d=ImageDraw.Draw(im);g=lambda q:[v*K for v in CAR[q]]
    def te(q,x,y,t,f,s,k=1,an='mm'):
        x0,y0,x1,y1=g(q);w,h=x1-x0,y1-y0;s=int(s*h)
        while d.textlength(t,font=font(s,k))>w*.90:s-=2
        d.text((x0+w*x,y0+h*y),t,fill=f,font=font(s,k),anchor=an)
    def fo(q,c,b=None):x0,y0,x1,y1=g(q);d.rectangle((x0,y0,x1,y1),fill=c);b and d.rectangle((x0+8,y0+8,x1-9,y1-9),outline=b,width=5)
    fo('menu','#23302c','#cbbf9a');te('menu',.5,.10,'OGGI','#f3e6b8',.13,0);[te('menu',.08,.24+i*.115,t,'#eee7d2',.075,0,'lm') or te('menu',.92,.24+i*.115,p,'#e9c46a',.075,1,'rm') for i,(t,p) in enumerate((('Aragosta','18'),('Pargo','9'),('Riso e fagioli','4'),('Platano fritto','3'),('Zuppa di mare','6'),('Torta di cocco','3')))]
    fo('aragosta','#efe3c0','#b2402a');te('aragosta',.5,.14,'ARAGOSTA','#b2402a',.13,2);te('aragosta',.5,.88,'viva ogni mattina','#2b4a57',.075,0);x0,y0,x1,y1=g('aragosta');cx,cy=(x0+x1)/2,(y0+y1)/2
    for i in range(7):d.ellipse((cx-34+i*3,cy-60+i*22,cx+34-i*3,cy-34+i*24),fill='#c8452c')
    for s_ in(-1,1):d.line([(cx,cy-60),(cx+s_*70,cy-120),(cx+s_*60,cy-150)],fill='#c8452c',width=11);d.ellipse((cx+s_*62-22,cy-190+10,cx+s_*62+22,cy-140),fill='#c8452c');[d.line([(cx,cy-40+j*22),(cx+s_*80,cy-60+j*26)],fill='#a5341f',width=6) for j in range(4)]
    fo('regata','#1f6fa3');x0,y0,x1,y1=g('regata');d.rectangle((x0,y0+(y1-y0)*.66,x1,y1),fill='#1b9aa3');[d.polygon([(x0+a,y0+330),(x0+a+4,y0+130+b),(x0+a+110,y0+330)],fill=c) or d.polygon([(x0+a-8,y0+330),(x0+a-8,y0+170+b),(x0+a-70,y0+330)],fill='#f6efe0') for a,b,c in((90,30,'#f2c230'),(230,0,'#e2553a'),(310,60,'#f6efe0'))];te('regata',.5,.12,'REGATA','#fbf4de',.15,2);te('regata',.5,.88,'dei Caraibi','#fbf4de',.12,0)
    fo('festa','#f0b52c');[d.pieslice((g('festa')[0]+190-260,g('festa')[1]+300-260,g('festa')[0]+190+260,g('festa')[1]+300+260),a,a+15,fill='#e4673a') for a in range(0,360,30)];d.ellipse((g('festa')[0]+110,g('festa')[1]+200,g('festa')[0]+275,g('festa')[1]+365),fill='#c72f4c');te('festa',.5,.12,'FESTA','#6a1a34',.17,2);te('festa',.5,.55,'MARE','#fbf0d0',.12,2);te('festa',.5,.90,'tamburi e balli','#6a1a34',.085,0)
    fo('rum','#5a1f14','#e2b95a');te('rum',.5,.16,'RUM','#f0cf7a',.20,2);te('rum',.5,.32,'Coralina','#f7ead0',.13,0);x0,y0,x1,y1=g('rum');d.rounded_rectangle((x0+130,y0+300,x0+255,y0+470),18,fill='#b8621c');d.rectangle((x0+165,y0+215,x0+220,y0+310),fill='#b8621c');d.rectangle((x0+130,y0+350,x0+255,y0+430),fill='#f3e6c4');te('rum',.5,.76,'1794','#5a1f14',.10,2)
    fo('barriera','#0f8fa0');[d.ellipse((g('barriera')[0]+a,g('barriera')[1]+b,g('barriera')[0]+a+c,g('barriera')[1]+b+c*.55),fill=f) for a,b,c,f in((40,210,90,'#f4c430'),(180,170,110,'#f07a3c'),(120,300,100,'#e64f6d'),(250,280,80,'#f6f0dc'),(60,370,120,'#f07a3c'))];te('barriera',.5,.12,'GITE ALLA','#fdf6de',.10,1);te('barriera',.5,.25,'BARRIERA','#fdf6de',.13,1);te('barriera',.5,.91,'due ore, maschera inclusa','#fdf6de',.07,0)
    fo('cocco','#2f8f57','#f6ecc8');te('cocco',.5,.5,'COCCO FRESCO','#fbf4d8',.52,2);fo('bagnino','#d23a2a','#ffffff');te('bagnino',.5,.5,'BAGNINO','#ffffff',.62,1);fo('spiaggia','#f0e3bd');te('spiaggia',.5,.5,'SPIAGGIA','#1f6f8a',.55,1);fo('gelati','#f6b8c4');te('gelati',.5,.5,'GELATI','#8a2a4a',.6,1);fo('pinne','#1b5f8f','#f6ecc8');te('pinne',.5,.5,'NOLEGGIO PINNE','#f9f1d6',.46,1)
    fo('orari','#f1ebda','#28456a');te('orari',.5,.12,'TRAGHETTO','#28456a',.11,1);[te('orari',.5,.28+i*.13,t,'#333',.085,1) for i,t in enumerate(('7.30   Isla Verde','9.00   Barriera','12.00  Punta Sud','15.30  Isla Verde','18.00  ultimo'))]
    x0,y0,x1,y1=g('bandiera');h=(y1-y0)/3;[d.rectangle((x0,y0+i*h,x1,y0+(i+1)*h),fill=c) for i,c in enumerate(('#1aa0b0','#f6efdc','#1aa0b0'))];d.polygon([(x0,y0),(x0+(x1-x0)*.42,(y0+y1)/2),(x0,y1)],fill='#f0572f');d.ellipse((x0+40,(y0+y1)/2-32,x0+104,(y0+y1)/2+32),fill='#f7d34a')
    fo('moli','#f3ecd6','#1f6f8a');te('moli',.5,.5,'PONTILE 1   PONTILE 2','#1f6f8a',.42,1);x0,y0,x1,y1=g('vele');n=16;[d.rectangle((x0+i*(x1-x0)/n,y0,x0+(i+1)*(x1-x0)/n,y1),fill=('#f6efdc','#e2553a','#f6efdc','#1f8fa3')[i%4]) for i in range(n)]
    a=lin(np.asarray(im.resize((Q,Q),Image.LANCZOS),'f4')/255)*(.84+.26*rum(6,5))[...,None];return srgb(a),np.stack([np.full((Q,Q),.5),np.full((Q,Q),.5),np.full((Q,Q),.6)],-1)
add('cartelli',*cartelli_())
# ── 47-48 dal filone vita: seggiola, telo, scala, lavagna; pesce sul ghiaccio
_o=D_+'/obj_vita';_c1=np.asarray(Image.open(_o+'/strati_c.webp').convert('RGB'),'f4')/255;_n1=np.asarray(Image.open(_o+'/strati_n.webp').convert('RGB'),'f4')/255
for i,t in((2,'o_vita'),(0,'pesce_ghiaccio')):
    if t=='o_vita':
        for k,g_ in enumerate(('monobloc','auto_telo','scala','lavagna')):OGG[g_]=[len(L),(k%2)*.5,.5-(k//2)*.5,.5]
    add(t,_c1[i*Q:i*Q+Q],_n1[i*Q:i*Q+Q])
# ── 49 frutta in cassetta: mucchi di ellissi con la loro ombra
def mucchio_(S,tipi,n,sd):
    r=np.random.default_rng(sd);Z=np.zeros((S,S),'f4')-1;C=np.zeros((S,S,3),'f4')+.02;N=np.zeros((S,S,2),'f4');Y,X=np.mgrid[0:S,0:S].astype('f4')
    for i in range(n):
        co,a,b=tipi[int(r.integers(len(tipi)))];a,b=a*S*r.uniform(.9,1.1),b*S*r.uniform(.9,1.1);t=r.uniform(0,6.28);x,y=r.uniform(0,S,2);z=.9*(i/n)
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                dx,dy=X-x-ox,Y-y-oy;u,v=(dx*math.cos(t)+dy*math.sin(t))/a,(-dx*math.sin(t)+dy*math.cos(t))/b;q=1-u*u-v*v;m=q>0;w=np.sqrt(np.clip(q,0,1));zz=z+w*.35;m&=zz>Z
                if not m.any():continue
                Z=np.where(m,zz,Z);k=(.35+.65*w)*r.uniform(.82,1.12);nx,ny=(u*math.cos(t)-v*math.sin(t)),(u*math.sin(t)+v*math.cos(t));C=np.where(m[...,None],np.array(co)*k[...,None]*(1+.30*np.clip(-ny,0,1)[...,None]),C);N=np.where(m[...,None],np.stack([nx,ny],-1)*.75,N)
    B=np.asarray(Image.fromarray((np.clip(Z/1.3,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(S/22)),'f4')/255*1.3;C=C*np.clip(1+(Z-B)*1.6,.25,1.25)[...,None];return srgb(np.clip(C,0,1)),np.stack([.5+N[...,0]*.5,.5-N[...,1]*.5,np.full((S,S),.42)],-1)
def frutta():
    c=np.zeros((Q,Q,3),'f4');n=np.zeros((Q,Q,3),'f4')
    for i,(t,k) in enumerate((([((.86,.36,.05),.070,.062),((.90,.50,.08),.074,.064),((.80,.22,.06),.066,.060)],420),([((.30,.52,.08),.052,.044),((.40,.58,.10),.050,.044),((.16,.28,.06),.078,.056)],640),([((.36,.20,.09),.105,.095),((.42,.50,.16),.125,.100)],210),([((.92,.72,.10),.150,.034),((.88,.64,.08),.140,.032),((.60,.66,.12),.145,.034)],460))):
        a,b=mucchio_(256,t,k,70+i);x,y=(i%2)*256,(i//2)*256;c[y:y+256,x:x+256]=a;n[y:y+256,x:x+256]=b
    return c,n
add('frutta',*frutta())
# ── 50 cannone, sedia a dondolo, casco di banane, tronco portato dal mare
quattro([('cannone','cannon_01','cannon_01'),('dondolo','Rockingchair_01','Rockingchair_01'),('casco','bananas','bananas'),('tronco','dead_tree_trunk','dead_tree_trunk')])
add('foglie2',*foglie(FOG2,60))
n=len(L);co=6;ri=-(-n//co);C=np.zeros((ri*Q,co*Q,3),'f4');N=np.zeros((ri*Q,co*Q,3),'f4')
for i,(c,x) in enumerate(L):y0,x0=(i//co)*Q,(i%co)*Q;C[y0:y0+Q,x0:x0+Q]=c;N[y0:y0+Q,x0:x0+Q]=x
u8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));u8(C).save(f'{OUT}/mat_tropici_c.webp',quality=76,method=5);u8(N).save(f'{OUT}/mat_tropici_n.webp',quality=72,method=5)
json.dump({'n':n,'co':co,'strati':NOMI,'ogg':OGG,'rit':RIT,'car':CAR,'fog':{**{k:['foglie',*v] for k,v in FOG.items()},**{k:['foglie2',*v] for k,v in FOG2.items()}}},open(D_+'/strati_tropici.json','w'),separators=(',',':'))
print(n,'strati',{k:v for k,v in NOMI.items()},os.path.getsize(f'{OUT}/mat_tropici_c.webp')//1024,os.path.getsize(f'{OUT}/mat_tropici_n.webp')//1024,'KB');u8(C).resize((co*256,ri*256)).save(f'{OUT}/_tc.jpg',quality=88);u8(N).resize((co*256,ri*256)).save(f'{OUT}/_tn.jpg',quality=88)
