"""Junta as provas dos felinos a partir das fotos do jogo (q/mt_*) e das vistas grandes (/tmp/m6f_*)."""
import json,numpy as np,subprocess; from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as E_
P='/home/claude/mont6/q/mt_'; BG=(122,150,107); NIV=(0,.5,1.); IDC=np.array([(a,b,c) for a in NIV for b in NIV for c in NIV][1:])*255
def foto(k,n):
    J=json.load(open(P+k+'/cl.json')); cc=np.array([J['cor'][c] for c in J['cl']],float); a=np.array(Image.open(f'{P}{k}/{n}.png').convert('RGBA')).astype(float); m=np.array(Image.open(f'{P}{k}/{n}_m.png').convert('RGBA')).astype(float); q=((m[...,None,:3]-IDC[None,None,:len(cc)])**2).sum(-1).argmin(-1); q=q[tuple(E_(m[...,3]<100,return_distances=False,return_indices=True))]; return Image.fromarray(np.dstack([np.clip(cc[q]*a[...,:3]/195,0,255),a[...,3]]).astype(np.uint8))
def pilha(fs,o):
    I=[Image.open(f).convert('RGB') for f in fs]; W=Image.new('RGB',(max(i.width for i in I),sum(i.height for i in I)+8),(0,0,0)); y=0
    for i in I: W.paste(i,(0,y)); y+=i.height+8
    W.save(o); print(o,W.size)
pilha(['/tmp/m6f_v_tigre_dourado.png','/tmp/m6f_v_leao_dourado.png'],'/tmp/m6_felinos_vistas.png'); pilha(['/tmp/m6f_g_tigre_dourado.png','/tmp/m6f_g_leao_dourado.png'],'/tmp/m6_felinos_galope.png')
KS=['tigre_cinza','tigre_dourado','tigre_negro','tigre_neve','leao_cinza','leao_dourado','leao_negro','leao_branco']; w,h=330,300; W=Image.new('RGB',(w*4,h*4),BG); D=ImageDraw.Draw(W)
for i,k in enumerate(KS):
    for j,n in enumerate((8*8+1,1)):
        im=foto(k,n); c=im.crop((110,110+(0 if j else 40),440,410+(0 if j else 40))); x,y=(i%4)*w,(i//4*2+j)*h; W.paste(c,(x,y),c)
        if j==0: D.text((x+12,y+10),k,fill=(20,24,18),font_size=22)
W.save('/tmp/m6_felinos.png')
Q=[]
for k in KS:
    subprocess.run(['python3','/home/claude/mont6/jogof6.py',P+k,'mt_'+k,'0',f'/tmp/j_{k}.png'],check=True); im=Image.open(f'/tmp/j_{k}.png'); Q.append(Image.merge('RGB',im.split()).crop((90+315,60,90+315*4,630)))
W=Image.new('RGB',(945*2+6,(570+6)*4),(0,0,0)); D=ImageDraw.Draw(W)
for i,(k,q) in enumerate(zip(KS,Q)): x,y=(i//4)*951,(i%4)*576; W.paste(q,(x,y)); D.text((x+8,y+6),k+'  (em cima atual, embaixo novo)',fill=(20,24,18),font_size=18)
W.save('/tmp/m6_felinos_jogo.png'); print('ok')
