"""Unisce le viste degli alberi in due atlanti: colore (con l'ombra propria) e forma xy + sagoma. uso: python3 verde_atlante.py <viste> <uscita>"""
import sys,json,os,numpy as np
from PIL import Image
S,OUT=sys.argv[1:3];T=['ombrello','cipresso','palma','ulivo','leccio','albero','macchia','macchia2','cespo','oleandro'];Q=256;M=5
C=np.zeros((len(T)*Q,8*Q,3),'f4');N=np.full_like(C,.5);N[...,2]=0;info=[]
lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4);srgb=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,None)**(1/2.4)-.055)
def res(a,w,h):return np.stack([np.asarray(Image.fromarray(a[...,k]).resize((w,h),Image.LANCZOS if a.shape[1]>w else Image.BICUBIC)) for k in range(a.shape[2])],-1)
for j,t in enumerate(T):
    J=json.load(open(f'{S}/{t}.json'))
    for a in range(8):
        im=[np.asarray(Image.open(f'{S}/{t}_{m}_{a}.png').convert('RGBA'),'f4')/255 for m in range(3)];al=im[0][...,3:4];c=lin(im[0][...,:3]);ao=lin(im[2][...,:3]).mean(-1,keepdims=True);n=im[1][...,:3]
        k=ao/max(1e-3,float((ao*al).sum()/al.sum()));c=c*np.clip(k,.25,1.8)**1.15;w=h=Q-2*M
        A=res(al,w,h);cc=res(c*al,w,h)/np.maximum(A,1e-3);nn=res(n*al,w,h)/np.maximum(A,1e-3)
        # allarga il colore oltre la sagoma, cosi' i bordi non scuriscono da lontano
        m=(A[...,0]>.35).astype('f4')[...,None];X=np.concatenate([cc,nn],-1)*m
        full=np.zeros((Q,Q,6),'f4');mk=np.zeros((Q,Q,1),'f4');aa=np.zeros((Q,Q),'f4');full[M:M+h,M:M+w]=X;mk[M:M+h,M:M+w]=m;aa[M:M+h,M:M+w]=A[...,0];avg=(X.reshape(-1,6).sum(0)/m.sum())
        f=full.copy();q=mk.copy()
        for _ in range(26):
            sf=sum(np.roll(np.roll(f*q,dy,0),dx,1) for dy in(-1,0,1) for dx in(-1,0,1));sq=sum(np.roll(np.roll(q,dy,0),dx,1) for dy in(-1,0,1) for dx in(-1,0,1));nw=(q==0)&(sq>0);f=np.where(nw,sf/np.maximum(sq,1e-6),f);q=np.where(nw,1,q)
        f=np.where(q==0,avg,f);y,x=j*Q,a*Q;C[y:y+Q,x:x+Q]=f[...,:3];N[y:y+Q,x:x+Q,0]=f[...,3];N[y:y+Q,x:x+Q,1]=f[...,4];N[y:y+Q,x:x+Q,2]=aa
    info.append([t,round(J['W']/(1-2*M/Q),3),round(J['H']/(1-2*M/Q),3)])
u8=lambda a:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));u8(srgb(C*1.25)).save(f'{OUT}/alb_c.webp',quality=80,method=5);u8(N).save(f'{OUT}/alb_n.webp',quality=82,method=5);json.dump(info,open(f'{OUT}/alberi.json','w'));print(info,os.path.getsize(f'{OUT}/alb_c.webp')//1024,os.path.getsize(f'{OUT}/alb_n.webp')//1024,'KB');u8(srgb(C*1.25)).save(f'{OUT}/_ac.png');u8(N).save(f'{OUT}/_an.png')
