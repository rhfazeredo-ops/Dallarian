"""Paladino da arte do dono (corpo inteiro 3/4) em peças -> folha de pixel art: frente e costas (olhando para a direita; esquerda = espelho)."""
import numpy as np, math, sys
from PIL import Image, ImageDraw
A=Image.open('corpo.png').convert('RGBA'); W0,H0=A.size; an=np.array(A); CW,CH=1920,1600; OX,OY=620,300; F=.1; PX,PY=192,160
def mk(*ps):
    m=Image.new('L',(W0,H0)); d=ImageDraw.Draw(m); [d.polygon(p,fill=255) for p in ps]; return np.array(m)>0
P={}
P['mart']=mk([(526,548),(574,543),(592,703),(608,710),(618,765),(672,762),(724,860),(706,912),(660,935),(600,968),(505,950),(488,800),(553,782),(552,700)],[(530,393),(565,393),(562,440),(535,447)])
P['fpad']=mk([(466,180),(505,190),(534,215),(534,300),(505,300),(482,285),(480,252)])
P['ffor']=mk([(466,358),(505,345),(538,352),(570,450),(580,540),(562,568),(488,560),(488,455),(464,400)])
P['fup']=mk([(478,255),(482,285),(512,295),(515,350),(500,372),(465,385),(460,330)])
P['npad']=mk([(228,140),(292,148),(308,205),(308,280),(280,290),(150,300),(138,220),(165,170)])
P['nfor']=mk([(145,340),(205,335),(262,385),(262,410),(248,450),(286,500),(284,562),(190,572),(174,480),(138,402)])
P['nup']=mk([(160,285),(285,278),(272,345),(258,390),(150,350)])
P['nshin']=mk([(212,662),(245,612),(320,600),(350,650),(346,725),(316,765),(292,870),(308,1015),(182,1015),(182,900),(205,760)])
P['fshin']=mk([(370,692),(430,700),(462,655),(486,620),(500,650),(497,745),(476,775),(480,870),(548,958),(548,992),(375,992),(375,880),(364,760)])
P['ncox']=mk([(245,540),(375,480),(372,640),(335,640),(320,600),(245,645)]); P['fcox']=mk([(455,470),(494,480),(494,625),(462,655),(430,700),(370,695),(372,640),(376,640),(430,690)])
P['capa']=mk([(165,435),(195,565),(250,560),(245,640),(212,662),(205,760),(190,905),(20,905),(20,780)],[(262,328),(296,345),(298,400),(285,450),(250,470),(250,440),(262,400)],[(350,645),(372,600),(372,700),(364,760),(392,905),(280,905),(292,870),(316,765),(346,725)])
us=np.zeros((H0,W0),bool); PC={}
for k in ('mart','ffor','fup','fpad','nfor','nup','npad','nshin','fshin','ncox','fcox','capa'):
    m=P[k]&~us&(an[...,3]>0); us|=m; o=an.copy(); o[~m]=0; PC[k]=o
o=an.copy(); o[us]=0; o[700:]=0; PC['tronco']=o
INK=(10,8,16,255)
def tela(o,s=(OX,OY)): t=Image.new('RGBA',(CW,CH)); t.paste(Image.fromarray(o) if isinstance(o,np.ndarray) else o,s); return t
T={k:tela(v) for k,v in PC.items()}
def pinta(fn): i=Image.new('RGBA',(CW,CH)); d=ImageDraw.Draw(i); fn(d); return i
L=lambda ps:[(x+OX,y+OY) for x,y in ps]
def cabo(d): d.line(L([(546,430),(556,560)]),fill=INK,width=36); d.line(L([(546,430),(556,560)]),fill=(116,58,28,255),width=22)
T['mart'].alpha_composite(pinta(cabo)); T['mart'].alpha_composite(tela(PC['mart']))
def junt(d):   # tampa as juntas (coxa e braço) com a cor da malha
    pass
