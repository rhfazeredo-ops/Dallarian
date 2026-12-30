# prova dos golpes + detector: cabo e cabeca do martelo nao podem entrar no corpo
from cena_lp import *; from mathutils.bvhtree import BVHTree
sc=cena(); P,h=monta(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,2.9,(0,-.15,.95),380,25)
CORPO=[n for n in P if n.split('_')[0] in('tronco','saia','cabeca','cabelo','perna','bota','ombreira','cachecol','cinto','joelheira')]
cabo=[V(0,0,z) for z in np.arange(-.44,.60,.03)]; cb=[V(x,y,.68+z) for x in(-.2,0,.2) for y in(-.11,.11) for z in(-.12,0,.12)]
def testa(ac,fs,fala=1):
    tot=0
    for f in fs:
        h.quadro(ac,f); aplica(P,O,h.T); A,t=h.T['MART']; ruim={}
        for n in CORPO:
            me=O[n].data; bv=BVHTree.FromPolygons([v.co[:] for v in me.vertices],[p.vertices[:] for p in me.polygons])
            for nome,pts in(('cabo',cabo),('cabeca',cb)):
                for q in pts:
                    w=A@q+t; c,nn,i,d=bv.find_nearest(Vector(w))
                    if c is not None and (Vector(w)-c).dot(nn)<0 and d>.015 and all(bv.ray_cast(Vector(w),Vector(k))[0] is not None for k in((1,.1,.05),(-1,.1,.05),(.05,1,.1),(.05,-1,.1))): ruim[(nome,n)]=max(ruim.get((nome,n),0),round(d,3))
        zm=min((A@q+t)[2] for q in cb); 
        if ruim or zm<-.012: tot+=1; print(ac,round(f,1),ruim,'chao %.2f'%zm if zm<-.012 else '')
    print(ac,'quadros com problema:',tot,'de',len(fs))
if __name__=='__main__':
    for ac in GOLPES: testa(ac,range(0,FIM[ac]+1))
    testa('Idle_Loop',range(0,60,6)); testa('Jog_Fwd_Loop',range(0,24,2))
    K=Image.new('RGB',(3040,1520),(104,120,104))
    for j,ac in enumerate(GOLPES):
        for i,f in enumerate(((0,5,9,12,14,17,24,29) if j==0 else (0,6,11,17,20,21,22,34))):
            h.quadro(ac,f); aplica(P,O,h.T)
            for k,g in enumerate((-20,60)): R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/p.png'); K.paste(q,(i*380,(j*2+k)*380),q)
    K.save('/tmp/g.png'); K.crop((0,0,3040,1520)).save('/home/claude/saida/dallarian_golpes.png')
