"""Desenha Morgélia (cenarios/continente_gelo.png), mesma receita de continente.py: zonas orgânicas, serras entre zonas sem passagem, estradas onde há ligação."""
import numpy as np,math,random,json
from scipy import ndimage as N
from PIL import Image,ImageDraw,ImageFont
class M:   # Morgélia: nomes e níveis (as terras ainda fechadas aparecem apagadas)
    nome=dict(ultima_chama='Última Chama',costa_ossos='Costa dos Ossos Brancos',tundra='Tundra do Longo Uivo',vidrofrio='Floresta de Vidro Frio',geada='Campos da Geada',skarn='Lar dos Skarn',lagofundo='Lago Sem Fundo',serpes='Penhascos das Serpes',aurora='Vale da Aurora Morta',velmor='Ruínas da Velha Velmor',joelhos='Estrada dos Joelhos Dobrados',tronob='Trono Branco')
    NV=dict(costa_ossos=(60,62),tundra=(62,64),vidrofrio=(64,66),geada=(66,68),lagofundo=(68,70),serpes=(70,72),aurora=(72,74),velmor=(74,76),joelhos=(76,78),tronob=(78,80)); CID=None; INI={}
    E=[('ultima_chama','costa_ossos'),('costa_ossos','tundra'),('tundra','vidrofrio'),('vidrofrio','geada'),('geada','skarn'),('skarn','lagofundo'),('lagofundo','serpes'),('geada','aurora'),('serpes','aurora'),('aurora','velmor'),('velmor','joelhos'),('joelhos','tronob')]
    ABERTO={'ultima_chama','costa_ossos','tundra','vidrofrio','geada','skarn','lagofundo','serpes','aurora','velmor'}
W,H=1000,790; S=2
P=dict(ultima_chama=(300,640),costa_ossos=(445,655),tundra=(440,545),vidrofrio=(575,560),geada=(560,440),skarn=(700,470),lagofundo=(800,390),serpes=(820,260),aurora=(660,310),velmor=(505,290),joelhos=(375,225),tronob=(480,110))
P={k:(x+16,y+36) for k,(x,y) in P.items()}
B=dict(neve='ultima_chama costa_ossos geada joelhos',tun='tundra skarn serpes',lua='aurora',mata='vidrofrio',gelo='lagofundo tronob',morto='velmor')
COR=dict(neve=(222,234,246),tun=(170,184,190),lua=(150,152,204),mata=(150,200,214),gelo=(168,214,240),morto=(150,160,178))
bio={z:b for b,l in B.items() for z in l.split()}; assert set(bio)==set(P)
rg=np.random.default_rng(7); random.seed(7)
def ru(e,n=4):
    o=np.zeros((H,W)); a=1
    for k in range(n): q=N.zoom(rg.random((int(H/e)+4,int(W/e)+4)),e,order=3)[:H,:W]; o+=(q-.5)*a; a*=.5; e=max(3,e/2)
    return o
yy,xx=np.mgrid[:H,:W].astype(float); X=xx+ru(48)*46; Y=yy+ru(48)*46; K=list(P)
D=np.stack([np.hypot(X-P[k][0],(Y-P[k][1])*1.05) for k in K]); od=np.argsort(D,0)[:2]; z=od[0]; d1=np.take_along_axis(D,od[:1],0)[0]; d2=np.take_along_axis(D,od[1:2],0)[0]
terra=d1<58+ru(40)*34
for a,b in map(tuple,M.E):   # ligação sempre por terra
    for t in np.linspace(0,1,30): x=P[a][0]*(1-t)+P[b][0]*t; y=P[a][1]*(1-t)+P[b][1]*t; terra|=np.hypot(xx-x,yy-y)<17+ru(30,2)[int(y),int(x)]*6
