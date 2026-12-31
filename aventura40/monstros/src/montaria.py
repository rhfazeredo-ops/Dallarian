"""Montarias e bichos de voo com corpo orgânico (volumes fundidos), pelagem, penas em camadas e arreios.
python3 montaria.py <nome> [t]  nome: cavalo tigre lobog raposag ave grifo hipogrifo manticora, ou grifo_v hipogrifo_v manticora_v (voando)
Mesmo encaixe do fera.py: no chão 150 px, 7 colunas (6 corrida + parado); voando 240 px, 6 colunas; 8 direções. Cores em cores.json."""
import sys,json,os
from cena3d import *
from pix import *
from skimage.measure import marching_cubes
N=sys.argv[1]; T='t' in sys.argv[2:]; VOO=N.endswith('_v'); BA=N[:-2] if VOO else N; PP=54; K0=1.2; PX=240 if VOO else 200 if BA in('varano','galhado') else 150; Z0=.6 if VOO else .6 if BA=='galhado' else .5; S=math.sin; Co=math.cos; TAU=math.tau; A=np.array
sc=zera(); bpy.data.objects['sol'].data.energy=3.3; SS=3 if VOO else 4; camera(sc,PX/PP,(0,0,Z0),PX,ss=SS,elev=40); idm=mat_id()
R=bpy.data.objects.new('r',None); sc.collection.objects.link(R); R.scale=(K0,)*3; VIV=[]; M={}; MALHA={}
B0=dict(olho=(30,22,28),dente=(248,238,214),focinho=(48,46,62),garra=(56,50,62))
CAT=dict(
 cavalo=dict(pelo=(206,140,62),claro=(238,200,142),crina=(244,226,190),pata=(182,116,52),casco=(74,58,56),sela=(92,62,58),manta=(112,38,66),metal=(196,152,104)),
 tigre=dict(pelo=(150,192,214),claro=(232,242,246),crina=(44,62,88),pata=(176,210,226),olho=(90,200,255),sela=(92,62,48),manta=(66,50,56),metal=(240,190,76)),
 lobog=dict(pelo=(122,124,142),claro=(204,206,214),crina=(76,78,100),pata=(168,170,184),olho=(255,196,60),sela=(110,78,58),manta=(48,78,126),metal=(170,72,62)),
 raposag=dict(pelo=(74,184,226),claro=(238,246,252),crina=(34,120,178),pata=(58,160,208),olho=(255,255,255),focinho=(38,48,70),brilho=(190,240,255)),
 ave=dict(pelo=(214,206,226),claro=(244,240,248),crina=(236,238,250),pata=(102,72,104),bico=(92,80,128),asa=(186,172,212),membr=(236,230,246),olho=(255,120,60),sela=(150,40,52),manta=(168,46,54),metal=(224,150,56)),
 grifo=dict(pelo=(140,80,54),claro=(188,126,84),cara=(240,232,214),crina=(212,198,174),pata=(222,154,58),bico=(244,176,56),asa=(98,56,48),membr=(166,132,100),olho=(120,220,230),sela=(110,66,48),manta=(52,92,176),metal=(228,176,76)),
 hipogrifo=dict(pelo=(120,104,106),claro=(170,152,144),cara=(74,164,104),crina=(214,100,44),pata=(84,68,72),casco=(66,50,50),bico=(96,78,74),asa=(36,112,88),membr=(132,202,104),ponta=(206,122,52),chifre=(204,164,118),olho=(255,196,60),sela=(104,66,52),manta=(92,62,132),metal=(120,214,220)),
 varano=dict(pelo=(58,164,150),claro=(204,226,178),crina=(232,150,60),lista=(30,104,112),pata=(44,134,130),crista=(250,196,92),olho=(255,206,60),chifre=(238,220,184),garra=(60,50,62),sela=(116,70,48),manta=(150,44,56),metal=(232,176,76)),
 galhado=dict(pelo=(150,104,74),claro=(228,206,172),crina=(196,160,122),pata=(96,68,60),casco=(44,40,54),chifre=(206,184,154),ponta=(120,190,110),brilho=(110,255,90),olho=(60,40,48),focinho=(52,42,50),sela=(92,62,52),manta=(44,92,80),metal=(226,178,84)),
 manticora=dict(pelo=(206,108,52),claro=(214,182,160),crina=(140,66,34),juba=(176,90,44),lista=(66,40,40),pata=(196,164,146),chifre=(58,58,72),asa=(172,152,138),membr=(94,70,64),ferr=(92,104,128),ferr2=(62,72,96),ponta=(168,84,186),olho=(255,70,70),sela=(76,54,56),manta=(128,34,46),metal=(196,152,92)))
CR={**B0,**CAT[BA]}; [M.setdefault(n,mat(n,c)) for n,c in CR.items()]; CORES=list(CR.values()); NM=list(CR); BR=tuple(i for i,k in enumerate(CR) if k in('olho','brilho'))
def V3(*a): return Vector(a)
def novo(me,m,mtx):
    o=bpy.data.objects.new('p',me); sc.collection.objects.link(o)
    if not me.materials: me.materials.append(None)
    o.material_slots[0].link='OBJECT'; o.material_slots[0].material=M[m]; o.parent=R; o.matrix_local=mtx; VIV.append(o); return o
def malha(nome,f):
    if nome not in MALHA: f(); o=bpy.context.object; bpy.ops.object.shade_flat(); MALHA[nome]=o.data; bpy.data.objects.remove(o)
    return MALHA[nome]
