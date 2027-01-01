"""Fotos de cervo, lagarto e raptor: python3 todasx6.py cervo|lagarto|raptor [chave ...]. Irmas que so mudam de cor viram copia com cl.json proprio."""
import os,sys,subprocess,shutil,json,importlib
BI=sys.argv[1]; EV=dict(cervo='CER',lagarto='LAG',raptor='RAP6')[BI]; Q='/home/claude/mont6/q/'; COP={'cervo_musgo':'cervo_aurora','cervo_brasa':'cervo_aurora','varano_folha':'varano_areia','raptor_roxo':'raptor_rubro'}
K=sys.argv[2:] or dict(cervo=['cervo_aurora','cervo_musgo','cervo_brasa','cervo_lua','cervo_crepusculo','cervo_selvagem'],lagarto=['varano_areia','varano_folha','varano_rubro','varano_safira'],raptor=['raptor_rubro','raptor_roxo','raptor_mar','raptor_selva'])[BI]
for k in K:
    d=Q+'mt_'+k; fim=d; d='/tmp/fotos6_'+k; shutil.rmtree(d,ignore_errors=True)   # so troca a pasta no fim, inteira
    def troca(): shutil.rmtree(fim,ignore_errors=True); shutil.move(d,fim)
    if k in COP:
        shutil.copytree(Q+'mt_'+COP[k],d); os.environ[EV]=COP[k]; B=importlib.import_module(BI+'6'); J=json.load(open(d+'/cl.json')); c=B.cores(k); J['cor']={n:list(c[n]) for n in J['cl']}; json.dump(J,open(d+'/cl.json','w')); troca(); print('copia',k,flush=True); continue
    r=subprocess.run([sys.executable,'foto6.py',BI],env={**os.environ,EV:k,'SAI':d,'FRE':'-.24','KR':'2.5'},capture_output=True,text=True,cwd='/home/claude/mont6'); print(k,[l for l in r.stdout.splitlines() if l.startswith('OK')] or r.stderr[-600:],flush=True)
    f=json.load(open(d+'/cl.json')); f['cor']={c:v for c,v in f['cor'].items() if c in f['cl']}; assert set(f['cor'])==set(f['cl']),k; json.dump(f,open(d+'/cl.json','w')); troca()
