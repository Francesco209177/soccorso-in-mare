"""Suoni dell'aggiornamento (sott'acqua, bestie, guai, orchestra) -> suoni/sotto.mp3 bestie.mp3 guai.mp3 orchestra.mp3, tabella delle fette in src/suono2.js, coda di suoni/FONTI.txt
   python3 -I src/suoni2.py CARTELLA_GREZZI [gruppo ...]
Stesso metodo di suoni.py (ne usa i mattoni). suoni.py riscrive da capo FONTI.txt: dopo di lui va rilanciato questo. CARTELLA_GREZZI contiene fsd/wav/<id>.wav, fsd/cc0.json e grezzi/<nome>.mp3|wav (NOAA e National Park Service, indirizzi in fondo a questo file)."""
import sys,json,subprocess,pathlib,re,numpy as np
_p=pathlib.Path(__file__).resolve().parent;_s=(_p/'suoni.py').read_text();exec(compile(_s[:_s.rindex('main()')],'suoni.py','exec'))
_c=carica
def carica(i):
    if i in MEM or str(i)[0].isdigit():return _c(i)
    f=GR/('grezzi/%s.mp3'%i);f=f if f.exists() else GR/('grezzi/%s.wav'%i)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(np.float64);MEM[i]=x-x.mean();return MEM[i]
CASO=np.random.default_rng(7)
def velocita(x,r):
    """come cambiare i giri a un nastro: r>1 piu' veloce e piu' acuto"""
    if r>1:x=banda(x,0,SR*.46/r)
    return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x)
def pezzo(i,a,b,hp=60,lp=0,r=1,pul=0):
    x=carica(i)
    if pul:x=pulisci(x,20,pul)
    x=banda(x,hp,lp)[int(a*SR):int(b*SR)];return velocita(x,r) if r!=1 else x.copy()
def norma(x,liv=0,fin=.05):return x*db(liv)/forza(x,fin)
def somma(*q):
    """q=(segnale, ritardo s, guadagno)"""
    n=max(int(t*SR)+len(x) for x,t,g in q);o=np.zeros(n)
    for x,t,g in q:a=int(t*SR);o[a:a+len(x)]+=x*g
    return o
def fatto(x,ids,fi=.004,fo=.12,liv=-13,fin=.05,**k):x=sfuma(x,fi,min(fo,len(x)/SR*.8));return dict(x=morbido(x*db(liv)/forza(x,fin)),i=ids,**k)
def inspira(r,dur,s):
    """erogatore, aria che entra: respiro vero passato nel secondo stadio di ottone, con lo scatto della valvola all'inizio e alla fine"""
    x=norma(pezzo('394732',.27,1.95,260,9000,r));n=int(dur*SR);x=np.interp(np.linspace(0,len(x)-1,n),np.arange(len(x)),x);rn=np.random.default_rng(s);t=np.arange(int(.03*SR))/SR
    h=sum(g*np.exp(-t*v)*np.sin(6.2832*f*t+f) for f,v,g in((820,210,.8),(1710,170,1),(2630,190,.8),(4180,260,.5),(6100,330,.25)));w=norma(np.convolve(x,h)[:n]);so=norma(banda(rn.standard_normal(n),900,7000,2)*np.abs(x)**.5+.0);y=.5*x+.85*w+.35*so
    k=np.arange(n)/SR;y*=np.minimum(1,k/.07)*(1-.14*np.sin(6.2832*(27+4*np.sin(k*3))*k))*np.where(k>dur-.1,np.maximum(0,(dur-k)/.1)**.7,1)
    c=norma(pezzo('386207',.012,.05,900,0,.9),0,.004);return fatto(somma((y,.02,1),(c,0,.9),(c[::-1]*.6,dur-.06,.6)),['394732','386207'],.001,.04,-15,.2)
