"""Registrazioni libere (CC0 e pubblico dominio) -> suoni/*.mp3 + suoni/FONTI.txt + tabella delle fette in src/suono.js
   python3 -I src/suoni.py CARTELLA_GREZZI [gruppo ...]
CARTELLA_GREZZI contiene fsd/wav/<id>.wav, fsd/cc0.json (schede) e grezzi/nps_*.mp3; i file scaricati non stanno nel deposito, indirizzi in FONTI.txt.
Ogni mp3 e' una striscia di fette: comincia con uno schiocco a 0,1 s (serve a ritrovare lo sfasamento, diverso da un decodificatore all'altro), poi le fette separate da 80 ms di silenzio.
Le fette che girano in tondo hanno prima e dopo la propria continuazione, cosi' il giro non si sente."""
import sys,json,subprocess,pathlib,numpy as np
QUI=pathlib.Path(__file__).resolve().parent.parent;GR=pathlib.Path(sys.argv[1]).resolve();SR=48000
MEM={}
def carica(i):
    if i in MEM:return MEM[i]
    f=GR/('fsd/wav/%s.wav'%i) if str(i)[0].isdigit() else GR/('grezzi/%s.mp3'%i)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(np.float64);MEM[i]=x-x.mean();return MEM[i]
def banda(x,hp=0,lp=0,o=3):
    n=len(x);p=SR//4;y=np.pad(x,p,'reflect') if n>p else np.pad(x,p);X=np.fft.rfft(y);f=np.fft.rfftfreq(len(y),1/SR)
    if hp:X=X/np.sqrt(1+(hp/np.maximum(f,1e-3))**(2*o))
    if lp:X=X/np.sqrt(1+(f/lp)**(2*o))
    return np.fft.irfft(X,len(y))[p:p+n]
def pulisci(x,q=20,k=1.6,giu=.06):
    """toglie il fondo costante (vento, ronzii, grilli): soglia per banda presa dai momenti piu' quieti"""
    N=2048;H=512;w=np.hanning(N+1)[:-1];y=np.pad(x,(N,N+H));m=(len(y)-N)//H;F=np.fft.rfft(np.stack([y[i*H:i*H+N]*w for i in range(m)]),axis=1);A=np.abs(F);s=np.percentile(A[3:-4],q,axis=0)
    s=np.convolve(np.pad(s,2,'edge'),np.ones(5)/5,'valid');G=np.clip((A-k*s)/np.maximum(A,1e-9),giu,1)
    for _ in range(2):G[1:-1]=(G[:-2]+2*G[1:-1]+G[2:])/4
    G[:,1:-1]=(G[:,:-2]+2*G[:,1:-1]+G[:,2:])/4
    f=np.fft.irfft(F*G,N,axis=1)*w;o=np.zeros(len(y));d=np.zeros(len(y))
    for i in range(m):o[i*H:i*H+N]+=f[i];d[i*H:i*H+N]+=w*w
    return (o/np.maximum(d,1e-3))[N:N+len(x)]
def forza(x,fin=.05):
    h=max(1,min(len(x),int(fin*SR)));c=np.cumsum(np.concatenate([[0],x*x]));return np.sqrt((c[h:]-c[:-h]).max()/h+1e-12)
def morbido(x,t=.92):
    """limita i picchi con un ginocchio dolce, senza spianarli"""
    a=np.abs(x);s=t*.7;return np.where(a>s,np.sign(x)*(s+(t-s)*np.tanh((a-s)/(t-s))),x)
def sfuma(x,fi,fo):
    a=int(fi*SR);b=int(fo*SR);x=x.copy()
    if a:x[:a]*=np.sin(np.linspace(0,np.pi/2,a))**2
    if b:x[-b:]*=np.cos(np.linspace(0,np.pi/2,b))**2
    return x
