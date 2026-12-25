# strati del filone vita (eseguito in fondo a porto_tex.py): gia' pronti in obj_vita, fatti da vita_strati.py
_d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'obj_vita');_c=np.asarray(Image.open(_d+'/strati_c.webp').convert('RGB'),'f4')/255;_n=np.asarray(Image.open(_d+'/strati_n.webp').convert('RGB'),'f4')/255
for _i,_t in enumerate(('pesce_ghiaccio','cartelli','o_vita')):
    if _t=='o_vita':
        for _k,_g in enumerate(('monobloc','auto_telo','scala','lavagna')):OGG[_g]=[len(L),(_k%2)*.5,.5-(_k//2)*.5,.5]
    add(_t,_c[_i*Q:_i*Q+Q],_n[_i*Q:_i*Q+Q])