def E(p,e,m,r=(0,0,0)): return novo(malha('esf',lambda:bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6)),m,Matrix.Translation(p)@Matrix.Rotation(r[2],4,'Z')@Matrix.Rotation(r[1],4,'Y')@Matrix.Rotation(r[0],4,'X')@Matrix.Diagonal((*e,1)))
def C(a,b,r0,r1,m,n=8):
    a,b=Vector(a),Vector(b); d=b-a; q=round(r1/max(r0,1e-4),1) if r1<=r0 else -round(r0/max(r1,1e-4),1); rm=max(r0,r1)
    return novo(malha('con%s_%d'%(q,n),lambda:bpy.ops.mesh.primitive_cone_add(vertices=min(n,6),radius1=1 if q>=0 else -q,radius2=q if q>=0 else 1,depth=1)),m,Matrix.Translation((a+b)/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((rm,rm,max(d.length,.01),1)))
# ---- volumes fundidos
PR=[]
def cap(a,b,ra,rb,t): PR.append(('c',A(a,float),A(b,float),ra,rb,t))
def eli(c,e,t): PR.append(('e',A(c,float),A(e,float),0,0,t))
def dist_(p,q):
    if q[0]=='c':
        ab=q[2]-q[1]; h=np.clip(((p-q[1])@ab)/max(ab@ab,1e-9),0,1); return np.linalg.norm(p-q[1]-h[...,None]*ab,axis=-1)-(q[3]+(q[4]-q[3])*h)
    v=(p-q[1])/q[2]; k0=np.linalg.norm(v,axis=-1); k1=np.linalg.norm(v/q[2],axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
from liso import funde5 as _f5
def funde(pinta=None,k=.045,h=.021,capas=()): _f5(globals(),pinta,capas)
def funde_velha(pinta=None,k=.045,h=.021,capas=()):
    """malha única de tudo que está em PR; pinta(p,n,t) escolhe o material; capas = [(material, folga, região(p))] vestem o corpo"""
    lo=np.min([np.minimum(q[1],q[2])-.36 if q[0]=='c' else q[1]-q[2]-.06 for q in PR],0); hi=np.max([np.maximum(q[1],q[2])+.36 if q[0]=='c' else q[1]+q[2]+.06 for q in PR],0)
    ax=[np.arange(lo[i],hi[i],h) for i in range(3)]; P=np.stack(np.meshgrid(*ax,indexing='ij'),-1); sh=P.shape[:3]; f=P.reshape(-1,3).astype(np.float32); d=None
    for q in PR:
        e=dist_(f,q)
        if d is None: d=e
        else: w=np.maximum(k-np.abs(d-e),0)/k; d=np.minimum(d,e)-w*w*k*.25
    d=d.reshape(sh); tags=[q[5] for q in PR]
    def faz(F,mat_):
        if F.min()>=0: return
        v,fa,_,_=marching_cubes(F,0,spacing=(h,)*3); v=v+lo; v_=v[fa]; c=v_.mean(1); n=np.cross(v_[:,1]-v_[:,0],v_[:,2]-v_[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
        me=bpy.data.meshes.new('corpo'); me.from_pydata(v.tolist(),[],fa[:,::-1].tolist() if False else fa.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(fa))
        if mat_: ms=[mat_]*len(fa)
        else:
            D=np.stack([dist_(c,q) for q in PR]); i=D.argmin(0); t=A(tags)[i]; ms=pinta(c,n,t) if pinta else t
        ms=A(ms); us=sorted(set(ms.tolist())); [me.materials.append(M[u]) for u in us]; ix=np.zeros(len(ms),int)
        for j,u in enumerate(us): ix[ms==u]=j
        me.polygons.foreach_set('material_index',ix); me.update(); o=bpy.data.objects.new('corpo',me); sc.collection.objects.link(o); o.parent=R; VIV.append(o)
    # normal para fora: o campo cresce para fora, então confere o sinal uma vez
    faz(d,None); [faz(np.maximum(d-fo,reg(P)),m) for m,fo,reg in capas]; PR.clear()
def caixa(y0,y1,z0,x=9): return lambda p: np.maximum(np.maximum(y0-p[...,1],p[...,1]-y1),np.maximum(z0-p[...,2],np.abs(p[...,0])-x))
def anel(c,n,e,r=.3):   # fita em volta: perto do plano (c,n)
    n=A(n,float)/np.linalg.norm(n); c=A(c,float); return lambda p: np.maximum(np.abs((p-c)@n)-e,np.linalg.norm(p-c,axis=-1)-r)
# ---- pelagem e penas
LOTE={}
def poli(vs,fs,m,g=0): L=LOTE.setdefault((m,g),([],[])); b=len(L[0]); L[0].extend(tuple(v) for v in vs); L[1].extend(tuple(b+i for i in f) for f in fs)
def solta():
    for (m,g),(v,f) in LOTE.items(): me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); novo(me,m,Matrix())
    LOTE.clear()
def pena(a,d,l,w,n,m,g=0,curva=0):   # folha com nervura alta: dois tons de luz
    a,d,n=Vector(a),Vector(d).normalized(),Vector(n).normalized(); s=d.cross(n).normalized(); n=s.cross(d); V=[]
    for u,q in((0,.45),(.3,.95),(.65,1),(.88,.62),(1,.0)): c=a+d*l*u-n*curva*l*u*u; V+=[c-s*w*q-n*w*.35,c+n*w*.12,c+s*w*q-n*w*.35]
    F=[]; [F.extend([(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]) for i in range(4)]; poli(V,F,m,g)
def tufo(a,d,l,r,m,g=0,cai=.35):   # mecha de pelo: cone que se curva para baixo
    a,d=Vector(a),Vector(d).normalized(); s=d.cross(V3(0,0,1)); s=s.normalized() if s.length>.05 else V3(1,0,0); t=s.cross(d); V=[]; F=[]; n=6
    for u,q in((0,1),(.45,.85),(.8,.42)): c=a+d*l*u-V3(0,0,1)*cai*l*u*u; V+=[c+(s*Co(k*TAU/n)+t*S(k*TAU/n))*r*q for k in range(n)]
    V.append(a+d*l-V3(0,0,1)*cai*l); [F.append((n*j+k,n*j+(k+1)%n,n*j+n+(k+1)%n,n*j+n+k)) for j in(0,1) for k in range(n)]; F+=[(2*n+k,2*n+(k+1)%n,3*n) for k in range(n)]; poli(V,F,m,g)
def fio(pts,r,m,n=6): [C(a,b,r,r,m,n) for a,b in zip(pts,pts[1:])]
def ik(a,b,l1,l2,s):   # dobra no plano y-z; s = lado do joelho (-1 frente, +1 trás)
    a,b=Vector(a),Vector(b); d=b-a; D=min(d.length,l1+l2-.003); u=d.normalized(); p=V3(0,s,0); p=(p-u*p.dot(u)).normalized(); c=(l1*l1+D*D-l2*l2)/(2*l1*D); c=max(-1,min(1,c)); return a+u*l1*c+p*l1*math.sqrt(1-c*c)
# ---- quadrúpede
def passo(f,mo): return (.035*S(f*TAU*2+.6)+.01,.09*S(f*TAU+.5)) if mo=='corre' else ((.05*S(f*TAU),.03) if VOO else (0,0))
FASE=(.0,.12,.52,.64)   # frente e, frente d, trás e, trás d (galope)
def pernas(f,mo,c,H,L,W,tip,rf,rt,esp=.62,tag=('pelo','pata')):
    """tip = 'pata' | 'casco' | 'garra' (só na frente, como águia). Devolve [(pé, tornozelo, trás?)]"""
    o=[]
    for i in range(4):
        s=-1 if i%2==0 else 1; tr=i>=2; q=c(s*W*esp,L*.6 if tr else -L*.5,H-.05); r=rt if tr else rf; h1=H*(.33 if tr else .24); amp=.27*H/.5
        if mo=='corre': ph=(f+FASE[i])%1; y=Co(ph*TAU)*amp; al=max(0,S(ph*TAU))*.17*(H/.5); dob=max(0,S(ph*TAU))
        else: y=(.07 if tr else -.01)+(.03 if i in(1,2) else 0); al=dob=0
        p=V3(q.x+s*.015,(L*.6 if tr else -L*.5)+y+(.06 if tr else -.02),.045+al); a=(.5+.5*dob) if tr else (.08-1.05*dob); t=p+V3(0,S(a)*h1 if tr else -S(-a)*h1*-1,Co(a)*h1)
        if not tr: t=p+V3(0,-S(-a if a<0 else 0)*h1,Co(a)*h1)
        if VOO:
            if tr: p=q+V3(s*.02,.2+.03*S(f*TAU),-.34); t=q+V3(s*.02,.15,-.2)
            else: p=q+V3(s*.02,-.17,-.3+.02*S(f*TAU)); t=q+V3(s*.02,-.17,-.15)
        ll=(q-V3(0,0,h1*.86+.045)).z*.56; ll=max(ll,(q-t).length*.52); j=ik(q,t,ll,ll,-1 if tr else 1)
        ga=tip=='garra' and not tr; T0=tag[0]; T1='pata' if ga else tag[1]
        cap(q+V3(-s*.03,0,.02),j,r[0],r[1],T0); cap(j,t,r[1]*.92,r[2],T0 if not ga else T1); cap(t,p+V3(0,0,.02),r[2]*.95,r[3],T1); o.append((p,t,tr,s,j))
        if tip=='pata' or (tip=='garra' and tr): eli(p+V3(0,-.035,.005),(r[3]*1.45,r[3]*1.9,r[3]*.95),T1); [C(p+V3(k*r[3]*.75,-.035-r[3]*1.45,.0),p+V3(k*r[3]*.85,-.035-r[3]*2.35,-.03),.018,.003,'garra',5) for k in(-1,0,1)]
        if tip=='casco' or (tip=='casco2' and tr): C(p+V3(0,.0,.045),p+V3(0,-.02,-.035),r[3]*.95,r[3]*1.4,'casco',10)
        if ga or (tip=='casco2' and not tr):
            for k in(-1,0,1): e=p+V3(k*.055,-.12+.02*abs(k),-.015); C(p,e,.03,.024,'pata',6); C(e,e+V3(k*.012,-.05,-.03),.022,.002,'garra',5)
            C(p,p+V3(0,.06,-.02),.024,.003,'garra',5)
    return o
def olhos(n1,dx,dy,dz,t,m='olho'): [E((n1.x+s*dx,n1.y+dy,n1.z+dz),(t*.8,t,t),m) for s in(-1,1)]
def sela(c,H,W,y=-.03,alt=.0):
    z=H+W+alt; eli_=E; E(c(0,y,z+.012),(W*.72,.13,.05),'sela'); E(c(0,y-.13,z+.06),(W*.5,.035,.06),'sela'); E(c(0,y+.13,z+.055),(W*.66,.035,.07),'sela'); E(c(0,y-.135,z+.11),(.03,.028,.03),'metal'); [E(c(s*W*.45,y+.135,z+.1),(.025,.025,.03),'metal') for s in(-1,1)]
    for s in(-1,1): fio([c(s*W*1.12,y-.02,z-.12),c(s*W*1.24,y-.02,z-.28)],.012,'sela',5); E(c(s*W*1.25,y-.03,z-.3),(.018,.04,.018),'metal')
def manto(c,H,W,y0=-.24,y1=.24,zb=.02):
    o=c(0,0,0); a,b,z=y0+o.y,y1+o.y,H-zb+o.z; return [('metal',.024,caixa(a,b,z)),('manta',.034,caixa(a+.035,b-.035,z+.04)),('sela',.02,caixa(o.y-.07,o.y-.03,H-W*1.3+o.z))]
def cauda(c,L,H,W,f,pts,rs,t):   # corrente de volumes que balança
    P=[c(0,L*1.0,H+W*.45)]
    for k,(y,z) in enumerate(pts): P.append(P[-1]+V3(.05*S(f*TAU-k*.8)*(1 if VOO or f else .4),y,z))
    for k in range(len(pts)): cap(P[k],P[k+1],rs[k],rs[k+1],t if isinstance(t,str) else t[k])
    return P
def tronco(c,H,L,W,peito=1.0,garupa=1.0,tag='pelo'):
    eli(c(0,-L*.42,H-.01),(W*1.12*peito,L*.44,W*1.22*peito),tag); eli(c(0,L*.05,H+.0),(W*1.02,L*.62,W*1.0),tag); eli(c(0,L*.6,H+.02),(W*1.1*garupa,L*.44,W*1.08*garupa),tag); cap(c(0,-L*.5,H+W*.45),c(0,L*.6,H+W*.45),W*.55,W*.55,tag)
def pinta_base(lista=None,H=.5,barriga=True):
    def g(p,n,t):
        t=t.astype('<U8').copy(); e=t=='pelo'
        if barriga: t[e&(p[:,2]<H-.06)&(n[:,2]*NS<-.55)&(np.abs(p[:,0])<.14)]='claro'
        if lista: m_,fn=lista; t[(t==('pelo'))&fn(p)]=m_
        return t
    return g
NS=1
# ---- asas
def asa_voo(c,o,s,f,tipo,t=1.0,cor=('asa','membr','asa')):
    fl=S(f*TAU); a1=.25+.62*fl; a2=a1-.18-.5*S(f*TAU-1.0+1.57)*.7; X=V3(s,0,0)
    d=lambda a,y=0:V3(s*Co(a),y,S(a)); om=V3(*o); co_=om+d(a1+.25,-.18)*.42*t; pu=co_+d(a2,-.12)*.46*t; po=pu+d(a2-.12,.12)*.3*t; nb=d(a1+math.pi/2); nm=d(a2+math.pi/2)
    if s*nb.x>0 and False: nb=-nb
    if tipo=='pena':
        for k in range(8): u=k/7; b=pu.lerp(po,u); ang=1.25*(1-u)+.12; dr=(d(a2-.1)*S(1.45-ang*.95)+V3(0,1,0)*Co(1.45-ang*.95)*1.0); pena(b,dr,(.62-.1*abs(u-.6))*t,.062*t,nm,cor[0],k%2,.1)
        for k in range(9): u=k/8; b=co_.lerp(pu,u); pena(b,V3(0,1,-.0)+d(a2)*(.1+.34*u),(.5+.08*u)*t,.066*t,nm,cor[0],2+k%2,.1)
        for k in range(6): u=k/5; b=om.lerp(co_,u); pena(b,V3(0,1,0)+d(a1)*.08,.46*t,.08*t,nb,cor[0],4+k%2,.08)
        up=lambda n_:n_*.022
        for k in range(16): u=k/15; b=om.lerp(co_,u/.42) if u<.42 else co_.lerp(pu,(u-.42)/.4) if u<.82 else pu.lerp(po,(u-.82)/.18); n_=nb if u<.42 else nm; pena(b+up(n_),V3(0,1,0)+d(a2)*.34*u,.29*t,.056*t,n_,cor[1],6+k%2,.05); pena(b-up(n_),V3(0,1,0)+d(a2)*.34*u,.29*t,.056*t,-n_,cor[1],8+k%2,.05)
        for k in range(14): u=k/13; b=om.lerp(co_,u/.45) if u<.45 else co_.lerp(pu,(u-.45)/.55); n_=nb if u<.45 else nm; pena(b+up(n_)*2+V3(0,-.03,0),V3(0,1,0)+d(a2)*.2*u,.16*t,.045*t,n_,cor[2],10+k%2,.05)
        C(om,co_,.055*t,.045*t,cor[2]); C(co_,pu,.045*t,.034*t,cor[2]); C(pu,po,.034*t,.012,cor[2])
    else:
        base=om+V3(0,.42*t,-.02); g1=pu+V3(0,.0,0); T_=[po+d(a2-.2,.0)*.2*t, pu+d(a2-.35,1.0).normalized()*.62*t, pu+(d(a2)*.05+V3(0,1,-.1)).normalized()*.6*t, co_+V3(0,.62*t,-.06), base]
        C(om,co_,.05*t,.04*t,'asa'); C(co_,pu,.04*t,.03*t,'asa'); E(pu,(.04*t,)*3,'asa'); C(pu,pu+d(a2+.7,-.4)*.13*t,.026*t,.003,'chifre',6)
        ori=[pu,pu,pu,co_,om]
        for k in range(4): C(ori[k],T_[k],.024*t,.006,'asa',6); C(T_[k],T_[k]+(T_[k]-ori[k]).normalized()*.05,.012,.002,'chifre',5)
        for k in range(4):
            a,b=T_[k],T_[k+1]; oa,ob=ori[k],ori[k+1]; m1=a.lerp(b,.33).lerp((oa+ob)/2,.3); m2=a.lerp(b,.62).lerp((oa+ob)/2,.26); mm=a.lerp(b,.5).lerp((oa+ob)/2,.62)
            V=[oa,a,m1,m2,b,ob,mm]; poli(V,[(0,1,2,6),(6,2,3),(6,3,4,5)]+([(0,6,5)] if oa!=ob else []),'membr',k)
        poli([om,co_,co_.lerp(base,.5)+V3(0,.1,0),base],[(0,1,2,3)],'membr',5)
def asa_fechada(c,H,L,W,s,tipo,t=1.0,cor=('asa','membr','asa'),abre=0):
    X=W*1.12; z=H+W*.72
    if tipo=='pena':
        for k in range(8): u=k/7; pena(c(s*(X+.03-.01*k),-L*.1+.06*u,z-.03-u*.17),V3(s*(.03-.05*u),1,.16-.3*u+abre),(.74-.22*u)*t,.055*t,V3(s,0,.25),cor[0],k%2,.02)
        for k in range(9): u=k/8; pena(c(s*(X+.05),-L*.32+.03*(k%2),z+.02-u*.24),V3(s*.02,1,.08-.3*u+abre),(.36-.05*u)*t,.052*t,V3(s,0,.3),cor[1],2+k%2,.02)
        for k in range(7): u=k/6; pena(c(s*(X+.065),-L*.52,z+.04-u*.22),V3(s*.05,1,.08-.3*u+abre),.21*t,.048*t,V3(s,-.2,.3),cor[2],4+k%2,.02)
        E(c(s*X,-L*.46,z-.07),(.055,.1,.13),cor[2])
    else:
        om=c(s*W*.8,-L*.35,z); co_=c(s*(X+.1),-L*.02,z+.3); pu=c(s*(X+.16),-L*.42,z+.02+.0); C(om,co_,.045,.036,'asa'); C(co_,pu,.036,.028,'asa'); C(pu,pu+V3(0,-.1,.05),.024,.003,'chifre',6); T_=[c(s*(X+.12),L*.55,z-.3),c(s*(X+.08),L*.95,z-.16),c(s*(X+.02),L*1.2,z+.04)]
        for k,q in enumerate(T_): C(co_ if k else pu,q,.02,.005,'asa',6)
        poli([pu,co_,T_[0],pu.lerp(T_[0],.5)+V3(0,.05,.05)],[(0,1,2,3)],'membr',0); poli([co_,T_[0],T_[0].lerp(T_[1],.5)+V3(0,-.1,.05),T_[1]],[(0,1,2,3)],'membr',1); poli([co_,T_[1],T_[1].lerp(T_[2],.5)+V3(0,-.12,0),T_[2]],[(0,1,2,3)],'membr',2); poli([co_,T_[2],om],[(0,1,2)],'membr',3)
def gola(c0,r,z,n,l,w,ms,desce=.8,y=0,g=20):   # colar de penas/pelo
    for k in range(n): a=k*TAU/n; d=V3(S(a),-Co(a),0); pena(c0+V3(d.x*r[0],d.y*r[1]+y,z),V3(d.x*.45,d.y*.5,-desce),l,w,d+V3(0,0,.3),ms[k%len(ms)],g+k%2,.05)
# ---- bichos
def cavalo(f,mo):
    H,L,W=.55,.43,.165; b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.02,1.08); q=pernas(f,mo,c,H,L,W,'casco',(.1,.062,.037,.036),(.125,.072,.04,.037))
    n0=c(0,-L*.72,H+.1); n1=c(0,-L*.72-.2,H+.43+b*.5+pi*.2); cap(n0,n1,.15,.085,'pelo'); cap(n1,n1+V3(0,-.09,-.06),.085,.074,'pelo'); s=n1+V3(0,-.25,-.18); cap(n1+V3(0,-.09,-.06),s,.074,.05,'pelo'); eli(s+V3(0,-.005,-.0),(.053,.05,.05),'focinho'); eli(n1+V3(0,-.05,-.09),(.05,.08,.07),'pelo')
    for p,t,tr,sg,j in q: [tufo(p.lerp(t,.45)+V3(S(a)*.03,Co(a)*.03,.03),V3(S(a)*.45,Co(a)*.45,-1),.075,.03,'claro',k%2,0) for k,a in enumerate(i*TAU/7 for i in range(7))]
    CP=manto(c,H,W)+[('sela',.014,anel(n1+V3(0,-.2,-.14),(0,.8,.6),.012,.12)),('sela',.014,anel(n1+V3(0,-.03,-.0),(0,.55,-.8),.013,.16)),('sela',.02,anel(c(0,-L*.72,H-.02),(0,.75,.66),.022,.34))]
    P=cauda(c,L,H,W,f,((.1,.03),(.1,-.12),(.05,-.2),(.0,-.18)) if mo!='corre' else ((.13,.05),(.17,-.03),(.17,-.1),(.13,-.12)),(.04,.055,.07,.06,.012),'crina'); funde(pinta_base(None,H,False),capas=CP)
    olhos(n1,.066,-.075,.0,.021); [C(n1+V3(k*.04,.02,.06),n1+V3(k*.055,.0,.17),.032,.004,'pelo',7) for k in(-1,1)]
    for k in range(11): u=k/10; a=n1.lerp(n0,u)+V3(0,.075+.02*u,.05*(1-u)+.03); sg=1 if k%3 else -1; tufo(a,V3(sg*.7,.45+(.5 if mo=='corre' else 0),-.25),.2,.045,'crina',k%2,.5)
    [tufo(n1+V3(x,-.03,.07),V3(x*3,-1,-.2),.13,.03,'crina',3,.4) for x in(-.02,.025)]
    [fio([s+V3(k*.052,.05,.02),n0+V3(k*.17,-.02,.08),c(k*W*.6,-.16,H+W+.05)],.009,'sela',5) for k in(-1,1)]; [E(s+V3(k*.055,.055,.02),(.018,)*3,'metal') for k in(-1,1)]; E(n0+V3(0,-.16,-.12),(.034,.02,.034),'metal'); sela(c,H,W)
def felino(f,mo,juba=0,H=.49,L=.47,W=.17):
    b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.14,1.05); q=pernas(f,mo,c,H,L,W,'pata',(.115,.082,.066,.062),(.135,.085,.06,.06)); return b,pi,c,q,H,L,W
def tigre(f,mo):
    b,pi,c,q,H,L,W=felino(f,mo); n0=c(0,-L*.72,H+.08); n1=c(0,-L*.72-.22,H+.17+pi*.2); cap(n0,n1,.16,.12,'pelo'); eli(n1,(.135,.13,.12),'pelo'); eli(n1+V3(0,-.12,-.045),(.075,.08,.06),'claro'); eli(n1+V3(0,-.09,-.095),(.06,.075,.04),'claro'); [eli(n1+V3(k*.085,-.02,-.05),(.055,.07,.065),'claro') for k in(-1,1)]
    li=('crina',lambda p:(S_(p[:,1]*47+S_(p[:,2]*16)*1.3+np.abs(p[:,0])*9)>.52)&(p[:,2]>.12)); P=cauda(c,L,H,W,f,((.12,.03),(.12,.07),(.08,.11),(.0,.1),(-.05,.04)),(.045,.042,.038,.036,.034,.02),('pelo','crina','pelo','crina','pelo'))
    y=c(0,-L*.72-.06,H+.1); CP=manto(c,H,W,-.21,.23)+[('sela',.026,anel(y,(0,.93,-.36),.034,.26))]+[('sela',.02,anel(t.lerp(j,.35),(0,(j-t).y,(j-t).z),.05,.12)) for p,t,tr,sg,j in q if not tr]
    funde(pinta_base(li,H),capas=CP); olhos(n1,.058,-.115,.03,.024); E(n1+V3(0,-.19,-.02),(.028,.018,.02),'focinho'); [E(n1+V3(k*.09,.02,.105),(.045,.03,.05),'pelo') for k in(-1,1)]; [E(n1+V3(k*.09,-.005,.105),(.026,.012,.032),'crina') for k in(-1,1)]
    [C(n1+V3(k*.045,-.17,-.06),n1+V3(k*.05,-.16,-.2),.02,.003,'dente',7) for k in(-1,1)]; [tufo(n1+V3(k*.1,-.01,-.03-j*.035),V3(k*.8,.35,-.5),.12,.032,'claro',j%2) for k in(-1,1) for j in range(3)]
    for k in range(9): a=k*TAU/9; E(y+V3(S(a)*.185,-.03+Co(a)*.05*0,Co(a)*.175),(.026,.026,.026),'metal')
    sela(c,H,W); [pena(c(k*W*1.18,-.2+j*.045,H-.02),V3(k*.12,0,-1),.13,.02,V3(k,0,0),'olho' if j%2 else 'claro',30,.0) for k in(-1,1) for j in range(3)]
def S_(x): return np.sin(x)
def lobog(f,mo):
    b,pi,c,q,H,L,W=felino(f,mo,H=.5,L=.45,W=.165); n0=c(0,-L*.72,H+.1); n1=c(0,-L*.72-.23,H+.22+pi*.2); cap(n0,n1,.17,.12,'pelo'); eli(n1,(.115,.12,.105),'pelo'); s=n1+V3(0,-.24,-.06); cap(n1+V3(0,-.08,-.02),s,.07,.045,'claro'); cap(n1+V3(0,-.06,-.08),s+V3(0,.045,-.06),.045,.03,'claro')
    P=cauda(c,L,H,W,f,((.13,-.02),(.15,-.05),(.13,-.08)) if mo!='corre' else ((.14,.03),(.16,.0),(.14,-.04)),(.05,.085,.075,.02),('pelo','pelo','claro')); ba=[('manta',.016,anel(p.lerp(t,.75),(0,(t-p).y,(t-p).z),.045,.1)) for p,t,tr,sg,j in q]
    funde(pinta_base(('crina',lambda p:(p[:,2]>H+W*.55)&(p[:,1]>.1)),H),capas=manto(c,H,W,-.2,.24)+ba)
    olhos(n1,.064,-.09,.03,.022); E(s+V3(0,-.04,.02),(.028,.02,.022),'focinho'); [C(s+V3(k*.028,.02,-.015),s+V3(k*.03,.015,-.075),.014,.002,'dente',6) for k in(-1,1)]; [C(s+V3(k*.035,.06,-.06),s+V3(k*.05,.05,.015),.014,.002,'dente',6) for k in(-1,1)]; [C(n1+V3(k*.065,.03,.07),n1+V3(k*.09,.05,.21),.045,.004,'crina',7) for k in(-1,1)]
    for r_,(u,l,n,m) in enumerate(((.1,.17,11,('crina','pelo')),(.42,.2,12,('pelo','crina')),(.75,.22,12,('crina','pelo')),(1.05,.2,10,('pelo','claro')))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); ba_=d.z<-.3; tufo(o+d*(.1+.05*u),d*.75+V3(0,.95,.0),l,.05,'claro' if ba_ else m[k%2],r_*2+k%2,.12)
    [tufo(P[1]+V3(S(a)*.04,.02+k*.03,Co(a)*.04),V3(S(a)*.5,1,Co(a)*.5-.2),.15,.04,'pelo' if k%2 else 'crina',k%2+10,.2) for k,a in enumerate(i*TAU/8 for i in range(8))]
    sela(c,H,W); C(c(-.15,.2,H+W+.06),c(.15,.2,H+W+.06),.055,.055,'metal',10); [C(c(k*.09-.012,.2,H+W+.06),c(k*.09+.012,.2,H+W+.06),.06,.06,'sela',10) for k in(-1,1)]; [E(c(k*(W+.05),.17,H+.03),(.045,.08,.08),'sela') for k in(-1,1)]; E(n0+V3(0,-.17,-.13),(.045,.025,.045),'manta')
def raposag(f,mo):
    b,pi,c,q,H,L,W=felino(f,mo,H=.48,L=.42,W=.145); PR.clear(); tronco(c,H,L,W,1.1,1.0); q=pernas(f,mo,c,H,L,W,'pata',(.1,.066,.048,.05),(.12,.07,.046,.05),tag=('pelo','pelo'))
    n0=c(0,-L*.72,H+.1); n1=c(0,-L*.72-.17,H+.28+pi*.2); cap(n0,n1,.14,.1,'pelo'); eli(n1,(.125,.115,.105),'pelo'); s=n1+V3(0,-.22,-.065); cap(n1+V3(0,-.08,-.025),s,.062,.026,'pelo'); eli(n1+V3(0,-.08,-.075),(.055,.09,.035),'claro'); [eli(n1+V3(k*.085,-.03,-.045),(.05,.06,.045),'claro') for k in(-1,1)]
    P=cauda(c,L,H,W,f,((.12,.0),(.15,-.07),(.15,-.08),(.13,-.04)) if mo!='corre' else ((.13,.0),(.16,-.06),(.16,-.07),(.13,-.03)),(.045,.09,.13,.115,.02),('pelo','claro','claro','claro')); funde(lambda p,n,t:np.where((t=='pelo')&(p[:,2]<.1),'claro',pinta_base(None,H)(p,n,t)))
    olhos(n1,.06,-.092,.02,.026); E(s+V3(0,-.02,.012),(.024,.02,.02),'focinho'); [C(n1+V3(k*.075,.02,.06),n1+V3(k*.15,.03,.25),.055,.004,'pelo',8) for k in(-1,1)]; [C(n1+V3(k*.08,-.005,.075),n1+V3(k*.142,.005,.215),.034,.004,'crina',6) for k in(-1,1)]
    for r_,(u,l,n) in enumerate(((.25,.15,9),(.6,.19,11),(.95,.2,11))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),0,Co(a)); tufo(o+d*(.075+.045*u),d*.8+V3(0,.8 if d.z>-.2 else .1,-.1),l,.045,'claro',r_*2+k%2,.2)
    for j,(o,r,n) in enumerate(((P[1],.07,7),(P[2],.1,9),(P[3],.09,8))): [tufo(o+V3(S(a)*r,0,Co(a)*r),V3(S(a)*.7,1.1,Co(a)*.7),.17,.045,'claro' if j else ('claro' if k%2 else 'pelo'),j*2+k%2+8,.05) for k,a in enumerate(i*TAU/n+j for i in range(n))]
    [E(c(S(k*2.1)*.2,-.3+k*.16,H+.25+.07*S(f*TAU+k)),(.018,)*3,'brilho') for k in range(5)]
def ave(f,mo):
    H,W=.62,.17; b,pi=passo(f*1.0,mo); b=.04*S(f*TAU*2) if mo=='corre' else 0; c=lambda x,y,z:V3(x,y,z+b); eli(c(0,.02,H),(W*1.05,.31,W*1.12),'pelo'); eli(c(0,-.18,H+.01),(W*.85,.17,W*.95),'claro'); cap(c(0,.2,H+.03),c(0,.38,H+.08),.1,.04,'pelo')
    n0=c(0,-.27,H+.07); a1=c(0,-.41,H+.2); a2=c(0,-.4,H+.42); n1=c(0,-.47,H+.55); cap(n0,a1,.11,.075,'claro'); cap(a1,a2,.075,.056,'claro'); cap(a2,n1,.056,.06,'claro'); eli(n1+V3(0,-.03,.005),(.072,.1,.07),'bico')
    for s in(-1,1):
        ph=(f+(0 if s<0 else .5))%1; y=Co(ph*TAU)*.28 if mo=='corre' else (.03*s); al=max(0,S(ph*TAU))*.2 if mo=='corre' else 0; q=c(s*.1,.06,H-.08); p=V3(s*.11,y-.03,.04+al); t=p+V3(0,.09+al*.5,.2); j=ik(q,t,.24,.24,-1); cap(q,j,.1,.06,'pelo'); cap(j,t,.05,.032,'pata'); cap(t,p,.032,.028,'pata')
        for k in(-1,0,1): e=p+V3(k*.06,-.13+.02*abs(k),-.015); C(p,e,.027,.02,'pata',6); C(e,e+V3(k*.01,-.045,-.02),.018,.002,'garra',5)
        C(p,p+V3(0,.08,-.02),.022,.004,'garra',5); C(t+V3(0,-.008,.02),t.lerp(p,.6)+V3(0,-.01,0),.05,.04,'metal',9); E(t.lerp(p,.25)+V3(0,-.045,0),(.02,.014,.026),'sela')
    funde(None,capas=[('metal',.02,caixa(-.2,.2,H-.04+b)),('manta',.03,caixa(-.165,.165,H-.0+b)),('metal',.018,anel(n0,(0,.75,-.65),.03,.2))])
    s=n1+V3(0,-.11,.01); C(s+V3(0,.03,0),s+V3(0,-.1,-.02),.055,.036,'bico',9); C(s+V3(0,-.09,-.018),s+V3(0,-.17,-.09),.036,.004,'bico',8); C(n1+V3(0,-.07,.055),s+V3(0,-.07,.03),.036,.02,'metal',7); olhos(n1,.062,-.06,.02,.02)
    for k in range(8): a=-1.2+k*.34; pena(n1+V3(S(a)*.04,.03,.045),V3(S(a)*.8,.8,.6-.1*abs(a)),.2-.03*abs(a),.03,V3(S(a),-.3,1),'crina',k%2,.2)
    for s in(-1,1): asa_fechada(lambda x,y,z:c(x,y+.02,z-.04),H,.4,W,s,'pena',.86,abre=.12)
    for k in range(7): a=-.9+k*.3; pena(c(S(a)*.06,.32,H+.1),V3(S(a)*.5,1,.45-abs(a)*.2),.34,.05,V3(0,-.4,1),'asa' if k%2 else 'membr',12+k%2,.12)
    sela(c,H,W*.95,.0); E(c(0,-.34,H-.02),(.07,.03,.06),'metal'); E(c(0,-.37,H-.02),(.03,.02,.03),'sela')
def bico_(n1,k=1.0):
    s=n1+V3(0,-.1*k,-.01); C(s+V3(0,.04,.0),s+V3(0,-.075*k,-.005),.06*k,.044*k,'bico',9); C(s+V3(0,-.07*k,-.0),s+V3(0,-.12*k,-.11*k),.044*k,.004,'bico',8); C(s+V3(0,.02,-.04*k),s+V3(0,-.06*k,-.055*k),.036*k,.012,'bico',7)
def grifo(f,mo):
    b,pi,c,q,H,L,W=felino(f,mo,H=.53,L=.44,W=.17); PR.clear(); tronco(c,H,L,W,1.16,1.0); q=pernas(f,mo,c,H,L,W,'garra',(.115,.075,.045,.036),(.14,.088,.06,.058),tag=('pelo','pelo')); n0=c(0,-L*.74,H+.08); n1=c(0,-L*.74-.17,H+.34+pi*.2); cap(n0,n1,.17,.1,'cara'); eli(n1+V3(0,-.02,.01),(.105,.125,.1),'cara'); eli(c(0,-L*.86,H-.02),(W*.95,.14,W*1.15),'cara')
    P=cauda(c,L,H,W,f,((.13,.0),(.13,.03),(.1,.08)),(.036,.03,.026,.026),'pelo'); funde(pinta_base(None,H),capas=manto(c,H,W,-.16,.22) if not VOO else manto(c,H,W,-.14,.2,-.05)); bico_(n1,1.1); olhos(n1,.082,-.075,.03,.021); [C(n1+V3(k*.03,-.11,.065),n1+V3(k*.1,-.02,.07),.02,.008,'crina',6) for k in(-1,1)]
    for r_,(u,z,l,n,r) in enumerate(((.12,.02,.17,10,.09),(.42,.02,.2,12,.12),(.72,.02,.22,13,.155),(1.05,.02,.24,14,.185))): gola(n1.lerp(n0,u),(r,r*1.05),z,n,l,.055,('cara','crina') if r_%2 else ('crina','cara'),1.0,0,20+r_*2)
    [pena(n1+V3(x,.05,.075),V3(x*4,1,.25),.17,.035,V3(0,-.2,1),'cara' if j%2 else 'crina',40+j%2,.2) for j,x in enumerate((-.06,-.03,0,.03,.06))]
    [tufo(P[-1]+V3(0,-.02,0),V3(S(a)*.5,.7,Co(a)*.5+.3),.14,.034,'asa',50+k%2,.0) for k,a in enumerate(i*TAU/6 for i in range(6))]
    for s in(-1,1): asa_voo(c,c(s*W*.75,-L*.3,H+W*.72),s,f,'pena',.96) if VOO else asa_fechada(c,H,L,W,s,'pena')
    sela(c,H,W,.0)
def galhada(n1,m):
    for s in(-1,1):
        a=n1+V3(s*.045,.02,.08); P_=[a,a+V3(s*.07,.05,.13),a+V3(s*.17,.03,.23),a+V3(s*.19,-.04,.35)]; [C(P_[k],P_[k+1],.026-.006*k,.021-.007*k,m,7) for k in range(3)]; C(P_[1],P_[1]+V3(s*.0,-.12,.09),.018,.003,m,6); C(P_[2],P_[2]+V3(s*.12,.02,.09),.017,.003,m,6); C(P_[1].lerp(P_[2],.5),P_[1]+V3(s*.03,.1,.15),.016,.003,m,6)
def hipogrifo(f,mo):
    H,L,W=.56,.43,.16; b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.1,1.05); q=pernas(f,mo,c,H,L,W,'casco2',(.105,.07,.042,.034),(.13,.08,.048,.044),tag=('pelo','pata')); n0=c(0,-L*.74,H+.09); n1=c(0,-L*.74-.19,H+.39+pi*.2); cap(n0,n1,.16,.085,'crina'); eli(n1+V3(0,-.02,.01),(.09,.115,.09),'cara'); eli(c(0,-L*.84,H-.02),(W*.92,.13,W*1.1),'crina')
    funde(pinta_base(None,H),capas=manto(c,H,W,-.15,.21) if not VOO else manto(c,H,W,-.13,.19,-.05)); bico_(n1,1.05); olhos(n1,.074,-.065,.028,.021); galhada(n1,'chifre')
    for r_,(u,l,n,r,ms) in enumerate(((.1,.16,9,.08,('cara','membr')),(.38,.19,11,.105,('crina','cara')),(.68,.21,12,.14,('ponta','crina')),(1.02,.23,13,.175,('crina','ponta')))): gola(n1.lerp(n0,u),(r,r*1.05),.02,n,l,.052,ms,1.0,0,20+r_*2)
    [pena(n1+V3(x,.04,.07),V3(x*5,1,.35),.24,.034,V3(0,-.2,1),'cara' if j%2 else 'membr',40+j%2,.2) for j,x in enumerate((-.05,-.02,.02,.05))]
    for k in range(9): a=-1+k*.25; w=.04*S(f*TAU+k*.5); pena(c(S(a)*.05,L*.98,H+W*.4),V3(S(a)*.55+w,1,(-.35 if not VOO else .05)-.1*(k%2)),.55-.1*abs(a),.045,V3(0,.2,1),('asa','membr','ponta')[k%3],50+k%2,.15)
    for p,t,tr,sg,j in q:
        if tr: [pena(t+V3(S(a)*.03,Co(a)*.03,.02),V3(S(a)*.6,Co(a)*.6,-1),.12,.03,V3(S(a),Co(a),0),'membr' if k%2 else 'asa',60+k%2,0) for k,a in enumerate(i*TAU/7 for i in range(7))]
    for s in(-1,1): asa_voo(c,c(s*W*.75,-L*.3,H+W*.72),s,f,'pena',.96,('ponta','membr','asa')) if VOO else asa_fechada(c,H,L,W,s,'pena',1.0,('ponta','membr','asa'))
    sela(c,H,W,.0); E(n0+V3(0,-.2,-.02),(.034,)*3,'metal')
