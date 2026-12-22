"""Dallarian 2D a partir do cavaleiro CC0 da skill nb3-pixel-character-craft (heroic_128, andar SE, 8 quadros)."""
import numpy as np, math
from PIL import Image
from scipy import ndimage as N
SK='/home/claude/dallarian/.claude/skills/nb3-pixel-character-craft/samples/matrix/west_fantasy_heroic_128_walk_SE_8f.png'
C=176; INK=np.array((28,22,44))
AZUL=[(16,28,82),(26,52,138),(38,82,196),(74,130,240),(140,186,255)]; ACO=[(52,58,88),(92,102,140),(140,152,190),(190,202,228),(238,244,255)]; OURO=[(110,62,26),(176,110,34),(232,166,48),(255,212,92),(255,242,170)]; CAB=[(120,70,44),(178,112,62),(222,160,86),(243,196,120),(254,226,160)]; COURO=[(48,28,26),(84,50,36),(122,74,48),(158,102,66),(190,132,90)]
def rampa(R,v): return np.array(R)[np.clip((v*5).astype(int),0,4)]
def epx(a):   # amplia 2x sem borrar
    P=np.pad(a,((1,1),(1,1),(0,0)),'edge'); A,B,Cc,D=P[:-2,1:-1],P[1:-1,2:],P[1:-1,:-2],P[2:,1:-1]; e=lambda x,y:(x==y).all(-1)[...,None]; o=np.zeros((a.shape[0]*2,a.shape[1]*2,4),a.dtype)
    o[::2,::2]=np.where(e(Cc,A)&~e(Cc,D)&~e(A,B),A,a); o[::2,1::2]=np.where(e(A,B)&~e(A,Cc)&~e(B,D),B,a); o[1::2,::2]=np.where(e(D,Cc)&~e(D,B)&~e(Cc,A),Cc,a); o[1::2,1::2]=np.where(e(B,D)&~e(B,A)&~e(D,Cc),D,a); return o
def contorna(a):
    m=a[...,3]>0; p=np.pad(m,1); e=~m&(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]); a=a.copy(); a[e]=(*INK,255); return a
def limpa(f):
    f=f.astype(int); m=f[...,3]>127; r,g,b=f[...,0],f[...,1],f[...,2]; yy,xx=np.mgrid[:128,:128]; o=f.copy(); o[...,3]=np.where(m,255,0); lum=(r*.3+g*.59+b*.11)/255; top=np.nonzero(m.any(1))[0][0]; Y=yy-top
    borda=m&~N.binary_erosion(m); ink=borda&((b>g+18)&(lum<.45)); ink|=borda&(Y<24)&(b>g*.95)&(r>g*1.15); verm=m&(r>g*2)&(r>b*1.45)&(r>70)&~ink&(Y>21); marrom=m&(r>g*1.22)&(g>=b*.85)&(lum<.5)&(r>55)&~verm
    bota=marrom&(Y>58); luva=marrom&(Y>38)&(Y<58)&((xx>73)|(xx<54)); capa=verm&(Y>30)
    o[verm,:3]=rampa(AZUL,(r/255*.95-.12)[verm]); o[bota,:3]=rampa(ACO,(lum*2.1)[bota]); o[luva,:3]=rampa(ACO,(lum*2.1)[luva])
    for x in range(128):   # barra dourada na capa
        ys=np.nonzero(capa[:,x])[0]
        if len(ys)>5:
            for y in ys[-3:]: o[y,x,:3]=OURO[3 if y!=ys[-1] else 2]
    cano=bota&(Y<66); o[cano,:3]=rampa(OURO,(lum*2.3)[cano]); o[ink,:3]=INK; return o.astype(np.uint8),top
