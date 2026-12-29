#!/usr/bin/env python3
"""Prepara la cartella sito/ da pubblicare (GitHub Pages o qualsiasi spazio web): solo quello che serve per giocare, percorsi relativi, nessun servizio esterno.
   python3 src/build.py && python3 strumenti/sito.py      poi si carica il contenuto di sito/ nel deposito del gioco NUOVO (mai in quello del gioco di pesca)"""
import pathlib,re,shutil,sys
D=pathlib.Path(__file__).resolve().parent.parent;S=D/'sito'
h=(D/'index.html').read_text(encoding='utf-8')
fuori=[u for u in re.findall(r'https?://[^\s"\'`)]+',h) if 'www.w3.org' not in u]
if fuori:sys.exit('la pagina cita indirizzi esterni: '+', '.join(sorted(set(fuori))[:5]))
shutil.rmtree(S,ignore_errors=True);S.mkdir()
NO={'boat.json','barchetta.json','cab_c.webp','cab_n.webp','braccia.json','um_capitano.json','um_capitano_c.webp','um_capitano_p.webp','um_capitano_pn.webp','um_capitano_v.webp','um_capitano_vn.webp'}  # roba della base che il gioco non carica piu'
for f in sorted(D.iterdir()):
    if f.is_file() and f.name not in NO and f.suffix in('.html','.json','.webp','.jpg','.png','.woff2','.bin'):shutil.copy(f,S/f.name)
for c in('librerie','suoni','gente','prova'):shutil.copytree(D/c,S/c)
shutil.copy(D/'LICENZE.md',S/'LICENZE.md');(S/'.nojekyll').write_text('');shutil.copy(D/'README.md',S/'README.md')
n=[x for x in S.rglob('*') if x.is_file()];print(len(n),'file',round(sum(x.stat().st_size for x in n)/1e6,1),'MB in',S)
