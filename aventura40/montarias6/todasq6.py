"""Fotos de caninos e ursos: python3 todasq6.py canino|urso [chave ...]. Irmas que so mudam de cor viram copia com cl.json proprio."""
import os,sys,subprocess,shutil,json
BI=sys.argv[1]; EV='CAN' if BI=='canino' else 'URS'; Q='/home/claude/mont6/q/'; COP={'lobo_ruivo':'lobo_cinzento','lobo_negro':'lobo_cinzento'}
K=sys.argv[2:] or dict(canino=['lobo_cinzento','lobo_ruivo','lobo_negro','lobo_neve','lobo_saber','raposa_verde'],urso=['urso_polar','urso_pardo','urso_negro','urso_glacial'])[BI]
def troca(d,fim): assert len([x for x in os.listdir(d) if x.endswith('_m.png')])==88 and len([x for x in os.listdir(d) if x.endswith('_f.png')])==33,d; shutil.rmtree(fim,ignore_errors=True); shutil.move(d,fim)
for k in K:
    fim=Q+'mt_'+k; d='/home/claude/mont6/q_novo/mt_'+k; shutil.rmtree(d,ignore_errors=True)     # so troca a pasta depois de completa
    if k in COP:
        shutil.copytree(Q+'mt_'+COP[k],d); os.environ[EV]=k; import canino6 as B; J=json.load(open(d+'/cl.json')); c=B.cores(k); J['cor']={n:list(c[n]) for n in J['cl']}; json.dump(J,open(d+'/cl.json','w')); troca(d,fim); print('copia',k,flush=True); continue
    r=subprocess.run([sys.executable,'foto6.py',BI],env={**os.environ,EV:k,'SAI':d,'FRE':'-.24','KR':'2.5'},capture_output=True,text=True,cwd='/home/claude/mont6'); print(k,[l for l in r.stdout.splitlines() if l.startswith('OK')] or r.stderr[-600:],flush=True)
    f=json.load(open(d+'/cl.json')); f['cor']={c:v for c,v in f['cor'].items() if c in f['cl']}; assert set(f['cor'])==set(f['cl']),k; json.dump(f,open(d+'/cl.json','w')); troca(d,fim)
