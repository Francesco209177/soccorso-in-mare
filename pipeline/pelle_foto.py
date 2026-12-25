"""Pelle dei pesci dalle fotografie (iNaturalist, dominio pubblico CC0: l'elenco e' in fonti_foto.json).
Raddrizza la foto, la stende sul foglio del modello seguendo i contorni segnati a mano, toglie luce e dominante, cuce via occhio e pinne,
ricava rilievo e ruvidita' e scrive bes_<nome>.webp 2048x2048 (stessa disposizione di bestie.py, il doppio della finezza).
uso: python3 -I pelle_foto.py cartella_foto cartella_fogli_dipinti cartella_uscita [specie ...]"""
import sys,json,pathlib
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
QUI=pathlib.Path(__file__).parent;ARG=sys.argv[:];FO,BA,OU=map(pathlib.Path,ARG[1:4])
sys.argv=['x','.','.'];sys.path.insert(0,str(QUI))
import importlib.util as iu
sp=iu.spec_from_file_location('bestie_p',QUI/'bestie.py');B=iu.module_from_spec(sp);sp.loader.exec_module(B)
DAT,pchip,sst,mix,hexc,camp,CEL=B.DAT,B.pchip,B.sst,B.mix,B.hexc,B.camp,B.CEL
W,V=2048,744;lum=lambda c:c@[.3,.59,.11]
def gb(a,r):
    """sfocatura gaussiana veloce: per i raggi grandi si lavora in piccolo"""
    if a.ndim==3:return np.dstack([gb(a[...,i],r) for i in range(a.shape[2])])
    q=max(1,int(r/4))
    if q>1:
        h,w=a.shape;s=np.asarray(Image.fromarray(a.astype(np.float32)).resize((max(4,w//q),max(4,h//q)),Image.BOX)).astype(float);s=B.blur(s,r/q);return np.asarray(Image.fromarray(s.astype(np.float32)).resize((w,h),Image.BICUBIC)).astype(float)
    return B.blur(a,r)
P=lambda s:[tuple(map(float,p.split(','))) for p in s.split()]
# foto: file, muso e attacco della coda nella foto, mezza altezza del ritaglio; T e B contorni; X = punti (quota sul modello, x nella foto) con o occhio, b opercolo, e coda; oc occhio; cl toppe (poligono, spostamento da cui copiare)
SRC=dict(
spigola=[dict(f='spigola_34',a=(-40,262),b=(1235,262),T='187,405 230,350 260,335 320,322 400,308 500,296 700,290 1000,296 1200,304 1300,322 1400,340 1500,337 1640,316',B='187,450 240,505 300,572 400,648 500,694 700,744 900,756 1080,742 1200,690 1300,648 1400,602 1500,572 1640,568',X=[(.05,190),('o',262),('b',405),('e',1625)],oc=(262,360,30),cl=[('395,505 470,520 560,565 600,610 590,650 540,665 480,640 420,590 395,550',(215,-30))],x0=.215,co=.75,de=1.),
 dict(f='spigola_31',a=(1930,215),b=(250,860),hh=330,T='140,300 200,276 270,226 340,178 400,148 500,90 600,55 700,30 800,15 1000,22 1200,35',B='140,320 180,352 200,395 300,440 400,462 500,480 600,482 700,470 800,460 1000,440 1200,410',X=[(0,140),('o',398),('b',770),(.40,1230)],oc=(398,212,62),cl=[('180,325 300,310 420,320 440,350 420,385 380,380 300,345 200,340',(60,-70)),('735,60 850,70 870,160 830,200 760,170',(110,40)),('740,170 1000,180 990,250 900,330 780,330 700,480 660,470 740,330',(200,60)),('160,370 300,350 420,470 250,440',(150,-40))],x1=.215,co=.18,cr=.25,de=.9)],
serra=[dict(f='serra_20',a=(1983,480),b=(490,440),T='140,392 200,338 300,290 400,246 500,217 700,199 900,197 1000,203 1100,226 1300,292 1500,377 1600,407 1690,420',B='130,425 200,484 300,524 400,549 500,570 700,596 900,612 1000,619 1200,598 1400,554 1500,540 1600,537 1690,560',X=[(0,134),('o',282),('b',560),('e',1660)],oc=(282,390,40),cl=[('560,375 700,375 860,400 850,430 740,475 640,470 580,430 560,400',(0,95))],co=.85,de=1.15)],
occhiata=[dict(f='occhiata_10',a=(1660,470),b=(540,560),x1=.695,T='125,430 200,336 300,256 400,192 500,146 600,117 800,88 1000,88 1200,112 1400,182 1500,236 1600,312 1700,357 1780,376',B='130,450 200,564 300,630 400,664 600,699 1000,704 1200,694 1400,664 1500,634 1600,580 1700,520 1780,500',X=[(0,125),('o',262),('b',545),('e',1775)],oc=(262,443,52),cl=[('540,120 620,110 625,300 600,345 530,345 535,200',(75,8)),('570,500 680,490 700,560 560,570',(110,20))],co=.45,de=1.35)],
cefalo=[dict(f='cefalo_37',a=(80,800),b=(1660,650),T='130,462 170,402 300,371 500,352 700,342 900,347 1100,362 1300,387 1500,456 1600,491 1700,506',B='130,490 200,530 300,584 400,644 500,689 700,744 900,778 1000,778 1200,744 1400,689 1500,659 1600,647 1700,649',X=[(0,125),('o',188),('b',420),('e',1690)],oc=(188,445,44),cl=[('440,425 560,430 725,440 720,470 660,520 520,540 430,480',(230,20)),('700,570 780,575 770,630 700,615',(90,20)),('860,735 905,735 905,785 860,785',(70,-6)),('1290,690 1325,690 1325,715 1290,715',(50,0)),('1320,600 1350,600 1350,620 1320,620',(50,0)),('950,430 1000,430 1000,470 950,470',(70,0)),('270,440 420,410 430,560 330,570',(-40,90))],co=.5,de=.9)],
boga=[dict(f='boga_10',a=(345,725),b=(1480,745),T='130,382 160,346 215,331 300,309 400,291 500,284 700,282 800,285 1000,294 1200,310 1300,327 1400,352 1500,377 1600,402 1650,424',B='130,410 160,454 200,489 300,529 400,557 500,584 600,602 800,614 1000,610 1200,594 1300,574 1400,544 1500,505 1600,498 1650,498',X=[(0,130),('o',290),('b',500),('e',1655)],oc=(290,360,66),cl=[('530,390 620,375 860,372 850,400 720,470 570,480 530,430',(330,30))],co=.3,cr=.15,de=1.35)],
orata=[dict(f='orata_20',a=(1490,460),b=(490,390),hh=560,T='150,560 165,480 200,397 300,257 400,167 500,106 600,62 700,52 800,60 900,82 1000,112 1100,152 1200,206 1300,268 1400,310 1500,337 1600,359 1640,361',B='150,580 165,650 200,720 300,815 400,870 500,904 700,930 800,934 900,920 1000,875 1100,849 1200,803 1300,748 1400,668 1500,618 1600,596 1640,600',X=[(.06,150),('b',330),('e',1640)],cl=[('355,590 480,570 700,560 860,590 850,625 720,655 640,750 470,770 400,740 360,640',(430,-20))],x0=.235,co=.8,de=.75),
 dict(f='orata_31',a=(318,1530),b=(1700,1330),hh=700,T='147,650 200,570 300,462 400,382 500,302 600,252 700,220 800,203 900,200 1000,207 1200,250 1400,300 1500,340',B='150,715 200,800 300,885 400,945 500,990 600,1025 700,1050 800,1062 1000,1072 1200,1058 1400,1025 1500,1005',X=[(0,147),('o',462),('b',840),(.42,1420)],oc=(462,505,62),cl=[('880,745 1100,640 1400,560 1500,580 1450,800 1250,900 1000,900 900,850',(-60,-240))],x1=.235,co=.85,de=.8)],
salpa=[dict(f='salpa_49',a=(870,690),b=(1840,790),T='14,405 60,367 100,322 200,264 300,217 400,187 500,163 600,151 700,143 900,141 1000,153 1100,178 1200,205 1300,245 1400,290 1500,345 1600,377 1700,387',B='20,430 60,480 100,519 200,574 300,619 400,659 500,688 700,698 900,698 1100,695 1200,687 1300,672 1400,632 1500,578 1600,528 1700,505',X=[(0,14),('o',182),('b',385),('e',1710)],oc=(182,418,50),cl=[('1015,300 1060,295 1055,335 1010,335',(70,8)),('425,465 480,465 480,535 425,535',(60,45))],co=.6,cr=.25,de=1.35,dn=2.)],
ricciola=[dict(f='ricciola_17',a=(140,490),b=(1120,330),T='138,425 180,362 250,302 300,277 400,240 500,207 600,184 700,171 800,168 900,180 1000,199 1100,224 1200,250 1300,290 1400,331 1500,386 1600,427 1640,427',B='138,440 200,490 300,534 400,564 500,589 600,607 700,616 900,621 1000,621 1100,626 1200,618 1300,586 1400,546 1500,507 1600,490 1640,484',X=[(0,138),('o',285),('b',510),('e',1650)],oc=(285,362,44),cl=[('500,415 580,420 700,455 700,495 600,490 510,450',(160,-10))],co=.4,cr=.15,de=1.25)],
sugarello=[dict(f='sugarello_5',a=(10,690),b=(1920,740),T='140,386 180,352 240,322 300,292 400,248 500,211 600,190 750,185 900,188 1000,196 1100,212 1200,235 1300,263 1400,303 1500,350 1560,395 1640,417',B='140,470 200,499 300,533 400,560 500,573 650,578 800,568 900,557 1000,537 1100,522 1200,503 1300,487 1400,472 1500,461 1560,455 1640,472',X=[(0,140),('o',318),('b',545),('e',1645)],oc=(318,367,72),cl=[],co=.6,de=1.)],
triglia=[dict(f='triglia_22',a=(80,130),b=(620,430),T='140,425 160,372 200,312 250,257 300,227 400,193 500,163 600,149 700,147 800,153 900,165 1000,185 1100,205 1200,225 1300,244 1400,265 1500,283 1600,292 1650,302',B='140,440 180,484 250,499 300,502 400,509 500,522 600,526 700,520 800,510 900,501 1000,491 1100,477 1200,462 1300,447 1400,433 1500,424 1600,428 1650,438',X=[(0,140),('o',360),('b',585),('e',1650)],oc=(360,325,46),cl=[('575,400 660,410 665,540 560,540',(130,-6))],co=.65,de=1.35)],
barracuda=[dict(f='barracuda_62',a=(250,910),b=(1640,780),T='150,427 250,397 300,387 400,364 500,350 600,341 700,338 900,338 1100,340 1200,343 1300,348 1400,361 1500,378 1600,390 1640,392',B='140,440 200,461 300,489 400,509 500,516 700,518 900,518 1100,516 1200,518 1300,518 1400,503 1500,493 1600,489 1640,487',X=[(0,140),('o',357),('b',575),('e',1700)],oc=(357,427,34),cl=[('560,440 620,430 740,440 730,475 580,470',(160,8))],co=.0,cr=0,de=1.9,dn=1.8)],
sgombro=[dict(f='sgombro_2',a=(745,250),b=(560,1590),su=1,T='600,425 700,447 800,477 900,496 1000,502 1100,506 1200,510 1300,510 1400,502 1500,487 1600,468 1690,455',B='600,135 700,152 800,167 900,184 1000,209 1100,232 1200,254 1300,300 1400,335 1500,374 1600,412 1690,428',X=[(.17,560),('b',680),('e',1690)],cl=[('1175,280 1210,280 1210,315 1175,315',(45,0)),('690,270 790,280 930,320 920,345 780,335 690,320',(230,-10))],x0=.25,co=.75,de=1.),
 dict(f='sgombro_13',a=(95,68),b=(690,400),T='145,425 180,402 250,362 300,337 400,307 500,282 600,263 700,251 800,245 900,246 1000,251 1100,258 1200,271',B='150,470 200,489 300,511 400,526 500,531 600,531 700,523 800,513 900,503 1000,495 1100,488 1200,476',X=[(0,146),('o',270),('b',470),(.55,1080)],oc=(270,437,48),cl=[('455,395 520,400 630,430 620,445 520,440 465,420',(150,25))],x1=.25,co=.75,de=1.25)],
dentice=[dict(f='dentice_33',a=(95,440),b=(980,190),T='110,450 140,340 180,240 250,140 300,102 400,70 500,72 600,92 700,112 800,133 900,157 1000,182 1100,208 1200,236 1300,258 1400,264 1500,282 1600,330',B='130,560 200,655 300,700 400,718 500,742 600,765 700,768 800,742 900,704 1000,696 1100,692 1200,680 1300,650 1400,520 1500,470 1600,455',X=[(0,100),('o',362),('b',745),('e',1590)],oc=(362,252,62),cl=[('775,375 870,390 1040,600 1120,740 1060,730 930,600 830,600 790,440',(130,-130)),('110,440 200,430 400,440 420,500 260,500 170,560 110,550',(110,-90)),('560,380 610,390 600,470 560,470',(-70,30)),('400,440 490,440 490,510 400,510',(60,60)),('680,440 780,440 780,520 680,520',(-90,40))],co=.3,cr=.3,de=1.15)],
)
SRC['aguglia']=[dict(SRC['boga'][0],x0=.30,co=0.,cr=0.,de=.55)];SRC['sarago']=[dict(SRC['orata'][0],x0=.20,co=.12,de=.62)];SRC['castagnola']=[dict(SRC['spigola'][0],x0=.20,co=.06,de=.85,sx=1.45)]
def raddrizza(d,L=1500,mg=140):
    hh=d.get('hh',430);I=Image.open(FO/(d['f']+'.jpg')).convert('RGB');a,b=np.array(d['a'],float),np.array(d['b'],float);v=b-a;l=np.hypot(*v);u=v/l;s=l/L;fl=1 if u[0]>0 else -1;w=np.array([-u[1],u[0]])*fl;X0=a-u*mg*s-w*hh*s
    if d['f']=='sgombro_2':fl=1;w=np.array([-u[1],u[0]])*(1 if u[0]>0 else -1);X0=a-u*mg*s-w*hh*s
    k=2 if s>1.25 else 1  # si tiene la finezza della foto
    return np.asarray(I.transform(((L+2*mg)*k,2*hh*k),Image.AFFINE,(u[0]*s/k,w[0]*s/k,X0[0],u[1]*s/k,w[1]*s/k,X0[1]),Image.BICUBIC,fillcolor=(128,128,128))).astype(float)/255,k
def toppe(I,k,d):
    """copia sopra occhio e pinne la pelle vicina, con i bordi sfumati e la luce del posto"""
    H,L=I.shape[:2]
    def una(m,dx,dy,I):
        m=np.asarray(m.filter(ImageFilter.GaussianBlur(5*k))).astype(float)/255;dx,dy=int(dx*k),int(dy*k);S=np.roll(I,(-dy,-dx),(0,1));lo=gb(S,26*k);w=(1-np.clip(m*1.6,0,1));den=gb(w,34*k)+1e-3;q=gb(I*w[...,None],34*k)/den[...,None];return mix(I,np.clip(S/(lo+.02)*(q+.02),0,1),m[...,None])
    for pol,(dx,dy) in d.get('cl',[]):m=Image.new('L',(L,H));ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in P(pol)],fill=255);I=una(m,dx,dy,I)
    if d.get('oc'):x,y,r=[v*k for v in d['oc']];m=Image.new('L',(L,H));ImageDraw.Draw(m).ellipse([x-r,y-r,x+r,y+r],fill=255);I=una(m,d['oc'][2]*2.1,d['oc'][2]*.9,I)
    return I
def strato(d):
    C=B.Corpo(d);px,py=np.meshgrid(np.arange(W)+.5,np.arange(V)+.5);x=C.xg((px/W-.001)/.998);th=np.clip((py-3)/738,0,1)*np.pi;y=C.y(x,th);t,b,w,wy,nt,nb=C.at(x);f=np.clip((y-t)/np.maximum(b-t,1e-6),0,1);n=np.where(th<np.pi/2,nt,nb);X=w*np.sin(th)**(2/n);a=np.cumsum(np.hypot(np.diff(X,axis=0,prepend=X[:1]),np.diff(y,axis=0,prepend=y[:1])),0)/np.maximum(b-t,1e-6);return x,th,y,f,a
def specchio(f,a,u=.045):
    """vicino al filo del dorso e del ventre la foto non vede: si ribalta la pelle appena sotto"""
    g=f.copy();n=f.shape[1];i0=(f<u).sum(0).clip(1,V-2);i1=V-1-(f>1-u).sum(0).clip(1,V-2);c=np.arange(n);A0,A1=a[i0,c],a[i1,c];g=np.where(f<u,u+(A0-a)*.9,g);return np.clip(np.where(f>1-u,1-u-(a-A1)*.9,g),0,1)
def pelle(k):
    d=DAT[k];x,th,y,f,a=strato(d);q=np.asarray(Image.open(BA/f'bes_{k}.webp').convert('RGB').resize((2048,2048),Image.LANCZOS)).astype(float)/255;Kb=q[:V].copy();Hb,Rb=q[1024:1024+V,:,0].copy(),q[1024:1024+V,:,2].copy();n1=np.asarray(Image.fromarray(np.random.default_rng(7).random((V//2,W//2)).astype(np.float32)).resize((W,V),Image.BICUBIC)).astype(float)-.5
    K,H,R=Kb.copy(),Hb.copy(),Rb.copy();ex,ey,er=d['oc'][:3];xb=d['br'][1];xe=d['pr'][-1][0];fs=specchio(f,a);base=gb(Kb,9)
    for s in SRC[k]:
        I,m=raddrizza(s);I=toppe(I,m,s);pt=lambda v:{'o':ex,'b':xb,'e':xe}.get(v,v);XX=s['X'];A=sorted((pt(u),X) for u,X in XX);mx=pchip([u for u,_ in A],[X for _,X in A]) if len(A)>2 else (lambda v,A=A:np.interp(v,[u for u,_ in A],[X for _,X in A]))
        T,Bo=P(s['T']),P(s['B']);tT,tB=pchip(*zip(*T)),pchip(*zip(*B0)) if (B0:=Bo) else 0;Xp=mx(x);t,b=tT(Xp),tB(Xp);g=fs
        if s.get('sx'):Xp=mx(x*0+.24)+(x-.24)/(xe-.24)*(mx(np.array(xe))-mx(np.array(.24)))/s['sx'] if False else Xp
        if s.get('oc'):  # l'occhio della foto deve cadere sull'occhio del modello
            C=B.Corpo(d);tt,bb=[float(v) for v in C.at(np.array(ex))[:2]];fm=(ey-tt)/(bb-tt);X,Y,_=s['oc'];fp=(Y-float(tT(X)))/(float(tB(X))-float(tT(X)));z=np.exp(-((x-ex)/(xb*.55))**2);w=np.where(g<fm,g/fm*fp,fp+(g-fm)/(1-fm)*(1-fp));g=mix(g,w,z)
        c=camp(I,Xp*m,(t+(b-t)*g)*m)
        if s.get('dn'):c=gb(c,s['dn'])  # grana della foto
        va=(Xp>=min(T[0][0],Bo[0][0]))&(Xp<=max(T[-1][0],Bo[-1][0]))
        lo=gb(c,46);ld=lum(lo);dt=(lum(c)+.05)/(ld+.05);fia=(f>.35)&(f<.9)&va&(x>s.get('x0',.0))&(x<s.get('x1',9))
        # bilanciamento sulla tinta del pesce dipinto, poi si mescolano le due tinte larghe
        gm=[(Kb[...,i][fia].mean())/(c[...,i][fia].mean()+1e-3) for i in range(3)];gm=np.array(gm);cc=np.clip(lo*gm,0,1.2);co=s['co'];lar=mix(gb(base,14)*1.0,cc,co);lar=mix(lar,base,.35*(1-co)+.0)
        cro=np.clip((c+.05)/(lo+.05)/(dt[...,None]),.6,1.6);tz=lar*np.clip(dt,.18,2.6)[...,None]**s['de']*cro**s.get('cr',.8*co)
        tz=np.where(tz>.80,.80+.20*np.tanh((tz-.80)/.20),tz)  # i riflessi bruciati si piegano
        M=va*sst(s.get('x0',-1)-.022,s.get('x0',-1)+.022,x)*sst(s.get('x1',9)+.022,s.get('x1',9)-.022,x)
        l=d.get('boc')
        if l:yl=pchip([v[0] for v in l['l']],[v[1] for v in l['l']])(np.clip(x,l['x0'],l['xc']));e=np.exp(-((y-yl)/.0055)**2)*(x<l['xc']+.006);M=M*(1-.9*e)
        r=np.hypot(x-ex,y-ey)/er;M=M*(1-.85*np.exp(-np.maximum(0,r-1.0)**2/.02));M=gb(M,2.2);K=mix(K,tz,M[...,None])
        L=lum(c);dd=np.clip((gb(L,1.1)-gb(L,7))/(gb(np.abs(L-gb(L,7)),30)+.018),-2.6,2.6);h=.5+(Hb-.5)*.45+.085*dd*np.clip(s['de'],.7,1.4)+.02*n1;H=mix(H,h,M);R=mix(R,np.clip(Rb*.9-.045*dd+.06*sst(.5,.0,lum(tz)),.10,.8),M)
    # contrasto fine e un filo di grana, perche' da vicino non sembri plastica
    K=np.clip(K*(1+.05*n1[...,None]),0,1);F=q[:1024].copy();HH=q[1024:,:,0].copy();RO=q[1024:,:,2].copy();F[:V]=K;HH[:V]=H;RO[:V]=R;q=SAT.get(k,0);g=lambda z:mix(lum(z)[...,None]*np.array([.985,1.,1.02]),z,1-q);F[:V]=g(F[:V]);F[V:,:1640]=g(F[V:,:1640]);pinne(k,d,F,HH,RO);return F,HH,RO
SAT=dict(dentice=.55,boga=.5,aguglia=.38,salpa=.15,orata=.1)
def pinne(k,d,F,HH,RO):
    """raggi delle pinne rifatti fini: si dividono verso il bordo, sono segmentati, la membrana resta tesa in mezzo"""
    G=np.random.default_rng(len(k)*7+3)
    for n,nr in(('cod',30),('d1',13),('d2',22),('ana',20),('pet',22),('pel',9)):
        x0,cw=[2*v for v in CEL[n]];c=F[V:,x0:x0+cw];h,w=c.shape[:2];px,py=np.meshgrid(np.arange(w)+.5,np.arange(h)+.5);s=np.clip((px-8)/(w-16),0,1);t=np.clip((py-8)/264,0,1);lo=gb(c,13);sp=n=='d1' and any(p['k']=='d1' and p.get('sp') for p in d['pin'])
        o=s*nr+.10*np.sin(t*5+s*17);u=o%1;i=np.floor(o);dis=np.abs(u-.5);w1=(.085 if sp else .11)*(1-.45*t);r1=np.exp(-(dis/w1)**2)
        if not sp:  # biforcazioni
            a=.21*sst(.35,.95,t);b=.11*sst(.62,1.,t);r1=np.zeros_like(u)
            for q in(-1,1):
                for z in(-1,1):r1=np.maximum(r1,np.exp(-((u-.5-q*a-z*b)/(w1*(1-.35*sst(.3,.7,t))))**2))
        seg=.5+.5*np.sin(t*150+i*2.3);tr=G.random(nr+3)[(i+1).astype(int).clip(0,nr+2)];ra=r1*(.80+.20*seg*(t>.25));L=lum(lo)[...,None];mem=lo*(.84+.10*tr[...,None])*(1-.10*np.exp(-((dis-.33)/.1)**2))[...,None];osso=np.clip(lo*1.12+.05,0,1)
        z=mix(mem,osso,ra[...,None]);z=z*(1-.20*sst(.86,1.,t)*(1 if n=='cod' else .4))[...,None]*(1+.10*(G.random((h,w))-.5))[...,None];F[V:,x0:x0+cw]=np.clip(z,0,1);HH[V:,x0:x0+cw]=.5+.22*(ra-.35)*(1-.35*t);RO[V:,x0:x0+cw]=np.clip(.30+.10*(1-ra),0,1)
if __name__=='__main__':
    for k in ARG[4:] or SRC:
        F,H,R=pelle(k);A=np.concatenate([np.clip(F,0,1),np.stack([np.clip(H,0,1)]*2+[np.clip(R,0,1)],-1)],0);p=OU/f'bes_{k}.webp';Image.fromarray((A*255+.5).astype(np.uint8)).save(p,quality=80,method=6);print(k,p.stat().st_size//1024,'KB',flush=True)
