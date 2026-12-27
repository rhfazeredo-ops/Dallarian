import json
for f in('/tmp/ab1.json','/tmp/ab2.json'):
    for c,r in json.load(open(f)).items():
        print('##',c,[round(x,2) for x in r['base']],[round(x,2) for x in r['base3']]); print(' HAB',' | '.join(f"{n}: {a:.0%}/{b:.0%} r{d}" for n,a,b,d in r['h'])); print(' TAL',' | '.join(f"{i}x{m}: {a:+.0%}/{b:+.0%} r{d}" for i,n,m,a,b,d in r['t']))
