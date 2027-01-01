import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','garganta',porta=8841); t.W(1500); t.J("document.querySelectorAll('#ac,#hb,#joy,#cr').forEach(e=>e.style.visibility='hidden')"); L=[]
for k in('grifo','hipogrifo','manticora'):
    t.J("(async()=>{await folha('%s_v');await folha('%s_v_f')})()"%(k,k))
    t.J("""(()=>{pausa=true;const b='%s_v',c=CEL[b];des();g.fillStyle='#7a966b';g.fillRect(0,0,VW,VH);[1,2,3,5,6].forEach((d,i)=>[3,5].forEach((q,j)=>cavaleiro(b,c,c[2],q,d,70+i*115,100+j*110,0,b)))})()"""%k); t.foto(); L.append(t.A[-1])
W=Image.new('RGB',(1688,780*3)); [W.paste(Image.open(x).convert('RGB'),(0,i*780)) for i,x in enumerate(L)]; W.resize((1266,1755),1).save('/tmp/VO.png'); t.fim()
