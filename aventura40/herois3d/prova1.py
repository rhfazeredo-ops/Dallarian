import os,sys; from corpo import *
from cena6 import Cena; from PIL import Image
B=globals()[os.environ.get('B','HOMEM')]; g=Gente(B,cache=os.environ.get('B','HOMEM')); g.nu(lambda C:['pele']*len(C)); g.fecha(); g.sombra(24); print(len(g.F),'faces',g.ossos)
c=Cena(g,{'pele':(232,176,132)}); c.poe(g.V); W=Image.new('RGB',(1500,700)); 
for i,a in enumerate((0,40,90,180)):
    c.gira(a); c.olha(2.05 if i!=2 else 2.05,(0,0,.92),8,520,520); im=c.cor(520,520,am=12); W.paste(im.crop((75,0,445,520)) if i else im.crop((0,0,520,520)).resize((370,370)),(i*374,0))
W.crop((0,0,1500,520)).save('/tmp/hh.png')
