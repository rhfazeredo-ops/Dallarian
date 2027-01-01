"""python3 todasa6.py alado|ave|aranha|vassoura [chave ...] : tira todas as fotos (so as da mesma malha sao copiadas com cl.json proprio)"""
import os,sys,subprocess,shutil,json
Q='/home/claude/mont6/q/'; BI=sys.argv[1]; EV=dict(alado='ALA',ave='AVE6',aranha='ARA',vassoura='VAS')[BI]
K=sys.argv[2:] or dict(alado=['grifo','grifo_v','hipogrifo','hipogrifo_v','manticora','manticora_v'],ave=['ave_marfim','ave_rubra','ave_turquesa','ave_violeta'],aranha=['aranha_zebra','aranha_ruiva','aranha_violeta','aranha_real'],vassoura=['vassoura_palha','vassoura_mata','vassoura_noite','vassoura_asa'])[BI]
for k in K:
    d=Q+('' if BI=='alado' else 'mt_')+k; shutil.rmtree(d,ignore_errors=True); env={**os.environ,EV:k.replace('_v','') if BI=='alado' else k,'VOA':'1' if BI=='alado' and k.endswith('_v') else '0','SAI':d,'FRE':'-.24','KR':'2.5'}
    r=subprocess.run([sys.executable,'fotoa6.py',BI],env=env,capture_output=True,text=True,cwd='/home/claude/mont6'); f=json.load(open(d+'/cl.json')); assert set(f['cor'])==set(f['cl']),(k,set(f['cl'])^set(f['cor'])); print(k,[l for l in r.stdout.splitlines() if l.startswith('OK')] or r.stderr[-500:],len(os.listdir(d)),flush=True)
