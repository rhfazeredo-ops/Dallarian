# ladrilhos do chao (repetem sem emenda, 1024 px = 410 un): relva, relva escura de mata, terra, pedra
import numpy as np, math; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as G, map_coordinates as MC
N=2048
def fb(s,f=4,o=5):
    a=np.zeros((N,N),np.float32); R=np.random.RandomState(s)
    for k in range(o): n=f*2**k; r=R.rand(n,n); y,x=np.mgrid[0:N,0:N]/N*n; a+=MC(r,[y,x],order=1 if k>2 else 3,mode='grid-wrap').astype(np.float32)*.55**k
    return (a-a.mean())/a.std()
def base(cor,s,am=.05,f=4): return np.array(cor,np.float32)*(1+am*fb(s,f)[...,None])
def desenha(a,fn): im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); fn(lambda P,c:[d.polygon([(x+i*N,y+j*N) for x,y in P],fill=tuple(int(max(0,min(255,v))) for v in c)) for i in(-1,0,1) for j in(-1,0,1) if any(-60<x+i*N<N+60 and -60<y+j*N<N+60 for x,y in P)]); return np.array(im).astype(np.float32)
def facetas(a,s,q=52,am=.035):   # triangulos largos, quase invisiveis: casa o chao com o low poly
    R=np.random.RandomState(s); pt=R.rand(q*q,2)*N; from scipy.spatial import Delaunay; P=np.vstack([pt+[i*N,j*N] for i in(-1,0,1) for j in(-1,0,1)]); D=Delaunay(P); im=Image.new('F',(N,N)); d=ImageDraw.Draw(im); nq=len(pt); v={}
    for t in D.simplices:
        c=P[t].mean(0)
        if -80<c[0]<N+80 and -80<c[1]<N+80: k=tuple(sorted(i%nq for i in t)); v.setdefault(k,R.rand()-.5); d.polygon([tuple(p) for p in P[t]],fill=float(v[k]))
    return a*(1+2*am*np.array(im)[...,None])
def tufos(cores,s,n,h,w,f=None):
    R=np.random.RandomState(s); L=[]
    for _ in range(n): L.append((R.rand()*N,R.rand()*N,R.rand(3)))
    L.sort(key=lambda t:t[1]); fbm=fb(s+9,5,3)
    def go(pol):
        for x,y,r in L:
            k=fbm[int(y)%N,int(x)%N]
            if k<-.7+.0*r[0]: continue
            c=np.array(cores[int(r[0]*len(cores))])*(.94+.12*r[1]); 
            for j in(-1,0,1): dx=j*w*1.5+(r[2]-.5)*w; H=h*(.75+.5*r[1])*(1 if j==0 else .72); pol([(x+j*w*.55-w*.5,y),(x+j*w*.55+w*.5,y),(x+j*w*.55+dx,y-H)],c*(1.0 if j<1 else .92))
    return go
def pedrinhas(cores,s,n,r0,r1):
    R=np.random.RandomState(s); L=[(R.rand()*N,R.rand()*N,r0+(r1-r0)*R.rand()**2.4,R.rand(8)) for _ in range(n)]
    def go(pol):
        for x,y,r,q in L:
            P=[(x+math.cos(k*1.047+q[6])*r*(.8+.4*q[k]),y+math.sin(k*1.047+q[6])*r*.72*(.8+.4*q[k])) for k in range(6)]; c=np.array(cores[int(q[7]*len(cores))])
            pol([(a+r*.18,b+r*.28) for a,b in P],np.array(cores[0])*.62); pol(P,c*.9); pol([(x+(a-x)*.62-r*.1,y+(b-y)*.6-r*.14) for a,b in P],c*1.10)
    return go
def salva(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((1024,1024),1).save(f'pagina/{n}.jpg',quality=90); print(n)
g=facetas(base((104,146,66),1,.045),1); g=desenha(g,tufos([(92,134,58),(116,158,70),(128,168,76)],2,5200,17,5)); salva(g,'relva')
m=facetas(base((76,108,58),3,.07),3); m=desenha(m,tufos([(66,98,54),(86,120,60)],4,2600,15,5))
R=np.random.RandomState(8); FO=[(R.rand()*N,R.rand()*N,R.rand(4)) for _ in range(900)]
def fol(pol):
    for x,y,r in FO: t=r[0]*6.28; L=9+7*r[1]; a=np.array([math.cos(t),math.sin(t)*.7])*L; b=np.array([-math.sin(t),math.cos(t)*.7])*L*.42; c=np.array([(150,112,58),(128,96,54),(166,138,66),(112,120,58)][int(r[2]*4)]); pol([(x-a[0],y-a[1]),(x+b[0],y+b[1]),(x+a[0],y+a[1])],c); pol([(x-a[0],y-a[1]),(x-b[0],y-b[1]),(x+a[0],y+a[1])],c*.86)
salva(desenha(m,fol),'mata')
t=facetas(base((158,122,82),5,.06),5,46,.05); t=desenha(t,pedrinhas([(150,118,84),(172,148,116),(140,112,84)],6,900,5,17)); salva(t,'terra')
p=facetas(base((128,126,122),7,.05),7,24,.16); p=desenha(p,pedrinhas([(120,118,114),(142,140,134)],9,420,6,26)); salva(p,'rocha')
