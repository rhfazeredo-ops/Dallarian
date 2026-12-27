"""Coisinhas que as missões citam (flores, caixote, bota, marcas de trenó), desenhadas no mapa. Rodar depois de gera.py lagofundo/serpes (pode repetir)."""
import json,math,random
from PIL import Image,ImageDraw
PO=json.load(open('morgelia_pos.json')); E=(34,28,48)
def flor(c,c2,torta=0):
    a=Image.new('RGBA',(22,26)); g=ImageDraw.Draw(a); g.line([(11,24),(11+torta,12)],fill=(40,92,76),width=3); g.line([(11,24),(11+torta,12)],fill=(84,160,112),width=1); g.ellipse([4,17,10,22],fill=(84,160,112),outline=(40,92,76)); x,y=11+torta,8
    for k in range(5): b=k*1.2566-1.57; u,v=x+math.cos(b)*4.6,y+math.sin(b)*4.2; g.ellipse([u-3.6,v-3.4,u+3.6,v+3.4],fill=c,outline=E)
    for k in range(5): b=k*1.2566-1.57; u,v=x+math.cos(b)*4,y+math.sin(b)*3.6; g.ellipse([u-1.6,v-2,u+1.4,v+.6],fill=c2)
    g.ellipse([x-2.4,y-2.2,x+2.4,y+2.2],fill=(255,220,110),outline=(150,96,40)); return a
def caixote():
    a=Image.new('RGBA',(66,36)); g=ImageDraw.Draw(a); g.ellipse([0,27,65,35],fill=(74,96,140,255)); g.rectangle([1,8,64,32],fill=(112,74,54),outline=E); g.rectangle([1,8,64,18],fill=(62,42,44),outline=E)
    for k in range(26): x=4+k*2.3; g.line([(x,17),(x+random.uniform(-3,3),10+random.uniform(0,4))],fill=((206,176,112),(172,140,84))[k%2])
    for k in range(5): g.line([(9+k*11,17),(12+k*11,10)],fill=(62,42,44),width=2)   # vãos no formato de espada
    [g.line([(1,y),(64,y)],fill=(80,52,44)) for y in(23,28)]; [g.rectangle([x,18,x+4,32],fill=(140,96,66),outline=(80,52,44)) for x in(6,56)]; g.rectangle([29,20,40,27],fill=(226,216,190),outline=(120,100,80)); g.line([(31,23),(38,23)],fill=(120,60,60)); return a
def bota():
    a=Image.new('RGBA',(24,22)); g=ImageDraw.Draw(a); g.polygon([(6,1),(14,1),(14,12),(21,14),(22,19),(5,20)],fill=(104,66,50),outline=E); g.rectangle([5,18,22,20],fill=(52,38,42)); g.rectangle([6,1,14,4],fill=(150,50,54),outline=E); g.line([(8,6),(8,14)],fill=(142,96,70)); return a
