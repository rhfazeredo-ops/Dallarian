"""Foto lisa dos monstros: entra no lugar de pix.leve. Cada cor do modelo (pelo, claro, olho...) vira uma CLASSE cinza; o jogo pinta depois (povo.js).
SAI=<pasta> guarda <n>.png (cinza) e <n>_m.png (classe), n = quadro*8+direção na ordem da receita."""
import bpy,math,os,sys,json,numpy as np
from mathutils import Vector,Matrix
KR=float(os.environ.get('KR','0')); AM=int(os.environ.get('AM','10')); SAI=os.environ.get('SAI','/tmp/mob5'); SO=os.environ.get('SO'); SO={int(x) for x in SO.split(',')} if SO else None
NIV=(0,.5,1.); IDC=[(NIV[a],NIV[b],NIV[c]) for a in range(3) for b in range(3) for c in range(3)][1:]
E_={'n':0,'mt':{},'cl':[]}
SEMPERNA=os.environ.get('SEMPERNA'); PINT=os.environ.get('PINT','/home/claude/mobs5/pint'); GIRA=os.environ.get('GIRA'); GI=[0]
LUZ={'olho','fogo','fogo2','lava','lava2','raio','luz','gema','brilho','veneno','ciano','vela','olho2'}
def grupo():
    if 'pas' in bpy.data.node_groups: return bpy.data.node_groups['pas']
    g=bpy.data.node_groups.new('pas','ShaderNodeTree'); g.interface.new_socket('v',in_out='OUTPUT',socket_type='NodeSocketFloat'); v=g.nodes.new('ShaderNodeValue'); v.name='V'; o=g.nodes.new('NodeGroupOutput'); g.links.new(v.outputs[0],o.inputs[0]); return g
