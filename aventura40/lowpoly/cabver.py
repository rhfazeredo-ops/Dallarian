from cena_lp import *; import cabeca as K
sc=cena(); ca,o,h=K.monta_cabeca(); P=dict(cabe=ca,ol=o,orr=o.esp(),cabelo=h); R,O=blender(P); sc.render.film_transparent=True; cam(sc,.52,(0,.03,1.565),560,0); I=Image.new('RGB',(2240,1120),(98,98,98))
r=Image.open('/mnt/user-data/uploads/a973e830-image.png').convert('RGB')
for i,(a,cx,cy) in enumerate(((0,411,244),(40,1155,244),(90,422,732),(180,1133,732))):
    R.rotation_euler=(0,0,math.radians(a)); q=C3.foto(sc,'/tmp/p.png'); I.paste(q,(i*560,0),q); m=265; c=Image.new('RGB',(530,530),(98,98,98)); y0=cy-m; c.paste(r.crop((cx-m,max(y0,0 if cy<400 else 495),cx+m,min(cy+m,495 if cy<400 else 1024))),(0,max(0,(0 if cy<400 else 495)-y0))); I.paste(c.resize((560,560),Image.LANCZOS),(i*560,560))
I.save('/tmp/v.png')
