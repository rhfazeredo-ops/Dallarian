from cena_lp import *
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,1.3,(0,0,.8),500,30); K=Image.new('RGB',(3000,1000),(104,120,104))
for i,f in enumerate((0,3,5,8,11,16)):
    for j,g in enumerate((-60,20)): h.quadro('Jog_Fwd_Loop',f); aplica(P,O,h.T); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/p.png'); K.paste(q,(i*500,j*500),q)
K.save('/tmp/s.png')
