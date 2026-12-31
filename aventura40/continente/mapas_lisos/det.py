"""Texturas de detalhe do chão (cinza, repetem a cada 410 un): R=capim G=terra B=neve | R=laje G=areia B=rocha -> n3_det.webp, n3_det2.webp"""
import numpy as np,math,sys; src=open('/home/claude/mundo_lp/chao.py').read(); exec(src[:src.index("\ng=facetas(")].replace("def salva","def salva_"))
g_=lambda a,k=1:(lambda m:128*(1+(m/m.mean()-1)*k))(a.mean(-1).astype(np.float32))
B=lambda s,am=.05,f=4:base((128,128,128),s,am,f)
gr=desenha(facetas(B(1,.045),1),tufos([(108,108,108),(142,142,142),(156,156,156)],2,5600,17,5))
te=desenha(facetas(B(5,.06,5),5,60,.05),pedrinhas([(112,)*3,(140,)*3,(152,)*3,(100,)*3],6,1500,3,15))
ne=facetas(B(9,.035,3),9,34,.045); R=np.random.RandomState(4)
def onda(pol):   # dobras macias de neve
    for _ in range(420):
        x,y,L,h=R.rand()*N,R.rand()*N,40+90*R.rand(),3+4*R.rand(); t=np.linspace(-1,1,9); c=(148,)*3 if R.rand()<.6 else (112,)*3; pol([(x+k*L,y-h*(1-k*k)*1.6) for k in t]+[(x+k*L,y-h*(1-k*k)*.5) for k in t[::-1]],c)
ne=desenha(ne,onda)
def laje():
    H=np.zeros((N,N),np.float32)+70; im=Image.fromarray(H); d=ImageDraw.Draw(im); Q=np.random.RandomState(3); f=N//16
    for j in range(16):
        x=-(Q.rand()*f if j%2 else 0); 
        while x<N:
            w=f*(1.0+1.3*Q.rand()); v=118+22*Q.rand(); e=5
            for ox in(0,N,-N):
                a=[(x+e+ox+4,j*f+e),(x+w-e+ox-4,j*f+e),(x+w-e+ox,j*f+e+4),(x+w-e+ox,(j+1)*f-e-4),(x+w-e+ox-4,(j+1)*f-e),(x+e+ox+4,(j+1)*f-e),(x+e+ox,(j+1)*f-e-4),(x+e+ox,j*f+e+4)]; d.polygon(a,fill=v*.88); d.polygon([(p-(1 if p>x+w/2+ox else -1)*0,q-5 if q>(j+.5)*f else q) for p,q in a],fill=v); d.line([a[0],a[1]],fill=v*1.12,width=4)
            x+=w
    return np.array(im)[...,None]*np.ones(3)*(1+.05*fb(12,6)[...,None])
ar=facetas(B(13,.03,3),13,40,.03)
def rip(pol):
    Q=np.random.RandomState(6)
    for _ in range(700):
        x,y,L=Q.rand()*N,Q.rand()*N,30+70*Q.rand(); t=np.linspace(-1,1,9); w=6*Q.rand(); p=lambda k:(x+k*L,y+7*math.sin(k*3+w)); c=(143,)*3 if Q.rand()<.55 else (115,)*3; pol([p(k) for k in t]+[(p(k)[0],p(k)[1]+4.5*(1-k*k)) for k in t[::-1]],c)
ar=desenha(ar,rip); ro=facetas(facetas(B(15,.06,4),15,30,.10),16,14,.07); ro=desenha(ro,pedrinhas([(116,)*3,(138,)*3,(150,)*3,(104,)*3],17,520,4,17))
for n,L in(('n3_det',(g_(gr),g_(te,1.0),g_(ne))),('n3_det2',(g_(laje()),g_(ar),g_(ro)))): Image.fromarray(np.dstack(L).clip(0,255).astype(np.uint8)).resize((1024,1024),1).save(f'/home/claude/mundo40/{n}.webp',quality=88,method=6); print(n)
