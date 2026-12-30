# cena e poses da Lyandra: reaproveita o esqueleto do Dallarian (cena_lp.Heroi), com espada na mao direita e escudo no antebraco esquerdo
import sys,os,math; sys.path[:0]=['/home/claude/lyandra_lp']; sys.path.append('/home/claude/lowpoly')
import cena_lp as CB; from cena_lp import *; import lyandra as D
AQUI='/home/claude/lyandra_lp/'; ANG={'cabe':22,'orel':2,'cabe_lo':2,'espa':2,'escu':3,'brin':1}
def blender(P,atlas=AQUI+'atlas.png'):
    im=bpy.data.images.load(atlas); mt=bpy.data.materials.new('pint'); mt.use_nodes=True; t=mt.node_tree; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; tx=t.nodes.new('ShaderNodeTexImage'); tx.image=im; t.links.new(tx.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.12; t.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.06
    R=bpy.data.objects.new('R',None); bpy.context.scene.collection.objects.link(R); O={}
    import bmesh
    for n,m in P.items():
        me=bpy.data.meshes.new(n); me.from_pydata([tuple(p) for p in m.P],[],m.F); uv=me.uv_layers.new(name='u')
        for pl,us in zip(me.polygons,m.UV):
            for li,u in zip(pl.loop_indices,us): uv.data[li].uv=u
        if n not in('cabelo','escudo','brinco_l','brinco_r'): bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        me.materials.append(mt); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.parent=R; me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(2 if n=='cabelo' else ANG.get(n[:4],6))); O[n]=o
    return R,O
def T0(junto=False):
    T={b:(np.eye(3),np.zeros(3)) for b in D.BO}; T['ESPADA']=(np.eye(3),V(-.64,-.02,.42)); T['ESCUDO']=(np.eye(3),V(.70,-.02,.62)); return T
# ---------------- poses: tudo no espaco do peito (origem na junta spine_03) ----------------
# corpo: quadril(x,y,z), giro quadril, giro peito, inclina frente, inclina lado, passo pe esq(x,y,z), passo pe dir(x,y,z), calcanhar dir
# braco dir: pegada, direcao da lamina, direcao do fio ; braco esq: punho, frente do escudo
G_=dict(q=(0,.0,-.030),gq=-6,gp=-12,inc=3,lado=0,pe=(.02,-.04,0),pd=(-.03,.02,0),calc=0, m=(-.345,-.150,-.300),z=(-.30,-.86,-.34),e=(0,-.35,-.9), pu=(.205,-.265,-.075),n=(.55,-.83,.02))
K=lambda f,**k:(f,{**G_,**k})
LADO=dict(pu=(.300,-.215,-.050),n=(.88,-.47,.05)); FORA=dict(pu=(.370,-.120,-.030),n=(.97,-.22,.05))
GOLPES={
 'GolpeLado':[K(0),
  K(5,q=(-.03,.03,-.055),gq=-14,gp=-28,inc=4,m=(-.42,-.06,-.10),z=(-.72,-.28,.55),e=(-.2,-.9,-.2),pu=(.18,-.29,-.03)),                                      # junta forca
  K(10,q=(-.045,.05,-.05),gq=-20,gp=-42,inc=1,lado=-3,pe=(.02,-.05,.05),m=(-.43,.05,.12),z=(-.55,.62,.55),e=(-.75,-.6,.1),pu=(.17,-.30,.0)),            # arma atras do ombro, pe solto
  K(13,q=(-.045,.05,-.05),gq=-21,gp=-45,inc=0,lado=-3,pe=(.02,-.09,.06),m=(-.42,.07,.14),z=(-.50,.68,.52),e=(-.75,-.6,.1),pu=(.18,-.29,.0)),            # segura
  K(15,q=(.01,-.05,-.075),gq=2,gp=-8,inc=7,pe=(.03,-.17,0),calc=14,m=(-.36,-.30,.11),z=(-.92,-.34,.20),e=(.34,-.93,0),**LADO),
  K(17,q=(.03,-.09,-.085),gq=18,gp=26,inc=9,lado=3,pe=(.03,-.17,0),calc=30,m=(-.07,-.44,.08),z=(-.05,-.99,.10),e=(1,-.05,0),**FORA),
  K(19,q=(.04,-.09,-.080),gq=25,gp=42,inc=8,lado=4,pe=(.03,-.17,0),calc=36,m=(.05,-.41,.05),z=(.66,-.74,.06),e=(.74,.66,0),**FORA),
  K(21,q=(.04,-.09,-.080),gq=26,gp=46,inc=8,lado=4,pe=(.03,-.17,0),calc=37,m=(.06,-.40,.04),z=(.76,-.64,.05),e=(.64,.76,0),**FORA),
  K(24,q=(.04,-.085,-.075),gq=25,gp=44,inc=7,lado=4,pe=(.03,-.17,0),calc=34,m=(.06,-.40,.03),z=(.74,-.66,.03),e=(.66,.74,0),**FORA),
  K(29,q=(.02,-.03,-.055),gq=8,gp=12,inc=5,lado=1,pe=(.02,-.10,.03),calc=8,m=(-.20,-.34,-.13),z=(-.05,-.98,-.16),e=(.25,-.2,-.9),**LADO),
  K(35)],
 'GolpeCima':[K(0),
  K(5,q=(-.02,.03,-.075),gq=-10,gp=-18,inc=9,m=(-.35,-.22,-.04),z=(-.36,-.62,.70),e=(-.1,-.75,-.6),pu=(.18,-.29,-.02)),                                   # junta forca
  K(10,q=(-.01,.04,-.02),gq=-10,gp=-18,inc=-5,pe=(.02,-.06,.06),m=(-.31,-.24,.34),z=(-.30,-.02,.95),e=(-.1,-.98,0),pu=(.17,-.29,.04)),
  K(15,q=(.0,.07,.005),gq=-12,gp=-20,inc=-17,pe=(.02,-.14,.12),m=(-.27,-.05,.54),z=(-.34,.66,.67),e=(-.05,-.70,.70),pu=(.17,-.29,.07)),                 # erguida, corpo arqueado, pe no ar
  K(18,q=(.0,.065,.005),gq=-12,gp=-21,inc=-19,pe=(.02,-.17,.11),m=(-.27,-.03,.54),z=(-.34,.72,.60),e=(-.05,-.64,.76),pu=(.18,-.28,.07)),                 # segura
  K(20,q=(.01,-.04,-.05),gq=0,gp=-6,inc=8,pe=(.03,-.27,.02),calc=12,m=(-.22,-.36,.40),z=(-.14,-.60,.78),e=(0,-.78,-.60),**LADO),
  K(22,q=(.01,-.13,-.15),gq=10,gp=8,inc=33,pe=(.03,-.29,0),calc=34,m=(-.14,-.47,.07),z=(-.03,-.89,.45),e=(0,-.45,-.89),**FORA),                           # corte
  K(24,q=(.01,-.14,-.17),gq=12,gp=11,inc=38,pe=(.03,-.29,0),calc=38,m=(-.13,-.475,.02),z=(.03,-.96,.26),e=(0,-.26,-.96),**FORA),
  K(26,q=(.01,-.14,-.165),gq=12,gp=11,inc=36,pe=(.03,-.29,0),calc=38,m=(-.13,-.475,.03),z=(.03,-.94,.32),e=(0,-.2,-.98),**FORA),                        # assenta
  K(29,q=(.01,-.135,-.165),gq=12,gp=10,inc=36,pe=(.03,-.29,0),calc=37,m=(-.13,-.475,.025),z=(.03,-.95,.30),e=(0,-.2,-.98),**FORA),
  K(35,q=(.0,-.04,-.075),gq=0,gp=-4,inc=13,pe=(.02,-.14,.04),calc=8,m=(-.25,-.32,-.18),z=(-.15,-.97,-.12),e=(0,.0,-.95),**LADO),
  K(41)]}
