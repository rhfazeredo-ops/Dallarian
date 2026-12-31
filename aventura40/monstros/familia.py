"""Famílias de montaria com a mesma foto (só a cor muda). familia.py -> imprime rep:membros; familia.py copia -> copia as fotos novas do representante."""
import json,glob,os,hashlib,collections,sys,shutil
R='/home/claude/mobs5/'
if len(sys.argv)<2:
    G=collections.defaultdict(list)
    for d in sorted(glob.glob(R+'q/mt_*')):
        n=os.path.basename(d); c=json.load(open(d+'/cl.json')); h=hashlib.md5(json.dumps([c['cl'],c['PX'],c['KR'],sorted(os.listdir(d))]).encode())
        for f in sorted(glob.glob(d+'/*_m.png'))[::9]+sorted(glob.glob(d+'/?.png')):
            from PIL import Image; h.update(Image.open(f).tobytes())
        G[h.hexdigest()].append(n)
    json.dump(list(G.values()),open(R+'familias.json','w')); [print(*v) for v in G.values()]
else:
    for v in json.load(open(R+'familias.json')):
        for n in v[1:]:
            if not os.path.exists(f'{R}velho_1600/q/{v[0]}'): continue   # não foi refeito
            a=f'{R}q/{n}'; b=f'{R}velho_1600/q/{n}'
            if not os.path.exists(b): os.rename(a,b)
            os.makedirs(a,exist_ok=True); [shutil.copy(f,a) for f in glob.glob(f'{R}q/{v[0]}/*.png')]; shutil.copy(b+'/cl.json',a); print('copia',v[0],n)
