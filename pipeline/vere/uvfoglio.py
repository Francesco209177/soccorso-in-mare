import sys;sys.path.insert(0,'.')
from corpo import *;from PIL import Image,ImageDraw
W=[]
for n in sys.argv[2:]:
    R,D,sc,o,m=mhclo(trova(n,'mhclo'));V,F,U,FU,G,N=leggi_obj(o);im=Image.new('RGB',(900,900),(20,22,26));d=ImageDraw.Draw(im)
    for q in FU:
        p=[(float(U[i,0]%1.0001)*900,float(1-U[i,1]%1.0001)*900) for i in q];d.line(p+[p[0]],fill=(120,190,230))
    d.text((8,8),f'{n} v{len(V)} f{len(F)} uv {U.min(0).round(2)} {U.max(0).round(2)} tri {sum(1 for q in F if len(set(q))==3)}',fill=(255,220,80));W.append(im)
o=Image.new('RGB',(900*len(W),900))
for i,x in enumerate(W):o.paste(x,(900*i,0))
o.save(sys.argv[1],quality=88)
