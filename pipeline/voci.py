"""Le voci della radio: legge l'elenco delle frasi (strumenti/frasi.cjs), le fa dire a voci italiane libere, le ripulisce e le impacchetta in voci.bin + voci.json.
   python3 pipeline/voci.py FRASI.json CARTELLA_MODELLI CARTELLA_LAVORO [parte/di]     registra (si puo' spezzare in piu' processi: 0/2, 1/2)
   python3 pipeline/voci.py FRASI.json CARTELLA_MODELLI CARTELLA_LAVORO pacco          mette insieme e scrive voci.bin e voci.json accanto a index.html
   Voci: Kokoro-82M (Apache-2.0), italiane if_sara e im_nicola, da sole o mescolate con un'altra per avere persone diverse. Servono kokoro_onnx, soundfile, numpy e ffmpeg. Nessun servizio in rete."""
import sys,json,hashlib,pathlib,subprocess,re
import numpy as np
FR,MOD,LAV,COSA=sys.argv[1],pathlib.Path(sys.argv[2]),pathlib.Path(sys.argv[3]),(sys.argv[4] if len(sys.argv)>4 else '0/1')
LAV.mkdir(parents=True,exist_ok=True);L=json.load(open(FR));SR=24000
# chi: ricetta della voce [(nome, peso)], velocita', mezzi toni in piu' o in meno
VOCI={'c':([('if_sara',1.)],1.0,0.),'m':([('if_sara',.52),('bf_emma',.48)],.98,-.6),'n':([('im_nicola',1.)],1.04,0.),'o':([('im_nicola',.60),('am_michael',.40)],1.02,-.4),
 'e':([('im_nicola',.56),('bm_george',.44)],1.0,-1.7),'i':([('im_nicola',.64),('am_puck',.36)],.98,.7)}
# come si leggono i nomi che un italiano legge male
DI=[('Skarvøy','Scàrvoi'),('Solveig','Sòlveg'),('Freya','Frèia'),('Albatro','Àlbatro'),('Zagara','Zàgara'),('El Pelicano','El Pelicàno'),('Consuelo','Consuèlo'),('La Milagrosa','La Milagròsa'),('Caracola','Caracòla'),('Baltica','Bàltica'),("sulla H","sull'acca"),('Ingrid','Ìngrid'),('mayday','mèidei')]
def dire(t):
    for a,b in DI:t=t.replace(a,b)
    return t
nome=lambda k:hashlib.sha1((k+repr(VOCI[k[0]])).encode()).hexdigest()[:16]
def pulisci(a):
    """toglie il silenzio prima e dopo, porta tutte le voci alla stessa forza, sfuma gli estremi"""
    a=a.astype(np.float32);e=np.convolve(np.abs(a),np.ones(480)/480,'same');s=np.where(e>max(.004,e.max()*.025))[0]
    if len(s):a=a[max(0,s[0]-960):s[-1]+2400]
    fr=a[:len(a)//480*480].reshape(-1,480);r=np.sqrt((fr**2).mean(1));r=r[r>r.max()*.15];a=a*(.115/max(1e-5,np.sqrt((r**2).mean())));a=np.tanh(a*1.05)/1.05
    n=120;a[:n]*=np.linspace(0,1,n);a[-720:]*=np.linspace(1,0,720);return a
def registra(i,n):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    import onnxruntime as ort
    o=ort.SessionOptions();o.intra_op_num_threads=2;k=Kokoro.from_session(ort.InferenceSession(str(MOD/'kokoro.onnx'),o,providers=['CPUExecutionProvider']),str(MOD/'voices.bin'))
    st={c:sum(k.get_voice_style(v)*p for v,p in r[0]) for c,r in VOCI.items()}
    for j,(ch,t) in enumerate(L):
        if j%n!=i:continue
        f=LAV/(nome(ch)+'.wav')
        if f.exists():continue
        ri,ve,mt=VOCI[ch[0]];p=2**(mt/12)
        # il tono si cambia rigiocando il campione piu' in fretta o piu' piano: si chiede alla voce di compensare la velocita'
        a,sr=k.create(dire(t),voice=st[ch[0]],speed=ve/p,lang='it');a=np.asarray(a)
        if mt:x=np.arange(0,len(a)-1,p);a=np.interp(x,np.arange(len(a)),a)
        sf.write(f,pulisci(a),sr);print(j,ch[0],round(len(a)/sr,2),t[:60],flush=True)
def pacco():
    import soundfile as sf
    B=bytearray();F={}
    for ch,t in L:
        w=LAV/(nome(ch)+'.wav');m=LAV/(nome(ch)+'.mp3')
        if not w.exists():raise SystemExit('manca '+t)
        if not m.exists():subprocess.run(['ffmpeg','-v','error','-y','-i',str(w),'-ac','1','-ar','24000','-c:a','libmp3lame','-b:a','32k','-write_xing','0','-id3v2_version','0','-map_metadata','-1',str(m)],check=True)
        b=m.read_bytes();F[ch]=[len(B),len(b),round(sf.info(str(w)).duration,2)];B+=b
    q=pathlib.Path(__file__).resolve().parent.parent;(q/'voci.bin').write_bytes(bytes(B));(q/'voci.json').write_text(json.dumps({'f':F},ensure_ascii=False,separators=(',',':')))
    print(len(F),'frasi,',round(sum(v[2] for v in F.values())/60,1),'minuti,',len(B)//1024,'KB')
pacco() if COSA=='pacco' else registra(*map(int,COSA.split('/')))
