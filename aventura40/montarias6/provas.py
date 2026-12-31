import sys; from cavalo6 import *; from cena6 import *; from PIL import ImageDraw
q=sys.argv[1]; p=monta(); p.sombra(); print('tri',sum(len(f)-2 for f in p.F),'classes',len(set(p.C)),flush=True); s=Cena(p,CORES)
if q=='vistas':
    z=float(sys.argv[2]) if len(sys.argv)>2 else 1; V,_,_=quadro(p,0,'para'); s.poe(V); w,h=int(700*z),int(620*z); W=Image.new('RGB',(w*3,h*2))
    for i,(g,e,l,al) in enumerate(((90,4,2.2,(.22,0,.74)),(0,4,2.0,(0,0,.74)),(48,12,2.1,(0,0,.74)),(180,4,2.0,(0,0,.74)),(222,18,2.1,(0,0,.74)),(48,40,2.1,(0,0,.68)))): s.gira(g); s.olha(l,al,e,w,h); W.paste(s.cor(w,h,72),((i%3)*w,(i//3)*h))
    W.save('/tmp/m6_cavalo_vistas.png')
if q=='galope':
    w,h=600,440; W=Image.new('RGB',(w*4,h*2)); g=ImageDraw.Draw(W)
    for i in range(8):
        V,_,inf=quadro(p,(i+.25)/8,'corre'); s.poe(V); s.gira(90); s.olha(2.95,(-.12,0,.80),2,w,h); im=s.cor(w,h,72); d=ImageDraw.Draw(im); y=h/2+.80*w/2.95; d.line([(0,y),(w,y)],fill=(60,74,52),width=2); d.text((8,8),'%d  '%(i+1)+' '.join(k for k in inf if inf[k]['ap']),fill=(20,24,18)); W.paste(im,((i%4)*w,(i//4)*h))
    W.save('/tmp/m6_cavalo_galope.png')
if q=='cab':
    V,_,_=quadro(p,0,'para'); s.poe(V); w=h=700; W=Image.new('RGB',(w*3,h))
    for i,(g,e) in enumerate(((90,4),(0,10),(45,20))): s.gira(g); r=math.radians(g); o=Vector((0,-.55*1.24,0)); o.rotate(s.R.rotation_euler); s.olha(.95,(o.x,o.y,1.13),e,w,h); W.paste(s.cor(w,h),(i*w,0))
    W.save('/tmp/m6_cab.png')
