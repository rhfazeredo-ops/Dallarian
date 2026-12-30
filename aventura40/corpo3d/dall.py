# Dallarian (skin base) montado sobre o corpo humano; toda cor vem da folha do dono
import sys; from move import *; TAU=2*math.pi; from pinta import corpo_bl; from corpo import malha
from scipy import ndimage as nd
from scipy.ndimage import gaussian_filter1d as gf
NM='dallf_m'; H=1.8; d_=np.load(NM+'.npz'); DY=float(d_['DY']); IM={}
for v in('frente','costas','esq','dir'):
    a=np.array(Image.open(f'ref/{NM}_{v}.png')).astype(float); IM[v]=(a[...,:3],a[...,3]>127)
def Zp(y): return (1-(y-9)/704)*H        # linha da folha -> altura
def Xp(x): return (x-360.5)*H/706
def Yp(x): return (x-766)*H/705+DY       # vista esq
def pix(v,P):
    h,w=IM[v][1].shape; m=h/H; X=dict(frente=w/2+P[:,0]*m,costas=w/2-P[:,0]*m,esq=(P[:,1]-DY)*m,dir=w-(P[:,1]-DY)*m)[v]; return np.clip(h-1-P[:,2]*m,0,h-1),np.clip(X,0,w-1)
def pinta(P,Nn,masc=None,vistas=('frente','costas','esq','dir'),ex=3,fixo=None):
    out=np.zeros((len(P),3)); tot=np.zeros(len(P))
    for v in vistas:
        C,M=IM[v]; Q=M.copy()
        if masc: Q&=masc(C,v)
        Q=nd.binary_erosion(Q,iterations=2 if masc else 3)
        if Q.sum()<30: continue
        ix=nd.distance_transform_edt(~Q,return_distances=False,return_indices=True); C=C[ix[0],ix[1]]; y,x=pix(v,P); c=np.stack([nd.map_coordinates(C[...,i],[y,x],order=1) for i in range(3)],-1)
        nn=dict(frente=-Nn[:,1],costas=Nn[:,1],esq=Nn[:,0],dir=-Nn[:,0])[v]; k=np.clip(nn,0,1)**ex+1e-4; out+=c*k[:,None]; tot+=k
    return out/tot[:,None]
CZ=lambda C:(C.max(-1)-C.min(-1))
def comp(m):   # maior mancha
    l,n=nd.label(m); return l==(1+np.argmax(nd.sum(m,l,range(1,n+1)))) if n else m
def linha(v,y0,y1): h=IM[v][1].shape[0]; yy=np.arange(h)[:,None]+9; return (yy>=y0)&(yy<=y1)
def hs(C): mx,mn=C.max(-1),C.min(-1); d=np.maximum(mx-mn,1e-3); return np.where(mx==C[...,0],60*(C[...,1]-C[...,2])/d,200),d/np.maximum(mx,1)
def m_cabelo(C,v): h,s=hs(C); m=(h>26.6)&(h<52)&(s>.5)&(C[...,0]>60)&linha(v,0,165)&(IM[v][1]); m=nd.binary_opening(m,iterations=1); l,n=nd.label(m); t=nd.sum(m,l,range(1,n+1)); m=np.isin(l,1+np.where(t>260)[0]); m=nd.binary_closing(np.pad(m,6),iterations=3)[6:-6,6:-6]; bu=nd.binary_fill_holes(m)&~m; l,n=nd.label(bu); t=nd.sum(bu,l,range(1,n+1)); return m|np.isin(l,1+np.where(t<(9999 if v=='costas' else 700))[0])
def m_creme(C,v): h,s=hs(C); m=(h>18)&(h<48)&(s>.16)&(s<.38)&(C[...,0]>140)&linha(v,85,158); m=nd.binary_closing(m,iterations=2); return comp(nd.binary_opening(m,iterations=2))
def m_azul(C,v): return (C[...,2]>C[...,0]*1.05)|((C[...,0]>170)&(CZ(C)<70))
def m_metal(C,v): return (CZ(C)<38)&(C[...,0]>70)
def m_bota(C,v): return linha(v,556,720)
def m_couro(C,v): return (C[...,0]>C[...,2]*1.5)
class Peca: pass
PE=[]; SUB=2
def peca(nome,P,F,cor,W,lisa=True): o=Peca(); o.n,o.P,o.F,o.cor,o.W=nome,np.array(P,float),F,cor,W; PE.append(o); return o
B=[str(b) for b in d_['B']]; J={b:(j[:3],j[3:]) for b,j in zip(B,d_['J'])}
def peso(**k):
    w=np.zeros(len(B)); 
    for b,v in k.items(): w[B.index(b)]=v
    return w/w.sum()