AZ=[(14,28,92,255),(18,48,150,255),(30,74,206,255)]; OU=[(188,110,18,255),(240,176,40,255),(255,214,92,255)]
def capa_frente(d,b):
    c=L([(250,300),(165,440),(95+b,690),(35+b,845),(120+b,895),(385,900),(388,600),(330,320)]); d.polygon(c,fill=AZ[0]); d.polygon(L([(40+b,830),(35+b,848),(120+b,895),(385,900),(388,835),(330,815),(300,840),(250,810),(200,838),(140,805),(95+b,800)]),fill=OU[0])
def capa_costas(d,b):
    c=[(250,172),(360,160),(465,190),(492,330),(505,560),(520+b,820),(505+b,884),(430+b,905),(350+b,888),(270+b,912),(190+b,886),(160+b,850),(205,560),(232,330)]; d.line(L(c+[c[0]]),fill=INK,width=16,joint='curve'); d.polygon(L(c),fill=AZ[1])
    d.polygon(L([(300,200),(250,175),(235,330),(205,560),(168+b,820),(215+b,830),(262,560)]),fill=AZ[2]); d.polygon(L([(392,200),(420,200),(430,560),(452+b,850),(395+b,850),(384,560)]),fill=AZ[2])
    for p in ([(310,230),(330,230),(318,560),(300+b,850),(270+b,850),(296,560)],[(455,230),(470,260),(486,560),(505+b,830),(470+b,850),(462,560)]): d.polygon(L(p),fill=AZ[0])
    h=[(164+b,820),(210+b,836),(250+b,812),(300+b,842),(350+b,815),(400+b,842),(450+b,812),(520+b,820),(505+b,884),(430+b,905),(350+b,888),(270+b,912),(190+b,886),(160+b,850)]; d.polygon(L(h),fill=OU[1]); d.line(L(h[:8]),fill=INK,width=7); d.polygon(L([(300+b,842),(350+b,815),(350+b,888),(300+b,902)]),fill=OU[0]); d.polygon(L([(450+b,812),(520+b,820),(505+b,884),(450+b,898)]),fill=OU[0])
    d.polygon(L([(245,150),(355,140),(470,172),(474,200),(355,176),(245,186)]),fill=OU[1]); d.line(L([(245,186),(355,176),(474,200)]),fill=INK,width=8)
    x,y=355,420   # cruz do martelo nas costas
    for p in ([(x-14,y-90),(x+14,y-90),(x+14,y+100),(x-14,y+100)],[(x-70,y-34),(x+70,y-34),(x+70,y-6),(x-70,y-6)]): d.polygon(L(p),fill=OU[1])
    for q in ((x,y-112),(x,y+122)): d.polygon(L([(q[0]-26,q[1]+(24 if q[1]<y else -24)),(q[0]+26,q[1]+(24 if q[1]<y else -24)),q]),fill=OU[2])
CB=[(150,88,22,255),(222,150,36,255),(250,200,72,255),(255,228,120,255)]
def cabelo_costas(d,b):
    c=[(262,70),(300,22),(372,8),(410,38),(424,90),(420,150),(436,200),(408,206),(396,236),(368,214),(345,244),(322,216),(296,232),(284,200),(250,206),(262,160),(238,140),(256,112)]; d.line(L(c+[c[0]]),fill=INK,width=18,joint='curve'); d.polygon(L(c),fill=CB[2])
    d.polygon(L([(300,30),(372,16),(400,46),(360,60),(310,64),(275,90)]),fill=CB[3])
    for p in ([(330,60),(345,60),(330,150),(322,212),(304,220),(312,140)],[(376,60),(390,66),(388,150),(398,226),(376,212),(368,140)],[(286,90),(298,86),(286,150),(270,196),(258,200),(272,150)],[(408,80),(420,100),(416,160),(428,196),(412,200),(402,150)]): d.polygon(L(p),fill=CB[1])
    for p in ([(338,70),(334,150),(322,212)],[(384,72),(382,150),(394,224)]): d.line(L(p),fill=CB[0],width=7)
