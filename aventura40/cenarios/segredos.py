import json
O={}
for l in open('segredos.txt').read().split('\n'):
    if not l: continue
    if l[0]=='@': m=l[1:]; O[m]=[]; continue
    a=l.split('|'); assert len(a)==3 and a[0] in('garrafa','caixa','laje','flor','monte'),l; O[m].append(a)
open('segtxt.js','w').write('const SEGT='+json.dumps(O,ensure_ascii=False,separators=(',',':'))+';'); print(sum(map(len,O.values())),'segredos em',len(O),'mapas')