def alarga(o,top):   # corpo de brutamontes: ombros largos, pernas grossas; cabeça igual
    b=epx(o); out=np.zeros((C,C,4),np.uint8)
    for y in range(C):
        Y=y-(C-128)//2-14; 
        if not 0<=Y<128: continue
        q=Y-top; k=1 if q<21 else 1+.34*min(1,(q-21)/5) if q<40 else 1.34-.16*min(1,(q-40)/14)
        for x in range(C):
            sx=(x-C/2+.5)/k+64
            if 0<=sx<128: out[y,x]=b[Y*2+1,min(255,int(sx*2))]
    m=out[...,3]>0; l,n=N.label(m); s=N.sum(m,l,range(1,n+1)); out[~np.isin(l,1+np.nonzero(s>12)[0])]=0; return out
def martelo(cx,cy,ang,L=62,hw=13,hh=9):   # cx,cy = meio do cabo; ang = direção da cabeça (graus, 0=direita, sentido da tela)
    out=np.zeros((C,C,4),np.uint8); t=math.radians(ang); ux,uy=math.cos(t),math.sin(t); yy,xx=np.mgrid[:C,:C]+0.; dx,dy=xx-cx,yy-cy; u=dx*ux+dy*uy; v=-dx*uy+dy*ux; lz=-ux*.0
    def poe(m,R,s): out[m]=np.dstack([rampa(R,s),np.full(s.shape,255)])[m]
    poe((abs(v)<2)&(u>-L/2)&(u<L/2),COURO,.55-v*.14*np.sign(ux+.01)); poe((abs(v)<3.2)&(abs(u+L/2-2)<2.2),OURO,.62-v*.05); poe((abs(v)<3.4)&(abs(u-L/2+5)<2),OURO,.62+0*v)
    a=u-L/2-hh+3; cab=(abs(a)<hh)&(abs(v)<hw); luz=(dx*uy*0-(dy-uy*(L/2+hh-3)))/22+.55; poe(cab,ACO,np.clip(luz,.25,.85)); poe(cab&(abs(abs(v)-hw+2.5)<2),OURO,np.clip(luz+.1,.4,.85)); poe(cab&(abs(v)<1.7)&(abs(a)<hh-3),OURO,.7+0*v); poe(cab&(abs(a)<1.7)&(abs(v)<6),OURO,.7+0*v)
    b=cab&((abs(a)>hh-1.6)&(abs(abs(v)-hw)>4)); out[b,:3]=np.array(ACO[1]); return contorna(out)
def mechas(top,bal):   # cabelo comprido caindo atrás e do lado
    out=np.zeros((C,C,4),np.uint8); oy=(C-128)//2+14+top; ox=C//2-64
    for k,(x0,y0,x1,y1,w) in enumerate(((50,13,46,29,5),(53,15,50,32,5),(57,17,55,31,4))):
        for i in range(60):
            t=i/59; x=ox+x0+(x1-x0)*t+math.sin(t*3)*-1.5+bal*t*t*2; y=oy+y0+(y1-y0)*t; r=w*(1-t**2.2)*.62+.4
            for yy in range(int(y-r),int(y+r)+1):
                for xx in range(int(x-r),int(x+r)+1):
                    if (xx-x)**2+(yy-y)**2<=r*r+.4: out[yy,xx]=(*CAB[max(0,min(4,(3 if xx-x<-r*.15 else 2 if xx-x<r*.5 else 1)-(k==0)+(i%23<4)))],255)
    return contorna(out)
def junta(*L):
    o=np.zeros((C,C,4),np.uint8)
    for a in L: m=a[...,3]>0; o[m]=a[m]
    return o
SRC=np.array(Image.open(SK).convert('RGBA')); BASE=[limpa(SRC[:,i*128:i*128+128]) for i in range(8)]
CORPO=[(alarga(o,t),t) for o,t in BASE]

OY=(C-128)//2+14
def corta(f,top,y0=None,y1=None):
    o=f.copy(); Y=np.arange(128)-top
    if y0 is not None: o[Y<y0]=0
    if y1 is not None: o[Y>=y1]=0
    return o