def espira(r,dur,s,da):
    """erogatore, aria che esce: un getto che si rompe in bolle grosse e poi in bolle sempre piu' piccole"""
    n=int(dur*SR);rn=np.random.default_rng(s);k=np.arange(n)/SR;a=norma(pezzo('420869',da,da+dur*r+.05,70,0,r))[:n];b=norma(pezzo('423959',.3+s*.35,.3+s*.35+dur*r*1.25+.05,70,0,r*1.25))[:n];g=norma(banda(rn.standard_normal(n),55,260,2))
    m=np.exp(-k/dur*1.5);y=a*m*1.0+b*(.5+.5*k/dur)*.9+g*np.exp(-k*3.2)*.8;y=somma((banda(y,60,2600)*(1-k/dur),0,1),(banda(y,140,4200)*(k/dur),0,1.1));y*=np.minimum(1,k/.035)*(1-(k/dur)**3);return fatto(y,['420869','423959'],.003,.25,-14,.2)
def frizione(liv=-16):
    """un secondo di frizione del mulinello: 44 scatti del cricchetto, appena irregolari, con la cassa del rocchetto che risuona; cambiando i giri canta piu' alto"""
    c=norma(pezzo('386207',.014,.036,700,0,1),0,.004);n=SR;o=np.zeros(2*n);rn=np.random.default_rng(3)
    for i in range(44):
        a=int((i+rn.normal(0,.035))/44*n)%n;q=velocita(c,1+rn.normal(0,.05))*(.8+.2*np.cos(i*.7))*rn.uniform(.8,1.1);o[a:a+len(q)]+=q
    o[:n]+=o[n:];o=o[:n];t=np.arange(int(.012*SR))/SR;h=np.exp(-t*420)*(np.sin(6.2832*1430*t)+.7*np.sin(6.2832*2210*t));w=np.fft.irfft(np.fft.rfft(o)*np.fft.rfft(h,n),n);y=o/np.abs(o).max()+.9*w/np.abs(w).max();return dict(x=morbido(y/np.sqrt((y*y).mean())*db(liv)),i=['386207'],giro=1,somiglia=1)
def arco(i,a,dur,liv=-16,fi=.05,fo=.35,hp=30,lp=0,pul=0):
    """una nota tenuta d'orchestra"""
    x=carica(i)
    if pul:x=pulisci(x,12,pul)
    return fatto(banda(x,hp,lp)[int(a*SR):int((a+dur)*SR)],[i],fi,fo,liv,.3)
