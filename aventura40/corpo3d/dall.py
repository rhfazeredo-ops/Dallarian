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
PE=[]; SUB=2; PORTE_ON=True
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
def _x(): pass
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
    zt,zb=H*.990,Zp(150); L=faixa(hf,he,zt-.004,zb,170,su=7)
    # cocuruto redondo: fecha em cupula em vez de tampa reta
    a=L[(L[:,0]<H*.978)][0]; cx,cy=(a[1]+a[2])/2,(a[3]+a[4])/2
    D=[]
    for t in np.linspace(0,1,40)[:-1]*math.pi/2:   # cupula: anel do topo ate a linha a
        k=max(math.sin(t),.01); yf=a[3]+(1-k)*.05; D.append([a[0]+(zt-a[0])*math.cos(t),cx-(cx-a[1])*k,cx+(a[2]-cx)*k,yf,yf+(a[4]-a[3])*k-(1-k)*.05*k])
    L=np.vstack([D,L[L[:,0]<=a[0]]])
    L[:,1:3]*=.93; L[:,4]-=.008; L=densa(L,170); P,F=loft(L,260,2.1); Nn=normais(P,F); mk={v:m_cabelo(IM[v][0],v) for v in IM}
    def amostra(imgs,Nn,ex=3):
        out=0; tot=0
        for v in('frente','costas','esq','dir'):
            Q=nd.binary_erosion(mk[v],iterations=3); ix=nd.distance_transform_edt(~Q,return_distances=False,return_indices=True); g=imgs[v][ix[0],ix[1]]; Z_=P.copy(); up=np.clip(Nn[:,2],0,1); Z_[:,2]-=up*(.13 if v=='costas' else .02); y,x=pix(v,Z_)
            nn=dict(frente=-Nn[:,1]-.45*up,costas=Nn[:,1]+.9*up,esq=Nn[:,0]-.35*up,dir=-Nn[:,0]-.35*up)[v]; k=np.clip(nn,0,1)**ex+1e-5; out=out+np.stack([nd.map_coordinates(g[...,i],[y,x],order=1) for i in range(g.shape[-1])],-1)*k[:,None]; tot=tot+k
        return out/tot[:,None]
    rel={v:(nd.gaussian_filter(IM[v][0].mean(-1),1.2)-nd.gaussian_filter(IM[v][0].mean(-1),7))[...,None] for v in IM}; Nn0=Nn; dl=amostra(rel,Nn0)[:,0]; c=amostra({v:IM[v][0] for v in IM},Nn0)
    P=P+Nn*(np.clip(dl,-28,28)*.00015)[:,None]
    y,x=pix('frente',P); fora=(nd.map_coordinates((nd.binary_erosion(IM['frente'][1],iterations=4)&~nd.binary_dilation(hf,iterations=1)).astype(float),[y,x],order=1)>.5)&(P[:,1]<J['head'][0][1]+.02)&(Nn0[:,1]<.2)&(P[:,2]<H*.965); F=[f for f in F if not any(fora[i] for i in f)]
    W=np.zeros((len(P),len(B))); k=np.clip((Zp(118)-P[:,2])/.12,0,.75); W+=np.outer(1-k,peso(head=1))+np.outer(k,peso(spine_03=1)); c=c*.55; global CASCA; CASCA=(L,P,Nn,fora.reshape(-1)[:len(L)*260].reshape(len(L),260),c); return peca('cabelo',P,F,c,W)
