"""Junta as cores e tamanhos das folhas (gente, bando, fera) em cores.js e copia os sprites para cá."""
import json,shutil,os,glob
G='/home/claude/gente/'; L=lambda f:json.load(open(G+f)) if os.path.exists(G+f) else {}
c={**L('cores0.json'),**L('cores2.json'),**L('cores.json')}; cel={}
for f in('cores.json','cores2.json'): cel.update(L(f).get('_cel',{}))
c.pop('_cel',None)
# folhas de parado (<nome>_i.png): só dos monstros e bichos usados no jogo
_s=open('base.js').read(); _B=json.loads(_s[len('const B='):-1]); _M={q['f']+('_g' if q.get('g') and not q['f'].startswith('ch_') else '') for q in _B['mob'].values()}|{'raposa','cervo','coelho'}
def enxuga(n,q):
    # corta o vazio em volta (mesmo recorte quadrado nos 32 quadros, centro e pé no lugar): menos memória no celular
    from PIL import Image
    import numpy as np
    s,_,pe=q; f=n+'_i.png'; im=Image.open(G+f).convert('RGBA'); a=np.array(im)[:,:,3]>0; u=np.zeros((s,s),bool)
    for l in range(8):
        for k in range(4): u|=a[l*s:l*s+s,k*s:k*s+s]
    ys,xs=np.where(u); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    m=max(s//2-x0,x1-s//2); t=max(2*m,y1-y0); t=min(s,t+t%2+2); X=s//2-t//2; Y=min(max(0,y1-t+1),s-t)
    o=Image.new('RGBA',(t*4,t*8))
    for l in range(8):
        for k in range(4): o.paste(im.crop((k*s+X,l*s+Y,k*s+X+t,l*s+Y+t)),(k*t,l*t))
    if not(os.path.exists(f) and Image.open(f).size==o.size and Image.open(f).convert('RGBA').tobytes()==o.tobytes()): o.save(f,optimize=True)
    return [int(t),4,int(pe-Y)]
for n in sorted(_M):
    if os.path.exists(G+n+'_i.png'): cel[n+'_i']=enxuga(n,cel.get(n,[84,12,64]))
    else: print('sem parado:',n,end=' ')
open('cores.js','w').write('const CORES='+json.dumps(c,separators=(',',':'))+',CEL='+json.dumps(cel,separators=(',',':'))+',SOL='+open('soltos_i.json').read()+',SEGS='+open('tes_i.json').read()+',DECS='+open('decor_i.json').read()+',MOVS='+open('moveis_i.json').read()+',PISOS='+open('pisos_i.json').read()+',PISTI='+open('pistas_i.json').read()+',ESTS='+open('estabulos_i.json').read()+',TEMPS='+open('templos_i.json').read()+',BANCS='+open('bancas_i.json').read()+',PLACS='+open('placas_i.json').read()+',ESTTS='+open('estatuas_i.json').read()+',FXP='+open('/home/claude/heroi30/fx_pal.json').read()+';')
for n in list(cel)+[k for k in L('cores0.json')]+['v1','v2','v3']:
    if os.path.exists(G+n+'.png') and not(n.endswith('_i') and n in cel): shutil.copy(G+n+'.png',n+'.png')
[shutil.copy('/home/claude/heroi30/'+x+'.png',x+'.png') for x in('fx_pal','martelo_luz','asas_luz','totem',*(h+s for h in('paladino','pal0','kaz0','kaz','lun0','lun','thr0','thr','ela0','ela','lya0','lya','vae0','vae') for s in('','_sela','_hab'))) if os.path.exists('/home/claude/heroi30/'+x+'.png')]; print(len(cel),'folhas')
