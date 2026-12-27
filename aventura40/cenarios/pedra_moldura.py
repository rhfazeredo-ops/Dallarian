# ícones das Pedras de Retorno (uma célula de 144 por pedra, na ordem de PEDRAS): seixo tingido, runa acesa e a moldura dos outros ícones
import numpy as np,math
from PIL import Image,ImageFilter,ImageDraw
D='/home/claude/dallarian/aventura/jogo/img/'; h=Image.open(D+'hab2.png').convert('RGBA'); FR=np.array(h.crop((18*96,0,19*96,96)).resize((144,144),Image.LANCZOS)).astype(float); s=Image.open('/tmp/seixo.png').convert('RGBA'); s=s.crop(s.getbbox()); s=s.resize((118,round(118*s.height/s.width)),Image.LANCZOS); y,x=np.mgrid[0:144,0:144]
T=2*math.pi; C=lambda a,r,cx=0,cy=0:(cx+math.cos(a)*r,cy+math.sin(a)*r)
def casa(d): d.arc([-22,-17,22,27],195,345,fill=1,width=5); d.line([(-10,14),(-10,1),(0,-8),(10,1),(10,14)],fill=1,width=5); d.line([(0,14),(0,6)],fill=1,width=4)
def folha(d): d.polygon([(-20,14),(-14,-8),(4,-18),(20,-17),(18,0),(6,13),(-12,15)],outline=1,width=4); d.line([(-20,17),(12,-10)],fill=1,width=4); d.line([(-4,3),(-4,-8)],fill=1,width=3); d.line([(3,-3),(12,1)],fill=1,width=3)
def sol(d): d.ellipse([-9,-9,9,9],outline=1,width=5); [d.line([C(k*T/8,14),C(k*T/8,21)],fill=1,width=5) for k in range(8)]
def fogo(d): d.polygon([(0,-22),(7,-9),(13,-12),(16,4),(10,16),(-10,16),(-16,3),(-9,-4),(-7,-11)],outline=1,width=5); d.polygon([(0,-1),(5,9),(0,14),(-5,9)],fill=1)
def neve(d):
    for k in range(6):
        a=k*T/6+T/12; d.line([(0,0),C(a,21)],fill=1,width=4)
        for l in(-1,1): d.line([C(a,12),C(a+l*.42,19)],fill=1,width=3)
def lua(d): d.pieslice([-19,-19,19,19],0,360,fill=1); d.ellipse([-8,-20,24,12],fill=0); d.polygon([(10,-9),(12,-3),(18,-2),(13,2),(14,8),(10,4),(5,7),(7,2),(3,-2),(8,-3)],fill=1)
def olho(d): d.polygon([(-22,0),(-9,-11),(9,-11),(22,0),(9,11),(-9,11)],outline=1,width=4); d.ellipse([-6,-8,6,8],fill=1); d.line([(0,-6),(0,6)],fill=0,width=3); [d.line([(k*11,-15),(k*14,-20)],fill=1,width=3) for k in(-1,0,1)]
def raio(d): d.polygon([(5,-22),(-13,3),(-2,3),(-7,21),(14,-6),(3,-6),(10,-22)],fill=1)
def ampu(d): d.line([(-14,-19),(14,-19)],fill=1,width=5); d.line([(-14,19),(14,19)],fill=1,width=5); d.polygon([(-10,-16),(10,-16),(2,0),(10,16),(-10,16),(-2,0)],outline=1,width=4); d.polygon([(0,6),(7,15),(-7,15)],fill=1)
def flor(d): [d.ellipse([C(k*T/5-T/4,11)[0]-8,C(k*T/5-T/4,11)[1]-8,C(k*T/5-T/4,11)[0]+8,C(k*T/5-T/4,11)[1]+8],outline=1,width=4) for k in range(5)]; d.ellipse([-5,-5,5,5],fill=1)
def estr(d): P=[C(k*T/8-T/4,21 if k%2==0 else 6) for k in range(8)]; d.polygon(P,fill=1); [d.ellipse([a-2,b-2,a+2,b+2],fill=1) for a,b in((-15,-13),(16,-14),(-16,13),(14,15))]
L=[(casa,None,(110,226,255),(40,130,170)),(folha,(.72,.95,.66),(150,255,140),(40,140,60)),(sol,(1.12,1.0,.68),(255,232,130),(190,130,40)),(fogo,(.62,.42,.42),(255,140,50),(190,50,20)),(neve,(.86,1.06,1.2),(225,248,255),(70,140,200)),(lua,(.72,.7,1.05),(222,214,255),(90,80,190)),(olho,(.36,.26,.5),(190,100,255),(100,30,170)),(raio,(.62,.6,.5),(255,236,90),(180,140,20)),(ampu,(1.12,.92,.64),(255,240,190),(170,110,50)),(flor,(1.1,.8,.96),(255,235,246),(190,70,130)),(estr,(.3,.36,.72),(200,220,255),(40,70,190))]
W=Image.new('RGBA',(144*len(L),144))
for i,(gl,ti,cr,fu) in enumerate(L):
    f=FR.copy(); k=np.clip(1-np.hypot(x-71.5,y-74)/74,0,1)[...,None]**1.3; m=(x>7)&(x<136)&(y>7)&(y<136); bg=np.array([4,14,40])+(np.array(fu)-[4,14,40])*k*.8; f[m,:3]=bg[m]; f[m,3]=255; c=Image.fromarray(f.astype('uint8'))
    q=np.array(s).astype(float); q[...,:3]=(q[...,:3]*np.array(ti or (.66,.7,.84))*(.86 if ti else 1)).clip(0,255); P=((144-s.width)//2,(144-s.height)//2+3); c.alpha_composite(Image.fromarray(q.astype('uint8')),P)
    g=Image.new('L',(72,72)); 
    class O:   # desenha em 72x72 (pixel grosso de 2), com a origem no centro da pedra
        def __init__(s,d): s.d=d
        def __getattr__(s,n):
            fn=getattr(s.d,n)
            def z(p,*a,**k):
                p=[(36+u/2*1.12,36.5+v/2*1.12) for u,v in p] if isinstance(p[0],tuple) else [36+p[0]/2*1.12,36.5+p[1]/2*1.12,36+p[2]/2*1.12,36.5+p[3]/2*1.12]
                if 'width' in k: k['width']=max(2,round(k['width']*.62))
                for w in('fill','outline'):
                    if k.get(w) is not None: k[w]=255*k[w]
                return fn(p,*a,**k)
            return z
    gl(O(ImageDraw.Draw(g))); g=g.point(lambda v:255*(v>110)).resize((144,144),0); G=np.array(g)>0
    z=np.zeros((144,144,4)); z[G]=(*cr,255); z=Image.fromarray(z.astype('uint8')); c.alpha_composite(z.filter(ImageFilter.GaussianBlur(6))); sb=np.zeros((144,144,4)); sb[np.roll(G,(2,2),(0,1))]=(10,8,24,150); c.alpha_composite(Image.fromarray(sb.astype('uint8'))); c.alpha_composite(z)
    hl=np.zeros((144,144,4)); er=G&np.roll(G,2,0)&np.roll(G,-2,0)&np.roll(G,2,1)&np.roll(G,-2,1); hl[er]=(255,255,255,190); c.alpha_composite(Image.fromarray(hl.astype('uint8'))); W.paste(c,(144*i,0))
W.save(D+'pedras.png'); V=Image.new('RGB',(144*6,288)); [V.paste(W.crop((144*i,0,144*i+144,144)).convert('RGB'),(i%6*144,i//6*144)) for i in range(len(L))]; V.save('/tmp/z.png')
