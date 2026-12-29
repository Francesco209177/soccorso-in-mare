"""Costruisce index.html: motore (index.src.html) + stili, pannelli e moduli. Uso: python3 src/build.py
Tutti i moduli finiscono nello stesso <script type="module">: niente import/export fra loro, niente nomi doppi a livello alto."""
import json,pathlib
MODULI=('barca.js','boschi.js','porto.js','tropici.js','flotta.js','corpi.js','vita.js','pescatori.js','persone.js','andatura.js','naufraghi.js','plancia.js','suono.js','braccia.js','pezzi.js','umano.js','quadri.js','mezzi.js','vere.js','figure.js','vedetta.js','base.js','soccorso.js','elicottero.js','scaletta.js','recupero.js','suono_mezzi.js','leggeri.js','sbarco.js','gioco.js','indizi.js','storie.js','chiamate.js','carriera.js','ritorno.js','voci.js','scuola.js','piedi.js','turno.js','gradi.js','lobby.js','prova.js')
STILI=('gioco.css','lobby.css')
PANNELLI=('gioco.html',)
d=pathlib.Path(__file__).resolve().parent
leggi=lambda l:''.join((d/n).read_text(encoding='utf-8') for n in l)
s=(d/'index.src.html').read_text(encoding='utf-8')
dati=json.dumps(json.loads((d/'mondi_dati.json').read_text(encoding='utf-8')),separators=(',',':'))
def metti(s,segno,testo):
    assert s.count(segno)==1,f'{segno!r} compare {s.count(segno)} volte'
    return s.replace(segno,testo)
s=metti(s,'/*MONDI*/\n',(d/'mondi.js').read_text(encoding='utf-8').replace('/*MONDI_DATI*/{}',dati))
s=metti(s,'/*GIOCOCSS*/\n',leggi(STILI));s=metti(s,'<!--GIOCO-->\n',leggi(PANNELLI));s=metti(s,'/*GIOCO*/\n',leggi(MODULI))
(d.parent/'index.html').write_text(s,encoding='utf-8');print('index.html',len(s)//1024,'KB')
# la pagina di prova: la stessa, una cartella piu' in la', con un altro salvataggio e il pannello dei comandi
pr=metti(s,'<head>','<head>\n<base href="../">\n<script>window.__cfg={salva:"soccorso_prova",prova:1}</script>');(d.parent/'prova').mkdir(exist_ok=True);(d.parent/'prova'/'index.html').write_text(pr,encoding='utf-8')