def normais(P,F):
    N=np.zeros_like(P); 
    for f in F: 
        a=P[f]; n=np.cross(a[1]-a[0],a[2]-a[0]) if len(f)==3 else np.cross(a[2]-a[0],a[3]-a[1]); N[f]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def loft(R,seg=72,p=2.4,tampa=(True,True)):   # R: (z,x0,x1,y0,y1) de cima para baixo
    P=[];F=[]; t=np.linspace(0,TAU,seg,endpoint=False); c,s=np.cos(t),np.sin(t); q=2/p
    for z,x0,x1,y0,y1 in R: P+=[((x0+x1)/2+(x1-x0)/2*np.sign(a)*abs(a)**q,(y0+y1)/2+(y1-y0)/2*np.sign(b)*abs(b)**q,z) for a,b in zip(c,s)]
    n=len(R)
    for i in range(n-1):
        for k in range(seg): a=i*seg+k; b=i*seg+(k+1)%seg; F.append([a,a+seg,b+seg,b])
    for k,i in((0,0),(1,n-1)):
        if tampa[k]: P.append(np.mean(P[i*seg:(i+1)*seg],0)); q_=len(P)-1; F+=[[q_,i*seg+j,i*seg+(j+1)%seg] if k==0 else [q_,i*seg+(j+1)%seg,i*seg+j] for j in range(seg)]
    return np.array(P),F
def ext(v,masc,z,lado=None):   # extensao da mancha numa altura
    M=masc; h=M.shape[0]; r=np.where(M[int(np.clip(h-1-z*h/H,0,h-1))])[0]; w=M.shape[1]
    if lado=='e': r=r[r>w/2]
    if lado=='d': r=r[r<w/2]
    if len(r)<3: return None
    return (r.min(),r.max())
def faixa(mf,ms,z0,z1,n,lado=None,su=1.2):   # linhas do loft tiradas das manchas de frente e de lado
    L=[]
    for z in np.linspace(z0,z1,n):
        a=ext('frente',mf,z,lado); b=ext('esq',ms,z)
        L.append((z,*(((np.array(a)-mf.shape[1]/2)*H/mf.shape[0]) if a else (np.nan,)*2),*(((np.array(b))*H/ms.shape[0]+DY) if b else (np.nan,)*2)))
    L=np.array(L)
    for c in range(1,5): v=L[:,c]; ok=~np.isnan(v); L[:,c]=gf(np.interp(np.arange(n),np.where(ok)[0],v[ok]),su,mode='nearest')
    return L
# ---------- cabelo ----------
Cf,Ce=IM['frente'][0],IM['esq'][0]; hf,he=m_cabelo(Cf,'frente'),m_cabelo(Ce,'esq')
if 'masc' in sys.argv: 
    q=[np.where(m[...,None],C,60).astype(np.uint8)[:170] for C,m in((Cf,hf),(Ce,he),(Cf,m_creme(Cf,'frente')),(Ce,m_creme(Ce,'esq')),(IM['costas'][0],m_cabelo(IM['costas'][0],'costas')))]; Image.fromarray(np.concatenate(q,1)).resize((1830*1,int(170*1830/sum(a.shape[1] for a in q)))).save('/tmp/v.png'); sys.exit()
