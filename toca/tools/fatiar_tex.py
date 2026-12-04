# Recorta as folhas de textura do dono (grade 4x4 com linhas pretas) em art/tex/<nome>.png.
# Superfícies saem quadradas (aparadas 3 px para tirar a linha); portas e janelas viram decalques com transparência.
import numpy as np,os
from PIL import Image
def fatiar(src,out,nomes,decal=()):
    a=np.asarray(Image.open(src).convert('RGB')).astype(int);H,W=a.shape[:2];os.makedirs(out,exist_ok=True)
    for k,nm in enumerate(nomes):
        r,c=divmod(k,4);q=a[r*H//4:(r+1)*H//4,c*W//4:(c+1)*W//4];dark=q.max(2)<30
        rows=np.where(dark.mean(1)<.6)[0];cols=np.where(dark.mean(0)<.6)[0];q=q[rows.min():rows.max()+1,cols.min():cols.max()+1]
        if nm in decal:
            m=q.max(2)>28;ys,xs=np.where(m);q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]
            img=Image.fromarray(np.dstack([q,np.where(q.max(2)>28,255,0)]).astype('uint8'),'RGBA')
        else:img=Image.fromarray(q[3:-3,3:-3].astype('uint8'),'RGB')
        img.save(f'{out}/{nm}.png')
fatiar('ref/tex_casas.png','art/tex',['tijolo','tabuas_v','metal_corrugado','concreto','telha','telhado_metal','reboco','papel_parede','piso_tabuas','piso_lajota','piso_concreto','escada','porta_madeira','porta_metal','janela','janela_quebrada'],decal=('porta_madeira','porta_metal','janela','janela_quebrada'))
fatiar('ref/tex_caixas.png','art/tex',['mil_topo','mil_frente','mil_lado','caixote_madeira','armario_frente','armario_lado','geladeira','comoda','bau_frente','bau_topo','ferramentas','maleta','barril_lado','barril_topo','estante','computador'])
fatiar('ref/tex_moveis.png','art/tex',['sofa_tecido','sofa_frente','cobertor','travesseiro','mesa_tampo','tapete','fogao_frente','fogao_topo','pia','bancada','tv','quadro','prateleira','porta_aberta','cortina','poster'],decal=('porta_aberta','cortina'))
import glob
for f in glob.glob('art/tex/*.png'):  # 128 px: leve para o celular
    i=Image.open(f);k=128/max(i.size);i=i.resize((max(1,round(i.width*k)),max(1,round(i.height*k))),Image.BOX);i.save(f,optimize=True)