FIM={k:v[-1][0] for k,v in GOLPES.items()}; IMP=dict(GolpeLado=(13,21),GolpeCima=(18,24))
CA=('q','gq','gp','inc','lado','pe','pd','calc','m','z','e','pu','n')
class Lya(Heroi):
    def curva(s,nome,f):
        from scipy.interpolate import PchipInterpolator as PI
        if not hasattr(s,'CV'): s.CV={}
        if nome not in s.CV: L=GOLPES[nome]; s.CV[nome]=PI([k for k,_ in L],np.array([np.concatenate([np.atleast_1d(np.array(d[c],float)) for c in CA]) for _,d in L]))
        v=s.CV[nome](min(max(f,0),FIM[nome])); r={}; i=0
        for c in CA: n=np.size(G_[c]); r[c]=v[i:i+n] if n>1 else float(v[i]); i+=n
        return r
    def braco(s,l,alvo,polo):
        bs=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; a,e,h=[s.p(b,s.J[b][0]) for b in bs]; L1,L2=np.linalg.norm(e-a),np.linalg.norm(h-e); d=alvo-a; D_=min(np.linalg.norm(d),(L1+L2)*.994); d=un(d); alvo=a+d*D_; x=(L1*L1-L2*L2+D_*D_)/(2*D_); r=math.sqrt(max(0,L1*L1-x*x)); po=s.tr@V(*polo); po=un(po-d*(po@d)); e2=a+d*x+po*r
        s.gira(bs[0],rot(e-a,e2-a)); e,h=[s.p(b,s.J[b][0]) for b in bs[1:]]; s.gira(bs[1],rot(h-e,alvo-e)); return e2,alvo
    def quadro(s,ac,f):
        if ac=='Parado': base,fb,k='Idle_Loop',f,G_
        elif ac=='Correr': base,fb,k='Jog_Fwd_Loop',f,G_
        else: base,fb,k='Idle_Loop',0,s.curva(ac,f)
        s.pose('Idle_Loop',0); pes={l:(s.p('foot_'+l,s.J['foot_'+l][0]),s.T['foot_'+l][0].copy()) for l in'lr'}; s.pose(base,fb); bal=0
        if ac=='Correr':
            for w in('spine_01','spine_02'): s.gira(w,giro('x',3))
            s.tr=s.T['spine_03'][0]; o=s.p('spine_03',s.J['spine_03'][0]); bal=float((s.tr.T@(s.p('hand_r',s.J['hand_r'][0])-o))[1])
            if not hasattr(s,'mb'): s.mb=np.mean([(lambda T:(T['spine_03'][0].T@(s.p('hand_r',s.J['hand_r'][0])-s.p('spine_03',s.J['spine_03'][0])))[1])(s.pose(base,i)) for i in range(24)]); return s.quadro(ac,f)
            b=float(np.clip(bal-s.mb,-.3,.3)); k={**G_,'m':(-.375,-.10+.42*b,-.27-.12*abs(b)),'z':(-.62,-.76,.10-.35*b),'e':(0,-.3,-.95),'pu':(.300,-.215-.10*b,PUZ if PUZ is not None else -.04),'n':(.90,-.42,.04)}
        else:
            c_=.34; s.gira('pelvis',giro('z',k['gq'])@giro('x',k['inc']*c_),np.array(k['q'],float))
            for w in('spine_01','spine_02','spine_03'): s.gira(w,giro('z',k['gp']/3)@giro('x',k['inc']*(1-c_)/3)@giro('y',k['lado']/3))
            s.gira('neck_01',giro('x',-k['inc']*.74)@giro('z',-(k['gq']+k['gp'])*.72))
            for l in'lr': p,R=pes[l]; s.perna(l,p+np.array(k['pe' if l=='l' else 'pd'],float),R,k['calc'] if l=='r' and k['calc']>1 else 0)
        A=s.tr=s.T['spine_03'][0]
        h_=min(max((k['m'][2]-.10)/.44,0),1); s.gira('clavicle_r',A@giro('y',22*h_)@A.T)   # ombro sobe com a mao
        o=s.p('spine_03',s.J['spine_03'][0]); W=lambda v:o+A@np.array(v,float); D_=lambda v:un(A@np.array(v,float))
        # ---- espada: mao direita ----
        c,z,e0=W(k['m']),D_(k['z']),A@np.array(k['e'],float); J=s.J; h0,h1=J['hand_r']; zl=V(0,-1,0); dl=un(h1-h0); dl=un(dl-zl*(dl@zl)); Bl=np.stack([zl,dl,np.cross(zl,dl)],1); e=un(e0-z*(e0@z)); w=1.
        if ac in('Parado','Correr'): w=0
        else: a,b=IMP[ac]; w=float(np.clip(min((f-3)/(a-6),(FIM[ac]-2-f)/(FIM[ac]-4-b)),0,1)); w=w*w*(3-2*w)
        nat=e
        for _ in range(4):
            Rh=np.stack([z,e,np.cross(z,e)],1)@Bl.T; e2,pu=s.braco('r',c-Rh@(J['PEG_r']-h0),(-.75,.45,-.70) if k['m'][2]<.2 else (-.95,.0,-.30)); fa=un(pu-e2); nat=un(fa-z*(fa@z)); e=un(un(e0-z*(e0@z))*w+nat*(1-w)); e=un(e-z*(e@z))
        Rh=np.stack([z,e,np.cross(z,e)],1)@Bl.T; T=s.T; t=pu-Rh@h0; T['hand_r']=(Rh,t); T['ESPADA']=(np.stack([e,np.cross(z,e),z],1),Rh@J['PEG_r']+t)
        # ---- escudo: antebraco esquerdo ----
        e2,pu=s.braco('l',W(k['pu']),(.95,.25,-.45)); fa=un(pu-e2); n=D_(k['n']); n=un(n-fa*(n@fa)); h=np.cross(fa,n); ph=math.radians(4); Z=math.sin(ph)*fa+math.cos(ph)*h; X=-(math.cos(ph)*fa-math.sin(ph)*h); T['ESCUDO']=(np.stack([X,-n,Z],1),e2+fa*.165+n*.070-Z*.02)
        return T
def apruma(h):   # em cada pose-chave acha a altura do punho que deixa o escudo em pe
    global PUZ
    def melhor(ac,f,ler,por):
        L=[]
        for z in np.arange(-.22,.13,.02): por(z); h.CV={}; T=h.quadro(ac,f); L.append((float(T['ESCUDO'][0][2,2])-.25*abs(z-ler),z))
        return max(L)[1]
    z0=G_['pu'][2]; 
    def pg(z): G_['pu']=(*G_['pu'][:2],z)
    zz=melhor('Parado',0,z0,pg); pg(zz); PUZ=None; q=[]
    for f in range(0,24,4):
        def pj(z): global PUZ; PUZ=z
        q.append(melhor('Correr',f,-.05,pj))
    PUZ=float(np.mean(q))
    for n,L in GOLPES.items():
        for f,d in L:
            if f in(0,FIM[n]): d['pu']=G_['pu']; continue
            def pk(z,d=d): d['pu']=(*d['pu'][:2],float(z))
            pk(melhor(n,f,d['pu'][2],pk))
    h.CV={}
PUZ=-.04
def monta(): P=D.monta(); h=Lya(D.J); h.prep(); apruma(h); return P,h
