# prova das pernas no golpe de cima: frente, 3/4, lado; mede dobra e desvio do joelho
from cena_lp import *
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,1.9,(0,-.1,.72),420,12); L=(0,11,17,20,22,30,36); K=Image.new('RGB',(420*len(L),1260),(104,120,104))
for i,f in enumerate(L):
    h.quadro('GolpeCima',f); aplica(P,O,h.T); t=''
    for l in'lr':
        q,j,p=[h.p(b+l,h.J[b+l][0]) for b in('thigh_','calf_','foot_')]; a=math.degrees(math.acos(np.clip(un(j-q)@un(p-j),-1,1))); m=(q+p)/2; t+=f' {l}: dobra {a:.0f} joelho {np.round(j-m,2)} quadril {np.round(q,2)} pe {np.round(p,2)}'
    print(f,t)
    for k,g in enumerate((0,45,90)): R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/p.png'); K.paste(q,(i*420,k*420),q)
K.save('/tmp/pr.png')
