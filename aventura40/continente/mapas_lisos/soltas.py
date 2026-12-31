"""Folhas avulsas em 2,5x (depois de rodar os scripts com EXTRAI=4): monta <folha>_h.webp no mesmo desenho da folha antiga e as sombras de cada item em n3/soltas/<folha>_<sx>.png"""
import json,os,glob; from PIL import Image
D='/home/claude/mundo40/'; I=dict(templos='templos_i',estatuas='estatuas_i',bancas='bancas_i',estabulos='estabulos_i',soltos='soltos_i',placas='placas_i',tesouro='tes_i',pistas='pistas_i')
for n,j in I.items():
    if not os.path.exists(D+j+'.json'): print('sem',n); continue
    O=json.load(open(D+j+'.json')); F=[D+f'n3/soltas/{q}/' for q in ((n,'templo_norte') if n=='templos' else (n,))]; W=Image.open(D+n+'.png').size; G=Image.new('RGBA',(round(W[0]*2.5),round(W[1]*2.5))); falta=[]
    for k,o in O.items():
        f=[a+p+q+'.png' for a in F for q in (k,'I_'+k[2:]) for p in('','E_','T_','B_','est_','P_') if os.path.exists(a+p+q+'.png')]
        if not f: falta.append(k); continue
        i=Image.open(f[0]); L4=len(o)==4; G.paste(i,(round(o[0]*2.5),round(o[1]*2.5) if L4 else 0)); o=[o[0],o[2],o[3]] if L4 else o; a=f[0][:-4]
        if os.path.exists(a+'_s.png'): Image.open(a+'_s.png').save(D+f'n3/soltas/{n}_{o[0]}.png'); json.dump(json.load(open(a+'_s.json')),open(D+f'n3/soltas/{n}_{o[0]}.json','w'))
        if abs(i.width/2.5-o[1])>1.5 or abs(i.height/2.5-o[2])>1.5: print('medida',n,k,i.size,o)
    G.save(D+n+'_h.webp',quality=90,method=6,alpha_quality=95); print(n,G.size,os.path.getsize(D+n+'_h.webp')//1000,'KB','falta',falta)
