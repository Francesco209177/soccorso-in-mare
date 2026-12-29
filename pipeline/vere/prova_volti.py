"""prova_volti.py CARTELLA nomi [capelli]: fotografa i volti da vicino"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from corpo import *;from foto import *;from volti import *;from PIL import Image
OUT,NN=sys.argv[1],sys.argv[2].split(',');CAP=sys.argv[3].split(',') if len(sys.argv)>3 else [None];TMP=OUT+'/tmp_';hx=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))
for n in NN:
    v=VOLTI[n];f,h=CORPI[n[0]];c=Corpo(f,v['viso']).scheletro(h);a=0
    for s,w in v['pelli']:a=a+np.asarray(Image.open(materiale(trova(s,'mhmat','skins'))[0]['diffuseTexture']).convert('RGB').resize((2048,2048)),'f4')*w
    p=f'{TMP}{n}.png';Image.fromarray(np.clip(a*np.array(v['tinta']),0,255).astype('u1')).save(p);m=c.metri
    for q in CAP:
        st=Studio(int(os.environ.get('CA','14')));cp=q or v['cap'];O=lambda k,z,mt,mo=0:st.ogg(k,m(c.riposo(z.V,z.W,z.F,mo)),z.F,z.U,z.FU,mt)
        st.ogg('pelle',m(c.riposo(c.V0,c.W,c.F)),c.F,c.U,c.FU,st.mat('pelle',p,ru=.48,sss=.25))
        e=c.pezzo('high-poly');d=os.path.dirname(trova('high-poly','mhclo'));O('occhi',e,st.mat('occhi',f'{d}/../materials/{v["iride"]}_eye.png',1,ru=.05))
        l=c.pezzo('eyelashes02');O('ciglia',l,st.mat('ciglia',l.mat[0]['diffuseTexture'],1,col=(.02,.015,.012)))
        s=c.pezzo(v['sop']);t=st.mat('sop',s.mat[0]['diffuseTexture'],1);b=t.node_tree.nodes['Principled BSDF'];[t.node_tree.links.remove(k) for k in list(b.inputs['Base Color'].links)];b.inputs['Base Color'].default_value=(*[x*.45 for x in v['csop']],1);O('sop',s,t)
        if cp and cp!='-':
            k=c.pezzo(cp,'hair');col=hx(v['ccap']);al=np.asarray(Image.open(k.mat[0]['diffuseTexture']).convert('RGBA').resize((256,256)),'f4')/255;w=al[...,3]>.5;me=(al[...,:3][w]**2.2).mean(0) if w.any() else np.ones(3);O('cap',k,st.mat('cap',k.mat[0]['diffuseTexture'],1,ru=.45,tinta=tuple(min(6,x/max(y,.004)) for x,y in zip(col,me))))
        yo=m(c.osso['eye.L'][0])[1];st.scatta(f'{OUT}/fa_{n}{"_"+cp if q else ""}.jpg',(.24,yo+.02,.86),(0,yo-.035,.01),58,int(os.environ.get('LA','520')),int(os.environ.get('LA','520'))*6//5)
