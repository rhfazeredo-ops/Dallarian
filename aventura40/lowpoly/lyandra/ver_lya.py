import sys; from cena_lya import *
if 'at' in sys.argv: D.salva(D.atlas()).save(AQUI+'atlas.png')
sc=cena(); P=D.monta(); R,O=blender(P); aplica(P,O,T0()); sc.render.film_transparent=True; bg=(104,120,104)
def tira(l,alvo,px,e,A,arq=None):
    cam(sc,l,alvo,px,e); I=Image.new('RGB',(px*len(A),px),bg)
    for i,a in enumerate(A): R.rotation_euler=(0,0,math.radians(a)); q=C3.foto(sc,'/tmp/lp.png'); I.paste(q,(i*px,0),q)
    if arq: I.save(arq)
    return I
if 'corpo' in sys.argv: tira(2.05,(0,0,.95),640,4,(0,30,90,180),'/tmp/lya_c.png')
if 'cab' in sys.argv: tira(.84,(0,.05,1.56),640,0,(0,35,90,180),'/tmp/lya_h.png')
if 'rosto' in sys.argv:
    I=tira(.42,(0,0,1.66),900,0,(0,30)); I.save('/tmp/lya_r.png')
