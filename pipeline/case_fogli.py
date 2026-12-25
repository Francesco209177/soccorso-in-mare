"""Disposizione dei cinque fogli dipinti del paese: la leggono tex_case.py (che li disegna) e porto_case.py (che li mette sui muri). Pixel su 512, y dall'alto."""
# cornici dipinte: mezza finestra per riquadro (x=0 asse della finestra, x=1 m bordo), alta un piano; vano: mezza larghezza .5, da .95 a 2.45 su 3.1 m
CO_NOMI=['semplice','timpano','curvo','barocco','architrave','arco','bugne','calce'];CO_L,CO_H=1.,3.1;CO_VX,CO_V0,CO_V1=.5,.95,2.45
def co_u(k,x):  # x in metri dall'asse, 0..1: i riquadri si alternano specchiati, cosi' gli assi si toccano
    j=k%4;x=min(max(x,.004),.996);return (j+x)/4 if j%2==0 else (j+1-x)/4
def co_v(k,y):return 1-((k//4)+1-min(max(y/CO_H,.004),.996))/2
# fasce ripetibili in orizzontale: nome -> (y0,y1) dall'alto; 512 pixel = 4.3 m
FA_M=4.3;FA={};_y=1
for _n,_h in(('marca',26),('greca',44),('onda',44),('dentelli',48),('girali',56),('festoni',56),('bugne',96),('punte',48),('cantone',62)):FA[_n]=(_y,_y+_h);_y+=_h+3
# ritagli: il contorno e' nel secondo foglio
RI=dict(balaustra=(0,0,512,88),ghisa=(0,90,512,206),foglie=(0,208,512,312),cancello=(0,314,112,512),cascata=(114,314,242,512),grata=(244,314,340,440),antenna=(244,444,340,512),gerani=(342,314,512,410),fico=(342,412,426,512),agave=(428,412,512,512))
# suoli: risseu neutro (sopra) e creuza con la guida di mattoni (sotto); 512 pixel = 4 m
SU=dict(risseu=(0,0,512,254),creuza=(0,258,512,512))
# cartelli e figure, con i loro colori
CA=dict(meridiana=(0,0,150,176),madonna=(152,0,250,140),stemma=(252,0,350,128),orologio=(352,0,512,160),
 osteria=(0,178,200,218),barbiere=(202,162,350,196),farmacia=(202,198,350,232),libreria=(0,220,200,254),posta=(352,162,512,198),municipio=(0,256,300,296),fondaco=(302,234,512,268),marinai=(302,270,512,304),pesca=(0,298,200,334),bagni=(202,306,350,340),
 lapide=(0,336,150,410),calata=(152,342,270,376),vico=(152,378,270,412),avvisi=(272,342,392,440),manifesto=(394,306,452,392),manifesto2=(454,306,512,392),menu=(394,394,440,460),contatore=(442,394,480,440),lettere=(482,394,512,436),numeri=(0,412,150,442),sfiato=(152,414,184,446),campanelli=(186,414,206,446),citofono=(208,414,228,446),bandiera=(394,462,474,512),santo=(0,444,64,512),santa=(66,444,130,512),pescatori=(132,448,392,488),oliva=(272,490,392,512),vino=(132,490,270,512))
