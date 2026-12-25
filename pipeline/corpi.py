"""Corpi CC0 'Human Base Meshes' con i livelli scolpiti: base, 1 e 3, con le UV -> <uscita>/<male|female>.npz
uso: python corpi.py bundle.blend cartella male|female   (python con bpy)"""
import bpy,numpy as np,sys
BL,DIR,g=sys.argv[-3:];bpy.ops.wm.open_mainfile(filepath=BL)
o=bpy.data.objects['GEO-body_%s_realistic'%g];o.hide_viewport=False;o.location=(0,0,0);o.parent=None
if o.name not in bpy.context.scene.collection.all_objects:bpy.context.scene.collection.objects.link(o)
def leva(m):
    n=len(m.vertices);V=np.empty(n*3,np.float32);m.vertices.foreach_get('co',V);L=np.empty(len(m.loops),np.int32);m.loops.foreach_get('vertex_index',L);s=np.empty(len(m.polygons),np.int32);t=s.copy();m.polygons.foreach_get('loop_start',s);m.polygons.foreach_get('loop_total',t);U=np.empty(len(L)*2,np.float32);m.uv_layers[0].data.foreach_get('uv',U);return V.reshape(-1,3),L,s,t,U.reshape(-1,2)
D={};V,L,s,t,U=leva(o.data);D.update(V0=V,L0=L,s0=s,t0=t,U0=U)
q=[m for m in o.modifiers if m.type=='MULTIRES'][0]
for l in(1,3):
    q.levels=l;bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());k=e.to_mesh();V,L,s,t,U=leva(k);assert (t==4).all();D.update({f'V{l}':V,f'L{l}':L.reshape(-1,4),f'U{l}':U.reshape(-1,4,2)});print(l,len(V),flush=True);e.to_mesh_clear()
np.savez(f'{DIR}/{g}.npz',**D)
