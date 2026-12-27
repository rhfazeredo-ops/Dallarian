import re,sys,json
p='/home/claude/mundo40/equil.js'; s=open(p).read()
cfg=json.load(open('/home/claude/equil/cfg.json'))
j=lambda d:'{'+','.join(f"{k}:{json.dumps(v,separators=(',',':'))}" for k,v in d.items())+'}'
s=re.sub(r'const MVD=.*?,MDN=.*?;\n',lambda m:f"const MVD={j(cfg['V'])},MDN={j(cfg['D'])};\n",s,flags=re.S)
s=re.sub(r'const CLD=.*?,CLR=.*?;\n',lambda m:f"const CLD={j(cfg['CLD'])},CLR={j(cfg['CLR'])};\n",s,flags=re.S)
s=re.sub(r'const DIFV=[\d.]+,DIFD=[\d.]+',f"const DIFV={cfg['H'][0]},DIFD={cfg['H'][1]}",s); open(p,'w').write(s)
