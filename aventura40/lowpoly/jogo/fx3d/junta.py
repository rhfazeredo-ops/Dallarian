# mosaico das celulas nao vazias sobre grama: python3 junta.py folha.png W H col escala saida
import sys; from PIL import Image
S=Image.open(sys.argv[1]).convert('RGBA');W,H,c=map(int,sys.argv[2:5]);e=float(sys.argv[5]);L=[]
for y in range(S.height//H):
    for x in range(S.width//W):
        q=S.crop((x*W,y*H,x*W+W,y*H+H))
        if q.getbbox(): L.append(q)
O=Image.new('RGBA',(W*c,H*-(-len(L)//c)),(92,130,72,255));[O.alpha_composite(q,(i%c*W,i//c*H)) for i,q in enumerate(L)];O.resize((int(O.width*e),int(O.height*e)),Image.LANCZOS).convert('RGB').save(sys.argv[6])
