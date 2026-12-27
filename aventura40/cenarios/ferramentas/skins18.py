# 18 skins de dez/2026: cada uma parte da roupa mais parecida (BASE18 no heroi.py): some com peças (tira), repinta (pinta), troca cores (cores/mais) e soma peças (add/fim). Receitas em skins18_pecas.py
import re
exec(open('skins18_pecas.py').read()); exec(open('skins15_pecas.py').read()); R18=SK18.get(HRN,{})
TIRA18=R18.get('tira',lambda n,b,m,w:False); PINTA18=R18.get('pinta',lambda n,b,m,w:None); PC18=R18.get('cab',lambda n,m,z:m)
assert _S.count("\nM={k:mat(k,c)")==1; _S=_S.replace("\nM={k:mat(k,c)","\nC.update(dict(%s))\nM={k:mat(k,c)"%R18.get('cores',''),1)
_S=_S.replace("def es(l,e","""_P0=P; PEC=[]
def P(o,b,m=None):
    bpy.context.view_layer.update(); w=o.matrix_world@(sum((Vector(c) for c in o.bound_box),Vector())/8); mm=m or (o.data.materials[0].name if o.data.materials else '?'); n=len(PEC); q=PINTA18(n,b,mm,w)
    r=_P0(o,b,q or m); PEC.append((n,b,mm,w))
    if TIRA18(n,b,mm,w): o.hide_render=True
    return r
def es(l,e""",1)
_S=re.sub(r'^(def c_\(o,m\):.*)$',lambda q:q.group(1)+"""
_c0=c_; NC18=[]
def c_(o,m):
    n=len(NC18); NC18.append((n,m,tuple(round(v,2) for v in o.location))); q=PC18(n,m,o.location)
    if q is None: o.hide_render=True; return o
    return _c0(o,q)""",_S,count=1,flags=re.M)
