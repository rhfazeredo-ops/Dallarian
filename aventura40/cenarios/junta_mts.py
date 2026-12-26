# junta as folhas de gente/mts no jogo: copia os PNG e escreve mts.js. python3 junta_mts.py
import json,glob,os,shutil
G='/home/claude/gente/mts/'; O='/home/claude/mundo40/'; M={}
for f in sorted(glob.glob(G+'*.json')):
    k=os.path.basename(f)[:-5]; j=json.load(open(f)); M[k]=j['cel']+[j['sela']]
    for s in('','_f'):
        a,b=f'{G}mt_{k}{s}.png',f'{O}mt_{k}{s}.png'
        if not os.path.exists(b) or os.path.getmtime(a)>os.path.getmtime(b): shutil.copy2(a,b)
open(O+'mts.js','w').write('const MTS='+json.dumps(M,separators=(',',':'))+';'); print(len(M),'montarias')