db=lambda v:10**(v/20)
# ---- mattoni ----
def colpo(i,a,b,hp=60,lp=0,fi=.004,fo=.12,liv=-13,pul=0,q=20,rit=0):
    """una fetta che parte e finisce: livello uguale per tutte (valore efficace sui 50 ms piu' forti)"""
    x=carica(i)
    if pul:x=pulisci(x,q,pul)
    x=banda(x,hp,lp)[int(a*SR):int(b*SR)]
    if rit:x=x*np.exp(np.arange(len(x))/SR*rit)
    x=sfuma(x,fi,min(fo,len(x)/SR*.8));return dict(x=morbido(x*db(liv)/forza(x)),i=[i])
def tappeto(i,a,b,hp=40,lp=0,liv=-20,con=None,piano=0):
    """un pezzo lungo di fondo: ne vengono presi tratti a caso, sfumati nel gioco"""
    x=banda(carica(i),hp,lp)[int(a*SR):int(b*SR)];x=x/np.sqrt((x*x).mean());ii=[i]
    if con:
        j,c,hp2,lp2,k=con;y=banda(carica(j),hp2,lp2)[int(c*SR):];n=min(len(x),len(y));y=y[:n]/np.sqrt((y[:n]**2).mean());x=(x[:n]+k*y)/np.sqrt(1+k*k);ii.append(j)
    if piano: # toglie i dislivelli lenti della registrazione: a muoverli ci pensa il gioco
        q=480;m=len(x)//q;e=np.sqrt((x[:m*q].reshape(m,q)**2).mean(1));h=int(piano*SR/q);k=np.hanning(2*h+1);e=np.convolve(np.pad(e,h,'reflect'),k/k.sum(),'valid');x=x/np.interp(np.arange(len(x)),(np.arange(m)+.5)*q,e/e.mean())
    return dict(x=morbido(sfuma(x,.05,.05)*db(liv)),i=ii)
def anello(i,a,b,mn,mx,hp=30,lp=0,liv=-18,pul=0):
    """cerca il punto in cui la registrazione torna uguale a se stessa e la chiude in tondo"""
    x=carica(i)
    if pul:x=pulisci(x,20,pul)
    x=banda(x,hp,lp)[int(a*SR):int(b*SR)];w=int(.18*SR);best=(-9,0,0)
    for p in np.linspace(.02*SR,max(.02*SR,len(x)-mx*SR-w-1),14).astype(int):
        r=x[p:p+w];z=x[p+int(mn*SR):p+int(mx*SR)+w];n=1<<int(np.ceil(np.log2(len(z)+w)));c=np.fft.irfft(np.fft.rfft(z,n)*np.conj(np.fft.rfft(r,n)),n)[:max(1,len(z)-w)];s=np.cumsum(np.concatenate([[0],z*z]));e=np.sqrt((s[w:w+len(c)]-s[:len(c)])*(r*r).sum())+1e-9;c=c/e;k=int(c.argmax())
        if c[k]>best[0]:best=(c[k],p,k+int(mn*SR))
    c,p,L=best;y=x[p:p+L+w].copy();f=np.linspace(0,1,w);g=np.sqrt(np.maximum(1e-6,(1-f)**2+f**2+2*c*f*(1-f)));y[:w]=(y[:w]*f+y[L:L+w]*(1-f))/g;y=y[:L]
    y=y/np.sqrt((y*y).mean())*db(liv);return dict(x=morbido(y),i=[i],giro=1,somiglia=round(float(c),2))
