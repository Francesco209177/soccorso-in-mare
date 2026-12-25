# parte di sub.py (stesso ambito): disegna l'atlante della muta
# ---------- raster dell'atlante: posizione a riposo e pesi per ogni pixel
AS=1024 if VEL else 2048;kA=AS/AT;att=np.c_[P1,te+co,br,ma,ga,tb,N1];pix=np.zeros((AS,AS,att.shape[1]),np.float32);cop=np.zeros((AS,AS),bool);att[:,0]=abs(att[:,0]);att[:,8]*=np.sign(x)+(x==0)
for i in half:
    l=[a for a in L0[i] if a>=0];f=[a for a in F0[i] if a>=0]
    for t in((0,1,2),(0,2,3))[:len(l)-2]:
        p=np.array([U[l[a]] for a in t])*kA;w=att[[f[a] for a in t]];x0,y0=np.floor(p.min(0)-1.5).astype(int);x1,y1=np.ceil(p.max(0)+1.5).astype(int);X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));e1,e2=p[1]-p[0],p[2]-p[0];dt=e1[0]*e2[1]-e1[1]*e2[0]
        if abs(dt)<1e-9:continue
        qx,qy=X+.5-p[0,0],Y+.5-p[0,1];b1=(qx*e2[1]-qy*e2[0])/dt;b2=(e1[0]*qy-e1[1]*qx)/dt;b0=1-b1-b2;m=(b0>-.12)&(b1>-.12)&(b2>-.12);inn=(b0>=-1e-4)&(b1>=-1e-4)&(b2>=-1e-4);sub=cop[y0:y1,x0:x1];m&=~sub|inn;yy,xx=np.nonzero(m);pix[y0+yy,x0+xx]=np.stack([b0[m],b1[m],b2[m]],1)@w;sub|=inn
M=pix[...,3:8].any(-1)|(abs(pix[...,:3]).sum(-1)>0);print('pixel coperti',round(M.mean(),3))
Q=pix[M];p=Q[:,:3].astype(float);Pte,Pbr,Pma,Pga,Ptb=Q[:,3:8].T;Nn=nor(Q[:,8:11]);X,Y,Z=p.T;h=np.zeros(len(p));cav=np.ones(len(p));mR=np.full(len(p),-1.);mG=mR.copy();mB=mR.copy()
gau=lambda d,s:np.exp(-(d/s)**2)
def cucitura(d,s,forza=1.,nastro_=.0042):
    """cucitura piatta: solco al centro, nastro in rilievo, punti a zig zag. d distanza con segno, s ascissa lungo la linea"""
    global h,cav
    k=ss(nastro_+.0007,nastro_-.0007,abs(d))*forza;pt=np.sin(s*2*PI/.0034+np.sign(d)*1.2);h+=k*.00030-gau(d,.0007)*.0006*forza+k*np.where(abs(abs(d)-.0021)<.0011,.00020*pt,0);cav*=1-forza*(.45*gau(d,.0010)+.22*gau(abs(d)-nastro_-.0004,.0008)+.10*k*(.5-.5*pt))
def bordo_(m,l=.0009):
    global h,cav
    h+=.00045*ss(-l,l,m);cav*=1-.4*gau(m,.0009)
def limbo(a,b,P=p):
    """ascissa lungo l'arto (metri da a), raggio, angolo (0 davanti, pi dietro)"""
    D=nor(b-a);q=P-a;t=q@D;r=q-t[:,None]*D;f=nor(ar(0,0,1)-D*D[2]);l=np.cross(D,f);return t,np.linalg.norm(r,axis=1),np.arctan2(r@l,r@f),np.linalg.norm(b-a)
bS,aS,mS,cS,gS,pS=(Jb(k) for k in('braS','avaS','manS','cosS','gamS','pieS'))
ta,ra,fa,la=limbo(aS,mS);tu,ru,fu,lu=limbo(aS,bS);tg,rg,fg,lg=limbo(gS,pS);tc,rc,fc,lc=limbo(gS,cS)
arm=ss(.45,.55,Pbr+Pma);leg=ss(.45,.55,Pga)*(Y<.88);tor=np.clip(1-arm-leg-ss(.3,.6,Pte),0,1)*(Y>.8);an=np.arctan2(X,Z-.005)
# pieghe: creste trasversali che si addensano nelle giunture, piu' profonde all'interno della piega
def creste(t,ang,r,f,c,s):
    q=np.stack([t*f+.7*rumore(np.stack([np.cos(ang)*r*18,np.sin(ang)*r*18,t*14],-1),s),np.cos(ang)*r*c,np.sin(ang)*r*c],-1);n=rumore(q,s+1);m=rumore(q*[1.9,1.6,1.6],s+5);return (1-abs(n)*1.9)*.75+(1-abs(m)*2)*.25
