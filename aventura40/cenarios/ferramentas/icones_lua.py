"""Ícones da Sylveth (img/hab_gelo.png, 7) e do Fenric (img/hab_feral.png, 13): pintados aqui ou tirados da tira 'tal' com outra cor, na mesma moldura."""
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,colorsys,math,random
J='/home/claude/dallarian/aventura/jogo/img/'; TAL=Image.open(J+'tal.png').convert('RGBA'); t=lambda i:TAL.crop((i*96,0,i*96+96,96)); B=9; m=Image.new('L',(96,96),0); ImageDraw.Draw(m).rectangle([B,B,95-B,95-B],fill=255); MOLD=t(13); S=4
R=random.Random(7)
def moldura(f): return Image.composite(f,MOLD,m)
def tinge(i,h,s=1,v=1,faixa=None):   # muda a matiz; faixa = só as matizes dentro dela
    a=np.array(t(i) if isinstance(i,int) else i).astype(float)/255; mx=a[...,:3].max(-1); mn=a[...,:3].min(-1); d=mx-mn; H=np.zeros(mx.shape); r,g,b=a[...,0],a[...,1],a[...,2]; k=d>1e-6
    H=np.where(k&(mx==r),((g-b)/np.maximum(d,1e-6))%6,np.where(k&(mx==g),(b-r)/np.maximum(d,1e-6)+2,(r-g)/np.maximum(d,1e-6)+4))/6; sa=np.where(mx>0,d/np.maximum(mx,1e-6),0)*s; vv=np.clip(mx*v,0,1); q=np.ones(H.shape,bool) if faixa is None else (H>=faixa[0])&(H<=faixa[1])
    HH=np.where(q,h+(H-.77)*.35 if faixa is None else h,H)%1; i6=np.floor(HH*6); f=HH*6-i6; p=vv*(1-sa); qq=vv*(1-f*sa); tt=vv*(1-(1-f)*sa); i6=i6.astype(int)%6
    o=np.stack([np.choose(i6,[vv,qq,p,p,tt,vv]),np.choose(i6,[tt,vv,vv,qq,p,p]),np.choose(i6,[p,p,tt,vv,vv,qq])],-1); a[...,:3]=np.where(q[...,None],o,a[...,:3]); return moldura(Image.fromarray((a*255).astype(np.uint8)))
def fundo(c0,c1):   # brilho no meio
    y,x=np.mgrid[0:96*S,0:96*S]; d=np.clip(np.hypot(x-48*S,y-48*S)/(56*S),0,1)[...,None]; return Image.fromarray(np.dstack([(np.array(c1)*(1-d)+np.array(c0)*d),np.full(d.shape,255)]).astype(np.uint8))
def pronto(f): return moldura(f.resize((96,96),Image.LANCZOS))
def pol(d,P,cor,li=(16,28,70),w=2): P=[(x*S,y*S) for x,y in P]; d.polygon(P,fill=cor); d.line(P+[P[0],P[1]],fill=li,width=w*S,joint='curve')
def cristal(d,x,y,h,w,inc=0,C=((70,150,232),(140,206,252),(226,246,255))):
    tx=x+inc*h; pol(d,[(x-w,y),(x-w*.8+inc*h*.5,y-h*.55),(tx,y-h),(x+w*.8+inc*h*.5,y-h*.5),(x+w,y)],C[1]); d.polygon([(p[0]*S,p[1]*S) for p in((x-w*.9,y),(x-w*.7+inc*h*.5,y-h*.54),(tx,y-h*.97),(x-w*.1+inc*h*.4,y-h*.4),(x-w*.1,y))],fill=C[2]); d.polygon([(p[0]*S,p[1]*S) for p in((x+w*.35,y),(x+w*.3+inc*h*.45,y-h*.45),(tx,y-h*.97),(x+w*.72+inc*h*.5,y-h*.5),(x+w*.92,y))],fill=C[0])
