import sys; from poses import *
sc=cena(); R,O=BL(); sc.render.film_transparent=True; cam(sc,3.1,(0,0,1.0),330,40)
L=sys.argv[1].split(',') if len(sys.argv)>1 else ['h2','h3','h4','h5','h6','sela']; C=8; K=Image.new('RGB',(330*C,330*len(L)),(92,130,72))
for j,n in enumerate(L):
    for i in range(C):
        if n=='sela': x,g=0,i*45
        else: x=i/(C-1) if n!='h5' else i/C; g=-25 if n!='h5' else (i*40)
        aplica(P,O,clip(n,x)); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,f'/tmp/pv{HERO}.png'); K.paste(q,(i*330,j*330),q)
K.save(f'/tmp/poses_{HERO}.png')
