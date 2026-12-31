"""Cena, prova e foto do jogo. Reaproveita luz e classes do liso.py (so leitura)."""
import sys; sys.dont_write_bytecode=True
sys.path[:0]=['/home/claude/mobs5','/home/claude/mobs5/src']
import liso
from cena3d import *
from base6 import *
liso.LUZ|={'brilho_olho'}
_cl=liso.classe
def classe(n):
    """a classe do jogo, com o tom pintado de cada face ('tom') multiplicando a foto cinza"""
    novo=n not in liso.E_['mt']; m=_cl(n)
    if novo and n not in liso.LUZ:
        t=m.node_tree; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; s=b.inputs['Base Color'].links[0].from_socket; at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='tom'; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(s,mu.inputs[0]); t.links.new(at.outputs['Fac'],mu.inputs[1]); t.links.new(mu.outputs[0],b.inputs['Base Color'])
    return m
liso.classe=classe
class Cena:
    def __init__(s,p,cores,PX=216,PP=54,K0=1.24,Z0=.66,ss=3):
        s.p=p; s.cores=cores; s.PX=PX; s.PP=PP; s.K0=K0; s.Z0=Z0; s.sc=zera_velho(); s.sc.objects['sol'].data.energy=3.3; camera(s.sc,PX/PP,(0,0,Z0),PX,ss=ss,elev=40); s.R=bpy.data.objects.new('r',None); s.sc.collection.objects.link(s.R); s.R.scale=(K0,)*3
        s.M={n:mat('m'+n,c) for n,c in cores.items()}; us=list(dict.fromkeys(p.C)); me=bpy.data.meshes.new('bicho'); me.from_pydata(p.V.tolist(),[],p.F); [me.materials.append(s.M[u]) for u in us]; me.polygons.foreach_set('material_index',[us.index(x) for x in p.C]); at=me.attributes.new('tom','FLOAT','FACE'); at.data.foreach_set('value',np.asarray(p.T,np.float32)); me.update(); s.o=bpy.data.objects.new('bicho',me); s.sc.collection.objects.link(s.o); s.o.parent=s.R
    def poe(s,V): s.o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); s.o.data.update()
    def gira(s,d): s.R.rotation_euler=(0,0,math.radians(d)); bpy.context.view_layer.update()
    def olha(s,larg,alvo,elev,w,h):
        c=s.sc.camera; e=math.radians(elev); c.data.ortho_scale=larg; c.location=Vector(alvo)+Vector((0,-math.cos(e),math.sin(e)))*30; c.rotation_euler=(math.radians(90-elev),0,0); s.sc.render.resolution_x=w; s.sc.render.resolution_y=h; s.sc.render.use_border=False
    def cor(s,w,h,am=24,fundo=(122,150,107)):
        """foto colorida como o jogo faz: cinza x cor da classe / 195"""
        liso.luzes(s.sc); liso.E_.setdefault('alto',1.45)
        for q in s.o.material_slots:
            if not q.material.name.startswith('k_'): q.material=classe(q.material.name[1:].split('.')[0])
        V=liso.grupo().nodes['V'].outputs[0]; cy=s.sc.cycles; cy.pixel_filter_type='BLACKMAN_HARRIS'; cy.filter_width=1.4; r=s.sc.render; r.resolution_x,r.resolution_y=w,h; V.default_value=0.; cy.samples=am; r.filepath=f'/tmp/m6_a{os.getpid()}.png'; bpy.ops.render.render(write_still=True)
        gu=[]; IDN=liso.E_['cl']
        for n in IDN: e=[x for x in liso.E_['mt'][n].node_tree.nodes if x.type=='EMISSION' and x.inputs[0].default_value[0]!=.62]; e=e[0] if e else [x for x in liso.E_['mt'][n].node_tree.nodes if x.type=='EMISSION'][0]; gu.append((e,tuple(e.inputs[0].default_value))); lin=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4; e.inputs[0].default_value=(*[lin(q/255) for q in s.cores[n]],1)
        V.default_value=1.; cy.samples=12; r.filepath=f'/tmp/m6_b{os.getpid()}.png'; bpy.ops.render.render(write_still=True); V.default_value=0.
        for e,c in gu: e.inputs[0].default_value=c
        a=np.array(Image.open(f'/tmp/m6_a{os.getpid()}.png').convert('RGBA')).astype(float); b=np.array(Image.open(f'/tmp/m6_b{os.getpid()}.png').convert('RGBA')).astype(float); c=np.clip(a[...,:3]*b[...,:3]/195,0,255); al=a[...,3:]/255
        if fundo is None: return Image.fromarray(np.dstack([c,a[...,3]]).astype(np.uint8))
        return Image.fromarray((c*al+np.array(fundo)*(1-al)).astype(np.uint8))
def zera_velho():   # a cena ja existe quando a malha foi feita: so limpa
    return zera()