def manticora(f,mo):
    b,pi,c,q,H,L,W=felino(f,mo,H=.52,L=.47,W=.18); PR.clear(); tronco(c,H,L,W,1.18,1.06); q=pernas(f,mo,c,H,L,W,'pata',(.125,.088,.07,.068),(.145,.092,.064,.064)); n0=c(0,-L*.72,H+.1); n1=c(0,-L*.72-.22,H+.2+pi*.2); cap(n0,n1,.18,.13,'crina'); eli(n1,(.125,.12,.115),'pelo'); eli(n1+V3(0,-.11,-.04),(.07,.07,.055),'claro'); eli(n1+V3(0,-.085,-.095),(.06,.065,.036),'claro')
    li=('lista',lambda p:(S_(p[:,1]*44+S_(p[:,2]*15)*1.4+np.abs(p[:,0])*8)>.55)&(p[:,2]>.2)&(p[:,1]>-.12)); funde(pinta_base(li,H),capas=manto(c,H,W,-.14,.2) if not VOO else manto(c,H,W,-.13,.18,-.05))
    olhos(n1,.055,-.105,.03,.025); E(n1+V3(0,-.175,-.012),(.03,.02,.02),'focinho'); [C(n1+V3(k*.04,-.15,-.06),n1+V3(k*.045,-.145,-.15),.016,.002,'dente',6) for k in(-1,1)]; [C(n1+V3(k*.02,-.1,.075),n1+V3(k*.095,-.07,.085),.02,.01,'crina',6) for k in(-1,1)]
    for r_,(u,l,n,m) in enumerate(((.02,.15,11,('juba','crina')),(.3,.21,13,('crina','juba')),(.62,.24,14,('juba','crina')),(.95,.24,13,('crina','juba')))):
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.24; d=V3(S(a),0,Co(a)); tufo(o+V3(0,.02,0)+d*(.105+.05*u),d*(.95-.2*u)+V3(0,.55+.35*u,-.05),l*(1.25 if d.z<-.4 else 1),.056,m[k%2],r_*2+k%2,.15)
    for s in(-1,1):   # chifres em curva, com anéis
        P_=[n1+V3(s*.075,.0,.085),n1+V3(s*.14,.05,.17),n1+V3(s*.19,.04,.27),n1+V3(s*.17,-.05,.35),n1+V3(s*.13,-.12,.37)]; [C(P_[k],P_[k+1],.042-.009*k,.035-.0095*k,'chifre',8) for k in range(4)]; [E(P_[k].lerp(P_[k+1],.5),(.041-.008*k,)*3,'ferr') for k in range(3)]
    a=c(0,L*.96,H+W*.4); w=.05*S(f*TAU)
    for k,(y,z) in enumerate(((.12,.07),(.09,.14),(.02,.17),(-.06,.15),(-.13,.09),(-.14,.0))): e=a+V3(w*.4,y,z); C(a,e,.062-.004*k,.052-.004*k,'ferr' if k%2 else 'ferr2',9); d=(e-a).normalized(); C(a.lerp(e,.5)+V3(0,d.z*.045,-d.y*.045+0),a.lerp(e,.5)+V3(0,d.z*.1,-d.y*.1),.02,.002,'ferr2',5); a=e
    E(a+V3(0,-.04,-.0),(.075,.095,.07),'ferr'); C(a+V3(0,-.11,.0),a+V3(0,-.2,-.06),.036,.022,'ponta',8); C(a+V3(0,-.195,-.055),a+V3(0,-.23,-.17),.022,.002,'ponta',7); [C(c(0,L*(.35+k*.2),H+W*.95),c(0,L*(.42+k*.2),H+W*1.35),.04,.003,'ferr2',5) for k in range(3)]
    for s in(-1,1): asa_voo(c,c(s*W*.75,-L*.3,H+W*.72),s,f,'couro',1.12) if VOO else asa_fechada(c,H,L,W,s,'couro')
    sela(c,H,W,.0)