_aj18="""
S3,S1='spine_03','spine_01'
def PQ(o,m,b=S3): return _P0(o,b,m)
def HD(o,m): ajeita(o); r=_P0(o,'Head',m); r.visible_shadow=False; return r
def CV0(pts,rs):
    cu=bpy.data.curves.new('k','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; s_=cu.splines.new('BEZIER'); s_.bezier_points.add(len(pts)-1)
    for q_,p_,r_ in zip(s_.bezier_points,pts,rs): q_.co=p_; q_.handle_left_type=q_.handle_right_type='AUTO'; q_.radius=r_
    o=bpy.data.objects.new('k',cu); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); return bpy.context.object
def CV(pts,rs,m,b=S3): return _P0(CV0(pts,rs),b,m)
def HC(pts,rs,m): r=_P0(CV0([PIV+(Vector(p)-PIV)*HK+Vector((0,0,HZ)) for p in pts],[r_*HK for r_ in rs]),'Head',m); r.visible_shadow=False; return r
def QC(pts,rs,m): Q(CV0(pts,rs),m)
def pe(a,b,r,m,o=S3,n=4,ch=.4):   # pena ou mecha: cone achatado
    k=co(a,b,r,.004,n,False); return _P0(k,o,m)
def estr(x,y,z,s,m,b=S3,f=None): [ (f or (lambda o:_P0(o,b,m)))(co((x,y,z),(x+dx*s,y,z+dz*s),s*.28,.002,4,False)) for dx,dz in((0,1),(0,-1),(.75,0),(-.75,0))]
def XR(sg): return lambda x,dy=0,dz=0:(sg*x,-.07+dy,1.44+dz)
if 'T' not in globals() or not callable(T):
    def T(o,m): o.data.materials.clear(); o.data.materials.append(M[m]); bpy.context.view_layer.update(); w=o.matrix_world.copy(); o.parent=TB; o.matrix_parent_inverse=TB.matrix_world.inverted(); o.matrix_world=w
def semT(): [setattr(o,'hide_render',True) for o in TB.children]
def cl_(sg): return 'clavicle'+('_l' if sg<0 else '_r')
def lado(sg): return '_l' if sg<0 else '_r'
def QS(z0): [setattr(o,'hide_render',True) for o in G.children if o.type=='MESH' and (o.matrix_world@(sum((Vector(c) for c in o.bound_box),Vector())/8)).z>z0]
def gola(R,z,m1,m2,n=16,ab=.0,comp=.12,r=.05,y0=-.03,b=S3):   # gola de pelo
    for i in range(n):
        a=i*math.tau/n+.2
        if abs(math.atan2(math.sin(a-math.pi/2),math.cos(a-math.pi/2)))<ab: continue
        pe((math.cos(a)*R*.72,y0+math.sin(a)*R*.55,z+.03),(math.cos(a)*(R+comp*.6),y0+math.sin(a)*(R*.72+comp*.5),z-comp*(.8+.3*(i%3)/2)),r,m1 if i%3 else m2,b,6)
FX=[]
def faixa(b,A,ang,lg,w0,w1,m,m2,k=1,fl=.1,tip=.12,st=None,bd=True):   # pano pendurado que balança
    NCf,NRf=6,9; me_=bpy.data.meshes.new('fx'); me_.from_pydata([(0,0,0)]*((NCf+1)*(NRf+1)),[],[(j*(NCf+1)+i,j*(NCf+1)+i+1,(j+1)*(NCf+1)+i+1,(j+1)*(NCf+1)+i) for j in range(NRf) for i in range(NCf)]); [me_.materials.append(M[x]) for x in(m,m2,st or m)]
    for p_ in me_.polygons: i,j=p_.index%NCf,p_.index//NCf; p_.material_index=1 if bd and i in(0,NCf-1) and w1>.09 or j==NRf-1 else 2 if st and (i*7+j*5)%9==0 else 0; p_.use_smooth=True
    o=bpy.data.objects.new('fx',me_); sc.collection.objects.link(o); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.012; FX.append((o,b,Vector(A),ang,lg,w0,w1,k,fl,tip,NCf,NRf)); return o
def FXU(sw,on):
    for z_,(o,b,A,ang,lg,w0,w1,k,fl,tip,n_,r_) in enumerate(FX):
        d=delta(b); f=d.to_3x3()@Vector((0,1,0)); Yw=Matrix.Rotation(math.atan2(-f.x,f.y),3,'Z'); a0=d@A; nn=Vector((math.sin(ang),math.cos(ang),0)); tg=Vector((math.cos(ang),-math.sin(ang),0)); s_=sw*k
        px_=[0]*(r_+1)
        if b=='pelvis' and k>=.7:   # pano de trás e dos lados: a perna que recua empurra o pano
            PT=[]
            for l_ in('_l','_r'):
                A_,B_,C_=[ler(n+l_).translation for n in('thigh','calf','foot')]; PT+=[A_.lerp(B_,q_/6) for q_ in range(7)]+[B_.lerp(C_,q_/6) for q_ in range(1,7)]
            N_=Yw@nn; T_=Yw@tg
            for j in range(1,r_+1):
                t=j/r_; z=a0.z-lg*t*math.cos(min(1.1,s_*.8)); c_o=a0+Yw@(nn*fl*t+Vector((0,-s_*.95*t**1.3*lg,0))); c_o.z=z; e_=[(q-c_o).dot(N_)+.115 for q in PT if abs(q.z-z)<.12 and abs((q-c_o).dot(T_))<(w0+(w1-w0)*t)*.5+.07]; px_[j]=max(px_[j-1]*.96,min(.6,max([0]+e_)))
            for _ in range(2): px_=[px_[0]]+[max(px_[j],(px_[j-1]+px_[min(r_,j+1)])/2) for j in range(1,r_+1)]
        for j in range(r_+1):
            t=j/r_
            for i in range(n_+1):
                u=i/n_*2-1; o.data.vertices[j*(n_+1)+i].co=a0+Yw@(nn*(px_[j]+fl*t+.022*t*math.sin(on+t*4+z_)-.012*u*u)+tg*u*(w0+(w1-w0)*t)*.5+Vector((0,-s_*.95*t**1.3*lg,0)))+Vector((0,0,-lg*t*math.cos(min(1.1,s_*.8))-tip*(1-abs(u))*t**6))
        o.data.update()
"""
if HRN=='brul': a_='(.3+.09*tri+.04*pf) if VA==0'; assert a_ in _S; _S=_S.replace(a_,'(.38+.1*tri+.03*pf if globals().get("CORRE") else .68+.05*tri+.02*pf) if VA==0'); a_='(.62 if mon else 1)'; assert a_ in _S; _S=_S.replace(a_,'(.36 if mon else 1)')
_a="RT=bpy.data.meshes.new('rt')"; assert _S.count(_a)==1; _S=_S.replace(_a,_aj18+R18.get('add','')+"\n"+_a)
_S+="""
[setattr(o_[0],'parent',R0) for o_ in FX]; [BRI.append(NM.index(k_)) for k_ in %r if NM.index(k_) not in BRI]
_ac18=acessorios
def acessorios(*a,**k): _ac18(*a,**k); FXU(a[0],a[1]); up()
def rabo_alto(base,idx,lg,esc=1,ab=1):   # rabo de cavalo com as mechas soltas do cabelo
    global rabo
    _rb=rabo
    def rabo(sw,on):
        _rb(sw,on); d=delta(H); hd=lambda p: d@(PIV+(Vector(p)-PIV)*HK+Vector((0,0,HZ))); f=d.to_3x3()@Vector((0,1,0)); Yw=Matrix.Rotation(math.atan2(-f.x,f.y),3,'Z'); s2=min(sw,.16+.3*sw)
        for n,k in enumerate(idx):
            u=(n/(max(1,len(idx)-1)))*2-1; w1,w2=.025*math.sin(on+k*.9),.045*math.sin(on+1+k*.9); a=hd(base); L=[a]+[a+Yw@Vector(p) for p in((u*.05*ab,-.08,.03),(u*.1*ab+w1,-.16-.2*s2,-.1),(u*.12*ab-w1,-.18-.5*s2,-lg*.6+.1*s2),(u*.17*ab+w2,-.15-.8*s2,-lg+.3*s2+.08*abs(u)))]; R=[v*esc for v in(.03,.052,.058,.05,.006)]
            for g_,p,r in zip(RAB[k].data.splines[0].bezier_points,L,R): g_.co=p; g_.radius=r
            RAB[k].data.update_tag()
def some(idx): [setattr(RAB[k],'hide_render',True) for k in idx]
"""%(list(R18.get('bri',())),)+R18.get('fim','')
