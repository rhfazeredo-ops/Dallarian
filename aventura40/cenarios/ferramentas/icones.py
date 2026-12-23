"""Ícones da Investida e do Avatar feitos com os próprios sprites, na moldura dos outros ícones -> img/hab_pal.png"""
from PIL import Image,ImageDraw
import json,math
J='/home/claude/dallarian/aventura/jogo/img/'; t=Image.open(J+'tal.png').convert('RGBA').crop((13*96,0,14*96,96)); W=Image.new('RGBA',(192,96)); b=8; R=[b,b,95-b,95-b]; m=Image.new('L',(96,96),0); ImageDraw.Draw(m).rectangle(R,fill=255)
C=json.load(open('/home/claude/gente/cores.json'))['_cel']['leao_g'][0]; L=Image.open('/home/claude/gente/leao_g.png').crop((C,C*2,C*2,C*3)); L=L.crop(L.getbbox()); D='/home/claude/heroi30/'
H=Image.open(D+'paladino_hab.png').crop((9*160,160,10*160,320)); A=Image.open(D+'asas_luz.png').crop((200,0,400,200))
for k in(0,1):
    f=Image.new('RGBA',(96,96),(12,20,48,255)); d=ImageDraw.Draw(f)
    for i in range(16): a=i*math.tau/16+.1; d.line([(48,48),(48+70*math.cos(a),48+70*math.sin(a))],fill=(62,52,58,255),width=4)
    d.ellipse([18,18,78,78],fill=(104,76,50,255)); d.ellipse([29,29,67,67],fill=(190,134,54,255))
    if k==0: f.alpha_composite(L,((96-L.width)//2+2,(96-L.height)//2+3)) if L.width<=92 else f.alpha_composite(L.crop((L.width-88,0,L.width,L.height)),(4,(96-L.height)//2+3))
    else: s=Image.new('RGBA',(200,200)); s.alpha_composite(A); s.alpha_composite(H,(20,41)); f.alpha_composite(s.crop((60,64,140,144)),(8,8))
    W.paste(Image.composite(f,t,m),(k*96,0))
W.save(J+'hab_pal.png'); W.resize((576,288),0).convert('RGB').save('/tmp/ic.png'); print(L.size)
# ---- Kazhra: tempestade, escudo de raios, corrida do lobo, fúria -> img/hab_kaz.png
import random,sys; sys.path.insert(0,'/home/claude/mundo40')
import numpy as np
Rn=random.Random(3); W=Image.new('RGBA',(384,96)); AZ=[(28,74,154),(92,200,255),(242,255,255)]
def risco(d,a,b,n=6,j=7,w=(7,4,2)):
    P=[(a[0]+(b[0]-a[0])*k/n+(Rn.uniform(-j,j) if 0<k<n else 0),a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
    for c,l in zip(AZ,w): d.line(P,fill=c+(255,),width=l,joint='curve')
Lc=Image.open('/home/claude/gente/lobo.png').convert('RGBA'); S_=132; LO=Lc.crop((S_,S_*2,S_*2,S_*3)); LO=LO.crop(LO.getbbox()); LF=Lc.crop((0,0,S_,S_)); LF=LF.crop(LF.getbbox())
def azul(i): a=np.array(i).astype(float); l=a[...,:3].mean(-1,keepdims=True)/255; e=np.array([30,80,190.]); c=np.array([225,250,255.]); a[...,:3]=np.where(l<.2,np.array([14,30,80.]),e+(c-e)*np.clip(l*1.25-.1,0,1)); return Image.fromarray(a.astype(np.uint8))
LO,LF=azul(LO),azul(LF); K_=Image.open(D+'kaz0_hab.png').crop((9*160,0,10*160,160)) if __import__('os').path.exists(D+'kaz0_hab.png') else None
for k in range(4):
    f=Image.new('RGBA',(96,96),(12,20,48,255)); d=ImageDraw.Draw(f)
    if k!=0:
        for i in range(16): a=i*math.tau/16+.1; d.line([(48,48),(48+70*math.cos(a),48+70*math.sin(a))],fill=(24,48,96,255),width=4)
        d.ellipse([18,18,78,78],fill=(28,66,130,255)); d.ellipse([30,30,66,66],fill=(52,120,196,255))
    if k==0:
        for x,y,r in((22,24,20),(44,18,22),(68,22,20),(82,28,14),(34,30,16),(58,30,18)): d.ellipse([x-r,y-r*.7,x+r,y+r*.7],fill=(58,68,114,255))
        for x,y,r in((40,14,15),(64,17,13),(24,19,11)): d.ellipse([x-r,y-r*.6,x+r,y+r*.6],fill=(98,112,166,255))
        risco(d,(44,32),(50,84),7,8,(10,6,3)); risco(d,(22,32),(20,68),5); risco(d,(72,32),(76,72),5)
    if k==1:
        d.ellipse([20,30,76,66],outline=AZ[1]+(255,),width=2)
        for x,y in((48,28),(22,58),(74,58)): d.ellipse([x-13,y-13,x+13,y+13],fill=AZ[0]+(255,)); d.ellipse([x-9,y-9,x+9,y+9],fill=AZ[1]+(255,)); d.ellipse([x-4,y-5,x+3,y+2],fill=AZ[2]+(255,))
        risco(d,(48,34),(26,54),4,4,(5,3,1)); risco(d,(48,34),(70,54),4,4,(5,3,1)); risco(d,(30,60),(66,60),4,4,(5,3,1))
    if k==2: f.alpha_composite(LO,((96-LO.width)//2,(96-LO.height)//2+2)) if LO.width<=92 else f.alpha_composite(LO.crop((LO.width-90,0,LO.width,LO.height)),(3,(96-LO.height)//2+2))
    if k==3:
        l2=LO.resize((LO.width*2//3,LO.height*2//3),0); f.alpha_composite(l2.transpose(0),(8,14)); f.alpha_composite(l2,(96-l2.width-8,14)); risco(d,(48,8),(48,34),4,5)
        if K_: b=K_.getbbox(); q=K_.crop(b); f.alpha_composite(q,(48-q.width//2,94-q.height))
    W.paste(Image.composite(f,t,m),(k*96,0))
W.save(J+'hab_kaz.png'); W.resize((1152,288),0).convert('RGB').save('/tmp/ick.png')
# ---- Lunara: passo do cervo -> img/hab_lun.png
Ce=Image.open('/home/claude/gente/cervo.png').convert('RGBA').crop((3*132,264,4*132,396)); Ce=Ce.crop(Ce.getbbox()); a=np.array(Ce).astype(float); l=a[...,:3].mean(-1,keepdims=True)/255; a[...,:3]=np.where(l<.2,np.array([16,48,40.]),np.array([40,140,90.])+(np.array([240,255,210.])-np.array([40,140,90.]))*np.clip(l*1.3-.15,0,1)); Ce=Image.fromarray(a.astype(np.uint8))
f=Image.new('RGBA',(96,96),(12,26,34,255)); d=ImageDraw.Draw(f)
for i in range(16): a=i*math.tau/16+.1; d.line([(48,48),(48+70*math.cos(a),48+70*math.sin(a))],fill=(24,62,54,255),width=4)
d.ellipse([18,18,78,78],fill=(30,92,70,255)); d.ellipse([30,30,66,66],fill=(74,158,88,255)); f.alpha_composite(Ce,((96-Ce.width)//2,(96-Ce.height)//2)); Image.composite(f,t,m).save(J+'hab_lun.png')