G2={
'sotto':(32000,56,lambda:dict(
 xi1=inspira(1,1.15,1),xi2=inspira(1.07,1.05,2),xi3=inspira(.94,1.25,3),xi4=inspira(1.2,.62,4),xi5=inspira(1.28,.55,5),
 xe1=espira(.72,1.9,1,1.7),xe2=espira(.8,1.7,2,4.2),xe3=espira(.66,2.1,3,6.6),xe4=espira(.95,.95,4,2.9),xe5=espira(1.02,.85,5,8.2),
 xb1=colpo('239044',1.1,2.2,90,5000,.05,.4,-15),xb2=colpo('239044',4.9,5.9,90,5000,.04,.4,-15),xb3=colpo('410792',.75,1.7,90,5000,.05,.35,-15),xb4=colpo('410792',2.6,3.5,90,5000,.05,.35,-15),xb5=colpo('411761',.15,1.3,90,5000,.05,.4,-15),xb6=colpo('411761',7.9,9,90,5000,.05,.4,-15),
 xg1=fatto(pezzo('420869',2,4.2,50,4200,.75),['420869'],.08,.8,-13),xg2=fatto(pezzo('420869',6.2,8.2,50,4200,.7),['420869'],.08,.8,-13),
 xs1=fatto(somma((norma(pezzo('394185',.03,.3,70,0,.82)),0,1),(norma(pezzo('418229',.68,1.05,200,0,1)),.004,.35),(norma(pezzo('395361',.02,.5,35,500,1.1)),.0,.55)),['394185','418229','395361'],.002,.2,-12),
 xs2=fatto(somma((norma(pezzo('394178',.02,.35,60,0,.7)),0,1),(norma(pezzo('418229',.68,1.05,200,0,.85)),.004,.35),(norma(pezzo('395361',.02,.6,35,500,.9)),.0,.7)),['394178','418229','395361'],.002,.25,-12),
 xr1=colpo('386207',0,.26,300,0,.002,.06,-16),xr2=colpo('418229',.42,1.02,200,0,.02,.2,-16),xr3=colpo('386203',0,.24,300,0,.002,.08,-16),
 xc1=fatto(somma((norma(pezzo('395361',.04,.5,40,3500,1)),0,1),(norma(pezzo('326954',.78,1.2,70,6000,.6)),.0,.8)),['395361','326954'],.002,.2,-12),xc2=fatto(somma((norma(pezzo('133282',.14,.6,40,4000,.9)),0,1),(norma(pezzo('326954',7.4,7.86,70,6000,.55)),.0,.8)),['133282','326954'],.002,.2,-12),xc3=fatto(somma((norma(pezzo('389665',.5,1.0,40,4000,.8)),0,1),(norma(pezzo('326954',10.23,10.6,70,6000,.6)),.01,.8)),['389665','326954'],.002,.2,-12),
 xo1=colpo('249811',.55,1.5,120,9000,.004,.15,-14),xo2=colpo('249811',2.54,2.85,120,9000,.004,.15,-14),xo3=colpo('249811',3.4,4.2,120,9000,.004,.15,-14),
 xh1=fatto(pezzo('433749',.33,.8,150,0,.5),['433749'],.02,.15,-15),xh2=fatto(pezzo('402464',1.1,2.6,60,6000,.8,1.3),['402464'],.05,.3,-15),xh3=colpo('402464',6.19,6.5,45,0,.004,.2,-13),
 xm1=colpo('395824',.36,1.35,300,0,.05,.4,-16),xm2=colpo('336580',.06,.36,300,0,.003,.1,-16),xm3=colpo('336580',.38,.62,300,0,.003,.1,-16),xm4=colpo('391942',1.25,1.7,250,8500,.01,.15,-16),
 xl1=fatto(pezzo('172407',.2,5.4,120,0,.62),['172407'],.6,1.6,-17),xl2=fatto(pezzo('264159',.05,1.55,200,0,.45),['264159'],.2,.8,-17),
 xk1=colpo('pmel_castagnole',2.55,3.1,60,1900,.02,.15,-15),xk2=colpo('pmel_castagnole',10.2,10.8,60,1900,.02,.15,-15),xk3=colpo('pmel_castagnole',18.2,18.9,60,1900,.02,.2,-15))),
'bestie':(24000,48,lambda:dict(
 yr1=colpo('nps_foca',6.05,8.9,45,2500,.15,.7,-13,1.5),yr2=colpo('nps_foca',12.2,15.4,45,2500,.3,.8,-13,1.5),yr3=fatto(pezzo('326743',3.36,5.2,45,0,.8),['326743'],.03,.6,-13),yr4=fatto(pezzo('270383',3.4,4.7,45,0,.8),['270383'],.06,.4,-13),yr5=fatto(pezzo('261336',.3,1.6,45,0,.85),['261336'],.05,.4,-13),
 ys1=colpo('320345',2.95,5.2,500,0,.05,1.2,-16),ys2=fatto(pezzo('noaa_foca',2.35,3.4,200,0,.9),['noaa_foca'],.05,.35,-15),
 yc1=colpo('noaa_canto',6.4,10.9,45,0,.25,.6,-14),yc2=colpo('noaa_canto',17.1,18.9,60,0,.15,.4,-14),yc3=colpo('noaa_canto',1.5,3.6,90,0,.2,.6,-15),yc4=colpo('noaa_canto',13.2,15.3,90,0,.15,.5,-15),yc5=colpo('nps_gobba1',13.3,17.4,60,2500,.4,1,-14,1.5),
 yk1=colpo('noaa_capodoglio',.12,.95,900,0,.005,.05,-17,1.3),yk2=colpo('noaa_capodoglio',2.05,3.05,900,0,.005,.05,-17,1.5),
 yb1=fatto(pezzo('nps_soffio',7.55,9.2,60,0,1,1.4),['nps_soffio'],.06,.6,-14),yf1=colpo('noaa_comune',3.05,4.4,20,400,.02,.5,-13),
 yv1=fatto(pezzo('418853',.92,1.35,70,0,.55),['418853'],.02,.25,-15),yv2=fatto(pezzo('418853',1.9,2.25,70,0,.5),['418853'],.02,.25,-15),yv3=fatto(pezzo('418853',2.77,3.2,70,0,.6),['418853'],.02,.25,-15))),
'guai':(32000,56,lambda:dict(
 ze1=colpo('396240',.25,1.05,90,0,.002,.1,-14),ze2=colpo('396240',1.5,2.1,90,0,.002,.1,-14),ze3=colpo('396240',2.55,3.25,90,0,.002,.1,-14),ze4=colpo('234882',.93,1.05,200,0,.001,.05,-15),zh=anello('341612',.3,3.6,1.2,2.4,45,0,-19),
 zb1=colpo('186951',0,1.8,28,0,.001,.8,-12),zb2=fatto(pezzo('258195',0,2.6,25,0,.8),['258195'],.004,1.4,-12),zb3=fatto(pezzo('397986',0,.95,28,0,.7),['397986'],.002,.6,-12),zb4=colpo('430977',0,3.4,28,0,.002,1.6,-12),
 zv=tappeto('256862',4,14,40,0,-19,piano=1.5),zg=tappeto('422655',9.4,15,60,7000,-20,piano=1.5),zf=tappeto('394754',2,10,60,0,-20,('400407',0,700,0,.5)),zq=tappeto('188728',1.1,5.4,120,0,-20),zt=tappeto('371717',2.5,9.5,150,0,-20,piano=2),
 zi1=colpo('386379',0,.6,60,0,.002,.35,-14),zc1=colpo('409740',.6,2.6,700,0,.05,.3,-18),
 zu1=colpo('137028',.05,.42,70,5000,.01,.1,-14),zu2=colpo('137028',.42,.95,70,5000,.01,.12,-14),zp1=fatto(pezzo('386359',.86,1.2,90,0,.7),['386359'],.04,.15,-15),zp2=fatto(pezzo('386359',1.52,1.86,90,0,.62),['386359'],.04,.15,-15),
 zl1=colpo('144890',1.03,1.7,70,0,.003,.3,-13),zl2=colpo('164472',.12,.5,70,0,.002,.15,-13),zl3=colpo('354097',.25,2.2,90,0,.01,.4,-14),
 zs1=fatto(pezzo('265754',.3,2,70,0,.7),['265754'],.04,.4,-15),zs2=fatto(pezzo('265754',4.6,6.2,70,0,.65),['265754'],.04,.4,-15),zs3=fatto(pezzo('265754',8.7,10.4,70,0,.72),['265754'],.04,.4,-15),
 zw1=colpo('402238',.1,1.3,70,0,.04,.5,-15),zw2=colpo('425694',.05,.6,120,0,.01,.2,-15),zw3=colpo('395342',.02,.3,100,0,.02,.1,-15),
 zr1=colpo('394099',.12,.55,100,0,.002,.2,-14),zr2=colpo('340293',0,1.1,70,0,.001,.5,-14),
 zm=frizione(),zn=anello('336328',.5,8,1.2,2.4,150,0,-20))),
'orchestra':(32000,64,lambda:dict(
 vc36=arco('372817',2.2,3.6),vc47=arco('372815',.5,3.4),vc50=arco('372819',1.2,3.6),vc53=arco('372824',.7,3.4),vc65=arco('374462',.6,3.2),vc74=arco('372820',.6,3.2),
 vs36=colpo('372778',.01,1,35,0,.002,.3,-14),vs50=colpo('372767',.01,.7,60,0,.002,.25,-14),vt40=arco('372860',1,3,-17,.1,.3),vt60=arco('372857',1,3,-17,.1,.3),
 co50=arco('373269',.06,3.4,-16,.02,.5),co57=arco('373261',.03,3.4,-16,.02,.5),tu34=arco('374265',.08,3,-15,.02,.4),tu50=arco('374269',.1,3,-15,.02,.4),
 ar38=arco('373564',.04,2.4,-15,.002,1),ar45=arco('373555',.03,2.4,-15,.002,1),ar62=arco('373565',.02,2.3,-15,.002,1),ar69=arco('373556',.015,2,-15,.002,.9),ar76=arco('373568',.02,1.8,-15,.002,.8),ar86=arco('373566',.015,1.5,-16,.002,.7),
 ti34=colpo('373919',0,1.7,30,0,.001,.8,-13),tr42=arco('373943',4,3.2,-17,.3,.5),gg=arco('375533',.05,4.2,-15,.003,2.2),cy=arco('375519',.6,5.6,-17,.4,1.4,200),gl96=arco('373365',0,1.4,-17,.001,.8),bt=arco('375595',.02,2.2,-18,.002,1.2,600,0,1.2))),
}
MARE={'nps_foca':('Harbor seal roaring in quiet conditions, idrofono','National Park Service, Glacier Bay','https://www.nps.gov/glba/learn/nature/upload/HASE_in_quiet_2020Aug07_1631-2.mp3'),'nps_soffio':('Humpback whale wheezeblow, idrofono','National Park Service, Glacier Bay','https://www.nps.gov/glba/learn/nature/upload/Humpback_whale_wheezeblow_etc_20Sep01-1029.mp3'),
 'nps_gobba1':('Humpback whale vocalizations, idrofono','National Park Service, Glacier Bay','https://www.nps.gov/nps-audiovideo/audiovideo/b8fc6195-c16f-4508-ba6a-9cb527a85cb2.mp3'),
 'noaa_canto':('Humpback whale song','NOAA Fisheries, Passive Acoustics Group','https://www.fisheries.noaa.gov/s3/2023-04/Meno-song-NOAA-PAGroup-13-humpback-clip.mp3'),'noaa_capodoglio':('Sperm whale clicks','NOAA Fisheries, Passive Acoustics Group','https://www.fisheries.noaa.gov/s3/2023-04/Phma-clicks-NOAA-PAGroup-01-sperm-clip.mp3'),
 'noaa_comune':('Fin whale song, 5x','NOAA Fisheries, Passive Acoustics Group','https://www.fisheries.noaa.gov/s3/2023-04/Baph-song-NOAA-PAGroup-05-x5speed-fin-clip.mp3'),'noaa_foca':('Harbor seal roar','NOAA Fisheries, Passive Acoustics Group','https://www.fisheries.noaa.gov/s3/2023-06/Phvi-roar-NOAA-PAGroup-01-harbor-seal-clip.wav'),
 'pmel_castagnole':('Damselfish, American Samoa hydrophone','NOAA Pacific Marine Environmental Laboratory','https://www.pmel.noaa.gov/acoustics/multimedia/Damselfish%20Clip_American%20Samoa%20Hydrophone.wav')}