def mechas():
    L,P,Nn,fora,c=CASCA; nr=len(L); P=P[:nr*260].reshape(nr,260,3); Nn=Nn[:nr*260].reshape(nr,260,3); rng=np.random.RandomState(7); PP=[];FF=[];CC=[]; prof=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,65],axis=0),axis=1))]
    claro,medio,esc=[np.array(v,float) for v in((244,190,100),(206,145,66),(120,72,28))]
    def tubo(C,N,rr,ton):
        k=sum(len(q) for q in PP); m=10; T_=np.gradient(C,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True)+1e-9; S_=np.cross(N,T_); S_/=np.linalg.norm(S_,axis=1,keepdims=True)+1e-9; Q=[];co=[]
        for i in range(len(C)):
            for a in range(m):
                t=TAU*a/m; e=S_[i]*math.cos(t)*rr[i]*1.5+N[i]*math.sin(t)*rr[i]*.85; Q.append(C[i]+e); u=i/(len(C)-1); b=.5+.5*math.sin(t); f=np.clip(b**1.6*.85-.05-.22*u+ton+.12*math.sin(u*15),0,1); co.append(esc+(medio-esc)*min(1,f*2) if f<.5 else medio+(claro-medio)*(f*2-1))
        F=[[k+i*m+a,k+i*m+(a+1)%m,k+(i+1)*m+(a+1)%m,k+(i+1)*m+a] for i in range(len(C)-1) for a in range(m)]; PP.append(np.array(Q)); CC.append(np.array(co)); FF.extend(F)
    for cam,(nm,rb) in enumerate(((30,.0185),(26,.0145))):
        for q in range(nm):
            th=(q+.5*cam)/nm*260+rng.uniform(-1.5,1.5); fase=rng.uniform(0,TAU); amp=rng.uniform(5,9); ini=1 if cam==0 else int(rng.uniform(12,70)); fim=int(nr*rng.uniform(.84,1.0)) if cam==0 else int(min(nr,ini+nr*rng.uniform(.38,.62))); C=[];N=[]
            for i in range(ini,fim,2):
                u=(i-ini)/max(1,fim-ini); jx=(th+amp*u*math.sin(fase+(i/nr)*13))%260; j0=int(jx)%260
                if fora[i,j0] or (Nn[i,j0,1]<-.45 and P[i,j0,2]<Zp(20+26*min(1,abs(P[i,j0,0])/.075)**2)): break
                fr=jx-int(jx); p=P[i,j0]*(1-fr)+P[i,(j0+1)%260]*fr; n=Nn[i,j0]; C.append(p+n*(-.002+.007*cam+.008*math.sin(fase+(i/nr)*13+1.2)*min(1,u*2))); N.append(n)
            if len(C)<7: continue
            C=gf(np.array(C),1.6,axis=0,mode='nearest'); N=np.array(N); n=len(C); u=np.linspace(0,1,n); C[-4:]+=N[-4:]*np.linspace(0,.018,4)[:,None]; rr=rb*np.clip(np.minimum(.45+u*3.2,1),0,1)*np.sqrt(np.clip(1-u**3.2,.0,1)); tubo(C,N,np.maximum(rr,.0008),rng.uniform(-.18,.22))
    ap=P[0].mean(0); Q,F2=bola(ap-[0,0,.012],(.030,.030,.020),10); k=sum(len(q) for q in PP); PP.append(Q); CC.append(np.tile(medio,(len(Q),1))); FF.extend([[a+k for a in f] for f in F2])
    P=np.concatenate(PP); W=np.zeros((len(P),len(B))); k=np.clip((Zp(118)-P[:,2])/.12,0,.75); W+=np.outer(1-k,peso(head=1))+np.outer(k,peso(spine_03=1)); return peca('mechas',P,FF,np.concatenate(CC),W)
def cachecol():
    a,b=m_creme(Cf,'frente'),m_creme(Ce,'esq'); L=faixa(a,b,Zp(100),Zp(146),60,su=3); L[:,4]=np.maximum(L[:,4],.10); L[:,3]-=.004; P,F=loft(densa(L,130),420,2.1,(False,False)); Nn=normais(P,F); y,x=pix('frente',P); fora=(nd.map_coordinates(nd.gaussian_filter(a.astype(float),1.6),[y,x],order=1)<.45)&(Nn[:,1]<-.25); F=[f for f in F if not any(fora[i] for i in f)]
    return peca('cachecol',P,F,pinta(P,Nn,m_creme),np.tile(peso(spine_03=.7,neck_01=.3),(len(P),1)))
