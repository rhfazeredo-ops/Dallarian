# pintura a mao, em codigo: base chapada + luz de cima + pinceladas + bordas gastas. Cada celula do atlas tem 512 px.
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as G, zoom
T=512; rng=np.random.RandomState(3)
def pinc(w=T,h=T,sx=26,sy=5,a=1.):   # pinceladas largas e tortas
    r=0
    for k,p in((1,.6),(.45,.4)):
        n=G(rng.randn(h,w),(max(sy*k,1),max(sx*k,1)),mode='wrap'); r=r+p*n/n.std()
    return np.round(r*2.2)/2.2*a
def base(cor,w=T,h=T,cima=.20,baixo=.34,br=.055,sx=26,sy=5):
    v=np.linspace(0,1,h)[:,None]; l=1+cima*(1-v)**1.6-baixo*v**1.8+br*pinc(w,h,sx,sy); c=np.array(cor,float)/255
    return tom(np.ones((h,w,3))*c,l)
def tom(c,l):   # claro puxa para o quente, escuro para o azul-violeta
    if np.ndim(l)==2: l=l[...,None]
    q=np.clip(l,.05,2); e=c*q; s=np.clip(1-q,0,1); e=e*(1-s*V3(.10,.06,-.22)); k=np.clip(q-1,0,1); return np.clip(e+k*V3(.05,.035,.0)*c.max(-1,keepdims=True),0,1)
V3=lambda *a:np.array(a,float)
def mk(f,w=T,h=T,b=0):   # mascara desenhada com PIL em 3x
    im=Image.new('L',(w*3,h*3),0); d=ImageDraw.Draw(im); f(d,3); im=im.resize((w,h),Image.LANCZOS); a=np.asarray(im)/255.; return G(a,b) if b else a
def mist(a,b,m): return a*(1-m[...,None])+b*m[...,None]
def linha(pts,l): return lambda d,k:d.line([(x*k,y*k) for x,y in pts],fill=255,width=int(l*k),joint='curve')
def poli(pts): return lambda d,k:d.polygon([(x*k,y*k) for x,y in pts],fill=255)
def relevo(c,m,cl=.5,es=.5,s=2):   # contorno pintado: luz em cima, sombra embaixo da mascara
    g=G(m,s); dy=np.roll(g,-s,0)-np.roll(g,s,0); lz=np.clip(dy,0,1)*m; sb=np.clip(-dy,0,1); return tom(c,1+cl*lz*2-es*(np.clip(np.roll(m,int(2.5*s),0)-m,0,1)*.9))
def borda(c,m,cor,l=5,cl=.45):   # faixa clara gasta ao longo da borda de uma mascara
    e=np.clip(m-G(m,l*.55),0,1)*2; e=e*(.75+.35*pinc(m.shape[1],m.shape[0],9,9)); return mist(c,np.ones_like(c)*V3(*cor)/255,np.clip(e*cl,0,1))
def salva(c): return Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8))
def flor(cx,cy,s,ax=1.):   # flor-de-lis
    def f(d,k):
        q=lambda P:d.polygon([((cx+x*s*ax)*k,(cy+y*s)*k) for x,y in P],fill=255); q([(0,-1),(.20,-.62),(.25,-.30),(.13,.06),(.10,.22),(-.10,.22),(-.13,.06),(-.25,-.30),(-.20,-.62)])
        for z in(1,-1):
            q([(z*x,y) for x,y in((.10,.14),(.20,-.16),(.40,-.38),(.62,-.36),(.76,-.16),(.72,.08),(.56,.16),(.46,.05),(.56,.0),(.55,-.13),(.44,-.14),(.33,.02),(.26,.22))]); q([(z*x,y) for x,y in((.05,.36),(.18,.36),(.30,.60),(.44,.62),(.36,.78),(.18,.72))])
        d.rounded_rectangle([(cx-.34*s*ax)*k,(cy+.20*s)*k,(cx+.34*s*ax)*k,(cy+.36*s)*k],radius=.06*s*k,fill=255); q([(-.12,.36),(.12,.36),(.10,.66),(0,.92),(-.10,.66)])
    return f
