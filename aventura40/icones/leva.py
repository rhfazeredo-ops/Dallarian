# leva os ícones prontos para o jogo: out/*.png -> img/ic/*.webp, versões redondas do HUD, moedas e a lista ic3.js
import os,glob,json
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
O='/home/claude/icones/out/'; J='/home/claude/dallarian/aventura/jogo/img/'; os.makedirs(J+'ic',exist_ok=True)
C='/home/claude/icones/chat/'   # arte do ChatGPT (recorta.py) vale mais que a foto 3D
def abre(n):
    if os.path.exists(C+n+'.png'): return Image.open(C+n+'.png').convert('RGBA')
    a=Image.new('RGBA',(276,276)); a.paste(Image.open(O+n+'.png').convert('RGBA'),(10,10)); q=Image.new('RGBA',a.size,(4,4,10,255)); q.putalpha(a.getchannel('A').filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(.8))); q.alpha_composite(a); return q   # contorno grosso, igual ao das folhas
ESC={'hab2_18':.8,'hab2_21':.8}   # poção fraca é menor
def justo(im,S,k=.98):
    b=im.getbbox(); im=im.crop(b); e=S*k/max(im.size); im=im.resize((max(1,round(im.width*e)),max(1,round(im.height*e))),Image.LANCZOS); o=Image.new('RGBA',(S,S)); o.alpha_composite(im,((S-im.width)//2,(S-im.height)//2)); return o
T=[os.path.basename(f)[:-4] for f in sorted({*glob.glob(O+'*.png'),*[O+os.path.basename(x) for x in glob.glob(C+'*.png') if os.path.basename(x) not in('logo.png','app.png')]})]; L={}
for n in T:
    justo(abre(n),176,ESC.get(n,.98)).save(J+f'ic/{n}.webp',quality=92,method=6,exact=False)
    a=n.rsplit('_',1)
    if a[1:] and a[1].isdigit(): L.setdefault(a[0],[]).append(int(a[1]))
# medalhão dos botões redondos: fundo noite, aro de ouro facetado e o objeto passando um pouco do aro
def med(n,k=.74,dy=0):
    S=440; c=S/2; y,x=np.mgrid[0:S,0:S]; r=np.hypot(x-c+.5,y-c+.5)/c; q=(np.arctan2(y-c,x-c)+2.3)/(2*np.pi)*24; an=np.floor(q)/24*2*np.pi; l=.5+.5*np.cos(an)
    im=np.zeros((S,S,4)); f=1-np.clip(r/.84,0,1); im[...,:3]=np.array([40,30,74])+f[...,None]**.7*np.array([92,86,150]); im[...,3]=255*(r<.97)
    def aro(a,b,c0,c1):
        m=(r>=a)&(r<b); im[m,:3]=(np.array(c0)+(np.array(c1)-np.array(c0))*l[...,None])[m]
    aro(.80,.97,(20,13,29),(20,13,29)); aro(.825,.88,(150,92,22),(255,222,130)); aro(.88,.935,(196,128,34),(255,243,190))
    o=Image.fromarray(np.uint8(im),'RGBA'); i=justo(abre(n),int(S*k)); p=(int(c-i.width/2),int(c-i.height/2+dy*S)); s=Image.new('RGBA',(S,S)); s.paste((10,5,20,150),p,i.getchannel('A')); s=s.filter(ImageFilter.GaussianBlur(7)); k_=Image.fromarray(np.uint8((r<.82)*255)); 
    o.paste(Image.alpha_composite(o,s),(0,0),k_); o.alpha_composite(i,p); return o.resize((200,200),Image.LANCZOS)
for n in('hud_menu','hud_bolsa','hud_correr','hud_montar','hud_colecao','hud_reputacao'): med(n,.78 if n!='hud_correr' else .8).save(J+f'tela/{n}.png',optimize=True)
for n in('brasao_humano','brasao_gor','brasao_lua','brasao_sol'):
    i=abre(n); i=i.crop(i.getbbox()); i.resize((132,round(132*i.height/i.width)),Image.LANCZOS).save(J+f'tela/{n}.png',optimize=True)
for n in('cadeado','seta','i_engr','i_grupo','lixo'): i=abre(n); i=i.crop(i.getbbox()); i.thumbnail((96,96),Image.LANCZOS); i.save(J+f'tela/{n}.png',optimize=True)
W=Image.new('RGBA',(192,64)); [W.alpha_composite(justo(abre('moeda_'+n),64,1),(j*64,0)) for j,n in enumerate(('ouro','prata','cobre'))]; W.save(J+'moedas.png',optimize=True)
open('/home/claude/mundo40/ic3.js','w').write('// Ícones novos em 3D (feitos em aventura40/icones): folha antiga -> posições que já têm desenho novo em img/ic/<folha>_<posição>.webp. Gerado por leva.py\nconst IC3='+json.dumps({k:sorted(v) for k,v in L.items()},separators=(',',':'))+""";
const ic3=(f,i)=>IC3[f]&&IC3[f].includes(i)?`../img/ic/${f}_${i}.webp`:null;
// <i> de um ícone: usa o novo quando existe, senão recorta a folha antiga
const ic3E=([f,i,n],s)=>{const e=document.createElement('i'),u=ic3(f,i);e.className='ic'+(u?' n3':'');e.style.cssText=`width:${s}px;height:${s}px;`+(u?`background:url(${u}${vq}) center/contain no-repeat`:`background-image:url(../img/${f}.png${vq});background-size:${n*s}px ${s}px;background-position:-${i*s}px 0`);return e};
const icN=(n,s)=>{const e=document.createElement('i');e.className='ic n3';e.style.cssText=`width:${s}px;height:${s}px;background:url(../img/ic/${n}.webp${vq}) center/contain no-repeat`;return e};
""")
print(len(T),L,sum(os.path.getsize(f) for f in glob.glob(J+'ic/*'))//1024,'KB')
