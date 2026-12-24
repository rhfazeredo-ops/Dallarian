"""Folha de 24 equipamentos do dono (fundo magenta, 4x6) -> img/equip.png: um ícone por peça de dungeon, com o clarão da cor da dungeon atrás. Escreve mundo40/equip.js com a lista."""
import sys,json,re,colorsys; from PIL import Image,ImageFilter; import numpy as np; from scipy import ndimage as nd
A='/mnt/user-data/uploads/f8a689db-image.png' if len(sys.argv)<2 else sys.argv[1]; J='/home/claude/dallarian/aventura/jogo/img/'; O='/home/claude/mundo40/'
im=Image.open(A).convert('RGB'); v=np.array(im).astype(int); mg=(v[...,0]>150)&(v[...,1]<90)&(v[...,2]>150)&(abs(v[...,0]-v[...,2])<90)
fora=nd.binary_propagation(np.pad(np.zeros((v.shape[0]-2,v.shape[1]-2),bool),1,constant_values=True)&mg,mask=mg); l,_=nd.label(nd.binary_opening(~fora,iterations=4)); cx=[o for o in nd.find_objects(l) if o[0].stop-o[0].start>150]; assert len(cx)==24,len(cx); cx.sort(key=lambda o:(round(o[0].start/250),o[1].start))
CEL=[]
for o in cx:
    y,x=o; q=np.dstack([v[y,x],(~nd.binary_dilation(fora,iterations=2)[y,x])*255]).astype(np.uint8); CEL.append(Image.fromarray(q))
s=open(O+'base.js').read(); B=json.loads(s[len('const B='):-1])
CORD={'tecela':(150,60,190),'templo':(30,130,170),'abadia':(150,30,60),'inverno':(70,150,235),'forja':(235,96,24),'coral':(240,96,120),'colmeia':(110,190,50),'tumba':(226,170,50),'santuario':(170,120,250),'necropole':(70,200,150),'cidadela':(70,120,255),'bastilha':(110,120,150),'observatorio':(120,110,230),'palacio':(250,190,60),'arena':(210,60,40)}
ARMA=[('Picareta',11),('Ferrão|Presa',12),('Tridente',4),('Lança',3),('Báculo|Cajado',5),('Cetro',6),('Martelo',2),('Khopesh',10),('Foice',7),('Sabre',9),('Machado',8),('Espada|Lâmina|Montante',1)]
MAO=[('Garras',18),('Véu',22),('Bracelete',17),('Congelad|Avalanche|Geada',15),('Magma|Ferreiro|Ferro',14),('Luvas|Bandagens',16),('Manoplas|Punhos',13)]
CAB=[('Gelo|Inverno',21),('Brasa|Ignaroth',20),('Capuz|Mitra',22),('Máscara',23),('Tiara|Diadema',24),('Elmo',19)]
def acha(L,n): return next((i for p,i in L if re.search(p,n)),0)
F=[]; ONDE={}
for k,i in B['it'].items():
    m=re.match(r'dga_([a-z]+?)(_h)?_(\d)$',k)
    if not m or m[3] not in '013' : continue
    t=acha({'0':CAB,'1':ARMA,'3':MAO}[m[3]],i['n'])
    if not t: continue
    cor=np.array(CORD.get(m[1],(120,120,160)),float); her=bool(m[2]); a=np.array(CEL[t-1]).astype(float); rgb=a[...,:3]; h,w=rgb.shape[:2]
    mx=rgb.max(-1); esc=(mx<34); fundo=nd.binary_opening(esc,iterations=2); fundo=nd.binary_dilation(fundo,iterations=2)&esc; lb,_=nd.label(fundo); tam=np.bincount(lb.ravel()); fundo=(lb>0)&(tam[lb]>900)
    Y,X=np.mgrid[0:h,0:w]; d=np.clip(np.hypot((X-w/2)/(w*.52),(Y-h/2)/(h*.52)),0,1); br=(1-d)**1.25*(.95 if her else .62); gl=cor*br[...,None]*.78+np.array([6,5,20])
    if her:
        an=np.arctan2(Y-h/2,X-w/2); r_=(np.sin(an*9)>.55)*(1-d)*.28; gl=gl+cor*r_[...,None]
    f=ndf=nd.gaussian_filter(fundo.astype(float),.8)[...,None]; rgb=rgb*(1-f)+gl*f
    lum=rgb.mean(-1,keepdims=True)/255; tinta=cor*(.35+lum*1.1); q=.16*(~fundo)[...,None]; borda=(X<w*.05)|(X>w*.95)|(Y<h*.05)|(Y>h*.95); q=q*(~borda)[...,None]; rgb=rgb*(1-q)+np.clip(tinta,0,255)*q
    c=Image.fromarray(np.dstack([np.clip(rgb,0,255),a[...,3]]).astype(np.uint8)).resize((96,96),Image.LANCZOS); r=np.array(c); al=r[...,3]; r[...,3]=np.where(al<110,0,255); c=Image.fromarray(r); c=Image.composite(c.filter(ImageFilter.UnsharpMask(.7,50,2)),c,c.getchannel('A')); c.putalpha(Image.fromarray(r[...,3])); ONDE[k]=len(F); F.append(c)
W=Image.new('RGBA',(96*len(F),96)); [W.paste(c,(i*96,0)) for i,c in enumerate(F)]; W.save(J+'equip.png')
open(O+'equip.js','w').write('// Ícone próprio de cada arma, luva e elmo das dungeons (feito por icones_equip.py com a folha do dono)\nconst EQUIP='+json.dumps(list(ONDE))+';EQUIP.forEach((k,i)=>{B.ic["eq_"+k]=["equip",i,EQUIP.length];B.it[k].ic="eq_"+k});\n')
n=16; V=Image.new('RGB',(n*96,-(-len(F)//n)*96),(60,50,70)); [V.paste(c,(i%n*96,i//n*96),c) for i,c in enumerate(F)]; V.save('/tmp/x.png'); print(len(F))
