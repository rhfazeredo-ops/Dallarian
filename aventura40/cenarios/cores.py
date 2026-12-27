"""Junta as cores e tamanhos das folhas (gente, bando, fera) em cores.js e copia os sprites para cá."""
import json,shutil,os,glob
G='/home/claude/gente/'; L=lambda f:json.load(open(G+f)) if os.path.exists(G+f) else {}
c={**L('cores0.json'),**L('cores2.json'),**L('cores.json')}; cel={}
for f in('cores.json','cores2.json'): cel.update(L(f).get('_cel',{}))
c.pop('_cel',None); open('cores.js','w').write('const CORES='+json.dumps(c,separators=(',',':'))+',CEL='+json.dumps(cel,separators=(',',':'))+',SOL='+open('soltos_i.json').read()+',SEGS='+open('tes_i.json').read()+',DECS='+open('decor_i.json').read()+',MOVS='+open('moveis_i.json').read()+',PISOS='+open('pisos_i.json').read()+',PISTI='+open('pistas_i.json').read()+',ESTS='+open('estabulos_i.json').read()+',TEMPS='+open('templos_i.json').read()+',BANCS='+open('bancas_i.json').read()+',PLACS='+open('placas_i.json').read()+',ESTTS='+open('estatuas_i.json').read()+',FXP='+open('/home/claude/heroi30/fx_pal.json').read()+';')
for n in list(cel)+[k for k in L('cores0.json')]+['v1','v2','v3']:
    if os.path.exists(G+n+'.png'): shutil.copy(G+n+'.png',n+'.png')
[shutil.copy('/home/claude/heroi30/'+x+'.png',x+'.png') for x in('fx_pal','martelo_luz','asas_luz','totem',*(h+s for h in('paladino','pal0','kaz0','kaz','lun0','lun','thr0','thr','ela0','ela','lya0','lya','vae0','vae') for s in('','_sela','_hab'))) if os.path.exists('/home/claude/heroi30/'+x+'.png')]; print(len(cel),'folhas')
