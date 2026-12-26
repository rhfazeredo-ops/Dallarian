exec(open('heroi.py').read())
print('D',HRN,'K',K); L=[]
for n,b,m,w in PEC:
    if b[-2:]=='_l': continue
    L.append(f"{n}{b.replace('spine_0','S').replace('pelvis','pel').replace('clavicle','cl').replace('upperarm','ua').replace('lowerarm','la').replace('thigh','th').replace('calf','ca').replace('hand','ha')}:{m}({w.x:.2f},{w.y:.2f},{w.z:.2f})")
print('D',' '.join(L))