def saia():
    L=[]
    for y in np.linspace(284,388,50): u=((y-284)/104)**.72; L.append((Zp(y),Xp(303-26*u),Xp(420+30*u),Yp(789-4*u),Yp(884+13*u)))
    P,F=loft(L,220,2.5,(False,False)); Nn=normais(P,F)
    # aba da frente desce um pouco mais
    fr=np.clip((.082-np.abs(P[:,0]-.004))/.006,0,1)*(P[:,1]<Yp(820)); u_=np.clip((Zp(330)-P[:,2])/(Zp(330)-Zp(388)),0,1); P[:,2]-=fr*u_*(Zp(388)-Zp(400)); P[:,1]-=fr*u_*.010
    def mk(C,v): x=np.arange(C.shape[1])[None]; return IM[v][1]&linha(v,290,399)&((x>150)&(x<316) if v=='frente' else (x>146)&(x<262))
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
    k=1 if s=='l' else -1; c=np.array([k*Xp(449),(Yp(818)+Yp(903))/2,Zp(156)]); Ry=giro('Y',k*32); PP=[];FF=[];CC=[]
    def add(P,F,cor): n=sum(len(q) for q in PP); PP.append(P); CC.append(cor); FF.extend([[a+n for a in f] for f in F])
    def aco(P,Nn,cl=1.): t=np.clip(.5+.5*Nn[:,2]*.8-.25*np.abs(Nn[:,1]),0,1)[:,None]; return (np.array([92,94,108])*(1-t)+np.array([206,208,216])*t)*cl
    def aro(cc,rx,ry,z,g,cor):
        m=64; t=np.linspace(0,TAU,m,endpoint=False); C_=np.array([Ry@np.array([rx*math.cos(a),ry*math.sin(a),z])+cc for a in t]); Q=[];F=[]
        for a in range(m):
            T_=C_[(a+1)%m]-C_[a-1]; T_/=np.linalg.norm(T_); o_=C_[a]-cc; o_-=T_*(o_@T_); o_/=np.linalg.norm(o_); u=np.cross(T_,o_); Q+=[C_[a]+(o_*math.cos(b)+u*math.sin(b))*g for b in np.linspace(0,TAU,10,endpoint=False)]
        F=[[a*10+b,a*10+(b+1)%10,((a+1)%m)*10+(b+1)%10,((a+1)%m)*10+b] for a in range(m) for b in range(10)]; Q=np.array(Q); add(Q,F,aco(Q,normais(Q,F))*cor)
    for esc,dz,zmin,cl in((1.05,-.040,-.022,.86),(1.0,0,-.008,1.0)):   # placa de baixo e placa de cima
        r_=np.array([.098,.118,.082])*esc; c2=c+Ry@np.array([0,0,dz]); P,F=bola(c2,r_,40,Ry); Q=(P-c2)@Ry; F=[f for f in F if min(Q[i,2] for i in f)>zmin]
        ks=np.exp(-(Q[:,1]/.010)**2)*(Q[:,2]>0)*(1 if dz==0 else 0); P=P+(P-c2)*(ks*.05)[:,None]; add(P,F,aco(P,normais(P,F),cl)); aro(c2,r_[0]*1.0,r_[1]*1.0,zmin,.0085,np.array([1.,1.,1.]) if dz else np.array([1.02,.86,.52]))
    P=np.concatenate(PP); return peca('omb_'+s,P,FF,np.clip(np.concatenate(CC),0,255),np.tile(peso(**{'clavicle_'+s:.55,'upperarm_'+s:.45}),(len(P),1)))