def nota(i,m,dur,hp=40,lp=0,liv=-15,pizzico=0):
    """una nota vera: attacco preso com'e', la parte tenuta allungata con giunte dove i battiti delle ance tornano uguali"""
    x=banda(carica(i),hp,lp);a=int(np.argmax(np.abs(x)>np.abs(x).max()*.06));x=x[max(0,a-int(.004*SR)):]
    if pizzico:x=x[:int(.97*SR)];x=x*np.exp(np.arange(len(x))/SR*pizzico);return dict(x=morbido(sfuma(x,.002,.12)*db(liv)/forza(x)),i=[i],m=m)
    x=x[:len(x)-int(.03*SR)];w=int(.12*SR)
    while len(x)<dur*SR:
        r=x[-w:];z=x[int(.45*SR):len(x)-int(.15*SR)-w]
        if len(z)<w*2:break
        n=1<<int(np.ceil(np.log2(len(z)+w)));c=np.fft.irfft(np.fft.rfft(z,n)*np.conj(np.fft.rfft(r,n)),n)[:len(z)-w];s=np.cumsum(np.concatenate([[0],z*z]));c=c/(np.sqrt((s[w:w+len(c)]-s[:len(c)])*(r*r).sum())+1e-9);k=int(.45*SR)+int(c[:max(1,len(c)//2)].argmax());f=np.linspace(0,1,w);x=np.concatenate([x[:-w],x[-w:]*(1-f)+x[k:k+w]*f,x[k+w:]])
    x=x[:int(dur*SR)];return dict(x=morbido(sfuma(x,.004,.2)*db(liv)/forza(x,.2)),i=[i],m=m)
# ---- le fette ----
O='nps_588a7add-3839-4eb9-86f1-66cfd867224a'
G={
'mare':(32000,56,lambda:dict(
 largo=tappeto('82270',2.6,11.6,35,0,-19,piano=3),mosso=tappeto('222468',2.5,12.5,35,0,-19,piano=4),scia=tappeto('319220',1.5,11.5,110,0,-19,('184622',1,60,1200,.7)),
 gorgo=tappeto('350755',.5,10,70,0,-22),pioggia=tappeto('333509',12.5,20.5,250,0,-20,piano=2),tetto=tappeto('369492',2,11,90,0,-20,piano=3),vetro=tappeto('243774',4,10,900,0,-21),
 fi1=colpo('422866',.35,4.85,250,3000,.3,1.2,-16),fi2=colpo('422865',.15,3.7,250,3000,.2,.8,-16),fi3=colpo('422864',.2,4.7,250,3000,.2,1,-16))),
'acqua':(32000,64,lambda:dict(
 fr1=colpo('376799',.3,4.3,60,0,.25,1.2,-14),fr2=colpo('376799',4.8,8.4,60,0,.3,1.2,-14),fr3=colpo('376799',18.6,22.4,60,0,.12,1.3,-14),
 bq1=colpo('399652',2.2,4.6,80,0,.12,1,-14),bq2=colpo('399652',14.4,16.8,80,0,.2,1,-14),bq3=colpo('399652',20.6,23.4,80,0,.2,1.2,-14),
 se1=colpo('417752',.1,3.6,120,0,.02,1,-14),se2=colpo('417786',.15,3.1,120,0,.02,1,-14),se3=colpo('415670',.2,2.7,120,0,.02,.8,-14),
 re1=colpo('316579',0,1.85,80,0,.05,.6,-15),re2=colpo('316585',0,1.65,80,0,.05,.5,-15),re3=colpo('316584',0,1.2,80,0,.02,.3,-16),
 sp1=colpo('50623',.07,.52,150,0,.004,.15,-15),sp2=colpo('50623',4.2,4.62,150,0,.004,.15,-15),sp3=colpo('50623',5.39,5.9,150,0,.004,.15,-15),sp4=colpo('50623',12.02,12.75,150,0,.004,.2,-15),sp5=colpo('364701',2.2,3,150,0,.02,.3,-15),sp6=colpo('364701',4.1,4.95,150,0,.02,.3,-15),sp7=colpo('164595',.86,1.9,80,0,.004,.4,-15),
 go1=colpo('166958',.22,.5,400,0,.004,.08,-18),go2=colpo('166958',.57,1,400,0,.004,.08,-18),go3=colpo('166958',1.13,1.36,400,0,.004,.08,-18),go4=colpo('166958',1.4,1.85,400,0,.004,.1,-18),go5=colpo('42978',1.97,2.5,300,0,.004,.15,-18),go6=colpo('42978',4.39,4.7,300,0,.004,.1,-18),go7=colpo('386440',.64,.88,300,0,.004,.08,-18),go8=colpo('386440',3.22,3.46,300,0,.004,.08,-18),
 sc1=colpo('326954',.78,1.2,70,0,.002,.12,-13),sc2=colpo('326954',7.4,7.86,70,0,.002,.12,-13),sc3=colpo('326954',8.18,8.5,70,0,.002,.1,-13),sc4=colpo('326954',10.23,10.6,70,0,.002,.1,-13),sc5=colpo('326954',13.44,13.8,70,0,.002,.1,-13),sc6=colpo('166963',0,.38,70,0,.002,.1,-14),sc7=colpo('166971',0,.42,70,0,.002,.1,-14))),
'barca':(32000,64,lambda:dict(
 mo0=anello('186939',0,5.1,3.2,4.6,30,0,-18),mo1=anello('253606',2,25,4,6,30,0,-18),mo2=anello('186935',0,6.06,3.5,5.4,30,0,-18),
 avvio=colpo('398416',.05,2.7,45,0,.02,.9,-14),spegne=colpo('398416',10.7,13.2,45,0,.5,.6,-15),
 la1=colpo('73257',1.7,2.65,180,0,.06,.3,-15,1.5),la2=colpo('73257',5,5.65,180,0,.05,.25,-15,1.5),la3=colpo('73257',6.4,8.35,180,0,.08,.4,-15,1.5),la4=colpo('73257',9,10.55,180,0,.08,.4,-15,1.5),la5=colpo('73257',14.25,16.7,180,0,.1,.5,-15,1.5),la6=colpo('73257',16.95,19,180,0,.1,.5,-15,1.5),
 le1=colpo('377491',.84,1.25,70,0,.004,.15,-15,1.4),le2=colpo('377491',1.57,1.98,70,0,.004,.15,-15,1.4),le3=colpo('377491',3.3,3.58,70,0,.004,.1,-15,1.4),le4=colpo('377491',4.84,5.28,70,0,.004,.15,-15,1.4),le5=colpo('377491',5.6,5.98,70,0,.004,.15,-15,1.4),le6=colpo('377491',6.45,6.85,70,0,.004,.15,-15,1.4),le7=colpo('273466',1.1,3,110,0,.1,.4,-16,1.4),le8=colpo('273466',3,4.4,110,0,.08,.3,-16,1.4),le9=colpo('175410',.05,1.25,110,5000,.06,.3,-16),
 ct1=colpo('386173',.02,.66,150,0,.002,.2,-15),ct2=colpo('386172',0,.54,150,0,.002,.2,-15),ct3=colpo('386213',.03,.42,150,0,.002,.15,-15),ct4=colpo('394673',.6,1.9,120,0,.004,.5,-15,1.3),
 fe1=colpo('386214',0,.24,80,0,.001,.1,-14),fe2=colpo('386215',0,.28,80,0,.001,.1,-14),fe3=colpo('386218',0,.38,80,0,.001,.12,-14),fe4=colpo('386196',.14,.52,80,0,.002,.1,-14),fe5=colpo('263619',.42,.88,120,0,.002,.15,-14,1.4),fe6=colpo('14060',0,.36,60,0,.001,.12,-14),
 cs1=colpo('434333',6.14,7.5,200,0,.004,.3,-15),cs2=colpo('434333',11.44,12.7,200,0,.004,.3,-15),cs3=colpo('434333',14.3,15.7,200,0,.004,.3,-15),
 ve0=anello('395042',0,6.7,3,6.3,60,0,-18),ve1=anello('379125',.5,3.4,1.6,2.6,70,0,-19),ve2=anello('171510',3,15,2,3.2,200,0,-20),
 te1=colpo('50904',.2,1.28,140,0,.02,.12,-15,1.3),te2=colpo('50904',1.86,2.92,140,0,.02,.12,-15,1.3),te3=colpo('50903',.55,1.62,140,0,.02,.12,-15,1.3),
 pa1=colpo('275252',.76,1.1,50,0,.004,.12,-15),pa2=colpo('275252',1.33,1.72,50,0,.004,.12,-15),pa3=colpo('275252',2.03,2.42,50,0,.004,.12,-15),pa4=colpo('275252',2.7,3.05,50,0,.004,.12,-15),pa5=colpo('421134',0,.3,60,0,.002,.1,-15),
 ca1=colpo('349268',.26,.56,90,0,.002,.08,-14),ca2=colpo('349268',.53,1.02,90,0,.002,.2,-14),ca3=colpo('369106',0,.75,80,0,.001,.3,-14),
 tromba=colpo('398415',1.9,4.9,120,0,.05,.35,-13))),
'porto':(32000,56,lambda:dict(
 ga1=colpo('73497',0,3,700,0,.03,.3,-15,1.2),ga2=colpo('166703',.15,4.75,750,0,.05,.6,-15,1.5),ga3=colpo(O,.15,4.45,700,0,.08,.4,-15,1.6),ga4=colpo('207131',15.95,16.85,700,0,.03,.2,-15,1.4),ga5=colpo('207131',17.15,18.45,700,0,.04,.25,-15,1.4),ga6=colpo('207131',18.7,19.8,700,0,.04,.25,-15,1.4),ga7=colpo('207131',20.65,21.95,700,0,.04,.25,-15,1.4),ga8=colpo('331685',24.7,27.8,750,0,.1,.4,-15,1.5),
 cp1=colpo('57070',.97,7,150,5000,.002,2.5,-14,1.5,35),cp2=colpo('394657',3.66,5.75,300,0,.002,.7,-15,1.2),
 cn1=colpo('196127',.82,2.05,350,0,.01,.2,-14),cn2=colpo('196127',2.95,4.95,350,0,.01,.3,-14),cn3=colpo('196127',9.8,10.8,350,0,.01,.2,-14),
 mt=colpo('55057',3.8,11.3,110,0,1.5,2.5,-15),voci=tappeto('174229',3,13,160,0,-20,piano=2),riso=colpo('55061',.05,2.5,250,0,.15,.5,-15,1.2),
 risacca=tappeto('55041',5.6,17.6,120,0,-20),dri=tappeto('179905',.2,8.4,1100,0,-22))),
'tuoni':(24000,48,lambda:dict(
 tv1=colpo('178632',2.15,7.3,45,0,.003,1.8,-12),tv2=colpo('243778',.7,8.2,35,0,.01,2,-12),tv3=colpo('253953',.5,7.5,35,0,.02,2,-12),
 tm1=colpo('361772',14,21,35,0,.03,2,-13),tm2=colpo('325503',.5,7.6,35,0,.02,2,-13),
 tl1=colpo('414064',.4,3.2,28,0,.2,.6,-13),tl2=colpo('414064',4.2,8.6,28,0,.2,.8,-13),tl3=colpo('414064',8.9,12.4,28,0,.3,1,-13),tl4=colpo('234736',3.6,7.9,28,0,.6,1.5,-14))),
'note':(32000,64,lambda:dict(
 fa60=nota('333711',60,2.3,120),fa64=nota('333720',64,2.3,120),fa68=nota('333724',68,2.3,120),fa72=nota('333718',72,2.3,120),fa76=nota('333719',76,2.3,120),fa79=nota('333725',79,2.2,120),
 fb48=nota('333849',48,1.5,60),fb52=nota('333854',52,1.5,60),fb55=nota('333852',55,1.4,60),
 ch36=nota('399488',36,1,40,0,-15,2.2),ch43=nota('399506',43,1,40,0,-15,2),ch50=nota('399482',50,1,50,0,-15,1.8),ch60=nota('399494',60,1,60,0,-15,1.8),ch67=nota('399498',67,1,60,0,-15,1.8),ch74=nota('399480',74,1,60,0,-15,1.6))),
}
def striscia(nome):
    sr,kb,f=G[nome];fe=f();st=[np.zeros(int(.25*SR))];st[0][int(.1*SR)]=.95;pos=int(.25*SR);tab={};vuoto=np.zeros(int(.08*SR))
    for k,q in fe.items():
        x=q['x'];g=q.get('giro')
        if g:
            p=int(.12*SR);r=np.concatenate([x]*(1+p//len(x)));pre=r[-p:]*np.linspace(0,1,p)**.5;post=r[:p]*np.linspace(1,0,p)**.5;st+=[pre,x,post];pos+=p;tab[k]=[round(pos/SR,5),round(len(x)/SR,5),1];pos+=len(x)+p
        else:st.append(x);tab[k]=[round(pos/SR,4),round(len(x)/SR,4)];pos+=len(x)
        st.append(vuoto);pos+=len(vuoto);print('  %-8s %6.2f s %s'%(k,len(x)/SR,('somiglianza della giunta %.2f'%q['somiglia']) if g else ''),q['i'],flush=True)
    x=np.concatenate(st).astype(np.float32);out=QUI/'suoni'/(nome+'.mp3');out.parent.mkdir(exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-map_metadata','-1','-ar',str(sr),'-c:a','libmp3lame','-b:a','%dk'%kb,'-compression_level','0',str(out)],input=x.tobytes(),check=True)
    print(nome,'%.1f s'%(len(x)/SR),out.stat().st_size//1024,'KB',flush=True);return tab,sorted({str(i) for q in fe.values() for i in q['i']})
def main():
    T=GR/'tabella.json';tab=json.loads(T.read_text()) if T.exists() else {}
    for n in (sys.argv[2:] or list(G)):t,ids=striscia(n);tab[n]=dict(t=t,ids=ids)
    T.write_text(json.dumps(tab));tab={n:tab[n] for n in G if n in tab}
    r=lambda v:('%g'%v).replace('0.','.',1) if 0<v<1 else '%g'%v
    s='const FETTE={'+',\n '.join(n+':{'+','.join(k+':['+','.join(('%.5f'%a).rstrip('0').rstrip('.') for a in v)+']' for k,v in q['t'].items())+'}' for n,q in tab.items())+'};'
    p=QUI/'src/suono.js'
    if p.exists():
        j=p.read_text();a='/*FETTE*/';b='/*FINE FETTE*/'
        if a in j:j=j[:j.index(a)+len(a)]+'\n'+s+'\n'+j[j.index(b):];p.write_text(j);print('tabella scritta in src/suono.js')
    d=json.load(open(GR/'fsd/cc0.json'));L=['Suoni di Tempesta: da dove vengono','','Tutte le registrazioni sono libere: CC0 1.0 (dedicate al pubblico dominio dai loro autori) oppure opere del National Park Service degli Stati Uniti (pubblico dominio).','Le registrazioni CC0 sono state prese dalla raccolta FSD50K (https://zenodo.org/records/4060432), dove ogni clip porta la propria licenza: qui ci sono solo clip dichiarate CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/).','Tagliate, filtrate, livellate e unite in strisce con src/suoni.py. La musica e tutti gli altri suoni sono generati dal gioco.','']
    for n,q in tab.items():
        L+=['',n+'.mp3']
        for i in q['ids']:
            if i[0].isdigit():c=d[i];L.append('  %s, di %s. https://freesound.org/s/%s/  CC0 1.0'%(c['t'].strip(),c['u'],i))
            else:L.append('  Western gull (gabbiano), National Park Service. https://www.nps.gov/subjects/sound/sounds-western-gull.htm  https://www.nps.gov/nps-audiovideo/audiovideo/%s.mp3  pubblico dominio'%i.replace('nps_',''))
    (QUI/'suoni/FONTI.txt').write_text('\n'.join(L)+'\n');print('totale',sum(f.stat().st_size for f in (QUI/'suoni').glob('*.mp3'))//1024,'KB')
main()
