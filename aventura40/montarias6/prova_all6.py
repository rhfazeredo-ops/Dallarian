"""/tmp/m6_cavalos.png (lado e 3/4 a 40 graus, parado) e /tmp/m6_cavalos_jogo.png (tamanho do jogo com cavaleiro). arg 1: 'r' renderiza as grandes antes"""
import os,sys,subprocess; os.environ.setdefault('VAR6','alazao')
from PIL import Image,ImageDraw
K=['castanho','alazao','negro','branco','real_branco','real_negro','real_ruivo','real_dourado','gor_negro','gor_claro','gor_rubro','gor_dourado','corcel_ouro','morto_roxo','morto_verde','morto_azul','morto_rubro']
if 'r' in sys.argv:
    for k in('alazao','negro','branco','real_branco','gor_negro','corcel_ouro','morto_roxo'): r=subprocess.run([sys.executable,'prova_c6.py','t'],env={**os.environ,'VAR6':k},capture_output=True,text=True); print(k,r.returncode,r.stderr[-300:],flush=True)
if 'm' in sys.argv:
    L=K[1:]; w,h=1100,470; W=Image.new('RGB',(w*2,(h+0)*8),(122,150,107)); D=ImageDraw.Draw(W)
    for i,k in enumerate(L): im=Image.open(f'/tmp/m6_v_{k}.png').resize((w,461),1); W.paste(im,((i%2)*w,(i//2)*h)); D.text(((i%2)*w+12,(i//2)*h+8),k,fill=(20,24,18),font_size=26)
    W.save('/tmp/m6_cavalos.png')
if 'j' in sys.argv:
    F=[]
    for k in K: subprocess.run([sys.executable,'jogo6.py',f'q/mt_{k}',f'mt_{k}','1,8',f'/tmp/m6_j_{k}.png'],check=True)
    S=315; cols=[1,2,3]; W=Image.new('RGB',((3*S+3*S+30)*2,17*230//2+230),(122,150,107)); D=ImageDraw.Draw(W)
    for i,k in enumerate(K):
        im=Image.open(f'/tmp/m6_j_{k}.png'); x0=(i%2)*(6*S+30); y0=(i//2)*230
        for r,l in enumerate((1,3)):   # linha 1 = novo galope, 3 = novo parado
            for j,d in enumerate(cols): W.paste(im.crop((90+S*d,S*l+70,90+S*d+S,S*l+300)),(x0+(r*3+j)*S,y0))
        D.text((x0+8,y0+6),k,fill=(20,24,18),font_size=24)
    W.save('/tmp/m6_cavalos_jogo.png')