def classe(n):
    if n in E_['mt']: return E_['mt'][n]
    i=len(E_['cl']); E_['cl'].append(n); assert i<26,('classes demais',E_['cl']); m=bpy.data.materials.new('k_'+n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); L=t.links
    out=t.nodes.new('ShaderNodeOutputMaterial'); mx=t.nodes.new('ShaderNodeMixShader'); gr=t.nodes.new('ShaderNodeGroup'); gr.node_tree=grupo(); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*[q**2.2 if q!=1 else 1. for q in IDC[i]],1)
    if n in LUZ: b=t.nodes.new('ShaderNodeEmission'); b.inputs[0].default_value=(.62,.62,.62,1)
    else:
        b=t.nodes.new('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.85; b.inputs['Specular IOR Level'].default_value=.15
        ge=t.nodes.new('ShaderNodeNewGeometry'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=E_.get('alto',1.); mr.inputs[3].default_value=.66; mr.inputs[4].default_value=1.12; oi=t.nodes.new('ShaderNodeObjectInfo'); m2=t.nodes.new('ShaderNodeMapRange'); m2.inputs[3].default_value=.93; m2.inputs[4].default_value=1.05; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; m3=t.nodes.new('ShaderNodeMath'); m3.operation='MULTIPLY'; m3.inputs[1].default_value=.612
        L.new(ge.outputs['Position'],sp.inputs[0]); L.new(sp.outputs[2],mr.inputs[0]); L.new(oi.outputs['Random'],m2.inputs[0]); L.new(mr.outputs[0],mu.inputs[0]); L.new(m2.outputs[0],mu.inputs[1]); L.new(mu.outputs[0],m3.inputs[0]); L.new(m3.outputs[0],b.inputs['Base Color'])
    L.new(gr.outputs[0],mx.inputs[0]); L.new(b.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); E_['mt'][n]=m; return m
def nome(m,inv): return inv.get(m.name,m.name[2:] if m.name.startswith('k_') else m.name.split('.')[0])
def luzes(sc):
    if E_.get('lz'): return
    E_['lz']=1; l=sc.objects['sol']; l.data.energy=3.0; l.data.angle=float(os.environ.get('AN','.03')); l.data.color=(1,.95,.86); l.rotation_euler=(math.radians(42),math.radians(-30),0)
    k=bpy.data.objects.new('ct',bpy.data.lights.new('ct','SUN')); k.data.energy=1.1; k.data.color=(.55,.70,1); sc.collection.objects.link(k); k.rotation_euler=(math.radians(-60),math.radians(35),0); sc.cycles.max_bounces=int(os.environ.get('MB','0'))
    sc.cycles.use_denoising=False; sc.render.film_transparent=True; sc.render.use_persistent_data=bool(int(os.environ.get('PD','1')))
FRE=os.environ.get('FRE')
def corte(R,yc):
    m=bpy.data.materials.get('fre_')
    if not m:
        m=bpy.data.materials.new('fre_'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new; g=N('ShaderNodeNewGeometry'); d=N('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.name='D'; c=N('ShaderNodeMath'); c.operation='LESS_THAN'; c.name='C'; e=N('ShaderNodeEmission'); o=N('ShaderNodeOutputMaterial'); t.links.new(g.outputs['Position'],d.inputs[0]); t.links.new(d.outputs['Value'],c.inputs[0]); t.links.new(c.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0])
    b=np.array(R.matrix_world.inverted())[1]; m.node_tree.nodes['D'].inputs[1].default_value=b[:3]; m.node_tree.nodes['C'].inputs[1].default_value=yc-b[3]; return m
ASAF=os.environ.get('ASAF'); SOASA=os.environ.get('SOASA')   # voo: recorte da asa de perto (|x| > ASAF do lado da camera); SOASA=so esse recorte
def corteasa(R,d,x):
    m=corte(R,0); s=1 if np.array(R.matrix_world)[1,0]<0 else -1; b=np.array(R.matrix_world.inverted())[0]; m.node_tree.nodes['D'].inputs[1].default_value=-s*b[:3]; m.node_tree.nodes['C'].inputs[1].default_value=-x+s*b[3]; return m
def leve5(sc,PX,CORES=None,BR=(),ss=4,idm=None,tmp=None,**k):
    _PT['n']=_PT['u']=0
    if os.environ.get('SOPINT'): print('SOPINT',len(_PT.get('c',{})),flush=True); os._exit(0)
    G=sys.modules['__main__'].__dict__; n=E_['n']; E_['n']+=1
    if GIRA: open(f'{GIRA}/{os.path.basename(SAI)}.tot','w').write(str(n+1)); open(f'{GIRA}/{os.path.basename(SAI)}','a').write(json.dumps(_PT.get('po',{}))+'\n')
    vazio=np.zeros((PX,PX,4),np.uint8)
    if SO is not None and n not in SO and (n or GIRA): return vazio   # o quadro 0 sempre passa: acerta a altura do degradê e a ordem das classes
    if SO is not None and not n and os.path.exists(SAI+'/cl.json'): E_['pre']=json.load(open(SAI+'/cl.json'))['cl']
    global KR; KR=KR or (2.5 if PX<=176 else 2.2)
    f=f'{SAI}/{n}'
    if os.path.exists(f+'_m.png') and SO is None and not SOASA: return vazio
    os.makedirs(SAI,exist_ok=True); luzes(sc); inv={}; [inv.__setitem__(m.name,q) for q,m in G.get('M',{}).items() if m.name not in inv or q in G.get('CR',{}) and inv[m.name] not in G.get('CR',{})]
    vl=bpy.context.view_layer; vl.material_override=None; vl.update(); cam=sc.camera; MI=np.array(cam.matrix_world.inverted()); lado=cam.data.ortho_scale; Q=[]; zz=0
    ob=[o for o in sc.objects if o.type=='MESH' and not o.hide_render]
    dg=bpy.context.evaluated_depsgraph_get()
    for o in ob:
        ev=o.evaluated_get(dg); me=ev.to_mesh(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); ev.to_mesh_clear(); v=v.reshape(-1,3); w=np.array(o.matrix_world); p=v@w[:3,:3].T+w[:3,3]; Q.append((p@MI[:3,:3].T+MI[:3,3])[:,:2]); zz=max(zz,p[:,2].max()) if len(p) else zz
    if 'alto' not in E_: E_['alto']=max(.5,zz*1.0)
    for q in E_.pop('pre',[]): classe(q)
    for o in ob:
        for s in o.material_slots:
            if s.material and not s.material.name.startswith('k_'): s.material=classe(nome(s.material,inv))
    if SO is not None and n not in SO: return vazio
    Q=np.vstack(Q)/lado+.5; a,b=np.clip(Q.min(0)-.012,0,1),np.clip(Q.max(0)+.012,0,1); r=sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_min_y=map(float,a); r.border_max_x,r.border_max_y=map(float,b)
    r.resolution_x=r.resolution_y=round(PX*KR); V=grupo().nodes['V'].outputs[0]; cy=sc.cycles; cy.pixel_filter_type='BLACKMAN_HARRIS'
    if SOASA: V.default_value=1.; cy.samples=1; cy.filter_width=.01
    else: V.default_value=0.; cy.samples=AM; cy.filter_width=1.4; r.filepath=f+'.png'; bpy.ops.render.render(write_still=True); V.default_value=1.; cy.samples=1; cy.filter_width=.01; r.filepath=f+'_m.png'; bpy.ops.render.render(write_still=True); V.default_value=0.
    if ASAF and n%8 not in(0,4): vl.material_override=corteasa(G['R'],n%8,float(ASAF)); r.filepath=f+'_w.png'; bpy.ops.render.render(write_still=True); vl.material_override=None
    if SOASA: return vazio
    if FRE and n%8 in(0,1,7):   # o que fica na frente do cavaleiro: pontos do bicho com y < FRE
        vl.material_override=corte(G['R'],float(FRE)); r.filepath=f+'_f.png'; bpy.ops.render.render(write_still=True); vl.material_override=None
    json.dump(dict(cl=E_['cl'],cor={q:list(c) for q,c in G.get('CR',{}).items()} or {q:list(map(int,c)) for q,c in zip(G.get('M',{}),CORES or [])},PX=PX,KR=KR),open(SAI+'/cl.json','w')); return vazio
# ---- volumes "fundidos" viram blocos facetados que se cruzam (mesma malha em todo quadro: as faces não tremem)
def giro(k,d):   # o bloco nunca gira em volta do próprio eixo: guarda a referência do 1º quadro e só a inclina junto com o membro
    if 'g' not in _PT: f=_arq('_g'); _PT['g']=json.load(open(f)) if os.path.exists(f) else {}
    if k not in _PT['g']:
        X=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (0,1.,0)); X/=np.linalg.norm(X); _PT['g'][k]=[list(map(float,d)),list(map(float,X))]; json.dump(_PT['g'],open(_arq('_g'),'w'))
    a,X=map(np.array,_PT['g'][k]); c=float(a@d); v=np.cross(a,d); X=X+np.cross(v,X)+np.cross(v,np.cross(v,X))/(1+c) if c>-.999 else X; X-=d*(X@d); X/=np.linalg.norm(X)
    if GIRA:   # só conta: quantas vezes a regra antiga giraria o bloco
        o=np.cross(d,(0,0,1.) if abs(d[2])<.9 else (0,1.,0)); o/=np.linalg.norm(o)
        _PT['fl']=1; _PT['kd']=(k,list(map(float,d)))
    return X
def _arq(s):
    nb=os.path.basename(SAI); nb=nb[:-2] if nb.endswith('_i') else nb; f=f'{PINT}/{nb}{s}.json'; os.makedirs(os.path.dirname(f),exist_ok=True); return f
def bloco(q,seg=8,inc=1.04,fino=0,k=None):
    t=q[0]
    if t=='c':
        a,b,ra,rb=q[1],q[2],q[3]*inc,q[4]*inc; d=b-a; L=np.linalg.norm(d); d=d/L if L>1e-6 else np.array((0,0,1.)); R=[(-ra*.90,ra*.42),(-ra*.50,ra*.86)]; m=max(1,fino); R+=[(L*i/m,ra+(rb-ra)*i/m) for i in range(m+1)]+[(L+rb*.50,rb*.86),(L+rb*.90,rb*.42)]; c0=a
        X=giro(k,d); Y=np.cross(d,X); P=[c0+d*h+(X*math.cos(s)+Y*math.sin(s))*r for h,r in R for s in[(j+.5)*math.tau/seg for j in range(seg)]]; nr=len(R)
    else:
        c,e=q[1],q[2]*inc; R=[(-.93,.36),(-.60,.80),(0,1.),(.60,.80),(.93,.36)] if not fino else [(math.sin(u),math.cos(u)) for u in np.linspace(-1.35,1.35,fino+3)]; P=[c+e*np.array((math.cos(s)*r,math.sin(s)*r,h)) for h,r in R for s in[(j+.5)*math.tau/seg for j in range(seg)]]; nr=len(R)
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(nr-1) for j in range(seg)]+[tuple(range(seg))[::-1],tuple((nr-1)*seg+j for j in range(seg))]
    return np.array(P),F
_PT={}
def pintado(pinta,C,N,T):   # listra e mancha são pintadas UMA vez por bicho (e guardadas para a folha de parado): senão mudariam de lugar a cada quadro
    nb=os.path.basename(SAI); nb=nb[:-2] if nb.endswith('_i') else nb; f=f'{PINT}/{nb}.json'; os.makedirs(os.path.dirname(f),exist_ok=True)
    if 'c' not in _PT: _PT['c']=json.load(open(f)) if os.path.exists(f) else {}
    _PT['n']=_PT.get('n',0)+1; k=f"{_PT['n']}|{len(T)}|"+','.join(str(x) for x in T[::8])
    if k not in _PT['c']: _PT['c'][k]=[str(x) for x in pinta(C,N,T)]; json.dump(_PT['c'],open(f,'w'))
    return np.array(_PT['c'][k])
def vestido(reg,c,m,i,n):
    nb=os.path.basename(SAI); nb=nb[:-2] if nb.endswith('_i') else nb; f=f'{PINT}/{nb}_v.json'; os.makedirs(os.path.dirname(f),exist_ok=True)
    if 'v' not in _PT: _PT['v']=json.load(open(f)) if os.path.exists(f) else {}
    k=f'{m}|{i}|{n}|{len(c)}'
    if k not in _PT['v']: _PT['v'][k]=[int(x) for x in reg(c)<0]; json.dump(_PT['v'],open(f,'w'))
    return _PT['v'][k]
def acusa(P,F,cor,kd=None):   # só no modo GIRA: anel com mais de uma cor num bloco que a regra antiga giraria = mancha que pula
    kd=kd or _PT.pop('kd',None)
    if not kd: return
    cor_k,cor_d=kd
    sg=len(F[-1]); A=[list(map(str,cor[i*sg:i*sg+sg])) for i in range((len(F)-2)//sg)]; q=sum(len(set(a))>1 for a in A)
    if q: _PT.setdefault('po',{})[cor_k]=cor_d
def funde5(G,pinta,capas):
    if not _PT.get('u'): _PT['po']={}
    _PT['u']=_PT.get('u',0)+1; PR=G['PR']; tags=[]; C_=[]; N_=[]; T_=[]; ML=[]; FL_=[]
    for iq,q in enumerate(PR):
        P,F=bloco(q,8 if q[0]=='c' and max(q[3],q[4])>.05 or q[0]=='e' else 6,k=f"{_PT['u']}|{iq}|{len(PR)}"); FL_.append(_PT.pop('kd',0)); c=np.array([P[list(f)].mean(0) for f in F]); n=np.array([np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]]) for f in F]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); m=P.mean(0); s=np.sign(((c-m)*n).sum(1)); n=n*np.where(s==0,1,s)[:,None]; ML.append((P,F,len(C_))); C_+=list(c); N_+=list(n); T_+=[q[5]]*len(F)
    C_,N_,T_=np.array(C_),np.array(N_),np.array(T_); ms=pintado(pinta,C_,N_,T_) if pinta else T_
    def poe(P,F,ms):
        me=bpy.data.meshes.new('corpo'); me.from_pydata([tuple(map(float,p)) for p in P],[],F); us=sorted(set(ms)); [me.materials.append(G['M'][u]) for u in us]; me.polygons.foreach_set('material_index',[us.index(m) for m in ms]); me.update(); o=bpy.data.objects.new('corpo',me); G['sc'].collection.objects.link(o); o.parent=G['R']; G['VIV'].append(o)
    for j,(P,F,k) in enumerate(ML):
        if GIRA and FL_[j]: acusa(P,F,ms[k:k+len(F)],FL_[j])
        poe(P,F,[str(m) for m in ms[k:k+len(F)]])
    for ic,(m,fo,reg) in enumerate(capas):
        for iq,q in enumerate(PR):
            if SEMPERNA and G.get('ESP')!='raptor' and q[0]=='c' and min(abs(q[1][0]),abs(q[2][0]))>.05 and q[2][2]<q[1][2]: continue   # montaria: manta e sela só no tronco (na perna o pano piscava)
            if G.get('ESP')=='raptor' and q[0]=='c' and min(q[1][2],q[2][2])<.5: continue   # coxa e canela ficam fora da sela
            P,F=bloco(q,10,1.04,7,f"{_PT['u']}|{iq}|{len(PR)}"); c=np.array([P[list(f)].mean(0) for f in F]); ok=vestido(reg,c,f"{m}{ic}|{_PT.get('u',0)}",iq,len(PR)); GIRA and acusa(P,F,ok); F2=[f for f,o in zip(F,ok) if o]
            if not F2: continue
            ce=(q[1]+q[2])/2 if q[0]=='c' else q[1]
            if q[0]=='c': d=q[2]-q[1]; h=np.clip(((P-q[1])@d)/max(d@d,1e-9),0,1); w=P-q[1]-h[:,None]*d
            else: w=P-q[1]
            P2=P+w/np.maximum(np.linalg.norm(w,axis=1,keepdims=True),1e-6)*(fo+.004); us=sorted({i for f in F2 for i in f}); mp={i:j for j,i in enumerate(us)}; poe(P2[us],[tuple(mp[i] for i in f) for f in F2],[m]*len(F2))
    PR.clear()
