"""provas dos novos: <ENV> python3 provaa.py modulo q [amostras]   q = vistas | anim | fr:<lista>"""
import sys,importlib; from bichoa6 import *; from cena6 import *; from PIL import ImageDraw
B=importlib.import_module(sys.argv[1]+'6'); q=sys.argv[2]; am=int(sys.argv[3]) if len(sys.argv)>3 else 32; CH=B.CHAVE; suf='_v' if getattr(B,'VOA',0) else ''
p=B.monta(); p.sombra(); print('triangulos',sum(len(f)-2 for f in getattr(p,'base',(0,p.F))[1]),'com recorte',len(p.F),'classes',len(set(p.C)),'faltam',set(p.C)-set(B.CORES),flush=True); s=Cena(p,B.CORES,K0=getattr(B,'K0',1.2)); K=getattr(B,'K0',1.2)
def folha(L,w,h,n,f,marca=0):
    W=Image.new('RGB',(w*n,h*((len(L)-1)//n+1)))
    for i,(fa,mo,g,e,l,al) in enumerate(L):
        V,_,inf=B.quadro(p,fa,mo); s.poe(V); s.gira(g); s.olha(l,al,e,w,h); im=s.cor(w,h,am)
        if marca: d=ImageDraw.Draw(im); y=h/2+al[2]*w/l; (d.line([(0,y),(w,y)],fill=(60,74,52),width=2) if g==90 and mo!='voa' else None); d.text((8,8),'%d  '%(i+1)+' '.join(k for k in inf if inf[k].get('ap')),fill=(20,24,18),font_size=16)
        W.paste(im,((i%n)*w,(i//n)*h))
    W.save(f); print(f,W.size,flush=True)
if q=='vistas': folha(B.VISTAS,*B.VTAM,f'/tmp/m6a_v_{CH}{suf}.png')
if q=='anim': folha(B.ANIM,*B.ATAM,f'/tmp/m6a_a_{CH}{suf}.png',1)
if q=='cab': folha(B.CABV,560,560,3,f'/tmp/m6a_c_{CH}{suf}.png')
if q.startswith('x:'): folha(eval(q[2:]),620,480,3,f'/tmp/m6a_x_{CH}{suf}.png')
import os; os._exit(0)