tA=np.where(Ptb>1,ta,-tu);inA=.35+.65*(.5+.5*np.cos(fa));w1=arm*np.exp(-(tA/.062)**2)*inA;h+=w1*.0030*creste(tA,fa,.045,44,13,2)
w2=arm*ss(.15,.02,abs(tu-lu))*(.4+.6*(X<.20));h+=w2*.0024*creste(tu,fu,.06,34,11,4);w3=arm*(1-w1)*.5;h+=w3*.0011*creste(tA,fa,.045,20,9,6)+arm*ss(.09,.0,la-ta)*ss(1.98,1.9,Ptb)*.0014*creste(ta,fa,.035,60,12,8)
tL=np.where(Y<gS[1],tg,-tc);inL=.30+.70*(.5-.5*np.cos(fg));w4=leg*np.exp(-(tL/.075)**2)*inL;h+=w4*.0040*creste(tL,fg,.06,36,10,10);h+=leg*(1-w4)*.0013*creste(tL,fg,.065,15,8,12)+leg*ss(.11,.0,lg-tg)*.0020*creste(tg,fg,.045,52,11,14)
w5=ss(.80,.88,Y)*ss(.97,.90,Y)*(1-arm);h+=w5*.0030*creste(Y+X*.5*np.sign(Z),an,.13,26,7,16)*(.4+.6*(abs(an)<1.2));w6=tor*np.exp(-((Y-1.05)/.075)**2);h+=w6*.0026*creste(Y,an,.13,30,6,18)
w7=tor*ss(.10,.16,X)*np.exp(-((Y-1.25)/.08)**2);h+=w7*.0028*creste(Y-X*.7,an,.13,26,6,20);w8=ss(.55,.9,Pte)*np.exp(-((Y-1.445)/.035)**2);h+=w8*.0024*creste(Y,an,.065,42,9,22);h+=tor*.0010*creste(Y,an,.13,12,6,24)
cr=h.copy();cav*=1-np.clip(-(cr-cr.mean())*130,-.12,.42)
h+=.00010*rumore(p*[260,260,260])+.00022*rumore(p*[70,70,70],3)
# busto: cerniera davanti, cucitura del dorso, fianchi, raglan, vita, colletto
fro=Z>.0
if 1:
    k=tor*fro*ss(.93,.95,Y);dz=X;pt=np.sin(Y*2*PI/.0028);h+=k*(ss(.013,.0115,dz)*.0008-ss(.0046,.0040,dz)*.0007+ss(.0036,.003,dz)*(.0004+.0004*pt));cav*=1-k*(.5*gau(dz-.0043,.0008)+.4*gau(dz-.0128,.0009)+ss(.0036,.003,dz)*(.35-.25*pt))
    mG=np.maximum(mG,np.where((k>.5),(.0115-dz)*1.,-1))
    wf=lerp(.060,.030,gau(Y-1.05,.10));df=(abs(abs(an)-1.62)-wf/.14)*.14;b=(tor>.5)&(Y>.90)&(Y<1.36);mR=np.where(b,np.maximum(mR,-df),mR);bordo_(np.where(b,-df,-1));cucitura(np.where(b,df-.003,1),Y)
    for s,(A_,B_) in((1,((.165,1.245),(.072,1.445))),(0,((.175,1.235),(.070,1.450)))):
        a,b=ar(*A_),ar(*B_);t=nor(b-a);n=ar(-t[1],t[0]);q=np.c_[X,Y]-a;dd=q@n+.006*np.sin((q@t)*22);g=np.where((fro if s else ~fro)&(Pte<.5)&(Y>1.16)&(Y<1.47),-dd,1.);cucitura(g,q@t)
        pad=np.minimum(-(np.hypot((X-.150)/1.05,(Y-1.375)/.75)-.060),dd*-1+.2);b2=(Y>1.2)&(Pte<.4)&(arm<.99);mG=np.where(b2&(fro if s else ~fro),np.maximum(mG,pad),mG)
    cucitura(np.where((tor>.4)&(Y>.95)&(Y<1.1),Y-1.018-.012*np.cos(an),1.),an*.13);cucitura(np.where((Pte>.15)&(Pte<=1)&(Y<1.5)&(Y>1.35)&(~(OV(p)>-.1)),Y-1.432-.012*np.cos(an+PI),1.),an*.065)
    pet=np.where((tor>.3)&fro,-(np.maximum(abs(X-.0)-.060,abs(Y-1.225)-.045)),-1.)  # rinforzo sul petto dove si appoggia il calcio
    mG=np.maximum(mG,np.where(X>.0145,pet,-1))
