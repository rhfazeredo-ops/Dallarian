# alinhamento das skins no provador: altura do topo da cabeça (sem chifre, chapéu ou cajado), largura e centro do corpo. Escreve skal.js. Skin nova: pôr aqui.
import json,glob,os,numpy as np
from PIL import Image
U='/home/claude/dallarian/aventura/jogo/img/ui/'
T=dict(arcano_carmesim=1,bruxo_carmesim=11,bruxo=9,bruxo_estrela=9,bruxo_ini=4,bruxo_negro=9,druida_bosque=1,druida=1,druida_estrela=1,druida_ini=1,druida_lua=10,feral=4,feral_lobo=2,feral_urso=4,gelo=3,gelo_cristal=1,gelo_ini=1,gelo_lua=11,gelo_neve=2,maga_carmesim=1,maga_ini=1,orc_carmesim=8,orc=1,orc_estrela=1,orc_furia=5,orc_ini=1,orc_ossos=8,paladina_carmesim=1,paladina_estrela=1,paladina_fenix=5,sacerdotisa_carmesim=9,sacerdotisa=2,sacerdotisa_ini=1,sacerdotisa_sol=1,xama=1,xama_estrela=1,xama_ini=1,xama_rino=8,sacerdotisa_rubi=2,sacerdotisa_cristal=1,maga_rubra=4,paladino_rei=6,paladina_aurora=1,paladina_eclipse=3,bruxo_lobo=7,orc_lava=3,feral_estrela=2,feral_gelo=8,gelo_coruja=1,bruxo_alcateia=9,maga_leal=1,orc_alcateia=1,sacerdotisa_coroa=5)
X=dict(paladino_estrela=1.1,paladino_ini=1.1,paladino_tita=1.08,paladino=.97,druida_lua=1.1,gelo_ini=1.05,gelo_neve=1.05,sacerdotisa_ini=1.05,xama_carmesim=1.04,orc_ferro=1.05,arcano_ini=1.07,arcano_carmesim=1.04,arqueiro_fenix=1.06,arqueiro_ini=1.06,paladina_ini=1.04,feral=1.03)
o={}
for f in sorted(glob.glob(U+'*_corpo.png')):
    k=os.path.basename(f)[:-10]; a=np.asarray(Image.open(f).convert('RGBA'))[...,3]>90; h,w=a.shape; m=a[int(h*.3):int(h*.75)]; c=np.array([np.median(np.where(r)[0]) for r in m if r.any()]).mean()/w; o[k]=[T.get(k,0),X.get(k,1),round(float(c),3),round(w/h,3)]
open('/home/claude/mundo40/skal.js','w').write('const SKAL='+json.dumps(o,separators=(',',':'))+';'); print(len(o),min(v[2] for v in o.values()),max(v[2] for v in o.values()))
