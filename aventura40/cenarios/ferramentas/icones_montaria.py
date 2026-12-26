# ícones das rédeas (folhas do dono, 26/dez) e botões da tela
from PIL import Image,ImageDraw
import numpy as np
from scipy import ndimage as N
U='/mnt/user-data/uploads/'; O='/home/claude/dallarian/aventura/jogo/img/'
def blocos_(f,cor):
    im=Image.open(U+f).convert('RGB'); a=np.asarray(im).astype(int); R,G,B=a[...,0],a[...,1],a[...,2]; ex=(np.minimum(R,B)-G) if cor=='m' else (G-np.maximum(R,B)); m=N.binary_opening(ex<120,iterations=3); l,n=N.label(m); s=N.find_objects(l); s=[q for q in s if (q[0].stop-q[0].start)>150]; s.sort(key=lambda q:(round(q[0].start/ (250 if cor=='m' else 490)),q[1].start)); return im,s
F1='castanho alazao negro branco tigre_cinza tigre_dourado tigre_negro tigre_neve ave_marfim ave_rubra ave_turquesa ave_violeta lobo_cinzento lobo_ruivo lobo_negro lobo_neve real_negro real_ruivo real_dourado real_branco gor_negro gor_rubro gor_dourado gor_claro'.split()
F2='leao_cinza leao_dourado leao_negro leao_branco aranha_zebra aranha_ruiva aranha_violeta aranha_real vassoura_palha vassoura_mata vassoura_noite vassoura_asa urso_pardo urso_polar urso_negro urso_glacial raptor_roxo raptor_rubro raptor_mar raptor_selva morto_roxo morto_verde morto_azul morto_rubro'.split()
def quadro(c):   # quadrado de 160 px, moldura inteira, sem resto do magenta na borda
    c=c.resize((160,160),Image.LANCZOS).convert('RGBA'); return c
for f,K in(('e4eff0e4-image.png',F1),('1252eef6-image.png',F2)):
    im,s=blocos_(f,'m'); print(f,len(s)); assert len(s)==24
    for q,k in zip(s,K): y0,y1,x0,x1=q[0].start+4,q[0].stop-2,q[1].start+2,q[1].stop-2; quadro(im.crop((x0,y0,x1,y1))).save(O+f'mt/{k}.png')
# lagartos, cervos e as cinco de conquista: mesma moldura, com a cabeça recortada da arte grande
Z={'varano_':(.5,0,.5),'cervo_':(.42,.06,.58)}
E_=dict(corcel_ouro=(.47,0,.53),lobo_saber=(.58,0,.42),raposa_verde=(.55,0,.45),cervo_crepusculo=(.4,.16,.6),cervo_selvagem=(.4,.12,.6))
for k in 'varano_areia varano_folha varano_rubro varano_safira cervo_musgo cervo_aurora cervo_brasa cervo_lua'.split()+list(E_):
    a=Image.open(O+f'ui/mt_{k}.webp').convert('RGBA'); x,y,w=E_.get(k) or Z[k.split('_')[0]+'_']; W,H=a.size; L=int(W*w); c=Image.new('RGBA',(L,L)); c.alpha_composite(a.crop((int(W*x),int(H*y),W,min(H,int(H*y)+L))),(0,int(L*.03)) if y==0 else (0,0)); c=c.resize((152,152),Image.LANCZOS); g=np.zeros((160,160,4),np.uint8); yy=np.linspace(0,1,160)[:,None,None]; g[...,:3]=np.array([30,10,78])*(1-yy)+np.array([20,4,52])*yy; g[...,3]=255; g=Image.fromarray(g); g.alpha_composite(c,(4,4)); d=ImageDraw.Draw(g)
    for i,col in enumerate(((150,96,20),(244,190,70),(214,150,40),(96,58,16))): d.rectangle((i,i,159-i,159-i),outline=col)
    g.save(O+f'mt/{k}.png')
im,s=blocos_('3993b4ef-image.png','g'); print(len(s)); assert len(s)==6
for q,k in zip(s,('correr','bolsa','montar','menu','reputacao','colecao')):
    c=im.crop((q[1].start-3,q[0].start-3,q[1].stop+3,q[0].stop+3)); a=np.asarray(c).astype(float); ex=np.clip(a[...,1]-np.maximum(a[...,0],a[...,2]),0,255); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; cy,cx=(a.shape[0]-1)/2,(a.shape[1]-1)/2; r=np.hypot(yy-cy,xx-cx)/(min(cy,cx)); borda=r>.86; al=np.where(borda,1-ex/255,1); al=np.where(al<.08,0,al); a[...,1]=np.where(borda,np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])),a[...,1]); o=Image.fromarray(np.dstack([a,al*255]).round().astype(np.uint8)); o.thumbnail((200,200),Image.LANCZOS); o.save(O+f'tela/hud_{k}.png'); print(k,o.size)
