#!/usr/bin/env python3
"""Scarica i dati pesanti (modelli, texture, suoni) dal deposito pubblico del gioco di pesca, sempre alla stessa versione, e li mette nella cartella del progetto.
   python3 strumenti/prendi_dati.py                 tutto quello che serve al gioco, tre mappe (circa 56 MB)
   python3 strumenti/prendi_dati.py base            solo la prima mappa (circa 38 MB)
   python3 strumenti/prendi_dati.py elenco          i gruppi disponibili
Si legge soltanto: quel deposito e' di un altro gioco e non va mai modificato. Ogni file si controlla con l'impronta in dati.json; quelli gia' a posto si saltano."""
import concurrent.futures as cf,hashlib,json,pathlib,subprocess,sys,time
Q=pathlib.Path(__file__).resolve().parent;D=Q.parent;J=json.loads((Q/'dati.json').read_text())
FONTI=[f"https://raw.githubusercontent.com/{J['deposito']}/{J['versione']}/",f"https://cdn.jsdelivr.net/gh/{J['deposito']}@{J['versione']}/",J['pagina']]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def prendi(n):
    p=D/n;h=J['impronte'][n]
    if p.exists() and sha(p)==h:return n,'c\'era'
    p.parent.mkdir(parents=True,exist_ok=True);t=p.with_name(p.name+'.parte')
    for giro in range(2):
        for f in FONTI:
            r=subprocess.run(['curl','-sSfL','--max-time','180','-o',str(t),f+n],capture_output=True,text=True)
            if r.returncode==0 and sha(t)==h:t.replace(p);return n,'preso'
        time.sleep(2+3*giro)
    t.unlink(missing_ok=True);return n,'NON PRESO: '+(r.stderr.strip() or 'impronta diversa')[:160]
if __name__=='__main__':
    g=sys.argv[1:] or ['base','nord','tropici']
    if g==['elenco']:
        for k,v in J['gruppi'].items():print(f"{k:12} {v['mb']:6.1f} MB  {v['cosa']}")
        sys.exit()
    nomi=sorted({n for k in g for n in J['gruppi'][k]['file']})
    with cf.ThreadPoolExecutor(6) as ex:R=list(ex.map(prendi,nomi))
    male=[x for x in R if x[1].startswith('NON')]
    for n,e in male:print(n,e)
    print(f"{len(R)-len(male)} file a posto su {len(R)}");sys.exit(1 if male else 0)
