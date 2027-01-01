"""provas de canino e urso: CAN=/URS=<chave> python3 provasq.py canino|urso vistas|galope|mini|cab|t"""
import sys,importlib; from quad6 import *; from cena6 import *; from PIL import ImageDraw
B=importlib.import_module(sys.argv[1]+'6'); q=sys.argv[2]; CH=B.CHAVE; p=B.monta(); p.sombra(); print('faces base',len(p.base[1]),'com recorte',len(p.F),'classes',len(set(p.C)),'faltam cores',set(p.C)-set(B.CORES),flush=True); s=Cena(p,B.CORES); alt=getattr(B,'PROVA',(1.,.62)); kk,top=alt; am=int(sys.argv[3]) if len(sys.argv)>3 else 48
def folha(L,w,h,n,f,marca=0):
    W=Image.new('RGB',(w*n,h*((len(L)-1)//n+1)))
    for i,(fa,mo,g,e,l,al) in enumerate(L):
        V,_,inf=B.quadro(p,fa,mo); s.poe(V); s.gira(g); s.olha(l*kk,al,e,w,h); im=s.cor(w,h,am)
        if marca: d=ImageDraw.Draw(im); y=h/2+al[2]*w/(l*kk); (d.line([(0,y),(w,y)],fill=(60,74,52),width=2) if g==90 else None); d.text((8,8),'%d  '%(i+1)+' '.join(k for k in inf if inf[k]['ap']),fill=(20,24,18))
        W.paste(im,((i%n)*w,(i//n)*h))
    W.save(f); print(f,flush=True)
if q in('vistas','t'): folha([(0,'para',g,e,l,al) for g,e,l,al in((90,4,2.3,(.10,0,top)),(0,4,1.75,(0,0,top)),(48,12,2.05,(0,0,top)),(180,8,1.8,(0,0,top)),(222,18,2.2,(0,0,top)),(48,40,2.2,(0,0,.52)))],700,560,3,f'/tmp/m6q_v_{CH}.png')
if q in('galope','t'): folha([((i+.25)/8,'corre',90,2,3.1,(-.10,0,.62)) for i in range(8)],640,400,4,f'/tmp/m6q_g_{CH}.png',1)
if q=='mini': folha([(.03,'corre',60,14,2.7,(-.05,0,.6)),(.531,'corre',60,14,2.7,(-.05,0,.6)),(.281,'corre',45,40,2.6,(0,0,.5)),(0,'para',0,40,2.,(0,0,.5)),(.78,'corre',0,14,2.,(0,0,.6)),(.40,'corre',180,30,2.2,(0,0,.6))],620,480,3,f'/tmp/m6q_m_{CH}.png')
if q=='gal2': folha([((i+.25)/8,'corre',g,40,2.5,(0,0,.5)) for g in(45,90) for i in(2,3,4,5)],520,420,4,f'/tmp/m6q_x_{CH}.png')
if q=='lados': folha([(0,'para',90,4,2.3,(.10,0,top)),(0,'para',45,40,2.2,(0,0,.52))],900,700,2,f'/tmp/m6q_l_{CH}.png')
if q=='cab':
    w=h=640; W=Image.new('RGB',(w*3,h)); V,_,_=B.quadro(p,0,'para'); s.poe(V)
    for i,(g,e) in enumerate(((90,4),(0,8),(42,18))): s.gira(g); o=Vector((0,(B.K.HC[0]-.04)*1.24,0)); o.rotate(s.R.rotation_euler); s.olha(.95,(o.x,o.y,(B.K.HC[1]-.02)*1.24),e,w,h); W.paste(s.cor(w,h,am),(i*w,0))
    W.save(f'/tmp/m6q_c_{CH}.png')
import os; os._exit(0)
