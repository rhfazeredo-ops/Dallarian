"""python3 prova_c6.py  -> /tmp/m6_v_<chave>.png (lado e 3/4 a 40 graus) da variante VAR6 e das irmas que so mudam de cor. arg 'g' = 2 quadros de galope"""
import cavalos6 as B; from base6 import *; from cena6 import *
g='g' in sys.argv; p=B.monta(); p.sombra(); us=set(p.C); print(B.VAR,'tri',sum(len(f)-2 for f in p.F),'classes',len(us),sorted(us-set(B.CORES)),flush=True); s=Cena(p,B.CORES); ks=[k for k in B.TODAS if B.ESTILO(k)==B.EST] if 't' in sys.argv else [B.VAR]
w,h=620,520
def par(q,f,mo):
    V,_,_=B.quadro(p,f,mo); s.poe(V); W=Image.new('RGB',(w*2,h)); L=[]
    for i,(a,e,l,al) in enumerate(((90,3,2.5,(.0,0,.82)) if mo=='corre' else (90,3,2.25,(.16,0,.80)),(48,40,2.25,(.05,0,.66)))): s.gira(a); s.olha(l,al,e,w,h); L.append((a,e,l,al))
    return L
for k in ks:
    s.cores=B.cores(k); fs=[(.03,'corre'),(.53,'corre'),(.8,'corre')] if g else [(0,'para')]; W=Image.new('RGB',(w*2,h*len(fs)))
    for j,(f,mo) in enumerate(fs):
        V,_,_=B.quadro(p,f,mo); s.poe(V)
        for i,(a,e,l,al) in enumerate(((90,3,2.85 if g else 2.25,(-.1 if g else .16,0,.86)),(48,40,2.5 if g else 2.2,(.0,0,.72)))): s.gira(a); s.olha(l,al,e,w,h); W.paste(s.cor(w,h,32),(i*w,j*h))
    W.save(f'/tmp/m6_v_{k}{"_g" if g else ""}.png')
