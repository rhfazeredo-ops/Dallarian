from cena_lp import *; import cabeca as K
sc=cena(); ca,o,h=K.monta_cabeca(); P=dict(ca=ca,ol=o,orr=o.esp(),h=h); R,O=blender(P); sc.render.film_transparent=True; c=(0,.03,1.425+.14); cam(sc,.52,c,560,0); I=Image.new('RGB',(2240,1120),(98,98,98))
for i,a in enumerate((0,40,90,180)): R.rotation_euler=(0,0,math.radians(a)); q=C3.foto(sc,'/tmp/p.png'); I.paste(q,(i*560,0),q)
r=Image.open('/mnt/user-data/uploads/a973e830-image.png').convert('RGB')
for i,b in enumerate(((90,0,732,492),(790,0,1432,492),(60,492,702,984),(812,492,1454,984))): I.paste(r.crop(b).resize((560,429)),(i*560,600))
I.save('/tmp/v.png')
