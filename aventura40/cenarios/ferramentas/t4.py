import sys; sys.path.insert(0,'/home/claude/t')
from base import T
for c in ('orc','sacerdotisa'):
    t=T(c,'ribeira',{'dsc':900}); t.J("(()=>{const o=M.portas.find(p=>p[2]==='taverna');S.volta={m:id,x:o[0],y:o[1]+10,q:['rosalva']};vai('i_taverna')})()"); t.W(3500)
    print(t.J("JSON.stringify([bancos().map(b=>[b.x|0,b.y|0]),NP.map(n=>[n.x|0,n.y|0])])"))
    n=t.J("bancos().filter(s=>!NP.some(n=>Math.hypot(n.x-s.x,n.y-s.y)<38)).length"); print(n)
    for i in range(min(n,2)): t.J(f"senta(bancos().filter(s=>!NP.some(n=>Math.hypot(n.x-s.x,n.y-s.y)<38))[{i*(n-1)}])"); t.W(700); t.foto()
    t.er and print(t.er); t.folha('/tmp/FT_%s.png'%c); t.fim()
