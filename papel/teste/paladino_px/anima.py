import numpy as np,math
from PIL import Image
C={'#':'241612','1':'7a4a12','2':'b8781e','3':'e8b23a','4':'ffe27a','p':'3e3e52','q':'6e7088','r':'a3a7ba','s':'dfe2ec','k':'3a2014','l':'6a3c22','m':'94603a'}
def img(rows):
    h=len(rows);w=max(len(r) for r in rows);a=np.zeros((h,w,4),np.uint8)
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch in ' .':continue
            v=C[ch];a[y,x]=[int(v[0:2],16),int(v[2:4],16),int(v[4:6],16),255]
    return a
MART=img([" ######### ",
          "#qrrs3srrq#",
          "#qrrs3srrq#",
          "#q3333333q#",
          "#qrrs3srrq#",
          "#pqrs3srqp#",
          "#ppqq2qqpp#",
          " ######### ",
          "    #22#   ",
          "    #ml#   ",
          "    #ml#   ",
          "    #lk#   ",
          "    #ml#   ",
          "    #ml#   ",
          "    #33#   ",
          "    #ml#   ",
          "    #lk#   ",
          "    #ml#   ",
          "    #ml#   ",
          "    #lk#   ",
          "    #33#   ",
          "    #11#   ",
          "     ##    "])
GRIP=(5.5,17)  # onde a mão segura (x,y) no martelo
def poe(dst,src,ox,oy):
    h,w=src.shape[:2]
    for y in range(h):
        for x in range(w):
            if src[y,x,3]==0:continue
            X,Y=ox+x,oy+y
            if 0<=X<dst.shape[1] and 0<=Y<dst.shape[0]:dst[Y,X]=src[y,x]
def martelo(dst,tx,ty,ang):
    """desenha o martelo girado ang graus (horário, 0 = cabeça para cima) com a pegada em (tx,ty)"""
    h,w=MART.shape[:2];t=math.radians(ang);c,s=math.cos(t),math.sin(t)
    for Y in range(dst.shape[0]):
        for X in range(dst.shape[1]):
            dx,dy=X-tx,Y-ty
            # rotação inversa
            x=c*dx+s*dy+GRIP[0];y=-s*dx+c*dy+GRIP[1]
            xi,yi=int(math.floor(x+.5)),int(math.floor(y+.5))
            if 0<=xi<w and 0<=yi<h and MART[yi,xi,3]:dst[Y,X]=MART[yi,xi]
def escurece(a):
    b=a.copy();m=b[...,3]>0;b[...,:3][m]=(b[...,:3][m]*.62).astype(np.uint8);return b
VIS=[np.asarray(Image.open(f'q{i}.png').convert('RGBA')) for i in (0,3,1,2)]  # frente, esquerda, direita, costas
CW,CH,BASE=72,84,80
def tela():return np.zeros((CH,CW,4),np.uint8)
def origem(v):h,w=v.shape[:2];return CW//2-w//2,BASE-h+1
# mãos (x,y no sprite da vista)
MAO={0:(4,34),1:(8,34),2:(12,34),3:(28,34)}
def partes(f):
    v=VIS[f];h,w=v.shape[:2];corpo=v.copy();pe=[]
    if f in (0,3):
        y0=55;c=w//2
        for lado in (0,1):
            p=np.zeros_like(v);sl=slice(0,c) if lado==0 else slice(c,w)
            p[y0:,sl]=v[y0:,sl];corpo[y0:,sl]=0;pe.append(p)
    else:
        y0=47;xs=slice(7,w) if f==2 else slice(0,w-7)
        p=np.zeros_like(v);p[y0:,xs]=v[y0:,xs];corpo[y0:,xs]=0;pe=[p]
    return corpo,pe
def cisalha(p,k,y0):
    q=np.zeros_like(p);h=p.shape[0]
    for y in range(h):
        d=int(round(k*max(0,y-y0)/max(1,h-1-y0)))
        if d>0:q[y,d:]=p[y,:-d]
        elif d<0:q[y,:d]=p[y,-d:]
        else:q[y]=p[y]
    return q
def quadro(f,passo=None,golpe=None):
    T=tela();v=VIS[f];ox,oy=origem(v);corpo,pe=partes(f);bob=0;mx,my=MAO[f]
    frente=1 if f==2 else -1
    if passo is not None: bob=-1 if passo in (1,3) else 0
    if golpe==1: bob=1
    # martelo atrás do corpo?
    atras=False;ang=None;hx,hy=ox+mx,oy+my+bob
    if golpe is None:
        ang=180;atras=f==3
        if f in (1,2):ang=180+frente*-15
    else:
        if f==0:ang,atras,hx,hy=[(-20,True,ox+mx+2,oy+my-14),(175,False,CW//2-2,oy+my+8),(150,False,ox+mx,oy+my)][golpe]
        if f==3:ang,atras,hx,hy=[(25,True,ox+w2(f)-6,oy+16),(0,True,CW//2,oy+4),(160,True,ox+w2(f)-5,oy+my)][golpe]
        if f in(1,2):
            a0,a1,a2=-40,125,70
            ang=[a0*frente*-1 if False else (-a0 if f==2 else a0),(a1 if f==2 else -a1),(a2 if f==2 else -a2)][golpe]
            atras=golpe==0;hx=ox+mx+(1 if golpe else -2)*(1 if f==2 else -1);hy=oy+my-(6 if golpe==0 else 0)
    if atras and ang is not None:martelo(T,hx,hy,ang)
    # pernas
    if f in (0,3):
        for i,p in enumerate(pe):
            dy=-2 if (passo==0 and i==0) or (passo==2 and i==1) else 0
            poe(T,p,ox,oy+dy)
    else:
        p=pe[0];k=0 if passo is None or passo in (1,3) else (3 if passo==0 else -3)
        if f==1:k=-k
        tras=escurece(cisalha(p,-k,47));poe(T,tras,ox,oy+(-1 if passo==3 else 0))
        poe(T,cisalha(p,k,47),ox,oy+(-1 if passo==1 else 0))
    poe(T,corpo,ox,oy+bob)
    if not atras and ang is not None:martelo(T,hx,hy,ang)
    return T
def w2(f):return VIS[f].shape[1]
AND=[quadro(f,passo=i) for f in range(4) for i in range(4)]
ATK=[quadro(f,golpe=i) for f in range(4) for i in range(3)]
np.save('and.npy',np.array(AND));np.save('atk.npy',np.array(ATK))
def folha(L,cols,nome):
    rows=(len(L)+cols-1)//cols;S=Image.new('RGBA',(cols*CW,rows*CH),(70,48,32,255))
    for i,a in enumerate(L):S.alpha_composite(Image.fromarray(a),((i%cols)*CW,(i//cols)*CH))
    S.resize((S.width*3,S.height*3),Image.NEAREST).save(nome)
folha(AND,4,'f_and.png');folha(ATK,3,'f_atk.png')
