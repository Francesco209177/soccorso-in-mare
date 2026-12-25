"""Rotore dell'elicottero da registrazioni CC0 -> suoni/mezzi.mp3 e tabella delle fette per src/suono_mezzi.js.
   python3 pipeline/suoni_mezzi.py CARTELLA_GREZZI   (dentro: 187678.mp3 e 500373.mp3, anteprime di freesound.org, vedi suoni/FONTI.txt)
Stesso formato delle altre strisce: schiocco a 0,1 s, fette separate da 80 ms, prima e dopo ogni giro la sua continuazione."""
import sys,subprocess,pathlib,json,numpy as np
SR=48000;GR=pathlib.Path(sys.argv[1]);D=pathlib.Path(__file__).resolve().parent.parent
car=lambda i:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(GR/f'{i}.mp3'),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def giro(x,a,durata,sf=.35):
    """trova la lunghezza che si ripete meglio attorno a quella chiesta e cuce la fine sull'inizio"""
    a=int(a*SR);m=int(durata*SR);w=int(sf*SR);A=x[a:a+w];b=None
    for L in range(int(m*.94),int(m*1.06),6):
        B=x[a+L:a+L+w];c=(A*B).sum()/np.sqrt((A*A).sum()*(B*B).sum()+1e-12)
        if b is None or c>b[0]:b=(c,L)
    c,L=b;y=x[a:a+L].copy();k=np.linspace(0,1,w);g=(np.sqrt(k),np.sqrt(1-k)) if c<.6 else (k,1-k);y[:w]=y[:w]*g[0]+x[a+L:a+L+w]*g[1];print('giro',round(L/SR,3),'s somiglianza',round(c,2));return y
def banda(x,hp=0,lp=0,o=2):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)
    if hp:X/=np.sqrt(1+(hp/np.maximum(f,1e-3))**(2*o))
    if lp:X/=np.sqrt(1+(f/lp)**(2*o))
    return np.fft.irfft(X,len(x))
liv=lambda x,db:x*(10**(db/20)/x.std())
e=car(187678);i=car(500373)
F=[('elE',liv(banda(giro(e,.05,5.0),28,9000),-15)),('elI',liv(banda(giro(i,12,7.5),30,8000),-17))]
P=int(.25*SR);out=[np.zeros(P)];t=0;out[0][int(.1*SR)]=.9;t=P;tab={}
for n,y in F:
    c=int(.12*SR);z=np.r_[y[-c:],y,y[:c]];s=int(.08*SR);tab[n]=[round((t+c)/SR,5),round(len(y)/SR,5),1];out+= [np.tanh(z*1.0),np.zeros(s)];t+=len(z)+s
x=np.concatenate(out);p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','112k',str(D/'suoni/mezzi.mp3')],input=x.astype(np.float32).tobytes(),check=True)
print(json.dumps(tab),(D/'suoni/mezzi.mp3').stat().st_size//1024,'KB')
