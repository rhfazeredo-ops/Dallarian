# atlas de pecas (premultiplicado fica por conta da pagina)
import json; from PIL import Image; import imagequant
J=json.load(open('q/pecas.json')); T={}
def monta(chave,W,arq,q):
    L=sorted([(n,Image.open(f'q/{n}{"_s" if chave=="s" else ""}.png').convert('RGBA')) for n in J if chave in J[n]],key=lambda t:-t[1].height); L=[(n,i,i.getbbox()) for n,i in L]; 
    # prateleiras com preenchimento de buracos: coloca cada peca na primeira prateleira em que couber
    pr=[]; Y=0; pos=[]
    for n,i,b in L:
        w,h=b[2]-b[0]+4,b[3]-b[1]+4
        for p in pr:
            if p[1]+w<=W and h<=p[2]: x,y=p[1],p[0]; p[1]+=w; break
        else: x,y=0,Y; pr.append([Y,w,h]); Y+=h
        pos.append((n,i,b,x+2,y+2))
    im=Image.new('RGBA',(W,Y))
    for n,i,b,x,y in pos: im.paste(i.crop(b),(x,y)); o=J[n][chave]; T.setdefault(n,{})[chave]=[x,y,b[2]-b[0],b[3]-b[1],round(o[2]-b[0],1),round(o[3]-b[1],1)]
    im.save('pagina/'+arq,quality=93 if q==1 else 80,method=6,exact=False); print(arq,im.size)
monta('o',4096,'natureza.webp',1); monta('s',2048,'sombras.webp',2); json.dump(T,open('pagina/natureza.json','w'))
