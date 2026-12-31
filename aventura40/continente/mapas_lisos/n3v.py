import sys; sys.path.insert(0,'/home/claude/t')
from base import *
t=T('paladino','ribeira',porta=8824)
t.J("voa('grifo','ribeira','cidade')"); 
for w in(1500,2500,3500,5000): t.W(w); t.foto(); print(t.J("[id,VOO&&VOO.f]"))
t.folha('/tmp/N3v.png'); t.fim()
