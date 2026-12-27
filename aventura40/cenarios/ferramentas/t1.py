import sys; sys.path.insert(0,'/home/claude/t')
from base import T
t=T('xama','ribeira'); print(t.J("JSON.stringify([id,CLASSE,M.srv&&M.srv.map(s=>[s.s,Math.round(s.x),Math.round(s.y)])])"))
t.foto(); t.J("(()=>{const s=M.srv[0];[P.x,P.y]=perto(s.x,s.y+90)})()"); t.W(700); t.foto()
t.J("(()=>{const s=M.srv.find(s=>s.s==='ferreiro');[P.x,P.y]=perto(s.x,s.y+90)})()"); t.W(700); t.foto()
t.J("(()=>{const s=M.srv.find(s=>s.s==='pocao');[P.x,P.y]=perto(s.x,s.y+90)})()"); t.W(700); t.foto()
t.J("abreLocal()"); t.W(700); t.foto(); t.J("fechaLocal()"); t.J("P.lv=30;P.cd.fill(0);golpe(2);PASSA(1.2);pausa=true"); t.foto(); t.folha(); t.fim()