def rot(im,ang,c,to=None):   # ang em graus, horário na tela
    c=(c[0]+OX,c[1]+OY); to=c if to is None else (to[0]+OX,to[1]+OY); t=math.radians(ang); co,si=math.cos(t),math.sin(t); return im.transform(im.size,Image.AFFINE,(co,si,c[0]-co*to[0]-si*to[1],-si,co,c[1]+si*to[0]-co*to[1]),Image.NEAREST)
def gira(p,ang,c): t=math.radians(ang); x,y=p[0]-c[0],p[1]-c[1]; return (c[0]+x*math.cos(t)-y*math.sin(t),c[1]+x*math.sin(t)+y*math.cos(t))
def ik(S,E0,H0_,alvo,lado):
    l1=math.dist(S,E0); l2=math.dist(E0,H0_); dx,dy=alvo[0]-S[0],alvo[1]-S[1]; D=min(math.hypot(dx,dy),(l1+l2)*1.0-.5); D=max(D,abs(l1-l2)+5); b=math.atan2(dy,dx); a=math.acos(max(-1,min(1,(l1*l1+D*D-l2*l2)/(2*l1*D))))*lado; E=(S[0]+l1*math.cos(b+a),S[1]+l1*math.sin(b+a)); H=(S[0]+D*math.cos(b),S[1]+D*math.sin(b)); g=lambda p,q:math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); return g(S,E)-g(S,E0),E,g(E,H)-g(E0,H0_),H
SF,EF,MF=(478,245),(498,372),(535,515); SN,EN,MN=(232,235),(205,352),(232,520)
def quadro(costas=False,pn=0,pf=0,kn=0,kf=0,ombro=0,lean=0,desce=0,bal=0,alvo=None,am=0,duas=False,frente=True,rastro=None):
    X=Image.new('RGBA',(CW,CH)); hip=(350,520); co=lambda im:X.alpha_composite(im)
    def corpo(im,dx=0): 
        r=rot(im,lean,hip) if lean else im; s=Image.new('RGBA',(CW,CH)); s.paste(r,(dx,desce)); X.alpha_composite(s)
    if not costas: corpo(pinta(lambda d:capa_frente(d,bal))); s=T['capa']; corpo(rot(s,-bal*.05,(250,330)))
    # pernas: coxa gira no quadril; canela acompanha e dobra no joelho
    for cx,sh,h,k,p,q in (('fcox','fshin',(435,520),(428,690),pf,kf),('ncox','nshin',(312,520),(285,650),pn,kn)):
        k2=gira(k,p,h); c=rot(T[cx],p,h); s=rot(rot(T[sh],p,h),q,k2); z=Image.new('RGBA',(CW,CH)); j=ImageDraw.Draw(z); a,b=L([h,k2]); j.line([a,b],fill=INK,width=112); j.line([a,b],fill=(74,70,92,255),width=96); y=Image.new('RGBA',(CW,CH)); [y.alpha_composite(v) for v in (z,c,s)]; w=Image.new('RGBA',(CW,CH)); w.paste(y,(0,round(desce*.5))); co(w)
    al=alvo or gira(MF,ombro,SF); a1,e1,a2,h1=ik(SF,EF,MF,al,1 if alvo is None else -1 if al[1]<330 else 1)
    fr=[rot(T['fup'],a1,SF),rot(T['ffor'],a2,EF,e1),rot(T['fpad'],a1*.45,SF)]; mt=rot(T['mart'],am,MF,h1); t=math.radians(79+am)
    if duas: g=(h1[0]+math.cos(t)*70,h1[1]+math.sin(t)*70); b1,e2,b2,h2=ik(SN,EN,MN,g,-1 if g[1]<300 else 1)
    else: b1,e2,b2,h2=ik(SN,EN,MN,gira(MN,-ombro,SN),1)
    pe=[rot(T['nup'],b1,SN),rot(T['nfor'],b2,EN,e2),rot(T['npad'],b1*.4,SN)]
    if rastro: corpo(rastro)
    if not frente: corpo(mt)
    if costas:
        for v in ([mt] if frente else [])+fr+pe: corpo(v)
        corpo(T['tronco']); corpo(pinta(lambda d:capa_costas(d,bal))); corpo(fr[2]); corpo(pe[2]); corpo(pinta(lambda d:cabelo_costas(d,0)))
    else:
        corpo(T['tronco'])
        for v in ([mt] if frente else [])+fr+pe: corpo(v)
    return X
