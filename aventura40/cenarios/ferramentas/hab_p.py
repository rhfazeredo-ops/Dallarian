# refaz só as colunas pedidas da folha de habilidades: HEROI=thrc python3 hab_p.py v
import sys; QS=sys.argv[1]; s=open('hab.py').read(); a="W=Image.new('RGBA',(PX*12,PX*2*len(DS)))\nfor n,f in enumerate(F):\n"; assert a in s
exec(s.replace(a,"W=Image.open(NOME+'_hab.png').convert('RGBA')\nfor n,f in enumerate(F):\n    if f[0] not in QS: continue\n"))
