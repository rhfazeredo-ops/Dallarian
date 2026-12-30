# junta os quadros de gera.py em folhas compactas (<= 4096) + tabela lpt.js.  python3 junta.py [dal lya]
import json,os,sys,glob; from PIL import Image; import numpy as np
from gera_cfg import CLP,CEL,AX,AY
M='/home/claude/mundo40/'; K=2.5; NM=dict(dal='pal0',lya='lya0'); T={}
def grava(im,nome):
    # 256 cores com alfa (pngquant), sem pontilhado: a arte e lisa e facetada
    import imagequant
    q=imagequant.quantize_pil_image(im,dithering_level=0.25,max_colors=256,max_quality=100); q.save(M+nome+'.png',optimize=True); b=np.array(q.convert('RGBA')).astype(int); a=np.array(im).astype(int); k=a[...,3]>200; e=np.abs(a-b)[k][:,:3]; print(nome,im.size,round(im.width*im.height/1e6,1),'Mpx',os.path.getsize(M+nome+'.png')//1000,'KB  erro medio',round(e.mean(),2),'p99',np.percentile(e,99))
for h in ('dal','lya'):
    Q=f'/home/claude/jogo_lp/q/{h}/'; F=[]
    for n,q in CLP.items():
        for i in range(q):
            for d in range(8):
                f=f'{Q}{n}_{i}_{d}.png'
                if not os.path.exists(f): assert '--parcial' in sys.argv,f; continue
                im=Image.open(f).convert('RGBA'); a=np.array(im); a[a[...,3]<5]=0; ys,xs=np.where(a[...,3]>0); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
                assert x0>0 and y0>0 and x1<im.width and y1<im.height,('cortado',f)
                F.append((n,i,d,Image.fromarray(a[y0:y1,x0:x1]),int(x0-AX*K),int(y0-AY*K)))
    P={}; 
    for pg,flt in(('',lambda n:n in('parado','correr','g1','g2')),('_hab',lambda n:n[0] in'hv'),('_sela',lambda n:n=='sela')):
        L=sorted([f for f in F if flt(f[0])],key=lambda f:-f[3].height); ar=sum((f[3].width+2)*(f[3].height+2) for f in L); W=min(4096,max(700,int((ar*1.04)**.5)))
        x=y=al=0; pos=[]
        for f in L:
            w,hh=f[3].size
            if x+w+2>W: x=0; y+=al; al=0
            pos.append((x+1,y+1)); x+=w+2; al=max(al,hh+2)
        H=y+al; assert H<=4096,(h,pg,W,H); S=Image.new('RGBA',(W,H))
        for f,(X,Y) in zip(L,pos): S.paste(f[3],(X,Y)); P[f'{f[0]}_{f[1]}_{f[2]}']=[X,Y,*f[3].size,f[4],f[5],NM[h]+pg]
        grava(S,NM[h]+pg)
    pj=f'{Q}pt_0_t.json'; pt=json.load(open(pj)) if os.path.exists(pj) else {}
    pt={k:[v[0],v[1],v[3],v[4]] for k,v in pt.items() if k[0] in'gh'}
    T[NM[h]]=dict(c=P,t=pt)
s='// Feito por jogo_lp/junta.py: onde está cada quadro dos heróis low poly nas folhas e onde fica a ponta e o meio da arma\nconst LPT={};{const T='+json.dumps(T,separators=(',',':'))+';\nfor(const n in T){const k={...T[n],pg:n};LPT[n]=k;LPT[n+"_hab"]={...k,pg:n+"_hab",pai:k};LPT[n+"_sela"]={c:k.c,t:k.t,pg:n+"_sela",sela:1}}}\n'
p='/home/claude/fx3d/pecas.json'
if os.path.exists(p):
    J=json.load(open(p)); N=dict(leao='lp_leao',martelo='lp_martelo',asas_sol='lp_asas_sol',asas_fenix='lp_asas_fenix',fenix='lp_fenix',escudo_luz='lp_escudo'); [grava(Image.open('/home/claude/fx3d/'+v['arquivo']).convert('RGBA'),N[k]) for k,v in J.items()]; s+='const LPP='+json.dumps({N[k]:dict(c=v['celula'],a=v['ancora']) for k,v in J.items()})+';\n'
open(M+'lpt.js','w').write(s); print('tabela',len(s)//1000,'KB')