def floco(d,x,y,r,c=(236,250,255),w=3):
    for k in range(6):
        a=k*math.pi/3+.26; e=(x+r*math.cos(a),y+r*math.sin(a)); d.line([x*S,y*S,e[0]*S,e[1]*S],fill=c,width=w*S)
        for u in(.5,.78):
            for s in(-1,1): b=a+s*.9; p=(x+r*u*math.cos(a),y+r*u*math.sin(a)); d.line([p[0]*S,p[1]*S,(p[0]+r*.26*math.cos(b))*S,(p[1]+r*.26*math.sin(b))*S],fill=c,width=w*S)
G=[]
G.append(tinge(82,.56,1.0,1.08))
f=fundo((8,20,60),(60,130,220)); d=ImageDraw.Draw(f); [d.ellipse([(48-r)*S,(60-r*.5)*S,(48+r)*S,(60+r*.5)*S],outline=c,width=3*S) for r,c in((40,(120,200,250)),(28,(200,238,255)))]
[cristal(d,48+math.cos(a)*32,62+math.sin(a)*15,24+6*math.sin(a),6,math.cos(a)*.35) for a in sorted([k*math.tau/9+.2 for k in range(9)],key=math.sin)]; floco(d,48,42,17); G.append(pronto(f))
f=fundo((8,20,60),(80,150,230)); d=ImageDraw.Draw(f); cristal(d,28,84,54,13,-.08); cristal(d,69,84,50,13,.08); cristal(d,48,88,76,20); d.ellipse([41*S,44*S,55*S,58*S],fill=(255,255,255,255)); d.polygon([(48*S,84*S),(38*S,60*S),(58*S,60*S)],fill=(214,238,255)); G.append(pronto(f))
f=fundo((14,24,66),(70,96,160)); d=ImageDraw.Draw(f); [d.ellipse([(x-r)*S,(y-r*.62)*S,(x+r)*S,(y+r*.62)*S],fill=c) for x,y,r,c in((22,24,20,(98,118,176)),(74,24,20,(98,118,176)),(48,20,26,(150,172,220)),(36,28,16,(196,212,242)),(62,28,15,(196,212,242)))]
[cristal(d,x,y,-l,4,.32) if 0 else pol(d,[(x-1,y+4),(x+7,y-5),(x+17,y-28),(x+1,y-9)],(206,240,255),(30,50,110),1) for x,y,l in((22,60,18),(40,72,18),(56,56,18),(70,76,18),(32,86,18),(58,88,18),(78,54,18))]; [d.rectangle([x*S,y*S,(x+3)*S,(y+3)*S],fill=(240,250,255)) for x,y in((18,76),(48,64),(66,66),(44,84),(80,84),(28,48))]; G.append(pronto(f))
f=fundo((8,18,56),(50,110,210)); d=ImageDraw.Draw(f); [d.line([(8+i*7)*S,(92-i*3)*S,(40+i*6)*S,(60-i*4)*S],fill=(110,180,246),width=2*S) for i in range(4)]
pol(d,[(86,10),(70,38),(34,72),(16,82),(24,62),(58,28)],(140,206,252)); d.polygon([(p[0]*S,p[1]*S) for p in((85,12),(58,29),(25,62),(18,80),(48,50))],fill=(232,248,255)); [pol(d,p,(90,170,240)) for p in([(44,40),(34,34),(36,50)],[(60,52),(66,62),(50,60)])]; G.append(pronto(f))
G.append(tinge(55,.69,.8,1.1)); f=t(138); G.append(moldura(f))
W=Image.new('RGBA',(96*7,96)); [W.paste(g_,(i*96,0)) for i,g_ in enumerate(G)]; W.save(J+'hab_gelo.png')
# ---------- Fenric
PAL=((172,108,188),(228,204,234),(66,34,88),(255,206,60))
def fera(tipo):
    f=fundo((30,10,48),(150,96,180)); d=ImageDraw.Draw(f); L=(34,14,46); p,cl,ju,ol=PAL
    lua=lambda x,y,r:(d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=(246,244,255)),d.ellipse([(x-r*.45)*S,(y-r*1.15)*S,(x+r*1.45)*S,(y+r*.75)*S],fill=p))
    if tipo=='tigre':
        [pol(d,[(48+math.cos(a)*24,46+math.sin(a)*24),(48+math.cos(a+.13)*43,46+math.sin(a+.13)*43),(48+math.cos(a+.34)*24,46+math.sin(a+.34)*24)],ju if k%2 else (94,52,122),L,1) for k,a in enumerate(j*math.tau/16 for j in range(16))]
        [pol(d,[(48+s*14,24),(48+s*30,12),(48+s*31,34)],p,L) for s in(-1,1)]; pol(d,[(30,24),(66,24),(75,44),(68,64),(56,78),(40,78),(28,64),(21,44)],p,L); [pol(d,[(48+s*6,50),(48+s*25,54),(48+s*14,72),(48+s*2,70)],cl,L,1) for s in(-1,1)]; lua(48,32,6)
        [pol(d,[(48+s*8,46),(48+s*22,38),(48+s*20,48),(48+s*10,50)],ol,L) for s in(-1,1)]; [d.ellipse([(48+s*14-2)*S,40*S,(48+s*14+2)*S,49*S],fill=L) for s in(-1,1)]; pol(d,[(42,54),(54,54),(48,61)],(58,28,70),L,1); pol(d,[(38,68),(58,68),(54,80),(42,80)],(150,34,64),L,1); [pol(d,[(48+s*8-3,64),(48+s*8+3,64),(48+s*9,88)],(252,242,216),L,1) for s in(-1,1)]
        [d.line([(48+s*24)*S,(56+k*6)*S,(48+s*17)*S,(54+k*6)*S],fill=ju,width=3*S) for s in(-1,1) for k in(-3,)]
    if tipo=='urso':
        [pol(d,[(48+math.cos(a)*27,48+math.sin(a)*26),(48+math.cos(a+.16)*42,48+math.sin(a+.16)*41),(48+math.cos(a+.4)*27,48+math.sin(a+.4)*26)],ju if k%2 else (110,66,134),L,1) for k,a in enumerate(j*math.tau/14 for j in range(14))]
        [(d.ellipse([(48+s*24-10)*S,11*S,(48+s*24+10)*S,31*S],fill=p,outline=L,width=2*S),d.ellipse([(48+s*24-5)*S,16*S,(48+s*24+5)*S,27*S],fill=ju)) for s in(-1,1)]; d.ellipse([18*S,18*S,78*S,78*S],fill=p,outline=L,width=2*S); d.ellipse([32*S,46*S,64*S,78*S],fill=cl,outline=L,width=2*S); lua(48,30,6)
        [pol(d,[(48+s*10,44),(48+s*21,38),(48+s*21,46),(48+s*12,49)],ol,L) for s in(-1,1)]; [d.ellipse([(48+s*15-2)*S,40*S,(48+s*15+2)*S,47*S],fill=L) for s in(-1,1)]; d.ellipse([40*S,48*S,56*S,58*S],fill=(44,24,56)); pol(d,[(36,64),(60,64),(56,82),(40,82)],(150,34,64),L,1); [pol(d,[(48+s*9-3,63),(48+s*9+3,63),(48+s*9,74)],(252,242,216),L,1) for s in(-1,1)]; [pol(d,[(48+s*7-2,83),(48+s*7+2,83),(48+s*7,75)],(252,242,216),L,1) for s in(-1,1)]
    if tipo=='lobo':
        d.ellipse([12*S,6*S,84*S,78*S],fill=(236,230,255)); [pol(d,[(48+math.cos(a)*22,52+math.sin(a)*22),(48+math.cos(a+.18)*41,54+math.sin(a+.18)*41),(48+math.cos(a+.42)*22,52+math.sin(a+.42)*22)],(80,44,104) if k%3 else (214,206,236),L,1) for k,a in enumerate(j*math.tau/15 for j in range(15))]
        [pol(d,[(48+s*8,34),(48+s*20,8),(48+s*27,38)],(112,66,138),L) for s in(-1,1)]; [pol(d,[(48+s*13,33),(48+s*20,17),(48+s*23,36)],(66,34,88),L,1) for s in(-1,1)]; pol(d,[(28,34),(68,34),(72,50),(58,60),(54,82),(42,82),(38,60),(24,50)],(130,80,156),L); pol(d,[(40,58),(56,58),(54,72),(42,72)],(92,52,116),L,1); [pol(d,[(48+s*7,48),(48+s*20,40),(48+s*18,49)],ol,L) for s in(-1,1)]; d.ellipse([42*S,56*S,54*S,64*S],fill=(30,18,40)); pol(d,[(41,71),(55,71),(52,86),(44,86)],(150,34,64),L,1); [pol(d,[(48+s*6-2,70),(48+s*6+2,70),(48+s*6,80)],(252,242,216),L,1) for s in(-1,1)]; lua(48,40,5)
    return pronto(f)
