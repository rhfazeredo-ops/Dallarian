"""Mini historinhas (hist1.txt, hist2.txt): cadeias de 5 missões secundárias por mapa. Escreve em base.js; rodar DEPOIS de haras.py, quantas vezes quiser."""
import json,re
F='base.js'; B=json.loads(open(F).read()[len('const B='):].rstrip().rstrip(';')); H=lambda k:k.startswith('hx_'); ERR=[]
B['miss']=[q for q in B['miss'] if not H(q['id'])]; B['mob']={k:v for k,v in B['mob'].items() if not H(k)}; N=0
POC=[(9,'pocao','pao'),(19,'pocao2','queijo'),(34,'pocao3','peixe'),(59,'pocao4','torta'),(99,'pocao5','banquete')]
for f in('hist1.txt','hist2.txt','hist3.txt','hist4.txt'):
    X={'3':'b_','4':'c_'}.get(f[4],'')   # segunda historinha do mesmo mapa
    m=k=None; i=0; ant=None
    for ln in open(f).read().split('\n'):
        if not ln.strip(): continue
        if ln[0]=='@': m,k=ln[1:].split(); i=0; ant=None; nv=B['mapa'][m]['nv']; assert k in B['npc'] and any(n[0]==k for n in B['mapa'][m]['npcs']),ln; mb=[s[0] for s in B['mapa'][m]['sp']]; continue
        p=ln.split('|'); t=p[0]; i+=1; lv=min(nv[1],nv[0]+i//2); q=dict(id=f'hx_{X}{m}_{i}',de=k,para=k,t=p[1],tx=p[2],f=p[3],lv=lv)
        if ant: q['rq']=ant
        o=dict(m=m)
        def bicho(b):
            if b not in mb: ERR.append((m,b))
            return b
        if t=='K': o.update(k='kill',b=bicho(p[4]),n=int(p[5]),r=B['mob'][p[4]]['n'])
        elif t=='L': o.update(k='loot',b=bicho(p[4]),n=int(p[5]),c=.7,r=p[6])
        elif t=='G': o.update(k='collect',n=int(p[4]),r=p[5])
        elif t=='I':
            pt=[]
            for z in p[6].split(';;'): x,y,s=z.split(',',2); pt.append([float(x),float(y),s])
            assert len(pt)==3,ln; o.update(k='inspect',n=3,pt=pt,r=p[5],vb=p[4])
        elif t=='T': q['para']=k=p[4]; o.update(k='talk',n=1,r='Fale com '+B['npc'][k]['n']); assert any(n[0]==k for n in B['mapa'][m]['npcs'])
        elif t=='E':
            b=B['mob'][p[5]]; e={x:b[x] for x in('f','v','ag','r','c') if x in b}; e.update(n=p[4],el=1,hp=round(b['hp']*2.1,2),dm=round(b['dm']*1.1,2),lo=b.get('lo',[])); 
            import os
            if os.path.exists(b['f']+'_g.png'): e.update(g=1,r=round(b['r']*1.5))
            z=f'hx_{X}{m}'; B['mob'][z]=e; x,y=map(float,p[6].split(',')); o.update(k='kill',b=z,n=1,r=p[4]); q['sp']=[[z,1,[x,y]],[bicho(p[5]),2,[x,y]]]
            a=[c for c in POC if lv<=c[0]][0]; q['g']=[[a[1],4],[a[2],4]]; q['fim']=1
        q['o']=o; q['hx']=i; B['miss'].append(q); ant=q['id']; N+=1
    
import collections; CT=collections.Counter(q['id'].rsplit('_',1)[0] for q in B['miss'] if H(q['id']))
for q in B['miss']:
    if H(q['id']):
        n=CT[q['id'].rsplit('_',1)[0]]
        if n>1: q['hn']=n
        else: q.pop('hx',None)
assert not ERR,ERR
assert all(x in B['it'] for a in POC for x in a[1:])
open(F,'w').write('const B='+json.dumps(B,ensure_ascii=False,separators=(',',':'))+';'); print(N,'missões de historinha; total',len(B['miss']))
