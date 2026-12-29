"""Fotografie veloci (Cycles) di un corpo con le sue cose addosso, per guardarle con occhio severo prima di portarle nel gioco."""
import bpy,math,os,numpy as np
from mathutils import Vector
SU=lambda V:np.c_[V[:,0],-V[:,2],V[:,1]]
class Studio:
    def __init__(s,campioni=24):
        bpy.ops.wm.read_factory_settings(use_empty=True);s.sc=sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('TH','4'));sc.cycles.samples=campioni;sc.cycles.use_denoising=False;sc.cycles.transparent_max_bounces=24;sc.view_settings.view_transform='AgX'
        try:sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE'
        except Exception:sc.cycles.use_denoising=False
        W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.42,.47,.54,1);W.node_tree.nodes['Background'].inputs[1].default_value=.75
        def luce(p,c,e,z):l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=z;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector((0,0,1.2))-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
        luce((-2.2,-2.6,3.0),(1,.92,.82),190,1.0);luce((2.6,-1.2,2.0),(.75,.86,1),70,1.4);luce((.6,2.4,2.6),(1,.94,.88),120,.7)
        me=bpy.data.meshes.new('p');me.from_pydata([(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o);me.materials.append(s.mat('pav',col=(.16,.18,.20),ru=.9))
        c=bpy.data.cameras.new('c');s.co=bpy.data.objects.new('c',c);sc.collection.objects.link(s.co);sc.camera=s.co
    def img(s,f,srgb=1):i=bpy.data.images.load(f,check_existing=True);i.colorspace_settings.name='sRGB' if srgb else 'Non-Color';return i
    def mat(s,nome,f=None,alfa=0,ru=.6,nor=None,col=None,sss=0,tinta=None,met=0,kn=1.):
        m=bpy.data.materials.new(nome);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=met
        if col:b.inputs['Base Color'].default_value=(*col,1)
        if f:
            t=n.nodes.new('ShaderNodeTexImage');t.image=s.img(f);o=t.outputs[0]
            if tinta:x=n.nodes.new('ShaderNodeMixRGB');x.blend_type='MULTIPLY';x.inputs[0].default_value=1;x.inputs[2].default_value=(*tinta,1);n.links.new(o,x.inputs[1]);o=x.outputs[0]
            n.links.new(o,b.inputs['Base Color'])
            if alfa:n.links.new(t.outputs[1],b.inputs['Alpha'])
        if nor:t=n.nodes.new('ShaderNodeTexImage');t.image=s.img(nor,0);k=n.nodes.new('ShaderNodeNormalMap');k.inputs['Strength'].default_value=kn;n.links.new(t.outputs[0],k.inputs['Color']);n.links.new(k.outputs[0],b.inputs['Normal'])
        if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.008
        return m
    def ogg(s,nome,V,F,U=None,FU=None,mat=None,dx=0,sub=0):
        me=bpy.data.meshes.new(nome);fl=[tuple(dict.fromkeys(f)) for f in F.tolist()];me.from_pydata(SU(V+np.array([dx,0,0])).tolist(),[],fl);o=bpy.data.objects.new(nome,me);s.sc.collection.objects.link(o)
        if U is not None:
            l=me.uv_layers.new(name='uv');q=[]
            for f,g in zip(F.tolist(),FU.tolist()):
                v=[]
                for a,b in zip(f,g):
                    if a not in v:v.append(a);q.append(b)
            l.data.foreach_set('uv',U[q].astype('f4').ravel())
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if mat:me.materials.append(mat)
        if sub:m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=sub
        me.update();return o
    def scatta(s,f,occhio,mira,lente=50,w=700,h=900):  # occhio e mira in coordinate del gioco (y in alto, z avanti)
        g=lambda p:Vector((p[0],-p[2],p[1]));s.co.location=g(occhio);s.co.rotation_euler=(g(mira)-g(occhio)).to_track_quat('-Z','Y').to_euler();s.co.data.lens=lente;s.sc.render.resolution_x,s.sc.render.resolution_y=w,h;s.sc.render.filepath=f;s.sc.render.image_settings.file_format='JPEG';s.sc.render.image_settings.quality=90;bpy.ops.render.render(write_still=True)
