# recorta as artes das montarias (fundo verde ou magenta puro) e o fundo do estábulo. python3 recorta_montarias.py <pasta dos envios> <pasta img/ui>
# A cor do fundo sai na borda de até 3 px em volta do fundo puro e nas frestas com muito da cor (nas folhas verdes não há verde na arte; nas magenta, só rosa claro, que fica abaixo do corte).
import sys,os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
E_,U=sys.argv[1:3]
F={'ab0ada61':('a',['aranha_zebra','aranha_ruiva','aranha_violeta','aranha_real']),'458f418b':('a',['leao_cinza','leao_dourado','leao_negro','leao_branco']),'11671a91':('a',['lobo_saber']),'d0796194':('a',['raposa_verde']),'e89b1fab':('a',['cervo_crepusculo']),'c820a4ea':('a',['cervo_selvagem']),'b80e8a6a':('a',['corcel_ouro']),'5d7f8502':('a',['urso_polar','urso_pardo','urso_negro','urso_glacial']),'3135c38c':('a',['real_branco','real_negro','real_ruivo','real_dourado']),'3ffbbfb5':('a',['gor_negro','gor_claro','gor_rubro','gor_dourado']),'e0bd6647':('a',['vassoura_palha','vassoura_mata','vassoura_noite','vassoura_asa']),'6a6bb014':('a',['morto_roxo','morto_verde','morto_azul','morto_rubro']),'a1cc1a1d':('a',['raptor_roxo','raptor_rubro','raptor_mar','raptor_selva']),
 '69de17f7':('m',['cervo_musgo','cervo_aurora','cervo_brasa','cervo_lua']),'4b158dd0':('m',['varano_areia','varano_folha','varano_rubro','varano_safira']),'46ec6e59':('g',['tigre_cinza','tigre_dourado','tigre_negro','tigre_neve']),'58335fa8':('g',['ave_marfim','ave_rubra','ave_turquesa','ave_violeta']),'f672d184':('g',['lobo_cinzento','lobo_ruivo','lobo_negro','lobo_neve']),'a92591d4':('g',['castanho','alazao','negro','branco'])}
def solto(a):   # arte que já veio sem fundo ('a'): só tira a sujeira solta e quase transparente
    al=a[...,3].astype(np.float32); m,n=N.label(al>90); t=N.sum(al>90,m,range(1,n+1)); g=N.binary_dilation(np.isin(m,[i+1 for i,q in enumerate(t) if q>=60]),iterations=3); al[~g]=0; al[al<14]=0; a=a.copy(); a[...,3]=al; a[al==0]=0; y,x=np.where(al>25); return Image.fromarray(a[y.min():y.max()+1,x.min():x.max()+1])
def recorta(im,cor,k):
    if cor=='a': return solto(np.asarray(im.convert('RGBA')))
    a=np.asarray(im.convert('RGB')).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
    ex=np.clip((G-np.maximum(R,B)) if cor=='g' else (np.minimum(R,B)-G),0,255); K=np.array([0,255,0] if cor=='g' else [255,0,255],np.float32)
    puro=ex>215; perto=N.binary_dilation(puro,iterations=3)|N.binary_dilation(ex>(45 if cor=='g' else 75),iterations=1); al=np.where(puro,0,np.where(perto,1-ex/255,1)); al=np.where(al<.06,0,al)
    c=np.where((perto&(al>0))[...,None],(a-(1-al[...,None])*K)/np.maximum(al[...,None],.06),a)
    m,n=N.label(al>.3); 
    t=N.sum(al>.3,m,range(1,n+1)); al[~N.binary_dilation(np.isin(m,[i+1 for i,q in enumerate(t) if q>=60]),iterations=2)]=0   # sujeira solta
    # reflexo do fundo perto da borda: limita o tom da cor do fundo (o rosa claro do cervo da aurora fica)
    P=N.binary_dilation(puro,iterations=9); r,g,b=c[...,0],c[...,1],c[...,2]
    if cor=='g': c[...,1]=np.where(P,np.minimum(g,np.maximum(r,b)+4),g)
    else:
        e=np.clip(np.minimum(r,b)-g-(48 if k=='cervo_aurora' else 10),0,255)*P; c[...,0]=r-e; c[...,2]=b-e
    y,x=np.where(al>.1); o=np.dstack([np.clip(c,0,255),al*255]).round().astype(np.uint8); o[al==0]=0
    return Image.fromarray(o[y.min():y.max()+1,x.min():x.max()+1])
for f,(cor,ks) in F.items():
    im=Image.open(f'{E_}/{f}-image.png'); W,H=im.size; q=1 if len(ks)==1 else 2
    for i,k in enumerate(ks):
        w,h=W//q,H//q; r=recorta(im.crop((i%q*w,i//q*h,i%q*w+w,i//q*h+h)),cor,k); r.save(f'{U}/mt_{k}.webp',quality=93,method=6,exact=False)
        p=r.copy(); p.thumbnail((168,168),Image.LANCZOS); p.save(f'{U}/mt_{k}_m.webp',quality=92,method=6); print(k,im.size,r.size)
im=Image.open(f'{E_}/fc28f536-image.png').convert('RGB'); print(im.size); im.save(f'{U}/estabulo.jpg',quality=90)
