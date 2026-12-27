"""Pixel art fina: dá 5 a 6 tons por cor, metal com reflexo, luz de borda e sombra de contato. Uma foto serve para o tamanho novo (2x) e o antigo (1x)."""
def mat_normal():
    m=bpy.data.materials.new('nrm'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); g=t.nodes.new('ShaderNodeNewGeometry'); x=t.nodes.new('ShaderNodeVectorTransform'); x.vector_type='NORMAL'; x.convert_from='WORLD'; x.convert_to='CAMERA'; a=t.nodes.new('ShaderNodeVectorMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=(.5,.5,.5); a.inputs[2].default_value=(.5,.5,.5); e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(g.outputs['Normal'],x.inputs[0]); t.links.new(x.outputs[0],a.inputs[0]); t.links.new(a.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def rampa6(c):
    b=np.array(c,float); esc=np.array((44,28,92.)); qu=np.array((255,244,206.)) if c[2]<=max(c[0],c[1]) else np.minimum(255,b*1.5+np.array((34,44,30))); return np.array([b*.40*(1-.30)+esc*.30,b*.62*(1-.17)+esc*.17,b*.83*.95+esc*.05,b,np.minimum(255,b*1.10*.88+qu*.12),np.minimum(255,b*1.16*.70+qu*.30)]).clip(0,255)
def fotos2(sc,px,ss_,idm,nrm,tmp):
    vl=bpy.context.view_layer; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.render.resolution_x=sc.render.resolution_y=px*ss_; vl.material_override=None; albedo(True); sc.cycles.samples=1; sc.cycles.filter_width=.01; A=np.array(foto(sc,tmp)); albedo(False)
    vl.material_override=nrm; N=np.array(foto(sc,tmp)); vl.material_override=idm; I=np.array(foto(sc,tmp)); sc.cycles.filter_width=1.5; vl.material_override=branco(); sc.cycles.samples=8; L=np.array(foto(sc,tmp)); vl.material_override=None; return A,N,I,L
def monta(F,px,cores,metal,fixo,forte,linha=True):
    A,N,I,L=F; k=A.shape[0]//px; K=np.array(cores,float); ch=A[...,3]>127; f=A[...,:3].reshape(-1,3); u,iv=np.unique(f,axis=0,return_inverse=True); ui=np.argmin(((u[:,None].astype(float)-K[None])**2).sum(-1),-1); ix=np.where(ch,ui[iv.ravel()].reshape(ch.shape),-1)
    n=(N[...,:3]/255.)**2.2*0+((np.where(N[...,:3]/255.<=.04045,N[...,:3]/255./12.92,((N[...,:3]/255.+.055)/1.055)**2.4)))*2-1; lum=L[...,:3].mean(-1)/255.
    B=blocos(ix,px,k)[...,0]; cont=np.stack([(B==i).sum(-1) for i in range(len(K))],-1).astype(float); cheio=cont.sum(-1)>k*k*.5
    for i,w in forte.items(): cont[...,i]*=w
    id_=cont.argmax(-1); m=(B==id_[...,None])&(B>=0); q=np.maximum(m.sum(-1),1)
    med=lambda a:(blocos(a,px,k)[...,0]*m).sum(-1)/q
    lu=med(lum); nx,ny,nz=[med(n[...,i]) for i in range(3)]; t=(lu-.30)/.62
    bord=np.clip(1-nz,0,1)**2*np.clip(nx*-.2+ny*.9,0,1); t=t+.30*bord
    me_=np.isin(id_,metal); hy=ny*.8+nx*-.35; ref=.5+.46*np.sin(hy*4.4+.35)+.75*np.clip((nx*-.38+ny*.55+nz*.74-.90)/.1,0,1); t=np.where(me_,(.40*t+.66*ref*np.clip(lu/.6,.3,1.15)-.06),t)
    lim=(.12,.32,.56,.82,1.02); T=sum((t>x).astype(int) for x in lim)
    for i in fixo: T[id_==i]=3+(lu[id_==i]>.5)
    if linha:
        J=I[k//2::k,k//2::k].astype(int); d=np.zeros_like(cheio)
        for ax in(0,1):
            for s in(1,-1): e=(np.abs(J-np.roll(J,s,ax))[...,:3].sum(-1)>60)&cheio&np.roll(cheio,s,ax)&(lu<=np.roll(lu,s,ax)); d|=e
        T=np.where(d&~np.isin(id_,fixo),np.maximum(0,T-1),T)
    R=np.stack([rampa6(c) for c in cores]); o=np.zeros((*cheio.shape,4),np.uint8); o[...,:3]=R[id_,T]; o[...,3]=np.where(cheio,255,0); o[~cheio]=0
    P_=np.pad(np.where(cheio,id_,-1),1,constant_values=-1); viz=np.max([P_[:-2,1:-1],P_[2:,1:-1],P_[1:-1,:-2],P_[1:-1,2:]],0); e=~cheio&(viz>=0); o[e,:3]=(R[viz[e],0]*.42+np.array((22,16,40))*.5); o[e,3]=255; return o
def limpa(a,m):   # apaga pedacinhos soltos longe do corpo
    from scipy.ndimage import label
    l,n=label(a[...,3]>0,np.ones((3,3))); c=np.bincount(l.ravel()); a[(c<m)[l]&(l>0)]=0; return a
