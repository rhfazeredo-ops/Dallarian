"""Fotos de todos os cavalos: python3 todas6.py [estilo ...]. Cada desenho e fotografado uma vez; as irmas que so mudam de cor viram copia com cl.json proprio."""
import os,sys; os.environ['VAR6']='alazao'; import subprocess,shutil,json; import cavalos6 as B
Q='/home/claude/mont6/q/'; feito={}
for k in ['castanho']+B.TODAS:
    e='castanho' if k=='castanho' else B.ESTILO(k)
    if sys.argv[1:] and e not in sys.argv[1:]: continue
    d=Q+'mt_'+k; shutil.rmtree(d,ignore_errors=True)
    if e in feito:
        shutil.copytree(Q+'mt_'+feito[e],d); J=json.load(open(d+'/cl.json')); J['cor']={c:list(v) for c,v in B.cores(k).items() if c in J['cl']}; json.dump(J,open(d+'/cl.json','w')); print('copia',k,flush=True); continue
    r=subprocess.run([sys.executable,'foto6.py','cavalo' if k=='castanho' else 'cavalos'],env={**os.environ,'VAR6':k if k!='castanho' else '','SAI':d,'FRE':'-.24','KR':'2.5'},capture_output=True,text=True,cwd='/home/claude/mont6'); print(k,[l for l in r.stdout.splitlines() if l.startswith('OK')] or r.stderr[-400:],flush=True)
    f=json.load(open(d+'/cl.json')); f['cor']={c:v for c,v in f['cor'].items() if c in f['cl']}; json.dump(f,open(d+'/cl.json','w')); feito[e]=k
