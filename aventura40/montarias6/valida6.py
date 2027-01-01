"""confere pastas de fotos: python3 valida6.py mt_a mt_b ... : 88 n.png, 88 n_m.png, 33 n_f.png, cl.json com cor de cada classe, nada encostando na beirada"""
import sys,json,os; from PIL import Image
ok=1
for k in sys.argv[1:]:
    d='/home/claude/mont6/q/'+k; J=json.load(open(d+'/cl.json')); r=[]
    for n in range(88):
        for s in('','_m')+(('_f',) if n%8 in(0,1,7) else ()):
            if not os.path.exists(f'{d}/{n}{s}.png'): r.append(f'falta {n}{s}')
        if not r:
            b=Image.open(f'{d}/{n}.png').getchannel('A').getbbox(); W=J['PX']*J['KR']
            if min(b[0],b[1],W-b[2],W-b[3])<4: r.append(f'beirada {n} {b}')
    if set(J['cor'])!=set(J['cl']) or len(J['cl'])>24: r.append('classes')
    ok&=not r; print(k,len(J['cl']),'classes',r[:5] or 'ok')
sys.exit(not ok)