import sys; SO_=sys.argv[1] if len(sys.argv)>1 else None
def poe(m,L,trilha=None):
    if SO_ and m!=SO_: return
    j=json.load(open(m+'.json')); 
    if j.get('enf'): print(m,'já está'); return
    F=Image.open(m+'_frente.png').convert('RGBA'); N=Image.new('RGBA',(F.width,F.height+36)); N.paste(F,(0,0)); X=0
    for im,(fx,fy),dx,dy in L: N.paste(im,(X,F.height)); x,y=round(fx*j['w']+dx),round(fy*j['h']+dy); j['pecas'].append([X,F.height,x-im.width//2,y-im.height,im.width,im.height,y,'enfeite']); X+=im.width+2
    if trilha:
        G=Image.open(m+'_fundo.png').convert('RGB'); C=Image.new('RGBA',G.size); g=ImageDraw.Draw(C); P=[(x*j['w'],y*j['h']) for x,y in trilha]; Q=[]
        for (a,b),(c,d) in zip(P,P[1:]): n=int(math.hypot(c-a,d-b)/3); Q+=[(a+(c-a)*k/n+math.sin(len(Q)+k*.05)*2,b+(d-b)*k/n) for k in range(n)]
        for k,(x,y) in enumerate(Q[:-1]):
            u,v=Q[k+1]; a=math.atan2(v-y,u-x)
            for s in(-13,13): X_,Y_=x-math.sin(a)*s,y+math.cos(a)*s*.7; g.ellipse([X_-2.4,Y_-1.8,X_+2.4,Y_+1.8],fill=(74,96,140,150))
            if k%7==0: s=5 if k%14 else -5; X_,Y_=x-math.sin(a)*s,y+math.cos(a)*s*.7; g.ellipse([X_-3,Y_-2,X_+3,Y_+2],fill=(66,86,128,190))
        A=C.getchannel('A').point(lambda v:110 if v>120 else 0); G.paste(Image.new('RGB',G.size,(74,96,140)),(0,0),A); G.save(m+'_fundo.png')
    N.save(m+'_frente.png'); j['enf']=1; json.dump(j,open(m+'.json','w'),separators=(',',':')); print('OK',m)
random.seed(4)
poe('lagofundo',[(caixote(),PO['l2'],-8,-26),(bota(),PO['m2'],14,-6)],[(.18,.47),(.19,.55),PO['m1'],(.19,.72),(.205,.79),(.29,.79),PO['m2'],(.42,.78),(.455,.735),(.458,.7)])
poe('serpes',[(flor((92,140,240),(176,206,255)),PO['f1'],0,-10),(flor((240,240,252),(255,255,255)),PO['f2'],0,-10),(flor((150,120,236),(206,186,255),3),PO['f3'],0,-10)])
def cavalinho():
    a=Image.new('RGBA',(26,26)); g=ImageDraw.Draw(a); M,L,D=(150,98,62),(190,134,86),(96,60,44); g.arc([1,12,24,25],20,160,fill=D,width=3)
    for x in(6,17): g.rectangle([x,14,x+3,21],fill=D,outline=E)
    g.rectangle([4,9,20,15],fill=M,outline=E); g.line([(5,10),(19,10)],fill=L); g.polygon([(16,10),(17,2),(22,2),(25,6),(22,8),(20,8),(20,12)],fill=M,outline=E); g.point((21,4),fill=E); g.line([(16,2),(15,9)],fill=(226,216,190),width=2); g.rectangle([9,8,14,10],fill=(178,58,66)); g.line([(4,9),(1,14)],fill=(226,216,190),width=2); return a
def laco():
    a=Image.new('RGBA',(26,18)); g=ImageDraw.Draw(a); A,B=(62,104,206),(140,178,250); [g.polygon(p,fill=A,outline=E) for p in([(12,6),(2,1),(1,11)],[(13,6),(23,1),(24,11)],[(11,8),(6,17),(10,16),(13,9)],[(14,8),(19,17),(15,16),(12,9)])]; g.line([(4,4),(9,6)],fill=B); g.line([(21,4),(16,6)],fill=B); g.rectangle([10,4,15,9],fill=B,outline=E); return a.resize((39,27),0)
def caderno():
    a=Image.new('RGBA',(26,18)); g=ImageDraw.Draw(a); g.polygon([(1,5),(13,3),(24,5),(24,16),(13,14),(1,16)],fill=(110,52,60),outline=E); g.polygon([(3,4),(12,2),(12,12),(3,14)],fill=(240,232,208)); g.polygon([(14,2),(22,4),(22,14),(14,12)],fill=(226,216,188)); [g.line([(5,y),(10,y-1)],fill=(120,104,110)) for y in(6,8,10)]; [g.line([(16,y-1),(20,y)],fill=(120,104,110)) for y in(6,8)]; g.line([(13,2),(13,13)],fill=E); return a
poe('velmor',[(cavalinho(),PO['b1'],16,-4),(laco(),PO['b2'],22,-2),(caderno(),PO['b3'],14,-4)])