# braccia: pannello lungo, toppa al gomito, polsino e guanto
b=(arm>.5)&(Ptb<1.72);dl=(abs(abs(fa)-1.75)-lerp(.42,.62,ss(-.2,.2,tA)))*.045;cucitura(np.where(b,dl,1),tA);mR=np.where(b&(tA>-lu*.75),np.maximum(mR,np.minimum(-dl,.05)*np.where(fa>0,1,-1)),mR)
el=np.where(arm>.5,-(np.hypot(tA/.075,(PI-abs(fa))*.047/.036)-1)*.036,-1);mG=np.maximum(mG,el);bordo_(el)
gu=np.where((arm>.4)|(Pma>.3),(Ptb-1.735)*la,-1);mB=np.maximum(mB,gu);cav*=1-.55*gau(gu+.0010,.0013)*(arm>.3);cucitura(np.where(arm>.3,gu-.012,1.),fa*.036,.8)
pal=np.where(Pma>.5,Nn@ar(-.93,.10,-.35)*1.,-1);mG=np.maximum(mG,np.where(Pma>.5,(pal-.30)*.02,-1))  # palmo gommato
h+=np.where((Pma>.5)&(pal>.30),.00035*np.clip(np.sin(Y*2*PI/.0042)*np.sin((Z*.8+X)*2*PI/.0042)*2,-1,1),0)
# gambe: riga laterale, ginocchiera a coste, cuciture, cerniera alla caviglia
b=(leg>.5);dl=(abs(fg-1.62)-.40)*.062;mR=np.where(b&(Y<.80),np.maximum(mR,np.minimum(-dl,.05)),mR);cucitura(np.where(b&(Y<.84),dl,1),tL);cucitura(np.where(b&(Y<.84),(fg+1.62)*.06,1),tL)
kn=np.where(b,-(np.maximum(np.hypot(tL/.105,fg*.062/.058),abs(fg*.062)/.056)-1)*.058,-1);mG=np.maximum(mG,kn);bordo_(kn);cost=ss(.001,.004,kn);h+=cost*.0011*np.tanh(2.2*np.sin((tL+.35*(fg*.062)**2/.05)*2*PI/.0125));cav*=1-cost*.32*(.5-.5*np.tanh(2.2*np.sin((tL+.35*(fg*.062)**2/.05)*2*PI/.0125)))
cz=np.where(b&(tg>lg-.17)&(abs(fg)>2.4),(PI-abs(fg))*.045,1.);pt=np.sin(tg*2*PI/.0028);h+=ss(.0075,.0065,cz)*.0006+ss(.003,.0025,cz)*.0004*pt;cav*=1-.4*gau(cz-.0072,.0009)-ss(.003,.0025,cz)*(.3-.2*pt)
# cappuccio e viso
ov=OV(p)*.062;hd=ss(.35,.6,Pte);mB=np.where(hd>.5,ov,mB);h+=hd*(-.0009*ss(-.0012,.0012,ov))+hd*ss(-.011,-.009,ov)*ss(.002,-.001,ov)*.0007;cav*=1-hd*(.60*gau(ov-.0008,.0016)+.25*gau(ov+.0105,.0009));pel=hd*ss(0,.002,ov)
cucitura(np.where((hd>.5)&(ov<-.012),X-.0005,1.),Y+Z,1.,.0036);cucitura(np.where((hd>.5)&(ov<-.012),(abs(an+.0)-1.72)*.085,1.),Y,.8)
h=np.where(pel>.5,.00025*rumore(p*[420,420,420])+.0002*rumore(p*[160,160,160],2),h);cav=np.where(pel>.5,1-.10*np.clip(rumore(p*[300,300,300]),0,1),cav)
# macchie d'uso: sale, sfregature
uso=.5+.5*rumore(p*[9,9,9],7)*.8+.25*rumore(p*[38,38,38],8)+.2*rumore(p*[120,120,120],9)
def tela(v,riempi):
    a=np.full((AS,AS),riempi,np.float32);a[M]=v;return a