def varano(f,mo):   # lagarto de sela: corpo comprido, pescoço erguido, leque de escamas na nuca, crista até o rabo
    H,L,W=.47,.5,.165; b,pi=passo(f,mo); cu=lambda y:.045*S(f*TAU+y*2.2)*(1 if mo=='corre' else .3); c=lambda x,y,z:V3(x+(cu(y) if y>.35 else 0),y,z+b-y*pi*.3)
    tronco(c,H,L,W,1.08,1.06); q=pernas(f,mo,c,H,L,W,'pata',(.115,.076,.056,.058),(.14,.09,.062,.062),esp=.95)
    n0=c(0,-L*.78,H+.07); nm=c(0,-L*.78-.15,H+.25+b*.3); n1=c(0,-L*.78-.21,H+.43+b*.5+pi*.2); cap(n0,nm,.155,.112,'pelo'); cap(nm,n1,.112,.092,'pelo'); cap(n0+V3(0,-.06,-.03),nm+V3(0,-.055,0),.11,.07,'claro')
    eli(n1+V3(0,-.02,.0),(.112,.13,.092),'pelo'); s=n1+V3(0,-.27,-.055); cap(n1+V3(0,-.09,-.0),s,.086,.056,'pelo'); cap(n1+V3(0,-.05,-.062),s+V3(0,.03,-.045),.066,.042,'claro'); [eli(n1+V3(k*.072,-.05,.055),(.036,.055,.034),'pelo') for k in(-1,1)]
    R_=((.17,-.045),(.18,-.07),(.18,-.065),(.17,-.03),(.15,.03),(.1,.07)) if mo!='corre' else ((.18,.01),(.18,-.01),(.18,-.02),(.17,.0),(.15,.03),(.12,.06)); P=[c(0,L*.95,H+W*.25)]
    for k,(y,z) in enumerate(R_): P.append(P[-1]+V3(.07*S(f*TAU-k*.85)*(1 if mo=='corre' else .5),y,z))
    rs=(.135,.115,.094,.074,.054,.036,.012); [cap(P[k],P[k+1],rs[k],rs[k+1],'pelo') for k in range(6)]
    li=('lista',lambda p:((S_(p[:,1]*21+np.abs(p[:,0])*7)>.45)&(p[:,2]>.2)&(np.abs(p[:,1])>.27)&(p[:,1]>-.6))|((p[:,1]<-.72)&(p[:,2]>n1.z+.045)&(np.abs(p[:,0])<.05)))
    funde(pinta_base(li,H),capas=manto(c,H,W,-.22,.24)+[('sela',.014,anel(s+V3(0,.075,0),(0,.95,.25),.014,.12)),('sela',.016,anel(n0+V3(0,-.03,0),(0,.75,-.66),.024,.27))])
    olhos(n1,.092,-.075,.062,.026); [E(n1+V3(k*.104,-.083,.062),(.01,.011,.02),'garra') for k in(-1,1)]; [E(s+V3(k*.028,-.045,.022),(.012,.012,.01),'garra') for k in(-1,1)]
    for k in range(9):   # leque de escamas atrás da cabeça
        a=-1.45+k*.3625; d=V3(S(a),.55,Co(a)*.85+.1); pena(n1+V3(S(a)*.075,.055,Co(a)*.05),d,.27-.045*abs(a),.05,V3(S(a)*.3,-1,.3),'crista' if k%2 else 'crina',k%2,.12)
    for k in range(7): a=-1.3+k*.433; pena(n1+V3(S(a)*.08,.0,Co(a)*.045+.02),V3(S(a)*.95,.75,Co(a)*.6+.15),.15,.034,V3(S(a)*.3,-1,.4),'crina' if k%2 else 'crista',2+k%2,.1)
    [C(n1+V3(k*.052,.02,.07),n1+V3(k*.085,.13,.17),.03,.004,'chifre',7) for k in(-1,1)]
    def crista(p,l,m): pena(p,V3(0,.62,1),l,l*.36,V3(1,0,0),m,6,0); pena(p,V3(0,.62,1),l,l*.36,V3(-1,0,0),m,7,0)
    for k in range(5): u=k/4; crista(n1.lerp(n0,u*.95)+V3(0,.075+.03*u,.03+.03*u),.13,'crista' if k%2 else 'crina')
    for k in range(6):
        for j in(0,.5): o=P[k].lerp(P[k+1],j); r=rs[k]+(rs[k+1]-rs[k])*j; crista(o+V3(0,0,r*.8),.05+r*.85,'crista' if j else 'crina')
    [fio([s+V3(k*.06,.07,.0),n0+V3(k*.17,-.02,.08),c(k*W*.6,-.16,H+W+.05)],.009,'sela',5) for k in(-1,1)]; [E(s+V3(k*.062,.075,.0),(.018,)*3,'metal') for k in(-1,1)]; sela(c,H,W); [E(c(k*(W+.06),.2,H+.02),(.05,.085,.085),'sela') for k in(-1,1)]; [E(c(k*(W+.1),.2,H+.03),(.02,.02,.026),'metal') for k in(-1,1)]
