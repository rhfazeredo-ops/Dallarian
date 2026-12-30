# detector: triangulo contra triangulo (espada e escudo x corpo) em todos os quadros; e folha de poses
import sys; from cena_lya import *; from mathutils.bvhtree import BVHTree
P,h=monta(); CORPO=[n for n in P if n.split('_')[0] in('tronco','quadril','saia','aba','cabeca','cabelo','perna','bota','ombreira','cinto','gola','orelha','tira','braco')]
def mundo(m,T): N=np.zeros((len(m.P),3)); [N.__setitem__(i,sum(w*(T[b][0]@p+T[b][1]) for b,w in q)) for i,(p,q) in enumerate(zip(m.P,m.B))]; return N
def testa(ac,fs,fala=1):
    tot=0
    for f in fs:
        T=h.quadro(ac,f); W={n:mundo(P[n],T) for n in CORPO+['espada','escudo','mao_l','bracelete_l']}; bv={n:BVHTree.FromPolygons([Vector(p) for p in W[n]],P[n].F) for n in W}; r={}
        for a in('espada','escudo'):
            for n in CORPO+(['escudo','mao_l','bracelete_l'] if a=='espada' else []):
                if a=='escudo' and n=='braco_l' or a=='espada' and n=='braco_r': continue
                o=len(bv[a].overlap(bv[n])); 
                if o: r[a+'>'+n]=o
        zm=min(W['espada'][:,2].min(),W['escudo'][:,2].min())
        if r or zm<.01: tot+=1; print(ac,round(f,1),r,'chao %.2f'%zm if zm<.01 else '') if fala else 0
    print(ac,'quadros com problema:',tot,'de',len(fs),flush=True); return tot
if __name__=='__main__':
    if 'foto' not in sys.argv:
        testa('Parado',range(0,60,4)); testa('Correr',range(24)); [testa(ac,range(FIM[ac]+1)) for ac in GOLPES]
        for ac in('GolpeLado','GolpeCima','Correr'):   # ritmo da ponta da lamina e do escudo
            X=[];Y=[]
            for f in range((FIM.get(ac) or 24)+1): T=h.quadro(ac,f); X.append(T['ESPADA'][0]@V(0,0,.86)+T['ESPADA'][1]); Y.append(T['ESCUDO'][1])
            print(ac,'ponta',np.linalg.norm(np.diff(X,axis=0),axis=1).round(2),'\n  escudo',np.linalg.norm(np.diff(Y,axis=0),axis=1).round(2))
    else:
        sc=cena(); R,O=blender(P); sc.render.film_transparent=True; cam(sc,2.5,(0,-.12,.98),400,14); L=[('Parado',0),('Correr',4),('Correr',10),('Correr',16),('Correr',22)]; G1=[('GolpeLado',f) for f in(5,10,13,15,17,19,24,29)]; G2=[('GolpeCima',f) for f in(5,10,15,18,20,22,24,35)]
        for nome,S_ in(('a',L),('l',G1),('c',G2)):
            I=Image.new('RGB',(400*len(S_),800),(104,120,104))
            for i,(ac,f) in enumerate(S_):
                aplica(P,O,h.quadro(ac,f))
                for k,g in enumerate((-15,60)): R.rotation_euler=(0,0,math.radians(g)); q=C3.foto(sc,'/tmp/lp.png'); I.paste(q,(i*400,k*400),q)
            I.save(f'/tmp/lya_g{nome}.png')