def cabelo():
    zt,zb=H*.998,Zp(160); L=faixa(hf,he,zt-.004,zb,170,su=7)
    # cocuruto redondo: fecha em cupula em vez de tampa reta
    a=L[(L[:,0]<H*.978)][0]; cx,cy=(a[1]+a[2])/2,(a[3]+a[4])/2
    for r in L:
        if r[0]>a[0]: k=math.sqrt(max(0,1-((r[0]-a[0])/(zt-a[0]+.001))**2)); r[1:]=[cx-(cx-a[1])*k,cx+(a[2]-cx)*k,cy-(cy-a[3])*k,cy+(a[4]-cy)*k]
    P,F=loft(L,260,2.1); Nn=normais(P,F); mk={v:m_cabelo(IM[v][0],v) for v in IM}
    def amostra(imgs,Nn,ex=3):
        out=0; tot=0
        for v in('frente','costas','esq','dir'):
            Q=nd.binary_erosion(mk[v],iterations=3); ix=nd.distance_transform_edt(~Q,return_distances=False,return_indices=True); g=imgs[v][ix[0],ix[1]]; Z_=P.copy(); up=np.clip(Nn[:,2],0,1); Z_[:,2]-=up*(.13 if v=='costas' else .02); y,x=pix(v,Z_)
            nn=dict(frente=-Nn[:,1]-.45*up,costas=Nn[:,1]+.9*up,esq=Nn[:,0]-.35*up,dir=-Nn[:,0]-.35*up)[v]; k=np.clip(nn,0,1)**ex+1e-5; out=out+np.stack([nd.map_coordinates(g[...,i],[y,x],order=1) for i in range(g.shape[-1])],-1)*k[:,None]; tot=tot+k
        return out/tot[:,None]
    rel={v:(nd.gaussian_filter(IM[v][0].mean(-1),1.2)-nd.gaussian_filter(IM[v][0].mean(-1),7))[...,None] for v in IM}; Nn0=Nn; dl=amostra(rel,Nn0)[:,0]; c=amostra({v:IM[v][0] for v in IM},Nn0)
    P=P+Nn*(np.clip(dl,-28,28)*.00042)[:,None]
    y,x=pix('frente',P); fora=(nd.map_coordinates((nd.binary_erosion(IM['frente'][1],iterations=4)&~nd.binary_dilation(hf,iterations=1)).astype(float),[y,x],order=1)>.5)&(P[:,1]<J['head'][0][1]+.02)&(Nn0[:,1]<.2)&(P[:,2]<H*.965); F=[f for f in F if not any(fora[i] for i in f)]
    W=np.zeros((len(P),len(B))); k=np.clip((Zp(118)-P[:,2])/.12,0,.75); W+=np.outer(1-k,peso(head=1))+np.outer(k,peso(spine_03=1)); return peca('cabelo',P,F,c,W)
def cachecol():
    a,b=m_creme(Cf,'frente'),m_creme(Ce,'esq'); L=faixa(a,b,Zp(100),Zp(146),60,su=3); L[:,4]=np.maximum(L[:,4],.10); L[:,3]-=.004; P,F=loft(L,200,2.1,(False,False)); Nn=normais(P,F); y,x=pix('frente',P); fora=(nd.map_coordinates(a.astype(float),[y,x],order=1)<.5)&(Nn[:,1]<-.25); F=[f for f in F if not any(fora[i] for i in f)]
    return peca('cachecol',P,F,pinta(P,Nn,m_creme),np.tile(peso(spine_03=.7,neck_01=.3),(len(P),1)))
def saia():
    L=[]
    for y in np.linspace(284,388,50): u=(y-284)/102; L.append((Zp(y),Xp(303-26*u),Xp(420+30*u),Yp(789-4*u),Yp(884+13*u)))
    P,F=loft(L,220,2.5,(False,False)); Nn=normais(P,F)
    # aba da frente desce um pouco mais
    def mk(C,v): return ~m_couro(C,v)&IM[v][1]&linha(v,289,388)
    c=pinta(P,Nn,mk,('frente','costas'),1.0); u=np.clip((Zp(284)-P[:,2])/.26,0,1); s=np.clip(.5+P[:,0]/.20,0,1); k=(u**.8)*.62; W=np.outer(1-k,peso(pelvis=1))+np.outer(k*s,peso(thigh_l=1))+np.outer(k*(1-s),peso(thigh_r=1)); return peca('saia',P,F,c,W)
