"""Mapas com anel (oka_<mapa>): remenda o chão dos prédios trocados, corta em ladrilhos e põe no jogo. Marca posa_<mapa>. Também refaz off.js."""
import glob,os,json,subprocess as sp
os.chdir('/home/claude/mundo40'); from fatia import fatia
for f in('base.js','cores.js','vilas.js','templos.png','bancas.png','estatuas.png'):
    if not os.path.lexists('big/'+f): os.symlink('../'+f,'big/'+f)
N=[f[4:] for f in glob.glob('oka_*')]; N=[m for m in N if not os.path.exists('posa_'+m) or os.path.getmtime('posa_'+m)<os.path.getmtime('oka_'+m)]; print(N)
for m in N:
    a=f'big/antes_vilas/{m}_fundo.png'; os.path.exists(a) and os.remove(a)
if N: r=sp.run(['python3','../remenda.py',*N],cwd='big',capture_output=True,text=True); print(r.stdout[-1500:],r.stderr[-800:])
if N: sp.run(['python3','ruas.py',*N]); print(sp.run(['python3','desobstrui.py',*[m for m in N if os.path.exists(f'estr/{m}.npy')]],capture_output=True,text=True).stdout[-900:])
for m in N:
    r=fatia(m,'big/',''); assert r,m; L,j=r; from anjolivre import rua; rua(j,m); json.dump(j,open(m+'.json','w'))
    for f in(m+'_fundo.png',m+'_frente.png'):
        if os.path.exists(f): os.remove(f)
    open('posa_'+m,'w').close(); print(m,len(L),'arquivos',round(sum(os.path.getsize(f) for f in L)/1e6,2),'MB',j['mk'],j['tl'])
O={}
for f in glob.glob('*.json'):
    try: j=json.load(open(f))
    except Exception: continue
    if isinstance(j,dict) and j.get('off'): O[f[:-5]]=j['off']
open('off.js','w').write('// quanto o miolo de cada mapa andou quando ele cresceu (anel.py): serve para corrigir lugares guardados no save\nconst OFFM='+json.dumps(O)+';\n')
