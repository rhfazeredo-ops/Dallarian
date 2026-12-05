"""Monta a arte da Guilda (pixel art) a partir das folhas do ChatGPT: atlas de móveis/NPCs + tiles de chão/parede."""
import sys,json,numpy as np;sys.path.insert(0,'.')
from pixelar import *
from PIL import Image
J='/home/claude/dallarian/papel/jogo/'
NOMES={'A':[['g_balcao_e','g_balcao_m','g_balcao_d','g_quadro'],['g_estante','g_estante_baixa','g_poltrona','g_mesa_leitura'],['g_janela','g_luminaria','g_globo','g_bau_tranca'],['g_tapete','g_trofeu_lobo','g_armario_armas','g_corda']],
 'B':[['b_balcao_e','b_balcao_m','b_balcao_d','b_barril_torneira'],['b_prateleira','b_lareira','b_mesa_redonda','b_mesa_comprida'],['b_banco','b_barril','b_caixotes','b_cesto_paes'],['b_candelabro','b_tocha','b_estandarte','b_vaso']],
 'N':[['n_bartolo','n_vesna','n_lina','n_abaco'],['n_bardo','n_ivi','n_clandestino','n_fregues']]}
SRC={'A':('/mnt/user-data/uploads/1d5e6b4d-image.png',4,4,.15),'B':('/mnt/user-data/uploads/d4a518d2-image.png',4,4,.15),'N':('/mnt/user-data/uploads/676c2464-image.png',4,2,.113)}
spr={}
for grupo in ['AB','N']:
    ims,ks=[],[]
    for g in grupo:
        src,c,r,f=SRC[g];o=recortes(src,c,r)
        for (rr,cc),im in o.items(): ims.append(pixelar(im,f));ks.append(NOMES[g][rr][cc])
    ims=paleta(ims,64 if grupo=='AB' else 48)
    for k,im in zip(ks,ims): spr[k]=im.resize((im.width*UP,im.height*UP),Image.NEAREST)
# tiles: 4x4 células de 2x2 quadrados (40 px) -> 160 px
T=Image.open('/mnt/user-data/uploads/5321d978-image.png').convert('RGBA');cw=T.width/4
cel=[]
for r in range(4):
    for c in range(4):
        im=T.crop((int(c*cw)+6,int(r*cw)+6,int((c+1)*cw)-6,int((r+1)*cw)-6)).resize((40,40),Image.BOX);cel.append(im)
cel=paleta(cel,40);G=Image.new('RGBA',(640,640))
for i,im in enumerate(cel):G.paste(im.resize((160,160),Image.NEAREST),((i%4)*160,(i//4)*160))
G.save(J+'art/guilda_tiles.webp',lossless=True,method=6)
for i,k in [(8,'g_escada_desce'),(9,'g_escada_sobe'),(13,'g_porta_dupla')]:spr[k]=cel[i].resize((160,160),Image.NEAREST)
# empacota numa página nova do atlas
cat=json.load(open(J+'art/catalog.json'));pg=len(cat['pages'])
W=2048;x=y=rh=0;atl=Image.new('RGBA',(W,2048));pos={}
for k in sorted(spr,key=lambda k:-spr[k].height):
    im=spr[k]
    if x+im.width>W:x=0;y+=rh+4;rh=0
    atl.paste(im,(x,y));pos[k]=[pg,x,y,im.width,im.height];x+=im.width+4;rh=max(rh,im.height)
atl=atl.crop((0,0,W,y+rh+4));atl.save(J+'art/atlas9.webp',lossless=True,method=6)
cat['pages']=[p for p in cat['pages'] if p!='art/atlas9.webp'];cat['pages'].append('art/atlas9.webp')
for k,p in pos.items():
    p[0]=len(cat['pages'])-1;cat['sprites'][k]={'ppt':PPT*UP,'px':1,'f':[p]*(4 if k.startswith('n_') else 1)}
json.dump(cat,open(J+'art/catalog.json','w'),separators=(',',':'))
# prévia
pv=Image.new('RGBA',(atl.width,atl.height),(40,30,24,255));pv.alpha_composite(atl);pv.convert('RGB').save('/tmp/gd/atlas9.png')
G.convert('RGB').save('/tmp/gd/tiles.png');print(atl.size,len(pos))