def comp2(m): return nd.binary_opening(m,iterations=2)
def joelheira(s):
    k=1 if s=='l' else -1; q=[p for p in PE if p.n=='corpo'][0].P; q=q[(np.abs(q[:,2]-Zp(492))<.03)&(np.abs(q[:,0]-k*Xp(424))<.03)]; c=np.array([k*Xp(424),Yp(806)+.066,Zp(490)]); P,F=bola(c,(.068,.078,.086),30); F=[f for f in F if max(P[i,1]-c[1] for i in f)<.012]; Nn=normais(P,F); return peca('joe_'+s,P,F,pinta(P,Nn,lambda C,v:comp2(m_metal(C,v)&linha(v,462,524))),np.tile(peso(**{'thigh_'+s:.5,'calf_'+s:.5}),(len(P),1)))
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
    nh=pinta(P,Nn,lambda C,v:~nd.binary_dilation(m_cabelo(C,v),iterations=3)&linha(v,0,112),('frente','esq','dir'),18); q=(cab>.5)&(P[:,2]>Zp(118)); c[q]=nh[q]
    y,x=pix('frente',P); som=nd.map_coordinates(nd.binary_erosion(hf,iterations=1).astype(float),[y,x],order=1)>.5; hc=J['head'][0]+np.array([0,.0,.10]); y,x=pix('esq',P); sl=nd.map_coordinates(he.astype(float),[y,x],order=1)>.5; esc=(W[:,i('head')]>.5)&((som&(P[:,2]>Zp(62)))|(P[:,1]>J['head'][0][1]+.0)|(sl&(P[:,2]>Zp(56)))); c[esc]=np.array([150,98,44]); k=gsm(A,esc.astype(float),14); P=P+(hc-P)*(k*.12)[:,None]
    q=(cab>.5)&(P[:,2]<Zp(80))&(P[:,2]>Zp(95))&(np.abs(P[:,0])>.030)&(P[:,1]<J['head'][0][1]-.02); c[q]=.25*c[q]+.75*np.array([216,150,106])
    jo=(per>.5)&(P[:,2]<Zp(455))&(P[:,2]>Zp(530))&(CZ(c)<34)&(c.mean(1)>75); c[jo]=np.array([52,48,66])
    mao=W[:,[j for j,x in enumerate(B) if x.split('_')[0] in('index','middle','ring','pinky','thumb')]].sum(1); q=(mao>.5)&(c[:,2]>c[:,0]*.72); c[q]=np.array([222,152,108])
    # tira pes (vao as botas) e o que fica dentro da saia
    fo=W[:,[j for j,x in enumerate(B) if x[:4] in('foot','ball')]].sum(1); F=[f for f in F if not all((fo[v]>.4 and P[v,2]<.34) or P[v,2]<Zp(563) for v in f)]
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
    corpo(); olhos(); cabelo(); mechas(); cachecol(); saia(); cinto(); [f(s) for f in(bota,ombreira,joelheira) for s in'lr']; bolsa(); porte() if PORTE_ON else None; return PE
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
# ---------- porte heroico: engrossa e alarga por osso, igual para corpo e roupa ----------
PORTE=dict(upperarm=(1.0,1.16),lowerarm=(1.0,1.20),hand=(1.22,1.22),dedo=(1.22,1.22),thigh=(.97,1.08),calf=(.97,1.08),foot=(1.10,1.10),head=(1.10,1.10),neck_01=(1.0,1.12),clavicle=(1.22,1.10),spine_03=(1.02,1.10),spine_02=(1.0,1.05),spine_01=(1.0,1.0),pelvis=(1.0,1.0))
def porte():
    global J
    from corpo import eixo; X={}; NJ={}
    def faz(b):
        if b in X: return X[b]
        p=RIG[b]['parent']; h=J[b][0]; n=b.split('_')[0]; k=PORTE.get(b) or PORTE.get('dedo' if n in('index','middle','ring','pinky','thumb') else 'foot' if n=='ball' else n,(1,1))
        if not p or p=='Root': c=h
        else: A,t=faz(p); c=A@h+t
        d=J[b][1]-h; A=np.eye(3)*k[0] if k[0]==k[1] else eixo(d if np.linalg.norm(d)>1e-6 else np.array([0,0,1.]),*k); X[b]=(A,c-A@h); return X[b]
    X['Root']=(np.eye(3),np.zeros(3)); [faz(b) for b in B if b!='Root']; bx=0
    for p in PE:
        if p.n=='martelo': continue
        N=np.zeros_like(p.P)
        for i,b in enumerate(B):
            w=p.W[:,i:i+1]
            if w.max()>0: A,t=X[b]; N+=w*(p.P@A.T+t)
        p.P=N; bx=min(bx,N[:,2].min()) if p.n.startswith('bota') else bx
    fl=min(p.P[:,2].min() for p in PE if p.n.startswith('bota'))
    for p in PE:
        if p.n!='martelo': p.P[:,2]-=fl
    J={b:(X[b][0]@J[b][0]+X[b][1]-[0,0,fl],X[b][0]@J[b][1]+X[b][1]-[0,0,fl]) for b in B}