def cinto():
    L=[(Zp(y),Xp(299-e),Xp(424+e),Yp(784-e),Yp(888+e)) for y,e in((260,-3),(262,0),(274,1.5),(287,0),(289,-3))]; P,F=loft(densa(L,24),260,2.4,(False,False)); Nn=normais(P,F); return peca('cinto',P,F,pinta(P,Nn,lambda C,v:linha(v,263,287)&(C[...,2]<C[...,0]*.95),('frente','costas'),1.0),np.tile(peso(pelvis=.6,spine_01=.4),(len(P),1)))
def bota(s):
    k={'l':'e','r':'d'}[s]; Mf,Me=IM['frente'][1],IM['esq'][1]; L=faixa(Mf,Me,Zp(557),.004,60,k,su=.7); L=np.vstack([[L[0,0]-.012,*(np.mean(L[0,1:3])+np.array([-.5,.5])*np.ptp(L[0,1:3])*.86),*(np.mean(L[0,3:5])+np.array([-.5,.5])*np.ptp(L[0,3:5])*.86)],L]); P,F=loft(densa(L,150),140,2.5,(False,True)); Nn=normais(P,F)
    c=pinta(P,Nn,m_bota); u=np.clip((.20-P[:,2])/.10,0,1); W=np.outer(1-u,peso(**{'calf_'+s:1}))+np.outer(u,peso(**{'foot_'+s:1})); t=np.clip((-.17-P[:,1])/.05,0,1)*u; W=W*(1-t[:,None])+np.outer(t,peso(**{'ball_'+s:1})); return peca('bota_'+s,P,F,c,W)
def bola(c,r,n=20,R=np.eye(3)):
    P=[];F=[]
    for i in range(n+1):
        a=math.pi*i/n
        for k in range(2*n): b=TAU*k/(2*n); P.append(R@np.array([r[0]*math.sin(a)*math.cos(b),r[1]*math.sin(a)*math.sin(b),r[2]*math.cos(a)])+c)
    for i in range(n):
        for k in range(2*n): a=i*2*n+k; b=i*2*n+(k+1)%(2*n); F.append([a,a+2*n,b+2*n,b])
    return np.array(P),F
def giro(e,g): a=math.radians(g); return np.array(Matrix.Rotation(a,3,e))
def ombreira(s):
    k=1 if s=='l' else -1; c=np.array([k*Xp(449),(Yp(818)+Yp(903))/2,Zp(156)]); P,F=bola(c,(.098,.118,.085),36,giro('Y',k*32)); Q=(P-c)@giro('Y',k*32); F=[f for f in F if min(Q[i,2] for i in f)>-.012]; q=np.abs(Q[:,2]+.004)<.012; P=P+(P-c)*np.where(Q[:,2]<.012,.06,0)[:,None]; Nn=normais(P,F)
    return peca('omb_'+s,P,F,pinta(P,Nn,lambda C,v:comp2(m_metal(C,v)&linha(v,116,178))),np.tile(peso(**{'clavicle_'+s:.55,'upperarm_'+s:.45}),(len(P),1)))
def comp2(m): return nd.binary_opening(m,iterations=2)
def joelheira(s):
    k=1 if s=='l' else -1; q=[p for p in PE if p.n=='corpo'][0].P; q=q[(np.abs(q[:,2]-Zp(492))<.03)&(np.abs(q[:,0]-k*Xp(424))<.03)]; c=np.array([k*Xp(424),q[:,1].min()+.050,Zp(492)]); P,F=bola(c,(.072,.078,.088),30); F=[f for f in F if max(P[i,1]-c[1] for i in f)<.012]; Nn=normais(P,F); return peca('joe_'+s,P,F,pinta(P,Nn,lambda C,v:comp2(m_metal(C,v)&linha(v,462,524))),np.tile(peso(**{'thigh_'+s:.5,'calf_'+s:.5}),(len(P),1)))
def bolsa():
    L=[(Zp(y),Xp(270+e),Xp(322-e),Yp(832+e*.6),Yp(884-e*.6)) for y,e in((274,6),(278,1),(300,0),(326,2),(334,5),(336,12))]; P,F=loft(densa(L,40),120,4.5); Nn=normais(P,F); return peca('bolsa',P,F,pinta(P,Nn,lambda C,v:linha(v,275,336)&(C[...,2]<C[...,0]*.9)&((np.arange(C.shape[1])[None]<194) if v=='frente' else (np.arange(C.shape[1])[None]>265)&(np.arange(C.shape[1])[None]<322) if v=='costas' else True),('frente','costas'),1.0),np.tile(peso(pelvis=.75,thigh_r=.25),(len(P),1)))
