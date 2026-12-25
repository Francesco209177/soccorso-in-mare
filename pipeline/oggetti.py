"""Prende i modelli CC0 di Poly Haven, li alleggerisce e li salva in numpy (Y in alto): posizioni, normali, uv, indici, gruppo di materiale.
uso: python oggetti.py <cartella modelli> <uscita> nome[:oggetti separati da +]=triangoli ..."""
import bpy,sys,os,json,numpy as np
from mathutils import Matrix
SRC,OUT=sys.argv[1:3]
def leggi(ob):
    me=ob.data;me.calc_loop_triangles();n=len(me.loop_triangles);L=np.empty(n*3,'i4');me.loop_triangles.foreach_get('loops',L);VI=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',VI)
    P=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',P);P=P.reshape(-1,3);N=np.empty(len(me.loops)*3,'f4');me.corner_normals.foreach_get('vector',N);N=N.reshape(-1,3)
    U=np.zeros((len(me.loops),2),'f4')
    if me.uv_layers:me.uv_layers.active.data.foreach_get('uv',U.ravel()) if False else None
    if me.uv_layers:
        u=np.empty(len(me.loops)*2,'f4');me.uv_layers.active.data.foreach_get('uv',u);U=u.reshape(-1,2)
    M=np.empty(len(me.polygons),'i4');me.polygons.foreach_get('material_index',M);PI=np.empty(n,'i4');me.loop_triangles.foreach_get('polygon_index',PI)
    P,N=P[VI[L]],N[L];return P[:,[0,2,1]]*[1,1,-1],N[:,[0,2,1]]*[1,1,-1],U[L],np.repeat(M[PI],3)
def compatta(P,N,U,M):
    A=np.concatenate([P,N,U,M[:,None]],1);q=np.round(A*np.array([1e4]*3+[60]*3+[4e3]*2+[1])).astype('i8');_,f,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);o=np.argsort(f);r=np.empty_like(o);r[o]=np.arange(len(o));A=A[f[o]];return A[:,:3],A[:,3:6],A[:,6:8],A[:,8].astype('i4'),r[inv.reshape(-1)]
for a in sys.argv[3:]:
    n,t=a.split('=');t=int(t);n,*o=n.split(':');sel=o[0].split('+') if o and o[0] else None;tag=o[1] if len(o)>1 else n
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=f'{SRC}/{n}/{n}.gltf');bpy.context.view_layer.update()
    obs=[x for x in bpy.context.scene.objects if x.type=='MESH' and (not sel or any(x.name==s or (s.endswith('*') and x.name.startswith(s[:-1])) for s in sel))]
    for x in obs:x.data=x.data.copy();x.data.transform(x.matrix_world);x.parent=None;x.matrix_world=Matrix()
    bpy.ops.object.select_all(action='DESELECT')
    for x in obs:x.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1:bpy.ops.object.join()
    ob=bpy.context.view_layer.objects.active;T=sum(len(p.vertices)-2 for p in ob.data.polygons)
    if T>t:
        w=ob.modifiers.new('w','WELD');w.merge_threshold=1e-5
        d=ob.modifiers.new('d','DECIMATE');d.ratio=t/T;d.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));ob.modifiers.clear();ob.data=me
    P,N,U,M=compatta(*leggi(ob))[:4];P,N,U,M,I=compatta(*leggi(ob));mats=[]
    for m in ob.data.materials:
        im={}
        for q in (m.node_tree.nodes if m.node_tree else []):
            if q.type=='TEX_IMAGE' and q.image:
                f=os.path.basename(q.image.filepath);im[('c' if 'diff' in f or 'col' in f.lower() else 'n' if 'nor' in f else 'a' if 'arm' in f or 'rough' in f or 'metal' in f else f)]=f
        mats.append([m.name,im])
    np.savez(f'{OUT}/{tag}.npz',P=P.astype('f4'),N=N.astype('f4'),U=U.astype('f4'),M=M,I=I);json.dump(mats,open(f'{OUT}/{tag}.json','w'))
    print('#',tag,'tri',T,'->',len(I)//3,'vert',len(P),'lo',P.min(0).round(2).tolist(),'hi',P.max(0).round(2).tolist(),'uv',U.min(0).round(2).tolist(),U.max(0).round(2).tolist(),mats,flush=True)