def osso_dir(T,b): A,t=T[b]; return A@J[b][0]+t
class Heroi:
    def __init__(s): s.m=Mov(NM+'.npz'); s.m.J=J; s.m.refaz(); s.duas=True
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
        def vira(l,eixo):   # gira a mao em volta da pegada ate o cabo passar certo por ela
            c_,z_,_,_=s.pegada(T,l); g=rot(z_,eixo) if z_@eixo>-.98 else np.eye(3)
            for b in s.m.B:
                if b.endswith('_'+l) and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb'): A,t=T[b]; T[b]=(g@A,g@(t-c_)+c_)
        def leva(l,alvo,eixo):   # pegada da mao l no ponto alvo, com o cabo no eixo
            for _ in range(4): vira(l,eixo); c_=s.pegada(T,l)[0]; h_=osso_dir(T,'hand_'+l); s.ik(T,l,alvo-(c_-h_))
            vira(l,eixo)
        alc=lambda l:.975*sum(np.linalg.norm(J[b+l][1]-J[b+l][0]) for b in('upperarm_','lowerarm_'))
        if acao.split('_')[0] in('Jog','Sprint','Idle','Walk'):
            A,t=T['spine_03']; o=osso_dir(T,'spine_03'); Rt=A@s.m.al['spine_03'].T; at=Rt if acao[0]!='I' else np.eye(3)
            pos,eix=((-.24,-.27,.04),(-.62,.10,.80)) if acao[0]!='I' else ((-.20,-.30,-.16),(-.50,-.16,.86))
            c=o+at@np.array(pos); z=at@np.array(eix); z/=np.linalg.norm(z); leva('r',c,z)
        else: c,z,_,_=s.pegada(T,'r')
        OFF=-.27
        if s.duas:
            a=osso_dir(T,'upperarm_l'); al_=c+z*OFF; v=a-al_; D=np.linalg.norm(v); lim=alc('l')+.06
            if D>lim: c=c+v/D*(D-lim); leva('r',c,z)
            leva('l',c+z*OFF,z)
        c,_,n,y=s.pegada(T,'r'); n=n-z*(n@z); n/=np.linalg.norm(n); s.T=T; s.H=(np.stack([n,np.cross(z,n),z],1),c); return T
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
    for i,(a,f,g) in enumerate((('Idle_Loop',0,-25),('Jog_Fwd_Loop',4,-45),('Jog_Fwd_Loop',16,0),('Jog_Fwd_Loop',10,135),('Sword_Attack',8,-35),('Sword_Attack',13,-35),('Sword_Attack',18,-35),('Sword_Regular_A',8,30))):
        he_.quadro(a,f); he_.aplica(PE); R.rotation_euler=(0,0,math.radians(g)); q=foto(sc,'/tmp/p.png'); I.paste(q,((i%4)*px,i//4*px),q)
    I.save('/tmp/v.png')