def corpo():
    o,_=corpo_bl(NM,SUB); P,W=dados(o,B); F=[list(p.vertices) for p in o.data.polygons]; bpy.data.objects.remove(o)
    # tunica lisa: alisa o relevo dos musculos do tronco
    import scipy.sparse as sp
    a=[];b=[]
    for f in F:
        for i in range(len(f)): a+=[f[i],f[i-1]]; b+=[f[i-1],f[i]]
    A=sp.csr_matrix((np.ones(len(a)),(a,b)),(len(P),)*2); A.data[:]=1; A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    tr=W[:,[B.index(x) for x in('pelvis','spine_01','spine_02','spine_03')]].sum(1); k=np.clip(tr*1.4-.2,0,1)*(P[:,2]<Zp(128)); per=W[:,[B.index(x+s) for x in('thigh','calf') for s in('_l','_r')]].sum(1); k=np.maximum(k,.8*per)
    for _ in range(26 if SUB==1 else 60): P=P+k[:,None]*.6*(A@P-P)
    # coxa e quadril cabem dentro da saia
    zc=P[:,2]; u=np.clip((Zp(284)-zc)/(Zp(284)-Zp(386)),0,1); fx=Xp(303-26*u),Xp(420+30*u),Yp(789-4*u),Yp(884+13*u); q=(tr+per>.4)&(zc<Zp(262))&(zc>Zp(392)); cx,cy=(fx[0]+fx[1])/2,(fx[2]+fx[3])/2; r=((np.abs((P[:,0]-cx)/((fx[1]-fx[0])/2)))**2.5+(np.abs((P[:,1]-cy)/((fx[3]-fx[2])/2)))**2.5)**.4; f=np.where(q&(r>.86),.86/np.maximum(r,.01),1); P[:,0]=cx+(P[:,0]-cx)*f; P[:,1]=cy+(P[:,1]-cy)*f
    Nn=normais(P,F); i=lambda x:B.index(x); br=W[:,[j for j,x in enumerate(B) if x.split('_')[0] in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')]].sum(1)
    c0=pinta(P,Nn,None,('frente','costas','esq','dir'),7); c1=pinta(P,Nn,None,('frente','costas'),1.0); cab=W[:,i('head')]+W[:,i('neck_01')]; k=np.clip(1.6*np.maximum(br,cab)-.3,0,1)[:,None]; c=c0*k+c1*(1-k)
    # tronco: nada de cabelo, alca do lado do braco ou bolsa carimbados
    calca=pinta(P,Nn,lambda C,v:linha(v,402,455)&(CZ(C)<45),('frente','costas'),1.0); q=(per+W[:,i('pelvis')]>.5)&(P[:,2]>Zp(405)); c[q]=calca[q]*0+np.array([52,48,66])
    # rosto: pele onde o cabelo passaria na frente
    nh=pinta(P,Nn,lambda C,v:~nd.binary_dilation(m_cabelo(C,v),iterations=3)&linha(v,0,112),('frente','esq','dir'),9); q=(cab>.5)&(P[:,2]>Zp(118)); c[q]=nh[q]
    y,x=pix('frente',P); som=nd.map_coordinates(nd.binary_erosion(hf,iterations=1).astype(float),[y,x],order=1)>.5; hc=J['head'][0]+np.array([0,.0,.10]); y,x=pix('esq',P); sl=nd.map_coordinates(he.astype(float),[y,x],order=1)>.5; esc=(W[:,i('head')]>.5)&((som&(P[:,2]>Zp(62)))|(P[:,1]>J['head'][0][1]+.0)|(sl&(P[:,2]>Zp(56)))); c[esc]=np.array([150,98,44]); k=gsm(A,esc.astype(float),14); P=P+(hc-P)*(k*.12)[:,None]
    jo=(per>.5)&(P[:,2]<Zp(455))&(P[:,2]>Zp(530))&(CZ(c)<34)&(c.mean(1)>75); c[jo]=np.array([52,48,66])
    mao=W[:,[j for j,x in enumerate(B) if x.split('_')[0] in('index','middle','ring','pinky','thumb')]].sum(1); q=(mao>.5)&(c[:,2]>c[:,0]*.72); c[q]=np.array([222,152,108])
    # tira pes (vao as botas) e o que fica dentro da saia
    fo=W[:,[j for j,x in enumerate(B) if x[:4] in('foot','ball')]].sum(1); F=[f for f in F if not all((fo[v]>.4 and P[v,2]<.34) or P[v,2]<Zp(572) for v in f)]
    P=np.where((P[:,2]<Zp(565))[:,None]&(per[:,None]>.5),P*[1,1,1]+0,P); return peca('corpo',P,F,c,W)
def gsm(A,v,n):
    for _ in range(n): v=A@v
    return v
def densa(L,n): L=np.array(L,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1)+1e-6)]; u=np.linspace(0,t[-1],n); return np.stack([np.interp(u,t,L[:,i]) for i in range(5)],1)
def olhos():
    V,F,G=malha(); N=d_['N']
    for g_ in('helper-l-eye','helper-r-eye'):
        f=[q for q,g in zip(F,G) if g==g_]; ids=sorted({i for q in f for i in q}); m={v:i for i,v in enumerate(ids)}; P=N[ids]; c0=(P.min(0)+P.max(0))/2; P,F2=bola(c0,(np.ptp(P,0)/2)*1.0,16); k=(P-c0)/np.ptp(P,0).max()*2; r=np.hypot(k[:,0],k[:,2]+.02); c=np.where((r<.24)[:,None],[24,28,44],np.where((r<.52)[:,None],[70,120,190],[236,232,226])).astype(float); peca('olho'+g_[7],P,F2,c,np.tile(peso(head=1),(len(P),1)))
