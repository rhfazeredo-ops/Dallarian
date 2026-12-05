import sys,json,numpy as np
from PIL import Image
from scipy import ndimage
def cortar(src,cols,rows):
    im=Image.open(src).convert('RGBA');a=np.asarray(im).astype(int)
    # fundo verde: perto de #5A8C64
    bg=np.array([0x5A,0x8C,0x64]);d=np.abs(a[...,:3]-bg).sum(-1)
    m=d>70
    m=ndimage.binary_opening(m,iterations=1)
    lab,n=ndimage.label(m);sizes=ndimage.sum(m,lab,range(1,n+1))
    H,W=m.shape;cw,ch=W/cols,H/rows;out=[[None]*cols for _ in range(rows)]
    # cada componente grande vai para a célula do seu centro; pequenos juntam com a célula também
    cells={}
    for i,(sl) in enumerate(ndimage.find_objects(lab)):
        if sizes[i]<40: continue
        cy=(sl[0].start+sl[0].stop)/2;cx=(sl[1].start+sl[1].stop)/2
        cells.setdefault((int(cy//ch),int(cx//cw)),[]).append(i+1)
    for (r,c),ids in cells.items():
        mm=np.isin(lab,ids);mm=ndimage.binary_fill_holes(mm)
        ys,xs=np.where(mm);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        al=(mm[y0:y1,x0:x1]*255).astype(np.uint8)
        # suaviza borda: desfoca alfa 1px
        rgba=a[y0:y1,x0:x1].copy();rgba[...,3]=al
        fr=Image.fromarray(rgba.astype(np.uint8),'RGBA')
        sub=mm[y0:y1,x0:x1];hh=sub.shape[0];low=sub[int(hh*.88):]
        fx=np.where(low)[1].mean()
        out[r][c]=(fr,fx)
    return out
