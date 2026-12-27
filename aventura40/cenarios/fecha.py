"""Pós-processo dos mapas recém-renderizados (okv2_<mapa>): árvore do estábulo, remendo do chão, congelados e enfeites. Marca posv2_<mapa>; pode repetir."""
import glob,os,shutil,subprocess as sp
R=lambda *a: print(sp.run(a,capture_output=True,text=True).stdout[-700:])
L=[f[5:] for f in glob.glob('okv2_*')]; N=[m for m in L if not os.path.exists('posv2_'+m) or os.path.getmtime('posv2_'+m)<os.path.getmtime('okv2_'+m)]
N=[m for m in N if os.path.exists(m+'_fundo.png')]; print(len(N),N)
for m in('folhaurea','lunaria'):
    if m in N: shutil.copy(m+'_fundo.png','antes_estabulo/'); R('python3','tira_arvore.py',m)
V=[m for m in N if m!='ribeira' and m not in('templos','bancas','estatuas','estabulos')]; [shutil.copy(m+'_fundo.png','antes_vilas/') for m in V if os.path.exists(f'antes_vilas/{m}_fundo.png')]
if V: R('python3','remenda.py',*V)
if 'tundra' in N: R('python3','congelados.py')
if {'lagofundo','serpes','velmor'}&set(N): R('python3','enfeites.py')
[open('posv2_'+m,'w').close() for m in N]
