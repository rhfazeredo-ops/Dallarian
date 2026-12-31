import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','ribeira',porta=8823,extra=dict(voos=1))
t.J("abreLocal()"); t.W(1200); t.foto(); t.J("[...document.querySelectorAll('button')].filter(b=>b.textContent==='Fechar').forEach(b=>b.click())"); t.W(500)
try: print(t.J("(()=>{try{const v=Object.keys(B.voo||{}).slice(0,5);voa('cidade');return 'ok '+v}catch(e){return ''+e}})()"))
except Exception as e: print(e)
t.W(2500); t.foto(); t.W(3000); t.foto()
for m in('dg_covil','i_taverna'):
    t.J(f"VOO=null;vai('{m}',{{}})"); t.W(6000); t.J("PASSA(.3)"); t.W(500); t.foto()
t.J("vai('floresta',{})"); t.W(6000); t.J("(()=>{const a=ANJO;[P.x,P.y]=perto(a.x+30,a.y+60);PASSA(.3)})()"); t.W(500); t.foto()
t.folha('/tmp/N3c.png'); t.fim()