def galhado(f,mo):   # cervo grande de sela: juba no peito, galhada de ponta acesa
    H,L,W=.62,.41,.15; b,pi=passo(f,mo); c=lambda x,y,z:V3(x,y,z+b-y*pi*.35); tronco(c,H,L,W,1.08,1.04); q=pernas(f,mo,c,H,L,W,'casco',(.1,.056,.034,.034),(.122,.066,.036,.035))
    n0=c(0,-L*.74,H+.1); n1=c(0,-L*.74-.17,H+.45+b*.4+pi*.15); cap(n0,n1,.145,.08,'pelo'); eli(n1+V3(0,-.03,0),(.08,.095,.078),'pelo'); s=n1+V3(0,-.24,-.1); cap(n1+V3(0,-.08,-.03),s,.066,.043,'pelo'); eli(s+V3(0,-.012,.004),(.044,.038,.04),'focinho'); cap(n1+V3(0,-.05,-.07),s+V3(0,.05,-.02),.045,.032,'claro')
    cap(c(0,L*.95,H+W*.5),c(0,L*1.22,H+W*.75+(.06 if mo=='corre' else -.1)),.055,.02,'claro')
    funde(pinta_base(('claro',lambda p:(p[:,1]>L*.86)&(p[:,2]>H-.12)),H),capas=manto(c,H,W)+[('sela',.013,anel(n1+V3(0,-.19,-.08),(0,.9,.4),.012,.11)),('sela',.013,anel(n1+V3(0,-.03,0),(0,.6,-.8),.012,.14))])
    olhos(n1,.07,-.085,.015,.02)
    for k in(-1,1): pena(n1+V3(k*.065,.02,.045),V3(k*1,.35,.3),.19,.045,V3(0,-1,.4),'pelo',0,.05); pena(n1+V3(k*.075,.008,.043),V3(k*1,.35,.28),.14,.024,V3(0,-1,.4),'claro',1,.05)
    for k in(-1,1):   # galhada: haste principal para trás e para fora, cinco pontas; do meio para cima acende
        P_=[V3(k*.038,.0,.07),V3(k*.12,.1,.17),V3(k*.25,.13,.29),V3(k*.34,.05,.42),V3(k*.33,-.05,.55),V3(k*.27,-.1,.66)]; P_=[n1+p for p in P_]; R_=(.036,.033,.031,.029,.025,.018,.005); M_=('chifre','chifre','ponta','brilho','brilho')
        for j in range(5): C(P_[j],P_[j+1],R_[j],R_[j+1],M_[j],7); E(P_[j+1],(R_[j+1],)*3,M_[j])
        for (j,u,d,r) in((0,.75,(.03,-.17,.1),.022),(1,.6,(.02,-.13,.17),.022),(2,.3,(.17,.05,.08),.022),(3,.05,(.17,-.02,.13),.021),(4,.0,(.13,.04,.16),.018),(4,.1,(-.09,-.1,.1),.016)):
            a=P_[j].lerp(P_[j+1],u); d=V3(k*d[0],d[1],d[2]); m=a+d*.5; C(a,m,r,r*.8,'chifre' if j<2 else 'ponta' if j==2 else 'brilho',6); C(m,a+d,r*.8,.004,'brilho',6)
    for r_,(u,l,n) in enumerate(((.3,.16,9),(.6,.2,11),(.92,.22,12))):   # juba do pescoço e do peito
        o=n1.lerp(n0,u)
        for k in range(n): a=k*TAU/n+r_*.3; d=V3(S(a),-Co(a),0); tufo(o+V3(d.x*(.07+.07*u),d.y*(.075+.07*u),.0),V3(d.x*.5,d.y*.45,-1),l*(1.25 if d.y<-.5 else 1),.046,'claro' if d.y<-.35 or k%3==0 else 'crina',r_*2+k%2,.0)
    for p,t,tr,sg,j in q: [tufo(p.lerp(t,.4)+V3(S(a)*.028,Co(a)*.028,.03),V3(S(a)*.5,Co(a)*.5,-1),.08,.028,'crina',k%2,0) for k,a in enumerate(i*TAU/6 for i in range(6))]
    [fio([s+V3(k*.046,.045,.03),n0+V3(k*.17,-.02,.1),c(k*W*.6,-.16,H+W+.05)],.009,'sela',5) for k in(-1,1)]; sela(c,H,W); E(n0+V3(0,-.2,-.1),(.03,.02,.034),'metal'); [E(c(k*(W+.055),.2,H+.02),(.045,.08,.08),'sela') for k in(-1,1)]
    [C(c(k*(W*.95),-.19,H-.13),c(k*(W*.95),-.19,H-.25),.014,.022,'metal',6) for k in(-1,1)]
