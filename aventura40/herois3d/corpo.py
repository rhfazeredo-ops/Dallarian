"""HEROIS 3D (jan/2027): corpo humanoide parametrico + caixa de ferramentas de roupa. Frente = -y, x>0 = lado esquerdo (_l), z para cima, 1 un = 1 m, pose T.
 Corpo humano = volumes (ossos do UAL, mov.pkl) -> malha facetada unica -> cortes retos onde muda o pano -> cascas (roupa com espessura) -> pecas soltas."""
import sys; sys.dont_write_bytecode=True
sys.path[:0]=['/home/claude/mont6','/home/claude/mobs5','/home/claude/mobs5/src']
from base6 import *
import base6, pickle
MOV=pickle.load(open('/home/claude/corpo50/mov.pkl','rb')); RE=MOV['rest']
PAI=dict(pelvis=None,spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',neck_01='spine_03',head='neck_01')
for s_ in 'lr': PAI.update({f'clavicle_{s_}':'spine_03',f'upperarm_{s_}':f'clavicle_{s_}',f'lowerarm_{s_}':f'upperarm_{s_}',f'hand_{s_}':f'lowerarm_{s_}',f'thigh_{s_}':'pelvis',f'calf_{s_}':f'thigh_{s_}',f'foot_{s_}':f'calf_{s_}',f'ball_{s_}':f'foot_{s_}'})
_re=lambda b:RE['Head' if b=='head' else b]
# medidas: m=musculo, om=meia largura extra do ombro, qd=quadril, per=comprimento da perna, tor=tronco, bra=braco, cab=tamanho da cabeca, cin=cintura, pes=pescoco grosso, fem=mulher (0..1), bar=barriga
HOMEM=dict(m=1.,om=.022,qd=.016,per=1.,tor=1.,bra=.97,cab=1.10,cin=1.,pes=1.,fem=0.,bar=0.,bus=0.,mao=1.12,pe=1.08)
MULHER=dict(HOMEM,m=.80,om=-.012,qd=.022,per=1.03,tor=.97,bra=.93,cab=1.08,cin=.86,pes=.80,fem=1.,bus=1.,mao=.98,pe=.94)
ELFO=dict(HOMEM,m=.90,om=.014,per=1.08,tor=1.02,bra=1.02,cab=1.06,cin=.92,pes=.90)
ELFA=dict(MULHER,per=1.10,tor=.99,cin=.84,m=.77)
ORC=dict(HOMEM,m=1.42,om=.082,qd=.034,per=.98,tor=1.06,bra=1.04,cab=1.14,cin=1.14,pes=1.30,mao=1.42,pe=1.30)
ORCA=dict(MULHER,m=1.02,om=.016,qd=.030,per=1.05,tor=1.,bra=.97,cab=1.08,cin=.96,pes=1.,mao=1.1,pe=1.05)
def juntas(B):
    J={}; zq=RE['pelvis'][1][2]
    for b,p in PAI.items():
        q=_re(b)[1].astype(float)
        if p is None: J[b]=q*A(1,1,B['per']); continue
        d=q-_re(p)[1]; n=b.split('_')[0]; g=1 if b.endswith('_l') else -1
        if n in('spine','neck','head'): d=d*A(1,1,B['tor'])
        elif n=='clavicle': d=d*A(1,1,B['tor'])
        elif n=='upperarm': d=d+A(g*B['om'],0,0)
        elif n in('lowerarm','hand'): d=d*B['bra']
        elif n=='thigh': d=d+A(g*B['qd'],0,0)
        elif n in('calf','foot'): d=d*A(1,1,B['per']); d[2]+= 0
        J[b]=J[p]+d
    dz=.104-J['foot_l'][2]   # tornozelo sempre na mesma altura do chao
    return {b:v+A(0,0,dz) for b,v in J.items()}
class Mem:
    """membro: pontos 3D com raios (a ao longo de U, b ao longo de V=D x U); raio assimetrico opcional (a+,a-,b+,b-)"""
    def __init__(s,P,R,U,ossos,k=.03,pot=2.2,cap=.7,n=4,tau=1.):
        R=[(r[0],r[0],r[1],r[1]) if len(r)==2 else r for r in R]; s.S,s.T=curva(np.c_[np.asarray(P,float),np.asarray(R,float)],n); s.S[:,3:]=np.maximum(s.S[:,3:],.004); s.ossos=ossos; s.k=k; s.p=pot; s.cap=cap; s.tira=0; s.tau=tau
        d=np.gradient(s.S[:,:3],axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); U=A(*U); u=U-d*(d@U)[:,None]; s.U=u/np.linalg.norm(u,axis=1,keepdims=True); s.W_=np.cross(d,s.U); s.D=d; m=s.S[:,3:].max(); s.lo=s.S[:,:3].min(0)-m; s.hi=s.S[:,:3].max(0)+m
    def acha(s,P):
        B=np.full(len(P),9e9); H=np.zeros(len(P)); I=np.zeros(len(P),int)
        for i in range(len(s.S)-1):
            a=s.S[i,:3]; ab=s.S[i+1,:3]-a; h=np.clip((P-a)@ab/(ab@ab),0,1); q=((P-a-h[:,None]*ab)**2).sum(1); m=q<B; B[m]=q[m]; H[m]=h[m]; I[m]=i
        return I,H
    def __call__(s,P):
        I,h=s.acha(P); h=h[:,None]; g=lambda X:X[I]*(1-h)+X[I+1]*h; L=g(s.S); U,W,D=g(s.U),g(s.W_),g(s.D); v=P-L[:,:3]; u=(v*U).sum(1); w=(v*W).sum(1); a=(v*D).sum(1); ru=np.where(u>0,L[:,3],L[:,4]); rw=np.where(w>0,L[:,5],L[:,6]); c=s.cap*np.minimum(ru,rw); p=s.p
        k=((np.abs(u)/ru)**p+(np.abs(w)/rw)**p+(np.abs(a)/c)**p)**(1/p); n=np.sqrt(u*u+w*w+a*a); return np.where(k>1e-3,n*(1-1/np.maximum(k,1e-3)),-np.minimum(ru,rw))
    w=Loft.w
class CorpoH(Corpo):
    """Corpo com ossos _l/_r: nos volumes o osso vem com '#' (upperarm_#)"""
    def pesos(s,P,tau=.016):
        W=super().pesos(P,tau); r={}
        for n,v in W.items(): m=n[:-2]+('_l' if n.endswith('_E') else '_r') if n.endswith(('_E','_D')) else n; r[m]=r.get(m,0)+v
        return r
def volumes(B,J):
    m=B['m']; f=B['fem']; c=B['cin']; ba=B['bar']; X=lambda b:J[b]; sh=X('upperarm_l'); el=X('lowerarm_l'); ha=X('hand_l'); th=X('thigh_l'); kn=X('calf_l'); an=X('foot_l'); bl=X('ball_l'); z=lambda b,d=0.:J[b][2]+d; s3,s2,s1,pv=z('spine_03'),z('spine_02'),z('spine_01'),z('pelvis'); nk=z('neck_01'); hx=th[0]-.089; V=[]
    sw=sh[0]-.192   # ombro extra
    V.append(Loft([(.022,nk+.01,.055*B['pes'],.06*B['pes'],.062*B['pes']),(.022,sh[2]+.018,.082*m**.5,.095*m**.5,.135+sw*.7),(.010,s3+.055,(.118-.012*f)*m**.5,.118*m**.5,(.178-.022*f)*m**.3+sw*.8),(.008,s3-.045,(.112-.008*f)*m**.5+ba*.02,.110*m**.5,(.168-.022*f)*m**.3+sw*.5),(.006,s2-.01,.096*c+ba*.06,.088*c,(.140-.006*f)*c),(.006,s1+.03,.094*c+ba*.07,.086*c,(.136-.002*f)*c),(.010,pv+.045,.098+ba*.05,.100,.144+hx*.7+.004*f),(.012,pv-.03,.090,.108,.160+hx+.012*f),(.012,pv-.085,.070,.090,.110+hx)],['spine_03',(2.9,1.1,'spine_02'),(4.5,1.,'spine_01'),(5.6,1.1,'pelvis')],k=.03,pot=2.5,cap=.5))
    V.append(Mem([(0,.012,nk-.03),(0,.0,nk+.06),(0,-.004,z('head',.05))],[(.060*B['pes'],.062*B['pes'])]*3,(1,0,0),['neck_01',(1.6,.6,'head')],k=.03))
    # peito, costas, trapezio
    if f<.5:
        V+=[Elip((.076+sw*.35,-.083*m**.5,s3+.048),(.090*m**.5+sw*.3,.046*m,.066*m**.5),{'spine_03':1},k=.022,yaw=-14,giro=6),Elip((.115+sw*.5,.052,s3-.045),(.060*m,.060*m,.110),{'spine_03':.7,'spine_02':.3},k=.03),Elip((.062,.070*m**.5,s3+.05),(.075*m**.5+sw*.3,.05*m,.085),{'spine_03':1},k=.03)]
        for i,(h,w) in enumerate(((s2+.072,.046),(s2+.008,.044),(s2-.056,.040))): V.append(Elip((.038,-.083*c-ba*.055,h),(w*.86,.024*m**.6,.033),{'spine_02':.6,'spine_01':.4},k=.010))
        V.append(Elip((.108*c,-.030,s2-.03),(.040,.058,.085),{'spine_02':.5,'spine_01':.5},k=.022))
        V.append(Elip((0,-.125*m**.5,s3+.04),(.008,.030,.075),None,k=.018,tira=1)); V.append(Elip((0,-.118*c-ba*.06,s2+.01),(.006,.022,.13),None,k=.014,tira=1))
    else:
        b=B['bus']; V+=[Elip((.070+sw*.3,-.092,s3+.012),(.066*b**.5,.060*b,.066*b**.5),{'spine_03':1},k=.022,yaw=-10),Elip((.100+sw*.5,.040,s3-.03),(.050*m,.055*m,.095),{'spine_03':.7,'spine_02':.3},k=.03),Elip((.055,.062,s3+.05),(.066,.045,.08),{'spine_03':1},k=.03),Elip((0,-.105,s2-.01),(.006,.018,.11),None,k=.016,tira=1)]
    V.append(Elip((.070+sw*.4,.030,sh[2]+.030*m),(.088+sw*.4,.050,.042*m),{'spine_03':.5,'clavicle_#':.5},k=.03))
    V.append(Elip((0,.128*m**.5,s3-.02),(.010,.016,.20),None,k=.03,tira=1))
    # quadril
    V+=[Elip((.078+hx*.8,.078,pv-.045),(.082+.008*f,.075+.008*f,.088),{'pelvis':.55,'thigh_#':.45},k=.025)]
    # braco
    L=el[0]-sh[0]; Lf=ha[0]-el[0]; r=1.14*m**.85; P=lambda t,a=sh,b=el,dy=0,dz=0:a+(b-a)*t+A(0,dy,dz)
    V.append(Mem([sh+A(-.045,0,0),P(.12),P(.45),P(.80),P(1.)],[(.058*r,.060*r),(.060*r,.060*r),(.050*r,.052*r),(.042*r,.044*r),(.042*r,.042*r)],(0,0,1),['clavicle_#',(.7,.9,'upperarm_#'),(4.,.7,'lowerarm_#')],k=.028))
    V+=[Elip(sh+A(.022,.0,.006),(.080*r,.073*r,.070*r),{'upperarm_#':.75,'clavicle_#':.25},k=.022),Elip(P(.52,dy=-.026*r),(.085*r**.5,.040*r,.042*r),{'upperarm_#':1},k=.014),Elip(P(.46,dy=.026*r),(.095*r**.5,.038*r,.042*r),{'upperarm_#':1},k=.014)]
    V.append(Mem([el,P(.28,el,ha),P(.62,el,ha),P(1.,el,ha)],[(.043*r,.043*r),(.050*r,.053*r),(.041*r,.043*r),(.029*r**.6,.034*r**.6)],(0,0,1),['lowerarm_#',(3.,.5,'lowerarm_#')],k=.02)); V.append(Elip(P(.26,el,ha,dy=-.012,dz=.014*r),(.085*r**.5,.036*r,.038*r),{'lowerarm_#':1},k=.014))
    # perna
    q=1.10*m**.66; PT=lambda t,a=th,b=kn,dy=0,dx=0:a+(b-a)*t+A(dx,dy,0); g=1+.06*f
    V.append(Mem([PT(-.02),PT(.22),PT(.55),PT(.86),PT(1.)],[(.072*q*g,.070*q*g),(.092*q*g,.090*q*g),(.078*q,.074*q),(.060*q,.058*q),(.056*q,.056*q)],(0,-1,0),['pelvis',(.35,.7,'thigh_#'),(3.95,.8,'calf_#')],k=.026))
    V+=[Elip(PT(.40,dy=-.036*q,dx=.012),(.062*q,.050*q,.150),{'thigh_#':1},k=.016),Elip(PT(.72,dy=-.030*q,dx=-.026*q),(.032*q,.034*q,.060),{'thigh_#':1},k=.012),Elip(PT(.72,dy=-.030*q,dx=.032*q),(.030*q,.032*q,.070),{'thigh_#':1},k=.012),Elip(PT(1.,dy=-.040*q),(.034*q,.026*q,.040),{'calf_#':.6,'thigh_#':.4},k=.014)]
    V.append(Mem([kn,PT(.28,kn,an,dy=.006),PT(.62,kn,an),PT(.97,kn,an)],[(.054*q,.054*q),(.060*q,.060*q),(.045*q,.045*q),(.037*q**.6,.036*q**.6)],(0,-1,0),['calf_#',(3.,.4,'calf_#')],k=.02)); V+=[Elip(PT(.27,kn,an,dy=.034*q,dx=.016),(.036*q,.040*q,.098),{'calf_#':1},k=.014),Elip(PT(.25,kn,an,dy=.034*q,dx=-.020),(.034*q,.038*q,.088),{'calf_#':1},k=.014)]
    # pe
    e=B['pe']; V.append(Mem([(an[0],an[1]+.030,.040),(an[0],an[1]-.010,.052),(an[0]+.006,bl[1]+.055,.040),(an[0]+.008,bl[1],.030),(an[0]+.006,bl[1]-.060*e,.022)],[(.040*e,.032*e),(.050,.038*e),(.036,.047*e),(.026,.054*e),(.018,.042*e)],(0,0,1),['foot_#',(2.7,.5,'ball_#')],k=.02,pot=2.6,cap=.9))
    return V
def corta(V,F,planos):
    """cortes retos na malha: planos = [(ponto,normal,filtro(centros)->mascara)]; as faces passam a respeitar a linha"""
    bm=bmesh.new(); vs=[bm.verts.new(p) for p in V]; [bm.faces.new([vs[i] for i in f]) for f in F]
    for p,n,fi in planos:
        C=np.array([f.calc_center_median() for f in bm.faces]); m=fi(C) if fi else np.ones(len(C),bool); fs=[f for f,q in zip(bm.faces[:],m) if q]; ed={e for f in fs for e in f.edges}; vv={v for f in fs for v in f.verts}
        bmesh.ops.bisect_plane(bm,geom=list(vv)+list(ed)+fs,dist=.0015,plane_co=Vector(p),plane_no=Vector(n))
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3]); bm.verts.index_update(); V=np.array([v.co for v in bm.verts]); F=np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); return V,F
class Gente(Pecas):
    """o heroi em pecas. g=Gente(B); g.nu(cor) poe o corpo; g.casca(...) veste"""
    def __init__(s,B,tris=3400,cortes=(),cache='corpo'):
        zera_(); s.B=B; s.J=juntas(B); J=s.J; super().__init__(CorpoH(volumes(B,J))); ha=J['hand_l']; an=J['foot_l']
        peso=lambda P:np.where(P[:,2]<.12,.25,.0)+.35*np.exp(-((P[:,0]-J['lowerarm_l'][0])/.05)**2)+.25*(np.abs(P[:,2]-J['spine_03'][2])<.14)+.3*np.exp(-((P[:,2]-J['calf_l'][2])/.06)**2)
        V,F=s.c.malha(.0085,tris,peso,sig=.33,it=12,cache=f'/home/claude/her6/cache_{cache}'); m=~((np.abs(V[F][:,:,0]).min(1)>ha[0]+.012)|(V[F][:,:,2].min(1)>J['head'][2]+.055)); F=F[m]
        V,F=corta(V,F,[(p,n,f) for p,n,f in cortes]); s.bV,s.bF=V,F; s.bC=V[F].mean(1); s.bN=s.c.normal(V); s.bW=s.c.pesos(V); s.rede={}
    def onde(s,cond): return cond(s.bC)
    def nu(s,classe):
        """classe(C)-> lista de nomes por face ('' = nao desenha, escondida debaixo de roupa fechada)"""
        cl=classe(s.bC); k=[i for i,c in enumerate(cl) if c]; s._sub(k,[cl[i] for i in k],0.)
    def _sub(s,k,cl,off,tom=1.,borda=0.,cb=None,W=None,off2=None):
        F=s.bF[k]; u,i=np.unique(F,return_inverse=True); i=i.reshape(-1,3); o=off(s.bV[u]) if callable(off) else np.full(len(u),float(off)); V=s.bV[u]+s.bN[u]*o[:,None]; Wt={n:v[u] for n,v in s.bW.items()} if W is None else W; s.poe(V,i,cl,Wt,tom)
        if borda:
            e={}; 
            for t in i:
                for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): e[(a,b)]=1
            L=[(a,b) for a,b in e if (b,a) not in e]
            if L and (callable(off) or off>0):   # vira a beirada para dentro: da espessura
                q=sorted({x for ab in L for x in ab}); ix={x:j for j,x in enumerate(q)}; n=len(q); q=np.array(q); V2=np.vstack([V[q],s.bV[u][q]+s.bN[u][q]*(-.004)]); s.poe(V2,[(ix[b],ix[a],ix[a]+n,ix[b]+n) for a,b in L],cb or (cl if isinstance(cl,str) else cl[0]),{m:np.r_[v[q],v[q]] for m,v in Wt.items()} if W is None else W,.72)
            return L,u,V
    def casca(s,cond,off,cl,tom=1.,cb=None):
        """roupa: copia as faces onde cond(C) e verdade, afastadas off do corpo, com beirada grossa"""
        k=np.where(cond(s.bC))[0]; assert len(k),'casca vazia'; return s._sub(k,cl if isinstance(cl,str) else [cl(c) for c in s.bC[k]],off,tom,1,cb)
def zera_():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