# dilata oltre i bordi delle isole
def dilata(a,m,n=10):
    a=a.copy();m=m.copy()
    for _ in range(n):
        for s,axx in((1,0),(-1,0),(1,1),(-1,1)):
            b=np.roll(a,s,axx);k=np.roll(m,s,axx)&~m;a[k]=b[k];m|=k
    return a
Hh=dilata(tela(h,0),M);mpp=1/(sc*kA);gx=np.gradient(Hh,axis=1)/mpp;gy=np.gradient(Hh,axis=0)/mpp;ri=np.sqrt(1+gx**2+gy**2);NX,NY=-gx/ri,-gy/ri;NX[~M]=0;NY[~M]=0;NX,NY=dilata(NX,M),dilata(NY,M);CA=dilata(tela(np.clip(cav,.1,1.15),1),M)
sd=lambda v:dilata(tela(np.clip(.5+v/.024,0,1),0),M);MR,MG,MB=sd(mR),sd(mG),sd(mB);US=dilata(tela(uso,.5),M)
# ---------- decalcomanie in fondo all'atlante: quadrante, schermo del computer, etichette, incisione
def disegna(w,h,f):im=Image.new('L',(w*2,h*2),255);D=ImageDraw.Draw(im);f(D,w*2,h*2);return np.asarray(im.resize((w,h),Image.LANCZOS),float)/255
def carattere(s):
    for n in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(n):return ImageFont.truetype(n,s)
    return ImageFont.load_default(s)
