# abre todos os mapas do continente no jogo: erros, peça sem folha, tempo de quadro, herói preso
import sys; sys.path.insert(0,'/home/claude/t')
from base import *
L=open('/home/claude/mundo40/n3/mapas.txt').read().split(); t=T('paladino',L[0],porta=8822); R=[]
for m in L:
    t.J(f"vai('{m}',{{}})"); 
    for _ in range(40):
        t.W(300)
        if t.J("id")==m and not t.J("indo"): break
    r=t.J("(()=>{const f=[...new Set(M.pecas.map(p=>p[8]||'?'))].filter(k=>!I[k]);const a=performance.now();for(let i=0;i<5;i++){P.x+=0;des()}const d=(performance.now()-a)/5;return[id,f.join(),d|0,livre(P.x,P.y)?1:0,NP.length,MB.length,NP.filter(n=>!livre(n.x,n.y+2)&&!livre(n.x,n.y-6)).length]})()"); R.append(r)
    if r[1] or not r[3] or r[0]!=m: print('OLHAR',m,r)
print(len(R),'mapas; quadro médio',sum(r[2] for r in R)/len(R),'ms; pior',max(R,key=lambda r:r[2])); t.fim()