def tronco():   # tronco sem braços (quadro 0) com as pernas abertas (quadro 4)
    a,t=BASE[0]; b,t2=BASE[4]; a=corta(a,t,None,57); yy,xx=np.mgrid[:128,:128]; Y=yy-t; az=(a[...,2].astype(int)>a[...,0].astype(int)+45)
    a[((xx<55)&(Y>34)&~az)|((xx<50)&(Y>34)&(Y<44))|((xx>72)&(Y>31))]=0; p=corta(b,t2,57); o=junta128(np.roll(p,t-t2,0),a); return alarga(o,t),t
def junta128(*L):
    o=np.zeros((128,128,4),np.uint8)
    for a in L: m=a[...,3]>0; o[m]=a[m]
    return o
def inclina(a,top,k):
    o=np.zeros_like(a)
    for y in range(C):
        q=y-OY-top; d=round(k*max(0,min(1,1-q/60))) if q<60 else 0; o[y]=np.roll(a[y],d,0)
    return o
def braco(p0,p1,longe=False,lado=1):
    out=np.zeros((C,C,4),np.uint8); p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; D=max(1,np.hypot(*d)); L1=L2=max(14.5,D/2+.6); h=math.sqrt(max(0,L1*L1-D*D/4)); n=np.array((-d[1],d[0]))/D*lado; c=(p0+p1)/2+n*h; yy,xx=np.mgrid[:C,:C]+0.
    def cap(a,b,r0,r1,R,s0):
        v=b-a; t=np.clip(((xx-a[0])*v[0]+(yy-a[1])*v[1])/max(1e-3,v@v),0,1); X,Y=xx-a[0]-v[0]*t,yy-a[1]-v[1]*t; r=r0+(r1-r0)*t; m=X*X+Y*Y<=r*r; s=np.clip(s0-(X*.5+Y)/r0*.24-(.18 if longe else 0),0,.99); out[m]=np.dstack([rampa(R,s),np.full(s.shape,255)])[m]; return t,m
    cap(p0,c,4.4,3.9,AZUL,.42); t,m=cap(c,p1,4.4,3.7,ACO,.62); e=m&(t<.2); out[e,:3]=OURO[2]; cap(p1,p1+(.01,0),4,4,ACO,.66); return contorna(out)
def golpe(cor=None,arma=martelo):
    T,top=tronco(); T=T if cor is None else cor(T); cx,cy=C/2,OY+top; F=[]
    P=[(9,50,-62,0),(0,40,-112,-2),(-4,30,-148,-5),(-5,29,-156,-6),(17,34,-28,5),(24,55,34,8),(23,56,36,7),(14,53,-8,3)]
    for i,(hx,hy,an,lean) in enumerate(P):
        L=62 if arma is martelo else 40; t=math.radians(an); u=np.array((math.cos(t),math.sin(t))); H=np.array((cx+hx+lean*.6,cy+hy)); g=arma(*(H+u*(L/2-16)),an); h1,h2=H-u*5,H+u*9; s1,s2=(cx-13+lean*.55,cy+30),(cx+13+lean*.55,cy+29)
        corpo=inclina(T,top,lean); cab=inclina(junta(mechas(top,-lean*.4) if cor is None else corpo*0,recorta_cab(T,top)),top,lean); R=np.zeros((C,C,4),np.uint8)
        if i in (4,5):   # rastro do golpe
            yy,xx=np.mgrid[:C,:C]+0.; q=np.hypot(xx-(cx+6),yy-(cy+36)); th=np.degrees(np.arctan2(yy-(cy+36),xx-(cx+6))); r0=60 if arma is martelo else 44; lo,hi=(-140,-30) if i==4 else (-60,30); m=(th>lo)&(th<hi)&(q<r0+8)&(q>r0-22*(th-lo)/(hi-lo)); f=(th-lo)/(hi-lo); R[m]=np.dstack([np.where(f[...,None]>.55,(255,250,220),(255,206,92)) if cor is None else np.where(f[...,None]>.55,(255,220,230),(220,60,90)),np.where(f>.55,235,150)]).astype(np.uint8)[m]
        F.append(junta(R,braco(s2,h2,True,1),*( (g,corpo,cab) if i in (1,2,3) else (corpo,cab,g) ),braco(s1,h1,False,1)))
    return F