def meia_lua(a0,a1,c,r):
    def f(d):
        N=40
        for i in range(N):
            u=i/N; t0,t1=(math.radians(a0+(a1-a0)*(i+k)/N) for k in (0,1.1)); w=190*u; col=(255,250,222,255) if u>.55 else (255,206,86,255); d.polygon(L([(c[0]+math.cos(t)*q,c[1]+math.sin(t)*q) for t,q in ((t0,r),(t1,r),(t1,r-w),(t0,r-w))]),fill=col)
    return pinta(f)
def folha(costas):
    Q=[]
    for i in range(4): s=math.sin(i*math.pi/2); Q.append(quadro(costas,ombro=1.5*s,desce=round(5+5*s),bal=6*s,am=0))
    for i in range(8):
        f=i*math.pi/4; s=math.sin(f); c=math.cos(f); Q.append(quadro(costas,pn=-19*s,pf=17*s,kn=max(0,c)*26+4,kf=max(0,-c)*26+4,ombro=-8*s,lean=3,desce=round(8-10*abs(c)),bal=-26+14*math.sin(2*f),am=-5*s))
    ab=dict(pn=9,pf=-9,kn=3,kf=4,duas=True)
    for k in (dict(alvo=(560,330),am=-125,lean=0,desce=8,bal=0),dict(alvo=(430,150),am=-190,lean=-7,desce=2,frente=False,bal=10),dict(alvo=(395,120),am=-222,lean=-10,desce=0,frente=False,bal=16),dict(alvo=(395,115),am=-226,lean=-11,desce=0,frente=False,bal=18),
              dict(alvo=(640,240),am=-95,lean=8,desce=14,bal=-30,rastro=meia_lua(-150,-12,(430,300),640)),dict(alvo=(640,430),am=-30,lean=14,desce=34,bal=-46,rastro=meia_lua(-70,42,(430,330),650)),dict(alvo=(636,440),am=-28,lean=13,desce=36,bal=-40),dict(alvo=(590,470),am=-12,lean=6,desce=18,bal=-14)): Q.append(quadro(costas,**{**ab,**k}))
    return Q
def reduz(im):
    a=np.array(im).astype(float); k=int(1/F); b=a.reshape(PY,k,PX,k,4).transpose(0,2,1,3,4).reshape(PY,PX,k*k,4); al=b[...,3:]/255; s=al.sum(2); return np.dstack([(b[...,:3]*al).sum(2)/np.maximum(s,1e-3),np.where(s[...,0]>k*k*.5,255,0)]).clip(0,255).astype(np.uint8)
def tira_pontos(a):
    from scipy import ndimage as N
    m=a[...,3]>0; l,n=N.label(m,np.ones((3,3))); z=N.sum(m,l,range(1,n+1)); a[~np.isin(l,1+np.nonzero(z>25)[0])]=0; return a
if __name__=='__main__':
    from cena3d import paleta
    R=[tira_pontos(reduz(q)) for c in (False,True) for q in folha(c)]; R=paleta(R,64); W=Image.new('RGBA',(PX*10,PY*4))
    for i,c in enumerate(R): W.paste(Image.fromarray(c),(i%10*PX,i//10*PY))
    W.save('heroi.png'); Z=Image.new('RGBA',W.size,(96,132,72,255)); Z.alpha_composite(W); Z.save('/tmp/h40.png'); print(W.size)
