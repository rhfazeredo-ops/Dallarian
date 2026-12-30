# confere emenda com Parado, joelho para a frente do pe, cabelo x corpo e tamanho no jogo
from golpes_lya import *
a=h.quadro('Parado',0); a={k:(v[0].copy(),np.array(v[1])) for k,v in a.items()}
for ac in GOLPES:
    for f in(0,FIM[ac]): b=h.quadro(ac,f); print(ac,f,'diferenca para Parado %.5f'%max(max(abs(a[k][0]-b[k][0]).max(),abs(a[k][1]-b[k][1]).max()) for k in a))
    m=9
    for f in range(FIM[ac]+1):
        h.quadro(ac,f)
        for l in'lr': q,j,p,t=[h.p(b+l,h.J[b+l][0]) for b in('thigh_','calf_','foot_','ball_')]; d=un((t-p)*V(1,1,0)); m=min(m,(j-(q+p)/2)@d)
    print(ac,'joelho a frente (min) %.3f'%m)
for ac,fs in(('Parado',[0]),('Correr',range(0,24,3)),('GolpeLado',range(0,36,3)),('GolpeCima',range(0,42,3))):
    r={}
    for f in fs:
        T=h.quadro(ac,f); W={n:mundo(P[n],T) for n in P}; bv={n:BVHTree.FromPolygons([Vector(p) for p in W[n]],P[n].F) for n in W}
        for n in('tronco','ombreira_l','ombreira_r','tira_l','tira_r','braco_l','braco_r','bracelete_r','gola'): o=len(bv['cabelo'].overlap(bv[n])); r[n]=max(r.get(n,0),o)
    print('cabelo x corpo',ac,{k:v for k,v in r.items() if v})
sc=cena(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,2.6,(0,0,.85),300,40); I=Image.new('RGB',(1500,300),(104,130,84))
for i,(ac,f,g) in enumerate((('Parado',0,-25),('Correr',10,40),('GolpeLado',17,0),('GolpeCima',18,30),('Parado',0,155))): aplica(P,O,h.quadro(ac,f)); R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/lp.png'); I.paste(q,(i*300,0),q)
I.save('/tmp/lya_j.png')