def monta():
    corpo(); olhos(); cabelo(); cachecol(); saia(); cinto(); [f(s) for f in(bota,ombreira,joelheira) for s in'lr']; bolsa(); return PE
def bl(p):
    me=bpy.data.meshes.new(p.n); me.from_pydata(p.P.tolist(),[],[list(map(int,f)) for f in p.F]); me.update(); me.shade_smooth(); o=bpy.data.objects.new(p.n,me); bpy.context.scene.collection.objects.link(o); a=me.color_attributes.new('cor','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[np.clip(p.cor/255,0,1)**2.2,np.ones(len(p.P))].ravel()); m=bpy.data.materials.get('pintado')
    if not m: m=mat('pintado',(200,150,110)); t=m.node_tree; at=t.nodes.new('ShaderNodeVertexColor'); at.layer_name='cor'; b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0]; t.links.new(at.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.65
    me.materials.append(m); p.o=o; return o
def luz(sc): sc.objects['sol'].data.angle=.3; sc.objects['sol'].data.energy=2.5; sc.cycles.samples=20
# ---------- martelo: x = largura da cabeca, y = fundo, z = cabo; pegada em z=0, cabeca para cima ----------
def martelo():
    I_=np.array(Image.open('ref/martelo.png').convert('RGB')).astype(float); e=1.22/981; Zm=lambda y:(y-22)*e-.42; cor=[]; PP=[];FF=[]
    def add(P,F,modo):
        P=np.array(P,float); Nn=normais(P,F); c=np.zeros((len(P),3))
        for i,(p,n) in enumerate(zip(P,Nn)):
            y=(p[2]+.42)/e+22
            if abs(n[0])>abs(n[1])*1.15 : x=607+(p[1])/e*(1 if n[0]>0 else -1)*(.98)
            else: x=262+p[0]/e*(1 if n[1]<0 else -1)*.98
            c[i]=I_[int(np.clip(y,26,999)),int(np.clip(x,0,1535))]
        k=sum(len(q) for q in PP); PP.append(P); FF.extend([[a+k for a in f] for f in F]); cor.append(c)
    cil=lambda L,seg,p:loft([(Zm(y),-r*e,r*e,-r*e,r*e) for y,r in L][::-1],seg,p)
    add(*cil([(60+i*(720/60),24) for i in range(61)],32,2),0)
    add(*cil([(24,24),(34,33),(50,33),(62,24),(66,27),(78,27)],8,2),0); add(*cil([(768,30),(788,37),(800,28),(803,28),(812,44),(834,44)],8,2),0)
    # cabeca: caixa chanfrada bem dividida
    zc=Zm(919); hx,hy,hz=129*e,77*e,83*e; ch=33*e; P=[];F=[]; n=40
    for ax,sg in((0,1),(0,-1),(1,1),(1,-1),(2,1),(2,-1)):
        u=[(1,2),(2,0),(0,1)][ax]; k=len(P)
        for i in range(n+1):
            for j in range(n+1):
                p=np.zeros(3); h=np.array([hx,hy,hz]); p[u[0]]=(i/n*2-1)*h[u[0]]; p[u[1]]=(j/n*2-1)*h[u[1]]; p[ax]=sg*h[ax]; d=h-np.abs(p); o_=sorted(d)[:3]; t=ch-(d[u[0]] if d[u[0]]<d[u[1]] else d[u[1]]); 
                if t>0: p[ax]=sg*(h[ax]-t*.55)
                m=np.array([hx,hy,hz]); l=m[u[0]]-max(0,(ch-d[u[1]]))*.55; p[u[0]]=np.clip(p[u[0]],-l,l); P.append(p+[0,0,zc])
        for i in range(n):
            for j in range(n): a=k+i*(n+1)+j; f=[a,a+n+1,a+n+2,a+1]; F.append(f if sg>0 else f[::-1])
    add(P,F,1); P=np.concatenate(PP); return peca('martelo',P,FF,np.concatenate(cor),np.zeros((len(P),len(B))))
def osso_dir(T,b): A,t=T[b]; return A@J[b][0]+t
class Heroi:
    def __init__(s): s.m=Mov(NM+'.npz'); s.duas=True
    def ik(s,T,l,alvo,dir_mao=None):   # braco de dois ossos ate o alvo
        bs=['upperarm_'+l,'lowerarm_'+l,'hand_'+l]; a=osso_dir(T,bs[0]); e=osso_dir(T,bs[1]); h=osso_dir(T,bs[2]); L1,L2=np.linalg.norm(e-a),np.linalg.norm(h-e); d=alvo-a; D=min(np.linalg.norm(d),(L1+L2)*.985); d/=np.linalg.norm(d); alvo=a+d*D; x=(L1*L1-L2*L2+D*D)/(2*D); r=math.sqrt(max(0,L1*L1-x*x)); pole=np.array([.5 if l=='l' else -.5,.35,-1.]); pole=pole-d*(pole@d); pole/=np.linalg.norm(pole); e2=a+d*x+pole*r
        R1=rot(e-a,e2-a); R2=rot(h-e,alvo-e2)
        A,t=T[bs[0]]; T[bs[0]]=(R1@A,R1@(t-a)+a); A,t=T[bs[1]]; T[bs[1]]=(R2@A,R2@(t-e)+e2); g=R2
        for b in s.m.B:
            if b.endswith('_'+l) and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb'): A,t=T[b]; T[b]=(g@A,g@(t-h)+alvo)
        return T
    def pegada(s,T,l):
        i,p,m=[osso_dir(T,x+'_01_'+l) for x in('index','pinky','middle')]; h=osso_dir(T,'hand_'+l); f=osso_dir(T,'middle_02_'+l); z=i-p; z/=np.linalg.norm(z); y=m-h; y/=np.linalg.norm(y); n=np.cross(y,z)*(1 if l=='r' else -1); c=h*.25+m*.75; dd=(f-m); n=dd-y*(dd@y)-z*(dd@z); n/=max(np.linalg.norm(n),1e-6); return c+n*.045,z,n,y
    def quadro(s,acao,f,mart='mao',vira=0):
        P=np.zeros((1,3)); _,T=s.m.pose(P,np.zeros((1,len(s.m.B))),acao,f); q=s.m.R['Sword_Idle'][0]
        # dedos fechados em volta do cabo
        for l in'rl':
            A=T['hand_'+l][0]; q_=s.m.R['Sword_Idle'][0]; rs=s.m.R['rest']; hb=q_['hand_r'][0]@rs['hand_r'][0].T
            for d in('index','middle','ring','pinky','thumb'):
                pa='hand_'+l
                for k in(1,2,3):
                    b=f'{d}_0{k}_{l}'; br=f'{d}_0{k}_r'; M=q_[br][0]@rs[br][0].T; rel=hb.T@M
                    if l=='l': S=np.diag([-1,1,1]); rel=S@rel@S
                    Hh=T['hand_'+l][0]@s.m.al['hand_'+l].T; Mb=Hh@rel@s.m.al[b]; h0=J[b][0]; A2,t2=T[pa]; c=A2@h0+t2; T[b]=(Mb,c-Mb@h0); pa=b
        c,z,n,y=s.pegada(T,'r'); 
        if s.duas and mart=='mao':
            alvo=c+z*.30; cl,zl,nl,yl=s.pegada(T,'l'); h=osso_dir(T,'hand_l'); T=s.ik(T,'l',alvo-(cl-h))
        X=n; Mx=np.stack([X,np.cross(z,X),z],1); s.T=T; s.H=(Mx,c); return T
    def aplica(s,ps):
        for p in ps:
            if p.n=='martelo': N=p.P@s.H[0].T+s.H[1]
            else:
                N=np.zeros_like(p.P)
                for i,b in enumerate(s.m.B):
                    w=p.W[:,i:i+1]
                    if w.max()>0: A,t=s.T[b]; N+=w*(p.P@A.T+t)
            p.o.data.vertices.foreach_set('co',N.ravel()); p.o.data.update()
if __name__=='__main__':
    sc=zera(); luz(sc); monta(); R=bpy.data.objects.new('R',None); sc.collection.objects.link(R)
    for p in PE: bl(p).parent=R
    px=900; camera(sc,1.95,(0,-.03,.9),1,ss=1,elev=6); sc.render.resolution_x=sc.render.resolution_y=px; I=Image.new('RGB',(px*4,px),(110,125,110))
    for i,a in enumerate((0,-40,-90,180)): R.rotation_euler=(0,0,math.radians(a)); q=foto(sc,'/tmp/p.png'); I.paste(q,(i*px,0),q)
    I.save('/tmp/v1.png')
    # rosto e cabelo de perto, e de cima
    bpy.data.objects.remove(sc.camera); camera(sc,.62,(0,-.06,1.6),1,ss=1,elev=10); sc.render.resolution_x=sc.render.resolution_y=600; Q=Image.new('RGB',(2400,600),(110,125,110))
    for i,(a,e) in enumerate(((0,0),(-40,0),(-35,1),(150,1))):
        if e and i==2: bpy.data.objects.remove(sc.camera); camera(sc,.62,(0,-.0,1.6),1,ss=1,elev=42); sc.render.resolution_x=sc.render.resolution_y=600
        R.rotation_euler=(0,0,math.radians(a)); q=foto(sc,'/tmp/p.png'); Q.paste(q,(i*600,0),q)
    Q.save('/tmp/v3.png')
    if 'so' in sys.argv: sys.exit()
    martelo(); bl(PE[-1]).parent=R; he_=Heroi(); bpy.data.objects.remove(sc.camera); camera(sc,2.9,(0,0,1.0),1,ss=1,elev=40); sc.render.resolution_x=sc.render.resolution_y=px=600; I=Image.new('RGB',(px*4,px*2),(98,125,88))
    for i,(a,f,g) in enumerate((('Sword_Idle',0,-35),('Jog_Fwd_Loop',4,-45),('Jog_Fwd_Loop',16,0),('Jog_Fwd_Loop',10,135),('Sword_Attack',8,-35),('Sword_Attack',13,-35),('Sword_Attack',18,-35),('Sword_Regular_A',8,30))):
        he_.quadro(a,f); he_.aplica(PE); R.rotation_euler=(0,0,math.radians(g)); q=foto(sc,'/tmp/p.png'); I.paste(q,((i%4)*px,i//4*px),q)
    I.save('/tmp/v.png')