ox,oy=xx+ru(20,3)*16-16,yy+ru(20,3)*16-36; bd=np.minimum.reduce([xx,yy,W-1-xx,H-1-yy])+ru(24,3)*8; terra&=bd>11
agua=((ox-838)/30)**2+((oy-452)/24)**2<1   # Lago Sem Fundo
terra=N.binary_opening(N.binary_fill_holes(terra),iterations=2); terra&=~agua; prof=N.distance_transform_edt(~terra); dent=N.distance_transform_edt(terra)
n1=ru(26); n2=ru(9,2); base=np.array([COR[bio[k]] for k in K],float)[z]; f=np.select([n1+n2*.5>.28,n1+n2*.5>-.05,n1+n2*.5>-.36],[1.13,1.0,.9],.8); I=base*f[...,None]
I[dent<4]=(176,190,212); mar=np.select([prof<5,prof<13,prof<30],[0,1,2],3)+(n1>.3)*0; I[~terra]=np.array([(196,230,246),(96,160,200),(44,96,146),(24,62,108)],float)[mar][~terra]
on=(~terra)&(prof>16)&(np.sin(yy*.55+n1*9)>.985)&(n2>.05); I[on]=(150,196,224); pl=(~terra)&(prof>9)&(prof<70)&(ru(13,3)>.42); I[pl]=(226,240,252); I[pl&~N.binary_erosion(pl,iterations=1)]=(150,190,222)
viz=np.zeros((len(K),)*2,bool)
for a,b in map(tuple,M.E): i,j=K.index(a),K.index(b); viz[i,j]=viz[j,i]=True
fr=terra&(d2-d1<5)&(dent>7); serra=fr&~viz[z,od[1]]; I[fr&viz[z,od[1]]&(d2-d1<1.6)]*=.82
im=Image.fromarray(I.clip(0,255).astype(np.uint8)); g=ImageDraw.Draw(im); itens=[]; ocup=np.zeros((H,W),bool)
for a,b in sorted(tuple(sorted(e)) for e in M.E):   # estradas
    (x,y),(u,v)=P[a],P[b]; L=math.hypot(u-x,v-y); c=random.uniform(-9,9); q=[(x+(u-x)*t+math.sin(t*math.pi)*c*(v-y)/L,y+(v-y)*t-math.sin(t*math.pi)*c*(u-x)/L) for t in np.linspace(0,1,24)]
    g.line(q,fill=(84,60,44),width=5); g.line(q,fill=(150,160,190),width=3)
    for s,t in q: ocup[max(0,int(t)-6):int(t)+7,max(0,int(s)-6):int(s)+7]=True
for k,(x,y) in P.items(): ocup[y-15:y+19,max(0,x-37):x+38]=True
ys,xs=np.where(serra)
for i in rg.permutation(len(ys)):   # serras
    x,y=int(xs[i]),int(ys[i])
    if ocup[y,x] or not(12<x<W-12 and 14<y<H-6): continue
    ocup[max(0,y-4):y+5,x-7:x+8]=True; itens.append((y,x,'serra',bio[K[z[y,x]]]))
for _ in range(9000):
    x,y=int(rg.integers(10,W-10)),int(rg.integers(14,H-8))
    if dent[y,x]<9 or ocup[y-3:y+4,x-4:x+5].any(): continue
    ocup[y-3:y+4,x-5:x+6]=True; itens.append((y,x,'deco',bio[K[z[y,x]]]))
