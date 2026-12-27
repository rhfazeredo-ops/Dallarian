import sys; sys.path.insert(0,'/home/claude/t')
from base import T
t=T('paladino','ribeira',{'lv':80})
for a in sys.argv[2:]:
    m,*q=a.split(':'); t.J(f"vai('{m}')"); t.W(4500)
    if q: t.J(f"(()=>{{const p=M.portas.filter(p=>p[2]==='{q[0]}')[{q[1] if len(q)>1 else 0}];[P.x,P.y]=perto(p[0],p[1]+40)}})()"); t.W(700)
    t.foto()
t.folha(sys.argv[1],3,.75); t.fim()
