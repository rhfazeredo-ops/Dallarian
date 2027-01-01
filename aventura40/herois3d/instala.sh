# instala.sh : leva modelos prontos para o jogo (mundo40). Skin entra na lista h3t.js quando tem malha e poses.
cd /home/claude/her6; python3 junta.py || exit 1; python3 - <<'P'
import os,shutil,json,re
M='modelos/'; O='/home/claude/mundo40/'; s=open(O+'dados.js').read(); H={}
DE=dict(thr='thrakar',pal='dallarian',kaz='kazhra',lun='lunara',ela='elarion',lya='lyandra',vae='vaelor',aur='aurelia',ign='ignara',syl='sylveth',fen='fenric',bru='murgash')
for f in sorted(os.listdir(M)):
    if not f.endswith('.h3'): continue
    k=f[:-3]; h=DE['aur' if k[:2]=='au' else k[:3]]
    if h not in open('prontos.txt').read().split() or not os.path.exists(M+h+'.p3'): continue   # so heroi aprovado vai para o jogo
    shutil.copy(M+f,O+'h3_'+k+'.txt'); shutil.copy(M+h+'.p3',O+'h3p_'+h+'.txt'); H[k]=h
open(O+'h3t.js','w').write('// Skins que já são 3D de verdade (gerado por her6/instala.sh): skin -> poses\nconst H3S='+json.dumps(H,separators=(',',':'))+';\n'); shutil.copy('her3.js',O+'her3.js'); print(len(H),'skins',sum(os.path.getsize(O+f) for f in os.listdir(O) if f.startswith('h3'))//1000,'KB')
P
