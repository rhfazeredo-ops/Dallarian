from cena_lya import *
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; K=Image.new('RGB',(2400,1200),(104,120,104))
for i,(ac,f,g,l,al,e) in enumerate((('Parado',0,-20,1.0,(0,-.05,1.5),30),('Parado',0,150,1.3,(0,-.05,1.35),25),('GolpeLado',19,-15,1.1,(0,-.05,.4),12),('Correr',10,40,1.1,(0,0,.85),12),('Correr',22,-60,1.1,(0,0,.85),12),('GolpeCima',24,30,1.5,(0,-.2,.8),12),('GolpeCima',15,-90,1.5,(0,0,1.3),12),('GolpeLado',15,160,1.5,(0,0,1.1),20))):
    aplica(P,O,h.quadro(ac,f)); cam(sc,l,al,600,e); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/lp.png'); K.paste(q,(i%4*600,i//4*600),q)
K.save('/tmp/lya_p.png')