def recorta_cab(T,top): o=T.copy(); o[OY+top+23:]=0; return o
def sombrio(a):   # inimigo: mesma base, armadura escura e capa vermelha
    o=a.copy().astype(int); m=a[...,3]>0; r,g,b=o[...,0],o[...,1],o[...,2]; lum=(r*.3+g*.59+b*.11)/255; az=m&(b>r+45); quente=m&(r>b+30); yy=np.arange(C)[:,None]; top=np.nonzero(m.any(1))[0][0]; cab=(yy-top<23)&m
    o[m&~az&~quente,:3]=(rampa([(20,18,34),(46,42,66),(76,70,100),(116,108,142),(176,166,200)],lum))[m&~az&~quente]; o[az,:3]=rampa([(52,10,26),(98,18,38),(158,30,48),(214,56,60),(250,120,96)],lum*1.5+.05)[az]
    loiro=cab&quente; clara=loiro&(r>235)&(b>130)&(yy-top>10); o[loiro&~clara,:3]=rampa([(22,20,36),(38,34,58),(58,52,84),(88,80,118),(130,120,164)],lum)[loiro&~clara]; o[clara,:3]=rampa([(60,72,70),(90,108,100),(122,146,130),(150,176,154),(176,200,176)],lum)[clara]; return np.where(m[...,None],o,0).clip(0,255).astype(np.uint8)
def espada(cx,cy,ang,L=40):
    out=np.zeros((C,C,4),np.uint8); t=math.radians(ang); ux,uy=math.cos(t),math.sin(t); yy,xx=np.mgrid[:C,:C]+0.; u=(xx-cx)*ux+(yy-cy)*uy+L/2; v=-(xx-cx)*uy+(yy-cy)*ux; S=[(20,18,34),(70,64,90),(120,114,146),(190,184,214),(240,236,250)]
    for m,R,s in (((abs(v)<2)&(u>0)&(u<12),COURO,.45+0*v),((abs(v)<7)&(abs(u-13)<1.8),S,.4+0*v),((abs(v)<np.minimum(3.4,(L+12-u)*.6))&(u>14)&(u<L+12),S,np.where(v<0,.75,.5))): out[m]=np.dstack([rampa(R,s),np.full(s.shape,255)])[m]
    return contorna(out)
if __name__=='__main__':
    def monta(c,t,f): return junta(martelo(C/2-3,OY+t+38,-128),c,mechas(t,math.sin(f)),recorta_cab(c,t))
    walk=[monta(c,t,i*math.pi/4) for i,(c,t) in enumerate(CORPO)]; c,t=CORPO[3]; idle=[]
    for i in range(4):
        q=c.copy(); d=[0,1,1,0][i]
        if d: cut=OY+t+58; q[1:cut+1]=c[:cut]; q[0]=0
        idle.append(monta(q,t+d,i*1.5))
    H=idle+walk+golpe(); E=[junta(espada(C/2-2,OY+t+40,-125),sombrio(c)) for c,t in CORPO]+golpe(sombrio,espada)
    def pal(L,n):
        px=np.concatenate([f[f[...,3]==255][:,:3] for f in L]); P=Image.fromarray(px[None]).quantize(n,method=Image.Quantize.MEDIANCUT); return [np.dstack([np.array(Image.fromarray(f[...,:3]).quantize(palette=P,dither=0).convert('RGB')),f[...,3]]) for f in L]
    for nome,L in (('heroi',H),('sombrio',E)):
        L=pal(L,64); W=Image.new('RGBA',(8*C,-(-len(L)//8)*C)); [W.paste(Image.fromarray(f),(i%8*C,i//8*C)) for i,f in enumerate(L)]; W.save(nome+'.png')
        Z=Image.new('RGBA',W.size,(104,142,74,255)); Z.alpha_composite(W); Z.save(f'/tmp/f_{nome}.png')