def cl(c,k): return tuple(int(max(0,min(255,v*k))) for v in c)
def pico(x,y,h,c,neve,fogo=0):
    w=int(h*.8); g.polygon([(x-w,y),(x,y-h),(x+w,y)],fill=cl(c,.62),outline=(34,28,40)); g.polygon([(x-w+1,y-1),(x,y-h+1),(x-1,y-1)],fill=cl(c,1.12))
    if neve: g.polygon([(x-w//3,y-h*2//3),(x,y-h+1),(x+w//3,y-h*2//3),(x,y-h//2)],fill=(246,250,255))
    if fogo: g.line([(x,y-h),(x+1,y-h//2),(x-1,y-2)],fill=(255,150,50),width=2)
for y,x,t,b in sorted(itens):
    c=COR[b]
    if t=='serra': pico(x,y+4,random.randint(11,16),{'neve':(150,162,184),'fogo':(104,66,64),'cobre':(176,92,60),'areia':(190,146,96),'magia':(104,84,136)}.get(b,(132,140,160)),1,0); continue
    r=random.random()
    if b in('neve','tun','gelo'): (pico(x,y+3,8,(170,184,206),1) if r<.35 or b=='gelo' else g.polygon([(x-3,y+3),(x,y-6),(x+3,y+3)],fill=(70,112,112),outline=(36,58,66)))
    elif b in('mata','lua','ouro','brejo','campo','morto'):
        if b=='campo' and r<.62: (g.rectangle([x-4,y-2,x+4,y+2],fill=(214,184,84)) if r<.1 else None); continue
        t={'mata':(90,196,214),'lua':(96,84,170),'ouro':(226,132,44) if r<.6 else (196,70,46),'brejo':(66,88,54),'campo':(74,132,58),'morto':(70,84,84)}[b]; g.rectangle([x,y+2,x+1,y+4],fill=(74,50,36)); g.ellipse([x-4,y-5,x+4,y+3],fill=t,outline=cl(t,.5)); g.ellipse([x-3,y-4,x,y-1],fill=cl(t,1.35))
    elif b=='savana' and r<.5: g.rectangle([x,y-1,x,y+3],fill=(90,62,40)); g.ellipse([x-5,y-4,x+5,y-1],fill=(116,138,60),outline=(62,76,36))
    elif b in('cobre','areia') and r<.6: (g.ellipse([x-4,y-3,x+4,y+3],fill=cl(c,.8),outline=cl(c,.45)) if r<.3 else g.arc([x-6,y-3,x+6,y+5],200,340,fill=cl(c,.72)))
    elif b=='fogo' and r<.6: g.ellipse([x-4,y-2,x+4,y+2],fill=(255,132,40),outline=(150,44,30))
    elif b=='magia' and r<.7: g.polygon([(x-3,y+2),(x,y-7),(x+3,y+2),(x,y+4)],fill=(196,150,255) if r<.4 else (110,220,230),outline=(58,36,84))
RC={'aldeia':(90,190,255),'lunaria':(208,150,255),'folhaurea':(255,214,90),'rakkgor':(255,96,72)}
def casa(x,y,c): g.rectangle([x-4,y-2,x+4,y+4],fill=(232,214,176),outline=(40,30,34)); g.polygon([(x-6,y-2),(x,y-8),(x+6,y-2)],fill=c,outline=(40,30,34))
for k,(x,y) in P.items():
    if k in M.NV: continue
    y-=11
    if k not in M.ABERTO: continue
    if k==M.CID:
        for a in(-13,13): g.rectangle([x+a-4,y-9,x+a+4,y+6],fill=(206,206,216),outline=(40,34,44)); g.polygon([(x+a-5,y-9),(x+a,y-18),(x+a+5,y-9)],fill=(52,92,190),outline=(40,34,44))
        g.rectangle([x-10,y-4,x+10,y+6],fill=(224,222,228),outline=(40,34,44)); g.rectangle([x-3,y,x+3,y+6],fill=(70,48,36))
    else: c=(236,120,60); casa(x-8,y+1,c); casa(x+8,y+1,c); casa(x,y+4,c)
im=im.resize((W*S,H*S),0); g=ImageDraw.Draw(im); F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
nv=lambda n:(150,240,120) if n<=5 else (232,240,110) if n<=10 else (255,206,92) if n<=20 else (255,160,84) if n<=32 else (255,120,120) if n<=46 else (226,160,255)
def tx(x,y,s,fo,c): g.text((x,y),s,font=fo,fill=c,anchor='mm',stroke_width=3,stroke_fill=(28,20,30))
for k,(x,y) in P.items():
    pal=M.nome[k].replace('Floresta de Valsanthar','Valsanthar').split(); L=['']; ab_=k in M.ABERTO
    for p in pal:
        if g.textlength((L[-1]+' '+p).strip(),F(16))>132: L.append(p)
        else: L[-1]=(L[-1]+' '+p).strip()
    Y=y*S+(14 if k not in M.NV else -10*(len(L)-1)-6); X=x*S
    for l in L: tx(X,Y,l,F(16),(255,206,110) if k=='ultima_chama' else (255,255,255) if ab_ else (176,186,206)); Y+=19
    if k in M.NV: a,b=M.NV[k]; tx(X,Y+3,f'{a}–{b}',F(20),(150,226,255) if ab_ else (150,160,184))
tx(300,150,'Morgélia',F(56),(214,236,255)); tx(300,204,'o continente gelado',F(24),(230,236,244)); tx(300,240,'níveis 60 a 80',F(24),(150,226,255)); tx(300,290,'nomes apagados: terras ainda sob a geada',F(16),(176,186,206))
print({k:[x*S,y*S] for k,(x,y) in P.items()})
im.save('/home/claude/mundo40/continente_gelo.png'); print('OK',im.size)