def garras(c0,c1,cor,n=3,b=(120,20,50)):
    f=fundo(c0,c1); d=ImageDraw.Draw(f)
    for k in range(n): x=(k-(n-1)/2)*20; pol(d,[(66+x,12),(50+x,46),(26+x,86),(38+x,44)],cor,b)
    return pronto(f)
def pata(cor,c0,c1,racha=0):
    f=fundo(c0,c1); d=ImageDraw.Draw(f); L=(34,14,46)
    if racha: [d.line([48*S,60*S,(48+math.cos(a)*44)*S,(66+math.sin(a)*26)*S],fill=(255,226,160),width=4*S) for a in[k*math.tau/9 for k in range(9)]]
    [pol(d,[(x-4,28+y),(x+4,28+y),(x+(x-48)*.12,8+y)],(248,236,206),L,1) for x,y in((22,14),(39,4),(57,4),(74,14))]; [d.ellipse([(x-9)*S,(26+y)*S,(x+9)*S,(48+y)*S],fill=cor,outline=L,width=2*S) for x,y in((22,14),(39,4),(57,4),(74,14))]; d.ellipse([26*S,46*S,70*S,84*S],fill=cor,outline=L,width=2*S); d.ellipse([36*S,56*S,60*S,76*S],fill=PAL[1]); return pronto(f)