def main2():
    G.update(G2);T=GR/'tabella2.json';tab=json.loads(T.read_text()) if T.exists() else {}
    for n in (sys.argv[2:] or list(G2)):t,ids=striscia(n);tab[n]=dict(t=t,ids=ids)
    T.write_text(json.dumps(tab));tab={n:tab[n] for n in G2 if n in tab}
    s='const FETTE2={'+',\n '.join(n+':{'+','.join(k+':['+','.join(('%.5f'%a).rstrip('0').rstrip('.') for a in v)+']' for k,v in q['t'].items())+'}' for n,q in tab.items())+'};'
    p=QUI/'src/suono2.js'
    if p.exists():
        j=p.read_text();a='/*FETTE2*/';b='/*FINE FETTE2*/'
        if a in j:j=j[:j.index(a)+len(a)]+'\n'+s+'\n'+j[j.index(b):];p.write_text(j);print('tabella scritta in src/suono2.js')
    d=json.load(open(GR/'fsd/cc0.json'));F=QUI/'suoni/FONTI.txt';t=F.read_text();m='\nAggiornamento: sott\'acqua, bestie, guai, orchestra';t=t[:t.index(m)] if m in t else t;L=[m.strip('\n'),'Strisce preparate con src/suoni2.py. CC0 1.0 da FSD50K come sopra; le registrazioni subacquee sono opere del governo degli Stati Uniti (NOAA e National Park Service), pubblico dominio.','Gli strumenti di orchestra.mp3 vengono dalla raccolta CC0 di Samulis (Versilian Community Sample Library).']
    for n,q in tab.items():
        L+=['',n+'.mp3']
        for i in q['ids']:
            if i[0].isdigit():c=d[i];L.append('  %s, di %s. https://freesound.org/s/%s/  CC0 1.0'%(c['t'].strip(),c['u'],i))
            else:L.append('  %s, %s. %s  pubblico dominio'%MARE[i])
    F.write_text(t.rstrip('\n')+'\n\n'+'\n'.join(L)+'\n');print('totale',sum((QUI/'suoni'/(n+'.mp3')).stat().st_size for n in G2 if (QUI/'suoni'/(n+'.mp3')).exists())//1024,'KB')
if __name__=='__main__':main2()