def quadrante(D,w,h):
    c=w/2;D.ellipse((4,4,w-4,h-4),fill=235);D.arc((26,26,w-26,h-26),135,190,fill=90,width=18)
    for i in range(37):
        a=math.radians(135+270*i/36);r=c-20;l=30 if i%6==0 else 15;D.line((c+math.cos(a)*r,c+math.sin(a)*r,c+math.cos(a)*(r-l),c+math.sin(a)*(r-l)),fill=15,width=6 if i%6==0 else 3)
        if i%6==0:D.text((c+math.cos(a)*(r-58),c+math.sin(a)*(r-58)),str(i//6*50),font=carattere(34),fill=15,anchor='mm')
    D.text((c,c+64),'bar',font=carattere(36),fill=40,anchor='mm');a=math.radians(135+270*.62);D.line((c-math.cos(a)*36,c-math.sin(a)*36,c+math.cos(a)*(c-70),c+math.sin(a)*(c-70)),fill=0,width=12);D.ellipse((c-20,c-20,c+20,c+20),fill=30)
def schermo(D,w,h):
    D.rectangle((0,0,w,h),fill=20);f=carattere(120);D.text((24,20),'24.6',font=f,fill=250);D.text((w-150,34),'m',font=carattere(60),fill=170);D.text((24,170),'18:42',font=carattere(76),fill=210);D.text((w-190,180),'17°',font=carattere(66),fill=180);D.rectangle((24,h-40,w-24,h-22),fill=70);D.rectangle((24,h-40,w*.66,h-22),fill=240)
def etichetta(D,w,h):
    D.rectangle((0,0,w,h),fill=255);D.rectangle((0,int(h*.30),w,int(h*.62)),fill=60);D.text((w/2,h*.46),'ARIA RESPIRABILE',font=carattere(52),fill=255,anchor='mm');D.text((w/2,h*.15),'M 25 x 2   10 L   232 BAR',font=carattere(32),fill=70,anchor='mm');D.text((w/2,h*.78),'COLLAUDO 2024   T.S. 1.5',font=carattere(32),fill=70,anchor='mm')
def incisione(D,w,h): # il kraken fra le onde, un veliero preso da un tentacolo, l'ancora e la cornice di cima
    k=h/400;D.rectangle((0,0,w,h),fill=168)
    for y in range(int(44*k),int(h-44*k),int(9*k)):D.line([(x,y+3*k*math.sin(x/w*40+y*.05)) for x in range(0,int(w)+20,20)],fill=126,width=max(1,int(2*k)))
    def stesa(P,W,c=236,b=48,g=7): # nastro in rilievo col contorno inciso
        P=np.array(P,float);t=np.gradient(P,axis=0);t/=np.maximum(np.hypot(*t.T),1e-6)[:,None];n=np.c_[-t[:,1],t[:,0]];W=np.asarray(W,float)[:,None]
        for q,f in((g*k,b),(0,c)):
            for i in range(len(P)-1):A=[P[i]+n[i]*(W[i]+q),P[i+1]+n[i+1]*(W[i+1]+q),P[i+1]-n[i+1]*(W[i+1]+q),P[i]-n[i]*(W[i]+q)];D.polygon([tuple(a) for a in A],fill=f);r=W[i][0]+q;D.ellipse((P[i][0]-r,P[i][1]-r,P[i][0]+r,P[i][1]+r),fill=f)
        return P,n,W
    cx=w/2
    def onde(y,a,f,c): # onde coi riccioli
        L=[(x,y+a*math.sin(x/w*2*PI*f)) for x in range(0,int(w)+8,8)];D.polygon(L+[(w,h),(0,h)],fill=c);D.line(L,fill=40,width=int(7*k))
    # veliero a sinistra
    vx,vy=w*.105,h*.60
    for dx,al,la in((-60,150,46),(0,196,58),(58,140,42)):
        D.line((vx+dx*k,vy,vx+dx*k,vy-al*k),fill=40,width=int(7*k))
        for g0,g1 in((.22,.52),(.56,.80),(.83,.97)):y0,y1=vy-al*k*g0,vy-al*k*g1;q=la*k*(1.15-g0*.6);D.polygon([(vx+dx*k-q,y0),(vx+dx*k-q*.80,y1),(vx+dx*k+q*.80,y1),(vx+dx*k+q,y0),(vx+dx*k,y0-9*k)],fill=240,outline=44,width=int(5*k))
    D.polygon([(vx-120*k,vy-26*k),(vx-96*k,vy+34*k),(vx+86*k,vy+34*k),(vx+140*k,vy-34*k),(vx+90*k,vy-8*k),(vx-90*k,vy-4*k)],fill=228,outline=40,width=int(6*k));D.line((vx-104*k,vy+12*k,vx+106*k,vy+10*k),fill=60,width=int(4*k))
    # ancora a destra
    ax,ay=w*.895,h*.50;D.line((ax,ay-92*k,ax,ay+96*k),fill=40,width=int(30*k));D.line((ax-52*k,ay-58*k,ax+52*k,ay-58*k),fill=40,width=int(26*k));D.arc((ax-92*k,ay-66*k,ax+92*k,ay+104*k),14,166,fill=40,width=int(32*k));D.ellipse((ax-28*k,ay-140*k,ax+28*k,ay-84*k),outline=40,width=int(20*k))
    D.line((ax,ay-90*k,ax,ay+92*k),fill=242,width=int(16*k));D.line((ax-48*k,ay-58*k,ax+48*k,ay-58*k),fill=242,width=int(13*k));D.arc((ax-86*k,ay-60*k,ax+86*k,ay+97*k),18,162,fill=242,width=int(18*k));D.ellipse((ax-22*k,ay-134*k,ax+22*k,ay-90*k),outline=242,width=int(9*k))
    for q in(-1,1):D.polygon([(ax+q*108*k,ay+22*k),(ax+q*62*k,ay+44*k),(ax+q*92*k,ay+78*k)],fill=242,outline=40,width=int(5*k))
    onde(h*.74,9*k,11,150)
    # tentacoli: arco in fuori e ricciolo a spirale
    for q in(-1,1):
        for bx,by,mx,my,sx,sy,R,g,W0 in((70,250,190,60,300,118,52,1,25),(60,280,330,330,455,246,46,-1,23),(40,300,170,372,262,292,40,-1,21),(46,240,110,40,176,92,34,1,19),(74,268,470,150,640,120,50,1,22)):
            a0=(-PI/2 if g>0 else PI/2);E=ar(cx+q*sx*k,sy*k);P0,P1=ar(cx+q*bx*k,by*k),ar(cx+q*mx*k,my*k);P2=E+ar(q*(-R)*k*.2,-g*R*k*1.0);t=np.linspace(0,1,40)[:,None];C=(1-t)**2*P0+2*t*(1-t)*P1+t**2*P2;u=np.linspace(0,1,70);an=u*1.75*2*PI;r=R*k*(1-u)**.75
            Sp=np.c_[E[0]+q*r*np.sin(an-.2),E[1]-g*r*np.cos(an-.2)];P=np.r_[C[:-1],Sp];n=len(P);W=W0*k*(1-np.linspace(0,1,n))**.80+2.2*k;P,nn,_=stesa(P,W)
            for i in range(6,n-16,3):s=-q*g;o=P[i]+nn[i]*W[i]*.50*s;z=W[i]*.34;D.ellipse((o[0]-z,o[1]-z,o[0]+z,o[1]+z),fill=150,outline=60,width=max(1,int(3*k)))
            for i in range(4,n-14,2):o=P[i]-nn[i]*W[i]*.55*(-q*g);D.line((o[0]-3*k,o[1],o[0]+3*k,o[1]),fill=196,width=int(3*k))
    # testa
    M=[(cx+math.cos(a)*(86-24*math.sin(a)*(math.sin(a)<0)*-1*.0)*k*(1-.30*max(0,-math.sin(a))**2),h*.50+math.sin(a)*(150 if math.sin(a)<0 else 92)*k) for a in np.linspace(0,2*PI,80)];D.polygon(M,fill=48);M2=[(cx+(a-cx)*.92,h*.50+(b-h*.50)*.95) for a,b in M];D.polygon(M2,fill=240)
    for q in(-1,1):
        D.polygon([(cx+q*40*k,h*.20),(cx+q*108*k,h*.17),(cx+q*72*k,h*.36)],fill=236,outline=48,width=int(6*k));D.ellipse((cx+q*42*k-22*k,h*.565-17*k,cx+q*42*k+22*k,h*.565+17*k),fill=250,outline=40,width=int(6*k));D.ellipse((cx+q*40*k-8*k,h*.565-14*k,cx+q*40*k+8*k,h*.565+14*k),fill=30);D.line((cx+q*70*k,h*.50,cx+q*18*k,h*.535),fill=40,width=int(9*k))
        for i in range(5):D.arc((cx+q*30*k-26*k,h*(.20+i*.055),cx+q*30*k+26*k,h*(.26+i*.055)),200,340,fill=170,width=int(4*k))
    for i in range(9):a=i*1.9;x,y=cx+math.cos(a)*(10+i*4.6)*k,h*.33+math.sin(a)*(8+i*4)*k;z=(4+i%3*2.4)*k;D.ellipse((x-z,y-z,x+z,y+z),outline=150,width=int(3*k))
    onde(h*.86,8*k,17,200)
    for i in range(17):x=(i+.25)*w/17;D.arc((x-18*k,h*.86-26*k,x+18*k,h*.86+10*k),160,420,fill=40,width=int(6*k))
    # cornice di cima ritorta
    for y in(20*k,h-20*k):
        D.line((0,y,w,y),fill=44,width=int(34*k));D.line((0,y,w,y),fill=226,width=int(22*k))
        for x in range(-20,int(w)+20,int(22*k)):D.line((x,y+11*k,x+20*k,y-11*k),fill=70,width=int(5*k))
DEC={}
def decal(n,x0,w,h,f,ril=0.):
    y0=ALT+16;im=disegna(w,h,f);a,b=int(y0*kA),int(x0*kA);im2=np.asarray(Image.fromarray((im*255).astype(np.uint8)).resize((int(w*kA),int(h*kA)),Image.LANCZOS),float)/255;CA[a:a+im2.shape[0],b:b+im2.shape[1]]=im2;DEC[n]=(x0/AT,y0/AT,w/AT,h/AT)
    if ril:g1=np.gradient(im2,axis=1)*ril;g0=np.gradient(im2,axis=0)*ril;r=np.sqrt(1+g1**2+g0**2);NX[a:a+im2.shape[0],b:b+im2.shape[1]]=-g1/r;NY[a:a+im2.shape[0],b:b+im2.shape[1]]=-g0/r
decal('quadrante',8,264,264,quadrante);decal('schermo',290,256,176,schermo);decal('etichetta',564,480,264,etichetta);decal('incisione',1060,980,200,incisione,2.6)
rgb=lambda *c:Image.fromarray((np.clip(np.stack(c,-1),0,1)*255+.5).astype(np.uint8))
IN=rgb(NX*.5+.5,NY*.5+.5,CA/1.15);IM=rgb(MR,MG,MB);IN.save(OUT+'/sub_n.webp',quality=88,method=6);IM.resize((AS//2,AS//2),Image.BOX).save(OUT+'/sub_m.webp',quality=86,method=6)
IN.resize((1000,1000)).save(TMP+'/atl_n.png');IM.resize((1000,1000)).save(TMP+'/atl_m.png');print({f:os.path.getsize(OUT+'/'+f)//1024 for f in('sub_n.webp','sub_m.webp')},'KB')
