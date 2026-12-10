import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
def classify(f, kind):
    a=np.array(Image.open(f).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    s=r+g+b; mx=np.maximum(np.maximum(r,g),b); mn=np.minimum(np.minimum(r,g),b)
    dark=s<170
    water=(g>140)&(b>140)&((g+b)-2*r>110)
    tree=(g>r+15)&(g>b+10)&(g<155)&~dark
    blocked=water|tree
    if kind=='human':
        roof=(b>110)&(b>r+45)&(b>g+25)
        blocked|=roof
    else:
        roof=(r>85)&(g<70)&(b<80)&(r>2*g)
        purple=(r>140)&(b>170)&(g<175)&(b>g+20)
        blocked|=roof|purple
    blocked=ndimage.binary_closing(blocked,iterations=2)
    return a, blocked, dark
ORC_K=1254/1292
def orc_p(x,y): return ((x+37)*ORC_K, y*ORC_K)
ORC_LINHAS=[[(497,1112),(157,1048),(75,790),(62,500),(75,285),(342,80),(493,67),(718,67),(872,80),(1140,285),(1155,500),(1150,790),(1062,1050),(718,1112)]]
ORC_TORRES=[(342,80),(493,67),(718,67),(872,80),(75,285),(62,500),(75,790),(1140,285),(1155,500),(1150,790),(157,1048),(1062,1050)]
ORC_PORTAO=((497,1112),(718,1112))
# muralha humana: portão sul + portões leste e oeste (vão entre as torres de 615 e 730)
HUM_SEGS=[[(1226,615),(1226,350),(872,24),(380,24),(28,350),(28,615)],[(28,730),(28,895),(350,1226),(545,1226)],[(712,1226),(905,1226),(1226,895),(1226,730)]]
HUM_TORRES=[(380,24),(872,24),(1226,350),(1226,895),(905,1226),(350,1226),(28,895),(28,350),(200,155),(1055,155),(1226,615),(1226,730),(28,615),(28,730),(200,1080),(1055,1080)]
def walls(kind, size=1254):
    m=Image.new('L',(size,size),0); d=ImageDraw.Draw(m)
    if kind=='orc':
        for L in ORC_LINHAS: d.line([orc_p(*p) for p in L],fill=255,width=24,joint='curve')
        for p in ORC_TORRES+list(ORC_PORTAO):
            x,y=orc_p(*p); r=30; d.ellipse([x-r,y-r,x+r,y+r],fill=255)
        return np.array(m)>0
    if kind=='human':
        for P in HUM_SEGS: d.line(P,fill=255,width=30)
        for (x,y,r) in ((380,24,34),(872,24,34),(1226,350,34),(1226,895,34),(905,1226,34),(350,1226,34),(28,895,34),(28,350,34),(540,1218,42),(712,1218,42),(200,155,34),(1055,155,34),(1226,615,34),(1226,730,34),(28,615,34),(28,730,34),(200,1080,34),(1055,1080,34)):
            d.ellipse([x-r,y-r,x+r,y+r],fill=255)
    else:
        d.rectangle([0,0,size-1,size-1],outline=255,width=26)
        d.rectangle([592,1200,662,1254],fill=0)      # south gate
        for (x,y,r) in ((548,1222,38),(706,1222,38)): d.ellipse([x-r,y-r,x+r,y+r],fill=255)
        d.polygon([(1040,60),(1120,160),(1040,260),(960,160)],fill=255)   # star temple
    return np.array(m)>0
def build(f, kind, cell_px=4, soft=False):
    a,bl,dark=classify(f,kind)
    if soft and kind=='human':   # telhado e copa ficam por cima do herói: só o tronco e o miolo da casa bloqueiam
        r_,g_,b_=a[...,0],a[...,1],a[...,2]; s_=r_+g_+b_
        water=(g_>140)&(b_>140)&((g_+b_)-2*r_>110); tree=(g_>r_+15)&(g_>b_+10)&(g_<155)&(s_>=170); roof=(b_>110)&(b_>r_+45)&(b_>g_+25)
        bl=water|ndimage.binary_erosion(ndimage.binary_closing(tree,iterations=2),iterations=8)|ndimage.binary_erosion(ndimage.binary_closing(roof,iterations=2),iterations=4)
    bl|=walls(kind)
    n=1254//cell_px+1; M=np.zeros((n,n),bool)
    for y in range(n):
        for x in range(n):
            blk=bl[y*cell_px:(y+1)*cell_px, x*cell_px:(x+1)*cell_px]; dk=dark[y*cell_px:(y+1)*cell_px, x*cell_px:(x+1)*cell_px]
            tot=(~dk).sum()
            M[y,x]= blk.sum() >= max(1,(tot if tot else blk.size))*.4
    return a,M
if __name__=='__main__':
    for f,k in (('human.png','human'),('elf.png','elf')):
        a,M=build(f,k)
        ov=Image.fromarray(a.astype(np.uint8)).convert('RGBA')
        red=Image.fromarray(np.kron(M,np.ones((4,4)))[:1254,:1254].astype(np.uint8)*120).convert('L')
        col=Image.new('RGBA',ov.size,(255,0,40,0)); col.putalpha(red)
        ov.alpha_composite(col); ov.save(f'/tmp/mask_{k}.png'); print(k,M.mean())