def frente(yc=-.2):   # máscara do que fica na frente do cavaleiro: só as faces com y < yc
    esc=[]; nov=[]
    for o in VIV:
        me=o.data; co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); m=np.array(o.matrix_local); y=(co@m[:3,:3].T+m[:3,3])[:,1]; esc.append(o); o.hide_render=True
        F_=[tuple(p.vertices) for p in me.polygons if max(y[i] for i in p.vertices)<yc] if y.min()<yc else []
        if F_: q=bpy.data.meshes.new('fr'); q.from_pydata(co.tolist(),[],F_); q.materials.append(idm); w=bpy.data.objects.new('fr',q); sc.collection.objects.link(w); w.parent=R; w.matrix_local=o.matrix_local; nov.append(w)
    return esc,nov
FN=globals()[BA]; FR=[((i+.25)/6,'corre') for i in range(6)]
if VOO: FR=[((i+.5)/6,'voa') for i in range(6)]
else: FR.append((0.0,'para'))
DS=(1,2,0,4) if T else range(8); FU=[FR[1],FR[4]]+([FR[-1]] if not VOO else [FR[2]]) if T else FR; cels={}; fren={}
for q in FU:
    [bpy.data.objects.remove(o) for o in VIV]; VIV.clear(); PR.clear(); FN(*q); solta()
    for d in DS: R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); cels[d,q]=leve(sc,PX,CORES,BR,ss=SS,idm=idm,tmp=f'/tmp/f_{N}.png')
    if 0:
        esc,nov=frente(-.22)
        for d in(0,1,7): R.rotation_euler=(0,0,math.radians(45*d)); bpy.context.view_layer.update(); sc.cycles.samples=1; m=blocos(np.array(foto(sc,f'/tmp/f_{N}.png'))[...,3:].astype(float),PX,SS)[...,0].mean(-1)>127; k_=np.pad(m,1); m=m|k_[:-2,1:-1]|k_[2:,1:-1]|k_[1:-1,:-2]|k_[1:-1,2:]; z=cels[d,q].copy(); z[~m]=0; fren[d,q]=z
        [bpy.data.objects.remove(o) for o in nov]
print('PE',round(PX/2+Z0*PP*Co(math.radians(40)))); print('OK',N,flush=True); os._exit(0)
W_=Image.new('RGBA',(PX*len(FU),PX*len(DS))); [W_.paste(Image.fromarray(cels[d,q]),(i*PX,j*PX)) for i,q in enumerate(FU) for j,d in enumerate(DS)]
if T: V=Image.new('RGBA',W_.size,(96,130,72,255)); V.alpha_composite(W_); V.save(f'/tmp/mm_{N}.png')
else:
    import fcntl
    W_.save(N+'.png'); Y=Image.new('RGBA',(PX*len(FU),PX*3)); [Y.paste(Image.fromarray(fren[d,q]),(i*PX,j*PX)) for i,q in enumerate(FU) for j,d in enumerate((0,1,7))]; Y.save(N+'_f.png')
    with open('/tmp/cores.lock','w') as lk: fcntl.flock(lk,2); J=json.load(open('cores.json')); J[N]=J[N+'_f']={k:list(v) for k,v in CR.items()}; J['_cel'][N]=J['_cel'][N+'_f']=[PX,len(FR),round(PX/2+Z0*PP*Co(math.radians(40)))]; json.dump(J,open('cores.json','w'))
print('OK',N,flush=True)
