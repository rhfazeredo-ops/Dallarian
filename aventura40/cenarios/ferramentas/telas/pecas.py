"""Peças das telas em pixel exato: brasões das raças, ícones, molduras. python3 pecas.py -> ../img/tela/*.png"""
import math,os,sys
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import binary_dilation as dil
from logo import logo
O='/home/claude/dallarian/aventura/jogo/img/tela/'; os.makedirs(O,exist_ok=True); TINTA=(18,10,28,255)
K=8
def mask(w,h,f):
    im=Image.new('L',(w*K,h*K)); f(ImageDraw.Draw(im)); return np.array(im.resize((w,h),Image.BOX))>127
P=lambda L:[(x*K,y*K) for x,y in L]
def rot(L,a,cx,cy): c,s=math.cos(a),math.sin(a); return [(cx+(x-cx)*c-(y-cy)*s,cy+(x-cx)*s+(y-cy)*c) for x,y in L]
W,H=44,54
def lis(d):
    d.polygon(P([(22,8),(26,15),(25,24),(22,30),(19,24),(18,15)]),255)
    for s in(-1,1):
        q=lambda x:22+s*x
        d.polygon(P([(q(4),29),(q(5),21),(q(9),16),(q(13),17),(q(14),22),(q(12),26),(q(10.5),24),(q(11),21),(q(9),21),(q(8),25),(q(7),30)]),255)
    d.rectangle(P([(14,29),(30,32)]) and [14*K,29*K,30*K,32*K],255)
    d.polygon(P([(20,32),(24,32),(26,40),(22,44),(18,40)]),255)
    for s in(-1,1): d.polygon(P([(22+s*4,32),(22+s*8,32),(22+s*11,38),(22+s*7,37)]),255)
def sol(d):
    for i in range(16):
        r=17 if i%2==0 else 12.5; a=i*math.pi/8; b=.17 if i%2==0 else .13; c=lambda r,a:(22+r*math.sin(a),26-r*math.cos(a)); d.polygon(P([c(8,a-b*1.5),c(r,a),c(8,a+b*1.5)]),255)
    d.ellipse([14.5*K,18.5*K,29.5*K,33.5*K],255)
def lua(d):
    d.ellipse([9*K,13*K,35*K,39*K],255); d.ellipse([15*K,10*K,38*K,33*K],0)
    s=[]; 
    for i in range(8): r=6.5 if i%2==0 else 2; s.append((27+r*math.sin(i*math.pi/4),21-r*math.cos(i*math.pi/4)))
    d.polygon(P(s),255)
def machados(d):
    for s in(1,-1):
        m=lambda L:P([(22+s*(x-22),y) for x,y in rot(L,.62,22,27)])
        d.polygon(m([(20.4,8),(23.6,8),(23.6,47),(20.4,47)]),255)
        d.polygon(m([(23,10),(29,6),(34,8),(35,14.5),(34,21),(29,23),(23,19)]),255)
def brasao(f,cor,ouro,aro):
    pano=mask(W,H,lambda d:d.polygon(P([(3,3),(41,3),(41,42),(22,51),(3,42)]),255)); dent=mask(W,H,lambda d:d.polygon(P([(6,6),(38,6),(38,40),(22,47.5),(6,40)]),255)); s=mask(W,H,f)
    o=np.zeros((H,W,4),np.uint8); o[dil(pano)]=TINTA; o[pano]=(*aro[0],255); o[pano&~np.roll(pano,-1,0)]=(*aro[1],255); o[pano&~np.roll(pano,2,0)]=(*aro[2],255)
    o[dil(dent)&pano]=(*aro[1],255)
    for y,x in zip(*np.where(dent)):
        k=(x-22)/16+.25*math.sin(x*.55); o[y,x]=(*cor[0 if k<-.45 else 2 if k>.5 else 1],255)
    o[np.roll(dil(s),1,0)&dent]=(*cor[3],255); o[dil(s)&dent]=(*cor[3],255); s&=dent
    for y,x in zip(*np.where(s)): t=(y-8)/36; o[y,x]=(*ouro[1 if t+(.12 if(x+y)%2 else 0)<.55 else 2],255)
    o[s&~np.roll(s,1,0)]=(*ouro[0],255); return Image.fromarray(o)
AO=((214,156,52),(120,70,24),(255,232,150)); G=((255,250,214),(255,214,92),(222,146,38))
B={'humano':(lis,((52,92,196),(36,68,164),(26,50,128),(14,26,74)),G,AO),'sol':(sol,((190,40,44),(154,26,36),(116,18,34),(64,8,24)),G,AO),
 'lua':(lua,((84,62,160),(60,44,128),(42,32,98),(22,14,58)),((250,255,255),(190,226,246),(126,170,222)),((150,168,206),(72,78,122),(232,242,255))),
 'gor':(machados,((92,58,44),(70,42,34),(50,30,28),(28,14,16)),((255,246,220),(226,200,160),(178,140,104)),((176,52,40),(92,22,24),(240,112,74)))}
