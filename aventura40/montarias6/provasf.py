"""provas dos felinos: FEL=<chave> python3 provasf.py vistas|galope|cab|uma"""
import sys; from felino6 import *; import felino6 as FF; from cena6 import *; from PIL import ImageDraw
q=sys.argv[1]; p=monta(); p.sombra(); print('faces base',len(p.base[1]),'com recorte',len(p.F),'classes',len(set(p.C)),flush=True); s=Cena(p,CORES)
if q=='vistas':
    V,_,_=quadro(p,0,'para'); s.poe(V); w,h=int(700),int(560); W=Image.new('RGB',(w*3,h*2)); top=.64 if LEAO else .60; kk=1.24 if LEAO else 1.10
    for i,(g,e,l,al) in enumerate(((90,4,2.2,(.16,0,top)),(0,4,1.55,(0,0,top)),(48,12,1.95,(0,0,top)),(180,8,1.7,(0,0,top)),(222,18,2.1,(0,0,top)),(48,40,2.1,(0,0,.52)))): s.gira(g); s.olha(l*kk,al,e,w,h); W.paste(s.cor(w,h,64),((i%3)*w,(i//3)*h))
    W.save(f'/tmp/m6f_v_{CHAVE}.png')
if q=='galope':
    w,h=640,400; W=Image.new('RGB',(w*4,h*2)); g=float(sys.argv[2]) if len(sys.argv)>2 else 90
    for i in range(8):
        V,_,inf=quadro(p,(i+.25)/8,'corre'); s.poe(V); s.gira(g); s.olha(3.05,(-.14,0,.62),2 if g==90 else 14,w,h); im=s.cor(w,h,64); d=ImageDraw.Draw(im); y=h/2+.62*w/3.05
        if g==90: d.line([(0,y),(w,y)],fill=(60,74,52),width=2)
        d.text((8,8),'%d  '%(i+1)+' '.join(k for k in inf if inf[k]['ap']),fill=(20,24,18)); W.paste(im,((i%4)*w,(i//4)*h))
    W.save(f'/tmp/m6f_g_{CHAVE}.png')
if q=='mini':
    w,h=620,480; W=Image.new('RGB',(w*3,h*2))
    for i,(f,mo,g,e,l,al) in enumerate(((0,'para',90,4,2.3,(.1,0,.66)),(0,'para',20,10,1.9,(0,0,.66)),(0,'para',150,30,2.1,(0,0,.6)),(.03,'corre',60,14,2.7,(-.05,0,.6)),(.531,'corre',60,14,2.7,(-.05,0,.6)),(.281,'corre',45,40,2.6,(0,0,.5)))): V,_,_=quadro(p,f,mo); s.poe(V); s.gira(g); s.olha(l,al,e,w,h); W.paste(s.cor(w,h,32),((i%3)*w,(i//3)*h))
    W.save(f'/tmp/m6f_m_{CHAVE}.png')
if q=='anca':   # pata traseira recolhida, nas direcoes do jogo
    w,h=560,420; W=Image.new('RGB',(w*4,h*2))
    for i,(k,g) in enumerate(((2,45),(4,45),(6,45),(8,45),(2,90),(4,90),(5,90),(6,270))): V,_,_=quadro(p,(k+.25)/8 if k<8 else 0,'corre' if k<8 else 'para'); s.poe(V); s.gira(g); s.olha(2.7,(-.05,0,.55),40,w,h); W.paste(s.cor(w,h,32),((i%4)*w,(i//4)*h))
    W.save(f'/tmp/m6f_a_{CHAVE}.png')
if q=='cab':
    V,_,_=quadro(p,0,'para'); s.poe(V); w=h=640; W=Image.new('RGB',(w*3,h))
    for i,(g,e) in enumerate(((90,4),(0,8),(42,18))): s.gira(g); o=Vector((0,(HC[0]+.02)*1.24,0)); o.rotate(s.R.rotation_euler); s.olha(.95 if LEAO else .75,(o.x,o.y,(HC[1]-.03)*1.24),e,w,h); W.paste(s.cor(w,h,64),(i*w,0))
    W.save(f'/tmp/m6f_c_{CHAVE}.png')
import os; os._exit(0)
