"""Pixel art 'leve': cor chapada por material (a cor que mais aparece em cada bloco) x luz em degraus; contorno na própria cor, mais escura."""
from cena3d import *
import colorsys
_V={}
def _p(m): return [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
def albedo(on):
    for m in bpy.data.materials:
        if not m.use_nodes or m.name in('id','branco_') : continue
        L=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
        if not L: continue
        b=L[0]; t=m.node_tree; bc,ec,es=b.inputs['Base Color'],b.inputs['Emission Color'],b.inputs['Emission Strength']
        if on:
            src=bc.links[0].from_socket if bc.is_linked else None; _V[m.name]=(src,tuple(bc.default_value),tuple(ec.default_value),es.default_value)
            if src: t.links.new(src,ec); t.links.remove(bc.links[0])
            else: ec.default_value=bc.default_value
            bc.default_value=(0,0,0,1); es.default_value=1; b.inputs['Specular IOR Level'].default_value=0
        else:
            src,c,e,s=_V[m.name]; bc.default_value=c; es.default_value=s
            if src: [t.links.remove(l) for l in list(ec.links)]; t.links.new(src,bc)
            ec.default_value=e
def branco():
    m=bpy.data.materials.get('branco_')
    if not m: m=mat('branco_',(232,232,232)); _p(m).inputs['Roughness'].default_value=1; _p(m).inputs['Specular IOR Level'].default_value=0
    return m
def sr(c): return [round(255*(v**(1/2.2))) for v in c[:3]]
def rampa(c,n=4):   # do escuro (puxa para o violeta) ao claro (puxa para o quente)
    r,g,b=[v/255 for v in c]; h,l,s=colorsys.rgb_to_hls(r,g,b); out=[]
    for f,mx,am in ((.50,.30,(58,40,110)),(.76,.14,(70,52,120)),(1,0,(0,0,0)),(1.17,.12,(255,240,196))): out.append([max(0,min(255,(v*f)*(1-mx)+a*mx)) for v,a in zip(c,am)])
    return np.array(out)
def blocos(a,px,k): return a.reshape(a.shape[0]//k,k,a.shape[1]//k,k,-1).transpose(0,2,1,3,4).reshape(a.shape[0]//k,a.shape[1]//k,k*k,-1)
LIM=(.36,.60,.90)
def fotos(sc,px,ss,idm,tmp):
    vl=bpy.context.view_layer; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; vl.material_override=None; albedo(True); sc.cycles.samples=1; sc.cycles.filter_width=.01; A=np.array(foto(sc,tmp)); albedo(False)
    sc.cycles.filter_width=1.5; vl.material_override=branco(); sc.cycles.samples=6; rap=ss==2
    if rap:   # mapas grandes: só o sol (sem ruído), e o céu entra como uma claridade fixa
        fu=[n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'][0].inputs[1]; ve=fu.default_value; fu.default_value=0; sc.cycles.samples=3; sc.cycles.max_bounces=0
    L=np.array(foto(sc,tmp))
    if rap: fu.default_value=ve; sc.cycles.max_bounces=2; T_=(255*np.minimum(1,(np.arange(256)/255)**2.2*1.22+.17)**(1/2.2)).astype(np.uint8); L=np.dstack([T_[L[...,:3]],L[...,3:]])
    vl.material_override=idm; sc.cycles.samples=1; sc.cycles.filter_width=.01; I=np.array(foto(sc,tmp)); vl.material_override=None; return A,L,I
def leve(sc,px,cores,brilho=(),ss=4,idm=None,tmp='/tmp/r.png',linha=True):
    """cores = lista RGB dos materiais; brilho = índices que ignoram a sombra"""
    A,L,I=fotos(sc,px,ss,idm,tmp); K=np.array(cores,float); h=A.shape[0]; ch=A[...,3]>127
    ix=np.argmin(((A[...,None,:3].astype(float)-K[None,None])**2).sum(-1),-1) if h<900 else None
    ix=np.where(ch,ix,-1); B=blocos(ix,px,ss)[...,0]; cont=np.stack([(B==i).sum(-1) for i in range(len(K))],-1).astype(float); cheio=cont.sum(-1)>ss*ss*.5
    for i in brilho: cont[...,i]*=1.5
    id_=cont.argmax(-1); lb=blocos(L.astype(float),px,ss); al=lb[...,3]/255; lu=(lb[...,:3].mean(-1)*al).sum(-1)/np.maximum(al.sum(-1),1e-3)/255; t=(lu>LIM[0]).astype(int)+(lu>LIM[1])+(lu>LIM[2])
    for i in brilho: t[id_==i]=2+(lu[id_==i]>LIM[1])
    if linha:   # linha interna: só escurece um tom, do lado de trás
        J=I[ss//2::ss,ss//2::ss].astype(int); d=np.zeros_like(cheio)
        for ax in (0,1): d|=(np.abs(J-np.roll(J,1,ax))[...,:3].sum(-1)>60)&cheio&np.roll(cheio,1,ax)
        t=np.where(d,np.maximum(0,t-1),t)
    R=np.stack([rampa(c) for c in cores]); o=np.zeros((*cheio.shape,4),np.uint8); o[...,:3]=R[id_,t]; o[...,3]=np.where(cheio,255,0); o[~cheio]=0
    P=np.pad(np.where(cheio,id_,-1),1,constant_values=-1); viz=np.max([P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]],0); e=~cheio&(viz>=0); o[e,:3]=(R[viz[e],0]*.42+np.array((22,16,40))*.5); o[e,3]=255; return o