def ascii(n,t,C):
    L=t.strip('\n').split('\n'); w=max(map(len,L)); im=Image.new('RGBA',(w,len(L)))
    for y,l in enumerate(L):
        for x,c in enumerate(l):
            if c in C: im.putpixel((x,y),C[c])
    im.save(O+n+'.png')
def moldura(n,fundo,aro,claro,esc,tam=24):
    """9 fatias de 8 px: canto chanfrado, aro de metal com brilho em cima e sombra embaixo"""
    a=np.zeros((tam,tam,4),np.uint8); X,Y=np.meshgrid(range(tam),range(tam)); d=np.minimum(np.minimum(X,tam-1-X),np.minimum(Y,tam-1-Y)); q=np.minimum(X,tam-1-X)+np.minimum(Y,tam-1-Y)
    f=q>=3; e=np.minimum(d,q-3)
    a[f&(e==0)]=TINTA; a[f&(e==1)]=(*aro,255); a[f&(e==2)]=(*esc,255); a[f&(e>=3)]=fundo
    a[f&(e==1)&(Y<4)]=(*claro,255); a[f&(e==1)&(Y>=tam-4)]=(*esc,255); a[f&(e==2)&(Y>=tam-6)]=(*aro,255) if fundo[3]==255 else (*esc,255)
    Image.fromarray(a).save(O+n+'.png')
if __name__=='__main__':
    for n,(f,c,o,r) in B.items(): brasao(f,c,o,r).save(O+'brasao_'+n+'.png')
    p='almendra/files/almendra-latin-700-normal.woff'; a,b=logo('Pequena',p,42),logo('Aventura',p,42); L=Image.new('RGBA',(max(a.width,b.width),a.height+b.height-14)); L.alpha_composite(b,((L.width-b.width)//2,a.height-14)); L.alpha_composite(a,((L.width-a.width)//2,0)); L.save(O+'logo.png'); print('logo',L.size)
    c={'#':(255,226,206,255),'o':(214,120,100,255),'k':TINTA}
    ascii('lixo','''
.....kkkk.....
..kkk####kkk..
.k##########k.
.koooooooooook
..kkkkkkkkkkk.
..k#k#kk#k#k..
..k#k#kk#k#k..
..k#k#kk#k#k..
..k#k#kk#k#k..
..k#k#kk#k#k..
..k#k#kk#k#k..
..kooooooook..
...kkkkkkkk...''',c)
    c={'#':(255,240,196,255),'k':TINTA}
    ascii('seta','''
......kk....
.....k##k...
....k###k...
...k###k....
..k###kkkkkk
.k#########k
k##########k
.k#########k
..k###kkkkkk
...k###k....
....k###k...
.....k##k...
......kk....''',c)
    c={'#':(226,214,200,255),'g':(214,156,52,255),'G':(255,226,130,255),'k':TINTA}
    ascii('cadeado','''
...kkkkkk...
..k######k..
.k##kkkk##k.
.k#k....k#k.
.k#k....k#k.
kkkkkkkkkkkk
kGGGGGGGGGGk
kggggkkggggk
kggggkkggggk
kgggggkggggk
kggggggggggk
kkkkkkkkkkkk''',c)
    au,cl,es=(214,156,52),(255,226,130),(112,66,24)
    moldura('m_painel',(24,17,36,255),au,cl,(70,44,30)); moldura('m_carta',(38,27,52,255),(98,76,112),(126,100,140),(24,16,34)); moldura('m_carta_on',(74,48,28,255),au,cl,es)
    moldura('m_ouro',(186,112,26,255),(255,206,96),(255,240,176),(118,62,16)); moldura('m_azul',(36,58,130,255),(120,150,226),(176,204,255),(20,30,76)); moldura('m_verm',(142,34,34,255),(232,110,84),(255,176,140),(78,14,22)); moldura('m_cinza',(58,50,70,255),(104,94,118),(134,124,150),(34,28,44))
    if len(sys.argv)>1:
        V=Image.new('RGBA',(1500,560),(70,50,100,255)); x=10
        for f in sorted(os.listdir(O)):
            i=Image.open(O+f).convert('RGBA'); k=4 if i.width<100 else 3; i=i.resize((i.width*k,i.height*k),0)
            y=10 if f.startswith('bra') or f.startswith('logo') else 360
            if f=='cadeado.png' : x2=10
            if y==10: V.alpha_composite(i,(x,y)); x+=i.width+14
            else: V.alpha_composite(i,(x2 if f!='cadeado.png' else 10,y)); x2=(x2 if f!='cadeado.png' else 10)+i.width+14
        V.save('/tmp/pecas.png')
