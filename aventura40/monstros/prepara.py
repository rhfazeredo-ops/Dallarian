# copia as fontes antigas (gente/) para mobs5/src trocando as formas lisas por facetadas e a foto pixelada pela lisa (liso.py)
import glob,os,re,shutil
S='/home/claude/gente/'; D='/home/claude/mobs5/src/'
for f in glob.glob(S+'*.py')+glob.glob(S+'*.txt')+glob.glob(S+'cores*.json'):
    b=os.path.basename(f); s=open(f).read()
    if f.endswith('.py') and b not in('cena3d.py','pix.py'):
        s=s.replace('segments=20,ring_count=12','segments=8,ring_count=6').replace('segments=16,ring_count=10','segments=8,ring_count=6').replace('primitive_cone_add(vertices=n,','primitive_cone_add(vertices=min(n,6),').replace('shade_smooth()','shade_flat()')
    if b=='montaria.py': s=s.replace('def funde(','from liso import funde5 as _f5\ndef funde(pinta=None,k=.045,h=.021,capas=()): _f5(globals(),pinta,capas)\ndef funde_velha(')
    if b=='pix.py': s+='\nfrom liso import leve5 as leve\n'
    if b=='chefes.py': s=s.replace('PXS.get(NOME,320)','(PXS.get(NOME,320)+int(__import__("os").environ.get("MAIS","0")))')   # MAIS=80: célula maior para quem encosta no alto
    open(D+b,'w').write(s)