def salto():
    f=fundo((36,12,56),(170,110,200)); d=ImageDraw.Draw(f); L=(34,14,46); p=PAL[0]; [d.arc([(6-i*3)*S,(18+i*7)*S,(90+i*2)*S,(110+i*6)*S],198,262,fill=(236,214,248),width=3*S) for i in range(3)]
    a=Image.open('/home/claude/gente/fen_tigre.png').convert('RGBA') if __import__('os').path.exists('/home/claude/gente/fen_tigre.png') else None
    if a is None: return tinge(74,.8)
    c=a.crop((5*200,5*200,6*200,6*200)); c=c.crop(c.getbbox()); z=min(82/c.width,70/c.height)*1; c=c.resize((round(c.width*z*S),round(c.height*z*S)),0); f.alpha_composite(c,((96*S-c.width)//2,(100*S-c.height)//2)); return pronto(f)
F=[garras((40,10,44),(150,60,110),(255,240,246)),fera('tigre'),fera('urso'),moldura(t(120)) if 0 else moldura(t(121)),moldura(t(93)),tinge(74,.8,.8),salto(),garras((60,6,14),(190,30,40),(255,120,110),3,(90,0,10)),tinge(42,.83,.75,1.05),pata(PAL[0],(50,30,20),(190,130,80),1),tinge(137,.8,.7,1,(.05,.2)),tinge(9,.8,1,1) if 0 else pata((110,66,134),(30,10,48),(190,140,214)),fera('lobo')]
W=Image.new('RGBA',(96*13,96)); [W.paste(g_,(i*96,0)) for i,g_ in enumerate(F)]; W.save(J+'hab_feral.png')
V=Image.new('RGB',(1300,300),(40,30,50)); a=Image.open(J+'hab_gelo.png'); V.paste(a.resize((1008,144)),(0,0),a.resize((1008,144))); a=W.resize((1300,100)); V.paste(a,(0,170),a); V.save('/tmp/x.png')
